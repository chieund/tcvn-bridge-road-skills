# Phần 12 — Cống bê tông cốt thép, Điều 10.4.2.4.3–10.4.2.7.1 (tr.48–52)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 12_Ket-cau-vui-va-ao-ham.pdf`. Link: `nguon-chuan.md`.
> Phạm vi file này: Điều 10.4.2.4.3 (cốt thép chịu uốn tối đa không có cốt đai, pt 32–35), 10.4.2.4.4 (cốt thép khống chế bề rộng vết nứt, pt 36–41, Bảng 17), 10.4.2.4.5 (lớp bê tông bảo vệ), 10.4.2.5 (sức kháng cắt không có cốt đai hướng tâm, pt 42–50), 10.4.2.6 (sức kháng cắt có cốt đai hướng tâm, pt 51–55), 10.4.2.7.1 (neo cốt đai chịu kéo hướng tâm, bắt đầu).
> Đợt trước: `phan-12-cong-btct.md` (Điều 10.1–10.4.2.4.2).
> Trạng thái kiểm chứng: pt (32)–(55), Bảng 17 soi ảnh tr.48–52. Văn xuôi tr.48–52 đã khớp ảnh.
> CHƯA khóa: Điều 10.4.2.7.1 phần sau và 10.4.2.7.2 trở đi (tr.52–…), 10.4.3 (phương pháp gián tiếp), Điều 11–14 (đến tr.83).

## A. Cốt thép chịu uốn tối đa không có cốt đai — Điều 10.4.2.4.3 (tr.48)

**Thép bên trong chịu kéo hướng tâm:**

`Asmax ≤ 0,111·rs·Frp·√(f'c)·(Rφ)·Frt / fy` (32)

- `rs` bán kính của thép phía trong (mm);
- `f'c` cường độ nén của bê tông (MPa);
- `fy` cường độ chảy quy định của cốt thép (MPa);
- `Rφ` = φr/φf, tỷ lệ của hệ số sức kháng kéo hướng tâm với hệ số kháng mô men quy định trong Điều 5.5;
- `Frp` = 1,0 trừ khi giá trị lớn hơn được minh chứng bằng số liệu thí nghiệm.

Trong đó `Frt` theo khẩu độ trong `Si`:
- với 300 mm ≤ Si ≤ 1830 mm: `Fn = 1 + 0,000328·(1830 − Si)` (ảnh ghi ký hiệu "Fn", xem mục E);
- với 1830 mm ≤ Si ≤ 3660 mm: `Frt = (3660 − Si)² / (16,77×10⁶) + 0,80`;
- với Si > 3660 mm: `Frt = 0,80`.

**Thép chịu nén:**

`Asmax ≤ [ (380,0·g'·φ·d) / (600 + fy) − 0,75·Nu ] / fy` (33)

`g' = f'c · [0,85 − 0,0073·(f'c − 28)]` (34)

`0,85·f'c ≥ g' ≥ 0,65·f'c` (35)

- `φ` hệ số sức kháng uốn lấy theo Điều 5.4.2 Phần 5.

## B. Cốt thép khống chế bề rộng vết nứt — Điều 10.4.2.4.4 (tr.49–50)

Hệ số bề rộng vết nứt `Fcr`:

- Nếu `Ns` là nén (lấy dương):

  `Fcr = [1,9×10⁻⁴·B1·φ / (d·As)] · [ (Ms + Ns·(d − h/2)) / (i·j) − 0,083·C1·h²·√f'c ]` (36)

- Nếu `Ns` là kéo (lấy âm):

  `Fcr = [1,9×10⁻⁴·B1·φ / (d·As)] · (1,1·Ms − 0,6·Ns·d − 0,083·C1·h²·√f'c)` (37)

Trong đó:
- `j = 0,74 + 0,1·(e/d)` ≤ 0,9 (38);
- `i = 1 / (1 − j·d/e)` (39);
- `e = Ms/Ns + d − h/2` (40);
- `B1 = [ (25,4·tb·S1) / (2n) ]^(1/3)` (41).

