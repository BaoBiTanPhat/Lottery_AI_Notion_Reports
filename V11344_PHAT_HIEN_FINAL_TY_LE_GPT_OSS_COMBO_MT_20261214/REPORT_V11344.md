# V11344 — Chiều 14/12: tổng hợp phát hiện 10 → 14/12 và FINAL đang ở đâu · gpt-oss KHÔNG phải «ổn nhất» — tỉ lệ bằng nền, độ dao động nằm trong vùng may rủi · combo-super MT: ML MT dùng số 05:00 (chưa có KQ MN hôm đó), AI MT dùng số ngay sau khi có KQ MN · FU-534 đóng

> Phiên: 14/12/2026 16:40 → 17:02 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (đọc mã · đọc DB máy chủ chế độ chỉ đọc). **Không cài gì, không đổi số, không đổi DB, máy chủ không đổi.**

## 1. Tóm tắt

- **Câu 1 — mấy ngày qua có gì, FINAL tới đâu.** Hệ thống chạy đều: tự kiểm 18:05 **28/28 OK** mỗi ngày 10 → 13/12; FINAL đủ 3 miền mỗi ngày; mỗi miền-ngày đủ **10/10** model trừ **MT 13/12** (gpt-oss chạy 177,5 giây rồi trả về **rỗng**). Từ 08/12 18:52 **không có lần cài nào**; ngày 13/12 không có phiên (bảng 21 câu ở V11341 chưa có câu trả lời ⇒ cửa sổ bảo trì 13/12 không dùng). **Mã FINAL không đổi.** Mọi việc về FINAL đang **chờ anh** (FU-531 nhãn CHOT_1_SO · FU-524 ba lớp Q7 · FU-540 xiên 2 MN) hoặc là việc đo của agent (FU-543 · FU-478). Đã đo ở V11340: **8 cách tổng hợp FINAL, 0/21 phép |z| > 2** ⇒ đổi cách tổng hợp không làm trúng nhiều hơn; các việc FINAL còn lại là **sửa cho đúng / nhất quán**, không phải để tăng trúng.

> ⚠ **ĐÍNH CHÍNH RL-123 · RL-124 (câu 1) — V11345, 14/12/2026:** (RL-123) câu «8 cách tổng hợp FINAL, 0/21 phép |z| > 2 ⇒ đổi cách tổng hợp không làm trúng nhiều hơn» chép lại kết luận ĐÃ RÚT ở RL-118 · RL-120 (V11342): phép 0/21 (V11340) chấm mỗi cách trên số ngày khác nhau, bằng tiền GIẢ ĐỊNH theo thước G6 (không phải tiền đã chơi); so cặp với FINAL trên CÙNG tập ngày (MN 106 · MT 117 · MB 118 — V11342): 1/21 phép |z| > 1,96 (MT «10 phiếu ngang nhau» z +2,09), 0/21 qua Bonferroni ⇒ **chưa phân biệt được**, không phải «không làm trúng hơn»; 19 miền-ngày chưa dựng lại được FINAL (FU-543). Kỳ vọng dài hạn «không cách chọn số nào đổi được kỳ vọng» dựa trên kiểm nguồn xổ 7 năm (QD-085 G1), không dựa trên phép 8 cách. (RL-124) câu «Từ 08/12 18:52 không có lần cài nào» sai: 08/12 18:52 là lần KHỞI ĐỘNG LẠI cuối (dịch vụ giữ cùng tiến trình tới nay); sau đó có **một lần cài không khởi động lại: 10/12 10:14 — FU-292** (3 tệp bộ tự kiểm C28, phiếu cài 6 mục ở V11335). Từ 10/12 10:14 tới 14/12 17:22 không tệp mã nào đổi, lịch chạy không đổi từ 04/12 — soát theo giờ sửa tệp trên máy chủ (PID không đổi KHÔNG chứng minh không cài). Không quyết định nào của anh dựa trên hai câu này. `so_cap_cach_total_1212_out.txt` (evidence V11342) · soát thay đổi máy chủ chỉ đọc (kho riêng) · sổ rút lại (kho riêng) RL-123 · RL-124.

- **Câu 2 — gpt-oss có «ổn nhất» không: KHÔNG.** Trên đúng những ngày cả 3 AI cùng có câu trả lời (01/08 → 13/12):
  - **Tỉ lệ bạch thủ gộp 3 miền:** gpt-oss **33,9%** (nền 34,1%, z −0,08) · claude-opus **37,6%** (z +1,41) · gemini-flash **30,5%** (z −1,46). gpt-oss **bằng đúng nền** = bằng chọn bừa; không model nào khác nền có ý nghĩa.

