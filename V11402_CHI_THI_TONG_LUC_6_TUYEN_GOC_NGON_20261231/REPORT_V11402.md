# REPORT_V11402 — Chỉ thị tổng lực 6 tuyến GỐC→NGỌN (`F-BT` train-serve skew, `1A/1B`, `VIF` 3 AI, sidecar `RM-15`, `20/20` phiếu 6 trường, `F-PROMPT-C v1.1` khớp live `vietnix`, cổng Retrain `03/01`, `FU-493-CORE`, `FU-547`)

> **Tầng kết luận (`RM-12`):** `REPORT_PROVEN` · **`0` deploy mới** · **`0` sửa `web/`** · **`0` ghi/restart máy chủ live** · **`\$0,00` API trả phí mới** · **`0` push kho mã** · Phản biện độc lập 2 lượt: **`PASS_WITH_NOTES`** (`contradictions=[]`).
> **Cảnh báo `RM-01`:** `artifacts/live_sync/latest_manifest.json` máy dev đã cũ **`~173` giờ** (`2026-12-23T19:05:03+07:00`, vượt ngưỡng `6h`). Tuyến 1 đọc trực tiếp chỉ đọc (`mode=ro`, `PRAGMA query_only=ON`) từ `vietnix`; Tuyến 2 chỉ đọc snapshot/receipt đã khóa mốc. **Không** dùng manifest cũ để đóng `RM-01` hay `QD-056`.

## Bảng kết quả thật `FINAL A vs Shadow` (`6/45` ô đã chấm `29–30/12`, `31/12` chưa tới `15:44 VN`)

*Lưu ý `RM-04`: `BT n=6`, `ST` khóa `n=4` (`MT+MB`; `MN` dùng `MN_BT1_OFFICIAL_V1` chỉ khóa BT1, `id=492, 495`) — **chưa được phép kết luận thắng/thua** dài hạn.*

