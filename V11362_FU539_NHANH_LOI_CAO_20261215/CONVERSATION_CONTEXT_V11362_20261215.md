# CONVERSATION_CONTEXT V11362 — đêm 15/12/2026 (04:37 → 05:50)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn |
|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) |

Không có lời owner mới trong khoảng 04:37 → 05:50. Bản này làm phần «thử các nhánh lỗi» của mục FU-539 trong chỉ thị 15/12 (QD-102 «được làm ngay»);
phần «kết quả cào tự nhiên từng miền» chờ lượt 15/12 (đọc 18:50).

## Agent đã làm gì

1. Đọc chữ chỉ thị (dòng 41 · 44 bài TanPhatAI + mục FU-539) ⇒ câu hỏi là **hệ** làm gì ở từng nhánh (ghi gì / không ghi gì / cảnh báo ai / lượt
   sau), không phải bộ chọn trả gì — 539c3 (V11347) đã thử riêng bộ chọn và vòng chờ.
2. Đọc mã đường cào: `_run_auto_update` (vòng chờ 30 lượt, ba nhánh không đủ: không kết quả · thẻ thiếu ô · thiếu đài), chuỗi verify → chạy lại model
   miền D → chuỗi AI miền sau, cổng thượng nguồn của cron dự phòng, lượt bù khi khởi động lại, H2 đã nghỉ.
3. Viết `chi_thi_1512/fu539/thu_dau_cuoi_539.py`: chép thư mục mã ra thư mục tạm, mỗi ca một tiến trình con, khoá mạng, DB rỗng theo lược đồ production,
   nguồn giả từ bộ đọc thật trên trang thật 12/12, đồng hồ giả, sổ gọi thay verify / chuỗi AI / Excel; cổng thượng nguồn · cron dự phòng · D7 chạy thật.
4. Chạy 14 ca (N0 · A1 · A2 · B1 · B2 · C1 · C2 · D1 · D2 · E1 · F1 · F2 · G1 · H1) — `THU_DAU_CUOI_539=DAT`.
5. Đếm chỗ đọc các dấu nhật ký / bảng (main.py · web/frontend · D7 · hook đầu phiên · bộ kiểm đầu phiên).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   `DOI_CHIEU_539=KHOP`.
7. Đối chiếu số dòng trích trong báo cáo bằng grep (`scheduler.py` 1414 · 1552 · 1571 · 1717 · 1729 · 1806 · 1857 · 1871 · 2029 · 5506 · 5513–5516 ·
   5566 · 8258 · 8380–8402; `scraper.py` 58–73 · 994).

## Vấp ở đâu

- Lần chạy đầu khoá cả kết nối nội bộ ⇒ vòng lặp asyncio trên Windows không khởi được ⇒ 14/14 ca lỗi. Sửa: chỉ cho <máy chủ> / localhost.
- Lần chạy thứ hai dựng DB bằng `init_db()` ⇒ thiếu cột `daily_stats.mn_verified` (cột có trên máy chủ nhưng `init_db()` không tạo) ⇒ ca bình thường
  không gọi chuỗi (kết quả SAI, nhìn như «đúng thiết kế»), ca A2 khoá DB lúc D7 ghi. Sửa: dựng lược đồ từ bản chụp production + đối chiếu máy chủ.
- Bản chụp DB máy dev cũ (manifest đồng bộ 12/12 19:02 — quá 6 giờ) — chỉ lấy **cấu trúc** bảng, không lấy dòng nào; lược đồ đã đối chiếu máy chủ khớp ⇒ không vi phạm RM-01 về số liệu.
- Soát chéo lúc viết báo cáo: bước D7 báo «ghi AI_RUN_NOT_STARTED CRITICAL» nhưng dòng tổng kết `system_alerts` của cùng ca lại «KHÔNG dòng nào».
  Nguyên nhân ở **bộ thử**: `D7.ghi()` không tự commit (hàm `main` của D7 commit), bộ thử đóng kết nối mà không commit ⇒ dòng bị huỷ. Sửa (thêm
  commit như `D7.main`) + chạy lại 14 ca 05:21 → 05:25: chỉ khác 6 ca A2 · B2 · C1 · C2 · D1 · D2 nay có dòng `AI_RUN_NOT_STARTED` CRITICAL trong
  `system_alerts` (+ mã lượt ngẫu nhiên); mọi dòng khác giữ nguyên. D7 trên máy chủ không bị ảnh hưởng.
- Đối chiếu sha lần đầu báo lệch `vn_timezone.py` · `excel_updater.py` — thêm sha bỏ ký tự CR ⇒ chỉ khác xuống dòng.
- Bản nháp báo cáo gọi chữ «B-STRICT policy …» là «chú thích» — thật ra là dòng nhật ký trong mã (`scheduler.py:5513–5516`) ⇒ sửa trước khi ghi.
- `draw_availability_daily.notes` bị lượt ghi sau đè ⇒ máy chủ không còn dòng `no_result_after_retry` — không dùng được làm bằng chứng «chưa từng cào hỏng».

## Kết quả cổng

| cổng | kết quả |
|---|---|
| `fu539/thu_dau_cuoi_539.py` (chạy lại 05:21 → 05:25 sau khi sửa commit D7) | `THU_DAU_CUOI_539=DAT` · 14/14 |
| đối chiếu máy chủ chỉ đọc (kho riêng) | `DOI_CHIEU_539=KHOP` |
| ghi tài liệu `ghi_tai_lieu_v11362.py --ghi` | `GHI_TAI_LIEU_V11362=XONG` · bốn mặt · governance_seq 674 · mục treo 6 · quá hạn 0 |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất · không điều mới nào thiếu mặt |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không quyết định nào trôi (1 phép không kết luận được — DB máy dev cũ, RM-01) |
| `kiem_qd102.py` · `--thu-chan` | `KIEM_QD102=DAT` · `THU_CHAN_QD102=DAT` 8/8 |
| bộ lọc công khai (so bản riêng ↔ công khai, bỏ CR) | báo cáo + ngữ cảnh: 2 dòng vận hành máy chủ được che · địa chỉ nội bộ được che 2 chỗ · tệp kết quả bộ thử khác 0 dòng |
| `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` (bản công khai) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` |
| cổng báo cáo ① toàn dải · ② `V11362` | ① 397/436 đạt + 39 bản nợ di sản miễn trừ · ② 1/1 |
| commit | riêng `71fe8e5` · công khai `ee348cf` |
