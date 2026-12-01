# Phần 10 — Nền móng (TCVN 11823-10:2017): đợt khóa 1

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
> đá (RQD, Hoek–Brown). **CHƯA khóa:** móng nông Điều 6 (sức kháng danh định, lún),
> Điều 10 (lún cố kết), Điều 11 (ổn định), 7.3.12 P–y, hệ số nhóm trong Bảng 21, Phụ lục B.
>
> ⚠ Nguyên tắc: giá trị dưới đây lấy THEO BẢN IN TCVN, kể cả khi khác AASHTO LRFD ấn bản khác.
> Cấm "sửa" số theo AASHTO/22TCN 272 mà chưa đối chiếu bản in. Các biểu đồ (Hình 18–31)
> **chưa số hóa** — dùng phải đọc đúng hình in, không nội suy từ trí nhớ.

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

## B. Sức kháng nén danh định của cọc đóng — Điều 7.3.8 (tr.73–88)

### B.1 Thử tải tĩnh — 7.3.8.2, pt (55), tr.73

Không thí nghiệm sớm hơn **5 ngày** sau khi đóng xong; theo TCVN 9393:2012 / ASTM D1143,
phương pháp thử nhanh trừ khi cần quan hệ tải–biến dạng dài hạn.

- Cọc đường kính (hoặc cạnh) **≤ 600 mm**: xác định sức kháng theo **Davisson**.
- Cọc **> 900 mm**: dùng chuyển vị đầu cọc Sf theo pt (55):

  **Sf = Q·L/(A·E) + 5,2·B**   (55)

  Q = tải thử (N); L = chiều dài cọc (mm); A = diện tích mặt cắt (mm²);
  E = mô đun đàn hồi cọc (MPa); B = đường kính (cạnh) cọc (mm).
- Cọc **600–900 mm**: **nội suy tuyến tính** giữa hai chuẩn trên.

### B.2 Thử động & phương trình sóng — 7.3.8.3/7.3.8.4, tr.75

- Thử động theo **ASTM D4945**; khi đất hóa mềm/nén chặt theo thời gian phải **vỗ lại cọc**.
- Phương trình sóng phải dựa trên **hệ cọc + búa thực dùng**; tiêu chí đóng lấy ở **EOD**
  (cuối hành trình) hoặc **BOR** (đầu vỗ lại). Khi BOR: sấy búa trước, đếm số nhát cho **25 mm**
  xuyên đầu tiên. Ứng suất đóng không vượt Điều 7.8.

### B.3 Công thức động — 7.3.8.5, pt (56)/(57), tr.75–76

- **FHWA (GAT hiệu chỉnh):**

  **Rndr = 211·√Ed·log₁₀(10·Nb) − 4,45×10⁵**   (56)

- **ENR (New Engineering Record):**

  **Rndr = Ed / (S + 2,5)**   (57)

  Rndr = sức kháng danh định đo khi đóng (N); Ed = năng lượng búa khi va chạm (mm·N; nếu không
  đo được tốc độ thì lấy thế năng = chiều cao nâng × trọng lượng búa); Nb = số nhát búa để cọc
  xuyên vĩnh viễn **25 mm** (nhát/25 mm); S = độ chối (mm).
- **Giới hạn:** **không dùng công thức động khi Rn > 2,5×10⁶ N** (tr.76).
- Công thức động khác → phải hiệu chỉnh theo kết quả thử tải để có φ phù hợp.

### B.4 Phân tích tĩnh học — 7.3.8.6.1, pt (58)–(61), tr.76

**RR = φ·Rn = φqp·Rp + φqs·Rs**   (58)/(59)

**Rp = qp·Ap** (60);  **Rs = qs·As** (61)

qp, qs (MPa); Ap, As (mm²); φ theo Bảng 9 đúng theo phương pháp dùng để tính qp/qs.
Được dùng cả **ứng suất tổng** và **ứng suất có hiệu**, miễn thông số cường độ đất phù hợp.

