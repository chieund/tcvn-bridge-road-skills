"""Kiểm tra mỏi do tải trọng của chi tiết thép — TCVN 11823-6:2017 Điều 6.1.2.

Nguồn (đã soi ảnh trang in):
  - pt (1) γ·Δf ≤ (ΔF)n, Điều 6.1.2.2 (tr.36–37).
  - Chọn Mỏi I / Mỏi II theo Bảng 4 (tr.55), Điều 6.1.2.3 (tr.37).
  - pt (2)–(4), Bảng 5 (A), Bảng 6 (n), Bảng 7 ((ΔF)TH), Điều 6.1.2.5 (tr.55–57).
  - γ Mỏi I = 1,50, Mỏi II = 0,75: Bảng 3 Phần 3 (LIMIT_STATES trong bridge_calc).
  - ADTT_SL = p·ADTT, p = 1,00 / 0,85 / 0,80: Điều 6.1.4.2 Phần 3 (pt 11, tr.26).

A lấy theo Bảng 5, không theo cột hằng số của Bảng 3: mục 1.2 Bảng 3 in 3,93×10¹¹ cho loại B,
Bảng 5 và các dòng B khác là 39,3×10¹¹ (LOI-IN.md). Bảng 5 in "E″" cho loại có ngưỡng 18 MPa,
Bảng 3 và Bảng 7 in "E′" — cùng một loại.
"""

# Bảng 5 (A, MPa³), Bảng 7 ((ΔF)TH, MPa), Bảng 4 ((ADTT)SL 75 năm tương đương tuổi thọ vĩnh cửu)
CATEGORIES = {
    "A":  dict(A=82.0e11, th=165.0, adtt_inf=530),
    "B":  dict(A=39.3e11, th=110.0, adtt_inf=860),
    "B'": dict(A=20.0e11, th=83.0, adtt_inf=1035),
    "C":  dict(A=14.4e11, th=69.0, adtt_inf=1290),
    "C'": dict(A=14.4e11, th=83.0, adtt_inf=745),
    "D":  dict(A=7.21e11, th=48.0, adtt_inf=1875),
    "E":  dict(A=3.61e11, th=31.0, adtt_inf=3530),
    "E'": dict(A=1.28e11, th=18.0, adtt_inf=6485),
}
GAMMA = {"I": 1.50, "II": 0.75}
LANE_FRACTION = {1: 1.00, 2: 0.85, 3: 0.80}          # ≥ 3 làn: 0,80

# Bảng 6 — n cho cấu kiện dọc: (nhịp > 12 m, nhịp ≤ 12 m)
CYCLES = {
    "simple": (1.0, 2.0),
    "continuous-support": (1.5, 2.0),     # dầm liên tục, gần gối phía trong
    "continuous": (1.0, 2.0),             # dầm liên tục, nơi khác
    "cantilever": (5.0, 5.0),
    "truss": (1.0, 1.0),
    "transverse": (1.0, 2.0),             # cấu kiện ngang: khoảng cách > 6 m / ≤ 6 m
}


def cycles_per_truck(member, length_m):
    """n theo Bảng 6. length_m: nhịp (cấu kiện dọc) hoặc khoảng cách (cấu kiện ngang)."""
    limit = 6.0 if member == "transverse" else 12.0
    big, small = CYCLES[member]
    return big if length_m > limit else small


def adtt_single_lane(adtt, lanes):
    """ADTT_SL = p·ADTT (Điều 6.1.4.2 Phần 3)."""
    return LANE_FRACTION[min(lanes, 3)] * adtt


def check(category, delta_f, adtt_sl, n, combo=None):
    """γ·Δf ≤ (ΔF)n.

    delta_f: biên độ ứng suất hoạt tải mỏi (MPa) đã gồm IM 15 %, chưa nhân γ.
    combo: None -> tự chọn theo Bảng 4 (ADTT_SL > giá trị bảng -> Mỏi I, vô hạn; ngược lại Mỏi II,
    hữu hạn). "I" hoặc "II" để ép. Cấu kiện FCM luôn phải dùng Mỏi I + tuổi thọ hữu hạn
    (Điều 6.1.2.3) — hàm này không xử lý trường hợp đó.
    """
    c = CATEGORIES[category]
    if combo is None:
        combo = "I" if adtt_sl > c["adtt_inf"] else "II"
    N = 365 * 75 * n * adtt_sl                                      # pt 4
    finite = (c["A"] / N) ** (1 / 3) if N > 0 else float("inf")   # pt 3
    resist = c["th"] if combo == "I" else finite                    # pt 2 / pt 3
    demand = GAMMA[combo] * delta_f
    return dict(category=category, combo=combo, gamma=GAMMA[combo], A=c["A"], th=c["th"],
                adtt_inf=c["adtt_inf"], N=N, finite=finite, resist=resist, demand=demand,
                ok=demand <= resist, ratio=demand / resist)
