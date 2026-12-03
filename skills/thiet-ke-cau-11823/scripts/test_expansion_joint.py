"""Test expansion_joint.py — khe co giãn Phần 14 Điều 4–5, TU Phần 3 Điều 11.2, co ngót/từ biến Phần 5.

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_expansion_joint.py
Đơn vị: mm, °C. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import expansion_joint as ej  # noqa: E402
import ps_loss  # noqa: E402

REF_DIR = HERE.parent / "references"
P3 = (REF_DIR / "phan-3-ap-luc-dat-va-khac.md").read_text(encoding="utf-8")
P14 = (REF_DIR / "phan-14-khe.md").read_text(encoding="utf-8")
P5 = (REF_DIR / "phan-5-vat-lieu-ttgh.md").read_text(encoding="utf-8")
P6 = (REF_DIR / "phan-6-thep-01-vat-lieu-chot-phi.md").read_text(encoding="utf-8")
P23 = (REF_DIR / "phan-2-3-tai-trong.md").read_text(encoding="utf-8")


def _labels(res):
    return [b["nhan"] for b in res["buoc"]]


# ---------------------------------------------------------------------------
# Hằng số khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_bang24(self):
        i = P3.index("**Bảng 24")
        sec = P3[i:P3.index("**11.2.2", i)]
        rows = re.findall(r"^\| (Bắc|Nam) vĩ độ 16°B[^|]*\|([^|]+)\|([^|]+)\|([^|]+)\|", sec, re.M)
        self.assertEqual(len(rows), 2)
        for name, *cells in rows:
            zone = "north" if name == "Bắc" else "south"
            for key, cell in zip(("concrete", "composite", "steel"), cells):
                nums = [float(x.replace("−", "-")) for x in re.findall(r"[+−-]\d+", cell)]
                self.assertEqual(tuple(nums), ej.TEMP_RANGE[zone][key], (zone, key))
        self.assertIn("trên 700 m", sec)
        self.assertIn("trừ bớt 5°C", sec)

    def test_pt46(self):
        self.assertIn("`Δ_T = α·L·(T_Maxtk − T_Mintk)` (pt 46)", P3)
        self.assertIn("giá trị **lớn hơn** của γ_TU", P3)

    def test_alpha(self):
        self.assertIn("**10,8 × 10⁻⁶ /°C**", P5)
        self.assertIn("**9,0 × 10⁻⁶ /°C**", P5)
        self.assertIn("**11,7 × 10⁻⁶ mm/mm/°C**", P6)
        self.assertAlmostEqual(ej.ALPHA["concrete"][0], 10.8e-6)
        self.assertAlmostEqual(ej.ALPHA["lightweight"][0], 9.0e-6)
        self.assertAlmostEqual(ej.ALPHA["steel"][0], 11.7e-6)

    def test_gamma_tu_va_bang5(self):
        self.assertIn("TU: trị lớn (1,20) dùng tính biến dạng", P23)
        self.assertIn("| KCPT bê tông — không thi công phân đoạn | 1,0 | 1,0 |", P23)
        self.assertIn("| DC — cấu kiện & thiết bị phụ | **1,25** |", P23)
        self.assertEqual(ej.GAMMA_TU_DEFORM, 1.20)
        self.assertEqual(ej.GAMMA_DC_MAX, 1.25)

    def test_dieu_532(self):
        self.assertIn("`W ≤ 100 mm` | (1)", P14)
        self.assertIn("`W ≤ 75 mm` | (2)", P14)
        self.assertIn("**≥ 25 mm**", P14)
        self.assertIn("**≤ 50 mm** khi độ mở dọc **> 200 mm**; **≤ 75 mm** khi độ mở dọc **≤ 200 mm**", P14)
        self.assertIn("**≥ 38 mm**", P14)
        self.assertEqual((ej.W_MAX_SINGLE, ej.W_MAX_MODULAR, ej.W_MIN_STEEL), (100.0, 75.0, 25.0))
        self.assertEqual(ej.FINGER_OVERLAP_MIN, 38.0)

    def test_bang2_va_thuat_ngu(self):
        self.assertIn("Chuyển vị tính toán **+ 25 mm**", P14)
        self.assertIn("| Quay quanh trục thẳng đứng | **0,5°** |", P14)
        self.assertIn("**40–100 mm**, có thể tới **125 mm**", P14)
        self.assertIn("**> 9 khe kín nước** hoặc chuyển vị **> 675 mm**", P14)
        self.assertIn("**≥ 6,0 lần**", P14)
        self.assertIn("**không chéo quá 20°**", P14)
        self.assertEqual(ej.STRIP_SEAL_RANGE, (40.0, 100.0))
        self.assertEqual((ej.WMSB_MAX_SEALS, ej.WMSB_MAX_RANGE), (9, 675.0))

    def test_co_ngot_gia_thiet(self):
        self.assertIn("**0,0002 sau 28 ngày** và **0,0005 sau một năm khô**", P5)
        self.assertEqual((ej.EPS_SH_28D, ej.EPS_SH_1Y), (0.0002, 0.0005))


# ---------------------------------------------------------------------------
# Nhiệt độ, chuyển vị nhiệt
# ---------------------------------------------------------------------------
class NhietDo(unittest.TestCase):
    def test_nui_cao_phia_bac(self):
        r = ej.design_temperatures("north", "concrete", altitude_m=900)
        self.assertEqual((r["Tmin"], r["Tmax"]), (0.0, 47.0))      # 5 − 5

    def test_nui_cao_phia_nam_khong_giam(self):
        r = ej.design_temperatures("south", "steel", altitude_m=900)
        self.assertEqual((r["Tmin"], r["Tmax"]), (2.0, 63.0))
        self.assertTrue(r["canh_bao"])

    def test_nhap_tay(self):
        r = ej.design_temperatures(Tmin=3, Tmax=50)
        self.assertEqual((r["Tmin"], r["Tmax"]), (3.0, 50.0))

    def test_sai_vung(self):
        with self.assertRaises(ValueError):
            ej.design_temperatures("east")

    def test_pt46_tinh_tay(self):
        # α = 10,8e-6, L = 60 000 mm, 5…47 °C: ΔT = 10,8e-6·60000·42 = 27,216 mm; ×1,2 = 32,659
        # Tset = 25: mở = 1,2·10,8e-6·60000·20 = 15,552; đóng = 1,2·…·22 = 17,107
        r = ej.thermal_movement(60000, 10.8e-6, 5, 47, Tset=25)
        self.assertAlmostEqual(r["dT"], 27.216, places=3)
        self.assertAlmostEqual(r["dT_u"], 32.6592, places=3)
        self.assertAlmostEqual(r["open"], 15.552, places=3)
        self.assertAlmostEqual(r["close"], 17.1072, places=3)
        self.assertAlmostEqual(r["open"] + r["close"], r["dT_u"], places=6)
        self.assertIn("pt 46, tr.79", _labels(r))

    def test_tset_ngoai_dai(self):
        r = ej.thermal_movement(10000, 11.7e-6, 1, 55, Tset=60)
        self.assertTrue(any("ngoài" in w for w in r["canh_bao"]))


# ---------------------------------------------------------------------------
# Co ngót, từ biến
# ---------------------------------------------------------------------------
class CoNgotTuBien(unittest.TestCase):
    def test_nhap_truc_tiep(self):
        # Δsh = 1,0·0,0003·60000 = 18 mm; Δcr = 1,0·1,2·0,0002·60000 = 14,4 mm
        r = ej.shrinkage_creep_movement(60000, eps_sh=0.0003, eps_el=0.0002, psi=1.2)
        self.assertAlmostEqual(r["d_sh"], 18.0)
        self.assertAlmostEqual(r["d_cr"], 14.4)

    def test_phan_doan_he_so_125(self):
        r = ej.shrinkage_creep_movement(10000, eps_sh=0.0004, segmental=True)
        self.assertAlmostEqual(r["d_sh"], 1.25 * 0.0004 * 10000)
        self.assertTrue(r["canh_bao"])

    def test_tai_dung_ps_loss(self):
        kw = dict(H=80, VS=100, fci=35)
        e_end = ps_loss.shrinkage_strain(3000, **kw)["eps"]
        e_set = ps_loss.shrinkage_strain(90, **kw)["eps"]
        r = ej.shrinkage_creep_movement(50000, t_set=90, t_end=3000, **kw)
        self.assertAlmostEqual(r["d_sh"], (e_end - e_set) * 50000)
        self.assertGreater(r["d_sh"], 0)
        p_end = ps_loss.creep_coefficient(3000 - 28, 28, 80, 100, 35)["psi"]
        p_set = ps_loss.creep_coefficient(90 - 28, 28, 80, 100, 35)["psi"]
        r2 = ej.shrinkage_creep_movement(50000, t_set=90, t_end=3000, eps_el=3e-4, ti=28, **kw)
        self.assertAlmostEqual(r2["d_cr"], (p_end - p_set) * 3e-4 * 50000)

    def test_tu_bien_thieu_so_lieu(self):
        with self.assertRaises(ValueError):
            ej.shrinkage_creep_movement(1000, eps_el=1e-4)


# ---------------------------------------------------------------------------
# Độ mở khe — Điều 5.3.2
# ---------------------------------------------------------------------------
class DoMoKhe(unittest.TestCase):
    def test_khe_don_dat(self):
        # Wmax = 50 + 33,6 = 83,6 ≤ 100; Wmin = 50 − 17,1 = 32,9 > 0
        r = ej.joint_openings(33.6, 17.1, gap_set=50)
        self.assertAlmostEqual(r["W_max"], 83.6)
        self.assertAlmostEqual(r["W_min"], 32.9)
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertAlmostEqual(r["gap_min"], 17.1)
        self.assertAlmostEqual(r["gap_max"], 66.4)

    def test_khe_don_vuot_100(self):
        r = ej.joint_openings(60, 10, gap_set=50)
        self.assertEqual(r["ket_luan"], "Không đạt")

    def test_thep_wmin_25(self):
        # KCPT thép: gap 40, đóng 20 → Wmin = 20 < 25
        r = ej.joint_openings(30, 20, gap_set=40, superstructure="steel")
        self.assertEqual(r["ket_luan"], "Không đạt")
        r = ej.joint_openings(30, 20, gap_set=50, superstructure="steel")
        self.assertEqual(r["ket_luan"], "Đạt")                  # 80 ≤ 100, 30 ≥ 25

    def test_mo_dun(self):
        # 3 ô, mở 120, đóng 60 → mỗi ô 40/20; gap 30 → Wmax 70 ≤ 75, Wmin 10 > 0
        r = ej.joint_openings(120, 60, gap_set=30, joint="modular", n_gaps=3)
        self.assertAlmostEqual(r["W_max"], 70.0)
        self.assertEqual(r["ket_luan"], "Đạt")
        r = ej.joint_openings(120, 60, gap_set=40, joint="modular", n_gaps=3)
        self.assertEqual(r["ket_luan"], "Không đạt")            # 80 > 75

    def test_khong_kha_thi(self):
        r = ej.joint_openings(90, 40, superstructure="steel")
        self.assertIsNone(r["W_max"])
        self.assertEqual(r["ket_luan"], "Không đạt")            # 65 > 10

    def test_rang_luoc(self):
        # biên độ 150+100 = 250 > 200 → độ hở răng ≤ 50; cài răng 200 − 150 = 50 ≥ 38
        r = ej.joint_openings(150, 100, gap_set=120, joint="finger", finger_overlap_set=200)
        vals = [b["gia_tri"] for b in r["buoc"] if "độ hở giữa các răng" in b["noi_dung"]]
        self.assertEqual(vals, [50.0])
        self.assertEqual(r["ket_luan"], "Đạt")
        r = ej.joint_openings(150, 100, gap_set=120, joint="finger", finger_overlap_set=180)
        self.assertEqual(r["ket_luan"], "Không đạt")            # 30 < 38

    def test_khe_cheo(self):
        r = ej.joint_openings(40, 20, gap_set=40, skew=30)
        v = {b["noi_dung"][:20]: b["gia_tri"] for b in r["buoc"]}
        self.assertTrue(any(abs(x - 40 * math.cos(math.radians(30))) < 1e-9 for x in v.values()))


# ---------------------------------------------------------------------------
# Gợi ý loại khe, tổng hợp
# ---------------------------------------------------------------------------
class GoiY(unittest.TestCase):
    def test_strip_seal(self):
        r = ej.suggest_joint(30, 30)
        self.assertTrue(any("đơn dải" in g for g in r["goi_y"]))

    def test_mo_dun_lon(self):
        # biên độ 700 mm, KCPT thép: ⌈700/(75−25)⌉ = 14 ô > 9 → ⚠ WMSB
        r = ej.suggest_joint(400, 300, superstructure="steel")
        self.assertEqual(r["n_modular"], 14)
        self.assertTrue(any("675" in w for w in r["canh_bao"]))

    def test_cheo_qua_20(self):
        r = ej.suggest_joint(10, 10, skew=25)
        self.assertTrue(any("20°" in w for w in r["canh_bao"]))

    def test_tong_hop_tinh_tay(self):
        # BT, bắc, L = 60 m, Tset = 25, εsh = 3e-4: mở = 15,552 + 18 = 33,552; đóng = 17,107
        r = ej.joint_design(60000, zone="north", Tset=25, gap_set=50, shrink_kw=dict(eps_sh=0.0003))
        self.assertAlmostEqual(r["tong"]["d_open"], 33.552, places=3)
        self.assertAlmostEqual(r["tong"]["d_close"], 17.1072, places=3)
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_tong_hop_thep(self):
        # thép, nam: 2…63 °C, α 11,7e-6, L = 80 m, Tset 30: mở = 1,2·11,7e-6·80000·28 = 31,450
        # đóng = 1,2·11,7e-6·80000·33 = 37,066; không co ngót
        r = ej.joint_design(80000, material="steel", zone="south", Tset=30, gap_set=65)
        self.assertIsNone(r["co_ngot_tu_bien"])
        self.assertAlmostEqual(r["tong"]["d_open"], 31.4496, places=3)
        self.assertAlmostEqual(r["tong"]["d_close"], 37.0656, places=3)
        self.assertEqual(r["ket_luan"], "Đạt")                  # Wmax 96,45 ≤ 100; Wmin 27,93 ≥ 25

    def test_tset_mac_dinh(self):
        r = ej.joint_design(30000, zone="south")
        self.assertAlmostEqual(r["Tset"], 28.5)
        self.assertTrue(any("Tset" in w for w in r["nhiet_do"]["canh_bao"]))


if __name__ == "__main__":
    unittest.main()
