# KIỂM TOÁN LSTM VÀ LỚP ML — dữ liệu học / kiểm định, lineage, tác động từng lớp

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
> Theo **QD-085 G1** (đóng mục tiêu «nâng tỉ lệ trúng»): tài liệu này **không** đo tỉ lệ trúng, **không** so biến thể nào «thắng»,
> **không** đề xuất thử nghiệm. Mọi con số dưới đây là số **cơ chế / ghép số / phương pháp**.
>
> **Yêu cầu (do agent chính chuyển lại):** «audit LSTM, phần dữ liệu dùng để học/kiểm định, lineage và tác động từng lớp».
>
> **Nguồn dữ liệu:** `data/lottery_ai.db` — ảnh chụp đồng bộ **2026-12-07 07:35:54** (manifest `artifacts/live_sync/latest_manifest.json`,
> sha256 sau đồng bộ `8a3fcdf945929a98df5379e4783a54bcf1dbf9e88991d998fdcbbacd939bd2ec`); tuổi lúc chạy **4,4–4,6 giờ** (< 6 giờ, RM-01).
> Mở `mode=ro` + `PRAGMA query_only=1`. Không có dòng nào mới hơn giờ đồng bộ ở `predictions` / `lottery_results` / `final_bundles` /
> `scheduler_logs` (`MAX(created_at)` / `MAX(log_time)` in ở đầu `a1_lstm_db_theo_thang_out.txt`).
> **Mã:** đọc trên kho, HEAD `681b7a5` — các tệp ML trích dẫn không có thay đổi chưa commit và không đổi trong phiên này.
> **Tầng kết luận (RM-12):** đo trên ảnh chụp DB production + đọc mã kho ⇒ **không phải RUNTIME_PROVEN** trên máy chủ (mã trên máy chủ
> có trùng kho không: **chưa kiểm** — nhưng mọi hành vi đo được trong dữ liệu khớp đúng mã kho, mục 1).

## Tái lập — mỗi con số đều có script

| script (thư mục `docs/phien_20261206/bc_lstm/`) | đo gì | kết quả |
|---|---|---|
| `a0_nguon_goc_ma.py` | git log / CHANGELOG / dòng mã của phép cộng +0,05 | `a0_nguon_goc_ma_out.txt` |
| `a1_lstm_db_theo_thang.py` | số LSTM đã lưu ∩ đuôi ĐB miền khác, theo tháng, tách «có/không cộng» | `a1_lstm_db_theo_thang_out.txt` |
| `a2_lstm_thang_xac_suat.py` | thang xác suất của LSTM, dựng lại thứ hạng gốc (bỏ +0,05) | `a2_lstm_thang_xac_suat_out.txt` |
| `a3_lstm_nhat_ky_thay_the.py` | nhật ký: số 05:00 → sau MN → sau MT; kiểm phép dựng lại | `a3_lstm_nhat_ky_thay_the_out.txt` |
| `a4_tac_dong_lop.py` | smart-ensemble · smart-ml · combo-super · FINAL · /choi · thước chấm trọng số | `a4_tac_dong_lop_out.txt` |
| `a5_cay_cung_ngay.py` | 3 cây: tất định trong ngày, đổi số sau lượt chạy lại MT | `a5_cay_cung_ngay_out.txt` |
| `a6_hoc_va_kiem_dinh.py` | epoch được chọn của LSTM, AUC đã ghi, lịch học lại | `a6_hoc_va_kiem_dinh_out.txt` |
| `a7_auc_gop_ngay.py` | AUC gộp ngày đo được bao nhiêu chỉ nhờ «số đài/ngày» | `a7_auc_gop_ngay_out.txt` |
| `a8_thu_tu_tap_hop.py` | thứ tự giao tập hợp trong smart-ml / smart-ensemble theo hạt băm | `a8_thu_tu_tap_hop_out.txt` |
| `chung_bc_lstm.py` | hàm dùng chung (cổng RM-01, kết nối chỉ đọc, ghi tệp an toàn, dựng lại thứ hạng) | — |

Chạy: `python docs/phien_20261206/bc_lstm/<script>.py` (ảnh chụp cũ > 6 giờ ⇒ script từ chối, trừ khi thêm `--cho-phep-anh-chup-cu`).

## Tóm tắt (đọc 30 giây)

1. **Hai số LSTM của MB không phải dự đoán của LSTM.** Ở lượt chạy lại sau khi MT xổ, mã cộng **+0,05** vào xác suất của các đuôi giải ĐB
   MT cùng ngày (`lstm_predict.py:188-203`). Xác suất của chính model chỉ trải **~0,01** từ hạng 1 tới hạng 10 ⇒ phép cộng lớn gấp
   **3–5 lần** cả dải đó. Từ 04/2026: **99,2%** ngày có ≥1 số, **92,0%** ngày **cả 2 số** = đuôi ĐB MT (nền ngẫu nhiên 4,8% / 0,04%) —
   `a1`. 2 số chính model tự chọn **mất hết** ở **87,8%** ngày, **không ngày nào** giữ nguyên (`a2`).
2. **Cột «DĐ Trước KQ» của MB cũng là bản chép** — đuôi ĐB **MN** (lượt chạy lại sau MN, cộng +0,05 đuôi ĐB MN): **96,0%** ngày cả 2 số (`a1`).
   Số 05:00 thật của LSTM MB bị ghi đè trong `predictions`, chỉ còn trong `scheduler_logs`.
3. **MT từng bị y hệt** (cộng đuôi ĐB MN) từ 19/03 tới **01/07/2026**, dừng nhờ V10766. **MN không có** đường này (`a1`).
4. **Kiểm định của LSTM không sạch:** «20% mới nhất» vừa dùng để **chọn epoch** vừa dùng để **báo AUC**; chuẩn hoá đặc trưng tính trên
   cả 20% đó; checkpoint được giữ ở **epoch ≤ 2 trong 79,1%** dòng dự đoán MB (`a6`). Không đặt seed. 3 cây chia đúng theo thời gian và không
   dùng tập test để dừng sớm, nhưng AUC đã ghi bị **phồng bởi «số đài/ngày»** (MT: một điểm chỉ biết số đài cũng đạt AUC **0,559**) — `a7`.
5. **Lệch học/chạy:** +0,05 (chưa từng có lúc học); đặc trưng `cross_region_momentum` đọc MT ngày D ở lượt chạy lại MB (lúc học không);
   tập ứng viên học có mẫu âm hạng 31–50, lúc chạy không; trước 02/12/2026 còn lệch đặc trưng LSTM (rò nhãn) và 3 cây (FU-486/489).
