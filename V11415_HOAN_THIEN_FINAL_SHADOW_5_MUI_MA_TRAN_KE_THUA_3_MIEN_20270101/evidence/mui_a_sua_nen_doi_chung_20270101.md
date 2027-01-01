# Mũi A (V11415) — Sửa nền đối chứng & Kiểm thử hồi quy `Final A` (`A0`)

- **Thời điểm tạo:** `2027-01-01T19:35:07+07:00`
- **Chi phí API mới:** `$0,00` · **Sửa `web/`:** `0` · **Ghi DB / restart:** `0` · **Sửa trực tiếp runner/pilot/biên nhận gốc:** `0`
- **Cờ `a0_reproducible_clean` (cho Mũi D):** **`True`**
- **Ghi chú biên độ kiểm khô patch:**
  - `patch_b_wave1_nv_v_strict_v1_2_5_after_1201.diff`: `rc=0` (`sha16=08f6810f0166125a`)
  - `patch_pilot_exporter_dynamic_denominator_after_1101.diff`: `rc=0` (`sha16=33e8b43ebb595312`)

## 1. Kết quả 8 ca kiểm thử hồi quy `RM-15` hai chiều (`OLD_BUG` vs `NEW_FIX`)

**Tổng hợp:** `8/8` ca **ĐẠT** (`all_passed=True`).

| Ca | Nội dung | Kết quả | Chi tiết chính |
|---|---|---|---|
| `T1` | MN 2027-01-01 (final_bundles.id=1538) — V10640 specialist kích hoạt | **ĐẠT** | OLD_BUG=`['13', '94']` (nuốt `error:TypeError:'int' object...`) → NEW_FIX=`['16', '13']` (khớp 100% `Final A`). Cả `13` & `16` đều trúng; `V10640` đổi BT trúng `13 → 16`, nâng `lo2` từ `1/2 → 2/2`. Giữ cách ly ô `B-WAVE1 MN 01/01`. |
| `T2` | MN 2026-12-29, 2026-12-30, 2026-12-31 — không kích hoạt đổi hạng specialist | **ĐẠT** | 3/3 ngày MN (`29,30,31/12`) khớp `Stage 2` (`0` đổi hạng); `OLD_BUG` vẫn nuốt `TypeError` cả 3 ngày. |
| `T3` | MT & MB (V10640 tắt) — 0 đổi so với Stage 2 | **ĐẠT** | 6/6 ô MT & MB (`V10640` tắt): `reason='disabled'`, `0` đổi. |
| `T4` | Thiếu model_daily_eval / 0 specialist đạt ngưỡng (>=35%, n>=5) | **ĐẠT** | MDE rỗng & dưới ngưỡng (`1/6`, `n=4`): `reason='no_specialists'`, `error=None`, giữ `Stage 2`. |
| `T5` | score_breakdown rỗng / thiếu trường — báo trạng thái thiếu tường minh, không sinh cặp rác | **ĐẠT** | 4/4 ca rỗng/thiếu trường báo lỗi tường minh, `reproduced_lo2=[]`. |
| `T6` | Kiểm chặt kiểu nv_v — chặn TypeError tường minh (RM-15 hai chiều) | **ĐẠT** | 6/6 kiểu sai bị chặn `TypeError('B0_TRACE_TYPE_ERROR')`; control hợp lệ qua. |
| `T7` | Ca PP-1 thật kích hoạt đổi điểm Stage 1 -> Stage 2 khớp Final A | **ĐẠT** | 10 ca PP-1 thật đổi `Stage 1 -> Stage 2` khớp `Final A` (vd: `2026-08-02 MB id=635`: `['52', '73'] -> ['52', '13']`). |
| `T8` | Pilot denominator_note động khớp 11/84 & 11/82 (+ biên 0/84, 5/82) | **ĐẠT** | Chuỗi cứng cũ (`5/84 ... 5/82`) → chuỗi động mới khớp `11/84 & 11/82` (+ biên `0/84`, `5/82`). |

## 2. Quét đối chứng toàn diện (tách riêng tuyệt đối — KHÔNG gộp `435` với `437`)

