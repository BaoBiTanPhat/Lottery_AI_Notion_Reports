# REPORT_V11403 — Đội song song A–F: vá bản sao `F-BT` MN, cổng Retrain `03/01` + phục hồi `28/28`, vá POSIX `0700` sidecar Linux, giải phẫu `100/788` `B0 ≠ A_LIVE` & `58 vs 61`, `3/3` thứ tự vá `F-PROMPT-C v1.2`, `S-DASH v1.3` `B-WAVE1` & sửa chỉ mục công khai

> **Tầng kết luận (`RM-12`):** `REPORT_PROVEN` · **`0` deploy live** · **`0` sửa `web/`** · **`0` ghi/restart `vietnix`** · **`\$0,00` API trả phí mới** · **`0` push kho mã** · Phản biện độc lập 2 lượt: **`PASS_WITH_NOTES`** (`contradictions=[]`, `0/14` tệp vi phạm bảo mật).
> **Cảnh báo `RM-01`:** `artifacts/live_sync/latest_manifest.json` máy dev cũ **`~174` giờ** (`2026-12-23T19:05:03+07:00`, ngưỡng `6h`). Đội A & B đọc chỉ đọc (`mode=ro`, `PRAGMA query_only=ON`) trực tiếp trên `vietnix`; không dùng manifest cũ để đóng `RM-01` hay `QD-056`.

## Bảng kết quả thật `FINAL A vs Shadow` (`6/45` ô đã chấm `29–30/12`, `31/12` chưa tới `15:44 VN`)

*Tách rõ các luồng đo: **`B-WAVE1`** (`6/45` ô live dưới đây; `0` ô thiếu/lỗi, mẫu số khóa **`BT 6/6`**, **`ST 4/6` `MT+MB`** do `MN` chỉ khóa BT1 `id=492, 495`); **replay `2×2`** (tách riêng, `3/40` BT); **Pilot `v2.1b`** (`REGIME_1` `n=5` `Opus`, `5/82`, `gpt-oss` `PAUSED`); **`SV2-WAVE1` (`v2.2`)** (`DỪNG_SỚM_3_15`, `9` ô `26–28/12`, lưu trữ riêng — không cộng gộp).*

| Ô (Ngày · Miền) | Đuôi trúng `w` (sau `F-BT`) | Khóa (BT/ST) | `A_LIVE` = `B0` = `A_FIX` | `B1_D6_CAP40` | `B2_EQ_ELIG` = `B2_FIX` | `B3_CNT_S1` |
|---|---:|:---:|---|---|---|---|
| `2026-12-29 MN` | `26` | T / **F** | `81,10` (`0/0`) | `45,13` (`0/0`) | `81,10` (`0/0`) | `10,81` (`0/0`) |
| `2026-12-29 MT` | `28` | T / T | `24,18` (`0/1`) | `18,24` (`1/1`) | `24,18` (`0/1`) | `24,82` (`0/0`) |
| `2026-12-29 MB` | `24` | T / T | `83,10` (`0/0`) | `52,83` (`0/0`) | `83,33` (`0/0`) | `33,83` (`0/0`) |
| `2026-12-30 MN` | `43` | T / **F** | `75,45` (`1/2`) | `45,75` (`1/2`) | `75,45` (`1/2`) | `75,45` (`1/2`) |
| `2026-12-30 MT` | `31` | T / T | `76,38` (`1/1`) | `38,76` (`0/1`) | `76,82` (`1/1`) | `76,82` (`1/1`) |
| `2026-12-30 MB` | `23` | T / T | `44,91` (`1/1`) | `91,44` (`0/1`) | `44,91` (`1/1`) | `44,31` (`1/1`) |
| **Tổng `6` ô** | HG BT `1,75` · ST≥1 `2,9747` (khóa `4`: `1,8428`) | `6/6` · `4/6` | **BT `3/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `2/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `3/6`** · ST≥1 `4/6` (khóa **`3/4`**) | **BT `3/6`** · ST≥1 `3/6` (khóa **`2/4`**) |

