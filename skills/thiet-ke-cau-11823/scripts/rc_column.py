"""Cột bê tông cốt thép chịu nén / nén lệch tâm — TCVN 11823-5:2017, Điều 7.4 (tr.49–55).

Nguồn: references/phan-5-nen-keo-cat-chung.md mục D (7.4.1–7.4.6, pt 38–49);
references/phan-5-betong.md mục A (φ, pt 13), B (εcu, εcl, εtl), C (α1, β1), I (Ec pt 8,
Es); references/phan-4-phan-tich.md mục A.2 (khuếch đại mômen, Phần 4 pt 1–6).
Đã soi lại ảnh tr.50–53 Phần 5 (pt 38–48) khi viết module.

Tái dùng: rc_flexure.alpha1/beta1/eps_cl/eps_tl/ECU, ps_loss.ec (Ec pt 8).

Đơn vị nội bộ: N, mm, MPa, N·mm.

Mỗi hàm kiểm tra trả dict có:
  "buoc":     [{"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}]
  "canh_bao": [chuỗi ⚠]
  "ket_luan": "Đạt" / "Không đạt" / None

Phạm vi:
  - Mặt cắt chữ nhật b×h với các lớp cốt thép (As_i, d_i) — d đo từ thớ nén; mặt cắt tròn
    D có n thanh phân bố đều. Chỉ cốt thép thường (không DƯL: Aps = 0 trong pt 38–47).
  - 7.4.2: giới hạn cốt thép pt 38, 40; số thanh tối thiểu, đường kính ≥ 16 mm.
  - 7.4.4: Pn, Pr pt 43–45 (đai xoắn 0,85 / đai thường 0,80), kc.
  - Biểu đồ tương tác P–M theo tương thích biến dạng: εcu = 0,003, khối ứng suất α1·f'c
    trên a = β1·c (7.2.2), thép đàn dẻo Es = 200 000 MPa; φ theo εt thớ thép kéo ngoài cùng
    (pt 13); trần φ·Pn ≤ Pr pt 43–45.
  - 7.4.3 + Phần 4 Điều 5.3.2.2.2: K·λu/r, giới hạn bỏ qua độ mảnh, EI pt 41/42, Pe pt 5,
    Cm pt 6, δb pt 3, δs pt 4, Mc pt 1.
  - 7.4.5: uốn hai chiều — pt 46–47 (Bresler nghịch đảo) và pt 48 (tuyến tính), mặt cắt
    không tròn.
  - 7.4.6: hàm lượng đai xoắn tối thiểu pt 49.
KHÔNG có: DƯL; mặt cắt rỗng 7.4.7 (λw, φw); động đất 10.11; phân tích chính xác (K·λu/r ≥ 100);
cột liên hợp; đường cong σ–ε phi tuyến (bản in không cho, xem phan-5-betong.md L.4).
"""
import math

import rc_flexure as rf
import ps_loss as psl

ECU = rf.ECU            # εcu = 0,003 (Điều 7.2.1/7.2.2, tr.38–39)
ES = 200000.0           # Es thép thường (Điều 4.3.2, tr.25)
PHI_C = 0.75            # φ mặt cắt khống chế nén có đai xoắn/đai móc (Điều 5.4.2.1, tr.30)
PHI_K = 0.75            # φk hệ số chiết giảm độ cứng, cấu kiện bê tông (Phần 4 Điều 5.3.2.2.2, tr.25)

# 7.4.2 (tr.50–51)
RHO_MAX = 0.08          # pt (38)
RHO_MIN_COEF = 0.135    # pt (40), vế phải 0,135·f'c/fy
RHO_MIN_CAP = 0.015     # "Nhưng không được lớn hơn 0,015" (tr.50)
N_BARS_MIN = {"rect": 4, "circle": 6}
DB_MIN = 16.0           # mm (tr.51)

# 7.4.4 (tr.52)
PN_FACTOR = {"spiral": 0.85, "tie": 0.80}   # pt (44) / pt (45)

# 7.4.3 (tr.51)
KLR_SWAY = 22.0         # không giằng: bỏ qua khi K·λu/r < 22
KLR_BRACED_A, KLR_BRACED_B = 34.0, 12.0     # có giằng: < 34 − 12·M1/M2
KLR_APPROX_MAX = 100.0  # 7.4.1: gần đúng khi K·λu/r < 100

# 7.4.5 (tr.52–53)
BIAX_RATIO = 0.10       # ranh giới 0,1·φ·f'c·Ag
FC_BIAX_MAX = 105.0
# 7.4.6 (tr.53–54)
SPIRAL_COEF = 0.45      # pt (49)
FYH_MAX = {"4.3.3": 690.0, "khac": 520.0}

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
W_AST = ("pt (44)–(45) tr.52, đã soi ảnh: bản in định nghĩa Ast là \"giới hạn chảy quy định của "
         "cốt thép (MPa)\" — hiểu Ast = tổng diện tích cốt thép dọc thường (mm²).")
