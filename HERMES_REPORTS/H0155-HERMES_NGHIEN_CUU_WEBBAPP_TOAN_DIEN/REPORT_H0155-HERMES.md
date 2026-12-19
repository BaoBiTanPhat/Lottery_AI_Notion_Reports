# NGHIÊN CỨU TOÀN DIỆN CƠ CHẾ WEBBAPP LOTTERY (BẢN SAO)

> Ngày: 2026-12-19 · Nguồn: mã nguồn bản sao `/root/Lottery_AI_Test/web/backend/` (CHỈ ĐỌC — không sửa, không gọi API, không chạy dịch vụ).
> Quy ước: mỗi khẳng định kèm `tệp:dòng`. Không in khoá API. Các tệp `.bak`, `local_backup`, `_staged`, `_tmp` bị loại khỏi kết quả.
> Tệp trục chính: `main.py` (22.509 dòng — app FastAPI + tổng hợp bundle), `scheduler.py` (10.323 dòng — lịch APScheduler + chuỗi vận hành), `database.py` (5.248 dòng — schema + trọng số + verify), `gpt_analyzer.py` (6.851 dòng — gọi AI), `combo_super.py` (2.965 dòng — phiếu combo), `rule_engine.py` (864 dòng — luật đào), `scraper.py` (~1.200 dòng — cào kết quả), `model_registry.py` (sổ đăng ký model).

---

## 1. PIPELINE TỔNG THỂ: cào kết quả → feature → 10 model → TOTAL → final_bundles

### 1.1 Cào kết quả xổ số (scrape)

- Điểm vào: `scraper.py:1116` `scrape_region(target_date, region)` — bộ chọn nguồn v3: thử nhiều nguồn, đồng thuận chéo giữa các nguồn, so số chữ số, so tập đài theo lịch (`scraper.py:1049` `_chon_ket_qua_v3`, bản an toàn `scraper.py:1103`).
- Hai họ nguồn HTML: XSKT (`scraper.py:486` `scrape_xskt`, parse MN/MT `scraper.py:314`, MB `scraper.py:414`) và XSDP (`scraper.py:788` `scrape_xsdp`). Mỗi yêu cầu HTTP có retry: `scraper.py:42` `_fetch_url_with_retry(url, timeout=20, max_retries=3, backoff_base=1.0)`.
- Kiểm thẻ giải (đủ các giải, đúng định dạng): `scraper.py:160` `validate_prize_card(result, region)` → trả `valid`.
- Lưu vào bảng `lottery_results` qua `database.py:60-70` (schema: `UNIQUE(date, region, station)`, `prizes_json`, `tail_db` = 2 số cuối Giải Đặc Biệt, `tail_g8` = 2 số cuối Giải 8).
- Job cào chính: `scheduler.py:1663` `_run_auto_update(region)` (async, chạy nền) — wrapper đồng bộ cho APScheduler: `scheduler.py:2970` `_sync_auto_update`.
- Vòng chờ đủ dữ liệu: trần 30 phút / 1.800 giây (`scheduler.py:1774-1775` `_max_retry=30`, `_V3_HAN_CHO_GIAY=1800`), chỉ dò khi đủ đài theo `EXPECTED_STATION_COUNT` (`scheduler.py:116-127`: MN thường 3 đài, thứ 7: 4; MT 2-3 theo thứ; MB luôn 1) + kiểm D2 (đủ thẻ giải từng đài, `scheduler.py:1789-1792`).
- Khoá sau verify: `scheduler.py:1729-1737` — cờ `{region}_verified == '1'` ⇒ **cấm cào lại/dò lại** (Owner-Lock L1, «truth bất biến sau verify»).
- Bổ sung đài thiếu (chỉ THÊM đài chưa có, đủ thẻ, không ghi đè, không gọi dự đoán): `scheduler.py:3006` `_bo_sung_dai_thieu`; lịch: 35 phút sau giờ cào mỗi miền + 19:40 cả ba miền hôm nay + 04:40 cả ba miền hôm qua (`scheduler.py:8869-8876`, thiết kế FU-539/QD-103).

### 1.2 Verify dự đoán theo kết quả thật

- `database.py:2833` `verify_prediction(...)`: mỗi model verify ĐỘC LẬP; status = `WIN` / `LOSE` / `PARTIAL` (chốt 2 số trúng 1) / `PENDING` (`database.py:97`); `hit_level` = `DB` / `G8` / `OTHER` / `MULTI` (`database.py:100`).
- Station-count lock (`database.py:2888-2917`): đã verify mà số đài KHÔNG tăng ⇒ giữ nguyên kết quả; số đài tăng ⇒ unlock + re-verify (vd MN thứ 7: 1 đài → 4 đài).
- Thiếu kết quả thật ⇒ KHÔNG verify (tránh LOSE giả): `database.py:2856-2862`.
- Verify bundle: `database.py:4821` `verify_final_bundle` (status từng sản phẩm BT/lo2/lo3/xien2/xien3).

