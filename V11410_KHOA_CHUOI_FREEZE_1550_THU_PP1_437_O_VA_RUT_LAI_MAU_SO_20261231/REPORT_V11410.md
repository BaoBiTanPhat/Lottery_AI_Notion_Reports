# V11410 — Khóa chuỗi `seal 15:36 → freeze 15:50 → score 16:48` cho ô live đầu tiên `2027-01-01 MN`, Thử cơ chế đếm `PP-1` (`cứu vs mất` trên `437` ô) & Rút lại mẫu số liên miền (`PRJ-RETRACTION-001`)

> **Thời điểm:** `2026-12-31 23:57 VN` · **Chi phí API trả phí:** `\$0,00` · **Biên giới:** `Vietnix Final A` 100% chỉ đọc (`0` sửa `web/`, `0` ghi đĩa, `0` restart) · `srv2277540` chỉ đồng bộ `1` tệp code (`7d2c84ff…`, `gen_out=0`, `crontab=0`, `0` lịch lặp, `/opt/shadow-v2/` nguyên vẹn `9` biên nhận) · `4/4` khóa `B-WAVE1` nguyên vẹn · `0` `git push` kho mã nội bộ.
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

---

## 1. Tóm tắt — Trả lời `6` câu hỏi hằng ngày

1. **Tìm ra gì?**
   - Phát hiện **`3` lỗi âm thầm** trước ô live đầu tiên `2027-01-01 MN` của `Hermes v3.1`: (a) lịch gộp `freeze-and-score` lúc `16:48` (sau xổ `16:15`) sẽ tự gắn `CAPTURED_AT_OR_AFTER_DRAW`; (b) `van_hanh_hermes_v31_mot_o_live.py` đọc sai tên khóa `st_evidence_tier`/`lock_proof` thay vì `evidence_tier_bt`/`evidence_tier_st` của `shadow_v2_exporter.py` v2.2; (c) `score_paired_hermes_v31_vs_final_a` thiếu tách `bt_official_eligible` và có thể ghi `rescued_vs_a`/`lost_vs_a` từ `st_all` dù `ST` thiếu khóa 2 số. *(Vá thêm lỗi chuyển đổi `res_raw['stations'] -> rows`.)*
   - **`PP-1` live đang tắt trên thực tế:** `0/126` lần kích hoạt ở `W_126`, `0/9` ở `W_9` (lần cuối `2026-09-19 MN`, `bundle id=914`) vì `4` ML thuần không bao giờ phát marker, `combo-super` `806/809 SKIP`, `[DIVERSITY-V10.5]` ngưng ghi DB `03/12/2026` (`3<4` AI), `[DIVERSITY-V10.5-SWAP]` đã gỡ `03/12/2026`. Phát hiện thêm lỗi đếm trùng `model_name` ở **`10` ca** lịch sử (`main.py:10289`).
   - **Truy rõ nguyên nhân `6` ngày thiếu/fallback `MT` (`153d`):** đặc biệt **`2026-08-28`** là lỗi thật (`fallback` đặt `attempt_marker=1` rồi bị `B-STRICT` chặn, sau đó khi `MN` xong lúc `16:43:09`, `ai_chain` bị `[AI_ONCE_DAILY_BLOCK]` chặn tiếp dù chưa gọi AI nào); `11–13/08` lỡ tick `16:55` `t10_chot` (`12/08` có `database is locked`).
   - **Kiểm `RO` `patch_fu493_pause_caller.diff`:** bản gốc áp vào `vietnix` `rc=0` nhưng lệch dòng (`scheduler.py +72`, `main.py +14`); `hold_flag=False` ở cả `4/4` đường; `3/3` tệp live có **`0` tham chiếu** tới `.retrain_pause_owner_hold`.
2. **Đã thử gì?**
   - Kiểm `RM-15` `3` kịch bản (`Ca A`, `Ca B`, `Ca C`) cho bản vá `Hermes v3.1` + chạy hồi quy `kiem_thu_hermes_v31_toan_dien.py` (`PASS`).
   - Ma trận `6` biến thể `PP1_V0..V5` trên `437` ô (`W_126`, `W_302`, `W_9`, đủ `1.211` dòng ngoài Top-10) + kiểm phụ bật `PP-1` trên `MT` (`V10749`).
   - Kiểm `git apply --check -v` bản gốc và bản rebase `patch_fu493_pause_caller_rebased_post_f539a.diff` (`NOT_DEPLOYED`) trên đúng mã live `vietnix` trong thư mục tạm Windows (đã xóa sạch).
