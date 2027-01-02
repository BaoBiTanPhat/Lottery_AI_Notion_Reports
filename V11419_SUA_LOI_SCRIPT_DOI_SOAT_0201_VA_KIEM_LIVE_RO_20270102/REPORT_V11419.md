# REPORT V11419 — Sửa `8` lỗi thật trong script đối soát `02/01` (`task-8915`), bổ sung cột `ST` chính thức (`03/01`) & kiểm đầu-cuối `RO` thật (`$0,00` API)

> **Phiên bản:** `V11419` · **Quyết định:** `QD-112` · **Chi phí API trả phí mới:** **`$0,00`**
> **Cảnh báo `1` mục đến hạn hôm nay:** `FU-501 · TK0201 · G6 01/01` (đã đạt `D0=01/01`, đang theo dõi `7` ngày tới `D+7=08/01/2027`).
> **Cảnh báo `7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 (12 báo cáo cũ) · FU-550 · FU-547`.
> **Nhắc hạn VPS:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## 1. Tóm tắt

- **Kiểm trực tiếp `RO` hai VPS & `19` lịch (`2027-01-02 12:30–12:45 VN`):** cả hai máy chủ đều sạch (`[vps-final]` `active`/`200`/cờ `.retrain_pause_owner_hold` `0o644`/`28` model `675925912cc189ac`; `[vps-shadow-hermes]` `0bc3b23e7e120f94`/`39` tệp `95852975e0911fe5`/`78,56G` trống); `12/12` `manage_task` + `7/7` daemon `B-WAVE1`/`Pilot` đều `RUNNING`; Windows Task Scheduler `Disabled` (`2/2`).
- **Phát hiện và sửa dứt điểm `8` lỗi thật trước giờ `task-8915` (`19:05 VN` tối nay)** trong `chay_doi_soat_0201_slot2_va_ml_cand_0301.py` (`35b313117400d685`) và `khung_do_dao_dong_seed_va_tach_bien_ml_cand_0301.py` (`17c3aaf31e50421d`), vốn sẽ khiến lượt chạy `19:05 VN` bị crash SQL hoặc chặn oan `6/6` kỳ xổ.
- **Tăng cường bảng báo cáo `03/01 18:49 VN` (`bo_truy_goc_4_cau_va_tach_don_bien_v11417.py`, `0c1b2609a4aa80f0`):** thêm cột **`ST` chính thức**, nhánh `HERMES_V31_THIEU_BIEN_NHAN` (không tính thiếu thành thua) và tự kết luận `stage_7_conclusion` từ `ranked_top5`.
- **Chứng minh bằng thực thi thật (`$0,00` API, `0` lộ số trước xổ `02/01`):** **`--self-test 5/5 PASS`** và **`--smoke-live-ro all_checks_passed=true`** trên `[vps-final]` `RO` (`01/01` hậu xổ) + `[vps-shadow-hermes]` `/var/tmp` (`nice -n 19`, `days_back=45`, `K=2`, `66,04s`, `pre_live==post_live`).

## 2. Owner yêu cầu gì (nguyên văn)

Xem nguyên văn đầy đủ (`2027-01-02 12:27:28 +07:00`) trong `CONVERSATION_CONTEXT_V11419_20270102.md` và `docs/SO_TUONG_TAC_OWNER.md`. Tóm tắt:
- Xác nhận sẵn sàng chạy theo lịch đã duyệt (`0` cần chốt thêm cho `03/01`, `0` mở thêm lịch Hermes `02/01`, gia hạn Hermes trước `15/01/2027`); không gửi báo cáo «đã chuẩn bị» suông nếu không có sự cố mới.

## 3. Đào bới / phát hiện

