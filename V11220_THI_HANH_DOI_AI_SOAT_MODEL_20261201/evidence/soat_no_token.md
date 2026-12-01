# Soát model không gọi token — cách chạy và dòng số liệu (nhánh soát chỉ đọc, 01/12/2026)

> Tầng (RM-12): `REPORT_PROVEN` — báo cáo của nhánh soát (agent con) đọc mã + DB/tệp VPS `mode=ro`; hai phép thử chạy model thật trên VPS trong bộ nhớ với
> đầu vào mô phỏng (không ghi tệp). Agent chính tự kiểm lại trong mã: `lstm_data_builder.py:236` (`label.sum()` trong đặc trưng) và `lstm_predict.py:227`
> (ô 16 = 0 lúc dự đoán). Script tái lập: `soat_no_token/lstm_skew_probe.py` · `soat_no_token/tab_skew_probe.py`.

## (a) Giải thích

**Khung chung.** Mỗi miền có một bộ model riêng. Model không tách theo đài hay theo thứ; thứ trong tuần chỉ là một chỉ số đầu vào. Câu model học là: "kỳ tới
số XX có về lô ở bất kỳ giải nào, bất kỳ đài nào của miền không?". Vì gộp các đài, mức "về" tự nhiên chênh nhau: MN ~43%, MT ~35%, MB ~24%. Mỗi model ra
một danh sách nhưng hệ chỉ lưu 2 số đầu: số thứ nhất là bạch thủ, cả hai là song thủ — đúng 2 số này đi bỏ phiếu vào total.
(PRJ-SELECTION-WINDOW-001 — ghi rõ loại số: mọi «30 ngày» / «300 kỳ» / «500 kỳ» trong mục (a) là ĐỘ DÀI DỮ LIỆU ĐẦU VÀO của model, không phải cửa sổ chấm hiệu quả; phần này không có tuyên bố lợi thế nào.)

**Meta-learning, XGBoost, Random Forest.** Cùng một bảng điểm. Mỗi sáng công thức thống kê 30 ngày (tần suất, gan, xu hướng, thứ) lọc 20 số ứng viên; mỗi số
mô tả bằng 28 chỉ số; model chấm xác suất về, lấy 5 số cao nhất, lưu 2. Khác nhau ở thuật toán: LightGBM · XGBoost (300 cây, sâu 6, lr 0,05) · rừng 500 cây
(sâu 10). Dữ liệu học: 300 kỳ gần nhất × 40 ứng viên = 12.000 dòng mỗi miền. ML không tự tìm số mới — chỉ xếp lại 20 số công thức thống kê đã chọn sẵn.

**LSTM.** Mạng nơ-ron đọc chuỗi (BiLSTM 64×2): bảng 100 số × 30 kỳ gần nhất + 28 chỉ số tóm tắt ⇒ xác suất cả 100 số; lấy 10 số, lưu 2. Cả tháng 11 đều
ra 10 số, chưa lần nào vào chế độ "tự tin" 5 số. Dữ liệu học 500 kỳ.

**Smart-ML (XGBoost + RF).** Lấy 5 số mỗi bên; số trùng lên đầu; phần còn lại xen kẽ theo tỉ lệ thắng 30 ngày (bên hơn > 15 điểm chiếm trước); luật đào
cộng thêm ở chế độ "soft"; lưu 2 số.

**Smart-Ensemble.** Chạy cả 4 model, chọn 2 model có tỉ lệ bạch thủ 30 ngày cao nhất rồi gộp như Smart-ML. Tên "Meta+LSTM" nhưng từ 01/09 thực tế ghép 6
cặp (lstm+rf 82 · meta+lstm 71 · meta+rf 45 · xgb+rf 31 · lstm+xgb 27 · meta+xgb 20). Có lỗi nhãn (D3).

**combo-super · combo-no-token.** combo-super tự chạy lại 4 ML trong bộ nhớ rồi trộn với AI (soát riêng — `soat_combo.md`); combo-no-token vẫn chạy và đo
nhưng không bỏ phiếu.

**Số liệu đi vào thế nào.**
- Ghi kết quả: 16:30 · 17:30 · 18:30 cào MN · MT · MB từ 3 trang (minhngoc · xskt · xosodaiphat); chỉ ghi khi đủ đài + đủ giải, chưa đủ thử lại tối đa 30 lần.
- Dự đoán hằng ngày: 05:00 sáng, 7 lượt model cho 3 miền bằng dữ liệu tới hôm qua; MB dự đoán lại sau khi MN và MT về (bản cuối 17:30 dùng số đề MT cùng ngày).
- Học lại hằng tuần: Chủ nhật 02:00, 12 model (4 loại × 3 miền) học lại trên cửa sổ trượt; từ 06/09 13/13 Chủ nhật thành công, gần nhất 29/11 02:00:43–02:03:29.
  Lưới đỡ 06:30 chỉ học lại nếu model quá 8 ngày tuổi (92 lần bỏ qua, 0 lần phải học lại).
- Không có học trong ngày: chỉ đổi dữ liệu đầu vào và trọng số bỏ phiếu (tính lại từ tỉ lệ trúng 14–30 ngày).
- Trọng số thống kê đứng yên từ 13/09 (bộ tối ưu chạy Chủ nhật 03:00 nhưng cổng QD-079 chưa lần nào cho ghi).
- Chất lượng: AUC lần học 29/11 trong 0,47–0,56 (0,5 = tung đồng xu) — khớp kết luận QD-085.
- Lượng dữ liệu: MN 7.756 dòng / 2.498 ngày · MT 5.762 / 2.498 · MB 2.477 / 2.477 (01/01/2020 → 01/12/2026).

