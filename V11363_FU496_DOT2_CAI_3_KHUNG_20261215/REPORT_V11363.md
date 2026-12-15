# REPORT V11363 — FU-496 đợt 2 ĐÃ CÀI (3 khung theo lựa chọn của anh: «Hiệu quả» B · F A · v2-5 A) + vá lệnh gỡ về hai đợt + tệp «21 chỗ lệch prompt» + đo nguyên nhân thiếu đài (FU-539)

**Ngày:** 15/12/2026 (10:28 → 11:55) · **Tầng:** FU-496 đợt 2 `DEPLOYED` + đã kiểm thứ đang phục vụ (sha · route khách · hàm dựng payload trên máy chủ);
hiển thị trên trình duyệt admin **chưa có người xem** · tệp prompt + thiết kế FU-539: `REPORT_PROVEN` (chỉ đọc, không đổi gì) · **Căn cứ:** QD-103
(owner 15/12/2026 10:53:58).

## 1. Tóm tắt

- **Anh chọn 3 khung lúc 10:53:58 ⇒ đã cài lúc 11:13:39** (ngoài mọi giờ cấm, có phiếu cài 6 mục): trang Cài đặt › «Hiệu quả» = **B** (4 thẻ % hiện
  «—» kèm «chưa đủ cơ sở hiển thị» thay cho 4 con số trộn hai cách đếm; thẻ 5 đọc công tắc thật; ô trọng số không còn hiện 70/0/30 giả) · /monitoring
  bảng V87 = **A** (gỡ 3 tab chết — Phase Checkpoints · Phase Findings · một tab vận hành) · /monitoring bảng V98 = **A** (bảng «Nguồn từng bảng» ba trạng
  thái lên đầu, 10 bảng cũ vào mục gập, P3 ghi «⏸ ĐÃ DỪNG (G4)» thay 10 dòng «❌ NOT FIRED» sai). 6 tệp, một lần khởi động lại: PID 3965434 → 4028123 ·
  19 job · 0 Traceback · khách vẫn 401 · nội dung dòng cũ 4 bảng khoá giữ nguyên. Không đổi số / cách chấm / quyền / luật / giờ chạy / bảng.
- **Tìm và vá một lỗi có sẵn: lệnh gỡ về của đợt 1 chưa từng chạy được.** Sau cài, `--sau-cai` của đợt 2 vỡ; soi ra cả hai bộ cài nạp «bộ ghép» (đọc kho
  rồi áp chuỗi cũ→mới) ở đầu tệp ⇒ khi kho đã ghi bản mới, mọi chế độ — kể cả `--go-ve` — vỡ trước khi trả được tệp nào. Bộ cài đợt 1 bị như vậy từ
  02:3x sáng nay. Đã vá cả hai: bảng sha ghi cứng, chỉ nạp bộ ghép khi cài, thêm chốt «tệp đã bị đợt sau đổi ⇒ từ chối gỡ». Thử không gỡ thật: ĐẠT.
- **QD-102 trôi do chính lần cài này** (phép K1 dò chuỗi phiên bản `?v=…fu496d1` mà đợt 2 thay hợp lệ) ⇒ sửa phép theo đúng 4 cặp đổi phiên bản của
  đợt 2, thêm ca thử chặn; sổ quyết định lại «không quyết định nào trôi».
- **Tệp anh hỏi «21 câu mâu thuẫn trong prompt»:** `chi_thi_1512/prompt/21_CAU_LECH_PROMPT_20261215.md` — bảng 21 dòng (vấn đề · có vào máy không ·
  đề xuất), từng mục có nguyên văn trích từ **prompt thật gửi 3 model ngày 14/12** (băm khớp vết lượt chạy thật cả 3 miền), ba phương án, toàn văn prompt
  (kho riêng). Chỉ đọc, **không sửa prompt** (QD-101 giữ như QD-094; sửa cần mã QD mới).