Kiểm trực tiếp `RO` hai máy chủ và bộ lập lịch ngày `02/01` phát hiện **`8` lỗi thực tế** trong script chuẩn bị cho `task-8915`:
1. Sai tên cột SQL `predictions` (`region`/`model`/`predicted_at`/`is_shadow` không tồn tại; cột thật là `target_region`/`ai_model`/`date`/`run_source`/`late`/`reasoning_tokens`).
2. `_extract_tails` chỉ đọc giá trị `list`, bỏ sót các giải dạng chuỗi đơn (`str`) trong `prizes_json` (`Giải Đặc Biệt`, `Giải nhất`, `Giải tám`...) khiến kiểm `18`/`27` đuôi luôn trượt.
3. Lệch tên đài `TP. HCM` (DB) vs `TP.HCM` (ma trận) trong `verify_six_draws_0101_0201_complete()` khiến cổng `6/6` ngày Thứ Bảy `02/01` luôn chặn oan.
4. Schema SQLite sandbox thiếu cột `id INTEGER PRIMARY KEY` mà `meta_data_collector.py` cần.
5. `HERMES_CODE_FILES` thiếu tệp (`6` thay vì `8`) và sai cấu trúc thư mục `web/backend` trong `/var/tmp`.
6. Lệnh áp diff `V2 LIMIT` dùng `patch -p3` thay vì `-p1` trong `web/backend/` và nuốt lỗi âm thầm (`return` không fail-loud).
7. Nhánh `ML_CAND_0301` dùng dữ liệu Gaussian tổng hợp thay vì huấn luyện thật `LightGBM / XGBoost / RandomForest`.
8. Thiếu `try...finally` bảo đảm dọn sạch `/var/tmp` và thiếu kiểm `28` model SHA16 / cờ tạm hoãn / `health=200` trong `bien_nhan_doi_soat`.

## 4. Hướng xử lý và vì sao chọn

- Sửa ngay tại nguồn trước giờ nổ `task-8915` (`19:05 VN`) vì đây là **sự cố kỹ thuật thật** sẽ làm hỏng biên nhận đối soát `02/01`, không phải báo cáo «đã chuẩn bị» suông.
- Khi chạy `--smoke-live-ro`, khóa cứng dùng ngày lịch sử hậu xổ **`2027-01-01`** (`eval_dates=["2026-12-31","2027-01-01"]`) và **không truy vấn `main_numbers`/`bach_thu`/`lo2`/`songthu`** trong `_vietnix_ro_audit_and_export`, bảo đảm `0` lộ số `2027-01-02` trước giờ xổ.

## 5. Đã làm gì

- Ghi nguyên văn lời Owner `2027-01-02 12:27:28 +07:00` vào `docs/SO_TUONG_TAC_OWNER.md`.
- Sao lưu `3` tệp vào `trien_khai_qd112_v11416/backup_pre_v11419/`.
- Cập nhật `khung_do_dao_dong_seed_va_tach_bien_ml_cand_0301.py` (`17c3aaf31e50421d`), `chay_doi_soat_0201_slot2_va_ml_cand_0301.py` (`35b313117400d685`), `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` (`0c1b2609a4aa80f0`).
- Chạy `--self-test` (`5/5 PASS`), làm mới báo cáo `4` câu `01/01` (`evidence/ket_qua_tach_don_bien_va_truy_4_cau_v11417.md`), và chạy `--smoke-live-ro` (`evidence/bien_nhan_kiem_live_ro_va_sua_script_0201_v11419.json`).
- Cập nhật `Mục 7.A` (`26/26` mã, `0` đóng non) và nâng `4` mặt `V11419`.

## 6. Cổng kiểm

- **`chay_doi_soat_0201_slot2_va_ml_cand_0301.py --self-test`:** **`5/5 PASS`** (`SLOT2` thiếu MT `0` backfill + nhận MB, chặn `01–02/01` chưa đủ, `TP. HCM` + `str/list` `18/27` đạt `6/6`, `RM-09` auth regex, `V2 LIMIT git apply --check`).
- **`--smoke-live-ro` (`66,04s`, `$0,00` API, `01/01` hậu xổ):** **`all_checks_passed=true`**:
  - `[vps-final]` `RO`: `active`, `/api/health=200`, cờ `0o644`, `28` model khớp (`675925912cc189ac` / `6f117875c374e892`), `gpt_oss` `3/3` miền (`MN/MT/MB`), `0` HTTP `401/403` (`8.197` dòng journal), `01/01` `3/3` ô đài đủ giải.
  - `[vps-shadow-hermes]` `/var/tmp` (`nice -n 19`, `days_back=45`, `K=2`): `patch -p1 rc=0`, `v0_vs_v2_20270103_momentum` lệch `100/100` đuôi (`MN 0.583 · MT 0.5 · MB 0.583`); `UNPINNED_V0` (`0/3 · 0/9 · 0/9`, flips `5/6 · 6/6 · 3/6`); **`PINNED_V0` (`3/3 · 9/9 · 9/9`, flips `0/6 · 0/6 · 0/6`, `max_diff=0.0`)**; `PINNED_V0 vs V2 LIMIT` (flips `6/6 · 6/6 · 5/6`, `max_diff=0.818 / 0.583 / 0.270`); `sandbox_cleaned=true`; `pre_live==post_live=true` (`39` tệp, `95852975e0911fe5`).
