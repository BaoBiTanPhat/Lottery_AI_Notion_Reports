# Mũi C (V11415) — Soi Toàn Bộ AI, Prompt, Trọng Số `build_stat_top30` & Kiểm Kê Toàn Diện Nguồn Phúc

> Sinh lúc `2027-01-01T19:35:25+07:00` · Chi phí API mới: **`$0,00`** · `0` sửa `web/` · `0` ghi DB / `vietnix` / `/var/lib/final-shadow-v3/` · `0` git commit/push · `0` sửa sổ quản trị.
> Quy ước: không suy diễn lý do model chọn khi biên nhận không lưu reasoning/free-text; tách bạch tuyệt đối 4 mặt trận.

## 1. Bảng tổng kiểm `model × phiên bản prompt × đầu vào × đầu ra × quyền bầu × lỗi × chi phí` (4 mặt trận tách bạch)

### 1.1. Hermes v3.1 (MN 2027-01-01)
- Biên nhận: `receipt_sha256=6fcbec62116fa39e5d23be5be74253ece0f9bec69a1eab33f70f2eba66dfc20e` · `sealed_before_cutoff=True` · **10 lượt gọi API, 9 đầu ra hợp lệ, 1 lỗi định dạng (gpt-oss-120b benchmark MALFORMED_NO_JSON)** · Tổng chi phí: **`$0.084745`**.

