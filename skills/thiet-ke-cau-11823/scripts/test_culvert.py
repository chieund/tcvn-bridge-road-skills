"""Test culvert.py — kết cấu vùi Phần 12 (Điều 7, 10.2, 11.2, 12.3, Bảng 1–4, 16, 21, 22, 24)
và phân bố hoạt tải qua đất Phần 3 Điều 6.1.2.6.

Run:  cd skills/thiet-ke-cau-11823/scripts && python3 -m pytest -q test_culvert.py
Đơn vị: N, mm, MPa, kg/m³. Mỗi ví dụ ghi phép tính tay trong comment.
"""
import math
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import culvert as cv  # noqa: E402

REF_DIR = HERE.parent / "references"
TQ = (REF_DIR / "phan-12-tong-quat.md").read_text(encoding="utf-8")
KL = (REF_DIR / "phan-12-kim-loai.md").read_text(encoding="utf-8")
NH = (REF_DIR / "phan-12-ong-nhua.md").read_text(encoding="utf-8")
BT = (REF_DIR / "phan-12-btct.md").read_text(encoding="utf-8")
P3 = (REF_DIR / "phan-3-van-dung-tai-trong.md").read_text(encoding="utf-8")
P23 = (REF_DIR / "phan-2-3-tai-trong.md").read_text(encoding="utf-8")
LOI = (REF_DIR / "LOI-IN.md").read_text(encoding="utf-8")


def _num(s):
    return float(s.replace("*", "").strip().replace(",", ".").replace(" ", ""))


def _section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def _rows(sec):
    for line in sec.splitlines():
        if line.startswith("|") and not line.startswith("|---"):
            yield [c.strip() for c in line.strip().strip("|").split("|")]


def _labels(res):
    return [b["nhan"] for b in res["buoc"]]