### 1.3 Feature (đầu vào cho ML và prompt AI)

- `feature_engineering.py:27` `analyze_prize_positions` (vị trí giải), `:113` `analyze_sum_mod_patterns` (tổng, mod), `:187` `analyze_gap_patterns` (khoảng gan, 60 ngày), `:293` `format_features_for_prompt` (nén feature thành văn bản cho prompt AI).
- Đầu vào chung của 4 ML: `meta_predict.py:44` `extract_prediction_features(analysis, region, target_date, include_same_day_cross)` — bộ candidate số kèm vector feature; XGB/RF dùng lại đúng pipeline này (`ml_predict.py:60-70`).

### 1.4 Mười phiếu chính thức (QD-080 · QD-087)

Danh sách canonical 10 phiếu, fail-closed trong bundle: `main.py:9875-9880`:

```
claude-opus-4-6 · gemini-3-flash · gpt-oss-120b     (3 AI)
meta-learning · lstm · xgboost · random-forest       (4 ML)
smart-ensemble · smart-ml · combo-super              (2 smart + 1 combo)
```

- **4 ML** chạy qua `scheduler.py:2350` `_run_free_model_prediction_inner`: meta-learning → `meta_predict.py:87` `predict_with_meta` (meta-model đã train, thiếu ⇒ lỗi gọn `meta_predict.py:107-111`); lstm → `lstm_predict.py:92` `predict_with_lstm` (mô hình `ml_models_data/lstm_{region}.pt`, `lstm_predict.py:118`, thiếu torch ⇒ lỗi gọn `:113-115`); xgboost → `ml_predict.py:153`, random-forest → `ml_predict.py:165` (cùng lõi `_predict_with_model` `ml_predict.py:28`). Kết quả lưu qua `save_prediction` với `strength` + `verdict` (`scheduler.py:2430-2445`).
- **smart-ensemble** = gộp 2 ML (mặc định meta+lstm, chọn top-2 theo BT-rate 30 ngày — `scheduler.py:3376-3404`; từ V16.5 có thể là cặp khác như xgboost+rf): `scheduler.py:3341` `_run_smart_ensemble_inner` (xem mục 2).
- **smart-ml** = gộp XGBoost + Random Forest: `scheduler.py:3704` `_run_smart_ml_ensemble_inner` (cùng thuật toán overlap như smart-ensemble).
- **3 AI** chạy tuần tự qua `scheduler.py:4635` `_run_ai_models_predict` → `gpt_analyzer.py:5924` `analyze_and_predict`; định tuyến theo tên model (`gpt_analyzer.py:5961-5974`): `is_claude` → `_call_anthropic` (`:3409`), `is_gemini` → `_call_gemini` (`:3537`), `is_openrouter` (gồm gpt-oss-120b) → `_call_openrouter` (`:3969`), `is_openai` → `_call_openai` (`:3234`), `is_deepseek` → `_call_deepseek` (`:3652`). Thiếu khoá ⇒ trả lỗi gọn, không sập (`:5976-6037`).
- **combo-super** (V11222): KHÔNG gọi provider, KHÔNG chạy lại ML — đọc câu trả lời CHÍNH THỨC đã lưu của top-3 model được chọn: `combo_super.py:1353` `run_combo_super`, đọc lưu ở `combo_super.py:1274` `_doc_tra_loi_chinh_thuc` (docstring `combo_super.py:1365-1372`).
- Sổ đăng ký model: `model_registry.py` `MODEL_REGISTRY` (vd `claude-opus-4-6` `:111`, `gpt-oss-120b` `:489`, `gemini-3-flash` `:632`, `smart-ml` `:844`, `combo-super` `:891`); cổng «được bỏ phiếu» = `model_registry.py:950` `get_output_eligible_ids(region)` — kèm lọc roster QD-080 cho model gọi-token trực tiếp.

### 1.5 Tổng hợp TOTAL → final_bundles

