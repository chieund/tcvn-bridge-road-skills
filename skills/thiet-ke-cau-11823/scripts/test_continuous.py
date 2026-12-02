"""Test continuous.py (HL-93 trên dầm liên tục) đối chiếu nghiệm giải tích và bridge_calc.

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
import continuous as ct  # noqa: E402


def il_value(spans, kind, where, a):
    """Tung độ đường ảnh hưởng tại vị trí tải a (lấy từ lưới dx = 0,1 m)."""
    xs, ys = ct.influence_line(spans, kind, where)
    k = round(a / ct.DX)
    assert abs(xs[k] - a) < 1e-9
    return ys[k]


class DuongAnhHuong(unittest.TestCase):
    """So với nghiệm giải tích dầm 2 nhịp bằng nhau, EI không đổi."""

    def test_support_moment_two_equal_spans(self):
        L = 10.0
        for a in (1.0, 4.0, 5.0, 8.3):
            exact = -a * (L * L - a * a) / (4 * L * L)
            self.assertAlmostEqual(il_value([L, L], "M", L, a), exact, places=9)
            # đối xứng: tải ở nhịp 2
            self.assertAlmostEqual(il_value([L, L], "M", L, 2 * L - a), exact, places=9)

    def test_middle_reaction_load_at_midspan(self):
        self.assertAlmostEqual(il_value([10.0, 10.0], "R", 1, 5.0), 11 / 16, places=9)

    def test_reactions_sum_to_one(self):
        spans = [20.0, 30.0, 25.0]
        for a in (0.0, 7.3, 20.0, 41.2, 75.0):
            total = sum(il_value(spans, "R", j, a) for j in range(4))
            self.assertAlmostEqual(total, 1.0, places=9)

    def test_single_span_reduces_to_simple_beam(self):
        L = 30.0
        for a in (3.0, 15.0, 22.4):
            exact = a * (L - 15.0) / L if a <= 15.0 else 15.0 * (L - a) / L
            self.assertAlmostEqual(il_value([L], "M", 15.0, a), exact, places=9)

    def test_spans_must_be_on_grid(self):
        with self.assertRaises(ValueError):
            ct.influence_line([30.05, 30.0], "M", 30.05)


class BoTrucKhongBatLoi(unittest.TestCase):
    """Điều 6.1.3.1 tr.25: trục không gây ứng lực lớn nhất phải bỏ qua."""

    def test_opposite_sign_axle_neglected(self):
        il = [0.0, 1.0, -1.0, 0.0]
        # hai trục 100 kN cách 1 ô lưới: trục thứ hai rơi vào tung độ âm -> bỏ qua
        best = ct.vehicle_extreme(il, [(0, 100.0), (1, 100.0)], +1)
        self.assertAlmostEqual(best, 100.0)
        worst = ct.vehicle_extreme(il, [(0, 100.0), (1, 100.0)], -1)
        self.assertAlmostEqual(worst, -100.0)


class HL93LienTuc(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.one = ct.hl93_continuous([30.0])
        cls.two = ct.hl93_continuous([30.0, 30.0])

    def test_single_span_reaction_matches_hl93(self):
        ref = bc.hl93_simple_span(30.0)
        r0 = self.one["reactions"][0]
        self.assertAlmostEqual(r0["truck"], ref["v_truck"], places=6)
        self.assertAlmostEqual(r0["tandem"], ref["v_tandem"], places=6)
        self.assertAlmostEqual(r0["lane"], ref["v_lane"], places=6)

    def test_single_span_midspan_moment_matches_hl93(self):
        mid = next(s for s in self.one["sections"] if abs(s["x"] - 15.0) < 1e-9)
        truck = bc.vehicle_moment(30.0, 15.0, bc.truck_configs())[0]
        self.assertAlmostEqual(mid["pos"]["truck"], truck, places=6)
        self.assertAlmostEqual(mid["pos"]["lane"], bc.lane_moment(30.0, 15.0), places=6)

    def test_lane_negative_moment_at_support(self):
        # đường ảnh hưởng mô men gối giữa âm trên cả hai nhịp -> -wL²/8
        sup = self.two["supports"][1]
        self.assertAlmostEqual(sup["neg"]["lane"], -9.3 * 30.0 ** 2 / 8, delta=0.5)

    def test_two_truck_rule_matches_independent_brute_force(self):
        # 2 xe 35/145/145, trục 145 cách 4,3 m, xe sau cách xe trước 15 m; 90%
        L = 30.0

        def m_b(a):
            if a < 0 or a > 2 * L:
                return 0.0
            a = a if a <= L else 2 * L - a
            return -a * (L * L - a * a) / (4 * L * L)

        trains = [[(0.0, 145), (4.3, 145), (8.6, 35), (23.6, 145), (27.9, 145), (32.2, 35)],
                  [(0.0, 35), (4.3, 145), (8.6, 145), (23.6, 35), (27.9, 145), (32.2, 145)]]
        worst = 0.0
        for axles in trains:
            for k in range(-400, 700):
                s = k * 0.1
                worst = min(worst, sum(p * min(m_b(s + o), 0.0) for o, p in axles))
        sup = self.two["supports"][1]
        self.assertAlmostEqual(sup["neg"]["two_trucks"], 0.9 * worst, delta=0.5)
        self.assertAlmostEqual(sup["neg"]["lane_90"], 0.9 * sup["neg"]["lane"], places=6)

    def test_governing_case_is_most_negative(self):
        n = self.two["supports"][1]["neg"]
        f = 1 + bc.IM["normal"] / 100
        case1 = min(n["truck"], n["tandem"]) * f + n["lane"]
        case2 = n["two_trucks"] * f + n["lane_90"]
        self.assertAlmostEqual(n["total"], min(case1, case2), places=6)

    def test_interior_reaction_uses_90pct_rule(self):
        r = self.two["reactions"][1]
        f = 1 + bc.IM["normal"] / 100
        case1 = max(r["truck"], r["tandem"]) * f + r["lane"]
        case2 = r["two_trucks"] * f + r["lane_90"]
        self.assertAlmostEqual(r["total"], max(case1, case2), places=6)
        self.assertNotIn("two_trucks", self.two["reactions"][0])

    def test_symmetry(self):
        r = self.two["reactions"]
        self.assertAlmostEqual(r[0]["total"], r[2]["total"], places=6)


class HeSoKhopFileThamChieu(unittest.TestCase):
    TEXT = (HERE.parent / "references" / "phan-2-3-tai-trong.md").read_text(encoding="utf-8")

    def test_two_truck_rule_locked(self):
        self.assertEqual((ct.TWO_TRUCK_GAP, ct.TWO_TRUCK_REAR, ct.FACTOR_TWO_TRUCKS), (15.0, 4.3, 0.9))
        self.assertIn("**là 15 000 mm**", self.TEXT)
        self.assertIn("**4 300 mm** (6.1.3.1, tr.24)", self.TEXT)
        self.assertIn("**90%** hiệu ứng của **2 xe tải**", self.TEXT)

    def test_axle_neglect_and_lane_patch_locked(self):
        self.assertIn("Các trục bánh xe không gây ra ứng lực lớn nhất", self.TEXT)
        self.assertIn("đoạn đường ảnh hưởng cùng", self.TEXT)


class Moi(unittest.TestCase):
    """Điều 6.1.4.1: một xe tải, trục 145 kN cách 9 000 mm, IM 15%, không làn, không m."""

    @classmethod
    def setUpClass(cls):
        cls.one = ct.hl93_continuous([30.0])
        cls.two = ct.hl93_continuous([30.0, 30.0])

    def test_single_span_matches_hl93_fatigue_truck(self):
        mid = next(s for s in self.one["sections"] if abs(s["x"] - 15.0) < 1e-9)
        ref = bc.vehicle_moment(30.0, 15.0, bc.truck_configs(1.0, bc.TRUCK_REAR_SPACING_FATIGUE))[0]
        self.assertAlmostEqual(mid["fatigue"]["pos"], ref, places=6)
        self.assertEqual(mid["fatigue"]["neg"], 0.0)

    def test_support_range_brute_force(self):
        L = 30.0

        def m_b(a):
            if a < 0 or a > 2 * L:
                return 0.0
            a = a if a <= L else 2 * L - a
            return -a * (L * L - a * a) / (4 * L * L)

        worst = 0.0
        for axles in ([(0.0, 35), (4.3, 145), (13.3, 145)], [(0.0, 145), (9.0, 145), (13.3, 35)]):
            for k in range(-200, 700):
                worst = min(worst, sum(p * min(m_b(k * 0.1 + o), 0.0) for o, p in axles))
        sup = next(s for s in self.two["sections"] if abs(s["x"] - 30.0) < 1e-9)
        self.assertAlmostEqual(sup["fatigue"]["neg"], worst, delta=0.05)
        self.assertEqual(sup["fatigue"]["pos"], 0.0)

    def test_range_with_im(self):
        for s in self.two["sections"]:
            f = s["fatigue"]
            self.assertAlmostEqual(f["range_im"], (f["pos"] - f["neg"]) * 1.15, places=6)


class CLI(unittest.TestCase):
    def test_json(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "c.json"
            with contextlib.redirect_stdout(io.StringIO()):
                bc.main(["continuous", "--spans", "20", "20", "--json", str(path)])
            doc = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(doc["geometry"]["spans"], [20.0, 20.0])
        self.assertEqual(len(doc["moment"]["x_m"]), len(doc["moment"]["M_min_kNm"]))
        self.assertEqual(len(doc["reactions_kN"]), 3)

    def test_continuous_command(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            bc.main(["continuous", "--spans", "30", "30"])
        text = out.getvalue()
        self.assertIn("Điều 6.1.3.1", text)
        self.assertIn("90%", text)
        self.assertIn("EI không đổi", text)
        self.assertIn("Điều 6.1.4", text)
        self.assertIn("biên độ", text)

    def test_off_grid_span_exits_2(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as e:
            bc.main(["continuous", "--spans", "30.05", "30"])
        self.assertEqual(e.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
