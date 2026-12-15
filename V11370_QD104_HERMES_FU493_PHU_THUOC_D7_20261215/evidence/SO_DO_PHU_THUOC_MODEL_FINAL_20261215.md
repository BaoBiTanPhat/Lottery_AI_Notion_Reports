# SƠ ĐỒ PHỤ THUỘC: MODEL → BỘ GỘP → FINAL (FU-493 · học lại hằng tuần)

**Ngày:** 15/12/2026 · **Người làm:** tác tử con, chỉ đọc mã trên máy dev · **Nguồn:** mã trong kho, nhánh `fu438/admin-only-p0a`, commit `7016299`.

**Tầng kết luận (RM-12):** `CODE_READ`, tức đọc mã trong kho. Chưa so băm với mã đang phục vụ trên máy chủ, chưa đọc DB, chưa chạy thử,
nên **không phải** `RUNTIME_PROVEN`. Theo RM-13, mọi câu dưới đây đúng cho mã trong kho. Trước khi dùng làm căn cứ quyết định, phải so sha
các tệp nêu ở đây với tệp trên máy chủ.

> **Cập nhật 15/12/2026 ~22:30 (V11377):** 12/12 mục «chưa xác minh» ở §5 đã có câu trả lời (`XAC_MINH_MA_6_MUC_20261215.md` · `XAC_MINH_MAY_CHU_6_MUC_20261215.md`); băm 20/20 tệp mã trên máy chủ trùng kho ⇒ các câu dưới đây áp cho bản đang chạy. **Nhãn «lượt 04:00» trong sơ đồ là tên đặt trong mã; giờ chạy thật là 05:00** (thiết lập `free_predict_time`), combo-super MN chạy thật 05:15. Cơ chế không đổi.

**Câu hỏi owner đặt ra:** trước khi đề xuất «bỏ một model hỏng rồi để các model còn lại chạy tiếp», phải biết bộ gộp và 10 phiếu official
phụ thuộc vào model đó thế nào, để hệ **không bao giờ báo «đủ» khi đang thiếu model**.

---

## 0. Roster thật, đọc từ mã (không trích báo cáo cũ — A57)

| nhóm | model | chỗ đọc |
|---|---|---|
| AI (3) | claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b | `model_registry.py:94-116, 485-498`; roster gọi ở `_v11185_roster_goi_token.py:49-77` (`_CHINH_SACH`: CORE của cả ba miền giống nhau, không có CHALLENGER) |
| ML (4) | meta-learning · lstm · xgboost · random-forest | `model_registry.py:769-820` (cả 4: ACTIVE, output_eligible, khung `04:00_all_regions` + `cascade_rerun`) |
| bộ gộp (3) | smart-ensemble · smart-ml · combo-super | `model_registry.py:825-852, 885-` (combo-super: lớp TOKEN, vai ENSEMBLE) |
| **tổng phiếu mỗi miền** | **10** | đúng 10 dòng `'output_eligible': True` trong `model_registry.py` (:101 :114 :496 :776 :789 :802 :815 :832 :849 :892) |
| chạy nhưng **không** bỏ phiếu | combo-no-token | `model_registry.py:855-878` (V10937 rời TOTAL, vẫn chạy, vẫn đo) |

Mẫu số «đủ»:
- `EXPECTED_MODEL_COUNT = len(get_output_eligible_ids())`, hiện là 10 (`database.py:5030-5034`).
- `expected_model_count(region) = len(get_output_eligible_ids(region))` (`database.py:5037-5048`).
- `get_output_eligible_ids` (`model_registry.py:944-972`) lọc model gọi token theo `tap_token_bo_phieu`. Hàm này (`_v11185_roster_goi_token.py:376-396`)
  **không trừ** model bị cách ly, và trả `None` (không lọc gì) khi cửa khẩn cấp mở.

---

## 1. Bảng tóm tắt — một dòng mỗi model

**Ba chữ viết tắt dùng trong bảng:**
- **«huỷ lượt 04:00»**: phép kiểm trước lượt dừng **cả** lượt 04:00 của **cả 3 miền** và **cả 7** model không token.
- **«phiếu tối đa»**: số phiếu trong 10 phiếu official có thể đổi khi model này thiếu.
- **«còn báo đủ?»**: có chỗ nào vẫn báo đủ / xanh khi model này thiếu hay không.

