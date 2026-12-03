"""Ổn định mố / tường chắn trọng lực, bán trọng lực và tường hẫng (công xon) trên móng nông.

Nguồn (chỉ dùng file tham chiếu, đã soi ảnh trang in):
  - references/phan-11-mo-tru.md — TCVN 11823-11:2017: Bảng 1 (tr.14–15) φ tường chắn vĩnh cửu;
    5.8 (tr.16) φ TTGH đặc biệt; 6.1.2 (tr.16–17) hệ số tải trọng đất max/min; 6.3.2 pt (1)–(5)
    (tr.19–21); 6.3.3 lệch tâm (tr.21); 6.3.5–6.3.6 bị động, trượt (tr.22); 6.5 lệch tâm
    động đất theo γEQ (tr.23).
  - references/phan-2-3-tai-trong.md — TCVN 11823-3:2017 Bảng 3 (tr.16) γLL; Bảng 4 (tr.17) γp.
  - references/phan-3-ap-luc-dat-va-khac.md — pt (22) áp lực ngang, hợp lực tại H/3 (tr.49);
    pt (38) ES Δp = ks·qs (tr.69); pt (45) LS Δp = k·γs·g·heq·10⁻⁹ (tr.76).
  - references/phan-3-tinh-tai-nuoc-va-va.md — Bảng 6 khối lượng riêng mặc định.
  - Tái dùng footing.py (Phần 10): eccentricity_check, bearing_resistance, sliding_resistance.

Đơn vị nội bộ: mm, N, MPa; ρ kg/m³; g m/s². Lực tính trên 1 mm dài tường (N/mm = kN/m),
mô men N·mm/mm (= 10⁻³ kN·m/m). Hệ số áp lực ka (và kae động đất) là ĐẦU VÀO — module này
không tính ka (xem lệnh áp lực đất riêng).

Hình học (mặt cắt ngang, gốc x tại mép trước mũi, y tại đáy móng):
  bản đáy B × tbase, B = toe + stem + heel; thân tường cao H − tbase, lưng thẳng đứng tại
  x = toe + stem, mặt trước có thể vát (bề dày đỉnh stem_top); đất lấp trên gót cao hs,
  mặt đất sau tường nằm ngang. Tường trọng lực: toe = heel = 0, tbase có thể = 0.

Tổ hợp (đặt tên theo thông lệ, bản in không đặt tên Ia/Ib):
  Cường độ Ia — γ min cho DC, DW, EV, ES đứng; γ max cho EH, ES ngang; LS ngang 1,75; LS đứng
                và LL kết cấu trên = 0 → kiểm TRƯỢT và LỆCH TÂM (lật) điển hình.
  Cường độ Ib — γ max cho mọi tải → kiểm ÉP NỀN điển hình.
  Cả hai tổ hợp đều kiểm đủ lệch tâm, ép nền, trượt; kết luận chung lấy bất lợi nhất.
  Sử dụng I   — γ = 1,0: chỉ báo e, σ để tính lún (dùng lệnh footing), không kết luận.
  Đặc biệt I  — tùy chọn khi có kae, kh (xem wall_stability).

KHÔNG có: tính ka/kp/kae; mặt đất sau tường dốc (β) và áp lực nghiêng δ (Hình 2 tr.21);
áp lực nước, đẩy nổi, xói ngầm (6.3.4); ổn định tổng thể (6.2.3); lún (dùng footing);
thiết kế kết cấu thân/bản đáy (6.4); móng cọc; đất phía trước mũi (bỏ qua, thiên an toàn);
lực ngang kết cấu trên (BR, TU, FR...) — có thể cộng qua extra_H.
"""
import math

import footing as ft

G = 9.81

# ---------------------------------------------------------------------------
# Phần 11 Bảng 1 (tr.15) — nhóm "tường đất có cốt, tường trọng lực, tường bán trọng lực"
# ---------------------------------------------------------------------------
PHI_B_GRAVITY = 0.55   # Sức kháng tựa — tường trọng lực và bán trọng lực
PHI_B_MSE = 0.65       # — tường đất có cốt (không dùng ở đây, giữ để đối chiếu)
PHI_TAU_GRAVITY = 1.0  # Trượt
# 5.8 (tr.16) — TTGH đặc biệt
PHI_B_EXTREME = 0.8    # sức kháng đỡ tường trọng lực/bán trọng lực
PHI_EXTREME = 1.0      # mặc định (trượt, bị động)
PHI_EP = ft.PHI_EP     # 0,50 — Phần 10 Bảng 8 (tr.32), Bảng 1 nhóm 2 không có hàng bị động

