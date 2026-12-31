# V11409 — Triển khai có điều kiện `Hermes v3.1` (`12/12` ML artifact thật, `10/10` provider `HTTP 200`, `1` lịch `one-shot` `2027-01-01 MN`), Lô `\$3,00` `B0/B2/B4` (`BLOCKED_PREFLIGHT`, `\$0,00`), Tách `2×2` `ARM_1` & `3` bản rút lại `PRJ-RETRACTION-001` (`QD-110`)

> **Phạm vi bản công khai đã lọc (`2026-12-31 23:28 VN`):** `QD-110` (`QD3112`) · **Chi phí API thật phiên này:** `\$0,082472` (duy nhất `1` lượt Preflight E2E trên `srv2277540`, `PREFLIGHT_NOT_LIVE_CELL`, **`gen_out=0`**) + `\$0,0000` (lô sandbox `B0/B2/B4` chặn sớm tiền kiểm) · **`0` sửa `web/` · `0` ghi/deploy/restart `vietnix` · `0` bật nạp miền `D` · `CAP50_FULL` = `OFF` mặc định · `Retrain 03/01` vẫn `hold_flag=false` (chưa đổi lịch)** · **`0` lịch lặp trên `srv2277540`** (chỉ đặt `2` lịch `one-shot` `MaxIterations=1` cho đúng `1` ô live đầu tiên **`2027-01-01 MN`**, không khóa bù `31/12`) · `0` lộ ký tự khóa API · `4/4` SHA-16 LF khóa `B-WAVE1` nguyên vẹn · `0` push kho mã nguồn riêng · `0` `.py`/`.diff`, IPv4, email, khóa bí mật, cụm từ cấm.
> **Liên kết chéo:** nối tiếp [V11408](../V11408_TONG_LUC_2_VPS_VIETNIX_HERMES_VA_GOC_PROMPT_ML_20261231/REPORT_V11408.md) (`edeb63c`) và [REPORT_V11400.md §45](../V11400_KIEM_TOAN_SHADOW_LUAT7NGAY_SDASH_20261227/REPORT_V11400.md).

---

## 1. Tóm tắt — Trả lời `6` câu hỏi hằng ngày & `2` việc ngắn cần Anh chốt tiếp

### `6` câu hỏi bắt buộc hằng ngày (`2026-12-31`, `9` ô live `29–31/12` + kiểm gốc `V11409`)

1. **Hôm nay tìm ra gì?** (a) Trên `srv2277540`, `Hermes v3.1` đã dựng thật venv khớp **`9/9`** phiên bản thư viện ML của `vietnix`, nạp thật **`12/12` model (`28/28` artifact SHA-256 khớp)** và gọi thật **`10/10` lời gọi OpenRouter `HTTP 200`** (`\$0,082472`, `29,6s`). (b) Tách `2×2` `ARM_1` phát hiện `V11408` **nói quá**: `L1` (sửa nhãn *Bến Tre* T3) tăng `AUC 6/6` nhưng **tụt `TOTAL MN BT` (`60d: −3`, `153d: −4`)**, không ô nào đạt `p < 0,05`. (c) `MN 31/12` (`id=1532`) có `3` nhánh song song: `'38'` (`#43`) bị chặn ở Nhánh A (`Top-30`) nhưng do **`gemini-2.5-flash` sinh ở Nhánh B**; **`PP-1`** bỏ qua `'13'` (`5` voter) vì chỉ `1/5` mang cờ chữ `[CONV-DOWNGRADE]`. (d) Khóa cục bộ cũ `25/12` trên máy dev trả `HTTP 401`, và `google/gemini-2.5-flash` đã bị gỡ khỏi danh mục OpenRouter (`HTTP 404`). (e) `MT`/`MB` buổi chiều chạy trước nguồn **`0/153` ngày** (`MT auto_daily 05:00` chạy trước `153/153` là đúng lịch sáng).
2. **Đã thử gì?** (a) Dựng & kiểm thử thật `Hermes v3.1` (`ML-T4 <= 2,22e-16`, `RM-15` đua `10` luồng ngân sách sát trần `\$1,48/\$1,50` & `\$14,95/\$15,00` = `0` cent vượt trần, `1` lượt Preflight E2E thật `2026-12-31 MN`). (b) Thí nghiệm `2×2` cô lập `ARM_1` (`60d` và `153d` walk-forward) + đối chiếu giờ đọc thật `153` ngày (`§55`) + truy vết `3` nhánh `MN 31/12`. (c) Tiền kiểm lô sandbox `B0/B2/B4` trần `\$3,00` (`5/5` kiểm `RM-15` PASS, `27` prompt `< cutoff`, chặn sạch `401/404`, **`\$0,0000`** đã chi). (d) Dựng cổng máy **`"Hơn Final A"`** (`RM-15 6/6 PASS`) & mổ `9/9` ô live `29–31/12`.
3. **Cứu được ca nào?** Trên `9` ô live `29–31/12`: **`B1_D6_CAP40`** cứu **`1` ca `BT`** (`29/12 MT`: `24→18`, G1 `41618`) và **`1` ca `RAW`** (`31/12 MB`: `82→44`, G4 `2044`, `dBT=0, dST=0`); **`CAND_PHUC_2FAM`** cứu đúng **`1` ca `RAW`** (`31/12 MB`, `dBT=0, dST=0`). **`CAND_CAP50_FULL` và `CAND_CAP50_SLOT2`: `0/9` ca cứu.**
4. **Làm mất ca nào?** **`B1_D6_CAP40`** làm mất **`2` ca `BT`** (`30/12 MT`: `76→38`, `30/12 MB`: `44→91` ⇒ `dBT = −1` bị cổng máy chặn **`DENY_BT_REGRESSION_NO_ST_COMPENSATION`**). **`B3_CNT_S1` (`0-AI`)** làm mất **`1` ca `ST` chính thức** (`29/12 MT`: `18→82`). `B2_EQ_ELIG`, `CAND_CAP50_FULL`, `CAND_CAP50_SLOT2`, `CAND_PHUC_2FAM`: `0` ca mất trên `9` ô.
5. **Giữ / bỏ bản nào?** **Giữ `Final A` và `F-BT`** trên `vietnix`; **giữ `CAP50_FULL`/`SLOT2` ở `OFF` mặc định** (chỉ ghi nhận song song trong biên nhận); **không nâng `B1_D6_CAP40` hay `CAND_PHUC_2FAM`** (`DENY_RAW_HITS_ONLY`, đảo chiều `W_302 −10 ST_all`); **chưa bật nạp thêm miền `D`**; **chưa đổi lịch `Retrain 03/01`**; **chưa bật lịch lặp trên `srv2277540`** (chờ biên nhận thật của `1` ô live đầu tiên `2027-01-01 MN`).
6. **Ngày mai (`01/01/2027`) đào tiếp ở đâu?** (a) **`15:36 VN` → `16:48 VN`:** lấy **biên nhận ô live đầu tiên của `Hermes v3.1` (`2027-01-01 MN`, `ONE-SHOT`)** — seal trước cutoff `15:45:00` → chụp `Final A` cùng kỳ → chấm ghép cặp `2` mẫu số → báo Anh xét có bật lịch lặp hay không; đồng thời theo dõi `kimi-k2.5` (`4.014/4.096` tok, `23,1s`) và `deepseek-v4.1-flash` (`3.287/4.096` tok, `9,6s`). (b) Sau khi Anh chốt key sandbox + slug Gemini thay thế, chạy thật `81/81` lượt lô `\$3,00` `B0/B2/B4`. (c) Đào tiếp gốc **`PP-1` (`verdict_reason` marker chỉ đếm `1/5` voter)** và tách bạch tác động `F1` vs `L1` theo từng miền.

