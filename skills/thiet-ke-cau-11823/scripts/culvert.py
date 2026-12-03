"""Kết cấu vùi (cống) — TCVN 11823-12:2017 (tải trọng, ống kim loại gợn sóng, ống nhựa) và
phân bố hoạt tải qua đất đắp TCVN 11823-3:2017 Điều 6.1.2.6.

Nguồn duy nhất: references/phan-12-tong-quat.md (Bảng 1, 2, 3, 4), phan-12-kim-loai.md (Điều 7,
8.3.2), phan-12-ong-nhua.md (Điều 12.3, Bảng 21, 22, 24), phan-12-btct.md (pt 23, Bảng 16,
pt 60–63, Hình 12), phan-3-van-dung-tai-trong.md (Bảng 8, pt 3–10), phan-2-3-tai-trong.md
(Bảng 4 Phần 3, IM pt 12, hệ số làn Bảng 7) và các mục phan-12-* trong references/LOI-IN.md.
Đã soi ảnh: Phần 3 tr.17 (Bảng 4), tr.23–24 (pt 3–10); Phần 12 tr.23–24 (pt 2–6), tr.59 (Hình 12).

Đơn vị nội bộ: N, mm, MPa; khối lượng riêng ρ kg/m³; g m/s² (công thức bản in dạng g·γs·…×10⁻⁹).

Mỗi hàm tính trả dict có:
  "buoc":     [{"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}]
  "canh_bao": danh sách chuỗi ⚠ (lỗi in, cách hiểu, ngoài phạm vi bảng)
  "ket_luan": "Đạt" / "Không đạt" / None

Phạm vi:
  - Tải: áp lực lăng thể đất; WE cống hộp BTCT (pt 60–63, Fe, Ft, Cd công thức Hình 12); WE ống
    BTCT (pt 23, Fe = VAF Bảng 16); hoạt tải HL-93 qua đất (Bảng 8, pt 3–10, IM pt 12 Phần 3,
    hệ số làn m); điều kiện bỏ qua hoạt tải (6.1.2.6.1); lớp phủ tối thiểu (Bảng 4 Phần 12).
  - Ống kim loại gợn sóng / bản mỏng (Điều 7): TL pt 2, sức kháng vách pt 3, oằn pt 4–5, mối nối
    7.2.5 (φ = 0,67), hệ số uốn FF pt 6 với Bảng 2/3. Bản mỏng nhịp lớn (8.3.2): S = 2·RT, không
    kiểm oằn và FF (8.3.1.2), φ = 0,67.
  - Ống nhựa (Điều 12.3): PF pt 65–68, Ms Bảng 22, TL pt 64, sức kháng nén pt 70, oằn pt 71–73,
    bề rộng hữu hiệu pt 74–76 (chỉ b = ρ·w), ứng biến kết hợp pt 78–82 với Df Bảng 24, FF pt 83.
  - Ống BTCT đúc sẵn, thiết kế trực tiếp (10.4.2): φ Bảng 1, FrP = FvP = 1,0 (10.4.2.3), As yêu cầu
    pt 27–28, As min pt 29–31, As max kéo hướng tâm pt 32 (Frt) và nén pt 33–35, Fcr pt 36–41
    (Bảng 17), lớp bảo vệ 10.4.2.4.5, Vr không cốt đai pt 42–50, cốt đai pt 51–55, điều kiện neo
    đai 10.4.2.7 (dạng nhắc + cự ly ≤ 150 mm). Nội lực vòng ống Mu, Nu, Vu (và Ms, Ns) NHẬP TAY.
  - Cống hộp BTCT (11.4): φ Bảng 1, Mr qua rc_flexure (Phần 5 Điều 7.3), As min 11.4.3 (đúc sẵn
    0,002·Ag; đúc tại chỗ Điều 7.3.3 Phần 5), cắt bản pt 219 Phần 5 (Điều 14.5.3, đất ≥ 600 mm),
    lớp bảo vệ hộp đúc sẵn Bảng 13 Phần 5 (11.4.4).
KHÔNG có: kết cấu bản mỏng hộp kim loại (Điều 9), tra Bảng A1–A13 (đặc trưng mặt cắt nhập tay),
Bảng 5 (lớp phủ nhịp lớn), phân tích vòng ống (10.4.2.2) và phân bố áp lực Heger (Hình 8, Hình 9) —
bản in không có bảng hệ số mô men nên không cài hệ số gần đúng; thiết kế gián tiếp D-load (10.4.3);
cắt cống hộp khi đất < 600 mm và tường bên (Điều 8 Phần 5 → lệnh shear); nứt cống hộp (11.3 →
Điều 7.3.4 Phần 5); áo hầm (Điều 13, Cdt Hình 14 là đồ thị), pt 77 (Aeff từ các chi tiết vách
— bản in thiếu Ag, xem LOI-IN), hoạt tải khi đất đắp < 600 mm cho cống hộp (Phần 4 Điều 6.2.10),
xếp nhiều làn xe cạnh nhau.
"""
import math

G = 9.81  # m/s²

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."

# ---------------------------------------------------------------------------
# Phần 3 — hoạt tải, hệ số tải trọng
# ---------------------------------------------------------------------------
# Bảng 7 Phần 3 (tr.20): hệ số làn m
LANE_FACTOR = {1: 1.20, 2: 1.00, 3: 0.85}
LANE_FACTOR_MORE = 0.65
# 6.1.2.5 Phần 3 (tr.22) và pt (4)–(9) (tr.23–24): vệt lốp, cự ly bánh
TIRE_W = 510.0   # w_t (mm)
TIRE_L = 250.0   # l_t (mm)
S_W = 1800.0     # s_w cự ly bánh xe (mm)
# Xe HL-93 (6.1.2.2, 6.1.2.3 Phần 3): tải một bánh (N) và cự ly trục s_a (mm)
VEHICLES = {
    "truck": {"wheel": 145000.0 / 2, "s_a": 4300.0, "ten": "xe tải thiết kế (trục 145 kN, cách 4300 mm)"},
    "tandem": {"wheel": 110000.0 / 2, "s_a": 1200.0, "ten": "xe hai trục thiết kế (2×110 kN, cách 1200 mm)"},
}
# Bảng 8 Phần 3 (tr.23): LLDF
LLDF_OTHER = 1.15
LLDF_CONC_PIPE = ((600.0, 1.15), (2400.0, 1.75))
# Bảng 4 Phần 3 (tr.17): γp lớn nhất của EV cho kết cấu vùi
GAMMA_EV = {
    "rigid": 1.30,        # kết cấu vùi cứng (ống BTCT)
    "frame": 1.35,        # khung cứng (cống hộp BTCT)
    "metal": 1.50,        # kết cấu vùi mềm — cống hộp và cống kim loại lượn sóng
    "plastic": 1.30,      # kết cấu vùi mềm — cống nhựa chất dẻo
    "flex_other": 1.95,   # kết cấu vùi mềm — các loại khác
}
GAMMA_LL = 1.75  # Cường độ I, Bảng 3 Phần 3
GAMMA_WA = 1.00  # Bảng 3 Phần 3, WA
RHO_WATER = 1000.0  # kg/m³ (10.2.2 Phần 12)

# ---------------------------------------------------------------------------
# Phần 12 — Bảng 1 (tr.15): hệ số sức kháng
# ---------------------------------------------------------------------------
PHI = {
    "metal_wall": 1.00,      # diện tích vách tối thiểu và oằn (ống, bản thép uốn)
    "metal_seam": 0.67,      # cường độ mối nối dọc tối thiểu
    "longspan_wall": 0.67,
    "longspan_seam": 0.67,
    "plastic_T": 1.00,       # lực đẩy ϕT
    "plastic_S": 0.90,       # độ cứng của đất ϕS
    "plastic_Bkl": 0.70,     # ổn định tổng thể ϕBkl
    "plastic_f": 1.00,       # uốn ϕf
}
K_SOIL = 0.22  # hệ số độ cứng đất k, Điều 7.2.4

# Bảng 2 (tr.16): giới hạn hệ số uốn (mm/N), ống kim loại gợn sóng và bản mỏng
FF_TABLE2 = {
    "steel-6.35": 0.25, "steel-12.7": 0.25, "steel-25.4": 0.19,
    "al-6.35/12.7-t1.52": 0.18, "al-6.35/12.7-t1.90": 0.35, "al-6.35/12.7-other": 0.53,
    "al-25.4": 0.34,
    "steel-plate-pipe": 0.11, "steel-plate-pipearch": 0.17, "steel-plate-arch": 0.17,
    "al-plate-pipe": 0.14, "al-plate-pipearch": 0.21, "al-plate-arch": 0.41,
}
# Bảng 3 (tr.17): giới hạn hệ số uốn = hệ số × I^(1/3), ống dải kim loại uốn xoắn
FF_TABLE3 = {
    "spiral-steel-emb-19x19x190": 0.039, "spiral-steel-emb-19x25x290": 0.031,
    "spiral-steel-trench-19x19x190": 0.045, "spiral-steel-trench-19x25x290": 0.037,
    "spiral-al-emb-19x19x190": 0.056, "spiral-al-emb-19x25x290": 0.039,
    "spiral-al-trench-19x19x190": 0.067, "spiral-al-trench-19x25x290": 0.048,
}
FF_PLASTIC = 0.54  # Điều 5.6.3

# Bảng 4 (tr.21): lớp phủ tối thiểu — xem min_cover()
# Bảng 16 (tr.44): VAF theo loại lắp đặt ống BTCT
VAF_RC = {1: 1.35, 2: 1.40, 3: 1.40, 4: 1.45}
RHO_MIN_RC = 1760.0  # pt (23): trọng lượng đơn vị đất không ít hơn 1760 kg/m³
# Điều 11.2.2.1: giới hạn Fe
FE_MAX_COMPACTED = 1.15
FE_MAX_LOOSE = 1.40
# Hình 12 (tr.59): Kμ' ghi trên đồ thị
KMU = {"granular_min": 0.1924, "sand_gravel": 0.165, "saturated_top": 0.150,
       "clay": 0.130, "saturated_clay": 0.110}

# ---------------------------------------------------------------------------
# Bảng 21 (tr.62): đặc trưng cơ học ống nhựa
# (εyt %, εyc %, Fu0, E0, Fu50, E50, Fu75, E75) — MPa
# ---------------------------------------------------------------------------
PLASTIC = {
    "pe-solid-F714": (5.0, 4.1, 20.7, 758, 9.93, 152, 9.65, 144.8),
    "pe-corr-M294": (5.0, 4.1, 20.7, 758, 6.21, 152, 6.2, 144.8),
    "pe-profile-F894-334433C": (5.0, 4.1, 20.7, 552, 7.72, 138, 7.6, 130.9),
    "pe-profile-F894-335434C": (5.0, 4.1, 20.7, 758, 9.93, 152, 9.65, 144.8),
    "pvc-solid-12454C": (5.0, 2.6, 48.3, 2760, 25.5, 965, 24.8, 945),
    "pvc-solid-12364C": (3.5, 2.6, 41.4, 3030, 17.9, 1090, 17.2, 1075),
    "pvc-profile-12454C": (5.0, 2.6, 48.3, 2760, 25.5, 965, 24.8, 945),
    "pvc-profile-12364C": (3.5, 2.6, 41.4, 3030, 17.9, 1090, 17.2, 1075),
}
# Bảng 22 (tr.64): Ms (MPa) theo PSP (MPa); None = ô trống trong bản in
MS_PSP = (0.007, 0.036, 0.072, 0.144, 0.287, 0.431)
MS_TABLE = {
    "Sn-100": (16.201, 23.786, 28.957, 37.919, 51.708, 64.118),
    "Sn-95": (13.789, 17.925, 20.683, 23.786, 29.301, 34.472),
    "Sn-90": (8.790, 10.342, 11.203, 12.410, 14.478, 17.236),
    "Sn-85": (3.240, 3.585, 3.930, 4.481, 5.688, 6.894),
    "Si-95": (9.756, 11.514, 12.203, 12.962, 14.409, None),
    "Si-90": (4.169, 5.102, 5.171, 5.447, 6.205, None),
    "Si-85": (2.482, 2.689, 2.756, 2.965, 3.516, None),
    "Cl-95": (3.654, 4.309, 4.757, 5.102, 5.619, 6.171),
    "Cl-90": (1.758, 2.206, 2.448, 2.723, 3.171, 3.620),
    "Cl-85": (0.896, 1.207, 1.379, 1.586, 1.965, 2.379),
}
PHI_S = 0.9   # pt (67), (71)
GAMMA_B = 1.5  # Điều 12.3.5.4.1
# Bảng 24 (tr.69): Df theo độ cứng EI/(0,149R³) (MPa)
DF_STIFF = (0.062, 0.124, 0.248, 0.496)
DF_TABLE = {
    "gravel-loose": (5.5, 4.5, 3.8, 3.3),
    "gravel-dense": (7.0, 5.5, 4.5, 3.8),
    "sand-loose": (6.0, 5.0, 4.0, 3.5),
    "sand-dense": (8.0, 6.5, 5.5, 4.5),
}

