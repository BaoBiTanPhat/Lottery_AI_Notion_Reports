# REPORT V11416 — Triển khai `Phiếu v2.1` (`QD-112`), `relay v1.4.0` & `9` lịch `ONE-SHOT` `03/01`, đăng ký `TN_20270102_SLOT2_CNT_S1_MT_MB`, hồi quy `LIMIT` liên miền & `2×2` seed/luồng (`2027-01-01`)

> **Phiên bản:** `V11416` · **Quyết định:** `QD-112` · **Chi phí API trả phí mới:** **`$0,00`**
> **Trạng thái `7` mục quá hạn (cảnh báo đầu phiên):** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 · FU-550 · FU-547`.
> **Nhắc hạn VPS:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## 1. Tóm tắt

- **3 biên nhận chính đã hoàn tất cho Owner Anh Tân:**
  1. **Biên nhận cài `Phiếu v2.1` trên `vietnix` (`DEPLOYED_VERIFIED`, `15/15 RM-16 PASS`):** cài lúc `2027-01-01 20:20:09 → 20:20:37 VN` (`MainPID 1016842 → 1392049`, `/api/health=200`, `POST /api/ml-models/train=401`, `_v10646_retrain_guard.py --force` trả `rc=0` in `PAUSED_BY_OWNER_HOLD`, `24` job APScheduler, `0` `Traceback`, `28/28` model + `5` bảng khóa + `training_history failed_delta=0` + `crontab` khớp `pre==post`). Đã đặt `2` lịch hậu kiểm `ONE-SHOT`: `task-8520` (`03/01 02:20 VN`) và `task-8521` (`04/01 06:40 VN`). **Chưa đóng hẳn:** theo dõi đủ `D0=03/01`, `D+1=04/01`, `D+3=06/01`, quyết `08/01 <= 20:00`, gỡ cờ `09/01 22:48–23:27`, `D+7=10/01`.
  2. **Bảng `9` tác vụ `ONE-SHOT` `Hermes v3.1` (`H0` nguyên bản) cho Chủ Nhật `2027-01-03` (`MN/MT/MB`, trần `$0,45`, `--cell-upper-bound-usd 0.19`, `0` lịch lặp):** nâng cấp `relay_hermes_v31/1.4.0` (`sha16_lf=087578913c9fa2a4`, khóa riêng `relay_v31_{REG}.lock`, chờ ưu tiên `seal` trước `cutoff−45s`, `6/6 RM-15 PASS`). ID `9` tác vụ: `task-8567` (`MN seal 15:36`), `task-8533` (`MN freeze 15:50`), `task-8568` (`MT seal 16:48`), `task-8535` (`MN score 16:52`), `task-8536` (`MT freeze 17:02`), `task-8569` (`MB seal 17:48`), `task-8538` (`MT score 17:52`), `task-8539` (`MB freeze 18:02`), `task-8540` (`MB score 18:49`).
  3. **Mã đăng ký đo tiến `SLOT2_CNT_S1`:** **`TN_20270102_SLOT2_CNT_S1_MT_MB`** trong `docs/DANG_KY_THU_NGHIEM.json` (`owner_duyet="QD-112"`, `nen=0.4722`, `mde=0.05`, `so_mien_moi_ngay=2`, `n_can_ngay=392`, `ngay_bat_dau="2027-01-02"`, `ngay_doc="2028-01-29"`, cổng `_v11208=0`). Sidecar RO `do_tien_slot2_cnt_s1_mt_mb.py`: `FORWARD_REGISTERED=0`, `RETRO_PRE_REGISTRATION=12` (không cộng vào mẫu tiến).
- **4 việc kỹ thuật bản sao hoàn tất (`$0,00` API, `0` đổi công thức `Final A`):**
  - `LIMIT` liên miền (`Mũi 2`): `patch_fix_cross_region_limit_per_region_window.diff` (`V2_PER_REGION_DATE_WINDOW`, `sha16_lf=58bc14655db3091b`, **chưa áp lên `vietnix`**) triệt tiêu `0/7 (0.0)` lệch `Bến Tre` và `LIMIT` chéo miền; `V2 == V3` trên `1.888/1.888` ngày `>= 2021-11-01`.
  - Tách `2×2` `seed` vs `n_jobs=1` (`Mũi 2`, `Top-30` khóa cứng, `K=2`): bất định áp đảo do seed/RNG (`U_MULTI 0/21`, `U_SINGLE 0/21`), còn `P_MULTI` đạt `21/21` artifact trùng byte và `0/0/0` đổi cặp (`P_SINGLE` đạt `diff=0.0`).
  - Vá `exit_code` log Pilot trên bản sao (`Mũi 3`): `patch_pilot_v2_1c_run_log_exit_code.diff` (`4/4 RM-15 PASS`), đối chiếu `21/21` dòng log thật là lỗ hổng schema ghi log.
  - Khung A/B prompt `STAT_TOP30` vs `ML_BACKEND_TOP30` dry-run (`Mũi 3`, `$0,00` API) + bảng lọc Nguồn Phúc.
- **Phản biện mù `Mũi 4`:** `PASS_WITH_NOTES` (`0 CHẶN`, đã vá đủ `4/4 NÊN_SỬA`, gồm nâng `--cell-upper-bound-usd 0.19` cho `3` lịch `seal` `03/01`).
- **`FU-501 G6`:** lượt tháng `20:30 VN` (`_v11212_tong_ket.py`) đã xong (`TONG_KET_V11212=XONG`, `soát bundle: KHOP 539 · LECH 0 · KHONG_LOG 16`, `cổng lợi thế: ĐÓNG cả 3 miền`); lượt năm `20:40 VN` chưa tới giờ, hẹn `task-8188` kiểm RO lúc `20:45 VN`.

## 2. Owner yêu cầu gì (nguyên văn)

Xem nguyên văn đầy đủ (`7.734` ký tự, mốc `2027-01-01 20:05:47 +07:00`) trong `CONVERSATION_CONTEXT_V11416_2027-01-01.md` và `docs/SO_TUONG_TAC_OWNER.md`. Tóm tắt 3 mục đã duyệt (`QD-112`):
1. `Phiếu v2.1` bảo vệ `Final A` trước `03/01 02:00 VN` (chặn `1` chính + `6` chạy bù + đường chạy tay; giữ cron bảo vệ chung).
2. `Hermes v3.1` nguyên bản `ONE-SHOT` cả `MN/MT/MB` ngày `03/01`, trần `$0,45`, `0` lặp, xử lý tranh khóa trước khi đặt lịch.
3. Đăng ký đo riêng `SLOT2_CNT_S1` ở `MT/MB`, giữ `#1` và `Final A` live, không gộp vào `Hermes` gốc.
*(Chưa bao gồm A/B prompt có phí, tắt `12` lịch cũ hay thay cấu hình `Final A`.)*