| Ô (Ngày · Miền) | Đuôi trúng `w` (sau `F-BT`) | Khóa (BT/ST) | `A_LIVE` = `B0` = `A_FIX` | `B1_D6_CAP40` | `B2_EQ_ELIG` = `B2_FIX` | `B3_CNT_S1` |
|---|---:|:---:|---|---|---|---|
| `2026-12-29 MN` | `26` | T / **F** | `81,10` (`0/0`) | `45,13` (`0/0`) | `81,10` (`0/0`) | `10,81` (`0/0`) |
| `2026-12-29 MT` | `28` | T / T | `24,18` (`0/1`) | `18,24` (`1/1`) | `24,18` (`0/1`) | `24,82` (`0/0`) |
| `2026-12-29 MB` | `24` | T / T | `83,10` (`0/0`) | `52,83` (`0/0`) | `83,33` (`0/0`) | `33,83` (`0/0`) |
| `2026-12-30 MN` | `43` | T / **F** | `75,45` (`1/2`) | `45,75` (`1/2`) | `75,45` (`1/2`) | `75,45` (`1/2`) |
| `2026-12-30 MT` | `31` | T / T | `76,38` (`1/1`) | `38,76` (`0/1`) | `76,82` (`1/1`) | `76,82` (`1/1`) |
| `2026-12-30 MB` | `23` | T / T | `44,91` (`1/1`) | `91,44` (`0/1`) | `44,91` (`1/1`) | `44,31` (`1/1`) |
| **Tổng `6` ô** | HG BT `1,75` · ST≥1 `2,9747` (khóa `4` ô: `1,8428`) | `6/6` · `4/6` | **BT `3/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `2/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `3/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `3/6`** · ST≥1 `3/6` (khóa **`2/4`**) |

*(Ghi chú `|U_t|`: `score_breakdown` = `58` số, TB `9,67`, HG BT `1,9250`; `U_10_full_eligible` = `61` số, TB `10,17`, HG BT `1,9341` — chênh `3` số `top2` của `combo-super`: `53, 37, 74`. `MN cutoff_vn=15:45:00`, `draw_vn=16:15:00` đủ `22/22` dòng.)*

---

## 1. Tóm tắt

Lượt `V11402` thực thi toàn bộ `# CHỈ THỊ TỔNG LỰC` trên `6` tuyến song song với `5` JSON bằng chứng sạch (`evidence/`) và Phản biện độc lập 2 lượt (Lượt 1 mù → Lượt 2 kiểm chéo: **`PASS_WITH_NOTES`**, `contradictions=[]`):
- **Tuyến 1 (Gốc ML & Dữ liệu):** phát hiện **`F-BT` là sai lệch định nghĩa nhãn mục tiêu** (*label-definition mismatch*, **không** phải rò rỉ nhãn tương lai) + trạng thái **train-serve skew** sống trên `vietnix` sau `28/12 22:49:56`; `1A` (`TOP_N_LUC_HOC=30` vs `40/50/80/100`) và `1B` (`MN(D)→MT(D)`) **chưa đủ căn cứ đổi production**.
- **Tuyến 2 (Gốc AI & Sidecar):** tự đo `VIF` riêng thước `3` AI lõi (`1,2976–1,4066`, tuân thủ `RM-21`); tách bạch `DIEM_AI_TU_DU_DOAN` khỏi `DIEM_TOTAL_REPLAY_THAY_1_VE_AI`; dựng & kiểm bản sao `provenance_sidecar_ung_vien.py` **`4/4 RM-15 PASS`**, nâng `DX-TRUY-NGUON-20261231 v1.1` (`NOT_DEPLOYED`).
- **Tuyến 3 (Ngọn `TOTAL` & Kế thừa):** hoàn tất **`20/20` phiếu `6` trường** (`3` thua `FINAL A` + `4` lệch điểm + `11` lệch cặp 0 điểm + `2` `RUNNER-LOG-01`) và bảng kế thừa **`22` mục** (`10 GIỮ_ĐANG_CHẠY`, `7 ĐANG_THỬ_BẢN_SAO`, `5 BỎ_KHÔNG_ÁP_DỤNG`).
- **Tuyến 4–5 (Cổng Retrain, Phiếu cài & Vận hành):** `03/01` giữ **`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`** (chờ `task-4825` `31/12 19:20 VN`); `lottery-scope15` `30/12 22:35` **`30/30` (`0` thiếu)**; **`F-PROMPT-C v1.1`** khớp trực tiếp `main.py` sống `vietnix` (`0` xung đột, rollback khớp); lập phiếu `FU-493-CORE` sau `03/01` và phương án `4` mục `FU-547` (hạn `2026-12-31`).
- **Tồn đọng giữ nguyên:** **`26/26` mã `Mục 7.A` (`0` đóng)**, **`5` mục quá hạn** (`FU-545`, `FU-496`, `FU-546`, `FU-493`, **`FU-551`** hạn gốc `2026-12-26`), `S-DASH eligible_to_install=false`.

## 2. Owner yêu cầu (nguyên văn)

- **`OWNER_SAID` (`2026-12-31 00:07:38 VN`):** *«Anh, em đã đối chiếu V11401 với JSON bằng chứng. Báo cáo lần này đã tìm được một nguyên nhân thật ở gốc và đã đưa một lỗi FINAL qua Shadow để thử bản sửa. Chưa có bằng chứng để thay phương pháp dự đoán của FINAL.»*
- **Lệnh chốt kèm khối `# CHỈ THỊ TỔNG LỰC`:** *«Thứ tự làm ngay: khóa lại cổng retrain theo biên nhận mới nhất → làm đối chứng GỐC Top‑30 và ngữ cảnh riêng → hoàn thiện phiếu cài F-PROMPT-C → trả báo cáo ngày có kết quả thật. Không chờ đủ 45 ô mới tìm nguyên nhân; cũng không lấy vài ô đầu để đổi FINAL.»*

## 3. Đào bới / phát hiện

