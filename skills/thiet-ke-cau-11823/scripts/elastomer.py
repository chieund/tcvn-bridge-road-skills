"""Gối cao su (chất dẻo) cốt bản thép — TCVN 11823-14:2017 Điều 7.5 (phương pháp B) và 7.6 (phương pháp A).

Nguồn duy nhất: references/phan-14-goi.md mục F và LOI-IN.md mục phan-14-goi (đã soi ảnh trang in
PDF tr.46–59). test_elastomer.py kiểm hằng số dưới đây khớp chuỗi trong file tham chiếu.

Trang in (đã soi ảnh): pt 38 tr.46; pt 39–40 tr.47; pt 41–45 tr.48; pt 46–50 tr.49; pt 51–57 tr.50;
pt 58–61 tr.51; pt 62–65 tr.52; pt 66–68 tr.53; 7.6.1 tr.54; Bảng 7 tr.55; pt 69–75 tr.56;
pt 76–79 tr.57; pt 80–84 tr.58; 7.6.3.6–7.6.3.7 tr.59. φ = 1,0 (Điều 6.1, tr.31).

Diễn giải lỗi in (LOI-IN.md, phan-14-goi):
  - pt (38) in (L − W): mặc định dùng (L + W) (chu vi), báo ⚠; `si_ban_in=True` để tính theo chữ in.
  - pt (59) mất mẫu số dưới 2,0L: KHÔNG tự điền. Ổn định phương pháp B chỉ tính khi người dùng
    chọn rõ `mau_so_59="W"` (A = 1,92·(hrt/L)/√(1 + 2,0·L/W)), mọi kết quả kèm ⚠.
  - pt (50) in Δs/hri, định nghĩa ghi "tổng chiều dày": dùng hrt, báo ⚠.
  - 7.5.3.5 "hs nhỏ nhất 15 mm": nghi lỗi in, chỉ ghi nhận, không xét Đạt/Không đạt.
  - 7.6.3.5: bản in chỉ có công thức quay cho CDP (pt 81–84); gối cốt thép phương pháp A
    không có công thức quay → bước quay "Không áp dụng".

Đơn vị: N, mm, MPa, rad.
"""
import math

import steel_fatigue

PHI = 1.0                                   # Điều 6.1, tr.31

# --- Phương pháp B (7.5) ---
G_RANGE_B = (0.55, 1.2)                     # 7.5.2, tr.47
COVER_MAX = 0.70                            # lớp phủ ≤ 70% lớp trong, 7.5.1 tr.46 / 7.6.1 tr.54
DELTA_O_THERMAL = 0.65                      # Δo = 65%·ΔT + ..., 7.5.3.2 tr.47
HRT_SHEAR = 2.0                             # hrt ≥ 2·ΔS, pt 40 / pt 78
CYCLIC = 1.75                               # pt 41, 55
GAMMA_TOTAL_MAX = 5.0                       # pt 41
GAMMA_A_ST_MAX = 3.0                        # pt 42
DA = {"chu_nhat": 1.4, "tron": 1.0}         # pt 44, 45
DR = {"chu_nhat": 0.5, "tron": 0.375}       # pt 47, 49
BA = 1.6                                    # pt 56, 57
HYD_MAX = 2.25                              # σhyd ≤ 2,25·G, pt 51
A59 = 1.92                                  # pt 59
B60 = 2.67                                  # pt 60
B60_S = 2.0                                 # (Si + 2,0), pt 60
B60_W = 4.0                                 # (1 + L/(4,0·W)), pt 60
CIRC_EQ = 0.8                               # gối tròn: W = L = 0,8·D, tr.51
HS_MIN_PRINTED = 15.0                       # 7.5.3.5 tr.52 — nghi lỗi in, không xét
HS_FACTOR = 3.0                             # pt 63, 64
DFTH_A = steel_fatigue.CATEGORIES["A"]["th"]  # (ΔF)TH Loại A, Bảng 7 Phần 6 = 165 MPa

