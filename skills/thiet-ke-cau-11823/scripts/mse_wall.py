"""Tường chắn đất có cốt (MSE) — TCVN 11823-11:2017, Điều 10 (tr.29–69).

Nguồn (chỉ dùng file tham chiếu; đã soi lại ảnh tr.31, 36, 39, 42, 53):
  - references/phan-11-tuong-mse.md — 10.2.1 chiều dài cốt ≥ 0,7H (tr.31); 10.2.2 độ chôn (tr.31–32);
    10.5 ổn định ngoài (tr.35–37, Hình 6); 10.6 ổn định trong: pt (7)–(16), Hình 7, 9, 10a/b, 11,
    Bảng 2–4 (tr.37–55); 10.7 động đất pt (18)–(31) (tr.56–61); 10.10.2 heq ≥ 600 mm (tr.65).
  - references/phan-11-mo-tru.md — Bảng 1 nhóm 2 (tr.14–15) φ; 5.8 (tr.16) φ TTGH đặc biệt;
    5.1 (tr.11) tuổi thọ tường vĩnh cửu ≥ 100 năm.
  - references/phan-3-ap-luc-dat-va-khac.md — 10.5.8 (tr.66–67): Pa = 0,5·ka·γs·g·h²·10⁻⁹ tại h/3,
    γp nội tại theo EV, η = 1; pt 25–26 ka.
  - references/LOI-IN.md — mục phan-11-mo-tru (3, 5, 6) và phan-11-tuong-mse (1–9).
  - Tái dùng (không viết lại): earth_pressure.ka_coulomb, heq_ls, mse_seismic (pt 18–24);
    wall_stability.combine_loads, eccentricity, bearing, sliding, COMBOS, GP_MAX (Bảng 4 Phần 3);
    các hàm này gọi tiếp footing.eccentricity_check / bearing_resistance / sliding_resistance.

Đơn vị nội bộ: N, mm, MPa; ρ kg/m³; g m/s²; góc độ. Lực trên 1 mm dài tường: N/mm (= kN/m).

Phạm vi: mặt đất sau tường NẰM NGANG (β = 0), mặt tường đứng (xiên < 10°), cốt chiều dài đều.
  - Kích thước: L ≥ 0,7H; độ chôn tối thiểu; Sv ≤ 810 mm (mặt mềm 600 mm); Le ≥ 900 mm.
  - Ổn định ngoài (khối cốt = khối cứng rộng L): EV = γr·H·L; EH = 0,5·kaf·γf·H² tại H/3; ES/LS ngang
    tại H/2; tổ hợp Cường độ Ia (γ min EV, LS đứng = 0 — Hình 6) và Ib (γ max) → lệch tâm, ép nền
    (φb = 0,65), trượt (φτ = 1,0, góc ma sát theo 10.5.3).
  - Ổn định trong từng lớp: σv, kr/ka (Hình 9), σH = γP(σv·kr) pt 7, Tmax = σH·Sv pt 8, mặt phá hoại
    Hình 10a (cốt thép) / Rankine Hình 10b (cốt địa kỹ thuật), Le, F* (Hình 11), α (Bảng 2), kéo
    tuột pt 9, đứt cốt pt 10 với Tal pt 13 (thép, trừ ăn mòn pt 12) hoặc pt 14–15 + Bảng 4
    (địa kỹ thuật); liên kết To = Tmax pt 11, Tac pt 16 (địa kỹ thuật, khi có CR_cr).
  - Động đất (khi nhập A): ngoài — tĩnh + P_IR + 0,5·P_AE (pt 18–20, Hình 15); trong — Tmd pt 25/26,
    Ttotal pt 27, Le pt 31 (0,8F*), đứt cốt thép φ 5.8, địa kỹ thuật pt 28–30.
KHÔNG có: đất đắp dốc β ≠ 0 (Hình 8, Hình 10a với H1, Hình 15b, pt 21–24); tải tập trung Δσv, ΔσH
(Hình 17, 18); mố trên tường MSE (10.11, pt 36–37); khớp xoay pt 17; mặt trượt Coulomb cho mặt xiên
≥ 10°; ổn định tổng thể/phức hợp (10.4.3); lún (dùng footing); trọng lượng tấm mặt (Hình 4: phải tính
khi kiểm trượt và ứng suất đáy — người dùng tự cộng); áp lực nước (10.10.3); va xe lan can (10.10.2,
pt 35); thiết kế kết cấu tấm mặt và mối nối cốt thép (cần thí nghiệm, 10.6.4.4.1).
"""
import math

import earth_pressure as ep
import wall_stability as ws

G = 9.81

# ---------------------------------------------------------------------------
# Bảng 1 (tr.15) nhóm 2 "Tường đất có cốt, tường trọng lực, tường bán trọng lực"
# ---------------------------------------------------------------------------
PHI_BEARING = 0.65          # sức kháng tựa — tường đất có cốt
PHI_SLIDING = 1.0           # trượt
PHI_TENSION = {"strip": 0.75, "grid": 0.65, "geogrid": 0.90, "geotextile": 0.90}
PHI_PULLOUT = 0.90          # sức kháng nhổ của cốt gia cường chịu kéo
# 5.8 (tr.16) — TTGH đặc biệt
PHI_BEARING_EXT = 0.9
PHI_SLIDING_EXT = 1.0
PHI_TENSION_EXT = {"strip": 1.0, "grid": 0.85, "geogrid": 1.20, "geotextile": 1.20}
PHI_PULLOUT_EXT = 1.20

REINF = ("strip", "grid", "geogrid", "geotextile")
STEEL = ("strip", "grid")
REINF_NAME = {"strip": "dải thép", "grid": "lưới thép (lưới thanh/lưới sợi hàn)",
              "geogrid": "lưới địa kỹ thuật (geogrid)", "geotextile": "vải địa kỹ thuật (geotextile)"}

