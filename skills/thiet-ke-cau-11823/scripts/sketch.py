#!/usr/bin/env python3
"""Vẽ sơ đồ SVG minh họa cầu đường bộ — chỉ dùng thư viện chuẩn.

Hình chỉ thể hiện đầu vào và kết quả đã tính. Không tự thêm kích thước.
Kích thước không có đầu vào thì ghi "chưa có", không dùng số mặc định.
Mỗi kích thước kèm nguồn: "đầu vào" hoặc tên bước tính / điều khoản.

Lệnh:
  python3 sketch.py --L 30 --B 9 --lanes 2 --girders 5 --S 2000 --h 1500 --ts 200 \
          --as-bars "8D25" --stirrup "D12@150" --flex ĐẠT --shear ĐẠT --out cau.svg

Đầu ra: --out cau.png (cần công cụ chuyển, xem to_png) hoặc --out cau.svg.
Thoát: 0 khi vẽ xong; 2 khi thiếu đầu vào bắt buộc (--L, --B); 3 khi có SVG nhưng chưa có công cụ PNG.
"""
from __future__ import annotations

import argparse
import html
import pathlib
import sys

WIDTH, HEIGHT = 1000, 980
DISCLAIMER = "Bản nháp sơ đồ. Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."


def _esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def _text(x, y, text, size=14, anchor="start", weight="normal", fill="#111"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}" font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif">{_esc(text)}</text>')


def _line(x1, y1, x2, y2, stroke="#111", width=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{width}"{d}/>')


def _rect(x, y, w, h, fill="none", stroke="#111"):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')


def _dim_h(x1, x2, y, label):
    """Kích thước ngang: đường dim có mũi tên hai đầu và nhãn ở giữa."""
    return "\n".join([
        _line(x1, y, x2, y, stroke="#555", width=1),
        _line(x1, y - 6, x1, y + 6, stroke="#555", width=1),
        _line(x2, y - 6, x2, y + 6, stroke="#555", width=1),
        _text((x1 + x2) / 2, y - 6, label, size=13, anchor="middle", fill="#333"),
    ])


def _dim_v(x, y1, y2, label):
    return "\n".join([
        _line(x, y1, x, y2, stroke="#555", width=1),
        _line(x - 6, y1, x + 6, y1, stroke="#555", width=1),
        _line(x - 6, y2, x + 6, y2, stroke="#555", width=1),
        _text(x + 8, (y1 + y2) / 2 + 4, label, size=13, fill="#333"),
    ])


def _elevation(a, top=50):
    """Mặt đứng: nhịp L, mố hai đầu, dầm và bản mặt cầu."""
    L_m = a.L
    x0, x1 = 90, WIDTH - 90
    scale = (x1 - x0) / L_m                 # px / m
    y_deck = top + 110
    deck_h = 22                              # minh họa, không theo kích thước
    parts = [_text(20, top - 12, "Mặt đứng", size=16, weight="bold")]
    parts.append(_rect(x0, y_deck, x1 - x0, deck_h, fill="#eef3f8"))
    if a.h is not None:
        dh = a.h / 1000 * scale * 0.35     # tỷ lệ chỉ để minh họa chiều cao dầm
        parts.append(_rect(x0, y_deck + deck_h, x1 - x0, dh, fill="#f7f7f7"))
    for x in (x0 - 4, x1 + 4):
        parts.append(_rect(x - 20, y_deck + deck_h + 40, 40, 40, fill="#ddd"))
    parts.append(_dim_h(x0, x1, y_deck + 80, f"L = {L_m:g} m (đầu vào)"))
    if a.h is None:
        parts.append(_text(x0, y_deck - 10, "Chiều cao dầm h: chưa có", size=13, fill="#b00"))
    return "\n".join(parts)


FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/TTF/DejaVuSans.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "C:/Windows/Fonts/arial.ttf",
]
SECTION_X0 = 60
SECTION_LABEL_W = 230                        # chừa chỗ cho nhãn bên phải mặt cắt


