# Mũi D (V11415) — Soi luật, Sổ điểm `TOTAL`, Truy nguyên 5 chặng & Ma trận Kế thừa `§2`

> Sinh lúc `2027-01-01T19:36:55+07:00` · API mới: **`$0,00`** · Sửa `web/`: **`0`** · Ghi DB / restart `vietnix`: **`0`** · Quét bảo mật: **`clean=True`**. Tách cứng mẫu: `HIST_435`, `HIST_437` *(chỉ giải trình 7/3 vs 6/3)*, `LIVE_HERMES_V31`, `LIVE_B_WAVE1`, `ARCHIVE_SV2_WAVE1`.

## D.1 — Truy nguyên đường đi 5 chặng (`KHONG_SINH → BI_LOC → KHONG_DUOC_BAU → THUA_DIEM → BI_DOI_O_BUOC_CHOT`)

### 1. `LIVE_HERMES_V31` — `MN 2027-01-01` (`1` ô, `Final A=['16', '13']` vs `Hermes=['52', '13']`)
- Kiểm khớp thập phân: `{'52_eq_5.25': True, '13_eq_2.75': True, '35_eq_2.50': True, '16_eq_1.75': True, '13_minus_35_eq_0.25': True, '59_eq_1.00': True, '28_eq_0.75': True, 'sum_all_voting_points': '14.00', 'expected_8_voting_tickets_x_1.75': '14.00'}`
- Phân bố chặng của **`41` đuôi trúng**: `{'KHONG_SINH': 19, 'KHONG_DUOC_BAU': 19, 'DUOC_CHON_TOP2': 1, 'THUA_DIEM': 2}`
- **4 số ngoài Top-2 có phiếu hoặc trọng tâm:**
  - **`52`** (`DUOC_CHON_TOP2`): hạng `1` (`5.25`) · ML30=`True`, Stat30=`True` · bầu tính điểm: `['ai_p0:claude-opus-4.6(#1)', 'ai_p0:gemini-3.5-flash(#2)', 'ai_p0:gpt-5-mini(#1)', 'ai_p0:kimi-k2.5(#1)', 'ml:lightgbm_meta(#2)', 'ml:xgboost(#2)']` · không tính điểm: `['ai_bench:deepseek-v4-pro(#2)', 'ai_bench:claude-sonnet-5(#2)', 'ai_bench:deepseek-v4.1-flash(#2)', 'ai_bench:gemini-3-flash-preview(#2)', 'ai_pc2:claude-opus-4.6(#1)', 'derived:smart-ensemble(#1)', 'derived:combo-super(#1)']`
  - **`35`** (`THUA_DIEM`): hạng `3` (`2.50`) · ML30=`True`, Stat30=`True` · bầu tính điểm: `['ai_p0:claude-opus-4.6(#2)', 'ai_p0:gemini-3.5-flash(#1)', 'ai_p0:kimi-k2.5(#2)']` · không tính điểm: `['ai_bench:claude-sonnet-5(#1)', 'ai_bench:deepseek-v4.1-flash(#1)', 'ai_bench:gemini-3-flash-preview(#1)']`
  - **`59`** (`THUA_DIEM`): hạng `5` (`1.00`) · ML30=`True`, Stat30=`True` · bầu tính điểm: `['ml:lstm(#1)']` · không tính điểm: `[]`
  - **`28`** (`THUA_DIEM`): hạng `6` (`0.75`) · ML30=`None`, Stat30=`None` · bầu tính điểm: `['ai_p0:gpt-5-mini(#2)']` · không tính điểm: `[]`
