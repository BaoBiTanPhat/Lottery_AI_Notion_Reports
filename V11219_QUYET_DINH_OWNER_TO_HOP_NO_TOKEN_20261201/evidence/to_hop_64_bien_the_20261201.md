# Báo cáo agent tính tổ hợp 64 biến thể (01/12/2026, chỉ đọc)

> Nguyên bản báo cáo của agent con (mô hình viết, agent chính đã đối chiếu các số chính với tệp kết quả). Bản công khai đã lọc dòng vận hành / an toàn máy chủ.

## Kết luận: ghép các cách «mạnh» thành tổ hợp không mạnh hơn ngẫu nhiên một cách đo được. Phán quyết: **KHÔNG ĐẠT**

Tôi chỉ đọc. Có một truy vấn vào DB production trên VPS lúc 10:10 ngày 01/12 (`mode=ro` + `query_only`, chạy 2 giây, ngoài khung 15:00–18:45). Tôi không ghi DB, không restart, không sửa crontab, không gọi API model. Kho `e:\Lottery_AI_Test` không có thay đổi nào từ phiên này.

**Số nào đo lại, số nào chép:** mọi con số ở mục 1–4 là **đo lại hôm nay** từ dump 01/12 (kết quả xổ tới 30/11, sha256 `5bf91b2e064c0aee`). Số **chép từ tài liệu** đều ghi rõ «(chép …)».

### Cách đo (tóm tắt)
- **Rổ cách chọn số, mỗi miền 52–62 cách:** official, 28–34 model (gồm combo-super, smart-ml, smart-ensemble, combo-no-token, meta-learning), 13–26 lane `du_doan_test`, lane V2, số khoá `/choi`, 3 bộ chọn K10/K13. Mỗi ngày có 11–44 cách có số.
- **Lọc:**
  - Chỉ lấy bản tạo ≤ hạn §55.
  - Bỏ dòng shadow (5.201), lane POST/RETRO (628), lane tạo sau hạn (4.389).
  - Bỏ hẳn bảng `experimental_preview_shadow` vì bị ghi lại sau giờ xổ (FU-472). Bỏ bảng `v10869` vì không chứng minh được giờ chọn.
  - Khử 24 chuỗi trùng nhau ≥ 98%, để một nguồn không bỏ phiếu hai lần.
- **Thước «vượt nền»:** với song thủ thì so với nền của song thủ (đúng RM-18), không dùng nền bạch thủ.
- **Cách gộp:** mỗi thứ Hai xếp hạng theo L ngày trước (cách đó phải có số ≥ 70% số ngày trong cửa sổ). Mỗi ngày lấy k cách hạng cao nhất có số hôm đó rồi bỏ phiếu; hoà thì theo hạng.
- **Số biến thể: K = 64** = 2 sản phẩm (bạch thủ BT, song thủ ST) × 4 độ dài cửa sổ L × 4 mức k × 2 thước xếp hạng.
- **Khoảng đánh giá chung:** 04/05 → 30/11/2026, tức 211 ngày mỗi miền, **633 ngày-miền gộp**. Nửa 1 là 04/05–16/08, nửa 2 là 17/08–30/11. Mọi ngày chấm nằm sau cửa sổ xếp hạng.
- **«May nhất trong K»:** giữ nguyên mọi số đã chọn, chỉ thay kết quả xổ (2.000 lần rút lại đều 00–99, cộng 1.000 lần hoán vị ngày), rồi chạy lại toàn bộ quy trình.
- **Kiểm chéo:** viết lại bằng vòng lặp chậm, độc lập; khớp 18/18 ô tổ hợp và khớp cả phần độ bền.

