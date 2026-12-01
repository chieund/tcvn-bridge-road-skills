---
name: thiet-ke-cau-11823
description: Trợ lý thiết kế sơ bộ và tra cứu tiêu chuẩn TCVN 11823:2017 (cầu đường bộ Việt Nam) — hệ số khóa sẵn theo văn bản gốc của chuẩn. Dùng khi người dùng hỏi về tải trọng HL-93, hệ số xung kích IM, hệ số làn m, tổ hợp tải trọng (Cường độ/Sử dụng/Đặc biệt/Mỏi), hệ số phân bố hoạt tải cho từng dầm (dầm giữa, dầm biên, cầu chéo), hệ số sức kháng φ và giới hạn biến dạng kết cấu bê tông (Phần 5), hệ số sức kháng theo đất nền và sức kháng cọc đóng/cọc khoan nhồi/cọc siêu nhỏ (Phần 10), chọn sơ bộ kích thước dầm/bản mặt cầu, kiểm tra độ võng, hoặc cần viết đoạn thuyết minh tính toán cầu đường bộ theo TCVN. Các từ khóa: TCVN 11823, cầu đường bộ, HL-93, Super-T, dầm I, bản mặt cầu, hệ số phân bố, dầm biên, cầu chéo, hệ số sức kháng, φ, bê tông dự ứng lực, nền móng, cọc khoan nhồi, cọc đóng, sức kháng cọc, 22TCN 272.
---

# Thiết kế cầu đường bộ theo TCVN 11823:2017 (bản nháp bao quát)

Trợ lý tra cứu, tính sơ bộ và soạn đoạn thuyết minh cho cầu đường bộ Việt Nam.
Phạm vi: **mức sơ bộ / kiểm tra chéo**. Không thay thế phân tích FEM (Midas, RM Bridge)
và không thay thế trách nhiệm thẩm tra của chủ trì thiết kế.

## 1. Nguyên tắc bắt buộc (số liệu KHÔNG được đoán)

1. **Mọi hệ số lấy theo `references/phan-2-3-tai-trong.md`** — file này đã được đối chiếu
   văn bản gốc TCVN 11823-3:2017. Trước khi trả lời có số liệu, đọc file đó trước.
2. Hệ số **không có trong file** → nói rõ "cần kiểm tra Điều/Bảng ... của TCVN 11823
   phần X" và **không tự suy diễn**. Tuyệt đối không lấy số của AASHTO LRFD ấn bản mới
   (IM 25%, γ_LL 1.85, ...) hay của 22TCN 272-01 thay cho TCVN 11823:2017 —
   ba hệ chuẩn này **khác nhau ở đúng những chỗ hay dùng nhất** (xem mục 5).
3. Hệ đơn vị SI: `kN, m, MPa, mm`. Ký hiệu theo chuẩn: `DC, DW, LL, IM, m, γ, η, φ`.
4. Viện dẫn **điều khoản của TCVN** (VD: "Điều 6.1.2.2, Bảng 10 Điều 6.2.1 Phần 3") —
   không viện dẫn số điều của AASHTO vì TCVN đánh số lại (3.6 → 6.x).
5. Kết quả tính: luôn **công thức tổng quát → thay số → kết quả → ĐẠT/KHÔNG ĐẠT**.
6. Đầu ra chỉ là **bản nháp kỹ thuật**; nhắc người dùng một dòng ở cuối: "Cần kỹ sư
   kiểm chứng trước khi đưa vào hồ sơ."

## 2. Định tuyến

Trước khi trả lời, xác định câu hỏi thuộc dòng nào và **đọc file tham chiếu tương ứng trước**:

| Câu hỏi về | Đọc file | Lệnh script |
|---|---|---|
| Hệ số Phần 2–3: tải HL-93, IM, hệ số làn m, γ tổ hợp, lực hãm BR / ly tâm CE / gió, giới hạn võng | `references/phan-2-3-tai-trong.md` | `hl93`, `combine`, `deflection` |
| Phân bố hoạt tải cho từng dầm (g mô men / lực cắt, dầm giữa / dầm biên, cầu chéo, dầm ngang, dải tương đương cầu bản), xe quá tải cấp phép | `references/phan-4-phan-bo.md` | `dist`, `special` |
| Kết cấu bê tông Phần 5: hệ số sức kháng φ theo chế độ phá hoại, φ cắt/xoắn theo loại bê tông, giới hạn biến dạng εcu/εcl/εtl, khối chữ nhật α1/β1, vật liệu Ec/fr/Es (Điều 4.2/4.3), lực kháng uốn BTCT & DƯL (pt 23-32), lực cắt Điều 8.3 (4 phương pháp + Bảng 4), Mcr/As,min, khống chế nứt s, ngưỡng mỏi (ΔF)TH mối nối cáp DƯL | `references/phan-5-betong.md` | `flexure`, `shear`, `mcr` |
| Nền móng Phần 10: hệ số sức kháng theo đất nền của móng nông / cọc đóng / cọc khoan nhồi / cọc siêu nhỏ (Bảng 8–12), TTGH đặc biệt (xói, động đất, nhổ), sức kháng nén cọc đóng (thử tĩnh Davisson, công thức động FHWA/ENR, α–β–λ, Nordlund, SPT, CPT), nhóm cọc + sức kháng nhổ, sức kháng cọc khoan nhồi trong đất dính / đất rời / đá | `references/phan-10-nen-mong.md` | chưa có lệnh — tra số + tính tay theo pt đã dẫn |
| Soạn / định dạng đoạn thuyết minh, văn phong hồ sơ | `references/thuyet-minh.md` | chạy lệnh tính trước, dán kết quả vào khuôn 4 dòng |
| Xin **link nguồn gốc** chuẩn / tra tình trạng hiệu lực / PDF chết link | `references/nguon-chuan.md` | dẫn bảng A (PDF) + bảng B (VSQI), nói rõ bản nào đã xác minh sống |

Bài toán ngoài phạm vi bản nháp (động đất chi tiết, thiết kế móng cọc đầy đủ gồm lún–ổn định–P–y,
dây văng, đúc hẫng...) → nói rõ ngoài phạm vi; hướng dẫn tra bản chuẩn hoặc dùng công cụ chuyên sâu
(xem mục 7). Phần 10 mới khóa **hệ số + sức kháng danh định**, chưa có lún/ổn định/P–y.

## 3. Kiểm tra đầu vào trước khi tính

Thiếu thì **liệt kê đúng các mục còn thiếu và hỏi lại** — không đoán đại:

- **Hình học:** nhịp `L` (m), sơ đồ (giản đơn/liên tục), bề rộng cầu `B`, số làn, cấp đường.
- **Kết cấu:** loại dầm (Super-T / I / bản / hộp BTCT-DƯL), vật liệu `f'c`, `fy`, `fpu`.
- **Tải trọng:** tĩnh tải đã biết hay cần sơ bộ, lớp phủ BTN chiều dày, gió/động đất có xét không.
- **Nội lực** (nếu kiểm toán): `Mu`, `Vu` theo từng TTGH kèm tổ hợp tương ứng.

## 4. Trình tự tính toán sơ bộ

1. **Tĩnh tải:** `DC` = tự trọng kết cấu (trừ bì theo thực tế mặt cắt), `DW` = lớp phủ
   (thường BTN 50–80 mm × 24 kN/m³); hệ số γ theo Bảng 4 (`references`, mục B).
2. **Hoạt tải HL-93:** đặt xe tải thiết kế / xe hai trục + tải làn theo mục C của
   `references`; chọn tổ hợp bất lợi nhất (kể cả trường hợp 90% hai xe cho mô men âm);
   nhân hệ số làn `m` (mục E — không nhân nếu đã dùng hệ số phân bố gần đúng);
   nhân `(1 + IM/100)` cho phần **xe**, không nhân cho phần **làn** (mục D).
3. **Tổ hợp tải trọng:** dùng γ theo Bảng 3 (`references`, mục A). Ghi rõ tên TTGH.
4. **Kiểm tra điều kiện thường dùng:** độ võng hoạt tải (mục F `references`),
   bề rộng vết nứt / ứng suất sử dụng — nếu ngoài phạm vi thì nói rõ.
5. Luôn kèm **bảng tóm tắt** cuối kết quả (hạng mục | giá trị | nguồn điều khoản | ĐẠT/KHÔNG ĐẠT).

### Công cụ tính — KHÔNG tự nhẩm số