- Các đuôi trúng **đã được bầu hoặc xuất hiện ở nhóm lọc/thua điểm**:
  - **`01`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`02`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`06`** (`KHONG_DUOC_BAU`): Bình Dương(1), Vĩnh Long(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`11`** (`KHONG_DUOC_BAU`): Vĩnh Long(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`13`** (`DUOC_CHON_TOP2`): Vĩnh Long(2) · hạng `2` (`2.75`) · ML30=`True`, Stat30=`False` · tính điểm: `['ml:xgboost(#1)', 'ml:random_forest(#1)', 'ml:lstm(#2)']` · không tính: `['derived:smart-ml(#1)', 'derived:smart-ensemble(#2)', 'derived:combo-super(#2)']`
  - **`16`** (`THUA_DIEM`): Bình Dương(1) · hạng `4` (`1.75`) · ML30=`True`, Stat30=`False` · tính điểm: `['ml:lightgbm_meta(#1)', 'ml:random_forest(#2)']` · không tính: `['ai_bench:deepseek-v4-pro(#1)', 'ai_pc2:claude-opus-4.6(#2)', 'derived:smart-ml(#2)']`
  - **`18`** (`KHONG_DUOC_BAU`): Vĩnh Long(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`19`** (`KHONG_DUOC_BAU`): Bình Dương(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`20`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`21`** (`KHONG_DUOC_BAU`): Vĩnh Long(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`29`** (`KHONG_DUOC_BAU`): Bình Dương(1), Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`38`** (`KHONG_DUOC_BAU`): Bình Dương(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`44`** (`KHONG_DUOC_BAU`): Vĩnh Long(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`48`** (`KHONG_DUOC_BAU`): Bình Dương(1), Vĩnh Long(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`51`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`54`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`59`** (`THUA_DIEM`): Vĩnh Long(1) · hạng `5` (`1.00`) · ML30=`True`, Stat30=`True` · tính điểm: `['ml:lstm(#1)']` · không tính: `[]`
  - **`62`** (`KHONG_DUOC_BAU`): Bình Dương(1) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`63`** (`KHONG_DUOC_BAU`): Trà Vinh(2) · hạng `None` (`None`) · ML30=`True`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`81`** (`KHONG_DUOC_BAU`): Bình Dương(1), Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`
  - **`96`** (`KHONG_DUOC_BAU`): Trà Vinh(1) · hạng `None` (`None`) · ML30=`True`, Stat30=`False` · tính điểm: `[]` · không tính: `[]`
  - **`97`** (`KHONG_DUOC_BAU`): Bình Dương(1), Vĩnh Long(2) · hạng `None` (`None`) · ML30=`False`, Stat30=`True` · tính điểm: `[]` · không tính: `[]`

### 2. `LIVE_B_WAVE1` — Đủ `12` ô (`2026-12-29..2027-01-01`: `11` ô hợp lệ + `1` ô cách ly `2027-01-01 MN`)

| Nhánh (`11` ô hợp lệ) | Ô đổi | `BT` cứu | `BT` mất | `ST` cứu | `ST` mất | `raw_hits` (+/−) |
|---|---:|---|---|---|---|:---:|
| **`B0_A_TRACE`** | 0/11 | — | — | — | — | +0/−0 |
| **`A_FIX`** | 0/11 | — | — | — | — | +0/−0 |
| **`B1_D6_CAP40`** | 8/11 | 2026-12-29 MT:24->18 | 2026-12-30 MB:44->91, 2026-12-30 MT:76->38 | — | — | +1/−0 |
| **`B2_EQ_ELIG`** | 3/11 | — | — | — | — | +0/−0 |
| **`B2_FIX`** | 3/11 | — | — | — | — | +0/−0 |
| **`B3_CNT_S1`** | 9/11 | — | — | 2027-01-01 MB:['19', '34']->['19', '79'] | 2026-12-29 MT:['24', '18']->['24', '82'] | +1/−1 |

| Ngày · Miền | Cách ly? | `A_LIVE` (`BT`/`ST`) | `B1_D6_CAP40` | `B2_EQ_ELIG` | `B3_CNT_S1` | Chặng biến đổi chính |
|---|---|---|---|---|---|---|
| `2026-12-29 MB` | hợp lệ | `['83', '10']` (0/0) | `['52', '83']` (+0/+0) | `['83', '33']` (+0/+0) | `['33', '83']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_CA_CAP |
| `2026-12-29 MN` | hợp lệ | `['81', '10']` (0/0) | `['45', '13']` (+0/+0) | `['81', '10']` (+0/+0) | `['10', '81']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_CA_CAP |
| `2026-12-29 MT` | hợp lệ | `['24', '18']` (0/1) | `['18', '24']` (+1/+0) | `['24', '18']` (+0/+0) | `['24', '82']` (+0/-1) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2026-12-30 MB` | hợp lệ | `['44', '91']` (1/1) | `['91', '44']` (-1/+0) | `['44', '91']` (+0/+0) | `['44', '31']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2026-12-30 MN` | hợp lệ | `['75', '45']` (1/1) | `['45', '75']` (+0/+0) | `['75', '45']` (+0/+0) | `['75', '45']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:GIU_NGUYEN |
| `2026-12-30 MT` | hợp lệ | `['76', '38']` (1/1) | `['38', '76']` (-1/+0) | `['76', '82']` (+0/+0) | `['76', '82']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2026-12-31 MB` | hợp lệ | `['80', '82']` (1/1) | `['80', '44']` (+0/+0) | `['80', '82']` (+0/+0) | `['80', '86']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_SLOT2 · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2026-12-31 MN` | hợp lệ | `['13', '23']` (0/0) | `['23', '13']` (+0/+0) | `['13', '78']` (+0/+0) | `['13', '96']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_CA_CAP · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2026-12-31 MT` | hợp lệ | `['45', '07']` (1/1) | `['45', '07']` (+0/+0) | `['45', '07']` (+0/+0) | `['45', '07']` (+0/+0) | B1:GIU_NGUYEN · B3:GIU_NGUYEN |
| `2027-01-01 MB` | hợp lệ | `['19', '34']` (0/0) | `['19', '34']` (+0/+0) | `['19', '34']` (+0/+0) | `['19', '79']` (+0/+1) | B1:GIU_NGUYEN · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |
| `2027-01-01 MN` | **CÁCH LY** | `['16', '13']` (1/1) | `['94', '13']` (-1/+0) | `['13', '16']` (+0/+0) | `['13', '16']` (+0/+0) | B1:BI_DOI_O_BUOC_CHOT_BT · B3:BI_DOI_O_BUOC_CHOT_CA_CAP |
| `2027-01-01 MT` | hợp lệ | `['78', '44']` (0/0) | `['78', '44']` (+0/+0) | `['78', '44']` (+0/+0) | `['78', '01']` (+0/+0) | B1:GIU_NGUYEN · B3:BI_DOI_O_BUOC_CHOT_SLOT2 |

### 3. `ARCHIVE_SV2_WAVE1` (`9` ô lưu trữ `26–28/12/2026`, KHONG gop mau)
- `BT`: `{'CUNG_TRUOT': 5, 'KHONG_DU_CHUNG_CU': 1, 'SHADOW_CUU_KY': 2, 'SHADOW_MAT_KY': 1}` · `ST`: `{'CUNG_TRUNG': 4, 'KHONG_DU_CHUNG_CU': 3, 'CUNG_TRUOT': 1, 'SHADOW_MAT_KY': 1}`

## D.2 — Giải trình chính xác chênh lệch `7/3` vs `6/3` trên `HIST_437` *(chỉ dùng để giải trình!)*

- `EXP_3` trên nền **`V10640 OFF`**: `ST` **`+6/−3`** (ròng `+3`).
- `EXP_3` trên nền **`V10640 ON`**: `ST` **`+7/−3`** (ròng `+4`).
- Phân bổ theo miền: `{'MN': {'off_r': 1, 'off_l': 1, 'on_r': 2, 'on_l': 1}, 'MT': {'off_r': 3, 'off_l': 0, 'on_r': 3, 'on_l': 0}, 'MB': {'off_r': 2, 'off_l': 2, 'on_r': 2, 'on_l': 2}}` · Số ô tạo chênh lệch: **`1`**.
  - **`2026-08-09 MN`** (CN, W_302): `A_off=['22', '36']` → `EXP3_off=['22', '36']` (`ΔST=+0`) | `A_on=['54', '22']` → `EXP3_on=['54', '78']` (`ΔST=+1`) | `n_win=44` | `hits={'A_off': {'22': False, '36': True}, 'A_on': {'54': False, '22': False}, 'EXP3_off': {'22': False, '36': True}, 'EXP3_on': {'54': False, '78': True}}` | `winning_tails=01,04,06,08,11,13,16,17,19,20,23,25,26,30,31,33,34,35,36,38,41,42,44,46,48,50,51,59,60,61,64,67,69,73,76,77,78,79,82,88,89,91,93,96`

## D.3 — Ma trận Kế thừa `§2` trên tập chuẩn `HIST_435` (`01/08–23/12/2026`, `435` ô)

- **Kiểm khớp `A0 == A_LIVE`:** **`435/435`** (ô lệch đầu tháng 8: `0` ô — liệt kê dưới bảng).
- **Quy mô lát mẫu:** `W_SELECT=276` (`01/08–31/10`) · `W_HOLDOUT=159` (`01/11–23/12`) · `OFFICIAL_LOCK_ST=111` · `OFFICIAL_LOCK_BT=0` · `MN_SAT_E5=21` · `NO_MN_SAT=414`.
- **Số lần kích hoạt:** `F-PROMPT-C=3` · `CAP40=315` · `ANTI_REPEAT_2LOSS=1`.
- **Độ phủ `P2_W120_DOW_TOP8` (nền `8,00%`):** ALL `8.01%` (`+0.01pp`) · `W_SELECT` `8.01%` (`+0.01pp`) · `W_HOLDOUT` `8.02%` (`+0.02pp`).

### 1. Bảng chính `ALL_435` vs `W_SELECT (276)` vs `W_HOLDOUT (159)` vs `Đủ khóa ST`

| Nhánh | `ALL_435` (`BT` / `ST`, vs `A0`) | `W_SELECT` (`276`) | `W_HOLDOUT` (`159`) | `OFFICIAL_LOCK_ST` (`n=111`) |
|---|---|---|---|---|
| **`A_LIVE`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `248` (57.01%, `+1.82`) `+0/−0` | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | ST `60/111` (`+0/−0`) |
| **`A0`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `248` (57.01%, `+1.82`) `+0/−0` | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | ST `60/111` (`+0/−0`) |
| **`A_PRE_V10640`** | BT `150` (34.48%, `+1.00`) `+4/−7` · ST `249` (57.24%, `+2.05`) `+2/−1` | BT `-4` (`+3/−7`) · ST `+1` (`+2/−1`) | BT `+1` (`+1/−0`) · ST `+0` (`+0/−0`) | ST `60/111` (`+0/−0`) |
| **`A+P1_FPC_2SO`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `248` (57.01%, `+1.82`) `+0/−0` | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | ST `60/111` (`+0/−0`) |
| **`A+P2_W120_DOW_TOP2`** | BT `153` (35.17%, `+1.69`) `+2/−2` · ST `247` (56.78%, `+1.59`) `+1/−2` | BT `+0` (`+1/−1`) · ST `-1` (`+1/−2`) | BT `+0` (`+1/−1`) · ST `+0` (`+0/−0`) | ST `60/111` (`+1/−1`) |
| **`A+P3_ANTI_REPEAT_2LOSS`** | BT `152` (34.94%, `+1.46`) `+0/−1` · ST `248` (57.01%, `+1.82`) `+0/−0` | BT `-1` (`+0/−1`) · ST `+0` (`+0/−0`) | BT `+0` (`+0/−0`) · ST `+0` (`+0/−0`) | ST `60/111` (`+0/−0`) |
| **`A+P4_CUNG_DAI_90_SLOT2`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `250` (57.47%, `+2.28`) `+57/−55` | BT `+0` (`+0/−0`) · ST `-2` (`+38/−40`) | BT `+0` (`+0/−0`) · ST `+4` (`+19/−15`) | ST `59/111` (`+12/−13`) |
| **`A+P4b_CUNG_DAI_90_TB5`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `242` (55.63%, `+0.44`) `+52/−58` | BT `+0` (`+0/−0`) · ST `-11` (`+28/−39`) | BT `+0` (`+0/−0`) · ST `+5` (`+24/−19`) | ST `62/111` (`+12/−10`) |
| **`A+H1_EQ_VOTE`** | BT `160` (36.78%, `+3.30`) `+27/−20` · ST `252` (57.93%, `+2.73`) `+28/−24` | BT `-2` (`+14/−16`) · ST `-5` (`+13/−18`) | BT `+9` (`+13/−4`) · ST `+9` (`+15/−6`) | ST `62/111` (`+5/−3`) |
| **`A+H2_CAP40_PURE`** | BT `159` (36.55%, `+3.07`) `+18/−12` · ST `251` (57.7%, `+2.51`) `+20/−17` | BT `+4` (`+11/−7`) · ST `+2` (`+10/−8`) | BT `+2` (`+7/−5`) · ST `+1` (`+10/−9`) | ST `61/111` (`+4/−3`) |
| **`SLOT2_EXP3_MULTI_ML`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `251` (57.7%, `+2.51`) `+6/−3` | BT `+0` (`+0/−0`) · ST `+2` (`+5/−3`) | BT `+0` (`+0/−0`) · ST `+1` (`+1/−0`) | ST `59/111` (`+0/−1`) |
| **`SLOT2_CNT_S1`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `272` (62.53%, `+7.33`) `+46/−22` | BT `+0` (`+0/−0`) · ST `+12` (`+28/−16`) | BT `+0` (`+0/−0`) · ST `+12` (`+18/−6`) | ST `69/111` (`+15/−6`) |
| **`REF_B3_CNT_S1_PAIR`** | BT `164` (37.7%, `+4.22`) `+60/−49` · ST `262` (60.23%, `+5.03`) `+60/−46` | BT `+4` (`+40/−36`) · ST `+8` (`+39/−31`) | BT `+7` (`+20/−13`) · ST `+6` (`+21/−15`) | ST `65/111` (`+19/−14`) |
| **`SLOT2_PHUC_2FAM`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `242` (55.63%, `+0.44`) `+20/−26` | BT `+0` (`+0/−0`) · ST `-9` (`+11/−20`) | BT `+0` (`+0/−0`) · ST `+3` (`+9/−6`) | ST `63/111` (`+6/−3`) |
| **`SLOT2_CAP50`** | BT `153` (35.17%, `+1.69`) `+0/−0` · ST `254` (58.39%, `+3.19`) `+12/−6` | BT `+0` (`+0/−0`) · ST `+4` (`+6/−2`) | BT `+0` (`+0/−0`) · ST `+2` (`+6/−4`) | ST `62/111` (`+2/−0`) |
| **`COMBINED`** | BT `159` (36.55%, `+3.07`) `+18/−12` · ST `271` (62.3%, `+7.10`) `+45/−22` | BT `+4` (`+11/−7`) · ST `+10` (`+26/−16`) | BT `+2` (`+7/−5`) · ST `+13` (`+19/−6`) | ST `66/111` (`+12/−6`) |

### 2. Nhánh cứu số thứ hai — Tách theo `MN / MT / MB` & độ nhạy bỏ miền/bỏ thứ

| Nhánh (`#1` giữ cứng `A0[0]`) | `MN` (`145`, ST +/−) | `MT` (`145`, ST +/−) | `MB` (`145`, ST +/−) | Bỏ `MN` / Bỏ `MT` / Bỏ `MB` (ST ròng) | `W_SELECT` / `W_HOLDOUT` (ST +/−) |
|---|---|---|---|---|---|
| **`SLOT2_EXP3_MULTI_ML`** | `+2/−1` (+1) | `+3/−0` (+3) | `+1/−2` (-1) | `+2` / `+0` / `+4` | `+5/−3` / `+1/−0` |
| **`SLOT2_CNT_S1`** | `+10/−8` (+2) | `+15/−5` (+10) | `+21/−9` (+12) | `+22` / `+14` / `+12` | `+28/−16` / `+18/−6` |
| **`REF_B3_CNT_S1_PAIR`** | `+16/−12` (+4) | `+17/−10` (+7) | `+27/−24` (+3) | `+10` / `+7` / `+11` | `+39/−31` / `+21/−15` |
| **`SLOT2_PHUC_2FAM`** | `+5/−11` (-6) | `+8/−10` (-2) | `+7/−5` (+2) | `+0` / `-4` / `-8` | `+11/−20` / `+9/−6` |
| **`SLOT2_CAP50`** | `+3/−4` (-1) | `+6/−1` (+5) | `+3/−1` (+2) | `+7` / `+1` / `+4` | `+6/−2` / `+6/−4` |

### 3. Chi tiết các ô cứu/mất của `SLOT2_EXP3_MULTI_ML`
- **Cứu (`6` ô):** `2026-08-05 MT` (W_SELECT, lock=False: ['93', '67']→['93', '26']), `2026-08-09 MN` (W_SELECT, lock=False: ['54', '22']→['54', '78']), `2026-08-18 MT` (W_SELECT, lock=False: ['71', '25']→['71', '77']), `2026-09-03 MB` (W_SELECT, lock=False: ['32', '61']→['32', '39']), `2026-09-29 MN` (W_SELECT, lock=False: ['95', '01']→['95', '65']), `2026-11-21 MT` (W_HOLDOUT, lock=False: ['79', '57']→['79', '98'])
- **Mất (`3` ô):** `2026-08-27 MN` (W_SELECT, lock=False: ['61', '02']→['61', '94']), `2026-08-31 MB` (W_SELECT, lock=True: ['42', '46']→['42', '71']), `2026-09-11 MB` (W_SELECT, lock=False: ['95', '53']→['95', '23'])

### 4. Nhánh kết hợp (`COMBINED` — chọn CHỈ trên `W_SELECT`, chấm trên `W_HOLDOUT`)
- Thành phần BT dương/không hại trên `W_SELECT`: **`['A+H2_CAP40_PURE']`**
- Thành phần SLOT2 dương trên `W_SELECT`: **`['SLOT2_CNT_S1', 'SLOT2_CAP50', 'SLOT2_EXP3_MULTI_ML']`** → chọn: **`SLOT2_CNT_S1`**
- **Phán quyết trên `W_HOLDOUT`:** **`VƯỢT_HOLDOUT_DƯƠNG_THĂM_DÒ`** (BT `55/159` (34.59%, Δ`+1.26`, `+7/−5`, p=`0.7744`) | ST `99/159` (62.26%, Δ`+7.24`, `+19/−6`, p=`0.0146`))
- Bỏ từng miền (`COMBINED` ST ròng): `{'drop_MN': 19, 'drop_MT': 14, 'drop_MB': 13}`
- Bỏ từng thứ (`COMBINED` ST ròng): `{'drop_Thứ 2': 20, 'drop_Thứ 3': 22, 'drop_Thứ 4': 22, 'drop_Thứ 5': 17, 'drop_Thứ 6': 23, 'drop_Thứ 7': 20, 'drop_CN': 14}`

### 6. Các mục **`CHƯA_ĐO_ĐƯỢC_0_API`** & `A+H3`
- **`H0_HERMES_9AI_ON_HIST_435`:** `CHƯA_ĐO_ĐƯỢC_0_API`
- **`A+P_FBT_ON_HIST_435`:** `CHƯA_ĐO_ĐƯỢC_TRÊN_435_0_API (F-BT đã bật sẵn trên nguồn lịch sử sạch)`
- **`A+P_PROMPT_LLM_SINGLE_ON_HIST_435`:** `CHƯA_ĐO_ĐƯỢC_TRÊN_435_0_API`
- **`A+H3_PROMPT_CAND_LIST_SWAP_LLM_REACTION`:** `CHƯA_ĐO_ĐƯỢC_0_API`
- **`A+H3_PROMPT_CAND_LIST_SWAP` (độ phủ Top-30 `$0,00` API từ `ket_qua_thu_thay_top30_prompt_hermes_20270101.json`):** `MN 01/01`: STAT `12/41 (29.27%)` / ML `13/41 (31.71%)` / CONV `10/41 (24.39%)` · `HIST_435`: STAT `30.033%` / ML `29.937%` / CONV `30.143%` (phản ứng 4 LLM: `CHƯA_ĐO_ĐƯỢC_0_API`).

- Tệp CSV chi tiết từng ô: **`chi_tiet_ma_tran_435_o_mui_d.csv`** (`435` dòng × tất cả nhánh).
