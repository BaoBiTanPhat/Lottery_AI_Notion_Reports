# CONVERSATION_CONTEXT V11361 — đêm 15/12/2026 (04:10 → 05:3x)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn |
|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) |

Không có lời owner mới trong khoảng 04:10 → 05:3x. Bản này làm hai mục của chỉ thị 15/12 (QD-102): «FU-493/F05: ưu tiên báo động lượt kẹt/thiếu
AI» (được làm ngay: dựng + thử trên bản chép, cài theo phiếu) và «Cập nhật một bảng ngắn: việc còn mở, bằng chứng, ai xử lý, cần anh quyết gì».

## Agent đã làm gì

1. Đọc đề xuất D7 trong biên bản F05 §7 và chữ QD-102 (phạm vi «được làm ngay» vs «phải trình riêng») ⇒ D7 = chỉ báo; D6 · D8 không đụng.
2. Soát bộ canh sẵn có (§60): `OFFICIAL_MODEL_MISSING` (chạy lúc kiểm kết quả, sau giờ xổ, không nói nguyên nhân) · `_v10891` · `_v10647` (không đọc
   dấu lượt AI) · bản tin đầu phiên (không đọc `system_alerts`) ⇒ D7 không trùng. Soát trang /monitoring: khối cảnh báo hiện mọi loại.
3. Đọc mã giữa dấu RUNNING và SUCCESS: một đường thoát (chặn trùng) — cũng là ngày thiếu lượt AI ⇒ báo đúng; `FAILED_RETRYABLE` không có chỗ ghi.
4. Viết `web/backend/_v20261215_canh_bao_luot_ai.py` (script đứng riêng, cron) — chọn cách này vì bộ báo trong tiến trình dịch vụ sẽ chết cùng nó.
5. Bộ thử bản chép tổng hợp 16 ca + 4 đột biến (`d7/thu_d7_ban_chep.py`) — đạt.
6. Phát lại DB máy chủ chỉ đọc 29/08 → 14/12 (`d7/phat_lai_d7_may_chu.py`) — 324/324 + 90/90 XONG, 0 báo giả.
7. Thử trên bản chép dữ liệu thật 14/12 tại máy chủ (`d7/thu_d7_du_lieu_that.py`) — lần đầu lộ lỗi ghi trùng hai CRITICAL cho một sự cố; sửa chống trùng
   theo run_id; thêm ca C3 + đột biến tương ứng vào bộ thử bản chép; chạy lại cả ba bộ — đạt.
8. Bộ cài `d7/cai_d7.py` + phiếu `d7/phieu_cai_d7.md`; kiểm trước SẠCH; chạy phép kiểm sau-cài trên trạng thái cũ — TRƯỢT 7/7 (phép kiểm bắt được).
9. **Cài 04:27:38** (ngoài khung cấm; không khởi động lại) — `CAI_D7=DAT`.
10. PLAYBOOK §1 thêm dòng giờ D7 · `kiem_qd102.py` thêm K3 (lease D7 = lease scheduler) · bảng việc mở `chi_thi_1512/BANG_VIEC_MO_20261215.md`.
11. Đọc lượt tự nhiên đầu 05:30 (nhật ký riêng trên máy chủ + `system_alerts`) — kết quả ở REPORT mục 6.

## Vấp ở đâu

- Bộ thử đổi hướng stdout sang `StringIO` ⇒ `reconfigure` lỗi trong script — sửa bằng `hasattr`.
- Lỗi ghi trùng chỉ lộ trên dữ liệu thật: bộ thử tổng hợp ban đầu chạy lại «y nguyên» nên không thấy; dữ liệu thật có dòng nhật ký lưới đỡ 17:55 chen
  giữa hai lượt cron làm câu cảnh báo đổi. Sửa trước khi cài.
- Ô FU-183 trong bảng việc mở: bản nháp ghi «đang chạy theo lịch cũ» — chưa kiểm ⇒ sửa thành «phiên này không kiểm» trước khi ghi (RM-12).
- Hai số dòng trích trong báo cáo nháp lệch (monitoring.html 4648 → 4657; dấu RUNNING/SUCCESS 5584/5717 → 5585/5716) — đối chiếu bằng grep rồi sửa.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| lượt tự nhiên D7 05:30 (`d7/doc_tu_nhien_d7.py --luot 0530`, kho riêng) | `TU_NHIEN_D7_0530=DAT` — `MN: XONG` · 0 Traceback · cron D7 3 · `system_alerts` (12, 20) không đổi |
| ghi tài liệu `ghi_tai_lieu_v11361.py --ghi` | `GHI_TAI_LIEU_V11361=XONG` · bốn mặt · governance_seq 673 · mục treo 6 · quá hạn 0 |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất · không điều mới nào thiếu mặt |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không quyết định nào trôi (1 phép không kết luận được — DB máy dev cũ, RM-01) |
| `kiem_qd102.py` · `--thu-chan` | `KIEM_QD102=DAT` · `THU_CHAN_QD102=DAT` 8/8 |
| bộ lọc công khai (so bản riêng ↔ công khai, bỏ CR) | báo cáo: 2 dòng vận hành máy chủ được che · bảng việc mở: 1 dòng hạ tầng bỏ · `thu_d7_ban_chep_out.txt`: đường dẫn máy dev che · 3 tệp còn lại khác 0 dòng |
| `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` (bản công khai) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` |
| cổng báo cáo ① toàn dải · ② `V11361` | ① 396/435 đạt + 39 bản nợ di sản miễn trừ · ② 1/1 |
| commit | riêng `9ef9ee6` · công khai `3f6f766` |
