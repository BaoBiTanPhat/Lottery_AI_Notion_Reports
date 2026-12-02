# V11221 — G4 «tinh gọn» đã cài theo QD-089 · soát 13 trang · rà «phát hiện tốt» 218 khung nhìn (0 đạt) · tìm ra lỗi rò trọng số giữa các miền trên đường số chính thức (FU-506 — sửa ở Câu D tối 02/12)

> **Phiên bản:** V11221 (kho riêng `bcdbdfd`) · **Ngày:** 01/12/2026 23:46 → 02/12 ~07:45 ICT · **governance_seq:** 535 ·
> **Tầng (RM-12):** G4 `CODE_PUSHED` + `DEPLOYED` (restart 07:22:30) — `RUNTIME_PROVEN` CHƯA (chờ chuỗi miền Trung 16:42 / miền Bắc 17:42
> ngày 02/12 + guard 18:05) · số đo `REPORT_PROVEN` (DB máy chủ chỉ đọc + bản sao, có script) · Câu D (V11222) `CODE_READY`, CHƯA cài.
> **Bằng chứng:** `evidence/` (bản lọc).

## 1. Tóm tắt

- **G4 đã chạy thật** (owner duyệt 4 ảnh 01/12 23:46:12 — QD-089): lane thử, máy đo bóng và máy tối ưu trọng số **dừng** bằng một cờ trong
  `scheduler.py` + crontab (52 → 19 dòng chạy) + khoá cài đặt (trang Cài đặt / API không bật lại được); `/choi` = **số chính thức cố định**, tiền tính
  theo **nháy** cạnh đường kỳ vọng −2%; 6 trang mang nhãn «⏸ đã dừng theo QD-085 · dữ liệu tới <ngày>» và **rút lại tại chỗ** các con số/khuyến cáo sai
  (RL-066 → RL-070). Chạy khô tích hợp trên bản sao trước (8/8), cài một lần (07:22 → 07:25), **một** restart 07:22:30, 4 bảng khoá dòng cũ nguyên vẹn. **Đường ra số
  chính thức không đổi** bởi G4.
- **Soát 13 trang** (owner 00:02:30 «em đã bỏ sót nhiều thứ»): owner nói đúng. Phần sửa được gộp vào G4; phần còn lại có mục theo dõi FU-495 → FU-504.
- **«Phát hiện tốt» để đưa vào final** (owner hỏi lại 00:46:59): rà 218 khung nhìn theo **5 tiêu chí đăng ký trước** ⇒ **0/218 đạt** ⇒ không có gì để «áp dụng
  luôn» cho tỉ lệ trúng / tiền (đúng QD-085). Thứ đưa vào final là các sửa cho **đúng + gọn** và 4 luật đo.
- **Lượt thật đầu tiên của đội AI mới (miền Nam 02/12 05:16): đạt** — 3 AI có số, bundle 10/10 phiếu, 0 lỗi thiếu khoá, 0 quá giờ, hết báo đỏ giả 05:05.
- **Tìm ra một lỗi thật trên đường số chính thức (FU-506):** mỗi lần 3 AI một miền dựng prompt cùng lúc, phép «backtest trọng số» thay hàm tính điểm
  thống kê của **cả tiến trình** ⇒ có những ngày 4 model ML chính thức của cả 3 miền tính điểm bằng trọng số của **một** miền (03/11 · 12/11 · 20/11 trọng
  số miền Nam; 30/11 – 01/12 trọng số miền Trung — tính lại khớp tuyệt đối). Không làm trúng ít/nhiều hơn về lâu dài (nguồn xổ không có quy luật — V11212),
  nhưng hệ không làm đúng điều mã viết. Sửa = phần **D-4** của Câu D, cài tối 02/12.

## 2. Owner yêu cầu gì (nguyên văn)

