# Phần 14 — Gối cầu (TCVN 11823-14:2017)

> Điều 6–9: gối chung, PTFE, gối chậu, gối cao su, đồng, gối đĩa, dẫn hướng. Khe: `phan-14-khe.md`.

## C. Gối cầu — yêu cầu chung, Điều 6 (tr.31–35)

### C.1 Tổng quát (6.1, tr.31)

- Gối cố định hoặc di động. Gối cố định và có dẫn hướng chịu mọi tải trọng, kiềm chế tịnh tiến không mong muốn.
- **Hệ số sức kháng gối: φ = 1,0**, trừ khi có chú giải khác.
- Gối chịu **lực nhổ tịnh** ở bất kỳ TTGH nào: phải neo bằng thanh giằng xuống hoặc neo.
- Không dùng kết hợp kiểu gối khác nhau ở cùng khe, mố hoặc trụ, trừ khi xét khác biệt quay và độ võng.
- **Gối quay đa năng: không nên dùng nơi tải đứng < 20% khả năng chịu tải đứng.**
- Hai gối tại một điểm gối dầm hộp: tính phản lực đứng có xét xoắn.

### C.2 Bảng 4 — Sự thích hợp của các loại gối (tr.32)

S = phù hợp; U = không phù hợp; L = phù hợp cho ứng dụng giới hạn;
R = có thể phù hợp nhưng cần xem xét đặc biệt hoặc thêm chi tiết (thanh trượt, đường dẫn).

| Loại gối | Chuyển vị dọc | Chuyển vị ngang | Quay trục dọc | Quay trục ngang | Quay trục đứng | Kháng tải dọc | Kháng tải ngang | Kháng tải đứng |
|---|---|---|---|---|---|---|---|---|
| Tấm thuần chất dẻo | S* | S | S | S | L | L | L | L |
| Gối tấm cốt sợi thủy tinh | S | S | S | S | L | L | L | L |
| Tấm cốt sợi bông dày | U | U | U | U | U | L | L | S |
| Gối chất dẻo cốt thép | S | S | S | S | L | L | L | S |
| Gối trượt phẳng | S | S | U | U | S | R | R | S |
| Gối hình cầu trượt cong | R | R | S | S | S | R | R | S |
| Gối hình trụ trượt cong | R | R | U | S | U | R | R | S |
| Gối đĩa | R | R | S | S | L | S | R | S |
| Gối hình trụ kép | R | R | S | S | U | R | R | S |
| Gối chậu | R | R | S | S | L | S | S | S |
| Gối mặt quay | S | U | U | S | U | R | R | S |
| Gối khớp quay | U | U | U | S | U | S | R | S |
| Gối con lăn đơn | S | U | U | S | U | U | R | S |
| Gối nhiều con lăn | S | U | U | U | U | U | U | S |

(*) Dấu sao in cạnh ô đầu tiên dẫn tới chú giải S/U/L/R dưới bảng.

### C.3 Lực ngang và mô men do kiềm chế (6.3, tr.33–34)

**Điều 6.3.1 Lực và chuyển vị nằm ngang (tr.33–34):** xác định từ chuyển vị và đặc điểm gối theo Điều 7.

- Gối di động và bộ phận kê đỡ: chịu chuyển dịch do động đất và tình huống đặc biệt **mà không sập đổ**.
  Chiều dài đỡ dầm khi sập gối: theo **Điều 4.7.4.4 Phần 4**.
- Số gối: xét tham gia không đều do dung sai, lệch tim, chéo. Xét dùng cấu kiện điều chỉnh tại hiện trường để các gối tham gia gần đồng thời.
- Lực ngang truyền qua gối ở TTGH cường độ hoặc đặc biệt (`H_bu`): do ma sát trượt, ma sát lăn hoặc biến dạng cắt.

| Trường hợp | Công thức | pt |
|---|---|---|
| Ma sát trượt | `Hu = µ·Pu` | (12) |
| Biến dạng gối chất dẻo | `Hu = G·A·Δu / hrt` | (13) |
| **Điều 6.3.2 Mô men (tr.34)** — `Mu` lớn nhất gối truyền tới kết cấu phần trên và dưới (TTGH cường độ, đặc biệt); gối mặt trượt cong **không** kèm mặt trượt phẳng | `Mu = µ·Pu·R` | (14) |
| Mô men, gối mặt trượt cong **có** kèm mặt trượt phẳng | `Mu = 2·µ·Pu·R` | (15) |
| Mô men, gối chất dẻo và gối tấm chất dẻo không kiềm chế | `Mu = 1,6·(0,5·Ec·I)·θs / hrt` | (16) |
| Mô men, gối tấm cốt sợi bông (CDP) | `Mu = 1,25·(4,5 − 2,2·S + 0,087·σs)·(Ec·I / tp)·θs` | (17) |

Ký hiệu: `Pu` lực nén tổ hợp cường độ/đặc biệt (N); `µ` hệ số ma sát; `G` mô đun cắt chất dẻo (MPa);
`A` diện tích mặt bằng (mm²); `Δu` biến dạng cắt tổ hợp cường độ/đặc biệt (mm); `hrt` tổng chiều dày chất dẻo (mm);
`R` bán kính mặt trượt cong (mm); `I` mô men quán tính hình dạng mặt bằng gối (mm⁴); `Ec` mô đun có hiệu chịu nén (MPa);
CDP: `Ec` có thể lấy **207 MPa** khi không có thí nghiệm; `tp` tổng chiều dày lớn nhất tấm CDP (mm);
`S` hệ số hình học tấm CDP theo pt (38), dựa trên tổng chiều dày tấm.

- Lực cản ở TTGH cường độ và đặc biệt: **xác định bằng thí nghiệm** (cuối 6.3.1, tr.34).
- Trong pt (17): `σs` ứng suất nén trung bình do tổng tải gây góc quay lớn nhất, tổ hợp sử dụng (MPa); `θs` góc quay lớn nhất tấm CDP, tổ hợp sử dụng (rad). Trong pt (16): `θs` theo Điều 4.2.1.

