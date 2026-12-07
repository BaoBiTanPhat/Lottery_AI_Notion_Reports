# CONVERSATION_CONTEXT V11304 — 07/12/2026 sáng (FU-441)

## Lời owner (nguyên văn + giờ)

- 06/12 ~23:55: *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* — căn cứ cho việc tự làm (không có lời mới sau đó).

## Agent đã làm gì

1. Sau V11303, soát mục sắp đến hạn tự làm được ⇒ FU-441 (hạn 09/12, ghi «việc còn lại (agent)»).
2. Đọc ba công cụ (`_v10997_khung_gio` · hook Cursor · cấu hình Claude Code) ⇒ ba khung khác nhau + matcher Cursor thiếu bộ cài.
3. Dựng một nguồn + hook Claude Code + sửa hook Cursor; thử chặn 101/101 (mã cũ trượt); thử sống trong harness (Bash + PowerShell bị chặn đúng).
4. QD-086 thêm phép máy C7; CLAUDE.md §56 thêm đoạn; sinh lại AGENTS.md · GEMINI.md.

## Vấp ở đâu

- Regex chưa nhận `py -3` ⇒ sửa. Heredoc làm hỏng `\f` trong chuỗi thử ⇒ viết phép thử bằng tệp. Cổng commit chạy thừa một lượt vì câu mẫu «git commit» trong lệnh thử.

TanPhatAI cần làm: xem REPORT V11304 mục 1.