# Hình 9 (tr.41): kr/ka tại Z = 0 và từ Z = 6000 mm trở xuống
KR_KA = {"geogrid": (1.0, 1.0), "geotextile": (1.0, 1.0), "strip": (1.7, 1.2), "grid": (2.5, 1.2)}
Z_REF = 6000.0
# Bảng 2 (tr.44): α
ALPHA = {"strip": 1.0, "grid": 1.0, "geogrid": 0.8, "geotextile": 0.6}
C_SHAPE = 2.0               # pt 9: C = 2 cho dải, lưới, tấm
CU_DEFAULT = 4.0            # tr.44: dải có gờ, chưa rõ Cu
LE_MIN = 900.0              # 10.6.3.2 (tr.43)
SV_MAX = 810.0              # 10.6.2.1 (tr.41), 10.2.3.1 (tr.32)
SV_MAX_FLEX = 600.0         # 10.2.3.2 (tr.33) mặt tường mềm
L_RATIO = 0.7               # 10.2.1 (tr.31)
PHI_R_NOTEST = 34.0         # 10.6.2 (tr.37)
PHI_R_MAX = 40.0
PHI_F_DEFAULT = 30.0        # 10.5.1 (tr.35) đất đắp sau; 10.5.3 (tr.36) φf = 30°
HEQ_MIN = 600.0             # 10.10.2 (tr.65)
# 10.6.4.2.1 (tr.49): tốc độ tổn thất mỗi mặt lộ ra, mm/năm
ZINC_RATE_2Y = 0.015
ZINC_RATE = 0.004
CARBON_RATE = 0.012
ZINC_T_MIN = 0.086          # mm, lớp mạ tối thiểu
DESIGN_LIFE_PERM = 100      # 5.1 (tr.11) tường vĩnh cửu tối thiểu 100 năm
# Bảng 4 (tr.53)
RF_DEFAULT = {"permanent": 7.0, "temporary": 3.5}
# 10.2.2 (tr.31–32) độ chôn tối thiểu (mm)
EMBED_MIN = {"slope": 600.0, "scour": 600.0, "flat": 300.0}
EMBED_TEXT = {"slope": "đất có mái dốc 4N:1Đ hoặc dốc hơn", "scour": "có khả năng xói/đào phía trước",
              "flat": "mặt đất bằng, không xói/đào", "river": "tường ven sông suối: 600 mm dưới chiều sâu xói"}

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
W_L24 = ("10.2.1 (tr.31, đã soi ảnh): bản in chỉ quy định L ≥ 70% H tính từ đỉnh bệ; KHÔNG có mức tối thiểu "
         "tuyệt đối (2,4 m của AASHTO) — module không kiểm mức này.")
W_FACE = ("Hình 4 (tr.31): bỏ qua kích thước và trọng lượng tấm mặt tường; khi kiểm trượt và ứng suất đáy "
          "bản in yêu cầu tính đến — chưa cộng (thiên an toàn cho trượt, có thể thiếu cho ép nền).")
W_HINH6 = ("Hình 6 (tr.36): F1 in hệ số k_a, chú dẫn đất đắp ghi k_af — dùng k_af (đất đắp sau) cho F1; "
           "kiểm trượt/lật chỉ tính hoạt tải phía ngoài vùng cốt (Cường độ Ia: LS đứng trên khối = 0).")
W_GP = ("pt 7 (tr.38): một hệ số γP (EV, Bảng 4 Phần 3 = 1,35) nhân cả σv·kr, kể cả phần do tải chất thêm "
        "(qs, LS) — theo bản in và 10.5.8.2 Phần 3.")
W_PO_Q = ("Hình 7 (tr.39): σv tính kéo tuột = γr·Z (không gồm q — chú dẫn \"chỉ tính cho ứng suất ngang lớn nhất, "
          "không cho lực nhổ\"); áp dụng cho cả tĩnh tải chất thêm qs (thiên an toàn).")
W_TRIB = ("Sv của mỗi lớp lấy theo chiều cao ảnh hưởng (nửa khoảng tới lớp trên/dưới; lớp trên cùng tới đỉnh, "
          "lớp dưới cùng tới đáy) — cách hiểu khi cao độ lớp không đều.")
W_RHO = ("10.5.3 (tr.36, LOI-IN mục 5): bản in \"ρ = 2/3φ_f hoặc 2/3φ_f\" in lặp; mặc định ρ = 2/3·φ nền, "
         "cách hiểu khác là 2/3·φ_r — nhập --rho-int nếu có số liệu.")
W_LOG = "Hình 11 (tr.45): F* dải có gờ tại Z = 0 = 1,2 + log Cu ≤ 2,0 — hiểu log là log₁₀."
W_RF11 = ("Bảng 4 và tr.53 (đã soi ảnh): bản in ghi \"RF_ID và RF_D phải nhỏ hơn 1,1\" — nghi thiếu chữ "
          "\"không\" (hệ số chiết giảm ≥ 1); module không kiểm điều này, hỏi lại chủ trì.")
W_RF15 = "pt 15 (tr.52, LOI-IN phan-11-tuong-mse mục 3): thừa số cuối in R_FD, đọc là RF_D."
W_PT10 = "pt 10 (tr.45, LOI-IN mục 2): T_max \"theo Phương trình 11\" — dùng T_max của pt 8."
W_PT9 = "pt 9 (tr.43): phân số bình thường L_e ≥ T_max/(φF*ασvCRc) — đã soi ảnh (LOI-IN phan-11-mo-tru mục 3 đã rút)."
W_H9GEO = ("Hình 9 (tr.41) chú dẫn: \"không áp dụng cho loại cốt gia cường dải vải địa kỹ thuật\" — kr/ka = 1,0 "
           "chỉ dùng cho lớp địa kỹ thuật phủ kín (dạng tấm).")
W_EQ_TMAX = ("pt 27 (tr.59): T_total = T_max (pt 8, đã có γP tĩnh) + T_md; γ cho T_md = 1,0 (EQ, Bảng 3 Phần 3) "
             "— cách hiểu; pt 31 in \"T_total theo Phương trình 26\" (LOI-IN mục 8).")
W_PT29 = ("pt 29 (tr.61, LOI-IN mục 7): bản in \"S_rs ≥ T_max·RF_ID·RF_D/(φR_c)\" cho thành phần động — dùng "
          "S_rt ≥ T_md·RF_ID·RF_D/(φR_c).")
W_ETA = "η = 1 cho tường MSE (10.5.8.2 Phần 3, tr.67)."


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


def _lerp(x, x0, x1, y0, y1):
    return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def _depth_lerp(z, v0, v6):
    return v6 if z >= Z_REF else _lerp(z, 0.0, Z_REF, v0, v6)


def _all(kl):
    kl = [k for k in kl if k]
    return None if not kl else ("Không đạt" if "Không đạt" in kl else "Đạt")


def _check_reinf(reinf):
    if reinf not in REINF:
        raise ValueError(f"reinf phải là một trong {REINF}")


# ---------------------------------------------------------------------------
# Tra hệ số
# ---------------------------------------------------------------------------
def kr_ka(reinf, z):
    """kr/ka theo Hình 9 (tr.41), tuyến tính từ Z = 0 tới 6000 mm, dưới đó không đổi."""
    _check_reinf(reinf)
    v0, v6 = KR_KA[reinf]
    return _depth_lerp(z, v0, v6)


def f_star(reinf, z, phi_r, t=None, St=None, Cu=None, smooth=False):
    """F* mặc định theo Hình 11 (tr.45). z (mm) = Z hoặc Zp. Trả (F*, mô tả, cảnh báo)."""
    _check_reinf(reinf)
    warn = []
    tp = math.tan(math.radians(phi_r))
    if reinf in ("geogrid", "geotextile"):
        return 0.67 * tp, f"0,67·tan φr = 0,67·tan {phi_r:g}°", warn
    if reinf == "grid":
        if not t or not St:
            raise ValueError("lưới thép cần t (chiều dày thanh ngang, mm) và St (khoảng cách thanh ngang, mm) cho F*")
        r = t / St
        return _depth_lerp(z, 20 * r, 10 * r), f"20(t/St) → 10(t/St) theo Z, t/St = {t:g}/{St:g}", warn
    if smooth:
        return 0.4, "dải thép trơn: 0,4", warn
    if Cu is None:
        Cu = CU_DEFAULT
        warn.append("Dải có gờ, chưa rõ Cu: lấy Cu = 4,0 (tr.44).")
    f0 = min(1.2 + math.log10(Cu), 2.0)
    warn.append(W_LOG)
    return _depth_lerp(z, f0, tp), f"dải có gờ: min(1,2 + log Cu; 2,0) = {f0:.3f} → tan φr = {tp:.4f} theo Z", warn


