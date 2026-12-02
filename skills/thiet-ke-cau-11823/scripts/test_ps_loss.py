"""Test ps_loss.py — mất mát dự ứng suất, Phần 5 Điều 9.3/9.5 (tr.84–96).

Chạy:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_ps_loss.py
"""
import math
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ps_loss as pl     # noqa: E402

REF = HERE.parent / "references"
DUL = (REF / "phan-5-du-ung-luc.md").read_text(encoding="utf-8")
VL = (REF / "phan-5-vat-lieu-ttgh.md").read_text(encoding="utf-8")
BT = (REF / "phan-5-betong.md").read_text(encoding="utf-8")
LOI = (REF / "LOI-IN.md").read_text(encoding="utf-8")


def vn(x, d):
    """0.75 -> '0,75' (dấu phẩy thập phân như reference)."""
    return f"{x:.{d}f}".replace(".", ",")


# ---------------------------------------------------------------------------
# Ví dụ dầm kéo trước (số liệu giả định, không lấy từ tiêu chuẩn):
#   tao 15,2 mm cấp 1860 (Bảng 1: fpu = 1860, fpy = 0,90·1860 = 1674, Ep = 197 000)
#   Aps = 30 tao × 140 mm² = 4 200 mm² (diện tích tao là số nhập)
#   Ag = 500 000 mm², Ig = 1,5e11 mm⁴, e = 500 mm, Mg = 1 500 kN·m = 1,5e9 N·mm
#   f'ci = 35 MPa, wc = 2 400 kg/m³, H = 75 %, fpbt = 0,75·fpu = 1 395 MPa (Bảng 6)
# ---------------------------------------------------------------------------
AG, IG, E, APS, MG = 500000.0, 1.5e11, 500.0, 4200.0, 1.5e9
FCI, H, FPBT = 35.0, 75.0, 1395.0


