# REPORT V11417 — Khóa cứng trần `$0,45` nguyên tử (`inflight` + `retry` + đa miền), đối soát `QD-112` `20:20 VN` & `RO` admin `train_ml_models`, cổng pre-cutoff `SLOT2_CNT_S1` & bộ tách đơn biến / truy `4` câu (`2027-01-01`)

> **Phiên bản:** `V11417` · **Quyết định:** `QD-112` · **Chi phí API trả phí mới:** **`$0,00`**
> **Cảnh báo `7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 · FU-550 · FU-547`.
> **Nhắc hạn VPS:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## 1. Tóm tắt

- **Đã đóng dứt điểm 2 điều kiện trước giờ chạy mà rà soát `V11416` nêu ra (`0` cần anh Tân duyệt thêm trước `03/01`):**
  1. **Trần ngày `$0,45` khóa cứng nguyên tử ngay trong lõi `AtomicBudgetLedger.reserve()` (`[vps-shadow-hermes]`):** nâng cấp `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` → `hermes_v31/1.1.0_daycap` (`sha16_lf=de9f62823f0c147a`, đồng bộ `local==VM`) và `van_hanh_hermes_v31_mot_o_live.py` → `relay_hermes_v31/1.4.1` (`sha16_lf=3a751715338c77d1`). Tính cả `inflight`, `retry`, đa tiến trình nhiều miền, ưu tiên `core_4` trước `benchmark_5`, chặn đầu ô nếu `< core_4`. Thử chặn `RM-15` đạt **`8/8 PASS`** (`local 7/7`, `vm 7/7`, `case_8 pre_live==post_live`: `39` tệp, `95852975e0911fe5`, `spent_wave=0.167217`, `inflight=0`, `$0,00` API thật).
  2. **Đối soát giờ cài `20:20 VN` trong `QD-112` & kiểm `RO` đường admin đã xác thực `POST /api/ml-models/train` (`[vps-final]`):** ghi rõ căn cứ đổi khung `22:48–23:27 VN → 20:20:09–20:20:37 VN` (`0` cài lại `v2.1`); kiểm `RO` mô phỏng qua `require_admin(request)` trên đúng AST `train_ml_models` live (`MainPID=1392049`, `main.py` `f127fd443e29f968`, cờ `0644`) → trả `{"status":"paused","reason":"PAUSED_BY_OWNER_HOLD"}`, **`0` tác vụ nền** được xếp hàng, `is_training=False`, `28` model (`675925912cc189ac`/`6f117875c374e892`) và `training_history failed_count=84` nguyên vẹn.
- **Gia cố `SLOT2_CNT_S1` & dựng sẵn bộ tách đơn biến / truy `4` câu (`$0,00` API):**
  - `do_tien_slot2_cnt_s1_mt_mb.py` (`schema=sidecar_slot2_cnt_s1/1.1`) bắt buộc `seal_sha256` + `pre_cutoff_proven` (`sealed_before_cutoff`, `sealed_before_draw`, `results_table_empty`, `sealed_at_vn < cutoff_vn`) cho mọi ô `FORWARD_REGISTERED` (`date >= 2027-01-02`); `--self-test 4/4 PASS`; trên `live_b/` hiện `FORWARD=0`, `RETRO=12` (`MT+MB 8/8 ST: 5→5, +1/−1/0`).
  - `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py --date 2027-01-01` tổng hợp `Trước → Sau` `3` lỗi bản sao (`B0 nv_v 11/12`, `V2 LIMIT 7/7→0/7`, `Pilot 21/21→4/4 RM-15`), tách đơn biến `14` nhánh `HIST_435` (`Phúc` vs `Hermes` trước khi ghép) và xuất báo cáo `4` câu sẵn sàng chạy ngay sau `18:49 VN` ngày `03/01`.
- **Chép `2` bản đọc `G6` `01/01`:** đã lấy `g6_tong_ket_thang_20270101.txt` & `kiem_nguon_nam_20270101.txt` chỉ đọc về kho → đóng cảnh báo mục `[7]` đầu phiên.
- **Giữ nguyên toàn bộ `9` lịch `ONE-SHOT` `Hermes v3.1` ngày `2027-01-03`** (`task-8567,8533,8568,8535,8536,8569,8538,8539,8540`, `0` lặp) + `task-8520` (`03/01 02:20`) + `task-8521` (`04/01 06:40`).

## 2. Owner yêu cầu gì (nguyên văn)

