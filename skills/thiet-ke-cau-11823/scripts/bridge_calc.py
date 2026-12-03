#!/usr/bin/env python3
"""Tính toán sơ bộ cầu đường bộ theo TCVN 11823:2017 (chỉ dùng thư viện chuẩn).

Mọi hệ số dưới đây khóa theo references/phan-2-3-tai-trong.md. Nếu sửa một hệ số
ở đây thì phải sửa cả file tham chiếu — test_bridge_calc.py kiểm tra hai file khớp nhau.

Tên hàm và CLI giữ tiếng Anh; docstring/comment tiếng Việt; báo cáo in ra tiếng Việt
vì dán thẳng vào thuyết minh tính toán.

Lệnh:
  hl93         Mô men / lực cắt gối lớn nhất do HL-93 trên dầm giản đơn (một làn,
               chưa nhân IM, m và hệ số phân bố g)
  continuous   HL-93 trên dầm liên tục nhiều nhịp (EI không đổi): mô men dương/âm,
               90% hai xe tải (Điều 6.1.3.1), phản lực gối, lực cắt mép gối
  combine      Tác dụng có tổ hợp hệ số cho một TTGH (Cường độ I, Sử dụng I/III,
               Mỏi I/II), in theo khuôn báo cáo 4 dòng
  deflection   Độ võng hoạt tải của dầm giản đơn, so với L/800 hoặc L/1000
  dist         Hệ số phân bố hoạt tải g cho một dầm — Phần 4, Điều 6.2.2
               (Bảng 6-13: mô men / lực cắt, dầm giữa / dầm biên, cầu chéo)
  special      Nội lực dầm khi có xe quá tải + giao thông thường — phương
               trình (16), Điều 6.2.2.5 (tr.55)
  shear        Sức kháng cắt φVn — Phần 5, Điều 8.3 (simple/general-a/general-b/simplified)
  mcr          Mômen nứt pt (33) + ngưỡng As,min — Phần 5, Điều 7.3.3
  steel-flexure  Dầm thép I liên hợp chịu mô men dương — Phần 6, Điều 10.7, Mp theo
               Bảng D1, đặc chắc pt 113, Mn pt 117–119 (My theo Phụ lục D2), độ dẻo pt 124
  steel-negative Dầm thép I liên hợp chịu mô men âm — Phần 6, Điều 10.8: fbu,
               Rb, oằn cục bộ pt 128–132, oằn xoắn ngang pt 133–141, pt 125–126
  steel-shear  Sức kháng cắt bản bụng dầm thép I — Phần 6, Điều 10.9 (pt 145–157)
  steel-fatigue Kiểm tra mỏi chi tiết thép γ·Δf ≤ (ΔF)n — Phần 6, Điều 6.1.2,
               Bảng 4–7
  steel-stud   Neo đinh hoặc neo thép U chống cắt: bước neo theo mỏi (pt 158–168),
               số neo theo cường độ (pt 170–182), neo bổ sung pt 169 — Phần 6, Điều 10.10
  steel-stiffener Sườn tăng cứng ngang trung gian (pt 183–192, 195) hoặc sườn gối
               (pt 196–198, cột 0,75D) — Phần 6, Điều 10.11
  bearing-elastomer Gối chất dẻo cốt bản thép, phương pháp A/B — Phần 14,
               Điều 7.5–7.6 (pt 38–68, 75–78)
  pile         Sức kháng dọc trục cọc đơn: cọc đóng (pt 62–73, Bảng 9), cọc khoan
               nhồi (pt 85–100, Bảng 10) — Phần 10, Điều 7.3.8.6, 8.3.5
  ps-loss      Mất mát dự ứng suất: ma sát (Bảng 10), co ngắn đàn hồi, gần đúng
               pt 127 hoặc chính xác pt 130–140, kiểm Bảng 6 — Phần 5, Điều 9.5
  footing      Móng nông: B', L', lệch tâm, sức kháng nén qR (pt 27–49), trượt
               (pt 50–51), lún (pt 9–26) — Phần 10, Điều 6
  rc-column    Cột BTCT: giới hạn thép, Pr, biểu đồ P–M, độ mảnh, uốn hai chiều
               — Phần 5, Điều 7.4 (pt 38–49)
  earth-pressure Áp lực đất k_o, k_a, k_p, nước ngầm, ES, LS (Bảng 22/23), AEP,
               động đất MSE — Phần 3, Điều 10; Phần 11 pt 18–24
  wall-stability Ổn định mố/tường chắn trên móng nông: lệch tâm, ép nền, trượt
               — Phần 11, Điều 5–6
  pile-group   Nhóm cọc: nén, nhổ, lún móng tương đương (pt 52–54) — Phần 10,
               Điều 7.2.3, 7.3.9–7.3.11, 8.3.6
  mse-wall     Tường MSE: kích thước, ổn định ngoài, ổn định trong (pt 7–16),
               động đất (pt 18–31) — Phần 11, Điều 10
  culvert      Cống: tải đất, hoạt tải qua đất, ống kim loại gợn sóng, ống nhựa;
               thiết kế ống BTCT (10.4.2) và cống hộp BTCT (11.4) — Phần 12
  railing      Lan can: Bảng 2 TL-1…5, đường chảy tường, cột–dầm, tổ hợp,
               lực xuống bản hẫng — Phần 13, Điều 7.3
  joint        Khe co giãn: ΔT (pt 46, Bảng 24 Phần 3), co ngót/từ biến, độ mở
               khe — Phần 14, Điều 5.3.2
  flexure      Sức kháng uốn danh định/dùng φMn cho mặt cắt BTCT-DƯL —
               Phần 5, Điều 7.3.2 (phương trình 31-32)

Ví dụ:
  python3 bridge_calc.py hl93 --L 30
  python3 bridge_calc.py continuous --spans 30 40 30
  python3 bridge_calc.py combine --limit-state str1 --dc 420 --dw 180 --truck 250 --lane 80 --resistance 2050
  python3 bridge_calc.py deflection --L 30 --EI 2.5e7 --g 0.5
  python3 bridge_calc.py dist --kind moment --place interior --section k \
          --S 2400 --L 30000 --ts 200 --Kg 5e11 --Nb 5          # đầu vào theo mm
  python3 bridge_calc.py special --Gp 640000 --GD 1.2e6 --g1 0.65 --gm 0.75
  python3 bridge_calc.py steel-shear --D 1600 --tw 14 --Fyw 345 --d0 3000 \
          --bfc 400 --tfc 25 --bft 450 --tft 30 --Vu 1800
  python3 bridge_calc.py steel-fatigue --category C' --delta-f 25 --adtt 2000 --lanes 2 \
          --member simple --length 40
  python3 bridge_calc.py steel-stud --d 22 --h 150 --n-row 3 --fc 30 --bs 2400 --ts 200 \
          --steel-force 1.6e7 --Vf 300 --Q 1.2e7 --I 6e10 --adtt-sl 1500 --cycles 1
  python3 bridge_calc.py steel-stiffener --kind bearing --D 1600 --tw 14 --Fyw 345 \
          --bt 180 --tp 20 --Fys 345 --Ru 2500 --clip 25
  python3 bridge_calc.py flexure --fc 35 --bw 400 --ds 700 --As 4000 --fy 420
"""
import argparse
import sys

import distribution as dp
import rc_flexure as rcf
import rc_shear as rcs

# ---------------------------------------------------------------------------
# Hệ số khóa — TCVN 11823-3:2017 (xem references/phan-2-3-tai-trong.md)
# ---------------------------------------------------------------------------
TRUCK_AXLES = (35.0, 145.0, 145.0)       # kN, Điều 6.1.2.2 (mục C)
TRUCK_FRONT_SPACING = 4.3                 # m, trục trước -> trục sau thứ nhất
TRUCK_REAR_SPACING = (4.3, 9.0)           # m, khoảng cách 2 trục sau thay đổi được
TRUCK_REAR_SPACING_FATIGUE = 9.0          # m, xe tải mỏi (Điều 6.1.4, mục G)
TANDEM_AXLES = (110.0, 110.0)             # kN, Điều 6.1.2.3
TANDEM_SPACING = 1.2                      # m
LANE_LOAD = 9.3                           # kN/m, Điều 6.1.2.4 — KHÔNG nhân xung kích

IM = {"normal": 33.0, "fatigue": 15.0, "deck-joint": 75.0}   # %, Bảng 10 (mục D)


def multiple_presence_factor(n_lanes):
    """Bảng 7, Điều 6.1.1.2 (mục E)."""
    if n_lanes < 1:
        raise ValueError("number of loaded lanes must be >= 1")
    return {1: 1.20, 2: 1.00, 3: 0.85}.get(n_lanes, 0.65)


# Bảng 3 + Bảng 4 (mục A, B). dc/dw = (lớn nhất, nhỏ nhất).
LIMIT_STATES = {
    "str1": dict(name="Cường độ I", dc=(1.25, 0.90), dw=(1.50, 0.65), ll=1.75, im="normal", fatigue=False),
    "ser1": dict(name="Sử dụng I", dc=(1.00, 1.00), dw=(1.00, 1.00), ll=1.00, im="normal", fatigue=False),
    "ser3": dict(name="Sử dụng III", dc=(1.00, 1.00), dw=(1.00, 1.00), ll=0.80, im="normal", fatigue=False),
    "fat1": dict(name="Mỏi I", dc=(0.0, 0.0), dw=(0.0, 0.0), ll=1.50, im="fatigue", fatigue=True),
    "fat2": dict(name="Mỏi II", dc=(0.0, 0.0), dw=(0.0, 0.0), ll=0.75, im="fatigue", fatigue=True),
}

DEFLECTION_LIMITS = {"vehicle": 800, "pedestrian": 1000}   # L/..., Điều 5.2.6.2 Phần 2 (mục F)


# ---------------------------------------------------------------------------
# Cấu hình trục xe: danh sách (vị trí tương đối m, tải trọng kN), cả hai chiều chạy
# ---------------------------------------------------------------------------
def _both_directions(axles):
    length = axles[-1][0]
    reversed_axles = sorted((length - x, p) for x, p in axles)
    return [axles, reversed_axles]


def truck_configs(axle_factor=1.0, rear_spacing=None, step=0.1):
    """Xe tải thiết kế; rear_spacing=None quét khoảng cách 4.3 -> 9.0 m."""
    if rear_spacing is None:
        lo, hi = TRUCK_REAR_SPACING
        n = int(round((hi - lo) / step))
        spacings = [lo + i * step for i in range(n + 1)]
    else:
        spacings = [rear_spacing]
    configs = []
    for s in spacings:
        xs = (0.0, TRUCK_FRONT_SPACING, TRUCK_FRONT_SPACING + s)
        axles = [(x, p * axle_factor) for x, p in zip(xs, TRUCK_AXLES)]
        for d in _both_directions(axles):
            configs.append((s, d))
    return configs


def tandem_configs(axle_factor=1.0):
    axles = [(0.0, TANDEM_AXLES[0] * axle_factor), (TANDEM_SPACING, TANDEM_AXLES[1] * axle_factor)]
    return [(None, axles)]


# ---------------------------------------------------------------------------
# Dầm giản đơn nhịp L
# ---------------------------------------------------------------------------
def _point_moment(L, x, a, p):
    """Mô men tại mặt cắt x do tải trọng tập trung p đặt tại a."""
    if a < 0 or a > L:
        return 0.0
    return p * a * (L - x) / L if a <= x else p * x * (L - a) / L


def vehicle_moment(L, x, configs):
    """Mô men lớn nhất tại mặt cắt x. Đường ảnh hưởng tuyến tính từng khúc nên
    cực trị đạt khi một trục nằm đúng tại mặt cắt -> thử từng trục.
    Trả về (mô men, khoảng cách trục sau)."""
    best = (0.0, None)
    for s, axles in configs:
        for xi, _ in axles:
            shift = x - xi
            m = sum(_point_moment(L, x, shift + xj, p) for xj, p in axles)
            if m > best[0]:
                best = (m, s)
    return best


def lane_moment(L, x):
    return LANE_LOAD * x * (L - x) / 2


def vehicle_support_shear(L, configs):
    """Lực cắt tại x = 0+: đặt lần lượt từng trục xe sát ngay gối."""
    best = (0.0, None)
    for s, axles in configs:
        for xi, _ in axles:
            v = sum(p * (L - (xj - xi)) / L for xj, p in axles if 0 <= xj - xi <= L)
            if v > best[0]:
                best = (v, s)
    return best


def lane_support_shear(L):
    return LANE_LOAD * L / 2


def _point_deflection(L, EI, x, a, p):
    """Độ võng tại x do tải trọng tập trung p tại a (dầm giản đơn), đơn vị m."""
    if a < 0 or a > L:
        return 0.0
    if x <= a:
        b = L - a
        return p * b * x * (L * L - b * b - x * x) / (6 * EI * L)
    xr = L - x
    return p * a * xr * (L * L - a * a - xr * xr) / (6 * EI * L)


def vehicle_deflection(L, EI, x, configs, n_steps=400):
    """Độ võng lớn nhất tại x, quét xe chạy dọc nhịp."""
    best = 0.0
    for _, axles in configs:
        length = axles[-1][0]
        for i in range(n_steps + 1):
            shift = -length + (L + length) * i / n_steps
            d = sum(_point_deflection(L, EI, x, shift + xj, p) for xj, p in axles)
            best = max(best, d)
    return best


def lane_deflection(L, EI, x):
    return LANE_LOAD * x * (L ** 3 - 2 * L * x * x + x ** 3) / (24 * EI)


# ---------------------------------------------------------------------------
# Định dạng đầu ra — kiểu thuyết minh VN (thập phân dấu chấm, hàng nghìn ngăn cách bằng dấu cách)
# ---------------------------------------------------------------------------
def num(v, d=1):
    """1516.875 -> '1 516.9'."""
    return f"{v:,.{d}f}".replace(",", " ")


def coef(v):
    return f"{v:.2f}"


def short(v):
    return f"{v:g}"


