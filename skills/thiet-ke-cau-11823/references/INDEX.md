# Bảng định tuyến — thiet-ke-cau-11823

Xác định nhóm câu hỏi, tra bảng dưới, rồi đọc đúng file tham chiếu trước khi trả lời.

- Cột **Lệnh**: lệnh script dùng được. `—` nghĩa là chưa có lệnh: tra số và tính tay theo pt đã dẫn, theo quy tắc mục 4 `SKILL.md` (số học qua `python3 -c`, nhãn "chưa có script kiểm").
- Cột **Đối chiếu**: mức đối chiếu ảnh trang in của file (giải thích ở `TRANG-THAI.md` mục 1). Khác "Đã soi ảnh" thì kèm cảnh báo theo quy tắc 7 `SKILL.md`.
- Lỗi in đã biết và cách đọc: `LOI-IN.md`.

## Phần 1 — Yêu cầu chung

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Yêu cầu chung (Phần 1): pt (1)–(3), hệ số η = ηD·ηR·ηI theo tính dẻo, tính dư, tầm quan trọng, φ = 1,0 cho TTGH sử dụng và đặc biệt | `references/phan-1-yeu-cau-chung.md` | — | Đã soi ảnh |

## Phần 2–3 — Tải trọng

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Hệ số Phần 2–3: HL-93, IM, hệ số làn m, γ tổ hợp, lực hãm BR, lực ly tâm CE, gió, giới hạn võng | `references/phan-2-3-tai-trong.md` | `hl93`, `continuous` (dầm liên tục), `combine`, `deflection` | Đã soi ảnh |
| Tổng thể và vị trí cầu (Phần 2, Điều 2–6): khổ thông thuyền Bảng 1, tịnh không đường bộ/đường sắt Hình 1–2, khoảng cách lan can/rào chắn, chiều cao dầm tối thiểu Bảng 2 (Las/D dầm cong pt 1), độ dốc đỉnh mố trụ, lũ thiết kế 100/500 năm, tĩnh không dưới cầu, xói móng, thoát nước mặt cầu | `references/phan-2-3-tong-the-vi-tri.md` | — | Đã soi ảnh |
| Tĩnh tải và khối lượng riêng (Phần 3, Điều 5.1, Bảng 6), va xe và tàu mố trụ (Điều 6.5), tải trọng nước: áp lực tĩnh, đẩy nổi, dòng chảy pt (14)–(15), Bảng 11–12 (Điều 7) | `references/phan-3-tinh-tai-nuoc-va-va.md` | — | Đã soi ảnh |
| Gió lên công trình và hoạt tải (Phần 3, Điều 8): V = V_B·S (Bảng 13–14), gió ngang pt (17), gió dọc, WL Bảng 15, gió thẳng đứng pt (18), khí động 8.3 | `references/phan-3-gio.md` | chưa có lệnh. Hình 4 (C_d) chưa số hóa; tra bản in tr.34. | Đã soi ảnh |
| Vận dụng tải trọng (Phần 3): phân bố hoạt tải qua đất đắp cống (6.1.2.6, LLDF Bảng 8, pt 3–10), bản mặt cầu và bản hẫng (6.1.3.3–6.1.3.4), tải mỏi (6.1.4, Bảng 9, pt 11), đường sắt, bộ hành (6.1.5–6.1.6) | `references/phan-3-van-dung-tai-trong.md` | — | Đã soi ảnh |
| Động đất (Phần 3, Điều 9.1–9.10): hệ số gia tốc A, vùng động đất (Bảng 16), đất loại I–IV và S (Bảng 17), C_sm pt (19)–(21), R cho kết cấu phần dưới và liên kết (Bảng 18–19), tổ hợp 100%/30% | `references/phan-3-dong-dat.md` | — | Đã soi ảnh |
| Áp lực đất EH (ko, ka Coulomb, kp, Bảng 20 góc ma sát, chất lỏng tương đương, tường hẫng, tường neo, MSE), tải chất thêm ES/LS, lực kéo xuống DD, nhiệt độ TU/TG (Bảng 24–25), co ngót, từ biến, lún, ma sát FR, va tàu/sà lan CV (AF, PA, PG, PC, năng lượng, lực va), sức kháng vượt cường độ Phụ lục B (Phần 3, Điều 10–13, pt 22–72) | `references/phan-3-ap-luc-dat-va-khac.md` | `earth-pressure` (k_o, k_a, k_p, nước ngầm, ES, LS Bảng 22/23, AEP, M-O ngoài bản in; tường hẫng, tải dải, va tàu: tính tay) | Đã soi ảnh |

