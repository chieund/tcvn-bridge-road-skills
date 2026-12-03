---
name: thiet-ke-cau-11823
description: "Tra cứu và tính sơ bộ cầu đường bộ theo TCVN 11823:2017, số liệu chép từ bản in kèm số Điều và trang. Dùng khi hỏi: tải HL-93, IM, hệ số làn, tổ hợp tải; hệ số phân bố g, dầm giữa, dầm biên, cầu chéo; bê tông, uốn, cắt, nứt, mỏi, dự ứng lực; kết cấu thép, dầm I, liên kết; bản mặt cầu; móng nông, cọc đóng, cọc khoan nhồi, lún; mố, trụ, tường chắn, MSE; cống, áo hầm; lan can; khe co giãn, gối cầu; soạn thuyết minh tính toán. Từ khóa: TCVN 11823, cầu đường bộ, Super-T, φ, sức kháng, 22TCN 272."
---

# Thiết kế cầu đường bộ theo TCVN 11823:2017

Skill tra cứu, tính sơ bộ và soạn thuyết minh cho cầu đường bộ Việt Nam.

Phạm vi: mức sơ bộ và kiểm tra chéo.
Skill không thay thế phân tích FEM (Midas, RM Bridge).
Skill không thay trách nhiệm thẩm tra của chủ trì thiết kế.

## 1. Nguyên tắc bắt buộc

Số liệu không được đoán.

1. Đọc `references/phan-2-3-tai-trong.md` trước khi trả lời số liệu.
   File này đã đối chiếu bản in TCVN 11823-3:2017.
2. Hệ số không có trong file: trả lời "cần kiểm tra Điều/Bảng ... của TCVN 11823 Phần X". Không suy diễn.
   - Không lấy số của AASHTO LRFD ấn bản mới. Ví dụ: IM 25%, γ_LL 1,85.
   - Không lấy số của 22TCN 272-01 thay cho TCVN 11823:2017.
   - Ba bộ chuẩn khác nhau ở các chỗ dùng nhiều nhất (xem mục 6 Bẫy thường gặp).
3. Dùng hệ đơn vị SI: `kN, m, MPa, mm`.
   Dùng ký hiệu của chuẩn: `DC, DW, LL, IM, m, γ, η, φ`.
4. Viện dẫn điều khoản của TCVN. Ví dụ: "Điều 6.1.2.2, Bảng 10 Điều 6.2.1 Phần 3".
   Không viện dẫn số điều của AASHTO. TCVN đánh số lại (3.6 → 6.x).
5. Kết quả tính theo thứ tự: công thức tổng quát → thay số → kết quả → ĐẠT/KHÔNG ĐẠT.
6. Kết quả là bản nháp kỹ thuật.
   Thêm một dòng ở cuối: "Cần kỹ sư kiểm chứng trước khi đưa vào hồ sơ."
7. Không phải mọi file tham chiếu đã đối chiếu ảnh trang in. Nếu mục dùng tới có ghi "chép từ text", "chưa soi ảnh" hoặc dấu ⚠:
   - Vẫn dùng số liệu đó, nhưng ghi ngay dưới kết quả: "Số liệu chép từ text trích PDF, chưa đối chiếu ảnh trang in. Kiểm lại tr.… bản in."
   - Ghi thêm cột hoặc chú thích "chưa soi ảnh" ở dòng tương ứng trong bảng tóm tắt.
   - Danh sách theo Phần: `references/TRANG-THAI.md`.

## 2. Định tuyến

Bảng định tuyến nằm ở `references/INDEX.md`. Xác định nhóm câu hỏi, tra bảng, rồi đọc đúng file tham chiếu trước khi trả lời.

Ngoài phạm vi: động đất chi tiết, phân tích P–y bằng phần mềm, lún nhóm cọc, dây văng, đúc hẫng.
Gặp câu hỏi ngoài phạm vi: nói rõ ngoài phạm vi. Hướng dẫn tra bản chuẩn hoặc dùng công cụ chuyên sâu.

## 3. Kiểm tra đầu vào

Thiếu đầu vào: liệt kê đúng các mục còn thiếu và hỏi lại. Không đoán.

- **Hình học:** nhịp `L` (m), sơ đồ (giản đơn hoặc liên tục), bề rộng cầu `B`, số làn, cấp đường.
- **Kết cấu:** loại dầm (Super-T, I, bản, hộp BTCT-DƯL), vật liệu `f'c`, `fy`, `fpu`.
- **Tải trọng:** tĩnh tải đã biết hay cần sơ bộ, chiều dày lớp phủ BTN, có xét gió và động đất hay không.
- **Nội lực** (nếu kiểm tra): `Mu`, `Vu` theo từng TTGH, kèm tổ hợp tương ứng.