Giờ là **giờ máy lúc gửi** (bản chép phiên Claude Code). Đủ ở `docs/SO_TUONG_TAC_OWNER.md` (kho riêng).

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 01/12 23:46:12 | *"ok em làm theo khuyến nghị nha em , duyệt nhé em"* | XÁC_NHẬN | G4 ĐÃ CÀI · Câu D tối 02/12 |
| 01/12 23:58:12 | *"https://xs.io.vn/nghiem-thu ⏎ Sẵn em có xem link và ảnh này không em? dự đoán sau MT không chạy ah em? bản mới win là sao em? chỗ này em đã xem chưa?"* (kèm 2 ảnh) | HỎI | ĐÃ trả lời |
| 02/12 00:02:30 | *"https://xs.io.vn/du-doan-test ⏎ https://xs.io.vn/v82-monitor ⏎ https://xs.io.vn/monitoring ⏎ và các link này em đã xem lại hết chưa ? ⏎ E răng em đã bỏ sót nhiều thứ rồi đó nha"* | HỎI + YÊU_CẦU | ĐÃ soát + sửa trong G4 |
| 02/12 00:31:38 | *"Có phát hiện nào tốt , kết hợp , đúc kết , hợp nhất để đưa vào final tinh gọn cuối cùng không em?"* | HỎI | ĐÃ trả lời (lần 2) |
| 02/12 00:46:59 | *"câu hỏi của anh em chưa trả lời"Có phát hiện nào tốt , kết hợp , đúc kết , hợp nhất để đưa vào final tinh gọn cuối cùng không em?" nếu tốt , có thể áp dụng và xử lý luôn để có hiệu quả ngay nha em.  xem lại thật kỹ và tỉ mỉ nha em."* | HỎI + YÊU_CẦU | ĐÃ rà 218 khung nhìn |

**QD-089** (từ 23:46:12, trả lời tin 19:56:05 của agent): (1) duyệt 4 ảnh G4 ⇒ cài G4 sáng 02/12 sau chạy khô sạch · (2) Câu C = GIỮ đội AI 3 model ·
(3) Câu D = LÀM gói «sửa cho đúng» sau G4, mỗi phần chạy khô trước · (4) tổ hợp top-3 = GIỮ (không dựng). Câu 14b · 14c · 15–27 không có trong tin
19:56:05 ⇒ vẫn chưa trả lời, không đổi gì.

## 3. Đào bới / phát hiện

**3.1 /nghiem-thu «bản mới win là sao»** — «bản mới» là luồng đếm phiếu chống bầy đàn dựng 30/07, chạy song song official. 371 lượt thật: bạch thủ 37,5% ·
official 35,8% · chọn bừa 34,1%; ngày hai bên khác nhau 45–39 (xác suất do may 59%); tiền +5,8 / −28,4 triệu trên 788 triệu vốn mỗi bên, kỳ vọng −15,8 ± 61 ⇒
cả hai trong vùng may rủi; miền Trung hơn / miền Bắc kém ⇒ không lặp lại. Cột «DĐ SAU KQ» miền Trung trống là **thiết kế từ 01/07** (V10766: dự đoán lại miền
Trung sau kết quả miền Nam làm hại miền Trung nên đã tắt), không phải lỗi.

**3.2 Soát 13 trang** (6 nhánh chỉ đọc; mỗi khối: nguồn · cập nhật cuối · ai ghi · sống/đứng/sẽ đứng sau G4 · chữ sai · lỗi). Đáng kể nhất:
/du-doan-test in «nên chơi LANE» cho miền Bắc 58 ngày (10/06 → 17/10) nhờ đếm mẫu theo dòng thay vì theo ngày · /nghiem-thu «chỉ do may rủi: 5.3%» trộn
cửa sổ chọn · /v82-monitor nhãn lợi thế viết tay (0/12 phép p < 0,05) · khối 7 /v82 hỏng từ 07/05 không báo · «PASS» giả V106.22 · ba route /monitoring
**ghi DB mỗi lần xem** (một route ghi lại 6 bảng, ~9,5 s) · nút trên trang Cài đặt làm **máy đã dừng sống lại** · «+68.8M BỀN» / «+44.8M BỀN» (đo tiến từ 14/07
âm ở mọi phương án đó). Hai bộ kiểm giao diện đếm `loadX()` cả trong dòng chú thích ⇒ xanh giả (FU-503).

