# V11415 (`QD-111`) — Hoàn thiện Final Shadow `5` mũi song song (`A..E`), Ma trận kế thừa `Final A + Phúc + Hermes`, Kiểm E2E `3` miền & Phản biện mù (`Mũi F`)

> **Thời điểm:** `2027-01-01 19:52 VN` · **Chi phí API mới:** **`$0,00`** · **Biên giới:** `0` sửa `web/` · `0` ghi DB / restart `vietnix` · `0` sửa `4` runner live giữa đợt · `0` sửa biên nhận cũ · `0` cài `Phiếu v2.1` · `0` bật lịch lặp hay mở live `MT/MB` trái `QD-111` · `0` tắt `12` lịch cũ · `0` `git push` kho mã nội bộ · **Phản biện mù `Mũi F`:** `PASS_WITH_NOTES` → **đã vá cả `5/5` lỗi tổng hợp trước khi đăng.**
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

---

## 1. Tóm tắt — Đủ `4/4` điều kiện bàn giao (§4)

| Điều kiện | Trạng thái | Bằng chứng chính (`evidence/`) |
|---|---|---|
| **1. Bản vá & test hồi quy** | **ĐẠT** | `patch_b_wave1_nv_v_strict_v1_2_5_after_1201.diff` & `patch_pilot_exporter_dynamic_denominator_after_1101.diff` (`git apply --check rc=0`, chưa áp giữa đợt) · Mũi A `8/8` RM-15 (`435/435`, `437/437`, `10/10` raw + `2/2` seal) · Mũi E `18/18` E2E 3 miền trên `/var/tmp` `srv2277540` (`pre_live==post_live`) |
| **2. Bảng đo đủ `MN/MT/MB`** | **ĐẠT** *(các phép cần API mới ghi rõ `CHƯA_ĐO_ĐƯỢC_0_API`)* | `bang_do_thong_nhat_v11415.csv` (`6.186` dòng tách cứng `5` partition: `HIST_435=6090`, `LIVE_HERMES_V31=1`, `LIVE_B_WAVE1=72`, `LIVE_PILOT_V21B=14`, `ARCHIVE_SV2_WAVE1=9`) · Mũi B/C/D/E đầy đủ |
| **3. Truy nguyên thắng/thua (cứu & mất)** | **ĐẠT** | `5` chặng `Hermes MN 01/01` (`41` đuôi: `19` không sinh, `19` không bầu, `2` thua điểm `[16,59]`, `1` Top-2 `[13]`) · `11` ô `B-WAVE1` hợp lệ · giải trình `2026-08-09 MN` (`7/3` vs `6/3`) & `2026-12-24 MB` · ca `18` MT `29/12` & `16` MN `01/01` |
| **4. Phán quyết từng nhánh & điểm chặn** | **ĐẠT** | Đủ `16` nhánh kèm số liệu `ALL_435 / W_HOLDOUT / LOCK_ST` + `7` mục chặn ghi rõ thiếu dữ liệu/quyền gì & ai xử lý |

### Kết quả trọng tâm từ `5` mũi (`A..E`)

