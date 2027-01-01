# Mũi E (V11415) — Kiểm thử vận hành Đầu-Cuối 3 miền (`MN / MT / MB`) & Kiểm toán 4 luồng

- **Thời điểm chạy (VN):** `2027-01-01T19:33:58+07:00` → `2027-01-01T19:35:14+07:00`
- **Relay:** `relay_hermes_v31/1.3.1` (`sha16_lf=d913d215168101e3`)
- **Chi phí API mới:** **`$0.00`** (`ai_mode='offline_stub'`, **`4/4` ML artifact thật**)
- **Sandbox cô lập:** `/var/tmp/e2e_3mien_v11415_20270101_193358` · `sandbox_exists_after=False`
- **Toàn vẹn live (`pre_live == post_live`):** **`True`** (`gen_out`, `score_out`, `benchmarks`, `results`, `budget_ledger.json`, `28/28` ML artifact SHA)
- **Kết quả kịch bản E2E:** **`18/18` PASS (`all_pass=True`)**

## 1. Bảng kết quả `18` kịch bản vận hành (`3` miền × `6` kịch bản)

| # | Kịch bản | Miền | PASS | Bằng chứng chính |
|---:|---|---|---|---|
| 1 | `MISSING_LOCK_OR_FREEZE` | `MN` | `PASS` | (a) rc=20 `MISSING_PRE_DRAW_FINAL_A_FREEZE`, backfill=False; (b) LOCK_MISSING → bt_elig=False, st_elig=False, n=0 |
| 2 | `MISSING_STATION` | `MN` | `PASS` | thiếu `Trà Vinh` → rc=30 `CHO_KET_QUA`, score_exists=False, dash=`Chờ chấm`/`Thiếu bằng chứng` |
| 3 | `HAPPY_PATH` | `MN` | `PASS` | 4/4 ML thật + stub isolated=True; BT_elig=True, ST_elig=False, 3 receipts OK, dash khớp 1-1 (`-1 (Shadow mất)` / `Không đủ điều kiện (không tính thua)`) |
| 4 | `IDEMPOTENT_RESCORE` | `MN` | `PASS` | reused=True, score_sha_same=True, gen_sha_same=True |
| 5 | `SCORER_FAULT_FAIL_CLOSED` | `MN` | `PASS` | injected `SyntaxError` → remote_rc=1, relay_rc=1 `SCORE_RC_1` |
| 6 | `OVERLAP_LOCK_GUARD` | `MN` | `PASS` | lock_held → rc=2 `OVERLAP_SKIPPED_LOCK_HELD`, double_run=0 |
| 7 | `MISSING_LOCK_OR_FREEZE` | `MT` | `PASS` | (a) rc=20 `MISSING_PRE_DRAW_FINAL_A_FREEZE`, backfill=False; (b) LOCK_MISSING → bt_elig=False, st_elig=False, n=0 |
| 8 | `MISSING_STATION` | `MT` | `PASS` | thiếu `Ninh Thuận` → rc=30 `CHO_KET_QUA`, score_exists=False, dash=`Chờ chấm`/`Thiếu bằng chứng` |
| 9 | `HAPPY_PATH` | `MT` | `PASS` | 4/4 ML thật + stub isolated=True; BT_elig=True, ST_elig=True, 3 receipts OK, dash khớp 1-1 (`0 (Hòa)` / `0 (Hòa)`) |
| 10 | `IDEMPOTENT_RESCORE` | `MT` | `PASS` | reused=True, score_sha_same=True, gen_sha_same=True |
| 11 | `SCORER_FAULT_FAIL_CLOSED` | `MT` | `PASS` | injected `ZeroDivisionError` → remote_rc=1, relay_rc=1 `SCORE_RC_1` |
| 12 | `OVERLAP_LOCK_GUARD` | `MT` | `PASS` | lock_held → rc=2 `OVERLAP_SKIPPED_LOCK_HELD`, double_run=0 |
| 13 | `MISSING_LOCK_OR_FREEZE` | `MB` | `PASS` | (a) rc=20 `MISSING_PRE_DRAW_FINAL_A_FREEZE`, backfill=False; (b) LOCK_MISSING → bt_elig=False, st_elig=False, n=0 |
| 14 | `MISSING_STATION` | `MB` | `PASS` | thiếu `Hải Phòng` → rc=30 `CHO_KET_QUA`, score_exists=False, dash=`Chờ chấm`/`Thiếu bằng chứng` (+ thiếu ĐB rc=30) |
| 15 | `HAPPY_PATH` | `MB` | `PASS` | 4/4 ML thật + stub isolated=True; BT_elig=True, ST_elig=True, 3 receipts OK, dash khớp 1-1 (`0 (Hòa)` / `0 (Hòa)`) |
| 16 | `IDEMPOTENT_RESCORE` | `MB` | `PASS` | reused=True, score_sha_same=True, gen_sha_same=True |
| 17 | `SCORER_FAULT_FAIL_CLOSED` | `MB` | `PASS` | injected `SANDBOX_FAULT_INJECTED` → remote_rc=1, relay_rc=1 `SCORE_RC_1` |
| 18 | `OVERLAP_LOCK_GUARD` | `MB` | `PASS` | lock_held → rc=2 `OVERLAP_SKIPPED_LOCK_HELD`, double_run=0 |

- **Kiểm phụ `MN` Thứ Ba (`2026-12-29` — loại Bến Tre):** `pass=True`, `excluded_bentre_tue_rows=1`, `play=['Vũng Tàu', 'Bạc Liêu']`, `excl=['Bến Tre']`, `winning_tails_count=26`.

## 2. Bảng độ phủ chuẩn hóa `4` luồng độc lập theo miền (`MN / MT / MB`)