3. **Cứu ca nào?**
   - `PP1_V4_NO_AI_ECHO_GE3_F85`: trên `W_126` cứu BT `2026-12-11 MB id=1416` (`['66','19']→['61','66']`) và cứu `ST_off` `2026-12-12 MB id=1422` (`['71','73']→['71','08']`); trên `W_302` `+7` cứu BT / `+1` cứu `ST_off`.
   - `PP1_V5_NO_AI_ECHO_PROG_F75`: trên `W_126` cứu BT `11/12 MB`, `13/12 MB`, `26/12 MB` và cứu `ST_off` `12/12 MB`, `23/12 MB`.
   - Riêng **`2026-12-31 MN id=1532`**: `PP-1` không cứu được kể cả khi nhân `'13'` với `0,00` (`['23','96']` vẫn `0/2`).
4. **Mất ca nào?**
   - `PP1_V1_RAW_OE_GE3_F85`: trên `W_126` mất BT `2026-11-30 MB id=1350` (`['93','12']→['12','16']`, `BT 1→0, ST_all 1→0`, **`DENY`**); trên `W_302` mất `1` BT và `2` `ST_off`.
   - `PP1_V5_NO_AI_ECHO_PROG_F75`: trên `W_9` mất BT **`2026-12-30 MB id=1530`** (`['44','91']→['91','10']`, `BT 1→0, ST 1→1`, **`DENY`**); trên `W_126` mất `18/12 MB` (`BT & ST_off`), `02/12 MB` (`ST_off`).
   - Bật `PP-1` trên `MT` mất BT rõ rệt (`W_302`: `V1 −2`, `V3 −1`, `V4 −1`; `W_126`: `V2 −1`, `V5 −4`).
5. **Giữ / bỏ bản nào?**
   - **Giữ nguyên `Final A` và giữ tắt `PP-1` trên `MT` (`V10749`).** Chưa nâng `PP1_V1` (đảo chiều `W_302 → W_126`, `RM-18`) hay `PP1_V4` (mới đạt `HOLD`, chưa có bằng chứng ngoài mẫu).
   - **Giữ đúng `1` ô live `ONE-SHOT` `2027-01-01 MN` của `Hermes v3.1`** (`15:36 seal → 15:50 freeze → 16:48 score`), **chưa bật lịch lặp**.
   - **Chưa có lý do bật thêm dữ liệu miền `D` (`V10766` tiếp tục tắt).**
