# V11404 — Kiểm tra sáng `31/12`, đối soát đầu-cuối `13/13` tác vụ, giám sát ngoại lệ bản sao (`RM-15` `4/4`) và kiểm bản sao `F-BT→MT` / `S-DASH v1.3`

> **Phạm vi bản công khai đã lọc (`2026-12-31 10:40 VN`):** `\$0,00` API AI trả phí · `0` sửa `web/` · `0` ghi/cài/khởi động lại máy chủ · `0` sửa/xóa hàng loạt lịch live · `0` đẩy kho mã nguồn · `0` lộ số dự đoán 2 chữ số ngày `31/12` trước giờ xổ · `0` đường dẫn gốc máy chủ, IPv4, email, khóa API/SSH. Chỉ công bố tệp `.json` bằng chứng sạch (`0` mã nguồn trong `evidence/`).

---

## 1. Tóm tắt

- **Ưu tiên #1 đã xong với bằng chứng thật (`REPLAN_REQUIRED=False`):**
  1. **Tình hình sáng `31/12` (chỉ đọc nguồn chính):** dịch vụ `lottery` chạy bình thường (`MainPID=1016842`, `ActiveState=active`), `MN` sáng `31/12` đủ `11` dòng model (`gpt-oss-120b` `max_reasoning_tokens=5.991`, **`2/3` AI `pick_count==1`** — củng cố bằng chứng mở của `F-PROMPT`), `final_bundles id=1532` (`05:15:39`, `verified_at=None`, `is_fallback=0`), `lottery_results` `30/12=6`, `31/12=0`, bảng cách ly `0` dòng, `system_alerts=0`, `journalctl` `1.098` dòng (`Traceback=0`, `401/403=0`), `F-545` ghi nhận `8` lượt `/login?next=` / `8` lượt `303` / `0` `POST /api/login`. Cờ hoãn retrain `03/01` vẫn **`false`** (`28/28` SHA model/scaler live vẫn `2da443c2…`, lệch checkpoint `27/12` ⇒ giữ `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`).
  2. **Đối soát đầu-cuối `13/13` tác vụ:** đính chính câu cũ trong bảng `B.1` (`"task-4496..4499 = CLEARED mơ hồ"`). Trực tiếp kiểm trạng thái từng tác vụ sáng `31/12 10:19–10:20 VN` xác nhận: **`7/7` daemon hằng ngày đều `RUNNING`**, **`5/5` mốc `30/12` vẫn `RUNNING`** (do tạo thiếu `MaxIterations`, kỳ cron kế `2027-12-30` — đã gỡ khỏi cột `ID ĐÃ HỦY`), và **duy nhất `task-4825` (`31/12 19:20 VN`, cổng Retrain `03/01`) đang ở `CLEARED`** (`IsDaemon=false`, **`CHƯA_XÁC_MINH`** khả năng tự nổ). Windows Event Log `7` ngày (`24/12–31/12`): **`0` lần ngủ/khởi động lại trong suốt `25–31/12`** (`AC Sleep=0s`, `DC=600s`, `Allow wake timers=1`).
  3. **Bộ giám sát ngoại lệ bản sao & `RM-15` `4/4` ca:** đã dựng bộ giám sát độc lập không hardcode pass, đạt đủ `4/4` tình huống kiểm thử cách ly: **`CA_1_TASK_TREO` (`rc=2`, `MISSING_SEAL_NO_BACKFILL`)**, **`CA_2_MAT_DAU_HIEU_MAY_WINDOWS` (`rc=3`, cả trước lẫn sau cutoff)**, **`CA_3_KICH_HOAT_TRUNG` (`rc=4`, `O_CREAT|O_EXCL` giữ nguyên SHA biên nhận gốc)**, **`CA_4_DOI_CHUNG_SACH` (`rc=0`, `0` báo động giả)**. Chạy chỉ đọc trên dữ liệu thật ngày `30/12` phát hiện trung thực `2` lỗ hổng log: `Pilot` thiếu trường `exit_code`/`runner_version` trong nhật ký (`task-4690, 4691, 4692`) và `task-4692` chạy `2` lượt ngày `30/12` (`18:57:33` theo lịch + `23:10:45` kiểm chứng bởi subagent `01f24769`, `write_once_intact=True`). Đã lập đề xuất canh ngoài máy Windows (`NOT_DEPLOYED`).
  4. **Hai phép kiểm bản sao tồn từ `V11403`:** (a) tác động `F-BT` sang `MT` trên model thật `vietnix` RO (`25` ngày Thứ Ba `<= 29/12`): `lstm_MT` `0` ảnh hưởng, nhưng **`meta-learning` đổi xác suất tới `0,263`** (`#1` đổi `4/25` hoặc `7/25`), **`xgboost` tới `0,235`** (`#1` đổi `8/25` hoặc `2/25`), xung đột `2` chiều với `ML-T1`; (b) diff phụ `S-DASH v1.3` (`c8e0835d96e76edc`, `NOT_DEPLOYED`, `web/` sạch) đạt **`21/21 ALL_TESTS_PASS`**.