## 4. Trình tự tính sơ bộ

1. **Tĩnh tải:** `DC` là tự trọng kết cấu. Trừ bì theo mặt cắt thực tế.
   `DW` là lớp phủ, thường BTN 50–80 mm × 24 kN/m³.
   Lấy γ theo Bảng 4 trong `references/phan-2-3-tai-trong.md`, mục B.
2. **Hoạt tải HL-93:** đặt xe tải thiết kế hoặc xe hai trục, cộng tải làn.
   Đọc `references/phan-2-3-tai-trong.md`, mục C.
   Chọn tổ hợp bất lợi nhất. Có trường hợp 90% hai xe cho mô men âm.
   Nhân hệ số làn `m` (`references/phan-2-3-tai-trong.md`, mục E). Không nhân nếu đã dùng hệ số phân bố gần đúng.
   Nhân `(1 + IM/100)` cho phần xe. Không nhân cho phần làn (`references/phan-2-3-tai-trong.md`, mục D).
3. **Tổ hợp tải trọng:** lấy γ theo Bảng 3 trong `references/phan-2-3-tai-trong.md`, mục A. Ghi rõ tên TTGH.
4. **Kiểm tra điều kiện thường dùng:** độ võng hoạt tải (`references/phan-2-3-tai-trong.md`, mục F), bề rộng vết nứt, ứng suất sử dụng.
   Nếu ngoài phạm vi: nói rõ.
5. **Bảng tóm tắt:** thêm bảng ở cuối kết quả. Cột: hạng mục, giá trị, nguồn điều khoản, ĐẠT/KHÔNG ĐẠT.

### Công cụ tính

Có lệnh thì phải chạy lệnh. Không tự nhẩm số.
Lệnh hiện có: `hl93`, `continuous`, `combine`, `deflection`, `dist`, `special`, `flexure`, `shear`, `mcr`, `steel-flexure`, `steel-negative`, `steel-shear`, `steel-fatigue`, `steel-stud`, `steel-stiffener`, `pile`, `bearing-elastomer`, `ps-loss`, `footing`, `rc-column`, `earth-pressure`, `wall-stability`, `pile-group`, `mse-wall`, `culvert`, `railing`, `joint` (trong `scripts/bridge_calc.py`) và `scripts/sketch.py`.

Phần lớn Phần 6 và Phần 9–14 chưa có lệnh (cột cuối `references/INDEX.md` ghi "chưa có lệnh"). Khi đó được tính tay theo pt đã dẫn, với điều kiện:

- Viết công thức tổng quát, thay số từng bước, ghi số Điều và pt.
- Phép tính số học chạy bằng `python3 -c "..."`, không nhẩm. In lệnh đó kèm kết quả.
- Ghi nhãn "Tính tay theo pt (…), chưa có script kiểm" ở dòng kết quả và trong bảng tóm tắt.

Script cần Python 3.10 trở lên. Script chỉ dùng thư viện chuẩn.
Đường dẫn `scripts/` tính từ thư mục chứa `SKILL.md`.
Nếu đứng ở thư mục khác, dùng đường dẫn tuyệt đối.

Windows không có sẵn Python. Thử `python --version` hoặc `py -3 --version`.
Nếu lỗi, nhờ người dùng chạy `winget install Python.Python.3.12` trong Terminal. Mở lại Terminal sau khi cài.
Trên Windows, dùng `python` hoặc `py -3` thay cho `python3`.

Dán nguyên phần in ra vào thuyết minh.