6. **Ngày mai đào tiếp ở đâu?**
   - **`2027-01-01 15:36 / 15:50 / 16:48 VN`:** lấy và báo nguyên trạng biên nhận ô live đầu tiên `Hermes v3.1` (`MN`): biên nhận tự sinh khóa trước `15:45`, bản `Final A` đóng băng lúc `15:50`, bảng `BT/ST` theo mẫu số hợp lệ (không ép `ST` thiếu khóa vào mẫu) và chi phí thật.
   - **Lô prompt `\$3,00` (`B0/B2/B4`) không chặn kỳ Hermes:** ưu tiên key sandbox riêng (hoặc duyệt phạm vi riêng + sổ chi riêng nếu dùng key Hermes); nếu đổi slug Gemini (`404`) phải gắn nhãn cứng **`THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ`**.
   - **`Retrain 03/01` xử lý riêng:** chờ Owner chốt `P1/P2` + áp bản vá `3` tệp rebase & restart `lottery.service` (đặt cờ một mình không chặn được job).

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2026-12-31T23:45:00+07:00` (đã ghi nguyên văn `4.386` ký tự vào `docs/SO_TUONG_TAC_OWNER.md`):**
  1. Giữ đúng `1` kỳ `MN 2027-01-01` đã lên lịch (`0` lịch lặp), nộp đủ biên nhận `Hermes` tự sinh và khóa trước `15:45`, bản `Final A` cùng kỳ, bảng `BT/ST` theo mẫu số hợp lệ (không ép `ST` thiếu khóa vào mẫu) và chi phí thực tế.
  2. **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.** *(Rút mọi đề xuất chuyển máy khỏi danh sách ưu tiên.)*
  3. Đính chính câu *«0/153 lượt chiều chạy trước nguồn»* trong `REPORT_V11409.md` (`5cb3e72`) theo `PRJ-RETRACTION-001` → báo `0 / N_obs` kèm giải thích phần thiếu log.
  4. Thử nghiệm cơ chế đếm `PP-1` trên cả ca có thể cứu lẫn ca `Final A` đang thắng có thể bị mất.
  5. Lô prompt `\$3,00` không chặn kỳ Hermes (đổi Gemini phải gắn nhãn `THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ`).
  6. `Retrain 03/01` xử lý riêng (guard hiện chưa đọc cờ, đặt cờ thôi không chặn được job).

---

## 3. Đào bới / phát hiện & Bằng chứng đo thật

### 3.1. Ba lớp nguồn `§62` (`A60`)
- **`OWNER_SAID`:** chỉ thị `2026-12-31T23:45:00+07:00` (mục 2).
- **`CODE_DID`:** chỉ cập nhật `1` tệp code trên `srv2277540` (`7d2c84ff…`, `gen_out=0`, `crontab=0`, `0` lịch lặp, `/opt/shadow-v2/` nguyên vẹn `9` biên nhận), tách lịch `windows_dev` thành `10` tác vụ (`task-7251/7352/7353` + `7` daemon, hủy `task-7252`); `0` sửa `web/`; `0` ghi `vietnix`; `4/4` khóa `B-WAVE1` nguyên vẹn; `0` `git push` kho mã nội bộ.
- **`DOC_SAID`:** hoàn tất bản rút lại `PRJ-RETRACTION-001` (`4/4` phần) cho mẫu số liên miền `REPORT_V11409.md` (`5cb3e72`, `L12/L95–L96/L231`), giữ `26/26` mã `Mục 7.A` (`0` đóng).

### 3.2. Đội 1 — Vá chuỗi `freeze 15:50 → score 16:48` & mẫu số `BT/ST` cho `Hermes v3.1`

- **Đồng bộ trên `srv2277540.hstgr.cloud` (`2026-12-31T23:54:25+07:00`):** chỉ cập nhật `/opt/final-shadow-v3/code/bo_chay_hermes_v31_ml_that_va_ngan_sach.py` (`old=47d3c008…` → `new=7d2c84ff59a1f024fb9548da017556d1a4c3742f90047db6b3566904b4f01856`, `sha256_exact_match=true`, `mode=0644`, `venv_py_compile_rc=0`, `sys_py_compile_rc=0`, `gen_user_import_ok=true`, **`gen_out_count=0`**, **`crontab_count=0`**, **`repeating_timers_active_count=0`**, `/opt/shadow-v2/` nguyên vẹn `2.614` tệp / `9` biên nhận).
- **`van_hanh_hermes_v31_mot_o_live.py` (`58baeffc…`):** tách rõ `freeze` (giữa cutoff và draw) khỏi `score` (tái dùng bản đã freeze, vá chuyển đổi `res_raw['stations'] -> rows`), giữ `freeze-and-score` tương thích ngược.
- **Kiểm `RM-15` `3` kịch bản (`PASS`, exit `0`; hồi quy `kiem_thu_hermes_v31_toan_dien.py PASS`):**

| Kịch bản | `evidence_tier_bt` | `evidence_tier_st` | `bt_official_eligible` | `st_official_eligible` | `st_official_status` | `rescued_st_official_vs_a` | `rescued_vs_a` (cũ) |
|---|---|---|---:|---:|---|---:|---:|
| **Ca A (`MN 15:50`, khóa `1` số BT)** | `CHUNG_CU_TAI_CUTOFF` | `THAM_DO_TRUOC_XO` | `true` | `false` | `KHONG_TINH_DO_THIEU_KHOA_2_SO_TRUOC_CUTOFF` | `null` | `null` |
| **Ca B (`MN 16:48`, sau xổ `16:15`)** | `KHONG_DU_CHUNG_CU_DOI_CHUNG` | `KHONG_DU_CHUNG_CU_DOI_CHUNG` | `false` | `false` | `KHONG_TINH_DO_CHUP_TRE_SAU_GIO_XO` | `null` | `null` |
| **Ca C (`MT 17:02`, khóa `2` số)** | `CHUNG_CU_TAI_CUTOFF` | `CHUNG_CU_TAI_CUTOFF` | `true` | `true` | `DU_DIEU_KIEN_CHINH_THUC` | `0` (`lost=1`) | `0` (`lost=1`) |

- **Lịch `10` tác vụ sạch trên `windows_dev` ([lich_10_tac_vu_v11410_20261231.json](evidence/lich_10_tac_vu_v11410_20261231.json)):** hủy `task-7252` (`freeze-and-score` cũ), giữ `task-7251` (`15:36 seal`), thêm `task-7352` (`15:50 freeze`, `MaxIterations=1`, `ExactTiming=true`) và `task-7353` (`16:48 score`, `MaxIterations=1`), cùng `7` daemon `B-WAVE1`/`Pilot` (`task-7253..7259`). **`0` lịch lặp trên `srv2277540`.**
- Hiện vật: [ket_qua_doi1_va_freeze_1550_mau_so_st_v31_20261231.json](evidence/ket_qua_doi1_va_freeze_1550_mau_so_st_v31_20261231.json).

---

## 4. Hướng xử lý và vì sao & Đã làm gì

- **Đội 1 (`freeze 15:50 → score 16:48`):** tách riêng đóng băng `Final A` trước giờ xổ `16:15` để tránh `CAPTURED_AT_OR_AFTER_DRAW`, sửa tên khóa `evidence_tier_bt`/`evidence_tier_st` khớp `shadow_v2_exporter.py` v2.2 và khóa cứng `st_ge1_official=null` / `rescued_st_official_vs_a=null` khi thiếu khóa `2` số.
- **Đội 2 (Giải phẫu `PP-1` `437` ô):** không tự ý sửa `Final A` trước khi thử đủ `cứu vs mất` trên `3` cửa sổ rời nhau (`W_126`, `W_302`, `W_9`) và kiểm phụ `MT_ON`.
- **Đội 3 (`PRJ-RETRACTION-001` & `RO` `Retrain 03/01`):** báo đúng mẫu số `0 / N_obs` theo từng bước + truy gốc `6` ngày `MT`; rebase bản vá `3` tệp trên đúng mã live `vietnix` trong thư mục tạm Windows (giữ `NOT_DEPLOYED`, `0` ghi đĩa `vietnix`).

### 4.1. Đội 2 — Giải phẫu `PP-1` & ma trận `6` cơ chế đếm (`cứu vs mất` trên `437` ô)

- **Kiểm chứng nền:** `V0` khớp `Final A` live `0/437` lệch; replay sự kiện `0` ô lệch; khôi phục đủ **`1.211` dòng** ngoài Top-10 (`354` ô).
- **Tái hiện `2026-12-31 MN` (`bundle id=1532`, cặp live `['13','23']`, `0` AI bầu `'13'`):** `'13' = 0,3494 → 0,2970 (×0,85)` vẫn `#1`; `V5 (×0,75^3)` hạ `'13'` xuống `0,1474` (`#3`, `['23','96']` vẫn `0/2`); kể cả `×0,00` vẫn `['23','96']` (`0/2`). Chỉ `1/5` voter (`smart-ml`, `id=40046`) gắn `[CONV-DOWNGRADE]`.

