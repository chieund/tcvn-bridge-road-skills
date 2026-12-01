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
> **CHƯA khóa:** Phụ lục A (động đất), Phụ lục C (RMR), Điều 9 cọc siêu nhỏ, 7.2.3 lún nhóm cọc pt 52–53.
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
  φ theo Bảng 12?? — bản in ghi "Bảng 12" (xem mục H; thực chất là **Bảng 10**). Thử theo ASTM D1143.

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

## G. Phụ lục B (tham khảo) — cọc khoan trong đá và IGM (tr.140–148)

> Phụ lục **tham khảo**, không bắt buộc. Đã soi ảnh 2026-12-01.

### G.1 Ma sát thành và sức kháng mũi trong IGM (B1, tr.140–142)

| Hạng mục | Công thức | pt |
|---|---|---|
| Ma sát thành đơn vị | `fSN = α·ϕ·qu`; `α` theo Hình B1 (φrc = 30°, 115 < Em/qu < 500, wt = 25 mm) | (B1) |
| Hiệu chỉnh góc ma sát mặt tiếp giáp | `α = α_biểu đồ · tan φrc / tan 30°` | — |
| Áp lực bê tông lỏng | `σn = 0,65·γc·g·zi* × 10⁻⁹`; dùng khi độ sụt **≥ 17,5 cm**, tốc độ đổ **≥ 1,2 m/giờ**; `zi*` lớn nhất **1,2 m** | (B2) |
| Loại I, tương quan SPT (như bản in) | `qu (MPa) = 1,66·N`; `fSN (MPa) = 0,52·N`; `qBN (MPa) = 6,35·N` — ⚠ nghi sai đơn vị (mục H) | (B3)–(B5) |
| Sức kháng mũi, IGM loại II–III | `qBN = 3·qu·Ksp·d` | (B6) |
| | `Ksp = (3 + sv/B) / [10·√(1 + 300·td/sv)]` | (B7) |
| | `d = 1 + 0,4·Ds/B ≤ 3,4` | (B8) |

- `ϕ` = hệ số khe nối (không phải hệ số sức kháng), lấy như `αE` của **Bảng 22**. Không dùng khi **RQD < 20%**: phải thử tải.
- Hệ số sức kháng: **0,60** cho (B1) (Allen 2005); **0,70** cho (B4)–(B5) (Abu-Hejleh 2003). Bản in dùng dấu chấm "0.60", "0.70".
- Phân loại: **Loại I** N < 100; **Loại II** N > 100 và qu < 4,7 MPa; **Loại III** 4,7 < qu < 23,9 MPa.
- (B6): khe nứt cách nhau **≥ 30 cm**, độ mở **≤ 6 mm**.

### G.2 Lún cọc khoan ngàm trong đá rắn chắc — Kulhawy và Carter (B2, tr.143–146)

Đường tải–lún hai đoạn (Hình B2): đàn hồi tuyến tính, rồi trượt hoàn toàn. Chỉ trường hợp "ngập toàn phần" (mũi tiếp xúc đá).
`σb = 4·Qc/(π·B²)`.

