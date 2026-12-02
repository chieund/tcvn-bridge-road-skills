# Phần 3 — Tải trọng gió (TCVN 11823-3:2017, Điều 8)

Nguồn: `standards/tcvn-11823-2017-phan-03-tai-trong-va-he-so-tai-trong.pdf`.
Trang in = trang PDF + 1. Pt (16), (17), (18), Bảng 13, 14, 15 đã soi ảnh trang 32–36.
Hình 4 (đồ thị hệ số cản C_d) chưa số hóa; xem bản in tr.34.

## A. Tốc độ gió thiết kế — pt (16), Bảng 13, Bảng 14 (tr.32–33)

**pt (16):**

    V = V_B · S

- V: tốc độ gió thiết kế (m/s)
- V_B: tốc độ gió giật cơ bản trong 3 giây, chu kỳ xuất hiện 100 năm, theo vùng tính gió (Bảng 13)
- S: hệ số điều chỉnh đối với khu đất chịu gió và độ cao mặt cầu (Bảng 14)

**Bảng 13 — V_B theo vùng tính gió (TCVN 2737-1995):**

| Vùng tính gió | V_B (m/s) |
|---|---|
| I | 38 |
| II | 45 |
| III | 53 |
| IV | 59 |

Trong giai đoạn lắp ráp, có thể nhân V_B với **0,85**.

**Bảng 14 — Hệ số S theo độ cao mặt cầu so với mặt đất hoặc mặt nước:**

| Độ cao mặt cầu (m) | Lộ thiên hoặc mặt nước thoáng | Rừng hoặc nhà cửa có cây cối, nhà cao tối đa ~10 m | Nhà cửa, đa số nhà cao trên 10 m |
|---|---|---|---|
| 10 | 1,09 | 1,00 | 0,81 |
| 20 | 1,14 | 1,06 | 0,89 |
| 30 | 1,17 | 1,10 | 0,94 |
| 40 | 1,20 | 1,13 | 0,98 |
| 50 | 1,21 | 1,16 | 1,01 |

Bản in chỉ ghi các độ cao 10–50 m. Độ cao khác chưa có số trong bảng này.

## B. Gió ngang lên công trình WS — Điều 8.1.2.1, pt (17) (tr.33–34)

**pt (17):**

    P_D = 0,0006 · V² · A_t · C_d ≥ 1,8 · A_t     (kN)

- P_D: tải trọng gió ngang, đặt theo phương nằm ngang tại trọng tâm diện tích thích hợp
- V: tốc độ gió thiết kế theo pt (16) (m/s)
- A_t: diện tích kết cấu hay cấu kiện chịu gió ngang (m²)
- C_d: hệ số cản, lấy theo Hình 4

**Quy tắc diện tích A_t** (tính khi không có hoạt tải):
- Kết cấu phần trên có **lan can đặc**: diện tích gồm cả phần lan can đặc hứng gió; không cần xét lan can không hứng gió.
- Kết cấu phần trên có **lan can hở**: xét lan can hứng và không hứng gió riêng rẽ từng loại. Nếu có hơn hai lan can, chỉ xét lan can có ảnh hưởng lớn nhất về phương diện không che chắn.
- **Kết cấu nhịp kiểu dàn**: tính lực gió riêng cho từng bộ phận, cả phía hướng gió và phía khuất gió, không xét phần bao bọc.
- **Trụ**: không xét mặt che chắn.

**Hệ số cản C_d:**
- Kết cấu phần trên có mặt trước đặc, mép cạnh dốc đứng, không có góc vuốt đáy đáng kể: lấy C_d theo Hình 4. Hình 4 dùng tỷ số b/d (b: chiều rộng toàn cầu giữa các bề mặt lan can, mm; d: chiều cao kết cấu phần trên gồm cả lan can đặc, mm).
- Kết cấu phần trên dạng giàn, lan can và kết cấu phần dưới: lấy lực gió theo từng cấu kiện với C_d theo **Bảng 6 TCVN 2737:1995** hoặc tài liệu khác nếu có căn cứ khoa học.
- Các kết cấu phần trên khác: xác định C_d bằng thí nghiệm hầm gió.

**Ghi chú của Hình 4 (C_d):**
1. Giá trị trong Hình 4 giả thiết mặt hứng gió thẳng đứng và gió nằm ngang.
2. Mặt hứng gió xiên so với phương thẳng đứng: C_d có thể giảm 0,5% cho mỗi độ xiên, tối đa giảm 30%.
3. Mặt hứng gió có phần đứng và phần dốc: tính C_d cơ bản theo toàn chiều cao, giảm theo chú dẫn 2 cho từng mặt đứng, rồi cộng tải trọng gió của các phần.
4. Kết cấu phần trên được nâng cao: tăng C_d 3% cho mỗi độ nghiêng so với đường nằm ngang, tối đa 25%.
5. Gió xiên không quá 5° so với phương nằm ngang: tăng C_d 15%. Nếu góc xiên vượt 5°: chia C_d cho hệ số theo thí nghiệm.
6. Kết cấu phần trên được nâng cao đồng thời chịu gió xiên: lấy C_d theo khảo sát đặc biệt.

