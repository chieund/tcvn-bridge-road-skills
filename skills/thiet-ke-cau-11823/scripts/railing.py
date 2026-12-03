"""Lan can ô tô — TCVN 11823-13:2017, Điều 7.3.3–7.3.5 (tr.17–24).

Nguồn duy nhất: references/phan-13-lan-can.md (Bảng 2, pt 2–5) và
references/phan-13-lan-can-tiep.md (pt 6–24), mục Phần 13 trong references/LOI-IN.md.
Đã soi ảnh trang in tr.18–20, 22–23 (Bảng 2; pt 6–12; pt 13–17; pt 19–21).

Đơn vị nội bộ: N, mm, MPa; mô men N·mm, mô men trên đơn vị dài N·mm/mm.

Mỗi hàm trả dict có:
  "buoc":     danh sách bước {"nhan": "pt N, tr.X", "noi_dung": str, "gia_tri": số}
  "canh_bao": danh sách chuỗi ⚠ (lỗi in, cách hiểu)
  "ket_luan": "Đạt" / "Không đạt" khi có điều kiện để so (nếu không có thì None)

Phạm vi:
  - Bảng 2 (tr.18): lực thiết kế TL-1…TL-5 (Ft, FL, Fv, Lt=LL, Lv, He min, H min).
  - Tổng hợp nhiều thanh: R̄ = ΣRi, Ȳ = ΣRiYi/R̄ (pt 4–5), kiểm R̄ ≥ Ft, Ȳ ≥ He (pt 2–3).
  - Tường bê tông, đường chảy: va trong đoạn tường pt (6)–(7), va ở đầu tường/mối nối pt (8)–(9).
    Mw, Mc nhập trực tiếp hoặc tính sơ bộ Mn trên 1 m dài bằng rc_flexure (chữ nhật, cốt đơn).
  - Cột–dầm: N lẻ pt (10), N chẵn pt (11), va ở đầu đơn nguyên pt (12); R = min theo N.
  - Tổ hợp tường + thanh: va giữa nhịp pt (13)–(14), va tại cột pt (15)–(17).
  - Lực truyền xuống phần hẫng: T pt (19) (tường); Md, T pt (20)–(21) và Pv, b, Md pt (22)–(24)
    (cột–dầm). Chỉ tính lực, KHÔNG thiết kế bản.
KHÔNG có: He theo xe pt (1) (dùng He min Bảng 2, xem ⚠ hệ số 12 trong LOI-IN), cắt xuyên thủng
pt (25)–(29), phân tích đường chảy chính xác khi Mw, Mc thay đổi nhiều theo chiều cao, Mp của
thanh thép, Pp của cột/bu lông neo (phải nhập), lan can người đi bộ/xe đạp (Điều 8–9).
"""
import math

W_NOTE = "Kết quả tính sơ bộ — cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
W_FT_TABLE = ("Định nghĩa Ft (tr.17, tr.19) dẫn \"Bảng 3\"; Phần 13 không có Bảng 3 chứa Ft — "
              "lấy theo Bảng 2 (LOI-IN Phần 13 mục 8).")
W_PHI = ("So sánh sức kháng danh định với Ft ở TTGH đặc biệt: φ = 1,0 (Phần 1 Điều 4.2.1, tr.8); "
         "Ft, FL không tác dụng đồng thời (Điều 7.3.3, tr.17).")
W_P7 = "pt (7) tr.19 in số hạng đầu \"L1/2\"; đọc là Lt/2 (cùng dạng pt 9) — đã soi ảnh."
W_ME = ("tr.19: \"Me và Mw không nên thay đổi quá nhiều theo chiều cao\" — ký hiệu Me không định nghĩa, "
        "hiểu là Mc. Nếu Mc, Mw đổi nhiều theo chiều cao: phải phân tích đường chảy chính xác.")
W_P12 = "pt (12) tr.20 in mẫu số \"2NL − Li\"; đọc là 2NL − Lt (cùng dạng pt 10–11) — đã soi ảnh."
W_RR = ("RR, R'R không nhập: tính từ Mp theo pt (10) với N = 1 (RR) và pt (11) với N = 2, Pp = 0 (R'R, "
        "vì Pp đã cộng riêng trong pt 15) — cách hiểu, Điều 7.3.4.3 tr.20 không cho công thức riêng.")
W_P19 = ("Điều 7.3.5.2 tr.23: câu về Ms in khó hiểu; hiểu là phần hẫng cần sức kháng uốn Ms ≥ Mc "
         "ở chân tường, tác dụng đồng thời với lực kéo T pt (19).")

