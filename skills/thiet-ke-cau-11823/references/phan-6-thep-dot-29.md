# Phần 6 — Kết cấu thép, đợt 29 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 29 khóa (đã soi ảnh tr.158–159 cho pt 273–283): Điều 12.2.2.3 phần cuối (ống tròn, pt 273–275, tr.158), Điều 12.2.2.4 (thép T và thép góc kép chịu tải trong mặt phẳng đối xứng, pt 276–283, tr.158–159), Điều 12.2.2.5 (thép hình U, phần đầu, tr.159).
> Đợt 1–28: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-28.md`.
> CHƯA khóa: Điều 12.2.2.5 phần sau (tr.160), Điều 12.2.2.6 trở đi (tr.160–), Điều 12.2.3 (cấu kiện liên hợp chịu uốn, CFST, tr.160–165), Điều 12.3 (cắt liên hợp, tr.166), Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
> Lưu ý: pt 273–283 đã soi ảnh tr.158–159 (xem các mục B.3–B.6 đã sửa). Pt 284 (U) đã đọc trên tr.159.

## A. Ống tròn không liên hợp, phần cuối — Điều 12.2.2.3 (tr.158)

- Nếu `D / t ≤ 0,31·E / Fy`: `Mn = [0,021·E / (D/t) + Fy]·S` (pt 273), đã soi ảnh.
- Nếu `D / t > 0,31·E / Fy`: `Mn = Fcr·S` (pt 274).

  Trong đó: `Fcr = 0,33·E / (D/t)` (pt 275). Đã soi ảnh (pt 275).

- S: mô men tĩnh đàn hồi mặt cắt (mm³).
- Fcr: ứng suất oằn cục bộ đàn hồi (MPa).

## B. Thép T và thép góc kép — Điều 12.2.2.4 (tr.158–159)

B.1 Phạm vi. Khi thép hình T và thép góc kép chịu tải trong mặt phẳng đối xứng, sức kháng uốn danh định lấy giá trị nhỏ nhất trong các giá trị tính theo: giới hạn chảy, oằn do xoắn ngang, hoặc oằn cục bộ của các bộ phận.

B.2 Theo giới hạn chảy, pt (276):

`Mn = Mp = Fy·Zx` (pt 276)

Trị Mn theo pt (276) chỉ giới hạn bằng **1,6 My** khi sườn T chịu kéo, và bằng **My** khi sườn T chịu nén.

Trong đó: Fy cường độ chảy tối thiểu quy định (MPa); Mp mô men dẻo (N·mm); My mô men chảy theo khoảng cách tới đầu mút của sườn (N·mm); Zx mô men tĩnh mặt cắt dẻo quanh trục x (mm³).

B.3 Theo điều kiện oằn do xoắn ngang, pt (277):

`Mn = (π / Lb)·√(E·Iy·G·J)·[B + √(1 + B²)]` (pt 277, đã soi ảnh tr.158)

Trong đó, pt (278):

`B = ± 2,3·(d / Lb)·√(Iy / J)` (pt 278, đã soi ảnh tr.158)

Trong đó:
- d: tổng chiều cao mặt cắt (mm).
- G: mô đun đàn hồi cắt của thép, `G = 0,385·E` (MPa).
- Iy: mô men quán tính quanh trục y (mm⁴).
- J: hằng số xoắn St. Venant (mm⁴).
- Lb: chiều dài không có giằng đỡ (mm).
- Dấu của B: dấu cộng khi sườn chịu kéo; dấu âm khi sườn chịu nén. Nếu đầu mút của sườn chịu nén ở bất kỳ vị trí nào dọc theo chiều dài không giằng, lấy B dấu âm.

B.4 Oằn cục bộ bản cánh của thép hình T — pt (279), đã soi ảnh tr.159:

`Mn = Mp − (Mp − 0,7·Fy·Sxc)·((λf − λpf) / (λrf − λpf))` ≤ `1,6·My` (279)

⚠ Ảnh ghi giới hạn trên là `1,6·My`, không phải `Mp` như bản ghi cũ. Đã thay theo ảnh.

B.5 Oằn cục bộ bản cánh của thép góc kép — pt (280), đã soi ảnh tr.159:

`Mn = Fy·Sxc·(2,43 − 1,72·(bf / (2·tf)))·√(Fy / E) ≤ 1,6·Fy·Sxc` (280)

B.6 Các đại lượng trong pt 279–283:
- `Mp` (mô men dẻo của thép T) = `Fy·Zx ≤ 1,6·My` (pt 281), đã soi ảnh.
- λf = bf / (2·tf) (độ mảnh bản cánh).
- λpf = 0,38·√(E / Fy) (pt 282).
- λrf = 1,0·√(E / Fy) (pt 283), đã soi ảnh tr.159: hệ số là 1,0.

Trong đó:
- bf: chiều rộng bản cánh (mm). Với thép góc kép: bf là tổng chiều rộng của các cánh chìa ra.
- Sxc: mô men tĩnh mặt cắt đối với cánh chịu nén (mm³).
- tf: chiều dày bản cánh (mm).

## C. Thép hình U — Điều 12.2.2.5 (tr.159–160)

- Khi thép hình U chịu uốn quanh trục khỏe hoặc trục x, sức kháng uốn danh định lấy giá trị nhỏ hơn giữa các giá trị xác định theo giới hạn chảy hoặc theo điều kiện oằn.
- Phần sau chưa khóa.

## D. Lỗi in và điểm cần lưu ý

- **Pt (273)–(275) (tr.158):** đã soi ảnh, khớp (0,021 và 0,33 đúng như ảnh).
- **Pt (277)–(278) (tr.158):** đã soi ảnh, khớp.
- **Pt (279) và (280) (tr.159):** đã soi ảnh. Pt 279 có giới hạn trên `1,6·My`, đã sửa.
- **Pt (283) (tr.159):** đã soi ảnh: hệ số 1,0.
- **Pt (281) (tr.159):** `Mp = Fy·Zx ≤ 1,6·My`. Ghi nguyên văn.
- **Điều 12.2.2.4 (tr.158):** "Giá trị Mn ... chỉ hạn chế bằng 1,6 My khi sườn T chịu kéo và bằng My khi sườn T chịu nén." Ghi nguyên văn.
- **Điều 12.2.2.4 (tr.159):** chữ "kẹp đôi" trong bản in, khác "kép" ở tiêu đề. Ghi nhận.

## E. Chưa khóa (đợt sau)

- Điều 12.2.2.5 phần sau (tr.160), Điều 12.2.2.6 trở đi.
- Điều 12.2.3 (cấu kiện liên hợp chịu uốn, CFST, tr.160–165).
- Điều 12.3 (cắt cấu kiện liên hợp, tr.166).
- Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
