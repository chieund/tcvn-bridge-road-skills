"""Sức kháng dọc trục cọc theo đất nền — TCVN 11823-10:2017 (tính sơ bộ).

Nguồn (chép theo ảnh trang in, xem references/phan-10-coc.md, phan-10-nen-mong.md mục A.2–A.3,
LOI-IN.md mục phan-10-*):
  - Cọc đóng, phân tích tĩnh: Điều 7.3.8.6 (pt 58–72, tr.76–88); φ theo Bảng 9 (tr.33–34).
  - Nhóm cọc, nhổ: Điều 7.3.9–7.3.11 (pt 73–75, tr.89–91).
  - Lún nhóm cọc, móng tương đương: Điều 7.2.3.1–7.2.3.2 (pt 52–54, Hình 15–16, tr.66–69, đã soi
    ảnh) — tái dùng footing.py (pt 9–18, Bảng 13) cho lún đàn hồi / cố kết / Hough. Các hàm lún nhóm
    trả dict kiểu footing.py ("buoc", "canh_bao", "ket_luan") vì gộp bước của footing.py.
    Phần 10 KHÔNG có công thức phân phối tải lên từng cọc (7.1.6.1 tr.65 chuyển sang Phần 4) -> không cài.
  - Cọc khoan nhồi: Điều 8.3.5 (pt 82–100, tr.106–111), Bảng 22 (tr.111); φ theo Bảng 10 (tr.36);
    nhóm cọc khoan Điều 8.3.6, Bảng 23 (tr.113); nhổ Điều 8.3.7.

Các hệ số đọc từ biểu đồ (Hình 18–31: α Tomlinson, β Esrig–Kirby, λ, Kδ, CF, δ, αt, N'q, qL,
Ks,c) KHÔNG số hóa trong reference -> người dùng nhập, hàm ghi cảnh báo.

Chỗ ⚠ (theo cách hiểu trong reference, luôn trả cảnh báo khi dùng tới):
  - Bảng 9 tr.34 cột φ lệch dòng: Nordlund 0,45 / SPT 0,30 / CPT 0,50 / đá 0,45 (hiểu dời một dòng).
  - Pt 82 (8.3.5), 8.3.7.2: bản in dẫn "Bảng 12" -> dùng Bảng 10.
  - Pt 94: vế trái in σ'v/pa -> hiểu σ'p/pa.
  - Pt 68: qL in "gấp 8 lần giá trị 0,4N160 (cát), 6 lần 0,3N160 (cát bột)" — trộn hệ số đơn vị Anh
    (8·N160, 6·N160 ksf) với hệ số SI. Dùng qL = 0,4·N160 / 0,3·N160 (MPa): khớp Hình 29 (qL ≤ ~35 MPa);
    đọc theo chữ (3,2·N160) thì trần không bao giờ khống chế. Cảnh báo in cả hai số.
  - Pt 72: ảnh tr.88 in hệ số (Li / 8Di) cho đoạn từ mặt đất tới 8D (reference chép ngược "8D/Li").

Đơn vị nội bộ: N, mm, MPa. γ' nhập theo kN/m³ (đổi ×1e-6 -> N/mm³).
"""
import math

PA = 0.101                       # áp suất khí quyển (MPa), pt 87, 93, 96
GAMMA_UNIT = 1e-6                # kN/m³ -> N/mm³

# ---------------------------------------------------------------------------
# Bảng 9 (tr.33–34) — cọc đóng
# ---------------------------------------------------------------------------
PHI_DRIVEN = {                    # φstat: ma sát thành + mũi
    "alpha": 0.35, "beta": 0.25, "lambda": 0.40,
    "nordlund": 0.45, "spt": 0.30, "cpt": 0.50,     # ⚠ cột lệch dòng, hiểu dời một dòng
    "rock": 0.45,
}
PHI_DRIVEN_UPLIFT = {             # φup cọc đơn
    "nordlund": 0.35, "alpha": 0.25, "beta": 0.20, "lambda": 0.30,
    "spt": 0.25, "cpt": 0.40, "static_test": 0.60, "dynamic_test": 0.50,
}
PHI_DRIVEN_BLOCK = 0.60           # φb1 móng khối quy ước, sét
PHI_DRIVEN_UPLIFT_GROUP = 0.50    # φug mọi loại đất

# ---------------------------------------------------------------------------
# Bảng 10 (tr.36) — cọc khoan nhồi
# ---------------------------------------------------------------------------
PHI_DRILLED = {
    "side_clay": 0.45, "tip_clay": 0.40,
    "side_sand": 0.55, "tip_sand": 0.50,
    "side_igm": 0.60, "tip_igm": 0.55,
    "side_rock": 0.55,            # Kulhawy et al. (2005) / Brown et al. (2010)
    "side_rock_ck": 0.50,         # Carter & Kulhawy (1988)
    "tip_rock": 0.50,
    "block_clay": 0.55,
    "up_clay": 0.35, "up_sand": 0.45, "up_rock": 0.40,
    "up_group": 0.45,
    "load_test": 0.70, "uplift_load_test": 0.60,
}
SINGLE_SHAFT_FACTOR = 0.80        # móng chỉ một cọc đỡ trụ: giảm 20% (tr.35)

# Bảng 22 (tr.111): RQD -> (khe nứt khép kín, khe nứt hở/trét mùn)
ALPHA_E = {100: (1.00, 0.85), 70: (0.85, 0.55), 50: (0.60, 0.55), 30: (0.50, 0.50), 20: (0.45, 0.45)}

# Bảng 23 (tr.113): hệ số nhóm cọc khoan trong cát, (s/D, η)
ETA_DRILLED_SAND = {"mot_hang": [(2.0, 0.9), (3.0, 1.0)],
                    "nhieu_hang": [(2.5, 0.67), (3.0, 0.8), (4.0, 1.0)]}

# Hằng số lời văn
DRIVEN_TIP_SU_FACTOR = 9.0        # pt 65
SPT_TIP_COEF = 0.038              # pt 68
SPT_QL = {"cat": (8.0, 0.4), "cat_bot": (6.0, 0.3)}     # pt 68: "gấp 8 lần 0,4N160", "6 lần 0,3N160"
SPT_SIDE_DISPL = 0.0019           # pt 69
SPT_SIDE_NONDISPL = 0.00096       # pt 70
NORDLUND_SIGMA_TIP_MAX = 0.15     # pt 67, σ'v chân cọc ≤ 0,15 MPa
ETA_CLAY = ((2.5, 0.65), (6.0, 1.0))                    # 7.3.9
DRILLED_TOP_EXCLUDE = 1500.0      # 8.3.5.1.2
DRILLED_CLAY_QP_MAX = 4.0         # pt 88
DRILLED_NC_MAX = 9.0              # pt 89
DRILLED_SU_SOFT = 0.024           # 8.3.5.1.3 -> Nc × 0,67
DRILLED_NC_SOFT_FACTOR = 0.67
DRILLED_SAND_QP_COEF = 0.057      # pt 95
DRILLED_SAND_QP_MAX = 3.0
DRILLED_SAND_N60_MAX = 50
OCR_M = {"cat": 0.6, "cat_bot": 0.8}                    # pt 93
ROCK_TIP_INTACT = 2.5             # pt 98