# ---------------------------------------------------------------------------
# Bảng 2 (tr.18) — lực thiết kế lan can ô tô. Đơn vị: kN, mm (giữ đúng ô bản in)
# ---------------------------------------------------------------------------
TABLE2 = {
    #        Ft    FL    Fv   Lt=LL   Lv    He_min H_min
    "TL-1": (60, 20, 20, 1220, 5500, 460, 685),
    "TL-2": (120, 40, 20, 1220, 5500, 510, 685),
    "TL-3": (240, 80, 20, 1220, 5500, 610, 685),
    "TL-4": (240, 80, 80, 1070, 5500, 810, 810),
    "TL-5": (550, 183, 355, 2440, 12200, 1070, 1070),
}
TABLE2_KEYS = ("Ft", "FL", "Fv", "Lt", "Lv", "He", "H")

# Điều 7.3.1 (tr.14): chiều dày tối thiểu mép phần hẫng (mm)
MIN_OVERHANG = {"post_on_deck": 200, "post_side_mounted": 300, "wall": 200}


def _step(steps, nhan, noi_dung, gia_tri=None):
    steps.append({"nhan": nhan, "noi_dung": noi_dung, "gia_tri": gia_tri})
    return gia_tri


def _ok(b):
    return "Đạt" if b else "Không đạt"


def _norm_level(level):
    s = str(level).upper().replace("_", "-").replace(" ", "")
    if not s.startswith("TL-") and s.startswith("TL"):
        s = "TL-" + s[2:]
    if s.isdigit():
        s = "TL-" + s
    if s not in TABLE2:
        raise ValueError(f"Cấp thử nghiệm {level!r} không có trong Bảng 2 (tr.18): chỉ TL-1…TL-5 "
                         "(bản in không có TL-6).")
    return s


def design_forces(level):
    """Bảng 2 (tr.18). Trả lực theo N, mm (Ft, FL, Fv) và chiều dài/chiều cao (mm)."""
    lv = _norm_level(level)
    Ft, FL, Fv, Lt, Lv, He, H = TABLE2[lv]
    steps = []
    _step(steps, "Bảng 2, tr.18", f"{lv}: Ft ngang = {Ft} kN; FL dọc = {FL} kN; Fv đứng = {Fv} kN")
    _step(steps, "Bảng 2, tr.18", f"Lt = LL = {Lt} mm; Lv = {Lv} mm; He min = {He} mm; H min = {H} mm")
    _step(steps, "Điều 7.3.3, tr.17", "Tải ngang và dọc KHÔNG tính đồng thời; mọi lực đặt vào thanh dọc")
    return {"level": lv, "Ft": Ft * 1e3, "FL": FL * 1e3, "Fv": Fv * 1e3, "Lt": float(Lt),
            "LL": float(Lt), "Lv": float(Lv), "He": float(He), "Hmin": float(H),
            "buoc": steps, "canh_bao": [W_FT_TABLE], "ket_luan": None}


def _check(steps, warns, R, Y, Ft, He, H=None, Hmin=None, nhan_R="pt (2), tr.17", nhan_Y="pt (3), tr.17"):
    """Kiểm R̄ ≥ Ft (pt 2), Ȳ ≥ He (pt 3) và H ≥ H min (Bảng 2). Trả ket_luan hoặc None."""
    oks = []
    if Ft is not None:
        ok = R >= Ft
        _step(steps, nhan_R, f"R̄ = {R / 1e3:.1f} kN {'≥' if ok else '<'} Ft = {Ft / 1e3:.0f} kN → {_ok(ok)}")
        oks.append(ok)
    if He is not None and Y is not None:
        ok = Y >= He
        _step(steps, nhan_Y, f"Ȳ = {Y:.0f} mm {'≥' if ok else '<'} He = {He:.0f} mm → {_ok(ok)}")
        oks.append(ok)
    if Hmin is not None and H is not None:
        ok = H >= Hmin
        _step(steps, "Bảng 2, tr.18", f"H = {H:.0f} mm {'≥' if ok else '<'} H min = {Hmin:.0f} mm → {_ok(ok)}")
        oks.append(ok)
    if not oks:
        return None
    if Ft is not None:
        warns.append(W_PHI)
    return _ok(all(oks))


