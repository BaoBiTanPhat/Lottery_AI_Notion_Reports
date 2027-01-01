# V11414 (`QD-111`) — Thanh tra tổng lực ngày `01/01/2027`: Chốt đủ `3` luồng live, sửa dò `Top-30`, sổ điểm `số × phiếu`, ma trận `miền × thứ × đài` & thí nghiệm đơn biến cứu/mất

> **Thời điểm:** `2027-01-01 19:07 VN` · **Chi phí API mới:** **`\$0,00`** · **Biên giới:** `Vietnix Final A` bất biến (`0` sửa `web/`, `0` ghi DB) · `Hermes v3.1` giữ nguyên (`0` lịch lặp, `0` mở `MT/MB`) · `B-WAVE1` giữ nguyên giữa đợt · `0` tự `kill` lịch cũ, `0` cài `Phiếu v2.1` · `0` `git push` kho mã nội bộ · **Phản biện mù Tuyến 7:** **`PASS_WITH_NOTES` (`hard_data_contradictions=[]`)**.
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

---

## 1. Tóm tắt — Ba đầu ra bắt buộc theo đúng thứ tự

### 1.1. Đầu ra (1): Bảng `WIN/LOSE` & biên nhận trọn ngày `2027-01-01` xuyên `3` luồng riêng biệt *(không gộp mẫu)*

| Luồng | Miền | Khóa & chứng cứ | `Final A` / `GOC` | `Shadow` / `C1` | Thắng/Thua chính thức | Lũy kế & Ghi chú |
|---|---|---|---|---|---|---|
| **`Hermes v3.1`** *(VPS riêng)* | **`MN`** | `SEAL 15:36:32` · `FREEZE 15:50:09` (`lock 15:43:01` `1` số) · `SCORE 16:51:34` (`relay 1.3.1`, E2E `5/5`) | `["16","13"]` (**BT trúng `16`**) | `["52","13"]` (**BT trượt `52`**) | **`BT`: `A 1/1` vs `Shadow 0/1` (`-1`)** · **`ST≥1`: không tính (`n=0`, thiếu khóa `2` số)** | `\$0,084745` (`10` gọi / `9` hợp lệ / `1` `gpt-oss-120b MALFORMED_NO_JSON`) · `0` lịch lặp, `0` mở `MT/MB` |
| **`B-WAVE1`** *(Windows)* | **`MN`** | `15:44:10` (`< 15:45`) · **cách ly `B0_MISMATCH`** | `["16","13"]` (BT trúng `16`) | `B0=["13","94"]` (lỗi `nv_v`) | **Cách ly (`CACH_LY_DO_B0_LECH_A=1`)** | Không đưa vào thống kê hợp lệ |
| **`B-WAVE1`** *(Windows)* | **`MT`** | `16:57:11` (`< 16:58`) · `KHOP_100_A_LIVE` (đủ khóa `2` số) | `["78","44"]` (`BT=0, ST=0`) | `7/7` nhánh trượt (`B3=["78","01"]`) | **`BT=0`, `ST≥1=0` (cả `7` nhánh trượt)** | `winning_tails=28` (`36` giải) |
| **`B-WAVE1`** *(Windows)* | **`MB`** | `17:57:07` (`< 17:58`) · `KHOP_100_A_LIVE` (đủ khóa `2` số) | `["19","34"]` (`BT=0, ST=0`) | `A..B2_FIX=["19","34"]`; **`B3=["19","79"]`** | **`B3` cứu `ST≥1=1` (`79` Giải tư Hải Phòng)** | Lũy kế: **`11/45` hợp lệ + `1` cách ly + `33` chưa đến lịch** |
| **`Pilot v2.1b`** *(Windows, Opus `REGIME_1`)* | **`MN`** | `15:18` `COMPLETE` (`\$0,197976`, cùng provider AWS) | `GOC: 94/None` (BT✗) | `C1: 94/39` (BT✗/S2✗) | Hòa trượt | `0` lỗi JSON, `0` truncate |
| **`Pilot v2.1b`** *(Windows, Opus `REGIME_1`)* | **`MT`** | `16:38` `COMPLETE` (`\$0,214687`, cùng provider AWS) | `GOC: 74/None` (BT✗) | **`C1: 74/28`** (BT✗/**S2✓**) | **`#2` cứu `28` (Ninh Thuận G1)** | `0` lỗi JSON, `0` truncate |
| **`Pilot v2.1b`** *(Windows, Opus `REGIME_1`)* | **`MB`** | `17:38` `COMPLETE` (`\$0,232458`, cùng provider AWS) | **`GOC: 74/None`** (**BT✓**) | **`C1: 74/94`** (**BT✓**/S2✗) | Cùng `BT=1, ST≥1=1` | Lũy kế `REGIME_1` (`n=11` Opus, `0` `gpt-oss-120b`): `GOC BT 6/11, ST 6/11` vs `C1 BT 4/11, ST 7/11` (`#2` cứu `3/11`) · **`\$3,212386 / \$22,50`** *(tệp gốc `score_summary` còn chuỗi cũ `"5/84 ... 5/82"` ở `denominator_note`)* |

