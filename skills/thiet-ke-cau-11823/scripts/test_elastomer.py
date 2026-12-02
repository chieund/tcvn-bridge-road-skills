"""Test elastomer.py — gối chất dẻo cốt thép, TCVN 11823-14:2017 Điều 7.5 (B) và 7.6 (A).

Run:  python3 -m pytest -q   (trong thư mục scripts)
"""
import math
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import elastomer as el  # noqa: E402

REF = (HERE.parent / "references" / "phan-14-goi.md").read_text(encoding="utf-8")
LOI = (HERE.parent / "references" / "LOI-IN.md").read_text(encoding="utf-8")


def step(r, prefix):
    hits = [s for s in r["buoc"] if s["ten"].startswith(prefix)]
    assert hits, f"không có bước '{prefix}'"
    return hits[0]


def steps(r, prefix):
    return [s for s in r["buoc"] if s["ten"].startswith(prefix)]


# Ví dụ B: L = 350 (dọc), W = 450, hri = 12, 4 lớp trong, lớp phủ 6 + 6, hs = 3, Fy = 250, G = 0,9
def bearing_b(**kw):
    p = dict(hri=12, n_inner=4, cover_top=6, cover_bot=6, hs=3, G=0.9, Fy=250, L=350, W=450)
    p.update(kw)
    return el.Bearing(**p)


LOAD_B = dict(P_st=700e3, P_cy=300e3, theta_st=0.005, theta_cy=0.003, delta_st=20, delta_cy=2)