# ---------------------------------------------------------------------------
# Bảng trong code khớp file tham chiếu
# ---------------------------------------------------------------------------
class KhopFileThamChieu(unittest.TestCase):
    def test_bang1_phi(self):
        sec = _section(TQ, "**Bảng 1 —", "Ghi chú bảng")
        self.assertIn("| Kết cấu bản mỏng nhịp lớn và kết cấu bản vách hầm | Diện tích vách tối thiểu | 0,67 |", sec)
        self.assertIn("| | Cường độ mối nối dọc tối thiểu | 0,67 |", sec)
        self.assertIn("| Kết cấu cống bằng thép bản uốn | Diện tích vách tối thiểu và điều kiện oằn | 1,00 |", sec)
        for txt, key in (("Lực đẩy ϕT", "plastic_T"), ("Độ cứng của đất ϕS", "plastic_S"),
                         ("Ổn định tổng thể ϕBkl", "plastic_Bkl"), ("Uốn ϕf", "plastic_f")):
            m = re.search(re.escape(txt) + r" \| ([\d,]+) \|", sec)
            self.assertEqual(_num(m.group(1)), cv.PHI[key], key)
        self.assertEqual((cv.PHI["metal_wall"], cv.PHI["metal_seam"]), (1.0, 0.67))

    def test_bang2_bang3_ff(self):
        sec = _section(TQ, "**5.6.1", "**5.6.2")
        vals = [_num(r[-1]) for r in _rows(sec) if re.fullmatch(r"[\d,]+", r[-1])]
        order = ["steel-6.35", "steel-12.7", "steel-25.4", "al-6.35/12.7-t1.52", "al-6.35/12.7-t1.90",
                 "al-6.35/12.7-other", "al-25.4", "steel-plate-pipe", "steel-plate-pipearch",
                 "steel-plate-arch", "al-plate-pipe", "al-plate-pipearch", "al-plate-arch"]
        self.assertEqual(vals, [cv.FF_TABLE2[k] for k in order])
        sec3 = _section(TQ, "**5.6.2", "**5.6.3")
        got = {}
        for r in _rows(sec3):
            m = re.fullmatch(r"([\d,]+) I\^1/3", r[-1])
            if m:
                mat = "steel" if r[0] == "Thép" else "al"
                cond = "emb" if "trước" in r[1] else "trench"
                got[f"spiral-{mat}-{cond}-{r[2].replace('×', 'x')}"] = _num(m.group(1))
        self.assertEqual(got, cv.FF_TABLE3)
        self.assertIn("không vượt quá **0,54 mm/N**", TQ)

    def test_bang4_lop_phu(self):
        sec = _section(TQ, "**6.6.3", "Ký hiệu: S")
        for s in ("| Ống kim loại gợn sóng | - | S/8 ≥ 300 mm |", "| - | S/4 ≥ 300 mm |",
                  "| Khi S ≤ 1200 mm | S/2 ≥ 300 mm |", "| Khi S > 1200 mm | S/2,75 ≥ 600 mm |",
                  "430 mm như quy định ở Điều 9.1", "| 230 mm |", "| Ống nhựa | - | ID/8 ≥ 300 mm |"):
            self.assertIn(s, sec)
        self.assertEqual(cv.min_cover("metal", 1600)[0], 300.0)      # 1600/8 = 200 < 300
        self.assertEqual(cv.min_cover("metal", 3200)[0], 400.0)      # 3200/8
        self.assertEqual(cv.min_cover("spiral-steel", 2000)[0], 500.0)
        self.assertEqual(cv.min_cover("spiral-al", 1000)[0], 500.0)
        self.assertAlmostEqual(cv.min_cover("spiral-al", 2200)[0], 800.0)   # 2200/2,75
        self.assertEqual(cv.min_cover("spiral-al", 1500)[0], 600.0)          # 545 < 600
        self.assertEqual(cv.min_cover("box-plate", 5000)[0], 430.0)
        self.assertIsNone(cv.min_cover("longspan", 8000)[0])

    def test_bang4_phan3_gamma_ev(self):
        sec = _section(P23, "## B. Hệ số tải trọng thường xuyên", "(Các mục EV")
        for txt, key in (("EV — kết cấu vùi cứng", "rigid"), ("EV — khung cứng", "frame"),
                         ("EV — cống hộp & kim loại lượn sóng", "metal"), ("EV — cống nhựa dẻo", "plastic"),
                         ("EV — kết cấu vùi mềm, các loại khác", "flex_other")):
            m = re.search(re.escape(txt) + r" \| ([\d,]+) \|", sec)
            self.assertEqual(_num(m.group(1)), cv.GAMMA_EV[key], key)

    def test_bang7_bang8_phan3(self):
        self.assertIn("| m | **1,20** | **1,00** | **0,85** | **0,65** |", P23)
        self.assertEqual([cv.lane_factor(n) for n in (1, 2, 3, 4, 6)], [1.2, 1.0, 0.85, 0.65, 0.65])
        sec = _section(P3, "### A.2 Bảng 8", "### A.3")
        self.assertIn("1,15 cho đường kính ≤ 600 mm; 1,75 cho đường kính ≥ 2400 mm", sec)
        self.assertIn("| Tất cả loại cống khác và kết cấu vùi trong đất | 1,15 |", sec)
        self.assertEqual(cv.LLDF_CONC_PIPE, ((600.0, 1.15), (2400.0, 1.75)))
        for s in ("s_w: cự ly bánh xe = **1800 mm**", "w_t: chiều rộng vệt lốp = **510 mm**",
                  "l_t: chiều dài vệt lốp = **250 mm**"):
            self.assertIn(s, P3)
        self.assertEqual((cv.S_W, cv.TIRE_W, cv.TIRE_L), (1800.0, 510.0, 250.0))
        self.assertIn("IM = 33·(1,0 − 4,1×10⁻⁴·D_E) ≥ 0%", P23)

    def test_bang16_vaf_va_hinh12(self):
        sec = _section(BT, "**Bảng 16", "Chú thích bảng")
        row = next(r for r in _rows(sec) if r[0].startswith("VAF"))
        self.assertEqual({i + 1: _num(x) for i, x in enumerate(row[1:])}, cv.VAF_RC)
        self.assertIn("**không ít hơn 1760 kg/m³**", BT)
        self.assertIn("`Fe = 1 + 0,20 · (H / Bc)` (61)", BT)
        self.assertIn("`Ft = Cd · Bd² / (H · Bc)` ≤ `Fe` (63)", BT)
        self.assertIn("**1,15** khi thi công đắp đất có đầm chặt", BT)
        self.assertIn("**1,40** khi thi công lấp đất không đầm chặt", BT)
        self.assertIn("`Cd = [1 − e^(−2·Kμ'·H/Bd)] / (2·Kμ')`", BT)
        sec12 = _section(BT, "**Hình 12", "Ghi chú: trị số")
        vals = sorted(_num(r[1]) for r in _rows(sec12) if re.fullmatch(r"0,\d+", r[1]))
        self.assertEqual(vals, sorted(cv.KMU.values()))

    def test_bang21_22_24_nhua(self):
        sec = _section(NH, "**Bảng 21", "## C.")
        rows = [r for r in _rows(sec) if len(r) == 10 and re.fullmatch(r"[\d,]+", r[2])]
        self.assertEqual(len(rows), 8)
        got = [tuple(_num(x) for x in r[2:]) for r in rows]
        order = ["pe-solid-F714", "pe-corr-M294", "pe-profile-F894-334433C", "pe-profile-F894-335434C",
                 "pvc-solid-12454C", "pvc-solid-12364C", "pvc-profile-12454C", "pvc-profile-12364C"]
        self.assertEqual(got, [tuple(float(v) for v in cv.PLASTIC[k]) for k in order])
        sec22 = _section(NH, "**Bảng 22", "Ghi chú trong bảng")
        got22 = {}
        header = None
        for r in _rows(sec22):
            if r[0].startswith("PSP"):
                header = r[1:]
                continue
            if header and re.fullmatch(r"0,\d+", r[0]):
                for h, x in zip(header, r[1:]):
                    got22.setdefault(h, []).append(None if "trống" in x else _num(x))
        self.assertEqual({k: tuple(v) for k, v in got22.items()}, cv.MS_TABLE)
        sec24 = _section(NH, "**Bảng 24", "Chú thích bảng")
        rows24 = [r for r in _rows(sec24) if re.fullmatch(r"0,\d+", r[0])]
        self.assertEqual(tuple(_num(r[0]) for r in rows24), cv.DF_STIFF)
        keys = ["gravel-loose", "gravel-dense", "sand-loose", "sand-dense"]
        for j, k in enumerate(keys):
            self.assertEqual(tuple(_num(r[j + 1]) for r in rows24), cv.DF_TABLE[k])

    def test_cong_thuc_kim_loai(self):
        for s in ("`TL = PL · (S / 2)` (2)", "`Rn = φ·Fy·A` (3)", "`fcr = Fu − (Fu·k·S / r)² / (48·Em)` (4)",
                  "`fcr = 12·Em / (k·S / r)²` (5)", "`FF = S² / (Em · I)` (6)", "lấy bằng **0,22**",
                  "bằng **hai lần** bán kính đỉnh vòm `RT`", "lớn hơn **4000 mm** phải áp dụng"):
            self.assertIn(s, KL)
        for s in ("`VAF = 0,76 − 0,71 · [ (SH − 1,17) / (SH + 2,92) ]` (66)",
                  "`SH = φs · Ms · R / (E · A)` (67)", "`B′ = 1 / (1 + 4·e^(−0,00021·h))` (72)",
                  "`Rw = 1 − 0,33 · (hw / h)` (73)", "`Δ = 0,05·D − (TL · D) / (Aeff · E · γp)` (82)",
                  "`ρ = (1 − 0,22/λ) / λ ≤ 1` (75)"):
            self.assertIn(s, NH)

    def test_loi_in_duoc_dan(self):
        for s in ("Pt (68) (tr.63)", "Pt (65) (tr.63)", "Điều 12.3.5.4.1 (tr.68)", "Bảng 22 (tr.64)",
                  "Pt (6) (tr.24)", "Pt (77) (tr.67)"):
            self.assertIn(s, LOI)


