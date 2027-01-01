# Hồ sơ Mũi 3 (`V11416` · `QD-112`): Vá `exit_code` Log Pilot, Đặc tả A/B Prompt `STAT_TOP30` vs `ML_BACKEND_TOP30` & Bảng lọc Nguồn Phúc

> Sinh lúc `2027-01-01T20:22:28+07:00` · Chi phí API mới: **`$0,00`** (`0` gọi mạng) · `0` sửa nóng `van_hanh_pilot_v2_1b_tu_dong.py` · `0` sửa dòng cũ `pilot_v2_1b_run_log.jsonl` · `0` sửa `web/` · `0` đụng máy chủ · `0` git commit/push.

---

## 1. Tóm tắt VIỆC 1 — Vá `exit_code` & `runner_version` cho Pilot log (trên bản sao kiểm thử)

- **Bản diff sạch:** `patch_pilot_v2_1c_run_log_exit_code.diff` (`sha256=e9c21a20796002d5f7e5f498f53bd5e320100aa553c232ab07d0464a0fe50fab`).
  - Thêm hằng `PILOT_RUNNER_VERSION = "pilot_v2_1c"` (giữ tương thích 100% các tham số CLI `--cmd`, `--date`, `--region`).
  - Bổ sung `exit_code` (`0` = bình thường, `2` = `OVERLAP_SKIPPED_LOCK_HELD`, `10` = `MISSED_CUTOFF_NO_BACKFILL`, `1` = exception/subprocess lỗi/`ABORT_TARGET_RESULTS_ALREADY_EXIST`) và `runner_version` vào mọi dòng `append_run_log(...)` qua `try / except BaseException / finally` để kể cả khi crash giữa chừng vẫn ghi đủ `exit_code != 0`.
  - Xác minh `git apply --check`: trên bản sao sạch **`rc=0`**, dry-check trên gốc repo **`rc=0`**.
  - Sửa kèm lỗi bind mặc định `log_path: Path = RUN_LOG_FILE` thành `log_path: Optional[Path] = None` để tôn trọng `RUN_LOG_FILE` khi monkeypatch/test cô lập.
- **Bảo toàn tệp gốc đang chạy (byte-identical):**
  - `van_hanh_pilot_v2_1b_tu_dong.py`: `sha256=5244a6091dff461dc02b56117212990ce8e4f71e95b306bb1a4163ada9016aa7` (chưa áp patch nóng).
  - `pilot_v2_1b_run_log.jsonl`: `sha256=30342620fbdb9f91906bba345b0d7fdd7a9423e1896e2b9a5a41a52d4e3143ea` (chưa sửa/bịa bất kỳ dòng lịch sử nào).

### 1.1. Kết quả kiểm thử `RM-15` (`kiem_thu_pilot_log_exit_code.py` — **`4/4 PASS`**)

| Ca kiểm thử | `exit_code` kỳ vọng | Mã thoát tiến trình | `exit_code` ghi trong log | `runner_version` | `status` | Kết quả |
|---|---:|---:|---:|---|---|---|
| `OK` | `0` | `0` | `0` | `pilot_v2_1c` | `EXECUTED_OFFICIAL_V2_1B` | **PASS** |
| `LOCK_BUSY` | `2` | `2` | `2` | `pilot_v2_1c` | `OVERLAP_SKIPPED_LOCK_HELD` | **PASS** |
| `LATE_CUTOFF` | `10` | `10` | `10` | `pilot_v2_1c` | `MISSED_CUTOFF_NO_BACKFILL` | **PASS** |
| `SUBPROCESS_FAIL` | `1` | `Exception (1)` | `1` | `pilot_v2_1c` | `EXCEPTION_OR_SUBPROCESS_ERROR` | **PASS** |

### 1.2. Đối chiếu chỉ đọc toàn bộ `21` dòng thực tế trong `pilot_v2_1b_run_log.jsonl`

