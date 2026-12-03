"""Test railing.py — lan can ô tô Phần 13 Điều 7.3.3–7.3.5 (tr.17–24).

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_railing.py
Đơn vị: N, mm, MPa. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import railing as rl  # noqa: E402

REF_DIR = HERE.parent / "references"
REF = (REF_DIR / "phan-13-lan-can.md").read_text(encoding="utf-8")
REF2 = (REF_DIR / "phan-13-lan-can-tiep.md").read_text(encoding="utf-8")
LOI = (REF_DIR / "LOI-IN.md").read_text(encoding="utf-8")


def _num(s):
    return float(s.replace("*", "").replace(" ", "").replace(" ", "").strip())


def _labels(res):
    return [b["nhan"] for b in res["buoc"]]


class KhopFileThamChieu(unittest.TestCase):
    def test_bang2_tung_o(self):
        i = REF.index("**Bảng 2 —")
        sec = REF[i:REF.index("- Hình 6", i)]
        rows = [ln for ln in sec.splitlines() if ln.startswith("|") and "**" in ln]
        self.assertEqual(len(rows), 7)
        for k, ln in enumerate(rows):
            cells = [c for c in ln.split("|")[2:] if c.strip()]
            vals = [_num(c) for c in cells]
            for j, lv in enumerate(("TL-1", "TL-2", "TL-3", "TL-4", "TL-5")):
                self.assertEqual(rl.TABLE2[lv][k], vals[j], (lv, rl.TABLE2_KEYS[k]))

    def test_cong_thuc_co_trong_ref(self):
        for s in ("8·Mb + 8·Mw·H + Mc·Lc² / H", "Mb + Mw·H + Mc·Lc² / H", "16·Mp + N²·Pp·L",
                  "16·Mp + (N − 1)(N + 1)·Pp·L", "2·Mp + 2·Pp·L · Σ(i=1..N) i", "T = Rw / (Lc + 2H)",
                  "R'w = (Rw·Hw − Pp·HR) / Hw", "b = 2X + Wb ≤ L", "Pv = Fv · L / Lv"):
            self.assertIn(s, REF2, s)

    def test_loi_in_ft_bang3_va_he_so_12(self):
        self.assertIn("Ft dẫn \"Bảng 3\"", LOI)
        self.assertIn("hệ số 12 thừa", LOI)

    def test_do_day_han_hang(self):
        self.assertIn("| Hệ cột gắn mặt bên cạnh bản | **300 mm** |", REF)
        self.assertEqual(rl.MIN_OVERHANG["post_side_mounted"], 300)


class BangLuc(unittest.TestCase):
    def test_tl4(self):
        f = rl.design_forces("TL-4")
        self.assertEqual((f["Ft"], f["FL"], f["Fv"]), (240e3, 80e3, 80e3))
        self.assertEqual((f["Lt"], f["Lv"], f["He"], f["Hmin"]), (1070, 5500, 810, 810))

    def test_ten_cap_linh_hoat(self):
        self.assertEqual(rl.design_forces("tl5")["Ft"], 550e3)
        self.assertEqual(rl.design_forces("3")["level"], "TL-3")

    def test_tl6_khong_co(self):
        with self.assertRaises(ValueError):
            rl.design_forces("TL-6")


class TuongBeTong(unittest.TestCase):
    # Mb = 0, Mw = 30 kN·m/m = 30 000 N·mm/mm, Mc = 40 000 N·mm/mm, H = 860 mm, TL-4 (Lt = 1070)
    # pt 7: Lc = 535 + √(535² + 8·860·(30000·860)/40000) = 535 + √(286 225 + 4 437 600) = 2708,43
    # pt 6: Rw = 2/(5416,86 − 1070)·(8·30000·860 + 40000·2708,43²/860)
    #          = 2/4346,86·(206,4e6 + 341,19e6) = 251 950 N ≈ 252 kN ≥ 240 → Đạt
    # pt 19: T = 251 950/(2708,43 + 1720) = 56,9 N/mm
    def test_va_trong_doan(self):
        r = rl.wall_yield_line(0.0, 30000.0, 40000.0, 860.0, level="TL-4")
        self.assertAlmostEqual(r["Lc"], 2708.43, delta=0.1)
        self.assertAlmostEqual(r["Rw"] / 1e3, 251.95, delta=0.1)
        self.assertAlmostEqual(r["T"], 56.9, delta=0.1)
        self.assertEqual(r["Y"], 860.0)
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertIn("pt (6), tr.18", _labels(r))
        self.assertTrue(any("L1/2" in w for w in r["canh_bao"]))

    # Đầu tường pt 9: Lc = 535 + √(286 225 + 860·645) = 535 + √840 925 = 535 + 917,02 = 1452,02
    # pt 8: Rw = 2/(2904,04 − 1070)·(30000·860 + 40000·1452,02²/860)
    #          = 2/1834,04·(25,8e6 + 98,06e6) = 135 070 N < 240 kN → Không đạt
    def test_va_dau_tuong(self):
        r = rl.wall_yield_line(0.0, 30000.0, 40000.0, 860.0, level="TL-4", end=True)
        self.assertAlmostEqual(r["Lc"], 1452.02, delta=0.1)
        self.assertAlmostEqual(r["Rw"] / 1e3, 135.07, delta=0.1)
        self.assertEqual(r["ket_luan"], "Không đạt")
        self.assertIn("pt (9), tr.19", _labels(r))

    def test_Mb_tang_Rw(self):
        a = rl.wall_yield_line(0.0, 30000.0, 40000.0, 860.0, Lt=1070.0)
        b = rl.wall_yield_line(50e6, 30000.0, 40000.0, 860.0, Lt=1070.0)
        self.assertGreater(b["Rw"], a["Rw"])
        self.assertIsNone(a["ket_luan"])

    def test_He_va_H_min(self):
        # H = 700 < He 810 với TL-4 → Không đạt dù Rw lớn
        r = rl.wall_yield_line(0.0, 200000.0, 200000.0, 700.0, level="TL-4")
        self.assertGreater(r["Rw"], 240e3)
        self.assertEqual(r["ket_luan"], "Không đạt")

    def test_Lc_toi_uu(self):
        # Lc pt (7) là cực tiểu của Rw(Lc) theo pt (6): lệch Lc ±1% làm Rw tăng
        Mb, Mw, Mc, H, Lt = 0.0, 30000.0, 40000.0, 860.0, 1070.0
        f = lambda Lc: 2 / (2 * Lc - Lt) * (8 * Mb + 8 * Mw * H + Mc * Lc ** 2 / H)
        Lc = rl.wall_yield_line(Mb, Mw, Mc, H, Lt=Lt)["Lc"]
        self.assertLess(f(Lc), f(Lc * 1.01))
        self.assertLess(f(Lc), f(Lc * 0.99))

    def test_M_tu_cot_thep(self):
        # As = 1000 mm²/m, d = 150, f'c = 30, fy = 420: a = 1000·420/(0,85·30·1000) = 16,47 mm
        # Mn = 1000·420·(150 − 8,235) = 59,54e6 N·mm/m → 59 540 N·mm/mm
        r = rl.wall_moment_from_rebar(30.0, 1000.0, 150.0, 420.0)
        self.assertAlmostEqual(r["M"], 59540, delta=60)


class CotDam(unittest.TestCase):
    # Mp = 50 kN·m = 50e6 N·mm, Pp = 60 kN, L = 2000, Lt = 1070
    # N=1: 16·50e6/(4000 − 1070) = 800e6/2930 = 273 038 N
    # N=2: (800e6 + 4·60e3·2000)/(8000 − 1070) = 1280e6/6930 = 184 704 N
    # N=3: (800e6 + 8·60e3·2000)/(12000 − 1070) = 1760e6/10930 = 161 025 N
    # N=4: (800e6 + 16·120e6)/(16000 − 1070) = 2720e6/14930 = 182 184 N → min N = 3
    def test_giua(self):
        r = rl.post_and_beam(50e6, 60e3, 2000.0, level="TL-4", Y=850.0)
        tab = dict(r["table"])
        self.assertAlmostEqual(tab[1], 273038, delta=1)
        self.assertAlmostEqual(tab[2], 184704, delta=1)
        self.assertAlmostEqual(tab[3], 161025, delta=1)
        self.assertEqual(r["N"], 3)
        self.assertEqual(r["ket_luan"], "Không đạt")
        self.assertIn("pt (11), tr.19", _labels(r))

    # Đầu: N=1: (100e6 + 2·60e3·2000·1)/2930 = 340e6/2930 = 116 041 N
    #      N=2: (100e6 + 240e6·3)/6930 = 820e6/6930 = 118 326 N → min N = 1
    def test_dau(self):
        r = rl.post_and_beam(50e6, 60e3, 2000.0, Lt=1070.0, end=True)
        self.assertEqual(r["N"], 1)
        self.assertAlmostEqual(r["R"], 116041, delta=1)
        self.assertTrue(any("Li" in w for w in r["canh_bao"]))

    def test_bo_N_mau_am(self):
        # L = 500 < Lt/2: N=1 → 1000 − 1070 < 0, bỏ qua
        r = rl.post_and_beam(50e6, 60e3, 500.0, Lt=1070.0, N_max=4)
        self.assertNotIn(1, dict(r["table"]))


class TongHop(unittest.TestCase):
    # Rw = 300 kN, Hw = 810, RR = 100 kN, R'R = 60 kN, Pp = 50 kN, HR = 1070
    # Hình 7: R̄ = 400 kN; Ȳ = (100·1070 + 300·810)/400 = 875 mm
    # pt 17: R'w = (300·810 − 50·1070)/810 = 233,95 kN
    # Hình 8: R̄ = 50 + 60 + 233,95 = 343,95 kN; Ȳ = (50·1070 + 60·1070 + 233,95·810)/343,95 = 893,2 mm
    def test_hai_dang(self):
        r = rl.combined(300e3, 810.0, 1070.0, 50e3, RR=100e3, R2R=60e3, level="TL-4")
        self.assertAlmostEqual(r["R7"], 400e3)
        self.assertAlmostEqual(r["Y7"], 875.0)
        self.assertAlmostEqual(r["Rw_reduced"] / 1e3, 233.95, delta=0.01)
        self.assertAlmostEqual(r["R8"] / 1e3, 343.95, delta=0.01)
        self.assertAlmostEqual(r["Y8"], 893.2, delta=0.1)
        self.assertIn("Hình 8", r["mode"])
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_RR_tu_Mp(self):
        # RR = 16·20e6/(2·2000 − 1070) = 109 215 N; R'R = 320e6/(8000 − 1070) = 46 176 N
        r = rl.combined(300e3, 810.0, 1070.0, 50e3, Mp=20e6, L=2000.0, level="TL-4")
        self.assertAlmostEqual(r["RR"], 109215, delta=1)
        self.assertAlmostEqual(r["R2R"], 46176, delta=1)

    def test_tong_hop_thanh(self):
        # pt 4–5: R = 100 + 200 = 300 kN, Ȳ = (100·900 + 200·500)/300 = 633,3 mm < 810 → Không đạt
        r = rl.rail_resultant([100e3, 200e3], [900.0, 500.0], level="TL-4")
        self.assertAlmostEqual(r["Y"], 633.33, delta=0.01)
        self.assertEqual(r["ket_luan"], "Không đạt")


class BanHang(unittest.TestCase):
    # Mpost = 30e6, Pp = 60e3, Wb = 300, D = 250 → Md = 54 545 N·mm/mm, T = 109,1 N/mm
    # TL-4: Pv = 80e3·2000/5500 = 29 091 N; X = 300 → b = 900 ≤ 2000; Md = 29091·300/900 = 9697
    def test_luc(self):
        r = rl.deck_post_forces(30e6, 60e3, 300.0, 250.0, L=2000.0, X=300.0, level="TL-4")
        self.assertAlmostEqual(r["Md1"], 54545.45, delta=0.1)
        self.assertAlmostEqual(r["T1"], 109.09, delta=0.01)
        self.assertAlmostEqual(r["Pv"], 29090.9, delta=0.1)
        self.assertEqual(r["b"], 900.0)
        self.assertAlmostEqual(r["Md2"], 9696.97, delta=0.01)

    def test_b_gioi_han_L(self):
        r = rl.deck_post_forces(30e6, 60e3, 300.0, 250.0, Fv=80e3, L=1000.0, Lv=5500.0, X=600.0)
        self.assertEqual(r["b"], 1000.0)


if __name__ == "__main__":
    unittest.main()
