# Kiểm định LSTM · `vn_now()` khi phát lại ngày cũ · lớp cộng đuôi MT vào LSTM MB — 17/12/2026

**Phạm vi:** bài TanPhatAI owner chuyển 17/12/2026 19:16:44 (`../BAI_TANPHATAI_1712_NGUYEN_VAN.md`): bài thứ hai mục 1 · 3 · 4 · 5 và phần LSTM
của bài thứ nhất (H0018). **Không** gồm truy ba ca 17/12, FU-539, VR, FU-496 (phần khác làm).
**Cách làm:** chỉ đọc. Không cài, không khởi động lại, không ghi DB / tệp production, không đổi lịch, không gọi AI, không học lại trên production.
Phép học thử chạy **trong bộ nhớ** trên máy chủ (nice 19, ionice idle, 1 luồng), không ghi tệp; PID dịch vụ và băm 3 tệp `lstm_<R>.pt` đang
phục vụ so trước/sau: **không đổi**.
**Ảnh chụp:** 17/12/2026 19:35–19:50 giờ VN (giờ máy chủ 19:38:04 +07).

**Nhãn (mỗi kết luận một nhãn):** `ĐÃ XÁC MINH` · `CÓ CĂN CỨ LỊCH SỬ — CẦN KIỂM HIỆN TẠI` · `NGHI VẤN` · `CHƯA ĐỦ DỮ LIỆU`.
**Tầng (RM-12):** `MÃ` = đọc mã HEAD 3677134 · `CHẠY THẬT` = đọc trên máy chủ (mã máy chủ = HEAD) + DB · `BẢN CHÉP` = học thử trong bộ nhớ, không phải model đang phục vụ.

**Tái lập:**
```
python docs/phien_20261206/chi_thi_1712/ml_kiem_dinh/doc_may_chu_ml.py          # kho riêng — đọc máy chủ, ra doc_may_chu_ml_out.json
python docs/phien_20261206/chi_thi_1712/ml_kiem_dinh/do_auc_chon_vs_doc_lap.py  # kho riêng — học thử trong bộ nhớ, ra do_auc_chon_vs_doc_lap_out.json (~280 s)
python docs/phien_20261206/chi_thi_1712/ml_kiem_dinh/bang_chuoi_mb.py           # không kết nối — dựng bang_chuoi_mb_out.md từ JSON
```

---

## 0. Bảng kết luận

