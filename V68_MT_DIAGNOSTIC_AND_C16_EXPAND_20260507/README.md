# V68 — MT diagnostic + C-16 budget expansion 15-20 voters

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** các tỉ lệ / tiền / so sánh hiệu quả của tầng CONSENSUS · HYBRID · HIGH trong tài liệu này (V69 → V77 và các bảng tổng hợp trích lại sau đó) đo trên bản tính bù 14 ngày hoặc bản chạy lại 19:00 SAU giờ xổ — trước giờ xổ tầng CONSENSUS ở MT chưa từng có dòng nào; số «HYBRID» MT trước giờ xổ thực chất là số V67 (AE) tính 23:40 đêm trước (kiểm độc lập V11214: 0 dòng lane trước xổ · mã scheduler · chính mục V77). Số V67 / V68 (AE) tính bù trong cửa sổ dựng phương pháp, n ≤ 14 ngày mỗi miền — chưa được phép kết luận (RM-04). Đo sạch về sau (V11214, `_v11214_so_sanh_phuong_phap.py`, DB máy chủ chỉ đọc): `MT_HYBRID_V1` ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01); 01/07 → 28/11, tính việc chọn trong 180 chuỗi: p 0,13–0,18 ⇒ `MAY_RUI` · quyết định đã dựa vào: trạng thái «owner-final balanced» V73 (07/05) và nhãn V82 (RL-069) — lane đã dừng (QD-089 G4), không còn hiệu lực.

Published: 2026-05-07 01:45 VN.

- Main: [V68_REPORT.md](V68_REPORT.md)
- Manifest: [MANIFEST.json](MANIFEST.json)
- Index: [00_READING_INDEX.md](00_READING_INDEX.md)

## Highlights

- MT regression diagnosed: 4/6 V67 picks were single-source noise (single cross MN→MT factor ~1.23-1.25 has good expected edge but high single-day variance).
- V67.1 STRICT-confidence gate (no penalty): skip emit when `top.contributions<2 AND score<1.5`.
  - MT 33% → 50%; MN 100% (fewer rows but cleaner); MB unchanged.
- C-16 budget expanded `target_min/max 8/10 → 15/20`.
  - 2026-05-07 MN selected 20, MT 15, MB 15.

## Hard contract

- Test-lane only. ZERO touching `/du-doan`/`final_bundles`/scoring/model_registry/prompt.