class Example(unittest.TestCase):
    def test_vat_lieu(self):
        s = pl.steel_props("strand-1860")
        self.assertEqual((s["fpu"], s["Ep"]), (1860.0, 197000.0))
        self.assertAlmostEqual(s["fpy"], 1674.0)
        # Ec pt (8): 0,0017·2400²·35^0,33 = 9 792·3,23253 ≈ 31 652,9 MPa
        self.assertAlmostEqual(pl.ec(35), 31652.9, delta=0.5)

    def test_es_pretensioned(self):
        # pt (125): ΔfpES = (Ep/Eci)·fcgp, fcgp tính với P = (fpbt − ΔfpES)·Aps
        # n = 197 000/31 652,9 = 6,2238
        # k = 1/Ag + e²/Ig = 2,0e-6 + 250 000/1,5e11 = 3,6667e-6 (mm⁻²)
        # Mg·e/Ig = 1,5e9·500/1,5e11 = 5,0 MPa
        # fpbt·Aps·k = 1 395·4 200·3,6667e-6 = 21,483 MPa
        # Giải kín: ΔfpES = n(21,483 − 5,0)/(1 + n·Aps·k) = 6,2238·16,483/1,09584 = 93,61 MPa
        # fcgp = 93,61/6,2238 = 15,04 MPa ; fpt = 1 395 − 93,61 = 1 301,4 MPa
        Eci = pl.ec(FCI)
        r = pl.es_pretensioned(197000.0, Eci, fpbt=FPBT, Aps=APS, Ag=AG, Ig=IG, e=E, Mg=MG)
        self.assertAlmostEqual(r["dfpES"], 93.61, delta=0.02)
        self.assertAlmostEqual(r["fcgp"], 15.04, delta=0.01)
        self.assertAlmostEqual(r["fpt"], 1301.39, delta=0.02)
        n, k = 197000.0 / Eci, 1 / AG + E * E / IG
        closed = n * (FPBT * APS * k - MG * E / IG) / (1 + n * APS * k)
        self.assertAlmostEqual(r["dfpES"], closed, places=4)
        self.assertTrue(any(s["ref"] == "pt 125, tr.90" for s in r["steps"]))
        # nhập fcgp trực tiếp
        self.assertAlmostEqual(pl.es_pretensioned(197000.0, 30000.0, fcgp=15.0)["dfpES"],
                               197000 / 30000 * 15.0)

    def test_approx_pt127(self):
        # γh = 1,7 − 0,01·75 = 0,95 (pt 128) ; γst = 35/(7+35) = 0,83333 (pt 129)
        # γh·γst = 0,79167
        # 10,0·fpi·Aps/Ag·γh·γst = 10·1 395·4 200/500 000·0,79167 = 10·11,718·0,79167 = 92,768
        # 83·γh·γst = 65,708 ; ΔfpR = 17 (tự chùng thấp)
        # ΔfpLT = 92,768 + 65,708 + 17 = 175,476 MPa
        r = pl.lt_approximate(FPBT, APS, AG, H, FCI)
        self.assertAlmostEqual(r["gamma_h"], 0.95)
        self.assertAlmostEqual(r["gamma_st"], 35 / 42)
        self.assertAlmostEqual(r["dfpLT"], 175.476, delta=0.002)
        refs = {s["ref"] for s in r["steps"]}
        self.assertTrue({"pt 127, tr.92", "pt 128, tr.92", "pt 129, tr.92"} <= refs)
        # Tổng pt (121): 93,61 + 175,48 = 269,09 MPa ; fpe = 1 395 − 269,09 = 1 125,9
        es = pl.es_pretensioned(197000.0, pl.ec(FCI), fpbt=FPBT, Aps=APS, Ag=AG, Ig=IG, e=E, Mg=MG)
        t = pl.total_loss(es["dfpES"], r["dfpLT"])
        self.assertAlmostEqual(t["dfpT"], 269.09, delta=0.03)
        # Bảng 6: fpbt ≤ 0,75fpu = 1 395 (ĐẠT, bằng) ; fpe ≤ 0,80fpy = 1 339,2 (ĐẠT)
        c = pl.stress_limits("pre", 1860.0, 1674.0, fpbt=FPBT, fpe=FPBT - t["dfpT"])
        self.assertTrue(c["ok"])
        lims = {x["item"]: x["limit"] for x in c["checks"]}
        self.assertAlmostEqual(lims["fpbt"], 1395.0)
        self.assertAlmostEqual(lims["fpe"], 1339.2)

    def test_approx_warnings(self):
        r = pl.lt_approximate(FPBT, APS, AG, H, FCI, composite=False, segmental=True)
        self.assertTrue(any("9.5.4" in w for w in r["warnings"]))
        self.assertTrue(any("sơ bộ" in w for w in r["warnings"]))


class Friction(unittest.TestCase):
    def test_friction_pt123(self):
        # Kéo sau, tao trong ống thép mạ: K = 6,6e-7 /mm, μ = 0,25 (cận trên Bảng 10)
        # fpj = 1 395 MPa, x = 20 000 mm, α = 0,20 rad
        # Kx + μα = 6,6e-7·20 000 + 0,25·0,20 = 0,0132 + 0,050 = 0,0632
        # ΔfpF = 1 395·(1 − e^−0,0632) = 1 395·0,061245 = 85,44 MPa ; fpx = 1 309,56
        r = pl.friction_loss(1395.0, 20000.0, 0.20)
        self.assertAlmostEqual(r["dfpF"], 85.436, delta=0.002)
        self.assertAlmostEqual(r["fpx"], 1395 - 85.436, delta=0.002)
        self.assertEqual(r["mu"], 0.25)
        self.assertTrue(any("0,15–0,25" in w for w in r["warnings"]))
        # μ nhập 0,20: Kx+μα = 0,0532 → 1 395·(1 − e^−0,0532) = 72,28
        self.assertAlmostEqual(pl.friction_loss(1395.0, 20000.0, 0.2, mu=0.20)["dfpF"],
                               1395 * (1 - math.exp(-0.0532)), places=6)

    def test_deviator_pt124(self):
        # pt (124): μ = 0,25 ; α = 0,10 → 1 − e^(−0,25·0,14) = 0,034394 → 47,98 MPa
        r = pl.friction_loss(1395.0, 0.0, 0.10, duct="strand-deviator", deviator=True)
        self.assertAlmostEqual(r["dfpF"], 1395 * (1 - math.exp(-0.035)), places=6)

    def test_es_post_pt126(self):
        # N = 4, Ep/Eci = 197 000/31 652,9, fcgp = 10 → 3/8·6,2238·10 = 23,34 ; bản 25%: 5,835
        r = pl.es_posttensioned(197000.0, pl.ec(35), 10.0, 4)
        self.assertAlmostEqual(r["dfpES"], 3 / 8 * 197000 / pl.ec(35) * 10, places=6)
        s = pl.es_posttensioned(197000.0, pl.ec(35), 10.0, 4, slab=True)
        self.assertAlmostEqual(s["dfpES"], 0.25 * r["dfpES"], places=9)

    def test_limits_post(self):
        c = pl.stress_limits("post", 1860.0, 1674.0, fpj=1500, f_anchor=1310, f_away=1380, fpe=1100)
        lims = {x["item"]: x["limit"] for x in c["checks"]}
        self.assertAlmostEqual(lims["fpj"], 0.90 * 1674)
        self.assertAlmostEqual(lims["anchor"], 0.70 * 1860)
        self.assertAlmostEqual(lims["away"], 0.74 * 1860)
        self.assertFalse(c["ok"])       # 1 310 > 0,70·1 860 = 1 302