| # | Kết luận | Nhãn · tầng | Căn cứ (tệp:dòng · số) | Tác động |
|---|---|---|---|---|
| 1 | Mã đang phục vụ = HEAD **3677134**: 19/19 tệp liên quan khớp băm. Dịch vụ PID **4045961** chạy từ **15/12 12:28:44** (cài V11364). Commit duy nhất đụng 19 tệp sau giờ đó là chính V11364 (`scheduler.py`) | ĐÃ XÁC MINH · CHẠY THẬT | `doc_may_chu_ml_out.json` mục `so_kho` · `dich_vu`; CHANGELOG V11364 «PID 4028123 → 4045961» | mọi dòng mã trích dưới đây là mã đang chạy |
| 2 | Model học lại **13/12 02:00–02:03** (lượt tuần). LSTM ba miền **dừng ở epoch 2/17**. AUC MN **0,4988** · MT **0,5131** · MB **0,5052**; MB lift **0,95** (dưới ngẫu nhiên) | ĐÃ XÁC MINH · CHẠY THẬT | `lstm_<R>_metrics.json`; `training_history` (cột `nguon` = guard/_retrain_all ⇒ giờ VN, §55) | — |
| 3 | LSTM **chọn checkpoint và báo AUC trên CÙNG 100 ngày cuối** | ĐÃ XÁC MINH · MÃ | `lstm_model.py:80-86` (chia 80/20), `:199-228` (val_loss trên tập kiểm, lưu checkpoint), `:286-292` (AUC trên cùng tập) | AUC trong sổ học là số trên tập đã dùng để chọn |
| 4 | Học thử: chênh AUC «tập chọn − tập độc lập» (cùng model) trung bình **+0,0006** (độ lệch chuẩn 0,0117; n = 9; từ −0,021 đến +0,015). **Không thấy lạc quan có hệ thống ở cấu hình này** — vì LSTM gần như không học: dừng ở epoch 1–5, AUC độc lập **0,487–0,521** ≈ mốc tần suất đuôi (không học gì) 0,496–0,503 | ĐÃ XÁC MINH · BẢN CHÉP (n = 9 ⇒ chỉ loại được chênh lớn cỡ > 0,01; độ lớn chính xác **chưa được phép kết luận**) | mục 2.2 | lỗi phương pháp là thật, nhưng hiện **không làm phồng** AUC đáng kể; vấn đề lớn hơn là model ≈ ngẫu nhiên |
| 5 | Cùng dữ liệu, chỉ đổi hạt giống: AUC dao động tới **0,032–0,035** (MB) — **lớn hơn ngưỡng cờ «AUC TUT» 0,02** | ĐÃ XÁC MINH · BẢN CHÉP | mục 2.2; ngưỡng trong `training_history.ghi_chu` | cờ «AUC TUT» của **LSTM** (vd MT 02/12 0,5474 → 0,5132) không đọc được thành «model tệ đi» |
| 6 | Cờ «AUC TUT» **RF MB 13/12** (0,4966 → 0,4735): RF đặt `random_state=42`, nhưng mẫu âm của dữ liệu học lấy ngẫu nhiên không hạt giống ⇒ dao động có thể đến từ dữ liệu | NGHI VẤN | `ml_models.py:232, :277`; `meta_data_collector.py:362` | chưa đo dao động do mẫu âm |
| 7 | Chuẩn hoá meta LSTM (z-score) tính trên **cả 500 ngày**, gồm 100 ngày kiểm | ĐÃ XÁC MINH · MÃ | `lstm_data_builder.py:345-347` | rò thống kê (trung bình/độ lệch), không rò nhãn; ảnh hưởng **không tách riêng được** (biến thể B đổi 3 thứ cùng lúc) |
| 8 | LSTM **không đặt hạt giống** (xáo DataLoader, mixup `np.random.beta`, `torch.randperm`). `PYTHONHASHSEED` **không đặt** trên dịch vụ | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `lstm_model.py:104, :175-182`; `dich_vu.PYTHONHASHSEED = KHONG_DAT` | học lại cùng dữ liệu ra model khác; thứ tự tập hợp của smart-ml (V11306 a8) vẫn đổi theo tiến trình |
| 9 | Cây (RF/XGB/meta): chia theo **chỉ số dòng** trên dữ liệu xếp theo ngày; scaler fit trên **tập học** (đúng); `random_state=42`; mẫu âm `random.sample` **không hạt giống** | ĐÃ XÁC MINH · MÃ | `ml_models.py:162-178, :232, :277`; `meta_learner.py:160-175`; `meta_data_collector.py:362` | dữ liệu học đổi mỗi lần dựng |
| 10 | Ngày biên của cây có thể bị **cắt đôi** giữa học và kiểm (chia theo dòng, mỗi ngày nhiều dòng) | NGHI VẤN | `ml_models.py:162-166`; tập kiểm 2400 dòng — chưa đếm dòng mỗi ngày trong tệp dữ liệu học | nếu cắt đôi: một ngày nằm ở cả hai tập |
| 11 | Băm: cổng học lại **chụp checkpoint bất biến + băm manifest** trước khi ghi đè (V11184). **Không băm dữ liệu học.** LSTM `torch.save` **thẳng vào tệp đang phục vụ** ở mỗi epoch cải thiện. AUC tụt **không tự gỡ về** («KHONG tu go ve ban cu, cho owner quyet») | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `_v10646_retrain_guard.py:98-116`; `lstm_model.py:209-228`; `training_history.ghi_chu` 13/12 | nối V11379: học vào vùng riêng (FU-493) **chưa cài** |
| 12 | `get_model_win_rates` / `get_model_bt_rates` lọc **chỉ `date >= hôm_nay − 30`**: không có cận trên, không có tham số ngày mốc | ĐÃ XÁC MINH · MÃ | `database.py:3268` (cận dưới `:3288`), `:3344` (`:3360`); gọi ở `main.py:9923-9924` | phát lại ngày cũ dùng cửa sổ **của hôm nay** |
| 13 | Đường sống **không bị**: D = hôm nay; dòng cùng miền ngày D chưa có trạng thái trước giờ chốt ⇒ cửa sổ mã = cửa sổ as-of | ĐÃ XÁC MINH · MÃ | `main.py:9923-9924` truyền `target_region=region` | — |
| 14 | Phát lại 15 ca (5 ngày × 3 miền): D = 10/11 — **0** dòng chung với cửa sổ đúng, 338–348/338–348 dòng là **ngày sau D**. D = 12/12 — 66 dòng ngày ≥ D, trong đó **11 dòng chính ngày D** (đã có kết quả). Top-3 trọng số khác **14/15** ca; chênh trọng số chuẩn hoá tối đa 0,019–0,077 | ĐÃ XÁC MINH · CHẠY THẬT | `doc_may_chu_ml_out.json` mục `cua_so` | phát lại ngày cũ bằng hai hàm này = **biết trước model nào trúng chính ngày đó** |
| 15 | Ai gọi phát lại: `_backfill_bundles.py:47` (tự ghi «Uses CURRENT model WR weights»); `POST /api/generate-bundle` với ngày cũ (`main.py:16192-16215`; bị khoá verified / FREEZE-55 chặn nếu bundle đã có, trừ `force`). combo_super **đã có** `ngay_moc` as-of từ V11222 (`combo_super.py:325-396`). `_v11161_rank_gen.py:15` đã ghi nhận lỗi cửa sổ này từ 04/09 | ĐÃ XÁC MINH · MÃ | như cột trái | — |
| 16 | Phép phát lại của Hermes có gọi hai hàm này không | CHƯA ĐỦ DỮ LIỆU | chưa đọc được mã/bản chép của Hermes | — |
| 17 | «0/720 phiếu sau cutoff» chỉ chứng minh **giờ ghi phiếu**. Ở kho này: FINAL v2 do `t10_chot` ghi đúng **15:40 / 16:55 / 17:55** (141/141 dòng nhật ký); 138/138 bundle `bundle_version = 2`, `created_at` ≤ hạn; nội dung FINAL MB khớp score_breakdown của chính nó 31/31 | ĐÃ XÁC MINH · CHẠY THẬT | mục 3.3 | chốt trước xổ được chứng minh bằng nhật ký + phiên bản, không bằng một cột giờ |
| 18 | Đầu vào lớp cộng **có thật trước giờ chốt**: kết quả MT vào DB 17:30–17:32 → LSTM MB chạy lại sau 4–38 giây → chốt MB 17:55 → MB xổ — **31/31** ngày | ĐÃ XÁC MINH · CHẠY THẬT | `bang_chuoi_mb_out.md` cột cuối | lớp cộng **không phải rò tương lai**; nó là thiên lệch thiết kế |
| 19 | Lớp cộng: +0,05 vào xác suất đuôi ĐB cùng ngày của miền vừa xổ. Chỉ **MB** được chạy lại (sau MN và sau MT); MN/MT không bị cộng | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `lstm_predict.py:188-203`; `scheduler.py:1783, :1849 → :6319`; `_V10766_SKIP_MT_REPREDICT = True` `:6362`; `run_source = rerun_post_mt` 31/31 | — |
| 20 | Số LSTM MB được chấm (`main`) ⊂ đuôi ĐB MT **29/31** ngày; số lượt 05:00 còn sót **2/31** | ĐÃ XÁC MINH · CHẠY THẬT | `bang_chuoi_mb_out.md` | «LSTM MB» được chấm thực chất là **đuôi ĐB MT cùng ngày** |
| 21 | DB chỉ lưu **số sau cộng** (+ top-10 xác suất sau cộng + mẫu đuôi được cộng). Xác suất thô của lượt sau MT chỉ in ra stdout. `pre_result_numbers` = số **lượt trước** (sau MN), không phải số thô | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `lstm_predict.py:199-203`; `scheduler.py:2149-2153` | không dựng lại được số thô của lượt sau MT từ DB |
| 22 | Trọng số **học từ số đã cộng**: `model_daily_eval` chấm `main` 31/31; hai hàm tỉ lệ đọc `status` trên `main`; combo_super đọc `model_daily_eval`. LSTM tự học từ kết quả xổ, không từ dự đoán | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `bang_chuoi_mb_out.md`; `database.py:3288-3300, :3360-3372` | tỉ lệ «LSTM MB» là tỉ lệ của đuôi ĐB MT, dễ đọc nhầm thành năng lực LSTM |
| 23 | Trong FINAL MB: LSTM có phiếu 31/31; phần điểm **0,21–0,43** (17–28/11) → **0,06–0,15** (12/2026). Bỏ phần điểm LSTM thì bộ lô 2 đổi **14/31** (đều 17/11–03/12; từ 04/12: **0/14**), số BT đổi **14/31** (từ 04/12: **1/14** — 16/12) | ĐÃ XÁC MINH · CHẠY THẬT (cách đo: trừ điểm LSTM, **không** chuẩn hoá lại trọng số) | `bang_chuoi_mb_out.md` | lớp cộng từng quyết định FINAL MB gần nửa số ngày cuối tháng 11; tháng 12 hầu như không |
| 24 | H0020 cho MB: `pre_result_numbers` = ảnh chụp số **sau MN**, **7/7 model × 31/31 ngày** | ĐÃ XÁC MINH · CHẠY THẬT | `pre_khop_snap_mt` | số đổi giữa các lượt là chạy lại theo lịch, không phải ghi đè sai |
| 25 | H0136 «ĐB ban đầu 57 (phụ 06)» của LSTM MB 17/12 là **bản sau MN** (đuôi ĐB MN {06, 49, 57}), không phải số 05:00 **[77 22]** | ĐÃ XÁC MINH · CHẠY THẬT | dòng 17/12 trong `bang_chuoi_mb_out.md` | — |
| 26 | Ngưỡng tự tin LSTM cố định từ 12/02/2026; nhiệt độ 1,5 làm phẳng xác suất ⇒ **84/84** lượt từ 20/11 ở chế độ **fallback top-10** | ĐÃ XÁC MINH · MÃ + CHẠY THẬT | `lstm_predict.py:38-45, :180, :208-221`; mục `epoch` | nhãn «tự tin» của LSTM không mang thông tin |
| 27 | Phần điểm LSTM giảm từ 12/2026 do đâu (trọng số WR/BT hay đổi khác) | CHƯA ĐỦ DỮ LIỆU | chưa tách | — |