Xem nguyên văn đầy đủ (`6.358` ký tự, mốc `2027-01-01 21:15:29 +07:00`) trong `CONVERSATION_CONTEXT_V11417_20270101.md` và `docs/SO_TUONG_TAC_OWNER.md`. Tóm tắt trọng tâm:
- Thực thi ngay không mở thêm vòng kế hoạch hay xin duyệt lại cho `QD-112`: chứng minh trần `$0,45` tính cả khoản dự phòng & retry trước mỗi lần gọi trả phí; đối soát giờ cài `20:20 VN` trong `QD-112` (không cài lại `v2.1`); kiểm `RO` đường admin `train_ml_models`; gia cố bằng chứng trước cutoff cho `SLOT2_CNT_S1`; chạy song song kiểm `Trước → Sau` `3` lỗi bản sao, tách đơn biến `Phúc` vs `Hermes` và dựng bộ báo cáo `4` câu (`$0,00` API).

## 3. Đào bới / phát hiện

1. **Nguyên nhân trần `$0,45` chưa nằm trong lõi VM (`V11416`):** `AtomicBudgetLedger.reserve()` đã khóa `fcntl.flock(LOCK_EX)` và kiểm `spent_day + inflight_day + reserve_usd <= daily_cap` trước mọi lượt đầu & retry, nhưng đọc `state.get("daily_cap_usd", 1.50)` nên không nhận ngưỡng ngày `$0,45` từ relay; `run_parallel_9_models_v31` cũng chưa bảo đảm `core_4` giữ chỗ trước `benchmark_5`.
2. **Đường admin `POST /api/ml-models/train` trên `[vps-final]`:** `require_admin(request)` đứng trước kiểm tra `.retrain_pause_owner_hold`, và kiểm tra cờ đứng trước cả `is_training()` lẫn `background_tasks.add_task`.
3. **Bằng chứng `SLOT2_CNT_S1` khi kiểm thử hồi quy:** khi chạy lại script kiểm thử cũ `V11416`, các tệp seal giả lập thiếu `sealed_at_vn`/`cutoff_vn`/`results_table_empty` đều bị cổng `v1.1` mới chặn sạch về `n_cells=0` (`MISSING_PRE_CUTOFF_SEAL_PROOF`).
4. **Tách đơn biến `14` nhánh `HIST_435` (`bang_do_thong_nhat_v11415.csv`, đối chứng `Final A`):**
   - `A+H1_EQ_VOTE` (`HERMES_DON_BIEN`): BT `153→160 (+7)`, `MT+MB` đủ khóa ST `n=111: 60→62 (+2)`.
   - `A+H2_CAP40_PURE` (`HERMES_DON_BIEN`): BT `153→159 (+6)`, `MT+MB` đủ khóa ST `60→61 (+1)`.
   - `SLOT2_CAP50` (`HERMES_DON_BIEN`): BT `153→153 (0)`, `MT+MB` đủ khóa ST `60→62 (+2/−0/+2)`.
   - `SLOT2_CNT_S1` (`NGUON_PHUC_DON_BIEN`): BT `153→153 (0)`, `MT+MB` đủ khóa ST `60→69 (+15/−6/+9)` — nhưng ở live hồi cứu `8` ô `MT+MB` vẫn là `5→5 (+1/−1/0)`.
   - `A+P1_FPC_2SO` (`0`), `A+P2_W120_DOW_TOP2` (`0`), `A+P3_ANTI_REPEAT_2LOSS` (`BT −1`), `A+P4_CUNG_DAI_90_SLOT2` (`ST −1`), `SLOT2_EXP3_MULTI_ML` (`ST −1`).
   - Lưu ý `RM-04`: `n` live còn nhỏ (`11` ô `B-WAVE1` hợp lệ + `1` cách ly `MN 01/01`, `1` ô `Hermes v3.1` live `MN 01/01`) → **chưa được phép kết luận thắng/thua live**.
5. **Lý do chênh `sha16` `6` bảng khóa giữa 2 biên nhận `RO` (Blind Critic phát hiện):** `count`, `max_id`, `models_files28_sha16` (`675925912cc189ac`), `models_bin18_sha16` (`6f117875c374e892`) và `training_history_failed_count=84` đều **khớp 100%** với `bien_nhan_cai_phieu_v2_1_qd112_20270101.json`; riêng `sha16` khác do 2 script serialize dòng khác định dạng (`RM-02`/`RM-11` — không dùng băm khác chuẩn để so trực tiếp).

## 4. Hướng xử lý và vì sao chọn

