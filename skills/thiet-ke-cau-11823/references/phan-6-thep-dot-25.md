# Phần 6 — Kết cấu thép, đợt 25 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 25 khóa: Điều 11.8.1 (mô men âm, pt 229–230), Điều 11.8.2.1–11.8.2.3 (bản cánh hộp chịu nén, pt 231–245). Đã soi ảnh tr.146–149 (viết lại đợt này, thay bản chép từ text cũ).
> Đợt 1–24: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-24.md`.
> CHƯA khóa: Điều 11.8.3 (tr.150, pt 247 đã có ở đợt 26), Điều 11.9–11.11 (đợt 26), Điều 12–14 (đợt 27–45), Điều 6.1 (mỏi).
> Lưu ý: các chỗ đánh dấu ⚠ là nghi lỗi in, cần đối chiếu với nguồn khác trước khi dùng.

## A. Tổng quát — Điều 11.8.1 (tr.146)

A.1 Bản cánh hộp chịu nén, TTGH cường độ, pt (229):

`fbu ≤ φf·Fnc` (229)

Trong đó: `fbu` ứng suất dọc bản cánh do tải trọng tính toán gây ra tại mặt cắt đang xét, không tính đến hiệu ứng của ứng suất vênh (MPa). `Fnc` sức kháng uốn danh định của bản cánh xác định theo Điều 11.8.2 (MPa). `φf` hệ số sức kháng uốn theo Điều 5.4.2.

A.2 Bản cánh hộp liên tục chịu kéo, pt (230):

`fbu ≤ φf·Fnt` (230)

Trong đó: `Fnt` sức kháng uốn danh định của bản cánh xác định theo Điều 11.8.3 (MPa).

## B. Sức kháng uốn của bản cánh hộp chịu nén — Điều 11.8.2 (tr.146–149)

B.1 Tổng quát — Điều 11.8.2.1 (tr.146): sức kháng uốn danh định của bản cánh hộp chịu nén không có sườn tăng cứng dọc xác định theo Điều 11.8.2.2. Với bản cánh có sườn tăng cứng dọc, xác định theo Điều 11.8.2.3.

B.2 Bản cánh mặt hộp không có sườn tăng cứng — Điều 11.8.2.2 (tr.146–148). Sức kháng uốn danh định:

`Fnc = Fcb · √(1 − (fv / (φv·Fcv))²)` (231)

Trong đó:
- `Fcb` sức kháng ổn định nén danh định của bản cánh mặt hộp chỉ chịu nén, xác định như sau:
  - Nếu `λf ≤ λp`: `Fcb = Rb·Rh·Fyc·Δ` (232).
  - Nếu `λp < λf ≤ λr` (ghi theo ảnh tr.147 là "λf ≤ λp < λr", ⚠ điều kiện này có thể in nhầm, đối chiếu trước khi dùng):

    `Fcb = Rb·Rh·Fyc·[Δ − (Δ − (Δ − 0,3)/Rh)·((λf − λp) / (λr − λp))]` (233)

  - Nếu `λf > λr`: `Fcb = 0,9·E·Rb·k / λf²` (234).
- `Fcv` sức kháng ổn định cắt của bản cánh mặt hộp chỉ chịu cắt, xác định như sau:
  - Nếu `λf ≤ 1,12·√(E·ks / Fyc)`: `Fcv = 0,58·Fyc` (235).
  - Nếu `1,12·√(E·ks / Fyc) < λf ≤ 1,40·√(E·ks / Fyc)`: `Fcv = 0,65·√(Fyc·E·ks) / λf` (236).
  - Nếu `λf > 1,40·√(E·ks / Fyc)`: `Fcv = 0,9·E·ks / λf²` (237).
- `λf = bfc / tfc` (238), tỷ số độ mảnh bản cánh chịu nén.
- `λp = 0,57·√(E·k / (Fyc·Δ))` (239).
- `λr = 0,95·√(E·k / Fyr)` (240).
- `Δ = √(1 − 3·(fv / Fyc)²)` (241).
- `fv = T / (2·A0·tfc)` (242), ứng suất cắt do xoắn St. Venant trong bản cánh mặt hộp do tải trọng tính toán của mặt cắt đang xét (MPa).
- `Fyr` giá trị nhỏ hơn giữa ứng suất nén trong bản cánh khi bắt đầu chảy danh định, xét đến hiệu ứng của ứng suất dư, và cường độ chảy nhỏ nhất quy định của bản bụng (MPa). Bản in ghi công thức `(Δ − 0,3)·Fyc ≤ Fyw` (243) ở dạng điều kiện giới hạn. ⚠ Đối chiếu trước khi dùng.
- `k` = 4,0 (hệ số ổn định oằn của tấm với ứng suất pháp phân bố đều).
- `ks` = 5,34 (hệ số ổn định oằn của tấm với ứng suất cắt).
- `bfc` bề rộng bản cánh hộp chịu nén giữa hai bản bụng (mm).
- `A0` diện tích bao trong lòng hộp (mm²).
- `Rb` hệ số phân tán tải trọng bản bụng theo Điều 10.1.10.2.
- `Rh` hệ số lai theo Điều 10.1.10.1.
- `T` nội lực xoắn do tải trọng tính toán (N·mm).
- `φf`, `φv` hệ số sức kháng theo Điều 5.4.2.

B.3 Bản cánh mặt hộp có sườn tăng cứng dọc — Điều 11.8.2.3 (tr.148–149): sức kháng uốn danh định của bản cánh mặt hộp chịu nén có sườn tăng cứng dọc tính như Điều 11.8.2.2, với các thay thế sau:

- `w` thay cho `bfc`, với `w` là chiều rộng mặt hộp giữa hai thành hộp (mm).
- Hệ số ổn định của tấm chịu ứng suất pháp phân bố đều, `k`:
  - Nếu `n = 1`: `k = (8·Is / (w·t³fc))^(1/3)` (244), đã soi ảnh tr.149.
  - Nếu `n = 2`: `k = (0,894·Is / (w·t³fc))^(1/3)` (245), đã soi ảnh tr.149.
  - Điều kiện: `1,0 ≤ k ≤ 4,0`.
- Hệ số ổn định của tấm chịu ứng suất cắt `ks`: xem pt (246) trong đợt 26, `ks = [5,34 + 2,84·(Is / (w·t³fc))^(1/3)] / (n + 1)² ≤ 5,34`.

Trong đó:
- `n` số sườn tăng cứng dọc cách đều.
- `Is` mô men quán tính của một sườn tăng cứng dọc lấy với trục song song bản cánh và đi qua chân sườn tăng cứng (mm⁴).

## C. Lỗi in và điểm cần lưu ý

- **Tr.147, pt (233):** điều kiện ghi "λf ≤ λp < λr" trong bản in, không khớp với nhánh (232) "λf ≤ λp". Ghi nguyên văn, ⚠ đối chiếu.
- **Tr.148, pt (243):** Fyr trong bản in là giá trị nhỏ hơn giữa các đại lượng, công thức chỉ ghi dưới dạng điều kiện. ⚠ Đối chiếu.
- **Tr.148 và 149:** ký hiệu `k` trong pt (234), (239), (240) và `k = 4,0` của bản chịu nén đều là cùng một đại lượng theo bản in. Ghi nguyên văn.
- **Tr.146 (pt 229–230):** ký hiệu `φf` và `Fnc`, `Fnt` khớp với tiêu đề mục A.
