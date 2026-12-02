"""Test steel-shear (Điều 10.9) và steel-fatigue (Điều 6.1.2) — Phần 6.

Run:  python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts
"""
import contextlib
import io
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
REF = HERE.parent / "references"
sys.path.insert(0, str(HERE))
import bridge_calc as bc  # noqa: E402
import steel_fatigue as sf  # noqa: E402
import steel_i as si  # noqa: E402


def run(args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        bc.main(args)
    return out.getvalue()


class HeSoC(unittest.TestCase):
    """pt 151–153 (tr.121)."""

    def test_three_ranges(self):
        Fy, k = 345.0, 5.0
        s = math.sqrt(si.E * k / Fy)
        self.assertEqual(si.shear_ratio_C(1000, 1000 / (1.0 * s), Fy, k)[:2], (1.0, "151"))
        C, eq, _ = si.shear_ratio_C(1000, 1000 / (1.3 * s), Fy, k)
        self.assertEqual(eq, "152")
        self.assertAlmostEqual(C, 1.12 / 1.3)
        C, eq, printed = si.shear_ratio_C(1000, 1000 / (2.0 * s), Fy, k)
        self.assertEqual(eq, "153")
        self.assertAlmostEqual(C, 1.57 / 4.0)
        self.assertAlmostEqual(printed, 1.57 / 4.0 / s)

    def test_continuous_at_limits(self):
        Fy, k = 345.0, 6.4
        s = math.sqrt(si.E * k / Fy)
        for edge in (1.12, 1.40):
            lo = si.shear_ratio_C(1000, 1000 / (edge * s * (1 - 1e-9)), Fy, k)[0]
            hi = si.shear_ratio_C(1000, 1000 / (edge * s * (1 + 1e-9)), Fy, k)[0]
            self.assertAlmostEqual(lo, hi, places=2)

    def test_k(self):
        self.assertAlmostEqual(si.shear_k(1600, 1600), 10.0)
        self.assertAlmostEqual(si.shear_k(1600, 3000), 5 + 5 / (3000 / 1600) ** 2)


class SucKhangCat(unittest.TestCase):
    def test_interior_panel_hand_calc(self):
        # D = 1600, tw = 14, Fyw = 345, d0 = 3000, cánh 400×25 / 450×30
        r = si.check_shear(1600, 14, 345, 1800, d0=3000, bfc=400, tfc=25, bft=450, tft=30)
        Vp = 0.58 * 345 * 1600 * 14
        k = 5 + 5 / (3000 / 1600) ** 2
        C = 1.57 / (1600 / 14) ** 2 * (2e5 * k / 345)
        Vn = Vp * (C + 0.87 * (1 - C) / math.sqrt(1 + (3000 / 1600) ** 2))
        self.assertAlmostEqual(r["Vp"], Vp)
        self.assertAlmostEqual(r["Vn"], Vn)
        self.assertEqual(r["case"], "10.9.3.2 (pt 149)")
        self.assertTrue(r["ok"])

    def test_pt155_when_flanges_small(self):
        r = si.check_shear(1600, 14, 345, d0=3000, bfc=200, tfc=12, bft=200, tft=12)
        self.assertGreater(r["ratio148"], 2.5)
        a = 3000 / 1600
        self.assertAlmostEqual(r["Vn"], r["Vp"] * (r["C"] + 0.87 * (1 - r["C"]) / (math.sqrt(1 + a * a) + a)))

    def test_unstiffened_and_wide_spacing(self):
        r0 = si.check_shear(1200, 12, 345)
        r1 = si.check_shear(1200, 12, 345, d0=4000, bfc=400, tfc=25, bft=400, tft=25)   # > 3D
        self.assertEqual(r0["k"], 5.0)
        self.assertFalse(r1["stiffened"])
        self.assertAlmostEqual(r0["Vn"], r1["Vn"])
        self.assertAlmostEqual(r0["Vn"], r0["C"] * r0["Vp"])

    def test_end_panel(self):
        r = si.check_shear(1600, 14, 345, d0=2000, end_panel=True)
        self.assertEqual(r["case"], "10.9.3.3 (pt 156)")
        self.assertAlmostEqual(r["Vn"], r["C"] * r["Vp"])
        self.assertFalse(si.check_shear(1600, 14, 345, d0=2500, end_panel=True)["end_d0_ok"])

    def test_web_slenderness_limit(self):
        self.assertFalse(si.check_shear(1600, 10, 345, Vu_kN=1)["ok"])          # 160 > 150
        self.assertTrue(si.check_shear(1600, 10, 345, d0=1600, longitudinal=True,
                                       bfc=400, tfc=25, bft=400, tft=25)["dim_ok"])

    def test_interior_needs_flanges(self):
        with self.assertRaises(ValueError):
            si.check_shear(1600, 14, 345, d0=3000)


class Moi(unittest.TestCase):
    def test_tables_match_reference(self):
        text = (REF / "phan-6-mo-bang3-tiep.md").read_text(encoding="utf-8")
        b4 = dict(re.findall(r"^\| (A|B|B′|C|C′|D|E|E′) \| (\d+) \|$",
                             text.split("## I. Bảng 4")[1].split("## J.")[0], re.M))
        b7 = dict(re.findall(r"^\| (A|B|B′|C|C′|D|E|E′) \| (\d+) \|$",
                             text.split("## L. Bảng 7")[1], re.M))
        b5 = dict(re.findall(r"^\| (A|B|B′|C|C′|D|E|E″) \| ([\d,]+) \|$",
                             text.split("## J. Bảng 5")[1].split("## K.")[0], re.M))
        for cat, c in sf.CATEGORIES.items():
            key = cat.replace("'", "′")
            self.assertEqual(c["adtt_inf"], int(b4[key]), cat)
            self.assertEqual(c["th"], float(b7[key]), cat)
            self.assertAlmostEqual(c["A"], float(b5[key.replace("E′", "E″")].replace(",", ".")) * 1e11, delta=1e3, msg=cat)

    def test_gamma_matches_phan3(self):
        self.assertEqual(sf.GAMMA["I"], bc.LIMIT_STATES["fat1"]["ll"])
        self.assertEqual(sf.GAMMA["II"], bc.LIMIT_STATES["fat2"]["ll"])

    def test_bang6(self):
        self.assertEqual(sf.cycles_per_truck("simple", 40), 1.0)
        self.assertEqual(sf.cycles_per_truck("simple", 12), 2.0)
        self.assertEqual(sf.cycles_per_truck("continuous-support", 30), 1.5)
        self.assertEqual(sf.cycles_per_truck("cantilever", 30), 5.0)
        self.assertEqual(sf.cycles_per_truck("transverse", 6), 2.0)

    def test_combo_selection_and_finite_life(self):
        r = sf.check("C", 20, adtt_sl=1291, n=1)
        self.assertEqual((r["combo"], r["resist"], r["demand"]), ("I", 69.0, 30.0))
        r = sf.check("C", 20, adtt_sl=1290, n=1)
        N = 365 * 75 * 1290
        self.assertEqual(r["combo"], "II")
        self.assertAlmostEqual(r["resist"], (14.4e11 / N) ** (1 / 3))
        self.assertAlmostEqual(r["demand"], 15.0)

    def test_infinite_life_threshold_consistent(self):
        # Bảng 4 là ADTT_SL tại đó Mỏi II hữu hạn (n = 1) tương đương Mỏi I vô hạn: 0,75/(A/N)^(1/3) ≈ 1,50/(ΔF)TH
        for cat, c in sf.CATEGORIES.items():
            finite = (c["A"] / (365 * 75 * c["adtt_inf"])) ** (1 / 3)
            self.assertAlmostEqual(0.75 / finite, 1.50 / c["th"], delta=0.1 * 1.50 / c["th"], msg=cat)

    def test_adtt_single_lane(self):
        self.assertEqual(sf.adtt_single_lane(2000, 1), 2000)
        self.assertEqual(sf.adtt_single_lane(2000, 2), 1700)
        self.assertEqual(sf.adtt_single_lane(2000, 4), 1600)


class CLI(unittest.TestCase):
    def test_steel_shear(self):
        text = run(["steel-shear", "--D", "1600", "--tw", "14", "--Fyw", "345", "--d0", "3000",
                    "--bfc", "400", "--tfc", "25", "--bft", "450", "--tft", "30", "--Vu", "1800"])
        self.assertIn("Điều 10.9", text)
        self.assertIn("pt 149", text)
        self.assertIn("⚠ pt 153", text)
        self.assertIn("Kết luận: ĐẠT", text)

    def test_steel_shear_missing_flanges_exit_2(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            bc.main(["steel-shear", "--D", "1600", "--tw", "14", "--Fyw", "345", "--d0", "3000"])
        self.assertEqual(e.exception.code, 2)

    def test_steel_fatigue(self):
        text = run(["steel-fatigue", "--category", "E", "--delta-f", "20", "--adtt-sl", "500",
                    "--member", "simple", "--length", "40"])
        self.assertIn("Mỏi II", text)
        self.assertIn("pt 3", text)
        self.assertIn("ĐẠT", text)

    def test_steel_fatigue_member_needs_length(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            bc.main(["steel-fatigue", "--category", "C", "--delta-f", "20", "--adtt-sl", "500",
                     "--member", "simple"])
        self.assertEqual(e.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
