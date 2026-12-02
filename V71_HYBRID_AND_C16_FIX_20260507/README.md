# V71 — HYBRID_V1 + C-16 score-gate fix

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** các tỉ lệ / tiền / so sánh hiệu quả của tầng CONSENSUS · HYBRID · HIGH trong tài liệu này (V69 → V77 và các bảng tổng hợp trích lại sau đó) đo trên bản tính bù 14 ngày hoặc bản chạy lại 19:00 SAU giờ xổ — trước giờ xổ tầng CONSENSUS ở MT chưa từng có dòng nào; số «HYBRID» MT trước giờ xổ thực chất là số V67 (AE) tính 23:40 đêm trước (kiểm độc lập V11214: 0 dòng lane trước xổ · mã scheduler · chính mục V77). Số V67 / V68 (AE) tính bù trong cửa sổ dựng phương pháp, n ≤ 14 ngày mỗi miền — chưa được phép kết luận (RM-04). Đo sạch về sau (V11214, `_v11214_so_sanh_phuong_phap.py`, DB máy chủ chỉ đọc): `MT_HYBRID_V1` ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01); 01/07 → 28/11, tính việc chọn trong 180 chuỗi: p 0,13–0,18 ⇒ `MAY_RUI` · quyết định đã dựa vào: trạng thái «owner-final balanced» V73 (07/05) và nhãn V82 (RL-069) — lane đã dừng (QD-089 G4), không còn hiệu lực.

Published: 2026-05-07 02:05 VN.

## Highlights

- C-16 0.42 score gate dropped (was MN-biased). MN/MT/MB all reach target_max=20 voters.
- V71 HYBRID combines CONSENSUS+EXPLOIT+BUDGET into CROWN/HIGH/MEDIUM/LOW/SKIP tiers.
- 14d backfill ALL-region n=42:
  - HYBRID 45.2% [31.2-60.1] vs OFFICIAL 42.9% [29.1-57.8] = +2.3pp
  - **MT TIED OFFICIAL 57.1%** (was -14.2pp under with C-16 alone) - RESCUED
  - **MB +7.1pp vs OFFICIAL** - RESCUED
- HYBRID covers all 42 days (no SKIP).

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** «57,1%» / «4/4» / số hiệu quả tầng CONSENSUS · HYBRID ở đây đo trên bản tính bù hoặc bản chạy lại SAU giờ xổ — không chơi được; số «HYBRID» MT trước giờ xổ là số V67 (AE) đêm trước; đo sạch (V11214): ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01) ⇒ `MAY_RUI`. Chi tiết: sổ rút lại (kho riêng) RL-077.

## Hard contract

Test-lane only. ZERO touching `/du-doan`/`final_bundles`/scoring/model_registry/prompt.
