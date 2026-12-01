# Phần 6 — Phụ lục D: tính toán cơ bản cho cấu kiện chịu uốn (TCVN 11823-6:2017, tr.237–244)

> Số liệu chép từ **ảnh trang** bản in (render 140 dpi, bảng D1 và D2 render 260 dpi). Trang in = trang PDF + 1 (PDF index 236 = trang in 238).
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Phụ lục D là **quy định** (normative).
> Các công thức đọc từ ảnh, chưa đối chiếu lại bằng phép tính mẫu. Dấu "⚠" đánh dấu chỗ cần soi lại.

## D1. Mô men dẻo (tr.237–238)

- Mô men dẻo `Mp` là mô men do lực dẻo quay quanh trục trung hòa dẻo.
- Phần thép: lực dẻo tính với cường độ chảy của cánh, bụng, cốt thép tương ứng.
- Phần bê tông chịu nén: khối ứng suất chữ nhật `0,85·f'c`. Bỏ qua bê tông chịu kéo.
- Vị trí trục trung hòa dẻo (PNA) xác định theo điều kiện cân bằng lực dọc.
- Mặt cắt liên hợp vùng mô men dương: tính lực thành phần để xác định PNA đi qua bản bụng, cánh trên hay bản bê tông, rồi tính `Mp` theo **Bảng D1**.
- Mặt cắt liên hợp vùng mô men âm: tương tự, theo **Bảng D2**.
- Lực dọc trong cốt thép dọc có thể bỏ qua (xét thiên về an toàn): đặt `Prb = 0` và `Prt = 0` trong các pt của Bảng D1.
- Mặt cắt không liên hợp: bỏ các số hạng liên quan bản bê tông và cốt thép dọc trong Bảng D1 và D2.
- Quy ước: `d` là khoảng cách từ lực thành phần đến PNA. Các lực thành phần đặt tại (a) giữa chiều dày cánh và bản bê tông, (b) tim giữa chiều cao bụng, (c) tim cốt thép. Mọi lực, kích thước và khoảng cách lấy dấu dương. Kiểm toán theo thứ tự trường hợp trong bảng.

### Ký hiệu lực thành phần (dưới bảng D1 và D2, tr.238–239)

- `Pn = Fyrt · Art`: lực cốt thép dọc chịu kéo (dùng trong Bảng D1 tương ứng Prt).
- `Ps = 0,85 · f'c · bs · ts`: lực bản bê tông.
- `Prb = Fyrb · Arb`: lực cốt thép dọc phía dưới.
- `Pc = Fyc · bc · tc`: lực cánh chịu nén.
- `Pw = Fyw · D · tw`: lực bản bụng.
- `Pt = Fyt · bt · tt`: lực cánh chịu kéo.

### Bảng D1 — Tính `Ȳ` và `Mp` cho mặt cắt chịu uốn dương (tr.238)