# --- Phương pháp A (7.6) ---
SI2_N_MAX = 22.0                            # Si²/n < 22, 7.6.1 tr.54
G_RANGE_A = {False: (0.55, 1.2), True: (0.55, 1.75)}   # 7.6.2 tr.55 (True: có PTFE/tấm trượt)
SIGMA_A_GS = 1.25                           # pt 75
SIGMA_A_MAX = 8.6                           # pt 76
SIGMA_A_BONUS = 1.10                        # tăng 10% khi ngăn biến dạng cắt, tr.57
STAB_A_LW = 3.0                             # tổng chiều dày ≤ min(L/3, W/3), 7.6.3.6 tr.59
STAB_A_D = 4.0                              # ... hoặc D/4
SETTLE_A = 0.09                             # lún một lớp ≤ 0,09·hri, 7.6.3.3 tr.57

# Bảng 7 (tr.55): độ cứng Shore A -> (G min, G max) ở 23 °C, acr (từ biến 25 năm / lún ban đầu)
TABLE7 = {50: ((0.66, 0.90), 0.25), 60: ((0.90, 1.38), 0.35), 70: ((1.38, 2.07), 0.45)}

DAT, KHONG_DAT, CHUA_KIEM, THONG_TIN, KHONG_AD = "Đạt", "Không đạt", "Chưa kiểm", "Thông tin", "Không áp dụng"


def vn(v, d=3):
    """Số kiểu Việt Nam (dấu phẩy thập phân), bỏ số 0 thừa."""
    s = f"{v:.{d}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _step(ten, nguon, cong_thuc, thay_so, gia_tri, trang_thai=THONG_TIN, gioi_han=None, ghi_chu=None):
    s = dict(ten=ten, nguon=nguon, cong_thuc=cong_thuc, thay_so=thay_so, gia_tri=gia_tri,
             trang_thai=trang_thai)
    if gioi_han is not None:
        s["gioi_han"] = gioi_han
    if ghi_chu:
        s["ghi_chu"] = ghi_chu
    return s


def _ok(b):
    return DAT if b else KHONG_DAT


def overall(steps):
    st = [s["trang_thai"] for s in steps]
    if KHONG_DAT in st:
        return KHONG_DAT
    if CHUA_KIEM in st:
        return CHUA_KIEM
    return DAT


# ---------------------------------------------------------------------------
# Hình học
# ---------------------------------------------------------------------------
def shape_factor_rect(L, W, hri, si_ban_in=False):
    """Si gối chữ nhật không lỗ, pt (38) tr.46. Mặc định (L + W) theo LOI-IN; si_ban_in: (L − W)."""
    if si_ban_in:
        if L == W:
            raise ValueError("pt (38) bản in (L − W): mẫu số bằng 0 với gối vuông")
        Si = L * W / (2 * hri * abs(L - W))
        return _step("Hệ số hình dạng Si (chữ nhật)", "pt 38, tr.46", "Si = L·W / [2·hri·(L − W)] (bản in)",
                     f"{vn(L)}×{vn(W)} / [2×{vn(hri)}×|{vn(L)} − {vn(W)}|]", Si,
                     ghi_chu="⚠ tính theo chữ in (L − W), sai về cơ học — xem LOI-IN.md")
    Si = L * W / (2 * hri * (L + W))
    return _step("Hệ số hình dạng Si (chữ nhật)", "pt 38, tr.46", "Si = L·W / [2·hri·(L + W)]",
                 f"{vn(L)}×{vn(W)} / [2×{vn(hri)}×({vn(L)} + {vn(W)})]", Si,
                 ghi_chu="⚠ bản in (L − W); dùng (L + W) = chu vi theo LOI-IN.md (diễn giải)")


def shape_factor_circ(D, hri):
    """Si gối tròn không lỗ, pt (39) tr.47."""
    return _step("Hệ số hình dạng Si (tròn)", "pt 39, tr.47", "Si = D / (4·hri)",
                 f"{vn(D)} / (4×{vn(hri)})", D / (4 * hri))


def n_effective(n_inner, hri, cover_top, cover_bot, include_equal):
    """n = số lớp trong + 0,5 cho mỗi lớp ngoài dày hơn ½ lớp trong.

    Phương pháp B (tr.49): "lớn hơn 1/2" → include_equal=False.
    Phương pháp A / 7.5.4 (tr.53–54): "bằng hoặc lớn hơn một nửa" → include_equal=True.
    """
    n = float(n_inner)
    for c in (cover_top, cover_bot):
        if (c >= 0.5 * hri) if include_equal else (c > 0.5 * hri):
            n += 0.5
    return n


