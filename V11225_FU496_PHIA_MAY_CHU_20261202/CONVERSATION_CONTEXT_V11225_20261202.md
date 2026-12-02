# CONVERSATION CONTEXT — V11225 (+ V11225b) · FU-496 phía máy chủ · 02/12/2026 · 10:59 → ~11:40 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU (nhắn giữa lượt) |

Căn cứ trước đó vẫn còn hiệu lực: 02/12 10:04:05 *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"*.

## 2. Thứ tự thật

1. ~11:00 — đọc lời dặn là luật nhịp trong ngày: việc KHÔNG đổi số làm + cài trước giờ chốt; việc CÓ THỂ đổi số đợi hết chu kỳ xổ (sau 18:45). Phân loại phần
   còn lại (báo cáo mục 3.1). Báo owner: Câu D (đổi số) đã chạy từ 09:31, TRƯỚC lời dặn này (QD-089) — đề nghị giữ.
2. 11:03 — ghi lời 10:59:44 vào sổ tương tác (nguyên văn đối chiếu bản chép phiên).
3. 11:05–11:07 — đợi qua phút :04–:06 (cron sức khỏe), cài V11225 lúc 11:07 (một restart).
4. ~11:10 — đọc `get_model_warnings` để viết tài liệu ⇒ thấy khoá trả về là chữ thường ⇒ phép lọc huy hiệu của V11225 không chạy và phép thử K3 lúc chạy khô
   MÙ cùng lỗi. Báo owner ngay, để lượt cài đang chạy xong (sửa tệp giữa chừng làm lệch sha), rồi vá.
5. 11:10–11:14 — V11225b: `.upper()`; chạy khô lần 1 ĐẠT nhưng lộ việc gỡ nhầm huy hiệu `combo-no-token` (vẫn chạy mỗi ngày) ⇒ đổi tập giữ huy hiệu thành
   «còn chạy» + thêm K8 đối chiếu dòng thật; K8 lần đầu trượt vì phép thử lấy MT/MB ngày chưa chạy AI ⇒ sửa phép thử; chạy lại ĐẠT.
6. 11:15 — cài V11225b (một restart). Kiểm sau: 11 huy hiệu/miền, không còn model đã rút, `combo-no-token` còn huy hiệu.
7. ~11:25 — ghi bốn mặt + FOLLOW_UP, commit `fe2437e`, báo cáo công khai này.

## 3. Điều quan trọng nhất cho người đọc sau

- Sổ đăng ký model vẫn ghi `glm-5.1` · `claude-sonnet-4-6` ACTIVE — đội 3 AI (QD-087) chỉ được áp qua lớp roster. Trang nào đọc thẳng sổ đăng ký sẽ còn hiện
  hai model này; bản này sửa bốn chỗ hiển thị phía máy chủ.
- «Model tốt nhất» chỉ là «cao nhất trong cửa sổ» — không phải lợi thế (QD-085).

## 4. Vướng vấp

1. Phép thử K3 MÙ (khoá chữ thường) — kết quả «cũ = mới = rỗng» đã bị đọc thành «cũ cũng sạch». Bắt sau cài, vá cùng phiên, thử hai chiều thật.
2. Bản vá đầu gỡ nhầm huy hiệu `combo-no-token` — chạy khô bắt được trước khi cài.
3. K8 lần đầu trượt vì phép thử chọn ngày chưa đủ — sửa phép thử, không sửa mã.

## 5. TanPhatAI cần đọc

`docs/SO_TUONG_TAC_OWNER.md` dòng 02/12 10:59:44 · `docs/FOLLOW_UP_TRACKER.md` FU-496 · `CHANGELOG.md` V11225 mục 2 (vấp K3).

TanPhatAI cần làm: đồng bộ V11225 (FU-496) vào sổ của TanPhatAI; theo dõi K8 MT/MB tối 02/12 và phần FU-496 còn cần định nghĩa / nền.
