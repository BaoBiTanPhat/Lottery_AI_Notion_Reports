# Dòng thời gian PHƯƠNG PHÁP ML (lstm · xgboost · random-forest · meta-learning · smart-ml) — 01/2026 → 06/12/2026

> Dựng 06/12/2026 tối bằng một lượt đọc git + mã + CHANGELOG (tác nhân phụ, chỉ đọc) rồi em **kiểm lại tận nơi** các điểm dùng để kết luận — đánh dấu **✔**
> (kèm cách kiểm). Điểm không dấu = theo mã/tài liệu, chưa kiểm độc lập. Phần số đo (trúng/trượt) ở `PHAN_TICH_ML_AI_GIAI_DOAN.md`.

## Mốc chính

| ngày | commit | việc | miền | bằng chứng |
|---|---|---|---|---|
| ~12–15/02 | (ảnh trong `10a0bb5`) | Model đầu: LSTM v2 (12/02); cây + meta học trên 200 ngày MB (30/07/2025 → 14/02/2026), 28 đặc trưng | cả 3 | `git show 10a0bb5:data/meta_training_MB.csv` |
| 16/03 | `b43ebc9` | Bộ lập lịch đầu tiên có trong git: học lại hằng tuần CN 02:00, cây **200 ngày** ✔ (`days_back=200`, dòng 2629), LSTM 500 ngày ✔ | cả 3 | `git show b43ebc9:web/backend/scheduler.py` |
| 17 → 19/03 | (CL V6.8) | Lượt chạy lại sau kết quả miền trước truyền `include_same_day_cross=True` + LSTM cộng **+0,05** cho đuôi giải ĐB miền vừa xổ ✔ (`lstm_predict.py:188-203`); hiệu lực từ 19/03 | MB (sau MT) · MT (sau MN) | CL:42941-43017 |
| 22/03 | (v7.9.2) | Mọi dự đoán lưu cắt còn 2 số (trước đó dòng SKIP giữ 5–10 số) | cả 3 | `database.py:2462-2464` |
| 29/03 | (V9.2) | `training_history` bắt đầu ghi ✔ (dòng đầu 29/03 02:03) | cả 3 | DB |
| 04–05/04 | `06fb9a6` | Nhãn lượt theo pha `rerun_post_mn` / `rerun_post_mt` ✔ (từ 05/04 trong DB) | MB · MT | DB `run_source` |
| 10/05 → 31/05 | `74e9406` | Lượt học lại tuần **hỏng 17/05 · 24/05 · 31/05** ✔ ⇒ model đứng ở bản 10/05 suốt 3 tuần; 31/05 học tay `_retrain_all` 300 ngày + guard 06:30 (model cũ > 8 ngày thì học) | cả 3 | DB `training_history` (FAILED) · CL:25171-25183 |
| 14/06 · 21/06 · 28/06 · 12/07 | — | Học lại tuần hỏng tiếp ✔ (guard đỡ) | cả 3 | DB |
| **02/07** | `0887800` | **MT thôi chạy lại sau MN** ⇒ ML MT = lượt sáng, dữ liệu tới hôm trước ✔ (DB: giờ tạo 16h → 04h từ 02/07) | **MT** | `scheduler.py:6128-6135` · DB |
| 15/07 | `c8fad4e` | Học lại tuần chuyển sang tiến trình riêng `_v10646_retrain_guard.py --force` ✔ — luôn 300 ngày + LSTM; chạy được đầu tiên 19/07 | cả 3 | `git show c8fad4e` |
| 31/07 | `3470aec` | Lượt ML sáng 04:00 → 05:00 (vẫn dữ liệu hôm trước) ✔ (DB: 04h → 05h từ 01/08) | cả 3 | DB |
| 02/08 | `7a44c3c` | `training_history` ghi đủ auc · old_auc · samples (cây 2.400 · LSTM 100 = phần chấm) ✔ | cả 3 | DB |
| 13/09 | `486dcfb` | Chụp checkpoint trước mỗi lần học; trọng số học đóng băng (QD-079) — chỉ ảnh hưởng đặc trưng lúc dự đoán trước V11222 | cả 3 | `_v10646_retrain_guard.py:99-117` |
| 03/11 · 12/11 · 20/11 · 25/11 · 30/11–01/12 | sửa ở `d9df0ee` | FU-506: backtest trọng số thay hàm chấm của cả tiến trình ⇒ đặc trưng ML chính thức tính bằng trọng số miền khác | cả 3 | CL:1446, 1522 |
| **02/12** (MB từ 17:30; MN/MT từ 03/12 05:00) | `d9df0ee` | **V11222**: một hàm dựng đặc trưng dùng chung cho học + dự đoán (trước đó lệch 15 cột) ✔ · LSTM hết rò đáp án lúc học ✔ · học lại CHỈ LSTM | cả 3 | CL V11222 (dòng 1435-1460) |
| 06/12 02:00 | — | Học lại tuần đủ 4 model ✔ | cả 3 | DB |