- Đưa `daily_cap_override_usd` thẳng vào lõi `AtomicBudgetLedger._effective_daily_cap()` (lấy `min(persisted, by_day, override)`) thay vì nâng hay sửa số `daily_cap_usd` trong `budget_ledger.json` live — nhờ đó **0 ghi `/var/lib/final-shadow-v3/`** mà vẫn khóa cứng `$0,45` cho mọi lời gọi & retry của ngày `03/01`.
- Chuyển tiếp `daily_cap_override_usd={day_cap_usd!r}` từ `relay_hermes_v31/1.4.1` nên cả `3` tác vụ đã đặt (`task-8567, 8568, 8569`) tự thừa hưởng cả **2 tầng khóa `$0,45`** mà không phải hủy/tạo lại lịch.
- Không sửa nóng `B-WAVE1` hay `Pilot v2.1b` giữa đợt đang chạy; không cài lại `v2.1`.

## 5. Đã làm gì

- Ghi sổ `docs/SO_TUONG_TAC_OWNER.md` (append-only), cập nhật `QD-112` trong `docs/OWNER_DECISION_LEDGER.json`, cập nhật `Phiếu v2.1` & `bien_nhan_cai_phieu_v2_1_qd112_20270101.md`.
- Chép `2` bản đọc `G6` `01/01` từ `[vps-final]` về kho; kiểm `RO` đường admin `train_ml_models` (`evidence/bien_nhan_kiem_ro_admin_train_va_doi_soat_gio_cai_v11417.json`).
- Sao lưu cục bộ + trên `[vps-shadow-hermes]`, nâng cấp `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` (`hermes_v31/1.1.0_daycap`, `de9f62823f0c147a`) & `van_hanh_hermes_v31_mot_o_live.py` (`relay_hermes_v31/1.4.1`, `3a751715338c77d1`), chạy `kiem_chung_tran_045_retry_song_song_v11417.py` (`evidence/ket_qua_tran_045_retry_song_song_v11417.json`).
- Gia cố `do_tien_slot2_cnt_s1_mt_mb.py` (`v1.1`, `evidence/ket_qua_sidecar_slot2_cnt_s1_20270101.json/.md`).
- Dựng & chạy `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py --date 2027-01-01` (`evidence/ket_qua_tach_don_bien_va_truy_4_cau_v11417.json/.md`).
- Phản biện mù `Blind Critic V11417`, cập nhật `Mục 7.A` (`26/26` mã, `0` đóng non) và nâng version `4` mặt `V11417`.

## 6. Cổng kiểm

- `kiem_chung_tran_045_retry_song_song_v11417.py` (`RM-15`): **`all_8_passed=true`** (`local 7/7`, `vm 7/7`, `case_8 pre_live==post_live: 39 files, 95852975e0911fe5, spent_wave=0.167217, inflight=0`):
  - `case_1` (`3` miền bình thường `30/30` cuộc gọi): `spent_day=0.255`, `peak=0.332068` (dev) / `0.304129` (VM) `<= 0.45`.
  - `case_2` (bão `502` + timeout fail-closed): `http_calls_over_cap=0`, `denied_count=5`, `peak=0.445621 <= 0.45`.
  - `case_3` (`3` tiến trình miền chạy chồng): `total_granted=7`, `total_denied=11`, `max_peak=0.45`, `spent_final=0.42`, `inflight_final=0`.
  - `case_4` (dư địa `$0,14`): `core_4` đạt `4/4`, `3` `benchmark_5` bị cắt (`SKIPPED_BENCHMARK_DAILY_BUDGET_CAP`), `spent=0.366 <= 0.45`.
  - `case_5` (dư địa `< core_4`): chặn sớm `BLOCKED_DAILY_BUDGET_CAP_PRE_CORE4` (`rc=31`, `0` HTTP call).
  - `case_6` (cổng relay): `0.36` cho qua, `0.47` chặn (`rc=12`).
  - `case_7` (timeout không `usage`): giữ nguyên `0.123456` (`FAIL_CLOSED_NO_COST:TIMEOUT_NO_USAGE`).
  - `case_8` (toàn vẹn live `[vps-shadow-hermes]`): `pre_live == post_live` = `true`.
- `RO` admin `train_ml_models` trên `[vps-final]`: **`all_checks_passed=true`** (`status="paused"`, `reason="PAUSED_BY_OWNER_HOLD"`, `0` background task, `MainPID=1392049`, `200`/`401`).
- `do_tien_slot2_cnt_s1_mt_mb.py --self-test`: **`4/4 PASS`**, `aggregate_ok=true`.
- `Blind Critic V11417`: **`PASS_WITH_NOTES`** (`0 CHẶN`).
- Quét bảo mật `evidence/` & báo cáo công khai: `0` IPv4, `0` loopback, `0` đường dẫn đặc quyền, `0` tiền tố khóa API, `0` địa chỉ đăng nhập, `0` hash xác thực.