def _level_vals(level, Lt):
    if level is None:
        return None, None, None, Lt, []
    f = design_forces(level)
    return f["Ft"], f["He"], f["Hmin"], (Lt if Lt is not None else f["Lt"]), [W_FT_TABLE]


# ---------------------------------------------------------------------------
# pt (4)–(5) — tổng hợp các thanh
# ---------------------------------------------------------------------------
def rail_resultant(R_list, Y_list, level=None):
    """R̄ = ΣRi (pt 4), Ȳ = Σ(Ri·Yi)/R̄ (pt 5); kiểm pt (2)–(3) nếu có level. Ri (N), Yi (mm)."""
    if len(R_list) != len(Y_list) or not R_list:
        raise ValueError("Cần cùng số Ri và Yi (≥ 1 thanh)")
    steps, warns = [], []
    R = _step(steps, "pt (4), tr.17", "R̄ = ΣRi (N)", float(sum(R_list)))
    if R <= 0:
        raise ValueError("ΣRi phải > 0")
    Y = _step(steps, "pt (5), tr.17", "Ȳ = Σ(Ri·Yi)/R̄ (mm)",
              float(sum(r * y for r, y in zip(R_list, Y_list)) / R))
    Ft, He, _, _, w = _level_vals(level, None)
    warns += w
    kl = _check(steps, warns, R, Y, Ft, He)
    return {"R": R, "Y": Y, "buoc": steps, "canh_bao": warns + [W_NOTE], "ket_luan": kl}


# ---------------------------------------------------------------------------
# Điều 7.3.4.1 — tường bê tông, phân tích đường chảy pt (6)–(9)
# ---------------------------------------------------------------------------
def wall_moment_from_rebar(fpc, As_per_m, d, fy):
    """Mn trên 1 mm dài (N·mm/mm) của dải tường rộng 1000 mm, cốt đơn — rc_flexure.flexure.

    As_per_m: diện tích cốt thép chịu kéo trên 1 m dài (mm²/m); d: chiều cao có hiệu (mm).
    Dùng Mn danh định (φ = 1,0 ở TTGH đặc biệt, Phần 1 Điều 4.2.1 tr.8).
    """
    import rc_flexure
    r = rc_flexure.flexure(fpc, 1000.0, ds=d, As=As_per_m, fy=fy)
    steps = []
    M = _step(steps, "Phần 5 Điều 7.3.2, pt (32)",
              f"Mn dải 1000 mm: As = {As_per_m:g} mm²/m, d = {d:g} mm, f'c = {fpc:g}, fy = {fy:g} MPa → "
              f"Mn/1000 (N·mm/mm)", r.Mn / 1000.0)
    warns = [n for n in r.notes if not n.startswith("nguồn φ")]
    warns.append("Mn tính trên dải chữ nhật với d trung bình; tường vát/đổi bề dày: Mw, Mc là trị trung bình "
                 "theo chiều cao (tr.19) — nên tính riêng từng đoạn nếu khác nhiều.")
    return {"M": M, "a": r.a, "c": r.c, "buoc": steps, "canh_bao": warns, "ket_luan": None}