- **Xác nhận `0` chạy kép toàn ngày `2027-01-01`:** `b_wave1_run_log.jsonl` (`6` dòng: `3` seal + `3` score, `all_exit_0=true`), `pilot_v2_1b_run_log.jsonl` (`4` dòng, `all_lock_acquired=true`), `live_b/2027-01-01/` (`6` tệp), `relay_v31_run_log.jsonl` (`seal:1, freeze:1, score:2` — `16:48 rc=1` + `16:51 rc=0`, `0` gọi AI kép). `task-7258` có cron `38 16,17 * * *` nên hợp lệ kích hoạt cả `16:38 MT` và `17:38 MB`.
- **Trạng thái `FU-501` G6:** **`CHƯA_ĐẾN_GIỜ_CRON_2030_2040_VN`** (đã đặt timer chỉ đọc lúc `20:45 VN`, hạn `02/01/2027`).
- **Trạng thái `Phiếu v2.1` (bảo vệ `Final A` trước `03/01 02:00`):** **`NOT_DEPLOYED`** (chưa hoãn).

---

### 1.2. Đầu ra (2): Truy nguyên từng tầng (`Hermes MN 52/16/13/35` · `MT 7/7 trượt` · `MB B3 cứu 79` · Ma trận `miền × thứ × đài`)

- **Phát hiện gốc cực lớn ở `Hermes v3.1 MN 01/01`** ([tuyen1](evidence/tuyen1_hermes_mn_top30_va_so_diem_20270101.json)):
  - Nguyên nhân lỗi dò `Top-30` cũ: gọi nhầm `h31.build_temp_sqlite_from_raw_rows` (không tồn tại) thay vì hàm thật **`_populate_temp_sqlite_from_raw_rows` → `_extract_feature_matrix_via_backend`**.
  - **`ML backend Top-30` (`tails_cand`, trúng `13/41` đuôi) và `Stat prompt Top-30` (`build_stat_top30` đưa vào prompt `4` AI lõi, trúng `12/41` đuôi) CHỈ giao nhau `9/30` số!**
  - **`16` (`TRÚNG`, `Bình Dương G1`)**: `ML Top-30 #18` (`60,10`), **`lgbm #1 (0,7241)`, `xgb #3 (0,6478)`, `rf #2 (0,5383)`**, nhưng **`Stat Top-30` KHÔNG CÓ (`#75/100`, `0,2902`)**.
  - **`13` (`TRÚNG`, `Vĩnh Long G4×2`)**: `ML Top-30 #17` (`60,20`), **`xgb #1 (0,7148)`, `rf #1 (0,5544)`, `lstm #2/100 (0,5164)`**, nhưng **`Stat Top-30` KHÔNG CÓ (`#99/100`, `0,1564`)**.
  - **`52` (`TRƯỢT`)**: CÓ ở cả `ML Top-30 #15` lẫn `Stat Top-30 #26/100` (`0,4764`) · **`35` (`TRƯỢT`)**: CÓ ở cả `ML Top-30 #20` lẫn `Stat Top-30 #2/100` (`0,6143`).
  - **Sổ điểm `Decimal` khớp `100%` biên nhận (`8` phiếu có bầu, tổng `14,00`):** **`52 = 5,25`** (`3` AI `#1` + Gemini `#2` + lgbm `#2` + xgb `#2`) · **`13 = 2,75`** (`xgb #1` + rf `#1` + lstm `#2`, hơn `35` đúng `0,25`) · **`35 = 2,50`** (`Gemini #1` + Opus `#2` + Kimi `#2`) · **`16 = 1,75`** (`lgbm #1` + rf `#2`) · `59 = 1,00` · `28 = 0,75`. *(4 nguồn `0` quyền bầu: `#3 xgb` do cắt `top5[0:2]`, `smart-ml` ở `derived_3_tickets`, `deepseek-v4-pro` ở `benchmark_5`, `Opus P_C2` ở nhánh riêng.)*
  - **`prompt_sha256` khớp tuyệt đối** (`c3386505...`, `2640` ký tự); phần lý giải tự do của AI không lưu trong biên nhận (`CHƯA_XÁC_ĐỊNH`).