*(Nguồn biên nhận: `live_b/2026-12-{29,30}/`, `OP-GAP-01 v1.1`: `6/45 VALID_GATED_AB`, `0` cách ly, `39` chưa tới giờ khóa. `RM-04`: chưa đủ mẫu kết luận thắng/thua.)*

---

## 1. Tóm tắt

`V11403` triển khai **`6` đội song song (A–F)** theo chỉ thị tự chủ trên bản sao (`NOT_DEPLOYED` cho mọi phiếu vá):
- **Đội A (`F-BT` MN đồng bộ):** lập `patch_f_bt_bo_sung_dong_bo_ml_mn_20261231.diff` (`f0f2529c…`, `+4/-1` dòng) + phiếu `6` mục; tái tạo RAM `meta_training_MN.csv` `211/740 → 0/537` (`label_hit_changed_count=165`) & `lstm_data_MN.npz` `791/2.928 → 0/2.137`, train-serve parity `7/7` ô `0.0`.
- **Đội B (Cổng Retrain `03/01`):** RO `vietnix` `01:07:41 VN` giữ **`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`** (cờ hoãn vẫn `false`, **chưa có TTL tự hết hạn** → bắt buộc gỡ đêm `09/01` nếu áp `B`); diễn tập phục hồi `28/28` artifact máy dev (`228,91ms`, `RM-15` chặn sửa `1` byte).
- **Đội C (POSIX `0700/0600` sidecar Linux):** bắt lỗi thật **`provenance_prompts/` = `0o755`** trên VM cách ly `srv2277540`, vá `1` dòng (`9961a2b9… → 326e8113…`) và kiểm lại **`all_dirs_0700=True`, `all_files_0600=True`, `overall_pass=True`**, `shadow_v2_untouched=True`, `5/5` copy-hooks `max_diff=0.0` (`DX-TRUY-NGUON v1.2`).
- **Đội D (`100/788`, `58 vs 61`, `22` mục kế thừa):** phân loại đủ **`100/100`** gói sạch `B0 ≠ A_LIVE` (`unclassified=0`), chốt lát đối chứng đồng nhất `100%` (`135/135` `15/11–29/12`, `299/299` `MT+MB`), chuẩn hóa `58 vs 61` (`ranked[:10]` tại `main.py:10692–10702`; `'37'` `30/12 MT` trúng bị rơi `0,0007`), bổ sung `luat_nao_chay · nhanh_nao · doi_dau_ra_nao` cho `22/22` mục kế thừa.
- **Đội E–F (`3/3` thứ tự vá, `S-DASH v1.3` & sửa chỉ mục công khai):** `F-PROMPT-C v1.2` đạt đủ **`3/3` thứ tự vá** với `Nhánh B` & `F-BT`; bản sao `S-DASH v1.3` đọc mặc định `B-WAVE1` (`6` ô) tách riêng `SV2-WAVE1` (`9` ô `DỪNG_SỚM_3_15`, chặn gộp chéo `CROSS_WAVE_POOLING_BLOCKED`), **`17/17 ALL_TESTS_PASS`**, **`DRY_RUN_PASS`**; đồng bộ `FOLLOW_UP_TRACKER.md` (`### FU-545`) và chạy **`_v11083_sinh_dieu_huong.py`** sửa dứt điểm `LATEST_REPORT.json` / `NEXT_ACTION.md` trễ từ `V11400`.

## 2. Owner yêu cầu (nguyên văn)

- **`OWNER_SAID` (`2026-12-31 00:58:10 VN`):** *«Anh nghỉ đi, không cần duyệt gì ngay lúc này. Em đã đối chiếu V11402. Chốt lượt này: đã tìm được lỗi thật ở gốc MN, chưa có căn cứ đổi công thức FINAL, và việc cần ưu tiên nhất là cổng retrain 03/01.»*
- **Trọng tâm khối `# CHỈ THỊ TỔNG LỰC — AGENT CODE CHỊU TRÁCH NHIỆM ĐẾN KHI CÓ BẰNG CHỨNG`:** chia đội song song A–F tự chủ xử lý trên bản sao, bắt lỗi chỉ mục công khai `LATEST_REPORT.json` trỏ `V11400` / `NEXT_ACTION.md` ghi `FU-545` chưa cài, kiểm POSIX thật cho sidecar, làm rõ `100/788` `B0 ≠ A_LIVE` & `58 vs 61`, tương thích thứ tự vá `B ↔ F-PROMPT-C`, `S-DASH` đọc đúng `B-WAVE1`, giữ nguyên `26/26` mã (`0` đóng) và `FU-551` tường minh.

