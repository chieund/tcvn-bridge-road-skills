# Trạng thái khóa và nguồn theo Phần — thiet-ke-cau-11823

Phần nào đã khóa điều khoản nào, mức đối chiếu với bản in, còn thiếu gì. Tra cứu theo câu hỏi: `INDEX.md`. Lỗi in: `LOI-IN.md`.

## 1. Cách đọc cột "Đối chiếu"

Mỗi file tham chiếu tự ghi mức đối chiếu ở đầu file và ở từng mục. Cột "Đối chiếu" tóm tắt ghi chú đó; test `test_skill_docs.py` kiểm tra bảng khớp với từng file.

- **Đã soi ảnh:** số liệu chép hoặc soát theo ảnh trang in.
- **Một phần:** còn mục chép từ text trích PDF (ghi "chép từ text" hoặc "chưa soi ảnh" tại mục đó). Dùng mục đó phải kèm cảnh báo (quy tắc 7, `SKILL.md`).
- **Đối chiếu text:** đã so với văn bản gốc dạng text, chưa ghi soi ảnh cho toàn file.
- **Bản đồ nội dung:** chỉ liệt kê cấu trúc mục, không chép công thức.
- **Chưa ghi:** file không ghi mức đối chiếu. Coi như chép từ text.
- **⚠:** số chỗ nghi lỗi in hoặc cần soi lại trong file. Chi tiết: `LOI-IN.md`.

## 2. Tổng hợp theo file (trừ Phần 6)

| File | Đối chiếu | ⚠ |
|---|---|---|
| `references/phan-1-yeu-cau-chung.md` | Đã soi ảnh |  |
| `references/phan-2-3-tai-trong.md` | Đã soi ảnh | 5 |
| `references/phan-3-dong-dat.md` | Đã soi ảnh | 1 |
| `references/phan-3-gio.md` | Đã soi ảnh | 1 |
| `references/phan-3-tinh-tai-nuoc-va-va.md` | Đã soi ảnh | 1 |
| `references/phan-3-van-dung-tai-trong.md` | Đã soi ảnh | 3 |
| `references/phan-4-phan-bo.md` | Đã soi ảnh | 3 |
| `references/phan-5-betong.md` | Đã soi ảnh | 5 |
| `references/phan-9-mat-cau.md` | Đã soi ảnh |  |
| `references/phan-10-coc.md` | Đã soi ảnh | 2 |
| `references/phan-10-nen-mong.md` | Đã soi ảnh | 3 |
| `references/phan-11-mo-tru.md` | Đã soi ảnh | 1 |
| `references/phan-11-tuong-mo-dun.md` | Đã soi ảnh |  |
| `references/phan-11-tuong-mse.md` | Đã soi ảnh | 13 |
| `references/phan-12-btct.md` | Đã soi ảnh | 7 |
| `references/phan-12-kim-loai.md` | Đã soi ảnh | 1 |
| `references/phan-12-ong-nhua.md` | Đã soi ảnh |  |
| `references/phan-12-phu-luc-a.md` | Đã soi ảnh | 7 |
| `references/phan-12-tong-quat.md` | Đã soi ảnh |  |
| `references/phan-13-lan-can-tiep.md` | Đã soi ảnh |  |
| `references/phan-13-lan-can.md` | Đã soi ảnh |  |
| `references/phan-14-goi.md` | Đã soi ảnh | 6 |
| `references/phan-14-khe.md` | Đã soi ảnh | 6 |
| `references/phan-6-*.md` (51 file) | xem bảng Phần 6 | |

## 3. Chi tiết theo Phần

### Phần 1

- **Phần 1** — TCVN 11823-1:2017 (`references/phan-1-yeu-cau-chung.md`). Đã khóa Điều 4 (η, TTGH, tính dẻo, tính dư, tầm quan trọng). Ghi 4 mục chưa kiểm hoặc lỗi in.

### Phần 2–3

