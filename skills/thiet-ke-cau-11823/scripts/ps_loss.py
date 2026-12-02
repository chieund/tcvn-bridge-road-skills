"""Mất mát dự ứng suất theo TCVN 11823-5:2017 — Điều 9.3, 9.5 (tr.84–96).

Mọi hệ số chép từ references/phan-5-du-ung-luc.md (Bảng 6, Bảng 10, pt 121–140),
references/phan-5-vat-lieu-ttgh.md (pt 1–7, Bảng 1, Ep Điều 4.4.2) và
references/phan-5-betong.md (Ec pt 8). Chỗ bản in đáng ngờ dùng cách hiểu ghi ở
references/LOI-IN.md (mục phan-5-*) và trả cảnh báo "⚠" trong khóa "warnings".
test_ps_loss.py đối chiếu các hằng số dưới đây với chuỗi trong file reference.

Đơn vị: N, mm, MPa (mô men N·mm). Mỗi hàm trả dict:
  {"...kết quả...", "steps": [{"name", "expr", "value", "ref"}], "warnings": [...]}
trong đó "ref" có dạng "pt N, tr.X" (trang in).

Phạm vi:
  - Bảng 1 (fpu, fpy), Ep (Điều 4.4.2), Ec pt (8)
  - Ma sát kéo sau ΔfpF pt (123)/(124), Bảng 10
  - Tụt neo ΔfpA: reference KHÔNG có công thức (Điều 9.5.2.1 chỉ là lời văn) →
    chỉ nhận trị số người dùng nhập vào tổng pt (122)
  - Co ngắn đàn hồi ΔfpES pt (125) kéo trước (có lặp fcgp), pt (126) kéo sau
  - Mất mát dài hạn gần đúng pt (127)–(129)
  - Mất mát dài hạn chính xác pt (130)–(140) cho dầm kéo trước giản đơn,
    hệ số từ biến/co ngót pt (1)–(7)
  - Giới hạn ứng suất thép DƯL Bảng 6
Ngoài phạm vi: 9.5.4.5 (dầm kéo sau không phân đoạn), cầu phân đoạn/bước thời
gian, tụt neo theo vùng ảnh hưởng, bê tông nhẹ.
"""
from __future__ import annotations

import math

# ---------------------------------------------------------------------------
# Hằng số khóa theo reference
# ---------------------------------------------------------------------------
# Bảng 1, Điều 4.4.1 (tr.26) — fpu (MPa), fpy/fpu
STEEL = {
    "strand-1725": {"fpu": 1725.0, "fpy_ratio": 0.90, "kind": "strand"},
    "strand-1860": {"fpu": 1860.0, "fpy_ratio": 0.90, "kind": "strand"},
    "bar-plain": {"fpu": 1035.0, "fpy_ratio": 0.85, "kind": "bar-plain"},
    "bar-deformed": {"fpu": 1035.0, "fpy_ratio": 0.80, "kind": "bar-deformed"},
}
# Điều 4.4.2 (tr.26)
EP_STRAND = 197000.0
EP_BAR = 207000.0

# Bảng 10 (tr.90) — K (mm⁻¹), μ (μ dạng (min, max) khi bản in cho khoảng)
K_WOBBLE = 6.6e-7
FRICTION = {
    "strand-galvanized": {"K": K_WOBBLE, "mu": (0.15, 0.25)},
    "strand-polyethylene": {"K": K_WOBBLE, "mu": (0.23, 0.23)},
    "strand-deviator": {"K": K_WOBBLE, "mu": (0.25, 0.25)},
    "bar-galvanized": {"K": K_WOBBLE, "mu": (0.30, 0.30)},
}
DEVIATOR_EXTRA = 0.04          # rad, pt (124)

