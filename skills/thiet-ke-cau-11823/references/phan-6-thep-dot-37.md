# Phần 6 — Kết cấu thép, đợt 37 (TCVN 11823-6:2017)

> Số liệu chép từ bản in. Trang in = trang PDF + 1.
> Nguồn PDF cục bộ: `standards/TCVN 11823_Phan 6_Ket-cau-thep.pdf`. Link: `nguon-chuan.md`.
> Đợt 37 khóa (đã soi ảnh tr.183–185 cho pt 338–340): Điều 13.3.5–13.3.7 (chiều dài có hiệu tối thiểu, vòng đầu đường hàn góc, hàn trám, tr.183), Điều 13.4 (sức kháng cắt khuôn, pt 338, tr.183–184), Điều 13.5.1–13.5.3 (chi tiết liên kết: kéo, cắt chảy và cắt nứt gãy, pt 339–340, tr.184–185), Điều 13.6.1.1–13.6.1.2 (mối nối bulông, tổng quát và cấu kiện chịu kéo, tr.185).
> Đợt 1–36: `phan-6-thep-dot-1.md` … `phan-6-thep-dot-36.md`.
> CHƯA khóa: Điều 13.6.1.3 trở đi (tr.185–191), Điều 13.6.2 (mối nối hàn), 13.7 (liên kết khung cứng, tr.191), Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
> Lưu ý: pt 338 (tr.183), 339 và 340 (tr.185) đã soi ảnh và khớp với nội dung. Các mục 13.3.5–13.3.7, 13.4 và 13.5.2–13.5.3 đối chiếu với ảnh tr.183–185.

## A. Đường hàn góc — Điều 13.3.5–13.3.7 (tr.183)

- **Chiều dài có hiệu tối thiểu** của đường hàn góc: bằng **4 lần** kích thước của nó và không nhỏ hơn **40 mm**.
- **Vòng đầu đường hàn góc** (Điều 13.3.6): đường hàn góc chịu lực kéo không song song trục đường hàn, hoặc chưa cấu tạo phù hợp để chịu ứng suất lặp, không được dừng tại góc của chi tiết. Tại đó đường hàn tiếp tục trong cùng mặt phẳng, mạch hàn liên tục, kích thước đầy đủ, vòng bao quanh góc của chi tiết với chiều dài bằng **2 lần** kích thước hàn. Các mạch hàn vòng đầu phải được chỉ dẫn trong hồ sơ thiết kế.
- Đường hàn góc đắp lên các phía đối diện của một mặt phẳng chung tiếp xúc giữa hai chi tiết: cấu tạo gián đoạn ở góc chung cho cả hai đường hàn.
- **Mối hàn trám** (Điều 13.3.7): là một mạch hàn liên tục kết hợp chức năng trám lỗ và chịu lực, chỉ thay đổi mặt cắt khi yêu cầu sức kháng thay đổi hoặc yêu cầu kích thước đường hàn góc nhỏ nhất.

## B. Sức kháng chịu cắt khuôn — Điều 13.4 (tr.183–184)

- Liên kết bản bụng của dầm chìa và mọi liên kết chịu kéo (bản liên kết, bản nối, bản tiết điểm) phải nghiên cứu để bảo đảm bố trí vật liệu liên kết thích hợp, đủ khả năng phát triển sức kháng tính toán của liên kết.
- Kiểm tra liên kết theo mọi mặt phẳng lát cắt trong cấu kiện và bản liên kết có thể bị xé rách theo đường viền nối tim các lỗ bulông. Các mặt phẳng lát cắt bao gồm mặt song song và vuông góc với phương lực tác dụng:
  - Mặt song song với phương đặt lực: chỉ chịu ứng suất cắt.
  - Mặt thẳng góc phương đặt lực: chỉ chịu ứng suất kéo.
- Sức kháng tính toán của tổ hợp mặt phẳng song song và thẳng góc, pt (338):

  `Rr = φbs·Rp·(0,58·Fu·Avn + Ubs·Fu·Atn) ≤ φbs·Rp·(0,58·Fy·Avg + Ubs·Fu·Atn)` (pt 338)

Trong đó:
- Rp: hệ số chiết giảm theo phương pháp gia công lỗ: **0,9** nếu tạo lỗ đủ kích thước bằng đột lỗ; **1,0** nếu khoan lỗ hoặc đột rồi roa cho đủ kích thước.
- Avg: diện tích nguyên dọc theo mặt phẳng chịu ứng suất cắt (mm²).
- Avn: diện tích trừ hao dọc theo mặt phẳng chịu ứng suất cắt (mm²).
- Ubs: hệ số chiết giảm sức kháng cắt khuôn: **0,5** khi ứng suất kéo phân bố không đều; **1,0** khi phân bố đều.
- Atg: diện tích nguyên dọc theo mặt phẳng chịu ứng suất kéo (mm²).
- Atn: diện tích trừ hao dọc theo mặt phẳng chịu ứng suất kéo (mm²).
- Fy: cường độ chảy nhỏ nhất quy định của vật liệu liên kết (MPa).
- Fu: cường độ kéo nhỏ nhất quy định của vật liệu liên kết theo Bảng 1 (MPa).
- φbs: hệ số sức kháng đối với cắt khuôn theo Điều 5.4.2.