class Bearing:
    """Thông số gối. shape='chu_nhat' (L, W) hoặc 'tron' (D).

    L: kích thước vuông góc trục quay xét (song song trục dọc cầu); W: song song trục quay.
    hri: chiều dày lớp trong; n_inner: số lớp trong; cover_top/bot: lớp phủ ngoài;
    hs: chiều dày bản thép; Fy: cường độ chảy thép bản; dFTH: (ΔF)TH Loại A.
    b_net: chiều rộng thực bản thép khi có lỗ (None = không lỗ).
    """

    def __init__(self, hri, n_inner, cover_top, cover_bot, hs, G, Fy=250.0, L=None, W=None, D=None,
                 dFTH=DFTH_A, si_ban_in=False, b_net=None):
        if D is None and (L is None or W is None):
            raise ValueError("cần L và W (chữ nhật) hoặc D (tròn)")
        self.shape = "tron" if D is not None else "chu_nhat"
        self.L, self.W, self.D = L, W, D
        self.hri, self.n_inner, self.cover_top, self.cover_bot = hri, n_inner, cover_top, cover_bot
        self.hs, self.G, self.Fy, self.dFTH, self.b_net = hs, G, Fy, dFTH, b_net
        self.area = math.pi * D * D / 4 if D is not None else L * W
        self.hrt = n_inner * hri + cover_top + cover_bot
        self.si_step = shape_factor_circ(D, hri) if D is not None else shape_factor_rect(L, W, hri, si_ban_in)
        self.Si = self.si_step["gia_tri"]

    def dims_text(self):
        if self.shape == "tron":
            return f"D = {vn(self.D)} mm"
        return f"L = {vn(self.L)} mm, W = {vn(self.W)} mm"


def _common_steps(b, include_equal, g_range, g_src):
    steps = [b.si_step]
    steps.append(_step("Tổng chiều dày chất dẻo hrt", "7.5.1, tr.46", "hrt = n_trong·hri + lớp phủ trên + dưới",
                       f"{b.n_inner}×{vn(b.hri)} + {vn(b.cover_top)} + {vn(b.cover_bot)}", b.hrt))
    n = n_effective(b.n_inner, b.hri, b.cover_top, b.cover_bot, include_equal)
    steps.append(_step("Số lớp tính toán n", "tr.54" if include_equal else "tr.49",
                       "n = số lớp trong + 0,5 mỗi lớp ngoài " + ("≥" if include_equal else ">") + " ½·hri",
                       f"{b.n_inner} + 0,5×(số lớp ngoài thỏa)", n))
    cmax = COVER_MAX * b.hri
    cov = max(b.cover_top, b.cover_bot)
    steps.append(_step("Lớp phủ ngoài ≤ 70% lớp trong", "7.5.1, tr.46", "max(lớp phủ) ≤ 0,70·hri",
                       f"{vn(cov)} ≤ 0,70×{vn(b.hri)} = {vn(cmax)}", cov, _ok(cov <= cmax + 1e-12), cmax))
    gmin, gmax = g_range
    steps.append(_step("Mô đun cắt G trong khoảng cho phép", g_src, f"{vn(gmin)} ≤ G ≤ {vn(gmax)} MPa",
                       f"G = {vn(b.G)}", b.G, _ok(gmin - 1e-12 <= b.G <= gmax + 1e-12), g_range))
    return steps, n


def _reinforcement_steps(b, sigma_s, sigma_L):
    """Cốt bản thép 7.5.3.5, pt 63–64 tr.52 (phương pháp A dẫn về đây qua 7.6.3.7 tr.59)."""
    steps = []
    factor, fsrc = 1.0, ""
    if b.b_net is not None:
        width = b.D if b.shape == "tron" else b.W
        factor = 2 * width / b.b_net
        fsrc = f" × 2×{vn(width)}/{vn(b.b_net)} (có lỗ)"
    req63 = HS_FACTOR * b.hri * sigma_s / b.Fy * factor
    steps.append(_step("Bản thép, TTGH sử dụng", "pt 63, tr.52", "hs ≥ 3·hri·σs / Fy",
                       f"3×{vn(b.hri)}×{vn(sigma_s)}/{vn(b.Fy)}{fsrc} = {vn(req63)}; hs = {vn(b.hs)}",
                       req63, _ok(b.hs >= req63 - 1e-12), req63))
    req64 = HS_FACTOR * b.hri * sigma_L / b.dFTH * factor
    steps.append(_step("Bản thép, TTGH mỏi", "pt 64, tr.52", "hs ≥ 3·hri·σL / ΔF_TH (Loại A)",
                       f"3×{vn(b.hri)}×{vn(sigma_L)}/{vn(b.dFTH)}{fsrc} = {vn(req64)}; hs = {vn(b.hs)}",
                       req64, _ok(b.hs >= req64 - 1e-12), req64))
    steps.append(_step("Chiều dày bản thép nhỏ nhất (bản in)", "7.5.3.5, tr.52", "hs nhỏ nhất = 15 mm (bản in)",
                       f"hs = {vn(b.hs)} mm", b.hs, THONG_TIN, HS_MIN_PRINTED,
                       "⚠ nghi lỗi in (LOI-IN.md mục 4) — không xét Đạt/Không đạt, hỏi chủ trì"))
    return steps