W_PRISM = ("Điều 7.2.2 tr.23 (đã soi ảnh) chỉ định nghĩa PL là \"áp lực tính toán ở đỉnh\", không cho "
           "công thức; ở đây lấy PL = ηEV·γEV·(g·γs·H) + ηLL·γLL·PL(hoạt tải) với tải đất lăng thể "
           "(không xét hệ số vòm).")
W_GEV_METAL = ("γEV = 1,50: Bảng 4 Phần 3 tr.17 (đã soi ảnh) ghi \"Cống hộp và cống kim loại lượn sóng\" "
               "cho cả ống kim loại gợn sóng thường; theo bản in.")
W_LLDF_H = ("pt (5), (6), (8), (9) Phần 3 tr.23 (đã soi ảnh) in \"LLDF(H)\": hiểu là tích LLDF×H, "
            "khớp với pt (4), (7) chia cho LLDF.")
W_LANES = ("Chỉ xếp một xe trên một làn, m = 1,20 (Bảng 7 Phần 3); không xét bánh xe của làn kế bên "
           "và không cộng tải trọng làn (pt 10 chỉ có tải bánh xe P).")
W_ETA = ("η mặc định 1,0. Điều 5.4 Phần 12: dưới tải đất kết cấu vùi xem là KHÔNG dư → nhập ηEV theo "
         "Điều 4 Phần 1 nếu cần.")


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


def _interp(x, xs, ys, name, warn):
    """Nội suy tuyến tính, ngoài khoảng thì chặn biên và ghi ⚠."""
    if x <= xs[0]:
        if x < xs[0]:
            warn.append(f"{name}: {x:.4g} < {xs[0]:g} (ngoài bảng) → lấy giá trị biên.")
        return ys[0]
    if x >= xs[-1]:
        if x > xs[-1]:
            warn.append(f"{name}: {x:.4g} > {xs[-1]:g} (ngoài bảng) → lấy giá trị biên.")
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
    raise AssertionError


def _merge(dst_steps, dst_warn, res):
    dst_steps += res["buoc"]
    for w in res["canh_bao"]:
        if w not in dst_warn:
            dst_warn.append(w)


# ---------------------------------------------------------------------------
# Hệ số hoạt tải
# ---------------------------------------------------------------------------
def lane_factor(n_lanes):
    """Hệ số làn m, Bảng 7 Phần 3 (tr.20)."""
    if n_lanes < 1:
        raise ValueError("số làn ≥ 1")
    return LANE_FACTOR.get(int(n_lanes), LANE_FACTOR_MORE)


def impact_IM(DE):
    """IM (%) cho kết cấu vùi, pt (12) Điều 6.2.2 Phần 3: IM = 33·(1 − 4,1×10⁻⁴·DE) ≥ 0. DE (mm)."""
    return max(0.0, 33.0 * (1.0 - 4.1e-4 * DE))


def lldf(structure="other", Di=None):
    """LLDF Bảng 8 Phần 3 (tr.23). structure = "conc_pipe" (ống cống bê tông, đất đắp ≥ 600 mm,
    nội suy theo đường kính Di) hoặc "other" (mọi cống khác và kết cấu vùi): 1,15."""
    if structure == "conc_pipe":
        if Di is None:
            raise ValueError("ống cống bê tông cần đường kính Di cho LLDF")
        (d0, v0), (d1, v1) = LLDF_CONC_PIPE
        return _interp(Di, (d0, d1), (v0, v1), "Di", [])
    return LLDF_OTHER


# ---------------------------------------------------------------------------
# Hoạt tải qua đất đắp — Điều 6.1.2.6 Phần 3
# ---------------------------------------------------------------------------
def _patch(H, Di, L, vehicle, direction):
    """Diện phân bố của một xe theo pt (4)–(9). Trả dict kích thước và số bánh tương tác."""
    v = VEHICLES[vehicle]
    s_a = v["s_a"]
    if direction == "parallel":     # 6.1.2.6.2: pt 4–6 dùng w_t, s_w; pt 7–9 dùng l_t, s_a
        t1, s1, t2, s2 = TIRE_W, S_W, TIRE_L, s_a
        ten1, ten2 = "w_t, s_w", "l_t, s_a"
    elif direction == "perpendicular":  # 6.1.2.6.3: đổi vai
        t1, s1, t2, s2 = TIRE_L, s_a, TIRE_W, S_W
        ten1, ten2 = "l_t, s_a", "w_t, s_w"
    else:
        raise ValueError("direction phải là 'parallel' hoặc 'perpendicular'")
    H1 = (s1 - t1 - 0.06 * Di) / L
    inter1 = H >= H1
    ww = t1 + (s1 if inter1 else 0.0) + L * H + 0.06 * Di
    H2 = (s2 - t2) / L
    inter2 = H >= H2
    lw = t2 + (s2 if inter2 else 0.0) + L * H
    wheels_axle = 2 if (inter1 if direction == "parallel" else inter2) else 1
    axles = 2 if (inter2 if direction == "parallel" else inter1) else 1
    P = v["wheel"] * wheels_axle * axles
    return {"H_int_t": H1, "H_int_p": H2, "w_w": ww, "l_w": lw, "A_LL": ww * lw, "P": P,
            "wheels_axle": wheels_axle, "axles": axles, "ten1": ten1, "ten2": ten2,
            "t1": t1, "s1": s1, "t2": t2, "s2": s2}


def live_load_pressure(H, Di, span=None, structure="other", direction="parallel",
                       vehicle="both", n_lanes=1, m=None, rc_round=False):
    """Áp lực hoạt tải thẳng đứng P_L (MPa) ở độ sâu H — Điều 6.1.2.6 Phần 3, pt (3)–(10).

    H chiều dày đất đắp (mm); Di đường kính trong / nhịp tịnh (mm); span nhịp cống đơn (mm)
    để xét điều kiện bỏ qua hoạt tải; vehicle: "truck", "tandem" hoặc "both" (lấy lớn hơn).
    rc_round: cống tròn BTCT (giới hạn chiều dày đất đắp khác, 6.1.2.6.1).
    Trả thêm "l_w" (cạnh song song nhịp cống) và "w_w" (cạnh vuông góc nhịp, có số hạng 0,06·Di).
    """
    steps, warn = [], [W_LLDF_H, W_LANES]
    span = Di if span is None else span
    nh = "6.1.2.6.1 Phần 3, tr.22"
    if H > 2400 and H > span:
        _step(steps, nh, f"H = {H:g} > 2400 mm và > nhịp {span:g} mm → bỏ qua hoạt tải (cống đơn)", 0.0)
        warn.append("Cống nhiều nhịp: chỉ bỏ qua hoạt tải khi H > khoảng cách mặt trong hai tường biên "
                    "(6.1.2.6.1) — script chỉ xét cống đơn.")
        return {"PL": 0.0, "IM": impact_IM(H), "m": None, "LLDF": None, "l_w": None, "w_w": None,
                "vehicle": None, "P": 0.0, "A_LL": None, "ignored": True,
                "buoc": steps, "canh_bao": warn, "ket_luan": None}
    if rc_round:
        if H < 300:
            warn.append(f"Cống tròn BTCT, H = {H:g} < 300 mm: 6.1.2.6.1 yêu cầu phương pháp chính xác hơn.")
        elif H < 600:
            warn.append("Cống tròn BTCT, 300 ≤ H < 600 mm: 6.1.2.6.1 — thiết kế theo đất đắp 300 mm; "
                        "phân bố bản nắp theo Điều 6.2.10 Phần 4 (không tính ở đây).")
    elif structure == "conc_pipe" or structure == "box":
        if H < 600:
            warn.append(f"H = {H:g} < 600 mm: hoạt tải phân bố theo Điều 6.2.10 Phần 4 (6.1.2.6.1) — "
                        "pt 3–10 không áp dụng; kết quả chỉ tham khảo.")
    else:
        if H <= 300:
            warn.append(f"H = {H:g} ≤ 300 mm: pt 3–10 chỉ áp dụng cho cống tròn không BTCT có đất đắp > 300 mm.")
    L = lldf("conc_pipe" if structure == "conc_pipe" else "other", Di)
    _step(steps, "Bảng 8 Phần 3, tr.23",
          "LLDF " + ("ống cống bê tông, nội suy 1,15 (D ≤ 600) – 1,75 (D ≥ 2400)" if structure == "conc_pipe"
                     else "cống khác và kết cấu vùi = 1,15"), L)
    IM = _step(steps, "pt 12 Điều 6.2.2 Phần 3, tr.28",
               f"IM = 33·(1 − 4,1×10⁻⁴·{H:g}) ≥ 0 (%)", impact_IM(H))
    mm = lane_factor(n_lanes) if m is None else m
    _step(steps, "Bảng 7 Phần 3, tr.20", f"hệ số làn m ({n_lanes} làn)" if m is None else "hệ số làn m (nhập)", mm)
    vehs = ("truck", "tandem") if vehicle == "both" else (vehicle,)
    best = None
    for vk in vehs:
        p = _patch(H, Di, L, vk, direction)
        PL = p["P"] * (1 + IM / 100.0) * mm / p["A_LL"]
        p["PL"] = PL
        pre = VEHICLES[vk]["ten"]
        _step(steps, "pt 4, tr.23", f"[{vk}] H_int-t = ({p['s1']:g} − {p['t1']:g} − 0,06·{Di:g})/{L:.3g} "
              f"({p['ten1']}) (mm)", p["H_int_t"])
        _step(steps, "pt 5/6, tr.23", f"[{vk}] w_w = {p['t1']:g}" + (f" + {p['s1']:g}" if H >= p["H_int_t"] else "")
              + f" + {L:.3g}×{H:g} + 0,06×{Di:g} (mm)", p["w_w"])
        _step(steps, "pt 7, tr.23", f"[{vk}] H_int-p = ({p['s2']:g} − {p['t2']:g})/{L:.3g} ({p['ten2']}) (mm)",
              p["H_int_p"])
        _step(steps, "pt 8/9, tr.23", f"[{vk}] l_w = {p['t2']:g}" + (f" + {p['s2']:g}" if H >= p["H_int_p"] else "")
              + f" + {L:.3g}×{H:g} (mm)", p["l_w"])
        _step(steps, "pt 3, tr.23", f"[{vk}] A_LL = l_w·w_w (mm²)", p["A_LL"])
        _step(steps, "pt 10, tr.24", f"[{vk}] {pre}: P = {p['axles']} trục × {p['wheels_axle']} bánh × "
              f"{VEHICLES[vk]['wheel']:g} N; P_L = P·(1+IM/100)·m/A_LL (MPa)", PL)
        if vk == "truck" and p["axles"] == 2:
            warn.append("Xe tải: H ≥ H_int-p → tính 2 trục 145 kN; trục trước 35 kN bỏ qua.")
        if best is None or PL > best[1]["PL"]:
            best = (vk, p)
    vk, p = best
    _step(steps, "6.1.3.1 Phần 3", f"chọn {vk}: P_L lớn nhất (MPa)", p["PL"])
    return {"PL": p["PL"], "IM": IM, "m": mm, "LLDF": L, "l_w": p["l_w"], "w_w": p["w_w"],
            "vehicle": vk, "P": p["P"], "A_LL": p["A_LL"], "ignored": False,
            "buoc": steps, "canh_bao": warn, "ket_luan": None}


