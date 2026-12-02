"""Móng nông — TCVN 11823-10:2017, Điều 6 (tr.38–63) và hệ số φ Bảng 8 (tr.32).

Nguồn duy nhất: references/phan-10-nen-mong.md (mục A.1, E) và mục `phan-10-nen-mong.md`
trong references/LOI-IN.md. Các ô bảng đã soi lại ảnh trang in (Bảng 13, 17–20; pt 8, 10,
13–18, 28–36, 48–51; Điều 6.3.3).

Đơn vị nội bộ: N, mm, MPa; ρ kg/m³; g m/s²; góc: độ; thời gian: năm.

Mỗi hàm trả dict có:
  "buoc":     danh sách bước {"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}
  "canh_bao": danh sách chuỗi ⚠ (lỗi in, cách hiểu, ngoài phạm vi bảng)
  "ket_luan": "Đạt" / "Không đạt" khi có điều kiện để so (nếu không có thì None)

Phạm vi: B', L' (pt 8); lệch tâm (6.3.3); qn/qR theo pt 27–36 với Bảng 17–20, cắt cục bộ
pt 37–38, SPT/CPT pt 48–49; trượt pt 50–51 và sét (tr.62); lún pt 9–26.
KHÔNG có: móng trên/gần mái dốc (Ncq, Nγq theo Hình 10–11), nền hai lớp (pt 42–47, Hình 13),
sức kháng nền đá (6.3.2), µc (Hình 8), T (Hình 9), C' Hough (Hình 5) — các hệ số đọc từ
hình phải nhập tay.
"""
import math

G = 9.81  # m/s², gia tốc trọng trường mặc định cho pt (28)

# ---------------------------------------------------------------------------
# Bảng 8 (tr.32) — hệ số sức kháng móng nông, TTGH cường độ
# ---------------------------------------------------------------------------
PHI_BEARING = {
    "clay": (0.50, "Lý thuyết (Munfakh et al., 2001) — đất sét"),
    "sand_cpt": (0.50, "Lý thuyết (Munfakh et al., 2001) — cát, dùng CPT"),
    "sand_spt": (0.45, "Lý thuyết (Munfakh et al., 2001) — cát, dùng SPT"),
    "meyerhof": (0.45, "Nửa thực nghiệm (Meyerhof, 1957) — mọi loại đất"),
    "rock": (0.45, "Móng trong đá"),
    "plate": (0.55, "Thí nghiệm bàn ép"),
}
PHI_SLIDING = {
    "precast_sand": (0.90, "Bê tông đúc sẵn trên cát"),
    "cip_sand": (0.80, "Bê tông đổ tại chỗ trên cát"),
    "clay": (0.85, "Bê tông đổ tại chỗ hoặc đúc sẵn trên đất sét"),
    "soil_soil": (0.90, "Đất trên đất"),
}
PHI_EP = 0.50  # Thành phần áp lực đất bị động (φep), Bảng 8

# Điều 6.3.3 (tr.61): giới hạn lệch tâm ở TTGH cường độ, tỷ lệ với B hoặc L
ECC_LIMIT = {"soil": 1.0 / 3.0, "rock": 0.45}

# ---------------------------------------------------------------------------
# Bảng 13 (tr.42) — βz, EPRI (1983): L/B -> (mềm/trung bình, cứng)
# ---------------------------------------------------------------------------
BETA_Z_CIRCLE = (1.04, 1.13)
BETA_Z = {1: (1.06, 1.08), 2: (1.09, 1.10), 3: (1.13, 1.15), 5: (1.22, 1.24), 10: (1.41, 1.41)}

# ---------------------------------------------------------------------------
# Bảng 17 (tr.52) — Nc (Prandtl), Nq (Reissner), Nγ (Vesic): Φf -> (Nc, Nq, Nγ)
# ---------------------------------------------------------------------------
BEARING_FACTORS = {
    0: (5.14, 1.0, 0.0), 1: (5.4, 1.1, 0.1), 2: (5.6, 1.2, 0.2), 3: (5.9, 1.3, 0.2),
    4: (6.2, 1.4, 0.3), 5: (6.5, 1.6, 0.5), 6: (6.8, 1.7, 0.6), 7: (7.2, 1.9, 0.7),
    8: (7.5, 2.1, 0.9), 9: (7.9, 2.3, 1.0), 10: (8.4, 2.5, 1.2), 11: (8.8, 2.7, 1.4),
    12: (9.3, 3.0, 1.7), 13: (9.8, 3.3, 2.0), 14: (10.4, 3.6, 2.3), 15: (11.0, 3.9, 2.7),
    16: (11.6, 4.3, 3.1), 17: (12.3, 4.8, 3.5), 18: (13.1, 5.3, 4.1), 19: (13.9, 5.8, 4.7),
    20: (14.8, 6.4, 5.4), 21: (15.8, 7.1, 6.2), 22: (16.9, 7.8, 7.1), 23: (18.1, 8.7, 8.2),
    24: (19.3, 9.6, 9.4), 25: (20.7, 10.7, 10.9), 26: (22.3, 11.9, 12.5), 27: (23.9, 13.2, 14.5),
    28: (25.8, 14.7, 16.7), 29: (27.9, 16.4, 19.3), 30: (30.1, 18.4, 22.4), 31: (32.7, 20.6, 26.0),
    32: (35.5, 23.2, 30.2), 33: (38.6, 26.1, 35.2), 34: (42.2, 29.4, 41.1), 35: (46.1, 33.3, 48.0),
    36: (50.6, 37.8, 56.3), 37: (55.6, 42.9, 66.2), 38: (61.4, 48.9, 78.0), 39: (67.9, 56.0, 92.3),
    40: (75.3, 64.2, 109.4), 41: (83.9, 73.9, 130.2), 42: (93.7, 85.4, 155.6),
    43: (105.1, 99.0, 186.5), 44: (118.4, 115.3, 224.6), 45: (133.9, 134.9, 271.8),
}