- **Anh đoán «thiếu đài vì đài xổ muộn vượt mốc» — đúng cơ chế, nhưng từ 14/04/2026 vòng chờ 30 phút đã đỡ hết:** 109 ngày-miền lần cào đầu chỉ thấy
  một phần số đài, cả 109 được vòng chờ bắt đủ; 0/735 ngày-miền kết thúc thiếu; chờ lâu nhất 1.125 giây (MN 07/11). 8 ca thiếu thật đều trước 14/04 (mã
  cũ cào một lần rồi đi tiếp). Chỗ hở còn lại: nguồn hỏng > 30 phút · khởi động lại giữa vòng chờ · một đài thiếu ở mọi nguồn — và khi đó **không có lượt
  tự động nào điền lại**. ⇒ Theo ý anh «kiểm tra hằng ngày ở mốc sau giờ xổ»: thiết kế lượt bổ sung đài thiếu 17:05 · 18:05 · 19:05 · 19:40 · 04:40 +
  cảnh báo cào hỏng phủ cả MB; **không** nới vòng chờ (chưa ngày nào cần, và nới sẽ chồng giờ job cào miền sau). Chưa cài — dựng + thử đầu–cuối trên bản
  chép rồi cài ở bản sau.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 10:28:28 | «toàn mã số hiệu D1,2,3,4,5,6,7 là gì có nắm đâu mà chốt em? chi tiết ở tổng kết chứ» | HỎI · BÁC_BỎ (cách hỏi bằng mã) |
| 15/12 10:53:58 | «Phần 2: 1/B nhà em 2/A nha em 3/A là được Phàn 3 1/ làm 2/a 3/a, thiếu phải cào cho đủ cái này đã nhắc nhiều lần rồi thiếu khả năng là đài sổ muộn vượt mốc nên mới thiếu anh nghĩ lý do là đây. Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu mới liên tục . 21 câu mâu thuẫn trong prompt gồm những vấn đề gi? và nội dung full là gì? đề xuất xử lý là gì làm 1 file .md riêng chỗ này để anh xem lại nha em.» | XÁC_NHẬN · YÊU_CẦU · CHIA_SẺ · HỎI |

- 10:28: đã viết lại mọi câu hỏi bằng lời thường (`chi_thi_1512/CAU_HOI_OWNER_GIAI_NGHIA_20261215.md`, commit `3cec132`) — mỗi mã: là gì · hiện nay ·
  đổi gì · rủi ro · em khuyên.
- 10:53: «Phần 2» = ba khung giao diện (bản này cài) · «Phần 3» = ba đề xuất FU-539 của V11362 (1 làm cảnh báo · 2 (a) giữ chuỗi AI MB chạy khi MN thiếu
  đài · 3 (a) thiếu đài phải cào cho đủ) · tệp prompt riêng (bản này nộp). **Phần 1 (FU-493 D1–D8, an toàn học lại) anh chưa trả lời.**
- Ghi sổ: QD-103 (`docs/OWNER_DECISION_LEDGER.json`) · `docs/SO_TUONG_TAC_OWNER.md` (hai dòng 10:28 · 10:53 + dòng kết quả bản này).

## 3. Đào bới / phát hiện

### 3.1 FU-496 đợt 2 — ghép và thử trước khi cài (`fu496_dot2/va_fu496_dot2.py` ⇒ `THU_FU496_DOT2=DAT`)

| phép | kết quả |
|---|---|
| T1 ghép | mọi chuỗi cũ khớp đúng 1 lần · áp tuần tự = áp ngược · kiểu xuống dòng giữ (settings.html 9/9 · settings.js 5/5 · monitoring.html 18/18 · _v87 5/5 · _v98 6/6 · cổng QD-096 3/3) |
| T2 cú pháp | 3 tệp .py biên dịch · `node --check` settings.js · khối `<script>` nội tuyến |
| T3 «Hiệu quả» B | chạy **nguyên văn** hai hàm vẽ trong Node với dữ liệu máy chủ 14/12: mã cũ hiện 4 số 49.8% · 46.0% · 42.9% · 46.6%; mã mới 4/4 «—» + «chưa đủ cơ sở hiển thị», thẻ 5 «TẮT», trọng số 37% / 40% / TẮT; ngày không có lý giải: cũ 70/0/30, mới «—» ×3 + câu gợi ý |
| T4 F | K1–K6 đạt trên nền đã có v2-5; 26 nút tab; payload V87 36 → 33 khoá |
| T5 v2-5 | K1–K7 đạt trên nền đã có F |
| T6 C22 | hàm load* 76 → 76 · setInterval 2 → 2 · kích thước +0,26% |
| T7 quét ngược | 3 khoá payload gỡ còn chữ ở 5 tệp — cả 5 phân loại: không đọc payload `/api/admin/master-board` (2 bản chép cũ không phục vụ · 1 tên thư mục công cụ vận hành · 1 chữ tài liệu · 1 đường dẫn tài liệu cũ trong payload khác) |
| T8 · T9 | chuỗi phiên bản `?v=20261215-fu496d2` đúng 1 lần · cổng QD-096 trên cây tạm `KIEM_QD096=DAT` + thử chặn 10/10 |

