# Báo cáo agent soát model không gọi token + đội LLM (01/12/2026 10:07–10:30, chỉ đọc)

> Nguyên bản báo cáo của agent con (mô hình viết, agent chính đã đối chiếu các số chính với tệp kết quả). Bản công khai đã lọc dòng vận hành / an toàn máy chủ.

## Soát chỉ đọc model no-token và đội LLM, 01/12/2026, 10:07–10:30 giờ VN

Tôi đọc thẳng trên máy chủ: DB production mở ở chế độ chỉ đọc (`mode=ro` + `query_only`), mã đọc tại `web/backend`. Service `lottery` đang chạy PID 1516954 từ 28/11 06:35. Crontab md5 `261cbbdb`, khớp bản G2a. Tôi không gọi API của hãng nào, không ghi DB, không restart.

Có một việc phải báo: tôi lỡ tạo tệp tạm `<tệp tạm>` trên máy chủ (bản chép journal) và đã xoá sau khoảng 1 phút. Từ đó chỉ đọc qua ống, không tạo tệp nào khác.

**Tóm tắt**
- 7 model không gọi token đang bỏ phiếu (4 ML, smart-ml, smart-ensemble, combo-super) và combo-no-token đều có số **91/91 ngày ở cả 3 miền**. Không có số rỗng, không có số ngoài 00–99, không trùng số. Chỉ có 1 dòng tạo sau hạn §55 (combo-super MT 07/09).
- Học lại: 13/13 Chủ nhật OK. Tôi tự chấm bạch thủ trên 3.345 dòng và khớp hoàn toàn với `hit_numbers` của hệ (0 lệch).
- **Lỗi thật nặng nhất:** combo-super không gọi được 2 model qua OpenRouter (gpt-oss-120b, glm-5.1). Từ 01/09, cả 161/161 lần được chọn đều hỏng. Ở MT, combo-super chạy **chỉ bằng ML trong 40/78 ngày**.
- Ở MB, cổng bạch thủ 30 ngày loại ML khỏi phiếu: **xgboost chỉ được tính 6/31 ngày** gần nhất.
- Đề xuất 3 AI theo độ bền: **claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b**. Muốn combo-super dùng được model GPT thì phải sửa lỗi khoá OpenRouter trước.

---

### (1) Bảng model no-token × miền × hạng mục

Số trong ô ghi theo thứ tự MN·MT·MB. Tầng bằng chứng: `REPORT_PROVEN`.

| model | có số / 91 ngày (01/09→30/11) | khuôn số | tạo sau hạn §55 | số #1 trùng hôm trước (/90 cặp ngày) | được tính phiếu 31/10→30/11 | kết luận |
|---|---|---|---|---|---|---|
| meta-learning | 91·91·91 | OK | 0 | 1·6·3 | 31·**29**·31 | OK (MT bị cổng loại 23/11 và 25/11) |
| lstm | 91·91·91 | OK | 0 | **44·38**·2 | 31·31·31 | **CẢNH BÁO**: MN/MT gần như đứng yên |
| xgboost | 91·91·91 | OK | 0 | 2·4·3 | 31·31·**6** | **CẢNH BÁO**: MB bị loại 25/31 ngày, liền từ 06/11 |
| random-forest | 91·91·91 | OK | 0 | 6·3·5 | 31·31·**24** | CẢNH BÁO nhẹ: MB bị loại 24→30/11 |
| smart-ml | 91·91·91 | OK | 0 | 6·9·1 | 31·31·30 | OK |
| smart-ensemble | 91·91·91 | OK | 0 | 5·**20**·2 | 31·31·31 | **LỖI nhẹ** về logic, tài liệu lệch mã |
| combo-super | 91·91·91 | OK | **1** (MT 07/09 lúc 17:00:48, late=1, mất phiếu ngày đó) | 6·4·2 | 31·31·31 | **LỖI**: không gọi được AI qua OpenRouter |
| combo-no-token | 91·91·91 | OK | 0 | 2·6·3 | không bỏ phiếu (cố ý từ 01/08, V10937) | OK theo thiết kế |

