# CONVERSATION CONTEXT — V11226 · gói công cụ agent QD-086 C8 · 02/12/2026 · ~11:25 → ~11:50 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

Không có lời mới trong khoảng này. Căn cứ:

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Chữ ký gói: QD-086 C8 (owner duyệt 01/12 10:02, ghi trong sổ quyết định).

## 2. Thứ tự thật

1. Đo hiện trạng: cổng ① đỏ đúng 39 bản nợ di sản; hook commit chưa gọi `_v11015`, còn gọi `_v11028`; Claude Code không có hook đầu phiên (briefing
   đứng từ 06/09); 7 mục `SUPERSEDED` trong sổ quyết định.
2. Cổng báo cáo: danh sách đóng băng 39 bản + mã băm; thử chặn lần đầu trượt hai ca — một ca do phép thử, một ca lộ **điểm mù có từ V11060**
   (`.strip()` cả khối porcelain) ⇒ vá `.rstrip()`, thêm ca T8 chạy cổng cũ để chứng minh; lần hai 8/8.
3. Hook commit: thêm `_v11015 --staged`, gỡ `_v11028`; thử chặn lần đầu cắt nhầm một tệp CỔNG ⇒ đổi tệp thử; hook cũ cho tệp cụt đi qua, hook mới chặn.
4. Sổ quyết định: `bi_thay()`; thử bằng sổ giả trong thư mục tạm (không đụng sổ thật); sổ thật 0 TRÔI.
5. Bộ kiểm đầu phiên mục [7] G6 + hook `SessionStart` (qua skill cấu hình, thử ống dẫn trước khi ghi `settings.json`); thử chặn D1–D4.
6. Gắn 6 phép máy vào sổ quyết định (QD-086 · QD-060), sửa CLAUDE.md §0, sinh lại AGENTS/GEMINI.

## 3. Điều quan trọng nhất cho người đọc sau

- Từ V11226 mỗi lần mở / tiếp / nén phiên Claude Code, bộ kiểm đầu phiên tự chạy và nạp tóm tắt (kèm bản tin G6) vào ngữ cảnh agent.
- Cổng ① toàn dải giờ thoát 0 với 39 bản nợ di sản đứng riêng — bản MỚI nào thiếu báo cáo vẫn làm cổng đỏ.

## 4. Vướng vấp

Xem báo cáo mục 7 — bốn lần thử đầu trượt, ba do phép thử, một là lỗi thật có từ trước (đã vá).

## 5. TanPhatAI cần đọc

`docs/FOLLOW_UP_TRACKER.md` FU-349 · FU-477 · `docs/OWNER_DECISION_LEDGER.json` QD-086 (+5 phép) · QD-060 (+1 phép) · CLAUDE.md §0.

TanPhatAI cần làm: đồng bộ V11226 vào sổ của TanPhatAI; theo dõi FU-349 (lượt mở phiên thật kế tiếp phải có dòng điểm danh `VAO_HOOK` với mã phiên thật).
