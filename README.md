# tcvn-bridge-road-skills

Bộ skill AI thiết kế cầu đường bộ theo TCVN 11823:2017, dùng cho kỹ sư Việt Nam.
Skill tra số liệu chép từ bản in của chuẩn và tính sơ bộ.

Skill làm các việc sau:

- Tra tải trọng HL-93, hệ số xung kích IM và hệ số làn.
- Tra hệ số phân bố hoạt tải cho từng dầm.
- Tra yêu cầu chung, hệ số η (Phần 1), tĩnh tải, gió, động đất, tải trọng nước và va (Phần 3).
- Tra kết cấu thép (Phần 6): vật liệu, φ, kéo, nén, uốn dầm I và hộp, ống CFST, liên kết bulông và hàn, mỏi, phụ lục A–D.
- Tra hệ số sức kháng của bê tông (Phần 5) và của nền móng (Phần 10). Tra sức kháng và lún móng nông (Phần 10).
- Tra hệ số sức kháng và yêu cầu kiểm tra mố, trụ, tường chắn và tường đất có cốt (Phần 11).
- Tra yêu cầu thiết kế khe co giãn và gối cầu: PTFE, gối chậu, gối cao su (Phần 14).
- Tra bản mặt cầu (Phần 9), cống và kết cấu vùi (Phần 12), lan can (Phần 13).
- Chọn kích thước sơ bộ cho dầm và bản mặt cầu.
- Soạn đoạn thuyết minh tính toán.

Skill chạy trên Claude Code, Codex, Gemini CLI, GitHub Copilot CLI và OpenCode.
Cài một lần cho tất cả các agent.

Mọi số liệu chép từ bản in chuẩn. Mỗi số liệu có số Điều và số trang in.
Mọi file tham chiếu số liệu đã đối chiếu ảnh trang in (riêng `phan-6-phu-luc.md` chỉ là bản đồ nội dung). Chỗ bản in đáng ngờ được giữ nguyên văn, đánh dấu ⚠ và gom trong `references/LOI-IN.md`.
Skill ghi cảnh báo khi trả lời từ các mục này. Trạng thái từng Phần: [`TRANG-THAI.md`](skills/thiet-ke-cau-11823/references/TRANG-THAI.md).
Script tính mới phủ Phần 3 (gồm HL-93 dầm liên tục), 4, một phần Phần 5 và dầm thép I liên hợp: uốn mô men dương và âm, cắt bản bụng, mỏi chi tiết, neo đinh, sườn tăng cứng (Phần 6, Điều 10.7–10.11, 6.1.2). Các Phần khác tra số và tính tay theo pt đã dẫn.

