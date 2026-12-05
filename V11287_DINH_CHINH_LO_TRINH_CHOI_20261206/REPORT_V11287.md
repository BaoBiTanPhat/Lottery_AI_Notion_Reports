# V11287 — Đính chính lộ trình V11286 (RL-104) + kiểm ngược phản biện: lớp chỉnh phiếu AI ngoài combo có thật (31/36 phiếu bị chỉnh) · 13/12 chỉ là đề xuất · FU-493 không chặn · /choi thiếu số cược phụ và dấu trúng/trật (06/12/2026)

> ⚠ **RÚT LẠI — RL-105 (06/12/2026, V11290)** — «31/36 phiếu AI … lưu khác câu trả lời gốc» ĐẾM THIẾU: ở MB trần strength 6,0 được áp NGAY TRÊN câu trả lời model TRƯỚC khi lưu analysis_text (gpt_analyzer.py:6502–6515) — phép so analysis_text ↔ cột lưu không thấy các lần hạ này. Nhật ký «[MB-HARD] Capped» 02–05/12: 04/12 gpt-oss 8,0 → 6,0 · 05/12 gemini 6,5 · gpt-oss 7,0 · claude 7,0 → 6,0 ⇒ đúng là ≥ 34/36 (docs/phien_20261206/ban_do/c2_ba_ai_chinh_thuc_out.txt mục [F]). Kết luận «phiếu AI bị chỉnh nhiều lớp» giữ nguyên, nặng hơn.

> Phiên: 06/12/2026 rạng sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc mã ĐANG CHẠY (sha bỏ CR khớp máy chủ ở mọi tệp
> đã trích) + phép đo chỉ đọc trên DB máy chủ (mode=ro, query_only). Không đổi mã, không cài. Không chấm trúng/trượt để chọn phương án (QD-085 G1).

## 1. Tóm tắt

- **V11286 (00:03) ghi lộ trình khi tác nhân phản biện chưa xong.** Phản biện (00:09) nêu 7 mục xếp sai nhóm + 4 việc sót; em cho **6 tác nhân kiểm ngược**
  (đọc đúng dòng mã đang chạy, đo lại trên DB máy chủ, script tái lập được): **41 ý đúng · 21 đúng một phần · 2 sai · 2 chưa kiểm được**.
- **RÚT LẠI RL-104** — ghi chú đã gắn NGAY DƯỚI câu sai trong V11286 (kho riêng + công khai), CHANGELOG, SSOT, sổ theo dõi:
  13/12 không phải luật của anh (là đề xuất của em, anh chưa chốt) · các mốc 14/12 · 20/12 · 10/12 · «6/33 chặn» · «6 đóng được ngay» · số 61,3% nói quá
  chính xác · mốc 20/02 chỉ là manh mối · lý do câu hỏi đếm lặp viết thiếu (mục RÚT LẠI cuối báo cáo).
- **Phát hiện đã kiểm, đổi lộ trình:**
  1. **5 lớp chỉnh phiếu AI nằm NGOÀI combo** (hiệu chỉnh strength · cộng/trừ nóng-lạnh · guard hạ CHỐT · trần MB 6,0 · hệ số verdict/làn trong bundle): 02–05/12
     **31/36 phiếu AI chính thức** lưu strength/verdict khác câu trả lời gốc; **8 phiếu CHỐT bị hạ SKIP**; combo-super SKIP **48/48**; trong một bundle trọng
     số phiếu chênh nhau trung vị **5,7 lần** — «10 phiếu» không ngang nhau. Lớp cộng/trừ nóng-lạnh **chưa từng được trình anh** (QD-037 chỉ phủ prompt).
  2. **Trang Cài đặt** còn lối đổi chữ prompt AI chính thức và ngưỡng guard **không cần mã QD** (chưa ai dùng từ 25/02/2026); ô «Fix 7» hiện **5** trong khi MB
     chạy **6**, và sửa ô đó không có tác dụng.
  3. **Ngày cửa sổ bảo trì tháng 12: anh chưa chốt**; câu «phải sang 01/2027» của phản biện SAI (G6 tháng 12 đã chạy 01/12).
  4. **FU-493 không chặn FINAL** (gia cố, rủi ro thấp–trung bình, chưa xảy ra) — tài liệu FINAL sẽ ghi rủi ro còn lại.
  5. **/choi** (anh báo 00:33): bundle chính thức **CÓ SẴN** số xiên 2 · xiên 3 · 3 càng và trạng thái dò, nhưng trang **không lấy ra**; sau 00:00 thẻ hiện số hôm
     trước mà **không có ✓/✗** — sửa được bằng **một tệp tĩnh**, dùng API admin có sẵn (mục 3.6).
- **Cách làm từ nay** (theo bài dán 00:27 — em **rút «mặc định gỡ»**): một **bản đồ đầu-cuối** mỗi lớp một dòng, xếp 4 loại (mục 4.2), có cột «giá trị/chức năng
  có thể mất nếu bỏ» → đo tác động khi tắt → gói thay đổi + ngày cài đề xuất → **anh duyệt một lần**. **Chưa cam kết ngày FINAL.**
- **Lúc này anh chỉ cần:** duyệt ảnh /choi khi em gửi (đang dựng bằng mã thật + số thật 05/12).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 00:33:09 | *"Xem dùm anh ảnh đính kèm có vẻ còn thiếu soát đó em, nếu /choi mà thiếu sót này thì không được rồi."* + ảnh /choi có chữ: *«Xiên 2,3 ,3 càng số đâu? · 2 số thì có 2 option của xiên 2,3, 3 càng · Hết giờ xổ verify xong sao không stick xanh đỏ nếu trúng , trượt chứ em»* | YÊU_CẦU (**bản này**) |
| 06/12 00:27:41 | *"Xem tiếp dùm anh"* + bài phân tích dán (không «mặc định gỡ»; rà 4 loại; chưa chốt ngày cửa sổ) | HỎI (**bản này**) |
| 06/12 00:20:16 | *"Xem tiếp phân tích bên dưới, sau đó đề xuất tiếp theo là gì , phần em tự xử là gì ? cần anh quyết điều gì? đi lẹ đi em làm gì mà cả tuần tốn token liên tục mà sao vẫn lâu vậy em"* + bài phân tích dán | YÊU_CẦU (**bản này**) |
| 05/12 23:50:18 | *"Xong chưa em?"* | HỎI (V11286) |

Hai bài dán là dữ liệu đầu vào (người viết xưng «em», tự ghi chưa kiểm độc lập máy chủ). Đoạn mẫu «anh có thể gửi nguyên văn» trong bài 00:27 — anh CHƯA gửi như lời
của anh; em dùng các ý em đồng ý làm kế hoạch của em (mục 4).

## 3. Đào bới / phát hiện

### 3.1 Kiểm ngược từng ý (6 cụm · `docs/phien_20261206/phan_bien/kiem_nguoc.json` · script k1…k6 chạy lại được)