# Bảng 18 (tr.53): Dw -> (Cwq, Cwγ); các mốc 0 / Df / 1,5B + Df
CW_TABLE = {"0": (0.5, 0.5), "Df": (1.0, 0.5), "1,5B+Df": (1.0, 1.0)}

# Bảng 20 (tr.53): Φf -> {Df/B: dq}
DQ_TABLE = {
    32: {1: 1.20, 2: 1.30, 4: 1.35, 8: 1.40},
    37: {1: 1.20, 2: 1.25, 4: 1.30, 8: 1.35},
    42: {1: 1.15, 2: 1.20, 4: 1.25, 8: 1.30},
}

# pt (48), (49) — hệ số bán thực nghiệm (bản in pt 48 ghi "3,,2", LOI-IN mục 15)
K_SPT = 3.2e-5
K_CPT = 8.2e-5

LOCAL_SHEAR = 0.67  # pt (37), (38)

W_CWG = ("pt (28) tr.51 in số hạng thứ ba là Cwq; định nghĩa và Bảng 18 có Cwγ riêng → "
         "dùng Cwγ (LOI-IN phan-10-nen-mong mục 11).")
W_P1618 = ("pt (16)–(18) tr.44 bản in thiếu Ccε ở số hạng 2 pt (16) và thiếu log ở pt (17), (18) "
           "→ dùng Sc = Hc·[Crε·log(σ'p/σ'0) + Ccε·log(σ'f/σ'p)] (LOI-IN mục 9).")
W_P23 = "pt (23) tr.47 in λ; định nghĩa chỉ có r (bán kính, hoặc B/2 móng vuông) → dùng r (LOI-IN mục 10)."
W_P33 = "pt (33) tr.51 in Ic hoa, là ic (LOI-IN mục 12)."
W_P48 = "pt (48) tr.59 in \"3,,2×10⁻⁵\", đọc là 3,2×10⁻⁵ (LOI-IN mục 15)."
W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


def _lerp(x, x0, x1, y0, y1):
    return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)


# ---------------------------------------------------------------------------
# Hệ số φ
# ---------------------------------------------------------------------------
def phi_bearing(method):
    """φb theo Bảng 8 (tr.32). method: clay, sand_cpt, sand_spt, meyerhof, rock, plate."""
    if method not in PHI_BEARING:
        raise ValueError(f"method φb không hợp lệ: {method}; chọn {sorted(PHI_BEARING)}")
    return PHI_BEARING[method]


def phi_sliding(case):
    """φτ theo Bảng 8 (tr.32). case: precast_sand, cip_sand, clay, soil_soil."""
    if case not in PHI_SLIDING:
        raise ValueError(f"case φτ không hợp lệ: {case}; chọn {sorted(PHI_SLIDING)}")
    return PHI_SLIDING[case]


# ---------------------------------------------------------------------------
# Kích thước có hiệu và lệch tâm
# ---------------------------------------------------------------------------
def effective_dims(B, L, eB=0.0, eL=0.0):
    """B' = B − 2eB, L' = L − 2eL (pt 8, tr.39). B, L, e (mm)."""
    steps, warn = [], []
    if B <= 0 or L <= 0:
        raise ValueError("B, L phải > 0")
    Bp = _step(steps, "pt 8, tr.39", f"B' = B − 2·eB = {B:g} − 2×{abs(eB):g}", B - 2 * abs(eB))
    Lp = _step(steps, "pt 8, tr.39", f"L' = L − 2·eL = {L:g} − 2×{abs(eL):g}", L - 2 * abs(eL))
    if Bp <= 0 or Lp <= 0:
        raise ValueError(f"B' = {Bp:g}, L' = {Lp:g} ≤ 0: lệch tâm vượt nửa kích thước móng")
    swapped = Bp > Lp
    if swapped:
        warn.append("B' > L' → đổi vai: dùng cạnh nhỏ làm B' trong các tỷ số B/L (Bảng 13, 19, pt 36).")
        Bp, Lp = Lp, Bp
    A = _step(steps, "pt 8, tr.39 / 6.1.3", f"A' = B'·L' = {Bp:g}×{Lp:g} (mm²)", Bp * Lp)
    return {"B_eff": Bp, "L_eff": Lp, "A_eff": A, "swapped": swapped,
            "buoc": steps, "canh_bao": warn, "ket_luan": None}


def eccentricity_check(B, L, eB=0.0, eL=0.0, ground="soil"):
    """Giới hạn lệch tâm TTGH cường độ (Điều 6.3.3, tr.61), tải có hệ số.

    ground = "soil": e ≤ B/3 (L/3); "rock": e ≤ 0,45·B (0,45·L).
    """
    if ground not in ECC_LIMIT:
        raise ValueError("ground phải là 'soil' hoặc 'rock'")
    k = ECC_LIMIT[ground]
    steps = []
    txt = "1/3" if ground == "soil" else "0,45"
    limB = _step(steps, "6.3.3, tr.61", f"giới hạn eB = {txt}·B = {txt}×{B:g}", k * B)
    limL = _step(steps, "6.3.3, tr.61", f"giới hạn eL = {txt}·L = {txt}×{L:g}", k * L)
    okB = abs(eB) <= limB + 1e-9
    okL = abs(eL) <= limL + 1e-9
    _step(steps, "6.3.3, tr.61", f"|eB| = {abs(eB):g} ≤ {limB:.1f}: {_ok(okB)}", abs(eB))
    _step(steps, "6.3.3, tr.61", f"|eL| = {abs(eL):g} ≤ {limL:.1f}: {_ok(okL)}", abs(eL))
    return {"limit_B": limB, "limit_L": limL, "ok_B": okB, "ok_L": okL,
            "buoc": steps, "canh_bao": [], "ket_luan": _ok(okB and okL)}


