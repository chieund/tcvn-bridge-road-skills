---
name: thiet-ke-cau-11823
description: "Trợ lý tra cứu và tính sơ bộ TCVN 11823:2017 cho cầu đường bộ Việt Nam, số liệu khóa theo bản in. Dùng khi hỏi: tải HL-93, IM, hệ số làn, tổ hợp tải (Phần 1–3); phân bố hoạt tải g, dầm giữa, dầm biên, cầu chéo, bản cánh có hiệu (Phần 4); bê tông, cốt thép, φ, cắt, uốn, nứt, mỏi, dự ứng lực (Phần 5); kết cấu thép, dầm I, liên kết, mỏi (Phần 6); mặt cầu, bản mặt cầu, hệ dầm ngang (Phần 9); móng nông, cọc đóng, cọc khoan nhồi, sức kháng nền, lún (Phần 10); mố, trụ, tường chắn, tường đất có cốt MSE, tường neo, tường mô đun (Phần 11); cống, kết cấu vùi, áo hầm (Phần 12); lan can (Phần 13); khe co giãn, gối cầu, PTFE, gối chậu, gối cao su (Phần 14); soạn thuyết minh tính toán theo TCVN. Từ khóa: TCVN 11823, cầu đường bộ, HL-93, Super-T, dầm I, bản mặt cầu, hệ số phân bố, φ, sức kháng, mố, trụ, MSE, gối cầu, khe co giãn, 22TCN 272."
---

# Thiết kế cầu đường bộ theo TCVN 11823:2017

Skill tra cứu, tính sơ bộ và soạn thuyết minh cho cầu đường bộ Việt Nam.

Phạm vi: mức sơ bộ và kiểm tra chéo.
Skill không thay thế phân tích FEM (Midas, RM Bridge).
Skill không thay trách nhiệm thẩm tra của chủ trì thiết kế.

## 1. Nguyên tắc bắt buộc

Số liệu không được đoán.

1. Đọc `references/phan-2-3-tai-trong.md` trước khi trả lời số liệu.
   File này đã đối chiếu bản in TCVN 11823-3:2017.
2. Hệ số không có trong file: trả lời "cần kiểm tra Điều/Bảng ... của TCVN 11823 Phần X". Không suy diễn.
   - Không lấy số của AASHTO LRFD ấn bản mới. Ví dụ: IM 25%, γ_LL 1,85.
   - Không lấy số của 22TCN 272-01 thay cho TCVN 11823:2017.
   - Ba bộ chuẩn khác nhau ở các chỗ dùng nhiều nhất (xem mục 5).
3. Dùng hệ đơn vị SI: `kN, m, MPa, mm`.
   Dùng ký hiệu của chuẩn: `DC, DW, LL, IM, m, γ, η, φ`.
4. Viện dẫn điều khoản của TCVN. Ví dụ: "Điều 6.1.2.2, Bảng 10 Điều 6.2.1 Phần 3".
   Không viện dẫn số điều của AASHTO. TCVN đánh số lại (3.6 → 6.x).
5. Kết quả tính theo thứ tự: công thức tổng quát → thay số → kết quả → ĐẠT/KHÔNG ĐẠT.
6. Kết quả là bản nháp kỹ thuật.
   Thêm một dòng ở cuối: "Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."

## 2. Định tuyến

Xác định nhóm câu hỏi. Đọc file tham chiếu tương ứng trước khi trả lời.

