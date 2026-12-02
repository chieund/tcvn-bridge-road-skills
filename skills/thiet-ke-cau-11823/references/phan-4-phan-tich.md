# Phần 4 — Phân tích kết cấu: mô hình toán học, khuếch đại mô men, kết cấu cong, dải bản mặt cầu, gió/động đất ngang, cầu phân đoạn, cống hộp, phân tích chính xác, động lực học, động đất (Điều 4–8) (TCVN 11823-4:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/tcvn-11823-2017-phan-04-phan-tich-va-danh-gia-ket-cau.pdf`. Link: `nguon-chuan.md`.
> Phạm vi: Điều 4–5 (phương pháp phân tích, mô hình toán học, vật liệu, hình học, tr.22–28); Điều 5.3.2.2 (khuếch đại mô men, pt 1–6, Bảng 2, tr.25–27); Điều 6.1 (kết cấu cong trong mặt bằng, tr.28–32); Điều 6.2.1 (mặt cầu — dải tương đương, Bảng 3, pt 7–13, tr.32–36); Điều 6.2.7–6.2.9 (gió ngang, động đất ngang, cầu bê tông phân đoạn, tr.62–66); Điều 6.2.10 (cống hộp, pt 21–22, tr.66–67); Điều 6.3 (phân tích chính xác, cáp văng pt 23–24, tr.67–70); Điều 6.4–6.6 (phân bố lại mô men âm, ổn định, gradient nhiệt, tr.70–71); Điều 7.1–7.3 (động lực học, tr.71–73); Điều 7.4 (động đất, Bảng 14–16, pt 25, tr.73–77); Điều 8 (mô hình vật lý, tr.78).
> Đã soi ảnh toàn bộ tr.22–36, 55, 62–78 ngày 2026-12-02. Chỗ bản in đáng ngờ đánh dấu ⚠.
> Pt 14–20 (Kg, n, tải trọng đặc biệt, dải tương đương cầu bản, cầu chéo, gờ chắn) và Điều 6.2.2, 6.2.3, 6.2.6: xem `phan-4-phan-bo.md`.
> Đơn vị: N, mm, MPa, độ — đúng như bản in.

## A. Phương pháp khuếch đại mô men (Điều 5.3.2.2, tr.25–27)

### A.1 Tổng quát (Điều 5.3.2.2.1, tr.25)

Khi Phần 5 và 6 cho phép, ảnh hưởng của biến dạng đối với hiệu ứng lực trên cột kiểu dầm (cột chịu nén lệch tâm) và vòm có thể tính xấp xỉ bằng phương pháp điều chỉnh bước đơn — phương pháp khuếch đại mô men.

### A.2 Cột chịu nén lệch tâm (Điều 5.3.2.2.2, tr.25–27)

Mô men hoặc ứng suất tính toán tăng lên để phản ánh hiệu ứng biến dạng:

- `Mc = δb·M2b + δs·M2s` (pt 1)
- `fc = δb·f2b + δs·f2s` (pt 2)

trong đó:

- `δb = Cm / (1 − Pu/(φk·Pe)) ≥ 1,0` (pt 3)
- `δb = 1 / (1 − ΣPu/(φk·ΣPe))` (pt 4) — ⚠ bản in ghi vế trái là **δb** (tr.25), trùng ký hiệu với pt 3. Theo ngữ cảnh (pt 1 dùng cả δb và δs; ΣPu, ΣPe là tổng của nhóm cột chống oằn có chuyển vị ngang, xem đoạn cuối A.2) pt 4 là hệ số **δs**. Hiểu: `δs = 1 / (1 − ΣPu/(φk·ΣPe))`.

| Ký hiệu | Nghĩa (đơn vị) |
|---|---|
| M2b | mô men trên thanh (cấu kiện) chịu nén do tải trọng trọng lực tính toán (đã nhân hệ số) mà không dẫn đến oằn đáng kể, tính bằng phương pháp thanh đàn hồi bậc nhất thông thường, luôn luôn dương (N.mm) |
| M2s | mô men trên thanh chịu nén do lực ngang tính toán hoặc tải trọng trọng lực tính toán (đã nhân hệ số) mà gây ra độ oằn Δ lớn hơn `λu/1500`, tính bằng phân tích thanh đàn hồi bậc nhất thông thường, luôn luôn dương (N.mm) |
| f2b | ứng suất tương ứng với M2b (MPa) |
| f2s | ứng suất tương ứng với M2s (MPa) |
| Pu | tải trọng tính toán (đã nhân hệ số) dọc trục (N) |
| φk | hệ số triết giảm độ cứng; **0,75** cho cấu kiện bê tông và **1,0** cho cấu kiện thép |
| Pe | tải trọng uốn dọc tới hạn Ơle (N) |

Cột bê tông thép liên hợp: Pe theo Điều 9.5.1 Phần 6. Mọi trường hợp khác (tr.26):

- `Pe = π²·E·I / (K·λu)²` (pt 5)

| Ký hiệu | Nghĩa (đơn vị) |
|---|---|
| λu | chiều dài tự do của thanh chịu nén (mm) |
| K | hệ số chiều dài có hiệu theo Điều 6.2.5. Tính δb: Pe dựa trên K của thanh **có giằng**; tính δs: Pe dựa trên K của thanh **không giằng** |
| E | mô đun đàn hồi (MPa) |
| I | mô men quán tính đối với trục đang xét (mm⁴) |

Quy định kèm theo (tr.26–27):

- Thanh bê tông chịu nén: theo Điều 7.4.3 Phần 5.
- Thanh có giằng chống oằn: **δs = 1,0** trừ khi phân tích cho thấy dùng được giá trị nhỏ hơn. Thanh không có giằng chống oằn: xác định δb như thanh được giằng và δs như thanh không được giằng.
- Thanh có giằng chống oằn và không có tải trọng ngang giữa các gối tựa:
  `Cm = 0,6 + 0,4·M1b/M2b` (pt 6)
  M1b = mô men tính toán tại đầu mút bé hơn; M2b = mô men tính toán tại đầu mút lớn hơn. Tỉ số M1b/M2b **dương** nếu cấu kiện uốn theo độ cong một chiều, **âm** nếu uốn theo độ cong hai chiều (tr.27).
- Mọi trường hợp khác: **Cm = 1,0**.
- Kết cấu không được giằng chống oằn, cấu kiện chịu uốn và phần móng tạo thành khung: cấu kiện chịu nén thiết kế chịu **tổng các mô men đầu mút** của cấu kiện chịu nén tại điểm nối.
- Cấu kiện chịu nén uốn theo cả hai trục chính: mô men mỗi trục nhân với δ xác định từ điều kiện hạn chế tương ứng với trục đó.
- Nhóm cấu kiện chịu nén trên một cao độ gồm mố kiểu khung, hoặc nối chắc chắn với cùng một kết cấu phần trên và cùng chống oằn: δs tính cho cả nhóm với ΣPu và ΣPe bằng tổng của tất cả các cột trong nhóm.

### A.3 Kết cấu vòm (Điều 5.3.2.2.3, tr.27)

Mô men do hoạt tải và lực xung kích tính theo biến dạng nhỏ được tăng bằng hệ số khuếch đại δb (Điều 5.3.2.2.2), với:
λu = 1/2 chiều dài của sườn vòm (mm); K = theo Bảng 2; **Cm = 1,0**.

**Bảng 2 — Giá trị K cho chiều dài có hiệu của các sườn vòm (tr.27)**