| model | nạp từ (khi nào) | học lại ghi đè gì | thiếu hoặc hỏng tệp ⇒ | bộ gộp dùng nó | thiếu ở bộ gộp ⇒ | phiếu tối đa | còn báo đủ? |
|---|---|---|---|---|---|---|---|
| **meta-learning** | `data/models/meta_learner_{MIỀN}.pkl`, nạp lại **mỗi lần** dự đoán | `_retrain_all.py` (Chủ Nhật 02:00 qua guard). `open('wb')` **cắt rỗng tệp trước** rồi mới ghi | **Thiếu / 0 byte:** huỷ lượt 04:00. **Hỏng nhưng > 0 byte:** chỉ model này lỗi, không ghi dòng | smart-ensemble (nếu vào top-2 BT) · combo-super (nếu vào top-3) · combo-no-token | **smart-ensemble:** chạy với 1 model hoặc lỗi. **combo-super:** lấy ứng viên kế, im lặng | **3** | **CÓ** — mục 4 (a)(d)(e)(f)(g)(h) |
| **lstm** | `lstm_{MIỀN}.pt`, mỗi lần dự đoán | **Chỉ** `_v10646_retrain_guard.py` làm (không phải `_retrain_all`). `torch.save` **ngay trong vòng epoch**, epoch đầu đã đè bản cũ | **Thiếu / 0 byte:** huỷ lượt 04:00. **Hỏng:** `torch.load` ném lỗi, không ghi dòng. **Vector meta rỗng:** điền toàn số 0, **im lặng** | như meta | như meta | **3** | **CÓ** |
| **xgboost** | `xgboost_{MIỀN}.joblib` + `_scaler.joblib` + `_metrics.json` | `_retrain_all.py`: ghi **ba lần rời** (model → scaler → metrics), không nguyên tử | **Thiếu model hoặc scaler lúc 04:00:** huỷ lượt 04:00. **Thiếu scaler ở lượt chạy lại MB** (không có phép kiểm trước): dự đoán **không chuẩn hoá**, **vẫn ghi dòng**, số sai mà không ai biết | smart-ml (**luôn luôn**) · smart-ensemble (nếu top-2) · combo-super (nếu top-3) · combo-no-token | **smart-ml:** chép nguyên top-2 của random-forest, vẫn ghi là một phiếu | **4** | **CÓ** |
| **random-forest** | `random-forest_{MIỀN}.joblib` + scaler + metrics | như xgboost | như xgboost | như xgboost | **smart-ml:** chép nguyên xgboost | **4** | **CÓ** |
| **smart-ml** | không có tệp riêng; **tự chạy lại** xgboost + random-forest bên trong hàm của nó | gián tiếp | **Cả hai lỗi:** lỗi, không ghi dòng. **Một lỗi:** vẫn ghi dòng, thực chất là bản sao model còn lại | là phiếu riêng trong FINAL | — | 1 | **CÓ** — dòng thoái hoá được đếm như một phiếu đủ |
| **smart-ensemble** | tự chạy cả 4 ML | gián tiếp | Chọn cặp top-2 **trước** khi chạy. **Hỏng cả cặp:** lỗi, dù 2 ML kia chạy được. **Hỏng 1:** vẫn ghi dòng từ 1 model | phiếu riêng | — | 1 | **CÓ** |
| **combo-super** | không gọi API, không chạy lại ML: **đọc dòng official đã lưu** của 7 ứng viên (4 ML + 3 AI) | gián tiếp | **Ứng viên thiếu câu trả lời:** thay bằng ứng viên kế, chỉ ghi vào `analysis_text`. Là lớp TOKEN nên **đã ghi thì không đè lại được trong ngày** | phiếu riêng | — | 1 | **CÓ** |
| combo-no-token | tự chạy cả 4 ML | — | dùng những model chạy được | **không bỏ phiếu** | — | 0 | nằm trong mẫu số `_post_batch_verify` |
| **AI ×3** | không có tệp; gọi nhà cung cấp | không áp dụng | **Lỗi / rỗng / ngoại lệ:** ghi **dòng chẩn đoán RỖNG** (`main_numbers=[]`). **Quá giờ:** không ghi dòng. **Cách ly:** không gọi | combo-super (nếu top-3) · chuyên gia V10640 ở MN (gián tiếp, qua lịch sử chấm) | **combo-super:** lấy ứng viên kế; hết AI thì chạy chế độ `ML_ONLY_THIEU_AI` | **2** | **CÓ** — dòng rỗng được tính là «đã ra số» ở 3 chỗ (a)(b)(c) |

**Một model ML hỏng không phải «mất 1/10 phiếu»:**
- xgboost / random-forest chạm tới **4/10 phiếu**: phiếu riêng + smart-ml + smart-ensemble + combo-super.
- meta-learning / lstm chạm tới **3/10**.
- Lỗi chung ở `run_full_analysis` kéo đổ **cùng lúc** meta-learning + xgboost + random-forest. Khi đó:
  - smart-ml mất cả hai đầu vào;
  - smart-ensemble chỉ còn lstm hoặc lỗi;
  - combo-super chỉ còn lstm làm phần ML.

---

## 2. Sơ đồ chữ: đầu vào → model → bộ gộp → FINAL

```
lottery_results (DB)
  ├─ run_full_analysis ─┬─> meta-learning  [meta_learner_R.pkl]
  │   (dùng chung)      ├─> xgboost        [xgboost_R.joblib + xgboost_R_scaler.joblib]
  │                     └─> random-forest  [random-forest_R.joblib + random-forest_R_scaler.joblib]
  └─ lstm_data_builder ───> lstm           [lstm_R.pt]
        │
        │  Mỗi ML ghi 1 dòng predictions:
        │    04:00 cho cả 3 miền.
        │    MB ghi lại sau khi cào kết quả MN và MT.
        │    MN và MT KHÔNG ghi lại.
        ▼
  4 ML ──(chọn top-2 theo BT 30 ngày, chọn TRƯỚC khi chạy)──> smart-ensemble ──┐
  xgboost + rf ──(chạy lại ngay trong hàm)─────────────────> smart-ml ────────┤
  4 ML ────────────────────────────────────────────────────> combo-no-token   │ (không bỏ phiếu)
  nhà cung cấp ──> claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b ─────────┤ (lỗi ⇒ dòng rỗng)
  dòng official đã lưu của 4 ML + 3 AI ──(top-3, buộc ≥1 ML + ≥1 AI)──> combo-super ─┤
                                                                               ▼
        predictions: UNIQUE(ngày, miền, model) · INSERT OR REPLACE · đóng băng ở hạn
                     · dòng TOKEN không đè được
                                                                               ▼
  generate_final_bundle (main.py:9814)
    lọc output_eligible → cổng BT/WR (MN 15/30 · MT 14/28 · MB tắt)
    → chấm điểm có trọng số (bỏ dòng số rỗng)
    → (chỉ MN) ghi đè bạch thủ V10640 «chuyên gia»
    → lô 2 · lô 3 · xiên → save_final_bundle
                                                                               ▼
  FINAL: bạch thủ · lô 2 · lô 3 · xiên
  T10 chốt dựng lại: MN 15:40 · MT 16:55 · MB 17:55
```