```bash
python3 scripts/bridge_calc.py hl93 --L 30                       # M, V do HL-93, dầm giản đơn, 1 làn
python3 scripts/bridge_calc.py continuous --spans 30 40 30      # dầm liên tục: M+, M− gối, phản lực, V mép gối
python3 scripts/bridge_calc.py combine --limit-state str1 \
        --dc 420 --dw 180 --truck 250 --lane 80 --m 0.6 --resistance 2050
python3 scripts/bridge_calc.py deflection --L 30 --EI 2.5e7 --g 0.5   # võng so với L/800
python3 scripts/bridge_calc.py dist --kind moment --place interior --section k \
        --S 2400 --L 30000 --ts 200 --Kg 5e11 --Nb 5             # g phân bố hoạt tải (Phần 4)
python3 scripts/bridge_calc.py special --Gp 640000 --GD 1.2e6 --g1 0.65 --gm 0.75   # xe quá tải
python3 scripts/bridge_calc.py flexure --fc 35 --bw 200 --b 1200 --hf 150 \
        --ds 900 --As 15000 --fy 420                       # Mr = φMn — Phần 5, Điều 7.3.2
python3 scripts/bridge_calc.py shear --method simple --fc 35 --bv 300 --dv 700 \
        --Av 400 --s 150 --fy 420 --Vu 400        # Vr = φVn — Điều 8.3 (simple|general-a|general-b|simplified)
python3 scripts/bridge_calc.py steel-flexure --bs 2400 --ts 200 --fc 30 --bc 400 --tc 20 \
        --D 1500 --tw 14 --bt 500 --tt 30 --Fyc 345 --Mu 12000   # dầm thép I liên hợp, M dương — Phần 6, Điều 10.7
python3 scripts/bridge_calc.py steel-negative --btop 400 --ttop 25 --D 1500 --tw 14 --bbot 500 --tbot 40 \
        --Fyc 345 --Ar 4000 --yr 100 --Lb 6000 --MD1 3000 --MD2 1500 --MLL 4000   # M âm — Điều 10.8
python3 scripts/bridge_calc.py steel-shear --D 1600 --tw 14 --Fyw 345 --d0 3000 \
        --bfc 400 --tfc 25 --bft 450 --tft 30 --Vu 1800   # cắt bản bụng — Điều 10.9
python3 scripts/bridge_calc.py steel-fatigue --category C\' --delta-f 25 --adtt 2000 --lanes 2 \
        --member simple --length 40                     # mỏi γ·Δf ≤ (ΔF)n — Điều 6.1.2
python3 scripts/bridge_calc.py steel-stud --d 22 --h 150 --n-row 3 --fc 30 --bs 2400 --ts 200 \
        --steel-force 1.6e7 --Vf 300 --Q 1.2e7 --I 6e10 --adtt-sl 1500   # neo đinh — Điều 10.10
python3 scripts/bridge_calc.py steel-stiffener --kind bearing --D 1600 --tw 14 --Fyw 345 \
        --bt 180 --tp 20 --Fys 345 --Ru 2500 --clip 25    # sườn gối — Điều 10.11.2
python3 scripts/bridge_calc.py pile --kind driven --D 400 --shape vuong \
        --layer "h=10000 type=dinh method=alpha su=0.05 alpha=0.9 g=8" \
        --layer "h=8000 type=roi method=spt N160=25 g=9" --Pu 900   # cọc đơn — Phần 10, Điều 7.3.8.6
python3 scripts/bridge_calc.py bearing-elastomer --method B --L 350 --W 450 --hri 12 --n-inner 4 \
        --cover 6 --hs 3 --G 0.9 --P-st 700 --P-cy 300 --theta-st 0.005 --theta-cy 0.003 \
        --delta-st 20 --delta-cy 2 --pt59 W                # gối cao su — Phần 14, Điều 7.5
python3 scripts/bridge_calc.py ps-loss --fpbt 1395 --Aps 4200 --Ag 500000 --Ig 1.5e11 --e 500 \
        --Mg 1500 --fci 35 --H 75                         # mất mát DƯL — Phần 5, Điều 9.5
python3 scripts/bridge_calc.py footing --B 3 --L 6 --Df 1.5 --phi 32 --rho 1900 --Dw 2 --Vu 6000 \
        --MB 900 --V 4200 --H 300 --Hu 450 --Es 40 --S-allow 25   # móng nông — Phần 10, Điều 6
python3 scripts/bridge_calc.py rc-column --b 500 --h 800 --fc 30 --fy 420 --n 12 --db 25 --cover 50 \
        --Pu 2000 --Mu 400 --Muy 200 --lu 8 --K 1.5 --sway   # cột BTCT — Phần 5, Điều 7.4
python3 scripts/bridge_calc.py earth-pressure --phi 30 --delta 20 --H 6 --gamma 19 --gamma-sat 20 \
        --Dw 2 --qs 10 --ls abutment --case active        # áp lực đất — Phần 3, Điều 10
python3 scripts/bridge_calc.py wall-stability --H 6 --toe 1 --stem 0.6 --heel 2.4 --tbase 0.6 \
        --phi-s 30 --ls-auto --gamma-c 24 --gamma-s 19 --phi-f 30 --qn 0.6   # ổn định mố/tường — Phần 11, Điều 5–6
python3 scripts/bridge_calc.py pile-group --kind driven --rows 3 --cols 3 --D 400 --s 1200 --soil roi \
        --Rn1 1500 --RR1 675 --Pu 5500 --Q 4500 --case 16 --Db 6000 --z-bear 9000 --N160 25 --S-allow 25   # nhóm cọc — Phần 10
python3 scripts/bridge_calc.py mse-wall --H 6 --L 5 --reinf strip --Sv 0.75 --phi-r 34 --gamma-r 19.6 \
        --phi-f 30 --gamma-f 18.6 --ls-auto --b 50 --t 4 --Sh 0.375 --Fy 450 --qR 0.6 --phi 30   # tường MSE — Phần 11, Điều 10
python3 scripts/bridge_calc.py culvert --type metal --D 1800 --H-fill 1.5 --gamma-s 18.64 --A 2.05 --I 39.2 \
        --r 4.37 --Fy 228 --Fu 310 --corr steel-12.7 --seam 300 --live HL93   # cống ống kim loại — Phần 12
python3 scripts/bridge_calc.py railing --level TL-4 --type wall --H 860 --Mw 30 --Mc 40   # lan can — Phần 13
python3 scripts/bridge_calc.py joint --L 60 --zone north --Tset 25 --H 80 --VS 100 --fci 35 \
        --t-set 90 --t-end 10000 --gap-set 50              # khe co giãn — Phần 14, Phần 3 pt 46
python3 scripts/bridge_calc.py mcr --fc 35 --Sc 5.4e6 --Mdnc 900 --gamma3 A706-420 \
        --Mu 1200 --Mr 2100                              # Mcr pt(33) + ngưỡng As,min — Điều 7.3.3
# Sơ đồ minh họa: chỉ vẽ đầu vào và kết quả đã tính. Thiếu thì ghi "chưa có".
python3 scripts/sketch.py --L 30 --B 9 --lanes 2 --girders 5 --S 2000 --h 1500 --ts 200 \
        --as-bars 8D25 --stirrup D12@150 --flex ĐẠT --shear KHÔNG\ ĐẠT --out cau.png
```