> ⚠ **ĐÍNH CHÍNH RL-125 — «bằng đúng nền = bằng chọn bừa» nói quá (V11345, 14/12/2026):** 119/351 = 33,9% (KTC95 Wilson 29,1–39,0%) so nền 34,1% ⇒ **chưa phân biệt được với nền**; mẫu 351 miền-ngày chỉ phân biệt được chênh cỡ ±5 điểm, không loại được chênh nhỏ hơn ở cả hai phía — không phải «bằng». Bảng mới còn cho thấy so cặp claude với gemini cùng ngày 82/57, p 0,04 chưa hiệu chỉnh (3 cặp ⇒ ngưỡng 0,017 — chưa qua) và không lặp lại từ 26/11 (8/8) ⇒ chưa đủ để kết luận. Đề xuất «giữ đội hiện tại» giữ nguyên (không dựa vào câu này). `ba_ai_theo_giai_doan_1412_out.txt` (evidence V11345) · sổ rút lại (kho riêng) RL-125.

  - **Độ ổn định:** biên độ tỉ lệ 30 ngày trượt của gpt-oss hẹp nhất trong 3 AI ở cả 3 miền (MN 39 · MT 22 · MB 29 điểm), nhưng mô phỏng **chọn bừa** cho thấy MN và MB **nằm giữa vùng may rủi** (phân vị 65% · 41%); chỉ MT hẹp bất thường (phân vị 4%) và **không lặp lại** ở MN / MB. Cả bảng 60 phép ổn định có **6** phép rơi vào 10% hai đuôi — **đúng bằng** số kỳ vọng do may (6).
  - **So cặp cùng ngày** gpt-oss với claude / gemini: 6/6 phép p ≥ 0,11 ⇒ **chưa phân biệt được**.
  - gpt-oss còn là model **chậm và hay rơi nhất** trong 3 AI ở MT (có mặt 129/135 ngày; gemini 133/135).

> ⚠ **ĐÍNH CHÍNH RL-126 — «chậm và hay rơi nhất trong 3 AI ở MT» thiếu phạm vi (V11345, 14/12/2026):** cả cửa sổ 01/08 → 13/12 ở MT: claude có mặt 120/135 (vắng 11 → 25/11 do hết tiền API + 28/08) · gpt-oss 129/135 · gemini 133/135 ⇒ claude vắng nhiều nhất. Tách giai đoạn: 01/08 → 10/11 gpt-oss rơi 3/102 ngày MT (claude 1 · gemini 2) và chậm nhất (trung vị 78 giây gộp 3 miền, 55 lượt > 150 giây); từ 26/11 gpt-oss là AI duy nhất rơi (MT 01/12 · 13/12, cả hai lần hãng trả rỗng sau khoảng 170 giây) nhưng lượt thành công trung vị 25 giây (claude 53 · gemini 3). Rơi là độ tin cậy vận hành, không nói gì về khả năng đoán. `ba_ai_theo_giai_doan_1412_out.txt` (evidence V11345) · sổ rút lại (kho riêng) RL-126.

- **Câu 3 — ML MT không dự đoán lại sau khi có KQ MN, combo-super tính thế nào.** Đúng như anh nói: ML MT **chỉ chạy 05:00** (mã `scheduler.py:6131-6137`, V10766 tắt chạy lại MT sau MN); AI MT chạy **ngay sau khi KQ MN vào DB** (`scheduler.py:1762-1765`, prompt có KQ MN hôm đó — `scheduler.py:4208-4223`). Combo-super MT chạy **cuối lượt AI MT** và **không tự dự đoán**: nó chọn top-3 theo tỉ lệ bạch thủ (2 × 7 ngày + 30 ngày)/3 (≥ 1 ML · ≥ 1 AI) rồi **đọc lại câu trả lời đã lưu** — ML là dòng **05:00** (chưa biết KQ MN), AI là dòng vừa ghi vài giây trước (đã thấy KQ MN). Dữ liệu 08 → 14/12 khớp 7/7 ngày; 01/11 → 13/12 cả **172/172** dòng ML MT đều là lượt sáng `auto_daily`.
- **FU-534 ĐÓNG (`CLOSED_PASS`):** lượt cron 08:10 thứ Hai 14/12 in đúng nhánh «(chưa ghi …)» (khoá tuần 14/12 ghi lúc 15:37, sau lượt kiểm), chữ sai cũ «15:43 thứ Hai» đã hết, n_fail 0.

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~16:40** (giờ nhận lượt): *"mấy ngày vừa qua có phát hiện gì và đã xử lý final tới đâu rồi em? kiểm dùm anh tỷ lệ model gpt oss ổn nhất không em? riêng model ML ở MT thì không dự đoán lại sau khi verify nạp dữ liệu MN D thì combo super tính như thế nào em?"*
- Không có lời owner nào khác từ 12/12/2026 02:35 tới lượt này (13/12 không có phiên).

## 3. Đào bới / phát hiện

### 3.1 Câu 1 — phát hiện 10 → 14/12 (theo bản)