W_TABLE9 = ("Bảng 9 tr.34 cột φ lệch một dòng; skill dùng cách hiểu dời một dòng "
            "(Nordlund 0,45 / SPT 0,30 / CPT 0,50 / đá 0,45). Đọc nguyên văn: Nordlund 0,3, SPT 0,5, "
            "CPT 0,45 — cần kỹ sư xác nhận (LOI-IN phan-10-nen-mong mục 21).")
W_TABLE12 = ("Bản in 8.3.5 (tr.106) và 8.3.7.2 dẫn φ theo \"Bảng 12\" (hệ số kết cấu cọc siêu nhỏ); "
             "skill dùng Bảng 10 (tr.36).")


def _step(steps, ref, text):
    steps.append({"ref": ref, "text": text})


def _f(v, d=4):
    return f"{v:.{d}g}" if abs(v) < 1e5 else f"{v:.4e}"


def section_props(D, shape="tron", perimeter=None, area=None):
    """Chu vi (mm) và diện tích mũi (mm²): tròn đường kính D hoặc vuông cạnh D; có thể ghi đè."""
    if shape == "tron":
        p, a = math.pi * D, math.pi * D * D / 4
    elif shape == "vuong":
        p, a = 4 * D, D * D
    else:
        raise ValueError("shape phải là 'tron' hoặc 'vuong'")
    return (perimeter if perimeter is not None else p), (area if area is not None else a)


def _profile(layers, sigma0=0.0):
    """Gắn z_top, z_mid, σ'v giữa lớp, σ'v đáy lớp (MPa) cho từng lớp."""
    z, sv, out = 0.0, sigma0, []
    for L in layers:
        h = float(L["h"])
        if h <= 0:
            raise ValueError("chiều dày lớp phải > 0")
        g = float(L.get("g", 0.0)) * GAMMA_UNIT
        out.append(dict(L, z_top=z, z_mid=z + h / 2, z_bot=z + h,
                        sv_mid=sv + g * h / 2, sv_bot=sv + g * h))
        z += h
        sv += g * h
    return out


def parse_layer(spec):
    """'h=5000 type=dinh method=alpha su=0.05 g=8 alpha=0.9' -> dict (dùng cho CLI)."""
    d = {}
    for tok in spec.replace(",", " ").split():
        k, _, v = tok.partition("=")
        if not _:
            raise ValueError(f"lớp đất: '{tok}' phải dạng khóa=giá_trị")
        if v.lower() in ("true", "false"):
            d[k] = v.lower() == "true"
        else:
            try:
                d[k] = float(v)
            except ValueError:
                d[k] = v
    if "h" not in d or "type" not in d:
        raise ValueError("lớp đất cần ít nhất h=… type=…")
    return d


# ---------------------------------------------------------------------------
# Cọc đóng — Điều 7.3.8.6
# ---------------------------------------------------------------------------
def _driven_side(L, D, perim, displacement, omega, warn, steps):
    """qs (MPa) một lớp cọc đóng theo phương pháp của lớp."""
    m, t, i = L["method"], L["type"], L["_i"]
    tag = f"Lớp {i} ({_f(L['z_top'], 6)}–{_f(L['z_bot'], 6)} mm, {m})"
    if m in ("alpha", "beta", "lambda") and t != "dinh":
        warn.append(f"{tag}: phương pháp {m} thuộc nhóm đất sét/hỗn hợp của Bảng 9, lớp khai báo '{t}'.")
    if m in ("nordlund", "spt", "cpt") and t != "roi":
        warn.append(f"{tag}: phương pháp {m} chỉ cho đất rời (7.3.8.6.6–7.3.8.6.7), lớp khai báo '{t}'.")
    if m == "alpha":
        qs = L["alpha"] * L["su"]
        _step(steps, "pt 62, tr.77", f"{tag}: qs = α·Su = {_f(L['alpha'])}×{_f(L['su'])} = {_f(qs)} MPa "
              "(α đọc Hình 18, nhập tay)")
    elif m == "beta":
        qs = L["beta"] * L["sv_mid"]
        _step(steps, "pt 63, tr.79", f"{tag}: qs = β·σ'v = {_f(L['beta'])}×{_f(L['sv_mid'])} = {_f(qs)} MPa "
              "(β đọc Hình 19 theo OCR, nhập tay; cọc lăng trụ)")
    elif m == "lambda":
        qs = L["lam"] * (L["sv_mid"] + 2 * L["su"])
        _step(steps, "pt 64, tr.79", f"{tag}: qs = λ·(σ'v + 2Su) = {_f(L['lam'])}×({_f(L['sv_mid'])} + "
              f"2×{_f(L['su'])}) = {_f(qs)} MPa (λ đọc Hình 20, nhập tay)")
    elif m == "nordlund":
        if L.get("soil") not in (None, "cat", "cat_bot", "soi"):
            warn.append(f"{tag}: Nordlund chỉ cho cát, cát bột không pha sét, sỏi cuội.")
        dl, om = math.radians(L["delta"]), math.radians(omega)
        qs = L["Kd"] * L.get("CF", 1.0) * L["sv_mid"] * math.sin(dl + om) / math.cos(om)
        _step(steps, "pt 66, tr.80", f"{tag}: qs = Kδ·CF·σ'v·sin(δ+ω)/cos ω = {_f(L['Kd'])}×{_f(L.get('CF', 1.0))}"
              f"×{_f(L['sv_mid'])}×sin({_f(L['delta'])}°+{_f(omega)}°)/cos {_f(omega)}° = {_f(qs)} MPa "
              "(Kδ, CF, δ đọc Hình 21–26, nhập tay)")
    elif m == "spt":
        if L.get("soil", "cat") not in ("cat", "cat_bot"):
            warn.append(f"{tag}: SPT (7.3.8.6.7) chỉ cho cát và cát bột không pha sét.")
        c = SPT_SIDE_DISPL if displacement else SPT_SIDE_NONDISPL
        qs = c * L["N160"]
        _step(steps, f"pt {69 if displacement else 70}, tr.87",
              f"{tag}: qs = {c}·N1,60 = {c}×{_f(L['N160'])} = {_f(qs)} MPa "
              f"({'cọc chiếm chỗ' if displacement else 'cọc không chiếm chỗ'})")
    elif m == "cpt":
        z8 = 8 * D
        k = min(1.0, L["z_mid"] / z8) if L["z_mid"] < z8 else 1.0
        qs = L["fs"] * k
        txt = f"{tag}: fs = {_f(L['fs'])} MPa"
        if L["z_mid"] < z8:
            txt += f", trong 8D = {_f(z8, 6)} mm: × Li/(8D) = {_f(L['z_mid'], 6)}/{_f(z8, 6)} -> {_f(qs)} MPa"
        _step(steps, "pt 72, tr.88", txt + " (Ks,c nhân ở tổng)")
    else:
        raise ValueError(f"phương pháp ma sát thành không hỗ trợ: {m}")
    return qs


def _split_at(layers, z):
    """Tách lớp cắt qua độ sâu z (cho CPT 8D)."""
    out = []
    for L in layers:
        if L["z_top"] < z < L["z_top"] + L["h"]:
            a = dict(L, h=z - L["z_top"])
            b = dict(L, h=L["z_top"] + L["h"] - z)
            out += [a, b]
        else:
            out.append(L)
    return out