### C.4 Chế tạo, lắp đặt, động đất (6.4–6.5, tr.34–35)

- Chế tạo, lắp đặt, thử nghiệm, vận chuyển: theo Phần 18 "Thiết bị gối", Tiêu chuẩn Thi công cầu AASHTO LRFD.
- Nhiệt độ lắp đặt gối: nhiệt độ không khí thực tế **trung bình 24 h** ngay trước khi lắp.
- **Điều 6.5.1 Tổng quát (tr.35):** quy định động đất bổ sung vào mọi yêu cầu khác; xét tiêu chí động đất (6.5.3) ngay khi chọn loại gối. Áp dụng cho gối chốt, con lăn, mặt quay, trượt đồng, cao su, chỏm cầu, chậu, đĩa trong cầu dầm–bản thông thường.
  **Không** áp dụng cho gối cách ly động đất và gối tự ngắt lực ngang.
- **Điều 6.5.2 Tiêu chí thiết kế (tr.35):** xét cường độ và độ cứng của kết cấu phần trên và dưới; gối phù hợp đáp ứng động đất dự kiến của toàn hệ cầu.
- Gối cứng: lực động đất truyền qua vách ngăn/khung ngang vào gối **không chiết giảm** do làm việc phi tuyến, trừ vách ngăn đầu nhịp dẻo.
- Gối, cấu kiện giữ, neo: chịu lực theo **Điều 9.9 Phần 3**.
- Gối cao su không tuyệt đối cứng (không phải gối cách ly, không tự ngắt): dùng được mọi hoàn cảnh; thiết kế cho tải động đất, hoặc nếu không yêu cầu gối còn lại sau động đất thì có giải pháp khác (thiết bị cản, STU, mở rộng bề rộng kê đỉnh mố trụ, bộ giảm chấn) để chống rơi kết cấu phần trên.

## D. Gối kim loại, PTFE, mặt trượt cong — Điều 7.1–7.3 (tr.36–42)

### D.1 Gối trục quay và con lăn kim loại (7.1, tr.36–37)

- **Điều 7.1.1 Tổng quát (tr.36):** trục quay trùng trục có chuyển vị quay lớn nhất, không đổi suốt tuổi thọ. Gối nhiều con lăn: liên kết bằng thanh dẫn động để con lăn song song, giữ cự ly. Cấu tạo dễ kiểm tra, bảo dưỡng.
- Tránh gối trục quay nơi có động đất (xu hướng lật); nếu dùng phải xét chuyển vị và lật.
- **Điều 7.1.2 Vật liệu (tr.36):** thép không gỉ ASTM A240M (Điều 4.7 Phần 6), hoặc thép kết cấu AASHTO M169 (ASTM A108), M102 (ASTM A668M), M270M (ASTM A709M) **cấp 250, 345 hoặc 395W** (nguyên văn). Tính chất vật liệu theo Bảng 1, Bảng 2 Phần 6.
  ⚠ Bản in (tr.36, đã soi ảnh) ghi "**395W**"; M270M không có cấp 395W, và 7.4.2 (tr.42–43) ghi "345 W" cho cùng tiêu chuẩn — hiểu là **345W**.
- **Điều 7.1.3 Yêu cầu hình học (tr.36):** chọn kích thước xét ứng suất tiếp xúc và chuyển động điểm tiếp xúc do lăn. Mỗi mặt cong một bán kính không đổi; gối nhiều mặt cong đối xứng qua đường nối tâm. Chốt/thanh dẫn hướng không cản chuyển vị tự do.
- Ổn định gối hai mặt trụ: khoảng cách hai đường tiếp xúc **không lớn hơn tổng bán kính** hai mặt trụ.
- **Ứng suất tiếp xúc, TTGH sử dụng (7.1.4):**
  - Mặt trụ, pt (18), **như bản in:** `Ps ≤ 8 · [1/(1 − D1/D2)] · [Fy²/Es]` — ⚠ thiếu `W·D1` (xem `LOI-IN.md`).
  - Mặt cầu, pt (19): `Ps ≤ 40 · [D1/(1 − D1/D2)]² · Fy³/Es²`.
  - `D1` đường kính mặt quay hoặc con lăn (mm); `D2` đường kính mặt đối tiếp (mm): **dương** nếu cùng dấu độ cong, **vô hạn** nếu mặt đối tiếp phẳng;
    `Fy` cường độ chảy nhỏ hơn của thép ở mặt tiếp xúc (MPa); `Es` mô đun đàn hồi thép (MPa); `W` chiều rộng gối (mm).

### D.2 Mặt trượt PTFE (7.2, tr.37–40)

**Vật liệu (7.2.1):**

- PTFE nguyên chất theo ASTM D 4894 hoặc D 4895. Dạng tấm không độn, tấm có độn, hoặc vải dệt.
- Chất độn: **≤ 15%** sợi thủy tinh; **≤ 25%** sợi các bon.
- Lúm lõm: đường kính **≤ 8 mm**; sâu **≥ 2 mm** và **≤ ½** chiều dày tấm; phủ **trên 20% và dưới 30%** bề mặt tiếp xúc; không giao mép.
  Bôi trơn bằng mỡ silicone theo SAE-AS 8660.

**Mặt đối tiếp (7.2.2):** mặt phẳng: thép không gỉ **loại 304** (ASTM A167 hoặc A264), độ bóng **0,20 µm RMS** hoặc tốt hơn.
Mặt cong kim loại: **≤ 0,40 µm RMS**. Mặt đối tiếp luôn phủ hết PTFE.

**Chiều dày tối thiểu (7.2.3, tr.38):** PTFE — **Điều 7.2.3.1**; mặt đối tiếp thép không gỉ — **Điều 7.2.3.2** (bản đệm theo 7.2.6.2).