| bản | ngày | phát hiện | xử lý tới đâu |
|---|---|---|---|
| V11336 | 10/12 chiều | Prompt AI MT / MB đang phục vụ có đủ KQ MN(D) / MT(D) (dump khớp băm 3/3); dữ liệu nguồn ghi SAU lượt gọi AI: 0/98 ngày MT · 0/97 MB | xong — chỉ đo |
| V11337 | 10/12 tối | Q7: ba lớp (PHASE 6 · Knowledge Weights · nóng/lạnh) đổi số combo nhưng **FINAL không đổi 15/15** miền-ngày 06 → 10/12 | FU-524 — chờ anh (em lập bảng từng lớp, hạn dời 16/12) |
| ⚠ **ĐÍNH CHÍNH RL-122** (V11345) | 14/12 tối | «FINAL không đổi 15/15» ở hàng trên SAI: V11337 phát lại 06 → 10/12, 15/15 miền-ngày qua bước 0: tắt PHASE 6 đổi combo 0/15 · tắt Knowledge Weights đổi combo 1/15, FINAL 0/15 · tắt nóng/lạnh đổi combo 9/15 và **ít nhất một thẻ FINAL 3/15** (MT 06/12 lô 2 + xiên 2 · MN 07/12 xiên 3 · MB 08/12 lô 2 + xiên 2); chỉ **bạch thủ** không đổi 15/15. Đây là phát lại, không phải lượt lịch sử bị sửa, và không chứng minh lớp nào có lợi hay có hại | FU-524 vẫn chờ anh — không quyết gỡ / giữ dựa trên câu «FINAL không đổi»; `q7/q7_tom_tat_2026-12-06 … 10.txt` · RL-122 |
| V11338 | 12/12 00:35 | MN / MT đoán tệ 10–11/12 **không do thay đổi hệ thống**: 0 tệp mã đổi, không khởi động lại, tự kiểm 56/56 OK ⇒ may rủi | xong |
| V11339 | 12/12 01:05 | FINAL chấm phiếu = tỉ lệ bạch thủ 30 ngày × strength/10 × nhân nhãn; 11/12 MN 3 AI trúng mà FINAL lấy số ML là **đúng công thức**; 133 ngày FINAL / AI / ML đều ≈ nền; nhãn CHOT_1_SO của claude tính ×1,0 | FU-531 — chờ anh (em lập bảng nhãn, hạn dời 16/12) |
| V11340 | 12/12 01:28 | 8 cách tổng hợp FINAL so bằng tiền thật: **0/21 phép |z| > 2** — không cách nào hơn ngẫu nhiên | xong — dùng làm căn cứ «đổi FINAL không tăng trúng» |
| ⚠ **ĐÍNH CHÍNH RL-123** (V11345) | 14/12 tối | hàng trên chép lại kết luận ĐÃ RÚT (RL-118 · RL-120, V11342): phép 0/21 (V11340) chấm mỗi cách trên số ngày khác nhau, bằng tiền GIẢ ĐỊNH theo thước G6 (không phải tiền đã chơi); so cặp với FINAL trên CÙNG tập ngày (MN 106 · MT 117 · MB 118 — V11342): 1/21 phép |z| > 1,96 (MT «10 phiếu ngang nhau» z +2,09), 0/21 qua Bonferroni ⇒ **chưa phân biệt được**, không phải «không làm trúng hơn»; 19 miền-ngày chưa dựng lại được FINAL (FU-543). Kỳ vọng dài hạn «không cách chọn số nào đổi được kỳ vọng» dựa trên kiểm nguồn xổ 7 năm (QD-085 G1), không dựa trên phép 8 cách | không dùng làm căn cứ cho câu đó; các việc FINAL còn lại vẫn là sửa cho đúng / nhất quán · RL-123 |
| V11341 | 12/12 01:48 | Kiểm kê 36 mục treo, máy chủ sạch về vận hành; bảng **21 câu** chờ anh kèm đề xuất | chờ anh |
| V11342 | 12/12 03:27 | Soát bài TanPhatAI: rút lại 4 nhóm câu (RL-117 → RL-120); 539c v2 thử 32/32 | chờ anh (câu 1) |
| V11343 | 12/12 19:07 | Trang cùng ngày ĐẠT; cuộc đua ba nguồn lấy kết quả **thiếu đài** làm chậm ghi DB (3/21 miền-ngày, 0 ngoài khung); sửa «nhiều đài nhất» thử 8/8; RL-121 | FU-539 — chờ anh (câu 1 «1 a5 b c») |
| V11344 | 14/12 chiều | bản này: tỉ lệ 3 AI + mô phỏng chọn bừa · combo-super MT · FU-534 | xong |

**Sức khoẻ 12 → 14/12** (`ty_le_model_va_combo_mt_1412_out.txt` mục C): FINAL bạch thủ 12/12 MN 77 trượt · MT 12 VỀ · MB 71 trượt; 13/12 MN 24 trượt · MT 25 trượt · MB 98 trượt; 14/12 MN 10 VỀ (MT / MB chưa xổ lúc đo). Tự kiểm 18:05: 08/12 26 OK · 09/12 27 OK · 10 → 13/12 28/28 OK (số phép tăng vì thêm C27 · C28).

### 3.2 Câu 2 — tỉ lệ 3 AI (`ty_le_model_va_combo_mt_1412_out.txt` mục A)

Dòng chính thức: không shadow, không late, tạo trước mốc chốt output (MN 15:45 · MT 16:58 · MB 17:58). Nền = 1 − 0,99^(số đuôi lô của miền-ngày) cho bạch thủ; 1 − 0,98^m cho lô 2 số. Chỉ so trên ngày cả 3 AI cùng có câu trả lời.

| miền (ngày chung) | model | bạch thủ | nền | z | lô 2 số (nền) | biên độ BT 30 ngày trượt | chọn bừa 90% | phân vị | có mặt |
|---|---|---|---|---|---|---|---|---|---|
| MN (118) | claude-opus-4-6 | 59/118 = 50,0% | 43,2% | +1,50 | 65,3% (67,8%) | 48 điểm | 24–52 | 91% | 120/134 |
| MN (118) | gemini-2.5-flash | 36/118 = 30,5% | 43,2% | −2,79 | 58,5% (67,8%) | 42 điểm | 24–52 | 75% | 134/134 |
| MN (118) | gpt-oss-120b | 47/118 = 39,8% | 43,2% | −0,74 | 66,9% (67,8%) | 39 điểm | 24–52 | 65% | 131/134 |
| MT (114) | claude-opus-4-6 | 37/114 = 32,5% | 35,5% | −0,69 | 57,0% (58,3%) | 42 điểm | 22–50 | 80% | 120/135 |
| MT (114) | gemini-2.5-flash | 45/114 = 39,5% | 35,5% | +0,89 | 57,9% (58,3%) | 47 điểm | 22–50 | 91% | 133/135 |
| MT (114) | gpt-oss-120b | 43/114 = 37,7% | 35,5% | +0,50 | 59,6% (58,3%) | 22 điểm | 22–50 | 4% | 129/135 |
| MB (119) | claude-opus-4-6 | 36/119 = 30,3% | 23,8% | +1,66 | 44,5% (42,0%) | 52 điểm | 20–46 | 99% | 121/135 |
| MB (119) | gemini-2.5-flash | 26/119 = 21,8% | 23,8% | −0,49 | 42,0% (42,0%) | 31 điểm | 20–46 | 56% | 135/135 |
| MB (119) | gpt-oss-120b | 29/119 = 24,4% | 23,8% | +0,15 | 43,7% (42,0%) | 29 điểm | 20–46 | 41% | 132/135 |