### 3.2 Hàm dựng payload thật trên máy chủ (`fu496_dot2/kiem_may_chu_dot2.py`, DB chỉ đọc, chặn mạng — kho riêng)

| chế độ | kết quả |
|---|---|
| `--cu` (mô-đun đang phục vụ trước cài) | **TRƯỢT đúng kỳ vọng:** V87 còn 3 khoá chết · V98 thiếu khoá ảnh chụp + bảng nguồn · P3 còn 10 «❌ NOT FIRED» dù công tắc G4 trên máy chủ = False · không có dòng V81 «⏸ ĐÃ GỠ» |
| `--chay-kho` (bơm nguyên văn bản đợt 2) | **ĐẠT:** V87 33 khoá, 4 số đếm 530 · 267 · 15 · 573 · V98 ảnh chụp 2026-05-09, 14 bảng nguồn «đã dừng» (ngày ghi cuối 30/05 → 02/12), P3 11/11 «⏸», P4 «đã rút» 1 |
| `--sau-cai` | **ĐẠT** (11:16:51 trong lượt cài và chạy lại riêng) |

Vấp trong bản nháp phép này: lần đầu đọc sai chỗ khoá (`p["p3"]`) — thật ra P3/P4 nằm trong `payload["panels"]` ⇒ lần chạy `--cu` đầu «trượt» một phần vì
lý do sai. Sửa rồi chạy lại cả hai chế độ trước khi viết bộ cài (mục 7).

### 3.3 Lệnh gỡ về của hai bộ cài FU-496 — lỗi có sẵn từ đợt 1

- 11:17, chạy `cai_fu496_dot2.py --sau-cai` riêng sau khi cài ⇒ `AssertionError ('phasechk', 0)`. Nguyên nhân: bộ cài nạp `va_fu496_dot2` ở đầu tệp; bộ ghép
  đọc **kho** rồi áp chuỗi cũ→mới — mà kho vừa được ghi bản đợt 2 ⇒ không còn chuỗi cũ. `--go-ve` nạp cùng đường ⇒ **cũng vỡ**.
- Rà cả họ (RM-07): `cai_fu496_dot1.py` cùng kiểu ⇒ chạy thử chế độ chỉ đọc: vỡ «settings.html: chuỗi cũ khớp 0 lần». Tức **lệnh gỡ về đợt 1 chưa từng
  chạy được kể từ lúc kho ghi bản đợt 1 (15/12 02:3x)** — chưa ai gọi tới nên chưa lộ. Phiếu cài đợt 1 mục 5 ghi lệnh này như đã sẵn sàng ⇒ đã thêm dòng
  đính chính có ngày vào phiếu (không sửa chữ cũ).
- Rà tiếp 17 `cai_*.py` của phiên 06/12: chỉ hai bộ cài FU-496 dựng bản mới từ kho; các bộ khác dùng bảng sha ghi cứng hoặc tệp dựng sẵn — thử nạp 4 bộ
  gần nhất ở chế độ không cài: nạp được.
- Hệ quả thứ hai nếu chỉ vá phần nạp: gỡ đợt 1 lúc đợt 2 đang chạy sẽ trả bản cũ của `settings.html` · `settings.js` · cổng QD-096 ⇒ **xoá luôn thay đổi
  đợt 2** mà không báo. ⇒ thêm chốt `chan_go_ve`.

### 3.4 QD-102 trôi do lần cài này

`_v10920_decision_ledger.py` sau cài: QD-102 🔴 TRÔI — K1 thiếu 4 chuỗi, cả 4 là chuỗi phiên bản `settings.js?v=20261215-fu496d1` (settings.html + 3 chỗ trong
cổng QD-096) mà đợt 2 thay bằng `…fu496d2`. Đây là thay đổi hợp lệ (QD-103), không phải hỏng.

### 3.5 Tệp «21 chỗ lệch prompt» (`chi_thi_1512/prompt/21_CAU_LECH_PROMPT_20261215.md`)