| Hạng mục | Chiều dày |
|---|---|
| PTFE mọi ứng dụng, sau khi chịu nén | **≥ 1,5 mm** |
| PTFE tấm đặt trong hốc, kích thước lớn nhất ≤ 600 mm | **≥ 4,5 mm** |
| PTFE tấm đặt trong hốc, kích thước lớn nhất > 600 mm | **≥ 6,0 mm** |
| Vải dệt PTFE gắn cơ học trên tấm đế kim loại | **1,50 mm ≤ t ≤ 3,0 mm** (trên điểm cao nhất của tấm đế) |
| Mặt đối tiếp thép không gỉ, kích thước ≤ 300 mm | **≥ 1,5 mm** |
| Mặt đối tiếp thép không gỉ, kích thước lớn nhất > 300 mm | **≥ 3,0 mm** |

**Áp lực tiếp xúc (7.2.4):** ứng suất trung bình = tải trọng / hình chiếu diện tích tiếp xúc lên mặt vuông góc phương tải.
Ứng suất mép: xét mô men lớn nhất, giả thiết phân bố tuyến tính. Chất độn hàm lượng trung gian: nội suy tuyến tính.

**Bảng 5 — Ứng suất tiếp xúc lớn nhất của PTFE ở TTGH sử dụng (MPa) (tr.39):**

| Vật liệu | Trung bình — tải thường xuyên | Trung bình — tất cả tải | Mép — tải thường xuyên | Mép — tất cả tải |
|---|---|---|---|---|
| PTFE không hạn chế: tấm không độn | **10** | **17** | **14** | **21** |
| PTFE không hạn chế: tấm có độn (hàm lượng độn lớn nhất) | **21** | **31** | **24** | **38** |
| PTFE tấm bị hạn chế | **21** | **31** | **24** | **38** |
| Sợi PTFE dệt trên nền kim loại | **21** | **31** | **24** | **38** |
| PTFE dệt tăng cường trên nền kim loại | **28** | **38** | **31** | **48** |

⚠ Lời văn 7.2.4 nói ứng suất xác định "ở **TTGH cường độ**"; tên Bảng 5 ghi "TTGH **Sử dụng**" (xem `LOI-IN.md`).

**Điều 7.2.5 Hệ số ma sát (tr.39) — Bảng 6 — Hệ số ma sát thiết kế, TTGH sử dụng (tr.40):**

| Loại PTFE | Nhiệt độ (°C) | σ = 3,5 MPa | 7 MPa | 14 MPa | > 20 MPa |
|---|---|---|---|---|---|
| Có lúm lõm được bôi trơn | 20 | **0,04** | **0,030** | **0,025** | **0,020** |
| Không chất độn hoặc có lúm lõm không bôi trơn | 20 | **0,08** | **0,070** | **0,050** | **0,030** |
| Có chất độn | 20 | **0,24** | **0,170** | **0,090** | **0,060** |
| Vải dệt | 20 | **0,08** | **0,070** | **0,060** | **0,045** |

- Bản in chỉ có hàng **20 °C**. Không có hàng nhiệt độ thấp.
- Giá trị trung gian: nội suy. Lấy theo ứng suất của tổ hợp tải áp dụng. Giá trị nhỏ hơn: chỉ khi có thí nghiệm.
- Ma sát dùng để chịu tải **không phải động đất**: hệ số ma sát thiết kế dưới tải động **không quá 10%** giá trị Bảng 6.
- Chú thích: hệ số ứng với mặt đối tiếp độ bóng **0,20 µm RMS**. Mặt thô hơn: xác lập bằng thí nghiệm.
- Hồ sơ thiết kế phải yêu cầu chứng chỉ thí nghiệm ma sát của lô PTFE.

**Gắn kết (7.2.6):**

- **Điều 7.2.6.1 PTFE (tr.40):** PTFE tấm trong hốc sâu khoảng **½ chiều dày**: dán hoặc không dán.
- PTFE tấm không trong hốc: gắn vào kim loại hoặc chất dẻo có độ cứng **Shore A ≥ 90**.
- PTFE dệt: gắn cơ học chịu lực cắt **≥ 0,10** lần lực nén.
- **Điều 7.2.6.2 Mặt đối tiếp (tr.40):** mặt đối tiếp phẳng gắn vào tấm đáy bằng hàn, luôn phẳng và tiếp xúc hoàn toàn; hàn kín chống ẩm quanh toàn chu vi; chịu lực ma sát lớn nhất ở TTGH sử dụng.

### D.3 Gối mặt trượt cong (7.3, tr.41–42)

- **Điều 7.3.1 Tổng quát (tr.41):** hai bộ phận kim loại có mặt cong đối tiếp (trụ tròn hoặc cầu) và mặt tiếp xúc ma sát thấp, đặc tính theo 7.2 và 7.7. Hai mặt **cùng bán kính danh định**.
- **Điều 7.3.2 Sức kháng ép mặt (tr.41):** pt (20)–(21), `Ps` ≤ tải cho phép trung bình từ ứng suất sử dụng 7.2.4 và 7.7.3.
- **Điều 7.3.3 Sức kháng tải ngang (tr.41–42):** pt (22)–(25), hoặc dùng hệ giằng giữ bên ngoài.

| Kiểm tra | Công thức | pt |
|---|---|---|
| Ép mặt, mặt cong hình trụ | `Ps ≤ φ·D·W·σSS` | (20) |
| Ép mặt, mặt cong hình cầu | `Ps ≤ φ·π·D²·σSS / 4` | (21) |
| Tải ngang, mặt trụ | `Hs ≤ 2·R·W·σSS·sin(ψ − β − θu)·sin β` | (22) |
| Tải ngang, mặt cầu | `Hs ≤ π·R²·σSS·sin²(ψ − β − θu)·sin β` | (23) |
| Góc hợp lực | `β = tan⁻¹(Hu / PD)` | (24) |
| Nửa góc cung | `ψ = sin⁻¹(L / 2R)` | (25) |