# ---------------------------------------------------------------------------
# Tra bảng
# ---------------------------------------------------------------------------
def bearing_factors(phi):
    """(Nc, Nq, Nγ, cảnh báo) theo Bảng 17 (tr.52), Φf 0–45°; Φf lẻ: nội suy tuyến tính (⚠)."""
    if phi < 0 or phi > 45:
        raise ValueError(f"Φf = {phi} ngoài Bảng 17 (0–45°)")
    warn = []
    lo = int(math.floor(phi))
    if lo == phi:
        return (*BEARING_FACTORS[lo], warn)
    hi = lo + 1
    warn.append(f"Φf = {phi:g}° không có trong Bảng 17: nội suy tuyến tính giữa {lo}° và {hi}° "
                "(bản in không nêu cách nội suy).")
    vals = tuple(_lerp(phi, lo, hi, a, b) for a, b in zip(BEARING_FACTORS[lo], BEARING_FACTORS[hi]))
    return (*vals, warn)


def water_factors(Dw, Df, B):
    """(Cwq, Cwγ, cảnh báo) theo Bảng 18 (tr.53). Dw (mm) đo từ mặt đất; None = không có nước ngầm.

    Giữa các mốc 0 / Df / 1,5B + Df: nội suy tuyến tính (⚠ bản in không nêu).
    """
    warn = []
    if Dw is None:
        return 1.0, 1.0, warn
    deep = 1.5 * B + Df
    if Dw <= 0:
        if Dw < 0:
            warn.append("Dw < 0 (nước trên mặt đất): lấy như Dw = 0 theo Bảng 18.")
        return 0.5, 0.5, warn
    if Dw >= deep:
        return 1.0, 1.0, warn
    if Dw <= Df:
        cwq = _lerp(Dw, 0.0, Df, 0.5, 1.0)
        cwg = 0.5
    else:
        cwq = 1.0
        cwg = _lerp(Dw, Df, deep, 0.5, 1.0)
    if Dw != Df:
        warn.append(f"Dw = {Dw:g} mm nằm giữa các mốc Bảng 18 (0; Df = {Df:g}; 1,5B + Df = {deep:g}): "
                    "nội suy tuyến tính — bản in không nêu, kỹ sư kiểm.")
    return cwq, cwg, warn


def shape_factors(phi, B, L, Nc, Nq):
    """(sc, sγ, sq) theo Bảng 19 (tr.53); B ≤ L (dùng B', L')."""
    r = B / L
    if phi == 0:
        return 1 + B / (5 * L), 1.0, 1.0
    return 1 + r * (Nq / Nc), 1 - 0.4 * r, 1 + r * math.tan(math.radians(phi))


def depth_factor(phi, Df, B):
    """(dq, cảnh báo) theo Bảng 20 (tr.53). Nội suy tuyến tính theo Φf (bản in cho phép) và Df/B (⚠).

    Ngoài phạm vi bảng (Φf < 32 hoặc > 42, Df/B < 1 hoặc > 8): lấy dq = 1,0 (an toàn), có cảnh báo.
    """
    warn = []
    ratio = Df / B
    if not (32 <= phi <= 42) or not (1 <= ratio <= 8):
        warn.append(f"Φf = {phi:g}°, Df/B = {ratio:.2f} ngoài Bảng 20 (Φf 32–42°, Df/B 1–8): lấy dq = 1,0.")
        return 1.0, warn
    ks = sorted(DQ_TABLE[32])

    def at(row):
        for a, b in zip(ks, ks[1:]):
            if a <= ratio <= b:
                return _lerp(ratio, a, b, row[a], row[b])
        return row[ks[-1]]

    phis = sorted(DQ_TABLE)
    for a, b in zip(phis, phis[1:]):
        if a <= phi <= b:
            dq = _lerp(phi, a, b, at(DQ_TABLE[a]), at(DQ_TABLE[b]))
            break
    if ratio not in ks:
        warn.append(f"Df/B = {ratio:.2f} không trùng cột Bảng 20: nội suy tuyến tính theo Df/B (bản in chỉ "
                    "nêu nội suy theo góc ma sát).")
    if phi not in phis:
        warn.append("Bảng 20: nội suy theo Φf (bản in ghi \"Bảng 19\", LOI-IN mục 13).")
    return dq, warn


def load_inclination_n(B, L, theta_deg):
    """n theo pt (36), tr.51. θ = 0 → n = (2 + L/B)/(1 + L/B). ⚠ bản in không nêu mốc đo θ."""
    t = math.radians(theta_deg)
    return ((2 + L / B) / (1 + L / B)) * math.cos(t) ** 2 + ((2 + B / L) / (1 + B / L)) * math.sin(t) ** 2


def inclination_factors(phi, c, H, V, B, L, Nc, Nq, theta_deg=0.0):
    """(ic, iq, iγ, n, ghi chú) theo pt (32)–(36), tr.51. H, V không hệ số (N); c MPa; B, L mm."""
    n = load_inclination_n(B, L, theta_deg)
    if H == 0:
        return 1.0, 1.0, 1.0, n, []
    if phi == 0:
        ic = 1 - n * H / (c * B * L * Nc)                                   # pt (32)
        return ic, 1.0, 1.0, n, ["Φf = 0: cot Φf → ∞ nên iq = iγ = 1 (pt 34–35); Nq = 1, Nγ = 0."]
    cot = 1 / math.tan(math.radians(phi))
    base = 1 - H / (V + c * B * L * cot)
    if base <= 0:
        raise ValueError("pt (34): H ≥ V + c·B·L·cot Φf — móng trượt, không tính được iq")
    iq = base ** n                                                          # pt (34)
    ig = base ** (n + 1)                                                    # pt (35)
    ic = iq - (1 - iq) / (Nq - 1)                                           # pt (33)
    return ic, iq, ig, n, [W_P33]


