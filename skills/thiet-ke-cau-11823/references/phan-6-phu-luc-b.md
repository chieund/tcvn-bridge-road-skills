# Phần 6 — Phụ lục B: phân bố lại mô men từ mặt cắt chữ I trên trụ giữa cầu thẳng liên tục (TCVN 11823-6:2017, tr.213–219)

> Số liệu chép từ **ảnh trang** bản in (render 140 dpi). Trang in = trang PDF + 1 (PDF index 211 = trang in 213).
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Phụ lục B là **quy định** (normative).
> Dấu "⚠" đánh dấu chỗ cần soi lại. Phần "Phụ lục C" bắt đầu ở tr.220, chưa thuộc đợt này.

## B1. Tổng quát (tr.213)

- Áp dụng để tính phân bố lại mô men của cấu kiện dầm mặt cắt chữ I liên tục tại mặt cắt trên các trụ giữa của cầu, ở TTGH sử dụng và/hoặc TTGH cường độ.
- Chỉ áp dụng cho cấu kiện mặt cắt chữ I thỏa mãn yêu cầu của **Điều B2**.

## B2. Điều kiện áp dụng (tr.213–214)

- Dầm liên tục thẳng mặt cắt chữ I có đường tim trục đặt các gối không chéo quá **10°** so với đường vuông góc tim cầu, và dọc đường tim này không bố trí các khung ngang gián đoạn. Mặt cắt có thể liên hợp hoặc không liên hợp trong vùng mô men dương hay vùng mô men âm.
- Mặt cắt ngang trong suốt đoạn không giằng ở ngay sát mặt cắt trên trụ giữa mà từ đó mô men được phân bố lại phải có cường độ chảy quy định tối thiểu không vượt quá **485 MPa**.
- Không được bố trí các lỗ trong phạm vi cánh chịu kéo một khoảng cách bằng **hai lần** chiều dày bản bụng về hai phía, tính từ tim mặt cắt trên gối giữa mà từ đó mô men được phân bố lại. Các mặt cắt khác có lỗ trên cánh chịu kéo phải thỏa Điều 10.1.8 sau khi mô men được phân bố lại.
- Mô men được phân bố lại chỉ ở các mặt cắt trên trụ giữa của dầm có các mặt cắt trên toàn chiều dài không giằng ngay kề sát mặt cắt đó thỏa mãn các yêu cầu của **Điều B2.1 đến B2.6**.
- Nếu dùng phương pháp chính xác theo **Điều B6** để tính phân bố lại mô men thì không yêu cầu các mặt cắt trên gối trụ giữa phải thỏa các yêu cầu này. Tuy nhiên mô men không được phân bố lại từ các mặt cắt không thỏa.
- Các mặt cắt như vậy phải thỏa các quy định của Điều **10.4.2**, **10.8.1** hoặc **Điều A1**, sau khi phân bố lại.
- Nếu tính phân bố lại mô men các mặt cắt trên gối trụ giữa theo Điều B3 hoặc B4 thì chiều dài không giằng liền kề ngay mặt cắt trên gối trụ giữa phải thỏa các Điều **B2.1 đến B2.6**.

### B2.1 Các tỷ lệ kích thước bản bụng (tr.213)

Bản bụng mặt cắt trong phạm vi chiều dài không giằng, có chiều dày `tw`, phải được định kích thước sao cho thỏa:

- `D / tw ≤ 150` (B1)
- `2·Dc / tw ≤ 6,8·√(E / Fyc)` (B2)
- và `Dcp ≤ 0,75·D` (B3)

Trong đó:
- `Dc` = chiều cao bản bụng chịu nén trong phạm vi đàn hồi (mm). Với mặt cắt liên hợp, `Dc` xác định theo Điều **D3.1 Phụ lục D**.
- `Dcp` = chiều cao chịu nén của bản bụng khi mô men đạt tới dẻo, xác định theo Điều **D3.2 Phụ lục D** (mm).

### B2.2 Các tỷ lệ bản cánh chịu nén (tr.214)

Bản cánh chịu nén mặt cắt trong phạm vi chiều dài không giằng phải được định kích thước sao cho thỏa:

- `bft / (2·tft) ≤ 0,38·√(E / Fyc)` (B4)
- và `bft ≥ D / 4,25` (B5)

### B2.3 Chuyển đổi mặt cắt (tr.214)