`φ = 1,0`; `Ps` lực nén tổ hợp sử dụng (N); `D` đường kính hình chiếu mặt chịu tải (mm); `W` chiều dài hình trụ (mm);
`σSS` ứng suất tiếp xúc trung bình lớn nhất TTGH sử dụng: PTFE theo **Bảng 5**, đồng theo **Bảng 8** (MPa);
`PD` tải nén thường xuyên TTGH sử dụng, hệ số tải trọng 1,0 (N); `L` chiều dài chiếu mặt trượt thẳng góc trục quay (mm);
`R` bán kính mặt trượt cong (mm); `θu` theo Điều 4.2.2.1 (rad).
Không thỏa (22)–(23): phải có hệ giằng giữ bên ngoài.

## E. Gối chậu — Điều 7.4 (tr.42–46)

- **Điều 7.4.1 Tổng quát (tr.42):** gối chậu kèm PTFE: mặt trượt và dẫn hướng theo Điều 7.2 và 7.9.
- Bộ phận quay: ít nhất **một chậu, một pít-tông, một đĩa đệm chất dẻo, vòng đai bịt**.
- Trục quay: mặt phẳng ngang ở **nửa chiều cao đĩa đệm**.
- **Tải đứng nhỏ nhất trên gối chậu không nên nhỏ hơn 20% tải đứng thiết kế.**

**Vật liệu (7.4.2):** đĩa đệm cao su thiên nhiên hoặc neopren nguyên chất, **Shore A 50–60**.
Chậu và pít-tông: AASHTO M270M **cấp 250, 345, 345W**, hoặc thép không gỉ ASTM A240M.
Độ bóng mặt tiếp xúc đệm: **nhẵn hơn 1,5 µm**. Cường độ chảy và độ cứng pít-tông **không vượt** chậu.
Vòng đồng: ASTM B36M (nửa cứng) cho mặt cắt chữ nhật; QQ-B-626 cho mặt cắt tròn.

| Hạng mục | Yêu cầu | pt / Điều |
|---|---|---|
| Chiều cao đĩa đệm | `hr ≥ 3,33·Dp·θu` | (26) |
| Ứng suất trung bình trên đệm, TTGH sử dụng | **≤ 25 MPa** | 7.4.4 |
| Vòng bịt, **Điều 7.4.5.1 Tổng quát** (tr.43) | dùng vòng bịt giữa chậu và pít-tông, chống bật chất dẻo: TTGH sử dụng — nén + quay chu kỳ; TTGH cường độ — nén + quay tĩnh. Vòng đồng thỏa 7.4.5.2 hoặc 7.4.5.3 dùng không cần thí nghiệm | 7.4.5.1 |
| Vòng chữ nhật | **ba** vòng, cắt một điểm, mặt cắt **45°**, các chỗ cắt cách đều chu vi | 7.4.5.2 |
| Bề rộng mỗi vòng chữ nhật | **≥ 0,02·Dp hoặc 6,0 mm**, và **≤ 19 mm** | 7.4.5.2 |
| Chiều cao mỗi vòng chữ nhật | **≥ 0,2 lần bề rộng** | 7.4.5.2 |
| Vòng tròn | **một** vòng kín, đường kính ngoài `Dp`; đường kính mặt cắt **≥ 0,0175·Dp hoặc 4 mm** | 7.4.5.3 |
| **Điều 7.4.6 Chậu gối** (tr.44): ít nhất một vách và đáy, làm việc như một đơn vị kết cấu chỉnh thể | — | 7.4.6 |
| Đáy chậu tựa lên bê tông hoặc vữa | `tbase ≥ 0,06·Dp` **và** `tbase ≥ 20 mm` | (27), (28) |
| Đáy chậu tựa lên dầm thép hoặc bản phân bố | `tbase ≥ 0,04·Dp` **và** `tbase ≥ 12,5 mm` | (29), (30) |
| Vách chậu, gối không có ngõng dẫn hướng | `tw ≥ Dp·σs / (1,25·Fy)` **và** `tw ≥ 20 mm` | (31), (32) |
| Vách và đáy chậu, gối có dẫn hướng hoặc cố định, chịu tải ngang | `tw, tb ≥ √(25·Hu·θu / Fy)` | (33) |
| Chiều dày pít-tông | **≥ 6,0% Dp** (trừ ở vành) | 7.4.7 |
| Cơ cấu cơ khí liên kết trên–dưới | chịu lực ngang **lớn hơn của** `Hu` (cường độ, cực hạn) **hoặc 15%** tải đứng lớn nhất TTGH sử dụng | 7.4.7 |
| Chiều cao vành pít-tông truyền tải ngang (tr.45) | `hw ≥ 1,5·Hu / (Dp·Fy)` (pt 34); `hw ≥ 3 mm` (pt 35); `hw ≥ 0,03·Dp` (pt 36) | (34)–(36) |
| Khoảng hở vành pít-tông | `c ≥ 0,5 mm`; vành hình trụ: `c ≥ θu·(hw − Dp·θu/2)` | (37) |

Yêu cầu hình học (7.4.3): chậu đủ sâu để vòng đai và vành pít-tông luôn tiếp xúc hoàn toàn với vách; tiếp xúc kim loại không ngăn chuyển vị hoặc quay thêm.
Ký hiệu: `Dp` đường kính trong của chậu (mm); `θu` theo Điều 4.2.2.1 (rad); `σs` ứng suất nén trung bình tổ hợp sử dụng (MPa);
`Fy` cường độ chảy thép (MPa); `Hu` lực ngang tổ hợp cường độ và đặc biệt (N); `hw` chiều cao từ vành trên xuống dưới pít-tông (mm).

