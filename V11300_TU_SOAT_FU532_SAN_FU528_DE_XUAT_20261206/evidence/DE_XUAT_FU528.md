# FU-528 — /choi sau giờ xổ hiện nhãn khuyến nghị TÍNH LẠI, khác nhãn ĐÃ KHOÁ trước giờ xổ · đề xuất CHỜ OWNER (chưa cài)

> 06/12/2026 tối · TanPhatAI (bài dán ~21:40): «Theo dõi FU-528 riêng». Chỉ đọc / bản chép — không đổi mã chạy.

## Gốc (đọc mã)

`web/backend/_v10759_money_board.py` (máy chủ = kho, sha `d2d6b52b2f68ae5a`): `compute_board()` — hàm route `/api/admin/money-board` gọi — tính nhãn
(CHƠI / CÂN NHẮC / NGHỈ) + mức vốn từ chuỗi phong độ **đã gồm kết quả hôm nay** mỗi lần trang tải. V11210 (FU-455) chỉ sửa SỔ: còn trước CUTOFF
(MN 16:00 · MT 17:00 · MB 18:00) thì chép nhãn vào `money_board_verdict_lock`; `snapshot()` đọc lại bảng khoá. Trang /choi thì vẫn hiện nhãn tính lại.

## Đo (phát lại hàm thật trên bản chép, đồng hồ giả 21:00 từng ngày)

`do_fu528.py` — bản chép DB đồng bộ 06/12 18:40; mỗi ngày D **cắt mọi dòng sau D** ở 193 cặp bảng × cột ngày rồi gọi `compute_board(60, 30)` lúc 21:00.
Kiểm chuẩn: ca đã biết MT 05/12 (khoá CÂN NHẮC 16:56, trang 21:00 hiện NGHỈ — V11289) **tái hiện** (lượt đầu không cắt dữ liệu sau D thì KHÔNG tái hiện
⇒ đã bỏ, không dùng số của lượt đó).

| | kết quả (07/11 → 06/12; bảng khoá có từ 28/11 ⇒ 27 miền-ngày) |
|---|---|
| nhãn trang 21:00 **khác** nhãn đã khoá | **13/27** — MT 9 · MB 4 · MN 0 |
| kiểu đổi | CÂN NHẮC → NGHỈ 4 · NGHỈ → CÂN NHẮC 4 · CHƠI → CÂN NHẮC 3 · CHƠI → NGHỈ 2 |
| mức vốn khác | 13/27 (vd khoá «Full 50 điểm» → tối hiện «Nghỉ hôm nay») |
| hôm nay 06/12 (đúng thời điểm, không cần cắt) | MT khoá **NGHỈ** 16:59:22 · trang 21:00 hiện **CÂN NHẮC** |

## Đề xuất (bản sửa ở `staging/_v10759_money_board.py`, diff `staging/_v10759_money_board.diff` — thêm 18 dòng)

Qua CUTOFF của miền và có dòng khoá ⇒ `compute_board` trả **nhãn + mức vốn đã khoá** (`verdict`, `stake`) + `verdict_khoa_luc`; nhãn tính lại giữ ở trường
riêng `verdict_tinh_lai_sau_xo` (trang không đọc). Trước CUTOFF: y hệt bản đang chạy (vòng lặp bỏ qua). Không đổi số, khoá số, cách chấm, sổ log.
Phát lại bằng bản sửa (`do_fu528.py --ban-sua`): khác **0/27** · MT 05/12 hiện CÂN NHẮC = khoá ⇒ `DO_FU528=DAT`.

## Cần anh quyết + cài

- Đây là đổi **giá trị hiển thị sau giờ xổ** trên /choi (bố cục giữ nguyên) ⇒ xin anh duyệt (QD-086 C4); muốn thêm chữ nhỏ «khoá lúc 16:56» cạnh nhãn thì
  em dựng thêm ảnh.
- Đổi mã máy chủ ⇒ cài phải **khởi động lại dịch vụ `lottery`** (so PID trước/sau), ngoài giờ cấm (QD-086 C7), theo phiếu 6 mục (`PRJ-INSTALL-CHECKLIST-001`):
  quyền (không thêm lệnh ghi; chỉ đọc bảng khoá) · giờ cấm · phép kiểm (`do_fu528.py --ban-sua` + kiểm sha) · điểm dừng (Traceback · PID không đổi ·
  route 500 · nội dung 4 bảng khoá đổi) · gỡ về (chép lại bản `d2d6b52b…` + khởi động lại, < 2 phút) · kiểm sau cài (sha máy chủ + gọi route thật sau
  CUTOFF: nhãn = dòng khoá). Bộ cài dựng khi anh duyệt.
