# REPORT V11418 — Bảng chấm từng model `17` đầu mục/miền (`BI_CAT_NGAN_SACH` ≠ thua/lỗi) trên `Hermes v3.1` & lịch `ONE-SHOT` đối soát `02/01` (`task-8915`)

> **Phiên bản:** `V11418` · **Quyết định:** `QD-112` · **Chi phí API trả phí mới:** **`$0,00`**
> **Cảnh báo `7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 · FU-550 · FU-547`.
> **Nhắc hạn VPS:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## 1. Tóm tắt

- **Giữ nguyên `9` lịch `ONE-SHOT` `Hermes v3.1` ngày `2027-01-03`** (`MN/MT/MB`, `0` lặp, `0` mở lịch Hermes ngày `02/01`, `0` đổi công thức `Final A`, `0` xin duyệt lại).
- **Đã hoàn tất & đồng bộ bảng chấm từng model `17` đầu mục/miền (`4` trạng thái tách cứng) lên `[vps-shadow-hermes]`:**
  - `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` → **`hermes_v31/1.2.0_per_model_score`** (`sha16_lf=0bc3b23e7e120f94`, `pre_live==post_live`: `39` tệp, `95852975e0911fe5`).
  - `van_hanh_hermes_v31_mot_o_live.py` → **`relay_hermes_v31/1.4.2`** (`sha16_lf=c196d4334ee01659`).
  - `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` (`sha16_lf=3de8b45bda75342b`) bổ sung cột `Biên nhận thiếu`, `Chạy đạt / Lỗi / Bị cắt NS` tại Câu 2 và **Câu 2b** bảng `17` đầu mục/miền.
  - **`RM-15`: `9/9 PASS` (`all_pass=true`)**; xuất `RO` `MN 2027-01-01` (`0` ghi đè write-once): **`16` `CHAY_DAT`**, **`0` `BI_CAT_NGAN_SACH`**, **`0` `KHONG_CHAY_HOAC_TRE`**, **`1` `LOI_MODEL_HOAC_HTTP`** (`gpt-oss-120b MALFORMED_NO_JSON`), `core_4` đạt `4/4`.
- **Đã dựng & hẹn đúng `1` lịch `ONE-SHOT` đối soát ngày `02/01` (`task-8915`, `2027-01-02 19:05 VN`, `$0,00` API):** tự đối soát `B-WAVE1` `MT/MB` đủ `pre_cutoff_proven` vào `SLOT2_CNT_S1` (`0` backfill nếu thiếu), kiểm `RO` `F-KEY D+7=02/01` & `F-LOCK-MN` nghỉ thứ Bảy, xác minh đủ `6/6` kỳ xổ `01–02/01` rồi chạy cô lập `nice -n 19` `/var/tmp` `ML_CAND_0301` `K=3` + `V0 vs V2 LIMIT` (`--self-test 3/3 PASS`).

## 2. Owner yêu cầu gì (nguyên văn)

Xem nguyên văn đầy đủ (`2027-01-01 21:56:32 +07:00`) trong `CONVERSATION_CONTEXT_V11418_20270101.md` và `docs/SO_TUONG_TAC_OWNER.md`. Tóm tắt:
- Xác nhận **`0` mở lịch Hermes `02/01`**, giữ nguyên **`9` tác vụ `ONE-SHOT` `03/01`** và **`Final A`**.
- Chuẩn bị bảng báo cáo sau **`03/01 18:49 VN`**: bảng từng miền (`MN/MT/MB` — `BT`, `ST` đủ khóa, biên nhận thiếu) + **bảng từng model** tách rõ chạy đạt, lỗi, hay **`BI_CAT_NGAN_SACH` (không tính thua/lỗi model)**.
- Ngày **`02/01`** không ngồi chờ: đối soát seal `B-WAVE1` `MT/MB` vào `SLOT2_CNT_S1` (`0` backfill nếu thiếu) + lấy đủ kết quả `01–02/01` cho phép thử `ML` cô lập trên bản sao (`$0,00` API).

## 3. Đào bới / phát hiện