## Phần 4 — Phân tích, phân bố hoạt tải

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Phân bố hoạt tải: g mô men và g lực cắt, dầm giữa, dầm biên, cầu chéo, dầm ngang, dải tương đương cầu bản, xe quá tải; bề rộng bản cánh có hiệu (Điều 6.2.6) | `references/phan-4-phan-bo.md` | `dist`, `special` | Đã soi ảnh |
| Phân tích kết cấu (Phần 4, Điều 4–8): phương pháp và mô hình, đàn hồi/không đàn hồi, cầu cong (điều kiện bỏ qua độ cong), gió/động đất ngang, cầu phân đoạn, phân tích chính xác, phân bố lại mô men âm, động lực học, thử cầu; khuếch đại mô men cột/vòm (δb, δs, Cm, K sườn vòm), dải tương đương bản mặt cầu (Bảng 3, mép bản, mạng bản thép), cống hộp đắp < 600 mm, E_MOD cáp văng, phương pháp phân tích động đất (Bảng 14–15), bề rộng đỡ dầm N (Bảng 16) — Phần 4 | `references/phan-4-phan-tich.md` | — | Đã soi ảnh |

## Phần 5 — Bê tông

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Bê tông (Phần 5): φ theo chế độ phá hoại, φ cắt và xoắn, εcu/εcl/εtl, α1/β1, Ec/fr/Es, uốn BTCT và DƯL (pt 23–32), cắt Điều 8.3 (Bảng 4 và Bảng 5), xoắn 8.3.6, ma sát cắt mặt tiếp xúc 8.4, Mcr/As,min, nứt, mỏi | `references/phan-5-betong.md` | `flexure`, `shear`, `mcr` | Đã soi ảnh |
| Vật liệu, trạng thái giới hạn và chống-và-giằng (Phần 5, Điều 1–7.1): thuật ngữ, giãn nở nhiệt, từ biến/co ngót pt 1–7, giới hạn f'c, Bảng 1 fpu/fpy, Ep, ống bọc, mỏi bê tông pt 9–11, Bảng 3 φ phân đoạn, chống-và-giằng pt 14–21, tỷ lệ n | `references/phan-5-vat-lieu-ttgh.md` | — | Đã soi ảnh |
| Cốt thép vỏ, phân bố lại mô men, độ võng Ie, cột BTCT (hàm lượng, độ mảnh, EI, Pn, uốn hai chiều, đai xoắn, cột rỗng), ép mặt, cấu kiện chịu kéo, ngưỡng xoắn Tcr, loại cốt ngang và fy, mặt cắt nguy hiểm cạnh gối (Phần 5, Điều 7.3.4–8.3.2, pt 35–65) | `references/phan-5-nen-keo-cat-chung.md` | `rc-column` (cột BTCT 7.4: giới hạn thép, Pr, P–M, độ mảnh, uốn hai chiều; cột rỗng: tính tay) | Đã soi ảnh |
| Ứng suất kéo chính dầm phân đoạn, cắt-xoắn dầm hộp phân đoạn, giới hạn ứng suất thép DƯL và bê tông (Bảng 6–9), mất mát dự ứng suất: ma sát (Bảng 10), co ngắn đàn hồi, gần đúng pt 127, chính xác pt 130–140 (Phần 5, Điều 8.5–9.5) | `references/phan-5-du-ung-luc.md` | `ps-loss` (mất mát DƯL, Bảng 6; ứng suất bê tông Bảng 7–9, phân đoạn: tính tay) | Đã soi ảnh |
| Chi tiết cốt thép (Phần 5, Điều 10): móc tiêu chuẩn và móc động đất, đường kính uốn, cự ly thanh, tao và ống DƯL, kiềm chế bó cáp cong (pt 141–151), thép co ngót nhiệt độ, vùng neo kéo sau và kéo trước (Tburst, dburst, fca, ép tựa), cốt bó cột và trụ động đất, mặt cắt rỗng (pt 141–175) | `references/phan-5-chi-tiet-cot-thep.md` | — | Đã soi ảnh |
| Chiều dài triển khai/neo cốt thép (λd, móc, lưới sợi hàn, tao DƯL), mối nối chồng loại A/B, nối nén, lớp bê tông bảo vệ Bảng 13, dầm cao, dầm hẫng ngắn, đầu dầm khấc, cốt treo, đế móng (cắt hai hướng), cọc bê tông và động đất cho cọc (Phần 5, Điều 11–13, pt 176–212) | `references/phan-5-trien-khai-dac-biet.md` | — | Đã soi ảnh |
| Loại kết cấu (Phần 5, Điều 14): kích thước tối thiểu dầm, hộp, bản rỗng; mối nối ướt; dầm giản đơn nối liên tục (1,2Mcr, pt 213–214); tải và tổ hợp thi công phân đoạn (Bảng 14, pt 215–216); đúc hẫng, đúc đẩy; vòm; cốt thép phân bố cầu bản (pt 217–218); cắt bản cống hộp (pt 219); Phụ lục A | `references/phan-5-loai-ket-cau.md` | — | Đã soi ảnh |

