# FU-441 — phạm vi bảo vệ THẬT của cổng giờ cấm cài (chỉ thị 07/12/2026 · đo + thử 11:36–11:47)

> Chỉ thị (bài TanPhatAI owner chuyển ~11:13): «Kiểm FU-441 ngoài các ca đã thử: đường cài không qua hook/matcher, quyền dùng override khẩn và nhật ký
> override. Báo rõ phạm vi bảo vệ; không gọi đó là cổng toàn máy chủ nếu chưa chứng minh.» — **Kết luận: đây là cổng phía MÁY DEV cho lệnh do tác tử gõ,
> KHÔNG phải cổng máy chủ.**

## 1. Đường cài — đã thử THẬT trong phiên (lệnh `echo` vô hại, giờ giả 15:30 trong khung cấm)

| đường | trước (mã V11304) | sau (bản này) | bằng chứng |
|---|---|---|---|
| Bash của phiên chính | **CHẶN** | CHẶN | lỗi hook 11:36 · sổ điểm danh `CHAN · 15:30` |
| Bash của tác tử con (Agent) | **CHẶN** | CHẶN | báo cáo tác tử con «BLOCKED» kèm lời chặn |
| PowerShell | CHẶN (V11304 08:29) | CHẶN | V11304 |
| Công cụ chạy lệnh của Desktop Commander | **LỌT** (matcher chỉ có `Bash\|PowerShell`) | **CHẶN** — matcher thêm `start_process` · `interact_with_process`; hook đọc cả `input` | lần 1 chạy qua (11:36) · lần 2 sau sửa bị chặn (11:39:44) |
| Tải tệp lên máy chủ trực tiếp (`scp`·`pscp`·`rsync`·`sftp put`, đích ngoài `/tmp`) | **LỌT** (không phải «lệnh cài» theo `la_lenh_cai`) | **CHẶN** (tải về / đích `/tmp` không tính) | thử 15 dạng; lần chạy thật thứ nhất lọt vì lỗi gõ của chính bản vá (mục 4), lần hai bị chặn |
| Bộ cài đặt tên lạ (không `cai_*.py` / `_v…_cai….py` / `_v…_deploy.py` …) | LỌT | LỌT — **luật đặt tên** (CLAUDE.md §56): bộ cài mới đặt `cai_*.py` chạy với `--cai`/`--go-ve` | 07/12 suýt chạy `fu454_phep10.py --cai` — đổi tên trước khi cài |

**Không phủ (nói thẳng, chưa có cổng máy):** tác tử khác không có hook (chỉ có luật chữ trong sáu mặt quy tắc) · thao tác tay của người · mã nhúng tự mở
kết nối (chương trình tự gọi kết nối từ xa bên trong) · lệnh từ xa sửa tệp trực tiếp không qua bộ cài · **phía máy chủ không có cổng nào** — mọi phiên quản trị
trên máy chủ thay được tệp / khởi động lại bất kỳ lúc nào. Lưới đỡ cho phần không phủ: phiếu cài 6 mục (QD-097), sổ khẩn, và phép drift K3
(`_v11050_kiem_drift.py` — bắt tệp máy chủ khác git) chạy trong bộ kiểm sổ quyết định.

## 2. Quyền dùng đường MIỄN khung giờ

| đường | ai dùng được | ghi ở đâu | trước | sau |
|---|---|---|---|---|
| `DEPLOY_KHAN=1` trong lệnh | **mọi tác tử** — không xác thực | `artifacts/deploy_khan_overrides.jsonl` (trong git) — 2 dòng, cùng 02/08/2026 (V10968) | sổ có nhưng **không ai đọc** | bản tin đầu phiên mục [8] liệt kê lần khẩn 14 ngày qua và đưa vào dòng «CẦN NÊU VỚI OWNER» |
| ngày code/fix `docs/NGAY_CODE_FIX.json` (khung giờ không áp cả ngày) | luật chữ «chỉ owner» — **không cổng máy** chặn tác tử tự thêm | tệp trong git — 1 ngày (06/08, có nguyên văn owner, QD-035) | không hiện ở đâu | mục [8] liệt kê ngày trong ±14 ngày; ngày thiếu nguyên văn owner hoặc HÔM NAY là ngày code/fix ⇒ nêu với owner |

Đề xuất (chưa làm — đổi thủ tục khẩn là việc owner quyết): bắt buộc kèm mã FU/QD + lý do khi dùng `DEPLOY_KHAN=1`; ngày code/fix chỉ nhận khi có mã QD trong sổ.

## 3. Cổng commit

`cong_git_commit.py` trước chỉ nối matcher «Bash» ⇒ commit gõ qua PowerShell hoặc Desktop Commander không qua 15 cổng con. Nay matcher
`Bash|PowerShell|…start_process|…interact_with_process`, hàm lấy lệnh đọc thêm `input`.

## 4. Thử chặn (RM-15)

`web/backend/_v20261207_thu_chan_gio_cam.py` — **146/146** (V11304: 101): thêm mục H — 15 dạng tải lên/tải về · 7 sự kiện hook (Desktop Commander ×4 ·
scp · rsync qua PowerShell · tải về) · matcher hai hook × 4 công cụ · matcher Cursor · không byte 0x08 trong mã cổng · mục [8] bản tin (khẩn 2 ngày trước
⇒ cảnh báo, 67 ngày trước không tính · ngày code/fix hôm nay · thiếu nguyên văn · bản sạch). **Mã V11304 (9cf0492) trượt 7/15 dạng tải lên và 3/7 sự kiện
hook.** Bài học tự gặp: bản vá đầu viết qua heredoc biến `\b` thành ký tự backspace (0x08) ⇒ bộ lọc thô không khớp `scp` — lần thử thật bắt được; nay
phép thử soi luôn byte 0x08.