1. **Tách `4` trạng thái cho đủ `17` đầu mục/miền (`4` ML + `3` dẫn xuất + `4` `core_4` + `1` `opus_pc2` + `5` `benchmark_5`):**
   - `CHAY_DAT`: tính thắng/thua `BT` và `ST>=1` theo tập đuôi hợp lệ (`valid_winning_tails`).
   - `BI_CAT_NGAN_SACH`: `counted_in_win_loss=False`, `is_model_error=False`, `bt_hit=None`, `st_ge1=None`.
   - `KHONG_CHAY_HOAC_TRE`: không tính thua, không tính lỗi model.
   - `LOI_MODEL_HOAC_HTTP`: lỗi kỹ thuật/định dạng (giữ nguyên nhãn `LOI_LUOT1_RETRY_BI_CAT_NGAN_SACH` khi lượt 1 lỗi và retry bị cắt ngân sách).
2. **Đối chiếu thật `MN 2027-01-01` (`41` đuôi trúng hợp lệ):**
   - `4/4` ML (`lightgbm_meta ['16','52']`, `xgboost ['13','52']`, `random_forest ['13','16']`, `lstm ['59','13']`) đều `THANG / THANG` (`'59'`, `'16'`, `'13'` nằm trong `41` đuôi trúng).
   - `4/4` `core_4` AI (`claude-opus-4.6`, `gemini-3.5-flash`, `gpt-5-mini`, `kimi-k2.5`) chọn `52`/`35` → đều `THUA / THUA`.
   - `gpt-oss-120b` (`benchmark_5`): `LOI_MODEL_HOAC_HTTP` (`MALFORMED_NO_JSON`, `$0,000406`).
   - `deepseek-v4-pro` (`benchmark_5`): `['16','52']` → `THANG / THANG`.
   - Lưu ý `RM-04`: `n=1` ô live `Hermes v3.1` → **chưa được phép kết luận thắng/thua**.
3. **Sửa đếm `RM-09` trong kiểm tra `F-KEY D+7`:** regex chỉ bắt lỗi xác thực HTTP thật (`HTTP/1.1 401/403`), bỏ qua chuỗi vô hại kiểu `6403 tokens`.

## 4. Hướng xử lý và vì sao chọn

- Cấy bảng `per_model_breakdown` trực tiếp vào scorer (`schema=hermes_v31_vs_final_a_paired_score/1.2`, `scorer_patch="V11418"`) để mọi biên nhận từ `03/01` tự có bảng `17` đầu mục gốc, đồng thời giữ tính toán `RO` trong RAM cho các biên nhận write-once cũ (`MN 01/01`) — **`0` ghi đè dữ liệu live cũ**.
- Dùng đúng **`1` lịch `ONE-SHOT` `task-8915` (`02/01 19:05 VN`)** để tự kiểm `SLOT2_CNT_S1` `MT/MB` và `ML_CAND_0301` `K=3` sau giờ xổ `MB 02/01`, không làm loãng hay chạm `9` lịch `03/01`.

## 5. Đã làm gì

- Ghi nguyên văn yêu cầu Owner `2027-01-01 21:56:32 +07:00` vào `docs/SO_TUONG_TAC_OWNER.md`.
- Sao lưu cục bộ (`backup_pre_v11418/`) và trên `[vps-shadow-hermes]` (`bo_chay_hermes_v31_pre_v11418_20270101.py`, `de9f62823f0c147a`).
- Cập nhật `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` (`0bc3b23e7e120f94`), `van_hanh_hermes_v31_mot_o_live.py` (`c196d4334ee01659`), `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` (`3de8b45bda75342b`).
- Đồng bộ `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` lên `[vps-shadow-hermes]`, chạy `RM-15` (`9/9 PASS`) và xuất `RO` `MN 01/01` (`evidence/goi_3_bien_nhan_mn_20270101_v142_ro.json`).
- Tạo & tự kiểm `chay_doi_soat_0201_slot2_va_ml_cand_0301.py` (`16979accdbe40f81`, `3/3 PASS`), hẹn `task-8915` (`2027-01-02 19:05 VN`).
- Cập nhật `Mục 7.A` (`26/26` mã, `0` đóng non) và nâng version `4` mặt `V11418`.

## 6. Cổng kiểm

- `ket_qua_rm15_per_model_4_trang_thai_v11418.json`: **`all_pass=true`** (`9/9`: `total_17`, `chay_dat=9`, `bi_cat_ngan_sach=3`, `khong_chay_hoac_tre=2`, `loi_model_hoac_http=3`, `retry_blocked_by_budget_count=1`, `pre_live==post_live`: `39` tệp, `95852975e0911fe5`).
- `goi_3_bien_nhan_mn_20270101_v142_ro.json`: `17` đầu mục (`16` đạt / `1` lỗi / `0` cắt NS / `0` không chạy).
- `chay_doi_soat_0201_slot2_va_ml_cand_0301.py --self-test`: **`passed=true`** (`3/3`: missing MT `0` backfill + admit MB, incomplete 01–02 draws blocked, `RM-09` auth regex).
- Quét bảo mật báo cáo & `evidence/`: `0` IPv4, `0` đường dẫn đặc quyền, `0` tiền tố khóa API, `0` hash xác thực, `0` tên máy chủ gốc.