# ---------------------------------------------------------------------------
# Hoạt tải qua đất — ví dụ tính tay
# ---------------------------------------------------------------------------
class HoatTai(unittest.TestCase):
    def test_im_lldf(self):
        self.assertAlmostEqual(cv.impact_IM(1500), 33 * (1 - 0.615))    # 12,705 %
        self.assertEqual(cv.impact_IM(3000), 0.0)
        self.assertAlmostEqual(cv.lldf("conc_pipe", 1500), 1.15 + 0.60 * 0.5)   # 1,45
        self.assertEqual(cv.lldf("conc_pipe", 300), 1.15)
        self.assertEqual(cv.lldf("conc_pipe", 3000), 1.75)
        self.assertEqual(cv.lldf("other", 3000), 1.15)

    def test_xe_tai_H1500_D1800(self):
        # H_int-t = (1800 − 510 − 108)/1,15 = 1027,8 < 1500 → 2 bánh; w_w = 510+1800+1725+108 = 4143
        # H_int-p = (4300 − 250)/1,15 = 3521,7 > 1500 → 1 trục; l_w = 250 + 1725 = 1975
        # P = 145000; IM = 12,705 %; P_L = 145000×1,12705×1,2/(4143×1975) = 0,023967 MPa
        r = cv.live_load_pressure(1500, 1800, vehicle="truck")
        self.assertAlmostEqual(r["w_w"], 4143.0)
        self.assertAlmostEqual(r["l_w"], 1975.0)
        self.assertEqual(r["P"], 145000.0)
        self.assertAlmostEqual(r["PL"], 145000 * 1.12705 * 1.2 / (4143 * 1975), places=8)
        # tandem: H_int-p = 950/1,15 = 826 < 1500 → 2 trục; l_w = 250+1200+1725 = 3175
        t = cv.live_load_pressure(1500, 1800, vehicle="tandem")
        self.assertAlmostEqual(t["l_w"], 3175.0)
        self.assertEqual(t["P"], 220000.0)
        b = cv.live_load_pressure(1500, 1800)
        self.assertEqual(b["vehicle"], "truck")

    def test_H_nho_mot_banh_va_vuong_goc(self):
        # H = 600, Di = 1000: H_int-t = (1800−510−60)/1,15 = 1069,6 > 600 → 1 bánh
        # w_w = 510 + 690 + 60 = 1260; l_w = 250 + 690 = 940; P = 72500
        r = cv.live_load_pressure(600, 1000, vehicle="truck")
        self.assertEqual(r["P"], 72500.0)
        self.assertAlmostEqual(r["A_LL"], 1260 * 940)
        # vuông góc (6.1.2.6.3): pt 4–6 dùng l_t, s_a; pt 7–9 dùng w_t, s_w
        p = cv.live_load_pressure(600, 1000, vehicle="truck", direction="perpendicular")
        self.assertAlmostEqual(p["w_w"], 250 + 690 + 60)
        self.assertAlmostEqual(p["l_w"], 510 + 690)

    def test_bo_qua_hoat_tai(self):
        r = cv.live_load_pressure(2500, 1800)
        self.assertTrue(r["ignored"])
        self.assertEqual(r["PL"], 0.0)
        r2 = cv.live_load_pressure(2500, 3000)    # H < nhịp → vẫn tính
        self.assertFalse(r2["ignored"])
        self.assertEqual(r2["IM"], 0.0)


