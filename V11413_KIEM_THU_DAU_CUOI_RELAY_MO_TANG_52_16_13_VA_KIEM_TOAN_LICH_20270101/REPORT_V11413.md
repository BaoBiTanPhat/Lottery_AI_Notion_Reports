# V11413 (`QD-111`) — Kiểm thử đầu-cuối `relay 1.3.1`, mổ tầng `52 / 16 / 13` của `Hermes v3.1`, kiểm toán lịch trùng & chuẩn hóa `gpt-oss-120b`

> **Thời điểm:** `2027-01-01 17:07 VN` · **Chi phí API mới:** **`\$0,00`** · **Biên giới:** `Vietnix Final A` bất biến (`0` sửa `web/`, `0` ghi DB) · `srv2277540` bất biến (`/var/lib/final-shadow-v3/`: `gen_out=1`, `score_out=1`, `28/28` ML artifact SHA `d1881cb3bd2da431`, `0` lịch lặp, `0` mở `MT/MB`) · `0` tự `kill` lịch cũ khi chưa có lệnh duyệt · `0` `git push` kho mã nội bộ.
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

---

## 1. Tóm tắt — Hoàn tất trọn `4` việc theo đúng thứ tự

| # | Việc | Kết quả xác minh | Bằng chứng JSON |
|---|---|---|---|
| **1** | **Kiểm thử đầu-cuối `relay 1.3.1 → SSH → shadowv2-scorer → write_once → export-3-receipts → dashboard`** trên `/var/tmp` cô lập (`srv2277540`) | **`5/5 PASS`** (`all_pass=true`, `sandbox_exists_after=false`, `live_store_unchanged=true`, **`score_sha256` khớp từng byte `761b0041...c91c7d`**; `E2E_5` xác nhận bắt được ngay `SyntaxError` từ xa mà mock cũ từng bỏ lọt). **Kèm đề xuất `1` kỳ `MN` `ONE-SHOT` (chọn `02/01` hay `03/01`, chưa đặt lịch)** | [ket_qua_kiem_thu_dau_cuoi_relay_v31_1_3_1_20270101.json](evidence/ket_qua_kiem_thu_dau_cuoi_relay_v31_1_3_1_20270101.json) |
| **2** | **Mổ bảng `52 / 16 / 13 / 35` của riêng `Hermes v3.1` (`MN 01/01`)** qua từng tầng (`Top-30 → 4 ML → 3 vé dẫn xuất → 9 AI + Opus P_C2 → TOTAL + 4 biến thể`) | **`16` ĐÃ được sinh trong `Top-30` (`#1` `lightgbm_meta`, `#2` `random_forest`, `#3` `xgboost`, `#2` `smart-ml`, `#1` `deepseek-v4-pro`, `#2` `opus_pc2`)**, nhưng rơi xuống **`#4` (`1,75`)** ở `TOTAL` vì **`0/4` AI `core_4` bầu `16`** (`4/4` cùng bầu `52` → `5,25`). Không suy từ lỗi `B0` thiếu `V10640` của `B-WAVE1` | [bang_52_16_13_hermes_mn_0101_qua_cac_tang_20270101.json](evidence/bang_52_16_13_hermes_mn_0101_qua_cac_tang_20270101.json) |
| **3** | **Kiểm toán đối chiếu lịch cũ/mới (`0` chạy kép, `0` trừ tiền API kép) & lập danh sách tắt có kiểm soát** | **`0` chạy kép / `0` trừ phí kép** (`b_wave1_all_eq_1=true`, `pilot_all_eq_1=true`, `hermes_seal_freeze_all_eq_1=true`; `score:MN` có `2` dòng log vì `16:48 rc=1` `0` gọi API + `16:51 rc=0`). Trình **`12` lịch cũ cần tắt** vs **`7` lịch phải giữ** (chưa `kill`) | [kiem_toan_lich_trung_va_danh_sach_don_20270101.json](evidence/kiem_toan_lich_trung_va_danh_sach_don_20270101.json) |
| **4** | **Chuẩn hóa lỗi `gpt-oss-120b` (`MALFORMED_NO_JSON`) & thử parser trong sandbox** (`\$0,00` API) | Đổi cách ghi thành **`10` lượt gọi API, `9` đầu ra hợp lệ, `1` lỗi định dạng (`gpt-oss-120b` benchmark `MALFORMED_NO_JSON`)**; `completion_tokens=684` trên `max_tokens=4096` (`\$0,000406`, **không phải cắt trần `4096`**). Sandbox parser **`5/5 PASS`** (`0` đổi model lõi/prompt/`TOTAL`) | [ket_qua_sandbox_gpt_oss_120b_malformed_20270101.json](evidence/ket_qua_sandbox_gpt_oss_120b_malformed_20270101.json) |

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2027-01-01 16:59:51+07:00` (ghi nguyên văn tại `docs/SO_TUONG_TAC_OWNER.md`):**
  > *«Bốn việc nên xử lý tiếp, theo thứ tự: 1. Chặn tái diễn lỗi chấm trước khi bật lịch lặp. ... Bổ sung kiểm thử đầu-cuối qua đúng đường relay → lệnh từ xa → scorer → dashboard, trên dữ liệu đã chấm hoặc bản sao. ... đề xuất thêm một kỳ MN chạy một lần ... chưa mở MT/MB, chưa bật lịch lặp. 2. Tách lỗi B-WAVE1 khỏi câu hỏi vì sao Hermes chọn 52. ... yêu cầu bảng 52 / 16 / 13 qua từng tầng ML, AI và TOTAL ... 3. Dọn lịch cũ có kiểm soát. ... trình danh sách lịch cũ cần tắt và lịch phải giữ. ... 4. Ghi đúng lỗi AI và đưa vào sandbox. `gpt-oss-120b` ở nhóm benchmark trả `MALFORMED_NO_JSON` ... không viết "10/10 model đạt". ... Việc cần anh quyết gấp vẫn là phương án bảo vệ Final A trước retrain Vietnix lúc 02:00 ngày 03/01. Phiếu v2.1 chưa triển khai. ... Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.»*

---

## 3. Đào bới / phát hiện & Ba lớp nguồn `§62` (`A60`)

- **`OWNER_SAID`:** chỉ thị `16:59:51+07:00` (mục 2).
- **`CODE_DID`:** chạy `4` script kiểm thử/truy vết/kiểm toán (`\$0,00` API, `0` ghi `/var/lib/final-shadow-v3/`, `0` chạm `vietnix`, `0` `kill` lịch, `0` đổi model/prompt/`TOTAL`, `0` `git push` kho mã nội bộ).
- **`DOC_SAID`:** cập nhật `Mục 7.A` (`26/26`, `0` đóng non; sửa chuẩn câu chữ `10` lượt gọi / `9` hợp lệ / `1` lỗi định dạng), nâng `4` mặt `V11413` (`§63`), đẩy báo cáo công khai kèm `4` tệp `evidence/` sạch.
- **Lưu ý quan trọng khi chọn ngày chạy thêm `1` kỳ `MN` `ONE-SHOT`:** ngày **Thứ Bảy `02/01/2027`**, theo chính sách **`V10781 E5` (`F-LOCK-MN`)**, `vietnix` **không tạo `money_board_daily_lock` cho `MN`**, nên nếu chạy `MN 02/01` sẽ kiểm được tự động `3` bước (`0` vá giữa chừng) nhưng **`BT` chỉ ở mức `THAM_DO_TRUOC_XO` (`DAILY_LOCK_MISSING`)**. Nếu chạy **Chủ Nhật `03/01/2027`**, `MN` có khóa `15:43:01` nên đạt cả tự động hóa `3` bước lẫn mẫu **`BT` chính thức (`CHUNG_CU_TAI_CUTOFF`)**.

---

## 4. Hướng xử lý và vì sao

- **Không mock đường SSH/scorer khi kiểm lỗi cú pháp từ xa:** chạy thật qua `relay_hermes_v31/1.3.1 → SSH → su shadowv2-scorer → write_once_json_strict → cmd_export_3_receipts → build_dashboard_payload` trên `/var/tmp` cô lập, kèm kiểm tra âm tính `E2E_5` giả lập `SyntaxError` để chứng minh cổng bắt được lỗi thật (`RM-15`).
- **Tách bạch hoàn toàn `Hermes v3.1` với `B-WAVE1`:** kiểm tra trên chính dữ liệu biên nhận & `4` ML thật của Hermes thay vì suy diễn từ lỗi `B0` thiếu `V10640` ở luồng Windows.
- **Không tự `kill` lịch hay tự đặt lịch mới** trước khi anh Tân duyệt danh sách.

---

## 5. Đã làm gì — Chi tiết `4` việc

### 5.1. Việc 1 — Kiểm thử đầu-cuối `5/5 PASS` trên `/var/tmp` `srv2277540`
- `E2E_1_COLD_SCORE`: `score_rc=0`, `OK_SCORE`, `score_sha256=761b00418ccfc1f0d70e48e7bf77a950d3f6f682f7bf3021d2469fb02dc91c7d` (**trùng khớp từng byte** biên nhận live), `BT` `A=1 / Hermes=0`, `ST`: `KHONG_TINH_DO_THIEU_KHOA_2_SO_TRUOC_CUTOFF`.
- `E2E_2_IDEMPOTENT_RESCORE`: `exit_code=0`, `reused_existing_score=true`, `sha256_unchanged=true`.
- `E2E_3_EXPORT_AND_DASHBOARD`: `export_rc=0`, `all_3_steps_present=true`, `scored_live_cells=1`, `BT` (`1/1 · số 16` vs `0/1 · số 52`), `ST≥1` (`Không đủ điều kiện (không tính thua)`), chi phí `\$0,084745`.
- `E2E_4_NEGATIVE_CHO_KET_QUA`: bỏ đài `Trà Vinh` → `score_rc=30`, `CHO_KET_QUA`, `score_file_exists=false`; dashboard lúc `16:50` hiện `state="Chờ chấm"` và lúc `16:56` hiện `state="Thiếu bằng chứng"` (`0` hiện `0`/`Thua`).
- `E2E_5_NEGATIVE_REMOTE_SCORER_ERROR`: giả lập `if True: x = 1; for y in [1]: pass` qua `shadowv2-scorer` từ xa → `remote_score_rc=1`, `relay_exit_code=1`, `SCORE_RC_1`.
- Thư mục tạm `/var/tmp/e2e_relay_v31_20270101_170553` đã xóa sạch (`sandbox_exists_after=false`), `/var/lib/final-shadow-v3/` giữ nguyên `100%` (`gen_out=1`, `score_out=1`, `benchmarks=1`, `results=2`, `28/28` ML artifact SHA `d1881cb3bd2da431`).

### 5.2. Việc 2 — Bảng `52 / 16 / 13 / 35` của riêng `Hermes v3.1` (`MN 01/01`)

| Số | Kết quả MN | `Top-30` ML | `lightgbm_meta` | `xgboost` | `random_forest` | `lstm` | `smart-ml` | AI `core_4` (có bầu điểm) | AI `benchmark_5` (0 bầu điểm) | `Opus P_C2` | Hạng `TOTAL` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **`52`** | TRƯỢT | Có | `#2` (`0,7038`) | `#2` (`0,7147`) | Top5 `#4` (`0,5256`) | ngoài Top5 | không | **`4/4`** (`opus #1, gemini #2, gpt-5-mini #1, kimi #1`) | `4/5` (`#2`) | `#1` | **`#1` (`5,25`)** |
| **`16`** | **TRÚNG** | **Có** | **`#1` (`0,7241`)** | Top5 `#3` (`0,6478`) | **`#2` (`0,5383`)** | ngoài Top5 | **`#2`** | **`0/4`** | `deepseek-v4-pro (#1)` | **`#2`** | **`#4` (`1,75`)** |
| **`13`** | **TRÚNG** | **Có** | ngoài Top5 | **`#1` (`0,7148`)** | **`#1` (`0,5544`)** | **`#2` (`0,5164`)** | **`#1`** | **`0/4`** | `0/5` | không | **`#2` (`2,75`)** |
| **`35`** | Trượt | Có | ngoài Top5 | Top5 `#4` (`0,6209`) | Top5 `#3` (`0,5345`) | ngoài Top5 | không | **`3/4`** (`opus #2, gemini #1, kimi #2`) | `3/5` (`#1`) | không | **`#3` (`2,50`)** |