def driven_pile(layers, D, shape="tron", perimeter=None, area=None, displacement=True,
                omega_deg=0.0, tip=None, sigma0=0.0, K_sc=None):
    """Sức kháng nén dọc trục cọc đóng đơn theo phân tích tĩnh (Điều 7.3.8.6).

    layers: danh sách dict từ mặt đất xuống mũi cọc (mũi = đáy lớp cuối), khóa:
      h (mm), type 'dinh'|'roi', g (γ' kN/m³), method 'alpha'|'beta'|'lambda'|'nordlund'|'spt'|'cpt',
      su (MPa), alpha, beta, lam, N160, soil ('cat'|'cat_bot'|'soi'), Kd, CF, delta (độ),
      fs (MPa, CPT), skip=True để bỏ ma sát lớp (xói, kéo xuống).
    tip: dict ghi đè dữ liệu mũi: method ('set'|'spt'|'nordlund'|'cpt'), su, N160, Db, soil,
      alpha_t, Nq, qL, qc1, qc2, phi. Mặc định lấy từ lớp cuối.
    K_sc: hệ số Ks,c Hình 31 (bắt buộc nếu có lớp CPT).
    """
    steps, warn = [], []
    perim, Ap = section_props(D, shape, perimeter, area)
    prof = _profile(layers, sigma0)
    if any(L.get("method") == "cpt" for L in prof):
        if K_sc is None:
            raise ValueError("có lớp CPT: cần K_sc (Hình 31)")
        prof = _split_at(prof, 8 * D)
        prof = _profile(prof, sigma0)
    _step(steps, "pt 58–61, tr.76", f"RR = φqp·Rp + φqs·Rs; Rp = qp·Ap, Rs = Σqs·As; chu vi = {_f(perim, 6)} mm, "
          f"Ap = {_f(Ap, 6)} mm²")
    rows, Rs, RRs, Rs_up_f = [], 0.0, 0.0, 0.0
    cpt_rs = 0.0
    for i, L in enumerate(prof, 1):
        L["_i"] = i
        if L.get("skip"):
            rows.append(dict(i=i, z_top=L["z_top"], z_bot=L["z_bot"], method=L.get("method"), qs=0.0, Rs=0.0,
                             phi=None, RR=0.0, note="bỏ qua ma sát"))
            _step(steps, "7.3.6/7.3.7, tr.73", f"Lớp {i}: không tính ma sát thành (skip)")
            continue
        m = L["method"]
        qs = _driven_side(L, D, perim, displacement, omega_deg, warn, steps)
        As = perim * L["h"]
        R = qs * As
        if m == "cpt":
            R *= K_sc
            cpt_rs += R
        phi = PHI_DRIVEN[m]
        Rs += R
        RRs += phi * R
        Rs_up_f += PHI_DRIVEN_UPLIFT[m] * R
        rows.append(dict(i=i, z_top=L["z_top"], z_bot=L["z_bot"], method=m, sv_mid=L["sv_mid"], qs=qs,
                         As=As, Rs=R, phi=phi, RR=phi * R))
        _step(steps, "pt 61, tr.76; Bảng 9, tr.33–34",
              f"Lớp {i}: Rs = qs·As{'·Ks,c' if m == 'cpt' else ''} = {_f(qs)}×{_f(As, 6)}"
              f"{'×' + _f(K_sc) if m == 'cpt' else ''} = {_f(R / 1e3, 5)} kN; φ = {phi}")
    if cpt_rs:
        _step(steps, "pt 72, tr.88", f"Ks,c = {_f(K_sc)} (Hình 31, nhập tay); Rs(CPT) = {_f(cpt_rs / 1e3, 5)} kN")

    # --- mũi cọc
    last = prof[-1]
    t = dict(tip or {})
    tm = t.get("method") or ("set" if last["type"] == "dinh" else last["method"])
    if tm == "set":
        su = t.get("su", last.get("su"))
        qp = DRIVEN_TIP_SU_FACTOR * su
        phi_p = PHI_DRIVEN[last["method"]] if last.get("method") in ("alpha", "beta", "lambda") else None
        _step(steps, "pt 65, tr.80", f"Mũi trong sét bão hòa: qp = 9·Su = 9×{_f(su)} = {_f(qp)} MPa")
    elif tm == "spt":
        N = t.get("N160", last.get("N160"))
        Db = t.get("Db", last["h"])
        soil = t.get("soil", last.get("soil", "cat"))
        if soil not in SPT_QL:
            raise ValueError("SPT mũi: soil phải 'cat' hoặc 'cat_bot'")
        k1, k2 = SPT_QL[soil]
        qL = k2 * N
        q0 = SPT_TIP_COEF * N * Db / D
        qp = min(q0, qL)
        phi_p = PHI_DRIVEN["spt"]
        _step(steps, "pt 68, tr.86", f"qp = 0,038·N1,60·Db/D = 0,038×{_f(N)}×{_f(Db, 6)}/{_f(D, 6)} = {_f(q0)} MPa; "
              f"qL = {_f(k2)}·N1,60 = {_f(qL)} MPa -> qp = {_f(qp)} MPa")
        warn.append(f"⚠ pt 68: bản in ghi qL \"gấp {_f(k1)} lần giá trị {_f(k2)}N160\"; hệ số {_f(k1)} là của dạng "
                    f"đơn vị Anh (ksf). Dùng qL = {_f(k2)}·N1,60 = {_f(qL)} MPa (khớp Hình 29). Đọc theo chữ in "
                    f"thì qL = {_f(k1 * k2 * N)} MPa và qp = {_f(min(q0, k1 * k2 * N))} MPa. Xem LOI-IN.md.")
    elif tm == "nordlund":
        sv_tip = min(last["sv_bot"], NORDLUND_SIGMA_TIP_MAX)
        if last["sv_bot"] > NORDLUND_SIGMA_TIP_MAX:
            _step(steps, "pt 67, tr.84", f"σ'v chân cọc = {_f(last['sv_bot'])} > 0,15 MPa -> lấy 0,15 MPa")
        q0 = t["alpha_t"] * t["Nq"] * sv_tip
        qp = min(q0, t["qL"])
        phi_p = PHI_DRIVEN["nordlund"]
        _step(steps, "pt 67, tr.83", f"qp = αt·N'q·σ'v = {_f(t['alpha_t'])}×{_f(t['Nq'])}×{_f(sv_tip)} = {_f(q0)} "
              f"≤ qL = {_f(t['qL'])} -> qp = {_f(qp)} MPa (αt, N'q, qL đọc Hình 27–29, nhập tay)")
    elif tm == "cpt":
        qp = (t["qc1"] + t["qc2"]) / 2
        phi_p = PHI_DRIVEN["cpt"]
        _step(steps, "pt 71, tr.87", f"qp = (qc1 + qc2)/2 = ({_f(t['qc1'])} + {_f(t['qc2'])})/2 = {_f(qp)} MPa "
              "(qc1, qc2 theo quy tắc đường tối thiểu Hình 30, nhập tay)")
    else:
        raise ValueError(f"phương pháp mũi không hỗ trợ: {tm}")
    if t.get("phi") is not None:
        phi_p = t["phi"]
    if phi_p is None:
        raise ValueError("không suy được φ mũi từ Bảng 9: nhập tip['phi']")
    Rp = qp * Ap
    _step(steps, "pt 60, tr.76; Bảng 9", f"Rp = qp·Ap = {_f(qp)}×{_f(Ap, 6)} = {_f(Rp / 1e3, 5)} kN; φqp = {phi_p}")

    Rn = Rs + Rp
    RR = RRs + phi_p * Rp
    _step(steps, "pt 58–59, tr.76", f"Rn = Rs + Rp = {_f(Rs / 1e3, 5)} + {_f(Rp / 1e3, 5)} = {_f(Rn / 1e3, 5)} kN; "
          f"RR = Σφqs·Rs + φqp·Rp = {_f(RRs / 1e3, 5)} + {_f(phi_p * Rp / 1e3, 5)} = {_f(RR / 1e3, 5)} kN")
    _step(steps, "pt 73, tr.90; Bảng 9", f"Nhổ cọc đơn: RR,up = Σφup·Rs = {_f(Rs_up_f / 1e3, 5)} kN")

    methods = {r["method"] for r in rows if r.get("phi") is not None} | {tm}
    if methods & {"nordlund", "spt", "cpt"}:
        warn.append(W_TABLE9)
    if methods & {"alpha", "beta", "lambda", "nordlund", "cpt"}:
        warn.append("Hệ số đọc từ biểu đồ (Hình 18–31) do người dùng nhập; reference không số hóa các hình này.")
    if "lambda" in methods:
        warn.append("Hình 20 (λ) lập cho cọc ống đóng (Vijayvergiya & Focht).")
    return dict(kind="driven", perimeter=perim, Ap=Ap, layers=rows, qp=qp, Rp=Rp, Rs=Rs, Rn=Rn,
                phi_tip=phi_p, RR=RR, RR_uplift=Rs_up_f, tip_method=tm, steps=steps, warnings=warn)