---

## 3. Chi tiết từng model (tệp:dòng)

### 3.0 Bốn điều chung cho mọi model ML

1. **Nạp lại mỗi lần dự đoán, không có bộ đệm.** Học lại xong thì **không cần khởi động lại**. Mặt trái: một lượt dự đoán chạy trùng lúc
   tệp đang được ghi sẽ đọc phải tệp ghi dở.
2. **Phép kiểm trước lượt 04:00** `_preflight_check_model_artifacts` (`scheduler.py:6972-7079`):
   - danh sách **viết cứng** 6 loại × 3 miền = 18 tệp (`:6995-7001`);
   - chỉ kiểm «tồn tại» và «> 0 byte» (`:7023-7027`), **không mở tệp**;
   - thiếu **bất kỳ một** tệp nào ⇒ `return`, **huỷ toàn bộ lượt 04:00** (`:6805-6812`) và bắn cảnh báo `PREFLIGHT_FAIL` mức CRITICAL (`:7073`);
   - riêng trường hợp chính phép kiểm ném lỗi thì lượt vẫn chạy («continuing anyway», `:6813-6814`).
3. **Ghi dòng** qua `_run_free_model_prediction(_inner)` (`scheduler.py:2050-2185`):
   - kết quả có `error`, hoặc gặp ngoại lệ ⇒ trả lỗi, **không ghi dòng**;
   - thành công ⇒ `save_prediction` (`database.py:2448-2689`, INSERT OR REPLACE ở `:2673`).
   - Vì UNIQUE(ngày, miền, model), nếu một lượt **sau** bị lỗi thì **dòng cũ hơn trong ngày vẫn nằm nguyên** và được dùng như mới.
4. **Đầu vào dùng chung:**
   - meta-learning (`meta_predict.py:120`), xgboost và random-forest (`ml_predict.py:62`) đều gọi `run_full_analysis`;
   - lstm dựng đầu vào riêng bằng `lstm_data_builder.tinh_meta_lstm` (`lstm_predict.py:169-174`).

### 3.1 meta-learning

| câu hỏi | trả lời | tệp:dòng |
|---|---|---|
| nạp từ đâu, lúc nào | `data/models/meta_learner_{MIỀN}.pkl`, mỗi lần gọi `predict_with_meta` | `meta_learner.py:48` (thư mục), `:84` (tên tệp), `meta_predict.py:111-116` |
| học lại ghi đè gì | **`_retrain_all.py`** ghi đè đúng tệp đang phục vụ: `open(save_path,'wb')` (tệp bị **cắt rỗng trước**) rồi `pickle.dump` | `meta_learner.py:380-396` |
| thiếu tệp | `load()` trả False ⇒ `{'error', 'fallback': True}` ⇒ **không ghi dòng** | `meta_learner.py:403-405` · `meta_predict.py:112-116` |
| hỏng tệp | `pickle.load` lỗi bị **bắt**, `load()` trả False ⇒ như thiếu tệp. Tệp hỏng mà > 0 byte vẫn **qua** phép kiểm 04:00 | `meta_learner.py:410-428` |
| bộ gộp dùng nó | smart-ensemble (chỉ khi vào top-2 theo BT 30 ngày) · combo-super (chỉ khi vào top-3 trong 7) · combo-no-token | xem 3.5–3.8 |
| chỗ báo «đủ» | xem mục 4: (a)(d)(e)(f)(g)(h) | — |
| **kết luận** | Hỏng kiểu «thiếu tệp» thì **ồn**: huỷ cả lượt 04:00. Hỏng kiểu «tệp dở > 0 byte» thì chỉ mất phiếu riêng, còn bộ gộp **thoái hoá im lặng**. Tệp bị cắt rỗng trước khi ghi, nên học lại đổ giữa chừng ⇒ tệp 0 byte ⇒ sáng hôm sau huỷ cả lượt 04:00 | — |

### 3.2 lstm

| câu hỏi | trả lời | tệp:dòng |
|---|---|---|
| nạp từ đâu, lúc nào | `data/models/lstm_{MIỀN}.pt`, mỗi lần gọi `predict_with_lstm` | `lstm_predict.py:32`, `:118-125` |
| học lại ghi đè gì | **chỉ** `_v10646_retrain_guard._retrain` dạy LSTM (`_retrain_all.py` **không** dạy). `train_lstm` gọi `torch.save` vào **chính tệp đang phục vụ** **bên trong vòng epoch**, mỗi lần mất mát kiểm định tốt lên. `best_val_loss` khởi đầu bằng `inf` ⇒ **epoch đầu tiên đã đè bản cũ**, kể cả khi bản mới tệ hơn | `_v10646_retrain_guard.py:141-157` · `lstm_model.py:157`, `:210-228` |
| thiếu tệp | trả `{'error', 'fallback': True}` ⇒ không ghi dòng | `lstm_predict.py:118-123` |
| hỏng tệp | `torch.load` **không** nằm trong try ⇒ ném lỗi ⇒ lớp gọi bắt ⇒ không ghi dòng | `lstm_predict.py:125` · `scheduler.py:2050-2185` |
| đầu vào thiếu | vector meta rỗng (`None`) ⇒ điền **toàn số 0, im lặng**: vẫn ra số, vẫn ghi dòng | `lstm_predict.py:171-174` |
| bộ gộp dùng nó | như meta-learning | — |
| **kết luận** | Học lại đổ giữa chừng ⇒ đang phục vụ một model **dạy dở** mà **không có dấu hiệu nào**: tệp > 0 byte, nạp được, ra số bình thường. Bản cũ chỉ còn trong checkpoint V11184 và **phải gỡ về bằng tay** | — |