# Bảng 6 (tr.85) — hệ số × fpu hoặc × fpy; None = "-" trong bản in
# khóa loại thép: bar-plain | strand (tự chùng thấp) | bar-deformed
TABLE6 = {
    "pre": {
        "fpbt": {"bar-plain": (0.70, "fpu"), "strand": (0.75, "fpu"), "bar-deformed": None},
        "fpe": {"bar-plain": (0.80, "fpy"), "strand": (0.80, "fpy"), "bar-deformed": (0.80, "fpy")},
    },
    "post": {
        "fpj": {"bar-plain": (0.90, "fpy"), "strand": (0.90, "fpy"), "bar-deformed": (0.90, "fpy")},
        "anchor": {"bar-plain": (0.70, "fpu"), "strand": (0.70, "fpu"), "bar-deformed": (0.70, "fpu")},
        "away": {"bar-plain": (0.70, "fpu"), "strand": (0.74, "fpu"), "bar-deformed": (0.70, "fpu")},
        "fpe": {"bar-plain": (0.80, "fpy"), "strand": (0.80, "fpy"), "bar-deformed": (0.80, "fpy")},
    },
}

# pt (127)–(129) (tr.92)
APPROX_C1 = 10.0
APPROX_C2 = 83.0
GAMMA_H = (1.7, 0.01)          # γh = 1,7 − 0,01H
GAMMA_ST_NUM = 35.0            # γst = 35/(7 + f'ci)
GAMMA_ST_ADD = 7.0
DFPR_LOWRELAX = 17.0           # MPa, ΔfpR cáp tự chùng thấp

# pt (134) (tr.95)
KL = {"low-relax": 30.0, "other": 7.0}
DFPR1_LOWRELAX_SIMPLE = 8.0    # MPa
RELAX_RATIO = 0.55
CREEP_K = 0.7                  # hệ số 0,7 trong pt (132), (136), (139), (140)

# pt (1)–(7) (tr.23–24)
PSI_C = 1.9
PSI_EXP = -0.118
KS = (1.45, 0.0051)
KHC = (1.56, 0.008)
KHS = (2.00, 0.014)
KF_NUM = 35.0
EPS_SH_BASE = 0.48e-3
EARLY_DRY_FACTOR = 1.20        # khô trước 5 ngày: +20%
FCI_RATIO = 0.80               # f'ci = 0,80 f'c khi chưa biết (tr.24)
FC_MAX = 105.0                 # MPa, Điều 9.5.1 / 4.2.3.1


class ValueRange(ValueError):
    """Tham số ngoài phạm vi đã phiên."""


def _step(steps, name, expr, value, ref):
    steps.append({"name": name, "expr": expr, "value": value, "ref": ref})
    return value


# ---------------------------------------------------------------------------
# Vật liệu
# ---------------------------------------------------------------------------
def steel_props(grade: str = "strand-1860") -> dict:
    """fpu, fpy (Bảng 1, tr.26), Ep (Điều 4.4.2, tr.26)."""
    if grade not in STEEL:
        raise ValueRange(f"loại thép chưa phiên: {grade} (chọn {sorted(STEEL)})")
    s = STEEL[grade]
    fpu = s["fpu"]
    fpy = s["fpy_ratio"] * fpu
    ep = EP_STRAND if s["kind"] == "strand" else EP_BAR
    steps = []
    _step(steps, "fpu", f"Bảng 1 {grade}", fpu, "Bảng 1, tr.26")
    _step(steps, "fpy", f"{s['fpy_ratio']:.2f}·fpu", fpy, "Bảng 1, tr.26")
    _step(steps, "Ep", "Điều 4.4.2", ep, "Điều 4.4.2, tr.26")
    return {"grade": grade, "kind": s["kind"], "fpu": fpu, "fpy": fpy, "Ep": ep,
            "steps": steps, "warnings": []}


def ec(fc: float, wc: float = 2400.0, k1: float = 1.0) -> float:
    """Ec = 0,0017·K1·wc²·f'c^0,33 (pt 8, tr.24); wc 1440–2500, f'c ≤ 105."""
    if not (1440.0 <= wc <= 2500.0):
        raise ValueRange(f"pt (8): wc 1440–2500 kg/m³, nhận {wc}")
    if fc <= 0 or fc > FC_MAX:
        raise ValueRange(f"pt (8): f'c ≤ 105 MPa, nhận {fc}")
    return 0.0017 * k1 * wc ** 2 * fc ** 0.33


