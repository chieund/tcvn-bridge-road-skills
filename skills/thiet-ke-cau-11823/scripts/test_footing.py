"""Test footing.py — móng nông Phần 10 Điều 6 (tr.38–63), φ Bảng 8 (tr.32).

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_footing.py
Đơn vị: N, mm, MPa. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import footing as ft  # noqa: E402

REF_DIR = HERE.parent / "references"
REF = (REF_DIR / "phan-10-nen-mong.md").read_text(encoding="utf-8")
LOI = (REF_DIR / "LOI-IN.md").read_text(encoding="utf-8")


def _num(s):
    return float(s.replace("*", "").strip().replace(",", ".").rstrip("."))


def _section(start, end):
    i = REF.index(start)
    return REF[i:REF.index(end, i)]


def _labels(res):
    return [b["nhan"] for b in res["buoc"]]


# ---------------------------------------------------------------------------
# Bảng/hằng số trong code khớp chuỗi trong file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_bang17(self):
        sec = _section("**Bảng 17", "**Bảng 18")
        found = {}
        for line in sec.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 8 and re.fullmatch(r"\d+", cells[0]):
                for k in (0, 4):
                    found[int(cells[k])] = tuple(_num(x) for x in cells[k + 1:k + 4])
        self.assertEqual(sorted(found), list(range(46)))
        self.assertEqual(found, ft.BEARING_FACTORS)

    def test_bang13(self):
        sec = _section("**Bảng 13", "**Đất dính")
        rows = {}
        for line in sec.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 3 and (cells[0].isdigit() or cells[0] == "Hình tròn"):
                rows[cells[0]] = (_num(cells[1]), _num(cells[2]))
        self.assertEqual(rows.pop("Hình tròn"), ft.BETA_Z_CIRCLE)
        self.assertEqual({int(k): v for k, v in rows.items()}, ft.BETA_Z)

    def test_bang18(self):
        sec = _section("**Bảng 18", "**Bảng 19")
        for key, row in (("0", "| 0,0 | **0,5** | **0,5** |"), ("Df", "| Df | **1,0** | **0,5** |"),
                         ("1,5B+Df", "| > 1,5B + Df | **1,0** | **1,0** |")):
            self.assertIn(row, sec)
            cells = row.strip("|").split("|")
            self.assertEqual(ft.CW_TABLE[key], (_num(cells[1]), _num(cells[2])))

    def test_bang19(self):
        sec = _section("**Bảng 19", "**Bảng 20")
        self.assertIn("| Φf = 0 | `1 + B/(5L)` | **1,0** | **1,0** |", sec)
        self.assertIn("| Φf > 0 | `1 + (B/L)·(Nq/Nc)` | `1 − 0,4·(B/L)` | `1 + (B/L)·tan Φf` |", sec)

    def test_bang20(self):
        sec = _section("**Bảng 20", "**Trường hợp đặc biệt")
        rows = {}
        for line in sec.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 5 and cells[0].isdigit():
                rows[int(cells[0])] = dict(zip((1, 2, 4, 8), (_num(x) for x in cells[1:])))
        self.assertEqual(rows, ft.DQ_TABLE)
        self.assertIn("lấy **1,0**", sec)

    def test_bang8(self):
        sec = _section("### A.1 Móng nông", "### A.2")
        for key, (phi, desc) in list(ft.PHI_BEARING.items()) + list(ft.PHI_SLIDING.items()):
            # "Đất trên đất" in "0.90" là lỗi in — code giữ 0,90
            self.assertIn(f"| {desc} | **" + f"{phi:.2f}".replace(".", ",") + "**", sec, key)
        self.assertIn("(φep) | **" + f"{ft.PHI_EP:.2f}".replace(".", ",") + "**", sec)

    def test_hang_so_cong_thuc(self):
        for s in ("`B' = B − 2·eB`; `L' = L − 2·eL`",
                  "`e ≤ B/3` (hoặc L/3) trên nền đất; `e ≤ 0,45·B`",
                  "`qn = 3,2 × 10⁻⁵ · N̄160 · B · (Cwq·Df/B + Cwγ)`",
                  "`qn = 8,2 × 10⁻⁵ · q̄c · B · (Cwq·Df/B + Cwγ)`",
                  "`c* = 0,67·c`; `φ* = tan⁻¹(0,67·tan Φf)`",
                  "`tan δ = tan φf` (bê tông đổ tại chỗ), `= 0,8·tan φf`",
                  "dày **≥ 150 mm**", "`qs = min(Su; 0,5·σ'v)`",
                  "`Se = [q0·(1 − ν²)·√A'] / (Es·βz)`", "`Ip = √π / βz`", "`Ip = (L/B)^(1/2) / βz`",
                  "`ic = 1 − n·H / (c·B·L·Nc)`", "`ic = iq − [(1 − iq)/(Nq − 1)]`",
                  "`n = [(2 + L/B)/(1 + L/B)]·cos²θ + [(2 + B/L)/(1 + B/L)]·sin²θ`",
                  "pt (21) `Ss = [cα/(1+e0)]·Hc·log(t2/t1)`", "`t = T·Hd² / cv`"):
            self.assertIn(s, REF)
        self.assertEqual((ft.K_SPT, ft.K_CPT, ft.LOCAL_SHEAR), (3.2e-5, 8.2e-5, 0.67))
        self.assertEqual(ft.ECC_LIMIT, {"soil": 1 / 3, "rock": 0.45})

    def test_loi_in_duoc_dan(self):
        for s in ("pt (16) tr.44", "pt (28) tr.51", "pt (33) tr.51", "pt (48) tr.59", "pt (23) tr.47",
                  "Bảng 20 tr.53"):
            self.assertIn(s, LOI)


# ---------------------------------------------------------------------------
# φ Bảng 8
# ---------------------------------------------------------------------------
class HeSoPhi(unittest.TestCase):
    def test_phi(self):
        self.assertEqual(ft.phi_bearing("clay")[0], 0.50)
        self.assertEqual(ft.phi_bearing("sand_spt")[0], 0.45)
        self.assertEqual(ft.phi_bearing("plate")[0], 0.55)
        self.assertEqual(ft.phi_sliding("precast_sand")[0], 0.90)
        self.assertEqual(ft.phi_sliding("cip_sand")[0], 0.80)
        self.assertEqual(ft.phi_sliding("clay")[0], 0.85)
        self.assertEqual(ft.PHI_EP, 0.50)
        with self.assertRaises(ValueError):
            ft.phi_bearing("xyz")


# ---------------------------------------------------------------------------
# pt 8 và 6.3.3
# ---------------------------------------------------------------------------
class KichThuocLechTam(unittest.TestCase):
    def test_pt8(self):
        # B' = 3000 − 2×300 = 2400; L' = 6000; A' = 14,4e6 mm²
        r = ft.effective_dims(3000, 6000, eB=300)
        self.assertEqual((r["B_eff"], r["L_eff"], r["A_eff"]), (2400, 6000, 14.4e6))
        self.assertIn("pt 8, tr.39", _labels(r))

    def test_pt8_doi_vai(self):
        # B' = 3000, L' = 3000 − 2×500 = 2000 → đổi vai, B' = 2000
        r = ft.effective_dims(3000, 3000, eL=500)
        self.assertEqual((r["B_eff"], r["L_eff"]), (2000, 3000))
        self.assertTrue(r["canh_bao"])
        with self.assertRaises(ValueError):
            ft.effective_dims(2000, 3000, eB=1000)

    def test_lech_tam_ranh_gioi(self):
        # đất: B/3 = 1000 → e = 1000 Đạt, e = 1000,1 Không đạt
        self.assertEqual(ft.eccentricity_check(3000, 6000, eB=1000)["ket_luan"], "Đạt")
        self.assertEqual(ft.eccentricity_check(3000, 6000, eB=1000.1)["ket_luan"], "Không đạt")
        # đá: 0,45×3000 = 1350
        self.assertEqual(ft.eccentricity_check(3000, 6000, eB=1350, ground="rock")["ket_luan"], "Đạt")
        self.assertEqual(ft.eccentricity_check(3000, 6000, eB=1351, ground="rock")["ket_luan"], "Không đạt")
        # eL: L/3 = 2000
        self.assertEqual(ft.eccentricity_check(3000, 6000, eL=2001)["ket_luan"], "Không đạt")


# ---------------------------------------------------------------------------
# Tra bảng 17–20
# ---------------------------------------------------------------------------
class TraBang(unittest.TestCase):
    def test_bang17(self):
        self.assertEqual(ft.bearing_factors(30)[:3], (30.1, 18.4, 22.4))
        Nc, Nq, Ng, w = ft.bearing_factors(30.5)   # (30,1+32,7)/2 = 31,4 ...
        self.assertAlmostEqual(Nc, 31.4)
        self.assertAlmostEqual(Nq, 19.5)
        self.assertAlmostEqual(Ng, 24.2)
        self.assertTrue(w)
        with self.assertRaises(ValueError):
            ft.bearing_factors(46)

    def test_bang18(self):
        B, Df = 2000, 1000                          # 1,5B + Df = 4000
        self.assertEqual(ft.water_factors(None, Df, B)[:2], (1.0, 1.0))
        self.assertEqual(ft.water_factors(0, Df, B)[:2], (0.5, 0.5))
        self.assertEqual(ft.water_factors(Df, Df, B)[:2], (1.0, 0.5))
        self.assertEqual(ft.water_factors(4000, Df, B)[:2], (1.0, 1.0))
        self.assertEqual(ft.water_factors(5000, Df, B)[:2], (1.0, 1.0))
        cwq, cwg, w = ft.water_factors(500, Df, B)   # Cwq = 0,5 + 0,5×500/1000 = 0,75
        self.assertAlmostEqual(cwq, 0.75)
        self.assertEqual(cwg, 0.5)
        self.assertTrue(w)
        cwq, cwg, _ = ft.water_factors(2500, Df, B)  # Cwγ = 0,5 + 0,5×1500/3000 = 0,75
        self.assertEqual(cwq, 1.0)
        self.assertAlmostEqual(cwg, 0.75)

    def test_bang19(self):
        # Φf = 0: sc = 1 + 2000/(5×4000) = 1,1
        self.assertEqual(ft.shape_factors(0, 2000, 4000, 5.14, 1.0), (1.1, 1.0, 1.0))
        # Φf = 30, B/L = 0,5: sc = 1 + 0,5×18,4/30,1; sγ = 0,8; sq = 1 + 0,5·tan30
        sc, sg, sq = ft.shape_factors(30, 2000, 4000, 30.1, 18.4)
        self.assertAlmostEqual(sc, 1 + 0.5 * 18.4 / 30.1)
        self.assertAlmostEqual(sg, 0.8)
        self.assertAlmostEqual(sq, 1 + 0.5 * math.tan(math.radians(30)))

    def test_bang20(self):
        self.assertEqual(ft.depth_factor(32, 2000, 1000)[0], 1.30)
        self.assertAlmostEqual(ft.depth_factor(34.5, 2000, 1000)[0], 1.275)   # (1,30 + 1,25)/2
        self.assertAlmostEqual(ft.depth_factor(37, 3000, 1000)[0], 1.275)     # (1,25 + 1,30)/2
        self.assertEqual(ft.depth_factor(42, 8000, 1000)[0], 1.30)
        # ranh giới: ngoài bảng → 1,0
        self.assertEqual(ft.depth_factor(31.9, 2000, 1000)[0], 1.0)
        self.assertEqual(ft.depth_factor(32, 900, 1000)[0], 1.0)
        self.assertEqual(ft.depth_factor(32, 1000, 1000)[0], 1.20)

    def test_bang13(self):
        self.assertEqual(ft.beta_z(2)[0], 1.09)
        self.assertEqual(ft.beta_z(2, rigid=True)[0], 1.10)
        self.assertEqual(ft.beta_z(circle=True, rigid=True)[0], 1.13)
        self.assertAlmostEqual(ft.beta_z(4)[0], 1.175)                        # (1,13 + 1,22)/2
        with self.assertRaises(ValueError):
            ft.beta_z(10.5)


# ---------------------------------------------------------------------------
# pt 27–38
# ---------------------------------------------------------------------------
class SucKhangNen(unittest.TestCase):
    def test_dat_dinh_phi0(self):
        # B = 2000, L = 4000, Df = 1000, c = 0,05, ρ = 1800, không nước ngầm, H = 0
        # Nc = 5,14, Nq = 1, Nγ = 0; sc = 1,1 → Ncm = 5,654
        # qn = 0,05×5,654 + 9,81×1800×1000×1×1e-9 = 0,2827 + 0,017658 = 0,300358 MPa
        # φb = 0,50 → qR = 0,150179 MPa
        r = ft.bearing_resistance(2000, 4000, 1000, c=0.05, phi=0, rho=1800)
        self.assertAlmostEqual(r["Ncm"], 5.654)
        self.assertAlmostEqual(r["qn"], 0.300358, places=6)
        self.assertAlmostEqual(r["qR"], 0.150179, places=6)
        for lb in ("pt 28, tr.51", "pt 27, tr.50", "Bảng 17, tr.52", "Bảng 8, tr.32"):
            self.assertIn(lb, _labels(r))
        # Vu = 1,2e6 → q = 0,15 ≤ 0,150179 Đạt; Vu = 1,21e6 → 0,15125 Không đạt
        self.assertEqual(ft.bearing_resistance(2000, 4000, 1000, c=0.05, rho=1800, Vu=1.2e6)["ket_luan"], "Đạt")
        self.assertEqual(ft.bearing_resistance(2000, 4000, 1000, c=0.05, rho=1800, Vu=1.21e6)["ket_luan"],
                         "Không đạt")

    def test_dat_roi_phi30(self):
        # B = L = 2000, Df = 1000, ρ = 1900, Φf = 30: Nq = 18,4, Nγ = 22,4
        # sq = 1 + tan30 = 1,577350; sγ = 0,6 → Nqm = 29,02324; Nγm = 13,44
        # gρ = 18639 N/m³; t2 = 18639×1000×29,02324e-9 = 0,540964; t3 = 0,5×18639×2000×13,44e-9 = 0,250508
        # qn = 0,791472 MPa; φb mặc định Meyerhof 0,45 → qR = 0,356162
        r = ft.bearing_resistance(2000, 2000, 1000, phi=30, rho=1900)
        sq = 1 + math.tan(math.radians(30))
        t2 = 9.81 * 1900 * 1000 * 18.4 * sq * 1e-9
        t3 = 0.5 * 9.81 * 1900 * 2000 * 22.4 * 0.6 * 1e-9
        self.assertAlmostEqual(t2, 0.540964, places=5)
        self.assertAlmostEqual(t3, 0.250508, places=5)
        self.assertAlmostEqual(r["qn"], t2 + t3)
        self.assertAlmostEqual(r["qR"], 0.45 * (t2 + t3))
        self.assertTrue(any("Cwγ" in w for w in r["canh_bao"]))
        # Nước ngầm tại đáy móng (Dw = Df): Cwq = 1, Cwγ = 0,5 → qn = t2 + 0,5·t3
        r2 = ft.bearing_resistance(2000, 2000, 1000, phi=30, rho=1900, Dw=1000)
        self.assertAlmostEqual(r2["qn"], t2 + 0.5 * t3)
        # Bản in nhân số hạng 3 với Cwq (= 1) → qn = t2 + t3
        r3 = ft.bearing_resistance(2000, 2000, 1000, phi=30, rho=1900, Dw=1000, term3_print=True)
        self.assertAlmostEqual(r3["qn"], t2 + t3)
        # Dw = 0: cả hai 0,5
        r4 = ft.bearing_resistance(2000, 2000, 1000, phi=30, rho=1900, Dw=0)
        self.assertAlmostEqual(r4["qn"], 0.5 * (t2 + t3))

    def test_nghieng_pt32_36(self):
        # Đất rời Φf = 30, B = L = 2000, H = 1e5, V = 1e6, c = 0, θ = 0:
        # n = (2+1)/(1+1) = 1,5; 1 − H/V = 0,9 → iq = 0,9^1,5 = 0,853815; iγ = 0,9^2,5 = 0,768433
        # ic = iq − (1 − iq)/(18,4 − 1)
        ic, iq, ig, n, _ = ft.inclination_factors(30, 0, 1e5, 1e6, 2000, 2000, 30.1, 18.4)
        self.assertEqual(n, 1.5)
        self.assertAlmostEqual(iq, 0.853815, places=6)
        self.assertAlmostEqual(ig, 0.768433, places=6)
        self.assertAlmostEqual(ic, iq - (1 - iq) / 17.4)
        # θ = 90° → n = (2 + 1)/(1 + 1) cũng = 1,5 với móng vuông; B/L = 0,5, θ = 90°: n = 2,5/1,5
        self.assertAlmostEqual(ft.load_inclination_n(2000, 4000, 90), 2.5 / 1.5)
        self.assertAlmostEqual(ft.load_inclination_n(2000, 4000, 0), 4 / 3)
        # Φf = 0: ic = 1 − 1,5×5e4/(0,05×2000×2000×5,14) = 1 − 75000/1028000 = 0,927043
        ic0, iq0, ig0, _, _ = ft.inclination_factors(0, 0.05, 5e4, 0, 2000, 2000, 5.14, 1.0)
        self.assertAlmostEqual(ic0, 0.927043, places=6)
        self.assertEqual((iq0, ig0), (1.0, 1.0))
        r = ft.bearing_resistance(2000, 2000, 1000, phi=30, rho=1900, H=1e5, V=1e6)
        self.assertAlmostEqual(r["iq"], 0.853815, places=6)
        self.assertIn("pt 33–35, tr.51", _labels(r))

    def test_cat_cuc_bo_pt37_38(self):
        # c* = 0,67×0,03 = 0,0201; φ* = atan(0,67×tan30) = atan(0,386825) = 21,148°
        r = ft.bearing_resistance(2000, 2000, 1000, c=0.03, phi=30, local_shear=True)
        self.assertAlmostEqual(r["c_used"], 0.0201)
        self.assertAlmostEqual(r["phi_used"], math.degrees(math.atan(0.67 * math.tan(math.radians(30)))))
        self.assertAlmostEqual(r["phi_used"], 21.148, places=3)
        self.assertIn("pt 37, tr.54", _labels(r))

    def test_lech_tam_dung_B_hieu(self):
        # eB = 250 → B' = 1500; sc = 1 + 1500/(5×4000) = 1,075
        r = ft.bearing_resistance(2000, 4000, 1000, c=0.05, eB=250)
        self.assertEqual(r["B_eff"], 1500)
        self.assertAlmostEqual(r["sc"], 1.075)

    def test_spt_cpt_pt48_49(self):
        # SPT: N̄160 = 20, B = 2000, Df = 1000: qn = 3,2e-5×20×2000×(1×0,5 + 1) = 1,92 MPa; qR = 0,45×1,92 = 0,864
        r = ft.bearing_semi_empirical(2000, 2000, 1000, 20, "spt")
        self.assertAlmostEqual(r["qn"], 1.92)
        self.assertAlmostEqual(r["qR"], 0.864)
        self.assertIn("pt 48, tr.59", _labels(r))
        # CPT: q̄c = 10 MPa: 8,2e-5×10×2000×1,5 = 2,46 MPa
        r = ft.bearing_semi_empirical(2000, 2000, 1000, 10, "cpt")
        self.assertAlmostEqual(r["qn"], 2.46)
        # Dw = 0 → Cwq = Cwγ = 0,5: 3,2e-5×20×2000×(0,25 + 0,5) = 0,96
        self.assertAlmostEqual(ft.bearing_semi_empirical(2000, 2000, 1000, 20, "spt", Dw=0)["qn"], 0.96)


# ---------------------------------------------------------------------------
# pt 50–51, tr.62
# ---------------------------------------------------------------------------
class Truot(unittest.TestCase):
    def test_cat_do_tai_cho(self):
        # Rτ = 1e6×tan30 = 577350; φτ = 0,80 → RR = 461880 N
        r = ft.sliding_resistance(1e6, 461000, phi_f=30)
        self.assertAlmostEqual(r["RR"], 0.8 * 1e6 * math.tan(math.radians(30)))
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertEqual(ft.sliding_resistance(1e6, 462000, phi_f=30)["ket_luan"], "Không đạt")
        self.assertIn("pt 51, tr.61", _labels(r))

    def test_cat_lap_ghep(self):
        # tanδ = 0,8×tan30 = 0,461880; Rτ = 461880; φτ = 0,90 → RR = 415692 N
        r = ft.sliding_resistance(1e6, 4e5, phi_f=30, precast=True)
        self.assertAlmostEqual(r["RR"], 0.9 * 0.8 * 1e6 * math.tan(math.radians(30)))

    def test_set(self):
        # Su = 0,02, A' = 4e6 → Rτ = 80000; φτ = 0,85 → 68000
        r = ft.sliding_resistance(4e5, 6e4, soil="clay", Su=0.02, A_eff=4e6)
        self.assertAlmostEqual(r["RR"], 68000)
        self.assertEqual(r["ket_luan"], "Đạt")
        # lớp đệm, V = 1e5: σ'v = 0,025, 0,5σ'v = 0,0125 < Su → Rτ = 50000; RR = 42500
        r = ft.sliding_resistance(1e5, 6e4, soil="clay", Su=0.02, A_eff=4e6, pad=True)
        self.assertAlmostEqual(r["R_tau"], 50000)
        self.assertEqual(r["ket_luan"], "Không đạt")
        # Rep = 1e5 → + 0,5×1e5 = 92500
        r = ft.sliding_resistance(1e5, 6e4, soil="clay", Su=0.02, A_eff=4e6, pad=True, Rep=1e5)
        self.assertAlmostEqual(r["RR"], 92500)


# ---------------------------------------------------------------------------
# pt 9–26
# ---------------------------------------------------------------------------
class Lun(unittest.TestCase):
    def test_dan_hoi_pt10(self):
        # q0 = 0,2; B = 2000, L = 4000; Es = 30; ν = 0,3; mềm L/B = 2 → βz = 1,09
        # Se = 0,2×0,91×√8e6/(30×1,09) = 0,182×2828,427/32,7 = 15,742 mm
        r = ft.elastic_settlement(0.2, 2000, 4000, 30, 0.3, S_allow=25)
        self.assertAlmostEqual(r["Se"], 0.182 * math.sqrt(8e6) / 32.7)
        self.assertAlmostEqual(r["Se"], 15.742, places=3)
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertEqual(ft.elastic_settlement(0.2, 2000, 4000, 30, 0.3, S_allow=15.7)["ket_luan"], "Không đạt")
        self.assertIn("pt 10, tr.42", _labels(r))

    def test_hough(self):
        # ΔH = 2000×(1/50)×log((0,05+0,1)/0,05) = 40×0,477121 = 19,085 mm
        r = ft.hough_settlement([dict(Hc=2000, C_prime=50, sigma0=0.05, dsigma=0.1)])
        self.assertAlmostEqual(r["Se"], 40 * math.log10(3))

    def test_co_ket_theo_e(self):
        # Quá cố kết: Hc = 3000, e0 = 1, Cr = 0,05, Cc = 0,3, σ'0 = 0,05, σ'p = 0,08, σ'f = 0,12
        # Sc = 1500×(0,05×log1,6 + 0,3×log1,5) = 1500×(0,010206 + 0,052827) = 94,55 mm
        r = ft.consolidation_settlement(3000, 0.05, 0.12, 0.08, e0=1.0, Cc=0.3, Cr=0.05)
        self.assertEqual(r["state"], "quá cố kết")
        self.assertAlmostEqual(r["Sc"], 1500 * (0.05 * math.log10(1.6) + 0.3 * math.log10(1.5)))
        self.assertAlmostEqual(r["Sc"], 94.55, places=2)
        self.assertIn("pt 13, tr.44", _labels(r))
        # Cố kết thường: σ'p = σ'0 = 0,05, σ'f = 0,1: 1500×0,3×log2 = 135,46 mm
        r = ft.consolidation_settlement(3000, 0.05, 0.1, 0.05, e0=1.0, Cc=0.3)
        self.assertEqual(r["state"], "cố kết thường")
        self.assertAlmostEqual(r["Sc"], 450 * math.log10(2))
        # Chưa cố kết cần σ'pc
        with self.assertRaises(ValueError):
            ft.consolidation_settlement(3000, 0.05, 0.1, 0.04, e0=1.0, Cc=0.3)
        r = ft.consolidation_settlement(3000, 0.05, 0.1, 0.04, e0=1.0, Cc=0.3, sigma_pc=0.04)
        self.assertAlmostEqual(r["Sc"], 450 * math.log10(2.5))
        # µc = 0,7 (Hình 8, nhập tay) → pt 19
        r = ft.consolidation_settlement(3000, 0.05, 0.1, 0.05, e0=1.0, Cc=0.3, mu_c=0.7)
        self.assertAlmostEqual(r["Sc"], 0.7 * 450 * math.log10(2))

    def test_co_ket_theo_ung_bien_canh_bao(self):
        # 3000×(0,02×log1,6 + 0,15×log1,5) = 3000×(0,0040824 + 0,0264137) = 91,49 mm
        r = ft.consolidation_settlement(3000, 0.05, 0.12, 0.08, Cc_eps=0.15, Cr_eps=0.02)
        self.assertAlmostEqual(r["Sc"], 91.49, places=2)
        self.assertTrue(any("pt (16)–(18)" in w for w in r["canh_bao"]))

    def test_thu_cap_va_thoi_gian(self):
        # Ss = [0,01/(1+1)]×3000×log(100/1) = 0,005×3000×2 = 30 mm
        self.assertAlmostEqual(ft.secondary_settlement(3000, 1, 100, c_alpha=0.01, e0=1.0)["Ss"], 30)
        self.assertAlmostEqual(ft.secondary_settlement(3000, 1, 100, c_alpha_eps=0.005)["Ss"], 30)
        # t = 0,197×2000²/1e6 = 0,788 năm
        self.assertAlmostEqual(ft.consolidation_time(0.197, 2000, 1e6)["t"], 0.788)

    def test_da_pt23_26(self):
        # Vuông: βz cứng = 1,08; Ip = √π/1,08 = 1,641161; ρ = 1×0,96×1000×1,641161/2000 = 0,787757
        r = ft.rock_settlement(1.0, 2000, 2000, 0.2)
        self.assertAlmostEqual(r["rho"], 0.787757, places=6)
        self.assertTrue(any("λ" in w for w in r["canh_bao"]))
        # Chữ nhật L/B = 2: βz = 1,10; Ip = √2/1,10 = 1,285649; ρ = 0,96×2000×1,285649/2000 = 1,234223
        r = ft.rock_settlement(1.0, 2000, 2000, 0.2, L=4000)
        self.assertAlmostEqual(r["rho"], 1.234223, places=6)
        self.assertIn("pt 25, tr.47", _labels(r))

    def test_tong_pt9(self):
        r = ft.total_settlement(15.74, 94.55, 30, S_allow=150)
        self.assertAlmostEqual(r["St"], 140.29)
        self.assertEqual(r["ket_luan"], "Đạt")
        self.assertEqual(ft.total_settlement(15.74, 94.55, 30, S_allow=140)["ket_luan"], "Không đạt")
        self.assertIn("pt 9, tr.40", _labels(r))


if __name__ == "__main__":
    unittest.main()