# ---------------------------------------------------------------------------
# Tải đất
# ---------------------------------------------------------------------------
def earth_prism(H, rho, g=G):
    """Áp lực đất lăng thể ở đỉnh Psp = g·γs·H×10⁻⁹ (MPa); H mm, γs (ρ) kg/m³."""
    return g * rho * H * 1e-9


def trench_Cd(H, Bd, Kmu):
    """Cd = [1 − e^(−2Kμ'·H/Bd)]/(2Kμ') — công thức ghi trên Hình 12 (tr.59, đã soi ảnh)."""
    return (1.0 - math.exp(-2.0 * Kmu * H / Bd)) / (2.0 * Kmu)


def box_earth_load(H, Bc, rho, install="embankment", compacted=True, Bd=None, Kmu=None, g=G):
    """WE (N/mm) lên cống hộp BTCT, Điều 11.2.2.1 pt (60)–(63), tr.57–59.

    install: "embankment" (pt 60–61) hoặc "trench" (pt 62–63, cần Bd và Kμ' Hình 12).
    compacted: đất hai bên được đầm chặt → Fe ≤ 1,15; không đầm → Fe ≤ 1,40.
    """
    steps, warn = [], []
    nh = "11.2.2.1, tr.58"
    Fe_raw = _step(steps, "pt 61, tr.58", f"Fe = 1 + 0,20·H/Bc = 1 + 0,20×{H:g}/{Bc:g}", 1 + 0.20 * H / Bc)
    lim = FE_MAX_COMPACTED if compacted else FE_MAX_LOOSE
    Fe = _step(steps, nh, f"Fe ≤ {lim:.2f} ({'có' if compacted else 'không'} đầm chặt hai bên) → Fe",
               min(Fe_raw, lim))
    F, name = Fe, "Fe"
    if install == "trench":
        if Bd is None or Kmu is None:
            raise ValueError("đào hào cần Bd (mm) và Kμ' (Hình 12)")
        if Bd < Bc:
            raise ValueError("Bd phải ≥ Bc")
        Cd = _step(steps, "Hình 12, tr.59", f"Cd = [1 − e^(−2·{Kmu:g}·{H:g}/{Bd:g})]/(2·{Kmu:g})",
                   trench_Cd(H, Bd, Kmu))
        Ft_raw = _step(steps, "pt 63, tr.58", f"Ft = Cd·Bd²/(H·Bc) = {Cd:.4f}×{Bd:g}²/({H:g}×{Bc:g})",
                       Cd * Bd ** 2 / (H * Bc))
        F = _step(steps, "pt 63, tr.58", "Ft ≤ Fe → Ft", min(Ft_raw, Fe))
        name = "Ft"
        if Bd - Bc > 300:
            _step(steps, nh, f"Bd − Bc = {Bd - Bc:g} > 300 mm → Ft không quá trị số cho đắp nền (đã chặn bởi Fe)")
    elif install != "embankment":
        raise ValueError("install phải là 'embankment' hoặc 'trench'")
    WE = _step(steps, "pt 60/62, tr.58", f"WE = g·{name}·γs·Bc·H×10⁻⁹ = {g:g}×{F:.4f}×{rho:g}×{Bc:g}×{H:g}×10⁻⁹ "
               "(N/mm)", g * F * rho * Bc * H * 1e-9)
    p = _step(steps, nh, "áp lực đứng trung bình trên nắp = WE/Bc (MPa)", WE / Bc)
    return {"F": F, "Fe": Fe, "WE": WE, "p": p, "buoc": steps, "canh_bao": warn, "ket_luan": None}


def rc_pipe_earth_load(H, Bc, rho, install_type=1, g=G):
    """WE (N/mm) lên ống BTCT đúc sẵn, pt (23) tr.43, Fe = VAF Bảng 16 theo loại lắp đặt 1–4."""
    if install_type not in VAF_RC:
        raise ValueError("loại lắp đặt chuẩn 1–4 (Bảng 16)")
    steps, warn = [], []
    if rho < RHO_MIN_RC:
        warn.append(f"γs = {rho:g} kg/m³ < 1760 kg/m³ (pt 23, tr.43) → lấy 1760.")
        rho = RHO_MIN_RC
    Fe = _step(steps, "Bảng 16, tr.44", f"Fe = VAF (lắp đặt loại {install_type})", VAF_RC[install_type])
    WE = _step(steps, "pt 23, tr.43", f"WE = g·Fe·γs·Bc·H×10⁻⁹ = {g:g}×{Fe:g}×{rho:g}×{Bc:g}×{H:g}×10⁻⁹ (N/mm)",
               g * Fe * rho * Bc * H * 1e-9)
    warn.append("Phân bố áp lực quanh ống theo Hình 8 (Heger, A1–A6) không tính ở đây.")
    return {"Fe": Fe, "WE": WE, "p": WE / Bc, "buoc": steps, "canh_bao": warn, "ket_luan": None}


# ---------------------------------------------------------------------------
# Bảng 4 (tr.21) — lớp phủ tối thiểu
# ---------------------------------------------------------------------------
MIN_COVER_KINDS = ("metal", "spiral-steel", "spiral-al", "plate", "longspan", "box-plate",
                   "rc-pipe-flexible", "rc-pipe-rigid", "plastic")


def min_cover(kind, S, rise=None):
    """Lớp phủ tối thiểu (mm) theo Bảng 4 (tr.21). S: đường kính/khẩu độ (Bc với ống BTCT,
    ID với ống nhựa); rise: B'c chiều cao ngoài của ống BTCT. Trả (giá trị hoặc None, mô tả, ⚠)."""
    warn = []
    if kind in ("metal", "plate"):
        return max(S / 8, 300.0), "S/8 ≥ 300 mm", warn
    if kind == "spiral-steel":
        return max(S / 4, 300.0), "S/4 ≥ 300 mm", warn
    if kind == "spiral-al":
        if S <= 1200:
            return max(S / 2, 300.0), "S ≤ 1200: S/2 ≥ 300 mm", warn
        return max(S / 2.75, 600.0), "S > 1200: S/2,75 ≥ 600 mm", warn
    if kind == "longspan":
        warn.append("Kết cấu bản mỏng nhịp lớn: lớp phủ tối thiểu theo Bảng 5 (theo bán kính đỉnh và chiều dày) "
                    "— chưa cài, tra tay.")
        return None, "theo Bảng 5", warn
    if kind == "box-plate":
        return 430.0, "430 mm (Điều 9.1)", warn
    if kind == "rc-pipe-flexible":
        cand = [S / 8] + ([rise / 8] if rise else [])
        warn.append("Bảng 4: \"Bc/8 hoặc B'c/8, trị số nào ≥ 300 mm\" — hiểu là lấy lớn hơn của Bc/8, B'c/8 "
                    "và không nhỏ hơn 300 mm.")
        return max(max(cand), 300.0), "max(Bc/8, B'c/8) ≥ 300 mm", warn
    if kind == "rc-pipe-rigid":
        return 230.0, "230 mm (dưới mặt đường cứng)", warn
    if kind == "plastic":
        return max(S / 8, 300.0), "ID/8 ≥ 300 mm", warn
    raise ValueError(f"kind phải thuộc {MIN_COVER_KINDS}")


def _cover_step(steps, warn, kind, S, H, rise=None):
    v, txt, w = min_cover(kind, S, rise)
    warn += w
    if v is None:
        _step(steps, "Bảng 4, tr.21", f"lớp phủ tối thiểu {txt}")
        return None
    ok = H >= v - 1e-9
    _step(steps, "Bảng 4, tr.21", f"lớp phủ tối thiểu {txt} → Hmin; H = {H:g} mm: {_ok(ok)}", v)
    return ok


# ---------------------------------------------------------------------------
# Ống kim loại gợn sóng / kết cấu bản mỏng — Điều 7, 8.3
# ---------------------------------------------------------------------------
def buckling_fcr(S, r, Fu, Em, k=K_SOIL):
    """fcr theo pt (4)/(5), Điều 7.2.4 (tr.24). Trả (fcr, S_gioi_han, số pt)."""
    S0 = (r / k) * math.sqrt(24.0 * Em / Fu)
    if S < S0:
        return Fu - (Fu * k * S / r) ** 2 / (48.0 * Em), S0, 4
    return 12.0 * Em / (k * S / r) ** 2, S0, 5


def flexibility_limit(key, I=None):
    """Giới hạn FF (mm/N): Bảng 2 (key trong FF_TABLE2) hoặc Bảng 3 (key FF_TABLE3, cần I mm⁴/mm)."""
    if key in FF_TABLE2:
        return FF_TABLE2[key], "Bảng 2, tr.16"
    if key in FF_TABLE3:
        if I is None:
            raise ValueError("Bảng 3 cần I (mm⁴/mm)")
        return FF_TABLE3[key] * I ** (1.0 / 3.0), "Bảng 3, tr.17"
    raise ValueError(f"mã gợn sóng FF không có: {key}; chọn trong {sorted(FF_TABLE2) + sorted(FF_TABLE3)}")