## 7. Vướng vấp

- Sửa thứ tự đối chiếu `(date, region)` trong `--self-test` của `do_tien_slot2_cnt_s1_mt_mb.py`.
- Sửa 2 đường dẫn khóa JSON trong `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` (`test2_limit_cross_region_invariance / cells_mom_changed` và `branches.b0_equals_a_live`).
- Khôi phục `ket_qua_mui1_relay_v140_slot2_cnt_s1.json` về bản gốc `V11416` sau khi chạy nhầm script test cũ.

## 8. Gỡ về

- Trên `[vps-shadow-hermes]`: sao chép lại `/opt/final-shadow-v3/backups/bo_chay_hermes_v31_pre_v11417_20270101.py` (`7d2c84ff59a1f024`) vào `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` (`< 15s`, `0` ảnh hưởng `/var/lib/final-shadow-v3/`).
- Cục bộ: bản sao lưu nằm tại `trien_khai_qd112_v11416/backup_pre_v11417/`.
- `Phiếu v2.1` trên `[vps-final]`: giữ nguyên, không đổi; gỡ về theo biên nhận `V11416`.

## 9. Theo dõi tiếp

- **`03/01/2027 02:20 VN` (`task-8520`, `F-ML`):** hậu kiểm `RO` lượt chính Auto Retrain `02:00` bị chặn (`PAUSED_BY_OWNER_HOLD`).
- **`03/01/2027 15:36 → 18:49 VN` (`S-LIVE`):** `9` tác vụ `ONE-SHOT` `Hermes v3.1` (`MN/MT/MB`), sau đó chạy `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py --date 2027-01-03` trả thẳng `4` câu.
- **`04/01/2027 06:40 VN` (`task-8521`, `F-ML`):** hậu kiểm `RO` lượt chạy bù #1 (`06:30`).
- **`02/01 → 12–14/01/2027` (`F-TOTAL`):** sidecar `SLOT2_CNT_S1` đo tiến `MT/MB` tách riêng.
- **`FU-501 G6` (`F-QT`):** theo dõi tới `D+7=08/01/2027`.
- **`7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 (12 báo cáo cũ V11386..V11399) · FU-550 · FU-547`.
- **`S-HT`:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## Ba lớp nguồn (§62)

- **`OWNER_SAID`:** `2027-01-01 21:15:29 +07:00` — giao thực thi ngay (0 mở vòng kế hoạch, 0 xin duyệt lại): khóa trần `$0,45` cả dự phòng & retry trước khi gọi API; đối soát `20:20 VN` trong `QD-112` (không cài lại `v2.1`); kiểm `RO` admin `train_ml_models`; gia cố pre-cutoff `SLOT2_CNT_S1`; chạy kiểm `Trước → Sau` `3` lỗi bản sao, tách đơn biến `Phúc` vs `Hermes` & bộ `4` câu (nguyên văn tại `CONVERSATION_CONTEXT_V11417_20270101.md`).
- **`CODE_DID`:** `hermes_v31/1.1.0_daycap` (`de9f62823f0c147a`) + `relay_hermes_v31/1.4.1` (`3a751715338c77d1`) đạt **`8/8 RM-15 PASS`** (`pre_live==post_live`); `RO` admin `train_ml_models` trả `PAUSED_BY_OWNER_HOLD` (`0` background task, `MainPID=1392049`); `do_tien_slot2_cnt_s1_mt_mb.py` `v1.1` đạt **`4/4`** self-test; `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` xuất `14` nhánh `HIST_435` + `3` lỗi + `4` câu `2027-01-01`.
- **`DOC_SAID`:** `docs/OWNER_DECISION_LEDGER.json` (`QD-112` đã bổ sung `doi_soat_khung_gio_cai`), `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, `26/26` mã, `0` đóng non), `CHANGELOG.md` / `docs/CURRENT_TRUTH_SSOT.md` / `docs/AUTOMATION_STATE.json` / `docs/AUTOMATION_HISTORY.jsonl` (`V11417`).

TanPhatAI cần làm: rà chéo độc lập biên nhận `8/8 RM-15` trần `$0,45` nguyên tử (`evidence/ket_qua_tran_045_retry_song_song_v11417.json`), biên nhận `RO` đường admin `train_ml_models` (`evidence/bien_nhan_kiem_ro_admin_train_va_doi_soat_gio_cai_v11417.json`), và chuẩn bị đối chiếu kết quả hậu kiểm `03/01 02:20 VN` cùng `9/9` biên nhận thật `Hermes v3.1` ngày `03/01/2027` (`15:36–18:49 VN`).