- **Mũi A (`A0` tái lập sạch):** `MN 01/01` (`id=1538`): `OLD_BUG` (`nv_v` kiểu `int`) nuốt `TypeError` ra `['13','94']`; `NEW_FIX` ra `['16','13']` khớp `100%` `Final A`. **Đính chính diễn giải:** cả `13` (`Vĩnh Long G4×2`) và `16` (`Bình Dương G1`) đều trúng ⇒ `V10640` **không cứu BT từ thua thành thắng**, mà đổi số BT trúng (`13 → 16`) và nâng đuôi trúng trong cặp từ `1/2 → 2/2`; ô `B-WAVE1 MN 01/01` giữ nguyên **CÁCH LY**.
- **Mũi B (`5` model ML & `K=3` tách biến trên `/var/tmp` `srv2277540`):**
  - `28/28` artifact SHA khớp `vietnix ↔ srv2277540` (`675925912cc189ac`).
  - **Phương sai thuần seed `K=3` (`cutoff=2026-12-25`, `21` ô):** `UNPINNED` (code gốc) lệch **`27/27` artifact (`0/27` giống nhau)**, đổi cặp: `LGBM 19/21`, `XGB 18/21`, `RF 14/21`, `LSTM 21/21`, `smart-ml 16/21` · **`PINNED` (ghim đủ seed + `n_jobs=1`)**: **`27/27` artifact giống nhau, `0/21` đổi cặp, `max_abs_prob_diff=0,0`!**
  - **Tách biến trực giao:** `seed_pinned` đổi `12–21/21` ô · `data_cutoff` (`12/25→12/28`, `12` ô) đổi `8–11/12` ô · bỏ `345` dòng `Bến Tre T3` khỏi SQLite (khi `F-BT v1.0` đã live) giữ `MN`/`MB` trùng từng byte và chỉ đổi **`MT`** qua cross-region `LIMIT` (`LGBM 6/4/3`, `XGB 5/4/2`, `RF 4/3/2`, `LSTM 0/0/0`).
  - **Độ phủ trước `Top-30` (`21` ô, `701` đuôi trúng):** **`478/701` (`68,19%`)** bị lọc mất trước khi `LGBM/XGB/RF` kịp chấm (`18` MT `29/12` đứng `LGBM #3` nếu chấm `100`), nhưng chạy phục vụ `top_n=100` trên model *học bằng `Top-30`* làm **giảm BT** (`LGBM 9→7`, `XGB 6→4`, `RF 10→8`, `smart-ml 9→6`).
  - **Dữ liệu `F-539c`:** `14` đài `MT` gắn nhầm `region='MN'` giai đoạn `2020-04-24..2021-10-21` (`229` dòng); `id=31` (`2026-01-01 MB Hà Nội`, thiếu `DB`, `26` giải — *đính chính tên khóa JSON Mũi B ghi nhầm `2020`*).
- **Mũi C (AI, Prompt, `build_stat_top30` & Nguồn Phúc):**
  - `3` lớp bằng chứng chứng minh `Stat Top-30` là **ngữ cảnh (không phải ràng buộc cứng)** nhưng gây bất đối xứng thông tin ngầm: trên `MN 01/01` (`18` lượt chọn của `9` AI hợp lệ), **`16/18`** rơi vào `STAT_AND_ML5`, **`2/18`** rơi vào `ML5_ONLY` (`deepseek-v4-pro #1='16'`, `opus_pc2 #2='16'`), **`0/18`** `STAT_ONLY`/`OUTSIDE_BOTH`. Độ giao TB `21` ô (`26/12–01/01`): **`9,71/30`**.
  - **Tách rạch ròi `gpt-oss-120b`:** `Pilot v2.1b` (`PAUSED`, đổi provider + truncate `8192/8192` với prompt `~15K` ký tự) ≠ `Hermes v3.1` (`benchmark_5`, `0` quyền bầu, `HTTP 200`, `684/4096` tokens không truncate, `$0,000406`, `MALFORMED_NO_JSON`).
  - **Nguồn Phúc (`11/10` & `25/10`):** kiểm kê `6` khuyết tật (`25` dòng trùng đài phồng `20/84` bảng, nhầm nháy với kỳ `78/84`, lệch giải thích Xiên `81/84`, sụp `in-sample +8,6pp → out-of-sample −1,7pp`, `15` miền-ngày lệch dữ liệu, nhiễu ngoài miền).
- **Mũi D (Ma trận `16` nhánh `HIST_435`, giải trình `7/3` vs `6/3` & thử thay `N=30` prompt):**
  - **Giải trình chính xác `7/3` vs `6/3` (`HIST_437`, chỉ dùng giải trình):** `EXP_3` trên `V10640 OFF` `+6/−3` vs `ON` `+7/−3` khác nhau đúng `1` ô **`2026-08-09 MN`**; chênh với `HIST_435 ON +6/−3` ở ô **`2026-12-24 MB`**.
  - **Tín hiệu thăm dò nổi bật (`REPORT_PROVEN`, chưa hiệu chỉnh đa phép thử `16` nhánh / VIF cụm ngày):** **`SLOT2_CNT_S1`** (giữ cứng `#1` của `A0`, lấy `#2` từ `combo-no-token != #1`): `ALL_435` **`ST 272/435` (`62,53%`, `+46/−22`, `p=0,0049`)** · `W_HOLDOUT` **`98/159` (`+18/−6`, `p=0,0227`; `MN −1 / MT +4 / MB +9`)** · `LOCK_ST` **`69/111` (`+15/−6`, `p=0,0784`)**. `COMBINED` (`A+H2_CAP40_PURE + SLOT2_CNT_S1`) đạt `W_HOLDOUT ST 99/159` (`+19/−6`, `p=0,0146`). Đề xuất **đăng ký trước để đo tiến Shadow**, **không đổi `Final A` live**.
  - **Các nhánh `BỎ`:** `A+P2_W120_DOW_TOP2`, `A+P3_ANTI_REPEAT_2LOSS`, `A+P4_CUNG_DAI_90_SLOT2` (`P4b`), `SLOT2_PHUC_2FAM`, `EXP_1`, `EXP_2`.
  - **Thử thay `N=30` prompt `Hermes v3.1` (`check_prompt_coherence_v31=100%` trên `1.305` prompt):** `MN 01/01` `ML_BACKEND_TOP30` giữ đủ `{52,16,13,35}` (`13/41`, giao `ML Top-5` `7/9`), còn `CONVERGENCE_TOP30` (RRF) vẫn loại `16` và `13`.
