# Phần 6 — Kết cấu thép, đợt 11 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 11 khóa: Điều 9.6 (ống thép nhồi bê tông liên hợp CFST, tr.92–94; pt 65–73).
> Đợt 1–10: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-10.md`.
> CHƯA khóa: Điều 10 (mặt chữ I chịu uốn, tr.95 trở đi), Điều 6.1 (mỏi, tr.36–59), Điều 11–14. Hình 1 (tr.95) chỉ có mô tả.
> Đã soi ảnh: tr.92, 93, 94 (pt 65–73), tr.95 (Hình 1 và đầu Điều 10).

## A. Tổng quát và giới hạn cấu tạo — Điều 9.6.1–9.6.2 (tr.92)

A.1 Tổng quát (9.6.1): áp dụng cùng Điều 12.2.3.3 để thiết kế ống thép nhồi bê tông liên hợp (CFST), có hoặc không bố trí cốt thép trong lòng ống, chịu nén dọc trục hoặc nén uốn kết hợp. CFST **không nên** dùng cho kết cấu chịu uốn thuần túy.

A.2 Nhiều thép hình trong cùng mặt cắt cột liên hợp phải liên kết với nhau bằng dải giằng và bản giằng để phòng oằn mất ổn định các thép hình riêng lẻ trước khi bê tông đông cứng.

A.3 Giới hạn cấu tạo ống thép (9.6.2, tr.92):
- Chỉ dùng ống thép tròn.
- Ống tròn tạo bằng thép bản cuộn có đường nối hàn theo đường xoắn ốc, ống tạo bằng thép bản thẳng uốn tròn nối bằng đường hàn thẳng, hoặc ống thép không mối nối.
- Ống tròn có đường nối hàn thẳng được dùng làm CFST cho mọi ứng dụng với đường kính ngoài **610 mm hoặc nhỏ hơn**. Ống tròn có đường hàn nối thẳng với đường kính ngoài **lớn hơn 610 mm** chỉ dùng khi bê tông nhồi là loại có phụ gia giảm co ngót, đạt mức co ngót tối đa **0,04 %** ở tuổi 28 ngày, thí nghiệm theo ASTM C157.
- Chiều dày thành ống thỏa pt (65):

  `D / t ≤ 0,15 · E / Fyst` (pt 65)

  Trong đó: D: đường kính ngoài ống thép (mm). E: mô đun đàn hồi của ống thép (MPa). Fyst: cường độ chảy tối thiểu quy định của thép ống (MPa). t: chiều dày thành ống thép (mm).

- Cường độ chịu nén tối thiểu của bê tông ở tuổi 28 ngày phải lớn hơn **21 MPa** và **0,075·Fyst**.

## B. Sức kháng nén — Điều 9.6.3 (tr.92–93)

B.1 Tổng quát (9.6.3.1, tr.92): tải trọng nén dọc trục Pu và mô men uốn Mu tính theo tải trọng tính toán bằng phương pháp giải tích đàn hồi phải thỏa quan hệ tương tác P–M dựa trên ổn định lực nén tính toán. Đường cong sức kháng tính toán tương tác được xây dựng bằng cách áp dụng hệ số sức kháng φc của cấu kiện liên hợp CFST chịu nén uốn kết hợp theo Điều 5.4.2, cho đường cong tương tác P–M dựa trên ổn định chịu nén danh định theo Điều 9.6.3.4.

B.2 Sức kháng nén dọc trục (9.6.3.2, tr.93):

`Pr = φc · Pn` (pt 66)

- φc: hệ số sức kháng nén uốn kết hợp của cột liên hợp CFST theo Điều 5.4.2.
- Pn: sức kháng chịu nén danh định (MPa). Bản in ghi đơn vị MPa, thường là N. Xem mục D.

Sức kháng nén danh định của cột CFST chịu nén dọc trục theo pt 67–72:
- Nếu `Pe > 0,44·P0`: `Pn = 0,658·P0` (pt 67). Bản in không hiện số mũ. Xem mục D.
- Nếu `Pe ≤ 0,658·P0`: `Pn = 0,877·P0` (pt 68). Điều kiện trong bản in ghi 0,658·P0. Xem mục D.

Trong đó:

`P0 = 0,95·f'c·Ac + Fyst·Ast + Fyb·Asb` (pt 69, bản in có ký tự "A" thừa ở cuối)

`Pe = π²·EIeff / (K·ℓ)²` (pt 70)

`EIeff = Est·Ist + Esi·Isi + C'·Ec·Ic` (pt 71)

`C' = 0,15 + P/P0 + (Ast + Asb) / (Ast + Asb + Ac) ≤ 0,9` (pt 72)