# ---------------------------------------------------------------------------
# Tải đất
# ---------------------------------------------------------------------------
class TaiDat(unittest.TestCase):
    def test_box_dap_nen(self):
        # Fe = 1 + 0,2×3000/2000 = 1,30 → ≤ 1,15 (đầm chặt); WE = 9,81×1,15×1900×2000×3000×1e-9
        r = cv.box_earth_load(3000, 2000, 1900)
        self.assertAlmostEqual(r["F"], 1.15)
        self.assertAlmostEqual(r["WE"], 9.81 * 1.15 * 1900 * 2000 * 3000e-9)
        r2 = cv.box_earth_load(3000, 2000, 1900, compacted=False)
        self.assertAlmostEqual(r2["F"], 1.30)

    def test_box_dao_hao(self):
        # Kμ' = 0,165, H = 4000, Bd = 2400: Cd = (1 − e^(−0,55))/0,33 = 1,3016
        # Ft = 1,3016×2400²/(4000×2000) = 0,9372 < Fe = min(1,4; 1,15) = 1,15
        r = cv.box_earth_load(4000, 2000, 1900, install="trench", Bd=2400, Kmu=0.165)
        Cd = (1 - math.exp(-0.55)) / 0.33
        self.assertAlmostEqual(cv.trench_Cd(4000, 2400, 0.165), Cd)
        self.assertAlmostEqual(r["F"], Cd * 2400 ** 2 / (4000 * 2000))
        self.assertIn("Hình 12, tr.59", _labels(r))
        with self.assertRaises(ValueError):
            cv.box_earth_load(4000, 2000, 1900, install="trench")

    def test_ong_btct(self):
        # loại 2: VAF = 1,40; γs 1700 < 1760 → 1760; WE = 9,81×1,4×1760×1500×2000e-9 = 72,52 N/mm
        r = cv.rc_pipe_earth_load(2000, 1500, 1700, install_type=2)
        self.assertAlmostEqual(r["WE"], 9.81 * 1.4 * 1760 * 1500 * 2000e-9)
        self.assertTrue(any("1760" in w for w in r["canh_bao"]))

    def test_rigid_loads(self):
        r = cv.rigid_loads("box", 1200, 3400, 1900, span=3000, live=False)
        self.assertAlmostEqual(r["p_u"], 1.35 * r["p_earth"])
        r2 = cv.rigid_loads("rcpipe", 1000, 1500, 1900, Di=1200, install_type=1)
        self.assertEqual(r2["gamma_EV"], 1.30)
        self.assertGreater(r2["PL_live"], 0)


