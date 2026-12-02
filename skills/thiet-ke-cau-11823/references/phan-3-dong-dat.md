# Phần 3 — Hiệu ứng động đất EQ (TCVN 11823-3:2017, Điều 9.1–9.10)

Nguồn: `standards/tcvn-11823-2017-phan-03-tai-trong-va-he-so-tai-trong.pdf`.
Trang in = trang PDF + 1. Pt (19)–(21), Bảng 16–19, mục 9.8 đã soi ảnh trang 37–42. Hình 5 (bản đồ vùng gia tốc) chưa số hóa.
Điều 9.9 (lực thiết kế, khớp dẻo, bộ phận cản dọc, thiết bị neo giữ) và 9.10 (cầu tạm, xây dựng phân kỳ): mục I, J — đã soi ảnh tr.42–47 ngày 2026-12-02.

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

### E.1 Tổng quát, hệ số thực địa S — Điều 9.5.1, Bảng 17 (tr.39)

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

### F.1 Tổng quát — Điều 9.6.1, pt (19) (tr.40)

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

## I. Tính toán lực thiết kế — Điều 9.9 (tr.42–47)

### I.1 Tổng quát — Điều 9.9.1 (tr.42–43)
- Cầu **một nhịp**, mọi vùng động đất: lực thiết kế liên kết nhỏ nhất theo chiều bị kiềm giữ giữa kết cấu phần trên và phần dưới **không nhỏ hơn S × A × tải trọng thường xuyên** phân phối về liên kết đó (S: hệ số thực địa, A: hệ số gia tốc).
- Bề rộng bệ gối di động của cầu nhiều nhịp: theo Điều 7.4.4 Phần 4, hoặc phải lắp bộ truyền lực sốc (STUs) và giảm chấn.

### I.2 Vùng động đất 1 — Điều 9.9.2 (tr.43)
- Vùng 1 có **A < 0,025** và đất loại I hoặc II: lực liên kết ngang thiết kế theo chiều bị kiềm giữ **≥ 0,1 ×** phản lực thẳng đứng do tải trọng thường xuyên và hoạt tải được cho là tồn tại khi có động đất.
- Các địa điểm khác trong vùng 1: **≥ 0,2 ×** phản lực thẳng đứng nói trên.
- Mỗi phân đoạn liền của kết cấu phần trên: tải trọng thường xuyên phân cho liên kết trên trục gối cố định = **tổng tải trọng thường xuyên của đốt dầm**.
- Nếu mỗi gối đỡ một phân đoạn liền hoặc một nhịp giản đơn được cố định ngang: tải trọng thường xuyên = phản lực do tải trọng thường xuyên trên gối đó.
- Gối cao su và liên kết của nó vào khối xây/bản gối phải chịu lực động đất ngang truyền qua gối. Mọi cầu vùng 1 và mọi cầu một nhịp: lực cắt động đất **không nhỏ hơn** lực liên kết quy định ở đây.

### I.3 Vùng động đất 2 — Điều 9.9.3 (tr.43)
- Tính toán theo yêu cầu tối thiểu Điều 7.4.1 và 7.4.3 Phần 4.
- Trừ móng: lực động đất thiết kế cho các bộ phận (kể cả bệ cọc và tường chắn) = lực đàn hồi theo Điều 9.8 **chia R** (Bảng 18).
- Móng (trừ bệ cọc và tường chắn): lực đàn hồi theo Điều 9.8 **chia R/2**, R là hệ số Bảng 18 của cấu kiện phần dưới liên kết vào móng đó; **R/2 ≥ 1,0**.
- Khi một nhóm tải trọng không phải Đặc biệt I (Bảng 3) chi phối thiết kế cột: xét khả năng lực động đất truyền xuống móng lớn hơn lực tính như trên do cột có thể vượt cường độ.

### I.4 Vùng động đất 3 — Điều 9.9.4 (tr.44–46)

**9.9.4.1 Tổng quát (tr.44).** Tính theo yêu cầu tối thiểu Điều 7.4.1 và 7.4.3 Phần 4. Lực thiết kế của mỗi thành phần (mọi cấu kiện của cột, xà mũ, móng và liên kết) lấy **giá trị nhỏ hơn** của lực theo Điều 9.9.4.2 và lực theo Điều 9.9.4.3.

**9.9.4.2 Lực thiết kế điều chỉnh (tr.44).** Như Điều 9.9.3, trừ khi tính móng phải lấy **R = 1,0**.

