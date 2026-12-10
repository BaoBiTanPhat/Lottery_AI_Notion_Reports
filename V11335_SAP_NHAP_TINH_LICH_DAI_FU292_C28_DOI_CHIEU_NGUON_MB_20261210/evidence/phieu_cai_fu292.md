# Phiếu cài FU-292 · KS1708 — cảnh gác tên đài + lịch đài theo thứ (phép C28 bộ tự kiểm 18:05) · 10/12/2026

> Căn cứ: owner 10/12/2026 ~09:45 *«… đặt biệt có sự xác nhập tỉnh … việc đài , thứ, tên đài , tỉnh có sự thay đổi em cần xem kỹ nha em …»* ·
> FU-292 (`MEASURED_BUT_NOT_FIXED`, hạn 15/12 — đo 25/11 V11205: *«chưa nối cron; cổng không thể nổ … phải sửa định nghĩa rồi thử chặn»*) ·
> lời owner 06/12 ~23:55 *«các mục còn lại em tự xử lý được cũng tiến hành luôn»*. Việc này **chỉ thêm phép kiểm đọc**, không đổi số, không đổi chấm,
> không đổi quyền, không đổi giao diện ⇒ không cần ảnh duyệt (QD-086 C4), không thuộc khung «việc đổi số cài sau 18:45».
> Bộ cài: `docs/phien_20261206/chi_thi_1012/cai_fu292.py` (`--cai` · `--sau-cai` · `--go-ve`; không tham số = kiểm trước, chỉ đọc).

## Thay đổi

| tệp (web/backend) | sha bản đang phục vụ | sha bản sửa | đổi gì |
|---|---|---|---|
| `_v20261210_soat_ten_lich_dai.py` | — (tệp mới) | `74e5d6529feb6d88` | hàm `soat()`: tên đài ngoài 41 đài chuẩn + tập đài từng (ngày, miền) lệch lịch theo thứ (14 ngày); không tác dụng phụ khi nạp |
| `_v10900_consistency_guard.py` | `e4b3949c666fc349` | `c52e1ed4ece2b01d` | thêm phép **C28_ten_lich_dai** ngay sau C27 (đọc DB `mode=ro`); không đổi 27 phép cũ |
| `_v11006_ten_dai.py` | `aabe37d6a581ee71` | `3f4f9aca1c27e896` | `--canh-gac` dùng định nghĩa mới (bản cũ không thể nổ: 30 ngày ⊂ 400 ngày); chế độ báo cáo đầy đủ không đổi |

Không khởi động lại dịch vụ: bộ tự kiểm chạy bằng **cron 18:05 thành tiến trình riêng** (`crontab`: `5 18 * * * … _v10900_consistency_guard.py`), dịch vụ
`lottery` chỉ ĐỌC bảng kết quả của nó (`compute_view`); hai tệp còn lại không mô-đun nào của dịch vụ nạp (grep 10/12).

## 6 mục bắt buộc (PRJ-INSTALL-CHECKLIST-001 · QD-097)

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Không route mới, không đổi quyền xem/sửa. Kết quả C28 nằm trong bảng `v10900_consistency_guard` đã có — chỉ hiện ở `/api/admin/consistency-guard` (`require_admin`, khách 401/403 — bộ cài kiểm lại). Không thêm lệnh ghi nào ngoài hàng C28 mà bộ tự kiểm vốn tự ghi. |
| 2 | **Giờ cấm (QD-086 C7)** | Bộ cài tự từ chối trong 05:00–06:30 · 15:00–18:45 · phút :04–:06 (`_v10997_khung_gio.duoc_deploy`) và 19:58–20:30. Dự kiến cài **10/12 trước 15:00**. Không đổi số ⇒ không bắt buộc sau 18:45. |
| 3 | **Phép kiểm riêng từng thay đổi** | `thu_c28.py` (RM-15) — DB tạm 30 ngày: sạch ⇒ OK; «Lâm Đồng» T4 MN · An Giang sang T3 · thiếu Quảng Nam · đài lạ MB ⇒ LECH; «GL» · «Lâm Đồng» CN · «Vĩnh Long» T3 ⇒ không báo nhầm; **bản cũ mù 2/2** ⇒ `THU_C28=DAT · hàm mới 8/8 · C28 8/8 · --canh-gac 3/3`. Trên máy chủ sau cài: `--canh-gac` chạy thật ⇒ `TEN_DAI=DAT` thoát 0; `run_checks()` chạy thật (không ghi) ⇒ đủ **28** `check_id`, C28 `OK`. |
| 4 | **Điểm dừng** | Dừng + gỡ ngay nếu: `py_compile` lỗi · sha tải lên ≠ bản sửa · sha bản giữ ≠ bản đang phục vụ · `--canh-gac` thoát ≠ 0 trên dữ liệu thật (dữ liệu 14 ngày đã soát sạch 10/12) · `run_checks()` Traceback / ≠ 28 hàng / C28 ≠ OK / một phép cũ đổi trạng thái so với lượt chạy thử trước cài · PID dịch vụ ĐỔI (không được khởi động lại) · health ≠ 200 · khách không còn 401/403 · băm 4 bảng khoá (dòng cũ) lệch. |
| 6 | **Kiểm sau cài** | Kiểm thứ **đang phục vụ**: sha 3 tệp trên máy chủ; `--canh-gac` + `run_checks()` chạy **trên máy chủ**; **lượt 18:05 tự nhiên 10/12**: bảng `v10900_consistency_guard` ngày 10/12 có hàng `C28_ten_lich_dai` trạng thái OK, tổng 28 hàng (đọc sau 18:06, chỉ đọc). |