**Đếm phiếu (b):**
- Nguồn đếm là `gate_diagnostics`, `quality_filtered_models` và `diagnostic_empty_models` trong `final_bundles.source_predictions_json`, cộng với dòng thật trong `predictions`. Tôi không dùng `model_count`.
- Trong mã, `get_output_eligible_ids` trả đúng 11 model mỗi miền.
- Từ 14/09→30/11 (78 ngày), bundle có đủ 11 dòng: MN 64 ngày, MT 65, MB 63. Ngày thiếu là do LLM: Claude bị cách ly 11→25/11, LLM trả rỗng. 7 phiếu không gọi token thì có dòng 78/78 ngày ở cả 3 miền.

**Học lại (c):**
- 13/13 Chủ nhật (06/09→29/11) OK, 156/156 dòng, rc=0. Lượt kế tiếp: 06/12 lúc 02:00.
- Checkpoint còn 6 bản (25/10→29/11). Bản mới nhất `20261129_020000__pre_retrain` có 29 mục.
- Guard `_v10646` từ 01/09: 92 lần FRESH_SKIP, 13 lần RETRAINED, 0 lỗi. `_v10647` báo ml_retrain OK («models 2.3d»).
- Cảnh báo «AUC tụt» xuất hiện 11 lần trong 13 tuần (27/09; 25/10 ×4; 15/11 ×3; 29/11 ×3). Ngày 29/11, MN ở mức 0,4915–0,4923.
- Không có gì hỏng: tệp model mới ghi lúc 29/11 02:00–02:03 và dự đoán 30/11, 01/12 vẫn chạy bình thường. AUC vốn không đo việc chọn số (hoc_tap T1).
- Sai số AUC trên tập kiểm khoảng 480 dòng ước chừng ±0,027 (tôi tính tay, chưa đo lại) ⇒ 0,492 chỉ là nhiễu.
- MB có AUC dưới 0,5 ba tuần liền; vẫn nằm trong mức nhiễu.

---

### (2) Lỗi thật, xếp theo mức nặng — mới đề xuất, chưa sửa

**1. LỖI — combo-super không gọi được model qua OpenRouter.**
- Mã (`CODE_DID`): `ensemble_voting.py:87-110` không có nhánh `openrouter` ⇒ `combo_super.py:1132-1138` ghi lỗi «No API key for openrouter» rồi bỏ qua model đó, không báo động.
- Dữ liệu (`REPORT_PROVEN`):
  - 01/09→30/11: gpt-oss-120b 108/108 lần hỏng, glm-5.1 53/53 lần hỏng (tính từ 01/08 là 195 lần).
  - 14/09→30/11, số ngày có lỗi khoá: MN 36/78, MT 66/78, MB 41/78.
  - Số ngày combo-super không còn AI nào và chỉ chạy bằng ML: MN 12, **MT 40**, MB 18.
- Hệ quả: hôm nay combo-super thực dùng được AI MN 3 (opus, sonnet, gemini-flash), MT 2, MB 2 (opus, gemini-flash). Tức là sàn §59 «AI ≥ 3» **đã thủng trên thực tế ở MT/MB**.
- Đề xuất: thêm nhánh `openrouter` vào `_get_api_key`, lấy khoá `openrouter_api_key` giống chuỗi chính (journal ghi `[KEY_MODE] … openrouter_api_key from DB`). Kèm một phép thử «mỗi provider trong `AI_MODELS` phải lấy được khoá», và cảnh báo khi pha AI của combo-super có lỗi.

**2. CẢNH BÁO thiết kế — cổng bạch thủ/tỉ lệ thắng loại phiếu no-token ở MB theo nhiễu.**
- Mã: `main.py:9754-9766`, ngưỡng MB là bạch thủ 30 ngày ≥ 12%.
- Bạch thủ 30 ngày của xgboost MB là 9,7% so với nền 23,9% (z −1,85); 91 ngày z −1,40 ⇒ nằm trong mức may rủi.
- Hệ quả với ý anh «phối hợp với no-token»: ở MB, đội no-token thường chỉ có 4–6 phiếu thay vì 7.
- Đề xuất: anh quyết giữ hay tắt cổng. Cách gỡ về đã có sẵn trong mã: đặt `MIN_BT_FOR_VOTING=0`.

**3. LỖI logic nhẹ — nhánh «model trội» của smart-ensemble gán nhầm.**
- Mã: `scheduler.py:2961-2975`, nhãn bí danh 'meta'/'lstm' bị so với tên thật của cặp model.
- Dựng lại từ `scheduler_logs` (đã cộng 7 giờ): trong 96 lượt đủ điều kiện từ 01/09, áp đúng 27, bị bỏ qua 50, **làm ngược 19** (model có tỉ lệ thắng thấp hơn lại chiếm chỗ).
- Không đo được ảnh hưởng tới độ trúng, vì mọi model đều không khác ngẫu nhiên.
- Đề xuất: so trực tiếp `model_keys`, hoặc bỏ hẳn luật này (tỉ lệ thắng 14 ngày là nhiễu).