# ---------------------------------------------------------------------------
# Cọc khoan nhồi — Điều 8.3.5
# ---------------------------------------------------------------------------
def drilled_alpha(su):
    """α theo pt 86–87 (Su MPa). Su/Pa > 2,5 ngoài phạm vi -> ValueError."""
    r = su / PA
    if r <= 1.5:
        return 0.55
    if r <= 2.5:
        return 0.55 - 0.1 * (r - 1.5)
    raise ValueError(f"Su/Pa = {r:.2f} > 2,5: ngoài phạm vi pt 87 (xem IGM, 8.3.5.5 / Phụ lục B)")


def phi_f_from_N160(N160):
    """pt 92: φ'f = 27,5 + 9,2·log10[(N1)60] (độ)."""
    return 27.5 + 9.2 * math.log10(N160)


def sigma_p_from_N60(N60, soil):
    """σ'p (MPa): pt 93 (cát, m 0,6/0,8) hoặc pt 94 (sỏi, ⚠ in σ'v/pa, hiểu σ'p/pa)."""
    if soil == "soi":
        return 0.15 * N60 * PA
    return 0.47 * N60 ** OCR_M[soil] * PA


def alpha_E(rqd, joints="kin"):
    """Bảng 22: αE theo RQD; RQD giữa hai hàng nội suy tuyến tính (bản in không nói rõ)."""
    col = 0 if joints == "kin" else 1
    keys = sorted(ALPHA_E)
    if rqd < keys[0] or rqd > keys[-1]:
        raise ValueError("RQD ngoài 20–100% của Bảng 22")
    for a, b in zip(keys, keys[1:]):
        if a <= rqd <= b:
            va, vb = ALPHA_E[a][col], ALPHA_E[b][col]
            return va + (vb - va) * (rqd - a) / (b - a)
    return ALPHA_E[keys[-1]][col]