### B.5 Ma sát thành & mũi trong đất dính — 7.3.8.6.2→7.3.8.6.5

| Phương pháp | Công thức | Trang |
|---|---|---|
| **α** (tổng ứng suất, sét) | **qs = α·Su** (62); α tra **Hình 18** (Tomlinson 1980) theo Su | tr.77–78 |
| **β** (ứng suất có hiệu, cọc lăng trụ) | **qs = β·σ'v** (63); β tra **Hình 19** (Esrig & Kirby 1979) theo OCR | tr.79 |
| **λ** (ứng suất có hiệu + tổng) | **qs = λ·(σ'v + 2·Su)** (64); λ tra **Hình 20** (Vijayvergiya & Focht 1972) | tr.79–80 |
| **Mũi cọc trong sét bão hòa** | **qp = 9·Su** (65) | tr.80 |

Su = sức kháng cắt không thoát nước (MPa); σ'v = ứng suất có hiệu thẳng đứng tại **điểm giữa
lớp** đang xét (MPa); λ theo Hình 20.

### B.6 Nordlund/Thurman — đất rời, 7.3.8.6.6, pt (66)/(67), tr.80–85

Chỉ áp dụng **cát, cát bột không pha sét, sỏi cuội**; ω = góc nghiêng cọc so với phương đứng.

- **Thành bên:** **qs = Kδ·CF·σ'v·sin(δ + ω)/cos ω**   (66)
  Kδ theo **Hình 21–24** (φf = 25°/30°/35°/40°); CF theo **Hình 25** khi δ ≠ φf;
  δ theo **Hình 26** (theo dạng cọc và thể tích chiếm đất V).
- **Mũi cọc:** **qp = αt·N'q·σ'v ≤ qL**   (67)
  αt theo **Hình 27**; N'q theo **Hình 28**; σ'v tại chân cọc **≤ 0,15 MPa**;
  qL theo **Hình 29** (Hanningan et al. 2005 theo Meyerhof 1976).

### B.7 SPT / CPT trong đất rời — 7.3.8.6.7, tr.86–88

Chỉ cho **cát và cát bột không pha sét**.

**SPT (Meyerhof):**

- **qp = 0,038·N₁₆₀·(Db/D) ≤ qL**   (68)
  N₁₆₀ = số búa SPT hiệu chỉnh áp lực tầng phủ (Điều 4.6.2.4, búa/300 mm);
  D = bề rộng/đường kính cọc (mm); Db = chiều dài cọc ngập trong tầng chịu lực (mm).
  **qL = 8 × (0,4·N₁₆₀)** cho **cát**; **qL = 6 × (0,3·N₁₆₀)** cho **cát bột** (MPa).
- **Thành bên, cọc đóng chiếm chỗ** (đặc/hộp mũi kín): **qs = 0,0019·N₁₆₀** (69)
- **Thành bên, cọc đóng không chiếm chỗ** (thành mỏng mũi hở, không tạo lõi đất, vd cọc H):
  **qs = 0,00096·N₁₆₀** (70)
  N₁₆₀ dùng cho qs = trị bình quân **dọc thân cọc** (búa/300 mm).

**CPT (Nottingham & Schmertmann):**

- **qp = (qc1 + qc2)/2**   (71)
  qc1 = trung bình qc trên **y·D** dưới mũi, y từ 0,7→4,0, lấy **giá trị nhỏ nhất** (quy tắc
  đường tối thiểu, kể cả nhánh lên b–c); qc2 = trung bình qc trong **8D trên mũi** (c–e),
  cùng quy tắc; bỏ đỉnh lõm nhỏ nếu trong cát, giữ nếu trong sét.
- **Rs = Ks,c·[ (8D/Li)·Σᵢ₌₁^N₁ fsi·asi·hi + Σᵢ₌N₁^N₂ fsi·asi·hi ]**   (72)
  Kc cho sét / Ks cho cát theo **Hình 31**; Li = chiều sâu tới điểm giữa khoảng đang xét;
  Di = bề rộng/đường kính; fsi = ma sát đơn vị cục bộ CPT (MPa); asi = chu vi; hi = chiều dài
  khoảng; N₁ = số khoảng từ mặt đất đến **8D**; N₂ = từ 8D đến mũi cọc.

## C. Nhóm cọc và sức kháng nhổ — Điều 7.3.9→7.3.11 (tr.89–91)

**Nhóm cọc chịu nén trong sét (7.3.9):** Rn = **giá trị nhỏ hơn** của (tổng sức kháng các cọc
đơn) và (sức kháng của **móng khối tương đương** gồm cọc + đất bao quanh).

- Bệ **không** tiếp xúc chắc với đất **và** đất mặt yếu → nhân sức kháng từng cọc với hiệu suất η:
  **η = 0,65** khi tim–tim = **2,5D**; **η = 1,0** khi = **6,0D**; ở giữa **nội suy tuyến tính**.
- Bệ tiếp đất chắc, hoặc bệ không chắc nhưng đất cứng → **không** chiết giảm.
- **Đất rời:** sức kháng nhóm = tổng các cọc; **η = 1,0** khi tim–tim ≥ 2,5D (bất kể bệ tiếp đất).
- Nhóm cọc tựa lớp cứng trên lớp yếu → phải kiểm **chọc thủng** nhóm vào lớp yếu dưới, dùng
  phương pháp móng nông Điều 6.3.1.2.1 với móng quy ước đặt theo Điều 7.2.3.

**Nhổ cọc đơn (7.3.10):** **RR = φup·Rs** (73) — Rs tính như ma sát thành bên của cọc chịu nén
(7.3.8.6); φup theo Bảng 9. Thử nhổ tĩnh theo **ASTM D3689**; thử động tương hợp theo 7.3.8.3.

**Nhổ nhóm cọc (7.3.11):** **RR = φug·Rug** (74) — Rug = **nhỏ hơn** của (tổng nhổ các cọc đơn)
và (nhổ theo móng khối quy ước).

- Đất rời: khối nhổ theo nêm vát **4:1 (đứng:ngang)** tính từ đáy nhóm (Hình 32); tính **lực đẩy nổi**
  dưới mực nước ngầm.
- Đất dính (Hình 33): **Rn = Rug = (2X + 2Y)·Z·Su + Wg** (75)
  X, Y = bề rộng/dài nhóm (mm); Z = sâu khối đất dưới bệ (mm); Su = cường độ kháng cắt không
  thoát nước trung bình mặt ngoài nhóm (MPa); Wg = trọng lượng khối đất + cọc + bệ (N).

## D. Cọc khoan nhồi — Điều 8.3.5 (tr.106–111)

### D.1 Công thức chung — 8.3.5, pt (82)–(84)

**RR = φqp·Rp + φqs·Rs**   (82);  **Rp = qp·Ap** (83);  **Rs = qs·As** (84)

⚠ Bản in (tr.106) ghi φqp, φqs "quy định trong **Bảng 12**" — nhưng Bảng 12 là hệ số **kết cấu**
của **cọc siêu nhỏ**. Bảng đúng cho cọc khoan nhồi là **Bảng 10 (tr.36)**. Skill dùng Bảng 10 và
ghi rõ sai lệch này khi trích hồ sơ (xem mục E).

### D.2 Cọc khoan trong đất dính — 8.3.5.1 (tr.106–108)

Thiết kế theo **ứng suất tổng** (không thoát nước) và **ứng suất có hiệu** (thoát nước).

- **Thành bên:** **qs = α·Su** (85)
  - **α = 0,55** khi **Su/Pa ≤ 1,5** (86)
  - **α = 0,55 − 0,1·(Su/Pa − 1,5)** khi **1,5 < Su/Pa ≤ 2,5** (87)
    Pa = 0,101 MPa.
- **Không tính vào ma sát thành:** **≥ 1500 mm trên đỉnh cọc**; chu vi phần mở rộng đáy nếu cọc
  mở đáy. Ống vách thép để lại lâu dài → điều chỉnh theo chiều dài/pp hạ ống.
- **Chân cọc (ứng suất tổng, Brown et al.):**
  **qp = Nc·Su ≤ 4,0 MPa**   (88)
  **Nc = 6·[1 + 0,2·(Z/D)] ≤ 9**   (89)
  Z = độ chôn sâu, D = đường kính (mm). Su lấy trong phạm vi **2D dưới đáy**; nếu **Su < 0,024 MPa**
  trong phạm vi đó → **Nc × 0,67**.

### D.3 Cọc khoan trong đất rời — 8.3.5.2 (tr.108–109)

- **Thành bên (β):** **qs = β·σ'v** (90)
  **β = (1 − sin φ'f)·(σ'p/σ'v)^(sin φ'f)·tan φ'f**   (91)
  φ'f = góc ma sát hữu hiệu lớp đất rời; σ'p = ứng suất hữu hiệu tiền cố kết; σ'v = ứng suất
  thẳng đứng hữu hiệu ở giữa lớp.
- **Góc ma sát hiệu chỉnh:** **φ'f = 27,5 + 9,2·log[(N₁)₆₀]**   (92)
- **Tiền cố kết từ SPT:**
  - Cát: **σ'p/pa = 0,47·(N₆₀)^m** (93) — **m = 0,6** cát thạch anh sạch; **m = 0,8** cát bột/đất bột.
  - Sỏi: **σ'p/pa = 0,15·N₆₀** (94)
  pa = 0,101 MPa.
- **Chân cọc:** **qp = 0,057·N₆₀** khi **N₆₀ < 50** (95), **≤ 3,0 MPa** trừ khi thử tải cho phép cao hơn.
- Ống vách để lại vĩnh viễn, hạ bằng búa + lấy đất ra → ma sát thành tính theo **7.3.8.6**.

### D.4 Cọc khoan trong đá — 8.3.5.4 (tr.109–111)

**Thành bên:**

- Thiết bị khoan thông thường: **fs/pa = C·√(qu/pa)**   (96) — **C = 1,0**; qu = cường độ nén dọc
  trục đá (MPa). Nếu qu thành lỗ > cường độ bê tông cọc → lấy theo cường độ bê tông.
- Đá nứt vỡ nhiều, phải dùng ống vách/bơm vữa: **fs/pa = 0,65·αE·√(qu/pa)**   (97)
  αE theo **Bảng 22** (O'Neill & Reese 1999):

  | RQD (%) | Khe nứt khép kín | Khe nứt hở/trét mùn |
  |---|---|---|
  | 100 | 1,00 | 0,85 |
  | 70 | 0,85 | 0,55 |
  | 50 | 0,60 | 0,55 |
  | 30 | 0,50 | 0,50 |
  | 20 | 0,45 | 0,45 |

**Chân cọc:**

- Đá dưới đáy trong **2,0B** liền khối/ít nứt, khe không có vật liệu chèn, ngàm **> 1,5B**:
  **qp = 2,5·qu**   (98)
- Đá không liền khối, khe nứt ngẫu nhiên:
  **qp = A + qu·[mb·(A/qu) + s]^a**   (99)
  **A = σ'vb + qu·[mb·(σ'vb/qu)]^a**   (100)
  σ'vb = ứng suất thẳng đứng hữu hiệu ở cao độ chân cọc; s, a, mb = thông số Hoek–Brown của đá
  nứt theo **GSI** (Điều 4.6.4). (98) là **cận trên** của (99) trừ khi kinh nghiệm/thử tải cho cao hơn.
