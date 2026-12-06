# ML và AI theo giai đoạn — giai đoạn nào mạnh, phương pháp lúc đó khác gì bây giờ, đổi model AI có hay hơn không

> Phiên 06/12/2026 tối · nguồn số: DB máy chủ, **chỉ đọc** (`mode=ro`), trích lúc **21:50:22** (ML, kết quả xổ) và **22:01:09** (AI) ·
> Tầng (RM-12): **REPORT_PROVEN** — mọi số tái lập bằng script trong thư mục này. Không đổi mã chạy, không gọi AI, không học lại model.
> Đo là đo, **không** nhằm chọn model để trúng hơn (QD-085 G1 · `PRJ-EXPERIMENT-GATE-001`).

Owner hỏi (06/12 ~21:40, nguyên văn): *"… anh thấy các model ML của MN và MT ổn , còn mode AI thì tệ cả 3 miền, riêng MB thì ML yếu thế không
biệt, em thử kiểm thử giai đoạn nào ML của MB mạnh , và so sánh gia đoạn đó với giai đoạn hiện tại có khác gì về phương pháp không em? đồng thời
cũng thử so sánh cho cả MN và MT luôn nha em."* — và giữa lượt: *"model Ai cũng thế , trước giai đoạn nào dùng prompt gì kết quả dự đoán ra sao,
giai đoạn hiện tại sử dụng prompt gì kết quả ra sao so sánh thử xem, model Ai nên đổi thì hay hơn … xem sức mạnh tư duy ngữ cảnh tổng hợp số liệu
tính toán có khá hơn không em?"*

## 0. Trả lời ngắn

1. **MB — không có giai đoạn ML «mạnh thật».** 30 ngày tốt nhất là **25/09 → 24/10**: số #1 của 4 model ML trúng **35,0%** so với nền **23,8%**
   (+11,2 điểm). Nhưng khi model không biết gì, chọn số ngẫu nhiên vẫn gặp một cửa sổ 30 ngày đẹp bằng hoặc hơn trong **27%** số lần. Và **30 ngày
   ngay sau đó** (25/10 → 23/11), cùng một phương pháp, chỉ còn **14,2%** (−9,5 điểm). Phương pháp lúc mạnh và bây giờ **gần như y hệt** (§4.1).
2. **Vì sao «MB ML yếu» nhìn rõ hơn hai miền kia:** MB chỉ có **1 đài, 27 giải** ⇒ một con số trúng với xác suất ~**24%**; MN 3–4 đài ~**43%**; MT
   2–3 đài ~**35%**. Đếm số trúng thô giữa các miền là so lệch. So đúng nền: 30 ngày gần nhất MB ML **15,0% vs 23,9%** (−8,9 điểm, z −2,03) — đúng
   là đợt xấu, nhưng nằm sát sau một đợt tốt cùng phương pháp. Cả đời (03 → 12): MB ML **−2,3** điểm (thời bộ học cũ) và **−1,1** (bộ học mới) — kém
   nền chút ít, không khác nhau.
3. **MT — giai đoạn mạnh nhất TRÙNG với một phương pháp khác.** 06/03 → 03/06 (90 ngày): **45,1% vs 34,9%** (+10,1 điểm). Đúng thời gian đó, ML MT
   chạy lúc **~16:40, SAU khi có kết quả MN** (22/02 → 01/07); từ **02/07** chạy lúc 5:00 sáng. Nhưng **không chứng minh được** chính cách chạy đó tạo
   ra phần hơn: kiểm nguồn xổ 7 năm (V11212 T8) «MN về ⇒ MT cùng ngày» **−0,41%** — đã loại trừ; MB dùng đúng kiểu đầu vào này suốt 9 tháng mà
   không mạnh; tháng 6 vẫn chạy sau-MN mà đã −1,3 điểm; gộp 3 miền × 3 cỡ cửa sổ, xác suất gặp ô đẹp như vậy khi không biết gì là **9,2%**.
