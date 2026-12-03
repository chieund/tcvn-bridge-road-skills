"""Test earth_pressure.py — áp lực đất Phần 3 Điều 10 (tr.48–77), MSE động đất Phần 11 Điều 10.7.1.

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_earth_pressure.py
Đơn vị: N, mm, MPa, ρ kg/m³. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import earth_pressure as ep  # noqa: E402

REF_DIR = HERE.parent / "references"
REF = (REF_DIR / "phan-3-ap-luc-dat-va-khac.md").read_text(encoding="utf-8")
REF_MSE = (REF_DIR / "phan-11-tuong-mse.md").read_text(encoding="utf-8")
G = 9.81


def _num(s):
    s = s.replace("*", "").replace("≥", "").strip().replace(",", ".")
    return float(s)


def _section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def _rows(sec, ncell):
    out = []
    for line in sec.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == ncell and not set(cells[0]) <= set("-"):
            out.append(cells)
    return out


def _wedge(phi, delta, beta, theta, passive=False, n=40000):
    """Lăng thể trượt phẳng (Coulomb/Culmann) tính số — kiểm độc lập pt 25–26.

    θ theo quy ước pt 25 (đo phía tường); hình học dùng θs = 180 − θ đo phía đất.
    Trả k = 2P/H² (H = 1, ρg = 1).
    """
    r = math.radians
    ts = r(180 - theta)
    ph, d, b = r(phi), r(delta), r(beta)
    Bx = math.cos(ts) / math.sin(ts)
    best = None
    sg = -1 if passive else 1
    aP = ts - math.pi / 2 + sg * d
    for i in range(1, n):
        rho = i / n * math.pi
        den = math.sin(rho) - math.tan(b) * math.cos(rho)
        if den <= 1e-9:
            continue
        s = (1 - math.tan(b) * Bx) / den
        Cx, Cy = s * math.cos(rho), s * math.sin(rho)
        if Cx <= Bx:
            continue
        W = 0.5 * abs(Bx * Cy - 1 * Cx)
        aR = rho + math.pi / 2 - sg * ph
        det = math.cos(aP) * math.sin(aR) - math.sin(aP) * math.cos(aR)
        P = -W * math.cos(aR) / det
        R = math.cos(aP) * W / det
        if P < 0 or R < 0:
            continue
        if best is None or (P < best if passive else P > best):
            best = P
    return 2 * best


# ---------------------------------------------------------------------------
# Bảng trong code khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_bang_R_kp(self):
        sec = _section(REF, "**Hệ số chiết giảm R", "### B.5")
        found = {}
        for c in _rows(sec, 9):
            if re.fullmatch(r"\d+", c[0]):
                found[int(c[0])] = tuple(_num(x) for x in c[1:])
        self.assertEqual(found, ep.R_KP)
        self.assertEqual(ep.R_KP[45][5], 0.276)   # ⚠ Hình 7 in .339, lấy theo Hình 8

    def test_bang21(self):
        sec = _section(REF, "**Bảng 21", "### B.6")
        names = {"Cát hoặc sỏi cuội xốp": "loose", "Cát hoặc sỏi cuội vừa": "medium",
                 "Cát hoặc cuội sỏi chặt": "dense"}
        found = {names[c[0]]: tuple(int(x) for x in c[1:]) for c in _rows(sec, 5) if c[0] in names}
        self.assertEqual(found, ep.GAMMA_EQ)

    def test_bang22_23(self):
        sec22 = _section(REF, "**Bảng 22", "**Bảng 23")
        t22 = tuple((int(_num(c[0])), int(_num(c[1]))) for c in _rows(sec22, 2) if re.search(r"\d", c[0]))
        self.assertEqual(t22, ep.HEQ_ABUTMENT)
        sec23 = _section(REF, "**Bảng 23", "Hệ số tải trọng cho cả")
        r23 = [c for c in _rows(sec23, 3) if re.search(r"\d", c[0]) and "mm" not in c[0]]
        self.assertEqual(tuple((int(_num(c[0])), int(_num(c[1]))) for c in r23), ep.HEQ_PARALLEL[0])
        self.assertEqual(tuple((int(_num(c[0])), int(_num(c[2]))) for c in r23), ep.HEQ_PARALLEL[300])

    def test_hang_so_ban_in(self):
        self.assertIn("không nhỏ hơn 480 kg/m³", REF)
        self.assertEqual(ep.GAMMA_EQ_MIN, 480)
        self.assertIn("**không quá 6000 mm**", REF)
        self.assertIn("A_m = (1,45 − A) A", REF_MSE)
        self.assertIn("P_AE = 0,375 γ_EQ A_m g γ_s H²", REF_MSE)
        self.assertIn("P_is = 0,125 γ_EQ A_m g γ_s (H_2)² tan(β)", REF_MSE)


# ---------------------------------------------------------------------------
# Hệ số áp lực
# ---------------------------------------------------------------------------
class HeSo(unittest.TestCase):
    def test_ko(self):
        # pt 23: 1 − sin30° = 0,5 ; pt 24: 0,5·4^0,5 = 1,0
        self.assertAlmostEqual(ep.ko(30)["k"], 0.5)
        r = ep.ko(30, OCR=4)
        self.assertAlmostEqual(r["k"], 1.0)
        self.assertIn("pt 24, tr.50", [b["nhan"] for b in r["buoc"]])
        with self.assertRaises(ValueError):
            ep.ko(30, OCR=0.5)

    def test_ka_rankine(self):
        # δ = β = 0, θ = 90 → tan²(45 − φ/2): φ = 30 → 1/3
        for phi in (20, 30, 35, 40):
            self.assertAlmostEqual(ep.ka_coulomb(phi)["k"], math.tan(math.radians(45 - phi / 2)) ** 2)

    def test_ka_tay(self):
        # φ=30, δ=20, β=10, θ=90: sin(50)sin(20)=0,26200; sin(70)sin(100)=0,92542;
        # Γ = (1+√0,28311)² = 2,3473; k_a = sin²120/(Γ·1·sin70) = 0,75/(2,3473×0,93969) = 0,34002
        r = ep.ka_coulomb(30, delta=20, beta=10)
        Gam = (1 + math.sqrt(math.sin(math.radians(50)) * math.sin(math.radians(20))
                             / (math.sin(math.radians(70)) * math.sin(math.radians(100))))) ** 2
        self.assertAlmostEqual(r["Gamma"], Gam)
        self.assertAlmostEqual(r["k"], 0.75 / (Gam * math.sin(math.radians(70))))
        self.assertAlmostEqual(r["k"], 0.34002, places=4)

    def test_ka_vs_lang_the(self):
        for args in ((30, 20, 10, 90), (30, 20, 10, 80), (35, 15, 0, 110), (28, 0, 15, 95)):
            self.assertAlmostEqual(ep.ka_coulomb(*args)["k"], _wedge(*args), places=5, msg=str(args))

    def test_ka_beta_lon_hon_phi(self):
        with self.assertRaises(ValueError):
            ep.ka_coulomb(25, beta=30)

    def test_kp_coulomb(self):
        # δ = β = 0: (1 + sin φ)/(1 − sin φ) = 3 với φ = 30
        r = ep.kp_coulomb(30)
        self.assertAlmostEqual(r["k"], 3.0)
        self.assertTrue(any("KHÔNG có công thức in" in w for w in r["canh_bao"]))
        for args in ((30, 10, 0, 90), (35, 15, 5, 90), (30, 10, 0, 100)):
            self.assertAlmostEqual(ep.kp_coulomb(*args)["k"], _wedge(*args, passive=True), places=4)
        self.assertTrue(any("φ_f/2" in w for w in ep.kp_coulomb(30, delta=20)["canh_bao"]))

    def test_kp_figure(self):
        # φ=30, δ/φ=−0,5 → R = 0,746; k_p(đường cong) = 6,0 → 4,476
        r = ep.kp_figure(6.0, phi=30, delta_ratio=-0.5)
        self.assertAlmostEqual(r["R"], 0.746)
        self.assertAlmostEqual(r["k"], 4.476)
        # nội suy song tuyến: φ=32,5, δ/φ=−0,45 → ((0,746+0,686)/2 + (0,674+0,603)/2)/2 = 0,67725
        r = ep.kp_figure(1.0, phi=32.5, delta_ratio=-0.45)
        self.assertAlmostEqual(r["k"], 0.67725)
        self.assertTrue(r["canh_bao"])
        # R nhập tay; ngoài bảng phải nhập tay
        self.assertAlmostEqual(ep.kp_figure(10.0, R=0.9)["k"], 9.0)
        with self.assertRaises(ValueError):
            ep.kp_figure(5.0, phi=30, delta_ratio=-0.9)

    def test_resolve(self):
        Ph, Pv = ep.resolve_inclined(100.0, delta=20, theta=90)
        self.assertAlmostEqual(Ph, 100 * math.cos(math.radians(20)))
        self.assertAlmostEqual(Pv, 100 * math.sin(math.radians(20)))


# ---------------------------------------------------------------------------
# Biểu đồ áp lực, chất thêm
# ---------------------------------------------------------------------------
class BieuDo(unittest.TestCase):
    def test_kho(self):
        # p(H) = (1/3)×2000×9,81×6000×10⁻⁹ = 0,03924 MPa; P = 0,5×0,03924×6000 = 117,72 N/mm; y = 2000
        r = ep.lateral_resultant(1 / 3, 2000, 6000)
        self.assertAlmostEqual(r["bieu_do"][-1][1], 0.03924)
        self.assertAlmostEqual(r["P"], 117.72)
        self.assertAlmostEqual(r["y"], 2000)
        self.assertAlmostEqual(r["M"], 117.72 * 2000)

    def test_nuoc_ngam(self):
        # Dw = 2000, ρsat = 2100: p(Dw) = 0,01308; p(H) = 0,01308 + (1/3)×1100×9,81×4000e-9 = 0,027468
        # u(H) = 1000×9,81×4000e-9 = 0,03924. Lực: 13,08 + 81,096 + 78,48 = 172,656 N/mm
        r = ep.lateral_resultant(1 / 3, 2000, 6000, Dw=2000, rho_sat=2100)
        P = {c["ten"]: c["P"] for c in r["thanh_phan"]}
        self.assertAlmostEqual(P["EH đất trên mực nước"], 13.08)
        self.assertAlmostEqual(P["EH đất dưới mực nước (ρ')"], 81.096)
        self.assertAlmostEqual(P["Áp lực nước (10.3)"], 78.48)
        self.assertAlmostEqual(r["P"], 172.656)
        # tay đòn: 13,08 tại 4000 + 2000/3; nước tại 4000/3
        y = {c["ten"]: c["y"] for c in r["thanh_phan"]}
        self.assertAlmostEqual(y["EH đất trên mực nước"], 4000 + 2000 / 3)
        self.assertAlmostEqual(y["Áp lực nước (10.3)"], 4000 / 3)
        self.assertAlmostEqual(r["bieu_do"][-1][3], 0.027468 + 0.03924)
        # Dw ≥ H → như đất khô
        self.assertAlmostEqual(ep.lateral_resultant(1 / 3, 2000, 6000, Dw=7000)["P"], 117.72)

    def test_es_ls(self):
        # ES q_s = 0,01 MPa: Δp = 0,01/3 → 20 N/mm tại 3000
        # LS mố H = 6000 → h_eq = 600: Δp = (1/3)×2000×9,81×600e-9 = 0,003924 → 23,544 N/mm
        heq = ep.heq_ls(6000)["heq"]
        self.assertEqual(heq, 600)
        r = ep.lateral_resultant(1 / 3, 2000, 6000, qs=0.01, heq=heq)
        P = {c["loai"]: c for c in r["thanh_phan"]}
        self.assertAlmostEqual(P["ES"]["P"], 20.0)
        self.assertAlmostEqual(P["ES"]["y"], 3000)
        self.assertAlmostEqual(P["LS"]["P"], 23.544)
        self.assertAlmostEqual(r["P"], 117.72 + 20 + 23.544)
        self.assertAlmostEqual(r["y"], (117.72 * 2000 + (20 + 23.544) * 3000) / r["P"])
        self.assertAlmostEqual(ep.surcharge_es(0.5, 0.01)["dp"], 0.005)
        self.assertAlmostEqual(ep.surcharge_ls(1 / 3, 2000, 600)["dp"], 0.003924)

    def test_bi_dong_dat_dinh(self):
        # pt 27: + 2c√kp = 2×0,01×√4 = 0,04 MPa trên H = 2000 → 80 N/mm tại 1000
        r = ep.lateral_resultant(4.0, 1800, 2000, c=0.01)
        c = [x for x in r["thanh_phan"] if "2c" in x["ten"]][0]
        self.assertAlmostEqual(c["P"], 80.0)
        self.assertAlmostEqual(c["y"], 1000)

    def test_heq(self):
        self.assertAlmostEqual(ep.heq_ls(2250)["heq"], 1050)                       # (1200+900)/2
        self.assertAlmostEqual(ep.heq_ls(4500)["heq"], 750)
        self.assertAlmostEqual(ep.heq_ls(9000)["heq"], 600)                        # ≥ 6000
        r = ep.heq_ls(1000)
        self.assertAlmostEqual(r["heq"], 1200)
        self.assertTrue(any("< 1500" in w for w in r["canh_bao"]))
        self.assertAlmostEqual(ep.heq_ls(2250, "parallel", 0)["heq"], 1275)        # (1500+1050)/2
        self.assertAlmostEqual(ep.heq_ls(2250, "parallel", 150)["heq"], 937.5)     # (1275+600)/2
        self.assertAlmostEqual(ep.heq_ls(1500, "parallel", 500)["heq"], 600)

    def test_chat_long_tuong_duong(self):
        # γeq = 480, H = 6000: P_h = 0,5×480×9,81×36e6×1e-9 = 84,7584 N/mm; β = 25 → P_v = P_h·tan25
        self.assertEqual(ep.gamma_eq_table("dense", "level", "active"), 480)
        self.assertEqual(ep.gamma_eq_table("loose", "slope25", "at-rest"), 1040)
        r = ep.equivalent_fluid(480, 6000, beta=25)
        self.assertAlmostEqual(r["P_h"], 84.7584)
        self.assertAlmostEqual(r["P_v"], 84.7584 * math.tan(math.radians(25)))
        self.assertAlmostEqual(r["y"], 2000)
        with self.assertRaises(ValueError):
            ep.equivalent_fluid(400, 3000)
        self.assertTrue(any("6000" in w for w in ep.equivalent_fluid(480, 7000, from_table=True)["canh_bao"]))


# ---------------------------------------------------------------------------
# AEP, động đất MSE
# ---------------------------------------------------------------------------
class AepDongDat(unittest.TestCase):
    def test_aep_1_tang(self):
        # pt 31: pa = (1/3)×1900×9,81×9000e-9 = 0,055917 MPa; tổng = (2/3)·pa·H = 335,502 N/mm
        r = ep.aep_cohesionless(1 / 3, 1900, 9000, 3000)
        self.assertAlmostEqual(r["pa"], 1 / 3 * 1900 * G * 9000e-9)
        self.assertAlmostEqual(r["P"], 2 / 3 * r["pa"] * 9000)

    def test_aep_nhieu_tang(self):
        # pt 32: mẫu 1,5×9000 − 0,5×2000 − 0,5×1500 = 11750; tổng = (2/3)·k_a·γ·g·H²·1e-9
        r = ep.aep_cohesionless(0.3, 1900, 9000, 2000, Hn1=1500)
        self.assertAlmostEqual(r["pa"], 0.3 * 1900 * G * 9000 ** 2 * 1e-9 / 11750)
        self.assertAlmostEqual(r["P"], 2 / 3 * 0.3 * 1900 * G * 9000 ** 2 * 1e-9)

    def test_mse_bang(self):
        # A = 0,2: A_m = 1,25×0,2 = 0,25; P_AE = 0,375×0,25×9,81×2000×6000²e-9 = 66,2175
        # P_IR = 0,5×… = 88,29 N/mm; P_AE tại 0,6H = 3600; P_IR tại H/2
        r = ep.mse_seismic(0.2, 2000, 6000)
        self.assertAlmostEqual(r["A_m"], 0.25)
        self.assertAlmostEqual(r["P_AE"], 66.2175)
        self.assertAlmostEqual(r["P_IR"], 88.29)
        self.assertAlmostEqual(r["y_AE"], 3600)
        self.assertAlmostEqual(r["y_IR"], 3000)
        self.assertTrue(any("0,29" in w for w in ep.mse_seismic(0.3, 2000, 6000)["canh_bao"]))

    def test_mse_doc(self):
        # β = 20°: t = 0,36397; H₂ = 6000 + 3000t/(1 − 0,5t) = 7334,98
        r = ep.mse_seismic(0.2, 2000, 6000, beta=20)
        t = math.tan(math.radians(20))
        H2 = 6000 + 0.5 * 6000 * t / (1 - 0.5 * t)
        self.assertAlmostEqual(r["H2"], H2)
        Pir = 0.5 * 0.25 * G * 2000 * H2 * 6000e-9
        Pis = 0.125 * 0.25 * G * 2000 * H2 ** 2 * t * 1e-9
        self.assertAlmostEqual(r["P_IR"], Pir + Pis)
        self.assertIsNone(r["P_AE"])
        # khối gia tải tam giác cao 0,5H₂·tanβ = H₂ − H (pt 21 nhất quán)
        self.assertAlmostEqual(0.5 * H2 * t, H2 - 6000)


# ---------------------------------------------------------------------------
# Mononobe–Okabe — NGOÀI BẢN IN (công thức gốc; bản in chỉ nêu tên, Phần 11 Điều 6.5 tr.23)
# ---------------------------------------------------------------------------
class MononobeOkabe(unittest.TestCase):
    def test_trung_coulomb_khi_kh_0(self):
        for args in ((30, 0, 0, 90), (30, 20, 10, 90), (30, 20, 10, 80), (35, 15, 0, 110), (28, 0, 15, 95)):
            self.assertAlmostEqual(ep.kae_mononobe_okabe(*args)["k"], ep.ka_coulomb(*args)["k"], places=12,
                                   msg=str(args))
        for args in ((30, 0, 0, 90), (30, 10, 0, 90), (35, 15, 5, 90), (30, 10, 0, 100)):
            self.assertAlmostEqual(ep.kpe_mononobe_okabe(*args)["k"], ep.kp_coulomb(*args)["k"], places=10,
                                   msg=str(args))

    def test_vi_du_tay_delta_0(self):
        # φ=30, δ=β=0, lưng đứng, kh=0,2, kv=0: θ_MO = arctan 0,2 = 11,3099°
        # cos²(18,6901) = 0,94726² = 0,89730; cosθ_MO = 0,98058
        # √(sin30·sin18,6901/cos11,3099) = √(0,5×0,32049/0,98058) = √0,163419 = 0,40425
        # k_AE = 0,89730/[0,98058×0,98058×1,40425²] = 0,89730/1,89608 = 0,47324
        r = ep.kae_mononobe_okabe(30, kh=0.2)
        self.assertAlmostEqual(r["theta_MO"], 11.30993, places=4)
        self.assertAlmostEqual(r["k"], 0.47324, places=4)
        self.assertEqual(r["omega"], 0.0)

    def test_vi_du_tay_delta_15(self):
        # δ=15: cos(δ+θ_MO) = cos26,3099 = 0,89640; √(sin45·sin18,6901/0,89640) = √0,25281 = 0,50280
        # k_AE = 0,89730/[0,98058×0,89640×1,50280²] = 0,89730/1,98510 = 0,45202
        self.assertAlmostEqual(ep.kae_mononobe_okabe(30, delta=15, kh=0.2)["k"], 0.45202, places=4)

    def test_dong_nhat_thuc_xoay_trong_luc(self):
        # Kiểm độc lập: M-O = Coulomb với hệ trục xoay θ_MO (β → β+θ_MO, ω → ω+θ_MO), nhân
        # cos²(ω+θ_MO)/(cosθ_MO·cos²ω); θ Coulomb = 90 − (ω + θ_MO). Coulomb pt 25 đã kiểm bằng lăng thể.
        c = lambda a: math.cos(math.radians(a))
        for phi, d, b, th, kh, kv in ((30, 0, 0, 90, 0.2, 0), (35, 17.5, 5, 90, 0.15, 0.05), (32, 10, 0, 95, 0.1, -0.05)):
            t = math.degrees(math.atan(kh / (1 - kv)))
            om = 90 - th
            ref = ep.ka_coulomb(phi, d, b + t, 90 - (om + t))["k"] * c(om + t) ** 2 / (c(t) * c(om) ** 2)
            self.assertAlmostEqual(ep.kae_mononobe_okabe(phi, d, b, th, kh, kv)["k"], ref, places=10)

    def test_lang_the_so(self):
        # Lăng thể giả tĩnh tính số (_wedge) với trọng lực xoay θ_MO: k_AE·cosθ_MO/… ↔ Coulomb xoay
        t = math.degrees(math.atan(0.2))
        k_w = _wedge(30, 0, t, 90 - t) * math.cos(math.radians(t)) ** 2 / math.cos(math.radians(t))
        self.assertAlmostEqual(ep.kae_mononobe_okabe(30, kh=0.2)["k"], k_w, places=4)

    def test_loi_can_am(self):
        # φ=30, β=20, kh=0,2: φ − θ_MO − β = 30 − 11,31 − 20 < 0
        with self.assertRaises(ValueError):
            ep.kae_mononobe_okabe(30, beta=20, kh=0.2)
        with self.assertRaises(ValueError):
            ep.kae_mononobe_okabe(30, kh=0.7)        # θ_MO = 35° > φ
        with self.assertRaises(ValueError):
            ep.kae_mononobe_okabe(30, kh=0.1, kv=1.0)

    def test_canh_bao_va_nhan(self):
        for r in (ep.kae_mononobe_okabe(30, kh=0.2), ep.kpe_mononobe_okabe(30, kh=0.2),
                  ep.pae_mononobe_okabe(30, 2000, 6000, 0.2)):
            self.assertTrue(any("không có trong bản in TCVN 11823:2017" in w and "Điều 6.5" in w
                                and "kỹ sư kiểm chứng" in w for w in r["canh_bao"]))
            self.assertTrue(any(s["nhan"].startswith("M-O (ngoài bản in)") for s in r["buoc"]))
            self.assertFalse(any(s["nhan"].startswith("pt") and "M-O" in s["noi_dung"] for s in r["buoc"]))

    def test_kh_tang_kae_tang(self):
        ks = [ep.kae_mononobe_okabe(30, kh=x)["k"] for x in (0, 0.1, 0.2, 0.3)]
        self.assertEqual(ks, sorted(ks))
        kp = [ep.kpe_mononobe_okabe(30, kh=x)["k"] for x in (0, 0.1, 0.2)]
        self.assertEqual(kp, sorted(kp, reverse=True))

    def test_pae_tach_dpae(self):
        # ρ = 19000/9,81 kg/m³ (γ = 19 kN/m³), H = 6 m, φ = 30, kh = 0,2:
        # P_A = 0,5×(1/3)×19×36 = 114,0 kN/m; P_AE = 0,5×0,47326×19×36 = 161,86 kN/m; ΔP_AE = 47,86
        # y = (114×2 + 47,86×3,6)/161,86 = 2,473 m
        r = ep.pae_mononobe_okabe(30, 19000 / G, 6000, 0.2)
        self.assertAlmostEqual(r["P_A"], 114.0, places=6)
        self.assertAlmostEqual(r["P_AE"], 0.5 * r["k_AE"] * 19 * 36, places=6)
        self.assertAlmostEqual(r["P_AE"], 161.86, places=1)
        self.assertAlmostEqual(r["dP_AE"], r["P_AE"] - 114.0, places=9)
        self.assertAlmostEqual(r["y"], (114 * 2000 + r["dP_AE"] * 3600) / r["P_AE"], places=6)
        self.assertAlmostEqual(r["P_h"], r["P_AE"], places=9)
        self.assertTrue(any("0,6H" in w and "GIẢ THIẾT" in w for w in r["canh_bao"]))
        # k_v: P_AE nhân (1 − k_v)
        r2 = ep.pae_mononobe_okabe(30, 19000 / G, 6000, 0.2, kv=0.1)
        k2 = ep.kae_mononobe_okabe(30, kh=0.2, kv=0.1)["k"]
        self.assertAlmostEqual(r2["P_AE"], 0.5 * k2 * 19 * 36 * 0.9, places=6)


if __name__ == "__main__":
    unittest.main()