- **Phần 2** — TCVN 11823-2:2017, Điều 5.2.6.2: giới hạn võng (`phan-2-3-tai-trong.md`, mục F).
- **Phần 3** — TCVN 11823-3:2017: tải trọng và hệ số tải trọng (`phan-2-3-tai-trong.md`). Tĩnh tải Bảng 6, va xe và tàu Điều 6.5, tải trọng nước Điều 7 (`phan-3-tinh-tai-nuoc-va-va.md`). Gió Điều 8 (`phan-3-gio.md`). Vận dụng tải: phân bố qua đất đắp, mỏi, bản mặt cầu, bộ hành (`phan-3-van-dung-tai-trong.md`). Động đất Điều 9.1–9.8 (`phan-3-dong-dat.md`).
  Nguồn văn bản: https://github.com/chieund/tcvn-thiet-ke-cau-duong/blob/main/tcvn-11823-2017/pdf/phan-03-tai-trong-va-he-so-tai-trong.pdf

### Phần 4

- **Phần 4** — TCVN 11823-4:2017, Điều 6.2.2–6.2.3 và 6.2.6 (bề rộng bản cánh có hiệu, `references/phan-4-phan-bo.md`, mục N).
  - Hệ số phân bố g mô men và g lực cắt cho dầm giữa và dầm biên.
  - Đòn bẩy, hiệu chỉnh cầu chéo (Bảng 9, Bảng 13), dầm ngang (Bảng 10), dải tương đương cầu bản (Điều 6.2.3), xe quá tải (pt 16).
  - Đã khóa trong `references/phan-4-phan-bo.md`. Tính bằng lệnh `dist` và `special`.
  - Kiểm tra mặt cắt cứng dầm biên có vách ngăn (tr.47): Phần 4 chỉ nêu yêu cầu, không in công thức.
    `distribution.rigid_exterior_g()` cho giá trị chặn dưới theo tĩnh học của giả thiết đó.
    Khi trích vào hồ sơ, ghi rõ nguồn diễn giải.

### Phần 5

- **Phần 5** — TCVN 11823-5:2017. Đã khóa:
  - φ (Điều 5.4.2.1, tr.30–31).
  - Giới hạn biến dạng và α1/β1 (Điều 7.2.2, tr.39–40).
  - Mỏi mối nối DƯL (Bảng 2, tr.30).
  - Uốn (Điều 7.3.1–7.3.2, tr.40–45, lệnh `flexure`).
  - As,min (Điều 7.3.3, tr.45–46). Khống chế nứt s (Điều 7.3.4, tr.46).
  - Vật liệu (Điều 4.2.4, 4.2.5, 4.2.6, 4.3.2, tr.24–25): Ec pt(8), fr 0,63/0,52/0,45√f'c, Es = 2·10⁵.
  - Lực cắt (Điều 8.3, tr.60–72): 4 phương pháp 8.3.4.1, 8.3.4.2(a), 8.3.4.2(b) Bảng 4, 8.3.4.3 Vci–Vcw. Lệnh `shear` và `mcr`.
  - Đã soi 7 điểm đối chiếu ngẫu nhiên. Sai lệch thuật ngữ ở mục A (φ) đã sửa theo bản in. Xem `references/phan-5-betong.md`, mục K.
  - Đợt 4 (`references/phan-5-betong.md`, mục L): Bảng 5 trọn ô (lệnh `shear --method general-b --sxe`), xoắn 8.3.6 pt 92–94, ma sát cắt 8.4 pt 95–104, giả thiết 7.2.1.
  - Bản in không có đường cong σ–ε bằng số (7.2.1). CHƯA khóa: 8.5, 8.6.
  - Hỏi tới đâu soi bản in tới đó.

### Phần 6 — TCVN 11823-6:2017

Chưa khóa đầy đủ: Điều 13.7.3 trở đi và phần cuối 14.2.8.5 (tr.191–198), 14.2.9 trở đi (tr.201–203), Phụ lục A3.3, A4. Phụ lục C: sơ đồ chưa số hóa.
Lệnh dùng Phần 6: `steel-flexure` (Điều 10.7, Phụ lục D1–D3), `steel-negative` (Điều 10.8). Các trang dùng cho hai lệnh này đã soi lại ảnh; cách đọc lỗi in ghi ở `LOI-IN.md`.

