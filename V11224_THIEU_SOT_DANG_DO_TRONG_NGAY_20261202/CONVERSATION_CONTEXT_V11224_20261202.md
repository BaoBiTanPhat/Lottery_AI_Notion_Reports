# CONVERSATION CONTEXT — V11224 · gói «thiếu sót / dang dở» trong ngày 02/12/2026 · 10:04 → ~11:30 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

Lời trước đó vẫn là căn cứ để cài ở khung gần nhất: 01/12 18:42:34 *"… tiến hành xử lý luôn nếu đã quyết , kéo dài làm gì cho mất thời gian và mệt mỏi …"* (QD-088).

## 2. Thứ tự thật

1. 10:04 — trả lời thẳng «không xong HẾT được»; kiểm kê 39 mục mở từ FU-462 và chia nhóm (11 chờ lượt thật · 5 cần owner · 2 theo lịch · 21 agent tự làm).
2. 10:05 → 10:30 — V11223 (việc vận hành máy chủ theo QD-086 C5 — chi tiết chỉ ở kho riêng) cài + đóng trọn.
3. 10:30 → 10:45 — gói V11224: sửa `main.py` (khung đầu /monitoring B1/B2/B3/B5 · route xem C1 · VIF · khoá ổ cắm official · khoá xoá luật · lưu cài đặt
   nguyên lô · khung cấm Reload/Retrain · khoá chạy tay dự đoán · khoá `prediction_mode`) · `scheduler.py` (thẻ Latest) · trang Cài đặt · `monitoring.html`
   (2 nhãn VIF) · `combo_super.py` (nhãn lý giải) · `_v10861` (máy bóng dừng) · hai bộ kiểm local (FU-503) · §55 sáu mặt (FU-479). Giao phần nhãn giao diện
   FU-496 cho một agent phụ làm song song trên các tệp riêng.
4. Chạy khô trên bản sao máy chủ hai lượt: 8/8 rồi (thêm combo + `_v10861`) 10/10 — mã cũ vs mã mới trên cùng DB.
5. ~10:46 — nhận ra lại tự hẹn «19:30» trong khi đang ở khung cài hợp lệ ⇒ chốt manifest, cài ngay.

## 3. Điều quan trọng nhất cho người đọc sau

- Khung đầu /monitoring hết báo động giả buổi sáng ⇒ hiện báo động THẬT đang bị che: chuỗi trượt bạch thủ MN 6 ngày (luật §36G cũ). Agent không tự đổi luật — hỏi owner (FU-507).
- Các khoá mới phía máy chủ (ổ cắm official · xoá luật · chạy tay dự đoán · prediction_mode) có phép máy trong sổ quyết định (QD-084 · QD-085).

## 4. Vướng vấp

1. Regex bỏ chú thích nhiều dòng nuốt 85.669 ký tự (khớp từ chuỗi `*.mdc` trong template JS) ⇒ bộ kiểm đỏ giả trên trang sạch — đo ra, đổi sang chú thích một dòng.
2. Heredoc Git Bash làm hỏng chữ có dấu ⇒ script tự dừng ở phép kiểm (không ghi dở) — chuyển sang tệp script.
3. `settings.html` là CRLF ⇒ chuỗi thay LF không khớp — cho script tự nhận kiểu xuống dòng.
4. Lại tự hẹn mốc cài muộn (19:30) khi đang trong khung hợp lệ — sửa ngay.

## 5. TanPhatAI cần đọc

`docs/SO_TUONG_TAC_OWNER.md` dòng 02/12 10:04:05 · `docs/FOLLOW_UP_TRACKER.md` FU-495 · 500 · 502 · 503 · 474 · 479 · 467 · 470 · 472 · 488 · 496 · 507 ·
`docs/OWNER_DECISION_LEDGER.json` QD-084 · QD-085 (phép máy mới).

TanPhatAI cần làm: đồng bộ V11224 vào sổ của TanPhatAI; theo dõi FU-507 (owner quyết §36G) và kiểm sống sáng 03/12 (khung đầu /monitoring giai đoạn sáng).
