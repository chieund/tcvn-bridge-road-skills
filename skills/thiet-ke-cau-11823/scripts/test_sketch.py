"""Kiểm tra sketch.py: SVG hợp lệ, chỉ hiện số có đầu vào, nguồn rõ, thiếu đầu vào thì không vẽ."""
import io
import pathlib
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from contextlib import redirect_stderr, redirect_stdout

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sketch  # noqa: E402

NS = {"svg": "http://www.w3.org/2000/svg"}


def _texts(svg: str):
    root = ET.fromstring(svg)
    return [t.text or "" for t in root.iter("{http://www.w3.org/2000/svg}text")]


def _run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = sketch.main(argv)
    return code, out.getvalue(), err.getvalue()


class SketchOutput(unittest.TestCase):
    def test_full_inputs_render_valid_svg(self):
        code, svg, _ = _run(["--L", "30", "--B", "9", "--lanes", "2", "--girders", "5",
                             "--S", "2000", "--h", "1500", "--ts", "200",
                             "--as-bars", "8D25", "--stirrup", "D12@150",
                             "--flex", "ĐẠT", "--shear", "KHÔNG ĐẠT"])
        self.assertEqual(code, 0)
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith("svg"))
        texts = _texts(svg)
        self.assertIn("L = 30 m (đầu vào)", texts)
        self.assertIn("B = 9 m (đầu vào)", texts)
        self.assertIn("S = 2000 mm (đầu vào)", texts)
        self.assertIn("bản t = 200 mm (đầu vào)", texts)
        self.assertIn("Cốt thép chịu uốn: 8D25", texts)
        self.assertIn("Kiểm tra cắt: KHÔNG ĐẠT", texts)

    def test_missing_optional_inputs_are_marked_not_invented(self):
        code, svg, _ = _run(["--L", "30", "--B", "9"])
        self.assertEqual(code, 0)
        texts = " | ".join(_texts(svg))
        self.assertIn("Chiều cao dầm h: chưa có", texts)
        self.assertIn("chiều dày bản: chưa có", texts)
        self.assertIn("Số dầm: chưa có", texts)
        self.assertIn("Cốt thép chịu uốn: chưa có", texts)
        self.assertIn("Kiểm tra uốn: chưa kiểm tra", texts)
        # không có số dầm, S, h, ts nào xuất hiện nếu không được nhập
        self.assertNotIn("mm (đầu vào)", texts)

    def test_every_result_line_has_a_source(self):
        _, svg, _ = _run(["--L", "30", "--B", "9", "--flex", "ĐẠT"])
        results = [t for t in _texts(svg) if t.startswith("[nguồn:")]
        self.assertEqual(len(results), 4)

    def test_user_text_is_escaped(self):
        _, svg, _ = _run(["--L", "30", "--B", "9", "--as-bars", "<script>x</script>"])
        self.assertNotIn("<script>", svg)
        self.assertIn("&lt;script&gt;", svg)

    def test_failing_check_is_red(self):
        _, svg, _ = _run(["--L", "30", "--B", "9", "--shear", "KHÔNG ĐẠT"])
        self.assertIn('fill="#b00"', svg)

    def test_disclaimer_present(self):
        _, svg, _ = _run(["--L", "30", "--B", "9"])
        self.assertIn("Cần kỹ sư kiểm chứng", svg)


class SketchInputs(unittest.TestCase):
    def test_missing_span_exits_2_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            target = pathlib.Path(d) / "x.svg"
            code, out, err = _run(["--B", "9", "--out", str(target)])
            self.assertEqual(code, 2)
            self.assertIn("THIẾU ĐẦU VÀO: --L", err)
            self.assertFalse(target.exists())

    def test_missing_width_exits_2(self):
        code, _, err = _run(["--L", "30"])
        self.assertEqual(code, 2)
        self.assertIn("--B", err)

    def test_out_file_written(self):
        with tempfile.TemporaryDirectory() as d:
            target = pathlib.Path(d) / "cau.svg"
            code, out, _ = _run(["--L", "30", "--B", "9", "--out", str(target)])
            self.assertEqual(code, 0)
            ET.fromstring(target.read_text(encoding="utf-8"))
            self.assertIn("Đã ghi", out)


if __name__ == "__main__":
    unittest.main()