| Nhóm | Model | Prompt | Đầu vào | Cặp đầu ra | Trạng thái | Quyền bầu `FS_V31_PRIMARY` | Tokens (in/out/cap) | Lỗi | Chi phí (USD) |
|---|---|---|---|---|---|---|---:|---|---:|
| `core_4` | `claude-opus-4.6` (Claude Platform on AWS) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['52', '35']` | `OK_LIVE_AI` | 1.00 / 0.75 | 1818/159/2048 | — | `$0.013646` |
| `core_4` | `gemini-3.5-flash` (Google) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['35', '52']` | `OK_LIVE_AI` | 1.00 / 0.75 | 1929/1988/4096 | — | `$0.021709` |
| `core_4` | `gpt-5-mini` (Azure) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['52', '28']` | `OK_LIVE_AI` | 1.00 / 0.75 | 1536/1146/4096 | — | `$0.002795` |
| `core_4` | `kimi-k2.5` (Azure) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['52', '35']` | `OK_LIVE_AI` | 1.00 / 0.75 | 1671/3803/4096 | — | `$0.012963` |
| `benchmark_5` | `gpt-oss-120b` (Google) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `null` | `MALFORMED_NO_JSON` | 0 | 1583/684/4096 | MALFORMED_NO_JSON | `$0.000406` |
| `benchmark_5` | `deepseek-v4-pro` (Inworld) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['16', '52']` | `OK_LIVE_AI` | 0 | 1599/64/4096 | — | `$0.002345` |
| `benchmark_5` | `claude-sonnet-5` (Claude Platform on AWS) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['35', '52']` | `OK_LIVE_AI` | 0 | 1952/1138/2048 | — | `$0.015963` |
| `benchmark_5` | `deepseek-v4.1-flash` (InferenceNet) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['35', '52']` | `OK_LIVE_AI` | 0 | 1600/1993/4096 | — | `$0.001421` |
| `benchmark_5` | `gemini-3-flash-preview` (Google) | `P0_CLEAN` | Stat Top-30 + ML Top-5 (2640c) | `['35', '52']` | `OK_LIVE_AI` | 0 | 1929/106/4096 | — | `$0.001340` |
| `opus_pc2_branch` | `claude-opus-4.6` (Claude Platform on AWS) | `P_C2_ANCHOR_LOCK_TOP1` | Stat Top-30 + ML Top-5 (2640c) | `['52', '16']` | `OK_LIVE_AI` | 0 (nhánh riêng*) | 1793/107/2048 | — | `$0.012157` |

*Lưu ý kiểm toán:* `opus_pc2_branch.detail.contributes_total` kế thừa `true` từ roster gốc của `claude-opus-4.6`, nhưng `note` và code `run_hermes_v31_seal` chỉ cộng `core_4`, nên quyền bầu thực tế của `Opus P_C2` là **`0`**.

### 1.2. SHADOW_V2 v2.2 (9 ô 2026-12-26..2026-12-28)
- Tổng: `9` ô · `90` lượt gọi (`81` `OK_LIVE_AI`, `9` `LATE_AFTER_DEADLINE`).
- Lưu ý công thức: shadow_v2_generator.py:205 dùng rank_base = 0.35*f7 + 0.30*f30 + 0.20*cross7 - 0.15*(gan/60) lấy Top-12 (KHÁC công thức Stat Top-30 của Hermes v3.1).

| Nhóm | Model | Prompt | Đầu ra hợp lệ | Trạng thái (`OK` / `LATE`) | Quyền bầu | Tokens tổng (in/out/rsn) | Chi phí trong biên nhận |
|---|---|---|---|---|---|---:|---|
| `core_4` | `claude-opus-4.6` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | Có quyền bầu vào SHADOW_BASE (nhóm core_4, 1.0/0.75) | 7800/2052/0 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `core_4` | `gemini-3.5-flash` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | Có quyền bầu vào SHADOW_BASE (nhóm core_4, 1.0/0.75) | 7504/12100/10734 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `core_4` | `gpt-5-mini` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | Có quyền bầu vào SHADOW_BASE (nhóm core_4, 1.0/0.75) | 6471/7076/5632 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `core_4` | `kimi-k2.5` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | Có quyền bầu vào SHADOW_BASE (nhóm core_4, 1.0/0.75) | 7545/15943/14549 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `benchmark_5` | `claude-sonnet-5` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | 0 (nhóm benchmark_5, đối chứng) | 8548/1874/660 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `benchmark_5` | `deepseek-v4-pro` | `SH_P0_CLEAN_BASE` | `1/9 cặp hợp lệ (2 số khác nhau)` | 1 OK / 8 LATE | 0 (nhóm benchmark_5, đối chứng) | 769/1186/1106 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `benchmark_5` | `deepseek-v4.1-flash` | `SH_P0_CLEAN_BASE` | `8/9 cặp hợp lệ (2 số khác nhau)` | 8 OK / 1 LATE | 0 (nhóm benchmark_5, đối chứng) | 6431/20180/19275 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `benchmark_5` | `gemini-3-flash-preview` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | 0 (nhóm benchmark_5, đối chứng) | 7504/1178/0 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `benchmark_5` | `gpt-oss-120b` | `SH_P0_CLEAN_BASE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | 0 (nhóm benchmark_5, đối chứng) | 7047/4275/2961 | `KHONG_LUU_TRONG_BIEN_NHAN` |
| `opus_sh_p1` | `claude-opus-4.6` | `SH_P1_PHUC_DISCIPLINE` | `9/9 cặp hợp lệ (2 số khác nhau)` | 9 OK / 0 LATE | 0 vào SHADOW_BASE (nhánh riêng SH_AI_P1_ANCHOR) | 8637/5701/0 | `KHONG_LUU_TRONG_BIEN_NHAN` |

### 1.3. Pilot C-PROMPT v2.1b (REGIME_0 & REGIME_1 tách bạch)
- Tổng biên nhận official: `14` cặp · Ngân sách lũy kế toàn bộ các wave (gồm cả calib/pilot trước v2.1b): **`$3.212386`** / trần `$25.00` · `paused_models={'gpt-oss-120b': 'TRUNCATED_LENGTH_P_FINAL_GOC_AWAIT_DECISION'}`.

