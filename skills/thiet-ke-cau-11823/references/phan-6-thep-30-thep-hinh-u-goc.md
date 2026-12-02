# Phần 6 — Thép hình I, U và thép góc đơn (Điều 12.2.2.1, 12.2.2.5–12.2.2.7) (đợt 30, TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 30 khóa (đã soi ảnh tr.160–162 ngày 2026-12-02, pt 285–299): Điều 12.2.2.1 phần cuối (oằn xoắn ngang thép hình I, pt 285–292, tr.160), Điều 12.2.2.5 phần cuối (thép hình U, pt 293–296, tr.161), Điều 12.2.2.6 (thép góc đơn, tr.161), Điều 12.2.2.7 (thép thanh chữ nhật và thép tròn đặc, pt 297–299, tr.161–162).
> Đợt 1–29: `phan-6-thep-01-vat-lieu-chot-phi.md` … `phan-6-thep-29-ong-tron-thep-tgoc.md`.
> Pt 285 và 287 có chỗ bản in đáng ngờ, ghi nguyên văn và đánh dấu ⚠ ở mục A.
> CHƯA khóa: Điều 12.2.2.8 trở đi (tr.162–), Điều 12.2.3 (cấu kiện liên hợp chịu uốn và CFST, tr.163–165), Điều 12.3 (cắt liên hợp, tr.166), Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.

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

## F. Chưa khóa (đợt sau)

- Điều 12.2.2.7 phần còn lại và Điều 12.2.2.8 trở đi (tr.162).
- Điều 12.2.3 (cấu kiện liên hợp chịu uốn và CFST, tr.163–165).
- Điều 12.3 (cắt cấu kiện liên hợp, tr.166).
- Điều 13 (tr.167–191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
