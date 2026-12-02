# Phần 6 — Thép hình I, U và thép góc đơn (Điều 12.2.2.1, 12.2.2.5–12.2.2.7) (đợt 30, TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 30 khóa (đã soi ảnh tr.160–162 ngày 2026-12-02, pt 285–299): Điều 12.2.2.1 phần cuối (oằn xoắn ngang thép hình I, pt 285–292, tr.160), Điều 12.2.2.5 phần cuối (thép hình U, pt 293–296, tr.161), Điều 12.2.2.6 (thép góc đơn, tr.161), Điều 12.2.2.7 (thép thanh chữ nhật và thép tròn đặc, pt 297–299, tr.161–162).
> Đợt 1–29: `phan-6-thep-01-vat-lieu-chot-phi.md` … `phan-6-thep-29-ong-tron-thep-tgoc.md`.
> Pt 285 và 287 có chỗ bản in đáng ngờ, ghi nguyên văn và đánh dấu ⚠ ở mục A.
> Phần tiếp theo: Điều 12.2.2.7 phần cuối và 12.2.3 (pt 300–312) ở `phan-6-thep-31-thep-boc-be-tong-cfst.md`. Các Điều khác: xem bản đồ Phần 6 ở mục F.

## A. Oằn xoắn ngang của thép hình I không liên hợp — Điều 12.2.2.1 (tiếp, tr.160). Đã soi ảnh tr.160.

- Zx: mô men tĩnh mặt cắt dẻo quanh trục x (mm³) (dòng đầu tr.160, phần cuối định nghĩa của pt trước).

Khi chiều dài không có giằng Lb lớn hơn Lp, phải kiểm tra khả năng oằn xoắn ngang. Sức kháng uốn danh định:

- Nếu `Lb ≤ Lf` (nguyên văn bản in), pt (285):

  `Mn = Cb·[(Mp − 0,7·Fy·Sx)·((Lb − Lp) / (Lr − Lp))] ≤ Mp` (pt 285, nguyên văn bản in)

  ⚠ Bản in thiếu số hạng `Mp −` ở đầu ngoặc vuông. Dạng của AASHTO 6.12.2.2.1 là `Mn = Cb·[Mp − (Mp − 0,7·Fy·Sx)·((Lb − Lp)/(Lr − Lp))] ≤ Mp`; dạng in cho Mn = 0 khi Lb = Lp, không liên tục với Mn = Mp ở vùng Lb ≤ Lp. Điều kiện in `Lb ≤ Lf` cũng nghi là `Lb ≤ Lr` (Lf không được định nghĩa; nhánh sau là `Lb > Lr`).

- Nếu `Lb > Lr`, pt (286): `Mn = Fcr·Sx ≤ Mp`.

Trong đó:
- Fcr: ứng suất đàn hồi oằn xoắn ngang (MPa), pt (287):

  `Fcr = [Cb·π²·E / (Lb / rls)²] · √(1 + 0,078·(J·c / (Sx·h0))·(Lb / rLS)²)` (pt 287)

  ⚠ Bản in ghi `rls` ở mẫu số và `rLS` trong căn; cả hai không có trong danh sách ký hiệu (danh sách chỉ có Rts). Theo AASHTO đây là `rts` (pt 292).

- `c = (h0 / 2)·√(Iy / Cw)` (pt 288).
- Cw: hằng số xoắn vênh (mm⁶), pt (289):

  `Cw = (tf·b³·h0² / 12)·((3·b·tf + 2·h0·tw) / (6·b·tf + 2·h0·tw))` (pt 289)

- Lp: chiều dài không giằng giới hạn để đạt được sức kháng uốn danh định Mp dưới điều kiện uốn dải đều (mm), pt (290):

  `Lp = 1,78·ry·√(E / Fy)` (pt 290)

- Lr: chiều dài không giằng giới hạn để bắt đầu đạt tới chảy danh định dưới tác dụng của mô men uốn dải đều có xét đến ứng suất dư của cánh chịu nén (mm), pt (291):

  `Lr = 1,95·rts·(E / (0,7·Fy))·√(J·c / (Sx·h0))·√(1 + √(1 + 6,76·((0,7·Fy / E)·(Sx·h0 / (J·c)))²))` (pt 291)

- rts, pt (292): `rts² = √(Iy·Cw) / Sx` (pt 292).