| Regime | Model | Cặp (Complete/Total) | Prompt chars (`GOC` / `C1`) | Provider (`GOC` → `C1`) | Finish reason (`GOC` / `C1`) | Có `#2` (`GOC` / `C1`) | Quyền bầu | Chi phí (USD) |
|---|---|---|---|---|---|---|---|---:|
| `REGIME_0` | `claude-opus-4-6` | 1/1 | 14968–14968 / 15292–15292 | `{'Claude Platform on AWS': 1}` → `{'Claude Platform on AWS': 1}` | `{'stop': 1}` / `{'stop': 1}` | 0/1 / 1/1 | 0 (sandbox) | `$0.189646` |
| `REGIME_0` | `gpt-oss-120b` | 1/1 | 14968–14968 / 15292–15292 | `{'PrimeIntellect': 1}` → `{'Crusoe': 1}` | `{'stop': 1}` / `{'stop': 1}` | 1/1 / 1/1 | 0 (sandbox) | `$0.003428` |
| `REGIME_1` | `claude-opus-4-6` | 11/11 | 15225–15885 / 15549–16209 | `{'Claude Platform on AWS': 11}` → `{'Claude Platform on AWS': 11}` | `{'stop': 11}` / `{'stop': 11}` | 0/11 / 11/11 | 0 (sandbox) | `$2.375241` |
| `REGIME_1` | `gpt-oss-120b` | 0/1 | 15522–15522 / 15846–15846 | `{'Crusoe': 1}` → `{'Google': 1}` | `{'length': 1}` / `{'stop': 1}` | 0/1 / 0/1 | 0 (sandbox) | `$0.004468` |

### 1.4. Final A live (3 AI QD-087 · 435 ô & 12 ô 29/12–01/01)
- Trước `PB-22.0` (`2026-08-01..2026-12-03`): `64/1080` lượt 1 số (**`5.93%`**).
- Sau `PB-22.0` (`2026-12-04..2026-12-23`): **`75/180`** lượt 1 số (**`41,67%`**) — Opus `46/60`, Gemini `13/60`, `gpt-oss-120b` `16/60` (`+1` lượt 0 số ngày 13/12 MT).
- Mở rộng `PB-22.0` tới `2027-01-01` (`2026-12-04..2027-01-01`, DB RO `vietnix`): `105/261` lượt 1 số.
- Riêng `12` ô `2026-12-29..2027-01-01` (`36` lượt): `18/36` lượt 1 số — chi tiết từng model: `{'claude-opus-4-6': {'total': 12, 'len_0': 0, 'len_1': 10, 'len_2': 2, 'skip_verdict': 3}, 'gemini-2.5-flash': {'total': 12, 'len_0': 0, 'len_1': 1, 'len_2': 11, 'skip_verdict': 5}, 'gpt-oss-120b': {'total': 12, 'len_0': 0, 'len_1': 7, 'len_2': 5, 'skip_verdict': 11}}`.
- Ca đặc biệt **`MT 2027-01-01` (`gpt-oss-120b`)**: `main_numbers=['65', '87']`, `strength=3.6`, `verdict=SKIP`, `status=PARTIAL`, `hit_numbers=['87']` (trúng `87`, 3 giải, nhưng vắng `score_breakdown` của `bundle 1540`).
- Chi phí API trong DB `predictions`: `KHONG_LUU_TRONG_BANG_PREDICTIONS`.

## 2. Tách rạch ròi 2 hiện tượng của `gpt-oss-120b` (TUYỆT ĐỐI KHÔNG GỘP)