def delta_o(delta_T, other=0.0):
    """Δo = 0,65·ΔT + co ngót + từ biến + DƯL kéo sau (7.5.3.2, tr.47)."""
    v = DELTA_O_THERMAL * delta_T + other
    return _step("Chuyển vị ngang Δo", "7.5.3.2, tr.47", "Δo = 0,65·ΔT + (co ngót + từ biến + DƯL)",
                 f"0,65×{vn(delta_T)} + {vn(other)}", v,
                 ghi_chu="ΔS = Δo hiệu chỉnh theo độ cứng kết cấu dưới và trình tự thi công (người dùng tự hiệu chỉnh)")


def table7(shore):
    """Bảng 7 tr.55: ((G min, G max) MPa ở 23 °C, acr)."""
    return TABLE7[shore]


# ---------------------------------------------------------------------------
# Phương pháp B — Điều 7.5
# ---------------------------------------------------------------------------
def _shear_strains(b, n, sigma, theta, dim, delta_s):
    """γa (pt 43), γr (pt 46/48), γs (pt 50, dùng hrt) cho một thành phần (tĩnh hoặc chu kỳ)."""
    Da, Dr = DA[b.shape], DR[b.shape]
    ga = Da * sigma / (b.G * b.Si)
    gr = Dr * (dim / b.hri) ** 2 * theta / n
    gs = delta_s / b.hrt
    return ga, gr, gs


