"""Dầm thép chữ I liên hợp chịu mô men dương — TCVN 11823-6:2017.

Nguồn (đã soi ảnh trang in):
  - Mp, Ȳ: Bảng D1 Phụ lục D (tr.238). Cốt thép dọc bỏ qua (Prb = Prt = 0), được phép
    theo D1 "xét thiên về an toàn" -> TH III–VII gộp thành một: PNA trong bản bê tông.
    Điều kiện TH I in thiếu Ps; dùng điều kiện suy từ chính pt Ȳ của TH I (Ȳ ≥ 0), xem LOI-IN.md.
  - Dcp: D3.2 pt (D4) (tr.241–242); PNA không qua bản bụng -> Dcp = 0.
  - Đặc chắc: Điều 10.6.2.2 (tr.111): Fyc ≤ 485 MPa, pt 93 D/tw ≤ 150 (tr.103), pt 113.
  - Mn: Điều 10.7.1.2 pt 117–119 (tr.113); pt 116 với fℓ = 0; độ dẻo pt 124 (tr.114).
  - φf = 1,00 (Điều 5.4.2), E = 200 000 MPa (Điều 4.1).

Đơn vị: mm, MPa, N; mô men vào/ra kN·m ở hàm check_positive.
"""
import math

E = 200000.0
PHI_F = 1.00
FY_COMPACT_MAX = 485.0


def plastic_moment(bs, ts, fc, bc, tc, D, tw, bt, tt, Fyc, Fyw, Fyt, th=0.0):
    """Mp và vị trí PNA theo Bảng D1. th: chiều cao vút (đáy bản -> đỉnh cánh trên).
    Trả về dict: case, Ybar (theo gốc của từng TH), Dp (từ đỉnh bản), Mp (N·mm), Dcp, lực."""
    Ps = 0.85 * fc * bs * ts
    Pc, Pw, Pt = Fyc * bc * tc, Fyw * D * tw, Fyt * bt * tt
    top_c = ts + th                      # đỉnh cánh trên, tính từ đỉnh bản
    top_w = top_c + tc
    if Pt + Pw >= Pc + Ps:               # TH I — PNA trong bản bụng, Ȳ từ đỉnh bụng
        case = "I"
        y = D / 2 * ((Pt - Pc - Ps) / Pw + 1)
        ds, dc, dt = y + tc + th + ts / 2, y + tc / 2, D - y + tt / 2
        mp = Pw / (2 * D) * (y ** 2 + (D - y) ** 2) + Ps * ds + Pc * dc + Pt * dt
        dp, dcp = top_w + y, y
    elif Pt + Pw + Pc >= Ps:             # TH II — PNA trong cánh trên, Ȳ từ đỉnh cánh
        case = "II"
        y = tc / 2 * ((Pw + Pt - Ps) / Pc + 1)
        ds, dw, dt = y + th + ts / 2, tc - y + D / 2, tc - y + D + tt / 2
        mp = Pc / (2 * tc) * (y ** 2 + (tc - y) ** 2) + Ps * ds + Pw * dw + Pt * dt
        dp, dcp = top_c + y, 0.0
    else:                                # TH III–VII (Prb = Prt = 0) — PNA trong bản, Ȳ từ đỉnh bản
        case = "III-VII"
        y = ts * (Pc + Pw + Pt) / Ps
        dc = top_c - y + tc / 2
        dw = top_w - y + D / 2
        dt = top_w - y + D + tt / 2
        mp = y ** 2 * Ps / (2 * ts) + Pc * dc + Pw * dw + Pt * dt
        dp, dcp = y, 0.0
    return dict(case=case, Ybar=y, Dp=dp, Dt=top_w + D + tt, Mp=mp, Dcp=dcp,
                Ps=Ps, Pc=Pc, Pw=Pw, Pt=Pt)


def nominal_moment(Mp, Dp, Dt):
    """Điều 10.7.1.2 pt 117 / 118."""
    return Mp if Dp <= 0.1 * Dt else Mp * (1.07 - 0.7 * Dp / Dt)