- **Nguồn trích:** prompt thật gửi 3 model ngày 14/12, dựng lại từ hàm đang phục vụ; băm khớp vết lượt chạy thật — MN `2d69623c27e703c0` · MT
  `4ece39e983ff0c80` · MB `186958df884ab75b`. 76/76 dòng trích khớp nguyên văn (`ghi_21_cau_md.py` soát trước khi ghi; thử đưa một dòng trích sai ⇒ từ
  chối ghi). Phép kiểm vị trí 21 mục: `kiem_21_cau_1412.py` ⇒ `KIEM_21_CAU_1412=DAT`.
- **Cách đếm 21:** bảng K13 của V11360 có 18 chỗ lệch chữ + 1 chỗ mới + 2 lệch theo dữ liệu = 21. (V11360 ghi «20 + 1»; con số 20 không đếm thẳng ra được
  từ bảng — tệp nói rõ.)
- **Hai mục vào máy:** mục 1 nhãn «CHỐT HẠ» (vào phiếu FINAL ×1,5) · mục 2 thang Strength (vào FINAL qua strength/10). Còn lại là chữ: câu treo, câu
  sai sự thật (mục 14 «giải khác không đưa vào — giới hạn của dữ liệu»: DB có đủ giải), chỗ trỏ sai; mục 15 là việc anh **đã duyệt ở QD-094** mà mã chưa
  làm.
- **Nói thẳng về trạng thái quyết định:** gói sửa prompt (FU-531) chưa từng được anh chọn từng mục; FU-531 đóng 14/12 theo hiện trạng khi dọn sổ (QD-101).
- **Khuyến nghị trong tệp:** (c) sửa theo 3 đợt, giữ mục 11 (câu GAN — QD-037): đợt 1 chữ không vào máy · đợt 2 mục 1 · đợt 3 mục 2. Mỗi đợt một mã QD
  mới + phiếu cài + dump lại prompt khớp băm + đo nhãn / strength trước–sau; **không** chấm trúng/trượt (QD-085 G1). Trả lời gọn mẫu: «prompt c theo 3
  đợt» / «prompt b» / «prompt a giữ» / nêu số mục.
- **Chưa đo lại trong phiên:** phân bố nhãn của claude (82 câu: CHOT_HA 27 · SKIP 21 · CHOT_1_SO 18 · DE_XUAT 14 · DU_DOAN 2) chép từ ghi chú FU-531
  (V11346).

### 3.6 Thiếu đài — đo 8 tháng (`chi_thi_1512/fu539/do_thieu_dai_lich_su.py` ⇒ `_out.txt`, DB máy chủ chỉ đọc 15/12 11:03)

| đo | kết quả |
|---|---|
| ngày-miền lần cào đầu thiếu đài rồi vào vòng chờ (từ 14/04) | **109** — MT 75 · MN 34 (toàn thứ Bảy, ngày 4 đài) |
| vòng chờ hết giờ mà chưa đủ | **0** |
| thời gian tới khi đủ | MN p50 458 s · p90 585 · tối đa 1.125 (07/11, đủ 16:48:44) · MT p50 62 · tối đa 336 · MB p50 93 · tối đa 283 — trần 1.800 s |
| ngày-miền kết thúc thiếu đài so lịch (từ 14/04) | **0 / 735** · nhật ký: `STATION_INCOMPLETE` · `NO_RESULT_AFTER_RETRY` · `INCOMPLETE_NOT_WRITTEN` · `DOWNSTREAM_BLOCKED` đều 0 dòng |
| cờ cuối lượt cào (từ 04/04) | COMPLETE 763 · DEGRADED 1 (11/04 MN 1/4) |
| thiếu thật (trước 14/04) | 8 ngày-miền: MN thứ Bảy 14/03 · 21/03 · 28/03 · 11/04 (lần đầu chỉ Hậu Giang) · MN 27/03 · MT 28/03 · MB 26/03 · MN 12/04 (lỗi mã, không phải xổ muộn) |
| đường điền các ca đó | bấm tay «Chạy ngay» (28/03 MN) · một lượt cào lại chưa rõ nguồn (28/03 MT) · lượt bù khởi động sau sửa lỗi mã (12/04) · 5 ca chưa rõ — **không ca nào do lượt tự động định sẵn** |

- Mã đang chạy: vòng chờ 30 lượt, trần 1.800 giây (`scheduler.py:1500–1548`) ⇒ hết chờ muộn nhất MN 17:00 · MT 18:00 · MB 19:00. H2 «cào lại sau 20 phút»
  đã nghỉ (`:1724–1733`); lượt bù khi khởi động bỏ qua miền **đã có một phần** dữ liệu (`:8247–8258`).