[![TCVN 11823:2017](https://img.shields.io/badge/TCVN-11823%3A2017-blue)](https://github.com/chieund/tcvn-bridge-road-skills)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-purple)](https://github.com/chieund/tcvn-bridge-road-skills/tree/main/skills)
[![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)](https://www.python.org/)
![Trạng thái](https://img.shields.io/badge/tr%E1%BA%A1ng%20th%C3%A1i-b%E1%BA%A3n%20nh%C3%A1p-orange)

## Mục lục

- [Yêu cầu](#yêu-cầu)
- [Cài đặt](#cài-đặt)
- [Kiểm tra sau khi cài](#kiểm-tra-sau-khi-cài)
- [Skill hiện có](#skill-hiện-có)
- [Tài liệu tham chiếu](#tài-liệu-tham-chiếu)
- [Nguyên tắc](#nguyên-tắc)
- [Cập nhật và gỡ cài](#cập-nhật-và-gỡ-cài)
- [Giấy phép](#giấy-phép)

## Yêu cầu

- Cài `git`.
- Cài Python 3.10 trở lên để chạy `scripts/bridge_calc.py`. Script chỉ dùng thư viện chuẩn. Không cần cài thêm package.
  - Windows không có sẵn Python. Kiểm tra bằng lệnh `python --version` hoặc `py -3 --version`.
  - Nếu lệnh báo lỗi, mở Terminal và chạy `winget install Python.Python.3.12`. Mở lại Terminal sau khi cài.
  - Trên Windows, dùng `python` hoặc `py -3`. Windows không có lệnh `python3`.
- Cài một agent trong bảng ở mục [Cài đặt](#cài-đặt). Agent phải hỗ trợ Agent Skills (`SKILL.md`).

## Cài đặt

Có ba cách cài, theo thứ tự:

- **Marketplace** (Claude Code): xem [Cài qua marketplace](#cài-qua-marketplace-claude-code).
- **Theo agent**: dùng lệnh của agent bạn chọn, xem [Cài theo từng agent](#cài-theo-từng-agent).
- **Thủ công** (khi agent không có trong bảng hoặc lệnh trên lỗi): xem [Cài thủ công](#cài-thủ-công).

### Cài qua marketplace (Claude Code)

Repo là một marketplace của Claude Code. Cài một bước trong Claude Code:

```text
/plugin install tcvn --marketplace chieund/tcvn-bridge-road-skills
```

Hoặc thêm marketplace rồi cài:

```text
/plugin marketplace add chieund/tcvn-bridge-road-skills
/plugin install tcvn
```

Skill có tên đầy đủ `tcvn:thiet-ke-cau-11823`.
Cập nhật: `/plugin marketplace update tcvn`.
Gỡ: `/plugin uninstall tcvn`.

Cách này chỉ dành cho Claude Code. Codex, Gemini CLI, Copilot CLI và OpenCode vẫn dùng `install.sh`.

### Cài theo từng agent

Repo có manifest riêng cho từng agent, cùng trỏ vào `skills/`. Chọn cách của agent bạn dùng:

| Agent | Cách cài |
|---|---|
| Claude Code | `./install.sh` (symlink vào `~/.claude/skills/`). Muốn cài kiểu plugin: xem [Cài qua marketplace](#cài-qua-marketplace-claude-code) |
| Gemini CLI | `gemini extensions install https://github.com/chieund/tcvn-bridge-road-skills` |
| Pi | `pi install git:github.com/chieund/tcvn-bridge-road-skills` |
| Antigravity | `agy plugin install https://github.com/chieund/tcvn-bridge-road-skills` |
| Codex, Copilot CLI, Cursor, OpenCode | `./install.sh` (symlink vào `~/.agents/skills/`) |
| Mọi agent (thủ công) | `git clone` rồi `./install.sh`, xem [Cài thủ công](#cài-thủ-công) |

Lệnh cài qua URL GitHub đọc nhánh `main`. Các manifest trên phải được merge vào `main` thì lệnh mới thấy chúng.
Các manifest Codex (`.codex-plugin/`), Cursor (`.cursor-plugin/`), Gemini (`gemini-extension.json`), Pi (`package.json`) và Antigravity (`.antigravity-plugin/`) chưa được kiểm tra bằng chính agent đó.

### Cài thủ công

Bước 1. Clone repo:

```bash
git clone git@github.com:chieund/tcvn-bridge-road-skills.git
```

Bước 2. Chạy script cài đặt:

```bash
cd tcvn-bridge-road-skills
./install.sh
```

Windows PowerShell: chạy `.\install.ps1`. Không cần quyền Administrator.

Script tạo liên kết (symlink) từ `skills/*` vào hai thư mục cấp người dùng.
Windows dùng junction thay symlink.
Hai thư mục này đủ cho 5 agent.

| Agent | Thư mục skill | Lệnh kiểm tra |
|---|---|---|
| Claude Code | `~/.claude/skills/` | gõ `/` |
| Codex (CLI, IDE, app) | `~/.agents/skills/` | hỏi thử |
| Gemini CLI | `~/.agents/skills/` (alias của `~/.gemini/skills/`) | `/skills` hoặc `gemini skills list` |
| GitHub Copilot CLI | `~/.agents/skills/` (hoặc `~/.copilot/skills/`) | `/skills list` |
| OpenCode | `~/.agents/skills/` và `~/.claude/skills/` | hỏi thử |

OpenCode đọc cả hai thư mục. Vì vậy OpenCode thấy skill hai lần.
Hai bản trỏ về cùng một thư mục trong repo. Nội dung giống nhau. Không ảnh hưởng kết quả.

### Cài cho một dự án

Copy hoặc symlink thư mục `skills/thiet-ke-cau-11823` vào `.agents/skills/` của dự án.
Với Claude Code, dùng `.claude/skills/`.
Muốn thêm đích cài đặt toàn máy, sửa mảng `TARGETS` trong script.

### Cài chọn lọc

Repo có nhiều mảng cầu đường. Truyền tên skill để cài một skill.

```bash
./install.sh --list                    # Windows: .\install.ps1 -List
./install.sh thiet-ke-cau-11823        # Windows: .\install.ps1 -Only thiet-ke-cau-11823
```

Không truyền tên: script cài tất cả skill.
Agent chỉ đọc tên và description của skill khi chưa khớp câu hỏi.
Agent đọc nội dung đầy đủ khi skill được kích hoạt.
Nhiều skill không làm session chậm.

## Kiểm tra sau khi cài

Mở session mới. Hỏi: *"Theo TCVN 11823, hệ số xung kích cho mối nối bản mặt cầu là bao nhiêu?"*
Agent phải nạp skill và trả lời 75%, kèm số điều khoản.

Hỏi tiếp: *"Tính mô men HL-93 cho dầm giản đơn nhịp 30 m"*.
Agent phải chạy `bridge_calc.py`, không được tự nhẩm.
Kết quả: xe tải ≈ 2 055,9 kN·m; làn ≈ 1 044,9 kN·m.

## Skill hiện có

| Skill | Phạm vi | Trạng thái |
|---|---|---|
| `thiet-ke-cau-11823` | Tra hệ số Phần 1–6 và 9–14; tính bằng script: HL-93 dầm giản đơn và liên tục, tổ hợp, độ võng, hệ số phân bố g (Phần 3–4), uốn, cắt, Mcr (Phần 5), dầm thép I liên hợp: uốn, cắt, mỏi, neo đinh, sườn tăng cứng (Phần 6); soạn thuyết minh theo TCVN 11823 | Bản nháp |

Mỗi chuẩn dùng một skill. TCVN 11823 có 14 Phần. Cả 14 Phần nằm trong `thiet-ke-cau-11823`.
Các Phần nằm ở cấp `references/`. Không tách skill theo Phần.
Chỉ tách khi một thành phần dùng chung cho nhiều mảng, ví dụ khuôn thuyết minh.

## Tài liệu tham chiếu

Đây là nguồn số liệu của skill. Mỗi giá trị có số Điều và số trang in.

| File | Nội dung đã khóa |
|---|---|
| [`phan-2-3-tai-trong.md`](skills/thiet-ke-cau-11823/references/phan-2-3-tai-trong.md) | HL-93 (35/145/145 kN), IM, hệ số làn m, γ tổ hợp, lực hãm BR, lực ly tâm CE, gió, giới hạn võng |
| [`phan-4-phan-bo.md`](skills/thiet-ke-cau-11823/references/phan-4-phan-bo.md) | Hệ số phân bố hoạt tải g cho dầm giữa và dầm biên, cầu chéo, dầm ngang, cầu bản, xe quá tải, bề rộng bản cánh có hiệu |
| [`phan-5-betong.md`](skills/thiet-ke-cau-11823/references/phan-5-betong.md) | φ theo chế độ phá hoại, εcu và α1/β1, Ec/fr/Es, uốn BTCT và DƯL, lực cắt 4 phương pháp (Bảng 4, 5), xoắn, ma sát cắt mặt tiếp xúc, Mcr, As,min, nứt, mỏi |
| [`phan-10-coc.md`](skills/thiet-ke-cau-11823/references/phan-10-coc.md) | Cọc đóng, nhóm cọc, cọc khoan nhồi, Phụ lục B (IGM) |
| [`phan-10-nen-mong.md`](skills/thiet-ke-cau-11823/references/phan-10-nen-mong.md) | φ theo đất nền (Bảng 8–12), móng nông Điều 6 (sức kháng nén Bảng 17–20, lún, Bảng 13–14, trượt), cọc đóng Điều 7.3.8, nhóm cọc và sức kháng nhổ, Pm Bảng 21, cọc khoan nhồi Điều 8.3.5, Phụ lục B (IGM) |
| [`phan-11-tuong-mse.md`](skills/thiet-ke-cau-11823/references/phan-11-tuong-mse.md) | Tường đất có cốt MSE (Điều 10, Bảng 2–4) |
| [`phan-11-tuong-mo-dun.md`](skills/thiet-ke-cau-11823/references/phan-11-tuong-mo-dun.md) | Tường chế tạo sẵn theo mô đun (Điều 11) |
| [`phan-11-mo-tru.md`](skills/thiet-ke-cau-11823/references/phan-11-mo-tru.md) | φ tường chắn (Bảng 1) và TTGH đặc biệt, sức kháng ép, lệch tâm, xói ngầm, ổn định tổng thể, trụ, tường hẫng, tường neo, tường MSE (Bảng 2–4, ăn mòn, động đất), tường mô đun |
| [`phan-14-khe.md`](skills/thiet-ke-cau-11823/references/phan-14-khe.md) | Khe co giãn: góc quay, khe hở, răng lược, khe mô đun MBJS (Bảng 2–3) |
| [`phan-14-goi.md`](skills/thiet-ke-cau-11823/references/phan-14-goi.md) | Khe co giãn (khe hở, răng lược, khe mô đun MBJS Bảng 2–3), gối cầu: Bảng 4 chọn gối, PTFE Bảng 5–6, mặt trượt cong, gối chậu, gối cao su phương pháp A và B (Bảng 7), đồng thiếc Bảng 8, gối đĩa, dẫn hướng |
| [`phan-1-yeu-cau-chung.md`](skills/thiet-ke-cau-11823/references/phan-1-yeu-cau-chung.md) | Phần 1: hệ số η (tính dẻo, tính dư, tầm quan trọng), TTGH |
| `phan-3-*.md` ([thư mục](skills/thiet-ke-cau-11823/references/)) | Phần 3: tĩnh tải Bảng 6, nước và va, gió Điều 8, động đất Điều 9, vận dụng tải trọng |
| `phan-6-*.md` ([thư mục](skills/thiet-ke-cau-11823/references/)) | Phần 6: vật liệu, φ, kéo, nén, uốn dầm I và hộp, ống, liên kết, mỏi, quy định kết cấu, phụ lục A–D. Mức đối chiếu từng đợt: `TRANG-THAI.md` |
| [`phan-9-mat-cau.md`](skills/thiet-ke-cau-11823/references/phan-9-mat-cau.md) | Phần 9: bản mặt cầu, thiết kế theo kinh nghiệm, ván khuôn để lại, bản đúc sẵn |
| `phan-12-*.md` ([thư mục](skills/thiet-ke-cau-11823/references/)) | Phần 12: cống kim loại, BTCT, ống nhựa, áo hầm, Phụ lục A |
| `phan-13-*.md` ([thư mục](skills/thiet-ke-cau-11823/references/)) | Phần 13: lan can, cấp thử nghiệm TL1–TL5, lực thiết kế, phần hẫng mặt cầu |
| [`INDEX.md`](skills/thiet-ke-cau-11823/references/INDEX.md), [`TRANG-THAI.md`](skills/thiet-ke-cau-11823/references/TRANG-THAI.md), [`LOI-IN.md`](skills/thiet-ke-cau-11823/references/LOI-IN.md) | Bảng định tuyến, trạng thái khóa từng Phần, lỗi in |
| [`nguon-chuan.md`](skills/thiet-ke-cau-11823/references/nguon-chuan.md) | Link tải 12 PDF gốc và trạng thái hiệu lực trên VSQI |
| [`thuyet-minh.md`](skills/thiet-ke-cau-11823/references/thuyet-minh.md) | Khuôn soạn thuyết minh tính toán |

Các file `references/*.md` giữ nguyên văn bản in của TCVN.
Không viết lại trích dẫn chuẩn.

## Nguyên tắc

1. Số liệu phải khóa. Mọi hệ số trong `references/` phải đối chiếu bản in gốc. Không tin trí nhớ AI.
   Test ban đầu cho thấy model bịa tải trọng trục HL-93: 80/200/200 kN thay vì 35/145/145 kN.
   Model cũng nhầm bảng hệ số giữa TCVN, AASHTO và 22TCN 272.
2. Không chắc thì nói không chắc. Hệ số ngoài file tham chiếu: yêu cầu người dùng kiểm tra bản chuẩn. Cấm suy diễn.
3. Kỹ sư duyệt cuối. Kết quả là bản nháp kỹ thuật. Kết quả không thay chữ ký chủ trì thiết kế.
4. Mỗi chuẩn một skill. Không gộp nhiều chuẩn vào một skill. Số liệu dễ lẫn, ví dụ TCVN 11823 và 22TCN 272-01.
5. Một chuẩn giữ trong một skill. TCVN 11823 có 14 Phần. Cả 14 Phần nằm trong một skill. Các Phần nằm ở cấp `references/`.
6. Tên skill viết thường, không dấu, kebab cho mọi từ. Khuôn: `<chủ-đề>-<mảng>-<mã-chuẩn>`.
   - Ví dụ: `thiet-ke-cau-11823`, `thiet-ke-duong-4054`, `thi-cong-cau-4447`.
   - Mã chuẩn là token cuối. Chuẩn có nhiều token thì tách từng token: `thiet-ke-cau-22tcn-272`.
   - Skill không gắn một mã chuẩn thì bỏ phần mã: `thuyet-minh-cau`.
   - Không dùng dấu `:` trong tên. Marketplace tự thêm prefix khi cài đặt.

Thêm skill mới: tạo `skills/<ten-skill>/SKILL.md`. Chạy lại `install.sh`.

## Cập nhật và gỡ cài

```bash
git pull                 # symlink tự trỏ về bản mới. Không cần chạy lại install.
./install.sh --uninstall # Windows: .\install.ps1 -Uninstall
```

Script gỡ cài chỉ xóa liên kết. Script không xóa repo.

## Giấy phép

Repo dùng giấy phép **MIT**. Xem [`LICENSE`](LICENSE).
Giấy phép áp cho code và tài liệu do tác giả viết: `.md`, `.py`, `.sh`, `.ps1`.

Bản quyền văn bản TCVN vẫn thuộc cơ quan ban hành.
Repo chỉ chứa số liệu tra cứu, kèm số Điều và số trang.
Repo không chứa PDF gốc.
Người dùng phải có bản chuẩn hợp pháp khi lập hồ sơ.
