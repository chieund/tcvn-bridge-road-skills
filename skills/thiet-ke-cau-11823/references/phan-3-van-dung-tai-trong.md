# Phần 3 — Vận dụng tải trọng: kết cấu vùi, bản mặt cầu, mỏi, đường sắt, bộ hành (TCVN 11823-3:2017, Điều 6.1.2.6, 6.1.3.3–6.1.7)

Nguồn: `standards/tcvn-11823-2017-phan-03-tai-trong-va-he-so-tai-trong.pdf`.
Trang in = trang PDF + 1. Bảng 8, pt (3)–(10) đã soi ảnh trang 22–24; Bảng 9, pt (11), 6.1.3.4, 6.1.4, 6.1.6 đã soi ảnh trang 26–27.
Phần cuối 6.1.3.1 và toàn bộ 6.1.3.3 đã soi ảnh tr.25–26 ngày 2026-12-02.

## A. Phân bố hoạt tải qua đất đắp — Điều 6.1.2.6 (tr.22–24)

### A.1 Phạm vi (Điều 6.1.2.6.1)
- **Cống đơn**: chiều dày đất đắp > 2400 mm **và** > chiều dài nhịp cống → có thể bỏ qua hoạt tải.
- **Cống nhiều nhịp**: bỏ qua hoạt tải khi đất đắp dày hơn khoảng cách giữa các mặt trong của hai tường biên.
- Đất đắp **< 600 mm**: hoạt tải phân bố trên bản nắp cống hộp và cống tròn BTCT theo Điều 6.2.10 Phần 4.
- Cống tròn BTCT có đất đắp từ **300 mm đến dưới 600 mm**: thiết kế theo chiều dày đất đắp 300 mm.
- Cống tròn BTCT có đất đắp **< 300 mm**: tính bằng phương pháp chính xác hơn.
- Cống tròn không phải BTCT có đất đắp **> 300 mm**, cống hộp, cống vòm và ống bê tông có đất đắp **≥ 600 mm**: tải bánh xe phân bố đều trên hình chữ nhật có cạnh bằng vệt lốp (6.1.2.5), nhân với hệ số LLDF (Bảng 8).
- Có thể dùng phương pháp chính xác hơn.
- Khi mô men do hoạt tải và xung kích tính theo phân bố qua đất đắp lớn hơn mô men tính theo Điều 6.2.1 và 6.3.2 Phần 4, dùng mô men theo Điều này.

### A.2 Bảng 8 — Hệ số phân bố hoạt tải LLDF (tr.23)

| Loại kết cấu | LLDF (ngang hoặc song song nhịp) |
|---|---|
| Ống cống BTCT có đất đắp ≥ 600 mm | 1,15 cho đường kính ≤ 600 mm; 1,75 cho đường kính ≥ 2400 mm; nội suy tuyến tính giữa hai giá trị |
| Tất cả loại cống khác và kết cấu vùi trong đất | 1,15 |

### A.3 Diện tích vệt phân bố — pt (3)

    A_LL = l_w · w_w     (mm²)

l_w và w_w xác định theo Điều 6.1.2.6.2 (xe chạy song song khẩu độ) và 6.1.2.6.3 (vuông góc).

### A.4 Xe chạy song song khẩu độ nhịp cống — pt (4)–(6) (tr.23–24)

Chiều sâu tương tác theo phương vuông góc với nhịp, **pt (4)**:

    H_int-t = (s_w − w_i − 0,06·D_i) / LLDF

Trong đó (bản in):
- s_w: cự ly bánh xe = **1800 mm**
- w_t: chiều rộng vệt lốp = **510 mm**
- D_i: đường kính trong hoặc nhịp tịnh của cống (mm)
- LLDF: theo Bảng 8
- H: chiều dày đất đắp trên cống (mm)

Khi **H < H_int-t**, **pt (5)**:

    w_w = w_i + LLDF(H) + 0,06·D_i

Khi **H ≥ H_int-t**, **pt (6)**:

    w_w = w_i + s_w + LLDF(H) + 0,06·D_i

⚠ Trong ảnh tr.23 ký hiệu là "LLDF(H)". Bản in không cho biết đây là tích LLDF·H hay hàm LLDF theo H. Khi tính, phải xác nhận lại với tài liệu khác trước khi dùng.

### A.5 Xe chạy song song nhịp cống — pt (7)–(9)

Chiều sâu tương tác của trục xe song song nhịp, **pt (7)**:

    H_int-p = (s_a − l_i) / LLDF

- s_a: cự ly trục xe (mm)
- l_t: chiều dài vệt lốp = **250 mm**