Ký hiệu:
- `Ms` mô men uốn ở trạng thái giới hạn sử dụng (N·mm/mm);
- `Ns` lực nén dọc trục ở TTGH sử dụng (N/mm);
- `d` cự ly từ mặt bị nén đến trọng tâm cốt thép kéo (mm);
- `h` chiều dày vách (mm);
- `f'c` cường độ nén quy định của bê tông (MPa);
- `C1` hệ số khống chế nứt cho các loại cốt thép, lấy theo **Bảng 17**;
- `As` diện tích cốt thép (mm²/mm);
- `tb` lớp bảo vệ cốt thép (mm);
- `S1` cự ly cốt thép tròn (mm);
- `n` = 1,0 khi cốt thép kéo có một lớp; = 2,0 khi cốt thép kéo gồm nhiều lớp;
- `φ` hệ số sức kháng uốn theo Điều 5.5.

**Bảng 17 — Hệ số khống chế bề rộng vết nứt C1** (đã soi ảnh tr.50)

| Loại | Cốt thép | C1 |
|---|---|---|
| 1 | Sợi trơn hoặc thanh trơn | 1,0 |
| 2 | Tấm lưới sợi trơn hàn với cự ly tối đa theo chiều dọc bằng 200 mm; lưới sợi có gờ hàn; hoặc sợi thép có gờ | 1,5 |
| 3 | Thanh có gờ hoặc thanh cốt thép bất kỳ có cốt đai vòng móc neo vào đó | 1,9 |

- Với cốt thép loại 2 trong Bảng 17 mà `tb²·Si/n > 50000`, hệ số bề rộng vết nứt `Fcr` cũng phải khảo sát bằng các hệ số `B1` và `C1` quy định cho loại 3, và dùng trị số `Fcr` lớn hơn.

## C. Lớp bê tông bảo vệ tối thiểu — Điều 10.4.2.4.5 (tr.50, chép từ text)

Áp dụng Điều 5.12.3 Phần 5 về lớp bê tông bảo vệ tối thiểu, trừ:
- chiều dày vách ống nhỏ hơn **63 mm**: lớp bảo vệ không được mỏng hơn **20 mm**;
- chiều dày vách ống không nhỏ hơn **63 mm**: lớp bảo vệ không mỏng hơn **26 mm**.

## D. Sức kháng cắt không có cốt đai hướng tâm — Điều 10.4.2.5 (tr.50–51)

- Kiểm soát sức kháng cắt ở mặt cắt nguy hiểm khi `Mn / (Vu·d) = 3,0`.
- Sức kháng cắt tính toán không có cốt đai hướng tâm:

  `Vr = φ·Vn` (42)

  `Vn = 5,23·d·Fvp·√f'c · (0,0175 + ρ) · [Fd·Fn / Fc]` (43)

  `ρ = As / d ≤ 0,02` (44)

- Với ống có hai lồng cốt thép hoặc một lồng cốt e-líp:

  `Fd = 0,8 + 41/d ≤ 1,3` (45)

- Với ống có đường kính vượt quá **915 mm** có một lồng cốt thép tròn đơn:

  `Fd = 0,8 + 41/d ≤ 1,4` (46)

- Nếu `Nu` là nén (lấy dấu dương):

  `Fn = 1 + Nu / (4200·h)` (47)

- Nếu `Nu` là kéo (lấy dấu âm):

  `Fn = 1 + Nu / (1050·h)` (48)

  `Fc = 1 ± d / (2r)` (49)

  Dấu trong pt (49) lấy dương khi mặt bên trong ống chịu kéo, âm khi mặt bên ngoài ống chịu kéo.

  `Mnu = Mu − Nu · [4(h − d) / 8]` (50)

Ký hiệu: `f'cmax` = **49 MPa**; `d` cự ly từ mặt chịu nén đến trọng tâm cốt thép chịu kéo (mm); `h` bề dày vách (mm); `φ` hệ số sức kháng cắt theo Điều 5.4.2 Phần 5; `r` bán kính đường tròn tim vách của ống bê tông (mm); `Nu` lực nén do tải trọng tính toán (N/mm); `Vu` lực cắt do tải trọng tính toán (N/mm); `Fvp` hệ số chế tạo và vật liệu theo Điều 10.4.2.3.

