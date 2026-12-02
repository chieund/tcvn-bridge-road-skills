# Phần 6 — Hệ số C và k cắt, khoang đầu dầm (Điều 10.9.3.2–10.10.1.2) (đợt 19, TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 19 khóa: Điều 10.9.3.2 (hệ số C, pt 151–155, hệ số ổn định cắt k), Điều 10.9.3.3 (khoang biên đầu dầm, pt 156–157), Điều 10.10.1 (tổng quát neo chống cắt, các kiểu neo), Điều 10.10.1.2 (bước neo, pt 158).
> Đợt 1–18: `phan-6-thep-01-vat-lieu-chot-phi.md` … `phan-6-thep-18-ban-bung-cat-truong-hop.md`.
> Phần tiếp theo: Điều 10.10.1.3–10.10.4.3 ở `phan-6-thep-20-neo-chong-cat.md`. Các Điều khác: xem bản đồ Phần 6 ở mục F.
> Đã soi ảnh: tr.121 (pt 151–157), tr.122 (pt 158), tr.123 (pt 159–162). Khớp với bản ghi, trừ chỗ pt 155 đã sửa.

## A. Hệ số C và ổn định cắt — Điều 10.9.3.2 (tr.121). Đã soi ảnh.

A.1 Tỷ số C, tỷ số của sức kháng ổn định chịu cắt với cường độ cắt chảy:

- Nếu `D / tw < 1,12·√(E·k / Fyw)`: `C = 1,0` (pt 151).
- Nếu `1,12·√(E·k / Fyw) ≤ D / tw < 1,40·√(E·k / Fyw)`: `C = [1,12 / (D / tw)]·√(E·k / Fyw)` (pt 152).
- Nếu `D / tw > 1,40·√(E·k / Fyw)`: `C = [1,57 / (D / tw)²]·√(E·k / Fyw)` (pt 153).

  ⚠ Ghi chú pt 153: soi lại ảnh tr.121 ngày 2026-12-02, bản in có căn bậc hai bao Ek/Fyw. Dạng in làm C nhảy bậc tại D/tw = 1,40√(Ek/Fyw) (pt 152 cho 1,12/1,40 = 0,80; pt 153 in cho 0,80/√(Ek/Fyw), cỡ 0,015). Dạng liên tục là `C = [1,57/(D/tw)²]·(E·k/Fyw)` (không căn, như AASHTO 6.10.9.3.2-6). Lệnh `steel-shear` dùng dạng không căn và in kèm trị theo bản in. Xem `LOI-IN.md`.

A.2 Hệ số ổn định chịu cắt k, pt (154):

`k = 5 + 5 / (d0 / D)²` (pt 154)

A.3 Trường hợp khác (không thỏa điều kiện trên), sức kháng cắt danh định lấy theo pt (155):

`Vn = Vp · [ C + 0,87·(1 − C) / (√(1 + (d0 / D)²) + d0 / D) ]` (pt 155)

Ghi chú: đã soi ảnh tr.121. Căn chỉ bao `1 + (d0/D)²`, còn `d0/D` nằm ngoài căn ở mẫu số. Bản ghi cũ đặt `d0/D` trong căn và đã được sửa.

## B. Khoang biên của bản bụng (khoang đầu dầm) — Điều 10.9.3.3 (tr.121). Đã soi ảnh.

Sức kháng cắt danh định của khoang bản bụng biên:

`Vn = Vcr = C·Vp` (pt 156)

`Vp = 0,58·Fyw·D·tw` (pt 157)

Trong đó:
- C: tỷ số của sức kháng ổn định oằn chịu cắt với cường độ cắt chảy, theo pt 151, 152 hoặc 153 khi thích hợp.
- Vcr: sức kháng cắt theo cường độ chảy hoặc sức kháng ổn định cắt (N).
- Vp: lực cắt dẻo (N).

Khoảng cách giữa các sườn tăng cứng ngang của khoang biên, có hoặc không có sườn tăng cứng dọc, không vượt quá **1,5 D**.

## C. Neo chống cắt — Điều 10.10 (tr.122)

C.1 Tổng quát — Điều 10.10.1 (tr.122). Trong mặt cắt liên hợp, phải bố trí neo thép hình U hoặc neo đinh chống cắt ở mặt tiếp xúc giữa bản mặt cầu bê tông và mặt cắt thép để chịu lực cắt ở mặt tiếp xúc.