## C. Gió dọc — Điều 8.1.2.2 (tr.35)

- Mố, trụ, kết cấu phần trên dạng giàn hoặc có bề mặt cản gió lớn song song với tim dọc cầu: phải xét gió dọc, tính tương tự gió ngang theo Điều 8.1.2.1.
- Kết cấu phần trên có mặt trước đặc: gió dọc lấy bằng **0,25** lần gió ngang.
- Gió dọc và gió ngang đặt riêng rẽ từng trường hợp. Nếu cần, kiểm toán bằng hợp lực gió có xét các góc hướng gió trung gian (không vuông góc).

## D. Gió lên xe cộ WL — Điều 8.1.3, Bảng 15 (tr.35)

Khi có xe trên cầu, xét áp lực gió lên cả kết cấu và xe cộ.
- Gió lên xe cộ: dải lực di động, gián đoạn, **1,46 N/mm** theo phương vuông góc, đặt **cao 1800 mm** trên mặt đường, tác dụng vào kết cấu.
- Khi gió không vuông góc với kết cấu: thành phần vuông góc và song song lấy theo Bảng 15.

**Bảng 15 — Thành phần gió lên hoạt tải (N/mm):**

| Góc chéo (°) | Vuông góc (N/mm) | Song song (N/mm) |
|---|---|---|
| 0 | 1,46 | 0,00 |
| 15 | 1,28 | 0,18 |
| 30 | 1,20 | 0,35 |
| 45 | 0,96 | 0,47 |
| 60 | 0,50 | 0,55 |

Đặt tải gió ngang và dọc lên xe cộ cho từng trường hợp riêng rẽ. Khi cần, kiểm toán bằng hợp lực có xét góc gió trung gian.

## E. Gió thẳng đứng — Điều 8.2, pt (18) (tr.35–36)

**pt (18):**

    P_v = 0,00045 · V² · A_v     (kN)

- P_v: tải trọng gió thẳng đứng, đặt tại trọng tâm diện tích thích hợp
- V: tốc độ gió thiết kế theo pt (16) (m/s)
- A_v: diện tích phẳng của mặt cầu hay cấu kiện dùng để tính gió thẳng đứng (m²)

Điều kiện áp dụng (bản in, tr.35–36):
- Chỉ tính cho **TTGH cường độ III** và **TTGH sử dụng IV** (tên trạng thái theo bản in), không liên quan đến gió lên hoạt tải.
- Chỉ tính khi hướng gió vuông góc với trục dọc cầu.
- Đường lực đặt ở điểm **1/4 chiều rộng mặt cầu** về phía có gió, cùng với lực gió nằm ngang theo Điều 8.1.
- Có thể dùng pt (18) khi góc nghiêng của gió tác dụng vào kết cấu **không quá 5°**. Nếu vượt 5°, hệ số "nâng bốc" phải xác định bằng thí nghiệm.

⚠ Bản in ghi "Sử dụng IV" trong Điều 8.2. Chưa đối chiếu tên này với bảng tổ hợp tải (Bảng 3, Điều 4.1 Phần 3) để xác nhận; cần soi lại trước khi dùng.

## F. Mất ổn định đàn hồi khí động — Điều 8.3 (tr.36)

- **8.3.1**: hiệu ứng đàn hồi khí động xét trong thiết kế cầu và bộ phận nhạy cảm với gió. Tỷ lệ chiều dài nhịp / chiều rộng hoặc chiều cao **vượt 30** được coi là nhạy cảm với gió. Dao động dây cáp do gió và mưa cũng phải xét.
- **8.3.2**: xét hiện tượng đàn hồi khí của kích thích do gió xoáy, rung giật, rung chao đảo hoặc rung lệch tăng dần khi phù hợp.
- **8.3.3**: cầu và bộ phận kết cấu (kể cả dây cáp) phải thiết kế không hỏng do mỏi dưới dao động gió xoáy hoặc giật. Cầu không bị xoắn vặn và chịu được dao động ngang gây thảm họa khi gió có vận tốc **lớn hơn 1,2 lần** vận tốc thiết kế có thể tác động đến chiều cao mặt cầu.
- **8.3.4**: có thể dùng thí nghiệm hầm gió cho mặt cắt đại diện để thỏa mãn 8.3.2 và 8.3.3.

## G. Phạm vi của file này

- Điều 8.1.1 (tổng quát) và 8.1.2 đã khóa đầy đủ công thức và bảng số; Hình 4 chỉ có ghi chú.
- `phan-2-3-tai-trong.md` mục H có tóm tắt gió lên hoạt tải (WL). File này ghi chi tiết hơn theo bản in; chưa đối chiếu lại mục H với file này.
- Điều 9 (động đất EQ): `phan-3-dong-dat.md`.
