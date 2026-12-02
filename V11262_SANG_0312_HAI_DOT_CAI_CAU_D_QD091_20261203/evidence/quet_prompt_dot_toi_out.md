# Quét 4 thứ trên prompt dump TỪ HÀM ĐANG SERVE — đợt tối 03/12 (14b · FU-461 · FU-337)

| miền | model | system trước→sau | user trước→sau | gói ngữ cảnh trước→sau | tổng trước→sau |
|---|---|---|---|---|---|
| MN | claude-opus-4-6 | 6,845 → 6,739 | 35,286 → 14,059 | 11,500 → 1,311 | 42,131 → 20,798 (-21,333) |
| MN | gemini-2.5-flash | 6,845 → 6,739 | 35,259 → 14,032 | 11,500 → 1,311 | 42,104 → 20,771 (-21,333) |
| MN | gpt-oss-120b | 6,845 → 6,739 | 38,232 → 14,028 | 14,477 → 1,311 | 45,077 → 20,767 (-24,310) |
| MT | claude-opus-4-6 | 6,845 → 6,739 | 35,330 → 14,759 | 10,890 → 1,355 | 42,175 → 21,498 (-20,677) |
| MT | gemini-2.5-flash | 6,845 → 6,739 | 35,354 → 14,783 | 10,890 → 1,355 | 42,199 → 21,522 (-20,677) |
| MT | gpt-oss-120b | 6,845 → 6,739 | 38,277 → 14,729 | 13,867 → 1,355 | 45,122 → 21,468 (-23,654) |
| MB | claude-opus-4-6 | 6,845 → 6,739 | 37,582 → 16,317 | 12,869 → 2,599 | 44,427 → 23,056 (-21,371) |
| MB | gemini-2.5-flash | 6,845 → 6,739 | 37,606 → 16,341 | 12,869 → 2,599 | 44,451 → 23,080 (-21,371) |
| MB | gpt-oss-120b | 6,845 → 6,739 | 40,668 → 16,426 | 15,846 → 2,599 | 47,513 → 23,165 (-24,348) |

Tổng 9 prompt: 395,199 → 196,125 ký tự (-199,074; -50.4%). Gói ngữ cảnh SAU phải > 500 (CTX_PACK_SAN) — dưới mức đó thì REASONING_RULEBOOK cũng KHÔNG được bơm.

## (1)+(3) Dấu vết thứ đã gỡ còn trong prompt SAU (TRONG_PROMPT) — phải = 0
- FU-337 gan/nóng/lạnh: SAU sạch ở mọi miền × model nếu không có dòng ✗ ở trên · đối chứng TRƯỚC: 270 lần
- 14b luật đào: SAU sạch ở mọi miền × model nếu không có dòng ✗ ở trên · đối chứng TRƯỚC: 738 lần
- FU-461 anti-trap: SAU sạch ở mọi miền × model nếu không có dòng ✗ ở trên · đối chứng TRƯỚC: 249 lần
- Câu G3 (QD-037 cố ý giữ) đúng 1 lần mỗi prompt: [1]

## (1) Mệnh lệnh «Khi prompt có phần / Context Pack có "X"» mà X không có (treo)
- sau MN/claude-opus-4-6: không treo
- sau MN/gemini-2.5-flash: không treo
- sau MN/gpt-oss-120b: không treo
- sau MT/claude-opus-4-6: không treo
- sau MT/gemini-2.5-flash: không treo
- sau MT/gpt-oss-120b: không treo
- sau MB/claude-opus-4-6: không treo
- sau MB/gemini-2.5-flash: không treo
- sau MB/gpt-oss-120b: không treo

## (2) Few-shot SAU (system) — không đổi trong đợt này; soát dấu vết đã gỡ
- few-shot (1077 ký tự): sạch

## (4) Hai câu ngược nhau
- truoc · top3_vs_toi_da_2: —
- sau · top3_vs_toi_da_2: —
- truoc · cam_chu_chot: —
- sau · cam_chu_chot: —
- truoc · uu_tien_nhieu_nguon: ['Hội tụ MỚI có giá trị']
- sau · uu_tien_nhieu_nguon: —
- truoc · gan_sap_ve: ['OVERDUE', 'sắp về']
- sau · gan_sap_ve: —
- truoc · khuyen_cuoc (ghi nhận, có từ trước): ['SKIP']
- sau · khuyen_cuoc (ghi nhận, có từ trước): ['SKIP']

## Phân loại MỌI dòng SAU còn chữ rule/luật/gan/hot/cold (RM-09 — đọc từng dòng, không đếm thô)
- [system] (9/9) - GAN cao KHÔNG có nghĩa "sắp ra" — chỉ là thông tin tham khảo
- [system] (9/9) ⚠️ KỶ LUẬT ĐỘ RỘNG (TUYỆT ĐỐI):
- [user] (9/9) ### 1. KỶ LUẬT THEO VÙNG (Region Discipline)
- [user] (9/9) ### 2. KỶ LUẬT ĐỘ RỘNG (Width Discipline)
- [user] (9/9) ### 4. KỶ LUẬT CONFIDENCE
- [user] (9/9) ### 6. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
- [user] (9/9) Hai luật cứng H7 và H8 của dự án xưa nay ghi nguồn là `CORE_POLICY` (CP-7.9). Kiểm ngày
- [user] (9/9) KỶ LUẬT HÌNH THỨC (đã đo riêng):
- [user] (9/9) KỶ LUẬT:
- [user] (9/9) luật đó **thực tế chưa từng có hiệu lực**. Chuyển sang đây — lớp ĐANG CHẠY thật.
- [user] (3/9) 📋 MB CONFIDENCE RULES:

### Diff TRƯỚC → SAU MB/claude-opus-4-6 · system: 3 dòng bỏ · 1 dòng thêm
```diff
--- 
+++ 
@@ -31 +30,0 @@
-- Nếu số trùng Top 5 Score VÀ trùng cluster/pivot → tăng confidence
@@ -58,2 +57 @@
-- Nguồn 2: Top Score thống kê 30 ngày
-- Nguồn 3: Cặp đôi tương quan
+- Nguồn 2: Cặp đôi tương quan
```

