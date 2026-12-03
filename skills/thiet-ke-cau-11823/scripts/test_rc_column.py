"""Test rc_column.py — cột BTCT Phần 5 Điều 7.4 (tr.49–55), Phần 4 Điều 5.3.2.2.2.

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_rc_column.py
Đơn vị: N, mm, MPa. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import csv
import math
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rc_column as rc  # noqa: E402
import rc_flexure as rf  # noqa: E402

REF_DIR = HERE.parent / "references"
REF = (REF_DIR / "phan-5-nen-keo-cat-chung.md").read_text(encoding="utf-8")
BT = (REF_DIR / "phan-5-betong.md").read_text(encoding="utf-8")
P4 = (REF_DIR / "phan-4-phan-tich.md").read_text(encoding="utf-8")
LOI = (REF_DIR / "LOI-IN.md").read_text(encoding="utf-8")


def _section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


D = _section(REF, "## D. Điều 7.4", "## E. Điều 7.5")


def _labels(res):
    return [b["nhan"] for b in res["buoc"]]


def _sq400():
    # 400×400, 3Ø25 (1473 mm²) mỗi phía, d' = 60, d = 340
    return rc.rect_section(400, 400, [(1473, 60), (1473, 340)])


# ---------------------------------------------------------------------------
# Hằng số khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_gioi_han_cot_thep(self):
        self.assertIn("`As/Ag + Aps·fpu/(Ag·fy) ≤ 0,08` (pt 38)", D)
        self.assertEqual(rc.RHO_MAX, 0.08)
        self.assertIn("≥ 0,135·f'c/fy` (pt 40)", D)
        self.assertIn("không được lớn hơn 0,015", D)
        self.assertEqual((rc.RHO_MIN_COEF, rc.RHO_MIN_CAP), (0.135, 0.015))
        self.assertIn("**6** (mặt cắt tròn), **4** (chữ nhật); đường kính tối thiểu **16 mm**", D)
        self.assertEqual(rc.N_BARS_MIN, {"rect": 4, "circle": 6})
        self.assertEqual(rc.DB_MIN, 16.0)

    def test_suc_khang_doc_truc(self):
        self.assertIn("- Đai xoắn: `Pn = 0,85·[kc·f'c·(Ag − Ast − Aps)", D)
        self.assertIn("- Đai thường: `Pn = 0,80·[kc·f'c·(Ag − Ast − Aps)", D)
        self.assertEqual(rc.PN_FACTOR, {"spiral": 0.85, "tie": 0.80})
        self.assertIn("**kc = 0,85** khi f'c ≤ 70 MPa", D)
        self.assertIn("**0,02 cho mỗi 7 MPa** vượt 70 MPa, **kc ≥ 0,75**", D)

    def test_do_manh(self):
        self.assertIn("bỏ qua độ mảnh khi `K·λu/r < 22`", D)
        self.assertIn("`K·λu/r < 34 − 12·(M1/M2)`", D)
        self.assertEqual((rc.KLR_SWAY, rc.KLR_BRACED_A, rc.KLR_BRACED_B), (22.0, 34.0, 12.0))
        self.assertIn("`K·λu/r < 100`", D)
        self.assertIn("`EI = (Ec·Ig/5 + Es·Is)/(1 + βd)` (pt 41)", D)
        self.assertIn("`EI = (Ec·Ig/2,5)/(1 + βd)` (pt 42)", D)
        self.assertIn("**0,75** cho cấu kiện bê tông", P4)
        self.assertEqual(rc.PHI_K, 0.75)
        self.assertIn("`Cm = 0,6 + 0,4·M1b/M2b` (pt 6)", P4)
        self.assertIn("`Pe = π²·E·I / (K·λu)²` (pt 5)", P4)

    def test_hai_chieu_va_dai_xoan(self):
        self.assertIn("`1/Prxy = 1/Prx + 1/Pry − 1/(φ·Po)` (pt 46)", D)
        self.assertIn("**≥ 0,1·φ·f'c·Ag**", D)
        self.assertIn("`Mux/Mrx + Muy/Mry ≤ 1,0` (pt 48)", D)
        self.assertIn("`ρs ≥ 0,45·(Ag/Ac − 1)·f'c/fyh` (pt 49)", D)
        self.assertIn("**≤ 690 MPa**", D)
        self.assertIn("**≤ 520 MPa**", D)
        self.assertEqual(rc.FYH_MAX, {"4.3.3": 690.0, "khac": 520.0})

    def test_phi_va_loi_in(self):
        self.assertIn("`0,75 ≤ φ = 0,75 + 0,15·(εt − εcl)/(εtl − εcl) ≤ 0,9` — pt (13)", BT)
        self.assertIn("**εcu = 0,003**", BT)
        self.assertEqual(rc.ECU, 0.003)
        self.assertIn("Ast định nghĩa là \"giới hạn chảy quy định của cốt thép (MPa)\"", LOI)
        self.assertIn("\"Nhưng không được lớn hơn 0,015\" không rõ áp cho đại lượng nào", LOI)


# ---------------------------------------------------------------------------
# Hệ số
# ---------------------------------------------------------------------------
class HeSo(unittest.TestCase):
    def test_kc(self):
        self.assertAlmostEqual(rc.kc(30), 0.85)
        self.assertAlmostEqual(rc.kc(77), 0.83)       # 0,85 − 0,02
        self.assertAlmostEqual(rc.kc(150), 0.75)      # chặn dưới

    def test_phi_column(self):
        self.assertAlmostEqual(rc.phi_column(-0.001, 420), 0.75)
        self.assertAlmostEqual(rc.phi_column(0.0035, 420), 0.825)   # 0,75 + 0,15×1,5/3
        self.assertAlmostEqual(rc.phi_column(0.01, 420), 0.90)
        # fy = 690: εcl = 0,004, εtl = 0,008 → εt = 0,006 giữa khoảng
        self.assertAlmostEqual(rc.phi_column(0.006, 690), 0.825)


# ---------------------------------------------------------------------------
# Mặt cắt
# ---------------------------------------------------------------------------
class MatCat(unittest.TestCase):
    def test_hinh_tron_vien_phan(self):
        c = rc.circle_section(1000, 8, 25, 50)
        A, y = rc._view(c)["conc"](500)          # a = R: nửa hình tròn
        self.assertAlmostEqual(A, math.pi * 500 ** 2 / 2, places=3)
        self.assertAlmostEqual(500 - y, 4 * 500 / (3 * math.pi), places=6)
        self.assertAlmostEqual(c["Ast"], 8 * math.pi * 25 ** 2 / 4)
        self.assertAlmostEqual(sum(A for A, _ in c["bars"]), c["Ast"])
        self.assertAlmostEqual(c["rs"], 500 - 50 - 12.5)

    def test_chu_nhat_chu_vi(self):
        lx, ly, pts = rc.rect_perimeter_bars(500, 800, 12, 25, 50)
        self.assertEqual(len(pts), 12)
        Ab = math.pi * 25 ** 2 / 4
        self.assertAlmostEqual(sum(A for A, _ in lx), 12 * Ab)
        self.assertAlmostEqual(sum(A for A, _ in ly), 12 * Ab)
        self.assertEqual(lx[0][1], 62.5)
        self.assertEqual(lx[-1][1], 737.5)

    def test_dau_vao_sai(self):
        with self.assertRaises(ValueError):
            rc.rect_section(400, 400, [(1000, 450)])
        with self.assertRaises(ValueError):
            rc.rect_perimeter_bars(400, 400, 5, 20, 40)


# ---------------------------------------------------------------------------
# 7.4.2 và 7.4.4
# ---------------------------------------------------------------------------
class GioiHanVaDocTruc(unittest.TestCase):
    def test_gioi_han_dat(self):
        r = rc.reinforcement_limits(rc.circle_section(1000, 12, 25, 60), 30, 420)
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertIn("pt 38, tr.50", _labels(r))
        self.assertIn("pt 40, tr.50", _labels(r))

    def test_gioi_han_khong_dat(self):
        s = rc.rect_section(300, 300, [(4000, 50), (4000, 250)], n_bars=4, db=14)   # ρ = 0,089; db < 16
        r = rc.reinforcement_limits(s, 30, 420)
        self.assertEqual(r["ket_luan"], "Không đạt")
        c = rc.circle_section(800, 5, 20, 50)                                     # tròn n = 5 < 6
        self.assertEqual(rc.reinforcement_limits(c, 30, 420)["ket_luan"], "Không đạt")

    def test_pt40_tran_0015(self):
        # f'c = 50, fy = 420: 0,135×50/420 = 0,01607 > 0,015 → yêu cầu 0,015
        r = rc.reinforcement_limits(_sq400(), 50, 420)
        self.assertAlmostEqual(r["rho_min_req"], 0.015)

    def test_Pn_pt44_45(self):
        # Po = 0,85×30×(160000 − 2946) + 420×2946 = 4 004 877 + 1 237 320 = 5 242 197 N
        s = _sq400()
        r = rc.axial_resistance(s, 30, 420, "tie", Pu=3000e3)
        self.assertAlmostEqual(r["Po"], 5242197.0, delta=1)
        self.assertAlmostEqual(r["Pn"], 0.80 * 5242197.0, delta=1)
        self.assertAlmostEqual(r["Pr"], 0.75 * 0.80 * 5242197.0, delta=1)
        self.assertEqual(r["ket_luan"], "Đạt")                    # 3000 ≤ 3145 kN
        r2 = rc.axial_resistance(s, 30, 420, "spiral")
        self.assertAlmostEqual(r2["Pn"], 0.85 * 5242197.0, delta=1)
        self.assertIn("pt 44, tr.52", _labels(r2))


# ---------------------------------------------------------------------------
# Tương thích biến dạng
# ---------------------------------------------------------------------------
class TuongTac(unittest.TestCase):
    def test_diem_can_bang_tinh_tay(self):
        # c = 200: β1 = 0,85 − 0,05×2/7 = 0,835714; a = 167,143
        # Cc = 0,85×30×400×167,143 = 1 704 857 N, cánh tay đòn 200 − 83,571 = 116,429
        # thép trên εs = 0,003×140/200 = 0,0021 → 420; trừ bê tông chiếm chỗ: 1473×(420 − 25,5)
        # thép dưới εs = −0,003×140/200 → −420
        b1 = 0.85 - 0.05 * 2 / 7
        a = b1 * 200
        Cc = 0.85 * 30 * 400 * a
        Fs1 = 1473 * (420 - 25.5)
        Fs2 = -1473 * 420
        P = Cc + Fs1 + Fs2
        M = Cc * (200 - a / 2) + Fs1 * 140 - Fs2 * 140
        Pn, Mn, et, phi = rc.section_state(rc._view(_sq400()), 30, 420, 200.0)
        self.assertAlmostEqual(Pn, P, delta=1e-3)
        self.assertAlmostEqual(Mn, M, delta=1)
        self.assertAlmostEqual(et, 0.0021)
        self.assertAlmostEqual(phi, 0.755)                       # 0,75 + 0,15×0,1/3

    def test_nen_deu_bang_pt47(self):
        s = _sq400()
        Pn, Mn, et, phi = rc.section_state(rc._view(s), 30, 420, math.inf)
        self.assertAlmostEqual(Pn, 5242197.0, delta=1)
        self.assertAlmostEqual(Mn, 0.0, delta=1e-6)
        self.assertEqual(phi, 0.75)

    def test_uon_thuan_khop_rc_flexure(self):
        # Pu = 0, chỉ cốt kéo: khớp Mn của rc_flexure (khối ứng suất, fs = fy)
        s = rc.rect_section(400, 600, [(1500, 540)])
        mc = rc.moment_capacity(s, 30, 420, 0.0)
        fl = rf.flexure(30, 400, ds=540, As=1500, fy=420)
        # Mn quanh trọng tâm h/2 khi P = 0 bằng mômen ngẫu lực
        self.assertAlmostEqual(mc["Mn"], fl.Mn, delta=fl.Mn * 1e-6)
        self.assertAlmostEqual(mc["phi"], 0.90)

    def test_moment_capacity_dung_Pu(self):
        s = _sq400()
        mc = rc.moment_capacity(s, 30, 420, 1000e3)
        self.assertAlmostEqual(mc["phi"] * mc["Pn"], 1000e3, delta=1)
        self.assertIsNone(rc.moment_capacity(s, 30, 420, 4000e3))   # > Pr,max = 3145 kN

    def test_bieu_do_va_csv(self):
        s = rc.circle_section(1000, 12, 25, 60)
        cv = rc.interaction(s, 30, 420, "spiral", n=20)
        pts = cv["points"]
        self.assertAlmostEqual(pts[-1]["Pn"], -420 * s["Ast"])
        self.assertAlmostEqual(pts[-1]["Pr"], -0.9 * 420 * s["Ast"])
        self.assertTrue(all(p["Pr"] <= cv["Pr_max"] + 1e-6 for p in pts))
        with tempfile.TemporaryDirectory() as td:
            f = pathlib.Path(td) / "pm.csv"
            rc.write_csv(f, cv)
            rows = list(csv.reader(f.open(encoding="utf-8")))
        self.assertEqual(rows[0][:3], ["c_mm", "eps_t", "phi"])
        self.assertEqual(len(rows), len(pts) + 1)

    def test_kiem_tra_don_truc(self):
        s = _sq400()
        r = rc.check_uniaxial(s, 30, 420, 1000e3, 150e6)
        self.assertEqual(r["ket_luan"], "Đạt")
        r = rc.check_uniaxial(s, 30, 420, 1000e3, 400e6)
        self.assertEqual(r["ket_luan"], "Không đạt")
        self.assertIn("pt 13, tr.31", _labels(r))


# ---------------------------------------------------------------------------
# 7.4.3 Độ mảnh
# ---------------------------------------------------------------------------
class DoManh(unittest.TestCase):
    def test_bo_qua_co_giang(self):
        # r = 400/√12 = 115,47; K·λu/r = 3000/115,47 = 25,98 < 34 − 12×0,5 = 28
        r = rc.slenderness(_sq400(), 30, 1000e3, 3000, M1M2=0.5)
        self.assertTrue(r["ignored"])
        self.assertAlmostEqual(r["klr"], 3000 / (400 / math.sqrt(12)))
        self.assertEqual((r["delta_b"], r["delta_s"]), (1.0, 1.0))

    def test_khuech_dai_tinh_tay(self):
        # 400×400, Ec = 25 000 nhập, βd = 0,5, λu = 6000, có giằng, M1/M2 = −0,5
        # Ig = 400⁴/12 = 2,1333e9; EI pt 42 = 25000×2,1333e9/2,5/1,5 = 1,4222e13
        # Is = 2×1473×140² = 5,774e7; EI pt 41 = (25000×2,1333e9/5 + 2e5×5,774e7)/1,5 = 1,4810e13
        # Pe = π²×1,4810e13/6000² = 4,0602e6 N; Cm = 0,6 − 0,2 = 0,4
        # δb = 0,4/(1 − 1,5e6/(0,75×4,0602e6)) = 0,7883 → ≥ 1,0
        Ig = 400 ** 4 / 12
        Is = 2 * 1473 * 140 ** 2
        EI = max((25000 * Ig / 5 + 2e5 * Is) / 1.5, 25000 * Ig / 2.5 / 1.5)
        Pe = math.pi ** 2 * EI / 6000 ** 2
        r = rc.slenderness(_sq400(), 30, 1.5e6, 6000, M1M2=-0.5, betad=0.5, Ec=25000)
        self.assertAlmostEqual(r["EI"], EI, delta=EI * 1e-9)
        self.assertAlmostEqual(r["Pe_b"], Pe, delta=1e-3)
        self.assertAlmostEqual(r["Cm"], 0.4)
        self.assertEqual(r["delta_b"], 1.0)
        # Pu = 2,5e6: δb = 0,4/(1 − 2,5e6/(0,75×Pe))
        r2 = rc.slenderness(_sq400(), 30, 2.5e6, 6000, M1M2=-0.5, betad=0.5, Ec=25000)
        self.assertAlmostEqual(r2["delta_b"], max(0.4 / (1 - 2.5e6 / (0.75 * Pe)), 1.0))

    def test_khong_giang_delta_s(self):
        r = rc.slenderness(_sq400(), 30, 1.0e6, 5000, K=2.0, sway=True, Ec=25000)
        EI = r["EI"]
        Pe_s = math.pi ** 2 * EI / (2.0 * 5000) ** 2
        self.assertAlmostEqual(r["delta_s"], 1 / (1 - 1.0e6 / (0.75 * Pe_s)))
        self.assertTrue(any("pt (4)" in w for w in r["canh_bao"]))
        self.assertIn("Phần 4 pt 4, tr.25", _labels(r))
        self.assertAlmostEqual(rc.magnified_moment(100e6, 50e6, 1.1, r["delta_s"]),
                               110e6 + 50e6 * r["delta_s"])

    def test_vuot_100_va_mat_on_dinh(self):
        r = rc.slenderness(_sq400(), 30, 1e6, 12000, K=1.0)          # 12000/115,5 = 104
        self.assertEqual(r["ket_luan"], "Không đạt")
        r = rc.slenderness(_sq400(), 30, 5e6, 9000, Ec=25000)        # Pu > φk·Pe
        self.assertEqual(r["ket_luan"], "Không đạt")
        r = rc.slenderness(_sq400(), 30, 1e6, 3000, K=0.8, sway=True)
        self.assertTrue(any("không nhỏ hơn 1,0" in w for w in r["canh_bao"]))


# ---------------------------------------------------------------------------
# 7.4.5 Uốn hai chiều, 7.4.6 đai xoắn
# ---------------------------------------------------------------------------
class HaiChieuDaiXoan(unittest.TestCase):
    def setUp(self):
        lx, ly, _ = rc.rect_perimeter_bars(500, 800, 12, 25, 50)
        self.s = rc.rect_section(500, 800, lx, ly, n_bars=12, db=25)

    def test_bresler(self):
        r = rc.biaxial(self.s, 30, 420, 2000e3, 400e6, 200e6)
        self.assertEqual(r["method"], "pt46")
        inv = 1 / r["Prx"] + 1 / r["Pry"] - 1 / (0.75 * r["Po"])
        self.assertAlmostEqual(r["Prxy"], 1 / inv)
        prmax = 0.75 * 0.80 * r["Po"]
        self.assertLessEqual(r["Prx"], prmax + 1e-6)
        # Prx: Mn/Pn tại nghiệm đúng bằng ey = 200 mm
        self.assertAlmostEqual(rc.axial_capacity_at_e(self.s, 30, 420, 0.0), prmax)
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_tuyen_tinh(self):
        # 0,1×0,75×30×400000 = 900 kN > Pu = 200 kN → pt 48
        r = rc.biaxial(self.s, 30, 420, 200e3, 400e6, 200e6)
        self.assertEqual(r["method"], "pt48")
        self.assertAlmostEqual(r["ratio"], 400e6 / r["Mrx"] + 200e6 / r["Mry"])
        mx = rc.moment_capacity(self.s, 30, 420, 200e3, axis="x")
        self.assertAlmostEqual(r["Mrx"], mx["Mr"])
        with self.assertRaises(ValueError):
            rc.biaxial(rc.circle_section(1000, 12, 25, 60), 30, 420, 2e6, 1e8, 1e8)

    def test_dai_xoan_pt49(self):
        # D = 1000, Dc = 900: Ag/Ac = (1000/900)² = 1,2346; ρs = 0,45×0,2346×30/420 = 0,007540
        Ag, Ac = math.pi * 1000 ** 2 / 4, math.pi * 900 ** 2 / 4
        r = rc.spiral_min(Ag, Ac, 30, 420, rho_s=0.008)
        self.assertAlmostEqual(r["rho_s_min"], 0.45 * (Ag / Ac - 1) * 30 / 420)
        self.assertEqual(r["ket_luan"], "Đạt")
        r = rc.spiral_min(Ag, Ac, 30, 600)                  # fyh chặn 520
        self.assertAlmostEqual(r["rho_s_min"], 0.45 * (Ag / Ac - 1) * 30 / 520)
        self.assertTrue(r["canh_bao"])


if __name__ == "__main__":
    unittest.main()
