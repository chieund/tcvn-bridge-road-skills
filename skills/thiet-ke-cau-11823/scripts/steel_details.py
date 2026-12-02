"""Neo đinh chống cắt và sườn tăng cứng của dầm thép I liên hợp — TCVN 11823-6:2017.

Nguồn (đã soi ảnh trang in):
  - Neo đinh và neo thép U: Điều 10.10.1.2–10.10.1.4 (pt 158–162, tr.122–124), 10.10.2 (pt 163–168,
    tr.124), 10.10.3 neo bổ sung (pt 169, tr.125), Qn neo U (pt 182, tr.128),
    10.10.4 (pt 170–181, tr.126–127). Vật liệu neo Fu = 415 MPa (Điều 4.4, tr.32), φsc = 0,85
    (Điều 5.4.2). N theo pt 4 Điều 6.1.2.5.
  - Sườn tăng cứng ngang trung gian: Điều 10.11.1 (pt 183–194, tr.128–130).
  - Sườn tăng cứng gối: Điều 10.11.2 (pt 196–198, tr.131–132), sức kháng dọc trục theo
    Điều 9.2.1 và 9.4.1 (pt 20, 23–25) với Q = 1, chiều dài có hiệu 0,75D.

Chỉ cầu thẳng: Ffat (pt 161–162) và Fp, FT (pt 175, 180) lấy bằng 0.
Đơn vị: mm, MPa, N.
"""
import math

E = 200000.0
PHI_SC = 0.85
PHI_V = 1.00
PHI_B = 1.00
PHI_C = 0.90
FU_STUD = 415.0
PITCH_MAX = 600.0
ADTT_STUD_INFINITE = 960          # Điều 10.10.2: (ADTT)SL ≥ 960 -> Mỏi I, vô hạn
ADTT_CHANNEL_INFINITE = 1850      # Điều 10.10.2: thép U, (ADTT)SL ≥ 1850 -> Mỏi I, vô hạn


# ---------------------------------------------------------------------------
# Neo đinh
# ---------------------------------------------------------------------------
def stud_fatigue_Zr(d, adtt_sl, n_cycles):
    """Zr (N) theo pt 163–165. Trả (Zr, combo, N, alpha)."""
    if adtt_sl >= ADTT_STUD_INFINITE:
        return 38.0 * d * d, "I", None, 38.0
    N = 365 * 75 * n_cycles * adtt_sl                     # pt 4, Điều 6.1.2.5
    alpha = 238.0 - 29.5 * math.log10(N)                    # pt 165
    return alpha * d * d, "II", N, alpha


def channel_fatigue_Zr(W, adtt_sl, n_cycles):
    """Zr (N) của neo thép U theo pt 166–168 (tr.124). W: chiều dài thép U vuông góc bản cánh (mm).

    pt 167 in `Zr = B w`; danh sách ký hiệu Điều 10.10.2 chỉ có W → lấy w = W (xem LOI-IN).
    Trả (Zr, combo, N, B).
    """
    if adtt_sl >= ADTT_CHANNEL_INFINITE:
        return 368.0 * W, "I", None, 368.0                    # pt 166
    N = 365 * 75 * n_cycles * adtt_sl                     # pt 4, Điều 6.1.2.5
    B = 1641.0 - 189.0 * math.log10(N)                      # pt 168
    return B * W, "II", N, B                                # pt 167


def channel_Qn(tf, tw, Lc, fc, Ec):
    """Qn (N) của neo thép U theo pt 182 (tr.128): 0,3·(tf + 0,5·tw)·Lc·√(f'c·Ec)."""
    return 0.3 * (tf + 0.5 * tw) * Lc * math.sqrt(fc * Ec)


def additional_connectors(As, fsr, Zr):
    """Số neo bổ sung tại điểm đổi dấu mô men do tĩnh tải, pt 169 (tr.125): nAC = As·fsr/Zr."""
    return As * fsr / Zr


def stud_Qn(d, fc, Ec, Fu=FU_STUD):
    """Qn (N) theo pt 181."""
    Asc = math.pi * d * d / 4
    conc = 0.5 * Asc * math.sqrt(fc * Ec)
    return min(conc, Asc * Fu), conc, Asc * Fu, Asc


def concrete_Ec(fc, wc=2400.0, K1=1.0):
    """Ec theo pt (8) Phần 5: 0,0017·K1·wc²·f'c^0,33."""
    return 0.0017 * K1 * wc * wc * fc ** 0.33