---

## 1. Phiên bản đang phục vụ

| mục | giá trị | nguồn |
|---|---|---|
| mã | 19 tệp (`lstm_model.py` · `lstm_predict.py` · `lstm_data_builder.py` · `ml_models.py` · `meta_learner.py` · `meta_data_collector.py` · `meta_predict.py` · `_retrain_all.py` · `_v10646_retrain_guard.py` · `combo_super.py` · `statistical_analyzer.py` · `scheduler.py` · `database.py` · `main.py` · `gpt_analyzer.py` · `model_registry.py` · `optuna_tune.py` · `ensemble_voting.py` · `_backfill_bundles.py`) — băm máy chủ = HEAD **19/19** | `so_kho` |
| dịch vụ | PID 4045961 · khởi động Tue 2026-12-15 12:28:44 +07 · TZ Asia/Ho_Chi_Minh · `PYTHONHASHSEED` không đặt | `dich_vu` |
| tệp model | `lstm_<R>.pt` 920 719 B mỗi miền, 13/12 02:02–02:03; RF/XGB/meta 13/12 02:00–02:01; ba tệp `meta_learner_<R>` đời cũ ngày 03/07/2026 còn nằm trong thư mục model | `model` |
| dữ liệu học LSTM | `lstm_data_<R>.npz` 13/12 02:02–02:03 · **500 ngày** mỗi miền, tăng dần, **0 ngày trùng** · meta 28 cột · MN/MT 31/07/2025 → 12/12/2026, MB 27/07/2025 → 12/12/2026 | `npz` |
| tham số Optuna | không có trên máy chủ | `optuna` |
| LSTM đang dùng | mọi lượt từ 13/12 dùng checkpoint epoch 2 (5/5 mỗi miền) | `epoch` |

