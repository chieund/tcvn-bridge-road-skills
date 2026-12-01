# Phần 10 — Nền móng (TCVN 11823-10:2017): đợt khóa 1 và 2

> Số liệu **chép từ ảnh trang** bản in (180–200 dpi), đối chiếu chéo với text trích.
> Trang in = trang PDF + 1 (kiểm chứng bằng footer: PDF tr.107 in số 108; PDF tr.108 in số 109).
> Nguồn PDF cục bộ / link công khai: xem `nguon-chuan.md` (mục A, Phần 10, 150 trang).
> Đơn vị theo bản in: **MPa, mm, N** cho lực (kN chỉ để đọc); góc: độ.
>
> Đã khóa (đợt 1): hệ số sức kháng theo đất nền của móng nông / cọc đóng / cọc khoan nhồi /
> cọc siêu nhỏ (Bảng 8–12, Điều 5.5.2, tr.32–37); TTGH đặc biệt (5.5.3, tr.37); sức kháng nén
> danh định của **cọc đóng** (Điều 7.3.8, tr.73–88) gồm thử tĩnh Davisson, công thức động
> FHWA/ENR, α–β–λ, Nordlund, SPT, CPT; nhóm cọc + sức kháng nhổ (7.3.9–7.3.11, tr.89–91);
> sức kháng của **cọc khoan nhồi** (Điều 8.3.5, tr.106–111) gồm đất dính α/Nc, đất rời β/N60,
> đá (RQD, Hoek–Brown).
>
> Đã khóa (đợt 2): **móng nông Điều 6** (tr.38–63): kích thước có hiệu, lún đàn hồi, Hough,
> lún cố kết và thứ cấp, lún trên đá, Bảng 13, 14, 17–20, sức kháng nén pt 27–49, lệch tâm, trượt;
> **7.2.4 và 7.3.12** sức kháng ngang, P–y, **Bảng 21** Pm; **Phụ lục B** (IGM, pt B1–B40).
> Đợt 3 (mục G): 7.2.3.1–7.2.3.2 lún nhóm cọc (pt 52–54, Hình 15–16 mô tả), tr.65–69.
> **CHƯA khóa:** Phụ lục A (động đất), Phụ lục C (RMR), Điều 9 cọc siêu nhỏ.
>
> ⚠ Nguyên tắc: giá trị dưới đây lấy THEO BẢN IN TCVN, kể cả khi khác AASHTO LRFD ấn bản khác.
> Cấm "sửa" số theo AASHTO/22TCN 272 mà chưa đối chiếu bản in. Các biểu đồ (Hình 4–14, 18–31, B1, B3)
> **không số hóa**: đọc giá trị từ đường cong là ước lượng, không phải chép số in.
> Dùng phải mở đúng hình in, không nội suy từ trí nhớ.

## A. Hệ số sức kháng theo đất nền — Điều 5.5.2

### A.1 Móng nông — Bảng 8, tr.32 (TTGH cường độ)

| Nhóm | Phương pháp / loại đất / tình trạng | φ |
|---|---|---|
| Sức kháng ép φb | Lý thuyết (Munfakh et al., 2001) — đất sét | **0,50** |
| | Lý thuyết (Munfakh et al., 2001) — cát, dùng CPT | **0,50** |
| | Lý thuyết (Munfakh et al., 2001) — cát, dùng SPT | **0,45** |
| | Nửa thực nghiệm (Meyerhof, 1957) — mọi loại đất | **0,45** |
| | Móng trong đá | **0,45** |
| | Thí nghiệm bàn ép | **0,55** |
| Trượt φτ | Bê tông đúc sẵn trên cát | **0,90** |
| | Bê tông đổ tại chỗ trên cát | **0,80** |
| | Bê tông đổ tại chỗ hoặc đúc sẵn trên đất sét | **0,85** |
| | Đất trên đất | **0,90** |
| | Thành phần áp lực đất bị động của sức kháng trượt (φep) | **0,50** |

### A.2 Cọc đóng — Bảng 9, tr.33–34

**Theo phương pháp xác định sức kháng danh định + mức độ kiểm chứng tại hiện trường (φdyn):**

| Điều kiện / phương pháp | φ |
|---|---|
| Thử tĩnh ≥1 cọc mỗi vị trí địa chất đại diện **và** thử động ≥2 cọc/vị trí (không ít hơn 2% số cọc) | **0,8** |
| Tiêu chí đóng cọc lập bằng thử tĩnh ≥1 cọc/vị trí, **không** thử động | **0,75** |
| Tiêu chí đóng cọc lập bằng thử động trên **100%** số cọc | **0,75** |
| Tiêu chí lập bằng thí nghiệm động, kiểm soát chất lượng bằng thử động ≥2 cọc/vị trí (≥2% số cọc) | **0,65** |
| Phân tích phương trình sóng, **không** đo động/thử tải, có theo dõi xác nhận hiệu suất búa tại hiện trường | **0,5** |
| Công thức cọc động GAT hiệu chỉnh bởi FHWA (cuối hành trình đóng) | **0,4** |
| Công thức đóng cọc mới (New Engineering Record — ENR), định nghĩa tại 7.3.8.5 (cuối hành trình đóng) | **0,1** |

**Theo phương pháp phân tích tĩnh (φstat) và các trạng thái khác:**