Mọi con số ra kết quả phải chạy qua `scripts/bridge_calc.py` (**Python 3.10+**,
thuần thư viện chuẩn — không cần cài package). Đường dẫn `scripts/` tính từ
**thư mục chứa file SKILL.md này** — nếu đang đứng ở thư mục khác thì dùng
đường dẫn tuyệt đối. Windows mặc định CHƯA có Python: thử `python --version`
hoặc `py -3 --version`; nếu lỗi, nhờ người dùng chạy
`winget install Python.Python.3.12` trong Terminal (mở lại Terminal sau cài)
và trên Windows dùng `python` / `py -3` thay cho `python3`.
Dán nguyên phần in ra vào thuyết minh:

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

- `--limit-state`: `str1` Cường độ I, `ser1`/`ser3` Sử dụng I/III, `fat1`/`fat2` Mỏi I/II.
- `--truck` là nội lực do xe **chưa nhân IM**; script tự nhân IM cho xe, không nhân cho làn.
- `--m`: hệ số làn, hoặc hệ số phân bố g (đã chứa m); `--lanes N` để tra m theo Bảng 7.
- `dist`: `--kind moment|shear`, `--place interior|exterior`, `--section` theo Bảng 4;
  **đơn vị đầu vào mm/độ** đúng bản in Phần 4. Cầu chéo thêm `--skew <độ>`
  (nhân Bảng 9 mô men / Bảng 13 lực cắt). Ngoài phạm vi bảng in, truyền `--g-int`
  tường minh hoặc báo cần Điều 6.3. Script in "NGOÀI PHẠM VI" (exit 1) hoặc
  "THIẾU ĐẦU VÀO" (exit 2) → nói thẳng, không tự tính tay thay.
- `special`: nội lực dầm khi có **xe quá tải cấp phép** trên một làn + giao thông
  thường các làn cạnh theo pt (16), Điều 6.2.2.5 (tr.55); `--lever` khi g1 dùng đòn
  bẩy (Z = 1,0). Đứng tên TTGH Cường độ II.
- Ngoài phạm vi script (dầm liên tục, phản lực gom gối, gió, động đất...) → nói rõ,
  không tự tính tay rồi trình bày như kết quả đã kiểm.

## 5. Định dạng thuyết minh đầu ra

Đọc `references/thuyet-minh.md` và trình bày đúng khuôn 4 dòng + văn phong hồ sơ ghi ở đó.

## 6. Bẫy thường gặp (đã kiểm chứng bằng test)

| Bẫy | Giá trị ĐÚNG theo TCVN 11823:2017 |
|---|---|
| Xe tải thiết kế | **35 / 145 / 145 kN** (không phải 80/200/200 của load rating) |
| Xe hai trục (Tandem) | **2 × 110 kN**, cách nhau 1,2 m |
| Tải trọng làn | **9,3 kN/m đều**, phân bố ngang rộng 3 m, **không có thành phần tập trung, không nhân IM** |
| Hệ số xung kích IM | **33%** (mỏi 15%; mối nối bản mặt cầu 75%) — KHÔNG phải 25% của AASHTO ấn bản mới |
| Hệ số làn m | **1,20 / 1,00 / 0,85 / 0,65** (Bảng 7) — không phải bảng 7 bậc của load rating |
| γ hoạt tải Cường độ I | **1,75** (TCVN theo AASHTO 3rd-ed) — không phải 1,85 |
| Ký hiệu điều khoản | Dùng số điều của TCVN (6.1.2, Bảng 10...), không dùng 3.6.x của AASHTO |

## 7. Nguồn theo Phần và giới hạn

Số liệu của từng Phần nằm trong file tham chiếu riêng (bảng định tuyến mục 2):

- **Phần 2** — TCVN 11823-2:2017, Điều 5.2.6.2: giới hạn võng (`phan-2-3-tai-trong.md`, mục F).
- **Phần 3** — TCVN 11823-3:2017, tải trọng và hệ số tải trọng (`phan-2-3-tai-trong.md`);
  nguồn văn bản: https://cokhicongtrinh.com.vn/upload/files/TCVN%2011823_Phan%203_Tai-trong-va-he-so-tai-trong.pdf