- **Mổ `MT 01/01` (`7/7` nhánh trượt, [tuyen2](evidence/tuyen2_mo_mt_mb_va_pilot_cuoi_ngay_20270101.json)):** trên `28` đuôi duy nhất (`36` giải — `Gia Lai` ĐB `59` / `Ninh Thuận` ĐB `79`): **`24/28` không model nào sinh**; `3/28` nằm dưới `78/44` (`76 #4`, **`79 #5` ĐB Ninh Thuận**, `82 #8`); `1/28` (`87`, `3` giải) do `gpt-oss-120b` (`verdict=SKIP`) pass `gate_diagnostics` nhưng vắng `score_breakdown`.
- **Mổ `MB 01/01` (`tuyen2`):** trên `24` đuôi duy nhất (`27` giải — `Hải Phòng` ĐB `47`): **`21/24` không model nào sinh**; `3/24` nằm dưới `19/34` (**`79 #3`** được `B3` cứu qua `combo-no-token`, `74 #4`, `59 #5`).
- **Ma trận `miền × thứ × đài` (`tuyen3`):** `435` ô (`01/08–23/12/2026`, `0/435` lệch `winning_tails`; `400` có khóa, `21` `MN Thứ Bảy` nghỉ `V10781 E5`, `14` thiếu khóa khác). `36/41` đài chuẩn chỉ xổ `1` thứ/tuần ⇒ **chưa tách được hiệu ứng đài khỏi hiệu ứng thứ**. Tách vết đài vs kỳ miền thắng (`Final A`): `BT` `153` kỳ miền vs `167` lượt đài; `ST≥1` `248` kỳ miền vs `294` lượt đài (`351` vết giải). **Bỏ `MB` (`BT +0,31 pp`), bỏ `MN` (`ST +0,61 pp`), bỏ `Thứ Hai` (`ST +0,14 pp`), bỏ `Thứ Ba` (`BT +0,55 pp`) ⇒ `Final A` tụt sát `0`.**

---

### 1.3. Đầu ra (3): Lỗi gốc `B0` (`V10640`) & `3` phép thử đơn biến cứu/mất ([tuyen4](evidence/tuyen4_thi_nghiem_don_bien_cuu_mat_20270101.json))

- **Lỗi gốc khiến `B-WAVE1 B0` lệch `Final A` (`MN 01/01`):** `chay_ung_vien_b_song_song.py:318` truyền `nv_v = {num: len(components)}` (**`int`** thay vì **`list[str]`**) ⇒ `TypeError` bị `get_override_bt` nuốt im lặng. Khi gọi đúng hàm thật `_choose_specialist`, `['13','94']` → **`['16','13']`** khớp `100%` `Final A`! *(Ở `MN 01/01`, `OFF ['13','94']` vẫn trúng `BT=13, ST=1, raw_hits=1` [lưu ý `raw_hits` là số đuôi trúng trong cặp `0..2`, không phải số giải — `13` trúng `2` giải Vĩnh Long]; `ON ['16','13']` có `raw_hits=2`.)*