| Đoạn | Công thức | pt |
|---|---|---|
| Đàn hồi | `wc = (2·Qc/(Gr·B)) · [1 + (4/(1−νb))·(1/(π·λ·ξ))·(2L/B)·(tanh(µL)/(µL))] / [(4/(1−µb))·(1/ξ) + (2π/ζ)·(2L/B)·(tanh(µL)/(µL))]` (bản in) | (B9) |
| | `(µL)² = (2/(ζ·L))·(2L/B)²` (bản in) | (B10) |
| | `ζ = ln[5·(1 − νr)·L/B]`; `λ = Ec/Gr`; `Gr = Er/[2(1+νr)]`; `ξ = Gr/Gb`; `Gb = Eb/[2(1+νb)]` | (B11)–(B15) |
| | `Qb/Qc = [(4/(1−νb))·(1/ξ)·(1/cosh(µD))] / [(4/(1−νb))·(1/ξ)·(2D/B)·(tanh(µD)/(µD))]` (như bản in, mẫu số là một tích) | (B16) |
| Trượt hoàn toàn | `wc = F3·(Qc/(π·Er·B)) − F4·B` | (B17) |
| | `F3 = a1·(λ1·B·C3 − λ2·B·C4) − 4·a3` | (B18) |
| | `F4 = [1 − a1·((λ1 − λ2)/(D4 − D3))·B]·a2·(c/Er)` | (B19) |
| | `C3,4 = D3,4/(D4 − D3)` | (B20) |
| | `D3,4 = [π·(1 − νb²)·(Er/Eb) + 4·a3 + a1·λ2,1·B]·exp[λ2,1·D]` | (B21) |
| | `λ1,2 = [−β ± (β² + 4α)^(1/2)] / (2α)` | (B22) |
| | `α = a1·(Ec/Er)·(B²/4)`; `β = a3·(Ec/Er)·B` | (B23), (B24) |
| | `a1 = (1 + νr)·ζ + a2` | (B25) |
| | `a2 = [(1 − νc)·(Er/Ec) + (1 + νr)]·[1/(2·tan φ·tan ψ)]` | (B26) |
| | `a3 = (νc/(2·tan ψ))·(Er/Ec)` | (B27) |
| Tải xuống mũi | `Qb/Qc = P3 + P4·(π·B²·c/Qc)` | (B28) |
| | `P3 = a1·(λ1 − λ2)·B·exp[(λ1 + λ2)·D] / (D4 − D3)` | (B29) |
| | `P4 = a2·(exp[λ2·D] − exp[λ1·D]) / (D4 − D3)` | (B30) |
| Thông số Mohr–Coulomb khi thiếu thí nghiệm | `c/pa = 0,1·(qu/pa)^(2/3)`; `tan φ·tan ψ = 0,001·(qu/pa)^(2/3)` | (B31), (B32) |

- Điểm giao `(Qc1, wc1)`: cân bằng (B9) với (B17). `ψ` = góc nở phình. Mô đun khối đá coi là không đổi theo chiều sâu.

### G.3 Lún cọc khoan trong IGM — O'Neill (B3, tr.146–148)

| Bước | Công thức | pt |
|---|---|---|
| Độ cứng tính đổi | `(AE)cọc khoan = Ec·(Ac + n·As)`, `n = Es/Ec` | (B33) |
| Đặc trưng hình học | `Ω = 1,14·√(D/B) − 0,05·[√(D/B) − 1]·log10(Ec/Em) − 0,44` | (B34) |
| | `Γ = 0,37·√(D/B) − 0,15·[√(D/B) − 1]·log10(Ec/Em) + 0,13` | (B35) |
| Lún đàn hồi | `Hf = Em·Ω·wc / (π·D·Γ·faa)` | (B36) |
| Lún không đàn hồi | `kf = n + (Hf − n)·(1 − n) / (Hf − 2n + 1) ≤ 1` | (B37) |
| Áp lực mũi | `qb = 0,0134·Em·[(D/B)/(D/B + 1)]·{200·wc·[√(D/B) − Ω]·(1 + D/B) / (π·D·Γ)}^0,67` | (B38) |
| Tải đầu đoạn ngàm, `Hf < n` | `Qc = π·B·L·Hf·faa + qb·π·B²/4` | (B39) |
| Tải đầu đoạn ngàm, `Hf > n` | `Qc = π·B·L·Kf·faa + qb·π·B²/4` | (B40) |

- `n`: thành nhẵn theo Hình B3; thành nhám `n = σn/qu`. Mặt tiếp giáp giả thiết dẻo.
- Dự đoán đúng tới lún **5 cm** cho cọc đường kính tới **1,8 m**. `qb` không vượt `qBN` của B1.
- Bản in **không định nghĩa `faa`** (mục H).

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