def metal_pipe(S, H, rho, A, Fy, Fu, Em, r=None, I=None, live=True, kind="metal",
               RT=None, k=K_SOIL, seam_Rn=None, ff_key=None, ff_limit=None,
               eta_EV=1.0, eta_LL=1.0, gamma_EV=None, gamma_LL=GAMMA_LL,
               direction="parallel", vehicle="both", m=None, g=G):
    """Kiểm ống kim loại gợn sóng / bản mỏng theo Điều 7.2 (tr.23–25), TTGH cường độ I.

    S khẩu độ (mm); H đất đắp trên đỉnh (mm); rho (kg/m³); A (mm²/mm); r (mm); I (mm⁴/mm);
    Fy, Fu, Em (MPa). kind: "metal" | "spiral-steel" | "spiral-al" | "plate" | "longspan".
    longspan: TL theo 8.3.2 với S = 2·RT; không kiểm oằn, FF (8.3.1.2); φ = 0,67 (Bảng 1).
    seam_Rn: sức kháng danh định mối nối dọc (N/mm, Bảng A7/A8 tra tay).
    """
    steps, warn = [], [W_NOTE, W_PRISM, W_ETA]
    oks = []
    longspan = kind == "longspan"
    if gamma_EV is None:
        gamma_EV = GAMMA_EV["metal"]
        warn.append(W_GEV_METAL)
    c = _cover_step(steps, warn, kind, S, H)
    if c is not None:
        oks.append(c)
    if not longspan and S / 2 > 4000:
        warn.append(f"Bán kính S/2 = {S / 2:g} > 4000 mm → áp dụng Điều 8 (bản mỏng nhịp lớn), Điều 7.1.")
    Psp = _step(steps, "7.2.2, tr.23 (Psp lăng thể)", f"Psp = g·γs·H×10⁻⁹ = {g:g}×{rho:g}×{H:g}×10⁻⁹ (MPa)",
                earth_prism(H, rho, g))
    PLL = 0.0
    if live:
        ll = live_load_pressure(H, S, span=S, structure="other", direction=direction, vehicle=vehicle, m=m)
        _merge(steps, warn, ll)
        PLL = ll["PL"]
    PL = _step(steps, "Bảng 3, 4 Phần 3; 6.1 Phần 12",
               f"PL = ηEV·γEV·Psp + ηLL·γLL·P_L = {eta_EV:g}×{gamma_EV:g}×{Psp:.5f} + "
               f"{eta_LL:g}×{gamma_LL:g}×{PLL:.5f} (MPa)", eta_EV * gamma_EV * Psp + eta_LL * gamma_LL * PLL)
    if longspan:
        if RT is None:
            raise ValueError("kết cấu nhịp lớn cần RT (bán kính đỉnh, mm)")
        Sd = _step(steps, "8.3.2, tr.28", f"S trong pt 2 thay bằng 2·RT = 2×{RT:g} (mm)", 2 * RT)
    else:
        Sd = S
    TL = _step(steps, "pt 2, tr.23", f"TL = PL·S/2 = {PL:.5f}×{Sd:g}/2 (N/mm)", PL * Sd / 2)
    phi_w = PHI["longspan_wall" if longspan else "metal_wall"]
    Rn = _step(steps, "pt 3, tr.23", f"Rn = φ·Fy·A = {phi_w:g}×{Fy:g}×{A:g} (N/mm)", phi_w * Fy * A)
    ok = TL <= Rn + 1e-9
    oks.append(ok)
    _step(steps, "7.2.3, tr.23", f"TL = {TL:.2f} ≤ Rn = {Rn:.2f}: {_ok(ok)}", TL / Rn)
    A_req = _step(steps, "pt 3, tr.23", "A cần = TL/(φ·Fy) (mm²/mm)", TL / (phi_w * Fy))
    fcr = None
    if longspan:
        _step(steps, "8.3.1.2, tr.27", "kết cấu nhịp lớn: không áp dụng 7.2.4 (oằn) và 7.2.6 (FF)")
    else:
        if r is None:
            warn.append("Thiếu r (bán kính quán tính gợn sóng) → không kiểm oằn 7.2.4.")
        else:
            if k != K_SOIL:
                warn.append(f"k = {k:g} ≠ 0,22 (Điều 7.2.4 quy định k = 0,22; 0,22–0,44 chỉ cho áo hầm, 13.3.3).")
            fcr, S0, eq = buckling_fcr(S, r, Fu, Em, k)
            _step(steps, "7.2.4, tr.24", f"(r/k)·√(24Em/Fu) = ({r:g}/{k:g})·√(24×{Em:g}/{Fu:g}) (mm)", S0)
            form = ("fcr = Fu − (Fu·k·S/r)²/(48Em)" if eq == 4 else "fcr = 12Em/(k·S/r)²")
            _step(steps, f"pt {eq}, tr.24", f"S = {S:g} {'<' if eq == 4 else '≥'} {S0:.0f} → {form} (MPa)", fcr)
            if fcr < Fy:
                Rb = _step(steps, "7.2.4, tr.24", f"fcr < Fy → Rn = φ·fcr·A = {phi_w:g}×{fcr:.2f}×{A:g} (N/mm)",
                           phi_w * fcr * A)
                okb = TL <= Rb + 1e-9
                oks.append(okb)
                _step(steps, "7.2.4, tr.24", f"TL = {TL:.2f} ≤ {Rb:.2f}: {_ok(okb)}", TL / Rb)
                _step(steps, "7.2.4, tr.24", "A cần = TL/(φ·fcr) (mm²/mm)", TL / (phi_w * fcr))
            else:
                _step(steps, "7.2.4, tr.24", f"fcr = {fcr:.1f} ≥ Fy = {Fy:g} → oằn không khống chế")
        if I is not None:
            FF = _step(steps, "pt 6, tr.24", f"FF = S²/(Em·I) = {S:g}²/({Em:g}×{I:g}) (mm/N)", S ** 2 / (Em * I))
            lim, src = (ff_limit, "nhập tay") if ff_limit is not None else \
                (flexibility_limit(ff_key, I) if ff_key else (None, None))
            if lim is None:
                warn.append("Chưa chọn mã gợn sóng (Bảng 2/3) → không so FF.")
            else:
                okf = FF <= lim + 1e-12
                oks.append(okf)
                _step(steps, src, f"FF = {FF:.4f} ≤ {lim:.4f} mm/N: {_ok(okf)}", lim)
                if ff_key in FF_TABLE3:
                    warn.append("Bảng 3 tr.17 ghi \"hệ số × I^1/3\" không ghi đơn vị I; dùng I (mm⁴/mm).")
        else:
            warn.append("Thiếu I → không kiểm hệ số uốn FF (7.2.6).")
    if seam_Rn is not None:
        phis = PHI["longspan_seam" if longspan else "metal_seam"]
        Rs = _step(steps, "7.2.5, tr.24; Bảng 1", f"φ·Rn mối nối = {phis:g}×{seam_Rn:g} (N/mm)", phis * seam_Rn)
        oks_ = TL <= Rs + 1e-9
        oks.append(oks_)
        _step(steps, "7.2.5, tr.24", f"TL = {TL:.2f} ≤ {Rs:.2f}: {_ok(oks_)}", TL / Rs)
    else:
        warn.append("Không nhập sức kháng mối nối dọc (Bảng A7/A8) → chưa kiểm 7.2.5 (ống hàn liền/xoắn khóa bỏ qua).")
    return {"Psp": Psp, "PL_live": PLL, "PL": PL, "TL": TL, "Rn": Rn, "A_req": A_req, "fcr": fcr,
            "buoc": steps, "canh_bao": warn, "ket_luan": _ok(all(oks))}


# ---------------------------------------------------------------------------
# Ống nhựa — Điều 12.3
# ---------------------------------------------------------------------------
def plastic_props(key, life="75"):
    """(εyt, εyc [mm/mm], Fu, E [MPa] theo life ∈ {"0","50","75"}, E0) theo Bảng 21 (tr.62)."""
    if key not in PLASTIC:
        raise ValueError(f"loại ống nhựa: chọn trong {sorted(PLASTIC)}")
    eyt, eyc, Fu0, E0, Fu50, E50, Fu75, E75 = PLASTIC[key]
    Fu, E = {"0": (Fu0, E0), "50": (Fu50, E50), "75": (Fu75, E75)}[str(life)]
    return eyt / 100.0, eyc / 100.0, Fu, E, E0


def soil_modulus(soil, Psp):
    """Ms (MPa) Bảng 22 (tr.64), nội suy tuyến tính theo PSP. Trả (Ms, ⚠)."""
    if soil not in MS_TABLE:
        raise ValueError(f"loại đất Bảng 22: chọn trong {sorted(MS_TABLE)}")
    warn = []
    ys = MS_TABLE[soil]
    xs = MS_PSP
    if ys[-1] is None:
        xs, ys = xs[:-1], ys[:-1]
        if Psp > xs[-1]:
            warn.append("Bảng 22: ô PSP = 0,431 của khối Si để trống trong bản in → chặn ở PSP = 0,287.")
    return _interp(Psp, xs, ys, "PSP (Bảng 22)", warn), warn


def shape_factor_Df(stiffness, backfill):
    """Df Bảng 24 (tr.69), nội suy theo độ cứng EI/(0,149R³) (MPa). backfill ∈ DF_TABLE."""
    if backfill not in DF_TABLE:
        raise ValueError(f"backfill Bảng 24: chọn trong {sorted(DF_TABLE)}")
    warn = []
    return _interp(stiffness, DF_STIFF, DF_TABLE[backfill], "EI/(0,149R³) (Bảng 24)", warn), warn


def effective_width(w, t, eyc, k=4.0):
    """b = ρ·w theo pt (74)–(76), tr.67. eyc (mm/mm); k = 4,0 chi tiết được đỡ, 0,43 không được đỡ."""
    lam = (w / t) * math.sqrt(eyc / k)
    rho = 1.0 if lam <= 0.673 else min(1.0, (1 - 0.22 / lam) / lam)
    return {"lambda": lam, "rho": rho, "b": rho * w}


def plastic_pipe(D, H, rho, A, I, pipe, soil, Aeff=None, Do=None, ID=None, c=None,
                 backfill=None, life="75", Hs_water=0.0, hw=0.0, live=True,
                 eta_EV=1.0, eta_LL=1.0, gamma_EV=None, gamma_LL=GAMMA_LL,
                 direction="parallel", vehicle="both", m=None, g=G):
    """Kiểm ống nhựa nhiệt dẻo theo Điều 12.3 (tr.61–70), TTGH cường độ I.

    D đường kính tim vách (mm), R = D/2; Do đường kính ngoài, ID đường kính trong (mặc định = D);
    A, Aeff (mm²/mm); I (mm⁴/mm); c khoảng cách trục trung hòa tới thớ ngoài (mm, cho pt 81);
    pipe: khóa Bảng 21; soil: khóa Bảng 22 (vd "Sn-95"); backfill: khóa Bảng 24;
    life: "0" | "50" | "75" — Fu, E dài hạn dùng cho lực nén, oằn, ứng biến.
    Hs_water: mực nước trên đường chân vòm (mm, pt 68); hw: mặt nước trên ống (mm, pt 73).
    """
    steps, warn = [], [W_NOTE, W_ETA]
    oks = []
    Do = D if Do is None else Do
    ID = D if ID is None else ID
    if Aeff is None:
        Aeff = A
        warn.append("Không nhập Aeff → lấy Aeff = A (chưa xét oằn cục bộ 12.3.5.3).")
    if gamma_EV is None:
        gamma_EV = GAMMA_EV["plastic"]
    R = D / 2.0
    eyt, eyc, Fu, E, E0 = plastic_props(pipe, life)
    _step(steps, "Bảng 21, tr.62", f"{pipe}, {life} năm: Fu = {Fu:g} MPa, E = {E:g} MPa, E ban đầu = {E0:g}, "
          f"εyt = {eyt:.3f}, εyc = {eyc:.3f}", Fu)
    if str(life) == "0":
        warn.append("Ổn định oằn tổng thể phải dùng mô đun theo tuổi thọ thiết kế (12.3.3) — đang dùng E ban đầu.")
    co = _cover_step(steps, warn, "plastic", ID, H)
    if co is not None:
        oks.append(co)
    Psp = _step(steps, "12.3.4, tr.63 (Psp lăng thể)", f"Psp = g·γs·H×10⁻⁹ = {g:g}×{rho:g}×{H:g}×10⁻⁹ (MPa)", earth_prism(H, rho, g))
    Ms, w = soil_modulus(soil, Psp)
    warn += w
    _step(steps, "Bảng 22, tr.64", f"Ms ({soil}, PSP = {Psp:.4f}) (MPa)", Ms)
    SH = _step(steps, "pt 67, tr.63", f"SH = φs·Ms·R/(E·A) = 0,9×{Ms:.3f}×{R:g}/({E:g}×{A:g})",
               PHI_S * Ms * R / (E * A))
    VAF = _step(steps, "pt 66, tr.63", "VAF = 0,76 − 0,71·(SH − 1,17)/(SH + 2,92)",
                0.76 - 0.71 * (SH - 1.17) / (SH + 2.92))
    PW = _step(steps, "pt 68, tr.63", f"PW = g·γW·Hs×10⁻⁹, Hs = {Hs_water:g} mm (MPa)",
               g * RHO_WATER * Hs_water * 1e-9)
    if Hs_water:
        warn.append("pt (68) tr.63 in γEV trong PW; hiểu là γW = 1000 kg/m³ (khối lượng riêng nước), "
                    "pt (65) in γWA lấy = 1,00 (hệ số tải trọng WA).")
    PLL, CL = 0.0, 0.0
    if live:
        ll = live_load_pressure(H, ID, span=Do, structure="other", direction=direction, vehicle=vehicle, m=m)
        _merge(steps, warn, ll)
        PLL = ll["PL"]
        if not ll["ignored"]:
            CL = _step(steps, "pt 65, tr.63", f"CL = LW/Do ≤ 1, LW = l_w = {ll['l_w']:.0f} mm",
                       min(1.0, ll["l_w"] / Do))
            warn.append("CL: lấy LW = l_w (cạnh vệt song song nhịp ống, pt 7–9 Phần 3) và chặn CL ≤ 1 "
                        "(bản in ghi \"LW/Do < 1\").")
    PF = _step(steps, "pt 65, tr.63",
               f"PF = ηEV(γEV·VAF·Psp + 1,3·γWA·PW) + ηLL·γLL·CL·PL = {eta_EV:g}({gamma_EV:g}×{VAF:.4f}×"
               f"{Psp:.5f} + 1,3×{GAMMA_WA:g}×{PW:.5f}) + {eta_LL:g}×{gamma_LL:g}×{CL:.3f}×{PLL:.5f} (MPa)",
               eta_EV * (gamma_EV * VAF * Psp + 1.3 * GAMMA_WA * PW) + eta_LL * gamma_LL * CL * PLL)
    TL = _step(steps, "pt 64, tr.62", f"TL = PF·Do/2 = {PF:.5f}×{Do:g}/2 (N/mm)", PF * Do / 2)
    phiT = PHI["plastic_T"]
    Rr = _step(steps, "pt 70, tr.65", f"Rr = φT·Aeff·Fu = {phiT:g}×{Aeff:g}×{Fu:g} (N/mm)", phiT * Aeff * Fu)
    ok = TL <= Rr + 1e-9
    oks.append(ok)
    _step(steps, "12.3.5.1, tr.65", f"TL = {TL:.2f} ≤ Rr = {Rr:.2f}: {_ok(ok)}", TL / Rr)
    # Oằn tổng thể
    Bp = _step(steps, "pt 72, tr.66", f"B′ = 1/(1 + 4·e^(−0,00021·{H:g}))", 1 / (1 + 4 * math.exp(-0.00021 * H)))
    Rw = _step(steps, "pt 73, tr.66", f"Rw = 1 − 0,33·hw/h = 1 − 0,33×{hw:g}/{H:g}", 1 - 0.33 * hw / H)
    stiff = E * I / (0.149 * R ** 3)
    fcr = _step(steps, "pt 71, tr.66", f"fcr = 9,24·(R/Aeff)·√[B′·Rw·φs·Ms·EI/(0,149R³)], EI/(0,149R³) = "
                f"{stiff:.4f} MPa (MPa)", 9.24 * (R / Aeff) * math.sqrt(Bp * Rw * PHI_S * Ms * stiff))
    if fcr < Fu:
        phiB = PHI["plastic_Bkl"]
        Rb = _step(steps, "12.3.5.1 (oằn), tr.65", f"fcr < Fu → Rr = φBkl·Aeff·fcr = {phiB:g}×{Aeff:g}×{fcr:.3f}"
                   " (N/mm)", phiB * Aeff * fcr)
        warn.append("Oằn: bản in chỉ ghi \"tính lại Rr theo fcr thay Fu\"; dùng φBkl = 0,70 (Bảng 1, ổn định tổng thể).")
        okb = TL <= Rb + 1e-9
        oks.append(okb)
        _step(steps, "12.3.5.1 (oằn), tr.65", f"TL = {TL:.2f} ≤ {Rb:.2f}: {_ok(okb)}", TL / Rb)
    else:
        _step(steps, "12.3.5.1 (oằn), tr.65", f"fcr = {fcr:.2f} ≥ Fu = {Fu:g} → oằn không khống chế")
    # Ứng biến kết hợp
    if c is not None and backfill is not None:
        gp = gamma_EV
        warn.append(f"γp trong pt 78–82 lấy = γEV ống nhựa = {gp:g} (Bảng 4 Phần 3; LOI-IN 12.3.5.4.1).")
        Df, w = shape_factor_Df(stiff, backfill)
        warn += w
        _step(steps, "Bảng 24, tr.69", f"Df ({backfill}, EI/(0,149R³) = {stiff:.4f} MPa)", Df)
        dlt = _step(steps, "pt 82, tr.68", f"Δ = 0,05·D − TL·D/(Aeff·E·γp) = 0,05×{D:g} − {TL:.2f}×{D:g}/"
                    f"({Aeff:g}×{E:g}×{gp:g}) (mm)", 0.05 * D - TL * D / (Aeff * E * gp))
        if dlt < 0:
            warn.append("Δ theo pt 82 âm → lấy Δ = 0.")
            dlt = 0.0
        ebu = _step(steps, "pt 81, tr.68", f"εbu = γB·Df·(c/R)·(Δ/D) = 1,5×{Df:.3f}×({c:g}/{R:g})×({dlt:.3f}/{D:g})",
                    GAMMA_B * Df * (c / R) * (dlt / D))
        ea = TL / (Aeff * E) * (GAMMA_B / gp)
        ecu = _step(steps, "pt 78, tr.68", f"εcu = εbu + TL/(Aeff·E)·(γB/γp) = {ebu:.5f} + {ea:.5f}", ebu + ea)
        lim_c = _step(steps, "pt 78, tr.68", f"giới hạn 1,5·Fu/E = 1,5×{Fu:g}/{E:g}", 1.5 * Fu / E)
        okc = ecu <= lim_c + 1e-12
        oks.append(okc)
        _step(steps, "pt 78, tr.68", f"εcu = {ecu:.5f} ≤ {lim_c:.5f}: {_ok(okc)}", ecu / lim_c)
        etu = _step(steps, "pt 80, tr.68", f"εtu = εbu − TL/(Aeff·E)·(γB/γp) = {ebu:.5f} − {ea:.5f}", ebu - ea)
        ett = _step(steps, "pt 80, tr.68", f"εtt = γB·εyt = 1,5×{eyt:.3f}", GAMMA_B * eyt)
        okt = etu <= ett + 1e-12
        oks.append(okt)
        _step(steps, "pt 80, tr.68", f"εtu = {etu:.5f} ≤ εtt = {ett:.5f}: {_ok(okt)}", etu / ett)
    else:
        warn.append("Thiếu c hoặc backfill (Bảng 24) → chưa kiểm ứng biến kết hợp 12.3.5.4.")
    FF = _step(steps, "pt 83, tr.70", f"FF = S²/(E·I) = {D:g}²/({E0:g}×{I:g}), E ban đầu (mm/N)", D ** 2 / (E0 * I))
    okf = FF <= FF_PLASTIC + 1e-12
    oks.append(okf)
    _step(steps, "5.6.3, tr.17", f"FF = {FF:.4f} ≤ 0,54 mm/N: {_ok(okf)}", FF_PLASTIC)
    warn.append("FF ống nhựa: dùng S = D (đường kính tim vách) và E ban đầu — bản in không chỉ rõ.")
    return {"Psp": Psp, "Ms": Ms, "SH": SH, "VAF": VAF, "PL_live": PLL, "CL": CL, "PF": PF, "TL": TL,
            "Rr": Rr, "fcr": fcr, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(all(oks))}


