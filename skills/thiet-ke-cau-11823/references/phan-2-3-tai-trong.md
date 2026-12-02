# Hệ số cơ bản — TCVN 11823:2017 (đã đối chiếu văn bản gốc Phần 3)

> Nguồn: TCVN 11823-3:2017 "Thiết kế cầu đường bộ — Phần 3: Tải trọng và hệ số tải trọng"
> (biên soạn theo AASHTO LRFD; số điều khoản đã đánh số lại so với AASHTO).
> Bản PDF gốc: https://github.com/chieund/tcvn-thiet-ke-cau-duong/blob/main/tcvn-11823-2017/pdf/phan-03-tai-trong-va-he-so-tai-trong.pdf
> Danh mục nguồn đầy đủ 7 Phần + trang tra hiệu lực: `nguon-chuan.md`.
> Đã soi ảnh tr.13–17, 19–22, 24–29, 33–35 Phần 3 và tr.16–17 Phần 2 (2026-12-02): mọi mục A–H
> so từng số với ảnh trang in (PDF trang = trang in − 1). Chỗ bản in có vẻ sai: ⚠ tại chỗ.
> ⛔ Chỉ dùng số liệu trong file này. Ngoài phạm vi file → bảo người dùng kiểm tra trực tiếp
> bản chuẩn, không đoán, không lấy số của AASHTO LRFD ấn bản mới hoặc 22TCN 272-01.

## A. Trạng thái giới hạn và tổ hợp — Điều 4.1 (tr.13–15), Bảng 3 (Phần 3, tr.16)

**Ý nghĩa (Điều 4.1, tr.14):** `Q = Σ ηi·γi·Qi` (pt 1, tr.13); γi theo Bảng 3, 4 và 5.
- **Cường độ I**: tổ hợp cơ bản với xe tiêu chuẩn, **không xét gió**.
- **Cường độ II**: xe đặc biệt / cấp phép xe quá tải, không xét gió.
- **Cường độ III**: gió vượt 25 m/s.
- **Cường độ IV**: tỷ lệ tĩnh tải/hoạt tải rất lớn.
- **Cường độ V**: xe tiêu chuẩn + gió 25 m/s.
- **Đặc biệt I**: có động đất (γ_EQ theo dự án). **Đặc biệt II**: va tàu/xe, lũ kiểm tra.
- **Sử dụng I**: khai thác bình thường + gió 25 m/s, mọi tải trị số danh định
  (dùng kiểm soát võng kết cấu kim loại vùi, bề rộng vết nứt BTCT thường, ổn định mái dốc).
- **Sử dụng II**: giới hạn chảy kết cấu thép, trượt bu lông cường độ cao.
- **Sử dụng III**: kéo trong KCT DƯL (kiểm soát nứt), ứng suất kéo chính bản bụng dầm phân đoạn.
- **Sử dụng IV**: kéo cột bê tông DƯL.
- **Mỏi I**: tuổi thọ mỏi vô hạn. **Mỏi II**: tuổi thọ mỏi hữu hạn.

**Hệ số cho (LL + IM)** theo dòng tổ hợp (Bảng 3):

| Tổ hợp | γ(LL+IM) |
|---|---|
| Cường độ I | **1,75** |
| Cường độ II | **1,35** |
| Cường độ V | **1,35** |
| Đặc biệt II | 0,50 (hoạt tải chiết giảm) |
| Sử dụng I | 1,00 |
| Sử dụng II | 1,30 |
| Sử dụng III | 0,80 |
| Mỏi I | 1,50 |
| Mỏi II | 0,75 |

- Cường độ III / IV: cột LL trong Bảng 3 là "—"; gió WS Cường độ III hệ số 1,40;
  Cường độ IV: dùng khi tĩnh tải/hoạt tải rất lớn (γp của DC = **1,50**, Bảng 4).