| Tỉ lệ đường tên vòm / nhịp | Vòm 3 khớp | Vòm 2 khớp | Vòm ngàm cứng |
|---|---|---|---|
| 0,1 – 0,2 | 1,16 | 1,04 | 0,70 |
| 0,2 – 0,3 | 1,13 | 0,70 ⚠ | 0,70 |
| 0,3 – 0,4 | 1,16 | 1,16 | 0,72 |

⚠ Ô "Vòm 2 khớp, 0,2–0,3" in **0,70** (tr.27): bất thường vì K của vòm 2 khớp phải nằm giữa 1,04 và 1,16 (tăng dần theo tỉ lệ tên/nhịp) và không thể bằng vòm ngàm cứng. Nghi lỗi in; giá trị hợp lý ≈ 1,10 (bảng gốc tương ứng). Ghi nguyên văn, khi dùng nên lấy ≥ 1,04 (an toàn: 1,16).

Phương pháp chính xác (Điều 5.3.2.3, tr.27): dựa trên các lực thỏa mãn điều kiện cân bằng tại vị trí biến dạng. Vòm nhịp lớn: dùng phân tích biến dạng lớn thay cho khuếch đại mô men (Điều 6.3.6, tr.69).

## B. Mặt cầu — phương pháp gần đúng (Điều 6.2.1, tr.32–36)

### B.1 Tổng quát và khả năng áp dụng (Điều 6.2.1.1–6.2.1.2, tr.32)

- Phương pháp dải (mặt cầu chia thành các dải vuông góc với cấu kiện đỡ) chấp nhận được cho mọi mặt cầu **trừ**: mạng bản thép lấp bê tông một phần hoặc toàn phần (→ Điều 6.2.1.8); bản mặt dầm hộp thi công phân đoạn (→ Điều 6.2.9.4).
- Dùng phương pháp dải: lấy **mô men dương cực trị** trong bất cứ khoang giữa các dầm áp dụng cho tất cả vùng mô men dương; tương tự lấy **mô men âm cực trị** trên bất cứ dầm nào áp dụng cho tất cả vùng mô men âm.
- Mặt cầu cấu kiện chế tạo sẵn: được dùng công cụ trợ giúp thiết kế thay phân tích nếu tính năng tấm bản đã lập hồ sơ và có luận cứ kỹ thuật thỏa đáng.
- Cầu bản và bản bê tông có nhịp **> 4600 mm** và hướng nhịp tính toán **song song** hướng xe chạy: áp dụng Điều 6.2.3 (xem `phan-4-phan-bo.md` mục M).

### B.2 Bề rộng dải tương đương bên trong (Điều 6.2.1.3, tr.32–33)

- Lấy theo Bảng 3. Khi kết cấu nhịp chủ yếu song song hướng xe chạy, dải đỡ tải trọng trục **không lớn hơn 1000 mm** cho hệ mạng bản thép kiểu hở, và **không lớn hơn 3600 mm** cho mọi loại mặt cầu khác khi xét chất tải nhiều làn.
- Phần hẫng: khi thích hợp có thể dùng Điều 6.1.3.4 Phần 3 thay bề rộng dải ở Bảng 3.
- Dải tương đương của mặt cầu có nhịp chủ yếu theo hướng ngang: **không giới hạn** bề rộng.

**Bảng 3 — Các dải tương đương (tr.33)** (đơn vị mm)

| Loại kết cấu nhịp cầu | Hướng của dải chính liên quan tới giao thông | Bề rộng của dải chính |
|---|---|---|
| Bê tông — đúc tại chỗ | Phần hẫng | `1140 + 0,833X` |
| | Hoặc song song hoặc vuông góc | +M: `660 + 0,55S`; −M: `1220 + 0,25S` |
| Bê tông — đúc tại chỗ có ván khuôn bằng bê tông để lại vĩnh viễn | Hoặc song song hoặc vuông góc | +M: `660 + 0,55S`; −M: `1220 + 0,25S` |
| Bê tông — đúc sẵn, căng sau | Hoặc song song hoặc vuông góc | +M: `660 + 0,55S`; −M: `1220 + 0,25S` |
| Thép — hệ mạng bản thép hở | Các dầm chủ chịu lực | `0,007P + 4,0Sb` |
| Thép — hệ mạng bản thép lấp bê tông một phần hoặc toàn phần | Các dầm chủ chịu lực | áp dụng Điều 6.2.1.8 |
| Thép — hệ mạng bản thép không lấp bê tông, liên hợp | Các dầm chủ chịu lực | áp dụng Điều 6.2.1.8 |

Ký hiệu Bảng 3: S = khoảng cách của các cấu kiện đỡ (mm); h = bề dày bản (mm); L = chiều dài nhịp của bản (mm); P = tải trọng trục xe (N); Sb = khoảng cách của các thanh trong hệ mạng dầm (mm); +M = mô men dương; −M = mô men âm; X = khoảng cách từ tải trọng đến điểm gối tựa (mm).

### B.3 Dải tương đương tại mép bản (Điều 6.2.1.4, tr.34)

- **6.2.1.4.1 Tổng quát:** coi có dầm mép biên quy ước là một dải quy giảm theo dưới đây. Gờ tăng chiều dày cục bộ hoặc bộ phận nhô ra liền khối, tăng cứng bản, nằm trong bề rộng dải quy giảm được coi cùng làm việc như dầm biên quy ước.
- **6.2.1.4.2 Mép dọc:** dầm gờ mép chịu **một hàng bánh xe** và, khi thích hợp, một phần tải trọng làn thiết kế. Mặt cầu nhịp chủ yếu theo hướng xe chạy: bề rộng có hiệu của dải (có hoặc không có gờ biên) = khoảng cách từ mép bản tới mặt trong lan can + **300 mm** + **1/4** bề rộng dải theo Điều 6.2.1.3 hoặc 6.2.10, nhưng **không quá 1/2** bề rộng toàn dải hoặc **1800 mm**.
- **6.2.1.4.3 Mép ngang:** dầm ngoài chịu **một trục** của xe tải thiết kế trong một hoặc nhiều làn, đặt để gây hiệu ứng lớn nhất; áp dụng hệ số làn và xung kích. Bề rộng có hiệu = khoảng cách từ mép ngang bản tới đường trục gối (thường là bản bụng dầm) + **1/2** bề rộng dải theo Điều 6.2.1.3, nhưng không vượt quá bề rộng dải tổng cộng theo Điều 6.2.1.3.

### B.4 Phân bố tải trọng bánh xe (Điều 6.2.1.5, tr.34)

- Khoảng cách cấu kiện đỡ theo hướng phụ **> 1,5 lần** hướng chính: toàn bộ tải bánh xe đặt lên dải chính; hướng phụ có thể theo Điều 7.3.2 Phần 9.
- Khoảng cách hướng phụ **< 1,5 lần** hướng chính: mô hình hóa mặt cầu như hệ dải giao nhau; bề rộng dải hai hướng theo Bảng 3; tải bánh xe phân cho 2 dải theo tỉ số độ cứng dải / tổng độ cứng các dải giao nhau. Nếu không tính chính xác hơn:
  `Ks = E·Is / S³` (pt 7)
  Is = mô men quán tính của dải tương đương (mm⁴); S = khoảng cách giữa các cấu kiện đỡ (mm).

### B.5 Tính toán hiệu ứng lực (Điều 6.2.1.6, tr.35)