## 3. Đào bới / phát hiện

### 3.1. `CODE_DID` — Đội A, B, C (RO `vietnix` & Lab `/tmp` `srv2277540`)

- **Đội A — Quét `2.388` dòng năm 2026, `7/7` ô `FU-539b/c` & đồng bộ `F-BT` MN (`NOT_DEPLOYED`):**
  - `lottery_results` năm 2026: `0` bad JSON, `0` giải rỗng, `0` lệch đài theo thứ, `0` trùng, `lottery_results_quarantine` rỗng `{}`; `id=31` (`2026-01-01 MB`) thiếu GĐB; `4` ngày Tết `MB` nghỉ (`16–19/02`); **`364/364` ngày** có `rowid` trong ngày khác `(region ASC, station ASC)`; schema không có cột `source`/`updated_at` (`RM-02`). Đã truy vết tầm ảnh hưởng `7/7` ô `FU-539b/c` (giữ nguyên DB, không sửa).
  - **Lỗ hổng duy nhất còn sót trong pipeline ML sống `vietnix`:** `meta_data_collector._get_cross_region_momentum` (`L261`) chưa lọc `is_excluded_play_station` (*label-definition mismatch*, **không** phải rò rỉ tương lai).
  - Bản vá `+4/-1` dòng (`f0f2529c24588cae`, `meta_data_collector.py` `38342e00… → e05d3537…`): đóng góp *Bến Tre* T3 `13/13 → 0/13` (ngày `MT` `LIMIT 70` đổi `25/25` ngày `max_abs_diff=0,143`; `MN/MB` `0,0`). Tái tạo RAM: `meta_training_MN.csv` **`211/740 (28,51%) → 0/537 (0,0%)`** (`label_hit_changed_count=165`, đính chính `RM-11` thay số `158` cũ; tổng dương T3 `740 → 533` `Δ=207` do tập top-40 xê dịch `4` cặp) và `lstm_data_MN.npz` **`791/2.928 (27,02%) → 0/2.137 (0,0%)`**; parity `7/7` ô `0.0`. *Cảnh báo xung đột hunk `meta_data_collector.py:252-282` với `ML-T1` — không gộp chung đêm cài.*
- **Đội B — Cổng Retrain `03/01`, phễu `16` lượt & diễn tập phục hồi `28/28`:**
  - RO `vietnix` `2026-12-31T01:07:41+07:00`: **`live_job_currently_paused_on_vps = false`** (**chưa hoãn**), `decision = HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`, `28/28` live `2da443c2887ca9aa` ≠ checkpoint `20261227_020000__pre_retrain` `87b9de72d1e4a38b`, `cron 06:30` bật. **Cảnh báo:** `patch_fu493_pause_caller.diff` **chưa có TTL tự hết hạn** — nếu áp `B` đêm `31/12` bắt buộc gỡ cờ đêm `2027-01-09 22:48–23:27 VN` trước kỳ `10/01 02:00` (`age=14,00d`).
  - Phễu `16` lượt `27–30/12` (`48/48` khớp DB): `pred_top2` `xgb 9/32`, `rf 13/32`, `meta 13/32`, `lstm 8/32` (`mb_rerun_post_mt_4`: `0/8`). Giữ `TOP_N_LUC_HOC=30`, chưa bật lại `MT rerun` (`V10766`).
  - Diễn tập phục hồi `28/28` artifact máy dev (`tempfile.TemporaryDirectory`, `0` chạm `vietnix`): `228,91 ms`, khớp `28/28` SHA, `RM-15` chặn sửa `1` byte.
