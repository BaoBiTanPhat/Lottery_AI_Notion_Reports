# CHUYỂN BỘ MODEL AN TOÀN · WATCHDOG MB · MODEL THIẾU/HỎNG — 17/12/2026

> **Phạm vi (chỉ thị phiên mẹ 17/12, từ bài TanPhatAI owner chuyển ~19:17):** bài dán thứ nhất mục 1 (vùng riêng, chuyển bộ an toàn) +
> chỉ thị 1 phần an toàn; mục 3 (watchdog MB, model hỏng) + chỉ thị 3. **Không** làm phương pháp kiểm định LSTM, **không** FU-539 / FU-496.
> **Không cài, không khởi động lại, không ghi production, không học lại trên production, không gọi AI.** Không đổi chính sách nào.
> Câu hỏi cho owner nằm ở `PHIEU_RIENG_HOC_LAI_AN_TOAN_20261217.md` (cùng thư mục).

**Ba lớp bằng chứng — đừng trộn:**

| lớp | là gì | tệp |
|---|---|---|
| **THẬT (chỉ đọc)** | đọc máy chủ đang phục vụ 19:33 và 19:43 ngày 17/12: PID, băm mã, băm 32 tệp model, cron, DB `mode=ro` | `doc_may_chu_vr_wd_truoc_out.txt` · `_sau_out.txt` |
| **BẢN CHÉP MÁY CHỦ** | bộ thử chuyển bộ chạy trong thư mục tạm riêng dưới `/tmp` của máy chủ, **tệp model GIẢ** (chỉ thư viện chuẩn, không nạp mã dự án), xoá khi xong | `bo_thu_chuyen_bo.py` · `bo_thu_chuyen_bo_lan1_out.json` · `_lan2_out.json` |
| **BẢN CHÉP MÁY DEV** | `web/` + DB local (ảnh chụp 12/12) chép vào thư mục nháp ngoài kho, giả giờ 17:55, chặn mạng, thay hàm gọi AI bằng hàm ghi nhận; hàm `generate_final_bundle` THẬT | `thu_watchdog_ban_chep.py` · `chay_thu_watchdog.py` (kho riêng) · `thu_watchdog_lan1_out.json` · `_lan2_out.json` |

DB local chụp 12/12 chỉ dùng làm **ngày phát lại cố định** để chạy nhánh mã — không dùng để nói trạng thái hiện tại (RM-01). Trạng thái hiện tại
lấy từ lớp THẬT.

---

## 1. Phía ĐỌC — lượt dự đoán nạp tệp model lúc nào

**Điều chung:** mọi model ML **nạp lại từ đĩa ở mỗi lời gọi**, không có bộ đệm; thư mục là hằng mô-đun suy từ vị trí mã
(`ml_models.py:27` · `lstm_model.py:29` · `meta_learner.py:48`). xgboost / random-forest nạp **ba lần đọc rời**: model → scaler → metrics
(`ml_models.py:383` · `:385-386` · `:388-390`, gọi từ `ml_predict.py:53-54`). Thiếu scaler thì **bỏ qua im lặng** (`:385`) và dự đoán **không
chuẩn hoá** (`ml_models.py:339-340`) — vẫn ghi dòng. LSTM `lstm_predict.py:125` (`torch.load`); meta `meta_learner.py:400-425` (`pickle.load`);
`ensemble_predict.py:49-50` · `:135`.