- Cả `4` biến thể phụ (`CAND_CAP50_FULL`, `CAND_CAP50_SLOT2`, `CAND_PHUC_2FAM`, `SIDE_SLOT2_CAP40`) cũng đều ra `["52","13"]` (`cap50_triggered=false`, `cap40_triggered=false`, `has_2fam_candidate=false`).

### 5.3. Việc 3 — Đối chiếu `0` chạy kép & danh sách lịch cũ cần tắt vs lịch giữ
- **Chứng minh `0` chạy kép ngày `01/01`:** `B-WAVE1` (`auto-seal:MN=1`, `auto-score:MN=1`, `auto-seal:MT=1`, `3` biên nhận); `Pilot v2.1b` (`extract-and-seal:MN=1`, `extract-and-seal:MT=1`, `2` biên nhận, lũy kế `\$2,979928 / \$22,50`); `Hermes v3.1` (`seal:MN=1`, `freeze:MN=1`, `events_count=20`, ngày `01/01` `\$0,084745`, đợt `\$0,167217 / \$15,00`; `score:MN=2` dòng log vì `16:48 rc=1` `SyntaxError` `0` gọi API + `16:51 rc=0`).
- **Nhóm A — `12` lịch cũ trình duyệt TẮT (chưa `kill`):** `7` daemon cũ trùng `1-1` (`task-4496..4499` trùng `7253..7256`; `task-4690..4692` trùng `7257..7259`) + `5` lịch ngày `30/12` thiếu `MaxIterations` (`task-5768, 5769, 5899, 5900, 5901`, kỳ kế `2027-12-30`).
- **Nhóm B — `7` lịch phải GIỮ:** `task-7253..7256` (`B-WAVE1` tới `12/01`) và `task-7257..7259` (`Pilot v2.1b` tới `11/01`).
- *(Nhóm C — `3` lịch `ONE-SHOT` `Hermes v3.1` `task-7251/7352/7471` đã `DONE_MAX_ITER_1`; trên VPS Hermes vẫn `0` lịch lặp.)*