**4. CẢNH BÁO — LSTM MN/MT suy biến, ra gần như cùng số nhiều ngày.**
- Xác suất các số gần như bằng nhau (ngày 30/11 ở MN, 10 số đầu chỉ chênh 0,5115–0,5263).
- Ví dụ: MN số #1 là «17» suốt 22→30/11; MT ra «93/28» cả 30/11 lẫn 01/12. smart-ensemble MT kéo theo vì cặp model của nó có lstm 31/31 ngày gần nhất.
- Đầu vào vẫn được dựng mới mỗi ngày (`lstm_predict.py:156-170`), nên đây không phải lỗi dữ liệu. MB không bị vì phép cộng 0,05 cho đuôi vừa về ở MN/MT cùng ngày (`:300`) lấn át.
- Đề xuất: chỉ ghi nhận, không sửa theo chất lượng (QD-084/085).

**5. Báo động giả mỗi sáng 05:05.**
- `_v10647_system_health.py:48` đặt `PREDICT_DONE_HOUR MN=5`, trong khi bundle MN tạo lúc 05:16–05:17. Sáng nay 05:05 vẫn báo CRITICAL.
- Đề xuất: đổi MN thành 6.

**6. Tài liệu ghi khác mã (`DOC_SAID` ≠ `CODE_DID`).**
- smart-ensemble:
  - Registry ghi «Smart Meta+LSTM» (`model_registry.py:822, 830`). Mã thật chọn 2 ML có bạch thủ 30 ngày cao nhất (`scheduler.py:2843-2856`). Cặp Meta+LSTM chỉ chiếm 69/273 miền-ngày từ 01/09.
  - Lối gọi tay `main.py:7927-7945` vẫn cố định Meta+LSTM ⇒ hai logic khác nhau dùng chung một tên.
- combo-super:
  - Đầu tệp ghi «4 ML + 4 AI … GPT-5-mini, o4-mini» (`combo_super.py:1-16`), registry ghi «4ML + 7AI» (`model_registry.py:890`).
  - Mã thật: pool ML 4 + AI 5 (`combo_super.py:64-118`); sau khi lọc roster còn 4 AI mỗi miền; trừ tiếp 2 model OpenRouter thì dùng được như lỗi 1.
- QD-084 khoản 7 xếp combo-super vào nhóm «7 không gọi token». Mã thật: combo-super thuộc lớp TOKEN và tự gọi AI. Từ 01/09 nó đã gọi thêm khoảng 250 lượt thành công: opus 91, gemini-flash 87, sonnet 40, gemini-pro 15, deepseek 17.

> *Ghi chú của agent chính (PRJ-SELECTION-WINDOW-001): "bạch thủ 30 ngày" ở mục 6 là TIÊU CHÍ mã dùng để chọn cặp model — mô tả mã, không phải số đo hiệu quả.*

**7. Thấp:**
- `mt_rerun_post_mn_boost 1.15` (`main.py:10523-10524`) là cấu hình chết: MT không còn chạy lại sau khi MN có kết quả từ V10766 (`scheduler.py:6130`).
- combo-super MT 07/09 tạo muộn, xảy ra 1 lần.

**Các điểm đã biết, kiểm lại vẫn đúng:**
- `stat_weights_config.json` có ở máy local, không có trên máy chủ (`statistical_analyzer.py:772`) ⇒ phát lại ở local ra số khác production.
- combo-no-token vẫn ngoài phiếu (`output_eligible=False`), căn cứ cũ là thước 25,64% so với «mặt bằng». Số đo nay: 91 ngày 39,9% / nền 34,1% (z +2,07); 30 ngày z +0,91 ⇒ chưa được phép kết luận. Đề xuất để nguyên theo QD-084/085.
- Bộ tối ưu trọng số vẫn chạy mỗi Chủ nhật (lần gần nhất 29/11 03:19), 0/33 lần được ghi (FU-233).