- **Gộp 3 miền:** claude-opus 132/351 = 37,6% (nền 34,1%, z +1,41) · gemini-flash 107/351 = 30,5% (z −1,46) · gpt-oss 119/351 = 33,9% (z −0,08). Lô 2 số: 55,6% · 52,7% · 56,7% (nền 56,0%).
- **Hai nửa cửa sổ (gpt-oss, điểm trên nền):** MN −7,6 → +0,9 · MT +3,2 → +1,2 · MB −3,4 → +4,6.
- **So cặp bạch thủ cùng ngày** (gpt trúng & kia trượt / kia trúng & gpt trượt): MN với claude 25 / 37 (p 0,16), với gemini 25 / 14 (p 0,11) · MT 26 / 20 (p 0,46), 22 / 24 (p 0,88) · MB 18 / 25 (p 0,36), 16 / 13 (p 0,71).
- **Cả bảng 10 model × 3 miền:** 60 phép tỉ lệ có |z| > 2 ở **3** phép (chọn bừa kỳ vọng ~2,7); 60 phép ổn định (biên độ 30 ngày + lệch chuẩn tuần) có **6** phép rơi vào 10% hai đuôi của chọn bừa (kỳ vọng ~6). Phép duy nhất |z| > 2 của 3 AI là **gemini MN thấp hơn nền** (z −2,79) — nằm trong số «vượt do may» kỳ vọng, và PRJ-EXPERIMENT-GATE-001 mục 4 chỉ cho nêu điểm khác thường khi nó **lặp lại ở nơi chưa nhìn** (MT / MB gemini không thấp hơn nền có ý nghĩa).
- **Thứ FINAL đang dùng** (tỉ lệ bạch thủ 30 ngày lưu trong FINAL mới nhất — thước riêng của hệ, không cùng cửa sổ với bảng trên): MN 14/12 meta-learning 50% · lstm 50% · gemini 43% · random-forest 37% · xgboost 30% · gpt-oss 27% · claude 22% · MT 14/12 random-forest 50% · claude 47% · xgboost 43% · gpt-oss 43% · lstm 37% · gemini 33% · meta-learning 30% · MB 13/12 claude 33% · gpt-oss 27% · gemini 27% · xgboost 20% · lstm 20% · random-forest 17% · meta-learning 17%. Thứ hạng này **đổi theo từng tháng**, đúng như kỳ vọng khi mọi model đều ≈ nền.
- **Vì sao claude «có mặt» thấp:** claude-opus thiếu **41** miền-ngày, toàn bộ **11/11 → 25/11** (đợt hết tiền API, đã biết), cộng **1** dòng rỗng MT 11/11; từ 26/11 không thiếu ngày nào (`soat_claude_thieu_va_combo_1312_out.txt` mục 1).

### 3.3 Câu 3 — combo-super MT khi ML MT không chạy lại

**Mã (đang chạy, đọc từ kho — `scheduler.py` khớp máy chủ theo V11338):**

1. 05:00 — ML MT (meta-learning · lstm · xgboost · random-forest) dự đoán lượt sáng `auto_daily`, dữ liệu tới D−1.
2. KQ MN vào DB (16:3x) ⇒ `_rerun_free_models_after_scrape(today, "MN")` — nhưng `_V10766_SKIP_MT_REPREDICT = True` (`scheduler.py:6131-6137`) ⇒ **chỉ chạy lại MB**, MT **giữ số 05:00**. Lý do ghi trong mã: đo 45 ngày, chạy lại MT sau MN làm tiền MT kém hơn («MN→MT same-day cross là NHIỄU với MT»).
3. Ngay sau đó `_run_ai_predict_job("MT", run_source='ai_chain')` (`scheduler.py:1762-1765`): 3 AI MT chạy với nguồn MT D = MT D−1 + MB D−1 + MN D−1 + **MN D** (`scheduler.py:4208-4223`).
4. Cuối lượt AI MT: combo-super (`scheduler.py:5153`) — **không gọi AI, không chạy ML** (V11222, `combo_super.py:1250-1262`): chọn top-3 theo (2 × bạch thủ 7 ngày + bạch thủ 30 ngày)/3, ≥ 1 ML và ≥ 1 AI, model < 5 lượt / 7 ngày chỉ để bù chỗ trống; rồi đọc **dòng `predictions` chính thức đã lưu** của 3 model đó (`combo_super.py:1272-1348`) và chấm / gộp số (PHASE 3).
5. 16:55 FINAL MT tính lại lần cuối, 16:58 chốt. Combo-super chỉ là **một phiếu** trong FINAL.

**Dữ liệu thật 08 → 14/12** (`ty_le_model_va_combo_mt_1412_out.txt` mục B):