## F. Gối chất dẻo — Điều 7.5 (phương pháp B) và 7.6 (phương pháp A) (tr.46–59)

### F.1 Quy định chung (7.5.1, tr.46–47)

- Hai phương pháp: **A** (Điều 7.6) và **B** (Điều 7.5). Áp dụng điều nào thì thỏa yêu cầu của phương pháp đó.
- **Không** dùng lớp chất dẻo vát mỏng. Lớp trong **cùng chiều dày**. Lớp phủ trên/dưới **≤ 70%** lớp trong.
- Hệ số hình dạng `Si` = diện tích mặt bằng lớp / diện tích chu vi mép tự do phồng ra. Tính cho **một lớp bên trong**.
  - Gối chữ nhật không lỗ, pt (38), **như bản in:** `Si = L·W / [2·hri·(L − W)]` — ⚠ lỗi in, xem `LOI-IN.md`.
  - Gối tròn không lỗ, pt (39): `Si = D / (4·hri)`.
  - `L` kích thước vuông góc trục quay xét (song song trục dọc cầu); `W` kích thước song song trục quay (song song trục ngang cầu); `D` đường kính (mm).

### F.2 Phương pháp B (7.5, tr.47–54)

**Vật liệu (7.5.2):** mô đun cắt `G` **0,55–1,2 MPa**, AASHTO M 251. Dùng `G` ở **23 °C**. **Không cho phép G < 0,55 MPa.**
Từ biến lấy theo Bảng 7 hoặc thí nghiệm. Kiểm soát chất lượng (7.5.3.1): Điều 18.2 Tiêu chuẩn Thi công AASHTO LRFD và M 251.

**Biến dạng cắt (7.5.3.2):** `Δo` = **65%** biên độ chuyển vị nhiệt thiết kế `ΔT` (Điều 11.2 Phần 3) + co ngót + từ biến + dự ứng lực kéo sau.
`ΔS` = `Δo` hiệu chỉnh theo độ cứng kết cấu phần dưới và trình tự thi công. Có mặt trượt ma sát thấp: `ΔS` không cần lớn hơn biến dạng ứng với đoạn trượt đầu tiên.

| Kiểm tra | Công thức | pt |
|---|---|---|
| Chiều dày chất dẻo | `hrt ≥ 2·ΔS` | (40) |
| Tổng hợp ứng biến cắt | `(γa,st + γr,st + γs,st) + 1,75·(γa,cy + γr,cy + γs,cy) ≤ 5,0` | (41) |
| Thành phần tĩnh do tải dọc trục | `γa,st ≤ 3,0` | (42) |
| Ứng biến cắt do tải dọc trục | `γa = Da·σs / (G·Si)`; `Da = 1,4` (chữ nhật), `Da = 1,0` (tròn) | (43)–(45) |
| Ứng biến cắt do quay, gối chữ nhật | `γr = Dr·(L/hri)²·θs/n`; `Dr = 0,5` | (46), (47) |
| Ứng biến cắt do quay, gối tròn | `γr = Dr·(D/hri)²·θs/n`; `Dr = 0,375` | (48), (49) |
| Ứng biến cắt do biến dạng cắt | `γs = Δs / hri` (bản in; ⚠ định nghĩa ký hiệu ghi "tổng chiều dày", theo nghĩa là `hrt`) | (50) |

- `st` = tĩnh; `cy` = theo chu kỳ (tải giao thông và tải lặp). Các tải khác coi là tĩnh.
- Gối chữ nhật: đánh giá cho quay quanh trục song song trục ngang cầu; cũng xét quay quanh trục dọc.
  Gối tròn: cộng véc tơ quay hai trục, lấy tổng hợp lớn nhất.
- `n` = số lớp trong (dính bám cả hai mặt). Lớp ngoài dày **> ½** lớp trong: `n` tăng **0,5** cho mỗi lớp ngoài.

**Ứng suất thủy tĩnh, gối có tấm thép dán ngoài cả trên và dưới (tr.49–50):**

| Công thức | pt |
|---|---|
| `σhyd ≤ 2,25·G` | (51) |
| `σhyd = 3·G·Si³·(θs/n)·Cα` | (52) |
| `Cα = (4/3)·[(α² + 1/3)^1,5 − α·(1 − α²)]` | (53) |
| `α = (εa/Si)·(n/θs)` | (54) |
| `εa = σs / (3·Ba·G·Si²)`; `Ba = 1,6` (chữ nhật và tròn) | (55)–(57) |

- `εa`, `θs`, `σs` ở đây: thành phần lặp **nhân 1,75**.
- **α > 1/3:** ứng suất thủy tĩnh là nén; pt (51) tự thỏa.

**Ổn định (7.5.3.4, tr.50–52):**

| Công thức | pt |
|---|---|
| Ổn định, không cần kiểm thêm, nếu `2A ≤ B` | (58) |
| `A = 1,92·(hrt/L) / √(1 + 2,0·L/…)` — ⚠ bản in **thiếu mẫu số** dưới `2,0L` (xem `LOI-IN.md`) | (59) |
| `B = 2,67 / [(Si + 2,0)·(1 + L/(4,0·W))]` | (60) |
| Không thỏa (58), cầu **dịch chuyển tự do** ngang: `σs ≤ G·Si / (2A − B)` | (61) |
| Không thỏa (58), cầu **cố định** cản dịch chuyển ngang: `σs ≤ G·Si / (A − B)` | (62) |

- Gối chữ nhật có `L > W`: kiểm thêm bằng cách **hoán đổi L và W** trong (59), (60).
- Gối tròn: dùng công thức gối vuông với **W = L = 0,8·D**.

**Cốt thép (7.5.3.5, tr.52):**

