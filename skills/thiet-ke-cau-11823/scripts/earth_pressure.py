"""Áp lực đất ngang — TCVN 11823-3:2017, Điều 10.3, 10.5, 10.6 (tr.48–77);
động đất tường MSE giản lược — TCVN 11823-11:2017, Điều 10.7.1 (tr.56–58).

Nguồn duy nhất: references/phan-3-ap-luc-dat-va-khac.md (mục A.3, B.1–B.5, 10.5.7.1, 10.6.1,
10.6.4), references/phan-11-tuong-mse.md (mục G.6) và references/LOI-IN.md. Đã soi ảnh trang in:
tr.48 (10.3), tr.50 (pt 25–26, Hình 6), tr.76 (pt 45, Bảng 22–23) Phần 3; tr.56–58 (pt 18–24,
Hình 15) Phần 11.

Đơn vị nội bộ: N, mm, MPa; khối lượng riêng ρ (kg/m³) và g (m/s²) như bản in
(γ_s·g·z·10⁻⁹ ra MPa khi z tính bằng mm); góc: độ. Lực trên 1 mm bề rộng tường: N/mm (= kN/m);
mô men: N·mm/mm (= 10⁻³ kN·m/m).

Mỗi hàm trả dict có:
  "buoc":     danh sách bước {"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}
  "canh_bao": danh sách chuỗi ⚠ (lỗi in, cách hiểu, ngoài phạm vi bảng)
  "ket_luan": None (module này chỉ tính tải, không có điều kiện Đạt/Không đạt)

Phạm vi:
  k_o pt 23–24 (có OCR); k_a Coulomb pt 25–26 (δ, β, θ); k_p theo Hình 7/8 = R × k_p(đường cong
  δ/φ = −1, NHẬP TAY từ hình) với R tra bảng in trong hình (nội suy song tuyến); áp lực bị động
  đất dính pt 27; chất lỏng tương đương pt 28–30 + Bảng 21; biểu đồ p = k·γ_s·g·z (pt 22) có mực
  nước ngầm (10.3: ρ ngập nước + áp lực nước), hợp lực và cánh tay đòn; ES rải đều pt 38;
  LS pt 45 + Bảng 22, 23; AEP tường neo đất rời pt 31–32 (Hình 16); tường MSE động đất
  pt 18–24 (P_AE, P_IR giản lược).
  Mononobe–Okabe (k_AE, k_PE, P_AE, ΔP_AE) — NGOÀI BẢN IN: TCVN 11823 chỉ nêu tên phương pháp
  (Phần 11 Điều 6.5 tr.23; Điều 10.7.1 tr.56), không in công thức → cài theo công thức gốc
  (Mononobe 1929, Okabe 1926; dạng Seed & Whitman 1970 / AASHTO LRFD Phụ lục A11), mọi kết quả kèm ⚠.
  k_h (hệ số gia tốc ngang) NHẬP TAY: bản in không có quy tắc k_h = f(A) cho tường chắn/mố.
KHÔNG có:
  - Gợi ý k_h từ A (kiểu k_h = 0,5A): bản in không quy định (đã soi Phần 3 tr.49, Phần 11 tr.23, 56).
  - k_p tự động từ đường cong Hình 7/8 (đọc hình, phải nhập tay). Hàm kp_coulomb() là lời giải
    đóng của "phương pháp thử dần theo lăng thể trượt" phẳng mà 10.5.4 cho phép khi điều kiện khác
    Hình 7/8 — công thức KHÔNG in trong tiêu chuẩn, có ⚠ kèm theo, giới hạn δ ≤ φ_f/2.
  - Tường hẫng không trọng lực (10.5.6, Hình 9–15), AEP đất dính (10.5.7.2), tải tập trung/tuyến/
    dải 10.6.2–10.6.3, đầm nén 10.2, Bảng 20 (δ do người dùng tự chọn).
"""
import math

G = 9.81          # m/s², gia tốc trọng trường
RHO_W = 1000.0    # kg/m³, khối lượng riêng của nước (10.3 — bản in không ghi số, dùng giá trị thông dụng)

# ---------------------------------------------------------------------------
# Hệ số chiết giảm R của k_p theo δ/φ_f — bảng in trong Hình 7 và Hình 8 (tr.53–54)
# R_KP[φ_f] = (R tại δ/φ_f = −0,7, −0,6, …, 0,0)
# Hàng 45°, cột −0,2: Hình 7 in .339, Hình 8 in .276 → lấy .276 (LOI-IN Phần 3 mục 2).
# ---------------------------------------------------------------------------
R_KP_RATIOS = (-0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0)
R_KP = {
    10: (0.978, 0.962, 0.946, 0.929, 0.912, 0.898, 0.881, 0.864),
    15: (0.961, 0.934, 0.907, 0.881, 0.854, 0.830, 0.803, 0.775),
    20: (0.939, 0.901, 0.862, 0.824, 0.787, 0.752, 0.716, 0.678),
    25: (0.912, 0.860, 0.808, 0.759, 0.711, 0.666, 0.620, 0.574),
    30: (0.878, 0.811, 0.746, 0.686, 0.627, 0.574, 0.520, 0.467),
    35: (0.836, 0.752, 0.674, 0.603, 0.536, 0.475, 0.417, 0.362),
    40: (0.783, 0.682, 0.592, 0.512, 0.439, 0.375, 0.316, 0.262),
    45: (0.718, 0.600, 0.500, 0.414, 0.339, 0.276, 0.221, 0.174),
}

# Bảng 21 (tr.55) — γ_eq (kg/m³): (ngang bằng nghỉ, ngang bằng chủ động Δ/H = 1/240,
#                                   dốc β = 25° nghỉ, dốc β = 25° chủ động Δ/H = 1/240)
GAMMA_EQ = {
    "loose": (880, 640, 1040, 800),    # Cát hoặc sỏi cuội xốp
    "medium": (800, 560, 960, 720),    # Cát hoặc sỏi cuội vừa
    "dense": (720, 480, 880, 640),     # Cát hoặc cuội sỏi chặt
}
GAMMA_EQ_MIN = 480.0      # 10.5.5: γ_eq không nhỏ hơn 480 kg/m³
GAMMA_EQ_HMAX = 6000.0    # 10.5.5: Bảng 21 dùng cho tường cao không quá 6000 mm