def failure_la(reinf, H, z, phi_r):
    """La (mm) — chiều dài cốt trong vùng hoạt động tại độ sâu z, đất đắp bằng (Hình 10, tr.42–43).

    Cốt không giãn (thép): 0,3H khi z ≤ H/2; 0,6(H − z) khi z > H/2.
    Cốt giãn: Rankine ψ = 45° + φr/2 → La = (H − z)·tan(45° − φr/2).
    """
    if reinf in STEEL:
        return 0.3 * H if z <= H / 2 else 0.6 * (H - z)
    return (H - z) * math.tan(math.radians(45 - phi_r / 2))


def active_zone_area(reinf, H, phi_r):
    """Diện tích vùng hoạt động (mm²/mm) dùng cho W_a (Hình 16): thép 0,225H²; giãn 0,5H²·tan(45 − φr/2)."""
    if reinf in STEEL:
        return 0.3 * H * H / 2 + 0.5 * 0.3 * H * H / 2
    return 0.5 * H * H * math.tan(math.radians(45 - phi_r / 2))


# ---------------------------------------------------------------------------
# Sức kháng kéo dài hạn của cốt
# ---------------------------------------------------------------------------
def corrosion_loss(design_life=DESIGN_LIFE_PERM, zinc_t=ZINC_T_MIN):
    """Tổn thất chiều dày thép cơ bản mỗi mặt lộ ra (mm) trong tuổi thọ — 10.6.4.2.1 (tr.49).

    Kẽm: 0,015 mm/năm trong 2 năm đầu, sau đó 0,004 mm/năm tới khi hết lớp mạ zinc_t;
    thép các bon: 0,012 mm/năm từ khi hết kẽm tới hết tuổi thọ.
    """
    if design_life <= 0 or zinc_t < 0:
        raise ValueError("design_life > 0, zinc_t ≥ 0")
    steps, warn = [], []
    if zinc_t <= 2 * ZINC_RATE_2Y:
        t_zn = zinc_t / ZINC_RATE_2Y
        expr = f"{zinc_t:g}/0,015"
    else:
        t_zn = 2 + (zinc_t - 2 * ZINC_RATE_2Y) / ZINC_RATE
        expr = f"2 + ({zinc_t:g} − 2×0,015)/0,004"
    _step(steps, "10.6.4.2.1, tr.49", f"thời gian hết lớp mạ t_zn = {expr} (năm)", t_zn)
    es = _step(steps, "10.6.4.2.1, tr.49",
               f"tổn thất thép mỗi mặt = 0,012×max({design_life:g} − {t_zn:.2f}; 0) (mm)",
               CARBON_RATE * max(design_life - t_zn, 0.0))
    if zinc_t < ZINC_T_MIN - 1e-12:
        warn.append(f"Lớp mạ {zinc_t:g} mm < tối thiểu 0,086 mm (tr.49).")
    if design_life < DESIGN_LIFE_PERM:
        warn.append(f"Tuổi thọ {design_life:g} năm < 100 năm tối thiểu của tường vĩnh cửu (5.1, tr.11).")
    warn.append("Tốc độ ăn mòn tr.49 chỉ dùng cho đất đắp KHÔNG xâm thực: pH 5–10, điện trở suất ≥ 3000 Ω·cm, "
                "clo ≤ 100 ppm, sunphat ≤ 200 ppm, hữu cơ ≤ 1 %.")
    return {"t_zn": t_zn, "Es_side": es, "buoc": steps, "canh_bao": warn, "ket_luan": None}


def steel_tal(reinf, Fy, b, En=None, D=None, n_bars=None, design_life=DESIGN_LIFE_PERM, zinc_t=ZINC_T_MIN):
    """Tal = Ac·Fy/b (pt 13, tr.52), Ac sau ăn mòn (pt 12, Hình 12).

    strip: b bề rộng dải, En chiều dày danh định; Ec = En − 2·Es (hai mặt); Ac = b·Ec.
    grid:  b bề rộng lưới, D đường kính thanh dọc, n_bars số thanh dọc; D* = D − 2·Es (tổn thất áp cho
           bán kính); Ac = n·πD*²/4.
    """
    if reinf not in STEEL:
        raise ValueError("steel_tal chỉ cho strip/grid")
    if Fy <= 0 or b <= 0:
        raise ValueError("Fy, b phải > 0")
    cr = corrosion_loss(design_life, zinc_t)
    steps, warn = list(cr["buoc"]), list(cr["canh_bao"])
    es = cr["Es_side"]
    if reinf == "strip":
        if not En:
            raise ValueError("dải thép cần En (chiều dày danh định, mm)")
        Es = _step(steps, "pt 12, tr.48", f"Es = 2×{es:.3f} (hai mặt lộ ra) (mm)", 2 * es)
        Ec = _step(steps, "pt 12, tr.48", f"Ec = En − Es = {En:g} − {Es:.3f} (mm)", En - Es)
        if Ec <= 0:
            raise ValueError("Ec ≤ 0: cốt bị ăn mòn hết trong tuổi thọ")
        Ac = _step(steps, "Hình 12, tr.47", f"Ac = b·Ec = {b:g}×{Ec:.3f} (mm²)", b * Ec)
    else:
        if not D or not n_bars:
            raise ValueError("lưới thép cần D (đường kính thanh dọc, mm) và n_bars")
        Ds = _step(steps, "Hình 12, tr.47; tr.49", f"D* = D − 2×{es:.3f} (tổn thất áp cho bán kính) = {D:g} − {2 * es:.3f} (mm)",
                   D - 2 * es)
        if Ds <= 0:
            raise ValueError("D* ≤ 0: cốt bị ăn mòn hết trong tuổi thọ")
        Ac = _step(steps, "Hình 12, tr.47", f"Ac = n·πD*²/4 = {n_bars:g}×π×{Ds:.3f}²/4 (mm²)", n_bars * math.pi * Ds * Ds / 4)
    Tal = _step(steps, "pt 13, tr.52", f"Tal = Ac·Fy/b = {Ac:.2f}×{Fy:g}/{b:g} (N/mm)", Ac * Fy / b)
    warn.append("Bảng 1 chú thích (4) tr.15: φ áp cho mặt cắt nguyên nhỏ hơn mặt cắt bị ăn mòn; mặt cắt có lỗ "
                "bu lông phải trừ lỗ (Điều 8.3 Phần 6) — module dùng mặt cắt trừ ăn mòn, chưa trừ lỗ.")
    return {"Ac": Ac, "Tal": Tal, "Es_side": es, "buoc": steps, "canh_bao": warn, "ket_luan": None}


