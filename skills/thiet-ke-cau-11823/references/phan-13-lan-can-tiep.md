# Phần 13 — Lan can, phần tiếp theo: Điều 7.3.4.1–7.3.5.3.2 (tr.18–26)

> Số liệu chép từ bản in. Trang in = trang PDF + 1 (tr.18–26, ghi trên đầu mỗi trang).
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 13_Lan-can.pdf` (28 trang). Link: `nguon-chuan.md`.
> Phạm vi file này: Điều 7.3.4.1 lan can bê tông (pt 6–9), 7.3.4.2 lan can dạng cột và dầm chắn (pt 10–12), 7.3.4.3 lan can tổ hợp (pt 13–17, Hình 7–8), 7.3.5 phần hẫng mặt cầu (pt 18–21, Hình 9), 7.3.5.3.2 cắt xuyên thủng (pt 25–29, Hình 10).
> Đợt trước: `phan-13-lan-can.md` (Bảng 1–2, Điều 7.2–7.3.3, Điều 8–11). Điều 8–11 đã khóa trong file đó.
> Trạng thái kiểm chứng: pt (6)–(30), Hình 6–11 đã soi ảnh tr.18–27. Hình 10 (phá hoại cắt xuyên thủng) chỉ là sơ đồ, không chép số.
> CHƯA khóa: không còn công thức chưa khóa trong Điều 7.3.4–7.3.5. Hình 10 chỉ là sơ đồ.

## A. Lan can bê tông — Điều 7.3.4.1 (tr.18–19)

Sức kháng danh định của lan can chịu tải trọng ngang `Rw` xác định theo phương pháp đường chảy.

**Đối với va xô trong một phần đoạn tường — pt (6):**

`Rw = [2 / (2·Lc − Lt)] · [8·Mb + 8·Mw·H + Mc·Lc² / H]` (6)

**Chiều dài tường nguy hiểm `Lc` — pt (7):**

`Lc = Lt/2 + √[ (Lt/2)² + 8H(Mb + Mw·H) / Mc ]` (7)

**Đối với va chạm tại đầu tường hoặc tại mối nối — pt (8) và (9):**

`Rw = [2 / (2·Lc − Lt)] · [Mb + Mw·H + Mc·Lc² / H]` (8)

`Lc = Lt/2 + √[ (Lt/2)² + H · (Mb + Mw·H) / Mc ]` (9)

Ký hiệu:
- `Ft` lực ngang quy định trong Bảng 3 giả định đang tác động tại đỉnh tường bê tông (N);
- `H` chiều cao tường (mm);
- `Lc` chiều dài nguy hiểm của kiểu phá hoại theo đường chảy (mm);
- `Lt` chiều dài phân bố của lực va theo hướng dọc `Ft` (mm);
- `Rw` tổng sức kháng bên của lan can (N);
- `Mb` sức kháng uốn phụ thêm của dầm cộng thêm với `Mw` nếu có, tại đỉnh tường (N·mm);
- `Mw` sức kháng uốn của tường (N·mm/mm);
- `Mc` sức kháng uốn của tường hẫng quy định trong Điều 7.3.5.2 (N·mm/mm).

- Để dùng các phương trình trên, `Me` và `Mw` không nên thay đổi quá nhiều theo chiều cao tường. Đối với các trường hợp khác, nên dùng phân tích phá hoại theo đường chảy chính xác.

## B. Lan can dạng cột và dầm chắn ngang — Điều 7.3.4.2 (tr.19–20)

- Phải thực hiện phân tích phi đàn hồi để thiết kế lan can dạng cột–dầm ở điều kiện phá hoại.
- Sức kháng danh định tới hạn `R` lấy theo trị số nhỏ nhất xác định theo pt (10) và (11) cho số lượng nhịp lan can khác nhau `N`.

**Đối với dạng phá hoại gồm số lượng nhịp lan can lẻ N — pt (10):**

`R = [16·Mp + (N − 1)(N + 1)·Pp·L] / (2·N·L − Lt)` (10)

**Đối với dạng phá hoại gồm số lượng nhịp lan can chẵn N — pt (11):**

`R = [16·Mp + N²·Pp·L] / (2·N·L − Lt)` (11)

Ký hiệu:
- `L` khoảng cách cột hoặc chiều dài một nhịp (mm);
- `Mp` sức kháng phi đàn hồi hoặc sức kháng đường chảy của tất cả các dầm chắn ngang (thanh lan can) tham gia vào khớp dẻo (N·mm);
- `Mpost` sức kháng mô men đàn hồi của cột đơn (N·mm);
- `Pp` lực cắt trên cột đơn tương ứng với `Mpost` và đặt ở cao độ `Ȳ` phía trên mặt cầu (N);
- `R` tổng sức kháng cực hạn, tức là sức kháng danh định của lan can (N);
- `Lt`, `LL` chiều dài phân bố ngang của các tải trọng va của xe `Ft` và `FL` (mm).

**Sức kháng danh định giới hạn với điều kiện va đâm ở đầu đơn nguyên lan can làm cột lan can bị đổ — pt (12):**

- Với số nhịp lan can bất kỳ, `N`:

  `R = [2·Mp + 2·Pp·L · Σ(i=1..N) i] / (2·N·L − Lt)` (12)

## C. Lan can dạng tổ hợp tường phòng hộ bê tông với thanh lan can kim loại — Điều 7.3.4.3 (tr.20–22)

- Sức kháng của từng bộ phận của tổ hợp lan can cầu xác định theo Điều 7.3.4.1 và 7.3.4.2.
- Cường độ chịu uốn của thanh lan can xác định trên một nhịp `RR` và trên hai nhịp `R'R`.
- Sức kháng của cột trên đỉnh tường, `Pp`, phải xác định cả sức kháng của các bu lông neo hoặc cột.
- Sức kháng của tổ hợp tường phòng hộ và thanh lan can lấy theo các sức kháng nhỏ hơn xác định theo hai phương thức phá hoại thể hiện trong **Hình 7** và **Hình 8**.

