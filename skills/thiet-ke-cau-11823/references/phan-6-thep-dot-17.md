# Phần 6 — Kết cấu thép, đợt 17 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 17 khóa: Điều 10.8.1 (mặt cắt liên hợp chịu mô men âm và không liên hợp: kiểm tra ứng suất pt 125–127), Điều 10.8.2.1–10.8.2.2 (ổn định cục bộ bản cánh nén pt 128–132), Điều 10.8.2.3 (ổn định xoắn ngang pt 133–141).
> Đợt 1–16: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-16.md`.
> CHƯA khóa: Điều 10.8.3 trở đi (sức kháng bản cánh chịu kéo và phần còn lại của 10.8), Điều 10.9 (sức kháng cắt), Điều 10.10 (neo chống cắt), Điều 10.11, Điều 6.1 (mỏi), Điều 11–14.
> Đã soi ảnh: tr.116 (pt 129–136), tr.117 (pt 137–141). Pt 125–128 (tr.115) và pt 130–132 đã đọc text, pt 129–132 đã soi ảnh.

## A. Tổng quát — Điều 10.8.1 (tr.115)

A.1 Bản cánh chịu nén có giằng gián đoạn, TTGH cường độ, pt (125):

`fbu + (1/3)·fℓ ≤ φf·Fnc` (pt 125)

Trong đó: φf theo Điều 5.4.2; fbu theo Điều 10.1.6 (MPa); fℓ theo Điều 10.1.6 (MPa); Fnc sức kháng uốn danh định của bản cánh chịu nén theo Điều 10.8.2 (MPa). Bản in ghi "bản cánh chịu kéo" trong phần mô tả Fnc, không khớp với bản cánh chịu nén. Ghi nguyên văn, xem mục E.

A.2 Bản cánh chịu kéo có giằng gián đoạn, pt (126):

`fbu + (1/3)·fℓ ≤ φf·Fnt` (pt 126)

Trong đó: Fnt sức kháng uốn danh định của bản cánh chịu kéo theo Điều 10.8.3 (MPa).

A.3 Bản cánh chịu kéo hoặc nén có giằng liên tục, pt (127):

`fbu ≤ φf·Rh·Fyf` (pt 127)

Ghi chú: pt 127 chép từ text trích PDF, chưa soi ảnh tr.115.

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

Ghi chú: pt 131–132 dùng Fyt trong bản in (không phải Fyc). Ghi nguyên văn.

## C. Sức kháng ổn định xoắn ngang — Điều 10.8.2.3 (tr.116–117). Đã soi ảnh.

C.1 Sức kháng ổn định xoắn ngang của bản cánh chịu nén dạng lăng trụ trong các chiều dài không giằng:

- Nếu `Lb ≤ Lp`: `Fnc = Rb·Rh·Fyc` (pt 133).
- Nếu `Lp < Lb < Lr`:

  `Fnc = Cb · [1 − (1 − Fyr / (Rh·Fyc)) · ((Lb − Lp) / (Lr − Lp))] · Rb·Rh·Fyc ≤ Rb·Rh·Fyc` (pt 134)

- Nếu `Lb > Lp`: `Fnc = Fcr ≤ Rb·Rh·Fyc` (pt 135).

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

`rt = bfc / √{12·[1 + (1/3)·(Dt / (bfc·tfc))]}` (pt 141)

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

## E. Lỗi in và điểm cần lưu ý

- **Mục 10.8.1.1 (tr.115):** mô tả Fnc là "sức kháng uốn danh định của bản cánh chịu kéo" trong khi pt 125 áp dụng cho bản cánh chịu nén. Ghi nguyên văn. Đọc theo ngữ cảnh là bản cánh chịu nén.
- **Pt (127) (tr.115):** chưa soi kỹ ảnh tr.115. Ghi nhận.
- **Pt (131)–(132) (tr.116):** dùng Fyt trong khi λf dùng cho bản cánh chịu nén. Ghi nguyên văn.
- **Pt (141) (tr.117, đã soi ảnh):** ảnh ghi "Dt" trong thành phần thứ hai của căn. Ký hiệu Dt là tổng chiều cao mặt cắt liên hợp ở Điều 10.7, còn chú thích của pt 141 không định nghĩa Dt. Chưa rõ có phải lỗi in không. Cần soi lại nguồn trước khi dùng pt 141.
- **Pt (139) (tr.117):** f1 và f2 không được định nghĩa đầy đủ trong đoạn này. Cần soi thêm tr.117–118 hoặc Phụ lục A3.3 để đủ định nghĩa.

## F. Chưa khóa (đợt sau)

- Điều 10.8.3 (sức kháng uốn danh định bản cánh chịu kéo, Fnt, tr.118–).
- Điều 10.8.4 trở đi, Điều 10.9, 10.10, 10.11.
- Điều 6.1 (mỏi, tr.36–59).
- Điều 11–14.
