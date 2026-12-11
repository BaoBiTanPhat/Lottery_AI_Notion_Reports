# V11340 — Rạng sáng 12/12: owner «combo super thì sao … total xếp hạng hàng tuần hay hàng ngày hàng tháng … còn phương pháp total nào tăng final lên không?» — combo-super xếp hạng 7 model MỖI NGÀY theo (2 × bạch thủ 7 ngày + bạch thủ 30 ngày)/3, chọn top-3 (≥ 1 ML · ≥ 1 AI), tự gắn nhãn SKIP nên phiếu của nó trong FINAL rất nhẹ; FINAL tính lại trọng số MỖI NGÀY theo bạch thủ 30 ngày trượt; so 8 cách tính total khai TRƯỚC khi chạy, chấm bằng tiền 133 ngày: 0/21 phép so ra khỏi dải ngẫu nhiên, cách nào «thắng» một nửa đều không giữ ở nửa kia (12/12/2026)

> Phiên: 12/12/2026 01:10 → 01:23 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (DB + nhật ký máy chủ chỉ đọc · đọc mã đang phục vụ · tính lại trên điểm đã lưu). Không sửa mã, không đổi số / chấm / quyền / giao diện, không gọi AI, không thêm luật (QD-085 G1).

## 1. Tóm tắt

- **Combo-super:**
  - mỗi ngày, mỗi miền, chấm 7 model (4 ML + 3 AI) bằng **(2 × tỉ lệ bạch thủ 7 ngày + tỉ lệ bạch thủ 30 ngày) / 3** (`combo_super.py:400-436`); model đủ ≥ 5 lượt trong 7 ngày xếp trước; lấy **top-3**, bắt buộc có ≥ 1 ML và ≥ 1 AI (`:1440-1475`); gộp câu trả lời chính thức đã lưu của 3 model đó qua các lớp PHASE 6 · Knowledge Weights · lọc nóng/lạnh (FU-524);
  - 05 → 11/12 nó chọn phần lớn **2 ML + 1 AI** (vd 11/12 MN: meta-learning · lstm · claude; 11/12 MT: random-forest · gemini · gpt-oss);
  - nó gần như luôn tự gắn nhãn **SKIP** và strength 3–5 ⇒ trong FINAL phiếu của nó chỉ ×0,7 × 0,3–0,5 ⇒ **nặng ~0,03**, thuộc nhóm phiếu nhẹ nhất. 11/12 MN combo-super chọn đúng 78 (trúng) nhưng chỉ góp 0,0318.
- **Total xếp hạng theo nhịp nào:**
  - **FINAL: mỗi ngày, mỗi miền**, lúc dựng FINAL — trọng số = tỉ lệ bạch thủ **30 ngày gần nhất** của từng model (cửa sổ trượt, tính lại mỗi ngày); cổng loại MN 15% · MT 14% (30 ngày), MB tắt.
  - **Combo-super: mỗi ngày, mỗi miền** — 7 ngày (nặng gấp đôi) + 30 ngày.
  - **Knowledge Weights (trong combo): theo tuần.** Không có xếp hạng theo tháng.
- **Còn cách tính total nào làm FINAL trúng hơn? — Đo 8 cách, không cách nào:**
  - khai 8 cách TRƯỚC khi chạy: R0 FINAL đang dùng · R1 10 phiếu bằng nhau · R2 đa số 3 AI · R3 đa số 4 ML · R4 combo-super · R5 model tốt nhất 30 ngày trước (không nhìn trước) · R6 FINAL bỏ đếm lặp · R7 FINAL sửa nhãn CHOT_1_SO;
  - chấm bằng **tiền thật** (thước G6 bạch thủ) 01/08 → 11/12, so dải chọn ngẫu nhiên: **0/21 phép so có |z| > 2** (không có cách nào hơn may rủi; kể cả có cách tốt hơn thật thì 21 phép so vẫn kỳ vọng ~1 phép vượt 2 do may);
  - cách nào trông «lời» đều không giữ qua hai nửa: MB R5 +39,8tr (nửa đầu −8,2tr · nửa sau +48,0tr); MT R1 +32,7tr (−14,6tr · +47,3tr); MT R5 lên **+77tr giữa tháng 10 rồi rơi về +6tr**; MN R6 +27,0tr — bỏ 2 ngày lời đậm nhất chỉ còn +3,0tr;
  - FINAL đang dùng (R0) nằm giữa nhóm: MN −18,5tr · MT −26,1tr · MB +21,4tr — đều trong dải ngẫu nhiên.