- Chiều dày nhỏ nhất `hs`, **như bản in: 15 mm** — ⚠ nghi lỗi in (xem `LOI-IN.md`).
- TTGH sử dụng: `hs ≥ 3·hri·σs / Fy` — pt (63).
- TTGH mỏi: `hs ≥ 3·hri·σL / ΔF_TH` — pt (64); `ΔF_TH` = ngưỡng mỏi biên độ không đổi **Loại A** (Điều 6.6 Phần 6).
- Cốt có lỗ: chiều dày nhỏ nhất nhân với **2 × tổng chiều rộng / chiều rộng thực**.

**Độ lún do nén (7.5.3.6, tr.52–53):** TTGH sử dụng, mọi hệ số tải trọng = 1,0. Xét riêng tĩnh tải và hoạt tải.

- Hoạt tải tức thời: `δL = Σ εLi·hri` — pt (65).
- Tĩnh tải ban đầu: `δd = Σ εdi·hri` — pt (66).
- Tĩnh tải lâu dài: `δlt = δd + acr·δd` — pt (67); `acr` theo thí nghiệm hoặc **Bảng 7**.

**Động đất (7.5.3.7, tr.53):** gối di động phải có neo chịu lực ngang vượt sức chịu cắt của gối, trừ khi gối là cơ cấu tự ngắt hoặc chấp nhận hư hỏng.
Không cho linh kiện xuyên qua cao su. Gối cố định: có kiềm chế ngang chịu toàn bộ tải ngang.

**Neo cho gối không dán tấm thép ngoài (7.5.4, tr.53–54):** phải có hệ kiềm chế dịch chuyển ngang nếu
`θs/n ≥ 3·εa/Si` — pt (68).

### F.3 Phương pháp A (7.6, tr.54–59)

**Phạm vi (7.6.1):** gối tấm thuần chất dẻo (**PEP**); gối cốt sợi thủy tinh (**FGP**);
gối chất dẻo cốt thép có **Si²/n < 22** và quay chính quanh trục song song trục ngang cầu; gối cốt vải bông (**CDP**).
Gối cốt thép theo phương pháp A: lớp trong cùng chiều dày, lớp phủ **≤ 70%** lớp trong. Hệ số hình dạng CDP: dựa trên tổng chiều dày tấm.

**Vật liệu (7.6.2, tr.55):**

| Loại gối | Mô đun cắt G | Độ cứng Shore A |
|---|---|---|
| PEP, FGP, cốt thép — **có** tấm PTFE hoặc tấm trượt trên đỉnh | **0,55–1,75 MPa** | **50–70** |
| Cốt thép — **không** có tấm PTFE hoặc tấm trượt | **0,55–1,2 MPa** | **50–70** |
| CDP — vật liệu chất dẻo | — | **50–70**; gối hoàn thiện **85–95** |

- Quy định theo độ cứng: lấy `G` **bất lợi nhất** trong khoảng Bảng 7. Lực cắt lên kết cấu: `G` không nhỏ hơn giá trị ở **23 °C**. Bỏ qua tự chùng.
- Vải CDP: hai lớp bông hoặc một lớp 50–50 bông–polyester; bền kéo **≥ 26 N/mm**; sợi ngang **40 ± 2** / 25 mm; sợi dọc **50 ± 1** / 25 mm.
  Quy định CDP chỉ áp dụng cho tấm tổng dày **tới 50 mm**.

**Bảng 7 — Tương quan đặc tính vật liệu (tr.55):**

| Độ cứng (Shore A) | 50 | 60 | 70 (1) |
|---|---|---|---|
| Mô đun cắt ở 23 °C (MPa) | **0,66–0,90** | **0,90–1,38** | **1,38–2,07** |
| Tỷ lệ lún từ biến sau 25 năm / lún ban đầu | **0,25** | **0,35** | **0,45** |

(1) Chỉ với PEP, FGP và gối chất dẻo cốt thép có tấm PTFE hoặc tấm trượt tương đương trên đỉnh.

**Yêu cầu chung (7.6.3.1):** gối cốt thép thiết kế theo điều này được xử lý như **FGP**. FGP: sợi thủy tinh thành lớp đôi cách nhau **3,0 mm**.

**Ứng suất nén TTGH sử dụng (7.6.3.2, tr.56–57):**

| Loại gối | Giới hạn | pt |
|---|---|---|
| PEP | `σs ≤ 1,00·G·S` và `σs ≤ 5,5 MPa` | (69), (70) |
| FGP | `σs ≤ 1,25·G·Si` và `σs ≤ 7 MPa` | (71), (72) |
| CDP | `σs ≤ 20 MPa` và `σL ≤ 14 MPa` | (73), (74) |
| Chất dẻo cốt thép (phương pháp A) | `σs ≤ 1,25·G·Si` và `σs ≤ 8,6 MPa` | (75), (76) |

- Có thể **tăng 10%** khi ngăn được biến dạng cắt.
- FGP: `Si` dựa trên `hri` = khoảng cách lớn nhất giữa tâm các lớp cốt đôi.

**Độ lún (7.6.3.3, tr.57):**

- Thêm vào quy định 7.5.3.6. FGP (không có số liệu sản phẩm): **1,5 lần** lún của gối cốt thép cùng hệ số hình dạng.
- PEP hoặc một lớp trong của gối cốt thép, hoạt tải tức thời + tĩnh tải ban đầu, không xung kích: lún **≤ 0,09·hri** (⚠ bản in ghi "009hri", xem `LOI-IN.md`).
- CDP: `εs = σs / Ec` — pt (77); `Ec` = **207 MPa** khi không có thí nghiệm.

**Cắt (7.6.3.4, tr.57–58):**

- PEP, FGP, cốt thép: `hrt ≥ 2·ΔS` — pt (78).
- CDP: `hrt ≥ 10·ΔS` — pt (79). `hrt` = giá trị nhỏ hơn của tổng lớp chất dẻo hoặc bề dày gối.
- Mô đun cắt CDP để tính lực gối: `G = 2·σs ≥ 13,8 MPa` — pt (80), chép đúng bản in.

