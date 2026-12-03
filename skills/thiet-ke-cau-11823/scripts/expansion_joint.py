"""Khe co giãn — chuyển vị thiết kế và độ mở khe theo TCVN 11823-14:2017 (Điều 4, 5)
kết hợp nhiệt độ phân bố đều TU (TCVN 11823-3:2017, Điều 11.2, Bảng 24, pt 46),
co ngót/từ biến (TCVN 11823-5:2017, Điều 4.2.2–4.2.3, pt 1–7).

Nguồn duy nhất:
  - references/phan-14-khe.md (A.3 Điều 4.2; B.1 Điều 5.1.2; B.3 Điều 5.3.2 pt 1–2;
    B.4 Điều 5.5.1; B.5 Điều 5.6.5, 5.6.6, thuật ngữ 3.41, 3.45; B.6 Bảng 2)
  - references/phan-3-ap-luc-dat-va-khac.md (Điều 11.2, Bảng 24, pt 46)
  - references/phan-2-3-tai-trong.md (Bảng 3, Bảng 5, ghi chú TU tr.15)
  - references/phan-5-vat-lieu-ttgh.md (α bê tông Điều 4.2.2; co ngót/từ biến 4.2.3)
  - references/phan-6-thep-01-vat-lieu-chot-phi.md (α thép Điều 4.1)
  - Hàm ψ, εsh pt (1)–(7) TÁI DÙNG từ ps_loss.py.
Đã soi ảnh: Phần 3 tr.15 (γTU), tr.79 (Bảng 24, pt 46); Phần 14 tr.12 (3.41, 3.45),
tr.18–19 (Điều 5.3.2).

Đơn vị nội bộ: mm, MPa, °C, ngày; α (1/°C); góc chéo: độ.

Mỗi hàm trả dict có:
  "buoc":     [{"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}]
  "canh_bao": [chuỗi ⚠]
  "ket_luan": "Đạt" / "Không đạt" / None

Quy ước dấu: chuyển vị MỞ khe (W tăng) = hạ nhiệt từ Tset xuống Tmin + co ngót + từ biến
(+ co ngắn do DƯL sau khi lắp khe); chuyển vị ĐÓNG khe (W giảm) = tăng nhiệt từ Tset lên Tmax.

Phạm vi: Tmin/Tmax theo Bảng 24 (vùng, loại kết cấu, độ cao > 700 m); α theo vật liệu;
ΔT pt (46) với γTU = 1,20 (trị lớn, tính biến dạng); co ngót/từ biến còn lại sau khi lắp khe
(pt 1–7) hoặc nhập trực tiếp; W lớn nhất/nhỏ nhất ở TTGH cường độ, pt (1)–(2), khe hở tối
thiểu 25 mm (KCPT thép), răng lược (độ hở răng, cài răng ≥ 38 mm); dải khe hở lắp đặt khả
thi; MBJS Bảng 2 (gia số); gợi ý loại khe theo ngưỡng thuật ngữ 3.41, 3.45; rót bịt 5.6.5;
ống chịu nén 5.6.6; thành phần chuyển vị khe chéo.
KHÔNG làm: gradien nhiệt TG (không gây chuyển vị dọc khe theo pt 46), điểm trung hòa của kết
cấu (người dùng nhập L từ khe tới điểm trung hòa — Điều 5.1.2), lún/cố kết mố trụ (5.3.1 —
cộng tay qua tham số `extra_open`/`extra_close`), xoay khe, cường độ/mỏi MBJS (5.6.9.4–5.6.9.7),
tấm trượt/răng lược như mút thừa (5.3.4), từ biến/co ngót cầu phân đoạn theo thời gian.
"""
from __future__ import annotations

import math

import ps_loss