- Kết cấu nhịp dầm liên hợp giản đơn: làm neo chống cắt suốt chiều dài nhịp.
- Cầu liên hợp liên tục thẳng: nên làm neo chống cắt suốt chiều dài cầu.
- Vùng mô men âm: làm neo chống cắt khi cốt thép dọc được xem là một phần của mặt cắt liên hợp. Nếu không, không cần neo trong vùng mô men âm, nhưng phải bố trí thêm neo bổ sung trong vùng các điểm mô men do tĩnh tải đổi dấu theo Điều 10.10.3.
- Nơi neo chống cắt được bỏ qua trong vùng mô men âm: cốt thép dọc kéo dài vào vùng mô men dương theo Điều 10.1.7.
- Cầu liên hợp liên tục cong: bố trí neo chống cắt dọc trên toàn chiều dài dầm.

C.2 Các kiểu neo — Điều 10.10.1.1 (tr.122):
- Thiết kế neo thép hình U và neo đinh chống cắt theo Điều này.
- Chọn loại neo có toàn bộ bề mặt tiếp xúc được với bê tông sau khi đầm xong. Neo phải chống được cả chuyển vị thẳng đứng và nằm ngang giữa bê tông và thép.
- Tỷ lệ chiều cao / đường kính của neo đinh chịu cắt **không nhỏ hơn 4,0**.
- Neo thép hình U chống cắt: đường hàn góc không nhỏ hơn **5 mm** đặt dọc theo lưng và cánh của thép U.

C.3 Bước neo — Điều 10.10.1.2 (tr.122–123):
- Bước neo xác định thỏa điều kiện chịu lực ở TTGH mỏi theo Điều 10.10.2 và 10.10.3. Số lượng neo không nhỏ hơn số lượng yêu cầu để thỏa TTGH cường độ theo Điều 10.10.4.
- Bước neo thỏa pt (158):

  `p ≤ nZr / Vsr` (pt 158)

  Trong đó: Vsr là biên độ lực cắt ngang mỏi cho mỗi đơn vị độ dài (N/mm). Zr là sức kháng mỏi chịu cắt của một neo riêng lẻ theo Điều 10.7.4.2 (N). n: số lượng neo chống cắt trong một mặt cắt ngang. p: bước neo dọc theo trục dọc (mm).

  Ghi chú pt 158: đã soi ảnh tr.122, khớp: `p ≤ n·Zr / Vsr`.

C.4 Biên độ lực cắt ngang mỏi, pt (159)–(162) (tr.123), đã soi ảnh:

- `Vsr = √(Vfat² + Ffat²)` (159), với `Vsr` là biên độ lực cắt ngang mỏi cho mỗi đơn vị độ dài (N/mm) theo định nghĩa tr.122.
- `Vfat = Vf·Q / I` (160), biên độ lực cắt dọc mỗi đơn vị độ dài (N/mm).
- `Ffat = max(Ffat1, Ffat2)` (theo bản in: "giá trị lớn hơn của"), với:
  - `Ffat1 = Abot·σflg·λ / I` (161)
  - `Ffat2 = Frc / W` (162)

Biến: `σflg` biên độ ứng suất dọc mỗi trong bản cánh dưới không xét uốn ngang bản cánh (MPa); `Abot` diện tích bản cánh dưới (mm²); `Frc` biên độ thực của lực truyền từ vách ngăn hoặc khung ngang lên bản cánh trên (N); `I` mô men quán tính của mặt cắt liên hợp ngắn hạn (mm⁴); `λ` khoảng cách giữa các điểm giằng (mm); `Q` mô men thứ nhất của diện tích quy đổi ngắn hạn của bản bê tông đối với trục trung hòa (mm³); `R` bán kính tối thiểu của dầm trong khoảng (mm); `Vf` biên độ lực cắt thẳng đứng do tổ hợp tải trọng mỏi theo Bảng 3 Phần 3 (N); `w` chiều dài có hiệu của bản (mm), lấy bằng 1220 mm, tại đỉnh trụ có thể lấy 600 mm; `Zr` sức kháng mỏi chịu cắt của một neo riêng lẻ theo Điều 10.7.4.2 (N).