**Lịch sử ≠ hiện tại:** V11306 (07/12) đo trên model ngày 06/12. Model đang phục vụ là bản **13/12**. Mã các tệp học **không đổi** từ
V11306 (HEAD 681b7a5) tới nay: 0 commit đụng `lstm_model.py` · `lstm_predict.py` · `lstm_data_builder.py` · `ml_models.py` · `meta_learner.py` ·
`meta_data_collector.py` · `_retrain_all.py` · `_v10646_retrain_guard.py` · `database.py`.

## 2. Cách học LSTM và cây trong mã hiện tại

### 2.1 Đối chiếu V11306 (`AUDIT_LSTM_ML.md`) với hiện tại

| điểm | mã hiện tại | V11306 (07/12) | 17/12 | nhãn |
|---|---|---|---|---|
| chia LSTM | `lstm_model.py:80-86` 80/20 theo chỉ số; mỗi mẫu = một ngày đích | đã nêu | không đổi; npz 0 ngày trùng ⇒ **chia theo ngày, không có dòng cùng ngày ở hai tập** | ĐÃ XÁC MINH |
| chuẩn hoá meta LSTM | `lstm_data_builder.py:345-347` trên cả 500 ngày | đã nêu | không đổi | ĐÃ XÁC MINH |
| chọn checkpoint / dừng sớm | `lstm_model.py:199-228` val_loss trên tập kiểm | đã nêu | không đổi; dừng ở epoch 2/17 ba miền | ĐÃ XÁC MINH |
| AUC báo cáo | `lstm_model.py:286-292` trên cùng tập kiểm | đã nêu | không đổi; **đo được chênh nhỏ** (mục 2.2) | ĐÃ XÁC MINH |
| hạt giống LSTM | không đặt (`:104`, `:175-182`) | đã nêu | không đổi | ĐÃ XÁC MINH |
| `PYTHONHASHSEED` | — | nêu từ mã | **xác nhận trên máy chủ: không đặt** | ĐÃ XÁC MINH |
| chia cây | `ml_models.py:162-166` theo dòng | không nêu | **mới**: ngày biên có thể cắt đôi | NGHI VẤN |
| scaler cây | `ml_models.py:175-177` fit trên tập học | — | đúng | ĐÃ XÁC MINH |
| hạt giống cây / mẫu âm | `random_state=42`; `random.sample` không hạt giống | — | không đổi | ĐÃ XÁC MINH |
| lưu model | `lstm_model.py:209-228` ghi thẳng tệp đang phục vụ | đã nêu | không đổi; cổng học lại có checkpoint bất biến trước đó | ĐÃ XÁC MINH |
| Optuna | — | không có trên máy chủ (V11135) | vẫn không có | ĐÃ XÁC MINH |
| LSTM quyết định FINAL MB | — | 12,6% điểm FINAL MB | 0,06–0,15 điểm tháng 12; bộ lô 2 đổi 0/14 ngày từ 04/12 | ĐÃ XÁC MINH |

### 2.2 Học thử: AUC trên tập chọn so với tập cuối độc lập

Đọc **chỉ đọc** `lstm_data_<R>.npz` của lượt 13/12. Nạp lớp `TailLSTM` từ mã đang phục vụ; vòng học chép từ `lstm_model.py:33-44, :106-240`
(focal loss, mixup, nhãn mềm, cosine warm restarts, PATIENCE 15, EPOCHS 100). **Không** gọi `train_lstm`, **không** `torch.save`.

- **A «như production»:** học 400 ngày đầu · chọn checkpoint trên 100 ngày cuối · báo AUC trên chính 100 ngày đó · chuẩn hoá meta như npz (cả 500 ngày).
- **B «ba tập»:** học 300 ngày đầu (27–31/07/2025 → 26/05/2026) · chọn checkpoint trên 100 ngày kế (27/05 → 03/09/2026) · kiểm cuối trên 100 ngày
  cuối (04/09 → 12/12/2026) · chuẩn hoá meta lại chỉ từ 300 ngày học.
- Mỗi biến thể chạy 3 hạt giống (1, 2, 3). AUC gộp (ngày × 100 đuôi, như `lstm_model.py:286-291`) và AUC trong ngày (trung bình; sai số chuẩn ~0,006).
- Mốc so sánh: điểm mỗi đuôi = tần suất về trên tập học, không học gì.

| miền | A: AUC tập chọn (= báo cáo) | B: AUC tập chọn | B: AUC tập độc lập | dao động B độc lập theo hạt giống | mốc tần suất (B, 100 ngày cuối) | epoch giữ (A · B) |
|---|---|---|---|---|---|---|
| MN | 0,5007 (0,4909–0,5075) | 0,5068 | **0,4991** (0,4929–0,5037) | 0,011 | 0,5003 | 3/18 · 3–4/18–19 |
| MT | 0,5191 (0,5119–0,5302) | 0,5092 | **0,5127** (0,5108–0,5143) | 0,004 | 0,5027 | 2–5 · 3–4 |
| MB | 0,5017 (0,4885–0,5203) | 0,4990 | **0,5015** (0,4866–0,5213) | **0,035** | 0,4958 | 1–3 · 2–3 |

Chênh «B tập chọn − B tập độc lập» (cùng model, 9 cặp): MN +0,015 · +0,008 · +0,000; MT +0,006 · −0,012 · −0,004; MB +0,013 · +0,001 · −0,021.
Trung bình **+0,0006**, độ lệch chuẩn 0,0117. AUC trong ngày cho cùng kết luận (trung bình −0,0006).

