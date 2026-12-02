# Quét 4 thứ trên prompt dump TỪ HÀM ĐANG SERVE (V11222 · Câu D-2)

| miền | model | system trước→sau | user trước→sau | tổng trước→sau |
|---|---|---|---|---|
| MN | claude-opus-4-6 | 7,683 → 6,845 | 41,458 → 35,046 | 49,141 → 41,891 (-7,250) |
| MN | gemini-2.5-flash | 7,683 → 6,845 | 41,451 → 35,039 | 49,134 → 41,884 (-7,250) |
| MN | gpt-oss-120b | 7,683 → 6,845 | 44,394 → 37,982 | 52,077 → 44,827 (-7,250) |
| MT | claude-opus-4-6 | 7,683 → 6,845 | 40,872 → 34,460 | 48,555 → 41,305 (-7,250) |
| MT | gemini-2.5-flash | 7,683 → 6,845 | 40,964 → 34,552 | 48,647 → 41,397 (-7,250) |
| MT | gpt-oss-120b | 7,683 → 6,845 | 43,789 → 37,377 | 51,472 → 44,222 (-7,250) |
| MB | claude-opus-4-6 | 7,683 → 6,845 | 41,998 → 35,586 | 49,681 → 42,431 (-7,250) |
| MB | gemini-2.5-flash | 7,683 → 6,845 | 42,134 → 35,722 | 49,817 → 42,567 (-7,250) |
| MB | gpt-oss-120b | 7,683 → 6,845 | 45,080 → 38,668 | 52,763 → 45,513 (-7,250) |

Tổng 9 prompt: 451,287 → 386,037 ký tự (-65,250; -14.5%)

## (1)+(3) Dấu vết thứ đã gỡ còn trong prompt SAU (TRONG_PROMPT) — phải = 0
- MN/claude-opus-4-6: 0
- MN/gemini-2.5-flash: 0
- MN/gpt-oss-120b: 0
- MT/claude-opus-4-6: 0
- MT/gemini-2.5-flash: 0
- MT/gpt-oss-120b: 0
- MB/claude-opus-4-6: 0
- MB/gemini-2.5-flash: 0
- MB/gpt-oss-120b: 0

Đối chứng — cùng danh sách trên prompt TRƯỚC (phải > 0, chứng minh phép quét bắt được):
- MN/claude-opus-4-6: 44 lần · 31 loại
- MT/claude-opus-4-6: 44 lần · 31 loại
- MB/claude-opus-4-6: 44 lần · 31 loại

## (1) Mệnh lệnh «Khi prompt có phần "X"» mà X không có (treo)
- truoc MN/claude-opus-4-6: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MN/claude-opus-4-6: không treo
- truoc MN/gemini-2.5-flash: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MN/gemini-2.5-flash: không treo
- truoc MN/gpt-oss-120b: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MN/gpt-oss-120b: không treo
- truoc MT/claude-opus-4-6: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MT/claude-opus-4-6: không treo
- truoc MT/gemini-2.5-flash: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MT/gemini-2.5-flash: không treo
- truoc MT/gpt-oss-120b: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MT/gpt-oss-120b: không treo
- truoc MB/claude-opus-4-6: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MB/claude-opus-4-6: không treo
- truoc MB/gemini-2.5-flash: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MB/gemini-2.5-flash: không treo
- truoc MB/gpt-oss-120b: ['📊 KNOWLEDGE BASE', '🎯 RULE TAILS']
- sau MB/gpt-oss-120b: không treo