**3.3 Rà «phát hiện tốt»** (`evidence/ra_diem_sang_tom_tat.md`). Tiêu chí **đăng ký trước khi tính**, không đổi: (1) mỗi miền ≥ 120 miền-ngày chạy thật sau khi ra
đời · (2) tiền theo nháy gộp > 0 **và** z so nền ≥ 2 **và** p Holm (trên cả 218 khung nhìn) < 0,05 · (3) trên nền cả 3 miền, hoặc ≥ 2 miền và miền còn lại
z > −1 · (4) trên nền cả hai nửa giai đoạn · (5) McNemar so official, cùng hướng có lợi, p < 0,05. Chỉ dòng tạo **trước giờ xổ**, không dòng chấm lại /
backfill. Kết quả: **0/218 đạt, 0/218 qua tiêu chí 2.** Gần nhất: lane HYBRID bạch thủ +165,9 tr (z +2,26) nhưng miền Nam chỉ 59 ngày, p Holm 1,00 ·
deepseek-reasoner song thủ (z +2,00, McNemar p 0,033) nhưng p Holm 1,00 và đã ngừng 13/09 · v10765 «MN +123,8 tr» là giá trị **tính lại sau giờ xổ** —
tính lại từ dữ liệu trước giờ xổ: miền Nam +113,1 / miền Trung −56,9 / miền Bắc −88,7 ⇒ gộp −32,5 tr. 3/218 khung nhìn có McNemar p < 0,05 — ít hơn ~11
khung nhìn kỳ vọng do may khi thử 218 lần.

**3.4 Lượt thật đầu tiên của đội AI mới** (miền Nam 02/12, `evidence/kiem_song_MN_20261202.txt`): claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b có số lúc
05:16 · combo-super có số · bundle 10/10 phiếu, không model nào bị loại · cổng roster ghi đúng 3 AI · 0 «thiếu khoá» · 0 quá giờ · bảng sức khoẻ 05:05 ghi
bundle miền Nam OK «chưa tới giờ dự đoán» (hết báo đỏ giả). Miền Trung / miền Bắc kiểm sau chuỗi 16:42 / 17:42.

**3.5 FU-505 → FU-506** (`evidence/fu505/`). Câu hỏi: vì sao phát lại mã ML đang chạy không ra đúng số đã lưu (3 model bảng khớp miền Nam 75/90 · miền Trung
23/90 · miền Bắc 4/90)? Hai nghi vấn ban đầu **đều sai**:

| nghi vấn / phép | kết quả |
|---|---|
| lượt dự đoán lại miền Bắc 17:30 đọc kết quả miền Trung khi bộ cào còn đang ghi | mỗi lượt ghi băm đuôi miền Trung nó đọc; tính lại từ bản cuối **khớp 151/151** (04/07 → 01/12) ⇒ không có đua dữ liệu |
| có ngày tệp model phục vụ khác tệp của tuần | AUC lưu trong từng dòng xgboost/rf **khớp tệp đã nạp 180/180** |
| phát lại trên DB cắt đúng giờ chạy thật | LSTM miền Bắc 10/10 · miền Trung 9/10 · miền Nam 7/10 — bản phát lại cũ đọc cả kết quả ngày đích (đúng lỗi rò Câu D sửa) |
| điểm thống kê đã lưu khớp bộ trọng số nào | khớp **0,0** với đúng một bộ: 03/11 · 12/11 · 20/11 cả 3 miền dùng trọng số **miền Nam**; 25/11 miền Bắc (17:30) dùng trọng số miền Nam; 30/11 – 01/12 cả 3 miền dùng trọng số **miền Trung**; 02/12 05:00 đúng miền (tiến trình mới khởi động tối 01/12) |

**Gốc (FU-506):** `weight_optimizer.backtest_with_weights` thay hàm `statistical_analyzer.calculate_stat_score` cho cả tiến trình trong lúc backtest; phép này chạy
mỗi lần dựng prompt AI (dòng «ĐỘ TIN CẬY WEIGHTS»). 3 AI một miền dựng prompt cùng lúc ⇒ (i) luồng khác tính bằng trọng số backtest; (ii) hai backtest chồng
nhau ⇒ bản «gốc» cất giữ là bản **đã vá** ⇒ vá **dính lại** tới lần khởi động lại sau. Nhật ký vẫn in «Using LEARNED weights for <miền>» đúng miền vì bản vá
đè trọng số **sau** bước nạp — nên chưa ai thấy.