- **Giới hạn giờ khoá:** lượt AI miền sau bị khoá sau 16:58 (MT) · 17:58 (MB) ⇒ một lượt bổ sung chạy sau 17:00 / 18:00 **không cứu được lượt AI miền sau**;
  nó cứu dữ liệu kết quả, phép dò, đánh giá ngày và dữ liệu cho lượt sáng hôm sau.
- Chưa tìm thấy trong ba sổ câu anh nói đúng «thiếu đài phải cào cho đủ» trước 15/12 (có thể anh nói với TanPhatAI — Notion chưa tra). Dấu gần nhất: QD-020
  (04/08) · QD-038 (06/08) «đủ dữ liệu, verify rồi mới dự đoán»; 08/12 (V11324) agent đã đề xuất «cào lại lần hai» — treo tới nay.

## 4. Hướng xử lý và vì sao chọn

- **Cài ba khung ngay trong ngày** (khung 11:1x, trước giờ cấm 15:00): anh đã chọn, ảnh đã trình, chạy khô sạch ⇒ cài ở khung gần nhất. Mỗi thay đổi có phép
  riêng trượt trên mã cũ.
- **Gỡ về:** ghi cứng bảng sha thay vì sửa bộ ghép — bộ ghép chỉ có nghĩa **trước** khi kho đổi; sau đó thứ duy nhất cần là sha cũ/mới + bản giữ trên máy
  chủ. Chốt `chan_go_ve` vì gỡ mù một đợt cũ sẽ xoá đợt mới mà không báo.
- **QD-102 K1:** không nới phép — chỉ áp đúng 4 cặp đổi phiên bản đợt 2 lên chuỗi đợt 1 rồi dò nguyên văn; mọi chuỗi đợt 1 khác vẫn phải có y hệt. Thêm ca
  «mất chuỗi phiên bản cả hai đợt ⇒ trượt».
- **FU-539 3(a):** chọn «kiểm tra hằng ngày ở mốc sau giờ xổ» (một trong hai cách anh nêu), **không** chọn «nới thời gian verify»: 8 tháng chưa ngày nào cần
  quá 18,75 phút; nới vòng MN tới 17:30 chồng giờ job cào MT (cùng biến `CURRENT_RUN_ID`); không vượt được giờ khoá; không cứu ca khởi động lại giữa chừng.
  Lượt bổ sung **chỉ thêm** đài chưa có, đủ ô thẻ giải, có trong lịch; **không ghi đè** ô nào; dò chỉ khi đủ (QD-102: không hạ phép kiểm). Cảnh báo (đề xuất 1)
  là script đứng riêng như D7 — dịch vụ chết vẫn báo được.