# Bảng 22 (tr.76) — mố vuông góc: chiều cao tường (mm) → h_eq (mm); dòng cuối là "≥ 6000"
HEQ_ABUTMENT = ((1500, 1200), (3000, 900), (6000, 600))
# Bảng 23 (tr.76) — tường chắn song song chiều xe chạy: {khoảng cách lưng tường–lề xe (mm): bảng}
HEQ_PARALLEL = {
    0: ((1500, 1500), (3000, 1050), (6000, 600)),
    300: ((1500, 600), (3000, 600), (6000, 600)),   # cột "300 mm hoặc hơn"
}

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
W_THETA = ("θ đo từ phương ngang phía TƯỜNG tới lưng tường (Hình 6, tr.50): θ = 90° lưng đứng; "
           "θ < 90° lưng ngả về phía tường (đất đè lên lưng); θ > 90° lưng nhô sang phía đất. "
           "Cách hiểu này kiểm bằng lời giải lăng thể trượt Coulomb.")


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _lerp(x, x0, x1, y0, y1):
    return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def _res(steps, warn, **kw):
    d = dict(kw)
    d.update({"buoc": steps, "canh_bao": warn, "ket_luan": None})
    return d


def _sin(a):
    return math.sin(math.radians(a))


# ---------------------------------------------------------------------------
# Hệ số áp lực
# ---------------------------------------------------------------------------
def ko(phi, OCR=1.0):
    """k_o — pt 23 (cố kết bình thường) hoặc pt 24 (quá cố kết, OCR > 1), tr.49–50. φ'_f (độ)."""
    if not 0 < phi < 90:
        raise ValueError("φ'_f phải trong (0°, 90°)")
    if OCR < 1:
        raise ValueError("OCR phải ≥ 1")
    steps, warn = [], []
    s = _sin(phi)
    if OCR == 1:
        k = _step(steps, "pt 23, tr.49", f"k_o = 1 − sin φ'_f = 1 − sin {phi:g}°", 1 - s)
    else:
        k = _step(steps, "pt 24, tr.50",
                  f"k_o = (1 − sin φ'_f)·OCR^(sin φ'_f) = (1 − sin {phi:g}°)·{OCR:g}^{s:.4f}",
                  (1 - s) * OCR ** s)
    return _res(steps, warn, k=k)


def ka_coulomb(phi, delta=0.0, beta=0.0, theta=90.0):
    """k_a Coulomb — pt 25, 26 (tr.50). Góc (độ): φ'_f, δ (Bảng 20), β mặt đất đắp, θ lưng tường.

    Đơn giản hóa: δ = β = 0, θ = 90° → k_a = tan²(45° − φ/2) (Rankine).
    """
    if not 0 < phi < 90:
        raise ValueError("φ'_f phải trong (0°, 90°)")
    if beta > phi:
        raise ValueError(f"β = {beta:g}° > φ'_f = {phi:g}°: căn trong pt 26 âm, Coulomb không áp dụng "
                         "(dùng phương pháp thử dần Culmann, 10.5.3)")
    if theta - delta <= 0 or theta + beta >= 180 or theta <= 0:
        raise ValueError("Góc θ, δ, β ngoài miền xác định của pt 25–26")
    steps, warn = [], []
    num = _sin(phi + delta) * _sin(phi - beta)
    den = _sin(theta - delta) * _sin(theta + beta)
    Gam = _step(steps, "pt 26, tr.50",
                f"Γ = [1 + √(sin(φ+δ)·sin(φ−β) / (sin(θ−δ)·sin(θ+β)))]², φ={phi:g}°, δ={delta:g}°, "
                f"β={beta:g}°, θ={theta:g}°", (1 + math.sqrt(num / den)) ** 2)
    k = _step(steps, "pt 25, tr.50", "k_a = sin²(θ + φ'_f) / {Γ·[sin²θ·sin(θ − δ)]}",
              _sin(theta + phi) ** 2 / (Gam * _sin(theta) ** 2 * _sin(theta - delta)))
    if theta != 90:
        warn.append(W_THETA)
    if delta > phi:
        warn.append(f"δ = {delta:g}° > φ'_f: kiểm lại δ theo Bảng 20 (tr.51).")
    return _res(steps, warn, k=k, Gamma=Gam)


def kp_reduction(phi, delta_ratio):
    """R của k_p theo bảng in trong Hình 7/8 (tr.53–54); nội suy song tuyến tính.

    phi: φ_f (độ) trong [10, 45]; delta_ratio: δ/φ_f trong [−0,7; 0].
    Trả (R, cảnh báo). Ngoài bảng → ValueError (phải nhập R tay).
    """
    if not 10 <= phi <= 45:
        raise ValueError(f"φ_f = {phi:g}° ngoài bảng R (10–45°): nhập R tay")
    if not -0.7 - 1e-9 <= delta_ratio <= 1e-9:
        raise ValueError(f"δ/φ_f = {delta_ratio:g} ngoài bảng R (−0,7…0): nhập R tay "
                         "(δ/φ_f = −1 thì R = 1, chính là đường cong trên hình)")
    warn = []
    phis = sorted(R_KP)
    p0 = max(p for p in phis if p <= phi)
    p1 = min(p for p in phis if p >= phi)
    r = min(max(delta_ratio, -0.7), 0.0)
    i0 = max(i for i, x in enumerate(R_KP_RATIOS) if x <= r + 1e-9)
    i1 = min(i for i, x in enumerate(R_KP_RATIOS) if x >= r - 1e-9)
    x0, x1 = R_KP_RATIOS[i0], R_KP_RATIOS[i1]

    def row(p):
        return _lerp(r, x0, x1, R_KP[p][i0], R_KP[p][i1])

    R = _lerp(phi, p0, p1, row(p0), row(p1))
    if p0 != p1 or i0 != i1:
        warn.append(f"R nội suy tuyến tính trong bảng Hình 7/8 (φ_f = {phi:g}°, δ/φ_f = {delta_ratio:g}); "
                    "bản in không nêu cách nội suy.")
    if phi == 45 and abs(r + 0.2) < 0.05:
        warn.append("Ô φ_f = 45°, δ/φ_f = −0,2: Hình 7 in .339, Hình 8 in .276 — dùng 0,276 (LOI-IN, đã soi ảnh).")
    return R, warn