# ---------------------------------------------------------------------------
# Tính toán — các hàm thuần số, dùng chung cho CLI và test
# ---------------------------------------------------------------------------
def hl93_simple_span(L, axle_factor=1.0, n_sections=500):
    truck, tandem = truck_configs(axle_factor), tandem_configs(axle_factor)
    im = IM["normal"]
    best = None
    for i in range(n_sections // 2 + 1):          # đối xứng -> chỉ quét nửa nhịp
        x = L * i / n_sections
        mt, s = vehicle_moment(L, x, truck)
        md, _ = vehicle_moment(L, x, tandem)
        ml = lane_moment(L, x)
        governing, mv, sv = ("Xe tải", mt, s) if mt >= md else ("Tandem", md, None)
        total = mv * (1 + im / 100) + ml
        if best is None or total > best["total"]:
            best = dict(total=total, x=x, governing=governing, m_vehicle=mv, spacing=sv,
                        m_lane=ml, m_truck=mt, m_tandem=md)
    vt, vs = vehicle_support_shear(L, truck)
    best.update(
        v_truck=vt, v_spacing=vs,
        v_tandem=vehicle_support_shear(L, tandem)[0],
        v_lane=lane_support_shear(L),
        m_fatigue=max(vehicle_moment(L, L * i / n_sections,
                                     truck_configs(axle_factor, TRUCK_REAR_SPACING_FATIGUE))[0]
                      for i in range(n_sections // 2 + 1)),
        im=im,
    )
    return best


def combine(limit_state, dc, dw, truck, lane=0.0, m=1.0, eta=1.0, use_min=False, deck_joint=False):
    ls = LIMIT_STATES[limit_state]
    j = 1 if use_min else 0
    g_dc, g_dw, g_ll = ls["dc"][j], ls["dw"][j], ls["ll"]
    im = IM["deck-joint"] if deck_joint else IM[ls["im"]]
    if ls["fatigue"]:
        m, lane, dc, dw = 1.0, 0.0, 0.0, 0.0
    total = eta * (g_dc * dc + g_dw * dw + g_ll * m * (truck * (1 + im / 100) + lane))
    return dict(name=ls["name"], g_dc=g_dc, g_dw=g_dw, g_ll=g_ll, im=im, m=m, lane=lane, total=total)


def live_load_deflection(L, EI, g=1.0, im=None, axle_factor=1.0, n_sections=100):
    """Trả về ((delta_a, x_a), (delta_b, x_b)) đơn vị m:
    (a) xe tải thiết kế đơn lẻ, (b) 25% xe tải + tải làn; cả hai đã gồm IM."""
    im = IM["normal"] if im is None else im
    truck = truck_configs(axle_factor, step=0.5)
    best_a = best_b = (0.0, 0.0)
    for i in range(n_sections // 2 + 1):
        x = L * i / n_sections
        dt = vehicle_deflection(L, EI, x, truck) * (1 + im / 100)
        best_a = max(best_a, (dt * g, x))
        best_b = max(best_b, ((0.25 * dt + lane_deflection(L, EI, x)) * g, x))
    return best_a, best_b


# ---------------------------------------------------------------------------
# Các lệnh CLI — văn bản báo cáo in ra bằng tiếng Việt
# ---------------------------------------------------------------------------
def hl93_envelope(L, axle_factor=1.0, n_points=100):
    """Đường bao mô men HL-93 (một làn, chưa nhân m) dọc nhịp, và lực cắt gối.

    Trả về dict: x_m, M_kNm (mỗi điểm = max(xe tải·(1+IM), tandem·(1+IM)) + làn),
    cùng các giá trị lực cắt gối từ hl93_simple_span. Không nội suy, không làm tròn.
    """
    truck, tandem = truck_configs(axle_factor), tandem_configs(axle_factor)
    im = IM["normal"]
    xs, ms = [], []
    for i in range(n_points + 1):
        x = L * i / n_points
        mt, _ = vehicle_moment(L, x, truck)
        md, _ = vehicle_moment(L, x, tandem)
        xs.append(x)
        ms.append(max(mt, md) * (1 + im / 100) + lane_moment(L, x))
    r = hl93_simple_span(L, axle_factor)
    return {
        "x_m": xs,
        "M_kNm": ms,
        "V_gối": {"xe_tải_kN": r["v_truck"], "tandem_kN": r["v_tandem"], "làn_kN": r["v_lane"]},
        "im_pct": im,
        "ghi_chú": "Một làn, chưa nhân m và hệ số phân bố g. Lực cắt chỉ tính tại gối.",
    }


def cmd_hl93(a):
    if getattr(a, "json", None):
        import json as _json
        env = hl93_envelope(a.L, a.axle_factor)
        doc = {
            "geometry": {"L": a.L},
            "moment": {"x_m": env["x_m"], "M_kNm": env["M_kNm"], "nguồn": "Điều 6.1.2 TCVN 11823-3:2017"},
            "shear": {"V_gối": env["V_gối"], "nguồn": "Điều 6.1.2 TCVN 11823-3:2017"},
            "ghi_chú": env["ghi_chú"],
        }
        with open(a.json, "w", encoding="utf-8") as f:
            _json.dump(doc, f, ensure_ascii=False, indent=2)
        print(f"Đã ghi {a.json}")
        return
    L, k = a.L, a.axle_factor
    r = hl93_simple_span(L, k)
    print(f"HL-93 — dầm giản đơn L = {short(L)} m, MỘT làn, chưa nhân IM / m / hệ số phân bố")
    if k != 1.0:
        print(f"Tải trọng trục nhân {short(k)} (đường cấp IV trở xuống, Điều 6.1.2.2)")
    print("Nguồn: Điều 6.1.2 TCVN 11823-3:2017 (xe 35/145/145 kN, tandem 2×110 kN, làn 9.3 kN/m)")
    print()
    print(f"Mô men — mặt cắt bất lợi x = {num(r['x'], 2)} m (lấy max Mxe·1.33 + Mlàn):")
    extra = f"  (khoảng cách 2 trục sau {r['spacing']:.1f} m)" if r["governing"] == "Xe tải" else ""
    print(f"  Xe tải  Mxe   = {num(r['m_truck'])} kN·m{extra}")
    print(f"  Tandem  Mtd   = {num(r['m_tandem'])} kN·m")
    print(f"  → Khống chế: {r['governing']}, Mxe = {num(r['m_vehicle'])} kN·m")
    print(f"  Tải làn Mlàn  = {num(r['m_lane'])} kN·m   (không nhân IM)")
    print(f"  Mxe·(1 + {short(r['im'])}/100) + Mlàn = {num(r['total'])} kN·m")
    print()
    print("Lực cắt tại gối:")
    print(f"  Xe tải  Vxe   = {num(r['v_truck'])} kN  (khoảng cách 2 trục sau {r['v_spacing']:.1f} m)")
    print(f"  Tandem  Vtd   = {num(r['v_tandem'])} kN")
    print(f"  Tải làn Vlàn  = {num(r['v_lane'])} kN")
    print()
    print(f"Mỏi (một xe tải, trục sau 9.0 m, Điều 6.1.4): Mxe,mỏi = {num(r['m_fatigue'])} kN·m"
          " — dùng IM 15%, không nhân m")
    print()
    print("Ghi chú: mô men âm 90% hai xe (Điều 6.1.3.1) chỉ áp dụng cho dầm liên tục — dùng lệnh continuous.")
    print(f"Bước tiếp: bridge_calc.py combine --limit-state str1 --dc ... --dw ... "
          f"--truck {r['m_vehicle']:.1f} --lane {r['m_lane']:.1f} --m <m hoặc g>")


def _fmt_effect(e, unit):
    s = (f"xe tải {num(e['truck'])}, tandem {num(e['tandem'])}, làn {num(e['lane'])} {unit}")
    if "two_trucks" in e:
        s += f"; 90% hai xe {num(e['two_trucks'])}, 90% làn {num(e['lane_90'])} {unit}"
    return s


def _signed(v):
    """Số hạng cộng: âm thì để trong ngoặc, tránh '+ -1 183.4'."""
    return f"({num(v)})" if v < 0 else num(v)


def cmd_continuous(a):
    import continuous as ct
    try:
        r = ct.hl93_continuous(a.spans, a.axle_factor)
    except ValueError as e:
        print(f"THIẾU ĐẦU VÀO: {e}. Nhập nhịp theo bội {ct.DX} m.")
        sys.exit(2)
    f = f"(1 + {short(r['im'])}/100)"
    if a.json:
        import json as _json
        doc = {
            "geometry": {"spans": r["spans"], "supports_x": r["supports_x"]},
            "moment": {"x_m": [s["x"] for s in r["sections"]],
                       "M_max_kNm": [s["pos"]["total"] for s in r["sections"]],
                       "M_min_kNm": [s["neg"]["total"] for s in r["sections"]],
                       "dM_fatigue_kNm": [s["fatigue"]["range_im"] for s in r["sections"]],
                       "nguồn": "Điều 6.1.2, 6.1.3.1 TCVN 11823-3:2017"},
            "reactions_kN": [x["total"] for x in r["reactions"]],
            "ghi_chú": "Một làn, đã nhân IM cho phần xe, chưa nhân m và g. EI không đổi, gối cứng.",
        }
        with open(a.json, "w", encoding="utf-8") as fh:
            _json.dump(doc, fh, ensure_ascii=False, indent=2)
        print(f"Đã ghi {a.json}")
        return
    print(f"HL-93 — dầm liên tục {' + '.join(short(s) for s in r['spans'])} m, MỘT làn, "
          "chưa nhân m / hệ số phân bố")
    if a.axle_factor != 1.0:
        print(f"Tải trọng trục nhân {short(a.axle_factor)} (đường cấp IV trở xuống, Điều 6.1.2.2)")
    print("Nguồn: Điều 6.1.2, 6.1.3.1 TCVN 11823-3:2017 (tr.20–25). Trục ngược dấu bỏ qua, "
          "tải làn chỉ đặt trên đoạn đường ảnh hưởng cùng dấu.")
    print("Giả thiết mô hình (ngoài chuẩn): EI không đổi trên toàn dầm, gối cứng. "
          "Tiết diện thay đổi hoặc gối lún: dùng phần mềm FEM.")
    print()
    print(f"Mô men dương lớn nhất từng nhịp (điểm chia 1/10 nhịp; tổng = Mxe·{f} + Mlàn):")
    for j in range(1, len(r["spans"]) + 1):
        s = max((s for s in r["sections"] if s["span"] == j), key=lambda s: s["pos"]["total"])
        e = s["pos"]
        print(f"  Nhịp {j}, x = {num(s['x'], 1)} m: {_fmt_effect(e, 'kN·m')}")
        print(f"    → {e['governing']}: {num(e['vehicle'])}·{f} + {num(e['lane'])} = {num(e['total'])} kN·m")
    print()
    print("Mô men âm tại gối giữa (Điều 6.1.3.1 — xét thêm 90% hai xe tải cách 15 m + 90% làn):")
    for sup in r["supports"][1:-1]:
        e = sup["neg"]
        lane = e["lane_90"] if e["case"] == "90% hai xe" else e["lane"]
        print(f"  Gối {sup['index']}, x = {num(sup['x'], 1)} m: {_fmt_effect(e, 'kN·m')}")
        print(f"    → {e['governing']}: {_signed(e['vehicle'])}·{f} + {_signed(lane)} = {num(e['total'])} kN·m")
    if len(r["spans"]) == 1:
        print("  (một nhịp — không có gối giữa)")
    print()
    print("Phản lực gối (gối giữa xét thêm 90% hai xe):")
    for k, e in enumerate(r["reactions"]):
        lane = e["lane_90"] if e["case"] == "90% hai xe" else e["lane"]
        print(f"  Gối {k}: {_fmt_effect(e, 'kN')}")
        print(f"    → {e['governing']}: {num(e['vehicle'])}·{f} + {num(lane)} = {num(e['total'])} kN")
    print()
    print("Lực cắt tại mép gối (không áp dụng 90% hai xe):")
    for row in r["shears"]:
        for side, name in (("left", "trái"), ("right", "phải")):
            if side in row:
                e = row[side]
                print(f"  Gối {row['index']} mép {name}: {e['governing']} {_signed(e['vehicle'])}·{f}"
                      f" + làn {_signed(e['lane'])} = {num(e['total'])} kN")
    print()
    print(f"Mỏi — Điều 6.1.4.1 (một xe tải, trục 145 kN cách 9,0 m, IM {short(IM['fatigue'])}%, không làn, không m):")
    print("  biên độ ΔM = M+ − M− (Phần 6, Điều 6.1: tác dụng mỏi là biên độ hoạt tải)")
    for j in range(1, len(r["spans"]) + 1):
        s = max((s for s in r["sections"] if s["span"] == j), key=lambda s: s["fatigue"]["range"])
        e = s["fatigue"]
        print(f"  Nhịp {j}, x = {num(s['x'], 1)} m: M+ = {num(e['pos'])}, M− = {num(e['neg'])} kN·m"
              f" → ΔM = {num(e['range'])}; ΔM·(1 + {short(IM['fatigue'])}/100) = {num(e['range_im'])} kN·m")
    for sup in r["supports"][1:-1]:
        e = next(s for s in r["sections"] if abs(s["x"] - sup["x"]) < 1e-9)["fatigue"]
        print(f"  Gối {sup['index']}, x = {num(sup['x'], 1)} m: M+ = {num(e['pos'])}, M− = {num(e['neg'])} kN·m"
              f" → ΔM·(1 + {short(IM['fatigue'])}/100) = {num(e['range_im'])} kN·m")
    print("  Chưa nhân γ Mỏi I/II và hệ số phân bố g (đã chứa 1,20 của một làn — chia lại 1,20, mục E).")
    print()
    print("Ghi chú: nhiều làn chưa xét trong lệnh này.")
    print("Bước tiếp: bridge_calc.py combine --limit-state str1 --dc ... --dw ... "
          "--truck <Mxe hoặc 90% hai xe> --lane <Mlàn hoặc 90% làn> --m <m hoặc g>")


def cmd_steel_flexure(a):
    import steel_i as si
    fyw = a.Fyw if a.Fyw is not None else a.Fyc
    fyt = a.Fyt if a.Fyt is not None else a.Fyc
    my_calc = None
    if a.continuous and a.My is None and None not in (a.n, a.MD1, a.MD2):
        try:
            my_calc = si.yield_moment_positive(a.bs, a.ts, a.bc, a.tc, a.D, a.tw, a.bt, a.tt,
                                               a.Fyc, fyt, a.n, a.MD1, a.MD2, a.th)
        except ValueError as e:
            print(f"NGOÀI PHẠM VI: {e}. Nhập --My tính tay theo Phụ lục D2.")
            sys.exit(1)
        a.My = my_calc["My_kNm"]
    try:
        r = si.check_positive(a.bs, a.ts, a.fc, a.bc, a.tc, a.D, a.tw, a.bt, a.tt,
                              a.Fyc, fyw, fyt, a.th, a.Mu, a.continuous, a.My, a.Rh)
    except ValueError as e:
        print(f"THIẾU ĐẦU VÀO: {e}. Cho --My, hoặc --n --MD1 --MD2 để tính My theo Phụ lục D2.")
        sys.exit(2)
    ok = lambda b: "ĐẠT" if b else "KHÔNG ĐẠT"
    print("Dầm thép I liên hợp, mô men dương, cầu thẳng — TCVN 11823-6:2017 Điều 10.6.2.2, 10.7")
    print("Đơn vị: mm, MPa, N. Bỏ qua cốt thép dọc trong bản (Prb = Prt = 0, Phụ lục D1 cho phép)."
          " fℓ = 0 (không xét uốn ngang bản cánh).")
    print()
    print("1. Mô men dẻo Mp — Bảng D1 Phụ lục D (tr.238)")
    print(f"   Ps = 0,85·f'c·bs·ts = 0,85·{short(a.fc)}·{short(a.bs)}·{short(a.ts)} = {num(r['Ps'], 0)} N")
    print(f"   Pc = Fyc·bc·tc = {short(a.Fyc)}·{short(a.bc)}·{short(a.tc)} = {num(r['Pc'], 0)} N")
    print(f"   Pw = Fyw·D·tw = {short(fyw)}·{short(a.D)}·{short(a.tw)} = {num(r['Pw'], 0)} N")
    print(f"   Pt = Fyt·bt·tt = {short(fyt)}·{short(a.bt)}·{short(a.tt)} = {num(r['Pt'], 0)} N")
    where = {"I": "bản bụng (TH I; điều kiện có Ps — bản in thiếu Ps, xem LOI-IN.md)",
             "II": "cánh trên (TH II)",
             "III-VII": "bản bê tông (TH III–VII với Prb = Prt = 0)"}[r["case"]]
    print(f"   PNA nằm trong {where}: Ȳ = {num(r['Ybar'], 1)} mm")
    print(f"   Mp = {num(r['Mp'] / 1e6)} kN·m")
    print(f"   Dp = {num(r['Dp'], 1)} mm, Dt = {num(r['Dt'], 1)} mm")
    print()
    print("2. Mặt cắt đặc chắc — Điều 10.6.2.2 (tr.111)")
    c = r["checks"]
    print(f"   Fyc = {short(a.Fyc)} ≤ 485 MPa: {ok(c['Fyc485'])}")
    print(f"   pt 93: D/tw = {num(a.D / a.tw, 1)} ≤ 150: {ok(c['pt93'])}")
    print(f"   pt 113: 2·Dcp/tw = 2·{num(r['Dcp'], 1)}/{short(a.tw)} = {num(2 * r['Dcp'] / a.tw, 1)}"
          f" ≤ 3,76·√(E/Fyc) = {num(r['lim113'], 1)}: {ok(c['pt113'])}"
          f"  (Dcp theo D4, tr.241{'; PNA không qua bụng -> Dcp = 0' if r['Dcp'] == 0 else ''})")
    if not r["compact"]:
        print()
        print("NGOÀI PHẠM VI: mặt cắt không đặc chắc — kiểm tra theo Điều 10.7.2 (pt 120–123),"
              " cần fbu theo giai đoạn thi công, Rb, Rh. Tra references/phan-6-thep-16-mat-cat-dac-chac.md, mục C.3.")
        sys.exit(1)
    print()
    print("3. Sức kháng uốn danh định — Điều 10.7.1.2 (tr.113)")
    if r["Dp"] <= 0.1 * r["Dt"]:
        print(f"   Dp = {num(r['Dp'], 1)} ≤ 0,1·Dt = {num(0.1 * r['Dt'], 1)} → pt 117: Mn = Mp = {num(r['Mn_raw'] / 1e6)} kN·m")
    else:
        print(f"   Dp = {num(r['Dp'], 1)} > 0,1·Dt = {num(0.1 * r['Dt'], 1)} → pt 118:"
              f" Mn = Mp·(1,07 − 0,7·Dp/Dt) = {num(r['Mp'] / 1e6)}·(1,07 − 0,7·{r['Dp'] / r['Dt']:.4f})"
              f" = {num(r['Mn_raw'] / 1e6)} kN·m")
    if my_calc is not None:
        print(f"   My — Phụ lục D2.2 pt (D1)–(D2), tr.239–240 (n = {short(a.n)}, 3n = {short(3 * a.n)};"
              f" MD1 = {num(a.MD1)}, MD2 = {num(a.MD2)} kN·m):")
        for fl, name, fy in (("top", "cánh trên", a.Fyc), ("bot", "cánh dưới", fyt)):
            side = "S_top" if fl == "top" else "S_bot"
            s = {k: my_calc[k][side] for k in ("SNC", "SLT", "SST")}
            v = my_calc["by_flange"][fl]
            print(f"     {name}: SNC = {num(s['SNC'], 0)}, SLT = {num(s['SLT'], 0)}, SST = {num(s['SST'], 0)} mm³;"
                  f" MAD = SST·({short(fy)} − MD1/SNC − MD2/SLT) = {num(v['MAD'] / 1e6)} → My = {num(v['My'] / 1e6)} kN·m")
        print(f"     My = min = {num(my_calc['My_kNm'])} kN·m")
    if r["cap119"] is not None:
        print(f"   pt 119 (nhịp liên tục): Mn ≤ 1,3·Rh·My = 1,3·{short(a.Rh)}·{num(a.My)} = {num(r['cap119'] / 1e6)} kN·m"
              f" → Mn = {num(r['Mn'] / 1e6)} kN·m")
    print(f"   Mr = φf·Mn = 1,00·{num(r['Mn'] / 1e6)} = {num(r['Mr'] / 1e6)} kN·m  (φf Điều 5.4.2)")
    print()
    print(f"4. Tính dẻo — pt 124 (tr.114): Dp = {num(r['Dp'], 1)} ≤ 0,42·Dt = {num(0.42 * r['Dt'], 1)}: {ok(r['ductile'])}")
    if a.Mu is not None:
        print()
        print(f"5. pt 116: Mu + (1/3)·fℓ·Sxt = {num(a.Mu)} ≤ φf·Mn = {num(r['Mr'] / 1e6)} kN·m: {ok(a.Mu * 1e6 <= r['Mr'])}")
        print(f"   Kết luận: {ok(r['ok'])}")
    print()
    print("Lưu ý: Bảng D1 TH III–VII có ký hiệu ⚠ (Crb, Crt) — đã tránh bằng cách bỏ qua cốt thép dọc.")


def cmd_steel_negative(a):
    import steel_i as si
    fyw = a.Fyw if a.Fyw is not None else a.Fyc
    fyt = a.Fyt if a.Fyt is not None else a.Fyc
    try:
        r = si.check_negative(a.btop, a.ttop, a.D, a.tw, a.bbot, a.tbot, a.Fyc, fyw, fyt,
                              a.Ar, a.yr, a.Lb, a.MD1, a.MD2, a.MLL, a.Cb)
    except ValueError as e:
        print(f"NGOÀI PHẠM VI: {e}.")
        sys.exit(1)
    ok = lambda b: "ĐẠT" if b else "KHÔNG ĐẠT"
    print("Dầm thép I liên hợp, mô men âm (cánh dưới chịu nén) — TCVN 11823-6:2017 Điều 10.8")
    print("Đơn vị: mm, MPa. Mô men đã nhân hệ số, trị tuyệt đối. fℓ = 0. Rh = 1,0 (Fyw ≥ Fy cánh, Điều 10.1.10.1).")
    print("Không dùng Phụ lục A (bản bụng đặc chắc) — Điều 10.8 cho kết quả thiên về an toàn.")
    print()
    print("1. Ứng suất bản cánh fbu — Điều 10.1.1.1.3 (tr.96–97)")
    print(f"   MD1 = {num(a.MD1)} kN·m trên mặt cắt thép: S_dưới = {num(r['Snc']['S_bot'], 0)}, S_trên = {num(r['Snc']['S_top'], 0)} mm³")
    print(f"   MD2 + MLL = {num(a.MD2 + a.MLL)} kN·m trên thép + cốt thép dọc (Ar = {num(a.Ar, 0)} mm²):"
          f" S_dưới = {num(r['Scr']['S_bot'], 0)}, S_trên = {num(r['Scr']['S_top'], 0)} mm³")
    print(f"   fbu cánh dưới (nén) = {num(r['f_comp'], 1)} MPa; fbu cánh trên (kéo) = {num(r['f_tens'], 1)} MPa")
    print()
    print("2. Hệ số Rb — Điều 10.1.10.2 (tr.102–103)")
    print(f"   Dc = {num(r['Dc'], 1)} mm (D3.1, thép + cốt thép dọc); λrw = 5,7·√(E/Fyc) = {num(r['lam_rw'], 1)} (pt 90)")
    if r["Rb"] == 1.0:
        print(f"   2·Dc/tw = {num(2 * r['Dc'] / a.tw, 1)} ≤ λrw → Rb = 1,0 (pt 88)")
    else:
        print(f"   2·Dc/tw = {num(2 * r['Dc'] / a.tw, 1)} > λrw; awc = {r['awc']:.3f} (pt 91)"
              f" → Rb = {r['Rb']:.4f} (pt 89, tử số đọc là awc — LOI-IN.md)")
    print()
    f = r["flb"]
    print(f"3. Oằn cục bộ cánh nén — Điều 10.8.2.2 (tr.115–116); Fyr = {num(r['Fyr'], 1)} MPa")
    if f["lam_f"] <= f["lam_pf"]:
        print(f"   λf = {f['lam_f']:.2f} ≤ λpf = {f['lam_pf']:.2f} → pt 128: Fnc = Rb·Rh·Fyc = {num(f['Fnc'], 1)} MPa")
    else:
        print(f"   λf = {f['lam_f']:.2f} > λpf = {f['lam_pf']:.2f} (λrf = {f['lam_rf']:.2f}) → pt 129: Fnc = {num(f['Fnc'], 1)} MPa")
    if fyt != a.Fyc:
        print(f"   pt 131–132 in Fyt: đã tính với Fyt và Fyc, lấy Fnc nhỏ hơn (dùng {short(f['Fy_lim'])} MPa).")
    print()
    L = r["ltb"]
    print("4. Oằn xoắn ngang — Điều 10.8.2.3 (tr.116–117)")
    print(f"   rt = {num(L['rt'], 1)} mm (pt 141, dùng Dc·tw — LOI-IN.md); Lp = {num(L['Lp'], 0)} mm (pt 136),"
          f" Lr = {num(L['Lr'], 0)} mm (pt 137); Lb = {num(a.Lb, 0)} mm, Cb = {short(a.Cb)}")
    extra = f", Fcr = {num(L['Fcr'], 1)} MPa (pt 140)" if L["eq"] == "135" else ""
    print(f"   → pt {L['eq']}: Fnc = {num(L['Fnc'], 1)} MPa{extra}")
    print()
    print(f"5. Kiểm tra TTGH cường độ (φf = 1,00): Fnc = min = {num(r['Fnc'], 1)} MPa")
    print(f"   pt 125: fbu = {num(r['f_comp'], 1)} ≤ φf·Fnc = {num(r['Fnc'], 1)} MPa: {ok(r['ok_comp'])}")
    print(f"   pt 126: fbu = {num(r['f_tens'], 1)} ≤ φf·Fnt = {num(r['Fnt'], 1)} MPa (pt 144): {ok(r['ok_tens'])}")
    print(f"   pt 93: D/tw = {num(a.D / a.tw, 1)} ≤ 150: {ok(r['pt93'])}")
    print(f"   Kết luận: {ok(r['ok_comp'] and r['ok_tens'] and r['pt93'])}")
    print()
    print("Chưa xét: ứng suất cốt thép dọc, uốn ngang bản cánh fℓ, Cb chi tiết (pt 139 cần f1, f2 — nhập --Cb).")


def cmd_steel_shear(a):
    import steel_i as si
    try:
        r = si.check_shear(a.D, a.tw, a.Fyw, a.Vu, a.d0, a.end_panel, a.longitudinal,
                           a.bfc, a.tfc, a.bft, a.tft)
    except ValueError as e:
        print(f"THIẾU SỐ LIỆU: {e}.")
        sys.exit(2)
    ok = lambda b: "ĐẠT" if b else "KHÔNG ĐẠT"
    print("Sức kháng cắt bản bụng dầm thép I — TCVN 11823-6:2017 Điều 10.9 (tr.119–121)")
    print(f"Đơn vị: mm, MPa, kN. D = {num(a.D, 0)}, tw = {num(a.tw, 1)}, Fyw = {short(a.Fyw)}, φv = 1,00 (Điều 5.4.2)")
    for n in r["notes"]:
        print(f"Lưu ý: {n}")
    print()
    print(f"1. Vp = 0,58·Fyw·D·tw = 0,58×{short(a.Fyw)}×{num(a.D, 0)}×{num(a.tw, 1)} = {num(r['Vp'] / 1e3, 1)} kN (pt 147)")
    if r["stiffened"]:
        print(f"2. Có sườn tăng cứng ngang, d0 = {num(a.d0, 0)} mm: k = 5 + 5/(d0/D)² = {r['k']:.3f} (pt 154)")
    else:
        print(f"2. Không tăng cứng: k = 5,0 (Điều 10.9.2)")
    s = (2e5 * r["k"] / a.Fyw) ** 0.5
    print(f"3. D/tw = {num(r['lam'], 1)}; √(E·k/Fyw) = {num(s, 2)}; 1,12√ = {num(1.12 * s, 1)}, 1,40√ = {num(1.40 * s, 1)}")
    print(f"   → pt {r['C_eq']}: C = {r['C']:.4f}")
    if r["C_printed"] is not None:
        print(f"   ⚠ pt 153 in có căn trên Ek/Fyw (tr.121), cho C = {r['C_printed']:.4f} — không liên tục với pt 152"
              " tại 1,40√(Ek/Fyw). Dùng dạng không căn (liên tục, như AASHTO 6.10.9.3.2); xem LOI-IN.md.")
    if "ratio148" in r:
        print(f"4. pt 148: 2·D·tw/(bfc·tfc + bft·tft) = {r['ratio148']:.3f} {'≤' if r['ratio148'] <= 2.5 else '>'} 2,5")
    print(f"   Vn theo Điều {r['case']} = {num(r['Vn'] / 1e3, 1)} kN; Vr = φv·Vn = {num(r['Vr'] / 1e3, 1)} kN (pt 145)")
    print(f"5. pt {'94' if a.longitudinal else '93'}: D/tw = {num(r['lam'], 1)} ≤ {short(r['lam_max'])}: {ok(r['dim_ok'])}")
    if "Vu" in r:
        print(f"   Vu = {num(a.Vu, 1)} kN {'≤' if r['Vu'] <= r['Vr'] else '>'} Vr = {num(r['Vr'] / 1e3, 1)} kN")
        print(f"   Kết luận: {ok(r['ok'])}")
    print()
    print("Chưa xét: thiết kế sườn tăng cứng (Điều 10.11), kiểm tra thi công pt 104, mặt cắt hộp.")


def cmd_steel_fatigue(a):
    import steel_fatigue as sf
    if a.adtt_sl is not None:
        adtt_sl, src = a.adtt_sl, "nhập trực tiếp"
    else:
        adtt_sl = sf.adtt_single_lane(a.adtt, a.lanes)
        src = f"p·ADTT = {short(sf.LANE_FRACTION[min(a.lanes, 3)])}×{short(a.adtt)} (Điều 6.1.4.2 Phần 3, {a.lanes} làn)"
    if a.n is not None:
        n, nsrc = a.n, "nhập trực tiếp"
    else:
        if a.length <= 0:
            print("THIẾU SỐ LIỆU: --member cần --length (nhịp hoặc khoảng cách, m) để tra Bảng 6.")
            sys.exit(2)
        n = sf.cycles_per_truck(a.member, a.length)
        nsrc = f"Bảng 6, {a.member}, {'khoảng cách' if a.member == 'transverse' else 'nhịp'} {short(a.length)} m"
    r = sf.check(a.category, a.delta_f, adtt_sl, n, a.combo)
    ok = "ĐẠT" if r["ok"] else "KHÔNG ĐẠT"
    print(f"Mỏi do tải trọng — chi tiết loại {a.category}, TCVN 11823-6:2017 Điều 6.1.2 (tr.36–57)")
    print(f"Δf = {short(a.delta_f)} MPa (biên độ ứng suất do xe tải mỏi, đã gồm IM 15%, chưa nhân γ)")
    print(f"ADTT_SL = {num(adtt_sl, 0)} xe/ngày ({src}); n = {short(n)} ({nsrc})")
    print()
    reason = ("chọn ép" if a.combo else
              f"ADTT_SL {'>' if r['combo'] == 'I' else '≤'} {r['adtt_inf']} (Bảng 4, loại {a.category})")
    if r["combo"] == "I":
        print(f"Mỏi I, tuổi thọ vô hạn — {reason}")
        print(f"  (ΔF)n = (ΔF)TH = {short(r['th'])} MPa (pt 2, Bảng 7)")
    else:
        print(f"Mỏi II, tuổi thọ hữu hạn — {reason}")
        print(f"  N = 365×75×n×ADTT_SL = 365×75×{short(n)}×{num(adtt_sl, 0)} = {r['N']:.3e} (pt 4)")
        print(f"  (ΔF)n = (A/N)^(1/3) = ({r['A']:.3e}/{r['N']:.3e})^(1/3) = {num(r['finite'], 1)} MPa (pt 3, Bảng 5)")
    print(f"Công thức:  γ·Δf ≤ (ΔF)n (pt 1)")
    print(f"Thay số:    {short(r['gamma'])}×{short(a.delta_f)} = {num(r['demand'], 1)} ; (ΔF)n = {num(r['resist'], 1)} MPa")
    print(f"Kết luận:   {num(r['demand'], 1)} {'≤' if r['ok'] else '>'} {num(r['resist'], 1)} → {ok}"
          f" (tỷ số {r['ratio']:.2f})")
    print()
    print("Lưu ý: cấu kiện FCM phải dùng Mỏi I với tuổi thọ hữu hạn (Điều 6.1.2.3) — dùng --combo và kiểm tra tay.")
    print("Chỉ áp dụng cho chi tiết chịu kéo thực (Điều 6.1.2.1). Δf lấy từ ΔM mỏi của lệnh hl93/continuous"
          " nhân g một làn (chia 1,20) rồi chia mô đun mặt cắt liên hợp ngắn hạn.")


def cmd_steel_stud(a):
    import steel_details as sd
    Ec = a.Ec if a.Ec is not None else sd.concrete_Ec(a.fc, a.wc)
    ec_src = "nhập" if a.Ec is not None else f"pt (8) Phần 5, K1 = 1, wc = {short(a.wc)} kg/m³"
    chan = None
    if a.channel_L is not None:
        if a.channel_tf is None or a.channel_tw is None:
            print("THIẾU SỐ LIỆU: neo thép U cần --channel-L, --channel-tf, --channel-tw (mm).")
            sys.exit(2)
        chan = dict(tf=a.channel_tf, tw=a.channel_tw, Lc=a.channel_L)
    elif a.d is None or a.h is None:
        print("THIẾU SỐ LIỆU: neo đinh cần --d và --h (mm); neo thép U dùng --channel-L/-tf/-tw.")
        sys.exit(2)
    nac = None
    if (a.nac_As is None) != (a.nac_fsr is None):
        print("THIẾU SỐ LIỆU: neo bổ sung pt 169 cần cả --nac-As (mm²) và --nac-fsr (MPa).")
        sys.exit(2)
    if a.nac_As is not None:
        nac = dict(As=a.nac_As, fsr=a.nac_fsr)
    r = sd.check_studs(a.d, a.h, a.n_row, a.fc, Ec, a.bs, a.ts, a.steel_force, a.Vf * 1e3, a.Q, a.I,
                       a.adtt_sl, a.cycles, a.pitch, a.Fu, a.continuous, a.row_spacing,
                       channel=chan, nac=nac)
    ok = lambda b: "ĐẠT" if b else "KHÔNG ĐẠT"
    if chan:
        print("Neo thép U chống cắt — TCVN 11823-6:2017 Điều 10.10 (tr.122–128), cầu thẳng (Ffat = Fp = FT = 0)")
        print(f"Lc = W = {short(a.channel_L)} mm, tf = {short(a.channel_tf)} mm, tw = {short(a.channel_tw)} mm,"
              f" {a.n_row} neo/mặt cắt, f'c = {short(a.fc)} MPa, Ec = {num(Ec, 0)} MPa ({ec_src})")
    else:
        print("Neo đinh chống cắt — TCVN 11823-6:2017 Điều 10.10 (tr.122–127), cầu thẳng (Ffat = Fp = FT = 0)")
        print(f"d = {short(a.d)} mm, h = {short(a.h)} mm, {a.n_row} neo/hàng, f'c = {short(a.fc)} MPa, Ec = {num(Ec, 0)} MPa ({ec_src})")
    print()
    print("1. Cấu tạo (Điều 10.10.1.1, 10.10.1.3)")
    if chan:
        print("   Neo U: kiểm tay mép cánh tới neo ≥ 25 mm, bê tông phủ ≥ 50 mm, ngàm ≥ 50 mm vào bản.")
    else:
        print(f"   h/d = {a.h / a.d:.2f} ≥ 4,0: {ok(r['h_d_ok'])}")
        if "transverse_ok" in r:
            print(f"   cự ly ngang tim–tim = {short(a.row_spacing)} ≥ 4d = {short(4 * a.d)} mm: {ok(r['transverse_ok'])}")
        print("   Còn kiểm tay: mép cánh tới neo ≥ 25 mm, bê tông phủ trên neo ≥ 50 mm, neo ngàm ≥ 50 mm vào bản.")
    print()
    print("2. Mỏi — bước neo (pt 158–168)")
    if chan and r["combo"] == "I":
        print(f"   ADTT_SL = {num(a.adtt_sl, 0)} ≥ 1850 → Mỏi I: Zr = 368·W = {num(r['Zr'] / 1e3, 2)} kN (pt 166)")
    elif chan:
        print(f"   ADTT_SL = {num(a.adtt_sl, 0)} < 1850 → Mỏi II: N = 365×75×{short(a.cycles)}×{num(a.adtt_sl, 0)} = {r['N']:.3e} (pt 4)")
        print(f"   B = 1641 − 189·log N = {r['alpha']:.1f} (pt 168); Zr = B·W = {num(r['Zr'] / 1e3, 2)} kN"
              " (pt 167, w hiểu là W — xem LOI-IN)")
    elif r["combo"] == "I":
        print(f"   ADTT_SL = {num(a.adtt_sl, 0)} ≥ 960 → Mỏi I: Zr = 38·d² = {num(r['Zr'] / 1e3, 2)} kN (pt 163)")
    else:
        print(f"   ADTT_SL = {num(a.adtt_sl, 0)} < 960 → Mỏi II: N = 365×75×{short(a.cycles)}×{num(a.adtt_sl, 0)} = {r['N']:.3e} (pt 4)")
        print(f"   α = 238 − 29,5·log N = {r['alpha']:.2f} (pt 165); Zr = α·d² = {num(r['Zr'] / 1e3, 2)} kN (pt 164)")
    print(f"   Vsr = Vf·Q/I = {num(a.Vf, 1)}e3×{a.Q:.3e}/{a.I:.3e} = {num(r['Vsr'], 1)} N/mm (pt 159–160)")
    lim = "p ≤ 600 mm" if chan else f"giới hạn 6d = {num(r['p_min'], 0)} ≤ p ≤ 600 mm"
    print(f"   p ≤ n·Zr/Vsr = {num(r['p_req'], 0)} mm (pt 158); {lim} → p ≤ {num(r['p_max'], 0)} mm")
    if a.pitch is not None:
        print(f"   p chọn = {num(a.pitch, 0)} mm: {ok(r['pitch_ok'])}")
    if r["p_max"] < r["p_min"]:
        print("   ⚠ bước neo yêu cầu < 6d: tăng số neo mỗi hàng hoặc đường kính.")
    print()
    print("3. Cường độ (pt 170–181)")
    if chan:
        print(f"   Qn = 0,3·(tf + 0,5·tw)·Lc·√(f'c·Ec) = {num(r['Qn'] / 1e3, 1)} kN (pt 182)")
    else:
        print(f"   Qn = min(0,5·Asc·√(f'c·Ec), Asc·Fu) = min({num(r['Qn_conc'] / 1e3, 1)}, {num(r['Qn_steel'] / 1e3, 1)})"
              f" = {num(r['Qn'] / 1e3, 1)} kN (pt 181, Fu = {short(a.Fu)} MPa)")
    print(f"   Qr = φsc·Qn = 0,85×{num(r['Qn'] / 1e3, 1)} = {num(r['Qr'] / 1e3, 1)} kN (pt 170)")
    print(f"   P1p = 0,85·f'c·bs·ts = {num(r['P1p'] / 1e3, 0)} kN (pt 173); P2p = {num(r['P2p'] / 1e3, 0)} kN (pt 174)")
    print(f"   P = Pp = {num(r['Pp'] / 1e3, 0)} kN (pt 172) → n ≥ P/Qr = {r['n_req']} neo"
          " giữa điểm M+ max và điểm M = 0 / đầu dầm (pt 171)")
    if a.continuous:
        print(f"   Liên tục, liên hợp ở M âm: Pn = min(P1n = {num(a.steel_force / 1e3, 0)}, P2n = 0,45·f'c·bs·ts ="
              f" {num(r['P2n'] / 1e3, 0)}) = {num(r['Pn'] / 1e3, 0)} kN (pt 178–179)")
        print(f"   PT = Pp + Pn = {num(r['PT'] / 1e3, 0)} kN (pt 177) → n ≥ {r['n_req_T']} neo"
              " giữa điểm M+ max và tim gối giữa (pt 176)")
    if "nAC" in r:
        print()
        print("4. Neo bổ sung tại điểm đổi dấu mô men do tĩnh tải (Điều 10.10.3, tr.125)")
        print(f"   nAC = As·fsr/Zr = {num(a.nac_As, 0)}×{short(a.nac_fsr)}/{num(r['Zr'], 0)} = {r['nAC']:.2f}"
              f" → {r['nAC_req']} neo (pt 169)")
        print("   Đặt trong phạm vi 1/3 bề rộng bản cánh có hiệu (Điều 6.2.6 Phần 4) về mỗi bên điểm đổi dấu.")
    print()
    print("Vf là biên độ lực cắt đứng do tổ hợp mỏi (đã nhân γ Mỏi I/II của Bảng 3 Phần 3 và IM 15%).")
    print("Chưa xét: cầu cong (Ffat, Fp, FT).")


def cmd_steel_stiffener(a):
    import steel_details as sd
    import steel_i as si
    ok = lambda b: "ĐẠT" if b else "KHÔNG ĐẠT"
    if a.kind == "bearing":
        if a.Ru is None:
            print("THIẾU SỐ LIỆU: sườn gối cần --Ru (phản lực gối tính toán, kN).")
            sys.exit(2)
        r = sd.bearing_stiffener(a.D, a.tw, a.Fyw, a.bt, a.tp, a.Fys, a.Ru * 1e3, a.clip,
                                 a.pairs, a.spacing, a.bf)
        print("Sườn tăng cứng gối — TCVN 11823-6:2017 Điều 10.11.2 (tr.131–132)")
        print(f"{a.pairs} cặp sườn hàn hai bên bản bụng, bt = {short(a.bt)}, tp = {short(a.tp)} mm, Fys = {short(a.Fys)} MPa;"
              f" D = {num(a.D, 0)}, tw = {short(a.tw)} mm")
        for n in r["notes"]:
            print(f"Lưu ý: {n}")
        print(f"1. pt 196: bt = {short(a.bt)} ≤ 0,48·tp·√(E/Fys) = {num(r['bt_max'], 1)} mm: {ok(r['ok196'])}")
        print(f"2. Tựa: Apn = 2×{a.pairs}×(bt − {short(a.clip)})×tp = {num(r['Apn'], 0)} mm²;"
              f" (Rsb)r = 1,0×1,4·Apn·Fys = {num(r['Rsb_r'] / 1e3, 1)} kN (pt 197–198)")
        print(f"   Ru = {num(a.Ru, 1)} ≤ {num(r['Rsb_r'] / 1e3, 1)} kN: {ok(r['ok_bearing'])}")
        wf = f", dải bụng nhân Fyw/Fys = {r['web_factor']:.3f}" if r["web_factor"] < 1 else ""
        print(f"3. Cột (10.11.2.4): dải bản bụng {num(r['strip'], 0)} mm (9tw mỗi bên){wf}; Ag = {num(r['Ag'], 0)} mm²,"
              f" I = {r['I']:.4e} mm⁴, r = {num(r['rs'], 1)} mm")
        print(f"   KL = 0,75D = {num(r['KL'], 0)} mm, KL/r = {num(r['slender'], 1)}; Pe = π²E·Ag/(KL/r)² = {num(r['Pe'] / 1e3, 0)} kN (pt 25)")
        print(f"   P0 = Fys·Ag = {num(r['P0'] / 1e3, 0)} kN (Q = 1); Pe/P0 = {r['Pe'] / r['P0']:.2f} → pt {r['eq_Pn']}:"
              f" Pn = {num(r['Pn'] / 1e3, 0)} kN; Pr = 0,90·Pn = {num(r['Pr'] / 1e3, 0)} kN")
        print(f"   Ru = {num(a.Ru, 1)} ≤ Pr: {ok(r['ok_axial'])}")
        print(f"Kết luận: {ok(r['ok'])}")
        print("Chưa xét: mối hàn sườn–bụng truyền Ru, mặt cắt lai tại trụ (dải bụng loại bỏ khi Fyw < 0,7 Fy cánh).")
        return
    if a.d0 is None or a.bf is None:
        print("THIẾU SỐ LIỆU: sườn trung gian cần --d0 (khoang kề nhỏ hơn) và --bf (bề rộng cánh nén).")
        sys.exit(2)
    Vu = Vn = C = None
    if a.Vu is not None:
        if None in (a.bfc, a.tfc, a.bft, a.tft):
            print("THIẾU SỐ LIỆU: có --Vu thì cần --bfc --tfc --bft --tft để tính Vn của khoang (pt 148–155).")
            sys.exit(2)
        s = si.check_shear(a.D, a.tw, a.Fyw, a.Vu, a.d0, False, False, a.bfc, a.tfc, a.bft, a.tft)
        Vu, Vn, C = a.Vu * 1e3, s["Vn"], s["C"]
    if (a.long_bl is None) != (a.long_Il is None):
        print("THIẾU SỐ LIỆU: khoang có sườn dọc (pt 195) cần cả --long-bl (mm) và --long-Il (mm⁴).")
        sys.exit(2)
    r = sd.transverse_stiffener(a.D, a.tw, a.Fyw, a.bt, a.tp, a.Fys, a.d0, a.bf, not a.single, Vu, Vn, C,
                                a.long_bl, a.long_Il)
    side = "một bên (It quanh mặt tiếp xúc)" if a.single else "hai bên (It quanh giữa bản bụng)"
    print("Sườn tăng cứng ngang trung gian — TCVN 11823-6:2017 Điều 10.11.1 (tr.128–130)")
    print(f"Sườn {side}: bt = {short(a.bt)}, tp = {short(a.tp)} mm, Fys = {short(a.Fys)}; D = {num(a.D, 0)},"
          f" tw = {short(a.tw)}, d0 = {num(a.d0, 0)} mm")
    print(f"1. pt 183: bt ≥ 50 + D/30 = {num(r['bt_min'], 1)} mm: {ok(r['ok183'])}")
    print(f"   pt 184: 16·tp = {num(16 * a.tp, 0)} ≥ bt ≥ 0,25·bf = {num(0.25 * a.bf, 1)} mm: {ok(r['ok184'])}")
    print(f"2. J = 2,5/(d0/D)² − 2,0 ≥ 0,5 → {r['J']:.3f} (pt 189); It1 = b·tw³·J = {r['It1']:.4e} mm⁴ (pt 187, b = {num(r['b'], 0)})")
    print(f"   Fcrs = 0,31E/(bt/tp)² ≤ Fys → {num(r['Fcrs'], 1)} MPa (pt 190); ρt = {r['rho_t']:.3f};"
          f" It2 = D⁴ρt^1,3/40·(Fyw/E)^1,5 = {r['It2']:.4e} mm⁴ (pt 188)")
    if r["tension"]:
        print(f"   Vu = {num(a.Vu, 1)} kN > φv·Vcr = {num(r['Vcr'] / 1e3, 1)} kN → khoang dùng trường kéo; ρw = {r['rho_w']:.3f}")
    elif a.Vu is not None:
        print(f"   Vu = {num(a.Vu, 1)} kN ≤ φv·Vcr = {num(r['Vcr'] / 1e3, 1)} kN → không cần trường kéo")
    else:
        print("   Không nhập --Vu: coi khoang không dùng trường kéo.")
    print(f"3. It = {r['It']:.4e} mm⁴ ≥ It,yêu cầu = {r['It_req']:.4e} mm⁴ (pt {r['eq']}): {ok(r['okI'])}")
    if r["eq"] == "192":
        print("   ⚠ pt 192 bản in ghi \"Nếu khác\" không nêu điều kiện; đọc là khi It2 ≤ It1 (AASHTO 6.10.11.1.3), xem LOI-IN.md.")
    if "It195" in r:
        print(f"4. Khoang có sườn dọc: It ≥ (bt/bλ)·(D/(3,0·do))·Iλ = ({short(a.bt)}/{short(a.long_bl)})·"
              f"({num(a.D, 0)}/(3×{num(a.d0, 0)}))·{a.long_Il:.3e} = {r['It195']:.4e} mm⁴ (pt 195): {ok(r['ok195'])}")
    print(f"Kết luận: {ok(r['ok'])}")
    print("Chưa xét: khoảng cách đầu mối hàn 4tw–6tw (Điều 10.11.1.1)."
          + ("" if "It195" in r else " Khoang có sườn dọc: thêm --long-bl --long-Il (pt 195)."))


def cmd_bearing_elastomer(a):
    import elastomer as el
    if a.D is None and (a.L is None or a.W is None):
        print("THIẾU SỐ LIỆU: cần --L và --W (gối chữ nhật) hoặc --D (gối tròn).")
        sys.exit(2)
    b = el.Bearing(hri=a.hri, n_inner=a.n_inner, cover_top=a.cover, cover_bot=a.cover_bot
                   if a.cover_bot is not None else a.cover, hs=a.hs, G=a.G, Fy=a.Fy, L=a.L, W=a.W,
                   D=a.D, dFTH=a.dFTH, si_ban_in=a.si_ban_in, b_net=a.b_net)
    if a.method == "B":
        r = el.method_b(b, a.P_st * 1e3, a.P_cy * 1e3, a.theta_st, a.theta_cy, a.delta_st, a.delta_cy,
                        a.theta_doc_st, a.theta_doc_cy, not a.no_ext_plates, a.restrained,
                        a.pt59, a.fixed)
    else:
        r = el.method_a(b, (a.P_st + a.P_cy) * 1e3, a.P_cy * 1e3, a.delta_st + a.delta_cy,
                        a.ptfe, a.shear_prevented, a.h_total, a.eps_layer)
    print(el.format_report(r))


def cmd_pile(a):
    import piles as pl
    layers = [pl.parse_layer(s) for s in a.layer]
    tip = pl.parse_layer("h=0 type=_ " + a.tip) if a.tip else None
    if tip:
        tip.pop("h"); tip.pop("type")
    if a.kind == "driven":
        r = pl.driven_pile(layers, a.D, a.shape, displacement=not a.non_displacement,
                           omega_deg=a.omega, tip=tip, sigma0=a.sigma0, K_sc=a.Ksc)
        print("Cọc đóng — TCVN 11823-10:2017 Điều 7.3.8.6 (tr.76–88), φ theo Bảng 9 (tr.33–34)")
    else:
        r = pl.drilled_shaft(layers, a.D, sigma0=a.sigma0, fc=a.fc, tip=tip, single_shaft=a.single)
        print("Cọc khoan nhồi — TCVN 11823-10:2017 Điều 8.3.5 (tr.106–111), φ theo Bảng 10 (tr.36)")
    print(f"D = {short(a.D)} mm, dài = {num(sum(l['h'] for l in layers), 0)} mm, {len(layers)} lớp")
    print()
    print(f"{'Lớp':>3} {'z (mm)':>15} {'pp':>8} {'qs MPa':>8} {'Rs kN':>9} {'φ':>5} {'φRs kN':>9}")
    for L in r["layers"]:
        m = L.get("method") or L.get("type")
        phi = "—" if L["phi"] is None else f"{L['phi']:.2f}"
        print(f"{L['i']:>3} {num(L['z_top'], 0):>7}–{num(L['z_bot'], 0):<7} {m:>8} {L['qs']:>8.4f} "
              f"{L['Rs'] / 1e3:>9.1f} {phi:>5} {L['RR'] / 1e3:>9.1f}")
    print()
    print(pl.format_report(r))
    print()
    print(f"Rs = {num(r['Rs'] / 1e3)} kN; Rp = {num(r['Rp'] / 1e3)} kN; Rn = {num(r['Rn'] / 1e3)} kN")
    print(f"RR = φqs·Rs + φqp·Rp = {num(r['RR'] / 1e3)} kN; nhổ RR,up = {num(r['RR_uplift'] / 1e3)} kN")
    if a.Pu is not None:
        print(f"Pu = {num(a.Pu)} kN ≤ RR: {'ĐẠT' if a.Pu * 1e3 <= r['RR'] else 'KHÔNG ĐẠT'}")
    print("Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")


def cmd_ps_loss(a):
    import ps_loss as psl
    """Mất mát dự ứng suất — Phần 5, Điều 9.5 (tr.89–96); Bảng 6 tr.85."""
    try:
        st = psl.steel_props(a.grade)
        Ep = a.Ep or st["Ep"]
        Eci = a.Eci or psl.ec(a.fci, a.wc)
        parts, warns = [], []
        if a.post:
            fr = psl.friction_loss(a.fpj, a.x, a.alpha, duct=a.duct, mu=a.mu,
                                   deviator=a.deviator)
            if a.fcgp is None:
                raise psl.ValueRange("kéo sau cần --fcgp (pt 126)")
            es = psl.es_posttensioned(Ep, Eci, a.fcgp, a.N, slab=a.slab)
            parts += [fr, es]
            fpi = a.fpj
        else:
            es = psl.es_pretensioned(Ep, Eci, a.fcgp, fpbt=a.fpbt, Aps=a.Aps, Ag=a.Ag,
                                     Ig=a.Ig, e=a.e, Mg=(a.Mg or 0.0) * 1e6)
            parts.append(es)
            fpi = a.fpbt
        if a.method == "approx":
            lt = psl.lt_approximate(fpi, a.Aps, a.Ag, a.H, a.fci, composite=not a.noncomposite)
            if a.post:
                lt["warnings"].append("⚠ pt (127) phiên cho cấu kiện căng trước (9.5.3); với kéo sau "
                                      "chỉ là ước lượng sơ bộ, fpi lấy = fpj.")
        else:
            if a.post:
                raise psl.ValueRange("refined trong script chỉ phiên cho dầm kéo trước (9.5.4.2–9.5.4.4)")
            Ec = a.Ec or psl.ec(a.fc, a.wc)
            lt = psl.refined_pretensioned(
                ti=a.ti, td=a.td, tf=a.tf, H=a.H, VS=a.VS, fci=a.fci,
                Ep=Ep, Eci=Eci, Ec=Ec, Aps=a.Aps, Ag=a.Ag, Ig=a.Ig, epg=a.e,
                Ac=a.Ac or a.Ag, Ic=a.Ic or a.Ig, epc=a.epc if a.epc is not None else a.e,
                fcgp=es["fcgp"], fpt=es["fpt"], fpy=st["fpy"], dfcd=a.dfcd,
                Ad=a.Ad, Ecdeck=a.Ecdeck or 0.0, ed=a.ed, eps_ddf=a.eps_ddf,
                psi_d_fd=a.psi_d)
        parts.append(lt)
        tot = psl.total_loss(es["dfpES"], lt["dfpLT"],
                             dfpF=parts[0]["dfpF"] if a.post else 0.0,
                             dfpA=a.dfpA, post=a.post)
        parts.append(tot)
        fpe = fpi - tot["dfpT"]
        chk = psl.stress_limits("post" if a.post else "pre", st["fpu"], st["fpy"],
                                kind=st["kind"], fpbt=None if a.post else a.fpbt,
                                fpj=a.fpj if a.post else None, fpe=fpe)
        parts.append(chk)
    except psl.ValueRange as err:
        print(f"THIẾU / NGOÀI PHẠM VI: {err}")
        sys.exit(2)
    print(f"Mất mát dự ứng suất — {'kéo sau' if a.post else 'kéo trước'}, "
          f"ΔfpLT {'gần đúng 9.5.3' if a.method == 'approx' else 'chính xác 9.5.4'} (Phần 5)")
    print(f"Thép {a.grade}: fpu = {num(st['fpu'], 0)} ; fpy = {num(st['fpy'], 0)} ; "
          f"Ep = {num(Ep, 0)} ; Eci = {num(Eci, 0)} MPa")
    for r in parts:
        for s in r["steps"]:
            v = s["value"]
            vs = f"{v:.3e}" if abs(v) < 1e-2 and v != 0 else num(v, 3 if abs(v) < 10 else 2)
            print(f"  {s['name']:<24} = {vs:>12}   {s['expr'][:60]}  [{s['ref']}]")
        warns += r["warnings"]
    print(f"Kết quả:  ΔfpT = {num(tot['dfpT'])} MPa ; fpe = {num(fpi)} − {num(tot['dfpT'])} "
          f"= {num(fpe)} MPa")
    for c in chk["checks"]:
        print(f"Bảng 6:   {c['item']} = {num(c['f'])} ≤ {num(c['limit'])} MPa → "
              f"{'ĐẠT' if c['ok'] else 'KHÔNG ĐẠT'}")
    for w in dict.fromkeys(warns):
        print(f"Lưu ý:    {w}")
    print("Bản nháp kỹ thuật — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")


def _print_steps(title, r):
    print(title)
    for s in r["buoc"]:
        v = s["gia_tri"]
        tail = f" = {v:.5g}" if isinstance(v, float) else ""
        print(f"   [{s['nhan']}] {s['noi_dung']}{tail}")
    if r["ket_luan"]:
        print(f"   → {r['ket_luan'].upper()}")
    print()


def cmd_footing(a):
    import footing as fd
    B, L, Df = a.B * 1e3, a.L * 1e3, a.Df * 1e3                      # m -> mm
    Dw = None if a.Dw is None else a.Dw * 1e3
    V, H, Vu, Hu = (None if x is None else x * 1e3 for x in (a.V, a.H, a.Vu, a.Hu))   # kN -> N
    # e (mm) = M (kN·m) / Vu (kN) × 1000, hoặc nhập trực tiếp --eB/--eL (m)
    eB = a.MB / a.Vu * 1e3 if (a.MB is not None and a.Vu) else (a.eB or 0.0) * 1e3
    eL = a.ML / a.Vu * 1e3 if (a.ML is not None and a.Vu) else (a.eL or 0.0) * 1e3
    print(f"Móng nông — TCVN 11823-10:2017 Điều 6. B = {a.B:g} m, L = {a.L:g} m, Df = {a.Df:g} m,"
          f" eB = {eB:.0f} mm, eL = {eL:.0f} mm")
    print()
    warns = []
    r = fd.eccentricity_check(B, L, eB, eL, ground=a.ground)
    _print_steps("1. Lệch tâm (Điều 6.3.3, tr.61)", r)
    if a.ground == "rock":
        print("Nền đá: sức kháng nén theo 6.3.2 (RMR/thử tải) — script không tính.")
        return
    if a.method_q in ("spt", "cpt"):
        r = fd.bearing_semi_empirical(B, L, Df, a.N160 if a.method_q == "spt" else a.qc, a.method_q,
                                      Dw=Dw, eB=eB, eL=eL, method=a.phi_b or "meyerhof", Vu=Vu)
    else:
        r = fd.bearing_resistance(B, L, Df, c=a.c, phi=a.phi, rho=a.rho, Dw=Dw, eB=eB, eL=eL,
                                  H=H or 0.0, V=V, theta_deg=a.theta, use_dq=a.use_dq,
                                  local_shear=a.local_shear, method=a.phi_b, Vu=Vu)
    _print_steps("2. Sức kháng nén (pt 27–49)", r)
    warns += r["canh_bao"]
    if Hu is not None:
        Vs = (a.V_slide * 1e3) if a.V_slide is not None else (V if V is not None else Vu)
        rs = fd.sliding_resistance(Vs, Hu, soil=a.soil, phi_f=a.phi if a.soil == "sand" else None,
                                   precast=a.precast, Su=a.c if a.soil == "clay" else None,
                                   A_eff=r["A_eff"], pad=a.pad, Rep=(a.Rep or 0.0) * 1e3)
        _print_steps("3. Trượt (pt 50–51)", rs)
        warns += rs["canh_bao"]
    if a.Es is not None:
        q0 = (a.q0 if a.q0 is not None else (V / r["A_eff"] if V else None))
        if q0 is None:
            print("THIẾU SỐ LIỆU: lún cần --q0 (MPa) hoặc --V (kN, Sử dụng I).")
            sys.exit(2)
        rl = fd.elastic_settlement(q0, B, L, a.Es, a.nu, rigid=a.rigid, eB=eB, eL=eL, S_allow=a.S_allow)
        _print_steps("4. Lún đàn hồi đất rời (pt 10, Bảng 13)", rl)
        warns += rl["canh_bao"]
    for w in dict.fromkeys(warns):
        print(f"⚠ {w}")


def cmd_rc_column(a):
    import math
    import rc_column as rc

    def _parse_bars(s):
        out = []
        for item in s.split(","):
            As, d = item.split(":")
            out.append((float(As), float(d)))
        return out

    # --- mặt cắt ---
    if a.D is not None:
        if a.n is None or a.db is None:
            print("THIẾU SỐ LIỆU: mặt cắt tròn cần --n --db --cover.")
            sys.exit(2)
        sec = rc.circle_section(a.D, a.n, a.db, a.cover)
        desc = f"tròn D = {a.D:g} mm, {a.n}Ø{a.db:g}, lớp bảo vệ {a.cover:g} mm"
    else:
        if a.b is None or a.h is None:
            print("THIẾU SỐ LIỆU: cần --b --h (chữ nhật) hoặc --D (tròn).")
            sys.exit(2)
        if a.bars:
            sec = rc.rect_section(a.b, a.h, _parse_bars(a.bars),
                                  _parse_bars(a.bars_y) if a.bars_y else None, n_bars=a.n, db=a.db)
            desc = f"chữ nhật {a.b:g}×{a.h:g} mm, lớp thép (As:d) = {a.bars}"
        elif a.n is not None and a.db is not None:
            lx, ly, _ = rc.rect_perimeter_bars(a.b, a.h, a.n, a.db, a.cover)
            sec = rc.rect_section(a.b, a.h, lx, ly, n_bars=a.n, db=a.db)
            desc = f"chữ nhật {a.b:g}×{a.h:g} mm, {a.n}Ø{a.db:g} theo chu vi, lớp bảo vệ {a.cover:g} mm"
        else:
            print("THIẾU SỐ LIỆU: chữ nhật cần --bars \"As:d,...\" hoặc --n --db --cover.")
            sys.exit(2)
    Pu = a.Pu * 1e3                                       # kN -> N
    Mux = abs(a.Mu) * 1e6                                 # kN·m -> N·mm
    Muy = abs(a.Muy or 0.0) * 1e6
    Mus = abs(a.Mus or 0.0) * 1e6
    print(f"Cột BTCT — TCVN 11823-5:2017 Điều 7.4. {desc}; f'c = {a.fc:g} MPa, fy = {a.fy:g} MPa, "
          f"đai {'xoắn' if a.tie == 'spiral' else 'thường'}")
    print(f"Ag = {sec['Ag']:.0f} mm², Ast = {sec['Ast']:.0f} mm²; Pu = {a.Pu:g} kN, Mu = {a.Mu:g} kN·m"
          + (f", Muy = {a.Muy:g} kN·m" if a.Muy else ""))
    print()
    warns, verdicts = [], []

    r = rc.reinforcement_limits(sec, a.fc, a.fy)
    _print_steps("1. Giới hạn cốt thép (Điều 7.4.2, tr.50–51)", r)
    warns += r["canh_bao"]; verdicts.append(r["ket_luan"])

    r = rc.axial_resistance(sec, a.fc, a.fy, a.tie, Pu=Pu)
    _print_steps("2. Sức kháng dọc trục (Điều 7.4.4, pt 43–45)", r)
    warns += r["canh_bao"]; verdicts.append(r["ket_luan"])

    Mcx, Mcy = Mux + Mus, Muy
    if a.lu is not None:
        kw = dict(K=a.K, sway=a.sway, M1M2=a.M1M2, transverse=a.transverse, betad=a.betad, Ec=a.Ec,
                  K_braced=a.K_braced,
                  sumPu=None if a.sumPu is None else a.sumPu * 1e3,
                  sumPe=None if a.sumPe is None else a.sumPe * 1e3)
        for ax, M2b, M2s in (("x", Mux, Mus), ("y", Muy, 0.0)):
            if ax == "y" and (not Muy or sec["shape"] == "circle"):
                continue
            s = rc.slenderness(sec, a.fc, Pu, a.lu * 1e3, axis=ax, **kw)
            Mc = rc.magnified_moment(M2b, M2s, s["delta_b"], s["delta_s"])
            s["buoc"].append({"nhan": "Phần 4 pt 1, tr.25",
                              "noi_dung": f"Mc = δb·M2b + δs·M2s = {s['delta_b']:.3f}×{M2b / 1e6:.1f} + "
                                          f"{s['delta_s']:.3f}×{M2s / 1e6:.1f} (kN·m)",
                              "gia_tri": Mc / 1e6})
            _print_steps(f"3{ax}. Độ mảnh gần đúng (Điều 7.4.3; Phần 4 Điều 5.3.2.2.2) — trục {ax}", s)
            warns += s["canh_bao"]; verdicts.append(s["ket_luan"])
            if ax == "x":
                Mcx = Mc
            else:
                Mcy = Mc
    if sec["shape"] == "circle" and Mcy:
        Mcx = math.hypot(Mcx, Mcy)
        warns.append("Mặt cắt tròn: dùng M = √(Mx² + My²) (đối xứng trục); 7.4.5 chỉ cho mặt cắt không tròn.")
        Mcy = 0.0
    if Mcy and sec["shape"] == "rect":
        r = rc.biaxial(sec, a.fc, a.fy, Pu, Mcx, Mcy, a.tie)
        _print_steps("4. Uốn hai chiều (Điều 7.4.5, pt 46–48)", r)
    else:
        r = rc.check_uniaxial(sec, a.fc, a.fy, Pu, Mcx, a.tie, "x")
        _print_steps("4. Biểu đồ tương tác P–M, tương thích biến dạng (Điều 7.2, 7.4)", r)
    warns += r["canh_bao"]; verdicts.append(r["ket_luan"])

    if a.tie == "spiral" and a.Dc is not None:
        Ac = math.pi * a.Dc ** 2 / 4
        r = rc.spiral_min(sec["Ag"], Ac, a.fc, a.fyh or a.fy, rho_s=a.rho_s)
        _print_steps("5. Đai xoắn tối thiểu (Điều 7.4.6, pt 49)", r)
        warns += r["canh_bao"]; verdicts.append(r["ket_luan"])

    if a.out_csv:
        curve = rc.interaction(sec, a.fc, a.fy, a.tie, "x")
        rc.write_csv(a.out_csv, curve)
        print(f"Đã ghi {len(curve['points'])} điểm tương tác (trục x) vào {a.out_csv}")
    vs = [v for v in verdicts if v]
    print(f"KẾT LUẬN CHUNG: {'ĐẠT' if all(v == 'Đạt' for v in vs) else 'KHÔNG ĐẠT'}")
    for w in dict.fromkeys(warns + [rc.W_NOTE]):
        print(f"⚠ {w}")


def cmd_earth_pressure(a):
    import earth_pressure as ep
    H = a.H * 1e3                                              # m -> mm
    Dw = None if a.Dw is None else a.Dw * 1e3
    rho = a.gamma * 1e3 / ep.G                                 # kN/m³ -> kg/m³ (ρ = γ/g)
    rho_sat = None if a.gamma_sat is None else a.gamma_sat * 1e3 / ep.G
    qs = (a.qs or 0.0) * 1e-3                                  # kPa -> MPa
    c = (a.c or 0.0) * 1e-3                                    # kPa -> MPa
    print(f"Áp lực đất ngang — TCVN 11823-3:2017 Điều 10. H = {a.H:g} m, φ = {a.phi:g}°, δ = {a.delta:g}°,"
          f" β = {a.beta:g}°, θ = {a.theta:g}°, γ = {a.gamma:g} kN/m³ (ρ = {rho:.0f} kg/m³)"
          + (f", Dw = {a.Dw:g} m" if a.Dw is not None else "")
          + (f", q_s = {a.qs:g} kPa" if a.qs else ""))
    print()
    warns = []
    heq = 0.0
    if a.ls and a.case != "passive":
        rl = ep.heq_ls(H, a.ls, (a.ls_dist or 0.0) * 1e3)
        heq = rl["heq"]
        _print_steps(f"LS — chiều cao đất tương đương ({'Bảng 22' if a.ls == 'abutment' else 'Bảng 23'})", rl)
        warns += rl["canh_bao"]
    cases = ["active", "at-rest", "passive"] if a.case == "all" else [a.case]
    title = {"active": "Chủ động k_a (pt 25–26)", "at-rest": "Tĩnh k_o (pt 23–24)", "passive": "Bị động k_p (10.5.4)"}
    for n, cs in enumerate(cases, 1):
        if cs == "active":
            rk = ep.ka_coulomb(a.phi, a.delta, a.beta, a.theta)
        elif cs == "at-rest":
            rk = ep.ko(a.phi, a.OCR)
            if a.beta or a.theta != 90:
                warns.append("k_o (pt 23–24) không có tham số β, θ — kiểm lại khi đắp dốc / lưng nghiêng.")
        elif a.kp_curve is not None:
            ratio = a.kp_ratio if a.kp_ratio is not None else -a.delta / a.phi
            rk = ep.kp_figure(a.kp_curve, a.phi, ratio, a.kp_R)
        else:
            rk = ep.kp_coulomb(a.phi, a.delta, a.beta, a.theta)
        warns += rk["canh_bao"]
        k = rk["k"]
        passive = cs == "passive"
        r = ep.lateral_resultant(k, rho, H, Dw=Dw, rho_sat=rho_sat,
                                 qs=0.0 if passive else qs, heq=0.0 if passive else heq,
                                 c=c if passive else 0.0)
        warns += r["canh_bao"]
        _print_steps(f"{n}. {title[cs]}", rk)
        _print_steps(f"   Biểu đồ áp lực (pt 22, 10.3{', 38' if qs and not passive else ''}"
                     f"{', 45' if heq and not passive else ''}{', 27' if c and passive else ''})", r)
        print(f"   {'Thành phần':<34}{'P (kN/m)':>10}{'y (m)':>9}{'M đáy (kN·m/m)':>16}")
        for cp in r["thanh_phan"]:
            print(f"   {cp['ten']:<34}{cp['P']:>10.2f}{cp['y'] / 1e3:>9.3f}{cp['P'] * cp['y'] / 1e3:>16.2f}")
        print(f"   {'TỔNG':<34}{r['P']:>10.2f}{r['y'] / 1e3:>9.3f}{r['M'] / 1e3:>16.2f}")
        z, p, u, pt = r["bieu_do"][-1]
        print(f"   Tại đáy: p đất = {p * 1e3:.2f} kPa, u nước = {u * 1e3:.2f} kPa, tổng = {pt * 1e3:.2f} kPa")
        if cs != "at-rest" and (a.delta or a.theta != 90):
            Pe = sum(cp["P"] for cp in r["thanh_phan"] if cp["loai"] != "WA")
            d = -a.delta if passive else a.delta
            Ph, Pv = ep.resolve_inclined(Pe, d, a.theta)
            print(f"   Phần đất (EH+ES+LS) nghiêng δ so với pháp tuyến lưng tường (Hình 6): "
                  f"P_h = {Ph:.2f} kN/m, P_v = {Pv:.2f} kN/m")
            warns.append("P_h = P·sin(θ − δ), P_v = P·cos(θ − δ): cách hiểu Hình 6 (tr.50); bị động lấy δ âm "
                         "(ma sát tường hướng xuống). Áp lực nước coi vuông góc lưng tường.")
        print()
    if a.eq_fluid:
        back = "level" if a.beta == 0 else "slope25"
        for cs in [x for x in cases if x != "passive"]:
            g_eq = ep.gamma_eq_table(a.eq_fluid, back, cs)
            re_ = ep.equivalent_fluid(g_eq, H, a.beta, from_table=True)
            _print_steps(f"Chất lỏng tương đương (10.5.5, Bảng 21: {a.eq_fluid}, {back}, {cs}, "
                         f"γ_eq = {g_eq:g} kg/m³)", re_)
            print(f"   P_h = {re_['P_h']:.2f} kN/m tại {re_['y'] / 1e3:.3f} m; P_v = {re_['P_v']:.2f} kN/m\n")
            warns += re_["canh_bao"]
    if a.aep_H1 is not None:
        # 10.5.7.1: k_a = tan²(45° − φ/2) khi β = 0 (= pt 25 với δ = 0, θ = 90°); β ≠ 0: pt 25
        ka0 = ep.ka_coulomb(a.phi, a.delta if a.beta else 0.0, a.beta, 90.0)["k"]
        rho_eff = rho if Dw is None else (rho_sat or rho) - ep.RHO_W
        if Dw is not None:
            warns.append("AEP: có Dw → dùng ρ' = ρ_sat − ρ_w cho toàn chiều cao (đơn giản hóa).")
        ra = ep.aep_cohesionless(ka0, rho_eff, H, a.aep_H1 * 1e3,
                                 None if a.aep_Hn1 is None else a.aep_Hn1 * 1e3)
        _print_steps(f"AEP tường neo, đất rời (10.5.7.1, k_a = {ka0:.4f})", ra)
        print(f"   p_a = {ra['pa'] * 1e3:.2f} kPa; tổng = {ra['P']:.2f} kN/m tại {ra['y'] / 1e3:.3f} m trên đáy hố đào\n")
        warns += ra["canh_bao"]
    if a.A is not None:
        rs = ep.mse_seismic(a.A, rho, H, a.gamma_EQ, a.beta)
        _print_steps("Động đất tường MSE — giản lược (Phần 11, 10.7.1, pt 18–24)", rs)
        if rs["P_AE"] is not None:
            print(f"   P_AE = {rs['P_AE']:.2f} kN/m tại {rs['y_AE'] / 1e3:.3f} m; "
                  f"P_IR = {rs['P_IR']:.2f} kN/m tại {rs['y_IR'] / 1e3:.3f} m; "
                  f"P_IR + 0,5·P_AE = {rs['P_IR'] + 0.5 * rs['P_AE']:.2f} kN/m\n")
        else:
            print(f"   P_IR = {rs['P_IR']:.2f} kN/m tại {rs['y_IR'] / 1e3:.3f} m (P_AE đắp dốc: không có pt in)\n")
        warns += rs["canh_bao"]
    if a.kh is not None:
        try:
            rm = ep.pae_mononobe_okabe(a.phi, rho, H, a.kh, a.kv, a.delta, a.beta, a.theta)
        except ValueError as ex:
            print(f"LỖI M-O: {ex}")
            sys.exit(2)
        _print_steps(f"Động đất — Mononobe–Okabe (NGOÀI BẢN IN), k_h = {a.kh:g}, k_v = {a.kv:g}", rm)
        print(f"   k_AE = {rm['k_AE']:.4f} (k_a = {rm['k_a']:.4f}, θ_MO = {rm['theta_MO']:.3f}°)")
        print(f"   P_A   = {rm['P_A']:.2f} kN/m tại {rm['y_A'] / 1e3:.3f} m (H/3, 10.5.1 tr.49)")
        print(f"   ΔP_AE = {rm['dP_AE']:.2f} kN/m tại {rm['y_dP'] / 1e3:.3f} m (0,6H — giả thiết Seed–Whitman)")
        print(f"   P_AE  = {rm['P_AE']:.2f} kN/m tại {rm['y'] / 1e3:.3f} m trên đáy tường; "
              f"P_AE,h = {rm['P_h']:.2f} kN/m, P_AE,v = {rm['P_v']:.2f} kN/m")
        print(f"   M đáy (P_AE) = {rm['P_AE'] * rm['y'] / 1e3:.2f} kN·m/m\n")
        warns += rm["canh_bao"]
        if a.case in ("passive", "all"):
            try:
                rpe = ep.kpe_mononobe_okabe(a.phi, a.delta, a.beta, a.theta, a.kh, a.kv)
                _print_steps("Bị động động đất k_PE — Mononobe–Okabe (NGOÀI BẢN IN)", rpe)
                print(f"   k_PE = {rpe['k']:.4f}\n")
                warns += rpe["canh_bao"]
            except ValueError as ex:
                warns.append(f"k_PE M-O: {ex}")
        if a.Dw is not None or a.qs or a.ls:
            warns.append("M-O chỉ tính đất khô đồng nhất (không gồm nước ngầm, ES, LS); áp lực nước, tải chất thêm "
                         "khi động đất xét riêng (6.5 Phần 11: γ_EQ áp cho ES).")
    warns.append(ep.W_NOTE)
    for w in dict.fromkeys(warns):
        print(f"⚠ {w}")


def cmd_wall_stability(a):
    import wall_stability as wsm
    import earth_pressure as ep
    if a.ka is None:
        if a.phi_s is None:
            print("THIẾU SỐ LIỆU: cần --ka hoặc --phi-s (góc ma sát đất đắp).")
            sys.exit(2)
        a.ka = ep.ka_coulomb(a.phi_s)["k"]
        print(f"ka = tan²(45° − φ/2) theo pt 25–26 Phần 3 (δ = β = 0, θ = 90°), φ = {a.phi_s:g}°: {a.ka:.4f}")
    if a.kae is None and a.kh and a.phi_s is not None:
        try:
            rm = ep.kae_mononobe_okabe(a.phi_s, kh=a.kh)
        except ValueError as ex:
            print(f"LỖI M-O: {ex}")
            sys.exit(2)
        a.kae = rm["k"]
        print(f"kae theo Mononobe–Okabe (NGOÀI BẢN IN; δ = β = 0, lưng đứng, k_v = 0), φ = {a.phi_s:g}°, "
              f"k_h = {a.kh:g}, θ_MO = {rm['theta_MO']:.3f}°: {a.kae:.4f}")
        for w in rm["canh_bao"]:
            print(f"⚠ {w}")
    if a.ls_auto and a.heq is None:
        a.heq = ep.heq_ls(a.H * 1e3, kind="abutment")["heq"] / 1e3
        print(f"heq theo Bảng 22 Phần 3 (tr.76), H = {a.H:g} m: {a.heq:.3f} m")
    g = wsm.G
    mm = lambda x: None if x is None else x * 1e3                      # m -> mm
    kN = lambda x: x or 0.0                                            # kN/m == N/mm
    heel = a.heel
    if heel is None:
        if a.B is None:
            print("THIẾU SỐ LIỆU: cần --heel hoặc --B.")
            sys.exit(2)
        heel = a.B - a.toe - a.stem
    elif a.B is not None and abs(a.B - (a.toe + a.stem + heel)) > 1e-6:
        print(f"LỖI: --B = {a.B:g} ≠ toe + stem + heel = {a.toe + a.stem + heel:g} m.")
        sys.exit(2)
    rho_c = wsm.RHO_CONCRETE if a.gamma_c is None else a.gamma_c * 1e3 / g   # kN/m³ -> kg/m³
    rho_s = wsm.RHO_SOIL if a.gamma_s is None else a.gamma_s * 1e3 / g
    rho_f = None if a.gamma_f is None else a.gamma_f * 1e3 / g
    try:
        r = wsm.wall_stability(
            H=mm(a.H), toe=mm(a.toe), stem=mm(a.stem), heel=mm(heel), tbase=mm(a.tbase), ka=a.ka,
            rho_c=rho_c, rho_s=rho_s, stem_top=mm(a.stem_top), hs=mm(a.hs),
            qs=(a.qs or 0.0) * 1e-3, heq=mm(a.heq) or 0.0,                      # kPa -> MPa
            P_dc=kN(a.Pdc), P_dw=kN(a.Pdw), P_ll=kN(a.Pll), xP=mm(a.xP),
            extra_H=kN(a.Hx), y_extra=mm(a.yHx),
            ground=a.ground, qR=a.qR, qn=a.qn, c=a.c, phi=a.phi, rho_f=rho_f, Df=mm(a.Df), Dw=mm(a.Dw),
            phi_b_method=a.phi_b, slide_soil=a.soil, phi_f=a.phi_f, Su=a.Su, precast=a.precast, pad=a.pad,
            phi_tau_case=a.phi_tau, kp=a.kp, D_front=mm(a.D_front),
            kae=a.kae, kh=a.kh, gamma_eq=a.gamma_eq)
    except ValueError as ex:
        print(f"LỖI: {ex}")
        sys.exit(2)
    wf = r["luc"]
    print(f"Ổn định tường chắn / mố trên móng nông — TCVN 11823-11:2017 Điều 5–6 (tr.11–23), 1 m dài.")
    print(f"H = {a.H:g} m, B = {r['B'] / 1e3:g} m (mũi {a.toe:g} + thân {a.stem:g} + gót {heel:g}), "
          f"tbase = {a.tbase:g} m, ka = {a.ka:g}, nền: {'đất' if a.ground == 'soil' else 'đá'}")
    print("Đơn vị trong các bước: lực N/mm (= kN/m), mô men N·mm/mm (= 10⁻³ kN·m/m), ứng suất MPa.")
    print()
    print("1. Lực danh định trên 1 mm dài, cánh tay đòn quanh mép mũi")
    for s in wf["buoc"]:
        v = s["gia_tri"]
        tail = f" = {v:.5g}" if isinstance(v, float) else ""
        print(f"   [{s['nhan']}] {s['noi_dung']}{tail}")
    print()
    i = 2
    for name, t in r["to_hop"].items():
        steps = t["buoc"] + sum((t[k]["buoc"] for k in ("lech_tam", "ep_nen", "truot") if k in t), [])
        _print_steps(f"{i}. {name} — {t['muc_dich']}", {"buoc": steps, "ket_luan": t["ket_luan"]})
        i += 1
    print("Tóm tắt (V, H kN/m; e m; σ, qR MPa):")
    for name, t in r["to_hop"].items():
        if "lech_tam" not in t:
            print(f"   {name:12s} V = {t['V']:.1f}  H = {t['H']:.1f}  e = {t['e'] / 1e3:.3f}  σ = {t['sigma']:.4f}"
                  "  (để tính lún: lệnh footing)")
            continue
        ep, tr = t["ep_nen"], t["truot"]
        sig = f"σ = {ep['sigma']:.4f}" + (f" / qR = {ep['qR']:.4f}" if ep.get("qR") is not None else "")
        rr = f"Hu = {t['H']:.1f} / RR = {tr['RR']:.1f}" if tr.get("RR") is not None else "trượt: chưa kiểm"
        print(f"   {name:12s} V = {t['V']:.1f}  e = {t['e'] / 1e3:.3f} / {t['lech_tam']['limit'] / 1e3:.3f}"
              f"  {sig}  {rr}  → {t['ket_luan'] or '—'}")
    print(f"KẾT LUẬN CHUNG: {(r['ket_luan'] or 'chưa đủ số liệu').upper()}")
    print()
    for w in r["canh_bao"]:
        print(f"⚠ {w}")


def cmd_pile_group(a):
    import piles as pl
    kN = 1e3                                                   # kN -> N
    n = a.rows * a.cols
    if a.s is None and a.sD is None:
        print("THIẾU SỐ LIỆU: cần --s (mm, tim–tim) hoặc --sD (s/D).")
        sys.exit(2)
    s = a.s if a.s is not None else a.sD * a.D
    s_y = a.s_y if a.s_y is not None else s
    sD = min(s, s_y) / a.D
    Bg, Yg = pl.group_plan(a.rows, a.cols, a.D, s, s_y)
    if a.Bg is not None:
        Bg, Yg = min(a.Bg, a.Yg or a.Bg), max(a.Bg, a.Yg or a.Bg)
    warns = []
    try:
        # --- 1. cọc đơn: nhập Rn1/RR1 hoặc tính từ --layer như lệnh `pile`
        Lp, Rs1, phi_up1 = None, None, a.phi_up
        if a.layer:
            layers = [pl.parse_layer(x) for x in a.layer]
            Lp = sum(l["h"] for l in layers)
            tip = pl.parse_layer("h=0 type=_ " + a.tip) if a.tip else None
            if tip:
                tip.pop("h"); tip.pop("type")
            if a.kind == "driven":
                r1 = pl.driven_pile(layers, a.D, a.shape, displacement=not a.non_displacement,
                                    omega_deg=a.omega, tip=tip, sigma0=a.sigma0, K_sc=a.Ksc)
            else:
                r1 = pl.drilled_shaft(layers, a.D, sigma0=a.sigma0, fc=a.fc, tip=tip)
            Rn1, RR1, Rs1 = r1["Rn"], r1["RR"], r1["Rs"]
            if phi_up1 is None and Rs1 > 0:
                phi_up1 = r1["RR_uplift"] / Rs1                # φup bình quân theo lớp (Bảng 9/10)
            warns += r1["warnings"]
            src = f"tính theo {len(layers)} lớp (như lệnh pile), L = {num(Lp, 0)} mm"
        else:
            if a.Rn1 is None or a.RR1 is None:
                print("THIẾU SỐ LIỆU: cần --Rn1 và --RR1 (kN) hoặc --layer để tính cọc đơn.")
                sys.exit(2)
            Rn1, RR1 = a.Rn1 * kN, a.RR1 * kN
            src = "nhập tay"
        if a.Rs1_up is not None:
            Rs1 = a.Rs1_up * kN
        print(f"Nhóm cọc {'đóng' if a.kind == 'driven' else 'khoan nhồi'} — TCVN 11823-10:2017 "
              f"Điều 7.2.3, 7.3.9–7.3.11{', 8.3.6' if a.kind == 'drilled' else ''}")
        print(f"{a.rows} hàng × {a.cols} cột = {n} cọc; D = {num(a.D, 0)} mm; s = {num(s, 0)}"
              f"{'' if s_y == s else '/' + num(s_y, 0)} mm (s/D = {sD:.2f}); hình bao B×Y = "
              f"{num(Bg, 0)}×{num(Yg, 0)} mm")
        print(f"Cọc đơn ({src}): Rn = {num(Rn1 / kN)} kN, RR = {num(RR1 / kN)} kN")
        print()
        verdicts, k = [], 0
        # --- 2. nén nhóm
        rows_kind = "mot_hang" if min(a.rows, a.cols) == 1 else "nhieu_hang"
        rc = pl.group_compression(n, Rn1, RR1, a.soil, sD, kind=a.kind, cap_firm=a.cap_firm,
                                  surface_soft=not a.surface_stiff,
                                  R_block=None if a.R_block is None else a.R_block * kN,
                                  rows=rows_kind, special=a.special)
        k += 1
        print(f"{k}. Sức kháng nén nhóm (7.3.9" + ("; 8.3.6, Bảng 23" if a.kind == "drilled" else "") + ")")
        print(pl.format_report(dict(rc, warnings=[])))
        warns += rc["warnings"]
        print(f"   → Rn nhóm = {num(rc['Rn'] / kN)} kN; RR nhóm = {num(rc['RR'] / kN)} kN ({rc['governs']})")
        print()
        if a.Pu is not None:
            r = pl.group_check(a.Pu * kN, rc["RR"], "nén")
            _print_steps("   Kiểm nén nhóm", r)
            verdicts.append(r["ket_luan"])
        # --- 3. nhổ nhóm
        if a.Pu_up is not None or a.Su is not None or a.W_block is not None:
            if Rs1 is None or phi_up1 is None:
                print("THIẾU SỐ LIỆU: nhổ nhóm cần --layer, hoặc --Rs1-up (kN) và --phi-up.")
                sys.exit(2)
            X, Y = (a.X if a.X is not None else Bg), (a.Y if a.Y is not None else Yg)
            Z = a.Z if a.Z is not None else Lp
            if a.soil == "dinh" and (Z is None or a.Su is None or a.Wg is None):
                print("THIẾU SỐ LIỆU: nhổ nhóm trong sét (pt 75) cần --Su, --Wg và --Z (hoặc --layer).")
                sys.exit(2)
            if a.soil == "roi" and a.W_block is None:
                print("THIẾU SỐ LIỆU: nhổ nhóm trong đất rời cần --W-block (kN, nêm 4:1 Hình 32).")
                sys.exit(2)
            ru = pl.group_uplift(n, Rs1, phi_up1, kind=a.kind, soil=a.soil, X=X, Y=Y, Z=Z, su=a.Su,
                                 Wg=None if a.Wg is None else a.Wg * kN,
                                 W_block=None if a.W_block is None else a.W_block * kN)
            k += 1
            print(f"{k}. Sức kháng nhổ nhóm (7.3.11, pt 74–75)")
            print(pl.format_report(dict(ru, warnings=[])))
            warns += ru["warnings"]
            print(f"   → RR nhổ nhóm = {num(ru['RR'] / kN)} kN ({ru['governs']})")
            print()
            if a.Pu_up is not None:
                r = pl.group_check(a.Pu_up * kN, ru["RR"], "nhổ")
                _print_steps("   Kiểm nhổ nhóm", r)
                verdicts.append(r["ket_luan"])
        # --- 4. lún nhóm — móng tương đương
        if a.Q is not None:
            Db = a.Db if a.Db is not None else (Lp - a.z_bear if Lp is not None else None)
            if Db is None:
                print("THIẾU SỐ LIỆU: lún nhóm cần --Db (mm) hoặc --layer.")
                sys.exit(2)
            sp = 0.0 if a.no_upper_spread else None
            done = False
            if a.N160 is not None or a.qc is not None:
                r = pl.group_settlement_sand(a.Q * kN, Bg, Yg, Db, a.case, a.z_bear, N160=a.N160, qc=a.qc,
                                             S_allow=a.S_allow, spread_above=sp)
                k += 1
                _print_steps(f"{k}. Lún nhóm trong đất rời — móng tương đương, pt {'52' if a.N160 is not None else '53'}, 54", r)
                warns += r["canh_bao"]; verdicts.append(r["ket_luan"]); done = True
            if a.Es is not None or a.settle_layer:
                sl = [pl.parse_layer(x) for x in (a.settle_layer or [])]
                r = pl.group_settlement_footing(a.Q * kN, Bg, Yg, Db, a.case, a.z_bear, Es=a.Es, nu=a.nu,
                                                rigid=not a.flexible, layers=sl, S_allow=a.S_allow,
                                                spread_above=sp)
                k += 1
                _print_steps(f"{k}. Lún nhóm — phương pháp móng nông trên móng tương đương (7.2.3.2; pt 9–18)", r)
                print(f"   Se = {num(r['Se'])} mm; Sc = {num(r['Sc'])} mm; St = {num(r['St'])} mm")
                print()
                warns += r["canh_bao"]; verdicts.append(r["ket_luan"]); done = True
            if not done:
                print("THIẾU SỐ LIỆU: lún nhóm cần --N160/--qc (pt 52/53) hoặc --Es/--settle-layer.")
                sys.exit(2)
    except ValueError as err:
        print(f"NGOÀI PHẠM VI / THIẾU: {err}")
        sys.exit(2)
    print("Không tính phân phối tải lên từng cọc (P/n ± M·x/Σx²): Phần 10 không có — 7.1.6.1 tr.65 dẫn Phần 4.")
    for w in dict.fromkeys(warns):
        print(f"⚠ {w}")
    v = [x for x in verdicts if x]
    if v:
        print(f"KẾT LUẬN: {'ĐẠT' if all(x == 'Đạt' for x in v) else 'KHÔNG ĐẠT'}")
    print("Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")


def cmd_mse_wall(a):
    import mse_wall as msw
    g = msw.G
    reinf = "geogrid" if a.reinf == "geosynthetic" else a.reinf
    mm = lambda x: None if x is None else x * 1e3                      # m -> mm
    rho = lambda x, d: d if x is None else x * 1e3 / g                 # kN/m³ -> kg/m³
    levels = None
    if a.levels:
        try:
            levels = [float(s) * 1e3 for s in a.levels.replace(";", ",").split(",") if s.strip()]
        except ValueError:
            print("LỖI: --levels là danh sách độ sâu (m) cách nhau bởi dấu phẩy, ví dụ 0.375,1.125,1.875")
            sys.exit(2)
    elif a.Sv is None:
        print("THIẾU SỐ LIỆU: cần --Sv hoặc --levels.")
        sys.exit(2)
    try:
        r = msw.mse_wall(
            H=mm(a.H), L=mm(a.L), reinf=reinf, phi_r=a.phi_r, rho_r=rho(a.gamma_r, 1925.0),
            Sv=mm(a.Sv), levels=levels, z1=mm(a.z1),
            phi_f=a.phi_f, rho_f=None if a.gamma_f is None else rho(a.gamma_f, None),
            qs=(a.qs or 0.0) * 1e-3, heq=mm(a.heq) or 0.0, ls_auto=a.ls_auto,             # kPa -> MPa
            b=a.b, Sh=mm(a.Sh), En=a.t, D=a.D, n_bars=a.n_bars, Fy=a.Fy, t=a.t_cross, St=a.St, Cu=a.Cu,
            smooth=a.smooth, design_life=a.design_life, zinc_t=a.zinc,
            Tult=a.Tult, RF=a.RF, RF_ID=a.RF_ID, RF_CR=a.RF_CR, RF_D=a.RF_D, CR_cr=a.CR_cr,
            temporary=a.temporary, Rc=a.Rc,
            ground=a.ground, qR=a.qR, qn=a.qn, c=a.c, phi_found=a.phi, rho_found=rho(a.gamma_found, None),
            Dw=mm(a.Dw), Su=a.Su, rho_int=a.rho_int, continuous=True if a.continuous else None,
            embed=mm(a.embed), embed_case=a.embed_case, scour=mm(a.scour) or 0.0, flexible=a.flexible,
            A=a.A, gamma_eq=a.gamma_eq, g=g)
    except ValueError as ex:
        print(f"LỖI: {ex}")
        sys.exit(2)
    print("Tường chắn đất có cốt (MSE) — TCVN 11823-11:2017 Điều 10 (tr.29–69), 1 m dài.")
    print(f"H = {a.H:g} m, L = {a.L:g} m, cốt: {msw.REINF_NAME[reinf]}, {len(r['levels'])} lớp, "
          f"φr = {a.phi_r:g}°, φf = {a.phi_f if a.phi_f is not None else 30:g}°")
    print("Đơn vị trong các bước: lực N/mm (= kN/m), ứng suất MPa, chiều dài mm.")
    print()
    if r["buoc"]:
        _print_steps("0. Hệ số chung", {"buoc": r["buoc"], "ket_luan": None})
    _print_steps("1. Kích thước tối thiểu (10.2)", r["kich_thuoc"])
    if r["suc_khang_cot"]:
        _print_steps("2. Sức kháng kéo dài hạn của cốt (10.6.4.2–10.6.4.3)", r["suc_khang_cot"])
    ext = r["ngoai"]
    _print_steps("3. Ổn định ngoài — lực danh định (Hình 6)", {"buoc": ext["luc"]["buoc"], "ket_luan": None})
    i = 4
    for name, t in ext["to_hop"].items():
        steps = t["buoc"] + t["lech_tam"]["buoc"] + t["ep_nen"]["buoc"] + t["truot"]["buoc"]
        _print_steps(f"{i}. Ổn định ngoài — {name}", {"buoc": steps, "ket_luan": t["ket_luan"]})
        i += 1
    ins = r["trong"]
    _print_steps(f"{i}. Ổn định trong (10.6) — hệ số chung", {"buoc": ins["buoc"], "ket_luan": None})
    print("   z(m)   Sv(m)  kr      σv(MPa)  Tmax(kN/m)  La(m)  Le(m)  Le cần(m)  φTalRc(kN/m)  KL")
    for l in ins["lop"]:
        rr = f"{l['R_rupture']:12.2f}" if "R_rupture" in l else "           —"
        print(f"   {l['z'] / 1e3:5.3f}  {l['Sv'] / 1e3:5.3f}  {l['kr']:.4f}  {l['sigma_v']:.5f}  {l['Tmax']:10.2f}"
              f"  {l['La'] / 1e3:5.2f}  {l['Le'] / 1e3:5.2f}  {l['Le_req'] / 1e3:9.2f}  {rr}  {l['ket_luan']}")
    worst = max(ins["lop"], key=lambda l: l["util"])
    print()
    _print_steps(f"   Chi tiết lớp bất lợi nhất z = {worst['z'] / 1e3:.3f} m (hệ số sử dụng {worst['util']:.2f})",
                 {"buoc": worst["buoc"], "ket_luan": worst["ket_luan"]})
    if "dong_dat" in ins:
        _print_steps(f"{i + 1}. Ổn định trong — động đất (10.7.2)", {"buoc": ins["dong_dat"]["buoc"], "ket_luan": None})
        print("   z(m)   Tmd(kN/m)  Ttotal(kN/m)  sử dụng  KL")
        for l in ins["lop"]:
            print(f"   {l['z'] / 1e3:5.3f}  {l['Tmd']:9.2f}  {l['Ttotal']:12.2f}  {l['util_eq']:7.2f}  {l['ket_luan_eq']}")
        we = max(ins["lop"], key=lambda l: l["util_eq"])
        print()
        _print_steps(f"   Chi tiết lớp bất lợi nhất (động đất) z = {we['z'] / 1e3:.3f} m",
                     {"buoc": we["buoc_eq"], "ket_luan": we["ket_luan_eq"]})
    print("Tóm tắt ổn định ngoài (V, H kN/m; e m; σ, qR MPa):")
    for name, t in ext["to_hop"].items():
        ep_, tr = t["ep_nen"], t["truot"]
        sig = f"σ = {ep_['sigma']:.4f}" + (f" / qR = {ep_['qR']:.4f}" if ep_.get("qR") is not None else "")
        rr = f"H = {t['H']:.1f} / RR = {tr['RR']:.1f}" if tr.get("RR") is not None else "trượt: chưa kiểm"
        print(f"   {name:12s} V = {t['V']:.1f}  e = {t['e'] / 1e3:.3f} / {t['lech_tam']['limit'] / 1e3:.3f}"
              f"  {sig}  {rr}  → {t['ket_luan'] or '—'}")
    print(f"Kích thước: {r['kich_thuoc']['ket_luan'] or '—'}; ổn định ngoài: {ext['ket_luan'] or '—'}; "
          f"ổn định trong: {ins['ket_luan'] or '—'}")
    print(f"KẾT LUẬN CHUNG: {(r['ket_luan'] or 'chưa đủ số liệu').upper()}")
    print()
    for w in r["canh_bao"]:
        print(f"⚠ {w}")


def _culvert_rc_design(a, cu):
    """--type rcpipe-design (Điều 10.4.2) / rcbox-design (Điều 11.4): nội lực trên 1 m dài nhập tay."""
    miss = [n for n, v in (("--Mu", a.Mu), ("--Vu", a.Vu), ("--h", a.h), ("--fc", a.fc), ("--fy", a.fy))
            if v is None]
    if a.type == "rcpipe-design" and a.D is None:
        miss.append("--D (đường kính trong Si, mm)")
    if a.d is None and (a.cover is None or (a.db is None and a.type == "rcpipe-design")):
        miss.append("--d hoặc --cover (+ --db)")
    if miss:
        print("THIẾU SỐ LIỆU: " + ", ".join(miss))
        sys.exit(2)
    Mu, Vu = a.Mu * 1e3, a.Vu                                       # kN·m/m -> N·mm/mm; kN/m = N/mm
    Nu = a.Nu or 0.0
    As = None if a.As is None else a.As / 1e3                       # mm²/m -> mm²/mm
    try:
        if a.type == "rcpipe-design":
            print(f"Ống BTCT đúc sẵn — thiết kế trực tiếp TCVN 11823-12:2017 Điều 10.4.2. Si = {a.D:g} mm, "
                  f"h = {a.h:g} mm, f'c = {a.fc:g} MPa, fy = {a.fy:g} MPa, lồng {a.cage}, mặt {a.face} chịu kéo, "
                  f"lắp đặt loại {a.install_type}")
            print(f"Nội lực (nhập tay): Mu = {a.Mu:g} kN·m/m, Nu = {Nu:g} kN/m, Vu = {a.Vu:g} kN/m")
            print()
            r = cu.rc_pipe_design(Mu, Nu, Vu, a.h, a.D, a.fc, a.fy, d=a.d, tb=a.cover, db=a.db, As=As,
                                  cage=a.cage, tension_face=a.face, install_type=a.install_type,
                                  Ms=None if a.Ms is None else a.Ms * 1e3, Ns=a.Ns, Sl=a.Sl, n_layers=a.n_layers,
                                  reinf_type=a.C1_type, Fcr_lim=a.Fcr_lim, sv=a.sv, fy_v=a.fy_v, rs=a.rs)
            _print_steps("Ống BTCT — 10.4.2.4–10.4.2.7 (tr.47–53), TTGH cường độ (nứt: TTGH sử dụng)", r)
            print(f"   d = {r['d']:.1f} mm; As yêu cầu = {r['As_req'] * 1e3:.0f} mm²/m; As min = {r['As_min'] * 1e3:.0f} "
                  f"mm²/m; As = {r['As'] * 1e3:.0f} mm²/m; Vr = {r['Vr']:.1f} kN/m"
                  + (f"; Fcr = {r['Fcr']:.3f}" if r.get("Fcr") is not None else ""))
        else:
            d = a.d if a.d is not None else a.h - a.cover - (a.db or 0.0) / 2.0
            H = None if a.H_fill is None else a.H_fill * 1e3
            print(f"Cống hộp BTCT {'đúc sẵn' if a.precast else 'đổ tại chỗ'} — TCVN 11823-12:2017 Điều 11.4 → Phần 5. "
                  f"h = {a.h:g} mm, d = {d:g} mm, f'c = {a.fc:g} MPa, fy = {a.fy:g} MPa, cấu kiện: {a.member}")
            print(f"Nội lực (nhập tay): Mu = {a.Mu:g} kN·m/m, Vu = {a.Vu:g} kN/m"
                  + ("" if H is None else f"; đất đắp H = {a.H_fill:g} m"))
            print()
            r = cu.rc_box_design(Mu, Vu, a.h, d, a.fc, a.fy, As=As, cast="precast" if a.precast else "cip",
                                 H_fill=H, member=a.member, single_cell=a.single_cell, support=a.support,
                                 cover=a.cover, cover_case=a.cover_case, wc_factor=a.wc_factor, steel=a.steel)
            _print_steps("Cống hộp BTCT — 11.4 (tr.60), uốn 7.3 Phần 5, cắt bản pt 219 Phần 5", r)
            print(f"   As yêu cầu = {r['As_req'] * 1e3:.0f} mm²/m; As min = {r['As_min'] * 1e3:.0f} mm²/m; "
                  f"As = {r['As'] * 1e3:.0f} mm²/m; Mr = {r['Mr'] / 1e3:.1f} kN·m/m"
                  + (f"; Vr = {r['Vr']:.1f} kN/m" if "Vr" in r else ""))
    except ValueError as e:
        print(f"LỖI SỐ LIỆU: {e}")
        sys.exit(2)
    print()
    for w in dict.fromkeys(r["canh_bao"]):
        print(f"⚠ {w}")


def cmd_culvert(a):
    import culvert as cu
    if a.type in ("rcpipe-design", "rcbox-design"):
        return _culvert_rc_design(a, cu)
    if a.H_fill is None:
        print("THIẾU SỐ LIỆU: --H-fill (m)")
        sys.exit(2)
    H = a.H_fill * 1e3                                              # m -> mm
    rho = 1900.0 if a.gamma_s is None else a.gamma_s * 1e3 / cu.G   # kN/m³ -> kg/m³
    live = a.live == "HL93"
    kw = dict(live=live, eta_EV=a.eta_EV, eta_LL=a.eta_LL, direction=a.traffic,
              vehicle=a.vehicle, m=a.m_lane)
    S = a.D if a.D is not None else a.span
    print(f"Kết cấu vùi — TCVN 11823-12:2017 / 11823-3:2017 Điều 6.1.2.6. Loại: {a.type}, "
          f"H = {a.H_fill:g} m, γs = {rho * cu.G / 1e3:.2f} kN/m³ ({rho:.0f} kg/m³), "
          f"hoạt tải: {'HL-93' if live else 'không'}")
    print()
    try:
        if a.type in ("metal", "spiral-steel", "spiral-al", "plate", "longspan"):
            miss = [n for n, v in (("--D/--span", S), ("--A", a.A), ("--Fy", a.Fy), ("--Fu", a.Fu)) if v is None]
            if miss:
                print("THIẾU SỐ LIỆU: " + ", ".join(miss))
                sys.exit(2)
            r = cu.metal_pipe(S, H, rho, a.A, a.Fy, a.Fu, a.E or 200000.0, r=a.r, I=a.I, kind=a.type,
                              RT=a.RT, k=a.k, seam_Rn=a.seam, ff_key=a.corr, ff_limit=a.FF_limit, **kw)
            _print_steps("Ống kim loại gợn sóng / bản mỏng — Điều 7 (tr.23–25), TTGH cường độ I", r)
            print(f"   TL = {r['TL']:.2f} N/mm; A cần (chảy) = {r['A_req']:.3f} mm²/mm")
        elif a.type == "plastic":
            miss = [n for n, v in (("--D", a.D), ("--A", a.A), ("--I", a.I), ("--pipe", a.pipe),
                                   ("--soil", a.soil)) if v is None]
            if miss:
                print("THIẾU SỐ LIỆU: " + ", ".join(miss))
                sys.exit(2)
            r = cu.plastic_pipe(a.D, H, rho, a.A, a.I, a.pipe, a.soil, Aeff=a.Aeff, Do=a.Do, ID=a.ID,
                                c=a.c, backfill=a.backfill, life=a.life,
                                Hs_water=(a.Hs_water or 0.0) * 1e3, hw=(a.hw or 0.0) * 1e3, **kw)
            _print_steps("Ống nhựa nhiệt dẻo — Điều 12.3 (tr.61–70), TTGH cường độ I", r)
            print(f"   PF = {r['PF']:.4f} MPa; TL = {r['TL']:.2f} N/mm")
        else:  # box | rcpipe — chỉ tải trọng
            Bc = a.Bc if a.Bc is not None else S
            if Bc is None:
                print("THIẾU SỐ LIỆU: --Bc (bề rộng ngoài, mm)")
                sys.exit(2)
            r = cu.rigid_loads(a.type, H, Bc, rho, span=a.span, rise=a.rise, install=a.install,
                               compacted=not a.loose, Bd=a.Bd,
                               Kmu=(cu.KMU[a.Kmu] if a.Kmu in cu.KMU else
                                    (float(a.Kmu) if a.Kmu else None)),
                               install_type=a.install_type, Di=a.D, **kw)
            ten = "Cống hộp BTCT — Điều 11.2" if a.type == "box" else "Ống BTCT đúc sẵn — Điều 10.2"
            _print_steps(f"{ten}: tải trọng (không thiết kế kết cấu)", r)
            print(f"   WE = {r['WE']:.2f} N/mm; áp lực đất = {r['p_earth'] * 1e3:.2f} kPa; "
                  f"hoạt tải P_L = {r['PL_live'] * 1e3:.2f} kPa; áp lực đứng có hệ số = {r['p_u'] * 1e3:.2f} kPa")
    except ValueError as e:
        print(f"LỖI SỐ LIỆU: {e}")
        sys.exit(2)
    print()
    for w in dict.fromkeys(r["canh_bao"]):
        print(f"⚠ {w}")


def cmd_railing(a):
    import railing as rl
    warns = []
    f = rl.design_forces(a.level)
    _print_steps(f"1. Lực thiết kế lan can ô tô (Bảng 2, tr.18) — {f['level']}", f)
    warns += f["canh_bao"]
    Lt = a.Lt                                                           # mm (None → Bảng 2)

    def wall_part():
        if a.H is None:
            print("THIẾU SỐ LIỆU: tường cần --H (mm).")
            sys.exit(2)
        Mw = None if a.Mw is None else a.Mw * 1e3                       # kN·m/m -> N·mm/mm
        Mc = None if a.Mc is None else a.Mc * 1e3
        if Mw is None or Mc is None:
            if a.fc is None or a.fy is None:
                print("THIẾU SỐ LIỆU: tường cần --Mw, --Mc (kN·m/m) hoặc --fc, --fy với --As-w/--d-w, --As-c/--d-c.")
                sys.exit(2)
            for key, As, d in (("Mw", a.As_w, a.d_w), ("Mc", a.As_c, a.d_c)):
                if (Mw if key == "Mw" else Mc) is not None:
                    continue
                if As is None or d is None:
                    print(f"THIẾU SỐ LIỆU: {key} cần --{key} hoặc As, d tương ứng.")
                    sys.exit(2)
                rm = rl.wall_moment_from_rebar(a.fc, As, d, a.fy)
                _print_steps(f"   {key} từ cốt thép (rc_flexure, dải 1 m)", rm)
                warns.extend(rm["canh_bao"])
                if key == "Mw":
                    Mw = rm["M"]
                else:
                    Mc = rm["M"]
        r = rl.wall_yield_line(a.Mb * 1e6, Mw, Mc, a.H, Lt=Lt, end=a.end, level=a.level)
        ten = "va ở đầu tường/mối nối, pt 8–9" if a.end else "va trong đoạn tường, pt 6–7"
        _print_steps(f"2. Tường bê tông — đường chảy ({ten})", r)
        warns.extend(r["canh_bao"])
        print(f"   Rw = {r['Rw'] / 1e3:.1f} kN, Lc = {r['Lc']:.0f} mm; xuống phần hẫng: "
              f"T = {r['T']:.1f} N/mm (= kN/m), Mc = {Mc / 1e3:.1f} kN·m/m")
        print()
        return r

    if a.type == "wall":
        wall_part()
    elif a.type == "post-beam":
        if a.Mp is None or a.Pp is None or a.L is None:
            print("THIẾU SỐ LIỆU: cột–dầm cần --Mp (kN·m), --Pp (kN), --L (mm).")
            sys.exit(2)
        r = rl.post_and_beam(a.Mp * 1e6, a.Pp * 1e3, a.L, Lt=Lt, N_max=a.N, end=a.end, Y=a.Y, level=a.level)
        _print_steps("2. Lan can cột–dầm (" + ("va ở đầu đơn nguyên, pt 12" if a.end else "pt 10–11") + ")", r)
        warns.extend(r["canh_bao"])
        if a.Y is None:
            print("   (Chưa kiểm Ȳ ≥ He: nhập --Y = cao độ hợp lực các thanh, pt 5.)\n")
        if a.Mpost is not None and a.Wb is not None and a.D is not None:
            rd = rl.deck_post_forces(a.Mpost * 1e6, a.Pp * 1e3, a.Wb, a.D, L=a.L, X=a.X, level=a.level)
            _print_steps("3. Lực truyền xuống phần hẫng (pt 20–24)", rd)
            warns.extend(rd["canh_bao"])
    else:  # combined
        if a.HR is None or a.Pp is None:
            print("THIẾU SỐ LIỆU: tổ hợp cần --HR (mm), --Pp (kN) và --RR/--RR2 (kN) hoặc --Mp, --L.")
            sys.exit(2)
        rw = wall_part()
        r = rl.combined(rw["Rw"], a.H, a.HR, a.Pp * 1e3,
                        RR=None if a.RR is None else a.RR * 1e3, R2R=None if a.RR2 is None else a.RR2 * 1e3,
                        Mp=None if a.Mp is None else a.Mp * 1e6, L=a.L, Lt=Lt, level=a.level)
        _print_steps("3. Tổ hợp tường + thanh kim loại (pt 13–17)", r)
        warns.extend(r["canh_bao"])
    seen = set()
    for w in warns:
        if w not in seen:
            seen.add(w)
            print(f"⚠ {w}")


def cmd_joint(a):
    import expansion_joint as ej
    L = a.L * 1e3                                                        # m -> mm
    shrink_kw = {}
    if a.eps_sh is not None:
        shrink_kw["eps_sh"] = a.eps_sh
    for k in ("H", "VS", "fci", "ti", "psi"):
        if getattr(a, k) is not None:
            shrink_kw[k] = getattr(a, k)
    if a.t_set is not None:
        shrink_kw["t_set"] = a.t_set
    if a.t_end is not None:
        shrink_kw["t_end"] = a.t_end
    if a.eps_el is not None:
        shrink_kw["eps_el"] = a.eps_el
    if a.early_dry:
        shrink_kw["early_dry"] = True
    if a.segmental:
        shrink_kw["segmental"] = True
    if a.zone is None and (a.Tmin is None or a.Tmax is None):
        print("THIẾU SỐ LIỆU: cần --zone north|south hoặc cả --Tmin và --Tmax.")
        sys.exit(2)
    try:
        r = ej.joint_design(L, material=a.material, structure=a.structure, zone=a.zone, altitude_m=a.altitude,
                            Tmin=a.Tmin, Tmax=a.Tmax, Tset=a.Tset, alpha=a.alpha, shrink_kw=shrink_kw or None,
                            d_ps=a.dps, tol=a.tol, extra_open=a.extra_open, extra_close=a.extra_close,
                            gap_set=a.gap_set, joint=a.joint, n_gaps=a.n_gaps, skew=a.skew,
                            finger_overlap_set=a.finger_overlap)
    except ValueError as e:
        print(f"LỖI SỐ LIỆU: {e}")
        sys.exit(2)
    print(f"Khe co giãn — TCVN 11823-14:2017 Điều 4–5; TU Phần 3 Điều 11.2. L = {a.L:g} m, "
          f"vật liệu {a.material}, khe {a.joint}" + (f" ({a.n_gaps} ô)" if a.joint == "modular" else "")
          + (f", chéo {a.skew:g}°" if a.skew else ""))
    print()
    _print_steps("1. Nhiệt độ thiết kế (Bảng 24 Phần 3, tr.79)", r["nhiet_do"])
    _print_steps("2. Chuyển vị nhiệt (pt 46, γTU = 1,20)", r["nhiet"])
    if r["co_ngot_tu_bien"]:
        _print_steps("3. Co ngót, từ biến (Phần 5 pt 1–7; Bảng 5 Phần 3)", r["co_ngot_tu_bien"])
    _print_steps("4. Tổng chuyển vị có hệ số (TTGH cường độ)", r["tong"])
    _print_steps("5. Độ mở khe (Điều 5.3.2 Phần 14, pt 1–2)", r["kiem_tra"])
    _print_steps("6. Đối chiếu loại khe (3.41, 3.45, Bảng 2, 5.6.5–5.6.6)", r["goi_y"])
    print("Gợi ý: " + "; ".join(r["goi_y"]["goi_y"]))
    warns = []
    for k in ("nhiet_do", "nhiet", "co_ngot_tu_bien", "tong", "kiem_tra", "goi_y"):
        if r[k]:
            warns += r[k]["canh_bao"]
    for w in dict.fromkeys(warns):
        print(w if w.startswith("⚠") else f"⚠ {w}")


def cmd_combine(a):
    r = combine(a.limit_state, a.dc, a.dw, a.truck, a.lane, a.m, a.eta, a.use_min, a.deck_joint)
    S, unit = a.symbol, a.unit
    fatigue = LIMIT_STATES[a.limit_state]["fatigue"]
    f_im = 1 + r["im"] / 100

    print(f"Tổ hợp: {r['name']}  (Bảng 3, Bảng 4, Bảng 10 – TCVN 11823-3:2017)")
    if a.lanes is not None:
        print(f"Lưu ý: m = {coef(r['m'])} theo Bảng 7 ({a.lanes} làn)")
    if fatigue:
        print("Lưu ý: Mỏi — chỉ một xe tải (trục sau 9.0 m), bỏ tải làn và tĩnh tải, không nhân m")
        print(f"Công thức:  {S}u = η·γLL·{S}xe·(1 + IM/100)")
        print(f"Thay số:    {S}u = {coef(a.eta)} × {coef(r['g_ll'])}×{short(a.truck)}×{coef(f_im)}")
    else:
        print(f"Công thức:  {S}u = η·[γDC·{S}DC + γDW·{S}DW + γLL·m·({S}xe·(1 + IM/100) + {S}làn)]")
        print(f"Thay số:    {S}u = {coef(a.eta)} × [{coef(r['g_dc'])}×{short(a.dc)} + {coef(r['g_dw'])}×{short(a.dw)}"
              f" + {coef(r['g_ll'])}×{coef(r['m'])}×({short(a.truck)}×{coef(f_im)} + {short(r['lane'])})]")
    print(f"Kết quả:    {S}u = {num(r['total'])} {unit}")
    if a.resistance is not None:
        ok = a.resistance >= r["total"]
        print(f"Kết luận:   φ{S}n = {num(a.resistance)} {unit} {'≥' if ok else '<'} {S}u → "
              f"{'ĐẠT' if ok else 'KHÔNG ĐẠT'}")
    else:
        print("Kết luận:   (chưa có sức kháng φRn — thêm --resistance để kết luận)")


def cmd_deflection(a):
    L = a.L
    (da, xa), (db, xb) = live_load_deflection(L, a.EI, a.g, axle_factor=a.axle_factor)
    n = DEFLECTION_LIMITS["pedestrian" if a.pedestrian else "vehicle"]
    limit = L / n * 1000
    d = max(da, db) * 1000
    ok = d <= limit
    print(f"Độ võng hoạt tải — dầm giản đơn L = {short(L)} m, EI = {a.EI:g} kN·m², g = {short(a.g)}")
    print("Nguồn: Điều 6.1.3.2 Phần 3 (cách đặt tải), Điều 5.2.6.2 Phần 2 (giới hạn); có IM 33%, không nhân γ")
    print(f"  (a) Xe tải thiết kế:            Δa = {num(da * 1000, 2)} mm  tại x = {num(xa, 2)} m")
    print(f"  (b) 25% xe tải + tải làn:       Δb = {num(db * 1000, 2)} mm  tại x = {num(xb, 2)} m")
    print(f"Công thức:  Δ = max(Δa, Δb) ≤ L/{n}")
    print(f"Thay số:    Δ = max({num(da * 1000, 2)}, {num(db * 1000, 2)}) ; L/{n} = {short(L)}×1000/{n}")
    print(f"Kết quả:    Δ = {num(d, 2)} mm ; [Δ] = {num(limit, 2)} mm")
    print(f"Kết luận:   Δ {'≤' if ok else '>'} [Δ] → {'ĐẠT' if ok else 'KHÔNG ĐẠT'}")
    print("Lưu ý: g = (số làn × m) / số dầm khi coi mọi dầm võng như nhau (Điều 5.2.6.2); "
          "EI tiết diện liên hợp do người dùng cung cấp.")


# Bảng lệnh dist — tra theo (loại nội lực, vị trí dầm): Bảng 6/8/11/12
DIST_FUNCTIONS = {
    ("moment", "interior"): dp.moment_interior,
    ("moment", "exterior"): dp.moment_exterior,
    ("shear", "interior"): dp.shear_interior,
    ("shear", "exterior"): dp.shear_exterior,
}


def cmd_dist(a):
    """In báo cáo hệ số phân bố g cho một dầm (Phần 4, Điều 6.2.2)."""
    p = {}
    for name in ("S", "L", "ts", "tg", "Kg", "Nb", "Nc", "NL", "d", "b", "I", "J",
                 "mu", "W", "de", "We", "theta"):
        v = getattr(a, name)
        if v is not None:
            p[name] = v
    if a.g_int is not None:  # g dầm trong điền tay khi Bảng 6/11 không phủ
        p["g_int"] = a.g_int
    try:
        r = DIST_FUNCTIONS[(a.kind, a.place)](a.section, **p)
    except dp.OutOfRange as err:
        print(f"NGOÀI PHẠM VI: {err}")
        print("→ Dùng nguyên tắc đơn bẩy hoặc phân tích chính xác theo Điều 6.3, Phần 4.")
        sys.exit(1)
    except TypeError as err:
        print(f"THIẾU ĐẦU VÀO: {err}")
        sys.exit(2)
    f_cheo = None
    if a.skew is not None:  # hiệu chỉnh cầu chéo — Bảng 9 (mô men) / 13 (lực cắt)
        try:
            f_cheo = (dp.skew_moment(a.section, a.skew, **p) if a.kind == "moment"
                      else dp.skew_shear(a.section, a.skew, **p))
        except dp.OutOfRange as err:
            print(f"NGOÀI PHẠM VI CẦU CHÉO: {err}")
            sys.exit(1)
        except TypeError as err:
            print(f"THIẾU ĐẦU VÀO cho hiệu chỉnh cầu chéo (Bảng 9/13): {err}")
            sys.exit(2)
    loai = "Mô men" if a.kind == "moment" else "Lực cắt"
    vi_tri = "dầm giữa" if a.place == "interior" else "dầm biên"
    print(f"Hệ số phân bố hoạt tải — {loai.lower()}, {vi_tri}, mặt cắt '{a.section}' (Bảng 4)")
    print(f"Đơn vị đầu vào: mm, độ. Nguồn: TCVN 11823-4:2017, {r.clause}")
    for ten, gt in r.parts.items():
        mark = "   <- khống chế" if ten == r.governing else ""
        print(f"  {ten}: g = {num(gt, 4)}{mark}")
    g = r.g if f_cheo is None else r.g * f_cheo
    if f_cheo is not None:
        bang = "Bảng 9" if a.kind == "moment" else "Bảng 13, tại góc tù"
        print(f"Hiệu chỉnh cầu chéo θ = {short(a.skew)}° ({bang}): × {num(f_cheo, 4)}")
    print(f"Kết quả:   g = {num(g, 4)}   (trường hợp khống chế: {r.governing})")
    if r.governing in ("1 làn", "đòn bẩy"):
        print(f"Mỏi: g_mỏi = g(một làn)/1,20 = {num(g / dp.M_ONE_LANE, 4)}")
    print("Lưu ý: g đã chứa hệ số làn m — bước tổ hợp KHÔNG nhân thêm m.")
    print(f"Bước tiếp: bridge_calc.py combine --limit-state str1 ... --m {num(g, 4)}")


def cmd_special(a):
    """Xe quá tải trong một làn + giao thông thường các làn cạnh — pt (16), tr.55."""
    try:
        G = dp.special_load_effect(a.Gp, a.GD, a.g1, a.gm, a.lever)
    except ValueError as err:
        print(f"ĐẦU VÀO KHÔNG HỢP LỆ: {err}")
        sys.exit(2)
    Z = 1.0 if a.lever else 1.20
    print("Tải trọng đặc biệt — phương trình (16), Điều 6.2.2.5, TCVN 11823-4:2017 (tr.55)")
    print(f"Công thức:  G = Gp·(g1/Z) + GD·(gm − g1/Z);   Z = {Z:g}"
          f" ({'dùng quy tắc đòn bẩy' if a.lever else 'không dùng đòn bẩy'})")
    print(f"Thay số:    G = {short(a.Gp)}×({a.g1:g}/{Z:g}) + "
          f"{short(a.GD)}×({a.gm:g} − {a.g1:g}/{Z:g})")
    print(f"Kết quả:    G = {num(G)} {a.unit}")
    print("Lưu ý: kiểm tra thuộc TTGH Cường độ II (Bảng 3, Phần 3); g1 là hệ số phân bố MỘT làn.")
    print("Không dùng pt (16) khi việc phân bố đã do quy tắc đòn bẩy quy định cụ thể, hoặc đã")
    print("phân tích theo yêu cầu mặt cắt cứng cho dầm biên có vách ngăn (tr.55, tr.47).")


def cmd_flexure(a):
    """In báo cáo sức kháng uốn danh định — Phần 5, Điều 7.3.2."""
    try:
        r = rcf.flexure(a.fc, a.bw, ds=a.ds, As=a.As, fy=a.fy, b=a.b, hf=a.hf,
                        dp=a.dp, Ap=a.Ap, fpu=a.fpu, fpy=a.fpy, fpe=a.fpe,
                        unbonded=a.unbonded, lambda_i=a.lam_i, n_dev=a.n_dev,
                        asc=a.Asc, dsc=a.dsc)
    except rcf.ValueRange as err:
        print(f"THIẾU / NGOÀI PHẠM VI: {err}")
        sys.exit(2)
    nmm = 1e6  # N.mm -> kN.m
    hinh = "mặt cắt chữ T" if (a.b and a.hf) else "mặt cắt chữ nhật"
    print(f"Sức kháng uốn — {hinh} (Điều 7.3.2.2/7.3.2.3, Phần 5)")
    print(f"Đơn vị: f'c, fy MPa; kích thước mm; kết quả kN·m (pt (31) dùng N.mm)")
    print(f"Trục trung hòa: c = {num(r.c, 1)} mm ; a = β1·c = {num(r.a, 1)} mm")
    print(f"Biến dạng kéo ngoài cùng εt = {r.eps_t:.4f} → {r.mode}")
    if r.fps is not None:
        print(f"Ứng suất DƯL trung bình tại Mn: fps = {num(r.fps, 1)} MPa")
    print(f"Công thức:  Mr = φ·Mn ;  Mn = pt (32), fs = fy, pt (22) {'' if not any('Vi phạm' in n for n in r.notes) else 'VI PHẠM'}")
    print(f"Thay số:    Mn = {num(r.Mn / nmm)} kN·m ;  φ = {coef(r.phi)} (Điều 5.4.2.1)")
    print(f"Kết quả:    Mr = {num(r.Mr / nmm)} kN·m")
    for note in r.notes:
        print(f"Lưu ý:    {note}")
    print("Kiểm tra phụ bắt buộc: As,min Điều 7.3.3 — lệnh `mcr` (fr=0,63√f'c đã khóa đợt 3);")
    print("khống chế nứt Điều 7.3.4 khi ứng suất kéo vượt 80%fr ở TTGH sử dụng.")
    print("Bản nháp kỹ thuật — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")



def cmd_shear(a):
    """In báo cáo sức kháng cắt — Phần 5, Điều 8.3 (đơn vị in: kN)."""
    kn = 1e3
    try:
        if a.method == "simple":
            r = rcs.shear_simple(a.fc, a.bv, a.dv, a.Av, a.fy, a.s,
                                 a.Vu * kn, a.Vp * kn, lightweight=a.light)
        elif a.method == "general-a":
            if a.eps_s is None:
                raise rcs.ValueRange("general-a cần --eps-s (εs tính theo pt 80 — "
                                     "skill chưa tự tính εs vì cần Mu/Nu nội bộ mặt cắt)")
            r = rcs.general_a(a.eps_s, a.fc, a.bv, a.dv, a.Av, a.fy, a.s,
                              a.Vu * kn, a.Vp * kn, lightweight=a.light)
        elif a.method == "general-b":
            if a.eps_x is None or (a.fuc is None and a.sxe is None):
                raise rcs.ValueRange("general-b cần --eps-x và --fuc (Bảng 4, có cốt đai "
                                     "tối thiểu) hoặc --sxe (Bảng 5, thiếu cốt đai tối thiểu)")
            r = rcs.general_b(a.fuc, a.eps_x, a.fc, a.bv, a.dv, a.Av, a.fy, a.s,
                              a.Vp * kn, phi=None if not a.light else 0.8, sxe=a.sxe)
        else:  # simplified 8.3.4.3
            for req in ("Vd", "Vi", "Mmax", "Sc", "Mdnc"):
                if getattr(a, req) is None:
                    raise rcs.ValueRange(f"8.3.4.3 cần --{req}")
            r = rcs.shear_simplified(a.fc, a.bv, a.dv, a.Av, a.fy, a.s,
                                     a.Vd * kn, a.Vi * kn, a.Mmax * 1e6, a.Sc,
                                     a.Snc or a.Sc, a.Mdnc * 1e6, a.fcpe,
                                     a.fpc_core, lightweight=a.light)
    except rcs.ValueRange as err:
        print(f"THIẾU / NGOÀI PHẠM VI: {err}")
        sys.exit(2)
    print(f"Lực cắt — {r.method if isinstance(r, rcs.Shear) else '8.3.4.3 đơn giản hóa Vci/Vcw'} "
          f"(Điều 8.3.4, Phần 5; φ = {coef(r.phi)} theo Điều 5.4.2.1 tr.31)")
    if isinstance(r, rcs.ShearSimplified):
        print(f"Mcre = {num(r.Mcre/1e6)} kN·m (pt 87; fr=0,52√f'c theo Điều 4.2.6)")
        print(f"Vci = {num(r.Vci/kn)} kN ; Vcw = {num(r.Vcw/kn)} kN → quyết định: {r.governing}")
        print(f"Vc  = {num(r.Vc/kn)} kN")
    else:
        print(f"β = {num(r.beta, 2)} ; θ = {num(r.theta, 1)}°")
        print(f"Vc = {num(r.Vc/kn)} kN (pt 74)")
    Vpx = getattr(r, "Vp", 0.0)
    print(f"Vs = {num(r.Vs/kn)} kN (pt 75) ; Vp = {num(Vpx/kn)} kN "
          f"{'(phương pháp 8.3.4.3: Vp=0)' if isinstance(r, rcs.ShearSimplified) else ''}")
    print(f"Vn = {num(r.Vn/kn)} kN (pt 72; trần pt 73 = {num(r.cap/kn)} kN)")
    print(f"Vr = φ·Vn = {num(r.Vr/kn)} kN ; Vu = {num(a.Vu)} kN → "
          f"{'ĐẠT' if r.Vr >= a.Vu*kn else 'KHÔNG ĐẠT'}")
    for n in r.notes:
        print(f"Lưu ý: {n}")
    smax = rcs.s_max(a.dv, rcs.tau_u(a.Vu*kn, a.Vp*kn, a.bv, a.dv, r.phi), a.fc)
    print(f"Cấu tạo: smax = {num(smax,0)} mm (8.2.7 pt 68/69) — bước dùng {num(a.s,0)} mm "
          f"{'ĐẠT' if a.s <= smax else 'VƯỢT'}")
    amin = rcs.av_min(a.bv, a.s, a.fc, a.fy)
    print(f"Av tối thiểu pt (66) = {num(amin,0)} mm² — bố trí {num(a.Av,0)} mm² "
          f"{'ĐẠT' if a.Av >= amin else 'KHÔNG ĐẠT'}")
    print("Bản nháp kỹ thuật — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")


def cmd_mcr(a):
    """Mcr + ngưỡng As,min — Điều 7.3.3 (tr.45-46)."""
    try:
        Mcr = rcf.mcr(a.fc, a.Sc, a.Mdnc * 1e6, Snc=a.Snc, fcpe=a.fcpe,
                      gamma1="precast" if a.precast else "cast-in-place",
                      gamma2="unbonded" if a.unbonded else "bonded",
                      gamma3=a.gamma3)
    except (rcf.ValueRange, KeyError) as err:
        print(f"THIẾU / NGOÀI PHẠM VI: {err}")
        sys.exit(2)
    print(f"Mcr theo pt (33) Điều 7.3.3 — fr = 0,63√f'c = {num(rcs.fr_flexure(a.fc),1)} MPa (Điều 4.2.6)")
    print(f"γ1 = {rcf.GAMMA1['precast' if a.precast else 'cast-in-place']} ; "
          f"γ2 = {rcf.GAMMA2['unbonded' if a.unbonded else 'bonded']} ; γ3 = {rcf.GAMMA3[a.gamma3]}")
    print(f"Thay số: Sc = {num(a.Sc)} mm³ ; Mdnc = {num(a.Mdnc)} kN·m ; fcpe = {num(a.fcpe,1)} MPa")
    print(f"Kết quả: Mcr = {num(Mcr/1e6)} kN·m")
    if a.Mu is not None:
        need = rcf.as_min_required(a.Mu * 1e6, Mcr)
        print(f"Ngưỡng: Mr ≥ min(1,33·Mu = {num(1.33*a.Mu)}, Mcr = {num(Mcr/1e6)}) "
              f"= {num(need/1e6)} kN·m")
        if a.Mr is not None:
            ok = a.Mr * 1e6 >= need
            print(f"Mr đã kiểm = {num(a.Mr)} kN·m → {'ĐẠT' if ok else 'KHÔNG ĐẠT — cần tăng As/Ap'}")
    else:
        print("Truyền --Mu (và --Mr từ lệnh flexure) để kết luận ĐẠT/KHÔNG ĐẠT Điều 7.3.3.")
    print("Bản nháp kỹ thuật — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")   # bảng điều khiển Windows cần UTF-8
    p = argparse.ArgumentParser(
        description="Tính toán sơ bộ cầu đường bộ theo TCVN 11823:2017")
    sub = p.add_subparsers(dest="command", required=True)

    h = sub.add_parser("hl93", help="Mô men / lực cắt gối HL-93 trên dầm giản đơn (một làn)")
    h.add_argument("--L", type=float, required=True, help="nhịp dầm (m)")
    h.add_argument("--axle-factor", type=float, default=1.0, choices=[1.0, 0.65, 0.5],
                   help="giảm tải trọng trục cho đường cấp IV trở xuống")
    h.add_argument("--json", help="ghi đường bao M(x) và V gối ra file JSON cho sketch.py --from")
    h.set_defaults(func=cmd_hl93)

    ct_ = sub.add_parser("continuous",
                         help="HL-93 trên dầm liên tục nhiều nhịp (một làn), Điều 6.1.3.1")
    ct_.add_argument("--spans", type=float, nargs="+", required=True,
                     help="chiều dài các nhịp (m), bội của 0,1 m, ví dụ: --spans 30 40 30")
    ct_.add_argument("--axle-factor", type=float, default=1.0, choices=[1.0, 0.65, 0.5],
                     help="giảm tải trọng trục cho đường cấp IV trở xuống")
    ct_.add_argument("--json", help="ghi đường bao M(x) và phản lực ra file JSON")
    ct_.set_defaults(func=cmd_continuous)

    sf = sub.add_parser("steel-flexure",
                        help="Dầm thép I liên hợp chịu mô men dương — Phần 6, Điều 10.7")
    for name, h in (("bs", "bề rộng bản bê tông có hiệu (mm)"), ("ts", "chiều dày bản (mm)"),
                    ("fc", "f'c bản (MPa)"), ("bc", "bề rộng cánh trên (mm)"),
                    ("tc", "chiều dày cánh trên (mm)"), ("D", "chiều cao bản bụng (mm)"),
                    ("tw", "chiều dày bản bụng (mm)"), ("bt", "bề rộng cánh dưới (mm)"),
                    ("tt", "chiều dày cánh dưới (mm)"), ("Fyc", "Fy cánh chịu nén (MPa)")):
        sf.add_argument(f"--{name}", type=float, required=True, help=h)
    sf.add_argument("--Fyw", type=float, help="Fy bản bụng (MPa), mặc định = Fyc")
    sf.add_argument("--Fyt", type=float, help="Fy cánh chịu kéo (MPa), mặc định = Fyc")
    sf.add_argument("--th", type=float, default=0.0, help="chiều cao vút, đáy bản -> đỉnh cánh trên (mm)")
    sf.add_argument("--Mu", type=float, help="mô men TTGH cường độ (kN·m)")
    sf.add_argument("--continuous", action="store_true", help="mặt cắt trong nhịp dầm liên tục (pt 119)")
    sf.add_argument("--My", type=float, help="mô men chảy My theo Phụ lục D2 (kN·m), cần khi --continuous")
    sf.add_argument("--Rh", type=float, default=1.0, help="hệ số lai Rh (1,0 cho mặt cắt đồng nhất)")
    sf.add_argument("--n", type=float, help="tỷ số mô đun n = Es/Ec (pt 74) — để tính My theo Phụ lục D2")
    sf.add_argument("--MD1", type=float, help="mô men tĩnh tải trên mặt cắt thép, đã nhân hệ số (kN·m)")
    sf.add_argument("--MD2", type=float, help="mô men tĩnh tải trên mặt cắt liên hợp dài hạn, đã nhân hệ số (kN·m)")
    sf.set_defaults(func=cmd_steel_flexure)

    sn = sub.add_parser("steel-negative",
                        help="Dầm thép I liên hợp chịu mô men âm — Phần 6, Điều 10.8")
    for name, h in (("btop", "bề rộng cánh trên (mm)"), ("ttop", "chiều dày cánh trên (mm)"),
                    ("D", "chiều cao bản bụng (mm)"), ("tw", "chiều dày bản bụng (mm)"),
                    ("bbot", "bề rộng cánh dưới — chịu nén (mm)"), ("tbot", "chiều dày cánh dưới (mm)"),
                    ("Fyc", "Fy cánh dưới chịu nén (MPa)"), ("Lb", "chiều dài không giằng cánh nén (mm)"),
                    ("MD1", "|M| tĩnh tải trên mặt cắt thép, đã nhân hệ số (kN·m)"),
                    ("MD2", "|M| tĩnh tải sau liên hợp, đã nhân hệ số (kN·m)"),
                    ("MLL", "|M| hoạt tải + IM, đã nhân hệ số (kN·m)")):
        sn.add_argument(f"--{name}", type=float, required=True, help=h)
    sn.add_argument("--Fyw", type=float, help="Fy bản bụng (MPa), mặc định = Fyc")
    sn.add_argument("--Fyt", type=float, help="Fy cánh trên chịu kéo (MPa), mặc định = Fyc")
    sn.add_argument("--Ar", type=float, default=0.0, help="diện tích cốt thép dọc trong bề rộng có hiệu (mm²)")
    sn.add_argument("--yr", type=float, default=0.0, help="tim cốt thép dọc cao hơn đỉnh cánh trên (mm)")
    sn.add_argument("--Cb", type=float, default=1.0, help="hệ số Cb (pt 138–139), mặc định 1,0")
    sn.set_defaults(func=cmd_steel_negative)

    ss = sub.add_parser("steel-shear", help="Sức kháng cắt bản bụng dầm thép I — Phần 6, Điều 10.9")
    ss.add_argument("--D", type=float, required=True, help="chiều cao bản bụng (mm)")
    ss.add_argument("--tw", type=float, required=True, help="chiều dày bản bụng (mm)")
    ss.add_argument("--Fyw", type=float, required=True, help="Fy bản bụng (MPa)")
    ss.add_argument("--Vu", type=float, help="lực cắt tính toán (kN)")
    ss.add_argument("--d0", type=float, help="khoảng cách sườn tăng cứng ngang (mm); bỏ trống = không tăng cứng")
    ss.add_argument("--end-panel", action="store_true", help="khoang biên đầu dầm (Điều 10.9.3.3)")
    ss.add_argument("--longitudinal", action="store_true", help="có sườn tăng cứng dọc")
    for name in ("bfc", "tfc", "bft", "tft"):
        ss.add_argument(f"--{name}", type=float, help=f"{name} (mm), cần cho pt 148 ở khoang trong")
    ss.set_defaults(func=cmd_steel_shear)

    import steel_fatigue as sf
    sfp = sub.add_parser("steel-fatigue", help="Kiểm tra mỏi chi tiết thép — Phần 6, Điều 6.1.2")
    sfp.add_argument("--category", required=True, choices=list(sf.CATEGORIES), help="loại chi tiết (Bảng 3)")
    sfp.add_argument("--delta-f", type=float, required=True,
                     help="biên độ ứng suất hoạt tải mỏi, đã gồm IM 15%%, chưa nhân γ (MPa)")
    g = sfp.add_mutually_exclusive_group(required=True)
    g.add_argument("--adtt-sl", type=float, help="ADTT một làn (xe/ngày)")
    g.add_argument("--adtt", type=float, help="ADTT một chiều (xe/ngày); dùng cùng --lanes")
    sfp.add_argument("--lanes", type=int, default=1, help="số làn xe tải một chiều (cho p)")
    h = sfp.add_mutually_exclusive_group(required=True)
    h.add_argument("--n", type=float, help="số chu kỳ mỗi lượt xe tải")
    h.add_argument("--member", choices=list(sf.CYCLES), help="loại cấu kiện để tra n (Bảng 6)")
    sfp.add_argument("--length", type=float, default=0.0,
                     help="nhịp (m), hoặc khoảng cách cấu kiện ngang (m), để tra Bảng 6")
    sfp.add_argument("--combo", choices=["I", "II"], help="ép tổ hợp Mỏi I/II (mặc định chọn theo Bảng 4)")
    sfp.set_defaults(func=cmd_steel_fatigue)

    st = sub.add_parser("steel-stud", help="Neo đinh chống cắt — Phần 6, Điều 10.10")
    st.add_argument("--d", type=float, help="đường kính neo đinh (mm)")
    st.add_argument("--h", type=float, help="chiều cao neo đinh (mm)")
    st.add_argument("--channel-L", type=float, help="neo thép U: chiều dài Lc = W vuông góc bản cánh (mm)")
    st.add_argument("--channel-tf", type=float, help="neo thép U: chiều dày bản cánh (mm)")
    st.add_argument("--channel-tw", type=float, help="neo thép U: chiều dày bản bụng (mm)")
    st.add_argument("--nac-As", type=float, help="pt 169: tổng As cốt thép dọc trên gối giữa trong bề rộng có hiệu (mm²)")
    st.add_argument("--nac-fsr", type=float, help="pt 169: biên độ ứng suất mỏi cốt thép dọc trên gối giữa (MPa)")
    for name, h in (("fc", "f'c bản (MPa)"), ("bs", "bề rộng có hiệu bản (mm)"), ("ts", "chiều dày bản (mm)"),
                    ("steel-force", "Fyw·D·tw + Fyt·bft·tft + Fyc·bfc·tfc (N), pt 174"),
                    ("Vf", "biên độ lực cắt đứng mỏi, đã nhân γ mỏi và IM (kN)"),
                    ("Q", "mô men tĩnh bản quy đổi ngắn hạn quanh TTH (mm³)"),
                    ("I", "mô men quán tính liên hợp ngắn hạn (mm⁴)"),
                    ("adtt-sl", "ADTT một làn (xe/ngày)")):
        st.add_argument(f"--{name}", type=float, required=True, help=h)
    st.add_argument("--n-row", type=int, required=True, help="số neo trên một mặt cắt ngang")
    st.add_argument("--cycles", type=float, default=1.0, help="n chu kỳ mỗi lượt xe (Bảng 6 Phần 6)")
    st.add_argument("--pitch", type=float, help="bước neo chọn (mm) để kiểm tra")
    st.add_argument("--row-spacing", type=float, help="cự ly ngang tim–tim neo (mm)")
    st.add_argument("--Ec", type=float, help="Ec bê tông (MPa); mặc định theo pt (8) Phần 5")
    st.add_argument("--wc", type=float, default=2400.0, help="khối lượng riêng bê tông (kg/m³) cho Ec")
    st.add_argument("--Fu", type=float, default=415.0, help="Fu neo (MPa), Điều 4.4: 415")
    st.add_argument("--continuous", action="store_true", help="nhịp liên tục liên hợp ở vùng M âm (pt 176–179)")
    st.set_defaults(func=cmd_steel_stud)

    sk = sub.add_parser("steel-stiffener", help="Sườn tăng cứng ngang / gối — Phần 6, Điều 10.11")
    sk.add_argument("--kind", choices=["transverse", "bearing"], required=True)
    for name, h in (("D", "chiều cao bản bụng (mm)"), ("tw", "chiều dày bản bụng (mm)"),
                    ("Fyw", "Fy bản bụng (MPa)"), ("bt", "chiều rộng nhô ra của sườn (mm)"),
                    ("tp", "chiều dày sườn (mm)"), ("Fys", "Fy sườn (MPa)")):
        sk.add_argument(f"--{name}", type=float, required=True, help=h)
    sk.add_argument("--bf", type=float, help="bề rộng cánh (nén, cho pt 184; cánh nhận tải, cho Apn)")
    sk.add_argument("--d0", type=float, help="trung gian: bề rộng khoang kề nhỏ hơn (mm)")
    sk.add_argument("--single", action="store_true", help="trung gian: sườn một bên")
    sk.add_argument("--Vu", type=float, help="trung gian: lực cắt tính toán trong khoang (kN)")
    for name in ("bfc", "tfc", "bft", "tft"):
        sk.add_argument(f"--{name}", type=float, help=f"{name} (mm), cho Vn khoang khi có --Vu")
    sk.add_argument("--long-bl", type=float, help="trung gian, khoang có sườn dọc: bề rộng sườn dọc bλ (mm), pt 195")
    sk.add_argument("--long-Il", type=float, help="trung gian, khoang có sườn dọc: Iλ sườn dọc (mm⁴), pt 195")
    sk.add_argument("--Ru", type=float, help="gối: phản lực gối tính toán (kN)")
    sk.add_argument("--clip", type=float, default=0.0, help="gối: vát góc tránh đường hàn cánh–bụng (mm)")
    sk.add_argument("--pairs", type=int, default=1, choices=[1, 2], help="gối: số cặp sườn")
    sk.add_argument("--spacing", type=float, default=0.0, help="gối: khoảng cách tim hai cặp sườn (mm)")
    sk.set_defaults(func=cmd_steel_stiffener)

    be = sub.add_parser("bearing-elastomer",
                        help="Gối chất dẻo cốt thép — Phần 14, Điều 7.5 (PP B) / 7.6 (PP A)")
    be.add_argument("--method", choices=["A", "B"], required=True, help="phương pháp A (7.6) hoặc B (7.5)")
    be.add_argument("--L", type=float, help="kích thước vuông góc trục quay, song song trục dọc cầu (mm)")
    be.add_argument("--W", type=float, help="kích thước song song trục quay (mm)")
    be.add_argument("--D", type=float, help="đường kính gối tròn (mm)")
    for name, h in (("hri", "chiều dày một lớp chất dẻo trong (mm)"), ("hs", "chiều dày bản thép (mm)"),
                    ("G", "mô đun cắt chất dẻo ở 23 °C (MPa)"),
                    ("P-st", "phản lực tĩnh tải TTGH sử dụng (kN)")):
        be.add_argument(f"--{name}", type=float, required=True, help=h)
    be.add_argument("--n-inner", type=int, required=True, help="số lớp chất dẻo trong")
    be.add_argument("--cover", type=float, default=0.0, help="lớp phủ ngoài trên (mm); dưới lấy bằng nếu không nhập")
    be.add_argument("--cover-bot", type=float, help="lớp phủ ngoài dưới (mm)")
    be.add_argument("--P-cy", type=float, default=0.0, help="phản lực hoạt tải TTGH sử dụng, hệ số 1,0 (kN)")
    be.add_argument("--theta-st", type=float, default=0.0, help="góc quay tĩnh quanh trục ngang cầu (rad)")
    be.add_argument("--theta-cy", type=float, default=0.0, help="góc quay chu kỳ quanh trục ngang cầu (rad)")
    be.add_argument("--theta-doc-st", type=float, help="góc quay tĩnh quanh trục dọc cầu (rad), PP B")
    be.add_argument("--theta-doc-cy", type=float, help="góc quay chu kỳ quanh trục dọc cầu (rad), PP B")
    be.add_argument("--delta-st", type=float, default=0.0, help="biến dạng cắt tĩnh ΔS (mm)")
    be.add_argument("--delta-cy", type=float, default=0.0, help="biến dạng cắt chu kỳ (mm)")
    be.add_argument("--Fy", type=float, default=250.0, help="Fy bản thép (MPa)")
    be.add_argument("--dFTH", type=float, default=165.0, help="(ΔF)TH Loại A (MPa), Bảng 7 Phần 6")
    be.add_argument("--b-net", type=float, help="chiều rộng thực bản thép khi có lỗ (mm)")
    be.add_argument("--si-ban-in", action="store_true", help="tính Si theo chữ in (L − W) — ⚠ lỗi in")
    be.add_argument("--pt59", choices=["W"], help="chấp nhận diễn giải mẫu số pt 59 = W để kiểm ổn định PP B")
    be.add_argument("--fixed", action="store_true", help="cầu cố định cản dịch chuyển ngang (pt 62)")
    be.add_argument("--no-ext-plates", action="store_true", help="gối không dán tấm thép ngoài (kiểm pt 68)")
    be.add_argument("--restrained", action="store_true", help="đã có hệ kiềm chế ngang (pt 68)")
    be.add_argument("--ptfe", action="store_true", help="PP A: có tấm PTFE / tấm trượt trên đỉnh (G tới 1,75)")
    be.add_argument("--shear-prevented", action="store_true", help="PP A: ngăn được biến dạng cắt (+10%)")
    be.add_argument("--h-total", type=float, help="PP A: tổng chiều dày gối (mm), mặc định hrt + (n+1)·hs")
    be.add_argument("--eps-layer", type=float, help="PP A: ứng biến nén một lớp trong để kiểm lún 0,09·hri")
    be.set_defaults(func=cmd_bearing_elastomer)

    pp = sub.add_parser("pile", help="Sức kháng dọc trục cọc đơn — Phần 10, Điều 7.3.8.6 / 8.3.5")
    pp.add_argument("--kind", choices=["driven", "drilled"], required=True)
    pp.add_argument("--D", type=float, required=True, help="đường kính / cạnh cọc (mm)")
    pp.add_argument("--layer", action="append", required=True,
                    help="lớp từ trên xuống, dạng 'h=… type=dinh|roi|da g=γ′(kN/m³) …' (lặp lại; mũi = đáy lớp cuối)")
    pp.add_argument("--tip", help="ghi đè dữ liệu mũi, vd 'method=nordlund alpha_t=0.7 Nq=50 qL=10'")
    pp.add_argument("--shape", choices=["tron", "vuong"], default="tron", help="cọc đóng: tiết diện")
    pp.add_argument("--non-displacement", action="store_true", help="cọc đóng không chiếm chỗ (pt 70)")
    pp.add_argument("--omega", type=float, default=0.0, help="góc nghiêng cọc ω (độ), Nordlund")
    pp.add_argument("--Ksc", type=float, help="Ks,c Hình 31 (CPT)")
    pp.add_argument("--sigma0", type=float, default=0.0, help="σ'v tại đỉnh lớp 1 (MPa)")
    pp.add_argument("--fc", type=float, help="cọc khoan: f'c bê tông (MPa), cắt qu ở pt 96")
    pp.add_argument("--single", action="store_true", help="cọc khoan: móng một cọc đỡ trụ (φ × 0,8)")
    pp.add_argument("--Pu", type=float, help="lực nén tính toán (kN) để kiểm")
    pp.set_defaults(func=cmd_pile)

    import ps_loss as psl
    pl_ = sub.add_parser("ps-loss",
                         help="Mất mát dự ứng suất — Phần 5, Điều 9.5 (pt 121–140, Bảng 6, 10)")
    pl_.add_argument("--grade", default="strand-1860", choices=list(psl.STEEL),
                     help="loại thép DƯL Bảng 1 (tr.26)")
    pl_.add_argument("--post", action="store_true", help="kéo sau (mặc định kéo trước)")
    pl_.add_argument("--method", default="approx", choices=["approx", "refined"],
                     help="ΔfpLT: approx = pt 127 ; refined = pt 130–140 (chỉ kéo trước)")
    pl_.add_argument("--fpbt", type=float, help="kéo trước: ứng suất ngay trước truyền lực (MPa)")
    pl_.add_argument("--fpj", type=float, help="kéo sau: ứng suất khi kích (MPa)")
    pl_.add_argument("--Aps", type=float, required=True, help="diện tích thép DƯL (mm²)")
    pl_.add_argument("--Ag", type=float, required=True, help="diện tích mặt cắt nguyên dầm (mm²)")
    pl_.add_argument("--Ig", type=float, help="mô men quán tính dầm (mm⁴)")
    pl_.add_argument("--e", type=float, help="độ lệch tâm cáp so với trọng tâm dầm, dương phía dưới (mm)")
    pl_.add_argument("--Mg", type=float, default=0.0, help="mô men trọng lượng bản thân tại Mmax (kN·m)")
    pl_.add_argument("--fcgp", type=float, help="nhập trực tiếp fcgp (MPa); kéo trước bỏ trống để lặp")
    pl_.add_argument("--fci", type=float, required=True, help="f'ci (MPa); chưa biết lấy 0,80f'c")
    pl_.add_argument("--fc", type=float, help="f'c dầm (MPa) — refined, tính Ec pt 8")
    pl_.add_argument("--wc", type=float, default=2400.0, help="tỷ trọng bê tông (kg/m³) cho pt 8")
    pl_.add_argument("--Ep", type=float, help="ghi đè Ep (MPa)")
    pl_.add_argument("--Eci", type=float, help="ghi đè Eci (MPa)")
    pl_.add_argument("--Ec", type=float, help="ghi đè Ec dầm (MPa) — refined")
    pl_.add_argument("--H", type=float, required=True, help="độ ẩm tương đối trung bình năm (%)")
    pl_.add_argument("--noncomposite", action="store_true",
                     help="dầm không bản liên hợp (pt 127 không áp dụng → cảnh báo)")
    # ma sát / kéo sau
    pl_.add_argument("--x", type=float, default=0.0, help="chiều dài từ đầu kích (mm)")
    pl_.add_argument("--alpha", type=float, default=0.0, help="tổng góc đổi hướng (rad)")
    pl_.add_argument("--duct", default="strand-galvanized", choices=list(psl.FRICTION),
                     help="loại ống Bảng 10 (tr.90)")
    pl_.add_argument("--mu", type=float, help="μ (mặc định Bảng 10; khoảng → cận trên)")
    pl_.add_argument("--deviator", action="store_true", help="cáp ngoài qua ống chuyển hướng, pt 124")
    pl_.add_argument("--N", type=int, default=1, help="số bó giống nhau, pt 126")
    pl_.add_argument("--slab", action="store_true", help="kết cấu bản: ΔfpES = 25% pt 126")
    pl_.add_argument("--dfpA", type=float, default=0.0,
                     help="mất mát tụt neo ΔfpA (MPa) — nhập, reference không có công thức")
    # refined
    pl_.add_argument("--ti", type=float, default=1.0, help="tuổi lúc truyền lực (ngày)")
    pl_.add_argument("--td", type=float, default=90.0, help="tuổi lúc đổ bản (ngày)")
    pl_.add_argument("--tf", type=float, default=20000.0, help="tuổi thời điểm cuối (ngày)")
    pl_.add_argument("--VS", type=float, default=90.0, help="tỷ lệ V/S (mm), pt 2")
    pl_.add_argument("--Ac", type=float, help="diện tích liên hợp nguyên (mm²); mặc định Ag")
    pl_.add_argument("--Ic", type=float, help="I liên hợp (mm⁴); mặc định Ig")
    pl_.add_argument("--epc", type=float, help="lệch tâm cáp so với TT liên hợp (mm); mặc định e")
    pl_.add_argument("--dfcd", type=float, default=0.0,
                     help="Δfcd pt 137 (MPa), âm khi giảm nén tại trọng tâm cáp")
    pl_.add_argument("--Ad", type=float, default=0.0, help="diện tích bản liên hợp (mm²); 0 = 9.5.4.4")
    pl_.add_argument("--Ecdeck", type=float, help="Ec bản (MPa)")
    pl_.add_argument("--ed", type=float, default=0.0, help="lệch tâm bản so với TT liên hợp (mm)")
    pl_.add_argument("--eps-ddf", dest="eps_ddf", type=float, default=0.0, help="εddf co ngót bản, pt 6")
    pl_.add_argument("--psi-d", dest="psi_d", type=float, help="ψd(tf,td) từ biến bản, pt 1")
    pl_.set_defaults(func=cmd_ps_loss)

    fp = sub.add_parser("footing", help="Móng nông — Phần 10, Điều 6: B', lệch tâm, qR, trượt, lún")
    for name, h in (("B", "bề rộng móng (m)"), ("L", "chiều dài móng (m)"), ("Df", "chiều sâu đặt móng (m)")):
        fp.add_argument(f"--{name}", type=float, required=True, help=h)
    fp.add_argument("--ground", choices=["soil", "rock"], default="soil")
    fp.add_argument("--method-q", choices=["theory", "spt", "cpt"], default="theory",
                    help="theory: pt 28–36; spt: pt 48; cpt: pt 49")
    fp.add_argument("--c", type=float, default=0.0, help="lực dính / Su (MPa)")
    fp.add_argument("--phi", type=float, default=0.0, help="Φf (độ)")
    fp.add_argument("--rho", type=float, default=1900.0, help="khối lượng riêng đất (kg/m³)")
    fp.add_argument("--Dw", type=float, help="độ sâu mực nước ngầm từ mặt đất (m)")
    fp.add_argument("--N160", type=float, help="N̄160 trung bình đến 1,5B dưới đáy (pt 48)")
    fp.add_argument("--qc", type=float, help="q̄c trung bình trong chiều sâu B (MPa, pt 49)")
    fp.add_argument("--eB", type=float, help="lệch tâm theo B (m)")
    fp.add_argument("--eL", type=float, help="lệch tâm theo L (m)")
    fp.add_argument("--MB", type=float, help="mô men quanh trục song song L (kN·m); eB = MB/Vu")
    fp.add_argument("--ML", type=float, help="mô men quanh trục song song B (kN·m); eL = ML/Vu")
    fp.add_argument("--Vu", type=float, help="lực đứng có hệ số, TTGH cường độ (kN)")
    fp.add_argument("--Hu", type=float, help="lực ngang có hệ số (kN) — kiểm trượt")
    fp.add_argument("--V", type=float, help="lực đứng KHÔNG hệ số (kN) cho iq, iγ (pt 34–35)")
    fp.add_argument("--H", type=float, help="lực ngang KHÔNG hệ số (kN) cho ic, iq, iγ")
    fp.add_argument("--theta", type=float, default=0.0, help="θ pt 36 (độ); 0 → n = (2+L/B)/(1+L/B)")
    fp.add_argument("--use-dq", action="store_true", help="dùng dq Bảng 20 (đất trên đáy rắn chắc như lớp dưới)")
    fp.add_argument("--local-shear", action="store_true", help="cắt cục bộ/chọc thủng pt 37–38")
    fp.add_argument("--phi-b", choices=["clay", "sand_cpt", "sand_spt", "meyerhof", "rock", "plate"],
                    help="khóa φb Bảng 8 (mặc định: clay nếu Φf = 0, meyerhof nếu Φf > 0)")
    fp.add_argument("--soil", choices=["sand", "clay"], default="sand", help="loại đất cho trượt")
    fp.add_argument("--precast", action="store_true", help="bê tông lắp ghép (tanδ = 0,8·tanφf)")
    fp.add_argument("--pad", action="store_true", help="sét có lớp đệm hạt đầm chặt ≥ 150 mm")
    fp.add_argument("--Rep", type=float, help="sức kháng bị động Rep (kN)")
    fp.add_argument("--V-slide", type=float, help="lực đứng dùng cho trượt (kN), mặc định V rồi Vu")
    fp.add_argument("--Es", type=float, help="Es (MPa) → tính lún đàn hồi pt 10")
    fp.add_argument("--nu", type=float, default=0.3, help="hệ số Poisson")
    fp.add_argument("--q0", type=float, help="áp lực Sử dụng I (MPa); mặc định V/A'")
    fp.add_argument("--rigid", action="store_true", help="βz cột cứng Bảng 13")
    fp.add_argument("--S-allow", type=float, help="lún cho phép (mm)")
    fp.set_defaults(func=cmd_footing)

    rcp = sub.add_parser("rc-column", help="Cột BTCT chịu nén lệch tâm — Phần 5 Điều 7.4: "
                                           "giới hạn thép, Pr, P–M, độ mảnh, uốn hai chiều")
    rcp.add_argument("--b", type=float, help="bề rộng chữ nhật, phương x (mm)")
    rcp.add_argument("--h", type=float, help="chiều cao chữ nhật, phương uốn của --Mu (mm)")
    rcp.add_argument("--D", type=float, help="đường kính cột tròn (mm)")
    rcp.add_argument("--fc", type=float, required=True, help="f'c (MPa)")
    rcp.add_argument("--fy", type=float, default=420.0, help="fy cốt thép dọc (MPa)")
    rcp.add_argument("--bars", help="lớp thép quanh trục x: \"As:d,As:d\" (mm², d từ thớ nén theo h, mm)")
    rcp.add_argument("--bars-y", help="lớp thép quanh trục y: \"As:d,...\" (d từ mép theo b) — cho --Muy")
    rcp.add_argument("--n", type=int, help="số thanh dọc (tròn: đều trên vòng; chữ nhật: theo chu vi)")
    rcp.add_argument("--db", type=float, help="đường kính thanh dọc (mm)")
    rcp.add_argument("--cover", type=float, default=50.0, help="lớp bảo vệ tới mép thanh dọc (mm)")
    rcp.add_argument("--tie", choices=["spiral", "tie"], default="tie", help="đai xoắn (pt 44) / đai thường (pt 45)")
    rcp.add_argument("--Pu", type=float, required=True, help="lực dọc có hệ số, nén dương (kN)")
    rcp.add_argument("--Mu", type=float, default=0.0, help="mômen quanh trục x có hệ số, M2b (kN·m)")
    rcp.add_argument("--Mus", type=float, help="M2s — phần mômen gây chuyển vị ngang, cột không giằng (kN·m)")
    rcp.add_argument("--Muy", type=float, help="mômen quanh trục y (kN·m) — uốn hai chiều 7.4.5")
    rcp.add_argument("--lu", type=float, help="chiều dài không giằng λu (m) → xét độ mảnh 7.4.3")
    rcp.add_argument("--K", type=float, default=1.0, help="hệ số chiều dài có hiệu")
    rcp.add_argument("--sway", action="store_true", help="cột không giằng chống chuyển vị ngang")
    rcp.add_argument("--K-braced", type=float, default=1.0, help="K thanh có giằng dùng cho δb khi --sway")
    rcp.add_argument("--M1M2", type=float, help="M1/M2 (dương: cong một chiều) cho giới hạn 34 − 12·M1/M2 và Cm")
    rcp.add_argument("--transverse", action="store_true", help="có tải ngang giữa hai gối → Cm = 1,0")
    rcp.add_argument("--betad", type=float, default=0.0, help="βd pt 41–42")
    rcp.add_argument("--Ec", type=float, help="Ec (MPa); mặc định pt 8 với wc = 2400")
    rcp.add_argument("--sumPu", type=float, help="ΣPu nhóm cột cho δs (kN)")
    rcp.add_argument("--sumPe", type=float, help="ΣPe nhóm cột cho δs (kN)")
    rcp.add_argument("--Dc", type=float, help="đường kính lõi tới mép ngoài đai xoắn (mm) → pt 49")
    rcp.add_argument("--rho-s", type=float, help="ρs thực tế của đai xoắn")
    rcp.add_argument("--fyh", type=float, help="fyh đai xoắn (MPa), mặc định = fy")
    rcp.add_argument("--out-csv", help="ghi các điểm tương tác trục x ra CSV (kN, kN·m)")
    rcp.set_defaults(func=cmd_rc_column)

    eap = sub.add_parser("earth-pressure",
                         help="Áp lực đất ngang — Phần 3, Điều 10: k_o, k_a, k_p, biểu đồ có nước ngầm, ES, LS, "
                              "AEP tường neo, động đất MSE giản lược")
    eap.add_argument("--phi", type=float, required=True, help="φ'_f góc ma sát trong có hiệu (độ)")
    eap.add_argument("--delta", type=float, default=0.0, help="δ góc ma sát đất–tường, Bảng 20 (độ)")
    eap.add_argument("--beta", type=float, default=0.0, help="β góc mặt đất đắp với phương ngang (độ)")
    eap.add_argument("--theta", type=float, default=90.0,
                     help="θ góc lưng tường với phương ngang, đo phía tường (Hình 6); 90 = lưng đứng")
    eap.add_argument("--gamma", type=float, default=19.0, help="trọng lượng riêng tổng của đất (kN/m³)")
    eap.add_argument("--gamma-sat", type=float, help="trọng lượng riêng bão hòa dưới mực nước (kN/m³)")
    eap.add_argument("--H", type=float, required=True, help="chiều cao tường (m)")
    eap.add_argument("--Dw", type=float, help="độ sâu mực nước ngầm sau tường từ mặt đất đắp (m)")
    eap.add_argument("--OCR", type=float, default=1.0, help="tỷ lệ quá cố kết cho k_o (pt 24)")
    eap.add_argument("--qs", type=float, default=0.0, help="tải chất thêm rải đều ES (kPa), pt 38")
    eap.add_argument("--ls", choices=["abutment", "parallel"],
                     help="bật LS: abutment = Bảng 22 (mố vuông góc), parallel = Bảng 23 (tường song song xe)")
    eap.add_argument("--ls-dist", type=float, default=0.0, help="lưng tường tới lề xe chạy (m), Bảng 23")
    eap.add_argument("--case", choices=["active", "at-rest", "passive", "all"], default="active")
    eap.add_argument("--c", type=float, default=0.0, help="lực dính c (kPa) — bị động đất dính pt 27")
    eap.add_argument("--kp-curve", type=float, help="k_p đọc từ Hình 7/8 (đường cong δ/φ = −1)")
    eap.add_argument("--kp-ratio", type=float, help="δ/φ_f để tra R (−0,7…0); mặc định −δ/φ")
    eap.add_argument("--kp-R", type=float, help="R nhập tay (bỏ qua bảng R)")
    eap.add_argument("--eq-fluid", choices=["loose", "medium", "dense"],
                     help="thêm phương pháp chất lỏng tương đương, γ_eq theo Bảng 21")
    eap.add_argument("--aep-H1", type=float, help="AEP tường neo: mặt đất tới tầng neo trên cùng (m)")
    eap.add_argument("--aep-Hn1", type=float, help="AEP nhiều tầng neo: đáy hố đào tới tầng neo dưới cùng (m)")
    eap.add_argument("--A", type=float, help="hệ số gia tốc A → động đất MSE giản lược (P11 pt 18–24)")
    eap.add_argument("--gamma-EQ", type=float, default=1.0, help="γ_EQ trong pt 19–24")
    eap.add_argument("--kh", type=float,
                     help="hệ số gia tốc ngang động đất k_h (nhập tay) → Mononobe–Okabe (NGOÀI BẢN IN): k_AE, P_AE, ΔP_AE")
    eap.add_argument("--kv", type=float, default=0.0, help="hệ số gia tốc đứng k_v cho M-O (dương = hướng lên)")
    eap.set_defaults(func=cmd_earth_pressure)

    wp = sub.add_parser("wall-stability",
                        help="Ổn định mố / tường chắn trọng lực, tường hẫng trên móng nông — Phần 11 Điều 5–6")
    for name, h in (("H", "chiều cao tường từ đỉnh thân tới đáy móng (m)"), ("toe", "chiều dài mũi (m)"),
                    ("stem", "bề dày chân thân tường (m)"), ("tbase", "bề dày bản đáy (m)")):
        wp.add_argument(f"--{name}", type=float, required=True, help=h)
    wp.add_argument("--ka", type=float, help="hệ số áp lực đất chủ động (Phần 3 Điều 10.5); bỏ trống thì cần --phi-s")
    wp.add_argument("--phi-s", type=float, help="góc ma sát đất đắp (độ): tính ka theo pt 25–26 với δ = β = 0")
    wp.add_argument("--ls-auto", action="store_true", help="lấy heq theo Bảng 22 Phần 3 (mố) khi không nhập --heq")
    wp.add_argument("--heel", type=float, help="chiều dài gót (m); bỏ trống thì = B − toe − stem")
    wp.add_argument("--B", type=float, help="bề rộng đáy (m); kiểm = toe + stem + heel")
    wp.add_argument("--stem-top", type=float, help="bề dày đỉnh thân (m), mặt trước vát; mặc định = --stem")
    wp.add_argument("--hs", type=float, help="chiều cao đất lấp trên gót (m); mặc định H − tbase")
    wp.add_argument("--gamma-c", type=float, help="trọng lượng riêng bê tông (kN/m³); mặc định ρ = 2320 kg/m³")
    wp.add_argument("--gamma-s", type=float, help="trọng lượng riêng đất đắp (kN/m³); mặc định ρ = 1925 kg/m³")
    wp.add_argument("--qs", type=float, help="tải chất thêm rải đều ES (kPa), pt 38")
    wp.add_argument("--heq", type=float, help="chiều cao đất tương đương LS (m), Bảng 22–23 Phần 3")
    wp.add_argument("--Pdc", type=float, help="phản lực tĩnh tải kết cấu trên (kN/m) — mố")
    wp.add_argument("--Pdw", type=float, help="phản lực lớp phủ kết cấu trên (kN/m)")
    wp.add_argument("--Pll", type=float, help="phản lực hoạt tải kết cấu trên (kN/m, đã gồm IM)")
    wp.add_argument("--xP", type=float, help="vị trí phản lực kết cấu trên, tính từ mép mũi (m)")
    wp.add_argument("--Hx", type=float, help="lực ngang thêm ĐÃ hệ số (kN/m), ví dụ BR, FR")
    wp.add_argument("--yHx", type=float, help="cao độ lực ngang thêm, tính từ đáy móng (m)")
    wp.add_argument("--ground", choices=["soil", "rock"], default="soil")
    wp.add_argument("--qR", type=float, help="sức kháng ép tính toán (MPa, đã nhân φ)")
    wp.add_argument("--qn", type=float, help="sức kháng ép danh định (MPa) → qR = 0,55·qn (Bảng 1)")
    wp.add_argument("--c", type=float, help="lực dính nền (MPa) — tính qn qua footing (pt 28)")
    wp.add_argument("--phi", type=float, help="Φf nền (độ) — tính qn qua footing (pt 28)")
    wp.add_argument("--gamma-f", type=float, help="trọng lượng riêng đất nền (kN/m³); mặc định = --gamma-s")
    wp.add_argument("--Df", type=float, help="chiều sâu đặt móng (m); mặc định = tbase")
    wp.add_argument("--Dw", type=float, help="độ sâu mực nước ngầm (m)")
    wp.add_argument("--phi-b", choices=["clay", "sand_cpt", "sand_spt", "meyerhof", "rock", "plate"],
                    help="dùng φb Bảng 8 Phần 10 thay 0,55 Bảng 1 Phần 11")
    wp.add_argument("--soil", choices=["sand", "clay"], default="sand", help="đất nền cho trượt")
    wp.add_argument("--phi-f", type=float, help="góc ma sát đất nền dưới đáy (độ) — trượt pt 51")
    wp.add_argument("--Su", type=float, help="cường độ kháng cắt không thoát nước (MPa) — trượt trên sét")
    wp.add_argument("--precast", action="store_true", help="đáy lắp ghép: tanδ = 0,8·tanφf")
    wp.add_argument("--pad", action="store_true", help="sét có lớp đệm hạt ≥ 150 mm")
    wp.add_argument("--phi-tau", choices=["precast_sand", "cip_sand", "clay", "soil_soil"],
                    help="dùng φτ Bảng 8 Phần 10 thay 1,0 Bảng 1 Phần 11")
    wp.add_argument("--kp", type=float, help="hệ số bị động đất trước mũi → Rep (6.3.5, tùy chọn)")
    wp.add_argument("--D-front", type=float, help="chiều sâu đất trước mũi tới đáy móng (m); mặc định Df")
    wp.add_argument("--kae", type=float, help="hệ số áp lực động đất (nhập) → thêm tổ hợp Đặc biệt I; "
                    "bỏ trống + có --kh, --phi-s → tính theo Mononobe–Okabe (ngoài bản in)")
    wp.add_argument("--kh", type=float, default=0.0, help="hệ số gia tốc ngang cho lực quán tính tường + đất gót "
                    "(và kae M-O khi không nhập --kae)")
    wp.add_argument("--gamma-eq", type=float, default=0.0, help="γEQ cho LL/LS ở Đặc biệt I (0–1)")
    wp.set_defaults(func=cmd_wall_stability)

    pg = sub.add_parser("pile-group", help="Nhóm cọc — Phần 10, Điều 7.3.9–7.3.11, 8.3.6 (nén, nhổ) "
                                            "và 7.2.3 (lún móng tương đương, pt 52–54)")
    pg.add_argument("--kind", choices=["driven", "drilled"], required=True)
    pg.add_argument("--rows", type=int, required=True, help="số hàng cọc (phương Y)")
    pg.add_argument("--cols", type=int, required=True, help="số cọc mỗi hàng (phương B)")
    pg.add_argument("--D", type=float, required=True, help="đường kính / cạnh cọc (mm)")
    pg.add_argument("--s", type=float, help="khoảng cách tim–tim theo phương cột (mm)")
    pg.add_argument("--s-y", type=float, help="khoảng cách tim–tim giữa các hàng (mm), mặc định = s")
    pg.add_argument("--sD", type=float, help="s/D thay cho --s")
    pg.add_argument("--Bg", type=float, help="ghi đè bề rộng hình bao nhóm (mm)")
    pg.add_argument("--Yg", type=float, help="ghi đè chiều dài hình bao nhóm (mm)")
    pg.add_argument("--soil", choices=["dinh", "roi"], required=True, help="đất dính (sét) / đất rời")
    # cọc đơn: nhập hoặc tính như lệnh pile
    pg.add_argument("--Rn1", type=float, help="sức kháng danh định cọc đơn (kN)")
    pg.add_argument("--RR1", type=float, help="sức kháng tính toán cọc đơn φ·Rn (kN)")
    pg.add_argument("--layer", action="append",
                    help="như lệnh pile: 'h=… type=dinh|roi|da g=…' (mm, kN/m³, MPa) → tính cọc đơn trước")
    pg.add_argument("--tip", help="như lệnh pile: ghi đè dữ liệu mũi")
    pg.add_argument("--shape", choices=["tron", "vuong"], default="tron")
    pg.add_argument("--non-displacement", action="store_true")
    pg.add_argument("--omega", type=float, default=0.0)
    pg.add_argument("--Ksc", type=float)
    pg.add_argument("--sigma0", type=float, default=0.0, help="σ'v tại đỉnh lớp 1 (MPa)")
    pg.add_argument("--fc", type=float, help="cọc khoan: f'c (MPa)")
    # nén nhóm
    pg.add_argument("--cap-firm", action="store_true", help="bệ tiếp xúc chắc với đất (7.3.9: η = 1)")
    pg.add_argument("--surface-stiff", action="store_true", help="đất mặt cứng (7.3.9: η = 1)")
    pg.add_argument("--special", action="store_true", help="Bảng 23: điều kiện đặc biệt (η = 1 khi s ≥ 2D)")
    pg.add_argument("--R-block", type=float, help="sét: Rn móng khối quy ước (kN), tự tính theo Điều 6")
    pg.add_argument("--Pu", type=float, help="lực nén tính toán lên nhóm (kN)")
    # nhổ nhóm
    pg.add_argument("--Pu-up", type=float, help="lực nhổ tính toán lên nhóm (kN)")
    pg.add_argument("--Rs1-up", type=float, help="Rs ma sát cọc đơn dùng cho nhổ (kN), nếu không có --layer")
    pg.add_argument("--phi-up", type=float, help="φup cọc đơn (Bảng 9/10); mặc định bình quân từ --layer")
    pg.add_argument("--X", type=float, help="pt 75: bề rộng khối (mm), mặc định Bg")
    pg.add_argument("--Y", type=float, help="pt 75: chiều dài khối (mm), mặc định Yg")
    pg.add_argument("--Z", type=float, help="pt 75: chiều sâu khối (mm), mặc định chiều dài cọc")
    pg.add_argument("--Su", type=float, help="pt 75: Su trung bình dọc khối (MPa)")
    pg.add_argument("--Wg", type=float, help="pt 75: trọng lượng khối đất + cọc + bệ (kN)")
    pg.add_argument("--W-block", type=float, help="đất rời: trọng lượng nêm 4:1 Hình 32, đã trừ đẩy nổi (kN)")
    # lún nhóm — móng tương đương
    pg.add_argument("--Q", type=float, help="tĩnh tải thường xuyên tại đỉnh nhóm, không gồm cọc + đất giữa cọc (kN)")
    pg.add_argument("--case", choices=["a", "b", "c", "d", "16"], default="d",
                    help="sơ đồ Hình 15a–d / Hình 16 (mặc định d: 2/3·Db, lan 1H:4V)")
    pg.add_argument("--Db", type=float, help="chiều sâu cọc ngập trong lớp chịu lực (mm); mặc định L − z_bear")
    pg.add_argument("--z-bear", type=float, default=0.0, help="độ sâu đỉnh lớp chịu lực dưới đáy bệ (mm)")
    pg.add_argument("--no-upper-spread", action="store_true", help="bỏ lan 1H:4V phía trên móng tương đương")
    pg.add_argument("--N160", type=float, help="pt 52: N160 trung bình trong chiều sâu B dưới móng tương đương")
    pg.add_argument("--qc", type=float, help="pt 53: qc trung bình (MPa)")
    pg.add_argument("--Es", type=float, help="lún đàn hồi pt 10 trên móng tương đương (MPa)")
    pg.add_argument("--nu", type=float, default=0.3)
    pg.add_argument("--flexible", action="store_true", help="βz cột mềm Bảng 13 (mặc định bệ cứng)")
    pg.add_argument("--settle-layer", action="append",
                    help="lớp dưới móng tương đương: 'h=… type=set s0=… e0=… Cc=… Cr=… sp=…' hoặc "
                         "'h=… type=hough Cp=… s0=…' (mm, MPa); z=… độ sâu đỉnh lớp nếu không liền")
    pg.add_argument("--S-allow", type=float, help="lún cho phép (mm)")
    pg.set_defaults(func=cmd_pile_group)

    mp = sub.add_parser("mse-wall",
                        help="Tường chắn đất có cốt (MSE) — Phần 11 Điều 10: kích thước, ổn định ngoài, ổn định trong")
    mp.add_argument("--H", type=float, required=True, help="chiều cao tường tính từ đỉnh bệ (m)")
    mp.add_argument("--L", type=float, required=True, help="chiều dài cốt (m), ≥ 0,7H (10.2.1)")
    mp.add_argument("--reinf", choices=["strip", "grid", "geogrid", "geotextile", "geosynthetic"], required=True,
                    help="loại cốt: dải thép | lưới thép | lưới địa kỹ thuật | vải địa kỹ thuật (geosynthetic = geogrid)")
    mp.add_argument("--Sv", type=float, help="khoảng cách đứng các lớp cốt đều (m); lớp đầu tại Sv/2")
    mp.add_argument("--z1", type=float, help="độ sâu lớp cốt trên cùng (m), dùng với --Sv")
    mp.add_argument("--levels", help="danh sách độ sâu lớp cốt từ đỉnh tường (m), cách nhau dấu phẩy")
    mp.add_argument("--phi-r", type=float, required=True, help="góc ma sát đất đắp có cốt (độ), ≤ 40, > 34 cần thí nghiệm")
    mp.add_argument("--gamma-r", type=float, help="trọng lượng riêng đất có cốt (kN/m³); mặc định ρ = 1925 kg/m³")
    mp.add_argument("--phi-f", type=float, help="góc ma sát đất đắp sau khối cốt (độ); mặc định 30°")
    mp.add_argument("--gamma-f", type=float, help="trọng lượng riêng đất đắp sau (kN/m³); mặc định = --gamma-r")
    mp.add_argument("--qs", type=float, help="tĩnh tải chất thêm rải đều (kPa)")
    mp.add_argument("--heq", type=float, help="chiều cao đất tương đương hoạt tải (m), ≥ 0,6 m (10.10.2)")
    mp.add_argument("--ls-auto", action="store_true", help="heq = max(Bảng 22 Phần 3; 0,6 m)")
    mp.add_argument("--b", type=float, help="bề rộng dải thép / bề rộng lưới thép (mm)")
    mp.add_argument("--t", type=float, help="chiều dày danh định dải thép En (mm)")
    mp.add_argument("--Sh", type=float, help="khoảng cách ngang giữa các cốt thép (m) → Rc = b/Sh")
    mp.add_argument("--D", type=float, help="đường kính thanh dọc lưới thép (mm)")
    mp.add_argument("--n-bars", type=int, help="số thanh dọc của một lưới thép")
    mp.add_argument("--t-cross", type=float, help="chiều dày (đường kính) thanh ngang lưới thép (mm) — F* Hình 11")
    mp.add_argument("--St", type=float, help="khoảng cách thanh ngang lưới thép (mm) — F* Hình 11")
    mp.add_argument("--Fy", type=float, help="giới hạn chảy cốt thép (MPa)")
    mp.add_argument("--Cu", type=float, help="hệ số đồng nhất Cu của đất đắp (dải có gờ); mặc định 4,0")
    mp.add_argument("--smooth", action="store_true", help="dải thép trơn (F* = 0,4)")
    mp.add_argument("--design-life", type=float, default=100, help="tuổi thọ thiết kế (năm), mặc định 100 (5.1)")
    mp.add_argument("--zinc", type=float, default=0.086, help="chiều dày lớp mạ kẽm (mm), tối thiểu 0,086")
    mp.add_argument("--Tult", type=float, help="cường độ kéo giới hạn MARV cốt địa kỹ thuật (kN/m)")
    mp.add_argument("--RF", type=float, help="hệ số chiết giảm tổng RF; bỏ trống thì Bảng 4 (7,0 / 3,5)")
    mp.add_argument("--RF-ID", type=float, help="RF hư hại lắp đặt")
    mp.add_argument("--RF-CR", type=float, help="RF từ biến")
    mp.add_argument("--RF-D", type=float, help="RF hóa học, sinh học")
    mp.add_argument("--CR-cr", type=float, help="hệ số chiết giảm cường độ liên kết theo thời gian (pt 16)")
    mp.add_argument("--temporary", action="store_true", help="tường tạm thời (RF mặc định 3,5)")
    mp.add_argument("--Rc", type=float, help="tỷ lệ phủ của cốt; mặc định b/Sh (thép) hoặc 1 (địa kỹ thuật)")
    mp.add_argument("--ground", choices=["soil", "rock"], default="soil")
    mp.add_argument("--qR", type=float, help="sức kháng ép tính toán (MPa, đã nhân φ)")
    mp.add_argument("--qn", type=float, help="sức kháng ép danh định (MPa) → qR = 0,65·qn (Bảng 1)")
    mp.add_argument("--c", type=float, help="lực dính đất nền (MPa) — tính qn qua footing (pt 28)")
    mp.add_argument("--phi", type=float, help="góc ma sát đất nền (độ): trượt và qn; mặc định 30° cho trượt")
    mp.add_argument("--gamma-found", type=float, help="trọng lượng riêng đất nền (kN/m³); mặc định = --gamma-r")
    mp.add_argument("--Dw", type=float, help="độ sâu mực nước ngầm (m)")
    mp.add_argument("--Su", type=float, help="cường độ kháng cắt không thoát nước nền (MPa) — trượt trên sét")
    mp.add_argument("--rho-int", type=float, help="góc ma sát tương tác đất–cốt ρ (độ), cốt liên tục")
    mp.add_argument("--continuous", action="store_true", help="coi lưới thép là cốt liên tục khi kiểm trượt")
    mp.add_argument("--embed", type=float, help="độ chôn tấm mặt tường (m) — cũng là Df cho ép nền")
    mp.add_argument("--embed-case", choices=["flat", "slope", "scour", "river"], default="flat",
                    help="điều kiện độ chôn 10.2.2: flat 300 mm, slope/scour 600 mm, river = xói + 600 mm")
    mp.add_argument("--scour", type=float, help="chiều sâu xói (m) khi --embed-case river")
    mp.add_argument("--flexible", action="store_true", help="mặt tường mềm: Sv ≤ 600 mm (10.2.3.2)")
    mp.add_argument("--A", type=float, help="hệ số gia tốc động đất → thêm Đặc biệt I (pt 18–31)")
    mp.add_argument("--gamma-eq", type=float, default=0.0, help="γEQ cho hoạt tải chất thêm ở Đặc biệt I (0–1)")
    mp.set_defaults(func=cmd_mse_wall)

    cu_p = sub.add_parser("culvert", help="Kết cấu vùi — Phần 12: tải đất (Fe/Ft), hoạt tải qua đất, "
                                          "ống kim loại gợn sóng (TL, oằn, FF), ống nhựa, tải cống hộp/ống BTCT, "
                                          "thiết kế ống BTCT (10.4.2) và cống hộp BTCT (11.4)")
    cu_p.add_argument("--type", required=True,
                      choices=["metal", "spiral-steel", "spiral-al", "plate", "longspan", "plastic", "box", "rcpipe",
                               "rcpipe-design", "rcbox-design"],
                      help="metal: ống KL gợn sóng; spiral-*: ống dải xoắn; plate: bản mỏng; longspan: Điều 8; "
                           "plastic: Điều 12; box/rcpipe: chỉ tải (Điều 11.2 / 10.2); rcpipe-design: thiết kế "
                           "trực tiếp ống BTCT (10.4.2); rcbox-design: mặt cắt cống hộp BTCT (11.4)")
    cu_p.add_argument("--D", type=float, help="đường kính/khẩu độ S (mm); ống nhựa: đường kính tim vách")
    cu_p.add_argument("--span", type=float, help="nhịp (mm) — thay --D cho vòm/hộp")
    cu_p.add_argument("--rise", type=float, help="chiều cao ngoài B'c (mm), ống BTCT — lớp phủ Bảng 4")
    cu_p.add_argument("--H-fill", type=float, help="chiều dày đất đắp trên đỉnh (m) — bắt buộc trừ rcpipe-design; "
                                                    "rcbox-design: quyết định dùng pt 219 (≥ 0,6 m)")
    cu_p.add_argument("--gamma-s", type=float, help="trọng lượng riêng đất (kN/m³), mặc định ρ = 1900 kg/m³")
    cu_p.add_argument("--install", choices=["embankment", "trench"], default="embankment",
                      help="đắp nền (Fe pt 61) / đào hào (Ft pt 63) — cống hộp BTCT")
    cu_p.add_argument("--loose", action="store_true", help="không đầm chặt hai bên (Fe ≤ 1,40 thay 1,15)")
    cu_p.add_argument("--Bc", type=float, help="bề rộng ngoài cống (mm) — hộp/ống BTCT")
    cu_p.add_argument("--Bd", type=float, help="bề rộng hào (mm) — đào hào")
    cu_p.add_argument("--Kmu", help="Kμ' Hình 12: granular_min|sand_gravel|saturated_top|clay|saturated_clay hoặc số")
    cu_p.add_argument("--install-type", type=int, default=1, choices=[1, 2, 3, 4],
                      help="loại lắp đặt chuẩn ống BTCT (VAF Bảng 16)")
    cu_p.add_argument("--live", choices=["HL93", "none"], default="none", help="HL93: bật hoạt tải qua đất")
    cu_p.add_argument("--traffic", choices=["parallel", "perpendicular"], default="parallel",
                      help="xe chạy song song (6.1.2.6.2) / vuông góc (6.1.2.6.3) với nhịp cống")
    cu_p.add_argument("--vehicle", choices=["both", "truck", "tandem"], default="both")
    cu_p.add_argument("--m-lane", type=float, help="hệ số làn m (mặc định 1,20 — một làn)")
    cu_p.add_argument("--eta-EV", type=float, default=1.0, help="η cho EV (Điều 5.4: không dư)")
    cu_p.add_argument("--eta-LL", type=float, default=1.0, help="η cho LL")
    cu_p.add_argument("--A", type=float, help="diện tích vách (mm²/mm)")
    cu_p.add_argument("--I", type=float, help="mô men quán tính (mm⁴/mm)")
    cu_p.add_argument("--r", type=float, help="bán kính quán tính gợn sóng (mm)")
    cu_p.add_argument("--Fy", type=float, help="cường độ chảy (MPa), thép Bảng A9: 228")
    cu_p.add_argument("--Fu", type=float, help="cường độ kéo (MPa), thép Bảng A9: 310")
    cu_p.add_argument("--E", type=float, help="mô đun đàn hồi kim loại (MPa), mặc định 200000")
    cu_p.add_argument("--k", type=float, default=0.22, help="hệ số độ cứng đất (7.2.4: 0,22)")
    cu_p.add_argument("--RT", type=float, help="bán kính đỉnh (mm) — longspan, S = 2RT (8.3.2)")
    cu_p.add_argument("--corr", help="mã gợn sóng cho giới hạn FF: Bảng 2 (steel-12.7, al-25.4, steel-plate-pipe…) "
                                     "hoặc Bảng 3 (spiral-steel-emb-19x19x190…)")
    cu_p.add_argument("--FF-limit", type=float, help="giới hạn FF nhập tay (mm/N)")
    cu_p.add_argument("--seam", type=float, help="sức kháng danh định mối nối dọc (N/mm, Bảng A7/A8)")
    cu_p.add_argument("--pipe", help="ống nhựa Bảng 21: pe-solid-F714|pe-corr-M294|pe-profile-F894-334433C|"
                                     "pe-profile-F894-335434C|pvc-solid-12454C|pvc-solid-12364C|"
                                     "pvc-profile-12454C|pvc-profile-12364C")
    cu_p.add_argument("--soil", help="đất đắp Bảng 22: Sn-100|Sn-95|Sn-90|Sn-85|Si-95|Si-90|Si-85|Cl-95|Cl-90|Cl-85")
    cu_p.add_argument("--backfill", choices=["gravel-loose", "gravel-dense", "sand-loose", "sand-dense"],
                      help="Bảng 24 (Df) cho ứng biến kết hợp")
    cu_p.add_argument("--life", choices=["0", "50", "75"], default="75", help="Fu, E theo tuổi thọ (Bảng 21)")
    cu_p.add_argument("--Aeff", type=float, help="diện tích hữu hiệu vách (mm²/mm), mặc định = A")
    cu_p.add_argument("--Do", type=float, help="đường kính ngoài ống nhựa (mm)")
    cu_p.add_argument("--ID", type=float, help="đường kính trong ống nhựa (mm)")
    cu_p.add_argument("--c", type=float, help="khoảng cách trục trung hòa – thớ ngoài (mm), pt 81")
    cu_p.add_argument("--Hs-water", type=float, help="mực nước trên đường chân vòm (m), pt 68")
    cu_p.add_argument("--hw", type=float, help="mặt nước trên đỉnh ống (m), pt 73")
    g_rc = cu_p.add_argument_group("thiết kế BTCT (rcpipe-design / rcbox-design) — nội lực trên 1 m dài")
    g_rc.add_argument("--Mu", type=float, help="mô men tính toán (kN·m/m)")
    g_rc.add_argument("--Nu", type=float, help="lực dọc tính toán (kN/m), dương khi nén — ống")
    g_rc.add_argument("--Vu", type=float, help="lực cắt tính toán (kN/m); ống: tại mặt cắt Mn/(Vu·d) = 3,0")
    g_rc.add_argument("--Ms", type=float, help="mô men TTGH sử dụng (kN·m/m) — kiểm nứt Fcr ống")
    g_rc.add_argument("--Ns", type=float, help="lực dọc TTGH sử dụng (kN/m), dương khi nén")
    g_rc.add_argument("--h", type=float, help="bề dày vách ống / bản, tường hộp (mm)")
    g_rc.add_argument("--d", type=float, help="chiều cao có hiệu (mm); thiếu → d = h − cover − db/2")
    g_rc.add_argument("--cover", type=float, help="lớp bảo vệ phía chịu kéo tb (mm)")
    g_rc.add_argument("--db", type=float, help="đường kính cốt thép chịu kéo (mm)")
    g_rc.add_argument("--fc", type=float, help="f'c (MPa)")
    g_rc.add_argument("--fy", type=float, help="fy cốt thép (MPa)")
    g_rc.add_argument("--As", type=float, help="As bố trí (mm²/m) để kiểm; thiếu → chỉ tính As yêu cầu")
    g_rc.add_argument("--cage", choices=["double", "single", "ellip"], default="double",
                      help="ống: hai lồng / một lồng tròn đơn / lồng e-líp")
    g_rc.add_argument("--face", choices=["inner", "outer"], default="inner",
                      help="ống: mặt chịu kéo — inner (đỉnh/đáy), outer (hông)")
    g_rc.add_argument("--Sl", type=float, help="ống: cự ly cốt thép vòng (mm) — pt 41")
    g_rc.add_argument("--n-layers", type=float, default=1.0, choices=[1.0, 2.0], help="ống: n pt 41 (1 hoặc 2 lớp)")
    g_rc.add_argument("--C1-type", type=int, default=3, choices=[1, 2, 3], help="ống: loại cốt thép Bảng 17")
    g_rc.add_argument("--Fcr-lim", type=float, default=1.0, help="ống: ngưỡng Fcr (bản in không ghi; mặc định 1,0)")
    g_rc.add_argument("--sv", type=float, help="ống: cự ly cốt đai hướng tâm (mm)")
    g_rc.add_argument("--fy-v", type=float, help="ống: fy cốt đai / khả năng neo (MPa), mặc định = --fy")
    g_rc.add_argument("--rs", type=float, help="ống: bán kính thép trong (mm), mặc định Si/2 + (h − d)")
    g_rc.add_argument("--precast", action="store_true", help="hộp: đúc sẵn (mặc định đổ tại chỗ)")
    g_rc.add_argument("--member", choices=["top", "bottom", "wall"], default="top", help="hộp: bản nắp/đáy/tường")
    g_rc.add_argument("--single-cell", action="store_true", help="hộp một cửa — Vc tối thiểu 14.5.3 Phần 5")
    g_rc.add_argument("--support", choices=["fixed", "simple"], default="fixed",
                      help="hộp một cửa: bản ngàm với tường / đỡ giản đơn")
    g_rc.add_argument("--cover-case", choices=["traffic", "fill_lt600", "other"], default="other",
                      help="hộp đúc sẵn, Bảng 13 Phần 5: xe trực tiếp trên nắp / đất < 600 mm / khác")
    g_rc.add_argument("--wc-factor", type=float, default=1.0, help="hệ số W/C Điều 12.3 Phần 5 (0,8 / 1,2)")
    g_rc.add_argument("--steel", choices=["A615-420", "A706-420"], default="A615-420",
                      help="hộp đổ tại chỗ: γ3 trong Mcr (pt 33 Phần 5)")
    cu_p.set_defaults(func=cmd_culvert)

    rlp = sub.add_parser("railing", help="Lan can ô tô — Phần 13 Điều 7.3: Bảng 2, đường chảy tường, cột–dầm, tổ hợp")
    rlp.add_argument("--level", required=True, choices=["TL-1", "TL-2", "TL-3", "TL-4", "TL-5"],
                     help="cấp thử nghiệm (Bảng 2, tr.18; bản in không có TL-6)")
    rlp.add_argument("--type", choices=["wall", "post-beam", "combined"], default="wall")
    rlp.add_argument("--H", type=float, help="chiều cao tường Hw (mm)")
    rlp.add_argument("--Mb", type=float, default=0.0, help="sức kháng uốn dầm đỉnh tường (kN·m)")
    rlp.add_argument("--Mw", type=float, help="sức kháng uốn tường quanh trục đứng (kN·m/m)")
    rlp.add_argument("--Mc", type=float, help="sức kháng uốn tường hẫng quanh trục ngang (kN·m/m)")
    rlp.add_argument("--fc", type=float, help="f'c bê tông tường (MPa) — tính Mw/Mc từ cốt thép")
    rlp.add_argument("--fy", type=float, help="fy cốt thép (MPa)")
    rlp.add_argument("--As-w", type=float, help="cốt ngang chịu kéo cho Mw (mm²/m)")
    rlp.add_argument("--d-w", type=float, help="d cho Mw (mm)")
    rlp.add_argument("--As-c", type=float, help="cốt đứng chịu kéo cho Mc (mm²/m)")
    rlp.add_argument("--d-c", type=float, help="d cho Mc (mm)")
    rlp.add_argument("--Lt", type=float, help="ghi đè Lt (mm); mặc định Bảng 2")
    rlp.add_argument("--end", action="store_true", help="va ở đầu tường/mối nối (pt 8–9) hoặc đầu đơn nguyên (pt 12)")
    rlp.add_argument("--Mp", type=float, help="Mp các thanh tham gia khớp dẻo (kN·m)")
    rlp.add_argument("--Pp", type=float, help="sức kháng ngang một cột (kN)")
    rlp.add_argument("--L", type=float, help="khoảng cách cột (mm)")
    rlp.add_argument("--N", type=int, default=10, help="số nhịp lớn nhất xét (pt 10–12)")
    rlp.add_argument("--Y", type=float, help="Ȳ hợp lực các thanh, cột–dầm (mm)")
    rlp.add_argument("--HR", type=float, help="cao độ thanh lan can kim loại (mm) — tổ hợp")
    rlp.add_argument("--RR", type=float, help="RR sức kháng thanh trên 1 nhịp (kN) — tổ hợp")
    rlp.add_argument("--RR2", type=float, help="R'R sức kháng thanh qua 2 nhịp (kN) — tổ hợp")
    rlp.add_argument("--Mpost", type=float, help="sức kháng uốn cột (kN·m) — lực xuống phần hẫng pt 20")
    rlp.add_argument("--Wb", type=float, help="bề rộng tấm đáy cột (mm)")
    rlp.add_argument("--D", type=float, help="mép ngoài tấm đáy tới hàng bu lông trong cùng (mm)")
    rlp.add_argument("--X", type=float, help="mép ngoài tấm đáy tới mặt cắt xét (mm), pt 23–24")
    rlp.set_defaults(func=cmd_railing)

    jp = sub.add_parser("joint", help="Khe co giãn — Phần 14 Điều 4–5: ΔT pt 46 (Bảng 24), co ngót/từ biến, W pt 1–2")
    jp.add_argument("--L", type=float, required=True, help="chiều dài giãn nở từ khe tới điểm trung hòa (m)")
    jp.add_argument("--material", choices=["concrete", "lightweight", "steel"], default="concrete",
                    help="vật liệu quyết định α (10,8 / 9,0 / 11,7 ×10⁻⁶ /°C)")
    jp.add_argument("--structure", choices=["concrete", "composite", "steel"],
                    help="cột Bảng 24: KC bê tông / mặt cầu BT trên dầm thép / mặt cầu thép (mặc định theo --material)")
    jp.add_argument("--zone", choices=["north", "south"], help="Bắc / Nam vĩ độ 16°B (Đèo Hải Vân)")
    jp.add_argument("--altitude", type=float, help="cao độ trên mặt biển (m); > 700 m phía bắc: Tmin − 5 °C")
    jp.add_argument("--Tmin", type=float, help="nhiệt độ thấp nhất thiết kế (°C), thay Bảng 24")
    jp.add_argument("--Tmax", type=float, help="nhiệt độ cao nhất thiết kế (°C), thay Bảng 24")
    jp.add_argument("--Tset", type=float, help="nhiệt độ lắp đặt = trung bình 24 h trước khi lắp (°C)")
    jp.add_argument("--alpha", type=float, help="hệ số giãn nở nhiệt nhập tay (1/°C)")
    jp.add_argument("--eps-sh", type=float, help="ứng biến co ngót còn lại sau khi lắp khe (nhập trực tiếp)")
    jp.add_argument("--H", type=float, help="độ ẩm tương đối (%%) cho pt 3, 7")
    jp.add_argument("--VS", type=float, help="tỷ lệ thể tích/bề mặt V/S (mm)")
    jp.add_argument("--fci", type=float, help="f'ci (MPa)")
    jp.add_argument("--t-set", type=float, help="tuổi bê tông (ngày, từ cuối bảo dưỡng) lúc lắp khe")
    jp.add_argument("--t-end", type=float, help="thời điểm xét cuối (ngày), ví dụ 10000")
    jp.add_argument("--early-dry", action="store_true", help="bê tông để khô trước 5 ngày: εsh +20%%")
    jp.add_argument("--eps-el", type=float, help="ứng biến đàn hồi nén dọc trục lâu dài σ/Ec (cho từ biến)")
    jp.add_argument("--psi", type=float, help="hệ số từ biến còn lại sau khi lắp khe (nhập trực tiếp)")
    jp.add_argument("--ti", type=float, help="tuổi bê tông lúc đặt tải (ngày) cho pt 1")
    jp.add_argument("--segmental", action="store_true", help="KCPT phân đoạn: γCR,SH = γp DC = 1,25")
    jp.add_argument("--dps", type=float, default=0.0, help="co ngắn do DƯL sau khi lắp khe (mm)")
    jp.add_argument("--tol", type=float, default=0.0, help="sai số lắp ráp (mm), cộng cả mở và đóng")
    jp.add_argument("--extra-open", type=float, default=0.0, help="chuyển vị mở khác: lún, cố kết (mm)")
    jp.add_argument("--extra-close", type=float, default=0.0, help="chuyển vị đóng khác (mm)")
    jp.add_argument("--gap-set", type=float, help="khe hở lúc lắp đặt theo hướng xe chạy (mm; mô đun: mỗi ô)")
    jp.add_argument("--joint", choices=["single", "modular", "finger", "longitudinal"], default="single")
    jp.add_argument("--n-gaps", type=int, default=1, help="số ô khe mô đun")
    jp.add_argument("--skew", type=float, default=0.0, help="góc chéo của khe (độ)")
    jp.add_argument("--finger-overlap", type=float, help="chiều dài cài răng lược lúc lắp (mm)")
    jp.set_defaults(func=cmd_joint)

    c = sub.add_parser("combine", help="Tổ hợp tải trọng có hệ số, in theo khuôn báo cáo 4 dòng")
    c.add_argument("--limit-state", choices=list(LIMIT_STATES), required=True)
    c.add_argument("--dc", type=float, default=0.0, help="tác dụng của DC")
    c.add_argument("--dw", type=float, default=0.0, help="tác dụng của DW")
    c.add_argument("--truck", type=float, required=True,
                   help="tác dụng của xe tải thiết kế / tandem (CHƯA nhân IM)")
    c.add_argument("--lane", type=float, default=0.0, help="tác dụng của tải trọng làn")
    g = c.add_mutually_exclusive_group()
    g.add_argument("--m", type=float, default=1.0,
                   help="hệ số làn m, hoặc hệ số phân bố g (đã chứa m)")
    g.add_argument("--lanes", type=int, help="tra m theo Bảng 7 theo số làn chịu tải")
    c.add_argument("--eta", type=float, default=1.0, help="hệ số điều chỉnh tải η")
    c.add_argument("--use-min", action="store_true", help="dùng γp nhỏ nhất (DC 0,90, DW 0,65)")
    c.add_argument("--deck-joint", action="store_true", help="khe nối bản mặt cầu: IM = 75%%")
    c.add_argument("--resistance", type=float,
                   help="sức kháng φRn để kết luận ĐẠT / KHÔNG ĐẠT")
    c.add_argument("--symbol", default="M", help="ký hiệu nội lực (M, V, ...)")
    c.add_argument("--unit", default="kN·m", help="đơn vị nội lực")
    c.set_defaults(func=cmd_combine)

    f = sub.add_parser("deflection", help="Độ võng hoạt tải của dầm giản đơn")
    f.add_argument("--L", type=float, required=True, help="nhịp dầm (m)")
    f.add_argument("--EI", type=float, required=True, help="độ cứng chống uốn (kN·m²)")
    f.add_argument("--g", type=float, default=1.0, help="hệ số phân bố cho một dầm, đã gồm hệ số làn m "
                        "(Điều 5.2.6.2 Phần 2 → Điều 6.1.1.2 Phần 3)")
    f.add_argument("--pedestrian", action="store_true",
                   help="có tải người đi bộ → giới hạn L/1000")
    f.add_argument("--axle-factor", type=float, default=1.0, choices=[1.0, 0.65, 0.5])
    f.set_defaults(func=cmd_deflection)

    x = sub.add_parser("dist", help="Hệ số phân bố hoạt tải g cho một dầm (Phần 4, Điều 6.2.2)")
    x.add_argument("--kind", choices=["moment", "shear"], required=True,
                   help="mô men hay lực cắt")
    x.add_argument("--place", choices=["interior", "exterior"], required=True,
                   help="dầm giữa hay dầm biên")
    x.add_argument("--section", required=True,
                   help="loại mặt cắt theo Bảng 4: a e k i j d b c f g h "
                        "steel-grid steel-box corrugated")
    x.add_argument("--S", type=float, help="bước dầm (mm)")
    x.add_argument("--L", type=float, help="nhịp lấy theo Bảng 5 (mm)")
    x.add_argument("--ts", type=float, help="bề rộng bản bê tông Ts (mm)")
    x.add_argument("--tg", type=float, help="bề dày bản mặt Tg (mm)")
    x.add_argument("--Kg", type=float, help="tham số độ cứng dọc Kg (mm⁴)")
    x.add_argument("--Nb", type=int, help="số dầm")
    x.add_argument("--Nc", type=int, help="số ngăn hộp bê tông")
    x.add_argument("--NL", type=int, help="số làn thiết kế")
    x.add_argument("--d", type=float, help="chiều cao dầm (mm)")
    x.add_argument("--b", type=float, help="bề rộng dầm hộp (mm)")
    x.add_argument("--I", type=float, help="mô men quán tính (mm⁴)")
    x.add_argument("--J", type=float, help="mô men chống xoắn St. Venant (mm⁴)")
    x.add_argument("--mu", type=float, help="hệ số Poisson")
    x.add_argument("--W", type=float, help="bề rộng cầu mép-to-mép (mm)")
    x.add_argument("--de", type=float,
                   help="khoảng cách từ tim bụng dầm biên tới bó vỉa/lan can (mm, dương vào trong)")
    x.add_argument("--We", type=float,
                   help="nửa khoảng cách bụng dầm biên cộng phần nhô (mm)")
    x.add_argument("--theta", type=float,
                   help="góc nghiêng hàng h của Bảng 6 (độ) — KHÔNG phải góc chéo")
    x.add_argument("--skew", type=float,
                   help="góc chéo cầu (độ) — nhân hệ số Bảng 9 (mô men) / Bảng 13 (lực cắt)")
    x.add_argument("--g-int", type=float,
                   help="ghi đè g dầm trong (≥2 làn) khi Bảng 6/11 ngoài phạm vi")
    x.set_defaults(func=cmd_dist)

    sp = sub.add_parser("special",
                        help="Tải đặc biệt — xe quá tải + giao thông thường, pt (16) tr.55")
    sp.add_argument("--Gp", type=float, required=True,
                    help="nội lực/ứng suất do xe quá tải cấp phép (kN hoặc kN·mm — bản in ghi vậy)")
    sp.add_argument("--GD", type=float, required=True,
                    help="nội lực do tải thiết kế HL-93 (cùng đơn vị Gp)")
    sp.add_argument("--g1", type=float, required=True, help="g phân bố MỘT làn")
    sp.add_argument("--gm", type=float, required=True, help="g phân bố nhiều làn")
    sp.add_argument("--lever", action="store_true",
                    help="Z = 1,0 (phân bố một làn tính theo quy tắc đòn bẩy)")
    sp.add_argument("--unit", default="kN·mm", help="đơn vị của G")
    sp.set_defaults(func=cmd_special)

    fx = sub.add_parser("flexure",
                        help="Sức kháng uốn mặt cắt BTCT/DƯL — Phần 5, Điều 7.3.2")
    fx.add_argument("--fc", type=float, required=True,
                    help="cường độ nén đặc trưng bê tông 28 ngày f'c (MPa)")
    fx.add_argument("--bw", type=float, required=True, help="bề rộng bản bụng (mm)")
    fx.add_argument("--b", type=float,
                    help="bề rộng hiệu dụng bản cánh chịu nén (mm) — dùng cho chữ T")
    fx.add_argument("--hf", type=float, default=0.0, help="bề dày bản cánh hf (mm)")
    fx.add_argument("--ds", type=float,
                    help="từ thớ nén ngoài cùng tới trọng tâm thép kéo thường (mm)")
    fx.add_argument("--As", type=float, default=0.0,
                    help="diện tích cốt thép thường chịu kéo (mm²)")
    fx.add_argument("--fy", type=float, help="giới hạn chảy cốt thép thường (MPa)")
    fx.add_argument("--dp", type=float,
                    help="từ thớ nén ngoài cùng tới trọng tâm bó DƯL (mm)")
    fx.add_argument("--Ap", type=float, default=0.0, help="diện tích thép DƯL (mm²)")
    fx.add_argument("--fpu", type=float, help="cường độ chịu kéo quy định cáp DƯL (MPa)")
    fx.add_argument("--fpy", type=float, help="giới hạn chảy thép DƯL (MPa)")
    fx.add_argument("--fpe", type=float,
                    help="ứng suất hiệu dụng DƯL sau mọi mất mát (MPa)")
    fx.add_argument("--unbonded", action="store_true",
                    help="DƯL không dính bám — dùng pt (27)-(30) thay (23)-(26)")
    fx.add_argument("--lam-i", dest="lam_i", type=float,
                    help="chiều dài bó tao thép giữa các neo (mm) — pt (28)")
    fx.add_argument("--n-dev", dest="n_dev", type=int, default=0,
                    help="số gối đỡ mà bó đi qua giữa các neo — pt (28)")
    fx.add_argument("--Asc", type=float, default=0.0,
                    help="diện tích cốt thép chịu nén (mm²)")
    fx.add_argument("--dsc", type=float,
                    help="từ thớ nén ngoài cùng tới trọng tâm thép chịu nén (mm)")
    fx.set_defaults(func=cmd_flexure)

    sh = sub.add_parser("shear",
                        help="Sức kháng cắt Vr=φVn — Phần 5, Điều 8.3 (đơn giản / "
                             "tổng quát a,b / đơn giản hóa Vci-Vcw)")
    sh.add_argument("--method", required=True,
                    choices=["simple", "general-a", "general-b", "simplified"],
                    help="simple=8.3.4.1 (khong DƯL, β=2 θ=45); general-a=8.3.4.2(a) "
                         "pt77-79; general-b=8.3.4.2(b) Bảng 4; simplified=8.3.4.3 "
                         "Vci/Vcw cotθ pt89")
    sh.add_argument("--fc", type=float, required=True, help="f'c (MPa)")
    sh.add_argument("--bv", type=float, required=True, help="bề rộng bụng hiệu dụng bv (mm)")
    sh.add_argument("--dv", type=float, required=True,
                    help="chiều cao chịu cắt hiệu dụng dv (mm) — ≥ max(0,9de, 0,72h)")
    sh.add_argument("--Av", type=float, required=True,
                    help="diện tích cốt thép ngang trong bước s (mm²)")
    sh.add_argument("--s", type=float, required=True, help="bước cốt đai song song trục (mm)")
    sh.add_argument("--fy", type=float, default=420.0, help="fy cốt ngang (MPa)")
    sh.add_argument("--Vu", type=float, required=True, help="lực cắt tính toán (kN)")
    sh.add_argument("--Vp", type=float, default=0.0, help="thành phần DƯL theo hướng cắt (kN)")
    sh.add_argument("--eps-s", dest="eps_s", type=float,
                    help="εs (pt 80) cho general-a")
    sh.add_argument("--fuc", type=float, help="vu/f'c = Vu/(bv·dv·f'c) không thứ nguyên (hàng Bảng 4) cho general-b")
    sh.add_argument("--eps-x", dest="eps_x", type=float, help="εx (pt 82-84) cho general-b")
    sh.add_argument("--sxe", type=float, help="sxe (mm, pt 85) cho general-b khi thiếu cốt đai tối thiểu → tra Bảng 5")
    sh.add_argument("--Vd", type=float, help="lực cắt tĩnh tải không nhân hệ số DC+DW (kN) — simplified")
    sh.add_argument("--Vi", type=float, help="lực cắt tính toán đồng thời Mmax (kN) — simplified")
    sh.add_argument("--Mmax", type=float, help="mômen đã nhân hệ số lớn nhất (kN·m) — simplified")
    sh.add_argument("--Sc", type=float, help="môđun tiết diện liên hợp Sc (mm³) — simplified/Mcr")
    sh.add_argument("--Snc", type=float, help="môđun tiết diện không liên hợp (mm³)")
    sh.add_argument("--Mdnc", type=float, help="mômen tĩnh tải không nhân hệ số (kN·m)")
    sh.add_argument("--fcpe", type=float, default=0.0, help="ứng suất nén DƯL hiệu dụng tại thớ kéo (MPa)")
    sh.add_argument("--fpc", dest="fpc_core", type=float, default=0.0,
                    help="fpc nén tại trọng tâm (MPa, dương nén) — Vcw pt (88)")
    sh.add_argument("--light", action="store_true", help="bê tông nhẹ — φ cắt 0,80 (tr.31)")
    sh.set_defaults(func=cmd_shear)

    mc = sub.add_parser("mcr",
                        help="Mômen nứt Mcr + ngưỡng As,min — Phần 5, Điều 7.3.3 pt (33)")
    mc.add_argument("--fc", type=float, required=True, help="f'c (MPa)")
    mc.add_argument("--Sc", type=float, required=True, help="môđun tiết diện Sc (mm³)")
    mc.add_argument("--Snc", type=float, help="môđun tiết diện không liên hợp Snc (mm³) — mặc định = Sc")
    mc.add_argument("--Mdnc", type=float, required=True, help="mômen tĩnh tải không nhân hệ số (kN·m)")
    mc.add_argument("--fcpe", type=float, default=0.0, help="ứng suất nén DƯL hiệu dụng tại thớ kéo do tải ngoài (MPa)")
    mc.add_argument("--precast", action="store_true", help="kết cấu đúc sẵn lắp ghép (γ1=1,2; ngược lại 1,6)")
    mc.add_argument("--unbonded", action="store_true", help="bó không dính bám (γ2=1,0)")
    mc.add_argument("--gamma3", required=True, choices=list(rcf.GAMMA3),
                    help="γ3: A615-420=0,67 · A706-420=0,75 · PS=1,0")
    mc.add_argument("--Mu", type=float, help="mômen tính toán ULS (kN·m) — nếu cho, in ngưỡng 1,33Mu và so Mr")
    mc.add_argument("--Mr", type=float, help="Mr = φMn đã tính (kN·m) — để kết luận ĐẠT/KHÔNG ĐẠT")
    mc.set_defaults(func=cmd_mcr)

    a = p.parse_args(argv)
    if getattr(a, "lanes", None) is not None:
        a.m = multiple_presence_factor(a.lanes)
    a.func(a)


if __name__ == "__main__":
    main()