# ---------------------------------------------------------------------------
# Giới hạn ứng suất — Bảng 6
# ---------------------------------------------------------------------------
def stress_limits(method: str, fpu: float, fpy: float, kind: str = "strand",
                  fpbt=None, fpj=None, f_anchor=None, f_away=None, fpe=None) -> dict:
    """Kiểm tra ứng suất thép DƯL theo Bảng 6 (tr.85).

    method: "pre" (căng trước) | "post" (căng sau). kind: strand | bar-plain |
    bar-deformed. Chỉ kiểm các ứng suất được truyền vào.
    """
    if method not in TABLE6:
        raise ValueRange("method phải là 'pre' hoặc 'post'")
    if kind not in ("strand", "bar-plain", "bar-deformed"):
        raise ValueRange(f"kind chưa phiên: {kind}")
    given = {"fpbt": fpbt, "fpj": fpj, "anchor": f_anchor, "away": f_away, "fpe": fpe}
    base = {"fpu": fpu, "fpy": fpy}
    steps, checks, warnings = [], [], []
    for key, row in TABLE6[method].items():
        val = given.get(key)
        rule = row[kind]
        if rule is None:
            if val is not None:
                warnings.append(f"Bảng 6: ô '{key}' cho {kind} in '-' (không quy định)")
            continue
        lim = rule[0] * base[rule[1]]
        _step(steps, f"giới hạn {key}", f"{rule[0]:.2f}·{rule[1]}", lim, "Bảng 6, tr.85")
        if val is not None:
            checks.append({"item": key, "f": val, "limit": lim, "ok": val <= lim + 1e-9})
    if method == "post" and fpj is not None:
        warnings.append("Bảng 6: 0,90fpy là trước khi chốt neo (có thể cho phép fpbt ngắn hạn)")
    return {"checks": checks, "ok": all(c["ok"] for c in checks),
            "steps": steps, "warnings": warnings}


# ---------------------------------------------------------------------------
# Ma sát kéo sau — pt (123), (124), Bảng 10
# ---------------------------------------------------------------------------
def friction_loss(fpj: float, x: float, alpha: float, duct: str = "strand-galvanized",
                  K=None, mu=None, deviator: bool = False) -> dict:
    """ΔfpF tại điểm cách đầu kích x (mm), tổng góc đổi hướng α (rad).

    deviator=True: bó cáp ngoài qua ống chuyển hướng đơn, pt (124) (không dùng K, x).
    K, μ mặc định theo Bảng 10; khi Bảng 10 cho khoảng μ (0,15–0,25) mà không nhập
    μ, lấy cận trên (mất mát lớn hơn) và cảnh báo.
    """
    if duct not in FRICTION:
        raise ValueRange(f"loại ống chưa phiên: {duct} (chọn {sorted(FRICTION)})")
    if fpj <= 0 or x < 0 or alpha < 0:
        raise ValueRange("fpj > 0, x ≥ 0, α ≥ 0")
    steps, warnings = [], []
    row = FRICTION[duct]
    if K is None:
        K = row["K"]
    if mu is None:
        lo, hi = row["mu"]
        mu = hi
        if lo != hi:
            warnings.append(f"Bảng 10 cho μ = {lo:.2f}–{hi:.2f}; chưa nhập μ → lấy {hi:.2f} (cận trên). ".replace(".", ",") +
                            "K, μ phải lấy theo thí nghiệm và ghi trong hồ sơ thiết kế.")
    _step(steps, "K", f"Bảng 10 ({duct})", K, "Bảng 10, tr.90")
    _step(steps, "μ", f"Bảng 10 ({duct})", mu, "Bảng 10, tr.90")
    if deviator:
        expo = _step(steps, "μ(α+0,04)", f"{mu}·({alpha:.4f}+0,04)",
                     mu * (alpha + DEVIATOR_EXTRA), "pt 124, tr.90")
        ref = "pt 124, tr.90"
    else:
        expo = _step(steps, "Kx+μα", f"{K:g}·{x:g}+{mu}·{alpha:.4f}",
                     K * x + mu * alpha, "pt 123, tr.89")
        ref = "pt 123, tr.89"
    dfpF = _step(steps, "ΔfpF", f"fpj·(1−e^−{expo:.5f})", fpj * (1.0 - math.exp(-expo)), ref)
    _step(steps, "fpx", "fpj − ΔfpF", fpj - dfpF, ref)
    warnings.append("Cáp cong ba chiều: α là tổng véc tơ αv, αh (bản in không cho công thức) — "
                    "tự tính α trước khi nhập.")
    return {"dfpF": dfpF, "fpx": fpj - dfpF, "K": K, "mu": mu,
            "steps": steps, "warnings": warnings}


