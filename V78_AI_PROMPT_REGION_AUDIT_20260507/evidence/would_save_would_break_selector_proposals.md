# Would-save / Would-break Selector Proposals — V78

> ⚠ **RÚT LẠI — RL-077 (02/12/2026, V11238 · FU-473):** các tỉ lệ / tiền / so sánh hiệu quả của tầng CONSENSUS · HYBRID · HIGH trong tài liệu này (V69 → V77 và các bảng tổng hợp trích lại sau đó) đo trên bản tính bù 14 ngày hoặc bản chạy lại 19:00 SAU giờ xổ — trước giờ xổ tầng CONSENSUS ở MT chưa từng có dòng nào; số «HYBRID» MT trước giờ xổ thực chất là số V67 (AE) tính 23:40 đêm trước (kiểm độc lập V11214: 0 dòng lane trước xổ · mã scheduler · chính mục V77). Số V67 / V68 (AE) tính bù trong cửa sổ dựng phương pháp, n ≤ 14 ngày mỗi miền — chưa được phép kết luận (RM-04). Đo sạch về sau (V11214, `_v11214_so_sanh_phuong_phap.py`, DB máy chủ chỉ đọc): `MT_HYBRID_V1` ngoài mẫu 11/05 → 30/06 −2,4tr (z −0,01); 01/07 → 28/11, tính việc chọn trong 180 chuỗi: p 0,13–0,18 ⇒ `MAY_RUI` · quyết định đã dựa vào: trạng thái «owner-final balanced» V73 (07/05) và nhãn V82 (RL-069) — lane đã dừng (QD-089 G4), không còn hiệu lực.

| proposal | 4d_effect | classification | reason |
| --- | --- | --- | --- |
| MN prefer V67 when V67 fires and official/AI herd disagrees | Would save 2026-05-07 MN; no observed break in 4d because V67 only emitted 1 row | WAIT_7D_LIVE | Positive but sample n=1 for current live config |
| MB all-method cold diversification prompt | No selector method would save MB 4d; prompt should report low confidence | IMPLEMENT_NOW_TEST_LANE_ONLY | Shadow prompt/audit only, no official selector change |
| MT consensus-first hard preference | V70/V73 4/4 after V77 timing fix | KEEP_CURRENT | Do not disturb MT |
| Independent cluster consensus | Needed because raw agreement can be clones; not enough data | WAIT_14D_FRESH_EVIDENCE | Requires cluster lineage metric |

No selector change was promoted in V78. Only shadow prompts + shadow audit tables were implemented.