| Biến thể | Cửa sổ | `act` | `pair/bt` | `BT` (`dBT`, `+W/-L`, `p`) | `ST≥1 off` (`dST`, `+W/-L`, `p`) | `dST_all` | `dRAW` | Cổng `"Hơn Final A"` |
|---|---|---:|---:|---|---|---:|---:|---|
| `PP1_V0_LIVE_MARKER_GE3_F85` | `W_126` | `0` | `0/0` | `39/126` (`+0`, `+0/-0`, `1,0`) | `30/56` (`+0`, `+0/-0`, `1,0`) | `+0` | `+0` | `HOLD` |
| `PP1_V1_RAW_OE_GE3_F85` | `W_126` | `77` | `7/1` | `38/126` (`−1`, `+0/-1`, `1,0`) | `30/56` (`+0`, `+0/-0`, `1,0`) | `−1` | `−1` | **`DENY`** (`BT_REGRESSION`) |
| `PP1_V2_RAW_OE_GE4_F85` | `W_126` | `62` | `7/4` | `39/126` (`+0`, `+1/-1`, `1,0`) | `30/56` (`+0`, `+0/-0`, `1,0`) | `−2` | `−2` | `HOLD` |
| `PP1_V3_RAW_OE_GE5_F85` | `W_126` | `33` | `3/2` | `39/126` (`+0`, `+0/-0`, `1,0`) | `30/56` (`+0`, `+0/-0`, `1,0`) | `−1` | `−1` | `HOLD` |
| `PP1_V4_NO_AI_ECHO_GE3_F85` | `W_126` | `73` | `11/4` | `40/126` (`+1`, `+1/-0`, `1,0`) | `31/56` (`+1`, `+1/-0`, `1,0`) | `+1` | `+1` | `HOLD` |
| `PP1_V5_NO_AI_ECHO_PROG_F75` | `W_126` | `73` | `29/16` | `41/126` (`+2`, `+3/-1`, `0,625`) | `30/56` (`+0`, `+2/-2`, `1,0`) | `+0` | `−1` | `HOLD` |
| `PP1_V0_LIVE_MARKER_GE3_F85` | `W_302` | `25` | `0/0` | `103/302` (`+0`, `+0/-0`, `1,0`) | `35/65` (`+0`, `+0/-0`, `1,0`) | `+0` | `+0` | `HOLD` |
| `PP1_V1_RAW_OE_GE3_F85` | `W_302` | `189` | `30/12` | `111/302` (`+8`, `+9/-1`, `0,021484`) | `34/65` (`−1`, `+1/-2`, `1,0`) | `+3` | `+0` | **`ALLOW`** *(hồi cứu cũ!)* |
| `PP1_V2_RAW_OE_GE4_F85` | `W_302` | `151` | `26/16` | `106/302` (`+3`, `+6/-3`, `0,507812`) | `35/65` (`+0`, `+1/-1`, `1,0`) | `−2` | `−1` | `HOLD` |
| `PP1_V3_RAW_OE_GE5_F85` | `W_302` | `85` | `9/4` | `103/302` (`+0`, `+1/-1`, `1,0`) | `36/65` (`+1`, `+1/-0`, `1,0`) | `+1` | `+1` | `HOLD` |
| `PP1_V4_NO_AI_ECHO_GE3_F85` | `W_302` | `166` | `35/18` | `108/302` (`+5`, `+7/-2`, `0,179688`) | `34/65` (`−1`, `+1/-2`, `1,0`) | `+1` | `+0` | `HOLD` |
| `PP1_V5_NO_AI_ECHO_PROG_F75` | `W_302` | `166` | `91/54` | `105/302` (`+2`, `+11/-9`, `0,823803`) | `32/65` (`−3`, `+3/-6`, `0,507812`) | `+2` | `+3` | `HOLD` |
| `PP1_V0..V4` | `W_9` | `0..6` | `0..1/0..1` | `5/9` (`+0`, `+0/-0`, `1,0`) | `5/6` (`+0`, `+0/-0`, `1,0`) | `+0` | `+0` | `HOLD` |
| `PP1_V5_NO_AI_ECHO_PROG_F75` | `W_9` | `6` | `4/3` | `4/9` (`−1`, `+0/-1`, `1,0`) | `5/6` (`+0`, `+0/-0`, `1,0`) | `+0` | `+0` | **`DENY`** (`BT_REGRESSION`) |

