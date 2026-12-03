# Phần 5 — Kết cấu bê tông (TCVN 11823-5:2017)

> Số liệu **chép từ ảnh trang** bản gốc (đường dẫn PDF ở file `nguon-chuan.md`), trang in =
> trang PDF + 1. Nguồn PDF cục bộ,
> https://github.com/chieund/tcvn-thiet-ke-cau-duong/blob/main/tcvn-11823-2017/pdf/phan-05-ket-cau-be-tong.pdf
> (192 trang). Đơn vị: **MPa, mm, biến dạng mm/mm**.
> Đã khóa: φ sức kháng (tr.30–31); giới hạn biến dạng + khối ứng suất chữ nhật (tr.39–40);
> ngưỡng mỏi mối nối DƯL — Bảng 2 (tr.30); **đợt 2:** lực kháng uốn Điều 7.3.1–7.3.2
> (tr.40–45), cốt thép tối thiểu Điều 7.3.3 (tr.45–46), khống chế nứt Điều 7.3.4 (tr.46);
> **đợt 3 (2026-11-28):** vật liệu Điều 4.2.4/4.2.5/4.2.6/4.3.2 (tr.24–25), lực cắt Điều 8.2.5/
> 8.2.7/8.2.9 + 8.3.3/8.3.4/8.3.5 (tr.60–72) kèm Bảng 4 chép nguyên văn, **7 điểm đối chiếu
> ngẫu nhiên đã soi xong** (kết quả ở mục K cuối file); **đợt 4 (2026-12-01):** Bảng 5 trọn ô,
> xoắn 8.3.6, ma sát cắt 8.4, giả thiết 7.2.1 (mục L).
> Các Điều khác của Phần 5 nằm ở `phan-5-vat-lieu-ttgh.md` (Điều 1–7.1), `phan-5-nen-keo-cat-chung.md`
> (7.3.4–8.3.2), `phan-5-du-ung-luc.md` (8.5–9.5), `phan-5-chi-tiet-cot-thep.md` (Điều 10),
> `phan-5-trien-khai-dac-biet.md` (Điều 11–13), `phan-5-loai-ket-cau.md` (Điều 14, Phụ lục A).
> ⚠ Lưu ý nguyên tắc: giá trị dưới đây lấy THEO BẢN IN TCVN, kể cả khi khác trí nhớ về
> AASHTO LRFD các ấn bản khác. Cấm "sửa" số theo AASHTO/22TCN 272 mà chưa đối chiếu bản in.

## A. Hệ số sức kháng φ — Điều 5.4.2.1 "Thi công theo phương pháp thông thường" (tr.30–31)

Áp dụng cả cho cốt thép thường có giới hạn chảy tới 690 MPa theo Điều 5.4.3.3 (⚠ 5.4.3 không có tiểu mục 5.4.3.3; có lẽ là Điều 4.3.3, xem `LOI-IN.md`).

| Trường hợp | φ |
|---|---|
| Mô men / lực dọc — mặt cắt bê tông cốt thép **khống chế kéo** (theo Điều 7.2.1) | **0,90** |
| Mô men / lực dọc — mặt cắt bê tông cốt thép **dự ứng lực khống chế kéo** (theo Điều 7.2.1) | **1,00** ⚠ (đúng bản in; khớp cận trên của pt (12)) |
| Chịu cắt và xoắn — bê tông thường | **0,90** ⚠ (đúng bản in; khác 0,85 hay nhớ từ AASHTO ấn bản khác) |
| Chịu cắt và xoắn — bê tông nhẹ | **0,80** ⚠ |
| Mặt cắt **khống chế nén** có cốt thép xoắn hoặc cốt đai móc theo Điều 7.2.1 (trừ quy định Điều 10.11.3, 10.11.4.1.2 cho động đất vùng 2, 3 ở TTGH đặc biệt) | **0,75** |
| Ép tựa trên bê tông (bearing) | **0,70** |
| Nén trong mô hình chống và giằng (strut-and-tie) | **0,70** |
| Chịu nén trong vùng neo — bê tông thường / bê tông nhẹ | **0,80 / 0,65** |
| Thép chịu kéo trong vùng neo | **1,00** |
| Sức kháng khi đóng cọc | **1,00** |

- Mặt cắt có biến dạng kéo thực εt nằm giữa εcl và εtl: φ **nội suy tuyến tính** từ 0,75
  tới giá trị khống chế kéo (bản in tr.31).
- Với cấu kiện **dự ứng lực**: `0,75 ≤ φ = 0,75 + 0,25·(εt − εcl)/(εtl − εcl) ≤ 1,0` — pt (12).
- Với cấu kiện **không dự ứng lực**: `0,75 ≤ φ = 0,75 + 0,15·(εt − εcl)/(εtl − εcl) ≤ 0,9` — pt (13).
- Bố trí nhiều loại thép có fy khác nhau: dùng **φ nhỏ nhất theo từng loại cốt thép** (tr.31).
- Điều 5.4.2.2 "Thi công theo phân đoạn": lấy φ ở trạng thái cường độ theo Bảng 3 cho điều kiện
  đã chỉ định; điều kiện không có trong Bảng 3 dùng theo Điều 5.4.2.1 (tr.31).

