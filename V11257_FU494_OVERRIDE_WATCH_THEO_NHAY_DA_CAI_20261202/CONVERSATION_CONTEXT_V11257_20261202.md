# CONVERSATION CONTEXT — V11257 · FU-494 (3) · 02/12/2026 · cài 19:30 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

02/12 10:59:44 *"… CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"*.

## 2. Thứ tự thật

1. Chạy khô (đạt) chiều 02/12, chạy lại 18:51 (đạt). 2. Chờ hết chu kỳ xổ. 3. Cài khung 19:30–19:55, một restart — bộ cài DỪNG ở bước 3 (lỗi phép kiểm của
chính bộ cài: thiếu `row_factory`). 4. Không cài lại; làm nốt bước 3–4 bằng lượt riêng chỉ đọc (route thật đạt · `_v10647` · QD-027 · băm 4 bảng) — đạt.

## 3. Điều quan trọng nhất cho người đọc sau

Đổi SỐ HIỂN THỊ của bảng override-watch — không đổi số official; kết luận giữ lớp MN không đổi.

## 4. Vướng vấp

Bộ cài dừng ở bước 3 do phép kiểm của nó gọi `compute_view` với kết nối thiếu `row_factory` (bảng rỗng giả) — route thật không bị; làm nốt bằng lượt riêng.
Số V11235 không dùng được (K4) — bỏ nhãn số khỏi mã trước khi cài.

## 5. TanPhatAI cần đọc

`evidence/cai_v11235_dau_ra.txt`.

TanPhatAI cần làm: ghi nhận bảng override-watch theo nháy.