- **Kiểm phụ bật `PP-1` trên `MT` (`MT_ON`):** `W_302`: `V0 +1 BT`, `V1 −2 BT / −1 ST_off`, `V2 0/0`, `V3 −1 BT`, `V4 −1 BT / −1 ST_off`, `V5 +3 BT / −1 ST_off`; `W_126`: `V1 0 BT / +1 ST_off`, `V2 −1 BT`, `V4 0/0`, `V5 −4 BT / −1 ST_off / −4 RAW`; `W_9`: `V0..V4 0/0`, `V5 +1 BT`. ⇒ **Giữ tắt `PP-1` ở `MT` (`V10749`).**
- **Lưu ý `RM-18 / RM-04`:** `V1` đảo chiều giữa `W_302` (`+8 BT ALLOW`) và `W_126` (`−1 BT DENY`); chỉ `V4` dương nhẹ cả hai nhưng `p > 0,05` (`HOLD`).
- Hiện vật: [ket_qua_doi2_co_che_dem_pp1_cuu_va_mat_437_o_20261231.json](evidence/ket_qua_doi2_co_che_dem_pp1_cuu_va_mat_437_o_20261231.json).

---

### 4.2. Đội 3 — Bản rút lại `PRJ-RETRACTION-001` (`4/4` phần) cho mẫu số liên miền & Kiểm `RO` `patch_fu493_pause_caller.diff`

### 4.2.1. Bản rút lại `PRJ-RETRACTION-001` (`4/4` phần)
1. **Chỗ gốc:** `REPORT_V11409.md`, commit `5cb3e72`, ngày `2026-12-31`: dòng **`L12`** (Mục 1), **`L95`–`L96`** (Mục 3.4), **`L231`** (Mục 9 `F-ML`).
2. **Nguyên văn câu sai:** `L12` *«`MT`/`MB` buổi chiều chạy trước nguồn `0/153` ngày»*; `L95` ghi `0/153` cho `rerun_post_mn` (`0` tồn tại), `ai_chain` (`150` ngày), `fallback` (`2` ngày), `t10_chot` (`150/153`), `MB auto_daily` (`0` tồn tại) và cụm tổng hợp *«`0/153` lượt chiều / `final_bundles` / `t10_chot`…»*; `L96` & `L231` lặp lại `0/153`.
3. **Điều đúng kèm phép đo tái lập (`2026-08-01..2026-12-31`, `153` ngày, `vietnix` RO, chuẩn `§55`):**