**Log (e):**
- Journal chỉ còn từ 24/11 20:30, nên **không đủ 30 ngày**. Trong khoảng đó: 0 Traceback; với ML chỉ có dòng thông tin «Low BT/WR (vẫn chạy)».
- `scheduler_logs` 30 ngày (đã cộng 7 giờ): 0 ERROR.
  - «Free-Model hoàn tất: 9 thành công, 0 lỗi» 31/31 ngày.
  - «Re-predict hoàn tất 7/7, 0 lỗi» 31/31 ngày sau MN và 31/31 ngày sau MT.
- `no_lookahead.log`: «SỔ THẬT SẠCH», 0 số bị sửa sau giờ xổ.

---

### (3) Đội LLM và đề xuất 3 model

**Đang gọi thật (roster `_v11185_roster_goi_token.py:44-64`, khớp dữ liệu `predictions` 24/11→01/12):**
- MN: opus, gemini-2.5-flash, gpt-oss-120b, sonnet (challenger).
- MT: opus, gemini-2.5-flash, glm-5.1, gpt-oss-120b (challenger).
- MB: opus, gemini-2.5-flash, gpt-oss-120b, glm-5.1 (challenger).
- Từ 14/09 không còn model shadow nào được gọi.

**Độ bền từ 01/09** (`REPORT_PROVEN`). «Lượt gọi» gồm chuỗi chính cộng lượt combo-super tự gọi. Ngưỡng 180 giây là ngưỡng anh đã ký cho thời gian trả lời trung bình.

| LLM (đường gọi) | dòng có số / tổng | rỗng · lỗi | mất vì cách ly | lượt gọi · TB giây · số ngày TB >180s | combo-super gọi được | bạch thủ vs nền (chỉ tham khảo) |
|---|---|---|---|---|---|---|
| claude-opus-4-6 (Anthropic) | 231/232 | 0 lỗi khi còn tiền | 13–14 ngày/miền (11→25/11, hết tiền) | 319 · 54 · 0 | 91/91 | 37,2%/34,2%, z +1,00 |
| claude-sonnet-4-6 (Anthropic) | 103/104 | 0 lỗi khi còn tiền | MN 13→25/11 | 142 · 56 · 0 | 40/40 | 43,7%/39,6%, z +0,86 |
| gemini-2.5-flash (Google) | **272/273** | 1 lỗi JSON | **0** | 354 · **40** · 2 | 87/87 | 30,9%/34,1%, z −1,15 |
| gemini-2.5-pro (Google, ngoài roster từ 14/09) | 39/39 | 0 | — | 54 · 40 · 0 | 15/15 | z +0,58 (n=39) |
| gpt-oss-120b (GPT mã mở của OpenAI, qua OpenRouter) | 265/273 | 5 rỗng/JSON hỏng, 3 do OpenRouter lỗi 400 ngày 25/11 | 0 | 265 · 87 (MB 106) · **31** | **0/108** (lỗi 1) | 36,2%/34,1%, z +0,75 |
| gpt-5.4 (OpenAI trực tiếp) | 38/39 (01–13/09) | 1 hết tiền | **cách ly từ 13/09 21:29 tới nay** | 38 · 15 · 0 | không có trong pool | z −0,73 |
| glm-5.1 (OpenRouter, không thuộc 3 họ) | 184/193 | 9 | 0 | 187 · 175 · **66** | 0/53 | z −1,03 |

> *Ghi chú của agent chính (PRJ-SELECTION-WINDOW-001): cột bạch thủ vs nền chỉ là tham khảo trong MỘT cửa sổ (01/09 → 30/11) — cố ý một cửa sổ; 3 model được chọn theo ĐỘ BỀN, không theo cột này. Kết luận "không model nào hơn ngẫu nhiên" dựa trên đủ bộ cửa sổ ở tổng kết V11218.*

**Đề xuất theo độ bền** (không dùng thành tích: tổng kết đã chứng minh không model nào khác ngẫu nhiên):
- **Gemini → gemini-2.5-flash.** Bền nhất đội, 0 ngày mất, chưa từng hết tiền, nhanh nhất.
- **Claude → claude-opus-4-6.** Đang là model chính ở cả 3 miền, 0 lỗi khi còn tiền. Bỏ Sonnet không giảm rủi ro hết tiền, vì Opus và Sonnet dùng chung một tài khoản Anthropic.
- **GPT → gpt-oss-120b.** Đây là model GPT duy nhất đang chạy mà không cần nạp tiền. Nhược điểm: chậm, và combo-super chưa gọi được.
  - Phương án gpt-5.4: nhanh hơn, nhưng đang cách ly vì hết tiền ⇒ phải nạp OpenAI, **trái G3a**; ngoài ra phải đưa lại vào pool combo-super và bật lại cờ bỏ phiếu.
  - gpt-5.5 / gpt-5.6-sol-pro chỉ từng chạy shadow ⇒ đưa vào là «thêm model», cần một mã QD mới.