### 5.4. Việc 4 — Chuẩn hóa `gpt-oss-120b` (`MALFORMED_NO_JSON`)
- **Nhãn chuẩn:** **`10` lượt gọi API, `9` đầu ra hợp lệ, `1` lỗi định dạng (`gpt-oss-120b` benchmark `MALFORMED_NO_JSON`)** (`core_4=4/4 · opus_pc2=1/1 · benchmark_5=4/5`).
- **`gpt-oss-120b` (`provider=Google`, `http_status=200`, `2277,9ms`, `prompt_tokens=1583`, `completion_tokens=684`, `cost=\$0,000406`):** content không rỗng nhưng thiếu `{...}` JSON đầy đủ; không phải chạm trần `max_tokens=4096`. Nguyên văn không lưu trong biên nhận (chỉ lưu `raw_sha256=a3ebf6c1...`) nên chưa kết luận giữa prose không JSON vs JSON cụt. Đã thử `5/5 PASS` parser trong sandbox (`\$0,00` API), đề xuất thử `response_format: json_object` hoặc lưu snippet redacted riêng trong sandbox sau.

---

## 6. Cổng kiểm

- `kiem_thu_dau_cuoi_relay_v31_1_3_1_sandbox_hermes.py`: **`5/5 PASS`** (`all_pass=true`, `live_store_unchanged=true`, `sandbox_exists_after=false`).
- `mo_bang_52_16_13_hermes_mn_0101_qua_cac_tang.py`: `rc=0`.
- `kiem_toan_lich_trung_va_danh_sach_don_20270101.py`: `rc=0` (`0` chạy kép).
- `phan_tich_va_thu_sandbox_gpt_oss_120b_malformed_20270101.py`: **`5/5 PASS`**, `rc=0`.
- Quét bảo mật toàn thư mục `V11413_...`: `0` IPv4, `0` `sk-or-`, `0` mật khẩu/scrypt, `0` `user@host`, `0` số `MT`/`MB` ngày `01/01`.
- Cổng quản trị: `kiem_chong_roi_viec.py --kiem` (`26/26`, `0` đóng non), `_v11062_nang_version.py --kiem`, `_v10921_report_gate.py` toàn dải (`14/14` `V11400..V11413` đạt `9/9`, chỉ còn `12` bản cũ `FU-551`) và `_v10921_report_gate.py V11413`.