**Hình 7 — Lực va tại giữa nhịp thanh lan can** (tr.21): tay vịn `RR` và `RW` đặt tại `H_R` và `H_W`; tổng hợp tại `Ȳ` (mô tả thứ tự; không có số liệu). 

**Hình 8 — Lực va tại cột của loại lan can tổ hợp** (tr.21): cột `Pp`, thanh `R'R` tại `H_R`, tường giảm `R'w` đặt tại `Ȳ`.

**Khi xe va vào giữa nhịp thanh lan can kim loại (Hình 7) — pt (13) và (14):**

`R̄ = RR + Rw` (13)

`Ȳ = (RR·HR + Rw·Hw) / R̄` (14)

Ký hiệu:
- `RR` khả năng chịu lực cực hạn của thanh lan can trên một nhịp (N);
- `Rw` khả năng cực hạn của tường theo Điều 7.3.4.1 (N);
- `Hw` chiều cao tường (mm);
- `HR` chiều cao thanh lan can (mm).

**Khi xe va vào cột (Hình 8) — pt (15)–(17):**

`R̄ = Pp + R'R + R'w` (15)

`Ȳ = (Pp·HR + R'R·HR + R'w·Hw) / R̄` (16)

`R'w = (Rw·Hw − Pp·HR) / Hw` (17)

Ký hiệu:
- `Pp` sức kháng cực hạn theo hướng ngang của cột (N);
- `R'R` sức kháng cực hạn theo hướng ngang của thanh lan can qua hai nhịp (N);
- `Rw` sức kháng cực hạn hướng ngang của tường theo Điều 7.3.4.1 (N);
- `R'w` khả năng chịu lực của tường, được giảm để chịu tải trọng cột (N).

## D. Phần hẫng mặt cầu — Điều 7.3.5 (tr.22–24)

### D.1 Các trường hợp thiết kế — Điều 7.3.5.1 (tr.22–23)

Phần hẫng của bản mặt cầu thiết kế với các trường hợp xem xét riêng:

- **Trường hợp thiết kế 1:** các lực ngang và dọc quy định trong Điều 7.3.3 — tổ hợp trạng thái giới hạn đặc biệt II.
- **Trường hợp thiết kế 2:** các lực thẳng đứng quy định trong Điều 7.3.3 — tổ hợp trạng thái giới hạn đặc biệt II.
- **Trường hợp thiết kế 3:** các tải trọng quy định trong Điều 6.1 Phần 3, chất lên phần hẫng của bản — trạng thái giới hạn cường độ I.

- Với trường hợp thiết kế 1 và 2, hệ số tải trọng cho tĩnh tải `γp` lấy bằng **1,0**.

**Tổng ứng lực đã nhân hệ số — pt (18):**

`Q = Σ ηi · γi · Qi` (18)

Ký hiệu:
- `ηi` hệ số hiệu chỉnh tải trọng theo Điều 4.2 Phần 1;
- `γi` hệ số tải trọng theo Bảng 3, 4 Phần 3, trừ khi có quy định khác;
- `Qi` ứng lực do các tải trọng quy định ở đây.

### D.2 Mặt cầu đỡ lan can loại tường phòng hộ bê tông — Điều 7.3.5.2 (tr.23)

- Với trường hợp thiết kế 1, phần hẫng bản mặt cầu có thể được thiết kế để tạo ra sức kháng uốn `Ms` (N·mm/mm), tác động trùng với lực kéo `T` (N/mm), lớn hơn `Ms` ở chân tường phòng hộ.

**Lực kéo dọc trục `T` — pt (19):**

`T = Rw / (Lc + 2H)` (19)

Ký hiệu: `Rw` sức kháng của tường phòng hộ theo Điều 7.3.4.1 (N); `Lc` chiều dài nguy hiểm theo đường chảy (mm); `H` chiều cao tường (mm); `T` lực kéo trên đơn vị chiều dài mặt cầu (N/mm).

- Thiết kế phần hẫng mặt cầu theo các lực thẳng đứng của trường hợp thiết kế 2 phải dựa trên đoạn hẫng của mặt cầu.

### D.3 Mặt cầu đỡ lan can dạng cột và dầm chắn — Điều 7.3.5.3 (tr.23–24)

**Điều 7.3.5.3.1 — Thiết kế phần hẫng** (trường hợp thiết kế 1):

`Md = Mcột / (Wb + D)` (20)

`T = Pp / (Wb + D)` (21)

Trường hợp thiết kế 2 — lực cắt xuyên thủng và mô men phần hẫng:

`Pv = Fv · L / Lv` (22)

`Md = Pv · X / b` (23)

`b = 2X + Wb ≤ L` (24)

Ký hiệu:
- `Mcột` sức kháng uốn của cột lan can (N·mm);
- `Pp` lực cắt tương ứng với `Mcột` (N);
- `X` khoảng cách từ mép ngoài của tấm đáy cột tới mặt cắt đang xem xét như quy định trong **Hình 9** (mm);
- `Wb` chiều rộng tấm đáy (mm);
- `T` lực kéo trong mặt cầu (N/mm);
- `D` khoảng cách từ mép ngoài tấm đáy tới hàng bu lông phía trong cùng, như cho trong Hình 9 (mm);
- `L` khoảng cách cột (mm);
- `Lv` chiều dài phân bố theo hướng dọc của lực thẳng đứng `Fv` trên đỉnh lan can (mm);
- `Fv` lực thẳng đứng của xe nằm trên đỉnh thanh lan can sau khi tạo ra lực va `Ft` và `FL` đã tắt (N).

**Hình 9 — Chiều dài có hiệu của bản cánh hẫng chịu các tải trọng tập trung của cột** (tr.24): mép cạnh mặt cầu; mặt cắt thiết kế; bề rộng bản lấy không lớn hơn cự ly các cột; góc lan tỏa 45° từ tấm đáy; ký hiệu `Wb`, `D`, `X`, `b = 2X + Wb`, `d` và `h`, `As`.