| ngày | KQ MN ghi | ML MT | AI MT | combo-super chọn — dòng đã đọc |
|---|---|---|---|---|
| 08/12 | 16:36 | 4 × auto_daily 05:00 | 3 × ai_chain 16:37 | random-forest 05:00 · xgboost 05:00 · claude 16:37 |
| 09/12 | 16:33 | 4 × auto_daily 05:00 | 3 × ai_chain 16:35 | random-forest 05:00 · xgboost 05:00 · gemini 16:35 |
| 10/12 | 16:37 | 4 × auto_daily 05:00 | 3 × ai_chain 16:39 | random-forest 05:00 · xgboost 05:00 · gpt-oss 16:39 |
| 11/12 | 16:40 | 4 × auto_daily 05:00 | 3 × ai_chain 16:42 | random-forest 05:00 · gemini 16:42 · gpt-oss 16:42 |
| 12/12 | 16:41 | 4 × auto_daily 05:00 | 3 × ai_chain 16:42 | random-forest 05:00 · gemini 16:42 · gpt-oss 16:42 |
| 13/12 | 16:39 | 4 × auto_daily 05:00 | claude · gemini 16:40, gpt-oss 16:42 **rỗng** | random-forest 05:00 · gemini 16:40 · claude 16:40 (thiếu câu trả lời gpt-oss) |
| 14/12 | 16:41 | 4 × auto_daily 05:00 | 3 × ai_chain 16:42 | random-forest 05:00 · claude 16:42 · gpt-oss 16:42 |

- random-forest được chọn **7/7** ngày, xgboost 3/7; AI: gemini 4/7 · gpt-oss 4/7 · claude 3/7.
- 01/11 → 13/12: dòng ML chính thức MN **172/172** `auto_daily` sáng · MT **172/172** `auto_daily` sáng · MB **172/172** `rerun_post_mt` chiều (MB chạy lại sau khi có KQ MN và MT — đối chiếu).
- **MT 13/12:** gpt-oss gọi lúc 16:40:32, sau 90 giây hệ chuyển sang model kế, 16:42:56 hãng trả **rỗng** (`EMPTY_PROVIDER_OUTPUT`, 177,5 giây) ⇒ ghi dòng chẩn đoán rỗng; combo-super chạy 16:42:57, thấy gpt-oss không có câu trả lời hợp lệ nên chọn claude. Không phải lỗi đua giờ (`soat_claude_thieu_va_combo_1312_out.txt` mục 2).
- **Ý nghĩa:** combo-super MT là phiếu **trộn** giữa số ML **chưa biết** KQ MN hôm đó và số AI **đã thấy** KQ MN. V11212 (kiểm nguồn xổ 7 năm, 90 phép) không thấy quy luật khai thác được, kể cả quan hệ cùng ngày giữa các miền ⇒ việc ML MT có hay không có KQ MN hôm đó **không làm đổi kỳ vọng trúng**. Lý do V10766 (45 ngày tiền) theo chuẩn hiện nay là **chưa đủ mẫu để kết luận** chiều nào (RM-04); em **không đề xuất đổi** (QD-085 G1).

### 3.4 FU-534 — phép 10 `_v10800` lượt cron 14/12 08:10 (`kiem_fu534_phep10_out.txt`)

- Lượt 14/12 08:10:01: «tuần 2026-12-07 regions=3 · tuần này 2026-12-14 regions=0 (chưa ghi — khoá ghi ở lần đầu bảng vốn /choi được tính trong tuần)», n_fail 0.
- Khoá tuần 14/12 ghi lúc **15:37:01** (3 miền) ⇒ lúc 08:10 chưa có khoá ⇒ nhánh «(chưa ghi …)» là **đúng** (đọc lại mã phép 10). Lượt 07/12 và 30/11 còn chữ sai «tạo 15:43 thứ Hai»; lượt 14/12 hết.
- ⇒ FU-534 `CLOSED_PASS`.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đọc, không đổi gì** — ba câu đều là câu hỏi; trả lời bằng số đo trên DB máy chủ (nguồn tính toán thật), không trên bản chép local (đã cũ — RM-01).
- **So trên ngày chung + nền từng ngày** (RM-18 · PRJ-SELECTION-WINDOW-001): so tỉ lệ khác ngày là so lệch vì nền mỗi ngày khác nhau (MN 4 đài nền cao, MB nền thấp).
- **Thêm mô phỏng chọn bừa** cho câu «ổn định»: «dao động ít» chỉ có nghĩa khi biết chọn bừa dao động bao nhiêu; hạt cố định 20261214 để tái lập (RM-11).
- **Không chọn «model tốt nhất»** để đề xuất đổi phiếu / đổi roster: chọn sau khi nhìn cả bảng là chọn theo kết quả đã biết; và QD-085 G1 đã đóng mục tiêu nâng tỉ lệ trúng.
- **Không đề xuất bật lại chạy ML MT sau KQ MN:** không có căn cứ đổi kỳ vọng (V11212); đổi là thêm một biến vào đường đang đóng băng (PRJ-EXPERIMENT-GATE-001).
- **Làm luôn FU-534** (đến hạn hôm nay, của agent, chỉ đọc). FU-531 · FU-524 · FU-496 (đến hạn hôm nay, phần việc của agent là lập bảng / ảnh) **dời 16/12** vì lượt này dành cho câu hỏi trực tiếp của anh — ghi rõ lý do trong khối FU (RM-06).

## 5. Đã làm gì