- Dải bản coi như dầm liên tục hoặc dầm giản đơn; nhịp = khoảng cách tim–tim cấu kiện đỡ; cấu kiện đỡ giả thiết **cứng vô hạn**.
- Tải bánh xe: tập trung, hoặc tải vệt có chiều dài dọc nhịp = chiều dài diện tích tiếp xúc lốp (Điều 6.1.2.5 Phần 3) **cộng chiều cao bản mặt cầu**. Phân tích bằng lý thuyết dầm cổ điển.
- Mặt cắt thiết kế mô men âm và lực cắt:
  - Dầm bê tông đúc liền khối, hộp thép kín, hộp bê tông kín, hộp bê tông hở không bản cánh trên, dầm có sườn đúc sẵn — mặt cắt (b), (c), (d), (e), (f), (g), (h), (i), (j) Bảng 4: **ở mặt cấu kiện đỡ**.
  - Dầm thép I và dầm hình máng thép — mặt cắt (a) và (c) Bảng 4: **ở 1/4 bề rộng bản cánh** kể từ tim cấu kiện đỡ.
  - Dầm I bê tông đúc sẵn và dầm bê tông mặt cắt hở có bản cánh trên — mặt cắt (c) và (k) Bảng 4: **ở 1/3 bề rộng bản cánh, nhưng không quá 380 mm** tính từ tim cấu kiện đỡ.
  - Dầm hộp hở: mỗi vách hộp là một gối đỡ riêng của bản; khoảng cách từ tim vách tới mặt cắt mô men âm xác định theo biện pháp thi công và hình dạng đỉnh vách, áp dụng các yêu cầu trên.

### B.6 Hiệu ứng khung của mặt cắt ngang (Điều 6.2.1.7, tr.35)

Mặt cầu là phần không tách rời của mặt cắt nhiều ngăn hoặc hình hộp: độ cứng uốn/xoắn của bản bụng và bản đáy gây nội lực đáng kể trong bản — phải đưa vào tính bản. Nếu chiều dài phân đoạn khung mô hình hóa như bề rộng dải tương đương, dùng được Điều 6.2.1.3, 6.2.1.5, 6.2.1.6.

### B.7 Mạng bản thép lấp bê tông / không lấp bê tông liên hợp với bản BTCT (Điều 6.2.1.8, tr.35–36)

Mô men do hoạt tải, **N-mm/mm** của bản:

Thanh chính **nằm ngang** hướng xe chạy:

- L ≤ 3000 mm: `Mtra = 1290·D^0,197·L^0,459·C` (pt 8)
- L > 3000 mm: `Mtra = 5300·D^0,188·(L^1,35 − 20400)/L · (C)` (pt 9)

Thanh chính **song song** hướng xe chạy:

- L ≤ 3000 mm: `Mtra = 408·D^0.123·L^0.64·C` (pt 10) (bản in dùng dấu chấm thập phân)
- L > 3000 mm: `Mtra = 3405·D^0,138·(L^1.429 − 34900)/L · (C)` (pt 11)

| Ký hiệu | Nghĩa (đơn vị) |
|---|---|
| L | chiều dài nhịp từ tâm tới tâm của kết cấu chống đỡ (mm) |
| C | hệ số liên tục, **1,0** cho nhịp giản đơn và **0,8** cho nhịp liên tục |
| D | `Dx/Dy` |
| Dx | độ cứng uốn của bản theo hướng thanh chính (N.mm²/mm) |
| Dy | độ cứng uốn của bản vuông góc với thanh chính (N.mm²/mm) |

- Mạng bản thép: Dx, Dy tính như EIx, EIy; Ix, Iy là mô men quán tính trên một đơn vị chiều rộng bản, xét mặt cắt **bị nứt**, dùng phương pháp tiết diện quy đổi.
- **Mô men mỏi**: trên toàn chiều dài nhịp, lấy pt 8 (thanh chính vuông góc hướng xe) hoặc pt 10 (thanh chính song song hướng xe) **giảm đi với hệ số bằng 3** (tức chia 3).
- Độ võng (mm) do hoạt tải xe:
  - Thanh chính vuông góc hướng xe: `Δtra = 0,91·D^0,19·L³ / Dx` (pt 12)
  - Thanh chính song song hướng xe: `Δpa = 1,26·D^0,11·L³ / Dx` (pt 13)

Phân tích phi tuyến (Điều 6.2.1.9, tr.36): cho phép phần tử hữu hạn phi tuyến hoặc phương pháp đường chảy.

## C. Bề rộng tương đương cống hộp (Điều 6.2.10, tr.66–67)

- **6.2.10.1:** áp dụng cho cống hộp có chiều cao đắp **nhỏ hơn 600 mm**.
- **6.2.10.2 Trường hợp 1 — xe chạy song song với nhịp:** phân tích cho **một làn** xếp tải với **hệ số làn đơn**. Tải trọng trục phân bố cho bản nắp để xác định mô men, lực đẩy ngang và lực cắt:
  - Vuông góc với nhịp: `E = 2440 + 0,12S` (pt 21)
  - Song song với nhịp: `Espan = LT + LLDF(H)` (pt 22)

  | Ký hiệu | Nghĩa (đơn vị) |
  |---|---|
  | E | chiều rộng phân bố tương đương vuông góc với nhịp (mm) |
  | S | khẩu độ nhịp tịnh (mm) |
  | Espan | chiều dài phân bố tương đương song song với nhịp (mm) |
  | LT | chiều dài diện tích tiếp xúc lốp song song với nhịp, theo Điều 6.1.2.5 Phần 3 (mm) |
  | LLDF | hệ số phân bố hoạt tải theo chiều sâu đất đắp, **1,15 hoặc 1,00**, theo Điều 6.1.2.6 Phần 3 |
  | H | chiều dày lớp đất đắp từ cống lên đến mặt đường (mm) |

- **6.2.10.3 Trường hợp 2 — xe chạy vuông góc với nhịp:** hoạt tải phân bố cho bản nắp theo Điều 6.2.1 cho bản bê tông với dải chính vuông góc hướng xe chạy (Bảng 3).
- **6.2.10.4 Cống hộp đúc sẵn (tr.66–67):** bản nắp có tỉ lệ nhịp/chiều dày **≤ 18** và chiều dài đốt cống **≥ 1200 mm** — không cần cơ cấu truyền lực cắt tại khe nối. Không thỏa: hoặc có cơ cấu truyền lực cắt tại mối nối (lớp mặt đường, đất đắp, hoặc mối nối cơ học giữa các đốt), hoặc thiết kế mặt cắt đầu đốt như dầm gờ mép theo Điều 6.2.1.4.2 với chiều rộng phân bố theo pt 21, không lớn hơn khoảng cách giữa hai mối nối đốt cống liền kề.

## D. Cầu dây văng (Điều 6.3.7, tr.69–70)

- Phân bố nội lực: phân tích không gian, hoặc phẳng nếu đánh giá/điều chỉnh hình học trụ tháp, số mặt phẳng dây và độ cứng chống xoắn của kết cấu mặt cầu.
- Phải xét hiệu ứng phi tuyến do: thay đổi độ võng cáp văng trong mọi TTGH; biến dạng dầm và trụ tháp trong mọi TTGH; phi tuyến vật liệu ở TTGH đặc biệt.
- Độ võng cáp: dùng cấu kiện thanh tương đương với mô đun đàn hồi điều chỉnh — pt 23 cho độ cứng tức thời, pt 24 tính lặp theo thay đổi lực cáp (tr.70):
  - `EMOD = E·[1 + E·A·W²·(cos α)⁵ / (12·H³)]⁻¹` (pt 23)
  - `EMOD = E·[1 + (H1 + H2)·E·A·W²·(cos α)⁵ / (24·H1²·H2²)]⁻¹` (pt 24)