- **Không ép cài FU-539 trước 15:00:** thêm mã vào `scheduler.py` + ghi `lottery_results` (bảng khoá) ⇒ phải thử đầu–cuối trên bản chép (gồm phát lại ngày
  thật 11/04 · 28/03) trước; cài sau lượt đánh giá tối.

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `web/frontend/settings.html` · `settings.js` · `monitoring.html` · `web/backend/_v87_master_board.py` · `_v98_command_center.py` · `_v20261205_kiem_qd096.py` | **ĐÃ CÀI** 15/12 11:13:39 — bản đợt 2 (kho = máy chủ khi bỏ CR) |
| `chi_thi_1512/fu496_dot2/va_fu496_dot2.py` (+ `thu_fu496_dot2_out.txt`) | ghép 3 khung từ tệp đề xuất đã dựng ảnh + 9 phép thử |
| `fu496_dot2/kiem_may_chu_dot2.py` (+ 3 `_out`, gồm bản chạy trên mã cũ) | hàm dựng payload thật trên máy chủ — **kho riêng** (mở kết nối máy chủ) |
| `fu496_dot2/cai_fu496_dot2.py` (+ `_kiem_truoc_out` · `_cai_out` · `_sau_cai_out` · `_sau_cai_tren_ma_cu_out` · `_moc.json`) | bộ cài — **kho riêng** (mở kết nối máy chủ) |
| `fu496_dot2/phieu_cai_fu496_dot2.md` | phiếu cài 6 mục |
| `fu496_dot1/cai_fu496_dot1.py` · `fu496_dot2/cai_fu496_dot2.py` | vá gỡ về: bảng sha ghi cứng · chỉ nạp bộ ghép khi `--cai` · chốt `chan_go_ve` |
| `fu496_dot2/thu_go_ve_hai_dot.py` (+ `_out`) | thử gỡ về hai đợt **không gỡ thật** — kho riêng (đọc sha trên máy chủ) |
| `fu496_dot1/phieu_cai_fu496_dot1.md` | thêm dòng đính chính 15/12 ~11:25 ở mục 5 |
| `chi_thi_1512/kiem_qd102.py` | K1 áp 4 cặp đổi phiên bản đợt 2 · thêm ca T2b |
| `chi_thi_1512/kiem_qd103.py` | **mới** — phép máy QD-103 (K1 dấu hiệu 3 khung · K2 C22 · K3 gỡ về an toàn) — **kho riêng** (mẫu dò chứa tên tab cũ và chuỗi lệnh của bộ cài) |
| `chi_thi_1512/so_qd103.py` | ghi QD-103 vào sổ (10:5x) |
| `chi_thi_1512/prompt/21_CAU_LECH_PROMPT_20261215.md` (+ `kiem_21_cau_1412.py` · `_out` · `ghi_21_cau_md.py`) | tệp anh hỏi; toàn văn prompt 3 miền `prompt_day_du_{MN,MT,MB}_20261214.txt` — **kho riêng** |
| `chi_thi_1512/fu539/do_thieu_dai_lich_su.py` (+ `_out`) · `THIET_KE_3A_DE_XUAT_1.md` | đo 8 tháng (kho riêng — mở kết nối máy chủ) + thiết kế 3(a) + đề xuất 1 |
| `chi_thi_1512/BANG_VIEC_MO_20261215.md` | dòng FU-496 · FU-539 · prompt cập nhật |
| sổ theo dõi | FU-496 → `DEPLOYED_PENDING_LIVE_VERIFY` hạn 17/12 · FU-539 khối cập nhật (giữ hạn 16/12) |

## 6. Cổng kiểm

**Phiếu cài (PRJ-INSTALL-CHECKLIST-001) — trích `fu496_dot2/phieu_cai_fu496_dot2.md`:**

| mục | nội dung |
|---|---|
| 1 Quyền | không thêm route; `/monitoring` + 2 route admin vẫn 401 cho khách; `/settings` `/` vốn 200 (HTML tĩnh); không thêm lệnh ghi |
| 2 Giờ cấm | cài 11:13:39 — ngoài 05:00–06:30 · 15:00–18:45 · phút :04–:06; không phải việc đổi số |
| 3 Phép riêng | T1–T9 (3.1) + hàm dựng payload máy chủ `--cu` TRƯỢT / `--chay-kho` ĐẠT (3.2) |
| 4 Điểm dừng | sha tải lên ≠ bản thử · tệp máy chủ lạ · không lên sau 3 phút · PID không đổi · job ≠ 19 · Traceback · khách không 401 · sha phục vụ sai · mã HTTP 5 đường đổi · dòng cũ 4 bảng khoá đổi · kiểm hàm máy chủ trượt |
| 5 Gỡ về | bản giữ 6 tệp đuôi `pre_fu496d2_1512_20261215_1113` (sha = bản cũ, đã đo) · `cai_fu496_dot2.py --go-ve` (đã vá, thử không gỡ thật ĐẠT) |
| 6 Kiểm sau cài | thứ đang phục vụ: sha 6 tệp · `/settings.js?v=…fu496d2` + `/settings` trả sha mới · hàm dựng payload của mô-đun trên đĩa máy chủ ĐẠT |