## B. Giới hạn biến dạng — Điều 7.2.2 (tr.39)

- Biến dạng nén giới hạn của bê tông: **εcu = 0,003** (mặt cắt đạt lực kháng danh định khi thớ nén
  ngoài cùng đạt 0,003 đồng thời thép kéo đạt fy).
- **Khống chế nén** (εcl): biến dạng kéo của thớ thép kéo ngoài cùng cân bằng biến dạng khi
  bê tông đạt 0,003. Giá trị lấy theo bản in:
  - thép cấp 420 MPa và toàn bộ thép dự ứng lực: **εcl = 0,002**;
  - cốt thép thường giới hạn chảy tối thiểu 690 MPa: **εcl = 0,004**;
  - khoảng 420–690 MPa: nội suy tuyến tính.
- **Khống chế kéo** (εtl):
  - thép thường fy ≤ 520 MPa và thép dự ứng lực: **εtl = 0,005**;
  - thép thường fy = 690 MPa: **εtl = 0,008**;
  - khoảng 520–690 MPa: nội suy tuyến tính.
- Điều kiện dùng fy thay fs (Điều 7.2.2, tr.39): **c/ds ≤ 0,003/(0,003 + εcl)** — pt (22);
  fs' thay bằng f'y khi c ≤ 3·ds' và fy ≤ 420 MPa; vi phạm thì tính tương thích biến dạng
  hoặc bỏ qua thép chịu nén (A's = 0). Thép 520–690 MPa: ứng suất tính toán ≤ giới hạn chảy.
- Bỏ qua cường độ kéo của bê tông trong tính toán lực kháng danh định (tr.39).

## C. Khối ứng suất chữ nhật tương đương — Điều 7.2.2 (tr.40)

- Ứng suất khối chữ nhật **α1·f'c** phân bố đều trên vùng nén giới hạn a = β1·c (c đo vuông
  góc trục trung hòa).
- **α1 = 0,85** với bê tông f'c ≤ 70 MPa; trên 70 MPa giảm **0,02 cho mỗi 7 MPa** vượt,
  nhưng **α1 ≥ 0,75**.
- **β1 = 0,85** với bê tông f'c ≤ 28 MPa; trên 28 MPa giảm **0,05 cho mỗi 7 MPa** vượt,
  nhưng **β1 ≥ 0,65**.
- Giả thiết khối chữ nhật KHÔNG dùng cho cấu kiện chịu nén mặt cắt chữ nhật rỗng —
  xem Điều 7.4.7 (tr.40 nhắc lại giới hạn).
- Ứng suất trung bình thép DƯL tại lực kháng uốn danh định (Điều 7.3.1.1, tr.40, kéo dính
  bám, fpe ≥ 0,5 fpu): theo công thức của Điều này (chưa phiên tiếp — đợt sau).

## D. Ngưỡng mỏi mối nối cáp dự ứng lực — Bảng 2, tr.30 (mục Mỏi, Điều 5.3)

Biên độ ứng suất không đổi **(ΔF)TH khi số chu kỳ lớn hơn 1.000.000**:

| Loại mối nối | (ΔF)TH |
|---|---|
| Măng sông nhồi vữa, cốt thép phủ epôxy hoặc không | **126 MPa** |
| Măng sông ghép ép nguội không có ren ở đầu, cốt thép phủ có hoặc không phủ epôxy; bộ nối được rèn nguyên khối có ren thô (NC) chồn đầu; măng sông thép có nêm; bộ nối ống ren đầu vát (taper-threaded); mối hàn đối đầu trực tiếp rãnh hình V đơn | **84 MPa** |
| Các loại mối nối khác | **28 MPa** |

CHÚ THÍCH (bản in): "mối nối cơ khí" là tên chung cho các loại măng sông ren (TCVN 8163:2009),
ống nối bọc hai đầu cốt thép, nhồi kim loại giữa hai đầu thanh, ống nối đập kẹp cho thanh kéo,
và các chốt kẹp đầu ép chặt cho thanh nén.

## F. Sức kháng uốn — Điều 7.3.1–7.3.2 (tr.40–45)

- Lực kháng tính toán (Điều 7.3.2.1): **Mr = φ·Mn** — pt (31), tr.43 (Mn đơn vị N.mm; φ theo Điều 5.4.2.1 — mục A).
- **DƯL dính bám** (7.3.1.1; áp dụng khi mặt cắt hình chữ nhật/T uốn một trục, phân bố ứng suất
  theo 7.2.2 và **fpe ≥ 0,5·fpu**, tr.40):
  - `fps = fpu·(1 − k·c/dp)` — pt (23);  `k = 2·(1,04 − fpy/fpu)` — pt (24) (tr.41).
  - Trục trung hòa — chữ T pt (25): `c = (Aps·fpu + As·fs − A's·f's − α1·f'c·(b−bw)·hf) /
    (α1·f'c·β1·bw + k·Aps·fpu/dp)`; chữ nhật pt (26): bỏ số hạng cánh ở tử, mẫu dùng b·(...).