- Luồng đề xuất: `hl93 --L 30 --json out/calc.json` ghi đường bao M(x) và lực cắt gối; `sketch --from out/calc.json --B 9 ... --out cau.png` vẽ từ file đó, tham số dòng lệnh ghi đè JSON.
- `sketch`: sơ đồ mặt đứng và mặt cắt ngang, mỗi kích thước ghi "(đầu vào)" hoặc nguồn điều khoản. `--out` nhận `.png` (cần rsvg-convert, cairosvg hoặc ImageMagick) hoặc `.svg`. Thiếu `--L` hoặc `--B` thì không vẽ (exit 2). Không có công cụ PNG thì vẫn ghi SVG và báo cài đặt (exit 3).

- `--limit-state`: `str1` Cường độ I; `ser1`, `ser3` Sử dụng I, III; `fat1`, `fat2` Mỏi I, II.
- `--truck`: nội lực do xe chưa nhân IM. Script tự nhân IM cho xe. Script không nhân cho làn.
- `--m`: hệ số làn, hoặc hệ số phân bố g (đã chứa m). Dùng `--lanes N` để tra m theo Bảng 7.
- `dist`:
  - `--kind moment|shear`
  - `--place interior|exterior`
  - `--section` theo Bảng 4
  - Đơn vị đầu vào là mm và độ, đúng bản in Phần 4.
  - Cầu chéo: thêm `--skew <độ>`. Script nhân Bảng 9 cho mô men và Bảng 13 cho lực cắt.
  - Ngoài phạm vi bảng in: truyền `--g-int` tường minh hoặc báo cần Điều 6.3.
  - Script in "NGOÀI PHẠM VI" (exit 1) hoặc "THIẾU ĐẦU VÀO" (exit 2). Nói thẳng. Không tự tính tay thay.
- `special`: nội lực dầm khi có xe quá tải cấp phép trên một làn, cộng giao thông thường các làn cạnh.
  - Theo pt (16), Điều 6.2.2.5 (tr.55).
  - Dùng `--lever` khi g1 dùng đòn bẩy (Z = 1,0).
  - Đứng tên TTGH Cường độ II.
- `continuous`: HL-93 một làn trên dầm liên tục, nhịp nhập theo bội 0,1 m.
  - Mô men âm trong vùng giữa các điểm uốn ngược chiều và phản lực gối giữa: tự xét thêm 90% hai xe tải cách 15 m + 90% làn (Điều 6.1.3.1, tr.24).
  - Trục ngược dấu bỏ qua, tải làn chỉ đặt trên đoạn đường ảnh hưởng cùng dấu (tr.25).
  - Giả thiết EI không đổi, gối cứng. Phải ghi giả thiết này trong thuyết minh. Tiết diện thay đổi hoặc gối lún: dùng FEM.
  - Mỏi (Điều 6.1.4.1): một xe tải, trục sau 9 m, IM 15%, không làn. In biên độ ΔM = M+ − M− tại mặt cắt bất lợi từng nhịp và tại gối giữa; chưa nhân γ Mỏi và g.
  - Kết quả "tổng" đã nhân IM cho phần xe. Khi chuyển sang `combine`, truyền phần xe (chưa IM) và phần làn của trường hợp khống chế.