- Cấu kiện mặt cắt thép hình I phải được coi là lăng trụ trong phạm vi chiều dài không giằng đang xem xét.

### B2.4 Giằng bản cánh chịu nén (tr.214)

Chiều dài không giằng xem xét phải thỏa:

- `Lb ≤ [0,1 − 0,06·(M1/M2)] · (rt·E / Fyc)` (B6)

Trong đó:
- `Lb` = chiều dài không giằng (mm).
- `M1` = mô men uốn quanh trục chính của mặt cắt ngang ở điểm giằng có mô men nhỏ hơn do tải trọng tính toán. Lấy theo giá trị mô men lớn nhất hoặc nhỏ nhất của hình bao mô men, tùy theo giá trị cho chiều dài không giằng cho phép nhỏ nhất (N·mm).
- `M2` = mô men uốn quanh trục chính của mặt cắt ngang ở điểm giằng có mô men lớn hơn do tải trọng tính toán, lấy như giá trị hình bao mô men lớn nhất (N·mm).
- `rt` = bán kính quán tính có hiệu để xét oằn do xoắn ngang trong phạm vi chiều dài không giằng xem xét, xác định theo pt **A33 Phụ lục A** (mm).
- `M1/M2` lấy dấu âm khi mô men làm cong ngược dầm.

### B2.5 Sức kháng cắt (tr.214)

Các bản bụng không có sườn tăng cứng dọc trong phạm vi chiều dài không giằng xem xét phải thỏa ở TTGH cường độ:

- `Vu ≤ φv·Vcr` (B7)

Trong đó:
- `φv` = hệ số sức kháng cắt theo Điều 5.4.2.
- `Vu` = lực cắt trong bản bụng do tải trọng tính toán (N).
- `Vcr` = sức kháng cắt chống oằn xác định theo **pt 146** khi bản bụng không có sườn tăng cứng và **pt 156** khi bản bụng có sườn tăng cứng (N). Hai pt này là pt của Phần 6 (xem `phan-6-thep-dot-*.md` tương ứng).

### B2.6 Các sườn tăng cứng tại gối (tr.215)

- Phải bố trí các sườn tăng cứng vị trí gối tại mặt cắt trên các trụ giữa, thiết kế theo Điều **10.11.2**.

## B3. Trạng thái giới hạn sử dụng (tr.215–216)

### B3.1 Tổng quát
- Phải áp dụng TTGH sử dụng II theo **Bảng 3 Phần 3** của bộ tiêu chuẩn.

### B3.2 Sức kháng uốn

**B3.2.1 Các mặt cắt ngay sát trụ giữa:** ngoại trừ các yêu cầu của pt 111 phải được thỏa mãn, không cần kiểm tra vùng lân cận mặt cắt gối giữa trong phạm vi 2 nhịp liền kề theo Điều 10.4.2 mà chúng đã thỏa mãn các yêu cầu của Điều B2 trong phạm vi tới điểm thay đổi bản cánh gần nhất hoặc điểm đổi dấu mô men do tĩnh tải lấy theo điểm gần hơn. ⚠ Pt 111 là tham chiếu trong bản in, chưa đối chiếu được với file Phần 6 nào.

**B3.2.2 Các mặt cắt ở các vị trí khác:** phải thỏa Điều 10.4.2 sau khi phân bố lại mô men. Đối với mặt cắt liên hợp chịu mô men dương, khi tính ứng suất uốn trong mặt cắt thép gây ra do các mô men phân bố lại phải dùng đặc trưng mặt cắt liên hợp theo dài hạn. Để tính ứng suất uốn dọc trong bản bê tông gây ra do các mô men phân bố lại, phải áp dụng Điều **10.1.1.1.4**.
- Phải tính các mô men phân bố lại theo Điều B3.3 và cộng với mô men đàn hồi gây ra do tổ hợp tải trọng sử dụng II.

### B3.3 Các mô men phân bố lại

**B3.3.1 Tại các mặt cắt trên gối trụ giữa** (mặt cắt mà các ứng suất uốn không được kiểm tra như cho phép của Điều B3.2.1), mô men phân bố lại do tổ hợp tải trọng sử dụng II:

- `Mrd = |Me| − Mpe` (B8)
- `0 ≤ Mrd ≤ 0,2·|Me|` (B9)