6. **Tác động:** trong FINAL MB, LSTM chiếm **12,6%** điểm phiếu; **66/245** ngày bộ lô 2 số FINAL MB chứa đuôi ĐB MT cùng ngày, LSTM bỏ
   phiếu cho **70/72** số đó và là phiếu quyết định (xấp xỉ) ở **~50/72** (`a4`). Thước chấm làm trọng số (bạch thủ / `model_daily_eval`)
   chấm đúng 2 số đã cộng (**244/244**) ⇒ trọng số của «LSTM MB» thực chất là trọng số của «chép đuôi ĐB MT».
7. **Tính tất định / truy vết phiên bản:** số lượt sáng ≠ số 16:3x cùng ngày ở **~18%** ngày (3 cây) và **~17%** ngày (LSTM, 42/253), chủ yếu
   06–09/2026 (tháng 10: 0 ngày) — chỉ 4 ngày giải thích được bằng học lại 06:32; `smart-ml` lấy 2 số đầu theo **thứ tự duyệt tập hợp** (phụ thuộc hạt băm tiến trình) ở **86–94%** ngày (`a4`, `a5`, `a8`).

---

## 1. LSTM × đuôi ĐB MT

### 1.1 Đường đi trong mã (CODE_DID — kho HEAD `681b7a5`)

| bước | tệp:dòng | làm gì |
|---|---|---|
| 1 | `scheduler.py:1756-1760` | MN xổ xong + verify đủ đài ⇒ `_rerun_free_models_after_scrape(today, "MN")` |
| 2 | `scheduler.py:1823-1827` | MT xổ xong + verify đủ đài ⇒ `_rerun_free_models_after_scrape(today, "MT")` |
| 3 | `scheduler.py:6128-6140` | trigger MN ⇒ chạy lại **MB** (MT bị bỏ từ V10766, `_V10766_SKIP_MT_REPREDICT = True` :6134); trigger MT ⇒ chạy lại **MB** |
| 4 | `scheduler.py:6177-6206` | đọc `lottery_results.tail_db` của **miền kích hoạt, ngày D** ⇒ `fresh_cross_tails` (2–4 đuôi ĐB) |
| 5 | `scheduler.py:6237-6345` | truyền `fresh_cross_tails` + `include_same_day_cross=True` cho smart-ensemble (:6244-6245), smart-ml (:6269-6270), combo-no-token (:6294-6295) và 4 model đơn (:6321-6333) |
| 6 | `scheduler.py:2081-2088` | `predict_with_lstm(..., fresh_cross_tails=...)` |
| 7 | `lstm_predict.py:180-186` | xác suất gốc = `sigmoid(logits / 1,5)` |
| 8 | **`lstm_predict.py:188-203`** | **`probs[idx] = min(1.0, probs[idx] + 0.05)`** cho mọi đuôi trong `fresh_cross_tails` — cộng thẳng vào xác suất, không qua model |
| 9 | `lstm_predict.py:206` · `:226` · `:249-250` · `:268` | độ tự tin, top-N, độ mạnh, verdict đều tính **sau** khi cộng; verdict = `CHOT_HA` khi độ mạnh ≥ 3,5 (LSTM ~5,2 ⇒ luôn `CHOT_HA`) |
| 10 | `scheduler.py:2121-2150` | ghi `_v68_traceability.fresh_cross_tails_sample` vào `analysis_text` rồi `save_prediction` |
| 11 | `database.py:2463-2464` | cắt còn **2 số** đầu |
| 12 | `database.py:2491-2494`, `:2594-2651`, `:2673-2686` | `UNIQUE(date, target_region, ai_model)` + `INSERT OR REPLACE`: MB trước mốc cào 17:30 (`schedule_mt`) ⇒ lượt sau MN **ghi đè** số 05:00 ở cột «DĐ Trước»; lượt sau MT ⇒ «cuốn chiếu»: `pre_result_numbers` = số sau MN, `main_numbers` = số sau MT |

LSTM **không có** đặc trưng liên miền nào: chuỗi đầu vào và 28 đặc trưng meta chỉ đọc kết quả **của chính miền**, ngày < D
(`lstm_data_builder.py:34-49`, `:56-177`; `lstm_predict.py:151-174`). Mối nối duy nhất với ĐB MT là bước 8.

### 1.2 Cỡ của +0,05 so với thang xác suất của chính model — vì sao nó lấn át

`a2_lstm_thang_xac_suat.py` (dòng chính thức từ 02/2026; xác suất đã lưu làm tròn 4 chữ số):

| | n dòng | p1 (trung vị) | p1 − p2 (trung vị) | p1 − p10 (trung vị [p10; p90]) | ngày có p1 − p10 < 0,05 |
|---|---:|---:|---:|---:|---:|
| MB dòng không cộng | 33 | 0,5230 | 0,0024 | 0,0112 [0,0080; 0,0152] | 97,0% |
| MB dòng có cộng — chỉ các đuôi KHÔNG được cộng | 262 | — | 0,0032 | 0,0104 [0,0062; 0,0176] | 100% |
| MN (không bao giờ cộng) | 292 | 0,5251 | 0,0031 | 0,0134 [0,0077; 0,0198] | 100% |
| MT dòng không cộng | 189 | 0,5242 | 0,0033 | 0,0154 [0,0093; 0,0238] | 99,5% |