| Hạng mục | Phương pháp | φ |
|---|---|---|
| Ma sát thành + mũi, **đất sét/đất hỗn hợp** | α (Tomlinson 1987, Skempton 1951) | **0,35** |
| | β (Esrig & Kirby 1979, Skempton 1951) | **0,25** |
| | λ (Vijayvergiya & Focht 1972, Skempton 1951) | **0,40** |
| Ma sát thành + mũi, **cát** | Nordlund/Thurman (Hannigan 2005) | **0,45** |
| | SPT (Meyerhof) | **0,30** |
| | CPT (Schmertmann) | **0,50** |
| Mũi tựa trên đá | Sổ tay nền móng Canada, 1985 | **0,45** |
| Kiểm toán móng khối quy ước φb1 | Sét | **0,60** |
| Sức kháng nhổ cọc đơn φup | Nordlund | **0,35** |
| | α | **0,25** |
| | β | **0,20** |
| | λ | **0,30** |
| | SPT | **0,25** |
| | CPT | **0,40** |
| | Thử tải tĩnh | **0,60** |
| | Thí nghiệm động có tương hợp tín hiệu | **0,50** |
| Sức kháng nhổ nhóm cọc φug | Mọi loại đất | **0,50** |
| Sức kháng ngang của cọc đơn/nhóm theo đất nền | Mọi loại đất và đá | **1,0** |
| Trạng thái giới hạn kết cấu (cọc thép / cọc BTCT) | Theo Điều 5.4.2 Phần 6 / Điều 5.4.2.1 Phần 5 | — |
| Phân tích khả năng đóng cọc φda | Cọc thép / cọc BTCT | theo Phần 6 / Phần 5 |

Ghi chú bản in (tr.33): `*` tiêu chí đóng cọc = cao độ mũi cọc đạt được + độ chối với loại búa;
`**` thí nghiệm động yêu cầu tương hợp tín hiệu, xác định sức kháng tốt nhất khi đóng vỗ lại cọc.

### A.3 Cọc khoan nhồi — Bảng 10, tr.36

| Hạng mục | Đất / phương pháp | φ |
|---|---|---|
| Sức kháng nén dọc trục cọc đơn φstatic | Thành bên, đất sét — α (Brown et al., 2010) | **0,45** |
| | Chân cọc, đất sét — ứng suất toàn phần (Brown et al., 2010) | **0,40** |
| | Thành bên, cát — β (Brown et al., 2010) | **0,55** |
| | Chân cọc, cát — Brown et al. (2010) | **0,50** |
| | Thành bên, đá biến tính dính kết IGM — Brown et al. (2010) | **0,60** |
| | Chân cọc, IGM — Brown et al. (2010) | **0,55** |
| | Ma sát thành trong đá — Kulhawy et al. (2005) / Brown et al. (2010) | **0,55** |
| | Ma sát thành trong đá — Carter & Kulhawy (1988) | **0,50** |
| | Chân cọc trong đá — Hội Địa kỹ thuật Canada (1985); pp đo áp lực; Brown et al. (2010) | **0,50** |
| Phá hoại móng khối quy ước φb1 | Sét | **0,55** |
| Sức kháng nhổ cọc đơn φup | Sét — α (Brown et al., 2010) | **0,35** |
| | Cát — β (Brown et al., 2010) | **0,45** |
| | Đá — Kulhawy et al. (2005) / Brown et al. (2010) | **0,40** |
| Sức kháng nhổ nhóm cọc φuq | Cát và sét | **0,45** |
| Sức kháng ngang của cọc đơn và nhóm | Mọi loại đất | **1,0** |
| Thử tải tĩnh (nén) φload | Mọi loại đất | **0,70** |
| Thử tải tĩnh (nhổ) φupload | Mọi loại đất | **0,60** |

**Quy tắc giảm 20% (tr.35):** móng chỉ có **một cọc** đỡ trụ cầu → giảm hệ số Bảng 10 đi **20%**;
không được tăng ηR (Điều 3.4 Phần 1) để bù.

### A.4 Cọc siêu nhỏ — Bảng 11 & Bảng 12, tr.37

| Trạng thái giới hạn | Phương pháp / điều kiện đất | φ |
|---|---|---|
| Sức kháng nén cọc siêu nhỏ đơn φstat | Thành bên (dính kết) — trị số giả định | **0,55** (*) |
| | Mũi cọc trên đá — O'Neill & Reese (1999) | **0,50** |
| | Thí nghiệm tải: thành bên + mũi | lấy **Bảng 9 nhưng ≤ 0,70** |
| Kiểm toán móng khối φbl | Sét | **0,60** |
| Sức kháng nhổ cọc siêu nhỏ đơn φup | Trị số giả định | **0,55** (1) |
| | Thí nghiệm tải nhổ | lấy **Bảng 9 nhưng ≤ 0,70** |
| Sức kháng nhổ nhóm φug | Cát và sét | **0,50** |

(*) Bản in: sức kháng danh định phải xác định bằng thí nghiệm tĩnh tại hiện trường với cọc
thi công theo phương pháp được duyệt; hệ số này dùng cùng trị dính kết giả định để thiết kế
kỹ thuật **trước** khi thí nghiệm thi công đại trà.

| Bảng 12 — kết cấu cọc siêu nhỏ | Chịu kéo | Chịu nén |
|---|---|---|
| Chiều dài có ống vách | φTC = **0,80** | φCC = **0,75** |
| Chiều dài không có ống vách | φTU = **0,80** | φCU = **0,75** |

**Giảm 20% (5.5.2.5, tr.35–36):** cọc trong vùng đất từ biến, đất dẻo lớn, đá mềm hoặc đất
có đặc tính hiếm → giảm hệ số Bảng 11 đi **20%**.

### A.5 Trạng thái giới hạn đặc biệt — Điều 5.5.3, tr.37

- **Xói (5.5.3.2):** phải bảo đảm sức kháng danh định **sau xói** chịu được tổ hợp cường độ
  **không nhân hệ số**; với sức kháng **nhổ** của cọc/cọc khoan: **φ = 0,8 hoặc nhỏ hơn**.
  (Bản in có câu "các hệ số sức kháng bằng." bị khuyết số — xem mục E, không tự điền.)
- **Các TTGH đặc biệt khác (5.5.3.3):** động đất, va trôi do tàu/xe → **φ = 1,0**;
  sức kháng nhổ cọc/cọc khoan: **φ = 0,8 hoặc nhỏ hơn**.