- **Phát hiện schema:** `21/21` dòng mang nhãn `THIẾU_EXIT_CODE_TRONG_LOG` và `21/21` thiếu `runner_version`. Toàn bộ `21/21` dòng có `lock_acquired=true`.
- **Kết luận:** Đây là **lỗ hổng schema ghi log** của bản `v2.1b`, **KHÔNG phải 21 lần chạy lỗi**. Riêng dòng `#3` (`2026-12-29 MT`) runner hoàn tất đủ biên nhận nhưng `gpt-oss-120b` gặp `INCOMPLETE_PAIR_LATE_OR_ERROR ERROR/OK` (do `length` ở nhánh gốc → đã tự `PAUSED`); các lượt `score-day` trước lượt cuối trong ngày (`#5, #6, #7, #12`) đã bị ghi đè hợp lệ bởi tệp `score_summary` cuối ngày.

| # | Lệnh | Ngày | Miền | `status` | `ended_at_vn` | Schema | Kết luận đối chiếu | Bằng chứng hiện vật |
|---:|---|---|---|---|---|---|---|---|
| 1 | `extract-and-seal` | `2026-12-29` | `MN` | `NOTHING_TODO` | `2026-12-29T15:18:40+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_SKIP_HOP_LE_KHONG_LOI` | 2 biên nhận đã niêm phong trước đó (claude-opus-4-6=COMPLETE@01:45:32, gpt-oss-120b=COMPLETE@01:46:34); 0 gọi lại API |
| 2 | `extract-and-seal` | `2026-12-29` | `MT` | `WAIT_UPSTREAM_MN_RESULTS` | `2026-12-29T16:38:45+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_POLL_CHO_UPSTREAM_BINH_THUONG` | Đợi MN 2026-12-29 đủ đài trước cutoff; đã chạy lại thành công ở dòng #3 lúc 16:47:01 |
| 3 | `extract-and-seal` | `2026-12-29` | `MT` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-29T16:49:07+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_RUNNER_CHAY_XONG_CO_1_CAP_INCOMPLETE_DU_BIEN_NHAN` | 2 biên nhận (1 COMPLETE, 1 INCOMPLETE; claude-opus-4-6=COMPLETE@16:48:27, gpt-oss-120b=INCOMPLETE_PAIR_LATE_OR_ERROR@16:49:07); snapshot=True |
| 4 | `extract-and-seal` | `2026-12-29` | `MB` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-29T17:40:15+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@17:40:14); snapshot=True |
| 5 | `score-day` | `2026-12-29` | `—` | `SCORED` | `2026-12-29T18:57:35+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_LUOT_TRUOC_OVERWRITE` | Bản chạy chấm sớm hơn trong ngày; score_summary_2026-12-29.json bị ghi đè bởi lượt chấm cuối lúc 2026-12-29T19:51:45+07:00 |
| 6 | `score-day` | `2026-12-29` | `—` | `SCORED` | `2026-12-29T18:57:53+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_LUOT_TRUOC_OVERWRITE` | Bản chạy chấm sớm hơn trong ngày; score_summary_2026-12-29.json bị ghi đè bởi lượt chấm cuối lúc 2026-12-29T19:51:45+07:00 |
| 7 | `score-day` | `2026-12-29` | `—` | `SCORED` | `2026-12-29T19:28:11+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_LUOT_TRUOC_OVERWRITE` | Bản chạy chấm sớm hơn trong ngày; score_summary_2026-12-29.json bị ghi đè bởi lượt chấm cuối lúc 2026-12-29T19:51:45+07:00 |
| 8 | `score-day` | `2026-12-29` | `—` | `SCORED` | `2026-12-29T19:51:45+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_KHOP_FILE_CUOI` | Khớp đúng giờ ghi score_summary_2026-12-29.json (scored_at_vn=2026-12-29T19:51:45+07:00, pairs=5, budget=$1.264753) |
| 9 | `extract-and-seal` | `2026-12-30` | `MN` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-30T15:20:29+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@15:20:29); snapshot=True |
| 10 | `extract-and-seal` | `2026-12-30` | `MT` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-30T16:40:12+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@16:40:12); snapshot=True |
| 11 | `extract-and-seal` | `2026-12-30` | `MB` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-30T17:40:11+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@17:40:10); snapshot=True |
| 12 | `score-day` | `2026-12-30` | `—` | `SCORED` | `2026-12-30T18:57:36+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_LUOT_TRUOC_OVERWRITE` | Bản chạy chấm sớm hơn trong ngày; score_summary_2026-12-30.json bị ghi đè bởi lượt chấm cuối lúc 2026-12-30T23:10:48+07:00 |
| 13 | `score-day` | `2026-12-30` | `—` | `SCORED` | `2026-12-30T23:10:48+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_KHOP_FILE_CUOI` | Khớp đúng giờ ghi score_summary_2026-12-30.json (scored_at_vn=2026-12-30T23:10:48+07:00, pairs=3, budget=$1.915472) |
| 14 | `extract-and-seal` | `2026-12-31` | `MN` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-31T15:20:12+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@15:20:12); snapshot=True |
| 15 | `extract-and-seal` | `2026-12-31` | `MT` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-31T16:40:57+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@16:40:56); snapshot=True |
| 16 | `extract-and-seal` | `2026-12-31` | `MB` | `EXECUTED_OFFICIAL_V2_1B` | `2026-12-31T17:40:11+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@17:40:11); snapshot=True |
| 17 | `score-day` | `2026-12-31` | `—` | `SCORED` | `2026-12-31T18:57:37+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_KHOP_FILE_CUOI` | Khớp đúng giờ ghi score_summary_2026-12-31.json (scored_at_vn=2026-12-31T18:57:37+07:00, pairs=3, budget=$2.567266) |
| 18 | `extract-and-seal` | `2027-01-01` | `MN` | `EXECUTED_OFFICIAL_V2_1B` | `2027-01-01T15:19:35+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@15:19:35); snapshot=True |
| 19 | `extract-and-seal` | `2027-01-01` | `MT` | `EXECUTED_OFFICIAL_V2_1B` | `2027-01-01T16:42:42+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@16:42:42); snapshot=True |
| 20 | `extract-and-seal` | `2027-01-01` | `MB` | `EXECUTED_OFFICIAL_V2_1B` | `2027-01-01T17:40:30+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_DA_CHAY_XONG_KHONG_CRASH` | 1 biên nhận (1 COMPLETE, 0 INCOMPLETE; claude-opus-4-6=COMPLETE@17:40:30); snapshot=True |
| 21 | `score-day` | `2027-01-01` | `—` | `SCORED` | `2027-01-01T18:58:10+07:00` | `THIẾU_EXIT_CODE_TRONG_LOG` | `XAC_MINH_CHAM_DIEM_THANH_CONG_KHOP_FILE_CUOI` | Khớp đúng giờ ghi score_summary_2027-01-01.json (scored_at_vn=2027-01-01T18:58:10+07:00, pairs=3, budget=$3.212386) |