4. **MN — không có giai đoạn mạnh vượt may rủi** (30 ngày tốt nhất 20/07 → 18/08 +10,9 điểm, may rủi gặp bằng/hơn 57% số lần). Tháng 5 kém bất
   thường (−16,6 điểm; khi không biết gì chỉ 3,6% số lần gặp cửa sổ xấu bằng) — trùng 3 tuần học lại hỏng (17/05 → 31/05). Khi nguồn xổ không có
   quy luật, model hỏng cũng không làm KÉM được về kỳ vọng ⇒ vẫn là may rủi, chỉ hiếm hơn.
5. **AI — đổi sang model mạnh hơn KHÔNG trúng hơn** (số thật của chính hệ thống, không phải suy đoán): hệ đã chạy **42 model AI**, 30 model có ≥ 60
   miền-ngày, gồm cả đời mạnh hơn đội hiện tại (claude-opus-5-fast · gpt-5.6-sol-pro · gemini-3.6-flash · gemini-3.5-flash · gemini-3.1-pro · gpt-5.5 ·
   qwen3.7-max · grok-4.3). **29/30 khoảng tin cậy cắt số 0**; model duy nhất lệch là qwen3-coder (phía KÉM) — đúng cỡ may rủi (kỳ vọng ~1,5 model).
   So cặp **cùng ngày, cùng miền**: claude-opus-5-fast **kém** claude-opus-4-6 −5,3 điểm (133 miền-ngày, z −1,04); gpt-5.6-sol-pro hơn gpt-oss-120b
   +7,7 (117, z +1,35); gemini-3.6-flash kém gemini-2.5-flash −0,9 (112). Không cặp nào khác nhau có ý nghĩa.
6. **«claude 4.6 tệ»:** cả đời (17/06 → 06/12, 476 miền-ngày) claude-opus-4-6 **+1,9 điểm** — **tốt nhất trong đội 3 AI hiện tại** (gemini-2.5-flash
   −1,1 · gpt-oss-120b +0,4). Tháng 11 −3,2 và tháng 12 −11,4 (mới **18 lượt**) ⇒ chưa được phép kết luận (RM-04).
7. **Prompt theo đời:** 12 đời prompt chính thức (02 → 12/2026) — **không đời nào** AI trúng khác ngẫu nhiên (|z| lớn nhất 1,60; ngưỡng 12 phép 2,87).
   Đời hiện tại **PB-22.0 «thuần ngữ cảnh»** (từ 04/12) mới **9 miền-ngày** (−8,7 ± 25,5 điểm) — chưa được phép kết luận.
8. **«Sức mạnh tư duy / ngữ cảnh / tổng hợp / tính toán» có giúp không:** model mạnh hơn làm tốt hơn những việc **có đáp án** (đọc đúng dữ liệu,
   tính đúng, tuân thủ định dạng). Đoán số xổ thì dữ liệu không chứa quy luật để suy luận (kiểm 7 năm, 90 phép, V11212) ⇒ tư duy giỏi hơn không có gì
   để bám, đúng như số đo ở mục 5. Phần đo được về chất lượng: lỗi hợp đồng đầu ra ~0% ở hầu hết model; «độ tin» (strength) model tự chấm **không
   báo trước** được ngày trúng ở model nào (§6.4).

**Khuyến nghị:** giữ đội ML/AI và prompt như hiện tại, **không đổi model để mong trúng hơn**. Nếu anh vẫn muốn đổi model AI thì đổi vì **chất lượng
câu trả lời** (đúng dữ liệu, không tự mâu thuẫn), chạy bóng có đo, có mã QD — lựa chọn ở §9.

## 1. Thước đo (giữ đúng thước dự án)

- **BT** = số #1 của model có về không (đuôi 2 số, mọi đài, mọi giải của miền trong ngày). **Nền ĐÚNG NGÀY** (RM-18): ngày có *m* đuôi khác nhau thì
  một số chọn ngẫu nhiên trúng với xác suất *m*/100 — MB ~24% · MT ~35% · MN ~43% (đổi theo số đài từng thứ).
- **LÔ2** = ít nhất 1 trong 2 số đầu về; nền 1 − C(100−*m*,2)/C(100,2).
- **Gộp nhiều model cùng ngày không độc lập** (hay chọn trùng số) ⇒ phương sai tính đúng theo số lần trùng (tập đuôi = *m* số ngẫu nhiên lấy không hoàn
  lại) — không mượn hằng số VIF của thước khác (RM-21).