def drilled_shaft(layers, D, sigma0=0.0, fc=None, tip=None, single_shaft=False,
                  rock_side_method="kulhawy"):
    """Sức kháng nén dọc trục cọc khoan nhồi đơn (Điều 8.3.5), cọc tròn đường kính D (mm), thân thẳng.

    layers (mặt đất -> mũi; mũi = đáy lớp cuối), khóa:
      h (mm), type 'dinh'|'roi'|'da', g (γ' kN/m³), skip=True bỏ ma sát lớp;
      dinh: su (MPa);
      roi: N60, N160 (cho pt 92) hoặc phi (độ), soil 'cat'|'cat_bot'|'soi', sigma_p (MPa, tùy chọn);
      da: qu (MPa), side 'thuong'|'nut_vo'|'bo_qua', RQD, joints 'kin'|'ho', alpha_E (tùy chọn).
    tip: ghi đè: su, Z (mm), N60, method 'lien_khoi'|'nut' (đá), mb, s, a.
    fc: f'c bê tông cọc (MPa), thay qu khi qu > f'c (pt 96).
    single_shaft: móng chỉ một cọc đỡ trụ -> φ × 0,8 (tr.35).
    """
    steps, warn = [], [W_TABLE12]
    perim, Ap = section_props(D, "tron")
    prof = _profile(layers, sigma0)
    red = SINGLE_SHAFT_FACTOR if single_shaft else 1.0
    phi_side_rock = PHI_DRILLED["side_rock" if rock_side_method == "kulhawy" else "side_rock_ck"]
    _step(steps, "pt 82–84, tr.106", f"RR = φqp·Rp + φqs·Rs; chu vi = {_f(perim, 6)} mm, Ap = {_f(Ap, 6)} mm²")
    if single_shaft:
        _step(steps, "Điều 5.5.2, tr.35", "Móng một cọc đỡ trụ: hệ số Bảng 10 × 0,8")
    rows, Rs, RRs, RR_up = [], 0.0, 0.0, 0.0
    for i, L in enumerate(prof, 1):
        t = L["type"]
        tag = f"Lớp {i} ({_f(L['z_top'], 6)}–{_f(L['z_bot'], 6)} mm, {t})"
        h_eff = L["h"]
        if t == "dinh" and L["z_top"] < DRILLED_TOP_EXCLUDE:
            cut = min(L["z_bot"], DRILLED_TOP_EXCLUDE) - L["z_top"]
            h_eff -= cut
            _step(steps, "8.3.5.1.2, tr.107", f"{tag}: bỏ {_f(cut, 6)} mm trong 1500 mm đầu cọc -> dài tính = "
                  f"{_f(h_eff, 6)} mm")
        if L.get("skip") or (t == "da" and L.get("side") == "bo_qua") or h_eff <= 0:
            rows.append(dict(i=i, z_top=L["z_top"], z_bot=L["z_bot"], type=t, qs=0.0, Rs=0.0, phi=None, RR=0.0,
                             note="bỏ qua ma sát"))
            _step(steps, "8.3.5, 8.3.5.4.4, tr.111", f"{tag}: không tính ma sát thành")
            continue
        if t == "dinh":
            su = L["su"]
            a = drilled_alpha(su)
            qs = a * su
            ref = "pt 85–86, tr.106" if su / PA <= 1.5 else "pt 85, 87, tr.106–107"
            _step(steps, ref, f"{tag}: Su/Pa = {_f(su / PA)}; α = {_f(a)}; qs = α·Su = {_f(qs)} MPa")
            phi, phi_up = PHI_DRILLED["side_clay"], PHI_DRILLED["up_clay"]
        elif t == "roi":
            soil = L.get("soil", "cat")
            if "phi" in L:
                pf = L["phi"]
                _step(steps, "pt 91, tr.108", f"{tag}: φ'f = {_f(pf)}° (nhập)")
            else:
                pf = phi_f_from_N160(L["N160"])
                _step(steps, "pt 92, tr.108", f"{tag}: φ'f = 27,5 + 9,2·log({_f(L['N160'])}) = {_f(pf)}°")
            if "sigma_p" in L:
                sp = L["sigma_p"]
            else:
                sp = sigma_p_from_N60(L["N60"], soil)
                if soil == "soi":
                    _step(steps, "pt 94, tr.109", f"{tag}: σ'p = 0,15·N60·pa = 0,15×{_f(L['N60'])}×0,101 = {_f(sp)} MPa "
                          "(⚠ bản in vế trái σ'v/pa, hiểu σ'p/pa)")
                    warn.append("⚠ pt 94: bản in vế trái σ'v/pa; skill hiểu là σ'p/pa (LOI-IN phan-10-coc mục 4).")
                else:
                    m = OCR_M[soil]
                    _step(steps, "pt 93, tr.109", f"{tag}: σ'p = 0,47·N60^{m}·pa = 0,47×{_f(L['N60'])}^{m}×0,101 = "
                          f"{_f(sp)} MPa")
            sv = L["sv_mid"]
            if sv <= 0:
                raise ValueError(f"{tag}: σ'v giữa lớp = 0 — cần g (γ' kN/m³) hoặc sigma0")
            s = math.sin(math.radians(pf))
            beta = (1 - s) * (sp / sv) ** s * math.tan(math.radians(pf))
            qs = beta * sv
            _step(steps, "pt 90–91, tr.108", f"{tag}: σ'v = {_f(sv)} MPa; β = (1 − sin φ'f)(σ'p/σ'v)^sin φ'f·tan φ'f = "
                  f"{_f(beta)}; qs = β·σ'v = {_f(qs)} MPa")
            phi, phi_up = PHI_DRILLED["side_sand"], PHI_DRILLED["up_sand"]
        elif t == "da":
            qu = L["qu"]
            if fc is not None and qu > fc:
                _step(steps, "8.3.5.4.2, tr.110", f"{tag}: qu = {_f(qu)} > f'c = {_f(fc)} -> lấy f'c")
                qu_s = fc
            else:
                qu_s = qu
            if L.get("side", "thuong") == "nut_vo":
                aE = L.get("alpha_E")
                if aE is None:
                    aE = alpha_E(L["RQD"], L.get("joints", "kin"))
                    _step(steps, "Bảng 22, tr.111", f"{tag}: RQD = {_f(L['RQD'])}%, khe "
                          f"{'khép kín' if L.get('joints', 'kin') == 'kin' else 'hở/trét mùn'} -> αE = {_f(aE)}")
                qs = PA * 0.65 * aE * math.sqrt(qu_s / PA)
                _step(steps, "pt 97, tr.111", f"{tag}: qs = pa·0,65·αE·√(qu/pa) = 0,101×0,65×{_f(aE)}×√({_f(qu_s)}/0,101)"
                      f" = {_f(qs)} MPa")
            else:
                qs = PA * 1.0 * math.sqrt(qu_s / PA)
                _step(steps, "pt 96, tr.110", f"{tag}: qs = pa·C·√(qu/pa), C = 1,0: 0,101×√({_f(qu_s)}/0,101) = "
                      f"{_f(qs)} MPa")
            phi, phi_up = phi_side_rock, PHI_DRILLED["up_rock"]
        else:
            raise ValueError(f"loại lớp không hỗ trợ: {t}")
        As = perim * h_eff
        R = qs * As
        phi *= red
        phi_up *= red
        Rs += R
        RRs += phi * R
        RR_up += phi_up * R
        rows.append(dict(i=i, z_top=L["z_top"], z_bot=L["z_bot"], type=t, sv_mid=L["sv_mid"], qs=qs, As=As, Rs=R,
                         phi=phi, RR=phi * R))
        _step(steps, "pt 84, tr.106; Bảng 10, tr.36", f"Lớp {i}: Rs = qs·As = {_f(qs)}×{_f(As, 6)} = "
              f"{_f(R / 1e3, 5)} kN; φqs = {_f(phi, 3)}")

    # --- chân cọc
    last = prof[-1]
    t = dict(tip or {})
    tt = last["type"]
    if tt == "dinh":
        su = t.get("su", last["su"])
        Z = t.get("Z", last["z_bot"])
        Nc0 = 6 * (1 + 0.2 * Z / D)
        Nc = min(Nc0, DRILLED_NC_MAX)
        _step(steps, "pt 89, tr.108", f"Nc = 6·[1 + 0,2·Z/D] = 6×[1 + 0,2×{_f(Z, 6)}/{_f(D, 6)}] = {_f(Nc0)} ≤ 9 -> "
              f"{_f(Nc)}")
        if su < DRILLED_SU_SOFT:
            Nc *= DRILLED_NC_SOFT_FACTOR
            _step(steps, "8.3.5.1.3, tr.108", f"Su = {_f(su)} < 0,024 MPa trong 2D dưới đáy -> Nc × 0,67 = {_f(Nc)}")
        q0 = Nc * su
        qp = min(q0, DRILLED_CLAY_QP_MAX)
        _step(steps, "pt 88, tr.107", f"qp = Nc·Su = {_f(Nc)}×{_f(su)} = {_f(q0)} ≤ 4,0 MPa -> {_f(qp)} MPa")
        phi_p = PHI_DRILLED["tip_clay"]
    elif tt == "roi":
        N60 = t.get("N60", last["N60"])
        if N60 >= DRILLED_SAND_N60_MAX:
            warn.append(f"⚠ pt 95 chỉ cho N60 < 50 (đang N60 = {_f(N60)}): ngoài phạm vi, kết quả cắt ở 3,0 MPa — "
                        "cần kỹ sư quyết.")
        q0 = DRILLED_SAND_QP_COEF * N60
        qp = min(q0, DRILLED_SAND_QP_MAX)
        _step(steps, "pt 95, tr.109", f"qp = 0,057·N60 = 0,057×{_f(N60)} = {_f(q0)} ≤ 3,0 MPa -> {_f(qp)} MPa")
        phi_p = PHI_DRILLED["tip_sand"]
    elif tt == "da":
        qu = last["qu"]
        meth = t.get("method", "lien_khoi")
        socket = last["h"]
        q98 = ROCK_TIP_INTACT * qu
        if meth == "lien_khoi":
            qp = q98
            if socket <= 1.5 * D:
                warn.append(f"pt 98 yêu cầu ngàm trong đá > 1,5B = {_f(1.5 * D, 6)} mm (đang {_f(socket, 6)} mm).")
            _step(steps, "pt 98, tr.111", f"Đá liền khối trong 2,0B: qp = 2,5·qu = 2,5×{_f(qu)} = {_f(qp)} MPa")
        else:
            mb, s, a = t["mb"], t["s"], t["a"]
            svb = last["sv_bot"]
            A = svb + qu * (mb * svb / qu) ** a
            q99 = A + qu * (mb * A / qu + s) ** a
            qp = min(q99, q98)
            _step(steps, "pt 100, tr.111", f"A = σ'vb + qu·[mb·σ'vb/qu]^a = {_f(svb)} + {_f(qu)}×[{_f(mb)}×{_f(svb)}/"
                  f"{_f(qu)}]^{_f(a)} = {_f(A)} MPa (theo bản in, không có s trong ngoặc)")
            _step(steps, "pt 99, 98, tr.111", f"qp = A + qu·[mb·A/qu + s]^a = {_f(q99)} ≤ 2,5·qu = {_f(q98)} -> "
                  f"{_f(qp)} MPa (mb, s, a theo GSI, Điều 4.6.4)")
        phi_p = PHI_DRILLED["tip_rock"]
    else:
        raise ValueError(f"loại lớp không hỗ trợ: {tt}")
    phi_p *= red
    Rp = qp * Ap
    _step(steps, "pt 83, tr.106; Bảng 10, tr.36", f"Rp = qp·Ap = {_f(qp)}×{_f(Ap, 6)} = {_f(Rp / 1e3, 5)} kN; "
          f"φqp = {_f(phi_p, 3)}")
    Rn = Rs + Rp
    RR = RRs + phi_p * Rp
    _step(steps, "pt 82, tr.106", f"Rn = {_f(Rs / 1e3, 5)} + {_f(Rp / 1e3, 5)} = {_f(Rn / 1e3, 5)} kN; RR = "
          f"{_f(RRs / 1e3, 5)} + {_f(phi_p * Rp / 1e3, 5)} = {_f(RR / 1e3, 5)} kN")
    _step(steps, "8.3.7.2, tr.114; Bảng 10", f"Nhổ cọc thân thẳng: RR,up = Σφup·Rs = {_f(RR_up / 1e3, 5)} kN")
    return dict(kind="drilled", perimeter=perim, Ap=Ap, layers=rows, qp=qp, Rp=Rp, Rs=Rs, Rn=Rn, phi_tip=phi_p,
                RR=RR, RR_uplift=RR_up, steps=steps, warnings=warn)