- **Tồn đọng giữ nguyên:** **`26/26` mã `Mục 7.A` (`0` đóng)** · `5` mục quá hạn giữ hạn gốc (`FU-545`, `FU-496`, `FU-546`, `FU-493`, `FU-551`) · `2` mục đến hạn hôm nay `2026-12-31` (`FU-547`, `FU-550`).

### Bảng tóm tắt ngoại lệ hằng ngày (`31/12/2026 10:37 VN` & đối chiếu `30/12`)

| Chỉ số | Ngày `30/12/2026` (chu kỳ gần nhất) | Ngày `31/12/2026` (tại `10:37 VN`) | Ghi chú xử lý (Ai · Lúc nào) |
|---|---:|---:|---|
| Tổng tác vụ theo dõi | `13` | `13` | `7` daemon + `5` mốc `30/12` + `1` cổng `task-4825` |
| Đã đến giờ | `12` | `0` | `5` mốc `30/12` không chạy hôm nay (`LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY`) |
| Có biên nhận hợp lệ đủ `exit_code` | `9` (`4` `B-WAVE1` + `5` Mốc A–E) | `0` | `B-WAVE1` `6/45` ô hợp lệ tính đến hết `30/12` |
| Lỗi / Thiếu trường log / Chưa xác minh | **`3`** (`4690`, `4691`: `THIẾU_EXIT_CODE_TRONG_LOG`; `4692`: `ALERT_KICH_HOAT_TRUNG` + thiếu `exit_code`) | **`1` ngoại lệ kích hoạt** (**`task-4825`: `CLEARED`**, `CHƯA_XÁC_MINH` tự nổ) | **Agent Code + Owner:** kiểm/chốt cổng Retrain `03/01` trước **`31/12 19:20 VN`** (hạn `20:00`); bổ sung `exit_code` cho log Pilot ở lượt bảo trì sau |
| Chưa đến giờ *(tách riêng — không tính lỗi, không tính đạt)* | `1` (`task-4825`) | **`8`** (`7` daemon `15:18–18:57` + `task-4825` `19:20`) | Giữ máy dev bật; thiếu khóa trước cutoff ghi thiếu, cấm chạy bù |

---

## 2. Owner yêu cầu gì (nguyên văn)

- **2026-12-31 10:18:55 VN** (lời mở đầu): *«xem dùm anh tình hình hệ thống sáng nay em»*
- **Chỉ thị phản biện kèm theo cùng lượt (`2026-12-31 10:18:55 VN`):**
  - *«Việc ưu tiên cho Agent Code: kiểm đủ 13/13 task trước khi viết thêm báo cáo cải tiến.»*
  - *«Kiểm kê và đối soát từng task: ID, mục đích, máy chạy, mốc dự kiến, lần kích hoạt gần nhất, giờ kết thúc, mã thoát, biên nhận đầu ra và lần chạy kế tiếp. Phân rõ chưa đến giờ / đang chạy / xong hợp lệ / quá giờ không có biên nhận / lỗi / chưa xác minh. Lịch đã đặt hoặc log có dòng “start” không được tính là xong.»*
  - *«Bắt treo, chạy trùng và mất máy: Mỗi task có thời gian chạy tối đa và dấu hiệu còn hoạt động. Cảnh báo khi chạy quá giờ, thiếu biên nhận hoặc cùng một kỳ bị kích hoạt hai lần. Bộ giám sát không được chỉ nằm trên chính máy Windows: máy ngủ, mất mạng hay tắt thì nó cũng im. Trước mắt rà các lần sleep/reboot và đối chiếu với mốc bị hụt.»*
  - *«Dọn lịch có căn cứ: Phân task bắt buộc / giám sát / thử nghiệm / lịch cũ hoặc trùng. Không tạo lại vì UI hiện CLEARED, không xóa vì log trống. Với Shadow, thiếu khóa trước cutoff thì ghi thiếu, không tự chạy bù sau xổ.»*
  - *«Tiêu chí nhận việc: chỉ gọi là kiểm soát được khi có bảng 13/13 đối chiếu lịch với lần chạy thật, và đã thử trên bản sao ít nhất ba tình huống: task treo, mất dấu hiệu từ máy Windows, kích hoạt trùng. Các lượt Shadow tiếp tục giữ nguyên; không sửa lịch live hàng loạt chỉ để bảng trông sạch.»*