### Hai việc gọn cần Anh chốt để mở khóa phần còn chặn

| # | Việc | Vì sao cần Anh chốt | Dòng trả lời gọn |
|---|---|---|---|
| **1** | **Mở khóa lô `\$3,00` sandbox `B0/B2/B4`** (`0/81`, hiện `\$0,0000`) | Khóa cũ `25/12` cục bộ trả `HTTP 401`, và `google/gemini-2.5-flash` trả `HTTP 404` trên OpenRouter (`489` model). Cần Anh **(a)** nạp khóa sandbox non-FINAL mới (hoặc cho phép đọc RAM key Hermes `/etc/shadow-v2/openrouter.env` tính vào sổ `\$3,00` riêng) và **(b)** chọn slug Gemini thay thế (khuyên **`google/gemini-3.5-flash-lite`**, worst-case `\$0,1746 <= \$0,35`). | `Mở khóa lô \$3 B0/B2/B4: gemini=google/gemini-3.5-flash-lite; key=<mới hoặc đọc RAM key Hermes>` |
| **2** | **Việc vận hành RIÊNG: Phương án `B` hoãn `Retrain 03/01`** | Kiểm `RO` lúc `23:21 VN`: vẫn **`hold_flag=false`** (và `_v10646_retrain_guard.py` chưa đọc cờ này!), đang phục vụ `28` tệp `27/12`. | `Duyệt áp B hoãn 03/01; P1=<tên>, P2=<tên>` |

*(Sau **`2027-01-01 ~16:50 VN`**, khi có đủ biên nhận ô live đầu tiên `2027-01-01 MN` của `Hermes v3.1`, em sẽ báo ngay để Anh xét bật lịch lặp.)*

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2026-12-31T23:07:49+07:00` (`QD-110` · `QD3112`, ghi đủ tại `docs/SO_TUONG_TAC_OWNER.md`):**
  > *«Duyệt Hermes v3 có điều kiện: kiểm môi trường ML, provider và trần chi trên đúng VPS Hermes; chạy thử một ô live kế tiếp, đủ seal và kết quả đối chứng mới bật lịch lặp. Trần \$1,50/ngày, \$15/đợt. Duyệt riêng \$3 sandbox B0/B2/B4. Giữ nguyên Final A; chưa bật nạp miền D, chưa chọn CAP50 làm mặc định và chưa đổi lịch retrain theo V11408.»*
- **Kèm chỉ thị mục tiêu & 3 đính chính `V11408`:** tìm `Final Shadow` vượt `Final A` bằng dự đoán live (không chỉnh bản đang đo theo kết quả vừa xổ); tách `2×2` `ARM_1`; ghép liên miền theo giờ đọc đầu vào thực tế của từng lượt; tách `3` nhánh song song `MN 31/12`; khóa cổng đăng ký trước `"Hơn Final A"`; trả lời **`6` câu hỏi hằng ngày**.

---

## 3. Đào bới / phát hiện & Bằng chứng đo thật

### 3.1. Ba lớp nguồn `§62` (`A60`)
- **`OWNER_SAID`:** `QD-110` (`2026-12-31 23:07:49+07:00`, mục 2).
- **`CODE_DID`:** `Hermes v3.1` dựng thật trên `srv2277540` (`/opt/final-shadow-v3/venv` khớp `9/9` thư viện `vietnix`, `28/28` artifact SHA-256, `12/12` ML parity, `10/10` provider `HTTP 200`, `\$0,082472`, `gen_out=0`, `0` repeating timer/crontab); `0` sửa `web/`; `0` ghi `vietnix`; `4/4` khóa `B-WAVE1` nguyên vẹn.
- **`DOC_SAID`:** **`3/3` bản rút lại `PRJ-RETRACTION-001` (đủ `4/4` phần)** ở mục 3.4 đính chính thẳng `3` chỗ nói quá / sai phương pháp của `V11408`.

### 3.2. Kết quả thật `Hermes v3.1` trên VPS `srv2277540` (`Đội 1`)

- **Môi trường cô lập:** `/opt/final-shadow-v3/venv` (`Python 3.12.3`) cài khớp **100%** `9/9` thư viện `vietnix` (`numpy==2.2.6`, `pandas==2.3.3`, `scipy==1.15.3`, `scikit-learn==1.7.2`, `lightgbm==4.6.0`, `xgboost==3.2.0`, `joblib==1.5.3`, `torch==2.11.0+cpu`, `httpx==0.28.1`), trống **`79G/96G`**. Giữ nguyên `100%` `/opt/shadow-v2/` và `9` biên nhận `SV2-WAVE1`.
- **Cách ly quyền:** `shadowv2-gen` **không** đọc được `scorer_only/`; `shadowv2-scorer` **không** đọc được `/etc/shadow-v2/openrouter.env` và `snapshots/`; `shadowv2-gen` đọc được `openrouter.env` (`0o400`, `0` lộ ký tự).
- **`28/28` artifact ML & `12/12` parity vs `vietnix`:** SHA-256 khớp `100%`; `pair_exact_match=12/12`; `LightGBM / XGBoost / RandomForest` `max_diff = 0,0`; `LSTM` `max_diff = 6,0e-8`; `ML-T4` reload `<= 2,22e-16`; lọc đúng `17` dòng *Bến Tre* T3 MN.
- **Cổng ngân sách nguyên tử `RM-15` (song song + retry):** đua `10` luồng sát trần ngày (`\$1,48/\$1,50` → `1` allow, `9` deny, tổng `\$1,495`) & trần đợt (`\$14,95/\$15,00` → `1` allow, `9` deny, tổng `\$14,98`) = **`0` cent vượt trần**; `0` retry cho `400/401/402/403/404`; `1` retry cho `5xx`; `FAIL_CLOSED` khi thiếu `usage`; thiếu artifact ⇒ `EXIT_BLOCKED=20` (cấm fallback `stat_baseline`).
- **Preflight E2E thật `2026-12-31 MN` (`PREFLIGHT_NOT_LIVE_CELL`, `29,5981s`, **`gen_out=0`**, `\$0,082472` ghi thật vào `budget_ledger.json`):** `FS_V31_PRIMARY = ['13', '35']` (`smart-ml=['13','96']`, `smart-ensemble=['13','35']`, `combo-super=['13','35']`), `prompt_coherence = true (0 issues)`, `Opus P_C2` `contract.valid = true`.

| Model | Nhóm | Trạng thái | Provider | Độ trễ | Token vào / ra | Chi phí USD | Cặp số |
|---|---|---|---|---:|---|---:|---|
| `claude-opus-4.6` | `priority_day1` | `HTTP 200` (`PAIR_OK`) | Claude Platform on AWS | `4620.8 ms` | `1817` / `148` | `\$0.013353` | `['35', '13']` |
| `gemini-3.5-flash` | `priority_day1` | `HTTP 200` (`PAIR_OK`) | Google | `6383.1 ms` | `1928` / `1602` | `\$0.018079` | `['35', '13']` |
| `gpt-5-mini` | `priority_day1` | `HTTP 200` (`PAIR_OK`) | Azure | `11827.5 ms` | `1536` / `1315` | `\$0.003148` | `['35', '19']` |
| `kimi-k2.5` | `priority_day1` | `HTTP 200` (`PAIR_OK`) | Azure | `23060.0 ms` | `1670` / `4014` | `\$0.013624` | `['35', '13']` |
| `gpt-oss-120b` | `benchmark_5` | `HTTP 200` (`PAIR_OK`) | Crusoe | `3785.4 ms` | `1600` / `943` | `\$0.00033` | `['35', '58']` |
| `deepseek-v4-pro` | `benchmark_5` | `HTTP 200` (`PAIR_OK`) | Inworld | `1957.5 ms` | `1599` / `124` | `\$0.002508` | `['13', '96']` |
| `claude-sonnet-5` | `benchmark_5` | `HTTP 200` (`PAIR_OK`) | Claude Platform on AWS | `13182.9 ms` | `1949` / `1135` | `\$0.015926` | `['35', '13']` |
| `deepseek-v4.1-flash` | `benchmark_5` | `HTTP 200` (`PAIR_OK`) | CoreWeave | `9570.5 ms` | `1625` / `3287` | `\$0.002246` | `['35', '52']` |
| `gemini-3-flash-preview` | `benchmark_5` | `HTTP 200` (`PAIR_OK`) | Google | `2135.1 ms` | `1928` / `115` | `\$0.001367` | `['35', '13']` |
| `claude-opus-4.6(P_C2) (`P_C2`)` | `pc2_anchor_branch` | `HTTP 200` (`PAIR_OK`) | Claude Platform on AWS | `3614.5 ms` | `1792` / `97` | `\$0.011891` | `['35', '13']` |

*(Lưu ý kỹ thuật khi chạy live `2027-01-01 MN`: `kimi-k2.5` dùng `4.014/4.096` completion tokens trong `23,1s`, `deepseek-v4.1-flash` dùng `3.287/4.096` tokens trong `9,6s`.)*

### 3.3. Lô AI sandbox `B0 / B2 / B4` trần cứng `\$3,00` (`Đội 3` — `BLOCKED_PREFLIGHT`, `\$0,0000`)

- **Trạng thái thật:** **`0/81` lượt trả phí**, **`\$0,0000 / \$3,00`**, `0` biên nhận AI giả, `5/5` kiểm `RM-15` đạt (`budget_subcap`, `budget_total_cap`, `O_CREAT|O_EXCL`, `401 0-retry`, `4` lỗi parser), `27` prompt `< cutoff` kiểm `B0=9/9` lỗi coherence vs **`B2=0/9` (`−58,1%` ước lượng)** vs **`B4=0/9` (`−75,4%` ước lượng)**.
- **Hai lỗi chặn thật (không tự ý vá vượt quyền):**
  1. `AUTH_KEY_INVALID_HTTP_401`: tệp khóa non-FINAL cũ cục bộ (`25/12`) trả `HTTP 401 "User not found."` trên `/auth/key`, `/key`, `/credits`. *(Khóa hoạt động hiện nằm trên `/etc/shadow-v2/openrouter.env` của VPS Hermes.)*
  2. `MODEL_404_NOT_IN_OPENROUTER_CATALOG`: `google/gemini-2.5-flash` không còn trong `489` model live OpenRouter (`HTTP 404`). Ứng viên thay thế trong trần phụ `\$0,35`: **`google/gemini-3.5-flash-lite`** (`\$0,1746`), `google/gemini-3-flash-preview` (`\$0,2229`), `google/gemini-2.5-flash-lite` (`\$0,0329`).
- **Tầng bằng chứng (`RM-04` / `RM-12`):** khi mở khóa chạy thật, lô `9` ô này **chỉ** nghiệm thu định dạng, giữ `#1`, thiếu `#2`, timeout, token và chi phí; **không** dùng thay kỳ live trên Hermes.