def check_positive(bs, ts, fc, bc, tc, D, tw, bt, tt, Fyc, Fyw, Fyt, th=0.0,
                   Mu=None, continuous=False, My_kNm=None, Rh=1.0):
    """Kiểm tra mặt cắt liên hợp đặc chắc chịu mô men dương (cầu thẳng). Mu, My: kN·m."""
    if continuous and My_kNm is None:
        raise ValueError("dầm liên tục: cần My (Phụ lục D2) để kiểm tra pt 119")
    r = plastic_moment(bs, ts, fc, bc, tc, D, tw, bt, tt, Fyc, Fyw, Fyt, th)
    lim113 = 3.76 * math.sqrt(E / Fyc)
    checks = {
        "Fyc485": Fyc <= FY_COMPACT_MAX,
        "pt93": D / tw <= 150,
        "pt113": 2 * r["Dcp"] / tw <= lim113,
    }
    compact = all(checks.values())
    mn = nominal_moment(r["Mp"], r["Dp"], r["Dt"])
    mn_raw, cap = mn, None
    if continuous:
        cap = 1.3 * Rh * My_kNm * 1e6
        mn = min(mn, cap)
    mr = PHI_F * mn
    r.update(checks=checks, compact=compact, lim113=lim113, Mn_raw=mn_raw, cap119=cap,
             Mn=mn, Mr=mr, ductile=r["Dp"] <= 0.42 * r["Dt"], Mu=Mu)
    r["ok"] = None if Mu is None else (compact and r["ductile"] and Mu * 1e6 <= mr)
    return r


# ---------------------------------------------------------------------------
# Đặc trưng đàn hồi — dùng cho My (Phụ lục D2) và ứng suất fbu (Điều 10.1.1.1)
# ---------------------------------------------------------------------------
def _props(parts):
    """parts = [(A, y, I0)] với y đo từ đáy cánh dưới (mm). Trả về (A, ȳ, I)."""
    A = sum(a for a, _, _ in parts)
    yb = sum(a * y for a, y, _ in parts) / A
    I = sum(i0 + a * (y - yb) ** 2 for a, y, i0 in parts)
    return A, yb, I


def _rect(b, h, y0):
    return (b * h, y0 + h / 2, b * h ** 3 / 12)


def steel_parts(btop, ttop, D, tw, bbot, tbot):
    return [_rect(bbot, tbot, 0.0), _rect(tw, D, tbot), _rect(btop, ttop, tbot + D)]


def flange_moduli(parts, d):
    """Mô đun mặt cắt tại thớ ngoài cánh dưới (y = 0) và cánh trên (y = d)."""
    _, yb, I = _props(parts)
    return dict(ybar=yb, I=I, S_bot=I / yb, S_top=I / (d - yb))


def yield_moment_positive(bs, ts, bc, tc, D, tw, bt, tt, Fyc, Fyt, n,
                          MD1_kNm, MD2_kNm, th=0.0):
    """My mặt cắt liên hợp mô men dương — Phụ lục D2.2 pt (D1)–(D2), tr.239–240.
    SNC: thép; SLT: bản tính đổi 3n; SST: bản tính đổi n (bê tông bỏ phần chịu kéo:
    yêu cầu trục trung hòa nằm dưới đáy bản). Trả về dict với My (kN·m) và các S."""
    steel = steel_parts(bc, tc, D, tw, bt, tt)
    d = tt + D + tc
    y_slab = d + th + ts / 2
    out = {"SNC": flange_moduli(steel, d)}
    for key, ratio in (("SLT", 3 * n), ("SST", n)):
        parts = steel + [(bs * ts / ratio, y_slab, bs / ratio * ts ** 3 / 12)]
        _, yb, _ = _props(parts)
        if yb > d + th:
            raise ValueError(f"trục trung hòa mặt cắt {key} nằm trong bản bê tông — ngoài phạm vi")
        out[key] = flange_moduli(parts, d)
    md1, md2 = MD1_kNm * 1e6, MD2_kNm * 1e6
    my = {}
    for flange, side, fy in (("top", "S_top", Fyc), ("bot", "S_bot", Fyt)):
        mad = out["SST"][side] * (fy - md1 / out["SNC"][side] - md2 / out["SLT"][side])
        my[flange] = dict(MAD=mad, My=md1 + md2 + mad)
    out.update(by_flange=my, My_kNm=min(v["My"] for v in my.values()) / 1e6,
               MD1=md1, MD2=md2)
    return out


# ---------------------------------------------------------------------------
# Mô men âm — Điều 10.8 (mặt cắt liên hợp chịu mô men âm), tr.115–118
# ---------------------------------------------------------------------------
def web_load_shedding(Dc, tw, bfc, tfc, Fyc):
    """Rb — Điều 10.1.10.2: pt 88 (Rb = 1) hoặc pt 89 với awc pt 91, λrw pt 90.
    pt 89 in 'a' ở tử số (tr.102): dùng awc (xem LOI-IN.md)."""
    lam_rw = 5.7 * math.sqrt(E / Fyc)
    awc = 2 * Dc * tw / (bfc * tfc)
    if 2 * Dc / tw <= lam_rw:
        return 1.0, lam_rw, awc
    rb = 1 - awc / (1200 + 300 * awc) * (2 * Dc / tw - lam_rw)
    return min(rb, 1.0), lam_rw, awc