| Câu hỏi về | File | Lệnh script |
|---|---|---|
| Kết cấu vùi và áo hầm (Phần 12), Điều 1–6: phạm vi, Bảng 1 hệ số sức kháng (ống cống, bản mỏng, hộp, BTCT, nhựa), pt (1) Rr = ϕRn, Bảng 2–3 giới hạn hệ số độ uốn, Bảng 4 lớp đất phủ tối thiểu, khoảng cách giữa các ống (6.7) | `references/phan-12-tong-quat.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 7 trở đi chưa khóa. |
| Cống ống kim loại và vòm cung tròn (Phần 12), Điều 6.8–7: sức kháng oằn (pt 4–5, k = 0,22), lực nén TL (pt 2), sức kháng vách (pt 3), hệ số uốn FF (pt 6), ống lót trơn (760 mm, 75 mm, 60%) | `references/phan-12-cong-kim-loai.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 8 trở đi chưa khóa. |
| Kết cấu bản mỏng nhịp lớn (Phần 12), Điều 8: Bảng 5 (chiều dày đỉnh vòm 2,82–6,32 mm, lớp đất phủ tối thiểu 600–1200 mm), giới hạn hình học, lún Δ ≤ 0,01S²/R (pt 7), phản lực móng (pt 8–9), đất bao 1 % khẩu độ và chiều rộng d (pt 10–11) | `references/phan-12-ban-mong-nhip-lon.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 9 trở đi chưa khóa. |
| Cống hộp kim loại bản mỏng (Phần 12), Điều 9: Bảng 7 kích thước, mô men tĩnh và hoạt tải (pt 12–17, Bảng 8), mô men dẻo (pt 18–19, Bảng 9–10), CH (pt 20), phản lực móng (pt 21), bản giảm tải (pt 22, Bảng 11–13) | `references/phan-12-cong-hop.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 10 trở đi chưa khóa. |
| Cống bê tông cốt thép đúc sẵn (Phần 12), Điều 10.1–10.4.2.4.2: tải đất WE (pt 23), hệ số Bảng 16 theo Hình 8 (VAF, HAF, A1–A6), pt 24–26, vết nứt 0,25 mm, cốt thép chịu uốn pt 27–28, cốt thép tối thiểu pt 29–31 | `references/phan-12-cong-btct.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Bảng 14–15 chép từ text. Điều 10.4.2.4.3 trở đi chưa khóa. |
| Cống bê tông cốt thép (Phần 12), Điều 10.4.2.4.3–10.4.2.6: cốt thép tối đa và Frt (pt 32–35), bề rộng vết nứt Fcr và Bảng 17 (pt 36–41), cắt không có cốt đai Vn (pt 42–50), cắt có cốt đai (pt 51–55) | `references/phan-12-cong-btct-tiep.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Pt (32) có ký hiệu 'Fn' nghi lỗi in. Điều 10.4.2.7 trở đi chưa khóa. |
| Neo cốt đai và phương pháp gián tiếp (Phần 12), Điều 10.4.2.7–10.4.3.2.1: neo cốt đai (10.4.2.7.1–3), sức kháng ép D (pt 56), Bảng 18 hệ số nền ống tròn BFE | `references/phan-12-cong-btct-neo.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 10.4.3.2.2 (ống ellip, pt 57–58, Bảng 19) trở đi chưa khóa. |
| Hệ số nền vòm và ống ellip (Phần 12), Điều 10.4.3.2.2–10.4.3.2.3: BFE pt (57)–(59) và Bảng 19, BFLL Bảng 20; khai triển lưới cốt thép vòng bổ sung (10.4.4), thi công (10.5) | `references/phan-12-cong-btct-gian-tiep.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Điều 11 trở đi chưa khóa. |
| Cống hộp BTCT đúc tại chỗ và đúc sẵn, vòm BTCT (Phần 12), Điều 11: tải đất WE pt (60)–(63), Fe ≤ 1,15/1,40, Hình 12 Cd (Kμ' 0,110–0,1924), phân bố làn, cốt thép tối thiểu 0,002 và 0,06 mm²/mm | `references/phan-12-cong-hop-btct.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Hình 12 là đồ thị, chỉ chép công thức và Kμ'. Điều 12 trở đi chưa khóa. |
| Ống nhựa dẻo nóng vùi PE, PP, PVC (Phần 12), Điều 12.1–12.3.5: Bảng 21 cơ học (Fu, E theo 50/75 năm), lực nén pt (64)–(68), Ms đất Bảng 22–23, sức kháng kéo và nén pt (69)–(70), oằn pt (71)–(73), oằn cục bộ pt (74)–(77), ứng biến pt (78)–(82), Bảng 24 Df | `references/phan-12-ong-nhua.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Pt (65), (68) có ký hiệu γW/γEV nghi lỗi in. Điều 12.3.6 trở đi chưa khóa. |
| Tấm áo hầm bằng thép (Phần 12), Điều 13: tải đất WE pt (84), Hình 14 Cdt, oằn k 0,22–0,44, độ cứng thi công Cs pt (85), Bảng 25 đặc trưng mặt cắt, Bảng 26 mối nối, Bảng 27 cơ học thép | `references/phan-12-tam-ao-ham-thep.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Hình 14 là đồ thị, chỉ ghi đường cong. Điều 13.3.3 viện dẫn "Điều 13.2.2" không có trong bản in. |
| Kết cấu ba mặt bản bê tông đúc sẵn (Phần 12), Điều 14: cốt thép 450 MPa, lớp bảo vệ 3d (≥ 25 mm; 50 mm khi đất < 600 mm), vách tối thiểu 200/250 mm, nách 45°, pt (86)–(87) truyền lực cắt, lấp đất 90% Proctor | `references/phan-12-ba-mat-ban.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Phụ lục A chưa khóa. |
| Phụ lục A Phần 12 (quy định): đặc trưng mặt cắt ống thép, nhôm, bản mỏng (Bảng A1–A6), cường độ mối nối đinh tán và bu lông (A7–A8), Fu/Fy/Em (A9–A10), ống nhựa PE và PVC (A11–A13) | `references/phan-12-phu-luc-a.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Nhiều lỗi in nghi ở Bảng A5, A7, A9, A11 ghi ⚠. |
| Lan can (Phần 13): cấp thử nghiệm TL1–TL5 (Bảng 1), lực thiết kế lan can ô tô (Bảng 2), người đi bộ (1 070 mm, w = 0,37 N/mm, pt 30), xe đạp, bó vỉa | `references/phan-13-lan-can.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Lan can bê tông đường chảy (Phần 13), Điều 7.3.4: Rw và Lc pt (6)–(9), lan can cột–dầm pt (10)–(12), tổ hợp tường và thanh kim loại pt (13)–(17), phần hẫng mặt cầu pt (18)–(29): Mđ, T, sức kháng cắt xuyên thủng φ = 1,0 | `references/phan-13-lan-can-tiep.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Hình 7–10 chỉ minh họa. |
| Mặt cầu (Phần 9): chiều dày tối thiểu 175 mm, điều kiện thiết kế theo kinh nghiệm (7.2), cốt thép phụ `1750/√S` và `3840/√S`, ván khuôn để lại và ván khuôn thép/bê tông (7.4), bản đúc sẵn và bản phân đoạn (7.5–7.6) | `references/phan-9-mat-cau.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Yêu cầu chung (Phần 1): pt (1)–(3), hệ số η = ηD·ηR·ηI theo tính dẻo, tính dư, tầm quan trọng, φ = 1,0 cho TTGH sử dụng và đặc biệt | `references/phan-1-yeu-cau-chung.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 1: vật liệu Bảng 1 (cấp 250–690W, Fy, Fu theo chiều dày), chốt và con lăn Bảng 2, E = 200 000 MPa, hệ số φ Điều 5.4.2 (uốn, cắt, kéo, nén, bulông, hàn, cọc), TTGH đặc biệt Điều 5.5 | `references/phan-6-thep-dot-1.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 2: bulông A307/A325M/A490M và mạ kẽm, đai ốc, vòng đệm, bulông neo, chỉ báo lực, đinh neo chịu cắt, kim loại hàn, đúc, thép không gỉ, cáp, tiếp xúc nhôm–thép, TTGH sử dụng/mỏi/cường độ (Điều 5.1–5.4.1) | `references/phan-6-thep-dot-2.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 3: độ bền chống nứt gãy Charpy (Điều 6.2, Bảng 8), chiều dài nhịp, vồng, chiều dày nhỏ nhất 8/9/4,5 mm, vách ngăn và khung ngang (Điều 7.4), giằng ngang (Điều 7.5) | `references/phan-6-thep-dot-3.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 4: chốt (pt 7–10, uốn-cắt, ép mặt, kích thước tối thiểu), dầm uốn bằng nhiệt (bán kính cong pt 11–12, độ vồng pt 13–14), kéo (pt 15–16) | `references/phan-6-thep-dot-4.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 5: hệ số cắt trễ U (Bảng 9), kéo và uốn kết hợp (pt 17–18), diện tích thực An và lỗ bulông (Điều 8.3), độ mảnh kéo 140/200/240, cấu kiện tổ hợp, thanh đầu có lỗ chốt, bản ốp chốt | `references/phan-6-thep-dot-5.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 6: nén dọc trục pt 20, nén kết hợp uốn pt 21–22, độ mảnh 120/140 (Điều 9.3), sức kháng nén danh định pt 23–24 | `references/phan-6-thep-dot-6.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 7: sức kháng ổn định đàn hồi uốn Pe (pt 25), xoắn và xoắn uốn (pt 26–31), mặt cắt không đối xứng (pt 32–34) | `references/phan-6-thep-dot-7.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 8: Bảng 10 (dạng mất ổn định và pt Pe theo mặt cắt), độ mảnh bản pt 35–37, ổn định bản bụng và ống pt 38–39, tương tác nén-uốn pt 40 | `references/phan-6-thep-dot-8.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 9: hệ số ổn định bản k và b (Bảng 11), chi tiết mảnh Qs, Qa, bề rộng có hiệu be (pt 41–52) | `references/phan-6-thep-dot-9.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 10: cấu kiện tổ hợp pt 53, bản khoét lỗ pt 54, thép góc đơn pt 55–58, cột liên hợp pt 59–64 và Bảng 12 | `references/phan-6-thep-dot-10.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 11: ống thép nhồi bê tông CFST, giới hạn chiều dày D/t (pt 65), sức kháng nén P0, Pe, Pn (pt 66–73), đường cong tương tác P–M | `references/phan-6-thep-dot-11.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 12: mặt chữ I chịu uốn Điều 10.1 (mặt cắt liên hợp, n và 3n, mặt cắt lai, độ cứng, ổn định bản cánh pt 75–77) | `references/phan-6-thep-dot-12.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 13: ổn định bậc hai pt 78–79, cốt thép âm tối thiểu, nứt mặt cắt có hiệu pt 80, sức kháng oằn bản bụng pt 81–84, hệ số lai Rh pt 85–86, hệ số Rb pt 87–89 | `references/phan-6-thep-dot-13.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 14: λrw và awc (pt 90–92), giới hạn kích thước bản bụng và bản cánh (pt 93–98), kiểm tra khả năng thi công uốn và cắt (pt 99–104) | `references/phan-6-thep-dot-14.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 15: chuyển vị thứ cấp Mgs (pt 105–107), TTGH sử dụng biến dạng không hồi phục (pt 108–111), mỏi bản bụng (pt 112), TTGH cường độ đặc chắc và không liên hợp (pt 113–114) | `references/phan-6-thep-dot-15.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 16: tỷ lệ bản cánh Iyc/Iyt (pt 115), sức kháng uốn mặt cắt đặc chắc pt 116–119 (Dp/Dt, Mp, My), mặt cắt không đặc chắc pt 120–123, tính dẻo pt 124 | `references/phan-6-thep-dot-16.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 17: mặt cắt không liên hợp chịu mô men âm, ứng suất bản cánh pt 125–127, oằn cục bộ bản cánh nén pt 128–132, ổn định xoắn ngang Lp/Lr/Cb/Fcr pt 133–141 | `references/phan-6-thep-dot-17.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 18: f1 và f2 (pt 142–143), sức kháng kéo bản cánh Fnt (pt 144), sức kháng cắt bản bụng không tăng cứng Vn = C·Vp (pt 145–147), bản bụng tăng cứng khoang trong (pt 148–150) | `references/phan-6-thep-dot-18.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 19: hệ số C và k cắt (pt 151–155), khoang đầu dầm (pt 156–157), neo chống cắt tổng quát và bước neo (pt 158) | `references/phan-6-thep-dot-19.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 20: neo chống cắt, khoảng cách và lớp phủ, sức kháng mỏi neo đinh và thép U (pt 163–168), neo bổ sung đổi dấu (pt 169), sức kháng cường độ neo và lực cắt danh định (pt 170–181) | `references/phan-6-thep-dot-20.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 21: sườn tăng cứng ngang (chiều rộng nhô ra pt 183–184, mô men quán tính pt 185–192), sườn tăng cứng gối (pt 196–198), mặt cắt có hiệu | `references/phan-6-thep-dot-21.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 22: sườn tăng cứng dọc (pt 199–205), bản táp chiều dài và đầu nối (pt 206) | `references/phan-6-thep-dot-22.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 23: mặt cắt hộp (11.1), giới hạn tỷ lệ thành và bản cánh hộp và nhiều hộp (pt 208–212), xoắn và ứng suất ngang (pt 207), khả năng thi công (pt 213–217), TTGH sử dụng và mỏi (11.4–11.5) | `references/phan-6-thep-dot-23.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 24: khống chế nứt gãy mặt hộp (11.1), TTGH cường độ mặt hộp (11.6, pt 218), uốn dương mặt hộp đặc chắc và không đặc chắc (11.7, pt 219–228) | `references/phan-6-thep-dot-24.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Kết cấu thép (Phần 6), đợt 25: bản cánh hộp chịu nén (11.8.1–11.8.2.2, pt 229–243), có sườn tăng cứng dọc (11.8.2.3 đầu, pt 244–245) | `references/phan-6-thep-dot-25.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.146–149 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 26: bản cánh chịu kéo hộp Fnt (pt 247), cắt thành hộp xiên (pt 248), neo chống cắt của hộp và bước neo (pt 249), sườn tăng cứng hộp (pt 250) | `references/phan-6-thep-dot-26.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.149–152 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 27: áp dụng Điều 12, sức kháng uốn và cắt TTGH cường độ (pt 252–253), cắt ống tròn (pt 254), uốn chữ I và H không liên hợp (pt 257–261) | `references/phan-6-thep-dot-27.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.153–155 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 28: uốn hộp HSS vuông và chữ nhật (pt 263–271), uốn ống tròn không liên hợp (pt 272) | `references/phan-6-thep-dot-28.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.155–158 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 29: ống tròn không liên hợp phần cuối (pt 273–275), thép T và thép góc kép (pt 276–283), thép hình U (đầu) | `references/phan-6-thep-dot-29.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.158–159 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 30: oằn xoắn ngang thép hình I (pt 285–292), thép hình U (pt 293–296), thép góc đơn, thanh chữ nhật và thép tròn đặc (pt 297–299) | `references/phan-6-thep-dot-30.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.160–162 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 31: thép hình bọc bê tông uốn (pt 300–302), ống nhồi bê tông trong lòng (pt 303–304), CFST PSDM (giới thiệu, pt 305–312 chưa khóa) | `references/phan-6-thep-dot-31.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.162–165 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 32: cắt cấu kiện liên hợp (pt 313–314), tổng quát liên kết và mối nối 75 % (Điều 13.1), liên kết bulông ma sát và ép tựa (Điều 13.2.1) | `references/phan-6-thep-dot-32.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.166–169 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 33: liên kết bulông ma sát và ép tựa (13.2.1), sức kháng tính toán bulông (pt 315–317), vòng đệm tôi cứng, lỗ tiêu chuẩn, rộng, ô van (13.2.3–13.2.4.1) | `references/phan-6-thep-dot-33.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.169–171 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 34: kích thước lỗ (Bảng 13), quy cách và khoảng cách bulông (13.2.5–13.2.6), sức kháng cắt và trượt bulông (pt 321–323, Bảng 14–17) | `references/phan-6-thep-dot-34.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.172–176 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 35: hệ số giảm lực kẹp (pt 332), ép mặt ở lỗ bulông (pt 324–327), kéo bulông và hiệu ứng cạy nắp (pt 328–329), kéo và cắt kết hợp (pt 330–331) | `references/phan-6-thep-dot-35.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.177–180 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 36: bulông neo (pt 333), liên kết hàn ngấu hoàn toàn và không hoàn toàn, hàn góc (pt 334–337), kích thước đường hàn góc tối thiểu (Bảng 18) | `references/phan-6-thep-dot-36.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.180–183 trước khi dùng. |
| Mỏi do tải trọng (Phần 6, Điều 6.1): tiêu chí γ·Δf ≤ ΔFn (pt 1), phân loại chi tiết (Bảng 3, phần 1.1–1.2 đã khóa), FCM và ADTT | `references/phan-6-mo.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.36–55 trước khi dùng. |
| Bảng 3 mỏi, phần 1–3 (chi tiết bu lông, mối hàn trong cấu kiện tổ hợp, bản phủ): loại, hằng số A, ngưỡng mỏi, điểm khởi đầu vết nứt | `references/phan-6-mo-bang3.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Bảng 3 mỏi, phần 4–9 (hàn sườn tăng cứng, mối hàn ngang, chi tiết hàn chịu tải, bulông và neo), Bảng 4–7 (ADTT, hằng số A, n, giới hạn mỏi), Điều 6.1.2.4–6.1.2.5 (pt 2–5) | `references/phan-6-mo-bang3-tiep.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Mỏi do xoắn vặn (Điều 6.1.3): bản liên kết ngang, bản liên kết nằm ngang, mặt cầu bản trực hướng, lực nằm ngang 90 000 N | `references/phan-6-mo-xoan.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Quy định kết cấu: sườn tăng cứng khung cứng (13.7.2, pt 351–352), dầm chạy dưới (14.1), giàn (14.2.1–14.2.7: độ vồng, ứng suất thứ cấp, giằng cổng cầu) | `references/phan-6-quy-dinh-ket-cau.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. Đã soi ảnh tr.191–194 (pt 351–352, 14.1, 14.2.1–14.2.7.2). |
| Bản tiếp điểm giàn (14.2.8.1–14.2.8.5): cắt chảy với hệ số 0,88 (pt 353), nén theo mặt cắt Whitmore 30° (pt 354–355), kéo theo mặt cắt Whitmore | `references/phan-6-ban-tiep-diem.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.195–198 trước khi dùng. |
| Mối nối thanh mạ giàn (14.2.8.6), giàn hở (14.2.9), bản trực hướng (14.3), vòm bản bụng sườn đặc (14.4, Bảng 19), cọc trong Phần 6 (Điều 15: φc 0,50–0,70, φc 0,70–0,80) | `references/phan-6-giang-vom-coc.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.198–205 trước khi dùng. |
| Phụ lục Phần 6 (bản đồ nội dung, chưa chép công thức đầy đủ): A (sức kháng uốn dầm I bản bụng không đặc chắc và vùng mô men âm), B (phân bố lại mô men trên trụ giữa), C (tham khảo: các bước thiết kế), D (mô men dẻo, Bảng D1–D2) | `references/phan-6-phu-luc.md` | chưa có lệnh. Đọc bản in tr.206–243 trước khi tính. |
| Phụ lục D Phần 6 (mô men dẻo Bảng D1–D2, Dc/Dcp, oằn xoắn D4, lực tập trung D5, tr.237–244) | `references/phan-6-phu-luc-d.md` | chưa có lệnh. Các pt đánh dấu ⚠ cần soi lại ảnh trước khi dùng. |
| Phụ lục B Phần 6 (phân bố lại mô men trên trụ giữa, B2 điều kiện, B3 SLS, B4 cường độ, B5 mô men dẻo có hiệu, B6 giải tích chi tiết; tr.213–219) | `references/phan-6-phu-luc-b.md` | chưa có lệnh. Pt 111, 146, 156 là tham chiếu chưa đối chiếu. |
| Phụ lục A Phần 6 (sức kháng uốn dầm I bản bụng không đặc chắc, vùng mô men âm, oằn cục bộ và xoắn ngang A3, chảy cánh kéo A4; tr.206–212) | `references/phan-6-phu-luc-a.md` | chưa có lệnh. Ngưỡng A1 và A9 là 5,7 (không phải 7,5). Pt ⚠ cần soi lại. |
| Phụ lục C Phần 6 (tham khảo: dàn ý các bước thiết kế C2–C3, danh mục sơ đồ C4.1–C4.10; tr.220–236) | `references/phan-6-phu-luc-c.md` | chưa có lệnh. Sơ đồ C4 chưa số hóa. |
| Kết cấu thép (Phần 6), đợt 37: đường hàn góc tối thiểu và vòng đầu (13.3.5–13.3.7), cắt khuôn (pt 338), chi tiết liên kết kéo và cắt (pt 339–340), mối nối bulông cấu kiện chịu kéo | `references/phan-6-thep-dot-37.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.183–185 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 39: mối nối bản cánh bulông ma sát (pt 348), bản đệm dày 6 mm và hệ số giảm R (pt 349), mối nối hàn đối đầu và độ dốc 1:2,5 (13.6.2), liên kết khung cứng và chiều dày bản bụng (pt 350) | `references/phan-6-thep-dot-39.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.189–191 trước khi dùng. |
| Kết cấu thép (Phần 6), đợt 38: mối nối cấu kiện nén (13.6.1.3), mối nối bản bụng với lực cắt thiết kế tối thiểu (pt 341–342), mối nối bản cánh (pt 343–346, chưa khóa đầy đủ) | `references/phan-6-thep-dot-38.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn, soi ảnh tr.186–189 trước khi dùng. |
| Hệ số Phần 2–3: HL-93, IM, hệ số làn m, γ tổ hợp, lực hãm BR, lực ly tâm CE, gió, giới hạn võng | `references/phan-2-3-tai-trong.md` | `hl93`, `combine`, `deflection` |
| Tĩnh tải và khối lượng riêng (Phần 3, Điều 5.1, Bảng 6), va xe và tàu mố trụ (Điều 6.5), tải trọng nước: áp lực tĩnh, đẩy nổi, dòng chảy pt (14)–(15), Bảng 11–12 (Điều 7) | `references/phan-3-tinh-tai-nuoc-va-va.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Gió lên công trình và hoạt tải (Phần 3, Điều 8): V = V_B·S (Bảng 13–14), gió ngang pt (17), gió dọc, WL Bảng 15, gió thẳng đứng pt (18), khí động 8.3 | `references/phan-3-gio.md` | chưa có lệnh. Hình 4 (C_d) chưa số hóa; tra bản in tr.34. |
| Vận dụng tải trọng (Phần 3): phân bố hoạt tải qua đất đắp cống (6.1.2.6, LLDF Bảng 8, pt 3–10), bản mặt cầu và bản hẫng (6.1.3.3–6.1.3.4), tải mỏi (6.1.4, Bảng 9, pt 11), đường sắt, bộ hành (6.1.5–6.1.6) | `references/phan-3-van-dung-tai-trong.md` | `buried`, `fatigue` |
| Động đất (Phần 3, Điều 9.1–9.8): hệ số gia tốc A, vùng động đất (Bảng 16), đất loại I–IV và S (Bảng 17), C_sm pt (19)–(21), R cho kết cấu phần dưới và liên kết (Bảng 18–19), tổ hợp 100%/30% | `references/phan-3-dong-dat.md` | `seismic` |
| Phân bố hoạt tải: g mô men và g lực cắt, dầm giữa, dầm biên, cầu chéo, dầm ngang, dải tương đương cầu bản, xe quá tải; bề rộng bản cánh có hiệu (Điều 6.2.6) | `references/phan-4-phan-bo.md` | `dist`, `special` |
| Bê tông (Phần 5): φ theo chế độ phá hoại, φ cắt và xoắn, εcu/εcl/εtl, α1/β1, Ec/fr/Es, uốn BTCT và DƯL (pt 23–32), cắt Điều 8.3 (Bảng 4 và Bảng 5), xoắn 8.3.6, ma sát cắt mặt tiếp xúc 8.4, Mcr/As,min, nứt, mỏi | `references/phan-5-betong.md` | `flexure`, `shear`, `mcr` |
| Móng nông, φ theo đất nền, TTGH đặc biệt (Phần 10): φ (Bảng 8–12), móng nông (sức kháng nén Bảng 17–20, lún, Bảng 13–14, lệch tâm, trượt) | `references/phan-10-nen-mong.md` |
| Cọc (Phần 10): cọc đóng, nhóm cọc, sức kháng nhổ, P–y và Bảng 21, cọc khoan nhồi trong đất dính, đất rời và đá, Phụ lục B (IGM) | `references/phan-10-coc.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Mố, trụ, tường chắn (Phần 11): φ theo Bảng 1 và TTGH đặc biệt, sức kháng ép nền, lệch tâm, xói ngầm, ổn định tổng thể, tường hẫng, tường neo | `references/phan-11-mo-tru.md` |
| Tường đất có cốt MSE (Phần 11, Điều 10): kích thước, ổn định trong–ngoài, ăn mòn, động đất, Bảng 2–4 | `references/phan-11-tuong-mse.md` |
| Tường chế tạo sẵn theo mô đun (Phần 11, Điều 11) | `references/phan-11-tuong-mo-dun.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Khe co giãn (Phần 14): góc quay dự phòng θs/θu, khe hở, răng lược, khe mô đun MBJS (Bảng 2–3) | `references/phan-14-khe.md` | chưa có lệnh. Tra số và tính tay theo pt đã dẫn. |
| Gối cầu (Phần 14): φ gối = 1,0, Bảng 4 chọn gối, lực ngang và mô men qua gối, PTFE (Bảng 5–6), gối chậu, gối cao su A và B (Bảng 7), đồng thiếc (Bảng 8), gối đĩa, dẫn hướng | `references/phan-14-goi.md` | chưa có lệnh. Báo lỗi in pt (38), (59) trước khi tính gối cao su. |
| Soạn và định dạng thuyết minh, văn phong hồ sơ | `references/thuyet-minh.md` | chạy lệnh tính trước, dán kết quả vào khuôn 4 dòng |
| Link nguồn gốc, tình trạng hiệu lực, PDF chết link | `references/nguon-chuan.md` | dẫn bảng A (PDF) và bảng B (VSQI). Nói rõ bản đã xác minh sống. |

Ngoài phạm vi: động đất chi tiết, phân tích P–y bằng phần mềm, lún nhóm cọc, dây văng, đúc hẫng.
Gặp câu hỏi ngoài phạm vi: nói rõ ngoài phạm vi. Hướng dẫn tra bản chuẩn hoặc dùng công cụ chuyên sâu.
Phần 10 đã khóa móng nông (sức kháng, lún), hệ số Pm Bảng 21 và Phụ lục B. Đường cong P–y không có trong bản in. Chưa có lún nhóm cọc.

## 3. Kiểm tra đầu vào

Thiếu đầu vào: liệt kê đúng các mục còn thiếu và hỏi lại. Không đoán.

- **Hình học:** nhịp `L` (m), sơ đồ (giản đơn hoặc liên tục), bề rộng cầu `B`, số làn, cấp đường.
- **Kết cấu:** loại dầm (Super-T, I, bản, hộp BTCT-DƯL), vật liệu `f'c`, `fy`, `fpu`.
- **Tải trọng:** tĩnh tải đã biết hay cần sơ bộ, chiều dày lớp phủ BTN, có xét gió và động đất hay không.
- **Nội lực** (nếu kiểm tra): `Mu`, `Vu` theo từng TTGH, kèm tổ hợp tương ứng.

## 4. Trình tự tính sơ bộ

1. **Tĩnh tải:** `DC` là tự trọng kết cấu. Trừ bì theo mặt cắt thực tế.
   `DW` là lớp phủ, thường BTN 50–80 mm × 24 kN/m³.
   Lấy γ theo Bảng 4 trong `references`, mục B.
2. **Hoạt tải HL-93:** đặt xe tải thiết kế hoặc xe hai trục, cộng tải làn.
   Đọc mục C của `references`.
   Chọn tổ hợp bất lợi nhất. Có trường hợp 90% hai xe cho mô men âm.
   Nhân hệ số làn `m` (mục E). Không nhân nếu đã dùng hệ số phân bố gần đúng.
   Nhân `(1 + IM/100)` cho phần xe. Không nhân cho phần làn (mục D).
3. **Tổ hợp tải trọng:** lấy γ theo Bảng 3 trong `references`, mục A. Ghi rõ tên TTGH.
4. **Kiểm tra điều kiện thường dùng:** độ võng hoạt tải (mục F của `references`), bề rộng vết nứt, ứng suất sử dụng.
   Nếu ngoài phạm vi: nói rõ.
5. **Bảng tóm tắt:** thêm bảng ở cuối kết quả. Cột: hạng mục, giá trị, nguồn điều khoản, ĐẠT/KHÔNG ĐẠT.

### Công cụ tính

Không tự nhẩm số. Mọi con số phải chạy qua `scripts/bridge_calc.py`.

Script cần Python 3.10 trở lên. Script chỉ dùng thư viện chuẩn.
Đường dẫn `scripts/` tính từ thư mục chứa `SKILL.md`.
Nếu đứng ở thư mục khác, dùng đường dẫn tuyệt đối.

Windows không có sẵn Python. Thử `python --version` hoặc `py -3 --version`.
Nếu lỗi, nhờ người dùng chạy `winget install Python.Python.3.12` trong Terminal. Mở lại Terminal sau khi cài.
Trên Windows, dùng `python` hoặc `py -3` thay cho `python3`.

Dán nguyên phần in ra vào thuyết minh.

```bash
python3 scripts/bridge_calc.py hl93 --L 30                       # M, V do HL-93, dầm giản đơn, 1 làn
python3 scripts/bridge_calc.py combine --limit-state str1 \
        --dc 420 --dw 180 --truck 250 --lane 80 --m 0.6 --resistance 2050
python3 scripts/bridge_calc.py deflection --L 30 --EI 2.5e7 --g 0.5   # võng so với L/800
python3 scripts/bridge_calc.py dist --kind moment --place interior --section k \
        --S 2400 --L 30000 --ts 200 --Kg 5e11 --Nb 5             # g phân bố hoạt tải (Phần 4)
python3 scripts/bridge_calc.py special --Gp 640000 --GD 1.2e6 --g1 0.65 --gm 0.75   # xe quá tải
python3 scripts/bridge_calc.py flexure --fc 35 --bw 200 --b 1200 --hf 150 \
        --ds 900 --As 15000 --fy 420                       # Mr = φMn — Phần 5, Điều 7.3.2
python3 scripts/bridge_calc.py shear --method simple --fc 35 --bv 300 --dv 700 \
        --Av 400 --s 150 --fy 420 --Vu 400        # Vr = φVn — Điều 8.3 (simple|general-a|general-b|simplified)
python3 scripts/bridge_calc.py mcr --fc 35 --Sc 5.4e6 --Mdnc 900 --gamma3 A706-420 \
        --Mu 1200 --Mr 2100                              # Mcr pt(33) + ngưỡng As,min — Điều 7.3.3
```

- `--limit-state`: `str1` Cường độ I; `ser1`, `ser3` Sử dụng I, III; `fat1`, `fat2` Mỏi I, II.
- `--truck`: nội lực do xe chưa nhân IM. Script tự nhân IM cho xe. Script không nhân cho làn.
- `--m`: hệ số làn, hoặc hệ số phân bố g (đã chứa m). Dùng `--lanes N` để tra m theo Bảng 7.
- `dist`:
  - `--kind moment|shear`
  - `--place interior|exterior`
  - `--section` theo Bảng 4
  - Đơn vị đầu vào là mm và độ, đúng bản in Phần 4.
  - Cầu chéo: thêm `--skew <độ>`. Script nhân Bảng 9 cho mô men và Bảng 13 cho lực cắt.
  - Ngoài phạm vi bảng in: truyền `--g-int` tường minh hoặc báo cần Điều 6.3.
  - Script in "NGOÀI PHẠM VI" (exit 1) hoặc "THIẾU ĐẦU VÀO" (exit 2). Nói thẳng. Không tự tính tay thay.
- `special`: nội lực dầm khi có xe quá tải cấp phép trên một làn, cộng giao thông thường các làn cạnh.
  - Theo pt (16), Điều 6.2.2.5 (tr.55).
  - Dùng `--lever` khi g1 dùng đòn bẩy (Z = 1,0).
  - Đứng tên TTGH Cường độ II.
- Ngoài phạm vi script: dầm liên tục, phản lực gom gối, gió, động đất.
  Nói rõ. Không tự tính tay rồi trình bày như kết quả đã kiểm.

## 5. Định dạng thuyết minh

Đọc `references/thuyet-minh.md`. Trình bày đúng khuôn 4 dòng và văn phong hồ sơ ghi trong file đó.

## 6. Bẫy thường gặp

Các giá trị dưới đây đã kiểm chứng bằng test.

| Bẫy | Giá trị đúng theo TCVN 11823:2017 |
|---|---|
| Xe tải thiết kế | **35 / 145 / 145 kN** (không phải 80/200/200 của load rating) |
| Xe hai trục (Tandem) | **2 × 110 kN**, cách nhau 1,2 m |
| Tải trọng làn | **9,3 kN/m đều**, rộng 3 m, không có thành phần tập trung, không nhân IM |
| Hệ số xung kích IM | **33%**. Mỏi 15%. Mối nối bản mặt cầu 75%. Không phải 25% của AASHTO ấn bản mới |
| Hệ số làn m | **1,20 / 1,00 / 0,85 / 0,65** (Bảng 7), không phải bảng 7 bậc của load rating |
| γ hoạt tải Cường độ I | **1,75** (TCVN theo AASHTO 3rd-ed), không phải 1,85 |
| Ký hiệu điều khoản | Dùng số điều của TCVN (6.1.2, Bảng 10), không dùng 3.6.x của AASHTO |

## 7. Nguồn theo Phần và giới hạn

Số liệu từng Phần nằm trong file tham chiếu riêng. Bảng định tuyến ở mục 2.

- **Phần 2** — TCVN 11823-2:2017, Điều 5.2.6.2: giới hạn võng (`phan-2-3-tai-trong.md`, mục F).
- **Phần 3** — TCVN 11823-3:2017: tải trọng và hệ số tải trọng (`phan-2-3-tai-trong.md`). Tĩnh tải Bảng 6, va xe và tàu Điều 6.5, tải trọng nước Điều 7 (`phan-3-tinh-tai-nuoc-va-va.md`). Gió Điều 8 (`phan-3-gio.md`). Vận dụng tải: phân bố qua đất đắp, mỏi, bản mặt cầu, bộ hành (`phan-3-van-dung-tai-trong.md`). Động đất Điều 9.1–9.8 (`phan-3-dong-dat.md`).
  Nguồn văn bản: https://github.com/chieund/tieu-chuan-cau-duong-viet-nam/blob/master/tcvn-11823-2017/pdf/tcvn-11823-2017-phan-03-tai-trong-va-he-so-tai-trong.pdf
- **Phần 4** — TCVN 11823-4:2017, Điều 6.2.2–6.2.3 và 6.2.6 (bề rộng bản cánh có hiệu, mục N).
  - Hệ số phân bố g mô men và g lực cắt cho dầm giữa và dầm biên.
  - Đòn bẩy, hiệu chỉnh cầu chéo (Bảng 9, Bảng 13), dầm ngang (Bảng 10), dải tương đương cầu bản (Điều 6.2.3), xe quá tải (pt 16).
  - Đã khóa trong `references/phan-4-phan-bo.md`. Tính bằng lệnh `dist` và `special`.
  - Kiểm tra mặt cắt cứng dầm biên có vách ngăn (tr.47): Phần 4 chỉ nêu yêu cầu, không in công thức.
    `distribution.rigid_exterior_g()` cho giá trị chặn dưới theo tĩnh học của giả thiết đó.
    Khi trích vào hồ sơ, ghi rõ nguồn diễn giải.
- **Phần 5** — TCVN 11823-5:2017. Đã khóa:
  - φ (Điều 5.4.2.1, tr.30–31).
  - Giới hạn biến dạng và α1/β1 (Điều 7.2.2, tr.39–40).
  - Mỏi mối nối DƯL (Bảng 2, tr.30).
  - Uốn (Điều 7.3.1–7.3.2, tr.40–45, lệnh `flexure`).
  - As,min (Điều 7.3.3, tr.45–46). Khống chế nứt s (Điều 7.3.4, tr.46).
  - Vật liệu (Điều 4.2.4, 4.2.5, 4.2.6, 4.3.2, tr.24–25): Ec pt(8), fr 0,63/0,52/0,45√f'c, Es = 2·10⁵.
  - Lực cắt (Điều 8.3, tr.60–72): 4 phương pháp 8.3.4.1, 8.3.4.2(a), 8.3.4.2(b) Bảng 4, 8.3.4.3 Vci–Vcw. Lệnh `shear` và `mcr`.
  - Đã soi 7 điểm đối chiếu ngẫu nhiên. Sai lệch thuật ngữ ở mục φ đã sửa theo bản in. Xem `references/phan-5-betong.md`, mục K.
  - Đợt 4 (mục L): Bảng 5 trọn ô (lệnh `shear --method general-b --sxe`), xoắn 8.3.6 pt 92–94, ma sát cắt 8.4 pt 95–104, giả thiết 7.2.1.
  - Bản in không có đường cong σ–ε bằng số (7.2.1). CHƯA khóa: 8.5, 8.6.
  - Hỏi tới đâu soi bản in tới đó.
- **Phần 6** — TCVN 11823-6:2017 (`references/phan-6-thep-dot-1.md`, `phan-6-thep-dot-2.md`, `phan-6-thep-dot-3.md`, `phan-6-thep-dot-4.md`, `phan-6-thep-dot-5.md`, `phan-6-thep-dot-6.md`, `phan-6-thep-dot-7.md`, `phan-6-thep-dot-8.md`, `phan-6-thep-dot-9.md`, `phan-6-thep-dot-10.md`, `phan-6-thep-dot-11.md`, `phan-6-thep-dot-12.md`, `phan-6-thep-dot-13.md`, `phan-6-thep-dot-14.md`, `phan-6-thep-dot-15.md`, `phan-6-thep-dot-16.md`, `phan-6-thep-dot-17.md`, `phan-6-thep-dot-18.md`, `phan-6-thep-dot-19.md`, `phan-6-thep-dot-20.md`, `phan-6-thep-dot-21.md`, `phan-6-thep-dot-22.md`, `phan-6-thep-dot-23.md`, `phan-6-thep-dot-24.md`, `phan-6-thep-dot-25.md`, `phan-6-thep-dot-26.md`, `phan-6-thep-dot-27.md`, `phan-6-thep-dot-28.md`, `phan-6-thep-dot-29.md`, `phan-6-thep-dot-30.md`, `phan-6-thep-dot-31.md`, `phan-6-thep-dot-32.md`, `phan-6-thep-dot-33.md`, `phan-6-thep-dot-34.md`, `phan-6-thep-dot-35.md`, `phan-6-thep-dot-36.md`, `phan-6-thep-dot-37.md`, `phan-6-thep-dot-38.md`, `phan-6-thep-dot-39.md`). Khóa đợt 1: Điều 4.1 (E, α, Bảng 1 vật liệu), Điều 4.2 (Bảng 2 chốt), Điều 5.4.2 (φ đầy đủ, soi ảnh tr.34–35), Điều 5.5. Đợt 2 (`references/phan-6-thep-dot-2.md`): Điều 4.3–4.9 và 5.1–5.3 (bulông, đai ốc, đinh neo, đúc, không gỉ, cáp, TTGH). Đợt 3 (`phan-6-thep-dot-3.md`): Điều 6.2 (Bảng 8), Điều 7.1–7.5. Đợt 4 (`phan-6-thep-dot-4.md`): Điều 7.6, 7.7, 8.1, 8.2.1. Đợt 5 (`phan-6-thep-dot-5.md`): Điều 8.2.2–8.7, Bảng 9. Đợt 6 (`phan-6-thep-dot-6.md`): Điều 9.1–9.4.1.1. Đợt 7 (`phan-6-thep-dot-7.md`): Điều 9.4.1.2–9.4.1.3. Đợt 8 (`phan-6-thep-dot-8.md`): Bảng 10, Điều 9.4.2.1, pt 38–40. Đợt 9 (`phan-6-thep-dot-9.md`): Bảng 11, Điều 9.4.2.2. Đợt 10 (`phan-6-thep-dot-10.md`): Điều 9.4.3–9.5. Đợt 11 (`phan-6-thep-dot-11.md`): Điều 9.6 CFST. Đợt 12 (`phan-6-thep-dot-12.md`): Điều 10.1.1–10.1.6. Đợt 13 (`phan-6-thep-dot-13.md`): Điều 10.1.6–10.1.10.2 (đến pt 89). Đợt 14 (`phan-6-thep-dot-14.md`): λrw, awc, Điều 10.2 và 10.3.1–10.3.4.1. Đợt 15 (`phan-6-thep-dot-15.md`): Điều 10.3.4.2–10.6.2.3 (đến pt 114). Đợt 16 (`phan-6-thep-dot-16.md`): Điều 10.6.2.3 (pt 115), 10.6.3–10.6.4, 10.7 (pt 116–124). Đợt 17 (`phan-6-thep-dot-17.md`): Điều 10.8.1–10.8.2.3 (pt 125–141). Đợt 18 (`phan-6-thep-dot-18.md`): Điều 10.8.3, 10.9.1–10.9.3.2 (pt 142–150). Đợt 19 (`phan-6-thep-dot-19.md`): Điều 10.9.3.2–10.9.3.3 (pt 151–157), 10.10.1–10.10.1.2 (pt 158). Đợt 20 (`phan-6-thep-dot-20.md`): Điều 10.10.1.3–10.10.4.3 (pt 163–181). Đợt 21 (`phan-6-thep-dot-21.md`): Điều 10.11.1–10.11.2.4.2 (pt 183–192, 196–198). Đợt 22 (`phan-6-thep-dot-22.md`): Điều 10.11.3, 10.12.1–10.12.2.3 (pt 199–206). Đợt 23 (`phan-6-thep-dot-23.md`): Điều 11.1–11.5 (pt 207–217). Đợt 24 (`phan-6-thep-dot-24.md`): Điều 11.1 phần cuối, 11.6, 11.7 (pt 218–228, chép từ text, chưa soi ảnh tr.142–146). Đợt 25 (`phan-6-thep-dot-25.md`): Điều 11.8.1–11.8.2.3 đầu (pt 229–245, chép từ text, chưa soi ảnh tr.146–149). Đợt 26 (`phan-6-thep-dot-26.md`): Điều 11.8.2.3 phần cuối, 11.8.3, 11.9–11.11 (chép từ text, chưa soi ảnh tr.149–152). Đợt 27 (`phan-6-thep-dot-27.md`): Điều 12.1–12.2.2.1 (chép từ text, chưa soi ảnh tr.153–155). Đợt 28 (`phan-6-thep-dot-28.md`): Điều 12.2.2.2–12.2.2.3 đầu (chép từ text, chưa soi ảnh tr.155–158). Đợt 29 (`phan-6-thep-dot-29.md`): Điều 12.2.2.3 cuối, 12.2.2.4, 12.2.2.5 đầu (chép từ text, chưa soi ảnh tr.158–159). Đợt 30 (`phan-6-thep-dot-30.md`): Điều 12.2.2.1 phần oằn xoắn, 12.2.2.5–12.2.2.7 (chép từ text, chưa soi ảnh tr.160–162). Đợt 31 (`phan-6-thep-dot-31.md`): Điều 12.2.2.7 cuối, 12.2.3.1–12.2.3.3 đầu (chép từ text, chưa soi ảnh tr.162–165). Đợt 32 (`phan-6-thep-dot-32.md`): Điều 12.3, 13.1, 13.2.1–13.2.1.1 đầu (chép từ text, chưa soi ảnh tr.166–169). Đợt 33 (`phan-6-thep-dot-33.md`): Điều 13.2.1.1–13.2.4.1 (chép từ text, chưa soi ảnh tr.169–171). Đợt 34 (`phan-6-thep-dot-34.md`): Điều 13.2.4.2–13.2.8 (chép từ text, chưa soi ảnh tr.172–176). Đợt 35 (`phan-6-thep-dot-35.md`): Điều 13.2.8 cuối–13.2.11 (chép từ text, chưa soi ảnh tr.177–180). Đợt 36 (`phan-6-thep-dot-36.md`): Điều 13.2.12, 13.3.1–13.3.4 (chép từ text, chưa soi ảnh tr.180–183). Đợt 37 (`phan-6-thep-dot-37.md`): Điều 13.3.5–13.3.7, 13.4, 13.5, 13.6.1.1–13.6.1.2 (chép từ text, chưa soi ảnh tr.183–185). Đợt 38 (`phan-6-thep-dot-38.md`): Điều 13.6.1.3–13.6.1.4 (chép từ text, chưa soi ảnh tr.186–189). Đợt 39 (`phan-6-thep-dot-39.md`): Điều 13.6.1.4.3 cuối, 13.6.1.5, 13.6.2, 13.7.1–13.7.2 (chép từ text, chưa soi ảnh tr.189–191). Mỏi Điều 6.1 đầu và Bảng 3 phần 1 (`phan-6-mo.md`). Đợt 39 (`phan-6-thep-dot-39.md`): Điều 13.6.1.4.3 cuối–13.7.2. Đợt 40–46: mỏi Điều 6.1 (`phan-6-mo.md`, `phan-6-mo-bang3.md`, `phan-6-mo-bang3-tiep.md`, `phan-6-mo-xoan.md`), Điều 13.7.2–14.2.7 (`phan-6-quy-dinh-ket-cau.md`), bản tiếp điểm 14.2.8 (`phan-6-ban-tiep-diem.md`), Điều 14.2.8.6–15 (`phan-6-giang-vom-coc.md`), bản đồ phụ lục A–C (`phan-6-phu-luc.md`), Phụ lục A đầy đủ (`phan-6-phu-luc-a.md`, A1–A36), Phụ lục C dàn ý và danh mục sơ đồ (`phan-6-phu-luc-c.md`, sơ đồ chưa số hóa), Phụ lục B đầy đủ (`phan-6-phu-luc-b.md`, B1–B19), Phụ lục D đầy đủ (`phan-6-phu-luc-d.md`, Bảng D1–D2, pt D1–D24). Chưa khóa đầy đủ: Điều 13.7.3 trở đi và phần 14.2.8.5 cuối (tr.191–198), 14.2.9 trở đi (tr.201–203, phần lớn đã đọc text), Phụ lục A3.3, A4. Phụ lục A, B, D (một số pt ⚠ cần soi lại), C (sơ đồ chưa số hóa): một số pt đánh dấu ⚠ cần soi lại. Các đợt từ 9 trở đi chỉ chép từ text trích PDF, trừ những chỗ ghi 'đã soi ảnh'.
- **Phần 1** — TCVN 11823-1:2017 (`references/phan-1-yeu-cau-chung.md`). Đã khóa mục 4 (η, TTGH, tính dẻo, tính dư, tầm quan trọng). Ghi 4 mục chưa kiểm hoặc lỗi in.
- **Phần 13** — TCVN 11823-13:2017 (`references/phan-13-lan-can.md`, `references/phan-13-lan-can-tiep.md`). Đã khóa 7.2–11. Còn thiếu theo mục lục: 7.3.2.2 (chưa đối chiếu nội dung). Hình 10 là sơ đồ, chưa số hóa.
- **Phần 9** — TCVN 11823-9:2017 (`references/phan-9-mat-cau.md`). Đã khóa 7.1–7.6 và 8.1–8.5. Chưa khóa: các hình ngoài Hình 1–3.
- **Phần 10** — TCVN 11823-10:2017 (đợt 1 và 2, `references/phan-10-nen-mong.md`).
  - φ theo đất nền: Bảng 8 móng nông (tr.32), Bảng 9 cọc đóng (tr.33–34), Bảng 10 cọc khoan nhồi (tr.36, giảm 20% cho móng một cọc), Bảng 11–12 cọc siêu nhỏ (tr.37).
  - TTGH đặc biệt (5.5.3, tr.37).
  - Sức kháng cọc đóng (Điều 7.3.8, tr.73–88): Davisson pt 55, FHWA pt 56, ENR pt 57, α–β–λ pt 62–65, Nordlund pt 66–67, SPT pt 68–70, CPT pt 71–72.
  - Nhóm cọc và sức kháng nhổ (7.3.9–7.3.11, pt 73–75).
  - Cọc khoan nhồi (Điều 8.3.5, tr.106–111): α/Nc pt 85–89, β/N60 pt 90–95, đá pt 96–100, Bảng 22 αE.
  - Móng nông Điều 6 (tr.38–63): B', L' pt 8, lún pt 9–26 (Bảng 13), Bảng 14, qn pt 27–49 (Bảng 17–20), lệch tâm, trượt pt 50–51.
  - Sức kháng ngang 7.2.4, 7.3.12, Bảng 21 Pm (tr.70). Phụ lục B tham khảo: IGM pt B1–B40.
  - Đã ghi 19 sai lệch và lỗi in (mục H). Đáng chú ý: 8.3.5 dẫn nhầm "Bảng 12"; pt (16)–(18) thiếu Ccε/log; pt (28) in Cwq thay Cwγ; Phụ lục B (B3)–(B5) nghi sai đơn vị.
  - Đợt 3: lún nhóm cọc 7.2.3.1–7.2.3.2 (pt 52–54, Hình 15–16 mô tả, mục G).
  - Đợt 6: Phụ lục A (tham khảo, động đất: pt A1, Hình A1–A9). Đợt 5: Phụ lục C phân loại RMR (Bảng C1–C3). Đợt 4: Điều 9 cọc siêu nhỏ (pt 103–117, Bảng 10.9.3.5.2-1 αb). Hệ số sức kháng Bảng 13–14 của Điều 9 không có trong bản in: không dùng (mục G2.6).
  - Không số hóa biểu đồ (Hình 4–14, 18–31, B1, B3). Phần 10 đã khóa đủ Điều 5–9 và Phụ lục A–C; Phụ lục A chỉ có mục tham khảo.
  - Chưa khóa theo mục lục: 4.6.2.3, 4.6.5, 5.2.4, 5.5.2.1, 5.5.2.3, 5.5.2.4, 5.5.3.1, 6.1.7, 6.1.8, 6.2.4.1, 6.3.1.3, 6.3.2.1, 6.3.2.2, 6.3.2.4, 6.4.1, 6.4.2, 7.1.6.1.
- **Phần 11** — TCVN 11823-11:2017 (`references/phan-11-mo-tru.md`, `phan-11-tuong-mse.md`, `phan-11-tuong-mo-dun.md`). Đã khóa Điều 1–11:
  - TTGH và φ: Bảng 1 tường vĩnh cửu (tr.14–15), TTGH đặc biệt 5.8 (tr.16).
  - Mố và tường thông thường (Điều 6): sức kháng ép, lệch tâm 2/3 và 9/10, xói ngầm 0,20/0,30, ổn định tổng thể, động đất.
  - Trụ (Điều 7), tường hẫng (Điều 8), tường neo (Điều 9, pt 6).
  - Tường MSE (Điều 10): kích thước, ổn định ngoài và trong, ăn mòn, Bảng 2–4, động đất pt 17–34.
  - Tường mô đun (Điều 11).
  - Đã ghi 13 lỗi in (mục I). Chưa số hóa Hình 1–19. Chưa có lệnh script.
  - Còn thiếu theo mục lục: 6.1.5.1, 6.1.5.2, 9.5.3, 10.6.3.1. Hình 1–19 chưa số hóa.
- **Phần 14** — TCVN 11823-14:2017 (`references/phan-14-khe.md`, `references/phan-14-goi.md`). Đã khóa Điều 4–9:
  - Góc quay dự phòng 0,005 rad (4.2). Khe hở W ≤ 100/75 mm, răng lược, khe mô đun MBJS (Bảng 2–3, pt 1–11).
  - Gối: φ = 1,0, Bảng 4, lực ngang và mô men pt 12–17.
  - PTFE Bảng 5–6, mặt trượt cong pt 20–25, gối chậu pt 26–37.
  - Gối cao su phương pháp B pt 38–68 và phương pháp A pt 69–84, Bảng 7. Đồng thiếc Bảng 8, gối đĩa, dẫn hướng, tấm đệm.
  - Đã ghi 15 lỗi in (mục H). Nghiêm trọng: pt (38) in (L − W), pt (59) mất mẫu số, pt (18) thiếu W·D1. Chưa có lệnh script.
  - Chưa khóa theo mục lục: 5.1.1, 5.1.3, 5.6.7, 5.6.9.1–5.6.9.3, 6.5.1, 7.2.6.1, 7.2.6.2, 7.4.5.1.
- **Phần 12** — TCVN 11823-12:2017, kết cấu vùi và áo hầm. Đã khóa Điều 1–14 và Phụ lục A, mỗi nhóm điều một file `references/phan-12-*.md` (xem bảng định tuyến mục 2). Các file cuối trên `main` do phiên khác viết; số liệu trong đó chưa được đối chiếu lại trong skill này.
- **Phần 2, 3, 4, 5 — còn thiếu theo mục lục:** Phần 2 (22 mục), Phần 3 (22; đã khóa thêm Điều 5.1, 6.1.2.6, 6.1.3.3–6.1.7, 6.5, 7, 8, 9.1–9.8; còn Điều 9.9–9.10 và phần sau của 6.1.3.3), Phần 4 (36), Phần 5 (25). Phạm vi các phần này chỉ gồm những điều đã ghi ở trên; các mục còn lại chưa đối chiếu.
- **Tổ chức:** một chuẩn dùng một skill.
  - TCVN 11823 có 14 Phần. Cả 14 Phần giữ trong skill này.
  - Các Phần nằm ở cấp `references/`, có bảng định tuyến ở mục 2.
  - Không tách theo Phần. Hai skill cùng từ khóa cầu/HL-93 sẽ tranh kích hoạt.
  - Người dùng chọn theo mảng, không chọn theo Phần.
  - Chỉ tách khi một thành phần dùng chéo mảng thật sự, ví dụ khuôn thuyết minh thành `thuyet-minh-cau`.