class PhuongPhapB(unittest.TestCase):
    def test_hand_example(self):
        # Si = 350·450/[2·12·(350+450)] = 157500/19200 = 8,203125 (pt 38, dùng L + W)
        # hrt = 4·12 + 6 + 6 = 60; lớp phủ 6 = ½·12 không "lớn hơn" ½ → n = 4 (tr.49)
        # A = 157500 mm²; σst = 700000/157500 = 4,4444; σcy = 300000/157500 = 1,9048; σs = 6,3492
        # pt 40: 60 ≥ 2·(20 + 2) = 44 → Đạt
        # γa,st = 1,4·4,4444/(0,9·8,203125) = 6,2222/7,38281 = 0,84280; γa,cy = 2,66667/7,38281 = 0,36120
        # γr,st = 0,5·(350/12)²·0,005/4 = 0,5·850,694·0,00125 = 0,53168; γr,cy = 0,5·850,694·0,00075 = 0,31901
        # γs,st = 20/60 = 0,33333; γs,cy = 2/60 = 0,03333 (hrt, LOI-IN mục 5)
        # pt 41: (0,84280 + 0,53168 + 0,33333) + 1,75·(0,36120 + 0,31901 + 0,03333)
        #        = 1,70781 + 1,75·0,71354 = 2,95651 ≤ 5,0 → Đạt
        # pt 55: σ = 4,4444 + 1,75·1,9048 = 7,7778; εa = 7,7778/(3·1,6·0,9·8,203125²) = 7,7778/290,70 = 0,026755
        # pt 54: θs = 0,005 + 1,75·0,003 = 0,01025; α = (0,026755/8,203125)·(4/0,01025) = 1,2728 > 1/3 → tự thỏa
        # pt 59 (diễn giải W): A = 1,92·(60/350)/√(1 + 700/450) = 0,329143/1,598611 = 0,205893
        # pt 60: B = 2,67/[(10,203125)·(1 + 350/1800)] = 2,67/12,18707 = 0,219085; 2A = 0,41179 > B
        # pt 61: σs ≤ 0,9·8,203125/(0,411786 − 0,219085) = 7,38281/0,192701 = 38,312 → Đạt
        # pt 63: 3·12·6,3492/250 = 0,91429 ≤ 3; pt 64: 3·12·1,9048/165 = 0,41558 ≤ 3
        b = bearing_b()
        r = el.method_b(b, **LOAD_B, mau_so_59="W")
        self.assertAlmostEqual(r["Si"], 8.203125, places=6)
        self.assertEqual(r["hrt"], 60)
        self.assertEqual(r["n"], 4.0)
        self.assertAlmostEqual(r["sigma_s"], 6.34921, places=4)
        ga = step(r, "γa do nén")["gia_tri"]
        self.assertAlmostEqual(ga[0], 0.84280, places=4)
        self.assertAlmostEqual(ga[1], 0.36120, places=4)
        gr = step(r, "γr do quay")["gia_tri"]
        self.assertAlmostEqual(gr[0], 0.53168, places=4)
        self.assertAlmostEqual(gr[1], 0.31901, places=4)
        tot = step(r, "Tổng ứng biến cắt")
        self.assertAlmostEqual(tot["gia_tri"], 2.9565, places=3)
        self.assertEqual(tot["trang_thai"], el.DAT)
        self.assertEqual(tot["nguon"], "pt 41, tr.48")
        self.assertAlmostEqual(step(r, "εa")["gia_tri"], 0.026755, places=5)
        self.assertAlmostEqual(step(r, "α")["gia_tri"], 1.2728, places=3)
        self.assertEqual(step(r, "Ứng suất thủy tĩnh")["trang_thai"], el.DAT)
        A, B = step(r, "A, B")["gia_tri"]
        self.assertAlmostEqual(A, 0.205893, places=5)
        self.assertAlmostEqual(B, 0.219085, places=5)
        stab = step(r, "Ổn định")
        self.assertEqual(stab["nguon"], "pt 61, tr.51")
        self.assertAlmostEqual(stab["gioi_han"], 38.312, places=2)
        self.assertAlmostEqual(step(r, "Bản thép, TTGH sử dụng")["gia_tri"], 0.91429, places=4)
        self.assertAlmostEqual(step(r, "Bản thép, TTGH mỏi")["gia_tri"], 0.41558, places=4)
        self.assertEqual(r["ket_luan"], el.DAT)
        txt = el.format_report(r)
        self.assertIn("pt 59", txt)
        self.assertIn("Cần kỹ sư kiểm chứng", txt)

    def test_hydrostatic_computed(self):
        # θst = 0,03, θcy = 0,01 → θs = 0,0475; α = 0,0032616·(4/0,0475) = 0,27466 ≤ 1/3
        # Cα = 4/3·[(0,075438 + 0,333333)^1,5 − 0,27466·(1 − 0,075438)] = 4/3·(0,261350 − 0,253940) = 0,00988
        # σhyd = 3·0,9·8,203125³·(0,0475/4)·0,00988 = 1490,4·0,011875·0,00988 = 0,1749 ≤ 2,25·0,9 = 2,025
        r = el.method_b(bearing_b(), 700e3, 300e3, 0.03, 0.01, 20, 2)
        self.assertAlmostEqual(step(r, "α")["gia_tri"], 0.27466, places=4)
        self.assertAlmostEqual(step(r, "Cα")["gia_tri"], 0.00988, delta=0.0001)
        h = step(r, "Ứng suất thủy tĩnh σhyd")
        self.assertAlmostEqual(h["gia_tri"], 0.1749, delta=0.002)
        self.assertAlmostEqual(h["gioi_han"], 2.025, places=6)
        self.assertEqual(h["trang_thai"], el.DAT)

    def test_stability_not_checked_without_pt59_choice(self):
        r = el.method_b(bearing_b(), **LOAD_B)
        s = step(r, "Ổn định")
        self.assertEqual(s["trang_thai"], el.CHUA_KIEM)
        self.assertIn("mất mẫu số", s["ghi_chu"])
        self.assertEqual(r["ket_luan"], el.CHUA_KIEM)
        with self.assertRaises(ValueError):
            el.method_b(bearing_b(), **LOAD_B, mau_so_59="L")

    def test_swap_when_L_greater_than_W(self):
        r = el.method_b(bearing_b(L=450, W=350), **LOAD_B, mau_so_59="W")
        self.assertEqual(len(steps(r, "A, B")), 2)
        self.assertTrue(any("hoán đổi" in s["ten"] for s in steps(r, "A, B")))

    def test_fixed_bridge_uses_pt62(self):
        r = el.method_b(bearing_b(), **LOAD_B, mau_so_59="W", cau_co_dinh_ngang=True)
        # A − B = 0,205893 − 0,219085 < 0 → không giới hạn
        self.assertEqual(step(r, "Ổn định")["nguon"], "pt 62, tr.52")
        self.assertEqual(step(r, "Ổn định")["trang_thai"], el.DAT)

    def test_pt40_boundary(self):
        # hrt = 60: ΔS = 30 → 60 ≥ 60 Đạt; ΔS = 30,01 → Không đạt
        ok = el.method_b(bearing_b(), 700e3, 300e3, 0.005, 0.003, 28, 2)
        ng = el.method_b(bearing_b(), 700e3, 300e3, 0.005, 0.003, 28.01, 2)
        self.assertEqual(step(ok, "Chiều dày chất dẻo")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Chiều dày chất dẻo")["trang_thai"], el.KHONG_DAT)

    def test_pt42_boundary(self):
        # γa,st = 1,4·σ/(G·Si) = 3,0 → σ = 3·0,9·8,203125/1,4 = 15,8203 MPa → P = σ·157500
        sig = 3.0 * 0.9 * 8.203125 / 1.4
        ok = el.method_b(bearing_b(), sig * 157500, 0)
        ng = el.method_b(bearing_b(), sig * 157500 * 1.001, 0)
        self.assertEqual(step(ok, "Thành phần tĩnh")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Thành phần tĩnh")["trang_thai"], el.KHONG_DAT)

    def test_pt41_boundary(self):
        # Chỉ γs,st: Δst/hrt = 5,0 → Δst = 300 (với hrt = 60); thêm 0,01 → Không đạt
        ok = el.method_b(bearing_b(), 0, 0, 0, 0, 300, 0)
        ng = el.method_b(bearing_b(), 0, 0, 0, 0, 300.01, 0)
        self.assertEqual(step(ok, "Tổng ứng biến cắt")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Tổng ứng biến cắt")["trang_thai"], el.KHONG_DAT)
        # Thành phần chu kỳ nhân 1,75: Δcy = 300/1,75 → 5,0
        r = el.method_b(bearing_b(), 0, 0, 0, 0, 0, 300 / 1.75)
        self.assertAlmostEqual(step(r, "Tổng ứng biến cắt")["gia_tri"], 5.0, places=9)

    def test_n_increase_cover_strictly_greater(self):
        # tr.49 "lớn hơn 1/2": lớp phủ 6,1 > 6 → n = 4 + 0,5 + 0,5 = 5
        self.assertEqual(el.method_b(bearing_b(cover_top=6.1, cover_bot=6.1), **LOAD_B)["n"], 5.0)

    def test_cover_and_G_limits(self):
        self.assertEqual(step(el.method_b(bearing_b(cover_top=8.4), **LOAD_B), "Lớp phủ")["trang_thai"], el.DAT)
        self.assertEqual(step(el.method_b(bearing_b(cover_top=8.5), **LOAD_B), "Lớp phủ")["trang_thai"],
                         el.KHONG_DAT)
        for G, st in ((0.55, el.DAT), (1.2, el.DAT), (0.54, el.KHONG_DAT), (1.21, el.KHONG_DAT)):
            self.assertEqual(step(el.method_b(bearing_b(G=G), **LOAD_B), "Mô đun cắt")["trang_thai"], st, G)

    def test_pt63_boundary(self):
        # hs = 3·hri·σs/Fy → σs = 3·250/(3·12) = 20,8333; P = σs·157500
        sig = 3.0 * 250 / 36
        ok = el.method_b(bearing_b(), sig * 157500, 0)
        ng = el.method_b(bearing_b(), sig * 157500 * 1.001, 0)
        self.assertEqual(step(ok, "Bản thép, TTGH sử dụng")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Bản thép, TTGH sử dụng")["trang_thai"], el.KHONG_DAT)

    def test_holes_factor(self):
        # Có lỗ: × 2·W/b_net = 2·450/400 = 2,25 → 0,91429·2,25 = 2,0571
        r = el.method_b(bearing_b(b_net=400), **LOAD_B)
        self.assertAlmostEqual(step(r, "Bản thép, TTGH sử dụng")["gia_tri"], 0.91429 * 2.25, places=3)

    def test_pt68_no_external_plates(self):
        # θs/n = 0,01025/4 = 0,0025625; 3·εa/Si = 3·0,026755/8,203125 = 0,0097847 → không cần kiềm chế
        r = el.method_b(bearing_b(), **LOAD_B, tam_thep_ngoai=False)
        s = step(r, "Nâng mép")
        self.assertEqual(s["nguon"], "pt 68, tr.53")
        self.assertAlmostEqual(s["gioi_han"], 0.0097847, places=6)
        self.assertEqual(s["trang_thai"], el.DAT)
        big = dict(LOAD_B, theta_st=0.05)
        self.assertEqual(step(el.method_b(bearing_b(), **big, tam_thep_ngoai=False), "Nâng mép")["trang_thai"],
                         el.KHONG_DAT)
        self.assertEqual(step(el.method_b(bearing_b(), **big, tam_thep_ngoai=False, co_kiem_che_ngang=True),
                              "Nâng mép")["trang_thai"], el.DAT)

    def test_longitudinal_axis_rotation(self):
        r = el.method_b(bearing_b(), **LOAD_B, theta_doc_st=0.004)
        self.assertEqual(len(steps(r, "Tổng ứng biến cắt")), 2)
        gr = steps(r, "γr do quay")[1]["gia_tri"]
        self.assertAlmostEqual(gr[0], 0.5 * (450 / 12) ** 2 * 0.004 / 4, places=9)

    def test_circular(self):
        # D = 500, hri = 12: Si = 500/48 = 10,4167 (pt 39); Da = 1,0; Dr = 0,375
        b = el.Bearing(hri=12, n_inner=4, cover_top=6, cover_bot=6, hs=3, G=0.9, D=500)
        r = el.method_b(b, **LOAD_B, mau_so_59="W")
        self.assertAlmostEqual(r["Si"], 500 / 48, places=9)
        A_area = math.pi * 500 ** 2 / 4
        self.assertAlmostEqual(step(r, "γa do nén")["gia_tri"][0], 1.0 * (700e3 / A_area) / (0.9 * 500 / 48), places=9)
        self.assertAlmostEqual(step(r, "γr do quay")["gia_tri"][0], 0.375 * (500 / 12) ** 2 * 0.005 / 4, places=9)
        self.assertIn("0,8·D", step(r, "A, B")["ten"])

    def test_shape_factor_printed_variant(self):
        s = el.shape_factor_rect(450, 350, 12, si_ban_in=True)
        self.assertAlmostEqual(s["gia_tri"], 450 * 350 / (2 * 12 * 100), places=9)
        self.assertIn("⚠", s["ghi_chu"])
        with self.assertRaises(ValueError):
            el.shape_factor_rect(400, 400, 12, si_ban_in=True)

    def test_delta_o(self):
        self.assertAlmostEqual(el.delta_o(40, 5)["gia_tri"], 0.65 * 40 + 5, places=12)


# Ví dụ A: L = 300, W = 400, hri = 10, 3 lớp trong, lớp phủ 5 + 5, hs = 2, Fy = 250, G = 0,9
def bearing_a(**kw):
    p = dict(hri=10, n_inner=3, cover_top=5, cover_bot=5, hs=2, G=0.9, Fy=250, L=300, W=400)
    p.update(kw)
    return el.Bearing(**p)


class PhuongPhapA(unittest.TestCase):
    def test_hand_example(self):
        # Si = 300·400/[2·10·700] = 8,5714; hrt = 30 + 10 = 40
        # Lớp phủ 5 = ½·10, tr.54 "bằng hoặc lớn hơn" → n = 3 + 0,5 + 0,5 = 4
        # Si²/n = 73,469/4 = 18,367 < 22 → thuộc phạm vi
        # σs = 900000/120000 = 7,5; pt 75: 1,25·0,9·8,5714 = 9,6429 ≥ 7,5; pt 76: 7,5 ≤ 8,6
        # pt 78: 40 ≥ 2·15 = 30; ổn định: 40 + 4·2 = 48 ≤ min(100; 133,3) = 100
        # pt 63: 3·10·7,5/250 = 0,9 ≤ 2; pt 64: σL = 300000/120000 = 2,5 → 3·10·2,5/165 = 0,4545 ≤ 2
        r = el.method_a(bearing_a(), 900e3, 300e3, 15)
        self.assertAlmostEqual(r["Si"], 8.571428571, places=6)
        self.assertEqual(r["n"], 4.0)
        self.assertAlmostEqual(step(r, "Phạm vi")["gia_tri"], 18.3673, places=3)
        s75 = step(r, "Ứng suất nén theo")
        self.assertEqual(s75["nguon"], "pt 75, tr.56")
        self.assertAlmostEqual(s75["gioi_han"], 9.64286, places=4)
        self.assertEqual(step(r, "Ứng suất nén tuyệt đối")["nguon"], "pt 76, tr.57")
        self.assertEqual(step(r, "Biến dạng cắt")["gioi_han"], 30)
        self.assertEqual(step(r, "Ổn định")["gia_tri"], 48)
        self.assertEqual(step(r, "Ổn định")["gioi_han"], 100)
        self.assertEqual(step(r, "Chuyển vị xoay")["trang_thai"], el.KHONG_AD)
        self.assertAlmostEqual(step(r, "Bản thép, TTGH sử dụng")["gia_tri"], 0.9, places=9)
        self.assertAlmostEqual(step(r, "Bản thép, TTGH mỏi")["gia_tri"], 30 * 2.5 / 165, places=9)
        self.assertEqual(r["ket_luan"], el.DAT)

    def test_pt76_boundary_and_bonus(self):
        ok = el.method_a(bearing_a(), 8.6 * 120000, 0, 15)
        ng = el.method_a(bearing_a(), 8.6 * 120000 + 1, 0, 15)
        self.assertEqual(step(ok, "Ứng suất nén tuyệt đối")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Ứng suất nén tuyệt đối")["trang_thai"], el.KHONG_DAT)
        bonus = el.method_a(bearing_a(), 9.0 * 120000, 0, 15, ngan_bien_dang_cat=True)
        self.assertAlmostEqual(step(bonus, "Ứng suất nén tuyệt đối")["gioi_han"], 9.46, places=9)
        self.assertEqual(step(bonus, "Ứng suất nén tuyệt đối")["trang_thai"], el.DAT)

    def test_pt75_boundary(self):
        lim = 1.25 * 0.9 * (120000 / 14000)
        ok = el.method_a(bearing_a(G=0.7), 1.25 * 0.7 * (120000 / 14000) * 120000, 0, 15)
        self.assertEqual(step(ok, "Ứng suất nén theo")["trang_thai"], el.DAT)
        ng = el.method_a(bearing_a(), lim * 120000 * 1.001, 0, 15)
        self.assertEqual(step(ng, "Ứng suất nén theo")["trang_thai"], el.KHONG_DAT)

    def test_scope_si2_n_strict(self):
        # Gối tròn D = 880, hri = 10, 22 lớp trong, không lớp phủ: Si = 22, n = 22 → Si²/n = 22 → ngoài phạm vi
        b = el.Bearing(hri=10, n_inner=22, cover_top=0, cover_bot=0, hs=2, G=0.9, D=880)
        r = el.method_a(b, 1e5, 0, 1)
        self.assertEqual(step(r, "Phạm vi")["gia_tri"], 22.0)
        self.assertEqual(step(r, "Phạm vi")["trang_thai"], el.KHONG_DAT)
        # Ổn định gối tròn: D/4 = 220; tổng = 220 + 23·2 = 266 > 220
        self.assertEqual(step(r, "Ổn định")["gioi_han"], 220)
        self.assertEqual(step(r, "Ổn định")["trang_thai"], el.KHONG_DAT)

    def test_stability_boundary(self):
        ok = el.method_a(bearing_a(), 900e3, 0, 15, h_tong=100)
        ng = el.method_a(bearing_a(), 900e3, 0, 15, h_tong=100.01)
        self.assertEqual(step(ok, "Ổn định")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Ổn định")["trang_thai"], el.KHONG_DAT)

    def test_G_range_ptfe(self):
        self.assertEqual(step(el.method_a(bearing_a(G=1.5), 9e5, 0, 15), "Mô đun cắt")["trang_thai"], el.KHONG_DAT)
        self.assertEqual(step(el.method_a(bearing_a(G=1.5), 9e5, 0, 15, co_ptfe=True), "Mô đun cắt")["trang_thai"],
                         el.DAT)
        self.assertEqual(step(el.method_a(bearing_a(G=1.76), 9e5, 0, 15, co_ptfe=True),
                              "Mô đun cắt")["trang_thai"], el.KHONG_DAT)

    def test_settlement_limit(self):
        ok = el.method_a(bearing_a(), 9e5, 0, 15, eps_layer=0.09)
        ng = el.method_a(bearing_a(), 9e5, 0, 15, eps_layer=0.0901)
        self.assertEqual(step(ok, "Lún")["trang_thai"], el.DAT)
        self.assertEqual(step(ng, "Lún")["trang_thai"], el.KHONG_DAT)


def vn2(x):
    return f"{x:.2f}".replace(".", ",")


class KhopThamChieu(unittest.TestCase):
    """Hằng số trong elastomer.py phải xuất hiện đúng chuỗi trong references/phan-14-goi.md."""

    def assertRef(self, s):
        self.assertIn(s, REF, f"không thấy '{s}' trong phan-14-goi.md")

    def test_method_b_constants(self):
        v = el.vn
        self.assertRef(f"φ = {v(el.PHI, 1) if el.PHI % 1 else '1,0'}")
        self.assertRef(f"**{v(el.G_RANGE_B[0])}–{v(el.G_RANGE_B[1])} MPa**")
        self.assertRef(f"**{int(el.DELTA_O_THERMAL * 100)}%**")
        self.assertRef(f"**≤ {int(el.COVER_MAX * 100)}%**")
        self.assertRef(f"`hrt ≥ {v(el.HRT_SHEAR, 0)}·ΔS`")
        self.assertRef(f"{v(el.CYCLIC)}·(γa,cy + γr,cy + γs,cy) ≤ {el.GAMMA_TOTAL_MAX:.1f}".replace(".", ","))
        self.assertRef(f"`γa,st ≤ {el.GAMMA_A_ST_MAX:.1f}`".replace(".", ","))
        self.assertRef(f"`Da = {v(el.DA['chu_nhat'])}` (chữ nhật), `Da = {el.DA['tron']:.1f}` (tròn)".replace("1.0", "1,0"))
        self.assertRef(f"`Dr = {v(el.DR['chu_nhat'])}`")
        self.assertRef(f"`Dr = {v(el.DR['tron'])}`")
        self.assertRef(f"`Ba = {v(el.BA)}`")
        self.assertRef(f"`σhyd ≤ {v(el.HYD_MAX)}·G`")
        self.assertRef(f"**nhân {v(el.CYCLIC)}**")
        self.assertRef(f"`A = {v(el.A59)}·(hrt/L) / √(1 + 2,0·L/…)`")
        self.assertRef(f"`B = {v(el.B60)} / [(Si + {el.B60_S:.1f})·(1 + L/({el.B60_W:.1f}·W))]`".replace(".", ","))
        self.assertRef(f"**W = L = {v(el.CIRC_EQ)}·D**")
        self.assertRef(f"như bản in: {int(el.HS_MIN_PRINTED)} mm**")
        self.assertRef(f"`hs ≥ {int(el.HS_FACTOR)}·hri·σs / Fy`")
        self.assertRef(f"`hs ≥ {int(el.HS_FACTOR)}·hri·σL / ΔF_TH`")
        self.assertRef("**Loại A**")
        self.assertRef("`θs/n ≥ 3·εa/Si`")
        self.assertRef("`Si = D / (4·hri)`")
        self.assertRef("`Si = L·W / [2·hri·(L − W)]`")

    def test_method_a_constants(self):
        v = el.vn
        self.assertRef(f"**Si²/n < {int(el.SI2_N_MAX)}**")
        for ptfe in (True, False):
            lo, hi = el.G_RANGE_A[ptfe]
            self.assertRef(f"**{v(lo)}–{v(hi)} MPa**")
        self.assertRef(f"`σs ≤ {v(el.SIGMA_A_GS)}·G·Si` và `σs ≤ {v(el.SIGMA_A_MAX)} MPa` | (75), (76)")
        self.assertRef(f"**tăng {round((el.SIGMA_A_BONUS - 1) * 100)}%**")
        self.assertRef("**≤ min(L/3, W/3, D/4)**")
        self.assertEqual((el.STAB_A_LW, el.STAB_A_D), (3.0, 4.0))
        self.assertRef(f"**≤ {v(el.SETTLE_A)}·hri**")
        g_row = " | ".join(f"**{vn2(el.TABLE7[h][0][0])}–{vn2(el.TABLE7[h][0][1])}**" for h in (50, 60, 70))
        self.assertRef(f"| Mô đun cắt ở 23 °C (MPa) | {g_row} |")
        a_row = " | ".join(f"**{vn2(el.TABLE7[h][1])}**" for h in (50, 60, 70))
        self.assertRef(f"| Tỷ lệ lún từ biến sau 25 năm / lún ban đầu | {a_row} |")

    def test_errata_noted(self):
        sec = LOI.split("## `phan-14-goi.md`")[1].split("\n## ")[0]
        self.assertIn("(L + W)", sec)
        self.assertIn("pt (59)", sec)
        self.assertIn("hrt", sec)
        self.assertIn("15mm", sec)

    def test_dfth_class_a(self):
        self.assertEqual(el.DFTH_A, 165.0)


if __name__ == "__main__":
    unittest.main()
