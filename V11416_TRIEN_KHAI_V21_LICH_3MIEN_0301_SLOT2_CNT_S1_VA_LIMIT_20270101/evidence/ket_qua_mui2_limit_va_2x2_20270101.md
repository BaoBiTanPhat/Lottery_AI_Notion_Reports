# MŨI 2 (`V11416` · `QD-112`) — VÁ BẢN SAO `LIMIT` LIÊN MIỀN & TÁCH `2×2` `seed` VS `n_jobs=1`

> **Thời điểm hoàn tất:** `2027-01-01T20:27:56+07:00` · **API trả phí mới:** **`$0,00`** · **Sửa `web/`:** **`0`** · **Sửa DB gốc:** **`0`** · **Ghi `/var/lib/final-shadow-v3/`:** **`0`** · **Git commit/push:** **`0`**.
> **Chứng minh an toàn `srv2277540`:** `pre_live == post_live` = **`True`** · Sandbox xóa sạch = **`True`** · Tiến trình mồ côi = **`0`** · Quét bảo mật = **`0`** hits.

## 1. VIỆC 1 — Truy gốc, vá bản sao & hồi quy `LIMIT` liên miền (`MN / MT / MB`)

### 1.1. Tệp live kéo RO (sau `F-BT v1.0`) & kiểm khớp DB
- DB snapshot `vietnix` RO: `max_date = 2027-01-01`, `total_rows = 16198`.
- `SHA-16 LF` các tệp live chính:
  - `meta_data_collector.py`: `38342e00e49a479f`
  - `statistical_analyzer.py`: `decc917f8d9f60b0`
  - `station_identity.py`: `245822c600701287`
- Đối chiếu hàm `V0_LIVE_BASE` trong harness == `_get_cross_region_momentum` live gốc trên cả `21` ô × `3` miền: **`True`** (lệch: `[]`).
- Kiểm kê nhãn miền lệch: **`229`** dòng trên **`103`** ngày (`2020-04-24..2021-10-21`): `{'MN->MT': 229}`.
- Kiểm tra mọi chỗ đọc `lottery_results`:
  - `meta_data_collector.py:94` (`get_actual_tails_for_date`): `has_limit=False`, `has_secondary_order=False`
  - `meta_data_collector.py:126` (`get_available_dates`): `has_limit=False`, `has_secondary_order=False`
  - `meta_data_collector.py:261` (`_get_cross_region_momentum`): `has_limit=True`, `has_secondary_order=False`
  - `statistical_analyzer.py:7` (`<module>`): `has_limit=False`, `has_secondary_order=False`
  - `statistical_analyzer.py:75` (`get_recent_results`): `has_limit=False`, `has_secondary_order=False`
  - `statistical_analyzer.py:723` (`run_full_analysis`): `has_limit=False`, `has_secondary_order=False`

### 1.2. Phép thử 1 — Bất biến `Bến Tre` T3 (`DB_FULL` vs `DB_NO_BENTRE_T3`, xóa `346` dòng, `21` ô `26/12..01/01`)
| Cấu hình | `MN` (ô lệch / `max_abs_diff`) | `MT` (ô lệch / `max_abs_diff`) | `MB` (ô lệch / `max_abs_diff`) |
|---|---:|---:|---:|
| `V0_LIVE_BASE` | 0/7 (`0.0`) | 7/7 (`0.153`) | 0/7 (`0.0`) |
| `V1_EXCL_BENTRE_ONLY` | 0/7 (`0.0`) | 7/7 (`0.091`) | 0/7 (`0.0`) |
| `V2_PER_REGION_DATE_WINDOW` | 0/7 (`0.0`) | 0/7 (`0.0`) | 0/7 (`0.0`) |
| `V3_PER_REGION_PLUS_CANON_229` | 0/7 (`0.0`) | 0/7 (`0.0`) | 0/7 (`0.0`) |