- **Mũi E (`18/18` E2E `3` miền & Kiểm toán sổ):**
  - `18/18` kịch bản (`HAPPY_PATH`, `MISSING_STATION`, `MISSING_LOCK_OR_FREEZE`, `IDEMPOTENT_RESCORE`, `SCORER_FAULT_FAIL_CLOSED`, `OVERLAP_LOCK_GUARD` × `MN/MT/MB`) **PASS** trên `/var/tmp` `srv2277540` (`pre_live==post_live`, sandbox xóa sạch), kiểm phụ `MN` T3 loại Bến Tre PASS.
  - Sổ chi phí khớp **`$0,000000`**: `Hermes` `20 SETTLE = $0,167217`; `Pilot` `20 SETTLE_PAIR = $3,212386`. Phát hiện **`21/21` dòng `pilot_v2_1b_run_log.jsonl` `THIẾU_EXIT_CODE_TRONG_LOG`**. Đã lập `PHIEU_CHUAN_BI_CHAY_TIEN_3_MIEN_ONE_SHOT_HERMES_V31.md` (`03/01`, `0` bật lịch lặp).

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2027-01-01 19:21:34+07:00`** (ghi nguyên văn `20.133` ký tự tại `docs/SO_TUONG_TAC_OWNER.md`): *«đọc phân tích , đề xuất tiến hành xử lý dứt điểm tổng lực toàn diện cho anh»* kèm 4 khối phân tích và `# CHỈ THỊ TỔNG LỰC — HOÀN THIỆN FINAL SHADOW` (5 mũi song song `A..E`, ma trận kế thừa `Final A + Phúc + Hermes`, bảng đo thống nhất không gộp sai mẫu, đủ `4` điều kiện bàn giao).

---

## 3. Đào bới / phát hiện & Ba lớp nguồn `§62` (`A60`)

- **`OWNER_SAID`:** chỉ thị tổng lực `19:21:34+07:00` (mục 2). Đính chính: TanPhatAI không thấy repo nội bộ vì chỉ xem kho báo cáo công khai; Agent Code chạy trực tiếp trên kho nội bộ.
- **`CODE_DID`:** thực thi song song `5` subagent (`A..E`) + `1` phản biện mù (`F`) (`$0,00` API mới, `0` sửa `web/`, `0` ghi DB / restart `vietnix`, `0` sửa `4` runner live, `0` sửa biên nhận cũ, `0` tắt `12` lịch cũ, `0` bật lịch lặp); chạy lặp thật `K=3` & `18/18` E2E trên `/var/tmp` `srv2277540` (`pre_live==post_live`); vá cả `5/5` lỗi của `Mũi F` trong bản tổng hợp (`bang_do_thong_nhat_v11415.csv` `6.186` dòng đủ `5` partition).
- **`DOC_SAID`:** nâng `4` mặt `V11415` (`§63`), cập nhật `Mục 7.A` (`26/26`, `0` đóng non), xuất gói báo cáo công khai kèm `18` tệp `evidence/` sạch.

---

## 4. Hướng xử lý và vì sao chọn

