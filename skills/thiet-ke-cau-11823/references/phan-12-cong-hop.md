# Phần 12 — Cống hộp kim loại bản mỏng, Điều 9 (tr.34–40)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 12_Ket-cau-vui-va-ao-ham.pdf`. Link: `nguon-chuan.md`.
> Phạm vi file này: Điều 9.1 (tổng quát, sườn tăng cường), 9.2 (tải trọng), 9.3 (TTGH sử dụng), 9.4 (sức kháng: mô men tĩnh tải và hoạt tải, mô men dẻo, hệ số đất phủ, phản lực móng, bản giảm tải), 9.5 (thi công), Bảng 7–13, Hình 6–7.
> Đợt trước: `phan-12-tong-quat.md` (Điều 1–6), `phan-12-cong-kim-loai.md` (Điều 6.8–7), `phan-12-ban-mong-nhip-lon.md` (Điều 8).
> Trạng thái kiểm chứng: Bảng 7, 8, 9, 10, 11, 12, 13, pt (12)–(22) đã soi ảnh tr.35–40. Điều 9.1, 9.2–9.4.1 chép từ text, đã soi ảnh tr.35–36 (văn xuôi khớp). Hình 6, 7 là sơ đồ.
> Phần này đã khóa theo phạm vi ghi trong dòng "Phạm vi" và các file Phần 12 liên kết. Tình trạng toàn Phần 12 xem `SKILL.md` mục 2 và 7.

## A. Tổng quát và sườn tăng cường — Điều 9.1 (tr.34–35)

- Phương pháp thiết kế trong Điều này giới hạn cho lớp đất phủ dày **430 đến 1500 mm**.
- Quy định áp dụng cho cống hộp bằng kim loại (cống hộp bản mỏng). Điều 7 và 8 không áp dụng cho cống hộp, trừ khi ghi rõ.
- Nếu có sườn tăng cường để tăng sức kháng uốn và khả năng chịu mô men của bản: thanh tăng cường ngang làm bằng mặt cắt thép hoặc nhôm uốn theo bản kết cấu. Sườn bắt bu lông vào bản để tạo sức kháng uốn của mặt cắt liên hợp. Cự ly giữa các sườn không nên vượt quá **600 mm** ở đỉnh và **1370 mm** ở thành cống. Mối nối sườn đủ khả năng làm việc tới sức kháng uốn giới hạn chảy tại mối nối.

## B. Tải trọng và TTGH sử dụng — Điều 9.2–9.3 (tr.35)

- Hoạt tải thiết kế theo Điều 6.1 Phần 3.
- Tỷ trọng đất lấp khác với **1900 kg/m³** có thể theo Điều 9.4.2.
- Không cần áp dụng TTGH sử dụng trong thiết kế cống hộp.

## C. Sức kháng của kết cấu — Điều 9.4 (tr.35–40)

### C.1 Tổng quát — Điều 9.4.1 (tr.35–36)
- Sức kháng của cống hộp bằng tấm lượn sóng xác định ở TTGH cường độ theo Điều 5.3, 5.4, 5.5 và các yêu cầu ở đây.
- Mặt cắt cống hộp quy định ở Hình 6 với yêu cầu kích thước hình học theo **Bảng 7**. Áp dụng đặc trưng cơ lý của tấm kim loại lượn sóng cho trong Bảng A10.

**Bảng 7 — Yêu cầu kích thước hình học cống hộp** (đã soi ảnh tr.35)

| Thông số | Giới hạn |
|---|---|
| Nhịp S | 2670 mm đến 7750 mm |
| Chiều cao R | 760 mm đến 3200 mm |
| Bán kính đỉnh rc | ≤ 7560 mm |
| Bán kính hông rh | ≥ 760 mm |
| Góc hông cong Δ | 50° đến 70° |
| Chiều dài chân D (đo từ đáy bản, có thể thay đổi) | 120 mm đến 1800 mm |
| Chiều dài tối thiểu của sườn ở chân L | nhỏ hơn 480 mm hoặc (D − 5) mm hoặc đến 75 mm trên đỉnh chân móng bê tông |

- Sức kháng uốn của cống hộp bản lượn sóng: xác định bằng cường độ chảy theo quy định của tấm kim loại lượn sóng.
- Sức kháng uốn của cống hộp bằng tấm lượn sóng có sườn tăng cứng: xác định bằng giá trị giới hạn chảy quy định của cả sườn và vỏ lượn sóng. Chỉ dùng trị số tính toán sau khi khẳng định bằng thí nghiệm uốn đại diện. Mối nối sườn đủ khả năng làm việc tới sức kháng uốn dẻo theo yêu cầu tại mối nối.

### C.2 Mô men do tải trọng tính toán — Điều 9.4.2 (tr.36–37)

Mô men do tĩnh tải chưa có hệ số ở phần hông và đỉnh vòm của cống hộp kim loại:

`Mdl = (g × 10⁹) · γS · { S³ · [0,0053 − 7,87×10⁻⁷ · (S − 3660)] + 0,053 · (H − 427) · S² }` (12)

Mô men do hoạt tải:

`Mll = Cll · K1 · S / (300·K2)` (13)

Trong đó:
- `Mdl` tổng mô men tĩnh tải danh định ở đỉnh hộp và bên hông (N·mm/mm);
- `Mll` tổng mô men hoạt tải danh định ở đỉnh và bên hông (N·mm/mm);
- `S` khẩu độ cống hộp (mm);
- `γS` tỷ trọng đất (kg/m³);
- `H` chiều cao phần phủ lấp tính từ đường tên cống hộp đến đỉnh mặt đường (mm);
- `Cll` hệ số điều chỉnh hoạt tải = `C1·C2·AL`;
- `AL` tổng tải trọng trục trong nhóm trục (N);
- `C1` = 1,0 đối với trục đơn; `0,5 + S/15000 ≤ 1,0` đối với trục đôi;
- `C2` hệ số điều chỉnh đối với số bánh xe trên một trục thiết kế theo **Bảng 8**.

Hệ số `K1`:

`K1 = 0,08 / (H/S)^0,2` khi 2400 ≤ S ≤ 6000 (14)

`K1 = [0,08 − 6,6×10⁻⁶·(S − 6000)] / (H/S)^0,2` khi 6000 ≤ S ≤ 8000 (15)

Hệ số `K2`:

`K2 = 5,8×10⁻⁶·H² − 0,0013·H + 5,05` khi 400 ≤ H ≤ 900 (16)

`K2 = 0,0062·H + 3` khi 900 ≤ H ≤ 1500 (17)

**Bảng 8 — Hệ số điều chỉnh C2 theo số bánh xe trên mỗi trục** (đã soi ảnh tr.37)

| Số bánh xe trên nhóm trục quy ước | 400 mm | 600 mm | 900 mm | 1500 mm |
|---|---|---|---|---|
| 2 | 1,18 | 1,21 | 1,24 | 1,02 |
| 4 | 1,00 | 1,00 | 1,00 | 1,00 |
| 8 | 0,63 | 0,70 | 0,82 | 0,93 |

(Cột đầu là chiều dày đắp phủ H, mm.)

- Mô hình xe tải thiết kế (Điều 6.1.2.2 Phần 3) giả thiết có 4 bánh xe trên một trục. Mô hình xe trục đôi thiết kế (Điều 6.1.2.3 Phần 3) là nhóm 2 trục với 4 bánh xe trên mỗi trục.
- Các mô men tính toán `Mdlu` và `Mllu` dùng cho các pt của Điều 9.4.3, theo Bảng 3 Phần 3, nhưng hệ số hoạt tải để tính `Mllu` lấy bằng **2,0**. Phản lực tính toán xác định bằng cách đưa vào hệ số phản lực theo Điều 9.4.5.

### C.3 Sức kháng mô men dẻo — Điều 9.4.3 (tr.37–38)

Sức kháng mô men dẻo của đỉnh hộp `Mpc` và của hông hộp `Mph` không nhỏ hơn tổng theo tỷ lệ của mô men tĩnh và hoạt tải đã điều chỉnh:

`Mpc ≥ CH · Pc · [Mdlu + Mllu]` (18)

`Mph ≥ CH · [1 − Pc] · [Mdlu + Rh·Mllu]` (19)

Trong đó:
- `CH` hệ số lớp đất phủ ở đỉnh theo Điều 9.4.4;
- `Pc` phạm vi cho phép phần tỷ lệ tổng mô men đỉnh cống chịu, theo Bảng 9;
- `Rh` trị số hệ số chiết giảm mô men ở hông, theo Bảng 10;
- `Mdlu` mô men tính toán do tĩnh tải theo Điều 9.4.2 (N·mm);
- `Mllu` mô men tính toán do hoạt tải theo Điều 9.4.2 (N·mm).

**Bảng 9 — Trị số tỷ lệ mô men ở đỉnh Pc** (đã soi ảnh tr.37)

| Nhịp (mm) | Phạm vi cho phép của Pc |
|---|---|
| < 3000 | 0,55 – 0,70 |
| 3000 – 4500 | 0,50 – 0,70 |
| 4500 – 6000 | 0,45 – 0,70 |
| 6000 – 8000 | 0,45 – 0,60 |

**Bảng 10 — Trị số giảm mô men ở hông RH** (đã soi ảnh tr.38)

| Chiều cao lớp đất phủ (mm) | 400 | 600 | 900 | 1200 – 1500 |
|---|---|---|---|---|
| Rh | 0,66 | 0,74 | 0,87 | 1,00 |

