"""Kiểm nhanh lệnh CLI rc-column, earth-pressure, wall-stability (đã ghép vào bridge_calc.py)."""
import contextlib
import io
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bridge_calc as bc  # noqa: E402


def run(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        bc.main(argv)
    return buf.getvalue()


class CliTuongCot(unittest.TestCase):
    def test_rc_column(self):
        t = run(["rc-column", "--b", "500", "--h", "800", "--fc", "30", "--fy", "420", "--n", "12", "--db", "25",
                 "--cover", "50", "--Pu", "2000", "--Mu", "400", "--Muy", "200", "--lu", "8", "--K", "1.5", "--sway"])
        for s in ("pt 46", "δs", "ĐẠT"):
            self.assertIn(s, t)

    def test_earth_pressure(self):
        t = run(["earth-pressure", "--phi", "30", "--delta", "20", "--H", "6", "--gamma", "19", "--gamma-sat", "20",
                 "--Dw", "2", "--qs", "10", "--ls", "abutment", "--case", "active"])
        self.assertIn("0.29731", t)
        self.assertIn("197.38", t)

    def test_wall_stability_ka_input(self):
        t = run(["wall-stability", "--H", "6", "--toe", "1", "--stem", "0.6", "--heel", "2.4", "--tbase", "0.6",
                 "--ka", "0.333", "--gamma-c", "24", "--gamma-s", "19", "--heq", "0.6", "--phi-f", "30", "--qn", "0.6"])
        self.assertIn("KẾT LUẬN CHUNG: ĐẠT", t)

    def test_wall_stability_from_phi(self):
        t = run(["wall-stability", "--H", "6", "--toe", "1", "--stem", "0.6", "--heel", "2.4", "--tbase", "0.6",
                 "--phi-s", "30", "--ls-auto", "--gamma-c", "24", "--gamma-s", "19", "--phi-f", "30", "--qn", "0.6"])
        self.assertIn("0.3333", t)
        self.assertIn("heq theo Bảng 22", t)

    def test_wall_stability_missing_ka(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            bc.main(["wall-stability", "--H", "6", "--toe", "1", "--stem", "0.6", "--heel", "2.4", "--tbase", "0.6"])
        self.assertEqual(e.exception.code, 2)

    def test_pile_group(self):
        t = run(["pile-group", "--kind", "driven", "--rows", "3", "--cols", "3", "--D", "400", "--s", "1200", "--soil", "roi",
                 "--Rn1", "1500", "--RR1", "675", "--Pu", "5500", "--Q", "4500", "--case", "16", "--Db", "6000",
                 "--z-bear", "9000", "--N160", "25", "--S-allow", "25"])
        self.assertIn("pt 52", t)
        self.assertIn("KẾT LUẬN: KHÔNG ĐẠT", t)

    def test_mse_wall(self):
        t = run(["mse-wall", "--H", "6", "--L", "5", "--reinf", "strip", "--Sv", "0.75", "--phi-r", "34", "--gamma-r", "19.6",
                 "--phi-f", "30", "--gamma-f", "18.6", "--ls-auto", "--b", "50", "--t", "4", "--Sh", "0.375", "--Fy", "450",
                 "--qR", "0.6", "--phi", "30", "--embed", "0.6", "--embed-case", "scour"])
        self.assertIn("KẾT LUẬN CHUNG: ĐẠT", t)

    def test_culvert_metal(self):
        t = run(["culvert", "--type", "metal", "--D", "1800", "--H-fill", "1.5", "--gamma-s", "18.64", "--A", "2.05",
                 "--I", "39.2", "--r", "4.37", "--Fy", "228", "--Fu", "310", "--corr", "steel-12.7", "--seam", "300",
                 "--live", "HL93"])
        self.assertIn("0.41327", t)


    def test_railing_wall(self):
        t = run(["railing", "--level", "TL-4", "--type", "wall", "--H", "860", "--Mw", "30", "--Mc", "40"])
        self.assertIn("2708.4", t)
        self.assertIn("Rw = 251.9 kN", t)

    def test_joint(self):
        t = run(["joint", "--L", "60", "--zone", "north", "--Tset", "25", "--H", "80", "--VS", "100", "--fci", "35",
                 "--t-set", "90", "--t-end", "10000", "--gap-set", "50"])
        self.assertIn("pt (46)", t)
        self.assertIn("khe hở đơn", t)


    def test_culvert_rc_designs(self):
        t = run(["culvert", "--type", "rcpipe-design", "--D", "1500", "--h", "150", "--cover", "26", "--db", "8", "--fc", "35",
                 "--fy", "420", "--Mu", "30", "--Nu", "50", "--Vu", "60", "--Ms", "20", "--Ns", "35", "--Sl", "50"])
        self.assertIn("pt (41)", t)
        t = run(["culvert", "--type", "rcbox-design", "--precast", "--h", "300", "--d", "250", "--fc", "28", "--fy", "420",
                 "--Mu", "80", "--Vu", "150", "--H-fill", "1.5", "--single-cell", "--cover", "50", "--As", "800"])
        self.assertIn("11.4", t)

    def test_earth_pressure_mo(self):
        t = run(["earth-pressure", "--phi", "30", "--gamma", "19", "--H", "6", "--kh", "0.2"])
        self.assertIn("0.47326", t)
        self.assertIn("ngoài bản in", t)


if __name__ == "__main__":
    unittest.main()