# ---------------------------------------------------------------------------
# Ống kim loại — Điều 7
# ---------------------------------------------------------------------------
class KimLoai(unittest.TestCase):
    def test_fcr_hai_nhanh_lien_tuc(self):
        # r = 4,37, k = 0,22, Fu = 310, Em = 200000: S0 = 19,864×√15483,9 = 2471,7 mm
        f4, S0, eq = cv.buckling_fcr(1800, 4.37, 310, 200000)
        self.assertEqual(eq, 4)
        self.assertAlmostEqual(S0, (4.37 / 0.22) * math.sqrt(24 * 200000 / 310))
        # fcr = 310 − (310×0,22×1800/4,37)²/9,6e6 = 310 − 82,20 = 227,80
        self.assertAlmostEqual(f4, 310 - (310 * 0.22 * 1800 / 4.37) ** 2 / 9.6e6)
        f5, _, eq5 = cv.buckling_fcr(3000, 4.37, 310, 200000)
        self.assertEqual(eq5, 5)
        self.assertAlmostEqual(f5, 12 * 200000 / (0.22 * 3000 / 4.37) ** 2)
        a, _, _ = cv.buckling_fcr(S0 - 1e-6, 4.37, 310, 200000)
        b, _, _ = cv.buckling_fcr(S0 + 1e-6, 4.37, 310, 200000)
        self.assertAlmostEqual(a, 155.0, places=4)   # Fu/2 tại biên
        self.assertAlmostEqual(b, 155.0, places=4)

    def test_ong_kim_loai_vi_du(self):
        # S = 1800, H = 1500, γs = 1900, 63×13 t = 2,01 (A 2,05; r 4,37; I 39,2), thép Bảng A9
        # Psp = 9,81×1900×1500e-9 = 0,0279585; P_L = 0,023967
        # PL = 1,5×0,0279585 + 1,75×0,023967 = 0,083880; TL = 0,08388×900 = 75,49 N/mm
        r = cv.metal_pipe(1800, 1500, 1900, 2.05, 228, 310, 200000, r=4.37, I=39.2,
                          ff_key="steel-12.7", seam_Rn=None)
        PLL = 145000 * 1.12705 * 1.2 / (4143 * 1975)
        PL = 1.5 * 9.81 * 1900 * 1500e-9 + 1.75 * PLL
        self.assertAlmostEqual(r["TL"], PL * 900, places=6)
        self.assertAlmostEqual(r["Rn"], 228 * 2.05)
        # FF = 1800²/(200000×39,2) = 0,4133 > 0,25 → Không đạt
        self.assertEqual(r["ket_luan"], "Không đạt")
        self.assertIn("Bảng 2, tr.16", _labels(r))
        r2 = cv.metal_pipe(1800, 1500, 1900, 2.05, 228, 310, 200000, r=4.37, I=39.2, ff_limit=0.5,
                           seam_Rn=300)
        self.assertEqual(r2["ket_luan"], "Đạt")   # mối nối 0,67×300 = 201 ≥ 75,5

    def test_nhip_lon_va_FF_bang3(self):
        r = cv.metal_pipe(9000, 2000, 1900, 6.0, 228, 310, 200000, kind="longspan", RT=5000, live=False)
        # TL = 1,5×9,81×1900×2000e-9 × (2×5000)/2
        self.assertAlmostEqual(r["TL"], 1.5 * 9.81 * 1900 * 2000e-9 * 5000)
        self.assertAlmostEqual(r["Rn"], 0.67 * 228 * 6.0)
        self.assertIsNone(r["fcr"])
        lim, src = cv.flexibility_limit("spiral-steel-emb-19x19x190", I=1000.0)
        self.assertAlmostEqual(lim, 0.39)        # 0,039 × 1000^(1/3)
        self.assertEqual(src, "Bảng 3, tr.17")
        with self.assertRaises(ValueError):
            cv.flexibility_limit("khong-co")