| Đợt | Điều khoản | File | Đối chiếu | ⚠ |
|---|---|---|---|---|
| 1 | Điều 4.1 (E, α, Bảng 1 vật liệu), Điều 4.2 (Bảng 2 chốt), Điều 5.4.2 (φ đầy đủ, soi ảnh tr.34–35), Điều 5.5 | `references/phan-6-thep-01-vat-lieu-chot-phi.md` | Đã soi ảnh |  |
| 2 | Điều 4.3–4.9 và 5.1–5.3 (bulông, đai ốc, đinh neo, đúc, không gỉ, cáp, TTGH) | `references/phan-6-thep-02-bulong-dinh-neo-vat-lieu.md` | Đã soi ảnh |  |
| 3 | Điều 6.2 (Bảng 8), Điều 7.1–7.5 | `references/phan-6-thep-03-tiet-dien-vach-khung-giang.md` | Đã soi ảnh |  |
| 4 | Điều 7.6, 7.7, 8.1, 8.2.1 | `references/phan-6-thep-04-chot-uon-nhiet.md` | Đã soi ảnh |  |
| 5 | Điều 8.2.2–8.7, Bảng 9 | `references/phan-6-thep-05-uon-cat-tru-keo-bulong.md` | Đã soi ảnh |  |
| 6 | Điều 9.1–9.4.1.1 | `references/phan-6-thep-06-nen-doc-truc.md` | Đã soi ảnh |  |
| 7 | Điều 9.4.1.2–9.4.1.3 | `references/phan-6-thep-07-on-dinh-xoan.md` | Đã soi ảnh |  |
| 8 | Bảng 10, Điều 9.4.2.1, pt 38–40 | `references/phan-6-thep-08-on-dinh-tuong-tac-nen-uon.md` | Đã soi ảnh |  |
| 9 | Bảng 11, Điều 9.4.2.2 | `references/phan-6-thep-09-be-rong-ban-hieu-k-b.md` | Đã soi ảnh |  |
| 10 | Điều 9.4.3–9.5 | `references/phan-6-thep-10-cau-kien-to-hop-cft-lien-hop.md` | Đã soi ảnh |  |
| 11 | Điều 9.6 CFST | `references/phan-6-thep-11-ong-cft.md` | Đã soi ảnh |  |
| 12 | Điều 10.1.1–10.1.6 | `references/phan-6-thep-12-uon-chu-i-tiet-dien.md` | Đã soi ảnh |  |
| 13 | Điều 10.1.6–10.1.10.2 (đến pt 89) | `references/phan-6-thep-13-hieu-ung-oan-ban-bung.md` | Đã soi ảnh | 1 |
| 14 | λrw, awc, Điều 10.2 và 10.3.1–10.3.4.1 | `references/phan-6-thep-14-chieu-day-vach-khong-that.md` | Đã soi ảnh |  |
| 15 | Điều 10.3.4.2–10.6.2.3 (đến pt 114) | `references/phan-6-thep-15-ttgh-su-dung-khong-hoi-phuc.md` | Đã soi ảnh |  |
| 16 | Điều 10.6.2.3 (pt 115), 10.6.3–10.6.4, 10.7 (pt 116–124) | `references/phan-6-thep-16-mat-cat-dac-chac.md` | Đã soi ảnh |  |
| 17 | Điều 10.8.1–10.8.2.3 (pt 125–141) | `references/phan-6-thep-17-oan-canh-nen.md` | Đã soi ảnh | 2 |
| 18 | Điều 10.8.3, 10.9.1–10.9.3.2 (pt 142–150) | `references/phan-6-thep-18-ban-bung-cat-truong-hop.md` | Đã soi ảnh |  |
| 19 | Điều 10.9.3.2–10.9.3.3 (pt 151–157), 10.10.1–10.10.1.2 (pt 158) | `references/phan-6-thep-19-he-so-cat-c-k.md` | Đã soi ảnh | 1 |
| 20 | Điều 10.10.1.3–10.10.4.3 (pt 163–181) | `references/phan-6-thep-20-neo-chong-cat.md` | Đã soi ảnh | 1 |
| 21 | Điều 10.11.1–10.11.2.4.2 (pt 183–192, 196–198) | `references/phan-6-thep-21-suon-tang-cung-ngang.md` | Đã soi ảnh | 1 |
| 22 | Điều 10.11.3, 10.12.1–10.12.2.3 (pt 199–206) | `references/phan-6-thep-22-suon-tang-cung-doc.md` | Đã soi ảnh |  |
| 23 | Điều 11.1–11.5 (pt 207–217) | `references/phan-6-thep-23-mat-cat-hop.md` | Đã soi ảnh |  |
| 24 | Điều 11.1 phần cuối, 11.6, 11.7 (pt 218–228) | `references/phan-6-thep-24-hop-uon-duong.md` | Đã soi ảnh |  |
| 25 | Điều 11.8.1–11.8.2.3 đầu (pt 229–245) | `references/phan-6-thep-25-hop-canh-nen.md` | Đã soi ảnh | 3 |
| 26 | Điều 11.8.2.3 phần cuối, 11.8.3, 11.9–11.11 | `references/phan-6-thep-26-hop-ban-keo-neo.md` | Đã soi ảnh | 4 |
| 27 | Điều 12.1–12.2.2.1 | `references/phan-6-thep-27-uon-cat-cuong-do-ong.md` | Đã soi ảnh | 1 |
| 28 | Điều 12.2.2.2–12.2.2.3 đầu | `references/phan-6-thep-28-ong-tron-khong-lien-hop.md` | Đã soi ảnh |  |
| 29 | Điều 12.2.2.3 cuối, 12.2.2.4, 12.2.2.5 đầu | `references/phan-6-thep-29-ong-tron-thep-tgoc.md` | Đã soi ảnh | 1 |
| 30 | Điều 12.2.2.1 phần oằn xoắn, 12.2.2.5–12.2.2.7 | `references/phan-6-thep-30-thep-hinh-u-goc.md` | Đã soi ảnh | 4 |
| 31 | Điều 12.2.2.7 cuối, 12.2.3.1–12.2.3.3 đầu | `references/phan-6-thep-31-thep-boc-be-tong-cfst.md` | Đã soi ảnh | 2 |
| 32 | Điều 12.3, 13.1, 13.2.1–13.2.1.1 đầu | `references/phan-6-thep-32-lien-ket-cat-lien-hop.md` | Đã soi ảnh |  |
| 33 | Điều 13.2.1.1–13.2.4.1 | `references/phan-6-thep-33-bulong-ma-sat.md` | Đã soi ảnh |  |
| 34 | Điều 13.2.4.2–13.2.8 | `references/phan-6-thep-34-lo-bulong-khoang-cach.md` | Đã soi ảnh | 1 |
| 35 | Điều 13.2.8 cuối–13.2.11 | `references/phan-6-thep-35-ep-mat-bulong-keo-cat.md` | Đã soi ảnh | 1 |
| 36 | Điều 13.2.12, 13.3.1–13.3.4 | `references/phan-6-thep-36-bulong-neo-han.md` | Đã soi ảnh |  |
| 37 | Điều 13.3.5–13.3.7, 13.4, 13.5, 13.6.1.1–13.6.1.2 | `references/phan-6-thep-37-han-goc-cat-khuon.md` | Đã soi ảnh |  |
| 38 | Điều 13.6.1.3–13.6.1.4 | `references/phan-6-thep-38-moi-noi-cau-kien-nen.md` | Đã soi ảnh | 1 |
| 39 | Điều 13.6.1.4.3 cuối, 13.6.1.5, 13.6.2, 13.7.1–13.7.2 | `references/phan-6-thep-39-moi-noi-ban-canh.md` | Đã soi ảnh |  |
| 40–46 | Mỏi Điều 6.1 | `references/phan-6-mo.md` | Đã soi ảnh |  |
|  | Bảng 3 phần 1–3 | `references/phan-6-mo-bang3.md` | Đã soi ảnh |  |
|  | Bảng 3 tiếp | `references/phan-6-mo-bang3-tiep.md` | Đã soi ảnh |  |
|  | Mỏi do xoắn | `references/phan-6-mo-xoan.md` | Đã soi ảnh |  |
|  | Điều 13.7.2–14.2.7 | `references/phan-6-quy-dinh-ket-cau.md` | Đã soi ảnh | 3 |
|  | Bản tiếp điểm 14.2.8 | `references/phan-6-ban-tiep-diem.md` | Đã soi ảnh | 1 |
|  | Điều 14.2.8.6–15 | `references/phan-6-giang-vom-coc.md` | Đã soi ảnh | 2 |
|  | Bản đồ Phụ lục A–C | `references/phan-6-phu-luc.md` | Bản đồ nội dung | 2 |
|  | Phụ lục A (A1–A36) | `references/phan-6-phu-luc-a.md` | Đã soi ảnh | 5 |
|  | Phụ lục B (B1–B19) | `references/phan-6-phu-luc-b.md` | Đã soi ảnh | 3 |
|  | Phụ lục C (dàn ý, sơ đồ chưa số hóa) | `references/phan-6-phu-luc-c.md` | Đã soi ảnh |  |
|  | Phụ lục D (Bảng D1–D2, pt D1–D24) | `references/phan-6-phu-luc-d.md` | Đã soi ảnh | 7 |

