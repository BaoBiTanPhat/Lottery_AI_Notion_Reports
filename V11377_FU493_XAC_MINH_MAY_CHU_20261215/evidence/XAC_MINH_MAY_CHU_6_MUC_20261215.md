# FU-493 · Xác minh CHỈ ĐỌC trên máy chủ 6 mục còn lại của sơ đồ phụ thuộc model → FINAL (15/12/2026 ~22:23)

Nguồn câu hỏi: `hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` §5, mục **1 · 2 · 3 · 4 · 5 · 12**. Sáu mục còn lại (6 · 7 · 8 · 9 · 10 · 11) đã xác minh
bằng mã ở `hoc_lai/XAC_MINH_MA_6_MUC_20261215.md`. Đầu ra máy: `xac_minh_may_chu_6_muc_out.txt`. Bộ đọc (`xac_minh_may_chu_6_muc.py`) mở kết nối máy chủ nên
chỉ nằm ở kho riêng. DB mở chế độ chỉ đọc. Bộ đọc không ghi tệp nào trên máy chủ, không khởi động lại gì. Tầng: `RUNTIME_READ` (đọc thứ đang phục vụ).

| # | câu hỏi | trả lời | hệ quả |
|---|---|---|---|
| 1 | mã trên máy chủ có giống mã trong kho không | **20/20 tệp khớp băm** (bỏ CR): 11 tệp sơ đồ nêu + 8 tệp em dẫn khi xác minh (`_v10640_official_perslice_override.py` · `_materialize_experimental_preview_shadow.py` · `_retrain_all.py` · `_v10952_training_journal.py` · `_v11184_retrain_an_toan.py` · `_v10883_official_connector.py` · `ml_predict.py` · `meta_predict.py`) + `web/frontend/du-doan.html` | mọi kết luận đọc mã của sơ đồ V11370, của `XAC_MINH_MA_6_MUC` và của biên bản học lại thật V11376 **áp được cho bản đang chạy** (tầng nâng từ «mã kho» lên «mã kho = mã đang phục vụ») |
| 2 | công tắc bộ nối official V10883 | bảng thiết lập **không có dòng nào** ở nhóm `official_connector` ⇒ `read_switch` trả `OFF` cho cả ba miền (`_v10883_official_connector.py:119-127`) | bộ nối V10883 **không cắm** ở miền nào; nhánh `_apply_connector` (`main.py:10404`) không đổi xếp hạng |
| 3 | giờ thật của các lượt | `free_predict_time = 05:00` (lượt ML buổi sáng) · `ai_predict_mn_time = 05:15` · `ai_predict_mt_time = 16:42` · `ai_predict_mb_time = 17:42` · `retrain_day = sun` · `retrain_time = 02:00` · `weight_optimizer_time = 03:00` · `daily_eval_time = 20:00` | **giờ thật khác giá trị mặc định trong mã** (mặc định 04:00 / 04:15). Xem ghi chú «04:00» bên dưới |
| 4 | combo-super MN có chạy trước khi ML MN có dòng không | 15/15 ngày (01/12 → 15/12): dòng ML MN tạo **05:00:08 → 05:00:16**, combo-super MN **05:15:39 → 05:17:18** ⇒ **combo luôn chạy sau dòng ML cuối** (khoảng 15 phút). smart-ml / smart-ensemble tạo cùng lượt ML (05:00:06 → 05:00:13) | combo-super MN (đọc câu trả lời đã lưu, V11222) **thấy đủ** dòng ML cùng ngày trong 15 ngày đo. Ngày lượt ML bị huỷ thì combo vẫn chạy 05:15 với AI thôi (sơ đồ §3) |
| 5 | guard học lại 06:30 có trong cron máy chủ không | **có**: `30 6 * * *` chạy `_v10646_retrain_guard.py` **không** `--force` (chỉ học lại khi model cũ quá ngưỡng). Crontab có 25 dòng chạy; job tuần `_v10648_weekly_guard.py` 07:00 đã tắt (QD-095 A, 04/12) | nếu cài D3, bản D3 cũng chạy lúc 06:30 mỗi ngày như lưới đỡ. Trong 10 tuần đo, lưới này **không học lại lần nào** (mục 12: mọi khung học lại đều là Chủ Nhật 02:00 hoặc lượt tay 02/12) |
| 12 | có lượt dự đoán nào chạy **trong** lúc học lại không | 11 khung học lại trong 10 tuần (lấy từ `training_history`; dòng có `nguon` là giờ VN, dòng `nguon` rỗng cộng 7 — §55). Mỗi khung mở rộng 5 phút về trước: **0 dòng `predictions` · 0 dòng `final_bundles`** tạo trong khung. 10 khung Chủ Nhật 01:55 → 02:03, 1 khung lượt chỉ-LSTM 02/12 09:25 → 09:31 | trong 10 tuần đo **không có** lượt dự đoán nào đọc tệp model lúc đang ghi. Khung học lại (~8 phút) cách lượt ML 05:00 ba tiếng |

## Ghi chú «lượt 04:00» trong sơ đồ V11370

Sơ đồ V11370 và các tài liệu sau đó (kể cả biên bản học lại thật V11376) gọi lượt ML buổi sáng là **«lượt 04:00»**. Đó là **tên trong mã**:
nhật ký ghi «ABORTING 04:00 batch» (`scheduler.py:6805-6812`), sổ model ghi khung `04:00_all_regions`, giá trị mặc định là `'04:00'`
(`scheduler.py:8657`). **Giờ chạy thật là 05:00** theo thiết lập `free_predict_time` (mục 3), khớp giờ tạo dòng ML 05:00:0x (mục 4). Combo-super MN
sơ đồ ghi «mặc định 04:15», giờ thật **05:15**.

Sơ đồ đã tự đánh dấu giờ thật là chưa xác minh (§5 mục 3 · mục 4). Mọi kết luận về **cơ chế** vẫn giữ nguyên: thiếu / hỏng tệp ML ⇒ huỷ cả lượt ML
buổi sáng của ba miền; combo MN chạy sau. Chỉ **nhãn giờ** đổi: đọc «lượt 04:00» là «lượt ML buổi sáng, chạy thật 05:00». Không quyết định nào
dựa trên giờ 04:00: khuyến nghị «D3 + D4 trước Chủ Nhật 20/12 02:00» dựa trên giờ học lại 02:00, đã đúng (mục 3).

## Tổng hợp 12/12 mục

Cả 12 mục «chưa xác minh» của sơ đồ đã có câu trả lời: 6 bằng đọc mã (nay biết mã kho = mã đang phục vụ) + 6 bằng đọc máy chủ chỉ đọc. Ba mục đổi
hiểu biết:

- **mục 7:** MB_WATCHDOG không sửa được bundle MB thiếu;
- **mục 10:** model hỏng là «chuyên gia» MN đổi được bạch thủ MN;
- **mục 3:** giờ thật 05:00 / 05:15, không phải 04:00 / 04:15.

Không mục nào làm đổi khuyến nghị D3 + D4.