# ---------------------------------------------------------------------------
# Nhóm cọc — 7.3.9–7.3.11, 8.3.6
# ---------------------------------------------------------------------------
def _interp(pts, x):
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def eta_clay(s_over_D, cap_firm=False, surface_soft=True):
    """η nhóm cọc trong sét (7.3.9, tr.89–90)."""
    if cap_firm or not surface_soft:
        return 1.0
    if s_over_D < ETA_CLAY[0][0]:
        raise ValueError("tim–tim < 2,5D: ngoài phạm vi 7.3.9 (và dưới tối thiểu 7.1.2)")
    return _interp(ETA_CLAY, s_over_D)


def eta_drilled_sand(s_over_D, rows="nhieu_hang", special=False):
    """Bảng 23 (tr.113), nội suy tuyến tính (8.3.6.3)."""
    pts = ETA_DRILLED_SAND[rows]
    if special:
        if s_over_D < 2.0:
            raise ValueError("Bảng 23: điều kiện đặc biệt cần tim–tim ≥ 2D")
        return 1.0
    if s_over_D < pts[0][0]:
        raise ValueError(f"Bảng 23: tim–tim < {pts[0][0]}D ngoài bảng")
    return _interp(pts, s_over_D)


def group_compression(n, Rn_single, RR_single, soil, s_over_D, kind="driven", cap_firm=False,
                      surface_soft=True, R_block=None, rows="nhieu_hang", special=False):
    """Sức kháng nén nhóm (7.3.9; 8.3.6). Rn nhóm = min(Σ η·Rn cọc đơn, Rn khối quy ước) — khối do người
    dùng tính (móng nông, Điều 6) và nhập R_block (N, chỉ cho sét). φ nhánh cọc đơn = φ cọc đơn
    (RR_single/Rn_single), nhánh khối = φb1 (0,60 cọc đóng / 0,55 cọc khoan)."""
    steps, warn = [], []
    if soil == "dinh":
        eta = eta_clay(s_over_D, cap_firm, surface_soft)
        ref = "7.3.9, tr.89–90" + ("; 8.3.6.2, tr.113" if kind == "drilled" else "")
        _step(steps, ref, f"Sét: s/D = {_f(s_over_D)}, bệ {'tiếp đất chắc' if cap_firm else 'không tiếp đất chắc'}, "
              f"đất mặt {'yếu' if surface_soft else 'cứng'} -> η = {_f(eta)}")
    elif kind == "driven":
        if s_over_D < 2.5:
            raise ValueError("đất rời: η = 1,0 chỉ khi tim–tim ≥ 2,5D (7.3.9)")
        eta = 1.0
        _step(steps, "7.3.9, tr.90", "Đất rời, tim–tim ≥ 2,5D: η = 1,0")
    else:
        eta = eta_drilled_sand(s_over_D, rows, special)
        _step(steps, "8.3.6.3, Bảng 23, tr.113", f"Cọc khoan trong cát, {rows}, s/D = {_f(s_over_D)} -> η = {_f(eta)}")
    Rsum = n * eta * Rn_single
    RRsum = n * eta * RR_single
    _step(steps, "7.3.9", f"Σ cọc đơn: Rn = n·η·Rn1 = {n}×{_f(eta)}×{_f(Rn_single / 1e3, 5)} = {_f(Rsum / 1e3, 5)} kN; "
          f"RR = {_f(RRsum / 1e3, 5)} kN")
    res = dict(eta=eta, Rn_sum=Rsum, RR_sum=RRsum, Rn=Rsum, RR=RRsum, governs="coc_don", steps=steps, warnings=warn)
    if soil == "dinh":
        if R_block is None:
            warn.append("Sét: chưa kiểm móng khối quy ước (7.3.9) — nhập R_block.")
        else:
            phi_b = PHI_DRIVEN_BLOCK if kind == "driven" else PHI_DRILLED["block_clay"]
            RRb = phi_b * R_block
            _step(steps, f"7.3.9; {'Bảng 9' if kind == 'driven' else 'Bảng 10'}",
                  f"Móng khối: Rn = {_f(R_block / 1e3, 5)} kN, φb1 = {phi_b} -> RR = {_f(RRb / 1e3, 5)} kN")
            res.update(Rn_block=R_block, RR_block=RRb)
            if R_block < Rsum:
                res.update(Rn=R_block, RR=RRb, governs="khoi")
            _step(steps, "7.3.9", f"Rn nhóm = min(Σ, khối) -> {res['governs']}: RR = {_f(res['RR'] / 1e3, 5)} kN")
    warn.append("Nhóm tựa lớp cứng trên lớp yếu: tự kiểm chọc thủng theo 6.3.1.2.1 (không tính ở đây).")
    return res


def group_uplift(n, Rs_single, phi_up_single, kind="driven", soil="dinh", X=None, Y=None, Z=None, su=None,
                 Wg=None, W_block=None):
    """Sức kháng nhổ nhóm (7.3.11, pt 74–75; 8.3.7.3). Rug = min(Σ nhổ cọc đơn, khối quy ước).
    Đất dính: khối = (2XZ + 2YZ)·Su + Wg (pt 75). Đất rời: khối = W_block (trọng lượng nêm 4:1, đã trừ
    đẩy nổi — người dùng tính theo Hình 32)."""
    steps, warn = [], []
    Rsum = n * Rs_single
    _step(steps, "7.3.11, tr.91", f"Σ nhổ cọc đơn = {n}×{_f(Rs_single / 1e3, 5)} = {_f(Rsum / 1e3, 5)} kN "
          f"(φ = φup cọc đơn = {phi_up_single})")
    if soil == "dinh":
        Rb = (2 * X * Z + 2 * Y * Z) * su + Wg
        _step(steps, "pt 75, tr.91", f"Rug khối = (2XZ + 2YZ)·Su + Wg = (2×{_f(X, 6)}×{_f(Z, 6)} + 2×{_f(Y, 6)}×"
              f"{_f(Z, 6)})×{_f(su)} + {_f(Wg, 6)} = {_f(Rb / 1e3, 5)} kN")
    else:
        Rb = W_block
        _step(steps, "7.3.11, Hình 32, tr.91", f"Đất rời: khối nêm 4:1, W = {_f(Rb / 1e3, 5)} kN (nhập)")
    phi_ug = PHI_DRIVEN_UPLIFT_GROUP if kind == "driven" else PHI_DRILLED["up_group"]
    if Rb < Rsum:
        Rn, RR, gov = Rb, phi_ug * Rb, "khoi"
    else:
        Rn, RR, gov = Rsum, phi_up_single * Rsum, "coc_don"
    _step(steps, "pt 74, tr.91", f"Rug = min -> {gov}: Rn = {_f(Rn / 1e3, 5)} kN, RR = {_f(RR / 1e3, 5)} kN "
          f"(φug khối = {phi_ug})")
    if kind == "drilled":
        warn.append(W_TABLE12)
    return dict(Rn_sum=Rsum, Rn_block=Rb, Rn=Rn, RR=RR, governs=gov, phi_ug=phi_ug, steps=steps, warnings=warn)


