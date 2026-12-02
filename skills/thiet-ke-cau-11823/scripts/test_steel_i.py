"""Test steel_i.py (dầm thép I liên hợp, mô men dương) — Phần 6, Điều 10.7 và Phụ lục D.

Run:  python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts
"""
import contextlib
import io
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bridge_calc as bc  # noqa: E402
import steel_i as si  # noqa: E402

BASE = dict(bs=2400, ts=200, fc=30, bc=400, tc=20, D=1500, tw=14, bt=500, tt=30,
            Fyc=345, Fyw=345, Fyt=345, th=0)


def fiber_mp(s, n=20000):
    """Mp độc lập: chia mặt cắt thành dải mỏng, tìm PNA bằng chia đôi (bỏ cốt thép,
    bê tông 0,85f'c chịu nén, bỏ bê tông chịu kéo). Gốc tọa độ: đỉnh bản, trục xuống."""
    layers = [(0, s["ts"], s["bs"], 0.85 * s["fc"], True)]
    y = s["ts"] + s["th"]
    for b, t, fy in ((s["bc"], s["tc"], s["Fyc"]), (s["tw"], s["D"], s["Fyw"]), (s["bt"], s["tt"], s["Fyt"])):
        layers.append((y, y + t, b, fy, False))
        y += t
    strips = []
    for top, bot, b, f, concrete in layers:
        h = (bot - top) / n
        strips += [(top + (i + 0.5) * h, b * h * f, concrete) for i in range(n)]

    def net(p):   # nén (trên PNA) − kéo (dưới PNA)
        return sum(F if yy < p else (0 if c else -F) for yy, F, c in strips)

    lo, hi = 0.0, y
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if net(mid) < 0 else (lo, mid)
    p = (lo + hi) / 2
    mp = sum(F * abs(yy - p) for yy, F, c in strips if not (c and yy > p))
    return p, mp


class MpBangD1(unittest.TestCase):
    def check(self, sec, case):
        r = si.plastic_moment(**sec)
        self.assertEqual(r["case"], case)
        dp, mp = fiber_mp(sec)
        self.assertAlmostEqual(r["Dp"], dp, delta=0.05)
        self.assertAlmostEqual(r["Mp"] / mp, 1.0, delta=1e-4)

    def test_pna_in_top_flange(self):
        self.check(BASE, "II")

    def test_pna_in_web(self):
        self.check(dict(BASE, bs=1500, ts=150), "I")

    def test_pna_in_slab(self):
        self.check(dict(BASE, bs=3000, ts=250, fc=35), "III-VII")

    def test_haunch(self):
        self.check(dict(BASE, th=50), "II")

    def test_case_I_condition_uses_Ps(self):
        # Bản in tr.238 ghi điều kiện TH I thiếu Ps; điều kiện đúng suy từ Ȳ ≥ 0.
        sec = dict(BASE)              # Pt + Pw ≥ Pc (in) nhưng < Pc + Ps -> không phải TH I
        r = si.plastic_moment(**sec)
        self.assertNotEqual(r["case"], "I")
        self.assertGreaterEqual(r["Pt"] + r["Pw"], r["Pc"])

    def test_dcp_equals_ybar_in_web(self):
        # D4 (tr.241, bỏ cốt thép) trùng Ȳ của TH I Bảng D1
        r = si.plastic_moment(**dict(BASE, bs=1500, ts=150))
        self.assertAlmostEqual(r["Dcp"], r["Dp"] - 150 - 20, places=6)
        self.assertEqual(si.plastic_moment(**BASE)["Dcp"], 0.0)


