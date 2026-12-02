# Phần 10 — Cọc (TCVN 11823-10:2017): tách từ phan-10-nen-mong.md

> Cọc đóng, nhóm cọc, cọc khoan nhồi, Phụ lục B (IGM). Lỗi in và quy ước chung: xem `phan-10-nen-mong.md`.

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

## C2. Phân tích khả năng đóng cọc — Điều 7.8, pt (76)–(81) (tr.96–97)

Tiêu chuẩn thi công cọc đóng cần gồm phân tích khả năng đóng cọc. Dùng phân tích phương trình
sóng: ứng suất đóng cọc **σdr** tại bất kỳ vị trí nào trong cọc phải **thấp hơn** các giới hạn sau
(φda = hệ số sức kháng theo **Bảng 9**):

- Cọc thép, nén và kéo: **σdr = 0,9·φda·fy**   (76) — fy = cường độ chảy của thép (MPa).
- Cọc bê tông (tr.97):
  - nén: **σdr = φda·0,85·f'c**   (77)
  - kéo, chỉ xét cốt thép: **σdr = 0,7·φda·fy**   (78)
  f'c = cường độ chịu nén không kiềm chế của bê tông (MPa); fy = cường độ chảy của cốt thép (MPa).
- Cọc bê tông dự ứng lực, môi trường bình thường:
  - nén: **σdr = φda·(0,85·f'c − fpe)**   (79)
  - kéo: **σdr = φda·(0,25·√f'c + fpe)**   (80)
  fpe = ứng suất dự ứng lực có hiệu trong bê tông (MPa).
- Cọc bê tông dự ứng lực, môi trường ăn mòn lớn, kéo: **σdr = φda·fpe**   (81)

Phân tích khả năng đóng cọc dựa trên sức kháng đóng cọc tối đa cần thiết để: đạt độ ngập sâu tối
thiểu (Điều 7.6); vượt qua sức kháng của phần đất không được tính vào sức kháng dọc trục/ngang
trong tuổi thọ thiết kế (ví dụ phần bị xói, phần chịu lực kéo xuống); đạt sức kháng danh định yêu cầu.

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

### D.5 Sức kháng nhổ cọc khoan — 8.3.7, pt (101)–(102), tr.114

- **8.3.7.1:** cọc khoan chịu nhổ phải kiểm khả năng chịu nhổ, khả năng chịu kéo của kết cấu cọc
  và liên kết với các bộ phận nối với cọc.
- **8.3.7.2 Cọc đơn:** cọc thành thẳng — sức kháng nhổ tính như sức kháng thành bên của cọc chịu
  nén (Điều 8.3.3). Cọc mở rộng đáy: **bỏ qua** ma sát thân cọc phía trên phần mở rộng hình chuông;
  phần chuông xét như một neo:
  **RR = φ·Rn = φup·Rsbell**   (101)
  **Rsbell = qsbell·Au**   (102)
  với **qsbell = Nu·Su** (MPa); **Au = π·(Dp² − Dp)/4** (mm²) ⚠.
  - Nu = hệ số dính chịu nhổ; Dp = đường kính phần mở rộng hình chuông (mm); Db = chiều sâu ngàm
    cọc trong lớp đất móng (mm); D = đường kính cọc (mm); Su = sức kháng cắt không thoát nước trung
    bình trong phạm vi **2Dp** phía trên chân cọc (MPa); φup = hệ số sức kháng "quy định trong Bảng 12"
    (bản in; cùng sai lệch Bảng 12/Bảng 10 như D.1).
  - Đất phía trên lớp đất móng là đất trương nở: Su lấy trung bình trong phạm vi **nhỏ hơn** của
    **2,0Dp** và **2,0Db**.
  - **Nu** nội suy tuyến tính từ **0,0 khi Db/Dp = 0,75** tới **8,0 khi Db/Dp = 2,5**; Db là chiều sâu
    phía dưới đỉnh lớp đất móng; đỉnh lớp đất móng lấy tại đáy vùng đất có độ ẩm thay đổi theo mùa.
  - ⚠ Bản in (tr.114) ghi `Au = π(Dp² − Dp)/4` — vế trừ thiếu bình phương và sai ký hiệu (mm² trừ
    mm). Diện tích vành chuông hợp lý là **Au = π·(Dp² − D²)/4** (D = đường kính thân cọc, có trong
    danh sách ký hiệu nhưng không xuất hiện ở công thức nào khác). Dùng dạng hiểu này.
- **8.3.7.3 Nhóm cọc khoan:** theo Điều 7.3.11 (mục C).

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