### Phần 9

- **Phần 9** — TCVN 11823-9:2017 (`references/phan-9-mat-cau.md`). Đã khóa 7.1–7.6 và 8.1–8.5. Chưa khóa: các hình ngoài Hình 1–3.

### Phần 10

- **Phần 10** — TCVN 11823-10:2017 (đợt 1 và 2, `references/phan-10-nen-mong.md`).
  - φ theo đất nền: Bảng 8 móng nông (tr.32), Bảng 9 cọc đóng (tr.33–34), Bảng 10 cọc khoan nhồi (tr.36, giảm 20% cho móng một cọc), Bảng 11–12 cọc siêu nhỏ (tr.37).
  - TTGH đặc biệt (5.5.3, tr.37).
  - Sức kháng cọc đóng (Điều 7.3.8, tr.73–88): Davisson pt 55, FHWA pt 56, ENR pt 57, α–β–λ pt 62–65, Nordlund pt 66–67, SPT pt 68–70, CPT pt 71–72.
  - Nhóm cọc và sức kháng nhổ (7.3.9–7.3.11, pt 73–75).
  - Cọc khoan nhồi (Điều 8.3.5, tr.106–111): α/Nc pt 85–89, β/N60 pt 90–95, đá pt 96–100, Bảng 22 αE.
  - Móng nông Điều 6 (tr.38–63): B', L' pt 8, lún pt 9–26 (Bảng 13), Bảng 14, qn pt 27–49 (Bảng 17–20), lệch tâm, trượt pt 50–51.
  - Sức kháng ngang 7.2.4, 7.3.12, Bảng 21 Pm (tr.70). Phụ lục B tham khảo: IGM pt B1–B40.
  - Đã ghi 19 sai lệch và lỗi in (`references/phan-10-nen-mong.md`, mục H). Đáng chú ý: 8.3.5 dẫn nhầm "Bảng 12"; pt (16)–(18) thiếu Ccε/log; pt (28) in Cwq thay Cwγ; Phụ lục B (B3)–(B5) nghi sai đơn vị.
  - Đợt 3: lún nhóm cọc 7.2.3.1–7.2.3.2 (pt 52–54, Hình 15–16 mô tả, `references/phan-10-nen-mong.md`, mục G).
  - Đợt 6: Phụ lục A (tham khảo, động đất: pt A1, Hình A1–A9). Đợt 5: Phụ lục C phân loại RMR (Bảng C1–C3). Đợt 4: Điều 9 cọc siêu nhỏ (pt 103–117, Bảng 10.9.3.5.2-1 αb). Hệ số sức kháng Bảng 13–14 của Điều 9 không có trong bản in: không dùng (`references/phan-10-nen-mong.md`, mục G2.6).
  - Không số hóa biểu đồ (Hình 4–14, 18–31, B1, B3). Phần 10 đã khóa đủ Điều 5–9 và Phụ lục A–C; Phụ lục A chỉ có mục tham khảo.
  - Chưa khóa theo mục lục: 4.6.2.3, 4.6.5, 5.2.4, 5.5.2.1, 5.5.2.3, 5.5.2.4, 5.5.3.1, 6.1.7, 6.1.8, 6.2.4.1, 6.3.1.3, 6.3.2.1, 6.3.2.2, 6.3.2.4, 6.4.1, 6.4.2, 7.1.6.1.