| Ký hiệu | Nghĩa (đơn vị) |
|---|---|
| E | mô đun đàn hồi của dây cáp văng (MPa) |
| W | tổng trọng lượng của dây cáp văng (N) |
| A | diện tích mặt cắt của dây cáp văng (mm²) |
| α | góc giữa dây cáp văng và phương nằm ngang (độ) |
| H, H1, H2 | thành phần nằm ngang của lực cáp văng (N) |

- Thay đổi hiệu ứng lực do độ võng: phương pháp bất kỳ thỏa Điều 5.3.2.1, xét thay đổi góc xiên ở đầu dây.
- Phải tính tình huống **đứt một dây văng bất kỳ** và trường hợp **thay một dây văng**.

## E. Phân tích tải trọng động đất (Điều 7.4, tr.73–77)

### E.1 Tổng quát, cầu một nhịp (Điều 7.4.1–7.4.2, tr.73–74)

- Yêu cầu phân tích tối thiểu theo Bảng 14. Phương pháp theo dạng dao động (Điều 7.4.3.2, 7.4.3.3): phổ thiết kế đàn hồi theo pt 19 Phần 3.
- Vùng động đất 1: không cần phân tích, nhưng phải theo yêu cầu tối thiểu Điều 7.4.4 và Điều 9.9 Phần 3.
- Cầu một nhịp: không cần phân tích động đất; liên kết kết cấu nhịp–mố theo lực tối thiểu Điều 9.9 Phần 3; bề rộng tựa dầm tối thiểu theo Điều 7.4.4.

### E.2 Lựa chọn phương pháp — cầu nhiều nhịp (Điều 7.4.3.1, tr.74–75)

Cầu thỏa Bảng 15 coi là "bình thường"; không thỏa là "bất thường".

**Bảng 14 — Các yêu cầu tối thiểu đối với tác động của động đất (tr.74)**

| Vùng động đất | Cầu một nhịp | Loại khác — Bình thường | Loại khác — Không bình thường | Chủ yếu — Bình thường | Chủ yếu — Không bình thường | Đặc biệt — Bình thường | Đặc biệt — Không bình thường |
|---|---|---|---|---|---|---|---|
| 1 | Không cần xét | 0* | 0 | 0 | 0 | 0 | 0 |
| 2 | Không cần xét | SM/UL** | SM | SM/UL | MM | MM | MM |
| 3 | Không cần xét | SM/UL | MM | MM | MM | MM | TH |

\* 0 = không cần phân tích động đất. SM = phương pháp đàn hồi dạng đơn; UL = phương pháp đàn hồi tải trọng phân bố đều; MM = phương pháp đàn hồi dạng phức; TH = phương pháp lịch sử thời gian.

**Bảng 15 — Yêu cầu phân tích tối thiểu đối với tác động của động đất (điều kiện cầu "bình thường", tr.75)**

| Thông số | 2 nhịp | 3 nhịp | 4 nhịp | 5 nhịp | 6 nhịp |
|---|---|---|---|---|---|
| Góc chắn tối đa cho cầu cong | 90° | 90° | 90° | 90° | 90° |
| Tỉ lệ chiều dài nhịp tối đa từ nhịp tới nhịp | 3 | 2 | 2 | 1.5 | 1.5 |
| Tỉ lệ độ cứng của trụ/trụ khung lớn nhất từ nhịp tới nhịp, không bao gồm mố cầu | - | 4 | 4 | 3 | 2 |

- Cầu cong gồm nhiều nhịp giản đơn: bất thường nếu góc chắn cung **> 20°**; phân tích bằng MM hoặc TH.
- Cầu dầm cong liên tục được phân tích như cầu thẳng nếu: là "bình thường" theo Bảng 15 (trừ cầu hai nhịp có tỉ lệ nhịp lớn nhất/nhịp khác không vượt quá 2); góc chắn cung trên mặt bằng **≤ 90°**; chiều dài nhịp cầu thẳng tương đương = chiều dài dây cung. Không thỏa: dùng hình học cong thực tế.

### E.3 Các phương pháp (Điều 7.4.3.2–7.4.3.4, tr.75–76)

- **Phương pháp dạng đơn — tổng quát (Điều 7.4.3.2.1, tr.75):** được dùng một trong hai phương pháp dạng đơn dưới đây khi thích hợp.
- **Phổ dạng đơn (7.4.3.2.2):** dựa trên dạng dao động cơ bản dọc hoặc ngang (tìm bằng tải ngang rải đều); chu kỳ từ cân bằng thế năng và động năng cực đại; biên độ từ hệ số ứng xử đàn hồi Csm (Điều 9.6 Phần 3).
- **Tải trọng rải đều (7.4.3.2.3):** chu kỳ = chu kỳ hệ khối–lò xo đơn tương đương; độ cứng lò xo từ chuyển vị cực đại dưới tải ngang rải đều; tải tương đương từ Csm.
- **Phổ dạng phức (7.4.3.3):** mô hình không gian 3 chiều, tuyến tính; số dạng dao động **≥ 3 lần số nhịp**; tổ hợp theo **CQC**.
- **Lịch sử thời gian (7.4.3.4):** xác định độ nhạy với bước thời gian và tính chất trễ của vật liệu; gia tốc đồ chọn với tư vấn Chủ đầu tư; nếu không có lịch sử riêng tại vị trí: dùng **5 lịch sử thời gian** tương thích phổ (Điều 9.6 Phần 3, điều chỉnh theo địa tầng).

### E.4 Chiều rộng đỡ dầm tối thiểu (Điều 7.4.4, tr.76–77)

Bề rộng đỡ dầm (chiều dài chồng lấn giữa mặt mố/trụ và dầm) tại gối di động không có thiết bị truyền động (STU) hoặc bộ giảm chấn phải lấy **lớn hơn** chuyển vị cực đại theo Điều 7.4.3 (trừ cầu ở Vùng 1), hoặc phần trăm của N theo pt 25, hoặc phải đặt neo giữ dọc theo Điều 9.9.5 Phần 3. Gối giữ chống dịch chuyển dọc: thiết kế theo Điều 9.9 Phần 3. Phần trăm của N theo Bảng 16.

- `N = (200 + 0.0017·L + 0.0067·H)·(1 + 0.000125·S²)` (pt 25) (bản in: dấu chấm thập phân, "0.000 125")

| Ký hiệu | Nghĩa (đơn vị) |
|---|---|
| N | chiều dài đỡ dầm tối thiểu đo vuông góc với đường trục gối (mm) |
| L | chiều dài mặt cầu đến khe co giãn lân cận hoặc đến cuối mặt cầu; khớp trong nhịp: tổng khoảng cách đến khớp ở hai bên; cầu một nhịp: chiều dài mặt cầu (mm) |
| H | mố: chiều cao trung bình các cột đỡ kết cấu nhịp đến khe co giãn gần nhất; cột/trụ: chiều cao cột hoặc trụ; khớp nối treo trong nhịp: chiều cao trung bình 2 cột/trụ lân cận; cầu một nhịp: lấy **0.0** (mm) |
| S | độ chéo mặt đỡ, đo từ đường vuông góc với nhịp (độ) |

**Bảng 16 — Phần trăm của N theo vùng và hệ số gia tốc (tr.77)**