### Mốc so sánh cùng khoảng (đo lại)
| | trúng / nền | z | tiền thật (ngẫu nhiên kỳ vọng) | z tiền |
|---|---|---|---|---|
| official BT | 33,1% / 34,0% | −0,49 | −135,6 (−26,8) tr | −1,36 |
| official ST | 55,4% / 55,8% | −0,23 | −134,0 (−53,6) tr | −0,72 |
| bình quân mọi cách, BT (chưa chọn gì) | 34,43% / 33,96% | p 0,30 | — | — |
| bình quân mọi cách, ST (chưa chọn gì) | 55,48% / 54,55% | p 0,19 | — | — |

### 1. Kết quả từng biến thể — gộp 3 miền
Mỗi dòng n = 633 (211 mỗi miền).

| SP | L | k | xếp theo | trúng / nền | z | z MN · MT · MB | tiền thật (ngẫu nhiên kỳ vọng) | z tiền |
|---|---|---|---|---|---|---|---|---|
| BT | 14 | 1 | vượt nền | 36,3% / 34,0% | +1,28 | +0,35 · +0,96 · +0,95 | +59,0 (−26,8) tr | +1,08 |
| BT | 14 | 1 | tiền | 35,2% / 34,0% | +0,69 | −1,32 · +2,12 · +0,47 | +39,5 (−26,8) tr | +0,83 |
| BT | 14 | 3 | vượt nền | 35,9% / 34,0% | +1,03 | −0,06 · +0,96 · +0,95 | +29,6 (−26,8) tr | +0,71 |
| BT | 14 | 3 | tiền | 35,4% / 34,0% | +0,77 | −0,90 · +1,54 · +0,79 | +34,5 (−26,8) tr | +0,77 |
| BT | 14 | 5 | vượt nền | 35,1% / 34,0% | +0,60 | +0,21 · +1,25 · −0,50 | −48,8 (−26,8) tr | −0,27 |
| BT | 14 | 5 | tiền | 35,1% / 34,0% | +0,60 | +0,08 · +1,68 · −0,83 | −19,4 (−26,8) tr | +0,09 |
| BT | 14 | 10 | vượt nền | 35,2% / 34,0% | +0,69 | +0,49 · +0,38 · +0,31 | −39,0 (−26,8) tr | −0,15 |
| BT | 14 | 10 | tiền | 35,1% / 34,0% | +0,60 | +0,08 · +0,96 · −0,02 | −43,9 (−26,8) tr | −0,21 |
| BT | 30 | 1 | vượt nền | 36,2% / 34,0% | +1,20 | +0,49 · +1,83 · −0,34 | +54,1 (−26,8) tr | +1,01 |
| BT | 30 | 1 | tiền | 34,6% / 34,0% | +0,34 | −0,90 · +1,10 · +0,47 | −14,4 (−26,8) tr | +0,16 |
| **BT** | **30** | **3** | **vượt nền** | **38,1% / 34,0%** | **+2,22** | **+2,03 · +2,41 · −0,83** | **+117,8 (−26,8) tr** | **+1,81** |
| BT | 30 | 3 | tiền | 35,7% / 34,0% | +0,94 | −0,06 · +1,54 · +0,14 | +19,9 (−26,8) tr | +0,58 |
| BT | 30 | 5 | vượt nền | 37,0% / 34,0% | +1,63 | +0,77 · +1,68 · +0,31 | +34,5 (−26,8) tr | +0,77 |
| BT | 30 | 5 | tiền | 36,3% / 34,0% | +1,28 | +0,49 · +1,39 · +0,31 | +49,2 (−26,8) tr | +0,95 |
| BT | 30 | 10 | vượt nền | 37,1% / 34,0% | +1,71 | +1,47 · +1,10 · +0,31 | +39,5 (−26,8) tr | +0,83 |
| BT | 30 | 10 | tiền | 36,5% / 34,0% | +1,37 | +0,91 · +1,10 · +0,31 | +19,9 (−26,8) tr | +0,58 |
| BT | 60 | 1 | vượt nền | 35,9% / 34,0% | +1,03 | +0,77 · +0,52 · +0,47 | +29,6 (−26,8) tr | +0,71 |
| BT | 60 | 1 | tiền | 34,6% / 34,0% | +0,34 | +0,63 · +0,67 · −0,83 | −43,9 (−26,8) tr | −0,21 |
| BT | 60 | 3 | vượt nền | 37,9% / 34,0% | +2,14 | +0,63 · +1,83 · +1,28 | +88,5 (−26,8) tr | +1,44 |
| BT | 60 | 3 | tiền | 35,1% / 34,0% | +0,60 | +0,63 · +1,10 · −0,83 | −43,9 (−26,8) tr | −0,21 |
| BT | 60 | 5 | vượt nền | 36,3% / 34,0% | +1,28 | +0,35 · +1,10 · +0,79 | +10,1 (−26,8) tr | +0,46 |
| BT | 60 | 5 | tiền | 35,5% / 34,0% | +0,86 | +1,33 · +0,38 · −0,34 | −53,6 (−26,8) tr | −0,34 |
| BT | 60 | 10 | vượt nền | 37,3% / 34,0% | +1,80 | +0,77 · +1,25 · +1,12 | +54,1 (−26,8) tr | +1,01 |
| BT | 60 | 10 | tiền | 36,0% / 34,0% | +1,11 | +1,05 · +0,67 · +0,14 | +0,2 (−26,8) tr | +0,34 |
| BT | 90 | 1 | vượt nền | 34,8% / 34,0% | +0,43 | −1,04 · +1,10 · +0,79 | −68,3 (−26,8) tr | −0,52 |
| BT | 90 | 1 | tiền | 34,6% / 34,0% | +0,34 | +0,08 · +0,52 · −0,02 | −63,5 (−26,8) tr | −0,46 |
| BT | 90 | 3 | vượt nền | 35,4% / 34,0% | +0,77 | −0,76 · +1,68 · +0,47 | −34,0 (−26,8) tr | −0,09 |
| BT | 90 | 3 | tiền | 34,3% / 34,0% | +0,17 | −0,34 · +0,67 · −0,02 | −97,8 (−26,8) tr | −0,89 |
| BT | 90 | 5 | vượt nền | 36,2% / 34,0% | +1,20 | −0,34 · +1,68 · +0,79 | +5,2 (−26,8) tr | +0,40 |
| BT | 90 | 5 | tiền | 35,4% / 34,0% | +0,77 | −0,06 · +1,10 · +0,31 | −34,0 (−26,8) tr | −0,09 |
| BT | 90 | 10 | vượt nền | 35,5% / 34,0% | +0,86 | +0,08 · +1,39 · −0,02 | −48,8 (−26,8) tr | −0,27 |
| BT | 90 | 10 | tiền | 36,5% / 34,0% | +1,37 | +0,49 · +1,54 · +0,31 | −14,4 (−26,8) tr | +0,16 |
| ST | 14 | 1 | vượt nền | 56,4% / 52,9% | +1,85 | +0,55 · +3,35 · −0,70 | −2,5 (−49,8) tr | +0,44 |
| ST | 14 | 1 | tiền | 58,0% / 54,6% | +1,74 | −0,59 · +2,11 · +1,44 | −3,2 (−52,3) tr | +0,44 |
| ST | 14 | 3 | vượt nền | 57,7% / 55,8% | +0,97 | −0,19 · +1,93 · −0,09 | −102,4 (−53,7) tr | −0,43 |
| ST | 14 | 3 | tiền | 57,3% / 55,8% | +0,80 | −1,08 · +1,65 · +0,75 | −97,5 (−53,7) tr | −0,39 |
| ST | 14 | 5 | vượt nền | 57,5% / 55,8% | +0,89 | +0,99 · +1,37 · −0,79 | −87,7 (−53,7) tr | −0,30 |
| ST | 14 | 5 | tiền | 58,8% / 55,8% | +1,54 | −0,04 · +2,36 · +0,33 | +15,2 (−53,7) tr | +0,61 |
| ST | 14 | 10 | vượt nền | 56,4% / 55,8% | +0,31 | −0,48 · +0,94 · +0,05 | −161,2 (−53,7) tr | −0,96 |
| ST | 14 | 10 | tiền | 57,8% / 55,8% | +1,05 | +0,11 · +1,23 · +0,47 | −97,5 (−53,7) tr | −0,39 |
| ST | 30 | 1 | vượt nền | 54,7% / 53,4% | +0,63 | +0,42 · +0,80 · −0,12 | +12,7 (−50,7) tr | +0,58 |
| ST | 30 | 1 | tiền | 55,5% / 54,4% | +0,53 | +0,54 · +0,23 · +0,15 | +42,8 (−52,0) tr | +0,86 |
| ST | 30 | 3 | vượt nền | 56,9% / 55,8% | +0,56 | −1,08 · +1,79 · +0,19 | −14,2 (−53,7) tr | +0,35 |
| ST | 30 | 3 | tiền | 55,0% / 55,8% | −0,43 | −0,19 · +0,10 · −0,65 | −4,4 (−53,7) tr | +0,44 |
| **ST** | **30** | **5** | **vượt nền** | **59,1% / 55,8%** | **+1,71** | **+1,43 · +1,93 · −0,37** | **+157,3 (−53,7) tr** | **+1,88** |
| ST | 30 | 5 | tiền | 55,5% / 55,8% | −0,19 | −0,04 · +0,24 · −0,51 | +83,8 (−53,7) tr | +1,22 |
| ST | 30 | 10 | vượt nền | 57,2% / 55,8% | +0,72 | +0,11 · +0,80 · +0,33 | −19,1 (−53,7) tr | +0,31 |
| ST | 30 | 10 | tiền | 57,7% / 55,8% | +0,97 | +0,25 · +1,37 · +0,05 | +10,3 (−53,7) tr | +0,57 |
| ST | 60 | 1 | vượt nền | 53,7% / 53,7% | −0,00 | +0,65 · +0,03 · −0,66 | −154,2 (−51,2) tr | −0,94 |
| ST | 60 | 1 | tiền | 54,3% / 54,5% | −0,07 | +0,70 · +0,14 · −0,91 | −72,7 (−52,2) tr | −0,18 |
| ST | 60 | 3 | vượt nền | 57,5% / 55,8% | +0,89 | +1,58 · +0,10 · −0,09 | −28,9 (−53,7) tr | +0,22 |
| ST | 60 | 3 | tiền | 57,0% / 55,8% | +0,64 | +0,70 · +0,80 · −0,37 | −14,2 (−53,7) tr | +0,35 |
| ST | 60 | 5 | vượt nền | 57,8% / 55,8% | +1,05 | +1,14 · +0,38 · +0,33 | +0,5 (−53,7) tr | +0,48 |
| ST | 60 | 5 | tiền | 57,2% / 55,8% | +0,72 | −0,04 · +0,94 · +0,33 | −19,1 (−53,7) tr | +0,31 |
| ST | 60 | 10 | vượt nền | 58,0% / 55,8% | +1,13 | +0,84 · +1,23 · −0,09 | +15,2 (−53,7) tr | +0,61 |
| ST | 60 | 10 | tiền | 56,2% / 55,8% | +0,23 | −0,19 · +0,52 · +0,05 | −63,2 (−53,7) tr | −0,08 |
| ST | 90 | 1 | vượt nền | 56,9% / 54,2% | +1,42 | +1,29 · +1,83 · −0,62 | −21,6 (−51,7) tr | +0,27 |
| ST | 90 | 1 | tiền | 55,9% / 54,4% | +0,82 | −0,19 · +1,76 · −0,17 | −94,4 (−52,0) tr | −0,38 |
| ST | 90 | 3 | vượt nền | 58,5% / 55,8% | +1,38 | +0,84 · +1,23 · +0,33 | +25,0 (−53,7) tr | +0,70 |
| ST | 90 | 3 | tiền | 58,5% / 55,8% | +1,38 | −0,48 · +2,78 · +0,05 | +78,9 (−53,7) tr | +1,18 |
| ST | 90 | 5 | vượt nền | 59,1% / 55,8% | +1,71 | +1,43 · +1,79 · −0,23 | +98,5 (−53,7) tr | +1,35 |
| ST | 90 | 5 | tiền | 57,8% / 55,8% | +1,05 | −0,48 · +2,07 · +0,19 | +44,6 (−53,7) tr | +0,87 |
| ST | 90 | 10 | vượt nền | 57,0% / 55,8% | +0,64 | +0,70 · +0,24 · +0,19 | +39,7 (−53,7) tr | +0,83 |
| ST | 90 | 10 | tiền | 56,9% / 55,8% | +0,56 | +0,70 · +0,66 · −0,37 | +5,4 (−53,7) tr | +0,53 |