# ---------------------------------------------------------------------------
# Co ngắn đàn hồi — pt (125), (126)
# ---------------------------------------------------------------------------
def fcgp_section(P: float, Ag: float, Ig: float, e: float, Mg: float = 0.0) -> float:
    """Ứng suất nén (dương) tại trọng tâm cáp: P/Ag + P·e²/Ig − Mg·e/Ig (N, mm)."""
    return P / Ag + P * e * e / Ig - Mg * e / Ig


def es_pretensioned(Ep: float, Eci: float, fcgp=None, *, fpbt=None, Aps=None,
                    Ag=None, Ig=None, e=None, Mg: float = 0.0,
                    tol: float = 1e-6, max_iter: int = 100) -> dict:
    """ΔfpES kéo trước = (Ep/Ect)·fcgp (pt 125, tr.90).

    Nhập trực tiếp fcgp, hoặc (fpbt, Aps, Ag, Ig, e, Mg) để lặp: fcgp tính với lực
    ngay sau truyền P = (fpbt − ΔfpES)·Aps và trọng lượng bản thân Mg tại mặt cắt
    mô men lớn nhất (định nghĩa fcgp, tr.91).
    """
    steps, warnings = [], []
    n = _step(steps, "Ep/Ect", f"{Ep:g}/{Eci:.0f}", Ep / Eci, "pt 125, tr.90")
    if fcgp is None:
        if None in (fpbt, Aps, Ag, Ig, e):
            raise ValueRange("cần fcgp hoặc đủ fpbt, Aps, Ag, Ig, e")
        d = 0.0
        for _ in range(max_iter):
            f = fcgp_section((fpbt - d) * Aps, Ag, Ig, e, Mg)
            d_new = n * f
            if abs(d_new - d) < tol:
                d = d_new
                break
            d = d_new
        else:
            warnings.append("lặp fcgp chưa hội tụ")
        fcgp = fcgp_section((fpbt - d) * Aps, Ag, Ig, e, Mg)
        _step(steps, "fcgp", "P/Ag+P·e²/Ig−Mg·e/Ig, P=(fpbt−ΔfpES)Aps (lặp)", fcgp, "pt 125, tr.91")
    else:
        _step(steps, "fcgp", "nhập", fcgp, "pt 125, tr.91")
    dfpES = _step(steps, "ΔfpES", "(Ep/Ect)·fcgp", n * fcgp, "pt 125, tr.90")
    out = {"dfpES": dfpES, "fcgp": fcgp, "steps": steps, "warnings": warnings}
    if fpbt is not None:
        out["fpt"] = _step(steps, "fpt", "fpbt − ΔfpES", fpbt - dfpES, "pt 125, tr.90")
    return out


def es_posttensioned(Ep: float, Eci: float, fcgp: float, N: int,
                     slab: bool = False) -> dict:
    """ΔfpES kéo sau = (N−1)/(2N)·(Ep/Eci)·fcgp (pt 126, tr.91); bản: 25%."""
    if N < 1:
        raise ValueRange("N ≥ 1")
    steps = []
    c = _step(steps, "(N−1)/(2N)", f"({N}−1)/(2·{N})", (N - 1) / (2.0 * N), "pt 126, tr.91")
    d = _step(steps, "ΔfpES", "(N−1)/(2N)·(Ep/Eci)·fcgp", c * Ep / Eci * fcgp, "pt 126, tr.91")
    if slab:
        d = _step(steps, "ΔfpES (bản)", "0,25·pt 126", 0.25 * d, "Điều 9.5.2.3.2, tr.91")
    return {"dfpES": d, "steps": steps,
            "warnings": ["fcgp: bó dính bám lấy giữa nhịp (giản đơn) / mặt cắt Mmax (liên tục); "
                         "không dính bám lấy bình quân dọc cấu kiện (tr.91)."]}


