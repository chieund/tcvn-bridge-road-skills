"""Test wall_stability.py — ổn định mố/tường chắn trên móng nông, Phần 11 Điều 5–6 (tr.11–23).

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_wall_stability.py
Đơn vị: N, mm, MPa (lực trên 1 mm dài = kN/m). Ví dụ tay dùng g = 10 để số tròn:
ρc = 2400 → γc = 2,4e-5 N/mm³ (24 kN/m³); ρs = 1800 → γs = 1,8e-5 N/mm³ (18 kN/m³).
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import footing as ft  # noqa: E402
import wall_stability as ws  # noqa: E402

REF_DIR = HERE.parent / "references"
P11 = (REF_DIR / "phan-11-mo-tru.md").read_text(encoding="utf-8")
P23 = (REF_DIR / "phan-2-3-tai-trong.md").read_text(encoding="utf-8")
P3TT = (REF_DIR / "phan-3-tinh-tai-nuoc-va-va.md").read_text(encoding="utf-8")


def _num(s):
    return float(s.replace("*", "").strip().replace(",", "."))


# Ví dụ tay: H = 5000, toe = 1000, stem = 500, heel = 2000, tbase = 500, ka = 0,3 → B = 3500
BASE = dict(H=5000, toe=1000, stem=500, heel=2000, tbase=500, ka=0.3, rho_c=2400, rho_s=1800, g=10)


def run(**kw):
    a = dict(BASE)
    a.update(kw)
    return ws.wall_stability(**a)


# ---------------------------------------------------------------------------
# Hằng số khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def _row(self, text, label):
        m = re.search(r"^\| " + re.escape(label) + r" \| ([^|]+) \| ([^|]+) \|", text, re.M)
        self.assertIsNotNone(m, label)
        return _num(m.group(1)), _num(m.group(2))

    def test_bang4_gamma_p(self):
        rows = {"DC": "DC — cấu kiện & thiết bị phụ", "DW": "DW — lớp phủ mặt & tiện ích",
                "EH": "EH — áp lực đất ngang: chủ động", "EV": "EV — áp lực đất đứng: tường chắn & mố",
                "ES": "ES — đất chất thêm"}
        for k, lab in rows.items():
            mx, mn = self._row(P23, lab)
            self.assertEqual(ws.GP_MAX[k], mx, k)
            self.assertEqual(ws.GP_MIN[k], mn, k)

    def test_bang3_gamma_ll(self):
        self.assertIn("| Cường độ I | **1,75** |", P23)
        self.assertIn("| Sử dụng I | 1,00 |", P23)
        self.assertEqual(ws.G_LL, {"Cường độ I": 1.75, "Sử dụng I": 1.00})

    def test_bang1_phi_tuong_trong_luc(self):
        self.assertIn("| Sức kháng tựa — tường trọng lực và bán trọng lực | **0,55** |", P11)
        self.assertIn("| — tường đất có cốt | **0,65** |", P11)
        self.assertIn("| Trượt | **1,0** |", P11)
        self.assertEqual((ws.PHI_B_GRAVITY, ws.PHI_B_MSE, ws.PHI_TAU_GRAVITY), (0.55, 0.65, 1.0))

    def test_5_8_phi_dac_biet(self):
        self.assertIn("tường trọng lực và bán trọng lực **0,8**", P11)
        self.assertIn("Mặc định: **mọi φ = 1,0**", P11)
        self.assertEqual((ws.PHI_B_EXTREME, ws.PHI_EXTREME), (0.8, 1.0))

    def test_6_3_3_lech_tam_va_6_5(self):
        self.assertIn("| Đất | Trong **hai phần ba** bề rộng giữa của đáy móng (tim móng ± B/3) |", P11)
        self.assertIn("| Đá | Trong **chín phần mười** bề rộng giữa của đáy móng |", P11)
        self.assertEqual(ft.ECC_LIMIT, {"soil": 1 / 3, "rock": 0.45})
        self.assertIn("| γ_EQ = 0,0 | **2/3** bề rộng giữa của móng |", P11)
        self.assertIn("| γ_EQ = 1,0 | **8/10** bề rộng giữa của móng |", P11)

    def test_bang6_khoi_luong_rieng(self):
        self.assertIn("| Bê tông thường, f'c ≤ 35 MPa | 2320 |", P3TT)
        self.assertEqual(ws.RHO_CONCRETE, 2320.0)
        self.assertIn("| Đất đầm chặt loại cát, bụi, sét | 1925 |", P3TT)
        self.assertEqual(ws.RHO_SOIL, 1925.0)


# ---------------------------------------------------------------------------
# Ví dụ tính tay
# ---------------------------------------------------------------------------
class ViDuTay(unittest.TestCase):
    def test_luc_danh_dinh(self):
        # bản đáy 2,4e-5×3500×500 = 42,0 tại x = 1750; thân 2,4e-5×500×4500 = 54,0 tại x = 1250;
        # đất gót 1,8e-5×2000×4500 = 162,0 tại x = 2500; EH = 0,5×0,3×1,8e-5×5000² = 67,5 tại y = 5000/3
        wf = ws.wall_forces(**{k: v for k, v in BASE.items()})
        L = {d["ten"]: d for d in wf["loads"]}
        self.assertEqual(wf["B"], 3500)
        self.assertAlmostEqual(L["bản đáy"]["V"], 42.0, 9)
        self.assertAlmostEqual(L["thân (phần chữ nhật)"]["V"], 54.0, 9)
        self.assertEqual(L["thân (phần chữ nhật)"]["x"], 1250)
        self.assertAlmostEqual(L["đất trên gót"]["V"], 162.0, 9)
        self.assertEqual(L["đất trên gót"]["x"], 2500)
        self.assertAlmostEqual(L["áp lực đất chủ động"]["Hz"], 67.5, 9)
        self.assertAlmostEqual(L["áp lực đất chủ động"]["y"], 5000 / 3, 9)

    def test_cuong_do_Ia(self):
        # V = 0,9×(42 + 54) + 1,0×162 = 248,4;  H = 1,5×67,5 = 101,25
        # M_giữ = 0,9×(42×1750 + 54×1250) + 162×2500 = 531 900;  M_lật = 101,25×5000/3 = 168 750
        # x̄ = 363 150/248,4 = 1461,957;  e = 1750 − 1461,957 = 288,043 ≤ B/3 = 1166,7 → Đạt
        r = run(phi_f=30)["to_hop"]["Cường độ Ia"]
        self.assertAlmostEqual(r["V"], 248.4, 9)
        self.assertAlmostEqual(r["H"], 101.25, 9)
        self.assertAlmostEqual(r["M_R"], 531900, 6)
        self.assertAlmostEqual(r["M_O"], 168750, 6)
        self.assertAlmostEqual(r["e"], 1750 - 363150 / 248.4, 9)
        self.assertEqual(r["lech_tam"]["ket_luan"], "Đạt")
        # Trượt: Rτ = 248,4×tan30° = 143,414; φτ = 1,0 (Bảng 1) → RR = 143,414 ≥ 101,25
        self.assertAlmostEqual(r["truot"]["RR"], 248.4 * math.tan(math.radians(30)), 9)
        self.assertEqual(r["truot"]["phi_tau"], 1.0)
        self.assertEqual(r["truot"]["ket_luan"], "Đạt")

    def test_cuong_do_Ib_ep_nen(self):
        # V = 1,25×96 + 1,35×162 = 338,7; M_giữ = 1,25×141 000 + 1,35×405 000 = 723 000
        # x̄ = (723 000 − 168 750)/338,7 = 1636,404; e = 113,596; σ = 338,7/(3500 − 2e) = 0,103490 MPa
        # qR = 0,55×0,4 = 0,22 MPa → Đạt
        r = run(qn=0.4)["to_hop"]["Cường độ Ib"]
        e = 1750 - 554250 / 338.7
        self.assertAlmostEqual(r["V"], 338.7, 9)
        self.assertAlmostEqual(r["e"], e, 9)
        self.assertAlmostEqual(r["ep_nen"]["sigma"], 338.7 / (3500 - 2 * e), 12)
        self.assertAlmostEqual(r["ep_nen"]["qR"], 0.22, 12)
        self.assertEqual(r["ep_nen"]["ket_luan"], "Đạt")

    def test_su_dung_I_chi_bao(self):
        r = run(qn=0.4, phi_f=30)
        s = r["to_hop"]["Sử dụng I"]
        self.assertIsNone(s["ket_luan"])
        self.assertAlmostEqual(s["V"], 42 + 54 + 162, 9)
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_got_ngan_khong_dat(self):
        # heel = 200: đất gót nhỏ, lệch tâm vượt B/3 → Không đạt
        r = run(heel=200, phi_f=30, qn=0.4)
        self.assertEqual(r["to_hop"]["Cường độ Ia"]["lech_tam"]["ket_luan"], "Không đạt")
        self.assertEqual(r["ket_luan"], "Không đạt")

    def test_than_vat_trong_tam(self):
        # stem 900, đỉnh 300: chữ nhật 300 tại x = 1000 + 900 − 150 = 1750; tam giác 600 tại 1000 + 400 = 1400
        wf = ws.wall_forces(**dict(BASE, stem=900, stem_top=300))
        L = {d["ten"]: d for d in wf["loads"]}
        self.assertEqual(L["thân (phần chữ nhật)"]["x"], 1750)
        self.assertAlmostEqual(L["thân (phần vát)"]["x"], 1400, 9)
        self.assertAlmostEqual(L["thân (phần vát)"]["V"], 2.4e-5 * 600 * 4500 / 2, 12)

    def test_es_va_ls(self):
        # qs = 0,01 MPa: ES ngang = 0,3×0,01×5000 = 15,0 tại 2500; ES đứng = 0,01×2000 = 20,0
        # heq = 600: LS ngang = 0,3×1,8e-5×600×5000 = 16,2; LS đứng = 1,8e-5×600×2000 = 21,6
        r = run(qs=0.01, heq=600)
        L = {d["ten"]: d for d in r["luc"]["loads"]}
        self.assertAlmostEqual(L["ES ngang"]["Hz"], 15.0, 9)
        self.assertEqual(L["ES ngang"]["y"], 2500)
        self.assertAlmostEqual(L["ES đứng trên gót"]["V"], 20.0, 9)
        self.assertAlmostEqual(L["LS ngang"]["Hz"], 16.2, 9)
        self.assertAlmostEqual(L["LS đứng trên gót"]["V"], 21.6, 9)
        Ia, Ib = r["to_hop"]["Cường độ Ia"], r["to_hop"]["Cường độ Ib"]
        # Ia: ES đứng × 0,75, LS đứng × 0; Ib: ES đứng × 1,5, LS đứng × 1,75
        self.assertAlmostEqual(Ia["V"], 248.4 + 0.75 * 20.0, 9)
        self.assertAlmostEqual(Ib["V"], 338.7 + 1.5 * 20.0 + 1.75 * 21.6, 9)
        self.assertAlmostEqual(Ia["H"], 101.25 + 1.5 * 15.0 + 1.75 * 16.2, 9)


# ---------------------------------------------------------------------------
# Từng hạng mục
# ---------------------------------------------------------------------------
class HangMuc(unittest.TestCase):
    def test_nen_da_pt2_pt4(self):
        # |e| = 300 ≤ B/6 = 500: σmax = (300/3000)(1 + 6×300/3000) = 0,16
        r = ws.bearing(300.0, 300.0, 3000.0, ground="rock", qR=1.0)
        self.assertAlmostEqual(r["sigma"], 0.16, 12)
        # |e| = 900 > 500: σmax = 2×300/[3(1500 − 900)] = 0,33333
        r = ws.bearing(300.0, -900.0, 3000.0, ground="rock", qR=0.3)
        self.assertAlmostEqual(r["sigma"], 1 / 3, 12)
        self.assertEqual(r["ket_luan"], "Không đạt")
        self.assertIn("pt 4, tr.19", [s["nhan"] for s in r["buoc"]])

    def test_lech_tam_da_045B(self):
        r = ws.eccentricity(3000.0, 1500.0 - 1300.0, ground="rock")  # e = 1300 ≤ 0,45×3000 = 1350
        self.assertAlmostEqual(r["limit"], 1350.0, 9)
        self.assertEqual(r["ket_luan"], "Đạt")

    def test_lech_tam_dong_dat_noi_suy(self):
        # γEQ = 0,5: phần giữa = 2/3 + 0,5×(0,8 − 2/3) = 0,7333 → e ≤ 0,36667·B
        r = ws.eccentricity(3000.0, 1500.0, gamma_eq=0.5)
        self.assertAlmostEqual(r["limit"], (2 / 3 + 0.5 * (0.8 - 2 / 3)) / 2 * 3000, 9)
        self.assertAlmostEqual(ws.eccentricity(3000.0, 1500.0, gamma_eq=1.0)["limit"], 1200.0, 9)

    def test_phi_tau_bang8(self):
        r = run(phi_f=30, phi_tau_case="cip_sand")["to_hop"]["Cường độ Ia"]["truot"]
        self.assertEqual(r["phi_tau"], 0.80)
        self.assertAlmostEqual(r["RR"], 0.8 * 248.4 * math.tan(math.radians(30)), 9)

    def test_set_truot_Su(self):
        # Rτ = Su·(B − 2e), φτ = 1,0
        r = run(slide_soil="clay", Su=0.05)["to_hop"]["Cường độ Ia"]
        self.assertAlmostEqual(r["truot"]["RR"], 0.05 * (3500 - 2 * abs(r["e"])), 9)

    def test_bi_dong(self):
        # Rep = 0,5×3×1,8e-5×1000² = 27,0 N/mm; RR = Rτ + 0,5×27
        r = run(phi_f=30, kp=3.0, D_front=1000)["to_hop"]["Cường độ Ia"]["truot"]
        self.assertAlmostEqual(r["RR"], 248.4 * math.tan(math.radians(30)) + 0.5 * 27.0, 9)

    def test_c_phi_goi_footing(self):
        res = run(c=0.0, phi=30, rho_f=1800, Df=1000, phi_f=30)
        Ib = res["to_hop"]["Cường độ Ib"]["ep_nen"]
        self.assertAlmostEqual(Ib["qR"], 0.55 * Ib["qn"], 12)
        self.assertGreater(Ib["qn"], 0)
        # Bảng 8 Phần 10 khi chọn method
        Ib8 = run(c=0.0, phi=30, rho_f=1800, Df=1000, phi_b_method="meyerhof")["to_hop"]["Cường độ Ib"]["ep_nen"]
        self.assertAlmostEqual(Ib8["qR"], 0.45 * Ib8["qn"], 12)

    def test_dac_biet_I(self):
        # PAE = 0,5×0,45×1,8e-5×5000² = 101,25; quán tính 0,1×(42 + 54 + 162) = 25,8 → ΣH = 127,05
        r = run(kae=0.45, kh=0.1, phi_f=30, qn=0.4)["to_hop"]["Đặc biệt I"]
        self.assertAlmostEqual(r["H"], 101.25 + 25.8, 9)
        self.assertAlmostEqual(r["V"], 258.0, 9)
        self.assertAlmostEqual(r["ep_nen"]["qR"], 0.8 * 0.4, 12)
        self.assertEqual(r["truot"]["phi_tau"], 1.0)

    def test_khong_du_so_lieu(self):
        r = run()
        Ia = r["to_hop"]["Cường độ Ia"]
        self.assertIsNone(Ia["truot"]["ket_luan"])
        self.assertIsNone(Ia["ep_nen"]["ket_luan"])
        self.assertEqual(Ia["ket_luan"], "Đạt")  # chỉ lệch tâm

    def test_loi_dau_vao(self):
        with self.assertRaises(ValueError):
            run(ka=1.2)
        with self.assertRaises(ValueError):
            run(tbase=5000)
        with self.assertRaises(ValueError):
            run(P_dc=100.0)  # thiếu xP
        with self.assertRaises(ValueError):
            run(ground="rock", c=0.0, phi=30)

    def test_buoc_co_nhan(self):
        r = run(phi_f=30, qn=0.4)
        for s in r["buoc"]:
            self.assertTrue(s["nhan"])
        labels = " ".join(s["nhan"] for s in r["buoc"])
        for lab in ("pt 1, tr.19", "6.3.3, tr.21", "pt 22, tr.49", "Bảng 1, tr.15"):
            self.assertIn(lab, labels)
        self.assertIn(ws.W_NOTE, r["canh_bao"])


if __name__ == "__main__":
    unittest.main()
