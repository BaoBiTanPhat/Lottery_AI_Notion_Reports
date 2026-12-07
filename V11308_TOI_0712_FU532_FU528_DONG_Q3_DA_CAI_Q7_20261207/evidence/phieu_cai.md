# PHIẾU CÀI — Q3 · FU-530 «thứ tự vùng giao smart-* xác định» (PRJ-INSTALL-CHECKLIST-001) — KHOÁ **K1b** (QD-099) · cài tối 07/12 sau 18:45

> **Cập nhật 07/12/2026 12:2x:** owner duyệt nguyên tắc **K1b** ở **QD-099** (chỉ thị 07/12 ~11:13 — «Duyệt nguyên tắc sửa Q3 theo K1b, không hồi tố số đã
> chốt … lập phiếu cài và rollback theo cửa sổ được phép. Báo riêng "đã cài" và "đã chạy tự nhiên đủ ba miền"»). Bộ cài: `cai_fu530.py` (kiểm trước 12:17 ĐẠT —
> máy chủ `9dbf20941b62bb94` = gốc bản sửa, diff đúng 2 dòng K1b). Hai phép thử chạy lại trên mã 07/12: `thu_xac_dinh.py K1b` 0/180 đổi theo khoá băm (mã đang
> chạy 99/180) · `thu_bien.py` ĐẠT — kết quả GIỐNG HỆT 06/12. Bộ cài TỰ TỪ CHỐI khi: ngoài 18:45–23:59 / phút :04–:06 / **19:58–20:30** (đo 07/12:
> bảng đánh giá model ngày D bị ghi lại lúc 20:20 — khởi động lại lúc job chấm 20:00 · 20:20 chạy sẽ cắt ngang) · ngày D chưa đủ smart-* 3 miền (MB phải ở
> lượt `rerun_post_mt`) · chưa đủ bundle ACTIVE 3 miền · lượt đánh giá model 18:45 chưa ghi xong · diff khác đúng 2 dòng K1b (vượt phạm vi QD-099 ⇒ dừng báo).
> Sau cài: sha · PID mới · 19 job · 0 Traceback · khách 401 · **không có dòng predictions mới cho ngày D** (chạy bù không được chạy smart-* cho ngày đã chốt) ·
> nội dung dòng cũ 4 bảng khoá giữ nguyên. Đổi số official: phiếu smart-ml / smart-ensemble (2/10 phiếu FINAL) từ lượt 05:00 08/12.
>
> *(bản soạn 06/12 — giữ nguyên dưới đây)* Chỉ cài khi anh duyệt bằng mã QD và chọn khoá (**K1b** khuyến nghị · K1) — đổi số official: phiếu smart-ml /
> smart-ensemble (2/10 phiếu FINAL). Phiếu đủ 6 mục; thiếu một mục thì không cài. Hồ sơ chọn khoá: `HO_SO_Q3.md` (V11296).

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Chỉ đổi 2 dòng trong `web/backend/scheduler.py` (`_run_smart_ensemble_inner` · `_run_smart_ml_ensemble_inner`): `list(set & set)` → `sorted(…)` theo khoá đã chọn. Không thêm đường ghi, không đổi route, không mở dữ liệu admin, không đổi quyền xem/sửa. Phần xen kẽ theo WR phía sau giữ nguyên |
| 2 | **Giờ cấm (QD-086 C7)** | Cài **sau 18:45** (việc đổi số), tránh phút :04–:06; không cài 05:00–06:30 và 15:00–18:45 giờ VN. Hiệu lực từ lượt MN/MT 05:00 hôm sau (MB: lượt `rerun_post_mt` ~17:30 hôm sau) |
| 3 | **Phép kiểm riêng** | `thu_xac_dinh.py` (hai hàm thật, 5 khoá băm × 90 miền-ngày: bản sửa 0/180 đổi theo khoá; mã cũ 99/180 — RM-15) + `thu_bien.py` (8 ca biên × 2 hàm: đúng đáp án 16/16, mã cũ đổi 6/8 ca) — chạy lại trên đúng khoá được chọn trước khi chép lên |
| 4 | **Điểm dừng** | Dừng và gỡ ngay nếu: Traceback trong nhật ký dịch vụ sau restart · PID không đổi · `/api/health` ≠ 200 · băm `final_bundles` ngày D đổi · lượt 05:00 không có dòng smart-ml / smart-ensemble · băm 4 bảng khoá lệch bất thường |
| 5 | **Gỡ về** | Giữ nguyên tệp `scheduler.py` cũ (sha bỏ CR `9dbf20941b62bb94`) trên máy dev và máy chủ TRƯỚC khi chép bản sửa → gỡ = chép lại tệp cũ + khởi động lại dịch vụ + so PID trước/sau; ~2 phút (đường dẫn và lệnh cụ thể ở dòng dưới bảng — chỉ kho riêng) |
| 6 | **Kiểm sau cài (thứ đang phục vụ)** | **ĐÃ CÀI:** sha (bỏ CR) `scheduler.py` trên máy chủ = bản sửa (K1b `520352c9c1fc068f` · K1 `ea5c83ac4e22193a`), PID mới, `/api/health` 200, băm `final_bundles` ngày D không đổi. **ĐÃ CHẠY TỰ NHIÊN (báo riêng):** lượt 05:00 hôm sau — `analysis_text.overlap` của smart-ml / smart-ensemble xếp đúng khoá (kiểm trên dòng thật, không trên bản trong kho); MB ở lượt `rerun_post_mt` |

Trước khi cài: kiểm ngày D đã đủ dòng smart-ml / smart-ensemble ở cả 3 miền (để lượt chạy bù khi khởi động lại không chạy smart-* bằng mã mới cho ngày đã chốt) và
ghi băm `final_bundles` ngày D. `scheduler.py` trên máy chủ đọc 06/12 15:2x = `9dbf20941b62bb94` (= bản gốc của cả hai bản sửa).

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

Bản sửa: `docs/phien_20261206/q3/staging_k1b/scheduler.py` (K1b) · `staging/scheduler.py` (K1) — dựng bằng `dung_ban_sua.py [K1b]`, mỗi bản đổi đúng 2 dòng.
Tác động đã đo (phản thực tế, so FINAL đã công bố 06/11–05/12): K1b BT 15/90 · ≥ 1 thẻ 30/90 · K1 BT 15/90 · ≥ 1 thẻ 31/90 — không chấm trúng/trượt (QD-085 G1).