**Bảng 3 đầy đủ (tr.16, chép theo ảnh; "—" = không xét, ô trống trong bản in ghi "(trống)"):**

| Tổ hợp | DC DD DW EH EV ES EL PS CR SH | LL IM CE BR PL LS | WA | WS | WL | FR | TU | TG | SE | EQ | CT | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cường độ I (trừ ghi chú) | γp | 1,75 | 1,00 | — | — | 1,00 | 0,50/1,20 | γTG | γSE | — | — | — |
| Cường độ II | γp | 1,35 | 1,00 | — | — | 1,00 | 0,50/1,20 | γTG | γSE | — | — | — |
| Cường độ III | γp | — | 1,00 | 1,40 | — | 1,00 | 0,50/1,20 | γTG | γSE | — | — | — |
| Cường độ IV | γp | — | 1,00 | — | — | 1,00 | 0,50/1,20 | — | — | — | (trống) | (trống) |
| Cường độ V | γp | 1,35 | 1,00 | 0,40 | 1,0 | 1,00 | 0,50/1,20 | γTG | γSE | — | (trống) | — |
| Đặc biệt I | 1,0 ⚠ | γEQ | 1,00 | — | — | 1,00 | — | — | — | 1,00 | (trống) | — |
| Đặc biệt II | γp | 0,50 | 1,00 | — | — | 1,00 | — | — | — | — | 1,00 | 1,00 |
| Sử dụng I | 1,00 | 1,00 | 1,00 | 0,30 | 1,0 | 1,00 | 1,00/1,20 | γTG | γSE | — | (trống) | — |
| Sử dụng II | 1,00 | 1,30 | 1,00 | — | — | 1,00 | 1,00/1,20 | — | — | — | (trống) | — |
| Sử dụng III | 1,00 | 0,80 | 1,00 | — | — | 1,00 | 1,00/1,20 | γTG | γSE | — | (trống) | — |
| Sử dụng IV | 1,00 | — | 1,00 | 0,70 | — | 1,00 | 1,00/1,20 | — | 1,0 | — | (trống) | — |
| Mỏi I — chỉ LL, IM & CE | — | 1,50 | — | — | — | — | — | — | — | — | — | — |
| Mỏi II — chỉ LL, IM & CE | — | 0,75 | — | — | — | — | — | — | — | — | (trống) | — |

- EQ, CT, CV: "chỉ một trong các tải trọng đồng thời" (tiêu đề cột bản in).
- ⚠ Đặc biệt I, cột DC…SH: bản in ghi **1,0**, không phải γp như các dòng cường độ/Đặc biệt II
  (AASHTO LRFD ghi γp). Giữ nguyên bản in; khi dùng Đặc biệt I nên xác nhận với chủ đầu tư.
- TU: trị lớn (1,20) dùng tính biến dạng, trị nhỏ dùng cho tác động khác (tr.15).
- **Ngoại lệ**: kết cấu hộp dạng bản theo Điều 9 Phần 12 → γ(LL và IM) = **2,0** (Điều 4.1, tr.15).
- Tổ hợp con bất lợi hơn phải được xét; mỗi tổ hợp kiểm cả trị dương lẫn âm (Điều 4.1, tr.15).
- Tải trọng nào làm giảm tác dụng tải khác → lấy giá trị **nhỏ nhất** của nó; tải thường xuyên
  làm tăng ổn định/khả năng chịu tải → phải xét cả trị **tối thiểu** của γ (Điều 4.1, tr.15).