Khi **H < H_int-p**, **pt (8)**: l_w = l_i + LLDF(H)
Khi **H ≥ H_int-p**, **pt (9)**: l_w = l_i + s_a + LLDF(H)

⚠ Cùng ký hiệu LLDF(H) như pt (5), (6), cần xác nhận cách hiểu.

### A.6 Áp lực chóp do hoạt tải thẳng đứng — pt (10) (tr.24)

    P_L = P · (1 + IM/100) · m / A_LL

- P_L: áp lực chóp do hoạt tải thẳng đứng (MPa)
- P: hoạt tải đặt trên mặt đường, tổng tất cả bánh xe tương tác (N)
- IM: độ gia tăng lực do xung kích theo Điều 6.2.2 (pt 12; xem `phan-2-3-tai-trong.md`, mục D)
- m: hệ số làn xe theo Điều 6.1.1.2 (`phan-2-3-tai-trong.md`, mục E)
- A_LL: diện tích hình chữ nhật ở độ sâu H (mm²)

### A.7 Xe chạy vuông góc nhịp cống — Điều 6.1.2.6.3

Áp dụng Điều 6.1.2.6.2 nhưng thay w_t bằng l_t và s_w bằng s_a trong pt (4)–(6); thay l_t và s_a trong pt (7)–(9) bằng w_t và s_w tương ứng.

## B. Vận dụng xếp xe — Điều 6.1.3

### B.1 Tổng quát — Điều 6.1.3.1 (tr.24)
Ứng lực lớn nhất lấy trị số lớn hơn của các trường hợp:
- Hiệu ứng xe hai trục thiết kế tổ hợp với tải trọng làn thiết kế; hoặc
- Hiệu ứng xe tải thiết kế có cự ly trục bánh thay đổi (Điều 6.1.2.2) tổ hợp với tải trọng làn thiết kế; và
- Với mô men âm giữa các điểm uốn ngược chiều khi tải rải đều trên các nhịp, và chỉ với phản lực gối giữa: lấy **90%** hiệu ứng của hai xe tải thiết kế có khoảng cách trục bánh trước xe này đến bánh sau xe kia là **15000 mm**, tổ hợp với **90%** hiệu ứng tải trọng làn thiết kế; khoảng cách giữa các trục 145 kN của mỗi xe tải lấy **4300 mm**.

Phần cuối 6.1.3.1 (tr.25, đã soi ảnh):
- Bỏ qua các trục bánh xe không gây ứng lực lớn nhất đang xét.
- Tải trọng làn và vị trí bề rộng **3000 mm** của mỗi làn đặt sao cho gây ứng lực lớn nhất. Xe tải/xe hai trục bố trí theo chiều ngang sao cho tim tải trọng bánh xe không gần hơn: **300 mm** tính từ mép đá vỉa hay lan can khi thiết kế bản hẫng; **600 mm** tính từ mép làn xe thiết kế khi thiết kế bộ phận khác.
- Trừ khi có quy định khác, chiều dài làn thiết kế (hoặc phần của nó) gây ứng lực lớn nhất phải chất tải trọng làn thiết kế.

Phần 6.1.3.2 (chất tải độ võng) đã có trong `phan-2-3-tai-trong.md`, mục F.

### B.2 Bản mặt cầu và bản nắp cống hộp — Điều 6.1.3.3 (tr.25–26)
Không áp dụng cho mặt cầu thiết kế theo kinh nghiệm (Điều 7.2 Phần 9).

Khi thiết kế bằng phương pháp dải gần đúng:
- **Nhịp chính theo phương ngang**: áp dụng các trục xe tải thiết kế (Điều 6.1.2.2) hoặc xe hai trục thiết kế (Điều 6.1.2.3) trên bản.
- **Nhịp chính theo phương dọc**:
  - bản nắp cống hộp trong mọi trường hợp và mọi chiều dài nhịp; và cầu bản có nhịp **không vượt 4600 mm**: áp dụng các trục xe tải hoặc xe hai trục tương ứng (6.1.2.2 hoặc 6.1.2.3);
  - các trường hợp khác (kể cả cầu bản có nhịp **vượt 4600 mm**, trừ bản nắp cống hộp): áp dụng **tất cả** tải trọng theo Điều 6.1.2.

Tải trọng bánh xe giả thiết bằng nhau trong phạm vi một đơn vị trục xe. Tăng tải bánh do lực ly tâm và lực hãm **không** cần đưa vào tính bản mặt cầu.

Khi dùng **phương pháp tính chính xác** để phân tích bản mặt cầu (tr.25–26, đã soi ảnh):
- Nhịp chính của bản theo **phương ngang**: chỉ áp dụng các trục của xe tải thiết kế (Điều 6.1.2.2) hoặc xe hai trục thiết kế (Điều 6.1.2.3) trên bản.
- Nhịp chính của bản theo **phương dọc** (kể cả các loại cầu bản): áp dụng **tất cả** tải trọng theo Điều 6.1.2.