# ---------------------------------------------------------------------------
# Cống hộp BTCT / ống BTCT — chỉ phần tải trọng
# ---------------------------------------------------------------------------
def rigid_loads(kind, H, Bc, rho, span=None, rise=None, install="embankment", compacted=True,
                Bd=None, Kmu=None, install_type=1, Di=None, live=True,
                eta_EV=1.0, eta_LL=1.0, direction="parallel", vehicle="both", m=None, g=G):
    """Tải lên cống hộp BTCT (kind="box", Điều 11.2) hoặc ống BTCT (kind="rcpipe", Điều 10.2).

    Trả WE (N/mm), áp lực đất trung bình, hoạt tải P_L và áp lực đứng có hệ số trên nắp/đỉnh.
    Không thiết kế kết cấu (uốn, cắt, nứt).
    """
    steps, warn = [], [W_NOTE, W_ETA]
    if kind == "box":
        e = box_earth_load(H, Bc, rho, install, compacted, Bd, Kmu, g)
        gEV = GAMMA_EV["frame"]
        gtxt = "khung cứng"
        struct = "box"
        Di_ = span if span is not None else Bc
    elif kind == "rcpipe":
        e = rc_pipe_earth_load(H, Bc, rho, install_type, g)
        gEV = GAMMA_EV["rigid"]
        gtxt = "kết cấu vùi cứng"
        struct = "conc_pipe"
        Di_ = Di if Di is not None else Bc
        if install == "trench":
            warn.append("Ống BTCT: pt (23) dùng Fe = VAF Bảng 16 cho cả lắp đặt trước đắp nền và trong hào "
                        "(tr.43); không dùng Ft.")
        cov = min_cover("rc-pipe-flexible", Bc, rise)
        warn += cov[2]
        _step(steps, "Bảng 4, tr.21", f"lớp phủ tối thiểu ({cov[1]}; 230 mm dưới mặt đường cứng); "
              f"H = {H:g}: {_ok(H >= cov[0])}", cov[0])
    else:
        raise ValueError("kind phải là 'box' hoặc 'rcpipe'")
    _merge(steps, warn, e)
    PLL = 0.0
    if live:
        ll = live_load_pressure(H, Di_, span=Di_, structure=struct, direction=direction, vehicle=vehicle, m=m,
                                rc_round=(kind == "rcpipe"))
        _merge(steps, warn, ll)
        PLL = ll["PL"]
    if kind == "box":
        warn.append("Cống hộp: xe chạy song song nhịp → thiết kế cho một làn chất tải (11.2.1).")
    pu = _step(steps, "Bảng 3, 4 Phần 3",
               f"áp lực đứng có hệ số = ηEV·γEV·(WE/Bc) + ηLL·1,75·P_L, γEV = {gEV:g} ({gtxt}) (MPa)",
               eta_EV * gEV * e["p"] + eta_LL * GAMMA_LL * PLL)
    return {"WE": e["WE"], "p_earth": e["p"], "PL_live": PLL, "gamma_EV": gEV, "p_u": pu,
            "buoc": steps, "canh_bao": warn, "ket_luan": None}


# ===========================================================================
# Ống BTCT đúc sẵn — phương pháp thiết kế trực tiếp, Điều 10.4.2 (tr.45–53)
# Nội lực vòng ống (Mu, Nu, Vu; Ms, Ns) do người dùng nhập trên mm dài ống:
# Mu, Ms N·mm/mm; Nu, Ns, Vu N/mm (Nu, Ns dương khi nén).
# ===========================================================================
# Bảng 1 Phần 12 (tr.15): ống BTCT thiết kế trực tiếp — lắp đặt loại 1 / các loại khác
PHI_RCPIPE = {
    "type1": {"f": 0.9, "v": 0.82, "r": 0.82},
    "other": {"f": 1.0, "v": 0.9, "r": 0.9},
}
# Bảng 1 Phần 12 (tr.15): kết cấu hộp BTCT
PHI_RCBOX = {
    "cip": {"f": 0.90, "v": 0.85},       # đổ tại chỗ
    "precast": {"f": 1.00, "v": 0.90},   # đúc sẵn
}
FRP_DEFAULT = 1.0   # 10.4.2.3 (tr.46): FrP kéo hướng tâm
FVP_DEFAULT = 1.0   # 10.4.2.3 (tr.46): FvP cắt
# pt (29)–(31) tr.47: hệ số As min và cận dưới 0,15 mm²/mm
AS_MIN_COEF = {"inner": 2.26e-5, "outer": 1.36e-5, "single": 4.5e-5}
AS_MIN_FLOOR = 0.15
D_SINGLE_CAGE = 840.0     # pt (31): ống tròn D ≤ 840 mm một lồng đơn
D_FD_14 = 915.0           # pt (46): D > 915 mm một lồng tròn đơn → Fd ≤ 1,4
FC_MAX_SHEAR = 49.0       # f'cmax = 49 MPa (10.4.2.5, tr.51)
RHO_MAX_SHEAR = 0.02      # pt (44)
C1_TABLE = {1: 1.0, 2: 1.5, 3: 1.9}   # Bảng 17 (tr.50)
TB2S_LIMIT = 50000.0      # dưới Bảng 17: tb²·Si/n > 50000 → khảo sát thêm loại 3
PIPE_COVER = (63.0, 20.0, 26.0)       # 10.4.2.4.5 (tr.50): h < 63 → 20 mm; h ≥ 63 → 26 mm
STIRRUP_SV_SHEAR_MAX = 150.0          # 10.4.2.7.2 (tr.53)
# Cống hộp — 11.4.3.2 (tr.60) và Bảng 13 Phần 5 (tr.144)
BOX_AS_MIN_RATIO = 0.002
BOX_LONG_MIN = 0.06       # mm²/mm mỗi mặt
BOX_COVER = {"traffic": 60.0, "fill_lt600": 50.0, "other": 25.0}
COVER_ABS_MIN_P5 = 25.0   # Điều 12.3 Phần 5: thanh chính ≥ 25 mm

W_RC_FORCES = ("Nội lực vòng ống Mu, Nu, Vu (Ms, Ns) do người dùng nhập — 10.4.2.1–10.4.2.2 yêu cầu phân tích "
               "đàn hồi vòng ống dưới áp lực phân bố giả định (Hình 8/9) hoặc tương tác đất–kết cấu; bản in "
               "không có bảng hệ số mô men nên module không tự tính nội lực.")
W_FN_FRT = ("pt (32) tr.48 (đã soi ảnh): khoảng 300 ≤ Si ≤ 1830 mm bản in ghi ký hiệu \"Fn = 1 + 0,000328(1830 − Si)\"; "
            "hai khoảng còn lại và pt (32) dùng Frt → hiểu là Frt (Fn là hệ số lực dọc của pt 47–48).")
W_SI_SL = ("pt (41) tr.49 (đã soi ảnh) ghi S_l (cự ly cốt thép vòng), danh mục ký hiệu và điều kiện dưới Bảng 17 ghi "
           "\"Si\" — hiểu là S_l (Si ở 10.4.2.4.2 là đường kính trong).")