- Hàm TỔNG duy nhất: `main.py:9814` `generate_final_bundle(date_str, region)` — 3 lớp kiến trúc (docstring `main.py:9815-9823`): (1) raw predictions bảng `predictions`, (2) chính sách bảng `prediction_policies`, (3) lưu bảng `final_bundles` qua `database.py:4590` `save_final_bundle` (upsert `UNIQUE(date, region)`, tăng `bundle_version`, reset trạng thái verify về PENDING).
- Gọi lần cuối trong ngày: `scheduler.py:7701` `_run_t10_chot_job(region)` — «T-10 chốt» regen bundle 1 lần trước mốc freeze.
- Freeze (total bất động): `_v10782_freeze` — sau mốc :55 của miền, bundle đã tồn tại ⇒ chặn mọi regen (`main.py:9835-9852`, `database.py:4636-4654`); bundle đã verify ⇒ FREEZE-GUARD chặn overwrite trừ `force` (`database.py:4622-4634`).
- Lưu với `generation_method='weighted_voting_wr'` (`main.py:10785`; cột mặc định `database.py:401`, tham số `database.py:4593`).

### 1.6 Lịch chạy ngày (APScheduler, múi giờ Asia/Ho_Chi_Minh)

- Khai báo: `scheduler.py:8811` `init_scheduler()`; múi giờ SSOT `scheduler.py:8818`.
- Cào+dự đoán mỗi miền: job `auto_mn` / `auto_mt` / `auto_mb` (`scheduler.py:8838-8862`) — MT cào xong chạy tiếp dự đoán MB, MB cào xong verify (tên job `:8845-8858`).
- Bổ sung đài thiếu: `scheduler.py:8869-8876` (+19:40 `:8878-8880`, +04:40 `:8886-8888`).
- Optimizer trọng số, weekly rule mining, retrain, đánh giá MDE, T-10 chốt, các job đêm 23:35→23:50 và 19:00→19:25: `scheduler.py:8898-9792` (bảng đầy đủ tại `init_scheduler`).
- Giờ hạn output (luật §55): MN 15:45 · MT 16:58 · MB 17:58 — các mốc AI MT/MB `scheduler.py:8991-9004`, watchdog AI MN `:9040-9056`.

---

## 2. CÁCH TOTAL/TỔNG HỢP CHỌN SỐ (weighted_voting_wr)

Thứ tự xử lý trong `generate_final_bundle` (`main.py:9814-10800`):

1. **Lọc đầu vào**: lấy raw predictions `surface='official'` (`main.py:9855-9858`) → chỉ giữ model output-eligible (registry `model_registry.py:950`; registry lỗi ⇒ allowlist cứng 10 phiếu `main.py:9875-9880`; guard lỗi toàn bộ ⇒ KHÔNG tạo bundle — fail-closed, `main.py:9912-9920`).
2. **Cổng WR/BT** (Step 2b): model có đủ ≥5 mẫu BT thì dùng `bt_rate`, nếu không dùng `win_rate`; ngưỡng mặc định MIN_BT_FOR_VOTING=15 %, MIN_WR_FOR_VOTING=30 % (`main.py:9929-9930`); override theo miền: **MB 0/0 (tắt cổng — QD-087 Câu B, cả 10 phiếu luôn tính), MT 14/28** (`main.py:9937-9940`).
3. **Cap số phiếu**: chỉ MT — giữ top-13 model mạnh nhất theo BT-rate + WR tiebreak (`main.py:10009-10033`, V10752).
4. **Chấm điểm từng số** (Step 3, `main.py:10035-10211`):
   - `score = effective_weight × strength_weight × verdict_weight × lane_weight × position_weight` (docstring `main.py:9823`; lắp ráp `main.py:10172`, `:10188`).
   - `effective_weight` = **bt_weight** nếu model ≥5 mẫu BT, ngược lại **wr_weight** (`main.py:10137-10142`); wr_weight = win_rate chuẩn hoá tổng = 1 (`database.py:3322-3339`, tính WR với PARTIAL = nửa thắng `:3326`); bt_weight = bt_rate chuẩn hoá (`database.py:3344` `get_model_bt_rates`).
   - `strength_weight = strength / 10` (`main.py:10146`).
   - `verdict_weight`: CHOT/CHOT_HA = 1,5; SKIP/BO_QUA = 0,7 (nếu bt≥25 % hoặc wr≥38 %) hoặc 0,4; còn lại 1,0 (`main.py:10149-10158`).
   - `lane_weight`: MT `rerun_post_mn` = 1,15 · MT `ai_chain` = 0,95 · MB mọi nguồn = 1,0 (`main.py:10164-10169`).
   - `position_weight`: top1 = 1,0; top2 = 0,75 (MN) / 0,82 (MB,MT) + 0,05 nếu model chất lượng, trần 0,9 (`main.py:10177-10185`).