def kp_figure(kp_curve, phi=None, delta_ratio=None, R=None):
    """k_p = R × k_p(đường cong δ/φ_f = −1) theo Hình 7 / Hình 8 (Điều 10.5.4, tr.51–54).

    kp_curve: đọc tay từ Hình 7 (tường nghiêng/đứng, đắp bằng) hoặc Hình 8 (tường đứng, đắp dốc).
    R: nhập tay; nếu None thì tra bảng R theo (phi, delta_ratio).
    """
    if kp_curve <= 0:
        raise ValueError("k_p đọc từ hình phải > 0")
    steps, warn = [], []
    _step(steps, "Hình 7/8, tr.53–54", "k_p đường cong δ/φ_f = −1 (đọc tay từ hình)", float(kp_curve))
    if R is None:
        if phi is None or delta_ratio is None:
            raise ValueError("Cần R hoặc (φ_f, δ/φ_f) để tra bảng R")
        R, w = kp_reduction(phi, delta_ratio)
        warn += w
        _step(steps, "bảng R trong Hình 7/8, tr.53–54", f"R(φ_f = {phi:g}°, δ/φ_f = {delta_ratio:g})", R)
    else:
        _step(steps, "Hình 7/8, tr.53–54", "R nhập tay", float(R))
        warn.append("R nhập tay — kiểm lại theo bảng trong Hình 7/8.")
    k = _step(steps, "Hình 7/8, tr.53–54", "k_p = R × k_p(δ/φ_f = −1)", R * kp_curve)
    return _res(steps, warn, k=k, R=R)


def kp_coulomb(phi, delta=0.0, beta=0.0, theta=90.0):
    """k_p theo lăng thể trượt phẳng (Coulomb) — dạng đóng của "phương pháp thử dần theo lăng thể
    trượt" mà 10.5.4 (tr.51) cho phép khi điều kiện khác Hình 7/8.

    ⚠ Công thức KHÔNG in trong TCVN 11823-3:2017. Quy ước góc như pt 25–26 (θ đo từ phương ngang
    phía tường). k_p = sin²(θ − φ) / {sin²θ·sin(θ + δ)·[1 − √(sin(φ+δ)sin(φ+β)/(sin(θ+δ)sin(θ+β)))]²}
    """
    if not 0 < phi < 90:
        raise ValueError("φ_f phải trong (0°, 90°)")
    num = _sin(phi + delta) * _sin(phi + beta)
    den = _sin(theta + delta) * _sin(theta + beta)
    if den <= 0 or num < 0 or num >= den:
        raise ValueError("Góc ngoài miền xác định của lời giải Coulomb bị động")
    steps, warn = [], []
    k = _step(steps, "10.5.4, tr.51 (lăng thể trượt phẳng)",
              f"k_p Coulomb, φ={phi:g}°, δ={delta:g}°, β={beta:g}°, θ={theta:g}°",
              _sin(theta - phi) ** 2 / (_sin(theta) ** 2 * _sin(theta + delta) * (1 - math.sqrt(num / den)) ** 2))
    warn.append("k_p Coulomb (lăng thể phẳng) KHÔNG có công thức in trong bản tiêu chuẩn; 10.5.4 dẫn Hình 7/8 "
                 "(mặt trượt xoắn ốc lôgarit). Dùng để so sánh/sơ bộ; ưu tiên kp_figure().")
    if delta > phi / 2 + 1e-9:
        warn.append(f"δ = {delta:g}° > φ_f/2 = {phi / 2:g}°: 10.5.4 (tr.51) — góc ma sát tường khi dùng "
                    "phương pháp thử dần không nên lớn hơn φ_f/2.")
    if theta != 90:
        warn.append(W_THETA)
    return _res(steps, warn, k=k)


def resolve_inclined(P, delta=0.0, theta=90.0):
    """Tách hợp lực P (nghiêng δ so với pháp tuyến lưng tường, Hình 6) thành thành phần ngang/đứng.

    P_h = P·sin(θ − δ), P_v = P·cos(θ − δ) (θ = 90° → P·cos δ, P·sin δ).
    """
    return P * _sin(theta - delta), P * math.cos(math.radians(theta - delta))


# ---------------------------------------------------------------------------
# Chất lỏng tương đương (Rankine) — Điều 10.5.5
# ---------------------------------------------------------------------------
def gamma_eq_table(soil, backfill="level", state="active"):
    """γ_eq (kg/m³) theo Bảng 21 (tr.55). soil: loose/medium/dense; backfill: level/slope25;
    state: at-rest/active (Δ/H = 1/240)."""
    if soil not in GAMMA_EQ:
        raise ValueError(f"soil phải trong {sorted(GAMMA_EQ)}")
    col = {("level", "at-rest"): 0, ("level", "active"): 1,
           ("slope25", "at-rest"): 2, ("slope25", "active"): 3}.get((backfill, state))
    if col is None:
        raise ValueError("backfill ∈ {level, slope25}; state ∈ {at-rest, active}")
    return float(GAMMA_EQ[soil][col])


