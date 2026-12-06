# PHIẾU CÀI — Q3 · FU-530 «thứ tự vùng giao smart-* xác định» (PRJ-INSTALL-CHECKLIST-001) — SOẠN SẴN, CHƯA CÀI

> Chỉ cài khi anh duyệt bằng mã QD (đổi số official: phiếu smart-ml / smart-ensemble — 2/10 phiếu FINAL). Phiếu đủ 6 mục; thiếu một mục thì không cài.

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Chỉ đổi 2 dòng trong `web/backend/scheduler.py` (`_run_smart_ensemble_inner` · `_run_smart_ml_ensemble_inner`): `list(set & set)` → `sorted(…, key=(tổng hạng hai danh sách, số))`. Không thêm đường ghi, không đổi route, không mở dữ liệu admin, không đổi quyền xem/sửa. Phần xen kẽ theo WR phía sau giữ nguyên |
| 2 | **Giờ cấm (QD-086 C7)** | Cài **sau 18:45** (việc đổi số), tránh phút :04–:06; không cài 05:00–06:30 và 15:00–18:45 giờ VN. Hiệu lực từ lượt MN 05:00 hôm sau |
| 3 | **Phép kiểm riêng** | `docs/phien_20261206/q3/thu_xac_dinh.py` — đúng hai hàm thật, 5 khoá băm × 90 miền-ngày: bản sửa **0 lượt** đổi theo khoá; mã cũ **> 0** (RM-15: đạt trên mã mới, trượt trên mã cũ) |
| 4 | **Điểm dừng** | Dừng và gỡ ngay nếu: Traceback trong nhật ký dịch vụ sau restart · PID không đổi · `/api/health` ≠ 200 · lượt MN 05:00 không có dòng smart-ml / smart-ensemble · băm 4 bảng khoá lệch bất thường |
| 5 | **Gỡ về** | Giữ nguyên tệp `scheduler.py` cũ (sha bỏ CR `9dbf20941b62bb94`) trên máy dev và máy chủ TRƯỚC khi chép bản sửa → gỡ = chép lại tệp cũ + khởi động lại dịch vụ + so PID trước/sau; ~2 phút (đường dẫn và lệnh cụ thể ở dòng dưới bảng — chỉ kho riêng) |
| 6 | **Kiểm sau cài (thứ đang phục vụ)** | sha (bỏ CR) `scheduler.py` trên máy chủ = `ea5c83ac4e22193a`; lượt MN 05:00 hôm sau: `analysis_text.overlap` của smart-ml / smart-ensemble xếp đúng khoá K1 (tổng hạng, hoà theo số) — kiểm trên dòng thật, không trên bản trong kho |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

Bản sửa: `docs/phien_20261206/q3/staging/scheduler.py` (dựng bằng `dung_ban_sua.py`, đổi đúng 2 dòng) · khác biệt: `staging/scheduler.diff`.
Tác động đã đo (V11291, cùng khoá K1): so FINAL đã công bố BT 15/90 · lô 2 19/90 · ≥ 1 thẻ 31/90 (06/11–05/12) — không chấm trúng/trượt (QD-085 G1).