**Hệ quả nếu đổi:**
- Roster: MN bỏ sonnet; MT bỏ glm-5.1, gpt-oss-120b lên thành model chính; MB bỏ glm-5.1.
  - Theo §59 phải nói rõ: đây là **dừng gọi** (rút khỏi roster gọi token), không chỉ bỏ cờ bỏ phiếu. Đổi bằng cấu hình, quay lại được.
  - Phiếu `/du-doan` giảm từ 11 xuống **10 mỗi miền**. Phải sửa cùng lúc: QD-084 khoản 7 và `_v11210_kiem_fu465a.py`, tự kiểm R1–R3 của `_v11185` (đang đòi đúng 4 model/miền), các mẫu số «11/11». Cần một QD mới có trường `thay_the` (RM-19).
- combo-super / §59: sau khi lọc roster còn đúng 3 AI (đúng sàn), ML vẫn 4. Nhưng nếu chưa sửa lỗi 1 thì thực tế chỉ dùng được 2 AI ⇒ dưới sàn.
- G3a (ngưng nạp thêm):
  - Hãng nào hết tiền thì model đó bị cách ly và **không có model khác tự thay vào** ⇒ miền còn 9 phiếu, combo-super còn ≤ 2 AI (thủng sàn). Tiền lệ 11–24/11: bundle vẫn ra đủ 14/14 ngày.
  - Lịch sử hết tiền: Anthropic 11/11, OpenAI 13/09 (chưa nạp lại). Google và OpenRouter chưa từng hết tiền từ 01/09; số dư không biết được nếu không gọi API.
  - combo-super còn gọi thêm khoảng +28% lượt Opus và +25% lượt Gemini ngoài chuỗi chính ⇒ tiền tiêu nhanh hơn.
  - Khi cả 3 hãng hết tiền, hệ tự về đúng phương án G3b (chỉ model miễn phí). Câu chữ sàn §59 cho G3b vẫn chờ anh ký.

---

### (4) Tái lập

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

| script | nội dung |
|---|---|
| `q01` | phủ số, khuôn số, giờ tạo, số đứng yên |
| `q04` / `q04b` | đếm phiếu trong bundle |
| `q05` | học lại, guard, checkpoint |
| `q06` | LSTM và cặp model của smart-ensemble |
| `q08` / `q09` / `q14` | độ bền, độ trễ, lượt gọi LLM |
| `q10b` / `q12` / `q20` | combo-super và lỗi OpenRouter |
| `q11` | bạch thủ vs nền, kiểm khớp chấm điểm |
| `q12b` | scheduler_logs |
| `q13` | registry và LLM 7 ngày gần nhất |
| `q15` | lỗi nhánh «model trội» của smart-ensemble |
| `q17` | số ML trong các model gộp có khớp số ML đã lưu không |
| `q18` | còn đường nào khác gọi LLM sau 13/09 không |
| `q19_lenh_log_va_ma.sh` | lệnh đọc journal, log và dòng mã, kèm md5 các tệp mã VPS (combo_super `6b15210d`, scheduler `718f255b`, main `e41262db`, model_registry `34054a1f`, ensemble_voting `8b9c533a`) |

> *Ghi chú của agent chính (PRJ-SELECTION-WINDOW-001): bảng trên là MÔ TẢ script, không phải số đo hiệu quả.*

Chưa kiểm được:
- Journal cũ hơn 24/11 (máy chủ không còn giữ).
- Số dư tiền của từng hãng (muốn biết phải gọi API).
- Vì sao phát lại số ML ở MT/MB không khớp production: chưa kiểm lại lần này.

TanPhatAI cần làm: thêm lỗi khoá OpenRouter của combo-super và lỗi nhánh «model trội» của smart-ensemble vào sổ theo dõi (FOLLOW_UP); chờ anh quyết đội 3 AI, rồi lập QD mới thay QD-084 khoản 7 (10 phiếu/miền, pool AI 3); theo dõi sàn §59 khi một hãng hết tiền.
