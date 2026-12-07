# PHIẾU CÀI — FU-454 · phép 10 `_v10800` in giờ ghi khoá tuần THẬT (PRJ-INSTALL-CHECKLIST-001) — viết 07/12/2026 11:3x, TRƯỚC khi cài

> Căn cứ: chỉ thị 07/12 (owner chuyển ~11:13 kèm «Xem và tiến hành xử lý dùm anh») — FU-454: «Kiểm timestamp, múi giờ, nguồn và phép kiểm; sửa nếu xác minh
> được lỗi, không suy đoán». Đã xác minh: «(tạo 15:43 thứ Hai)» là chữ cứng (`_v10800_timetable_selfcheck.py:291`); khoá tuần 07/12 ghi 00:07:09
> (`do_trang_thai_ket_qua_out.txt` (3) + nhật ký nginx: một phiên admin mở /choi đúng giây đó). Loại sửa: **chỉ thông điệp/nhật ký** — phán quyết phép không đổi.

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Chỉ đổi `web/backend/_v10800_timetable_selfcheck.py` (chú thích + thông điệp phép 10 + câu đầu tệp): đọc THÊM `MIN/MAX(locked_at)` của `money_board_lock` (chỉ đọc). Không thêm đường ghi; bảng `v10800_selfcheck_log` vẫn chỉ được ghi một dòng mỗi lượt như cũ |
| 2 | **Giờ cấm (QD-086 C7)** | Không đổi số, không khởi động lại (tệp chỉ chạy bằng một dòng cron 08:10 thứ Hai — dịch vụ không nạp). Cài ngoài 05:00–06:30 · 15:00–18:45 · phút :04–:06 (bộ cài tự từ chối; tên `cai_*.py --cai` ⇒ hook `chan_cai.py` soát) |
| 3 | **Phép kiểm riêng** | `cai_fu454_phep10.py` (không tham số) THU_PHEP10=DAT: trên ảnh chụp DB 07:35, `--khong-ghi` — mã CŨ in «(tạo 15:43 thứ Hai)» · mã MỚI in «(ghi 07/12 00:07:09)» · phán quyết PASS giống nhau (RM-15: mã cũ trượt phép «không có 15:43») |
| 4 | **Điểm dừng** | Dừng nếu: sha tệp máy chủ trước cài ≠ `7a01a5cff2ad3707` · py_compile lỗi · chạy `--khong-ghi` trên máy chủ không ra dòng phép 10 có «(ghi …)» |
| 6 | **Kiểm sau cài (thứ đang phục vụ)** | sha tệp máy chủ = bản sửa · chạy CHÍNH tệp trên máy chủ với `--khong-ghi` (không ghi sổ) ⇒ dòng phép 10 in giờ ghi thật. **Đã chạy tự nhiên (báo riêng):** lượt cron thật 14/12 08:10 |
