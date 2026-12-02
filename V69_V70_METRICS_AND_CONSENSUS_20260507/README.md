# V69 metrics + V70 CONSENSUS_V1 — beats OFFICIAL on test-lane

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** các tỉ lệ / tiền / so sánh hiệu quả của tầng CONSENSUS · HYBRID · HIGH trong tài liệu này (V69 → V77 và các bảng tổng hợp trích lại sau đó) đo trên bản tính bù 14 ngày hoặc bản chạy lại 19:00 SAU giờ xổ — trước giờ xổ tầng CONSENSUS ở MT chưa từng có dòng nào; số «HYBRID» MT trước giờ xổ thực chất là số V67 (AE) tính 23:40 đêm trước (kiểm độc lập V11214: 0 dòng lane trước xổ · mã scheduler · chính mục V77). Số V67 / V68 (AE) tính bù trong cửa sổ dựng phương pháp, n ≤ 14 ngày mỗi miền — chưa được phép kết luận (RM-04). Đo sạch về sau (V11214, `_v11214_so_sanh_phuong_phap.py`, DB máy chủ chỉ đọc): `MT_HYBRID_V1` ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01); 01/07 → 28/11, tính việc chọn trong 180 chuỗi: p 0,13–0,18 ⇒ `MAY_RUI` · quyết định đã dựa vào: trạng thái «owner-final balanced» V73 (07/05) và nhãn V82 (RL-069) — lane đã dừng (QD-089 G4), không còn hiệu lực.

Published: 2026-05-07 01:55 VN.

## Highlights

- 14d backfill ALL-region: CONSENSUS_V1 47.5% [95%CI 32.9-62.5] vs OFFICIAL 42.9% [29.1-57.8] = +4.6pp on n=40.
- Per-region: MB +9.9pp 🏆; MN +3.3pp; MT tie.
- Discovery: 3+ method agreement bucket -> 64.3% hit rate vs 28.9% single-method.
- C-16 budget expansion 8-10 -> 15-20 helps MN (+7pp) but hurts MT/MB (-14pp). Owner directive correct for MN.
- V67 ADAPTIVE_EXPLOIT_V1 keeps highest hit rate (60%) on small sample (n=10).
- All methods +profit (payout 70-80x); CONSENSUS leads at +1430u vs OFFICIAL +1358u.

- Main: [V69_V70_REPORT.md](V69_V70_REPORT.md)
- Manifest: [MANIFEST.json](MANIFEST.json)
- Index: [00_READING_INDEX.md](00_READING_INDEX.md)

## Hard contract

Test-lane only. ZERO touching `/du-doan`/`final_bundles`/scoring/model_registry/prompt.