Chi tiết từng miền (n, trúng/nền, tiền, z tiền) và z hai nửa của từng biến thể nằm trong `th06_bang_gon.txt` và `th02_out.txt`.

### 2. Biến thể tốt nhất và p «may nhất trong K»
- **Tốt nhất theo trúng: BT · L30 · k3 · xếp theo vượt nền.**
  - Trúng 38,1% so với nền 34,0%; z +2,22 (p thô 0,013).
  - Theo miền: MN +2,03, MT +2,41, MB −0,83. Hai nửa: +1,87 và +1,28.
  - Tiền: +117,8 tr so với kỳ vọng ngẫu nhiên −26,8 tr (z +1,81).
  - **p đã hiệu chỉnh cho 64 biến thể = 0,268** (ngưỡng 95% của «biến thể tốt nhất do may» là +3,00; trung vị +1,76). Phép hoán vị ngày cho p = 0,298. Nếu tính cả trúng lẫn tiền (128 thống kê), p = 0,355.
  - Tính đủ cả ba điều kiện ĐẠT: p = 0,245. Khi kết quả là ngẫu nhiên thuần, 95% số lần vẫn có một biến thể «dương ở ≥ 2 miền và dương cả hai nửa».
- **Tốt nhất theo tiền: ST · L30 · k5 · xếp theo vượt nền.** +157,3 tr so với kỳ vọng −53,7 tr (z +1,88); MB −0,37. p hiệu chỉnh 0,394 (hoán vị ngày: 0,475).
- **Cả bảng 64 biến thể:** z trung bình +0,92, trong khi ngẫu nhiên lên tới +1,08 ở mức 95% ⇒ p 0,077 (hoán vị: 0,088). Phần nhỉnh dồn ở **MT**: +1,22 (p 0,034). MN +0,29 (p 0,30), MB +0,09 (p 0,45) — không lặp lại ở hai miền kia.
- **Kết quả rất mong manh:**
  - Chỉ đổi thứ tự phá hoà (thứ tự tên cách, vô hại, không nhìn tương lai), z của biến thể tốt nhất chạy từ +1,03 tới +2,65 qua 30 thứ tự. Trung bình mỗi biến thể dao động 0,85 z.
  - Nới mốc cắt lane tới giờ xổ (luật V11214, lỏng hơn đề bài): cùng biến thể lên z +2,74, MB đổi từ −0,83 thành +0,14, nhưng p hiệu chỉnh vẫn là 0,097 — vẫn không đạt.