def beta_z(L_over_B=None, rigid=False, circle=False):
    """(βz, cảnh báo) theo Bảng 13 (tr.42). L/B 1–10; giữa các hàng nội suy tuyến tính (⚠)."""
    col = 1 if rigid else 0
    if circle:
        return BETA_Z_CIRCLE[col], []
    r = L_over_B
    if r < 1 or r > 10:
        raise ValueError(f"L/B = {r:g} ngoài Bảng 13 (1–10)")
    ks = sorted(BETA_Z)
    if r in BETA_Z:
        return BETA_Z[r][col], []
    for a, b in zip(ks, ks[1:]):
        if a < r < b:
            return (_lerp(r, a, b, BETA_Z[a][col], BETA_Z[b][col]),
                    [f"L/B = {r:.2f} không trùng hàng Bảng 13: nội suy tuyến tính (bản in không nêu)."])


# ---------------------------------------------------------------------------
# Sức kháng nén nền đất — pt (27)–(38)
# ---------------------------------------------------------------------------
def bearing_resistance(B, L, Df, c=0.0, phi=0.0, rho=1900.0, rho_below=None, Dw=None,
                       eB=0.0, eL=0.0, H=0.0, V=None, theta_deg=0.0, use_dq=False,
                       local_shear=False, method=None, Vu=None, g=G, term3_print=False):
    """qn, qR của móng nông trên nền đất theo pt (27)–(36), tr.50–51, Bảng 17–20.

    B, L, Df, Dw (mm); c (MPa, không thoát nước cho đất dính); phi Φf (độ);
    rho, rho_below: khối lượng riêng đất trên/dưới đáy móng (kg/m³) cho số hạng 2 và 3;
    H, V: tải ngang/đứng KHÔNG hệ số (N) cho hệ số nghiêng; Vu: tải đứng CÓ hệ số (N) để kiểm.
    use_dq: chỉ True khi đất phía trên cao độ chịu lực rắn chắc như lớp dưới (Bảng 20, tr.53).
    local_shear: cắt cục bộ / chọc thủng → c* = 0,67c, φ* = atan(0,67·tanΦf) (pt 37–38, tr.54).
    method: khóa φb của Bảng 8; mặc định "clay" nếu Φf = 0, "meyerhof" nếu Φf > 0 (⚠ chọn lại).
    term3_print: True → nhân số hạng 3 với Cwq như bản in (mặc định dùng Cwγ, xem LOI-IN).
    """
    steps, warn = [], [W_NOTE]
    rho_below = rho if rho_below is None else rho_below
    ed = effective_dims(B, L, eB, eL)
    steps += ed["buoc"]
    warn += ed["canh_bao"]
    Bp, Lp, A = ed["B_eff"], ed["L_eff"], ed["A_eff"]
    _step(steps, "6.3.1.1, tr.50", "dùng B', L' thay B, L trong mọi pt, Bảng về sức kháng")

    if local_shear:
        c = _step(steps, "pt 37, tr.54", f"c* = 0,67·c = 0,67×{c:g} (MPa)", LOCAL_SHEAR * c)
        phi = _step(steps, "pt 38, tr.54", f"φ* = atan(0,67·tan {phi:g}°) (độ)",
                    math.degrees(math.atan(LOCAL_SHEAR * math.tan(math.radians(phi)))))

    Nc, Nq, Ng, w = bearing_factors(phi)
    warn += w
    _step(steps, "Bảng 17, tr.52", f"Φf = {phi:.2f}°: Nc = {Nc:.3f}, Nq = {Nq:.3f}, Nγ = {Ng:.3f}", (Nc, Nq, Ng))

    sc, sg, sq = shape_factors(phi, Bp, Lp, Nc, Nq)
    form = "sc = 1 + B/(5L); sγ = sq = 1,0" if phi == 0 else \
        "sc = 1 + (B/L)(Nq/Nc); sγ = 1 − 0,4(B/L); sq = 1 + (B/L)tanΦf"
    _step(steps, "Bảng 19, tr.53", f"{form} → sc = {sc:.4f}, sγ = {sg:.4f}, sq = {sq:.4f}", (sc, sg, sq))

    if use_dq:
        dq, w = depth_factor(phi, Df, Bp)
        warn += w
        _step(steps, "Bảng 20, tr.53", f"Φf = {phi:.2f}°, Df/B' = {Df / Bp:.3f} → dq = {dq:.4f}", dq)
    else:
        dq = 1.0
        _step(steps, "Bảng 20, tr.53", "dq = 1,0 (không xác nhận đất phía trên rắn chắc như lớp dưới)", dq)

    Vn = V if V is not None else 0.0
    if H and V is None and phi > 0:
        raise ValueError("Có H thì phải nhập V không hệ số để tính iq, iγ (pt 34–35)")
    ic, iq, ig, n, w = inclination_factors(phi, c, H, Vn, Bp, Lp, Nc, Nq, theta_deg)
    if H:
        warn += w
        warn.append("pt (36): bản in không nêu mốc đo θ; ở đây θ = 0 ứng với n = (2 + L/B)/(1 + L/B).")
        _step(steps, "pt 36, tr.51", f"n = [(2 + L/B)/(1 + L/B)]cos²θ + [(2 + B/L)/(1 + B/L)]sin²θ, θ = {theta_deg:g}°", n)
        lbl = "pt 32, tr.51" if phi == 0 else "pt 33–35, tr.51"
        _step(steps, lbl, f"H = {H:g} N, V = {Vn:g} N → ic = {ic:.4f}, iq = {iq:.4f}, iγ = {ig:.4f}", (ic, iq, ig))
    else:
        _step(steps, "pt 32–35, tr.51", "H = 0 → ic = iq = iγ = 1", (1.0, 1.0, 1.0))

    Ncm = _step(steps, "pt 29, tr.51", f"Ncm = Nc·sc·ic = {Nc:.3f}×{sc:.4f}×{ic:.4f}", Nc * sc * ic)
    Nqm = _step(steps, "pt 30, tr.51", f"Nqm = Nq·sq·dq·iq = {Nq:.3f}×{sq:.4f}×{dq:.4f}×{iq:.4f}", Nq * sq * dq * iq)
    Ngm = _step(steps, "pt 31, tr.51", f"Nγm = Nγ·sγ·iγ = {Ng:.3f}×{sg:.4f}×{ig:.4f}", Ng * sg * ig)

    cwq, cwg, w = water_factors(Dw, Df, Bp)
    warn += w
    _step(steps, "Bảng 18, tr.53", f"Dw = {'không có' if Dw is None else f'{Dw:g} mm'} → Cwq = {cwq:.3f}, Cwγ = {cwg:.3f}",
          (cwq, cwg))
    c3 = cwq if term3_print else cwg
    warn.append(W_CWG if not term3_print else "Số hạng 3 pt (28) dùng Cwq đúng như bản in (term3_print).")

    t1 = c * Ncm
    t2 = g * rho * Df * Nqm * cwq * 1e-9
    t3 = 0.5 * g * rho_below * Bp * Ngm * c3 * 1e-9
    qn = _step(steps, "pt 28, tr.51",
               f"qn = c·Ncm + g·ρ·Df·Nqm·Cwq·10⁻⁹ + 0,5·g·ρ·B'·Nγm·{'Cwq' if term3_print else 'Cwγ'}·10⁻⁹"
               f" = {t1:.4f} + {t2:.4f} + {t3:.4f} (MPa)", t1 + t2 + t3)

    if method is None:
        method = "clay" if phi == 0 else "meyerhof"
        warn.append(f"φb lấy mặc định theo khóa '{method}' của Bảng 8 — chọn lại theo phương pháp xác định thông số đất.")
    phib, desc = phi_bearing(method)
    _step(steps, "Bảng 8, tr.32", f"φb = {phib:.2f} ({desc})", phib)
    qR = _step(steps, "pt 27, tr.50", f"qR = φb·qn = {phib:.2f}×{qn:.4f} (MPa)", phib * qn)

    res = {"B_eff": Bp, "L_eff": Lp, "A_eff": A, "Nc": Nc, "Nq": Nq, "Ngamma": Ng,
           "sc": sc, "sgamma": sg, "sq": sq, "dq": dq, "ic": ic, "iq": iq, "igamma": ig, "n": n,
           "Ncm": Ncm, "Nqm": Nqm, "Ngm": Ngm, "Cwq": cwq, "Cwg": cwg, "phi_used": phi, "c_used": c,
           "qn": qn, "phi_b": phib, "qR": qR, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    _demand(res, Vu, A)
    return res


def _demand(res, Vu, A):
    if Vu is None:
        return
    steps = res["buoc"]
    qu = _step(steps, "6.1.4, tr.39", f"q = Vu/A' = {Vu:g}/{A:.0f} (MPa), phân bố đều trên nền đất", Vu / A)
    ok = qu <= res["qR"] + 1e-12
    _step(steps, "pt 27, tr.50", f"q = {qu:.4f} ≤ qR = {res['qR']:.4f} MPa: {_ok(ok)}", ok)
    res["q_u"] = qu
    res["ket_luan"] = _ok(ok)


def bearing_semi_empirical(B, L, Df, value, test="spt", Dw=None, eB=0.0, eL=0.0, method="meyerhof", Vu=None):
    """qn bán thực nghiệm cho đất rời: SPT pt (48) tr.59 hoặc CPT pt (49) tr.60.

    test="spt": value = N̄160 trung bình từ đáy móng tới 1,5B dưới đáy (búa/300 mm).
    test="cpt": value = q̄c trung bình trong chiều sâu B dưới đáy (MPa).
    """
    steps, warn = [], [W_NOTE]
    ed = effective_dims(B, L, eB, eL)
    steps += ed["buoc"]
    warn += ed["canh_bao"]
    Bp, A = ed["B_eff"], ed["A_eff"]
    cwq, cwg, w = water_factors(Dw, Df, Bp)
    warn += w
    _step(steps, "Bảng 18, tr.53", f"Cwq = {cwq:.3f}, Cwγ = {cwg:.3f}", (cwq, cwg))
    if test == "spt":
        k, lbl, sym = K_SPT, "pt 48, tr.59", "3,2×10⁻⁵·N̄160"
        warn.append(W_P48)
    elif test == "cpt":
        k, lbl, sym = K_CPT, "pt 49, tr.60", "8,2×10⁻⁵·q̄c"
    else:
        raise ValueError("test phải là 'spt' hoặc 'cpt'")
    qn = _step(steps, lbl, f"qn = {sym}·B'·(Cwq·Df/B' + Cwγ) = {k:g}×{value:g}×{Bp:g}×({cwq:.3f}×{Df:g}/{Bp:g} + {cwg:.3f})",
               k * value * Bp * (cwq * Df / Bp + cwg))
    phib, desc = phi_bearing(method)
    _step(steps, "Bảng 8, tr.32", f"φb = {phib:.2f} ({desc})", phib)
    qR = _step(steps, "pt 27, tr.50", f"qR = φb·qn = {phib:.2f}×{qn:.4f}", phib * qn)
    res = {"B_eff": Bp, "A_eff": A, "Cwq": cwq, "Cwg": cwg, "qn": qn, "phi_b": phib, "qR": qR,
           "buoc": steps, "canh_bao": warn, "ket_luan": None}
    _demand(res, Vu, A)
    return res


# ---------------------------------------------------------------------------
# Trượt — pt (50), (51), tr.61–62
# ---------------------------------------------------------------------------
def sliding_resistance(V, Hu, soil="sand", phi_f=None, precast=False, Su=None, A_eff=None,
                       pad=False, sigma_v=None, Rep=0.0, case=None):
    """RR = φτ·Rτ + φep·Rep (pt 50) ≥ Hu.

    V: tổng hợp lực đứng (N) — người dùng chọn tổ hợp bất lợi; Hu: lực ngang có hệ số (N).
    soil="sand": Rτ = V·tanδ, tanδ = tanφf (đổ tại chỗ) hoặc 0,8·tanφf (lắp ghép) (pt 51).
    soil="clay": Rτ = Su·A'; nếu pad (lớp đệm hạt đầm chặt ≥ 150 mm): min(Su; 0,5·σ'v)·A' (tr.62, Hình 14).
    case: khóa φτ Bảng 8; mặc định theo soil/precast.
    """
    steps, warn = [], [W_NOTE]
    if soil == "sand":
        if phi_f is None:
            raise ValueError("đất rời cần phi_f (độ)")
        t = math.tan(math.radians(phi_f))
        tand = _step(steps, "pt 51, tr.61",
                     f"tanδ = {'0,8·' if precast else ''}tan {phi_f:g}°", 0.8 * t if precast else t)
        Rt = _step(steps, "pt 51, tr.61", f"Rτ = V·tanδ = {V:g}×{tand:.4f} (N)", V * tand)
        case = case or ("precast_sand" if precast else "cip_sand")
    elif soil == "clay":
        if Su is None or A_eff is None:
            raise ValueError("đất sét cần Su (MPa) và A_eff (mm²)")
        if pad:
            sv = sigma_v if sigma_v is not None else V / A_eff
            if sigma_v is None:
                warn.append("σ'v lấy = V/A' (ứng suất pháp đều) — bản in minh họa phân bố hình thang (Hình 14).")
            qs = _step(steps, "6.3.4 tr.62, Hình 14", f"qs = min(Su; 0,5·σ'v) = min({Su:g}; 0,5×{sv:.4f}) (MPa)",
                       min(Su, 0.5 * sv))
        else:
            qs = _step(steps, "6.3.4 tr.62", f"qs = Su = {Su:g} MPa (không có lớp đệm hạt ≥ 150 mm)", Su)
        Rt = _step(steps, "6.3.4 tr.62", f"Rτ = qs·A' = {qs:.4f}×{A_eff:.0f} (N)", qs * A_eff)
        warn.append("Sét: Rτ = qs·A' là cách hiểu (bản in nói \"lực dính của đất\"); xét khe co ngót móng–đất.")
        case = case or "clay"
    else:
        raise ValueError("soil phải là 'sand' hoặc 'clay'")
    phit, desc = phi_sliding(case)
    _step(steps, "Bảng 8, tr.32", f"φτ = {phit:.2f} ({desc}); φep = {PHI_EP:.2f}", (phit, PHI_EP))
    RR = _step(steps, "pt 50, tr.61", f"RR = φτ·Rτ + φep·Rep = {phit:.2f}×{Rt:.0f} + {PHI_EP:.2f}×{Rep:g} (N)",
               phit * Rt + PHI_EP * Rep)
    ok = Hu <= RR + 1e-9
    _step(steps, "pt 50, tr.61", f"Hu = {Hu:g} ≤ RR = {RR:.0f} N: {_ok(ok)}", ok)
    if Rep:
        warn.append("Có Rep: phải kiểm phá hoại khối đất phía trước móng (6.3.4, tr.61).")
    return {"R_tau": Rt, "phi_tau": phit, "RR": RR, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(ok)}


# ---------------------------------------------------------------------------
# Lún — pt (9)–(26), tr.40–48
# ---------------------------------------------------------------------------
def elastic_settlement(q0, B, L, Es, nu, rigid=False, circle=False, eB=0.0, eL=0.0, S_allow=None):
    """Lún đàn hồi đất rời — bán không gian, pt (10) tr.42: Se = q0(1 − ν²)√A' / (Es·βz).

    q0 MPa (tải Sử dụng I, 6.2.3); Es MPa ở độ sâu ~1/2–2/3B dưới đáy; circle: B = đường kính.
    """
    steps, warn = [], [W_NOTE]
    if circle:
        A = _step(steps, "pt 10, tr.42", f"A' = π·D²/4 = π×{B:g}²/4 (mm²)", math.pi * B * B / 4)
        bz, w = beta_z(circle=True, rigid=rigid)
        _step(steps, "Bảng 13, tr.42", f"hình tròn, {'cứng' if rigid else 'mềm'}: βz = {bz:.3f}", bz)
    else:
        ed = effective_dims(B, L, eB, eL)
        steps += ed["buoc"]
        warn += ed["canh_bao"]
        A = ed["A_eff"]
        r = ed["L_eff"] / ed["B_eff"]
        bz, w = beta_z(r, rigid=rigid)
        _step(steps, "Bảng 13, tr.42", f"L'/B' = {r:.3f}, {'cứng' if rigid else 'mềm'}: βz = {bz:.4f}", bz)
    warn += w
    Se = _step(steps, "pt 10, tr.42", f"Se = q0(1 − ν²)√A'/(Es·βz) = {q0:g}×(1 − {nu:g}²)×√{A:.0f}/({Es:g}×{bz:.4f}) (mm)",
               q0 * (1 - nu * nu) * math.sqrt(A) / (Es * bz))
    res = {"A_eff": A, "beta_z": bz, "Se": Se, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    _settle_check(res, Se, S_allow)
    return res


def hough_settlement(layers, S_allow=None):
    """Lún Hough đất rời, pt (11)–(12) tr.42: Se = Σ Hc·(1/C')·log[(σ'0 + Δσv)/σ'0].

    layers: list dict(Hc mm, C_prime (Hình 5, N1 = N160, nhập tay), sigma0 MPa, dsigma MPa).
    """
    steps, warn = [], [W_NOTE, "C' đọc từ Hình 5 (tr.43) theo N160 — hình không số hóa, nhập tay."]
    total = 0.0
    for i, ly in enumerate(layers, 1):
        dH = ly["Hc"] / ly["C_prime"] * math.log10((ly["sigma0"] + ly["dsigma"]) / ly["sigma0"])
        _step(steps, "pt 12, tr.42", f"lớp {i}: ΔH = {ly['Hc']:g}×(1/{ly['C_prime']:g})×log(({ly['sigma0']:g} + "
              f"{ly['dsigma']:g})/{ly['sigma0']:g}) (mm)", dH)
        total += dH
    _step(steps, "pt 11, tr.42", "Se = Σ ΔHi (mm)", total)
    res = {"Se": total, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    _settle_check(res, total, S_allow)
    return res


def consolidation_settlement(Hc, sigma0, sigmaf, sigmap, e0=None, Cc=None, Cr=None,
                             Cc_eps=None, Cr_eps=None, sigma_pc=None, mu_c=1.0):
    """Lún cố kết sơ cấp đất dính, tr.44–45.

    Theo e (e0, Cc, Cr): pt (13) quá cố kết, (14) cố kết thường, (15) chưa cố kết.
    Theo ứng biến (Cc_eps, Cr_eps): pt (16)–(18) — ⚠ dùng dạng đã bổ sung Ccε và log (LOI-IN mục 9).
    σ (MPa) tại giữa lớp; sigma_pc cho đất chưa cố kết. mu_c: pt (19) tr.45, đọc từ Hình 8 (mặc định 1).
    """
    steps, warn = [], [W_NOTE]
    by_e = Cc is not None
    if not by_e and Cc_eps is None:
        raise ValueError("cần (e0, Cc[, Cr]) hoặc (Cc_eps[, Cr_eps])")
    if by_e and e0 is None:
        raise ValueError("phương pháp theo e cần e0")
    lg = math.log10
    tol = 1e-9 * max(sigma0, 1e-12)
    if sigmap > sigma0 + tol:
        state = "quá cố kết"
        Cr_ = Cr if by_e else Cr_eps
        if Cr_ is None:
            raise ValueError("đất quá cố kết cần Cr (hoặc Cr_eps)")
        Cc_ = Cc if by_e else Cc_eps
        if sigmaf <= sigmap:
            warn.append("σ'f ≤ σ'p: ngoài phạm vi pt (13)/(16); chỉ tính nhánh nén lại Cr·log(σ'f/σ'0) — cách hiểu.")
            body = Cr_ * lg(sigmaf / sigma0)
            expr = f"Cr·log(σ'f/σ'0) = {Cr_:g}×log({sigmaf:g}/{sigma0:g})"
        else:
            body = Cr_ * lg(sigmap / sigma0) + Cc_ * lg(sigmaf / sigmap)
            expr = f"Cr·log(σ'p/σ'0) + Cc·log(σ'f/σ'p) = {Cr_:g}×log({sigmap:g}/{sigma0:g}) + {Cc_:g}×log({sigmaf:g}/{sigmap:g})"
        lbl = "pt 13, tr.44" if by_e else "pt 16, tr.44"
    elif sigmap < sigma0 - tol:
        state = "chưa cố kết"
        if sigma_pc is None:
            raise ValueError("đất chưa cố kết cần sigma_pc (σ'pc, MPa) — pt (15)/(18)")
        Cc_ = Cc if by_e else Cc_eps
        body = Cc_ * lg(sigmaf / sigma_pc)
        expr = f"Cc·log(σ'f/σ'pc) = {Cc_:g}×log({sigmaf:g}/{sigma_pc:g})"
        lbl = "pt 15, tr.44" if by_e else "pt 18, tr.44"
    else:
        state = "cố kết thường"
        Cc_ = Cc if by_e else Cc_eps
        body = Cc_ * lg(sigmaf / sigmap)
        expr = f"Cc·log(σ'f/σ'p) = {Cc_:g}×log({sigmaf:g}/{sigmap:g})"
        lbl = "pt 14, tr.44" if by_e else "pt 17, tr.44"
    if by_e:
        factor = Hc / (1 + e0)
        Sc1 = _step(steps, lbl, f"{state}: Sc = [Hc/(1 + e0)]·[{expr}] = {factor:.2f}×{body:.5f} (mm)", factor * body)
    else:
        warn.append(W_P1618)
        Sc1 = _step(steps, lbl, f"{state}: Sc = Hc·[{expr.replace('Cr', 'Crε').replace('Cc', 'Ccε')}]"
                    f" = {Hc:g}×{body:.5f} (mm)", Hc * body)
    Sc = Sc1
    if mu_c != 1.0:
        Sc = _step(steps, "pt 19, tr.45", f"Sc(3-D) = µc·Sc(1-D) = {mu_c:g}×{Sc1:.2f} (µc theo Hình 8, nhập tay)",
                   mu_c * Sc1)
    return {"state": state, "Sc_1D": Sc1, "Sc": Sc, "buoc": steps, "canh_bao": warn, "ket_luan": None}


def consolidation_time(T, Hd, cv):
    """t = T·Hd²/cv (pt 20, tr.46): T theo Hình 9 (nhập tay), Hd mm, cv mm²/năm → năm."""
    steps = []
    t = _step(steps, "pt 20, tr.46", f"t = T·Hd²/cv = {T:g}×{Hd:g}²/{cv:g} (năm)", T * Hd * Hd / cv)
    return {"t": t, "buoc": steps, "canh_bao": ["T đọc từ Hình 9 (tr.47) — nhập tay."], "ket_luan": None}


def secondary_settlement(Hc, t1, t2, c_alpha=None, e0=None, c_alpha_eps=None):
    """Lún thứ cấp: pt (21) Ss = [cα/(1 + e0)]·Hc·log(t2/t1); pt (22) Ss = cαε·Hc·log(t2/t1), tr.46.

    t1 = thời điểm đạt 90% lún cố kết sơ cấp (năm), t2 = tuổi thọ kết cấu (năm).
    """
    steps = []
    if c_alpha is not None:
        if e0 is None:
            raise ValueError("pt (21) cần e0")
        Ss = _step(steps, "pt 21, tr.46", f"Ss = [cα/(1 + e0)]·Hc·log(t2/t1) = [{c_alpha:g}/(1 + {e0:g})]×{Hc:g}×log({t2:g}/{t1:g}) (mm)",
                   c_alpha / (1 + e0) * Hc * math.log10(t2 / t1))
    elif c_alpha_eps is not None:
        Ss = _step(steps, "pt 22, tr.46", f"Ss = cαε·Hc·log(t2/t1) = {c_alpha_eps:g}×{Hc:g}×log({t2:g}/{t1:g}) (mm)",
                   c_alpha_eps * Hc * math.log10(t2 / t1))
    else:
        raise ValueError("cần c_alpha + e0 hoặc c_alpha_eps")
    return {"Ss": Ss, "buoc": steps, "canh_bao": [W_NOTE], "ket_luan": None}


def rock_settlement(q0, B, Em, nu, L=None, circle=False, S_allow=None):
    """Lún đàn hồi móng trên đá vỡ/khe nối, tr.47, βz cột CỨNG Bảng 13.

    Tròn/vuông (L None hoặc L = B, hoặc circle): ρ = q0(1 − ν²)·r·Ip/Em, Ip = √π/βz (pt 23–24), r = B/2.
    Chữ nhật: ρ = q0(1 − ν²)·B·Ip/Em, Ip = (L/B)^½/βz (pt 25–26).
    """
    steps, warn = [], [W_NOTE]
    square = circle or L is None or L == B
    if square:
        bz, _ = beta_z(1, rigid=True, circle=circle)
        _step(steps, "Bảng 13, tr.42", f"{'tròn' if circle else 'vuông'}, cột cứng: βz = {bz:.2f}", bz)
        Ip = _step(steps, "pt 24, tr.47", f"Ip = √π/βz = √π/{bz:.2f}", math.sqrt(math.pi) / bz)
        r = B / 2
        rho = _step(steps, "pt 23, tr.47", f"ρ = q0(1 − ν²)·r·Ip/Em = {q0:g}×(1 − {nu:g}²)×{r:g}×{Ip:.4f}/{Em:g} (mm)",
                    q0 * (1 - nu * nu) * r * Ip / Em)
        warn.append(W_P23)
    else:
        Bs, Ls = min(B, L), max(B, L)
        bz, w = beta_z(Ls / Bs, rigid=True)
        warn += w
        _step(steps, "Bảng 13, tr.42", f"L/B = {Ls / Bs:.3f}, cột cứng: βz = {bz:.4f}", bz)
        Ip = _step(steps, "pt 26, tr.47", f"Ip = (L/B)^½/βz = ({Ls / Bs:.3f})^½/{bz:.4f}", math.sqrt(Ls / Bs) / bz)
        rho = _step(steps, "pt 25, tr.47", f"ρ = q0(1 − ν²)·B·Ip/Em = {q0:g}×(1 − {nu:g}²)×{Bs:g}×{Ip:.4f}/{Em:g} (mm)",
                    q0 * (1 - nu * nu) * Bs * Ip / Em)
    res = {"beta_z": bz, "Ip": Ip, "rho": rho, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    _settle_check(res, rho, S_allow)
    return res


def total_settlement(Se=0.0, Sc=0.0, Ss=0.0, S_allow=None):
    """St = Se + Sc + Ss (pt 9, tr.40), mm."""
    steps = []
    St = _step(steps, "pt 9, tr.40", f"St = Se + Sc + Ss = {Se:.2f} + {Sc:.2f} + {Ss:.2f} (mm)", Se + Sc + Ss)
    res = {"St": St, "buoc": steps, "canh_bao": [W_NOTE], "ket_luan": None}
    _settle_check(res, St, S_allow)
    return res


def _settle_check(res, S, S_allow):
    if S_allow is None:
        res["canh_bao"].append("Chưa so lún cho phép: tiêu chuẩn chuyển vị theo Điều 5.2.1 (6.2.2, tr.40) — nhập S_allow.")
        return
    ok = S <= S_allow + 1e-12
    _step(res["buoc"], "6.2.2, tr.40", f"S = {S:.2f} ≤ S_cho_phép = {S_allow:g} mm: {_ok(ok)}", ok)
    res["ket_luan"] = _ok(ok)