class Refined(unittest.TestCase):
    def test_relaxation_pt134(self):
        # fpt = 1 301,4, fpy = 1 674: (1 301,4/30)·(0,77742 − 0,55) = 43,38·0,22742 = 9,866
        r = pl.relaxation_r1(1301.4, 1674.0)
        self.assertAlmostEqual(r["dfpR1"], 1301.4 / 30 * (1301.4 / 1674 - 0.55), places=6)
        # fpt < 0,55fpy → 0 và cảnh báo ⚠ (LOI-IN #7)
        low = pl.relaxation_r1(800.0, 1674.0)
        self.assertEqual(low["dfpR1"], 0.0)
        self.assertTrue(low["warnings"])
        self.assertEqual(pl.relaxation_r1(1300, 1674, simplified=True)["dfpR1"], 8.0)

    def test_refined_noncomposite_hand(self):
        # Kid, Kdf, ΔfpSR, ΔfpCR... tính độc lập với cùng hệ số đã nhập
        kw = dict(Ep=197000.0, Eci=31652.9, Ec=34390.0, Aps=APS, Ag=AG, Ig=IG, epg=E,
                  Ac=AG, Ic=IG, epc=E, fcgp=15.04, fpt=1301.4, fpy=1674.0,
                  psi_b_fi=1.5, psi_b_di=1.0, psi_b_fd=0.9,
                  eps_bid=2.5e-4, eps_bdf=1.0e-4, dfcd=-2.0)
        r = pl.lt_refined(**kw)
        n = 197000.0 / 31652.9
        kid = 1 / (1 + n * APS / AG * (1 + AG * E * E / IG) * (1 + 0.7 * 1.5))
        self.assertAlmostEqual(r["Kid"], kid, places=9)
        self.assertAlmostEqual(r["dfpSR"], 2.5e-4 * 197000 * kid, places=6)
        self.assertAlmostEqual(r["dfpCR"], n * 15.04 * 1.0 * kid, places=6)
        cd = n * 15.04 * 0.5 * kid + 197000 / 34390 * (-2.0) * 0.9 * kid
        self.assertAlmostEqual(r["dfpCD"], cd, places=6)
        self.assertEqual(r["dfpSS"], 0.0)          # Ad = 0 (9.5.4.4)
        self.assertAlmostEqual(r["dfpLT"], r["id"] + r["df"], places=9)

    def test_refined_composite_needs_psi_d(self):
        kw = dict(Ep=197000.0, Eci=31652.9, Ec=34390.0, Aps=APS, Ag=AG, Ig=IG, epg=E,
                  Ac=8e5, Ic=3e11, epc=750.0, fcgp=15.0, fpt=1300.0, fpy=1674.0,
                  psi_b_fi=1.5, psi_b_di=1.0, psi_b_fd=0.9,
                  eps_bid=2.5e-4, eps_bdf=1.0e-4, dfcd=-2.0, Ad=4e5, Ecdeck=30000.0,
                  ed=400.0, eps_ddf=2e-4)
        with self.assertRaises(pl.ValueRange):
            pl.lt_refined(**kw)
        r = pl.lt_refined(psi_d_fd=1.5, **kw)
        dfcdf = 2e-4 * 4e5 * 30000 / (1 + 0.7 * 1.5) * (1 / 8e5 - 750 * 400 / 3e11)
        self.assertAlmostEqual(r["dfpSS"], 197000 / 34390 * dfcdf * r["Kdf"] * (1 + 0.7 * 0.9), places=6)
        self.assertTrue(any("pt (140)" in w for w in r["warnings"]))

    def test_creep_shrink_pt1_7(self):
        # t = 89 ngày, ti = 1, H = 75, V/S = 90, f'ci = 35
        # ks = max(1,45 − 0,459; 1) = 1,0 ; khc = 1,56 − 0,6 = 0,96 ; kf = 35/42
        # ktd = 89/(12·(100 − 20,3)/(5,075 + 20) + 89) = 89/(38,142 + 89) = 0,70000
        # ψ = 1,9·1·0,96·0,83333·0,7·1^−0,118 = 1,064
        r = pl.creep_coefficient(89, 1, 75, 90, 35)
        ktd = 89 / (12 * (100 - 0.58 * 35) / (0.145 * 35 + 20) + 89)
        self.assertAlmostEqual(r["psi"], 1.9 * 1.0 * 0.96 * 35 / 42 * ktd, places=9)
        self.assertAlmostEqual(r["psi"], 1.064, delta=0.001)
        # εsh = 1·(2 − 1,05)·(35/42)·ktd·0,48e-3 = 0,95·0,83333·0,7·0,48e-3 = 2,66e-4
        e = pl.shrinkage_strain(89, 75, 90, 35)
        self.assertAlmostEqual(e["eps"], 0.95 * 35 / 42 * ktd * 0.48e-3, places=12)
        self.assertAlmostEqual(pl.shrinkage_strain(89, 75, 90, 35, early_dry=True)["eps"],
                               1.2 * e["eps"], places=12)

    def test_refined_wrapper(self):
        r = pl.refined_pretensioned(ti=1, td=90, tf=20000, H=75, VS=90, fci=35,
                                    Ep=197000.0, Eci=31652.9, Ec=34390.0, Aps=APS, Ag=AG,
                                    Ig=IG, epg=E, Ac=AG, Ic=IG, epc=E, fcgp=15.04,
                                    fpt=1301.4, fpy=1674.0, dfcd=-2.0)
        self.assertGreater(r["dfpLT"], 0)
        self.assertAlmostEqual(r["psi_b_di"], pl.creep_coefficient(89, 1, 75, 90, 35)["psi"])
        self.assertTrue(all(s["ref"].startswith(("pt ", "Bảng ", "Điều ")) for s in r["steps"]))