| cụm | ý | phán quyết | điều đúng (rút gọn) |
|---|---|---|---|
| K6 FU-429 · FU-521 | K6a.1 | **DUNG** | main.py:10410–10423 là lớp V10640 (chỉ MN bật, `_v10640_official_perslice_override.py:67`). Lớp này đổi bach_thu và top_score, nhưng ba trường vẫn tả ranked[0]: top1_reason (10539, 10550–10554), dropped_main_candidate_reason (10541–10549, kéo theo near_miss_an… |
| K6 FU-429 · FU-521 | K6a.2 | **DUNG** | Đúng với 1541–1579 (Main-selection · Vote class · Candidate rơi khỏi BT); toàn khối chỉ admin thấy (1502–1601). Kế hoạch FU-429 (FOLLOW_UP_TRACKER.md:10310–10314) mới tính lại 3 trường cộng generation_method, chưa phủ du-doan.html:1530/1536/1604 (topVoters lấy… |
| K6 FU-429 · FU-521 | K6a.3 | **DUNG** | Xiên theo ranked là thiết kế hiện hành (Card 4 «top1 + top2»). FU-429 ghi «Đổi số: không», nên phép nghiệm thu phải so từng byte bach_thu · lo2 · lo3 · xien2 · xien3 · top_score giữa mã cũ và mã mới. Cấm tiện tay «sửa» xiên theo bạch thủ: làm thế là đổi số và … |
| K6 FU-429 · FU-521 | K6b.1 | **DUNG** | MN 05/11–05/12: 3/31 bundle bị ghi đè (07/11 65→52 · 11/11 92→04 · 14/11 85→19); từ 15/11 đến 05/12 không lần nào (21 bundle). MT/MB 0/31. Từ 01/08 có 19 ngày MN, giảm dần theo tháng: 9 → 4 → 3 → 3 → 0. |
| K6 FU-429 · FU-521 | K6b.2 | **DUNG** | Lớp vẫn chạy; từ 15/11 nó chọn trùng ranked[0]. Đây là phát lại xấp xỉ: mã thật xét tới hạng 12 (`_materialize_experimental_preview_shadow.py:213` `ranked[:12]`), còn phép phát lại chỉ có top-10 đã lưu. Vì lỗi bị nuốt, nên ghi override_basis cả khi KHÔNG đổi s… |
| K6 FU-429 · FU-521 | K6b.3 | **DUNG** | Khoảng 51% (tỉ lệ 31 ngày) đến 68% (tỉ lệ từ 01/08), với giả định các ngày độc lập; n nhỏ (RM-04). Chừng đó đủ để kết luận: kiểm sống không thể là điều kiện đóng duy nhất của FU-429. |
| K6 FU-429 · FU-521 | K6b.4 | **MOT_PHAN** | Nghiệm thu FU-429 gồm ba phần. (A) Phát lại trên bản sao thư mục (DB chép), chạy mã CŨ và mã MỚI cho MN 07/11 · 11/11 · 14/11, cộng ít nhất 3 ngày không ghi đè (ví dụ 15/11 · 01/12 · 05/12). Bước 0: mã cũ phải tái tạo đúng ranked_numbers[0] và bach_thu đã lưu;… |
| K6 FU-429 · FU-521 | K6b.5 | **MOT_PHAN** | Quy mô hiện nay: 3/93 bundle (MN 3/31) trong 05/11–05/12, và 19 ngày MN kể từ 01/08. 27,9% là số của ngày 23/08; theo RM-21, hằng số chỉ đúng cho cửa sổ đã đo nó. |
| K6 FU-429 · FU-521 | K6c.1 | **DUNG** | S1 và S3 cứng miền MN (dòng 77/86/123). S2 không phụ thuộc miền. S4 đếm cả ngày, nhưng lúc 07:05 chỉ gồm lượt combo MN 05:15. Điều kiện đóng ghi ở tracker:102 cũng chỉ là MN. |
| K6 FU-429 · FU-521 | K6c.2 | **DUNG** | MT có trường từ lượt combo chiều 06/12; 01–05/12 lượt này rơi vào 16:35–16:42. MB có trường từ lượt khoảng 17:30–17:34. «16:40 · 17:33» là giờ của ngày 05/12, không phải giờ cố định. |
| K6 FU-429 · FU-521 | K6c.3 | **DUNG** | 07:05 đóng được theo điều kiện đã đăng ký, ghi tầng RUNTIME_PROVEN cho MN. MT/MB lúc đó chỉ ở tầng DEPLOYED (cùng đường mã combo_super.py:2559–2562) và phải ghi rõ phạm vi này (RM-12). Muốn tuyên bố «ba miền» thì thêm tham số miền vào kiem_song_fu521.py rồi ch… |
| K6 FU-429 · FU-521 | K6c.4 | **DUNG** | Kiểm sống FU-521 phải chạy sau 07:00 giờ VN; 07:05 đạt điều này. Lỗi ranh giới ngày thuộc điểm (6) của FU-523 (ngày VN, thử 00:00/07:00) — cần thêm ca «mở trang trước 07:00» vào phép thử. |
| K6 FU-429 · FU-521 | K6-giocong | **CHUA_KIEM_DUOC** | Không kết luận được giờ công. Nếu nhận thêm hai chỗ đọc ranked[0] và phép phát lại có đối chứng dương thì phải ước lại giờ công FU-429. |
| K4 định nghĩa WR + phiếu MB | K4a.1 | **DUNG** | prediction_guard.py:90–130 `get_model_rolling_wr` đọc bảng predictions theo model + miền, cửa sổ date ≥ vn_now − 14 ngày, lấy mọi dòng status ≠ PENDING (không lọc lane). Tử số là số dòng hit_count > 0 (ít nhất 1 số trúng), mẫu số là số dòng, cần ≥ 3 dòng. `app… |
| K4 định nghĩa WR + phiếu MB | K4a.2 | **DUNG** | strength_calibrator.py:96–183 `_get_dynamic_calibration` đọc predictions theo model + miền, date ≥ datetime.now() − 14 ngày (giờ máy chủ), status ≠ PENDING, cần ≥ 5 dòng. «Trúng» là status='WIN': bộ 2 số phải trúng cả hai, PARTIAL tính là trượt. Hệ số 0,3–1,5 … |
| K4 định nghĩa WR + phiếu MB | K4a.3 | **DUNG** | main.py:10131–10137: effective_weight lấy bt_weight khi model có ≥ 5 mẫu BT trong 30 ngày. bt_weight đến từ get_model_bt_rates (database.py:3344–3431): «trúng» khi main_numbers[0] nằm trong hit_numbers, mẫu là mọi dòng W/L/P, rồi chia cho Σbt_rate của mọi mode… |
| K4 định nghĩa WR + phiếu MB | K4a.4 | **DUNG** | combo_super.py:564–588 `_get_dynamic_win_rates` = (2·WR 7 ngày + WR 30 ngày)/3, trong đó WR là get_model_win_rates (nửa điểm PARTIAL, bảng predictions, không lọc lane). Kết quả thành trọng số thích nghi 0,3–2,0 ở PHASE 3 (:1570–1640). Bước chọn 3 nguồn combo (… |
| K4 định nghĩa WR + phiếu MB | K4a.5 | **MOT_PHAN** | Phần hiển thị có ít nhất 7 cách tính «WR», không phải 4. Chỉ huy hiệu «xx% 30d» ở /app (get_model_warnings → get_model_win_rates(miền, 30)) dùng đúng hàm mà bundle dùng cho trọng số WR dự phòng và ngưỡng phạt SKIP (main.py:9919, 10135, 10148), và combo dùng ch… |
| K4 định nghĩa WR + phiếu MB | K4a.6 | **CHUA_KIEM_DUOC** | Không nên dùng lý do «định nghĩa WR lái phiếu» để chuyển FU-496 sang CHAN_FINAL, vì sửa hiển thị không chạm trọng số phiếu (K4a.5). Muốn xếp FU-496 vào CHAN_FINAL thì phải lấy lý do là /app và /accuracy cũng được tính là «giao diện chính». Định nghĩa final hiệ… |
| K4 định nghĩa WR + phiếu MB | K4b.1 | **DUNG** | Ba ML meta-learning, xgboost, random-forest học đặc trưng cross_region_momentum từ MT với date < D (meta_data_collector.py:594–597 không truyền cờ nên dùng mặc định False ở :444, dẫn tới phép `<` ở :244). Lượt rerun_post_mt cho MB (scheduler.py:6321–6333) truy… |
| K4 định nghĩa WR + phiếu MB | K4b.2 | **SAI** | LSTM của MB không học MT; nó chỉ học đuôi MB (lstm_data_builder.py:251). Ở lượt rerun_post_mt, LSTM được cộng tay +0,05 xác suất cho 2–3 đuôi giải ĐB của MT(D) (lstm_predict.py:188–203; scheduler.py:6184–6197). Đây là điều chỉnh viết tay, không có trong lúc họ… |
| K4 định nghĩa WR + phiếu MB | K4b.3 | **DUNG** | smart-ensemble (top-2 ML theo BT 30 ngày, scheduler.py:2896–2922) và smart-ml (xgb + rf) chạy lại ở rerun_post_mt với include_same_day_cross=True và fresh_cross_tails (scheduler.py:6238–6273), nên thừa hưởng nguyên lệch của các ML thành phần. |
| K4 định nghĩa WR + phiếu MB | K4b.4 | **MOT_PHAN** | D1b đã có vế «lượt 17:30 rerun_post_mt của ML MB dùng MT(D)». Cần bổ sung: (1) meta/xgb/rf học với MT tới D-1 (meta_data_collector.py:594–597, :444, :244), nên lượt chốt lệch đặc trưng so với lúc học; (2) sửa cơ chế LSTM: không học MT, lượt chốt cộng tay +0,05… |
| K4 định nghĩa WR + phiếu MB | K4c.1 | **DUNG** | Bundle MB 02, 03, 04, 05/12 đều có 6/10 phiếu lấy từ dòng rerun_post_mt (meta-learning, lstm, xgboost, random-forest, smart-ensemble, smart-ml); 4 phiếu còn lại (claude-opus-4-6, gemini-2.5-flash, gpt-oss-120b, combo-super) từ ai_chain. Nguồn: final_bundles.so… |
| K4 định nghĩa WR + phiếu MB | K4c.2 | **DUNG** | Kết quả ML đã lệch MT(D) đi vào 6/10 phiếu MB trực tiếp, và vào phiếu thứ 7 (combo-super) qua 1–2 nguồn rerun_post_mt mỗi ngày 02–05/12. 3 phiếu AI MB (ai_chain) chạy sau khi có MT(D) và dùng MN(D) + MT(D) trong prompt theo thiết kế (scheduler.py:5879–5888); đ… |
| K1 trang Cài đặt | K1a | **DUNG** | POST /api/analysis-rules (main.py:6407–6417, mã đang chạy) ghi mọi khoá có trong thân yêu cầu vào nhóm 'rules', kể cả các khoá không có trên trang như rule_min_strength_for_chot_MN/MT/MB. Route chỉ cần quyền admin, không có khoá theo QD. Khoá theo QD hiện có (… |
| K1 trang Cài đặt | K1b | **MOT_PHAN** | Trên đường AI official đang chạy (lane=all): - rule_skip_threshold và rule_confirm_threshold viết lại 3 dòng ngưỡng ở mục 8 của SYSTEM_PROMPT_THUAN (gpt_analyzer.py:2073–2075, qua _ap_nguong_strength 2013–2032). Prompt đang gửi ghi ≥8 / 6–7,9 / <6, khác chữ gố… |
| K1 trang Cài đặt | K1c | **DUNG** | Ô Fix 7 (settings.html:2422–2437) chỉ đọc và ghi một khoá chung là rule_min_strength_for_chot (settings.js:806 và 836). prediction_guard.py:62–87 ưu tiên khoá theo miền, và Fix 7 luôn gọi kèm miền (dòng 329). Vì DB có đủ ba khoá miền (MN 5, MT 5, MB 6), sửa ô … |
| K1 trang Cài đặt | K1d | **DUNG** | DB máy chủ ngày 06/12: Fix 7 chung 5, MN 5, MT 5, MB 6; skip 6, confirm 8; brave 0; cluster/mirror/cross bật; 6 công tắc thống kê bật; custom prompt 2700 ký tự (chỉ lưu trữ). Nhóm rules không đổi từ 25/02/2026; ba khoá theo miền không đổi từ 14/02/2026. |
| K1 trang Cài đặt | K1e | **MOT_PHAN** | Nhãn DEPLOYED_PENDING_LIVE_VERIFY ở khối mới nhất của FU-500 (FOLLOW_UP_TRACKER.md:4284) đã cũ. Phần V11224 đã được kiểm trên mã đang phục vụ ngay sau khi cài 02/12 10:46: xoá luật 409, chạy tay 423, prediction_mode khoá HYBRID. Riêng khung cấm Reload/Retrain … |
| K1 trang Cài đặt | K1f | **MOT_PHAN** | Các khoá vẫn đổi được đường official mà không cần mã QD: - auto_scheduler - schedule_mn/mt/mb - ai_predict_mn_time - free_predict_time - retrain_day/retrain_time, cùng nút Reload và Train lại khi ngoài khung cấm - rule_skip_threshold, rule_confirm_threshold - … |
| K3 lớp chỉnh phiếu AI (số DB) | K3a | **DUNG** | Đo trên DB máy chủ (đọc 06/12 00:27): 31/36 phiếu AI chính thức 02–05/12 lưu strength/verdict khác câu trả lời gốc. Gồm 23 phiếu chỉ khác strength, 1 phiếu chỉ khác verdict, 7 phiếu khác cả hai; theo miền MN 12/12 · MT 12/12 · MB 7/12. Năm phiếu MB «không khác… |
| K3 lớp chỉnh phiếu AI (số DB) | K3b | **DUNG** | 8/36 phiếu có kết luận gốc CHOT_HA bị lưu thành SKIP. - 5 phiếu do Fix1 (WR 14 ngày tính hit_count>0 dưới 40%, prediction_guard.py:204-225). - 3 phiếu do Fix7 (strength sau calibrate + post_filter thấp hơn ngưỡng DB 5,0, prediction_guard.py:329-340). Cả 3 đều … |
| K3 lớp chỉnh phiếu AI (số DB) | K3c | **DUNG** | combo-super lưu SKIP ở 48/48 dòng 20/11–05/12 (16 ngày × 3 miền). Đây là verdict combo tự chấm (combo_super.py:2392-2416); guard cho qua (prediction_guard.py:191-195). Lưu ý chỉ đếm được dòng cuối còn lưu: UNIQUE(date, target_region, ai_model) nên lượt chạy tr… |
| K3 lớp chỉnh phiếu AI (số DB) | K3d | **DUNG** | Trong 02–05/12, smart-ensemble có 2 dòng còn lưu bị Fix7 hạ (02/12 và 03/12, đều miền MB, đều rerun_post_mt); log ghi 4 lần Fix7, trong đó 2 lượt đã bị ghi đè. smart-ml không bị Fix7 lần nào. Trong 20/11–05/12, smart-ensemble có 3 dòng / 10 sự kiện log, smart-… |
| K3 lớp chỉnh phiếu AI (số DB) | K3e | **DUNG** | Trong 12 bundle 02–05/12, hệ số verdict của 120 phiếu là: 1,5 × 87 · 0,7 × 22 · 0,4 × 6 · 1,0 × 5. Hệ số 1,0 thuộc về CHOT_1_SO/DE_XUAT của opus. Trọng số phiếu (effective BT/WR 30 ngày × strength/10 × verdict × lane) chênh max/min trung vị 5,7 lần trong một b… |
| K3 lớp chỉnh phiếu AI (số DB) | K3-mo-ta-lop | **MOT_PHAN** | Giữa câu trả lời AI chính thức và lá phiếu có năm lớp, không phải bốn: 1. calibrate_strength (02–05/12 thực tế: động ×1,3 ở 14 phiếu, ×1,0 ở 10, bảng tĩnh ×0,75/×0,70 ở 12 qua nhánh strength_calibrator.py:176-177); 2. post_filter HOT/WARM/COOL (post_filter.py:… |
| K3 lớp chỉnh phiếu AI (số DB) | K3-post-filter-QD037 | **MOT_PHAN** | Lời owner ở QD-037 (06/08) chê chung gan/cold/hot. Quyết định ghi sổ chỉ gỡ ba thứ này khỏi prompt, và phần đó đã thi hành 03/12. Bản thân post_filter đã qua QD-069/FU-394, và lần đó chỉ cắt nhánh gan. Hiện post_filter vẫn chỉnh strength theo HOT +0,3 / WARM +… |
| K2 lớp chỉnh phiếu AI (mã) | K2a | **DUNG** | calibrate_strength (strength_calibrator.py:63-93) chạy trên 3 AI official (scheduler.py:4650-4658) và trên smart-ensemble/smart-ml (3107-3115 · 3431-3439). Hàm luôn thử hệ số ĐỘNG trước, khi có ≥5 dòng đã chấm của cặp model×miền trong 14 ngày. Cách tính: so tỉ… |
| K2 lớp chỉnh phiếu AI (mã) | K2b | **DUNG** | apply_hot_cold_filter (post_filter.py:122-172) chạy cho từng phiếu AI official ở cả ba miền (scheduler.py:4660-4673): +0,3 cho mỗi số HOT, +0,1 cho mỗi số WARM, −0,3 cho mỗi số COOL; COLD và NEUTRAL không đổi. Mỗi phiếu dịch tối đa ±0,6. Bước này chỉ đổi stren… |
| K2 lớp chỉnh phiếu AI (mã) | K2c | **MOT_PHAN** | Guard (prediction_guard.py:161-342) trên phiếu AI official gồm các bước sau. Fix1 (204-225): đổi CHOT_HA/CHOT thành SKIP khi WR (hit_count>0, 14 ngày, ≥3 dòng) dưới 40%; nếu thiếu mẫu thì trả về ngay và bỏ qua CONV/Fix5/Fix7. Fix7 (329-340): đổi CHOT_HA/CHOT t… |
| K2 lớp chỉnh phiếu AI (mã) | K2d | **DUNG** | generate_final_bundle (main.py:10140-10166) tính trọng số phiếu = hệ số BT/WR × strength/10 × hệ số verdict × hệ số làn. Hệ số verdict: CHOT/CHOT_HA ×1,5; SKIP/BO_QUA ×0,7 nếu model có bt_rate ≥25% hoặc WR ≥38% (30 ngày), nếu không thì ×0,4; mọi nhãn khác ×1,0… |
| K2 lớp chỉnh phiếu AI (mã) | K2e | **DUNG** | combo-super (combo_super.py:2392-2416) ra SKIP ở 48/48 lượt 20/11–05/12 và 198/198 lượt từ 01/10; lần CHOT_HA cuối là 25/07/2026. Mã không cấm CHOT_HA, nhưng từ V11222 pool chỉ còn 3 model nên CHOT là không thể. CHOT_HA chỉ đạt khi 2 ML (ở chế độ LOW thì cả AI… |
| K2 lớp chỉnh phiếu AI (mã) | K2f | **DUNG** | Guard chạy trên 5/10 phiếu: 3 AI (scheduler.py:4679-4700), smart-ensemble (3127-3148) và smart-ml (3445-3465); hai phiếu smart đều bị cộng phạt CONV vào strength và cũng đi qua calibrate_strength. combo-super có gọi guard nhưng bị bỏ qua ngay (prediction_guard… |
| K2 lớp chỉnh phiếu AI (mã) | K2g | **MOT_PHAN** | Nguyên văn trích đúng (QD-037, 06/08/2026). Nhưng QUYẾT ĐỊNH QD-037 chỉ phủ PROMPT (nhãn, quyet_dinh G1–G8, kiem_code quét prompt) và đã thi hành ngày 03/12. Lớp hậu lọc ±strength theo HOT/WARM/COOL (post_filter.py:125-164) nằm ngoài phạm vi quyết định đó. Lần… |
| K2 lớp chỉnh phiếu AI (mã) | K2h | **MOT_PHAN** | Hiệu chỉnh, hậu lọc, guard (K2a–K2c) và combo-super (K2e) chạy ĐÚNG MỘT lượt AI mỗi miền mỗi ngày, ở cả ba miền: MN lúc 05:15 (auto_daily); MT khoảng 16:35–16:41 (ai_chain, sau verify MN); MB khoảng 17:30–17:33 (ai_chain, sau verify MT). Bundle (K2d) chạy ở cả… |
| K2 lớp chỉnh phiếu AI (mã) | K2i | **MOT_PHAN** | Giữa câu trả lời của 3 AI và lá phiếu trong bundle, ngoài 4 bước phản biện nêu còn ba lớp: (5) trần strength MB 6,0 lúc ghi cho mọi model (database.py:2467-2473) — 12/12 phiếu AI MB 02–05/12 lưu 6,0, xoá mất tác dụng của hệ số ×1,3 và của hậu lọc; (6) nhãn ver… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5a-1 | **DUNG** | FU-493 (tracker:5121–5123, V11220): «… một model hỏng riêng lẻ không bị bắt (chưa xảy ra). Mức thấp–trung bình, không đổi số hôm nay». Nguồn soat_no_token.md:68–69 xếp D4 = TB, D5 = THẤP. Khối mới nhất tracker:4192–4201 (V11233) giữ nguyên mức đó, chỉ gộp thêm… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5a-2 | **MOT_PHAN** | Lưới đỡ 06:30 (cron «30 6 * * *») chỉ chống model CŨ (quá 8 ngày), không chống model HỎNG. Rủi ro D4/D5 hiện chỉ được giảm nhờ checkpoint V11184 giữ 6 bản, gỡ về bằng tay (_v10646_retrain_guard.py:106–108). Chưa có cổng kiểm hợp lệ, cũng chưa có gỡ về tự động … |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5a-3 | **MOT_PHAN** | Chỉ có một cổng GIỮ/BỎ bản học mới THEO AUC mới có thể va QD-085 G1 (và va QD-084 k6 nếu đọc rộng như THIET_KE:432). Với phạm vi đã phân loại (cố định seed · cổng kiểm hợp lệ · lưới đỡ xét mọi tệp · AUC chỉ để ghi lại), FU-493 không va quyết định nào. FU-446 b… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5a-4 | **DUNG** | FU-493 là việc GIA CỐ đường học lại của 4 ML bỏ phiếu chính thức (mức TB/THẤP, rủi ro chưa xảy ra), không phải điều kiện «chạy ổn định». Tài liệu FINAL phải ghi rõ rủi ro còn lại: học lại chưa cố định seed, chưa có cổng kiểm hợp lệ, gỡ về bằng tay từ checkpoin… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5a-5 | **MOT_PHAN** | Nếu FU-493 vẫn được coi là điều kiện final thì mốc sớm nhất phụ thuộc NGÀY CÀI. Cài ở một khung tối trước 13/12 thì kiểm sống ở lượt học CN 13/12 02:00; cài ngày 13/12 thì phải chờ lượt CN 20/12. Mốc 20/12 không bắt buộc. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5b-1 | **DUNG** | QD-038 (06/08) có ngay_ra_soat 2026-12-15. Trường ra_soat_20261203 ghi owner duyệt nhóm B ở QD-091 (02/12 23:38:43): «giữ; hạn rà mới 15/12 cùng FU-285». Đó là chữ đề xuất của agent trong bảng V11240 mà owner duyệt theo lô. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5b-2 | **MOT_PHAN** | FU-285 không chặn final. Không nên đóng lẻ sáng 06/12 với can_owner=false. Đóng ở lượt rà QD-038 (hạn chót 15/12, làm sớm hơn cũng được), kèm một dòng báo owner xác nhận QD-038 (§56: quyết định cũ hơn 30 ngày). |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5c-1 | **DUNG** | Ngày cửa sổ bảo trì tháng 12 CHƯA có lời owner chốt (QD-086 C12 không nêu ngày). 13/12 là đề xuất của agent (V11233, 02/12); owner chỉ đồng ý ngầm qua Câu 15 (FU-462). Câu ở REPORT_V11286.md:23 «theo luật của anh QD-086 C12 — chỉ sửa mã trong cửa sổ bảo trì th… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5c-2a | **DUNG** | «Sau G6» = sau lượt tổng kết tháng G6 chạy 20:30 ngày 1 (THIET_KE:118, :122). G6 tháng 12 đã chạy 01/12 20:30:01. Lịch §7 (THIET_KE:476) dùng CN 13/12 cho việc chuẩn bị F11 hoặc bắt đầu đóng băng mã, không ghi đó là ngày cửa sổ. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5c-2b | **SAI** | Theo đúng chữ thiết kế, cửa sổ tháng 12 là bất kỳ ngày nào sau G6 01/12 (F20 ghi thẳng «cửa sổ bảo trì tháng 12»). Không có căn cứ để dời sang 01/2027. Vế «sang 01/2027 nếu cửa sổ phải sau G6» trong nhận xét phản biện cũng sai theo lý do này. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5c-3 | **MOT_PHAN** | Không có lời owner về số lần khởi động lại. Quy ước đang dùng: gộp nhiều việc vào ÍT lần khởi động lại nhất (02/12), mỗi việc có phép kiểm riêng (C12), việc đổi số cài sau 18:45. Nếu ngày cửa sổ cần từ 2 lần khởi động lại trở lên thì báo owner một dòng. C12 kh… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5c-4 | **MOT_PHAN** | Ngày FINAL phụ thuộc ngày cài, mà ngày cài hiện có HAI cách đọc chưa thống nhất. Một là C12: chỉ sửa mã trong cửa sổ tháng. Hai là ghi chú «làm luôn từ nay … ngoài khung cấm» trong tệp owner duyệt 02/12, cùng với thực hành cài ngoài cửa sổ tháng (QD-093…096). Cần MỘT câu hỏi… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5d-1 | **DUNG** | QD-086 C7 (owner 01/12 10:02:06): khung cấm deploy 05:00–06:30 + 15:00–18:45; dời lịch MN sang 15:00 KHÔNG thi hành. Sổ chưa có kiem_code máy cho C7 (ghi_chu: «C7 · C8 khi sửa công cụ»). |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5d-2 | **DUNG** | Ba cổng hiện lệch nhau. `_v10997` cấm 15:00–18:45 (hở 05:00–06:30). Hook Cursor cấm 05:00–06:30 + 15:30–18:15 (hở 15:00–15:30 và 18:15–18:45). Claude Code không có cổng giờ deploy (FU-441 còn mở). Không cổng nào khớp đúng QD-086 C7. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5d-3 | **MOT_PHAN** | C7 đã thi hành trong ứng dụng (main.py:4536–4545, V11224: Reload/Retrain bị 423 trong 05:00–06:30 · 15:00–18:45), nhưng CHƯA thi hành ở công cụ deploy (`_v10997`, hook Cursor, Claude Code). F03 (P0) của thiết kế chưa làm và chưa có FU. Việc sửa `_v10997` + hoo… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5e-1 | **DUNG** | F05 (P0, THIET_KE:220, hẹn 30/11) chưa làm, chưa có mục theo dõi, chưa có tệp. Cần mở FU: một trang trong kho riêng, gồm quy trình khi model rơi, danh sách cấm dùng làm gỡ về (cửa khẩn cấp roster · cửa bảo trì …), bảng cờ/khoá nguy hiểm, và cách gỡ về từng gói… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5e-2 | **DUNG** | Mở cửa khẩn cấp (_v11185:283–296) thì danh sách gọi là toàn bộ TOKEN_MODELS = 6 model, gồm deepseek-reasoner · gemini-2.5-pro · gpt-5.4. Ở tầng cuối, gpt-5.4 bị chặn vì đang cách ly; deepseek-reasoner và gemini-2.5-pro bị gọi thật nhưng không được tính phiếu (… |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5e-3 | **DUNG** | QD-084 (7): «dọn 3 cờ official chết (bỏ cờ, không dừng hẳn)…», được owner duyệt theo khuyến nghị ngày 27/11. Quyết định không nói gì về cửa khẩn cấp; lý do cửa khẩn cấp là chú thích của agent ở model_registry.py:129–131. |
| K5 quản trị (FU-493 · FU-285 · cửa sổ · C7 · F05) | K5e-4 | **MOT_PHAN** | Không đóng FU-516 với lý do «đúng thiết kế, để cửa khẩn cấp còn gọi được». Ghi đúng: «giữ ACTIVE theo chữ QD-084 (7); cửa khẩn cấp KHÔNG được dùng (THIET_KE §6.3/F05); nếu mở thì sẽ gọi deepseek-reasoner + gemini-2.5-pro (không cách ly) mà không thêm phiếu nào… |

> ⚠ **RÚT LẠI — RL-105 (06/12/2026, V11290)** — «31/36 phiếu AI … lưu khác câu trả lời gốc» ĐẾM THIẾU: ở MB trần strength 6,0 được áp NGAY TRÊN câu trả lời model TRƯỚC khi lưu analysis_text (gpt_analyzer.py:6502–6515) — phép so analysis_text ↔ cột lưu không thấy các lần hạ này. Nhật ký «[MB-HARD] Capped» 02–05/12: 04/12 gpt-oss 8,0 → 6,0 · 05/12 gemini 6,5 · gpt-oss 7,0 · claude 7,0 → 6,0 ⇒ đúng là ≥ 34/36 (docs/phien_20261206/ban_do/c2_ba_ai_chinh_thuc_out.txt mục [F]). Kết luận «phiếu AI bị chỉnh nhiều lớp» giữ nguyên, nặng hơn.

### 3.2 Năm lớp chỉnh phiếu AI ngoài combo — đường official đang chạy, đo DB máy chủ 02–05/12 (`k2_lop_chinh_phieu` · `k3_do_chinh_phieu`)

| # | lớp | chỗ trong mã | tác động đo được 02–05/12 |
|---|---|---|---|
| 1 | hiệu chỉnh strength `calibrate_strength` — động 0,3–1,5 theo tỉ lệ WIN 14 ngày (≥5 mẫu), không đủ mẫu thì bảng tĩnh 03/2026 (opus ×0,75 · flash ×0,55 · mặc định ×0,70) | strength_calibrator.py:63–93 · gọi scheduler.py:4650–4658 | ×1,3 ở 14 phiếu · ×1,0 ở 10 · bảng tĩnh ×0,75/×0,70 ở 12 |
| 2 | cộng/trừ nóng-lạnh `apply_hot_cold_filter` (HOT +0,3 · WARM +0,1 · COOL −0,3; tối đa ±0,6/phiếu; chỉ đổi strength) | post_filter.py:122–172 · scheduler.py:4660–4673 | Δ khác 0 ở **29/36** phiếu |
| 3 | guard: Fix1 (WR «≥1 số trúng» 14 ngày < 40% ⇒ CHỐT→SKIP) · Fix7 (strength < ngưỡng DB MN 5 · MT 5 · MB 6 ⇒ SKIP) · CONV −1,5 (phụ thuộc thứ tự chạy) | prediction_guard.py:161–342 | Fix1 **5** · Fix7 **3** · CONV 0 · Fix5 không bao giờ chạy; áp cho 5/10 phiếu (3 AI · smart-ensemble · smart-ml) |
| 4 | trần strength MB 6,0 lúc ghi | database.py:2467–2473 | chạm **12/12** phiếu AI MB — xoá tác dụng lớp 1–2 ở MB |
| 5 | bundle: trọng số = BT/WR 30 ngày × strength/10 × hệ số verdict (CHỐT 1,5 · SKIP 0,7 hoặc 0,4 · nhãn khác 1,0) × làn (MT ai_chain ×0,95) | main.py:10131–10166 | 120 phiếu / 12 bundle: 1,5×87 · 0,7×22 · 0,4×6 · 1,0×5; chênh max/min trung vị **5,7 lần** |

Thêm: nhãn verdict ngoài từ vựng (CHOT_1_SO · DE_XUAT) thoát Fix1/Fix7, vào bundle hệ số 1,0; combo-super tự chấm SKIP **48/48** dòng 20/11–05/12 (198/198 từ 01/10;
CHỐT_HA cuối 25/07/2026) ⇒ phiếu combo luôn ×0,7 (×0,4 ở 8 bundle MB). **Tổng hợp: 31/36 phiếu AI lưu strength/verdict khác câu trả lời gốc** (MN 12/12 · MT 12/12 · MB
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
sự gì»* nhưng quyết định chỉ phủ PROMPT (đã thi hành 03/12); lớp cộng/trừ nóng-lạnh trên strength **chưa từng được trình anh** ⇒ đưa vào bản đồ để anh quyết (§62 —
lệch tinh thần, không phải «mã trôi khỏi QD-037»).

> ⚠ **RÚT LẠI — RL-105 (06/12/2026, V11290)** — «31/36 phiếu AI … lưu khác câu trả lời gốc» ĐẾM THIẾU: ở MB trần strength 6,0 được áp NGAY TRÊN câu trả lời model TRƯỚC khi lưu analysis_text (gpt_analyzer.py:6502–6515) — phép so analysis_text ↔ cột lưu không thấy các lần hạ này. Nhật ký «[MB-HARD] Capped» 02–05/12: 04/12 gpt-oss 8,0 → 6,0 · 05/12 gemini 6,5 · gpt-oss 7,0 · claude 7,0 → 6,0 ⇒ đúng là ≥ 34/36 (docs/phien_20261206/ban_do/c2_ba_ai_chinh_thuc_out.txt mục [F]). Kết luận «phiếu AI bị chỉnh nhiều lớp» giữ nguyên, nặng hơn.

### 3.3 Trang Cài đặt (`k1_cai_dat`)

- `POST /api/analysis-rules` (main.py:6407–6417) ghi MỌI khoá nhóm «rules» chỉ với quyền admin, không khoá theo QD; khoá theo QD hiện có (main.py:3257–3270) chỉ
  phủ 2 khoá nhóm system. Giá trị đứng yên từ 25/02/2026; nhật ký truy cập 22/11–06/12 không có lượt ghi nào ⇒ **lối hở, chưa xảy ra**.
- Ngưỡng skip/confirm viết lại 3 dòng ngưỡng của prompt AI chính thức (prompt đang gửi ghi ≥8 / 6–7,9 / <6; chữ gốc ≥7 / 4–6,9 / <4); tắt cụm/gương/giao trục thì
  prompt nối thêm khối «PHƯƠNG PHÁP BỊ TẮT» ⇒ QD-084 (đóng băng prompt) chỉ được giữ nhờ thói quen ở lối này.
- Ô «Fix 7» chỉ đọc/ghi khoá CHUNG (5); guard ưu tiên khoá theo miền (MN 5 · MT 5 · **MB 6**) ⇒ trang hiện 5 trong khi MB chạy 6, sửa ô không đổi gì; chữ «mặc định
  5» sai so với mặc định trong mã (2,5).
- Khoá còn đổi được đường official mà không cần QD: bật/tắt lịch · giờ dò ba miền · giờ sinh số 05:00/05:15 · lịch học lại + nút Nạp lại/Học lại (ngoài khung cấm) ·
  ngưỡng skip/confirm · công tắc phương pháp · ngưỡng Fix 7 theo miền (chỉ qua API) · giờ AI MT/MB (qua API). Đã khoá: tối ưu trọng số · chế độ dự đoán · chạy tay sinh
  số · xoá luật · nút Chạy ngay.

### 3.4 Cửa sổ bảo trì · khung giờ C7 · F05 · FU-516 (`kiem-quan-tri`)

- QD-086 C12 **không nêu ngày**; 13/12 là đề xuất của agent (V11233, 02/12). «Sau G6» = sau tổng kết tháng ngày 01 (đã chạy 01/12 20:30) ⇒ mọi ngày sau 01/12 đều
  là cửa sổ tháng 12 hợp lệ. Có hai cách đọc chuyện cài trước cửa sổ (C12 vs ghi chú «làm luôn từ nay … ngoài khung cấm» + thực hành QD-093…096) ⇒ một câu hỏi
  cho anh, hỏi **kèm gói thay đổi** (không hỏi lẻ).
- QD-086 C7 (cấm cài 05:00–06:30 + 15:00–18:45): ứng dụng đã thi hành cho Nạp lại/Học lại; **ba công cụ cài dùng ba khung khác nhau** (`_v10997` 15:00–18:45 · hook
  Cursor 05:00–06:30 + 15:30–18:15 · Claude Code chưa có) ⇒ gộp vào FU-441, kèm thử chặn RM-15.
- **F05** (thiết kế FINAL, ưu tiên P0 — hướng dẫn vận hành một trang) chưa làm, chưa có mục ⇒ mở **FU-527**.
- FU-516: cửa khẩn cấp roster (đang TẮT) nếu mở sẽ gọi deepseek-reasoner + gemini-2.5-pro mà không thêm phiếu nào; QD-084 (7) không nói gì về cửa này ⇒ **không đóng**
  FU-516 với lý do «để cửa khẩn cấp gọi được»; ghi hiểm hoạ vào F05.

### 3.5 FU-429 · FU-494 · FU-496 · FU-521

- **FU-429:** 3/3 ngày ghi đè MN (07/11 65→52 · 11/11 92→04 · 14/11 85→19) ghi lý do của số TRƯỚC ghi đè; 28/28 ngày không ghi đè ghi đúng. Từ 15/11: 0/21 lần ghi
  đè (bộ chọn specialist chọn trùng hạng 1). Thêm phạm vi: du-doan.html:1530/1536/1604 và main.py:2733–2775 cũng đọc hạng 1 trước ghi đè. Quy mô hiện nay 3/93 bundle
  (không phải 27,9% của ngày 23/08 — RM-21). Nghiệm thu: phát lại trên bản sao (mã cũ vs mới) 3 ngày ghi đè + ≥3 ngày không ghi đè, số công bố giống từng byte.
- **FU-494 (6) — SỬA một câu sai của bản phân loại:** chỉ **3 ML (meta · xgb · rf)** học đặc trưng MT tới D-1 rồi lượt chốt 17:30 nạp MT(D); **LSTM không học MT** —
  lượt chốt cộng tay +0,05 cho đuôi ĐB MT(D). 6/10 phiếu MB 02–05/12 đến từ dòng chạy lại sau dò MT (+ combo gián tiếp); 3 AI MB chạy sau khi có MT(D) theo thiết kế.
- **FU-496:** sửa hiển thị «WR» không đổi trọng số phiếu nào (các định nghĩa lái phiếu nằm ở lớp 1–5); có ít nhất 7 cách tính «WR» trên giao diện ⇒ gộp cùng vòng ảnh FU-523.
- **FU-521:** phép 07:05 chỉ kiểm MN; MT/MB kiểm thêm sau ~17:40 cùng ngày.

### 3.6 /choi — vì sao thiếu số cược phụ và dấu trúng/trật (`docs/phien_20261206/choi/do_cuoc_phu_out.txt`)

| ngày 05/12 | bạch thủ | lô 2 số | 3 càng | xiên 2 | xiên 3 |
|---|---|---|---|---|---|
| MN | 69 ✓ | 69-54 ✓ | 469 ✓ | 69-54 ✗ | — |
| MT | 75 ✓ | 75-15 (một số trúng) | 075 ✓ | 75-15 ✗ | 75-15-23 ✗ |
| MB | 34 ✗ | 34-60 ✗ | 434 ✗ | 34-60 ✗ | 34-60-18 ✗ |

- Bundle chính thức **có đủ** số cược phụ + trạng thái dò (`*_status`, ghi lúc dò). Trang /choi: nhánh «số hôm trước» (choi.html:691–695) **không hiện kết quả**; khối
  cược phụ (choi.html:720–724) chỉ hiện số HÔM NAY (chưa có thì «⏳») và **không có trạng thái**; máy chủ `_side_bets` chỉ lấy bundle hôm nay.
- Sửa được **chỉ bằng tệp tĩnh choi.html**: dùng API admin có sẵn `/api/final-bundle/history` (số + trạng thái — /du-doan đang dùng) và `/api/admin/choi-history`
  (trang đã gọi) ⇒ không khởi động lại máy chủ, không đổi số.
- «2 số thì có 2 option»: bundle hiện có xiên 2 = cặp 2 số · xiên 3 = 2 số + số thứ ba · **3 càng chỉ MỘT số, dựng từ bạch thủ**. Muốn thêm 3 càng cho số thứ hai phải đổi
  bộ tạo bundle (đường official) ⇒ anh quyết riêng, không gộp vào bản sửa hiển thị.

## 4. Hướng xử lý và vì sao chọn

### 4.1 Danh sách CHẶN FINAL sau kiểm ngược (thay danh sách V11286 — RL-104)

| # | mục | việc còn lại | ai |
|---|---|---|---|
| 1 | FU-521 | kiểm sống QD-096: MN 07:05 · MT/MB sau ~17:40 hôm nay | agent |
| 2 | FU-233 | job Chủ nhật 03:00 không chạy — kiểm 07:05 hôm nay | agent |
| 3 | FU-525 | prompt AI: payload thật băm khớp trace + ma trận A-10 từng vế + đủ ngữ cảnh (không trống) | agent |
| 4 | FU-524 | **bản đồ đầu-cuối**: combo 3 lớp + 5 lớp chỉnh phiếu AI + đếm lặp phiếu + FU-494 (6) — anh duyệt từng lớp | agent → **anh** |
| 5 | FU-429 | mô tả đúng ngày ghi đè MN (phạm vi mở rộng) — nghiệm thu bằng phát lại | agent |
| 6 | FU-523 (+FU-496) | giao diện v2: ẩn tỉ lệ trộn · nhãn đúng phạm vi · ba loại bằng chứng · ngày VN | agent → **anh duyệt ảnh** |
| 7 | FU-500 | trang Cài đặt: khoá theo QD các khoá đổi được đường official · ô Fix 7 hiện đúng theo miền | agent → **anh** |
| 8 | **FU-526** (mới) | /choi: số cược phụ + dấu ✓/✗ (số chính và cược phụ, cả lúc hiện số hôm trước) | agent → **anh duyệt ảnh** |

KHÔNG chặn: FU-493 (gia cố — ghi rủi ro còn lại trong tài liệu FINAL) · FU-527 F05 (đi cùng tài liệu FINAL) · FU-441 (+C7) · FU-285 (rà QD-038 ≤ 15/12) · FU-387
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 4.2 Cách rà từng lớp — 4 loại (theo bài dán 00:27; bỏ «mặc định gỡ»)

| loại | xử lý |
|---|---|
| lỗi rõ / dùng dữ liệu sai nghĩa | đề xuất sửa / cách ly / tắt **riêng phần lỗi**, có phép kiểm + gỡ về |
| có mục đích rõ, chưa đủ bằng chứng | **giữ nguyên**, ghi «chưa xác minh»; muốn thử phải có mã QD (QD-085) |
| chỉ thấy trong mã, chưa biết có chạy | lần đường chạy thật trước, không suy ra ảnh hưởng |
| đã có quyết định của anh | giữ đúng phạm vi (QD-087 · ghi đè MN QD-081 · giờ khoá §55 · /choi C1); thấy mâu thuẫn thì trình anh |

Mỗi dòng bản đồ ghi: đang chạy hay chỉ có trong mã · sửa gì (số/điểm/trạng thái) · mục đích · căn cứ quyết định · bằng chứng lượt thật · **giá trị/chức năng có thể
mất nếu bỏ** · tắt thì đổi gì · gỡ về · mức bằng chứng (đã chứng minh / chưa đủ / giả thuyết).

### 4.3 Lịch hôm nay 06/12 (không hứa ngày FINAL)

| giờ | việc |
|---|---|
| sáng sớm | ảnh /choi TRƯỚC/SAU (mã thật + số 05/12) gửi anh duyệt — duyệt thì cài tệp tĩnh ngoài 05:00–06:30 / 15:00–18:45 |
| 07:05 | FU-521 (MN) + FU-233 + dump payload MN (FU-525) |
| 12:00 | **bản đồ đầu-cuối** (FU-524 + lớp chỉnh phiếu AI + đếm lặp + FU-494 (6)) |
| ~17:40 | FU-521 MT/MB · dump payload MT/MB |
| 20:00 | tác động khi tắt từng lớp (phát lại trên bản sao) + ảnh giao diện v2 |
| sau đó | gói thay đổi + ngày cài đề xuất ⇒ **anh duyệt một lần** |

## 5. Đã làm gì

- Workflow 6 tác nhân kiểm ngược (chỉ đọc) ⇒ `docs/phien_20261206/phan_bien/` (k1…k6 + `_out.txt` + `kiem_nguoc.json`).
- Đo /choi: `docs/phien_20261206/choi/do_cuoc_phu.py` ⇒ `do_cuoc_phu_out.txt`; dựng ảnh TRƯỚC/SAU đang chạy (workflow riêng — gửi khi kiểm xong).
- RL-104: `docs/phien_20261206/rut_lai/rl104_v11286.py` — sổ rút lại + 16 ghi chú tại chỗ (cổng rút lại chạy trên bản đã chèn).
- Mở FU-526 · FU-527; cập nhật FU-524 · FU-500 · FU-493 · FU-429 · FU-516 · FU-441 · FU-494; bốn mặt; sổ tương tác.

## 6. Cổng kiểm

`_v11085_cong_rut_lai` · `_v11088_cong_cua_so_chon` · `_v11027_so_muc_quan_tri` · `_v11062_nang_version --kiem` · `_v10920_decision_ledger` · `_v10921_report_gate` (① toàn dải ·
② V11287) — kết quả ghi trong thông điệp commit kho riêng.

## 7. Vướng vấp

- Em gửi lộ trình V11286 khi phản biện chưa xong ⇒ phải rút lại (RL-104). Từ nay: không gửi số/ngày trước khi bước kiểm đã đăng ký chạy xong.
- Em hỏi anh «mặc định gỡ» — bài 00:27 chỉ đúng chỗ nguy hiểm (bỏ nhầm lớp bảo vệ / lớp anh từng yêu cầu dưới tên khác) ⇒ rút.
- Bản phân loại (do tác nhân viết) có 2 câu SAI: «4 ML học MT tới D-1» (đúng: 3 ML) và quy mô FU-429 «27,9%» (số 23/08; nay 3/93) — sửa ở mục 3.5.
- Lần băm thô đầu tiên báo lệch 3 tệp — do cây làm việc Windows ghi CRLF; băm bỏ CR thì khớp (đúng như đã ghi trong bộ nhớ dự án).

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 9. Theo dõi tiếp

- FU-526 · UI0712-1 · /choi — ảnh TRƯỚC/SAU chờ anh duyệt · hạn 07/12.
- FU-521 · FU-233 — 07:05 hôm nay; FU-521 MT/MB tối nay.
- FU-524 · QD1312-4 — bản đồ đầu-cuối 12:00 hôm nay; anh duyệt từng lớp sau gói.
- FU-525 · TK0812 — payload thật 3 miền hôm nay + ma trận A-10 · hạn 08/12.
- FU-500 · UI0912 — đưa vào gói (khoá theo QD + ô Fix 7) · hạn 09/12.
- FU-429 · FU-523 (+FU-496) — trong gói thay đổi.
- FU-527 · TK1312 — hướng dẫn vận hành một trang (F05) · hạn 13/12.
- FU-441 · KS0912-2 — chặn cài cho Claude Code + thống nhất khung C7 · hạn 09/12.
- FU-493 · FU-516 · FU-285 · FU-387 — không chặn; FU-155 · FU-318 · FU-505 đóng kèm bằng chứng.

## RÚT LẠI — RL-104 (PRJ-RETRACTION-001)

| phần | nội dung |
|---|---|
| chỗ gốc | REPORT V11286 (kho riêng + công khai, 06/12/2026 00:03) § 1 · § 3.3 (1a)(1b) · § 4.3 câu 5 · § 9; CHANGELOG § V11286; SSOT § V11286; khối FU-524 (V11286); tin trả lời anh ~00:09 |
| nguyên văn câu sai | «Đường chuẩn (theo luật của anh QD-086 C12 — chỉ sửa mã trong cửa sổ bảo trì tháng 13/12) … tài liệu FINAL tối 14/12 … đóng trọn hồ sơ 20/12» · «FINAL tối 10/12» · «Còn 6/33 mục FU chặn final … 27/33 mục không chặn final» · «16/16 câu từng chờ anh đã được trả lời — không còn câu treo» · «54–64% mỗi ô là phần đếm KHÁC (đếm theo từng số); tổng 2409/3933 = 61,3%» · «lần xoá-ghi lại cuối là 20/02/2026» · «6 mục đóng được ngay (FU-155 · FU-285 · FU-318 · FU-387 · FU-505 · FU-516)» · câu 5 «QD-085: không nguồn nào có lợi thế, đổi cách đếm không đổi kỳ vọng» (nguyên văn đủ dòng: sổ rút lại RL-104) |
| điều đúng + phép đo | 13/12 là đề xuất (V11233), anh chưa chốt ⇒ chưa có ngày FINAL; danh sách chặn mới ở mục 4.1 (kiểm ngược `kiem_nguoc.json`); FU-285 đóng ở lượt rà QD-038 ≤ 15/12, FU-387 cần kiểm sha, FU-516 không đóng với lý do cửa khẩn cấp; 2409/3933 là phần VƯỢT trần bộ chấm hằng ngày theo log từ 27/03 — ước tính phụ thuộc giả định (`do_o_phase6.py`); 20/02 là manh mối (`do_lan_ghi_lai.py`); kỳ vọng bằng nhau chỉ là hệ quả của giả định nguồn xổ ngẫu nhiên, đổi cách đếm có đổi số được chọn |
| quyết định đã dựa trên số sai | không có — anh chưa chọn đường cài / ngày FINAL; TanPhatAI ghi lộ trình V11286 là tạm thời |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 00:20:16 «đi lẹ đi … cần anh quyết điều gì?» · 00:27:41 «Xem tiếp dùm anh» · 00:33:09 /choi «thiếu sót này thì không được rồi» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | 5 lớp chỉnh phiếu AI (31/36) · lối hở trang Cài đặt · /choi không đọc trạng thái có sẵn · 3 ML (không phải 4) học MT tới D-1 | `phan_bien/k1…k6_out.txt` · `choi/do_cuoc_phu_out.txt` |
| `DOC_SAID` | V11286: 13/12 «theo luật của anh» · 6/33 · mốc 14/12 · 20/12 · 61,3% · 20/02 | REPORT_V11286 (đã gắn RL-104) |

> ⚠ **RÚT LẠI — RL-105 (06/12/2026, V11290)** — «31/36 phiếu AI … lưu khác câu trả lời gốc» ĐẾM THIẾU: ở MB trần strength 6,0 được áp NGAY TRÊN câu trả lời model TRƯỚC khi lưu analysis_text (gpt_analyzer.py:6502–6515) — phép so analysis_text ↔ cột lưu không thấy các lần hạ này. Nhật ký «[MB-HARD] Capped» 02–05/12: 04/12 gpt-oss 8,0 → 6,0 · 05/12 gemini 6,5 · gpt-oss 7,0 · claude 7,0 → 6,0 ⇒ đúng là ≥ 34/36 (docs/phien_20261206/ban_do/c2_ba_ai_chinh_thuc_out.txt mục [F]). Kết luận «phiếu AI bị chỉnh nhiều lớp» giữ nguyên, nặng hơn.

**Lệch (finding bắt buộc):** `DOC_SAID` (V11286) ≠ `CODE_DID`/sổ quyết định ⇒ RL-104. `OWNER_SAID` (QD-037, 06/08 «gan , cold , hot nó chả tích sự gì») ≠ `CODE_DID`
(cộng/trừ nóng-lạnh trên strength 29/36 phiếu AI) — ngoài phạm vi QD-037 nên là câu cần hỏi anh trong bản đồ, không phải mã trôi.

TanPhatAI cần làm: ghi RL-104 (lộ trình V11286 rút lại: 13/12 chỉ là đề xuất, chưa có ngày FINAL); cập nhật danh sách chặn FINAL theo mục 4.1 (8 mục, có FU-526 /choi mới);
ghi FU-524 nay là bản đồ đầu-cuối gồm cả 5 lớp chỉnh phiếu AI ngoài combo; ghi cách rà 4 loại (bỏ «mặc định gỡ»); mở FU-527 (F05); không có mã đi trước tài liệu.