---

## 3. Đào bới / phát hiện

### 3.1. Đối chiếu ba lớp `§62` (`A60`)

| Lớp | Nội dung xác minh tại mốc `2026-12-31 10:40 VN` |
|---|---|
| **`OWNER_SAID`** | Yêu cầu xem tình hình sáng `31/12` và ưu tiên đối soát đủ `13/13` tác vụ + thử bản sao giám sát `≥ 3` tình huống lỗi trước khi viết thêm báo cáo cải tiến; giữ nguyên lịch live, không sửa hàng loạt. |
| **`CODE_DID`** | Đọc chỉ đọc `vietnix`, `srv2277540`, Windows Task Scheduler, Event Log `7` ngày, `powercfg /q`, `transcript.jsonl`, `b_wave1_run_log.jsonl`, `pilot_v2_1b_run_log.jsonl` và biên nhận thật; dựng bộ giám sát bản sao đạt `4/4 RM-15` (`CA_1=2`, `CA_2=3`, `CA_3=4`, `CA_4=0`); đo `F-BT→MT` trên model thật `vietnix` RO (`25` ngày T3); sinh diff phụ `S-DASH v1.3` (`21/21 ALL_TESTS_PASS`, `web/` sạch); phản biện mù độc lập `2` lượt (`PASS_WITH_NOTES`). |
| **`DOC_SAID`** | Sổ gốc duy nhất `Mục 7.A` cập nhật lên `26/26` mã (`0` đóng); bảng `B.1` đính chính sai lệch cũ về `"task-4496..4499 = CLEARED mơ hồ"` và tách `5` mốc `30/12` khỏi cột `ID ĐÃ HỦY`. |

### 3.2. Kiểm kê & đối soát đầu-cuối đủ `13/13` tác vụ

*(Chuẩn hóa theo `5` ghi chú phản biện độc lập Vòng 2: `Pilot` ghi trung thực `THIẾU_EXIT_CODE_TRONG_LOG`; `task-4692` giữ cảnh báo máy `ALERT_KICH_HOAT_TRUNG` kèm nguyên nhân; `score_summary_2026-12-30.json` ghi cả SHA-16 LF và RAW; thống nhất `4` nhãn phân loại.)*