# ---------------------------------------------------------------------------
# Ống nhựa — Điều 12.3
# ---------------------------------------------------------------------------
class OngNhua(unittest.TestCase):
    def test_tra_bang(self):
        Ms, w = cv.soil_modulus("Sn-90", 0.0279585)
        # nội suy 0,007–0,036: 8,790 + (10,342−8,790)×(0,0209585/0,029) = 9,9116
        self.assertAlmostEqual(Ms, 8.790 + 1.552 * 0.0209585 / 0.029, places=6)
        self.assertEqual(w, [])
        Ms2, w2 = cv.soil_modulus("Si-95", 0.40)
        self.assertEqual(Ms2, 14.409)
        self.assertTrue(w2)
        Df, _ = cv.shape_factor_Df(0.186, "sand-dense")   # giữa 0,124 và 0,248
        self.assertAlmostEqual(Df, 6.0)
        e = cv.effective_width(50, 2.0, 0.041, k=4.0)    # λ = 25×√(0,01025) = 2,531
        self.assertAlmostEqual(e["rho"], (1 - 0.22 / e["lambda"]) / e["lambda"])
        self.assertEqual(cv.effective_width(5, 2.0, 0.041)["rho"], 1.0)

    def test_ong_PE_vi_du(self):
        # PE M294 Ø915 (Bảng A11): A 9,52, c 22,9, I 3640; D = 990, Do = 1080, ID = 902, 75 năm
        r = cv.plastic_pipe(990, 1500, 1900, 9.52, 3640, "pe-corr-M294", "Sn-90", Do=1080, ID=902,
                            c=22.9, backfill="sand-dense", life="75")
        Ms = 8.790 + 1.552 * 0.0209585 / 0.029
        SH = 0.9 * Ms * 495 / (144.8 * 9.52)
        VAF = 0.76 - 0.71 * (SH - 1.17) / (SH + 2.92)
        self.assertAlmostEqual(r["SH"], SH)
        self.assertAlmostEqual(r["VAF"], VAF)
        self.assertEqual(r["CL"], 1.0)                  # l_w = 1975 > Do
        PF = 1.3 * VAF * 9.81 * 1900 * 1500e-9 + 1.75 * r["PL_live"]
        self.assertAlmostEqual(r["PF"], PF)
        self.assertAlmostEqual(r["TL"], PF * 540)
        self.assertAlmostEqual(r["Rr"], 9.52 * 6.2)
        # FF = 990²/(758×3640) = 0,3552 ≤ 0,54
        self.assertIn("pt 83, tr.70", _labels(r))
        self.assertEqual(r["ket_luan"], "Đạt")
        Bp = 1 / (1 + 4 * math.exp(-0.00021 * 1500))
        fcr = 9.24 * (495 / 9.52) * math.sqrt(Bp * 0.9 * Ms * 144.8 * 3640 / (0.149 * 495 ** 3))
        self.assertAlmostEqual(r["fcr"], fcr)

    def test_nuoc_va_FF_khong_dat(self):
        r = cv.plastic_pipe(990, 1500, 1900, 9.52, 300, "pe-corr-M294", "Sn-90", Hs_water=1000, hw=500,
                            live=False)
        self.assertTrue(any("γW = 1000" in w for w in r["canh_bao"]))
        self.assertEqual(r["ket_luan"], "Không đạt")     # FF = 990²/(758×300) = 4,31 > 0,54


if __name__ == "__main__":
    unittest.main()