- `steel-flexure`: dầm thép I liên hợp chịu mô men dương, cầu thẳng. Mp theo Bảng D1 (bỏ cốt thép dọc), đặc chắc pt 93 và 113, Mn pt 117–119, độ dẻo pt 124, Mu ≤ φf·Mn với fℓ = 0.
  - Không đặc chắc: in "NGOÀI PHẠM VI" (exit 1), tính tay theo pt 120–123.
  - Nhịp liên tục: thêm `--continuous` và `--n --MD1 --MD2` để script tính My theo Phụ lục D2.2 (hoặc `--My` nếu đã có).
- `steel-negative`: dầm thép I liên hợp chịu mô men âm theo Điều 10.8 (không dùng Phụ lục A). Ứng suất fbu theo giai đoạn (thép; thép + cốt thép dọc), Rb pt 88–91, oằn cục bộ pt 128–132, oằn xoắn ngang pt 133–141, kiểm tra pt 125, 126, 144.
  - Mô men nhập trị tuyệt đối, đã nhân hệ số. `--Cb` mặc định 1,0 (pt 138); pt 139 cần f1, f2 tính tay.
  - Lệnh dùng 3 cách đọc lỗi in đã ghi trong `references/LOI-IN.md`: pt 89 (awc), pt 135 (Lb ≥ Lr), pt 141 (Dc·tw). Ghi trong thuyết minh.
  - Mặt cắt lai (Fyw < Fy cánh): "NGOÀI PHẠM VI" (exit 1).
- `steel-shear`: sức kháng cắt bản bụng dầm I, Điều 10.9. Không `--d0`: bản bụng không tăng cứng, k = 5 (pt 146). Có `--d0` ≤ 3D (≤ 1,5D khi `--longitudinal`): k pt 154, khoang trong pt 149 hoặc 155 theo pt 148 (cần `--bfc --tfc --bft --tft`), khoang biên `--end-panel` pt 156.
  - pt 153 bản in có căn trên Ek/Fyw, làm C không liên tục. Lệnh dùng dạng không căn và in kèm trị theo bản in (⚠, `LOI-IN.md`). Ghi cách đọc này trong thuyết minh.
  - Chưa thiết kế sườn tăng cứng (Điều 10.11).
- `steel-fatigue`: γ·Δf ≤ (ΔF)n cho một chi tiết. Loại chi tiết tra Bảng 3 (`phan-6-mo-bang3*.md`); A, (ΔF)TH, ADTT tương đương tuổi thọ vĩnh cửu theo Bảng 4, 5, 7; n theo Bảng 6 (`--member --length` hoặc `--n`).
  - Tự chọn Mỏi I (γ 1,50, vô hạn) khi ADTT_SL vượt Bảng 4, ngược lại Mỏi II (γ 0,75, hữu hạn pt 3–4). `--combo` để ép.
  - Δf nhập vào là biên độ ứng suất do xe tải mỏi đã gồm IM 15%, chưa nhân γ. Lấy ΔM mỏi từ `hl93`/`continuous`, nhân g một làn (chia 1,20), chia mô đun mặt cắt liên hợp ngắn hạn.
  - Cấu kiện FCM (Mỏi I + tuổi thọ hữu hạn) và chi tiết pt 5 (loại C điều chỉnh): tính tay.
- `steel-stud`: neo đinh trên cầu thẳng (Ffat = Fp = FT = 0). Mỏi: Zr pt 163–165 (ngưỡng ADTT_SL 960), bước neo p ≤ n·Zr/Vsr (pt 158), 6d ≤ p ≤ 600 mm. Cường độ: Qn pt 181 (Fu 415 MPa), Qr = 0,85·Qn, số neo n = P/Qr (pt 171–174); `--continuous` thêm PT = Pp + Pn (pt 176–179). Neo thép U: `--channel-L --channel-tf --channel-tw` (Zr pt 166–168, ngưỡng 1850, w hiểu là W; Qn pt 182). Neo bổ sung tại điểm đổi dấu: `--nac-As --nac-fsr` (pt 169).
  - `--Vf` là biên độ lực cắt đứng do tổ hợp mỏi, đã nhân γ và IM. Q, I của mặt cắt liên hợp ngắn hạn.
  - Ec mặc định theo pt (8) Phần 5 (K1 = 1, wc 2400); nhập `--Ec` nếu có số liệu.