**Đọc thế nào:**
- Dùng tập kiểm để chọn checkpoint là **sai phương pháp**, nhưng ở cấu hình này nó **không làm phồng AUC đo được**. Lý do: val_loss chạm đáy
  ngay epoch 1–5, nên việc «chọn» chỉ là chọn giữa vài trạng thái gần như chưa học, gần ngẫu nhiên như nhau.
- AUC độc lập 0,499 / 0,513 / 0,502 cách mốc tần suất ≤ 0,01. Với dao động theo hạt giống tới 0,035, **không phân biệt được với mốc không học**.
  Khớp V11206 / V11212 (nguồn xổ không có quy luật khai thác được, QD-085).
- Phép này **không đo tỉ lệ trúng** và không nhằm nâng tỉ lệ trúng (QD-085 G1). Nó chỉ trả lời: AUC trong sổ học có đáng tin để so bản cũ / bản mới không.
  Trả lời: **không** — dao động do hạt giống đã lớn hơn ngưỡng 0,02 mà cổng học lại dùng để gắn cờ «AUC TUT».
- Biến thể B đổi ba thứ cùng lúc (cỡ tập học 300 so với 400, chuẩn hoá chỉ từ tập học, tập độc lập). Phép này **không tách** riêng ảnh hưởng của chuẩn hoá.

### 2.3 Quy trình đúng — chỉ là ĐỀ XUẤT, chưa làm gì

1. **Chia theo thời gian, ba tập theo ngày:** học → chọn checkpoint → kiểm cuối. Tập kiểm cuối chưa từng dùng để chọn bất cứ thứ gì
   (epoch, siêu tham số, ngưỡng). Cây: chia theo **ngày**, không theo dòng.
2. **Chuẩn hoá chỉ fit trên tập học**, lưu thống kê kèm model; tập chọn và tập kiểm chỉ `transform`.
3. **Hạt giống cố định** (torch, numpy, random, DataLoader generator, mẫu âm) và đặt `PYTHONHASHSEED` cho dịch vụ.
   Ghi **băm dữ liệu học + băm model + hạt giống** vào `training_history`.
4. **So bản cũ / bản mới bằng nhiều hạt giống** (≥ 5) trên cùng tập kiểm cuối; chỉ gắn cờ khi chênh vượt dao động đo được, không dùng ngưỡng cứng 0,02.
5. **Học vào vùng riêng, không ghi thẳng tệp đang phục vụ;** chuyển bằng một bước nguyên tử, có gỡ về. Đây chính là hướng V11379 (FU-493:
   VR-a..VR-d), **chưa cài**, đang chờ owner + mã QD.
6. Đổi đường dự đoán production phải qua `PRJ-EXPERIMENT-GATE-001` / QD-085 (owner duyệt mã QD).

## 3. `vn_now()` khi phát lại ngày cũ

### 3.1 Hàm thật và ai gọi

| hàm | cửa sổ | ai gọi | as-of? |
|---|---|---|---|
| `database.get_model_win_rates` (`:3268`) | `date >= vn_now() − days` (`:3288`), không cận trên | `main.generate_final_bundle` `:9923` | **không** |
| `database.get_model_bt_rates` (`:3344`) | như trên (`:3360`) | `main.generate_final_bundle` `:9924` | **không** |
| `combo_super._ti_le_bach_thu` (`:325`) | production `date >= date('now','localtime',−N)`; phát lại `[mốc − N, mốc)` | combo_super | **có** (`ngay_moc`, V11222) |

`generate_final_bundle` (`main.py:9814`) được gọi bởi: `t10_chot` (`scheduler.py:7450`, đường sống) · bundle tự động (`scheduler.py:5889`, sống) ·
MB watchdog (`scheduler.py:1182`, sống) · `POST /api/generate-bundle` (`main.py:16192-16215`, nhận `date` bất kỳ — phát lại) ·
`_backfill_bundles.py` (phát lại, tự ghi «Uses CURRENT model WR weights» ở dòng 47).

### 3.2 Đo trên DB máy chủ: cửa sổ mã so với cửa sổ as-of

Cửa sổ đúng cho ngày D: `[D − 30, D)`. Cửa sổ mã khi phát lại ngày 17/12: `[17/11, ∞)`.
**Lệch cửa sổ** = thiếu dòng `[D − 30, 17/11)`. **Rò tương lai** = có dòng ngày ≥ D đã có kết quả.

| D | dòng cửa sổ mã | trong đó ngày ≥ D (rò tương lai) | chính ngày D | dòng chung với cửa sổ đúng | top-3 trọng số giống | chênh trọng số chuẩn hoá tối đa |
|---|---|---|---|---|---|---|
| 10/11 | 338–348 | **338–348 (100%)** | 0 | **0** | 0/3 miền | 0,037–0,063 |
| 25/11 | 338–348 | 258–260 | 10–12 | 80–88 | 0/3 | 0,052–0,077 |
| 01/12 | 338–348 | 188 | 12 | 150–160 | 0/3 | 0,042–0,064 |
| 08/12 | 338–348 | 110 | 11 | 228–238 | 0/3 | 0,030–0,034 |
| 12/12 | 338–348 | 66 | 11 | 272–282 | 1/3 (MT) | 0,019–0,023 |

Ví dụ tỉ lệ BT của LSTM MB cho D = 08/12: as-of **16,7%**, cửa sổ mã **25,8%**.
Một trọng số «trung bình» của một người bỏ phiếu ~0,083, nên chênh tối đa 0,019–0,077 ≈ tới gần một phiếu.