## 3. Đào bới / phát hiện

1. **Điểm tranh khóa `relay_hermes_v31/1.3.1`:** khóa chung `relay_v31.lock` không chặn có thể khiến `MN score 16:48` chặn `MT seal 16:49` thoát `rc=2`.
2. **Điểm mù trần ngày do phản biện mù `Mũi 4` phát hiện:** ngưỡng mặc định `0.14 USD/ô` chưa khóa cứng `worst_case=0.185621` khi lõi VM để `DAILY_BUDGET_CAP_USD=1.50` — đã khắc phục cho `03/01` bằng `--cell-upper-bound-usd 0.19` (chặn khi `spent > $0.26`).
3. **Chỉ duy nhất `_get_cross_region_momentum` (`meta_data_collector.py:261`) dùng `LIMIT 70` chéo miền.** Lọc Python sau `LIMIT` (`V1`) vẫn để `MT` lệch `7/7` khi xóa `Bến Tre` (`0.091`) và `7/7` khi thêm/bớt `MN` (`delta MB = [-3,-2] / [6,7]`). `V2_PER_REGION_DATE_WINDOW` triệt tiêu hoàn toàn về `0/7 (0.0)`.
4. **Phân rã `229` dòng `MT` gắn nhầm `MN` (`2020-04-24..2021-10-21`):** từ `2021-11-01..2027-01-01` (`1.888` ngày), `V2 == V3` tuyệt đối (`0/0.0`).
5. **Tách `2×2` `seed` vs `n_jobs=1` (`K=2`, `Top-30`):** bất định chủ yếu do `random.sample` + thiếu seed `LightGBM` (`U_MULTI 0/21 diff=0.3004`, `U_SINGLE 0/21 diff=0.3245`), còn `P_MULTI` đạt `21/21` artifact giống hệt (`RF` còn `2.22e-16` 1-ULP, `P_SINGLE` về `0.0`).
6. **Đối chiếu `21/21` dòng `pilot_v2_1b_run_log.jsonl`:** thiếu `exit_code` và `runner_version` ở cả `21/21` dòng là lỗ hổng schema ghi log (`lock_acquired=true` `21/21`), không phải `21` lần chạy lỗi.
7. **Khung A/B prompt `STAT_TOP30` vs `ML_BACKEND_TOP30`:** trên `2027-01-01 MN`, `overlap=9/30`, `single_variable_verified=True`, `PRJ-PROMPT-COHERENCE-001=True` cả 2 nhánh; ước lượng pilot `14` ngày / `42` ô là `$4,29` (đề xuất trần tách sổ `$6,50`).
8. **Lượt `G6 20:30 VN` (`_v11212_tong_ket.py`):** đã chạy tự nhiên xong (`TONG_KET_V11212=XONG`, `soát bundle FU-478: KHOP 539 · LECH 0 · KHONG_LOG 16`, `cổng lợi thế 01/01: ĐÓNG cả 3 miền`).