class Dieu10_7(unittest.TestCase):
    def test_mn_pt117_118(self):
        mp, dt = 1e10, 1000.0
        self.assertEqual(si.nominal_moment(mp, 100.0, dt), mp)                 # Dp = 0,1 Dt
        self.assertAlmostEqual(si.nominal_moment(mp, 200.0, dt), mp * (1.07 - 0.14))

    def test_full_check_compact(self):
        r = si.check_positive(**BASE, Mu=12000)
        self.assertTrue(r["compact"])
        self.assertTrue(r["ductile"])
        self.assertAlmostEqual(r["Mr"], 1.0 * r["Mn"])
        self.assertEqual(r["ok"], r["Mu"] <= r["Mr"])

    def test_web_slenderness_fails_compact(self):
        r = si.check_positive(**dict(BASE, bs=1500, ts=150, tw=12, bt=700, tt=50))
        self.assertTrue(r["checks"]["pt93"])
        self.assertFalse(r["checks"]["pt113"])
        self.assertFalse(r["compact"])

    def test_high_strength_flange_not_compact(self):
        r = si.check_positive(**dict(BASE, Fyc=485.1))
        self.assertFalse(r["checks"]["Fyc485"])

    def test_continuous_cap_pt119(self):
        r = si.check_positive(**BASE, continuous=True, My_kNm=5000.0, Rh=1.0)
        self.assertAlmostEqual(r["Mn"], 1.3 * 5000e6)

    def test_continuous_requires_my(self):
        with self.assertRaises(ValueError):
            si.check_positive(**BASE, continuous=True)


NEG = dict(btop=400, ttop=25, D=1500, tw=14, bbot=500, tbot=40, Fyc=345, Fyw=345, Fyt=345,
           Ar=4000, yr=100, Lb=6000, MD1_kNm=3000, MD2_kNm=1500, MLL_kNm=4000)


class DacTrungDanHoi(unittest.TestCase):
    def test_symmetric_I(self):
        parts = si.steel_parts(400, 20, 1000, 10, 400, 20)
        s = si.flange_moduli(parts, 1040)
        I = 10 * 1000 ** 3 / 12 + 2 * (400 * 20 * 510 ** 2 + 400 * 20 ** 3 / 12)
        self.assertAlmostEqual(s["ybar"], 520.0)
        self.assertAlmostEqual(s["I"], I)
        self.assertAlmostEqual(s["S_top"], I / 520)


class MyPhuLucD2(unittest.TestCase):
    ARGS = dict(bs=2400, ts=200, bc=400, tc=20, D=1500, tw=14, bt=500, tt=30, Fyc=345, Fyt=345, n=8)

    def test_no_dead_load_my_is_fy_times_sst(self):
        r = si.yield_moment_positive(**self.ARGS, MD1_kNm=0, MD2_kNm=0)
        sst = r["SST"]
        self.assertAlmostEqual(r["My_kNm"] * 1e6, 345 * min(sst["S_top"], sst["S_bot"]), delta=1)

    def test_governing_flange_reaches_fy(self):
        # pt (D1): tổng ứng suất theo giai đoạn tại cánh khống chế đúng bằng Fy
        r = si.yield_moment_positive(**self.ARGS, MD1_kNm=2000, MD2_kNm=800)
        my = r["My_kNm"] * 1e6
        mad = my - r["MD1"] - r["MD2"]
        f = r["MD1"] / r["SNC"]["S_bot"] + r["MD2"] / r["SLT"]["S_bot"] + mad / r["SST"]["S_bot"]
        self.assertAlmostEqual(f, 345.0, places=6)

    def test_na_in_slab_out_of_scope(self):
        with self.assertRaises(ValueError):
            si.yield_moment_positive(**dict(self.ARGS, bs=6000, ts=300, n=6), MD1_kNm=0, MD2_kNm=0)