**Giới hạn của phép này:** dùng `ai_model` thô (chưa gộp `canonical_model_id`). «Người bỏ phiếu» = mọi dòng không shadow, không late của (D, miền),
kể cả combo không token. **Chưa phát lại toàn bộ FINAL** dưới cửa sổ as-of, nên chưa biết số FINAL nào sẽ đổi.

### 3.3 «0/720 phiếu sau cutoff» chứng minh gì và không chứng minh gì

Nguyên văn bài TanPhatAI: *«Hermes báo **0/720 phiếu sau cutoff**, nhưng giờ tạo phiếu đúng **chưa chứng minh toàn bộ dữ liệu đầu vào** cũng có trước cutoff.»*

- **Chứng minh:** dòng phiếu được **ghi** trước hạn.
- **Không chứng minh:**
  - (a) trọng số khi **phát lại** là as-of — mục 3.2 cho thấy không phải;
  - (b) giờ ghi **nội dung FINAL v2**: `created_at` giữ giờ lần ghi đầu do upsert (`database.py:4655-4690`), còn `updated_at` bị lượt chấm ghi đè sau xổ (`:4942`);
  - (c) mọi đầu vào đã có lúc đó.
- **Ở kho này, phần chốt trước xổ chứng minh được bằng nguồn khác:**
  - `t10_chot` ghi v2 đúng 15:40 / 16:55 / 17:55, **141/141** dòng nhật ký (47 mỗi miền, `scheduler_logs` cộng 7 giờ theo §55).
  - 138/138 bundle có `bundle_version = 2` (upsert tăng phiên bản mỗi lần ghi, `database.py:4616-4620`). Vậy không có lần ghi thứ ba qua `save_final_bundle`.
  - Khoá verified + FREEZE-55 chặn ghi sau mốc (`database.py:4622-4650`).
  - Nội dung FINAL MB khớp score_breakdown của chính nó 31/31.
  - Một lệnh SQL trực tiếp đi vòng qua hàm thì **không loại trừ được** bằng các phép này.
- **Đầu vào cùng ngày của MB** (đuôi ĐB MN, MT) có thật trước giờ chốt 31/31 (mục 4).

### 3.4 Sửa as-of — chỉ là ĐỀ XUẤT

Thêm tham số `ngay_moc` cho hai hàm tỉ lệ, cửa sổ `[mốc − days, mốc)`, giống `combo_super._ti_le_bach_thu`. Đường sống để `None` (hành vi không đổi);
`/api/generate-bundle` với ngày cũ và `_backfill_bundles.py` truyền `ngay_moc = D`. Phải kiểm cả hai chiều: đường sống ra trọng số giống hệt trước/sau;
phát lại ra đúng cửa sổ as-of. Chưa làm.

## 4. Lớp cộng đuôi MT vào LSTM MB

- **Mã:** `lstm_predict.py:188-203` cộng `CROSS_BOOST = 0.05` vào xác suất các đuôi trong `fresh_cross_tails`.
  - `scheduler.py:1783` (sau MN) và `:1849` (sau MT) gọi `_rerun_free_models_after_scrape` (`:6319`).
  - `_V10766_SKIP_MT_REPREDICT = True` (`:6362`) ⇒ cả hai lần chỉ chạy lại **MB**.
  - `fresh_cross_tails` lấy từ `lottery_results.tail_db` của miền vừa xổ ngày D (`:6407-6430`).
- **Lượt áp dụng:** lượt `rerun_post_mt` của MB (31/31 ngày là `run_source` đang lưu). MN/MT LSTM không bị cộng.
- **Lưu gì:** `main_numbers` = số sau cộng. `analysis_text` có top-10 xác suất sau cộng và `_v68_traceability.fresh_cross_tails_sample`.
  Xác suất thô chỉ in ra stdout. `pre_result_numbers` = số lượt trước (sau MN).
- **Chuỗi học:** số sau cộng → `model_daily_eval` (31/31) và `predictions.status` → `get_model_win_rates` / `get_model_bt_rates` → trọng số FINAL;
  → combo_super `_ti_le_bach_thu`.

### 4.1 Bảng từng ngày (17/11 → 17/12/2026, 31 ngày)

- `main` (sau MT) ⊂ đuôi ĐB MT: **29/31** ngày
- `pre_result_numbers` ⊂ đuôi ĐB MN: **31/31**; `pre` của 7/7 model MB = ảnh chụp số sau MN: **31/31** ngày
- còn ít nhất một số của lượt 05:00 trong `main`: **2/31**
- `model_daily_eval` LSTM MB chấm đúng `main` (số đã cộng): **31/31**
- bỏ phần điểm LSTM thì bộ lô2 FINAL đổi: **14/31** (từ 04/12: 0/14); số BT đổi: **14/31** (từ 04/12: 1/14)
- FINAL lô2 chứa ít nhất một đuôi ĐB MT: 17/31; FINAL BT là đuôi ĐB MT: 15/31 (không tách được phần do đường AI / model khác)
- thứ tự thời gian «MT về < LSTM MB tạo < chốt MB 17:55»: **31/31**