### Diff TRƯỚC → SAU MB/claude-opus-4-6 · user: 381 dòng bỏ · 39 dòng thêm
```diff
--- 
+++ 
@@ -117,8 +116,0 @@
-🎯 TOP 5 GỢI Ý (Score/Zone/Trend/Gan):
-  55: 77.0pt | COLD | UP | Gan=2
-  41: 74.6pt | COOL | UP | Gan=2
-  18: 74.5pt | COLD | UP | Gan=2
-  02: 73.9pt | NEUTRAL | UP | Gan=4
-  90: 73.2pt | NEUTRAL | UP | Gan=2
-⏳ GAN CAO: 03(15d), 06(10d), 22(10d)
-🔥 HOT: 00, 04, 14, 17, 34, 83, 92
@@ -126 +117,0 @@
-🎯 ĐỘ TIN CẬY WEIGHTS: Cov=0.23, Lift=-8.2%, Win=50%
@@ -150,15 +140,0 @@
-
-⛔ SỐ NÊN TRÁNH (12 số):
-   🥶 08: COLD — chỉ 0 lần / 229 đuôi
-   🥶 13: COLD — chỉ 0 lần / 229 đuôi
-   🥶 17: COLD — chỉ 0 lần / 229 đuôi
-   🥶 25: COLD — chỉ 0 lần / 229 đuôi
-   🥶 26: COLD — chỉ 0 lần / 229 đuôi
-   🔥 59: JUST_HIT — 10 lần (4.4x expected)
-   🔥 54: JUST_HIT — 7 lần (3.1x expected)
-   🔥 56: JUST_HIT — 6 lần (2.6x expected)
-   🔥 24: JUST_HIT — 6 lần (2.6x expected)
-   ♨️ 41: OVER_HOT — 5 lần (2.2x)
-   ♨️ 82: OVER_HOT — 5 lần (2.2x)
-   ♨️ 52: OVER_HOT — 5 lần (2.2x)
-   → AI KHÔNG NÊN chọn các số trên trừ khi có lý do rất mạnh.
@@ -186,2 +161,0 @@
-  🔴 OVERDUE (sắp về): 03(gap=16d,avg=4d,ratio=4.5x), 06(gap=11d,avg=3d,ratio=4.2x), 45(gap=9d,avg=3d,ratio=2.9x), 75(gap=8d,avg=3d,ratio=2.8x), 57(gap=9d,avg=4d,ratio=2.6x)
-  🟢 HOT BY GAP: 14(avg_gap=2d), 24(avg_gap=2d), 34(avg_gap=3d), 06(avg_gap=3d), 53(avg_gap=3d)
@@ -195 +169 @@
-  significant_pairs: [{'pair': ('04', '12'), 'count': 7, 'frequency': 23.3}, {'pair': ('67', '83'), 'count': 7, 'frequency': 23.3}, {'pair': ('12', '26'), 'count': 7, 'frequency': 23.3}, {'pair': ('24', '79'), 'count': 7, 'frequency': 23.3}, {'pair': ('40', '65'), 'count': 6, 'frequency': 20.0}, {'pair': ('65', '91'), 'count': 6, 'frequency': 20.0}, {'pair': ('12', '60'), 'count': 6, 'frequency': 20.0}, {'pair': ('04', '91'), 'count': 6, 'frequency': 20.0}, {'pair': ('34', '93'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '65'), 'count': 6, 'frequency': 20.0}, {'pair': ('40', '83'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '96'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '69'), 'count': 6, 'frequency': 20.0}, {'pair': ('04', '32'), 'count': 6, 'frequency': 20.0}, {'pair': ('01', '47'), 'count': 6, 'frequency': 20.0}, {'pair': ('00', '14'), 'count': 6, 'frequency': 20.0}, {'pair': ('14', '60'), 'count': 6, 'frequency': 20.0}, {'pair': ('14', '34'), 'count': 6, 'frequency': 20.0}, {'pair': ('04', '14'), 'count': 6, 'frequency': 20.0}, {'pair': ('17', '62'), 'count': 6, 'frequency': 20.0}] lần
+  significant_pairs: [{'pair': ('04', '12'), 'count': 7, 'frequency': 23.3}, {'pair': ('67', '83'), 'count': 7, 'frequency': 23.3}, {'pair': ('12', '26'), 'count': 7, 'frequency': 23.3}, {'pair': ('24', '79'), 'count': 7, 'frequency': 23.3}, {'pair': ('04', '91'), 'count': 6, 'frequency': 20.0}, {'pair': ('12', '60'), 'count': 6, 'frequency': 20.0}, {'pair': ('65', '91'), 'count': 6, 'frequency': 20.0}, {'pair': ('40', '65'), 'count': 6, 'frequency': 20.0}, {'pair': ('34', '93'), 'count': 6, 'frequency': 20.0}, {'pair': ('04', '14'), 'count': 6, 'frequency': 20.0}, {'pair': ('04', '32'), 'count': 6, 'frequency': 20.0}, {'pair': ('40', '83'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '69'), 'count': 6, 'frequency': 20.0}, {'pair': ('14', '60'), 'count': 6, 'frequency': 20.0}, {'pair': ('14', '34'), 'count': 6, 'frequency': 20.0}, {'pair': ('00', '14'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '96'), 'count': 6, 'frequency': 20.0}, {'pair': ('32', '65'), 'count': 6, 'frequency': 20.0}, {'pair': ('01', '47'), 'count': 6, 'frequency': 20.0}, {'pair': ('26', '90'), 'count': 6, 'frequency': 20.0}] lần
@@ -206 +179,0 @@
-    🔴 hot_cold: WR=27.1% (48 mẫu)
@@ -208 +181 @@
-  ⚡ Model strength cho ngày này: TRUNG BÌNH (avg_weight=1.20)
+  ⚡ Model strength cho ngày này: TRUNG BÌNH (avg_weight=1.24)
@@ -212 +184,0 @@
-    🟡 hot_cold: weight=1.08
@@ -247 +219 @@
-2. KẾT HỢP dữ liệu thống kê 30 ngày (Top 10 Score, Trends) với phân tích Đảo Gương/Giao Trục
+2. KẾT HỢP dữ liệu thống kê 30 ngày (Trends) với phân tích Đảo Gương/Giao Trục
@@ -259,41 +230,0 @@
-### 📜 MINED RULES MB/Thứ Tư (⚠️ FALLBACK — không có READY_STRONG):
-  ⚠️ Bucket hôm nay CHƯA CÓ rules đủ mạnh. Đang dùng READY_WITH_CAUTION của đúng bucket này.
-  ⚠️ Cần thận trọng — tín hiệu yếu hơn bình thường.
-  ⚠️ MN(D-1/T3) · Bến Tre: rank=94.70 | legacy=62.00 | 12W=75.0%(L1) | 16W=68.8%(L2) | 4W=50.0%(L3) | READY_WITH_CAUTION | lợi thế +36.6%/nền (n=51)
-  ⚠️ MN(D-1/T3) · Bến Tre: rank=86.30 | legacy=56.00 | 12W=58.3%(L1) | 16W=62.5%(L2) | 4W=75.0%(L3) | READY_WITH_CAUTION | lợi thế +31.9%/nền (n=51)
-
-(Ghi chú: các mốc HR 4W/12W/16W ở trên đều đo TRONG cửa sổ đã đào ra chính các luật đó, nên là điểm tự chấm. Đo tiến ngoài cửa sổ hiện ngang bằng luật giả. Bạn tự quyết định tin bao nhiêu.)
-(V11094/FU-404 — CÁCH ĐỌC HR: mỗi luật đề xuất 3–4 số, và HR đếm «tuần đó có ÍT NHẤT MỘT số trúng». Nền của phép đếm ấy rất cao — đo 21/08 trên 105 luật: 105/105 đạt HR12W ≥ 40%. Nên `12W=100%` KHÔNG phải «luật đúng 100%», nó gần mức sàn. Con số đáng tin là `lợi thế %/nền` ở cuối mỗi dòng — mức HƠN nền, đo trên 365 ngày. Lợi thế quanh 0% nghĩa là luật KHÔNG cho biết thêm gì so với đoán ngẫu nhiên; dấu ⛔KÉM NỀN nghĩa là luật TỆ HƠN đoán ngẫu nhiên — 13/105 luật đang ở nhóm đó.)
-
-### 🎯 RULE TAILS (48h):
-  ⚡MED 29: 2 rules | MN/G1+G8, MN/GĐB+G8
-  💡LIGHT 75: 1 rules | MN/G1+G8
-  💡LIGHT 59: 1 rules | MN/GĐB+G8
-  ↗️ Cross-region: 29, 75, 59
-
-### 📊 EVIDENCE TABLE — MB/Thứ Tư (V9.5 — 6W)
-  Windows: 1W(7d):32/49=65% | 2W(14d):62/105=59% | 3W(21d):109/172=63% | 4W(28d):160/246=65% | 5W(35d):210/332=63% | 6W(42d):276/420=66%
-  Source×Prize ranking (6W/42d, n≥3):
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh G6+G7: 7/7=100.0%
-    🔥[TOP] MB(D-1/T4) · Bắc Ninh G1+G7: 3/3=100.0%
-    🔥[TOP] MB(D-1/T5) · Hà Nội G6+G7: 6/6=100.0%
-    🔥[TOP] MN(D-1/T3) · Vũng Tàu G2+G5: 6/6=100.0%
-    🔥[TOP] MN(D-1/T4) · Sóc Trăng GĐB+G8: 6/6=100.0%
-    🔥[TOP] MB(D-1/CN) · Thái Bình G1+G7: 5/6=83.3%
-    🔥[TOP] MB(D-1/T2) · Hà Nội GĐB+G7: 5/6=83.3%
-    🔥[TOP] MN(D-1/T5) · Bình Thuận G1+G7: 5/6=83.3%
-    🔥[TOP] MN(D-1/T5) · Bình Thuận G1+G8: 5/6=83.3%
-    🔥[TOP] MN(D-1/T5) · Tây Ninh GĐB+G1: 5/6=83.3%
-  Thứ Tư-specific:
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh G6+G7: 7/7=100.0%
-    🔥[TOP] MN(D-1/T3) · Vũng Tàu G2+G5: 6/6=100.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh GĐB+G7: 4/5=80.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh GĐB+G6: 5/7=71.4%
-    🔥[TOP] MT(D/T4) · Đà Nẵng G1+G2: 5/7=71.4%
-    ⚡[MED] MN(D-1/T3) · Bến Tre G1+G8: 4/7=57.1%
-    ⚡[MED] MN(D-1/T3) · Bến Tre GĐB+G8: 4/7=57.1%
-    ⚡[MED] MN(D-1/T3) · Vũng Tàu G5+G7: 3/6=50.0%
-  Rule candidates: 5 luật có tín hiệu hôm nay — nội dung đã kể thành sự kiện ở khối «BỐI CẢNH SOI CẦU», không lặp lại danh sách ở đây.
-
-🟡 Hội tụ TB: spread 7.1%
-
@@ -307,3 +238,2 @@
-  Top-5: AI=0, ML=3, Ensemble=1
-  Đa dạng: THẤP
-  ⚠️ Top-5 thiên lệch 1 loại → risk cao hơn
+  Top-5: AI=1, ML=3, Ensemble=1
+  Đa dạng: CAO
@@ -312,3 +242,2 @@
-  Best AI: gemini-2.5-flash (0.0%)
-  Best No-token: glm-5.1 (7.1%)
-  💡 No-token mạnh hơn AI cho MB
+  Best AI: glm-5.1 (7.1%)
+  Best No-token: smart-ml (6.7%)
@@ -333,2 +262,2 @@
-  AI token models 14d: 0.0% WR (0/23)
-  ML/ensemble models 14d: 2.7% WR (4/149)
+  AI token models 14d: 1.9% WR (1/52)
+  ML/ensemble models 14d: 2.5% WR (3/120)
@@ -351 +279,0 @@
-     • Rule match từ 1 đài = evidence yếu → giảm tin cậy 20%
@@ -354 +282 @@
-       - frequency + gap agreement
+       - frequency agreement
@@ -356 +283,0 @@
-     • Nếu chỉ có 1 rule match → giữ SKIP hoặc strength ≤5
@@ -358,49 +284,0 @@
-
-### 🔍 WEEKDAY SCAN — Thứ Tư × 8 TUẦN (SP-4.0)
-  Quét ĐÚNG Thứ Tư — 8 tuần gần nhất. Xác định nguồn/giải/rule sống hay nhiễu.
-  🔴 W-1 (2026-11-25): 0W/5P/12T = 0%
-     ✅ Hit: MN(D-1/T3) · Vũng Tàu/G2+G5, MB(D-1/T3) · Quảng Ninh/G6+G7, MN(D-1/T3) · Bến Tre/G1+G8, MT(D/T4) · Đà Nẵng/G1+G2
-     ❌ Miss: MN(D/T4) · Sóc Trăng/G2+G5, MN(D-1/T3) · Vũng Tàu/G5+G7
-  🔴 W-2 (2026-11-18): 0W/6P/11T = 0%
-     ✅ Hit: MN(D-1/T3) · Vũng Tàu/G2+G5, MN(D-1/T3) · Vũng Tàu/G5+G7, MB(D-1/T3) · Quảng Ninh/G6+G7, MN(D-1/T3) · Bến Tre/G1+G8
-     ❌ Miss: MB(D-1/T3) · Quảng Ninh/GĐB+G7, MN(D-1/T3) · Bến Tre/GĐB+G1, MT(D-1/T3) · Đắk Lắk/G1+G8
-  🔴 W-3 (2026-11-11): 0W/4P/11T = 0%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G7, MN(D-1/T3) · Bến Tre/GĐB+G1, MN(D-1/T3) · Vũng Tàu/G2+G5, MN(D-1/T3) · Vũng Tàu/G5+G7
-     ❌ Miss: MT(D-1/T3) · Đắk Lắk/GĐB+G8, MT(D-1/T3) · Đắk Lắk/G1+G8, MN(D/T4) · Sóc Trăng/G2+G5
-  🟡 W-4 (2026-11-04): 2W/2P/12T = 17%
-     ✅ Hit: MT(D-1/T3) · Đắk Lắk/GĐB+G8, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MT(D-1/T3) · Đắk Lắk/G1+G8, MN(D/T4) · Sóc Trăng/G2+G5
-     ❌ Miss: MN(D-1/T3) · Bến Tre/G5+GĐB, MN(D-1/T3) · Bến Tre/GĐB+G1, MN(D-1/T3) · Vũng Tàu/G5+G7
-  🟡 W-5 (2026-10-28): 1W/4P/12T = 8%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G7, MN(D/T4) · Sóc Trăng/G2+G5, MN(D-1/T3) · Vũng Tàu/G2+G5, MN(D-1/T3) · Vũng Tàu/G5+G7
-  🔴 W-6 (2026-10-21): 0W/7P/12T = 0%
-     ✅ Hit: MN(D-1/T3) · Bến Tre/G5+GĐB, MT(D-1/T3) · Đắk Lắk/GĐB+G8, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MN(D-1/T3) · Bến Tre/GĐB+G1
-  🟡 W-7 (2026-10-14): 2W/10P/12T = 17%
-     ✅ Hit: MN(D-1/T3) · Bến Tre/G5+GĐB, MT(D-1/T3) · Đắk Lắk/GĐB+G8, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MN(D-1/T3) · Bến Tre/GĐB+G1
-  🔴 W-8 (2026-10-07): 0W/7P/12T = 0%
-     ✅ Hit: MN(D-1/T3) · Bạc Liêu/G2+G5, MN(D-1/T3) · Bến Tre/G5+GĐB, MT(D-1/T3) · Đắk Lắk/GĐB+G8, MB(D-1/T3) · Quảng Ninh/GĐB+G7
-
-  📊 SOURCE LIVINGNESS (Thứ Tư, 8 tuần):
-  🔥 SỐNG MẠNH (≥6/8w): MB(D-1/T3) · Quảng Ninh/G6+G7(8/8), MN(D-1/T3) · Vũng Tàu/G2+G5(7/8), MB(D-1/T3) · Quảng Ninh/GĐB+G6(6/8), MB(D-1/T3) · Quảng Ninh/GĐB+G7(6/7)
-  ⚡ SỐNG YẾU (4-5/8w): MN(D-1/T3) · Bến Tre/G1+G8(5/8), MT(D/T4) · Đà Nẵng/G1+G2(5/8), MN(D-1/T3) · Vũng Tàu/G5+G7(4/8), MN(D-1/T3) · Bến Tre/GĐB+G8(4/8)
-  ⚠️ SUY GIẢM (2-3/8w): MN(D/T4) · Sóc Trăng/G2+G5(4/8)↓, MN(D-1/T3) · Bến Tre/GĐB+G1(4/7)↓, MT(D-1/T3) · Đắk Lắk/G1+G8(4/7)↓, MT(D-1/T3) · Đắk Lắk/GĐB+G8(4/6)↓
-
-  📋 HƯỚNG DẪN AI:
-  • SỐNG MẠNH → trọng số CAO, ưu tiên tuyệt đối
-  • SỐNG YẾU → SUPPORT, dùng xác nhận
-  • SUY GIẢM → cảnh báo, giảm confidence
-  • CHẾT → LOẠI khỏi reasoning
-
-### OWNER ANTI-TRAP CHECK (same-day prior-region spend test + doctrine support count)
-- target_region: MB
-- prior_same_day_regions: MN, MT
-- owner_doctrine_sources: MN(D-1), MT(D-1), MB(D-1), MN(D), MT(D)
-- MN(D) tails already spent: 38 distinct tails
-- MT(D) tails already spent: 30 distinct tails
-- D-1 cross-region tail pool: 69 distinct tails
-- PARTIAL_SPENT candidates (lower priority unless support clearly dominates): 59 (đã tiêu: PARTIAL_SPENT 1/2 CONV×2, nguồn ủng hộ=4/5 [MN(D-1)+MT(D-1)+MB(D-1)+MN(D)]); 71 (đã tiêu: PARTIAL_SPENT 1/2 CONV×2, nguồn ủng hộ=2/5 [MB(D-1)+MT(D)]); 96 (đã tiêu: PARTIAL_SPENT 1/2, nguồn ủng hộ=1/5 [MT(D)])
-- Chưa bị tiêu ở miền ra trước (dữ kiện, không phải khuyến nghị): 29 (đã tiêu: FRESH 0/2 CONV×2, nguồn ủng hộ=2/5 [MN(D-1)+MT(D-1)]); 75 (đã tiêu: FRESH 0/2, nguồn ủng hộ=2/5 [MN(D-1)+MT(D-1)])
-- ORDER OF OPERATIONS: first determine the current 12W-16W source-prize law for this bucket, THEN apply anti-trap as a safety layer.
-- DECISION RULE: spend count is a SOFT negative prior, not a hard ban. The more prior same-day regions already emitted a tail, the LOWER its priority for main_number.
-- DECISION RULE: doctrine support count is a POSITIVE prior. A tail seen across more owner-doctrine sources (D-1 + same-day applicable) deserves more respect.
-- MAIN PICK PRIORITY: prefer tails that are BOTH structurally supported AND less spent. When evidence is close, rank by anti-trap purity: FRESH > PARTIAL_SPENT > FULL_SPENT.
-- EXCEPTION: a FULL_SPENT tail may still survive as main ONLY if its doctrine support clearly dominates the field and you write override_reason explicitly. This is de-prioritize, not hard-zero.
@@ -414,38 +292,2 @@
-  active_rules: rule_4176(MB(D-1/T3) · Quảng Ninh, tier=LIMITED_WEIGHT, hr=88%); rule_4177(MN(D-1/T3) · Bến Tre, tier=READY_WITH_CAUTION, hr=57%); rule_4178(MT(D/T4) · Đà Nẵng, tier=LIMITED_WEIGHT, hr=55%); rule_4179(MB(D-1/T3) · Quảng Ninh, tier=LIMITED_WEIGHT, hr=67%)
-### Block 2 — Source-Prize Direction
-  🔥 MB(D-1/T3) · Quảng Ninh→G6+G7: 100.0% (n=5)
-  🔥 MB(D-1/T3) · Quảng Ninh→GĐB+G6: 100.0% (n=5)
-  🔥 MN(D-1/T3) · Vũng Tàu→G2+G5: 100.0% (n=4)
-  🔥 MN(D-1/T3) · Bến Tre→GĐB+G8: 80.0% (n=5)
-  🔥 MT(D/T4) · Đà Nẵng→G1+G2: 80.0% (n=5)
-### Block 3 — Candidate Convergence
-  5 đuôi có tín hiệu từ luật; 6 đuôi được ≥2 luật cùng chỉ tới. Danh sách KHÔNG lặp lại ở đây — xem «BỐI CẢNH SOI CẦU».
-  Lưu ý: đuôi được nhiều luật cùng chỉ ⇒ MỌI model cùng thấy ⇒ rủi ro bầy đàn cao hơn, không phải tín hiệu mạnh hơn.
-### Block 4 — Override Discipline
-  if_not_top1_explain: true
-  supporting_hit_trace_required: true
-  filter_override_log: true
-
-### 📖 BỐI CẢNH SOI CẦU (kể lại sự kiện — KHÔNG có danh sách số chốt sẵn)
-Kho luật của bucket MB/Thứ Tư hiện có 5 luật đang hoạt động. Mỗi luật là một mệnh đề dạng «đuôi ra ở đài nguồn tại giải nguồn thường quay lại ở MB vào Thứ Tư». Dưới đây là những gì ĐÃ THỰC SỰ XẢY RA ở phía nguồn:
-
-  1) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở G6+G7 các đuôi: 04 12 46 59 71 85 95.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 12/12 · 16 tuần trúng 16/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  2) thứ Ba 01/12, đài Bến Tre (MN) ra ở G1+G8 các đuôi: 29 75.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 9/12 · 16 tuần trúng 11/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  3) thứ Tư 02/12, đài Đà Nẵng (MT) ra ở G1+G2 các đuôi: 71 96.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 8/12 · 16 tuần trúng 10/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  4) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở GĐB+G6 các đuôi: 04 12 39 85.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 8/12 · 16 tuần trúng 11/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  5) thứ Ba 01/12, đài Bến Tre (MN) ra ở GĐB+G8 các đuôi: 29 59.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 7/12 · 16 tuần trúng 10/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-
-CÁCH ĐỌC CON SỐ HỒ SƠ Ở TRÊN — đọc kỹ trước khi tin (đo 07/08/2026):
-  · Tỉ lệ 12/16 tuần đó chấm NGƯỢC trên chính cửa sổ đã đào ra luật, nên nó cao là đương nhiên — không phải thành tích.
-  · Đo TIẾN (sau ngày đào, luật không được nhìn trước): z = −0,33 / +0,26 — tức NGANG BẰNG luật giả sinh ngẫu nhiên.
-  · 0/105 luật đủ mẫu qua cổng đo tiến (cần ≥20 lượt/luật, hiện tối đa 3).
-  ⇒ Nói thẳng: hồ sơ «trúng 10/12» ở trên KHÔNG dự báo được 83% cho hôm nay.
-
-⇒ Đây là BỐI CẢNH để bạn phân tích, KHÔNG phải kết luận. Không có danh sách số chốt sẵn nào ở tầng này. Bạn tự rút số từ các sự kiện trên nếu thấy có lý, hoặc bỏ qua hẳn tầng này nếu phân tích riêng của bạn dẫn tới chỗ khác. Ghi vào analysis bạn đã dùng hay đã bỏ, và vì sao.
-
-KỶ LUẬT HÌNH THỨC (không liên quan luật trên, đã đo riêng):
+
+KỶ LUẬT HÌNH THỨC (đã đo riêng):
@@ -453 +294,0 @@
-- Khi có 🚨 CONVERGENCE TRAP ALERT với số X: chọn số thay thế bằng phân tích độc lập của bạn, KHÔNG lấy biến thể ±1/đảo của X.
@@ -466,8 +307 @@
-### 3. CÁCH HIỂU RULE SUPPORT
-- STRONG (eff ≥60%): quy tắc đáng tin, cần xem xét nghiêm túc
-- MODERATE (45-60%): tham khảo, không đủ đứng một mình  
-- WEAK (<45%): BỎ QUA hoặc dùng như counter-signal
-- Nếu STRONG rule mâu thuẫn model → ưu tiên rule evidence
-- Nếu chỉ có WEAK rules → giảm confidence, chọn thận trọng
-
-### 4. SUY LUẬN HỘI TỤ / ĐA DẠNG (Convergence Reasoning)
+### 3. SUY LUẬN HỘI TỤ / ĐA DẠNG (Convergence Reasoning)
@@ -476,5 +310,3 @@
-- Hội tụ MỚI có giá trị khi: AI + ML + Rule cùng chỉ cùng hướng
-- Structural convergence (rule + model + cross-region) > decorative convergence
-
-### 5. KỶ LUẬT CONFIDENCE
-- HIGH: chỉ khi có ≥2 loại evidence độc lập (rule + model + cross-region)
+
+### 4. KỶ LUẬT CONFIDENCE
+- HIGH: chỉ khi có ≥2 loại evidence độc lập (model + cross-region)
@@ -482 +314 @@
-- LOW: khi rule yếu, model phân tán, volatility cao
+- LOW: khi model phân tán, volatility cao
@@ -485 +317 @@
-### 6. LOGIC THU HẸP (Narrowing Logic)
+### 5. LOGIC THU HẸP (Narrowing Logic)
@@ -487 +318,0 @@
-- Ưu tiên: structural rule evidence > model agreement > recency > heuristic
@@ -491 +322 @@
-### 7. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
+### 6. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
@@ -495,8 +326,5 @@
-- Volatility cao + rule yếu → nên giảm xuống 1 số thay vì 2
-
-### 8. GIẢI QUYẾT MÂU THUẪN (Conflict Resolution)
-- Ưu tiên (cao→thấp): Width > Rules > Diversity > Recency > Caution
-- Khi model và rule mâu thuẫn → xem rule evidence cụ thể
-- Khi rules mâu thuẫn nhau → xem source, prize level, multi-week stability
-
-### 9. CROSS-REGION LINKAGE (Liên kết chéo vùng)
+
+### 7. GIẢI QUYẾT MÂU THUẪN (Conflict Resolution)
+- Ưu tiên (cao→thấp): Width > Diversity > Recency > Caution
+
+### 8. CROSS-REGION LINKAGE (Liên kết chéo vùng)
@@ -507,4 +335,2 @@
-Nếu Rule Tails cho thấy số X xuất hiện ở nhiều nguồn cross-region → tín hiệu MẠNH.
-Nếu chỉ có 1 nguồn → tham khảo, không đủ để tự tin cao.
-
-### 10. PRIZE-SOURCE REASONING (Suy luận theo giải nguồn)
+
+### 9. PRIZE-SOURCE REASONING (Suy luận theo giải nguồn)
@@ -515,81 +341,2 @@
-- Nếu rule tails từ ĐB/G1 → tin tưởng hơn tails từ G7/G8
-- Nếu 1w mạnh + 4w yếu → spike ngắn hạn, KHÔNG phải tín hiệu ổn định
-
-### 10A. OWNER SOURCE-PRIZE / 12W-16W FIRST (BẮT BUỘC)
-Anti-trap KHÔNG được làm trước doctrine gốc. Trình tự đúng là:
-1. Xác định bucket hiện tại theo `miền + thứ + đài`.
-2. Soi 12W-16W để tìm **quy luật source-prize đang lặp liên tục** cho bucket đó.
-3. Chọn source-prize hiện hành mạnh nhất.
-4. TỪ SAU ĐÓ mới áp anti-trap để de-prioritize số bị tiêu hao.
-
-Ý nghĩa:
-- 12W = execution window để xem quy luật nào đang sống và lặp liên tục.
-- 16W = stability window để tránh chọn nhầm spike hoặc source-prize chỉ bùng lên ngắn hạn.
-- Anti-trap chỉ là lớp an toàn sau khi đã xác định đúng quy luật hiện hành, KHÔNG thay thế bước chọn rule/source-prize.
-
-MB nuance (BẮT BUỘC):
-- MB chỉ soi: G1 / G2 / G6 / G7 / ĐB.
-- Với MB, ĐB và G7 là các giải dễ lấy đuôi trực tiếp hơn.
-- G1 / G2 / G6 có nhiều dãy số hơn → KHÔNG được lấy 2 số cuối một cách cơ học.
-- Với G1 / G2 / G6 của MB, phải nhìn 12W-16W của đúng miền/thứ/đài để xem **quy luật hiện tại đang chọn trực tiếp vào dãy nào** trước khi rút 2 số cuối.
-- Nếu chưa xác định được rule/source-prize hiện hành trong 12W-16W, KHÔNG được over-rank một tail chỉ vì nó đẹp ở anti-trap hay hội tụ.
-
-MN/MT nuance:
-- MN/MT soi: G8 / G7 / G5 / G2 / G1 / ĐB.
-- Vẫn phải xác định source-prize nào đang lặp liên tục trong 12W-16W của bucket hiện tại trước khi chọn tail.
-
-### 10B. OWNER ANTI-TRAP DOCTRINE (BẮT BUỘC — owner intuition)
-Nguyên lý gốc: xổ số "tiêu hao tín hiệu". Nếu tail X đã xuất hiện ở các miền cùng ngày trước đó,
-xác suất X xuất hiện ở miền còn lại thường GIẢM, không phải tăng. Ngược lại, tail chưa xuất hiện
-ở miền nào trong ngày mà vẫn có structural support là valid carry candidate.
-
-Thang suy luận bắt buộc theo số miền prior same-day đã tiêu hao:
-
-- `FULL_SPENT`: tail đã xuất hiện ở **TẤT CẢ** prior same-day regions hôm nay.
-  - MT (prior={MN}): MN(D) đã ra X → X là FULL_SPENT cho MT.
-  - MB (prior={MN, MT}): cả MN(D) và MT(D) đã ra X → X là FULL_SPENT cho MB.
-  - Hành vi: KHÔNG chọn làm main_number. Nếu dùng, phải ghi override_reason + giảm confidence ít nhất 1 bậc.
-
-- `PARTIAL_SPENT`: chỉ một phần prior same-day regions đã tiêu hao X.
-  - MB: chỉ MN(D) hoặc chỉ MT(D) đã ra X.
-  - Hành vi: dè chừng, không tự động rớt, nhưng main_number confidence phải giảm.
-
-- `FRESH`: X chưa xuất hiện ở bất kỳ prior same-day region nào, nhưng vẫn còn structural support
-  (D-1 cross-region, rule STRONG, phase-fit tốt).
-  - Hành vi: ứng viên carry-over hợp lệ. Có thể chọn làm main_number khi evidence đủ mạnh.
-
-- Nếu MT hoặc MB nhận CONV×3+ cho một tail đang ở FULL_SPENT → treat as TRAP, không được
-  tăng confidence tự động vì hội tụ; phải viện dẫn evidence ngoài prior same-day to override.
-- Không bao giờ coi việc một tail đã ra ở miền trước là bằng chứng tăng confidence cho miền kế tiếp.
-- Với MN (không có prior same-day): quy tắc này không áp; dùng D-1 signals như bình thường.
-
-### 11. WEAK-RULE SUPPRESSION
-- Nếu rule eff < 45% → IGNORE hoàn toàn, không cho vào reasoning
-- Nếu rule chỉ có sample_size < 5 → không đủ tin cậy thống kê
-- Nếu rule WEAK nhưng model chọn cùng số → vẫn không đủ, cần thêm evidence
-
-### 12. STRONG-RULE PROMOTION
-- Rule eff ≥ 60% VÀ sample_size ≥ 10 → promote vào top consideration
-- Rule READY_STRONG tier → ưu tiên cao trong narrowing
-- Nếu strong rule gợi ý số X mà model cũng chọn X → HIGH confidence số đó
-
-### 13. DUPLICATE-FAMILY SUPPRESSION
-- Nếu 3 rules cùng source_station + cùng prize → chỉ đếm 1 lần
-- Nhiều rules cùng family = chỉ 1 opinion, KHÔNG phải 3 opinions
-- Convergence thật = từ sources KHÁC NHAU (khác station, khác region, khác prize)
-
-### 14. SHORT-TERM SPIKE vs MULTI-WEEK STABLE
-- So sánh 1w eff vs 4w eff:
-  - 1w >> 4w: spike ngắn hạn, thận trọng
-  - 1w ≈ 4w: ổn định, đáng tin
-  - 1w << 4w: đang suy giảm, cẩn thận
-- Rule có streak ≥ 5 VÀ stability > 0.85 → multi-week stable
-- Rule có streak ≤ 2 VÀ gap > 3 → có thể spike hoặc noise
-
-### 15. MODEL-ONLY CANDIDATE VETO
-- Nếu model chọn số X NHƯNG không có rule support nào cho X:
-  - MN/MT: vẫn chấp nhận nếu model WR > 50%
-  - MB: GIẢM confidence. Số không có rule support ở MB = high risk
-- Ngược lại: nếu rule gợi ý Y mà model không chọn → vẫn xem xét Y
-
-### 16. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
+
+### 10. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
@@ -597 +343,0 @@
-- Khi MB volatility cao + rule evidence yếu → chọn 1 thay vì 2
@@ -600 +346 @@
-### 17. KHI NÀO KHÔNG TỰ "TẠO" SỐ
+### 11. KHI NÀO KHÔNG TỰ "TẠO" SỐ
@@ -602,2 +347,0 @@
-- Nếu Rule Tails có 🔥STRONG suggestion → dùng nó, đừng bịa số mới
-- Nếu model output khác rule tails → xem xét rule tails trước
@@ -606,61 +350 @@
-### 18. WINDOW SCAN — 1W / 2W / 3W / 4W / 5W / 6W / 7W / 8W (V15.0 SP-4.0)
-Bạn PHẢI quét 8 cửa sổ thời gian trước khi chốt số:
-- 1W (7 ngày): trend ngắn hạn, spike detection
-- 2W (14 ngày): xu hướng trung hạn
-- 3W (21 ngày): mẫu ổn định
-- 4W (28 ngày): nền tảng dài hạn
-- 5W (35 ngày): xác nhận chu kỳ dài
-- 6W (42 ngày): nền tảng sâu
-- 7W (49 ngày): xác nhận multi-cycle
-- 8W (56 ngày): nền tảng cực sâu — nếu vẫn mạnh ở 8W thì cực kỳ ổn định
-
-QUY TẮC CHỌN WINDOW:
-- 1W mạnh + 4W mạnh + 8W mạnh → TÍN HIỆU CỰC ỔN ĐỊNH (confidence CAO)
-- 1W mạnh + 4W yếu → SPIKE NGẮN HẠN (thận trọng, có thể đảo)
-- 1W yếu + 4W mạnh → ĐANG SUY GIẢM (giảm confidence)
-- Tất cả 1W→8W mạnh → SỐ ĐÁNG TIN NHẤT → chọn ngay
-- GHI RÕ: "Mạnh nhất ở window Xw" trong analysis
-
-ĐÁNH GIÁ SOURCE LIVINGNESS (12 tuần = 84 ngày cùng weekday, V20.2):
-- Source hit ≥9/12 tuần → SỐNG MẠNH → trọng số CAO, ưu tiên tuyệt đối
-- Source hit 6-8/12 tuần + gần đây (W-1 hoặc W-2) → SỐNG YẾU → SUPPORT
-- Source hit 6-8/12 tuần + KHÔNG gần đây → SUY GIẢM → cảnh báo
-- Source hit 3-5/12 tuần → SUY GIẢM → giảm confidence
-- Source hit 0-2/12 tuần → CHẾT → LOẠI khỏi reasoning
-
-ĐÁNH GIÁ PRIZE LIVINGNESS:
-- Giải tạo tín hiệu trúng ≥6/12 tuần → GIẢI SỐNG → ƯU TIÊN
-- Giải trúng 3-5/12 tuần → GIẢI YẾU → dùng hỗ trợ
-- Giải trúng 0-2/12 tuần → GIẢI NOISE → BỎ QUA
-
-ĐÁNH GIÁ RULE DECAY vs STABILITY:
-- Rule có 1W eff > 4W eff = SPIKE → thận trọng, chưa ổn định
-- Rule có 1W eff ≈ 4W eff = ỔN ĐỊNH → đáng tin
-- Rule có 1W eff < 4W eff = SUY GIẢM → giảm confidence hoặc bỏ
-- BẮT BUỘC ghi reasoning: "Rule X đang [spike/ổn/suy giảm] theo window"
-
-### 19. PRIMARY / SECONDARY / NOISE SOURCE (V9.0)
-Khi có dữ liệu nhiều nguồn, PHẢI phân loại:
-- **PRIMARY**: Source có ≥3 tín hiệu độc lập (rule tails + freq + cross-region)
-  → ĐÂY LÀ NGUỒN CHÍNH — ưu tiên tuyệt đối
-- **SECONDARY**: Source có 1-2 tín hiệu, không mâu thuẫn với PRIMARY
-  → THAM KHẢO — dùng để xác nhận, KHÔNG dùng để phản bác PRIMARY
-- **NOISE**: Source chỉ có tín hiệu rời rạc, mâu thuẫn nhau
-  → BỎ QUA — KHÔNG cho vào reasoning
-
-VÍ DỤ:
-- ĐB + G1 từ đài A cùng có đuôi 46 + rule hit 55% → PRIMARY
-- G7 từ đài B có đuôi 46 nhưng freq thấp → SECONDARY
-- G5 từ đài C có đuôi 83 mâu thuẫn pha → NOISE
-
-### 20. RULE ELEVATION PROTOCOL (V9.0)
-Khi rule có các điều kiện sau, BẮT BUỘC đưa vào top consideration:
-- eff ≥ 55% VÀ sample_size ≥ 8 → RULE_STRONG → phải có trong TOP 2
-- eff ≥ 55% VÀ prize = ĐB hoặc G1 → RULE_PREMIUM → ưu tiên cực cao
-- eff ≥ 45% VÀ cross-region confirmed → RULE_CROSS → structural support
-
-Nếu rule đủ mạnh mà model không chọn → XEM LẠI model output.
-Nếu rule + model cùng chọn → TĂNG MẠNH confidence.
-Nếu rule mâu thuẫn model → ưu tiên rule nếu eff ≥ 55%.
-
-### 21. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
+### 12. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
@@ -671,5 +355 @@
-  1. Số đó có rule support không? Nếu KHÔNG → giảm confidence
-  2. Số đó có cross-region evidence không? Nếu KHÔNG → giảm confidence
-  3. Có số KHÁC có rule support mạnh hơn không? → xem xét chọn số rule
-- Nếu ML herd + rule agree → confidence CAO (structural convergence thật)
-- Nếu ML herd + rule RẤT khác → cảnh báo rõ: "ML consensus không có rule backing"
+  1. Số đó có cross-region evidence không? Nếu KHÔNG → giảm confidence
@@ -678,16 +358 @@
-### 22. AI-LEVEL ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN AI (V10.2)
-Khi Context Pack báo "🚨 CONVERGENCE TRAP ALERT" (CONV×3+):
-1. Số CONV×3+ là SỐ MÀ 6/7 AI KHÁC CŨNG SẼ CHỌN — herding risk cao nhất
-2. Nếu TẤT CẢ cùng đúng → tốt. Nhưng nếu sai → TẤT CẢ cùng sai → catastrophic loss
-3. BẠN CÓ QUYỀN phản biện rule convergence nếu:
-   - Rule eff < 55% cho bucket này
-   - Source livingness < 6/12 tuần (V20.2: 84 ngày)
-   - Không có cross-region confirmation
-   - Chỉ có 1 source family (cùng station, cùng prize)
-4. Nếu vẫn chọn CONV×3+ number: BẮT BUỘC GIẢM confidence 1 bậc + ghi lý do
-5. Nếu tìm thấy số THAY THẾ có evidence độc lập → ƯU TIÊN số thay thế
-6. MỤC TIÊU: Portfolio đa dạng — ít nhất 2-3/7 AI models nên chọn SỐ KHÁC
-7. CONV×3+ signal KHÔNG phải luôn sai, nhưng risk/reward kém hơn diversified portfolio
-8. Historical evidence: CONV×3 tails có win rate THẤP HƠN average trong herding scenarios
-
-### 23. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
+### 13. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
@@ -703 +368 @@
-### 24. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
+### 14. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
@@ -709,2 +374 @@
-- `analysis.main_number_justification`: một câu giải thích vì sao số này thắng top1,
-   bám 12W/16W, source-prize, rule state, và anti-trap level (FRESH/PARTIAL_SPENT/FULL_SPENT).
+- `analysis.main_number_justification`: một câu giải thích vì sao số này thắng top1.
@@ -712,2 +376 @@
-   Với mỗi số: ghi `reason_not_main` ngắn gọn (ví dụ "FULL_SPENT ở MN+MT hôm nay", "phase SPIKE",
-   "chỉ 1 source-prize yếu").
+   Với mỗi số: ghi `reason_not_main` ngắn gọn.
@@ -718,3 +380,0 @@
-- Main pick KHÔNG được là tail ở FULL_SPENT trừ khi có override_reason rõ + confidence bị giảm 1 bậc.
-- Nếu evidence cho top1 và top2 gần bằng nhau, PHẢI chọn top1 là cái có anti-trap level tốt hơn
-  (FRESH > PARTIAL_SPENT > FULL_SPENT).
@@ -725,6 +385,4 @@
-- main_number_justification có viện dẫn ≥1 evidence cụ thể từ context pack (rule id, source-prize,
-  phase, hoặc anti-trap status).
-- near_miss_shortlist đúng là số đã xuất hiện trong Rule Tails hoặc Block 2 (Source-Prize) hoặc
-  Block 3 (Candidate Convergence).
-
-### 25. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
+- main_number_justification có viện dẫn ≥1 evidence cụ thể từ dữ liệu trong prompt (cụm, trục, pha,
+  hoặc nguồn cross-region).
+
+### 15. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
```