- **Phần 4** — TCVN 11823-4:2017, Điều 6.2.2–6.2.3: hệ số phân bố g mô men/lực cắt
  cho dầm giữa + dầm biên, đơn bẩy, hiệu chỉnh cầu chéo (Bảng 9/13), dầm ngang
  (Bảng 10), dải tương đương cầu bản (Điều 6.2.3), xe quá tải (pt 16) — đã khóa
  trong `references/phan-4-phan-bo.md`, tính bằng lệnh `dist` / `special`.
  Riêng kiểm tra **mặt cắt cứng** dầm biên có vách ngăn (tr.47): Phần 4 chỉ nêu yêu
  cầu, KHÔNG in công thức; `distribution.rigid_exterior_g()` cho giá trị chặn dưới
  theo tĩnh học của giả thiết đó — trích dẫn vào hồ sơ phải ghi rõ nguồn diễn giải.
- **Phần 5** — TCVN 11823-5:2017: đã khóa φ (Điều 5.4.2.1, tr.30–31), giới hạn biến dạng +
  khối chữ nhật α1/β1 (Điều 7.2.2, tr.39–40), mỏi mối nối DƯL (Bảng 2, tr.30), **lực kháng uốn
  Điều 7.3.1–7.3.2** (tr.40–45, lệnh `flexure`), As,min (Điều 7.3.3, tr.45–46), khống chế nứt
  s (Điều 7.3.4, tr.46), **vật liệu Điều 4.2.4/4.2.5/4.2.6/4.3.2** (tr.24–25: Ec pt(8),
  fr 0,63/0,52/0,45√f'c, Es=2·10⁵ — đợt 3), **lực cắt Điều 8.3** (tr.60–72: 4 phương pháp
  8.3.4.1/(2a)/(2b-Bảng 4)/8.3.4.3 Vci-Vcw, lệnh `shear` + `mcr`, Bảng 4 chép nguyên văn);
  **7 điểm đối chiếu ngẫu nhiên đã soi xong**, sai lệch thuật ngữ mục φ đã sửa theo bản in —
  xem `references/phan-5-betong.md` mục K. CHƯA khóa: Bảng 5 từng ô, xoắn 8.3.6, ma sát mặt
  tiếp xúc 8.4, đường cong σ–ε bê tông 7.2.1 (tương thích ứng biến). Hỏi tới đâu soi bản gốc
  tới đó.
- **Phần 10** — TCVN 11823-10:2017 (đợt khóa 1, `references/phan-10-nen-mong.md`): hệ số sức
  kháng theo đất nền Bảng 8 (móng nông, tr.32), Bảng 9 (cọc đóng, tr.33–34), Bảng 10 (cọc khoan
  nhồi, tr.36, kèm quy tắc giảm 20% cho móng một cọc), Bảng 11–12 (cọc siêu nhỏ, tr.37), TTGH
  đặc biệt 5.5.3 (tr.37); sức kháng cọc đóng Điều 7.3.8 (tr.73–88: Davisson pt 55, công thức động
  FHWA pt 56 / ENR pt 57, α–β–λ pt 62–65, Nordlund pt 66–67, SPT pt 68–70, CPT pt 71–72);
  nhóm cọc + nhổ (7.3.9–7.3.11, pt 73–75); cọc khoan nhồi Điều 8.3.5 (tr.106–111: α/Nc pt 85–89,
  β/N60 pt 90–95, đá pt 96–100 + Bảng 22 αE). **Đã ghi rõ 6 sai lệch/lỗi in** (mục E — đáng chú ý
  nhất: 8.3.5 dẫn nhầm "Bảng 12", đúng phải là Bảng 10). CHƯA khóa: móng nông Điều 6 (sức kháng
  danh định + lún), Điều 10 (lún cố kết), Điều 11 (ổn định), P–y 7.3.12 + Bảng 21, Phụ lục B
  (IGM), các biểu đồ Hình 18–31 chưa số hóa.
- **Phần 11, 14** (mố trụ/tường chắn, khe co giãn & gối cầu) chưa đưa hệ số vào bản nháp này
  → hỏi tới đâu thành thật tới đó (PDF nguồn đã có trong `nguon-chuan.md`).
- Tổ chức: **một chuẩn = một skill** — trọn TCVN 11823 (Phần 2→14) giữ trong skill này,
  phân Phần ở cấp `references/` + bảng định tuyến mục 2; KHÔNG tách theo Phần (hai skill
  cùng từ khóa cầu/HL-93 sẽ tranh kích hoạt, và người dùng chọn theo mảng chứ không theo
  Phần). Chỉ tách khi có thành phần dùng chéo mảng thật sự — ví dụ khuôn thuyết minh
  thành `cau-thuyet-minh` khi repo có thêm mảng đường/thủy.