# ---------------------------------------------------------------------------
# Phần 3 Bảng 4 (tr.17) γp và Bảng 3 (tr.16) γLL
# ---------------------------------------------------------------------------
GP_MAX = {"DC": 1.25, "DW": 1.50, "EH": 1.50, "EV": 1.35, "ES": 1.50}
GP_MIN = {"DC": 0.90, "DW": 0.65, "EH": 0.90, "EV": 1.00, "ES": 0.75}
# EH chủ động; EV "tường chắn và mố"
G_LL = {"Cường độ I": 1.75, "Sử dụng I": 1.00}

# Phần 3 Bảng 6 (tr.19) khối lượng riêng mặc định (kg/m³)
RHO_CONCRETE = 2320.0   # bê tông thường f'c ≤ 35 MPa
RHO_SOIL = 1925.0       # đất đầm chặt loại cát, bụi, sét

# Thành phần tải: kind -> mục tra hệ số
COMBOS = {
    "Cường độ Ia": {"DC": GP_MIN["DC"], "DW": GP_MIN["DW"], "EV": GP_MIN["EV"],
                    "EH": GP_MAX["EH"], "ES_h": GP_MAX["ES"], "ES_v": GP_MIN["ES"],
                    "LS_h": G_LL["Cường độ I"], "LS_v": 0.0, "LL": 0.0, "XH": 1.0},
    "Cường độ Ib": {"DC": GP_MAX["DC"], "DW": GP_MAX["DW"], "EV": GP_MAX["EV"],
                    "EH": GP_MAX["EH"], "ES_h": GP_MAX["ES"], "ES_v": GP_MAX["ES"],
                    "LS_h": G_LL["Cường độ I"], "LS_v": G_LL["Cường độ I"], "LL": G_LL["Cường độ I"],
                    "XH": 1.0},
    "Sử dụng I": {"DC": 1.0, "DW": 1.0, "EV": 1.0, "EH": 1.0, "ES_h": 1.0, "ES_v": 1.0,
                  "LS_h": G_LL["Sử dụng I"], "LS_v": G_LL["Sử dụng I"], "LL": G_LL["Sử dụng I"], "XH": 1.0},
}
COMBO_PURPOSE = {
    "Cường độ Ia": "γ min DC/DW/EV/ES đứng, γ max EH/ES ngang — kiểm trượt, lệch tâm (lật)",
    "Cường độ Ib": "γ max mọi tải — kiểm ép nền",
    "Sử dụng I": "γ = 1,0 — chỉ báo e, σ cho lún (không kết luận)",
    "Đặc biệt I": "động đất: γ = 1,0 (bản in), γEQ cho LL/LS — kiểm lệch tâm 6.5, ép nền, trượt",
}

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
W_IAIB = ("Tên Ia/Ib là thông lệ, bản in không đặt tên; 6.1.2 (tr.16–17) chỉ nói lấy γ đất lớn nhất "
          "và/hoặc nhỏ nhất \"theo Bảng 3 Phần 3\" — trị γp thực ở Bảng 4 Phần 3 (tr.17), đã soi ảnh.")
W_LSV = ("Cường độ Ia: bỏ LS đứng trên gót và LL kết cấu trên (hoạt tải có lợi cho ổn định) — cách hiểu; "
         "Bảng 3 Phần 3 không có γ min cho LL/LS.")
W_TOE = "Bỏ qua đất đắp trên mũi và áp lực bị động phía trước (6.3.5, tr.22) trừ khi nhập kp — thiên an toàn."
W_EH = ("EH lấy nằm ngang trên mặt phẳng đứng qua mép gót, H = hs + tbase (pt 22, tr.49; Hình 2 tr.21 với β = 0); "
        "không xét góc ma sát tường δ và mặt đất dốc.")
W_PHI = ("φb = 0,55, φτ = 1,0 theo Bảng 1 Phần 11 (tr.15) nhóm tường trọng lực/bán trọng lực, đã soi ảnh; "
         "5.7 (tr.14) nói φ đất nền còn theo Bảng 8–10 Phần 10 — dùng phi_tau_case/phi_b_method để chọn Bảng 8.")
W_GROUP1 = ("Tường hẫng bê tông trên móng nông xếp vào tường bán trọng lực (Điều 1, 6); nhóm \"tường hẫng không "
            "trọng lực\" của Bảng 1 là tường cọc/cừ Điều 8, không áp dụng ở đây.")