## (2) Few-shot SAU còn diễn thói quen đã gỡ (KB / DOW / nhiều nguồn KB)
- đoạn few-shot (1077 ký tự): sạch
```
## FEW-SHOT EXAMPLES:

### Example 1 (Signal mạnh — Strength 8+):
Data: 3 đài MN đều có đuôi 46/64 (cụm 4-6), ĐB=46, G8=91 → cụm 4-6-9
Pha: ĐẢO GƯƠNG (46↔64), trục=6, biên=4
Convergence: 64 → 3 nguồn (pha+freq+mirror) | 46 → 2 nguồn (pha+freq)
Strength: 8.5/10 (pha rõ + freq cao + ĐB hỗ trợ + mirror)
→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: mirror) — TÍN HIỆU MẠNH

### Example 2 (Signal trung bình):
Data: 3 đài MN có đuôi 47/74 (cụm 4-7), ĐB=47, G8=35 → cụm 3-4-7
Pha: GIAO TRỤC (4→5, dịch +1), trục=4, biên=7
Convergence: 47 → 3 nguồn (pha+freq+ĐB) | 74 → 2 nguồn | 95 → 0 nguồn (loại)
Strength: 6.5/10 (pha rõ nhưng freq trung bình + G8 không hỗ trợ trực tiếp)
→ CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 loại: evidence không đủ độc lập)

### Example 3 (Signal yếu):
Data: 3 đài MN có đuôi phân tán (12, 78, 55, 03), không cụm rõ
Pha: MIXED — pha lẫn lộn, không nhận diện rõ ràng
Strength: 3/10 (pha lộn + freq thấp + không có hỗ trợ)
→ ĐỀ XUẤT: 12 (chính — freq cao nhất duy nhất)
   Rủi ro: Tín hiệu yếu, chỉ 1 số — KHÔNG bịa thêm số phụ khi không có evidence
```

## (4) Hai câu ngược nhau
- truoc · dòng ngưỡng Strength (system): - Strength ≥ 7: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng | - Strength 4-6.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm | - Strength < 6: TÍN HIỆU YẾU — vẫn phải chốt 1 số (chọn có xác suất cao nhất) + ghi rõ rủi ro
- truoc · dòng ngưỡng Strength (user): không có
- sau · dòng ngưỡng Strength (system): - Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng | - Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm | - Strength < 6: TÍN HIỆU YẾU — vẫn phải chốt 1 số (chọn có xác suất cao nhất) + ghi rõ rủi ro
- sau · dòng ngưỡng Strength (user): không có
- đối chứng TRƯỚC MN/claude-opus-4-6 · top3_vs_toi_da_2: ['top ?3 optional', 'chốt top 2 trước, top 3']
- đối chứng TRƯỚC MN/claude-opus-4-6 · khuyen_cuoc: ['giảm cược', 'giảm vốn', 'skip']
- đối chứng TRƯỚC MN/claude-opus-4-6 · cam_chu_chot: ["không dùng 'chốt'"]
- đối chứng TRƯỚC MN/claude-opus-4-6 · uu_tien_nhieu_nguon: ['ưu tiên số xuất hiện trong NHIỀU nguồn', 'tăng nhẹ confidence']

## Diff TRƯỚC → SAU (MN/claude-opus-4-6) — chỉ các khối đã định gỡ/sửa