- **Đối chứng «xếp bừa trong cùng rổ»** (kết quả thật, thứ hạng rút ngẫu nhiên, 1.000 lần):
  - Biến thể tốt nhất: p 0,563 — xếp bừa cũng cho ra «biến thể tốt nhất» với z trung vị +2,25.
  - Trung bình cả bảng: +0,92 so với +0,51 (p 0,002). Đây là phép so có điều kiện trên đúng giai đoạn này: bảng xếp hạng hay chọn nhóm lane MT, và nhóm này chạy tốt tháng 07–11 (chép: V11214 đã kết luận chuỗi này là MAY_RUI). Phép này không thay được phép kiểm may rủi ở trên (p 0,077).

### 3. Độ bền «mạnh/yếu»
- **Spearman** giữa điểm L ngày trước và điểm tuần ngay sau, 16 ô (mỗi ô 90 miền×tuần): từ +0,003 tới +0,048, trung bình +0,029.
  - Khi kết quả ngẫu nhiên: mỗi ô trung vị ≈ 0, mức 95% ≈ +0,045.
  - Ô lớn nhất: p hiệu chỉnh 0,299 (hoán vị: 0,328). Trung bình 16 ô: p 0,068.
  - Cả 16/16 ô đều dương (P = 0,033 khi kết quả ngẫu nhiên), nhưng tôi đặt câu hỏi này sau khi đã nhìn số ⇒ không dùng làm căn cứ.
  - Nghĩa: thứ hạng tuần trước giải thích chưa tới 0,3% thứ hạng tuần sau. (Chép: hoc_tap T5 tháng → tháng r = +0,064.)
