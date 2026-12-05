# V11281 — Rà bài phân tích owner dán 14:32 (4 điểm kiểm soát trước «final»): điểm 1 ĐÚNG và rộng hơn — combo-super còn 3 lớp ẩn đổi điểm trước khi chọn số (phát lại 30 ngày: đổi 2 số combo 60/90, đổi BT official 7/90) · điểm 2 đúng · điểm 3 đúng, đã có QD-081 6c · điểm 4 đúng, đang xử lý (05/12/2026)

> ⚠ **RÚT LẠI — RL-108 (06/12/2026, V11291)** — «bạch thủ / BT official đổi 7/90 · lô 16/90» KHÔNG phải số FINAL đã công bố bị đổi — đó là số PHẢN THỰC TẾ (combo chạy mã hiện tại trên câu trả lời đã lưu cho cả 30 ngày rồi bỏ phiếu lại); chữ «official» làm đọc nhầm. Trên FINAL đã công bố tái tạo đúng (02/12 MT → 05/12 MB, 11 miền-ngày): tắt cả ba lớp ⇒ **BT 0/11** (tắt riêng nóng/lạnh 1/11). Phản thực tế đo lại 06/12 (bước 0 tái tạo FINAL 90/90, đội bỏ phiếu đúng từng ngày): BT 6/90 · lô 13/90 · ≥ 1 thẻ 25/90 (dựng theo cách V11281 vẫn ra 7/90, khác 2/7 ngày) — docs/phien_20261206/phat_lai/TAC_DONG_FINAL.md. «2 số combo đổi 60/90» cũng là phản thực tế.

> Phiên: 05/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc mã + DB máy chủ (chỉ đọc) + phát lại trên BẢN SAO máy
> chủ (mã đang phục vụ, không gọi provider, không gọi mạng); không đổi mã chạy, không cài, không khởi động lại.

## 1. Tóm tắt

Anh dán một bài phân tích (người viết xưng «em», đọc V11269–V11280 qua báo cáo công khai + Notion, tự ghi chưa kiểm VPS/DB) và hỏi bài có giá trị không,
em có cần xem lại kỹ hơn không. **Kết luận: bài có giá trị — 4/4 điểm đúng về sự thật; điểm 1 còn nặng hơn bài nói, và chính báo cáo V11280 của em đã
mô tả thiếu chỗ này.** Em đã kiểm lại thẳng trên mã + DB máy chủ và phát lại 30 ngày; chưa đổi gì trên đường chính thức.

| điểm | bài nói | kiểm thật (mã · DB · phát lại) | đánh giá | việc |
|---|---|---|---|---|
| 1 | nhãn «AI Confirm» / «Hot/Cold» sai nghĩa có đường vào trọng số học mà combo_super gọi — chưa rõ có ảnh hưởng chọn số | **CÓ ảnh hưởng.** Giữa «gộp câu trả lời chính thức» và «chọn 2 số», combo-super còn 3 lớp đổi điểm: PHASE 6 trọng số học (từ WR không nền, `ai_confirm` đo «≥2 phiếu ML» lại đem nhân vào đóng góp AI) · Knowledge Weights (lỗi «tuần học»: MT ra tuần 2, MN/MB tuần 42) · lọc nóng/lạnh. Phát lại 30 ngày: tắt cả ba đổi 2 số combo 60/90 lượt, tắt riêng lọc nóng/lạnh 60/90; BT official đổi 7/90 · lô 16/90 | **đúng — rộng hơn bài nói** | FU-524 — anh quyết (mục 4) |
| 2 | bằng chứng prompt «đủ ngữ cảnh» chưa trọn: payload không lưu nguyên văn, bộ đếm nhiễm chỉ 5 dấu | đúng — chính V11269 ghi vậy (và đã dựng phép riêng cho FU-300). V11266 có bảng khối TRƯỚC/SAU; còn thiếu ma trận «yêu cầu A-10 của anh (04/09) → khối prompt → nguồn / mốc chốt → có / thiếu» | **đúng** | FU-525 — em làm (chỉ đọc) |
| 3 | lớp V10640 MN specialist còn bật; cần rõ vị trí, số nào bị ghi đè, căn cứ, gỡ về | đã có đủ hồ sơ: ghi đè **bạch thủ MN SAU bỏ phiếu**; căn cứ giữ = **QD-081 6c** (anh duyệt 26/11: giữ, đọc lại 26/02/2027 — FU-183); số căn cứ cũ đã rút / tính lại (RL-071 · RL-072 · RL-098 — đủ bộ cửa sổ theo PRJ-SELECTION-WINDOW-001: cộng dồn từ 01/08 · từ 01/09 · 30 ngày · 175 ngày), luật QD-081 vẫn ra GIỮ; tắt = một cờ + khởi động lại | **đúng — không cần việc mới** | không hỏi lại (QD-081 còn hiệu lực) |
| 4 | /monitoring · /du-doan-test · ngày UTC còn dẫn sai; QD-096 chưa có bằng chứng cài; ảnh FU-523 chưa được duyệt nội dung | đúng tại mốc 13:11: QD-096 cài 21:41 tối nay; FU-523 chờ anh duyệt ảnh | **đúng** | đang chạy theo lịch |