| Yếu tố | `Hermes MN 01/01` | `SV2-WAVE1` (`9` ô) | `437` ô `Final A` (`W_302+W_126+W_9`, bỏ `MN` T7) | Phán quyết |
|---|---|---|---|---|
| **`V10640_SPECIALIST_MN`** | không áp sang Hermes | — | `14` ô đổi (`W_302`): **`BT +6/−4 (+2, p=0,7539)`**, `ST_all +1/−2 (−1)`, `HALF_1 +4 / HALF_2 −2`, bỏ `Thứ 6`: `0` *(435 ô: 19 ô, `BT +3`, `ST −1`)* | **`ĐO TIẾP`** |
| **`EXP_1_AI_CLUSTER_DAMP`** (`0,60` / `cap 2,0`) | `1A/1B`: `['52','13']` (`16→#3/#4`) | `1A`: `0/9`; `1B`: `2/9` (`BT +1`) | `1A`: `96` ô `BT +9/−9 (0)` (bỏ MN `−2`); `1B`: `101` ô `BT +11/−13 (−2)` (bỏ MN `−4`) | **`BỎ`** |
| **`EXP_2_ML_TOP3_HALF_VOTE`** (`+0,50` hạng `#3`) | **`['52','35']`** (**phản tác dụng**: `rf#3='35'` đẩy `35=3,00 > 13=2,75`, **rơi `13` TRÚNG**) | `THIEU_PROBS_MAP` (`9/9`) | `THIEU_PROBS_MAP` (`437/437`) | **`BỎ`** |
| **`EXP_3_SLOT2_MULTI_ML_GUARD`** | `['52','13']` | `0/9` đổi | `36` ô đổi: `BT 0`, **`ST_all +6/−3 (+3)`** (`W_302 +1, W_126 +2, HALF_1 +1, HALF_2 +2`, bỏ `MT` `0`, bỏ `Thứ 3` `+1`), `ST_off +1/−1 (0, n=127)` | **`ĐO TIẾP`** |

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2027-01-01 18:55:11+07:00` (ghi nguyên văn tại `docs/SO_TUONG_TAC_OWNER.md`):** yêu cầu chốt biên nhận `MB` + `Pilot` cuối ngày + `FU-501`, sửa công cụ dò `Top-30`, xuất sổ điểm `số × phiếu` khớp `5,25 / 2,75 / 2,50 / 1,75`, mổ `MT 7/7` trượt, lập ma trận `miền × thứ × đài` kèm kiểm bỏ miền/thứ tốt nhất, chạy phép thử đơn biến cứu/mất trên bản sao (không sửa live), giữ `26/26` mã và trình `3` quyết định chạm sản xuất.

---

## 3. Đào bới / phát hiện & Ba lớp nguồn `§62` (`A60`)

- **`OWNER_SAID`:** chỉ thị tổng lực `18:55:11+07:00` (mục 2).
- **`CODE_DID`:** hoàn tất `PILOT_SCORE_DAY` (`18:58:10`, `rc=0`), đặt lịch kiểm `FU-501` (`20:45 VN`), chạy song song `4` tuyến subagent (`\$0,00` API mới) + `1` Tuyến 7 phản biện mù (`PASS_WITH_NOTES`, `0` mâu thuẫn cứng). `0` sửa `web/`/`vietnix`/code live/`Hermes`, `0` tự `kill` lịch cũ, `0` push kho mã nội bộ.
- **`DOC_SAID`:** nâng `4` mặt `V11414` (`§63`), cập nhật `Mục 7.A` (`26/26`, `0` đóng non), xuất báo cáo công khai kèm `6` tệp `evidence/` đã lọc sạch.

---

## 4. Hướng xử lý và vì sao

- **Không sửa `B-WAVE1` runner giữa đợt** dù đã tìm ra lỗi `nv_v` ở dòng `318`; ghi nhận để sửa sau khi wave kết thúc (`12/01`).
- **Không bê `V10640`, `EXP_1` hay `EXP_2` sang `Hermes v3.1` live** vì `EXP_1`/`EXP_2` hại hoặc trung tính trên nhiều kỳ và `V10640` đổi chiều `HALF_1 +4 / HALF_2 −2`.
- **Phát hiện cần nghiên cứu tiếp trong sandbox (chưa sửa live):** vì sao `build_stat_top30` đẩy `13` (`ML #17`) xuống `Stat #99` và `16` (`ML #18`) xuống `Stat #75` (chỉ giao `9/30` với `ML Top-30`).