- `steel-stiffener --kind transverse`: sườn trung gian pt 183–192. Không có `--Vu`: coi khoang không dùng trường kéo, It ≥ min(It1, It2). Có `--Vu` (kèm kích thước cánh): tính Vcr, Vn của khoang; Vu > φv·Vcr thì dùng pt 191 hoặc 192 (đọc theo AASHTO, ⚠ `LOI-IN.md`). Khoang có sườn dọc: thêm `--long-bl --long-Il` kiểm pt 195.
- `steel-stiffener --kind bearing`: sườn gối kép hàn. pt 196, tựa pt 197–198 (`--clip` trừ vát góc), cột KL = 0,75D với dải bụng 9tw mỗi bên (pt 23–25, Q = 1). Fyw < Fys: dải bụng giảm theo Fyw/Fys.
- `pile`: cọc đơn chịu nén và nhổ. `--layer` lặp lại từ trên xuống (`h=… type=dinh|roi|da g=γ′ …`, phương pháp ma sát theo lớp: alpha, beta, lambda, nordlund, spt, cpt); mũi lấy ở đáy lớp cuối hoặc `--tip`.
  - Cọc đóng: φ Bảng 9 theo phương pháp từng lớp. ⚠ Bảng 9 tr.34 lệch dòng (dùng cách hiểu dời một dòng); pt 68 qL dùng 0,4·N160 / 0,3·N160 MPa (bản in ghi "gấp 8 lần", xem `LOI-IN.md`). In cả hai cách đọc trong cảnh báo.
  - Cọc khoan nhồi: đất dính pt 85–89, đất rời pt 90–95, đá pt 96–100; φ Bảng 10, `--single` giảm 20%.
  - Hệ số đọc từ biểu đồ (Hình 18–31) người dùng nhập.
- `pile-group`: nhóm cọc (Phần 10, chiều dài mm, lực kN). Cọc đơn nhập `--Rn1/--RR1` hoặc tính từ `--layer` như `pile`. Nén nhóm 7.3.9 (η sét; Bảng 23 cọc khoan trong cát; móng khối `--R-block`), nhổ nhóm pt 74–75, kiểm Pu ≤ RR nhóm.
  - Lún nhóm: móng tương đương theo Hình 15a–d/16 (`--case`), pt 52/53/54 (SPT/CPT đất rời) hoặc lún đàn hồi/cố kết/Hough của `footing` tại móng tương đương (`--settle-layer`), lan 1H:2V.
  - ⚠ Vị trí móng tương đương và độ dốc lan đọc từ hình. Phân phối tải lên từng cọc: Phần 10 dẫn sang Phần 4, lệnh không tính.
- `bearing-elastomer`: gối chất dẻo cốt bản thép, `--method B` (Điều 7.5, pt 38–64, 68) hoặc `A` (Điều 7.6, pt 75–78).
  - Si dùng (L + W) thay chữ in (L − W) ở pt 38 (`--si-ban-in` để tính theo chữ in). Ổn định PP B (pt 59 mất mẫu số) chỉ kiểm khi `--pt59 W`; không thì báo "Chưa kiểm".
  - γs pt 50 dùng hrt (bản in Δs/hri). hs ≥ 15 mm (tr.52, nghi lỗi in) chỉ in làm thông tin.
- `ps-loss`: mất mát dự ứng suất Điều 9.5. Căng trước: ΔfpES pt 125 (tự lặp fcgp) + gần đúng pt 127–129 hoặc `--method refined` (pt 130–140, dầm giản đơn). Căng sau `--post`: ma sát pt 123–124 (Bảng 10, μ ống thép mạ mặc định cận trên 0,25), ΔfpES pt 126, ΔfpA nhập tay. Kiểm Bảng 6.
  - ⚠ pt 134 (fpt "không quá 0,55fpy" hiểu là ≥), pt 137 ψb(tf,td), pt 139–140 ký hiệu: theo `LOI-IN.md`. Cách gán tuổi t cho pt 1/6 từng giai đoạn là giả thiết của script, in trong cảnh báo.
- `footing`: móng nông Điều 6. Kích thước m, lực kN (`--Vu`, `--Hu`, `--MB/--ML` có hệ số; `--V`, `--H` không hệ số cho hệ số nghiêng). B', L' pt 8; lệch tâm e ≤ B/3 (đất), 0,45B (đá); qR theo lý thuyết pt 27–38 (Bảng 17–20) hoặc SPT/CPT pt 48–49; trượt pt 50–51; lún pt 9–26 khi có `--Es`.
  - ⚠ pt 28 số hạng thứ ba dùng Cwγ (bản in Cwq); nội suy Bảng 13, 17, 18, 20 là cách hiểu của script. φb mặc định theo Bảng 8 cần chọn lại theo phương pháp xác định thông số đất (`--phi-b`).
  - Chưa làm: móng gần mái dốc, nền hai lớp (pt 42–47), sức kháng nén nền đá 6.3.2, ổn định tổng thể.