class Dieu10_8(unittest.TestCase):
    def test_rb_pt88_and_pt89(self):
        self.assertEqual(si.web_load_shedding(500, 14, 500, 40, 345)[0], 1.0)
        Dc, tw, b, t, fy = 1200, 10, 400, 20, 345
        lam = 5.7 * (200000 / fy) ** 0.5
        awc = 2 * Dc * tw / (b * t)
        exp = 1 - awc / (1200 + 300 * awc) * (2 * Dc / tw - lam)
        self.assertAlmostEqual(si.web_load_shedding(Dc, tw, b, t, fy)[0], exp)

    def test_flb_compact_flange(self):
        r, fyr = si.flange_local_buckling(500, 40, 345, 345, 345, 1.0)
        self.assertEqual(r["Fnc"], 345)
        self.assertAlmostEqual(fyr, 0.7 * 345)

    def test_fyr_bounds(self):
        self.assertAlmostEqual(si.flange_local_buckling(500, 40, 485, 200, 485, 1.0)[1], 0.5 * 485)

    def test_ltb_continuous_at_lr(self):
        # Tại Lb = Lr: pt 134 (Cb = 1) và pt 140 cùng cho Fyr -> kiểm tra pt 135 dùng Lr, pt 141 dùng Dc·tw
        r = si.lateral_torsional_buckling(1.0, 500, 40, 700, 14, 345, 241.5, 1.0)
        lr = r["Lr"]
        below = si.lateral_torsional_buckling(lr - 1e-6, 500, 40, 700, 14, 345, 241.5, 1.0)
        above = si.lateral_torsional_buckling(lr + 1e-6, 500, 40, 700, 14, 345, 241.5, 1.0)
        self.assertEqual((below["eq"], above["eq"]), ("134", "135"))
        self.assertAlmostEqual(below["Fnc"], 241.5, places=3)
        self.assertAlmostEqual(above["Fnc"], 241.5, places=3)
        self.assertAlmostEqual(r["rt"], 500 / (12 * (1 + 700 * 14 / (3 * 500 * 40))) ** 0.5)

    def test_ltb_short_unbraced(self):
        r = si.lateral_torsional_buckling(1000, 500, 40, 700, 14, 345, 241.5, 1.0)
        self.assertEqual((r["eq"], r["Fnc"]), ("133", 345))

    def test_check_negative_stresses(self):
        r = si.check_negative(**NEG)
        f = 3000e6 / r["Snc"]["S_bot"] + 5500e6 / r["Scr"]["S_bot"]
        self.assertAlmostEqual(r["f_comp"], f)
        self.assertEqual(r["Fnc"], min(r["flb"]["Fnc"], r["ltb"]["Fnc"]))
        self.assertEqual(r["Fnt"], 345)

    def test_hybrid_out_of_scope(self):
        with self.assertRaises(ValueError):
            si.check_negative(**dict(NEG, Fyw=250))


class HeSoKhopFileThamChieu(unittest.TestCase):
    REF = HERE.parent / "references"

    def test_constants(self):
        self.assertEqual((si.E, si.PHI_F, si.FY_COMPACT_MAX), (200000.0, 1.00, 485.0))
        t16 = (self.REF / "phan-6-thep-16-mat-cat-dac-chac.md").read_text(encoding="utf-8")
        self.assertIn("`Mn = Mp · (1,07 − 0,7·Dp / Dt)` (pt 118)", t16)
        self.assertIn("`Dp ≤ 0,42·Dt` (pt 124)", t16)
        t15 = (self.REF / "phan-6-thep-15-ttgh-su-dung-khong-hoi-phuc.md").read_text(encoding="utf-8")
        self.assertIn("`2·Dcp / tw ≤ 3,76·√(E / Fyc)` (pt 113)", t15)

    def test_print_errors_recorded(self):
        loi = (self.REF / "LOI-IN.md").read_text(encoding="utf-8")
        self.assertIn("Bảng D1 (tr.238)", loi)
        self.assertIn("D3.2 (tr.241)", loi)
        for s in ("pt (89) (tr.102", "pt (135) (tr.116", "Pt (141) (tr.117"):
            self.assertIn(s, loi)


class CLI(unittest.TestCase):
    def test_negative_report(self):
        out = io.StringIO()
        args = ["steel-negative"] + [f"--{k.replace('_kNm', '')}={v}" for k, v in NEG.items()]
        with contextlib.redirect_stdout(out):
            bc.main(args)
        text = out.getvalue()
        for s in ("pt 125", "pt 126", "pt 128", "pt 134", "Rb", "ĐẠT"):
            self.assertIn(s, text)

    def test_continuous_my_from_d2(self):
        text = self.run_cli("--Mu=9000", "--continuous", "--n=8", "--MD1=2000", "--MD2=800")
        self.assertIn("Phụ lục D2", text)
        self.assertIn("pt 119", text)

    def run_cli(self, *extra):
        args = ["steel-flexure"] + [f"--{k}={v}" for k, v in BASE.items()] + list(extra)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            bc.main(args)
        return out.getvalue()

    def test_report(self):
        text = self.run_cli("--Mu=12000")
        for s in ("Bảng D1", "pt 113", "pt 118", "pt 124", "ĐẠT"):
            self.assertIn(s, text)

    def test_noncompact_exit_1(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            self.run_cli("--tw=8")
        self.assertEqual(e.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