### 3.3 xgboost

| câu hỏi | trả lời | tệp:dòng |
|---|---|---|
| nạp từ đâu, lúc nào | `xgboost_{MIỀN}.joblib`, `xgboost_{MIỀN}_scaler.joblib`, `xgboost_{MIỀN}_metrics.json` trong `data/models`, mỗi lần gọi `_predict_with_model` | `ml_models.py:27`, `:84-94`, `:373-394` · `ml_predict.py:53-58` |
| học lại ghi đè gì | `_retrain_all.py` → `train()` → `save()`: `joblib.dump(model)`, rồi `joblib.dump(scaler)`, rồi ghi metrics. Ba lần ghi rời vào tệp đang phục vụ, **không nguyên tử** | `ml_models.py:199`, `:360-371` |
| thiếu tệp model | `load()` trả False ⇒ trả lỗi ⇒ không ghi dòng | `ml_models.py:379-381` · `ml_predict.py:54-58` |
| thiếu scaler | `load()` **vẫn trả True**, `predict_batch` bỏ bước chuẩn hoá ⇒ xác suất sai, **vẫn ghi dòng**. Lúc 04:00 phép kiểm chặn trước; ở **lượt chạy lại MB** thì không có phép kiểm nào | `ml_models.py:385-386`, `:355-356` · `scheduler.py:6325-6665` |
| hỏng tệp (model, scaler hoặc metrics) | `joblib.load` hoặc `json.load` ném lỗi (không có try trong `load()`) ⇒ lớp gọi bắt ⇒ không ghi dòng | `ml_models.py:383-390` |
| bộ gộp dùng nó | **smart-ml luôn luôn** · smart-ensemble (nếu top-2) · combo-super (nếu top-3) · combo-no-token | `scheduler.py:3466-3511`, `:3104`, `:3796` · `combo_super.py:64-69`, `:1401` |
| **kết luận** | Một model ML chạm tới **4/10 phiếu**. Học lại đổ giữa model và scaler ⇒ **model mới + scaler cũ**: không lỗi, không cảnh báo, số sai | — |

### 3.4 random-forest

Giống hệt xgboost, chỉ đổi tên tệp thành `random-forest_{MIỀN}.*` (cùng lớp `MLModel` trong `ml_models.py`). Trong smart-ml, khi random-forest
thiếu thì **xgboost bị nhân đôi** và ngược lại.

### 3.5 smart-ml (phiếu gộp xgboost + random-forest)

- Hàm `_run_smart_ml_ensemble_inner` ở `scheduler.py:3432-3729`.
- Tự chạy lại xgboost rồi random-forest (`:3466-3511`). Mỗi model được ghi lại vào `predictions` theo đường thường.
- **Một model lỗi:** vẫn chạy tiếp, đầu ra **chép top-2 của model còn lại**, lưu ở `:3689` thành **một phiếu đầy đủ**.
- **Cả hai lỗi:** trả lỗi, không ghi dòng.
- Vết của tình trạng thoái hoá **chỉ nằm trong `analysis_text`**. FINAL và mọi bộ đếm coi đây là 1 phiếu bình thường.
- ⇒ Ngày xgboost hỏng, quan điểm của random-forest được tính **hai lần** (phiếu riêng + smart-ml) mà không ai biết.

### 3.6 smart-ensemble (phiếu gộp 2 ML mạnh nhất)

- Hàm `_run_smart_ensemble_inner` ở `scheduler.py:3069-3405`. Đã có dòng mà không bật `force` thì bỏ qua.
- **Chọn top-2 ML theo tỉ lệ BT 30 ngày TRƯỚC khi chạy** (`:3104-3132`).
  - Đọc tỉ lệ lỗi ⇒ mặc định meta-learning + lstm (`:3128-3132`).
- Chạy cả 4 ML và lưu từng dòng (`:3137-3162`), nhưng `results` **chỉ giữ cặp đã chọn**:
  - hỏng 1 trong cặp ⇒ chạy tiếp với 1 model (base_score 1,5);
  - **hỏng cả cặp ⇒ lỗi, dù 2 ML còn lại chạy được**: không lùi sang ML kế tiếp.
- Lưu ở `:3365`. `errors` và `models_used` chỉ nằm trong `analysis_text`.

### 3.7 combo-no-token (không bỏ phiếu)

- `_run_combo_no_token_inner` ở `scheduler.py:3753`. Danh sách 4 ML viết cứng ở `:3796`; dùng model nào chạy được.
- Không vào FINAL, nhưng **có mặt trong mẫu số** của `_post_batch_verify` (`NO_TOKEN_MODELS`, 7 model, `model_registry.py:1034`).

### 3.8 combo-super (phiếu gộp top-3 trong 7 ứng viên)

- **Ứng viên:** danh sách ML viết cứng `ML_MODELS` (`combo_super.py:64-69`, `:1262`, `:1401`). AI lấy từ `AI_MODELS` (`:74-142`) **giao** với
  `get_token_call_roster(execution_class='combo_super')`; đọc roster lỗi thì chỉ dùng ML (`:1413-1434`).
- **Chấm điểm:** `_cham_diem_du_tuyen` (`:400-435`) theo công thức (2×r7 + r30)/3. Sàn `MIN_MAU_DU_TUYEN = 5` (`:303`).
- **Đọc câu trả lời đã lưu:** `_doc_tra_loi_chinh_thuc` (`:1272-1348`).
  - Bỏ dòng shadow, dòng `late` và dòng có `main_numbers` rỗng.
  - **Đọc lỗi ⇒ trả `{}`**.