def equivalent_fluid(gamma_eq, H, beta=0.0, from_table=False, g=G):
    """Chất lỏng tương đương: p = γ_eq·g·z·10⁻⁹ (pt 28), P_h (pt 30), P_v = P_h·tan β (pt 29). H mm."""
    if H <= 0:
        raise ValueError("H phải > 0")
    steps, warn = [], []
    if gamma_eq < GAMMA_EQ_MIN:
        raise ValueError(f"γ_eq = {gamma_eq:g} < {GAMMA_EQ_MIN:g} kg/m³ (10.5.5, tr.55)")
    if from_table and H > GAMMA_EQ_HMAX:
        warn.append(f"H = {H:g} mm > 6000 mm: Bảng 21 chỉ dùng cho tường cao không quá 6000 mm (10.5.5).")
    if from_table and beta not in (0, 25):
        warn.append("Bảng 21 chỉ có đắp ngang bằng và β = 25°; bản in không cho nội suy.")
    warn.append("10.5.5: chỉ áp dụng khi đất đắp thoát nước được; nếu không, dùng 10.3, 10.5.1, 10.5.3.")
    p = _step(steps, "pt 28, tr.55", f"p(đáy) = γ_eq·g·H·10⁻⁹ = {gamma_eq:g}×{g:g}×{H:g}×10⁻⁹ (MPa)",
              gamma_eq * g * H * 1e-9)
    Ph = _step(steps, "pt 30, tr.55", "P_h = 0,5·γ_eq·g·H²·10⁻⁹ (N/mm)", 0.5 * gamma_eq * g * H ** 2 * 1e-9)
    Pv = _step(steps, "pt 29, tr.55", f"P_v = P_h·tan β, β = {beta:g}° (N/mm)", Ph * math.tan(math.radians(beta)))
    y = _step(steps, "10.5.5, tr.55", "điểm đặt H/3 trên đáy tường (mm)", H / 3)
    return _res(steps, warn, p=p, P_h=Ph, P_v=Pv, y=y)


# ---------------------------------------------------------------------------
# Tải chất thêm
# ---------------------------------------------------------------------------
def surcharge_es(ks, qs):
    """ES rải đều: Δp = k_s·q_s (pt 38, tr.70). q_s (MPa)."""
    steps = []
    dp = _step(steps, "pt 38, tr.70", f"Δp = k_s·q_s = {ks:.4f}×{qs:g} (MPa)", ks * qs)
    return _res(steps, ["10.6.1: k_s = k_a (chủ động) hoặc k_o (tĩnh)."], dp=dp)


def _table_interp(tab, x):
    if x <= tab[0][0]:
        return float(tab[0][1])
    for (x0, y0), (x1, y1) in zip(tab, tab[1:]):
        if x <= x1:
            return _lerp(x, x0, x1, y0, y1)
    return float(tab[-1][1])


def heq_ls(H, kind="abutment", dist=0.0):
    """h_eq (mm) của hoạt tải chất thêm — Bảng 22 (mố vuông góc) / Bảng 23 (tường song song chiều xe)
    (tr.76), nội suy tuyến tính. H: chiều cao tường (mm); dist: lưng tường tới lề xe chạy (mm)."""
    if H <= 0:
        raise ValueError("H phải > 0")
    steps, warn = [], []
    if H < 1500:
        warn.append(f"H = {H:g} mm < 1500 mm: ngoài Bảng 22/23 — lấy giá trị dòng 1500 mm (không ngoại suy).")
    if kind == "abutment":
        h = _step(steps, "Bảng 22, tr.76", f"h_eq mố vuông góc, H = {H:g} mm (nội suy)",
                  _table_interp(HEQ_ABUTMENT, H))
    elif kind == "parallel":
        if dist < 0:
            raise ValueError("dist phải ≥ 0")
        h0 = _table_interp(HEQ_PARALLEL[0], H)
        h3 = _table_interp(HEQ_PARALLEL[300], H)
        if 0 < dist < 300:
            warn.append("Khoảng cách 0 < d < 300 mm: nội suy tuyến tính giữa hai cột Bảng 23 "
                        "(tr.76: \"phải sử dụng nội suy tuyến tính cho các giá trị trung gian\").")
        h = _step(steps, "Bảng 23, tr.76",
                  f"h_eq tường song song chiều xe, H = {H:g} mm, lưng tường–lề xe = {dist:g} mm",
                  _lerp(min(dist, 300.0), 0.0, 300.0, h0, h3))
    else:
        raise ValueError("kind phải là 'abutment' (Bảng 22) hoặc 'parallel' (Bảng 23)")
    warn.append("10.6.4: LS áp dụng khi xe chạy trong khoảng H/2 tính từ lưng tường.")
    return _res(steps, warn, heq=h)


def surcharge_ls(k, rho, heq, g=G):
    """LS: Δp = k·γ_s·g·h_eq·10⁻⁹ (pt 45, tr.76). ρ khối lượng riêng TỔNG (kg/m³), h_eq (mm)."""
    steps = []
    dp = _step(steps, "pt 45, tr.76", f"Δp = k·γ_s·g·h_eq·10⁻⁹ = {k:.4f}×{rho:g}×{g:g}×{heq:g}×10⁻⁹ (MPa)",
               k * rho * g * heq * 1e-9)
    return _res(steps, [], dp=dp)


# ---------------------------------------------------------------------------
# Biểu đồ áp lực và hợp lực
# ---------------------------------------------------------------------------
def _trap(p1, p2, z1, z2, H):
    """Hợp lực (N/mm) và cao độ điểm đặt trên đáy (mm) của biểu đồ hình thang p1 (z1) → p2 (z2)."""
    L = z2 - z1
    P = 0.5 * (p1 + p2) * L
    if P == 0:
        return 0.0, 0.0
    zc = z1 + L * (p1 + 2 * p2) / (3 * (p1 + p2))
    return P, H - zc