| TH | Vị trí PNA | Điều kiện | `Ȳ` | `Mp` |
|---|---|---|---|---|
| I | Trên bản bụng | `Pt + Pw ≥ Pc + Prb + Prt` | `Ȳ = (D/2)·[(Pt − Pc − Ps − Prt − Prb)/Pw + 1]` | `Mp = (Pw/2D)·[Ȳ² + (D − Ȳ)²] + [Ps·ds + Prt·drt + Prb·drb + Pc·dc + Pt·dt]` |
| II | Ở bản cánh trên | `Pt + Pw + Pc ≥ Ps + Prb + Prt` | `Ȳ = (tc/2)·[(Pw + Pt − Ps − Prt − Prb)/Pc + 1]` | `Mp = (Pc/2tc)·[Ȳ² + (tc − Ȳ)²] + [Ps·ds + Prt·drt + Prb·drb + Pw·dw + Pt·dt]` |
| III | Bản bê tông, dưới `Prb` | `Pt + Pw + Pc ≥ (Crb/ts)·Ps + Prb + Prt` | `Ȳ = ts·[(Pc + Pw + Pt − Prt − Prb)/Ps]` | `Mp = (Ȳ²·Ps/2ts) + [Prt·drt + Prb·drb + Pc·dc + Pw·dw + Pt·dt]` |
| IV | Bản bê tông, tại `Prb` | `Pt + Pw + Pc + Prb ≥ (Crb/ts)·Ps + Prt` | `Ȳ = crb` | `Mp = (Ȳ²·Ps/2ts) + [Prt·drt + Pc·dc + Pw·dw + Pt·dt]` |
| V | Bản bê tông, trên `Prb` dưới `Prt` | `Pt + Pw + Pc + Prb ≥ (Crt/ts)·Ps + Prt` | `Ȳ = ts·[(Prb + Pc + Pw + Pt − Prt)/Ps]` | `Mp = (Ȳ²·Ps/2ts) + [Prt·drt + Prb·drb + Pc·dc + Pw·dw + Pt·dt]` |
| VI | Bản bê tông, tại `Prt` | `Pt + Pw + Pc + Prb + Prt ≥ (Crt/ts)·Ps` | `Ȳ = Crt` | `Mp = (Ȳ²·Ps/2ts) + [Prb·drb + Pc·dc + Pw·dw + Pt·dt]` |
| VII | Bản bê tông, trên `Prt` | `Pt + Pw + Pc + Prb + Prt < (Crt/ts)·Ps` | `Ȳ = ts·[(Prb + Pc + Pw + Pt + Prt)/Ps]` | `Mp = (Ȳ²·Ps/2ts) + [Prt·drt + Prb·drb + Pc·dc + Pw·dw + Pt·dt]` |

- Hình minh họa tr.238: mặt cắt liên hợp với `bs`, `ts`, `bc`, `tc`, `D`, `tw`, `bt`, `tt`, `Art`, `Arb`; sơ đồ trường hợp I (PNA trên bản bụng) và II (PNA trên cánh trên).
- ⚠ Trường hợp III–VII: các ký hiệu `Crb`, `Crt`, `crb` lấy theo hình minh họa (khoảng cách từ mép bản bê tông đến cốt thép), chưa đối chiếu với định nghĩa trong điều khoản.
- ⚠ Trường hợp VII: điều kiện có `Prt` trong vế trái và `+ Prt` trong `Ȳ`. Ghi nguyên văn từ ảnh.

### Bảng D2 — Tính `Ȳ` và `Mp` cho mặt cắt chịu uốn âm (tr.239)

| TH | Vị trí PNA | Điều kiện | `Ȳ` | `Mp` |
|---|---|---|---|---|
| I | Ở bản bụng | `Pt + Pw ≥ Pc + Prb + Prt` | `Ȳ = (D/2)·[(Pc − Pt − Prt − Prb)/Pw + 1]` | `Mp = (Pw/2D)·[Ȳ² + (D − Ȳ)²] + [Prt·drt + Prb·drb + Pc·dc + Pt·dt]` |
| II | Ở bản cánh trên | `Pc + Pw + Pt ≥ Prb + Prt` | `Ȳ = (tt/2)·[(Pw + Pc − Prt − Prb)/Pt + 1]` | `Mp = (Pt/2tt)·[Ȳ² + (tt − Ȳ)²] + [Prt·drt + Prb·drb + Pw·dw + Pc·dc]` |

- Bảng D2 không có mục tương ứng Bảng D1 trường hợp III–VII. Chỉ có 2 trường hợp.
- Hình minh họa tr.239: cánh chịu nén là cánh dưới, bản bê tông nằm trên mặt cắt thép.

## D2. Mô men dẻo / mô men chảy (tr.239–240)

### D2.1 Mặt cắt không liên hợp
- `My` của mặt cắt không liên hợp lấy giá trị nhỏ hơn của:
  - mô men gây chảy cánh chịu nén đến `Myc` (giới hạn chảy danh định sơ cấp);
  - mô men gây chảy cánh chịu kéo đến `Myt`.
