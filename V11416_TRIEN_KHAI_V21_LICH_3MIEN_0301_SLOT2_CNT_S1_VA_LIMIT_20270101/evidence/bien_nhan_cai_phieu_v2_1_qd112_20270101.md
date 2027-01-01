# BIÊN NHẬN TRIỂN KHAI `PHIẾU v2.1` (`QD-112` · `V11416`) — BẢO VỆ `Final A` TRƯỚC KỲ `RETRAIN 03/01/2027 02:00 VN`

> **Trạng thái:** **`DEPLOYED_VERIFIED` (`15/15` phép hậu kiểm `RM-16` đạt) → `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY`**.
> **Thời điểm thực thi:** `2027-01-01 20:20:09 → 20:20:37 VN` (khung an toàn ngoài `05:00–06:30`, `15:00–18:45`, `:04–:06`, `G6 20:30/20:40`, `v10861 20:45`, `scope15 21:15/22:35`).
> **Đính chính vận hành:** chưa đóng hẳn — phải chờ `D0` (`03/01 02:20 VN`, `task-8520`), `D+1` (`04/01 06:40 VN`, `task-8521`), `D+3` (`06/01` — kiểm trạng thái cờ & các lượt chạy bù `06:30`), quyết định `08/01 <= 20:00 VN`, gỡ cờ `09/01 22:48–23:27 VN` (đồng bộ đúng nội dung `flag_content`) và `D+7` (`10/01` — hậu kiểm sau kỳ retrain kế tiếp).

## 1. Thông tin bản vá, sao lưu & `3` vai trò (`QD-112`)

- **Máy chủ:** `vietnix` · **Dịch vụ:** `lottery` (`ActiveState=active`)
- **Bản vá đã áp:** `patch_fu493_pause_caller_rebased_post_f539a.diff` (`sha16_lf=62171499457858b8`, `0` offset, `0` fuzz)
- **Thư mục sao lưu gốc trên máy chủ:** `backups/fu493_pause_0301_pre_20270101_202009/` (`SHA256SUMS.txt` kiểm đạt `3/3` trước khi áp)
- **Tệp cờ tạo mới:** `data/models/.retrain_pause_owner_hold` (`mode 0644`, nội dung ghi rõ `QD-112 | V11416 | scope=PAUSE_0301_0200_PLUS_0401_0901_0630_PLUS_MANUAL_API`)
- **Chốt `3` vai trò:**
  - Vai trò 1 (QUYẾT): Owner Anh Tân
  - Vai trò 2 (ĐẶT/GỠ CỜ & THỰC THI): Agent Code
  - Vai trò 3 (KIỂM LẠI): Agent Code `RO` + TanPhatAI rà chéo độc lập

## 2. Đối chiếu `SHA-16 LF` trước → sau (`3/3` tệp `py_compile rc=0`)

| Tệp | `SHA-16 LF` trước | `SHA-16 LF` sau | Dòng (trước → sau) |
|---|---|---|---:|
| `web/backend/_v10646_retrain_guard.py` | `aaa22a642f70d93b` | `56f446b5072ac907` | `193 → 202` |
| `web/backend/scheduler.py` | `328b06da5e78b203` | `c092979472953781` | `10.097 → 10.106` |
| `web/backend/main.py` | `8a9a9040d0f1bce4` | `f127fd443e29f968` | `22.663 → 22.670` |

## 3. Hậu kiểm `RM-16` trên bản đang phục vụ (`15/15 PASS`)

| Hạng mục | Kết quả thật | Đạt |
|---|---|---|
| `MainPID` | `1016842 → 1392049` (`ActiveState=active`) | ✅ |
| `GET /api/health` | `HTTP 200` | ✅ |
| `POST /api/ml-models/train` (không cookie) | `HTTP 401` (giữ nguyên `require_admin`) | ✅ |
| CLI `_v10646_retrain_guard.py --force` | `rc=0`, in `PAUSED_BY_OWNER_HOLD` (`newest model age = 5.76 days`) | ✅ |
| APScheduler & `journalctl` sau restart | `24` job được nạp (`Scheduler started`), **`0` `Traceback`** | ✅ |
| Bộ `28` model phục vụ (`18` nhị phân) | `files28=675925912cc189ac` · `bin18=6f117875c374e892` (khớp trước = sau) | ✅ |
| `5` bảng khóa (`predictions` · `final_bundles` · `lottery_results` · `model_daily_eval` · `money_board_daily_lock`) | Khớp `100%` số dòng & SHA-16 trước = sau | ✅ |
| `training_history` | `483` dòng, `sha16=839f7bf1d1a99f7e`, **`failed_count=84 → 84` (`delta=0`)** | ✅ |
| `crontab -l` | `sha16=292b311a362cff2e` (khớp trước = sau — giữ nguyên toàn bộ cron bảo vệ chung) | ✅ |
| Cờ `.retrain_pause_owner_hold` | `data/models/.retrain_pause_owner_hold = true` (`3` đường dẫn khác = `false`) | ✅ |

## 4. Số liệu băm các bảng khóa (`pre == post`)

| Bảng | Số dòng | `max_id` | `SHA-16` (trước = sau) |
|---|---:|---:|---|
| `predictions` | `18.741` | `40.195` | `9f5056762d9376ab` |
| `final_bundles` | `924` | `1.542` | `011e164d0998e5e2` |
| `lottery_results` | `16.198` | `16.302` | `cd7665358bbd7db2` |
| `model_daily_eval` | `18.605` | `28.929` | `ba9113132d552eec` |
| `money_board_daily_lock` | `503` | `503` | `964781f9402bf3bb` |
| `training_history` | `483` | `484` | `839f7bf1d1a99f7e` (`failed_count=84`) |

## 5. Phạm vi chặn, lịch hậu kiểm `ONE-SHOT` & quay lui

- **Phạm vi chặn:** đúng `1` lượt học lại chính (`03/01 02:00 VN`) + `6` lượt chạy bù tự chữa (`04..09/01 06:30 VN`) + đường bấm tay `POST /api/ml-models/train` & CLI `--force`. `23` job APScheduler vận hành khác chạy bình thường.
- **Lịch hậu kiểm đã đặt (`ONE-SHOT`, `MaxIterations=1`):**
  - `task-8520`: **`03/01/2027 02:20 VN`** (`D0` — sau lượt chính `02:00`)
  - `task-8521`: **`04/01/2027 06:40 VN`** (`D+1` — sau lượt chạy bù #1 `06:30`)
- **Quay lui khẩn (`< 60s`):** `python -I -X utf8 docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_qd112_v11416/cai_phieu_v2_1_hoan_retrain_0301.py --go-ve <thu_muc_backup>`
- **Gỡ cờ đúng hạn:** đêm Thứ Bảy `09/01/2027 22:48–23:27 VN` khi Vai trò 1 duyệt mở lại kỳ `10/01/2027 02:00 VN` (`0` cần restart `lottery`), sau đó kiểm `0/4` đường dẫn còn cờ.