| tiến trình / lượt | giờ thật (đọc 21 ngày) | nạp những gì | có phép kiểm trước? |
|---|---|---|---|
| **Lượt ML sáng** `_run_free_model_auto_predict` (`scheduler.py:6782`), trong dịch vụ `lottery`. Giờ theo cài đặt `free_predict_time` (mã mặc định 04:00, `scheduler.py:8657`) | dòng ghi **05:00:01 → 05:00:16** mỗi ngày (MN+MT 14 dòng) | MT → MN → MB; mỗi miền smart-ensemble (4 ML) → smart-ml (xgb+rf) → combo-no-token (4 ML) ⇒ **mỗi model nạp ~3 lần/miền**, 72 lần đọc tệp/lượt | **có**: `_preflight_check_model_artifacts` (`:6972`), 18 tệp viết cứng, chỉ «tồn tại + >0 byte», thiếu 1 ⇒ huỷ cả lượt 3 miền (`:6804-6812`) |
| **MB chạy lại** `rerun_post_mn` / `rerun_post_mt` (`scheduler.py:6325-6665`; ML lẻ `:6547-6560`) | `rerun_post_mt` 7 dòng **17:30:03 → 17:32:11** | 4 ML lẻ + smart-ml + smart-ensemble + combo-no-token | **không** (dòng log `[PREFLIGHT] ✅` lúc 17:30 là ảnh chụp chẩn đoán `_collect_ml_freshness_chain_snapshot`, `main.py:2118-2162`, không chặn) |
| combo-super (`combo_super.py:987-1005`) | trong chuỗi AI | từ V11222 đọc **dòng đã lưu**, không nạp tệp model | — |
| **API admin** `/api/predict/ml-model` (`main.py:6279`) · `/api/predict/{region}` (`main.py:7461`, gọi ML ở `:7727 :7800 :7863 :7917 :8101 :8341 :8588`) | khi admin bấm, **bất kỳ giờ nào** | từng model | không |

**Khe để một lượt đọc phải bộ TRỘN cũ/mới** (xếp theo khả năng xảy ra):

1. **Bộ học lại ghi thẳng thư mục đang phục vụ** (`_retrain_all.py` → `MLModel.save`, `ml_models.py:360-371`: `joblib.dump` model, rồi scaler,
   rồi metrics, rời nhau). Lượt nào chạy trùng lúc ghi ⇒ trộn, kể cả **model mới + scaler cũ**. Lịch thường **không trùng**: học lại Chủ Nhật
   02:00:38 → 02:03:16 (lần gần nhất 13/12), lượt sáng 05:00, MB chạy lại ~17:30.
2. **Đường ghi ngoài lịch có thể trùng lượt đọc** — xem mục 2: `/api/ml-models/train` không bị khung giờ cấm; cron 06:30 chạy ngoài khoá.
3. **Khe VR-d của V11379:** bộ vùng riêng đổi tên 28 tệp lần lượt; chết giữa chừng thì thư mục đang phục vụ **trộn cho tới khi có lượt
   phục hồi** — mà phục hồi chỉ chạy khi bộ học lại chạy lần sau (`staging/_v10646_retrain_guard.py:519`). Lượt ML sáng kế tiếp sẽ đọc bộ trộn.
   Bộ thử đo được: **5/20 và 8/20** lần giết để lại bộ trộn (mục 3, T2).

## 2. Phía GHI — bốn đường ghi vào `data/models`