- Ở trạng thái giới hạn cường độ. Không xét uốn ngang cánh của mọi loại mặt cắt và chảy bản bụng ở mặt cắt lai.

### D2.2 Mặt cắt liên hợp trong vùng mô men dương
- `My` lấy bằng tổng mô men tác dụng vào mặt cắt ở từng giai đoạn: mặt cắt thép chưa liên hợp, mặt cắt liên hợp tức thời, mặt cắt liên hợp dài hạn, để gây ứng suất chảy danh định sơ cấp ở một trong hai cánh ở TTGH cường độ.
- Mô tả bằng biểu thức:
  - `MD1` = mô men do tĩnh tải thường xuyên tính trước khi bản bê tông đông cứng hoặc trước khi làm việc liên hợp. Tác dụng vào mặt cắt thép.
  - `MD2` = mô men do tải trọng tính toán của phần tĩnh tải còn lại. Tác dụng vào mặt cắt liên hợp dài hạn.
  - `MAD` = mô men tác dụng thêm, tác dụng vào mặt cắt liên hợp tức thời, gây ứng suất chảy danh định trong từng cánh.
  - Mô men chảy là tổng `MD1 + MD2 + MAD`.
- Tìm `MAD` từ pt (D1):

  `Fyf = MD1/SNC + MD2/SLT + MAD/SST` (D1)

  Trong đó:
  - `SNC` = mô đun mặt cắt không liên hợp (mm³);
  - `SST` = mô đun mặt cắt liên hợp tức thời (mm³);
  - `SLT` = mô đun mặt cắt liên hợp dài hạn (mm³).
  - `MD1`, `MD2`, `MAD` = mô men tải trọng tính toán tác dụng lên mặt cắt theo giai đoạn tương ứng (N·mm).

- Sau đó tính:

  `My = MD1 + MD2 + MAD` (D2)

- `My` phải lấy giá trị nhỏ hơn các giá trị tính cho cánh chịu nén (`Myc`) hoặc cánh chịu kéo (`Myt`).

### D2.3 Mặt cắt liên hợp trong vùng mô men âm
- Tương tự D2.2, chỉ khác: mặt cắt liên hợp cho giai đoạn tức thời và dài hạn chỉ có mặt cắt thép và cốt thép dọc trong phạm vi chiều rộng bản có hiệu. Vì vậy `SST = SLT`.
- `Myt` lấy theo cánh chịu kéo hoặc cốt thép dọc, tùy thành phần nào đạt tới giới hạn chảy trước.

### D2.4 Mặt cắt bản cánh có tấm ốp ngoài
- `Myc` hoặc `Myt` lấy theo giá trị nhỏ nhất của mô men chảy sơ cấp danh định theo ứng suất trong từng bản cánh xem xét, hoặc bất kỳ một tấm ốp vào bản cánh nào đạt tới giới hạn chảy trước.
- Không xét uốn ngang cánh và chảy bản bụng ở mặt cắt lai.

## D3. Chiều cao bản bụng trong vùng chịu nén (tr.240–241)

### D3.1 Trong phạm vi đàn hồi (`Dc`)
- Với mặt cắt liên hợp vùng mô men dương: `Dc` là chiều cao bản bụng mà trên đó tổng đại số ứng suất trong thép mặt cắt liên hợp tức thời và liên hợp dài hạn do tĩnh tải và hoạt tải kể cả xung kích là nén.
- Thay cho tính `Dc` ở mặt cắt mô men dương, dùng pt từ biểu đồ ứng suất (Hình D3.1-1):

  `Dc = [(−fc) / (|fc| + ft)] · d − tfc ≥ 0` (D3)

  Trong đó:
  - `d` = chiều cao mặt cắt thép (mm);
  - `fc` = tổng ứng suất cánh chịu nén do các loại tải trọng: DC1 (tĩnh tải mặt cắt không liên hợp), DC2 (tĩnh tải mặt cắt liên hợp dài hạn), DW (tĩnh tải lớp phủ mặt cầu), LL+IM (tác dụng trên mặt cắt tương ứng). `fc` lấy dấu âm khi ở vùng chịu nén. Ứng suất uốn ngang cánh không xét trong tính toán này (MPa);
  - `ft` = tổng ứng suất trong cánh chịu kéo do các tải trọng khác nhau (MPa). Ứng suất uốn ngang cánh không xét (MPa);
  - `tfc` = chiều dày cánh chịu nén (mm).