def wall_yield_line(Mb, Mw, Mc, H, Lt=None, end=False, level=None):
    """Sức kháng Rw và Lc của tường bê tông — pt (6)–(7) hoặc va ở đầu tường/mối nối pt (8)–(9).

    Mb (N·mm): sức kháng uốn dầm đỉnh tường (0 nếu không có); Mw, Mc (N·mm/mm); H (mm).
    Lt (mm): lấy theo Bảng 2 nếu bỏ trống và có level. Ft đặt ở đỉnh tường → Ȳ = H.
    Kèm lực kéo truyền xuống phần hẫng T = Rw/(Lc + 2H) (pt 19, tr.23).
    """
    Ft, He, Hmin, Lt, warns = _level_vals(level, Lt)
    if Lt is None:
        raise ValueError("Thiếu Lt (nhập Lt hoặc level)")
    if Mc <= 0 or H <= 0:
        raise ValueError("Mc và H phải > 0")
    steps = []
    if level is not None:
        _step(steps, "Bảng 2, tr.18", f"{_norm_level(level)}: Ft = {Ft / 1e3:.0f} kN, Lt = {Lt:.0f} mm, "
              f"He = {He:.0f} mm, H min = {Hmin:.0f} mm")
    k = 1.0 if end else 8.0
    if end:
        Lc = _step(steps, "pt (9), tr.19", "Va ở đầu tường/mối nối: Lc = Lt/2 + √[(Lt/2)² + H(Mb + Mw·H)/Mc] (mm)",
                   Lt / 2 + math.sqrt((Lt / 2) ** 2 + H * (Mb + Mw * H) / Mc))
    else:
        Lc = _step(steps, "pt (7), tr.19", "Va trong đoạn tường: Lc = Lt/2 + √[(Lt/2)² + 8H(Mb + Mw·H)/Mc] (mm)",
                   Lt / 2 + math.sqrt((Lt / 2) ** 2 + 8 * H * (Mb + Mw * H) / Mc))
        warns.append(W_P7)
    den = 2 * Lc - Lt
    if den <= 0:
        raise ValueError("2Lc − Lt ≤ 0")
    if end:
        Rw = _step(steps, "pt (8), tr.19", "Rw = [2/(2Lc − Lt)]·(Mb + Mw·H + Mc·Lc²/H) (N)",
                   2 / den * (Mb + Mw * H + Mc * Lc ** 2 / H))
    else:
        Rw = _step(steps, "pt (6), tr.18", "Rw = [2/(2Lc − Lt)]·(8Mb + 8Mw·H + Mc·Lc²/H) (N)",
                   2 / den * (8 * Mb + 8 * Mw * H + Mc * Lc ** 2 / H))
    _step(steps, "pt (6)–(9), tr.18–19",
          f"Thành phần: k·Mb = {k * Mb / 1e6:.2f} kN·m; k·Mw·H = {k * Mw * H / 1e6:.2f} kN·m; "
          f"Mc·Lc²/H = {Mc * Lc ** 2 / H / 1e6:.2f} kN·m (k = {k:g})")
    Y = _step(steps, "tr.19 (định nghĩa Ft)", "Ft giả định đặt tại đỉnh tường → Ȳ = H (mm)", float(H))
    T = _step(steps, "pt (19), tr.23", "Lực kéo phần hẫng T = Rw/(Lc + 2H) (N/mm)", Rw / (Lc + 2 * H))
    _step(steps, "Điều 7.3.5.2, tr.23", f"Mô men chân tường truyền xuống phần hẫng ≈ Mc = {Mc / 1e3:.2f} kN·m/m "
          "(cần Ms phần hẫng ≥ Mc, đồng thời với T; TTGH đặc biệt II, γp = 1,0)")
    warns += [W_ME, W_P19]
    kl = _check(steps, warns, Rw, Y, Ft, He, H, Hmin, nhan_R="pt (2), tr.17 (R̄ = Rw)")
    return {"Rw": Rw, "Lc": Lc, "Y": Y, "T": T, "Mc": Mc, "end": end, "Lt": Lt,
            "buoc": steps, "canh_bao": warns + [W_NOTE], "ket_luan": kl}


# ---------------------------------------------------------------------------
# Điều 7.3.4.2 — cột và dầm chắn, pt (10)–(12)
# ---------------------------------------------------------------------------
def post_beam_R(Mp, Pp, L, Lt, N):
    """R cho N nhịp: pt (10) nếu N lẻ, pt (11) nếu N chẵn (N)."""
    den = 2 * N * L - Lt
    if den <= 0:
        return None
    if N % 2:
        return (16 * Mp + (N - 1) * (N + 1) * Pp * L) / den
    return (16 * Mp + N ** 2 * Pp * L) / den


def post_beam_R_end(Mp, Pp, L, Lt, N):
    """R va ở đầu đơn nguyên, pt (12): [2Mp + 2PpL·Σi] / (2NL − Lt) (N)."""
    den = 2 * N * L - Lt
    if den <= 0:
        return None
    return (2 * Mp + 2 * Pp * L * (N * (N + 1) / 2)) / den