## Phần 6 — Kết cấu thép

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Kết cấu thép (Phần 6), đợt 1: vật liệu Bảng 1 (cấp 250–690W, Fy, Fu theo chiều dày), chốt và con lăn Bảng 2, E = 200 000 MPa, hệ số φ Điều 5.4.2 (uốn, cắt, kéo, nén, bulông, hàn, cọc), TTGH đặc biệt Điều 5.5 | `references/phan-6-thep-01-vat-lieu-chot-phi.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 2: bulông A307/A325M/A490M và mạ kẽm, đai ốc, vòng đệm, bulông neo, chỉ báo lực, đinh neo chịu cắt, kim loại hàn, đúc, thép không gỉ, cáp, tiếp xúc nhôm–thép, TTGH sử dụng/mỏi/cường độ (Điều 5.1–5.4.1) | `references/phan-6-thep-02-bulong-dinh-neo-vat-lieu.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 3: độ bền chống nứt gãy Charpy (Điều 6.2, Bảng 8), chiều dài nhịp, vồng, chiều dày nhỏ nhất 8/9/4,5 mm, vách ngăn và khung ngang (Điều 7.4), giằng ngang (Điều 7.5) | `references/phan-6-thep-03-tiet-dien-vach-khung-giang.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 4: chốt (pt 7–10, uốn-cắt, ép mặt, kích thước tối thiểu), dầm uốn bằng nhiệt (bán kính cong pt 11–12, độ vồng pt 13–14), kéo (pt 15–16) | `references/phan-6-thep-04-chot-uon-nhiet.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 5: hệ số cắt trễ U (Bảng 9), kéo và uốn kết hợp (pt 17–18), diện tích thực An và lỗ bulông (Điều 8.3), độ mảnh kéo 140/200/240, cấu kiện tổ hợp, thanh đầu có lỗ chốt, bản ốp chốt | `references/phan-6-thep-05-uon-cat-tru-keo-bulong.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 6: nén dọc trục pt 20, nén kết hợp uốn pt 21–22, độ mảnh 120/140 (Điều 9.3), sức kháng nén danh định pt 23–24 | `references/phan-6-thep-06-nen-doc-truc.md` | `steel-stiffener --kind bearing` dùng pt 20, 23–24 (Q = 1). Cột khác: tính tay. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 7: sức kháng ổn định đàn hồi uốn Pe (pt 25), xoắn và xoắn uốn (pt 26–31), mặt cắt không đối xứng (pt 32–34) | `references/phan-6-thep-07-on-dinh-xoan.md` | `steel-stiffener --kind bearing` dùng Pe pt 25. Phần còn lại: tính tay. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 8: Bảng 10 (dạng mất ổn định và pt Pe theo mặt cắt), độ mảnh bản pt 35–37, ổn định bản bụng và ống pt 38–39, tương tác nén-uốn pt 40 | `references/phan-6-thep-08-on-dinh-tuong-tac-nen-uon.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 9: hệ số ổn định bản k và b (Bảng 11), chi tiết mảnh Qs, Qa, bề rộng có hiệu be (pt 41–52) | `references/phan-6-thep-09-be-rong-ban-hieu-k-b.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 10: cấu kiện tổ hợp pt 53, bản khoét lỗ pt 54, thép góc đơn pt 55–58, cột liên hợp pt 59–64 và Bảng 12 | `references/phan-6-thep-10-cau-kien-to-hop-cft-lien-hop.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 11: ống thép nhồi bê tông CFST, giới hạn chiều dày D/t (pt 65), sức kháng nén P0, Pe, Pn (pt 66–73), đường cong tương tác P–M | `references/phan-6-thep-11-ong-cft.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 12: mặt chữ I chịu uốn Điều 10.1 (mặt cắt liên hợp, n và 3n, mặt cắt lai, độ cứng, ổn định bản cánh pt 75–77) | `references/phan-6-thep-12-uon-chu-i-tiet-dien.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 13: ổn định bậc hai pt 78–79, cốt thép âm tối thiểu, nứt mặt cắt có hiệu pt 80, sức kháng oằn bản bụng pt 81–84, hệ số lai Rh pt 85–86, hệ số Rb pt 87–89 | `references/phan-6-thep-13-hieu-ung-oan-ban-bung.md` | `steel-negative` dùng Rb pt 88–89. Phần còn lại: chưa có lệnh, tính tay. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 14: λrw và awc (pt 90–92), giới hạn kích thước bản bụng và bản cánh (pt 93–98), kiểm tra khả năng thi công uốn và cắt (pt 99–104) | `references/phan-6-thep-14-chieu-day-vach-khong-that.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 15: chuyển vị thứ cấp Mgs (pt 105–107), TTGH sử dụng biến dạng không hồi phục (pt 108–111), mỏi bản bụng (pt 112), TTGH cường độ đặc chắc và không liên hợp (pt 113–114) | `references/phan-6-thep-15-ttgh-su-dung-khong-hoi-phuc.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 16: tỷ lệ bản cánh Iyc/Iyt (pt 115), sức kháng uốn mặt cắt đặc chắc pt 116–119 (Dp/Dt, Mp, My), mặt cắt không đặc chắc pt 120–123, tính dẻo pt 124 | `references/phan-6-thep-16-mat-cat-dac-chac.md` | `steel-flexure` (Điều 10.7.1, mặt cắt đặc chắc). Mặt cắt không đặc chắc pt 120–123: chưa có lệnh, tính tay. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 17: mặt cắt không liên hợp chịu mô men âm, ứng suất bản cánh pt 125–127, oằn cục bộ bản cánh nén pt 128–132, ổn định xoắn ngang Lp/Lr/Cb/Fcr pt 133–141 | `references/phan-6-thep-17-oan-canh-nen.md` | `steel-negative` (Điều 10.8.2). | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 18: f1 và f2 (pt 142–143), sức kháng kéo bản cánh Fnt (pt 144), sức kháng cắt bản bụng không tăng cứng Vn = C·Vp (pt 145–147), bản bụng tăng cứng khoang trong (pt 148–150) | `references/phan-6-thep-18-ban-bung-cat-truong-hop.md` | `steel-negative` dùng Fnt pt 144; `steel-shear` (pt 145–150). | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 19: hệ số C và k cắt (pt 151–155), khoang đầu dầm (pt 156–157), neo chống cắt tổng quát và bước neo (pt 158) | `references/phan-6-thep-19-he-so-cat-c-k.md` | `steel-shear` (pt 151–157; pt 153 đọc không căn, ⚠). Neo chống cắt: chưa có lệnh. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 20: neo chống cắt, khoảng cách và lớp phủ, sức kháng mỏi neo đinh và thép U (pt 163–168), neo bổ sung đổi dấu (pt 169), sức kháng cường độ neo và lực cắt danh định (pt 170–181) | `references/phan-6-thep-20-neo-chong-cat.md` | `steel-stud` (neo đinh hoặc neo U, neo bổ sung pt 169; cầu thẳng) | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 21: sườn tăng cứng ngang (chiều rộng nhô ra pt 183–184, mô men quán tính pt 185–192), sườn tăng cứng gối (pt 196–198), mặt cắt có hiệu | `references/phan-6-thep-21-suon-tang-cung-ngang.md` | `steel-stiffener` (trung gian pt 183–192, khoang có sườn dọc pt 195; gối pt 196–198) | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 22: sườn tăng cứng dọc (pt 199–205), bản táp chiều dài và đầu nối (pt 206) | `references/phan-6-thep-22-suon-tang-cung-doc.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 23: mặt cắt hộp (11.1), giới hạn tỷ lệ thành và bản cánh hộp và nhiều hộp (pt 208–212), xoắn và ứng suất ngang (pt 207), khả năng thi công (pt 213–217), TTGH sử dụng và mỏi (11.4–11.5) | `references/phan-6-thep-23-mat-cat-hop.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 24: khống chế nứt gãy mặt hộp (11.1), TTGH cường độ mặt hộp (11.6, pt 218), uốn dương mặt hộp đặc chắc và không đặc chắc (11.7, pt 219–228) | `references/phan-6-thep-24-hop-uon-duong.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 25: bản cánh hộp chịu nén (11.8.1–11.8.2.2, pt 229–243), có sườn tăng cứng dọc (11.8.2.3 đầu, pt 244–245) | `references/phan-6-thep-25-hop-canh-nen.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 26: bản cánh chịu kéo hộp Fnt (pt 247), cắt thành hộp xiên (pt 248), neo chống cắt của hộp và bước neo (pt 249), sườn tăng cứng hộp (pt 250) | `references/phan-6-thep-26-hop-ban-keo-neo.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 27: áp dụng Điều 12, sức kháng uốn và cắt TTGH cường độ (pt 252–253), cắt ống tròn (pt 254), uốn chữ I và H không liên hợp (pt 257–261) | `references/phan-6-thep-27-uon-cat-cuong-do-ong.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 28: uốn hộp HSS vuông và chữ nhật (pt 263–271), uốn ống tròn không liên hợp (pt 272) | `references/phan-6-thep-28-ong-tron-khong-lien-hop.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 29: ống tròn không liên hợp phần cuối (pt 273–275), thép T và thép góc kép (pt 276–283), thép hình U (đầu) | `references/phan-6-thep-29-ong-tron-thep-tgoc.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 30: oằn xoắn ngang thép hình I (pt 285–292), thép hình U (pt 293–296), thép góc đơn, thanh chữ nhật và thép tròn đặc (pt 297–299) | `references/phan-6-thep-30-thep-hinh-u-goc.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 31: thép hình bọc bê tông uốn (pt 300–302), ống nhồi bê tông trong lòng (pt 303–304), CFST PSDM: đường cong tương tác P–M pt 305–312, cách dựng, M0 | `references/phan-6-thep-31-thep-boc-be-tong-cfst.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 32: cắt cấu kiện liên hợp (pt 313–314), tổng quát liên kết và mối nối 75 % (Điều 13.1), liên kết bulông ma sát và ép tựa (Điều 13.2.1) | `references/phan-6-thep-32-lien-ket-cat-lien-hop.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 33: liên kết bulông ma sát và ép tựa (13.2.1), sức kháng tính toán bulông (pt 315–317), vòng đệm tôi cứng, lỗ tiêu chuẩn, rộng, ô van (13.2.3–13.2.4.1) | `references/phan-6-thep-33-bulong-ma-sat.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 34: kích thước lỗ (Bảng 13), quy cách và khoảng cách bulông (13.2.5–13.2.6), sức kháng cắt và trượt bulông (pt 321–323, Bảng 14–17) | `references/phan-6-thep-34-lo-bulong-khoang-cach.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 35: hệ số giảm lực kẹp (pt 332), ép mặt ở lỗ bulông (pt 324–327), kéo bulông và hiệu ứng cạy nắp (pt 328–329), kéo và cắt kết hợp (pt 330–331) | `references/phan-6-thep-35-ep-mat-bulong-keo-cat.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 36: bulông neo (pt 333), liên kết hàn ngấu hoàn toàn và không hoàn toàn, hàn góc (pt 334–337), kích thước đường hàn góc tối thiểu (Bảng 18) | `references/phan-6-thep-36-bulong-neo-han.md` | — | Đã soi ảnh |
| Mỏi do tải trọng (Phần 6, Điều 6.1): tiêu chí γ·Δf ≤ ΔFn (pt 1), phân loại chi tiết (Bảng 3, phần 1.1–1.2 đã khóa), FCM và ADTT | `references/phan-6-mo.md` | `steel-fatigue` (pt 1). | Đã soi ảnh |
| Bảng 3 mỏi, phần 1–3 (chi tiết bu lông, mối hàn trong cấu kiện tổ hợp, bản phủ): loại, hằng số A, ngưỡng mỏi, điểm khởi đầu vết nứt | `references/phan-6-mo-bang3.md` | — | Đã soi ảnh |
| Bảng 3 mỏi, phần 4–9 (hàn sườn tăng cứng, mối hàn ngang, chi tiết hàn chịu tải, bulông và neo), Bảng 4–7 (ADTT, hằng số A, n, giới hạn mỏi), Điều 6.1.2.4–6.1.2.5 (pt 2–5) | `references/phan-6-mo-bang3-tiep.md` | `steel-fatigue` (Bảng 4–7, pt 2–4). Pt 5: tính tay. | Đã soi ảnh |
| Mỏi do xoắn vặn (Điều 6.1.3): bản liên kết ngang, bản liên kết nằm ngang, mặt cầu bản trực hướng, lực nằm ngang 90 000 N | `references/phan-6-mo-xoan.md` | — | Đã soi ảnh |
| Quy định kết cấu: sườn tăng cứng khung cứng (13.7.2, pt 351–352), dầm chạy dưới (14.1), giàn (14.2.1–14.2.7: độ vồng, ứng suất thứ cấp, giằng cổng cầu) | `references/phan-6-quy-dinh-ket-cau.md` | — Đã soi ảnh tr.191–194 (pt 351–352, 14.1, 14.2.1–14.2.7.2). | Đã soi ảnh |
| Bản tiếp điểm giàn (14.2.8.1–14.2.8.5): cắt chảy với hệ số 0,88 (pt 353), nén theo mặt cắt Whitmore 30° (pt 354–355), kéo theo mặt cắt Whitmore | `references/phan-6-ban-tiep-diem.md` | — | Đã soi ảnh |
| Mối nối thanh mạ giàn (14.2.8.6), giàn hở (14.2.9), bản trực hướng (14.3), vòm bản bụng sườn đặc (14.4, Bảng 19), cọc trong Phần 6 (Điều 15: φc 0,50–0,70, φc 0,70–0,80) | `references/phan-6-giang-vom-coc.md` | — | Đã soi ảnh |
| Phụ lục Phần 6 (bản đồ nội dung, chưa chép công thức đầy đủ): A (sức kháng uốn dầm I bản bụng không đặc chắc và vùng mô men âm), B (phân bố lại mô men trên trụ giữa), C (tham khảo: các bước thiết kế), D (mô men dẻo, Bảng D1–D2) | `references/phan-6-phu-luc.md` | chưa có lệnh. Đọc bản in tr.206–243 trước khi tính. | Bản đồ nội dung |
| Phụ lục D Phần 6 (mô men dẻo Bảng D1–D2, Dc/Dcp, oằn xoắn D4, lực tập trung D5, tr.237–244) | `references/phan-6-phu-luc-d.md` | `steel-flexure` dùng Bảng D1 (bỏ cốt thép dọc), D4 và D2.2 (My). Phần còn lại chưa có lệnh. Các pt đánh dấu ⚠ cần soi lại ảnh trước khi dùng. | Đã soi ảnh |
| Phụ lục B Phần 6 (phân bố lại mô men trên trụ giữa, B2 điều kiện, B3 SLS, B4 cường độ, B5 mô men dẻo có hiệu, B6 giải tích chi tiết; tr.213–219) | `references/phan-6-phu-luc-b.md` | chưa có lệnh. Pt 111, 146, 156 là tham chiếu chưa đối chiếu. | Đã soi ảnh |
| Phụ lục A Phần 6 (sức kháng uốn dầm I bản bụng không đặc chắc, vùng mô men âm, oằn cục bộ và xoắn ngang A3, chảy cánh kéo A4; tr.206–212) | `references/phan-6-phu-luc-a.md` | chưa có lệnh. Ngưỡng A1 và A9 là 5,7 (không phải 7,5). Pt ⚠ cần soi lại. | Đã soi ảnh |
| Phụ lục C Phần 6 (tham khảo: dàn ý các bước thiết kế C2–C3, danh mục sơ đồ C4.1–C4.10; tr.220–236) | `references/phan-6-phu-luc-c.md` | chưa có lệnh. Sơ đồ C4 chưa số hóa. | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 37: đường hàn góc tối thiểu và vòng đầu (13.3.5–13.3.7), cắt khuôn (pt 338), chi tiết liên kết kéo và cắt (pt 339–340), mối nối bulông cấu kiện chịu kéo | `references/phan-6-thep-37-han-goc-cat-khuon.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 39: mối nối bản cánh bulông ma sát (pt 348), bản đệm dày 6 mm và hệ số giảm R (pt 349), mối nối hàn đối đầu và độ dốc 1:2,5 (13.6.2), liên kết khung cứng và chiều dày bản bụng (pt 350) | `references/phan-6-thep-39-moi-noi-ban-canh.md` | — | Đã soi ảnh |
| Kết cấu thép (Phần 6), đợt 38: mối nối cấu kiện nén (13.6.1.3), mối nối bản bụng với lực cắt thiết kế tối thiểu (pt 341–342), mối nối bản cánh (pt 343–346), bản nối chịu kéo/nén (13.6.1.4.3) | `references/phan-6-thep-38-moi-noi-cau-kien-nen.md` | — | Đã soi ảnh |

## Phần 9 — Mặt cầu

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Mặt cầu (Phần 9): yêu cầu chung Điều 4–6 (liên hợp, thoát nước, đỡ mép bản, võng L/800, L/1000, L/1200, miễn mỏi mặt cầu bê tông), chiều dày tối thiểu 175 mm, điều kiện thiết kế theo kinh nghiệm (7.2), cốt thép phụ `1750/√S` và `3840/√S`, ván khuôn để lại và ván khuôn thép/bê tông (7.4), bản đúc sẵn và bản phân đoạn (7.5–7.6) | `references/phan-9-mat-cau.md` | — | Đã soi ảnh |

## Phần 10 — Nền móng

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Móng nông, φ theo đất nền, TTGH đặc biệt (Phần 10): φ (Bảng 8–12), móng nông (sức kháng nén Bảng 17–20, lún, Bảng 13–14, lệch tâm, trượt) | `references/phan-10-nen-mong.md` | `footing` (móng nông; mái dốc, nền hai lớp, nền đá: tính tay) | Đã soi ảnh |
| Khảo sát địa chất (Phần 10, Điều 4–5): số điểm và chiều sâu khoan Bảng 1, hiệu chỉnh SPT N1/N60/N160 (pt 1–7), góc ma sát theo SPT, đất trương nở, Hoek–Brown/GSI/mi, mô đun Em và Poisson của đá Bảng 2–7, TTGH và nguyên tắc φ | `references/phan-10-khao-sat-tong-quat.md` | — | Đã soi ảnh |
| Cọc (Phần 10): cọc đóng, nhóm cọc, sức kháng nhổ, P–y và Bảng 21, cọc khoan nhồi trong đất dính, đất rời và đá, Phụ lục B (IGM) | `references/phan-10-coc.md` | `pile` (cọc đơn), `pile-group` (nhóm cọc nén/nhổ, lún móng tương đương pt 52–54; phân phối tải từng cọc, P–y, IGM: tính tay) | Đã soi ảnh |

## Phần 11 — Mố, trụ, tường chắn

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Mố, trụ, tường chắn (Phần 11): φ theo Bảng 1 và TTGH đặc biệt, sức kháng ép nền, lệch tâm, xói ngầm, ổn định tổng thể, tường hẫng, tường neo | `references/phan-11-mo-tru.md` | `wall-stability` (ổn định mố/tường trên móng nông; β, δ, nước, ổn định tổng thể: tính tay) | Đã soi ảnh |
| Tường đất có cốt MSE (Phần 11, Điều 10): kích thước, ổn định trong–ngoài, ăn mòn, động đất, Bảng 2–4 | `references/phan-11-tuong-mse.md` | `mse-wall` (kích thước, ổn định ngoài, ổn định trong, động đất; đắp dốc, tải tập trung, mố trên MSE: tính tay) | Đã soi ảnh |
| Tường chế tạo sẵn theo mô đun (Phần 11, Điều 11) | `references/phan-11-tuong-mo-dun.md` | — | Đã soi ảnh |

## Phần 12 — Kết cấu vùi, áo hầm

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Kết cấu vùi và áo hầm (Phần 12), Điều 1–6: phạm vi, Bảng 1 hệ số sức kháng (ống cống, bản mỏng, hộp, BTCT, nhựa), pt (1) Rr = ϕRn, Bảng 2–3 giới hạn hệ số độ uốn, Bảng 4 lớp đất phủ tối thiểu, khoảng cách giữa các ống (6.7) | `references/phan-12-tong-quat.md` | `culvert` (tải đất, hoạt tải qua đất, lớp phủ Bảng 4) | Đã soi ảnh |
| Cống ống kim loại và vòm cung tròn (Phần 12), Điều 6.8–7: sức kháng oằn (pt 4–5, k = 0,22), lực nén TL (pt 2), sức kháng vách (pt 3), hệ số uốn FF (pt 6), ống lót trơn (760 mm, 75 mm, 60%) | `references/phan-12-kim-loai.md` | `culvert` (ống kim loại: TL, oằn, mối nối, FF) | Đã soi ảnh |
| Kết cấu bản mỏng nhịp lớn (Phần 12), Điều 8: Bảng 5 (chiều dày đỉnh vòm 2,82–6,32 mm, lớp đất phủ tối thiểu 600–1200 mm), giới hạn hình học, lún Δ ≤ 0,01S²/R (pt 7), phản lực móng (pt 8–9), đất bao 1 % khẩu độ và chiều rộng d (pt 10–11) | `references/phan-12-kim-loai.md` | `culvert` (nhịp lớn S = 2RT; Bảng 5: tra tay) | Đã soi ảnh |
| Cống hộp kim loại bản mỏng (Phần 12), Điều 9: Bảng 7 kích thước, mô men tĩnh và hoạt tải (pt 12–17, Bảng 8), mô men dẻo (pt 18–19, Bảng 9–10), CH (pt 20), phản lực móng (pt 21), bản giảm tải (pt 22, Bảng 11–13) | `references/phan-12-kim-loai.md` | — | Đã soi ảnh |
| Cống bê tông cốt thép đúc sẵn (Phần 12), Điều 10.1–10.4.2.4.2: tải đất WE (pt 23), hệ số Bảng 16 theo Hình 8 (VAF, HAF, A1–A6), pt 24–26, vết nứt 0,25 mm, cốt thép chịu uốn pt 27–28, cốt thép tối thiểu pt 29–31 | `references/phan-12-btct.md` | `culvert` (tải đất ống BTCT VAF pt 23; type rcpipe-design: As, nứt, cắt, cốt đai 10.4.2; nội lực vòng ống: nhập tay) Bảng 15 loại 2 có ô 95% ML nghi lỗi in (⚠). | Đã soi ảnh |
| Cống bê tông cốt thép (Phần 12), Điều 10.4.2.4.3–10.4.2.6: cốt thép tối đa và Frt (pt 32–35), bề rộng vết nứt Fcr và Bảng 17 (pt 36–41), cắt không có cốt đai Vn (pt 42–50), cắt có cốt đai (pt 51–55) | `references/phan-12-btct.md` | — Khoảng đầu của Frt in ký hiệu 'Fn', nghi lỗi in (⚠). | Đã soi ảnh |
| Neo cốt đai và phương pháp gián tiếp (Phần 12), Điều 10.4.2.7–10.4.3.2.1: neo cốt đai (10.4.2.7.1–3), sức kháng ép D (pt 56), Bảng 18 hệ số nền ống tròn BFE | `references/phan-12-btct.md` | — | Đã soi ảnh |
| Hệ số nền vòm và ống ellip (Phần 12), Điều 10.4.3.2.2–10.4.3.2.3: BFE pt (57)–(59) và Bảng 19, BFLL Bảng 20; khai triển lưới cốt thép vòng bổ sung (10.4.4), thi công (10.5) | `references/phan-12-btct.md` | — | Đã soi ảnh |
| Cống hộp BTCT đúc tại chỗ và đúc sẵn, vòm BTCT (Phần 12), Điều 11: tải đất WE pt (60)–(63), Fe ≤ 1,15/1,40, Hình 12 Cd (Kμ' 0,110–0,1924), phân bố làn, cốt thép tối thiểu 0,002 và 0,06 mm²/mm | `references/phan-12-btct.md` | `culvert` (tải đất Fe/Ft/Cd pt 60–63; type rcbox-design: Mr, As min, cắt pt 219; nứt: tính tay) Hình 12 là đồ thị, chỉ chép công thức và Kμ'. | Đã soi ảnh |
| Ống nhựa dẻo nóng vùi PE, PP, PVC (Phần 12), Điều 12.1–12.3.6: Bảng 21 cơ học (Fu, E theo 50/75 năm), lực nén pt (64)–(68), Ms đất Bảng 22–23, sức kháng kéo và nén pt (69)–(70), oằn pt (71)–(73), oằn cục bộ pt (74)–(77), ứng biến pt (78)–(82), Bảng 24 Df, vận chuyển và lắp đặt FF pt (83) | `references/phan-12-ong-nhua.md` | `culvert` (ống nhựa: PF, oằn, ứng biến, FF) Pt (65), (68) có ký hiệu γW/γEV nghi lỗi in. | Đã soi ảnh |
| Tấm áo hầm bằng thép (Phần 12), Điều 13: tải đất WE pt (84), Hình 14 Cdt, oằn k 0,22–0,44, độ cứng thi công Cs pt (85), Bảng 25 đặc trưng mặt cắt, Bảng 26 mối nối, Bảng 27 cơ học thép | `references/phan-12-kim-loai.md` | — Hình 14 là đồ thị, chỉ ghi đường cong. Điều 13.3.3 viện dẫn "Điều 13.2.2" không có trong bản in. | Đã soi ảnh |
| Kết cấu ba mặt bản bê tông đúc sẵn (Phần 12), Điều 14: cốt thép 450 MPa, lớp bảo vệ 3d (≥ 25 mm; 50 mm khi đất < 600 mm), vách tối thiểu 200/250 mm, nách 45°, pt (86)–(87) truyền lực cắt, lấp đất 90% Proctor | `references/phan-12-btct.md` | — | Đã soi ảnh |
| Phụ lục A Phần 12 (quy định): đặc trưng mặt cắt ống thép, nhôm, bản mỏng (Bảng A1–A6), cường độ mối nối đinh tán và bu lông (A7–A8), Fu/Fy/Em (A9–A10), ống nhựa PE và PVC (A11–A13) | `references/phan-12-phu-luc-a.md` | — Nhiều lỗi in nghi ở Bảng A5, A7, A9, A11 ghi ⚠. | Đã soi ảnh |

## Phần 13 — Lan can

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Lan can (Phần 13): cấp thử nghiệm TL1–TL5 (Bảng 1), lực thiết kế lan can ô tô (Bảng 2), chiều cao 685/810/1070 mm, chiều dày phần hẫng, phân cách thanh lan can 7.3.2.2 (ΣA ≥ 25%H, Hình 4–5), người đi bộ (1 070 mm, w = 0,37 N/mm, pt 30), xe đạp, bó vỉa | `references/phan-13-lan-can.md` | `railing` (Bảng 2 TL-1…5, đường chảy tường pt 6–9, cột–dầm pt 10–12, tổ hợp pt 13–17, lực xuống bản hẫng pt 19–24) | Đã soi ảnh |
| Lan can bê tông đường chảy (Phần 13), Điều 7.3.4: Rw và Lc pt (6)–(9), lan can cột–dầm pt (10)–(12), tổ hợp tường và thanh kim loại pt (13)–(17), phần hẫng mặt cầu pt (18)–(29): Mđ, T, sức kháng cắt xuyên thủng φ = 1,0 | `references/phan-13-lan-can-tiep.md` | `railing` Hình 7–10 chỉ minh họa. | Đã soi ảnh |

## Phần 14 — Khe co giãn, gối cầu

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Khe co giãn (Phần 14): góc quay dự phòng θs/θu, khe hở, răng lược, khe mô đun MBJS (Bảng 2–3) | `references/phan-14-khe.md` | `joint` (ΔT pt 46 Phần 3 × γTU, co ngót/từ biến, độ mở khe Điều 5.3.2) | Đã soi ảnh |
| Gối cầu (Phần 14): φ gối = 1,0, Bảng 4 chọn gối, lực ngang và mô men qua gối, PTFE (Bảng 5–6), gối chậu, gối cao su A và B (Bảng 7), đồng thiếc (Bảng 8), gối đĩa, dẫn hướng | `references/phan-14-goi.md` | `bearing-elastomer` (gối cao su cốt thép A/B; gối khác: tính tay). Báo lỗi in pt (38), (59). | Đã soi ảnh |

## Chung — sơ đồ, thuyết minh, nguồn

| Câu hỏi về | File | Lệnh | Đối chiếu |
|---|---|---|---|
| Sơ đồ minh họa cầu (mặt đứng, mặt cắt ngang) từ đầu vào và kết quả đã tính | — | `sketch` (xuất PNG/SVG) |  |
| Soạn và định dạng thuyết minh, văn phong hồ sơ | `references/thuyet-minh.md` | chạy lệnh tính trước, dán kết quả vào khuôn 4 dòng |  |
| Link nguồn gốc, tình trạng hiệu lực, PDF chết link | `references/nguon-chuan.md` | dẫn bảng A (PDF) và bảng B (VSQI). Nói rõ bản đã xác minh sống. |  |

## Ghi chú

Phần 10 đã khóa móng nông (sức kháng, lún), hệ số Pm Bảng 21 và Phụ lục B. Đường cong P–y không có trong bản in. Chưa có lún nhóm cọc.
