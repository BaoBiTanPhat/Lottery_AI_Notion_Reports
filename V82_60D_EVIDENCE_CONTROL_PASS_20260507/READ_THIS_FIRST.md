# V82 — read this first

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** các tỉ lệ / tiền / so sánh hiệu quả của tầng CONSENSUS · HYBRID · HIGH trong tài liệu này (V69 → V77 và các bảng tổng hợp trích lại sau đó) đo trên bản tính bù 14 ngày hoặc bản chạy lại 19:00 SAU giờ xổ — trước giờ xổ tầng CONSENSUS ở MT chưa từng có dòng nào; số «HYBRID» MT trước giờ xổ thực chất là số V67 (AE) tính 23:40 đêm trước (kiểm độc lập V11214: 0 dòng lane trước xổ · mã scheduler · chính mục V77). Số V67 / V68 (AE) tính bù trong cửa sổ dựng phương pháp, n ≤ 14 ngày mỗi miền — chưa được phép kết luận (RM-04). Đo sạch về sau (V11214, `_v11214_so_sanh_phuong_phap.py`, DB máy chủ chỉ đọc): `MT_HYBRID_V1` ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01); 01/07 → 28/11, tính việc chọn trong 180 chuỗi: p 0,13–0,18 ⇒ `MAY_RUI` · quyết định đã dựa vào: trạng thái «owner-final balanced» V73 (07/05) và nhãn V82 (RL-069) — lane đã dừng (QD-089 G4), không còn hiệu lực.

60D EVIDENCE CONTROL PASS. Audit-only, KHÔNG động official.

## Owner directive met

- Đọc latest GitHub report ✓ (latest = V81 commit `54ea5c8`)
- Verify P0.1→P0.6 ✓ (all 6 implemented in shadow; only P0.6 has 7d/14d proof)
- Real 60D audit cho all methods có đủ data ✓
- Tách rõ 60d/30d/14d/7d/4d/2d ✓
- Region-specific evaluation ✓
- Safety classification + optimal plan ✓
- Vietnamese owner report ✓
- Official UNCHANGED ✓

## Key 60D findings (real evidence)

- **MN**: 2 method clean beat OFFICIAL — SPECIALIST_ROSTER +6.7pp save=4 break=0; AI_CHAIN_PRESERVATION +7.5pp save=5 break=1. PROMOTION_CANDIDATE_AFTER_DOSSIER (test-lane voter only).
- **MT**: OFFICIAL 50% strongest baseline. AI_HERD -6.7pp with 12 breaks. CONSENSUS_FIRST_DOCTRINE_CONFIRMED.
- **MB**: cold confirmed; all methods within ±5pp; needs 7d cold-streak watch and possibly forensic deep dive.

> ⚠ **RÚT LẠI — RL-069 (02/12/2026, V11221; gắn tại bản công khai ở V11238):** các nhãn «PROMOTION_CANDIDATE_CLEAN» · «PROMOTION_CANDIDATE_AFTER_DOSSIER» · «MN_2_PROMOTION_CANDIDATES_60D_CLEAN» là nhãn VIẾT TAY, không qua ngưỡng thống kê nào: n 41–60; McNemar trên chính cột Sv/Br: MN AI_CHAIN 5/1 p 0,22 · MN SPECIALIST 4/0 p 0,13 · MB SPECIALIST 5/0 p 0,06 · MT AI_HERD 8/12 p 0,50 — 0/12 phép p < 0,05 · quyết định đã dựa vào: không quyết định owner nào. Chi tiết: `docs/SO_RUT_LAI.json` RL-069.

## What is INSUFFICIENT data

- V67, V70, V73 selectors: 4-15d trace only.
- V79 cluster + cross-verify: 4d only.
- V80 rule-phase + no-token rule pack + MB regime + MN save: 4d only.
- V81 provider pilot: 2d only.

→ NONE of these can be promoted now. All require ≥14d natural live + dossier + owner OK.

## Hard locks remaining

- Official path UNCHANGED.
- No selector promotion without dossier + owner OK.
- No global NO_TOKEN floor change (region-specific only).

Main: [V82_REPORT.md](V82_REPORT.md)
Source of truth: [LATEST_REPORT.json](https://raw.githubusercontent.com/irissnss/Lottery_AI_Notion_Reports/main/LATEST_REPORT.json)