### system: 26 dòng bỏ · 13 dòng thêm
```diff
--- 
+++ 
@@ -55,6 +54,0 @@
-### 5f. KNOWLEDGE BASE (Deep Focus):
-Khi prompt có phần "📊 KNOWLEDGE BASE", đây là dữ liệu phân tích sâu từ TOÀN BỘ lịch sử. Bạn PHẢI:
-- **ĐÀI PATTERN**: Cross-reference top tails và ĐB/G8 hay ra của từng đài xổ hôm nay với cluster analysis
-- **DOW PATTERN**: Số nào hay xuất hiện vào THỨ NÀY cho miền đích → ưu tiên nếu trùng pha
-- **CONVERGENCE**: Nếu 1 số xuất hiện trong NHIỀU nguồn KB (ĐÀI pattern + DOW pattern) → tăng nhẹ confidence
-
@@ -65,3 +59 @@
-- Nguồn 3: KB ĐÀI pattern (top tails / ĐB hay ra / G8 hay ra)
-- Nguồn 4: KB THỨ pattern (DOW top tails)
-- Nguồn 5: Cặp đôi tương quan
+- Nguồn 3: Cặp đôi tương quan
@@ -71,5 +63,3 @@
-Đo 90 ngày, 3 miền, nền tính riêng từng ngày (07/08/2026):
-  · số có 1–2 nguồn: trúng 33,5% · nền 33,7% · z = −0,23
-  · số có **3 nguồn**: trúng **26,5%** · nền 33,4% · z = **−2,54** ← THẤP NHẤT
-  · số có ≥4 nguồn: trúng 32,8% · nền 34,8% · z = −1,04
-Vượt hiệu chỉnh so sánh bội (ngưỡng |z| ≥ 2,39). Bền cả hai nửa cửa sổ.
+Đo 90 ngày, 3 miền, nền tính riêng từng ngày (07/08/2026): số được nhiều nguồn cùng chỉ
+KHÔNG trúng tốt hơn nền — có ô còn THẤP hơn nền có ý nghĩa thống kê (26,5% so với nền 33,4%,
+z = −2,54; vượt hiệu chỉnh so sánh bội, bền cả hai nửa cửa sổ).
@@ -103,2 +93,2 @@
-- Strength ≥ 7: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng
-- Strength 4-6.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm
+- Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng
+- Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm
@@ -119,4 +109,3 @@
-KB: ĐÀI An Giang top tails=50,02,14 | DOW Thứ Năm top=14,73,02
-Convergence: 64 → 4 nguồn (pha+freq+mirror+KB) | 46 → 3 nguồn | 02 → 2 nguồn (KB ĐÀI+DOW)
-Strength: 8.5/10 (pha rõ + freq cao + ĐB hỗ trợ + mirror + KB xác nhận)
-→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: mirror+KB) — TÍN HIỆU MẠNH
+Convergence: 64 → 3 nguồn (pha+freq+mirror) | 46 → 2 nguồn (pha+freq)
+Strength: 8.5/10 (pha rõ + freq cao + ĐB hỗ trợ + mirror)
+→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: mirror) — TÍN HIỆU MẠNH
@@ -124 +113 @@
-### Example 2 (Signal trung bình — Strength 5-6):
+### Example 2 (Signal trung bình):
@@ -127 +115,0 @@
-KB: DOW top=30,12,14
@@ -129 +117 @@
-Strength: 5.5/10 (pha rõ nhưng freq trung bình + G8 không hỗ trợ trực tiếp)
+Strength: 6.5/10 (pha rõ nhưng freq trung bình + G8 không hỗ trợ trực tiếp)
@@ -132 +120 @@
-### Example 3 (Signal yếu — Strength < 4):
+### Example 3 (Signal yếu):
@@ -150,2 +138 @@
-        "phase_explanation": "Giải thích ngắn",
-        "kb_convergence": "Mô tả ngắn số nào trùng KB pattern"
+        "phase_explanation": "Giải thích ngắn"
```