| Tiêu chí | Hiện tượng 1: `Pilot C-PROMPT v2.1b` | Hiện tượng 2: `Hermes v3.1` (`MN 2027-01-01`) |
|---|---|---|
| Mặt trận & vai trò | Sandbox Final A (`0` tác động live) | `benchmark_5` (`0` quyền bầu) |
| Độ dài prompt | `14.968–15.846` ký tự | `2.640` ký tự |
| Provider | **Đổi giữa 2 nhánh cùng cặp**: MN `PrimeIntellect→Crusoe`; MT `Crusoe→Google` | Ổn định `Google` (1 lượt gọi) |
| Token & Truncate | MT `P_FINAL_GOC`: **`8192/8192`** (`reasoning=8189`), **`finish_reason='length'`** | **`684/4096`** (KHÔNG truncate) |
| HTTP / Chi phí | 2 cặp = `$0.007895` | `HTTP 200` · **`$0.000406`** |
| Trạng thái cuối | **`PAUSED`** (`TRUNCATED_LENGTH_P_FINAL_GOC_AWAIT_DECISION`) | **`MALFORMED_NO_JSON`** (`0` cặp `{...}` đầy đủ; `raw_sha256` không kèm raw_text) |

- **Đánh giá parser Hermes v3.1 (không suy diễn):** Văn bản content KHÔNG rỗng (nếu rỗng parser `parse_ai_output_f_prompt_b` đã trả `MALFORMED_EMPTY`) và chứa 0 cặp ngoặc nhọn `{...}` đầy đủ. Chỉ tốn 684/4096 completion tokens ($0,000406) nên KHÔNG phải cắt trần token. Vì biên nhận chỉ lưu `raw_sha256` (không lưu nguyên văn raw_text), không suy diễn thêm giữa chữ thường không JSON hay JSON mở ngoặc chưa đóng.

## 3. Bóc tách từng hạng tử trọng số `build_stat_top30` & Bằng chứng `Stat Top-30` là ràng buộc hay ngữ cảnh

- Công thức: `0.35*f7 + 0.20*f14 + 0.25*f30 + 0.20*cross7 - 0.10*(gan/60.0)` (cửa sổ `2026-12-02..2026-12-31`, `n=30` ngày, `cross_slots=14`, `parity_all100_vs_srv=True`).

### 3.1. Bóc tách `16`, `13`, `52`, `35` trên `MN 2027-01-01`

| Số | Trúng? | Hạng `Stat` (/100) | `0.35*f7` | `0.20*f14` | `0.25*f30` | `0.20*cross7` | `-0.10*(gan/60)` | Tổng `Stat` | Vị trí `ML Top-30` | `total_score` ML | `convergence` | `trend` | `dow_rank` | `z_score` | LGB / XGB / RF / LSTM |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`16`** | TRÚNG | #75 (LOẠI) | 0.100000 | 0.057143 | 0.066667 | 0.071429 | -0.005000 | **0.290238** | #18 | 60.10 | 80.0 | 28.3 | 0 | -1.80 | #1(0.724) / #3(0.648) / #2(0.538) / #63(0.498) |
| **`13`** | TRÚNG | #99 (LOẠI) | 0.050000 | 0.028571 | 0.041667 | 0.042857 | -0.006667 | **0.156429** | #17 | 60.20 | 80.0 | 36.7 | 0 | -2.80 | #9(0.575) / #1(0.715) / #1(0.554) / #2(0.516) |
| **`52`** | TRƯỢT | #26 (CÓ) | 0.200000 | 0.100000 | 0.108333 | 0.071429 | -0.003333 | **0.476429** | #15 | 61.60 | 48.3 | 66.7 | 0 | 0.20 | #2(0.704) / #2(0.715) / #4(0.526) / #48(0.500) |
| **`35`** | TRƯỢT | #2 (CÓ) | 0.300000 | 0.142857 | 0.100000 | 0.071429 | -0.000000 | **0.614286** | #20 | 59.00 | 60.0 | 100.0 | 0 | 0.70 | #8(0.577) / #4(0.621) / #3(0.535) / #57(0.498) |