# ---------------------------------------------------------------------------
# Dài hạn — gần đúng pt (127)–(129)
# ---------------------------------------------------------------------------
def gamma_h(H: float) -> float:
    return GAMMA_H[0] - GAMMA_H[1] * H


def gamma_st(fci: float) -> float:
    return GAMMA_ST_NUM / (GAMMA_ST_ADD + fci)


def lt_approximate(fpi: float, Aps: float, Ag: float, H: float, fci: float,
                   dfpR: float = DFPR_LOWRELAX, composite: bool = True,
                   segmental: bool = False) -> dict:
    """ΔfpLT gần đúng (pt 127, tr.92). fpi = ứng suất cáp ngay trước truyền lực."""
    if not (0 <= H <= 100):
        raise ValueRange("H (%) trong 0–100")
    if fci <= 0 or fci > FC_MAX:
        raise ValueRange("f'ci trong (0, 105] MPa")
    steps, warnings = [], []
    gh = _step(steps, "γh", f"1,7 − 0,01·{H:g}", gamma_h(H), "pt 128, tr.92")
    gs = _step(steps, "γst", f"35/(7 + {fci:g})", gamma_st(fci), "pt 129, tr.92")
    t1 = _step(steps, "10,0·fpi·Aps/Ag·γh·γst", "", APPROX_C1 * fpi * Aps / Ag * gh * gs, "pt 127, tr.92")
    t2 = _step(steps, "83·γh·γst", "", APPROX_C2 * gh * gs, "pt 127, tr.92")
    _step(steps, "ΔfpR", "17 MPa cáp tự chùng thấp" if dfpR == DFPR_LOWRELAX else "nhập", dfpR, "pt 127, tr.92")
    d = _step(steps, "ΔfpLT", "t1 + t2 + ΔfpR", t1 + t2 + dfpR, "pt 127, tr.92")
    if not composite:
        warnings.append("Dầm không dùng bản liên hợp: phải dùng phương pháp chính xác 9.5.4 (tr.92).")
    if segmental:
        warnings.append("Cầu thi công phân đoạn: pt (127) chỉ dùng cho thiết kế sơ bộ (tr.92).")
    warnings.append("Điều kiện 9.5.3: đúc sẵn tiêu chuẩn căng trước, bê tông thường, bảo dưỡng "
                    "hơi nước/ẩm, môi trường và nhiệt độ trung bình (tr.91–92).")
    return {"dfpLT": d, "gamma_h": gh, "gamma_st": gs, "steps": steps, "warnings": warnings}


# ---------------------------------------------------------------------------
# Từ biến, co ngót — pt (1)–(7)
# ---------------------------------------------------------------------------
def _ks(VS):
    return max(KS[0] - KS[1] * VS, 1.0)


def _kf(fci):
    return KF_NUM / (7.0 + fci)


def _ktd(t, fci):
    return t / (12.0 * ((100.0 - 0.58 * fci) / (0.145 * fci + 20.0)) + t)


def creep_coefficient(t: float, ti: float, H: float, VS: float, fci: float) -> dict:
    """ψ(t,ti) = 1,9·ks·khc·kf·ktd·ti^−0,118 (pt 1–5, tr.23).

    t = khoảng thời gian (ngày) kể từ lúc đặt tải (cách hiểu ghi ở reference).
    """
    if t < 0 or ti <= 0:
        raise ValueRange("t ≥ 0, ti > 0")
    steps = []
    ks = _step(steps, "ks", f"max(1,45 − 0,0051·{VS:g}; 1,0)", _ks(VS), "pt 2, tr.23")
    khc = _step(steps, "khc", f"1,56 − 0,008·{H:g}", KHC[0] - KHC[1] * H, "pt 3, tr.23")
    kf = _step(steps, "kf", f"35/(7 + {fci:g})", _kf(fci), "pt 4, tr.23")
    ktd = _step(steps, "ktd", f"t/(12(100−0,58f'ci)/(0,145f'ci+20)+t), t={t:g}", _ktd(t, fci), "pt 5, tr.23")
    psi = _step(steps, "ψ", f"1,9·ks·khc·kf·ktd·{ti:g}^−0,118",
                PSI_C * ks * khc * kf * ktd * ti ** PSI_EXP, "pt 1, tr.23")
    return {"psi": psi, "steps": steps, "warnings": []}