def flange_local_buckling(bfc, tfc, Fyc, Fyw, Fyt, Rb, Rh=1.0):
    """Fnc oằn cục bộ — pt 128–132. pt 131–132 in Fyt: tính với Fyt và Fyc, lấy nhỏ hơn."""
    fyr = max(min(0.7 * Fyc, Fyw), 0.5 * Fyc)
    lam_f = bfc / (2 * tfc)
    res = []
    for fy_lim in sorted({Fyt, Fyc}):
        lpf, lrf = 0.38 * math.sqrt(E / fy_lim), 0.56 * math.sqrt(E / fy_lim)
        if lam_f <= lpf:
            fnc = Rb * Rh * Fyc
        else:
            fnc = (1 - (1 - fyr / (Rh * Fyc)) * (lam_f - lpf) / (lrf - lpf)) * Rb * Rh * Fyc
        res.append(dict(Fnc=fnc, lam_f=lam_f, lam_pf=lpf, lam_rf=lrf, Fy_lim=fy_lim))
    return min(res, key=lambda r: r["Fnc"]), fyr


def lateral_torsional_buckling(Lb, bfc, tfc, Dc, tw, Fyc, Fyr, Rb, Cb=1.0, Rh=1.0):
    """Fnc oằn xoắn ngang — pt 133–141. pt 141 dùng Dc·tw (bản in 'Dt'), pt 135 áp dụng
    khi Lb ≥ Lr (bản in 'Lb > Lp') — xem LOI-IN.md."""
    rt = bfc / math.sqrt(12 * (1 + Dc * tw / (3 * bfc * tfc)))
    lp = 1.0 * rt * math.sqrt(E / Fyc)
    lr = math.pi * rt * math.sqrt(E / Fyr)
    cap = Rb * Rh * Fyc
    fcr = Cb * Rb * math.pi ** 2 * E / (Lb / rt) ** 2 if Lb > 0 else math.inf
    if Lb <= lp:
        fnc, eq = cap, "133"
    elif Lb < lr:
        fnc = min(Cb * (1 - (1 - Fyr / (Rh * Fyc)) * (Lb - lp) / (lr - lp)) * cap, cap)
        eq = "134"
    else:
        fnc, eq = min(fcr, cap), "135"
    return dict(Fnc=fnc, eq=eq, rt=rt, Lp=lp, Lr=lr, Fcr=fcr)


def check_negative(btop, ttop, D, tw, bbot, tbot, Fyc, Fyw, Fyt, Ar, yr, Lb,
                   MD1_kNm, MD2_kNm, MLL_kNm, Cb=1.0):
    """Mặt cắt liên hợp chịu mô men âm, cánh dưới chịu nén, cánh trên chịu kéo.
    Ar: diện tích cốt thép dọc trong bề rộng có hiệu (mm²), yr: tim cốt thép tính từ
    đỉnh cánh trên (mm, dương lên trên). Mô men: trị tuyệt đối, đã nhân hệ số (kN·m).
    Rh = 1,0: yêu cầu Fyw ≥ Fyc và Fyt (Điều 10.1.10.1). fℓ = 0."""
    if Fyw < max(Fyc, Fyt):
        raise ValueError("mặt cắt lai (Fyw < Fy cánh) — Rh theo pt 85, ngoài phạm vi")
    steel = steel_parts(btop, ttop, D, tw, bbot, tbot)
    d = tbot + D + ttop
    snc = flange_moduli(steel, d)
    comp = steel + ([(Ar, d + yr, 0.0)] if Ar > 0 else [])
    scr = flange_moduli(comp, d)
    md1, mc = MD1_kNm * 1e6, (MD2_kNm + MLL_kNm) * 1e6
    f_bot = md1 / snc["S_bot"] + mc / scr["S_bot"]          # nén, cánh dưới
    f_top = md1 / snc["S_top"] + mc / scr["S_top"]          # kéo, cánh trên
    Dc = max(scr["ybar"] - tbot, 0.0)                       # D3.1: thép + cốt thép dọc
    rb, lam_rw, awc = web_load_shedding(Dc, tw, bbot, tbot, Fyc)
    flb, fyr = flange_local_buckling(bbot, tbot, Fyc, Fyw, Fyt, rb)
    ltb = lateral_torsional_buckling(Lb, bbot, tbot, Dc, tw, Fyc, fyr, rb, Cb)
    fnc = min(flb["Fnc"], ltb["Fnc"])
    fnt = 1.0 * Fyt                                         # pt 144, Rh = 1
    return dict(Snc=snc, Scr=scr, f_comp=f_bot, f_tens=f_top, Dc=Dc, Rb=rb, lam_rw=lam_rw,
                awc=awc, Fyr=fyr, flb=flb, ltb=ltb, Fnc=fnc, Fnt=fnt,
                ok_comp=f_bot <= PHI_F * fnc, ok_tens=f_top <= PHI_F * fnt,
                pt93=D / tw <= 150)