def geo_tal(Tult, RF=None, RF_ID=None, RF_CR=None, RF_D=None, temporary=False):
    """Tal = Tult/RF (pt 14), RF = RF_ID·RF_CR·RF_D (pt 15) hoặc mặc định Bảng 4 (7,0 / 3,5)."""
    if Tult <= 0:
        raise ValueError("Tult phải > 0 (N/mm)")
    steps, warn = [], [W_RF15]
    if RF is None and None not in (RF_ID, RF_CR, RF_D):
        RF = _step(steps, "pt 15, tr.52", f"RF = RF_ID·RF_CR·RF_D = {RF_ID:g}×{RF_CR:g}×{RF_D:g}", RF_ID * RF_CR * RF_D)
        warn.append(W_RF11)
    elif RF is None:
        key = "temporary" if temporary else "permanent"
        RF = _step(steps, "Bảng 4, tr.53", f"RF mặc định tường {'tạm thời' if temporary else 'vĩnh cửu'} "
                   "(không hậu quả nghiêm trọng, đất không xâm thực, polyme đạt Bảng 3)", RF_DEFAULT[key])
        warn.append("RF mặc định Bảng 4 chỉ dùng khi: hư hỏng không có hậu quả nghiêm trọng, đất không xâm thực "
                    "(pH 4,5–9, cỡ hạt < 19 mm, hữu cơ < 1 %, nhiệt độ ≤ 30 °C), polyme đạt Bảng 3 (tr.50–51).")
    else:
        _step(steps, "nhập", f"RF = {RF:g}", RF)
    if RF < 1:
        raise ValueError("RF phải ≥ 1")
    Tal = _step(steps, "pt 14, tr.52", f"Tal = Tult/RF = {Tult:g}/{RF:g} (N/mm)", Tult / RF)
    return {"RF": RF, "Tal": Tal, "buoc": steps, "canh_bao": warn, "ket_luan": None}


# ---------------------------------------------------------------------------
# Kích thước tối thiểu
# ---------------------------------------------------------------------------
def make_levels(H, Sv=None, levels=None, z1=None):
    """Cao độ lớp cốt z (mm, từ đỉnh tường xuống) và chiều cao ảnh hưởng Sv_i (mm)."""
    if levels:
        zs = sorted(float(z) for z in levels)
    else:
        if not Sv or Sv <= 0:
            raise ValueError("cần Sv > 0 hoặc danh sách levels")
        z = Sv / 2 if z1 is None else z1
        zs = []
        while z < H - 1e-6:
            zs.append(z)
            z += Sv
    if not zs or zs[0] <= 0 or zs[-1] >= H:
        raise ValueError("cao độ lớp cốt phải trong (0; H)")
    trib = []
    for i, z in enumerate(zs):
        top = 0.0 if i == 0 else (zs[i - 1] + z) / 2
        bot = H if i == len(zs) - 1 else (z + zs[i + 1]) / 2
        trib.append(bot - top)
    return zs, trib


def dimensions(H, L, zs, embed=None, embed_case="flat", scour=0.0, flexible=False):
    """10.2.1 L ≥ 0,7H; 10.2.2 độ chôn; Sv lớn nhất giữa hai lớp ≤ 810 mm (mặt mềm 600 mm)."""
    steps, warn = [], [W_L24]
    kl = []
    Lmin = _step(steps, "10.2.1, tr.31", f"L ≥ 0,7H = 0,7×{H:g} (mm)", L_RATIO * H)
    ok = L >= Lmin - 1e-9
    _step(steps, "10.2.1, tr.31", f"L = {L:g} ≥ {Lmin:.0f}: {_ok(ok)}", L)
    kl.append(_ok(ok))
    gaps = [zs[0]] + [b - a for a, b in zip(zs, zs[1:])]
    smax = SV_MAX_FLEX if flexible else SV_MAX
    lab = "10.2.3.2, tr.33" if flexible else "10.6.2.1, tr.41"
    gmax = max(gaps[1:]) if len(gaps) > 1 else 0.0
    ok = gmax <= smax + 1e-9
    _step(steps, lab, f"khoảng cách đứng lớn nhất giữa hai lớp = {gmax:.0f} ≤ {smax:.0f} mm: {_ok(ok)}", gmax)
    kl.append(_ok(ok))
    if zs[0] > 600:
        warn.append(f"Lớp cốt trên cùng sâu {zs[0]:.0f} mm: với mặt khối phân đoạn, chiều cao mặt tường trên lớp cốt "
                    "trên cùng < min(1,5Wu; 600 mm) (10.2.3.1, tr.32) — kiểm lại.")
    if embed is not None:
        if embed_case == "river":
            dmin = _step(steps, "10.2.2, tr.32", f"tường ven sông: độ chôn ≥ chiều sâu xói + 600 = {scour:g} + 600 (mm)",
                         scour + 600.0)
        elif embed_case in EMBED_MIN:
            dmin = _step(steps, "10.2.2, tr.31–32", f"độ chôn tối thiểu ({EMBED_TEXT[embed_case]}) (mm)",
                         EMBED_MIN[embed_case])
        else:
            raise ValueError("embed_case: flat|slope|scour|river")
        ok = embed >= dmin - 1e-9
        _step(steps, "10.2.2, tr.31–32", f"độ chôn = {embed:g} ≥ {dmin:.0f} mm: {_ok(ok)}", embed)
        kl.append(_ok(ok))
        warn.append("10.2.2: độ chôn còn phải thỏa yêu cầu ổn định ngoài; trên mái dốc cần thềm rộng ≥ 1200 mm (tr.32).")
    return {"L_min": Lmin, "buoc": steps, "canh_bao": warn, "ket_luan": _all(kl)}