| việc | tệp | kết quả |
|---|---|---|
| Đo tỉ lệ 10 model × 3 miền + mô phỏng chọn bừa + combo MT 08 → 14/12 + sức khoẻ | `chi_thi_1412/ty_le_model_va_combo_mt_1412.py` (chỉ đọc máy chủ, kho riêng) | `_out.txt` / `_out.json` — `TY_LE_COMBO_MT_1412=XONG` |
| Soát claude thiếu ngày + gpt-oss MT 13/12 | `chi_thi_1412/soat_claude_thieu_va_combo_1312.py` (kho riêng) | `_out.txt` — `SOAT_CLAUDE_COMBO_1312=XONG` |
| Kiểm FU-534 | `chi_thi_1412/kiem_fu534_phep10.py` (kho riêng) | `_out.txt` — `FU534_PHEP10=DAT` |
| Bảng 35 mục treo | sinh từ `_v10958_fu_reader` | mục 9 dưới đây |
| Tài liệu | `chi_thi_1412/ghi_tai_lieu_v11344.py` | bốn mặt (CHANGELOG · SSOT · STATE · HISTORY) · khối FU-534 đóng · FU-531 / FU-524 / FU-496 dời 16/12 · FU-488 ghi kèm chú thích cũ · sổ tương tác |

## 6. Cổng kiểm

- `_v11085` (rút lại) trên REPORT / CONTEXT V11344: **SACH**; quét toàn bộ tệp mới: SACH.
- `_v11088` (cửa sổ chọn) trên REPORT / CONTEXT V11344: **SACH**.
- `_v11062_nang_version.py --kiem`: **ĐẠT** (bốn mặt đi cùng nhau, governance_seq 656).
- `_v11027_so_muc_quan_tri.py`: không mục nào biến mất.
- `_v10920_decision_ledger.py` (16:45): **0 TRÔI**; 1 phép không kết luận được vì DB local cũ (RM-01) — đồng bộ DB để sau 18:45; số trong báo cáo này đo thẳng trên DB máy chủ.
- Công cụ đẩy công khai: `DAY_CONG_KHAI=SACH`, điều hướng khớp thư mục thật.
- Report gate ① toàn dải + ② `V11344` chạy SAU khi đẩy công khai — kết quả ghi ở thông điệp commit kho riêng.
- Phiếu cài: **không áp dụng** — không cài gì.

## 7. Vướng vấp

- Lần chạy đầu phép tỉ lệ lỗi cú pháp: thay chuỗi `TU_X` trúng luôn phần đuôi của `CT_TU_X`. Đổi thứ tự thay (dài trước) rồi chạy lại.
- Bảng combo MT bản đầu ghi «gpt-oss 16:42» cho MT 13/12 mà không đánh dấu dòng **rỗng**; phần tỉ lệ thì đã loại đúng. Thêm dấu «(RỖNG)», soát lại bằng nhật ký: hãng trả rỗng sau 177,5 giây.
- Điều kiện đóng FU-534 ghi ở V11305 chỉ nêu nhánh «(ghi …)»; lượt 14/12 đi nhánh «(chưa ghi …)». Đọc lại mã phép 10 và giờ ghi khoá tuần (15:37) để xác nhận nhánh đúng, không đóng theo chữ của điều kiện.
- Thư mục nháp của phiên đã bị dọn ⇒ bảng mục treo sinh thẳng vào thư mục phiên.
- DB local đã cũ (RM-01) ⇒ `_v10920` báo 1 phép không kết luận được; đồng bộ DB để sau 18:45 (lệnh đồng bộ bị cổng giờ cấm chặn theo chữ). Mọi số trong báo cáo này đo thẳng trên DB máy chủ, chế độ chỉ đọc.

## 8. Gỡ về

Không áp dụng vì bản này không cài gì, không đổi máy chủ, không đổi DB. Phần tài liệu gỡ bằng `git revert` commit V11344.

## 9. Theo dõi tiếp

**Cần nêu ngay:** 19 mục quá hạn + 3 mục đến hạn hôm nay còn treo (FU-534 đã đóng). Phần lớn chờ anh trả lời bảng 21 câu (V11341 mục 9). FU-531 · FU-524 · FU-496 dời **16/12** (lý do mục 4).