- **Bỏ qua ma sát thành** khi: đá suy biến làm thành lỗ vụn; đá biến chất phong hóa chứa sét;
  không kiểm soát được độ nhám thành lỗ do đá ròn.
- Cọc khoan trên lớp cứng phủ lớp yếu: giảm qp tuyến tính trong phạm vi **1,5B** trên đỉnh lớp yếu
  (8.3.5.3, tr.109–110).
- **Thử tải (8.3.5.6):** phá hoại khi cọc **tụt không dừng** hoặc **lún/nâng = 5% đường kính**;
  φ theo Bảng 12?? — bản in ghi "Bảng 12" (xem mục E; thực chất là **Bảng 10**). Thử theo ASTM D1143.

## E. Sai lệch / lỗi in ấn phát hiện (ghi để đối chiếu, KHÔNG tự sửa bản in)

1. **8.3.5 tr.106:** dẫn φqp, φqs theo "Bảng 12" — Bảng 12 là hệ số kết cấu **cọc siêu nhỏ**
   (tr.37). Bảng đúng là **Bảng 10** (tr.36). Skill dùng Bảng 10, ghi chú khi trích.
2. **5.5.3.2 tr.37:** câu "…và các hệ số sức kháng bằng." **thiếu số** (bản in khuyết). Không điền;
   riêng nhổ cọc/cọc khoan bản in ghi rõ **0,8 hoặc nhỏ hơn**.