- **Đội C — Kiểm POSIX thật trên `srv2277540` & `5/5` copy-hooks (`NOT_DEPLOYED`):**
  - Bắt được lỗi thật: **`provenance_prompts/` = `0o755`** (do `Path.mkdir(parents=True, mode=0o700)` áp `0o777 & ~umask` cho thư mục cha trung gian). Vá tối thiểu `1` dòng trong `provenance_sidecar_ung_vien.py` (`9961a2b9… → 326e8113…`) rồi kiểm lại trên `/tmp/lab_dx_truy_nguon_20261231`: **`all_dirs_0700=True`, `all_files_0600=True`, `overall_pass=True`**, redaction `8/8`, retention `90d/365d/cap`, fail-open thật bằng `nobody` (`euid=65534` `EACCES`), `shadow_v2_untouched=True` (`/var/lib` `84` tệp `349d608f…`, `/opt` `2.614` tệp `7477fcac…`), `cleanup_verified=True`, `5/5` copy-hooks `max_diff=0.0`.

### 3.2. `DOC_SAID` — Đội D (`100/788`, `58 vs 61`, `22` mục) & Đội E–F (`3/3` thứ tự vá, `S-DASH v1.3`, chỉ mục công khai)

- **Đội D — Giải phẫu `100/100` gói sạch `B0 ≠ A_LIVE` (`unclassified_count=0`):**
  - `0/100` do đổi roster/trọng số; **`100/100`** do lớp ghi đè hậu xếp hạng (`2026-06-01..2026-11-14`): `81` pre-`V10917` (`MB 31, MT 29, MN 21`) + `19` post-`V10917` `MN` (`W1=16, W2=3`, `V10640`). Lưu ý bẫy `if/elif` ở `chay_ung_vien_b_song_song.py:450-459` gán nhầm `5/19` ô MN vào `AFTER_STAGE1_OR_STAGE2_PP1`.
  - **Lát đối chứng đồng nhất `100%` (`B0 == A_LIVE`):** cả `3` miền **`2026-11-15..2026-12-29` = `135/135`** (`129/129` bỏ T7 MN); `MT+MB` sau `01/08` = **`299/299`** gói sạch.
  - **`58 vs 61`:** truy đúng `main.py:10366, 10692–10693, 10700, 10702` — cắt cứng `ranked[:10]`. `3` số `top2` của `combo-super` bị rơi trên `6` ô live: `29/12 MT '53'` (trượt), **`30/12 MT '37'` (TRÚNG `F-BT`, hụt `0,0007`!)**, `30/12 MB '74'` (trượt). Trên `428` ô `CỬA_SỔ_CHỌN`, cắt thuần `ranked[:10]` rơi `1.216` số (`406` trúng `F-BT` trên `232/428` ô). Khóa quy ước: **`U_eligible_raw` cho GỐC, `U_bundle_scored` cho NGỌN `TOTAL`**.
  - `6` ô live (`BT`): `3` `TRUNG_DUNG_HANG`, `3` `CO_SO_NHUNG_XEP_THAP`; `4` cặp hòa điểm (không chạm top-2); `0` cộng đúp `F-PROMPT-C`; **`22/22` mục kế thừa** đã gắn rõ `luat_nao_chay · nhanh_nao · doi_dau_ra_nao`.
- **Đội E–F — `3/3` thứ tự vá & `S-DASH v1.3` (`NOT_DEPLOYED`):**
  - `F-PROMPT-C v1.2`: đạt **`3/3` thứ tự vá** trên bản sao `vietnix` sống (`Thứ tự 1` `8a9a9040→169abe23`, `Thứ tự 2` sau `B` `f127fd44→d1f78d89`, `Thứ tự 3` `B → F-BT f0f2529c… → F-PROMPT-C`), `py_compile=True`, unit checks đạt, rollback exact `4/4` SHA-256.
  - **`S-DASH v1.3`:** đọc mặc định `B-WAVE1` (`live_b/`, `6` ô, cổng `OP-GAP-01` + sau giờ xổ), tách riêng `archived_waves["SV2-WAVE1"]` (`9` ô `DỪNG_SỚM_3_15`, chặn gộp chéo `CROSS_WAVE_POOLING_BLOCKED`), **`17/17 ALL_TESTS_PASS`**, **`DRY_RUN_PASS`**, `node --check 2/2`, `0` gọi `--push-vietnix`. *Lưu ý: `patch_s_dash_admin_shadow.diff` (`e6329165…`) vẫn là diff `v1.2`, cần diff phụ hiển thị `archived_waves` live & đổi cửa sổ `29/12–12/01` trước đêm cài.*
  - **Sửa lỗi chỉ mục công khai:** trước `V11403`, `LATEST_REPORT.json` trỏ `V11400` (`27/12 21:18:10`), `NEXT_ACTION.md` & `FOLLOW_UP_TRACKER.md` ghi `FU-545 = READY_NOT_DEPLOYED`. Đã đồng bộ `### FU-545` (`DEPLOYED_PENDING_LIVE_VERIFY`, giữ nguyên hạn `2026-12-24`; thống nhất cả ghi chú hạn ở `Mục 7.A` về `2026-12-24`) và chạy `_v11083_sinh_dieu_huong.py` sinh lại đủ `4` tệp điều hướng.

