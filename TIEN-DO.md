# Tiến độ khóa số liệu — TCVN 11823:2017 (cầu đường bộ)

> Cập nhật: **2026-12-01** · nhánh `main` @ `c775bcc` · test: **162 OK**
> File này để bất kỳ ai (người mới, cộng tác viên, agent khác) mở repo là biết ngay
> đang có gì, tin được cái gì, còn thiếu cái gì. Cập nhật lại mỗi khi khóa xong một đợt.

## 1. Nguyên tắc bất di bất dịch

1. **Mọi số liệu phải chép từ bản in TCVN**, kèm **số Điều + số trang in**; trang in =
   trang PDF + 1 (đã kiểm chứng cho Phần 5 và Phần 10 bằng footer).
2. Không có trong bản in / chưa đọc → ghi rõ **"CHƯA khóa"**, không suy diễn, không lấy
   số của AASHTO LRFD ấn bản khác hay 22TCN 272-01 thay thế.
3. PDF chuẩn **không commit** (bản quyền, `.gitignore`); link tải + trạng thái hiệu lực
   nằm ở [`skills/thiet-ke-cau-11823/references/nguon-chuan.md`](skills/thiet-ke-cau-11823/references/nguon-chuan.md).
4. Mỗi đợt khóa đều kèm **danh sách "đề nghị kiểm tra ngẫu nhiên"** và ghi lại **lỗi in**
   phát hiện được — không tự sửa bản in, chỉ ghi chú.

## 2. Bảng tiến độ theo Phần

| Phần | Nội dung | Trạng thái | File |
|---|---|---|---|
| 2–3 | Tải trọng HL-93, IM, hệ số làn m, γ tổ hợp, BR/CE/gió, giới hạn võng | ✅ **Đã khóa** | `references/phan-2-3-tai-trong.md` |
| 4 | Phân bố hoạt tải g (dầm giữa/biên, cầu chéo), dầm ngang, cầu bản, xe quá tải | ✅ **Đã khóa** | `references/phan-4-phan-bo.md` |
| 5 | Bê tông: φ, biến dạng, uốn, cắt, vật liệu, nứt, mỏi | 🟡 **Khóa phần lớn** (còn 5 mục) | `references/phan-5-betong.md` |
| 10 | Nền móng: φ theo đất nền, sức kháng cọc đóng/cọc khoan/siêu nhỏ | 🟡 **Đợt 1 xong** (còn móng nông + lún + ổn định) | `references/phan-10-nen-mong.md` |
| 11 | Mố, trụ, tường chắn | ⬜ **Chưa bắt đầu** (PDF có sẵn) | — |
| 14 | Khe co giãn và gối cầu | ⬜ **Chưa bắt đầu** (PDF có sẵn) | — |
| 1, 6, 7, 8, 9, 12, 13 | Yêu cầu chung, thép, gỗ, … | ⛔ **Chưa có PDF** trong tay | — |

## 3. Đã khóa được gì (chi tiết)

### Phần 5 — Kết cấu bê tông
- φ theo chế độ phá hoại (Điều 5.4.2.1, tr.30–31), kể cả φ cắt 0,90 / bê tông nhẹ 0,80.
- Giới hạn biến dạng εcu/εcl/εtl, khối ứng suất chữ nhật α1/β1 (Điều 7.2.2, tr.39–40).
- Vật liệu: Ec pt(8), fr = 0,63/0,52/0,45√f'c, Es = 2·10⁵, Poisson 0,2 (Điều 4.2/4.3, tr.24–25).
- Uốn BTCT & DƯL (Điều 7.3.1–7.3.2, pt 23–32, tr.40–45), As,min + Mcr (7.3.3, pt 33–34),
  khống chế nứt (7.3.4, pt 34, tr.46), mỏi mối nối DƯL (Bảng 2, tr.30).
- Cắt Điều 8.3 đủ 4 phương pháp: 8.3.4.1 đơn giản, 8.3.4.2(a) pt 77–81, 8.3.4.2(b) **Bảng 4
  chép nguyên văn 8×9 ô**, 8.3.4.3 Vci/Vcw (pt 86–89); kèm 8.2.5/8.2.7/8.2.9 và 8.3.5 pt 90.
- Lệnh script: `flexure`, `shear` (4 phương pháp), `mcr`; 162 test đối chiếu tính tay.

### Phần 10 — Nền móng (đợt 1)
- φ theo đất nền: Bảng 8 móng nông (tr.32); Bảng 9 cọc đóng (tr.33–34); Bảng 10 cọc khoan
  nhồi (tr.36) + quy tắc giảm 20% cho móng một cọc; Bảng 11–12 cọc siêu nhỏ (tr.37);
  TTGH đặc biệt — xói/động đất/va trôi (5.5.3, tr.37).
- Cọc đóng (Điều 7.3.8, tr.73–88): thử tĩnh Davisson pt(55); công thức động FHWA pt(56),
  ENR pt(57); α pt(62), β pt(63), λ pt(64), qp = 9Su pt(65); Nordlund pt(66)–(67);
  SPT pt(68)–(70); CPT pt(71)–(72).