### 3.4. Ba bản rút lại `PRJ-RETRACTION-001` (đủ `4/4` phần) & Kết quả `2×2` `ARM_1` / Giờ đọc thật liên miền / `3` nhánh `MN 31/12` (`Đội 2`)

### Bản rút lại #1 — `ARM_0 → ARM_1` KHÔNG phải «chỉ làm sạch nhãn» (nhiễu trộn `X` & `y`, `12.000/12.000` dòng đổi `X`)

| Phần bắt buộc | Nội dung đầy đủ |
|---|---|
| **1. Chỗ gốc** | - `E:\Lottery_AI_Notion_Reports\V11408_TONG_LUC_2_VPS_VIETNIX_HERMES_VA_GOC_PROMPT_ML_20261231\REPORT_V11408.md`, **Mục 3.4, dòng 89**, ngày `2026-12-31`.<br>- Kèm liên đới: `tong_luc_vietnix_hermes_final_b_20261231\BAN_DO_3_NGUON_DANG_CHAY_TUNG_SUA_CON_NGHEN_20261231.md`, **Mục 2, dòng 90** (`MN ARM_0 → ARM_1: 12.000/12.000 hàng đổi đặc trưng hoặc thứ tự Top-30 khi loại Bến Tre T3`) và **Mục 2.2 dòng 130**. |
| **2. Nguyên văn câu sai** | > «- **`ARM_0 → ARM_1` (chỉ làm sạch nhãn & retrain `MN`, giữ `MT EXACT 0,0`):** tăng `AUC` cả **`3/3` thư viện `MN`**: `LGBM 0,4890→0,5103 (+0,0213)`, `XGB 0,4991→0,5110 (+0,0119)`, `RF 0,5031→0,5226 (+0,0195)`. Lắp vào `TOTAL` `MN`: **`BT 22→27 (+5, cứu 13/mất 8), ST 39→40 (+1), RAW 50→53 (+3)`** (trong khi `ARM_0` tụt `ST 39→35, RAW 50→45`).»<br><br>*(Và câu kết luận ở `REPORT_V11408.md` dòng 90: «⇒ **`ARM_1` (`v2-A` + retrain `MN` sạch) thắng sạch & an toàn nhất.**»)* |
| **3. Điều đúng, kèm phép đo tái lập được** | **Vì sao sai & vì sao JSON `V11408` ghi `12.000/12.000`:** `doi2_ban_do_3_nguon_va_goc_ml_retrain_lien_mien.py:1205–1208` so `r_old["tails"] != r_new["tails"]` giữa `day_cache_raw_mn` (`exclude_non_play=False`) và `day_cache_clean` (`exclude_non_play=True`). Do `exclude_non_play=True` loại *Bến Tre* Thứ Ba khỏi cửa sổ lịch sử `30` ngày trượt, **cả `300/300` ngày train** đều lệch thứ tự `Top-30` (`300 × 40 = 12.000` dòng bị cộng trọn ngày), **và ngay cả khi ghép `1-đối-1` theo khóa ổn định `(date, tail)`**, **`12.000/12.000` dòng train vẫn thực sự đổi giá trị `X`** (`max_abs_diff_X = 79,0`, do `freq_deviation` `12.000`, `freq_z_score` `11.896`, `stat_rank` `10.306`, `total_score` `7.089`, `convergence_score` `6.831`, `freq_count` `5.917`; riêng `cross_region_momentum` = `0` dòng đổi), trong khi **nhãn `y` chỉ đổi `182/12.000` dòng** (`182` dòng Thứ Ba, `0` dòng ngày thường).<br><br>**Kết quả tách `2×2` nghiêm ngặt theo khóa `(date, tail)` (`0` lệch thứ tự dòng, assert cứng `F0_L1: changed_X=0, max_abs_diff_X=0.0` & `F1_L0: changed_y=0`, tái lập bằng `doi2_tach_2x2_arm1_gio_doc_lien_mien_va_3nhanh_mn3112.py`, `SHA-16 LF: 739f035174cd2c29`):**<br>- Phần tăng **`AUC`** trên `MN` đến **chủ yếu từ `L1` (chỉ sửa nhãn *Bến Tre* T3)**: `F0_L1 > F0_L0` trên **cả `6/6` phép đo** (`60d`: `LGBM +0,0192`, `XGB +0,0193`, `RF +0,0177`; `153d`: `LGBM +0,0183`, `XGB +0,0125`, `RF +0,0140`).<br>- Ở tầng **`TOTAL MN`**, **KHÔNG ô nào đạt ý nghĩa thống kê** (`exact_mcnemar_p` từ `0,1628` đến `1,0000`!). Cụ thể `F0_L1` **giảm `BT`** ở cả `60d` (`26→23, −3, cứu 5/mất 8, p=0,5811`) lẫn `153d` (`66→62, −4, cứu 10/mất 14, p=0,5413`); `F1_L1` tăng `BT` ở `60d` (`26→30, +4, p=0,4545`) nhưng **giảm `BT` ở `153d`** (`66→62, −4, p=0,5847`); còn `F1_L0` tăng `BT` (`60d: +5, p=0,2668`; `153d: +9, p=0,1628`) dù `AUC` trên `60d` lại giảm cả `3/3` thư viện!<br>- *(Lưu ý mẫu số `ST≥1 chính thức` trên `MN` = `0/0` vì `money_board_daily_lock` của `MN` theo `QD-086 C1 · QD-089` khóa `MN_BT1_OFFICIAL_V1` 1 số, `131/131` dòng `LENGTH(songthu)=6`.)* |
| **4. Quyết định dựa trên số sai** | Khuyến nghị ưu tiên kỹ thuật `ARM_1` (`v2-A` + retrain `MN` sạch) tại **`REPORT_V11408.md` Mục 4 dòng 160** (*«vì là đòn bẩy ML lớn nhất toàn thí nghiệm (`+0,0311 AUC` walk-forward `MN`, `+5 BT` `TOTAL` `MN`)»*) và **`F-BT`** tại Mục 9 dòng 209 (*«`ARM_1` (`v2-A` + clean `MN` retrain) thắng sạch (`+0,0311 AUC`, `+5 BT` `MN`)»*). **Cả hai chưa được áp lên `vietnix` (`paused=false`, `0` deploy)**; nay đổi cách diễn đạt chính xác: *sửa nhãn `L1` cải thiện `AUC` nhất quán `6/6`, nhưng chưa có bằng chứng thống kê cải thiện `BT`/`ST` ở tầng `TOTAL MN` (`p ≥ 0,1628`, `RM-04`).* |

