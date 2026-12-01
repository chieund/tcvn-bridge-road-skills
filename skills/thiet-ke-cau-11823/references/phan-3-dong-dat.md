# Phần 3 — Hiệu ứng động đất EQ (TCVN 11823-3:2017, Điều 9.1–9.8)

Nguồn: `standards/TCVN 11823_Phan 3_Tai-trong-va-he-so-tai-trong.pdf`.
Trang in = trang PDF + 1. Pt (19)–(21), Bảng 16–19, mục 9.8 đã soi ảnh trang 37–42. Hình 5 (bản đồ vùng gia tốc) chưa số hóa.
Điều 9.9 (lực thiết kế, khớp dẻo, bộ phận cản dọc, thiết bị neo giữ) và 9.10 chưa khóa, xem mục E.

## A. Phạm vi — Điều 9.1 (tr.36–37)

- Tải động đất là **lực nằm ngang**, xác định theo Điều 7.4 Phần 4, dựa trên hệ số ứng xử đàn hồi C_sm (Điều 9.6) và trọng lượng tương đương của kết cấu phần trên, chỉnh lý bằng hệ số điều chỉnh ứng xử (Điều 9.7.1).
- Áp dụng cho kết cấu phần trên dạng bản, dầm tổ hợp, dầm hộp và giàn thông thường, **nhịp không vượt 150 000 mm**. Kết cấu khác hoặc nhịp vượt 150 000 mm: xác định theo chứng cứ khoa học hoặc quy định thích hợp được chấp nhận.
- Trừ khi có quy định khác, không áp dụng cho công trình **hoàn toàn bị vùi**.
- **Cống hộp và công trình bị vùi**: không cần xét động đất, trừ khi công trình đi qua vùng đứt gãy đang hoạt động.
- Phải xét khả năng đất bị hóa lỏng và các dốc trượt theo điều kiện địa chất và vùng động đất.

## B. Hệ số gia tốc A — Điều 9.2 (tr.37)

- A xác định từ bản đồ phân vùng gia tốc nền (Hình 5) và giá trị theo địa danh hành chính trong **Phụ lục H TCVN 9386:2012**.
- Phải nghiên cứu riêng (chuyên gia chuyên sâu) để xác định A nếu:
  - vị trí gần đứt gãy đang hoạt động;
  - có thể có động đất kéo dài trong vùng;
  - cầu quan trọng, cần xét chu kỳ công trình dài hơn (liên quan chu kỳ tái xuất hiện).
- Ảnh hưởng đặc tính cơ lý đất tại chỗ: Điều 9.5.

## C. Mức độ quan trọng — Điều 9.3 (tr.39)

Xếp cầu vào một trong ba mức:
- cầu đặc biệt quan trọng;
- cầu thiết yếu;
- cầu thông thường.

Cơ sở xếp loại: yêu cầu xã hội/sự sống còn và an ninh/quốc phòng. Xét thay đổi có thể trong tương lai.

## D. Vùng động đất — Điều 9.4, Bảng 16 (tr.39)

| Hệ số gia tốc A | Vùng động đất | Cấp (MSK-64) |
|---|---|---|
| A ≤ 0,09 | 1 | Cấp ≤ 6,5 |
| 0,09 < A ≤ 0,19 | 2 | 6,5 < Cấp ≤ 7,5 |
| 0,19 < A < 0,29 | 3 | 7,5 < Cấp ≤ 8 |

## E. Ảnh hưởng vị trí — Điều 9.5 (tr.39–40)

### E.1 Hệ số thực địa S — Bảng 17

| Loại đất | I | II | III | IV |
|---|---|---|---|---|
| S | 1,0 | 1,2 | 1,5 | 2,0 |

Không đủ thông tin để xác định loại đất, hoặc đất không khớp với 4 loại: lấy **S của đất loại II**.

### E.2 Phân loại đất
- **Loại I** (9.5.2): đá các loại hoặc đá sét dạng kết tinh; hoặc đất cứng có chiều dày **< 60 000 mm**, đất phủ trên nền đá là cát, sỏi cuội hoặc sét cứng trầm tích ổn định.
- **Loại II** (9.5.3): đất dính cứng hoặc đất rời sâu có chiều dày **> 60 000 mm**; hoặc loại đất phủ trên nền đá là cát, sỏi cuội hay sét cứng trầm tích ổn định.
- **Loại III** (9.5.4): đất sét mềm đến nửa cứng và cát, đặc trưng bởi lớp dày **≥ 9000 mm** là sét mềm hoặc nửa cứng, có hoặc không xen lẫn lớp cát hay đất rời khác.
- **Loại IV** (9.5.5): đất sét mềm hoặc bùn dày **> 12 000 mm**.

⚠ Chiều dày 60 000 mm (9.5.2, 9.5.3) và 12 000 mm (9.5.5) đọc từ ảnh là giá trị trong bản in. Chưa đối chiếu với nguồn khác. Phân loại đất II và I dùng ngưỡng 60 000 mm, nên cần kiểm tra lại đơn vị.

## F. Hệ số đáp ứng đàn hồi C_sm — Điều 9.6 (tr.40–41)

### F.1 Tổng quát — pt (19)

    C_sm = 1,2 · A · S / T_m^(2/3)  ≤ 2,5 · A