## 7. Vướng vấp

- Không phát sinh lỗi kỹ thuật trong lượt `V11418`; mọi bước chỉnh sửa, đồng bộ, `RM-15`, xuất `RO` và `--self-test` đều qua ngay lần đầu.

## 8. Gỡ về

- Trên `[vps-shadow-hermes]`: sao chép lại `/opt/final-shadow-v3/backups/bo_chay_hermes_v31_pre_v11418_20270101.py` (`de9f62823f0c147a`) vào `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` (`< 15s`, `0` ảnh hưởng `/var/lib/final-shadow-v3/`).
- Cục bộ: bản sao lưu nằm tại `trien_khai_qd112_v11416/backup_pre_v11418/`.

## 9. Theo dõi tiếp

- **`02/01/2027 19:05 VN` (`task-8915`, `F-TOTAL` / `S-ML` / `F-KEY` / `F-LOCK-MN`):** tự chạy đối soát `SLOT2_CNT_S1` `MT/MB`, `F-KEY D+7`, `F-LOCK-MN` và `ML_CAND_0301` `K=3` cô lập (`$0,00` API).
- **`03/01/2027 02:20 VN` (`task-8520`, `F-ML`):** hậu kiểm `RO` lượt chính Auto Retrain `02:00` (`PAUSED_BY_OWNER_HOLD`).
- **`03/01/2027 15:36 → 18:49 VN` (`S-LIVE`):** `9` tác vụ `ONE-SHOT` `Hermes v3.1` (`MN/MT/MB`), trả ngay bảng từng miền + **Câu 2b `17` model/miền**.
- **`04/01/2027 06:40 VN` (`task-8521`, `F-ML`):** hậu kiểm `RO` lượt chạy bù #1 (`06:30`).
- **`7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 (12 báo cáo cũ) · FU-550 · FU-547`.
- **`S-HT`:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## Ba lớp nguồn (§62)

- **`OWNER_SAID`:** `2027-01-01 21:56:32 +07:00` — xác nhận không có lịch Hermes `02/01`, giữ `9` lịch `ONE-SHOT` `03/01` và `Final A`, yêu cầu báo cáo `03/01` tách từng model (`BI_CAT_NGAN_SACH` ≠ thua/lỗi), và ngày `02/01` đối soát `SLOT2_CNT_S1` `MT/MB` + lấy kết quả `01–02/01` cho phép thử `ML` bản sao (nguyên văn tại `CONVERSATION_CONTEXT_V11418_20270101.md`).
- **`CODE_DID`:** `hermes_v31/1.2.0_per_model_score` (`0bc3b23e7e120f94`) đồng bộ `[vps-shadow-hermes]` (`pre_live==post_live`), `relay_hermes_v31/1.4.2` (`c196d4334ee01659`), `RM-15 9/9 PASS`, `MN 01/01 RO` (`16` đạt / `1` lỗi / `0` cắt NS), `chay_doi_soat_0201_slot2_va_ml_cand_0301.py` (`16979accdbe40f81`, `3/3 PASS`), hẹn `task-8915` (`02/01 19:05 VN`).
- **`DOC_SAID`:** `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, `26/26` mã, `0` đóng non), `CHANGELOG.md` / `docs/CURRENT_TRUTH_SSOT.md` / `docs/AUTOMATION_STATE.json` / `docs/AUTOMATION_HISTORY.jsonl` (`V11418`).

TanPhatAI cần làm: rà chéo kết quả `RM-15 9/9` phân loại `4` trạng thái (`evidence/ket_qua_rm15_per_model_4_trang_thai_v11418.json`) và bảng `17` model `MN 2027-01-01` (`evidence/goi_3_bien_nhan_mn_20270101_v142_ro.json`), chuẩn bị đối chiếu kết quả `task-8915` (`02/01 19:05 VN`) và `9/9` biên nhận thật `Hermes v3.1` ngày `03/01/2027` (`15:36–18:49 VN`).