5. **Bộ giảm/khuyến khích sau chấm**:
   - PP-1 Convergence dampener: số có ≥3 voter tự gắn nhãn herding (`[CONV-DOWNGRADE]`/`[DIVERSITY-V10.5]`) bị ×0,85 — **tắt cho MT** (`main.py:10217-10301`).
   - PP-5 Family diversity bonus (≥2 họ AI_TOKEN/NO_TOKEN/COMBO cùng chọn ⇒ ×1,15): hiện **đang TẮT** (`main.py:10312` `ENABLE_FAMILY_BONUS = False`).
6. **Xếp hạng**: `ranked = sorted(number_scores.items(), key=lambda x: -x[1])` — không tie-break phụ ở tầng bundle (`main.py:10352`). Quan sát hội tụ (chỉ log, không đổi điểm) `main.py:10360-10380`.
7. **V10883 connector** (đấu nối owner, mặc định no-op, chỉ được đổi thứ tự `ranked`): `main.py:10402-10410`.
8. **Overrides bạch thủ** (từng cờ, ghi vết `_bt_ghi_de`): V10640 MN per-slice (`main.py:10417-10431`) → V10767 MB prev-day ML-plurality (`:10437-10453`) → V10789 MB lane promote (`:10455-10474`) → V10790 MT lane promote (`:10476-10495`).
9. **Lắp 5 thẻ sản phẩm**: xem mục 6.
10. **Consensus**: top-voters ≥4 = strong, ≥2 = moderate, còn lại weak (`main.py:10531-10538`).
11. **Ghi vết**: `source_summary` đầy đủ (ranked_numbers, score_breakdown, model_wr/bt, lane votes, gate diagnostics, anti-trap…) `main.py:10677-10772`; anti-trap «số đã phát ở miền trước cùng ngày» chỉ cảnh báo, không đổi số (`main.py:10646-10675`).

Cơ chế gộp của 2 phiếu smart (overlap-first):

- smart-ensemble: chạy cả 4 ML nhưng chỉ 2 model top-BT vào gộp (`scheduler.py:3376-3404`); số trùng (overlap) xếp TRƯỚC, tie-break theo tổng hạng → hạng tốt nhất → số (`scheduler.py:3463-3464`); phần còn lại xếp đan xen theo trọng số WR 14 ngày (`scheduler.py:3470-3492`); «model trội»: WR lệch >15 điểm ⇒ model mạnh chiếm hết slot (`scheduler.py:3496-3503`).
- smart-ml: cùng thuật toán cho cặp XGBoost+Random Forest (`scheduler.py:3704-3760`).

Cơ chế combo-super (UNIFIED TOP-3, V11222):

- Chọn top-3 trong pool 4 ML + AI thuộc roster miền: chấm điểm bạch thủ 2×7 ngày + 30 ngày, nhóm đủ `MIN_MAU_DU_TUYEN` lượt xếp trước (`combo_super.py:1446-1456`, `_cham_diem_du_tuyen` `:402`); chỉ chọn model ĐÃ CÓ câu trả lời chính thức hợp lệ lúc combo chạy (`combo_super.py:1459-1464`); bảo đảm ≥1 ML + ≥1 AI (`combo_super.py:1470-1476`); thiếu AI ⇒ chế độ `ML_ONLY_THIEU_AI` (`combo_super.py:1481`).
- Chấm điểm (Phase 3): ML theo xác suất thật của model (`combo_super.py:1650-1688`); AI trọng số `_adaptive_weight × ai_weight_mult` (`:1792-1818`); trọng số thích nghi WR động trong [0,3; 2,0] (`:1634-1643`); cổng AI MB tốt nghiệp theo WR AI tốt nhất (0,50/0,30/0,15/0,10 — không bao giờ cắt AI hẳn, `:1747-1784`).
- Bonus: chống bầy đàn ML — 4/4 ML đồng ý mà 0 AI ⇒ ×0,85 (`:1690-1726`); AI-consensus ≥3 AI ⇒ ×1,50 hoặc chèn số mới ở mức trung vị (`:1830-1856`); diversity ML+AI +0,15/AI (≤2) (`:1868-1871`); bonus 2/3/4 ML theo bảng `_get_region_scoring` (`:1874-1882`); XGB-primary boost theo miền (`:1884-1891`).
- Luật: Phase 3c luật tay prize + Phase 4 luật đào + learned weights + knowledge weights — hiện hành trạng thái theo cổng QD-091/QD-095 (mục 3).
- Xếp hạng cuối: sort theo score → số voter → xác suất ML (`combo_super.py:2258-2263`); lọc nóng-lạnh `_apply_hot_cold_post_filter` (`:597`, gọi ở `:2266`); chọn top `COMBO_TOP_N` với ngưỡng cách điểm `SCORE_GAP_THRESHOLD` (`:2283-2299`); rỗng ⇒ lấy top đầu tiên (`:2301-2303`).