def check_studs(d, h, n_row, fc, Ec, bs, ts, steel_force, Vf_N, Q, I, adtt_sl, n_cycles,
                pitch=None, Fu=FU_STUD, Pn_force=None, row_spacing=None, bf=None,
                channel=None, nac=None):
    """Neo đinh trên cầu thẳng.

    steel_force: Fyw·D·tw + Fyt·bft·tft + Fyc·bfc·tfc (N, pt 174/178).
    Vf_N: biên độ lực cắt đứng do tổ hợp mỏi (đã nhân γ mỏi, N). Q (mm³), I (mm⁴) liên hợp ngắn hạn.
    Pn_force: None -> nhịp giản đơn / không liên hợp ở M âm (pt 172–174);
              True -> nhịp liên tục liên hợp ở M âm, thêm Pn (pt 176–179) cho đoạn tới gối giữa.
    channel: dict(tf, tw, Lc) -> neo thép U thay neo đinh (Zr pt 166–168 với W = Lc, Qn pt 182);
             khi đó d, h, Fu bị bỏ qua.
    nac: dict(As, fsr) -> thêm số neo bổ sung tại điểm đổi dấu mô men (pt 169).
    """
    r = dict(notes=[], kind="channel" if channel else "stud")
    if channel:
        Zr, combo, N, alpha = channel_fatigue_Zr(channel["Lc"], adtt_sl, n_cycles)
    else:
        r["h_d_ok"] = h / d >= 4.0                                       # 10.10.1.1
        Zr, combo, N, alpha = stud_fatigue_Zr(d, adtt_sl, n_cycles)
    Vsr = Vf_N * Q / I                                                    # pt 159–160, Ffat = 0
    p_req = n_row * Zr / Vsr if Vsr > 0 else float("inf")                 # pt 158
    p_max = min(p_req, PITCH_MAX)
    p_min = 0.0 if channel else 6 * d                                     # 6d chỉ cho neo đinh
    r.update(Zr=Zr, combo=combo, N=N, alpha=alpha, Vsr=Vsr, p_req=p_req, p_max=p_max, p_min=p_min)
    if pitch is not None:
        r["pitch_ok"] = p_min <= pitch <= p_max
    if row_spacing is not None and not channel:
        r["transverse_ok"] = row_spacing >= 4 * d                        # 10.10.1.3
    if channel:
        Qn = channel_Qn(channel["tf"], channel["tw"], channel["Lc"], fc, Ec)   # pt 182
        Qc, Qs, Asc = Qn, None, None
    else:
        Qn, Qc, Qs, Asc = stud_Qn(d, fc, Ec, Fu)
    Qr = PHI_SC * Qn                                                      # pt 170
    P1p = 0.85 * fc * bs * ts                                             # pt 173
    Pp = min(P1p, steel_force)                                            # pt 174
    r.update(Asc=Asc, Qn=Qn, Qn_conc=Qc, Qn_steel=Qs, Qr=Qr, P1p=P1p, P2p=steel_force, Pp=Pp)
    P = Pp                                                                # pt 172, Fp = 0
    r["n_req"] = math.ceil(P / Qr - 1e-9)                                 # pt 171
    if Pn_force:
        P2n = 0.45 * fc * bs * ts                                         # pt 179
        Pn = min(steel_force, P2n)                                        # pt 178
        PT = Pp + Pn                                                      # pt 177, FT = 0
        r.update(P2n=P2n, Pn=Pn, PT=PT, n_req_T=math.ceil(PT / Qr - 1e-9))
    r["P"] = P
    if nac:
        r["nAC"] = additional_connectors(nac["As"], nac["fsr"], Zr)
        r["nAC_req"] = math.ceil(r["nAC"] - 1e-9)
    return r