**3.6 Câu D — chạy khô từng phần (chưa cài).** D-1 combo-super chỉ gộp câu trả lời chính thức, không gọi lại AI, bỏ chèn số «luật đào»: phát lại 02/11 →
01/12, số combo đổi 87/90, bạch thủ official đổi 8/90, 0 lượt gọi provider. D-2 prompt AI gỡ Knowledge Base cũ + Phase 18/19 + mục trỏ vào khối không còn:
dump từ hàm đang serve, quét 4 thứ SẠCH, −15,3%. D-3 LSTM hết rò đáp án + meta/xgb/rf dùng đúng đặc trưng lúc học (lệch 15 cột → 0); «#1 LSTM trùng hôm qua»
miền Nam 69% → 10%, miền Trung 52% → 24%. D-4 sửa FU-506. **Ảnh hưởng phần ML (D-3 + D-4) so với SỐ CHẠY THẬT đã lưu** (30 ngày, luật bundle hiện hành):
bạch thủ đổi miền Nam 13/30 · miền Trung 13/30 · miền Bắc 12/30 = **38/90**; song thủ 22 · 22 · 17 = **61/90** (cận dưới). Mục tiêu **đúng**, không kỳ vọng
trúng hơn.

## 4. Hướng xử lý và vì sao chọn

- **G4 cài đúng bản đã chạy khô, không thêm gì vào phút chót** — kể cả D-4 tìm ra sáng 02/12: công cụ cài từ chối bản khác manifest; D-4 đi cùng Câu D
  và chạy khô tích hợp với các phần khác.
- **Không áp dụng gì từ phép rà 218 khung nhìn** — không khung nào qua tiêu chí đăng ký trước; «điểm sáng» nào cũng tan khi đo đúng (đếm theo ngày · tách
  cửa sổ chọn · so nền từng miền · tiền theo nháy).
- **Câu D học lại CHỈ LSTM** (đặc trưng LSTM đổi ⇒ bắt buộc), không dùng lệnh học lại tất cả: dữ liệu học của meta/xgb/rf không đổi nên học lại giữa tuần
  là thay đổi ngoài phạm vi đã chạy khô.
- **Sửa FU-506 bằng ghi đè trọng số theo luồng** (chỉ luồng đang backtest thấy) thay vì thay hàm của cả tiến trình — giữ nguyên ngữ nghĩa backtest, không
  đổi cách tính của lượt chính thức khi không có backtest.

## 5. Đã làm gì (CODE_DID)

| phần | TRƯỚC | SAU | KIỂM |
|---|---|---|---|
| `scheduler.py` | 17 job thử nghiệm đăng ký thẳng · 17 khối đo nhúng sau chốt sổ · máy bóng · so sánh bóng hằng ngày | MỘT cờ `EXPERIMENT_JOBS_ENABLED = False` bọc tất cả (giữ MONEY-BOARD + DRAW-AVAIL); cảnh báo thiếu model tách «thiếu ĐÃ BIẾT — đang cách ly» (INFO) khỏi «thiếu BẤT NGỜ» | đăng ký job: mã cũ 42 · mã mới 24 · journal sau restart 24 |
| crontab | 52 dòng đang chạy | 19: dừng 12 script lane / đo bóng (33 dòng) + `--no-lane` cho 4 dòng `_v10979` (giữ lịch) | bản sau cài trùng từng byte bản chạy khô |
| khoá tối ưu trọng số | '1' | '0' (đặt giá trị, không xoá khoá) · `main.py` từ chối (409) mọi lần đặt khác '0' | thử chặn hai chiều 5/5 |
| `/choi` | bộ chọn phương pháp theo tuần (lane), tiền «1/1», hiện số trong cửa sổ chọn | số chính thức cố định (miền Nam bạch thủ · miền Trung / Bắc song thủ), khoá 15:43/16:56/17:56, tiền theo NHÁY + đường kỳ vọng −2% | chạy khô 7 ngày × 3 miền: khoá = official 21/21 · tiền 01/07 → 30/11 khớp phép đo độc lập |
| `/du-doan` · `/monitoring` | khung NÊN CHƠI/NÊN BỎ · «Edge bền» · «số để chơi» · khối máy đã dừng không nhãn | bỏ khung khuyên cược · 32 nhãn «⏸ đã dừng theo QD-085 · dữ liệu tới <ngày>» · ẩn nút «Cắm» đổi official · vòng 60 s bỏ 22 lời gọi khối đã dừng | C22 75 → 75 · logic 19/19 · QD-024 14/14 · nhãn ngày 32/32 |
| `/du-doan-test` · `/nghiem-thu` · `/v82-monitor` | in số / khuyến cáo như đang sống | băng-rôn «Trang lưu trữ» · nhãn ⏸ theo ngày thật · RÚT LẠI tại chỗ · khối hỏng hiện chữ lỗi · hết «PASS» giả | cổng QD-027 / QD-024 giữ chuỗi bắt buộc |
| trang Cài đặt | «Enabled» + Lưu làm máy tối ưu sống lại · «Bật tất cả» luật vào prompt official · Lưu khi chưa đọc được cấu hình | khoá ô tối ưu · ẩn «Bật tất cả» · khoá «Thêm Quy Luật» · xác nhận khi tắt Auto-Scheduler · chặn Lưu khi chưa đọc cấu hình | logic 21/21 (bản cũ 9/21) |
| 4 route /monitoring đọc-mà-ghi | mỗi lần mở trang sinh dòng mới (một route ghi lại 6 bảng, ~9,5 s) | máy thử nghiệm dừng ⇒ CHỈ ĐỌC | bản sao: cờ tắt 0/10 bảng đổi · cờ bật 10/10 như cũ |
| 4 bộ canh | sẽ báo đỏ giả khi máy dừng | phép theo đúng cơ chế dừng thật — gỡ G4 thì phép cũ tự quay lại | bản sao 4 ca hai chiều |

