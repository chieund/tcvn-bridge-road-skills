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
