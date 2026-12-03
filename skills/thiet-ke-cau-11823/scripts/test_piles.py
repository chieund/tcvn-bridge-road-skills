"""Test piles.py — sức kháng cọc đóng / cọc khoan nhồi / nhóm cọc, TCVN 11823-10:2017.

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_piles.py
Đơn vị: N, mm, MPa; γ' nhập kN/m³ (× 1e-6 -> N/mm³).
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
REF = HERE.parent / "references"
sys.path.insert(0, str(HERE))
import piles as p  # noqa: E402

PI = math.pi


def layer(**kw):
    return kw


class CocDongDatDinh(unittest.TestCase):
    """Cọc vuông 400 mm: chu vi 1600 mm, Ap = 160 000 mm²."""

    def test_alpha_va_mui_9su(self):
        # Lớp 1: h 10 000, Su 0,05, α 0,9 -> qs = 0,045; As = 1600×10 000 = 1,6e7; Rs = 720 000 N
        # Lớp 2: h 5 000, Su 0,10, α 0,6 -> qs = 0,060; As = 8e6; Rs = 480 000 N
        # Mũi: qp = 9×0,10 = 0,9 MPa (pt 65); Rp = 0,9×160 000 = 144 000 N
        # Rn = 1 344 000; φ = 0,35 (α, Bảng 9) -> RR = 470 400 N; nhổ φup = 0,25 -> 300 000 N
        r = p.driven_pile([layer(h=10000, type="dinh", method="alpha", su=0.05, alpha=0.9, g=8),
                           layer(h=5000, type="dinh", method="alpha", su=0.10, alpha=0.6, g=8)],
                          D=400, shape="vuong")
        self.assertAlmostEqual(r["layers"][0]["Rs"], 720000)
        self.assertAlmostEqual(r["Rs"], 1.2e6)
        self.assertAlmostEqual(r["qp"], 0.9)
        self.assertAlmostEqual(r["Rn"], 1.344e6)
        self.assertAlmostEqual(r["RR"], 470400)
        self.assertAlmostEqual(r["RR_uplift"], 300000)
        self.assertEqual(r["phi_tip"], 0.35)
        refs = " ".join(s["ref"] for s in r["steps"])
        for tag in ("pt 62, tr.77", "pt 65, tr.80", "pt 58–59, tr.76"):
            self.assertIn(tag, refs)

    def test_beta_lambda(self):
        # h 10 000, γ' 10 kN/m³ -> σ'v giữa lớp = 10e-6×5000 = 0,05 MPa
        # β: qs = 0,3×0,05 = 0,015 (pt 63); λ: qs = 0,2×(0,05 + 2×0,04) = 0,026 (pt 64)
        rb = p.driven_pile([layer(h=10000, type="dinh", method="beta", beta=0.3, su=0.04, g=10)], 400, "vuong")
        rl = p.driven_pile([layer(h=10000, type="dinh", method="lambda", lam=0.2, su=0.04, g=10)], 400, "vuong")
        self.assertAlmostEqual(rb["layers"][0]["sv_mid"], 0.05)
        self.assertAlmostEqual(rb["layers"][0]["qs"], 0.015)
        self.assertAlmostEqual(rl["layers"][0]["qs"], 0.026)
        self.assertEqual(rb["layers"][0]["phi"], 0.25)
        self.assertEqual(rl["layers"][0]["phi"], 0.40)
        self.assertEqual(rb["phi_tip"], 0.25)          # mũi 9Su theo φ của phương pháp lớp mũi

    def test_skip_layer(self):
        r = p.driven_pile([layer(h=3000, type="dinh", method="alpha", su=0.02, alpha=1.0, g=8, skip=True),
                           layer(h=5000, type="dinh", method="alpha", su=0.10, alpha=0.6, g=8)], 400, "vuong")
        self.assertEqual(r["layers"][0]["Rs"], 0.0)
        self.assertAlmostEqual(r["Rs"], 480000)


class CocDongDatRoi(unittest.TestCase):
    def test_spt(self):
        # Cọc tròn D 500: chu vi = 500π = 1570,80; Ap = 196 349,5
        # qs = 0,0019×20 = 0,038 (pt 69); Rs = 0,038×1570,80×12 000 = 716 283 N
        # q0 = 0,038×20×12 000/500 = 18,24 MPa; qL = 0,4×20 = 8 -> qp = 8 (pt 68, xem LOI-IN)
        # RR = 0,30×Rn (Bảng 9, SPT)
        r = p.driven_pile([layer(h=12000, type="roi", method="spt", N160=20, soil="cat", g=9)], 500)
        Rs = 0.038 * 500 * PI * 12000
        Rp = 8.0 * PI * 500 ** 2 / 4
        self.assertAlmostEqual(r["Rs"], Rs, places=3)
        self.assertAlmostEqual(r["qp"], 8.0)
        self.assertAlmostEqual(r["RR"], 0.30 * (Rs + Rp), places=3)
        self.assertAlmostEqual(r["RR_uplift"], 0.25 * Rs, places=3)
        self.assertTrue(any("Bảng 9 tr.34" in w for w in r["warnings"]))
        self.assertTrue(any("pt 68" in w for w in r["warnings"]))

    def test_spt_khong_chiem_cho(self):
        # pt 70: qs = 0,00096×20 = 0,0192
        r = p.driven_pile([layer(h=12000, type="roi", method="spt", N160=20, g=9)], 500, displacement=False)
        self.assertAlmostEqual(r["layers"][0]["qs"], 0.0192)

    def test_spt_cat_tran_qL(self):
        # D 100, Db 10 000: 0,038×20×100 = 76 > qL cát = 0,4×20 = 8; cát bột qL = 0,3×20 = 6
        r = p.driven_pile([layer(h=10000, type="roi", method="spt", N160=20, soil="cat", g=9)], 100)
        self.assertAlmostEqual(r["qp"], 8.0)
        r = p.driven_pile([layer(h=10000, type="roi", method="spt", N160=20, soil="cat_bot", g=9)], 100)
        self.assertAlmostEqual(r["qp"], 6.0)
        # q0 < qL: D 1000, Db 5000 -> 0,038×20×5 = 3,8 < 8
        r = p.driven_pile([layer(h=5000, type="roi", method="spt", N160=20, soil="cat", g=9)], 1000)
        self.assertAlmostEqual(r["qp"], 3.8)

    def test_nordlund(self):
        # σ'v giữa = 0,05; qs = 1,5×0,9×0,05×sin25°/cos0 = 0,028527 (pt 66)
        # σ'v chân = 0,10 ≤ 0,15; qp = 0,7×50×0,10 = 3,5 ≤ qL 10 (pt 67)
        r = p.driven_pile([layer(h=10000, type="roi", method="nordlund", Kd=1.5, CF=0.9, delta=25, g=10)], 400,
                          "vuong", tip=dict(alpha_t=0.7, Nq=50, qL=10))
        self.assertAlmostEqual(r["layers"][0]["qs"], 0.0675 * math.sin(math.radians(25)))
        self.assertAlmostEqual(r["qp"], 3.5)
        self.assertEqual(r["phi_tip"], 0.45)

    def test_nordlund_tran_sigma_015(self):
        # σ'v chân = 0,20 > 0,15 -> 0,15: qp = 0,7×50×0,15 = 5,25; qL 4 khống chế -> 4
        lay = [layer(h=20000, type="roi", method="nordlund", Kd=1.5, CF=0.9, delta=25, g=10)]
        self.assertAlmostEqual(p.driven_pile(lay, 400, "vuong", tip=dict(alpha_t=0.7, Nq=50, qL=10))["qp"], 5.25)
        self.assertAlmostEqual(p.driven_pile(lay, 400, "vuong", tip=dict(alpha_t=0.7, Nq=50, qL=4))["qp"], 4.0)

    def test_cpt(self):
        # Cọc vuông 400; 8D = 3200 mm. Lớp 1 (0–2000) fs 0,05; lớp 2 (2000–10 000) fs 0,10 tách tại 3200.
        # pt 72: 0–2000: 0,05×(1000/3200)×1600×2000 = 50 000
        #        2000–3200: 0,10×(2600/3200)×1600×1200 = 156 000
        #        3200–10 000: 0,10×1600×6800 = 1 088 000; Σ = 1 294 000; ×Ks,c 0,9 = 1 164 600
        # pt 71: qp = (8 + 6)/2 = 7; Rp = 1 120 000; RR = 0,50×2 284 600 = 1 142 300
        r = p.driven_pile([layer(h=2000, type="roi", method="cpt", fs=0.05, g=9),
                           layer(h=8000, type="roi", method="cpt", fs=0.10, g=9)], 400, "vuong",
                          tip=dict(qc1=8, qc2=6), K_sc=0.9)
        self.assertEqual(len(r["layers"]), 3)
        self.assertAlmostEqual(r["Rs"], 1164600)
        self.assertAlmostEqual(r["RR"], 1142300)
        with self.assertRaises(ValueError):
            p.driven_pile([layer(h=2000, type="roi", method="cpt", fs=0.05, g=9)], 400, "vuong",
                          tip=dict(qc1=8, qc2=6))

    def test_canh_bao_sai_loai_dat(self):
        r = p.driven_pile([layer(h=5000, type="dinh", method="spt", N160=10, g=9),
                           layer(h=5000, type="roi", method="spt", N160=20, g=9)], 400, "vuong")
        self.assertTrue(any("chỉ cho đất rời" in w for w in r["warnings"]))


class CocKhoan(unittest.TestCase):
    D = 1000.0
    PER = PI * 1000
    AP = PI * 1000 ** 2 / 4

    def test_dat_dinh(self):
        # L1 (0–3000) Su 0,05: Su/Pa = 0,495 ≤ 1,5 -> α 0,55 (pt 86); bỏ 1500 mm đầu -> dài 1500
        #     Rs = 0,55×0,05×π1000×1500 = 129 590,7 N
        # L2 (3000–20 000) Su 0,20: Su/Pa = 1,9802 -> α = 0,55 − 0,1×0,4802 = 0,50198 (pt 87)
        # Mũi: Nc = 6(1 + 0,2×20) = 30 -> 9; qp = 9×0,2 = 1,8 ≤ 4 (pt 88–89)
        # RR = 0,45 Rs + 0,40 Rp (Bảng 10)
        r = p.drilled_shaft([layer(h=3000, type="dinh", su=0.05, g=8),
                             layer(h=17000, type="dinh", su=0.20, g=8)], self.D)
        a2 = 0.55 - 0.1 * (0.2 / 0.101 - 1.5)
        Rs1 = 0.55 * 0.05 * self.PER * 1500
        Rs2 = a2 * 0.2 * self.PER * 17000
        self.assertAlmostEqual(r["layers"][0]["Rs"], Rs1, places=3)
        self.assertAlmostEqual(r["layers"][1]["Rs"], Rs2, places=3)
        self.assertAlmostEqual(r["qp"], 1.8)
        self.assertAlmostEqual(r["RR"], 0.45 * (Rs1 + Rs2) + 0.40 * 1.8 * self.AP, places=3)
        self.assertAlmostEqual(r["RR_uplift"], 0.35 * (Rs1 + Rs2), places=3)
        self.assertTrue(any("Bảng 12" in w for w in r["warnings"]))

    def test_dat_dinh_gioi_han(self):
        lay = [layer(h=10000, type="dinh", su=0.05, g=8)]
        # Su < 0,024 trong 2D dưới đáy -> Nc = 9×0,67 = 6,03; qp = 6,03×0,02 = 0,1206
        self.assertAlmostEqual(p.drilled_shaft(lay, self.D, tip=dict(su=0.02))["qp"], 6.03 * 0.02)
        # Nc = 6(1 + 0,2×10) = 18 -> 9; 9×0,5 = 4,5 -> trần 4,0 MPa
        self.assertAlmostEqual(p.drilled_shaft(lay, self.D, tip=dict(su=0.5))["qp"], 4.0)
        # Nông: Z/D = 2 -> Nc = 6×1,4 = 8,4
        self.assertAlmostEqual(p.drilled_shaft([layer(h=2000, type="dinh", su=0.05, g=8)], self.D)["qp"],
                               8.4 * 0.05)
        with self.assertRaises(ValueError):          # Su/Pa = 2,97 > 2,5
            p.drilled_alpha(0.3)
        self.assertAlmostEqual(p.drilled_alpha(0.2525), 0.45)   # Su/Pa = 2,5 -> 0,45

    def test_dat_roi(self):
        # σ'v giữa = 10e-6×5000 = 0,05; φ'f = 27,5 + 9,2·log25 = 40,361° (pt 92)
        # σ'p = 0,47×20^0,6×0,101 = 0,28644 (pt 93, m = 0,6)
        # β = (1 − sinφ)(σ'p/σ'v)^sinφ·tanφ ≈ 0,9281 (pt 91); qs = β×0,05 (pt 90)
        # Mũi: qp = 0,057×30 = 1,71 (pt 95)
        r = p.drilled_shaft([layer(h=10000, type="roi", g=10, N60=20, N160=25, soil="cat")], self.D,
                            tip=dict(N60=30))
        pf = 27.5 + 9.2 * math.log10(25)
        sp = 0.47 * 20 ** 0.6 * 0.101
        s = math.sin(math.radians(pf))
        beta = (1 - s) * (sp / 0.05) ** s * math.tan(math.radians(pf))
        self.assertAlmostEqual(beta, 0.928, places=3)
        self.assertAlmostEqual(r["layers"][0]["qs"], beta * 0.05)
        self.assertAlmostEqual(r["qp"], 1.71)
        self.assertAlmostEqual(r["RR"], 0.55 * beta * 0.05 * self.PER * 10000 + 0.50 * 1.71 * self.AP, places=2)

    def test_dat_roi_gioi_han(self):
        lay = [layer(h=10000, type="roi", g=10, N60=60, N160=40, soil="cat")]
        r = p.drilled_shaft(lay, self.D)
        self.assertAlmostEqual(r["qp"], 3.0)                       # 0,057×60 = 3,42 -> 3,0
        self.assertTrue(any("N60 < 50" in w for w in r["warnings"]))
        # Sỏi pt 94 (⚠ hiểu σ'p): σ'p = 0,15×20×0,101 = 0,303
        self.assertAlmostEqual(p.sigma_p_from_N60(20, "soi"), 0.303)
        self.assertAlmostEqual(p.sigma_p_from_N60(20, "cat_bot"), 0.47 * 20 ** 0.8 * 0.101)
        r = p.drilled_shaft([layer(h=10000, type="roi", g=10, N60=20, N160=25, soil="soi")], self.D)
        self.assertTrue(any("pt 94" in w for w in r["warnings"]))

    def test_da(self):
        # 2 m sét Su 0,1 (bỏ hết vì nằm trong 1500 đầu? -> bỏ 1500, còn 500), rồi ngàm đá 3000 mm qu 10:
        # pt 96: qs = 0,101×√(10/0,101) = 1,00499 MPa; pt 98: qp = 2,5×10 = 25 MPa (ngàm 3000 > 1,5B)
        r = p.drilled_shaft([layer(h=2000, type="dinh", su=0.1, g=8),
                             layer(h=3000, type="da", qu=10, g=12)], self.D, fc=30)
        qs = 0.101 * math.sqrt(10 / 0.101)
        self.assertAlmostEqual(r["layers"][1]["qs"], qs)
        self.assertAlmostEqual(r["layers"][0]["As"], self.PER * 500)
        self.assertAlmostEqual(r["qp"], 25.0)
        self.assertAlmostEqual(r["phi_tip"], 0.50)
        self.assertAlmostEqual(r["layers"][1]["phi"], 0.55)
        self.assertFalse(any("1,5B" in w for w in r["warnings"]))
        # qu 50 > f'c 30 -> lấy 30 cho pt 96
        r = p.drilled_shaft([layer(h=3000, type="da", qu=50, g=12)], self.D, fc=30)
        self.assertAlmostEqual(r["layers"][0]["qs"], 0.101 * math.sqrt(30 / 0.101))
        # ngàm ngắn -> cảnh báo
        r = p.drilled_shaft([layer(h=1000, type="da", qu=10, g=12)], self.D)
        self.assertTrue(any("1,5B" in w for w in r["warnings"]))

    def test_da_nut_vo_va_hoek_brown(self):
        # pt 97: RQD 70 khép kín -> αE 0,85; qs = 0,101×0,65×0,85×√(10/0,101)
        r = p.drilled_shaft([layer(h=3000, type="da", qu=10, g=12, side="nut_vo", RQD=70)], self.D)
        self.assertAlmostEqual(r["layers"][0]["qs"], 0.101 * 0.65 * 0.85 * math.sqrt(10 / 0.101))
        self.assertAlmostEqual(p.alpha_E(60, "kin"), 0.725)        # nội suy 50–70
        self.assertEqual(p.alpha_E(30, "ho"), 0.50)
        with self.assertRaises(ValueError):
            p.alpha_E(10)
        # pt 99–100: qu 20, mb 1, s 0,001, a 0,5; σ'vb = 12e-6×3000 = 0,036
        # A = 0,036 + 20×(0,036/20)^0,5 = 0,036 + 0,84853 = 0,88453
        # qp = A + 20×(A/20 + 0,001)^0,5 = 0,88453 + 20×0,21268 = 5,1381 ≤ 2,5×20 = 50
        r = p.drilled_shaft([layer(h=3000, type="da", qu=20, g=12)], self.D,
                            tip=dict(method="nut", mb=1.0, s=0.001, a=0.5))
        A = 0.036 + 20 * (0.036 / 20) ** 0.5
        self.assertAlmostEqual(r["qp"], A + 20 * (A / 20 + 0.001) ** 0.5)
        # trần pt 98: mb lớn -> cắt ở 2,5·qu
        r = p.drilled_shaft([layer(h=3000, type="da", qu=20, g=12)], self.D,
                            tip=dict(method="nut", mb=1000.0, s=1.0, a=0.5))
        self.assertAlmostEqual(r["qp"], 50.0)

    def test_mot_coc_giam_20(self):
        lay = [layer(h=10000, type="dinh", su=0.05, g=8)]
        r1 = p.drilled_shaft(lay, self.D)
        r2 = p.drilled_shaft(lay, self.D, single_shaft=True)
        self.assertAlmostEqual(r2["RR"], 0.8 * r1["RR"])
        self.assertAlmostEqual(r2["phi_tip"], 0.32)


class NhomCoc(unittest.TestCase):
    def test_eta_set(self):
        # 7.3.9: 0,65 tại 2,5D, 1,0 tại 6D; 4,25D -> 0,65 + 0,35×1,75/3,5 = 0,825
        self.assertAlmostEqual(p.eta_clay(4.25), 0.825)
        self.assertEqual(p.eta_clay(2.5), 0.65)
        self.assertEqual(p.eta_clay(8.0), 1.0)
        self.assertEqual(p.eta_clay(3.0, cap_firm=True), 1.0)
        self.assertEqual(p.eta_clay(3.0, surface_soft=False), 1.0)
        with self.assertRaises(ValueError):
            p.eta_clay(2.0)

    def test_bang23(self):
        self.assertAlmostEqual(p.eta_drilled_sand(2.75, "nhieu_hang"), 0.735)
        self.assertAlmostEqual(p.eta_drilled_sand(3.5, "nhieu_hang"), 0.9)
        self.assertAlmostEqual(p.eta_drilled_sand(2.5, "mot_hang"), 0.95)
        self.assertEqual(p.eta_drilled_sand(5, "mot_hang"), 1.0)
        self.assertEqual(p.eta_drilled_sand(2.0, "nhieu_hang", special=True), 1.0)
        with self.assertRaises(ValueError):
            p.eta_drilled_sand(2.2, "nhieu_hang")

    def test_group_compression(self):
        # 9 cọc, Rn1 = 1000 kN, RR1 = 350 kN, sét, 3D, bệ không chắc, đất mặt yếu: η = 0,65 + 0,35×0,5/3,5 = 0,7
        # Σ = 9×0,7×1e6 = 6,3e6; khối 5e6 < 6,3e6 -> khối khống chế, RR = 0,60×5e6 = 3e6
        r = p.group_compression(9, 1e6, 3.5e5, "dinh", 3.0, R_block=5e6)
        self.assertAlmostEqual(r["eta"], 0.7)
        self.assertAlmostEqual(r["Rn_sum"], 6.3e6)
        self.assertEqual(r["governs"], "khoi")
        self.assertAlmostEqual(r["RR"], 3e6)
        r = p.group_compression(9, 1e6, 3.5e5, "dinh", 3.0, kind="drilled", R_block=5e6)
        self.assertAlmostEqual(r["RR"], 0.55 * 5e6)
        r = p.group_compression(4, 1e6, 3e5, "roi", 2.5)
        self.assertAlmostEqual(r["RR"], 1.2e6)

    def test_group_uplift(self):
        # pt 75: (2×3000×15 000 + 2×4000×15 000)×0,05 + 2e6 = 1,05e7 + 2e6 = 1,25e7 N
        r = p.group_uplift(6, 3e6, 0.25, soil="dinh", X=3000, Y=4000, Z=15000, su=0.05, Wg=2e6)
        self.assertAlmostEqual(r["Rn_block"], 1.25e7)
        self.assertEqual(r["governs"], "khoi")                    # 1,25e7 < 1,8e7
        self.assertAlmostEqual(r["RR"], 0.50 * 1.25e7)
        r = p.group_uplift(4, 3e6, 0.35, kind="drilled", soil="dinh", X=3000, Y=4000, Z=15000, su=0.05, Wg=2e6)
        self.assertEqual(r["governs"], "coc_don")                 # 1,2e7 < 1,25e7
        self.assertAlmostEqual(r["RR"], 0.35 * 1.2e7)


class Khac(unittest.TestCase):
    def test_parse_layer(self):
        d = p.parse_layer("h=5000 type=dinh method=alpha su=0.05 g=8 alpha=0.9 skip=false")
        self.assertEqual(d, dict(h=5000.0, type="dinh", method="alpha", su=0.05, g=8.0, alpha=0.9, skip=False))
        with self.assertRaises(ValueError):
            p.parse_layer("type=dinh")

    def test_report(self):
        r = p.driven_pile([layer(h=12000, type="roi", method="spt", N160=20, g=9)], 500)
        txt = p.format_report(r)
        self.assertIn("[pt 69, tr.87]", txt)
        self.assertIn("Cảnh báo:", txt)


def _num(s):
    return float(s.replace(",", "."))


class KhopReference(unittest.TestCase):
    """Hằng số trong piles.py phải khớp chuỗi trong reference (chép từ ảnh trang in)."""

    @classmethod
    def setUpClass(cls):
        cls.nm = (REF / "phan-10-nen-mong.md").read_text(encoding="utf-8")
        cls.coc = (REF / "phan-10-coc.md").read_text(encoding="utf-8")

    def _row(self, section, key):
        lines = [ln for ln in section.splitlines() if ln.startswith("|") and key in ln]
        self.assertEqual(len(lines), 1, f"'{key}': {lines}")
        return _num(re.findall(r"\*\*(\d+,\d+)\*\*", lines[0])[-1])

    def test_bang9(self):
        sec = self.nm.split("### A.2")[1].split("### A.3")[0]
        stat = sec.split("Sức kháng nhổ cọc đơn φup")[0]
        up = "| Sức kháng nhổ cọc đơn φup" + sec.split("Sức kháng nhổ cọc đơn φup")[1].split("Sức kháng nhổ nhóm")[0]
        for k, key in (("alpha", "α (Tomlinson"), ("beta", "β (Esrig"), ("lambda", "λ (Vijayvergiya"),
                       ("nordlund", "Nordlund/Thurman"), ("spt", "SPT (Meyerhof)"), ("cpt", "CPT (Schmertmann)"),
                       ("rock", "Mũi tựa trên đá")):
            self.assertEqual(p.PHI_DRIVEN[k], self._row(stat, key), k)
        for k, key in (("nordlund", "φup | Nordlund |"), ("alpha", "| α |"), ("beta", "| β |"), ("lambda", "| λ |"),
                       ("spt", "| SPT |"), ("cpt", "| CPT |"), ("static_test", "Thử tải tĩnh"),
                       ("dynamic_test", "tương hợp tín hiệu")):
            self.assertEqual(p.PHI_DRIVEN_UPLIFT[k], self._row(up, key), k)
        self.assertEqual(p.PHI_DRIVEN_BLOCK, self._row(sec, "φb1"))
        self.assertEqual(p.PHI_DRIVEN_UPLIFT_GROUP, self._row(sec, "φug"))
        self.assertIn("Nordlund 0,45, SPT 0,30, CPT 0,50, đá 0,45", sec)   # cách hiểu ⚠ lệch dòng

    def test_bang10(self):
        sec = self.nm.split("### A.3")[1].split("### A.4")[0]
        for k, key in (("side_clay", "Thành bên, đất sét"), ("tip_clay", "Chân cọc, đất sét"),
                       ("side_sand", "Thành bên, cát"), ("tip_sand", "Chân cọc, cát"),
                       ("side_igm", "Thành bên, đá biến tính"), ("tip_igm", "Chân cọc, IGM"),
                       ("side_rock", "Kulhawy et al. (2005) / Brown et al. (2010) | **0,55"),
                       ("side_rock_ck", "Carter & Kulhawy"), ("tip_rock", "Chân cọc trong đá"),
                       ("block_clay", "φb1"), ("up_clay", "Sét — α"), ("up_sand", "Cát — β"),
                       ("up_rock", "| | Đá — Kulhawy"), ("up_group", "φuq"),
                       ("load_test", "φload"), ("uplift_load_test", "φupload")):
            self.assertEqual(p.PHI_DRILLED[k], self._row(sec, key), k)
        self.assertIn("giảm hệ số Bảng 10 đi **20%**", sec)
        self.assertAlmostEqual(p.SINGLE_SHAFT_FACTOR, 0.80)

    def test_bang22_23(self):
        sec = self.coc.split("Bảng 22")[1].split("**Chân cọc:**")[0]
        rows = re.findall(r"^\s*\| (\d+) \| (\d,\d+) \| (\d,\d+) \|$", sec, re.M)
        self.assertEqual({int(a): (_num(b), _num(c)) for a, b, c in rows}, p.ALPHA_E)
        sec = self.coc.split("**Bảng 23 —")[1]
        got = {"mot_hang": [], "nhieu_hang": []}
        for shape, s, eta in re.findall(r"^\| (Một hàng cọc|Nhiều hàng cọc) \| (\d+(?:,\d+)?)D[^|]*\| *\| (\d,\d+|\d,\d|\d) \|$",
                                        sec, re.M):
            got["mot_hang" if shape.startswith("Một") else "nhieu_hang"].append((_num(s), _num(eta)))
        self.assertEqual(got, p.ETA_DRILLED_SAND)
        self.assertIn("2D hoặc lớn hơn | Bệ cọc tiếp xúc", sec)

    def test_cong_thuc_coc_dong(self):
        c = self.coc
        self.assertIn("**qp = 9·Su** (65)", c)
        self.assertEqual(p.DRIVEN_TIP_SU_FACTOR, 9.0)
        self.assertIn("**qp = 0,038·N₁₆₀·(Db/D) ≤ qL**", c)
        self.assertEqual(p.SPT_TIP_COEF, 0.038)
        self.assertIn("**qL = 8 × (0,4·N₁₆₀)** cho **cát**; **qL = 6 × (0,3·N₁₆₀)** cho **cát bột**", c)
        self.assertEqual(p.SPT_QL, {"cat": (8.0, 0.4), "cat_bot": (6.0, 0.3)})
        self.assertIn("**qs = 0,0019·N₁₆₀** (69)", c)
        self.assertIn("**qs = 0,00096·N₁₆₀** (70)", c)
        self.assertEqual((p.SPT_SIDE_DISPL, p.SPT_SIDE_NONDISPL), (0.0019, 0.00096))
        self.assertIn("σ'v tại chân cọc **≤ 0,15 MPa**", c)
        self.assertEqual(p.NORDLUND_SIGMA_TIP_MAX, 0.15)
        self.assertIn("**η = 0,65** khi tim–tim = **2,5D**; **η = 1,0** khi = **6,0D**", c)
        self.assertEqual(p.ETA_CLAY, ((2.5, 0.65), (6.0, 1.0)))
        self.assertIn("**Rn = Rug = (2X + 2Y)·Z·Su + Wg** (75)", c)
        self.assertIn("**qp = (qc1 + qc2)/2**", c)

    def test_cong_thuc_coc_khoan(self):
        c = self.coc
        self.assertIn("**α = 0,55** khi **Su/Pa ≤ 1,5** (86)", c)
        self.assertIn("**α = 0,55 − 0,1·(Su/Pa − 1,5)** khi **1,5 < Su/Pa ≤ 2,5** (87)", c)
        self.assertIn("Pa = 0,101 MPa", c)
        self.assertEqual(p.PA, 0.101)
        self.assertIn("**≥ 1500 mm trên đỉnh cọc**", c)
        self.assertEqual(p.DRILLED_TOP_EXCLUDE, 1500.0)
        self.assertIn("**qp = Nc·Su ≤ 4,0 MPa**   (88)", c)
        self.assertIn("**Nc = 6·[1 + 0,2·(Z/D)] ≤ 9**   (89)", c)
        self.assertIn("**Su < 0,024 MPa**", c)
        self.assertIn("**Nc × 0,67**", c)
        self.assertEqual((p.DRILLED_CLAY_QP_MAX, p.DRILLED_NC_MAX, p.DRILLED_SU_SOFT, p.DRILLED_NC_SOFT_FACTOR),
                         (4.0, 9.0, 0.024, 0.67))
        self.assertIn("**φ'f = 27,5 + 9,2·log[(N₁)₆₀]**", c)
        self.assertIn("**σ'p/pa = 0,47·(N₆₀)^m** (93) — **m = 0,6** cát thạch anh sạch; **m = 0,8**", c)
        self.assertEqual(p.OCR_M, {"cat": 0.6, "cat_bot": 0.8})
        self.assertIn("Hiểu hợp lý: `σ'p/pa = 0,15·N₆₀`", c)
        self.assertIn("**qp = 0,057·N₆₀** khi **N₆₀ < 50** (95), **≤ 3,0 MPa**", c)
        self.assertEqual((p.DRILLED_SAND_QP_COEF, p.DRILLED_SAND_N60_MAX, p.DRILLED_SAND_QP_MAX), (0.057, 50, 3.0))
        self.assertIn("**qs/pa = C·√(qu/pa)**   (96) — **C = 1,0**", c)
        self.assertIn("**qs/pa = 0,65·αE·√(qu/pa)**   (97)", c)
        self.assertIn("**qp = 2,5·qu**   (98)", c)
        self.assertEqual(p.ROCK_TIP_INTACT, 2.5)
        self.assertIn("**A = σ'vb + qu·[mb·(σ'vb/qu)]^a**   (100)", c)


class LunNhomCoc(unittest.TestCase):
    """Lún nhóm cọc 7.2.3 (pt 52–54, Hình 15–16, tr.66–69) — tính tay."""

    def test_group_plan(self):
        # 3 hàng × 4 cột, D = 400, s = 1200: B = 3×1200 + 400 = 4000; Y = 2×1200 + 400 = 2800 -> (2800, 4000)
        self.assertEqual(p.group_plan(3, 4, 400, 1200), (2800, 4000))
        self.assertEqual(p.group_plan(2, 2, 500, 1500, s_y=2000), (2000, 2500))

    def test_mong_tuong_duong_15a(self):
        # Hình 15a: tại mũi cọc, không lan; z = 3000 + 9000 = 12 000; q = 9e6/(3000×4000) = 0,75 MPa
        r = p.equivalent_footing(3000, 4000, 9000, case="a", z_bear=3000, Q=9e6)
        self.assertAlmostEqual(r["z_eq"], 12000)
        self.assertEqual((r["B1"], r["Y1"]), (3000, 4000))
        self.assertAlmostEqual(r["q"], 0.75)

    def test_mong_tuong_duong_15d_lan_1_4(self):
        # Db = 12 000 -> 2Db/3 = 8000; lan 1H:4V: B1 = 3000 + 2×8000/4 = 7000; Y1 = 8000
        r = p.equivalent_footing(3000, 4000, 12000, case="d", z_bear=2000, Q=14e6)
        self.assertAlmostEqual(r["z_eq"], 10000)
        self.assertAlmostEqual(r["B1"], 7000)
        self.assertAlmostEqual(r["Y1"], 8000)
        self.assertAlmostEqual(r["q"], 14e6 / 56e6)
        self.assertAlmostEqual(r["D_eff"], 8000)

    def test_mong_tuong_duong_16_khong_lan(self):
        r = p.equivalent_footing(3000, 4000, 6000, case="16", z_bear=10000)
        self.assertAlmostEqual(r["z_eq"], 14000)
        self.assertEqual((r["B1"], r["Y1"]), (3000, 4000))
        self.assertNotIn("q", r)
        r = p.equivalent_footing(3000, 4000, 6000, case="b", spread_above=0)
        self.assertEqual(r["B1"], 3000)
        with self.assertRaises(ValueError):
            p.equivalent_footing(3000, 4000, 6000, case="e")

    def test_15c_canh_bao_8_9D(self):
        r = p.equivalent_footing(3000, 3000, 3000, case="c", z_bear=6000)
        self.assertAlmostEqual(r["z_eq"], 8000)          # D = 9000: 2D/3 + 2/9D = 8/9D = 8000
        self.assertTrue(any("8/9D" in w for w in r["canh_bao"]))

    def test_lan_2_1(self):
        # Δσ = Q/((B1 + z)(Y1 + z)) với 1H:2V: z = 2000 -> 6e6/(5000×6000) = 0,2 MPa
        self.assertAlmostEqual(p.stress_below(6e6, 3000, 4000, 2000), 0.2)
        self.assertAlmostEqual(p.stress_below(6e6, 3000, 4000, 0), 0.5)

    def test_pt52_spt(self):
        # Hình 16: B = 4000, Y = 6000, Db = 6000 -> D' = 4000; I = 1 − 0,125×4000/4000 = 0,875
        # q = 12e6/(4000×6000) = 0,5 MPa; ρ = 30×0,5×0,875×√4000/25 = 33,20 mm
        r = p.group_settlement_sand(12e6, 4000, 6000, 6000, case="16", N160=25, S_allow=40)
        self.assertAlmostEqual(r["I"], 0.875)
        self.assertAlmostEqual(r["q"], 0.5)
        self.assertAlmostEqual(r["rho"], 30 * 0.5 * 0.875 * math.sqrt(4000) / 25)
        self.assertAlmostEqual(r["rho"], 33.20, places=2)
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_pt53_cpt(self):
        # ρ = q·B·I/(24·qc) = 0,5×4000×0,875/(24×10) = 7,2917 mm
        r = p.group_settlement_sand(12e6, 4000, 6000, 6000, case="16", qc=10)
        self.assertAlmostEqual(r["rho"], 0.5 * 4000 * 0.875 / 240)
        self.assertIsNone(r["ket_luan"])

    def test_pt54_I_min(self):
        # D'/B lớn: 1 − 0,125×(2×30000/3)/3000 = 0,1667 < 0,5 -> I = 0,5
        r = p.group_settlement_sand(5e6, 3000, 3000, 30000, case="16", N160=20)
        self.assertEqual(r["I"], 0.5)

    def test_pt52_ngoai_15b_16_canh_bao(self):
        r = p.group_settlement_sand(5e6, 3000, 3000, 9000, case="a", N160=20)
        self.assertTrue(any("Hình 15b và Hình 16" in w for w in r["canh_bao"]))
        with self.assertRaises(ValueError):
            p.group_settlement_sand(5e6, 3000, 3000, 9000, N160=20, qc=5)

    def test_tai_dung_footing_dan_hoi(self):
        import footing as fd
        r = p.group_settlement_footing(12e6, 4000, 6000, 6000, case="16", Es=40, nu=0.3, rigid=True)
        ref = fd.elastic_settlement(0.5, 4000, 6000, 40, 0.3, rigid=True)
        self.assertAlmostEqual(r["Se"], ref["Se"])
        self.assertAlmostEqual(r["St"], ref["Se"])

    def test_tai_dung_footing_co_ket(self):
        import footing as fd
        # lớp sét 4000 ngay dưới móng tương đương: z giữa = 2000, Δσ = 12e6/(6000×8000) = 0,25 MPa
        r = p.group_settlement_footing(12e6, 4000, 6000, 6000, case="16",
                                       layers=[dict(h=4000, type="set", s0=0.2, e0=0.9, Cc=0.3, Cr=0.05, sp=0.2)],
                                       S_allow=100)
        ref = fd.consolidation_settlement(4000, 0.2, 0.45, 0.2, e0=0.9, Cc=0.3, Cr=0.05)
        self.assertAlmostEqual(r["Sc"], ref["Sc"])
        # tay: 4000/1,9 × 0,3 × log(0,45/0,2) = 222,3 mm
        self.assertAlmostEqual(r["Sc"], 4000 / 1.9 * 0.3 * math.log10(2.25), places=6)
        self.assertEqual(r["ket_luan"], "Không đạt")

    def test_tai_dung_footing_hough_va_z(self):
        import footing as fd
        # lớp cát bắt đầu 2000 dưới móng tương đương, dày 2000: z giữa = 3000 -> Δσ = 12e6/(7000×9000)
        ds = 12e6 / (7000 * 9000)
        r = p.group_settlement_footing(12e6, 4000, 6000, 6000, case="16",
                                       layers=[dict(h=2000, z=2000, type="hough", Cp=40, s0=0.15)])
        ref = fd.hough_settlement([dict(Hc=2000, C_prime=40, sigma0=0.15, dsigma=ds)])
        self.assertAlmostEqual(r["Se"], ref["Se"])
        self.assertEqual(r["Sc"], 0.0)
        with self.assertRaises(ValueError):
            p.group_settlement_footing(12e6, 4000, 6000, 6000)

    def test_group_check(self):
        self.assertEqual(p.group_check(3e6, 3.1e6)["ket_luan"], "Đạt")
        self.assertEqual(p.group_check(3.2e6, 3.1e6)["ket_luan"], "Không đạt")

    def test_khop_reference_pt52_54(self):
        nm = (REF / "phan-10-nen-mong.md").read_text(encoding="utf-8")
        sec = nm.split("## G. Lún nhóm cọc")[1].split("## G2.")[0]
        self.assertIn("`ρ = 30·q·I·√B / N1₆₀` (52)", sec)
        self.assertIn("`ρ = q·B·I / (24·qc)` (53)", sec)
        self.assertIn("`I = 1 − 0,125·(D′/B) ≥ 0,5` (54)", sec)
        self.assertIn("`D′` chiều sâu có hiệu lấy bằng 2D_b/3", sec)
        self.assertIn("không áp dụng chiết giảm kích thước", sec)
        self.assertIn("với độ dốc 1 : 2", sec)
        self.assertEqual((p.GROUP_SPT_COEF, p.GROUP_CPT_COEF, p.GROUP_I_COEF, p.GROUP_I_MIN), (30.0, 24.0, 0.125, 0.5))
        self.assertAlmostEqual(p.EQ_DEPTH_RATIO, 2 / 3)
        self.assertEqual(p.SPREAD_BELOW, 2.0)
        coc = (REF / "phan-10-coc.md").read_text(encoding="utf-8")
        self.assertIn("giả thiết phân phối tải cho từng cọc theo Phần 4", coc)   # không cài P/n ± M·x/Σx²


if __name__ == "__main__":
    unittest.main()