### 1.3. Phép thử 2 — Bất biến `LIMIT` chéo miền (đích `MT`, thêm/bớt dòng `MN` ở ngày biên `D-10..D-18`, `7` ngày `26/12..01/01`)
| Cấu hình | `ADD_MN_BORDER`: ô `MT` đổi momentum / đổi dòng `MB` / đổi ngày `MB` / `delta MB` / `max_abs_diff` | `DROP_MN_BORDER`: ô `MT` đổi momentum / đổi dòng `MB` / đổi ngày `MB` / `delta MB` / `max_abs_diff` |
|---|---|---|
| `V0_LIVE_BASE` | 7/7 / 7/7 / 7/7 / `[-3, -2]` / `0.4` | 7/7 / 7/7 / 7/7 / `[6, 7]` / `0.428` |
| `V1_EXCL_BENTRE_ONLY` | 7/7 / 7/7 / 7/7 / `[-3, -2]` / `0.4` | 7/7 / 7/7 / 7/7 / `[6, 7]` / `0.45` |
| `V2_PER_REGION_DATE_WINDOW` | 0/7 / 0/7 / 0/7 / `[0, 0]` / `0.0` | 0/7 / 0/7 / 0/7 / `[0, 0]` / `0.0` |
| `V3_PER_REGION_PLUS_CANON_229` | 0/7 / 0/7 / 0/7 / `[0, 0]` / `0.0` | 0/7 / 0/7 / 0/7 / `[0, 0]` / `0.0` |

### 1.4. Phép thử 3a — Tác động trước/sau trên cửa sổ hiện đại `21` ô (`2026-12-26..2027-01-01`)
| Phép so | `MN` (ô đổi / `max_abs_diff`) | `MT` (ô đổi / `max_abs_diff`) | `MB` (ô đổi / `max_abs_diff`) |
|---|---:|---:|---:|
| `V0_vs_V1` | 0/7 (`0.0`) | 7/7 (`0.137`) | 0/7 (`0.0`) |
| `V1_vs_V2` | 7/7 (`0.75`) | 7/7 (`0.518`) | 7/7 (`0.75`) |
| `V0_vs_V2` | 7/7 (`0.75`) | 7/7 (`0.609`) | 7/7 (`0.75`) |
| `V2_vs_V3` | 0/7 (`0.0`) | 0/7 (`0.0`) | 0/7 (`0.0`) |

Số ngày lịch & số dòng thực tế từ `MB` và `MN` nạp vào `MT` qua `7` ngày `26/12..01/01`:
| Cấu hình | `MB` ngày lịch `[min, max]` | `MB` dòng `[min, max]` | `MN` ngày lịch `[min, max]` | `MN` dòng `[min, max]` |
|---|---:|---:|---:|---:|
| `V0_LIVE_BASE` | `[16, 17]` | `[16, 17]` | `[17, 17]` | `[53, 54]` |
| `V1_EXCL_BENTRE_ONLY` | `[16, 17]` | `[16, 17]` | `[17, 17]` | `[50, 52]` |
| `V2_PER_REGION_DATE_WINDOW` | `[7, 7]` | `[7, 7]` | `[7, 7]` | `[21, 21]` |
| `V3_PER_REGION_PLUS_CANON_229` | `[7, 7]` | `[7, 7]` | `[7, 7]` | `[21, 21]` |

### 1.5. Phép thử 3b — Tác động `V2` vs `V3` (cửa sổ lịch sử `2020-04-24..2021-10-21` và sau `2021-11-01`)
| Miền | `2020-04-24..2021-10-21` (số ngày kiểm / ô đổi momentum / `max_abs_diff` / ô có dòng đổi miền) | `>= 2021-11-01` (số ngày kiểm / ô đổi / `max_abs_diff`) |
|---|---:|---:|
| `MN` | 546 / 24 / `0.252` / 115 (1638 lượt dòng) | 1888 / 0 / `0.0` |
| `MT` | 546 / 115 / `0.833` / 0 (0 lượt dòng) | 1888 / 0 / `0.0` |
| `MB` | 546 / 24 / `0.252` / 115 (1638 lượt dòng) | 1888 / 0 / `0.0` |

### 1.6. Diff vá sạch (`V2_PER_REGION_DATE_WINDOW`) & kiểm `git apply --check`
- **Lựa chọn:** **`V2_PER_REGION_DATE_WINDOW`** (`patch_fix_cross_region_limit_per_region_window.diff`, `3613` B, `sha16_lf=58bc14655db3091b`).
- **Lý do chọn `V2` thay vì `V3`:** `V2` chỉ sửa đúng `1` tệp `meta_data_collector.py`, triệt tiêu **100%** cả rò `Bến Tre` T3 (`0.0`) lẫn đẩy dòng `LIMIT` chéo miền (`0.0`), không thêm bảng ánh xạ miền mới vào `station_identity.py`. `V2` và `V3` cho kết quả **giống hệt `0.0`** trên toàn bộ dữ liệu hiện đại từ `2021-11-01` đến `2027-01-01` (`229` dòng lệch nhãn chỉ nằm ở `2020-04-24..2021-10-21`, nên tách thành hạng mục dữ liệu lịch sử riêng nếu cần sau).
- **Kiểm áp trên bản sao:** `git apply --check rc=0`, `git apply rc=0`, `applied_matches_expected=True`, `py_compile_ok=True`. (`38342e00e49a479f` → `8424964730601dcb`).