## (b) Bằng chứng (trích)

| Khẳng định | Bằng chứng | Trạng thái |
|---|---|---|
| Lịch 05:00 (mặc định mã 04:00) | `app_settings.free_predict_time=05:00`; `scheduler.py:8373-8381, 6629-6711` | SỐNG |
| Cào 3 nguồn, kiểm đủ đài + đủ giải | `scheduler.py:8314-8339, 1462-1482`; `scraper.py:922-928`; `database.py:2370` | SỐNG |
| Mỗi miền 1 model; nhãn = số về lô ở mọi đài | `meta_data_collector.py:85-115, 426` | SỐNG |
| Tham số XGB / RF / LGBM; không có tham số Optuna | `ml_models.py:218-233, 269-278`; `meta_learner.py:212-242` | SỐNG |
| Dữ liệu học 300 kỳ × 40 = 12.000 dòng | `_retrain_all.py:34`; `meta_data_collector.py:476, 353-360` | SỐNG |
| LSTM 500 kỳ, BiLSTM 64×2, dừng sớm theo tập kiểm | `_v10646_retrain_guard.py:144`; `lstm_model.py:33-44, 202-228` | SỐNG |
| Phục vụ: 20 ứng viên → 5 (LSTM 10) → lưu 2 | `statistical_analyzer.py:839-842`; `ml_predict.py:33, 85-88`; `lstm_predict.py:322-334`; `database.py:2463-2464` | SỐNG |
| Học lại CN 02:00 qua tiến trình con; checkpoint giữ 6 bản | `scheduler.py:9108-9117, 8034-8037`; `_v10646_retrain_guard.py:104-156` | SỐNG |
| Bộ tối ưu trọng số không được ghi từ 13/09 | `weight_optimizer.py:554-584`; `learned_weights` 2026-09-13 | CHẠY NHƯNG BỊ CHẶN |
| `model_daily_eval` 20:20 chỉ để xếp hạng/đo | `scheduler.py:9355-9461` | SỐNG (chỉ đo) |
| Luật đào cộng điểm trong smart-ml/smart-ensemble | `main.py:124, 128`; `scheduler.py:2999-3027, 3326-3352` | SỐNG |
| combo-no-token `output_eligible=False` | `model_registry.py:850-873` | CHẠY, KHÔNG BỎ PHIẾU |

## (c) Lỗi

- **D1 — CAO · LSTM rò đáp án lúc học, lúc dự đoán nhận đầu vào khác.** Học: `lstm_data_builder.py:236` đưa `label.sum()` (số đuôi về của chính ngày đích)
  vào ô 16; `:267-282` tự tương quan bằng kết quả ngày đích. Dự đoán: `lstm_predict.py:227` ô 16 = 0 (lệch z −10,1 / −5,9 / −16,3 MN/MT/MB); `:257-265` lag1
  luôn = 1 (lệch z +8,4 / +8,5 / +10,2). Phép thử: với đầu vào kiểu dự đoán, Spearman hai ngày liên tiếp 0,44–0,59 → **0,91–0,96**; số #1 trùng hôm qua
  53% / 42% / 77% số ngày so 28% / 13% / 19% ⇒ **gốc của FU-486 «LSTM đứng yên»**. P@10 kiểu dự đoán 0,435 / 0,368 / 0,237 ≈ nền 0,431 / 0,355 / 0,238.
  Sửa đổi số official; không kỳ vọng trúng hơn.
- **D2 — TB–CAO · meta/xgb/rf đặc trưng lúc dự đoán khác lúc học** (`meta_predict.py:141-148` đặt 4 đặc trưng = 0; đặc trưng trễ từ `tail_db` chỉ giải đặc
  biệt; tập ứng viên khác) — 5 số chọn chỉ trùng 1,7–2,7/5 với khi nhận đúng đặc trưng (cận dưới). → FU-489.
- **D3 — TB–THẤP · smart-ensemble so nhãn sai** (`scheduler.py:2962-2971`): từ 01/09 áp ngược 19 lần — 17 đổi top-2, 9 chắc chắn do lỗi; bỏ qua 50 lần — 17
  đổi top-2. → FU-485.
- **D4 — TB · học lại đè thẳng model đang chạy, không cổng so; không seed** (29/11 nhận 3 model MN AUC < 0,5). → FU-493.
- **D5 — THẤP · lưới đỡ 06:30 chỉ xét tệp mới nhất** (`_v10646_retrain_guard.py:68-75`). → FU-493.
- **D6 — THẤP · ngưỡng "tự tin" LSTM cứng từ 12/02** (`lstm_predict.py:41-45`) — 93/93 lượt tháng 11 ra 10 số; nhiều khả năng do D1.

Không thấy lỗi dữ liệu kết quả hay lẫn miền. Mọi sửa D1–D3 đổi số official ⇒ owner duyệt (Câu D). Mục tiêu sửa là tính đúng, không phải tăng tỉ lệ trúng.
**Chưa kiểm được:** phép thử D2 không mô phỏng phần tập ứng viên (con số trùng là cận dưới) · không chạy chính hàm dự đoán production (mở DB chế độ ghi).