| Tập dữ liệu | Số ô | Kiểm raw `spj` | Khớp `100%` `Final A` | Chỉ có `seal.json` (chưa có raw `spj` cục bộ) | Lệch | `V10640` đổi hạng | `PP-1` đổi S1→S2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`SET_435`** (`01/08–23/12/2026`, gồm T7 MN) | 435 | 435 | **435/435 (100.0%)** | 0 | 0 | 19 | 10 |
| **`SET_437` — `W_302`** (`01/08–14/11`, loại T7 MN) | 302 | 302 | **302/302 (100.0%)** | 0 | 0 | 14 | 9 |
| **`SET_437` — `W_126`** (`15/11–28/12`, loại T7 MN) | 126 | 126 | **126/126 (100.0%)** | 0 | 0 | 0 | 0 |
| **`SET_437` — `W_9`** (`29/12–31/12`, loại T7 MN) | 9 | 9 | **9/9 (100.0%)** | 0 | 0 | 0 | 0 |
| **`SET_437` tổng** (`W_302+W_126+W_9`, KHÔNG gộp `435`) | 437 | 437 | **437/437 (100.0%)** | 0 | 0 | 14 | 9 |
| **`SET_BWAVE1_12`** (`29/12–01/01`, `NEW_FIX`) | 12 | 10 | **10/10 (100.0%)** | 2/2 (`MT/MB 01/01`) | 0 | 1 | 0 |
| *Đối chứng `SET_BWAVE1_12` (`OLD_BUG`)* | 12 | 10 | 9/10 (90.0%) | 2/2 | **1** (`MN 01/01`) | 0 | 0 |

## 3. Diễn giải đúng ca `MN 2027-01-01` (`final_bundles.id=1538`)

- `Stage 1 (raw_sum)`: `['13', '94']` · `Stage 2 (post_pp1)`: `['13', '94']` (`pp1_events_count=0`).
- `OLD_BUG` (`nv_v` kiểu `dict[str, int]`): `get_override_bt` nuốt `TypeError: 'int' object is not iterable` → trả `['13', '94']` (lệch `Final A`).
- `NEW_FIX` (`nv_v` kiểu `dict[str, list[str]]` + `validate_v10640_inputs`): `V10640` chọn specialist `16` (`specialist_votes=4; rank=3; score=0.2245`) → trả `['16', '13']`, khớp `100%` `Final A`.
- Cả `13` (`Vĩnh Long: Giải tư×2`) và `16` (`Bình Dương: Giải nhất`) đều trúng ở `MN 01/01` → `V10640` **không cứu BT từ thua thành thắng**, mà đổi số BT trúng (`13 → 16`) và nâng số đuôi trúng cặp `lo2` từ `1/2` lên `2/2`. Ô `B-WAVE1 MN 01/01` giữ nguyên trạng thái **CÁCH LY**.

## 4. Danh sách ô lệch chi tiết

- **`SET_435`:** `0` ô lệch (`{}`).
- **`SET_437`:** `0` ô lệch (`{}`).
- **`SET_BWAVE1_12` (`NEW_FIX`):** `0` ô lệch (`{}`).

## 5. Ghi chú ranh giới & tệp đầu ra

- 2 ô `2027-01-01 MT` & `2027-01-01 MB` không có raw `source_predictions_json` cục bộ; biên nhận `seal.json` xác nhận `b0_equals_a_live=True` (`A_LIVE == B0_A_TRACE`). Không SSH hay ghi DB để kéo lại.
- Cả 2 tệp `.diff` chỉ được kiểm khô bằng `git apply --check`, chưa apply lên tệp thật.
- Danh sách tệp đầu ra trong thư mục Mũi A: `patch_b_wave1_nv_v_strict_v1_2_5_after_1201.diff`, `patch_pilot_exporter_dynamic_denominator_after_1101.diff`, `b0_tai_lap_final_a_ban_test.py`, `kiem_thu_hoi_quy_mui_a.py`, `mui_a_sua_nen_doi_chung_20270101.json`, `mui_a_sua_nen_doi_chung_20270101.md`.