W_PT40 = ("pt (40) tr.50, đã soi ảnh: \"Nhưng không được lớn hơn 0,015\" không rõ đại lượng; hiểu là "
          "vế phải yêu cầu = min(0,135·f'c/fy; 0,015). Vế trái là chỉ số cơ học As·fy/(Ag·f'c) còn "
          "vế phải có dạng hàm lượng — kết luận theo đúng bản in, kèm thêm so sánh ρ = As/Ag để tham khảo.")
W_PT4 = ("Phần 4 pt (4) tr.25: bản in ghi vế trái là δb; theo ngữ cảnh pt (1) đây là δs = "
         "1/(1 − ΣPu/(φk·ΣPe)).")
W_STRAIN = ("Biểu đồ tương tác: khối ứng suất chữ nhật α1·f'c trên a = β1·c (7.2.2, tr.40), εcu = 0,003, "
            "thép đàn dẻo lý tưởng Es = 200 000 MPa; trừ bê tông bị thép chiếm chỗ trong vùng nén; "
            "mômen lấy quanh trọng tâm hình học mặt cắt nguyên.")


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


# ---------------------------------------------------------------------------
# Hệ số vật liệu
# ---------------------------------------------------------------------------
def kc(fc):
    """kc pt (44)–(45), tr.52: 0,85 khi f'c ≤ 70; giảm 0,02 mỗi 7 MPa vượt 70, ≥ 0,75.
    Cùng quy tắc với α1 (7.2.2, tr.40) nên dùng lại rc_flexure.alpha1."""
    return rf.alpha1(fc)


def phi_column(eps_t, fy):
    """φ cấu kiện không DƯL theo εt — Điều 5.4.2.1, pt (13), tr.31:
    0,75 ≤ φ = 0,75 + 0,15·(εt − εcl)/(εtl − εcl) ≤ 0,90."""
    ecl, etl = rf.eps_cl(fy, False), rf.eps_tl(fy, False)
    p = 0.75 + 0.15 * (eps_t - ecl) / (etl - ecl)
    return min(max(p, 0.75), 0.90)


def concrete_Ec(fc, wc=2400.0, K1=1.0):
    """Ec pt (8) Phần 5 tr.24 — dùng ps_loss.ec."""
    return psl.ec(fc, wc, K1)


# ---------------------------------------------------------------------------
# Mặt cắt
# ---------------------------------------------------------------------------
def _layers(points, axis):
    """Gộp thanh (As, x, y) thành lớp (As, d): axis "x" → d = y (đo từ thớ trên),
    axis "y" → d = x (đo từ mép trái)."""
    acc = {}
    for As, x, y in points:
        d = round(y if axis == "x" else x, 6)
        acc[d] = acc.get(d, 0.0) + As
    return sorted(((A, d) for d, A in acc.items()), key=lambda t: t[1])


def rect_perimeter_bars(b, h, n, db, cover):
    """n thanh đường kính db rải đều theo chu vi chữ nhật b×h (4 thanh góc), cover = lớp
    bê tông bảo vệ tới mép thanh dọc (mm). Số thanh mỗi cạnh tỉ lệ chiều dài cạnh.
    Trả (layers_x, layers_y, points)."""
    if n < 4 or n % 2:
        raise ValueError("bố trí theo chu vi cần n chẵn ≥ 4")
    x0, y0 = cover + db / 2, cover + db / 2
    x1, y1 = b - x0, h - y0
    if x1 <= x0 or y1 <= y0:
        raise ValueError("lớp bảo vệ quá lớn so với b, h")
    k = n // 2 + 2                      # nb + nh = n/2 + 2 (mỗi cạnh tính cả 2 góc)
    nb = max(2, min(k - 2, round(k * (x1 - x0) / ((x1 - x0) + (y1 - y0)))))
    nh = k - nb
    Ab = math.pi * db ** 2 / 4
    pts = set()
    for i in range(nb):
        x = x0 + (x1 - x0) * i / (nb - 1)
        pts.add((round(x, 6), y0))
        pts.add((round(x, 6), y1))
    for j in range(nh):
        y = y0 + (y1 - y0) * j / (nh - 1)
        pts.add((x0, round(y, 6)))
        pts.add((x1, round(y, 6)))
    points = [(Ab, x, y) for x, y in sorted(pts)]
    return _layers(points, "x"), _layers(points, "y"), points