class ReferenceSync(unittest.TestCase):
    """Hằng số trong ps_loss.py phải khớp chuỗi chép trong references/."""

    def test_bang10(self):
        k = "6,6 × 10⁻⁷"
        self.assertAlmostEqual(pl.K_WOBBLE, 6.6e-7)
        rows = {
            "strand-galvanized": "| Sợi hoặc tao | Ống thép mạ cứng hay nửa cứng | {k} | 0,15 – 0,25 |",
            "strand-polyethylene": "| Sợi hoặc tao | Vật liệu Polyethylene | {k} | 0,23 |",
            "strand-deviator": "| Sợi hoặc tao | Các ống chuyển hướng bằng thép cứng cho bó cáp ngoài | {k} | 0,25 |",
            "bar-galvanized": "| Thanh cường độ cao | Ống thép mạ | {k} | 0,30 |",
        }
        for key, row in rows.items():
            self.assertIn(row.format(k=k), DUL)
            lo, hi = pl.FRICTION[key]["mu"]
            mu_txt = f"{vn(lo, 2)} – {vn(hi, 2)}" if lo != hi else vn(lo, 2)
            self.assertIn(f"| {k} | {mu_txt} |", row.format(k=k))
        self.assertIn("ΔfpF = fpj·(1 − e^(−μ·(α + 0,04)))", DUL)
        self.assertEqual(pl.DEVIATOR_EXTRA, 0.04)
        self.assertIn("ΔfpF = fpj·(1 − e^(−(K·x + μ·α)))", DUL)

    def test_bang6(self):
        lines = {
            "fpbt": "| Ngay trước khi truyền lực (fpbt) | 0,70 fpu | 0,75 fpu | - |",
            "pre-fpe": "| Ở TTGH sử dụng sau khi đã tính toàn bộ mất mát (fpe) | 0,80 fpy | 0,80 fpy | 0,80 fpy |",
            "fpj": "| Trước khi chốt neo — có thể cho phép dùng fpbt ngắn hạn | 0,90 fpy | 0,90 fpy | 0,90 fpy |",
            "anchor": "| Tại các neo và các bộ nối cáp ngay sau đóng neo | 0,70 fpu | 0,70 fpu | 0,70 fpu |",
            "away": "| Điểm bất kỳ dọc theo cấu kiện cách xa neo và bộ nối, ngay sau đóng neo | 0,70 fpu | 0,74 fpu | 0,70 fpu |",
        }
        for ln in lines.values():
            self.assertIn(ln, DUL)
        order = ("bar-plain", "strand", "bar-deformed")

        def cells(rule_row):
            return " | ".join("-" if rule_row[k] is None else f"{vn(rule_row[k][0], 2)} {rule_row[k][1]}"
                              for k in order)
        self.assertIn(cells(pl.TABLE6["pre"]["fpbt"]), lines["fpbt"])
        self.assertIn(cells(pl.TABLE6["pre"]["fpe"]), lines["pre-fpe"])
        self.assertIn(cells(pl.TABLE6["post"]["fpj"]), lines["fpj"])
        self.assertIn(cells(pl.TABLE6["post"]["anchor"]), lines["anchor"])
        self.assertIn(cells(pl.TABLE6["post"]["away"]), lines["away"])
        self.assertIn(cells(pl.TABLE6["post"]["fpe"]), "| Ở TTGH sử dụng sau toàn bộ mất mát (fpe) | 0,80 fpy | 0,80 fpy | 0,80 fpy |")
        self.assertIn("| Ở TTGH sử dụng sau toàn bộ mất mát (fpe) | 0,80 fpy | 0,80 fpy | 0,80 fpy |", DUL)

    def test_pt125_127_134(self):
        self.assertIn("`ΔfpES = (Ep/Ect)·fcgp` (pt 125)", DUL)
        self.assertIn("`ΔfpES = ((N − 1)/(2N))·(Ep/Eci)·fcgp` (pt 126)", DUL)
        self.assertIn("ΔfpES lấy bằng 25% giá trị theo pt (126)", DUL)
        self.assertIn(f"`ΔfpLT = {vn(pl.APPROX_C1, 1)}·(fpi·Aps/Ag)·γh·γst + {pl.APPROX_C2:g}·γh·γst + ΔfpR` (pt 127)", DUL)
        self.assertIn(f"`γh = {vn(pl.GAMMA_H[0], 1)} − {vn(pl.GAMMA_H[1], 2)}·H` (pt 128)", DUL)
        self.assertIn(f"`γst = {pl.GAMMA_ST_NUM:g}/({pl.GAMMA_ST_ADD:g} + f'ci)` (pt 129)", DUL)
        self.assertIn(f"**{pl.DFPR_LOWRELAX:g} MPa cho cáp tự chùng thấp**", DUL)
        self.assertIn(f"KL = **{pl.KL['low-relax']:g}** cho cáp tự chùng thấp, **{pl.KL['other']:g}** cho thép DƯL khác", DUL)
        self.assertIn(f"**ΔfpR1 có thể lấy bằng {pl.DFPR1_LOWRELAX_SIMPLE:g} MPa**", DUL)
        self.assertIn(f"`ΔfpR1 = (fpt/KL)·(fpt/fpy − {vn(pl.RELAX_RATIO, 2)})` (pt 134)", DUL)
        for s in ("(1 + 0,7·ψb(tf,ti))]` (pt 132)", "(1 + 0,7·ψb(tf,ti))]` (pt 136)",
                  "`ΔfpSS = (Ep/Ec)·Δfcd·Kdf·[1 + 0,7·ψb(tf,td)]` (pt 139)",
                  "`ΔfpSR = εbid·Ep·Kid` (pt 131)", "`ΔfpSD = εbdf·Ep·Kdf` (pt 135)",
                  "`ΔfpCR = (Ep/Eci)·fcgp·ψb(td,ti)·Kid` (pt 133)", "`ΔfpR2 = ΔfpR1` (pt 138)"):
            self.assertIn(s, DUL)
        self.assertEqual(pl.CREEP_K, 0.7)
        self.assertIn("Kéo trước: `ΔfpT = ΔfpES + ΔfpLT` (pt 121)", DUL)
        self.assertIn("Kéo sau: `ΔfpT = ΔfpF + ΔfpA + ΔfpES + ΔfpLT` (pt 122)", DUL)

    def test_vat_lieu_pt1_8(self):
        self.assertIn("`ψ(t, ti) = 1,9·ks·khc·kf·ktd·ti^(−0,118)` (pt 1)", VL)
        self.assertEqual((pl.PSI_C, pl.PSI_EXP), (1.9, -0.118))
        self.assertIn(f"`ks = {vn(pl.KS[0], 2)} − {vn(pl.KS[1], 4)}·(V/S) ≥ 1,0` (pt 2)", VL)
        self.assertIn(f"`khc = {vn(pl.KHC[0], 2)} − {vn(pl.KHC[1], 3)}·H` (pt 3)", VL)
        self.assertIn(f"`kf = {pl.KF_NUM:g} / (7 + f'ci)` (pt 4)", VL)
        self.assertIn("`ktd = t / [ 12·( (100 − 0,58·f'ci) / (0,145·f'ci + 20) ) + t ]` (pt 5)", VL)
        self.assertIn("`εsh = ks·khs·kf·ktd·0,48 × 10⁻³` (pt 6)", VL)
        self.assertAlmostEqual(pl.EPS_SH_BASE, 0.48e-3)
        self.assertIn(f"`khs = {vn(pl.KHS[0], 2)} − {vn(pl.KHS[1], 3)}·H` (pt 7)", VL)
        self.assertIn("**tăng 20%**", VL)
        self.assertAlmostEqual(pl.EARLY_DRY_FACTOR, 1.20)
        self.assertIn("`Ec = 0,0017·K₁·wc²·(f'c)^0,33`", BT)

    def test_bang1_ep(self):
        self.assertIn("| Tao cáp | 1725 MPa (Cấp 250) | 6.35 đến 15.24 | 1725 | 90% của fpu |", VL)
        self.assertIn("| Tao cáp | 1860 MPa (Cấp 270) | 9.53 đến 15.24 | 1860 | 90% của fpu |", VL)
        self.assertIn("| Thép thanh | Loại 1, thép trơn | 19 đến 35 | 1035 | 85% của fpu |", VL)
        self.assertIn("| Thép thanh | Loại 2, thép có gờ | 16 đến 35 | 1035 | 80% của fpu |", VL)
        for g in pl.STEEL.values():
            self.assertIn(f"| {g['fpu']:g} | {round(g['fpy_ratio'] * 100)}% của fpu |", VL)
        self.assertIn(f"tao cáp: **Ep = {pl.EP_STRAND:,.0f} MPa**".replace(",", " "), VL)
        self.assertIn(f"thanh: **Ep = {pl.EP_BAR:,.0f} MPa**".replace(",", " "), VL)

    def test_loi_in_ghi_nhan(self):
        # Các cách hiểu ⚠ dùng trong code đã ghi ở LOI-IN.md
        for s in ("pt (134) (tr.95)", "pt (137) (tr.95)", "pt (139)–(140) (tr.96)", "pt (120) (tr.84)"):
            self.assertIn(s, LOI)


if __name__ == "__main__":
    unittest.main()