# ---------------------------------------------------------------------------
# Bảng 24 Phần 3 (tr.79) — biên độ nhiệt độ (°C): vùng -> loại kết cấu -> (Tmin, Tmax)
#   concrete  : Kết cấu bê tông
#   composite : Mặt cầu bê tông trên dầm hoặc hộp thép
#   steel     : Mặt cầu thép trên dầm hoặc hộp thép
# ---------------------------------------------------------------------------
TEMP_RANGE = {
    "north": {"concrete": (5.0, 47.0), "composite": (1.0, 55.0), "steel": (-3.0, 63.0)},
    "south": {"concrete": (10.0, 47.0), "composite": (6.0, 55.0), "steel": (2.0, 63.0)},
}
ZONE_NAME = {"north": "Bắc vĩ độ 16°B (Đèo Hải Vân)", "south": "Nam vĩ độ 16°B (Đèo Hải Vân)"}
STRUCT_NAME = {
    "concrete": "Kết cấu bê tông",
    "composite": "Mặt cầu bê tông trên dầm hoặc hộp thép",
    "steel": "Mặt cầu thép trên dầm hoặc hộp thép",
}
HIGH_ALT_M = 700.0          # Bảng 24, chú thích *: phía bắc 16°B, cao hơn 700 m
HIGH_ALT_DROP = 5.0         # trừ bớt 5 °C nhiệt độ thấp nhất

# Hệ số giãn nở nhiệt (1/°C)
ALPHA = {
    "concrete": (10.8e-6, "Điều 4.2.2 Phần 5, tr.22 — bê tông thường"),
    "lightweight": (9.0e-6, "Điều 4.2.2 Phần 5, tr.22 — bê tông nhẹ"),
    "steel": (11.7e-6, "Điều 4.1 Phần 6, tr.28 — thép kết cấu"),
}

# Hệ số tải trọng
GAMMA_TU_DEFORM = 1.20      # Bảng 3 Phần 3 (tr.16) TU 0,50/1,20; trị lớn tính biến dạng (tr.15, tr.79)
GAMMA_CRSH_NONSEG = 1.0     # Bảng 5 Phần 3 (tr.17): KCPT bê tông không phân đoạn, CR, SH
GAMMA_DC_MAX = 1.25         # Bảng 4 (tr.17): γp DC lớn nhất — CR, SH cho KCPT phân đoạn (Bảng 5)

# Co ngót giả thiết khi không có số liệu — Điều 4.2.3.1 Phần 5 (tr.22–23)
EPS_SH_28D = 0.0002
EPS_SH_1Y = 0.0005

# Điều 5.3.2 Phần 14 (tr.18–19)
W_MAX_SINGLE = 100.0        # pt (1)
W_MAX_MODULAR = 75.0        # pt (2), mỗi khe hở mô đun
W_MIN_STEEL = 25.0          # KCPT thép: chiều rộng hở tối thiểu
W_MAX_LONGIT = 25.0         # khe dọc mặt xe chạy
FINGER_OPEN_LIMIT = 200.0   # độ mở di chuyển dọc
FINGER_GAP = {"large": 50.0, "small": 75.0}   # > 200 mm / ≤ 200 mm
FINGER_OVERLAP_MIN = 38.0

# Bảng 2 Phần 14 (tr.25) — gia số MBJS
MBJS_LONG_ADD = 25.0        # dọc: tính toán + 25 mm
MBJS_TRANS = 25.0
MBJS_VERT = 25.0
MBJS_ROT = {"truc_doc": 1.0, "truc_ngang": 1.0, "truc_dung": 0.5}   # độ

# Thuật ngữ 3.41, 3.45 Phần 14 (tr.12)
STRIP_SEAL_RANGE = (40.0, 100.0)
STRIP_SEAL_MAX = 125.0
WMSB_MAX_SEALS = 9
WMSB_MAX_RANGE = 675.0

# 5.6.5, 5.6.6 Phần 14 (tr.23)
POURED_GROOVE_FACTOR = 6.0
COMP_SEAL_SKEW_MAX = 20.0
COMP_SEAL_MIN = 64.0
COMP_SEAL_MAX = 150.0
COMP_SEAL_STEP = 12.0


def _b(buoc, nhan, noi_dung, gia_tri=None):
    buoc.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _res(buoc, canh_bao, ket_luan=None, **kw):
    d = {"buoc": buoc, "canh_bao": canh_bao, "ket_luan": ket_luan}
    d.update(kw)
    return d