## 4. Hướng xử lý và vì sao chọn

- Cài ngay `Phiếu v2.1` trong khung an toàn `20:20 VN` (ngoài `05:00–06:30`, `15:00–18:45`, `:04–:06`, `G6 20:30/20:40`, `scope15 21:15/22:35`) để kịp bảo vệ bộ `28` model trước `03/01 02:00 VN`.
- Khử tranh khóa ở cả **tầng mã** (`relay_v31_{REG}.lock` + chờ ưu tiên `seal` trước `cutoff−45s`) lẫn **tầng lịch** (`seal` miền sau chạy trước `score` miền trước).
- Chọn `V2_PER_REGION_DATE_WINDOW` làm diff tối thiểu (`1` tệp `meta_data_collector.py`) vì `V2 == V3` từ `2021-11-01` đến nay.
- Giữ `COMBINED` ở cột chẩn đoán riêng và không mở `Top-100` trên model học `Top-30`.

## 5. Đã làm gì

- Ghi sổ tương tác `docs/SO_TUONG_TAC_OWNER.md` (append-only `20:05:47 VN`), ghi `QD-112` trong `docs/OWNER_DECISION_LEDGER.json`, đăng ký `TN_20270102_SLOT2_CNT_S1_MT_MB` trong `docs/DANG_KY_THU_NGHIEM.json`.
- Triển khai `Phiếu v2.1` trên `vietnix` (`cai_phieu_v2_1_hoan_retrain_0301.py --cai`), đặt `task-8520` (`03/01 02:20`) và `task-8521` (`04/01 06:40`).
- Nâng cấp `relay_hermes_v31/1.4.0`, dựng sidecar `do_tien_slot2_cnt_s1_mt_mb.py`, đặt `9` lịch `ONE-SHOT` `03/01` (`task-8567,8533,8568,8535,8536,8569,8538,8539,8540`).
- Chạy Mũi 2 (`mui2_hoi_quy_limit_va_2x2_seed_luong.py`, `pre_live==post_live` trên `srv2277540`, xóa sạch `/var/tmp`), Mũi 3 (`patch_pilot_v2_1c_run_log_exit_code.diff`, `khung_kiem_kho_prompt_stat_vs_ml_top30.py`, `SPEC_AB...md`), Mũi 4 phản biện mù (`PASS_WITH_NOTES` → đã sửa `4/4 NÊN_SỬA`).

## 6. Cổng kiểm

- `_v10920_decision_ledger.py`: **`0` quyết định trôi** (`LEDGER_RC=0`).
- `_v11208_cong_thu_nghiem.py`: **`V11208_RC=0`** (`n_can_ngay=392` khớp toán).
- `_v10997_khung_gio.py`: **`DUOC_DEPLOY=CO`** lúc `20:20 VN`.
- `Phiếu v2.1` `RM-16`: **`15/15 PASS`** (`MainPID 1016842→1392049`, `guard --force = PAUSED_BY_OWNER_HOLD rc=0`, `0 Traceback`, `5` bảng khóa + `training_history failed_delta=0` + `crontab` nguyên vẹn).
- `Mũi 1` `RM-15`: **`6/6 PASS`** (`relay v1.4.0` + sidecar `SLOT2_CNT_S1`).
- `Mũi 2`: `V0_parity=True`, `git apply --check rc=0`, `pre_live==post_live` (`95852975e0911fe5`), sandbox `/var/tmp` đã xóa sạch.
- `Mũi 3` `RM-15`: **`4/4 PASS`** (`patch_pilot_v2_1c`), dry-run A/B `api_calls_made=0`, `PRJ-PROMPT-COHERENCE-001=True`.
- `Mũi 4` phản biện mù: **`PASS_WITH_NOTES`** (`0 CHẶN`, đã xử lý `4/4 NÊN_SỬA`).
- `kiem_chong_roi_viec.py --kiem`: `26/26` mã `Mục 7.A`, `0` rơi, `0` đóng non.
- `_v11062_nang_version.py --kiem`: `K1..K4` đạt cho `V11416`.
- Quét bảo mật kho công khai: `0` IPv4, `0` đường dẫn đặc quyền, `0` email, `0` `user@ip`, `0` khóa API.

## 7. Vướng vấp