---

## 3. LUẬT / QUY LUẬT SOI CẦU

Hai kho luật chính + một cổng điều khiển chung:

- **Cổng chủ**: `main.py:129` `MINED_RULES_MODE = 'off'` và `main.py:133` `MINED_RULES_APPLY_TO = 'all'` — mọi nhánh dùng luật (combo-super Phase 3c/4, scheduler) đều đọc cặp cờ này; không đọc được cờ ⇒ coi là `'off'` (fail-closed, `combo_super.py:1941-1945`, `:2128-2132`, `:2153-2157`). `'off'` ⇒ luật tay lẫn luật đào KHÔNG cộng/chèn điểm; nhãn «Luật: TẮT» ghi vào reasoning (`combo_super.py:2563-2572`, QD-096).

### 3.1 Luật TAY — bảng `pattern_rules`

- Schema: `database.py:168-190` (`name`, `region`, `source_region` (AUTO = MN cho MT, MT cho MB), `day_of_week`, `station`, `priority` 1-3, `condition_type`/`condition_source`/`condition_operator`/`condition_value`, `suggested_numbers`, `reason`, hiệu quả `times_applied/times_won/win_rate`).
- Đọc: `database.py:4318` `get_pattern_rules(region, day_of_week, active_only)` — sắp theo `priority ASC, win_rate DESC`.
- Dùng trong combo-super Phase 3c «Prize-Based Pre-filter (Soi Cầu Theo Giải)» (`combo_super.py:1915-2147`): chỉ luật `condition_type` tiền tố `prize_*`, ánh xạ giải qua `PRIZE_CONDITION_MAP` (`:1920-1930`); tìm kết quả nguồn lùi 1-14 ngày (`:1996-2016`); rút đuôi 2 số từ giải chỉ định (`:2044-2053`); hội tụ đa giải +0,50 (`:2088-2090`); chèn số luật «guarded injection» tối đa 2 số, chỉ luật tier READY_STRONG/READY_WITH_CAUTION + priority ≤2 (`:2075-2114`); CHỐT GẤP: số hội tụ nhiều luật +0,40/0,80 theo mode (`:2126-2145`).
- API quản trị luật tay: `main.py:3551` `api_get_rules`, `:3566` `api_create_rule`, `:3585` `api_update_rule`, `:3609` `api_delete_rule`, `:3629` `api_toggle_rule`.

### 3.2 Luật ĐÀO (mined rules engine V2) — `rule_engine.py`

- Điểm vào: `rule_engine.py:307` `extract_rule_candidates_v2(target_region, target_date, runtime_mode)` với 4 mode `off|shadow|soft|active`; bucket theo miền + thứ (`:333-335`).
- Chất lượng bucket: `BUCKET_QUALITY_TABLE` — bucket yếu (dưới ngưỡng miền) bị siết xuống chỉ lấy tier `READY_STRONG` (`:360-376`); 0 luật READY_STRONG ⇒ lấy top-1 READY_WITH_CAUTION (`:394-403`).
- Phân loại luật theo `prediction_use`: `DIRECT_TOP2_CORE` / `DIRECT_TOP2_EXTENDED` / support (`:408-416`); bảng boost theo mode `BOOST_TABLE`, thưởng hội tụ `CONVERGENCE_BONUS` + trần `CONVERGENCE_MAX_TAILS` (`:419-421`).
- Output: `candidate_tails` (đuôi → mức boost), `convergence_map` (đuôi → số luật hội tụ), `rules_triggered`, `summary` (`:317-331`).
- Tra boost cho một số: `rule_engine.py:716` `get_boost_for_number(number, rule_result)`.
- Bản cũ (không dùng nữa): `extract_rule_candidates` `rule_engine.py:702`.

### 3.3 Các quy luật khác