## Cách học (mọi giai đoạn) ✔

- Cây (`ml_models.py:151-166`, `meta_learner.py:160-163`) và LSTM (`lstm_model.py:82-86`) tách theo thời gian: học **80% cũ nhất**, 20% mới nhất để chấm AUC,
  rồi **lưu luôn** model học trên 80% — phần 20% mới nhất (~60 ngày với cây · 100 ngày với LSTM) không bao giờ vào model.
- Đầu vào cùng ngày: `_ADJACENT_REGIONS = {'MN': ['MT'], 'MT': ['MN','MB'], 'MB': ['MT']}` (`meta_data_collector.py:133-137`) + chốt thứ tự xổ (V10667)
  ⇒ MB chỉ lấy **MT** ngày D (một đặc trưng `cross_region_momentum` trên 28); MN không bao giờ lấy ngày D; MT (thời chạy sau-MN) lấy MN ngày D.
  Lượt chạy lại MB truyền `include_same_day_cross=True` (`scheduler.py:6320-6333`).

## Kỷ nguyên ML của MB

| kỷ | thời gian | đặc điểm |
|---|---|---|
| E0 | 08/02 → 18/03 | ra mắt; dữ liệu hôm trước; danh sách rộng; chạy bù nhiều |
| E1 | 19/03 → 09/05 | lượt cuối ~17:30 có MT(D); LSTM chép đuôi ĐB MT; 2 số từ 22/03; học tuần 200 ngày |
| E2 | 10/05 → 14/07 | vận hành trục trặc: model đứng 10/05 → 31/05, học lại hỏng nhiều tuần |
| E3 | 15/07 → 02/12 | học tuần 300 ngày ổn định; phương pháp còn lệch đặc trưng như E1 |
| E4 | 02/12 17:30 → nay | đặc trưng học = dự đoán; LSTM hết rò; luật cộng mỏ trên smart-* tắt từ 03/12 18:46 |

**Chung E1–E4 của MB:** cây học bằng dữ liệu hôm trước nhưng lúc dùng có MT(D) — lệch ý nghĩa đặc trưng; LSTM MB = đuôi giải ĐB MT cùng ngày **26–30/30 ngày
mỗi tháng từ 04/2026** ✔ (đo DB: `do_lstm_vong_db_out.txt`).

## Đính chính kèm theo (đã kiểm ✔)

- **V11296 viết sai** «model MB đọc toàn bộ giải MN+MT ngày D (`meta_data_collector.py:205-260`)» — đúng là **chỉ MT** (bảng trên). Đã chèn đính chính tại chỗ.
- `CHANGELOG` V11150 (dòng 5423-5424) «`include_same_day_cross` … production không truyền» — mã truyền `True` ở mọi lượt chạy lại MB; CHANGELOG dòng 15022 đã ghi
  đúng từ trước. `docs/CURRENT_TRUTH_SSOT.md:6185` «làm lại 17:30 `rerun_post_mt` với MN+MT cùng ngày» — lượt 17:30 của MB chỉ có MT(D).

## Câu hỏi còn mở (không trả lời được từ kho)

Lượt học lại tuần có chạy trên máy chủ 15/02 → 22/03 không · tham số Optuna có từng được dùng trên máy chủ không · ngày guard học lại tháng 6–7 (bảng
`ml_retrain_guard_log`) · lỗi FU-506 có xảy ra trước tháng 11 không · những ngày trước 01/09 MT dò thiếu (MB giữ bản sau-MN).