| Luồng | Miền | Trạng thái chuẩn | Dự kiến | Đã chạy | Đủ ĐK BT | Đủ ĐK ST | Cách ly | Lỗi | Chưa chạy | Ghi chú |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `Hermes_v31` | `MN` | `ĐÃ_CHẤM` | 1 | 1 | 1 | 0 | 0 | 0 | 0 | ONE-SHOT 2027-01-01; BT đủ điều kiện (khóa 1 số), ST KHÔNG_ĐỦ_CHỨNG_CỨ (LOCK_ONLY_COVERS_BT_NOT_ST); preflight 2026-12-31 tách riêng |
| `Hermes_v31` | `MT` | `KHÔNG_LÊN_LỊCH` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Chưa mở lịch live; đã kiểm diễn tập E2E sandbox 2027-01-01 (4/4 ML thật, $0 API) |
| `Hermes_v31` | `MB` | `KHÔNG_LÊN_LỊCH` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Chưa mở lịch live; đã kiểm diễn tập E2E sandbox 2027-01-01 (4/4 ML thật, $0 API) |
| `B_WAVE1` | `MN` | `CÁCH_LY` | 15 | 4 | 3 | 3 | 1 | 0 | 11 | 2026-12-29..2027-01-12; ngày 2027-01-01 MN lệch B0 (V10640 specialist) |
| `B_WAVE1` | `MT` | `ĐÃ_CHẤM` | 15 | 4 | 4 | 4 | 0 | 0 | 11 | 2026-12-29..2027-01-12 |
| `B_WAVE1` | `MB` | `ĐÃ_CHẤM` | 15 | 4 | 4 | 4 | 0 | 0 | 11 | 2026-12-29..2027-01-12 |
| `Pilot_v2_1b` | `MN` | `ĐÃ_CHẤM` | 28 | 5 | 3 | 3 | 2 | 0 | 23 | REGIME_1 Opus=3/13; REGIME_0 cách ly=2 |
| `Pilot_v2_1b` | `MT` | `LỖI_CHẠY` | 28 | 5 | 4 | 4 | 0 | 1 | 23 | REGIME_1 Opus=4/14; gpt-oss-120b PAUSED (1 cặp lỗi truncate ở MT) |
| `Pilot_v2_1b` | `MB` | `ĐÃ_CHẤM` | 28 | 4 | 4 | 4 | 0 | 0 | 24 | REGIME_1 Opus=4/14; REGIME_0 cách ly=0 |
| `SV2_WAVE1` | `MN` | `KHÔNG_ĐỦ_CHỨNG_CỨ` | 15 | 3 | 2 | 0 | 0 | 0 | 12 | 2026-12-26..2026-12-28 (đã dừng từ 29/12); thiếu chứng cứ BT=1, ST=3 |
| `SV2_WAVE1` | `MT` | `ĐÃ_CHẤM` | 15 | 3 | 3 | 3 | 0 | 0 | 12 | 2026-12-26..2026-12-28 (đã dừng từ 29/12); thiếu chứng cứ BT=0, ST=0 |
| `SV2_WAVE1` | `MB` | `ĐÃ_CHẤM` | 15 | 3 | 3 | 3 | 0 | 0 | 12 | 2026-12-26..2026-12-28 (đã dừng từ 29/12); thiếu chứng cứ BT=0, ST=0 |

## 3. Kiểm toán sâu lịch / log / sổ chi phí

- **`Hermes v3.1` (`budget_ledger.json` RO):** `20` sự kiện `SETTLE` = **`$0.167217`** vs `spent_wave_usd` = **`$0.167217`** (lệch `$0.000000`, khớp=`True`). Tách: preflight `2026-12-31` = `$0.082472` + live `MN 2027-01-01` = `$0.084745` (`inflight=0`, `denied=0`, timer lặp VPS=`0`).
- **`Hermes v3.1` (`relay_v31_run_log.jsonl`):** `9` dòng, thiếu `exit_code`: `0`, dòng `exit_code != 0`: `1` (đúng lượt `score MN 16:48:49 rc=1` trước bản vá `1.3.1`).
- **`Pilot v2.1b` (`budget_state.json` vs `budget_ledger.jsonl`):** `20` sự kiện `SETTLE_PAIR` (`6` tiền chính thức `$0.63960353` + `14` chính thức `$2.57278245`) = **`$3.21238598`** vs `spent_actual_usd` = **`$3.21238598`** (lệch `$0.00000000`, khớp=`True`).
- **`Pilot v2.1b` (`pilot_v2_1b_run_log.jsonl`):** `21` dòng, **`21/21` `THIẾU_EXIT_CODE_TRONG_LOG`** (cần bổ sung ghi `exit_code` vào runner Pilot trong bản vá sau — không chỉ nhìn `status`).
- **`B-WAVE1` (`b_wave1_run_log.jsonl` + tệp):** `23` dòng (`missing_exit_code=0`, `nonzero=0`); `12` seal + `12` score + `0` invalid ⇒ **`11/45` hợp lệ + `1` cách ly + `33` chưa đến lịch**. *(2026-12-29 MN auto-seal chạy trước khi logger v1.2.2 bắt đầu ghi dòng đầu (auto-score MN 29/12), nhưng tệp __seal.json và __score_v1.json đều đủ 12/12.)*

## 4. Đối chiếu `pre_live == post_live` trên `srv2277540`

- `gen_out`: `1` → `1`
- `score_out`: `1` → `1`
- `benchmarks`: `1` → `1`
- `results`: `2` → `2`
- `budget_ledger_sha256`: `0e8b186c782afa9c` → `0e8b186c782afa9c`
- `ml_artifacts`: `28` tệp (`d1881cb3bd2da431`) → `28` tệp (`d1881cb3bd2da431`)