> ⚠ **ĐÍNH CHÍNH RL-118 — ba chỗ ở mục 1 nói quá (V11342, 12/12/2026):** (i) «chấm bằng tiền thật» sai chữ — tiền ở đây là tiền GIẢ ĐỊNH theo thước G6 bạch thủ trên phiếu đã lưu, không phải tiền đã chơi. (ii) «khai 8 cách TRƯỚC khi chạy»: danh sách viết trong đầu tệp trước lượt chạy nhưng SAU khi đã xem dữ liệu nhiều phiên (V11330 → V11339) ⇒ KHÔNG phải đăng ký trước theo PRJ-EXPERIMENT-GATE. (iii) «Đo 8 cách, không cách nào» và «không có cách nào hơn may rủi» kết luận quá dữ liệu: 8 cách được chấm trên số ngày khác nhau (R6 · R7 trượt bước 0 ở 19 miền-ngày). So cặp với FINAL trên CÙNG tập ngày (MN 106 · MT 117 · MB 118): 1/21 phép có |z| > 1,96 (MT R1 10 phiếu ngang nhau +58,8tr, z +2,09, KTC95 [+0,009; +0,197] nháy/ngày), 0/21 qua ngưỡng Bonferroni |z| > 3,04; khoảng tin cậy rộng (cỡ ±0,1 nháy/ngày ≈ ±0,49tr/ngày). Đúng chữ là «CHƯA PHÂN BIỆT ĐƯỢC với FINAL» (RM-04), không phải «không có cách nào hơn». Không quyết định nào của anh dựa trên câu này (V11341 câu 8 đề xuất giữ QD-087 — giữ nguyên, nhưng căn cứ đúng chữ là «chưa phân biệt được»). Chi tiết: `so_cap_cach_total_1212_out.txt` · REPORT_V11342 mục 3 · sổ rút lại (kho riêng) RL-118.

## 2. Owner yêu cầu gì (nguyên văn)

- 12/12/2026 ~01:10: *"Vậy combo super thì sao? nó trộn giữa AI và ML bị sếp hạng như thế nào mà total  lại vẫn chọn ML, total được xếp hạng hàng tuần hay hàng ngày hàng tháng như thế nào em xem kỹ lại còn phương pháp total nào tăng final lên không em?"*
- Câu trước (V11339): 12/12 ~00:54 *"May rủi ah? Sao các model AI dự đoán chuẩn nhiều hit ko lấy , total cách gì ? …"*

## 3. Đào bới / phát hiện