def shrinkage_strain(t: float, H: float, VS: float, fci: float,
                     early_dry: bool = False) -> dict:
    """εsh = ks·khs·kf·ktd·0,48×10⁻³ (pt 6–7, tr.24); khô trước 5 ngày +20%."""
    steps = []
    ks = _step(steps, "ks", "pt 2", _ks(VS), "pt 2, tr.23")
    khs = _step(steps, "khs", f"2,00 − 0,014·{H:g}", KHS[0] - KHS[1] * H, "pt 7, tr.24")
    kf = _step(steps, "kf", "pt 4", _kf(fci), "pt 4, tr.23")
    ktd = _step(steps, "ktd", f"pt 5, t={t:g}", _ktd(t, fci), "pt 5, tr.23")
    eps = ks * khs * kf * ktd * EPS_SH_BASE
    if early_dry:
        eps *= EARLY_DRY_FACTOR
    _step(steps, "εsh", "ks·khs·kf·ktd·0,48e-3" + (" ×1,2" if early_dry else ""), eps, "pt 6, tr.24")
    return {"eps": eps, "steps": steps, "warnings": []}


# ---------------------------------------------------------------------------
# Dài hạn — chính xác pt (130)–(140)
# ---------------------------------------------------------------------------
def relaxation_r1(fpt: float, fpy: float, steel: str = "low-relax",
                  simplified: bool = False) -> dict:
    """ΔfpR1 (pt 134, tr.95). simplified=True: 8 MPa cho cáp tự chùng thấp."""
    steps, warnings = [], []
    if simplified:
        if steel != "low-relax":
            raise ValueRange("8 MPa chỉ cho cáp tự chùng thấp")
        d = _step(steps, "ΔfpR1", "8 MPa (cáp tự chùng thấp)", DFPR1_LOWRELAX_SIMPLE, "pt 134, tr.95")
        return {"dfpR1": d, "steps": steps, "warnings": warnings}
    kl = _step(steps, "KL", steel, KL[steel], "pt 134, tr.95")
    ratio = fpt / fpy - RELAX_RATIO
    if ratio < 0:
        warnings.append("⚠ pt (134): fpt/fpy < 0,55 → lấy (fpt/fpy − 0,55) = 0 theo cách hiểu "
                        "'fpt không nhỏ hơn 0,55fpy' (LOI-IN phan-5-du-ung-luc #7; bản in ghi 'không quá').")
        ratio = 0.0
    d = _step(steps, "ΔfpR1", f"({fpt:.1f}/{kl:g})·({fpt:.1f}/{fpy:.1f} − 0,55)",
              fpt / kl * ratio, "pt 134, tr.95")
    return {"dfpR1": d, "steps": steps, "warnings": warnings}