### user: 144 dòng bỏ · 19 dòng thêm
```diff
--- 
+++ 
@@ -135,116 +134,0 @@
-📐 KIẾN THỨC ĐÃ XÁC MINH (Phase 0, 1001 ngày):
-
-  🔹 QUY LUẬT DỊCH CHUYỂN:
-  MN(D) ← đuôi 2 số từ MB(D-1)+MN(D-1)+MT(D-1). Giải: GĐB,G1,G2,G5,G7,G8.
-  MT(D) ← 3 miền D-1 + MN(D). Giải MN/MT: GĐB,G1,G2,G5,G7,G8. MB: GĐB,G1,G2,G6,G7.
-  MB(D) ← 3 miền D-1 + MN(D) + MT(D).
-
-  ⚠️ CẨN THẬN (1001d verified):
-  - Tuần/ngày chẵn lẻ: KHÔNG ảnh hưởng ở cấp global (diff<1%).
-  - Half-month (H1/H2): KHÔNG ảnh hưởng ở global (diff<1%).
-  - Week-of-month: CHỈ ảnh hưởng ở MN_T6 và MB_T5.
-
-  🚫 TUYỆT ĐỐI KHÔNG KẾT LUẬN:
-  - 'Tuần chẵn/lẻ luôn ảnh hưởng' (chỉ đúng ở 2/21 buckets)
-  - 'Rank 4-5 yếu' (12 rules rank 4-5 có score≥65, STRONG)
-  - 'MB chỉ 23%' (MB_T6 top1=23% nhưng top5=43%, cộng dồn mạnh)
-
-  📅 T4: Ngày YẾU NHẤT. MN 41%, MT 32%, MB 45%. Thận trọng.
-
-🎯 CHÍNH SÁCH QUYẾT ĐỊNH AI — 7 LỚP (Decision Policy V2):
-
-  📌 LỚP 1 — ƯU TIÊN:
-  • Mined Rules V2 (rule_engine) là SSOT cho scoring — prompt KHÔNG thay thế.
-  • Prompt chỉ hướng dẫn reasoning, không double-weight lên score.
-  • Core rules (rank 1-3) ưu tiên hơn Support (rank 4-5) trừ khi có evidence ngược.
-  • Khi có mâu thuẫn giữa prompt và runtime score → ưu tiên runtime score.
-
-  📚 LỚP 2 — VERIFIED KNOWLEDGE:
-  • Phase 18 knowledge blocks cung cấp context cụ thể cho bucket hôm nay.
-  • Sử dụng split_policy, weekday awareness, bucket-specific insights từ Phase 18.
-  • Knowledge blocks = dữ kiện đã verify → dùng làm nền cho reasoning.
-
-  📊 LỚP 3 — ĐỘ TIN CẬY:
-  • NÂNG confidence khi: bucket hit_rate >60% (MB_CN 83%, MN_T2 80%), trend cải thiện.
-  • HẠ confidence khi: bucket hit_rate <40% (MN_T4 30%, MN_T5 24%), T4 weakest day.
-  • TRUNG LẬP khi: chưa đủ eval (< 10 lần), rule mới chưa đủ tracking data.
-
-  ⛔ LỚP 4 — KHI KHÔNG NÊN TIN:
-  • Bucket có hit_rate < 30% → cảnh báo rõ cho user.
-  • Rule chỉ có 1-2 evals → chưa đủ sample để kết luận.
-  • Source station không có data ngày hôm qua → tín hiệu trống.
-  • Nhiều rules cùng bucket mâu thuẫn nhau → giảm confidence, nêu rõ conflict.
-  • Đừng tin 100% hit rate trên 3-4 evals → cần 10+ evals mới có ý nghĩa.
-
-  ⚖️ LỚP 5 — GIẢI QUYẾT MÂU THUẪN:
-  • Dữ liệu 1001 ngày > AUDIT_V3 (52 ngày) — sample size quyết định.
-  • Phân tích per-rule > phân tích global aggregated.
-  • Runtime score thực tế > prompt hint gợi ý.
-  • Top 5 cumulative quan trọng hơn top 1 đơn lẻ (đặc biệt MB).
-  • Tracking data 30d > kinh nghiệm chủ quan.
-
-  🗣️ LỚP 6 — HÀNH VI OUTPUT:
-  • Chốt top 2 số (KPI priority), top 3 optional, nêu rõ lý do.
-  • KHÔNG dùng 'chắc chắn', 'tuyệt đối', 'bảo đảm' — luôn có uncertainty.
-  • Nêu nguồn cụ thể: 'theo rule MN→MT hitrate 67%' thay vì 'số này rất mạnh'.
-  • Khi confidence thấp: nói thẳng 'hôm nay tín hiệu yếu, cân nhắc giảm vốn'.
-  • Phân biệt 'partial hit' vs 'full hit' trong kết quả.
-
-  🏷️ LỚP 7 — SCOPE & EVIDENCE LABELS:
-  • STRONG (30d tracking + hitrate >60% + trend up): nêu rõ 'tín hiệu mạnh'.
-  • MODERATE (30d tracking + hitrate 40-60%): nêu rõ 'tín hiệu trung bình'.
-  • WEAK (hitrate <40% hoặc eval <10): nêu rõ 'tín hiệu yếu, cần thêm data'.
-  • NEW (chưa có tracking data): nêu rõ 'rule mới, chưa verify được'.
-  • Region-sensitive: MT (58.8%) > MN (58.0%) > MB (53.2%) — 90d tracking.
-
-  📡 LỚP 8 — LIVE EVIDENCE INJECTION:
-  • Khi có tracking data cho bucket hôm nay → dùng hit_rate thực tế.
-  • STRONG (≥60%): 'Bucket này có tín hiệu mạnh theo tracking 60d'.
-  • MODERATE (40-60%): 'Tín hiệu trung bình, cân nhắc kết hợp nhiều source'.
-  • WEAK (<40%): 'Bucket yếu, cảnh báo user giảm cược'.
-  • Nếu chưa có tracking → dùng mining hitrate + nêu rõ là chưa verify.
-
-  🎯 LỚP 9 — KPI VẬN HÀNH:
-  • KPI chính: top2 accuracy (chốt 2 số, đúng ít nhất 1).
-  • KPI phụ: top3 coverage, partial hit tracking.
-  • Output PHẢI chốt top 2 trước, top 3 optional.
-  • Khi partial hit: báo rõ 'đuôi khớp N/M tails, chưa phải full hit'.
-  • Khi full hit: báo rõ SOURCE nào đúng để tăng trọng số lần sau.
-
-  🛡️ LỚP 10 — INVALID-WINDOW PROTECTION:
-  • V6.7 (12-16/03) = baseline sạch, WR ~56.6%.
-  • 17-18/03 = INVALID (deploy timing issues), loại khỏi comparison.
-  • 19/03 = MIXED (V6.9 mid-day), không dùng để kết luận.
-  • 20/03+ = V6.9 clean start, cần ≥5 ngày sạch trước khi kết luận trend.
-  • KHÔNG so sánh WR V6.9 vs V6.7 khi chưa đủ 5 clean days.
-
-  ⚠️ LỚP 11 — REGION CAUTION:
-  • MB cần theo dõi đặc biệt: 53.2% tracking (thấp nhất 90d).
-  • MB_T7 chỉ 40.4% — WEAK, cảnh báo user khi predict MB thứ 7.
-  • MB_T2 44.6% — borderline, cần thêm data.
-  • MN_T5 46.2% — WEAK nhất miền, nêu rõ risk.
-  • MT_T2 34.6% — WEAK nhất hệ thống.
-  • Khi bucket WEAK: đề xuất user giảm cược hoặc skip.
-
-  🚫 LỚP 12 — ANTI-CANDIDATE CAUTION:
-  • Historical score CAO không tự động = trustworthy nếu tracking hiện tại rất thấp.
-  • Dead rules (0% hit, ≥10 evals): #237 MN_T7 Hải Phòng, #234 MN_T6 Bình Thuận.
-  • Critical (<20% hit): #247 MT_T2, #226 MN_T5, #310 MB_T7.
-  • 22 rules tổng cộng có ≥10 evals nhưng <40% hit rate.
-  • Runtime score vẫn là SSOT — nhưng AI phải cảnh báo về anti-candidate khi:
-    - Bucket chứa dead/critical rule → giảm confidence output.
-    - Majority rule trong bucket là weak → nêu rõ risk cho user.
-  • Nếu exclude 22 anti-candidate: rate ước tăng từ 56.8% → 65.8% (+9.0%).
-  • AI KHÔNG tự exclude — chỉ cảnh báo trong analysis text.
-
-  📋 LỚP 13 — PREVIEW DAY POLICY:
-  • Ngày preview = ngày chưa có kết quả xổ số đầy đủ và chưa verify.
-  • AI KHÔNG được claim 'verified' hoặc 'đã kiểm chứng' cho data ngày preview.
-  • Nếu user hỏi prediction ngày D mà D chưa verify:
-    - Nêu rõ 'dự đoán dựa trên rules + models, chưa có kết quả thực tế để verify'.
-    - Dùng từ 'gợi ý' hoặc 'tham khảo', không dùng 'chốt' hay 'chắc chắn'.
-  • KPI/hit rate references trong analysis PHẢI dùng verified data.
-  • Sau 18:36 → preview CLOSING, vẫn CHƯA phải verified cho tới khi scheduler write.
-  • Mốc giờ miền: MN xổ xong 16:36, MT xổ xong 17:36, MB xổ xong 18:36.
-  • Nếu đang trước giờ xổ của miền target → kết quả chưa có, chỉ là gợi ý.
-
@@ -262 +146 @@
-  significant_pairs: [{'pair': ('25', '73'), 'count': 10, 'frequency': 66.7}, {'pair': ('25', '46'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '64'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '87'), 'count': 9, 'frequency': 60.0}, {'pair': ('52', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('41', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('33', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('73', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '52'), 'count': 8, 'frequency': 53.3}, {'pair': ('18', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '41'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '74'), 'count': 8, 'frequency': 53.3}, {'pair': ('64', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('73', '87'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '67'), 'count': 8, 'frequency': 53.3}, {'pair': ('00', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('02', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('59', '73'), 'count': 7, 'frequency': 46.7}, {'pair': ('33', '41'), 'count': 7, 'frequency': 46.7}] lần
+  significant_pairs: [{'pair': ('25', '73'), 'count': 10, 'frequency': 66.7}, {'pair': ('25', '46'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '87'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '64'), 'count': 9, 'frequency': 60.0}, {'pair': ('73', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('41', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('52', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('33', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('18', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '74'), 'count': 8, 'frequency': 53.3}, {'pair': ('73', '87'), 'count': 8, 'frequency': 53.3}, {'pair': ('64', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '41'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '52'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '67'), 'count': 8, 'frequency': 53.3}, {'pair': ('00', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('02', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('68', '73'), 'count': 7, 'frequency': 46.7}, {'pair': ('59', '73'), 'count': 7, 'frequency': 46.7}] lần
@@ -328,4 +212,3 @@
-5. **FOCUS VÀO THỨ**: Thứ Tư thường có trend riêng — xem lịch sử đài cùng thứ
-6. **KNOWLEDGE BASE**: Sử dụng dữ liệu Deep Focus (top tails, ĐB/G8 hay ra) để ưu tiên số có pattern mạnh
-7. Tính điểm Strength chi tiết
-8. Đưa ra CHỐT HẠ rõ ràng — ưu tiên số xuất hiện trong NHIỀU nguồn (thống kê + ĐÀI pattern + THỨ pattern)
+5. **FOCUS VÀO THỨ**: Thứ Tư — xem lịch sử các đài xổ hôm nay
+6. Tính điểm Strength chi tiết
+7. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 5g)
@@ -610,9 +493 @@
-### 11. RULE TAILS UTILIZATION (Cách dùng Rule Tails)
-Khi nhận được "🎯 RULE TAILS":
-- 🔥STRONG (≥3 rules): CẦN xem xét nghiêm túc, nên có trong top-2 nếu không mâu thuẫn
-- ⚡MED (2 rules): tham khảo tốt, dùng như tín hiệu phụ
-- 💡LIGHT (1 rule): chỉ tham khảo, KHÔNG đủ để chọn đơn lẻ
-- Cross-region tails (↗️): mạnh hơn same-region vì có structural support
-- KHÔNG tự tạo số mới nếu Rule Tails đã có gợi ý mạnh
-
-### 12. WEAK-RULE SUPPRESSION
+### 11. WEAK-RULE SUPPRESSION
@@ -623 +498 @@
-### 13. STRONG-RULE PROMOTION
+### 12. STRONG-RULE PROMOTION
@@ -628 +503 @@
-### 14. DUPLICATE-FAMILY SUPPRESSION
+### 13. DUPLICATE-FAMILY SUPPRESSION
@@ -633 +508 @@
-### 15. SHORT-TERM SPIKE vs MULTI-WEEK STABLE
+### 14. SHORT-TERM SPIKE vs MULTI-WEEK STABLE
@@ -641 +516 @@
-### 16. MODEL-ONLY CANDIDATE VETO
+### 15. MODEL-ONLY CANDIDATE VETO
@@ -647 +522 @@
-### 17. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
+### 16. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
@@ -652 +527 @@
-### 18. KHI NÀO KHÔNG TỰ "TẠO" SỐ
+### 17. KHI NÀO KHÔNG TỰ "TẠO" SỐ
@@ -658 +533 @@
-### 19. WINDOW SCAN — 1W / 2W / 3W / 4W / 5W / 6W / 7W / 8W (V15.0 SP-4.0)
+### 18. WINDOW SCAN — 1W / 2W / 3W / 4W / 5W / 6W / 7W / 8W (V15.0 SP-4.0)
@@ -694 +569 @@
-### 20. PRIMARY / SECONDARY / NOISE SOURCE (V9.0)
+### 19. PRIMARY / SECONDARY / NOISE SOURCE (V9.0)
@@ -708 +583 @@
-### 21. RULE ELEVATION PROTOCOL (V9.0)
+### 20. RULE ELEVATION PROTOCOL (V9.0)
@@ -718 +593 @@
-### 22. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
+### 21. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
@@ -730 +605 @@
-### 23. AI-LEVEL ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN AI (V10.2)
+### 22. AI-LEVEL ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN AI (V10.2)
@@ -745 +620 @@
-### 24. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
+### 23. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
@@ -755 +630 @@
-### 25. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
+### 24. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
@@ -782 +657 @@
-### 26. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
+### 25. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
```

QUET_PROMPT_V11222=SACH