def lateral_resultant(k, rho, H, Dw=None, rho_sat=None, rho_w=RHO_W, qs=0.0, ks=None,
                      heq=0.0, k_ls=None, c=0.0, g=G):
    """Biểu đồ áp lực ngang và hợp lực trên 1 mm bề rộng tường.

    EH: p = k·γ_s·g·z·10⁻⁹ (pt 22, tr.49); dưới mực nước ngầm Dw dùng ρ ngập nước = ρ_sat − ρ_w và
        cộng áp lực nước u = ρ_w·g·(z − Dw)·10⁻⁹ (10.3, tr.48).
    ES: Δp = k_s·q_s (pt 38), k_s mặc định = k.  LS: Δp = k·γ_s·g·h_eq·10⁻⁹ (pt 45), k_ls mặc định = k.
    Bị động đất dính: + 2c·√k_p (pt 27) khi c > 0.
    Đơn vị: ρ kg/m³; H, Dw, heq mm; qs, c MPa. Trả "P" (N/mm), "y" (mm, từ đáy), "M" (N·mm/mm),
    "thanh_phan" [{"ten","loai","P","y"}], "bieu_do" [(z, p_dat, u, p_tong)].
    """
    if H <= 0 or k <= 0 or rho <= 0:
        raise ValueError("H, k, ρ phải > 0")
    steps, warn = [], []
    ks = k if ks is None else ks
    k_ls = k if k_ls is None else k_ls
    wet = Dw is not None and Dw < H
    if Dw is not None and Dw < 0:
        raise ValueError("Dw phải ≥ 0 (đo từ mặt đất đắp xuống)")
    rs = rho if rho_sat is None else rho_sat
    comps = []

    def add(ten, loai, P, y):
        if P:
            comps.append({"ten": ten, "loai": loai, "P": P, "y": y})

    if not wet:
        p_b = _step(steps, "pt 22, tr.49", f"p(z = H) = k·γ_s·g·H·10⁻⁹ = {k:.4f}×{rho:g}×{g:g}×{H:g}×10⁻⁹ (MPa)",
                    k * rho * g * H * 1e-9)
        P, y = _trap(0.0, p_b, 0.0, H, H)
        add("EH đất (tam giác)", "EH", P, y)
        bd = [(0.0, 0.0, 0.0), (H, p_b, 0.0)]
    else:
        rsub = _step(steps, "10.3, tr.48", f"ρ' ngập nước = ρ_sat − ρ_w = {rs:g} − {rho_w:g} (kg/m³)", rs - rho_w)
        if rsub <= 0:
            raise ValueError("ρ_sat phải > ρ_w")
        p_w = _step(steps, "pt 22, tr.49", f"p(z = Dw = {Dw:g}) = k·γ_s·g·Dw·10⁻⁹ (MPa)", k * rho * g * Dw * 1e-9)
        p_b = _step(steps, "pt 22 + 10.3", f"p(z = H) = p(Dw) + k·ρ'·g·(H − Dw)·10⁻⁹ (MPa)",
                    p_w + k * rsub * g * (H - Dw) * 1e-9)
        u_b = _step(steps, "10.3, tr.48", f"u(z = H) = ρ_w·g·(H − Dw)·10⁻⁹ (MPa)", rho_w * g * (H - Dw) * 1e-9)
        P, y = _trap(0.0, p_w, 0.0, Dw, H)
        add("EH đất trên mực nước", "EH", P, y)
        P, y = _trap(p_w, p_b, Dw, H, H)
        add("EH đất dưới mực nước (ρ')", "EH", P, y)
        P, y = _trap(0.0, u_b, Dw, H, H)
        add("Áp lực nước (10.3)", "WA", P, y)
        bd = [(0.0, 0.0, 0.0), (Dw, p_w, 0.0), (H, p_b, u_b)]
        if rho_sat is None:
            warn.append("Không nhập ρ_sat: lấy ρ_sat = ρ (thiên về an toàn chưa chắc; nên nhập ρ_sat).")
    if c > 0:
        dpc = _step(steps, "pt 27, tr.52", f"bị động đất dính: 2c·√k_p = 2×{c:g}×√{k:.4f} (MPa)", 2 * c * math.sqrt(k))
        add("Lực dính 2c√k_p (pt 27)", "EH", dpc * H, H / 2)
        bd = [(z, p + dpc, u) for z, p, u in bd]
    if qs:
        dp = _step(steps, "pt 38, tr.70", f"ES: Δp = k_s·q_s = {ks:.4f}×{qs:g} (MPa)", ks * qs)
        add("ES rải đều (pt 38)", "ES", dp * H, H / 2)
        bd = [(z, p + dp, u) for z, p, u in bd]
    if heq:
        dp = _step(steps, "pt 45, tr.76", f"LS: Δp = k·γ_s·g·h_eq·10⁻⁹ = {k_ls:.4f}×{rho:g}×{g:g}×{heq:g}×10⁻⁹ (MPa)",
                   k_ls * rho * g * heq * 1e-9)
        add("LS hoạt tải chất thêm (pt 45)", "LS", dp * H, H / 2)
        bd = [(z, p + dp, u) for z, p, u in bd]
    Ptot = sum(cp["P"] for cp in comps)
    M = sum(cp["P"] * cp["y"] for cp in comps)
    y = M / Ptot if Ptot else 0.0
    _step(steps, "tổng hợp", "P = Σ P_i (N/mm = kN/m)", Ptot)
    _step(steps, "tổng hợp", "y = Σ P_i·y_i / P, tính từ đáy tường (mm)", y)
    _step(steps, "tổng hợp", "M đáy = P·y (N·mm/mm)", M)
    return _res(steps, warn, P=Ptot, y=y, M=M, thanh_phan=comps,
                bieu_do=[(z, p, u, p + u) for z, p, u in bd])