# ---------------------------------------------------------------------------
# Sườn tăng cứng ngang trung gian — Điều 10.11.1
# ---------------------------------------------------------------------------
def transverse_stiffener(D, tw, Fyw, bt, tp, Fys, d0, bf, pair=True, Vu=None, Vn=None, C=None,
                         long_bl=None, long_Il=None):
    """Kiểm tra pt 183–192. d0: bề rộng nhỏ hơn của hai khoang kề (mm).
    Vu, Vn, C (N, N, -) của khoang: khi Vu > φv·Vcr thì khoang dùng trường kéo (pt 191–192)."""
    r = dict()
    r["bt_min"] = 50 + D / 30                                             # pt 183
    r["ok183"] = bt >= r["bt_min"]
    r["ok184"] = 16.0 * tp >= bt >= 0.25 * bf                             # pt 184
    if pair:
        It = tp * (2 * bt + tw) ** 3 / 12                                 # quanh giữa bản bụng
    else:
        It = tp * bt ** 3 / 3                                             # quanh mặt tiếp xúc
    b = min(d0, D)
    J = max(2.5 / (d0 / D) ** 2 - 2.0, 0.5)                               # pt 189
    It1 = b * tw ** 3 * J                                                 # pt 187
    Fcrs = min(0.31 * E / (bt / tp) ** 2, Fys)                            # pt 190
    rho_t = max(Fyw / Fcrs, 1.0)
    It2 = D ** 4 * rho_t ** 1.3 / 40 * (Fyw / E) ** 1.5                   # pt 188
    r.update(It=It, b=b, J=J, It1=It1, Fcrs=Fcrs, rho_t=rho_t, It2=It2)
    Vp = 0.58 * Fyw * D * tw                                              # pt 194
    tension = False
    if Vu is not None and C is not None and Vn is not None:
        Vcr = C * Vp                                                      # pt 193
        r["Vcr"] = Vcr
        tension = Vu > PHI_V * Vcr
        if tension:
            rho_w = min(max((Vu - PHI_V * Vcr) / (PHI_V * Vn - Vcr), 0.0), 1.0)
            r["rho_w"] = rho_w
    r["tension"] = tension
    if not tension:
        r["It_req"], r["eq"] = min(It1, It2), "185–186 (giá trị nhỏ hơn)"
    elif It2 > It1:
        r["It_req"], r["eq"] = It1 + (It2 - It1) * r["rho_w"], "191"
    else:
        r["It_req"], r["eq"] = It2, "192"
    r["okI"] = It >= r["It_req"]
    r["ok"] = r["ok183"] and r["ok184"] and r["okI"]
    if long_bl is not None and long_Il is not None:
        # Khoang có sườn tăng cứng dọc: thêm pt 195 (tr.131) It ≥ (bt/bλ)·(D/(3,0·do))·Iλ
        r["It195"] = (bt / long_bl) * (D / (3.0 * d0)) * long_Il
        r["ok195"] = It >= r["It195"]
        r["ok"] = r["ok"] and r["ok195"]
    return r


# ---------------------------------------------------------------------------
# Sườn tăng cứng gối — Điều 10.11.2
# ---------------------------------------------------------------------------
def bearing_stiffener(D, tw, Fyw, bt, tp, Fys, Ru, clip=0.0, pairs=1, spacing=0.0, bf=None):
    """Sườn kép hàn hai bên bản bụng. pairs: số cặp (1 hoặc 2), spacing: khoảng cách tim hai cặp.
    clip: phần vát góc tránh đường hàn cánh–bụng (mm), Apn = 2·pairs·(bt − clip)·tp."""
    r = dict(notes=[])
    r["bt_max"] = 0.48 * tp * math.sqrt(E / Fys)                          # pt 196
    r["ok196"] = bt <= r["bt_max"]
    if bf is not None and 2 * bt + tw > bf + 1e-9:
        r["notes"].append("sườn nhô ra ngoài mép bản cánh; Apn chỉ tính phần trong mép cánh")
        bt_in = (bf - tw) / 2
    else:
        bt_in = bt
    Apn = 2 * pairs * (bt_in - clip) * tp
    Rsb_n = 1.4 * Apn * Fys                                               # pt 198
    r.update(Apn=Apn, Rsb_n=Rsb_n, Rsb_r=PHI_B * Rsb_n)                   # pt 197
    # Mặt cắt cột có hiệu (10.11.2.4.2): sườn + dải bản bụng 9tw mỗi bên
    strip = 18 * tw + tp + (pairs - 1) * spacing
    web_factor = min(Fyw / Fys, 1.0)                                      # Fyw < Fys -> giảm theo tỷ lệ
    A_st = 2 * pairs * bt * tp
    A_web = strip * tw * web_factor
    Ag = A_st + A_web
    I = pairs * tp * (2 * bt + tw) ** 3 / 12 + strip * web_factor * tw ** 3 / 12 - pairs * tp * tw ** 3 / 12
    rs = math.sqrt(I / Ag)
    KL = 0.75 * D                                                         # 10.11.2.4.1
    Pe = math.pi ** 2 * E / (KL / rs) ** 2 * Ag                           # pt 25
    P0 = Fys * Ag                                                         # Q = 1
    Pn = 0.658 ** (P0 / Pe) * P0 if Pe / P0 >= 0.44 else 0.877 * Pe       # pt 23–24
    r.update(strip=strip, web_factor=web_factor, Ag=Ag, I=I, rs=rs, KL=KL, slender=KL / rs,
             Pe=Pe, P0=P0, Pn=Pn, Pr=PHI_C * Pn, eq_Pn="23" if Pe / P0 >= 0.44 else "24")
    r["ok_bearing"] = Ru <= r["Rsb_r"]
    r["ok_axial"] = Ru <= r["Pr"]
    r["ok"] = r["ok196"] and r["ok_bearing"] and r["ok_axial"]
    return r