def rect_section(b, h, bars, bars_y=None, n_bars=None, db=None):
    """Mặt cắt chữ nhật b (theo phương x) × h (theo phương y).
    bars: [(As, d)] — d đo từ thớ trên (uốn quanh trục x, chiều cao h).
    bars_y: [(As, d)] — d đo từ mép trái (uốn quanh trục y, chiều cao b); cần cho 7.4.5."""
    if b <= 0 or h <= 0 or not bars:
        raise ValueError("cần b, h > 0 và ít nhất một lớp cốt thép")
    for As, d in bars:
        if not (0 < d < h) or As <= 0:
            raise ValueError(f"lớp (As={As}, d={d}) ngoài mặt cắt h = {h}")
    Ast = sum(A for A, _ in bars)
    if bars_y is not None:
        for As, d in bars_y:
            if not (0 < d < b) or As <= 0:
                raise ValueError(f"lớp phương y (As={As}, d={d}) ngoài mặt cắt b = {b}")
        if abs(sum(A for A, _ in bars_y) - Ast) > 1e-6 * Ast:
            raise ValueError("tổng As của bars_y phải bằng tổng As của bars")
    return {"shape": "rect", "b": b, "h": h, "Ag": b * h, "Ast": Ast, "bars": list(bars),
            "bars_y": None if bars_y is None else list(bars_y), "n_bars": n_bars, "db": db}


def circle_section(D, n, db, cover):
    """Mặt cắt tròn D, n thanh db đều trên vòng tròn bán kính R − cover − db/2
    (cover tới mép thanh dọc). Thanh đầu tiên ở đỉnh."""
    R = D / 2
    rs = R - cover - db / 2
    if rs <= 0 or n < 1:
        raise ValueError("lớp bảo vệ quá lớn hoặc n < 1")
    Ab = math.pi * db ** 2 / 4
    pts = [(Ab, R + rs * math.sin(2 * math.pi * i / n), R - rs * math.cos(2 * math.pi * i / n))
           for i in range(n)]
    return {"shape": "circle", "D": D, "Ag": math.pi * R * R, "Ast": n * Ab,
            "bars": _layers(pts, "x"), "bars_y": _layers(pts, "y"), "n_bars": n, "db": db, "rs": rs}


def _view(sec, axis="x"):
    """Chuẩn hóa: chiều cao H, hàm vùng nén conc(a) → (diện tích, khoảng cách trọng tâm
    từ thớ nén), lớp thép [(As, d)]."""
    if sec["shape"] == "circle":
        R = sec["D"] / 2

        def conc(a):
            a = min(max(a, 0.0), 2 * R)
            if a <= 0:
                return 0.0, 0.0
            th = math.acos((R - a) / R)
            A = R * R * (th - math.sin(th) * math.cos(th))
            ybar = 2 * R * math.sin(th) ** 3 / (3 * (th - math.sin(th) * math.cos(th)))
            return A, R - ybar
        return {"H": 2 * R, "conc": conc, "bars": sec["bars"], "Ig": math.pi * R ** 4 / 4}
    if axis == "x":
        H, W, bars = sec["h"], sec["b"], sec["bars"]
    else:
        if sec["bars_y"] is None:
            raise ValueError("uốn quanh trục y cần bố trí thép theo phương y (bars_y)")
        H, W, bars = sec["b"], sec["h"], sec["bars_y"]

    def conc(a):
        a = min(max(a, 0.0), H)
        return W * a, a / 2
    return {"H": H, "conc": conc, "bars": bars, "Ig": W * H ** 3 / 12}


def _Is(view):
    yc = view["H"] / 2
    return sum(A * (d - yc) ** 2 for A, d in view["bars"])


# ---------------------------------------------------------------------------
# 7.4.2 Giới hạn cốt thép
# ---------------------------------------------------------------------------
def reinforcement_limits(sec, fc, fy):
    steps, warn = [], [W_PT40]
    Ag, Ast = sec["Ag"], sec["Ast"]
    rho = Ast / Ag
    ok_max = _step(steps, "pt 38, tr.50", f"As/Ag = {Ast:.0f}/{Ag:.0f} = {rho:.5f} ≤ 0,08: "
                   f"{_ok(rho <= RHO_MAX)}", rho <= RHO_MAX)
    lhs = Ast * fy / (Ag * fc)
    rhs_raw = RHO_MIN_COEF * fc / fy
    rhs = min(rhs_raw, RHO_MIN_CAP)
    ok_min = lhs >= rhs
    _step(steps, "pt 40, tr.50", f"As·fy/(Ag·f'c) = {lhs:.4f} ≥ min(0,135·f'c/fy = {rhs_raw:.5f}; 0,015)"
          f" = {rhs:.5f}: {_ok(ok_min)}", ok_min)
    warn.append(f"Tham khảo (cách đọc hình học): ρ = As/Ag = {rho:.5f} so với {rhs:.5f} → "
                f"{_ok(rho >= rhs)}.")
    oks = [ok_max, ok_min]
    n, db = sec.get("n_bars"), sec.get("db")
    nmin = N_BARS_MIN[sec["shape"]]
    if n is not None:
        oks.append(_step(steps, "7.4.2, tr.51", f"số thanh dọc n = {n} ≥ {nmin} "
                         f"({'tròn' if sec['shape'] == 'circle' else 'chữ nhật'}): {_ok(n >= nmin)}", n >= nmin))
    else:
        warn.append(f"7.4.2 tr.51: không biết số thanh — tự kiểm n ≥ {nmin}.")
    if db is not None:
        oks.append(_step(steps, "7.4.2, tr.51", f"đường kính thanh dọc {db:g} ≥ 16 mm: {_ok(db >= DB_MIN)}",
                         db >= DB_MIN))
    else:
        warn.append("7.4.2 tr.51: không biết đường kính thanh — tự kiểm db ≥ 16 mm.")
    return {"rho": rho, "mech": lhs, "rho_min_req": rhs, "buoc": steps, "canh_bao": warn,
            "ket_luan": _ok(all(oks))}


