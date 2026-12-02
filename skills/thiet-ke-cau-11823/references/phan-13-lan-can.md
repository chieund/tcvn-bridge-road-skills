# Phần 13 — Lan can (TCVN 11823-13:2017)

> Số liệu chép từ bản in (text và ảnh trang 2026-12-01). Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 13_Lan-can.pdf` (28 trang).
> **Đã khóa:** 7.2 cấp thử nghiệm, Bảng 1, 7.3.3 Bảng 2 lực thiết kế lan can ô tô, 8 người đi bộ, 9 xe đạp, 10 kết hợp, 11 bó vỉa.
> **Đã khóa thêm trong `phan-13-lan-can-tiep.md`:** 7.3.4.1 pt (6)–(9), 7.3.4.2 pt (10)–(12), 7.3.4.3 pt (13)–(17), 7.3.5 pt (18)–(29), Hình 6–11 (Hình 7–11 chỉ minh họa).

## A. Phạm vi và nguyên tắc — Điều 1, 6 (tr.5, 9–10)

- Lan can cầu: rào chắn trên cầu để ngăn xe, người đi bộ, xe đạp rơi khỏi cầu. Chọn cấp thử nghiệm theo lưu lượng, tốc độ, loại xe.
- TTGH cường độ: tải theo Bảng 3 Phần 3; thiết kế lan can kết cấu theo Điều 5.4 Phần 5 (bê tông) và Điều 5.4 Phần 6 (thép).
- Lan can người đi bộ, xe đạp: tải theo Điều 8.2 và 9.3; phần hẫng mặt cầu theo tổ hợp cường độ của Bảng 3 Phần 3.
- TTGH đặc biệt: kiểm độ bền cực hạn của hệ thống lan can, dùng tải trọng Điều 7.3.3.

## B. Cấp thử nghiệm và tiêu chuẩn va — Điều 7.2 (tr.12–13)

Lựa chọn cấp thử nghiệm theo trọng lượng xe, tốc độ va và góc va (Bảng 1).

**Bảng 1 — Cấp thử nghiệm của lan can cầu và tiêu chuẩn thí nghiệm va (tr.13):**

| Đặc trưng xe | Xe con | Xe con | Xe tải thùng | Xe tải đơn | Xe kéo móc | Xe kéo móc | Xe kéo móc |
|---|---|---|---|---|---|---|---|
| W (kN) | **7** | **8** | **20** | **80** | **220** | **355** | **355** |
| B (mm) | **1 700** | **1 700** | **2 000** | **2 300** | **2 450** | **2 450** | **2 450** |
| G (mm) | **550** | **550** | **700** | **1 250** | **1 630** | **1 850** | **2 050** |
| Góc va (độ) | **20** | **20** | **25** | **15** | **15** | **15** | **15** |
| Tốc độ thí nghiệm (km/h) — TL1 | 50 | 50 | 50 | N/A | N/A | N/A | N/A |
| TL2 | 70 | 70 | 70 | N/A | N/A | N/A | N/A |
| TL3 | 100 | 100 | 100 | 80 | N/A | N/A | N/A |
| TL4 | 100 | 100 | 100 | N/A | 80 | N/A | N/A |
| TL5 | 100 | 100 | 100 | N/A | N/A | 80 | 80 |

- Ký hiệu W: trọng lượng xe; B: chiều rộng; G: chiều cao tâm trọng lực (dùng cho Ft trong pt 5, xem mục C).
- Bảng có 7 cột dữ liệu theo thứ tự ảnh: xe con (2 cột), xe tải thùng, xe tải đơn, xe kéo móc (3 cột). Cột kéo móc cuối có B = 2 450 mm, G = 2 050 mm.

## C. Lực thiết kế lan can đường ô tô — Điều 7.3.3 (tr.17–18)

- Lực thiết kế và hình học theo **Bảng 2**, minh họa Hình 6. Tải ngang và dọc trong Bảng 2 **không** tính đồng thời.
- Tất cả lực đặt vào cấu kiện thanh dọc. Phân bố tải dọc tới cột phải phù hợp tính liên tục của thanh ngang.
- Ký hiệu: `Ft` lực ngang theo cấp thử nghiệm (N); `G` chiều cao tâm trọng lực theo Bảng 1 (mm).
- Áp dụng TTGH đặc biệt và tổ hợp tải tương ứng trong Bảng 3 Phần 3, trừ khi Điều này quy định khác (tr.17).
- Chiều cao có hiệu của lực lật xe (tr.17): `He = G − 12·W·B / (2·Ft)` (pt 1)
  - G = chiều cao tâm trọng lực xe phía trên mặt cầu theo Bảng 1 (mm); W = trọng lượng xe theo cấp thử nghiệm, Bảng 1 (N);
    B = khoảng cách mép ngoài đến mép ngoài bánh xe trên một trục, Bảng 1 (mm); Ft = lực ngang theo cấp thử nghiệm "quy định trong Bảng 3" (N).
  - ⚠ Hệ số **12** trong pt 1: với G, B (mm), W, Ft (N) thì `W·B/(2·Ft)` đã có đơn vị mm; số 12 nghi là sót từ bản hệ đơn vị Anh (đổi ft → in). Hiểu hợp lý: `He = G − W·B/(2·Ft)`. Khi thiết kế dùng `He min` của Bảng 2.
  - ⚠ Ft dẫn "Bảng 3" — Ft nằm trong **Bảng 2** (Bảng 3 của Phần 13 không chứa Ft). Hiểu: Bảng 2.
- Lan can phải thỏa (tr.17):
  - `R̄ ≥ Ft` (pt 2)
  - `Ȳ ≥ He` (pt 3)
  - với `R̄ = ΣRi` (pt 4) và `Ȳ = Σ(Ri·Yi) / R̄` (pt 5); Ri = sức kháng của thanh lan can thứ i (N); Yi = khoảng cách từ mặt cầu tới thanh lan can thứ i (mm).

**Bảng 2 — Các lực thiết kế đối với lan can đường ô tô (tr.18):**

| Lực thiết kế và ký hiệu | TL-1 | TL-2 | TL-3 | TL-4 | TL-5 |
|---|---|---|---|---|---|
| Ft ngang (kN) | **60** | **120** | **240** | **240** | **550** |
| FL dọc (kN) | **20** | **40** | **80** | **80** | **183** |
| Fv thẳng đứng hướng xuống (kN) | **20** | **20** | **20** | **80** | **355** |
| Lt và LL (mm) | **1 220** | **1 220** | **1 220** | **1 070** | **2 440** |
| Lv (mm) | **5 500** | **5 500** | **5 500** | **5 500** | **12 200** |
| He min (mm) | **460** | **510** | **610** | **810** | **1 070** |
| Chiều cao lan can nhỏ nhất H (mm) | **685** | **685** | **685** | **810** | **1 070** |

- Hình 6: vị trí thẳng đứng và chiều dài phân bố ngang của lực.

## D. Lan can bê tông — Điều 7.3.4.1 (một phần, tr.18)

- Có thể thiết kế cường độ theo phương pháp đường chảy cho rào chắn và tường phòng hộ bê tông cốt thép hoặc DƯL.
- Sức kháng danh định `Rw` theo phương pháp đường chảy, pt (6): `Rw = (2/(2Lc − Lt)) · (8Mb + 8Mw·H + Mc·Lc²/H)`. Chi tiết pt (6)–(9) xem `phan-13-lan-can-tiep.md` mục A.

## E. Người đi bộ — Điều 8 (tr.26–27)

**Hình học (8.1):**
- Chiều cao nhỏ nhất lan can đường người đi bộ: **1 070 mm** tính từ mặt đường người đi bộ.
- Khoảng hở tịnh giữa cấu kiện: quả cầu **đường kính 150 mm không được lọt qua**.
- Dùng cả thanh ngang và thẳng đứng: khoảng hở 150 mm áp dụng cho phần **dưới thấp hơn 685 mm**; phần trên: quả cầu **200 mm** không lọt.
- Lưới dây xích hoặc tấm lưới kim loại: mặt lưới không rộng hơn **50 mm**.

**Tải trọng thiết kế (8.2):**
- Thanh ngang: `w = 0,37 N/mm` tác động đồng thời theo ngang và thẳng đứng.
- Mỗi bộ phận theo chiều dọc: tải tập trung **890 N** tại đỉnh, đồng thời với tải trên, theo hướng bất kỳ.
- Cột: lực ngang tập trung tại trọng tâm bộ phận dọc, hoặc tại **1 500 mm** trên mặt lề nếu tổng cao hơn 1 500 mm.
- Pt (30): `PLL = 890 + 0,73·L` (N), `L` là cự ly cột (mm).
- Lan can dây xích và lưới: bản in ghi `7,2×10⁻⁴ MPa` tác dụng thẳng góc lên toàn bộ bề mặt. **Ghi nhận đơn vị lạ (mục G).**
- Vị trí tác dụng: Hình 11.

## F. Xe đạp — Điều 9 (tr.28)

- Dùng cho cầu chuyên dùng xe đạp hoặc cầu cần bảo vệ đặc biệt người đi xe đạp.
- Chiều cao không nhỏ hơn **1 070 mm** đo từ mặt đường xe đạp. Vùng trên và dưới mỗi vùng ít nhất **685 mm**.
- Khoảng cách thanh ngang theo Điều 8.1. Nếu cần, thêm nẹp nhẵn hoặc mềm để không bị móc vào ghi đông.
- Tải thiết kế (9.3): khi cao lan can **trên 1 370 mm** do người thiết kế quy định. Dưới 1 370 mm: không nhỏ hơn Điều 8.2. Cột: áp dụng tại **1 370 mm** trên mặt người đi (trừ trường hợp cao trên 1 370 mm). Vị trí tải: Hình 12.

## G. Lan can kết hợp — Điều 10 (tr.29)

- Phần lan can ô tô theo Điều 7; phần người đi bộ/xe đạp theo Điều 8 và 9.
- Hình học: áp dụng Điều 7, 8, 9 cho từng phần tương ứng.
- **Không** tổ hợp đồng thời tải Điều 8 và 9 với tải va của ô tô.

## H. Bó vỉa và lề đường đi bộ — Điều 11 (tr.29)

- Kích thước ngang của đường xe chạy đo từ **đáy** mặt bó vỉa.
- Bó vỉa lề đi bộ cạnh đường ô tô là phần không tách rời của lan can; phải đạt thử nghiệm va chạm Điều 7.
- Lề đi bộ cùng bó vỉa rãnh thoát nước trên đường dẫn đầu cầu: chiều cao bó vỉa trên cầu **không nên cao quá 200 mm**. Có rào chắn: bó vỉa **không nên thấp dưới 150 mm**.
- Chiều cao bó vỉa trên cầu khác ngoài cầu: làm đoạn chuyển tiếp dài **≥ 20 lần** chênh lệch chiều cao.
- Xử lý đầu lan can ô tô và rào chắn: Điều 7.1.2 và 7.1.3.

## J. Đề nghị kiểm tra ngẫu nhiên

1. Bảng 2, tr.18 — cột TL-5: Ft = 550 kN, FL = 183 kN, Fv = 355 kN.
2. Bảng 1, tr.13 — xe tải đơn: W = 80 kN, B = 2 300 mm, G = 1 250 mm, góc 15°.
3. Điều 8.2, tr.27 — pt (30) `PLL = 890 + 0,73·L`.
4. Điều 9.3, tr.28 — mốc 1 370 mm.
5. Điều 11.2, tr.29 — chiều cao bó vỉa 200 mm và tỉ lệ chuyển tiếp 20 lần.

## K. Quy ước dùng cho skill

- Hỏi **lực thiết kế lan can ô tô** → chọn cấp TL theo Bảng 1 (xe, tốc độ), tra Bảng 2; nhắc tải ngang và dọc không tính đồng thời.
- Hỏi **lan can người đi bộ** → Điều 8: khoảng hở 150/200 mm, 1 070 mm, w = 0,37 N/mm, PLL pt (30).
- Hỏi **lan can bê tông** → pt (6)–(9) trong `phan-13-lan-can-tiep.md`.
- Mọi số: công thức → thay số → kết quả → ĐẠT/KHÔNG ĐẠT, kèm "cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ".