- **Chọn** (`:1458-1479`): chỉ giữ model **có câu trả lời** (danh sách `thieu_tra_loi`), lấy top-3, buộc ≥1 ML và ≥1 AI **trong số model có câu trả lời**.
  - ⇒ Model thiếu bị **thay im lặng** bằng ứng viên kế tiếp.
  - Không còn AI nào ⇒ `che_do = 'ML_ONLY_THIEU_AI'`. Vẫn ghi dòng, vẫn là 1 phiếu.
- **Vết thoái hoá:** chỉ ghi vào `analysis_text` (`bo_qua_thieu_tra_loi`, `che_do`, `nguon_chinh_thuc`, `:2818-2866`). **Không bắn cảnh báo nào.**
- Không có kết quả nào ⇒ trả lỗi (`:1592`).
- **Ghi dòng:** `save_prediction` ở `:2879`. combo-super là lớp TOKEN ⇒ **lượt sau trong ngày không đè được** (`:2897-2911` · `database.py:2583-2592`).
  - ⇒ Combo chạy lúc ML chưa có dòng thì kẹt ở bản thiếu ML **cả ngày**, dù ML có dòng ngay sau đó.
- **Lịch chạy:** chạy trong chuỗi AI (`scheduler.py:5372-5429`, `force=True`); lỗi thì ghi dòng chẩn đoán rỗng.

### 3.9 Ba model AI (claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b)

| câu hỏi | trả lời | tệp:dòng |
|---|---|---|
| nạp từ đâu | **Không có tệp model.** Gọi nhà cung cấp trong `_run_ai_models_predict`. Roster lấy theo `_CHINH_SACH` CORE | `scheduler.py:4363`, `:4595-4614` · `_v11185_roster_goi_token.py:49-77`, `:275-373` |
| học lại | không áp dụng (học lại hằng tuần chỉ đụng ML) | — |
| lỗi / rỗng / ngoại lệ | `_persist_official_diagnostic_empty_row` ghi **một dòng có `main_numbers=[]`** (ERROR, EMPTY_RESULT, EXCEPTION). Gọi lại tối đa 2 lần | `scheduler.py:4657`, `:5022` |
| quá giờ | **không ghi dòng** ⇒ được nhìn thấy là thiếu | `scheduler.py:4781-4805` |
| cách ly | `_v11184_cach_ly_provider`: lỗi DETERMINISTIC (401/402/403, hết số dư) giữ cho tới khi nhả tay; lỗi TRANSIENT nghỉ 900 giây. Model cách ly bị **trừ khỏi roster gọi**, nhưng **không** trừ khỏi mẫu số phiếu | `_v11184_cach_ly_provider.py` · `_v11185_roster_goi_token.py:275-373` vs `:376-396` |
| bộ gộp dùng nó | combo-super (nếu top-3) · ghi đè bạch thủ V10640 ở MN (gián tiếp: tập «chuyên gia» lấy từ `model_daily_eval`, mọi model đạt ≥35% BT trong 60 ngày và có ≥5 mẫu) | `combo_super.py:1458-1479` · `_v10640_official_perslice_override.py:188-206` |
| đếm phiếu | `_expected_model_count = len(_AA_MODELS) + 1` chỉ dùng để in log | `scheduler.py:4595-4614` |
| **kết luận** | Dòng rỗng do lỗi bị **tính là «đã ra số»** ở (a)(b)(c). Thiếu do quá giờ thì hiện đúng là thiếu. Bỏ một AI bằng **cách ly** thì vẫn thấy (mẫu số giữ nguyên, cảnh báo INFO «thiếu đã biết»). Bỏ bằng **sửa CORE** trong `_CHINH_SACH` thì mẫu số co lại ⇒ **im lặng** | — |

### 3.10 FINAL — `generate_final_bundle` (`main.py:9814`)

- **Đầu vào:**
  - Có chặn đóng băng (`:9839`).
  - Đọc dòng qua `get_prediction_history(surface='official')` (`:9855`; `database.py:3716`: bỏ `shadow_auto_eval` và dòng `late` của hôm nay).
  - Lọc output_eligible (`:9881-9920`). `_CANONICAL_OUTPUT_MODELS` (`:9875`) chỉ dùng khi nạp sổ model lỗi.
- **Cổng BT/WR:** MIN_BT 15 / MIN_WR 30 (`:9929-9930`); ghi đè theo miền MT 14/28, MB 0/0 tức tắt (`:9937`); vòng cổng ở `:9957-10000`.
  - Trần top-13 của MT (`:10009`) không tác dụng khi chỉ có 10 phiếu.
- **Chấm điểm** (`:10043-10211`):
  - dòng số rỗng hoặc sai dạng bị loại;
  - `model_count += 1` ở `:10134`, tức đếm **sau** cổng và sau khi loại dòng rỗng;
  - trọng số = BT/WR × strength/10 × hệ số verdict × hệ số lane;
  - PP-1 bật cho MN/MB (0,85), tắt cho MT; PP-5 tắt.
- **Sau chấm:**
  - bộ nối V10883 (`:10402`, công tắc đọc từ DB, mặc định tắt);
  - ghi đè bạch thủ V10640 ở MN (`:10420`, chỉ MN bật, `_v10640_official_perslice_override.py:69-73`);
  - V10767 / V10789 / V10790 đều tắt;
  - lô 3 (`:10500`), xiên (`:10512-10529`), đồng thuận (`:10532`).