| Vùng | Hệ số gia tốc | Loại đất | %N |
|---|---|---|---|
| 1 | < 0.025 | I hoặc II | ≥ 50 |
| 1 | < 0.025 | III hoặc IV | 100 |
| 1 | > 0.025 ⚠ | Tất cả | 100 |
| 2 | Thích hợp tất cả | Tất cả | 100 |
| 3 | Thích hợp tất cả | Tất cả | 150 |

⚠ Bảng 16 dùng "< 0.025" và "> 0.025": giá trị bằng đúng 0.025 không thuộc hàng nào. Hiểu hợp lý: hàng thứ ba là "≥ 0.025" (lấy 100 %N, an toàn hơn).

Va tàu (Điều 7.5, tr.77): trong phạm vi Phần 3 cho phép, có thể thay phân tích động bằng phân tích đàn hồi tĩnh tương đương.

## F. Phương pháp phân tích được chấp nhận và mô hình toán học (Điều 4, 5.1–5.5, tr.22–28)

- **Điều 4 (tr.22–23):** được dùng mọi phương pháp thỏa điều kiện cân bằng, tương hợp và quan hệ ứng suất–biến dạng của vật liệu: chuyển vị/lực cổ điển, sai phân hữu hạn, phần tử hữu hạn, bản gấp khúc, dải băng hữu hạn, tương tự mạng dầm, chuỗi/điều hòa, chốt dẻo, đường chảy dẻo. Phần mềm phải có bản quyền; tài liệu tính toán ghi rõ **tên, phiên bản và ngày** phần mềm đưa vào sử dụng.
- **Điều 5.1 (tr.23):** mô hình gồm tải trọng, hình học, vật liệu và (khi thích hợp) ứng xử móng. Làm việc liên hợp của lan can/rào chắn **liên tục** chỉ xét ở TTGH sử dụng, mỏi và đánh giá kết cấu; **không** xét độ cứng của lan can, dải phân cách, lan can không liên tục. Thiết kế động đất: xét chuyển động tổng thể và hóa lỏng đất. Gối bị nâng: mô tả bậc tự do thẳng đứng tại gối.

### F.1 Sự làm việc của vật liệu (Điều 5.2, tr.23–24)

- **Điều 5.2.1 Đàn hồi và không đàn hồi (tr.23–24):** vật liệu làm việc tuyến tính đến giới hạn đàn hồi rồi không đàn hồi. Tác động ở TTGH đặc biệt: xét được cả miền đàn hồi và không đàn hồi.
- **Điều 5.2.2 Sự làm việc đàn hồi (tr.24):** đặc tính vật liệu theo Phần 5 và 6; đưa vào mô hình sự thay đổi do phát triển cường độ bê tông theo tuổi và tác động môi trường. Độ cứng bê tông và bộ phận liên hợp dựa trên mặt cắt **nứt và/hoặc không nứt** tùy trạng thái làm việc dự kiến. Độ cứng cầu dầm–bản: được dựa trên sự tham gia **toàn phần** của bản mặt cầu bê tông.
- **Điều 5.2.3 Sự làm việc không đàn hồi (tr.24):**
  - Mặt cắt có khả năng biến dạng không đàn hồi phải được chỉ rõ là dẻo được (bằng cốt đai bao hoặc cách khác).
  - Phân tích không đàn hồi: xác định trước cơ cấu phá hủy và vị trí khớp; xác nhận phá hủy do cắt, mất ổn định uốn dọc, mất dính kết chỉ xảy ra **sau** khi hình thành cơ cấu không đàn hồi khi uốn; xét quá tải dự kiến ở cấu kiện có khớp dẻo; xét mất nguyên vẹn hình học do biến dạng lớn.
  - Mô hình không đàn hồi dựa trên thử nghiệm vật lý hoặc quan hệ tải trọng–biến dạng từ thí nghiệm; mẫu thử gồm cả phần tử tạo hạn chế (cốt đai); nội lực cực trị lặp lại → thí nghiệm phản ánh tính chu kỳ.
  - Ứng suất/biến dạng theo phân bố ứng biến **tuyến tính** trên mặt cắt cấu kiện lăng trụ (trừ chỗ có ghi chú); xét biến dạng cắt của cấu kiện cao; không vượt giới hạn ứng biến bê tông của Phần 5; xét làm việc không đàn hồi của cấu kiện chịu nén ở chỗ thích hợp.

### F.2 Hình học (Điều 5.3.1, 5.3.2.1, tr.24)

- **Điều 5.3.1 Lý thuyết biến dạng nhỏ:** nếu biến dạng không làm thay đổi đáng kể nội lực do tăng độ lệch tâm của lực kéo/nén thì được bỏ qua nội lực phụ thêm này.
- **Điều 5.3.2.1 Lý thuyết biến dạng lớn — tổng quát:** biến dạng gây thay đổi đáng kể hiệu ứng lực → đưa biến dạng vào phương trình cân bằng (phương pháp gần đúng: mục A; chính xác: 5.3.2.3).

### F.3 Điều kiện biên và cấu kiện tương đương (Điều 5.4–5.5, tr.27–28)

- **5.4:** điều kiện biên thể hiện đặc tính gối và tính liên tục; mô hình móng thể hiện đất dưới móng, tương tác cọc–đất và tính đàn hồi của cọc.
- **5.5:** cấu kiện không lăng trụ chia thành nhiều phần tử thanh; cấu kiện/nhóm cấu kiện (kể cả mặt cắt thay đổi) được mô hình như cấu kiện đơn tương đương nếu thể hiện đủ độ cứng (nghiệm đóng, tích phân số, mô hình con, chuỗi…).

## G. Ảnh hưởng hình học — kết cấu cong trong mặt bằng (Điều 6.1, tr.28–32)

- **Điều 6.1.1 Tỷ số mặt cắt phẳng (tr.28):** kết cấu nhịp mặt cắt kín cứng chịu xoắn có chiều dài nhịp **> 2,5 lần** bề rộng → được lý tưởng hóa như dầm giản đơn. Bề rộng = bề rộng lõi bản mặt cầu liền khối hoặc khoảng cách trung bình giữa mặt ngoài các bản bụng ngoài; chiều dài cầu giản đơn chữ nhật = khoảng cách giữa các khe nối bản mặt cầu; cầu liên tục/chéo = cạnh dài nhất của hình chữ nhật vẽ được trong mặt bằng bề rộng nhịp bé nhất. Giới hạn này **không áp dụng** cho dầm hộp nhiều ngăn đúc tại chỗ.
- **Điều 6.1.2.1 Tổng quát (tr.28–29):** phân tích toàn bộ kết cấu nhịp (kể cả gối) như một đơn vị thống nhất; mặt cắt không đối xứng xét vị trí trọng tâm và tâm xoắn; mố cầu tích hợp, trụ, trụ khung đưa vào mô hình tổng thể. Được dùng lý thuyết đàn hồi biến dạng nhỏ. Xét định hướng và neo giữ gối; hiệu ứng tải dùng cho thiết kế gối, khung giằng ngang, vách ngăn, thanh giằng, bản mặt cầu. **Không cần** xét vặn mặt cắt ngang. Lực ly tâm theo Điều 6.3 Phần 3.
- **Điều 6.1.2.2 Kết cấu nhịp dầm đơn cứng chịu xoắn (tr.29):** trừ cầu dầm hộp BTCT, dầm đơn cong cứng chịu xoắn thỏa 6.1.1 được phân tích theo mô hình **dầm đốt sống cong**; đường tim qua trọng tâm mặt cắt; độ lệch tâm tải bản thân tính theo thể tích.
- **Điều 6.1.2.3 Cầu dầm hộp bê tông (tr.29–30):**
  - Được thiết kế với các phân đoạn thẳng có góc ở tâm **tới 12°** trong một nhịp (trừ khi lo ngại hiệu ứng khác).
  - Thi công **không phân đoạn**: mô hình dầm đốt sống trục đơn gồm các phân khúc thẳng, góc ở tâm **tới 34°** trong một nhịp (Hình 1); tim dầm tại trọng tâm; lệch tâm tĩnh tải theo thể tích; kết cấu phần dưới liền khối phải đưa vào mô hình; xét mất mát dự ứng lực do ma sát đường cong bằng/cáp chuyển hướng.
  - Thi công **phân đoạn**, thỏa 6.1.1, góc ở tâm một nhịp **giữa 12° và 34°**: mô hình dầm đốt sống trục đơn gồm các phân khúc thẳng, **không phân khúc nào có góc ở tâm > 3,5°** (Hình 2, tr.30); phần dưới liền khối dùng mô hình ba chiều; tính phân phối lại lực do đặc tính thay đổi theo thời gian của bê tông.
  - Cả hai loại: góc ở tâm **> 34°** trong một nhịp, hoặc cầu có góc ở tâm **> 12°** → mô hình **ba chiều 6 bậc tự do**.
  - (Bản in ghi các góc dạng "12⁰", "34⁰", "3,5⁰" — số mũ 0 là ký hiệu độ.)