| # | ID | Phân loại | Máy · Lịch VN (`Exact` · `MaxIter`) | `manage_task` (`10:19–10:20`) | `max_runtime` | Kích hoạt · Kết thúc gần nhất (`30/12`) | Mã thoát | Biên nhận đầu ra (SHA-16) | Trạng thái `30/12` | Trạng thái `31/12` (`10:37`) | Lần kế |
|---|---|---|---|---|---:|---|---|---|---|---|---|
| 1 | `task-4690` | `THỬ_NGHIỆM` | Dev · `18 15 * * *` (`false` · không) | `RUNNING` | `300s` | `15:18:30` → `15:20:29` | `LOG_MISSING_EXIT_CODE` | `receipts_v2_1b_official` MN (`9c183d77e66c4aa5`) | `THIẾU_EXIT_CODE_TRONG_LOG` | `CHƯA_ĐẾN_GIỜ` | `31/12 15:18` |
| 2 | `task-4496` | `BẮT_BUỘC` | Dev→`vietnix` RO · `44 15 * * *` (`true` · không) | `RUNNING` | `45s` | `15:44:00` → `15:44:11` | `0` | `B-WAVE1__2026-12-30__MN__seal.json` (`c19120ce1792b830`) | `XONG_HỢP_LỆ` | `CHƯA_ĐẾN_GIỜ` | `31/12 15:44` |
| 3 | `task-4691` | `THỬ_NGHIỆM` | Dev · `38 16,17 * * *` (`false` · không) | `RUNNING` | `300s` | `17:38:28` → `17:40:11` | `LOG_MISSING_EXIT_CODE` | `receipts_v2_1b_official` MB (`679626dd44a39a0e`) | `THIẾU_EXIT_CODE_TRONG_LOG` | `CHƯA_ĐẾN_GIỜ` | `31/12 16:38` |
| 4 | `task-4498` | `BẮT_BUỘC` | Dev→`vietnix` RO · `46 16,17 * * *` (`false` · không) | `RUNNING` | `90s` | `17:46:41` → `17:46:47` | `0` | `B-WAVE1__2026-12-30__MT__score_v1.json` (`a3de05b8c9ad542d`) | `XONG_HỢP_LỆ` | `CHƯA_ĐẾN_GIỜ` | `31/12 16:46` |
| 5 | `task-4497` | `BẮT_BUỘC` | Dev→`vietnix` RO · `57 16,17 * * *` (`true` · không) | `RUNNING` | `45s` | `17:57:00` → `17:57:06` | `0` | `B-WAVE1__2026-12-30__MB__seal.json` (`7058ddacf543f2bd`) | `XONG_HỢP_LỆ` | `CHƯA_ĐẾN_GIỜ` | `31/12 16:57` |
| 6 | `task-4499` | `BẮT_BUỘC` | Dev→`vietnix` RO · `52 18 * * *` (`false` · không) | `RUNNING` | `120s` | `18:52:09` → `18:52:21` | `0` | `B-WAVE1__2026-12-30__MB__score_v1.json` (`cd9d8cbc4560b805`) | `XONG_HỢP_LỆ` | `CHƯA_ĐẾN_GIỜ` | `31/12 18:52` |
| 7 | `task-4692` | `THỬ_NGHIỆM` | Dev · `57 18 * * *` (`false` · không) | `RUNNING` | `180s` | `18:57:28` → `18:57:36` *(+kiểm `23:10:45`)* | `LOG_MISSING_EXIT_CODE` | `score_summary_2026-12-30.json` (`7ffecf454595604d_lf` / `c146e52b050c5cf4_raw`) | `LỖI` (`ALERT_KICH_HOAT_TRUNG`, `2` lượt, `write_once_intact=True`) | `CHƯA_ĐẾN_GIỜ` | `31/12 18:57` |
| 8 | `task-5768` | `LỊCH_CŨ_HOẶC_TRÙNG` | Dev · `30 15 30 12 *` (không `MaxIter`) | `RUNNING` | `180s` | `15:30:19` → `15:31:00` | `0` | Nhật ký đối soát Mốc A | `XONG_HỢP_LỆ` | `LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY` | `2027-12-30` |
| 9 | `task-5769` | `LỊCH_CŨ_HOẶC_TRÙNG` | Dev · `46 15 30 12 *` (không `MaxIter`) | `RUNNING` | `180s` | `15:46:20` → `15:47:00` | `0` | Nhật ký đối soát Mốc B | `XONG_HỢP_LỆ` | `LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY` | `2027-12-30` |
| 10 | `task-5899` | `LỊCH_CŨ_HOẶC_TRÙNG` | Dev · `50 16 30 12 *` (không `MaxIter`) | `RUNNING` | `180s` | `16:50:34` → `16:51:00` | `0` | Nhật ký đối soát Mốc C | `XONG_HỢP_LỆ` | `LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY` | `2027-12-30` |
| 11 | `task-5900` | `LỊCH_CŨ_HOẶC_TRÙNG` | Dev · `50 17 30 12 *` (không `MaxIter`) | `RUNNING` | `180s` | `17:50:28` → `17:51:00` | `0` | Nhật ký đối soát Mốc D | `XONG_HỢP_LỆ` | `LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY` | `2027-12-30` |
| 12 | `task-5901` | `LỊCH_CŨ_HOẶC_TRÙNG` | Dev · `5 19 30 12 *` (không `MaxIter`) | `RUNNING` | `600s` | `19:05:04` → xuất `§35` | `0` | `goi_doi_chieu_ngay2_20261230.json` (`b9740c41ba17b3d7`) | `XONG_HỢP_LỆ` | `LỊCH_CŨ_KHÔNG_CHẠY_HÔM_NAY` | `2027-12-30` |
| 13 | **`task-4825`** | **`BẮT_BUỘC`** *(kiêm `GIÁM_SÁT`)* | Dev→`vietnix` RO · `20 19 31 12 *` (`IsDaemon=false`) | **`CLEARED`** | `300s` | *(chưa chạy)* | — | *(chưa đến giờ)* | `CHƯA_ĐẾN_GIỜ` | `CHƯA_ĐẾN_GIỜ` (**`CHƯA_XÁC_MINH`** tự nổ) | **`31/12 19:20`** |