# ---------------------------------------------------------------------------
# AEP tường neo, đất rời — Điều 10.5.7.1
# ---------------------------------------------------------------------------
def aep_cohesionless(ka, rho_eff, H, H1, Hn1=None, g=G):
    """Áp lực đất biểu kiến tường neo trong đất rời (pt 31–32, Hình 16, tr.63–64).

    Hn1 None → 1 tầng neo (pt 31): p_a = k_a·γ'_s·g·H·10⁻⁹; biểu đồ: tam giác 0 → 2H₁/3, hằng,
    giảm về 0 trên 2(H − H₁)/3 cuối.
    Hn1 có → nhiều tầng neo (pt 32): p_a = k_a·γ'_s·g·H²·10⁻⁹/(1,5H − 0,5H₁ − 0,5H_(n+1));
    giảm về 0 trên 2H_(n+1)/3 cuối. H, H1, Hn1 mm; ρ' kg/m³.
    """
    if not 0 < H1 < H:
        raise ValueError("Cần 0 < H₁ < H")
    steps, warn = [], []
    warn.append("pt 31–32 in P_a và γ'_s, danh sách ký hiệu in p_a và γ_s \"có hiệu\" (LOI-IN phan-3 mục 5): "
                "dùng khối lượng riêng có hiệu.")
    if Hn1 is None:
        pa = _step(steps, "pt 31, tr.63", f"p_a = k_a·γ'_s·g·H·10⁻⁹ = {ka:.4f}×{rho_eff:g}×{g:g}×{H:g}×10⁻⁹ (MPa)",
                   ka * rho_eff * g * H * 1e-9)
        z1, z2 = 2 * H1 / 3, H - 2 * (H - H1) / 3
    else:
        if not 0 < Hn1 < H - H1:
            raise ValueError("Cần 0 < H_(n+1) < H − H₁")
        den = 1.5 * H - 0.5 * H1 - 0.5 * Hn1
        pa = _step(steps, "pt 32, tr.63",
                   f"p_a = k_a·γ'_s·g·H²·10⁻⁹/(1,5H − 0,5H₁ − 0,5H_(n+1)), mẫu = {den:g} mm (MPa)",
                   ka * rho_eff * g * H ** 2 * 1e-9 / den)
        z1, z2 = 2 * H1 / 3, H - 2 * Hn1 / 3
    if z2 < z1:
        raise ValueError("Hình học neo không tạo được đoạn p_a hằng (kiểm H₁, H_(n+1))")
    pts = [(0.0, 0.0), (z1, pa), (z2, pa), (H, 0.0)]
    P = M = 0.0
    for (za, pa_), (zb, pb_) in zip(pts, pts[1:]):
        f, y = _trap(pa_, pb_, za, zb, H)
        P += f
        M += f * y
    _step(steps, "Hình 16, tr.64", "tổng lực biểu đồ (N/mm)", P)
    y = _step(steps, "Hình 16, tr.64", "điểm đặt hợp lực trên đáy hố đào (mm)", M / P)
    return _res(steps, warn, pa=pa, P=P, y=y, bieu_do=pts)


# ---------------------------------------------------------------------------
# Động đất — tường MSE, phương pháp giản lược (Phần 11, Điều 10.7.1)
# ---------------------------------------------------------------------------
def mse_seismic(A, rho, H, gamma_EQ=1.0, beta=0.0, g=G):
    """A_m (pt 18), P_AE (pt 19, đắp bằng), P_IR (pt 20 hoặc 21–24) — TCVN 11823-11, tr.56–58.

    ρ kg/m³; H mm. Lực N/mm (đã gồm γ_EQ). P_AE đặt tại 0,6H, P_IR tại trọng tâm khối động (Hình 15).
    Tổ hợp ổn định ngoài: lực tĩnh + P_IR + 0,5·P_AE.
    """
    if A <= 0 or H <= 0:
        raise ValueError("A, H phải > 0")
    steps, warn = [], []
    Am = _step(steps, "pt 18, P11 tr.56", f"A_m = (1,45 − A)·A = (1,45 − {A:g})×{A:g}", (1.45 - A) * A)
    if A > 0.29:
        warn.append(f"A = {A:g} > 0,29: pt 18 không áp dụng khi gia tốc nền dự kiến lớn hơn 0,29g (P11 tr.56).")
    out = {"A_m": Am, "P_AE": None, "y_AE": None}
    if beta == 0:
        PAE = _step(steps, "pt 19, P11 tr.56", "P_AE = 0,375·γ_EQ·A_m·g·γ_s·H²·10⁻⁹ (N/mm)",
                    0.375 * gamma_EQ * Am * g * rho * H ** 2 * 1e-9)
        PIR = _step(steps, "pt 20, P11 tr.56", "P_IR = 0,5·γ_EQ·A_m·g·γ_s·H²·10⁻⁹ (N/mm)",
                    0.5 * gamma_EQ * Am * g * rho * H ** 2 * 1e-9)
        warn.append("pt 20 (P11 tr.56) in vế trái \"P_AE\" lần hai; theo câu dẫn đây là P_IR (LOI-IN phan-11-mo-tru mục 4).")
        yIR = H / 2
        out.update(P_AE=PAE, y_AE=_step(steps, "Hình 15a, P11 tr.58", "điểm đặt P_AE = 0,6H (mm)", 0.6 * H))
        H2 = H
    else:
        t = math.tan(math.radians(beta))
        if 0.5 * t >= 1:
            raise ValueError("β quá dốc: 1 − 0,5·tan β ≤ 0 trong pt 21")
        H2 = _step(steps, "pt 21, P11 tr.56", f"H₂ = H + 0,5H·tan β/(1 − 0,5 tan β), β = {beta:g}° (mm)",
                   H + 0.5 * H * t / (1 - 0.5 * t))
        Pir = _step(steps, "pt 23, P11 tr.57", "P_ir = 0,5·γ_EQ·A_m·g·γ_s·H₂·H·10⁻⁹ (N/mm)",
                    0.5 * gamma_EQ * Am * g * rho * H2 * H * 1e-9)
        Pis = _step(steps, "pt 24, P11 tr.57", "P_is = 0,125·γ_EQ·A_m·g·γ_s·H₂²·tan β·10⁻⁹ (N/mm)",
                    0.125 * gamma_EQ * Am * g * rho * H2 ** 2 * t * 1e-9)
        PIR = _step(steps, "pt 22, P11 tr.57", "P_IR = P_ir + P_is (N/mm)", Pir + Pis)
        yIR = (Pir * H / 2 + Pis * (H + (H2 - H) / 3)) / PIR
        warn.append("Đắp dốc: bản in không cho công thức giản lược của P_AE (chỉ pt 19 cho đắp bằng); P_AE theo "
                    "Mononobe–Okabe đặt tại 0,6H₂ (Hình 15b) — module không tính, cần nhập riêng.")
        warn.append("Điểm đặt P_IR = trọng tâm tổ hợp: P_ir tại H/2, P_is tại H + (H₂ − H)/3 (khối tam giác "
                    "rộng 0,5H₂) — cách hiểu theo Hình 15b.")
    yIR = _step(steps, "Hình 15, P11 tr.58", "điểm đặt P_IR trên đáy tường (mm)", yIR)
    warn.append("γ_EQ đã nằm trong pt 19–24; ổn định ngoài: tĩnh + P_IR + 50 % P_AE (10.7.1, P11 tr.56).")
    out.update(P_IR=PIR, y_IR=yIR, H2=H2)
    return _res(steps, warn, **out)