Cài (`_v11221_cai_g4.py --cai`): kiểm trước 07:22 ĐẠT (22 tệp trên máy chủ đều là bản cũ đã soát, bản local trùng manifest chạy khô) → tải 22 tệp
(kiểm sha từng tệp) → khoá tối ưu → crontab → **một** restart 07:22:30 → PID mới · 24 job · 0 Traceback · trang quản trị không đăng nhập ⇒ 401 ·
K1–K4 ĐẠT · bộ sức khoẻ 13/13 OK · cổng QD-027 ĐẠT → 4 bảng khoá: predictions 17.743 · final_bundles 832 · lottery_results 15.995 · model_daily_eval
17.582 dòng, sha dòng cũ trước = sau. Xong 07:25:40. **V11221b** (cùng phiên): phép nhãn ngày báo lệch 1/32 — khối ghép nghiệm thu ghi «dữ liệu tới 01/12»
nhưng bảng có 2 dòng ngày 02/12 (lane chạy 05:17–05:20, trước khi G4 dừng) ⇒ sửa đúng một nhãn, tải riêng tệp tĩnh, 32/32 khớp.

Tài liệu: sổ quyết định QD-089 (+ OD-20260801-B: bộ kiểm nay soi cả nội dung `.sh`) · sáu mặt luật («lane test đã dừng» thay «20/20») · rút lại RL-066 →
RL-070 tại chỗ gốc · bốn mặt version (seq 535) · sổ theo dõi FU-475 · 468 · 481 · 485 → 506 · sổ tương tác (5 lời owner + 4 dòng cập nhật).

## 6. Cổng kiểm

Lượt cài: bước 0 → 7 đều ĐẠT (`evidence/cai_g4_tom_tat.txt`) · nhãn ngày 32/32 sau V11221b · chạy khô tích hợp G4 8/8 · kiểm trước ĐẠT · phép thử hai chiều (RM-15): khoá cài đặt 5/5 · bộ kiểm sổ quyết định soi `.sh` · cổng sống
QD-027 · K5 kiểm sống đội AI 7 ca · đua luồng FU-506 (mã cũ TRƯỢT · mã mới ĐẠT) · cổng báo cáo ① toàn dải + ② V11221.

## 7. Vướng vấp