- **Số gan** (số từ G8/ĐB chưa xổ lại ở bất kỳ giải nào): `main.py:4122` `api_so_gan`; công cụ lọc 2 số cuối `filter_2_so_cuoi.py` (`merge_rules` `:134`, `extract_tails` `:204`, `calculate_frequency` `:235`, `cross_reference` `:245`).
- **Cross-region** (số trending liên miền): `cross_region.py` — trong combo-super hiện chỉ TRACE, không cộng điểm (`combo_super.py:1893-1913`).
- **Learned weights** (hệ số tự học theo miền + thứ trong tuần, min_samples): `database.py:4530` `get_learned_weights`; áp trong combo-super Phase 6 (`combo_super.py:2189-2219`) với các factor `ml_consensus` / `ai_confirm` / `manual_rules`.
- **Knowledge weights** (3 nguồn kiến thức: prompt giảm dần · AI tăng dần · quy luật luôn 30 %): `knowledge_weights.py:157` `calculate_knowledge_weights`; áp nhân điểm trong combo-super (`combo_super.py:2221-2256`, trọng số mặc định 0,50/0,20/0,30 `:2225`). Hàm `get_p1_rules_numbers` (`knowledge_weights.py:245`) đã bị GỠ khỏi combo-super (FU-491, `combo_super.py:2305-2313`).
- **Luật cầu thủ công ngoài bảng**: không tồn tại bảng «cau_registry» riêng; không có họ quy tắc đầu-đuôi/chạm tách biệt — các khái niệm này nằm trong `condition_type` của `pattern_rules` (hiện chủ yếu `prize_*`) và trong prompt của AI (`gpt_analyzer.py:2061` `build_system_prompt`, `:2449` `create_analysis_prompt` — prompt có mục ngưỡng Strength: ≥confirm CHỌN 1 SỐ, skip…confirm−0,1 CHỌN 1-2 SỐ, <skip TÍN HIỆU YẾU, `gpt_analyzer.py:2035-2051`).
- Hiệu quả luật được đo: bảng `pattern_effectiveness` + `rule_effectiveness` (`database.py:191-217`), đọc `database.py:4505` `get_pattern_effectiveness`.

---

## 4. STRENGTH / VERDICT CỦA TỪNG MODEL

- **Cột chung**: `predictions.strength REAL` thang 0-10, `verdict` (`CHOT_HA`/`SKIP`), `verdict_reason` (`database.py:90-95`).
- **3 AI**: model tự ra JSON theo «PHASE-FIRST JSON CONTRACT»; thiếu trường bắt buộc ⇒ gọi lại 1 lần với prompt sửa chữa, vẫn thiếu ⇒ báo lỗi contract (`gpt_analyzer.py:6500-6533`); parse JSON lệch đầu qua `_parse_ai_json_payload` (`:1499`). Trần MB cứng: strength > 6,0 ⇒ cắt về 6,0, giá trị gốc lưu khoá `*_truoc_tran_mb` (`gpt_analyzer.py:6543-6557`, «V14: MB-HARD CONFIDENCE CAP ENFORCEMENT»). Strength/verdict model tự khai được ghi trace (`:6373-6405`), có cổng hiệu chỉnh ngoài: `prediction_guard.py:161` `apply_prediction_guard` (so WR 14 ngày, min strength để CHOT, số trùng ngày trước — áp cho combo-super tại `combo_super.py:2426-2444`).
- **combo-super** — strength thực nghiệm: bảng nền theo số ML đồng ý `CONSENSUS_STRENGTH` {4:7,0 · 3:6,0 · 2:5,0 · 1:3,5 · 0:2,5} (`combo_super.py:2349-2355`), cộng wr_modifier (−0,3…+0,5 theo WR trung bình, `:2358-2364`), ai_bonus ≤0,5 (`:2367-2368`), cross-region +0,3 (`:2371`), diversity +0,1/0,3 (`:2374-2375`), kẹp [3,0; 9,0] (`:2377-2380`). Verdict = CHOT / CHOT_HA / SKIP theo ngưỡng thích nghi `_get_adaptive_thresholds` (`:706`, áp `:2396-2424`); nếu ngưỡng đồng thuận > số nguồn ⇒ SKIP cố định có ghi rõ lý do (`:2421-2424`).
- **LSTM**: độ tin cậy từ phân phối xác suất — `lstm_predict.py:49` `calculate_confidence` (ngưỡng theo miền `CONFIDENCE_THRESHOLDS` `:44-46`, mức HIGH/MEDIUM/LOW/VERY_LOW, confident ⇒ lấy top-5 thay vì top-10).
- **XGB/RF/meta**: số chọn theo xác suất mô hình (meta_prob / ml_probs — `meta_predict.py:122-130`, `combo_super.py:1659-1667`); strength/verdict lưu từ kết quả model qua `scheduler.py:2439-2441`.
- **Tầng bundle**: strength model đi vào `strength_weight = strength/10` (`main.py:10146`); verdict đi vào `verdict_weight` 1,5 / 0,7 / 0,4 / 1,0 (`main.py:10149-10158`); hai cổng loại phiếu theo strength/verdict mặc định TẮT (`ENABLE_STRENGTH_HARD_EXCLUDE`/`ENABLE_VERDICT_HARD_EXCLUDE` = False, `main.py:9949-9950`).
- **Khuyến nghị cách chơi** (không đổi số): `main.py:10939` `_confidence_gate(reg, bt_votes)` — <3 vote = SKIP (lịch sử thua), MN ≥5 vote = CAUTION (bẫy hội tụ), còn lại PLAY; kèm tỉ lệ trúng lô lịch sử nhóm verdict `PLAY_VERDICT_HITRATE` (`main.py:10932-10936`). `main.py:10960` `_play_reco_today` đọc bundle gần nhất, quyết 1 số hay song-thủ theo ngưỡng đồng thuận số phụ `PLAY_SP_SONGTHU_THRESHOLD = {MN: None, MT: 3, MB: 5}` (`main.py:10923`).