# ---------------------------------------------------------------------------
# Lún nhóm cọc — Điều 7.2.3 (tr.66–69), móng tương đương Hình 15–16 (đã soi ảnh)
# ---------------------------------------------------------------------------
EQ_CASES = {
    "a": "Hình 15a — cọc chống trong sét cứng/cát trên sét mềm: móng tương đương tại mũi cọc (độ sâu D)",
    "b": "Hình 15b — cọc ma sát trong sét: móng tương đương tại 2/3·Db",
    "c": "Hình 15c — cọc ma sát trong cát chặt trên các lớp sét: tại 2/3·Db trong lớp cát (hình ghi 8/9D)",
    "d": "Hình 15d — cọc ma sát + chống mũi trong đất nhiều lớp: tại 2/3·Db",
    "16": "Hình 16 (Duncan & Buchignani) — lớp yếu trên, lớp tốt dưới: tại 2Db/3 trong lớp tốt",
}
EQ_DEPTH_RATIO = 2.0 / 3.0       # Hình 15b–d, Hình 16; D' = 2Db/3 (pt 54)
SPREAD_ABOVE = 4.0               # 1H:4V từ đỉnh lớp chịu lực tới móng tương đương (Hình 15b–d)
SPREAD_BELOW = 2.0               # 1H:2V dưới móng tương đương (Hình 15; Hình 16 "1:2")
GROUP_SPT_COEF = 30.0            # pt 52
GROUP_CPT_COEF = 24.0            # pt 53
GROUP_I_COEF, GROUP_I_MIN = 0.125, 0.5    # pt 54
W_GROUP_FIG = ("Vị trí móng tương đương và độ dốc lan ứng suất (1H:4V trên, 1H:2V dưới) đọc từ Hình 15–16 "
               "tr.67–68 (đã soi ảnh) — hình không ghi công thức; kỹ sư kiểm tra lại sơ đồ.")


def group_plan(rows, cols, D, s, s_y=None):
    """Kích thước hình bao nhóm cọc (B)(Y) theo chú dẫn Hình 15 (tr.68): mép ngoài cọc biên.
    cols cọc theo phương B cách s, rows hàng theo phương Y cách s_y (mặc định s). Trả (B, Y) mm, B ≤ Y."""
    s_y = s if s_y is None else s_y
    Bx = (cols - 1) * s + D
    Yy = (rows - 1) * s_y + D
    return min(Bx, Yy), max(Bx, Yy)