⇒ Model trả **gần như cùng một xác suất (~0,52) cho mọi đuôi**; cả top-10 nằm trong ~0,01. Phép cộng 0,05 lớn **~5 lần** dải top-10 và
**~15 lần** khoảng cách hạng 1–hạng 2. Quy ra logit gốc (ví dụ MB 06/12, dòng #37979): dải hạng 1 → hạng cuối = 0,063 logit; +0,05 quanh
p≈0,5 ≈ 0,300 logit ⇒ **gấp 4,8 lần** (`a2` mục 5).

Vì sao lấn át (cơ chế, theo mã):
1. **Model gần như phẳng.** Checkpoint giữ lại thường ở **epoch 1–2** (MB 79,1% dòng — `a6`), AUC kiểm định MB ≈ **0,50** (`a6`).
2. **Nhiệt độ làm phẳng thêm.** `lstm_predict.py:180` ghi «`TEMPERATURE = 1.5 # sharpen (>1 = sharper)`» — **sai**: chia logit cho T>1
   **kéo xác suất về 0,5** (vd logit +0,4: 0,5987 → 0,5663; `a2` mục 5). Phép cộng cố định nên càng lớn tương đối.
3. **Cộng trong không gian xác suất, cố định**, không theo thang của model — chú thích mã ghi «conservative».
4. **Chỉ 2–4 đuôi được cộng cho 2 suất** (MT 2–3 đài/ngày) và `save_prediction` cắt còn 2 số.

Kết quả dựng lại thứ hạng gốc (bỏ +0,05 — chính xác cho top-k với k ≤ số đuôi không được cộng trong danh sách, xem
`chung_bc_lstm.dung_lai_top_goc`):

| | dòng có cộng | cả 2 số đang lưu là đuôi được cộng | 2 số GỐC của model mất hết | 2 số gốc giữ nguyên |
|---|---:|---:|---:|---:|
| MB | 262 | 243 (92,7%) | 230 (87,8%) | **0** |
| MT (đến 01/07) | 100 | 96 (96,0%) | 91 (91,0%) | **0** |

Đuôi được cộng lọt vào 2 số đang lưu: hạng gốc **ngoài cả danh sách top-10 đã lưu** ở **92,3%** lượt (MB, 466/505) và 90,8% (MT,
178/196); chỉ 2,6% vốn đã ở hạng 1–2. Khoảng cách xác suất gốc tới hạng 1: trung vị 0,0268, lớn nhất 0,0497 (MB) — tức mọi đuôi ĐB nằm
trong vòng 0,05 dưới hạng 1 đều được đẩy lên đầu. Hệ quả phụ: độ mạnh tăng trung vị +0,10 (MB) / +0,15 (MT) điểm; không dòng có cộng nào
đạt ngưỡng «confident» (luôn top-10 «fallback») — ngưỡng `CONFIDENCE_THRESHOLDS` (`lstm_predict.py:38-45`) cố định từ backtest
12/02/2026, không cập nhật theo các lần học lại hằng tuần.

### 1.3 Đo trên số đã lưu, theo tháng (`a1_lstm_db_theo_thang.py`)

Bảng `predictions` (cột thật: `date · target_region · ai_model · main_numbers · pre_result_numbers · run_source · created_at · late ·
analysis_text`); giải ĐB đọc từ `lottery_results.prizes_json['Giải Đặc Biệt']` (cùng khoá ở cả 3 miền), đối chiếu cột `tail_db`:
**0/2.434** dòng lệch. Dòng chính thức = không late, không shadow, `created_at` ≤ hạn chốt §55 (loại 7 MB · 12 MT · 8 MN dòng tạo sau hạn).

**MB — `main_numbers` (số đang bỏ phiếu, cột «DĐ Sau KQ») ∩ đuôi ĐB MT cùng ngày:**

| tháng | n | ≥1 số trùng | CẢ 2 số trùng | nền ngẫu nhiên ≥1 / cả 2 |
|---|---:|---:|---:|---:|
| 2026-02 | 14 | 0 | 0 | 4,8% / 0,04% |
| 2026-03 | 30 | 13 | 11 | 4,8% / 0,04% |
| 2026-04 | 30 | 29 | 29 | 4,8% / 0,04% |
| 2026-05 | 31 | 30 | 27 | 4,9% / 0,04% |
| 2026-06 | 30 | 30 | 28 | 4,7% / 0,04% |
| 2026-07 | 31 | 31 | 28 | 4,8% / 0,04% |
| 2026-08 | 31 | 31 | 29 | 4,8% / 0,04% |
| 2026-09 | 30 | 30 | 26 | 4,7% / 0,04% |
| 2026-10 | 31 | 31 | 28 | 4,9% / 0,04% |
| 2026-11 | 30 | 30 | 30 | 4,8% / 0,04% |
| 2026-12 (đến 06/12) | 6 | 6 | 5 | 5,0% / 0,04% |
| **từ 04/2026** | **250** | **99,2%** | **92,0%** | 4,8% / 0,04% |

Tách theo cờ «dòng có cộng +0,05» (`_v68_traceability`): **có cộng 262 dòng → ≥1: 99,2%, cả 2: 92,0%** · **không cộng 32 dòng → ≥1: 3,1%,
cả 2: 0%** ⇒ ghép số xuất hiện **đúng và chỉ** ở dòng có cộng. Dòng có cộng đầu tiên: **19/03/2026** ở cả MB lẫn MT (đúng «V6.8 Valid
Day 1 = Mar 19» của CHANGELOG); MT dòng có cộng cuối cùng **01/07/2026**; MN **0** dòng. Tháng 03 có 12 ngày có cộng, 9 trong đó mang nhãn
`auto_daily` vì khi đó chưa tách `run_source` theo pha. Số đo khớp từng tháng với phép đo trước trên máy chủ
(`docs/phien_20261206/ml_giai_doan/do_lstm_vong_db_out.txt`).

**Các cặp khác (từ 04/2026):**

| cặp | n | ≥1 | cả 2 | nền ≥1 / cả 2 | ghi chú |
|---|---:|---:|---:|---:|---|
| MB `pre_result_numbers` («DĐ Trước») ∩ ĐB **MN** ngày D | 248 | 99,2% | **96,0%** | 6,1% / 0,07% | cột «DĐ Trước» = chép đuôi ĐB MN |
| MB `main` ∩ ĐB MN ngày D | 250 | 7,6% | 0,8% | 6,1% / 0,07% | — |
| MB `pre` ∩ ĐB MT ngày D | 248 | 4,4% | 0% | 4,8% / 0,04% | — |
| MT `main` ∩ ĐB **MN** ngày D | 249 | 38,2% | 34,5% | 6,1% / 0,07% | 04–06/2026: 97–100% ngày; từ 07/2026: 0–1 ngày/tháng — dừng 01/07 (V10766) |
| MT có cộng / không cộng (toàn dải) | 100 / 188 | 100% / 3,7% | 96% / 0% | — | |
| MT `main` ∩ ĐB MB ngày D-1 | 250 | 2,0% | 0% | 2,0% / 0% | không có đường mã |
| MN `main` ∩ ĐB MB ngày D-1 | 251 | 3,6% | 0% | 2,0% / 0% | MN không bao giờ chạy lại — không có đường mã; n nhỏ, không kết luận (RM-04) |
| MN `main` ∩ ĐB MT ngày D-1 | 251 | 5,2% | 0% | 4,8% / 0,04% | như trên |

### 1.4 Từ nhật ký: số 05:00 → sau MN → sau MT (`a3_lstm_nhat_ky_thay_the.py`)

`scheduler_logs` (27/03 → 06/12; 508 pha) giữ dòng «📸 Snapshot MB: … lstm=[a, b]» ghi TRƯỚC mỗi lượt chạy lại (`scheduler.py:6158-6167`) —
nơi duy nhất còn số 05:00 sạch của LSTM MB.

| MB | ngày | cả 2 số = đuôi ĐB miền kích hoạt | ≥1 số | 2 số 05:00 của model mất hết |
|---|---:|---:|---:|---:|
| sau lượt chạy lại MN (cộng ĐB MN) | 252 | 96,4% | 100% | 88,1% |
| sau lượt chạy lại MT (cộng ĐB MT) | 251 | 92,4% | 100% | 88,0% |
| **MT** sau lượt chạy lại MN (đến 01/07) | 95 | 94,7% | 100% | 88,4% |

Kiểm phép dựng lại (mục 1.2): 2 số gốc dựng từ dòng cuối **=** số 05:00 trong nhật ký ở **211/253** ngày MB, **86/95** ngày MT. Ngày lệch
chủ yếu 06–09/2026, thêm vài ngày 03–05/2026 và 26/11, 02/12 — xem mục 3.3 (tính tất định trong ngày).

### 1.5 Mã có từ khi nào (`a0_nguon_goc_ma.py`)

- `git log -S CROSS_BOOST -- web/backend/lstm_predict.py` → **`10a0bb5` (23/03/2026 00:27)** — chính là commit **thêm tệp** vào kho; git
  **không giữ** lần viết đầu. `fresh_cross_tails` trong `scheduler.py` cũng xuất hiện lần đầu ở `10a0bb5`.
- DOC_SAID — `CHANGELOG.md` «## V6.8 — FRESH DATA WIRING FIX (2026-03-17)»: «`lstm_predict.py` … apply +0.05 boost» · «LSTM boost =
  heuristic, not model-level»; V6.8.3 (18/03 21:38): `lstm_predict.py` mới lên máy chủ; «V6.8 Valid Day 1 = Mar 19». Dữ liệu khớp: ghép
  số MB/MT bắt đầu giữa tháng 03 (`a1`).
- Dừng phía MT: commit `0887800` (01/07/2026) «V10766: MT skip MN->MT re-predict» — lý do ghi trong mã là đo tiền (`scheduler.py:6129-6133`).
  **Phía MB chưa từng có thay đổi tương ứng.**

### 1.6 Lệch tài liệu ↔ mã (DOC_SAID ≠ CODE_DID)

| tài liệu / chú thích | mã thật làm |
|---|---|
| `lstm_predict.py:192` «Additive boost (conservative)» | thay **cả 2 số** của model ở 87,8% ngày MB (mục 1.2) |
| `lstm_predict.py:180` «>1 = sharper» | T=1,5 làm **phẳng** xác suất |
| `CHANGELOG.md` V6.8.1: cột «DĐ Trước KQ» đổi tên «DĐ Ban Đầu» (số dự đoán ban đầu) | với LSTM MB cột đó là số sau lượt chạy lại MN = chép đuôi ĐB MN (96,0% ngày); số ban đầu thật (05:00) chỉ còn trong nhật ký |
| `_v68_traceability.trigger_region` (`scheduler.py:2132`) | thật ra ghi `source_regions` («MT,MN»), không phải miền kích hoạt |

---

## 2. Học / kiểm định

### 2.1 Bốn model ML thật (đọc mã, không đoán)

`combo_super.ML_MODELS` (`combo_super.py:63-69`) và `INDIVIDUAL_ML_MODELS` (`scheduler.py:6321`): **`meta-learning`** (LightGBM — `meta_learner.py`,
dự phòng LogisticRegression nếu thiếu LightGBM), **`lstm`** (BiLSTM + attention — `lstm_model.py`), **`xgboost`** và **`random-forest`**
(`ml_models.py`). Cả 4 `output_eligible=True` (`model_registry.py:769-818`). Mỗi model một bộ riêng cho từng miền (MN/MT/MB).

### 2.2 Học ở đâu, khi nào

| | chi tiết | bằng chứng |
|---|---|---|
| lịch chính | APScheduler job `auto_retrain`, **Chủ nhật 02:00** (cài đặt `system.retrain_day='sun'`, `retrain_time='02:00'`) | `scheduler.py:9133-9146`; `app_settings` |
| đường chạy | `_run_auto_retrain` → tiến trình con `_v10646_retrain_guard.py --force` (timeout 2.700 s) | `scheduler.py:7998-8106` |
| bên trong | chụp checkpoint V11184 (không chụp được ⇒ huỷ) → tiến trình con `_retrain_all.py` (meta/xgb/rf × 3 miền) → LSTM 3 miền trong cùng tiến trình guard | `_v10646_retrain_guard.py:91-158` |
| dự phòng | cron 06:30 hằng ngày, học lại nếu tệp model mới nhất > **8 ngày** | `_v10646_retrain_guard.py:46`; `ml_retrain_guard_log` |
| thực tế | 26 lần RETRAINED: 21 lúc 02h, **4 lúc 06:32** (15/06, 24/06, 03/07, 13/07 — model cũ 8,2–9 ngày vì đường trong tiến trình chết «I/O operation on closed file»), 1 lúc 00:05 (02/08); thêm 02/12 09:30 `v11222_chi_lstm` (`training_history`) | `a6` mục 3 |
| ghi đè | tệp model ghi **thẳng** vào `data/models` đang phục vụ; đường «ứng viên + so trên holdout» V11188 **chưa nối** production; AUC tụt chỉ ghi cảnh báo («KHONG tu go ve ban cu, cho owner quyet»); cổng AUC V17.3 đã ngừng | `_v11188_atomic_retrain.py:1-35`; `scheduler.py:8013-8016`; `training_history.ghi_chu` |
| LSTM ghi giữa chừng | mỗi epoch tốt hơn là `torch.save` đè lên `data/models/lstm_{R}.pt` đang phục vụ | `lstm_model.py:210-228` |

**Cửa sổ dữ liệu học:**
- **LSTM:** 500 ngày xổ gần nhất làm ngày đích (`_v10646_retrain_guard.py:144` `max_dates=500`; `lstm_data_builder.py:261-265`), mỗi mẫu
  = chuỗi 30 ngày xổ trước + 28 đặc trưng meta; nhãn = 100 ô đuôi về trong ngày đích (mọi giải, mọi đài). Dữ liệu `date < hôm nay`
  (`statistical_analyzer.py:75-77`).
- **3 cây:** 300 ngày xổ gần nhất (`_retrain_all.py:34`; `meta_data_collector.py:577-578`), mỗi ngày 30 ứng viên điểm thống kê cao nhất
  + **10 mẫu âm ngẫu nhiên** hạng 31–50 (`meta_data_collector.py:356-362`) ⇒ ~12.000 dòng (`samples`=2.400 ở tập test = 20%, `a6`).

### 2.3 Cách chia kiểm định — từng model

| | chia | xáo trộn | tập «test» dùng vào | chuẩn hoá | seed | model phục vụ học trên |
|---|---|---|---|---|---|---|
| **lstm** | theo thời gian 80/20 theo chỉ số ngày (`lstm_model.py:81-90`) | chỉ xáo trong 80% học (`DataLoader shuffle=True`, `:104`) | **chọn epoch / dừng sớm** (`:199-240`) **VÀ** báo AUC, precision@10 (`:246-293`) — cùng một tập | mean/std tính trên **cả 500 mẫu** gồm 20% test (`lstm_data_builder.py:345-348`) | **không** (không `torch.manual_seed`/`np.random.seed`; mixup `np.random.beta` + `torch.randperm` `:175-182`) | 80% cũ nhất (~400 ngày); 100 ngày mới nhất **không** cập nhật trọng số |
| **meta-learning** | thời gian 80/20 theo thứ tự dòng CSV (`meta_learner.py:160-163`); CSV ghi theo ngày tăng dần | không | chỉ ghi log (`valid_sets`, không dừng sớm — `:231-242`) + báo AUC (`:281-293`) | `StandardScaler` khớp trên 80% (`:173-175`) | **không đặt** (mặc định thư viện — chưa kiểm phiên bản) | 80% cũ nhất (~240 ngày) |
| **xgboost** | như trên (`ml_models.py:163-166`) | không | `eval_set` chỉ theo dõi, không dừng sớm (`:235-240`) + báo AUC | khớp trên 80% (`:176-178`) | `random_state=42` (`:232`) | 80% cũ nhất |
| **random-forest** | như trên | không | chỉ báo AUC (`:297-305`) | khớp trên 80% | `random_state=42` (`:277`) | 80% cũ nhất |
| dữ liệu học 3 cây | — | — | — | — | mẫu âm `random.sample` **không seed** (`meta_data_collector.py:359-362`) ⇒ bộ học khác nhau mỗi lần dựng | — |
| Optuna (nếu có tệp tham số) | dùng đúng tập test làm **mục tiêu tối ưu** + dừng sớm LightGBM trên test (`optuna_tune.py:127-131`, `:168-171`, `:205`) | — | — | — | `create_study` không seed | tệp `data/models/optuna_params/best_params_{R}.json` có trên **máy dev** (10/04/2026); trên **máy chủ**: V11135 ghi «KHONG TON TAI» (28/08) — **chưa kiểm lại** |

### 2.4 Câu «20% dữ liệu mới nhất được giữ lại để kiểm định» — đúng đến đâu

- **Đúng** ở chỗ: cả 4 model chia **theo thời gian**, không xáo trộn ngẫu nhiên giữa học và kiểm định.
- **Sai / thiếu** ở chỗ:
  1. **LSTM**: 20% đó là tập **chọn checkpoint** (dừng sớm, PATIENCE=15) **và** tập **báo cáo** — không có holdout sạch. Thống kê chuẩn hoá
     cũng lấy từ nó. (Đã được V11135 — `_v11135_ml_eval_dung.py:8-21` — ghi nhận ngày 28/08; mã học production **vẫn y nguyên**.)
  2. **Model phục vụ không được học lại trên 100%**: 20% mới nhất (LSTM ~100 ngày, cây ~60 ngày) **không bao giờ** vào trọng số; dự đoán ngày
     D dùng model mà dữ liệu học dừng ở ~2–3 tháng trước.
  3. **AUC gộp (ngày × đuôi)** không đo khả năng chọn số trong ngày: ở MT một điểm chỉ biết «hôm nay mấy đài» đạt **AUC 0,5591** (100 ngày)
     / 0,5558 (60 ngày); MN 0,525; MB 0,500 (1 đài/ngày) — `a7`. AUC MT đã ghi (LSTM trung vị 0,539; cây 0,536–0,550) **không vượt** mức
     «chỉ số đài» này; MB ≈ 0,50 (`a6`). (Cây đo trên dòng ứng viên chứ không phải 100 đuôi ⇒ hai số không khít — đây là chỉ ra cơ chế.)
  4. **Optuna** (nếu bật) chọn siêu tham số bằng chính tập test ⇒ AUC test không còn độc lập (chưa kiểm trạng thái trên máy chủ).

### 2.5 Có dòng nào sau mốc học rò vào học không?

- **Dữ liệu tương lai so với lúc học: không.** Mọi truy vấn học dùng `date < ngày đích` / `date < hôm nay` (`statistical_analyzer.py:75-77`;
  nhãn `meta_data_collector.py:85-115`); `cross_region_momentum` lúc học dùng `include_same_day=False` ⇒ `date < D` cho mọi miền kề
  (`meta_data_collector.py:444`, `:594-597`, `:244-254`).
- **Rò trong mẫu (đã sửa 02/12/2026 — V11222):** trước V11222, đặc trưng meta LSTM ô 16 = số đuôi về **của chính ngày đích** và tự tương quan
  trễ đọc **kết quả ngày đích** (`lstm_data_builder.py:61-66`, `lstm_predict.py:166-168`) ⇒ **mọi model LSTM dùng từ 02 đến 01/12/2026 được học
  với nhãn rò vào đặc trưng**, còn lúc chạy đặc trưng đó = 0 / 1 (FU-486). Ba cây: lúc chạy dựng đặc trưng khác lúc học (4 đặc trưng tần suất
  = 0, trễ chỉ từ giải ĐB, ứng viên xếp theo trọng số tối ưu) — FU-489 (`meta_predict.py:47-53`).
- **Rò của tập kiểm định vào chọn model:** LSTM (chọn epoch + chuẩn hoá) — như 2.4.

### 2.6 Những gì quy trình học tự ghi (`a6_hoc_va_kiem_dinh.py`)

- **Epoch được giữ của LSTM** (từ `analysis_text.model_info.epoch`, EPOCHS=100, PATIENCE=15): **MB 239/302 dòng (79,1%) từ checkpoint epoch ≤ 2**
  (phân bố {1: 43, 2: 196, 3: 31, 4: 24, 5: 7, 7: 1}); MN chủ yếu epoch 3–4; MT 4–6. ⇒ val_loss nhỏ nhất xuất hiện ngay sau 1–2 epoch rồi
  không giảm trong 15 epoch kế ⇒ mạng phục vụ gần như **chưa học** gì ngoài mức nền — khớp với xác suất phẳng ~0,52 ở mục 1.2.
- **AUC test 12 lần học gần nhất** (không phải tỉ lệ trúng): LSTM MB 0,500–0,513 (trung vị 0,504) · MN 0,497–0,513 · MT 0,513–0,551;
  meta MB trung vị 0,503 · MN 0,513 · MT 0,536; RF MB 0,499 · MN 0,521 · MT 0,550; XGB MB 0,509 · MN 0,516 · MT 0,537.
- **Trạng thái**: mỗi model 21 dòng FAILED = 7 Chủ nhật × 3 miền (17/05, 24/05, 31/05, 14/06, 21/06, 28/06, 12/07/2026 — đường học trong tiến
  trình chết); meta-learning 3 ROLLBACK (05/04, 26/04, 10/05/2026).

---

## 3. Lineage học vs chạy

### 3.1 Nguồn dữ liệu từng model × miền × lượt

| model · miền | lúc HỌC (CN 02:00) | lượt sáng 05:00 (trước 31/07: 04:00) | lượt chạy lại sau MN (~16:3x) | lượt chạy lại sau MT (~17:30) |
|---|---|---|---|---|
| **lstm · MB** | `lottery_results` MB (mọi giải), `date <` hôm học; 500 ngày đích; `data/lstm_data_MB.npz` | giống lúc học (ngày < D) | + **+0,05** cho đuôi ĐB **MN** ngày D (`tail_db`) | + **+0,05** cho đuôi ĐB **MT** ngày D |
| **lstm · MT** | MT riêng | giống lúc học | đến 01/07/2026: **+0,05** đuôi ĐB MN ngày D; từ 01/07: không chạy lại | — |
| **lstm · MN** | MN riêng | giống lúc học | MN không bao giờ chạy lại | — |
| **3 cây · MB** | `meta_training_MB.csv`: đặc trưng từ MB 30 ngày lịch (< D) + `cross_region_momentum` từ **MT `date < D`** (35 dòng-đài gần nhất) + trễ 14 ngày; nhãn mọi đuôi ngày D; 30 ứng viên + 10 mẫu âm | top-30 ứng viên, momentum MT `< D` | `include_same_day_cross=True` nhưng MT chưa xổ ⇒ như lượt sáng | momentum đọc **MT `≤ D`** (có MT ngày D) |
| **3 cây · MT** | momentum từ **MN** (xổ trước: `< D` lúc học) + **MB** (xổ sau: luôn `< D`) | `< D` | đến 01/07: momentum có **MN ngày D** | — |
| **3 cây · MN** | momentum từ MT (xổ sau: luôn `< D`) | `< D` | không chạy lại | — |

Bảng, cột, tệp dùng: `lottery_results.prizes_json` (đặc trưng + nhãn — `statistical_analyzer.py:55-113`, `meta_data_collector.py:85-115`,
`:205-292`) · `lottery_results.tail_db` (đuôi được cộng — `scheduler.py:6184-6197`) · `data/models/{lstm_R.pt, xgboost_R.joblib (+_scaler,
_metrics.json), random-forest_R.joblib, meta_learner_R.pkl}` · `data/lstm_data_R.npz` · `data/meta_training_R.csv` ·
`data/models/optuna_params/best_params_R.json` (nếu có) · bảng `predictions` / `model_daily_eval` cho trọng số tầng sau (mục 4).

### 3.2 Mọi chỗ đầu vào lúc chạy KHÁC lúc học

| # | chỗ lệch | mã | còn hiệu lực? | tác động đo được |
|---|---|---|---|---|
| L1 | **+0,05** đuôi ĐB miền xổ trước — chưa từng có lúc học | `lstm_predict.py:188-203`; `scheduler.py:6237-6345` | MB: **còn**; MT: dừng 01/07/2026 | mục 1 (`a1`–`a3`) |
| L2 | `cross_region_momentum` đọc ngày D của miền kề xổ trước ở lượt chạy lại (Q2 — **chỉ ghi nhận**) | `meta_data_collector.py:205-292` (`<=` khi `include_same_day=True`, :244-249); học dùng `False` (:444, :594-597) | MB sau MT: **còn**; MT sau MN: dừng 01/07 | MB: 2 số đổi sau lượt MT ở meta **74,2%** · xgb **68,0%** · rf **52,0%** ngày (n=244); tháng 10 (tháng không nhiễu trong ngày): 25/31 · 22/31 · 16/31. MT (đến 01/07): 66,7% · 55,2% · 46,0% (n=87) — `a5`. Đây là thay đổi tổng giữa hai lượt; tách phần riêng của momentum khỏi L8: **chưa kiểm** |
| L3 | tập ứng viên: học có 10 mẫu âm hạng 31–50/ngày, chạy chỉ top-30 | `meta_data_collector.py:356-362`; `meta_predict.py:64-67` | còn | chưa đo (AUC test tính trên quần thể có mẫu âm) |
| L4 | nhiệt độ T=1,5 lúc chạy; val_loss lúc học tính trên logit thô | `lstm_predict.py:180-186`; `lstm_model.py:199-207` | còn | không đổi thứ hạng; làm phẳng xác suất ⇒ +0,05 lấn mạnh hơn (1.2) |
| L5 | ngưỡng tự tin LSTM cố định từ 12/02/2026, model học lại hằng tuần | `lstm_predict.py:38-45` | còn | 0/362 dòng có cộng đạt «confident» (`a2`) |
| L6 | chuẩn hoá meta LSTM có thống kê tập kiểm định | `lstm_data_builder.py:345-348` | còn | chưa đo |
| L7 | đặc trưng LSTM rò nhãn lúc học / hằng số lúc chạy; đặc trưng 3 cây lúc chạy dựng khác lúc học | FU-486 · FU-489 | **đã sửa 02/12/2026** (V11222) | ảnh hưởng toàn bộ 02–11/2026 |
| L8 | bản vá trọng số TOÀN TIẾN TRÌNH khi backtest (`calculate_stat_score` bị thay cho cả tiến trình) ⇒ lượt ML chính thức có lúc tính bằng trọng số backtest | `statistical_analyzer.py:773-778` (chú thích FU-505) | **đã sửa 02/12/2026** | phù hợp với hiện tượng mục 3.3 (chưa kiểm từng ngày) |
| L9 | tệp model bị thay trong ngày (bộ tự chữa 06:32) ⇒ lượt sáng và lượt chiều dùng hai model khác nhau | `_v10646_retrain_guard.py:175-186` | có thể tái diễn khi model > 8 ngày | 4 ngày (15/06, 24/06, 03/07, 13/07) — `a5` |
| L10 | combo-super: trước 02/12 tự chạy lại 4 ML trong bộ nhớ (LSTM **không** có +0,05, xác suất LSTM đọc sai khoá ⇒ 0,5); từ 02/12 đọc dòng chính thức (LSTM **đã** cộng, kèm xác suất đã cộng) | `combo_super.py:974-1030` (bản cũ, nay không còn ai gọi); `:1247-1348` | đổi 02/12 | mục 4 |

### 3.3 Tính tất định và truy vết phiên bản model

- **Cùng ngày, cùng tệp model, số khác nhau.** MB, so lượt sáng với lượt sau MN (với 3 cây, MN không phải miền kề của MB nên đầu vào phải
  y hệt): meta **44/244 (18,0%)**, xgb **46/244 (18,9%)**, rf **44/244 (18,0%)**, smart-ml 77/244 (31,6%) ngày khác nhau — 50 ngày, tập trung
  06–09/2026, tháng 10 = **0/31** (`a5`). Với LSTM (bỏ +0,05 rồi so): khác ở **42/253** ngày (`a3`), cùng nhóm ngày. Giải thích được: 4 ngày
  học lại 06:32 (L9) và 02/12 (ngày cài V11222 — đổi mã dựng đặc trưng, học lại LSTM 09:30). Phần còn lại **phù hợp** với L8 (FU-505) —
  **chưa kiểm từng ngày**.
- **Thứ tự tập hợp:** smart-ensemble (`scheduler.py:2978`, `:2985`, `:3084`) và smart-ml (`:3311`, `:3318`, `:3409`) lấy 2 số đầu từ
  `list(set_a & set_b)`. Đuôi là chuỗi ⇒ thứ tự phụ thuộc `PYTHONHASHSEED` của tiến trình: 20 tiến trình con cùng một phép giao cho
  `[68,88]` 12 lần, `[88,68]` 8 lần (`a8`). Phần giao ≥ 2 số ở smart-ml **86,2% (MB) · 89,0% (MN) · 93,5% (MT)** ngày, ≥ 3 số (có thể đổi
  cả số) 52,8–66,7%; smart-ensemble 32,9–56,9% (`a4`). Dịch vụ có đặt `PYTHONHASHSEED` hay không: **chưa kiểm** (không có tệp `.service`
  trong kho).
- **Không có mã phiên bản model trong dòng dự đoán:** chỉ LSTM ghi `val_loss`/`epoch`, cây ghi `model_auc` trong `analysis_text`; không có
  băm tệp model. Từ V11184 có checkpoint trước mỗi lần học (giữ 6 bản) nhưng dòng `predictions` không trỏ tới checkpoint nào.

---

## 4. Tác động từng lớp

### 4.1 Đường chảy

```
lottery_results ──► 4 ML (meta · lstm · xgb · rf) ──► predictions (2 số/model/miền/ngày, UNIQUE, ghi đè)
   │  tail_db ngày D ──(+0,05)──► lstm                │
   │  prizes_json ngày D ──(momentum)──► 3 cây         ├─► smart-ensemble (2 trong 4 ML theo bạch thủ 30 ngày) ─┐
   │                                                   ├─► smart-ml (xgb + rf) ─────────────────────────────────┤
   │                                                   ├─► combo-no-token (4 ML; rời FINAL từ 01/08) ───────────┤
   │                                                   ├─► combo-super (top-3 của 4 ML + 3 AI) ─────────────────┤
   │                                                   └─► FINAL (10 phiếu/miền) ◄───────────────────────────────┘
   └──────────────────────────────────────────────────────────► final_bundles ──► /du-doan · /choi
predictions / model_daily_eval ──► tỉ lệ bạch thủ / WR ──► trọng số FINAL · chọn cặp smart-ensemble · xếp hạng combo-super
```

### 4.2 Ai dùng số ML, nặng bao nhiêu (mã)

| tầng | dùng gì | trọng số (mã) |
|---|---|---|
| **FINAL** `main.py:9810` | 10 phiếu `output_eligible` (`main.py:9871-9876`; `model_registry.get_output_eligible_ids` :944-972): 4 ML + smart-ensemble + smart-ml + combo-super + 3 AI; MB **tắt cổng loại phiếu** (`main.py:9933-9934`, QD-087) | điểm/số = `effective_weight × (strength/10) × verdict_weight × lane_weight × position_weight` (`main.py:10131-10190`): `effective_weight` = tỉ lệ bạch thủ 30 ngày của model / tổng các model (`database.py:3344-3428`) khi ≥ 5 mẫu; `verdict_weight` 1,5 cho CHOT/CHOT_HA (LSTM luôn CHOT_HA vì độ mạnh ~5,2 ≥ 3,5 — `lstm_predict.py:268`); vị trí 1,0 / 0,82 (MB, MT; +0,05 nếu bạch thủ ≥ 25% hoặc WR ≥ 40%, trần 0,9) |
| **smart-ensemble** `scheduler.py:2859-3190` | 2 trong 4 ML có tỉ lệ bạch thủ 30 ngày cao nhất (`:2894-2905`), danh sách top-10 của LSTM (đã cộng) | phần giao trước (`:2978-2985`, thứ tự tập hợp), còn lại xen kẽ theo WR 14 ngày; chênh WR > 15 ⇒ model trội chiếm hết (`:3010-3046`) |
| **smart-ml** `scheduler.py:3217-3409` | xgb + rf (top-5 mỗi model) | phần giao trước (thứ tự tập hợp), xen kẽ theo WR 30 ngày |
| **combo-no-token** `scheduler.py:3538-3830` | 4 ML (kể cả LSTM đã cộng) + tăng điểm liên miền | WR × vị trí + thưởng liên miền; `output_eligible=False` từ 01/08 (V10937, `model_registry.py:855-881`) — vẫn chạy, không vào FINAL |
| **combo-super** `combo_super.py:1351` | top-3 hợp nhất từ 4 ML + AI trong roster (≥1 ML, ≥1 AI — `:1441-1478`); từ 02/12 đọc dòng chính thức (`:1272-1348`) | ML: trọng số WR thích nghi [0,3; 2,0] × xác suất model (`:1631-1685`) — với LSTM là `lstm_probability` **đã cộng** (`:1327`) |
| **/choi** `_v10759_money_board.py:69-75`, `:572-575` | đúng `bach_thu` / `lo2` của FINAL (V11221) | kế thừa FINAL |

> *(agent chính thêm 07/12, theo cổng PRJ-SELECTION-WINDOW)* Các cửa sổ 14 / 30 ngày ở bảng trên là **tham số mã** (cách mỗi tầng tính trọng số), không phải
> tuyên bố hiệu quả — tài liệu này không đo tỉ lệ trúng (QD-085 G1). Số đo hiệu quả theo đủ bộ cửa sổ: V11084 · V11086.

### 4.3 Đo trên số đã lưu (`a4_tac_dong_lop.py`, từ 06/04/2026 — ngày có `score_breakdown`)

**Phần điểm phiếu FINAL theo lớp (trung bình theo ngày):**

| miền | AI | 3 cây | lstm | smart-ml | combo-no-token (đến 01/08) | smart-ensemble | combo-super |
|---|---:|---:|---:|---:|---:|---:|---:|
| MB | 43,0% | 22,9% | **12,6%** | 11,2% | 9,2% | 5,1% | 2,2% |
| MT | 36,5% | 29,0% | 11,0% | 11,5% | 12,0% | 7,3% | 2,4% |
| MN | 47,6% | 23,6% | 7,4% | 9,5% | 9,3% | 6,4% | 2,4% |

(Phép xấp xỉ «top-2 theo tổng điểm thành phần = lo2 thật» khớp MB 215/245, MT 219/245, MN 229/246 ngày.)

**Lan truyền đuôi ĐB MT vào FINAL MB:** bộ lô 2 số FINAL MB chứa đuôi ĐB MT cùng ngày ở **66/245 ngày (26,9%)** (2 số chọn ngẫu nhiên ≈ 4,8–6%);
bạch thủ là đuôi ĐB MT ở **34 ngày**. Trong **72** số như vậy: **LSTM bỏ phiếu 70 (97%)**, smart-ensemble 44, combo-super 14, combo-no-token 10,
cây/smart-ml 15, ≥1 AI 35 (49%); **31** số chỉ có LSTM / smart-ensemble / combo-no-token đỡ (không AI, không combo-super). Bỏ riêng phiếu LSTM
(xấp xỉ, chưa bỏ phần LSTM đã chảy vào smart-ensemble / combo-no-token) ⇒ chỉ **22/72** số còn trong top-2 ⇒ LSTM là phiếu quyết định ở
**~50/72**. AI cũng bỏ phiếu cho các số ĐB MT này (gemini-2.5-flash 20, gpt-5.4 16, gemini-2.5-pro 14 …) — đường của AI nằm ngoài phạm vi
kiểm toán ML này. MT (đến 01/07): 8/87 ngày lo2 chứa đuôi ĐB MN, LSTM quyết định ~2/8.

**smart-ensemble:** có LSTM trong cặp MB **154/246 (62,6%)**, MT 103/245, MN 136/246; ở dòng chạy lại MB có LSTM, ≥1 số smart-ensemble = đuôi
ĐB MT **128/153 (83,7%)**, không LSTM 7/92 (7,6%).
**combo-super:** LSTM được chọn MB 83/240 ngày trước 02/12 (số LSTM **chưa** cộng, xác suất phẳng 0,5 do đọc sai khoá) → 2/5 ngày từ 02/12
(số **đã** cộng).

### 4.4 Thước chấm làm trọng số chấm đúng số đã cộng

`model_daily_eval.main_numbers` (LSTM) = `predictions.main_numbers` ở **244/244** ngày mỗi miền (`a4` mục E). Vì vậy tỉ lệ bạch thủ / WR của
«LSTM MB» — dùng cho `effective_weight` ở FINAL, chọn cặp smart-ensemble, xếp hạng combo-super (`combo_super._ti_le_bach_thu`) — thực chất là
tỉ lệ của **cách chép đuôi ĐB MT**, không phải của mạng LSTM.

---

## 5. Điều chưa kiểm được / giới hạn

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
2. **Tệp `best_params_*.json` (Optuna) trên máy chủ** — chưa kiểm; V11135 (28/08) ghi «không tồn tại». Máy dev có (10/04/2026) ⇒ nếu ai chạy
   học trên máy dev sẽ ra model khác máy chủ.
3. **`PYTHONHASHSEED` của dịch vụ** — chưa kiểm; `a8` chỉ chứng minh cơ chế.
4. **Nguyên nhân từng ngày «cùng ngày khác số»** (mục 3.3) ngoài 4 ngày học lại 06:32 và 02/12 — chưa kiểm; phù hợp với FU-505 (đã sửa 02/12).
   Cần nhật ký máy chủ / mtime tệp model / checkpoint để khẳng định.
5. **Tách phần riêng của `cross_region_momentum`** trong số đổi của 3 cây sau lượt MT (L2) — chưa kiểm (trước 02/12 lẫn với L8; sau 02/12 mới
   6 ngày ⇒ **chưa được phép kết luận**, RM-04). Không chạy lại model (máy dev không có torch / xgboost; tệp model máy dev là bản 10/04 — không phải
   production, RM-13).
6. **Xác suất LSTM chỉ lưu top-10** ⇒ không đo được độ trải của cả 100 đuôi; phép dựng lại thứ hạng gốc chỉ chính xác cho top-k (k ≤ số đuôi
   không cộng trong danh sách) và trong sai số làm tròn 4 chữ số (hoà ở mức 0,0001 có thể đảo thứ tự).
7. **Phép «bỏ phiếu LSTM» ở FINAL là xấp xỉ** (chỉ cộng điểm thành phần; khớp lo2 thật 215/245 ngày MB) và **chưa** trừ phần LSTM đã chảy vào
   smart-ensemble / combo-no-token / combo-super ⇒ ~50/72 là cận dưới của mức quyết định.
8. **Hạt giống mặc định của LightGBM** (khi không đặt seed) — chưa kiểm theo phiên bản đang cài trên máy chủ.
9. **Đường AI** (AI cũng bỏ phiếu cho đuôi ĐB MT cùng ngày, mục 4.3) — ngoài phạm vi; chưa kiểm cơ chế.
10. **File DB local** đổi kích thước sau giờ đồng bộ (<máy chủ> → <máy chủ> byte, mtime 08:40, có `-wal`/`-shm`) — không do các script
    này (chỉ mở `mode=ro`); không thấy dòng dữ liệu nào mới hơn giờ đồng bộ (đầu `a1_lstm_db_theo_thang_out.txt`). Sha256 hiện tại của tệp
    local chưa tính lại.
11. Phạm vi thời gian: dòng LSTM có từ 09/02/2026 (không có dữ liệu 01/2026); nhật ký `scheduler_logs` từ 27/03/2026.