| phép | kết quả |
|---|---|
| `va_fu496_dot2.py` | `THU_FU496_DOT2=DAT` |
| `kiem_may_chu_dot2.py --cu` / `--chay-kho` / `--sau-cai` | TRƯỢT (mong trượt) / ĐẠT / ĐẠT |
| `cai_fu496_dot2.py --sau-cai` chạy **trên mã cũ trước khi cài** | TRƯỢT 11 lỗi (6 sha tệp · 2 sha phục vụ · 3 phép hàm) — phép sau cài chặn được |
| `cai_fu496_dot2.py --cai` | `CAI_FU496_DOT2=DAT` · PID 3965434 → 4028123 · job 19 = 19 · Traceback 0 · 4 bảng khoá: predictions `4b65c7f7bb9fd916` · final_bundles `ccf975c5338e7a93` · lottery_results `4ac3d8a3174eb1ba` · model_daily_eval `9b7083332f315c54` giữ nguyên |
| `cai_fu496_dot2.py --sau-cai` (sau vá) | `SAU_CAI_FU496_DOT2=DAT` |
| `thu_go_ve_hai_dot.py` | `THU_GO_VE_HAI_DOT=DAT` — G1 nạp được ở nhánh gỡ về · G2 máy chủ thật: đợt 1 chặn đúng 3 tệp đợt 2 đã đổi, đợt 2 chặn 0 · G3 ca giả · G4 bản trước vá đợt 1 vỡ khi nạp (lỗi có thật) |
| `_v20261205_kiem_qd096.py` · `--thu-chan` | `KIEM_QD096=DAT` · 10/10 |
| `kiem_qd102.py` · `--thu-chan` | `KIEM_QD102=DAT` · 9/9 (thêm T2b) |
| `kiem_qd103.py` · `--thu-chan` | `KIEM_QD103=DAT` · 8/8 |

Cổng tài liệu + bộ lọc công khai + cổng báo cáo: `CONVERSATION_CONTEXT_V11363`.

## 7. Vướng vấp

- Phép kiểm máy chủ bản nháp đọc P3/P4 ở tầng ngoài payload (thật ra trong `payload["panels"]`) ⇒ lần `--cu` đầu «trượt» một phần vì lý do sai, chạy khô
  báo trượt giả. Bắt được trước khi viết bộ cài; sửa và chạy lại.
- Bộ cài bản đầu nạp bộ ghép ở mọi chế độ ⇒ sau cài `--sau-cai` vỡ (11:17). Kiểm sau cài **trong lượt cài** đã chạy xong và ĐẠT trước đó (bộ ghép còn nạp
  được lúc ấy), nên cài không bị ảnh hưởng; lỗi nằm ở **lệnh dùng sau**. Từ đó tìm ra lỗi cùng họ ở đợt 1 (3.3).
- Chọn dấu hiệu cũ cho QD-103 bằng chuỗi `parseFloat(wr) >= 30` ⇒ phép trượt giả vì chuỗi này còn ở một bảng khác của settings.js (dòng 1276) — đổi sang
  đúng dòng tính % của 4 thẻ (RM-09: đọc ngữ cảnh, không đếm chuỗi).
- QD-102 trôi sau cài (3.4) — lường trước được nhưng chỉ phát hiện khi chạy bộ kiểm sổ; bài học đã có trong ghi nhớ («đổi … ⇒ sửa sổ quyết định cùng lúc»).

## 8. Gỡ về

`python docs/phien_20261206/chi_thi_1512/fu496_dot2/cai_fu496_dot2.py --go-ve` — trả 6 tệp từ bản giữ trên máy chủ + khởi động lại + so sha/PID (~1–2
phút); kho: `git checkout` 6 tệp về commit trước. Gỡ đợt 1 (nếu cần): gỡ đợt 2 trước, rồi `fu496_dot1/cai_fu496_dot1.py --go-ve` (chốt mới tự từ chối nếu
còn tệp của đợt sau). Không có thay đổi dữ liệu nào phải trả. Tệp prompt + thiết kế FU-539: chỉ là tài liệu — `git revert`.

## 9. Theo dõi tiếp