---

### Bản rút lại #2 — Liên miền `created_at`: chưa đối chiếu từng ngày `D` với giờ chạy thực tế của từng bước miền đích & cảnh báo sai «biên sát» từ ngưỡng tĩnh

| Phần bắt buộc | Nội dung đầy đủ |
|---|---|
| **1. Chỗ gốc** | - `E:\Lottery_AI_Notion_Reports\V11408_TONG_LUC_2_VPS_VIETNIX_HERMES_VA_GOC_PROMPT_ML_20261231\REPORT_V11408.md`, **Mục 3.4, dòng 95**, ngày `2026-12-31`.<br>- Kèm liên đới: `BAN_DO_3_NGUON_DANG_CHAY_TUNG_SUA_CON_NGHEN_20261231.md`, **Mục 4.1, dòng 171–179**. |
| **2. Nguyên văn câu sai** | > «- `MN` đủ `100%` đài `≤16:50`: **`153/153`** (`p50=16:38:38, max=16:48:45`, T3 `22/22`); `MT` đủ `100%` đài `≤17:50`: **`153/153`** (`p50=17:30:01, max=17:35:36`). Cảnh báo biên sát: `final_bundles` live `MT p90=16:47:41` (`max=16:57:32`), `MB p90=17:39:58`.» |
| **3. Điều đúng, kèm phép đo tái lập được** | Vấn đề của câu gốc là **chỉ so `t_mn_complete`/`t_mt_complete` với ngưỡng tĩnh `16:50`/`17:50`**, rồi đặt cạnh phân vị `final_bundles` gây hiểu lầm *«biên sát / nguy cơ chạy sớm»*, **thay vì đối chiếu từng ngày `D` với giờ đọc thực tế của từng bước miền đích** (và bỏ sót việc tách riêng lượt `MT auto_daily 05:00` sáng).<br><br>**Kết quả đối chiếu từng ngày `D` (`2026-08-01..2026-12-31`, `n=153`, đúng quy ước múi giờ `§55`, tái lập bằng `doi2_tach_2x2_arm1_gio_doc_lien_mien_va_3nhanh_mn3112.py`):**<br>- **`MT` so với `t_mn_complete(D)` (`fbt_clean`, `153/153` đủ đài):**<br>&nbsp;&nbsp;• `predictions auto_daily` (`05:00:01–05:00:09`): **`153/153`** ngày chạy **TRƯỚC** `t_mn_complete(D)` (`delta −42.523s..−41.609s`, đúng thiết kế sáng sớm).<br>&nbsp;&nbsp;• `predictions rerun_post_mn`: **`0/153`** ngày tồn tại (đã tắt).<br>&nbsp;&nbsp;• `predictions ai_chain` (`150` ngày có mặt, `16:35:14..16:50:08` bắt đầu): **`0/153`** trước (`min delta +40,75s`).<br>&nbsp;&nbsp;• `predictions fallback` (`2` ngày): **`0/153`** trước (`+73,92s`, `+86,75s`).<br>&nbsp;&nbsp;• `final_bundles.created_at` (naive VN, `153/153`, `16:35:20..16:57:32`): **`0/153`** trước (`min delta +41,13s`, `p50 +243,76s`). *(Kể cả so `MN raw` gồm Bến Tre: **`0/153`** trước!)*<br>&nbsp;&nbsp;• `scheduler_logs t10_chot` (naive UTC `+7h` = `16:55:00`, `150/153`): **`0/153`** trước (`min delta +374,88s`).<br>- **`MB` so với `t_mt_complete(D)` (`153/153` đủ đài):**<br>&nbsp;&nbsp;• `predictions auto_daily`: **`0/153`** ngày tồn tại.<br>&nbsp;&nbsp;• `predictions rerun_post_mt` (`153/153`, `17:30:03..17:36:03`): **`0/153`** trước (`min delta +1,72s`, `p50 +15,26s`).<br>&nbsp;&nbsp;• `predictions ai_chain` (`153/153`, `17:30:45..17:37:05` bắt đầu): **`0/153`** trước (`min delta +43,54s`).<br>&nbsp;&nbsp;• `final_bundles.created_at` (naive VN, `153/153`, `17:30:46..17:46:49`): **`0/153`** trước (`min delta +44,41s`).<br>&nbsp;&nbsp;• `scheduler_logs t10_chot` (naive UTC `+7h` = `17:55:00..17:55:01`, `153/153`): **`0/153`** trước (`min delta +1.163,39s`).<br>- **Tổng hợp:** **`0/153` lượt chiều / `final_bundles` / `t10_chot` của `MT` và `MB` chạy trước khi DB đủ kết quả miền nguồn.** |
| **4. Quyết định dựa trên số sai** | Không quyết định đổi lịch hay bật live nào dựa trên cảnh báo «biên sát» này (`V10766` `MN→MT` vẫn tắt, `MT→MB` vẫn tắt). Tuy nhiên đính chính này loại bỏ nguy cơ hiểu nhầm phải dời lịch `t10_chot` / cắt biên giả tạo, và làm rõ chỉ có **`MT auto_daily` sáng (`05:00`)** thực sự chạy trước `MN` (`153/153`), còn mọi lượt chiều và khóa bundle đều tuân thủ nhân quả `0/153` vi phạm. |