### 3.1. `CODE_DID` — Tuyến 1 (Gốc ML, `1A`, `1B`, `F-BT` — RO `vietnix`, `48/48` parity live, `4/4` parity hàm dựng đặc trưng `0.0`)

- **`F-BT` — sai lệch định nghĩa nhãn mục tiêu (*label-definition mismatch*, KHÔNG phải rò rỉ tương lai) & train-serve skew:**
  - `meta_training_MN.csv` (`2026-03-02..2026-12-26`, `12.000` dòng, `43` Thứ Ba): **`211/740 (28,51%)`** nhãn dương Thứ Ba chỉ do *Bến Tre* (`1,758%` tổng CSV, `0` lệch DB thô).
  - `lstm_data_MN.npz` (`2025-08-14..2026-12-26`, `500` ngày, `71` Thứ Ba): **`791/2.928 (27,02%)`** nhãn `Y=1` chỉ do *Bến Tre* (`0` lệch DB thô).
  - **Train-serve skew đang sống trên `vietnix`:** `4` model MN được học lúc `2026-12-27 02:00–02:03` (có *Bến Tre*), nhưng từ `2026-12-28 22:49:56` hàm suy luận đã lọc *Bến Tre*; riêng `meta_data_collector._get_cross_region_momentum`, `lstm_data_builder.py`, `meta_learner.py`, `ml_models.py` chưa gọi `is_excluded_play_station`. Bản `web/backend/` máy dev cũ hơn `vietnix` (`RM-13`).
  - **Retrain cặp đôi trong RAM (`seed=42`, `<=2026-10-31`, chấm `60` ngày / `9` Thứ Ba bỏ *Bến Tre*):** `NO_BT_BOTH_FEAT_AND_LABEL` nâng `ST≥1` **`+10,0` đến `+11,7pp`** trên cả `3/3` model (`xgb 34→40`, `rf 38→44`, `meta 34→41`, từng model `|z|<2,0`); riêng `n=9` Thứ Ba chưa tăng đồng nhất (`rf 6→3/4`, `meta 4→4/5`, `xgb 6→5/6`). Minh họa `29/12 MN` (`n=1`, không suy rộng) và LSTM (`n=4` ngày) chỉ để kiểm cơ chế.
- **`1A` — `TOP_N_LUC_HOC=30` vs `40/50/80/100` (`optuna_tuned_params_used=False`, `180` ô `01/11–30/12`, `LSTM` tách riêng):**
  - Post-train `27–30/12` (`16` lượt): `321/489 (65,6%)` đuôi trúng bị cắt ngoài Top-30 (`29/12 MT '18'` hạng `stat_rank=90/100`).
  - Walk-forward **`train_and_score_matched`** (công bằng hơn `score_only`): kết quả **không đơn điệu** (`xgb`: `N30=69, N50=55, N100=65` BT; `ST≥1` `0` cặp đạt `|z_cặp|≥2,0` so với `N=30`). **Chưa có căn cứ đổi `TOP_N_LUC_HOC=30`.**
- **`1B` — Ngữ cảnh `MN(D)→MT(D)` (`include_same_day_cross=True` vs `False`, KHÔNG `CROSS_BOOST`, `n=60` MT, *inference-only skew*):**
  - **`xgboost` `TRUE_RAW`:** `ST≥1 31/60` vs `37/60` (**`-10,00pp, z=-2,187`**), `BT 24/60` vs `27/60` (`-5,00pp, z=-1,0`).
  - **`xgboost` `TRUE_EXCL_MN_BENTRE_TUE`:** co lại còn `ST≥1 35/60` vs `37/60` (**`-3,33pp, z=-1,0`**), `BT 26/60` vs `27/60` (`-1,67pp, z=-0,375`).
  - `RF/Meta` không nhất quán (`TRUE_NOBT`: `RF 0,00pp`, `Meta +3,33pp`). **Giữ tắt `V10766`.**