- **Còn ở top-k tuần sau** (BT, xếp theo vượt nền, L30), so với bốc thăm (k/N):

  | k | còn ở top-k tuần sau | bốc thăm |
  |---|---|---|
  | 1 | 4% | 4% |
  | 3 | 13% | 13% |
  | 5 | 22% | 21% |
  | 10 | 44% | 43% |

  Qua 16 ô, p (k = 3) từ 0,095 tới 0,97 — nghĩa là y như bốc thăm.
- **Bảng xếp hạng «trông ổn định» nhưng chỉ do cửa sổ chồng lấn:** top-3 thứ Hai này còn trong top-3 thứ Hai sau từ 32% (L14) đến 75% (L90). Khi kết quả ngẫu nhiên, con số là 35% đến 74% — gần như y hệt.
- **Trong và ngoài cửa sổ chọn** (PRJ-SELECTION-WINDOW-001): top-k trông hơn nền +4…+24 điểm trong chính cửa sổ đã dùng để chọn. Tuần ngay sau chỉ còn +0…+3,6 điểm. So với bình quân rổ cùng tuần: −0,7…+2,3 điểm.

### 4. Phán quyết: **KHÔNG ĐẠT** (tầng REPORT_PROVEN theo RM-12)
- Biến thể tốt nhất đạt 2/3 điều kiện (dương ở MN và MT, dương cả hai nửa), nhưng **p hiệu chỉnh 0,27 ≥ 0,05**, và MB âm.
- Với 633 ngày-miền và K = 64, một lợi thế bạch thủ khoảng **≥ 7 điểm** thì 80% sẽ thấy được (không hiệu chỉnh K: khoảng 4,7 điểm). Ở đây không thấy.
- Mức nhỉnh nhỏ, nếu có thật thì cỡ +1…+2 điểm sau khi trừ phần «may nhất trong 64» và chủ yếu ở MT: **CHƯA ĐƯỢC PHÉP KẾT LUẬN**. Để thấy được cần khoảng 3 năm (nếu lợi thế +2 điểm) đến 13 năm (nếu +1 điểm), gộp cả 3 miền.
- Theo QD-085, đây chỉ là phân tích lịch sử, không mở thử nghiệm. Nếu anh vẫn muốn kiểm, cách hợp lệ duy nhất là đăng ký trước đúng MỘT biến thể, chỉ theo dõi trên giấy và có mã QD (cổng K4) — không khuyến nghị.

