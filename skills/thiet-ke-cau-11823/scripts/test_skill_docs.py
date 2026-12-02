"""Kiểm tra SKILL.md định tuyến tới đủ file tham chiếu và giữ frontmatter trong giới hạn.

Run:  python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts
"""
from __future__ import annotations

import pathlib
import re
import unittest

HERE = pathlib.Path(__file__).resolve().parent
SKILL_DIR = HERE.parent
REFERENCE_DIR = SKILL_DIR / "references"
SKILL_MD = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
INDEX_MD = (REFERENCE_DIR / "INDEX.md").read_text(encoding="utf-8")
# Định tuyến nằm trong SKILL.md (quy tắc) và references/INDEX.md (bảng tra).
ROUTED_MD = SKILL_MD + "\n" + INDEX_MD


def read_part(prefix: str) -> str:
    """Ghép mọi file references/<prefix>*.md (một Phần có thể tách nhiều file)."""
    return "\n".join(p.read_text(encoding="utf-8")
                      for p in sorted(REFERENCE_DIR.glob(f"{prefix}*.md")))


def verification_status(path: pathlib.Path) -> tuple[str, int]:
    """Mức đối chiếu ảnh trang in của một file tham chiếu, đọc từ chính ghi chú trong file.

    Trả về (mức, số dấu ⚠). Bảng trong TRANG-THAI.md phải khớp hàm này.
    """
    text = path.read_text(encoding="utf-8")
    head = "\n".join(text.splitlines()[:15]).lower()
    body = text.lower()
    warn = text.count("⚠")
    if "chỉ lập bản đồ" in head:
        return "Bản đồ nội dung", warn
    seen = re.search(r"đã soi ảnh|chép từ \*\*ảnh|ảnh trang|text và ảnh", head)
    if seen and not re.search(r"chưa soi|vẫn cần đối chiếu|đợt này chưa soi", head):
        return "Đã soi ảnh", warn
    if seen:
        return "Một phần", warn
    if "đối chiếu văn bản gốc" in head:
        return "Đối chiếu text", warn
    if "đã soi" in body:
        return ("Một phần" if ("chưa soi" in body or "chép từ text" in body) else "Đã soi ảnh"), warn
    return "Chưa ghi", warn


def referenced_files(skill_md: str) -> set[str]:
    """Mọi `references/<ten>.md` được nhắc tới trong SKILL.md."""
    return set(re.findall(r"references/[\w.-]+\.md", skill_md))


class SkillRouting(unittest.TestCase):
    def test_every_reference_file_is_routed(self):
        on_disk = {f"references/{p.name}" for p in REFERENCE_DIR.glob("*.md")}
        self.assertEqual(on_disk, referenced_files(ROUTED_MD))

    def test_routed_files_exist(self):
        for f in referenced_files(ROUTED_MD):
            self.assertTrue((SKILL_DIR / f).is_file(), f)

    def test_frontmatter(self):
        fm = SKILL_MD.split("---")[1]
        self.assertRegex(fm, r"(?m)^name: thiet-ke-cau-11823$")
        desc = re.search(r"(?m)^description: (.*)$", fm).group(1)
        self.assertLessEqual(len(desc), 1024)
        # Một số agent đếm theo byte; chữ Việt có dấu tốn 2–3 byte/ký tự.
        self.assertLessEqual(len(desc.encode("utf-8")), 1024)