---

## 2. Đặc tả thí nghiệm A/B ghép cặp 1 biến: `STAT_TOP30` vs `ML_BACKEND_TOP30`

### 2.1. Giả thuyết & câu hỏi cần trả lời (bám Mũi C/D `V11415`)

- **Hiện trạng đã đo (`$0,00` API, `V11415`):**
  - Độ giao `|ML_BACKEND_TOP30 ∩ STAT_TOP30|` trung bình trên `21` ô (`2026-12-26..2027-01-01`) chỉ **`9,71/30`** (min `6`, max `13`); trên `MN 2027-01-01` là **`9/30`**; trên `435` ô lịch sử (`HIST_435`) là **`8,87/30`**.
  - `STAT_TOP30` là **ngữ cảnh, không phải ràng buộc cứng ở parser**, nhưng tạo **bất đối xứng thông tin ngầm**: tại `MN 2027-01-01`, `16/18` lượt chọn `#1/#2` của `9` AI hợp lệ rơi vào `STAT_AND_ML5`, chỉ **`2/18`** rơi vào `ML5_ONLY` (`16` bởi `deepseek-v4-pro` & `opus_pc2`), và `0/18` cho `13` (`#1` XGB/RF, `#2` LSTM nhưng hạng `#99/100` Stat).
  - Cả `STAT_TOP30` (`30,03%`), `ML_BACKEND_TOP30` (`29,94%`), lẫn `CONVERGENCE_TOP30` (`30,14%`) đều quanh nền ngẫu nhiên **`30,00%`** trên `HIST_435` (`W_SELECT` & `W_HOLDOUT`). Do đó **không được suy diễn ưu thế độ phủ thô** — câu hỏi thật là: **khi đồng bộ danh sách ứng viên sang `ML_BACKEND_TOP30`, hành vi chọn và kết quả thực của `core_4` LLM có thay đổi có ý nghĩa hay không?**
