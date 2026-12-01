# Phần 6 — Kết cấu thép, đợt 39 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 39 khóa (đã soi ảnh tr.189–191 để xác nhận pt 347–350): Điều 13.6.1.4.3 phần cuối (pt 347, tr.189), mối nối bản cánh bulông (pt 348), Điều 13.6.1.5 (bản đệm, pt 349, tr.189–190), Điều 13.6.2 (mối nối hàn, tr.190), Điều 13.7.1–13.7.2 (liên kết khung cứng, pt 350, tr.191).
> Đợt 1–38: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-38.md`.
> CHƯA khóa: Điều 13.7.3 trở đi (tr.191–192), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục. Hình 5 (tr.191) chỉ có mô tả.
> Lưu ý: đã soi ảnh pt 347–350 và biến của pt 350 (xem mục E.2 đã sửa). Điều 13.6.1.5 và 13.6.2 đã đối chiếu với ảnh tr.190.

## A. Sức kháng cắt của bản nối bụng — pt (347) (tr.189)

Pt (347) là sức kháng `Rr` của bản nối chịu nén (tiếp theo Điều 13.6.1.4.3), đã soi ảnh tr.189:

`Rr = φc·Fy·As` (347)

Các biến:
- φc: hệ số sức kháng nén theo Điều 5.4.2.
- Fy: cường độ chảy nhỏ nhất quy định của bản bụng (MPa).
- As: diện tích nguyên của bản nối (mm²).

Ghi chú: pt 347 xuất hiện trong phần lực nén của bản nối chịu nén (đợt 38, mục B.3). Đã khớp với ảnh.

## B. Liên kết bulông của mối nối bản cánh — pt (348) (tr.189)

- Liên kết bulông mối nối bản cánh thiết kế như mối nối **ma sát** cho lực thiết kế của bản cánh.
- Lực thiết kế tối thiểu của bản cánh để kiểm tra trượt mối nối bulông bản cánh: `Fs` nhân với giá trị **nhỏ hơn** giữa diện tích nguyên bản cánh ở hai phía của mối nối.
- `Fs = fs / Rh` (pt 348), đã soi ảnh tr.189. `fs` là ứng suất uốn lớn nhất do tổ hợp tải trọng Sử dụng II tại điểm giữa chiều dày bản cánh xem xét trong mặt cắt nhỏ hơn tại vị trí mối nối (MPa).

Trong đó:
- fs: ứng suất uốn lớn nhất do tổ hợp Sử dụng II tại điểm giữa chiều dày bản cánh xét, trong mặt cắt nhỏ hơn tại vị trí mối nối (MPa).
- Rh: hệ số lai theo Điều 10.1.10.1. Mặt cắt lai có ứng suất fs lớn hơn trong bản cánh không vượt cường độ chảy nhỏ nhất của bản bụng: Rh = 1,0.

Quy định bổ sung:
- Khi cần bố trí bản đệm: áp dụng Điều 13.6.1.5.
- Tính mối nối bulông bản cánh theo trượt và mỏi của mặt cắt hộp đơn, mặt cắt nhiều hộp không thỏa Điều 11.2.3 (kể cả cầu cong bằng), hoặc bản mặt hộp không có hiệu toàn phần theo Điều 11.1.1: phải tính đến ứng suất vênh dọc do biến dạng vặn mặt cắt ngang. Ứng suất vênh dọc có thể bỏ qua ở TTGH cường độ.
- Ứng suất tiếp do xoắn St. Venant phải xét khi thiết kế mối nối bulông của bản mặt hộp cho các mặt cắt này, ở mọi TTGH.
- Hiệu ứng uốn ngang trong bản cánh dầm lòng máng và dầm I được giằng gián đoạn phải xét khi thiết kế mối nối bulông bản cánh.

## C. Bản đệm — Điều 13.6.1.5 (tr.189–190)

C.1 Khi bulông chịu tải qua bản đệm dày từ **6,0 mm** trở lên trong liên kết chịu kéo dọc trục (kể cả mối nối bản cánh dầm), thỏa một trong hai điều kiện:

- Bản đệm kéo dài quá bản tiết điểm hoặc chi tiết nối, và sự kéo dài được bảo đảm bằng số bulông tăng thêm để phân bố đều tổng ứng suất trên mặt cắt tổ hợp của cấu kiện và bản đệm; hoặc
- Không kéo dài bản đệm: giảm sức kháng tính toán của bulông khi cắt ở TTGH cường độ theo Điều 13.2.2, với hệ số giảm R, pt (349), đọc từ text:

  `R = (1 + γ) / (1 + 2γ)` (pt 349, đã soi ảnh tr.190)

  Trong đó: `γ = Af / Ap` (đọc từ text). Af tổng diện tích các bản đệm phía trên và dưới của bản nối (mm²). Ap giá trị nhỏ hơn giữa tổng diện tích các bản được nối và tổng diện tích các bản nối ở trên và dưới bản được nối (mm²).

C.2 Với liên kết chịu ma sát: sức kháng trượt tính toán của bulông ở tổ hợp Sử dụng II, theo Điều 13.2.2, không điều chỉnh do ảnh hưởng của bản đệm.

C.3 Số lượng bản đệm dày từ 6,0 mm trở lên không nhiều hơn **hai**.

C.4 Mối nối bulông, bản bụng có chênh lệch chiều dày nhỏ hơn hoặc bằng **2,0 mm**: không cần bố trí bản đệm.

C.5 Cường độ chảy nhỏ nhất quy định của bản đệm dày từ 6,0 mm trở lên không nên nhỏ hơn giá trị lớn hơn giữa **70 %** cường độ chảy quy định của bản được nối và **250 MPa**.

## D. Mối nối hàn — Điều 13.6.2 (tr.190–191)

- Thiết kế mối nối hàn và chi tiết tuân theo **TCVN 10309:2014** và Điều này.
- Mối nối hàn thiết kế để chịu mô men, lực cắt hoặc lực dọc trục thiết kế quy định trong Điều 13.1.
- Cấu kiện chịu kéo và nén có thể nối bằng mối hàn đối đầu ngấu hoàn toàn. **Cần tránh dùng bản ốp nối.**
- Mối nối hàn ở hiện trường bố trí để giảm thiểu vị trí đường hàn ở tư thế **ngửa mặt**.
- Bản thép chiều rộng khác nhau nối bằng đường hàn đối đầu: có đoạn chuyển tiếp thay đổi chiều rộng đối xứng theo dạng Hình 5 (tr.191). Lựa chọn kiểu chuyển tiếp phù hợp với loại chi tiết của **Bảng 3** đối với liên kết nối hàn có vát dùng trong thiết kế cấu kiện.
- Hồ sơ thiết kế quy định mối nối hàn đối đầu nối bản thép có chiều dày khác nhau được mài tới một độ dốc đều, giữa các bề mặt chênh nhau bao gồm đường hàn, **không lớn hơn 1:2,5**.

Hình 5 (tr.191): các chi tiết mối nối hàn (a) chuyển đổi chiều rộng với bán kính 610 mm, (b) chuyển đổi vuốt thẳng, (c) chuyển đổi theo bán kính 610 mm. Chỉ có mô tả, không số hóa.

## E. Liên kết khung cứng — Điều 13.7 (tr.191)

E.1 Tổng quát — Điều 13.7.1: mọi liên kết khung cứng thiết kế chịu mô men, lực cắt và lực dọc trục do tải trọng tính toán ở TTGH cường độ.

E.2 Bản bụng — Điều 13.7.2, đã soi ảnh tr.191: chiều dày bản bụng dầm không có sườn tăng cứng thỏa:

`tw ≥ √3 · (Mc / (φv·Fy·db·dc))` (350)

Các biến theo bản in (tr.191–192): `tw` chiều dày bản bụng (mm); `Mc` mô men cột do tải trọng tính toán (N·mm); `db` chiều cao dầm (mm); `dc` chiều cao cột (mm); `φv` hệ số sức kháng cắt theo Điều 5.4.2; `Fy` cường độ chảy nhỏ nhất quy định của bản bụng (MPa).

## F. Lỗi in và điểm cần lưu ý

- **Pt (347) (tr.189):** `Rr = φc·Fy·As`, đã soi ảnh.
- **Pt (348) (tr.189):** `Fs = fs / Rh`, đã soi ảnh.
- **Pt (349) (tr.190):** `R = (1 + γ) / (1 + 2γ)`, đã soi ảnh.
- **Pt (350) (tr.191):** `tw ≥ √3·(Mc/(φv·Fy·db·dc))`, đã soi ảnh. Biến `dc` là chiều cao cột, không phải bản bụng chịu nén như bản ghi trước.
- **Điều 13.6.1.5 (tr.190):** "cường độ chảy nhỏ nhất quy định của bản đệm dày hơn hoặc bằng 6,0 mm không nên nhỏ hơn giá trị lớn hơn giữa 70 %... và 250 MPa." Ghi nguyên văn.
- **Điều 13.6.2 (tr.190):** "cần tránh sử dụng các bản ốp nối" — ghi nguyên văn.
- **Điều 13.6.2 (tr.190):** "Bảng 3" tham chiếu bảng loại chi tiết của Phần 6 hoặc Phần 3, cần xác nhận. Ghi nguyên văn.

## G. Chưa khóa (đợt sau)

- Điều 13.7.3 trở đi (tr.191–192).
- Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