| ngày | LSTM 05:00 | sau MN | đuôi ĐB MN | sau MT (main) | đuôi ĐB MT | ⊂ĐB MT | smart-ensemble | combo-super | FINAL BT · lô2 | LSTM có phiếu ở lô2 | phần LSTM | đổi lô2 | đổi BT | MT về → LSTM MB tạo → chốt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-17 | 99 53 | 34 64 | 34 39 64 | **73 32** | 32 73 | có | 73 18 | 47 99 | 73 · 73 09 | có·không | 0.2612 | CÓ | CÓ | 17:31:33 → 17:31:51 → 17:55 |
| 11-18 | 83 99 | 57 33 | 33 57 | **42 67** | 42 67 | có | 42 67 | 83 39 | 42 · 42 67 | có·có | 0.3386 | CÓ | CÓ | 17:30:00 → 17:30:19 → 17:55 |
| 11-19 | 83 99 | 79 92 | 63 79 92 | **83 87** | 08 83 87 | có | 83 32 | 53 41 | 83 · 83 45 | có·không | 0.2653 | CÓ | CÓ | 17:30:01 → 17:30:19 → 17:55 |
| 11-20 | 83 53 | 01 57 | 01 57 | **08 79** | 08 79 | có | 76 08 | 02 63 | 08 · 08 63 | có·không | 0.2895 | CÓ | CÓ | 17:30:01 → 17:30:18 → 17:55 |
| 11-21 | 83 53 | 02 18 | 02 18 25 | **14 49** | 14 24 49 | có | 36 14 | 88 44 | 14 · 14 66 | có·không | 0.2994 | CÓ | CÓ | 17:31:32 → 17:31:52 → 17:55 |
| 11-22 | 49 14 | 64 47 | 47 48 64 | **89 94** | 55 89 94 | có | 89 43 | 43 89 | 89 · 89 43 | có·không | 0.3669 | CÓ | CÓ | 17:30:00 → 17:30:20 → 17:55 |
| 11-23 | 02 22 | 63 51 | 42 51 63 | **79 89** | 79 89 | có | 22 42 | 60 22 | 79 · 79 89 | có·có | 0.3255 | CÓ | CÓ | 17:30:00 → 17:30:19 → 17:55 |
| 11-24 | 49 60 | 19 78 | 19 32 78 | **22 29** | 22 29 | có | 22 30 | 42 49 | 22 · 22 29 | có·có | 0.3393 | CÓ | CÓ | 17:31:02 → 17:31:19 → 17:55 |
| 11-25 | 49 22 | 77 09 | 09 48 77 | **12 23** | 12 23 | có | 50 12 | 50 70 | 12 · 12 49 | có·không | 0.4345 | CÓ | CÓ | 17:30:01 → 17:30:38 → 17:55 |
| 11-26 | 60 14 | 97 53 | 34 53 97 | **80 86** | 27 80 86 | có | 74 80 | 74 30 | 48 · 48 80 | không·có | 0.2289 | CÓ | không | 17:30:00 → 17:30:37 → 17:55 |
| 11-27 | 49 60 | 25 55 | 25 39 55 | **68 28** | 28 68 | có | 55 68 | 55 40 | 28 · 28 68 | có·có | 0.2924 | CÓ | CÓ | 17:30:31 → 17:31:10 → 17:55 |
| 11-28 | 49 22 | 46 87 | 18 46 87 93 | **43 37** | 37 43 62 | có | 27 43 | 27 52 | 43 · 43 27 | có·không | 0.2117 | CÓ | CÓ | 17:31:33 → 17:32:10 → 17:55 |
| 11-29 | 88 54 | 36 34 | 16 34 36 | **87 49** | 17 49 87 | có | 21 27 | 55 27 | 48 · 48 60 | không·không | 0.2846 | không | không | 17:30:02 → 17:30:43 → 17:55 |
| 11-30 | 88 54 | 88 87 | 65 87 88 | **15 93** | 15 93 | có | 93 54 | 93 75 | 93 · 93 12 | có·không | 0.1653 | CÓ | CÓ | 17:30:00 → 17:30:42 → 17:55 |
| 12-01 | 88 54 | 28 24 | 24 28 59 | **52 41** | 41 52 | có | 27 52 | 66 63 | 93 · 93 63 | không·không | 0.1756 | không | không | 17:30:01 → 17:30:39 → 17:55 |
| 12-02 | 88 54 | 59 31 | 31 59 72 | **24 95** | 20 24 | KHÔNG | 20 74 | 92 24 | 39 · 39 74 | không·không | 0.1751 | không | không | 17:31:02 → 17:31:06 → 17:55 |
| 12-03 | 99 24 | 27 53 | 27 53 57 | **34 54** | 14 34 54 | có | 34 69 | 14 54 | 34 · 34 54 | có·có | 0.1687 | CÓ | CÓ | 17:30:00 → 17:30:06 → 17:55 |
| 12-04 | 95 48 | 36 57 | 36 43 57 | **40 53** | 40 53 | có | 74 40 | 90 57 | 57 · 57 42 | không·không | 0.1523 | không | không | 17:30:31 → 17:30:37 → 17:55 |
| 12-05 | 36 66 | 34 71 | 34 43 71 72 | **42 81** | 42 51 81 | có | 55 42 | 14 60 | 34 · 34 60 | không·không | 0.123 | không | không | 17:31:33 → 17:31:37 → 17:55 |
| 12-06 | 76 83 | 84 68 | 68 75 84 | **90 09** | 09 29 90 | có | 33 90 | 33 09 | 33 · 33 09 | không·có | 0.1126 | không | không | 17:30:00 → 17:30:06 → 17:55 |
| 12-07 | 14 83 | 12 44 | 04 12 44 | **26 87** | 26 87 | có | 68 22 | 68 20 | 68 · 68 22 | không·không | 0.1184 | không | không | 17:30:00 → 17:30:07 → 17:55 |
| 12-08 | 68 47 | 62 44 | 15 44 62 | **21 25** | 21 25 | có | 55 75 | 75 55 | 55 · 55 75 | không·không | 0.0952 | không | không | 17:30:32 → 17:30:37 → 17:55 |
| 12-09 | 14 91 | 93 89 | 05 89 93 | **76 33** | 33 76 | có | 55 90 | 09 80 | 05 · 05 80 | không·không | 0.0626 | không | không | 17:30:00 → 17:30:07 → 17:55 |
| 12-10 | 77 12 | 79 78 | 03 78 79 | **44 60** | 09 44 60 | có | 09 44 | 49 78 | 78 · 78 49 | không·không | 0.1051 | không | không | 17:30:00 → 17:30:07 → 17:55 |
| 12-11 | 84 12 | 62 96 | 62 95 96 | **61 26** | 26 61 | có | 61 66 | 61 78 | 66 · 66 19 | không·không | 0.1122 | không | không | 17:31:02 → 17:31:08 → 17:55 |
| 12-12 | 58 82 | 55 03 | 03 11 55 87 | **71 47** | 25 47 71 | có | 10 71 | 08 71 | 71 · 71 73 | có·không | 0.1121 | không | không | 17:32:03 → 17:32:09 → 17:55 |
| 12-13 | 69 68 | 99 12 | 12 23 99 | **52 83** | 49 52 83 | có | 22 52 | 49 83 | 98 · 98 32 | không·không | 0.1044 | không | không | 17:30:01 → 17:30:08 → 17:55 |
| 12-14 | 22 69 | 69 45 | 45 69 79 | **34 22** | 34 59 | KHÔNG | 45 34 | 79 08 | 79 · 79 78 | không·không | 0.1114 | không | không | 17:30:00 → 17:30:06 → 17:55 |
| 12-15 | 75 72 | 88 10 | 10 58 88 | **68 61** | 61 68 | có | 80 27 | 58 40 | 80 · 80 58 | không·không | 0.1222 | không | không | 17:30:01 → 17:30:07 → 17:55 |
| 12-16 | 75 72 | 30 60 | 15 30 60 | **81 21** | 21 81 | có | 81 21 | 21 30 | 21 · 21 38 | có·không | 0.1201 | không | CÓ | 17:30:32 → 17:30:39 → 17:55 |
| 12-17 | 77 22 | 57 06 | 06 49 57 | **27 37** | 27 37 66 | có | 27 61 | 44 47 | 61 · 61 44 | không·không | 0.1454 | không | không | 17:30:01 → 17:30:06 → 17:55 |

