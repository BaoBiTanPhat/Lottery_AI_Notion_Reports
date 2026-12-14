# CONVERSATION_CONTEXT V11344 — 14/12/2026 chiều

## Lời owner (nguyên văn)

- **14/12/2026 ~16:40** (giờ nhận lượt): *"mấy ngày vừa qua có phát hiện gì và đã xử lý final tới đâu rồi em? kiểm dùm anh tỷ lệ model gpt oss ổn nhất không em? riêng model ML ở MT thì không dự đoán lại sau khi verify nạp dữ liệu MN D thì combo super tính như thế nào em?"*
- Trước đó không có lời owner nào từ 12/12/2026 02:35 (*"Xem tiếp dùm anh"* — V11342). Ngày 13/12 không có phiên.

## Agent đã làm gì

1. Chạy kiểm đầu phiên (`_v10920_session_start.py`): 19 mục quá hạn · 4 mục đến hạn hôm nay (FU-531 · FU-524 · FU-496 · FU-534). Chạy `_v10920_decision_ledger.py`: không quyết định nào trôi; 1 phép không kết luận được vì DB local cũ (RM-01).
2. Câu 3 — đọc mã trước: chuỗi sau khi cào MN (`scheduler.py:1708-1766`), hàm chạy lại model (`scheduler.py:6094-6330`, cờ `_V10766_SKIP_MT_REPREDICT = True` ở `:6137`), nguồn của AI MT (`:4208-4223`), combo-super đọc câu trả lời đã lưu (`combo_super.py:1272-1348`).
3. Viết `chi_thi_1412/ty_le_model_va_combo_mt_1412.py` (chỉ đọc DB máy chủ, kho riêng): (A) tỉ lệ bạch thủ + lô 2 số của 10 model × 3 miền so nền từng ngày, 3 AI so trên ngày chung, hai nửa, lệch chuẩn tuần, biên độ 30 ngày trượt, có mặt, so cặp cùng ngày; (A2) mô phỏng chọn bừa 2000 lượt, hạt 20261214; (B) combo-super MT / MB 08 → 14/12 đọc dòng nào; (C) sức khoẻ 12 → 14/12.
4. Thấy claude «30 ngày cuối thiếu 11–12 ngày» và MT 13/12 combo ghi «thiếu câu trả lời gpt-oss» ⇒ viết `chi_thi_1412/soat_claude_thieu_va_combo_1312.py` (kho riêng): claude thiếu 41 miền-ngày, toàn bộ 11/11 → 25/11 (đợt hết tiền API) + 1 dòng rỗng; gpt-oss MT 13/12 hãng trả rỗng sau 177,5 giây ⇒ combo chọn model khác — không phải đua giờ.
5. Làm luôn FU-534 (đến hạn hôm nay, của agent): `chi_thi_1412/kiem_fu534_phep10.py` (kho riêng) ⇒ lượt 08:10 in nhánh «(chưa ghi …)», khoá tuần 14/12 ghi 15:37 ⇒ nhánh đúng; chữ sai «15:43 thứ Hai» hết; n_fail 0 ⇒ `CLOSED_PASS`.
6. Gom phát hiện 10 → 14/12 từ CHANGELOG / commit V11336 → V11343 cho câu 1; sinh bảng 35 mục treo từ `_v10958_fu_reader`.
7. Ghi tài liệu (`chi_thi_1412/ghi_tai_lieu_v11344.py`): bốn mặt, khối FU-534 đóng, FU-531 · FU-524 · FU-496 dời 16/12 (lý do: lượt này trả lời câu hỏi trực tiếp của anh), FU-488 ghi kèm ba chú thích cũ trong `scheduler.py`, dòng sổ tương tác.

## Vấp ở đâu

- Thay chuỗi `TU_X` trúng cả `CT_TU_X` ⇒ lần chạy đầu lỗi cú pháp ở máy chủ; đổi thứ tự thay.
- Bảng combo MT bản đầu không đánh dấu dòng rỗng của gpt-oss MT 13/12 ⇒ thêm «(RỖNG)».
- Điều kiện đóng FU-534 (V11305) chỉ nêu một nhánh chữ; lượt thật đi nhánh còn lại — đọc lại mã phép 10 + giờ ghi khoá tuần để xác nhận.
- Báo cáo nháp trích số dòng chú thích cũ lệch (`:1752` · `:6113`) ⇒ soát bằng `sed -n` / `grep -n`, sửa thành `:1756` · `:6112` · `:6105-6106`.
- Thư mục nháp của phiên đã bị dọn ⇒ bảng mục treo sinh vào thư mục phiên.
- DB local cũ; đồng bộ DB bị cổng giờ cấm chặn theo chữ tới 18:45 ⇒ mọi phép đo chạy thẳng trên DB máy chủ, chỉ đọc.

## Phép chạy

- `python docs/phien_20261206/chi_thi_1412/ty_le_model_va_combo_mt_1412.py` ⇒ `TY_LE_COMBO_MT_1412=XONG`
- `python docs/phien_20261206/chi_thi_1412/soat_claude_thieu_va_combo_1312.py` ⇒ `SOAT_CLAUDE_COMBO_1312=XONG`
- `python docs/phien_20261206/chi_thi_1412/kiem_fu534_phep10.py` ⇒ `FU534_PHEP10=DAT`