def _section(a, top=300):
    """Mặt cắt ngang điển hình: bề rộng B, các dầm (căn giữa), bản mặt cầu, lớp phủ."""
    B_m = a.B
    x0 = SECTION_X0
    x1 = WIDTH - SECTION_LABEL_W
    scale = (x1 - x0) / B_m                 # px / m
    y_slab = top + 120
    slab_px = 22
    dh = 90
    parts = [_text(20, top - 12, "Mặt cắt ngang điển hình", size=16, weight="bold")]
    parts.append(_rect(x0, y_slab - 14, x1 - x0, 14, fill="#f6e3b4"))      # lớp phủ
    if a.ts is not None:
        parts.append(_rect(x0, y_slab, x1 - x0, slab_px, fill="#dfe7ef"))
        parts.append(_text(x1 + 8, y_slab + 16, f"bản t = {a.ts:g} mm (đầu vào)", size=13))
    else:
        parts.append(_rect(x0, y_slab, x1 - x0, slab_px, fill="#f5f5f5"))
        parts.append(_text(x1 + 8, y_slab + 16, "chiều dày bản: chưa có", size=13, fill="#b00"))
    parts.append(_dim_h(x0, x1, top + 20, f"B = {B_m:g} m (đầu vào)"))
    if a.lanes is not None:
        parts.append(_text(x0, top + 44, f"{a.lanes} làn xe (đầu vào)", size=13))
    if a.girders:
        n = a.girders
        center = (x0 + x1) / 2
        if a.S is not None and n >= 2:
            sp = a.S / 1000 * scale          # khoảng cách dầm đúng tỷ lệ
            xs = [center + (i - (n - 1) / 2) * sp for i in range(n)]
        else:
            sp = (x1 - x0) / (n + 1)
            xs = [x0 + (i + 1) * sp for i in range(n)]
        for cx in xs:
            parts.append(_rect(cx - 10, y_slab + slab_px, 20, dh, fill="#c9d6e3"))
        if a.S is not None and n >= 2:
            parts.append(_dim_h(xs[0], xs[1], y_slab + slab_px + dh + 30,
                                f"S = {a.S:g} mm (đầu vào)"))
        if a.h is None:
            parts.append(_text(x0, y_slab + slab_px + dh + 60,
                               "h dầm: chưa có, hình minh họa", size=13, fill="#b00"))
        parts.append(_text(x1 + 8, y_slab + slab_px + 50, f"{n} dầm (đầu vào)", size=13))
    else:
        parts.append(_text(x0, y_slab + 60, "Số dầm: chưa có", size=13, fill="#b00"))
    return "\n".join(parts)


def _moment_chart(a, top=745):
    """Biểu đồ đường bao mô men dọc nhịp (dữ liệu từ bridge_calc.py hl93 --json)."""
    xs, ms = a.moment["x_m"], a.moment["M_kNm"]
    x0, x1 = 80, WIDTH - 60
    base = top + 150                      # trục x
    hmax = 110                            # px cho giá trị lớn nhất
    peak = max(ms) or 1.0
    Lm = xs[-1]
    def px(x): return x0 + (x1 - x0) * x / Lm
    def py(m): return base - hmax * m / peak
    parts = [_text(20, top - 12, "Đường bao mô men HL-93 (một làn, chưa nhân m)", size=16, weight="bold")]
    parts.append(_line(x0, base, x1, base, stroke="#555", width=1))
    pts = " ".join(f"{px(x):.1f},{py(m):.1f}" for x, m in zip(xs, ms))
    parts.append(f'<polyline points="{pts}" fill="none" stroke="#1f5fa8" stroke-width="2.5"/>')
    i_max = ms.index(max(ms))
    parts.append(_text(px(xs[i_max]), py(ms[i_max]) - 8,
                       f"M max = {ms[i_max]:.1f} kN·m (x = {xs[i_max]:.1f} m)",
                       size=13, anchor="middle"))
    for xt in (0, Lm / 2, Lm):
        parts.append(_text(px(xt), base + 18, f"{xt:g} m", size=12, anchor="middle", fill="#333"))
    parts.append(_text(x0, base + 40, "Nguồn: " + a.moment.get("nguồn", "Điều 6.1.2, TCVN 11823-3:2017"),
                       size=12, fill="#666"))
    return "\n".join(parts)


def _results(a, top=620):
    """Khối kết quả: cốt thép, đai, trạng thái kiểm tra. Mỗi dòng kèm nguồn."""
    lines = [
        ("Cốt thép chịu uốn", a.as_bars or "chưa có", "Bố trí từ bước uốn (Phần 5, Điều 7.3.2)"),
        ("Cốt đai", a.stirrup or "chưa có", "Bố trí từ bước cắt (Phần 5, Điều 8.3)"),
        ("Kiểm tra uốn", a.flex or "chưa kiểm tra", "Phần 5, Điều 7.3.2"),
        ("Kiểm tra cắt", a.shear or "chưa kiểm tra", "Phần 5, Điều 8.3"),
    ]
    if a.vgoi:
        v = a.vgoi
        lines.append(("Lực cắt gối xe tải / tandem / làn",
                      f"{v['xe_tải_kN']:.1f} / {v['tandem_kN']:.1f} / {v['làn_kN']:.1f} kN",
                      "Điều 6.1.2, TCVN 11823-3:2017"))
    parts = [_text(20, top - 12, "Kết quả", size=16, weight="bold")]
    for i, (k, v, src) in enumerate(lines):
        y = top + 12 + i * 20
        fill = "#b00" if v == "KHÔNG ĐẠT" else "#111"
        parts.append(_text(20, y, f"{k}: {v}", size=13, fill=fill))
        parts.append(_text(480, y, f"[nguồn: {src}]", size=12, fill="#666"))
    parts.append(_text(20, HEIGHT - 16, DISCLAIMER, size=12, fill="#666"))
    return "\n".join(parts)