**9.9.4.3 Lực khớp dẻo (tr.44–46).**
- 9.9.4.3.1 Tổng quát: tính ứng lực do khớp dẻo ở đỉnh và đáy cột sau khi thiết kế sơ bộ cột theo lực điều chỉnh (9.9.4.2); dùng các lực đó làm lực thiết kế cho hầu hết bộ phận. Khớp dẻo phải xảy ra trước khi kết cấu/móng phá hoại do vượt ứng suất hay mất ổn định; chỉ cho phép khớp dẻo trong **cột** (dễ kiểm tra, sửa chữa). Sức kháng uốn dẻo theo Phần 5 và 6. Cấu kiện liên kết với cột phải chịu lực cắt ngang của cột xác định theo sức kháng uốn dẻo. Lực cắt tính theo khớp dẻo có thể coi là lực động đất cực hạn cầu chịu được.
- 9.9.4.3.2 **Cột và trụ đơn** (tr.44–45), theo hai trục chính của cột và trục yếu của trụ:
  - Bước 1: sức kháng mô men vượt cường độ của cột, hệ số sức kháng **1,3** (cột BTCT), **1,25** (cột thép). Lực dọc từ tổ hợp Đặc biệt I, với lực dọc đàn hồi lớn nhất từ động đất (Điều 9.8) lấy làm EQ.
  - Bước 2: từ sức kháng mô men vượt cường độ tính lực cắt tương ứng. Cột loe: dùng sức kháng vượt cường độ ở cả mặt cắt trên và dưới phần loe. Móng ngàm sâu dưới đất: xét khớp dẻo phía trên móng; khi đó dùng chiều dài cột giữa các khớp dẻo để tính lực cắt.
  - Ứng lực thiết kế: lực dọc theo Đặc biệt I với lực dọc động đất không chiết giảm lớn nhất và nhỏ nhất (Điều 9.8) làm EQ; mô men theo Bước 1; lực cắt theo Bước 2.
- 9.9.4.3.3 **Trụ hai cột trở lên** (tr.45–46): phương vuông góc mặt phẳng khung tính như cột đơn (9.9.4.3.2). Trong mặt phẳng khung:
  - Bước 1: sức kháng mô men vượt cường độ, hệ số **1,3** (BTCT), **1,25** (thép); lực dọc ban đầu theo Đặc biệt I với **EQ = 0**.
  - Bước 2: tính lực cắt; tổng lực cắt các cột = lực cắt lớn nhất của trụ. Có giằng ngang: chiều cao có hiệu của cột lấy từ đỉnh giằng. Cột loe, móng dưới mặt đất: theo 9.9.4.3.2. Cọc tạo thành trụ khung: tính cả chiều dài cọc trong lớp bùn.
  - Bước 3: đặt lực cắt khung tại tâm khối lượng kết cấu phần trên phía trên trụ, xác định lực dọc trong cột do lật khi cột đạt sức kháng mô men vượt cường độ.
  - Bước 4: dùng các lực dọc này làm EQ trong Đặc biệt I, xác định sức kháng mô men vượt cường độ điều chỉnh, tính lực cắt cột và lực cắt lớn nhất của trụ khung. Bản in: "nếu lực cắt lớn nhất trong trụ khung **không vượt quá 10%** giá trị đã xác định ở bước trước, sử dụng giá trị lực cắt trong trụ khung lớn nhất này và quay trở lại bước 3."
    ⚠ Điều kiện lặp in ngược nghĩa: vòng lặp chỉ cần quay lại bước 3 khi lực cắt **chênh quá 10%** so với bước trước; khi chênh không quá 10% thì đã hội tụ. Cách hiểu hợp lý: lặp Bước 3–4 đến khi chênh lệch ≤ 10%.
  - Lực trong từng cột: lực dọc lớn nhất và nhỏ nhất theo Đặc biệt I với lực dọc ở bước lặp cuối (bước 3) làm EQ, lấy cả hai dấu (+, −); mô men = sức kháng mô men vượt cường độ ứng với lực nén lớn nhất; lực cắt tương ứng với sức kháng đó (lưu ý Bước 2).
- 9.9.4.3.4 **Cột và trụ cọc nạng chống** (tr.46), áp dụng Điều 9.9.4.1:
  - Lực dọc: lực thiết kế lớn nhất hoặc nhỏ nhất theo Đặc biệt I, EQ = giá trị đàn hồi theo 9.8, hoặc giá trị ứng với khớp dẻo.
  - Mô men: mô men thiết kế hiệu chỉnh trong Đặc biệt I.
  - Lực cắt: giá trị nhỏ hơn giữa (a) giá trị đàn hồi trong Đặc biệt I với động đất theo 9.8 và **R = 1** cho cột, và (b) giá trị ứng với khớp dẻo của cột.