### 3.2. `DOC_SAID` — Tuyến 2 (AI, `VIF`, Pilot, Sidecar) · Tuyến 3 (`TOTAL`, `20/20` phiếu, Kế thừa) · Tuyến 4–5 (Cổng Retrain & Phiếu cài)

- **Tuyến 2 — `VIF` tự đo (`RM-21`) & tách `2` thước Pilot `REGIME_1` (`n=5` `Opus`, `gpt-oss` `PAUSED`):**
  - Kho lịch sử `531` ô cân bằng (`1.593` lượt, `181` ngày, bỏ `39` dòng *Bến Tre* T3): **`VIF` cụm ô `1,2976` / cụm ngày `1,4066`** (`top1_k1`), **`1,3170 / 1,3245`** (`actual_k`; bỏ MN T7 còn `1,2953–1,3794`).
  - **`DIEM_AI_TU_DU_DOAN` (`Opus`, `REGIME_1` `n=5`, `5/84` kế hoạch gốc, `5/82` `REGIME_1`, `5/41` `Opus`):** `P_FINAL_GOC` `2/5 BT` (`0/5` số phụ, HG `k=1 29,8%`), `P_C1` `1/5 BT` (`5/5` số phụ, `2/5 ST≥1`, HG `k=2 50,41%`).
  - **`DIEM_TOTAL_REPLAY_THAY_1_VE_AI`:** đều `3/5 BT`, `4/5 ST≥1`, **`0/5` đổi ở `top2w=0,75`**; ở độ nhạy **`top2w=0,87`**, **`30/12 MT` đổi `lo2` (`['76','38'] → ['76','82']`, `1/5` cặp đổi, điểm BT/ST không đổi)**.
  - **Sidecar `DX-TRUY-NGUON-20261231 v1.1`:** `4/4 RM-15 PASS` (redaction, fail-open, retention `90d/365d/500MB`, dedup khi sạch). *Giới hạn:* chưa test quyền POSIX `0700/0600` trên Linux và chưa test tích hợp `5` điểm móc trong `web/backend/`.
- **Tuyến 3 — Ngọn `TOTAL`, `20/20` phiếu `6` trường & `22` mục kế thừa (`CỬA_SỔ_CHỌN`, `PRJ-SELECTION-WINDOW-001`):**
  - `6` ô live (`36` phép so): `21` trùng cặp + **`11` lệch cặp 0 điểm** + **`4` lệch điểm** + **`3` ca thua `FINAL A` (`29/12`, `30/12` thắng `3/3`)** + **`2` phiếu `RUNNER-LOG-01`** (`29/12 MB '52'`, `30/12 MB '10'`, liên kết `v2`: `0/386` FP, `156/156` `PP-1` thật).
  - Trên `428` ô **`CỬA_SỔ_CHỌN`** (dùng `z_naive` chưa chỉnh VIF cụm ngày): `B3_CNT_S1` đạt **`BT 154/428 (+12, z_naive=+1,4973)`**, **`ST≥1 251/428 (+14, z_naive=+1,8922)`** (riêng `MB −4 BT`); `A_PLUS_CAP40` `149/428 BT (+7)`; `A_CAP40_FPC` `148/428 BT (+6)`; **`B2_FIX` tách `null` trong `selector_tradeoff_table`** (đã đo riêng trên `804` gói: `16` ca FPC, `BT 0/0/16`, `ST 0/2/14`).
  - Bảng kế thừa `Phúc/Hermes/FINAL` (`22` mục): **`10 GIỮ_ĐANG_CHẠY`**, **`7 ĐANG_THỬ_BẢN_SAO`**, **`5 BỎ_KHÔNG_ÁP_DỤNG`**.