### 3.2. Điểm cấu trúc trong `build_stat_top30`
- Trần `gan` bị kẹp bởi `lookback_days=30` (trên MN 01/01 `max_gan_all100=8` ngày trong cửa sổ 30 ngày, lý thuyết tối đa 30) nhưng mẫu số chia cứng `60.0` => hệ số phạt tối đa thực tế chỉ `-0.05` (khi gan=30) và trên MN 01/01 chỉ `-0.0133` (khi gan=8), không đạt đúng trọng số danh nghĩa `-0.10`.
- Không có `dow_rank` / `dow_sin` / `dow_cos` (chu kỳ thứ trong tuần), không có `freq_z_score` chuẩn hóa theo phương sai nền, không có `convergence_score` / `trend_score` như 28 đặc trưng của `ML Top-30` (`calculate_stat_score`).
- Tầng `build_stat_top30` chỉ đếm nhị phân có/không xuất hiện trong ngày (`tgt_by_date[d]` là `set`), khác với `calculate_stat_score` có đếm tần suất/bội số, độ lệch gan so với TB (`gan_vs_avg`), và tương tác `freq_x_gan`, `trend_x_zone`.
- Trên MN 01/01, độ giao `|ML Top-30 ∩ Stat Top-30|` chỉ là `9/30` (30%); cả `16` (#1 LightGBM, hạng #75/100 Stat) lẫn `13` (#1 XGB/RF, #2 LSTM, hạng #99/100 Stat) đều bị LOẠI hoàn toàn khỏi `Stat Top-30`.

### 3.3. Đo độ giao `|ML Top-30 ∩ Stat Top-30|` và độ phủ đuôi trúng trên `21` ô (`2026-12-26..2027-01-01 × MN/MT/MB`)
- Toàn cục `21` ô: độ giao TB = **`9.71/30`** (min `6`, max `13`).
- Độ phủ đuôi trúng: `Stat Top-30` = **`223/701` (`31.81%`)** · `ML Top-30` = **`223/701` (`31.81%`)** · Kỳ vọng ngẫu nhiên `30%` = `210.3`.
- Lưu ý RM-04: n=21 ô (7 ô/miền) là cỡ mẫu mô tả chênh lệch bao phủ ngắn hạn, CHƯA đủ để kết luận ưu thế tỉ lệ trúng giữa ML Top-30 và Stat Top-30 (RM-04).

| Miền | Số ô | Giao TB (/30) | Min–Max | Tổng đuôi trúng | `Stat Top-30` trúng (%) | `ML Top-30` trúng (%) | Kỳ vọng `30%` |
|---|---:|---:|---|---:|---:|---:|---:|
| `MN` | 7 | 8.57 | 6–11 | 287 | 98 (34.15%) | 79 (27.53%) | 86.1 |
| `MT` | 7 | 10.71 | 9–13 | 245 | 81 (33.06%) | 75 (30.61%) | 73.5 |
| `MB` | 7 | 9.86 | 7–13 | 169 | 44 (26.04%) | 69 (40.83%) | 50.7 |

### 3.4. Chứng minh 3 lớp khách quan: `Stat Top-30` là ràng buộc hay ngữ cảnh?
- **Kết luận:** **`NGỮ_CẢNH_KHÔNG_PHẢI_RÀNG_BUỘC_CỨNG (NHƯNG GÂY THIÊN LỆCH THÔNG TIN NGẦM)`**.
- **Lớp (i) — Mã parser (`bo_chay_hermes_v31_ml_that_va_ngan_sach.py:1395-1434`):** Hàm `parse_ai_output_f_prompt_b` KHÔNG nhận tham số `stat_top30` và KHÔNG kiểm thành viên trong `Stat Top-30`. Nó chỉ kiểm JSON hợp lệ, 2 chuỗi số 00–99 (`_RE_2D_STRICT`) và khác nhau.
- **Lớp (ii) — Văn bản prompt (`bo_chay_hermes_v31_ml_that_va_ngan_sach.py:1320-1361`):** Câu lệnh `Khóa so_chinh (#1) trước dựa trên sự hội tụ dữ kiện bảng thống kê và 4 họ ML` KHÔNG cấm chọn số ngoài `Stat Top-30`. Tuy nhiên, số CHỈ nằm ở `ML Top-5` mà vắng mặt khỏi `Stat Top-30` (như `16` và `13` ở MN 01/01) KHÔNG được in kèm `f7/f14/f30/gan/mom` ⇒ tạo bất đối xứng thông tin (silent information asymmetry).
- **Lớp (iii) — Thống kê đầu ra thật `MN 2027-01-01` (`9` AI hợp lệ = `18` lượt chọn `#1/#2`):**
  - `#1`: `{'STAT_AND_ML5': 8, 'ML5_ONLY': 1}`
  - `#2`: `{'STAT_AND_ML5': 8, 'ML5_ONLY': 1}`
  - Tổng `18` lựa chọn: `{'STAT_AND_ML5': 16, 'ML5_ONLY': 2}`
  - 2/9 AI hợp lệ (`deepseek-v4-pro`: ['16','52'] và `opus_pc2`: ['52','16']) ĐÃ chọn số `16` (ML5_ONLY, hạng #75/100 Stat — bị loại khỏi `Stat Top-30`), chứng minh thực nghiệm `Stat Top-30` KHÔNG chặn cứng đầu ra. Tuy nhiên trong 18 lựa chọn (#1/#2) của 9 AI hợp lệ: `STAT_AND_ML5=16/18`, `STAT_ONLY=0/18`, `ML5_ONLY=2/18`, `OUTSIDE_BOTH=0/18`. Đáng chú ý số `13` (#1 XGBoost, #1 RandomForest, #2 LSTM, bị loại ở hạng #99/100 Stat) có 0/18 lượt chọn từ AI.
  - Phân biệt `SHADOW_V2`: Trong SHADOW_V2 v2.2 (9 ô), prompt dùng `top12_fact_candidates` (KHÔNG phải `Stat Top-30`). Mục `SH_P1_PHUC_DISCIPLINE` yêu cầu cứng bằng lời 'TỪ ĐÚNG 12 ỨNG VIÊN TRÊN', còn `strict_parse_two_distinct_numbers` chỉ kiểm 2 số khác nhau (không chặn thành viên Top-12 ở parser).

## 4. Kiểm kê toàn diện Nguồn Phúc (`11/10` & `25/10`, `84` hồ sơ `13/09–10/10/2026`)

| Thành phần | Bản `11/10` (84 hồ sơ live) | Bản `25/10` (bàn giao, chưa chạy live) | Tái lập `0` API? |
|---|---|---|---|
| **Phiên bản mã** | Bản chạy thật tạo ra 84 hồ sơ (13/09–10/10/2026); 1 chuyên gia duy nhất (`anthropic/claude-fable-5`), không có `tom_tat`, không có chuyên gia xiên riêng. | Bản bàn giao (không có hồ sơ live nào để kiểm hành vi thật); thêm `tom_tat` ≤25 từ, `_ap_xien_fable` ghi đè xiên (nhưng không sửa `verdict_reason`), lô 3 số 2 phương án. | CHỈ PHẦN MÃ (bản 25/10 không có hồ sơ runtime). |
| **Nguồn dữ liệu** | 120 kỳ cùng thứ gần nhất gộp cả miền (`W120`), đếm nháy mọi đài; 90 kỳ cùng thứ cấp đài-ngày cho `cung_dai_90` và lô 3 số. | Giữ cấu trúc `W120` & `90 kỳ cùng thứ`; không tách riêng đài (trừ khi tính xiên cùng đài). | CÓ (100% tái lập bằng code Python thuần trên lịch sử KQ). |
| **Bảng 8 số hot theo thứ** | Top 8 đuôi xếp theo số nháy giảm dần trong 120 kỳ cùng thứ (`W120`), hiển thị `về c lần (x%)` với `x = c/120`. | Tương tự `W120`. | CÓ (khớp 84/84 theo tên gốc DB Phúc; phát hiện đếm đôi 25 dòng trùng tên đài làm phồng 20/84 bảng). |
| **Đầu ra 2 số khác nhau 00..99** | `N_PICKS=2`, regex 2 chữ số 00..99, loại trùng, ép confidence 0–10, xếp giảm dần theo confidence (`ranked[0]` làm bạch thủ). KHÔNG kiểm thành viên trong Top-8. | Giữ nguyên + đòi `tom_tat` ≤25 từ. | KHÔNG (lựa chọn & confidence `4,5–6,5` phụ thuộc LLM của Phúc => `CHƯA_ĐO_ĐƯỢC_435_0_API`). |
| **Loại Bến Tre MN Thứ Ba** | Ghi nhận kế thừa quy tắc thị trường (F-BT / V11394–V11395) — cần loại khỏi tập đài dự đoán & chấm điểm. | Cần bảo toàn ở mọi prompt mới. | CÓ (100% quy tắc lịch đài cố định). |
| **Luật chống lặp (`ANTI_REPEAT_LOSSES=2`)** | Cấm số `ranked[0]` nếu 2 kỳ cùng thứ liền trước đều chốt đúng số đó và cả 2 đều `LOSE` (không `PENDING`). Thực tế 0/84 kích hoạt (42/84 không đủ 2 kỳ; 42/84 AI tự 'thắng giữ 17/21, thua đổi 0/42'). | Giữ nguyên `ANTI_REPEAT_LOSSES=2` (line 428, 887–902). | CÓ (kiểm lại từ lịch sử `predictions_main`, 84/84 meta khớp). |
| **Xiên 2 (`cung_dai_90`)** | Ghép số chính với số có tỉ lệ cùng về trên CÙNG 1 ĐÀI cao nhất trong 90 kỳ cùng thứ (`min_together=1`). Thực tế 84/84 dùng `cung_dai_90` (0 lần fallback số 2 AI). | Thêm `_ap_xien_fable` ghi đè `final['xien']` nhưng vẫn không sửa `verdict_reason`. | CÓ (tái lập 84/84 trên DB Phúc, 81/84 trên KQ do lệch dữ liệu). |
| **Lô 3 số** | AI chọn 1 chữ số hàng trăm trong các phương án (thứ trước 1 ngày / số gánh / đầu 0 / đầu 9) dựa thống kê 90 kỳ cùng thứ. | Thêm chọn số 2 trong 9 hàng trăm còn lại + `tom_tat2`. | CHỈ PHẦN BẢNG THỐNG KÊ (phần AI chọn hàng trăm phụ thuộc LLM => `CHƯA_ĐO_ĐƯỢC_435_0_API`). |
| **Cách chấm điểm** | Bạch thủ WIN nếu 2 số cuối có mặt bất kỳ đài nào trong miền; Chuyên gia/song thủ WIN nếu ≥1/2 số về; Xiên 2 WIN nếu CẢ 2 số về CÙNG 1 đài. | Giữ nguyên cách chấm. | CÓ (nhãn lưu khớp KQ 84/84). |

### 4.1. Khuyết tật đã xác minh

- **`DEF-PHUC-01`** — 25 dòng trùng tên đài (20/09–21/10/2025: HCM/TP. HCM, Huế/Thừa Thiên Huế, Đắc Nông/Đắk Nông, Đắc Lắc/Đắk Lắk): Đếm đôi làm phồng 20/84 bảng Top-8 & baseline; 14/84 hồ sơ đổi tập 8 số khi dựng lại trên KQ. *(nguồn: `BAO_CAO_B1_PHUC.md §6.3`)*
- **`DEF-PHUC-02`** — Nhầm nháy (occurrences) với kỳ (days) — nhãn `về c lần (x%)` với `x = c/120`: 78/84 hồ sơ (141 chỗ) AI đọc thành `c/120 kỳ/ngày`; TB hiển thị 55,7% trong khi tỉ lệ kỳ thật chỉ 42,4%. *(nguồn: `BAO_CAO_B1_PHUC.md §6.2`)*
- **`DEF-PHUC-03`** — Lệch giải thích Xiên 2 (`DOC_SAID ≠ CODE_DID`): 81/84 hồ sơ `verdict_reason` ghi `Xiên 2 = chính + số 2 AI` trong khi mã thật lưu `cung_dai_90` (chỉ trùng 3/84). 48/84 hồ sơ AI chọn số 2 'để đa dạng xiên 2' mà mã không dùng. *(nguồn: `BAO_CAO_B1_PHUC.md §4`)*
- **`DEF-PHUC-04`** — Sụp đổ In-sample vs Out-of-sample (chọn max của 100 số): Trên 84 hồ sơ: trong cửa sổ `W120` đạt `42,4%` vs nền `33,8%` (**`+8,6pp`**); ngoài cửa sổ ngày D thật chỉ `27/84 = 32,1%` vs nền `33,8%` (**`−1,7pp`**). Kiểm toán 5 năm Độc lập (doi3, n=5.197 ô 2022–2026): `w90_ky` đạt `32,36%` vs nền `32,27%` (`+0,09pp`, z=`+0,14`); `w90_nhay` đạt `30,92%` (`−1,35pp`, z=`−2,11`). *(nguồn: `BAO_CAO_B1_PHUC.md §6.1 · doi3 task3`)*
- **`DEF-PHUC-05`** — Lệch dữ liệu 15 miền-ngày giữa DB Phúc và KQ (`6` lệch tập đài + `9` lệch giá trị 2026): Chưa có nguồn thứ ba xác minh; nằm ngoài cửa sổ 14 ngày của F14 (gần nhất 04/07/2026). *(nguồn: `BAO_CAO_B1_PHUC.md §6.4`)*
- **`DEF-PHUC-06`** — Nhiễu ngoài miền trong bộ tài liệu bàn giao (`GIAI_THICH_XS70.md`, `XS70_code_trich.py`): Phát hiện RM-10 (doi3): XS70/ee88 là bot cá cược bóng đá 'Xỉu Muộn 70', tuyệt đối không đưa vào hệ xổ số. *(nguồn: `ket_qua_doi3_prompt_that_va_tung_doan_phuc_20261231.json (PHUC-08)`)*

### 4.2. Phân tách phần tái lập bằng code vs phần phụ thuộc LLM (`CHƯA_ĐO_ĐƯỢC_435_0_API`)
- **Tái lập được `0` API:**
  - Bảng W120 (8 số) và W90 cấp đài-ngày (sau khi khử 25 dòng trùng đài & tách rõ nháy vs kỳ)
  - Luật lịch đài (loại Bến Tre MN Thứ Ba)
  - Luật chống lặp `ANTI_REPEAT_LOSSES=2`
  - Thuật toán Xiên 2 `cung_dai_90`
  - Luật chấm điểm BT / ST≥1 / Xiên 2 cùng đài
  - Kiểm định backtest ngoài mẫu 5 năm cho các bảng quy tắc thuần Python
- **Phụ thuộc LLM của Phúc (`CHƯA_ĐO_ĐƯỢC_435_0_API`):**
  - Cách LLM (`claude-fable-5`) chọn 2 số từ bảng Top-8 kết hợp nhật ký U3/U4/U5 ('thắng giữ, thua đổi')
  - Chấm confidence c1/c2 thang 0–10 của LLM
  - Lựa chọn hàng trăm Lô 3 số của LLM
  - Toàn bộ hành vi bản bàn giao 25/10 (`tom_tat`, `_ap_xien_fable`, Lô 3 số 2 phương án) vì không có hồ sơ live

## 5. Tự kiểm bảo mật đầu ra
- Kết quả quét bảo mật đính kèm trong trường `security_scan` của tệp JSON (`0` IPv4, `0` đường dẫn đặc quyền, `0` định danh SSH, `0` email, `0` khóa API).