# ---------------------------------------------------------------------------
# Mononobe–Okabe — NGOÀI BẢN IN (bản in chỉ nêu tên phương pháp)
# ---------------------------------------------------------------------------
MO_LABEL = "M-O (ngoài bản in)"
W_MO = ("Công thức M-O không có trong bản in TCVN 11823:2017 (chỉ nêu tên phương pháp ở Điều 6.5 Phần 11, "
        "tr.23 và Điều 10.7.1 Phần 11, tr.56) — lấy theo công thức gốc Mononobe–Okabe (Mononobe 1929, "
        "Okabe 1926; dạng Seed & Whitman 1970 / AASHTO LRFD Phụ lục A11); kỹ sư kiểm chứng.")
W_MO_KH = ("k_h ở đây là hệ số gia tốc ngang động đất (nhập tay; bản in không có quy tắc k_h theo A cho tường/mố), "
           "KHÔNG phải k_h \"hệ số áp lực ngang\" của pt 22 (Phần 3 tr.49).")
W_MO_KV = "k_v > 0 hiểu là gia tốc đứng hướng lên (giảm trọng lượng hữu hiệu, nhân (1 − k_v)); k_v < 0 là hướng xuống."
W_MO_Y = ("Điểm đặt: P_A tại H/3 (Phần 3 Điều 10.5.1, tr.49); ΔP_AE tại 0,6H — GIẢ THIẾT theo Seed & Whitman "
          "(1970), bản in không quy định cho tường/mố (0,6H chỉ in cho tường MSE, Hình 15 Phần 11 tr.58).")
W_MO_RED = ("Điều 6.5 Phần 11 (tr.23) cho phép chiết giảm tải ngang động đất M-O khi tường được phép trượt (đủ 3 "
            "điều kiện) nhưng KHÔNG cho cách tính — module không chiết giảm.")


def _mo_angles(phi, theta, kh, kv):
    if not 0 < phi < 90:
        raise ValueError("φ'_f phải trong (0°, 90°)")
    if kh < 0:
        raise ValueError("k_h phải ≥ 0")
    if kv >= 1:
        raise ValueError("k_v phải < 1")
    if not 0 < theta < 180:
        raise ValueError("θ phải trong (0°, 180°)")
    th_mo = math.degrees(math.atan(kh / (1 - kv)))
    omega = 90.0 - theta          # góc lưng tường so với phương đứng (quy đổi từ θ của pt 25: ω = 90° − θ)
    return th_mo, omega


def _cos(a):
    return math.cos(math.radians(a))


def kae_mononobe_okabe(phi, delta=0.0, beta=0.0, theta=90.0, kh=0.0, kv=0.0):
    """k_AE chủ động Mononobe–Okabe — NGOÀI BẢN IN (TCVN 11823 chỉ nêu tên, Phần 11 Điều 6.5 tr.23).

    θ_MO = arctan[k_h/(1 − k_v)]; ω = 90° − θ (θ theo quy ước pt 25, đo từ phương ngang phía tường);
    k_AE = cos²(φ − θ_MO − ω) / {cos θ_MO·cos²ω·cos(δ + ω + θ_MO)·
           [1 + √(sin(φ + δ)·sin(φ − θ_MO − β) / (cos(δ + ω + θ_MO)·cos(β − ω)))]²}
    k_h = k_v = 0 → trùng k_a Coulomb pt 25–26. Lỗi khi φ − θ_MO − β < 0 (căn âm).
    """
    th, om = _mo_angles(phi, theta, kh, kv)
    if phi - th - beta < -1e-12:
        raise ValueError(f"φ − θ_MO − β = {phi:g} − {th:.3f} − {beta:g} = {phi - th - beta:.3f}° < 0: căn trong "
                         "M-O âm (gia tốc quá lớn hoặc đắp quá dốc) — không có lời giải M-O")
    c1 = _cos(delta + om + th)
    c2 = _cos(beta - om)
    if c1 <= 0 or c2 <= 0:
        raise ValueError("Góc δ, β, θ, θ_MO ngoài miền xác định của M-O")
    steps, warn = [], [W_MO]
    _step(steps, MO_LABEL, f"θ_MO = arctan[k_h/(1 − k_v)] = arctan[{kh:g}/(1 − {kv:g})] (độ)", th)
    _step(steps, MO_LABEL, f"ω = 90° − θ = 90 − {theta:g} (góc lưng tường so với phương đứng, độ)", om)
    root = math.sqrt(max(0.0, _sin(phi + delta) * _sin(phi - th - beta)) / (c1 * c2))
    Gam = _step(steps, MO_LABEL,
                f"Γ_AE = [1 + √(sin(φ+δ)·sin(φ−θ_MO−β) / (cos(δ+ω+θ_MO)·cos(β−ω)))]², φ={phi:g}°, δ={delta:g}°, "
                f"β={beta:g}°", (1 + root) ** 2)
    k = _step(steps, MO_LABEL, "k_AE = cos²(φ − θ_MO − ω) / [cos θ_MO·cos²ω·cos(δ + ω + θ_MO)·Γ_AE]",
              _cos(phi - th - om) ** 2 / (_cos(th) * _cos(om) ** 2 * c1 * Gam))
    warn.append(W_MO_KH)
    if kv:
        warn.append(W_MO_KV)
    if theta != 90:
        warn.append(W_THETA)
    if delta > phi:
        warn.append(f"δ = {delta:g}° > φ'_f: kiểm lại δ theo Bảng 20 (tr.51).")
    return _res(steps, warn, k=k, theta_MO=th, omega=om, Gamma=Gam)