W_FCR_LIM = ("10.4.2.4.4 (tr.49) không in ngưỡng Fcr; module so với Fcr_lim (mặc định 1,0) theo cách hiểu Fcr = 1,0 "
             "ứng với bề rộng nứt 0,25 mm của Điều 10.3 (tr.45). Người dùng tự xác nhận ngưỡng.")
W_FCR_PHI = "pt (36)–(37) tr.49 (đã soi ảnh): φ nằm ở TỬ số 1,9×10⁻⁴·B1·φ/(d·As); ghi theo ảnh, chưa đối chiếu nguồn khác."
W_MNU = ("pt (50) tr.51 (đã soi ảnh) in Mnu = Mu − Nu·[4(h − d)/8]; ghi theo ảnh (nghi lỗi in vị trí ngoặc, "
         "chưa đối chiếu nguồn khác).")
W_AVS_PHI = ("pt (53) tr.52 (đã soi ảnh) mẫu số fy·φr·d (hệ số kéo hướng tâm) dù là cốt đai chịu cắt; pt (52), (54) "
             "dùng φv. Ghi theo ảnh.")
W_CRIT = ("10.4.2.5 (tr.50): kiểm cắt tại mặt cắt nguy hiểm nơi Mn/(Vu·d) = 3,0 — nhập Vu, Mu, Nu TẠI mặt cắt đó "
          "(module không dò vị trí).")


def rcpipe_phi(install_type=1):
    """φ uốn/cắt/kéo hướng tâm ống BTCT thiết kế trực tiếp — Bảng 1 Phần 12 (tr.15)."""
    return dict(PHI_RCPIPE["type1" if int(install_type) == 1 else "other"])


def rcpipe_As_required(Mu, Nu, h, d, fc, fy, phi_f):
    """As yêu cầu (mm²/mm) — pt (27)–(28) tr.47. Trả (As, g, căn thức)."""
    g = 0.85 * fc
    pd = phi_f * d
    rad = g * (g * pd ** 2 - Nu * (2.0 * pd - h) - 2.0 * Mu)
    if rad < 0:
        return None, g, rad
    return (g * pd - Nu - math.sqrt(rad)) / fy, g, rad


def rcpipe_As_min(Si, h, fy, position):
    """As min (mm²/mm) — pt (29) position="inner" (mặt trong, hai lớp), (30) "outer", (31) "single"."""
    return max(AS_MIN_COEF[position] * (Si + h) ** 2 / fy, AS_MIN_FLOOR)


def rcpipe_Frt(Si, warn=None):
    """Frt theo khẩu độ trong Si — tr.48 (ba khoảng)."""
    if warn is not None:
        warn.append(W_FN_FRT)
        if Si < 300.0:
            warn.append(f"Si = {Si:g} < 300 mm: bản in không cho Frt → dùng biểu thức khoảng 300–1830 mm.")
    if Si <= 1830.0:
        return 1.0 + 0.000328 * (1830.0 - Si)
    if Si <= 3660.0:
        return (3660.0 - Si) ** 2 / 16.77e6 + 0.80
    return 0.80


def rcpipe_As_max_radial(rs, fc, fy, Si, phi_r, phi_f, Frp=FRP_DEFAULT, warn=None):
    """As max thép trong chịu kéo hướng tâm, không cốt đai — pt (32) tr.48."""
    Frt = rcpipe_Frt(Si, warn)
    return 0.111 * rs * Frp * math.sqrt(fc) * (phi_r / phi_f) * Frt / fy, Frt


def rcpipe_g_prime(fc):
    """g' — pt (34) với giới hạn pt (35): 0,65f'c ≤ g' ≤ 0,85f'c."""
    gp = fc * (0.85 - 0.0073 * (fc - 28.0))
    return min(max(gp, 0.65 * fc), 0.85 * fc)


def rcpipe_As_max_comp(fc, fy, d, Nu, phi_f):
    """As max theo nén bê tông — pt (33)–(35) tr.48."""
    gp = rcpipe_g_prime(fc)
    return ((380.0 * gp * phi_f * d) / (600.0 + fy) - 0.75 * Nu) / fy, gp


def rcpipe_B1(tb, Sl, n):
    """pt (41) tr.49: B1 = [25,4·tb·Sl/(2n)]^(1/3)."""
    return (25.4 * tb * Sl / (2.0 * n)) ** (1.0 / 3.0)


def _fcr_one(Ms, Ns, d, h, As, fc, B1, C1, phi_f):
    """Fcr một bộ (B1, C1) — pt (36)/(37), j, i, e pt (38)–(40). Trả (Fcr, j, i, e)."""
    k = 1.9e-4 * B1 * phi_f / (d * As)
    conc = 0.083 * C1 * h ** 2 * math.sqrt(fc)
    if Ns < 0:   # kéo — pt (37)
        return k * (1.1 * Ms - 0.6 * Ns * d - conc), None, None, None
    if Ns == 0:  # e → ∞: j = 0,9 (chặn), i = 1
        j, i, e = 0.9, 1.0, math.inf
    else:
        e = Ms / Ns + d - h / 2.0
        j = min(0.74 + 0.1 * e / d, 0.9)
        den = 1.0 - j * d / e if e > 0 else 0.0
        if den <= 0:
            return None, j, None, e
        i = 1.0 / den
    return k * ((Ms + Ns * (d - h / 2.0)) / (i * j) - conc), j, i, e