- **Vết:** `source_summary` ghi `total_models`, `output_eligible_row_count`, `incomplete_bundle = model_count < expected_model_count(region)` (`:10720`).
  Lưu bằng `save_final_bundle` (`:10775` · `database.py:4590`).
- **Thiếu model:** FINAL **vẫn dựng** với những phiếu còn lại. Không có điểm chặn nào kiểu «thiếu X thì không xuất».
- **Riêng MN:** bạch thủ có thể bị V10640 đổi theo **ai là chuyên gia đang có mặt**. Thiếu một chuyên gia có thể **đổi thẳng con số bạch thủ**,
  không chỉ đổi trọng số. *(Cách `_choose_specialist` chọn khi chuyên gia vắng: CHUA_XAC_MINH, xem mục 5.)*

### 3.11 Lịch theo miền — vì sao cùng một lỗi cho hậu quả khác nhau

| miền | dòng ML dùng cho FINAL | chạy lại sau cào? | hậu quả khi lượt 04:00 bị huỷ |
|---|---|---|---|
| **MN** | dòng 04:00 | **không** | **Cả ngày không có dòng ML** ⇒ FINAL chỉ còn AI. Combo-super MN (chuỗi AI MN, mặc định 04:15) chỉ còn AI; là lớp TOKEN nên **kẹt bản đó cả ngày** |
| **MT** | dòng 04:00 | **không** (từ V10766 trigger MN chỉ dự đoán lại MB) | như MN |
| **MB** | dòng 04:00, rồi ghi lại ở `rerun_post_mn` / `rerun_post_mt` | **có** (`scheduler.py:6325-6665`, `force=True`, **không có phép kiểm trước**, ML lẻ ở `:6547`) | Lượt chạy lại tự ghi dòng ML (nếu tệp nạp được). Lượt chạy lại **lỗi** ⇒ **dòng cũ (04:00 hoặc post_mn) vẫn nằm**, được đếm như mới, **không cảnh báo**. Sau khi cào MT: chạy lại ML rồi mới chạy chuỗi AI MB (`scheduler.py:1847-1856`) |

Thứ tự lượt 04:00: MT → MN → MB, mỗi miền chạy smart-ensemble → smart-ml → combo-no-token (`scheduler.py:6782` …). Lịch cron ở `:8655-8665`.

### 3.12 Học lại hằng tuần ghi đè thế nào (đây là chỗ FU-493 phải sửa trước)

- **Lịch và đường gọi:**
  - `_run_auto_retrain` (`scheduler.py:8224-8327`) chạy tiến trình con `_v10646_retrain_guard.py --force`, hạn chờ 2.700 giây.
  - Lịch Chủ Nhật 02:00, theo thiết lập `retrain_day` / `retrain_time` (`:9392-9402`).
- **Trước khi ghi:** `_retrain` (`_v10646_retrain_guard.py:91-158`) **chụp checkpoint V11184 trước**. Chụp không được thì **huỷ học lại** (`:99-118`), tức fail-closed đúng.
- **Thứ tự học:**
  1. `_retrain_all.py` dạy meta + xgboost + rf cho 3 miền trên 300 ngày; có model nào lỗi thì thoát 1.
  2. Sau đó dạy LSTM cho từng miền.
- **Ghi đè:** **mọi** bước ghi thẳng vào thư mục đang phục vụ `data/models`. Không có thư mục ứng viên, không đổi tên nguyên tử.
  - Bản thiết kế nguyên tử `_v11188_atomic_retrain.py` (biến `LOTTERY_ML_READ_DIR` / `WRITE_DIR`) ghi rõ «Offline, chưa nối vào production».
    Tìm trong mã không thấy chỗ nào dùng các biến này.
- **Sau khi ghi:**
  - `_v10952_training_journal.canh_bao_tut` (`:184`) **chỉ cảnh báo**: «KHONG tu go ve ban cu, cho owner quyet».
  - `_v11184_retrain_an_toan.go_ve` (`:160`) chỉ được gọi trong phần tự thử của nó. **Không có gỡ về tự động.**
- **Canh độ tươi:** `THRESHOLD_DAYS=8`, nhưng `_newest_model_age_days` lấy tệp **mới nhất** trong mọi model. Một model học lại thất bại tuần
  này tuần khác **không làm guard kêu**, miễn các model khác vẫn mới.

---

## 4. Những chỗ «THIẾU MÀ VẪN BÁO ĐỦ»

Đọc bảng theo cột **«đếm cái gì»**. Một phép đếm chỉ đáng tin khi nó đếm **dòng có số hợp lệ, tạo trước hạn, của đúng roster, với mẫu số
không tự co**. Thiếu một trong bốn điều đó là còn kẽ hở.

