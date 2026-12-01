# Phần 6 — Kết cấu thép, đợt 31 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 31 khóa (chép từ text trích PDF, chưa soi ảnh): Điều 12.2.2.7 phần cuối (thanh chữ nhật, tr.162), Điều 12.2.3.1 (thép hình bọc bê tông, pt 300–302, tr.162–163), Điều 12.2.3.2 (ống nhồi bê tông trong lòng, pt 303–304, tr.163), Điều 12.2.3.3 phần giới thiệu (PSDM, tr.163–164).
> Đợt 1–30: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-30.md`.
> CHƯA khóa: pt 305–312 (PSDM, tr.164–165), Điều 12.2.3.3 phần SCM và đường cong tương tác (tr.165), Điều 12.3 (cắt cấu kiện liên hợp, tr.166), Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
> Lưu ý: toàn bộ đợt này chưa soi ảnh. Các pt 305–312 có cấu trúc phức tạp, text trích không đủ rõ để chép. Không dùng cho hồ sơ.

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

- Nếu `Pu / (φc·Pn) ≥ 0,3`: pt (302). Dạng đầy đủ chưa khóa: text trích không đủ rõ để chép. Các biến: Z, Fy, Aw, Ar, Fyr, c, d, b, f'c. Xem mục E.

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

- Pt (303): `Mn = Mps` khi D/t thỏa một ngưỡng (ngưỡng theo text: `0,2·E/Fy`).
- Pt (304): `Mn = Myc` khi D/t thỏa ngưỡng khác (theo text: `8,8·E/Fy`, ranh giới `0,2·E/Fy`).

Ghi chú: ngưỡng số đọc từ text trích, chưa soi ảnh tr.163. Xác nhận trước khi dùng.

## D. Ống thép nhồi bê tông liên hợp — Điều 12.2.3.3 (tr.163–165)

D.1 Đường cong tương tác P–M theo vật liệu của ống thép tròn nhồi bê tông liên hợp thỏa Điều 9.6.2 phải tính theo:
- Phương pháp phân bố ứng suất đàn hồi (PSDM), hoặc
- Phương pháp tương thích ứng biến (SCM).

Điều này chi tiết tính theo PSDM.

D.2 PSDM: khai thác toàn bộ cường độ chảy của thép khi chịu nén và chịu kéo. Tải dọc trục P và mô men uốn M cân bằng với trạng thái ứng suất tại một vị trí trục trung hòa; mỗi vị trí trục trung hòa cho một điểm của đường cong tương tác P–M theo vật liệu. Hình 3 (tr.164) minh họa đường cong tương tác theo vật liệu. Hình 4 (tr.164) minh họa mô hình nguyên lý tính theo PSDM.

D.3 Pt (305)–(312): chưa khóa. Text trích không đủ rõ. Các pt xác định sức kháng theo nghiệm đóng cho ống không có hoặc có một hàng cốt thép theo vành tròn, và các đại lượng r, rm, θ, c, cb, Ab, Fyb, Fyst, ... Cần soi ảnh tr.164–165.

D.4 Đường cong tương tác này không xét đến oằn, mô men thứ cấp, hoặc hiệu ứng P–δ.

## E. Lỗi in và điểm cần lưu ý

- **Pt (302) (tr.162–163):** chưa khóa dạng đầy đủ.
- **Pt (303)–(304) (tr.163):** ngưỡng số không rõ trong text trích. Cần soi ảnh.
- **Pt (305)–(312) (tr.164–165):** chưa khóa.
- **Mục D.2 (tr.164):** "Phương pháp phân bố ứng suất đàn hồi (PSDM) khai thác toàn bộ cường độ chảy" — ghi nguyên văn.

## F. Chưa khóa (đợt sau)

- pt 305–312 (PSDM) và phần SCM của Điều 12.2.3.3 (tr.165).
- Điều 12.3 (cắt cấu kiện liên hợp, tr.166).
- Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