- **Tuyến 4–5 — Cổng Retrain `03/01`, `lottery-scope15` & `F-PROMPT-C v1.1` (`NOT_DEPLOYED`):**
  - RO `vietnix` `2026-12-31T00:17:28+07:00`: **`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`** (`28/28` live `2da443c2…` lệch checkpoint `27/12` `87b9de72…`, chưa xác nhận người quyết phục hồi trước `05:00`, cờ hoãn `false`, dry-run `patch_fu493_pause_caller.diff` `rc=0`).
  - `lottery-scope15` `20261230T223500.json`: **`FINAL_ONLY=30, PAIRED=30, missing=0`**, `operational_pass=false`, `quality=INCONCLUSIVE`.
  - **`F-PROMPT-C v1.1`:** `git apply --check rc=0` trên **`main.py` sống `vietnix` (`8a9a9040d0f1bce4 → 169abe2393530dba`, `0` xung đột, `2` hunk offset `+130`)**, `py_compile=True`, `["20","20"]`/`["105","45"]`/sạch `0.0`/rollback `1` bước exact match. **Cảnh báo phụ thuộc thứ tự vá:** nếu đêm `31/12` áp `patch_fu493_pause_caller.diff` (nhánh `B`) trước, **bắt buộc** chạy lại `git apply --check` và cập nhật SHA pre/post cho `F-PROMPT-C` cũng như rebase `FU-493-CORE`.

## 4. Hướng xử lý và vì sao

1. **Không đổi công thức/đường sinh số `FINAL` từ kết quả `V11402`:** `1A` không đơn điệu, `1B` giảm khi `TRUE_RAW`, `n=6` live quá nhỏ (`RM-04`), `428` ô là cửa sổ chọn.
2. **Ưu tiên số 1 nếu Owner muốn cài đêm riêng:** `F-PROMPT-C v1.1` (sửa lỗi tính đúng cộng đúp `TOTAL`, `0` xung đột trên `vietnix main.py`, `0.0` lệch cặp sạch).
3. **Đồng bộ `F-BT` trước hoặc sau `03/01`:** vá `_get_cross_region_momentum` và retrain đồng bộ MN để khép `train-serve skew` (tách phiếu riêng, chờ `task-4825` `31/12 19:20`).
4. **Giữ tách riêng `FU-493-CORE` (sau `03/01`, rebase bắt buộc), `FU-547` (`(d)→(c)→(b)→(a)`, hạn `2026-12-31`), `DX-TRUY-NGUON v1.1` (chờ test POSIX & `5` điểm móc).**

## 5. Đã làm gì

- Chạy `6` tuyến song song (`5` subagent, `4` script `.py` không chứa chuỗi cấm, `0` sửa `web/`, `0` chạm `4` tệp khóa `B-WAVE1`/`live_b/`).
- Dựng & `RM-15` copy-test `provenance_sidecar_ung_vien.py` (`4/4 PASS`).
- Cập nhật `2` phiếu lên `v1.1` (`F-PROMPT-C v1.1`, `DX-TRUY-NGUON v1.1`) và soạn `2` phiếu mới (`FU-493-CORE` sau `03/01`, `FU-547` tách `4` mục).
- Lưu `5` JSON bằng chứng sạch (`evidence/`, `0` `.py`) và đính trỏ `## 38` trong `REPORT_V11400.md`.
- Nâng `V11402` đủ `4` mặt (`§63`, `governance_seq → 714`), cập nhật `Mục 7.A` (`26/26`, `0` đóng) & ghi nguyên văn lời Owner vào `SO_TUONG_TAC_OWNER.md`.

## 6. Cổng kiểm

- **Phản biện độc lập 2 lượt:** **`PASS_WITH_NOTES`**, `contradictions=[]`, `security_hygiene_check.clean=True` (`0/8` tệp).
- **Bảo toàn dữ liệu & khóa:** `4/4` SHA khóa `B-WAVE1` khớp, `web/` sạch, `0` push kho mã, `0` `.py` chứa `shadow`.
- **Cổng kho trước commit:** `kiem_chong_roi_viec.py --kiem` & `--doi-soat`, `_v11062_nang_version.py --kiem`, `_v11027_so_muc_quan_tri.py`, `_v10921_report_gate.py` (toàn dải & `V11402`), `cong_git_commit.py`.