- **Điều 6.1.2.4.1 Kết cấu nhiều dầm thép — tổng quát (tr.31):** phân tích như lưới hoặc miền liên tục, phân đoạn dầm dọc thẳng giữa các nút; độ lệch tâm thực tế giữa các phân khúc **≤ 2,5 %** chiều dài phân khúc.
- **Điều 6.1.2.4.2 Dầm I (tr.31):** luôn xét ảnh hưởng độ cong tới ổn định. Được bỏ qua độ cong khi tính mô men uốn trục chính và lực cắt dọc nếu thỏa đủ **4 điều kiện**:
  1. các dầm đồng tâm;
  2. đường nối tim gối lệch **không quá 10°** so với đường xuyên tâm;
  3. độ cứng các dầm như nhau;
  4. với mọi nhịp, `Las / bán kính dầm` (cùng đơn vị mm) **< 0,06** — ⚠ bản in (tr.31) ghi "nhịp cong được chia bởi các bán kính dầm bằng đơn vị mm nhỏ hơn 0,06 bán kính": cụm "0,06 bán kính" vô nghĩa về thứ nguyên; hiểu hợp lý là tỉ số Las/R < 0,06 (rad), tương tự cách ghi "0,3 radian" ở Điều 6.1.2.4.3.

  Chiều dài nhịp cong Las: nhịp giản đơn **Las = chiều dài cung dầm**; nhịp cuối dầm liên tục **Las = 0,9 lần** chiều dài cung; nhịp trong dầm liên tục **Las = 0,8 lần** chiều dài cung (mm). Thỏa các tiêu chí → phân tích như dầm thẳng với nhịp = chiều dài cung; uốn ngang bản cánh tính gần đúng và xét trong thiết kế. Khung ngang/vách ngăn thiết kế theo Điều 7.4 và 13 Phần 6; bố trí khung ngang để hạn chế uốn bản cánh.
- **Điều 6.1.2.4.3 Dầm hộp kín và dầm mặt cắt hình chậu (tr.31–32):** luôn xét ảnh hưởng độ cong tới cường độ và ổn định. Được bỏ qua độ cong khi tính mô men uốn trục chính và lực kéo uốn nếu thỏa **3 điều kiện**: các dầm đồng tâm; gối **không chéo**; mọi nhịp có `Las / bán kính dầm` **< 0,3 radian** và chiều cao dầm **nhỏ hơn bề rộng hộp** tại giữa chiều cao (Las theo 6.1.2.4.2). Khi thỏa: phân tích như dầm thẳng, nhịp = chiều dài cung; uốn ngang bản cánh tính gần đúng. Khung ngang/vách ngăn theo Điều 7.4 và 13 Phần 6; giằng ngang theo Điều 7.5 và 13 Phần 6.

## H. Phân tích gần đúng — gió ngang, động đất ngang, cầu bê tông phân đoạn (Điều 6.2.7–6.2.9, tr.62–66)

### H.1 Phân bố tải trọng gió ngang trong hệ dầm (Điều 6.2.7, tr.62–63)

- **Điều 6.2.7.1 Dầm mặt cắt I (tr.62):** kết cấu nhịp làm việc như **tấm cứng nằm ngang** (liên hợp, không liên hợp có bản bê tông có nách…): gió lên **nửa trên** dầm biên, mặt sàn, xe, lan can, phụ kiện truyền trực tiếp vào kết cấu nhịp (tấm cứng) rồi xuống gối; gió lên **nửa dưới** dầm biên tác dụng ngang vào **bản cánh dưới**. Kết cấu nhịp không làm việc như tấm cứng: dùng **quy tắc đòn bẩy** phân gió cho bản cánh trên và dưới. Bản cánh chịu gió truyền lực tới các điểm giằng kề (nút giằng gió, khung ngang, vách ngăn) bằng uốn; từ đó tới gối qua một trong ba đường: giàn giằng gió trong mặt phẳng bản cánh; khung ngang/vách ngang truyền lên mặt cầu hoặc giằng gió bản cánh kia rồi qua tác dụng vách ngăn của mặt cầu/giàn giằng gió; uốn ngang của bản cánh truyền về đầu nhịp (khi mặt cầu không là tấm cứng và không có giằng gió ở cả hai bản cánh).
- **Điều 6.2.7.2 Mặt cắt hình hộp (tr.62–63):** **1/4** lực gió lên mặt cắt hộp tác dụng lên bản cánh dưới của hộp ngoài (mặt cắt chống gió = đáy hộp + một phần thành theo Phần 5, 6); **3/4** còn lại cộng gió lên xe, barie, chi tiết phụ truyền về gối qua vách ngang. Mặt cắt không đủ chịu gió → phải có giằng ngang giữa các hộp.
- **Điều 6.2.7.3 Thi công (tr.63):** phải lắp giằng gió tạm trong quá trình xây dựng cho cầu mặt cắt I hoặc hộp.

### H.2 Phân phối tải trọng ngang do động đất (Điều 6.2.8, tr.63–64)

- **Điều 6.2.8.1 Tổng quát:** áp dụng cho vách ngang, khung giằng, hệ giằng ngang thuộc hệ chịu lực ngang động đất của cầu bản–trên–dầm ở **vùng động đất cấp 2 và 3**; vùng cấp 1 áp dụng Điều 9.9.2 Phần 3.
- **Điều 6.2.8.2 Tiêu chí thiết kế:** chứng minh có đường truyền tải rõ ràng, trực tiếp xuống kết cấu phần dưới; mọi thành phần và liên kết trên đường truyền (bản cánh, vách đứng dầm/giàn chủ, khung giằng ngang, liên kết, mặt phân giới dầm–bản, hệ gối, bu lông neo…) đủ khả năng. Độ mảnh và liên kết của cấu kiện giằng theo quy định cho cấu kiện chính. Vách ngang và khung giằng thuộc đường truyền động đất phải **giữ đàn hồi** (theo diện tích mặt cắt nguyên) dưới mọi trận động đất thiết kế, bất kể loại gối.
- **Điều 6.2.8.3 Phân bố tải trọng (tr.64):** nếu không phân tích kỹ hơn:
  - Mặt cầu bê tông làm việc như tấm cứng nằm ngang **hoặc** có hệ giằng ngang trong mặt phẳng bản cánh trên → tải ngang truyền trực tiếp tới gối qua vách ngăn đầu dầm/khung giằng; tính như với tải gió.
  - Mặt cầu không đủ làm tấm cứng **và** không có giằng ngang bản cánh trên → tải ngang qua vách ngăn và khung giằng trung gian tới hệ giằng ngang dưới, rồi tới gối qua vách ngang đầu dầm, theo tỉ lệ độ cứng tương đối và khối lượng mặt cầu tương ứng.
  - Không có giằng ngang dưới và bản cánh dưới không đủ chịu → dùng giải pháp thứ nhất, thiết kế mặt cầu làm tấm cứng nằm ngang.