| # | chỗ | tệp:dòng | đếm cái gì | thiếu kiểu nào thì vẫn báo «đủ» |
|---|---|---|---|---|
| **(a)** | `_build_official_publish_metadata` → `publish_ready`, và `/api/final-bundle` → `quality` | `main.py:513-640` (`:569-601`) · `main.py:11174`, `:11236-11238` | `output_models = valid ∪ diagnostic_empty`; `publish_ready = len(output_models) >= expected`; `quality = classify_bundle_quality(output_eligible_row_count, EXPECTED_MODEL_COUNT)` | **AI lỗi ghi dòng rỗng ⇒ vẫn tính là đã ra số.** 3 AI cùng lỗi trong ngày ⇒ vẫn `OUTPUT_ELIGIBLE_ROWS_READY` + `COMPLETE`. Trường hợp này chỉ hiện ra ở `non_scoreable_count` (nhãn «…WITH_QUALITY_WARNING»), không phải ở «đủ/thiếu» |
| **(b)** | `output_eligible_completion_daily` (bảng điều khiển hằng ngày) | `main.py:1889-1930` | `COUNT(DISTINCT ai_model)` có **bất kỳ** dòng nào | như (a): dòng rỗng tính là có |
| **(c)** | `_record_draw_availability` → `prediction_completed` (MB_WATCHDOG đọc cờ này) | `scheduler.py:930-1086` (`:958-976`, `:1019-1026`) | **MT/MB:** model trong `get_token_call_roster(…official…)` (**đã trừ cách ly**) có **bất kỳ** dòng `ai_chain` nào + có bundle. **MN:** **chỉ cần có bundle** | **(1)** Chỉ đếm AI, **không đếm ML** ⇒ 4 ML cùng thiếu vẫn «hoàn tất». **(2)** Dòng AI rỗng tính là có. **(3)** Model bị cách ly bị trừ khỏi mẫu số. **(4)** MN chỉ hỏi «có bundle chưa». Nhánh sửa bundle của watchdog cần `ai_chain_rows >= 8` (`:1179`); MB hiện chỉ có tối đa 4 dòng `ai_chain` (3 AI + combo-super) ⇒ nhánh này **gần như không bao giờ chạy** (CHUA_XAC_MINH, mục 5) |
| **(d)** | phiếu **thoái hoá** của smart-ml · smart-ensemble · combo-super | `scheduler.py:3689`, `:3365` · `combo_super.py:1458-1479`, `:2818-2866` | mọi bộ đếm coi mỗi dòng là 1 phiếu | **Model nguồn thiếu ⇒ bộ gộp vẫn ghi đủ dòng.** Ngày xgboost hỏng: smart-ml là bản sao random-forest, smart-ensemble có thể chỉ còn 1 model, combo-super thay ứng viên. Bộ đếm báo **9/10** thay vì «9/10 + 2–3 phiếu thoái hoá». Vết chỉ có trong `analysis_text` |
| **(e)** | **mẫu số tự co** theo sổ model / roster | `database.py:5037-5048` · `scheduler.py:7165` · `_post_batch_verify` `scheduler.py:7207-7259` (`len(NO_TOKEN_MODELS)×3`) | mẫu số = số model **đang được bật** | **Đây là kẽ hở lớn nhất của đề xuất «bỏ một model hỏng»:** bỏ cờ `output_eligible`, đổi `status`, hoặc rút khỏi CORE ⇒ mẫu số **10 → 9** ⇒ mọi phép «đủ» xanh trở lại, dù FINAL thật sự mất 1 phiếu riêng + làm thoái hoá 1–3 phiếu gộp |
| **(f)** | `_v11210_bao_thieu_model` — phép **trung thực nhất** (chỉ đếm dòng có số, không shadow, tạo trước hạn) | `scheduler.py:7153-7204`; chỉ được gọi sau verify (`:1763`, `:1831`, `:1902`, `:2855`) | model có output hợp lệ trước hạn | **(1)** Chạy **sau giờ xổ** ⇒ báo khi đã muộn. **(2)** Mẫu số lấy `get_output_eligible_ids(reg)` ⇒ dính (e). **(3)** Đếm dòng **cũ** (MB) và dòng **thoái hoá** là có. Ưu điểm: tách «thiếu đã biết» (cách ly DETERMINISTIC ⇒ INFO) khỏi «thiếu bất ngờ» (WARNING / CRITICAL) |
| **(g)** | `model_count` · `incomplete_bundle` · `classify_day_status` / `day_governance` · readiness | `main.py:10134`, `:10720`, `:1548-1556` · `database.py:5117` | số model **sau cổng BT/WR** | Không phải «báo đủ khi thiếu» mà **ngược lại**: MN/MT có cổng 15/30, 14/28 nên `model_count` gần như **ngày nào cũng < 10** ⇒ `INCOMPLETE` thường trực. Một model thiếu thật **trộn lẫn** với model bị cổng lọc, **không phân biệt được** ⇒ báo động mất nghĩa. Chính hàm (f) ghi điều này: «MB chỉ 7–8 mỗi ngày dù đủ 11 output» |
| **(h)** | dòng ML **cũ** của MB | `scheduler.py:6325-6665` · `database.py:2673` | có dòng là có | Lượt chạy lại sau cào MN/MT lỗi ⇒ dòng 04:00 (hoặc post_mn) vẫn nằm, được dùng và đếm như dòng mới. Không có cảnh báo nào so `run_source` / giờ tạo với lượt chạy lại mong đợi |

**Những chỗ báo ĐÚNG (để cân bằng):**
- **Thiếu tệp hoặc tệp 0 byte lúc 04:00:** rất ồn. `PREFLIGHT_FAIL` CRITICAL, sau xổ có `OFFICIAL_MODEL_MISSING`, `/api/final-bundle` ra `INCOMPLETE` hoặc `DEGRADED`.
- **AI quá giờ (không có dòng):** (a)(b)(c)(f) đều thấy thiếu.
- **ML lỗi không ghi dòng:** (a)(b)(f) thấy thiếu **phiếu riêng**, nhưng không thấy các phiếu gộp đã thoái hoá (d).

**Trả lời thẳng câu FU-493 — «bỏ một model hỏng rồi để các model còn lại chạy tiếp» hiện **không làm được sạch** với mã này:**

1. **Model hỏng vì thiếu tệp thì các model còn lại không chạy tiếp:**
   - phép kiểm 04:00 **huỷ cả lượt** (7 model × 3 miền);
   - MN và MT **mất toàn bộ ML cả ngày**.