Trong đó:
- `Mpe` = mô men uốn đàn hồi có hiệu âm ở TTGH sử dụng, xác định theo Điều B5 (N·mm).
- `Me` = giá trị hình bao mô men đàn hồi lớn nhất ở mặt cắt trên gối trụ giữa do tổ hợp tải trọng sử dụng II (N·mm).

**B3.3.2 Các mặt cắt ở tất cả các vị trí khác:** biểu đồ giá trị mô men phân bố lại do tổ hợp tải trọng sử dụng II được xây dựng bằng cách nối giá trị mô men phân bố lại từ điểm của các mặt cắt sát gối giữa đến một điểm bất kỳ có giá trị mô men phân bố lại bằng không nằm trên các trụ khác hoặc mố liền kề bằng đường thẳng.

## B4. Trạng thái giới hạn cường độ (tr.216–217)

### B4.1 Sức kháng uốn

**B4.1.1 Các mặt cắt gần gối trên trụ giữa:** không phải kiểm tra sức kháng uốn của các mặt cắt trong phạm vi chiều dài không giằng ngay sát mặt cắt trên gối trụ giữa mà nó thỏa mãn yêu cầu của Điều B2.

**B4.1.2 Các mặt cắt ở tất cả các vị trí khác:** phải thỏa các quy định của Điều **10.7, 10.8.1 hoặc A1**, sau khi phân bố lại mô men. Đối với mặt cắt liên hợp chịu mô men dương, khi tính ứng suất uốn trong mặt cắt thép gây ra do các mô men phân bố lại phải dùng đặc trưng mặt cắt liên hợp theo dài hạn. Để tính ứng suất uốn dọc trong bản bê tông gây ra do các mô men phân bố lại, phải áp dụng Điều 10.1.1.1.4.
- Phải tính các mô men phân bố lại theo Điều B4.2 và cộng với mô men đàn hồi gây ra do tải trọng tính toán của tổ hợp tải trọng TTGH cường độ.

### B4.2 Các mô men phân bố lại

**B4.2.1 Tại các mặt cắt trên gối trụ giữa** (mặt cắt mà các ứng suất uốn không được kiểm tra như cho phép của Điều B4.1.1). Mô men phân bố lại do tổ hợp tải trọng cường độ xác định theo giá trị lớn hơn của:

- `Mrd = |Me| + (1/3)·f1·Sxc − φf·Mpe` (B10)
- hoặc `Mrd = |Me| + (1/3)·f1·Sxt − φf·Mpe` (B11)
- và `0 ≤ Mrd ≤ 0,2·|Me|` (B12)

Trong đó:
- `f1` = ứng suất ngang trong bản cánh xem xét tại mặt cắt trên gối trụ giữa (MPa). Với bản cánh chịu kéo có giằng liên tục hoặc bản cánh chịu nén, `f1` lấy bằng không.
  - ⚠ Bản in B4.2.1 ghi ký hiệu `ft` ở phần định nghĩa, còn Hình B1 ghi `f1`. Dùng `f1` theo Hình B1 và ghi chú này.
- `φf` = hệ số sức kháng uốn theo Điều 5.4.2.
- `Mpe` = mô men uốn dẻo có hiệu âm ở TTGH cường độ, xác định theo Điều B5 (N·mm).
- `Me` = giá trị hình bao mô men đàn hồi lớn nhất ở mặt cắt trên gối trụ giữa do tải trọng tính toán (N·mm).
- `Myc` = mô men chảy theo cánh chịu nén, xác định theo Điều D2 Phụ lục D (N·mm).
- `Myt` = mô men chảy theo cánh chịu kéo, xác định theo Điều D2 Phụ lục D (N·mm).
- `Sxc` = mô đun mặt cắt đàn hồi quanh trục chính của mặt cắt đối với cánh chịu nén, lấy bằng `Myc/Fyc` (mm³).
- `Sxt` = mô đun mặt cắt đàn hồi quanh trục chính của mặt cắt đối với cánh chịu kéo, lấy bằng `Myt/Fyt` (mm³).

**B4.2.2 Các mặt cắt ở tất cả các vị trí khác:** biểu đồ mô men phân phối lại ở TTGH cường độ được xây dựng bằng phương pháp như quy định cho TTGH sử dụng II ở Điều B3.3.2.

## B5. Mô men dẻo có hiệu (tr.217–218)

### B5.1 Các mặt cắt trên gối trụ giữa với các đặc trưng tiếp nhận mô men xoay

