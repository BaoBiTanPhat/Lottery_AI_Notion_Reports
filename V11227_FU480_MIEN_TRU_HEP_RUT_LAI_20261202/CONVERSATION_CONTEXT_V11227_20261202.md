# CONVERSATION CONTEXT — V11227 · FU-480 (a) · 02/12/2026 · ~11:45 → ~12:00 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

Không có lời mới trong khoảng này. Căn cứ: QD-086 C8 (01/12 10:02 — «… FU-480 (a) miễn trừ hẹp cho ghi chú rút lại, kèm thử chặn RM-15») · 02/12 10:04:05
*"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* · 02/12 10:59:44 (việc không đổi số làm trước
giờ chốt).

## 2. Thứ tự thật

1. Chạy khô công cụ chèn ghi chú ⇒ dừng vì đếm câu neo 2 lần ⇒ sửa phép loại dòng ghi chú ⇒ chạy khô ra đúng 5 chỗ / 3 tệp.
2. Chạy cổng cửa sổ chọn trên 3 tệp ⇒ xác nhận các chỗ bị bắt là câu cũ đã rút + câu đếm chỗ mã nối dây.
3. Thêm 3 từ khoá miễn trừ vào sổ cổng (giữ định dạng tệp), bộ thử sẵn của cổng T1–T9 vẫn ĐẠT.
4. Gắn 5 ghi chú (cổng rút lại sạch từng bản), cổng cửa sổ chọn sạch trên 3 tệp, thử chặn N1–N6 ĐẠT.
5. Commit kho công khai qua hook (11/11 cổng con) — `256275a`.

## 3. Điều quan trọng nhất cho người đọc sau

Miễn trừ chỉ có tác dụng khi từ khoá nằm trong vùng quanh câu bị bắt; câu tuyên bố hiệu quả theo một cửa sổ mà không có ghi chú rút lại bên cạnh vẫn bị chặn.

## 4. Vướng vấp

Công cụ chèn V11217 không chạy lại được ở chế độ công khai — đã sửa.

## 5. TanPhatAI cần đọc

`docs/FOLLOW_UP_TRACKER.md` FU-480 · FU-482 · `docs/SO_CUA_SO_CHON.json` (`_vi_sao_mien_tru_rut_lai`).

TanPhatAI cần làm: đồng bộ V11227 vào sổ của TanPhatAI; theo dõi FU-482.