# ---------------------------------------------------------------------------
# 7.4.4 Sức kháng dọc trục
# ---------------------------------------------------------------------------
def axial_resistance(sec, fc, fy, tie="tie", Pu=None):
    """Po pt (47), Pn pt (44)/(45), Pr = φ·Pn pt (43) với φ = 0,75 (khống chế nén)."""
    if tie not in PN_FACTOR:
        raise ValueError("tie phải là 'spiral' hoặc 'tie'")
    steps, warn = [], [W_AST]
    Ag, Ast = sec["Ag"], sec["Ast"]
    k = _step(steps, "7.4.4, tr.52", f"kc (f'c = {fc:g} MPa)", kc(fc))
    Po = _step(steps, "pt 47, tr.53", f"Po = kc·f'c·(Ag − Ast) + fy·Ast = {k:.3f}×{fc:g}×({Ag:.0f} − {Ast:.0f})"
               f" + {fy:g}×{Ast:.0f} (N)", k * fc * (Ag - Ast) + fy * Ast)
    f = PN_FACTOR[tie]
    lbl = "pt 44, tr.52" if tie == "spiral" else "pt 45, tr.52"
    Pn = _step(steps, lbl, f"Pn = {f:.2f}·[kc·f'c·(Ag − Ast) + fy·Ast] (đai {'xoắn' if tie == 'spiral' else 'thường'}) (N)",
               f * Po)
    Pr = _step(steps, "pt 43, tr.52", f"Pr = φ·Pn = {PHI_C:.2f}×{Pn:.0f} (φ khống chế nén, Điều 5.4.2.1) (N)",
               PHI_C * Pn)
    res = {"kc": k, "Po": Po, "Pn": Pn, "Pr": Pr, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    if Pu is not None:
        ok = Pu <= Pr
        _step(steps, "pt 43, tr.52", f"Pu = {Pu:.0f} ≤ Pr = {Pr:.0f} N: {_ok(ok)}", ok)
        res["ket_luan"] = _ok(ok)
    return res


# ---------------------------------------------------------------------------
# Tương thích biến dạng
# ---------------------------------------------------------------------------
def section_state(view, fc, fy, c):
    """Lực trong mặt cắt ứng với trục trung hòa c (mm từ thớ nén; c = inf → nén đều).
    Trả (Pn N nén dương, Mn N·mm quanh trọng tâm hình học, εt kéo dương, φ)."""
    H, bars = view["H"], view["bars"]
    a1, b1 = rf.alpha1(fc), rf.beta1(fc)
    dt = max(d for _, d in bars)
    if math.isinf(c):
        a, eps = H, (lambda d: ECU)
        eps_t = -ECU
    else:
        a = min(b1 * c, H)
        eps = (lambda d: ECU * (c - d) / c)
        eps_t = ECU * (dt - c) / c
    Ac, yc = view["conc"](a)
    Cc = a1 * fc * Ac
    P, M = Cc, Cc * (H / 2 - yc)
    for As, d in bars:
        fs = max(-fy, min(fy, ES * eps(d)))
        F = As * fs - (As * a1 * fc if d < a else 0.0)
        P += F
        M += F * (H / 2 - d)
    return P, M, eps_t, phi_column(eps_t, fy)


def _pr_max(sec, fc, fy, tie):
    return PHI_C * PN_FACTOR[tie] * (kc(fc) * fc * (sec["Ag"] - sec["Ast"]) + fy * sec["Ast"])


def interaction(sec, fc, fy, tie="tie", axis="x", n=40):
    """Các điểm biểu đồ tương tác (từ nén đều tới kéo đều). Mỗi điểm: c (mm), εt, φ,
    Pn, Mn (N, N·mm), Pr = min(φ·Pn, Pr,max), Mr = φ·Mn."""
    v = _view(sec, axis)
    H = v["H"]
    prmax = _pr_max(sec, fc, fy, tie)
    cs = [math.inf] + [H * 3.0 * (0.02 / 3.0) ** (i / (n - 1)) for i in range(n)]
    pts = []
    for c in cs:
        P, M, et, p = section_state(v, fc, fy, c)
        pts.append({"c": c, "eps_t": et, "phi": p, "Pn": P, "Mn": M,
                    "Pr": min(p * P, prmax), "Mr": p * M})
    T = -fy * sec["Ast"]
    pts.append({"c": 0.0, "eps_t": math.inf, "phi": 0.90, "Pn": T, "Mn": 0.0, "Pr": 0.90 * T, "Mr": 0.0})
    return {"points": pts, "Pr_max": prmax, "axis": axis}


def _bisect(f, lo, hi, it=200):
    flo = f(lo)
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def moment_capacity(sec, fc, fy, Pu, tie="tie", axis="x"):
    """Mr = φ·Mn tại φ·Pn = Pu (N). Trả dict c, Pn, Mn, φ, εt, Mr; None nếu Pu > Pr,max
    hoặc Pu < φ·(−fy·Ast)."""
    v = _view(sec, axis)
    if Pu > _pr_max(sec, fc, fy, tie) or Pu < -0.90 * fy * sec["Ast"]:
        return None
    H = v["H"]

    def g(c):
        P, _, _, p = section_state(v, fc, fy, c)
        return p * P - Pu
    # quét c giảm dần từ 50H để tìm khoảng đổi dấu đầu tiên (φPn giảm khi c giảm)
    cs = [H * 50 * (1e-5 / 50) ** (i / 400) for i in range(401)]
    prev = cs[0]
    if g(prev) < 0:
        c = prev
    else:
        c = None
        for ci in cs[1:]:
            if g(ci) < 0:
                c = _bisect(g, ci, prev)
                break
            prev = ci
        if c is None:
            c = cs[-1]
    P, M, et, p = section_state(v, fc, fy, c)
    return {"c": c, "Pn": P, "Mn": M, "phi": p, "eps_t": et, "Mr": p * M}


def check_uniaxial(sec, fc, fy, Pu, Mu, tie="tie", axis="x"):
    """Kiểm (Pu, Mu) với biểu đồ tương tác: Pu ≤ Pr,max và |Mu| ≤ Mr(Pu)."""
    steps, warn = [], [W_STRAIN]
    v = _view(sec, axis)
    a1, b1 = rf.alpha1(fc), rf.beta1(fc)
    _step(steps, "7.2.2, tr.40", f"α1 = {a1:.3f}, β1 = {b1:.4f}; εcu = 0,003", (a1, b1))
    ecl, etl = rf.eps_cl(fy, False), rf.eps_tl(fy, False)
    _step(steps, "7.2.2, tr.39", f"fy = {fy:g} MPa → εcl = {ecl:.4f}, εtl = {etl:.4f}", (ecl, etl))
    prmax = _step(steps, "pt 43–45, tr.52", f"trần Pr,max = 0,75×{PN_FACTOR[tie]:.2f}×[kc·f'c(Ag − Ast) + fy·Ast] (N)",
                  _pr_max(sec, fc, fy, tie))
    mc = moment_capacity(sec, fc, fy, Pu, tie, axis)
    if mc is None:
        _step(steps, "pt 43, tr.52", f"Pu = {Pu:.0f} N ngoài miền [−0,9·fy·Ast; Pr,max]: Không đạt", False)
        return {"Mr": 0.0, "Pr_max": prmax, "buoc": steps, "canh_bao": warn, "ket_luan": "Không đạt"}
    mode = ("khống chế nén" if mc["eps_t"] <= ecl else "khống chế kéo" if mc["eps_t"] >= etl else "chuyển tiếp")
    _step(steps, "7.2.1, tr.38", f"φ·Pn = Pu tại c = {mc['c']:.1f} mm (H = {v['H']:g} mm), εt = {mc['eps_t']:.5f} "
          f"({mode})", mc["c"])
    _step(steps, "pt 13, tr.31", f"φ = 0,75 + 0,15·(εt − εcl)/(εtl − εcl), 0,75 ≤ φ ≤ 0,90", mc["phi"])
    _step(steps, "7.2.2, tr.40", f"Pn = {mc['Pn'] / 1e3:.1f} kN, Mn = {mc['Mn'] / 1e6:.1f} kN·m", mc["Mn"])
    Mr = _step(steps, "Điều 5.4.1, tr.30", f"Mr = φ·Mn = {mc['phi']:.3f}×{mc['Mn'] / 1e6:.1f} kN·m (N·mm)",
               mc["Mr"])
    ok = abs(Mu) <= Mr
    _step(steps, "Điều 5.4.1, tr.30", f"|Mu| = {abs(Mu) / 1e6:.1f} ≤ Mr = {Mr / 1e6:.1f} kN·m: {_ok(ok)}", ok)
    return {"Mr": Mr, "Pr_max": prmax, "state": mc, "buoc": steps, "canh_bao": warn, "ket_luan": _ok(ok)}


# ---------------------------------------------------------------------------
# 7.4.3 Độ mảnh gần đúng + Phần 4 Điều 5.3.2.2.2
# ---------------------------------------------------------------------------
def slenderness(sec, fc, Pu, lu, K=1.0, sway=False, axis="x", M1M2=None, transverse=False,
                betad=0.0, Ec=None, wc=2400.0, K_braced=1.0, sumPu=None, sumPe=None):
    """Hệ số khuếch đại mômen. lu (mm); Pu (N); M1M2 = M1/M2 (dương khi uốn cong một chiều).
    sway=True: cột không giằng — δb với K_braced, δs với K (pt 4, nhóm cột ΣPu/ΣPe nếu nhập).
    Trả delta_b, delta_s (1,0 khi bỏ qua độ mảnh)."""
    steps, warn = [], []
    v = _view(sec, axis)
    Ag = sec["Ag"]
    r = _step(steps, "7.4.3, tr.51", f"r = √(Ig/Ag) mặt cắt nguyên (mm)", math.sqrt(v["Ig"] / Ag))
    if sway and K < 1.0:
        warn.append(f"7.4.3 tr.51: cột không giằng K không nhỏ hơn 1,0 — nhận K = {K:g}.")
    if not sway and K > 1.0:
        warn.append("7.4.3 tr.51: cột có giằng lấy K = 1,0 trừ khi chứng minh trị nhỏ hơn.")
    klr = _step(steps, "7.4.1, tr.49", f"K·λu/r = {K:g}×{lu:.0f}/{r:.1f}", K * lu / r)
    res = {"r": r, "klr": klr, "delta_b": 1.0, "delta_s": 1.0, "buoc": steps, "canh_bao": warn,
           "ket_luan": None, "ignored": False}
    if klr >= KLR_APPROX_MAX:
        _step(steps, "7.4.1, tr.49", f"K·λu/r = {klr:.1f} ≥ 100: không dùng phương pháp gần đúng 7.4.3")
        warn.append("K·λu/r ≥ 100 — cần phân tích chính xác (Phần 4 Điều 5.3.2.3); script không tính.")
        res["ket_luan"] = "Không đạt"
        return res
    if sway:
        lim = KLR_SWAY
        _step(steps, "7.4.3, tr.51", f"không giằng: bỏ qua độ mảnh khi K·λu/r < 22", lim)
    else:
        m = 0.0 if M1M2 is None else M1M2
        if M1M2 is None:
            warn.append("Không nhập M1/M2 — giới hạn có giằng lấy với M1/M2 = 0 (34).")
        lim = _step(steps, "7.4.3, tr.51", f"có giằng: giới hạn 34 − 12·M1/M2 = 34 − 12×{m:g}",
                    KLR_BRACED_A - KLR_BRACED_B * m)
    if klr < lim:
        _step(steps, "7.4.3, tr.51", f"K·λu/r = {klr:.1f} < {lim:.1f}: bỏ qua độ mảnh, δ = 1,0")
        res["ignored"] = True
        return res
    if Ec is None:
        Ec = concrete_Ec(fc, wc)
        _step(steps, "pt 8 Phần 5, tr.24", f"Ec = 0,0017·wc²·f'c^0,33 (K1 = 1, wc = {wc:g}) (MPa)", Ec)
    Ig, Is = v["Ig"], _Is(v)
    EI1 = (Ec * Ig / 5 + ES * Is) / (1 + betad)
    EI2 = (Ec * Ig / 2.5) / (1 + betad)
    _step(steps, "pt 41, tr.51", f"EI = (Ec·Ig/5 + Es·Is)/(1 + βd), Ig = {Ig:.4g}, Is = {Is:.4g}, βd = {betad:g} (N·mm²)", EI1)
    _step(steps, "pt 42, tr.51", "EI = (Ec·Ig/2,5)/(1 + βd) (N·mm²)", EI2)
    EI = _step(steps, "7.4.3, tr.51", "EI = lớn hơn của pt 41, 42 (N·mm²)", max(EI1, EI2))
    if betad == 0:
        warn.append("βd = 0 (không nhập): EI lớn nhất có thể — nhập βd > 0 khi có tải thường xuyên.")
    Kb = 1.0 if not sway else K_braced
    Pe_b = _step(steps, "Phần 4 pt 5, tr.26", f"Pe = π²·EI/(K·λu)² với K = {Kb:g} (thanh có giằng) (N)",
                 math.pi ** 2 * EI / (Kb * lu) ** 2)
    if M1M2 is not None and not transverse:
        Cm = _step(steps, "Phần 4 pt 6, tr.26", f"Cm = 0,6 + 0,4·M1b/M2b = 0,6 + 0,4×{M1M2:g}", 0.6 + 0.4 * M1M2)
    else:
        Cm = _step(steps, "Phần 4, tr.27", "Cm = 1,0 (có tải ngang giữa gối hoặc không có M1/M2)", 1.0)
    oks = []
    if Pu >= PHI_K * Pe_b:
        _step(steps, "Phần 4 pt 3, tr.25", f"Pu = {Pu:.0f} ≥ φk·Pe = {PHI_K * Pe_b:.0f}: mất ổn định", False)
        res.update({"Pe_b": Pe_b, "Cm": Cm, "EI": EI, "delta_b": math.inf, "ket_luan": "Không đạt"})
        return res
    db_ = max(Cm / (1 - Pu / (PHI_K * Pe_b)), 1.0)
    _step(steps, "Phần 4 pt 3, tr.25", f"δb = Cm/(1 − Pu/(φk·Pe)) ≥ 1,0, φk = 0,75: "
          f"{Cm:.3f}/(1 − {Pu:.0f}/(0,75×{Pe_b:.0f}))", db_)
    res.update({"Pe_b": Pe_b, "Cm": Cm, "EI": EI, "delta_b": db_})
    if sway:
        Pe_s = _step(steps, "Phần 4 pt 5, tr.26", f"Pe = π²·EI/(K·λu)² với K = {K:g} (thanh không giằng) (N)",
                     math.pi ** 2 * EI / (K * lu) ** 2)
        sP = Pu if sumPu is None else sumPu
        sE = Pe_s if sumPe is None else sumPe
        if sumPu is None or sumPe is None:
            warn.append("δs tính với ΣPu, ΣPe của riêng cột này — nhập tổng cả nhóm cột cùng cao độ (Phần 4 tr.27).")
        warn.append(W_PT4)
        if sP >= PHI_K * sE:
            _step(steps, "Phần 4 pt 4, tr.25", f"ΣPu ≥ φk·ΣPe: mất ổn định", False)
            res.update({"Pe_s": Pe_s, "delta_s": math.inf, "ket_luan": "Không đạt"})
            return res
        ds = _step(steps, "Phần 4 pt 4, tr.25", f"δs = 1/(1 − ΣPu/(φk·ΣPe)) = 1/(1 − {sP:.0f}/(0,75×{sE:.0f}))",
                   1 / (1 - sP / (PHI_K * sE)))
        res.update({"Pe_s": Pe_s, "delta_s": ds})
    else:
        _step(steps, "Phần 4, tr.26", "thanh có giằng: δs = 1,0", 1.0)
    return res


def magnified_moment(M2b, M2s, delta_b, delta_s):
    """Mc = δb·M2b + δs·M2s — Phần 4 pt (1), tr.25."""
    return delta_b * abs(M2b) + delta_s * abs(M2s)


# ---------------------------------------------------------------------------
# 7.4.5 Uốn hai chiều
# ---------------------------------------------------------------------------
def axial_capacity_at_e(sec, fc, fy, e, tie="tie", axis="x"):
    """Sức kháng dọc trục tính toán khi chỉ có độ lệch tâm e (mm) quanh trục axis:
    tìm c sao cho Mn/Pn = e; Pr = φ·Pn, ≤ φ·Pn pt (44)/(45) (7.4.5 tr.53)."""
    v = _view(sec, axis)
    prmax = _pr_max(sec, fc, fy, tie)
    if e <= 0:
        return prmax
    H = v["H"]

    def g(c):
        P, M, _, _ = section_state(v, fc, fy, c)
        return (M - e * P) if P > 0 else 1.0
    cs = [H * 50 * (1e-4 / 50) ** (i / 400) for i in range(401)]
    prev = cs[0]
    c = None
    if g(prev) > 0:
        c = prev
    for ci in cs[1:]:
        if c is not None:
            break
        if g(ci) > 0:
            c = _bisect(g, ci, prev)
        prev = ci
    if c is None:
        return 0.0
    P, _, _, p = section_state(v, fc, fy, c)
    return min(p * P, prmax)


def biaxial(sec, fc, fy, Pu, Mux, Muy, tie="tie"):
    """Điều 7.4.5 (tr.52–53). Mux quanh trục x (ey = Mux/Pu), Muy quanh trục y (ex = Muy/Pu)."""
    steps, warn = [], [W_AST]
    if sec["shape"] == "circle":
        raise ValueError("7.4.5 áp dụng cho kết cấu không tròn — mặt cắt tròn dùng M = √(Mux² + Muy²)")
    if fc > FC_BIAX_MAX:
        warn.append("7.4.5: áp dụng bê tông thường f'c tới 105 MPa.")
    Ag, Ast = sec["Ag"], sec["Ast"]
    lim = _step(steps, "7.4.5, tr.53", f"0,1·φ·f'c·Ag = 0,1×0,75×{fc:g}×{Ag:.0f} (N)", BIAX_RATIO * PHI_C * fc * Ag)
    Mux, Muy = abs(Mux), abs(Muy)
    if Pu >= lim:
        Prx = axial_capacity_at_e(sec, fc, fy, Mux / Pu, tie, "x")
        Pry = axial_capacity_at_e(sec, fc, fy, Muy / Pu, tie, "y")
        _step(steps, "7.4.5, tr.53", f"Prx (ey = Mux/Pu = {Mux / Pu:.1f} mm) ≤ φ·Pn pt 44/45 (N)", Prx)
        _step(steps, "7.4.5, tr.53", f"Pry (ex = Muy/Pu = {Muy / Pu:.1f} mm) ≤ φ·Pn pt 44/45 (N)", Pry)
        Po = _step(steps, "pt 47, tr.53", "Po = kc·f'c·(Ag − Ast) + fy·Ast (N)", kc(fc) * fc * (Ag - Ast) + fy * Ast)
        inv = 1 / Prx + 1 / Pry - 1 / (PHI_C * Po) if Prx > 0 and Pry > 0 else math.inf
        Prxy = _step(steps, "pt 46, tr.53", "1/Prxy = 1/Prx + 1/Pry − 1/(φ·Po), φ = 0,75 (N)",
                     1 / inv if inv > 0 and not math.isinf(inv) else 0.0)
        ok = Pu <= Prxy
        _step(steps, "pt 46, tr.53", f"Pu = {Pu / 1e3:.1f} ≤ Prxy = {Prxy / 1e3:.1f} kN: {_ok(ok)}", ok)
        return {"method": "pt46", "Prx": Prx, "Pry": Pry, "Po": Po, "Prxy": Prxy, "buoc": steps,
                "canh_bao": warn, "ket_luan": _ok(ok)}
    mx = moment_capacity(sec, fc, fy, Pu, tie, "x")
    my = moment_capacity(sec, fc, fy, Pu, tie, "y")
    if mx is None or my is None:
        _step(steps, "pt 48, tr.53", "Pu ngoài miền sức kháng: Không đạt", False)
        return {"method": "pt48", "buoc": steps, "canh_bao": warn, "ket_luan": "Không đạt"}
    warn.append("pt (48): Mrx, Mry lấy = φ·Mn đơn trục tại lực dọc Pu (cách hiểu; bản in không nêu mức Pu).")
    Mrx = _step(steps, "pt 48, tr.53", "Mrx = φ·Mn quanh x tại Pu (N·mm)", mx["Mr"])
    Mry = _step(steps, "pt 48, tr.53", "Mry = φ·Mn quanh y tại Pu (N·mm)", my["Mr"])
    ratio = _step(steps, "pt 48, tr.53", f"Mux/Mrx + Muy/Mry = {Mux / 1e6:.1f}/{Mrx / 1e6:.1f} + "
                  f"{Muy / 1e6:.1f}/{Mry / 1e6:.1f}", Mux / Mrx + Muy / Mry)
    ok = ratio <= 1.0
    _step(steps, "pt 48, tr.53", f"{ratio:.3f} ≤ 1,0: {_ok(ok)}", ok)
    return {"method": "pt48", "Mrx": Mrx, "Mry": Mry, "ratio": ratio, "buoc": steps, "canh_bao": warn,
            "ket_luan": _ok(ok)}


# ---------------------------------------------------------------------------
# 7.4.6 Đai xoắn
# ---------------------------------------------------------------------------
def spiral_min(Ag, Ac, fc, fyh, rho_s=None, clause_433=False):
    """ρs ≥ 0,45·(Ag/Ac − 1)·f'c/fyh — pt (49) tr.53; fyh ≤ 690 (Điều 4.3.3) hoặc ≤ 520."""
    steps, warn = [], []
    cap = FYH_MAX["4.3.3" if clause_433 else "khac"]
    if fyh > cap:
        warn.append(f"7.4.6 tr.54: fyh ≤ {cap:g} MPa — dùng {cap:g}.")
        fyh = cap
    req = _step(steps, "pt 49, tr.53", f"ρs,min = 0,45·(Ag/Ac − 1)·f'c/fyh = 0,45×({Ag:.0f}/{Ac:.0f} − 1)×{fc:g}/{fyh:g}",
                SPIRAL_COEF * (Ag / Ac - 1) * fc / fyh)
    res = {"rho_s_min": req, "buoc": steps, "canh_bao": warn, "ket_luan": None}
    if rho_s is not None:
        ok = rho_s >= req
        _step(steps, "pt 49, tr.53", f"ρs = {rho_s:.5f} ≥ {req:.5f}: {_ok(ok)}", ok)
        res["ket_luan"] = _ok(ok)
    return res


def write_csv(path, curve):
    """Xuất điểm tương tác (kN, kN·m)."""
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["c_mm", "eps_t", "phi", "Pn_kN", "Mn_kNm", "Pr_kN", "Mr_kNm"])
        for p in curve["points"]:
            w.writerow(["inf" if math.isinf(p["c"]) else f"{p['c']:.2f}",
                        "inf" if math.isinf(p["eps_t"]) else f"{p['eps_t']:.6f}", f"{p['phi']:.4f}",
                        f"{p['Pn'] / 1e3:.2f}", f"{p['Mn'] / 1e6:.2f}", f"{p['Pr'] / 1e3:.2f}",
                        f"{p['Mr'] / 1e6:.2f}"])