Đối với mặt cắt trên gối trụ giữa thỏa mãn các yêu cầu của Điều B2 và có chứa:
- các sườn tăng cứng đứng được bố trí cách nhau một khoảng `D/2` hoặc nhỏ hơn, trên một chiều dài tối thiểu bằng `D/2` về mỗi phía của mặt cắt trên gối trụ giữa; hoặc
- các bản bụng siêu đặc chắc, thỏa:

  `2·Dcp / tw ≤ 2,3·√(E / Fyc)` (B13)

Trong đó `Dcp` xác định theo Điều D3.2 Phụ lục D (mm). Khi đó mô men dẻo có hiệu được tính như sau:

- Với TTGH sử dụng: `Mpe = Mn` (B14)
- Với TTGH cường độ:

  `Mpe = (2,78 − 2,3·(bft/tft)·√(Fyc/E) − 0,35·(D/bft) + 0,39·(bft/tft)·√(Fyc/E)·(D/bft))·Mn ≤ Mn` (B15)

Trong đó:
- `Mn` = sức kháng mô men uốn danh định của mặt cắt trên gối trụ giữa, lấy theo giá trị nhỏ hơn giữa `Fnc·Sxc` và `Fnt·Sxt`, với `Fnc` và `Fnt` xác định như quy định trong Điều **10.8**. Đối với các mặt cắt có bản bụng đặc chắc hoặc không đặc chắc, `Mn` có thể lấy giá trị nhỏ hơn giữa `Mnc` và `Mnt` xác định theo quy định trong **Phụ lục A** (N·mm).

### B5.2 Các loại mặt cắt trên gối trụ giữa khác (tr.218)

Với các mặt cắt trên gối trụ giữa thỏa mãn yêu cầu của Điều B2 nhưng không thỏa mãn yêu cầu của Điều B5.1, mô men dẻo có hiệu xác định như sau:

- Với TTGH sử dụng: `Mpe = (2,90 − 2,3·(bft/tft)·√(Fyc/E) − 0,35·(D/bft) + 0,39·(bft/tft)·√(Fyc/E)·(D/bft))·Mn ≤ Mn` (B16)
- Với TTGH cường độ: `Mpe = (2,63 − 2,3·(bft/tft)·√(Fyc/E) − 0,35·(D/bft) + 0,39·(bft/tft)·√(Fyc/E)·(D/bft))·Mn ≤ Mn` (B17)

## B6. Phương pháp giải tích chi tiết (tr.218–219)

### B6.1 Tổng quát
- Các dầm liên tục mặt cắt I thỏa mãn yêu cầu của Điều B2 cũng có thể được thiết kế dựa trên cơ sở tính giải tích trực tiếp. Với cách tiếp cận này, phải xác định các mô men phân bố lại trên cơ sở thỏa mãn sự liên tục xoay và quan hệ mô men–quay phi tuyến đặc trưng tại các mặt cắt trên gối trụ giữa được lựa chọn.
- Giải tích trực tiếp có thể dùng ở TTGH sử dụng hay TTGH cường độ. Phương pháp này phải sử dụng biểu đồ bao mô men do tải trọng tính toán.
- Khi xác định các mô men phân bố lại bằng giải tích trực tiếp, phải dùng đặc trưng độ cứng đàn hồi của mặt cắt liên hợp tức thời với giả thiết bản bê tông làm việc có hiệu trên toàn bộ chiều dài nhịp. Đối với mặt cắt liên hợp chịu mô men dương, khi tính ứng suất uốn trong mặt cắt thép do mô men phân bố lại phải dùng đặc trưng mặt cắt liên hợp theo đặc trưng dài hạn. Để tính ứng suất uốn dọc trong bản bê tông gây ra do mô men phân bố lại, áp dụng Điều **10.1.1.1.4**.
- Các mặt cắt liền kề với mặt cắt trên gối trụ giữa mà từ đó mô men được phân bố lại phải thỏa yêu cầu của Điều **B3.2.1** ở TTGH sử dụng và **Điều B4.1.1** ở TTGH cường độ. Tất cả các mặt cắt khác phải thỏa các quy định của các Điều **10.4.2, 10.7, 10.8.1** hoặc **A1** sau khi có lời giải.
- Khi áp dụng phương pháp giải tích trực tiếp ở TTGH cường độ, phải lấy tung độ của đường cong Mô men–Quay nhân với hệ số sức kháng uốn theo Điều 5.4.2. Khi áp dụng phương pháp giải tích trực tiếp ở TTGH sử dụng II, phải sử dụng đường cong mô men–góc quay danh định.