### 5. Vì sao gộp không giúp được (nói gọn)
1. Gộp phiếu chỉ có ích khi từng cách có «tay nghề» thật và tay nghề đó giữ được lâu. Ở đây nguồn xổ không có quy luật khai thác được (chép: V11212, 7 năm, 90 phép kiểm), nên mỗi cách chỉ là một kiểu sắp xếp lại cùng một mớ số ngẫu nhiên. Gộp nhiều thứ ngẫu nhiên vẫn ra ngẫu nhiên.
2. «Mạnh tuần trước» không báo trước «mạnh tuần sau»: tương quan thứ hạng chỉ khoảng +0,03, tỉ lệ còn ở top-k bằng bốc thăm.
3. Bảng xếp hạng trông ổn định chỉ vì cửa sổ tuần này và tuần sau chồng lên nhau phần lớn. Kết quả ngẫu nhiên cũng cho bảng ổn định y như vậy.
4. Cách đứng top trông hơn nền tới +24 điểm trong chính cửa sổ đã chọn nó, sang tuần sau còn khoảng +1. Đúng mẫu «trong cửa sổ thắng, ngoài cửa sổ về 0» đã lặp lại 10/10 lần trước đây.
5. Thử 64 biến thể thì biến thể đẹp nhất lúc nào cũng trông đẹp: chỉ do may đã có z +1,8 (trung vị), lên tới +3,0. Biến thể đẹp nhất thật (+2,22) nằm giữa khoảng đó.
6. Chỉ đổi cách phá hoà vô hại hoặc dời mốc cắt 15 phút cũng đủ làm z nhảy cả điểm. Lợi thế thật thì không mong manh như vậy.
7. Phần nhỉnh dồn ở MT, đúng «điểm sáng MT» mà V11214 đã kết luận MAY_RUI, và không lặp lại ở MN hay MB.
8. Về tiền, không biến thể nào vượt ngưỡng may rủi; các số dương đều nằm trong dao động quanh mức thiệt cài sẵn 2%.

