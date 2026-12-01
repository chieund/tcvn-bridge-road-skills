# Phần 6 — Kết cấu thép, đợt 31 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 31 khóa (đã soi ảnh tr.162–165 cho pt 300–312): Điều 12.2.2.7 phần cuối (thanh chữ nhật, tr.162), Điều 12.2.3.1 (thép hình bọc bê tông, pt 300–302, tr.162–163), Điều 12.2.3.2 (ống nhồi bê tông trong lòng, pt 303–304, tr.163), Điều 12.2.3.3 phần giới thiệu (PSDM, tr.163–164).
> Đợt 1–30: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-30.md`.
> CHƯA khóa: pt 305–312 (PSDM, tr.164–165), Điều 12.2.3.3 phần SCM và đường cong tương tác (tr.165), Điều 12.3 (cắt cấu kiện liên hợp, tr.166), Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
> Lưu ý: pt 300–312 đã soi ảnh (xem mục B.2, C, D.3 đã sửa). Trước đây ngưỡng pt 303–304 bị ghi sai (`0,2·E/Fy`), đã sửa theo ảnh tr.163.

## A. Thanh chữ nhật — phần cuối Điều 12.2.2.7 (tr.162)

- Sức kháng uốn danh định theo oằn xoắn ngang của thanh chữ nhật uốn quanh trục chính: pt (298) và (299) đã chép ở đợt 30.
- Đại lượng `Fcr = Cb·E·… / (Lb·d / t²)²` (tr.162). Pt đầy đủ chưa khóa.
- Cb: hệ số điều chỉnh gradient mô men theo Điều A3.3 Phụ lục A.
- Sx: mô men tĩnh mặt cắt quanh trục chính (mm³).
- Thanh chữ nhật chịu uốn quanh trục phụ của nó, và thanh tròn đặc: không cần xét oằn xoắn ngang.

## B. Thép hình bọc bê tông — Điều 12.2.3.1 (tr.162–163)

Áp dụng cho cấu kiện thép hình bọc bê tông thỏa Điều 9.5.2.3.

B.1 Uốn không nén. Sức kháng uốn danh định lấy giá trị nhỏ hơn của:

- `Mn = Mps` (pt 300), hoặc
- `Mn = Myc` (pt 301).

B.2 Uốn kết hợp nén. Sức kháng uốn danh định:

- Nếu `Pu / (φc·Pn) ≥ 0,3`, đã soi ảnh tr.162:

  `Mn = Z·Fy + (d − 2c)·Ar·Fyr / 3 + (d/2 − Aw·Fy / (1,7·f'c·b))·Aw·Fy` (302)

  ⚠ Trong bản in, vế điều kiện ghi "φc Pn" trong phân số, và câu nội suy ghi "f'c Pn" tại `(Pu/ f'c Pn)`. Ký hiệu `f'c` và `φc` lẫn nhau trong câu nội suy, cần đối chiếu.

- Nếu `0 < Pu / (φc·Pn) < 0,3`: nội suy tuyến tính giữa Mn theo pt 300/301 (khi Pu = 0) và Mn theo pt 302 (khi `Pu / (φc·Pn) ≥ 0,3`).

Ký hiệu chung:
- Pu: lực nén dọc trục do tải trọng tính toán (N).
- Pn: sức kháng nén danh định theo Điều 9.5.1 (N).
- φc: hệ số sức kháng nén theo Điều 5.4.2.
- Mps: mô men dẻo của mặt cắt thép (N·mm).
- Myc: mô men chảy của mặt cắt liên hợp theo Điều D2 Phụ lục D (N·mm).
- Z: mô đun mặt cắt dẻo của mặt cắt thép theo trục uốn (mm³).
- Aw: diện tích bản bụng của mặt cắt thép (mm²).
- f'c: cường độ nén nhỏ nhất 28 ngày của bê tông (MPa).
- Ar: diện tích cốt thép dọc (mm²).
- c: khoảng cách từ tim của cốt thép dọc tới bề mặt gần nhất của bộ phận trong mặt phẳng uốn (mm).
- d: chiều cao của cấu kiện trong mặt phẳng uốn (mm).
- b: chiều rộng của cấu kiện thẳng góc với mặt phẳng uốn (mm).
- Fyr: cường độ chảy nhỏ nhất quy định của cốt thép dọc (MPa).

## C. Ống thép nhồi bê tông trong lòng — Điều 12.2.3.2 (tr.163)

Áp dụng cho ống thép nhồi bê tông thỏa Điều 9.5.2:

- Nếu `D / t < 2,0·√(E / Fy)`: `Mn = Mps` (303), đã soi ảnh tr.163.
- Nếu `2,0·√(E / Fy) < D / t ≤ 8,8·√(E / Fy)`: `Mn = Myc` (304), đã soi ảnh tr.163.

Ghi chú: các ngưỡng trên đã khớp với ảnh. Bản ghi cũ ghi `0,2·E/Fy` và `8,8·E/Fy` đã được thay.

## D. Ống thép nhồi bê tông liên hợp — Điều 12.2.3.3 (tr.163–165)

D.1 Đường cong tương tác P–M theo vật liệu của ống thép tròn nhồi bê tông liên hợp thỏa Điều 9.6.2 phải tính theo:
- Phương pháp phân bố ứng suất đàn hồi (PSDM), hoặc
- Phương pháp tương thích ứng biến (SCM).

Điều này chi tiết tính theo PSDM.

D.2 PSDM: khai thác toàn bộ cường độ chảy của thép khi chịu nén và chịu kéo. Tải dọc trục P và mô men uốn M cân bằng với trạng thái ứng suất tại một vị trí trục trung hòa; mỗi vị trí trục trung hòa cho một điểm của đường cong tương tác P–M theo vật liệu. Hình 3 (tr.164) minh họa đường cong tương tác theo vật liệu. Hình 4 (tr.164) minh họa mô hình nguyên lý tính theo PSDM.

D.3 Pt (305)–(312), đã soi ảnh tr.164–165. Các pt này xác định sức kháng theo nghiệm đóng cho ống không có hoặc có một hàng cốt thép theo vành tròn:

- Pt (305), lực nén danh định `Pn`:

  `Pn = Fyst·t·rm·[(π − 2θs) − (π + 2θs)] + tb·rb·[Fyb·(π − 2θb) − (Fyb − 0,95·f'c)·(π + 2θb)] + (0,95·f'c / 2)·[(π − 2θs)·ri² − 2·y·c]` (305)

- Pt (306), mô men danh định `Mn`:

  `Mn = 0,95·f'c·[ri² − y² − c²/3] + 4·Fyst·t·c·(rm² / ri) + 4·Fyb·tb·cb·rb` (306)

  ⚠ Ảnh ghi "4Fyst·t·c·(rm²/ri)" với "c" đứng sau "t". Đây là cách viết của bản in. Cần đối chiếu với định nghĩa biến trước khi dùng.

- Pt (307)–(312), đã soi ảnh tr.165:
  - `rm = r − t/2` (307)
  - `θs = sin⁻¹(y / rm)` (308)
  - `θb = sin⁻¹(y / rb)` (309)
  - `c = ri·cos θs` (310)
  - `cb = rb·cos θb` (311)
  - `tb = n·Ab / (2π·rb)` (312)

  Biến: `Ab` diện tích mặt cắt ngang của một thanh cốt thép (mm²); `n` số thanh cốt thép bố trí theo khoảng cách đều (Hình 4); `c` một nửa chiều dài dây cung theo một trạng thái ứng suất (mm); `cb` một nửa chiều dài dây cung của một ống thép giả tưởng mô hình hóa các cốt thép trong lòng ống (mm); `Fyb` cường độ chảy tối thiểu của cốt thép bố trí trong lòng ống, nếu có (MPa); `Fyst` cường độ chảy tối thiểu của ống thép (MPa); `f'c` cường độ chịu nén tối thiểu ở tuổi 28 ngày của bê tông (MPa).

D.4 Đường cong tương tác này không xét đến oằn, mô men thứ cấp, hoặc hiệu ứng P–δ.

## E. Lỗi in và điểm cần lưu ý

- **Pt (302) (tr.162):** đã soi ảnh (xem B.2).
- **Pt (303)–(304) (tr.163):** đã soi ảnh, ngưỡng đã sửa thành `2,0√(E/Fy)` và `8,8√(E/Fy)`.
- **Pt (305)–(312) (tr.164–165):** đã soi ảnh. Pt 306 có ⚠ về thứ tự thừa số `c`.
- **Mục D.2 (tr.164):** "Phương pháp phân bố ứng suất đàn hồi (PSDM) khai thác toàn bộ cường độ chảy" — ghi nguyên văn.

## F. Chưa khóa (đợt sau)

- Phần SCM của Điều 12.2.3.3 (tr.163): bản in chỉ nêu tên phương pháp, không có công thức riêng.
- Điều 12.3 (cắt cấu kiện liên hợp, tr.166).
- Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
