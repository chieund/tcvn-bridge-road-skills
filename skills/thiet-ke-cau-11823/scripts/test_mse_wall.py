"""Test mse_wall.py — tường MSE, Phần 11 Điều 10 (tr.29–69).

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_mse_wall.py
Ví dụ tay dùng g = 10 để số tròn: ρ = 2000 → γ = 2e-5 N/mm³ (20 kN/m³).
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mse_wall as m  # noqa: E402

REF_DIR = HERE.parent / "references"
MSE = (REF_DIR / "phan-11-tuong-mse.md").read_text(encoding="utf-8")
P11 = (REF_DIR / "phan-11-mo-tru.md").read_text(encoding="utf-8")
LOI = (REF_DIR / "LOI-IN.md").read_text(encoding="utf-8")


def _num(s):
    s = s.replace("*", "").replace("`", "").strip()
    return float(re.match(r"[0-9.,]+", s).group(0).replace(",", "."))


def _row(text, label):
    m_ = re.search(r"^\| " + re.escape(label) + r" \| ([^|]+) \|", text, re.M)
    assert m_ is not None, label
    return _num(m_.group(1))


# ---------------------------------------------------------------------------
# Hằng số khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_bang1_nhom2(self):
        self.assertEqual(_row(P11, "— tường đất có cốt"), m.PHI_BEARING)
        self.assertEqual(_row(P11, "Trượt"), m.PHI_SLIDING)
        self.assertEqual(_row(P11, "Sức kháng kéo của cốt kim loại — dải thép (4), thử tải tĩnh"), m.PHI_TENSION["strip"])
        self.assertEqual(_row(P11, "— mạng ô cốt (4)(5), thử tải tĩnh"), m.PHI_TENSION["grid"])
        self.assertEqual(_row(P11, "Sức kháng kéo của cốt vải địa kỹ thuật và liên kết — thử tải tĩnh"),
                         m.PHI_TENSION["geogrid"])
        self.assertEqual(_row(P11, "Sức kháng nhổ của cốt gia cường chịu kéo — thử tải tĩnh"), m.PHI_PULLOUT)

    def test_5_8_dac_biet(self):
        self.assertIn("tường đất có cốt **0,9**", P11)
        self.assertIn("Cốt dạng dải: **φ = 1,0**", P11)
        self.assertIn("Cốt dạng mạng ô: **φ = 0,85**", P11)
        self.assertIn("Sức kháng kéo của cốt vải địa kỹ thuật và liên kết: **φ = 1,20**", P11)
        self.assertIn("Sức kháng nhổ của cốt kim loại và vải địa kỹ thuật: **φ = 1,20**", P11)
        self.assertEqual((m.PHI_BEARING_EXT, m.PHI_TENSION_EXT["strip"], m.PHI_TENSION_EXT["grid"],
                          m.PHI_TENSION_EXT["geotextile"], m.PHI_PULLOUT_EXT), (0.9, 1.0, 0.85, 1.2, 1.2))

    def test_hinh9_kr_ka(self):
        for label, key in (("Các lớp địa kỹ thuật", "geogrid"), ("Các dải kim loại", "strip"),
                           ("Lưới thanh kim loại và lưới hệ dây liên kết hàn", "grid")):
            mm = re.search(r"^\| " + re.escape(label) + r" \| ([^|]+) \| ([^|]+) \|", MSE, re.M)
            self.assertEqual((_num(mm.group(1)), _num(mm.group(2))), m.KR_KA[key], label)

    def test_bang2_alpha(self):
        self.assertEqual(_row(MSE, "Tất cả các loại cốt gia cường bằng thép"), m.ALPHA["strip"])
        self.assertEqual(_row(MSE, "Mạng ô địa kỹ thuật"), m.ALPHA["geogrid"])
        self.assertEqual(_row(MSE, "Vải địa kỹ thuật"), m.ALPHA["geotextile"])

    def test_hinh11_va_bang4(self):
        self.assertIn("| Lưới thép | `20 (t/S_t)` | `10 (t/S_t)` |", MSE)
        self.assertIn("| Dải thép trơn | `0,4` | `0,4` |", MSE)
        self.assertIn("| Dải thép có gờ | `1,2 + log C_u ≤ 2,0` | `tan φ_r` |", MSE)
        self.assertIn("| Geogrids | `0,67 tan φ_r` | `0,67 tan φ_r` |", MSE)
        self.assertIn("giả định **C_u = 4,0**", MSE)
        self.assertIn("| **7,0** |", MSE)
        self.assertIn("| **3,5** |", MSE)
        self.assertEqual(m.RF_DEFAULT, {"permanent": 7.0, "temporary": 3.5})

    def test_an_mon_va_kich_thuoc(self):
        self.assertEqual(_row(MSE, "Lớp mạ, 2 năm đầu"), m.ZINC_RATE_2Y)
        self.assertEqual(_row(MSE, "Lớp mạ, các năm tiếp theo"), m.ZINC_RATE)
        self.assertEqual(_row(MSE, "Thép các bon (sau khi mất hết lớp kẽm)"), m.CARBON_RATE)
        self.assertIn("**0,086 mm**", MSE)
        self.assertIn("**70% chiều cao tường** tính từ đỉnh bệ", MSE)
        self.assertIn("**Không bố trí `S_V` lớn hơn 810 mm**", MSE)
        self.assertIn("`L_e = 900 mm`", MSE)
        self.assertIn("**không nhỏ hơn 600 mm**", MSE)
        self.assertEqual(_row(MSE, "Mặt đất bằng, không có khả năng xói hoặc đào"), m.EMBED_MIN["flat"])
        self.assertIn("tối thiểu 100 năm", P11)

    def test_loi_in_da_ghi(self):
        self.assertIn("**rút lại**", LOI)                       # pt 9 không đảo phân số
        self.assertIn("ρ = 2/3φ_f **hoặc 2/3φ_f**", LOI)
        self.assertIn("RF_ID và RF_D phải nhỏ hơn 1,1", MSE)
        self.assertIn("nghi đúng là `S_rt` và `T_md`", LOI)


# ---------------------------------------------------------------------------
# Tra hệ số và sức kháng cốt — ví dụ tay
# ---------------------------------------------------------------------------
class HeSo(unittest.TestCase):
    def test_kr_ka_noi_suy(self):
        self.assertAlmostEqual(m.kr_ka("strip", 3000), 1.45)
        self.assertAlmostEqual(m.kr_ka("grid", 0), 2.5)
        self.assertAlmostEqual(m.kr_ka("grid", 9000), 1.2)
        self.assertAlmostEqual(m.kr_ka("geotextile", 2000), 1.0)

    def test_f_star(self):
        f, _, w = m.f_star("strip", 0, 34)
        self.assertAlmostEqual(f, 1.2 + math.log10(4))
        self.assertTrue(any("Cu = 4,0" in x for x in w))
        self.assertAlmostEqual(m.f_star("strip", 7000, 34, Cu=4)[0], math.tan(math.radians(34)))
        self.assertAlmostEqual(m.f_star("strip", 0, 34, Cu=100)[0], 2.0)            # chặn 2,0
        self.assertAlmostEqual(m.f_star("strip", 3000, 34, smooth=True)[0], 0.4)
        self.assertAlmostEqual(m.f_star("grid", 3000, 34, t=10, St=200)[0], 15 * 0.05)
        self.assertAlmostEqual(m.f_star("geogrid", 1000, 30)[0], 0.67 * math.tan(math.radians(30)))
        with self.assertRaises(ValueError):
            m.f_star("grid", 0, 34)

    def test_mat_pha_hoai(self):
        self.assertAlmostEqual(m.failure_la("strip", 6000, 1000, 34), 1800)
        self.assertAlmostEqual(m.failure_la("strip", 6000, 4000, 34), 1200)
        self.assertAlmostEqual(m.failure_la("geogrid", 6000, 0, 30), 6000 * math.tan(math.radians(30)))
        self.assertAlmostEqual(m.active_zone_area("strip", 6000, 34), 0.225 * 36e6)

    def test_an_mon(self):
        r = m.corrosion_loss(100)
        self.assertAlmostEqual(r["t_zn"], 16.0)                  # 2 + (0,086 − 0,03)/0,004
        self.assertAlmostEqual(r["Es_side"], 0.012 * 84)
        r = m.corrosion_loss(75)
        self.assertAlmostEqual(r["Es_side"], 0.708)
        self.assertTrue(any("100 năm" in w for w in r["canh_bao"]))

    def test_tal_dai_thep(self):
        # b = 50, En = 4, Fy = 450, 75 năm: Ec = 4 − 2×0,708 = 2,584; Tal = 2,584×450 = 1162,8 N/mm
        r = m.steel_tal("strip", 450, 50, En=4, design_life=75)
        self.assertAlmostEqual(r["Ac"], 50 * 2.584)
        self.assertAlmostEqual(r["Tal"], 1162.8)

    def test_tal_luoi_thep(self):
        # D = 10, 4 thanh, b = 200, 100 năm: D* = 10 − 2×1,008 = 7,984
        r = m.steel_tal("grid", 450, 200, D=10, n_bars=4, design_life=100)
        Ac = 4 * math.pi * 7.984 ** 2 / 4
        self.assertAlmostEqual(r["Ac"], Ac)
        self.assertAlmostEqual(r["Tal"], Ac * 450 / 200)

    def test_tal_dia_ky_thuat(self):
        self.assertAlmostEqual(m.geo_tal(70)["Tal"], 10.0)
        self.assertAlmostEqual(m.geo_tal(70, temporary=True)["Tal"], 20.0)
        r = m.geo_tal(60, RF_ID=1.2, RF_CR=2.5, RF_D=1.1)
        self.assertAlmostEqual(r["RF"], 3.3)
        self.assertTrue(any("nhỏ hơn 1,1" in w for w in r["canh_bao"]))


# ---------------------------------------------------------------------------
# Kích thước
# ---------------------------------------------------------------------------
class KichThuoc(unittest.TestCase):
    def test_lop_cot(self):
        zs, tr = m.make_levels(6000, Sv=750)
        self.assertEqual(zs, [375 + 750 * i for i in range(8)])
        self.assertTrue(all(abs(t - 750) < 1e-9 for t in tr))
        zs, tr = m.make_levels(6000, levels=[3000, 500, 1500])
        self.assertEqual(zs, [500, 1500, 3000])
        self.assertEqual(tr, [1000, 1250, 3750])

    def test_kiem_kich_thuoc(self):
        zs, _ = m.make_levels(6000, Sv=750)
        self.assertEqual(m.dimensions(6000, 4200, zs)["ket_luan"], "Đạt")
        self.assertEqual(m.dimensions(6000, 4100, zs)["ket_luan"], "Không đạt")
        zs2, _ = m.make_levels(6000, Sv=900)
        self.assertEqual(m.dimensions(6000, 4200, zs2)["ket_luan"], "Không đạt")
        self.assertEqual(m.dimensions(6000, 4200, zs, flexible=True)["ket_luan"], "Không đạt")
        self.assertEqual(m.dimensions(6000, 4200, zs, embed=500, embed_case="slope")["ket_luan"], "Không đạt")
        self.assertEqual(m.dimensions(6000, 4200, zs, embed=1600, embed_case="river", scour=1000)["ket_luan"], "Đạt")


# ---------------------------------------------------------------------------
# Ổn định ngoài — ví dụ tay H = 6000, L = 4200, γ = 2e-5, kaf = 1/3
# ---------------------------------------------------------------------------
class OnDinhNgoai(unittest.TestCase):
    def setUp(self):
        self.r = m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750, phi_f=30, rho_f=2000,
                            b=50, Sh=500, En=4, Fy=450, qR=0.4, phi_found=30, g=10)

    def test_cuong_do_Ia(self):
        t = self.r["ngoai"]["to_hop"]["Cường độ Ia"]
        self.assertAlmostEqual(self.r["kaf"], 1 / 3)
        self.assertAlmostEqual(t["V"], 504.0)                       # 2e-5×6000×4200
        self.assertAlmostEqual(t["H"], 1.5 * 120.0)                 # F1 = 0,5×(1/3)×2e-5×6000² = 120
        xbar = (504 * 2100 - 180 * 2000) / 504
        self.assertAlmostEqual(t["e"], 2100 - xbar)
        self.assertAlmostEqual(t["ep_nen"]["sigma"], 504 / (4200 - 2 * (2100 - xbar)))
        self.assertAlmostEqual(t["truot"]["RR"], 504 * math.tan(math.radians(30)))   # min(34, 30)
        self.assertEqual(t["ket_luan"], "Đạt")

    def test_cuong_do_Ib(self):
        t = self.r["ngoai"]["to_hop"]["Cường độ Ib"]
        self.assertAlmostEqual(t["V"], 1.35 * 504.0)
        self.assertAlmostEqual(t["H"], 180.0)

    def test_hoat_tai_chi_ngoai_vung_cot(self):
        r = m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750, phi_f=30, heq=600,
                       b=50, Sh=500, En=4, Fy=450, qR=0.4, g=10)
        Ia, Ib = r["ngoai"]["to_hop"]["Cường độ Ia"], r["ngoai"]["to_hop"]["Cường độ Ib"]
        self.assertAlmostEqual(Ia["V"], 504.0)                      # LS đứng không tính (Hình 6)
        self.assertAlmostEqual(Ib["V"], 1.35 * 504 + 1.75 * 2e-5 * 600 * 4200)
        self.assertAlmostEqual(Ia["H"], 180 + 1.75 * (1 / 3) * 2e-5 * 600 * 6000)

    def test_goc_truot_cot_lien_tuc(self):
        sa = m.sliding_angle("geogrid", 34, 30)
        self.assertAlmostEqual(sa["phi_slide"], 20.0)               # ρ = 2/3×30
        self.assertTrue(any("2/3" in w for w in sa["canh_bao"]))
        self.assertAlmostEqual(m.sliding_angle("geogrid", 34, 30, rho_int=25)["phi_slide"], 25.0)

    def test_dong_dat_ngoai(self):
        r = m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750, phi_f=30,
                       b=50, Sh=500, En=4, Fy=450, qR=0.4, A=0.2, g=10)
        t = r["ngoai"]["to_hop"]["Đặc biệt I"]
        Am = (1.45 - 0.2) * 0.2
        PAE = 0.375 * Am * 10 * 2000 * 6000 ** 2 * 1e-9
        PIR = 0.5 * Am * 10 * 2000 * 6000 ** 2 * 1e-9
        self.assertAlmostEqual(t["H"], 120 + 0.5 * PAE + PIR)
        self.assertAlmostEqual(t["V"], 504.0)


# ---------------------------------------------------------------------------
# Ổn định trong — ví dụ tay lưới địa kỹ thuật
# ---------------------------------------------------------------------------
class OnDinhTrong(unittest.TestCase):
    def test_lop_giua_geogrid(self):
        # φr = 30 → ka = 1/3; z = 3000, Sv = 600; σv = 0,06; σH = 1,35×0,06/3 = 0,027; Tmax = 16,2
        r = m.mse_wall(H=6000, L=5000, reinf="geogrid", phi_r=30, rho_r=2000, levels=[2400, 3000, 3600],
                       Tult=70, qR=0.5, g=10)
        lay = r["trong"]["lop"][1]
        self.assertAlmostEqual(lay["sigma_v"], 0.06)
        self.assertAlmostEqual(lay["Tmax"], 16.2)
        La = 3000 * math.tan(math.radians(30))
        self.assertAlmostEqual(lay["La"], La)
        Fs = 0.67 * math.tan(math.radians(30))
        self.assertAlmostEqual(lay["Pr"], 0.9 * Fs * 0.8 * 0.06 * 2 * (5000 - La))
        self.assertAlmostEqual(lay["Le_req"], 16.2 / (0.9 * Fs * 0.8 * 0.06 * 2))
        self.assertAlmostEqual(lay["R_rupture"], 0.9 * 10.0)        # RF = 7,0 → Tal = 10
        self.assertEqual(lay["ket_luan"], "Không đạt")              # 16,2 > 9

    def test_dai_thep_qs_va_rc(self):
        # z = 375 (lớp đầu), qs = 0,01 MPa: σv = 2e-5×375 + 0,01; kr = ka·(1,7 − 0,5×375/6000)
        r = m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750, qs=0.01,
                       b=50, Sh=500, En=4, Fy=450, qR=0.4, g=10)
        lay = r["trong"]["lop"][0]
        ka = math.tan(math.radians(45 - 17)) ** 2
        kr = ka * (1.7 - 0.5 * 375 / 6000)
        self.assertAlmostEqual(lay["kr"], kr)
        self.assertAlmostEqual(lay["Tmax"], 1.35 * (2e-5 * 375 + 0.01) * kr * 750)
        self.assertAlmostEqual(lay["sigma_v_po"], 2e-5 * 375)      # không gồm q (Hình 7)
        self.assertAlmostEqual(r["trong"]["Rc"], 0.1)
        self.assertAlmostEqual(lay["R_rupture"], 0.75 * r["Tal"] * 0.1)

    def test_dong_dat_trong(self):
        r = m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750,
                       b=50, Sh=500, En=4, Fy=450, qR=0.4, A=0.2, g=10)
        dd = r["trong"]["dong_dat"]
        self.assertAlmostEqual(dd["P_i"], (1.45 - 0.2) * 0.2 * 2e-5 * 0.225 * 36e6)
        self.assertAlmostEqual(sum(l["Tmd"] for l in r["trong"]["lop"]), dd["P_i"])    # pt 25
        g = m.mse_wall(H=6000, L=5000, reinf="geogrid", phi_r=30, rho_r=2000, Sv=600, Tult=200, qR=0.5, A=0.2, g=10)
        tm = [l["Tmd"] for l in g["trong"]["lop"]]
        self.assertTrue(all(abs(x - tm[0]) < 1e-12 for x in tm))                        # pt 26 chia đều

    def test_lien_ket_dia_ky_thuat(self):
        r = m.mse_wall(H=6000, L=5000, reinf="geogrid", phi_r=30, rho_r=2000, Sv=600, Tult=200,
                       RF_ID=1.2, RF_CR=2.5, RF_D=1.1, CR_cr=0.8, qR=0.5, g=10)
        Tal = 200 / 3.3
        self.assertAlmostEqual(r["trong"]["Tac"], min(200 * 0.8 / 1.1, Tal))
        self.assertIn("R_conn", r["trong"]["lop"][0])

    def test_loi_dau_vao(self):
        with self.assertRaises(ValueError):
            m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=42, rho_r=2000, Sv=750, b=50, Sh=500)
        with self.assertRaises(ValueError):
            m.mse_wall(H=6000, L=4200, reinf="strip", phi_r=34, rho_r=2000, Sv=750)     # thiếu Rc
        with self.assertRaises(ValueError):
            m.mse_wall(H=6000, L=4200, reinf="wood", phi_r=34, rho_r=2000, Sv=750)
        r = m.mse_wall(H=6000, L=4200, reinf="geogrid", phi_r=36, rho_r=2000, Sv=600, Tult=200)
        self.assertTrue(any("34°" in w for w in r["canh_bao"]))


if __name__ == "__main__":
    unittest.main()