---

## 5. FALLBACK / CỔNG DỮ LIỆU

### 5.1 Cào và đủ dữ liệu

- Retry HTTP 3 lần + backoff: `scraper.py:42`; ghi log lỗi cào: `scraper.py:58`.
- Vòng chờ đủ đài: `scheduler.py:1783-1792` (đối chiếu `EXPECTED_STATION_COUNT` `:116-127` + thẻ giải D2); trần thời gian 1.800 giây (`:1775`).
- Cổng chuỗi liên miền: MT chỉ dự đoán khi MN đã đủ, MB cần MN+MT — `scheduler.py:1114` `_upstream_results_complete`; watchdog MB `scheduler.py:1144`, MT `:1234`, chuỗi trễ `:1307`, cào bù trễ `:1483` `_delayed_rescrape_job`.
- Bổ sung đài thiếu sau trần: `scheduler.py:3006` (chỉ thêm, không ghi đè; không dò lại khi đã verify — L1 lock).

### 5.2 Khoá chống ghi đè

- `WRITE_BLOCKED_POST_VERIFY` — miền đã verify ⇒ cấm cào lại/dò lại (`scheduler.py:1729-1737`).
- Station-count lock khi verify dự đoán (`database.py:2888-2917`).
- FREEZE-GUARD bundle đã verify (`database.py:4622-4634`); FREEZE-55 sau mốc :55 (`database.py:4636-4654`, `main.py:9835-9852`); T-10 chốt là lượt regen cuối (`scheduler.py:7701-7738`).
- Run-id chống nhiễu giữa các miền chạy song song (`scheduler.py:1688-1707`).

### 5.3 Model/provider hỏng

- Cách ly provider: `_v11184_cach_ly_provider` — lỗi DETERMINISTIC (401/402/403/hết tiền/sai khoá) không cooldown theo thời gian; ghi nhận sau mỗi lỗi gọi (`gpt_analyzer.py:6347-6355`); nhả cách ly chỉ sau lượt gọi thử thành công.
- Cầu dao OpenRouter: `gpt_analyzer.py:3815` `_openrouter_circuit_check`, mở/đóng `:3838`, phân loại lỗi `:3849` (retry trong `_call_openrouter` `:4070-4172`).
- Preflight trước batch: `scheduler.py:2648` `_preflight_check_provider_runtime`, `:7244` `_preflight_check_model_artifacts`.
- Model AI lỗi ⇒ lỗi gọn, không sập; combo-super thiếu AI ⇒ `ML_ONLY_THIEU_AI` (`combo_super.py:1481`); combo thiếu hết ⇒ trả error (`:1594-1597`); smart-ensemble thiếu 2 model ⇒ error (`scheduler.py:3436-3439`); ML thiếu mô hình đã train ⇒ error + `fallback: True` (`meta_predict.py:107-111`, `ml_predict.py:52-55`).
- Timeout cứng từng lời gọi model: `scheduler.py:284-337` (`_start_timed_model_call` / `_await_model_call_to_hard_timeout`).

### 5.4 Cảnh báo

- `system_alerts` qua `scheduler.py:7383` `_create_alert`; thiếu model official trước hạn output ⇒ CRITICAL/WARNING, tách «thiếu đã biết» (đang cách ly tiền/khoá) mức INFO: `scheduler.py:7425` `_v11210_bao_thieu_model`.
- Kiểm số phiếu sau batch: `scheduler.py:7479` `_post_batch_verify`; đối chiếu latency ghi DB vs trace: `scheduler.py:4582` `_doi_chieu_dong_ho`.
- Cổng publish: `main.py:382` `get_expected_output_model_count`, `:395` `_build_model_count_publish_gate`; mẫu số theo roster miền `database.py:5032-5037` `expected_model_count(region)`.
- Snapshot/so sánh predictions trước-sau: `scheduler.py:6940` `_snapshot_predictions`, `:6969` `_compare_predictions`.

