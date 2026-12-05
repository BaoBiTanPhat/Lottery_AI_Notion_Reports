# V98 DB Freshness Audit

## Sync info (Pre-V98 audit)

- DB Source: VPS `/root/Lottery_AI_Test/data/lottery_ai.db`
- Sync timestamp: 2026-05-09 00:30 VN (post Phase 0 sync)
- Sync manifest: `artifacts/live_sync/latest_manifest.json`
- DB access: **FRESH_SYNC**
- Freshness status: ✅ Fresh — copy-of-VPS within last 20 minutes

## Today (2026-05-09) row counts at audit time

| Table | Today rows |
|---|---|
| `predictions` | 81 (3 region × 27 models avg) |
| `final_bundles` | 3 (one per region tomorrow MN/MT/MB) |
| `model_daily_eval` | 0 (eval rebuilds nightly post-cascade) |
| `du_doan_test_*` | varies |

## V93/V94/V95/V96 shadow tables today

- `v93_wr_gate_filter_audit_shadow`: 2055 rows total, 50/today
- `v93_verdict_weight_recalibration_shadow`: 910 rows total, 25/today
- `v93_mn_save_signal_per_method_shadow`: 204 rows total, 5/today
- `v94_cross_region_spillover_aware_shadow`: 3211 rows total, 95/today
- `v94_cross_region_leakage_continuous_monitor`: 540 rows total, 18/today
- `v94_no_token_first_simulation_shadow`: 5 rows
- `v95_data_freshness_audit_shadow`: 1502 rows
- `v95_ai_context_completeness_shadow`: 1337 rows
- `v96_master_tracker_daily_snapshot`: 1 row (today)

## V95 data integrity shadow snapshot (30d)

| Region | Integrity | n | main_hits | main_hit_pct |
|---|---|---|---|---|
| MN | clean | TBD via V98 panel 9 | TBD | TBD |
| MN | provisional | TBD | TBD | TBD |
| MT | clean | TBD | TBD | TBD |
| MT | provisional | TBD | TBD | TBD |
| MB | clean | TBD | TBD | TBD |
| MB | provisional | TBD | TBD | TBD |

→ Live values populated via V98 Command Center Panel 9 (Data Freshness 30d).

## Cross-region leakage 30d (V94.1 monitor)

| Pair | 7d Δpp | 14d Δpp | 30d Δpp | Alert |
|---|---|---|---|---|
| MN→MT | TBD | TBD | +13.70 | ALERT_HIGH |
| MN→MB | TBD | TBD | +12.78 | ALERT_HIGH |
| MT→MB | TBD | TBD | +6.32 | ALERT_MEDIUM |
| MT→MN | TBD | TBD | TBD | TBD |
| MB→MN | TBD | TBD | TBD | TBD |
| MB→MT | TBD | TBD | TBD | TBD |

> ⚠ **RÚT LẠI — RL-101 (05/12/2026, V11277 · FU-482 N10):** «Cross-region spillover CONFIRMED … 30d aggregate MN→MT +13.70pp, MN→MB +12.78pp, MT→MB +6.32pp» · «Cross-region next-day MN→MT 60d/90d +24.29/+21.61pp — edge mạnh nhất hệ thống» · «Strongest single edge in entire system» (V20.3.37.94 / V94.1, 08/05/2026; V66 «MN→MT next-day là edge mạnh nhất») — đo trong CHÍNH cửa sổ đã nhìn (30/60/90 ngày tới 08/05), nhóm nhỏ (~19–21 lượt), nền trung bình. Đo lại đúng định nghĩa (bạch thủ OFFICIAL trượt ở miền nguồn, chỉ dòng tạo trước hạn §55, nền từng ngày = |tập đuôi miền đích| / 100) trên DB dịch vụ: TRONG cửa sổ V94 (≤ 08/05) MN→MT cùng ngày n 21 · 52,4% vs nền 34,0% (+18,3, z +1,79) — tái hiện «lợi thế»; NGOÀI cửa sổ (09/05 → 04/12) **n 119 · 32,8% vs nền 35,1% (−2,4 điểm, z −0,54)**; MN(D)→MT(D+1) ngoài cửa sổ **n 118 · 34,7% vs nền 34,9% (−0,2, z −0,04)**; MN→MB ngoài cửa sổ n 119 · +1,3 điểm (z +0,34) ⇒ đúng mẫu PRJ-SELECTION-WINDOW-001: «lợi thế» chỉ có trong cửa sổ chọn. V11212 T8 (số đã xổ MN ⇒ MT cùng ngày, 2.392 ngày): −0,41% [−1,81%; +0,99%]. Số V94 gộp cả số bầy AI / no-token — đo lại bằng bạch thủ official (thước sạch nhất). Đo lại: `docs/phien_20261205/fu482/n10_spillover.py`. Quyết định đã dựa vào: V94.1 (08/05) dựng 3 bảng bóng spillover-aware + bộ theo dõi rò rỉ + tài liệu doctrine (CHỈ BÓNG) — job `v94_safe_batch` không đăng ký từ V11221 G4 (02/12); FU-164 (huỷ) · FU-165 · FU-167 (đề xuất đổi doctrine Anti-Trap — đóng, chưa thi hành); V98 C6 «CONFIRMED SHADOW_ONLY + HIGH_IMPACT_ON_ACCURACY». Không vào đường chính thức. Chi tiết: sổ rút lại (kho riêng) RL-101.

→ Live values populated via V98 Command Center Panel 8.

## No-write doctrine

V98 audit phase: NO writes to DB. Evidence read from existing shadow tables built by V93/V94/V95/V96 cron. V98 Command Center backend `_v98_command_center.py` is read-only aggregator.