- **DƯL không dính bám** (7.3.1.2, tr.42):
  `fps = fpe + 6300·(dp − c)/λc ≤ fpy` — pt (27);  `λc = 2λi/(2 + Ns)` — pt (28);
  c theo pt (29)/(30) như (25)/(26) nhưng tử số dùng Aps·fps, mẫu không có số hạng k
  (`α1·f'c·β1·bw` / `α1·f'c·β1·b`).
  λi = chiều dài bó tao giữa các neo; Ns = số gối đỡ bó đi qua nằm giữa các neo/điểm dính bám rời rạc.
- **Hỗn hợp dính bám + không dính bám — phân tích chi tiết** (Điều 7.3.1.3.1, tr.42–43): mặc định
  phải phân tích chi tiết, xét tương thích ứng biến giữa mặt cắt và thép DƯL dính bám; ứng suất cáp
  không dính bám xét theo tương thích chuyển vị tổng thể giữa các mặt cắt dính bám của bó cáp trong
  nhịp (điểm neo, yên chuyển hướng...); Mn tính trực tiếp từ ứng suất của phân tích này.
- **Hỗn hợp dính bám + không dính bám — đơn giản hóa** (7.3.1.3.2 tr.43): ứng suất cáp không dính bám lấy bằng fpe; thay Aps·fpu trong pt (25)/(26) bằng
  `Apsb·fpu + Apsu·fpe`; khi dùng pt (32) lấy fps trung bình quân phần của hai loại và tổng diện tích.
- **Mn mặt cắt chữ T** (Điều 7.3.2.2) khi bề dày cánh chịu nén NHỎ HƠN a = β1·c — pt (32), tr.43:
  `Mn = Aps·fps·(dp − a/2) + As·fs·(ds − a/2) − A's·f's·(d's − a/2)
       + α1·f'c·(b − bw)·hf·(a/2 − hf/2)`
- **Mặt cắt chữ nhật** (7.3.2.3 tr.44): khi bề dày cánh chịu nén không nhỏ hơn a → dùng
  pt (23)–(32) với **bw lấy bằng b** (pt (32) tự về dạng chữ nhật).
- Dạng mặt cắt khác (7.3.2.4): giải tích dựa giả thiết Điều 7.2, kèm quy định 7.3.3.
  Phương pháp tương thích ứng biến (7.3.2.5): khi yêu cầu chính xác, dùng quan hệ ứng suất–
  biến dạng vật liệu Điều 7.2.1 (skill chưa khóa Es/đường cong → không tính).
- **Dầm bê tông liên hợp bản mặt cầu, trục trung hòa dưới bản** (7.3.2.6 tr.45): Mn theo
  pt (32) nhưng lấy cường độ nén của BẢN MẶT CẦU trong phạm vi chiều cao vùng DƯL kéo.