# ---------------------------------------------------------------------------
# Ổn định ngoài
# ---------------------------------------------------------------------------
def external_loads(H, L, kaf, rho_r, rho_f, qs=0.0, heq=0.0, g=G):
    """Lực danh định trên 1 mm dài, gốc tại chân mặt tường (điểm O, Hình 6), x về phía sau."""
    steps = []
    gr, gf = rho_r * g * 1e-9, rho_f * g * 1e-9
    _step(steps, "Hình 6, tr.36", f"γr = {gr:.4e}, γf = {gf:.4e} N/mm³ (ρ·g·10⁻⁹)", (gr, gf))
    loads = []

    def add(ten, kind, V=0.0, Hz=0.0, x=0.0, y=0.0, nhan="", expr=""):
        loads.append({"ten": ten, "kind": kind, "V": V, "Hz": Hz, "x": x, "y": y})
        arm = f"x = {x:.0f}" if V else f"y = {y:.0f}"
        _step(steps, nhan, f"{ten} [{kind}]: {expr} (N/mm), {arm} mm", V if V else Hz)

    add("V1 khối đất có cốt", "EV", V=gr * H * L, x=L / 2, y=H / 2, nhan="Hình 6, tr.36",
        expr=f"γr·H·L = {gr:.4e}×{H:g}×{L:g}")
    add("F1 đất đắp sau", "EH", Hz=0.5 * kaf * gf * H * H, y=H / 3, nhan="Hình 6 tr.36; pt 37 P3 tr.66",
        expr=f"0,5·kaf·γf·H² = 0,5×{kaf:.4f}×{gf:.4e}×{H:g}²")
    if qs:
        add("F2 tĩnh tải chất thêm ngang", "ES_h", Hz=kaf * qs * H, y=H / 2, nhan="Hình 6, tr.36",
            expr=f"kaf·qs·H = {kaf:.4f}×{qs:g}×{H:g}")
        add("tĩnh tải chất thêm trên khối", "ES_v", V=qs * L, x=L / 2, nhan="10.5.2, tr.35", expr=f"qs·L = {qs:g}×{L:g}")
    if heq:
        q = gf * heq
        add("F2 hoạt tải chất thêm ngang", "LS_h", Hz=kaf * q * H, y=H / 2, nhan="Hình 6 tr.36; pt 45 P3",
            expr=f"kaf·γf·heq·H = {kaf:.4f}×{gf:.4e}×{heq:g}×{H:g}")
        add("hoạt tải chất thêm trên khối", "LS_v", V=q * L, x=L / 2, nhan="Hình 6, tr.36",
            expr=f"γf·heq·L = {gf:.4e}×{heq:g}×{L:g} (chỉ dùng khi tính ép nền)")
    return {"loads": loads, "gamma_r": gr, "gamma_f": gf, "buoc": steps}


def sliding_angle(reinf, phi_r, phi_found, rho_int=None, continuous=None):
    """Góc ma sát trượt đáy khối cốt — 10.5.3 (tr.36)."""
    steps, warn = [], []
    cont = reinf in ("geogrid", "geotextile") if continuous is None else continuous
    if cont:
        if rho_int is None:
            rho_int = 2 / 3 * phi_found
            warn.append(W_RHO)
        ang = _step(steps, "10.5.3, tr.36", f"cốt liên tục: min(φr, φf, ρ) = min({phi_r:g}; {phi_found:g}; {rho_int:.2f})°",
                    min(phi_r, phi_found, rho_int))
    else:
        ang = _step(steps, "10.5.3, tr.36", f"cốt gián đoạn: min(φr, φf) = min({phi_r:g}; {phi_found:g})°",
                    min(phi_r, phi_found))
        if reinf == "grid":
            warn.append("Lưới thép (lưới thanh có khoảng cách Sh) coi là cốt gián đoạn như dải — đặt continuous=True "
                        "nếu lưới phủ kín.")
    return {"phi_slide": ang, "rho_int": rho_int, "buoc": steps, "canh_bao": warn, "ket_luan": None}


def external_stability(H, L, kaf, rho_r, rho_f, phi_slide, qs=0.0, heq=0.0, ground="soil", qR=None, qn=None,
                       c=None, phi_found=None, rho_found=None, Df=0.0, Dw=None, Su=None,
                       A=None, gamma_eq=0.0, g=G):
    """Ổn định ngoài 10.5 — khối cốt rộng L như tường trọng lực (wall_stability.run tương tự)."""
    el = external_loads(H, L, kaf, rho_r, rho_f, qs, heq, g)
    loads = el["loads"]
    warn = [W_HINH6, W_FACE, ws.W_IAIB]
    out = {"to_hop": {}, "luc": el}
    soil_kw = None
    if qR is None and qn is None and c is not None and phi_found is not None:
        soil_kw = {"Df": Df, "c": c, "phi": phi_found, "rho": rho_found or rho_r, "Dw": Dw, "method": None}
        sv = ws.combine_loads(loads, ws.COMBOS["Sử dụng I"], "Sử dụng I")
        if sv["H"] > 0:
            soil_kw.update(H=sv["H"], V=sv["V"])
    slide_soil = "clay" if Su is not None else "sand"

    def run(name, factors, extreme=False, lds=None):
        phib = PHI_BEARING_EXT if extreme else PHI_BEARING
        phit = PHI_SLIDING_EXT if extreme else PHI_SLIDING
        cb = ws.combine_loads(lds or loads, factors, name)
        r = {"V": cb["V"], "H": cb["H"], "xbar": cb["xbar"], "buoc": cb["buoc"]}
        ec = ws.eccentricity(L, cb["xbar"], ground, gamma_eq if extreme else None)
        r["e"] = ec["e"]
        r["lech_tam"] = ec
        r["ep_nen"] = ws.bearing(cb["V"], ec["e"], L, ground, qR=qR, qn=qn, phi_b=phib, soil=soil_kw,
                                 label="5.8, tr.16" if extreme else "Bảng 1, tr.15")
        r["truot"] = ws.sliding(cb["V"], cb["H"], max(L - 2 * abs(ec["e"]), 0.0), slide_soil,
                                None if Su is not None else phi_slide, Su, False, 0.0, phit, None,
                                ws.PHI_EP)
        r["ket_luan"] = _all([r[k]["ket_luan"] for k in ("lech_tam", "ep_nen", "truot")])
        return r

    out["to_hop"]["Cường độ Ia"] = run("Cường độ Ia", ws.COMBOS["Cường độ Ia"])
    out["to_hop"]["Cường độ Ib"] = run("Cường độ Ib", ws.COMBOS["Cường độ Ib"])
    if A is not None:
        sa = ep.mse_seismic(A, rho_f, H, gamma_EQ=1.0, g=g)
        si = ep.mse_seismic(A, rho_r, H, gamma_EQ=1.0, g=g)
        lds = list(loads) + [
            {"ten": "0,5·P_AE", "kind": "EQ", "V": 0.0, "Hz": 0.5 * sa["P_AE"], "x": 0.0, "y": sa["y_AE"]},
            {"ten": "P_IR", "kind": "EQ", "V": 0.0, "Hz": si["P_IR"], "x": 0.0, "y": si["y_IR"]}]
        fac = {"DC": 1.0, "DW": 1.0, "EV": 1.0, "ES_v": 1.0, "EH": 1.0, "ES_h": 1.0, "EQ": 1.0, "XH": 1.0,
               "LS_h": gamma_eq, "LS_v": gamma_eq, "LL": gamma_eq}
        r = run("Đặc biệt I", fac, extreme=True, lds=lds)
        pre = []
        _step(pre, "pt 18, tr.56", f"A_m = (1,45 − A)·A = (1,45 − {A:g})×{A:g}", sa["A_m"])
        _step(pre, "pt 19, tr.56", f"P_AE = 0,375·A_m·g·γf·H²·10⁻⁹ (ρf = {rho_f:g}) tại 0,6H; dùng 50 % (N/mm)", sa["P_AE"])
        _step(pre, "pt 20, tr.56", f"P_IR = 0,5·A_m·g·γr·H²·10⁻⁹ (ρr = {rho_r:g}) tại H/2 (N/mm)", si["P_IR"])
        r["buoc"] = pre + r["buoc"]
        out["to_hop"]["Đặc biệt I"] = r
        out["A_m"] = sa["A_m"]
        warn += [w for w in sa["canh_bao"] if "β" not in w]
        warn += ["Đặc biệt I: γ = 1,0 cho EV/EH/ES (Bảng 3 Phần 3, như wall-stability), γEQ cho LS; P_AE dùng ρ đất đắp "
                 "sau, P_IR dùng ρ khối cốt (bản in chỉ ghi γs) — cách hiểu.",
                 "φ Đặc biệt I theo 5.8 (tr.16): sức kháng đỡ tường đất có cốt 0,9; trượt 1,0."]
    steps = list(el["buoc"])
    for name, r in out["to_hop"].items():
        _step(steps, name, f"--- {name}")
        steps += r["buoc"]
        for k in ("lech_tam", "ep_nen", "truot"):
            steps += r[k]["buoc"]
            warn += r[k]["canh_bao"]
    out["buoc"] = steps
    out["canh_bao"] = list(dict.fromkeys(warn))
    out["ket_luan"] = _all([r["ket_luan"] for r in out["to_hop"].values()])
    return out