### B6.2 Các đường cong quan hệ Mô men – Góc quay danh định
- Tại mặt cắt trên gối trụ giữa thỏa mãn yêu cầu của Điều B6.2, có thể sử dụng đường cong quan hệ mô men–góc quay danh định như trên **Hình B1**.

**Hình B1 (tr.219):** đường cong quan hệ mô men–quay danh định, với trục `M/Mn` và `θp`:
- Đoạn đầu: `M/Mn = 0,7 + 60·θp` (đến `M/Mn = 1,0`, gần `θp = 0,005`).
- Đoạn bằng: `M/Mn = 1,0` từ `θp = 0,005` đến `θRL`.
- Đoạn giảm: `M/Mn = 1 − 16·(θp − θRL) + 100·(θp − θRL)²` khi `θp > θRL`.

**Góc quay dẻo `θRL`** (rad) — mô men trong mặt cắt trên gối trụ giữa thông thường bắt đầu giảm khi tăng `θp`:

- Cho các mặt cắt thỏa mãn yêu cầu bổ sung của Điều B5.1: `θRL = 0,137 − 0,143·(bft/tft)·√(Fyc/E) − 0,0216·(D/bft) + 0,0241·(D/bft)·(bft/tft)·√(Fyc/E)` (B18)
- Cho tất cả các mặt cắt khác: `θRL = 0,128 − 0,143·(bft/tft)·√(Fyc/E) − 0,0216·(D/bft) + 0,0241·(D/bft)·(bft/tft)·√(Fyc/E)` (B19)

Trong đó:
- `θp` = góc quay dẻo ở mặt cắt trên gối trụ giữa (rad).
- `M` = mô men uốn quanh trục chính của mặt cắt do tải trọng tính toán (N·mm).
- `Mn` = sức kháng mô men uốn danh định của mặt cắt trên gối trụ giữa, như mục B5.1.
  - Đối với tổ hợp tải trọng gây ra ứng suất uốn ngang bản cánh lớn, xét ảnh hưởng của uốn ngang bản cánh bằng cách giảm các giá trị trên một theo hệ số lớn hơn giữa các giá trị `(1/3)·f1·Sxc` hoặc `(1/3)·f1·Sxt`.

- Có thể sử dụng các quan hệ mô men–góc quay danh định khác cho các mặt cắt trên gối trụ giữa thỏa mãn yêu cầu của Điều B2, miễn là khi xây dựng đường cong quan hệ đó có xét đến tất cả các yếu tố có tiềm năng ảnh hưởng tới đặc tính quan hệ mô men–góc quay trong phạm vi giằng buộc của các yêu cầu đó.
- Các mặt cắt trên gối trụ giữa không thỏa mãn các yêu cầu của Điều B2 thì khi giải tích phải được coi là còn làm việc đàn hồi và phải thỏa mãn các quy định của các Điều **10.4.2, 10.8.1** hoặc **Điều A1**, khi có thể sau khi tìm được lời giải.

## C. Lỗi in và điểm cần lưu ý

- **Tr.214, B2.4:** "Bán kính quán tính có hiệu … theo phương trình A33 Phụ lục A". Ghi nguyên văn.
- **Tr.215, B3.2.1:** "Ngoại trừ các yêu cầu của Phương trình. 111" có dấu chấm thừa. Ghi nguyên văn.
- **Tr.215, B3.1:** "Bảng 3.Phần 3" thiếu khoảng trắng. Ghi nguyên văn.
- **Tr.216, B4.2.1:** định nghĩa `ft` trong bản in, Hình B1 ghi `f1`. Xem ghi chú ⚠ ở B4.2.
- **Tr.218, B5.2:** cả hai pt B16 và B17 có cùng cấu trúc, chỉ khác hằng số (2,90 và 2,63). Ghi nguyên văn.
- **Tr.219, Hình B1:** `θRL` và `θp` là ký hiệu trong hình. Ghi nguyên văn.

## D. Chưa khóa (đợt sau)

- Các pt tham chiếu sang phần khác (pt 111 B3.2.1, pt 146 và 156 ở B2.5) chưa đối chiếu với file tương ứng của Phần 6.
- Điều B6.2 (tr.219) đến hết trang: đã đọc, Hình B1 chỉ đọc đường cong, không số hóa.
