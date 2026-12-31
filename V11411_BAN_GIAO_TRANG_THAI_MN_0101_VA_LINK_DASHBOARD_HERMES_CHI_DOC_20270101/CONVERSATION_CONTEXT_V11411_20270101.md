# CONVERSATION_CONTEXT — `V11411` (`QD-111`, `2027-01-01 00:32 VN`)

- **Yêu cầu Owner (`2027-01-01 00:22:07+07:00`, ghi nguyên văn tại `docs/SO_TUONG_TAC_OWNER.md`):**
  1. Bàn giao riêng trạng thái `3` biên nhận kỳ `MN 01/01` (`Chưa chạy`, `gen_out=0`, không dùng lịch hẹn/tiền kiểm/`B-WAVE1`/`Pilot` thay thế).
  2. Dựng `1` trang dashboard chỉ đọc `HTTPS` trên VPS Hermes (`https://srv2277540.hstgr.cloud/` và `/shadow`), chọn ngày/kỳ, `3` trạng thái, bảng `Chỉ số | Final A | Final Shadow | Chênh lệch` (`BT` & `ST≥1` kèm mẫu số), giờ cập nhật, nút `Xem biên nhận`, không hiện `0`/`Thua` khi chưa có dữ liệu, ẩn số trước giờ xổ.
  3. Mở thử URL từ ngoài VPS bằng đúng quyền xem của Owner: **`«mở được trang, chưa có kỳ live đã chấm»`**.
- **Ranh giới giữ nguyên:** `\$0,00` API · `0` sửa `web/`/`vietnix` · `0` lịch lặp trên Hermes · `gen_out=0` · `0` in/lưu mật khẩu · `0` `git push` kho mã nội bộ · `26/26` mã (`0` đóng).
- **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