def lt_refined(*, Ep: float, Eci: float, Ec: float, Aps: float,
               Ag: float, Ig: float, epg: float,
               Ac: float, Ic: float, epc: float,
               fcgp: float, fpt: float, fpy: float,
               psi_b_fi: float, psi_b_di: float, psi_b_fd: float,
               eps_bid: float, eps_bdf: float, dfcd: float,
               Ad: float = 0.0, Ecdeck: float = 0.0, ed: float = 0.0,
               eps_ddf: float = 0.0, psi_d_fd=None,
               steel: str = "low-relax", r1_simplified: bool = False) -> dict:
    """ΔfpLT chính xác (pt 130–140, tr.93–96) — dầm kéo trước giản đơn.

    psi_b_fi = ψb(tf,ti); psi_b_di = ψb(td,ti); psi_b_fd = ψb(tf,td);
    psi_d_fd = ψd(tf,td) (bản). Ad = 0 cho bản không liên hợp (9.5.4.4, tr.96).
    dfcd: Δfcd của pt (137), nhập theo dấu của bản in ("mất mát dương, tăng âm"):
    giảm nén tại trọng tâm cáp → nhập âm → số hạng 2 pt (137) là tăng ứng suất.
    """
    steps, warnings = [], []
    n_i = Ep / Eci
    # Giai đoạn truyền lực → đổ bản
    Kid = _step(steps, "Kid", "1/[1+(Ep/Eci)(Aps/Ag)(1+Ag·epg²/Ig)(1+0,7ψb(tf,ti))]",
                1.0 / (1.0 + n_i * Aps / Ag * (1.0 + Ag * epg ** 2 / Ig)
                       * (1.0 + CREEP_K * psi_b_fi)), "pt 132, tr.94")
    dSR = _step(steps, "ΔfpSR", "εbid·Ep·Kid", eps_bid * Ep * Kid, "pt 131, tr.94")
    dCR = _step(steps, "ΔfpCR", "(Ep/Eci)·fcgp·ψb(td,ti)·Kid",
                n_i * fcgp * psi_b_di * Kid, "pt 133, tr.94")
    r1 = relaxation_r1(fpt, fpy, steel, r1_simplified)
    steps += r1["steps"]
    warnings += r1["warnings"]
    dR1 = r1["dfpR1"]
    id_sum = _step(steps, "(…)id", "ΔfpSR+ΔfpCR+ΔfpR1", dSR + dCR + dR1, "pt 130, tr.93")
    # Giai đoạn đổ bản → cuối
    Kdf = _step(steps, "Kdf", "1/[1+(Ep/Eci)(Aps/Ac)(1+Ac·epc²/Ic)(1+0,7ψb(tf,ti))]",
                1.0 / (1.0 + n_i * Aps / Ac * (1.0 + Ac * epc ** 2 / Ic)
                       * (1.0 + CREEP_K * psi_b_fi)), "pt 136, tr.95")
    dSD = _step(steps, "ΔfpSD", "εbdf·Ep·Kdf", eps_bdf * Ep * Kdf, "pt 135, tr.95")
    dCD = _step(steps, "ΔfpCD",
                "(Ep/Eci)fcgp[ψb(tf,ti)−ψb(td,ti)]Kdf + (Ep/Ec)Δfcd·ψb(tf,td)·Kdf",
                n_i * fcgp * (psi_b_fi - psi_b_di) * Kdf + Ep / Ec * dfcd * psi_b_fd * Kdf,
                "pt 137, tr.95")
    warnings.append("⚠ pt (137) in ψb(tf,tdi); dùng ψb(tf,td) theo danh mục (LOI-IN #8).")
    dR2 = _step(steps, "ΔfpR2", "= ΔfpR1", dR1, "pt 138, tr.96")
    if Ad > 0:
        if psi_d_fd is None:
            raise ValueRange("bản liên hợp (Ad > 0) cần ψd(tf,td)")
        dfcdf = _step(steps, "Δfcdf",
                      "εddf·Ad·Ecdeck/[1+0,7ψd(tf,td)]·(1/Ac − epc·ed/Ic)",
                      eps_ddf * Ad * Ecdeck / (1.0 + CREEP_K * psi_d_fd)
                      * (1.0 / Ac - epc * ed / Ic), "pt 140, tr.96")
        dSS = _step(steps, "ΔfpSS", "(Ep/Ec)·Δfcdf·Kdf·[1+0,7ψb(tf,td)]",
                    Ep / Ec * dfcdf * Kdf * (1.0 + CREEP_K * psi_b_fd), "pt 139, tr.96")
        warnings.append("⚠ pt (139)–(140): vế trái pt (140) in Kdf → hiểu Δfcdf; pt (139) in Δfcd → "
                        "hiểu Δfcdf; mẫu pt (140) in ψb → hiểu ψd(tf,td) (LOI-IN #9).")
    else:
        dSS = _step(steps, "ΔfpSS", "Ad = 0 (bản không liên hợp, 9.5.4.4)", 0.0, "Điều 9.5.4.4, tr.96")
    df_sum = _step(steps, "(…)df", "ΔfpSD+ΔfpCD+ΔfpR2−ΔfpSS", dSD + dCD + dR2 - dSS, "pt 130, tr.93")
    total = _step(steps, "ΔfpLT", "(…)id + (…)df", id_sum + df_sum, "pt 130, tr.93")
    return {"dfpLT": total, "id": id_sum, "df": df_sum, "Kid": Kid, "Kdf": Kdf,
            "dfpSR": dSR, "dfpCR": dCR, "dfpR1": dR1, "dfpSD": dSD, "dfpCD": dCD,
            "dfpR2": dR2, "dfpSS": dSS, "steps": steps, "warnings": warnings}


