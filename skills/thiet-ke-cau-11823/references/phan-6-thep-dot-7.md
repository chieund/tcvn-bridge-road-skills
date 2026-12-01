# Phần 6 — Kết cấu thép, đợt 7 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 7 khóa: Điều 9.4.1.2 (sức kháng ổn định đàn hồi chịu uốn, pt 25) và Điều 9.4.1.3 (chịu xoắn và xoắn uốn, pt 26–34).
> Đợt 1–6: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-6.md`.
> CHƯA khóa: Bảng 10 (xác định Pn theo dạng mất ổn định, tr.79–80), Điều 9.4.2 (hệ số Q, pt 35–37, Bảng 11), Điều 9.4.3–9.4.4, Điều 9.5–9.6, Điều 6.1 (mỏi), Điều 10–14.
> Đã soi ảnh: tr.81 (pt 25–31), tr.82 (pt 32–34). Bảng 10 (tr.79–80) chỉ có text, chưa khóa.

## A. Ổn định đàn hồi chịu uốn — Điều 9.4.1.2 (tr.81)

Pt (25). Đã soi ảnh:

`Pe = π²·E / (K·ℓ / rs)² · Ag` (pt 25)

Trong đó:
- Ag: diện tích mặt cắt ngang nguyên (mm²). Bản in ghi As trong danh sách ký hiệu, công thức dùng Ag. Xem mục E.
- K: hệ số chiều dài có hiệu theo Điều 6.2.5 Phần 4.
- ℓ: chiều dài không giằng trong mặt phẳng mất ổn định (mm). Bản in ghi "λ" trong danh sách ký hiệu, công thức dùng ℓ. Xem mục E.
- rs: bán kính hồi chuyển theo mặt phẳng mất ổn định (mm).

## B. Ổn định đàn hồi chịu xoắn và xoắn uốn — Điều 9.4.1.3 (tr.81–82)

B.1 Mặt cắt hở đối xứng kép. Pt (26). Đã soi ảnh:

`Pe = [π²·E·Cw / (Kz·ℓz)² + G·J] · Ag / (Ix + Iy)` (pt 26)

Trong đó:
- Ag: diện tích mặt cắt ngang nguyên (mm²).
- Cw: hằng số xoắn vênh (mm⁶).
- G: mô đun đàn hồi chống cắt của thép, bằng 0,385·E (MPa).
- Ix, Iy: mô men quán tính quanh trục khỏe và trục yếu (mm⁴). Bản in ghi "mmm4", xem mục E.
- J: hằng số xoắn St. Venant (mm⁴).
- Kz·ℓz: chiều dài có hiệu mất ổn định xoắn (mm).

B.2 Mặt cắt hở đối xứng đơn, trục y là trục đối xứng. Pt (27)–(31). Đã soi ảnh:

`Pe = [(Pey + Pez) / (2H)] · [1 − √(1 − 4·Pey·Pez·H / (Pey + Pez)²)]` (pt 27)

`H = 1 − y0² / r0²` (pt 28)

`Pey = π²·E / (Ky·ℓy / ry)² · Ag` (pt 29)

`Pez = [π²·E·Cw / (Kz·ℓz)² + G·J] · (1 / r0²)` (pt 30)

`r0² = y0² + (Ix + Iy) / Ag` (pt 31)

Trong đó:
- Ky·ℓy: chiều dài để xét ổn định uốn quanh trục y (mm).
- r0: bán kính quán tính cực quanh tâm cắt (mm).
- ry: bán kính quán tính quanh trục y (mm).
- y0: khoảng cách dọc theo trục y giữa tâm cắt và trọng tâm mặt cắt (mm).

B.3 Mặt cắt hở không đối xứng. Pt (32)–(34). Đã soi ảnh:

Sức kháng ổn định đàn hồi tới hạn chịu xoắn uốn lấy giá trị nghiệm nhỏ nhất của phương trình bậc ba:

`(Pe − Pex)(Pe − Pey)(Pe − Pez) − Pe²·(Pe − Pey)·(x0 / r0)² − Pe²·(Pe − Pex)·(y0 / r0)² = 0` (pt 32)

`Pex = π²·E / (Kx·ℓx / rx)² · Ag` (pt 33)

`r0² = x0² + y0² + (Ix + Iy) / Ag` (pt 34)

Trong đó:
- Kx·ℓx: chiều dài có hiệu xét mất ổn định uốn quanh trục x (mm).
- rx: bán kính quán tính quanh trục x (mm).
- x0: khoảng cách dọc theo trục x giữa tâm cắt và trọng tâm mặt cắt (mm).

## C. Lỗi in và điểm cần lưu ý

- **Danh sách ký hiệu pt 25 (tr.81):** ghi "As" và "λ", trong khi công thức dùng "Ag" và "ℓ". Đã dùng theo công thức.
- **Danh sách ký hiệu pt 26 (tr.81):** ghi "mmm4" cho đơn vị Ix, Iy. Hiểu là mm⁴.
- **Pt 32 (tr.82):** bản in yêu cầu lấy nghiệm nhỏ nhất của phương trình bậc ba.

## D. Chưa khóa (đợt sau)

- Bảng 10 (tr.79–80): cách chọn dạng mất ổn định và phương trình Pe cho từng mặt cắt. Bảng có nhiều ô và chú thích viết tắt (FB, TB, FTB, FLB, WLB, LB, SLB, LLB, NA). Cần soi ảnh tr.79–80 trước khi khóa.
- Điều 9.4.2 (chi tiết không mảnh và mảnh, pt 35–37, Bảng 11, tr.82–87).
- Điều 9.4.3 (cấu kiện tổ hợp, tr.87–90), 9.4.4 (thép góc, tr.90).
- Điều 9.5 (cấu kiện liên hợp, tr.90–92), 9.6 (ống thép nhồi bê tông CFST, tr.92–95).
- Điều 6.1 (mỏi), Điều 10–14.

## E. Ghi chú sử dụng

- Mọi đại lượng bán kính quán tính r có thể nhầm giữa rs (theo mặt phẳng mất ổn định), ry, rx, r0. Dùng đúng ký hiệu theo pt đang áp dụng.
- Trước khi dùng pt 25–34 với số liệu thật, nên kiểm tra đơn vị: Ag (mm²), ℓ (mm), Cw (mm⁶), J và Ix, Iy (mm⁴).
