# Phần 4 — Phân tích kết cấu: khuếch đại mô men, dải bản mặt cầu, cống hộp, cáp văng, động đất (Điều 5.3.2.2, 6.2.1, 6.2.10, 6.3.7, 7.4) (TCVN 11823-4:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/tcvn-11823-2017-phan-04-phan-tich-va-danh-gia-ket-cau.pdf`. Link: `nguon-chuan.md`.
> Phạm vi: Điều 5.3.2.2 (phương pháp khuếch đại mô men, pt 1–6, Bảng 2, tr.25–27); Điều 6.2.1 (mặt cầu — dải tương đương, Bảng 3, pt 7–13, tr.32–36); Điều 6.2.10 (bề rộng tương đương cống hộp, pt 21–22, tr.66–67); Điều 6.3.7 (cầu dây văng, pt 23–24, tr.69–70); Điều 7.4 (phân tích động đất, Bảng 14–16, pt 25, tr.73–77).
> Đã soi ảnh toàn bộ tr.25–27, 32–36, 66, 70, 74–77 ngày 2026-12-02. Chỗ bản in đáng ngờ đánh dấu ⚠.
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

## Ngoài phạm vi file

- Điều 1–4, 5.1–5.3.2.1, 5.4–5.5, 6.1 (kết cấu cong), 6.2.4–6.2.5, 6.2.7–6.2.9, 6.3.1–6.3.6, 6.3.8, 6.4–6.6, 7.1–7.3, 8 (tr.23–78): văn bản định tính, không có phương trình đánh số; không chép.
- Điều 6.2.2, 6.2.3, 6.2.6 và pt 14–20: đã có ở `phan-4-phan-bo.md`.
- Hình 1, Hình 2 (góc ở tâm, mô hình dầm hộp cong, tr.30): hình vẽ thuần.
- Phụ lục A, Bảng A1 (mô men bản mặt cầu, tr.79–80).