- `rc-column`: cột BTCT chịu nén lệch tâm Phần 5 Điều 7.4. Mặt cắt chữ nhật (lớp `--bars "As:d,..."` hoặc `--n --db --cover` rải theo chu vi) hoặc tròn `--D`. Giới hạn thép pt 38/40, Pr pt 43–45, biểu đồ P–M theo tương thích biến dạng (εcu = 0,003, φ theo εt pt 13), kiểm (Pu, Mu); `--out-csv` xuất điểm tương tác.
  - Độ mảnh 7.4.3 khi có `--lu`: EI pt 41/42, δb/δs theo Phần 4 pt 3–6 (`--sway`, `--Mus`, `--sumPu/--sumPe` cho nhóm cột). `--Muy`: uốn hai chiều pt 46–48 (mặt cắt không tròn).
  - ⚠ pt 40 (vế trái As·fy/(Ag·f'c), giới hạn min(0,135f'c/fy; 0,015)), Ast pt 44–45, Phần 4 pt 4 (δb → δs): theo `LOI-IN.md`. Không có DƯL, cột rỗng 7.4.7, động đất.
- `earth-pressure`: áp lực đất ngang Phần 3 Điều 10. k_o pt 23–24 (OCR), k_a Coulomb pt 25–26, k_p = R × k_p (Hình 7/8, k_p nhập tay `--kp-curve`, R tra bảng) hoặc Coulomb tham khảo, chất lỏng tương đương Bảng 21.
  - Biểu đồ p = k·γ·z có mực nước (10.3), ES pt 38, LS pt 45 (h_eq Bảng 22/23). In hợp lực, cánh tay đòn, mô men đáy theo EH/WA/ES/LS. Tùy chọn AEP tường neo đất rời pt 31–32, động đất tường MSE giản lược (Phần 11 pt 18–24).
  - `--kh [--kv]`: áp lực đất động đất Mononobe–Okabe (k_AE, P_AE, ΔP_AE tại 0,6H). **Ngoài bản in**: TCVN chỉ nêu tên phương pháp (Phần 11 Điều 6.5, tr.23), kết quả có ⚠. Không có quy tắc kh trong bản in, nhập tay. `wall-stability --kh` cũng tự tính kae bằng M-O từ `--phi-s`.
- `wall-stability`: ổn định mố/tường trọng lực, bán trọng lực, tường hẫng trên móng nông, Phần 11 Điều 5–6, 1 m dài, mô men quanh mũi. `--ka` hoặc `--phi-s` (ka pt 25 với δ = β = 0); `--heq` hoặc `--ls-auto` (Bảng 22).
  - Tổ hợp Cường độ Ia (γ min DC/EV, γ max EH) và Ib (γ max) theo Bảng 3–4 Phần 3; Sử dụng I chỉ báo; Đặc biệt I khi có `--kae`. Kiểm lệch tâm 6.3.3, ép nền pt 1–5 (`--qR`, `--qn`×φb, hoặc `--c/--phi` qua `footing`), trượt (φτ Bảng 1), bị động `--kp`.
  - Chưa làm: mặt đất dốc β, góc δ, áp lực nước, xói ngầm, ổn định tổng thể, thiết kế kết cấu thân/bản đáy.
- `mse-wall`: tường MSE Phần 11 Điều 10 (dải thép, lưới thép, địa kỹ thuật), đất đắp sau nằm ngang. Kích thước L ≥ 0,7H, độ chôn, Sv. Ổn định ngoài như tường trọng lực (tổ hợp Ia/Ib, φb = 0,65). Ổn định trong từng lớp: kr/ka Hình 9, Tmax pt 8, kéo tuột pt 9 (F* Hình 11, α Bảng 2), đứt cốt pt 10–15 (ăn mòn theo tuổi thọ, RF Bảng 4), liên kết pt 16. `--A`: động đất pt 18–31.
  - ⚠ Bảng 4 "RF_ID, RF_D phải nhỏ hơn 1,1" (nghi thiếu "không", `LOI-IN.md`): chỉ cảnh báo. Không có đắp dốc, tải tập trung, mố trên MSE.
- `culvert`: kết cấu vùi Phần 12. Tải đất (lăng thể; Fe/Ft/Cd pt 60–63 cống hộp BTCT; VAF pt 23 ống BTCT), hoạt tải HL-93 qua đất (Phần 3 pt 3–10, IM pt 12), lớp phủ Bảng 4.
  - `--type metal`: TL pt 2, sức kháng vách pt 3, oằn pt 4/5, mối nối φ 0,67, FF Bảng 2/3; nhịp lớn S = 2RT. `--type plastic`: PF, Ms Bảng 22, oằn pt 71–73, ứng biến pt 78–82, FF ≤ 0,54. Đặc trưng mặt cắt (Phụ lục A) nhập tay.
  - `--type rcpipe-design`: ống BTCT thiết kế trực tiếp Điều 10.4.2 từ nội lực vòng ống nhập tay (`--Mu --Nu --Vu --Ms --Ns` trên m dài): As yêu cầu pt 27–28, As min pt 29–31, As max kéo hướng tâm/nén pt 32–35, nứt Fcr pt 36–41 (Bảng 17), lớp bảo vệ, Vr pt 42–49, cốt đai pt 50–55, φ Bảng 1. `--type rcbox-design`: bản/tường cống hộp Điều 11.4 (Mr theo Phần 5 với φ Bảng 1 Phần 12, As min, cắt bản pt 219 Phần 5 khi đất đắp ≥ 600 mm, lớp bảo vệ Bảng 13 Phần 5).
  - ⚠ PL không có công thức trong bản in (lấy γEV·đất + 1,75·P_L). Frt khoảng đầu in "Fn"; ngưỡng Fcr không in (mặc định 1,0, `--Fcr-lim`). Không tự phân tích nội lực vòng ống (Heger, Hình 8–9), không D-load, không cống hộp kim loại, áo hầm.