- Mặt cắt liên hợp vùng mô men âm: `Dc` tính với mặt cắt bao gồm phần đầm thép cộng với cốt thép dọc, trừ trường hợp sau. Ở TTGH sử dụng, bản bê tông được coi là có hiệu chịu kéo để tính ứng suất uốn của mặt cắt liên hợp do tổ hợp tải trọng sử dụng II. Khi đó `Dc` tính theo pt (D3).

### D3.2 Ở trạng thái mô men dẻo (`Dcp`)
- Vùng mô men âm, khi trục trung hòa dẻo đi qua bản bụng, `Dcp` tính như sau theo Bảng D2:

  `Dcp = (D/2)·[(Fyt·At − Fyc·Ac − 0,85·f'c·As − Fyrs·Ars)/(Fyw·Aw) + 1]` (D4)

  Ghi chú: pt (D4) trong ảnh tr.241 thuộc mục D3.2 áp dụng cho mặt cắt liên hợp vùng mô men âm, khi trục trung hòa dẻo đi qua bản bụng. Trình tự ký hiệu:
  - `Ac` = diện tích cánh chịu nén (mm²);
  - `Ars` = tổng diện tích cốt thép dọc trong phạm vi chiều rộng có hiệu của bản bê tông mặt cầu (mm²);
  - `As` = diện tích bản bê tông (mm²);
  - `At` = diện tích cánh chịu kéo (mm²);
  - `Aw` = diện tích bản bụng (mm²);
  - `Dcp` = chiều cao bản bụng trong vùng chịu nén khi đạt tới mô men dẻo (mm);
  - `Fyrs` = cường độ chảy quy định của cốt thép dọc (MPa).
- Đối với mọi mặt cắt liên hợp khác trong vùng mô men dương: `Dcp = 0`.
- Đối với mặt cắt liên hợp trong vùng mô men âm, `Dcp` tính theo Bảng D2 khi trục trung hòa dẻo đi qua bản bụng:

  `Dcp = [D / (2·Aw·Fyw)]·[Fyt·At + Fyw·Aw + Fyrs·Ars − Fyc·Ac]` (D5)

- Với mọi mặt cắt liên hợp khác trong vùng mô men âm: `Dcp = D`.
- Mặt cắt không liên hợp, khi có:

  `Fyw·Aw ≥ |Fyc·Ac − Fyt·At|` (D6)

  thì `Dcp` tính như sau:

  `Dcp = [D / (2·Aw·Fyw)]·[Fyt·At + Fyw·Aw + Fyrs·Ars − Fyc·Ac]` (D7)

- Với mọi mặt cắt không liên hợp khác: `Dcp = D`.
- Đã soi lại ở 220 dpi (tr.242): D5 và D7 ghi giống hệt nhau. Điều kiện áp dụng khác nhau (D5: mặt cắt liên hợp mô men âm; D7: không liên hợp với điều kiện D6). Giữ nguyên bản in. ⚠ Có thể in lỗi.

## D4. Oằn xoắn ngang khi Cb > 1,0 (tr.242–243)

### D4.1 Theo Điều 10.8.2.3 (tr.242)
Với chiều dài không giằng mà trong khoảng đó cấu kiện có dạng lăng trụ, sức kháng oằn xoắn ngang của cánh chịu nén lấy như sau:

- Nếu `Lb ≤ Lp`: `Fnc = Rb·Rh·Fyc` (D8)
- Nếu `Lp < Lb ≤ Lr`:
  - Nếu `Lb ≤ Lp + [(1 − 1/Cb) / (1 − Fyr/(Rh·Fyc))]·(Lr − Lp)`: `Fnc = Rb·Rh·Fyc` (D9)
  - Nếu khác: `Fnc = Cb·[1 − (1 − Fyr/(Rh·Fyc))·((Lb − Lp)/(Lr − Lp))]·Rb·Rh·Fyc ≤ Rb·Rh·Fyc` (D10)
- Nếu `Lb > Lr`:
  - Nếu `Lb ≤ π·rt·√(Cb·E/(Rh·Fyc))`: `Fnc = Rb·Rh·Fyc` (D11)
  - Nếu khác: `Fnc = Fcr ≤ Rb·Rh·Fyc` (D12)
- Tất cả ký hiệu trong các pt trên lấy theo định nghĩa trong Điều 10.8.2.3.
- Đã soi lại ở 220 dpi (tr.242): D10 và D11 khớp với ảnh. Chưa đối chiếu với Điều 10.8.2.3 (đợt 14–16).

### D4.2 Theo Điều A3.3 (tr.242–243)
Với chiều dài không giằng mà cấu kiện có dạng lăng trụ, sức kháng oằn xoắn ngang của cánh chịu nén lấy như sau:

- Nếu `Lb ≤ Lr`: `Mnc = Rpc·Myc` (D13)
- Nếu `Lp < Lb ≤ Lr` và `Lb ≤ Lp + [(1 − 1/Cb) / (1 − Fyr·Sxc/(Rpc·Fyc))]·(Lr − Lp)`: `Mnc = Rpc·Myc` (D14)
- Nếu khác: `Mnc = Cb·[1 − (1 − Fyr·Sxc/(Rpc·Myc))·((Lb·Lp)/(Lr·Lp))]·Rpc·Myc ≤ Rpc·Myc` (D15)
- Nếu `Lb > Lr`:
  - Nếu `Lb ≤ 1,95·rt·(Cb·Sxc·E)/(Rpc·Myc)·√(J/(Sxc·h))·√(1 + √(1 + 6,76·(Rpc·Myc·Sxc·h/(Cb·Sxc·E·J))²))`: `Mnc = Rpc·Myc` (D16)
  - Nếu khác: `Mnc = Fcr·Sxc ≤ Rpc·Myc` (D17)
- Tất cả ký hiệu trong các pt trên lấy theo định nghĩa trong Điều A3.3.
- Đã soi lại ở 220 dpi (tr.243): D16 khớp với ảnh (căn lồng nhau).
- ⚠ Pt (D15) (tr.243) ghi `(Lb·Lp)/(Lr·Lp)` trong ảnh, thiếu dấu trừ. Có thể là in mất dấu, bản chuẩn là `(Lb − Lp)/(Lr − Lp)` như D10. Giữ nguyên bản in, không dùng trước khi đối chiếu.

## D5. Lực tập trung đặt vào bản bụng không có sườn tăng cứng gối (tr.243–244)

### D5.1 Tổng quát
- Tại vị trí gối và vị trí khác chịu tải trọng tập trung, mà tải không được truyền qua bản mặt cầu hay hệ mặt cầu, và bản bụng không có sườn tăng cứng gối, phải kiểm toán TTGH chảy cục bộ bản bụng (D5.2) và phình bản bụng (D5.3).