---

## 6. NĂM SẢN PHẨM (BT · lô 2 · xiên 2 · xiên 3 · 3 càng)

Lắp trong `generate_final_bundle` (`main.py:10412-10529`), chính sách đọc từ bảng `prediction_policies` (các khoá `single_pick`, `two_pick`, `lo3_prefix`, `xien2`, `xien3` — `main.py:10383-10394`):

1. **Bạch Thủ (BT)** = `ranked[0]` — số điểm cao nhất sau mọi cổng (`main.py:10412-10413`); có 4 lớp override theo miền có cờ bật (V10640 MN · V10767 MB · V10789 MB · V10790 MT, `main.py:10417-10495`), ngày ghi đè thì vết ghi rõ hạng thật theo điểm (`main.py:10554-10577`).
2. **Lô 2 số** = BT + số mạnh nhất còn lại (`main.py:10433-10435`).
3. **Xiên 2** = top1 + top2 theo bảng điểm (`main.py:10511-10512`).
4. **Xiên 3** = top1+top2+top3, chỉ khi `score(rank3)/score(rank1) ≥ gate_threshold` (mặc định 0,40 từ policy) (`main.py:10514-10529`).
5. **3 càng (lô 3)** = `main.py:10803` `_generate_lo3_frequency(bach_thu, region, date_str)`: quét `lottery_results` 180 ngày gần nhất (`main.py:10827-10834`), đếm chữ số đứng NGAY TRƯỚC bạch thủ tại mọi vị trí substring trong mọi giải (định nghĩa «nới» của owner — 3 chữ số xuất hiện ở bất kỳ giải nào, `main.py:10849-10883`), tie-break bằng số lần bạch thủ nằm đúng đuôi giải (`main.py:10888-10892`); kết quả = prefix + bạch thủ; count <3 vẫn dùng (`main.py:10898-10899`). Fallback khi lỗi: đổi chữ số đầu +1 mod 10 (`main.py:10504-10509`). Ghi chú thẳng: 3-càng là cược phụ biên thấp (~14-15 % MN/MT, ~6 % MB — `main.py:10810-10813`).
- **Cách chơi kèm theo** (không đổi số): `PLAY_RECOMMENDATION` theo miền — MN 1 số · MT song-thủ có điều kiện (đã rút RL-098) · MB 1 số, song-thủ chỉ khi số phụ ≥5 phiếu (`main.py:10907-10920`); API `/api/admin/play-recommendation` (`main.py:11000`).
- Cột trạng thái từng sản phẩm khi verify: `bach_thu_status`, `lo2_status`, `lo3_status`, `xien2_status`, `xien3_status` (reset PENDING mỗi lần regen — `database.py:4681-4694`).

---

## PHỤ LỤC — BẢNG DB CHÍNH

| bảng | schema tại | điểm chính |
|---|---|---|
| `lottery_results` | `database.py:60-70` | UNIQUE(date, region, station); prizes_json, tail_db, tail_g8 |
| `predictions` | `database.py:75-110` | main_numbers (JSON), strength 0-10, verdict, status WIN/LOSE/PARTIAL/PENDING, hit_numbers, hit_level, created_at |
| `pattern_rules` (luật tay) | `database.py:168-190` | priority, condition_type, times_applied/won, win_rate |
| `pattern_effectiveness` / `rule_effectiveness` | `database.py:191-217` | hiệu quả theo factor/miền/thứ |
| `final_bundles` | `database.py:390-411` | UNIQUE(date, region), 5 sản phẩm, source_predictions_json, generation_method='weighted_voting_wr', bundle_version, verified_at |
| `model_daily_eval` | `database.py:1533` | đánh giá model hằng ngày |
| `prediction_policies` | đọc ở `main.py:10386-10391` | policy single_pick/two_pick/lo3_prefix/xien2/xien3 |

## LƯU Ý VỀ BẢN SAO (thời điểm nghiên cứu)

- `MINED_RULES_MODE = 'off'` (`main.py:129`) ⇒ mọi luật (tay + đào) đang TẮT ở tầng cộng điểm — chỉ còn vết/log.
- Roster thay đổi trên bản sao: `gemini-2.5-flash` đã `output_eligible: False`, thay bằng `gemini-3-flash` (chú thích H0004 tại `model_registry.py:103-105`).
- combo-super từ V11222 không gọi API: thiếu khoá AI trên bản sao không chặn combo nếu 3 model AI vẫn thiếu câu trả lời thì combo chạy ML-only (đã đo trong mã: `combo_super.py:1459-1481`).