- Nhóm cọc + nhổ (7.3.9–7.3.11, tr.89–91): η 0,65→1,0; pt(73)–(75).
- Cọc khoan nhồi (Điều 8.3.5, tr.106–111): đất dính α/Nc pt(85)–(89); đất rời β/N60
  pt(90)–(95); đá pt(96)–(100) + Bảng 22 (αE theo RQD).

## 4. Việc còn nợ (theo thứ tự ưu tiên)

1. **Phần 11 — Mố trụ & tường chắn**: φ, áp lực đất, các TTGH, kiểm toán ổn định.
2. **Phần 14 — Khe co giãn & gối cầu**: chuyển vị/tải trọng thiết kế, hệ số ma sát gối
   trượt, kiểm toán gối chậu/gối cao su.
3. **Phần 10 đợt 2**: móng nông Điều 6 (sức kháng danh định + lún), lún cố kết Điều 10,
   ổn định Điều 11, P–y 7.3.12 + Bảng 21, Phụ lục B (IGM); **số hóa biểu đồ Hình 18–31**
   (α, β, λ, Kδ, CF, δ/φ, αt, N'q, qL, Ks/Kc).
4. **Phần 5 còn nợ**: Bảng 5 từng ô, xoắn 8.3.6, ma sát mặt tiếp xúc 8.4, bề rộng cánh
   hiệu dụng 6.2.6 (Phần 4), đường cong σ–ε 7.2.1.
5. **Script**: thêm lệnh tính sức kháng cọc (`pile`) khi Phần 10 đợt 2 xong; hiện chưa có
   lệnh nào cho Phần 10 — phải tra số + tính tay theo pt đã dẫn.

## 5. Lỗi in đã phát hiện (tuyệt đối không "sửa ngầm")

| Phần | Chỗ in | Vấn đề | Cách xử lý trong skill |
|---|---|---|---|
| 5 | Bảng φ, tr.30–31 | Bản in ghi "mặt cắt **khống chế kéo**", đợt 1 từng chép nhầm "không khống chế kéo" | Đã sửa theo bản in, ghi kết quả ở mục K |
| 5 | Bảng 4, tr.70 | Hàng bảng in "Vu/f'c" dễ đọc nhầm là Vu thô | Ghi rõ hàng là **vu/f'c** với vu = Vu/(bv·dv), không thứ nguyên |
| 10 | 8.3.5, tr.106 | Dẫn φqp/φqs theo **"Bảng 12"** — sai, Bảng 12 là hệ số kết cấu cọc siêu nhỏ | Dùng **Bảng 10** (tr.36), ghi chú sai lệch |
| 10 | 5.5.3.2, tr.37 | Câu "các hệ số sức kháng bằng." **thiếu số** | Không điền; chỉ nêu phần bản in rõ (nhổ: 0,8) |
| 10 | Bảng 9, tr.33 | ENR **0,1**, GAT/FHWA **0,4** (bất thường nhưng đúng bản in) | Giữ nguyên, cảnh báo khi dùng |
| 10 | Bảng 10, tr.36 | Typo "Kuhawy", "đát nền"; Bảng 8 in "0.90" | Ghi chú, dùng giá trị đúng |

## 6. Cách kiểm chứng & làm tiếp

```bash
python3 -m unittest discover -s skills/thiet-ke-cau-11823/scripts   # phải 162 OK
```

- PDF chuẩn đặt ở `standards/` (không commit). Mất thì tải lại theo bảng A trong
  `references/nguon-chuan.md` — 7/7 link đã xác minh HTTP 200 và **kích thước khớp bản máy**.
- Đọc PDF: `python3` + `pymupdf` — `doc[trang_in - 2].get_text()` (trang in = trang PDF + 1);
  bảng/công thức phải **render ảnh** (`get_pixmap`) rồi đọc, text trích hay vỡ phân số/số mũ.
- Quy trình một đợt khóa: định vị Điều → render/đọc ảnh → viết `references/phan-*.md` (kèm
  trang + "đề nghị kiểm tra ngẫu nhiên") → cập nhật `SKILL.md` (bảng định tuyến + trạng thái)
  → test → commit nhánh → merge `main` → push.

## 7. Mốc lịch sử

| Ngày | Việc |
|---|---|
| 2026-11-27 | Khóa Phần 2–3, Phần 4; dựng khung skill + script tính tải |
| 2026-11-28 | Rename repo `tcvn-bridge-road-skills`; đổi tên skill `thiet-ke-cau-11823`; cài chọn lọc |
| 2026-11-28 | Phần 5 đợt 3: vật liệu + cắt (Bảng 4) + `shear`/`mcr`; soi xong 7 điểm đối chiếu |
| 2026-11-30 | `references/nguon-chuan.md`: xác minh 7 PDF công khai + trang VSQI |
| 2026-12-01 | Phần 10 đợt 1: Bảng 8–12, cọc đóng 7.3.8, nhóm/nhổ, cọc khoan 8.3.5 |