## 2. VIỆC 2 — Tách `2×2` biến `seed` vs `n_jobs=1` (`LightGBM`, `XGBoost`, `RandomForest`, `Top-30` giữ cứng)

- Môi trường `srv2277540`: `{'lightgbm': '4.6.0', 'xgboost': '3.2.0', 'sklearn': '1.7.2', 'numpy': '2.2.6', 'cpu_count': 2}`.
- Dữ liệu: `cutoff 2026-12-25`, chấm `21` ô `2026-12-26..2027-01-01 (21 cells, Top-30 fixed)`, lặp **`K=2`** lượt/cấu hình (`8` lượt huấn luyện cô lập).
- **Lưu ý trung thực về code live:** trong `web/backend/` live hiện nay, `meta_data_collector.py:362` (`random.sample`) và `meta_learner.py` (`LightGBM`) **chưa ghim seed**, còn `ml_models.py` (`XGBoost`, `RandomForest`) **đã có sẵn `random_state=42`** (riêng `XGBClassifier` chưa ghi `n_jobs`, `RandomForestClassifier` ghi `n_jobs=-1`). Do đó biến `seed=UNPINNED` tái hiện đúng trạng thái live hiện tại!

| Cấu hình | `seed` | `n_jobs` | `CSV SHA` giống (`3` miền) | Model | `artifact SHA-256` (`2/2`?) | `max_abs_prob_diff` | Ô đổi cặp / `#1` / `#2` (`21` ô) |
|---|---|---:|---|---|---:|---:|---:|
| `U_MULTI` | `UNPINNED` | `-1` | `False` | `lightgbm_meta` | `0/3` | `3.004e-01` | 16/10/16 |
| `U_MULTI` | `UNPINNED` | `-1` | `False` | `xgboost` | `0/9` | `2.023e-01` | 19/10/18 |
| `U_MULTI` | `UNPINNED` | `-1` | `False` | `random_forest` | `0/9` | `7.593e-02` | 16/7/15 |
| `P_MULTI` | `PINNED` | `-1` | `True` | `lightgbm_meta` | `3/3` | `0.000e+00` | 0/0/0 |
| `P_MULTI` | `PINNED` | `-1` | `True` | `xgboost` | `9/9` | `0.000e+00` | 0/0/0 |
| `P_MULTI` | `PINNED` | `-1` | `True` | `random_forest` | `9/9` | `2.220e-16` | 0/0/0 |
| `U_SINGLE` | `UNPINNED` | `1` | `False` | `lightgbm_meta` | `0/3` | `3.245e-01` | 18/12/17 |
| `U_SINGLE` | `UNPINNED` | `1` | `False` | `xgboost` | `0/9` | `2.807e-01` | 19/13/18 |
| `U_SINGLE` | `UNPINNED` | `1` | `False` | `random_forest` | `0/9` | `1.180e-01` | 15/8/14 |
| `P_SINGLE` | `PINNED` | `1` | `True` | `lightgbm_meta` | `3/3` | `0.000e+00` | 0/0/0 |
| `P_SINGLE` | `PINNED` | `1` | `True` | `xgboost` | `9/9` | `0.000e+00` | 0/0/0 |
| `P_SINGLE` | `PINNED` | `1` | `True` | `random_forest` | `9/9` | `0.000e+00` | 0/0/0 |

## 3. Chứng minh an toàn & bảo mật

- **`pre_live == post_live` (`/var/lib/final-shadow-v3/`):** **`True`** (`count=39→39`, `bytes=53291128→53291128`, `sha16=95852975e0911fe5→95852975e0911fe5`).
- **Sandbox `/var/tmp`:** `/var/tmp/mui2_v11416_20270101_202205` đã xóa sạch = **`True`**, tiến trình mồ côi = **`0`**, số mục `/var/tmp` sau dọn = `7`.
- **Quét bảo mật (`.py` / `.diff` / `.json` / `.md`):** `0` hits.

