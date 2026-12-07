# PHIẾU CÀI — FU-532b · lịch sử /choi chỉ chấm ✓/✗ khi hệ đã DÒ XONG miền-ngày (PRJ-INSTALL-CHECKLIST-001) — viết 07/12/2026 11:3x, TRƯỚC khi cài

> Căn cứ: owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» kèm bài TanPhatAI (chỉ thị mục 2 · FU-532: «Trước khi xác minh hoặc khi không xác định được
> trạng thái: hiện chờ/không xác định, không hiện trúng hay trượt … Nếu cần mở rộng API hoặc thay thiết kế ngoài phạm vi đã duyệt, trình rõ trước khi thực
> hiện»). Bản sửa **không** mở rộng API (không thêm trường), **không** đổi giao diện (dùng trạng thái «⏳ CHỜ KẾT QUẢ» đã duyệt ở QD-098), **không** đổi số.

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Chỉ đổi `web/backend/_v10877_choi_history.py` (+19 −3 dòng, `staging/choi_history.diff`): đọc THÊM bảng `daily_stats` (chỉ đọc, một cột cờ). Không thêm đường ghi, không đổi route (`/api/admin/choi-history` vẫn `require_admin`), không mở dữ liệu cho khách — khách vẫn 401 ở `/choi` · lịch sử · bảng vốn |
| 2 | **Giờ cấm (QD-086 C7)** | Không đổi số ⇒ cài được mọi giờ ngoài 05:00–06:30 · 15:00–18:45 · phút :04–:06 (bộ cài tự từ chối theo nguồn chung `_v10997_khung_gio`; hook Claude Code `chan_cai.py` chặn lần nữa). Dự kiến 07/12 ~11:4x. Khởi động lại giữa trưa: 08:10 → 15:43 không có job dịch vụ; chạy bù lúc khởi động chỉ xét job lấy kết quả đã qua giờ (sớm nhất MN 16:30) ⇒ không job nào chạy |
| 3 | **Phép kiểm riêng** | `thu_trang_thai_fu532b.py` THU_FU532B=DAT: (A) hàm thật 10 trạng thái × 3 miền — mã MỚI 30/30, mã CŨ 15/30 (trượt đúng ở «về một phần» · «đủ mà chưa dò» · thiếu cờ — RM-15); (B) 90 ngày dữ liệu thật — JSON mới GIỐNG HỆT cũ; (C) tệp choi.html đang phục vụ trong Edge — cũ hiện «10 ✓ TRÚNG» sớm, mới «10 ⏳ · CHỜ KẾT QUẢ»; API lỗi «?» + «Chưa tải được». Kiểm trước trên DB máy chủ (`cai_fu532b.py`, bản chép /tmp): 90/90 dòng 30 ngày giống hệt, tổng tiền giống |
| 4 | **Điểm dừng** | Dừng và gỡ ngay nếu: Traceback trong nhật ký dịch vụ 3 phút sau khởi động · PID không đổi · `/api/health` ≠ 200 · khách ≠ 401 · «Added job» ≠ 19 · nội dung dòng cũ 4 bảng khoá đổi · tệp phục vụ chạy trên DB máy chủ KHÁC bản giữ lại ở bất kỳ dòng nào của 30 ngày |
| 6 | **Kiểm sau cài (thứ đang phục vụ)** | sha tệp trên máy chủ = `0c66d6a036c0876e` · PID mới · health 200 · khách 401 ×3 · tệp ĐANG PHỤC VỤ chạy trên DB máy chủ (mode=ro) = bản giữ lại ở mọi dòng 30 ngày (`--sau-cai`). **Đã chạy tự nhiên (báo riêng):** lượt xổ 07/12 — kiểm sống 18:55 (`fu532/kiem_song_fu532.py --sau-xo`): dòng 07/12 chỉ có ✓/✗ khi cờ dò xong = 1, dấu khớp bộ dò độc lập |

Giới hạn còn lại (nói thẳng): trạng thái «về một phần» 90 ngày qua chưa từng kéo dài quá 4 giây (`chi_thi_0712/do_trang_thai_ket_qua_out.txt`) ⇒ kiểm sống
không bắt được nó trên lượt thật; bằng chứng cho trạng thái đó là phép thử (A)(C). Ngày cũ mà hệ không bao giờ dò xong (90 ngày qua: 0) sẽ hiện «⏳ CHỜ KẾT QUẢ»
mãi — nhãn chung của trạng thái chờ đã duyệt; đổi chữ cho riêng ca đó là đổi giao diện ⇒ phải có ảnh duyệt (QD-086 C4), chưa làm.