---

### Bản rút lại #3 — Phễu tuyến tính sai cho ca `MN 31/12` (`bundle id=1532`): gộp nhầm `3` nhánh song song khiến `'38'` (`#43`) trông như đã qua `TOP_N=30`

| Phần bắt buộc | Nội dung đầy đủ |
|---|---|
| **1. Chỗ gốc** | - `E:\Lottery_AI_Notion_Reports\V11408_TONG_LUC_2_VPS_VIETNIX_HERMES_VA_GOC_PROMPT_ML_20261231\REPORT_V11408.md`, **Mục 3.4, dòng 97**, ngày `2026-12-31`.<br>- Kèm liên đới: `BAN_DO_3_NGUON_DANG_CHAY_TUNG_SUA_CON_NGHEN_20261231.md`, **Mục 1.3 dòng 74** và **Mục 5 bảng dòng 220–225**. |
| **2. Nguyên văn câu sai** | > «- **Ca lỗi ML gốc tái hiện đầu-cuối (`2026-12-31 MN`, `bundle id=1532`):** `39` đuôi sạch → **`9`** lọt `TOP_N=30` (`30` rơi ngoài: `TN ĐB '42' #61`, `AG ĐB '87' #51`, `BT ĐB '38' #43`) → **`4`** model trúng (`'25'`, `'91'`, `'38'`, `'44'`) → **`4`** lọt `ranked[:10]` → **`0`** lọt `lo2=['13','23']` (`5` voter ML/tree tụ `'13'`, `pp1 events=[]`).» |
| **3. Điều đúng, kèm phép đo tái lập được** | Biểu diễn `39 → 9 (rơi '38' #43) → 4 (gồm '38')` theo **mũi tên tuyến tính** là **sai bản chất kiến trúc**. Hệ thống `MN 31/12` chạy **`3` nhánh song song** (chi tiết đầy đủ ở Phần IV dưới đây, tái lập bằng `doi2_tach_2x2_arm1_gio_doc_lien_mien_va_3nhanh_mn3112.py`):<br>- **Nhánh A (`Stat Top-30 → RF / XGB / Meta-LGBM`):** chỉ thấy `9/39` đuôi trúng (`['11','25','28','35','68','75','81','91','94']`); **`'38'` (`#43`, ĐB Bình Thuận) bị chặn hoàn toàn ở Nhánh A**, cùng `'87'` (`#51`, ĐB An Giang) và `'42'` (`#61`, ĐB Tây Ninh). Trong Nhánh A chỉ `random-forest` trúng `'25'` (`#20`).<br>- **Nhánh B (`100 số trực tiếp → LSTM + 3 AI live`):** **KHÔNG đi qua lọc `Top-30`**. **`'38'` (`#43`) do `gemini-2.5-flash` chọn trực tiếp** (`top1`, `verdict='CHON_CAN_THAN'`, `strength=3,4`, điểm `TOTAL=0,0326`, hạng `#8`); **`'91'` (`#6`)** do `claude-opus-4-6` chọn (`0,0431`, hạng `#6`); `lstm` chọn `['23' #41, '85' #83]` (trượt); `gpt-oss-120b` chọn `['78' #37]` (trượt).<br>- **Nhánh C (`3` phiếu dẫn xuất → `TOTAL`):** `smart-ml` (`['13','25']`, trúng `'25'`), `smart-ensemble` (`['13','23']`, trượt), `combo-super` (`['78','44' #88]`, trúng `'44'`, `0,0161`, hạng `#10`). *(Còn `combo-no-token ['13','96']` bị loại khỏi `output_eligible`, không góp điểm `TOTAL`.)*<br>- **Vì sao `pp1_convergence_dampener.events == []` dù `'13'` có `5` voters (`0,3494`):** kiểm trực tiếp `main.py:10391–10405` và `verdict_reason` trên `vietnix` RO — `PP-1` **chỉ đếm voter có chuỗi `[CONV-DOWNGRADE]` hoặc `[DIVERSITY-V10.5(?:-SWAP)?]` trong `verdict_reason`**; ngày `31/12`, **chỉ `1/5` voter (`smart-ml`: `[CONV-DOWNGRADE] 13 herding×5 str-1.5`)** mang cờ đó (`4` voter còn lại `marker=False`), nên `_pp1_herd_voter_count['13'] == 1 < 3` ⇒ `events=[]`! |
| **4. Quyết định dựa trên số sai** | Không quyết định đổi `TOP_N_LUC_HOC` nào dựa trên phễu sai này (`REPORT_V11408.md` vẫn giữ khuyến nghị không mở rộng `TOP_N_LUC_HOC`). Đính chính này ngăn mọi hiểu lầm rằng `'38'` hay `'44'` lọt qua `Top-30`, đồng thời chỉ đúng điểm nghẽn thật: **cơ chế gộp điểm `TOTAL` + điều kiện đếm marker của `PP-1`**, chứ không phải chỉ riêng `Top-30`. |

---

#### Dữ liệu tách `2×2` `ARM_1` (`MN`) — BẢNG KẾT QUẢ `2×2` TÁCH BẠCH `ARM_1` TRÊN `MN` (KHÓA `(date, tail)` ỔN ĐỊNH, `0` LỆCH THỨ TỰ DÒNG)

##### II.1. Assert cô lập biến & Giải thích `12.000/12.000` của JSON `V11408`

| Tập dữ liệu | Số ngày / dòng | Kiểu đếm cũ `V11408` (`tails != own_cln`) | Ghép `1-đối-1` theo `(date, tail)`: `changed_X` | `changed_cross` | `max_abs_diff_X` | `changed_y` (Thứ Ba / Ngày thường) |
|---|---:|---:|---:|---:|---:|---:|
| `p60_train_300d` (`2026-01-05..10-31`) | `300` / `12.000` | `300/300` ngày (`12.000/12.000` dòng) | **`12.000`** | `0` | `79,0` | **`182`** (`182` / `0`) |
| `p60_eval_60d` (`2026-11-01..12-30`) | `60` / `2.400` | `60/60` ngày (`2.400/2.400` dòng) | **`2.400`** | `0` | `80,0` | **`54`** (`54` / `0`) |

- **Assert cứng đã PASS (`60d` và `153d`):**
  - `all_4_cells_identical_date_tail_keys = True`
  - `F0_L1` vs `F0_L0`: `changed_X_rows = 0`, `max_abs_diff_X = 0.0` (đúng cả trên `60d` lẫn `153d` `6` block!).
  - `F1_L0` vs `F0_L0`: `changed_y_rows = 0` (đúng cả trên `60d` lẫn `153d` `6` block!).