def render(a) -> str:
    body = "\n".join([
        _text(WIDTH / 2, 24, f"Sơ đồ cầu đường bộ — L = {a.L:g} m, B = {a.B:g} m",
              size=18, anchor="middle", weight="bold"),
        _elevation(a),
        _section(a),
        _results(a),
        _moment_chart(a) if a.moment else "",
    ])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
            f'viewBox="0 0 {WIDTH} {HEIGHT}">\n'
            f'<rect width="{WIDTH}" height="{HEIGHT}" fill="white"/>\n{body}\n</svg>\n')


def _load_from(path):
    """Đọc file JSON do bridge_calc.py --json xuất. Trả về các trường vẽ cần."""
    import json
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    g = d.get("geometry", {})
    rb = d.get("rebar", {})
    ck = d.get("checks", {})
    return {
        "L": g.get("L"), "B": g.get("B"), "lanes": g.get("lanes"), "girders": g.get("girders"),
        "S": g.get("S"), "h": g.get("h"), "ts": g.get("ts"),
        "as_bars": rb.get("bottom"), "stirrup": rb.get("stirrup"),
        "flex": ck.get("flexure"), "shear": ck.get("shear"),
        "moment": d.get("moment"), "vgoi": (d.get("shear") or {}).get("V_gối"),
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Vẽ sơ đồ SVG cầu đường bộ từ đầu vào và kết quả tính.")
    p.add_argument("--L", type=float, required=False, help="Nhịp L (m)")
    p.add_argument("--B", type=float, required=False, help="Bề rộng cầu B (m)")
    p.add_argument("--lanes", type=int, help="Số làn xe")
    p.add_argument("--girders", type=int, help="Số dầm")
    p.add_argument("--S", type=float, help="Khoảng cách dầm S (mm)")
    p.add_argument("--h", type=float, help="Chiều cao dầm h (mm)")
    p.add_argument("--ts", type=float, help="Chiều dày bản mặt cầu ts (mm)")
    p.add_argument("--as-bars", dest="as_bars", help="Cốt thép chịu uốn, ví dụ 8D25")
    p.add_argument("--stirrup", help="Cốt đai, ví dụ D12@150")
    p.add_argument("--flex", choices=["ĐẠT", "KHÔNG ĐẠT"], help="Kết quả kiểm tra uốn")
    p.add_argument("--shear", choices=["ĐẠT", "KHÔNG ĐẠT"], help="Kết quả kiểm tra cắt")
    p.add_argument("--from", dest="from_json", help="File JSON từ bridge_calc.py ... --json; tham số dòng lệnh ghi đè")
    p.add_argument("--out", help="File đầu ra .png hoặc .svg (mặc định in SVG ra stdout)")
    return p


def to_png(svg_path: str, png_path: str):
    """Chuyển SVG sang PNG bằng công cụ có sẵn. Trả về None nếu thành công, hoặc lời nhắc cài đặt.

    Thử lần lượt: rsvg-convert, cairosvg (Python), ImageMagick convert.
    Lõi của script vẫn chỉ dùng thư viện chuẩn; bước này là tùy chọn.
    """
    import shutil
    import subprocess

    if shutil.which("rsvg-convert"):
        r = subprocess.run(["rsvg-convert", "-o", png_path, svg_path], capture_output=True)
        if r.returncode == 0:
            return None
    try:
        import cairosvg  # type: ignore
        cairosvg.svg2png(url=svg_path, write_to=png_path)
        return None
    except ImportError:
        pass
    if shutil.which("convert"):
        # ImageMagick cần font tường minh để hiện đủ dấu tiếng Việt
        font = next((f for f in FONT_CANDIDATES if pathlib.Path(f).exists()), None)
        cmd = ["convert"] + (["-font", font] if font else []) + [svg_path, png_path]
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0:
            return None
    return ("Không tìm thấy công cụ chuyển PNG. Cài một trong các công cụ sau rồi chạy lại: "
            "`sudo apt install librsvg2-bin` (rsvg-convert), `pip install cairosvg`, "
            "hoặc ImageMagick. SVG đã ghi sẵn để mở trên trình duyệt.")


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    data = _load_from(a.from_json) if a.from_json else {}
    for key in ("L", "B", "lanes", "girders", "S", "h", "ts", "as_bars", "stirrup", "flex", "shear"):
        if getattr(a, key, None) is None and data.get(key) is not None:
            setattr(a, key, data[key])
    a.moment = data.get("moment")
    a.vgoi = data.get("vgoi")
    missing = [name for name, v in (("--L", a.L), ("--B", a.B)) if v is None]
    if missing:
        print(f"THIẾU ĐẦU VÀO: {', '.join(missing)}. Không vẽ.", file=sys.stderr)
        return 2
    svg = render(a)
    if not a.out:
        sys.stdout.write(svg)
        return 0
    out = pathlib.Path(a.out)
    if out.suffix.lower() == ".png":
        svg_path = out.with_suffix(".svg")
        svg_path.write_text(svg, encoding="utf-8")
        problem = to_png(str(svg_path), str(out))
        if problem is None:
            print(f"Đã ghi {out}")
            return 0
        print(problem, file=sys.stderr)
        print(f"Đã ghi {svg_path}")
        return 3
    out.write_text(svg, encoding="utf-8")
    print(f"Đã ghi {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