Với nhịp thẳng hoặc đoạn thẳng, biên độ lực cắt mỏi hướng tâm theo pt (161) có thể lấy bằng không. Bước neo tim đến tim không được vượt quá 600 mm và không được nhỏ hơn 6 lần đường kính đinh.

## D. Ghi chú về ký hiệu

- Ký hiệu k trong Điều 10.9.3.2 (pt 151–155) là hệ số ổn định chịu cắt theo pt 154, không phải k của Điều 10.9.2 (đợt 18, k = 5,0 là hệ số oằn cắt cho bản không tăng cứng).
- Ký hiệu C trong pt 151–157 là cùng một đại lượng.
- Ký hiệu w (chiều dài có hiệu của bản, 1220 mm, hoặc 600 mm tại đỉnh trụ) định nghĩa ngay ở tr.123 (mục C.4, đã soi ảnh ngày 2026-12-02); pt (162) in chữ hoa `W`, danh mục in chữ thường `w`, cùng một đại lượng.

## F. Phần tiếp theo

- Điều 10.10.1.3–10.10.4.3 ở `phan-6-thep-20-neo-chong-cat.md`.
- Bản đồ Phần 6 (Điều → file):
  - Điều 4.1–4.2, 5.4.2, 5.5: `phan-6-thep-01-vat-lieu-chot-phi.md`. Điều 4.3–5.3: `phan-6-thep-02-bulong-dinh-neo-vat-lieu.md`.
  - Điều 6.1 (mỏi): `phan-6-mo.md`, `phan-6-mo-bang3.md`, `phan-6-mo-bang3-tiep.md`, `phan-6-mo-xoan.md`. Điều 6.2, 7.1–7.5: `phan-6-thep-03-tiet-dien-vach-khung-giang.md`.
  - Điều 7.6–8.2.1: `phan-6-thep-04-chot-uon-nhiet.md`. Điều 8.2.2–8.7: `phan-6-thep-05-uon-cat-tru-keo-bulong.md`.
  - Điều 9.1–9.4.1.1: `phan-6-thep-06-nen-doc-truc.md`. 9.4.1.2–9.4.1.3: `phan-6-thep-07-on-dinh-xoan.md`. Bảng 10, 9.4.2.1: `phan-6-thep-08-on-dinh-tuong-tac-nen-uon.md`. Bảng 11, 9.4.2.2: `phan-6-thep-09-be-rong-ban-hieu-k-b.md`. 9.4.3–9.5: `phan-6-thep-10-cau-kien-to-hop-cft-lien-hop.md`. 9.6: `phan-6-thep-11-ong-cft.md`.
  - Điều 10.1–10.12: `phan-6-thep-12-uon-chu-i-tiet-dien.md` đến `phan-6-thep-22-suon-tang-cung-doc.md` (10.1.1–10.1.6: -12; 10.1.6–10.1.10.2: -13; 10.2–10.3.4.1: -14; 10.3.4.2–10.6.2.3: -15; 10.6.2.3–10.7: -16; 10.8.1–10.8.2.3: -17; 10.8.3–10.9.3.2: -18; 10.9.3.2–10.10.1.2: -19; 10.10.1.3–10.10.4.3: -20; 10.11.1–10.11.2.4.2: -21; 10.11.3, 10.12: -22).
  - Điều 11 (mặt cắt hộp): `phan-6-thep-23-mat-cat-hop.md` đến `phan-6-thep-26-hop-ban-keo-neo.md`.
  - Điều 12: `phan-6-thep-27-uon-cat-cuong-do-ong.md` đến `phan-6-thep-31-thep-boc-be-tong-cfst.md`; Điều 12.3: `phan-6-thep-32-lien-ket-cat-lien-hop.md`.
  - Điều 13: `phan-6-thep-32-lien-ket-cat-lien-hop.md` đến `phan-6-thep-39-moi-noi-ban-canh.md`; Điều 13.7.2 phần cuối: `phan-6-quy-dinh-ket-cau.md`.
  - Điều 14–15: `phan-6-quy-dinh-ket-cau.md`, `phan-6-ban-tiep-diem.md`, `phan-6-giang-vom-coc.md`.
  - Phụ lục A–D: `phan-6-phu-luc-a.md`, `phan-6-phu-luc-b.md`, `phan-6-phu-luc-c.md`, `phan-6-phu-luc-d.md` (bản đồ: `phan-6-phu-luc.md`).