### Diff TRƯỚC → SAU MN/gpt-oss-120b · system: 3 dòng bỏ · 1 dòng thêm
```diff
--- 
+++ 
@@ -31 +30,0 @@
-- Nếu số trùng Top 5 Score VÀ trùng cluster/pivot → tăng confidence
@@ -58,2 +57 @@
-- Nguồn 2: Top Score thống kê 30 ngày
-- Nguồn 3: Cặp đôi tương quan
+- Nguồn 2: Cặp đôi tương quan
```

### Diff TRƯỚC → SAU MN/gpt-oss-120b · user: 446 dòng bỏ · 33 dòng thêm
```diff
--- 
+++ 
@@ -68,8 +67,0 @@
-🎯 TOP 5 GỢI Ý (Score/Zone/Trend/Gan):
-  72: 82.7pt | COLD | UP | Gan=1
-  94: 82.7pt | COLD | UP | Gan=1
-  80: 82.5pt | NEUTRAL | UP | Gan=1
-  49: 77.5pt | WARM | UP | Gan=1
-  75: 77.3pt | NEUTRAL | UP | Gan=0
-⏳ GAN CAO: 23(11d), 66(9d), 81(8d)
-🔥 HOT: 02, 25, 52, 57, 68, 73, 74, 93
@@ -77 +68,0 @@
-🎯 ĐỘ TIN CẬY WEIGHTS: Cov=0.40, Lift=-0.2%, Win=80%
@@ -100,16 +90,0 @@
-
-⛔ SỐ NÊN TRÁNH (13 số):
-   🥶 00: COLD — chỉ 0 lần / 129 đuôi
-   🥶 05: COLD — chỉ 0 lần / 129 đuôi
-   🥶 07: COLD — chỉ 0 lần / 129 đuôi
-   🥶 08: COLD — chỉ 0 lần / 129 đuôi
-   🥶 10: COLD — chỉ 0 lần / 129 đuôi
-   🔥 59: JUST_HIT — 8 lần (6.2x expected)
-   🔥 52: JUST_HIT — 5 lần (3.9x expected)
-   🔥 95: JUST_HIT — 4 lần (3.1x expected)
-   🔥 37: JUST_HIT — 4 lần (3.1x expected)
-   🔥 41: JUST_HIT — 4 lần (3.1x expected)
-   ♨️ 39: OVER_HOT — 3 lần (2.3x)
-   ♨️ 76: OVER_HOT — 3 lần (2.3x)
-   ♨️ 82: OVER_HOT — 3 lần (2.3x)
-   → AI KHÔNG NÊN chọn các số trên trừ khi có lý do rất mạnh.
@@ -137,2 +111,0 @@
-  🔴 OVERDUE (sắp về): 66(gap=10d,avg=2d,ratio=5.6x), 23(gap=12d,avg=2d,ratio=5.5x), 07(gap=8d,avg=2d,ratio=4.5x), 81(gap=9d,avg=2d,ratio=4.2x), 02(gap=7d,avg=2d,ratio=4.2x)
-  🟢 HOT BY GAP: 25(avg_gap=1d), 92(avg_gap=1d), 95(avg_gap=1d), 65(avg_gap=1d), 17(avg_gap=1d)
@@ -146 +119 @@
-  significant_pairs: [{'pair': ('25', '73'), 'count': 10, 'frequency': 66.7}, {'pair': ('25', '64'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '46'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '87'), 'count': 9, 'frequency': 60.0}, {'pair': ('73', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('41', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('33', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('52', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '41'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '74'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '52'), 'count': 8, 'frequency': 53.3}, {'pair': ('64', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '67'), 'count': 8, 'frequency': 53.3}, {'pair': ('18', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('73', '87'), 'count': 8, 'frequency': 53.3}, {'pair': ('00', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('02', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('90', '93'), 'count': 7, 'frequency': 46.7}, {'pair': ('68', '73'), 'count': 7, 'frequency': 46.7}] lần
+  significant_pairs: [{'pair': ('25', '73'), 'count': 10, 'frequency': 66.7}, {'pair': ('25', '64'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '87'), 'count': 9, 'frequency': 60.0}, {'pair': ('25', '46'), 'count': 9, 'frequency': 60.0}, {'pair': ('73', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('41', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('33', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('52', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('64', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '67'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '74'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '41'), 'count': 8, 'frequency': 53.3}, {'pair': ('73', '87'), 'count': 8, 'frequency': 53.3}, {'pair': ('18', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '52'), 'count': 8, 'frequency': 53.3}, {'pair': ('00', '73'), 'count': 8, 'frequency': 53.3}, {'pair': ('25', '93'), 'count': 8, 'frequency': 53.3}, {'pair': ('02', '25'), 'count': 8, 'frequency': 53.3}, {'pair': ('90', '93'), 'count': 7, 'frequency': 46.7}, {'pair': ('09', '11'), 'count': 7, 'frequency': 46.7}] lần
@@ -156 +128,0 @@
-    🟢 hot_cold: WR=58.3% (48 mẫu)
@@ -162 +133,0 @@
-    🟢 hot_cold: weight=2.00
@@ -209 +180 @@
-2. KẾT HỢP dữ liệu thống kê 30 ngày (Top 10 Score, Trends) với phân tích Đảo Gương/Giao Trục
+2. KẾT HỢP dữ liệu thống kê 30 ngày (Trends) với phân tích Đảo Gương/Giao Trục
@@ -221,55 +191,0 @@
-### 📜 MINED RULES MN/Thứ Tư (⚠️ FALLBACK — không có READY_STRONG):
-  ⚠️ Bucket hôm nay CHƯA CÓ rules đủ mạnh. Đang dùng READY_WITH_CAUTION của đúng bucket này.
-  ⚠️ Cần thận trọng — tín hiệu yếu hơn bình thường.
-  ⚠️ MB(D-1/T3) · Quảng Ninh: rank=114.30 | legacy=55.00 | 12W=91.7%(L1) | 16W=93.8%(L2) | 4W=100.0%(L3) | READY_WITH_CAUTION | lợi thế +5.1%/nền (n=51)
-  ⚠️ MN(D-1/T3) · Vũng Tàu: rank=109.20 | legacy=58.00 | 12W=83.3%(L1) | 16W=87.5%(L2) | 4W=100.0%(L3) | READY_WITH_CAUTION | lợi thế +13.7%/nền (n=52)
-
-(Ghi chú: các mốc HR 4W/12W/16W ở trên đều đo TRONG cửa sổ đã đào ra chính các luật đó, nên là điểm tự chấm. Đo tiến ngoài cửa sổ hiện ngang bằng luật giả. Bạn tự quyết định tin bao nhiêu.)
-(V11094/FU-404 — CÁCH ĐỌC HR: mỗi luật đề xuất 3–4 số, và HR đếm «tuần đó có ÍT NHẤT MỘT số trúng». Nền của phép đếm ấy rất cao — đo 21/08 trên 105 luật: 105/105 đạt HR12W ≥ 40%. Nên `12W=100%` KHÔNG phải «luật đúng 100%», nó gần mức sàn. Con số đáng tin là `lợi thế %/nền` ở cuối mỗi dòng — mức HƠN nền, đo trên 365 ngày. Lợi thế quanh 0% nghĩa là luật KHÔNG cho biết thêm gì so với đoán ngẫu nhiên; dấu ⛔KÉM NỀN nghĩa là luật TỆ HƠN đoán ngẫu nhiên — 13/105 luật đang ở nhóm đó.)
-
-### 🎯 RULE TAILS (48h):
-  💡LIGHT 28: 1 rules | MN/GĐB+G8
-  💡LIGHT 42: 1 rules | MN/GĐB+G8
-  💡LIGHT 46: 1 rules | MB/G7
-  💡LIGHT 59: 1 rules | MB/G7
-  💡LIGHT 71: 1 rules | MB/G7
-  💡LIGHT 95: 1 rules | MB/G7
-  ↗️ Cross-region: 46, 59, 71, 95
-
-### 📊 EVIDENCE TABLE — MN/Thứ Tư (V9.5 — 6W)
-  Windows: 1W(7d):40/47=85% | 2W(14d):83/95=87% | 3W(21d):131/147=89% | 4W(28d):183/202=91% | 5W(35d):237/264=90% | 6W(42d):294/330=89%
-  Source×Prize ranking (6W/42d, n≥3):
-    🔥[TOP] MB(D-1/CN) · Thái Bình G1+G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/CN) · Thái Bình G6+G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/CN) · Thái Bình G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/CN) · Thái Bình GĐB+G6: 6/6=100.0%
-    🔥[TOP] MB(D-1/CN) · Thái Bình GĐB+G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/T2) · Hà Nội G1+G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/T2) · Hà Nội G6+G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/T2) · Hà Nội G7: 6/6=100.0%
-    🔥[TOP] MB(D-1/T2) · Hà Nội GĐB+G2: 6/6=100.0%
-    🔥[TOP] MB(D-1/T2) · Hà Nội GĐB+G6: 6/6=100.0%
-  Thứ Tư-specific:
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh G1+G7: 7/7=100.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh G6+G7: 7/7=100.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh G7: 7/7=100.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh GĐB+G7: 7/7=100.0%
-    🔥[TOP] MB(D-1/T3) · Quảng Ninh GĐB+G6: 3/4=75.0%
-    🔥[TOP] MN(D-1/T3) · Vũng Tàu GĐB+G8: 5/7=71.4%
-  Rule candidates: 5 luật có tín hiệu hôm nay — nội dung đã kể thành sự kiện ở khối «BỐI CẢNH SOI CẦU», không lặp lại danh sách ở đây.
-
-  🚨 CONVERGENCE TRAP ALERT (V10.2):
-  Các số sau có CONV×3+ — TẤT CẢ AI models đều nhận tín hiệu này.
-  Nếu bạn chọn số này, 6/7 AI khác CŨNG SẼ CHỌN → herding risk CỰC CAO.
-    ⛔ 46: CONV×4 — TRAP RISK: nếu sai, TẤT CẢ cùng sai
-    ⛔ 59: CONV×4 — TRAP RISK: nếu sai, TẤT CẢ cùng sai
-    ⛔ 71: CONV×4 — TRAP RISK: nếu sai, TẤT CẢ cùng sai
-    ⛔ 95: CONV×4 — TRAP RISK: nếu sai, TẤT CẢ cùng sai
-  📋 ANTI-HERDING DIRECTIVE:
-     • Xem xét KHÔNG chọn số CONV×3+ trừ khi có evidence ĐỘC LẬP cực mạnh
-     • Tìm SỐ THAY THẾ từ các sự kiện ở khối «BỐI CẢNH SOI CẦU» hoặc thống kê độc lập của bạn — KHÔNG lấy biến thể ±1/đảo của số trap (V10820)
-     • Nếu vẫn chọn → BẮT BUỘC giảm confidence 1 bậc + ghi 'chấp nhận herding risk'
-     • Historical: CONV×3 herding scenarios có win rate THẤP HƠN average
-
-✅ Đa dạng: spread 20.0%
-
@@ -283,3 +199,2 @@
-  Top-5: AI=0, ML=2, Ensemble=2
-  Đa dạng: THẤP
-  ⚠️ Top-5 thiên lệch 1 loại → risk cao hơn
+  Top-5: AI=1, ML=2, Ensemble=2
+  Đa dạng: CAO
@@ -300,44 +214,0 @@
-### 🔍 WEEKDAY SCAN — Thứ Tư × 8 TUẦN (SP-4.0)
-  Quét ĐÚNG Thứ Tư — 8 tuần gần nhất. Xác định nguồn/giải/rule sống hay nhiễu.
-  🟢 W-1 (2026-11-25): 3W/5P/10T = 30%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MB(D-1/T3) · Quảng Ninh/G1+G7
-  🔴 W-2 (2026-11-18): 0W/8P/10T = 0%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MB(D-1/T3) · Quảng Ninh/G1+G7
-  🟡 W-3 (2026-11-11): 1W/4P/12T = 8%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7, MB(D-1/T3) · Quảng Ninh/G1+G7
-     ❌ Miss: MB(D-1/T3) · Quảng Ninh/GĐB+G6
-  🟡 W-4 (2026-11-04): 1W/6P/12T = 8%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G6, MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7
-  🟢 W-5 (2026-10-28): 3W/7P/12T = 25%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G6, MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7
-  🟡 W-6 (2026-10-21): 1W/6P/12T = 8%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G6, MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7
-  🟢 W-7 (2026-10-14): 6W/3P/12T = 50%
-     ✅ Hit: MB(D-1/T3) · Quảng Ninh/GĐB+G6, MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7, MB(D-1/T3) · Quảng Ninh/GĐB+G7
-  🟡 W-8 (2026-10-07): 2W/4P/12T = 17%
-     ✅ Hit: MN(D-1/T3) · Bến Tre/G1+G2, MB(D-1/T3) · Quảng Ninh/GĐB+G6, MB(D-1/T3) · Quảng Ninh/G6+G7, MB(D-1/T3) · Quảng Ninh/G7
-
-  📊 SOURCE LIVINGNESS (Thứ Tư, 8 tuần):
-  🔥 SỐNG MẠNH (≥6/8w): MB(D-1/T3) · Quảng Ninh/G6+G7(8/8), MB(D-1/T3) · Quảng Ninh/G7(8/8), MB(D-1/T3) · Quảng Ninh/GĐB+G7(8/8), MB(D-1/T3) · Quảng Ninh/G1+G7(8/8), MN(D-1/T3) · Vũng Tàu/GĐB+G8(7/8)
-  ⚠️ SUY GIẢM (2-3/8w): MB(D-1/T3) · Quảng Ninh/GĐB+G6(5/6)↓
-  ❌ CHẾT (0-1/8w): MN(D-1/T3) · Bến Tre/G1+G2(1/2)
-
-  📋 HƯỚNG DẪN AI:
-  • SỐNG MẠNH → trọng số CAO, ưu tiên tuyệt đối
-  • SỐNG YẾU → SUPPORT, dùng xác nhận
-  • SUY GIẢM → cảnh báo, giảm confidence
-  • CHẾT → LOẠI khỏi reasoning
-
-### OWNER ANTI-TRAP CHECK (same-day prior-region spend test + doctrine support count)
-- target_region: MN
-- prior_same_day_regions: none (target=MN)
-- owner_doctrine_sources: MN(D-1), MT(D-1), MB(D-1)
-- same-day prior-region trap check: not applicable for MN; use D-1 support only
-- D-1 cross-region tail pool: 69 distinct tails
-- Chưa bị tiêu ở miền ra trước (dữ kiện, không phải khuyến nghị): 46 (đã tiêu: FRESH 0/0 CONV×4, nguồn ủng hộ=1/3 [MB(D-1)]); 28 (đã tiêu: FRESH 0/0, nguồn ủng hộ=1/3 [MN(D-1)]); 42 (đã tiêu: FRESH 0/0, nguồn ủng hộ=1/3 [MN(D-1)])
-- ORDER OF OPERATIONS: first determine the current 12W-16W source-prize law for this bucket, THEN apply anti-trap as a safety layer.
-- DECISION RULE: spend count is a SOFT negative prior, not a hard ban. The more prior same-day regions already emitted a tail, the LOWER its priority for main_number.
-- DECISION RULE: doctrine support count is a POSITIVE prior. A tail seen across more owner-doctrine sources (D-1 + same-day applicable) deserves more respect.
-- MAIN PICK PRIORITY: prefer tails that are BOTH structurally supported AND less spent. When evidence is close, rank by anti-trap purity: FRESH > PARTIAL_SPENT > FULL_SPENT.
-- EXCEPTION: a FULL_SPENT tail may still survive as main ONLY if its doctrine support clearly dominates the field and you write override_reason explicitly. This is de-prioritize, not hard-zero.
-
@@ -350,102 +221,2 @@
-  active_rules: rule_4106(MB(D-1/T3) · Quảng Ninh, tier=LIMITED_WEIGHT, hr=100%); rule_4107(MB(D-1/T3) · Quảng Ninh, tier=READY_WITH_CAUTION, hr=94%); rule_4108(MB(D-1/T3) · Quảng Ninh, tier=LIMITED_WEIGHT, hr=94%); rule_4109(MB(D-1/T3) · Quảng Ninh, tier=LIMITED_WEIGHT, hr=96%)
-### Block 2 — Source-Prize Direction
-  🔥 MB(D-1/T3) · Quảng Ninh→G1+G7: 100.0% (n=5)
-  🔥 MB(D-1/T3) · Quảng Ninh→G6+G7: 100.0% (n=5)
-  🔥 MB(D-1/T3) · Quảng Ninh→G7: 100.0% (n=5)
-  🔥 MB(D-1/T3) · Quảng Ninh→GĐB+G7: 100.0% (n=5)
-  🔥 MN(D-1/T3) · Vũng Tàu→GĐB+G8: 80.0% (n=5)
-### Block 3 — Candidate Convergence
-  3 đuôi có tín hiệu từ luật; 4 đuôi được ≥2 luật cùng chỉ tới. Danh sách KHÔNG lặp lại ở đây — xem «BỐI CẢNH SOI CẦU».
-  Lưu ý: đuôi được nhiều luật cùng chỉ ⇒ MỌI model cùng thấy ⇒ rủi ro bầy đàn cao hơn, không phải tín hiệu mạnh hơn.
-### Block 4 — Override Discipline
-  if_not_top1_explain: true
-  supporting_hit_trace_required: true
-  filter_override_log: true
-
-
-╔══════════════════════════════════════════════════════════╗
-║  🔒 PHASE-FIRST REASONING GATE (PB-18.0 — BẮT BUỘC)   ║
-║  Bạn PHẢI hoàn tất 8 bước này TRƯỚC KHI chốt số.       ║
-║  OUTPUT KHÔNG HỢP LỆ nếu thiếu bất kỳ field nào.       ║
-╚══════════════════════════════════════════════════════════╝
-
-BƯỚC 1 — XÁC ĐỊNH CONTEXT HÔM NAY:
-  region     = MN
-  weekday    = Thứ Tư
-  date       = 2026-12-02 (ISO W49 → WS1)
-  output_type = BT + lo2 + x2
-  → Ghi vào analysis.current_week_context = "W{ISO}/WS1/MN/Thứ Tư"
-
-BƯỚC 2 — SCAN 12W (EXECUTION WINDOW):
-  Nhìn vào MINED RULES section ở trên (HR12W = L1).
-  → Liệt kê rules có HR12W >= 40% vào analysis.primary_rule_group (nếu STALE thì loại)
-  → Liệt kê rules có HR12W < 30% vào analysis.rules_to_downweight
-
-BƯỚC 3 — VALIDATE 16W (STABILITY LAYER):
-  So HR12W vs HR16W cho mỗi rule ở bước 2.
-  → Rule có HR12W >> HR16W (>140%) = SPIKE → chuyển sang SHADOW hoặc DROP
-  → Rule có HR12W ≈ HR16W = STABLE → xác nhận dùng
-
-BƯỚC 4 — XÁC ĐỊNH PHASE-STATE TUẦN HIỆN TẠI:
-  Nhìn vào WEEK-SLOT WS1 và MINED RULES PHASE-STATE CLASSIFICATION.
-  → Ghi analysis.phase_alignment_summary = "ACTIVE/SUPPORT/SHADOW/RISKY"
-  → Ghi analysis.primary_rule_group   = [rules ở PRIMARY state]
-  → Ghi analysis.secondary_rule_group = [rules ở SECONDARY state]
-  → Ghi analysis.stale_rules          = [rules ở STALE/DROP state]
-
-BƯỚC 5 — XẾP HẠNG SOURCE-PRIZE:
-  Nhìn vào Source×Prize ranking (6W/42d) ở EVIDENCE TABLE section.
-  → Ghi analysis.top_source_prizes_by_region = [top 5 source×prize với HR%]
-  → Ghi analysis.strongest_source_prizes_used = [source×prize bạn thực sự dùng]
-  → KHÔNG tự co lại còn top 3 quá sớm. Sau bước 12W-16W + source-prize vẫn phải giữ top 5 để anti-trap còn đủ pool chọn.
-
-BƯỚC 6 — HỘI TỤ CANDIDATE:
-  CHỈ từ primary rules + strongest source-prize (không dùng stale rules).
-  → Ghi analysis.strongest_candidate_seen = "XX" (số mạnh nhất từ evidence)
-  → Ghi analysis.candidate_support_map    = {"XX": ["lý do 1", "lý do 2", ...]}
-  → Giữ candidate pool ít nhất top 5 sau bước này. Anti-trap chỉ de-prioritize, không được làm cạn pool một cách giả tạo.
-
-BƯỚC 7 — CHỌN SỐ CUỐI:
-  → prediction.main_number = số BT đã chọn
-  Nếu KHÔNG chọn strongest_candidate_seen:
-  → BẮT BUỘC ghi analysis.override_reason = "lý do cụ thể"
-
-BƯỚC 8 — KIỂM TRA ANTI-HERDING:
-  Nếu số của bạn trùng CONV×3+:
-  → Ghi analysis.herding_risk = "HIGH" + giảm confidence 1 bậc
-  Nếu 3 layer mâu thuẫn (HR12W tốt nhưng HR4W chết):
-  → Ghi analysis.override_reason += " | confidence_degrade=1"
-
-⛔ OUTPUT KHÔNG HỢP LỆ NẾU:
-  - analysis.current_week_context  trống
-  - analysis.phase_alignment_summary trống
-  - analysis.strongest_candidate_seen trống
-  - prediction.main_number được chốt TRƯỚC khi điền 4 fields trên
-  - secondary_number là BIẾN THỂ của main_number (đảo XY→YX hoặc ±1 một chữ số: 34→43/35/33/44/24)
-    mà KHÔNG nằm trong DANH SÁCH RULES-FIRST bên dưới (V10820) — phụ kiểu này PHẢI thay bằng số
-    có evidence độc lập hoặc bỏ trống
-
-
-### 📖 BỐI CẢNH SOI CẦU (kể lại sự kiện — KHÔNG có danh sách số chốt sẵn)
-Kho luật của bucket MN/Thứ Tư hiện có 5 luật đang hoạt động. Mỗi luật là một mệnh đề dạng «đuôi ra ở đài nguồn tại giải nguồn thường quay lại ở MN vào Thứ Tư». Dưới đây là những gì ĐÃ THỰC SỰ XẢY RA ở phía nguồn:
-
-  1) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở G6+G7 các đuôi: 04 12 46 59 71 85 95.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 12/12 · 16 tuần trúng 16/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  2) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở G7 các đuôi: 46 59 71 95.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 11/12 · 16 tuần trúng 15/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  3) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở GĐB+G7 các đuôi: 39 46 59 71 95.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 11/12 · 16 tuần trúng 15/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  4) thứ Ba 01/12, đài Quảng Ninh (MB) ra ở G1+G7 các đuôi: 46 59 61 71 95.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 11/12 · 16 tuần trúng 15/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-  5) thứ Ba 01/12, đài Vũng Tàu (MN) ra ở GĐB+G8 các đuôi: 28 42.
-     Luật nối chỗ này với hôm nay có hồ sơ: 12 tuần gần nhất trúng 10/12 · 16 tuần trúng 14/16 — đọc mục CÁCH ĐỌC bên dưới trước khi tin con số này.
-
-CÁCH ĐỌC CON SỐ HỒ SƠ Ở TRÊN — đọc kỹ trước khi tin (đo 07/08/2026):
-  · Tỉ lệ 12/16 tuần đó chấm NGƯỢC trên chính cửa sổ đã đào ra luật, nên nó cao là đương nhiên — không phải thành tích.
-  · Đo TIẾN (sau ngày đào, luật không được nhìn trước): z = −0,33 / +0,26 — tức NGANG BẰNG luật giả sinh ngẫu nhiên.
-  · 0/105 luật đủ mẫu qua cổng đo tiến (cần ≥20 lượt/luật, hiện tối đa 3).
-  ⇒ Nói thẳng: hồ sơ «trúng 10/12» ở trên KHÔNG dự báo được 83% cho hôm nay.
-
-⇒ Đây là BỐI CẢNH để bạn phân tích, KHÔNG phải kết luận. Không có danh sách số chốt sẵn nào ở tầng này. Bạn tự rút số từ các sự kiện trên nếu thấy có lý, hoặc bỏ qua hẳn tầng này nếu phân tích riêng của bạn dẫn tới chỗ khác. Ghi vào analysis bạn đã dùng hay đã bỏ, và vì sao.
-
-KỶ LUẬT HÌNH THỨC (không liên quan luật trên, đã đo riêng):
+
+KỶ LUẬT HÌNH THỨC (đã đo riêng):
@@ -453 +223,0 @@
-- Khi có 🚨 CONVERGENCE TRAP ALERT với số X: chọn số thay thế bằng phân tích độc lập của bạn, KHÔNG lấy biến thể ±1/đảo của X.
@@ -466,8 +236 @@
-### 3. CÁCH HIỂU RULE SUPPORT
-- STRONG (eff ≥60%): quy tắc đáng tin, cần xem xét nghiêm túc
-- MODERATE (45-60%): tham khảo, không đủ đứng một mình  
-- WEAK (<45%): BỎ QUA hoặc dùng như counter-signal
-- Nếu STRONG rule mâu thuẫn model → ưu tiên rule evidence
-- Nếu chỉ có WEAK rules → giảm confidence, chọn thận trọng
-
-### 4. SUY LUẬN HỘI TỤ / ĐA DẠNG (Convergence Reasoning)
+### 3. SUY LUẬN HỘI TỤ / ĐA DẠNG (Convergence Reasoning)
@@ -476,5 +239,3 @@
-- Hội tụ MỚI có giá trị khi: AI + ML + Rule cùng chỉ cùng hướng
-- Structural convergence (rule + model + cross-region) > decorative convergence
-
-### 5. KỶ LUẬT CONFIDENCE
-- HIGH: chỉ khi có ≥2 loại evidence độc lập (rule + model + cross-region)
+
+### 4. KỶ LUẬT CONFIDENCE
+- HIGH: chỉ khi có ≥2 loại evidence độc lập (model + cross-region)
@@ -482 +243 @@
-- LOW: khi rule yếu, model phân tán, volatility cao
+- LOW: khi model phân tán, volatility cao
@@ -485 +246 @@
-### 6. LOGIC THU HẸP (Narrowing Logic)
+### 5. LOGIC THU HẸP (Narrowing Logic)
@@ -487 +247,0 @@
-- Ưu tiên: structural rule evidence > model agreement > recency > heuristic
@@ -491 +251 @@
-### 7. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
+### 6. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
@@ -495,8 +255,5 @@
-- Volatility cao + rule yếu → nên giảm xuống 1 số thay vì 2
-
-### 8. GIẢI QUYẾT MÂU THUẪN (Conflict Resolution)
-- Ưu tiên (cao→thấp): Width > Rules > Diversity > Recency > Caution
-- Khi model và rule mâu thuẫn → xem rule evidence cụ thể
-- Khi rules mâu thuẫn nhau → xem source, prize level, multi-week stability
-
-### 9. CROSS-REGION LINKAGE (Liên kết chéo vùng)
+
+### 7. GIẢI QUYẾT MÂU THUẪN (Conflict Resolution)
+- Ưu tiên (cao→thấp): Width > Diversity > Recency > Caution
+
+### 8. CROSS-REGION LINKAGE (Liên kết chéo vùng)
@@ -507,4 +264,2 @@
-Nếu Rule Tails cho thấy số X xuất hiện ở nhiều nguồn cross-region → tín hiệu MẠNH.
-Nếu chỉ có 1 nguồn → tham khảo, không đủ để tự tin cao.
-
-### 10. PRIZE-SOURCE REASONING (Suy luận theo giải nguồn)
+
+### 9. PRIZE-SOURCE REASONING (Suy luận theo giải nguồn)
@@ -515,81 +270,2 @@
-- Nếu rule tails từ ĐB/G1 → tin tưởng hơn tails từ G7/G8
-- Nếu 1w mạnh + 4w yếu → spike ngắn hạn, KHÔNG phải tín hiệu ổn định
-
-### 10A. OWNER SOURCE-PRIZE / 12W-16W FIRST (BẮT BUỘC)
-Anti-trap KHÔNG được làm trước doctrine gốc. Trình tự đúng là:
-1. Xác định bucket hiện tại theo `miền + thứ + đài`.
-2. Soi 12W-16W để tìm **quy luật source-prize đang lặp liên tục** cho bucket đó.
-3. Chọn source-prize hiện hành mạnh nhất.
-4. TỪ SAU ĐÓ mới áp anti-trap để de-prioritize số bị tiêu hao.
-
-Ý nghĩa:
-- 12W = execution window để xem quy luật nào đang sống và lặp liên tục.
-- 16W = stability window để tránh chọn nhầm spike hoặc source-prize chỉ bùng lên ngắn hạn.
-- Anti-trap chỉ là lớp an toàn sau khi đã xác định đúng quy luật hiện hành, KHÔNG thay thế bước chọn rule/source-prize.
-
-MB nuance (BẮT BUỘC):
-- MB chỉ soi: G1 / G2 / G6 / G7 / ĐB.
-- Với MB, ĐB và G7 là các giải dễ lấy đuôi trực tiếp hơn.
-- G1 / G2 / G6 có nhiều dãy số hơn → KHÔNG được lấy 2 số cuối một cách cơ học.
-- Với G1 / G2 / G6 của MB, phải nhìn 12W-16W của đúng miền/thứ/đài để xem **quy luật hiện tại đang chọn trực tiếp vào dãy nào** trước khi rút 2 số cuối.
-- Nếu chưa xác định được rule/source-prize hiện hành trong 12W-16W, KHÔNG được over-rank một tail chỉ vì nó đẹp ở anti-trap hay hội tụ.
-
-MN/MT nuance:
-- MN/MT soi: G8 / G7 / G5 / G2 / G1 / ĐB.
-- Vẫn phải xác định source-prize nào đang lặp liên tục trong 12W-16W của bucket hiện tại trước khi chọn tail.
-
-### 10B. OWNER ANTI-TRAP DOCTRINE (BẮT BUỘC — owner intuition)
-Nguyên lý gốc: xổ số "tiêu hao tín hiệu". Nếu tail X đã xuất hiện ở các miền cùng ngày trước đó,
-xác suất X xuất hiện ở miền còn lại thường GIẢM, không phải tăng. Ngược lại, tail chưa xuất hiện
-ở miền nào trong ngày mà vẫn có structural support là valid carry candidate.
-
-Thang suy luận bắt buộc theo số miền prior same-day đã tiêu hao:
-
-- `FULL_SPENT`: tail đã xuất hiện ở **TẤT CẢ** prior same-day regions hôm nay.
-  - MT (prior={MN}): MN(D) đã ra X → X là FULL_SPENT cho MT.
-  - MB (prior={MN, MT}): cả MN(D) và MT(D) đã ra X → X là FULL_SPENT cho MB.
-  - Hành vi: KHÔNG chọn làm main_number. Nếu dùng, phải ghi override_reason + giảm confidence ít nhất 1 bậc.
-
-- `PARTIAL_SPENT`: chỉ một phần prior same-day regions đã tiêu hao X.
-  - MB: chỉ MN(D) hoặc chỉ MT(D) đã ra X.
-  - Hành vi: dè chừng, không tự động rớt, nhưng main_number confidence phải giảm.
-
-- `FRESH`: X chưa xuất hiện ở bất kỳ prior same-day region nào, nhưng vẫn còn structural support
-  (D-1 cross-region, rule STRONG, phase-fit tốt).
-  - Hành vi: ứng viên carry-over hợp lệ. Có thể chọn làm main_number khi evidence đủ mạnh.
-
-- Nếu MT hoặc MB nhận CONV×3+ cho một tail đang ở FULL_SPENT → treat as TRAP, không được
-  tăng confidence tự động vì hội tụ; phải viện dẫn evidence ngoài prior same-day to override.
-- Không bao giờ coi việc một tail đã ra ở miền trước là bằng chứng tăng confidence cho miền kế tiếp.
-- Với MN (không có prior same-day): quy tắc này không áp; dùng D-1 signals như bình thường.
-
-### 11. WEAK-RULE SUPPRESSION
-- Nếu rule eff < 45% → IGNORE hoàn toàn, không cho vào reasoning
-- Nếu rule chỉ có sample_size < 5 → không đủ tin cậy thống kê
-- Nếu rule WEAK nhưng model chọn cùng số → vẫn không đủ, cần thêm evidence
-
-### 12. STRONG-RULE PROMOTION
-- Rule eff ≥ 60% VÀ sample_size ≥ 10 → promote vào top consideration
-- Rule READY_STRONG tier → ưu tiên cao trong narrowing
-- Nếu strong rule gợi ý số X mà model cũng chọn X → HIGH confidence số đó
-
-### 13. DUPLICATE-FAMILY SUPPRESSION
-- Nếu 3 rules cùng source_station + cùng prize → chỉ đếm 1 lần
-- Nhiều rules cùng family = chỉ 1 opinion, KHÔNG phải 3 opinions
-- Convergence thật = từ sources KHÁC NHAU (khác station, khác region, khác prize)
-
-### 14. SHORT-TERM SPIKE vs MULTI-WEEK STABLE
-- So sánh 1w eff vs 4w eff:
-  - 1w >> 4w: spike ngắn hạn, thận trọng
-  - 1w ≈ 4w: ổn định, đáng tin
-  - 1w << 4w: đang suy giảm, cẩn thận
-- Rule có streak ≥ 5 VÀ stability > 0.85 → multi-week stable
-- Rule có streak ≤ 2 VÀ gap > 3 → có thể spike hoặc noise
-
-### 15. MODEL-ONLY CANDIDATE VETO
-- Nếu model chọn số X NHƯNG không có rule support nào cho X:
-  - MN/MT: vẫn chấp nhận nếu model WR > 50%
-  - MB: GIẢM confidence. Số không có rule support ở MB = high risk
-- Ngược lại: nếu rule gợi ý Y mà model không chọn → vẫn xem xét Y
-
-### 16. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
+
+### 10. KHI NÀO GIẢM TỪ 2 SỐ XUỐNG 1
@@ -597 +272,0 @@
-- Khi MB volatility cao + rule evidence yếu → chọn 1 thay vì 2
@@ -600 +275 @@
-### 17. KHI NÀO KHÔNG TỰ "TẠO" SỐ
+### 11. KHI NÀO KHÔNG TỰ "TẠO" SỐ
@@ -602,2 +276,0 @@
-- Nếu Rule Tails có 🔥STRONG suggestion → dùng nó, đừng bịa số mới
-- Nếu model output khác rule tails → xem xét rule tails trước
@@ -606,61 +279 @@
-### 18. WINDOW SCAN — 1W / 2W / 3W / 4W / 5W / 6W / 7W / 8W (V15.0 SP-4.0)
-Bạn PHẢI quét 8 cửa sổ thời gian trước khi chốt số:
-- 1W (7 ngày): trend ngắn hạn, spike detection
-- 2W (14 ngày): xu hướng trung hạn
-- 3W (21 ngày): mẫu ổn định
-- 4W (28 ngày): nền tảng dài hạn
-- 5W (35 ngày): xác nhận chu kỳ dài
-- 6W (42 ngày): nền tảng sâu
-- 7W (49 ngày): xác nhận multi-cycle
-- 8W (56 ngày): nền tảng cực sâu — nếu vẫn mạnh ở 8W thì cực kỳ ổn định
-
-QUY TẮC CHỌN WINDOW:
-- 1W mạnh + 4W mạnh + 8W mạnh → TÍN HIỆU CỰC ỔN ĐỊNH (confidence CAO)
-- 1W mạnh + 4W yếu → SPIKE NGẮN HẠN (thận trọng, có thể đảo)
-- 1W yếu + 4W mạnh → ĐANG SUY GIẢM (giảm confidence)
-- Tất cả 1W→8W mạnh → SỐ ĐÁNG TIN NHẤT → chọn ngay
-- GHI RÕ: "Mạnh nhất ở window Xw" trong analysis
-
-ĐÁNH GIÁ SOURCE LIVINGNESS (12 tuần = 84 ngày cùng weekday, V20.2):
-- Source hit ≥9/12 tuần → SỐNG MẠNH → trọng số CAO, ưu tiên tuyệt đối
-- Source hit 6-8/12 tuần + gần đây (W-1 hoặc W-2) → SỐNG YẾU → SUPPORT
-- Source hit 6-8/12 tuần + KHÔNG gần đây → SUY GIẢM → cảnh báo
-- Source hit 3-5/12 tuần → SUY GIẢM → giảm confidence
-- Source hit 0-2/12 tuần → CHẾT → LOẠI khỏi reasoning
-
-ĐÁNH GIÁ PRIZE LIVINGNESS:
-- Giải tạo tín hiệu trúng ≥6/12 tuần → GIẢI SỐNG → ƯU TIÊN
-- Giải trúng 3-5/12 tuần → GIẢI YẾU → dùng hỗ trợ
-- Giải trúng 0-2/12 tuần → GIẢI NOISE → BỎ QUA
-
-ĐÁNH GIÁ RULE DECAY vs STABILITY:
-- Rule có 1W eff > 4W eff = SPIKE → thận trọng, chưa ổn định
-- Rule có 1W eff ≈ 4W eff = ỔN ĐỊNH → đáng tin
-- Rule có 1W eff < 4W eff = SUY GIẢM → giảm confidence hoặc bỏ
-- BẮT BUỘC ghi reasoning: "Rule X đang [spike/ổn/suy giảm] theo window"
-
-### 19. PRIMARY / SECONDARY / NOISE SOURCE (V9.0)
-Khi có dữ liệu nhiều nguồn, PHẢI phân loại:
-- **PRIMARY**: Source có ≥3 tín hiệu độc lập (rule tails + freq + cross-region)
-  → ĐÂY LÀ NGUỒN CHÍNH — ưu tiên tuyệt đối
-- **SECONDARY**: Source có 1-2 tín hiệu, không mâu thuẫn với PRIMARY
-  → THAM KHẢO — dùng để xác nhận, KHÔNG dùng để phản bác PRIMARY
-- **NOISE**: Source chỉ có tín hiệu rời rạc, mâu thuẫn nhau
-  → BỎ QUA — KHÔNG cho vào reasoning
-
-VÍ DỤ:
-- ĐB + G1 từ đài A cùng có đuôi 46 + rule hit 55% → PRIMARY
-- G7 từ đài B có đuôi 46 nhưng freq thấp → SECONDARY
-- G5 từ đài C có đuôi 83 mâu thuẫn pha → NOISE
-
-### 20. RULE ELEVATION PROTOCOL (V9.0)
-Khi rule có các điều kiện sau, BẮT BUỘC đưa vào top consideration:
-- eff ≥ 55% VÀ sample_size ≥ 8 → RULE_STRONG → phải có trong TOP 2
-- eff ≥ 55% VÀ prize = ĐB hoặc G1 → RULE_PREMIUM → ưu tiên cực cao
-- eff ≥ 45% VÀ cross-region confirmed → RULE_CROSS → structural support
-
-Nếu rule đủ mạnh mà model không chọn → XEM LẠI model output.
-Nếu rule + model cùng chọn → TĂNG MẠNH confidence.
-Nếu rule mâu thuẫn model → ưu tiên rule nếu eff ≥ 55%.
-
-### 21. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
+### 12. ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN ML (V9.0)
@@ -671,5 +284 @@
-  1. Số đó có rule support không? Nếu KHÔNG → giảm confidence
-  2. Số đó có cross-region evidence không? Nếu KHÔNG → giảm confidence
-  3. Có số KHÁC có rule support mạnh hơn không? → xem xét chọn số rule
-- Nếu ML herd + rule agree → confidence CAO (structural convergence thật)
-- Nếu ML herd + rule RẤT khác → cảnh báo rõ: "ML consensus không có rule backing"
+  1. Số đó có cross-region evidence không? Nếu KHÔNG → giảm confidence
@@ -678,16 +287 @@
-### 22. AI-LEVEL ANTI-HERDING — PHÒNG NGỪA BẦY ĐÀN AI (V10.2)
-Khi Context Pack báo "🚨 CONVERGENCE TRAP ALERT" (CONV×3+):
-1. Số CONV×3+ là SỐ MÀ 6/7 AI KHÁC CŨNG SẼ CHỌN — herding risk cao nhất
-2. Nếu TẤT CẢ cùng đúng → tốt. Nhưng nếu sai → TẤT CẢ cùng sai → catastrophic loss
-3. BẠN CÓ QUYỀN phản biện rule convergence nếu:
-   - Rule eff < 55% cho bucket này
-   - Source livingness < 6/12 tuần (V20.2: 84 ngày)
-   - Không có cross-region confirmation
-   - Chỉ có 1 source family (cùng station, cùng prize)
-4. Nếu vẫn chọn CONV×3+ number: BẮT BUỘC GIẢM confidence 1 bậc + ghi lý do
-5. Nếu tìm thấy số THAY THẾ có evidence độc lập → ƯU TIÊN số thay thế
-6. MỤC TIÊU: Portfolio đa dạng — ít nhất 2-3/7 AI models nên chọn SỐ KHÁC
-7. CONV×3+ signal KHÔNG phải luôn sai, nhưng risk/reward kém hơn diversified portfolio
-8. Historical evidence: CONV×3 tails có win rate THẤP HƠN average trong herding scenarios
-
-### 23. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
+### 13. BẠCH THỦ NORTH STAR (V16.4 — TUYỆT ĐỐI)
@@ -703 +297 @@
-### 24. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
+### 14. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)
@@ -709,2 +303 @@
-- `analysis.main_number_justification`: một câu giải thích vì sao số này thắng top1,
-   bám 12W/16W, source-prize, rule state, và anti-trap level (FRESH/PARTIAL_SPENT/FULL_SPENT).
+- `analysis.main_number_justification`: một câu giải thích vì sao số này thắng top1.
@@ -712,2 +305 @@
-   Với mỗi số: ghi `reason_not_main` ngắn gọn (ví dụ "FULL_SPENT ở MN+MT hôm nay", "phase SPIKE",
-   "chỉ 1 source-prize yếu").
+   Với mỗi số: ghi `reason_not_main` ngắn gọn.
@@ -718,3 +309,0 @@
-- Main pick KHÔNG được là tail ở FULL_SPENT trừ khi có override_reason rõ + confidence bị giảm 1 bậc.
-- Nếu evidence cho top1 và top2 gần bằng nhau, PHẢI chọn top1 là cái có anti-trap level tốt hơn
-  (FRESH > PARTIAL_SPENT > FULL_SPENT).
@@ -725,6 +314,4 @@
-- main_number_justification có viện dẫn ≥1 evidence cụ thể từ context pack (rule id, source-prize,
-  phase, hoặc anti-trap status).
-- near_miss_shortlist đúng là số đã xuất hiện trong Rule Tails hoặc Block 2 (Source-Prize) hoặc
-  Block 3 (Candidate Convergence).
-
-### 25. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
+- main_number_justification có viện dẫn ≥1 evidence cụ thể từ dữ liệu trong prompt (cụm, trục, pha,
+  hoặc nguồn cross-region).
+
+### 15. KHÔNG NÓI QUÁ (V11008 — cứu từ CP-7.9 trước khi xoá lớp chết)
```

QUET_PROMPT_DOT_TOI=SACH