- **Top cột `X` bị đổi ở `p60_train_300d` khi lọc *Bến Tre* T3:** `freq_deviation (12.000)`, `freq_z_score (11.896)`, `stat_rank (10.306)`, `total_score (7.089)`, `convergence_score (6.831)`, `freq_count (5.917)`, `freq_x_gan (5.917)`, `gan_vs_avg (3.886)`, `rolling_freq_14d (2.315)`, `trend_x_zone (2.300)`.

##### II.2. (a) Đối chứng cặp `60` ngày (`2026-11-01..12-30`, `train=300d`, `n_rounds/trees=200`, `seed=42`)

| Ô `2×2` | `LightGBM` (`AUC` / `P@10`) | `XGBoost` (`AUC` / `P@10`) | `RandomForest` (`AUC` / `P@10`) | `TOTAL BT` (vs `F0_L0` · `p`) | `ST≥1 chính thức` | `ST tất cả` (vs `F0_L0` · `p`) | `RAW` (vs `F0_L0`) |
|---|---|---|---|---|---|---|---|
| **`F0_L0`** (`X_old × y_old`) | `0,5072` / `0,4050` | `0,5006` / `0,3867` | `0,5102` / `0,3933` | **`26/60`** (ref; live `22`) | `0/0` *(N/A)* | `35/60` (ref; live `39`) | `44` (ref; live `50`) |
| **`F0_L1`** (`X_old × y_clean`) | **`0,5264`** / `0,4100` | **`0,5199`** / `0,3967` | **`0,5279`** / `0,4133` | `23/60` (`−3`, `5/8`, `p=0,5811`) | `0/0` *(N/A)* | **`39/60`** (`+4`, `6/2`, `p=0,2891`) | **`51`** (`+7`) |
| **`F1_L0`** (`X_clean × y_old`) | `0,4964` / `0,3850` | `0,4837` / `0,3650` | `0,5068` / `0,4000` | **`31/60`** (`+5`, `9/4`, `p=0,2668`) | `0/0` *(N/A)* | `35/60` (`0`, `5/5`, `p=1,0000`) | `49` (`+5`) |
| **`F1_L1`** (`X_clean × y_clean`) | `0,5002` / `0,3850` | `0,5110` / `0,3800` | `0,5267` / `0,3900` | `30/60` (`+4`, `10/6`, `p=0,4545`) | `0/0` *(N/A)* | **`39/60`** (`+4`, `9/5`, `p=0,4240`) | `46` (`+2`) |

##### II.3. (b) Walk-forward `153` ngày (`2026-08-01..12-31`, `Monthly_30d`, `6` block, `train=300d`, `train < eval`)

| Ô `2×2` | `LightGBM` (`AUC` / `P@10`) | `XGBoost` (`AUC` / `P@10`) | `RandomForest` (`AUC` / `P@10`) | `TOTAL BT` (vs `F0_L0` · `p`) | `ST≥1 chính thức` | `ST tất cả` (vs `F0_L0` · `p`) | `RAW` (vs `F0_L0`) |
|---|---|---|---|---|---|---|---|
| **`F0_L0`** (`X_old × y_old`) | `0,5107` / `0,4000` | `0,5222` / `0,4346` | `0,5179` / `0,4275` | **`66/153`** (ref; live `64`) | `0/0` *(N/A)* | `99/153` (ref; live `103`) | `125` (ref; live `129`) |
| **`F0_L1`** (`X_old × y_clean`) | **`0,5290`** / **`0,4229`** | **`0,5347`** / `0,4281` | **`0,5319`** / **`0,4294`** | `62/153` (`−4`, `10/14`, `p=0,5413`) | `0/0` *(N/A)* | `102/153` (`+3`, `19/16`, `p=0,7359`) | `129` (`+4`) |
| **`F1_L0`** (`X_clean × y_old`) | `0,5125` / `0,4039` | `0,5160` / `0,4196` | `0,5233` / `0,4190` | **`75/153`** (`+9`, `21/12`, `p=0,1628`) | `0/0` *(N/A)* | **`107/153`** (`+8`, `20/12`, `p=0,2153`) | **`144`** (`+19`) |
| **`F1_L1`** (`X_clean × y_clean`) | `0,5268` / `0,4216` | `0,5237` / `0,4124` | `0,5312` / `0,4209` | `62/153` (`−4`, `13/17`, `p=0,5847`) | `0/0` *(N/A)* | `100/153` (`+1`, `16/15`, `p=1,0000`) | `129` (`+4`) |

*(Danh sách đầy đủ từng ngày cứu/mất `rescued_bt_dates`, `lost_bt_dates`, `rescued_st_all_dates`, `lost_st_all_dates` nằm trong `ket_qua_doi2_tach_2x2_arm1_gio_doc_lien_mien_mn3112_20261231.json`.)*
- **Ghi chú `RM-04`:** Trên `TOTAL MN`, **chưa một ô nào đạt `p < 0,05`** (`p` nhỏ nhất là `0,1628` ở `F1_L0 153d BT`), nên **chưa được phép kết luận** về chênh `BT`/`ST` ở tầng `TOTAL`! Điểm mạnh nhất ổn định duy nhất là **`L1` (chỉ sửa nhãn *Bến Tre* T3)** cải thiện `AUC` đồng loạt `6/6` phép đo (`+0,0125..+0,0193`).

---

#### Kiểm `RO` trạng thái thật `Retrain 03/01` trên `vietnix` (`23:21:45 VN`)
- Cờ `.retrain_pause_owner_hold`: **`False` ở `3/3` đường**; phát hiện thêm `_v10646_retrain_guard.py` **chưa đọc cờ này**.
- Lịch `app_settings`: `sun 02:00 VN` (`next_run_vn = 2027-01-03T02:00:00+07:00`, `weight_optimizer_enabled=0`), cron dự phòng `06:30` (`4,19d FRESH_SKIP`, ngưỡng `8d`); đang phục vụ **`28` tệp model `2026-12-27`** (`0` can thiệp).

### 3.5. Cổng máy `"Hơn Final A"` (`RM-15 6/6`), `CAP50_FULL OFF` mặc định & Sổ `39` dòng (`Đội 4`)

- **`RM-15 6/6 PASS` (`5 DENY/HOLD + 1 ALLOW`):** tự đo `VIF` cụm ngày theo `RM-21` (cấm mượn `2,92`). Trên `W_9` live: `B1_D6_CAP40` → **`DENY_BT_REGRESSION_NO_ST_COMPENSATION`** (`dBT = −1`); `CAND_PHUC_2FAM` → **`DENY_RAW_HITS_ONLY`** (`dRAW = +1, dBT = 0, dST_off = 0`); `B2_EQ_ELIG`, `B3_CNT_S1`, `CAND_CAP50_FULL`, `CAND_CAP50_SLOT2` → **`HOLD_INSUFFICIENT_LIVE_EVIDENCE`** (`n = 9/90`).
- **Xác minh `CAP50_FULL` = `OFF` mặc định trên cả `3` tệp cấu hình/runner:** `cau_hinh_final_b_ban_sao_v1.json`, `bo_chay_hermes_v3_ke_thua_final_a.py`, `bo_chay_hermes_v31_ml_that_va_ngan_sach.py`. Ba ứng viên (`CAND_CAP50_FULL`, `CAND_CAP50_SLOT2`, `CAND_PHUC_2FAM`) được tách riêng ngoài nhánh chính `FS_V31_PRIMARY`.
- **Sổ kiểm `39` dòng (`8×12`):** `0` ô thiếu, giữ nguyên **`15` dòng `CHƯA_KIỂM`**.
- **Lưu ý đối chiếu:** trong `BAO_CAO_MO_6_CAU_HANG_NGAY_20261231.md` dòng `31/12 MN`, cụm cũ *"chặn 28/39 đuôi trúng ở Top-30"* được chuẩn hóa theo kết quả `3` nhánh song song của Đội 2 tại mục `3.4` (`'38' #43` bị chặn ở Nhánh A nhưng sinh bởi `gemini-2.5-flash` ở Nhánh B; `PP-1` bỏ qua `'13'` do chỉ `1/5` voter có cờ chữ `[CONV-DOWNGRADE]`).