| # | đường | khoá | khung giờ cấm | ghi thế nào |
|---|---|---|---|---|
| 1 | Học lại Chủ Nhật 02:00 `_run_auto_retrain` (`scheduler.py:8224-8327`) → tiến trình con `_v10646_retrain_guard.py --force` (hạn 2.700 s) | `training_lock` trong tiến trình | không áp | ghi thẳng, chụp checkpoint V11184 trước |
| 2 | **Cron hệ điều hành `30 6 * * *` → `retrain_guard`** (đọc thật 17/12; không `--force`, chỉ học khi tệp mới nhất > 8 ngày) | **không giữ `training_lock`** — `training_lock.py:34` là `threading.Lock`, chỉ có tác dụng trong một tiến trình | không áp | như #1 |
| 3 | Nút `/api/scheduler/run-retrain` (`main.py:4597`, gọi từ `settings.js:756`) | `training_lock` | **có**: `_v11224_khung_cam_thao_tac` (`main.py:4536-4545`, gọi `:4600`) | như #1 |
| 4 | **`/api/ml-models/train`** (`main.py:6324-6375`, admin) | `training_lock` (`:6331-6348`) | **không** | `MLModel.train` → `save` (`ml_models.py:199` → `:360-371`) ghi xgboost/rf **một miền** thẳng vào thư mục phục vụ, **không chụp checkpoint**. Không trang nào gọi (frontend chỉ gọi #3) |

⇒ #2 và #3/#4 có thể **chạy cùng lúc** (khác tiến trình, không chung khoá). #4 chạy được giữa lượt ML sáng hoặc MB chạy lại.

## 3. Bộ thử chuyển bộ (bản chép máy chủ, tệp giả)

**Thiết kế bộ thử** (`bo_thu_chuyen_bo.py`, chỉ thư viện chuẩn): 28 tệp/bộ (đúng danh sách thật), cỡ = cỡ thật ÷ 20, đầu mỗi tệp ghi
`VER=…;LEN=…;` để nhận ra phiên bản và tệp ghi dở. Lượt đọc giả đọc đúng thứ tự lượt sáng (72 lần đọc). Năm cách chuyển:

| mã | cách |
|---|---|
| **M0** | như hôm nay: ghi thẳng từng tệp trong thư mục phục vụ |
| **A** | vùng riêng V11379: chép `.vr_tmp` → nhật ký DOI_TEN → `os.replace` lần lượt 28 tệp → XONG; phục hồi trả tệp đã đổi |
| **B** | thư mục phiên bản `models_v/<ver>/` + tệp con trỏ: dựng đủ → kiểm → đổi con trỏ bằng **một** `os.replace` dưới flock, soát con trỏ chưa bị ai đổi; **lượt đọc ghim thư mục một lần đầu lượt**; dọn giữ 3 bản |
| **S** | như B nhưng `data/models` là liên kết tượng trưng trỏ vào `models_v/<ver>`; đổi liên kết bằng một `os.replace`; lượt đọc **không ghim** (mã đọc giữ nguyên) |
| **C / C+** | như A, đổi tên giữ flock EX, lượt đọc giữ flock SH cả lượt; C+ thêm: lượt đọc thấy nhật ký DOI_TEN dở thì từ chối |

**Chạy:** `mkdir -m 700 <tệp tạm> && python3 bo_thu_chuyen_bo.py <tệp tạm> <hạt_giống>; rm -rf <tệp tạm>` (Linux bất kỳ). Hai lần trên máy chủ:
lần 1 hạt 17122026, 44,2 s (chưa có S, C+ bản cũ); lần 2 hạt 20261217, 58,4 s. Cả hai: thư mục tạm đã xoá, rc 0, `nice 19` + `ionice -c3`.

**T1 — 4 lượt đọc liên tục 6 s, thay bộ liền nhau** (ép trùng cực đoan — **không phải tần suất ngoài đời**):

| cách | lượt (L1 / L2) | lượt trộn | trộn model≠scaler | tệp ghi dở | số lần thay |
|---|---|---|---|---|---|
| M0 | 3316 / 3259 | **2989 / 2944** | 963 / 939 | **2214 / 2070** | 20 / 20 |
| A (V11379) | 3028 / 3133 | **70 / 66** | 47 / 43 | 0 / 0 | 15 / 16 |
| B | 2035 / 2758 | **0 / 0** | 0 / 0 | 0 / 0 | 28 / 36 |
| S | — / 3037 | **157** | 115 | 0 | 40 |
| C | 3102 / 7053 | 0 / 0 | 0 / 0 | 0 / 0 | **2 / 2** (bộ ghi bị bỏ đói) |
| C+ | (L1 lỗi bộ thử) / 3326 | 0 | 0 | 0 | **1** |

**T2 — giết bộ chuyển 20 lần tại điểm ngẫu nhiên** (L1 / L2):

| cách | trộn ngay sau khi giết | tệp ghi dở | sau phục hồi | tệp phục hồi trả |
|---|---|---|---|---|
| M0 | 20/20 · 19/20 | 18 · 14 | **không có phục hồi** — vẫn trộn | 0 |
| A | **5/20 · 8/20** | 0 | 0 | 87 · 75 |
| B | **0/20 · 0/20** | 0 | không cần | 0 |
| S | — · **0/20** | 0 | không cần | 0 |
| C | 5/20 · 5/20 | 0 | 0 | 73 · 33 |

Một lượt đọc chạy **trước** khi phục hồi (đúng tình huống VR-d): A trộn 1 · C trộn 1 · C+ từ chối · **B, S trộn 0** (cả hai lần).

**T3 — bộ mới thiếu `xgboost_MB_scaler.joblib`:** M0 vẫn thay ⇒ phục vụ model mới + scaler cũ; A · B · S · C **từ chối** (`KIEM_KHONG_DAT`),
bộ đang phục vụ giữ nguyên.

**T4 — hai lượt học chồng nhau:** M0 cả hai thay ⇒ bộ cuối trộn [2,3]. A: lượt sau bị `LUOT_KHAC_DANG_GIU_KHOA`. B · S: một lượt bị
`XUNG_DOT`, bộ cuối nhất quán. **Một bộ ghi ngoài khoá** (giả `/api/ml-models/train` ghi 3 tệp xgb_MB ở 0,1 · 0,5 · 0,9 thời lượng chuyển):
A — lần 1 bản ghi ngoài **mất im lặng** ở cả ba mốc; lần 2 mất ở 0,1/0,5, **trộn** ở 0,9. S — trộn ở 0,9. B — **mất im lặng** ở cả ba mốc
(ghi vào đường cũ không ai đọc). ⇒ **Không cách nào chịu được đường ghi #4 nếu nó không đi qua cùng bộ chuyển.**

**Cảnh báo bộ thử bắn** (bảng `system_alerts` giả, đúng loại V11379 dùng): `RETRAIN_SWAP_INTERRUPTED` CRITICAL 25 · 36, `RETRAIN_SET_NOT_SWAPPED`
WARNING 4 · 6, `RETRAIN_ABANDONED` WARNING 1 · 2. Ngoài đời các loại này vào `system_alerts` (`scheduler._create_alert`, `scheduler.py:7111`)
và hiện ở khối cảnh báo trang `/monitoring` (`monitoring.html:4618-4670` qua `GET /api/system-alerts`, `main.py:9718`). **Không có kênh
Telegram nào gửi thật**: chỉ có cài đặt `telegram_enabled='0'` (`database.py:4250`), mã không có chỗ gửi.

**Hai lần khớp nhau về định tính:** B luôn 0 trộn; A còn trộn khi chuyển trùng lượt đọc và sau khi chết giữa chừng tới lúc phục hồi; C 0 trộn
nhưng bộ ghi gần như không chen được. S (mới ở lần 2) chứng minh **không ghim thì liên kết tượng trưng vẫn trộn** giữa các tệp của một lượt.

### 3.1 So V11379 (A) với thiết kế mới

| tiêu chí | A (V11379) | **B / S có ghim** | C |
|---|---|---|---|
| lượt đọc trùng lúc chuyển | còn trộn (66–70 / ~3000 lượt ép) | **0** | 0 nhưng bộ ghi bị bỏ đói |
| chết giữa lúc chuyển | trộn tới khi phục hồi (khe VR-d) | **không trộn, không cần phục hồi** | trộn tới khi phục hồi |
| bộ thiếu tệp | từ chối | từ chối | từ chối |
| hai lượt học chồng | khoá chặn | soát con trỏ chặn | khoá chặn |
| sửa mã đọc | không | 3 hằng `MODEL_DIR` + ghim đầu lượt ở lượt sáng / MB chạy lại / API (S: giữ được đường cũ cho chỗ chưa ghim) | mọi chỗ đọc phải giữ SH + hạn chờ |
| đĩa | thêm 1 bộ tạm | giữ 3 bộ ≈ 3 × 53 MB (cỡ thật 28 tệp ≈ 53 MB, đọc 17/12) | thêm 1 bộ tạm |

## 4. Watchdog MB 17:55

**Mã:** `_run_mb_prediction_watchdog` (`scheduler.py:1144-1209`), cron 17:55 (`scheduler.py:8742-8747`):
1. `_record_draw_availability` (`:930-1086`) tính `prediction_completed` MB = mọi model roster official (đã trừ cách ly) có dòng `ai_chain`
   **và** có bundle (`:957-1026`, V11210); đọc roster lỗi ⇒ ngưỡng cũ `ai_chain_rows >= 8`.
2. Đủ ⇒ log «already complete», thôi. Chuỗi AI đang chạy (`_mb_ai_chain_in_progress`, `:1089-1110`) ⇒ thôi. Miền trên chưa đủ kết quả
   (`_upstream_results_complete`, `:1113-1141`) ⇒ WARNING, thôi, **không sửa gì**.
3. **Nhánh sửa bundle** (`:1179`): `ai_chain_rows >= 8 and not final_bundle_exists` ⇒ `generate_final_bundle`. MB chỉ có **4** dòng `ai_chain`/ngày
   (5 trước 02/12) ⇒ **nhánh này không bao giờ chạy**.
4. Còn lại ⇒ log «🚑 … Running AI chain now» rồi `_run_ai_predict_job("MB","ai_chain")` (`scheduler.py:5632`) — hàm này **trả về trước khi dựng
   bundle** nếu: đã có lượt AI hôm nay (`OWNER_AI_TOKEN_ONCE_DAILY_ONLY`, `:52`, `:5655-5664`); đã qua mốc FINAL 17:58 (`:5745-5766`); đã có dòng
   `ai_chain` (`:5862-5879`). Dựng bundle chỉ ở `:5888-5889`.

**Lưới đỡ thật là `T10_CHOT`** cùng phút 17:55 (`_v10782_freeze.py:36` `T_CHOT_MARKS` MB "17:55"; job `scheduler.py:7429-7470`): có dòng dự đoán là
gọi `generate_final_bundle`, không soát miền trên. Sau 17:58 (`FREEZE_MARKS`, `_v10782_freeze.py:32`) bundle **đã có** thì không dựng lại; chưa có
thì vẫn được tạo (`main.py:9836-9850`). Dòng dự đoán mới sau 17:58 vẫn được chèn nhưng gắn cờ muộn (`database.py:2530-2545`) và FINAL bỏ dòng
muộn của hôm nay (`database.py:3716`).

**Dựng lại trên bản chép máy dev** — ngày D = 12/12/2026 (thật hôm đó: MB 4 dòng `ai_chain` + 7 `rerun_post_mt`, bundle v2 BT 71, watchdog
«already complete»). DB cắt về đúng trạng thái 17:55 (bỏ kết quả MB ngày D, 44 dòng log sau 17:55, 33 dòng `model_daily_eval` từ D). Giả giờ
17:55:30 (T10: 17:55:40). Chạy hai lần, **cả 6 kịch bản trùng khớp**:

| kịch bản | dựng trạng thái | watchdog làm gì (log thật của hàm) | AI giả bị gọi | bundle sau |
|---|---|---|---|---|
| W0 đối chứng | không đổi | «already complete (ai_chain=4, bundle=1)» | 0 | có, BT 71 v2 |
| **W1** thiếu bundle, AI đã xong | xoá bundle MB | «🚑 … Running AI chain now» → `AI_ONCE_DAILY_BLOCK (state=SUCCESS)` | 0 | **KHÔNG có** — không sửa, không cảnh báo; `draw_availability.notes` ghi `mb_watchdog_ai_chain_done` dù không làm gì |
| W2 giả ≥ 8 dòng | W1 + chèn 4 dòng `ai_chain` đổi tên (UNIQUE ngày·miền·model) | «📦 repaired missing MB bundle BT=71» | 0 | có, BT **71** (= thật) |
| W3 chưa có lượt AI nào | W1 + xoá 4 dòng `ai_chain` + 17 dòng log `ai_predict` MB | «🚑 …» → chạy chuỗi AI (giả) → `Auto final bundle generated` | **1** | có, BT 73 (chỉ từ 7 dòng ML chạy lại) |
| W4 miền trên thiếu | W1 + xoá kết quả MT ngày D | «🚫 upstream not complete — MT:0/3» | 0 | **KHÔNG có** |
| T10 | W1, rồi chạy `_run_t10_chot_job("MB")` | watchdog như W1; T10 «bundle chốt BT=71» | 0 | có, BT **71** (= thật) |

**Chạy thật trên máy chủ (đọc log 26/11 → 17/12, 22 ngày):** 20 ngày «already complete»; **2 ngày (26/11, 27/11)** «🚑 incomplete … Running AI chain
now» (trước bản sửa roster V11210 ngày 28/11: `ai_chain=5 < 8`) và **cùng giây** `AI_ONCE_DAILY_BLOCK` — đúng đường W1 ngoài đời. 0 lần sửa bundle,
0 lần «upstream not complete». `T10_CHOT` MB chạy **mọi ngày** («bundle chốt … (v2)»). `draw_availability_daily` MB: `prediction_completed` 0 ngày
26–27/11, 1 từ 28/11.

**Tác động:** khi T10 chạy bình thường, watchdog **không đóng góp gì** cho bundle: nhánh sửa chết (W1), nhánh chạy chuỗi AI bị chặn bởi
«một lượt AI/ngày». Nhánh duy nhất còn sống (W3, không có lượt AI nào) thì ngoài đời chuỗi AI dài ~337–360 s ⇒ bắt đầu 17:55:30 thì xong ~18:01,
**sau mốc 17:58** ⇒ dòng AI vào bảng với cờ muộn và FINAL bỏ qua; ca «không có lượt AI nào» đã có cron dự phòng 17:42 lo trước (log
`AI_ONCE_DAILY_BLOCK` MB 17:42 mỗi ngày). Ngày **T10 lỗi** mà bundle MB thiếu thì watchdog **không cứu** (W1) và không bắn cảnh báo nào — chỉ
có log WARNING lẫn trong `scheduler_logs`.

**Phương án (owner chọn — không đổi chính sách ở đây):** W-a giữ, sửa chữ log cho đúng việc thật làm + cảnh báo `system_alerts` khi 17:56 MB
vẫn thiếu bundle · W-b sửa nhánh bundle theo roster (giống V11210) · W-c bỏ watchdog, để T10 làm. Chi tiết ở phiếu riêng câu Q4.

## 5. Model thiếu / hỏng — hiện nay ở từng tầng

Nguồn chi tiết: `chi_thi_1512/hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` §1 · §3 · §4; truy nguyên D2: `chi_thi_1612/TRUY_NGUYEN_D2_20261216.md`.
Không đề xuất bỏ model nào khỏi roster.

| tầng | hiện nay (tệp:dòng) | tác động | phương án |
|---|---|---|---|
| **Lượt ML sáng — D2** | thiếu / 0 byte **một** trong 18 tệp ⇒ huỷ cả lượt 3 miền, 7 model không token (`scheduler.py:6804-6812`); cảnh báo `PREFLIGHT_FAIL` CRITICAL; chỉ kiểm tồn tại + cỡ (`:7023-7027`), không mở tệp; phép kiểm tự lỗi thì vẫn chạy (`:6813-6814`). Gốc: mã `08a69be` 14/04/2026, **không có quyết định owner** | MN/MT cả ngày **không dòng ML** (không chạy lại) ⇒ FINAL chỉ còn AI; MB gỡ lại ở lượt chạy lại. Thật: `PREFLIGHT_FAIL` **1 lần** (16/04/2026) | D2(a) giữ · D2(b) chỉ bỏ model/miền thiếu tệp + nhãn + cảnh báo |
| **MB chạy lại** | không phép kiểm trước (`scheduler.py:6325-6665`); model lỗi ⇒ không ghi dòng ⇒ dòng cũ hơn trong ngày **nằm nguyên và được dùng như mới** (UNIQUE + INSERT OR REPLACE `database.py:2673`); thiếu scaler ⇒ dự đoán không chuẩn hoá, **vẫn ghi** (`ml_models.py:385`, `:339-340`) | số sai không ai biết | thêm kiểm bộ (cùng danh sách) trước lượt chạy lại; thiếu scaler ⇒ coi như lỗi |
| **smart-ml** | một trong xgb/rf lỗi ⇒ chép top-2 model còn lại, lưu thành **một phiếu đủ** (`scheduler.py:3432-3729`, lưu `:3689`); vết chỉ trong `analysis_text` | ngày xgb hỏng, ý của rf tính **hai lần** | gắn nhãn + cảnh báo (không đổi số) · hoặc không ghi phiếu thoái hoá |
| **smart-ensemble** | chọn top-2 **trước** khi chạy (`scheduler.py:3104-3132`); hỏng cả cặp ⇒ lỗi dù 2 ML kia chạy được; hỏng 1 ⇒ chạy với 1 (`:3069-3405`, lưu `:3365`) | mất phiếu dù còn ML tốt | lùi sang ML kế · hoặc gắn nhãn |
| **combo-super** | ứng viên thiếu câu trả lời ⇒ thay **im lặng** bằng ứng viên kế (`combo_super.py:1458-1479`); hết AI ⇒ `ML_ONLY_THIEU_AI`; không cảnh báo; lớp TOKEN ⇒ **không đè lại trong ngày** (`:2897-2911`) | kẹt bản thiếu cả ngày | cảnh báo khi thay ứng viên · cho phép một lần dựng lại có điều kiện |
| **FINAL** | dựng với phiếu còn lại, không có điểm chặn (`main.py:9814`); `model_count` đếm sau cổng (`:10134`); cờ `incomplete_bundle` (`:10720`); cảnh báo `OFFICIAL_MODEL_MISSING` chỉ **sau giờ xổ** (`_v11210_bao_thieu_model`, `scheduler.py:7153`, gọi `:1763 :1831 :1902`) — thật: 3 lần WARNING 29/11 → 13/12 | người xem không biết bundle thiếu phiếu trước hạn | nhãn DEGRADED đã có theo QD-086 C10 cho tầng `/du-doan`; thêm cảnh báo trước hạn |

**Thiết kế chuyển bộ mới làm D2 hiếm đi:** bộ thiếu tệp bị từ chối từ lúc dựng (T3) ⇒ thư mục phục vụ chỉ thiếu tệp khi chính thư mục phiên
bản bị hỏng.

## 6. Trước / sau / phiên bản / kiểm

```
TRƯỚC:     máy chủ PID 4045961 (chạy từ 15/12 12:28:44) · mã 17/18 khớp kho (tệp thiếu duy nhất _v11188_atomic_retrain.py — chưa từng cài)
           · 32 tệp model băm tổng 1c371116d075317e · cron 30 6 * * * retrain_guard
SAU:       y hệt (đọc lại 19:43: hai tệp đọc chỉ khác dòng giờ đọc). Không cài, không ghi, không khởi động lại. Thư mục tạm máy chủ đã xoá
           (hai lần). DB local không đổi (cỡ + mtime). Thư mục nháp máy dev đã xoá.
PHIÊN BẢN: chưa cấp số — phiên mẹ cấp khi ghi tài liệu. Không đổi prompt, không đổi mã trong web/.
KIỂM:      python doc_may_chu_vr_wd.py --nhan <TEN>                (kho riêng)  ⇒ PID · băm mã · băm model trước/sau
           python3 bo_thu_chuyen_bo.py <thư mục tạm>/w <hạt>       (Linux)      ⇒ bảng T1–T4
           python chay_thu_watchdog.py <thư mục nháp ngoài kho> --nhan <TEN>   (kho riêng) ⇒ 6 kịch bản; cần DB local có ngày 12/12
```

## 7. Chưa kiểm được

- **Mất điện thật** giữa lúc chuyển (chỉ giết tiến trình; không kiểm thứ tự ghi đĩa khi mất nguồn — cần fsync thư mục — bộ thử đã làm, `bo_thu_chuyen_bo.py:97-100`).
- **Thư viện thật** (joblib/torch/pickle) đọc tệp ghi dở: bộ thử dùng tệp giả; máy dev không có xgboost/sklearn/torch.
- **Đường scheduler thật** gọi bộ chuyển mới: bộ thử gọi trực tiếp, chưa qua `_run_auto_retrain`.
- W3 ngoài đời (chuỗi AI dài 6 phút qua mốc 17:58): suy từ mã + thời lượng đo trước, **không chạy** vì không gọi AI.
- Có job nào gọi `generate_final_bundle` cho MB **sau 17:58** khi T10 lỗi hay không: chưa truy.
- Dòng AI muộn (cờ muộn) có vào `model_daily_eval` hay không: chưa truy.

## 8. Tệp trong thư mục này

| tệp | đẩy công khai? |
|---|---|
| `CHUYEN_BO_VA_WATCHDOG_20261217.md` · `PHIEU_RIENG_HOC_LAI_AN_TOAN_20261217.md` | được |
| `bo_thu_chuyen_bo.py` · `bo_thu_chuyen_bo_lan1_out.json` · `_lan2_out.json` | được (không mở kết nối) |
| `thu_watchdog_ban_chep.py` · `thu_watchdog_lan1_out.json` · `_lan2_out.json` | được (chỉ chạy máy dev) |
| `doc_may_chu_vr_wd_truoc_out.txt` · `_sau_out.txt` | được — đường dẫn máy chủ đã che `<an>`; soát lại bằng bộ lọc trước khi đẩy |
| `doc_may_chu_vr_wd.py` · `chay_bo_thu_may_chu.py` | **CHỈ KHO RIÊNG** (mở kết nối máy chủ) |
| `chay_thu_watchdog.py` | **CHỈ KHO RIÊNG** — không mở kết nối, nhưng gọi hàm chép DB của sqlite mà tên hàm nằm trong danh sách chữ bộ lọc công khai cắt |