- Nếu sức kháng cắt tính toán ở đây không đủ, phải làm cốt đai hướng tâm theo Điều 10.4.2.6.

## E. Sức kháng cắt có cốt đai hướng tâm — Điều 10.4.2.6 (tr.51–52)

Cốt thép chịu kéo và thép cốt đai chịu cắt hướng tâm không được nhỏ hơn:

- Với kéo hướng tâm:

  `Avr = 1,1·sv·(Mu − 0,45·Nu·φr·d) / (fy·rs·φr·d)` (51)

  `Sv ≤ 0,75·φv·d` (52)

- Với cắt:

  `Avs = [1,1·sv·(Vu·Fc − Vc) / (fy·φr·d)] + Avr` (53)

  `Sv ≤ 0,75·φv·d` (54)

  `Vc = 4·Vr / (Mnu/(Vu·d) + 1) ≤ 0,166·φv·d·√f'c` (55)

Ký hiệu bổ sung:
- `Mu` mô men uốn do tải trọng tính toán (N·mm/mm);
- `Mnu` mô men tính toán tác dụng trên một đơn vị chiều rộng mặt cắt ngang để điều chỉnh các hiệu ứng của lực nén hoặc kéo (N·mm/mm);
- `Vc` sức kháng cắt của mặt cắt bê tông (N/mm);
- `fy` cường độ chảy theo quy định của cốt thép; trị số `fy` lấy số nhỏ hơn của cường độ chảy của cốt đai hoặc khả năng neo khai triển của nó (MPa);
- `sv` cự ly giữa các cốt đai (mm);
- `Vr` sức kháng cắt tính toán của mặt cắt ống không có cốt đai hướng tâm trên đơn vị chiều dài ống (N/mm);
- `Avr` diện tích cốt thép đai chịu kéo hướng tâm trên đơn vị chiều rộng mặt cắt của mỗi hàng cốt đai ở cự ly `sv` (mm²/mm);
- `Avs` diện tích cần thiết cho cốt thép đai (mm²/mm);
- `φv`, `φr` hệ số kháng cắt và kháng kéo hướng tâm theo Điều 5.5;
- `Fc` hệ số độ cong xác định theo pt (49).

## F. Neo cốt thép đai — Điều 10.4.2.7.1 (tr.52, chép từ text)

Khi bố trí cốt đai chịu kéo hướng tâm, phải neo các cốt đai vòng quanh từng đường chu vi của lồng cốt thép bên trong để khai triển sức kháng của cốt đai, và cũng phải neo chúng xung quanh lồng ngoài, hoặc được chôn vào vùng chịu nén một đoạn đủ dài để phát huy sức kháng cần thiết của cốt đai.

## G. Lỗi in và điểm cần lưu ý

- **Pt (32) (tr.48):** ảnh ghi `Fn = 1 + 0,000328(1830 − Si)` trong nhánh 300–1830 mm, trong khi `Frt` là ký hiệu của cùng pt. ⚠ Có thể là lỗi ký hiệu (Frt), chưa đối chiếu nguồn khác. Ghi theo ảnh.
- **Pt (43) (tr.50):** ảnh có `Fc` ở mẫu số và `FdFn` ở tử số trong ngoặc. Ghi theo ảnh.
- **Pt (51)–(53):** ký hiệu `φr` và `φv` trong công thức khớp với danh mục biến, ghi theo ảnh.
- **Điều 10.4.2.5 (tr.50):** `Mn/(Vud) = 3,0` ghi theo bản in (ảnh ghi "Mn / (Vud) = 3,0").
- **Điều 10.4.2.4.5 (tr.50):** văn xuôi chép từ text trích, đã khớp ảnh tr.50.

## H. Chưa khóa (đợt sau)

- Điều 10.4.2.7.1 phần sau, 10.4.2.7.2 trở đi (tr.52–…), Điều 10.4.3 (gián tiếp), Điều 10.4.4 và sau (tr.52–…), Điều 11–14 (đến tr.83).