Thêm: mục 3 của bài («không đủ bằng chứng lợi thế ≠ chứng minh mọi phương pháp ngang ngẫu nhiên») — **đúng**, em nhận; mục 4.5 (trang Notion «Current
Control» còn mốc V11261, còn ghi «107 vị trí chưa được kiểm đúng») — **đúng**, em đọc trang (chỉ đọc): sửa lần cuối 02/12 23:55, trong khi V11263 (03/12)
đã chạy lùi 107 vị trí. Trang đó do TanPhatAI cập nhật; em không ghi Notion (§57.1).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 05/12 14:32:04 | *"Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em"* + bài phân tích dán kèm | HỎI (**bản này**) |
| 05/12 12:24:38 | *"có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em."* | YÊU_CẦU (FU-523 — V11280) |
| 05/12 10:08:56 | *"đồng ý khuyến nghị làm tiếp đi em"* | XÁC_NHẬN (QD-096 — cài 21:41 tối nay) |

Bài dán kèm là dữ liệu đầu vào, không phải lệnh: em kiểm từng câu của nó, không làm theo đề xuất nào của nó khi anh chưa quyết. Cả ba lời ghi ở
`docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

### 3.1 Điểm 1 — combo-super: 3 lớp ẩn giữa «gộp câu trả lời chính thức» và «chọn 2 số»

Thứ tự chạy thật trong `combo_super.run_combo_super` (mã đang phục vụ — sha bỏ-CR `48340cb4120e346a`, trùng bản «gốc» trong manifest QD-096):
PHASE 1 câu trả lời chính thức 4 ML → PHASE 2 câu trả lời chính thức AI → PHASE 3 chấm điểm theo WR động từng model → PHASE 3c luật tay (TẮT — QD-095 C1)
→ PHASE 4 luật đào (TẮT — 14b) → **PHASE 6 trọng số học** (~dòng 2186) → **Knowledge Weights V5.0** (~2218) → sắp điểm (2255) → **lọc nóng/lạnh** (2262) →
chọn top-2 có ngưỡng chênh điểm 30% (`COMBO_TOP_N = 2` · `SCORE_GAP_THRESHOLD = 0.30`).

- **PHASE 6.** Điểm mỗi số += đóng góp ML × (w_ml_consensus − 1) + đóng góp AI × (w_ai_confirm − 1). `w` từ `database.get_learned_weights`
  (database.py:4530): WR ô (miền, thứ) ≥ 50% ⇒ 2,0 · 25–50% ⇒ 1,0–2,0 · dưới 25% ⇒ 0,3–1,0 — chính là WR «≥1 số ra trong bảng kết quả cả ngày» KHÔNG
  nền (V11280 mục 3.3–3.4: nền 28–69% tuỳ miền) ⇒ `w` chủ yếu đo NỀN của miền, không đo tay nghề. Và `ai_confirm` ở 98% lượt chấm là «≥2 phiếu ML»
  (combo-no-token) — nhưng combo-super đem nó nhân vào đóng góp của **AI**. Mẫu (thứ Sáu): MB {'ml_consensus': 1.306, 'cross_region': 1.205, 'ai_confirm': 1.187, 'hot_cold': 1.13} · MN {'ml_consensus': 2.0, 'ai_confirm': 1.826, 'cross_region': 1.722, 'hot_cold': 1.647} · MT {'ml_consensus': 1.796, 'cross_region': 1.778, 'ai_confirm': 1.522, 'hot_cold': 1.143} ⇒ cả ba miền nghiêng điểm về ML.
  Phát lại: riêng lớp này đổi bộ 2 số combo 5/90 · đổi số #1 7/90.
- **Knowledge Weights.** Điểm số × max(3·prompt | 3·ai | 3·rule theo loại nguồn của số), chỉ áp khi lệch 1 quá 0,05. Trọng số theo «số tuần học»
  = `get_weeks_since_first_learn` (knowledge_weights.py:78) = số tuần từ **MIN(last_updated)** của `pattern_effectiveness` — nhưng `last_updated` bị ghi
  đè ở MỌI lượt chấm, nên MIN là ô bị bỏ quên lâu nhất, không phải ngày học đầu tiên. MN/MB còn ô tên cũ tháng 02/2026 (`hot_streak` · `manual_rule`)
  ⇒ «tuần 42»; MT không còn ô cũ ⇒ «tuần 2» ⇒ lịch trọng số đầu kỳ. Hiện: MN prompt 0.35 / ai 0.35 («tuần học» 42) ⇒ ML ×1.05 · chỉ-AI ×1.05 · MT prompt 0.55 / ai 0.15 («tuần học» 2) ⇒ ML ×1.65 · chỉ-AI ×0.45 · MB prompt 0.35 / ai 0.35 («tuần học» 42) ⇒ ML ×1.05 · chỉ-AI ×1.05. ⇒ MT: số có phiếu ML ×1,65, số chỉ có AI ×0,45 — lệch giữa các
  miền do một ô dữ liệu bỏ quên. Phát lại: lớp này đổi 0/90 lượt chọn trong 30 ngày (số đứng đầu MT đều có phiếu ML nên hệ số như nhau) — lỗi vẫn
  là lỗi: đổi được ngay khi một số chỉ có AI vào cạnh tranh.
- **Lớp quyết định nhiều nhất là lọc nóng/lạnh:** riêng nó đổi bộ 2 số combo 60/90 · đổi số #1 46/90
  (MN 13/30 · MT 19/30 · MB 28/30).
- **Lọc nóng/lạnh** (`_apply_hot_cold_post_filter`): z tần suất 30 ngày ⇒ lạnh ×0,3 / mát ×0,7 / ấm ×1,2 / nóng ×1,5 rồi sắp lại — đúng loại «nóng/lạnh»
  V11001 đã gỡ khỏi prompt; kiểm nguồn 7 năm (V11212) không thấy «số nóng» có lợi thế.
- **Đường tới số chính thức:** combo-super là 1 trong 10 phiếu official (QD-087) — mọi lớp trên đi vào bundle qua đúng một phiếu.

> ⚠ **RÚT LẠI — RL-106 (06/12/2026, V11290)** — «lạnh ×0,3» SAI: mã đang chạy nhân LẠNH ×0,6 (combo_super.py:669); ×0,3 chỉ còn trong chú thích cũ (combo_super.py:607) — sổ theo dõi đã ghi từ 21/08 (FU-394 · QD-069: nhánh ×0,3 là mã chết). Đúng: lạnh ×0,6 · mát ×0,7 · ấm ×1,2 · nóng ×1,5.

> ⚠ **RÚT LẠI — RL-107 (06/12/2026, V11290)** — «MT: ML ×1,65 / chỉ-AI ×0,45» SAI: hệ số Knowledge Weights lấy MAX theo loại nguồn và mệnh đề combo_super.py:2244 cộng pw·3 cả cho số chỉ-AI ⇒ MT ×1,65 cho MỌI số (nhân đều, không đổi thứ hạng); MN/MB hệ số 1,05 không vượt ngưỡng |m−1| > 0,05 (combo_super.py:2249) nên không áp ⇒ KW hiện gần như không có tác dụng — khớp phát lại «tắt KW 0/90» (V11281).

**Phát lại 30 ngày** (05/11 → 04/12, 90 miền-ngày đủ 5 biến thể; bản sao máy chủ, mã đang phục vụ, chặn mạng + cấm gọi provider: gọi provider 0 ·
gọi mạng 0; WR / BT nhìn qua view `date < D`, mốc = giờ bắt đầu lượt combo đã lưu, pool AI như ngày đó — khung của bộ phát lại V11222).
Tái lập: V0 (đủ lớp) = 2 số combo đã lưu ở 11/90 miền-ngày — từ 02/12 (mã V11222) 9/9; bundle
official phát lại với combo V0 = bundle đã lưu: BT 80/90 · lô 2 số 58/90 — tách: từ 02/12 BT 9/9 · lô
9/9; trước 02/12 combo đã lưu chạy mã cũ (khác số V0 ở 79/81 ngày) nên bundle lệch là đúng chờ đợi — ở
2 ngày combo trùng, bundle khớp 2/2.

| biến thể (so với V0 đủ lớp) | đổi bộ 2 số combo | đổi số #1 combo | theo miền (đổi bộ 2 số) |
|---|---|---|---|
| tắt PHASE 6 (trọng số học) | 5/90 (6%) | 7/90 | MN 1/30 · MT 4/30 · MB 0/30 |
| tắt Knowledge Weights | 0/90 (0%) | 0/90 | MN 0/30 · MT 0/30 · MB 0/30 |
| tắt lọc nóng/lạnh | 60/90 (67%) | 46/90 | MN 13/30 · MT 19/30 · MB 28/30 |
| tắt cả ba lớp | 60/90 (67%) | 46/90 | MN 13/30 · MT 19/30 · MB 28/30 |

Bundle OFFICIAL — chỉ thay 2 số combo V0 bằng V4 (tắt cả ba), mọi điều kiện khác giữ nguyên: **đổi BT 7/90 · đổi lô 2 số
16/90** (10/11 MB 83→09; 15/11 MT 71→61; 22/11 MT 21→27; 23/11 MB 79→42; 24/11 MT 35→89; 27/11 MT 42→98; 28/11 MB 43→27).

> ⚠ **RÚT LẠI — RL-108 (06/12/2026, V11291)** — «bạch thủ / BT official đổi 7/90 · lô 16/90» KHÔNG phải số FINAL đã công bố bị đổi — đó là số PHẢN THỰC TẾ (combo chạy mã hiện tại trên câu trả lời đã lưu cho cả 30 ngày rồi bỏ phiếu lại); chữ «official» làm đọc nhầm. Trên FINAL đã công bố tái tạo đúng (02/12 MT → 05/12 MB, 11 miền-ngày): tắt cả ba lớp ⇒ **BT 0/11** (tắt riêng nóng/lạnh 1/11). Phản thực tế đo lại 06/12 (bước 0 tái tạo FINAL 90/90, đội bỏ phiếu đúng từng ngày): BT 6/90 · lô 13/90 · ≥ 1 thẻ 25/90 (dựng theo cách V11281 vẫn ra 7/90, khác 2/7 ngày) — docs/phien_20261206/phat_lai/TAC_DONG_FINAL.md. «2 số combo đổi 60/90» cũng là phản thực tế.

Giới hạn đã biết: `pattern_effectiveness` và Knowledge Weights không có lịch sử theo ngày ⇒ phép đo áp **tham số hôm nay** lên 30 ngày câu trả lời đã lưu
(đo «lớp ẩn hiện tại đổi bao nhiêu», không tái lập từng lượt cũ). Không chấm trúng/trượt các ngày đổi: QD-085 G1 — đổi cách chọn không đổi kỳ vọng; câu
hỏi ở đây là **minh bạch** (combo có đúng là «gộp câu trả lời chính thức» như QD-089 Câu D-1 mô tả không), không phải lợi thế.

### 3.2 Điểm 2 — bằng chứng prompt

- V11269 tự ghi: «payload không lưu nguyên văn ở đâu (chỉ mã băm + độ dài)»; bộ đếm nhiễm `runtime_prompt_contam_hits` chỉ 5 dấu và «không có dấu nào
  của khối luật MB» ⇒ V11269 đã dựng phép đóng riêng cho FU-300 (mã + độ dài + phía số). Bài phân tích đọc đúng.
- V11266 đã có bảng khối TRƯỚC/SAU đủ (khối bỏ · khối giữ · khối «ĐIỀU KIỆN» thêm: miền · thứ · đài · số đuôi lô · hạn chốt · giờ xổ · nguồn + độ trễ ·
  nền · trạng thái bằng chứng).
- Yêu cầu của anh mà ma trận phải đối chiếu — A-10 (04/09/2026 23:27, chép ở Notion «Current Control»): prompt thuần ngữ cảnh «vẫn chứa điều kiện / quy
  tắc / quy luật đúng miền × thứ × station-set / source-prize × lag × cutoff để model tự lập luận»; bộ số tổng hợp / top-k / ranking phải chuyển thành
  điều kiện trung lập có provenance · baseline · sample · uncertainty · evidence status, không chuyển sạch được thì bỏ; cửa sổ từng ô thiếu bằng chứng ghi
  `NO_VERIFIED_WINDOW`. **Chưa có** bảng đối chiếu từng vế với prompt đang phục vụ ⇒ FU-525.

### 3.3 Điểm 3 — lớp V10640 MN specialist

- Vị trí: trong `generate_final_bundle`, **sau** bỏ phiếu — đổi biến `bach_thu` của MN (RL-022: `main.py` ~10225 xây xếp hạng · ~10465 ghi đè). Chỉ đổi
  bạch thủ, không thêm số.
- Cấu hình máy chủ (đối chiếu 05/12, sha tệp máy chủ = kho `390de693c3e7fd77`): MN `{"enabled": True, "chooser": "specialist"}` · MT / MB `enabled: False`.
- Căn cứ giữ: **QD-081 6c** (anh duyệt 26/11/2026: «GIỮ ghi đè V10640 MN, đọc theo chênh so với không ghi đè», mốc đọc lại 26/02/2027 — FU-183).
  Số căn cứ cũ đã rút / tính lại: RL-072 (OD-20260801-A «+14,7tr» ⇒ theo nháy MN +24,5tr, 7/4, p 0,549 — trong cửa sổ chọn) · RL-071 (QD-081 6c
  «+14,7tr» ⇒ theo nháy +4,9tr, 7 cứu / 6 phá / 6 hoà, p 1,0; 30 ngày −14,7tr — luật cộng dồn từ 01/08 vẫn ra GIỮ) · RL-098 (đo tiến bạch thủ 175 ngày
  45,1% vs nền 43,0%, z +0,58, −14,8tr — không có lợi thế đo được).
- Gỡ về: đặt `"MN": enabled False` + khởi động lại. Anh đã quyết (QD-081 6c) ⇒ em không hỏi lại (A54); nếu anh muốn đọc lại sớm hơn 26/02/2027, nói
  một câu là em dựng phép đọc.

### 3.4 Điểm 4 — giao diện / tài liệu

Đúng ở mốc báo cáo V11280 (13:11): QD-096 (khung V98 dòng đã rút · nhãn MT · ô «Luật: TẮT» · huy hiệu) cài 21:41 tối nay; ảnh FU-523 (khung doctrine /du-doan-test
· ngày UTC · thẻ WR · khung V98) chờ anh duyệt NỘI DUNG — lời «có làm đi em» 12:24:38 là cho làm ảnh, không phải duyệt cài. Bài đọc đúng cả hai.

### 3.5 Mục 3 của bài — cách nói kết luận thống kê

Đúng: «không đủ bằng chứng lợi thế» khác «chứng minh mọi phương pháp ngang ngẫu nhiên». Chữ của QD-085 G1 là «không có quy luật **khai thác được**» — tức
90 phép đăng ký trước trên 7 năm không phát hiện, ở mức sức mạnh đã đo; em sẽ viết đúng như vậy, không viết «chứng minh không có». Riêng kỳ vọng âm
của lô (≈ −2%) là toán của bảng trả thưởng với kết quả xổ công bằng — không phụ thuộc phương pháp chọn.

### 3.6 Đính chính báo cáo V11280 của chính em (mục 3.9)

V11280 viết: «"WR" không nền còn được đổi thành trọng số học: `database.get_learned_weights` — `combo_super.py` gọi ở 1101 · 2191 · 2448 · 2652. Không đổi:
QD-085 G1». Câu đó **thiếu**: không nói 2191 (PHASE 6) **đổi điểm trước khi combo chọn số**, không nhắc Knowledge Weights + lọc nóng/lạnh, và đặt
đề xuất ① là «chỉ sửa cách hiển thị». Bài phân tích bắt đúng chỗ này. Không có con số nào của V11280 sai; phần mô tả được sửa ở bản này + FU-524.

## 4. Hướng xử lý và vì sao chọn

**FU-524 — anh quyết (không tự đổi: đây là đường chính thức).** Ba hướng:

| hướng | làm gì | đổi gì (phát lại 30 ngày) |
|---|---|---|
| **(A) gỡ cả ba lớp** — khuyến nghị | combo-super chỉ còn «gộp câu trả lời chính thức» đúng như QD-089 Câu D-1 mô tả: bỏ PHASE 6 · Knowledge Weights · lọc nóng/lạnh | 2 số combo đổi 60/90 lượt; BT official 7/90; lô 16/90 |
| (B) giữ nguyên | chỉ ghi nhãn đúng nghĩa (FU-523 a2) | không đổi |
| (C) gỡ một phần | ví dụ chỉ gỡ lọc nóng/lạnh + sửa lỗi «tuần học» | 2 số combo đổi ~60/90 (riêng lọc nóng/lạnh) |

> ⚠ **RÚT LẠI — RL-108 (06/12/2026, V11291)** — «bạch thủ / BT official đổi 7/90 · lô 16/90» KHÔNG phải số FINAL đã công bố bị đổi — đó là số PHẢN THỰC TẾ (combo chạy mã hiện tại trên câu trả lời đã lưu cho cả 30 ngày rồi bỏ phiếu lại); chữ «official» làm đọc nhầm. Trên FINAL đã công bố tái tạo đúng (02/12 MT → 05/12 MB, 11 miền-ngày): tắt cả ba lớp ⇒ **BT 0/11** (tắt riêng nóng/lạnh 1/11). Phản thực tế đo lại 06/12 (bước 0 tái tạo FINAL 90/90, đội bỏ phiếu đúng từng ngày): BT 6/90 · lô 13/90 · ≥ 1 thẻ 25/90 (dựng theo cách V11281 vẫn ra 7/90, khác 2/7 ngày) — docs/phien_20261206/phat_lai/TAC_DONG_FINAL.md. «2 số combo đổi 60/90» cũng là phản thực tế.

Vì sao khuyến nghị (A): ba lớp dựa trên số không nền / nhãn sai / một lỗi tính tuần và một luật «nóng/lạnh» mà anh đã gỡ khỏi prompt; QD-085 G1 ⇒ đổi
không làm kỳ vọng tốt hay xấu đi, nên lý do duy nhất để chọn là **minh bạch và đúng mô tả**. Cài: khung bảo trì (gợi ý 13/12 cùng FU-462), phép máy +
thử chặn (RM-15), phát lại trước/sau, kiểm sống lượt combo đầu tiên.

**FU-525 — em làm, chỉ đọc (hạn 08/12):** (1) ma trận A-10 → khối prompt đang phục vụ (dump từ hàm đang phục vụ — RM-14) → nguồn / mốc chốt → có /
thiếu / chưa kiểm; (2) bản đồ đầu-cuối: nguồn vào → 3 AI + phiếu không-token → combo (3 lớp ở mục 3.1) → bỏ phiếu → ghi đè V10640 MN → FINAL → /choi →
chấm, mỗi chặng một dòng mã + một lượt thật trước mốc chốt. Việc lưu nguyên văn payload prompt (bài đề xuất gián tiếp) là đổi mã ⇒ trình anh kèm (1).

## 5. Đã làm gì (CODE_DID)

Không đổi mã chạy. Tệp mới (kho riêng `docs/phien_20261205/lop_an_combo/`): `do_lop_an_vps.py` (bộ phát lại 5 biến thể — dựa khung an toàn V11222) ·
`chay_do_lop_an.py` (dựng bản sao + chạy) · `tom_tat_lop_an.py` (+ `tom_tat_lop_an_out.txt`) · đầu ra phát lại 2 ngày (thử) + 30 ngày ·
`ghi_tai_lieu_ra_phan_tich.py`. Đọc (chỉ đọc): mã `combo_super.py` · `knowledge_weights.py` · `database.py` · `_v10640_official_perslice_override.py`;
nhật ký máy chủ lượt combo MN 05:15; sổ rút lại RL-022 · 071 · 072 · 098; QD-081; báo cáo V11266 · V11269 · V11274; trang Notion «Current Control».

## 6. Cổng kiểm

Phát lại: `DO_LOP_AN_FU524=DAT` (gọi provider 0 · gọi mạng 0 · lỗi 0); tái lập V0 = số đã lưu 9/9 từ 02/12 · bundle
BT 80/90. Cổng phiên: `_v11085` · `_v11088` · `_v11027` · cổng báo cáo ① ② V11281 · `_v11062 --kiem` · `_v10920` (kết quả ghi ở commit).

## 7. Vướng vấp

- Báo cáo V11280 (của chính em) mô tả thiếu đường trọng số học — mục 3.6. Gốc: em đếm chỗ gọi `get_learned_weights` mà không đọc thân từng chỗ (§60.2 câu 1
  «ai còn trỏ tới thứ này» — phải đọc tới chỗ dùng, không dừng ở chỗ gọi).
- «Số tuần học» của Knowledge Weights: lần đầu tưởng MT «mới học» thật; đọc hàm mới thấy MIN(last_updated) — mục 3.1.

## 8. Gỡ về

Không áp dụng — không tệp chạy nào đổi. Bản sao phát lại trên máy chủ (`<tệp tạm>`) xoá sau khi đo: `chay_do_lop_an.py --xoa`.

## 9. Theo dõi tiếp

- **FU-524** (`OWNER_DECISION_NEEDED` · hạn 13/12): 3 lớp ẩn combo-super — (A) / (B) / (C). Chặn ở: owner.
- **FU-525** (`READY_TO_BUILD_MEASUREMENT_ONLY` · hạn 08/12): ma trận A-10 + bản đồ đầu-cuối (chỉ đọc). Chặn ở: không.
- **FU-523** chờ anh duyệt ảnh · **QD-096** cài 21:41 · **FU-486** 17:45 · **FU-520** 20:35 · **FU-233 + FU-521** 07:05 06/12 · **FU-183** đọc lại V10640 MN
  26/02/2027 (QD-081 6c) · TanPhatAI: trang Notion «Current Control» còn mốc V11261.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14:32:04 «Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em» · A-10 (04/09/2026 23:27, qua Notion) · QD-089 Câu D-1 · QD-081 6c | `docs/SO_TUONG_TAC_OWNER.md` · sổ quyết định · Notion «Current Control» (chỉ đọc) |
| `CODE_DID` | combo-super đổi điểm qua PHASE 6 · Knowledge Weights · lọc nóng/lạnh trước khi chọn; phát lại 30 ngày mục 3.1 | `combo_super.py` · `knowledge_weights.py` · `database.py:4530` · `do_lop_an_2026-11-05_2026-12-04_dau_ra.txt` |
| `DOC_SAID` | QD-089 Câu D-1 / CLAUDE.md §59: «combo-super … đọc câu trả lời chính thức đã lưu … rồi gộp»; V11280 mục 3.9 «chỉ sửa cách hiển thị» | sổ quyết định · `CLAUDE.md` §59 · REPORT_V11280 |

**Lệch (finding bắt buộc):** `DOC_SAID` («chỉ gộp câu trả lời chính thức») ≠ `CODE_DID` (gộp + 3 lớp đổi điểm) — mục 3.1, chờ anh quyết ở FU-524.
`DOC_SAID` (V11280 mục 3.9) thiếu so với `CODE_DID` — đính chính mục 3.6. `OWNER_SAID` (A-10) ↔ `CODE_DID` (prompt) chưa đối chiếu từng vế — FU-525.

TanPhatAI cần làm: thêm FU-524 (`OWNER_DECISION_NEEDED`, hạn 13/12) và FU-525 (hạn 08/12) vào sổ theo dõi; ghi đính chính V11280 mục 3.9 (đường trọng số học
có đổi điểm combo); cập nhật trang Notion «Current Control» (còn mốc V11261 · «107 vị trí chưa kiểm» đã làm ở V11263); không có mã đi trước tài liệu trong bản này.