- `railing --level TL-x --type wall|post-beam|combined`: lan can ô tô Phần 13 Điều 7.3. Lực thiết kế Bảng 2 (TL-1…TL-5). Tường bê tông theo đường chảy (Rw, Lc pt 6–7; `--end` va ở đầu tường pt 8–9), cột–dầm R nhỏ nhất theo N nhịp (pt 10–12), tổ hợp tường + thanh R̄, Ȳ (pt 13–17). Kiểm R̄ ≥ Ft, Ȳ ≥ He, H ≥ H min (φ = 1,0).
  - Mw, Mc nhập (kN·m/m) hoặc tính từ cốt thép (`--fc --fy --As-w --d-w --As-c --d-c`). Xuất lực xuống bản hẫng (T pt 19; Md, T, Pv pt 20–24), không thiết kế bản, không cắt xuyên thủng pt 25–29.
  - ⚠ pt 7 "L1/2" đọc Lt/2; pt 12 "Li" đọc Lt; RR, R'R của tổ hợp lấy pt 10 (N = 1), pt 11 (N = 2) khi không nhập (cách hiểu).
- `joint`: khe co giãn. Nhiệt độ Bảng 24 Phần 3 (vùng bắc/nam 16°B, loại kết cấu, độ cao), ΔT = α·L·ΔT_tk (pt 46) × γTU = 1,20, tách mở/đóng theo `--Tset`; co ngót/từ biến còn lại sau lắp khe (Phần 5 pt 1–7) hoặc nhập `--eps-sh`; DƯL, sai số nhập tay.
  - Kiểm độ mở khe Điều 5.3.2 Phần 14 (khe đơn ≤ 100, mô đun ≤ 75 mỗi ô, kết cấu thép Wmin ≥ 25, răng lược), dải khe hở lắp đặt khả thi, gợi ý loại khe theo 3.41, 3.45, Bảng 2.
  - ⚠ pt 46 in không có γTU, lời văn 11.2.2 yêu cầu dùng trị lớn. Bản in không có bảng chọn loại khe; không xét TG, xoay, cường độ MBJS.
- Ngoài phạm vi script: dầm liên tục có EI thay đổi, dầm thép theo Phụ lục A (bản bụng đặc chắc), dầm cong, dầm hộp, gió, động đất.
  Nói rõ. Không tự tính tay rồi trình bày như kết quả đã kiểm.

## 5. Định dạng thuyết minh

Đọc `references/thuyet-minh.md`. Trình bày đúng khuôn 4 dòng và văn phong hồ sơ ghi trong file đó.

## 6. Bẫy thường gặp

Các giá trị dưới đây đã kiểm chứng bằng test.

| Bẫy | Giá trị đúng theo TCVN 11823:2017 |
|---|---|
| Xe tải thiết kế | **35 / 145 / 145 kN** (không phải 80/200/200 của load rating) |
| Xe hai trục (Tandem) | **2 × 110 kN**, cách nhau 1,2 m |
| Tải trọng làn | **9,3 kN/m đều**, rộng 3 m, không có thành phần tập trung, không nhân IM |
| Hệ số xung kích IM | **33%**. Mỏi 15%. Mối nối bản mặt cầu 75%. Không phải 25% của AASHTO ấn bản mới |
| Hệ số làn m | **1,20 / 1,00 / 0,85 / 0,65** (Bảng 7), không phải bảng 7 bậc của load rating |
| γ hoạt tải Cường độ I | **1,75** (TCVN theo AASHTO 3rd-ed), không phải 1,85 |
| Ký hiệu điều khoản | Dùng số điều của TCVN (6.1.2, Bảng 10), không dùng 3.6.x của AASHTO |

## 7. Nguồn và trạng thái

Trạng thái khóa điều khoản theo từng Phần và nguồn văn bản: `references/TRANG-THAI.md`. Lỗi in và sai lệch với bản in: `references/LOI-IN.md`. Nguồn chuẩn và tình trạng hiệu lực: `references/nguon-chuan.md`.
