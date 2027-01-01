# CONVERSATION_CONTEXT — `V11413` (`QD-111`, `2027-01-01 17:07 VN`)

- **Yêu cầu Owner (`2027-01-01 16:59:51+07:00`, ghi nguyên văn tại `docs/SO_TUONG_TAC_OWNER.md`):**
  1. Kiểm thử đầu-cuối `relay 1.3.1 → lệnh từ xa → scorer → dashboard` trên bản sao dữ liệu đã chấm trước khi đề xuất `1` kỳ `MN` `ONE-SHOT` (chưa mở `MT/MB`, chưa bật lịch lặp).
  2. Tách lỗi `B-WAVE1` khỏi `Hermes v3.1`; mổ bảng `52 / 16 / 13` qua từng tầng ML, AI và `TOTAL` của riêng Hermes.
  3. Đối chiếu log/biên nhận/sổ chi chứng minh `0` chạy kép; trình danh sách lịch cũ cần tắt và lịch phải giữ (chưa tự xóa).
  4. Ghi đúng **`10` lượt gọi API, `9` đầu ra hợp lệ, `1` lỗi định dạng (`gpt-oss-120b` benchmark `MALFORMED_NO_JSON`)** và thử định dạng trong sandbox.
- **Kết quả:** E2E **`5/5 PASS`** (`score_sha256` khớp từng byte, `live_store_unchanged=true`, `sandbox_exists_after=false`); `16` ở `#1` `lightgbm_meta` / `#2` `RF` / `#3` `XGB` nhưng `0/4` AI `core_4` nên rơi `#4` (`1,75`); `0` chạy kép, `12` lịch cũ trình tắt vs `7` lịch giữ; `gpt-oss-120b` sandbox `5/5 PASS`.
- **Còn chờ anh Tân quyết:** (1) **Gấp nhất:** `Phiếu v2.1` bảo vệ `Final A` (`03/01 02:00`, `NOT_DEPLOYED`); (2) Chọn `02/01` (nghỉ khóa `V10781 E5`) hay `03/01` (đủ khóa `BT` chính thức) cho `1` kỳ `MN` `ONE-SHOT`; (3) Duyệt tắt `12` lịch cũ trùng trên Windows.
- **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