## E. Móng nông — Điều 6 (tr.38–63) — đợt 2

> Đã soi ảnh trang 2026-12-01: pt (8)–(51), Bảng 13, 14, 17–20.
> **Bản in không có Bảng 15 và Bảng 16** (đánh số nhảy từ Bảng 14 sang Bảng 17).
> Lún cố kết và ổn định tổng thể nằm trong Điều 6 (6.2.4, 6.2.5). Phần 10 không có Điều 10, 11.

### E.1 Yêu cầu chung (6.1, tr.38–40)

- Móng phải ổn định với lật (lệch tâm), trượt, nâng, ổn định chung và dịch chuyển ngang.
- Chiều sâu đặt móng (6.1.2): dưới chiều sâu xói lở lớn nhất, theo Điều 6.4.4 Phần 2.
- **Kích thước có hiệu** (6.1.3), pt (8): `B' = B − 2·eB`; `L' = L − 2·eL`.
  Dùng `B'`, `L'` thay `B`, `L` trong mọi pt, Bảng, Hình về sức kháng (6.3.1.1).
- Phân bố ứng suất trên diện tích có hiệu (6.1.4): **đều** trên nền đất; **tuyến tính** (tam giác, hình thang) trên nền đá.
- Nước ngầm (6.1.6): dùng mực nước ngầm cao nhất.

### E.2 TTGH sử dụng — lún (6.2, tr.40–48)

- Đánh giá tổng lún, chênh lệch lún, ổn định tổng thể. Tiêu chuẩn chuyển vị theo Điều 5.2.1.
- Tải (6.2.3): lún tức thời dùng **Sử dụng I**. Lún theo thời gian trên đất dính: chỉ tải lâu dài.
- Tổng lún, pt (9): `St = Se + Sc + Ss` (đàn hồi + cố kết + thứ cấp), mm.
- Phân bố ứng suất đứng: Hình 4 (Boussinesq, móng dài vô hạn L > 5B và móng vuông).

**Đất rời (6.2.4.2, tr.41–43):**

| Phương pháp | Công thức | pt |
|---|---|---|
| Bán không gian đàn hồi | `Se = [q0·(1 − ν²)·√A'] / (Es·βz)` | (10) |
| Hough | `Se = Σ ΔHi`; `ΔHi = Hc·(1/C')·log[(σ'0 + Δσv)/σ'0]` | (11), (12) |

- `Es` xác định ở độ sâu khoảng **1/2 đến 2/3 B** dưới đáy móng; thay đổi nhiều: bình quân gia quyền.
- `C'` theo Hình 5 với `N1 = N160` (Điều 4.6.2.4).

**Bảng 13 — Hệ số hình dạng đàn hồi và độ cứng βz, EPRI (1983) (tr.42):**

| L/B | βz mềm (trung bình) | βz cứng |
|---|---|---|
| Hình tròn | **1,04** | **1,13** |
| 1 | **1,06** | **1,08** |
| 2 | **1,09** | **1,10** |
| 3 | **1,13** | **1,15** |
| 5 | **1,22** | **1,24** |
| 10 | **1,41** | **1,41** |

**Đất dính — lún cố kết (6.2.4.3, tr.43–46).** Như bản in (xem lỗi in mục H):

| Trường hợp | Theo độ rỗng e | pt | Theo ứng biến εv | pt |
|---|---|---|---|---|
| Quá cố kết σ'p > σ'0 | `Sc = [Hc/(1+e0)]·[Cr·log(σ'p/σ'0) + Cc·log(σ'f/σ'p)]` | (13) | `Sc = Hc·[Crε·log(σ'p/σ'0) + log(σ'f/σ'p)]` | (16) |
| Cố kết thường σ'p = σ'0 | `Sc = [Hc/(1+e0)]·[Cc·log(σ'f/σ'p)]` | (14) | `Sc = Hc·Ccε·(σ'f/σ'p)` | (17) |
| Chưa cố kết σ'p < σ'0 | `Sc = [Hc/(1+e0)]·[Cc·log(σ'f/σ'pc)]` | (15) | `Sc = Hc·Ccε·(σ'f/σ'pc)` | (18) |

- Hiệu ứng ba chiều, pt (19): `Sc(3-D) = µc·Sc(1-D)`, `µc` theo Hình 8. Áp dụng khi B nhỏ so với Hc.
- Thời gian cố kết, pt (20): `t = T·Hd² / cv`; `T` theo Hình 9; `Hd` đường thoát nước dài nhất (mm); `cv` (mm²/năm).
- Lún thứ cấp: pt (21) `Ss = [cα/(1+e0)]·Hc·log(t2/t1)`; pt (22) `Ss = cαε·Hc·log(t2/t1)`.
  `t1` = thời điểm đạt **90%** lún cố kết sơ cấp (năm); `t2` = tuổi thọ kết cấu (năm).

**Nền đá (6.2.4.4, tr.47–48):**

- Đá trung bình đến rất tốt (RMR): có thể giả thiết lún đàn hồi **nhỏ hơn 15 mm**.
- Phải tính lún khi RQD **≤ 10%**, hoặc khe nối xấu (tỷ lệ tương đối **≤ 10%**), hoặc không đạt loại trung bình–rất tốt.
- Móng tròn hoặc vuông: pt (23) `ρ = q0·(1 − ν²)·λ·Ip/Em` (bản in ghi `λ`, định nghĩa ghi `r`); pt (24) `Ip = √π / βz`.
- Móng chữ nhật: pt (25) `ρ = q0·(1 − ν²)·B·Ip/Em`; pt (26) `Ip = (L/B)^(1/2) / βz`.
- `βz` lấy cột **cứng** của Bảng 13. `ν` theo Bảng 7 khi không có thí nghiệm. `r` = bán kính hoặc B/2.