**Chuyển vị xoay (7.6.3.5, tr.58–59):**

- **Điều 7.6.3.5.1 Tổng quát (tr.58):** áp dụng ở TTGH sử dụng. Chuyển vị xoay lấy bằng tổng lớn nhất do mặt gối đặt ban đầu không song song trục dầm và xoay đầu dầm do tải và chuyển vị cưỡng bức. Ứng suất là ứng suất lớn nhất ứng với tải gây góc xoay lớn nhất.
- Công thức chỉ có ở 7.6.3.5.2, cho **CDP** (`θL` góc quay lớn nhất do hoạt tải TTGH sử dụng, hệ số 1,0):

| Công thức | pt |
|---|---|
| `εt = εc + θs·L/(2·tp) < 0,2` | (81) |
| `εc = σs / Ec` | (82) |
| `θs ≤ 0,80·(2·tp·εc / L)` | (83) |
| `θL ≤ 0,20·(2·tp·εc / L)` | (84) |

**Ổn định (7.6.3.6, tr.59):** tổng chiều dày tấm gối **≤ min(L/3, W/3, D/4)**.

**Cốt tăng cường (7.6.3.7, tr.59):** FGP: cường độ sợi thủy tinh mỗi phương **≥ 15,2·hri** (N/mm); `hri` = trung bình hai lớp kề cốt.
Có lỗ: tăng theo bội số 2 × chiều rộng nguyên / chiều rộng trừ lỗ. Gối cốt thép: theo 7.5.3.5.

**Động đất (7.6.3.8):** như 7.5.3.7.

## G. Đồng thiếc, gối đĩa, dẫn hướng, tấm đệm, neo, ăn mòn — Điều 7.7–9 (tr.59–65)

### G.1 Mặt trượt hợp kim đồng (7.7, tr.59–60)

- **Điều 7.7.1 Vật liệu (tr.59–60):** dùng cho mặt trượt phẳng (tịnh tiến), mặt trượt cong (tịnh tiến + xoay hạn chế), chốt hoặc xilanh bạc lót cho gối xoay lớn. Gối di động trượt đồng phải đánh giá khả năng chịu cắt và ổn định dưới tải ngang.
- AASHTO M107 (ASTM B22), hợp kim **C90500, C91100 hoặc C86300**.
- Mặt đối tiếp: thép kết cấu, độ cứng Brinell **lớn hơn đồng thiếc ít nhất 100 điểm**; gia công máy khớp hình học.
- **Hệ số ma sát (7.7.2):** theo thí nghiệm. Không có thí nghiệm: **0,1** (đồng thiếc tự bôi trơn); **0,4** (loại khác).

**Bảng 8 — Ứng suất nén (tr.60).** Lời văn 7.7.3: tổ hợp tĩnh tải + hoạt tải **TTGH sử dụng** không vượt Bảng 8.
⚠ Tên Bảng 8 in "TTGH **cường độ**" (xem `LOI-IN.md`).

| Hợp kim đồng thiếc, AASHTO M107 (ASTM B22) | Ứng suất nén (MPa) |
|---|---|
| C90500 — Loại 1 | **13,8** |
| C91100 — Loại 2 | **13,8** |
| C86300 — Loại 3 | **55** |

**Điều 7.7.4 Khe hở và mặt đối tiếp (tr.60):** mặt đối tiếp bằng thép, gia công chính xác bằng máy khớp hình học bề mặt đồng thiếc để đỡ tựa và tiếp xúc đồng đều.

### G.2 Gối đĩa (7.8, tr.60–62)

- **Điều 7.8.1 Tổng quát (tr.60–61):** bản in (đã soi ảnh tr.60): "kích thước … phải được định sao cho các bộ phận kim loại có tiếp xúc chặt chẽ để chuyển vị hoặc sự xoay thêm sẽ không xảy ra dưới tổ hợp bất lợi nhất của các chuyển vị và các góc xoay thiết kế ở TTGH cường độ".
  ⚠ Câu in đọc theo chữ là *yêu cầu* tiếp xúc chặt để chặn chuyển vị — ngược với mục đích gối đĩa (phải quay/chuyển vị tự do) và với 7.4.3 gối chậu ("sự tiếp xúc hoặc bó lại giữa các thành phần kim loại không ngăn ngừa tiếp tục chuyển vị hoặc quay thêm"). Hiểu hợp lý: kích thước sao cho **không xảy ra** tiếp xúc cứng kim loại–kim loại làm cản chuyển vị/xoay thêm. Thiết kế cho `θu` theo **Điều 4.2.2.2**. Trục quay ở giữa chiều cao đĩa. Đĩa uretan giữ bằng thiết bị định vị chắc chắn.
- Vòng giới hạn (nếu dùng): cao **≥ 0,03·Dd**.
- Vòng giới hạn: vòng thép hàn vào tấm trên/dưới hoặc hốc lõm tròn trong tấm, giữ một phần chất dẻo chống giãn ngang.
- **Điều 7.8.2 Vật liệu (tr.61):** uretan polyete nguyên khai, độ cứng **Shore D 45–65**. Kim loại: M270M cấp 250, 345, 345W, hoặc ASTM A240M.
- **TTGH sử dụng (7.8.3):**
  - Lún tức thời dưới tổng tải **≤ 10%** chiều dày đĩa không ứng suất; lún thêm do từ biến **≤ 8%**.
  - Các thành phần gối không tách rời.
  - Ứng suất nén trung bình trên đĩa **≤ 35 MPa** (mặt ngoài không thẳng đứng: dùng diện tích mặt bằng nhỏ nhất).
  - Có mặt trượt PTFE: ứng suất PTFE theo 7.2.4; đưa mô men do đĩa vào phân tích.