### D.4 Sức kháng đối với lực cắt xuyên thủng — Điều 7.3.5.3.2 (tr.25)

- Với trường hợp thiết kế 1, lực cắt tính toán:

  `Vu = At · Fy` (25)

- Sức kháng tính toán của phần hẫng mặt cầu chịu lực cắt xuyên thủng:

  `Vr = φ · Vn` (26)

  `Vn = νc · [Wb + h + 2·(E + B/2 + h/2)] · h` (27)

  `νc = (0,166 + 0,332 / βc) · √f'c ≤ 0,332·√f'c` (28)

  `B/2 + h/2 ≤ B` (29)

  Với `βc = Wb / D`.

Ký hiệu:
- `Vu` lực cắt đã nhân hệ số tại mặt cắt (N);
- `At` diện tích bản cánh cột chịu nén (mm²) (ký hiệu `Af` trong danh mục biến);
- `Vr` sức kháng cắt đã nhân hệ số (N);
- `Vn` sức kháng cắt danh định của mặt cắt xem xét (N);
- `νc` sức kháng cắt danh định cung cấp bởi ứng suất kéo trong bê tông (N);
- `h` chiều dày bản (mm);
- `Wb` chiều rộng tấm đáy (mm);
- `Fy` cường độ chảy của bản cánh cột chịu nén (MPa);
- `b` chiều dài mặt cầu chịu sức chống của cột hoặc tải trọng cắt (mm);
- `B` khoảng cách giữa các trọng tâm tổng hợp ứng suất kéo và nén trong cột (mm);
- `βc` tỷ lệ của mặt dài với mặt ngắn của vùng chịu tải trọng tập trung hoặc diện tích phản lực `D`;
- `db` khoảng cách từ mép ngoài cùng của tấm đáy đến hàng trong cùng của bu lông (mm);
- `E` khoảng cách từ mép bản tới trọng tâm của hợp lực ứng suất nén trong cột (mm);
- `f'c` cường độ chịu nén của bê tông ở tuổi 28 ngày (MPa);
- `φ` hệ số sức kháng = **1,0**.

**Hình 10 — Trạng thái phá hoại cắt xuyên thủng** (tr.26): sơ đồ phân bố giả định của lực để tính sức kháng cắt xuyên thủng; không có số liệu.

## E. Lỗi in và điểm cần lưu ý

- **Pt (27)–(29) (tr.25):** ghi theo ảnh. Danh mục biến ghi `b = h + Wb` trong khi pt (24) ghi `b = 2X + Wb`, hai định nghĩa khác nhau cho cùng ký hiệu `b`. ⚠ Nghi lỗi trong danh mục.
- **Danh mục biến Điều 7.3.5.3.2 (tr.25):** ghi `Af` ở đầu danh mục nhưng pt (25) dùng `At`. ⚠ Nghi lỗi ký hiệu.
- **`db` (tr.25):** ký hiệu có trong danh mục nhưng không xuất hiện trong pt (26)–(29). Ghi theo bản in.
- **Điều 7.3.5.1 (tr.23):** trường hợp thiết kế 3 ghi "trạng thái giới hạn cường độ I". Ghi theo ảnh.
- **Hình 7 và 8:** chú thích chữ trong ảnh có "Tay vịn", "Cột", "Tường", "Bản mặt cầu"; số liệu không có trong ảnh.

## F. Lỗi in liên quan đến file trước

- **Điều 8.2 (tr.27):** `7,2×10⁻⁴ MPa` đã soi lại ảnh tr.27; bản in ghi đúng như vậy. Vẫn nghi thiếu ký tự, chưa đối chiếu nguồn khác. Không dùng khi chưa kiểm chứng.

## G. Điểm chưa khóa

- Hình 10 chỉ là sơ đồ minh họa; không có công thức bổ sung.
- Điều 7.3.4–7.3.5 đã đủ pt (6)–(29). Các điều khác thuộc Phần 13 đã khóa ở `phan-13-lan-can.md`.