**Ổn định tổng thể (6.2.5, tr.48):** tổ hợp Sử dụng I; theo Điều 4.1 Phần 3, Điều 5.2.3 Phần 10, Điều 6.3.4 Phần 11.

**Bảng 14 — Giá trị giới hạn sức kháng cho móng nông, TTGH sử dụng (tr.49).**
Dùng cho cầu nhỏ khi thiếu số liệu khảo sát. Giới hạn lún **dưới 25 mm**. Chỉ dùng cho TTGH sử dụng.

| Loại vật liệu chịu lực | Độ bền chắc tại vị trí | Biên độ thông thường (MPa) | Khuyến nghị (MPa) |
|---|---|---|---|
| Đá khối phun trào và biến chất: granit, diorit, gnai, khối kết xi măng hóa (chắc, nứt rất nhỏ) | Rất cứng, đá chắc | 5,7–9,6 | **7,7** |
| Đá biến chất dạng tấm: đá phiến đen, đá phiến diệp thạch (chắc, nứt nhỏ) | Đá cứng | 2,9–3,8 | **3,4** |
| Đá trầm tích: phiến sét xi măng hóa cứng, bột kết, cát kết, đá vôi không hang caster | Đá cứng | 1,4–2,4 | **1,9** |
| Đá phong hóa bất kỳ hoặc vỡ, trừ đá pha sét hàm lượng cao (đá phiến sét) | Độ cứng trung bình | 0,77–1,1 | **0,96** |
| Đá phiến sét đặc chắc hoặc đá pha sét hàm lượng cao, rắn chắc | Độ cứng trung bình | 0,77–1,1 | **0,96** |
| Đất cấp phối hạt nhỏ và hạt thô tốt: tảng sét cứng (GC) | Rất chặt | 0,57–1,1 | **0,96** |
| Sỏi, cát lẫn sỏi, hỗn hợp sỏi cuội (GW, GP, SW, SP) | Rất chặt / Trung bình–chặt / Rời | 0,57–0,96 / 0,38–0,67 / 0,19–0,57 | **0,67 / 0,48 / 0,29** |
| Cát hạt thô tới trung, cát với cuội nhỏ (SW, SP) | Rất chặt / Trung bình–chặt / Xốp | 0,38–0,57 / 0,19–0,38 / 0,096–0,19 | **0,38 / 0,29 / 0,14** |
| Cát hạt nhỏ đến trung, đất phù sa hoặc cát pha sét hạt trung tới thô | Rất chặt / Trung bình–chặt / Xốp | 0,29–0,18 (*) / 0,19–0,38 / 0,096–0,19 | **0,29 / 0,24 / 0,14** |
| Cát nhỏ, bụi hoặc cát pha sét hạt nhỏ đến trung (SP, SM, SC) | Rất chặt / Trung bình–chặt / Xốp | 0,29–0,18 (*) / 0,19–0,38 / 0,096–0,19 | **0,29 / 0,24 / 0,14** |
| Sét vô cơ đồng nhất, sét cát hay sét bùn (CL, CH) | Rất chặt / Trung bình–chặt / Xốp rời | 0,29–0,57 / 0,19–0,29 / 0,048–0,096 | **0,38 / 0,19 / 0,048** |
| Bùn vô cơ, bùn sét hoặc bùn cát, cát hạt nhỏ pha sét trầm tích (ML, MH) | Sệt quánh tới cứng / Sệt trung bình tới sệt quánh / Mềm | 0,19–0,38 / 0,096–0,29 / 0,048–0,096 | **0,29 / 0,14 / 0,048** |

(*) Bản in "0,29-0,18" — khoảng đảo chiều, xem mục H.

- Bán thực nghiệm (6.2.6.2): đá theo RMR. Giá trị không vượt cường độ nén nở hông của đá hoặc sức kháng danh định bê tông **0,3·f'c**.

### E.3 TTGH cường độ — sức kháng nén nền đất (6.3.1, tr.50–60)

- pt (27): `qR = φb·qn`; `φb` theo Điều 5.5.2.2 (Bảng 8).
- Nền đất rời: ứng suất có hiệu, thông số thoát nước. Nền đất dính: ứng suất tổng, không thoát nước.
  Đất đầm chặt: lấy kết quả an toàn hơn của hai phân tích.

**Phương trình cơ sở, như bản in (tr.51):**

| Công thức | pt |
|---|---|
| `qn = c·Ncm + (g·ρ·Df·Nqm·Cwq × 10⁻⁹) + (0,5·g·ρ·B·Nγm·Cwq × 10⁻⁹)` — ⚠ số hạng 3 in `Cwq`, định nghĩa có `Cwγ` | (28) |
| `Ncm = Nc·sc·ic` | (29) |
| `Nqm = Nq·sq·dq·iq` | (30) |
| `Nγm = Nγ·sγ·iγ` | (31) |
| Φf = 0: `ic = 1 − n·H / (c·B·L·Nc)` | (32) |
| Φf > 0: `ic = iq − [(1 − iq)/(Nq − 1)]` | (33) |
| `iq = [1 − H / (V + c·B·L·cot Φf)]^n` | (34) |
| `iγ = [1 − H / (V + c·B·L·cot Φf)]^(n+1)` | (35) |
| `n = [(2 + L/B)/(1 + L/B)]·cos²θ + [(2 + B/L)/(1 + B/L)]·sin²θ` | (36) |

`g` (m/s²); `c` sức kháng cắt không thoát nước (MPa); `ρ` khối lượng riêng (kg/m³); `Df`, `B`, `L` (mm);
`H`, `V` tải ngang, tải đứng **không hệ số** (N); `θ` góc hình chiếu phương lực trên mặt phẳng móng (độ).

**Bảng 17 — Hệ số khả năng chịu ép Nc (Prandtl 1921), Nq (Reissner 1924), Nγ (Vesic 1975) (tr.52):**