# ---------------------------------------------------------------------------
# 1. Nhiệt độ thiết kế — Bảng 24
# ---------------------------------------------------------------------------
def design_temperatures(zone=None, structure="concrete", altitude_m=None, Tmin=None, Tmax=None):
    """T_Mintk, T_Maxtk theo Bảng 24 Phần 3 (tr.79), hoặc nhập trực tiếp (số liệu chu kỳ 100 năm)."""
    buoc, cb = [], []
    if structure not in STRUCT_NAME:
        raise ValueError(f"structure phải là một trong {list(STRUCT_NAME)}")
    if Tmin is not None and Tmax is not None:
        _b(buoc, "Bảng 24 chú thích **, tr.79", "T_Mintk nhập trực tiếp (dữ liệu nhiệt độ tại công trình)", float(Tmin))
        _b(buoc, "Bảng 24 chú thích **, tr.79", "T_Maxtk nhập trực tiếp", float(Tmax))
        cb.append("⚠ Tmin/Tmax nhập tay: Bảng 24 cho phép điều chỉnh khi có dữ liệu nhiệt độ không khí "
                  "trong bóng râm chu kỳ lặp 100 năm tại vị trí công trình (tr.79).")
        tmin, tmax = float(Tmin), float(Tmax)
    else:
        if zone not in TEMP_RANGE:
            raise ValueError("zone phải là 'north' hoặc 'south' (hoặc nhập Tmin, Tmax)")
        tmin, tmax = TEMP_RANGE[zone][structure]
        _b(buoc, "Bảng 24, tr.79", f"{ZONE_NAME[zone]}, {STRUCT_NAME[structure]}: T_Mintk", tmin)
        _b(buoc, "Bảng 24, tr.79", "T_Maxtk", tmax)
        if altitude_m is not None and altitude_m > HIGH_ALT_M:
            if zone == "north":
                tmin -= HIGH_ALT_DROP
                _b(buoc, "Bảng 24 chú thích *, tr.79",
                   f"phía bắc 16°B, cao {altitude_m:g} m > 700 m: T_Mintk − 5 °C", tmin)
            else:
                cb.append("⚠ Chú thích * Bảng 24 (trừ 5 °C khi cao > 700 m) chỉ ghi cho phía bắc 16°B; "
                          "phía nam không giảm (tr.79).")
    if tmax <= tmin:
        raise ValueError("Tmax phải > Tmin")
    return _res(buoc, cb, Tmin=tmin, Tmax=tmax)


def alpha_for(material):
    """α (1/°C) theo vật liệu: concrete | lightweight | steel."""
    if material not in ALPHA:
        raise ValueError(f"material phải là một trong {list(ALPHA)}")
    return ALPHA[material]


# ---------------------------------------------------------------------------
# 2. Chuyển vị nhiệt — pt (46)
# ---------------------------------------------------------------------------
def thermal_movement(L, alpha, Tmin, Tmax, Tset=None, gamma_TU=GAMMA_TU_DEFORM, alpha_ref=None):
    """ΔT = α·L·(T_Maxtk − T_Mintk) (pt 46, tr.79), nhân γTU trị lớn (11.2.2).

    L: chiều dài giãn nở (mm) — từ khe tới điểm trung hòa (Điều 5.1.2 Phần 14, tr.17).
    Tset: nhiệt độ lắp đặt (°C) — trung bình 24 h trước khi lắp (5.5.1 Phần 14). Có Tset thì
    tách thành phần mở (Tset → Tmin) và đóng (Tset → Tmax) (Điều 4.2 Phần 14, tr.15).
    """
    buoc, cb = [], []
    if L <= 0:
        raise ValueError("L > 0")
    _b(buoc, alpha_ref or "α", "α (1/°C)", float(alpha))
    dT = _b(buoc, "pt 46, tr.79", f"ΔT = α·L·(Tmax − Tmin) = {alpha:.3g}·{L:g}·({Tmax:g} − {Tmin:g}) (mm)",
            alpha * L * (Tmax - Tmin))
    dTu = _b(buoc, "Điều 11.2.2, tr.79; Bảng 3 Phần 3 tr.15–16",
             f"γTU·ΔT, γTU = {gamma_TU:g} (trị lớn — tính biến dạng)", gamma_TU * dT)
    if gamma_TU != GAMMA_TU_DEFORM:
        cb.append(f"⚠ γTU = {gamma_TU:g} khác 1,20: Điều 11.2.2 Phần 3 (tr.79) yêu cầu trị lớn hơn của γTU "
                  "cho khe co giãn và gối.")
    cb.append("⚠ pt (46) in không có γTU; theo lời văn 11.2.2 (tr.79, đã soi ảnh) dùng trị lớn γTU = 1,20 → "
              "nhân 1,20 vào ΔT (cả phần mở và đóng).")
    out = {"dT": dT, "dT_u": dTu, "open": None, "close": None}
    if Tset is not None:
        if not (Tmin <= Tset <= Tmax):
            cb.append(f"⚠ Tset = {Tset:g} °C nằm ngoài [{Tmin:g}; {Tmax:g}] °C — kiểm lại nhiệt độ lắp đặt.")
        out["open"] = _b(buoc, "Điều 4.2 Phần 14, tr.15", f"mở khe (hạ nhiệt) γTU·α·L·(Tset − Tmin), Tset = {Tset:g}",
                         gamma_TU * alpha * L * (Tset - Tmin))
        out["close"] = _b(buoc, "Điều 4.2 Phần 14, tr.15", "đóng khe (tăng nhiệt) γTU·α·L·(Tmax − Tset)",
                          gamma_TU * alpha * L * (Tmax - Tset))
    return _res(buoc, cb, **out)