3. **Bảng 9 tr.33:** dòng "công thức đóng cọc mới (ENR)… **0,1**" — đúng bản in, rất thấp; dùng
   phải nêu rõ nguồn. Dòng "GAT/FHWA **0,4**" cũng đúng bản in.
4. **Bảng 10 tr.36:** "Kuhawy" = typo của **Kulhawy**; "đát nền" = typo "đất nền" ở tiêu đề.
5. **Bảng 8 tr.32:** ô "Đất trên đất **0.90**" in dấu chấm thập phân (các ô khác dùng phẩy).
6. **7.3.8.5 tr.76:** giới hạn "**2,5x10⁶ N**" in dạng `2,5x106` (lỗi số mũ) — đọc là 2,5×10⁶ N.

## F. Đề nghị kiểm tra ngẫu nhiên (đợt sau)

Các mục **chưa số hóa** vì là **biểu đồ** trong bản in — khi dùng phải mở đúng hình:

1. **Hình 18** (tr.78): α theo Su (Tomlinson 1980) — cọc đóng vào sét.
2. **Hình 19** (tr.79): β theo OCR (Esrig & Kirby 1979).
3. **Hình 20** (tr.80): λ theo chiều sâu/loại cọc (Vijayvergiya & Focht 1972).
4. **Hình 21–26** (tr.81–84): Kδ theo φf, CF, δ/φf theo dạng cọc (Nordlund).
5. **Hình 27–29** (tr.85–86): αt, N'q, qL giới hạn (Nordlund/Meyerhof).
6. **Hình 30–31** (tr.88–89): quy tắc đường tối thiểu CPT + Ks/Kc.
7. **Bảng 21** (hệ số P hiệu chỉnh P–y nhóm cọc) — chưa phiên.

## G. Quy ước dùng cho skill

- Hỏi **φ** → tra đúng bảng theo **loại móng + phương pháp xác định sức kháng + mức kiểm chứng
  hiện trường**; nêu Bảng + trang + điều kiện giảm 20% (móng 1 cọc / cọc siêu nhỏ đất yếu).
- Hỏi **sức kháng cọc** → chọn nhóm: thử tĩnh / động / sóng / công thức động / tĩnh học (α, β, λ,
  Nordlund, SPT, CPT) và **dẫn đúng pt**; đơn vị MPa–mm–N.
- Hỏi **cọc khoan** → tách đất dính (85–89) / đất rời (90–95) / đá (96–100); nhắc bỏ 1500 mm
  đầu cọc và điều kiện Su < 0,024 MPa (Nc × 0,67).
- Hỏi **nhổ/nhóm** → 73–75, η 0,65→1,0; kiểm chọc thủng lớp yếu.
- Mọi câu trả lời có số: **công thức → thay số → kết quả → ĐẠT/KHÔNG ĐẠT**, kèm dòng "cần kỹ sư
  kiểm chứng trước khi đưa vào hồ sơ".