| Miền đích ← Nguồn | Bước | `N_obs / 153` | `N_missing / 153` | `early / N_obs` |
|---|---|---:|---:|---:|
| `MT ← MN` | `predictions auto_daily` | `153/153` | `0/153` | `153/153` (lịch sáng `05:00`) |
| `MT ← MN` | `predictions rerun_post_mn` | `0/153` | `153/153` | `N/A (0/0)` (đã tắt) |
| `MT ← MN` | `predictions ai_chain` | `150/153` | `3/153` | **`0/150`** |
| `MT ← MN` | `predictions fallback` | `2/153` | `151/153` | **`0/2`** |
| `MT ← MN` | `predictions shadow_auto_eval`* | `43/153` | `110/153` | **`0/43`** |
| `MT ← MN` | Hợp nhất chiều `MT` (`pm_union`) | `152/153` | `1/153` | **`0/152`** |
| `MT ← MN` | `final_bundles` (VN naive) | `153/153` | `0/153` | **`0/153`** |
| `MT ← MN` | `scheduler_logs t10_chot` (`UTC+7`) | `150/153` | `3/153` | **`0/150`** |
| `MB ← MT` | `predictions auto_daily` | `0/153` | `153/153` | `N/A (0/0)` (đã tắt) |
| `MB ← MT` | `predictions rerun_post_mt` | `153/153` | `0/153` | **`0/153`** |
| `MB ← MT` | `predictions ai_chain` | `153/153` | `0/153` | **`0/153`** |
| `MB ← MT` | `predictions shadow_auto_eval`* | `44/153` | `109/153` | **`0/44`** |
| `MB ← MT` | Hợp nhất chiều `MB` (`pm_union`) | `153/153` | `0/153` | **`0/153`** |
| `MB ← MT` | `final_bundles` (VN naive) | `153/153` | `0/153` | **`0/153`** |
| `MB ← MT` | `scheduler_logs t10_chot` (`UTC+7`) | `153/153` | `0/153` | **`0/153`** |

   *(\*) `shadow_auto_eval` phát hiện thêm trong `predictions` (`01/08..13/09`). Nguyên nhân `6` ngày `MT`: `10/08` & `02/11` `FALLBACK_CLEAR` (`+73,92s`/`+86,75s`, tạo bundle `id=681/1180`); `28/08` `fallback` đặt `attempt_marker=1` rồi bị `B-STRICT` chặn, làm `ai_chain` sau đó bị `[AI_ONCE_DAILY_BLOCK]` chặn tiếp (`bundle id=786`); `11–13/08` lỡ tick `16:55` `t10_chot` (`12/08` `database is locked`, giữ `notes='auto_ai_chain'`, `id=687/692/697`).*
4. **Quyết định dựa trên câu sai:** **không quyết định bật miền `D`, đổi lịch hay deploy `vietnix` nào bị đổi.** Giữ nguyên **chưa có lý do bật thêm dữ liệu miền `D` (`V10766` tiếp tục tắt)**.

### 4.2.2. Kiểm `RO` `patch_fu493_pause_caller.diff` trên `vietnix`
- `hold_flag` hiện tại: **`False` ở cả `4/4` đường dẫn** (`data/models/.retrain_pause_owner_hold` và `3` đường phụ).
- **`3/3` tệp live trên `vietnix` có `0` tham chiếu** tới `.retrain_pause_owner_hold` / `PAUSED_BY_OWNER_HOLD` → **đặt cờ một mình KHÔNG chặn được job** nếu chưa áp bản vá `3` tệp + restart `lottery.service`.
- **`git apply --check -v` (tempdir Windows, đã xóa sạch, `0` ghi `vietnix`):**
  - Bản gốc (`1c534b19…`): `rc=0` nhưng lệch dòng (`scheduler.py` offset `+72` tại `L8361`, `main.py` offset `+14` tại `L6339`). *(Live `scheduler.py` `+72` dòng, `main.py` `+130` dòng so với local; `_v10646_retrain_guard.py` khớp `193/193` dòng.)*
  - Bản rebase nội bộ `patch_fu493_pause_caller_rebased_post_f539a.diff` (`NOT_DEPLOYED`, `62171499…`, **không đưa tệp `.diff` lên kho công khai**): **`rc=0`, `0` offset, `0` fuzz, `py_compile` + `ast.parse` `3/3 PASS`**.