### Phần 11

- **Phần 11** — TCVN 11823-11:2017 (`references/phan-11-mo-tru.md`, `phan-11-tuong-mse.md`, `phan-11-tuong-mo-dun.md`). Đã khóa Điều 1–11:
  - TTGH và φ: Bảng 1 tường vĩnh cửu (tr.14–15), TTGH đặc biệt 5.8 (tr.16).
  - Mố và tường thông thường (Điều 6): sức kháng ép, lệch tâm 2/3 và 9/10, xói ngầm 0,20/0,30, ổn định tổng thể, động đất.
  - Trụ (Điều 7), tường hẫng (Điều 8), tường neo (Điều 9, pt 6).
  - Tường MSE (Điều 10): kích thước, ổn định ngoài và trong, ăn mòn, Bảng 2–4, động đất pt 17–34.
  - Tường mô đun (Điều 11).
  - Đã ghi 13 lỗi in (`references/phan-11-mo-tru.md`, mục I). Chưa số hóa Hình 1–19. Chưa có lệnh script.
  - Còn thiếu theo mục lục: 6.1.5.1, 6.1.5.2, 9.5.3, 10.6.3.1. Hình 1–19 chưa số hóa.

### Phần 12

- **Phần 12** — TCVN 11823-12:2017, kết cấu vùi và áo hầm. Đã khóa Điều 1–14 và Phụ lục A, gộp theo nhóm kết cấu: `phan-12-tong-quat.md`, `phan-12-kim-loai.md`, `phan-12-btct.md`, `phan-12-ong-nhua.md`, `phan-12-phu-luc-a.md`. Mỗi đoạn gộp có dòng `nguồn:` ghi file gốc; tra theo Điều trong `INDEX.md`. Mức đã đối chiếu của từng file ghi ở mục "Trạng thái phần tiếp theo" cuối file đó.