W_ETA = "η = 1,0 (pt 1 Phần 1) — nhân thêm nếu dự án quy định ηD, ηR, ηI khác 1."


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


# ---------------------------------------------------------------------------
# Lực trên 1 mm dài tường
# ---------------------------------------------------------------------------
def wall_forces(H, toe, stem, heel, tbase, ka, rho_c=RHO_CONCRETE, rho_s=RHO_SOIL, stem_top=None,
                hs=None, qs=0.0, heq=0.0, P_dc=0.0, P_dw=0.0, P_ll=0.0, xP=None, extra_H=0.0,
                y_extra=None, g=G):
    """Lực danh định (chưa hệ số) trên 1 mm dài tường và cánh tay đòn quanh mép mũi.

    H: chiều cao tường từ đỉnh thân tới đáy móng (mm); toe, stem, heel, tbase (mm);
    stem_top: bề dày đỉnh thân (mm), mặc định = stem (thân chữ nhật); hs: chiều cao đất lấp trên
    gót (mm), mặc định H − tbase. ka: hệ số áp lực chủ động (nhập). qs: tải chất thêm ES (MPa);
    heq: chiều cao đất tương đương LS (mm, Bảng 22–23 Phần 3, nhập tay).
    P_dc, P_dw, P_ll: phản lực kết cấu trên (N/mm) đặt tại xP (mm từ mép mũi), cho mố.
    extra_H: lực ngang danh định thêm (N/mm, hệ số 1,0 — tự nhân trước) tại y_extra (mm từ đáy).
    Trả về dict loads: list {ten, kind, V, Hz, x, y} (V đứng xuống, Hz ngang hướng ra trước).
    """
    if min(H, stem) <= 0 or min(toe, heel, tbase) < 0:
        raise ValueError("H, stem phải > 0; toe, heel, tbase ≥ 0")
    if tbase >= H:
        raise ValueError("tbase phải < H")
    if ka <= 0 or ka >= 1:
        raise ValueError("ka phải trong (0; 1)")
    stem_top = stem if stem_top is None else stem_top
    if not 0 < stem_top <= stem:
        raise ValueError("0 < stem_top ≤ stem")
    hst = H - tbase
    hs = hst if hs is None else hs
    if hs < 0 or hs > hst + 1e-9:
        raise ValueError("0 ≤ hs ≤ H − tbase")
    steps, warn = [], [W_NOTE, W_EH, W_TOE]
    B = toe + stem + heel
    gc = rho_c * g * 1e-9   # N/mm³
    gs = rho_s * g * 1e-9
    _step(steps, "hình học", f"B = toe + stem + heel = {toe:g} + {stem:g} + {heel:g} (mm)", B)
    _step(steps, "Bảng 6 Phần 3, tr.19", f"ρc = {rho_c:g}, ρs = {rho_s:g} kg/m³ → γ = ρ·g·10⁻⁹ = "
          f"{gc:.4e}, {gs:.4e} N/mm³", (gc, gs))
    loads = []

    def add(ten, kind, V=0.0, Hz=0.0, x=0.0, y=0.0, nhan="", expr=""):
        loads.append({"ten": ten, "kind": kind, "V": V, "Hz": Hz, "x": x, "y": y})
        val = V if V else Hz
        arm = f"x = {x:.0f}" if V else f"y = {y:.0f}"
        _step(steps, nhan, f"{ten} [{kind}]: {expr} (N/mm), {arm} mm", val)

    xb = toe + stem  # lưng thân
    if tbase > 0:
        add("bản đáy", "DC", V=gc * B * tbase, x=B / 2, y=tbase / 2, nhan="DC, 5.1 Phần 3 tr.19",
            expr=f"γc·B·tbase = {gc:.4e}×{B:g}×{tbase:g}")
    add("thân (phần chữ nhật)", "DC", V=gc * stem_top * hst, x=xb - stem_top / 2, y=tbase + hst / 2,
        nhan="DC, 5.1 Phần 3 tr.19", expr=f"γc·stem_top·(H − tbase) = {gc:.4e}×{stem_top:g}×{hst:g}")
    d = stem - stem_top
    if d > 0:
        add("thân (phần vát)", "DC", V=gc * d * hst / 2, x=toe + 2 * d / 3, y=tbase + hst / 3,
            nhan="DC, 5.1 Phần 3 tr.19", expr=f"γc·(stem − stem_top)·(H − tbase)/2 = {gc:.4e}×{d:g}×{hst:g}/2")
    if heel > 0 and hs > 0:
        add("đất trên gót", "EV", V=gs * heel * hs, x=xb + heel / 2, y=tbase + hs / 2,
            nhan="EV, 5.1 Phần 3 tr.19", expr=f"γs·heel·hs = {gs:.4e}×{heel:g}×{hs:g}")
    Hh = _step(steps, "pt 22, tr.49", f"chiều cao áp lực H' = hs + tbase = {hs:g} + {tbase:g} (mm)", hs + tbase)
    add("áp lực đất chủ động", "EH", Hz=0.5 * ka * gs * Hh * Hh, y=Hh / 3, nhan="pt 22, tr.49",
        expr=f"0,5·ka·γs·H'² = 0,5×{ka:g}×{gs:.4e}×{Hh:g}², hợp lực tại H'/3")
    if qs:
        add("ES ngang", "ES_h", Hz=ka * qs * Hh, y=Hh / 2, nhan="pt 38, tr.69",
            expr=f"Δp·H' = ks·qs·H' = {ka:g}×{qs:g}×{Hh:g} (ks = ka)")
        if heel > 0:
            add("ES đứng trên gót", "ES_v", V=qs * heel, x=xb + heel / 2, nhan="10.6.1, tr.69",
                expr=f"qs·heel = {qs:g}×{heel:g}")
    if heq:
        dp = ka * gs * heq
        add("LS ngang", "LS_h", Hz=dp * Hh, y=Hh / 2, nhan="pt 45, tr.76",
            expr=f"k·γs·heq·H' = {ka:g}×{gs:.4e}×{heq:g}×{Hh:g} (k = ka)")
        if heel > 0:
            add("LS đứng trên gót", "LS_v", V=gs * heq * heel, x=xb + heel / 2, nhan="10.6.4, tr.76",
                expr=f"γs·heq·heel = {gs:.4e}×{heq:g}×{heel:g}")
        warn.append("heq nhập tay theo Bảng 22 (mố) / Bảng 23 (tường song song làn xe), tr.76; LS chỉ áp dụng khi "
                    "xe chạy trong phạm vi H/2 sau lưng tường (10.6.4).")
    if P_dc or P_dw or P_ll:
        if xP is None:
            raise ValueError("có phản lực kết cấu trên thì phải nhập xP")
        for ten, kind, P in (("phản lực KCT tĩnh tải", "DC", P_dc), ("phản lực KCT lớp phủ", "DW", P_dw),
                             ("phản lực KCT hoạt tải", "LL", P_ll)):
            if P:
                add(ten, kind, V=P, x=xP, nhan="nhập", expr=f"{P:g}")
    if extra_H:
        if y_extra is None:
            raise ValueError("có extra_H thì phải nhập y_extra")
        add("lực ngang thêm (đã hệ số)", "XH", Hz=extra_H, y=y_extra, nhan="nhập", expr=f"{extra_H:g}")
        warn.append("extra_H dùng hệ số 1,0 ở mọi tổ hợp — người dùng tự nhân hệ số trước.")
    return {"B": B, "H_eq": Hh, "hs": hs, "gamma_c": gc, "gamma_s": gs, "loads": loads,
            "buoc": steps, "canh_bao": warn, "ket_luan": None}


