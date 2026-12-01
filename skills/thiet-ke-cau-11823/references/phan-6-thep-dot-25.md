# Phần 6 — Kết cấu thép, đợt 25 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 25 khóa: Điều 11.8.1 (mô men âm, tổng quát pt 229–230), Điều 11.8.2.1–11.8.2.2 (bản cánh hộp chịu nén không có sườn tăng cứng dọc, pt 231–243), Điều 11.8.2.3 (có sườn tăng cứng dọc, phần đầu pt 244–245).
> Đợt 1–24: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-24.md`.
> CHƯA khóa: Điều 11.8.2.3 phần sau pt 245 (tr.149–150), Điều 11.8.3 (sức kháng bản cánh chịu kéo, tr.150), Điều 11.9–11.11, Điều 12–14, Điều 6.1 (mỏi).
> Đã soi ảnh: chưa soi ảnh đợt này. Tất cả pt chép từ text trích PDF. Cần soi lại tr.146–149 trước khi dùng cho hồ sơ.

## A. Tổng quát — Điều 11.8.1 (tr.146)

A.1 Bản cánh hộp chịu nén, TTGH cường độ, pt (229):

`fbu ≤ φf·Fnc` (pt 229)

Trong đó: fbu ứng suất dọc bản cánh do tải trọng tính toán, không tính hiệu ứng vênh (MPa). Fnc sức kháng uốn danh định của bản cánh theo Điều 11.8.2 (MPa).

A.2 Bản cánh hộp liên tục chịu kéo, pt (230):

`fbu ≤ φf·Fnt` (pt 230)

Trong đó: Fnt sức kháng uốn danh định của bản cánh theo Điều 11.8.3 (MPa).

## B. Sức kháng uốn của bản cánh hộp chịu nén — Điều 11.8.2 (tr.146–148)

B.1 Tổng quát — Điều 11.8.2.1: sức kháng uốn danh định của bản cánh hộp chịu nén không có sườn tăng cứng dọc theo Điều 11.8.2.2. Có sườn tăng cứng dọc theo Điều 11.8.2.3.

B.2 Bản cánh mặt hộp không có sườn tăng cứng — Điều 11.8.2.2 (tr.146–148). Sức kháng uốn danh định Fnc, pt (231), dạng `Fnc = Fcb + (Fcv...)`. Chưa khóa dạng đầy đủ của pt (231) vì text trích không rõ. Biến và quan hệ:

- Fcb: sức kháng ổn định nén danh định của bản cánh mặt hộp chỉ chịu nén. Xác định như sau:

  - Nếu `λf ≤ λp`: `Fcb = Rb·Rh·Fyc·Δ` (pt 232).

  - Nếu `λp < λf ≤ λr`: pt (233). Chưa khóa, text trích không đủ rõ. Xem mục D.

  - Nếu `λf > λr`: `Fcb = 0,9·E·k / λf²` (pt 234, dạng đọc từ text, chưa soi ảnh). Xem mục D về Rb.

- Fcv: sức kháng ổn định cắt của bản cánh mặt hộp chỉ chịu cắt:
  - Nếu `λf ≤ 1,12·√(E·ks / Fyc)`: `Fcv = 0,58·Fyc` (pt 235).
  - Nếu `1,12·√(E·ks / Fyc) < λf ≤ 1,40·√(E·ks / Fyc)`: `Fcv = 0,65·Fyc·√(ks·E / λf)` (pt 236, đọc từ text, chưa soi ảnh).
  - Nếu `λf > 1,40·√(E·ks / Fyc)`: `Fcv = 0,9·ks·E / λf²` (pt 237).

- λf: tỷ số độ mảnh bản cánh chịu nén, `λf = bfc / tfc` (pt 238).
- λp: `λp = 0,57·√(E / Fyc)` (pt 239).
- λr: `λr = 0,95·√(E / Fyr)` (pt 240, dạng đọc từ text). Xem mục D về k.
- Δ: `Δ = √(1 − 3·(fv / Fyc)²)` (pt 241) — text ghi `1 − (fv/Fyc)²·3`. Chưa soi ảnh.
- fv: ứng suất cắt do xoắn St. Venant trong bản cánh mặt hộp, `fv = T / (2·Ao·tf)` (pt 242).
- Fyr: giá trị nhỏ hơn giữa ứng suất nén trong bản cánh khi bắt đầu chảy danh định, có xét ứng suất dư và cường độ chảy bản bụng (pt 243). Dạng đầy đủ chưa khóa. Xem mục D.
- k: hệ số ổn định oằn của tấm với ứng suất pháp phân bố đều, `k = 4,0`.
- ks: hệ số ổn định oằn của tấm với ứng suất cắt, `ks = 5,34`.
- Rb, Rh theo Điều 10.1.10.

Ghi chú: các pt 233, 236, 240, 243 trong text trích không đủ rõ để khóa. Phải soi ảnh tr.147–148 trước khi dùng.

B.3 Bản cánh mặt hộp có sườn tăng cứng dọc — Điều 11.8.2.3 (tr.148–149):

- Sức kháng uốn danh định của bản cánh mặt hộp chịu nén có sườn tăng cứng dọc tính như Điều 11.8.2.2, với các thay thế:
  - `w` thay cho `bfc` (w là chiều rộng mặt hộp giữa hai thành hộp).
  - Hệ số ổn định của tấm chịu ứng suất pháp phân bố đều, k:
    - Nếu n = 1: pt (244), chép từ text, chưa khóa đầy đủ. Xem mục D.
    - Nếu n = 2: pt (245), chép từ text, chưa khóa đầy đủ. Xem mục D.
    - Điều kiện: `1,0 ≤ k ≤ 4,0`.
  - Hệ số ổn định của tấm chịu ứng suất cắt ks: chưa khóa đầy đủ. Xem mục D.

Trong đó: n số sườn tăng cứng dọc; Is mô men quán tính của sườn tăng cứng dọc. Chưa khóa đầy đủ.

## C. Chưa khóa đợt này

- pt (231), (233), (236), (240), (241) đã đọc text nhưng chưa soi ảnh.
- pt (243) và dạng đầy đủ của Fyr.
- Điều 11.8.2.3 phần còn lại (tr.149–150) và pt tiếp theo.
- Điều 11.8.3 (sức kháng bản cánh chịu kéo, tr.150).
- Điều 11.9 (cắt), 11.10 (neo), 11.11 (sườn).
- Điều 12–14 và Điều 6.1 (mỏi).

## D. Lỗi in và điểm cần lưu ý

- **Pt (234) và (237):** chép từ text. Ký hiệu k trong pt 234 (`0,9·E·k / λf²`) và trong pt 240 (`0,95·√(E·k / Fyr)`) không khớp với định nghĩa k = 4,0 cho bản chịu nén đều. Chưa rõ. Cần soi ảnh tr.147.
- **Pt (240) (tr.148):** text ghi λr = 0,95√(E/Fyr) không có k. Tiêu đề bản in có k. Chưa rõ. Cần soi ảnh.
- **Pt (243):** dạng Fyr có điều kiện "≤ 0,3 Fyc" trong text. Chưa rõ. Cần soi ảnh.
- **Pt (244)–(245) (tr.148–149):** chưa soi ảnh. Điều kiện 1,0 ≤ k ≤ 4,0 chép từ text.
- **Đoạn "Trong đó" tr.148:** liệt kê φf, φv, bfc, Ao, Rb, Rh, T; ký hiệu fc được dùng cho bản cánh chịu nén trong pt (238). Ghi nguyên văn.

## E. Chưa khóa (đợt sau)

- Điều 11.8.2.3 (pt 244–245 đầy đủ, tr.148–149) và Điều 11.8.3 (tr.150).
- Điều 11.9–11.11, Điều 12–14, Điều 6.1 (mỏi).