def equivalent_footing(Bg, Yg, Db, case="d", z_bear=0.0, Q=None, spread_above=None):
    """Móng tương đương (7.2.3.1, Hình 15–16). Bg, Yg: hình bao nhóm (mm); Db: chiều sâu cọc ngập trong
    lớp chịu lực (mm); z_bear: độ sâu đỉnh lớp chịu lực tính từ đáy bệ (mm). Q: tĩnh tải thường xuyên
    tại đỉnh nhóm (N), không gồm trọng lượng cọc và đất giữa cọc -> q = Q/(B1·Y1) (MPa).
    spread_above: None -> theo hình (4 cho b, c, d; không lan cho a, 16); 0 -> không lan."""
    if case not in EQ_CASES:
        raise ValueError(f"case phải thuộc {list(EQ_CASES)}")
    from footing import _step as _fstep
    steps, warn = [], [W_GROUP_FIG]
    _fstep(steps, "7.2.3.1, Hình 15–16, tr.67–68", EQ_CASES[case])
    if case == "a":
        z_eq = _fstep(steps, "Hình 15a, tr.67", f"z = z_đỉnh lớp + Db = {z_bear:g} + {Db:g} (mm, tại mũi cọc)",
                      z_bear + Db)
        n_up = 0.0
    else:
        z_eq = _fstep(steps, "Hình 15b–d / 16, tr.67–68",
                      f"z = z_đỉnh lớp + 2Db/3 = {z_bear:g} + 2×{Db:g}/3 (mm)", z_bear + EQ_DEPTH_RATIO * Db)
        if case == "c":
            warn.append("Hình 15c ghi \"móng tương đương tại độ sâu 8/9D\" — đúng khi Db = D/3 (2D/3 + 2/9D); "
                        "script đặt tại 2/3·Db dưới đỉnh lớp cát chặt.")
        n_up = (SPREAD_ABOVE if case in ("b", "c", "d") else 0.0) if spread_above is None else spread_above
    if n_up:
        dz = EQ_DEPTH_RATIO * Db
        B1 = _fstep(steps, "Hình 15b–d, tr.67", f"lan 1H:{n_up:g}V qua 2Db/3: B1 = B + 2·(2Db/3)/{n_up:g} = "
                    f"{Bg:g} + 2×{dz:.0f}/{n_up:g} (mm)", Bg + 2 * dz / n_up)
        Y1 = _fstep(steps, "Hình 15b–d, tr.67", f"Y1 = Y + 2·(2Db/3)/{n_up:g} = {Yg:g} + 2×{dz:.0f}/{n_up:g} (mm)",
                    Yg + 2 * dz / n_up)
    else:
        B1, Y1 = Bg, Yg
        _fstep(steps, "Hình 15a / 16, tr.67–68", f"không lan phía trên: B1 = B = {Bg:g}, Y1 = Y = {Yg:g} (mm)")
    _fstep(steps, "7.2.3.1, tr.67", "Không chiết giảm B', L' như móng nông (không xét lệch tâm)")
    res = {"case": case, "z_eq": z_eq, "B": Bg, "Y": Yg, "B1": B1, "Y1": Y1, "A1": B1 * Y1,
           "D_eff": EQ_DEPTH_RATIO * Db, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    if Q is not None:
        res["q"] = _fstep(steps, "7.2.3.2, tr.68", f"q = Q/(B1·Y1) = {Q / 1e3:g} kN ×1e3/({B1:.0f}×{Y1:.0f}) (MPa)",
                          Q / (B1 * Y1))
    return res


def stress_below(Q, B1, Y1, z, slope=SPREAD_BELOW):
    """Δσ (MPa) ở độ sâu z (mm) dưới móng tương đương, lan 1H:2V (Hình 15–16): Q/((B1 + 2z/2)(Y1 + 2z/2))."""
    w = 2 * z / slope
    return Q / ((B1 + w) * (Y1 + w))


def group_settlement_sand(Q, Bg, Yg, Db, case="b", z_bear=0.0, N160=None, qc=None, S_allow=None,
                          spread_above=None):
    """Lún nhóm cọc trong đất rời, pt 52 (SPT) / pt 53 (CPT), I theo pt 54 (7.2.3.2, tr.68–69, đã soi ảnh).
    ρ = 30·q·I·√B/N160 ; ρ = q·B·I/(24·qc) ; I = 1 − 0,125·D'/B ≥ 0,5, D' = 2Db/3.
    B = kích thước nhỏ nhất của nhóm cọc (mm); q = Q/diện tích móng tương đương (MPa)."""
    import footing as fd
    if (N160 is None) == (qc is None):
        raise ValueError("pt 52/53: nhập đúng một trong N160 hoặc qc")
    eq = equivalent_footing(Bg, Yg, Db, case, z_bear, Q, spread_above)
    steps, warn = list(eq["buoc"]), list(eq["canh_bao"]) + [fd.W_NOTE]
    if case not in ("b", "16"):
        warn.append("7.2.3.2 tr.69: pt 52/53 chỉ dùng sự phân bố áp lực như Hình 15b và Hình 16 — "
                    f"trường hợp '{case}' nằm ngoài điều kiện bản in.")
    B = min(Bg, Yg)
    Dp = eq["D_eff"]
    I_raw = 1 - GROUP_I_COEF * Dp / B
    I = fd._step(steps, "pt 54, tr.68", f"I = 1 − 0,125·D'/B = 1 − 0,125×{Dp:.0f}/{B:.0f} = {I_raw:.4f} "
                 f"(≥ 0,5)", max(I_raw, GROUP_I_MIN))
    q = eq["q"]
    if N160 is not None:
        rho = fd._step(steps, "pt 52, tr.68", f"ρ = 30·q·I·√B/N160 = 30×{q:.5f}×{I:.4f}×√{B:.0f}/{N160:g} (mm)",
                       GROUP_SPT_COEF * q * I * math.sqrt(B) / N160)
        warn.append("N160 lấy trung bình trên chiều sâu B dưới móng tương đương (7.2.3.2, tr.69).")
    else:
        rho = fd._step(steps, "pt 53, tr.68", f"ρ = q·B·I/(24·qc) = {q:.5f}×{B:.0f}×{I:.4f}/(24×{qc:g}) (mm)",
                       q * B * I / (GROUP_CPT_COEF * qc))
        warn.append("qc lấy trung bình trên chiều sâu B dưới móng tương đương (7.2.3.2, tr.69).")
    res = dict(eq, I=I, rho=rho, buoc=steps, canh_bao=warn, ket_luan=None)
    fd._settle_check(res, rho, S_allow)
    return res


def group_settlement_footing(Q, Bg, Yg, Db, case="d", z_bear=0.0, Es=None, nu=0.3, rigid=True,
                             layers=None, S_allow=None, spread_above=None):
    """Lún nhóm cọc theo phương pháp móng nông trên móng tương đương (7.2.3.2, tr.68): tái dùng footing.py.
    - Es: lún đàn hồi pt 10 (footing.elastic_settlement) với q, B1, Y1, không lệch tâm.
    - layers: lớp dưới móng tương đương, từ trên xuống, mỗi lớp dict h (mm), type "set" | "hough",
      s0 = σ'0 giữa lớp (MPa), z = độ sâu đỉnh lớp dưới móng tương đương (mm, mặc định nối tiếp);
      "set": e0, Cc, Cr, sp (σ'p) [, spc, mu_c] hoặc Cce, Cre -> footing.consolidation_settlement;
      "hough": Cp (C', Hình 5) -> footing.hough_settlement. Δσ giữa lớp theo lan 1H:2V.
    Tổng St = Se + ΣSc (pt 9, footing.total_settlement)."""
    import footing as fd
    if Es is None and not layers:
        raise ValueError("cần Es (lún đàn hồi) hoặc layers (cố kết / Hough)")
    eq = equivalent_footing(Bg, Yg, Db, case, z_bear, Q, spread_above)
    steps, warn = list(eq["buoc"]), list(eq["canh_bao"])
    q, B1, Y1 = eq["q"], eq["B1"], eq["Y1"]
    Se, Sc, parts = 0.0, 0.0, []
    if Es is not None:
        r = fd.elastic_settlement(q, B1, Y1, Es, nu, rigid=rigid)
        steps += r["buoc"]
        warn += [w for w in r["canh_bao"] if not w.startswith("Chưa so lún")]
        Se = r["Se"]
        parts.append(("elastic", r))
    z = 0.0
    for i, ly in enumerate(layers or [], 1):
        h = float(ly["h"])
        z_top = float(ly.get("z", z))
        zm = z_top + h / 2
        ds = fd._step(steps, "Hình 15–16, lan 1H:2V", f"lớp {i} ({ly['type']}): giữa lớp z = {zm:.0f} mm dưới móng "
                      f"tương đương, Δσ = Q/((B1 + z)(Y1 + z)) (MPa)", stress_below(Q, B1, Y1, zm))
        s0 = float(ly["s0"])
        if ly["type"] == "set":
            kw = dict(e0=ly.get("e0"), Cc=ly.get("Cc"), Cr=ly.get("Cr"), Cc_eps=ly.get("Cce"),
                      Cr_eps=ly.get("Cre"), sigma_pc=ly.get("spc"), mu_c=float(ly.get("mu_c", 1.0)))
            r = fd.consolidation_settlement(h, s0, s0 + ds, float(ly.get("sp", s0)), **kw)
            Sc += r["Sc"]
        elif ly["type"] == "hough":
            r = fd.hough_settlement([dict(Hc=h, C_prime=float(ly["Cp"]), sigma0=s0, dsigma=ds)])
            Se += r["Se"]           # lún tức thời đất rời -> cộng vào Se (pt 9)
        else:
            raise ValueError("lớp lún: type phải là 'set' hoặc 'hough'")
        steps += r["buoc"]
        warn += [w for w in r["canh_bao"] if not w.startswith("Chưa so lún")]
        parts.append((ly["type"], r))
        z = z_top + h
    tot = fd.total_settlement(Se, Sc, 0.0, S_allow)
    steps += tot["buoc"]
    warn += tot["canh_bao"]
    if Es is not None and layers:
        warn.append("Cộng lún đàn hồi (Es) với lún các lớp: tránh tính trùng cùng một lớp đất.")
    return dict(eq, Se=Se, Sc=Sc, St=tot["St"], parts=parts, buoc=steps, canh_bao=list(dict.fromkeys(warn)),
                ket_luan=tot["ket_luan"])


def group_check(Pu, RR, label="nén"):
    """Kiểm Pu ≤ RR nhóm (N). Trả dict kiểu footing.py."""
    ok = Pu <= RR + 1e-9
    steps = [{"nhan": "Phần 10, 7.3.9 / 7.3.11", "noi_dung": f"{label}: Pu = {Pu / 1e3:.1f} kN ≤ RR nhóm = "
              f"{RR / 1e3:.1f} kN", "gia_tri": Pu / RR if RR else float("inf")}]
    return {"buoc": steps, "canh_bao": [], "ket_luan": "Đạt" if ok else "Không đạt"}


def format_report(r):
    """Chuỗi thuyết minh từ dict kết quả."""
    lines = [f"- {s['text']}  [{s['ref']}]" for s in r["steps"]]
    if r.get("warnings"):
        lines.append("Cảnh báo:")
        lines += [f"  ! {w}" for w in dict.fromkeys(r["warnings"])]
    return "\n".join(lines)
