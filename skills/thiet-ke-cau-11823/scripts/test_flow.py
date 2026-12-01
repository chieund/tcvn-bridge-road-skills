"""Kiểm tra luồng bridge_calc.py hl93 --json -> sketch.py --from: số trên hình khớp số đã tính."""
import io
import json
import pathlib
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from contextlib import redirect_stderr, redirect_stdout

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bridge_calc  # noqa: E402
import sketch  # noqa: E402


def _run(module, argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = module.main(argv)
    return code, out.getvalue(), err.getvalue()


class EnvelopeMatchesCalc(unittest.TestCase):
    def test_envelope_max_matches_governing_moment(self):
        L = 30
        r = bridge_calc.hl93_simple_span(L)
        env = bridge_calc.hl93_envelope(L)
        self.assertAlmostEqual(max(env["M_kNm"]), r["total"], delta=0.01 * r["total"])

    def test_support_shear_matches_calc(self):
        L = 30
        r = bridge_calc.hl93_simple_span(L)
        env = bridge_calc.hl93_envelope(L)
        self.assertAlmostEqual(env["V_gối"]["xe_tải_kN"], r["v_truck"], places=6)
        self.assertAlmostEqual(env["V_gối"]["tandem_kN"], r["v_tandem"], places=6)
        self.assertAlmostEqual(env["V_gối"]["làn_kN"], r["v_lane"], places=6)

    def test_envelope_is_zero_at_supports(self):
        env = bridge_calc.hl93_envelope(30)
        self.assertAlmostEqual(env["M_kNm"][0], 0.0, places=6)
        self.assertAlmostEqual(env["M_kNm"][-1], 0.0, places=6)


class HL93JsonExport(unittest.TestCase):
    def test_json_written_with_expected_keys(self):
        with tempfile.TemporaryDirectory() as d:
            target = pathlib.Path(d) / "calc.json"
            _run(bridge_calc, ["hl93", "--L", "30", "--json", str(target)])
            self.assertTrue(target.exists())
            doc = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(doc["geometry"]["L"], 30)
            self.assertEqual(len(doc["moment"]["x_m"]), len(doc["moment"]["M_kNm"]))
            self.assertIn("V_gối", doc["shear"])


class SketchFromJson(unittest.TestCase):
    def _calc(self, d):
        target = pathlib.Path(d) / "calc.json"
        _run(bridge_calc, ["hl93", "--L", "30", "--json", str(target)])
        return target

    def test_moment_chart_shows_calc_maximum(self):
        with tempfile.TemporaryDirectory() as d:
            src = self._calc(d)
            env = bridge_calc.hl93_envelope(30)
            code, svg, _ = _run(sketch, ["--from", str(src), "--B", "9"])
            self.assertEqual(code, 0)
            ET.fromstring(svg)
            self.assertIn("<polyline", svg)
            self.assertIn(f"M max = {max(env['M_kNm']):.1f} kN·m", svg)

    def test_shear_values_come_from_json(self):
        with tempfile.TemporaryDirectory() as d:
            src = self._calc(d)
            env = bridge_calc.hl93_envelope(30)
            v = env["V_gối"]
            _, svg, _ = _run(sketch, ["--from", str(src), "--B", "9"])
            self.assertIn(f"{v['xe_tải_kN']:.1f} / {v['tandem_kN']:.1f} / {v['làn_kN']:.1f} kN", svg)

    def test_cli_overrides_json(self):
        with tempfile.TemporaryDirectory() as d:
            src = self._calc(d)
            _, svg, _ = _run(sketch, ["--from", str(src), "--B", "12"])
            self.assertIn("B = 12 m", svg)

    def test_missing_width_still_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            src = self._calc(d)
            code, _, err = _run(sketch, ["--from", str(src)])
            self.assertEqual(code, 2)
            self.assertIn("--B", err)


if __name__ == "__main__":
    unittest.main()