## 4. Hướng xử lý và vì sao

1. **Giữ nguyên đường sinh số `FINAL A` trong đợt đo:** chưa đổi `TOP_N_LUC_HOC=30`, chưa bật lại `MT rerun` (`V10766`), không nâng `B1` (`2/6` vs `3/6` BT).
2. **Ưu tiên số 1 tối nay (`31/12 19:20 VN`):** `task-4825` đọc lại cổng retrain `03/01` — nếu vẫn thiếu `A2`, chỉ trình duy nhất phương án **B hoãn đúng `1` kỳ `03/01`** (nhớ gỡ tay đêm `09/01`).
3. **Các bản vá đi phiếu riêng (`NOT_DEPLOYED`):** `F-PROMPT-C v1.2` (đã thử `3/3` thứ tự vá), đồng bộ `F-BT` MN (không gộp `ML-T1`), `FU-493-CORE` (sau `03/01`, rebase bắt buộc), `DX-TRUY-NGUON v1.2` (đã qua POSIX Linux thật), `S-DASH v1.3` (cần diff phụ `archived_waves`/cửa sổ `29/12–12/01` trước khi cài).

## 5. Đã làm gì

- Chạy song song `6` đội (`5` JSON kết quả `ket_qua_doi_a..e_f` + `1` JSON phản biện `ket_qua_doi_f_phan_bien_doc_lap_20261231.json`, `0` `.py` trong `evidence/`).
- Vá `1` dòng POSIX trên bản sao `provenance_sidecar_ung_vien.py` (`326e8113…`) + tạo `patch_f_bt_bo_sung_dong_bo_ml_mn_20261231.diff` (`f0f2529c…`) + phiếu `6` mục `F-BT` (đã sửa `RM-11` `158 → 165`).
- Nâng `F-PROMPT-C v1.2`, `DX-TRUY-NGUON v1.2`, `S-DASH v1.3` (`17/17`, `DRY_RUN_PASS`).
- Đồng bộ `FOLLOW_UP_TRACKER.md` (`### FU-545`), `Mục 7.A` (`26/26`, `0` đóng), `SO_TUONG_TAC_OWNER.md`, nâng `V11403` `4` mặt (`seq → 715`), đính trỏ `## 39` trong `REPORT_V11400.md`, và chạy **`_v11083_sinh_dieu_huong.py`**.

## 6. Cổng kiểm

- **Phản biện độc lập 2 lượt:** **`PASS_WITH_NOTES`**, `contradictions=[]`, `0/14` tệp vi phạm bảo mật.
- **Bảo toàn:** `4/4` SHA khóa `B-WAVE1` khớp, `web/` sạch, `shadow_v2` `srv2277540` nguyên vẹn (`84` & `2.614` tệp), `0` push kho mã.
- **Cổng kho & chỉ mục:** `_v11083_sinh_dieu_huong.py --thu`, `kiem_chong_roi_viec.py --kiem` & `--doi-soat` (`V11403`/`V11400`), `_v11062_nang_version.py --kiem`, `_v11027_so_muc_quan_tri.py`, `_v10921_report_gate.py`, `cong_git_commit.py`.

## 7. Vướng vấp