- T_m: chu kỳ dao động của dạng thức dao động thứ m (s)
- A: hệ số gia tốc (Điều 9.2)
- S: hệ số thực địa (Điều 9.5)

Chu kỳ T_m xác định trên cơ sở khối lượng danh định, **không có hệ số** của cấu kiện hoặc kết cấu.

### F.2 Trường hợp ngoại lệ — Điều 9.6.2 (tr.41)

- Cầu trong vùng đất loại III và trong vùng có A ≥ 0,30: C_sm **không vượt 2,0·A**.
- Đất loại III và IV, và dạng thức khác dạng cơ bản có chu kỳ **< 0,3 s**: dùng pt (20)

      C_sm = A · (0,8 + 4,0 · T_m)     (20)

- Dạng thức dao động có chu kỳ **> 4,0 s**: dùng pt (21)

      C_sm = 3 · A · S / T_m^(4/3)     (21)

## G. Hệ số điều chỉnh ứng xử R — Điều 9.7 (tr.41–42)

### G.1 Tổng quát — Điều 9.7.1
- Áp dụng các hệ số R phải thỏa Điều 10.2.2, Điều 10.11 và 13.4.6 Phần 5.
- Ứng lực động đất thiết kế của **kết cấu phần dưới** và **liên kết** (Bảng 19) = ứng lực từ phân tích đàn hồi **chia cho R** (Bảng 18 và 19).
- Với liên kết cột–bệ móng (và các mối nối ướt tương tự): R có thể thiết kế để truyền ứng lực lớn nhất do khớp dẻo của cột hoặc bệ nhóm cột (Điều 9.9.4.3).
- Phân tích lịch sử thời gian phi đàn hồi: R = **1,0** cho mọi kết cấu phần dưới và liên kết.

### G.2 Bảng 18 — R cho kết cấu phần dưới (tr.41)

| Kết cấu phần dưới | Rất quan trọng | Chủ yếu | Khác |
|---|---|---|---|
| Trụ kiểu tường có kích thước lớn | 1,5 | 1,5 | 2,0 |
| Bệ cọc BTCT — chỉ có cọc thẳng | 1,5 | 2,0 | 3,0 |
| Bệ cọc BTCT — có cả cọc xiên | 1,5 | 1,5 | 2,0 |
| Cột đơn | 1,5 | 2,0 | 3,0 |
| Cọc thép hay thép liên hợp và bệ cọc BTCT — chỉ có cọc thẳng | 1,5 | 3,5 | 5,0 |
| Cọc thép hay thép liên hợp và bệ cọc BTCT — có cả cọc xiên | 1,5 | 2,0 | 3,0 |
| Bệ nhóm cột | 1,5 | 3,5 | 5,0 |

### G.3 Bảng 19 — R cho liên kết, áp dụng mọi cấp quan trọng (tr.42)

| Liên kết | R |
|---|---|
| Kết cấu nhịp với mố | 0,8 |
| Khe co giãn trong nhịp của kết cấu phần trên | 0,8 |
| Cột trụ hay bệ cọc với rầm mũ hay kết cấu phần trên | 1,0 |
| Cột hay trụ với móng | 1,0 |

### G.4 Áp dụng — Điều 9.7.2 (tr.42)
- Tải động đất giả thiết tác dụng theo **mọi phương ngang**.
- Hệ số R dùng cho **cả hai trục trực giao** của kết cấu phần dưới.
- Trụ BTCT dạng tường có thể tính như cột đơn theo chiều mảnh, nếu thỏa quy định cột trong Phần 5.

## H. Tổ hợp ứng lực động đất — Điều 9.8 (tr.42)

Ứng lực động đất đàn hồi trên mỗi trục chính của cấu kiện tính theo hai phương thẳng góc, tổ hợp thành hai trường hợp:
1. **100%** giá trị tuyệt đối của ứng lực theo phương thứ nhất + **30%** giá trị tuyệt đối theo phương thứ hai.
2. **100%** giá trị tuyệt đối theo phương thứ hai + **30%** giá trị tuyệt đối theo phương thứ nhất.

Khi lực liên kết cột và/hoặc móng xác định từ khớp dẻo trong cột (Điều 9.9.4.3):
- không cần xét các tổ hợp trên khi tính hiệu ứng hợp lực;
- lực cắt và mô men xác định trên cơ sở khớp dẻo;
- lực dọc trục xác định từ tổ hợp tải phù hợp với lực dọc (nếu có), kết hợp với khớp dẻo động đất;
- nếu trụ thiết kế như cột theo Điều 9.7.2, ngoại lệ này áp dụng cho phương yếu khi sử dụng khớp dẻo; các tổ hợp trên áp dụng cho phương khỏe của trụ.

## I. Phạm vi của file này

- Đã khóa: 9.1–9.8 (trừ Hình 5).
- Chưa khóa: 9.9 (tính toán lực thiết kế, khớp dẻo, bộ phận cản dọc, thiết bị neo giữ) và 9.10 (yêu cầu với cầu tạm và xây dựng phân kỳ).
- Chưa đối chiếu với `phan-10-*.md` và `phan-11-*.md` về móng và mố trụ khi động đất.