# ---------------------------------------------------------------------------
# Sức kháng cắt bản bụng — Điều 10.9 (tr.119–121, đã soi ảnh)
# ---------------------------------------------------------------------------
PHI_V = 1.00                     # Điều 5.4.2
K_UNSTIFFENED = 5.0              # Điều 10.9.2


def shear_ratio_C(D, tw, Fyw, k):
    """C theo pt 151–153. Trả về (C, pt, C_in) với C_in là trị theo dạng in của pt 153
    (có căn trên Ek/Fyw — LOI-IN.md); C dùng dạng liên tục không căn."""
    lam = D / tw
    s = math.sqrt(E * k / Fyw)
    if lam < 1.12 * s:
        return 1.0, "151", None
    if lam <= 1.40 * s:          # bản in: "< 1,40" ở pt 152 và "> 1,40" ở pt 153; điểm = gộp vào 152
        return 1.12 / lam * s, "152", None
    return 1.57 / lam ** 2 * (E * k / Fyw), "153", 1.57 / lam ** 2 * s


def shear_k(D, d0):
    """k theo pt 154."""
    return 5.0 + 5.0 / (d0 / D) ** 2


def check_shear(D, tw, Fyw, Vu_kN=None, d0=None, end_panel=False, longitudinal=False,
                bfc=None, tfc=None, bft=None, tft=None):
    """Sức kháng cắt bản bụng dầm I — Điều 10.9.1–10.9.3.3.

    d0 = None -> không tăng cứng (10.9.2). Khoang được coi là tăng cứng khi d0 ≤ 3D
    (không sườn dọc) hoặc ≤ 1,5D (có sườn dọc) — Điều 10.9.1; quá giới hạn -> không tăng cứng.
    end_panel: khoang biên, pt 156, d0 ≤ 1,5D (Điều 10.9.3.3).
    Trả dict; lực N, ứng suất MPa; Vu, Vr đổi ra kN."""
    if end_panel and d0 is None:
        raise ValueError("khoang biên cần d0")
    Vp = 0.58 * Fyw * D * tw                                  # pt 147/150/157
    r = dict(Vp=Vp, lam=D / tw, d0=d0, notes=[])
    d0_max = (1.5 if longitudinal else 3.0) * D
    stiffened = d0 is not None and d0 <= d0_max
    if d0 is not None and not stiffened:
        r["notes"].append(f"d0 = {d0:g} > {d0_max / D:g}D → coi như không tăng cứng (Điều 10.9.1)")
    if end_panel and d0 > 1.5 * D:
        r["notes"].append("khoang biên: d0 phải ≤ 1,5D (Điều 10.9.3.3) — KHÔNG ĐẠT cấu tạo")
        r["end_d0_ok"] = False
    else:
        r["end_d0_ok"] = True
    if not stiffened:
        k = K_UNSTIFFENED
        C, eq, C_in = shear_ratio_C(D, tw, Fyw, k)
        Vn, case = C * Vp, "10.9.2 (pt 146)"
    else:
        k = shear_k(D, d0)
        C, eq, C_in = shear_ratio_C(D, tw, Fyw, k)
        if end_panel:
            Vn, case = C * Vp, "10.9.3.3 (pt 156)"
        else:
            if None in (bfc, tfc, bft, tft):
                raise ValueError("khoang trong có sườn tăng cứng cần bfc, tfc, bft, tft cho pt 148")
            ratio = 2 * D * tw / (bfc * tfc + bft * tft)
            r["ratio148"] = ratio
            a = d0 / D
            if ratio <= 2.5:
                Vn, case = Vp * (C + 0.87 * (1 - C) / math.sqrt(1 + a * a)), "10.9.3.2 (pt 149)"
            else:
                Vn, case = Vp * (C + 0.87 * (1 - C) / (math.sqrt(1 + a * a) + a)), "10.9.3.2 (pt 155)"
    r.update(stiffened=stiffened, k=k, C=C, C_eq=eq, C_printed=C_in, Vn=Vn, case=case,
             Vr=PHI_V * Vn, lam_max=300.0 if longitudinal else 150.0)
    r["dim_ok"] = r["lam"] <= r["lam_max"]                      # pt 93 / 94
    if Vu_kN is not None:
        r["Vu"] = Vu_kN * 1e3
        r["ok"] = r["Vu"] <= r["Vr"] and r["dim_ok"] and r["end_d0_ok"]
    return r