### H.3 Cầu bê tông thi công phân đoạn (Điều 6.2.9, tr.64–66)

- **Điều 6.2.9.1 Tổng quát (tr.64):** được dùng phân tích đàn hồi và lý thuyết dầm cho mô men, lực cắt, độ võng; xét co ngót, từ biến, nhiệt độ, cắt trễ (theo 6.2.9.3). Nhịp **> 75000 mm**: đánh giá kết quả đàn hồi phải xét biến đổi mô đun đàn hồi, co ngót, từ biến của bê tông và ảnh hưởng của các bước thi công.
- **Điều 6.2.9.2 Mô hình giàn ảo (chống–giằng) (tr.64):** được dùng trong vùng đặt tải hoặc vùng hình học thay đổi đột ngột.
- **Điều 6.2.9.3 Chiều rộng có hiệu của bản cánh (tr.65):** ứng suất tổ hợp khai thác: bề rộng có hiệu theo Điều 6.2.6.2 (`phan-4-phan-bo.md` mục N); lực pháp tuyến: Hình 6 hoặc phân tích chính xác hơn. Khả năng chịu tải TTGH cường độ: được giả thiết **toàn bộ bề rộng bản cánh chịu nén**.
- **Điều 6.2.9.4 Phân tích theo phương ngang (tr.65):** đốt dầm hộp như khung hộp cứng; bản mặt có chiều dày thay đổi, kể vút góc; bánh xe đặt cho mô men cực đại, phân bố dọc theo phân tích đàn hồi; được dùng mặt ảnh hưởng (Hemberg 1968, Pucher 1964) theo 6.2.1, 6.3.2; xét co ngắn đàn hồi, từ biến ngang do DƯL, co ngót; mô men thứ cấp do DƯL ở TTGH sử dụng và thi công; TTGH cường độ: lực thứ cấp DƯL với hệ số tải **1,0** cộng đại số.
- **Điều 6.2.9.5 Phân tích theo phương dọc (tr.65–66):**
  - **6.2.9.5.1 Tổng quát:** xét biện pháp, trình tự thi công, co ngót, từ biến, mất mát DƯL; mô men thứ cấp DƯL trong ứng suất TTGH sử dụng; TTGH cường độ: lực thứ cấp DƯL hệ số **1,0** cộng đại số.
  - **6.2.9.5.2 Khi xây lắp:** xét tổ hợp tải, ứng suất, ổn định thi công theo Điều 14.2.3 Phần 5.
  - **6.2.9.5.3 Trạng thái đã hoàn thành:** theo Điều 14.2.2.3 Phần 5.

## I. Phương pháp phân tích chính xác (Điều 6.3.1–6.3.6, 6.3.8, tr.67–70)

- **Điều 6.3.1 Tổng quát (tr.67):** dùng các phương pháp ở Điều 4; xét tỷ lệ hình học phần tử, vị trí và số nút. Lan can, rào chắn, dải phân cách **liên tục** liên hợp được coi tham gia ở TTGH sử dụng và mỏi. Khi dùng phân tích chính xác phải đưa vào hồ sơ thiết kế **bảng hệ số phân bố hoạt tải** cho nội lực cực trị mỗi nhịp (phục vụ cấp phép tải và đánh giá cầu).
- **Điều 6.3.2 Mặt cầu (tr.67–68):**
  - **6.3.2.1 Tổng quát:** xét biến dạng xoắn và uốn; được bỏ qua biến dạng cắt thẳng đứng. Chỗ mô men thay đổi đột biến mà lực cắt truyền qua → mô hình như khớp. Mặt cầu có thể nứt/tách dọc biên cấu kiện → được bỏ qua hệ số Poisson. Bánh xe = vệt tải phân bố theo Điều 6.1.2.5 Phần 3 tại mặt tiếp xúc, được mở rộng theo bề dày lớp phủ trên cả bốn phía (trừ phần mài mòn tại thời điểm xét); diện tích mở rộng khác cần Chủ đầu tư cho phép.
  - **6.3.2.2 Mô hình bản đẳng hướng:** kết cấu nhịp đặc, chiều cao (gần) không đổi, độ cứng gần tương đương hai hướng.
  - **6.3.2.3 Mô hình bản trực hướng (tr.68):** độ cứng uốn phân bố đều theo mặt cắt ngang; độ cứng xoắn không chỉ do bản đặc dày đều → xác định bằng thí nghiệm, phân tích không gian, hoặc phương pháp gần đúng đã được kiểm chứng.
  - **6.3.2.4 Mô hình chính xác bản trực hướng (thép) (tr.68):** phần tử hữu hạn 3 chiều (tấm hoặc khối), gồm mọi bộ phận, liên kết, ứng suất cục bộ tại chi tiết chịu mỏi (Bảng 3 Phần 6). Giả thiết đơn giản được phép: vật liệu đàn hồi tuyến tính; biến dạng nhỏ; mặt cắt phẳng; bỏ qua ứng suất dư; bỏ qua sai số thi công và hình học mối hàn. Lưới đủ mịn để tính ứng suất chân mối hàn và áp lực vệt bánh.
- **Điều 6.3.3 Cầu dầm–bản (tr.68):**
  - **6.3.3.1 Tổng quát:** tỉ số cạnh của phần tử hữu hạn và khoang hệ mạng **không vượt quá 5,0**; tránh thay đổi đột ngột kích thước/dạng phần tử; tải nút tương đương tĩnh học với tải thực.
  - **6.3.3.2 Cầu thép cong:** nên dùng phân tích chính xác, trừ khi có cơ sở khẳng định phương pháp gần đúng theo Điều 6.2.2.4 là thích hợp.