def combine_loads(loads, factors, label):
    """ΣV, ΣH, mô men quanh mép mũi. factors: kind -> γ. Trả V, H, M_R, M_O, x̄."""
    steps = []
    V = Hs = MR = MO = 0.0
    parts = []
    for ld in loads:
        gm = factors[ld["kind"]]
        if gm == 0:
            continue
        V += gm * ld["V"]
        Hs += gm * ld["Hz"]
        MR += gm * ld["V"] * ld["x"]
        MO += gm * ld["Hz"] * ld["y"]
        parts.append(f"{ld['kind']}×{gm:.2f}")
    _step(steps, label, "hệ số: " + ", ".join(dict.fromkeys(parts)))
    _step(steps, label, "ΣV = Σγ·V (N/mm)", V)
    _step(steps, label, "ΣH = Σγ·H (N/mm)", Hs)
    _step(steps, label, "M_giữ = Σγ·V·x quanh mép mũi (N·mm/mm)", MR)
    _step(steps, label, "M_lật = Σγ·H·y quanh mép mũi (N·mm/mm)", MO)
    if V <= 0:
        raise ValueError("ΣV ≤ 0")
    xbar = _step(steps, "Hình 2, tr.21", f"x̄ = (M_giữ − M_lật)/ΣV = ({MR:.0f} − {MO:.0f})/{V:.2f} (mm từ mép mũi)",
                 (MR - MO) / V)
    return {"V": V, "H": Hs, "M_R": MR, "M_O": MO, "xbar": xbar, "buoc": steps}


