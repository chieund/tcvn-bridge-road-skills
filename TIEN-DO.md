# Tiến độ khóa số liệu — TCVN 11823:2017

> Cập nhật: **2026-12-01** · nhánh `main` · test: **162 OK**
> File này ghi 3 việc: đã khóa gì, còn nợ gì, lỗi in đã phát hiện.
> Cập nhật file này sau mỗi đợt khóa.

## 1. Nguyên tắc

1. Chép mọi số liệu từ bản in TCVN. Ghi kèm số Điều và số trang in.
   Trang in = trang PDF + 1. Đã kiểm chứng cho Phần 5 và Phần 10 bằng footer.
2. Số liệu không có trong bản in hoặc chưa đọc: ghi **"CHƯA khóa"**. Không suy diễn.
   Không lấy số của AASHTO LRFD ấn bản khác. Không lấy số của 22TCN 272-01 thay thế.
3. Không commit PDF chuẩn (bản quyền, `.gitignore`).
   Link tải và trạng thái hiệu lực:
   [`skills/thiet-ke-cau-11823/references/nguon-chuan.md`](skills/thiet-ke-cau-11823/references/nguon-chuan.md).
4. Mỗi đợt khóa có 2 phần bắt buộc: danh sách "đề nghị kiểm tra ngẫu nhiên" và danh sách lỗi in.
   Không tự sửa bản in. Chỉ ghi chú.

## 2. Tiến độ theo Phần

| Phần | Nội dung | Trạng thái | File |
|---|---|---|---|
| 2–3 | Tải trọng HL-93, IM, hệ số làn m, γ tổ hợp, BR/CE/gió, giới hạn võng | ✅ **Đã khóa** | `references/phan-2-3-tai-trong.md` |
| 4 | Phân bố hoạt tải g (dầm giữa, dầm biên, cầu chéo), dầm ngang, cầu bản, xe quá tải | ✅ **Đã khóa** | `references/phan-4-phan-bo.md` |
| 5 | Bê tông: φ, biến dạng, uốn, cắt, vật liệu, nứt, mỏi | 🟡 **Khóa phần lớn** (còn 5 mục) | `references/phan-5-betong.md` |
| 10 | Nền móng: φ theo đất nền, sức kháng cọc đóng, cọc khoan, cọc siêu nhỏ | 🟡 **Đợt 1 xong** (còn móng nông, lún, ổn định) | `references/phan-10-nen-mong.md` |
| 11 | Mố, trụ, tường chắn | ⬜ **Chưa bắt đầu** (PDF có sẵn) | — |
| 14 | Khe co giãn và gối cầu | ⬜ **Chưa bắt đầu** (PDF có sẵn) | — |
| 1, 6, 7, 8, 9, 12, 13 | Yêu cầu chung, thép, gỗ, … | ⛔ **Chưa có PDF** | — |

## 3. Đã khóa (chi tiết)

### Phần 5 — Kết cấu bê tông

- φ theo chế độ phá hoại (Điều 5.4.2.1, tr.30–31). Có φ cắt 0,90 và bê tông nhẹ 0,80.
- Giới hạn biến dạng εcu/εcl/εtl và khối ứng suất chữ nhật α1/β1 (Điều 7.2.2, tr.39–40).
- Vật liệu: Ec pt(8), fr = 0,63/0,52/0,45√f'c, Es = 2·10⁵, Poisson 0,2 (Điều 4.2/4.3, tr.24–25).
- Uốn BTCT và DƯL (Điều 7.3.1–7.3.2, pt 23–32, tr.40–45).
- As,min và Mcr (7.3.3, pt 33–34), khống chế nứt (7.3.4, pt 34, tr.46), mỏi mối nối DƯL (Bảng 2, tr.30).
- Cắt Điều 8.3 đủ 4 phương pháp: 8.3.4.1 đơn giản, 8.3.4.2(a) pt 77–81, 8.3.4.2(b) Bảng 4 chép nguyên văn 8×9 ô, 8.3.4.3 Vci/Vcw (pt 86–89).
- Kèm 8.2.5, 8.2.7, 8.2.9 và 8.3.5 pt 90.
- Lệnh script: `flexure`, `shear` (4 phương pháp), `mcr`. Có 162 test đối chiếu tính tay.

### Phần 10 — Nền móng (đợt 1)

- φ theo đất nền: Bảng 8 móng nông (tr.32); Bảng 9 cọc đóng (tr.33–34); Bảng 10 cọc khoan nhồi (tr.36); Bảng 11–12 cọc siêu nhỏ (tr.37).
- Giảm 20% hệ số Bảng 10 cho móng một cọc.
- TTGH đặc biệt (5.5.3, tr.37): xói, động đất, va trôi.
- Cọc đóng (Điều 7.3.8, tr.73–88):
  - Thử tĩnh Davisson pt(55).
  - Công thức động FHWA pt(56), ENR pt(57).
  - α pt(62), β pt(63), λ pt(64), qp = 9Su pt(65).
  - Nordlund pt(66)–(67), SPT pt(68)–(70), CPT pt(71)–(72).