**Ghi chú đọc bảng:**
- Cột «sau MN» là ảnh chụp số LSTM MB trong nhật ký lượt chạy lại pha MT, trước khi ghi đè.
- Hai ngày `main` không nằm gọn trong đuôi ĐB MT: 02/12 (95) và 14/12 (22).
- Không tách được bao nhiêu đuôi ĐB MT trong FINAL đến từ đường AI / model khác.

## 5. LSTM fallback top-10, độ tin, hạt giống

| định nghĩa | mã | hiện tại |
|---|---|---|
| ngưỡng tự tin theo miền | `lstm_predict.py:38-45`, cố định từ 12/02/2026 | **84/84** lượt từ 20/11 (28 mỗi miền) ở chế độ `fallback` |
| nhiệt độ suy luận 1,5 | `lstm_predict.py:180` (chú thích đi kèm mô tả sai tác dụng) | làm phẳng xác suất ⇒ ngưỡng không đạt |
| tự tin → top-5, còn lại → top-10 | `lstm_predict.py:208-221` | luôn top-10 |
| strength = xác suất trung bình × 10; nhãn «CHỐT HẠ» nếu ≥ 3,5 | `lstm_predict.py:249-268` | chưa kiểm nơi nào dùng nhãn này phía sau |
| khoảng cách xác suất hạng 1 − hạng 10 (trung vị từ 13/12) | — | MN 0,0104 · MT 0,0144 · MB 0,0469 (MB phồng do đuôi được cộng nằm đầu) |
| hạt giống | không đặt (mục 2.1) | học lại cùng dữ liệu ra model khác; dao động AUC tới 0,035 |

**Tác động hiện tại:** LSTM luôn xuất top-10 dự phòng, nhãn độ tin không phân biệt ngày nào. Ở MB, thứ tự đầu bảng do lớp cộng quyết định (mục 4).

## 6. Chưa kiểm được

- Phần đóng góp của đường AI vào đuôi ĐB MT trong FINAL MB.
- Gộp `canonical_model_id` trong phép so cửa sổ.
- Phát lại trọn FINAL dưới cửa sổ as-of.
- Hạt giống mặc định của LightGBM (nếu có dùng).
- Đếm dòng mỗi ngày ở ngày biên của cây.
- Dao động AUC cây do mẫu âm ngẫu nhiên.
- Phép phát lại của Hermes có gọi hai hàm tỉ lệ không.
- Nhật ký stdout của dịch vụ còn giữ xác suất thô bao lâu.
- Nơi dùng nhãn `CHOT_HA` của LSTM phía sau.
- Vì sao phần điểm LSTM giảm từ 12/2026.

## 7. Tệp trong thư mục này

| tệp | nội dung | đẩy công khai |
|---|---|---|
| `ML_KIEM_DINH_20261217.md` | tài liệu này | được |
| `bang_chuoi_mb.py` · `bang_chuoi_mb_out.md` | bảng từng ngày (không kết nối) | được |
| `doc_may_chu_ml_out.json` · `do_auc_chon_vs_doc_lap_out.json` · `do_auc_chay.log` | kết quả đọc / học thử (không chứa chuỗi máy chủ — đã soát) | được |
| `doc_may_chu_ml.py` · `do_auc_chon_vs_doc_lap.py` | mở kết nối máy chủ | **chỉ kho riêng** |
