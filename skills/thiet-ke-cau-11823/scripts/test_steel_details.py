"""Test steel-stud (Điều 10.10) và steel-stiffener (Điều 10.11) — Phần 6.

Run:  python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts
"""
import contextlib
import io
import math
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bridge_calc as bc  # noqa: E402
import steel_details as sd  # noqa: E402
REF = pathlib.Path(__file__).resolve().parent.parent / "references"


def run(args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        bc.main(args)
    return out.getvalue()


STUD = dict(d=22, h=150, n_row=3, fc=30, Ec=30000, bs=2400, ts=200, steel_force=1.6e7,
            Vf_N=300e3, Q=1.2e7, I=6e10, adtt_sl=500, n_cycles=1)


class NeoDinh(unittest.TestCase):
    def test_fatigue_infinite_and_finite(self):
        Zr, combo, _, _ = sd.stud_fatigue_Zr(22, 960, 1)
        self.assertEqual((combo, Zr), ("I", 38 * 22 ** 2))
        Zr, combo, N, a = sd.stud_fatigue_Zr(22, 500, 1.5)
        self.assertEqual(combo, "II")
        self.assertAlmostEqual(N, 365 * 75 * 1.5 * 500)
        self.assertAlmostEqual(a, 238 - 29.5 * math.log10(N))
        self.assertAlmostEqual(Zr, a * 22 ** 2)

    def test_pitch_pt158(self):
        r = sd.check_studs(**STUD)
        self.assertAlmostEqual(r["Vsr"], 300e3 * 1.2e7 / 6e10)
        self.assertAlmostEqual(r["p_req"], 3 * r["Zr"] / r["Vsr"])
        self.assertEqual(r["p_max"], min(r["p_req"], 600))
        self.assertEqual(r["p_min"], 6 * 22)

    def test_Qn_pt181(self):
        Qn, conc, steel, Asc = sd.stud_Qn(22, 30, 30000)
        self.assertAlmostEqual(Asc, math.pi * 22 ** 2 / 4)
        self.assertAlmostEqual(conc, 0.5 * Asc * math.sqrt(30 * 30000))
        self.assertAlmostEqual(steel, Asc * 415)
        self.assertEqual(Qn, min(conc, steel))

    def test_number_of_studs(self):
        r = sd.check_studs(**STUD)
        self.assertAlmostEqual(r["Pp"], min(0.85 * 30 * 2400 * 200, 1.6e7))
        self.assertEqual(r["n_req"], math.ceil(r["Pp"] / (0.85 * r["Qn"])))
        r = sd.check_studs(**STUD, Pn_force=True)
        self.assertAlmostEqual(r["Pn"], min(1.6e7, 0.45 * 30 * 2400 * 200))
        self.assertAlmostEqual(r["PT"], r["Pp"] + r["Pn"])

    def test_detailing(self):
        r = sd.check_studs(**dict(STUD, h=80), pitch=100, row_spacing=80)
        self.assertFalse(r["h_d_ok"])            # 80/22 < 4
        self.assertFalse(r["pitch_ok"])          # < 6d
        self.assertFalse(r["transverse_ok"])     # < 4d

    def test_Ec_phan5(self):
        self.assertAlmostEqual(sd.concrete_Ec(35, 2400), 0.0017 * 2400 ** 2 * 35 ** 0.33)
        text = (HERE.parent / "references" / "phan-5-betong.md").read_text(encoding="utf-8")
        self.assertIn("Ec ≈ 31 650 MPa", text)


class NeoThepU(unittest.TestCase):
    """Neo thép U pt 166–168, 182 (tr.124, 128); neo bổ sung pt 169 (tr.125)."""

    def test_channel_fatigue(self):
        # ADTT 2000 ≥ 1850 -> Mỏi I: Zr = 368·150 = 55 200 N (pt 166)
        self.assertEqual(sd.channel_fatigue_Zr(150, 2000, 1)[:2], (368 * 150, "I"))
        self.assertEqual(sd.channel_fatigue_Zr(150, 1850, 1)[1], "I")
        # ADTT 500, n = 1: N = 365·75·500 = 13 687 500; log N = 7,13633; B = 1641 − 189·7,13633 = 292,23
        Zr, combo, N, B = sd.channel_fatigue_Zr(150, 500, 1)
        self.assertEqual((combo, N), ("II", 13687500))
        self.assertAlmostEqual(B, 292.23, delta=0.01)
        self.assertAlmostEqual(Zr, 292.23 * 150, delta=2)        # pt 167 với w = W

    def test_channel_Qn(self):
        # 0,3·(10 + 3,5)·150·√(30·30000) = 607,5·948,68 = 576 325 N
        self.assertAlmostEqual(sd.channel_Qn(10, 7, 150, 30, 30000), 576325, delta=5)

    def test_check_with_channel_and_nac(self):
        args = dict(STUD, d=None, h=None)
        r = sd.check_studs(**args, channel=dict(tf=10, tw=7, Lc=150), nac=dict(As=6000, fsr=50))
        self.assertEqual(r["kind"], "channel")
        self.assertNotIn("h_d_ok", r)
        self.assertEqual(r["p_min"], 0.0)
        self.assertAlmostEqual(r["Qr"], 0.85 * sd.channel_Qn(10, 7, 150, 30, 30000))
        self.assertAlmostEqual(r["nAC"], 6000 * 50 / r["Zr"])

    def test_nac_stud(self):
        # Neo đinh d22, ADTT 500: α = 238 − 29,5·7,13633 = 27,478; Zr = 27,478·484 = 13 299 N
        # nAC = 6000·50/13 299 = 22,56 -> 23 neo (pt 169)
        r = sd.check_studs(**STUD, nac=dict(As=6000, fsr=50))
        self.assertAlmostEqual(r["nAC"], 22.56, delta=0.01)
        self.assertEqual(r["nAC_req"], 23)

    def test_reference_matches_code(self):
        ref = (REF / "phan-6-thep-20-neo-chong-cat.md").read_text(encoding="utf-8")
        for s in ("`Zr = 368·W` (pt 166)", "`B = 1641 − 189·log N` (pt 168)", "**≥ 1850**",
                  "`nAC = As · fsr / Zr` (pt 169)", "hiểu w = W"):
            self.assertIn(s, ref)
        ref21 = (REF / "phan-6-thep-21-suon-tang-cung-ngang.md").read_text(encoding="utf-8")
        self.assertIn("`Qn = 0,3·(tf + 0,5·tw)·Lc·√(f'c·Ec)` (182)", ref21)


class SuonTrungGian(unittest.TestCase):
    def test_no_tension_field_uses_smaller(self):
        r = sd.transverse_stiffener(1600, 14, 345, 120, 12, 345, 3000, 400, pair=False)
        self.assertAlmostEqual(r["J"], 0.5)
        self.assertAlmostEqual(r["It1"], 1600 * 14 ** 3 * 0.5)
        self.assertAlmostEqual(r["It2"], 1600 ** 4 / 40 * (345 / 2e5) ** 1.5)
        self.assertEqual(r["It_req"], min(r["It1"], r["It2"]))
        self.assertAlmostEqual(r["It"], 12 * 120 ** 3 / 3)

    def test_tension_field_pt191(self):
        Vp = 0.58 * 345 * 1600 * 14
        r = sd.transverse_stiffener(1600, 14, 345, 120, 12, 345, 3000, 400, pair=False,
                                    Vu=2.5e6, Vn=3.0e6, C=0.4475)
        rho = (2.5e6 - 0.4475 * Vp) / (3.0e6 - 0.4475 * Vp)
        self.assertAlmostEqual(r["rho_w"], rho)
        self.assertAlmostEqual(r["It_req"], r["It1"] + (r["It2"] - r["It1"]) * rho)
        self.assertEqual(r["eq"], "191")

    def test_pair_inertia_and_limits(self):
        r = sd.transverse_stiffener(1600, 14, 345, 100, 8, 345, 1600, 500)
        self.assertAlmostEqual(r["It"], 8 * (2 * 100 + 14) ** 3 / 12)
        self.assertAlmostEqual(r["J"], 0.5)                       # 2,5 − 2 = 0,5
        self.assertFalse(r["ok183"])                              # 100 < 50 + 1600/30
        self.assertFalse(r["ok184"])                              # 100 < 0,25·500
        r = sd.transverse_stiffener(1600, 14, 345, 200, 10, 345, 1600, 400)
        self.assertLess(r["Fcrs"], 345)                            # 0,31E/(20)² = 155
        self.assertAlmostEqual(r["rho_t"], 345 / r["Fcrs"])


class SuonDocPt195(unittest.TestCase):
    def test_pt195(self):
        # (bt/bλ)·(D/(3·do))·Iλ = (150/120)·(1800/(3·2700))·4e6 = 1,25·0,2222·4e6 = 1,111e6 mm⁴
        r = sd.transverse_stiffener(1800, 14, 345, 150, 14, 345, 2700, 400, True, long_bl=120, long_Il=4e6)
        self.assertAlmostEqual(r["It195"], 1.25 * 1800 / 8100 * 4e6)
        self.assertEqual(r["ok195"], r["It"] >= r["It195"])
        r0 = sd.transverse_stiffener(1800, 14, 345, 150, 14, 345, 2700, 400, True)
        self.assertNotIn("It195", r0)
        r2 = sd.transverse_stiffener(1800, 14, 345, 150, 14, 345, 2700, 400, True, long_bl=120, long_Il=1e12)
        self.assertFalse(r2["ok195"])
        self.assertFalse(r2["ok"])


class SuonGoi(unittest.TestCase):
    def test_hand_calc(self):
        r = sd.bearing_stiffener(1600, 14, 345, 180, 20, 345, 2.5e6, clip=25)
        self.assertAlmostEqual(r["bt_max"], 0.48 * 20 * math.sqrt(2e5 / 345))
        self.assertAlmostEqual(r["Apn"], 2 * (180 - 25) * 20)
        self.assertAlmostEqual(r["Rsb_r"], 1.4 * r["Apn"] * 345)
        self.assertAlmostEqual(r["Ag"], 2 * 180 * 20 + (18 * 14 + 20) * 14)
        I = 20 * 374 ** 3 / 12 + (18 * 14 + 20) * 14 ** 3 / 12 - 20 * 14 ** 3 / 12
        self.assertAlmostEqual(r["I"], I)
        self.assertAlmostEqual(r["KL"], 1200)
        Pe = math.pi ** 2 * 2e5 * r["Ag"] / (1200 / math.sqrt(I / r["Ag"])) ** 2
        P0 = 345 * r["Ag"]
        self.assertAlmostEqual(r["Pn"], 0.658 ** (P0 / Pe) * P0)
        self.assertTrue(r["ok"])

    def test_web_strip_reduced_when_weaker(self):
        r = sd.bearing_stiffener(1600, 14, 250, 180, 20, 345, 1e6)
        self.assertAlmostEqual(r["web_factor"], 250 / 345)

    def test_flange_edge_limits_Apn(self):
        r = sd.bearing_stiffener(1600, 14, 345, 200, 20, 345, 1e6, bf=300)
        self.assertAlmostEqual(r["Apn"], 2 * (300 - 14) / 2 * 20)
        self.assertTrue(r["notes"])


class CLI(unittest.TestCase):
    def test_stud(self):
        text = run(["steel-stud", "--d", "22", "--h", "150", "--n-row", "3", "--fc", "30", "--bs", "2400",
                    "--ts", "200", "--steel-force", "1.6e7", "--Vf", "300", "--Q", "1.2e7", "--I", "6e10",
                    "--adtt-sl", "500", "--continuous"])
        for s in ("Điều 10.10", "pt 158", "pt 165", "pt 181", "pt 177"):
            self.assertIn(s, text)

    def test_channel_cli(self):
        text = run(["steel-stud", "--channel-L", "150", "--channel-tf", "10", "--channel-tw", "7", "--n-row", "2",
                    "--fc", "30", "--bs", "2400", "--ts", "200", "--steel-force", "1.6e7", "--Vf", "300",
                    "--Q", "1.2e7", "--I", "6e10", "--adtt-sl", "500", "--nac-As", "6000", "--nac-fsr", "50"])
        for s in ("Neo thép U", "pt 167", "pt 168", "pt 182", "pt 169"):
            self.assertIn(s, text)
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            bc.main(["steel-stud", "--n-row", "2", "--fc", "30", "--bs", "2400", "--ts", "200",
                     "--steel-force", "1.6e7", "--Vf", "300", "--Q", "1.2e7", "--I", "6e10", "--adtt-sl", "500"])
        self.assertEqual(e.exception.code, 2)

    def test_stiffener_bearing(self):
        text = run(["steel-stiffener", "--kind", "bearing", "--D", "1600", "--tw", "14", "--Fyw", "345",
                    "--bt", "180", "--tp", "20", "--Fys", "345", "--Ru", "2500", "--clip", "25"])
        self.assertIn("pt 197–198", text)
        self.assertIn("Kết luận: ĐẠT", text)

    def test_stiffener_missing_input_exit_2(self):
        for args in (["--kind", "bearing"], ["--kind", "transverse"]):
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
                bc.main(["steel-stiffener", *args, "--D", "1600", "--tw", "14", "--Fyw", "345",
                         "--bt", "180", "--tp", "20", "--Fys", "345"])
            self.assertEqual(e.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