Ký hiệu chung (tr.160):
- Cb: hệ số điều chỉnh gradient mô men theo Điều A3.3 Phụ lục A.
- Lb: chiều dài không giằng (mm).
- b: khoảng cách giữa đầu mút của cánh và đường tim bản bụng (mm).
- h0: khoảng cách giữa các trọng tâm bản cánh (mm).
- Iy: mô men quán tính quanh trục y (mm⁴).
- J: hằng số xoắn St. Venant (mm⁴).
- Rts (bản in viết hoa, là rts): bán kính quán tính để xác định Lr (mm).
- Ry (bản in viết hoa, là ry trong pt 290): bán kính quán tính quanh trục y (mm).
- Sx: mô men tĩnh mặt cắt đàn hồi quanh trục x (mm³).
- tf: chiều dày bản cánh (mm). Với thép hình U cán, lấy theo chiều dày trung bình.
- tw: chiều dày bản bụng (mm).

## B. Thép hình U — phần cuối của Điều 12.2.2.5 (tr.161)

- Khi thép hình U chịu uốn quanh trục yếu hoặc trục y: sức kháng uốn danh định xác định theo Điều 12.2.2.1. Không được vượt `1,6·Fy·Sy`, với Sy mô men tĩnh mặt cắt dẻo quanh trục y.
- Độ mảnh bản cánh λf của thép hình U cán hoặc làm bằng thép bản uốn phải thỏa, pt (293):

  `λf ≤ λpf` (pt 293)

  Trong đó:
  - `λf = bf / tf` (độ mảnh bản cánh thép hình U).
  - `λpf = 0,38·√(E / Fy)` (pt 294).

- Độ mảnh bản bụng của thép hình U cán hoặc làm bằng thép bản uốn phải thỏa, pt (295):

  `D / tw ≤ λpw` (pt 295)

  Trong đó: `λpw = 3,76·√(E / Fy)` (pt 296). Ghi nguyên văn bản in.

  D: chiều cao bản bụng (mm). tw: chiều dày bản bụng (mm).

## C. Thép góc đơn — Điều 12.2.2.6 (tr.161)

- Không dùng thép góc đơn làm cấu kiện chịu uốn thuần túy.
- Thép góc đơn chịu nén dọc trục kết hợp uốn: thiết kế theo Điều 9.4.4.

## D. Thép thanh mặt cắt chữ nhật và thép tròn đặc — Điều 12.2.2.7 (tr.161–162)

D.1 Sức kháng uốn danh định lấy giá trị nhỏ hơn giữa giới hạn chảy và oằn xoắn ngang (khi thích hợp).

D.2 Theo điều kiện chảy, pt (297), đã soi ảnh tr.161 (áp dụng cho thanh chữ nhật uốn quanh trục khỏe và thanh tròn đặc, `Lb·d/t² ≤ 0,08·E/Fy`):

`Mn = Mp = Fy·Z ≤ 1,6·My` (pt 297)

Trong đó:
- d: chiều cao thanh mặt cắt chữ nhật (mm).
- Fy: cường độ chảy tối thiểu quy định (MPa).
- Lb: chiều dài không giằng đỡ chống chuyển vị ngang hoặc quay (mm).
- Mp: mô men dẻo (N·mm). My: mô men chảy (N·mm).
- t: bề rộng của thanh mặt cắt chữ nhật song song với trục uốn (mm).
- Z: mô men tĩnh mặt cắt dẻo (mm³).

D.3 Oằn xoắn ngang của thanh chữ nhật uốn quanh trục chính:
- Với điều kiện `0,08·E/Fy < Lb·d / t² ≤ 1,9·E/Fy`, pt (298), đã soi ảnh tr.162:

  `Mn = Cb·[1,52 − 0,274·(Lb·d / t²)·(Fy / E)]·My ≤ Mp` (298)

  ⚠ Ảnh ghi `(Fy/E)` trong ngoặc vuông, không phải căn. Bản ghi cũ dùng `√(Fy/E)` là sai và đã được thay.

- Nếu `Lb·d / t² > 1,9·E/Fy`: `Mn = Fcr·Sx ≤ Mp` (299), với `Fcr = 1,9·E·Cb / (Lb·d / t²)` (MPa), đã soi ảnh tr.162.

## F. Phần tiếp theo

- Điều 12.2.2.7 phần cuối và 12.2.3 (pt 300–312) ở `phan-6-thep-31-thep-boc-be-tong-cfst.md`.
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