- **Đối soát phụ trợ không góc khuất:**
  - **Windows Task Scheduler:** `Lottery-Hermes-Report-Watch` = `Disabled`; `LotteryAI-V11387-Shadow15-20261221` = `Disabled`.
  - **`vietnix`:** `lottery-scope15.timer` active (chạy đến `2027-01-04`, lượt gần nhất `31/12 08:28:00`, kế tiếp `15:44:02`).
  - **`srv2277540`:** `0` crontab, `0` timer liên quan, `0` tiến trình `SHADOW_V2 v2.2` ⇒ dừng hoàn toàn.
  - **Lịch sử Sleep/Wake/Reboot Windows (`7` ngày `24–31/12`):** `8` sự kiện nguồn điện đều rơi ngày `24/12` (`14:01–14:25 VN`); **`0` sự kiện ngủ/khởi động lại trong `25–31/12`**. Cấu hình `Balanced`: `AC Sleep=0s` (không ngủ), `DC Sleep=600s`, `Hibernate=0s`, `Allow wake timers=1`.
  - **Giải thích lỗ hổng log `29/12` & `score-day` Pilot:** dòng `auto-seal MN 29/12` thiếu trong `b_wave1_run_log.jsonl` vì ở bản runner `1.2.2` bước `backup_dir` báo lỗi sau khi đã ghi xong tệp `seal.json` lúc `15:44:14` (đã vá cùng ngày). `4` lượt `score-day` Pilot `29/12` gồm `1` lượt lịch + `3` lượt kiểm chứng/preflight; `2` lượt `30/12` gồm `18:57:33` theo lịch `task-4692` + `23:10:45` do subagent `01f24769` chạy kiểm chứng (không phải cron nổ đúp).

### 3.3. Tác động `F-BT` (`f0f2529c…`) sang `MT` trên model `vietnix` RO (`25` Thứ Ba `2026-07-14 .. 2026-12-29`)

- `lstm_MT`: **`0` ảnh hưởng** (mã không gọi `_get_cross_region_momentum`).
- `cross_region_momentum` đổi **`25/25` ngày**: `include_same_day_cross=False` (`max_abs_diff=0,106`, `mean_abs_diff=0,0226`) và `True` (`max_abs_diff=0,167`, `mean_abs_diff=0,0285`).
- Biến thiên xác suất & xếp hạng (mọi số WIN/LOSE trên `n=25` gắn nhãn **`CỬA_SỔ_CHỌN_CHỈ_THAM_CHIẾU`** theo `RM-03`/`RM-04`/`RM-18`, không dùng đổi production):
  - `meta-learning`: `max_prob_Δ=0,247` / **`0,263`**, đổi `#1 (BT)` **`4/25`** / **`7/25`**, đổi `Top-2 set` `10/25` / `15/25`.
  - `xgboost`: `max_prob_Δ=0,172` / **`0,235`**, đổi `#1 (BT)` **`8/25`** / **`2/25`**, đổi `Top-2 set` `11/25` / `12/25`.
  - `random-forest`: `max_prob_Δ=0,047` / `0,071`, đổi `#1 (BT)` `2/25` / `2/25`.
- Xung đột hunk **2 chiều** với `ML-T1` (`e3123c0e…`) tại `meta_data_collector` dòng `252–282` (`rc=1` cả hai thứ tự).

---

## 4. Hướng xử lý và vì sao chọn