### 3.6. Lịch tác vụ hiện tại (`9` tác vụ trên `windows_dev`, **`0` lịch lặp trên `srv2277540`**)

| Task ID | Vai trò | Cron (VN `+07:00`) | Chế độ | Đích thực thi |
|---|---|---|---|---|
| `task-7251` | `HERMES_V31_FIRST_LIVE_CELL_SEAL` | `36 15 1 1 *` | ONE_SHOT (MaxIterations=1, ExactTiming=true, IsDaemon=false) | srv2277540 via relay seal --date 2027-01-01 --region MN |
| `task-7252` | `HERMES_V31_FIRST_LIVE_CELL_SCORE` | `48 16 1 1 *` | ONE_SHOT (MaxIterations=1, ExactTiming=false, IsDaemon=false) | srv2277540 via relay freeze-and-score --date 2027-01-01 --region MN |
| `task-7253` | `B_WAVE1_SEAL_MN` | `44 15 * * *` | DAEMON (ExactTiming=true, IsDaemon=true) | windows_dev |
| `task-7254` | `B_WAVE1_SEAL_MT_MB` | `57 16,17 * * *` | DAEMON (ExactTiming=true, IsDaemon=true) | windows_dev |
| `task-7255` | `B_WAVE1_SCORE_MN_MT` | `46 16,17 * * *` | DAEMON (ExactTiming=false, IsDaemon=true) | windows_dev |
| `task-7256` | `B_WAVE1_SCORE_MB` | `52 18 * * *` | DAEMON (ExactTiming=false, IsDaemon=true) | windows_dev |
| `task-7257` | `PILOT_EXTRACT_SEAL_MN` | `18 15 * * *` | DAEMON (ExactTiming=false, IsDaemon=true) | windows_dev |
| `task-7258` | `PILOT_EXTRACT_SEAL_MT_MB` | `38 16,17 * * *` | DAEMON (ExactTiming=false, IsDaemon=true) | windows_dev |
| `task-7259` | `PILOT_SCORE_DAY` | `57 18 * * *` | DAEMON (ExactTiming=false, IsDaemon=true) | windows_dev |

---

## 4. Hướng xử lý và vì sao chọn

1. **Ưu tiên số `1`:** chạy đúng **`1` ô live đầu tiên `2027-01-01 MN`** (`ONE-SHOT`: `15:36` seal → `16:48` freeze-and-score) trên `srv2277540`; **chưa bật lịch lặp** cho tới khi đủ chuỗi `seal trước cutoff → Final A cùng kỳ → chấm đối chứng 2 mẫu số → chi phí thật`.
2. **Giữ kỷ luật khoa học sau đính chính `2×2`:** không dùng kết quả `V11408` cũ để biện minh retrain hay đổi công thức; đào tiếp **cờ `PP-1` (`main.py:10391–10405`)** và cơ chế chọn số gốc trước khi cân nhắc thay đổi `TOTAL`.
3. **Không tự vượt quyền ở lô `\$3,00`:** dừng đúng chỗ (`\$0,0000`) trước `401` & `404`, xin Owner chốt đúng key + slug Gemini thay thế.

---

## 5. Đã làm gì

- Thư mục phiên `trien_khai_hermes_v3_va_mo_goc_20261231/`: mã `Hermes v3.1` + kiểm thử `RM-15` + relay 1 ô live, script & phụ lục `3` bản rút lại `PRJ-RETRACTION-001` của Đội 2, script & báo cáo `BLOCKED_PREFLIGHT` lô `\$3,00` của Đội 3, script/cổng/báo cáo `6` câu của Đội 4, snapshot `9` tác vụ, và `ket_qua_doi5_phan_bien_doc_lap_v11409_20261231.json` (sau phản biện mù Đội 5).
- Hạ tầng `srv2277540`: `/opt/final-shadow-v3/` + `/var/lib/final-shadow-v3/` cô lập (không chạm `/opt/shadow-v2/`).
- Sổ quản trị: ghi nguyên văn `docs/SO_TUONG_TAC_OWNER.md`, nhập **`QD-110` (`QD3112`)** vào `OWNER_DECISION_LEDGER.json` & sinh lại `.md` (`0` quyết định trôi), cập nhật `Mục 7.A` (`26/26` mã, `0` đóng), nối `REPORT_V11400.md §45`.

---

## 6. Cổng kiểm

- `git diff web/` = **trống**; `4/4` SHA-16 LF khóa `B-WAVE1` **khớp tuyệt đối**.
- `_v10920_decision_ledger.py`: **`rc=0` (`0` quyết định trôi)**.
- Đội 1: `venv` khớp `9/9` thư viện `vietnix`, `28/28` artifact SHA-256, `12/12` ML parity (`0,0` / `6,0e-8`), `ML-T4 <= 2,22e-16`, `RM-15` đua `10` luồng ngân sách **`0` cent vượt trần**, Preflight E2E **`10/10 HTTP 200`** (`\$0,082472`), `gen_out=0`, `0` repeating timer/crontab.
- Đội 2: assert `2×2` (`F0_L1 ΔX=0,0`, `F1_L0 Δy=0`) **PASS**, `3/3` bản rút lại `PRJ-RETRACTION-001` đủ `4/4` phần.
- Đội 3: `5/5` kiểm `RM-15` **PASS**, chặn sạch `401/404` với **`\$0,0000` chi**.
- Đội 4: **`RM-15 6/6 PASS`**, `CAP50_FULL` **`OFF` mặc định** trên `3/3` tệp, `0` lệch parity `W_9`.
- Đội 5 (Phản biện mù độc lập `2` lượt): **Pass 1 `PASS_WITH_NOTES`** (đã sửa `L160/L209`, bổ sung `pp1_13_voter_marker_audit_sanitized` vào JSON Đội 2, token `FU-496`, chuẩn hóa `0,082472`) → **Pass 2 `PASS` (`8/8` tiêu chí `C1..C8` `PASS`, `hard_data_contradictions=[]`, `0` hit bảo mật)** ([ket_qua_doi5_phan_bien_doc_lap_v11409_20261231.json](evidence/ket_qua_doi5_phan_bien_doc_lap_v11409_20261231.json)).

---

## 7. Vướng vấp

- Khóa OpenRouter cục bộ cũ `25/12` trả `HTTP 401` (khóa đang chạy thật chỉ ở `/etc/shadow-v2/openrouter.env` trên `srv2277540`).
- `google/gemini-2.5-flash` không còn trong `489` model OpenRouter (`HTTP 404`).
- `kimi-k2.5` (`4.014/4.096` tok, `23,1s`) & `deepseek-v4.1-flash` (`3.287/4.096` tok, `9,6s`) tiệm cận trần completion token `4.096`.
- `_v10646_retrain_guard.py` chưa đọc cờ `.retrain_pause_owner_hold`; `12` báo cáo cũ thiếu `V11386–V11399` (`FU-551`).