- **Chỉ lấy dự đoán có TRƯỚC giờ chốt** (§55: MN 15:45 · MT 16:58 · MB 17:58), bỏ dòng chạy bóng và dòng `late` (PRJ-SELECTION-WINDOW-001 lọc 1–2);
  mỗi model mỗi ngày lấy lượt muộn nhất hợp lệ. Bỏ (lượt trích cho §2–§5): MN 88 · MT 605 · MB 228 dòng tạo sau hạn; 1.743 · 1.364 · 1.674 dòng chạy bóng.
  Phần AI so model (§6) **giữ** dòng chạy bóng tạo trước hạn — đó là dự đoán thật của model không bỏ phiếu.
- **Cửa sổ «mạnh nhất» được chọn SAU khi thấy dữ liệu** ⇒ luôn tìm được một cửa sổ đẹp. Mỗi cửa sổ so với phân bố «cửa sổ đẹp nhất» khi model KHÔNG
  biết gì (giữ nguyên số model đã chọn, thay kết quả xổ bằng tập đuôi ngẫu nhiên cùng *m*, **4.000 lần**) và báo cả **30 ngày ngay sau** cửa sổ
  (PRJ-SELECTION-WINDOW-001 mục 3).
- **Tiền** (thước `_v11206`): mỗi số #1 đánh 50 điểm mọi đài · MN/MT 18.000đ · MB 27.000đ mỗi điểm · mỗi nháy trả 50 × 98.000đ; dải ngẫu nhiên mô phỏng
  đủ giải 4.000 lần.

Script: `trich_du_lieu.py` · `trich_du_lieu_ai.py` (chạy trên máy chủ qua `chay_vps.py`, kho riêng) · `phan_tich_giai_doan.py` · `do_theo_ky_phuong_phap.py` ·
`phan_tich_ai.py` · `do_ai_theo_doi_prompt.py` · `do_lstm_vong_db.py` · `bieu_do.py`. Đầu ra `*_out.txt` / `ket_qua_*.json` cùng thư mục.

## 2. ML từng miền theo tháng (4 model gộp, số #1)

| tháng | MN | MT | MB |
|---|---|---|---|
| 02 | −2,9 (n 50) | +0,6 (44) | +7,2 (45) |
| 03 | −5,0 | +8,9 | −4,9 |
| 04 | +2,8 | +9,5 | +2,3 |
| 05 | **−16,6** (z −3,12) | +9,8 | −2,7 |
| 06 | −2,0 | −1,3 | −0,6 |
| 07 | −2,3 | −7,2 | −5,6 |
| 08 | +4,3 | −3,6 | −0,5 |
| 09 | −1,9 | +4,4 | −0,1 |
| 10 | +1,4 | −4,3 | **+5,0** |
| 11 | +0,9 | +1,5 | **−8,9** (z −2,05) |
| 12 (6 ngày) | +4,3 | +14,0 | +1,5 |

(điểm % trúng hơn nền; mỗi tháng ~120 lượt = 4 model × ~30 ngày; khoảng ±2 sai số chuẩn một tháng ≈ ±8 điểm MB · ±9 MT · ±9 MN.)
Hình 1 (`h1_ml_ai_lan_60_ngay.png`): đường lăn 60 ngày của ML và AI từng miền, vùng xám = dao động 95% khi model không biết gì.

## 3. Phương pháp ML theo thời gian (đủ dòng thời gian: `DONG_THOI_GIAN_PHUONG_PHAP_ML.md`)

Các mốc **đo thẳng từ DB** (giờ tạo dòng, `run_source`, `training_history`) — không suy từ tài liệu:

| mốc | MN | MT | MB |
|---|---|---|---|
| giờ chạy ML (lượt được lưu) | 04–05h sáng, dữ liệu tới hôm trước | **22/02 → 01/07: ~16:40 SAU kết quả MN** · từ **02/07**: 04–05h sáng | từ 20/02 luôn **~17:30 SAU kết quả MT** |
| đầu vào cùng ngày | không | thời sau-MN: MN(D) ở **1/28 đặc trưng** cây; LSTM +0,05 cho đuôi giải ĐB MN | MT(D) ở **1/28 đặc trưng** cây (`meta_data_collector.py:133-137` — MB chỉ đọc **MT**); LSTM +0,05 cho đuôi giải ĐB MT (`lstm_predict.py:188-203`) |
| học lại | hằng tuần CN 02:00 · bộ cũ 200 ngày tới 12/07 (`training_history` ghi từ 29/03; 17/05 · 24/05 · 31/05 hỏng 3 tuần liền, 14/06 · 21/06 · 28/06 · 12/07 hỏng); từ 19/07 `_retrain_all` 300 ngày + LSTM `guard` (ghi đủ AUC từ 02/08) | như MN | như MN |
| cách học | cây học **80% cũ nhất** của cửa sổ, 20% mới nhất chỉ để chấm AUC rồi **không học lại** (`ml_models.py:164-166` · `meta_learner.py:160-163` · `lstm_model.py:82-86`) | như MN | như MN |
| lệch đặc trưng học ↔ dự đoán | có tới 02/12 (V11222 sửa: 15 cột lệch; LSTM rò đáp án lúc học) | như MN | như MN |
| AUC lúc học (cây, TB tháng) | 0,50–0,53 | **0,53–0,56** mọi tháng | **0,47–0,51** |

**Phát hiện đo được — LSTM của MB thực chất là luật «chép đuôi giải ĐB miền Trung cùng ngày»** (`do_lstm_vong_db_out.txt`): từ 04/2026, **cả hai số**
của LSTM MB trùng đuôi giải ĐB của MT cùng ngày **26–30 / 30 ngày mỗi tháng** (11/2026: 30/30). LSTM MT thời chạy sau-MN cũng vậy với giải ĐB MN
(04–06/2026: 26–30/30 ngày), hết từ 07/2026. Ba model cây gần như không trùng (0–4/30). Chọn ngẫu nhiên 2 số thì cả hai trùng chỉ ~0,1–1,2%.

**AUC của MT cao hơn hai miền kia ở MỌI tháng nhưng tỉ lệ trúng của MT không cao hơn tương ứng** (MT ngoài thời sau-MN: −0,3 điểm). AUC chấm việc
«số này có về không» gộp qua nhiều ngày; MT có ngày 2 đài, có ngày 3 đài nên nền đổi theo ngày — model nhận ra «hôm nay nhiều đài hơn» cũng đủ đẩy AUC
lên mà không chọn số giỏi hơn trong cùng một ngày. Đây là giả thuyết giải thích, **chưa kiểm** — ghi để không ai đọc AUC MT như bằng chứng model MT tốt.

## 4. Giai đoạn mạnh nhất so với hiện tại — từng miền

### 4.1 MB

| | 30 ngày mạnh nhất **25/09 → 24/10** | 30 ngày **hiện tại 07/11 → 06/12** |
|---|---|---|
| giờ chạy, đầu vào cùng ngày | ~17:30 sau MT · MT(D) 1/28 đặc trưng · LSTM chép đuôi ĐB MT | **như cũ** |
| học lại | `_retrain_all` hằng tuần, 300 ngày, cây học 80% cũ nhất | **như cũ** (+ LSTM học lại riêng 02/12; V11222 sửa lệch đặc trưng từ 02/12 17:30) |
| LSTM chép đuôi ĐB MT (cả 2 số) | 10/2026: 28/31 ngày | 11/2026: 30/30 ngày |
| AUC cây lúc học | 11/10 · 18/10 cao nhất cả năm (xgboost 0,527 → 0,534) | 0,474 – 0,520 |
| số #1 trúng | **35,0%** vs nền 23,8% (+11,2 · z +2,59) | **15,0%** vs nền 23,9% (−8,9 · z −2,03) |
| may rủi gặp cửa sổ đẹp bằng/hơn | 27% (W30) · 68% (W60) · 80% (W90) | — |