1. **Tách rõ lớp trạng thái máy và nguyên nhân gốc:** không tự suy `exit_code=0` cho `Pilot`, không che giấu cờ `ALERT_KICH_HOAT_TRUNG` trên `task-4692`, và đánh dấu thẳng `task-4825 = CLEARED` (`CHƯA_XÁC_MINH`) để tránh lỡ hạn cổng Retrain `03/01` tối nay.
2. **Thiết kế giám sát 3 tầng (độc lập máy Windows):** Tầng 1 kiểm chuỗi `wakeup → ended_at → exit_code=0 → SHA receipt` + khóa `MISSING_SEAL_NO_BACKFILL`; Tầng 2 (`--verify-from-external`) đọc heartbeat một chiều ngoài máy Windows với `TTL=300s` + kiểm biên nhận `cutoff + 60s`; Tầng 3 xuất bảng ngoại lệ ngắn mỗi ngày.
3. **Không sửa hàng loạt lịch live và không tự áp bản vá:** chỉ báo đề xuất rõ ràng để Owner quyết: (a) xử lý `task-4825` trước `19:20 VN`, (b) dọn `5` lịch `30/12` đang treo, (c) bật canh ngoài máy trên `srv2277540` nếu muốn.

---

## 5. Đã làm gì

- Kiểm tra sáng `31/12` (RO `vietnix`, `srv2277540`, Task Scheduler, Event Log `7` ngày, `powercfg /q`).
- Xây dựng và chạy bộ giám sát ngoại lệ `bo_giam_sat_ngoai_le_13_tac_vu` (SHA-256 `6e95b467…`) cùng bộ kiểm `RM-15` `4/4` ca cách ly (`CA_1=2`, `CA_2=3`, `CA_3=4`, `CA_4=0`).
- Soạn tờ trình `DE_XUAT_CANH_NGOAI_MAY_WINDOWS_20261231.md` (`NOT_DEPLOYED`).
- Đo tác động `F-BT` sang `MT` trên `vietnix` RO (`25` ngày T3, `0` đụng `31/12`).
- Sinh diff phụ `S-DASH v1.3` (`patch_s_dash_v1_3_archived_waves_va_cua_so.diff`, SHA-256 LF `c8e0835d96e76edcd3915570c1373f5fd8848c3134e08d8f779d35cb16087ada`), kiểm lại đạt **`21/21 ALL_TESTS_PASS`**, `node --check 2/2 PASS`, `web/` sạch hoàn toàn.
- Chạy phản biện mù độc lập `2` vòng (`PASS_WITH_NOTES`, `hard_data_contradictions=[]`), đồng bộ `Mục 7.A` & `B.1`, nâng `4` mặt `V11404` (`§63`), đăng báo cáo công khai này.

---

## 6. Cổng kiểm

- **`RM-15` bộ giám sát ngoại lệ (`4/4 PASS`):** `CA_1_TASK_TREO` (`exit=2`, `ALERT_TASK_TREO`, `MISSING_SEAL_NO_BACKFILL`) · `CA_2_MAT_DAU_HIEU_MAY_WINDOWS` (`exit=3`, `age=1200s > 300s` & thiếu `MN:SEAL` sau cutoff) · `CA_3_KICH_HOAT_TRUNG` (`exit=4`, `ALERT_KICH_HOAT_TRUNG`, `O_CREAT|O_EXCL` `write_once_intact=True`) · `CA_4_DOI_CHUNG_SACH` (`exit=0`, `active_alerts=[]`, `not_yet_due_count=6`).
- **`S-DASH v1.3` (`NOT_DEPLOYED`):** `21/21 ALL_TESTS_PASS`, áp/gỡ sạch diff phụ `c8e0835d96e76edc` lên nền `v1.2`, `web/` nguyên trạng.
- **Cổng nội bộ dự án:** `SO_HIEU_V11404=KHOP` · `kiem_chong_roi_viec.py --kiem` (`26/26`, `0` đóng non) · `--doi-soat` báo cáo này (`0` bỏ sót) · `_v11062_nang_version.py --kiem` (`K1..K4`) · `_v11027_so_muc_quan_tri.py` · `_v10921_report_gate.py` (`V11404` & `V11400` đạt; toàn dải giữ đúng `13` bản thiếu lịch sử của `FU-551`).
- **Vệ sinh bảo mật:** `0` `.py` trong kho công khai · `0` IPv4 · `0` đường dẫn gốc máy chủ · `0` email · `0` khóa bí mật · `0` số dự đoán 2 chữ số `31/12` · `0` cụm từ bị cấm.