Quy định về diện tích:
- Diện tích nguyên = chiều dài mặt phẳng lát cắt × chiều dày của chi tiết.
- Diện tích trừ hao = diện tích nguyên trừ toàn bộ hoặc một phần số lỗ trong mặt phẳng, nhân với đường kính danh định của lỗ theo Điều 8.3 và Bảng 13 (đợt 34), nhân với chiều dày của chi tiết.
- Mặt cắt trừ hao của mặt phẳng chịu ứng suất kéo: ảnh hưởng của lỗ đặt so le kề với lát cắt xác định theo Điều 8.3.
- Mặt cắt trừ hao chịu cắt: trừ đường kính có hiệu đầy đủ của các lỗ có tim nằm trong phạm vi hai đường kính gần lát cắt. Lỗ đã trám lại có thể bỏ qua.

## C. Chi tiết liên kết — Điều 13.5 (tr.184–185)

C.1 Tổng quát — Điều 13.5.1: áp dụng cho thiết kế chi tiết liên kết như bản nối, bản nút, thép góc tại góc nối, giá công xôn, và bản liên kết chịu kéo hoặc cắt.

C.2 Chịu lực kéo — Điều 13.5.2: sức kháng chịu kéo tính toán Rr lấy trị nhỏ nhất của các trị số theo pt 15 và 16 (giới hạn chảy và nứt gãy), hoặc sức kháng phá hủy cắt khuôn theo Điều 13.4.
- Khi xác định Pnu theo pt 16 cho bản liên kết ngang, bản nối và bản tiết điểm: hệ số chiết giảm U lấy bằng **1,0**, và diện tích hao hụt An không lấy lớn hơn **85 %** diện tích nguyên của bản.

C.3 Chịu lực cắt — Điều 13.5.3 (tr.185): sức kháng cắt tính toán Rr của chi tiết nối lấy trị nhỏ hơn giữa cắt chảy và cắt nứt gãy.

- Cắt chảy, pt (339):

  `Rr = φv · 0,58 · Fy · Avg` (pt 339)

- Cắt nứt gãy, pt (340):

  `Rr = φvu · Rp · 0,58 · Fu · Avn` (pt 340)

Trong đó:
- Avg: diện tích nguyên của chi tiết liên kết chịu cắt (mm²).
- Avn: diện tích trừ hao của chi tiết liên kết chịu cắt (mm²).
- Fy: cường độ chảy nhỏ nhất quy định của cấu kiện liên kết (MPa).
- Fu: cường độ chịu kéo cực hạn của chi tiết liên kết (MPa).
- Rp: hệ số chiết giảm gia công lỗ: 0,9 (đột lỗ đủ kích thước), 1,0 (khoan hoặc đột rồi roa).
- φv: hệ số sức kháng cắt theo Điều 5.4.2.
- φvu: hệ số sức kháng cắt nứt gãy của chi tiết liên kết theo Điều 5.4.2.

Lưu ý: pt (340) trong text có ký hiệu Rp và φvu. Khớp với pt 338 về cấu trúc.

## D. Mối nối bulông — Điều 13.6.1 (tr.185)

D.1 Tổng quát — Điều 13.6.1.1: mối nối bắt bulông phải thiết kế thỏa Điều 13.1. Khi mặt cắt thay đổi tại mối nối, dùng mặt cắt nhỏ hơn của hai mặt cắt của mối nối.

D.2 Cấu kiện chịu kéo — Điều 13.6.1.2: mối nối cấu kiện chịu kéo thỏa Điều 13.5.2. Mối nối cấu kiện chịu kéo thiết kế theo mối nối chịu ma sát quy định ở Điều 13.2.1.1.

## E. Lỗi in và điểm cần lưu ý

- **Pt (338) (tr.183):** đã soi ảnh, khớp: `Rr = φbs·Rp·(0,58·Fu·Avn + Ubs·Fu·Atn) ≤ φbs·Rp·(0,58·Fy·Avg + Ubs·Fu·Atn)`.
- **Pt (339) (tr.185):** đã soi ảnh, khớp: `φv·0,58·Fy·Avg`.
- **Pt (340) (tr.185):** đã soi ảnh, khớp: `Rr = φvu·0,58·Rp·Fu·Avn` (thứ tự các thừa số khác so với bản ghi cũ, tích như nhau).
- **Điều 13.5.2 (tr.184):** "Pnu" ghi trong bản in, đối chiếu với Pu của pt 16. Ghi nguyên văn.
- **Điều 13.3.7 (tr.183):** "trám" là mối hàn trám (plug weld). Ghi nguyên văn.

## F. Chưa khóa (đợt sau)

- Điều 13.6.1.3 trở đi (tr.185–186), 13.6.2 (mối nối hàn), 13.6.3 đến 13.6.x (tr.186–191), 13.7 (liên kết khung cứng, tr.191).
- Điều 14 (tr.192–202), Điều 6.1 (mỏi, tr.36–59), phụ lục.