### B.3 Bản hẫng — Điều 6.1.3.4 (tr.26)
- Bản hẫng có chiều dài **không quá 1800 mm** tính từ tim dầm ngoài cùng đến mặt lan can bê tông liên tục với kết cấu: tải bánh xe dãy ngoài cùng có thể thay bằng **tải tuyến phân bố đều 14,6 N/mm**, đặt cách mặt lan can **300 mm**.
- Tải trọng ngang trên bản hẫng do xe va rào chắn: lấy theo Phần 13.

## C. Tải trọng mỏi — Điều 6.1.4 (tr.26–27)

### C.1 Độ lớn và dạng hoạt tải — Điều 6.1.4.1
- Tải mỏi là một xe tải thiết kế hoặc các trục của nó (Điều 6.1.2.2) với khoảng cách **không đổi 9000 mm** giữa các trục 145 kN.
- Áp dụng lực xung kích Điều 6.2 cho tải mỏi.
- Bản trực hướng và lớp phủ bản trực hướng: dùng mô hình tải trọng Hình 2 (vệt xe tải thiết kế, Hình 2 trên tr.26).

### C.2 Tần số lặp — Điều 6.1.4.2 (tr.26–27)
Tần số lấy theo lưu lượng xe tải trung bình ngày của làn xe đơn (ADTT_SL), áp dụng cho mọi cấu kiện, kể cả cấu kiện nằm dưới làn có ít xe tải hơn.

Khi thiếu thông tin tốt hơn:

    ADTT_SL = p · ADTT     (11)

- ADTT: số xe tải/ngày theo một chiều, trung bình trong tuổi thọ thiết kế
- ADTT_SL: số xe tải/ngày trong một làn xe đơn, trung bình trong tuổi thọ thiết kế
- p: tỷ lệ xe tải trên một làn, Bảng 9

**Bảng 9 — Tỷ lệ xe tải trong một làn xe đơn, p:**

| Số làn có thể cho xe tải | p |
|---|---|
| 1 | 1,00 |
| 2 | 0,85 |
| ≥ 3 | 0,80 |

### C.3 Phân bố tải trọng khi tính mỏi — Điều 6.1.4.3 (tr.27)
- **6.1.4.3.1 Phương pháp chính xác** (Điều 6.3 Phần 4): đặt một xe tải đơn chiếc theo chiều ngang và chiều dọc sao cho phạm vi ứng suất trong chi tiết đang xét lớn nhất, không phụ thuộc vị trí dòng xe hay làn thiết kế.
- **6.1.4.3.2 Phương pháp gần đúng** (Điều 6.2 Phần 4): dùng hệ số phân bố **cho một làn xe**.

## D. Đường sắt, bộ hành, lan can — Điều 6.1.5–6.1.7 (tr.27)

### D.1 Đường sắt — Điều 6.1.5
Nếu cầu dùng cho cả đường sắt: cơ quan có thẩm quyền quy định đặc trưng hoạt tải đường sắt và tương quan giữa hoạt tải ô tô và đường sắt. Bản in không có số liệu.

### D.2 Bộ hành — Điều 6.1.6
- Đường bộ hành rộng hơn **600 m** (ghi như vậy trong bản in, có thể là 600 mm): tải người đi bộ **3×10⁻³ MPa**, tính **đồng thời** với hoạt tải xe thiết kế.
- Cầu chỉ dành cho người đi bộ và/hoặc xe đạp: thiết kế với hoạt tải **4×10⁻³ MPa**.
- Khi cần xét xe bảo dưỡng hoặc xe ngẫu nhiên đi vào phần bộ hành: xét các tải này trong thiết kế. **Không xét xung kích** cho các loại xe này.
- Khi xe có thể đi vào lề bộ hành: tải bộ hành trên lề **không tính đồng thời** với hoạt tải xe.

⚠ Bản in ghi "600m". Đơn vị phải là mm (xác nhận khi tra cứu lại).

### D.3 Lan can — Điều 6.1.7
Lấy theo Phần 13.

## E. Phạm vi của file này

- Đã khóa: 6.1.2.6, 6.1.3.1 (phần cuối), 6.1.3.3 (cả phương pháp dải gần đúng và phương pháp chính xác), 6.1.3.4, 6.1.4, 6.1.5–6.1.7.
- Điều 6.2.2 (IM cho kết cấu vùi, pt 12) đã có trong `phan-2-3-tai-trong.md`, mục D.