- Không sửa runner live `B-WAVE1` hay `Pilot` giữa đợt dù đã có diff kiểm khô `rc=0` (áp sau `11/01–12/01`).
- Không tự đổi `Final A` live bằng `SLOT2_CNT_S1` hay `COMBINED` dù `p=0,0049 / 0,0227` vì kết quả là `REPORT_PROVEN` thăm dò (chưa hiệu chỉnh đa phép thử / cụm ngày, và `W_HOLDOUT` `MN` là `−1`) ⇒ chỉ đề xuất đăng ký trước đo tiến Shadow.
- Không mù quáng mở `top_n=100` khi phục vụ trên model học `Top-30` vì thực nghiệm `21` ô chứng minh BT giảm (`9→7`, `6→4`, `10→8`).

---

## 5. Đã làm gì

- Ghi nguyên văn `20.133` ký tự vào `docs/SO_TUONG_TAC_OWNER.md`.
- Hoàn tất `5` mũi `A..E` + `Mũi F` Blind Critic + vá `5/5` lỗi tổng hợp → xuất `bang_do_thong_nhat_v11415.{csv,json,md}`.
- Nâng `4` mặt `V11415`, cập nhật `Mục 7.A` (`26/26`, `0` đóng), xuất `18` tệp `evidence/` sạch.

---

## 6. Cổng kiểm

- **Mũi A:** `8/8` RM-15 PASS · `git apply --check` `2/2` diff `rc=0` · `435/435` · `437/437` · `10/10` raw + `2/2` seal.
- **Mũi B:** `pre_live==post_live` trên `/var/lib/final-shadow-v3/` (`95852975e0911fe5`), sandbox `/var/tmp` xóa sạch.
- **Mũi C:** parity `Stat Top-30` & `ML Top-30` `30/30` với `srv2277540`.
- **Mũi D:** `A0 == A_LIVE 435/435`, `check_prompt_coherence_v31 = 100%` trên `1.305` prompt.
- **Mũi E:** `18/18` E2E PASS, `pre_live==post_live`, `sandbox_exists_after=False`, lệch sổ chi phí `$0,000000`.
- **Mũi F Blind Critic:** `PASS_WITH_NOTES` → đã vá cả `5/5` phát hiện (`_arm_row`, key `'scores'`, thêm `LIVE_PILOT_V21B` `14` & `ARCHIVE_SV2_WAVE1` `9`, sửa `4→7` mục chặn, xuất `4` đơn vị đếm + `2026-12-24 MB` + đính chính tên khóa `id=31`).
- **Bảo mật & quản trị:** `0` IPv4 / `0` đường dẫn máy chủ / `0` `user@host` / `0` email / `0` khóa API trên toàn bộ gói công khai; `kiem_chong_roi_viec` (`26/26`, `0` đóng non); `_v11062` (`ĐẠT`); `_v10920_decision_ledger` (`0` trôi); `_v10921` toàn dải (`16/16` `V11400..V11415` đạt `9/9`; `12` cũ `FU-551`) & `_v10921 V11415` (`1/1`).

---

## 7. Vướng vấp (ghi trung thực)

1. `Mũi F` bắt đúng `2` lỗi đọc key ở `tong_hop_bang_do_thong_nhat_va_4_dieu_kien_v11415.py` ban đầu (`_arm_row` và key `'scores'`) + thiếu `2` partition trong CSV → đã sửa dứt điểm và kiểm lại `6.186` dòng đủ `5` partition.
2. Tên khóa JSON gốc trong `mui_b` bị đặt là `f539c_mb_2020_01_01_id31` trong khi giá trị thật là `date='2026-01-01', id=31` MB Hà Nội (đã đính chính rõ trong `bang_do_thong_nhat_v11415.{json,md}` và báo cáo này).
3. `pilot_v2_1b_run_log.jsonl` có `21/21` dòng thiếu `exit_code` (`THIẾU_EXIT_CODE_TRONG_LOG`).
4. **`FU-501` G6** chưa đến giờ cron tự nhiên `20:30 / 20:40 VN` (hẹn `task-8188` kiểm chỉ đọc lúc `20:45 VN`).
5. **`ML_CAND_0301` đo tiến `6` kỳ `01–02/01`** mới có `3/6` kỳ (chờ chiều `02/01 18:45 VN`).
6. **`7` mục quá hạn** còn mở (`FU-545`, `FU-496`, `FU-546`, `FU-493`, `FU-551`, `FU-550`, `FU-547`).

---

## 8. Gỡ về

- `0` thay đổi trên hệ thống live (`vietnix`, `srv2277540`, `B-WAVE1`, `Pilot`). Mọi tệp mới nằm tách riêng trong thư mục sandbox `hoan_thien_final_shadow_5_mui_v11415/`.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng) & Quyết định chờ Owner