---

## 8. Gỡ về

- **`Vietnix Final A`:** `0` sửa `web/`, `0` ghi đĩa, `0` restart.
- **`srv2277540`:** `/opt/shadow-v2/` và `9` biên nhận `SV2-WAVE1` nguyên vẹn `100%`; `0` lịch lặp; hủy `2` lịch `one-shot` (`task-7251`, `task-7252`) là dừng sạch toàn bộ `Hermes v3.1`.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

### A. `FINAL` (`vietnix` — `15` mã)
- **`F-KEY`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=26/12..31/12` ĐẠT; chờ `D+7=02/01/2027`).
- **`F-493`** (`FU-493`) — **`QUÁ_HẠN 2026-12-19`** · `LINUX_LAB_PROVEN_ISOLATED_VM`, `NOT_DEPLOYED`.
- **`F-539a`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=28/12..D+3=31/12` ĐẠT; chờ `D+7=04/01/2027`).
- **`F-539b`** — `ĐÃ_PHÁT_HIỆN` (giữ DB gốc, sau `04/01/2027`).
- **`F-539c`** — `ĐÃ_PHÁT_HIỆN` (`id=31`, `KG 18/10`, `ĐN 02/09`, `235` dòng cũ, `E2 < 04/02/2027`).
- **`F-BT`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=29/12`, `D+1=30/12` ĐẠT; chờ `D+3=01/01`, `D+7=05/01/2027`) · **`V11409` đính chính `ARM_1`:** tách `2×2` thấy `L1` tăng `AUC 6/6` nhưng giảm `TOTAL MN BT` (`60d: −3`, `153d: −4`), không ô nào `p < 0,05`.
- **`F-LOCK-MN`** — `CO_CHU_DICH_V10781_E5` (`31/12` ĐẠT; `02/01` & `09/01` nghỉ theo chính sách).
- **`F-PROMPT`** — `ĐANG_CHẠY_V2_1B_OPUS` (`8/82`) · **`V11409`:** lô `\$3,00` `B0/B2/B4` `BLOCKED_PREFLIGHT` (`0/81`, `\$0,0000`, `401` key cũ + `404` `gemini-2.5-flash`).
- **`F-ML`** — `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (`hold_flag=false`, `_v10646_retrain_guard.py` chưa đọc cờ!) · **`V11409`:** đính chính giờ đọc thật liên miền (`0/153` chiều chạy trước nguồn) & `3` nhánh `MN 31/12` (`PP-1` bỏ qua `'13'` do `1/5` marker).
- **`F-TOTAL`** — `ĐANG_ĐO_LIVE` (`9/45` `B-WAVE1`) · **`V11409`:** cổng `"Hơn Final A"` `RM-15 6/6 PASS`, `CAP50_FULL` **`OFF` mặc định** (`0/9` cứu), sổ `39` dòng (`15` `CHƯA_KIỂM`).
- **`F-545`** (`FU-545`) — **`QUÁ_HẠN 2026-12-24`** · `DEPLOYED_PENDING_LIVE_VERIFY`.
- **`F-546/547`** (`FU-546` **`QUÁ_HẠN 2026-12-26`** · `FU-547` đến hạn **`2026-12-31`**) — `NOT_DEPLOYED`.
- **`F-496`** (`FU-496`) — **`QUÁ_HẠN 2026-12-24 & 2026-12-28`** (`CHƯA_KIỂM` mắt xem `7` trang).
- **`F-GON`** — `ĐÃ_PHÁT_HIỆN` (`0` xóa, kiểm kê `RM-20`, sau `08/01/2027`).
- **`F-QT`** — `ĐÃ_ĐỒNG_BỘ V11409` (`QD-110`) · **`FU-551`** **`QUÁ_HẠN 2026-12-26`** (`12` báo cáo cũ `V11386–V11399` + push kho mã riêng) · **`FU-550`** đến hạn **`2026-12-31`** · `QD-056 D2`/`H0018..21` **`2026-12-29`**.

### B. `SHADOW` (`srv2277540.hstgr.cloud` — `11` mã)
- **`S-HT`** — **`V11409`:** đã dựng `/opt/final-shadow-v3/venv` khớp `9/9` thư viện `vietnix`, `28/28` artifact SHA-256, `79G` trống, cách ly quyền đạt (`v2.2` nguyên vẹn `9` biên nhận); hạn VPS **`15/01/2027`**.
- **`S-KEY`** — **`V11409`:** khóa `/etc/shadow-v2/openrouter.env` xác thực live thật **`10/10 HTTP 200`** (`0` retry, `\$0,082472`, `0` lộ ký tự).
- **`S-PROMPT`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2` (`Opus P1` `9/9`, không phải model thứ `10`).
- **`S-ML`** — **`V11409`:** `12/12` model ML artifact thật chạy dưới `shadowv2-gen` khớp `vietnix` (`0,0` / `6,0e-8`, `ML-T4 <= 2,22e-16`).
- **`S-LIVE`** — **`V11409`:** Preflight E2E thật `10/10 HTTP 200` (`gen_out=0`, **`0` lịch lặp trên `srv2277540`**); đã đặt **`2` lịch `ONE-SHOT`** cho đúng **`1` ô live đầu tiên `2027-01-01 MN`** (`task-7251` `15:36` seal, `task-7252` `16:48` freeze-and-score).
- **`S-DEV`** — **`V11409`:** `9` lịch sạch trên `windows_dev` (`2` one-shot `Hermes v3.1` + `7` daemon `B-WAVE1`/`Pilot`, `0` trùng, `0` lịch cũ `30/12`, `0` lịch lặp trên `srv2277540`).
- **`S-TOTALVAR`** — `ĐÃ_SỬA_BẢN_SAO` (`CAP50_FULL` `OFF` mặc định, đo tiến riêng).
- **`S-DASH`** — `ĐÃ_SỬA_BẢN_SAO` (`v1.3`, `21/21 PASS`, `NOT_DEPLOYED`).
- **`S-HIST`** — `TÁCH_2_GÓI` (`v2.2` sao lưu `2` bản; `B-WAVE1` sau `12/01/2027`).
- **`S-EVAL1`** — `ĐANG_THU_THẬP` (`B-WAVE1 9/45`, `Pilot v2.1b 8/82`, `Hermes v3.1` `0` ô live chờ `2027-01-01 MN`).
- **`S1-REF`** — `BLOCKED` (không nới quyền thư mục gốc trên `vietnix`).

TanPhatAI cần làm: kiểm độc lập `6` hiện vật JSON trong `evidence/` (trọng tâm: `Hermes v3.1` trên `srv2277540` `12/12` ML parity `0,0`/`6,0e-8`, Preflight E2E `10/10 HTTP 200` `\$0,082472`, `gen_out=0`, `0` lịch lặp + `2` lịch `ONE-SHOT` `2027-01-01 MN`; lô `\$3,00` `B0/B2/B4` `BLOCKED_PREFLIGHT` `\$0,0000` `401/404`; `3/3` bản rút lại `PRJ-RETRACTION-001` và khối `pp1_13_voter_marker_audit_sanitized` `1/5`; cổng `"Hơn Final A"` `RM-15 6/6`), kiểm `26/26` mã (`0` đóng) gồm `FU-551`, `FU-550`, `FU-547`, và đối soát biên nhận ô live đầu tiên sau `2027-01-01 16:48 VN`.