# ---------------------------------------------------------------------------
# 3. Co ngót, từ biến — pt (1)–(7) (tái dùng ps_loss)
# ---------------------------------------------------------------------------
def shrinkage_creep_movement(L, *, eps_sh=None, H=None, VS=None, fci=None, t_set=None, t_end=None,
                             early_dry=False, eps_el=None, psi=None, ti=None, segmental=False,
                             gamma_crsh=None):
    """Co ngắn dọc (mở khe) do co ngót và từ biến SAU khi lắp khe.

    Co ngót: eps_sh nhập trực tiếp (phần còn lại sau khi lắp khe) hoặc tính
      εsh(t_end) − εsh(t_set) theo pt (6)–(7), t tính từ cuối bảo dưỡng (ngày).
    Từ biến: eps_el = ứng biến đàn hồi dọc trục do lực nén lâu dài (σ/Ec, ví dụ DƯL),
      với psi nhập trực tiếp hoặc ψ(t_end−ti') − ψ(t_set−ti') theo pt (1)–(5), ti = tuổi lúc đặt tải.
      ⚠ dùng chung t_set/t_end (tính từ cuối bảo dưỡng) và coi đặt tải ở tuổi ti.
    γCR = γSH = 1,0 (Bảng 5, KCPT bê tông không phân đoạn); phân đoạn: γp DC lớn nhất 1,25.
    """
    buoc, cb = [], []
    if gamma_crsh is None:
        gamma_crsh = GAMMA_DC_MAX if segmental else GAMMA_CRSH_NONSEG
    _b(buoc, "Bảng 5 Phần 3, tr.17",
       "γCR = γSH " + ("(KCPT phân đoạn: γp DC lớn nhất, Bảng 4)" if segmental else "(KCPT bê tông không phân đoạn)"),
       float(gamma_crsh))
    if segmental:
        cb.append("⚠ Cầu phân đoạn: Điều 4.2.3.1 Phần 5 yêu cầu tính co ngót/từ biến chính xác hơn theo giai đoạn "
                  "thi công; ở đây chỉ là ước tính.")
    sh = 0.0
    if eps_sh is not None:
        e = _b(buoc, "Điều 4.2.3 Phần 5", "εsh còn lại sau khi lắp khe (nhập trực tiếp)", float(eps_sh))
        sh = e
    elif H is not None and VS is not None and fci is not None and t_end is not None:
        t0 = t_set or 0.0
        e_end = ps_loss.shrinkage_strain(t_end, H, VS, fci, early_dry)["eps"]
        e_set = ps_loss.shrinkage_strain(t0, H, VS, fci, early_dry)["eps"] if t0 > 0 else 0.0
        _b(buoc, "pt 6–7, tr.24", f"εsh(t = {t_end:g} ngày)", e_end)
        _b(buoc, "pt 6–7, tr.24", f"εsh(t = {t0:g} ngày, lúc lắp khe)", e_set)
        sh = _b(buoc, "pt 6, tr.24", "εsh còn lại = εsh(t_end) − εsh(t_set)", e_end - e_set)
        if early_dry:
            cb.append("⚠ Bê tông để khô trước 5 ngày: εsh tăng 20% (Điều 4.2.3.3 Phần 5, tr.24).")
    d_sh = _b(buoc, "Điều 5.1.2 Phần 14, tr.16", f"Δsh = γSH·εsh·L = {gamma_crsh:g}·{sh:.4g}·{L:g} (mm)",
              gamma_crsh * sh * L)
    cr = 0.0
    if eps_el is not None and eps_el > 0:
        _b(buoc, "Điều 11.5 Phần 3, tr.80", "εel = σ_nén lâu dài / Ec", float(eps_el))
        if psi is not None:
            p = _b(buoc, "pt 1, tr.23", "ψ còn lại sau khi lắp khe (nhập trực tiếp)", float(psi))
        elif None not in (H, VS, fci, t_end, ti):
            t0 = t_set or 0.0
            p_end = ps_loss.creep_coefficient(max(t_end - ti, 0.0), ti, H, VS, fci)["psi"]
            p_set = ps_loss.creep_coefficient(max(t0 - ti, 0.0), ti, H, VS, fci)["psi"]
            _b(buoc, "pt 1–5, tr.23", f"ψ(t_end − ti = {max(t_end - ti, 0):g} ngày, ti = {ti:g})", p_end)
            _b(buoc, "pt 1–5, tr.23", f"ψ(t_set − ti = {max(t0 - ti, 0):g} ngày)", p_set)
            p = _b(buoc, "pt 1, tr.23", "ψ còn lại = ψ(t_end) − ψ(t_set)", p_end - p_set)
            cb.append("⚠ Từ biến: t, t_set, t_end đếm cùng gốc (cuối bảo dưỡng); ψ(t, ti) pt (1) dùng khoảng "
                      "thời gian kể từ đặt tải t − ti (cách hiểu ở phan-5-vat-lieu-ttgh.md).")
        else:
            raise ValueError("từ biến cần psi hoặc (H, VS, fci, ti, t_end)")
        cr = p * eps_el
    d_cr = _b(buoc, "Điều 5.1.2 Phần 14, tr.16", f"Δcr = γCR·ψ·εel·L (mm)", gamma_crsh * cr * L)
    if eps_sh is None and H is None:
        cb.append(f"⚠ Không nhập co ngót: Điều 4.2.3.1 Phần 5 (tr.22) cho εsh giả thiết {EPS_SH_28D} sau 28 ngày, "
                  f"{EPS_SH_1Y} sau một năm khô khi thiếu số liệu.")
    return _res(buoc, cb, d_sh=d_sh, d_cr=d_cr, gamma=gamma_crsh)