- Lần chạy `cai_phieu_v2_1_hoan_retrain_0301.py --kiem-truoc` đầu dừng do đoán tên cột `trained_at` trong `training_history` (`RM-10`) → sửa sang `PRAGMA table_info` + `SELECT *`.
- Lần gọi `--cai` đầu dừng sớm do lỗi escape `
` trong chuỗi f-string gửi qua SSH (`0` thay đổi trên `vietnix`) → sửa `\n` và chạy lại đạt `15/15`.
- Phản biện mù `Mũi 4` bắt được điểm mù giữa `default_cell_upper_bound_usd=0.14` và `worst_case=0.185621` → đã thay `3` lịch `seal` `03/01` sang `--cell-upper-bound-usd 0.19` (`task-8567,8568,8569`).

## 8. Gỡ về

- **`Phiếu v2.1` trên `vietnix` (`< 60s`):** chạy `cai_phieu_v2_1_hoan_retrain_0301.py --go-ve <backup_dir>` (khôi phục `3` tệp từ bản sao lưu `backups/fu493_pause_0301_pre_20270101_202009/`, xóa cờ, restart `lottery`).
- **Gỡ cờ đúng hạn `09/01 22:48–23:27 VN` (`< 10s`, không cần restart):** xóa `data/models/.retrain_pause_owner_hold` sau khi Vai trò 1 duyệt mở lại kỳ `10/01`, rồi kiểm `0/4` đường dẫn còn cờ.
- **`9` lịch `ONE-SHOT` `03/01`:** hủy từng `task-XXXX` trước giờ chạy.
- **`SLOT2_CNT_S1`:** sidecar chỉ đọc, `0` tác động `Final A` hay `Hermes H0`.

## 9. Theo dõi tiếp

- **`D0/D+1/D+3/D+7` `Phiếu v2.1` (`F-ML`):** `03/01 02:20` (`task-8520`), `04/01 06:40` (`task-8521`), `06/01`, quyết định `08/01 <= 20:00`, gỡ cờ `09/01 22:48–23:27`, `10/01`.
- **`Hermes v3.1` `03/01` (`S-LIVE`):** đủ `9/9` biên nhận thật `MN/MT/MB` (`task-8567,8533,8568,8535,8536,8569,8538,8539,8540`).
- **`TN_20270102_SLOT2_CNT_S1_MT_MB` (`F-TOTAL`):** tích lũy mẫu tiến từ `2027-01-02`, mốc mô tả giữa kỳ `12/01/2027`.
- **`FU-501 G6` (`F-QT`):** `task-8188` kiểm RO cả `20:30` & `20:40` lúc `20:45 VN`.
- **`7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 (12 báo cáo cũ V11386..V11399) · FU-550 · FU-547`.
- **Chờ duyệt riêng (nếu Owner muốn làm tiếp):** ngân sách A/B prompt (`$4,29`/trần `$6,50` cho `14` ngày), tắt `12` lịch Windows cũ, áp `V2 LIMIT` sau `03/01`, áp `pilot_v2_1c` sau `11/01`.

## Ba lớp nguồn (§62)

- **`OWNER_SAID`:** `2027-01-01 20:05:47 +07:00` — duyệt `Phiếu v2.1`, `Hermes v3.1` `ONE-SHOT` `3` miền `03/01` trần `$0,45` (`0` lặp), đăng ký đo riêng `SLOT2_CNT_S1` ở `MT/MB`; chưa duyệt A/B prompt có phí, tắt `12` lịch cũ, đổi `Final A` (nguyên văn tại `CONVERSATION_CONTEXT_V11416_2027-01-01.md`).
- **`CODE_DID`:** `Phiếu v2.1` cài `20:20:37 VN` (`PID 1016842→1392049`, `15/15 PASS`); `QD-112` & `TN_20270102_SLOT2_CNT_S1_MT_MB` (`_v11208=0`, `_v10920=0`); `relay v1.4.0` (`6/6 PASS`) + `9` tác vụ `ONE-SHOT` (`--cell-upper-bound-usd 0.19`); Mũi 2 `V2 LIMIT` (`0/7`) & `2×2` (`P_MULTI 21/21`, `P_SINGLE 21/21`); Mũi 3 `pilot_v2_1c` (`4/4`) & A/B dry-run (`$0,00`); `G6 20:30` `TONG_KET_V11212=XONG`.
- **`DOC_SAID`:** `docs/OWNER_DECISION_LEDGER.json` (`QD-112`), `docs/DANG_KY_THU_NGHIEM.json` (`TN_20270102_SLOT2_CNT_S1_MT_MB`), `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, `26/26` mã, `0` đóng).

TanPhatAI cần làm: rà chéo độc lập biên nhận cài `Phiếu v2.1` (`20:20:37 VN`, vai trò 3), đối chiếu `9` ID `ONE-SHOT` ngày `03/01` (`task-8567,8533,8568,8535,8536,8569,8538,8539,8540`, `--cell-upper-bound-usd 0.19`), và kiểm hồ sơ `TN_20270102_SLOT2_CNT_S1_MT_MB` (`QD-112`); chờ biên nhận `FU-501 G6` lúc `20:45 VN`.