| Φf | Nc | Nq | Nγ | Φf | Nc | Nq | Nγ |
|---|---|---|---|---|---|---|---|
| 0 | 5,14 | 1,0 | 0,0 | 23 | 18,1 | 8,7 | 8,2 |
| 1 | 5,4 | 1,1 | 0,1 | 24 | 19,3 | 9,6 | 9,4 |
| 2 | 5,6 | 1,2 | 0,2 | 25 | 20,7 | 10,7 | 10,9 |
| 3 | 5,9 | 1,3 | 0,2 | 26 | 22,3 | 11,9 | 12,5 |
| 4 | 6,2 | 1,4 | 0,3 | 27 | 23,9 | 13,2 | 14,5 |
| 5 | 6,5 | 1,6 | 0,5 | 28 | 25,8 | 14,7 | 16,7 |
| 6 | 6,8 | 1,7 | 0,6 | 29 | 27,9 | 16,4 | 19,3 |
| 7 | 7,2 | 1,9 | 0,7 | 30 | 30,1 | 18,4 | 22,4 |
| 8 | 7,5 | 2,1 | 0,9 | 31 | 32,7 | 20,6 | 26,0 |
| 9 | 7,9 | 2,3 | 1,0 | 32 | 35,5 | 23,2 | 30,2 |
| 10 | 8,4 | 2,5 | 1,2 | 33 | 38,6 | 26,1 | 35,2 |
| 11 | 8,8 | 2,7 | 1,4 | 34 | 42,2 | 29,4 | 41,1 |
| 12 | 9,3 | 3,0 | 1,7 | 35 | 46,1 | 33,3 | 48,0 |
| 13 | 9,8 | 3,3 | 2,0 | 36 | 50,6 | 37,8 | 56,3 |
| 14 | 10,4 | 3,6 | 2,3 | 37 | 55,6 | 42,9 | 66,2 |
| 15 | 11,0 | 3,9 | 2,7 | 38 | 61,4 | 48,9 | 78,0 |
| 16 | 11,6 | 4,3 | 3,1 | 39 | 67,9 | 56,0 | 92,3 |
| 17 | 12,3 | 4,8 | 3,5 | 40 | 75,3 | 64,2 | 109,4 |
| 18 | 13,1 | 5,3 | 4,1 | 41 | 83,9 | 73,9 | 130,2 |
| 19 | 13,9 | 5,8 | 4,7 | 42 | 93,7 | 85,4 | 155,6 |
| 20 | 14,8 | 6,4 | 5,4 | 43 | 105,1 | 99,0 | 186,5 |
| 21 | 15,8 | 7,1 | 6,2 | 44 | 118,4 | 115,3 | 224,6 |
| 22 | 16,9 | 7,8 | 7,1 | 45 | 133,9 | 134,9 | 271,8 |

**Bảng 18 — Hệ số Cwq, Cwγ theo mực nước ngầm Dw (tr.53):**

| Dw | Cwq | Cwγ |
|---|---|---|
| 0,0 | **0,5** | **0,5** |
| Df | **1,0** | **0,5** |
| > 1,5B + Df | **1,0** | **1,0** |

**Bảng 19 — Hệ số điều chỉnh hình dạng (tr.53):**

| Góc ma sát | sc (lực dính) | sγ (trọng lượng riêng) | sq (đất đắp) |
|---|---|---|---|
| Φf = 0 | `1 + B/(5L)` | **1,0** | **1,0** |
| Φf > 0 | `1 + (B/L)·(Nq/Nc)` | `1 − 0,4·(B/L)` | `1 + (B/L)·tan Φf` |

**Bảng 20 — Hệ số điều chỉnh độ sâu dq (tr.53):**

| Φf (độ) | Df/B = 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| 32 | **1,20** | **1,30** | **1,35** | **1,40** |
| 37 | **1,20** | **1,25** | **1,30** | **1,35** |
| 42 | **1,15** | **1,20** | **1,25** | **1,30** |

- Chỉ dùng `dq` khi đất phía trên cao độ chịu lực cũng rắn chắc như lớp dưới; nếu không, lấy **1,0**.
- Nội suy tuyến tính cho góc ma sát trung gian (bản in ghi "Bảng 19", xem mục H).

**Trường hợp đặc biệt (tr.54–59):**

| Trường hợp | Công thức | pt |
|---|---|---|
| Cắt cục bộ, chọc thủng | `c* = 0,67·c`; `φ* = tan⁻¹(0,67·tan Φf)` | (37), (38) |
| Móng trên hoặc gần mái dốc | `Nq = 0`; `Nc`, `Nγ` thay bằng `Ncq`, `Nγq` (Hình 10, 11) | (39) |
| Hệ số ổn định mái dốc | `B < Hs`: `Ns = 0`; `B ≥ Hs`: `Ns = [g·γ·Hs/c] × 10⁻⁹` | (40), (41) |
| Chiều sâu giới hạn lớp thứ hai | `Hcrit = 3·B·ln(q1/q2) / [2·(1 + B/L)]` | (42) |
| Hai lớp không thoát nước, lớp trên cứng trên lớp dưới mềm | `Nm = (1/βm + k·sc·Nc) ≤ sc·Nc`; `βm = B·L / [2·(B + L)·Hs2]`; `k = c2/c1` | (43)–(45) |
| Hai lớp không thoát nước, lớp mềm trên lớp cứng | `Nm` theo Hình 13; `Ncm = Nm`; `Nqm = 1,0` | — |
| Hai lớp thoát nước | `qn = [q2 + (1/K)·c'1·cot φ'1]·e^{2[1 + (B/L)]·K·tan φ'1·(H/B)} − (1/K)·c'1·cot φ'1` | (46) |
| | `K = (1 − sin² φ'1)/(1 + sin² φ'1)` | (47) |
| SPT, cát | `qn = 3,2 × 10⁻⁵ · N̄160 · B · (Cwq·Df/B + Cwγ)` (bản in "3,,2") | (48) |
| CPT, đất rời | `qn = 8,2 × 10⁻⁵ · q̄c · B · (Cwq·Df/B + Cwγ)` | (49) |