# ---------------------------------------------------------------------------
# Ổn định trong
# ---------------------------------------------------------------------------
def internal_stability(H, L, zs, trib, reinf, phi_r, rho_r, qs=0.0, q_ll=0.0, Sh=None, Rc=None,
                       Tal=None, Tult=None, RF=None, RF_ID=None, RF_D=None, CR_cr=None,
                       t=None, St=None, Cu=None, smooth=False, gamma_p=ws.GP_MAX["EV"], A=None, g=G):
    """Kiểm từng lớp cốt: Tmax (pt 7–8), kéo tuột (pt 9), đứt cốt (pt 10), liên kết (pt 11, 16).

    q_ll: áp lực hoạt tải chất thêm (MPa) = γ·heq; qs: tĩnh tải chất thêm (MPa).
    Rc: tỷ lệ phủ; thép mặc định b/Sh (b truyền qua Rc), địa kỹ thuật mặc định 1,0.
    """
    steps, warn = [], [W_GP, W_PO_Q, W_TRIB, W_PT9, W_PT10]
    if reinf in ("geogrid", "geotextile"):
        warn.append(W_H9GEO)
    gr = rho_r * g * 1e-9
    ka = ep.ka_coulomb(phi_r)["k"]
    _step(steps, "pt 25 P3; 10.6.2.1 tr.41", f"ka = ka_Coulomb(φr = {phi_r:g}°, δ = β = 0)", ka)
    _step(steps, "pt 7, tr.38", f"γP = {gamma_p:.2f} (EV, Bảng 4 Phần 3)", gamma_p)
    phi_t, phi_po = PHI_TENSION[reinf], PHI_PULLOUT
    _step(steps, "Bảng 1, tr.15", f"φ kéo đứt cốt ({REINF_NAME[reinf]}) = {phi_t:.2f}; φ kéo tuột = {phi_po:.2f}",
          (phi_t, phi_po))
    alpha = _step(steps, "Bảng 2, tr.44", f"α ({REINF_NAME[reinf]})", ALPHA[reinf])
    if Rc is None:
        if reinf in STEEL:
            raise ValueError("cốt thép cần Rc = b/Sh")
        Rc = 1.0
    _step(steps, "10.6.4.1, tr.46", "Rc = b/Sh (cốt liên tục Rc = 1)", Rc)
    Tac = None
    if reinf not in STEEL and Tult is not None and CR_cr is not None:
        if RF_D is None:
            warn.append("Có CR_cr nhưng thiếu RF_D: chưa tính Tac (pt 16).")
        else:
            Tac = _step(steps, "pt 16, tr.54", f"Tac = Tult·CR_cr/RF_D = {Tult:g}×{CR_cr:g}/{RF_D:g} (N/mm)",
                        Tult * CR_cr / RF_D)
            if Tal is not None and Tac > Tal:
                Tac = _step(steps, "10.6.4.4.2, tr.54", "Tac không nên lớn hơn Tal → lấy Tac = Tal", Tal)
    elif reinf in STEEL:
        warn.append("Liên kết cốt thép – tấm mặt (10.6.4.4.1, tr.53): To = Tmax, sức kháng phải xác định bằng thí "
                    "nghiệm (Điều 11.3 Phần 5) hoặc Điều 13.3 Phần 6 — module chỉ báo To.")
    Lea = []
    layers = []
    fw = []
    for z, sv in zip(zs, trib):
        st = []
        rr = kr_ka(reinf, z)
        kr = _step(st, "Hình 9, tr.41", f"z = {z:.0f}: kr = (kr/ka)·ka = {rr:.3f}×{ka:.4f}", rr * ka)
        sgv = _step(st, "Hình 7, tr.39", f"σv = γr·Z + qs + q_LS = {gr:.4e}×{z:.0f} + {qs:g} + {q_ll:.4g} (MPa)",
                    gr * z + qs + q_ll)
        sgh = _step(st, "pt 7, tr.38", f"σH = γP·σv·kr = {gamma_p:.2f}×{sgv:.5f}×{kr:.4f} (MPa)", gamma_p * sgv * kr)
        Tmax = _step(st, "pt 8, tr.41", f"Tmax = σH·Sv = {sgh:.5f}×{sv:.0f} (N/mm)", sgh * sv)
        La = _step(st, "Hình 10, tr.42–43", f"La ({'thép, 0,3H/0,6(H−z)' if reinf in STEEL else 'Rankine'}) (mm)",
                   failure_la(reinf, H, z, phi_r))
        Le = _step(st, "10.6.3.2, tr.43", f"Le = L − La = {L:g} − {La:.0f} (mm)", L - La)
        Fs, fdesc, w = f_star(reinf, z, phi_r, t, St, Cu, smooth)
        fw += w
        _step(st, "Hình 11, tr.45", f"F* = {fdesc}", Fs)
        sgvp = _step(st, "Hình 7, tr.39", f"σv kéo tuột = γr·Z = {gr:.4e}×{z:.0f} (MPa)", gr * z)
        Pr = _step(st, "pt 9, tr.43", f"φ·F*·α·σv·C·Le·Rc = {phi_po:.2f}×{Fs:.3f}×{alpha:g}×{sgvp:.5f}×2×{max(Le, 0):.0f}"
                   f"×{Rc:.3f} (N/mm)", phi_po * Fs * alpha * sgvp * C_SHAPE * max(Le, 0.0) * Rc)
        Le_req = Tmax / (phi_po * Fs * alpha * sgvp * C_SHAPE * Rc) if sgvp > 0 else math.inf
        ok_po = Le >= Le_req - 1e-9
        _step(st, "pt 9, tr.43", f"Le = {Le:.0f} ≥ Tmax/(φF*ασvCRc) = {Le_req:.0f} mm: {_ok(ok_po)}", Le_req)
        ok_le = Le >= LE_MIN - 1e-9
        _step(st, "10.6.3.2, tr.43", f"Le = {Le:.0f} ≥ 900 mm: {_ok(ok_le)}", Le)
        lay = {"z": z, "Sv": sv, "kr": kr, "sigma_v": sgv, "sigma_H": sgh, "Tmax": Tmax, "La": La, "Le": Le,
               "F_star": Fs, "sigma_v_po": sgvp, "Le_req": Le_req, "Pr": Pr}
        kl = [_ok(ok_po), _ok(ok_le)]
        util = [Le_req / Le if Le > 0 else math.inf, LE_MIN / Le if Le > 0 else math.inf]
        if Tal is not None:
            Rr = _step(st, "pt 10, tr.45", f"φ·Tal·Rc = {phi_t:.2f}×{Tal:.2f}×{Rc:.3f} (N/mm)", phi_t * Tal * Rc)
            ok = Tmax <= Rr + 1e-9
            _step(st, "pt 10, tr.45", f"Tmax = {Tmax:.2f} ≤ {Rr:.2f}: {_ok(ok)}", ok)
            lay["R_rupture"] = Rr
            kl.append(_ok(ok))
            util.append(Tmax / Rr)
        To = _step(st, "10.6.2.2, tr.42", "To = Tmax (N/mm)", Tmax)
        if Tac is not None:
            Rcn = _step(st, "pt 11, tr.46", f"φ·Tac·Rc = {phi_t:.2f}×{Tac:.2f}×{Rc:.3f} (N/mm)", phi_t * Tac * Rc)
            ok = To <= Rcn + 1e-9
            _step(st, "pt 11, tr.46", f"To = {To:.2f} ≤ {Rcn:.2f}: {_ok(ok)}", ok)
            lay["R_conn"] = Rcn
            kl.append(_ok(ok))
            util.append(To / Rcn)
        lay["util"] = max(util)
        lay["ket_luan"] = _all(kl)
        lay["buoc"] = st
        layers.append(lay)
        Lea.append(max(Le, 0.0))
    out = {"ka": ka, "Rc": Rc, "alpha": alpha, "Tac": Tac, "lop": layers}

    if A is not None:
        st = []
        Am = _step(st, "pt 18, tr.56", f"A_m = (1,45 − A)·A = (1,45 − {A:g})×{A:g}", (1.45 - A) * A)
        area = _step(st, "Hình 16, tr.60", f"diện tích vùng hoạt động ({'0,225H²' if reinf in STEEL else '0,5H²·tan(45 − φr/2)'}) "
                     "(mm²/mm)", active_zone_area(reinf, H, phi_r))
        Wa = _step(st, "10.7.2, tr.59", f"Wa = γr·diện tích = {gr:.4e}×{area:.0f} (N/mm)", gr * area)
        Pi = _step(st, "10.7.2, tr.59", f"Pi = A_m·Wa = {Am:.4f}×{Wa:.2f} (N/mm)", Am * Wa)
        n = len(layers)
        sLe = sum(Lea)
        phi_te, phi_poe = PHI_TENSION_EXT[reinf], PHI_PULLOUT_EXT
        _step(st, "5.8, tr.16", f"φ kéo đứt (động đất) = {phi_te:.2f}; φ kéo tuột = {phi_poe:.2f}", (phi_te, phi_poe))
        for lay, le in zip(layers, Lea):
            s = []
            if reinf in STEEL:
                Tmd = _step(s, "pt 25, tr.59", f"z = {lay['z']:.0f}: Tmd = γ·Pi·Lei/ΣLei = 1,0×{Pi:.2f}×{le:.0f}/{sLe:.0f} (N/mm)",
                            Pi * le / sLe if sLe > 0 else 0.0)
            else:
                Tmd = _step(s, "pt 26, tr.59", f"z = {lay['z']:.0f}: Tmd = γ·Pi/n = 1,0×{Pi:.2f}/{n} (N/mm)", Pi / n)
            Tt = _step(s, "pt 27, tr.59", f"Ttotal = Tmax + Tmd = {lay['Tmax']:.2f} + {Tmd:.2f} (N/mm)", lay["Tmax"] + Tmd)
            kl, util = [], []
            if lay["sigma_v_po"] > 0 and lay["Le"] > 0:
                req = Tt / (phi_poe * 0.8 * lay["F_star"] * alpha * lay["sigma_v_po"] * C_SHAPE * Rc)
                ok = lay["Le"] >= req - 1e-9
                _step(s, "pt 31, tr.61", f"Le = {lay['Le']:.0f} ≥ Ttotal/[φ(0,8F*)ασvCRc] = {req:.0f} mm: {_ok(ok)}", req)
                kl.append(_ok(ok))
                util.append(req / lay["Le"])
            else:
                kl.append("Không đạt")
                util.append(math.inf)
            if reinf in STEEL and Tal is not None:
                Rr = phi_te * Tal * Rc
                ok = Tt <= Rr + 1e-9
                _step(s, "pt 10 + 5.8, tr.16", f"Ttotal = {Tt:.2f} ≤ φ·Tal·Rc = {phi_te:.2f}×{Tal:.2f}×{Rc:.3f} = {Rr:.2f}: "
                      f"{_ok(ok)}", ok)
                kl.append(_ok(ok))
                util.append(Tt / Rr)
            elif reinf not in STEEL and Tult is not None and RF is not None:
                rfd = RF_ID * RF_D if (RF_ID is not None and RF_D is not None) else RF
                Srs = _step(s, "pt 28, tr.60", f"Srs = Tmax·RF/(φRc) = {lay['Tmax']:.2f}×{RF:g}/({phi_te:.2f}×{Rc:.3f}) (N/mm)",
                            lay["Tmax"] * RF / (phi_te * Rc))
                Srt = _step(s, "pt 29, tr.61", f"Srt = Tmd·RF_ID·RF_D/(φRc) = {Tmd:.2f}×{rfd:g}/({phi_te:.2f}×{Rc:.3f}) (N/mm)",
                            Tmd * rfd / (phi_te * Rc))
                ok = Tult >= Srs + Srt - 1e-9
                _step(s, "pt 30, tr.61", f"Tult = {Tult:g} ≥ Srs + Srt = {Srs + Srt:.2f}: {_ok(ok)}", ok)
                kl.append(_ok(ok))
                util.append((Srs + Srt) / Tult)
            lay["Tmd"], lay["Ttotal"] = Tmd, Tt
            lay["util_eq"] = max(util)
            lay["ket_luan_eq"] = _all(kl)
            lay["buoc_eq"] = s
        out["dong_dat"] = {"A_m": Am, "W_a": Wa, "P_i": Pi, "buoc": st}
        warn.append(W_EQ_TMAX)
        if reinf not in STEEL:
            warn.append(W_PT29)
            if RF_ID is None or RF_D is None:
                warn.append("Thiếu RF_ID, RF_D: pt 29 dùng RF tổng cho thành phần động (thiên an toàn).")
        warn.append("Đất đắp sau bằng: Hình 16 vùng hoạt động theo Hình 10 (β = 0); bỏ qua tải chất thêm trong Wa.")
    warn += fw
    out["buoc"] = steps
    out["canh_bao"] = list(dict.fromkeys(warn))
    kl = [l["ket_luan"] for l in layers] + [l.get("ket_luan_eq") for l in layers]
    out["ket_luan"] = _all(kl)
    return out