1. **Mã combo-super** (`combo_super.py`, bản đang phục vụ): `_cham_diem_du_tuyen` (`:400-436`) — điểm = (2 × bạch thủ 7 ngày + bạch thủ 30 ngày)/3, thiếu một cửa sổ thì lấy cửa sổ còn lại, nhóm < 5 lượt / 7 ngày chỉ để bù; `run_combo_super` (`:1440-1475`) — top-3 trong các model đã có câu trả lời chính thức, ép ≥ 1 ML + ≥ 1 AI; gộp câu trả lời đã lưu (không gọi AI, không chạy lại ML — V11222).
2. **Combo-super chọn model nào 05 → 11/12** (nhật ký dịch vụ «🏆 Selected», `chi_thi_1212/so_cach_total_1212.py`): MN meta-learning 7/7 ngày · xgboost 5/7 · lstm 2/7, AI đúng 1 model/ngày (gpt-oss 4 · gemini 2 · claude 1); MT random-forest 7/7, AI 1 model/ngày trừ 11/12 có 2 (gemini · gpt-oss); MB xgboost 7/7 · random-forest 6/7, claude đứng đầu 08 · 09 · 11/12, 11/12 có 2 AI (claude · gemini).
3. **Phiếu combo-super trong FINAL:** nhãn SKIP ⇒ ×0,7 (hoặc ×0,4); strength 3,0–5,5 (V11339 mục A); 11/12 MN = 0,108 × 0,42 × 0,7 = 0,0318.
4. **So 8 cách tính total** (`chi_thi_1212/so_cach_total_1212.py`, danh sách khai trong đầu tệp trước khi chạy; dòng dự đoán tạo trước giờ FINAL; xếp hạng model chỉ dùng ngày TRƯỚC; R6 · R7 tính lại từ `score_breakdown` đã lưu, chỉ ngày qua bước 0 — 380 đạt · 19 trượt):

   | cả 01/08 → 11/12 (tiền · z) | MN | MT | MB |
   |---|---|---|---|
   | R0 FINAL đang dùng | 61/133 · −18,5tr · z −0,26 | 46/133 · −26,1tr · z −0,55 | 38/133 · +21,4tr · z +0,85 |
   | R1 10 phiếu bằng nhau | 65/133 · −13,6tr · −0,14 | 54/133 · +32,7tr · +1,04 | 31/133 · −17,9tr · −0,49 |
   | R2 đa số 3 AI | 57/133 · −18,5tr · −0,26 | 51/132 · +19,8tr · +0,69 | 33/133 · −8,1tr · −0,15 |
   | R3 đa số 4 ML | 57/133 · −38,1tr · −0,72 | 45/133 · −31,0tr · −0,68 | 27/133 · −37,5tr · −1,16 |
   | R4 combo-super | 58/128 · −9,9tr · −0,06 | 48/127 · −18,4tr · −0,35 | 31/129 · −7,5tr · −0,14 |
   | R5 model tốt nhất 30 ngày | 49/123 · −48,5tr · −1,02 | 44/123 · +6,2tr · +0,32 | 35/123 · +39,8tr · +1,53 |
   | R6 FINAL bỏ đếm lặp | 57/116 · +27,0tr · +0,85 | 49/133 · −11,4tr · −0,15 | 32/131 · −5,3tr · −0,06 |
   | R7 FINAL sửa nhãn | 52/116 · −17,1tr · −0,27 | 46/133 · −26,1tr · −0,55 | 38/131 · +24,1tr · +0,95 |

   - Hai nửa (01/08 → 25/09 · 26/09 → 11/12) và giải phẫu tiền (bỏ 1 · 2 ngày lời đậm nhất): `so_cach_total_1212_out.txt` · `bieu_do_cach_total_1212_giai_phau_out.txt`.
   - Biểu đồ tiền cộng dồn + dải ngẫu nhiên ±1 · ±2 độ lệch: `chi_thi_1212/bieu_do_cach_total_1212.png`.

## 4. Hướng xử lý và vì sao chọn