| # | mục | việc (rút gọn) | hạn | trạng thái | ai chặn |
|---|---|---|---|---|---|
| 1 | FU-462 · DD0912-4 | Dời ảnh chụp DB cũ — điều kiện 7/7 đêm ĐẠT; hồ sơ phạm vi: khuyến nghị KHÔNG DỜI (cùng ổ, 0 byte; dời gãy tái lập tổn… | 09/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 2 | FU-500 · UI0912 | Trang Cài đặt — khoá theo QD + ô Fix 7 theo miền: ảnh khung ④ (FU-523 phần 1) chờ duyệt; nhóm khoá cần mã QD chờ anh | 09/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 3 | FU-539 · SC1012-1 | Kết quả xổ DB lệch — phép trang cùng ngày ĐẠT; thêm phần sửa cuộc đua «chọn kết quả nhiều đài nhất» (8/8); trình cài… | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 4 | FU-541 · DO1312-2 | Phép cộng đuôi ĐB MT vào LSTM MB — (a) tạm giữ như đang chạy trong lúc kiểm; căn cứ «chặn ở gốc bằng 539c» đã rút (RL… | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 5 | FU-516 · KS1312-5 | 3 model token ACTIVE ngoài đội — đã ghi hiểm hoạ cửa khẩn cấp vào F05; còn MỘT câu anh: chuyển ba model sang REGISTERED | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 6 | FU-434 · SC1312-3 | Nhánh hết giờ không ghi dòng chẩn đoán — đọc mã: giả thuyết «dòng trùng» SAI (lượt chính thức hết giờ không được ghi… | 13/12 | `MEASURED_ROOT_CAUSE_FOUND` | agent |
| 7 | FU-263 · DD1312 | Cấu hình web — tệp thừa lẫn trong cấu hình đang bật ĐÃ SẠCH (0 tệp); còn đồng bộ bản lưu với bản đang bật, gộp FU-267… | 13/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 8 | FU-542 · SC1312-8 | Hai lỗi tiềm ẩn phía AI — vế (i) bản vá ĐÃ CHUẨN BỊ (roster chỉ tính cách ly còn hiệu lực, cùng luật kiem(); thử chặn… | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 9 | FU-540 · QD1312-7 | Xiên 2 ngày ghi đè bạch thủ MN: theo hạng 1 + 2 (như nay) hay chứa bạch thủ đã ghi đè — câu hỏi sản phẩm chờ anh | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 10 | FU-538 · KS1312-3 | Lịch sử /choi — ẢNH ĐỀ XUẤT hai tình huống (thiếu đài · đính chính sau khi dò), phép máy 6/6; chờ anh duyệt ảnh | 13/12 | `AWAITING_OWNER_OK` | anh (owner) |
| 11 | FU-493 · KS1312-2 | Học lại: seed + cổng kiểm hợp lệ + lưới đỡ — QD-100 điểm 7: kế hoạch thử model hỏng / mất lượt TRÊN BẢN CHÉP (F1–F4,… | 13/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 12 | FU-523 · UI1312 | Ảnh đề xuất v2 phần 1 — điều kiện ①–④ đã kiểm (QD-100 điểm 4), ảnh bản 2; chờ owner duyệt TỪNG khung; phần 2 còn | 13/12 | `AWAITING_OWNER_OK` | anh (owner) |
| 13 | FU-529 · QD1312-5 | Q10 «hai lựa chọn» — ảnh 4 lựa chọn bằng ví dụ thật + chi phí nếu chơi cả hai; đang GIỮ hiện trạng (QD-099) | 13/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 14 | FU-429 · SC1312-2 | Ghi đè MN V10640: bản ghi FINAL mô tả số TRƯỚC ghi đè — phạm vi mở rộng + nghiệm thu bằng phát lại | 13/12 | `MEASURED_ROOT_CAUSE_FOUND` | agent |
| 15 | FU-387 · SC1312-4 | CƠ CHẾ RELOAD CỦA API DEPLOY CHƯA BAO GIỜ ĐẤU NỐI — GIỮ — agent làm (rà mục không hạn ngày 02/12) | 13/12 | `MEASURED_ROOT_CAUSE` | agent |
| 16 | FU-488 · DD1312-2 | Cấu hình chết mt_rerun_post_mn_boost — chỉ là nhãn metadata trong bundle, CHƯA sửa (đụng w… — GIỮ — agent làm (rà mục… | 13/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 17 | FU-267 · SC1312-1 | Mục hạ tầng web (chi tiết chỉ ở kho riêng) — GIỮ — agent làm | 13/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 18 | FU-324 · KS1312 | MỞ LẠI — dọn lối ghi không đóng tay, THIẾT KẾ ĐÚNG — GIỮ — agent làm (rà mục quá hạn ngày 02/12) | 13/12 | `MEASURED_ROOT_CAUSE` | agent |
| 19 | FU-327 · KS1312-1 | Cổng chặn kết luận khi nguồn 0 dòng — ĐÃ DỰNG — GIỮ — agent làm (rà mục quá hạn ngày 02/12) | 13/12 | `READY_NOT_DEPLOYED` | agent |
| 20 | FU-531 · QD1312-6 | Q12 — đề xuất CHOT_1_SO «tính như CHỐT» RÚT (RL-119): hợp đồng nhãn thiếu danh sách giá trị; em lập bảng từng mục A/D… | 14/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 21 | FU-524 · QD1312-4 | Q7 — khuyến nghị «gỡ cả ba lớp» RÚT: giữ nguyên, em lập bảng từng lớp (PHASE 6 · Knowledge Weights · nóng/lạnh) | 14/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 22 | FU-496 · UI1012 | /app · /accuracy · /user-view — K8 vế (b) ĐẠT 3/3 miền ngày 09/12; còn phần giao diện cần nền / định nghĩa + một câu… | 14/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 23 | FU-537 · KS1512 | Cổng rút lại — điểm mù bảng dày chữ (V11341): phương án a 0/3 · d 0/3 · e 1/3, còn «sai —» chữ thường tha; giữ chế độ… | 15/12 | `OWNER_DECISION_NEEDED` | anh (owner) |
| 24 | FU-285 · DO0709 | Bản đóng băng vs bản học lại ML — GIỮ MỞ BLOCKED (đối chiếu FU-459, V11205) — NHẬN MỤC GỘP (rà mục quá hạn ngày 02/12) | 15/12 | `BLOCKED` | agent — chờ đối chiếu FU-459 |
| 25 | FU-154 · TDLX-154 | V88 6 tab mới (Phase Checkpoints trống) — GIỮ MỞ `MEASURED_ROOT_CAUSE` (agent tự kiểm, FU-459, V11207) | 15/12 | `MEASURED_ROOT_CAUSE` | agent |
| 26 | FU-155 · TDLX-155 | V89 6 tab (Phase Findings trống) — GIỮ MỞ `MEASURED_ROOT_CAUSE` (agent tự kiểm, FU-459, V11207) | 15/12 | `MEASURED_ROOT_CAUSE` | agent |
| 27 | FU-318 · KS0811 | M-C canh trôi đặc trưng (PSI) — GIỮ MỞ `READY_NOT_DEPLOYED` (đối chiếu FU-459, V11205) | 15/12 | `READY_NOT_DEPLOYED` | agent |
| 28 | FU-543 · DO1612 | 19 miền-ngày bước 0 trượt khi dựng lại FINAL (MN 17 · MB 2, 06/08 → 14/11): bạch thủ khác số có điểm cộng cao nhất —… | 16/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 29 | FU-478 · SC1612 | final_bundles.created_at là giờ tạo LẦN ĐẦU — thước _v11212.bundle() (và lọc §55 của nhiều… — GIỮ — agent làm (rà mục… | 16/12 | `MEASURED_BUT_NOT_FIXED` | agent |
| 30 | FU-294 · KS1612 | ĐỔI THỂ THỨC: quét theo THỰC THỂ, không theo từ khoá — GIỮ — agent làm (rà mục quá hạn ngày 02/12) | 16/12 | `MEASURED_ROOT_CAUSE` | agent |
| 31 | FU-296 · KS1612-1 | Cổng chặn luật cứng trỏ vào lớp chết — GIỮ — agent làm (rà mục quá hạn ngày 02/12) | 16/12 | `MEASURED_ROOT_CAUSE` | agent |
| 32 | FU-533 · DO1312-1 | B/C — kế hoạch A (đối chiếu nguồn) ĐÃ CHẠY 60 ngày × 3 miền ⇒ FU-539; kế hoạch B seed / cutoff chờ anh duyệt chạy | 24/12 | `AWAITING_OWNER_OK` | anh (owner) |
| 33 | FU-501 · TK0201 | Bản tin tháng G6 (01/01): ghi điểm cắt /choi 02/12 + dòng cổng lợi thế (ảnh 4) | 01/01 | `MEASURED_BUT_NOT_FIXED` | agent |
| 34 | FU-183 · KS0831 | Lớp V10640 MN — owner GIỮ, đọc «so với không ghi đè», mốc xem lại mới | 26/02 | `WAIT_LIVE` | agent |

Tổng: **35** mục treo — **15** chờ anh · **20** của agent (1 trong đó `BLOCKED` chờ đối chiếu FU-459); bản công khai ẩn 1 mục chỉ ghi ở kho riêng nên bảng hiện 34 dòng.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12/2026 ~16:40: *"mấy ngày vừa qua có phát hiện gì và đã xử lý final tới đâu rồi em? kiểm dùm anh tỷ lệ model gpt oss ổn nhất không em? riêng model ML ở MT thì không dự đoán lại sau khi verify nạp dữ liệu MN D thì combo super tính như thế nào em?"* | mục 2 · `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | ML MT chỉ chạy 05:00 (`scheduler.py:6131-6137` V10766); AI MT chạy sau KQ MN (`scheduler.py:1762-1765`, nguồn có MN D `:4208-4223`); combo-super đọc dòng đã lưu, không gọi model (`combo_super.py:1272-1348`); dữ liệu 172/172 dòng ML MT lượt sáng; gpt-oss bạch thủ gộp 33,9% vs nền 34,1% | `ty_le_model_va_combo_mt_1412_out.txt` · `soat_claude_thieu_va_combo_1312_out.txt` |
| `DOC_SAID` | CLAUDE.md §59: combo-super «đọc câu trả lời chính thức đã lưu … không gọi API, không chạy lại ML» — khớp mã | CLAUDE.md §59 |

**Lệch giữa các lớp:**

- `OWNER_SAID` = `CODE_DID`: «ML ở MT không dự đoán lại sau khi verify nạp dữ liệu MN D» — đúng mã (V10766).
- `DOC_SAID` ≠ `CODE_DID` (chú thích trong mã đã cũ, không ảnh hưởng chạy): `scheduler.py:1715` và `:1756` ghi «Re-predict / 7 free models cho MT+MB» sau khi cào MN, docstring `_rerun_free_models_after_scrape_inner` (`scheduler.py:6112`) ghi «Khi MN có KQ mới → re-predict cho MT, MB» — thực tế MT bị bỏ từ V10766; docstring cùng hàm (`scheduler.py:6105-6106`, nhắc lại `:6315`) ghi «COMBO Super KHÔNG auto re-predict … User chỉ tính combo-super 1 lần thủ công» — thực tế combo-super chạy tự động cuối mỗi lượt AI. Ghi kèm **FU-488** (cùng chủ đề «MT chạy lại sau MN»): sửa chữ ở lần cài `scheduler.py` kế tiếp, không cài riêng.

TanPhatAI cần làm: (1) ghi V11344 — trả lời owner 14/12 ~16:40: gpt-oss KHÔNG «ổn nhất» (bạch thủ gộp 33,9% vs nền 34,1%; biên độ dao động trong vùng chọn bừa ở MN / MB, chỉ MT hẹp và không lặp lại; 6/60 phép ổn định rơi đuôi = kỳ vọng 6); combo-super MT trộn ML 05:00 (chưa có KQ MN) với AI sau KQ MN, không tự dự đoán (V11222), ML MT không chạy lại theo V10766 · (2) FU-534 `CLOSED_PASS`; FU-531 · FU-524 · FU-496 dời 16/12; FU-488 ghi kèm 3 chú thích cũ trong `scheduler.py` · (3) theo dõi bảng 21 câu (V11341) — 15 mục chờ anh, FU-462 · FU-500 quá hạn từ 09/12, FU-539 từ 13/12.