REPO_DIR = SKILL_DIR.parent.parent
README_MD = (REPO_DIR / "README.md").read_text(encoding="utf-8")
MANIFESTS = ["package.json", "gemini-extension.json", ".claude-plugin/plugin.json",
             ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json"]


class ClaimsMatchStatus(unittest.TestCase):
    """README, manifest và SKILL.md không hứa nhiều hơn TRANG-THAI.md và script."""

    def test_readme_covers_every_part(self):
        parts = {m for m in re.findall(r"^(phan-\d+)-", "\n".join(
            p.name for p in REFERENCE_DIR.glob("phan-*.md")), re.M)}
        for part in sorted(parts):
            self.assertIn(part + "-", README_MD, part)

    def test_readme_not_stale(self):
        self.assertNotIn("Phần 6, đợt 1)", README_MD)

    def test_no_fully_locked_claim(self):
        # Nhiều file chép từ text, chưa soi ảnh: không quảng cáo "khóa theo bản in".
        for f in MANIFESTS:
            text = (REPO_DIR / f).read_text(encoding="utf-8")
            self.assertNotIn("khóa theo bản in", text, f)
        self.assertNotIn("khóa theo bản in", SKILL_MD.split("---")[1])

    def test_unverified_warning_rule(self):
        self.assertIn("chưa soi ảnh", SKILL_MD)
        self.assertIn("chưa đối chiếu ảnh trang in", SKILL_MD)

    def test_hand_calc_rule_matches_index(self):
        # INDEX cho phép tính tay khi chưa có lệnh; SKILL.md phải nói cùng điều đó.
        self.assertIn("chưa có lệnh", INDEX_MD)
        self.assertIn("chưa có script kiểm", SKILL_MD)
        self.assertNotIn("Mọi con số phải chạy qua", SKILL_MD)

    def test_listed_commands_exist(self):
        calc = (HERE / "bridge_calc.py").read_text(encoding="utf-8")
        actual = set(re.findall(r'add_parser\(\s*"(\w+)"', calc))
        line = next(l for l in SKILL_MD.splitlines() if l.startswith("Lệnh hiện có:"))
        listed = set(re.findall(r"`(\w+)`", line.split("(trong")[0]))
        self.assertEqual(listed, actual)


class StatusTable(unittest.TestCase):
    """Cột "Đối chiếu" trong TRANG-THAI.md khớp ghi chú trong từng file tham chiếu."""

    TEXT = (REFERENCE_DIR / "TRANG-THAI.md").read_text(encoding="utf-8")

    def test_rows_match_files(self):
        rows = re.findall(r"`references/(phan-[\w.-]+\.md)` \| ([^|]+?) \| (\d*) \|", self.TEXT)
        self.assertGreater(len(rows), 60)
        for name, status, warn in rows:
            self.assertEqual((status, int(warn or 0)),
                             verification_status(REFERENCE_DIR / name), name)

    def test_every_file_listed(self):
        listed = set(re.findall(r"`references/(phan-[\w.-]+\.md)` \|", self.TEXT))
        on_disk = {p.name for p in REFERENCE_DIR.glob("phan-*.md")}
        self.assertEqual(on_disk, listed)


class IndexTable(unittest.TestCase):
    ROWS = [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in INDEX_MD.splitlines()
            if line.startswith("| ") and not line.startswith("| Câu hỏi về")]

    def test_four_columns(self):
        for row in self.ROWS:
            self.assertEqual(len(row), 4, row[0][:60])

    def test_status_column_matches_files(self):
        for _, f, _, status in self.ROWS:
            m = re.search(r"references/(phan-[\w.-]+\.md)", f)
            if m:
                self.assertEqual(status, verification_status(REFERENCE_DIR / m.group(1))[0], m.group(1))

    def test_commands_exist(self):
        calc = (HERE / "bridge_calc.py").read_text(encoding="utf-8")
        actual = set(re.findall(r'add_parser\(\s*"([\w-]+)"', calc)) | {"sketch"}
        for _, _, cmd, _ in self.ROWS:
            for name in re.findall(r"`([\w-]+)", cmd):
                self.assertIn(name, actual, cmd)


class Part4Reference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-4-phan-bo.md").read_text(encoding="utf-8")

    def test_all_tables_present_with_page(self):
        for t, page in [(4, 40), (5, 42), (6, 44), (7, 46), (8, 48), (9, 49),
                        (10, 50), (11, 51), (12, 53), (13, 54)]:
            self.assertRegex(self.TEXT, rf"Bảng {t}\b.*tr\.\s*{page}")

    def test_clauses(self):
        for c in ["6.2.2.1", "6.2.2.2.1", "6.2.2.2.2", "6.2.2.2.3", "6.2.2.2.4",
                  "6.2.2.2.5", "6.2.2.3.1", "6.2.2.3.2", "6.2.2.3.3", "6.2.3"]:
            self.assertIn(c, self.TEXT)


class Part11Reference(unittest.TestCase):
    TEXT = read_part("phan-11-")

    def test_all_tables_present_with_page(self):
        for t, page in [(1, 14), (2, 44), (3, 51), (4, 53)]:
            self.assertRegex(self.TEXT, rf"Bảng {t}\b.*tr\.\s*{page}")

    def test_table1_values_locked_to_print(self):
        # Bảng 1, tr.14–15 — đã soi ảnh trang 2026-12-01
        for row in ["| Sức kháng bị động của cấu kiện đứng | **0,75** |",
                    "| Sức kháng nhổ của neo (1) — trong đất rời | **0,65** |",
                    "| — trong đất dính | **0,70** |",
                    "| — trong đá | **0,50** |",
                    "| Sức kháng tựa — tường trọng lực và bán trọng lực | **0,55** |",
                    "| — tường đất có cốt | **0,65** |",
                    "| Trượt | **1,0** |"]:
            self.assertIn(row, self.TEXT)

    def test_spot_check_section(self):
        self.assertIn("Đề nghị kiểm tra ngẫu nhiên", self.TEXT)


class Part5Batch4Reference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-5-betong.md").read_text(encoding="utf-8")

    def test_table5_rows(self):
        self.assertIn("| ≤ 130 | 25,4 / 6,36 |", self.TEXT)
        self.assertIn("| 44,33 / 3,10 |", self.TEXT)
        self.assertIn("72,4 / 0,62 |", self.TEXT)

    def test_interface_shear_factors(self):
        for row in ["| **2,8** | **1,4** | **0,25** | **10,3** |",
                    "| **0,52** | **0,6** | **0,2** | **5,5** |",
                    "| **0,17** | **0,7** | **0,2** | **5,5** |"]:
            self.assertIn(row, self.TEXT)
        self.assertIn("`Avf ≥ 0,35·Acv / fy`", self.TEXT)

    def test_torsion(self):
        self.assertIn("`Tn = 2·Ao·At·fy·cot θ / s`", self.TEXT)


class Part4EffectiveWidth(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-4-phan-bo.md").read_text(encoding="utf-8")

    def test_effective_width(self):
        for s in ["`Δw = Ab / (2·ts)`", "`b ≤ 0,1·li`", "`bm = 0,173·li`",
                  "`bs = 0,104·li`", "`li = 0,8·l`", "`bod = L/5`"]:
            self.assertIn(s, self.TEXT)


class Part6Batch1Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_table1_rows_locked_to_print(self):
        # Bảng 1, tr.29 — đã soi ảnh
        for row in ["| M270M cấp 250 (thép kết cấu) | A709M cấp 250 | tới 100, tất cả thép hình | 400 | 250 |",
                    "| M270M cấp 690/690W | A709M cấp 690/690W | trên 65 đến 100 | 690 | 620 |"]:
            self.assertIn(row, self.TEXT)

    def test_modulus_and_expansion(self):
        self.assertIn("200 000 MPa", self.TEXT)
        self.assertIn("11,7 × 10⁻⁶", self.TEXT)

    def test_phi_factors_locked_to_print(self):
        # Điều 5.4.2, tr.34–35 — đã soi ảnh
        for row in ["| Uốn (φf) | 1,00 |", "| Kéo, chảy trong mặt cắt nguyên (φy) | 0,95 |",
                    "| Neo đinh chịu cắt khi kéo (φst) | 0,75 |",
                    "| Cọc chịu nén trong điều kiện đóng thuận lợi, không cần mũi cọc, cọc ống (φc) | 0,70 |"]:
            self.assertIn(row, self.TEXT)

    def test_table2_pile_sizes(self):
        # Bảng 2, tr.30 — đã soi ảnh
        self.assertIn("Cột A668 hạng F có giới hạn đường kính 250 mm", self.TEXT)


class Part6Batch2Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_bolt_strengths_and_galvanizing(self):
        # Điều 4.3.1, tr.30 — đã soi ảnh
        self.assertIn("725 MPa", self.TEXT)
        self.assertIn("830 MPa", self.TEXT)
        self.assertIn("không được mạ kẽm", self.TEXT)

    def test_nut_hardness_and_anchor_bolt_standards(self):
        self.assertIn("89 HRB", self.TEXT)
        self.assertIn("ASTM F1554", self.TEXT)

    def test_shear_stud_and_hardness_limits(self):
        self.assertIn("345 MPa", self.TEXT)
        self.assertIn("415 MPa", self.TEXT)
        self.assertIn("không thấp hơn 241 MPa", self.TEXT)

    def test_limit_states_clauses(self):
        for c in ["Điều 5.2.6 Phần 2", "Điều 10.6", "Điều 13.2.10.3", "Điều 6.6.2"]:
            self.assertIn(c, self.TEXT)


class Part6Batch3Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_table8_rows_locked_to_print(self):
        # Bảng 8, tr.60 — đã soi ảnh
        for row in ["| 250 | t ≤ 100 | 27 | 34 @ 21 | 20 @ 21 |",
                    "| 690/690W | 65 < t ≤ 100 | 49 | 68 @ -1 | 48 @ -1 |",
                    "| HPS 485W | t ≤ 100 | 38 | 48 @ -23 | 34 @ -23 |"]:
            self.assertIn(row, self.TEXT)

    def test_vertical_stiffener_and_bracing_values(self):
        for s in ["`Lb ≤ Lr ≤ R/10`", "9 000 mm", "12 000 mm", "450 mm rộng × 610 mm cao",
                  "**0,75 chiều cao dầm tổ hợp**", "**20°**", "1 200 mm"]:
            self.assertIn(s, self.TEXT)

    def test_min_thickness(self):
        self.assertIn("**8 mm**", self.TEXT)
        self.assertIn("**9 mm**", self.TEXT)
        self.assertIn("**4,5 mm**", self.TEXT)


class Part6Batch4Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_pin_formulas(self):
        # Pt (7)–(10), tr.66 — đã soi ảnh
        for s in ["`6,0·Mu / (φf·D³·Fy)", "≤ 0,95", "`(RpB)n = 1,5·t·D·Fy`",
                  "`D ≥ [3/4 + Fy / 2760] · b`"]:
            self.assertIn(s, self.TEXT)

    def test_curvature_and_camber_formulas(self):
        # Pt (11)–(14), tr.67–68 — đã soi ảnh
        for s in ["`R = 37·b·D / √(Fyw·ψ·tw)`", "`R = 51 700·b / (Fyw·ψ·t)`",
                  "45 750 mm", "305 000 mm", "`Δ = (ΔDL / ΔM) · (ΔM + ΔR)`",
                  "305 000 − R) / 259 000"]:
            self.assertIn(s, self.TEXT)

    def test_tension_resistance(self):
        for s in ["`Pr = φy·Pny = φy·Fy·Ag`", "`Pr = φu·Pnu = φu·Fu·An·U`", "**85 %**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch5Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_table9_rows_locked_to_print(self):
        # Bảng 9, tr.70–71 — đã soi ảnh
        for row in ["| 4 | Các bản mà lực kéo truyền bằng đường hàn dọc (*) | L ≥ 2w: U = 1,0; 2w > L ≥ 1,5w: U = 0,87; 1,5w > L ≥ w: U = 0,76 |",
                    "| 7 | Thép hình dạng W, M, S, HP hoặc hình T cắt từ thép hình đó (tính U cả trường hợp 2, lấy giá trị lớn hơn). Bản cánh nối có 3 bản ốp trở lên theo hướng lực tác dụng | b_f ≥ (2/3)·d: U = 0,90; b_f < (2/3)·d: U = 0,85 |",
                    "| 8 | Thép góc đơn (tính U cả trường hợp 2, lấy giá trị lớn hơn). Có 4 hoặc nhiều hơn bản nối trên bản nhánh theo chiều lực tác dụng | U = 0,80 |"]:
            self.assertIn(row, self.TEXT)

    def test_combined_tension_bending(self):
        # Pt (17)–(18), tr.72 — đã soi ảnh
        for s in ["`Pu / (2,0·Pr) + (Mux / Mrx + Muy / Mry) ≤ 1,0`",
                  "`Pu / Pr + (8,0 / 9,0)·(Mux / Mrx + Muy / Mry) ≤ 1,0`"]:
            self.assertIn(s, self.TEXT)

    def test_slenderness_and_bolt_hole(self):
        for s in ["λ/r ≤ **140**", "λ/r ≤ **200**", "λ/r ≤ **240**", "cộng thêm 2 mm", "**38 mm**", "**1,25 lần**"]:
            self.assertIn(s, self.TEXT)

    def test_bolt_plate_limits(self):
        for s in ["`Pr = φb·Pn = φb·Ab·Fy`", "**1,4 lần**", "**12 %**", "**135 %**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch6Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_compression_resistance_and_interaction(self):
        # Pt (20)–(22), tr.76 — đã soi ảnh
        for s in ["`Pr = φc·Pn`", "`Pu / (2,0·Pr) + (Mux / Mrx + Muy / Mry) ≤ 1,0`",
                  "`Pu / Pr + (8,0 / 9,0)·(Mux / Mrx + Muy / Mry) ≤ 1,0`"]:
            self.assertIn(s, self.TEXT)

    def test_nominal_compression_pt23_24(self):
        # Pt (23)–(24), tr.78 — đã soi ảnh: điều kiện là Pe/P0
        for s in ["Pe / P0 ≥ 0,44", "Pe / P0 < 0,44", "`Pn = [0,658^(P0 / Pe)] · P0`",
                  "`Pn = 0,877 · Pe`"]:
            self.assertIn(s, self.TEXT)

    def test_slenderness_limits(self):
        self.assertIn("**120**", self.TEXT)
        self.assertIn("**140**", self.TEXT)


class Part6Batch7Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_elastic_buckling_formulas(self):
        # Pt (25)–(31), tr.81 — đã soi ảnh
        for s in ["`Pe = π²·E / (K·ℓ / rs)² · Ag`", "G·J] · Ag / (Ix + Iy)",
                  "`H = 1 − y0² / r0²`", "`r0² = y0² + (Ix + Iy) / Ag`"]:
            self.assertIn(s, self.TEXT)

    def test_cubic_for_unsymmetric_section(self):
        # Pt (32)–(34), tr.82 — đã soi ảnh
        self.assertIn("(Pe − Pex)(Pe − Pey)(Pe − Pez)", self.TEXT)
        self.assertIn("`Pex = π²·E / (Kx·ℓx / rx)² · Ag`", self.TEXT)
        self.assertIn("`r0² = x0² + y0² + (Ix + Iy) / Ag`", self.TEXT)


class Part6Batch8Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_table10_codes_and_rows(self):
        # Bảng 10, tr.79–80 — đã soi ảnh
        for s in ["FB: oằn do uốn", "FTB: oằn do xoắn-uốn kết hợp", "SLB: oằn cục bộ cánh (thép góc)",
                  "A.1 Chữ I", "(25)"]:
            self.assertIn(s, self.TEXT)

    def test_local_buckling_pt35_37(self):
        for s in ["`b / t ≤ k·√(E / Fy)`", "`b / t ≤ 0,64·√(kc·E / Fy)`", "`0,35 ≤ kc ≤ 0,76`"]:
            self.assertIn(s, self.TEXT)

    def test_pt38_40(self):
        for s in ["`kc ≤ 4 / √(D / tw)`", "`D / t ≤ 2,8·√(E / Fy)`",
                  "`Pu / Pr + Mux / Mrx + Muy / Mry ≤ 1,0`"]:
            self.assertIn(s, self.TEXT)


class Part6Batch9Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_table11_values(self):
        # Bảng 11, tr.84 — đã soi ảnh
        for row in ["| 0,56 | Nửa bề rộng bản cánh của mặt cắt I", "| 0,45 | Cánh nhô ra của thép góc đơn",
                    "| 1,40 | Các bản cánh và bản bụng của mặt cắt tổ hợp hộp",
                    "| 1,49 | Các bản bụng của mặt cắt I, U", "| 1,86 | Các bản nắp có khoét lỗ"]:
            self.assertIn(row, self.TEXT)

    def test_slender_element_formulas(self):
        # Pt (41)–(52), tr.85–87 — đã soi ảnh
        for s in ["`Qs = 1,415 − 0,74·(b/t)·√(Fy/E)`", "`Qs = 1,908 − 1,22·(b/t)·√(Fy/E)`",
                  "`Qs = 1,34 − 0,76·(b/t)·√(Fy/E)`", "`Qs = 0,53·E / [Fy·(b/t)²]`",
                  "`Qs = 1,415 − 0,65·(b/t)·√(Fy / (kc·E))`", "`Qa = Aeff / A`",
                  "`be = 1,92·t·√(E/f)·[1 − (0,38 / (b/t))·√(E/f)] ≤ b`",
                  "`be = 1,92·t·√(E/f)·[1 − (0,34 / (b/t))·√(E/f)] ≤ b`",
                  "`Qa = 0,038·E / [Fy·(D/t)] + 2/3`"]:
            self.assertIn(s, self.TEXT)


class Part6Batch10Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_built_up_and_holes(self):
        # Pt (53)–(54), tr.87–88 — đã soi ảnh
        self.assertIn("`(Kλ/r)m = √[ (Kλ/r)0² + 0,82 · (α² / (1 + α²)) · (a / rib)² ]`", self.TEXT)
        self.assertIn("`V = (Pr / 100) · [100 / ((λ/r) + 10) + 8,8·(λ/r)·(Fy / E)]`", self.TEXT)

    def test_angle_members_pt55_58(self):
        # Pt (55)–(58), tr.89 — đã soi ảnh
        for s in ["`(Kλ/r)eff = 32 + 1,25·(λ/rx)` (pt 56)", "(pt 57)", "(pt 58)"]:
            self.assertIn(s, self.TEXT)

    def test_composite_columns(self):
        # Pt (59)–(64), Bảng 12, tr.90–91 — đã soi ảnh
        for s in ["`Pn = 0,66^λ · Fe · As` (pt 59)", "`Fe = Fy + C1·Fyr·(Ar / As) + C2·f'c·(Ar / As)`",
                  "`Pe = As·Fe / λ` (pt 64)", "| C1 | 1,0 | 0,70 |", "| C3 | 0,40 | 0,20 |",
                  "**4 %**", "**20 MPa** đến **55 MPa**", "**420 MPa**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch11Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_cfst_limits(self):
        # Pt (65), tr.92 — đã soi ảnh
        for s in ["`D / t ≤ 0,15 · E / Fyst` (pt 65)", "610 mm hoặc nhỏ hơn", "**0,04 %**", "**21 MPa**", "**0,075·Fyst**"]:
            self.assertIn(s, self.TEXT)

    def test_cfst_strength_pt66_73(self):
        # Pt (66)–(73), tr.93–94 — đã soi ảnh
        for s in ["`Pn = 0,658·P0` (pt 67)", "`Pn = 0,877·P0` (pt 68)",
                  "`P0 = 0,95·f'c·Ac + Fyst·Ast + Fyb·Asb`", "`Pe = π²·EIeff / (K·ℓ)²` (pt 70)",
                  "`EIeff = Est·Ist + Esi·Isi + C'·Ec·Ic` (pt 71)",
                  "`C' = 0,15 + P/P0 + (Ast + Asb) / (Ast + Asb + Ac) ≤ 0,9` (pt 72)",
                  "`PD = 0,5 · PC · (Pn / P0)` (pt 73)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch12Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_composite_moduli_and_mixed_section(self):
        # Pt (74), tr.96; Điều 10.1.1–10.1.3
        for s in ["`n = Es / Ec` (pt 74)", "**3n**", "**70 %**", "**250 MPa**", "**120 %**"]:
            self.assertIn(s, self.TEXT)

    def test_flange_bracing_pt75_77(self):
        # Pt (75)–(77), tr.98 — đã soi ảnh
        for s in ["`ft ≤ 0,6·Fyf` (pt 75)", "`Lb ≤ 1,2·Lp·√[ Cb·Rb / (fbu / Fyc) ]` (pt 76)",
                  "`Lb ≤ 1,2·Lp·√[ Cb·Rb / (Mu / Myc) ]` (pt 77)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch13Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_web_buckling_pt81_84(self):
        # Pt (81)–(84), tr.101 — đã soi ảnh
        for s in ["`Fcrw = 0,9·E·k / (D / tw)²` (pt 81)", "`k = 9 / (Dc / D)²` (pt 82)",
                  "`k = 5,17 / (ds / D)² ≥ 9 / (Dc / D)` (pt 83)", "`k = 11,64 / (Dc − dc)²` (pt 84)"]:
            self.assertIn(s, self.TEXT)

    def test_hybrid_and_web_load_pt85_89(self):
        # Pt (85)–(89), tr.101–102 — đã soi ảnh
        for s in ["`Rh = [12 + β·(3ρ − ρ³)] / (12 + 2β)` (pt 85)", "`β = 2·Dn·tw / Afn` (pt 86)",
                  "`D / tw ≤ 0,95·√(Ek / Fyc)` (pt 87)", "`2·Dc / tw ≤ λrw` (pt 88)",
                  "`Rb = 1 − [a / (1200 + 300·awc)] · (2·Dc / tw − λrw) ≤ 1,0` (pt 89)"]:
            self.assertIn(s, self.TEXT)

    def test_cracking_and_cover_plate_rules(self):
        for s in ["`ft ≤ 0,84·(An / Ag)·Fu ≤ Fyt` (pt 80)", "**1 %**", "**400 MPa**", "**300 mm**",
                  "`fr = 0,24·√f'c`"]:
            self.assertIn(s, self.TEXT)


class Part6Batch14Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_lambda_rw_and_awc(self):
        # Pt (90)–(92), tr.103 — đã soi ảnh
        for s in ["`λrw = 5,7·√(E / Fyc)` (pt 90)", "`awc = 2·Dc·tw / (bfc·tfc)` (pt 91)"]:
            self.assertIn(s, self.TEXT)

    def test_size_limits_pt93_98(self):
        # Pt (93)–(98), tr.103–104 — đã soi ảnh
        for s in ["`D / tw ≤ 150` (pt 93)", "`D / tw ≤ 300` (pt 94)", "`bf / (2·tf) ≤ 12,0` (pt 95)",
                  "`bf ≥ D / 6` (pt 96)", "`0,1 ≤ Iyc / Iyt ≤ 10` (pt 98)"]:
            self.assertIn(s, self.TEXT)

    def test_construction_checks_pt99_104(self):
        # Pt (99)–(102), tr.105 — đã soi ảnh; (103)–(104) text
        for s in ["`fbu + fℓ ≤ φf·Rh·Fyc` (pt 99)", "`fbu + (1/3)·fℓ ≤ φf·Rh·Fnc` (pt 100)",
                  "`fbu ≤ φf·Fcrw` (pt 101)", "`fbu + fℓ ≤ φf·Rh·Fyt` (pt 102)",
                  "`Vu ≤ φv·Vcr` (pt 104)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch15Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_stability_pt105_107(self):
        # Pt (105)–(107), tr.107 — đã soi ảnh
        for s in ["`Mgs = (π²·wg·E / L²) · √(Ieff · Ix)` (pt 105)", "`Ieff = Iyc + (t / c)·Iyt` (pt 107)"]:
            self.assertIn(s, self.TEXT)

    def test_service_pt108_111(self):
        # Pt (108)–(111), tr.109 — đã soi ảnh
        for s in ["`ff ≤ 0,95·Rh·Fyf` (pt 108)", "`ff + fℓ / 2 ≤ 0,95·Rh·Fyf` (pt 109)",
                  "`ff + fℓ / 2 ≤ 0,80·Rh·Fyf` (pt 110)", "`fc ≤ Fcrw` (pt 111)"]:
            self.assertIn(s, self.TEXT)

    def test_strength_limits_pt113_114(self):
        for s in ["`2·Dcp / tw ≤ 3,76·√(E / Fyc)` (pt 113)", "`2·Dc / tw ≤ 5,7·√(E / Fyc)` (pt 114)",
                  "**485 MPa**", "**20°**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch16Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_compact_section_pt115_119(self):
        # Pt (115)–(119), tr.112–113 — đã soi ảnh
        for s in ["`Iyc / Iyt ≥ 0,3` (pt 115)", "`Mu + (1/3)·fℓ·Sxt ≤ φf·Mn` (pt 116)",
                  "`Mn = Mp · (1,07 − 0,7·Dp / Dt)` (pt 118)", "`Mn ≤ 1,3·Rh·My` (pt 119)",
                  "**0,009 rad**"]:
            self.assertIn(s, self.TEXT)

    def test_noncompact_and_ductility_pt120_124(self):
        for s in ["`fbu ≤ φf·Fnc` (pt 120)", "`fbu + (1/3)·fℓ ≤ φf·Fnt` (pt 121)",
                  "`Fnc = Rb·Rh·Fyc` (pt 122)", "`Fnt = Rh·Fyt` (pt 123)", "`Dp ≤ 0,42·Dt` (pt 124)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch17Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_noncompact_flange_pt128_132(self):
        # Pt (129)–(132), tr.116 — đã soi ảnh
        for s in ["`λf = bfc / (2·tfc)` (pt 130)", "`λpf = 0,38·√(E / Fyt)` (pt 131)",
                  "`λrf = 0,56·√(E / Fyt)` (pt 132)"]:
            self.assertIn(s, self.TEXT)

    def test_lateral_torsional_pt133_141(self):
        # Pt (133)–(141), tr.116–117 — đã soi ảnh
        for s in ["`Fnc = Rb·Rh·Fyc` (pt 133)", "`Lp = 1,0·rt·√(E / Fyc)` (pt 136)",
                  "`Lr = π·rt·√(E / Fyr)` (pt 137)", "`Cb ≤ 2,3` (pt 139)",
                  "`Fcr = Cb·Rb·π²·E / (Lb / rt)²` (pt 140)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch18Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_web_shear_pt145_150(self):
        # Pt (148)–(150), tr.120 — đã soi ảnh
        for s in ["`2·D·tw / (bfc·tfc + bft·tft) ≤ 2,5` (pt 148)",
                  "`Vn = Vp · [ C + 0,87·(1 − C) / √(1 + (d0 / D)²) ]` (pt 149)",
                  "`Vp = 0,58·Fyw·D·tw` (pt 150)"]:
            self.assertIn(s, self.TEXT)

    def test_unstiffened_web_and_flange_pt144_147(self):
        for s in ["`Fnt = Rh·Fyt` (pt 144)", "`Vr = φv · Vn` (pt 145)", "`Vn = Vcr = C·Vp` (pt 146)",
                  "**5,0**", "**3D**", "**1,5D**", "**20 %**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch19Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_shear_stability_factor_pt151_155(self):
        # Pt (151)–(155), tr.121 — đã soi ảnh
        for s in ["`C = [1,12 / (D / tw)]·√(E·k / Fyw)` (pt 152)",
                  "`k = 5 + 5 / (d0 / D)²` (pt 154)",
                  "`Vn = Vp · [ C + 0,87·(1 − C) / (√(1 + (d0 / D)²) + d0 / D) ]` (pt 155)",
                  "`Vn = Vcr = C·Vp` (pt 156)", "**1,5 D**"]:
            self.assertIn(s, self.TEXT)

    def test_stud_spacing_and_geometry(self):
        for s in ["**4,0**", "**5 mm**", "`p ≤ nZr / Vsr` (pt 158)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch20Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_fatigue_of_studs_pt163_168(self):
        # Pt (163)–(168), tr.124 — đã soi ảnh
        for s in ["`Zr = 38·d²` (pt 163)", "`α = 238 − 29,5·log N` (pt 165)",
                  "`Zr = 368·W` (pt 166)", "`B = 1641 − 189·log N` (pt 168)", "**≥ 960**", "**≥ 1850**"]:
            self.assertIn(s, self.TEXT)

    def test_ultimate_stud_pt170_181(self):
        # Pt (170)–(181), tr.126–127 — đã soi ảnh
        for s in ["`Qr = φsc · Qn` (pt 170)", "`n = P / Qr` (pt 171)", "`P = √(Pp² + Fp²)` (pt 172)",
                  "`Fp = Pp · Lp / R` (pt 175)", "`P = √(PT² + FT²)` (pt 176)",
                  "`Qn = 0,5·Asc·√(f'c·Ec) ≤ Asc·Fu` (pt 181)", "**25 mm**", "**50 mm**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch21Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_stiffener_flange_pt183_184(self):
        # Pt (183)–(184), tr.129 — đã soi ảnh
        for s in ["`bt ≥ 50 + D / 30` (pt 183)", "`16,0·tp ≥ bt ≥ 0,25·bf` (pt 184)"]:
            self.assertIn(s, self.TEXT)

    def test_stiffener_inertia_pt185_192(self):
        # Pt (187)–(192), tr.129–130 — đã soi ảnh
        for s in ["`It1 = b·tw³·J` (pt 187)", "`J = 2,5 / (d / D)² − 2,0 ≥ 0,5` (pt 189)",
                  "`Fcrs = 0,31·E / (bt / tp)² ≤ Fys` (pt 190)",
                  "`It ≥ It1 + (It2 − It1)·ρw` (pt 191)"]:
            self.assertIn(s, self.TEXT)

    def test_bearing_stiffener_pt196_198(self):
        for s in ["`bt ≤ 0,48·tp·√(E / Fys)` (pt 196)", "`(Rsb)r = φb·(Rsb)n` (pt 197)",
                  "`(Rsb)n = 1,4·Apn·Fys` (pt 198)", "**0,75 D**", "**9·tw**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch22Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_longitudinal_stiffener_pt199_205(self):
        # Pt (199), (202)–(205) — (202)–(205) đã soi ảnh tr.134
        for s in ["`fs ≤ φf·Rh·Fys` (pt 199)",
                  "`r ≥ 0,16·do·√(Fyc / E) / √(1 − 0,6·Fyc / (Rh·Fys))` (pt 202)",
                  "`β = Z / 6 + 1` (pt 203)", "`β = Z / 12 + 1` (pt 204)",
                  "`Z = 0,95·do² / (R·tw) ≤ 10` (pt 205)", "**18·tw**"]:
            self.assertIn(s, self.TEXT)

    def test_cover_plates_pt206(self):
        for s in ["`Lcp ≥ 2·d + 900` (pt 206)", "**20 mm**", "**75 mm**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch23Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_box_limits_and_flange_pt208_212(self):
        for s in ["`D / tw ≤ 150` (pt 208)", "`D / tw ≤ 300` (pt 209)", "`bf / (2·tf) ≤ 12,0` (pt 210)",
                  "`bf ≥ D / 6` (pt 211)", "**120 %**", "**1800 mm**"]:
            self.assertIn(s, self.TEXT)

    def test_shear_torsion_and_construction_pt207_217(self):
        for s in ["`Fvr = 0,75·φv·Fyf / √3` (pt 207)", "**135 MPa**", "`fbu ≤ φf·Fnc` (pt 213)",
                  "`Δ = √(1 − 3·(fv / Fyf)²)` (pt 216)", "`fv = T / (2·Ao·tf)` (pt 217)", "**1/360**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch24Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_ductile_compact_limits_pt218_221(self):
        for s in ["`2·Dcp / tw ≤ 3,76·√(E / Fyc)` (pt 218)", "`Mu ≤ φf·Mn` (pt 219)",
                  "`fbu ≤ φf·Fnc` (pt 220)", "`fbu ≤ φf·Fnt` (pt 221)", "**480 MPa**"]:
            self.assertIn(s, self.TEXT)

    def test_box_flange_resistance_pt222_228(self):
        for s in ["`Fnc = Rb·Rh·Fyc` (pt 222)", "`fv = T / (2·Ao·tf)` (pt 225)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch25Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_box_flange_limits_pt229_242(self):
        for s in ["`fbu ≤ φf·Fnc` (229)", "`fbu ≤ φf·Fnt` (230)", "`λp = 0,57·√(E·k / (Fyc·Δ))` (239)",
                  "`Fcv = 0,58·Fyc` (235)", "`Fcv = 0,9·E·ks / λf²` (237)",
                  "`λf = bfc / tfc` (238)", "`fv = T / (2·A0·tfc)` (242)", "`ks` = 5,34"]:
            self.assertIn(s, self.TEXT)


class Part6Batch26Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_flange_tension_and_shear_pt247_250(self):
        for s in ["`Fnt = Rh·Fyt` (pt 247)", "`Vui = Vu / cos θ` (pt 248)", "**18·tf**",
                  "`bλ ≤ 0,48·ts·√(E / Fyc)` (pt 250)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch27Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_resistance_and_shear_pt252_254(self):
        for s in ["`Vr = φv·Vn` (pt 253)", "**1,2**", "`Vn = 0,5·Fcr·Ag` (pt 254)", "**0,93**"]:
            self.assertIn(s, self.TEXT)

    def test_flange_slenderness_pt259_261(self):
        for s in ["`λf = bf / (2·tf)` (pt 259)", "`λpf = 0,38·√(E / Fyf)` (pt 260)",
                  "`λrf = 0,83·√(E / Fyf)` (pt 261)", "`Mn = Mp` (pt 257)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch28Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_hss_box_pt263_271(self):
        for s in ["`Mn = Mp = Fy·Z` (pt 263)", "`Mn = Fy·Seff` (pt 265)",
                  "`λpf = 1,12·√(E / Fy)` (pt 266)", "`λrf = 1,40·√(E / Fy)` (pt 267)",
                  "`λpw = 2,42·√(E / Fy)` (pt 271)", "**0,93**"]:
            self.assertIn(s, self.TEXT)

    def test_round_tube_pt272(self):
        for s in ["`Mn = Mp = Fy·Z` (pt 272)", "**0,45·E / Fy**", "**0,07·E / Fy**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch29Reference(unittest.TestCase):
    # Lỗi in gom ở LOI-IN.md (đã chuyển khỏi các file phần), vẫn thuộc Phần 6.
    TEXT = read_part("phan-6-") + (REFERENCE_DIR / "LOI-IN.md").read_text(encoding="utf-8")

    def test_round_tube_local_buckling_pt273_275(self):
        for s in ["`Mn = [0,021·E / (D/t) + Fy]·S` (pt 273)", "`Mn = Fcr·S` (pt 274)",
                  "`Fcr = 0,33·E / (D/t)` (pt 275)"]:
            self.assertIn(s, self.TEXT)

    def test_tee_and_angle_pt276_283(self):
        for s in ["`Mn = Mp = Fy·Zx` (pt 276)", "**1,6 My**", "Mp = Fy·Zx ≤ 1,6·My",
                  "λpf = 0,38·√(E / Fy)", "`G = 0,385·E`"]:
            self.assertIn(s, self.TEXT)


class Part6Batch30Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_u_channel_and_bar_pt293_297(self):
        for s in ["`λpf = 0,38·√(E / Fy)` (pt 294)", "`λpw = 3,76·√(E / Fy)` (pt 296)",
                  "`Mn = Mp = Fy·Z ≤ 1,6·My` (pt 297)", "`Mn = Fcr·Sx ≤ Mp` (299)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch31Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_composite_pt300_304(self):
        for s in ["`Mn = Mps` (pt 300)", "`Mn = Myc` (pt 301)", "(302)", "0,3", "8,8·√(E / Fy)"]:
            self.assertIn(s, self.TEXT)

    def test_psdm_introduction(self):
        for s in ["Phương pháp phân bố ứng suất đàn hồi (PSDM)", "Phương pháp tương thích ứng biến (SCM)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch32Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_composite_shear_and_connection_general(self):
        for s in ["`Vn = 1,16·D·tw·Fy` (pt 314)", "**75 %**", "**10 mm**", "**hai bulông**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch33Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_bolt_resistance_pt315_317(self):
        for s in ["`Rr = Rn` (pt 315)", "`Rr = φ·Rn` (pt 316)", "`Tr = φ·Tn` (pt 317)",
                  "**1:20**", "**345 MPa**", "**24 mm**", "**8,0 mm**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch34Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_bolt_hole_and_spacing_pt318(self):
        for s in ["`S ≤ 100 + 4,0·t ≤ 175` (pt 318)", "**125 mm**", "**1270 mm**", "**25 mm**"]:
            self.assertIn(s, self.TEXT)

    def test_shear_and_slip_pt321_323(self):
        for s in ["`Rn = 0,48·Ab·Fub·Ns` (pt 321)", "`Rn = 0,38·Ab·Fub·Ns` (pt 322)",
                  "`Rn = Kh·Ks·Ns·Pt` (pt 323)", "**1,0 %**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch35Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_bearing_pt324_327(self):
        for s in ["`Rn = 2,4·d·t·Fu` (pt 324)", "`Rn = 1,2·Lc·t·Fu` (pt 325)",
                  "`Rn = 2,0·d·t·Fu` (pt 326)", "`Rn = Lc·t·Fu` (pt 327)"]:
            self.assertIn(s, self.TEXT)

    def test_tension_and_combined_pt328_331(self):
        for s in ["`Tn = 0,76·Ab·Fub` (pt 328)", "`Tn = 0,76·Ab·Fub` (pt 330)", "**30 %**",
                  "**ASTM A307 không được dùng**", "`1 − Tu / Pt` (pt 332)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch36Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_weld_resistance_pt333_337(self):
        for s in ["`Rn = 0,48·Ab·Fub·Ns` (pt 333)", "`Rr = 0,6·fe1·Fexx` (pt 334)",
                  "`Rr = 0,6·fe2·Fexx` (pt 337)", "**60 %**", "**2 mm**", "**TCVN 10309:2014**",
                  "| T ≤ 20 | 6 |", "| 20 < T | 8 |"]:
            self.assertIn(s, self.TEXT)


class Part6Batch37Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_block_shear_and_connection_plates(self):
        for s in ["`Rr = φbs·Rp·(0,58·Fu·Avn + Ubs·Fu·Atn) ≤ φbs·Rp·(0,58·Fy·Avg + Ubs·Fu·Atn)` (pt 338)", "**85 %**", "**4 lần**",
                  "**40 mm**", "**2 lần**", "`Rr = φv · 0,58 · Fy · Avg` (pt 339)"]:
            self.assertIn(s, self.TEXT)


class Part6Batch38Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_splice_web_pt341(self):
        for s in ["`Vuw = 1,5·Vu` (pt 341)", "không nhỏ hơn 50 %", "**hai hàng bulông**"]:
            self.assertIn(s, self.TEXT)


class Part6Batch39Reference(unittest.TestCase):
    TEXT = read_part("phan-6-")

    def test_flange_splice_and_fillers(self):
        for s in ["`Fs = fs / Rh` (pt 348)", "`R = (1 + γ) / (1 + 2γ)` (pt 349, đã soi ảnh tr.190)", "**6,0 mm**",
                  "**2,0 mm**", "không lớn hơn 1:2,5", "**TCVN 10309:2014**"]:
            self.assertIn(s, self.TEXT)


class Part6FatigueReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-mo.md").read_text(encoding="utf-8")

    def test_fatigue_criterion_and_category_a_b(self):
        for s in ["`γ·(Δf) ≤ (ΔF)n` (pt 1)", "| A | 1.1", "| B | 1.2", "| 165 |", "| 110 |",
                  "ADTT"]:
            self.assertIn(s, self.TEXT)


class Part6FatigueTable3Reference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-mo-bang3.md").read_text(encoding="utf-8")

    def test_table3_rows_locked_to_images(self):
        # Bảng 3 tr.38–42 — đã soi ảnh
        for row in ["| 1.3 Các bộ phận đầu nối dầm", "| 1.5 Vị trí khoét lỗ",
                    "| 2.1 Kim loại cơ bản tại mặt cắt nguyên", "| 2.4 Kim loại cơ bản tại mặt cắt thực của đầu thanh",
                    "| 3.1 Kim loại cơ bản và kim loại hàn", "| 3.5 Kim loại cơ bản tại điểm kết thúc",
                    "| 3.7 Kim loại cơ bản tại điểm kết thúc của đường hàn"]:
            self.assertIn(row, self.TEXT)
        self.assertIn("1,28 × 10¹¹", self.TEXT)


class Part6FatigueTable3ContinuedReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-mo-bang3-tiep.md").read_text(encoding="utf-8")

    def test_fatigue_constants_and_limits(self):
        for s in ["| B′ | 20,0 |", "| E″ | 1,28 |", "| Bulông M164M (A325M) chịu kéo dọc trục | 5,61 |",
                  "| B′ | 83 |", "| E′ | 18 |", "| Bulông M164M (A325M) chịu kéo dọc trục | 214 |",
                  "`(ΔF)n = (A / N)^(1/3)` (pt 3)", "`N = (365)·(75)·n·(ADTT)SL` (pt 4)",
                  "khe hở tối thiểu 25 mm", "| 1,0 (cả hai cột) | 1,0 (cả hai cột) |"]:
            self.assertIn(s, self.TEXT)


class Part6FatigueTorsionReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-mo-xoan.md").read_text(encoding="utf-8")

    def test_cross_frame_and_bracing_values(self):
        for s in ["90 000 N", "**10°**", "**2/3**", "**75 mm**", "**150 mm**", "**100 mm**",
                  "**Không được hàn đầu trên và đầu dưới**", "**Điều 8.3.6 Phần 9**"]:
            self.assertIn(s, self.TEXT)


class Part6GirderRulesReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-quy-dinh-ket-cau.md").read_text(encoding="utf-8")

    def test_truss_rules(self):
        for s in ["**một phần mười**", "Điều 7.4.4", "Điều 8.5.2 và 9.4.3.2",
                  "C.7.2 Nhịp giàn chạy dưới", "Điều 14.2.8"]:
            self.assertIn(s, self.TEXT)


class Part12GeneralReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-tong-quat.md").read_text(encoding="utf-8")

    def test_resistance_factors_and_limits(self):
        for s in ["`Rr = ϕ·Rn` (1)", "| Ống cống bê tông cốt thép, phương pháp thiết kế trực tiếp, lắp đặt loại 1 | Uốn | 0,9 |",
                  "| Ống nhựa dẻo nóng (PE và PVC) | Lực đẩy ϕT | 1,00 |",
                  "| Bản nhôm 230 × 64 | Vòm | 0,41 |", "`Cs ≥ 8,75` N/mm", "`Cs ≥ 19,5` N/mm",
                  "| Ống kim loại gợn sóng | - | S/8 ≥ 300 mm |", "**450 MPa**", "**480 MPa**",
                  "**một nửa** đường kính ống", "**600 mm**"]:
            self.assertIn(s, self.TEXT)


class Part12CulvertMetalReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-kim-loai.md").read_text(encoding="utf-8")

    def test_metal_culvert_equations_and_limits(self):
        for s in ["`TL = PL · (S / 2)` (2)", "`Rn = φ·Fy·A` (3)", "`FF = S² / (Em · I)` (6)",
                  "**0,22**", "**không quá 760 mm**", "**75 mm**", "**60%**", "**4000 mm**", "**0,3**"]:
            self.assertIn(s, self.TEXT)


class Part12LongSpanReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-kim-loai.md").read_text(encoding="utf-8")

    def test_long_span_table_and_equations(self):
        for s in ["| Chiều dày tối thiểu đỉnh vòm (mm) | 2,82 | 3,56 | 4,32 | 5,54 | 6,32 |",
                  "| 7,11 | 600 | 600 | 750 | 900 | 1200 |", "`Δ ≤ 0,01·S² / R` (7)",
                  "`P1 = T / (Rc + d1)` (10)", "`d = 300·T / PBrg − Rc` (11)",
                  "**145 000 N**", "**220 000 N**", "**1800 mm**", "**80°**"]:
            self.assertIn(s, self.TEXT)


class Part12BoxCulvertReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-kim-loai.md").read_text(encoding="utf-8")

    def test_box_culvert_tables_and_equations(self):
        for s in ["`Mpc ≥ CH · Pc · [Mdlu + Mllu]` (18)", "`CH = 1,15 − (H − 420) / 4200` (20)",
                  "| 8 | 0,63 | 0,70 | 0,82 | 0,93 |", "| 142 000 | 1,00 |", "| Rh | 0,66 | 0,74 | 0,87 | 1,00 |",
                  "`t = tb · RAL · Rc · Rf` (22)", "**1900 kg/m³**", "**1370 mm**", "**1,2**"]:
            self.assertIn(s, self.TEXT)


class Part12ConcreteCulvertReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_concrete_culvert_equations_and_tables(self):
        for s in ["`WE = g · Fe · γs · Bc · H × 10⁻⁹` (23)", "`h2 = (1,5·A2) / [(d)·(1 + v) + (2e)]` (26)",
                  "| VAF (hiệu ứng vòm thẳng đứng) | 1,35 | 1,40 | 1,40 | 1,45 |",
                  "`As ≥ 2,26×10⁻⁵ · (Si + h)² / fy ≥ 0,15` (29)", "`g = 0,85·f'c` (28)",
                  "không ít hơn 1760 kg/m³", "**0,25 mm**", "**10°**", "**840 mm**"]:
            self.assertIn(s, self.TEXT)


class Part12ConcreteCulvertShearReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_crack_shear_and_stirrup_equations(self):
        for s in ["`Frt = (3660 − Si)² / (16,77×10⁶) + 0,80`", "`Fcr = [1,9×10⁻⁴·B1·φ / (d·As)]",
                  "`Vn = 5,23·d·Fvp·√f'c · (0,0175 + ρ) · [Fd·Fn / Fc]` (43)",
                  "`Fd = 0,8 + 41/d ≤ 1,3` (45)", "`Fd = 0,8 + 41/d ≤ 1,4` (46)",
                  "`Vc = 4·Vr / (Mnu/(Vu·d) + 1) ≤ 0,166·φv·d·√f'c` (55)", "**49 MPa**",
                  "| 3 | Thanh có gờ hoặc thanh cốt thép bất kỳ có cốt đai vòng móc neo vào đó | 1,9 |"]:
            self.assertIn(s, self.TEXT)


class Part12ConcreteCulvertNeoReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_anchorage_and_indirect_design_equations(self):
        for s in ["`D = [1000 / Si] · [ (WE + WF) / BFE + WL / BFLL ]` (56)",
                  "| 300 | 4,4 | 3,2 | 2,5 | 1,7 |", "| 3600 | 3,6 | 2,8 | 2,2 | 1,7 |",
                  "**không được vượt quá 150 mm**", "**0,25 mm**", "**nhân với hệ số lắp đặt 1,10**"]:
            self.assertIn(s, self.TEXT)


class Part12ConcreteCulvertIndirectReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_foundation_factor_and_anchorage_rules(self):
        for s in ["`BFE = CA / (CN − x·q)` (57)", "`q = 0,23 · (p / Fe) · (1 + 0,35p · Bc / H)` (58)",
                  "`q = 0,48 · (p / Fe) · (1 + 0,73p · Bc / H)` (59)",
                  "| Ellip đứng | 1,021 | 3 | 0,615 | 0,3 | 0,238 |",
                  "| 750 và lớn hơn | 2,2 | 2,2 |", "**không được nhỏ hơn 25%**",
                  "**Phần 27 \"Cống bê tông\"**"]:
            self.assertIn(s, self.TEXT)


class Part12BoxBTCTReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_box_culvert_equations_and_limits(self):
        for s in ["`Fe = 1 + 0,20 · (H / Bc)` (61)", "`Ft = Cd · Bd² / (H · Bc)` ≤ `Fe` (63)",
                  "| Đất sét bão hòa nước (max) | 0,110 |", "**1,15**", "**1,40**", "**45°**",
                  "**0,002**", "**0,06 mm²/mm**", "**5000 mm**"]:
            self.assertIn(s, self.TEXT)


class Part12PlasticPipeReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-ong-nhua.md").read_text(encoding="utf-8")

    def test_plastic_pipe_equations_and_tables(self):
        for s in ["`TL = PF · (Do / 2)`", "`fcr = 9,24 · (R / Aeff) · √[ B′ · Rw · φs · Ms · (EI / (0,149·R³)) ]` (71)",
                  "`λ = (w / t) · √(εyc / k) ≥ 0,673` (76)", "| 0,287 | 51,708 | 29,301 | 14,478 | 5,688 |",
                  "| 0,496 | 3,3 | 3,8 | 3,5 | 4,5 |", "| ống PVC vách đặc, AASHTO M278 / ASTM F679 | ASTM D1784, 12364C | 3,5 | 2,6 | 41,4 | 3030 | 17,9 | 1090 | 17,2 | 1075 |",
                  "`γB` = **1,5**"]:
            self.assertIn(s, self.TEXT)


class Part12SteelLiningReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-kim-loai.md").read_text(encoding="utf-8")

    def test_liner_equations_and_tables(self):
        for s in ["`WE = g · Cdt · γS · S × 10⁻⁹` (84)", "`Cs = EI / S²` (85)",
                  "| 6,08 | 7,92 | 1932 | 15,63 |", "| 9,53 | 11,68 | 5,84 | 2340 | 14,2 |",
                  "| 7,95 | 16 | - | - | 16 | A 307 | 1679 |", "| Mô đun đàn hồi | 200000 MPa |",
                  "**0,22 đến 0,44**"]:
            self.assertIn(s, self.TEXT)


class Part12BoxWithThreeSlabsReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-btct.md").read_text(encoding="utf-8")

    def test_three_slab_rules(self):
        for s in ["`S / 28` (86)", "`(S + 3000) / 30` (87)", "**200 mm**", "250 mm đối với khẩu độ nhịp lớn hơn", "**450 MPa**",
                  "**90%**", "**lớn hơn 15°**"]:
            self.assertIn(s, self.TEXT)



class Part12AppendixAReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-12-phu-luc-a.md").read_text(encoding="utf-8")

    def test_appendix_tables(self):
        for s in ["| 1,0 | 0,97 | 2,07 | 4,15 |", "| 4,27 | 4,52 | 4,56 | 93,8 |",
                  "| 1,52 | 0,66 | 10,06 | 66,9 |", "| 6,35 | 7,41 | 21,52 | 3430 |",
                  "| 7,11 | 19,1 | 2100 | 2630 | 2830 |", "| Thép (2) | 310 | 228 | 200000 |",
                  "| 1200* | 1182 | 1380 | 10,90 | 29,2 | 8900 |", "| 1220 | 1210 | 1350 | 18,7 | 20,0 | 5540 | 4540 |",
                  "| 1220 | 1200 | 1320 | 6,69 | 9,40 | 1000 | 918 |"]:
            self.assertIn(s, self.TEXT)


class Part13ContinuationReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-13-lan-can-tiep.md").read_text(encoding="utf-8")

    def test_concrete_railing_and_cantilever_equations(self):
        for s in ["`Rw = [2 / (2·Lc − Lt)] · [8·Mb + 8·Mw·H + Mc·Lc² / H]` (6)",
                  "`R = [16·Mp + (N − 1)(N + 1)·Pp·L] / (2·N·L − Lt)` (10)",
                  "`Ȳ = (RR·HR + Rw·Hw) / R̄` (14)", "`T = Rw / (Lc + 2H)` (19)",
                  "`Md = Mcột / (Wb + D)` (20)", "`νc = (0,166 + 0,332 / βc) · √f'c ≤ 0,332·√f'c` (28)",
                  "**1,0**", "**Trường hợp thiết kế 3:**"]:
            self.assertIn(s, self.TEXT)


class Part6GussetReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-ban-tiep-diem.md").read_text(encoding="utf-8")

    def test_gusset_plate_resistances(self):
        for s in ["`Vr = φvy · 0,58 · Fy · Avg · Ω` (pt 353)", "**0,88**", "`Pr = φcg · Pn` (pt 354)",
                  "**30°**", "Điều 7.3"]:
            self.assertIn(s, self.TEXT)


class Part6ColumnsCoreReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-giang-vom-coc.md").read_text(encoding="utf-8")

    def test_arch_table19_and_piles(self):
        for s in ["| Không có sườn tăng cứng dọc | 1,25 |", "| Một sườn tăng cứng dọc | 1,88 |",
                  "| Hai sườn tăng cứng dọc | 2,51 |", "**4,38 N/mm**", "2,06·tg·√(E / Fy)",
                  "**0,50 đến 0,70**", "Điều 7.3.9 Phần 10"]:
            self.assertIn(s, self.TEXT)


class Part6AppendixMapReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-phu-luc.md").read_text(encoding="utf-8")

    def test_appendix_structure_and_limits(self):
        for s in ["Phụ lục A", "Phụ lục B", "Phụ lục C", "Phụ lục D"]:
            self.assertIn(s, self.TEXT)


class Part6AppendixDReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-phu-luc-d.md").read_text(encoding="utf-8")

    def test_table_d1_and_d2_rows(self):
        for s in ["| I | Trên bản bụng |", "| VII | Bản bê tông, trên `Prt` |",
                  "| I | Ở bản bụng |", "| II | Ở bản cánh trên |",
                  "`Fyf = MD1/SNC + MD2/SLT + MAD/SST` (D1)", "`My = MD1 + MD2 + MAD` (D2)",
                  "`Dc = [(−fc) / (|fc| + ft)] · d − tfc ≥ 0` (D3)",
                  "(D22)", "(D23)", "(D24)", "(D8)", "(D12)", "(D16)", "(D17)", "(D18)",
                  "(D19)", "(D20)", "(D21)"]:
            self.assertIn(s, self.TEXT)


class Part6AppendixBReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-phu-luc-b.md").read_text(encoding="utf-8")

    def test_limits_and_equations(self):
        for s in ["485 MPa", "10°", "`D / tw ≤ 150` (B1)", "(B4)", "(B5)", "(B6)", "(B7)",
                  "(B8)", "(B9)", "(B10)", "(B11)", "(B12)", "(B13)", "(B14)", "(B15)",
                  "(B16)", "(B17)", "(B18)", "(B19)", "Hình B1"]:
            self.assertIn(s, self.TEXT)


class Part6AppendixAReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-phu-luc-a.md").read_text(encoding="utf-8")

    def test_limits_and_equations(self):
        for s in ["485 MPa", "20°", "`2·Dc / tw < 5,7·√(E / Fyc)` (A1)", "(A2)", "(A3)", "(A4)",
                  "(A5)", "(A6)", "(A7)", "(A8)", "(A9)", "(A10)", "(A11)", "(A12)", "(A13)",
                  "(A14)", "(A15)", "(A16)", "(A17)", "(A18)", "(A19)", "(A20)", "(A21)",
                  "(A22)", "(A23)", "(A24)", "(A25)", "(A26)", "(A27)", "(A28)", "(A30)",
                  "(A31)", "(A32)", "(A33)", "(A36)"]:
            self.assertIn(s, self.TEXT)
        self.assertNotIn("7,5·√", self.TEXT)


class Part6AppendixCReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-6-phu-luc-c.md").read_text(encoding="utf-8")

    def test_outline_and_figure_list(self):
        for s in ["C2. Các xem xét tổng quan", "C3. Thiết kế kết cấu phần trên",
                  "(6.10.1.1)", "(6.13.6.2)", "Hình C1", "Hình C6", "Hình C8", "Hình C10",
                  "Điều D4.1"]:
            self.assertIn(s, self.TEXT)


class Part1Reference(unittest.TestCase):
    TEXT = read_part("phan-1-")

    def test_equations_and_eta(self):
        for s in ["ηi = 1 / (ηD·ηR·ηI) ≤ 1,0", "ηi = ηD·ηR·ηI ≥ 0,95", "`ηI ≥ 1,05`"]:
            self.assertIn(s, self.TEXT)

    def test_phi_one_for_sls_and_extreme(self):
        self.assertIn("`φ = 1,0`", self.TEXT)


class Part13Reference(unittest.TestCase):
    TEXT = read_part("phan-13-")

    def test_tables_present_with_page(self):
        for t, page in [(1, 13), (2, 18)]:
            self.assertRegex(self.TEXT, rf"Bảng {t}\b.*tr\.\s*{page}")

    def test_table2_locked_to_print(self):
        self.assertIn("| Ft ngang (kN) | **60** | **120** | **240** | **240** | **550** |", self.TEXT)
        self.assertIn("| Fv thẳng đứng hướng xuống (kN) | **20** | **20** | **20** | **80** | **355** |", self.TEXT)

    def test_pedestrian_formula(self):
        self.assertIn("`PLL = 890 + 0,73·L`", self.TEXT)
        self.assertIn("Đề nghị kiểm tra ngẫu nhiên", self.TEXT)


class Part9Reference(unittest.TestCase):
    TEXT = read_part("phan-9-")

    def test_formulas_and_limits(self):
        for s in ["`1750 / √S` (%)", "**≤ 50 %**", "`3840 / √S` (%)", "**≤ 67 %**",
                  "**0,570 mm²/mm**", "**0,380 mm²/mm**", "**≤ 450 mm**", "**≥ 175 mm**"]:
            self.assertIn(s, self.TEXT)

    def test_spot_check_section(self):
        self.assertIn("Đề nghị kiểm tra ngẫu nhiên", self.TEXT)


class Part9ContinuationReference(unittest.TestCase):
    # Điều 7.4.2–7.6 (tr.18–20) — đã soi ảnh 2026-12-01
    TEXT = read_part("phan-9-")

    def test_formulas_and_limits_locked(self):
        for s in ["**55%**", "**90 mm**", "**20 mm**", "**175 mm**",
                  "**1,7 MPa**", "**35 MPa**", "**24 giờ**", "**300 mm**"]:
            self.assertIn(s, self.TEXT)

    def test_section_headings(self):
        for h in ["7.4.3.3", "7.4.3.4", "7.5.2", "7.5.3", "7.6.2"]:
            self.assertIn(h, self.TEXT)

    def test_no_pending_chua_khoa_for_74_76(self):
        self.assertNotIn("ván khuôn 7.4.2–7.4.3, bản đúc sẵn 7.5–7.6", self.TEXT)

    def test_dieu8_locked_to_print(self):
        # Điều 8.2–8.5, tr.21–30 — đã soi ảnh 2026-12-01
        for s in ["**75 mm**", "**40 mm**", "**13 mm**", "**19 mm**", "**25 mm**",
                  "**45 mm**", "**97,5%**", "**0,01%**", "4500 mm",
                  "3000 mm", "6000 mm", "−30 °C", "+50 °C",
                  "**80 %**", "**70 %**", "0,5 mm", "**1,0**"]:
            self.assertIn(s, self.TEXT)
        self.assertIn("f_lss = 1,5·f_0,5 − 0,5·f_1,5", self.TEXT)


class Part10SettlementGroupReference(unittest.TestCase):
    # 7.2.3.1–7.2.3.2 (tr.65–69) — đã soi ảnh 2026-12-01
    TEXT = read_part("phan-10-nen-mong")

    def test_settlement_formulas_locked(self):
        for s in ["`ρ = 30·q·I·√B / N1₆₀` (52)", "`ρ = q·B·I / (24·qc)` (53)",
                  "`I = 1 − 0,125·(D′/B) ≥ 0,5` (54)"]:
            self.assertIn(s, self.TEXT)

    def test_figures_and_clause_refs(self):
        self.assertIn("Hình 15", self.TEXT)
        self.assertIn("Hình 16", self.TEXT)
        self.assertIn("Điều 4.6.2.4", self.TEXT)
        self.assertIn("không áp dụng chiết giảm kích thước", self.TEXT)


class Part10PileMicroReference(unittest.TestCase):
    # Điều 9 cọc siêu nhỏ (tr.116–127) — đã soi ảnh 2026-12-01
    TEXT = read_part("phan-10-nen-mong")

    def test_formulas_locked(self):
        for s in ["`RR = φ·Rn = φqp·Rp + φqs·Rs` (103)", "`Rs = π·db·αb·Lb` (106)",
                  "`Pt = φ[π·db·αb·Lp]` (116)", "`Pu = Q − Pt` (117)"]:
            self.assertIn(s, self.TEXT)

    def test_limits_and_table_locked(self):
        for s in ["**750 mm**", "**3,0 lần**", "**3000 mm**", "**0,29–1,00 MPa**",
                  "**15–25 phút**", "| Cuội sỏi (lẫn cát) (chặt vừa đến rất chặt) | 0,096–0,263 |",
                  "**5 %**"]:
            self.assertIn(s, self.TEXT)

    def test_missing_table_13_14_flagged(self):
        self.assertIn("Bản in không có bảng số 13/14 nào trong Điều 9", self.TEXT)


class Part10AppendixCReference(unittest.TestCase):
    # Phụ lục C RMR (tr.149–151) — đã soi ảnh 2026-12-01
    TEXT = read_part("phan-10-nen-mong")

    def test_rmr_tables_locked(self):
        self.assertIn("| 2. Trị số RQD của mẫu khoan | 90–100 % / 75–90 % / 50–75 % / 25–50 % / <25 % | 20 / 17 / 13 / 8 / 3 |", self.TEXT)
        self.assertIn("| Công trình hầm | 0 | −2 | −5 | −10 | −12 |", self.TEXT)
        self.assertIn("| Lực dính của khối đá (MPa) | >0,4 | 0,3–0,4 | 0,2–0,3 | 0,1–0,2 | <0,1 |", self.TEXT)

    def test_mismatch_flagged(self):
        self.assertIn("Đá mềm", self.TEXT)
        self.assertIn("Đá rất mềm yếu", self.TEXT)


class Part10AppendixAReference(unittest.TestCase):
    # Phụ lục A tham khảo (tr.128–139) — đã soi ảnh 2026-12-01
    TEXT = read_part("phan-10-nen-mong")

    def test_formula_and_limits(self):
        self.assertIn("`(Th)av / σ′o = 0,65·rd·(amax/g)·(σo/σ′o)`", self.TEXT)
        for s in ["**0,1 g**", "**9 cầu**", "**26 cầu**", "**1,5**", "**10 %**", "**50 %**", "**4d đến 6d**", "**5d**"]:
            self.assertIn(s, self.TEXT)

    def test_reference_only_flag(self):
        self.assertIn("mang tính **tham khảo**", self.TEXT)


class Part10Batch2Reference(unittest.TestCase):
    TEXT = read_part("phan-10-")

    def test_tables_present_with_page(self):
        for t, page in [(13, 42), (14, 49), (17, 52), (18, 53), (19, 53),
                        (20, 53), (21, 70)]:
            self.assertRegex(self.TEXT, rf"Bảng {t}\b.*tr\.\s*{page}")

    def test_table17_rows_locked_to_print(self):
        # Bảng 17, tr.52 — đã soi ảnh trang 2026-12-01
        for row in ["| 0 | 5,14 | 1,0 | 0,0 | 23 | 18,1 | 8,7 | 8,2 |",
                    "| 7 | 7,2 | 1,9 | 0,7 | 30 | 30,1 | 18,4 | 22,4 |",
                    "| 22 | 16,9 | 7,8 | 7,1 | 45 | 133,9 | 134,9 | 271,8 |"]:
            self.assertIn(row, self.TEXT)

    def test_table21_pm(self):
        self.assertIn("| 3B | **0,8** | **0,4** | **0,3** |", self.TEXT)
        self.assertIn("| 5B | **1,0** | **0,85** | **0,7** |", self.TEXT)

    def test_no_tables_15_16_noted(self):
        self.assertIn("không có Bảng 15 và Bảng 16", self.TEXT)


class Part14Reference(unittest.TestCase):
    TEXT = read_part("phan-14-")

    def test_all_tables_present_with_page(self):
        for t, page in [(1, 14), (2, 25), (3, 26), (4, 32), (5, 39), (6, 40),
                        (7, 55), (8, 60)]:
            self.assertRegex(self.TEXT, rf"Bảng {t}\b.*tr\.\s*{page}")

    def test_table6_friction_locked_to_print(self):
        # Bảng 6, tr.40 — đã soi ảnh trang 2026-12-01
        for row in ["| Có lúm lõm được bôi trơn | 20 | **0,04** | **0,030** | **0,025** | **0,020** |",
                    "| Có chất độn | 20 | **0,24** | **0,170** | **0,090** | **0,060** |",
                    "| Vải dệt | 20 | **0,08** | **0,070** | **0,060** | **0,045** |"]:
            self.assertIn(row, self.TEXT)

    def test_key_formulas(self):
        for s in ["hr ≥ 3,33·Dp·θu", "`hrt ≥ 2·ΔS`", "≤ 5,0", "Dr = 0,375",
                  "Si²/n < 22", "**0,005 rad**"]:
            self.assertIn(s, self.TEXT)

    def test_misprints_and_spot_check_sections(self):
        self.assertIn("lỗi in", self.TEXT)
        self.assertIn("(L − W)", self.TEXT)
        self.assertIn("Đề nghị kiểm tra ngẫu nhiên", self.TEXT)


class Part3OtherLoadsReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-3-tinh-tai-nuoc-va-va.md").read_text(encoding="utf-8")

    def test_density_table_values(self):
        self.assertIn("| Thép | 7850 |", self.TEXT)
        self.assertIn("| Nước mặn | 1025 |", self.TEXT)
        self.assertIn("2240 + 2,29·f'c", self.TEXT)
        self.assertIn("0,30 kg/mm", self.TEXT)

    def test_vehicle_impact_values(self):
        self.assertIn("1370 mm", self.TEXT)
        self.assertIn("1070 mm", self.TEXT)
        self.assertIn("9000 mm", self.TEXT)
        self.assertIn("15000 mm", self.TEXT)
        self.assertIn("1 800 000 N", self.TEXT)
        self.assertIn("1200 mm", self.TEXT)

    def test_water_formulas_and_tables(self):
        self.assertIn("p = 5,14 × 10⁻⁴ · C_D · V²", self.TEXT)
        self.assertIn("p = 5,14 × 10⁻⁴ · C_L · V²", self.TEXT)
        self.assertIn("| Trụ đầu vuông | 1,4 |", self.TEXT)
        self.assertIn("| 10° | 0,7 |", self.TEXT)
        self.assertIn("| ≥ 30° | 1,0 |", self.TEXT)

    def test_open_warning_present(self):
        self.assertIn("⚠", self.TEXT)
        self.assertIn("không ghi đơn vị của V", self.TEXT)


class Part3WindReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-3-gio.md").read_text(encoding="utf-8")

    def test_wind_speed_and_tables(self):
        self.assertIn("V = V_B · S", self.TEXT)
        self.assertIn("| III | 53 |", self.TEXT)
        self.assertIn("| 50 | 1,21 | 1,16 | 1,01 |", self.TEXT)
        self.assertIn("0,85", self.TEXT)

    def test_wind_pressure_formulas(self):
        self.assertIn("P_D = 0,0006 · V² · A_t · C_d ≥ 1,8 · A_t", self.TEXT)
        self.assertIn("P_v = 0,00045 · V² · A_v", self.TEXT)
        self.assertIn("| 45 | 0,96 | 0,47 |", self.TEXT)
        self.assertIn("1,46 N/mm", self.TEXT)

    def test_aero_and_open_warning(self):
        self.assertIn("vượt 30", self.TEXT)
        self.assertIn("1,2 lần", self.TEXT)
        self.assertIn("⚠", self.TEXT)


class Part3LoadingRulesReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-3-van-dung-tai-trong.md").read_text(encoding="utf-8")

    def test_buried_distribution_formulas(self):
        self.assertIn("A_LL = l_w · w_w", self.TEXT)
        self.assertIn("H_int-t = (s_w − w_i − 0,06·D_i) / LLDF", self.TEXT)
        self.assertIn("P_L = P · (1 + IM/100) · m / A_LL", self.TEXT)
        self.assertIn("| Tất cả loại cống khác và kết cấu vùi trong đất | 1,15 |", self.TEXT)

    def test_fatigue_and_pedestrian_values(self):
        self.assertIn("ADTT_SL = p · ADTT", self.TEXT)
        self.assertIn("| ≥ 3 | 0,80 |", self.TEXT)
        self.assertIn("9000 mm", self.TEXT)
        self.assertIn("3×10⁻³ MPa", self.TEXT)
        self.assertIn("4×10⁻³ MPa", self.TEXT)
        self.assertIn("14,6 N/mm", self.TEXT)

    def test_open_warnings_present(self):
        self.assertIn("LLDF(H)", self.TEXT)
        self.assertIn("⚠", self.TEXT)


class Part3SeismicReference(unittest.TestCase):
    TEXT = (REFERENCE_DIR / "phan-3-dong-dat.md").read_text(encoding="utf-8")

    def test_seismic_zones_and_soil_factors(self):
        self.assertIn("| 0,19 < A < 0,29 | 3 | 7,5 < Cấp ≤ 8 |", self.TEXT)
        self.assertIn("| S | 1,0 | 1,2 | 1,5 | 2,0 |", self.TEXT)
        self.assertIn("60 000 mm", self.TEXT)
        self.assertIn("12 000 mm", self.TEXT)

    def test_response_coefficient_formulas(self):
        self.assertIn("C_sm = 1,2 · A · S / T_m^(2/3)  ≤ 2,5 · A", self.TEXT)
        self.assertIn("C_sm = A · (0,8 + 4,0 · T_m)", self.TEXT)
        self.assertIn("C_sm = 3 · A · S / T_m^(4/3)", self.TEXT)
        self.assertIn("2,0·A", self.TEXT)

    def test_r_factors_and_combination(self):
        self.assertIn("| Cột đơn | 1,5 | 2,0 | 3,0 |", self.TEXT)
        self.assertIn("| Bệ nhóm cột | 1,5 | 3,5 | 5,0 |", self.TEXT)
        self.assertIn("| Kết cấu nhịp với mố | 0,8 |", self.TEXT)
        self.assertIn("100%", self.TEXT)
        self.assertIn("30%", self.TEXT)
        self.assertIn("⚠", self.TEXT)


if __name__ == "__main__":
    unittest.main()