# ---------------------------------------------------------------------------
# 4. Độ mở khe và kiểm tra Điều 5.3.2
# ---------------------------------------------------------------------------
def joint_openings(d_open, d_close, *, gap_set=None, joint="single", n_gaps=1, superstructure="concrete",
                   skew=0.0, finger_overlap_set=None):
    """W lớn nhất/nhỏ nhất (theo hướng xe chạy) ở TTGH cường độ và kiểm pt (1), (2).

    d_open, d_close: tổng chuyển vị có hệ số mở/đóng (mm, theo trục cầu).
    gap_set: khe hở lúc lắp đặt (mm) — với khe mô đun là khe hở MỖI ô (chuyển vị chia đều n ô).
    joint: single | modular | finger | longitudinal.
    superstructure: concrete | composite | steel (KCPT thép: Wmin ≥ 25 mm).
    finger_overlap_set: chiều dài cài răng lúc lắp (mm) → cài răng ở độ mở lớn nhất ≥ 38 mm.
    """
    buoc, cb = [], []
    ok = True
    n = max(int(n_gaps), 1) if joint == "modular" else 1
    do, dc = d_open / n, d_close / n
    steel_like = superstructure in ("steel", "composite")
    wmin_req = W_MIN_STEEL if steel_like else 0.0
    wmax_lim = {"single": W_MAX_SINGLE, "modular": W_MAX_MODULAR, "finger": None,
                "longitudinal": W_MAX_LONGIT}[joint]
    if joint == "modular":
        _b(buoc, "pt 2, tr.19", f"khe mô đun {n} ô: chuyển vị mỗi ô mở/đóng = {do:.1f}/{dc:.1f} mm", float(n))
    # Dải khe hở lắp đặt khả thi
    lo = wmin_req + dc
    _b(buoc, "Điều 5.3.2, tr.19", f"gap_set tối thiểu = Wmin yêu cầu ({wmin_req:g}) + đóng ({dc:.1f})", lo)
    hi = None
    if wmax_lim is not None:
        hi = _b(buoc, "pt 1–2, tr.18–19", f"gap_set tối đa = Wgh ({wmax_lim:g}) − mở ({do:.1f})", wmax_lim - do)
        if hi < lo:
            ok = False
            cb.append(f"⚠ Không có khe hở lắp đặt khả thi cho loại '{joint}' (cần {lo:.1f} ≤ gap_set ≤ {hi:.1f} mm) "
                      "— tăng số ô mô đun hoặc chọn loại khe khác.")
    out = {"gap_min": lo, "gap_max": hi, "W_max": None, "W_min": None}
    if gap_set is not None:
        Wmax = _b(buoc, "Điều 5.3.2, tr.18", f"Wmax = gap_set + mở = {gap_set:g} + {do:.1f}", gap_set + do)
        Wmin = _b(buoc, "Điều 5.3.2, tr.19", f"Wmin = gap_set − đóng = {gap_set:g} − {dc:.1f}", gap_set - dc)
        out.update(W_max=Wmax, W_min=Wmin)
        if wmax_lim is not None:
            ref = {"single": "pt 1, tr.18", "modular": "pt 2, tr.19", "longitudinal": "Điều 5.3.2, tr.19"}[joint]
            good = Wmax <= wmax_lim
            _b(buoc, ref, f"Wmax = {Wmax:.1f} ≤ {wmax_lim:g} mm → {'Đạt' if good else 'Không đạt'}", Wmax)
            ok &= good
        if steel_like:
            good = Wmin >= W_MIN_STEEL
            _b(buoc, "Điều 5.3.2, tr.19", f"KCPT thép: Wmin = {Wmin:.1f} ≥ 25 mm → {'Đạt' if good else 'Không đạt'}", Wmin)
            ok &= good
        else:
            good = Wmin > 0
            _b(buoc, "Điều 5.3.2, tr.19", f"KCPT bê tông: Wmin = {Wmin:.1f} > 0 (hai mép không chạm) → "
               f"{'Đạt' if good else 'Không đạt'}", Wmin)
            ok &= good
            if 0 < Wmin < W_MIN_STEEL:
                cb.append("⚠ KCPT bê tông: bản in cho phép độ hở nhỏ nhất ban đầu < 25 mm do từ biến, co ngót "
                          "(Điều 5.3.2, tr.19); không có trị số cận dưới — script chỉ kiểm Wmin > 0.")
        if superstructure == "composite":
            cb.append("⚠ Mặt cầu bê tông trên dầm thép được coi là 'kết cấu phần trên bằng thép' khi kiểm Wmin ≥ 25 mm "
                      "(Điều 5.3.2, tr.19 — bản in không phân biệt liên hợp).")
        if joint == "finger":
            mov = do  # độ mở di chuyển dọc ở trạng thái mở lớn nhất so với lúc lắp
            lim = FINGER_GAP["large"] if (d_open + d_close) > FINGER_OPEN_LIMIT else FINGER_GAP["small"]
            _b(buoc, "Điều 5.3.2, tr.19",
               f"răng lược: độ hở giữa các răng kề nhau ≤ {lim:g} mm (độ mở dọc "
               f"{'>' if (d_open + d_close) > FINGER_OPEN_LIMIT else '≤'} 200 mm) — kiểm theo bản vẽ răng", lim)
            cb.append("⚠ 'Độ mở di chuyển dọc' (tr.19) hiểu là tổng biên độ chuyển vị mở + đóng ở TTGH cường độ.")
            if finger_overlap_set is not None:
                ov = _b(buoc, "Điều 5.3.2, tr.19", f"cài răng ở độ mở lớn nhất = {finger_overlap_set:g} − {mov:.1f}",
                        finger_overlap_set - mov)
                good = ov >= FINGER_OVERLAP_MIN
                _b(buoc, "Điều 5.3.2, tr.19", f"cài răng {ov:.1f} ≥ 38 mm → {'Đạt' if good else 'Không đạt'}", ov)
                ok &= good
    if skew:
        th = math.radians(skew)
        _b(buoc, "Điều 5.1.2, 5.2.2 Phần 14, tr.16–18",
           f"khe chéo {skew:g}°: thành phần vuông góc khe (mở) = mở·cosθ", d_open * math.cos(th))
        _b(buoc, "Điều 5.1.2, 5.2.2 Phần 14, tr.16–18", "thành phần dọc theo khe (cắt mối bịt) = mở·sinθ",
           d_open * math.sin(th))
        cb.append("⚠ W đo theo hướng xe chạy (Điều 5.3.2, tr.18, đã soi ảnh): gap_set nhập theo trục cầu; "
                  "thành phần chéo chỉ để chọn mối bịt — bản in không cho công thức khe chéo.")
    if gap_set is not None:
        ket = "Đạt" if ok else "Không đạt"
    else:
        ket = None if ok else "Không đạt"
    return _res(buoc, cb, ket, **out)