- **Trạng thái hiện tại:** `CHƯA_ĐO_ĐƯỢC_0_API` — cần Owner ký QD ngân sách riêng trước khi mở gọi mạng.

### 2.2. Thiết kế ghép cặp đúng 1 biến (kiểm chứng bằng `khung_kiem_kho_prompt_stat_vs_ml_top30.py`)

| Thành phần | Giữ cố định hay thay đổi | Chi tiết |
|---|---|---|
| Snapshot dữ liệu | **Cố định** | `as_of < target_date`, loại `Bến Tre` MN Thứ Ba (`F-BT`) |
| Tập model | **Cố định** | `core_4`: `claude-opus-4.6`, `gemini-3.5-flash`, `gpt-5-mini`, `kimi-k2.5` |
| Phần thân prompt | **Cố định (byte-identical)** | Header, lịch đài, `TOP-5` 4 họ ML thật, yêu cầu JSON, luật bầu `FS_V31_PRIMARY` (`1.00 / 0.75`); `sha256=e984ced8ac625701e04470d5fb3a9c564e1f51bfcd7f3f3614159618d837fbf7` |
| Định dạng dòng ứng viên | **Cố định** | Mọi dòng vẫn in đúng `f7 / f14 / f30 / gan / mom` thật của chính đuôi đó (không trộn biến thứ hai là `ml_score`/`rank`!) |
| Khối danh sách `N=30` | **BIẾN DUY NHẤT** | **`A = STAT_TOP30`** vs **`B = ML_BACKEND_TOP30`** (dựng từ điểm thật backend/ML) |

### 2.3. Kết quả dry-run `2027-01-01 MN` & kiểm `PRJ-PROMPT-COHERENCE-001`

- Khớp `local_stat_top30` (`16.192` dòng raw RO `< 2027-01-01`) vs biên nhận VPS: **`True`**.
- Kiểm 1 biến (`non_list_body_byte_identical=True`, `candidate_lists_differ=True`): **`True`**.
- Lưu ý minh bạch dữ liệu `ML Top-5` cục bộ: biên nhận `tuyen1` ghi `16/20` ô (`9` đuôi phân biệt); thiếu `4` hạng không trúng `{'lightgbm_meta': [3, 5], 'xgboost': [5], 'random_forest': [], 'lstm': [5]}` (**không bịa số**; khi chạy live bắt buộc đọc đủ `20/20` từ artifact thật trước cutoff).

| Nhánh | `PRJ-PROMPT-COHERENCE-001` | Số ứng viên hợp lệ `00..99` | Trùng | Dangling label | `prompt_chars` | Độ phủ `MN 01/01` | Có `52 / 16 / 13 / 35` | `prompt_sha256_sandbox` |
|---|---|---:|---:|---:|---:|---:|---|---|
| **`A_STAT_TOP30`** | **`True`** | `30/30` | `0` | `0` | `2594` | `12/41` | `True / False / False / True` | `357c1400fe7fc3fd...` |
| **`B_ML_BACKEND_TOP30`** | **`True`** | `30/30` | `0` | `0` | `2594` | `13/41` | `True / True / True / True` | `255a7e7aa847d68e...` |