- **Không đề xuất đổi cách tính total để «trúng hơn»:** 8 cách đã đo không cách nào ra khỏi dải may rủi; chọn cách đang «thắng» trong mẫu (MB R5 · MT R1 · MN R6) là chọn theo may — đúng bẫy MT R5 (+77tr rồi rơi về +6tr). Khớp kết luận kiểm nguồn 2020–2026 (V11212) và QD-085 G1.
- Hai lựa chọn ở V11339 (sửa nhãn CHOT_1_SO · cân lại phiếu AI/ML) vẫn là lựa chọn **cho đúng / cân bằng**, không phải đòn bẩy tiền: đo ở đây R7 ≈ R0, R6 lời MN nhưng lỗ MT · MB.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| so 8 cách tính total | — | `chi_thi_1212/so_cach_total_1212.py` (mới, chỉ đọc, khai cách trước khi chạy) | V11340 | `SO_CACH_TOTAL=XONG` · 0/21 |
| biểu đồ + giải phẫu tiền | — | `chi_thi_1212/bieu_do_cach_total_1212.py` → `.png` + `_giai_phau_out.txt` | V11340 | xem ảnh |
| mã · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Khai danh sách cách TRƯỚC khi chạy (đầu tệp `so_cach_total_1212.py`), không thêm / bớt sau khi thấy số; báo đủ 21 phép so + hai nửa + giải phẫu (PRJ-SELECTION-WINDOW · RM-03).
- Không nhìn trước: dòng dự đoán tạo trước giờ FINAL; xếp hạng model dùng ngày TRƯỚC; R6 · R7 chỉ ngày qua bước 0 (380/399).
- Tiền + dải ngẫu nhiên tính theo số đuôi thật từng ngày (RM-18).
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Dải ngẫu nhiên trên biểu đồ bản đầu giả định cố định 54 đuôi/ngày ⇒ sửa theo số đuôi thật từng ngày (suy từ kỳ vọng đã lưu) rồi vẽ lại. Bảng số (z) vốn đã tính đúng từ đầu.

## 8. Gỡ về

- Chỉ đọc ⇒ không có gì để gỡ trên máy chủ. Tài liệu: `git revert` commit V11340.

## 9. Theo dõi tiếp

- Không mở việc mới. Lựa chọn V11339 (giữ / sửa nhãn CHOT_1_SO / cân lại phiếu) vẫn chờ anh — FU-531. Vẫn chờ: FU-539 (hạn hôm nay) · FU-524 · FU-541 · FU-542 · FU-496 · quá hạn FU-462 · FU-500.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 12/12 ~01:10 «… combo super thì sao … total được xếp hạng hàng tuần hay hàng ngày hàng tháng … còn phương pháp total nào tăng final lên không em?» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | combo-super: (2 × BT7 + BT30)/3 mỗi ngày, top-3 ≥ 1 ML ≥ 1 AI, nhãn SKIP ⇒ phiếu ~0,03; FINAL: BT 30 ngày trượt mỗi ngày; 8 cách total 133 ngày: 0/21 ngoài dải ngẫu nhiên | `evidence/so_cach_total_1212_out.txt` · `evidence/bieu_do_cach_total_1212_giai_phau_out.txt` · `evidence/bieu_do_cach_total_1212.png` |
| `DOC_SAID` | CLAUDE.md §59: «Ứng viên 4 ML + 3 AI … điểm trộn hai cửa sổ (2×7 ngày + 30 ngày)/3 … top-3 toàn bảng, bảo đảm ≥1 ML và ≥1 AI … tính lại mỗi ngày, riêng từng miền» = `CODE_DID` (khớp) | `CLAUDE.md §59` |

> ⚠ **ĐÍNH CHÍNH RL-118 (V11342, 12/12/2026):** dòng dưới ghi «(khai trước, tiền thật 133 ngày)» — đúng là: 8 cách viết trước lượt chạy nhưng sau khi đã xem dữ liệu (không phải đăng ký trước); tiền GIẢ ĐỊNH theo thước G6, không phải tiền đã chơi; so cặp cùng tập ngày: chưa phân biệt được với FINAL (1/21 |z| > 1,96 · 0/21 qua Bonferroni). Xem ghi chú RL-118 ở mục 1.

TanPhatAI cần làm: ghi V11340 — combo-super xếp hạng mỗi ngày (2 × BT 7 ngày + BT 30 ngày)/3, top-3 ≥ 1 ML ≥ 1 AI, tự gắn SKIP nên phiếu trong FINAL ~0,03; FINAL tính trọng số mỗi ngày theo BT 30 ngày trượt; KW theo tuần; không có xếp hạng tháng. So 8 cách tính total (khai trước, tiền thật 133 ngày): 0/21 ngoài dải ngẫu nhiên, không cách nào giữ được qua hai nửa ⇒ không đề xuất đổi để «trúng hơn». Lựa chọn V11339 vẫn chờ anh (FU-531). Mã đi trước tài liệu: không.