# ---------------------------------------------------------------------------
# 5. Gợi ý loại khe, MBJS Bảng 2, mối bịt
# ---------------------------------------------------------------------------
def suggest_joint(d_open, d_close, *, superstructure="concrete", skew=0.0):
    """Gợi ý theo các ngưỡng bản in có (thuật ngữ 3.41, 3.45; pt 1–2; 5.6.5; 5.6.6; Bảng 2).

    Bản in KHÔNG có bảng chọn loại khe theo chuyển vị; đây chỉ là đối chiếu ngưỡng.
    """
    buoc, cb = [], []
    rng = _b(buoc, "Điều 5.3.2, tr.18", "tổng biên độ chuyển vị dọc = mở + đóng (mm)", d_open + d_close)
    wmin = W_MIN_STEEL if superstructure in ("steel", "composite") else 0.0
    single_cap = W_MAX_SINGLE - wmin
    _b(buoc, "pt 1, tr.18", f"khe hở đơn chứa tối đa biên độ = 100 − Wmin ({wmin:g})", single_cap)
    # mỗi ô: Wmax ≤ 75, Wmin ≥ Wmin yêu cầu → biên độ mỗi ô ≤ 75 − Wmin
    n_mod = max(2, math.ceil(rng / (W_MAX_MODULAR - wmin)))
    goi_y = []
    if rng <= single_cap:
        goi_y.append("khe hở đơn (pt 1)")
        if STRIP_SEAL_RANGE[0] <= rng <= STRIP_SEAL_RANGE[1]:
            goi_y.append("khe kín nước đơn dải — strip seal (3.41: thường 40–100 mm)")
        elif rng < STRIP_SEAL_RANGE[0]:
            goi_y.append("khe nhỏ: rót bịt / ống chịu nén (5.6.5, 5.6.6)")
    elif rng <= STRIP_SEAL_MAX:
        goi_y.append("đơn dải có khả năng tới 125 mm (3.41) nhưng W có thể vượt 100 mm (pt 1) — kiểm Wmax")
    if rng > single_cap or rng > STRIP_SEAL_RANGE[1]:
        goi_y.append(f"khe mô đun ≥ {n_mod} ô (pt 2: W ≤ 75 mm mỗi ô) hoặc khe răng lược")
    _b(buoc, "pt 2, tr.19", "số ô mô đun tối thiểu ước tính = ⌈biên độ / (75 − Wmin)⌉", float(n_mod))
    if n_mod > WMSB_MAX_SEALS or rng > WMSB_MAX_RANGE:
        cb.append(f"⚠ WMSB thường không thực tế khi > {WMSB_MAX_SEALS} khe kín nước hoặc biên độ > {WMSB_MAX_RANGE:g} mm "
                  "(thuật ngữ 3.45, tr.12) — xét hệ thanh gối đỡ đơn hoặc răng lược.")
    # MBJS Bảng 2
    _b(buoc, "Bảng 2, tr.25", "MBJS: biên độ dọc thiết kế tối thiểu = tính toán + 25 mm", rng + MBJS_LONG_ADD)
    _b(buoc, "Bảng 2, tr.25", "MBJS: chuyển vị ngang / thẳng đứng tối thiểu (mm)", MBJS_TRANS)
    _b(buoc, "Bảng 2, tr.25", "MBJS: quay trục dọc / ngang / đứng (độ) = 1 / 1 / 0,5", MBJS_ROT["truc_dung"])
    # Rót bịt 5.6.5
    _b(buoc, "Điều 5.6.5, tr.23", "rót vật liệu bịt: chiều rộng rãnh ≥ 6,0 × chuyển vị", POURED_GROOVE_FACTOR * rng)
    if skew > COMP_SEAL_SKEW_MAX:
        cb.append(f"⚠ Khe chéo {skew:g}° > 20°: không dùng ống/thanh hộp chất dẻo chịu nén (Điều 5.6.6, tr.23).")
    cb.append("⚠ Bản in không có bảng chọn loại khe theo chuyển vị; gợi ý chỉ dựa trên ngưỡng 3.41, 3.45, pt (1)–(2).")
    return _res(buoc, cb, goi_y=goi_y, range=rng, n_modular=n_mod)