def kpe_mononobe_okabe(phi, delta=0.0, beta=0.0, theta=90.0, kh=0.0, kv=0.0):
    """k_PE bị động Mononobe–Okabe — NGOÀI BẢN IN (lăng thể phẳng; dạng Seed & Whitman / AASHTO A11).

    k_PE = cos²(φ − θ_MO + ω) / {cos θ_MO·cos²ω·cos(δ − ω + θ_MO)·
           [1 − √(sin(φ + δ)·sin(φ − θ_MO + β) / (cos(δ − ω + θ_MO)·cos(β − ω)))]²}
    k_h = k_v = 0 → trùng kp_coulomb(). Mặt trượt phẳng đánh giá cao k_p khi δ lớn.
    """
    th, om = _mo_angles(phi, theta, kh, kv)
    if phi - th + beta < -1e-12:
        raise ValueError(f"φ − θ_MO + β = {phi - th + beta:.3f}° < 0: căn trong M-O bị động âm")
    c1 = _cos(delta - om + th)
    c2 = _cos(beta - om)
    if c1 <= 0 or c2 <= 0:
        raise ValueError("Góc δ, β, θ, θ_MO ngoài miền xác định của M-O bị động")
    q = _sin(phi + delta) * _sin(phi - th + beta) / (c1 * c2)
    if q >= 1:
        raise ValueError("M-O bị động: biểu thức dưới căn ≥ 1 — ngoài miền xác định")
    steps, warn = [], [W_MO]
    _step(steps, MO_LABEL, f"θ_MO = arctan[k_h/(1 − k_v)] = arctan[{kh:g}/(1 − {kv:g})] (độ)", th)
    _step(steps, MO_LABEL, f"ω = 90° − θ = 90 − {theta:g} (độ)", om)
    Gam = _step(steps, MO_LABEL, "Γ_PE = [1 − √(sin(φ+δ)·sin(φ−θ_MO+β) / (cos(δ−ω+θ_MO)·cos(β−ω)))]²",
                (1 - math.sqrt(max(q, 0.0))) ** 2)
    k = _step(steps, MO_LABEL, "k_PE = cos²(φ − θ_MO + ω) / [cos θ_MO·cos²ω·cos(δ − ω + θ_MO)·Γ_PE]",
              _cos(phi - th + om) ** 2 / (_cos(th) * _cos(om) ** 2 * c1 * Gam))
    warn.append(W_MO_KH)
    warn.append("k_PE lăng thể phẳng: không an toàn khi δ lớn (10.5.4 tr.51: δ ≤ φ_f/2 khi dùng lăng thể thử dần).")
    if delta > phi / 2 + 1e-9:
        warn.append(f"δ = {delta:g}° > φ_f/2 = {phi / 2:g}° (10.5.4, tr.51).")
    if kv:
        warn.append(W_MO_KV)
    if theta != 90:
        warn.append(W_THETA)
    return _res(steps, warn, k=k, theta_MO=th, omega=om, Gamma=Gam)


def pae_mononobe_okabe(phi, rho, H, kh, kv=0.0, delta=0.0, beta=0.0, theta=90.0, g=G, y_dyn=0.6):
    """P_AE = 0,5·k_AE·γ_s·g·H²·(1 − k_v)·10⁻⁹ (N/mm) — M-O, NGOÀI BẢN IN; tách ΔP_AE = P_AE − P_A.

    P_A = 0,5·k_a·γ_s·g·H²·10⁻⁹ (k_a pt 25–26, cùng δ, β, θ) tại H/3 (10.5.1, tr.49);
    ΔP_AE tại y_dyn·H (mặc định 0,6H — giả thiết Seed & Whitman 1970). ρ kg/m³; H mm.
    Hợp lực nghiêng δ so với pháp tuyến lưng tường (như Hình 6); trả cả P_h, P_v của P_AE.
    """
    if H <= 0 or rho <= 0:
        raise ValueError("H, ρ phải > 0")
    rk = kae_mononobe_okabe(phi, delta, beta, theta, kh, kv)
    ra = ka_coulomb(phi, delta, beta, theta)
    steps = list(rk["buoc"])
    warn = list(rk["canh_bao"])
    _step(steps, "pt 25–26, tr.50", f"k_a tĩnh (cùng φ, δ, β, θ)", ra["k"])
    PAE = _step(steps, MO_LABEL, f"P_AE = 0,5·k_AE·γ_s·g·H²·(1 − k_v)·10⁻⁹ = 0,5×{rk['k']:.4f}×{rho:g}×{g:g}×"
                f"{H:g}²×(1 − {kv:g})×10⁻⁹ (N/mm)", 0.5 * rk["k"] * rho * g * H ** 2 * (1 - kv) * 1e-9)
    PA = _step(steps, "pt 22, 25, tr.49–50", "P_A = 0,5·k_a·γ_s·g·H²·10⁻⁹ (N/mm)", 0.5 * ra["k"] * rho * g * H ** 2 * 1e-9)
    dP = _step(steps, MO_LABEL, "ΔP_AE = P_AE − P_A (N/mm)", PAE - PA)
    yA = _step(steps, "10.5.1, tr.49", "điểm đặt P_A = H/3 (mm)", H / 3)
    yD = _step(steps, MO_LABEL + " — giả thiết", f"điểm đặt ΔP_AE = {y_dyn:g}H (Seed & Whitman 1970) (mm)", y_dyn * H)
    y = _step(steps, MO_LABEL, "điểm đặt P_AE = (P_A·H/3 + ΔP_AE·y_Δ)/P_AE (mm)", (PA * yA + dP * yD) / PAE)
    Ph, Pv = resolve_inclined(PAE, delta, theta)
    _step(steps, "Hình 6, tr.50 (cách hiểu)", "P_AE,h = P_AE·sin(θ − δ) (N/mm)", Ph)
    _step(steps, "Hình 6, tr.50 (cách hiểu)", "P_AE,v = P_AE·cos(θ − δ) (N/mm)", Pv)
    warn.append(W_MO_Y)
    if dP < 0:
        warn.append("ΔP_AE < 0 (thường do k_v > 0 lớn): kiểm lại k_v.")
    warn.append(W_MO_RED)
    warn.append("Chưa gồm lực quán tính bản thân tường (10.4 Phần 3, tr.49 yêu cầu xét) — tính riêng k_h·W.")
    return _res(steps, warn, k_AE=rk["k"], k_a=ra["k"], theta_MO=rk["theta_MO"], P_AE=PAE, P_A=PA, dP_AE=dP,
                y_A=yA, y_dP=yD, y=y, P_h=Ph, P_v=Pv)
