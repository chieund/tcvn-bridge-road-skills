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


if __name__ == "__main__":
    unittest.main()