- Hiện vật: [ket_qua_doi3_rut_lai_mau_so_lien_mien_va_guard_retrain_20261231.json](evidence/ket_qua_doi3_rut_lai_mau_so_lien_mien_va_guard_retrain_20261231.json).

---

## 5. Cổng kiểm & Phản biện mù độc lập (Đội 4)

- **Cổng kỹ thuật:** `RM-15 Ca A/B/C PASS`, hồi quy `kiem_thu_hermes_v31_toan_dien.py PASS`, `git apply --check -v` bản rebase `0` offset / `0` fuzz / `3/3 py_compile & ast PASS`, quét bảo mật `0` cảnh báo (`0` `.py`/`.diff`).
- **Pass 1 (`PASS_WITH_NOTES`):** phát hiện `1` lỗi gõ hạng (`#4 → #3` cho `rank_of_13` của `V5` trên `2026-12-31 MN id=1532`) và `1` ghi chú chặt chẽ (`ST 1→0 → ST_all 1→0` trên `2026-11-30 MB id=1350`); `C1/C3/C4/C5/C6/C7` đều `PASS`. **Đã sửa cả hai ngay trước Pass 2.**
- **Pass 2:** **đã xác nhận `PASS` (`7/7`, `hard_data_contradictions=[]`)** — kết quả lưu tại [ket_qua_doi4_phan_bien_doc_lap_v11410_20261231.json](evidence/ket_qua_doi4_phan_bien_doc_lap_v11410_20261231.json).

---

## 6. Vướng vấp

- Lô `\$3,00` `B0/B2/B4` dừng ở tiền kiểm `BLOCKED_PREFLIGHT` (`0/81`, `\$0,0000`, `401` key cục bộ cũ + `404` `google/gemini-2.5-flash`) — **không chặn kỳ Hermes**; nếu đổi Gemini phải gắn nhãn `THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ`.
- `Retrain 03/01`: `hold_flag=False` cả `4/4` đường và `3/3` tệp live chưa đọc cờ (`0` tham chiếu).
- `12` báo cáo cũ thiếu `V11386–V11399` (`FU-551`).

---

## 7. Gỡ về

- **`Vietnix Final A`:** `0` sửa `web/`, `0` ghi đĩa, `0` restart.
- **`srv2277540`:** `/opt/shadow-v2/` và `9` biên nhận `SV2-WAVE1` nguyên vẹn `100%`; `0` lịch lặp; hủy `3` lịch `one-shot` (`task-7251/7352/7353`) là dừng sạch `Hermes v3.1`.

---

## 8. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