def post_and_beam(Mp, Pp, L, Lt=None, N_max=None, end=False, Y=None, level=None):
    """Lan can cột–dầm: R = min theo N = 1…N_max (pt 10–11, hoặc pt 12 khi va ở đầu).

    Mp (N·mm): sức kháng dẻo của tất cả thanh tham gia khớp; Pp (N): sức kháng ngang một cột
    (tương ứng Mpost, đặt ở cao độ Ȳ); L (mm): khoảng cách cột; Y (mm): Ȳ của các thanh (tùy chọn).
    N_max mặc định 10. Nếu N = 1 cho mẫu số ≤ 0 (L ≤ Lt/2) thì bỏ qua N đó.
    """
    Ft, He, Hmin, Lt, warns = _level_vals(level, Lt)
    if Lt is None:
        raise ValueError("Thiếu Lt (nhập Lt hoặc level)")
    N_max = N_max or 10
    steps = []
    if level is not None:
        _step(steps, "Bảng 2, tr.18", f"{_norm_level(level)}: Ft = {Ft / 1e3:.0f} kN, Lt = {Lt:.0f} mm, "
              f"He = {He:.0f} mm")
    rows = []
    for N in range(1, N_max + 1):
        if end:
            R = post_beam_R_end(Mp, Pp, L, Lt, N)
            nh = "pt (12), tr.20"
            ct = f"N = {N}: R = [2Mp + 2PpL·Σi]/(2NL − Lt), Σi = {N * (N + 1) // 2} (N)"
        else:
            R = post_beam_R(Mp, Pp, L, Lt, N)
            nh = "pt (10), tr.19" if N % 2 else "pt (11), tr.19"
            ct = (f"N = {N} (lẻ): R = [16Mp + (N−1)(N+1)PpL]/(2NL − Lt) (N)" if N % 2
                  else f"N = {N} (chẵn): R = [16Mp + N²PpL]/(2NL − Lt) (N)")
        if R is None:
            _step(steps, nh, f"N = {N}: 2NL − Lt ≤ 0 — bỏ qua")
            continue
        _step(steps, nh, ct, R)
        rows.append((N, R))
    if not rows:
        raise ValueError("Không có N hợp lệ (2NL − Lt ≤ 0)")
    N_cr, R = min(rows, key=lambda t: t[1])
    _step(steps, "Điều 7.3.4.2, tr.19", f"R = min theo N → N = {N_cr}", R)
    if end:
        warns.append(W_P12)
    if N_cr == N_max:
        warns.append(f"R nhỏ nhất ở N = N_max = {N_max}; nên tăng N_max để chắc đã có cực tiểu.")
    warns.append("Mp, Pp nhập tay: Mp gồm mọi thanh tham gia khớp dẻo; Pp gồm cả sức kháng bu lông neo "
                 "(Điều 7.3.4.2–7.3.4.3, tr.19–20). Phân tích phi đàn hồi theo điều kiện phá hoại.")
    kl = _check(steps, warns, R, Y, Ft, He, nhan_R="pt (2), tr.17 (R̄ = R)")
    return {"R": R, "N": N_cr, "table": rows, "end": end, "Y": Y, "Lt": Lt,
            "buoc": steps, "canh_bao": warns + [W_NOTE], "ket_luan": kl}


# ---------------------------------------------------------------------------
# Điều 7.3.4.3 — tổ hợp tường + thanh kim loại, pt (13)–(17)
# ---------------------------------------------------------------------------
def combined(Rw, Hw, HR, Pp, RR=None, R2R=None, Mp=None, L=None, Lt=None, level=None):
    """Tổ hợp tường bê tông + thanh kim loại: lấy R̄ nhỏ hơn của Hình 7 và Hình 8.

    Rw (N), Hw (mm): từ wall_yield_line; HR (mm): cao độ thanh; Pp (N): sức kháng ngang cột trên tường.
    RR (một nhịp), R2R = R'R (hai nhịp) (N): nhập, hoặc tính từ Mp (N·mm), L (mm) — xem W_RR.
    """
    Ft, He, Hmin, Lt, warns = _level_vals(level, Lt)
    steps = []
    if RR is None or R2R is None:
        if Mp is None or L is None or Lt is None:
            raise ValueError("Cần RR và R'R, hoặc Mp, L, Lt để tính")
        if RR is None:
            RR = _step(steps, "pt (10), tr.19 (N = 1)", "RR = 16Mp/(2L − Lt) (N)", post_beam_R(Mp, 0.0, L, Lt, 1))
        if R2R is None:
            R2R = _step(steps, "pt (11), tr.19 (N = 2, Pp = 0)", "R'R = 16Mp/(4L − Lt) (N)",
                        post_beam_R(Mp, 0.0, L, Lt, 2))
        if RR is None or R2R is None:
            raise ValueError("2NL − Lt ≤ 0 khi tính RR/R'R")
        warns.append(W_RR)
    # Hình 7 — va giữa nhịp thanh
    R7 = _step(steps, "pt (13), tr.22", "Hình 7 (va giữa nhịp): R̄ = RR + Rw (N)", RR + Rw)
    Y7 = _step(steps, "pt (14), tr.22", "Ȳ = (RR·HR + Rw·Hw)/R̄ (mm)", (RR * HR + Rw * Hw) / R7)
    # Hình 8 — va tại cột
    Rw2 = _step(steps, "pt (17), tr.22", "R'w = (Rw·Hw − Pp·HR)/Hw (N)", (Rw * Hw - Pp * HR) / Hw)
    if Rw2 < 0:
        warns.append("R'w < 0: Pp·HR > Rw·Hw — tường không đủ chịu tải trọng cột (pt 17).")
    R8 = _step(steps, "pt (15), tr.22", "Hình 8 (va tại cột): R̄ = Pp + R'R + R'w (N)", Pp + R2R + Rw2)
    Y8 = _step(steps, "pt (16), tr.22", "Ȳ = (Pp·HR + R'R·HR + R'w·Hw)/R̄ (mm)",
               (Pp * HR + R2R * HR + Rw2 * Hw) / R8)
    if R7 <= R8:
        R, Y, mode = R7, Y7, "Hình 7 (va giữa nhịp)"
    else:
        R, Y, mode = R8, Y8, "Hình 8 (va tại cột)"
    _step(steps, "Điều 7.3.4.3, tr.20", f"Lấy sức kháng nhỏ hơn: {mode}", R)
    kl = _check(steps, warns, R, Y, Ft, He, max(Hw, HR), Hmin)
    return {"R": R, "Y": Y, "mode": mode, "R7": R7, "Y7": Y7, "R8": R8, "Y8": Y8, "Rw_reduced": Rw2,
            "RR": RR, "R2R": R2R, "buoc": steps, "canh_bao": warns + [W_NOTE], "ket_luan": kl}