def method_b(b, P_st, P_cy, theta_st=0.0, theta_cy=0.0, delta_st=0.0, delta_cy=0.0,
             theta_doc_st=None, theta_doc_cy=None, tam_thep_ngoai=True, co_kiem_che_ngang=False,
             mau_so_59=None, cau_co_dinh_ngang=False):
    """Kiểm toán phương pháp B.

    P_st, P_cy: phản lực đứng tĩnh / theo chu kỳ (hoạt tải) TTGH sử dụng (N).
    theta_*: góc quay quanh trục ngang cầu (rad); theta_doc_*: quanh trục dọc (chỉ gối chữ nhật, dùng W).
      Gối tròn: nhập tổng véc tơ hai trục vào theta_*.
    delta_*: biến dạng cắt tĩnh / chu kỳ (mm).
    tam_thep_ngoai: có tấm thép dán ngoài cả trên và dưới → kiểm ứng suất thủy tĩnh (pt 51–57);
      không → kiểm điều kiện cần neo/kiềm chế (pt 68) với co_kiem_che_ngang.
    mau_so_59: None (không tính ổn định, bản in mất mẫu số) hoặc "W" (diễn giải 2,0·L/W).
    cau_co_dinh_ngang: dùng pt 62 thay vì pt 61.
    """
    steps, n = _common_steps(b, False, G_RANGE_B, "7.5.2, tr.47")
    warn = [b.si_step.get("ghi_chu")] if b.si_step.get("ghi_chu") else []
    sig_st, sig_cy = P_st / b.area, P_cy / b.area
    sigma_s = sig_st + sig_cy
    steps.append(_step("Ứng suất nén trung bình", "TTGH sử dụng", "σ = P / A",
                       f"σst = {vn(P_st)}/{vn(b.area)} = {vn(sig_st)}; σcy = {vn(P_cy)}/{vn(b.area)} = {vn(sig_cy)}",
                       sigma_s))

    # Biến dạng cắt — pt 40
    dS = delta_st + delta_cy
    req = HRT_SHEAR * dS
    steps.append(_step("Chiều dày chất dẻo theo chuyển vị cắt", "pt 40, tr.47", "hrt ≥ 2·ΔS",
                       f"{vn(b.hrt)} ≥ 2×{vn(dS)} = {vn(req)}", b.hrt, _ok(b.hrt >= req - 1e-12), req))

    # Ứng biến cắt — pt 41–50
    dim_main = b.D if b.shape == "tron" else b.L
    cases = [("quay quanh trục ngang cầu (dùng " + ("D" if b.shape == "tron" else "L") + ")",
              dim_main, theta_st, theta_cy)]
    if b.shape == "chu_nhat" and (theta_doc_st is not None or theta_doc_cy is not None):
        cases.append(("quay quanh trục dọc cầu (dùng W)", b.W, theta_doc_st or 0.0, theta_doc_cy or 0.0))
    rot_eq = "pt 48–49, tr.49" if b.shape == "tron" else "pt 46–47, tr.49"
    for label, dim, th_st, th_cy in cases:
        ga_st, gr_st, gs_st = _shear_strains(b, n, sig_st, th_st, dim, delta_st)
        ga_cy, gr_cy, gs_cy = _shear_strains(b, n, sig_cy, th_cy, dim, delta_cy)
        Da, Dr = DA[b.shape], DR[b.shape]
        steps.append(_step(f"γa do nén — {label}", "pt 43–45, tr.48", f"γa = Da·σ/(G·Si), Da = {vn(Da)}",
                           f"st: {vn(Da)}×{vn(sig_st)}/({vn(b.G)}×{vn(b.Si)}) = {vn(ga_st, 4)}; "
                           f"cy: {vn(Da)}×{vn(sig_cy)}/({vn(b.G)}×{vn(b.Si)}) = {vn(ga_cy, 4)}", (ga_st, ga_cy)))
        steps.append(_step(f"γr do quay — {label}", rot_eq, f"γr = Dr·(dim/hri)²·θ/n, Dr = {vn(Dr)}",
                           f"st: {vn(Dr)}×({vn(dim)}/{vn(b.hri)})²×{vn(th_st, 5)}/{vn(n)} = {vn(gr_st, 4)}; "
                           f"cy: … ×{vn(th_cy, 5)}/{vn(n)} = {vn(gr_cy, 4)}", (gr_st, gr_cy)))
        steps.append(_step(f"γs do cắt — {label}", "pt 50, tr.49", "γs = Δs / hrt",
                           f"st: {vn(delta_st)}/{vn(b.hrt)} = {vn(gs_st, 4)}; cy: {vn(delta_cy)}/{vn(b.hrt)} = {vn(gs_cy, 4)}",
                           (gs_st, gs_cy),
                           ghi_chu="⚠ bản in Δs/hri; định nghĩa ghi tổng chiều dày → dùng hrt (LOI-IN.md mục 5)"))
        tot_st, tot_cy = ga_st + gr_st + gs_st, ga_cy + gr_cy + gs_cy
        tot = tot_st + CYCLIC * tot_cy
        steps.append(_step(f"Tổng ứng biến cắt — {label}", "pt 41, tr.48",
                           "(γa,st + γr,st + γs,st) + 1,75·(γa,cy + γr,cy + γs,cy) ≤ 5,0",
                           f"{vn(tot_st, 4)} + 1,75×{vn(tot_cy, 4)} = {vn(tot, 4)}", tot,
                           _ok(tot <= GAMMA_TOTAL_MAX + 1e-12), GAMMA_TOTAL_MAX))
    ga_st = DA[b.shape] * sig_st / (b.G * b.Si)
    steps.append(_step("Thành phần tĩnh γa,st", "pt 42, tr.48", "γa,st ≤ 3,0", f"{vn(ga_st, 4)} ≤ 3,0", ga_st,
                       _ok(ga_st <= GAMMA_A_ST_MAX + 1e-12), GAMMA_A_ST_MAX))

    # Nâng mép: thủy tĩnh (51–57) hoặc neo (68) — thành phần lặp nhân 1,75
    sig_h = sig_st + CYCLIC * sig_cy
    th_h = theta_st + CYCLIC * theta_cy
    eps_a = sig_h / (3 * BA * b.G * b.Si ** 2)
    steps.append(_step("εa (thành phần lặp × 1,75)", "pt 55–57, tr.50", "εa = σs/(3·Ba·G·Si²), Ba = 1,6",
                       f"σs = {vn(sig_st)} + 1,75×{vn(sig_cy)} = {vn(sig_h)}; "
                       f"εa = {vn(sig_h)}/(3×1,6×{vn(b.G)}×{vn(b.Si)}²) = {vn(eps_a, 5)}", eps_a))
    if tam_thep_ngoai:
        alpha = math.inf if th_h == 0 else (eps_a / b.Si) * (n / th_h)
        a_txt = "∞ (θs = 0)" if math.isinf(alpha) else vn(alpha, 4)
        steps.append(_step("α", "pt 54, tr.50", "α = (εa/Si)·(n/θs), θs = θst + 1,75·θcy",
                           f"θs = {vn(th_h, 5)}; α = ({vn(eps_a, 5)}/{vn(b.Si)})×({vn(n)}/{vn(th_h, 5)}) = {a_txt}", alpha))
        if alpha > 1.0 / 3.0:
            steps.append(_step("Ứng suất thủy tĩnh", "pt 51, tr.50", "α > 1/3 → ứng suất thủy tĩnh là nén, pt 51 tự thỏa",
                               f"α = {a_txt} > 1/3", alpha, DAT, 1.0 / 3.0))
        else:
            Ca = 4.0 / 3.0 * ((alpha ** 2 + 1.0 / 3.0) ** 1.5 - alpha * (1 - alpha ** 2))
            shyd = 3 * b.G * b.Si ** 3 * th_h / n * Ca
            lim = HYD_MAX * b.G
            steps.append(_step("Cα", "pt 53, tr.50", "Cα = (4/3)·[(α² + 1/3)^1,5 − α·(1 − α²)]",
                               f"α = {vn(alpha, 4)}", Ca))
            steps.append(_step("Ứng suất thủy tĩnh σhyd", "pt 51–52, tr.50", "σhyd = 3·G·Si³·(θs/n)·Cα ≤ 2,25·G",
                               f"3×{vn(b.G)}×{vn(b.Si)}³×{vn(th_h, 5)}/{vn(n)}×{vn(Ca, 4)} = {vn(shyd)} ≤ {vn(lim)}",
                               shyd, _ok(shyd <= lim + 1e-12), lim))
    else:
        lhs = th_h / n
        rhs = 3 * eps_a / b.Si
        need = lhs >= rhs
        st = DAT if (not need or co_kiem_che_ngang) else KHONG_DAT
        steps.append(_step("Nâng mép / cần hệ kiềm chế ngang (gối không dán tấm thép ngoài)", "pt 68, tr.53",
                           "cần kiềm chế nếu θs/n ≥ 3·εa/Si",
                           f"{vn(lhs, 6)} {'≥' if need else '<'} 3×{vn(eps_a, 5)}/{vn(b.Si)} = {vn(rhs, 6)} → "
                           + ("cần hệ kiềm chế" + (" (đã có)" if co_kiem_che_ngang else " (chưa có)") if need
                              else "không cần"),
                           lhs, st, rhs))

    # Ổn định — pt 58–62
    if mau_so_59 is None:
        steps.append(_step("Ổn định", "pt 58–62, tr.51", "2A ≤ B; A theo pt 59", "—", None, CHUA_KIEM,
                           ghi_chu="⚠ pt 59 bản in mất mẫu số dưới 2,0L — không tự điền; "
                                   "chọn mau_so_59='W' nếu chủ trì chấp nhận diễn giải"))
        warn.append("pt 59 thiếu mẫu số: ổn định chưa kiểm")
    else:
        if mau_so_59 != "W":
            raise ValueError("mau_so_59 chỉ nhận None hoặc 'W'")
        warn.append("⚠ ổn định dùng diễn giải pt 59: √(1 + 2,0·L/W)")
        if b.shape == "tron":
            pairs = [("gối tròn, W = L = 0,8·D", CIRC_EQ * b.D, CIRC_EQ * b.D)]
        else:
            pairs = [("L, W", b.L, b.W)]
            if b.L > b.W:
                pairs.append(("hoán đổi L ↔ W (L > W)", b.W, b.L))
        for label, Lx, Wx in pairs:
            A = A59 * (b.hrt / Lx) / math.sqrt(1 + 2.0 * Lx / Wx)
            B = B60 / ((b.Si + B60_S) * (1 + Lx / (B60_W * Wx)))
            steps.append(_step(f"A, B — {label}", "pt 59–60, tr.51",
                               "A = 1,92·(hrt/L)/√(1 + 2,0·L/W) [⚠ diễn giải]; B = 2,67/[(Si + 2,0)·(1 + L/(4,0·W))]",
                               f"A = 1,92×({vn(b.hrt)}/{vn(Lx)})/√(1 + 2×{vn(Lx)}/{vn(Wx)}) = {vn(A, 4)}; "
                               f"B = 2,67/[({vn(b.Si)} + 2)×(1 + {vn(Lx)}/(4×{vn(Wx)}))] = {vn(B, 4)}", (A, B)))
            if 2 * A <= B + 1e-12:
                steps.append(_step(f"Ổn định — {label}", "pt 58, tr.51", "2A ≤ B → ổn định, không kiểm thêm",
                                   f"2×{vn(A, 4)} = {vn(2 * A, 4)} ≤ {vn(B, 4)}", 2 * A, DAT, B))
                continue
            den = (A - B) if cau_co_dinh_ngang else (2 * A - B)
            eq = "pt 62, tr.52" if cau_co_dinh_ngang else "pt 61, tr.51"
            f = "σs ≤ G·Si/(A − B)" if cau_co_dinh_ngang else "σs ≤ G·Si/(2A − B)"
            if den <= 0:
                steps.append(_step(f"Ổn định — {label}", eq, f, f"mẫu số = {vn(den, 4)} ≤ 0 → không giới hạn",
                                   sigma_s, DAT))
                continue
            lim = b.G * b.Si / den
            steps.append(_step(f"Ổn định — {label}", eq, f,
                               f"2A = {vn(2 * A, 4)} > B; {vn(sigma_s)} ≤ {vn(b.G)}×{vn(b.Si)}/{vn(den, 4)} = {vn(lim)}",
                               sigma_s, _ok(sigma_s <= lim + 1e-12), lim))

    steps += _reinforcement_steps(b, sigma_s, sig_cy)
    return dict(phuong_phap="B", dieu="7.5", hinh_hoc=b.dims_text(), Si=b.Si, n=n, hrt=b.hrt,
                sigma_s=sigma_s, sigma_L=sig_cy, buoc=steps, ket_luan=overall(steps), canh_bao=warn,
                phi=PHI)