- SPT: `N̄160` trung bình từ đáy móng tới **1,5B** dưới đáy. CPT: `q̄c` trung bình trong chiều sâu **B** dưới đáy.
- Thí nghiệm bàn nén (6.3.1.4): AASHTO T235 và ASTM D 1194.

### E.4 Nền đá, lệch tâm, trượt (6.3.2–6.3.4, tr.60–62)

- Đá (6.3.2): đánh giá theo RMR (Phụ lục C) khi không đánh giá được bằng kỹ thuật.
  Ứng suất nén có hệ số của nền đá **không lớn hơn** ứng suất nén có hệ số của bê tông móng.
- **Lệch tâm TTGH cường độ (6.3.3):** `e ≤ B/3` (hoặc L/3) trên nền đất; `e ≤ 0,45·B` (hoặc 0,45·L) trên nền đá.
- **Trượt (6.3.4):**
  - pt (50): `RR = φ·Rn = φτ·Rτ + φep·Rep`; `φτ`, `φep` theo **Bảng 8**.
  - Đất rời, pt (51): `Rτ = V·tan δ`; `tan δ = tan φf` (bê tông đổ tại chỗ), `= 0,8·tan φf` (bê tông lắp ghép).
  - Đất sét: lấy nhỏ hơn của lực dính, hoặc (khi có lớp đệm hạt đầm chặt dày **≥ 150 mm**) một nửa ứng suất pháp.
    Hình 14: `qs = min(Su; 0,5·σ'v)`.
  - Sét: xét khe hở do co ngót giữa móng và đất.

### E.5 TTGH đặc biệt và kết cấu (6.4–6.5, tr.62–63)

- Kiểm sức kháng nén, lệch tâm, trượt, ổn định tổng thể; φ theo Điều 5.5.3.
- Lệch tâm TTGH đặc biệt: theo Điều 6.5 Phần 11. Hoạt tải làm giảm lệch tâm ở Đặc biệt I: lấy **0,0**.
- Kết cấu móng (6.5): theo Phần 5. Móng lệch tâm: dùng biểu đồ ứng suất hình thang hoặc tam giác do tải có hệ số.

## F. Chuyển vị ngang và sức kháng ngang của cọc — 7.2.4, 7.3.12, Bảng 21 (tr.69–70, 92–93)

- Chuyển vị ngang (7.2.4): phương pháp có tương tác kết cấu–đất. Tiêu chuẩn chuyển vị theo Điều 5.2.1.
  Xét hướng mặt cắt cọc không đối xứng. Thí nghiệm tĩnh theo **ASTM D 3966**.
- Phân tích P–y: **nhân P với Pm** (Bảng 21) để xét hiệu ứng nhóm.
- Sức kháng danh định chịu lực ngang (7.3.12, tr.92–93):
  - Đất quanh cọc mô hình bằng đường cong **P–y** theo loại đất tại vị trí.
  - Tải tác dụng là tải có hệ số (ngang + đứng). Phân tích cọc đơn đại diện hoặc toàn nhóm.
  - Bệ cọc luôn ngập trong đất: cộng sức kháng P–y của đất trên mặt bệ.
  - Hồ sơ phải ghi **chiều sâu ngập tối thiểu** để có ngàm cố định. Tính với φ đất **= 1,0** (Bảng 9).
  - Không đạt ngàm: thêm cọc, tăng đường kính, hoặc tăng khoảng cách. Cọc xiên được dùng, **trừ khi có lực kéo xuống**.

**Bảng 21 — Hệ số Pm xét ảnh hưởng cản ngang của hàng nhiều cọc (tr.70):**

| Khoảng cách tim cọc (theo hướng chịu lực) | Hàng 1 | Hàng 2 | Hàng 3 hoặc cao hơn |
|---|---|---|---|
| 3B | **0,8** | **0,4** | **0,3** |
| 5B | **1,0** | **0,85** | **0,7** |

- Hướng tải và khoảng cách: Hình 17. Tải vuông góc với một hàng: chỉ dùng hệ số < 1 khi khoảng cách **≤ 5B**;
  `Pm = 0,8` khi khoảng cách **3B**.
- Bảng không nêu cách lấy cho khoảng cách trung gian 3B–5B. Bản in không ghi nội suy.

## G. Lún nhóm cọc — Điều 7.2.3 (tr.65–69), đợt 3

### G.1 Móng tương đương — 7.2.3.1 (tr.66–67)

- Lún của nhóm cọc tính với giả thiết tải trọng tác dụng trên một **móng tương đương** theo độ sâu cọc đóng vào trong đất chịu lực như qui định trong **Hình 15** và **Hình 16**.
- Lún của nhóm cọc được đánh giá cho cọc trong đất dính, đất gồm các lớp đất dính và cọc trong đất hạt rời tới xốp. Tải trọng dùng để tính lún là tĩnh tải thường xuyên tác dụng trên móng.
- Khi dùng móng tương đương cho móng cọc **không áp dụng chiết giảm kích thước** của móng tương đương B′ và L′ như khi dùng thiết kế móng nông.
- **Hình 15** (tr.67): phân bố ứng suất bên dưới móng tương đương đối với nhóm cọc theo Hannigan và cộng sự (2006), gồm bốn trường hợp: (a) cọc chống trong sét cứng hoặc cát trên lớp sét mềm, tại độ sâu D; (b) cọc ma sát trong sét, tại độ sâu 2/3·D; (c) cọc ma sát trong cát rắn trên các lớp sét, tại độ sâu 8/9·D, có sức kháng ép giới hạn nᴄᵤ của lớp sét; (d) cọc chịu lực ma sát và lực chống đầu cọc trong đất nhiều lớp khác nhau, tại độ sâu 2/3·D. Độ lún của nhóm cọc = độ nén của các lớp H₁, H₂, H₃ dưới áp lực phân bố biểu diễn trên hình vẽ.
  - Chú dẫn: diện tích mặt bằng hình bao của nhóm cọc = (B)(Y); diện tích mặt bằng (B₁)(Y₁) = hình chiếu của diện tích (B)(Y) ở độ sâu phân bố áp lực. Với bệ cọc tương đối cứng, phân bố áp lực giả định thay đổi theo chiều sâu như trên; với bệ cọc mềm hoặc nhóm các bệ cọc nhỏ riêng lẻ, tính áp lực theo lý thuyết đàn hồi.
