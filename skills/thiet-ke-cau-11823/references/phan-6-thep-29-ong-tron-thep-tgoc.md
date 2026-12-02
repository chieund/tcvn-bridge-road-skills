# Phần 6 — Ống tròn, thép T và thép góc kép (Điều 12.2.2.3–12.2.2.5) (đợt 29, TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 29 khóa (đã soi ảnh tr.158–159 cho pt 273–283): Điều 12.2.2.3 phần cuối (ống tròn, pt 273–275, tr.158), Điều 12.2.2.4 (thép T và thép góc kép chịu tải trong mặt phẳng đối xứng, pt 276–283, tr.158–159), Điều 12.2.2.5 (thép hình U, phần đầu, tr.159).
> Đợt 1–28: `phan-6-thep-01-vat-lieu-chot-phi.md` … `phan-6-thep-28-ong-tron-khong-lien-hop.md`.
> Phần tiếp theo: Điều 12.2.2.5 phần cuối, 12.2.2.6–12.2.2.7 (pt 293–299) ở `phan-6-thep-30-thep-hinh-u-goc.md`. Các Điều khác: xem bản đồ Phần 6 ở mục E.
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
- Phần sau (pt 293–296): `phan-6-thep-30-thep-hinh-u-goc.md`.

## E. Phần tiếp theo

- Điều 12.2.2.5 phần cuối, 12.2.2.6–12.2.2.7 (pt 293–299) ở `phan-6-thep-30-thep-hinh-u-goc.md`.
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