| việc | ai | chặn ở đâu |
|---|---|---|
| FU-496: xem 3 khung trên trình duyệt (trang Cài đặt › «Hiệu quả» · /monitoring V87 · V98) — đợt 1 cũng chưa ai xem | anh | đăng nhập admin; agent sửa nếu lệch ảnh đã duyệt |
| FU-496: a3c / a3d · G3-số | anh | cần mã QD riêng (chưa trình lại) |
| **FU-493 Phần 1 — D1–D8 an toàn học lại** (khuyến nghị: D1 có · D2 (b) · D3 có · D4 có · D5 có · D6 có · D8 chưa) — **D3 + D4 phải cài trước Chủ Nhật 20/12 02:00** | anh | chưa trả lời — câu hỏi bằng lời thường ở `chi_thi_1512/CAU_HOI_OWNER_GIAI_NGHIA_20261215.md` Phần 1 |
| FU-539 3(a) + đề xuất 1: dựng lượt bổ sung đài thiếu + cảnh báo cào hỏng, thử đầu–cuối trên bản chép (8 ca + phát lại 11/04 · 28/03), phiếu cài, cài ngoài giờ cấm | agent | bản sau (QD-103 đã duyệt) |
| FU-539 đề xuất 2 (a): giữ chuỗi AI MB chạy khi MN thiếu đài — không đổi mã; ghi nhận | — | xong (không có việc) |
| FU-539 lượt cào tự nhiên 15/12 (MN 16:30 · MT 17:30 · MB 18:30) | agent 18:50 | chờ giờ |
| FU-493 D7 lượt tự nhiên 16:53 · 17:53 · 18:10 | agent 18:50 | chờ giờ |
| prompt — chọn (a) / (b) / (c) hoặc số mục | anh | tệp `prompt/21_CAU_LECH_PROMPT_20261215.md` mục 4; sửa mục nào cũng cần mã QD mới |
| bộ cài cũ khác cùng kiểu «nạp bộ ghép ở đầu tệp» (ngoài FU-496) | — | **đã rà trong bản này:** 17 `cai_*.py` của phiên 06/12 — chỉ 2 bộ cài FU-496 dựng bản mới từ kho; các bộ khác dùng bảng sha ghi cứng / tệp dựng sẵn; thử nạp 4 bộ gần nhất (g6_nhan · d7 · 539c3 · g6_fu501) ở chế độ không cài: nạp được |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Phần 2: 1/B nhà em 2/A nha em 3/A là được Phàn 3 1/ làm 2/a 3/a, thiếu phải cào cho đủ … anh nghĩ lý do là đây. Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu mới liên tục . 21 câu mâu thuẫn trong prompt …» — 15/12/2026 10:53:58 | dấu giờ phiên; QD-103 `nguyen_van` |
| `OWNER_SAID` | «toàn mã số hiệu D1,2,3,4,5,6,7 là gì có nắm đâu mà chốt em? chi tiết ở tổng kết chứ» — 15/12/2026 10:28:28 | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | 6 tệp đợt 2 đang phục vụ (sha · route khách · hàm dựng payload); lệnh gỡ về đợt 1 vỡ khi nạp từ 02:3x tới bản vá | `fu496_dot2/cai_fu496_dot2_cai_out.txt` · `thu_go_ve_hai_dot_out.txt` (G4) |
| `CODE_DID` | từ 14/04: 109 lần cào đầu thiếu đài, 0 kết thúc thiếu; vòng chờ 30 phút; không lượt tự động nào điền đài thiếu sau vòng chờ | `fu539/do_thieu_dai_lich_su_out.txt` · `scheduler.py:1500–1548` · `:1724–1733` · `:8247–8258` |
| `DOC_SAID` | phiếu cài đợt 1 mục 5: «Lệnh: … `cai_fu496_dot1.py --go-ve` (trả 11 tệp + khởi động lại + so sha/PID, ~1–2 phút)» | `fu496_dot1/phieu_cai_fu496_dot1.md` §5 |

**Lệch đã thấy:** `DOC_SAID` (phiếu đợt 1: lệnh gỡ về sẵn sàng) ≠ `CODE_DID` (lệnh vỡ khi nạp) ⇒ đã vá + thêm đính chính có ngày vào phiếu. `OWNER_SAID`
(«thiếu khả năng là đài sổ muộn vượt mốc») ↔ `CODE_DID`: đúng cho giai đoạn trước 14/04; từ 14/04 đài về muộn đều nằm trong vòng chờ 30 phút — chỗ hở còn
lại là nguồn hỏng lâu / khởi động lại giữa chừng, và đúng là **không có lượt nào điền lại** như anh nói.

TanPhatAI cần làm: ghi FU-496 đợt 2 (3 khung «Hiệu quả» B · F A · v2-5 A) là **DEPLOYED, đã kiểm thứ đang phục vụ, chưa có người xem trên trình duyệt**;
ghi QD-103 đã có phép máy `kiem_qd103.py` (phần FU-496) — phần FU-539 3(a) + cảnh báo chưa cài; ghi FU-493 Phần 1 (D1–D8) **chưa có câu trả lời của anh**,
D3 + D4 phải cài trước 20/12 02:00; ghi lệnh gỡ về đợt 1 đã vá (trước bản này không chạy được). Code đi trước tài liệu: cài 11:13 trước khi ghi sổ — dòng
sổ tương tác 15/12 10:53:58 (kết quả V11363).