## 7. Vướng vấp

- Manifest local `latest_manifest.json` cũ **`~173` giờ** (`RM-01`) — đã đọc `vietnix` RO thay thế.
- `3` tệp `web/backend/` máy dev (`statistical_analyzer.py`, `meta_data_collector.py`, `station_identity.py`) cũ hơn `vietnix` sau bản vá `F-BT` `28/12 22:49`.
- `S-DASH` chưa đủ điều kiện trình lịch/cài (`eligible_to_install=false` do `day_goi_s_dash_sau_xo.py` còn trỏ `v2.2`).
- `DX-TRUY-NGUON v1.1` chưa test POSIX `0700/0600` & chưa tích hợp `5` điểm móc `web/backend/`.

## 8. Gỡ về

- `V11402` không sửa `web/`, không ghi `vietnix`/`srv2277540`, không sửa `4` tệp khóa. Mọi phiếu cài (`F-PROMPT-C v1.1`, `FU-493-CORE`, `FU-547`, `DX-TRUY-NGUON v1.1`) đều ở tầng **`NOT_DEPLOYED`** và có quy trình quay lui `1` bước kiểm SHA trước/sau.

## 9. Theo dõi tiếp (`26/26` mã `Mục 7.A`, `0` đóng + `FU-551` tường minh)

- **`FINAL` (`15` mã):** `F-KEY` (`D+7=02/01`), `F-493` (**`QUÁ_HẠN 2026-12-19`**, `PROVEN_ON_POSIX`, có phiếu sau `03/01`), `F-539a` (`D+3=31/12`, `D+7=04/01`), `F-539b`, `F-539c`, `F-BT` (`D+3=01/01`, `D+7=05/01`, còn `train-serve skew` MN), `F-LOCK-MN` (`31/12`; `02/01 & 09/01` nghỉ theo `V10781 E5`), `F-PROMPT` (`F-PROMPT-C v1.1` chờ khung đêm riêng; `Pilot v2.1b` `5/82`), `F-ML` (`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`, `task-4825` `31/12 19:20`), `F-TOTAL` (`6/45`, `20/20` phiếu, `22` mục kế thừa), `F-545` (**`QUÁ_HẠN 2026-12-23`**, chờ phiên thật `4` bước), `F-546/547` (`FU-546` chờ duyệt đêm riêng; `FU-547` **`2026-12-31`** đã lập phương án tách `4` mục), `F-496` (**`QUÁ_HẠN 2026-12-24 / 2026-12-28`**), `F-GON` (sau `08/01/2027`), `F-QT` (**`FU-551` `QUÁ_HẠN 2026-12-26`** — chờ quyền push kho mã riêng sau `7ea8315` + quyền đăng `12` báo cáo cũ & `FU-550`; `QD-056 D2` & `H0018/H0020/H0021` **`QUÁ_HẠN 2026-12-29`**; `DX-TRUY-NGUON v1.1`).
- **`SHADOW` (`11` mã):** `S-HT` (`<=12/01/2027`), `S-KEY`, `S-PROMPT`, `S-ML`, `S-LIVE`, `S-DEV` (`31/12 15:18..19:20`), `S-TOTALVAR`, `S-DASH` (`eligible_to_install=false`), `S-HIST` (`<=12/01/2027`), `S-EVAL1` (`12–14/01/2027`), `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm chéo `REPORT_V11402.md` cùng `5` JSON bằng chứng trong `evidence/` (đặc biệt `F-BT` label-definition mismatch vs train-serve skew, `1B` song song `TRUE_RAW`/`TRUE_EXCL_MN_BENTRE_TUE`, `1A` `optuna=False`, `F-PROMPT-C v1.1` khớp live `vietnix` kèm cảnh báo thứ tự vá sau `patch_fu493_pause_caller.diff`, và `PASS_WITH_NOTES` của Tuyến 6), xác nhận giữ nguyên `26/26` mã (`0` đóng) và `FU-551` tường minh.