- Cơ cấu chịu cắt (7.8.4): chịu lực ngang mọi phương **lớn hơn của** lực cắt thiết kế **hoặc 15%** tải đứng thiết kế TTGH sử dụng.
- Tấm thép trên và dưới (7.8.5): **≥ 0,045·Dd** (tiếp xúc dầm thép hoặc tấm phân bố); **≥ 0,06·Dd** (đặt trên vữa hoặc bê tông).

### G.3 Dẫn hướng và kiềm chế (7.9, tr.62–63)

- **Điều 7.9.1 Tổng quát (tr.62):** chi tiết dẫn hướng ngăn chuyển vị theo một phương; chi tiết kiềm chế cho phép chuyển vị giới hạn theo một hoặc nhiều phương. Mặt tiếp xúc trượt: vật liệu ma sát thấp.
- **Lực thiết kế (7.9.2):** lực ngang tổ hợp Cường độ, **không nhỏ hơn 15%** tổng lực đứng tổ hợp Sử dụng trên mọi gối của xà mũ **chia cho số gối có dẫn hướng** trên xà mũ.
  Động đất: tổ hợp Đặc biệt và Điều 9.9 Phần 3.
- **Điều 7.9.3 Vật liệu (tr.62):** gối thép — chi tiết dẫn hướng/kiềm chế bằng thép M270M (ASTM A709M) cấp 250, 345, 345W, hoặc thép không gỉ ASTM A240.
- Hình học (7.9.4): song song, đủ dài; trượt tự do phương bị kiềm chế **0,8 mm ≤ khe ≤ 1,6 mm**.
- Lực ngang đặt tại trọng tâm mặt tiếp xúc ma sát thấp; liên kết xét cắt và mô men lật (7.9.5.1).
- Ứng suất tiếp xúc PTFE TTGH cường độ (7.9.5.2): **≤ Bảng 5** dưới tải phải chịu, hoặc **1,25 lần** dưới tải ngắn hạn.
- Gắn vật liệu ma sát thấp (7.9.6): **ít nhất hai** trong ba cách: kẹp cơ học, dán keo, khóa cài cơ học.
- Hệ gối khác (7.10): phải xác định thí nghiệm, gồm tải kéo dài và tải lặp.

### G.4 Tấm đệm và neo (Điều 8, tr.64–65)

- Tấm đệm (8.1): đủ cứng; ứng suất kết cấu đỡ theo Phần 5 hoặc 6; thay gối được trong chiều cao kích quy định.
  **Không quy định: dùng chiều cao kích 10 mm.**
- Phân bố tải qua lớp vữa nền: độ dốc ngang/đứng **1,5 : 1** từ mép cấu kiện nhỏ nhất chịu nén.
- **Tấm đệm vát (8.2):** dưới tải thường xuyên tiêu chuẩn, nhiệt độ trung bình năm, TTGH sử dụng hệ số 1,0:
  độ nghiêng mặt dưới dầm **> 0,01 rad** → phải dùng tấm đệm vát.
- Neo (8.3.1): kéo theo Điều 13.2.10.2 Phần 6; cắt theo 13.2.12 Phần 6; kéo + cắt theo 13.2.11 Phần 6;
  ép tựa bê tông theo **Điều 7.5 Phần 5**, hệ số `m` theo phân bố ứng suất không đều.
- Động đất (8.3.2): cốt thép quanh bu lông neo; tính ma sát cắt cho mặt nứt tiềm năng.

### G.5 Chống ăn mòn (Điều 9, tr.65)

Phần thép lộ không bằng thép không gỉ: phủ kẽm, mạ kẽm nóng hoặc sơn phủ.

## I. Quy ước dùng cho skill

- Hỏi **gối cao su** → hỏi rõ phương pháp A hay B. Nêu hệ số hình dạng pt (38) **kèm cảnh báo lỗi in (L − W)**.
  Phương pháp B: kiểm (40), (41), (42), ổn định (58), cốt thép (63)–(64), lún (65)–(67).
  Phương pháp A: ứng suất (69)–(76), cắt (78), ổn định min(L/3, W/3, D/4).
- Hỏi **ổn định gối phương pháp B** → nói rõ pt (59) in thiếu mẫu số. Không tự tính A khi chưa xác nhận.
- Hỏi **hệ số ma sát PTFE** → Bảng 6, nội suy theo ứng suất; nhắc chỉ có hàng 20 °C.
- Hỏi **gối chậu** → `hr ≥ 3,33·Dp·θu`, đệm ≤ 25 MPa, đáy chậu (27)–(30), vách (31)–(33), vành (34)–(37); `θu` cộng hai dung sai 0,005 rad.
- Hỏi **lực ngang truyền qua gối** → (12) ma sát hoặc (13) biến dạng cắt; dẫn hướng ≥ 15% tải đứng (7.9.2).
- Hỏi **khe co giãn** → khe hở (1)–(2), răng lược, khe mô đun: Bảng 2, xe hai trục cho cường độ, IM 75%, tải ngang 20%, Bảng 3.
- Mọi câu trả lời có số: **công thức → thay số → kết quả → ĐẠT/KHÔNG ĐẠT**, kèm dòng "cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ".
- Chưa có lệnh script cho Phần 14. Tra số và tính tay theo pt đã dẫn.

## J. Đề nghị kiểm tra ngẫu nhiên

Đã soi ngày 2026-12-01 bằng ảnh trang: mọi bảng (2–8) và mọi công thức (1)–(84) đều chép từ ảnh.
Người dùng nên mở PDF và soi thêm:

1. Bảng 5, tr.39 — 4 cột ứng suất PTFE.
2. Bảng 6, tr.40 — hàng "có chất độn" 0,24 / 0,170 / 0,090 / 0,060.
3. pt (38), tr.46 — xác nhận bản in là `(L − W)`.
4. pt (59), tr.51 — xác nhận mẫu số bị mất.
5. 7.5.3.5, tr.52 — xác nhận "15mm".
6. pt (31) và (33), tr.44–45 — vách chậu.