- **Điều 6.3.4 Cầu hình hộp và mặt cắt nhiều ngăn (tr.68):** phương pháp bất kỳ của Điều 4 **trừ đường chảy dẻo**; xét hai chiều mặt bằng và điều kiện biên; tính vênh xoắn và tác động khung ngang → mô hình **ba chiều**. Hộp đơn: được phân tích như dầm đốt sống cho cả xoắn và uốn. Hộp thép **không** coi là cứng xoắn trừ khi có giằng trong đủ giữ hình dạng; mô hình hóa vị trí ngang của gối.
- **Điều 6.3.5 Cầu giàn (tr.69):** khung không gian/phẳng chính xác phải xét: tác động liên hợp với mặt cầu/hệ mặt cầu; tính liên tục giữa cấu kiện; hiệu ứng do trọng lượng bản thân cấu kiện, thay đổi hình học do biến dạng, dịch chuyển dọc trục của nút; oằn trong và ngoài mặt phẳng kể cả độ vênh ban đầu và lực dọc. Giàn thấp không có giằng gió trên: nghiên cứu chi tiết oằn ngoài mặt phẳng của mạ thượng; nếu ổn định ngang bằng khung ngang có dầm ngang → xét biến dạng dầm ngang do tải xe.
- **Điều 6.3.6 Cầu vòm (tr.69):** áp dụng 6.3.5 khi thích hợp; xét giãn dài cáp treo ở vòm có thanh căng; xét co ngắn sườn vòm nếu không khống chế bằng cấu tạo; vòm nhịp lớn dùng phân tích biến dạng lớn thay khuếch đại mô men (5.3.2.2.3); nếu phân bố ứng suất mạ thượng/hạ phụ thuộc cách lắp dựng → ghi rõ trong hồ sơ.
- **Điều 6.3.8 Cầu treo dây võng (tr.70):** lý thuyết biến dạng lớn cho tải thẳng đứng; gió: xét tăng độ cứng do kéo căng dây cáp; được bỏ qua độ cứng chống xoắn dầm khi đặt lực lên cáp, thanh treo, giàn tăng cứng.

## J. Phân bố lại mô men âm, ổn định, gradient nhiệt (Điều 6.4–6.6, tr.70–71)

- **Điều 6.4.1 Tổng quát (tr.70):** cho phép phân bố lại nội lực trong kết cấu nhịp dầm nhiều nhịp. Làm việc không đàn hồi **chỉ** xét cho uốn của dầm; **không** xét không đàn hồi do cắt hoặc oằn không kiểm soát; **không** phân bố lại theo phương ngang. Giảm mô men âm trên gối giữa phải kèm tăng tương ứng mô men dương trong nhịp.
- **Điều 6.4.2 Phương pháp chính xác (tr.70–71):** mô men âm từ phân tích đàn hồi tuyến tính được giảm theo đặc tính mô men–góc quay của mặt cắt hoặc phương pháp cơ học được công nhận; quan hệ mô men–góc quay từ đặc tính vật liệu của bộ tiêu chuẩn và/hoặc thí nghiệm.
- **Điều 6.4.3 Phương pháp gần đúng (tr.71):** được dùng phương pháp phân bố lại đơn giản cho dầm thép và bê tông theo Phần 5 và 6.
- **Điều 6.5 Ổn định (tr.71):** tính ổn định phải dùng **lý thuyết biến dạng lớn**.
- **Điều 6.6 Gradient nhiệt (tr.71):** xét giãn dài dọc trục, biến dạng uốn và nội ứng suất; gradient theo Điều 11.3 Phần 3.

## K. Phân tích động lực học (Điều 7.1–7.3, tr.71–73)

- **Điều 7.1.1 Tổng quát (tr.71–72):** mô hình hóa độ cứng, khối lượng, giảm chấn. Số bậc tự do tối thiểu dựa trên số tần số riêng cần nhận và độ tin cậy dạng dao động giả thiết; mô hình tương thích độ chính xác của phương pháp giải. Đặc trưng kết cấu: phân bố khối lượng, phân bố độ cứng, giảm chấn; đặc trưng kích rung: tần số hàm lực, thời gian đặt tải, hướng đặt tải.
- **Điều 7.1.2 Phân bố khối lượng (tr.72):** xét mức rời rạc hóa và chuyển động dự kiến.
- **Điều 7.1.3 Độ cứng (tr.72):** nhất quán với số bậc tự do chọn để đại diện các dạng và tần số riêng.
- **Điều 7.1.4 Giảm chấn (tr.72):** được dùng giảm chấn nhớt tương đương.
- **Điều 7.1.5 Tần số dao động riêng (tr.72):** cho Điều 7.2: dùng dạng và tần số riêng **không giảm chấn** đàn hồi; cho Điều 7.4 và 7.5: xét mọi dạng dao động và tần số **có giảm chấn** thích hợp.
- **Điều 7.2 Ứng xử động học đàn hồi (tr.72–73):**
  - **7.2.1 Dao động do xe:** số liệu độ nhám mặt đường, vận tốc, đặc tính động của xe phải có luận cứ và được chấp thuận. Hệ số xung kích = hiệu ứng lực động cực trị / hiệu ứng lực tĩnh tương ứng. Lực xung kích dùng trong thiết kế **không nhỏ hơn 50 %** giá trị ở Bảng 10 Phần 3; **không** được giảm cho khe nối mặt cầu.
  - **7.2.2.1 Vận tốc gió:** kết cấu quan trọng nhạy gió → áp lực cực trị và sức hút xác định bằng thí nghiệm hầm gió.
  - **7.2.2.2 Hiệu ứng động:** phân tích lắc do gió xoáy/gió giật, rung giật (flutter), chao đảo; kết cấu mảnh/dễ xoắn: oằn ngang, đẩy nâng quá mức, rung lệch tăng dần.
  - **7.2.2.3 Giải pháp cấu tạo:** bảo vệ mặt cầu, cáp văng, cáp treo khỏi gió xoáy và dao động do mưa–gió; xét dùng bộ giảm chấn; không được thì thay đổi hệ kết cấu.
- **Điều 7.3.1 Ứng xử động không đàn hồi — tổng quát (tr.73):** khi động đất hoặc va tàu, năng lượng tiêu tán bằng: biến dạng đàn hồi và không đàn hồi của vật va chạm; biến dạng không đàn hồi của kết cấu và vật gắn liền; chuyển vị không hồi phục của khối lượng; biến dạng không đàn hồi của bộ tiêu năng cơ học chuyên dụng.
- **Điều 7.3.2 Khớp dẻo và đường chảy dẻo (tr.73):** năng lượng hấp thụ được giả thiết tập trung tại khớp/đường chảy dẻo; vị trí xác định bằng xấp xỉ liên tiếp; đường cong mô men–góc quay từ mô hình vật liệu đã kiểm chứng.

## L. Phân tích theo mô hình vật lý (Điều 8, tr.78)

- **Điều 8.1 Thí nghiệm mô hình tỷ lệ thu nhỏ:** được yêu cầu làm để thiết lập/kiểm tra sự làm việc; mô hình hóa kích thước, vật liệu, điều kiện biên, tải trọng càng chính xác càng tốt; phân tích động: dùng hợp lý tỷ lệ quán tính, hàm tải/kích thích và giảm chấn; thí nghiệm TTGH cường độ: dụng cụ đo không được ảnh hưởng đáng kể tới kết quả.
- **Điều 8.2 Thử cầu:** cầu hiện có được thử bằng dụng cụ đo dưới tải giao thông, tải môi trường hoặc tải thí nghiệm bằng xe chuyên dùng để xác định hiệu ứng lực và khả năng chịu tải.

## Ngoài phạm vi file

- Điều 1–3 (phạm vi, tài liệu viện dẫn, thuật ngữ — thuật ngữ không có số liệu).
- Điều 6.2.2, 6.2.3, 6.2.6 và pt 14–20, kể cả Điều 6.2.2.4 (cầu thép cong): ở `phan-4-phan-bo.md`.
- Điều 6.2.4–6.2.5 (cầu giàn/vòm gần đúng, hệ số chiều dài có hiệu K): không chép trong file này (ngoài danh sách lấp mục lục đợt 2026-12-02).
- Hình 1, Hình 2 (góc ở tâm, mô hình dầm hộp cong, tr.30): hình vẽ thuần; các trị số góc đã ghi ở mục G.
- Phụ lục A, Bảng A1 (mô men bản mặt cầu, tr.79–80).