# ---------------------------------------------------------------------------
# Hàm tổng
# ---------------------------------------------------------------------------
def mse_wall(H, L, reinf, phi_r, rho_r, Sv=None, levels=None, z1=None,
             phi_f=None, rho_f=None, qs=0.0, heq=0.0, ls_auto=False,
             b=None, Sh=None, En=None, D=None, n_bars=None, Fy=None, t=None, St=None, Cu=None, smooth=False,
             design_life=DESIGN_LIFE_PERM, zinc_t=ZINC_T_MIN,
             Tult=None, RF=None, RF_ID=None, RF_CR=None, RF_D=None, CR_cr=None, temporary=False, Rc=None,
             ground="soil", qR=None, qn=None, c=None, phi_found=None, rho_found=None, Dw=None, Su=None,
             rho_int=None, continuous=None, embed=None, embed_case="flat", scour=0.0, flexible=False,
             A=None, gamma_eq=0.0, g=G):
    """Kiểm tường MSE 1 mm dài. Đơn vị mm, N, MPa, kg/m³, độ.

    H: chiều cao tường từ đỉnh bệ; L: chiều dài cốt; reinf: strip|grid|geogrid|geotextile.
    Lớp cốt: Sv (đều, lớp đầu tại z1 = Sv/2) hoặc levels (độ sâu từ đỉnh, mm).
    Đất: phi_r, rho_r (khối cốt); phi_f, rho_f (đắp sau; mặc định 30°, = rho_r); qs (MPa) tĩnh tải chất
    thêm; heq (mm) hoặc ls_auto (Bảng 22 Phần 3, ≥ 600 mm theo 10.10.2).
    Thép: Fy, b, Sh, En (dải) hoặc D, n_bars, t, St (lưới); design_life, zinc_t.
    Địa kỹ thuật: Tult (N/mm), RF hoặc RF_ID/RF_CR/RF_D (mặc định Bảng 4), CR_cr cho liên kết, Rc.
    Nền: qR | qn | c + phi_found (+ rho_found, Dw) cho ép nền; phi_found (mặc định 30°) hoặc Su cho trượt.
    A: hệ số gia tốc → thêm Đặc biệt I (ngoài + trong); gamma_eq cho LS.
    """
    _check_reinf(reinf)
    if H <= 0 or L <= 0:
        raise ValueError("H, L phải > 0")
    if phi_r > PHI_R_MAX:
        raise ValueError(f"φr = {phi_r:g}° > 40°: không dùng với phương pháp đơn giản hóa (10.6.2, tr.37)")
    warn = [W_NOTE, W_ETA]
    steps = []
    if phi_r > PHI_R_NOTEST:
        warn.append(f"φr = {phi_r:g}° > 34°: chỉ dùng khi có thí nghiệm cắt ba trục/cắt trực tiếp (10.6.2, tr.37).")
    if phi_f is None:
        phi_f = PHI_F_DEFAULT
        warn.append("Không có φ đất đắp sau: lấy 30° (10.5.1, tr.35).")
    if phi_found is None and Su is None:
        phi_found = PHI_F_DEFAULT
        warn.append("Không có φ đất nền: lấy φf = 30° cho trượt (10.5.3, tr.36).")
    rho_f = rho_r if rho_f is None else rho_f
    if ls_auto and not heq:
        r = ep.heq_ls(H, kind="abutment")
        heq = max(r["heq"], HEQ_MIN)
        _step(steps, "Bảng 22 P3 tr.76; 10.10.2 tr.65", f"heq = max(Bảng 22 = {r['heq']:.0f}; 600) (mm)", heq)
        warn.append("heq lấy Bảng 22 Phần 3 (mố vuông góc) — nhập heq nếu là tường song song làn xe (Bảng 23).")
    elif heq and heq < HEQ_MIN:
        warn.append(f"heq = {heq:g} mm < 600 mm tối thiểu cho tường MSE (10.10.2, tr.65).")

    zs, trib = make_levels(H, Sv, levels, z1)
    dim = dimensions(H, L, zs, embed, embed_case, scour, flexible)

    # Sức kháng kéo của cốt
    cap = None
    if reinf in STEEL:
        if Fy is None or b is None or Sh is None:
            warn.append("Thiếu Fy/b/Sh: chưa kiểm đứt cốt thép.")
            Rc_use = Rc if Rc is not None else (b / Sh if b and Sh else None)
            Tal = None
        else:
            cap = steel_tal(reinf, Fy, b, En, D, n_bars, design_life, zinc_t)
            Tal = cap["Tal"]
            Rc_use = Rc if Rc is not None else b / Sh
        if Rc_use is None:
            raise ValueError("cốt thép cần b và Sh (hoặc Rc) để tính Rc = b/Sh")
        if Rc_use > 1:
            raise ValueError("Rc = b/Sh phải ≤ 1")
    else:
        Rc_use = 1.0 if Rc is None else Rc
        if Tult is None:
            warn.append("Thiếu Tult: chưa kiểm đứt cốt địa kỹ thuật.")
            Tal = None
        else:
            cap = geo_tal(Tult, RF, RF_ID, RF_CR, RF_D, temporary)
            Tal = cap["Tal"]
            RF = cap["RF"]

    gf = rho_f * g * 1e-9
    q_ll = gf * heq if heq else 0.0
    ins = internal_stability(H, L, zs, trib, reinf, phi_r, rho_r, qs, q_ll, Sh, Rc_use, Tal, Tult, RF, RF_ID,
                             RF_D, CR_cr, t, St, Cu, smooth, A=A, g=g)

    kaf = ep.ka_coulomb(phi_f)["k"]
    _step(steps, "10.5.2 tr.35; pt 25 P3", f"kaf = ka_Coulomb(φf = {phi_f:g}°, δ = β = 0)", kaf)
    sa = sliding_angle(reinf, phi_r, phi_found if phi_found is not None else phi_r, rho_int, continuous)
    ext = external_stability(H, L, kaf, rho_r, rho_f, sa["phi_slide"], qs, heq, ground, qR, qn, c, phi_found,
                             rho_found, embed or 0.0, Dw, Su, A, gamma_eq, g)
    ext["buoc"] = sa["buoc"] + ext["buoc"]
    warn += dim["canh_bao"] + (cap["canh_bao"] if cap else []) + sa["canh_bao"] + ext["canh_bao"] + ins["canh_bao"]
    return {"H": H, "L": L, "reinf": reinf, "levels": zs, "Sv_trib": trib, "heq": heq, "kaf": kaf,
            "Tal": Tal, "RF": RF, "suc_khang_cot": cap, "kich_thuoc": dim, "ngoai": ext, "trong": ins,
            "buoc": steps, "canh_bao": list(dict.fromkeys(warn)),
            "ket_luan": _all([dim["ket_luan"], ext["ket_luan"], ins["ket_luan"]])}