- **Hình 16** (tr.68): vị trí móng tương đương theo Duncan và Buchignani (1976): lớp yếu phía trên, lớp tốt phía dưới; móng tương đương đặt tại độ sâu D_b (ranh giới 2D_b/3 và D_b/3) với độ dốc 1 : 2.

### G.2 Tính độ lún của nhóm cọc trong đất dính — 7.2.3.2 (tr.68–69)

- Dùng phương pháp xác định độ lún của móng nông để tính độ lún của nhóm cọc trong đất dính theo mô hình qui đổi ra móng tương đương như mô tả ở Hình 15 và 16.
- Độ lún của nhóm cọc trong đất rời có thể tính như sau:
  - khi có số liệu SPT: `ρ = 30·q·I·√B / N1₆₀` (52);
  - khi có số liệu CPT: `ρ = q·B·I / (24·qc)` (53);
  - hệ số ảnh hưởng sự chôn sâu có hiệu: `I = 1 − 0,125·(D′/B) ≥ 0,5` (54).
- Ký hiệu:
  - `ρ` độ lún của nhóm cọc (mm);
  - `q` áp lực tịnh của móng ở tại độ sâu 2D_b/3 như chỉ trên Hình 15, áp lực này bằng tải trọng đặt ở đỉnh nhóm cọc không bao gồm trọng lượng cọc và đất ở giữa các cọc chia cho diện tích của móng tương đương (MPa);
  - `B` bề rộng của kích thước nhỏ nhất của nhóm cọc (mm);
  - `I` hệ số ảnh hưởng của sự chôn sâu có hiệu của nhóm cọc;
  - `D′` chiều sâu có hiệu lấy bằng 2D_b/3 (mm);
  - `D_b` chiều sâu cọc ngập trong lớp đất tạo ra sức kháng cọc, như minh họa trên Hình 15 (mm);
  - `N1₆₀` số nhát búa điều chỉnh theo cả hai yếu tố áp lực chiều sâu và hiệu ứng có hiệu của búa (số nhát búa/300 mm) như qui định ở Điều 4.6.2.4;
  - `qc` sức kháng mũi côn tĩnh (MPa).
- Các phương pháp khác dùng để tính lún trong đất rời như phương pháp Hough nêu trong Điều 6.2.4.2 cũng có thể dùng với phương pháp móng tương đương.
- Trị số N1₆₀ điều chỉnh hay sức kháng mũi côn phải lấy trị số trung bình trên chiều sâu bằng chiều rộng B của nhóm cọc phía dưới móng tương đương. Các pt (52) hoặc (53) chỉ dùng sự phân bố áp lực như biểu thị trên Hình 15b và Hình 16.

**Ghi nhận lỗi in và điểm cần lưu ý (KHÔNG tự sửa):**
- **Văn bản tr.68–69:** nhắc "Hình 15 b" trong khi Hình 15 có bốn phần a–d (phần b là cọc ma sát trong sét, tại 2/3·D). Ghi theo bản in, chưa đối chiếu nguồn khác.
- **Pt (52)–(54):** công thức đọc từ ảnh; ký hiệu N1₆₀ và qc theo chú giải ngay sau pt. Không tự điền trị số khi thiếu.

## H. Sai lệch / lỗi in ấn phát hiện (ghi để đối chiếu, KHÔNG tự sửa bản in)

1. **8.3.5 tr.106:** dẫn φqp, φqs theo "Bảng 12" — Bảng 12 là hệ số kết cấu **cọc siêu nhỏ**
   (tr.37). Bảng đúng là **Bảng 10** (tr.36). Skill dùng Bảng 10, ghi chú khi trích.
2. **5.5.3.2 tr.37:** câu "…và các hệ số sức kháng bằng." **thiếu số** (bản in khuyết). Không điền;
   riêng nhổ cọc/cọc khoan bản in ghi rõ **0,8 hoặc nhỏ hơn**.
3. **Bảng 9 tr.33:** dòng "công thức đóng cọc mới (ENR)… **0,1**" — đúng bản in, rất thấp; dùng
   phải nêu rõ nguồn. Dòng "GAT/FHWA **0,4**" cũng đúng bản in.
4. **Bảng 10 tr.36:** "Kuhawy" = typo của **Kulhawy**; "đát nền" = typo "đất nền" ở tiêu đề.
5. **Bảng 8 tr.32:** ô "Đất trên đất **0.90**" in dấu chấm thập phân (các ô khác dùng phẩy).
6. **7.3.8.5 tr.76:** giới hạn "**2,5x10⁶ N**" in dạng `2,5x106` (lỗi số mũ) — đọc là 2,5×10⁶ N.