2. **Bỏ cờ `output_eligible` không cô lập được model:**
   - **bộ gộp vẫn đọc nó:** danh sách ML viết cứng ở `scheduler.py:3104`, `:3469-3511`, `:3796`, `:6547` · `combo_super.py:64-69`, `:1262`, `:1401`;
   - **phép kiểm 04:00 vẫn đòi tệp của nó** (`scheduler.py:6995-7001`);
   - **mẫu số co lại** nên mọi phép «đủ» xanh (e).
3. **Bộ gộp tự bù im lặng (d)** ⇒ 10 phiếu **không còn độc lập**: một model còn sống có thể được tính 2–3 lần mà không có dấu vết ngoài `analysis_text`.

**Điều kiện tối thiểu trước khi cho «chạy tiếp khi thiếu»** *(đề xuất, chưa làm, cần owner duyệt — QD-084 / QD-085: đây là việc **an toàn
vận hành**, không phải thử nâng trúng)*:

1. Mẫu số «đủ» là **roster đã chốt trong sổ quyết định**, không tự co theo cờ.
2. Mỗi phiếu gộp ghi rõ **đủ / thoái hoá** thành **cột** (không chỉ trong `analysis_text`), và bộ đếm tính thoái hoá là **thiếu một phần**.
3. Dòng rỗng chẩn đoán **không** được tính là đã ra số.
4. Phép kiểm 04:00 **chỉ loại đúng model hỏng**, không huỷ cả lượt.
5. Học lại ghi vào **thư mục ứng viên rồi đổi tên nguyên tử**, có tự gỡ về khi chỉ số tụt.
6. Báo thiếu **trước hạn**, không chỉ sau xổ.

---

## 5. CHUA_XAC_MINH (chưa xác minh — kèm lý do)

| # | điều chưa chắc | vì sao chưa xác minh được | cách xác minh |
|---|---|---|---|
| 1 | Mã trên máy chủ có **giống** mã trong kho không | nhiệm vụ cấm mở kết nối máy chủ (RM-13) | so sha các tệp: `scheduler.py`, `main.py`, `database.py`, `combo_super.py`, `model_registry.py`, `ml_models.py`, `meta_learner.py`, `lstm_model.py`, `lstm_predict.py`, `_v10646_retrain_guard.py`, `_v11185_roster_goi_token.py` |
| 2 | Giá trị thật của công tắc V10883 (bộ nối official) trong DB máy chủ | đọc từ thiết lập DB (`category official_connector`), không mở DB | đọc bảng thiết lập trên DB máy chủ |
| 3 | Giờ thật của `ai_predict_mn_time` và `retrain_day` / `retrain_time` | lấy từ thiết lập DB; trong mã chỉ thấy giá trị mặc định (MN 04:15, Chủ Nhật 02:00) | đọc thiết lập + `scheduler_logs` (nhớ CỘNG 7 giờ — §55) |
| 4 | Lượt 04:00 thực tế kéo dài bao lâu, và combo-super MN (04:15) có chạy **trước** khi ML MN có dòng không | phụ thuộc thời gian chạy thật; thứ tự trong mã là MT → MN → MB | so `created_at` các dòng ML MN với dòng combo-super MN, nhiều ngày |
| 5 | Lượt guard học lại 06:30 (nếu có) có thật sự cài trong cron máy chủ không | chỉ thấy job trong `scheduler.py`; crontab hệ thống không đọc được từ máy dev | `crontab -l` trên máy chủ (khi được phép) |
| 6 | Nguồn dữ liệu của `get_model_bt_rates` / `get_model_win_rates` (dùng để chọn cặp smart-ensemble và cổng BT/WR) | chưa đọc thân hàm | đọc `database.py` |
| 7 | Hành vi thật của MB_WATCHDOG sau nhánh sửa bundle | Nhánh `ai_chain_rows >= 8` (`scheduler.py:1179`) có vẻ không bao giờ tới vì MB chỉ có ≤ 4 dòng `ai_chain`. Nhánh chạy lại chuỗi AI (`:1202`) có thể vướng chặn trùng của `_run_ai_predict_job` (`:5860-5879`) **trước** khi gọi `generate_final_bundle` (`:5889`). T10 chốt 17:55 dựng lại FINAL nên giảm rủi ro | đọc kỹ `_run_ai_predict_job` + `scheduler_logs` của `mb_watchdog` |
| 8 | Trang công khai `/du-doan` hiển thị «đủ / thiếu» thế nào | chỉ đọc `/api/final-bundle` (route admin), chưa đọc route `/du-doan` | đọc route `/du-doan` trong `main.py` |
| 9 | `_ti_le_bach_thu` (thước chấm combo-super) đọc gì khi model vắng nhiều ngày | chưa đọc thân hàm | đọc `combo_super.py` |
| 10 | `_choose_specialist` (V10640, MN) chọn thế nào khi chuyên gia vắng mặt hôm nay | nằm trong `_materialize_experimental_preview_shadow.py`, chưa đọc | đọc hàm đó |
| 11 | `_run_free_model_prediction` có kiểm `status` trong sổ model không (tức đổi `status` sang REMOVED có dừng được model trong các danh sách viết cứng không) | chưa đọc phần kiểm trạng thái trong hàm này | đọc `scheduler.py:2050-2185` kỹ phần đầu |
| 12 | Có lượt dự đoán nào chạy **trong** lúc học lại (Chủ Nhật 02:00–02:45) không, tức có nguy cơ đọc tệp ghi dở không | phụ thuộc lịch thật + gọi tay | đối chiếu `training_history` (lưu ý HAI quy ước giờ — §55) với `predictions.created_at` |

*Tệp này không chứa thông tin đăng nhập, khoá hay địa chỉ máy chủ.*