# ---------------------------------------------------------------------------
# Kiểm từng hạng mục
# ---------------------------------------------------------------------------
def eccentricity(B, xbar, ground="soil", gamma_eq=None):
    """e = B/2 − x̄; giới hạn 6.3.3 (tr.21) qua footing.eccentricity_check, hoặc 6.5 (tr.23) khi gamma_eq."""
    steps, warn = [], []
    e = _step(steps, "Hình 2, tr.21", f"e = B/2 − x̄ = {B / 2:g} − {xbar:.1f} (mm, + về phía mũi)", B / 2 - xbar)
    if gamma_eq is None:
        r = ft.eccentricity_check(B, 1000.0, eB=e, eL=0.0, ground=ground)
        steps += [s for s in r["buoc"] if "eL" not in s["noi_dung"]]
        steps[-2]["nhan"] = steps[-1]["nhan"] = "6.3.3, tr.21"
        lim, ok = r["limit_B"], r["ok_B"]
    else:
        if not 0 <= gamma_eq <= 1:
            raise ValueError("γEQ trong [0; 1]")
        frac = 2 / 3 + (0.8 - 2 / 3) * gamma_eq
        lim = _step(steps, "6.5, tr.23", f"γEQ = {gamma_eq:g}: hợp lực trong {frac:.4f}·B ở giữa (2/3 khi γEQ = 0, "
                    f"8/10 khi γEQ = 1, nội suy) → e ≤ {frac / 2:.4f}·B", frac / 2 * B)
        ok = abs(e) <= lim + 1e-9
        _step(steps, "6.5, tr.23", f"|e| = {abs(e):.1f} ≤ {lim:.1f}: {_ok(ok)}", abs(e))
    if xbar <= 0 or xbar >= B:
        warn.append("Hợp lực nằm ngoài đáy móng — tường lật.")
        ok = False
    return {"e": e, "limit": lim, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(ok)}