7. **Bảng 15, 16:** bản in không có. Số Bảng nhảy từ 14 (tr.49) sang 17 (tr.52).
8. **Bảng 14 tr.49:** hai hàng cát hạt nhỏ ghi khoảng "rất chặt" là "**0,29-0,18**" (đảo chiều, thấp hơn khuyến nghị 0,29). Ô sét "0,048- 0,0960." thừa dấu chấm.
9. **pt (16) tr.44:** số hạng thứ hai `log(σ'f/σ'p)` **thiếu hệ số `Ccε`**. pt (17), (18): **thiếu `log`**, in `Hc·Ccε·(σ'f/σ'p)`. Không tự sửa; báo khi dùng.
10. **pt (23) tr.47:** công thức in `λ`; phần định nghĩa chỉ có `r` (bán kính). Đọc là `r`.
11. **pt (28) tr.51:** số hạng thứ ba in `Cwq`; định nghĩa nêu `Cwγ`, và Bảng 18 có cột `Cwγ` riêng. Ghi nhận, báo khi dùng.
12. **pt (33) tr.51:** in `Ic` hoa (là `ic`). **6.3.1.2.3 tr.54:** "Trong Phương trình 27" — phương trình cơ sở là pt (28).
13. **Bảng 20 tr.53:** câu chú thích nói nội suy "giá trị cho trong **Bảng 19**" — Bảng có góc ma sát là Bảng 20.
14. **Bảng 17 tr.52:** ô Φf = 6 in "6.8", Φf = 24 in "9.4" (dấu chấm). Giá trị không đổi.
15. **pt (48) tr.59:** in "**3,,2**×10⁻⁵" (thừa dấu phẩy). Đọc là 3,2×10⁻⁵.
16. **Phụ lục B (B3)–(B5) tr.142:** `qu (MPa) = 1,66·N`, `fSN = 0,52·N`, `qBN = 6,35·N`. Với N = 50: qu = 83 MPa cho "đá sét giống đất" (N < 100) — **bất hợp lý về độ lớn**. Nghi sai đơn vị hoặc thiếu số mũ. Không dùng khi chưa đối chiếu.
17. **Phụ lục B (B9) tr.144:** mẫu số in `1 − µb` (đúng ra `νb`); (B9)–(B10) dùng `L`, (B16) dùng `D` cho cùng chiều sâu ngàm. Dòng thừa "D13" dưới (B13).
18. **Phụ lục B (B36), (B39), (B40) tr.148:** `faa` **không định nghĩa**; (B38) có dấu "−" thừa trước ngoặc nhọn; (B37) dùng `kf`, (B40) dùng `Kf`.
19. **Phụ lục B tr.146:** "điểm (Qc1, wc1) trên Hình B1" — đường cong ở **Hình B2**.

## I. Đề nghị kiểm tra ngẫu nhiên (đợt sau)

Các mục **chưa số hóa** vì là **biểu đồ** trong bản in — khi dùng phải mở đúng hình:

1. **Hình 18** (tr.78): α theo Su (Tomlinson 1980) — cọc đóng vào sét.
2. **Hình 19** (tr.79): β theo OCR (Esrig & Kirby 1979).
3. **Hình 20** (tr.80): λ theo chiều sâu/loại cọc (Vijayvergiya & Focht 1972).
4. **Hình 21–26** (tr.81–84): Kδ theo φf, CF, δ/φf theo dạng cọc (Nordlund).
5. **Hình 27–29** (tr.85–86): αt, N'q, qL giới hạn (Nordlund/Meyerhof).
6. **Hình 30–31** (tr.88–89): quy tắc đường tối thiểu CPT + Ks/Kc.
7. **Hình 4–14** (tr.41–58): phân bố ứng suất, C' Hough, cố kết, µc, T, Ncq/Nγq, Nm, sức kháng trượt sét.
8. **Hình B1, B3** (tr.141, 147): α và n cho IGM.

Đợt 2 — người dùng nên soi lại:

1. Bảng 17 tr.52 — 6 ô ngẫu nhiên (ví dụ Φf = 30: 30,1 / 18,4 / 22,4).
2. Bảng 14 tr.49 — hàng cát hạt nhỏ "0,29-0,18".
3. Bảng 20 tr.53 — hàng Φf = 37.
4. pt (16)–(18) tr.44 — xác nhận thiếu `Ccε` và `log`.
5. Phụ lục B (B3)–(B5) tr.142 — xác nhận hệ số 1,66 / 0,52 / 6,35.

## J. Quy ước dùng cho skill

- Hỏi **φ** → tra đúng bảng theo **loại móng + phương pháp xác định sức kháng + mức kiểm chứng
  hiện trường**; nêu Bảng + trang + điều kiện giảm 20% (móng 1 cọc / cọc siêu nhỏ đất yếu).
- Hỏi **sức kháng cọc** → chọn nhóm: thử tĩnh / động / sóng / công thức động / tĩnh học (α, β, λ,
  Nordlund, SPT, CPT) và **dẫn đúng pt**; đơn vị MPa–mm–N.
- Hỏi **cọc khoan** → tách đất dính (85–89) / đất rời (90–95) / đá (96–100); nhắc bỏ 1500 mm
  đầu cọc và điều kiện Su < 0,024 MPa (Nc × 0,67).
- Hỏi **nhổ/nhóm** → 73–75, η 0,65→1,0; kiểm chọc thủng lớp yếu.
- Hỏi **móng nông** → B', L' pt (8); qn pt (28)–(36) với Bảng 17–20; φb Bảng 8; lệch tâm B/3 (đất), 0,45B (đá); trượt pt (50)–(51).
  Nhắc lỗi in `Cwq`/`Cwγ` ở số hạng thứ ba pt (28).
- Hỏi **lún móng nông** → St pt (9); đất rời pt (10) + Bảng 13 hoặc Hough; đất dính pt (13)–(15); đá pt (23)–(26). Nhắc lỗi in pt (16)–(18).
- Hỏi **P–y nhóm cọc** → Bảng 21; ghi rõ bản in không nêu nội suy giữa 3B và 5B.
- Hỏi **IGM / Phụ lục B** → nói rõ là phụ lục tham khảo; cảnh báo (B3)–(B5).
- Mọi câu trả lời có số: **công thức → thay số → kết quả → ĐẠT/KHÔNG ĐẠT**, kèm dòng "cần kỹ sư
  kiểm chứng trước khi đưa vào hồ sơ".