### A. `FINAL` (`vietnix` — `15` mã)
- **`F-KEY`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=26/12..31/12` ĐẠT; chờ `D+7=02/01/2027`).
- **`F-493`** (`FU-493`) — **`QUÁ_HẠN 2026-12-19`** · `LINUX_LAB_PROVEN_ISOLATED_VM`, `NOT_DEPLOYED`.
- **`F-539a`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=28/12..D+3=31/12` ĐẠT; chờ `D+7=04/01/2027`).
- **`F-539b`** — `ĐÃ_PHÁT_HIỆN` (giữ DB gốc, sau `04/01/2027`).
- **`F-539c`** — `ĐÃ_PHÁT_HIỆN` (`id=31`, `KG 18/10`, `ĐN 02/09`, `235` dòng cũ, `E2 < 04/02/2027`).
- **`F-BT`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=29/12`, `D+1=30/12` ĐẠT; chờ `D+3=01/01`, `D+7=05/01/2027`).
- **`F-LOCK-MN`** — `CO_CHU_DICH_V10781_E5` (`31/12` ĐẠT; `02/01` & `09/01` nghỉ theo chính sách).
- **`F-PROMPT`** — `ĐANG_CHẠY_V2_1B_OPUS` (`8/82`) · lô `\$3,00` `B0/B2/B4` `BLOCKED_PREFLIGHT` (`\$0,0000`, **không chặn Hermes**; đổi Gemini phải gắn nhãn **`THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ`**).
- **`F-ML`** — **`V11410`:** rút lại `PRJ-RETRACTION-001` mẫu số liên miền (`0 / N_obs`, giữ tắt miền `D`); bản rebase `patch_fu493_pause_caller_rebased_post_f539a.diff` (`NOT_DEPLOYED`, `0` offset); `hold_flag=False` `4/4`, đặt cờ một mình không chặn job.
- **`F-TOTAL`** — **`V11410`:** `PP-1` live `0/126` & `0/9`, `V1` đảo chiều (`+8 → −1 BT`), chỉ `V4` dương nhẹ nhưng `HOLD`, giữ tắt `MT` (`V10749`), `CAP50_FULL` `OFF`.
- **`F-545`** (`FU-545`) — **`QUÁ_HẠN 2026-12-24`** · `DEPLOYED_PENDING_LIVE_VERIFY`.
- **`F-546/547`** (`FU-546` **`QUÁ_HẠN 2026-12-26`** · `FU-547` đến hạn **`2026-12-31`**) — `NOT_DEPLOYED`.
- **`F-496`** (`FU-496`) — **`QUÁ_HẠN 2026-12-24 & 2026-12-28`** (`CHƯA_KIỂM` mắt xem `7` trang).
- **`F-GON`** — `ĐÃ_PHÁT_HIỆN` (`0` xóa, kiểm kê `RM-20`, sau `08/01/2027`).
- **`F-QT`** — `ĐÃ_ĐỒNG_BỘ V11410` (`PRJ-RETRACTION-001 4/4`) · **`FU-551`** **`QUÁ_HẠN 2026-12-26`** (`12` báo cáo cũ `V11386–V11399` + push kho mã riêng) · **`FU-550`** đến hạn **`2026-12-31`**.

### B. `SHADOW` (`srv2277540.hstgr.cloud` — `11` mã)
- **`S-HT`** — `ĐÃ_TRIỂN_KHAI_MÔI_TRƯỜNG_V3_1_TRÊN_HERMES` (`0` lịch lặp, `79G` trống, `v2.2` nguyên vẹn). **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
- **`S-KEY`** — `PROVIDER_XÁC_THỰC_THẬT_10_10_HTTP_200_V3_1` (`\$0,082472`, `0` lộ ký tự).
- **`S-PROMPT`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2`.
- **`S-ML`** — `12_12_ARTIFACT_ML_THẬT_CHẠY_ĐẠT_TRÊN_HERMES_V3_1` (`0,0` / `6,0e-8`).
- **`S-LIVE`** — **`V11410`:** vá `evidence_tier_bt`/`evidence_tier_st`, tách `bt/st_official_eligible` (không ép `ST` thiếu khóa vào mẫu), tách `freeze 15:50 → score 16:48`, đồng bộ SHA-256 `7d2c84ff…` lên `srv2277540` (`gen_out=0`, `crontab=0`, `0` lịch lặp), `RM-15 Ca A/B/C PASS`. Giữ đúng `1` ô live `2027-01-01 MN`.
- **`S-DEV`** — **`V11410`:** `10` lịch sạch trên `windows_dev` (`3` `ONE-SHOT` `task-7251/7352/7353` + `7` daemon `task-7253..7259`, `0` lịch lặp trên `srv2277540`).
- **`S-TOTALVAR`** — `ĐÃ_SỬA_BẢN_SAO` (`CAP50_FULL` `OFF`).
- **`S-DASH`** — `ĐÃ_SỬA_BẢN_SAO` (`v1.3`, `21/21 PASS`, `NOT_DEPLOYED`).
- **`S-HIST`** — `TÁCH_2_GÓI` (`v2.2` sao lưu `2` bản; `B-WAVE1` sau `12/01/2027`).
- **`S-EVAL1`** — `ĐANG_THU_THẬP` (`B-WAVE1 9/45`, `Pilot v2.1b 8/82`, `Hermes v3.1` `0` ô live chờ `2027-01-01 MN`).
- **`S1-REF`** — `BLOCKED` (không nới quyền thư mục gốc trên `vietnix`).

TanPhatAI cần làm: kiểm độc lập `5` hiện vật JSON trong `evidence/` (gồm đồng bộ SHA-256 `7d2c84ff…` + `RM-15 Ca A/B/C` của `Hermes v3.1`; ma trận `PP1_V0..V5` `437` ô + kiểm phụ `MT`; bản rút lại `PRJ-RETRACTION-001` `0 / N_obs` + `6` ngày `MT` + `git apply --check` bản vá hoãn `Retrain 03/01`; lịch `10` tác vụ `windows_dev`; và phản biện mù Đội 4), xác nhận `26/26` mã (`0` đóng), và kiểm biên nhận ô live đầu tiên `2027-01-01 MN` sau `16:48 VN`.