# ---------------------------------------------------------------------------
# 6. Tổng hợp
# ---------------------------------------------------------------------------
def joint_design(L, *, material="concrete", structure=None, zone=None, altitude_m=None, Tmin=None, Tmax=None,
                 Tset=None, alpha=None, gamma_TU=GAMMA_TU_DEFORM, shrink_kw=None, d_ps=0.0, tol=0.0,
                 extra_open=0.0, extra_close=0.0, gap_set=None, joint="single", n_gaps=1, skew=0.0,
                 finger_overlap_set=None):
    """Chạy toàn bộ: nhiệt độ → ΔT → co ngót/từ biến → tổng mở/đóng → kiểm khe → gợi ý.

    L (mm); material: concrete | lightweight | steel (α); structure: concrete | composite | steel (Bảng 24,
    mặc định theo material); d_ps: co ngắn do DƯL sau khi lắp khe (mm, đã có hệ số); tol: sai số lắp ráp
    (mm, cộng cả hai chiều — Điều 4.1 Phần 14); extra_open/close: chuyển vị khác (lún, cố kết — 5.3.1).
    """
    if structure is None:
        structure = "steel" if material == "steel" else "concrete"
    t = design_temperatures(zone, structure, altitude_m, Tmin, Tmax)
    if alpha is None:
        a, aref = alpha_for(material)
    else:
        a, aref = float(alpha), "α nhập tay"
    if Tset is None:
        Tset = 0.5 * (t["Tmin"] + t["Tmax"])
        t["canh_bao"].append(f"⚠ Không có Tset: lấy trung bình Tmin, Tmax = {Tset:g} °C; nhiệt độ lắp đặt thực "
                             "= trung bình 24 h trước khi lắp (Điều 5.5.1 Phần 14, tr.21).")
    th = thermal_movement(L, a, t["Tmin"], t["Tmax"], Tset, gamma_TU, aref)
    if structure == "composite" and material != "steel":
        th["canh_bao"].append("⚠ Mặt cầu BT trên dầm thép: chuyển vị dọc do dầm thép quyết định, cân nhắc α thép "
                              "11,7×10⁻⁶ (--material steel); bản in không quy định α cho tiết diện liên hợp.")
    sc = None
    if material in ("concrete", "lightweight") or shrink_kw:
        sc = shrinkage_creep_movement(L, **(shrink_kw or {}))
    d_sh = sc["d_sh"] if sc else 0.0
    d_cr = sc["d_cr"] if sc else 0.0
    buoc, cb = [], []
    d_open = _b(buoc, "Điều 4.1, 4.2 Phần 14, tr.12–15",
                f"tổng MỞ = nhiệt {th['open']:.1f} + co ngót {d_sh:.1f} + từ biến {d_cr:.1f} + DƯL {d_ps:g}"
                f" + sai số {tol:g} + khác {extra_open:g}",
                th["open"] + d_sh + d_cr + d_ps + tol + extra_open)
    d_close = _b(buoc, "Điều 4.1, 4.2 Phần 14, tr.12–15",
                 f"tổng ĐÓNG = nhiệt {th['close']:.1f} + sai số {tol:g} + khác {extra_close:g}",
                 th["close"] + tol + extra_close)
    tong = _res(buoc, cb, d_open=d_open, d_close=d_close)
    chk = joint_openings(d_open, d_close, gap_set=gap_set, joint=joint, n_gaps=n_gaps,
                         superstructure=structure, skew=skew, finger_overlap_set=finger_overlap_set)
    sug = suggest_joint(d_open, d_close, superstructure=structure, skew=skew)
    return {"nhiet_do": t, "nhiet": th, "co_ngot_tu_bien": sc, "tong": tong, "kiem_tra": chk, "goi_y": sug,
            "Tset": Tset, "alpha": a, "ket_luan": chk["ket_luan"]}