---

## 5. Đã làm gì

- Chạy `PILOT_SCORE_DAY` (`18:58:10 VN`, `rc=0`) và đặt lịch one-shot `FU-501` (`20:45 VN`).
- Hoàn tất `4` tuyến phân tích song song + Tuyến 7 phản biện mù (`PASS_WITH_NOTES`, [ket_qua_phan_bien_mu_v11414_20270101.json](evidence/ket_qua_phan_bien_mu_v11414_20270101.json)).
- Đồng bộ `4` mặt `V11414`, `Mục 7.A` (`26/26`), chỉ mục kho công khai và `6` tệp `evidence/` sạch.

---

## 6. Cổng kiểm

- **`PILOT_SCORE_DAY`:** `rc=0`, `budget_state.json` khớp `SETTLE_PAIR` (`\$3,21238598`, `DIFF=0,0`).
- **Tuyến 1 (`Decimal`):** `52=5,25 · 13=2,75 · 35=2,50 · 16=1,75 · 59=1,00 · 28=0,75`, tổng `14,00`; `4/4` ML artifact SHA khớp; `prompt_sha256` khớp.
- **Tuyến 3:** `0/435` và `0/12` lệch `winning_tails`.
- **Tuyến 4:** `V0` lệch `Final A` = `0/437`; `SV2-WAVE1` lệch gốc = `0/9`; `Hermes MN 01/01` lệch gốc = `0`.
- **Tuyến 7 Phản biện mù:** **`PASS_WITH_NOTES`**, `hard_data_contradictions=[]`.
- **Bảo mật & quản trị:** quét regex `0` IPv4 / `0` khóa / `0` mật khẩu / `0` `user@host`; `kiem_chong_roi_viec` (`26/26`, `0` đóng non), `_v11062` (`ĐẠT`), `_v10921` toàn dải (`15/15` `V11400..V11414` đạt `9/9`; `12` cũ `FU-551`) & `_v10921 V11414` (`1/1`).

---

## 7. Vướng vấp (ghi trung thực từ Tuyến 7)

1. `raw_hits` trong `tuyen4` là **số đuôi trúng trong cặp `lo2` (`0..2`)**, không phải số giải/nháy.
2. `tuyen3` chưa tách `HALF_1/HALF_2` hay `W_302/W_126/W_9` trên lát `435` ô (đã tách đủ ở `tuyen4` trên `437` ô).
3. Trường `denominator_note` trong tệp gốc `score_summary_2027-01-01.json` còn chuỗi cứng cũ `"5/84 ... 5/82"` dù số liệu thật là `11/84` và `11/82` (không sửa tệp gốc).
4. `tuyen1` đã chứng minh `ML Top-30 ∩ Stat prompt Top-30 = 9/30` nhưng chưa mổ sâu công thức trọng số của `build_stat_top30` đẩy `13` xuống `#99` và `16` xuống `#75`.
5. `tuyen1.tickets_all_17` để `tokens_in/out=None` (không ảnh hưởng điểm `Decimal` hay `cost_usd`).
6. `EXP_2` thiếu `probs_map` trên `SV2-WAVE1 (9/9)` và `Final A (437/437)`.

---

## 8. Gỡ về

- `0` thay đổi trên hệ thống live (`vietnix`, `srv2277540`, `B-WAVE1`, `Pilot`). Mọi script mới đều nằm trong thư mục sandbox `thanh_tra_tong_luc_0101_v11414/`.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng) & `3` quyết định trình anh Tân