- Cầu thi công phân đoạn, TTGH sử dụng: `DC + DW + EH + EV + ES + WA + CR + SH + TG + EL + PS` (pt 2, tr.15).
- Ổn định tổng thể khối đất sau tường chắn, mái đất (có/không móng, móng nông hay sâu): đánh giá ở TTGH sử dụng theo **Tổ hợp Sử dụng I**, hệ số sức kháng theo **Điều 5.6 và Điều 6.2.3 Phần 11** (Điều 4.1 Phần 3, tr.15).
- KCPD bê tông, TTGH cường độ: phân tích giản hóa có thể dùng γTU = **0,50** với I mặt cắt nguyên của cột/thân trụ; phân tích chính xác dùng γTU = **1,0** với I mặt cắt nứt một phần. γPS, γCR, γSH = **0,5** tương tự (kết cấu không phân đoạn, I nguyên). KCPD thép: γTU, γPS, γCR, γSH = **1,0** (Điều 4.1, tr.15).

## B. Hệ số tải trọng thường xuyên γp — Bảng 4 (Phần 3, tr.17)

| Tải | Lớn nhất | Nhỏ nhất |
|---|---|---|
| DC — cấu kiện & thiết bị phụ | **1,25** | **0,90** |
| DC — riêng Cường độ IV | 1,50 | 0,90 |
| DW — lớp phủ mặt & tiện ích | **1,50** | **0,65** |
| EH — áp lực đất ngang: chủ động | 1,50 | 0,90 |
| EH — nghỉ | 1,35 | 0,90 |
| EH — chủ động cho tường neo | 1,35 | N/A |
| ES — đất chất thêm | 1,50 | 0,75 |
| EV — áp lực đất đứng: tường chắn & mố | 1,35 | 1,00 |
| EV — ổn định tổng thể | 1,00 | N/A |
| EV — kết cấu vùi cứng | 1,30 | 0,90 |
| EV — khung cứng | 1,35 | 0,90 |
| EV — cống hộp & kim loại lượn sóng | 1,50 | 0,90 |
| EV — cống nhựa dẻo | 1,30 | 0,90 |
| EV — kết cấu vùi mềm, các loại khác | 1,95 | 0,90 |
| DD — ma sát âm (cọc α Tomlinson / cọc λ / cọc khoan O'Neill-Reese 1999) | 1,4 / 1,05 / 1,25 | 0,25 / 0,30 / 0,35 |
| EL — cưỡng bức tích lũy thi công | 1,00 | 1,00 |

(Các mục EV "kết cấu vùi cứng/khung cứng/cống…" theo đúng thứ tự bản in; cống hộp & kim loại lượn
sóng, cống nhựa dẻo, các loại khác là ba dòng con của "kết cấu vùi mềm".)

γTG (gradien nhiệt, nếu không có thông tin riêng): **0,0** ở cường độ & đặc biệt; **1,0** ở sử dụng
khi không xét hoạt tải; **0,50** ở sử dụng khi xét hoạt tải. γSE (lún): thiếu quy định → 1,0 (tr.15).

**Bảng 5 — γP cho tải thường xuyên do tích lũy biến dạng (tr.17):**

| Cấu kiện | PS | CR, SH |
|---|---|---|
| KCPT thi công phân đoạn; KCPD bê tông đỡ KCPT phân đoạn (Điều 11.4, 11.5) | 1,0 | γP của DC, Bảng 4 |
| KCPT bê tông — không thi công phân đoạn | 1,0 | 1,0 |
| KCPD đỡ KCPT không phân đoạn — dùng Ig | 0,5 | 0,5 |
| KCPD đỡ KCPT không phân đoạn — dùng I có hiệu | 1,0 | 1,0 |
| KCPD bằng thép | 1,0 | 1,0 |

## B2. Hệ số tải trọng thi công, kích, bản trực hướng — Điều 4.2–4.4 (Phần 3, tr.18, đã soi ảnh)

- **Điều 4.2 Hệ số tải trọng dùng cho tải trọng thi công.**
  - **4.2.1 TTGH cường độ:** xét mọi tổ hợp cường độ thích hợp trong Bảng 3. Khi xét Cường độ I, III, V trong thi công: γ cho tải trọng kết cấu và phụ kiện **≥ 1,25**. Trừ khi có quy định khác, γ của tải thi công cho thiết bị và mọi hiệu ứng xung kích của nó **≥ 1,5** trong Cường độ I. γ gió trong Cường độ III **≥ 1,25**.
  - **4.2.2 Độ võng ở TTGH sử dụng:** khi hợp đồng không quy định riêng, đánh giá độ võng thi công theo **Tổ hợp Sử dụng I**; ngoại trừ cầu thi công phân đoạn, tĩnh tải thi công được bổ sung vào Sử dụng I với γ = **1,0**. Cầu thi công phân đoạn: tổ hợp và giới hạn ứng suất theo Điều 14.2.3 Phần 5. Độ võng cho phép khi thi công phải chỉ rõ trong hồ sơ thiết kế.
- **Điều 4.3 Hệ số tải trọng cho lực kích nâng hạ KCN và lực kéo sau cáp DƯL.**
  - **4.3.1 Lực kích:** trừ khi có quy định đặc biệt, lực kích thiết kế trong khai thác **≥ 1,3 lần** phản lực gối liền kề điểm kích do tải thường xuyên. Kích dầm không dừng giao thông: thêm phản lực do hoạt tải theo kế hoạch duy trì giao thông × hệ số hoạt tải.
  - **4.3.2 Lực thiết kế vùng neo kéo sau** = **1,2 lần** lực kích kéo căng cáp lớn nhất.
- **Điều 4.4 Hệ số tải trọng cho bản trực hướng:** khi đánh giá mỏi mối hàn sườn dọc vào chi tiết khoét lỗ ở bụng dầm ngang và mối hàn sườn vào bản mặt, γLL của Mỏi I nhân thêm **1,5**.

## C. Hoạt tải HL-93 — Điều 6.1.1–6.1.3 (Phần 3, tr.20–25)

**Xe tải thiết kế** (6.1.2.2, Hình 1, tr.21) — 3 trục:
- Trục trước: **35 kN**; hai trục sau: mỗi trục **145 kN**.
- Khoảng cách trục trước → trục sau đầu tiên: **4 300 mm**.
- Khoảng cách 2 trục sau: thay đổi **4 300 → 9 000 mm** để gây ứng lực lớn nhất.
- Khoảng cách bánh xe ngang trục: 1 800 mm. Tim bánh xe không gần hơn (6.1.3.1, tr.25):
  **600 mm** tính từ mép làn xe thiết kế (thiết kế các bộ phận khác); **300 mm** tính từ mép đá vỉa
  hay lan can (khi thiết kế bản hẫng). Hình 1 ghi "600 mm nói chung / 300 mm mút thừa của mặt cầu".
- Hai xe tải trong cùng làn: chỉ dùng cho mô men âm và phản lực gối giữa, trục trước xe này cách trục sau xe kia **là 15 000 mm** (6.1.3.1, tr.24 — xem mục "Ứng lực bất lợi nhất" bên dưới).
- Đường cấp IV trở xuống: được nhân tải trọng trục với **0,50 hoặc 0,65** nếu có yêu cầu.

**Xe hai trục thiết kế / Tandem** (6.1.2.3, tr.21–22): cặp trục **110 kN** mỗi trục, cách nhau
**1 200 mm**; bánh cách nhau 1 800 mm. Cùng quy định giảm 0,5/0,65 cho đường cấp ≤ IV.

**Tải trọng làn thiết kế** (6.1.2.4, tr.22): **9,3 N/mm (= 9,3 kN/m) phân bố đều dọc cầu**,
ngang cầu phân bố trên chiều rộng **3 000 mm**. **Không xét lực xung kích** với tải làn.
*(TCVN không có thành phần tải trọng tập trung trong tải làn — đừng chép "8 kip/117 N/mm"
từ các bản AASHTO khác.)*

**Diện tích tiếp xúc lốp** (6.1.2.5, tr.22): hình chữ nhật rộng **510 mm**, dài **250 mm**, áp lực đều.

**Làn thiết kế**: Hình 1 (tr.21) ghi "Làn thiết kế 3500 mm"; tải xe/làn chiếm **3 000 mm** ngang
trong một làn (6.1.2.1, tr.21). Số làn thiết kế = phần nguyên của **w/3600**
(w = bề rộng khoảng trống lòng đường giữa hai đá vỉa/rào chắn, mm) (6.1.1.1, tr.20).
Làn giao thông hẹp hơn 3600 mm: số làn thiết kế = số làn giao thông, bề rộng làn thiết kế = bề rộng
làn giao thông. Lòng đường **6000–7200 mm**: 2 làn thiết kế, mỗi làn bằng nửa bề rộng lòng đường.

**Ứng lực bất lợi nhất** (6.1.2.1, 6.1.3.1, tr.24) = lớn hơn trong:
1. Tandem + tải làn; 2. Xe tải thiết kế + tải làn;
3. Riêng mô men âm giữa các điểm uốn ngược chiều (khi tải rải đều trên mọi nhịp) & phản lực
   gối giữa: **90%** hiệu ứng của **2 xe tải** + **90%** tải làn. Trục trước xe này cách trục sau
   xe kia **là 15 000 mm** (bản in ghi một giá trị, không ghi "tối thiểu"); khoảng trục 145 kN
   của mỗi xe lấy **4 300 mm** (6.1.3.1, tr.24).

**Bỏ trục không bất lợi** (6.1.3.1, tr.25): "Các trục bánh xe không gây ra ứng lực lớn nhất
đang xem xét phải bỏ qua."

**Đặt tải làn** (6.1.3.1, tr.25): nguyên văn "chiều dài của làn xe thiết kế hoặc một phần của nó
mà gây ra ứng lực lớn nhất phải được chất tải trọng làn thiết kế"; cả tải làn và vị trí bề rộng
3000 mm của mỗi làn đặt sao cho gây ứng lực lớn nhất. Diễn giải (không phải nguyên văn) cho dầm liên
tục: chất lên các đoạn đường ảnh hưởng cùng dấu với ứng lực đang xét.

## D. Hệ số xung kích IM — Bảng 10, Điều 6.2 (Phần 3, tr.28)

Hệ số áp dụng cho tải trọng tĩnh: **(1 + IM/100)**. Chỉ nhân vào **xe tải/tandem** (không kể lực
ly tâm và lực hãm); **không** áp dụng cho tải làn và tải trọng bộ hành.

| Cấu kiện | IM |
|---|---|
| Mối nối bản mặt cầu — mọi TTGH | **75%** |
| Mọi cấu kiện khác — TTGH mỏi & nứt gãy | **15%** |
| Mọi cấu kiện khác — các TTGH còn lại | **33%** |
| Kết cấu vùi (cống, theo Phần 12) — Điều 6.2.2, pt (12) | **IM = 33·(1,0 − 4,1×10⁻⁴·D_E) ≥ 0%**, D_E = chiều dày tối thiểu lớp đất phủ trên kết cấu (mm). Suy ra (không ghi trong bản in): IM = 0 khi D_E ≥ ≈2 439 mm |

**Không cần xét xung kích**: tường chắn không nhận phản lực đứng từ KCTP; móng nằm hoàn
toàn dưới đất (6.2.1). Được chiết giảm IM (trừ mối nối) nếu kiểm chứng theo Điều 7.2.1 Phần 4.

## E. Hệ số làn m — Bảng 7, Điều 6.1.1.2 (Phần 3, tr.20)

| Số làn chất tải | 1 | 2 | 3 | >3 |
|---|---|---|---|---|
| m | **1,20** | **1,00** | **0,85** | **0,65** |

- Xét **mọi tổ hợp số làn** có thể, lấy giá trị `m·(hiệu ứng)` bất lợi nhất.
- Tải người đi được tính như **một làn chất tải** khi tổ hợp với làn xe.
- **Không** dùng m cùng với hệ số phân bố hoạt tải gần đúng (Điều 6.2.2/6.2.3 Phần 4)
  — chúng đã chứa sẵn m — **ngoại trừ** quy tắc đòn bẩy và dầm ngoài cầu hệ dầm-bản liên hợp
  (Điều 6.2.2.2.4 Phần 4).
- Mỏi: một xe tải thiết kế, **không nhân m**; nếu dùng hệ số phân bố gần đúng (đã chứa
  1,20 của 1 làn) thì **chia lại cho 1,20** khi xét mỏi.

## F. Độ võng do hoạt tải — Điều 6.1.3.2 (Phần 3, tr.25) + Điều 5.2.6.2 (Phần 2, tr.16–17)

**Cách đặt tải** (6.1.3.2 Phần 3): võng lấy theo trị số **lớn hơn** của:
**(a)** chỉ xe tải thiết kế, hoặc **(b)** 25% xe tải thiết kế + tải trọng làn thiết kế.

**Giá trị áp dụng khi kiểm** (Điều 5.2.6.2 Phần 2, tr.16–17):
**tải trọng xe phải bao gồm lực xung kích** (IM); dùng hoạt tải của tổ hợp **Sử dụng I** (γLL = 1,00);
**phải áp dụng Điều 6.1.1.2 Phần 3** (hệ số làn m, Bảng 7). Với hệ dầm thẳng, độ cứng một dầm có thể
lấy bằng độ cứng toàn mặt cắt (gồm lan can, lề, dải phân cách liên tục) chia cho số dầm.

| Trường hợp | Giới hạn |
|---|---|
| Tải trọng xe nói chung | **L/800** |
| Tải trọng xe và/hoặc người đi bộ | **L/1000** |
| Tải trọng xe ở phần hẫng | **L/300** |
| Tải xe và/hoặc người đi bộ ở phần hẫng | **L/375** |

Các giới hạn trên "có thể xem xét cho kết cấu thép, bê tông" khi thiếu tiêu chuẩn khác
(L = chiều dài nhịp). Mặt cầu bản trực hướng có giới hạn riêng (tr.17–18). Khi xét võng tuyệt đối lớn nhất với hệ dầm thẳng: đặt tải **tất cả
các làn**, mọi cấu kiện chịu lực coi như võng như nhau. Các tiêu chuẩn võng này là
**tuỳ chọn**, trừ: mặt cầu trực hướng (bắt buộc), kết cấu ba mặt bê tông đúc sẵn
(Điều 14.5.9 Phần 12), mặt cầu mạng dầm kim loại/bê tông (Điều 5.2 Phần 9).
Nguồn PDF: https://github.com/chieund/tcvn-thiet-ke-cau-duong/blob/main/tcvn-11823-2017/pdf/phan-02-tong-the-va-dac-diem-vi-tri-cau.pdf

## G. Mỏi — Điều 6.1.4 (Phần 3, tr.26–27)

Một **xe tải thiết kế duy nhất** mỗi làn, khoảng cách 2 trục sau cố định **9 000 mm**,
**IM = 15%** (Bảng 10), không nhân hệ số làn (6.1.1.2). Chu kỳ ứng lực và ADTT quyết định phân
loại Mỏi I/II (Phần 6 cho thép). Phân tích gần đúng: dùng hệ số phân bố cho **một làn** (6.1.4.3.2).

`ADTT_SL = p × ADTT` (pt 11, tr.26); ADTT = số xe tải/ngày một chiều, trung bình trong tuổi thọ thiết kế.

**Bảng 9 — Tỷ lệ xe tải trong một làn, p (tr.27):** 1 làn có thể cho xe tải → **1,00**;
2 làn → **0,85**; ≥ 3 làn → **0,80**.

**Tải bộ hành PL** (6.1.6, tr.27): lề bộ hành rộng hơn 600 "m" ⚠ → **3×10⁻³ MPa**, tính đồng thời
với hoạt tải xe; cầu chỉ cho người đi bộ/xe đạp → **4×10⁻³ MPa**. Xe có thể đi vào lề bộ hành →
không tính tải bộ hành đồng thời với hoạt tải xe. ⚠ Bản in ghi "600m"; theo ngữ cảnh (AASHTO: 2,0 ft)
phải là 600 **mm**.

## H. Tải trọng ngang khác — Điều 6.3, 6.4, 8.1.2–8.1.3 (Phần 3, tr.28–29, 33–35)

- **CE ly tâm** (6.3, tr.28–29): `CE = C × (trọng lượng trục xe tải hoặc xe hai trục)`,
  **C = f·v²/(gR)** (pt 13); **f = 4/3** cho tổ hợp khác mỏi, **f = 1,0** cho mỏi;
  v = tốc độ thiết kế (m/s), không nhỏ hơn trị số theo cấp đường TCVN 4054:2005; g = 9,807 m/s²;
  R = bán kính cong của làn (m). Tác dụng ngang, **cao 1 800 mm** trên mặt đường; có nhân m
  (6.1.1.2). Có thể xét giảm hiệu ứng lật do siêu cao.
- **BR lực hãm** (6.4): lấy **lớn hơn** của: (a) **25%** tổng trọng lượng các trục của
  xe tải/tandem thiết kế; (b) **5%** của (xe tải thiết kế + tải làn) hoặc (tandem + tải làn).
  Đặt trên **tất cả các làn chất tải** theo 6.1.1.1, cùng một chiều, có nhân **m** (6.1.1.2).
  Điểm đặt nằm ngang cách mặt đường **1 800 mm**, theo chiều dọc gây ứng lực lớn nhất
  (Điều 6.4, tr.29).
- **WL gió lên hoạt tải** (8.1.3, tr.35): khi có xe trên cầu; dải lực di động, gián đoạn
  **1,46 N/mm**, vuông góc kết cấu, cao **1 800 mm** trên mặt đường. (Gió 25 m/s là điều kiện của
  tổ hợp Cường độ V / Sử dụng I, Điều 4.1 — 8.1.3 không ghi tốc độ.) Gió không vuông góc:

  | Góc chéo (độ) | 0 | 15 | 30 | 45 | 60 |
  |---|---|---|---|---|---|
  | Vuông góc (N/mm) | 1,46 | 1,28 | 1,20 | 0,96 | 0,50 |
  | Song song (N/mm) | 0,00 | 0,18 | 0,35 | 0,47 | 0,55 |

  (Bảng 15, tr.35.)
- **WS gió ngang lên kết cấu** (8.1.2.1, tr.33): `PD = 0,0006·V²·At·Cd ≥ 1,8·At` (kN) (pt 17);
  V = tốc độ gió thiết kế theo pt (16) (m/s); At = diện tích chắn gió (m²); Cd theo Hình 4 (tr.34).
  Gió dọc KCTP mặt trước đặc: 0,25 lần gió ngang (8.1.2.2, tr.35). Pt (16) và Bảng 14 (hệ số S)
  không chép ở đây — tra bản gốc tr.32–33.

## I. Việc chọn sơ bộ kinh nghiệm (KHÔNG phải quy định chuẩn — chỉ để khởi động)

- Chiều cao dầm chủ BTCT DƯL giản đơn: **h ≈ L/15 ~ L/20**; Super-T nhịp 24–36 m phổ biến
  h = 1,4–2,0 m. Nhịp bản: bề rộng dầm ≤ 2,0–2,4 m; bản mặt cầu 200–250 mm.
- Chiều dày lớp BTV bảo vệ, hàm lượng thép tối thiểu, ứng suất cho phép: **chưa khóa** —
  thuộc Phần 5, hỏi tới thì nói cần tra TCVN 11823-5:2017.