# ---------------------------------------------------------------------------
# Phương pháp A — Điều 7.6 (gối chất dẻo cốt thép, xử lý như FGP)
# ---------------------------------------------------------------------------
def method_a(b, P_total, P_live, delta_S, co_ptfe=False, ngan_bien_dang_cat=False, h_tong=None,
             eps_layer=None):
    """Kiểm toán phương pháp A cho gối cốt thép.

    P_total: tổng phản lực TTGH sử dụng (N); P_live: phần hoạt tải, hệ số 1,0 (N).
    delta_S: biến dạng cắt lớn nhất TTGH sử dụng (mm).
    co_ptfe: có tấm PTFE / tấm trượt trên đỉnh (khoảng G rộng hơn, 7.6.2).
    h_tong: tổng chiều dày tấm gối (mm); mặc định hrt + (n_trong + 1)·hs.
    eps_layer: ứng biến nén một lớp trong (hoạt tải tức thời + tĩnh tải ban đầu) để kiểm lún 0,09·hri.
    """
    steps, n = _common_steps(b, True, G_RANGE_A[bool(co_ptfe)], "7.6.2, tr.55")
    warn = [b.si_step.get("ghi_chu")] if b.si_step.get("ghi_chu") else []
    r = b.Si ** 2 / n
    steps.append(_step("Phạm vi phương pháp A", "7.6.1, tr.54", "Si²/n < 22",
                       f"{vn(b.Si)}²/{vn(n)} = {vn(r)}", r, _ok(r < SI2_N_MAX), SI2_N_MAX))
    sigma_s, sigma_L = P_total / b.area, P_live / b.area
    k = SIGMA_A_BONUS if ngan_bien_dang_cat else 1.0
    ktxt = " ×1,10 (ngăn biến dạng cắt)" if ngan_bien_dang_cat else ""
    lim75 = SIGMA_A_GS * b.G * b.Si * k
    steps.append(_step("Ứng suất nén theo G·Si", "pt 75, tr.56", "σs ≤ 1,25·G·Si",
                       f"{vn(P_total)}/{vn(b.area)} = {vn(sigma_s)} ≤ 1,25×{vn(b.G)}×{vn(b.Si)}{ktxt} = {vn(lim75)}",
                       sigma_s, _ok(sigma_s <= lim75 + 1e-12), lim75))
    lim76 = SIGMA_A_MAX * k
    steps.append(_step("Ứng suất nén tuyệt đối", "pt 76, tr.57", "σs ≤ 8,6 MPa",
                       f"{vn(sigma_s)} ≤ 8,6{ktxt} = {vn(lim76)}", sigma_s, _ok(sigma_s <= lim76 + 1e-12), lim76))
    req = HRT_SHEAR * delta_S
    steps.append(_step("Biến dạng cắt", "pt 78, tr.57", "hrt ≥ 2·ΔS",
                       f"{vn(b.hrt)} ≥ 2×{vn(delta_S)} = {vn(req)}", b.hrt, _ok(b.hrt >= req - 1e-12), req))
    steps.append(_step("Chuyển vị xoay", "7.6.3.5, tr.58", "pt 81–84 chỉ cho CDP", "—", None, KHONG_AD,
                       ghi_chu="⚠ bản in không có công thức quay cho gối cốt thép theo phương pháp A"))
    if h_tong is None:
        h_tong = b.hrt + (b.n_inner + 1) * b.hs
        htxt = f"hrt + (n_trong + 1)·hs = {vn(b.hrt)} + {b.n_inner + 1}×{vn(b.hs)}"
    else:
        htxt = "nhập"
    if b.shape == "tron":
        lim = b.D / STAB_A_D
        ltxt = f"D/4 = {vn(lim)}"
    else:
        lim = min(b.L, b.W) / STAB_A_LW
        ltxt = f"min({vn(b.L)}/3, {vn(b.W)}/3) = {vn(lim)}"
    steps.append(_step("Ổn định", "7.6.3.6, tr.59", "tổng chiều dày ≤ min(L/3, W/3, D/4)",
                       f"{htxt} = {vn(h_tong)} ≤ {ltxt}", h_tong, _ok(h_tong <= lim + 1e-12), lim))
    if eps_layer is not None:
        d = eps_layer * b.hri
        lim = SETTLE_A * b.hri
        steps.append(_step("Lún một lớp trong", "7.6.3.3, tr.57", "δ ≤ 0,09·hri (bản in '009hri')",
                           f"{vn(eps_layer, 4)}×{vn(b.hri)} = {vn(d)} ≤ {vn(lim)}", d, _ok(d <= lim + 1e-12), lim))
    steps += _reinforcement_steps(b, sigma_s, sigma_L)
    return dict(phuong_phap="A", dieu="7.6", hinh_hoc=b.dims_text(), Si=b.Si, n=n, hrt=b.hrt,
                sigma_s=sigma_s, sigma_L=sigma_L, buoc=steps, ket_luan=overall(steps), canh_bao=warn,
                phi=PHI)


def format_report(r):
    """Văn bản báo cáo từng bước (dán vào thuyết minh)."""
    lines = [f"Gối chất dẻo cốt thép — TCVN 11823-14:2017 Điều {r['dieu']} (phương pháp {r['phuong_phap']}), "
             f"{r['hinh_hoc']}, φ = {vn(r['phi'])}"]
    for i, s in enumerate(r["buoc"], 1):
        lines.append(f"{i:2d}. {s['ten']} ({s['nguon']}): {s['cong_thuc']}")
        if s["thay_so"] != "—":
            extra = ""
            if isinstance(s["gia_tri"], (int, float)) and "=" not in s["thay_so"]:
                extra = f" = {vn(s['gia_tri'])}"
            lines.append(f"    {s['thay_so']}{extra}")
        if s["trang_thai"] != THONG_TIN or "gioi_han" in s:
            lines.append(f"    → {s['trang_thai']}")
        if s.get("ghi_chu"):
            lines.append(f"    {s['ghi_chu']}")
    lines.append(f"Kết luận: {r['ket_luan'].upper()}")
    for w in r["canh_bao"]:
        lines.append(f"Lưu ý: {w}")
    lines.append("Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ.")
    return "\n".join(lines)