- **Kiểm cổng chặn chế độ `live` (`RM-15`):**
  - Mặc định `--mode dry-run` (`0` gọi mạng).
  - `--mode live` thiếu `--confirm-owner-budget-qd QD-XXX` ⇒ **BLOCKED (`rc=2`)**.
  - `--mode live` sai mẫu QD ⇒ **BLOCKED (`rc=2`)**.
  - `--mode live --confirm-owner-budget-qd QD-999` nhưng thiếu biến môi trường khóa riêng `AB_TOP30_OPENROUTER_API_KEY` ⇒ **BLOCKED (`rc=2`)**.
  - Ngay cả khi đủ cả 2 điều kiện, bản scaffold `V11416` vẫn chặn cứng (`rc=3`) cho tới khi Owner duyệt QD và mở adapter HTTP.

### 2.4. Dự toán ngân sách chi tiết — **TÁCH SỔ HOÀN TOÀN**

- **Tách sổ bắt buộc:** sổ riêng `ab_top30_budget_ledger.json` + biến khóa riêng `AB_TOP30_OPENROUTER_API_KEY` (cấm dùng khóa WebApp `FINAL`). **Không cộng chung** vào trần **`$0,45`** của `Hermes v3.1 03/01` hay trần **`$25,00`** của `Pilot v2.1b`.
- **Đơn giá thực đo (`Hermes v3.1 MN 2027-01-01`, gồm phí OpenRouter `×1,055`):**
  - `core_4` × `1` nhánh = **`$0.051113`**
  - `core_4` × `2` nhánh ghép cặp (`A + B`) = **`$0.102226` / ô** (`worst-case max_tokens` = `$0.267109` / ô)

| Model (`core_4`) | Prompt tok (01/01) | Out tok (01/01) | `max_tokens` | Thực chi / lượt (`×1,055`) | Dự phòng `worst-case` / lượt |
|---|---:|---:|---:|---:|---:|
| `claude-opus-4.6` | `1818` | `159` | `2048` | `$0.013646` | `$0.066961` |
| `gemini-3.5-flash` | `1929` | `1988` | `4096` | `$0.021709` | `$0.043012` |
| `gpt-5-mini` | `1536` | `1146` | `4096` | `$0.002795` | `$0.009190` |
| `kimi-k2.5` | `1671` | `3803` | `4096` | `$0.012963` | `$0.014392` |

| Quy mô đề xuất | Thời lượng / Ô ghép cặp | Lượt gọi API | Ước lượng theo `01/01` | Dự phòng `+25%` | Trần lý thuyết `max_tokens` | Trần cứng đề xuất tách sổ | Phạm vi kết luận khoa học (`RM-03/04/21`) |
|---|---:|---:|---:|---:|---:|---:|---|
| **`PILOT_14D_42_CELLS`** (đề xuất bước 1) | `14 ngày / 42 ô` | `336` | **`$4.29`** | `$5.37` | `$11.22` | **`$6.50`** | Kiểm dịch chuyển phân bố chọn ứng viên (`ML5_ONLY`, đồng thuận 4 model) & chi phí thực. **Chưa đủ** kết luận thắng/thua tỉ lệ trúng `+5pp`. |
| **`INTERIM_80D_240_CELLS`** (mốc tham chiếu giữa) | `80 ngày / 240 ô` | `1920` | `$24.53` | `$30.67` | `$64.11` | `$35.00` | Kiểm tra độ ổn định trước khi mở rộng tới `240` ngày. |
| **`FULL_RM21_240D_720_CELLS`** (đầy đủ `RM-21`) | `240 ngày / 720 ô` | `5760` | **`$73.60`** | `$92.00` | `$192.32` | **`$105.00`** | Đủ sức mạnh 80% gộp 3 miền cho bạch thủ `+5pp` (`VIF=1,0`, chuẩn `RM-21`). |

### 2.5. Tiêu chí chấm & quy tắc dừng (đăng ký trước khi mở gọi mạng)

1. **Biến chính (đo trên Pilot 14 ngày / 42 ô):**
   - Tỉ lệ lượt chọn `#1/#2` rơi vào `ML5_ONLY`, `STAT_AND_ML5`, `STAT_ONLY`, `OUTSIDE_BOTH` (so ghép cặp `B − A`).
   - Độ đồng thuận giữa `4` model `core_4` (số cặp trùng nhau) và tỉ lệ parse hợp lệ `PAIR_OK`.