- fs, f's theo Điều 7.2.1: fy thay fs khi `c/ds ≤ 0,003/(0,003+εcl)` (pt (22) tr.39);
  f'y thay f's khi `c ≤ 3·d's` và `fy ≤ 420` — ngược lại được BỎ QUA cốt thép chịu nén
  (A's = 0) hoặc tính tương thích (tr.40). Thép 520–690 MPa: ứng suất tính toán ≤ giới hạn chảy.
- Script: lệnh **`flexure`** đã cài đúng các phương trình trên; trường hợp vô nghiệm dẻo
  hoàn toàn (khống chế nén nặng) TỪ CHỐI tính và báo dùng 7.3.2.5.

## G. Lượng cốt thép tối thiểu — Điều 7.3.3 (tr.45–46)

Trừ khi có quy định khác, mọi mặt cắt cấu kiện uốn **không khống chế nén** phải có đủ thép kéo
(thường + DƯL) để `Mr` ít nhất bằng **giá trị nhỏ hơn** trong hai giá trị:

1. **1,33 lần mômen tính toán cần thiết** dưới tổ hợp cường độ thích hợp Bảng 3 Phần 3; và
2. `Mcr = γ3·[(γ1·fr + γ2·fcpe)·Sc − Mdnc·(Sc/Snc − 1)]` — pt (33) (giá trị nứt đầu tiên quy ước):

| Ký hiệu | Nghĩa (bản in) |
|---|---|
| γ1 | hệ số biến động mômen nứt do uốn: **1,2** kết cấu đúc sẵn lắp ghép; **1,6** tất cả kết cấu bê tông khác |
| γ2 | hệ số biến động dự ứng lực: **1,1** bó dính bám; **1,0** bó không dính bám |
| γ3 | tỉ số cường độ chảy danh định / cường độ bền kéo cốt thép: **0,67** A615 cấp 420; **0,75** A706 cấp 420; **1,0** thép DƯL |
| fr | môđun phá hoại bê tông — Điều 4.2.6 (CHƯA phiên công thức, không được đoán) |
| fcpe | ứng suất nén trong bê tông do DƯL hiệu dụng (sau mất mát) tại thớ kéo ngoài cùng do tải ngoài (MPa) |
| Mdnc | tổng mômen tính tải CHƯA nhân hệ số tác dụng lên mặt cắt liên khối/không liên hợp (N.mm) |
| Sc, Snc | môđun tiết diện tới thớ biên mặt cắt liên hợp / không liên hợp nơi xuất hiện ứng suất kéo do tải ngoài (mm³) |

- Dầm thiết kế cho mặt cắt nguyên khối/không liên hợp chịu tất cả tải: **thay Snc bằng Sc** (tr.45).
- Phải áp dụng thêm quy định Điều 10.8 (tr.46).

## H. Khống chế nứt bằng phân bố cốt thép — Điều 7.3.4 (tr.46)

Áp dụng cho mọi cốt thép của cấu kiện bê tông cốt thép (TRỪ bản mặt cầu thiết kế theo Điều 7.2
Phần 9) khi ứng suất kéo trong mặt cắt vượt **80%** cường độ chịu kéo do uốn Điều 4.2.6 ở tổ hợp
sử dụng Bảng 3 Phần 3. Khoảng cách lớp thép gần mặt chịu kéo nhất phải thỏa:

- `s ≤ 123000·γe/(βs·fss) − 2·dc` — pt (34);
- `βs = 1 + dc/(0,7·(h − dc))`;
- γe = **1,00** phơi lộ cấp 1; **0,75** phơi lộ cấp 2 (định nghĩa cấp 2 nối tiếp trang 47 — chưa phiên trọn);
- dc = bê tông bảo vệ từ thớ kéo ngoài cùng tới trọng tâm thép uốn gần nhất (mm);
- fss = ứng suất kéo thép thường ở TTGH sử dụng, **không vượt 0,60·fy** (MPa);
- h = tổng độ dày hoặc chiều sâu cấu kiện (mm).

## I. Vật liệu — Điều 4.2/4.3 (tr.24–25) — đợt 3

- **Ec — pt (8) tr.24**: `Ec = 0,0017·K₁·wc²·(f'c)^0,33` (MPa; wc kg/m³ 1440–2500,
  f'c tới 105 MPa; K₁ = 1,0 trừ khi thí nghiệm cốt liệu được duyệt). Vd: f'c 35, wc 2400
  → Ec ≈ 31 650 MPa (lệnh `steel-stud` tính Ec theo pt này khi không nhập `--Ec`).
- **4.2.3.2**: không có số đo → `f'ci = 0,80·f'c` tại tuổi đặt tải ban đầu (tr.24).
- **Hệ số Poisson 4.2.5**: 0,20 — bê tông nhẹ tới 70 MPa, thường tới 105 MPa; kết cấu
  nứt: không xét Poisson (tr.24).
- **fr — Điều 4.2.6 tr.25** (tới 105 MPa, khi chưa có thí nghiệm AASHTO T 97):

  | Trường hợp | fr |
  |---|---|
  | Bê tông thường (dùng chung, gồm ngưỡng 80% ở 7.3.4) | **0,63·√f'c** |
  | Bê tông thường — **khi tính mômen nứt cho Điều 8.3.4.3** | **0,52·√f'c** |
  | Bê tông nhẹ cát thường | 0,52·√f'c |
  | Bê tông nhẹ toàn phần | 0,45·√f'c |

- **Es — Điều 4.3.2 tr.25**: 200 000 MPa cho thép tới 690 MPa.
- 4.3.1: thiết kế bình thường **không dùng fy > 520 MPa**; tới 690 MPa chỉ theo Điều 4.3.3
  (và kéo theo φ cắt đổi? — KHÔNG, φ bảng A giữ; chỉ ghi điều kiện 5.4.2.1 áp dụng tới 690).

## J. Lực cắt — Điều 8.2.5/8.2.7/8.2.9 + 8.3 (tr.60–72) — đợt 3

Đơn vị N, mm, MPa; `shear` nội bộ N, in ra kN. φ cắt theo bảng A (0,90 thường / 0,80 nhẹ).

- **8.2.5 Av,min**: `Av ≥ 0,083·(√f'c/fy)·bv·s` — pt (66) (fy ≤ 690). Hộp DƯL phân đoạn:
  `Av ≥ 0,35·bw·s/fy` — pt (67) (tr.60).
- **8.2.7 smax**: νu < 0,125·f'c (không căn) → `s ≤ 0,8dv ≤ 600`; νu ≥ → `s ≤ 0,4dv ≤ 300` — pt (68)(69).
  Hộp phân đoạn: đai kín chịu xoắn ≤ 1/2 kích thước ngắn nhất mặt cắt và ≤ 300 mm (tr.60).
- **νu — pt (70) tr.62**: `νu = |Vu − φ·Vp|/(φ·bv·dv)`; **dv ≥ max(0,9de; 0,72h)**;
  de = (Aps·fps·dp + As·fy·ds)/(Aps·fps + As·fy) — pt (71). trừ ống bọc: −1/2 D ống không
  bơm vữa, −1/4 D ống bơm vữa (tr.62).
- **8.3.3**: `Vn = Vc + Vs + Vp` pt (72); **trần** `Vn ≤ 0,25·f'c·bv·dv + Vp` pt (73) (không căn);
  `Vc = 0,083·β·√f'c·bv·dv` pt (74); `Vs = Av·fy·dv·(cotθ + cotα)·sinα/s` pt (75);
  thép dọc uốn chờm: `Vs = Av·fy·sinα ≤ 0,25√f'c·bv·dv` pt (76) (tr.64–65).
- **8.3.4.1 đơn giản** (không DƯL, không kéo dọc, đủ đai min, hoặc h < 400 mm):
  β = 2,0; θ = 45° (tr.65).
- **8.3.4.2(a) tổng quát** (tr.65–67): có đai min: `β = 4,8/(1 + 750·εs)` pt (77);
  không đủ đai min: `β = 4,8/(1+750εs) · 51/(39 + Sxe)` pt (78); `θ = 29 + 3500·εs` (độ)
  pt (79); `εs = (|Mu|/dv + 0,5Nu + 0,5|Vu − Vp| − Aps·fpo)/(Es·As + Ep·Aps)` pt (80);
  `Sxe = 35·Sx/(ag + 16)`, chặn 294–2000 mm, pt (81) (tr.66).
  Lưu ý bản in tr.66–67: |Mu| không nhỏ hơn |Vu − Vp|·dv; εs ≤ 6,0·10⁻³; εs âm → mẫu số
  cộng thêm Ec·Ac, không lấy dưới −0,40·10⁻³; cách mặt gối < dv thì lấy εs tại dv; kéo dọc
  làm nứt mặt nén → εs nhân 2; thép cắt ngắn hơn ld → trừ theo tỉ lệ.
- **8.3.4.2(b)**: tra **Bảng 4** tr.70 (ô = θ/β, KHÔNG nội suy — lấy đúng ô chặn trên):
  hàng **vu/f'c** 0,075–0,250 với **vu = Vu/(bv·dv)** (ứng suất cắt MPa — tỉ số KHÔNG thứ
  nguyên; bản in ghi "Vu/f'c" dễ đọc nhầm thành Vu thô — đối chiếu bảng nguồn AASHTO SI
  Table 5.8.3.4.2-1 đã xác nhận); cột εx·1000 từ −0,20 tới 1,00. Bảng 4 nguyên văn đã vào
  `rc_shear.B4_ROWS` (test ô gốc 22,3/6,32 và giữa 25,9/2,74 khớp ảnh in).
  εx: pt (82) đủ đai min (≤0,001), pt (83) thiếu đai min (≤0,002), εx âm → pt (84)
  (mẫu số +2Ec·Ac); Sxe cho Bảng 5: pt (85). Bảng 5 chép trọn ô ở mục L.1.
- **8.3.4.3 đơn giản hóa** (DƯL & không DƯL, đủ đai min, không kéo dọc lớn): Vp = 0,
  θ = 45° (Vci<Vcw → cotθ=1,0; Vci>Vcw → `cotθ = 1,0 + 3·fpc/√f'c ≤ 1,8` pt (89));
  `Vc = nhỏ hơn của Vci, Vcw`:
  `Vci = 0,0525·√f'c·bv·dv + Vd + Vi·Mcre/Mmax ≥ 0,16·√f'c·bv·dv` pt (86) ⚠ hệ số
  0,0525 lấy đúng bản in;
  `Mcre = Sc·(fr + fcpe + Mdnc/Snc)` pt (87) **với fr = 0,52·√f'c** (dòng riêng Điều 4.2.6);
  `Vcw = (0,16·√f'c + 2,09·fpc)·bv·dv + Vp` pt (88) — bản in (PDF trang 71) ghi 2,09·fpc;
  fpc nén sau mọi mất mát tại trọng tâm (dương nén); Vd tĩnh tải không nhân hệ số (DC+DW),
  Vi lực cắt đồng thời Mmax đã nhân hệ số.
- **8.3.5 cốt thép dọc** (tr.72): `As·fy + Aps·fps ≥ |Mu|/(dv·φf) + 0,5Nu/φc +
  (|Vu/φv − Vp| − 0,5Vs)·cotθ` pt (90) (Vs lấy theo pt (75) nhưng ≤ Vu/φv); vùng mép gối
  tới mặt cắt cắt nguy hiểm: pt (91); dầm giản đơn liên tục phải kiểm tra pt (90).
- Bảng 5, 8.3.6 xoắn (pt 92–94), 8.4 ma sát cắt (pt 95–104): đã khóa ở mục L (đợt 4).
  **Chưa phiên**: 8.5/8.6 vùng gối và hộp phân đoạn.
- Script: `shear --method simple|general-a|general-b|simplified` + `mcr`
  (test: test_rc_shear.py — 25 ca).

## K. Kết quả soi đối chiếu 7 điểm (2026-11-28, đợt 3)

| # | Điểm | Kết luận |
|---|---|---|
| 1 | φ DƯL tr.30–31 | φ=**1,00** đúng; **sửa thuật ngữ**: bản in ghi "mặt cắt **khống chế kéo**" (không phải "không khống chế kéo" như chép đợt 1) — mục A đã sửa theo in; cận trên pt (12)=1,0 khớp |
| 2 | φ cắt 0,90 / nhẹ 0,80 (tr.31) | ✅ khớp text trích |
| 3 | εcl 0,002 / εtl 0,005 (tr.39) | ✅ khớp ảnh in (kể cả dùng lẫn εd/εtl); εtl 690 MPa=0,008 ✅ |
| 4 | Bảng 2 dòng 84 MPa (tr.30) | ✅ đủ 4 nhóm (ép nguội không ren; ren thô NC chồn đầu + măng sông thép có nêm; ống ren đầu vát taper; hàn đối đầu V đơn); ghi chú TCVN 8163:2009 ✅ |
| 5 | pt (24) k=2(1,04−fpy/fpu); mẫu pt (25) (tr.41) | ✅ cả hai, đọc từ ảnh 200 dpi |
| 6 | pt (32) dấu (tr.43) | ✅ `− A's·f's(d's − a/2)` và `+ α1f'c(b−bw)hf(a/2 − hf/2)` — file ghi đúng |
| 7 | γ3 0,67/0,75/1,0; βs mẫu 0,7(h−dc) (tr.46) | ✅ text trích khớp |

Hệ quả: mục G dùng `fr = 0,63√f'c` cho Mcr(7.3.3); lệnh `mcr` đã bật tính được As,min.

## L. Đợt 4 (2026-12-01): Bảng 5, xoắn, ma sát cắt mặt tiếp xúc, giả thiết 7.2.1

> Soi ảnh trang 130–220 dpi: tr.38–39, 70, 73–77.

### L.1 Bảng 5 — θ và β với mặt cắt có ít hơn lượng cốt thép ngang tối thiểu (tr.70)

Dùng cho 8.3.4.2(b) khi **không** đủ cốt thép ngang tối thiểu (8.2.5). Hàng: `sxe` (mm, pt 85). Cột: `εx × 1000`.
Mỗi ô: **θ (độ) / β**. Lấy ô chặn trên, không nội suy (như Bảng 4).

| sxe (mm) | ≤ −0,20 | ≤ −0,10 | ≤ −0,05 | ≤ 0 | ≤ 0,125 | ≤ 0,25 | ≤ 0,50 | ≤ 0,75 | ≤ 1,00 | ≤ 1,50 | ≤ 2,00 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ≤ 130 | 25,4 / 6,36 | 25,5 / 6,06 | 25,9 / 5,56 | 26,4 / 5,15 | 27,7 / 4,41 | 28,9 / 3,91 | 30,9 / 3,26 | 32,4 / 2,86 | 33,7 / 2,58 | 35,6 / 2,21 | 37,2 / 1,96 |
| ≤ 250 | 27,6 / 5,78 | 27,6 / 5,78 | 28,3 / 5,38 | 29,3 / 4,89 | 31,6 / 4,05 | 33,5 / 3,52 | 36,3 / 2,88 | 38,4 / 2,50 | 40,1 / 2,23 | 42,7 / 1,88 | 44,7 / 1,65 |
| ≤ 380 | 29,5 / 5,34 | 29,5 / 5,34 | 29,7 / 5,27 | 31,1 / 4,73 | 34,1 / 3,82 | 36,5 / 3,28 | 39,9 / 2,64 | 42,4 / 2,26 | 44,4 / 2,01 | 47,4 / 1,68 | 49,7 / 1,46 |
| ≤ 500 | 31,2 / 4,99 | 31,2 / 4,99 | 31,2 / 4,99 | 32,3 / 4,61 | 36,0 / 3,65 | 38,8 / 3,09 | 42,7 / 2,46 | 45,5 / 2,09 | 47,6 / 1,85 | 50,9 / 1,52 | 53,4 / 1,31 |
| ≤ 750 | 34,1 / 4,46 | 34,1 / 4,46 | 34,1 / 4,46 | 34,2 / 4,43 | 38,9 / 3,39 | 42,3 / 2,82 | 46,9 / 2,19 | 50,1 / 1,84 | 52,6 / 1,60 | 56,3 / 1,30 | 59,0 / 1,10 |
| ≤ 1000 | 36,6 / 4,06 | 36,6 / 4,06 | 36,6 / 4,06 | 36,6 / 4,06 | 41,2 / 3,20 | 45,0 / 2,62 | 50,2 / 2,00 | 53,7 / 1,66 | 56,3 / 1,43 | 60,2 / 1,14 | 63,0 / 0,95 |
| ≤ 1500 | 40,8 / 3,50 | 40,8 / 3,50 | 40,8 / 3,50 | 40,8 / 3,50 | 44,5 / 2,92 | 49,2 / 2,32 | 55,1 / 1,72 | 58,9 / 1,40 | 61,8 / 1,18 | 65,8 / 0,92 | 68,6 / 0,75 |
| ≤ 2000 | 44,3 / 3,10 | 44,3 / 3,10 | 44,3 / 3,10 | 44,33 / 3,10 | 47,1 / 2,71 | 52,3 / 2,11 | 58,7 / 1,52 | 62,8 / 1,21 | 65,7 / 1,01 | 69,7 / 0,76 | 72,4 / 0,62 |

- Ô (≤ 2000; ≤ 0) bản in ghi **44.33** (ba chữ số sau dấu chấm, các ô khác một chữ số). Giữ đúng bản in.
- Bản in dùng dấu chấm thập phân trong Bảng 4 và Bảng 5.
- Script: `rc_shear.B5_ROWS`; lệnh `shear --method general-b --eps-x ... --sxe ...` (thay `--fuc`).

### L.2 Cắt và xoắn kết hợp — Điều 8.3.6 (tr.73–74)

- Cốt thép ngang (8.3.6.1): không ít hơn tổng cốt thép chịu cắt (8.3.3) và chịu xoắn đồng thời (8.2.1, 8.3.6.2).

| Hạng mục | Công thức | pt |
|---|---|---|
| Sức kháng xoắn danh định | `Tn = 2·Ao·At·fy·cot θ / s` | (92) |
| Cốt thép dọc, mặt cắt đặc | `As·fy + Aps·fps ≥ |Mu|/(φ·dv) + 0,5·Nu/φ + cot θ·√[(|Vu/φ − Vp| − 0,5·Vs)² + (0,45·ph·Tu/(2·Ao·φ))²]` | (93) |
| Cốt thép dọc xoắn thêm, mặt cắt hộp | `Aℓ = Tn·ph / (2·Ao·fy)` | (94) |

`Ao` diện tích bao bởi dòng cắt, gồm cả lỗ (mm²); `At` diện tích một nhánh cốt ngang kín chịu xoắn (mặt cắt đặc), hoặc tổng cốt xoắn ngang trong thành ngoài (mặt cắt rỗng) (mm²);
`θ` góc vết nứt (độ) — bản in dẫn "Điều 5.8.3.4" (mục L.5); `ph` chu vi đường tâm cốt ngang xoắn kín (mm);
`Nu` lực dọc tính toán, **dương khi kéo** (N). Mặt cắt hộp: bố trí cốt dọc xoắn ở vòng ngoài bản thành, bản nắp, đáy hộp.
- 8.3.6.3 áp dụng 8.3.5 với điều chỉnh để xét xoắn.

### L.3 Truyền lực cắt qua mặt tiếp xúc — ma sát cắt, Điều 8.4 (tr.74–77)

Áp dụng tại: vết nứt hiện có hoặc tiềm năng; tiếp giáp vật liệu khác nhau; hai khối bê tông đổ khác thời điểm; các phần khác nhau của một mặt cắt.
Cốt thép qua mặt tiếp xúc phải neo đủ hai phía (chiều dài chôn, móc, chùn đầu, hàn) để đạt chảy.

| Hạng mục | Công thức | pt |
|---|---|---|
| Sức kháng có hệ số | `Vri = φ·Vni` | (95) |
| Điều kiện | `Vri ≥ Vui` | (96) |
| Sức kháng danh định | `Vni = c·Acv + µ·[Avf·fy + Pc]` | (97) |
| Giới hạn | `Vni ≤ K1·f'c·Acv` và `Vni ≤ K2·Acv` | (98), (99) |
| | `Acv = bvi·Lvi` | (100) |
| Ứng suất cắt mặt tiếp xúc dầm–bản | `vui = Vu1 / (bvi·dv)` | (101) |
| Lực cắt trên 300 mm dài | `Vui = vui·Acv = vui·300·bvi` (N/300 mm) | (102) |
| Pc là kéo: cốt thép thêm | `Avpc = Pc / (φ·fy)` | (103) |
| Cốt thép tối thiểu | `Avf ≥ 0,35·Acv / fy` | (104) |

- `fy` thiết kế **≤ 420 MPa**. Cốt đai uốn có fy > 420 MPa kéo qua mặt tiếp xúc: vẫn lấy fy ≤ 420 MPa trong pt (97).
- `Pc` lực nén thường xuyên vuông góc mặt tiếp xúc; **kéo thì Pc = 0**. `f'c` lấy của bê tông yếu hơn.
- `φ` lấy cho lực cắt; hai phía khác trọng lượng riêng: lấy giá trị thấp hơn.
- `dv` (8.4.2): khoảng cách trọng tâm thép chịu kéo tới giữa chiều dày bản.
- Khoảng cách dọc các hàng cốt thép cắt tiếp xúc (dầm nguyên khối, dầm tổ hợp): **≤ 600 mm**.

**Hệ số c, µ, K1, K2 — 8.4.3 (tr.76–77):**

| Trường hợp mặt tiếp xúc | c (MPa) | µ | K1 | K2 (MPa) |
|---|---|---|---|---|
| Bản đổ tại chỗ trên dầm bê tông sạch, vữa đã cứng, nhám biên độ cỡ 6 mm | **1,9** | **1,0** | **0,3** | **12,4** (bê tông thường); **9,0** (bê tông nhẹ) |
| Bê tông thường đúc liền khối | **2,8** | **1,4** | **0,25** | **10,3** |
| Bê tông nhẹ đúc liền khối hoặc không liền khối, trên mặt sạch, vữa đã cứng, nhám cỡ 6 mm | **1,7** | **1,0** | **0,25** | **6,9** |
| Bê tông thường đổ tại chỗ, mặt sạch, không váng vữa, nhám cỡ 6 mm | **1,7** | **1,0** | **0,25** | **10,3** |
| Bê tông đổ tại chỗ, mặt sạch, không váng vữa, **không tạo nhám** | **0,52** | **0,6** | **0,2** | **5,5** |
| Bê tông neo vào thép bằng đinh chùn đầu hoặc cốt thép, mặt thép sạch, không sơn | **0,17** | **0,7** | **0,2** | **5,5** |

- Rầm chìa, gờ: **c = 0,0**.

**Miễn cốt thép tối thiểu (8.4.4, tr.77)** — bản đổ tại chỗ trên dầm bê tông sạch không vữa xi măng:
- `Avf` không thấp hơn pt (104) **và** lượng cần để chịu `1,33·Vui/φ` theo pt (97).
- Không áp dụng cốt tối thiểu cho mặt tiếp xúc dầm–bản nhám cỡ 6 mm, khi `vui` pt (101) **< 1,4 MPa** và toàn bộ cốt đai chịu cắt (Điều 8.1.1) đi qua mặt tiếp xúc, neo đủ trong bản.

### L.4 Giả thiết sức kháng — Điều 7.2.1 (tr.38–39)

Bản in **không có đường cong σ–ε bằng số** cho bê tông. 7.2.1 chỉ nêu giả thiết:
- Ứng biến tỷ lệ khoảng cách tới trục trung hòa (cốt thép dính bám hoàn toàn), trừ cấu kiện cao (13.2) và vùng không bình thường.
- Bê tông **không kiềm chế**: ứng biến thích dụng lớn nhất thớ nén **0,003**. Có kiềm chế: được vượt 0,003 trong lõi nếu chứng minh.
- Bỏ qua sức kháng kéo bê tông. Biểu đồ nén hình chữ nhật, parabol hoặc dạng khác, miễn phù hợp thí nghiệm.
- Cân bằng ứng biến: cốt thép kéo đạt fy cùng lúc bê tông nén đạt **0,003**.
- Khối ứng suất chữ nhật đã khóa ở mục C. 7.3.2.5 (tương thích ứng biến) cần đường cong thép và bê tông mà bản in không cho: **không tính**.

### L.5 Sai lệch và lỗi in đợt 4

1. **Bảng 5 tr.70:** ô (sxe ≤ 2000; εx·1000 ≤ 0) in "44.33". Các ô cùng hàng 44,3. Giữ bản in.
2. **8.3.6.2 tr.73:** θ dẫn "Điều **5.8.3.4**" (đánh số AASHTO). Trong TCVN là Điều 8.3.4.
3. **8.4.1 tr.74:** φ dẫn "Điều **4.2.1**". φ cắt nằm ở Điều 5.4.2.1 (mục A).
4. **8.4.3 tr.77:** câu "Có thể dùng nội suy cho **λ** trong trường hợp thay cát một phần" — 8.4.3 không có λ. Câu mồ côi.
5. **pt (94) tr.73:** ký hiệu in `Aλ` cho cốt thép dọc xoắn (thường ký hiệu `Aℓ`).

## E. Quy ước dùng cho skill

- tra φ: xác định chế độ phá hoại (so εt với εcl, εtl) → bảng A; cắt/xoắn dùng φ theo loại bê tông.
- kiểm toán uốn: lệnh `bridge_calc.py flexure ...` (đơn vị MPa/mm, ra kN·m; pt (31) nội bộ dùng N.mm).
- kiểm toán cắt: lệnh `bridge_calc.py shear --method ...` (4 phương pháp Điều 8.3; εs/εx do
  người dùng truyền — script chưa tự phân tích nội lực mặt cắt).
- kiểm tra As,min (mục G): đã bật từ đợt 3 — lệnh `bridge_calc.py mcr --gamma3 ...` tính
  Mcr pt (33) với **fr = 0,63√f'c** (Điều 4.2.6 dòng chung); so Mr ≥ min(1,33·Mu; Mcr).
- khi trích φ / fps / hệ số γ / β θ / fr vào hồ sơ, ghi rõ điều khoản + trang (mục A/F/G/H/I/J).
- kiểm toán cắt thiếu cốt đai tối thiểu: `shear --method general-b --eps-x ... --sxe ...` (Bảng 5).
- xoắn (8.3.6), ma sát cắt mặt tiếp xúc (8.4): chưa có lệnh. Tính tay theo mục L.
- bề rộng cánh hiệu dụng: xem `phan-4-phan-bo.md` mục N (Điều 6.2.6 Phần 4).
- đợt khóa tiếp theo: 8.5/8.6, 8.3.6 điều kiện xét xoắn (8.2.1).

<details>
<summary>Đề nghị kiểm tra ngẫu nhiên đợt 1–2 — ĐÃ SOI XONG 2026-11-28, xem mục K</summary>

(7 điểm gốc giữ nguyên trong lịch sử git; không còn tác vụ mở.)

</details>