def bearing(V, e, B, ground="soil", qR=None, qn=None, phi_b=PHI_B_GRAVITY, soil=None, label="Bảng 1, tr.15"):
    """Ép nền 6.3.2. Đất: σv = ΣV/(B − 2e) pt (1); đá: pt (2)–(5), so σvmax.

    qR (MPa, đã hệ số) dùng thẳng; hoặc qn (MPa danh định) × phi_b; hoặc soil = dict tham số
    footing.bearing_resistance (c, phi, rho, Df, Dw, H, V, method...) → qn × phi_b
    (nếu soil có 'method' thì giữ φb Bảng 8 Phần 10 của footing).
    """
    steps, warn = [], []
    ae = abs(e)
    if ground == "soil":
        Bp = B - 2 * ae
        if Bp <= 0:
            _step(steps, "pt 1, tr.19", f"B − 2e = {Bp:.1f} ≤ 0", Bp)
            return {"sigma": math.inf, "qR": None, "buoc": steps, "canh_bao": ["B − 2e ≤ 0: lật."],
                    "ket_luan": "Không đạt"}
        sig = _step(steps, "pt 1, tr.19", f"σv = ΣV/(B − 2e) = {V:.2f}/({B:g} − 2×{ae:.1f}) (MPa)", V / Bp)
    elif ground == "rock":
        if ae <= B / 6 + 1e-9:
            sig = _step(steps, "pt 2, tr.19", f"|e| ≤ B/6: σvmax = (ΣV/B)(1 + 6e/B) = ({V:.2f}/{B:g})(1 + 6×{ae:.1f}/{B:g}) (MPa)",
                        V / B * (1 + 6 * ae / B))
            _step(steps, "pt 3, tr.19", "σvmin = (ΣV/B)(1 − 6e/B) (MPa)", V / B * (1 - 6 * ae / B))
        else:
            if ae >= B / 2:
                return {"sigma": math.inf, "qR": None, "buoc": steps, "canh_bao": ["e ≥ B/2: lật."],
                        "ket_luan": "Không đạt"}
            sig = _step(steps, "pt 4, tr.19", f"|e| > B/6: σvmax = 2ΣV/[3(B/2 − e)] = 2×{V:.2f}/[3({B / 2:g} − {ae:.1f})] (MPa)",
                        2 * V / (3 * (B / 2 - ae)))
            _step(steps, "pt 5, tr.19", "σvmin = 0", 0.0)
    else:
        raise ValueError("ground phải là 'soil' hoặc 'rock'")

    res = {"sigma": sig, "qR": None, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    if qR is not None:
        q = _step(steps, "nhập", f"qR = {qR:g} MPa (người dùng nhập, đã nhân φ)", qR)
    elif qn is not None:
        q = _step(steps, label, f"qR = φb·qn = {phi_b:.2f}×{qn:g} (MPa)", phi_b * qn)
    elif soil is not None:
        if ground == "rock":
            raise ValueError("nền đá: nhập qR/qn (6.3.2 Phần 10), footing không tính c/φ cho đá")
        kw = dict(soil)
        keep_b8 = kw.get("method") is not None
        Lbig = 1e6 * B  # móng băng: L ≫ B
        kw.setdefault("theta_deg", 90.0)
        if kw.get("H"):
            kw["H"] = kw["H"] * Lbig
            kw["V"] = kw["V"] * Lbig
        rb = ft.bearing_resistance(B, Lbig, eB=ae, **kw)
        steps += rb["buoc"] if keep_b8 else \
            [s for s in rb["buoc"] if not s["nhan"].startswith(("Bảng 8", "pt 27"))]
        warn +=[w for w in rb["canh_bao"] if w != ft.W_NOTE and "φb lấy mặc định" not in w]
        warn.append("Sức kháng nền tính với móng băng (L = 10⁶·B) và θ = 90° (tải ngang theo phương B → "
                    "n = (2 + B/L)/(1 + B/L) ≈ 2) — cách hiểu mốc θ pt (36).")
        if keep_b8:
            q = rb["qR"]
        else:
            q = _step(steps, label, f"qR = φb·qn = {phi_b:.2f}×{rb['qn']:.4f} (φb tường, thay φb Bảng 8 Phần 10)",
                      phi_b * rb["qn"])
        res["qn"] = rb["qn"]
    else:
        warn.append("Chưa có qR/qn/c-φ: chưa kiểm ép nền.")
        return res
    ok = sig <= q + 1e-12
    _step(steps, "6.3.2, tr.19", f"σ = {sig:.4f} ≤ qR = {q:.4f} MPa: {_ok(ok)}", ok)
    res["qR"] = q
    res["ket_luan"] = _ok(ok)
    return res


def sliding(V, Hu, B_eff, soil="sand", phi_f=None, Su=None, precast=False, Rep=0.0,
            phi_tau=PHI_TAU_GRAVITY, phi_tau_case=None, phi_ep=PHI_EP, pad=False):
    """Trượt 6.3.6 → Phần 10 pt (50)–(51) qua footing.sliding_resistance (lấy Rτ).

    Mặc định φτ = 1,0 (Bảng 1 Phần 11); phi_tau_case = khóa Bảng 8 Phần 10 để dùng φτ của footing.
    B_eff (mm): diện tích hữu hiệu trên 1 mm dài cho đất sét (Rτ = Su·A').
    """
    r = ft.sliding_resistance(V, Hu, soil=soil, phi_f=phi_f, precast=precast, Su=Su, A_eff=B_eff,
                              pad=pad, Rep=Rep, case=phi_tau_case)
    warn = [w for w in r["canh_bao"] if w != ft.W_NOTE]
    if phi_tau_case is not None and phi_ep == ft.PHI_EP:
        r["canh_bao"] = warn
        return r
    steps = [s for s in r["buoc"] if not s["nhan"].startswith(("Bảng 8", "pt 50"))]
    src = "Bảng 8 Phần 10" if phi_tau_case else "Bảng 1 Phần 11, tr.15"
    pt = r["phi_tau"] if phi_tau_case else phi_tau
    _step(steps, src, f"φτ = {pt:.2f}; φep = {phi_ep:.2f}", (pt, phi_ep))
    RR = _step(steps, "pt 50, tr.61 Phần 10", f"RR = φτ·Rτ + φep·Rep = {pt:.2f}×{r['R_tau']:.2f} + {phi_ep:.2f}×{Rep:.2f} (N/mm)",
               pt * r["R_tau"] + phi_ep * Rep)
    ok = Hu <= RR + 1e-9
    _step(steps, "pt 50, tr.61 Phần 10", f"Hu = {Hu:.2f} ≤ RR = {RR:.2f} N/mm: {_ok(ok)}", ok)
    return {"R_tau": r["R_tau"], "phi_tau": pt, "RR": RR, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(ok)}


# ---------------------------------------------------------------------------
# Hàm tổng
# ---------------------------------------------------------------------------
def wall_stability(H, toe, stem, heel, tbase, ka, rho_c=RHO_CONCRETE, rho_s=RHO_SOIL, stem_top=None,
                   hs=None, qs=0.0, heq=0.0, P_dc=0.0, P_dw=0.0, P_ll=0.0, xP=None, extra_H=0.0, y_extra=None,
                   ground="soil", qR=None, qn=None, c=None, phi=None, rho_f=None, Df=None, Dw=None,
                   phi_b_method=None, slide_soil="sand", phi_f=None, Su=None, precast=False, pad=False,
                   phi_tau_case=None, kp=None, D_front=None,
                   kae=None, kh=0.0, gamma_eq=0.0, y_ae_ratio=1 / 3, g=G):
    """Kiểm ổn định tường chắn/mố trên móng nông, 1 mm dài. Đơn vị mm, N, MPa, kg/m³.

    Nền: ground soil|rock; ép nền dùng qR (MPa, đã hệ số, mọi TTGH), hoặc qn (danh định) × φb,
    hoặc c (MPa) + phi (độ) [+ rho_f, Df, Dw] → footing.bearing_resistance. phi_b_method: khóa
    Bảng 8 Phần 10 thay φb = 0,55 Bảng 1. Df mặc định = tbase.
    Trượt: slide_soil sand (phi_f, độ; precast) hoặc clay (Su MPa; pad). phi_tau_case: khóa Bảng 8.
    Bị động: kp và D_front (mm, chiều sâu đất trước mũi tới đáy móng) → Rep = 0,5·kp·γs·D²
    (pt 22 với kp), φep = 0,50.
    Đặc biệt I (tùy chọn): kae > 0 → PAE = 0,5·kae·γs·H'² tại y_ae_ratio·H' thay EH, ES ngang dùng kae,
    lực quán tính kh·(DC + EV); γ = 1,0 cho DC/DW/EV/ES (bản in), γEQ cho LL/LS; φb = 0,8, φτ = φep = 1,0.
    """
    wf = wall_forces(H, toe, stem, heel, tbase, ka, rho_c, rho_s, stem_top, hs, qs, heq, P_dc, P_dw, P_ll,
                     xP, extra_H, y_extra, g)
    B = wf["B"]
    warn = list(wf["canh_bao"]) + [W_IAIB, W_LSV, W_PHI, W_GROUP1, W_ETA]
    out = {"B": B, "luc": wf, "to_hop": {}}
    Df = tbase if Df is None else Df

    soil_kw = None
    if qR is None and qn is None and c is not None and phi is not None:
        soil_kw = {"Df": Df, "c": c, "phi": phi, "rho": rho_f if rho_f is not None else rho_s, "Dw": Dw,
                   "method": phi_b_method}
        sv = combine_loads(wf["loads"], COMBOS["Sử dụng I"], "Sử dụng I")
        if sv["H"] > 0:
            soil_kw.update(H=sv["H"], V=sv["V"])  # tải KHÔNG hệ số cho ic, iq, iγ (pt 32–36)
    elif qR is not None:
        warn.append("qR nhập đã nhân φ: dùng nguyên cho mọi TTGH (kể cả Đặc biệt I).")

    Rep_n = 0.0
    if kp is not None:
        Dfr = Df if D_front is None else D_front
        Rep_n = 0.5 * kp * wf["gamma_s"] * Dfr * Dfr
        warn.append(f"Có bị động Rep = 0,5·kp·γs·D² = {Rep_n:.2f} N/mm (D = {Dfr:g} mm): chỉ dùng khi đáy tường sâu "
                    "dưới chiều sâu xói lớn nhất, đất trước mũi không mềm/rời/xáo trộn (6.3.5, tr.22).")

    def run(name, factors, extreme=False, loads=None, check=True):
        phib, phit, phiep = (PHI_B_EXTREME, PHI_EXTREME, PHI_EXTREME) if extreme else \
            (PHI_B_GRAVITY, PHI_TAU_GRAVITY, PHI_EP)
        cb = combine_loads(loads or wf["loads"], factors, name)
        r = {"V": cb["V"], "H": cb["H"], "M_R": cb["M_R"], "M_O": cb["M_O"], "xbar": cb["xbar"],
             "buoc": cb["buoc"], "muc_dich": COMBO_PURPOSE.get(name, "")}
        ec = eccentricity(B, cb["xbar"], ground, gamma_eq if extreme else None)
        r["e"] = ec["e"]
        if not check:
            bp = bearing(cb["V"], ec["e"], B, ground)
            r["sigma"] = bp["sigma"]
            r["buoc"] += ec["buoc"][:1] + bp["buoc"]
            r["ket_luan"] = None
            return r
        r["lech_tam"] = ec
        r["ep_nen"] = bearing(cb["V"], ec["e"], B, ground, qR=qR, qn=qn, phi_b=phib,
                              label="5.8, tr.16" if extreme else "Bảng 1, tr.15",
                              soil=None if soil_kw is None else
                              ({**soil_kw, "method": None} if extreme else soil_kw))
        if (slide_soil == "sand" and phi_f is None) or (slide_soil == "clay" and Su is None):
            r["truot"] = {"buoc": [], "canh_bao": ["Chưa có phi_f/Su: chưa kiểm trượt."], "ket_luan": None}
        else:
            r["truot"] = sliding(cb["V"], cb["H"], max(B - 2 * abs(ec["e"]), 0.0), slide_soil, phi_f, Su, precast,
                                 Rep_n, phit, None if extreme else phi_tau_case, phiep, pad)
        kl = [r[k]["ket_luan"] for k in ("lech_tam", "ep_nen", "truot") if r[k]["ket_luan"]]
        r["ket_luan"] = None if not kl else ("Không đạt" if "Không đạt" in kl else "Đạt")
        return r

    for name in ("Cường độ Ia", "Cường độ Ib"):
        out["to_hop"][name] = run(name, COMBOS[name])
    out["to_hop"]["Sử dụng I"] = run("Sử dụng I", COMBOS["Sử dụng I"], check=False)

    if kae is not None:
        gs = wf["gamma_s"]
        Hh = wf["H_eq"]
        loads = []
        for ld in wf["loads"]:
            if ld["kind"] in ("EH", "ES_h"):
                continue
            loads.append(ld)
            if kh and ld["kind"] in ("DC", "EV") and not ld["ten"].startswith("phản lực"):
                loads.append({"ten": "quán tính " + ld["ten"], "kind": "EQ", "V": 0.0, "Hz": kh * ld["V"],
                              "x": 0.0, "y": ld["y"]})
        loads.append({"ten": "PAE", "kind": "EQ", "V": 0.0, "Hz": 0.5 * kae * gs * Hh * Hh, "x": 0.0,
                      "y": y_ae_ratio * Hh})
        if qs:
            loads.append({"ten": "ES ngang (kae)", "kind": "EQ", "V": 0.0, "Hz": kae * qs * Hh, "x": 0.0, "y": Hh / 2})
        fac = {"DC": 1.0, "DW": 1.0, "EV": 1.0, "ES_v": 1.0, "EH": 1.0, "ES_h": 1.0, "EQ": 1.0, "XH": 1.0,
               "LS_h": gamma_eq, "LS_v": gamma_eq, "LL": gamma_eq}
        r = run("Đặc biệt I", fac, extreme=True, loads=loads)
        _step(r["buoc"], "6.5, tr.22–23", f"PAE = 0,5·kae·γs·H'² = 0,5×{kae:g}×{gs:.4e}×{Hh:g}² tại {y_ae_ratio:.3f}·H'; "
              f"quán tính kh·W, kh = {kh:g}", 0.5 * kae * gs * Hh * Hh)
        out["to_hop"]["Đặc biệt I"] = r
        warn += ["Đặc biệt I: PAE (Mononobe–Okabe) thay EH, đặt tại y_ae_ratio·H' (mặc định H'/3) và cộng đủ "
                 "quán tính kh·(DC + EV) — cách hiểu, bản in Phần 11 Điều 6 không cho vị trí/tổ hợp PAE–PIR.",
                 "Bảng 3 Phần 3 dòng Đặc biệt I in 1,0 cho DC…ES (không phải γp) — theo bản in (phan-2-3 mục A).",
                 "φ Đặc biệt I theo 5.8 (tr.16): sức kháng đỡ tường trọng lực/bán trọng lực 0,8; trượt, bị động 1,0."]

    steps = list(wf["buoc"])
    for name, r in out["to_hop"].items():
        _step(steps, name, f"--- {name}: {r['muc_dich']}")
        steps += r["buoc"]
        for k in ("lech_tam", "ep_nen", "truot"):
            if k in r:
                steps += r[k]["buoc"]
                warn += r[k]["canh_bao"]
    kl = [r["ket_luan"] for r in out["to_hop"].values() if r["ket_luan"]]
    out["buoc"] = steps
    out["canh_bao"] = list(dict.fromkeys(warn))
    out["ket_luan"] = None if not kl else ("Không đạt" if "Không đạt" in kl else "Đạt")
    return out