---

## 7. Vướng vấp

- Ở lần chạy đầu của script kiểm thử đầu-cuối, hàm helper `_run_remote_dashboard` gặp lỗi thoát ký tự `\\n` trong chuỗi lồng → chuyển sang `base64` sạch sẽ.
- Ca `E2E_4` lần đầu kiểm nhầm khóa `statuses.scored.label` (tiêu đề thẻ tĩnh `"Đã chấm"`) thay vì `statuses.scored.state` (giá trị động `"Chờ chấm"` / `"Thiếu bằng chứng"`) → sửa đúng khóa `state` và xác nhận `5/5 PASS`.
- Biên nhận `gpt-oss-120b` chỉ lưu `raw_sha256` (không lưu văn bản thô) nên chỉ xác định được loại lỗi định dạng ở mức metadata.

---

## 8. Gỡ về

- Không thay đổi bất kỳ tệp runtime, model, prompt, `TOTAL`, lịch chạy hay DB nào trên cả `vietnix` lẫn `srv2277540`. Thư mục tạm `/var/tmp/e2e_relay_v31_20270101_170553` đã xóa sạch ngay sau khi chạy xong.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

- **`FINAL` (`15` mã):** `F-KEY` (`D+7=02/01`) · `F-493` (`QUÁ_HẠN 19/12`, `v2.1 NOT_DEPLOYED`) · `F-539a` (`D+7=04/01`) · `F-539b` (`ĐÃ_PHÁT_HIỆN`) · `F-539c` (`ĐÃ_PHÁT_HIỆN`) · `F-BT` (`D+3=01/01`, `D+7=05/01`) · `F-LOCK-MN` (`CO_CHU_DICH_V10781_E5`, `02/01 & 09/01` nghỉ khóa) · `F-PROMPT` (`V2_1B_OPUS` `MN/MT 01/01 COMPLETE`; `gpt-oss-120b` benchmark `MALFORMED_NO_JSON` sandbox `5/5`; lô `\$3` `0/81`) · `F-ML` (`v2.1 NOT_DEPLOYED`; `ML_CAND_0301` `4/4` tự kiểm khung chờ `6/6` kỳ `01–02/01`) · `F-TOTAL` (`B-WAVE1 9/45` + `1` cách ly `MN 01/01` `V10640`; `MT 01/01` khóa `KHOP_100_A_LIVE`; `CAP50 OFF`, `PP-1 V4 HOLD`, `MT` tắt) · `F-545` (`QUÁ_HẠN 24/12`) · `F-546/547` (`QUÁ_HẠN 26/12 & 31/12`) · `F-496` (`QUÁ_HẠN 24/12 & 28/12`) · `F-GON` (`0` xóa) · `F-QT` (`V11413` đã push; `14/14` `V11400..V11413` đạt; **`FU-551` `QUÁ_HẠN 26/12`** `12` bản cũ thiếu; `FU-550` `QUÁ_HẠN 31/12`; **`FU-501`** G6 `01/01 20:30/20:40`, hạn `02/01`).
- **`SHADOW` (`11` mã):** `S-HT` (`ĐÃ_TRIỂN_KHAI_V3_1`, **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**) · `S-KEY` (`10` lượt gọi API, `9/10` hợp lệ, `\$0,084745`, `0` lộ khóa) · `S-PROMPT` (`LƯU_TRỮ_V2_2`) · `S-ML` (`4/4` ML artifact thật live; `16` ở `#1` `lightgbm_meta`, `#2` `RF`, `#3` `XGB`) · `S-LIVE` (`D0=01/01` đạt `3/3` sau vá `relay 1.3.1`, E2E **`5/5 PASS`**, chờ Owner chọn `02/01` hay `03/01` cho `1` kỳ `MN` `ONE-SHOT`) · `S-DEV` (`0` chạy kép; trình **`12` lịch cũ cần tắt** vs **`7` lịch giữ**, chưa `kill`) · `S-TOTALVAR` (`CAP50 OFF`) · `S-DASH` (`D0=01/01` `1-1`, `D+7=08/01`; Vietnix `v1.3 NOT_DEPLOYED`) · `S-HIST` (`TÁCH_2_GÓI`) · `S-EVAL1` (`Hermes v3.1` `1` ô live `MN 01/01`; `B-WAVE1 9/45` + `1` cách ly; `Pilot \$2,979928`; lô `\$3` `0/81`) · `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm độc lập `4` hiện vật JSON sạch trong `evidence/` (`E2E 5/5` khớp byte `score_sha256`, bảng mổ `52/16/13/35` cho thấy `16` đứng `#1` `lightgbm_meta` nhưng `0/4` AI `core_4`, đối chiếu `0` chạy kép + `12` lịch cũ vs `7` giữ, chuẩn hóa `10` lượt gọi / `9` hợp lệ cho `gpt-oss-120b`), xác nhận `26/26` mã (`0` đóng).