⇒ **Không có khác biệt phương pháp** giải thích được: cùng một cách chạy, tháng 10 hơn nền, tháng 11 kém nền. AUC lúc học cũng lên rồi xuống theo đúng
nhịp đó — vì AUC chấm trên chính mấy tuần dữ liệu gần nhất, nó phản ánh cùng một đợt may chứ không báo trước được tháng sau (sau 25/10 AUC tụt 0,534 →
0,493 và tháng 11 xấu). Theo kỳ phương pháp: K1 (03 → 01/08, bộ học cũ) **−2,3** điểm · K2 (02/08 → 01/12, bộ học mới) **−1,1** · đổi kỳ +1,3 (z +0,43).

### 4.2 MT

| | **K1 01/03 → 01/07** (chạy SAU kết quả MN · bộ học cũ) | K2 02/07 → 01/08 (sáng · bộ học cũ) | K3 02/08 → 01/12 (sáng · bộ học mới) | hiện tại 30 ngày |
|---|---|---|---|---|
| số #1 trúng | **41,6% vs 35,0%** (+6,6 · z +2,54) | 27,4% vs 35,9% (−8,5) | 35,0% vs 35,3% (−0,3) | 39,2% vs 35,3% (+3,9) |
| tiền 4 ML (#1) | **+172,2 tr** / vốn 1.033 tr | −92,3 tr | −46,4 tr | — |

Đổi kỳ K1 → K2: −15,1 điểm (z hiệu −2,58). Đây là chỗ **duy nhất** trong ba miền mà giai đoạn mạnh khớp với một thay đổi phương pháp thật. Năm lý do
em **không** kết luận được đó là nhờ phương pháp:

1. Cơ chế phải là «kết quả MN cùng ngày báo trước MT». Kiểm nguồn 7 năm (V11212 T8, 29/11, đăng ký trước): MN ⇒ MT cùng ngày **−0,41%** — đã loại trừ.
   Các «edge MN → MT» đo hồi 05/2026 (V94: +13,70 điểm) đã rút lại tại chỗ (RL-101, V11277): trong cửa sổ +18,3 · ngoài cửa sổ −2,4.
2. MB dùng **đúng kiểu đầu vào này** (MT cùng ngày) suốt 9 tháng mà không tháng nào nổi bật kéo dài.
3. Trong chính K1, tháng 6 vẫn chạy sau-MN nhưng −1,3 điểm.
4. Thành phần chép thẳng MN là **LSTM** — nhưng LSTM MT trong K1 không phải phần mạnh (04 +2,6 · 05 +0,2 · 06 −24,7); phần mạnh là ba model cây, mà cây
   chỉ có 1/28 đặc trưng cùng ngày.
5. Tìm cửa sổ đẹp nhất trên 3 miền × 3 cỡ (30/60/90 ngày): ô đẹp nhất (MT 90 ngày) có p 0,016 trong ô, nhưng **p gộp 9 ô = 0,092**.

### 4.3 MN

30 ngày mạnh nhất **20/07 → 18/08** (+10,9 điểm, may rủi gặp bằng/hơn 57%) nằm vắt qua mốc đổi bộ học lại 02/08; 30 ngày sau đó −4,7. Theo kỳ: K1 bộ học cũ
**−4,3** (z −1,86, tiền −200,1 tr) · K2 bộ học mới **+0,9** (−90,1 tr) · đổi kỳ +5,2 (z +1,48). 30 ngày hiện tại **+5,3** (z +0,98) — đúng cảm nhận «ML MN
ổn» của anh, nhưng mới cỡ +1 sai số chuẩn.

## 5. Tiền (owner xét bằng tiền)

| | MN | MT | MB |
|---|---|---|---|
| đánh #1 của cả 4 ML mỗi ngày (02 → 06/12) | **−334,5 tr** / vốn 3.304 tr | **+64,6 tr** / vốn 2.513 tr | **−137,1 tr** / vốn 1.573 tr |
| kỳ vọng chọn số ngẫu nhiên · dải 95% | −67,5 · [−354,1 ; +209,4] | −50,9 · [−302,9 ; +216,5] | −32,2 · [−215,4 ; +161,9] |
| bỏ 5 · 10 ngày lời đậm nhất | −468,0 · −563,6 | **−55,2 · −130,9** | −222,8 · −293,8 |
| **chạy như thật** «mỗi thứ Hai theo ML mạnh nhất 30 ngày trước, đánh #1 của nó 7 ngày tới» (39 tuần) | +66,2 tr · ngẫu nhiên [−125,0 ; +110,3] · P 0,11 | **+112,6 tr** · ngẫu nhiên [−112,8 ; +93,0] · **P 0,01** | −52,2 tr · ngẫu nhiên [−86,5 ; +80,0] · P 0,88 |
| chạy như thật theo kỳ | K1 +57,8 · K2 −1,7 · K3 +10,1 | **K1 +96,5** · K2 −9,6 · K3 +27,6 · K4 −1,9 | K1 −57,2 · K2 +6,8 · K3 −1,9 |

Hình 2 (`h2_tien_ml_cong_don.png`). Đọc thẳng: số dương của MT nằm gần trọn ở **K1 (03 → 06)** — chính giai đoạn ở §4.2; bỏ 5 ngày lời đậm nhất thì MT cả
chuỗi về âm. «Chạy như thật» của MT ra P 0,01 vì luật đuổi theo model mạnh nhất gặp đúng giai đoạn mà **cả bốn** model MT cùng hơn nền; từ 02/07 trở đi luật
đó +16,1 tr trên 5 tháng — không khác ngẫu nhiên. MN thua đậm hơn kỳ vọng, sát mép dưới dải 95% — phần lớn ở K1 (tháng 5).

## 6. AI — đời prompt, từng model, đổi model

### 6.1 Theo đời prompt (AI chính thức; dòng thời gian prompt: `DONG_THOI_GIAN_PROMPT.md`)

| đời | từ | nội dung chính | miền-ngày · số model | #1 hơn nền (điểm) |
|---|---|---|---|---|
| E0–E1 | 29/01 | thống kê Python + gợi ý số, 2–3 số | 88 · 12 | +5,4 ± 6,9 |
| E2 | 16/03 | V6.x 3 số, HOT/COLD, Deep Focus, few-shot | 21 · 7 | −8,0 ± 12,0 |
| E3–E4 | 23/03 | gói ngữ cảnh + bảng xếp hạng model | 17 · 7 | +10,9 ± 13,4 |
| E5 | 31/03 | PB-16.4 «BT North Star», khối SHADOW | 38 · 11 | −4,3 ± 10,0 |
| E6 | 16/04 | PB-17.0 ép 3 lớp 12W/16W/4W | 15 · 12 | +4,1 ± 15,0 |
| E7 | 21/04 | PB-18.0 chống bẫy + hợp đồng số chính | 54 · 8 | +0,9 ± 8,0 |
| E8 | 09/05 | SP-4.1 + PB-18.0, tối đa 2 số | 210 · 8 | −0,1 ± 3,8 |
| E9 | 18/07 | PB-18.1 RULES-FIRST — ép chọn từ luật | 60 · 9 | −2,1 ± 7,6 |
| E10–E13 | 07/08 | bỏ gan/nóng/lạnh, luật thành «bằng chứng» | 51 · 8 | −1,5 ± 6,5 |
| E14 | 24/08 | PB-20.1 / CTX-18.6 (~48–57 nghìn ký tự) | 299 · 8 | +0,8 ± 3,1 |
| E15 | 02/12 | PB-20.2 — V11222 gỡ Knowledge Base | 6 · 3 | −16,5 ± 24,8 |
| **E16 (hiện tại)** | **04/12** | **PB-22.0 thuần ngữ cảnh (~15 nghìn ký tự)** | **9 · 3** | **−8,7 ± 25,5** |

Không đời nào khác ngẫu nhiên (|z| lớn nhất 1,60; ngưỡng Bonferroni 12 phép 2,87). Đời prompt **trùng** đổi đội model ⇒ không tách được phần nào do prompt,
phần nào do model. Hình 4 (`h4_ai_theo_doi_prompt.png`). Phép cùng loại đã có (29/11, `docs/tong_ket_20261129/prompt/prompt.md` §5.1): 30 ô đời × miền, |z|
lớn nhất 1,87 — cùng kết luận.

### 6.2 Từng model (30 model ≥ 60 miền-ngày; chính thức + chạy bóng) — Hình 3 (`h3_tung_model_ai.png`)

Đội hiện tại: **claude-opus-4-6 +1,9** (476 miền-ngày, z +0,87) · gpt-oss-120b +0,4 (648) · gemini-2.5-flash −1,1 (842). Đời mới hơn từng chạy bóng:
gemini-3.5-flash +2,3 · gpt-5.6-sol-pro +1,8 · gpt-5.5 +1,4 · gemini-3.1-pro 0,0 · qwen3.7-max −0,5 · glm-5.2 −0,7 · grok-4.3 −2,0 · deepseek-v4-pro-real −3,4 ·
**claude-opus-5-fast −6,3** (133) · **gemini-3.6-flash −6,9** (112). Mọi khoảng 95% rộng ±3 → ±11 điểm và cắt số 0 (trừ qwen3-coder −6,8).

### 6.3 So cặp cùng ngày, cùng miền (model đời mới B trừ model đang dùng A, số #1)

| B − A | miền-ngày | B | A | nền | chênh | z |
|---|---|---|---|---|---|---|
| claude-opus-5-fast − claude-opus-4-6 | 133 (30/07 → 13/09) | 27,8% | 33,1% | 34,1% | −5,3 | −1,04 |
| claude-sonnet-4-6 − claude-opus-4-6 | 331 | 35,6% | 36,6% | 35,7% | −0,9 | −0,29 |
| gpt-5.6-sol-pro − gpt-oss-120b | 117 (30/07 → 13/09) | 35,0% | 27,4% | 34,2% | +7,7 | +1,35 |
| gpt-5.5 − gpt-oss-120b | 356 | 35,4% | 34,0% | 34,0% | +1,4 | +0,46 |
| gpt-5.4 − gpt-oss-120b | 401 | 32,4% | 33,4% | 34,0% | −1,0 | −0,35 |
| gemini-3.6-flash − gemini-2.5-flash | 112 | 27,7% | 28,6% | 34,6% | −0,9 | −0,16 |
| gemini-3.5-flash − gemini-2.5-flash | 179 | 36,3% | 34,1% | 34,0% | +2,2 | +0,46 |
| gemini-3.1-pro − gemini-2.5-flash | 171 | 33,9% | 33,3% | 33,9% | +0,6 | +0,13 |
| gemini-2.5-pro − gemini-2.5-flash | 559 | 37,6% | 34,7% | 34,2% | +2,9 | +1,24 |

Sonnet 5.5 · Haiku 5.5 · Opus 5.5 **chưa từng chạy** trong hệ ⇒ không có số đo; đời Claude 5 duy nhất đã chạy là claude-opus-5-fast (dòng 1).

### 6.4 Chất lượng câu trả lời đo được không cần gọi AI

- **Độ tin tự chấm** (strength cao ≥ trung vị của chính model so với thấp): claude-opus-4-6 +6,2 điểm (z +1,46); trên 30 model z từ −1,80 đến +3,07 —
  đúng dải may rủi của 30 phép (ngưỡng Bonferroni ~3,1). Không model nào «biết mình đúng».
- **Lỗi hợp đồng đầu ra** (phase-first gate): 16/23 model có trường này không lỗi lượt nào, gpt-oss-120b 1/449; cao nhất grok-4.3 8/170 (5%).
- **claude-opus-4-6 theo tháng:** 06 −0,7 · 07 −0,5 · 08 +5,0 · 09 +3,0 · 10 +6,3 · 11 −3,2 · 12 −11,4 (18 lượt).

### 6.5 Hôm qua và hôm nay (05–06/12) — đúng điều anh thấy, đọc với nền

| miền | ML (8 số #1) | AI (6 số #1) | nền 1 số |
|---|---|---|---|
| MN | 6/8 trúng | **0/6** | 41–52% |
| MT | 5/8 | 4/6 | 40–43% |
| MB | **0/8** (cả 16 số của 4 ML trượt) | 1/6 | 22–23% |

Hai ngày = 8 lượt ML · 6 lượt AI mỗi miền ⇒ **chưa được phép kết luận** (RM-04); dao động ±2 sai số chuẩn của 8 lượt là ±30 (MB) → ±35 điểm (MN).

## 7. Phát hiện phụ về phương pháp (ghi để quyết, không tự sửa)

1. **LSTM MB = chép đuôi giải ĐB MT cùng ngày** (§3) — Q1 (bỏ +0,05) đang chờ anh ở `BANG_Q1_Q7.md`. Nguồn 7 năm: MN ∪ MT ⇒ MB cùng ngày −0,19% — kiểu
   chép này không có giá trị dự đoán.
2. **Model không bao giờ học 20% dữ liệu mới nhất** (cây ~60 ngày · LSTM 100 ngày) — chấm AUC xong lưu luôn model học trên 80% cũ.
3. **Trước 02/12 model chạy với đặc trưng lệch lúc học** (V11222 đã sửa) ⇒ mọi giai đoạn trước 02/12 là cùng một phương pháp «lệch»; giai đoạn «sửa đúng»
   mới 5 ngày.
4. **Đính chính của chính em** (PRJ-RETRACTION-001): V11296 viết *«model MB đọc toàn bộ giải của mọi đài MN và MT ngày D»* — **sai**: ba model cây của MB chỉ
   đọc **MT** (`_ADJACENT_REGIONS['MB'] = ['MT']`, `meta_data_collector.py:133-137`); MN ngày D không vào lượt cuối của MB. Đã chèn đính chính tại chỗ
   (REPORT_V11296 ×3 · KE_HOACH_Q2 — kho riêng + công khai). Phạm vi Q2 thu lại: chỉ còn MT(D).
5. Tài liệu cũ lệch mã (§62 DOC ≠ CODE): `docs/CURRENT_TRUTH_SSOT.md:6185` «làm lại 17:30 `rerun_post_mt` với MN+MT cùng ngày» — lượt 17:30 của MB chỉ có
   MT(D); `CHANGELOG` V11150 «production không truyền include_same_day_cross» — mã `scheduler.py:6320-6333` truyền `True` ở mọi lượt chạy lại MB.

## 8. Giới hạn

- 02/2026 là thời thử: nhiều dòng chạy bù sau ngày đích (đã lọc theo hạn chốt), danh sách 5–10 số trước 22/03 — thước #1 và 2 số đầu không bị ảnh hưởng.
- Mọi khoảng tin cậy cho ML gộp đã tính số trùng giữa model; cho AI theo model là từng model riêng.
- Dòng thời gian phương pháp và prompt dựng bằng hai lượt đọc mã/CHANGELOG/trace (tác nhân phụ); em kiểm lại tận mã các điểm dùng để kết luận (đánh dấu ✔ ở
  hai tệp dòng thời gian). Các điểm còn lại ghi «theo tài liệu».
- Cửa sổ mạnh nhất và «chạy như thật» đều tính trên cùng dữ liệu đã thấy; «sau cửa sổ» là phần ngoài cửa sổ chọn.

## 9. Lựa chọn cho anh (không tự làm cái nào)

| | việc | vì sao | cần |
|---|---|---|---|
| **A (khuyến nghị)** | giữ đội ML/AI + prompt PB-22.0; đọc lại AI dưới PB-22.0 khi đủ ~60 miền-ngày | số đo ở §4–§6: không đời model / đời prompt nào khác ngẫu nhiên | không |
| B | đổi model AI vì **chất lượng câu trả lời** (đúng dữ liệu đưa vào · không tự mâu thuẫn · đúng hợp đồng), chạy bóng ~30 ngày cùng prompt hiện tại rồi so | model mạnh hơn có thể đọc/tính đúng hơn; **không** hứa trúng hơn | mã QD + đăng ký `DANG_KY_THU_NGHIEM.json` (QD-085 G1 · K4) |
| C | sửa 2 lỗi phương pháp ML «cho đúng»: bỏ luật chép đuôi ĐB (Q1) · học lại xong học thêm phần 20% mới nhất | tính đúng, không nhằm trúng hơn | mã QD (đường dự đoán đóng băng QD-084) |
| D | không làm gì thêm với MT «giai đoạn sau-MN» | §4.2: không chứng minh được; bật lại chạy sau-MN cho MT là thử nghiệm nâng trúng ⇒ đóng theo QD-085 G1 | — |
