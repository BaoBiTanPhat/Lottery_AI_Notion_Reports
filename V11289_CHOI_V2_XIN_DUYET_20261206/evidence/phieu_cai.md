# PHIẾU CÀI — FU-526 · /choi hiện số cược phụ + dấu ✓/✗ (chỉ đổi hiển thị)

> Luật `PRJ-INSTALL-CHECKLIST-001` (QD-097, owner duyệt 06/12/2026 01:05:58). Thiếu một mục = không cài. Phiếu này KHÔNG thay ảnh duyệt (QD-086 C4):
> chỉ cài sau khi owner duyệt `docs/phien_20261206/choi/anh_choi.png`.

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Đổi đúng MỘT tệp tĩnh `web/frontend/choi.html` (bản đề xuất `docs/phien_20261206/choi/choi_de_xuat.html`, sha bỏ CR `9788240ac71f83f6`; bản đang chạy `71814e721927ee24`). Route `/choi` (main.py:16877) vẫn `require_admin` + `no-store`. Trang gọi thêm 4 lệnh **GET** tới đường ĐÃ là admin: `/api/admin/choi-history?days=7` (`require_admin`) · `/api/final-bundle/history?region=MN|MT|MB&limit=1` (`_cong_bundle_admin`, fail-closed). Không thêm POST/PUT/DELETE (danh sách method trước = sau: chỉ POST đăng xuất). Kiểm trước 06/12 01:39: khách chưa đăng nhập ⇒ `/choi` 401 · `/api/admin/money-board` 401 · `/api/final-bundle/history` 401. Không ghi bundle, kết quả, DB. |
| 2 | **Giờ cấm (QD-086 C7)** | Không cài 05:00–06:30 và 15:00–18:45 giờ VN, tránh phút :04–:06 — bộ cài `cai_choi.py --cai` TỰ TỪ CHỐI trong các khung này. Không đổi số ⇒ không bắt buộc sau 18:45. |
| 3 | **Phép kiểm riêng từng thay đổi** | `docs/phien_20261206/choi/kiem_choi.py` ⇒ `KIEM_CHOI=DAT` (K1 chỉ choi.html đổi · K2 38 ca trạng thái × hiển thị trên bản đề xuất và bản cũ · K3 dấu khớp kết quả xổ + trạng thái bộ dò · K4 chỉ thêm GET admin · K5 bản cũ tái hiện ảnh owner · K6 9 kịch bản tải: về ngay / treo 4 giây / về muộn / lỗi mạng / HTTP 500 / bundle rỗng / 401 / bảng vốn lỗi / lượt cũ về muộn) + `THU_CHAN` 12/12 đột biến bị bắt (RM-15) + `kiem_doi_nghich_kq.py` ⇒ `KIEM_DOI_NGHICH_KQ=DAT` (bộ dò độc lập từ prizes_json). |
| 4 | **Điểm dừng** | Dừng và gỡ ngay nếu: sha tệp trên máy chủ sau chép ≠ `9788240ac71f83f6` · máy chủ trước khi cài KHÔNG phải bản cũ `71814e72…` (có người sửa khác) · khách gọi `/choi` / bảng vốn / bundle history KHÔNG còn 401/403 · trang owner mở ra trắng hoặc khác ảnh đã duyệt · số dòng 4 bảng khoá (predictions · final_bundles · lottery_results · model_daily_eval) đổi bất thường trong lúc cài (tệp tĩnh không ghi DB — chỉ chấp nhận lượt máy chạy tự nhiên). |
| 6 | **Kiểm sau cài** | Trên thứ ĐANG PHỤC VỤ: sha `web/frontend/choi.html` máy chủ = bản đề xuất · khách vẫn 401 ở 3 đường · số dòng 4 bảng khoá so trước/sau · owner mở /choi trên điện thoại + máy tính (đăng nhập admin): thẻ hiện số hôm trước có dấu ✓/✗, khối cược phụ có số + dấu + dòng «Cách dò». Kiểm sống thêm sau lượt xổ MN/MT/MB kế tiếp (dấu ⏳ → ✓/✗ sau giờ dò). |

**Không thuộc lần cài này (owner quyết riêng):** 3 càng cho số thứ hai · 3 càng chỉ tính giải đặc biệt · «hai lựa chọn» khác (đổi bộ tạo / bộ dò — đường official);
lỗi có sẵn: sau giờ xổ trang tính lại nhãn khuyến nghị (MT 05/12 hiện NGHỈ dù đã khoá CÂN NHẮC 16:56) — FU riêng.