def refined_pretensioned(*, ti: float, td: float, tf: float, H: float, VS: float,
                         fci: float, early_dry: bool = False, **kw) -> dict:
    """Bọc lt_refined: tự tính ψb và εbid, εbdf của DẦM theo pt (1)–(7).

    Giả thiết (⚠, reference không ghi rõ): t trong pt (1)/(6) là khoảng thời gian kể từ
    lúc đặt tải/truyền lực: ψb(tf,ti) dùng t = tf−ti, tải lúc ti; ψb(td,ti) dùng
    t = td−ti; ψb(tf,td) dùng t = tf−td, tải lúc td; εbid = εsh(td−ti);
    εbdf = εsh(tf−ti) − εbid. ψd(tf,td), εddf của BẢN phải nhập (psi_d_fd, eps_ddf).
    """
    if not (0 < ti < td < tf):
        raise ValueRange("cần 0 < ti < td < tf (ngày)")
    steps, warnings = [], []
    psi_fi = creep_coefficient(tf - ti, ti, H, VS, fci)["psi"]
    psi_di = creep_coefficient(td - ti, ti, H, VS, fci)["psi"]
    psi_fd = creep_coefficient(tf - td, td, H, VS, fci)["psi"]
    e_id = shrinkage_strain(td - ti, H, VS, fci, early_dry)["eps"]
    e_if = shrinkage_strain(tf - ti, H, VS, fci, early_dry)["eps"]
    _step(steps, "ψb(tf,ti)", f"pt 1, t={tf - ti:g}, ti={ti:g}", psi_fi, "pt 1, tr.23")
    _step(steps, "ψb(td,ti)", f"pt 1, t={td - ti:g}, ti={ti:g}", psi_di, "pt 1, tr.23")
    _step(steps, "ψb(tf,td)", f"pt 1, t={tf - td:g}, ti={td:g}", psi_fd, "pt 1, tr.23")
    _step(steps, "εbid", f"pt 6, t={td - ti:g}", e_id, "pt 6, tr.24")
    _step(steps, "εbdf", "εsh(tf−ti) − εbid", e_if - e_id, "pt 6, tr.24")
    warnings.append("⚠ Cách gán t trong pt (1), (6) cho từng giai đoạn là giả thiết của script "
                    "(reference chỉ định nghĩa t là khoảng thời gian từ lúc đặt tải/cuối bảo dưỡng).")
    r = lt_refined(psi_b_fi=psi_fi, psi_b_di=psi_di, psi_b_fd=psi_fd,
                   eps_bid=e_id, eps_bdf=e_if - e_id, **kw)
    r["steps"] = steps + r["steps"]
    r["warnings"] = warnings + r["warnings"]
    r.update({"psi_b_fi": psi_fi, "psi_b_di": psi_di, "psi_b_fd": psi_fd,
              "eps_bid": e_id, "eps_bdf": e_if - e_id})
    return r


# ---------------------------------------------------------------------------
# Tổng — pt (121), (122)
# ---------------------------------------------------------------------------
def total_loss(dfpES: float, dfpLT: float, dfpF: float = 0.0, dfpA: float = 0.0,
               post: bool = False) -> dict:
    """ΔfpT kéo trước (pt 121) hoặc kéo sau (pt 122), tr.89."""
    steps, warnings = [], []
    if post:
        t = _step(steps, "ΔfpT", "ΔfpF + ΔfpA + ΔfpES + ΔfpLT", dfpF + dfpA + dfpES + dfpLT, "pt 122, tr.89")
        warnings.append("ΔfpA (tụt neo): reference không có công thức — trị số nhập theo yêu cầu khống chế "
                        "ứng suất/nhà sản xuất neo, ghi trong hồ sơ (Điều 9.5.2.1, tr.89).")
    else:
        t = _step(steps, "ΔfpT", "ΔfpES + ΔfpLT", dfpES + dfpLT, "pt 121, tr.89")
    return {"dfpT": t, "steps": steps, "warnings": warnings}