2. **Biến phụ (chỉ kết luận khi đủ mẫu `RM-03 / RM-04 / RM-21`):**
   - Bạch thủ (`#1`) và song thủ (`#1/#2`) so với nền đúng từng miền-ngày (`1 − (1 − p)^k` cho bộ `k` số, tách trong/ngoài cửa sổ chọn).
3. **Ngắt an toàn cứng:**
   - Tự ngắt khi chạm trần sổ riêng (`ab_top30_budget_ledger.json`), hoặc gặp lỗi `HTTP 401/402/403`, hoặc `missing_usage` (fail-closed giữ nguyên `worst_case_reserve`).
   - Cấm tự kéo dài đợt (`AUTO_EXTEND_ALLOWED=False`); mọi ô lỡ cutoff ghi `MISSING_NO_BACKFILL`.

---

## 3. Bảng lọc từng thành phần Nguồn Phúc (`11/10` & `25/10`, `84` hồ sơ `13/09–10/10/2026`)

| Phân nhóm | Thành phần Nguồn Phúc | Căn cứ định lượng / Lỗi gốc đã xác minh | Hành động đề xuất |
|---|---|---|---|
| **ĐÃ GIỮ CÓ CĂN CỨ** | **Loại `Bến Tre` MN Thứ Ba** (`F-BT` / `V11394–V11395`) | Quy tắc lịch đài cố định, tái lập `100%` bằng code `0` API; khớp chuẩn chấm điểm hiện hành. | Giữ bắt buộc ở mọi prompt & bộ chấm mới. |
| **ĐÃ GIỮ CÓ CĂN CỨ** | **Cách chấm điểm `BT` / `ST≥1` / `Xiên 2 cùng đài`** | Tái lập khớp `84/84` nhãn lưu thật trên DB Phúc (`0` API). | Giữ làm quy tắc chấm chuẩn, tách bạch từng thước đo (`RM-21`). |
| **ĐÃ GIỮ CÓ CĂN CỨ** | **Kỷ luật khử trùng tên đài & tách rõ `nháy` vs `kỳ`** | Phát hiện từ `DEF-PHUC-01` & `DEF-PHUC-02`: nếu giữ nguyên sẽ làm phồng số liệu và khiến LLM đọc sai xác suất. | Giữ nguyên tắc chuẩn hóa dữ liệu đầu vào trước khi đưa vào mọi thống kê. |
| **ĐÃ GIỮ CÓ CĂN CỨ** | **Khung luật chống lặp `ANTI_REPEAT_LOSSES=2`** | Tái lập `84/84` meta khớp; `0/84` kích hoạt thực tế (`42/84` thiếu 2 kỳ, `42/84` AI tự đổi khi thua). | Giữ mã tham chiếu nếu muốn dùng làm cổng an toàn; không gán công hiệu tăng tỉ lệ trúng. |
| **ĐÃ LOẠI** | **Chọn max của 100 số từ `W120`/`W90` làm bộ số chính (`DEF-PHUC-04`)** | Trong cửa sổ `W120`: `42,4%` vs nền `33,8%` (`+8,6pp`); **ngoài cửa sổ ngày D thật**: **`27/84 = 32,1%` (`−1,7pp`)**. Kiểm toán 5 năm (`n=5.197` ô, `2022–2026`): `w90_ky` đạt **`32,36%` vs nền `32,27%` (`+0,09pp`, `z=+0,14`)**; `w90_nhay` đạt **`30,92%` (`−1,35pp`, `z=−2,11`)**. | **Loại hẳn** làm bộ chọn số chính (sụp đổ ngoài mẫu). |
| **ĐÃ LOẠI** | **Nhãn hiển thị `về c lần (x%)` với `x = c/120` (`DEF-PHUC-02`)** | Nhầm nháy (occurrences) với kỳ (days): **`78/84` hồ sơ (`141` chỗ)** AI đọc thành `c/120 kỳ/ngày`; TB hiển thị `55,7%` trong khi tỉ lệ kỳ thật chỉ `42,4%`. | **Loại hẳn** định dạng nhãn gây hiểu nhầm. |
| **ĐÃ LOẠI** | **Dữ liệu `25` dòng trùng tên đài chưa chuẩn hóa (`DEF-PHUC-01`)** | `20/09–21/10/2025` (`HCM/TP. HCM`, `Huế/Thừa Thiên Huế`, `Đắc Nông/Đắk Nông`, `Đắc Lắc/Đắk Lắk`): làm phồng **`20/84`** bảng Top-8 & baseline; **`14/84`** hồ sơ đổi tập 8 số khi dựng lại trên KQ. | **Loại hẳn** bản đếm thô; chỉ dùng bảng sau khử trùng đài. |
| **ĐÃ LOẠI** | **Ghi chú `Xiên 2` sai logic trong `verdict_reason` (`DEF-PHUC-03`)** | **`81/84` hồ sơ** ghi `Xiên 2 = chính + số 2 AI` trong khi mã thật lưu `cung_dai_90` (chỉ trùng `3/84`); `48/84` hồ sơ AI chọn số 2 vì lý do không được mã dùng (`DOC_SAID ≠ CODE_DID`). | **Loại hẳn** sự lệch mã vs giải thích. |
| **ĐÃ LOẠI** | **Tài liệu `GIAI_THICH_XS70.md`, `XS70_code_trich.py` (`DEF-PHUC-06`)** | Nhiễu ngoài miền (`RM-10`): `XS70/ee88` là bot cá cược bóng đá "Xỉu Muộn 70", không thuộc miền xổ số. | **Loại tuyệt đối** khỏi kho/prompt xổ số. |
| **CẦN KIỂM LẠI RIÊNG** | **Thuật toán `Xiên 2` (`cung_dai_90`)** | Tái lập `84/84` trên DB Phúc, `81/84` trên KQ (do lệch dữ liệu). Chưa có backtest ngoài mẫu 5 năm chứng minh lợi thế so với nền ghép đôi cùng đài. | Tách nghiên cứu riêng nếu Owner quan tâm sản phẩm Xiên 2. |
| **CẦN KIỂM LẠI RIÊNG** | **`15` miền-ngày lệch giữa DB Phúc và KQ (`DEF-PHUC-05`)** | `6` lệch tập đài + `9` lệch giá trị `2026` (gần nhất `04/07/2026`, ngoài cửa sổ F14); thiếu nguồn thứ ba xác minh. | Chờ nguồn đối chiếu thứ ba trước khi kết luận nguồn nào đúng. |
| **CẦN KIỂM LẠI RIÊNG** | **Phần phụ thuộc LLM của Phúc (`claude-fable-5`, `confidence 4,5–6,5`, hàng trăm Lô 3 số)** | `CHƯA_ĐO_ĐƯỢC_435_0_API` — không tái lập được bằng code Python thuần `0` API. | Không suy diễn; chỉ kiểm nếu có QD & ngân sách riêng. |
| **CẦN KIỂM LẠI RIÊNG** | **Bản bàn giao `25/10` (`tom_tat` ≤25 từ, `_ap_xien_fable`, Lô 3 số 2 phương án)** | `0` hồ sơ live runtime để kiểm chứng hành vi thực tế (và `_ap_xien_fable` vẫn chưa sửa `verdict_reason`). | Giữ ở trạng thái tài liệu chưa kiểm runtime; không đưa vào sản xuất. |

---

## 4. Ranh giới an toàn & quét bảo mật

- Toàn bộ đầu ra trong thư mục này **không** chứa IPv4, đường dẫn đặc quyền, email, định danh SSH hay khóa API.
- Tệp dữ liệu kèm theo: `ket_qua_mui3_pilot_log_va_ab_dryrun_20270101.json`, `patch_pilot_v2_1c_run_log_exit_code.diff`, `kiem_thu_pilot_log_exit_code.py`, `khung_kiem_kho_prompt_stat_vs_ml_top30.py`.
