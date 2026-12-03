# Phần 6 — Mặt cắt không liên hợp, oằn cánh nén (Điều 10.8.1–10.8.2.3) (đợt 17, TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 17 khóa: Điều 10.8.1 (mặt cắt liên hợp chịu mô men âm và không liên hợp: kiểm tra ứng suất pt 125–127), Điều 10.8.2.1–10.8.2.2 (ổn định cục bộ bản cánh nén pt 128–132), Điều 10.8.2.3 (ổn định xoắn ngang pt 133–141).
> Đợt 1–16: `phan-6-thep-01-vat-lieu-chot-phi.md` … `phan-6-thep-16-mat-cat-dac-chac.md`.
> Phần tiếp theo: Điều 10.8.2.3 phần cuối, 10.8.3–10.9.3.2 ở `phan-6-thep-18-ban-bung-cat-truong-hop.md`. Các Điều khác: xem bản đồ Phần 6 ở mục F.
> Đã soi ảnh: tr.115 (pt 125–128), tr.116 (pt 129–136), tr.117 (pt 137–141). Khớp với bản ghi.

## A. Tổng quát — Điều 10.8.1 (tr.115)

A.1 Bản cánh chịu nén có giằng gián đoạn, TTGH cường độ, pt (125):

`fbu + (1/3)·fℓ ≤ φf·Fnc` (pt 125)

Trong đó: φf theo Điều 5.4.2; fbu theo Điều 10.1.6 (MPa); fℓ theo Điều 10.1.6 (MPa); Fnc sức kháng uốn danh định của bản cánh chịu nén theo Điều 10.8.2 (MPa). ⚠ Bản in ghi "bản cánh chịu kéo" trong phần mô tả Fnc, không khớp với bản cánh chịu nén. Ghi nguyên văn, xem mục E.

A.2 Bản cánh chịu kéo có giằng gián đoạn, pt (126):

`fbu + (1/3)·fℓ ≤ φf·Fnt` (pt 126)

Trong đó: Fnt sức kháng uốn danh định của bản cánh chịu kéo theo Điều 10.8.3 (MPa).

A.3 Bản cánh chịu kéo hoặc nén có giằng liên tục, pt (127):

`fbu ≤ φf·Rh·Fyf` (pt 127)

Ghi chú: pt 127 đã soi ảnh tr.115, khớp: `fbu ≤ φf·Rh·Fyf`.

## B. Sức kháng oằn cục bộ bản cánh chịu nén — Điều 10.8.2.2 (tr.115–116). Đã soi ảnh tr.116.

B.1 Nếu λf ≤ λpf: `Fnc = Rb·Rh·Fyc` (pt 128).

B.2 Nếu λf > λpf, theo pt (129):

`Fnc = [1 − (1 − Fyr / (Rh·Fyc)) · ((λf − λpf) / (λrf − λpf))] · Rb·Rh·Fyc` (pt 129)

Trong đó:
- λf: tỷ số độ mảnh của cánh chịu nén, `λf = bfc / (2·tfc)` (pt 130).
- λpf: `λpf = 0,38·√(E / Fyt)` (pt 131).
- λrf: giới hạn tỷ lệ độ mảnh cho bản cánh không đặc chắc, `λrf = 0,56·√(E / Fyt)` (pt 132).
- Fyr: ứng suất trong bản cánh chịu nén ngay khi bắt đầu xuất hiện chảy danh định trong phạm vi mặt cắt ngang, bao gồm hiệu ứng ứng suất dư, không tính ứng suất nén do uốn ngang bản cánh. Lấy giá trị nhỏ hơn trong các giá trị **0,7·Fyc** và **Fyw**, nhưng không nhỏ hơn **0,5·Fyc**.
- Rb: hệ số phân tán tải trọng bản bụng theo Điều 10.1.10.2.
- Rh: hệ số lai theo Điều 10.1.10.1.

Ghi chú: ⚠ pt 131–132 dùng Fyt trong bản in (không phải Fyc). Ghi nguyên văn.

## C. Sức kháng ổn định xoắn ngang — Điều 10.8.2.3 (tr.116–117). Đã soi ảnh.

C.1 Sức kháng ổn định xoắn ngang của bản cánh chịu nén dạng lăng trụ trong các chiều dài không giằng:

- Nếu `Lb ≤ Lp`: `Fnc = Rb·Rh·Fyc` (pt 133).
- Nếu `Lp < Lb < Lr`:

  `Fnc = Cb · [1 − (1 − Fyr / (Rh·Fyc)) · ((Lb − Lp) / (Lr − Lp))] · Rb·Rh·Fyc ≤ Rb·Rh·Fyc` (pt 134)

- Nếu `Lb > Lp`: `Fnc = Fcr ≤ Rb·Rh·Fyc` (pt 135). ⚠ Bản in ghi "Lb > Lp"; nghĩa đúng là Lb ≥ Lr (xem `LOI-IN.md`).

C.2 Lp: chiều dài không giằng giới hạn để đạt sức kháng uốn danh định Rb·Rh·Fyc dưới tác dụng của mô men uốn rải đều:

`Lp = 1,0·rt·√(E / Fyc)` (pt 136)

C.3 Lr: chiều dài không giằng giới hạn để bắt đầu xuất hiện chảy danh định trong các cánh dưới tác dụng của uốn phân bố đều, có xét tác dụng của ứng suất dư trong cánh chịu nén:

`Lr = π·rt·√(E / Fyr)` (pt 137)

C.4 Cb: hệ số điều chỉnh biến thiên mô men. Có thể thay cho tính chi tiết:
- Đối với cánh hẫng không có giằng, và đối với cấu kiện có `fmid / f2 > 1` hoặc `f2 = 0`: `Cb = 1,0` (pt 138).
- Các trường hợp khác:

  `Cb = 1,75 − 1,05·(f1 / f2) + 0,3·(f1 / f2)²`, và `Cb ≤ 2,3` (pt 139)

C.5 Fcr, ứng suất ổn định xoắn ngang đàn hồi (MPa):

`Fcr = Cb·Rb·π²·E / (Lb / rt)²` (pt 140)

C.6 rt, bán kính quán tính có hiệu chịu ổn định xoắn ngang (mm):

`rt = bfc / √{12·[1 + (1/3)·(Dt / (bfc·tfc))]}` (pt 141) ⚠ Bản in ghi "Dt", sai thứ nguyên; đọc là `Dc·tw` (xem `LOI-IN.md`).

Trong đó:
- Fyr: như mục B.2.
- Dc: chiều cao phần bản bụng chịu nén trong phạm vi đàn hồi (mm). Với mặt cắt liên hợp, theo Điều D3.1 Phụ lục D.
- fmid: ứng suất không xét uốn ngang ở điểm giữa của đoạn bản cánh giữa hai điểm có giằng của bản cánh đang xét; tính từ giá trị biểu đồ bao mô men gây ra ứng suất nén lớn nhất tại điểm này, hoặc giá trị ứng suất kéo nhỏ nhất nếu tại điểm đó không bao giờ chịu nén (MPa). Tính với tải trọng tính toán; dương khi nén, âm khi kéo.
- f0: ứng suất không tính uốn ngang tại điểm phía đối nghịch với điểm tương ứng với f2, tính từ biểu đồ bao mô men tạo nén lớn nhất tại điểm này của bản cánh đang xét, hoặc ứng suất kéo nhỏ nhất nếu không bao giờ xuất hiện nén (MPa). Tính với tải trọng tính toán; dương khi nén, âm khi kéo.

Ghi chú: pt 139 dùng f1 và f2. Bản in không định nghĩa f1 và f2 đầy đủ trong đoạn này (f0 được định nghĩa, nhưng f2 và f1 chưa). Xem mục E.

## D. Đối chiếu với các đợt trước

- Pt (116) và (117) của đợt 16 dùng Mp và Dp/Dt cho mặt cắt đặc chắc. Đợt này dùng Lp, Lr, Cb cho mặt cắt không đặc chắc.
- Ký hiệu Rb và Rh giống đợt 13 (Điều 10.1.10).
- Ký hiệu Fyr đã định nghĩa trong pt 129 và tái sử dụng trong pt 137.

## F. Phần tiếp theo

- Điều 10.8.2.3 phần cuối, 10.8.3–10.9.3.2 ở `phan-6-thep-18-ban-bung-cat-truong-hop.md`.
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