def rcpipe_crack(Ms, Ns, d, h, As, fc, tb, Sl, n=1, reinf_type=3, phi_f=1.0, Fcr_lim=1.0):
    """Hệ số bề rộng vết nứt Fcr — 10.4.2.4.4, pt (36)–(41), Bảng 17 (tr.49–50)."""
    steps, warn = [], [W_SI_SL, W_FCR_LIM, W_FCR_PHI]
    if reinf_type not in C1_TABLE:
        raise ValueError("reinf_type phải là 1, 2 hoặc 3 (Bảng 17)")
    B1 = _step(steps, "pt (41), tr.49", f"B1 = [25,4·tb·Sl/(2n)]^(1/3), tb = {tb:g}, Sl = {Sl:g}, n = {n:g}",
               rcpipe_B1(tb, Sl, n))
    C1 = _step(steps, "Bảng 17, tr.50", f"C1 (loại cốt thép {reinf_type})", C1_TABLE[reinf_type])
    F, j, i, e = _fcr_one(Ms, Ns, d, h, As, fc, B1, C1, phi_f)
    if Ns > 0 or Ns == 0:
        if e is not None and math.isfinite(e):
            _step(steps, "pt (40), tr.49", "e = Ms/Ns + d − h/2 (mm)", e)
        if j is not None:
            _step(steps, "pt (38), tr.49", "j = 0,74 + 0,1·e/d ≤ 0,9", j)
        if i is not None:
            _step(steps, "pt (39), tr.49", "i = 1/(1 − j·d/e)", i)
    if F is None:
        warn.append("pt (39): 1 − j·d/e ≤ 0 (lực nén lệch tâm nhỏ) → i không xác định; không tính Fcr, "
                    "kiểm nứt không khống chế theo pt (36).")
        return {"Fcr": None, "B1": B1, "C1": C1, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    F = _step(steps, "pt (37), tr.49" if Ns < 0 else "pt (36), tr.49",
              ("Fcr = 1,9e-4·B1·φ/(d·As)·(1,1Ms − 0,6Ns·d − 0,083C1·h²√f'c) (Ns kéo)" if Ns < 0 else
               "Fcr = 1,9e-4·B1·φ/(d·As)·[(Ms + Ns(d − h/2))/(i·j) − 0,083C1·h²√f'c] (Ns nén)"), F)
    if reinf_type == 2 and tb ** 2 * Sl / n > TB2S_LIMIT:
        F3 = _fcr_one(Ms, Ns, d, h, As, fc, B1, C1_TABLE[3], phi_f)[0]
        _step(steps, "dưới Bảng 17, tr.50", f"tb²·Sl/n = {tb ** 2 * Sl / n:.0f} > 50000 → khảo sát thêm C1 loại 3 "
              "(B1 theo pt 41, bản in không cho B1 riêng), lấy Fcr lớn hơn", F3)
        if F3 is not None and F3 > F:
            F = F3
    if F <= 0:
        _step(steps, "10.4.2.4.4", "Fcr ≤ 0: mặt cắt chưa nứt ở TTGH sử dụng", F)
    ok = F <= Fcr_lim
    _step(steps, "10.4.2.4.4 / 10.3", f"Fcr = {F:.3f} ≤ Fcr_lim = {Fcr_lim:g}: {_ok(ok)}", F)
    return {"Fcr": F, "B1": B1, "C1": C1, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(ok)}


def rcpipe_cover_min(h):
    """Lớp bảo vệ tối thiểu ống BTCT — 10.4.2.4.5 (tr.50)."""
    return PIPE_COVER[1] if h < PIPE_COVER[0] else PIPE_COVER[2]


def rcpipe_Fd(d, cage, Si):
    """pt (45)/(46) tr.50–51. cage: 'double' | 'ellip' | 'single'. Trả (Fd, cận, ⚠ hoặc None)."""
    raw = 0.8 + 41.0 / d
    if cage == "single" and Si > D_FD_14:
        return min(raw, 1.4), 1.4, None
    w = None
    if cage == "single":
        w = (f"Ống một lồng tròn đơn D = {Si:g} ≤ 915 mm: bản in chỉ cho pt (45) (hai lồng/lồng e-líp) và pt (46) "
             "(D > 915 mm) → dùng cận 1,3 của pt (45).")
    return min(raw, 1.3), 1.3, w


def rcpipe_Fn(Nu, h):
    """pt (47) (Nu nén, dương) / pt (48) (Nu kéo, âm) — tr.51."""
    return 1.0 + Nu / (4200.0 * h) if Nu >= 0 else 1.0 + Nu / (1050.0 * h)


def rcpipe_Fc(d, r, tension_face="inner"):
    """pt (49) tr.51: Fc = 1 + d/(2r) khi mặt TRONG chịu kéo, 1 − d/(2r) khi mặt NGOÀI chịu kéo."""
    return 1.0 + d / (2.0 * r) if tension_face == "inner" else 1.0 - d / (2.0 * r)


def rcpipe_Mnu(Mu, Nu, h, d):
    """pt (50) tr.51 theo ảnh: Mnu = Mu − Nu·[4(h − d)/8]."""
    return Mu - Nu * (4.0 * (h - d) / 8.0)


def rcpipe_shear(Vu, Nu, h, d, As, fc, r, Si, cage="double", tension_face="inner", phi_v=0.9,
                 Fvp=FVP_DEFAULT):
    """Sức kháng cắt không cốt đai hướng tâm — 10.4.2.5, pt (42)–(49) tr.50–51."""
    steps, warn = [], [W_CRIT]
    fcs = min(fc, FC_MAX_SHEAR)
    if fc > FC_MAX_SHEAR:
        warn.append(f"f'c = {fc:g} > f'cmax = 49 MPa (10.4.2.5) → dùng 49 MPa trong pt (43).")
    rho = _step(steps, "pt (44), tr.50", "ρ = As/d ≤ 0,02", min(As / d, RHO_MAX_SHEAR))
    Fd, cap, w = rcpipe_Fd(d, cage, Si)
    if w:
        warn.append(w)
    _step(steps, "pt (46), tr.51" if cap == 1.4 else "pt (45), tr.50", f"Fd = 0,8 + 41/d ≤ {cap:g}", Fd)
    Fn = _step(steps, "pt (47), tr.51" if Nu >= 0 else "pt (48), tr.51",
               "Fn = 1 + Nu/(4200h) (Nu nén)" if Nu >= 0 else "Fn = 1 + Nu/(1050h) (Nu kéo, âm)", rcpipe_Fn(Nu, h))
    Fc = _step(steps, "pt (49), tr.51", f"Fc = 1 {'+' if tension_face == 'inner' else '−'} d/(2r), r = {r:g} mm "
               f"(mặt {'trong' if tension_face == 'inner' else 'ngoài'} chịu kéo)", rcpipe_Fc(d, r, tension_face))
    Vn = _step(steps, "pt (43), tr.50", f"Vn = 5,23·d·Fvp·√f'c·(0,0175 + ρ)·Fd·Fn/Fc, Fvp = {Fvp:g} (N/mm)",
               5.23 * d * Fvp * math.sqrt(fcs) * (0.0175 + rho) * Fd * Fn / Fc)
    Vr = _step(steps, "pt (42), tr.50", f"Vr = φv·Vn, φv = {phi_v:g} (N/mm)", phi_v * Vn)
    ok = Vu <= Vr
    _step(steps, "10.4.2.5", f"Vu = {Vu:.2f} ≤ Vr = {Vr:.2f} N/mm: {_ok(ok)}"
          + ("" if ok else " → cần cốt đai hướng tâm (10.4.2.6)"), Vu)
    return {"Vn": Vn, "Vr": Vr, "Fd": Fd, "Fn": Fn, "Fc": Fc, "rho": rho, "buoc": steps, "canh_bao": warn,
            "ket_luan": _ok(ok)}


def rcpipe_stirrups(Mu, Nu, Vu, h, d, fc, fy_v, rs, sv, Vr, Fc, phi_r, phi_v, need_radial=True,
                    need_shear=True):
    """Cốt đai hướng tâm — 10.4.2.6 pt (50)–(55) tr.51–52; neo đai 10.4.2.7 (tr.52–53).

    fy_v: số nhỏ hơn của cường độ chảy cốt đai và khả năng neo khai triển (MPa). sv: cự ly đai (mm).
    Trả Avr (pt 51), Avs (pt 53), Vc (pt 55), sv_max (pt 52/54).
    """
    steps, warn = [], [W_MNU]
    Avr = Avs = Vc = None
    sv_max = _step(steps, "pt (52)/(54), tr.51–52", f"sv ≤ 0,75·φv·d, φv = {phi_v:g} (mm)", 0.75 * phi_v * d)
    ok = sv <= sv_max
    _step(steps, "pt (52)/(54)", f"sv = {sv:g} ≤ {sv_max:.1f} mm: {_ok(sv <= sv_max)}", sv)
    Avr = 1.1 * sv * (Mu - 0.45 * Nu * phi_r * d) / (fy_v * rs * phi_r * d)
    Avr = _step(steps, "pt (51), tr.51", f"Avr = 1,1·sv·(Mu − 0,45·Nu·φr·d)/(fy·rs·φr·d), φr = {phi_r:g}, "
                f"rs = {rs:g} mm (mm²/mm){'' if need_radial else ' — chỉ tham khảo, không cần kéo hướng tâm'}",
                max(Avr, 0.0))
    if not need_radial:
        Avr_use = 0.0
    else:
        Avr_use = Avr
    if need_shear:
        warn.append(W_AVS_PHI)
        Mnu = _step(steps, "pt (50), tr.51", "Mnu = Mu − Nu·[4(h − d)/8] (N·mm/mm)", rcpipe_Mnu(Mu, Nu, h, d))
        ratio = Mnu / (Vu * d) if Vu > 0 else math.inf
        Vc_raw = 4.0 * Vr / (ratio + 1.0) if ratio + 1.0 > 0 else math.inf
        Vc_cap = 0.166 * phi_v * d * math.sqrt(fc)
        Vc = _step(steps, "pt (55), tr.52", f"Vc = 4Vr/(Mnu/(Vu·d) + 1) ≤ 0,166·φv·d·√f'c = {Vc_cap:.2f}, "
                   f"Mnu/(Vu·d) = {ratio:.3f} (N/mm)", min(Vc_raw, Vc_cap))
        Avs = _step(steps, "pt (53), tr.52", "Avs = 1,1·sv·(Vu·Fc − Vc)/(fy·φr·d) + Avr (mm²/mm)",
                    max(1.1 * sv * (Vu * Fc - Vc) / (fy_v * phi_r * d), 0.0) + Avr_use)
        if not need_radial:
            if sv > STIRRUP_SV_SHEAR_MAX:
                ok = False
            _step(steps, "10.4.2.7.2, tr.53", f"đai chỉ chịu cắt: cự ly ≤ 150 mm; sv = {sv:g}: "
                  f"{_ok(sv <= STIRRUP_SV_SHEAR_MAX)}; neo quanh từng (hoặc xen kẽ) vòng chu vi chịu kéo", sv)
    if need_radial:
        _step(steps, "10.4.2.7.1, tr.52", "đai kéo hướng tâm: neo vòng quanh từng chu vi lồng trong VÀ quanh lồng "
              "ngoài, hoặc chôn đủ dài vào vùng nén")
    _step(steps, "10.4.2.7.3, tr.53", "đai chống lực vùng đáy vòm ngược/đỉnh vòm: neo đủ vào phía đối diện vách")
    warn.append("Neo đai 10.4.2.7: điều kiện cấu tạo — kiểm trên bản vẽ (module chỉ nhắc và kiểm cự ly).")
    return {"Avr": Avr, "Avs": Avs, "Vc": Vc, "sv_max": sv_max, "buoc": steps, "canh_bao": warn,
            "ket_luan": _ok(ok)}


def rc_pipe_design(Mu, Nu, Vu, h, Si, fc, fy, d=None, tb=None, db=None, As=None, cage="double",
                   tension_face="inner", install_type=1, Ms=None, Ns=None, Sl=None, n_layers=1,
                   reinf_type=3, Fcr_lim=1.0, sv=None, fy_v=None, rs=None, Frp=FRP_DEFAULT, Fvp=FVP_DEFAULT):
    """Thiết kế trực tiếp một mặt cắt ống BTCT tròn đúc sẵn — Điều 10.4.2 (tr.45–53).

    Đơn vị: Mu, Ms N·mm/mm; Nu, Ns, Vu N/mm (Nu, Ns dương khi nén); h, Si, d, tb, db, Sl, sv, rs mm;
    fc, fy MPa; As mm²/mm (None → lấy As thiết kế = max(As yêu cầu, As min)).
    cage: 'double' (hai lồng) | 'single' (một lồng tròn đơn) | 'ellip' (lồng e-líp).
    tension_face: 'inner' (mặt trong chịu kéo — đỉnh/đáy) | 'outer' (mặt ngoài chịu kéo — hông).
    d: cự ly thớ nén → trọng tâm thép kéo; nếu None thì d = h − tb − db/2 (tb lớp bảo vệ phía chịu kéo).
    """
    if cage not in ("double", "single", "ellip"):
        raise ValueError("cage phải là double|single|ellip")
    if tension_face not in ("inner", "outer"):
        raise ValueError("tension_face phải là inner|outer")
    steps, warn = [], [W_NOTE, W_RC_FORCES]
    oks = []
    if d is None:
        if tb is None or db is None:
            raise ValueError("cần d, hoặc tb và db để tính d = h − tb − db/2")
        d = _step(steps, "định nghĩa d (pt 27)", f"d = h − tb − db/2 = {h:g} − {tb:g} − {db:g}/2 (mm)", h - tb - db / 2.0)
    if not 0 < d < h:
        raise ValueError("phải có 0 < d < h")
    phi = rcpipe_phi(install_type)
    _step(steps, "Bảng 1 Phần 12, tr.15", f"φ uốn / cắt / kéo hướng tâm (lắp đặt {'loại 1' if install_type == 1 else 'loại khác'}) "
          f"= {phi['f']:g} / {phi['v']:g} / {phi['r']:g}")
    _step(steps, "10.4.2.3, tr.46", f"FrP = {Frp:g}, FvP = {Fvp:g} (1,0 cho ống nhà máy trừ khi có thí nghiệm M 242M)")
    r = _step(steps, "pt (49), tr.51", "r = (Si + h)/2 — bán kính tim vách (mm)", (Si + h) / 2.0)
    # --- uốn
    As_req, g, rad = rcpipe_As_required(Mu, Nu, h, d, fc, fy, phi["f"])
    _step(steps, "pt (28), tr.47", "g = 0,85·f'c (MPa)", g)
    if As_req is None:
        _step(steps, "pt (27), tr.47", "căn thức g·[g(φd)² − Nu(2φd − h) − 2Mu] < 0 → mặt cắt không đủ, tăng h hoặc f'c",
              rad)
        warn.append("pt (27): căn thức âm — không có nghiệm As; mặt cắt bê tông không đủ chịu Mu, Nu.")
        oks.append(False)
        As_req = math.nan
    else:
        As_req = _step(steps, "pt (27), tr.47", "As ≥ [gφd − Nu − √(g[g(φd)² − Nu(2φd − h) − 2Mu])]/fy (mm²/mm)",
                       As_req)
    pos = "single" if cage in ("single", "ellip") else tension_face
    if cage == "single" and Si > D_SINGLE_CAGE:
        warn.append(f"pt (31) chỉ nêu ống tròn D ≤ 840 mm một lồng đơn (hoặc lồng e-líp); D = {Si:g} mm một lồng "
                    "đơn → vẫn dùng pt (31), kiểm lại cấu tạo.")
    lab = {"inner": "pt (29)", "outer": "pt (30)", "single": "pt (31)"}[pos]
    As_min = _step(steps, f"{lab}, tr.47", f"As min = {AS_MIN_COEF[pos]:.3g}·(Si + h)²/fy ≥ 0,15 (mm²/mm)",
                   rcpipe_As_min(Si, h, fy, pos))
    As_design = max(As_req if not math.isnan(As_req) else 0.0, As_min)
    if As is None:
        As = _step(steps, "10.4.2.4.1–2", "As thiết kế = max(As yêu cầu, As min) (mm²/mm)", As_design)
    else:
        ok = As >= As_design
        oks.append(ok)
        _step(steps, "10.4.2.4.1–2", f"As bố trí = {As:.4g} ≥ max(As yc, As min) = {As_design:.4g} mm²/mm: {_ok(ok)}", As)
    # --- As max
    Asmc, gp = rcpipe_As_max_comp(fc, fy, d, Nu, phi["f"])
    _step(steps, "pt (34)–(35), tr.48", "g' = f'c[0,85 − 0,0073(f'c − 28)], 0,65f'c ≤ g' ≤ 0,85f'c (MPa)", gp)
    _step(steps, "pt (33), tr.48", "As max (nén) = [380g'φd/(600 + fy) − 0,75Nu]/fy (mm²/mm)", Asmc)
    ok_c = As <= Asmc
    oks.append(ok_c)
    _step(steps, "pt (33)", f"As = {As:.4g} ≤ {Asmc:.4g}: {_ok(ok_c)}" + ("" if ok_c else " → tăng h hoặc f'c"))
    need_radial = False
    if tension_face == "inner":
        if rs is None:
            rs = _step(steps, "pt (32)", "rs = Si/2 + (h − d) — bán kính thép trong (mm)", Si / 2.0 + (h - d))
        Asmr, Frt = rcpipe_As_max_radial(rs, fc, fy, Si, phi["r"], phi["f"], Frp, warn)
        _step(steps, "tr.48", f"Frt (Si = {Si:g} mm)", Frt)
        _step(steps, "pt (32), tr.48", f"As max (kéo hướng tâm) = 0,111·rs·Frp·√f'c·(φr/φf)·Frt/fy (mm²/mm)", Asmr)
        need_radial = As > Asmr
        _step(steps, "pt (32)", f"As = {As:.4g} ≤ {Asmr:.4g}: "
              + ("Đạt — không cần đai hướng tâm" if not need_radial else "vượt → cần cốt đai kéo hướng tâm (10.4.2.6)"))
    else:
        _step(steps, "pt (32)", "mặt ngoài chịu kéo: pt (32) chỉ áp dụng cho thép bên trong chịu kéo hướng tâm — bỏ qua")
    res = {"d": d, "phi": phi, "As_req": As_req, "As_min": As_min, "As": As, "As_max_comp": Asmc,
           "need_radial": need_radial}
    # --- lớp bảo vệ
    tbmin = rcpipe_cover_min(h)
    if tb is not None:
        okc = tb >= tbmin
        oks.append(okc)
        _step(steps, "10.4.2.4.5, tr.50", f"lớp bảo vệ tb = {tb:g} ≥ {tbmin:g} mm (h {'<' if h < 63 else '≥'} 63 mm): {_ok(okc)}",
              tbmin)
    else:
        _step(steps, "10.4.2.4.5, tr.50", f"lớp bảo vệ tối thiểu (h {'<' if h < 63 else '≥'} 63 mm) (mm)", tbmin)
    warn.append("10.4.2.4.5: các trường hợp khác áp dụng Điều 12.3 Phần 5 (môi trường xâm thực…) — người dùng xét.")
    # --- nứt
    if Ms is not None:
        if tb is None or Sl is None:
            raise ValueError("kiểm nứt cần tb và Sl (cự ly cốt thép vòng)")
        cr = rcpipe_crack(Ms, Ns or 0.0, d, h, As, fc, tb, Sl, n_layers, reinf_type, phi["f"], Fcr_lim)
        _merge(steps, warn, cr)
        res["Fcr"] = cr["Fcr"]
        if cr["ket_luan"]:
            oks.append(cr["ket_luan"] == "Đạt")
    else:
        warn.append("Chưa kiểm nứt 10.4.2.4.4: nhập Ms, Ns (TTGH sử dụng), tb, Sl.")
    # --- cắt
    sh = rcpipe_shear(Vu, Nu, h, d, As, fc, r, Si, cage, tension_face, phi["v"], Fvp)
    _merge(steps, warn, sh)
    res.update(Vr=sh["Vr"], Vn=sh["Vn"], Fc=sh["Fc"])
    need_shear = Vu > sh["Vr"]
    res["need_shear"] = need_shear
    if need_radial or need_shear:
        if sv is None:
            warn.append("Cần cốt đai hướng tâm (10.4.2.6) nhưng chưa nhập sv (và fy đai) → chưa tính Avr/Avs.")
            oks.append(False)
        else:
            if rs is None:
                rs = Si / 2.0 + (h - d)
                warn.append(f"rs (pt 51) lấy gần đúng = Si/2 + (h − d) = {rs:.1f} mm.")
            st = rcpipe_stirrups(Mu, Nu, Vu, h, d, fc, fy_v or fy, rs, sv, sh["Vr"], sh["Fc"], phi["r"], phi["v"],
                                 need_radial, need_shear)
            _merge(steps, warn, st)
            res.update(Avr=st["Avr"], Avs=st["Avs"], Vc=st["Vc"], sv_max=st["sv_max"])
            oks.append(st["ket_luan"] == "Đạt")
            warn.append("Có cốt đai: kết luận chỉ kiểm cự ly và lượng đai yêu cầu Avr/Avs — so với đai bố trí do người dùng.")
    res.update(buoc=steps, canh_bao=warn, ket_luan=_ok(all(oks)))
    return res


# ===========================================================================
# Cống hộp BTCT — Điều 11.4 (tr.60) → Phần 5 (uốn Điều 7.3, cắt bản pt 219 Điều 14.5.3)
# Dải rộng 1 mm: Mu N·mm/mm, Vu N/mm, As mm²/mm.
# ===========================================================================
def _box_Mr(fc, fy, d, As, phi_f):
    import rc_flexure as rf
    fr = rf.flexure(fc, 1000.0, ds=d, As=As * 1000.0, fy=fy)
    return phi_f * fr.Mn / 1000.0, fr


def _box_As_for(target, fc, fy, d, phi_f):
    """As (mm²/mm) nhỏ nhất để φf·Mn ≥ target, chia đôi qua rc_flexure; nan nếu vượt miền fs = fy."""
    import rc_flexure as rf
    hi = 0.2 * d
    for _ in range(60):
        try:
            Mr_hi = _box_Mr(fc, fy, d, hi, phi_f)[0]
            break
        except rf.ValueRange:
            hi *= 0.9
    else:
        return math.nan
    if Mr_hi < target:
        return math.nan
    lo = 0.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if mid > 0 and _box_Mr(fc, fy, d, mid, phi_f)[0] >= target:
            hi = mid
        else:
            lo = mid
    return hi


def rc_box_design(Mu, Vu, h, d, fc, fy, As=None, cast="cip", H_fill=None, member="top", single_cell=False,
                  support="fixed", cover=None, cover_case="other", wc_factor=1.0, steel="A615-420"):
    """Kiểm một mặt cắt cống hộp BTCT — Điều 11.4 Phần 12 (tr.60) với Phần 5.

    cast: 'cip' (đổ tại chỗ) | 'precast'. member: 'top' | 'bottom' (bản) | 'wall' (tường).
    H_fill: chiều dày đất trên nắp (mm) — quyết định dùng pt 219 (≥ 600 mm).
    cover_case (hộp đúc sẵn, Bảng 13 Phần 5): 'traffic' | 'fill_lt600' | 'other'.
    """
    if cast not in PHI_RCBOX:
        raise ValueError("cast phải là cip|precast")
    if member not in ("top", "bottom", "wall"):
        raise ValueError("member phải là top|bottom|wall")
    steps, warn = [], [W_NOTE]
    oks = []
    phi = dict(PHI_RCBOX[cast])
    _step(steps, "Bảng 1 Phần 12, tr.15", f"φ uốn / cắt hộp {'đổ tại chỗ' if cast == 'cip' else 'đúc sẵn'} "
          f"= {phi['f']:g} / {phi['v']:g}")
    warn.append("φ lấy theo Bảng 1 Phần 12 (Điều 5.5), không dùng φ theo εt của Điều 5.4.2 Phần 5.")
    warn.append("11.4.2 (tr.60): nách vát 45° → cốt thép âm có thể thiết kế theo mô men tại mặt giao nách – bản "
                "chiều dày không đổi; nhập Mu tại mặt cắt đó.")
    # --- As yêu cầu (chia đôi theo rc_flexure)
    As_req = _box_As_for(Mu, fc, fy, d, phi["f"])
    if math.isnan(As_req):
        warn.append("Không tìm được As yêu cầu trong miền fs = fy của rc_flexure (Mu quá lớn) — tăng h.")
        oks.append(False)
    _step(steps, "7.3.2 Phần 5 (rc_flexure)", "As yêu cầu để φMn = Mu (mm²/mm)", As_req)
    # --- As min
    import rc_flexure as rf
    if cast == "precast":
        As_min = _step(steps, "11.4.3.2, tr.60", "As min = 0,002·Ag = 0,002·h mỗi mặt chịu kéo uốn (mm²/mm)",
                       BOX_AS_MIN_RATIO * h)
        _step(steps, "11.4.3.2, tr.60", "cốt thép dọc khác ≥ 0,06 mm²/mm mỗi mặt (đốt > 5000 mm: Điều 10.8 Phần 5)",
              BOX_LONG_MIN)
        if member == "top" and H_fill is not None and H_fill < 600:
            warn.append("11.4.3.2: bản nắp đất < 600 mm — cốt dọc đáy bản > max(cốt phân bố Điều 7.3.2 Phần 9, 0,002Ag).")
        Mr_min_req = None
    else:
        Mcr = _step(steps, "pt (33) Phần 5, tr.45", f"Mcr = γ3·γ1·fr·Sc, Sc = h²/6, γ1 = 1,6, γ3 ({steel}), "
                    "fr = 0,63√f'c (N·mm/mm)", rf.mcr(fc, h ** 2 / 6.0, 0.0, gamma1="cast-in-place",
                                                       gamma3=steel))
        Mr_min_req = _step(steps, "11.4.3.1 → 7.3.3 Phần 5, tr.45", "Mr ≥ min(1,33Mu, Mcr) (N·mm/mm)",
                           rf.as_min_required(Mu, Mcr))
        As_min = _step(steps, "7.3.3 Phần 5", "As min tương ứng (mm²/mm)",
                       _box_As_for(Mr_min_req, fc, fy, d, phi["f"]))
        warn.append("11.4.3.1: cốt thép co ngót – nhiệt độ gần mặt trong tường và bản theo Điều 10.8 Phần 5 (chưa kiểm).")
    As_design = max(As_req if not math.isnan(As_req) else 0.0, As_min)
    if As is None:
        As = _step(steps, "11.4", "As thiết kế = max(As yêu cầu, As min) (mm²/mm)", As_design)
    else:
        ok = As >= As_design
        oks.append(ok)
        _step(steps, "11.4", f"As bố trí = {As:.4g} ≥ {As_design:.4g} mm²/mm: {_ok(ok)}", As)
    Mr, fr_ = _box_Mr(fc, fy, d, As, phi["f"])
    ok = Mr >= Mu
    oks.append(ok)
    _step(steps, "7.3.2 Phần 5 + Bảng 1 P12", f"Mr = φf·Mn = {Mr / 1e3:.2f} ≥ Mu = {Mu / 1e3:.2f} kN·m/m: {_ok(ok)}", Mr)
    for nte in fr_.notes:
        if not nte.startswith("nguồn φ"):
            warn.append("rc_flexure: " + nte)
    res = {"phi": phi, "As_req": As_req, "As_min": As_min, "As": As, "Mr": Mr, "Mn": Mr / phi["f"]}
    # --- cắt
    if member in ("top", "bottom") and H_fill is not None and H_fill >= 600:
        b, de = 1.0, d
        ratio = min(Vu * de / Mu, 1.0) if Mu > 0 else 1.0
        _step(steps, "pt (219) Phần 5, tr.187", "Vu·de/Mu ≤ 1,0", ratio)
        Vc = (0.178 * math.sqrt(fc) + 32.0 * (As / (b * de)) * ratio) * b * de
        Vc = _step(steps, "pt (219) Phần 5, tr.187", "Vc = (0,178√f'c + 32·As/(b·de)·Vu·de/Mu)·b·de (N/mm)", Vc)
        cap = 0.332 * math.sqrt(fc) * b * de
        if Vc > cap:
            Vc = _step(steps, "14.5.3 Phần 5", "Vc ≤ 0,332√f'c·b·de (N/mm)", cap)
        if single_cell:
            k = 0.25 if support == "fixed" else 0.207
            vmin = k * math.sqrt(fc) * b * de
            if Vc < vmin:
                Vc = vmin
            _step(steps, "14.5.3 Phần 5", f"hộp một cửa, bản {'ngàm với tường' if support == 'fixed' else 'đỡ giản đơn'}: "
                  f"Vc ≥ {k:g}√f'c·b·de = {vmin:.2f} → Vc (N/mm)", Vc)
        Vr = _step(steps, "Bảng 1 Phần 12", f"Vr = φv·Vc, φv = {phi['v']:g} (N/mm)", phi["v"] * Vc)
        ok = Vu <= Vr
        oks.append(ok)
        _step(steps, "11.4.1 → 14.5.3 Phần 5", f"Vu = {Vu:.2f} ≤ Vr = {Vr:.2f} N/mm: {_ok(ok)}", Vu)
        res.update(Vc=Vc, Vr=Vr)
    else:
        warn.append("Cắt: tường bên hoặc bản có đất < 600 mm (hoặc chưa nhập H_fill) → Điều 8 và 13.3.6 Phần 5 "
                    "(dùng lệnh shear); chưa kiểm cắt ở đây.")
    # --- lớp bảo vệ
    if cast == "precast":
        cmin = max(BOX_COVER[cover_case] * wc_factor, COVER_ABS_MIN_P5)
        lbl = {"traffic": "xe chạy trực tiếp trên nắp", "fill_lt600": "đất đắp < 600 mm", "other": "bộ phận khác"}
        _step(steps, "11.4.4 → Bảng 13 Phần 5, tr.144", f"lớp bảo vệ min hộp đúc sẵn ({lbl[cover_case]}) × hệ số W/C "
              f"{wc_factor:g}, ≥ 25 mm (mm)", cmin)
        if cover is not None:
            ok = cover >= cmin
            oks.append(ok)
            _step(steps, "Bảng 13 Phần 5", f"cover = {cover:g} ≥ {cmin:g} mm: {_ok(ok)}", cover)
        if wc_factor != 1.0:
            warn.append("Hệ số W/C (Điều 12.3 Phần 5): 0,8 khi W/C ≤ 0,40; 1,2 khi W/C ≥ 0,50 — bản in không cho giá trị giữa.")
    else:
        warn.append("Hộp đổ tại chỗ: lớp bảo vệ theo Điều 12.3 Phần 5 (Bảng 13 theo môi trường) — người dùng chọn.")
    warn.append("Nứt (11.3 → Điều 7.3.4 Phần 5) chưa kiểm ở lệnh này.")
    res.update(buoc=steps, canh_bao=warn, ket_luan=_ok(all(oks)))
    return res