### C.4 Hệ số đất phủ ở đỉnh CH — Điều 9.4.4 (tr.38)
- Chiều dày lớp đất phủ ≥ **1000 mm**: `CH = 1,0`.
- Chiều dày lớp phủ trên đỉnh từ **420 đến 1000 mm**:

  `CH = 1,15 − (H − 420) / 4200` (20)

  - `H` chiều cao lớp phủ trên đỉnh (mm).

### C.5 Phản lực móng — Điều 9.4.5 (tr.38)

`V = g·γs · [Hs / 2,0 + S² / 40,0] × 10⁻⁹ + AL / [2440 + 2(H + R)]` (21)

- `g` gia tốc trọng trường (m/s²);
- `V` phản lực móng chưa tính với hệ số (N/mm);
- `γs` tỷ trọng đất lấp (kg/m³);
- `H` chiều cao lớp phủ trên đỉnh (mm);
- `R` chiều cao cống (mm);
- `S` chiều dài nhịp (mm);
- `AL` tổng tải trọng trục (N).

### C.6 Bản bê tông giảm tải — Điều 9.4.6 (tr.38–39)
- Có thể đặt bản bê tông trên lớp đất bao để giảm mô men uốn trong cống hộp kim loại. Bản giảm tải không tiếp xúc với đỉnh cống (Hình 7).
- Chiều dài bản lớn hơn khẩu độ cống ít nhất **600 mm** và đủ để nhô khỏi mỗi bên hông cống **300 mm**. Đặt suốt chiều rộng chịu tải trọng xe.
- Chiều dày bản giảm tải BTCT:

  `t = tb · RAL · Rc · Rf` (22)

  - `t` chiều dày tối thiểu của bản (mm);
  - `tb` chiều dày cơ bản của bản theo **Bảng 11** (mm);
  - `RAL` hệ số điều chỉnh tải trọng trục, **Bảng 12**;
  - `Rc` hệ số điều chỉnh cường độ bê tông, **Bảng 13**;
  - `Rf` = **1,2** cho kết cấu hộp có nhịp nhỏ hơn 8000 mm.

**Bảng 11 — Chiều dày cơ bản của bản tb (mm)** (đã soi ảnh tr.39; cột: độ chặt tương đối % của tỷ trọng khô tối đa theo AASHTO)

| Phân loại thống nhất của nền đất dưới bản | 100 % | 95 % | 90 % |
|---|---|---|---|
| GW, GP, SW, SP hoặc SM | 190 | 200 | 220 |
| SM-SC hoặc SC | 200 | 220 | 230 |
| ML hoặc CL | 220 | 230 | 240 |

**Bảng 12 — Hệ số điều chỉnh tải trọng trục RAL** (đã soi ảnh tr.39)

| Tải trọng trục đơn (N) | RAL |
|---|---|
| 45 000 | 0,6 |
| 90 000 | 0,8 |
| 135 000 | 0,97 |
| 142 000 | 1,00 |
| 128 000 | 1,05 |
| 200 000 | 1,10 |
| 222 000 | 1,15 |

**Bảng 13 — Hệ số điều chỉnh cường độ bê tông Rc** (đã soi ảnh tr.40)

| f'c (MPa) | 21 | 24 | 28 | 31 | 34 | 38 | 41 |
|---|---|---|---|---|---|---|---|
| Rc | 1,19 | 1,15 | 1,10 | 1,05 | 1,01 | 0,97 | 0,94 |

- Hình 7 (tr.39): cống hộp kim loại có bản giảm tải bằng bê tông, khoảng cách tối thiểu 300 mm (sơ đồ).

## D. Thi công — Điều 9.5 (tr.40)
Hồ sơ thiết kế quy định thi công và lắp đặt theo đúng Phần 26 "Cống kim loại" của Tiêu chuẩn kỹ thuật thi công cầu AASHTO LRFD.

## E. Lỗi in và điểm cần lưu ý

- **Pt (21) (tr.38):** ảnh ghi `Hs` trong số hạng thứ nhất, danh mục biến ghi `H`. ⚠ Có thể là lỗi ký hiệu; không tự sửa, cần đối chiếu.
- **Bảng 12 (tr.39):** thứ tự tải trọng trục không đơn điệu: 142 000 N → 1,00 nhưng 128 000 N → 1,05. ⚠ Ghi nguyên văn theo bản in, cần đối chiếu với nguồn gốc (Duncan và cộng sự 1985).
- **Pt (12) (tr.36):** ảnh ghi `(g × 10⁹)` trước `γS`. Ghi nguyên văn.
- **Điều 9.4.4 (tr.38):** công thức `CH` là `1,15 − (H−420)/4200` theo ảnh; ghi nguyên văn.

## Trạng thái phần tiếp theo

- Các điều tiếp theo đã khóa ở file Phần 12 khác, xem `SKILL.md` mục 2 và 7.