- **`3` quyết định chạm sản xuất chờ anh Tân:** (1) **Gấp nhất:** duyệt `Phiếu v2.1` bảo vệ `Final A` trước `03/01 02:00` (`NOT_DEPLOYED`); (2) Chọn `02/01` (nghỉ khóa `V10781 E5`) hay `03/01` (đủ khóa `BT` chính thức) cho `1` kỳ `MN` `ONE-SHOT` của `Hermes v3.1`; (3) Duyệt tắt `12` lịch cũ trùng trên Windows (giữ `7` lịch `7253..7259`).
- **`FINAL` (`15` mã):** `F-KEY` (`D+7=02/01`) · `F-493` (`QUÁ_HẠN 19/12`, `v2.1 NOT_DEPLOYED`) · `F-539a` (`D+7=04/01`) · `F-539b` (`ĐÃ_PHÁT_HIỆN`) · `F-539c` (`ĐÃ_PHÁT_HIỆN`) · `F-BT` (`D+3=01/01`, `D+7=05/01`) · `F-LOCK-MN` (`CO_CHU_DICH_V10781_E5`) · `F-PROMPT` (`Pilot 11/82 REGIME_1`, `gpt-oss-120b MALFORMED_NO_JSON`, lô `\$3` `0/81`) · `F-ML` (`v2.1 NOT_DEPLOYED`; `ML_CAND_0301` chờ `6/6` kỳ `01–02/01`) · `F-TOTAL` (`B-WAVE1 11/45` + `1` cách ly `nv_v`, `V10640 ĐO TIẾP`, `EXP_1 BỎ`, `EXP_2 BỎ`, `EXP_3 ĐO TIẾP`) · `F-545` (`QUÁ_HẠN 24/12`) · `F-546/547` (`QUÁ_HẠN 26/12 & 31/12`) · `F-496` (`QUÁ_HẠN 24/12 & 28/12`) · `F-GON` (`0` xóa) · `F-QT` (`V11414` đã push, `15/15` `V11400..V11414` đạt, **`FU-551` `QUÁ_HẠN 26/12`** `12` cũ thiếu, `FU-550` `QUÁ_HẠN 31/12`, **`FU-501`** hẹn kiểm `20:45 VN`, hạn `02/01`).
- **`SHADOW` (`11` mã):** `S-HT` (**Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**) · `S-KEY` (`10` gọi / `9` hợp lệ / `1` lỗi định dạng) · `S-PROMPT` (`LƯU_TRỮ_V2_2`) · `S-ML` (`ML Top-30 ∩ Stat Top-30 = 9/30`) · `S-LIVE` (`D0=01/01`, E2E `5/5`, chờ chọn `02/01` hay `03/01`) · `S-DEV` (`0` chạy kép toàn ngày `01/01`, trình tắt `12` lịch cũ) · `S-TOTALVAR` (`CAP50 OFF`, `EXP_1/2 BỎ`, `EXP_3 ĐO TIẾP`) · `S-DASH` (`D0=01/01 1-1`, `D+7=08/01`; Vietnix `v1.3 NOT_DEPLOYED`) · `S-HIST` (`TÁCH_2_GÓI`) · `S-EVAL1` (`Hermes 1` ô; `B-WAVE1 11/45+1`; `Pilot 11/82 \$3,212386`; `SV2 3/15`) · `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm độc lập `6` tệp JSON sạch trong `evidence/` (trọng tâm: phát hiện `ML Top-30 ∩ Stat Top-30 = 9/30` ở `tuyen1`, lỗi `nv_v` `int` vs `list[str]` ở `B-WAVE1` `chay_ung_vien_b_song_song.py:318`, bảng `EXP_1/2/3` & `V10640` ở `tuyen4`, ma trận `21` ô `miền × thứ` ở `tuyen3`, và kết quả `PASS_WITH_NOTES` của Tuyến 7), xác nhận `26/26` mã (`0` đóng).