### Phần 13

- **Phần 13** — TCVN 11823-13:2017 (`references/phan-13-lan-can.md`, `references/phan-13-lan-can-tiep.md`). Đã khóa 7.2–11. Còn thiếu theo mục lục: 7.3.2.2 (chưa đối chiếu nội dung). Hình 10 là sơ đồ, chưa số hóa.

### Phần 14

- **Phần 14** — TCVN 11823-14:2017 (`references/phan-14-khe.md`, `references/phan-14-goi.md`). Đã khóa Điều 4–9:
  - Góc quay dự phòng 0,005 rad (4.2). Khe hở W ≤ 100/75 mm, răng lược, khe mô đun MBJS (Bảng 2–3, pt 1–11).
  - Gối: φ = 1,0, Bảng 4, lực ngang và mô men pt 12–17.
  - PTFE Bảng 5–6, mặt trượt cong pt 20–25, gối chậu pt 26–37.
  - Gối cao su phương pháp B pt 38–68 và phương pháp A pt 69–84, Bảng 7. Đồng thiếc Bảng 8, gối đĩa, dẫn hướng, tấm đệm.
  - Đã ghi 15 lỗi in (`references/phan-14-goi.md`, mục H). Nghiêm trọng: pt (38) in (L − W), pt (59) mất mẫu số, pt (18) thiếu W·D1. Chưa có lệnh script.
  - Chưa khóa theo mục lục: 5.1.1, 5.1.3, 5.6.7, 5.6.9.1–5.6.9.3, 6.5.1, 7.2.6.1, 7.2.6.2, 7.4.5.1.

### Còn thiếu theo mục lục (Phần 2–5)

- **Phần 2, 3, 4, 5 — còn thiếu theo mục lục:** Phần 2 (22 mục), Phần 3 (22; đã khóa thêm Điều 5.1, 6.1.2.6, 6.1.3.3–6.1.7, 6.5, 7, 8, 9.1–9.8; còn Điều 9.9–9.10 và phần sau của 6.1.3.3), Phần 4 (36), Phần 5 (25). Phạm vi các phần này chỉ gồm những điều đã ghi ở trên; các mục còn lại chưa đối chiếu.