Ký hiệu:
- Ast: diện tích mặt cắt ngang ống thép (mm²).
- Asb: tổng diện tích mặt cắt ngang các cốt thép bố trí trong lòng ống (mm²).
- Ac: diện tích mặt cắt thực (trừ hao) của bê tông (mm²).
- Ec: mô đun đàn hồi của bê tông (MPa).
- E: mô đun đàn hồi của ống thép và cốt thép (MPa).
- EIeff: độ cứng liên hợp có hiệu của ống thép nhồi bê tông CFST (N·mm²).
- Fyst: giới hạn chảy tối thiểu quy định của ống thép (MPa).
- Fyb: giới hạn chảy tối thiểu quy định của cốt thép (MPa).
- f'c: cường độ chịu nén của bê tông ở tuổi 28 ngày (MPa).
- Ic: mô men quán tính của mặt cắt bê tông không nứt quanh trục trung hòa (mm⁴).
- Ist: mô men quán tính của mặt cắt ống thép quanh trục trung hòa (mm⁴).
- Isi: mô men quán tính của mặt cắt cốt thép quanh trục trung hòa (mm⁴).
- K: hệ số chiều dài có hiệu theo Điều 6.2.5 Phần 4.
- ℓ: chiều dài không có giằng của cột (mm).
- P: tĩnh tải dọc trục không nhân hệ số (N).
- Pe: sức kháng tới hạn ổn định đàn hồi cho ổn định chịu uốn (N).
- Pn: sức kháng chịu nén danh định (N).
- P0: sức kháng chịu nén của cột không xét đến ổn định (N).

Lưu ý: Pe trong mục này dùng pt 70 có EIeff, khác với pt 25 (Điều 9.4.1.2) dùng Ag.

B.3 Sức kháng nén uốn danh định (9.6.3.3, tr.93): Mn của ống thép nhồi bê tông là hàm số của Pn, xác định theo Điều 12.2.3.3.

B.4 Đường cong tương tác dựa trên ổn định nén danh định (9.6.3.4, tr.94). Đã soi ảnh tr.94–95 (Hình 1).

Đường cong tương tác P–M của CFST được dựng bằng cách nối các điểm A', A'', D và B (Hình 1):
- **Điểm A:** giá trị P0, xác định theo Điều 9.6.3.2 (trục Pn/P0 = 1,0 khi Mn = 0).
- **Điểm A':** sức kháng nén dọc trục không có mô men, Pn, theo Điều 9.6.3.2.
- **Điểm A'':** giao điểm của đường cong tương tác theo vật liệu (Điều 12.2.3.3) với đường nằm ngang đi qua điểm A'.
- **Điểm B:** giá trị sức kháng mô men đàn hồi liên hợp không có lực dọc trục, M0, theo Điều 12.2.3.3.
- **Điểm C:** giá trị lực dọc trục PC trên đường cong tương tác theo vật liệu (Điều 12.2.3.3), tương ứng với sức kháng mô men đàn hồi không có lực dọc trục M0 (điểm B).
- **Điểm D:** nằm trên đường cong tương tác vật liệu theo Điều 12.2.3.3, có giá trị lực dọc trục PD xác định theo pt (73):

  `PD = 0,5 · PC · (Pn / P0)` (pt 73)

  Trong đó Pn xác định theo Điều 9.6.3.2.

Hình 1 (tr.95): đường cong tương tác dựa trên giá trị ổn định danh định (nét liền, A' → A'' → D → B) và đường cong tương tác theo vật liệu (nét đứt, từ A qua C đến B). Trục tung Pn/P0 từ 0,0 đến 1,2, trục hoành Mn/M0 từ 0,0 đến 1,5. Các điểm trên hình khớp với mô tả A, A', A'', B, C, D ở trên.

## C. Lỗi in và điểm cần lưu ý

- **Pt (67)–(68) (tr.93, đã soi ảnh):** điều kiện của pt (68) ghi "Pe ≤ 0,658·P0". Điều kiện này khác với pt (67) (Pe > 0,44·P0). Có thể là lỗi in, lẽ ra là 0,44·P0 như ở Điều 9.4.1.1 (pt 23–24). Chưa sửa. Cần soi và đối chiếu với nguồn trước khi dùng.
- **Pt (67) (tr.93):** bản in ghi `Pn = 0,658·P0` không có số mũ. Điều 9.4.1.1 (pt 23) có số mũ `0,658^(P0/Pe)`. Có thể thiếu số mũ trong bản in. Chưa sửa.
- **Pt (69) (tr.93):** có ký tự "A" thừa ở cuối công thức. Ghi nguyên văn.
- **Điều 9.6.3.2 (tr.93):** "Pn = Sức kháng chịu nén danh định (MPa)". Pn là lực, đơn vị phải là N. Ghi nguyên văn.
- **Hình 1 (tr.95):** chú thích ghi "Điều 6.12.2.3.3", còn văn bản ghi "Điều 12.2.3.3". Có thể là lỗi in tham chiếu. Ghi nhận.
- **Điều 9.6.3.4 (tr.94):** ký hiệu của điểm A'' và A' được ghi bằng dấu nháy trong bản in. Hình 1 khớp với mô tả.

## D. Chưa khóa (đợt sau)

- Điều 10 (mặt chữ I chịu uốn, tr.95 trở đi): 10.1 tổng quát, 10.1.1 mặt cắt liên hợp, 10.2 giới hạn tỷ lệ, 10.3 chế tạo lắp ráp, 10.4 TTGH sử dụng, 10.5 mỏi và nứt gãy, 10.6 TTGH cường độ. Các mục sau 10.6 chưa đọc.
- Điều 6.1 (mỏi, tr.36–59).
- Điều 11–14.