### 6. Tệp để tái lập
Thư mục: `<đường dẫn máy dev>`

- **Dump trên VPS:** `<đường dẫn máy dev>` → `<đường dẫn máy dev>` (sha256 `5bf91b2e064c0aee`). Lệnh:
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Bộ tính chính:** `<đường dẫn máy dev>` (sha256 `a87393c4bbe8892b`).
  - Chạy chính (rút lại đều 2.000 lần + xếp bừa 1.000 lần): `python th02_to_hop.py --iters 2000 --xep 1000` → `<đường dẫn máy dev>` và `<đường dẫn máy dev>`
  - Hoán vị ngày: `--null perm --iters 1000 --xep 0 --seed 777` → `<đường dẫn máy dev>` và `.json`
  - Độ nhạy mốc cắt: `--cutoff xo --iters 1000 --xep 500 --seed 4242` → `<đường dẫn máy dev>` và `.json`
- **Kiểm chéo chậm:** `<đường dẫn máy dev>` → `<đường dẫn máy dev>` (KHỚP HẾT) · `<đường dẫn máy dev>` → `<đường dẫn máy dev>` (KHỚP HẾT)
- **Độ nhạy phá hoà:** `<đường dẫn máy dev>` → `<đường dẫn máy dev>`
- **Trong / ngoài cửa sổ chọn:** `<đường dẫn máy dev>` → `<đường dẫn máy dev>`
- **Bảng gọn, có từng miền:** `<đường dẫn máy dev>` → `<đường dẫn máy dev>`
- **Kiểm thêm khi kết quả ngẫu nhiên** (Spearman trung bình, z theo miền, tiêu chí ĐẠT đủ ba điều kiện, mức lợi thế phát hiện được): `<đường dẫn máy dev>` → `<đường dẫn máy dev>` và mảng thô `<đường dẫn máy dev>`

Tôi đã tái dùng thước và bộ lọc của `_v11212_tong_ket.py` và `docs/tong_ket_20261129/phuong_phap/pp03_dump.py` / `pp04_tinh.py`, có một điểm sửa: các bộ chọn xếp hạng bằng điểm số nguyên chính xác. Lần chạy đầu dùng số thực khiến hoà bị phá theo sai số làm tròn, kiểm chéo đã bắt được lỗi này và đã sửa trước khi chạy mô phỏng.