- 9.9.4.3.5 **Lực thiết kế trụ** (tr.46): theo Đặc biệt I, trừ khi trụ thiết kế như cột theo phương yếu; khi đó lực theo phương yếu lấy theo 9.9.4.3.4 và áp dụng mọi yêu cầu thiết kế trụ của Phần 5. Khi dùng lực khớp dẻo ở phương yếu, phương còn lại tổ hợp theo 9.8 để xác định mô men đàn hồi rồi chiết giảm bằng R thích hợp.
- 9.9.4.3.6 **Lực thiết kế móng** (tr.46) (móng nông, bệ cọc, cọc): lực từ Đặc biệt I với động đất theo 9.8, hoặc lực ở đáy cột ứng với khớp dẻo (bản in ghi "theo Điều 9.8"). Trụ khung có bệ chung: có thể dùng lực phân bố cuối cùng ở chân cột trong Bước 4 của 9.9.4.3.3 để thiết kế móng trong mặt phẳng khung.

### I.5 Bộ phận cản dọc — Điều 9.9.5 (tr.46–47)
- **Không** coi lực ma sát là phương thức cản lực ngang do động đất.
- Lực thiết kế bộ phận cản = **A × tải trọng thường xuyên của nhịp nhẹ hơn** trong hai nhịp (hoặc bộ phận kề bên).
- Nếu tại vị trí bộ phận cản có cấu tạo chuyển vị tương đối giữa các mặt cắt kết cấu phần trên khi động đất: phải để đủ độ chùng để bộ phận cản chỉ làm việc khi chuyển vị vượt trị số thiết kế.
- Đặt ở trụ hay cột: bộ phận cản mỗi nhịp nên liên kết với trụ/cột hơn là nối các nhịp kề nhau. Có thể thay bằng STUs, thiết kế cho lực đàn hồi theo Điều 7 Phần 4 hoặc ứng lực lớn nhất do khớp dẻo của kết cấu phần dưới (Điều 9.7.1).

### I.6 Thiết bị neo giữ — Điều 9.9.6 (tr.47)
- Vùng 2 và 3: đặt thiết bị neo giữ ở gối và khớp của kết cấu liên tục nơi lực động đất thẳng đứng (do động đất dọc) ngược chiều và **vượt 50% nhưng không quá 100%** phản lực do tải trọng thường xuyên. Khi đó lực nâng thực để thiết kế = **10%** phản lực do tải trọng thường xuyên (giả định dầm kê đơn giản).
- Nếu lực động đất thẳng đứng gây lực nâng thực: thiết kế neo giữ cho giá trị lớn hơn của
  - **120%** hiệu số giữa lực động đất thẳng đứng và phản lực do tải trọng thường xuyên, hoặc
  - **10%** phản lực do tải trọng thường xuyên.

## J. Cầu tạm và xây dựng phân kỳ — Điều 9.10 (tr.47)

- Cầu (hoặc cầu xây từng phần) coi là tạm **trên 5 năm**: thiết kế như kết cấu vĩnh cửu, không dùng Điều này.
- Yêu cầu không sập đổ toàn bộ hoặc một phần (Điều 9.1) áp dụng cho cầu tạm dùng cho giao thông và cầu xây dựng phân kỳ dùng cho giao thông và/hoặc vượt qua đường giao thông.
- Hệ số gia tốc A (Điều 9.2) có thể "được giảm bằng một hệ số **không lớn hơn 2**" (hiểu: chia A cho hệ số ≤ 2) để tính lực đàn hồi và chuyển vị. Địa điểm gần đứt gãy đang hoạt động: nghiên cứu riêng.
- Hệ số R (Điều 9.7) có thể "tăng lên bằng một hệ số **không lớn hơn 1,5**" để tính lực thiết kế; không áp dụng cho liên kết trong Bảng 19.
- Chiều rộng gối tối thiểu Điều 7.4.4 Phần 4 áp dụng cho mọi cầu tạm và cầu xây dựng phân kỳ.

## K. Phạm vi của file này

- Đã khóa: 9.1–9.10 (trừ Hình 5).
- Điều 10 (áp lực đất, kể cả hiệu ứng động đất lên áp lực đất ở 10.4) trở đi: `phan-3-ap-luc-dat-va-khac.md`.
- Phụ lục A (sơ đồ thiết kế động đất) và Phụ lục B (sức kháng vượt cường độ, Bảng B1, dùng cho khớp dẻo Điều 9.9.4.3): `phan-3-ap-luc-dat-va-khac.md`.
- Chưa đối chiếu với `phan-10-*.md` và `phan-11-*.md` về móng và mố trụ khi động đất.