### D5.2 Chảy cục bộ bản bụng
- Bản bụng chịu lực tập trung kéo hoặc nén phải thỏa:

  `Ru ≤ φb·Rn` (D18)

  Trong đó:
  - `Rn` = sức kháng danh định chịu tải trọng tập trung (N).
  - Đối với phản lực gối trên trụ giữa và tải tập trung đặt cách đầu cấu kiện một khoảng lớn hơn `d`:

    `Rn = (5k + N)·Fyw·tw` (D19)

  - Nếu khác điều kiện trên:

    `Rn = (2,5k + N)·Fyw·tw` (D20)

  - `φb` = hệ số sức kháng nén theo Điều 5.4.2.
  - `d` = chiều cao mặt cắt thép (mm).
  - `k` = khoảng cách từ mặt ngoài cánh chịu tải trọng tập trung đến mép bản bụng hoặc mép vuốt góc bản bụng (mm).
  - `N` = chiều dài gối (mm). `N` phải lớn hơn hoặc bằng `k` tại các vị trí đầu gối.
  - `Ru` = tải trọng tập trung hoặc phản lực gối tính toán (N).

### D5.3 Biến dạng phình bản bụng
- Bản bụng chịu tác dụng lực nén tập trung phải thỏa:

  `Ru ≤ φw·Rn` (D21)

  Trong đó:
  - `Rn` = sức kháng danh định chịu tải trọng tập trung (N).
  - Khi phản lực gối trên trụ giữa và các tải tập trung đặt cách đầu cấu kiện một khoảng lớn hơn `d/2`:

    `Rn = 0,8·tw²·[1 + 3·(N/d)·(tw/tf)^1,5]·√(E·Fyw·tf/tw)` (D22)

  - Nếu khác điều kiện trên:
    - Nếu `N/d ≤ 0,2`: `Rn = 0,4·tw²·[1 + 3·(N/d)·(tw/tf)^1,5]·√(E·Fyw·tf/tw)` (D23)
    - Nếu `N/d > 0,2`: `Rn = 0,4·tw²·[1 + (4N/d − 0,2)·(tw/tf)^1,5]·√(E·Fyw·tf/tw)` (D24)
  - `φw` = hệ số sức kháng chống phình bản bụng theo Điều 5.4.2.
  - `tf` = chiều dày cánh chịu tải trọng tập trung hoặc phản lực gối (mm).
- Đã soi lại ở 220 dpi (tr.244): D22–D24 khớp với ảnh, điều kiện "lớn hơn d/2" ở D22 đúng như bản in.

## E. Lỗi in và điểm cần lưu ý

- **Tr.237, D1 đoạn đầu:** "gây ra.." (dấu chấm đôi). Ghi nguyên văn.
- **Tr.238, Bảng D1, trường hợp III–VII:** ký hiệu `Crb`, `Crt`, `crb` không có định nghĩa trong các ký hiệu dưới bảng. Lấy theo hình minh họa.
- **Tr.240, D2.2 và D2.3:** "Điều D2.2" trong D2.3 là tham chiếu nội bộ của phụ lục D.
- **Tr.241, D3.2:** pt (D4) áp dụng cho mặt cắt vùng mô men âm, khi trục trung hòa dẻo đi qua bản bụng. Dạng `0,85·f'c·As` là bản in.
- **Tr.242, D4.1:** "(D11) Nếu Lb ≤ π·rt·√(Cb·E/(Rh·Fyc))". Ghi nguyên văn.
- **Tr.242, D4.2:** "canh chịu nén" (chữ "canh" thay cho "cánh"). Ghi nguyên văn.
- **Tr.243, D4.2:** "(D17) Mnc = Fcr·Sxc ≤ Rpc·Myc". Ghi nguyên văn.
- **Tr.243–244:** chữ "d" trong D5.3 (chiều cao cắt thép) và "d/2" dùng lẫn với `d` trong D5.2. Ghi nguyên văn.

## F. Chưa khóa (đợt sau)

- Đã soi lại D5/D7, D10/D11, D15, D16, D22–D24 ở 220 dpi. Còn ⚠ do nghi in lỗi: D5/D7 (trùng nhau) và D15 (thiếu dấu trừ).
- Không có phần nào của Phụ lục D còn lại chưa đọc. Trang in 237–244 đã đọc hết.