- **Quyết định sản xuất chờ anh Tân:** (1) **Gấp nhất:** duyệt `Phiếu v2.1` hoãn retrain `03/01 02:00` (`NOT_DEPLOYED`); (2) Duyệt `ONE-SHOT` `Hermes v3.1` ngày `03/01` (`MN` hoặc cả `3` miền `MN/MT/MB`, `0` bật lịch lặp, theo `PHIEU_CHUAN_BI_CHAY_TIEN_3_MIEN_ONE_SHOT_HERMES_V31.md`); (3) Duyệt tắt `12` lịch Windows cũ (giữ `task-7253..7259`); (4) Duyệt riêng nếu muốn đăng ký trước `SLOT2_CNT_S1` (`QD-084/QD-085`) và thử `A/B` `A+H3` (`STAT_TOP30` vs `ML_BACKEND_TOP30`).
- **`FINAL` (`15` mã):** `F-KEY` (`D+7=02/01`) · `F-493` (`QUÁ_HẠN 19/12`, `v2.1 NOT_DEPLOYED`) · `F-539a` (`D+7=04/01`) · `F-539b` (`ĐÃ_PHÁT_HIỆN`) · `F-539c` (`ĐÃ_PHÁT_HIỆN`, thêm `229` dòng `MT` gắn nhầm `MN` `2020–2021` & `id=31` `2026-01-01`) · `F-BT` (`D+7=05/01`) · `F-LOCK-MN` (`CO_CHU_DICH_V10781_E5`) · `F-PROMPT` (`Pilot 11/82`, `Stat∩ML=9,71/30`, `16/18 STAT_AND_ML5`) · `F-ML` (`v2.1 NOT_DEPLOYED`, `K=3 UNPINNED 0/27` vs `PINNED 27/27`, `478/701` lọc trước `Top-30`) · `F-TOTAL` (`B-WAVE1 11/45+1`; diff `v1.2.5` sẵn; `SLOT2_CNT_S1` `272/435` đề xuất đo tiến Shadow) · `F-545` (`QUÁ_HẠN 24/12`) · `F-546/547` (`QUÁ_HẠN 26/12 & 31/12`) · `F-496` (`QUÁ_HẠN 24/12 & 28/12`) · `F-GON` (`0` xóa) · `F-QT` (`V11415` đã push, `16/16` `V11400..V11415` đạt, `FU-551` `12` cũ thiếu, `FU-550` `QUÁ_HẠN 31/12`, `FU-501` hẹn `20:45 VN`).
- **`SHADOW` (`11` mã):** `S-HT` (**Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**) · `S-KEY` (`10` gọi / `9` hợp lệ / `1` lỗi định dạng) · `S-PROMPT` (`LƯU_TRỮ_V2_2`) · `S-ML` (`28/28` SHA, `K=3` tách biến xong) · `S-LIVE` (`D0=01/01`, E2E `18/18` 3 miền PASS, phiếu `03/01` sẵn) · `S-DEV` (`0` chạy kép, lệch sổ `$0,000000`, `21/21` log Pilot thiếu `exit_code`, trình tắt `12` lịch cũ) · `S-TOTALVAR` (`EXP_1/2/P2/P3/P4/PHUC_2FAM` `BỎ`, `SLOT2_CNT_S1` `ĐỀ_XUẤT_ĐƯA_VÀO_CHẠY_TIẾN`) · `S-DASH` (`D+7=08/01`; Vietnix `v1.3 NOT_DEPLOYED`) · `S-HIST` (`TÁCH_2_GÓI`) · `S-EVAL1` (`6.186` dòng tách `5` partition) · `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm độc lập `18` tệp sạch trong `evidence/` (gồm cả `ket_qua_phan_bien_mu_mui_f_v11415_20270101.json`; trọng tâm: `bang_do_thong_nhat_v11415.csv` `6.186` dòng tách `5` partition, 2 diff Mũi A, `K=3` `0/27` vs `27/27` và `478/701` Mũi B, `16/18` vs `2/18` Mũi C, `SLOT2_CNT_S1` `272/435` và `2026-08-09 MN` Mũi D, `18/18` E2E 3 miền và `$0,000000` lệch sổ Mũi E), xác nhận `26/26` mã (`0` đóng).