---

## 7. Vướng vấp

1. **Bộ đọc trạng thái lịch lúc đầu bỏ sót `manage_task status`:** lần chạy đầu của bộ giám sát chỉ đọc `manage_task list` nên báo nhầm cả `7` daemon là `CLEARED`. Đã sửa gốc để hợp nhất cả `list` và `status` theo `(created_at, step_index)` và không suy tác vụ vắng mặt trong `list` là `CLEARED`.
2. **Đường dẫn thật của `Pilot v2.1b` và `3` tên tệp khóa cũ:** phản biện mù Vòng 1 phát hiện đúng thư mục thật là `sandbox_pilot_c_prompt/runs/wave_20261229/`; riêng `chay_ung_vien_b_song_song` khớp nguyên SHA-16 `3fc5ff5cc3fd8237`, còn `3` tệp khóa cũ trong hướng dẫn có tên thực tế khác (`spec_b_wave1_locked_20261229.json`, `dang_ky_truoc_ma_tran_2x2_20261229.json`, `ket_qua_kiem_san_sang_b_wave1_20261229.json`).
3. **`pilot_v2_1b_run_log.jsonl` thiếu `exit_code` và `runner_version`:** bộ giám sát giữ nguyên cảnh báo trung thực, cần bổ sung ở lượt bảo trì sau (không sửa live giữa kỳ).
4. **Cổng dữ liệu `RM-01` máy dev:** manifest cục bộ cũ `~183,5` giờ, nên mọi phép kiểm `31/12` và `F-BT→MT` đều đọc thẳng `vietnix` RO (`RM-13`), không dùng DB cục bộ cũ.

---

## 8. Gỡ về

Phiên này **`0` sửa `web/`**, **`0` ghi/cài/restart VPS**, **`0` đổi lịch live**, **`0` đụng `B-WAVE1`**. Toàn bộ hiện vật mới nằm trong thư mục phiên `kiem_ke_13_tac_vu_va_giam_sat_20261231/` và diff phụ `S-DASH v1.3` độc lập — gỡ về chỉ cần `git revert` commit nội bộ `V11404` trên kho mã riêng (không chạm vận hành).

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã `Mục 7.A` (`0` đóng)

*(Giữ nguyên đầy đủ `26/26` mã, không rơi dòng; giữ hạn gốc `5` mục quá hạn và `2` mục đến hạn `2026-12-31`.)*