- Quét bảo mật báo cáo & `evidence/`: `0` IPv4, `0` đường dẫn đặc quyền, `0` tiền tố khóa API, `0` hash xác thực, `0` tên máy chủ gốc, `0` số dự đoán `2027-01-02`.

## 7. Vướng vấp

- Ở lượt kiểm `RO` đầu tiên trong phiên, truy vấn thử `[vps-final]` gặp đúng lỗi `no such column: region` — xác nhận trực tiếp lỗi thật trong script `V11418` và dẫn tới việc rà ra đủ `8` lỗi ở Mục 3.

## 8. Gỡ về

- Nếu cần hoàn nguyên `3` tệp cục bộ: chép lại từ `trien_khai_qd112_v11416/backup_pre_v11419/`. Không có thay đổi nào trên `[vps-final]` hay `[vps-shadow-hermes]` nên không cần gỡ trên VPS.

## 9. Theo dõi tiếp

- **`02/01/2027 19:05 VN` (`task-8915`):** tự chạy `chay_doi_soat_0201_slot2_va_ml_cand_0301.py --run-live-ro --date 2027-01-02` (`days_back=300`, `K=3`, `0` backfill).
- **`03/01/2027 02:20 VN` (`task-8520`, `F-ML`):** hậu kiểm `RO` lượt chính Auto Retrain `02:00` (`PAUSED_BY_OWNER_HOLD`).
- **`03/01/2027 15:36 → 18:49 VN` (`S-LIVE`):** `9` tác vụ `ONE-SHOT` `Hermes v3.1` (`MN/MT/MB`), trả ngay bảng `BT`/`ST` từng miền + **Câu 2b `17` model/miền**.
- **`04/01/2027 06:40 VN` (`task-8521`, `F-ML`):** hậu kiểm `RO` lượt chạy bù #1 (`06:30`).
- **`1` mục đến hạn hôm nay:** `FU-501 · TK0201 · G6 01/01` (đã đạt `D0=01/01`, chờ `D+7=08/01/2027`).
- **`7` mục quá hạn giữ nguyên:** `FU-545 · FU-496 · FU-546 · FU-493 · FU-551 (12 báo cáo cũ) · FU-550 · FU-547`.
- **`S-HT`:** **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

## Ba lớp nguồn (§62)

- **`OWNER_SAID`:** `2027-01-02 12:27:28 +07:00` — xác nhận sẵn sàng chạy lịch `03/01`, không cần chốt thêm, gia hạn Hermes trước `15/01/2027`, không gửi báo cáo «đã chuẩn bị» nếu không có sự cố mới (nguyên văn tại `CONVERSATION_CONTEXT_V11419_20270102.md`).
- **`CODE_DID`:** phát hiện & sửa `8` lỗi thật trong `chay_doi_soat_0201_slot2_va_ml_cand_0301.py` (`35b313117400d685`), `khung_do_dao_dong_seed_va_tach_bien_ml_cand_0301.py` (`17c3aaf31e50421d`), `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` (`0c1b2609a4aa80f0`); đạt **`--self-test 5/5 PASS`** và **`--smoke-live-ro all_checks_passed=true`** (`pre_live==post_live`, `0` lộ số `2027-01-02`).
- **`DOC_SAID`:** `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, `26/26` mã, `0` đóng non), `CHANGELOG.md` / `docs/CURRENT_TRUTH_SSOT.md` / `docs/AUTOMATION_STATE.json` / `docs/AUTOMATION_HISTORY.jsonl` (`V11419`).

TanPhatAI cần làm: rà chéo biên nhận kiểm `RO` đầu-cuối (`evidence/bien_nhan_kiem_live_ro_va_sua_script_0201_v11419.json`) xác nhận `8` lỗi đã sửa sạch trước giờ `task-8915` (`02/01 19:05 VN`), và chuẩn bị đối chiếu kết quả `02/01 19:05 VN`, `03/01 02:20 VN` cùng `9/9` biên nhận thật `Hermes v3.1` ngày `03/01/2027`.