- Nhóm cọc và sức kháng nhổ (7.3.9–7.3.11, tr.89–91): η 0,65→1,0; pt(73)–(75).
- Cọc khoan nhồi (Điều 8.3.5, tr.106–111):
  - Đất dính: α/Nc pt(85)–(89).
  - Đất rời: β/N60 pt(90)–(95).
  - Đá: pt(96)–(100) và Bảng 22 (αE theo RQD).

## 4. Việc còn nợ

1. **Phần 11 — Mố trụ và tường chắn**: φ, áp lực đất, các TTGH, kiểm tra ổn định.
2. **Phần 14 — Khe co giãn và gối cầu**: chuyển vị, tải trọng thiết kế, hệ số ma sát gối trượt, kiểm tra gối chậu và gối cao su.
3. **Phần 10 đợt 2**:
   - Móng nông Điều 6: sức kháng danh định và lún.
   - Lún cố kết Điều 10.
   - Ổn định Điều 11.
   - P–y 7.3.12 và Bảng 21.
   - Phụ lục B (IGM).
   - Số hóa Hình 18–31: α, β, λ, Kδ, CF, δ/φ, αt, N'q, qL, Ks/Kc.
4. **Phần 5 còn nợ**: Bảng 5 từng ô, xoắn 8.3.6, ma sát mặt tiếp xúc 8.4, bề rộng cánh hiệu dụng 6.2.6 (Phần 4), đường cong σ–ε 7.2.1.
5. **Script**: thêm lệnh `pile` khi xong Phần 10 đợt 2. Hiện chưa có lệnh cho Phần 10. Phải tra số và tính tay theo pt đã dẫn.

## 5. Lỗi in đã phát hiện

Không sửa ngầm bản in.

| Phần | Chỗ in | Vấn đề | Cách xử lý |
|---|---|---|---|
| 5 | Bảng φ, tr.30–31 | Bản in ghi "mặt cắt khống chế kéo". Đợt 1 chép nhầm thành "không khống chế kéo". | Đã sửa theo bản in. Kết quả ở mục K của file Phần 5. |
| 5 | Bảng 4, tr.70 | Hàng bảng in "Vu/f'c". Dễ đọc nhầm là Vu thô. | Ghi rõ hàng là vu/f'c, với vu = Vu/(bv·dv). Không thứ nguyên. |
| 10 | 8.3.5, tr.106 | Dẫn φqp và φqs theo "Bảng 12". Sai. Bảng 12 là hệ số kết cấu cọc siêu nhỏ. | Dùng Bảng 10 (tr.36). Ghi chú sai lệch. |
| 10 | 5.5.3.2, tr.37 | Câu "các hệ số sức kháng bằng." thiếu số. | Không điền. Chỉ nêu phần bản in rõ: nhổ 0,8. |
| 10 | Bảng 9, tr.33 | ENR 0,1 và GAT/FHWA 0,4. Bất thường nhưng đúng bản in. | Giữ nguyên. Cảnh báo khi dùng. |
| 10 | Bảng 10, tr.36 | Typo "Kuhawy" và "đát nền". Bảng 8 in "0.90". | Ghi chú. Dùng giá trị đúng. |

## 6. Cách kiểm chứng và làm tiếp

```bash
python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts   # phải 162 OK
```

- Đặt PDF chuẩn ở `standards/`. Không commit.
  Mất PDF thì tải lại theo bảng A trong `references/nguon-chuan.md`.
  7/7 link đã xác minh HTTP 200. Kích thước khớp bản máy.
- Đọc PDF bằng `python3` và `pymupdf`. Dùng `doc[trang_in - 2].get_text()`. Trang in = trang PDF + 1.
- Bảng và công thức phải render ảnh bằng `get_pixmap` rồi đọc. Text trích hay vỡ phân số và số mũ.
- Quy trình một đợt khóa:
  1. Định vị Điều.
  2. Render và đọc ảnh.
  3. Viết `references/phan-*.md`. Ghi trang và "đề nghị kiểm tra ngẫu nhiên".
  4. Cập nhật `SKILL.md`: bảng định tuyến và trạng thái.
  5. Chạy test.
  6. Commit nhánh, merge `main`, push.

## 7. Mốc lịch sử

| Ngày | Việc |
|---|---|
| 2026-11-27 | Khóa Phần 2–3 và Phần 4. Dựng khung skill và script tính tải. |
| 2026-11-28 | Đổi tên repo thành `tcvn-bridge-road-skills`. Đổi tên skill thành `thiet-ke-cau-11823`. Thêm cài chọn lọc. |
| 2026-11-28 | Phần 5 đợt 3: vật liệu, cắt (Bảng 4), lệnh `shear` và `mcr`. Soi xong 7 điểm đối chiếu. |
| 2026-11-30 | `references/nguon-chuan.md`: xác minh 7 PDF công khai và trang VSQI. |
| 2026-12-01 | Phần 10 đợt 1: Bảng 8–12, cọc đóng 7.3.8, nhóm và nhổ, cọc khoan 8.3.5. |
| 2026-12-01 | Viết lại README, TIEN-DO và SKILL.md theo ASD-STE100. Thêm mục lục, badge và mục tài liệu tham chiếu. |