| Mã | Trạng thái (`31/12 10:40 VN`) | Ghi chú / Cổng đóng & Mốc kế tiếp |
|---|---|---|
| **F-KEY** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | Sáng `31/12` ĐẠT (`max_reasoning_tokens=5.991`, `0` `401/403`); chờ `D+7=02/01/2027` |
| **F-493** | `LINUX_LAB_PROVEN_ISOLATED_VM` (`NOT_DEPLOYED`) | **`QUÁ_HẠN 2026-12-19`** · phiếu cài riêng sau `03/01` |
| **F-539a** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | Sáng `31/12` sạch (`LR_30=6`, `quarantine=0`, `alerts=0`); chờ `D+3` sau xổ `31/12` & `D+7=04/01/2027` |
| **F-539b** | `ĐÃ_PHÁT_HIỆN` | Giữ DB gốc, sau `04/01/2027` |
| **F-539c** | `ĐÃ_PHÁT_HIỆN` | Giữ DB gốc, chốt `E2` Tết MB trước `04/02/2027` |
| **F-BT** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | Đã đo tác động `MT` (`meta max_prob_Δ=0,263`, xung đột `ML-T1`); chờ `D+3=01/01`, `D+7=05/01/2027` |
| **F-LOCK-MN** | `CO_CHU_DICH_V10781_E5` | `30/12` ĐẠT; `02/01` & `09/01` nghỉ theo chính sách |
| **F-PROMPT** | `ĐANG_CHẠY_V2_1B_OPUS` · `F-PROMPT-C v1.2` `NOT_DEPLOYED` | Sáng `31/12` `MN`: `2/3` AI `pick_count==1`; chờ duyệt khung đêm cài `F-PROMPT-C` |
| **F-ML** | `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` | Cờ hoãn `false`; **`task-4825` (`31/12 19:20`) đang `CLEARED`** — kiểm/chốt trước `20:00` |
| **F-TOTAL** | `ĐANG_ĐO_LIVE` (`6/45` `VALID_GATED_AB`) | Giữ nguyên `B-WAVE1` tới `12/01/2027`; đọc tổng kết `13–14/01/2027` |
| **F-545** | `ĐÃ_TRIỂN_KHAI` (`DEPLOYED_PENDING_LIVE_VERIFY`) | **`QUÁ_HẠN 2026-12-24`** · `31/12` `login_next=8`, `303=8`, `POST=0`; chờ `1` phiên thật `4` bước |
| **F-546/547** | `FU-546`: `ĐÃ_SỬA_BẢN_SAO` · `FU-547`: `ĐÃ_LẬP_PHƯƠNG_ÁN_TÁCH_4_MỤC` | **`FU-546 QUÁ_HẠN 2026-12-26`** · **`FU-547 ĐẾN_HẠN 2026-12-31`** |
| **F-496** | `QUÁ_HẠN / CHƯA_XÁC_MINH` | **`QUÁ_HẠN 24/12 & 28/12`** · chờ đối chiếu `7` trang thật |
| **F-GON** | `ĐÃ_PHÁT_HIỆN` (`RM-20`, `0` xóa) | Trình duyệt lô sau `08/01/2027` |
| **F-QT** | Chỉ mục `V11404` · Sidecar `v1.2` `NOT_DEPLOYED` | **`FU-551` (`QUÁ_HẠN 2026-12-26`)**: chờ quyền `push` kho mã & `12` báo cáo cũ · **`FU-550` (`ĐẾN_HẠN 2026-12-31`)**: rút lại `V10925` · **`QD-056 D2` / `H0018/H0020/H0021` (`QUÁ_HẠN 2026-12-29`)** |
| **S-HT** | Diễn tập DB + sao lưu RO | Xuất gói lịch sử `v2.2` `<= 12/01/2027`; hạn VPS `15/01/2027` |
| **S-KEY** | `CHƯA_ĐỦ_D3_D7_DO_V2_2_DỪNG_Ở_3_15` | Chờ quyết đóng sổ `v2.2` |
| **S-PROMPT** | `LƯU_TRỮ_LỊCH_SỬ_V2_2` | Chuyển đo prompt mới sang `F-PROMPT` |
| **S-ML** | `LƯU_TRỮ_LỊCH_SỬ_V2_2` | Không trộn vào `B-WAVE1` |
| **S-LIVE** | `DỪNG_SỚM_KHÔNG_CHỌN_LAM_ỨNG_VIÊN` | Xuất gói `S-HIST` `<= 12/01/2027` |
| **S-DEV** | `ĐÃ_ĐỐI_SOÁT_13_13 + RM-15_4_4_PASS` | Xử lý `task-4825` (`CLEARED`) trước `19:20`; xin duyệt dọn `5` lịch `30/12`; đề xuất canh ngoài máy `NOT_DEPLOYED` |
| **S-TOTALVAR** | `ĐÃ_SỬA_BẢN_SAO` | Giữ đo tách riêng sau `12/01/2027` |
| **S-DASH** | `ĐÃ_SỬA_BẢN_SAO` (`v1.3` diff phụ `c8e0835d…`, `21/21`) | `NOT_DEPLOYED`; chờ duyệt ảnh & khung đêm riêng |
| **S-HIST** | `TÁCH_2_GÓI` | Xuất `v2.2` `<= 12/01/2027`; tổng kết `B-WAVE1` sau `12/01/2027` |
| **S-EVAL1** | `ĐANG_THU_THẬP` (`V11404` `PASS_WITH_NOTES`) | Chốt đọc `B-WAVE1` `13–14/01/2027` |
| **S1-REF** | `BLOCKED` | Không nới quyền thư mục máy chủ |

TanPhatAI cần làm: kiểm độc lập bảng `13/13` tác vụ và `4/4` ca `RM-15` của bộ giám sát (`evidence/`), rà cảnh báo `task-4825 CLEARED` trước `31/12 19:20 VN` và tác động `F-BT→MT` (`max_prob_Δ=0,263`), xác nhận `S-DASH v1.3` (`21/21`), và giữ đủ `26/26` mã (`0` đóng) gồm `FU-551`, `FU-550`, `FU-547`.