1. Trả lời «phát hiện tốt» lần đầu chưa trúng câu hỏi ⇒ owner phải hỏi lại. Bài học: trả lời thẳng «có/không» trước.
2. Nói sai giờ hai lần (đêm 01/12; sáng 02/12 ba tin «05:50 · 05:57 · 06:03» khi thật mới 05:42) — đã đính chính ngay tin sau.
3. Bộ kiểm sống đội AI (K5) đạt rỗng vì dò cột không tồn tại, lỗi bị nuốt — sửa: lỗi đọc = trượt; thử 7 ca hai chiều.
4. Phép thử đua luồng ban đầu tự dính đúng kiểu đua đang thử (đổi `sys.stdout` cả tiến trình) — sửa: kênh kết quả riêng, ca chồng lấn tự kiểm điều kiện.
5. Số «39/90 · 59/90» báo owner đêm 01/12 so với bản phát lại, không phải số chạy thật — tính lại 38/90 · 61/90, đã nói lại với owner (số cũ chưa vào tài liệu nào).
6. Hai nghi vấn FU-505 đều sai — đo trước khi hành động nên không có thay đổi nào dựa trên chúng.

## 8. Gỡ về

G4 gỡ được theo từng phần: đặt `EXPERIMENT_JOBS_ENABLED = True` + restart là các job / khối / route thử nghiệm quay lại (bộ canh tự theo); crontab, khoá tối ưu trọng số và khoá /choi có lệnh gỡ in ở cuối đầu ra lượt cài (chi tiết vận hành chỉ ở kho riêng). V11221b (một nhãn) gỡ bằng bản trước của tệp tĩnh, không cần restart.

## 9. Theo dõi tiếp

- **FU-475** kiểm hôm sau của G4 (chuỗi miền Trung 16:42 / miền Bắc 17:42 ngày 02/12 · guard 18:05 · không dòng mới ở bảng lane · nhãn ngày 32/32) — hạn 03/12.
- **Câu D (V11222)** — FU-485 · 486 · 489 · 490 · 491 · 492 · **506**: chạy khô tích hợp ban ngày 02/12, cài 19:30. Sau cài: đo lại điểm thống kê lượt
  05:00 ngày 03/12 khớp trọng số **đúng miền** (FU-506 hết).
- **FU-495 → FU-504** (soát 13 trang): khung đầu /monitoring · /app–/accuracy–/user-view–/pnl không so nền · /review «76,6%» · cột tính cổng lợi thế còn phép
  RL-053 · trang Cài đặt còn lại · G6 tháng 12 ghi điểm cắt /choi · khoá ổ cắm phía máy chủ · bộ kiểm đếm `loadX()` trong chú thích · gpt-oss-120b trả rỗng
  4/24 lượt — hạn từng mục ở sổ theo dõi.
- **FU-505** (đã tìm ra gốc) — **FU-468** /choi kiểm sau cài — **FU-481** câu 14b · 14c · 15–27 chờ owner.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 5 lời owner mục 2 (nguyên văn + giờ) ⇒ QD-089 | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-089 |
| `CODE_DID` | G4: 22 tệp + crontab 52 → 19 dòng + khoá tối ưu '0', một restart 07:22:30 (PID mới, 24 job, 0 Traceback) · V11221b sửa 1 nhãn · sửa D-4 viết + thử, CHƯA cài | `cai_g4_dau_ra.txt` · `g4_manifest.json` · `fu505/thu_dua_luong_out.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11221 · QD-089 · RL-066 → RL-070 | `CHANGELOG.md` · `docs/CURRENT_TRUTH_SSOT.md` · `docs/FOLLOW_UP_TRACKER.md` · `docs/SO_RUT_LAI.json` |

**Lệch giữa các lớp (finding bắt buộc báo):** `DOC_SAID` ≠ `CODE_DID` — nhật ký dịch vụ in «Using LEARNED weights for <miền>» đúng miền trong khi điểm thống kê
thật tính bằng trọng số miền khác (FU-506) · sổ quyết định báo OD-20260801-B xanh từ 01/08 trong khi `_mb_advanced_lane_daily.sh` vẫn chạy ngầm hai lane đã
cho nghỉ (bộ kiểm chỉ soi dòng crontab, không soi nội dung `.sh` — đã sửa; G4 dừng script này).

TanPhatAI cần làm: đồng bộ QD-089 + FU-495 → FU-506 vào sổ của TanPhatAI; theo dõi kiểm hôm sau G4 (FU-475) và lượt cài Câu D tối 02/12 — đặc biệt FU-506:
lượt 05:00 ngày 03/12 phải tính điểm thống kê bằng trọng số đúng miền.