# ---------------------------------------------------------------------------
# Điều 7.3.5.3 — lực truyền xuống phần hẫng từ cột (chỉ tính lực)
# ---------------------------------------------------------------------------
def deck_post_forces(Mpost, Pp, Wb, D, Fv=None, L=None, Lv=None, X=None, level=None):
    """TH thiết kế 1: Md = Mcột/(Wb + D) (pt 20), T = Pp/(Wb + D) (pt 21).
    TH thiết kế 2: Pv = Fv·L/Lv (pt 22), b = 2X + Wb ≤ L (pt 24), Md = Pv·X/b (pt 23).
    Mpost (N·mm), Pp, Fv (N), Wb, D, L, Lv, X (mm). Fv, Lv lấy Bảng 2 nếu có level.
    """
    steps, warns = [], []
    if level is not None:
        f = design_forces(level)
        Fv = f["Fv"] if Fv is None else Fv
        Lv = f["Lv"] if Lv is None else Lv
        _step(steps, "Bảng 2, tr.18", f"{f['level']}: Fv = {Fv / 1e3:.0f} kN, Lv = {Lv:.0f} mm")
    Md1 = _step(steps, "pt (20), tr.23", "TH1: Md = Mcột/(Wb + D) (N·mm/mm)", Mpost / (Wb + D))
    T1 = _step(steps, "pt (21), tr.23", "TH1: T = Pp/(Wb + D) (N/mm)", Pp / (Wb + D))
    out = {"Md1": Md1, "T1": T1}
    if None not in (Fv, L, Lv, X):
        Pv = _step(steps, "pt (22), tr.24", "TH2: Pv = Fv·L/Lv (N)", Fv * L / Lv)
        b = 2 * X + Wb
        if b > L:
            _step(steps, "pt (24), tr.24", f"b = 2X + Wb = {b:.0f} mm > L → lấy b = L")
            b = L
        b = _step(steps, "pt (24), tr.24", "b = 2X + Wb ≤ L (mm)", float(b))
        Md2 = _step(steps, "pt (23), tr.24", "TH2: Md = Pv·X/b (N·mm/mm)", Pv * X / b)
        out.update(Pv=Pv, b=b, Md2=Md2)
        warns.append("Danh mục biến tr.25 ghi b = h + Wb, khác pt (24) b = 2X + Wb — dùng pt (24) "
                     "(LOI-IN phan-13-lan-can-tiep).")
    warns.append("TH1, TH2: TTGH đặc biệt II, γp tĩnh tải = 1,0 (Điều 7.3.5.1, tr.23). Chỉ tính lực; "
                 "thiết kế bản và cắt xuyên thủng pt (25)–(29) không làm ở đây.")
    out.update(buoc=steps, canh_bao=warns + [W_NOTE], ket_luan=None)
    return out