- Manifest local cũ `~174h` (`RM-01`) — đã đọc `vietnix` RO thay thế.
- `provenance_prompts/` bị `0o755` ở lần test POSIX đầu — đã vá `1` dòng & kiểm lại đạt `0o700`.
- `patch_f_bt_bo_sung_dong_bo_ml_mn_20261231.diff` xung đột hunk `meta_data_collector.py:252-282` với `ML-T1`; `patch_fu493_pause_caller.diff` chưa có TTL tự hết hạn; `patch_s_dash_admin_shadow.diff` cần diff phụ cho `archived_waves` & cửa sổ `29/12–12/01`.
- Ghi nhận `1` lỗi nhỏ `RM-11` (`158` vs `165` trong phiếu `F-BT`) — đã đính chính về `165`.

## 8. Gỡ về

- `V11403` không sửa `web/`, không ghi `vietnix`, không push kho mã. Lab `/tmp/lab_dx_truy_nguon_20261231` trên `srv2277540` đã xóa sạch (`cleanup_verified=True`). Cả `4` phiếu ứng viên giữ tầng **`NOT_DEPLOYED`** kèm quy trình quay lui `1` bước.

## 9. Theo dõi tiếp (`26/26` mã `Mục 7.A`, `0` đóng + `FU-551` tường minh)

- **`FINAL` (`15` mã):** `F-KEY` (`D+7=02/01`), `F-493` (**`QUÁ_HẠN 2026-12-19`**, `PROVEN_ON_POSIX`, phiếu sau `03/01`), `F-539a` (`D+3=31/12`, `D+7=04/01`), `F-539b`, `F-539c`, `F-BT` (`D+3=01/01`, `D+7=05/01`, phiếu bổ sung `f0f2529c…` `NOT_DEPLOYED`), `F-LOCK-MN` (`31/12`; `02/01, 09/01` nghỉ `V10781 E5`), `F-PROMPT` (`F-PROMPT-C v1.2` `3/3` thứ tự vá `NOT_DEPLOYED`; `Pilot v1.4` `5/82`), `F-ML` (`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`, `task-4825` `31/12 19:20`), `F-TOTAL` (`6/45`, `100/100` `B0≠A_LIVE`, `58 vs 61`, `22/22` kế thừa), `F-545` (**`QUÁ_HẠN 2026-12-24`**, `DEPLOYED_PENDING_LIVE_VERIFY`, đã đồng bộ tracker/`NEXT_ACTION.md`), `F-546/547` (`FU-546` **`QUÁ_HẠN 2026-12-26`**; `FU-547` **`2026-12-31`** `MEASURED_BUT_NOT_FIXED`, đã lập phương án `4` mục), `F-496` (**`QUÁ_HẠN 2026-12-24 / 2026-12-28`**), `F-GON` (sau `08/01/2027`), `F-QT` (**`FU-551` `QUÁ_HẠN 2026-12-26`** — chờ quyền push kho mã riêng sau `7ea8315` + quyền đăng `12` BC cũ & `FU-550` đến hạn **`31/12`**; `QD-056 D2`/`H0018..21` **`QUÁ_HẠN 2026-12-29`**; `DX-TRUY-NGUON v1.2`).
- **`SHADOW` (`11` mã):** `S-HT` (`<=12/01/2027`), `S-KEY`, `S-PROMPT`, `S-ML`, `S-LIVE`, `S-DEV` (`31/12 15:18..19:20`), `S-TOTALVAR`, `S-DASH` (`v1.3` `17/17`, `DRY_RUN_PASS`, `NOT_DEPLOYED`), `S-HIST` (`<=12/01/2027`), `S-EVAL1` (`12–14/01/2027`), `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm chéo `REPORT_V11403.md` cùng `6` JSON trong `evidence/`, xác nhận `LATEST_REPORT.json` & `NEXT_ACTION.md` đã đồng bộ đúng `V11403` và `FU-545 = DEPLOYED_PENDING_LIVE_VERIFY` (hạn `2026-12-24`), đối chiếu bản vá `1` dòng POSIX sidecar `326e8113…`, cảnh báo `F-BT ↔ ML-T1` & không có TTL của `Nhánh B`, và giữ nguyên `26/26` mã (`0` đóng) + `FU-551` tường minh.
