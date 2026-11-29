# THIẾT KẾ HỆ THỐNG FINAL — Lottery_AI_Test (bản tổng hợp sau hai giám khảo)

> **Viết:** 30/11/2026 ~00:45 → ~01:20 giờ VN · **bước:** tổng hợp "thiết kế hệ final" của đợt tổng kết (chỉ đọc).
> **Khung:** bản `tk_toi_gian_van_hanh.md` (TỐI GIẢN VẬN HÀNH — thắng ở cả hai giám khảo: 58 · 53 · 47 và 57 · 48 · 50). Ghép các ý đúng của
> `tk_trung_thuc_va_quyet_dinh_owner.md` (TRUNG THỰC) và `tk_an_toan_va_rui_ro.md` (AN TOÀN). Mọi chỗ giám khảo bắt lỗi đã **mở lại tệp nguồn**
> rồi mới giữ / sửa / bỏ — bảng truy vết ở mục 10.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
> (tệp này + `tkf_01_kiem_final.py` + `tkf_01_out.txt`).
> **Tầng (RM-12):** G2a là **DEPLOYED** (cài 22:49 29/11; crontab đọc lại khớp từng byte; ảnh chụp chỉ-đọc 23:57: md5 `261cbbdb`, 52 dòng chạy).
> "Đã dừng hẳn" còn chờ kiểm sống (F01). **Mọi thứ khác trong tệp là ĐỀ XUẤT** (tầng REPORT). Số đếm bộ phận là REPORT_PROVEN trên ảnh chụp.
> 38 sự thật mà bản này dựa vào đã kiểm lại từ tệp nguồn bằng `tkf_01_kiem_final.py` → `tkf_01_out.txt` (**38/38 PASS**, mục 13).
> **Quy ước chữ:** «…» chỉ dùng cho **nguyên văn lời anh** (kèm giờ). Chữ của agent, nhãn máy, câu đề xuất đặt lên trang để trong "…" hoặc `…`.
> **Tôn trọng quyết định đang hiệu lực:** QD-085 (G1–G6) · QD-084 / PRJ-EXPERIMENT-GATE-001 · QD-080 · QD-013 · luật "luôn ra số" · giao diện
> đổi phải qua **ảnh** demo anh duyệt · khung cấm 05:00–06:30 và 15:00–18:45. Chỗ nào đổi quyết định đều ghi **ĐỔI QĐ** để anh ký.
> **Không có** đề xuất thử nghiệm / model / luật mới nhằm nâng tỉ lệ trúng (QD-085 G1).

---

## 0. Nói ngắn cho anh (10 ý)

1. **Hệ final không cố làm anh lời hơn.** Kiểm thẳng 7 năm kết quả xổ (V11212: 305.667 giải, 90 phép đăng ký trước) cho thấy không có quy luật
   khai thác được — mọi cách chọn số cùng kỳ vọng mất 2% tiền đặt. Thứ còn tối ưu được chỉ là: **ít hỏng · ít việc · ít tiền · nói thật**.
2. **Mỗi ngày chỉ một đường:** 05:00 ra số → chốt → khoá `/choi` 2 phút trước FINAL (15:45 · 16:58 · 17:58) → cào kết quả → chấm. Phần còn
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
3. **Bộ phận tự chạy: 126 hôm nay → ~51 sau G4 → 39 sau gói G3b** (mục 1.8). Chỉ **hai lần chạm hệ đang chạy**: G4 sáng thứ Hai 07/12 ~07:30
   và gói G3b sáng thứ Hai 14/12 ~07:30 — mỗi lần một chạy khô, một chữ ký, một lần restart.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
5. **Trang phải nói cùng một sự thật.** Ngoài `/choi` trung thực (G4), bản final sửa thêm 3 chỗ đang nói sai: khung "NÊN CHƠI / NÊN BỎ" trên
   `/du-doan` (hứa "+102M" từ một backtest đã rữa) — ẩn; chữ "thiệt cài sẵn 10%/14%" đã rút lại (RL-053) — sửa tại chỗ; "1/1 là thước ổn định để
   quyết định" — đổi sang tiền theo nháy (anh ký, vì đây là khoá của anh ngày 30/07).
6. **Vá lỗ an toàn trước khi chạm hệ:** công cụ khung giờ đang cho deploy lúc 05:10 (đúng lúc chuỗi AI MN chạy); điểm đọc cảnh báo đầu phiên
   chưa chạy thật với Claude Code (không có hook); hai "cửa" có thể hồi sinh thứ đã chết (cửa khẩn cấp roster, cửa bảo trì) được ghi thành lối cấm.
7. **G3b (chỉ model miễn phí) chọn vì bền, không vì rẻ:** 5 model AI trả tiền = 3 tài khoản, đã 2 lần hết tiền, prompt tự mâu thuẫn; về chất lượng
   thì AI và ML **không phân biệt được** (+0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền). Vẫn là **ĐỔI QĐ** — anh ký sau khi xem bảng chạy khô.
8. **Vì sao final không đặt thêm kế hoạch dài:** 384 kế hoạch/lịch/checkpoint từng đặt, chỉ 82 xong đúng hẹn; kiểu bỏ dở phổ biến nhất là
   "đo → dựng panel → hẹn ngày đọc" rồi không ai đọc. Final chỉ còn hai lịch đọc — G6 tháng và kiểm nguồn năm — và cả hai do máy tự chạy.
9. **Sau hai gói: đóng băng mã**, một cửa sổ bảo trì mỗi tháng, mỗi việc một lượt kiểm. Khoản tốn lớn nhất còn lại là công agent: một tối 29/11
   tốn 10,67 triệu token ≈ toàn bộ token model dự đoán tháng 11.
10. **Anh cần làm:** trả lời 13 câu nhóm A trước thứ Năm 03/12 (mục 8; nhắn một câu "đồng ý nhóm A theo khuyến nghị" cũng được); câu 14 em
    trình sau chạy khô (~11/12). **Câu nào chưa trả lời thì hệ giữ nguyên như hôm nay** — không có gì tự đổi.

---

## 0b. Lời anh mà bản này trả lời (nguyên văn + giờ — `docs/SO_TUONG_TAC_OWNER.md:737-748`, trừ dòng ghi nguồn khác)

| giờ | nguyên văn | trả lời ở |
|---|---|---|
| 29/11 ~11:28 | «kiểm tra phân tích đánh giá tiếp các ngày qua sau khi add tiền vào bô sung model. Và phân tích tổng quan , toàn lực hơn nữa đề xuất xử lý mạnh mẻ tinh gọn chuẩn xác hơn nữa . hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh» | mục 0, 4, 9 |
| 29/11 ~12:06 | «Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em» (⇒ QD-085) | mục 2, 3 |
| 29/11 ~12:35 | «Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?» | F02, F06, câu 1 |
| 29/11 ~13:46 | «trang demo anh khong xem được toàn code không ah em không có giao diện … Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã» (phần giữa về bảo mật máy chủ chỉ ghi ở kho riêng) | F02 (ảnh), câu 4, câu 13 |
| 29/11 ~18:53 | «Xong hết chưa tới đâu rồi sao im lặng vậy? hôm nay dự đoán ra sao ?» | F08, câu 11 |
| 29/11 ~19:10 | «ủa em đang làm gì ? mục tiêu cuối cùng là xử lý cái gì? cho một hệ đo lường khá lâu đốt token , đôt thời gian , v.v...» | mục 0, F13 |
| 29/11 ~19:15 | «Trong suốt quá trình vận hành hệ thống từ lúc cài đặt đến nay, đã thử bao nhiu phương pháp, prompt, cơ chế, quy luật soi cầu  v.v... tất tần tật , tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v... em cần kiểm tra phân tích cặn kẻ cụ thể chi tiết và viết bài bảng lại thật chi tiết đầu đủ  không bỏ sót điểm này. ⏎ Sau đó phân tích đánh giá và đề xuất điều chỉnh , fix như thế nào phương án gì để ra một hệ thống final cuối cùng đây . Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .» | cả tệp |
| 29/11 ~19:23 | «Một số tiêu chí, cơ chế, học tập retrain mà anh không thể nhớ nổi nữa em cần tìm hiểu thêm , đọc thêm tài liệu notion liên quan , làm sao để rà soát lại toàn bộ từng ngóc nghách , không bỏ sót điểm nào để tổng kết toàn bộ , toàn lực hơn , cấm làm bừa làm cẩu thả nha em . hệ thống đã quá cũ kỹ rất rất nhiều thông tin cần xem xét đó em .» | mục 1.3 (học lại · tối ưu · luật), F05 (cờ/khoá), F14 |
| 29/11 19:32 (19:31:49) | «Còn nữa em sao em lại cứ thụ động vậy em? các luận điệm , các yêu cầu điều chỉnh code fix , test , thử nghiệm, các kế hoạch, lịch mà trước đây anh và em cùng nhau nghiên cứu và xử lý ở từng giai đoạn thực nghiện , chạy thử landtesst cấc thứ nữa em sao em lại bỏ qua chỗ này?» | F08 (điểm đọc chạy thật), F14 (đóng việc cũ có lý do), mục 0 ý 8 |
| 31/05 ~14:00 (`CHANGELOG.md:23304`) | «hệ thống tê liệt 21-22 ngày mà KHÔNG một cảnh báo nào — quá nguy hiểm. Cần cơ chế theo dõi cảnh báo NGAY.» | F08, câu 11 |
| 30/07 ~00:29 (`CHANGELOG.md:18395`) | «Nếu tính cả bonus x hit vào thì tỉ lệ lợi nhuận và tiền thu về như thế nào cho 3 miền... cái này a chỉ xem cho biết thôi đừng kỳ vọng quá nó ảo, cái 1/1 ổn định lâu dài là cái đang quan tâm nhất» | câu 3 (đổi khoá này cần anh ký) |
| 02/09 ~11:45 (`SO_TUONG_TAC_OWNER.md:650`) | «giá Token ko quan trọng việc này đã nói nhiều lần rồi em. Anh chỉ quan trọng chất lượng, API đắt mà chất lượng, ít nhưng mà chất lượng là được, đơn giá em nghỉ là em rõ đi hỏi câu hỏi dư thừa quá» | F11 lấy lý do độ bền, không lấy giá |

*(Giờ 19:23 / 19:32 là giờ máy trong bản chép phiên; dòng đính chính `:748` ghi «~19:28» là sai — đã đính chính lại 30/11.)*

---

## 1. Hệ thống sau cùng trông thế nào

### 1.1 Một câu

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
một bản tin mỗi tháng, một lần kiểm nguồn mỗi năm — và trang chỉ nói điều đo được.

### 1.2 Luồng hằng ngày (áp sau G4; cột cuối: khác gì sau gói G3b nếu anh ký)

Mốc chốt giữ đúng `docs/MOC_FINAL_TOTAL_OUTPUT.md`. "service" = job chạy trong tiến trình `lottery`; "cron" = lệnh riêng của máy chủ.
Nguồn giờ: `tktg_01_g2_out.txt` (42 job + 38 script đã soát ở G2) · `tktg_03_out.txt` [5].

| giờ (VN) | việc | chạy ở | sau gói G3b |
|---|---|---|---|
| 00:16 | gia hạn chứng chỉ web (panel quản trị, ngoài dự án) | cron | giữ |
| CN 02:00 | học lại 4 ML × 3 miền (`auto_retrain` → `_v10646_retrain_guard.py --force`, chụp checkpoint trước khi học) | service | giữ |
| **05:00** | 4 ML + `smart-ml` + `smart-ensemble` ra số 3 miền từ dữ liệu hôm trước (`auto_free_predict`) | service | giữ |
| 05:10–06:30 mỗi phút | ghi "ĐÃ XONG" khi MN đủ (`_v10979 --region MN --no-lane`, giữ theo QD-020) | cron | giữ |
| **05:15** | chuỗi AI MN (roster QD-080) → bundle MN ~05:16–05:31 (`auto_ai_mn`) | service | job còn nhưng **0 lượt gọi**; bundle từ ML + `combo-super` chỉ-ML (`combo_super.py:1403-1408`) |
| 06:30 · 07:00 | lưới đỡ học lại (`_v10646`) · lưới đỡ job tuần (`_v10648`) | cron | `_v10648` dừng khi cả tối ưu lẫn luật đã tắt |
| mỗi giờ :05 · mỗi 15 phút | sức khoẻ hệ `_v10647` (13 phép hôm nay → 10 sau các gói) · watchdog chuỗi `v10785_watchdog` | cron · service | giữ |
| T2 08:10 | tự kiểm 11 bất biến `_v10800` (kết quả vào điểm đọc đầu phiên — F08) | cron | giữ |
| 14:45 | cổng "không nhìn trước" trên sổ thật `_v10660` (QD-031/032) | cron | giữ |
| **15:40 → 15:43 → 15:45:00** | T-chốt MN (`v10782_t10_chot_mn`) → khoá `/choi` MN (`_v10834`) → **FINAL MN** | service · cron | giữ |
| ~16:15 / 16:30 | xổ MN / `auto_mn`: cào kết quả MN → kiểm → chụp + chấm money-board + `draw_availability_daily` → ML MB chạy lại → chuỗi AI MT → bundle MT | service | AI MT 0 lượt |
| 16:30–16:59 · 16:42 · 16:50 | "ĐÃ XONG" MT (`_v10979`) · AI MT dự phòng (`auto_ai_mt`) · chấm model MN | cron · service | AI 0 lượt |
| **16:55 → 16:56 → 16:58:00** | T-chốt MT → khoá `/choi` MT → **FINAL MT** | service · cron | giữ |
| ~17:15 / 17:30 | xổ MT / `auto_mt`: cào MT → kiểm → chụp money-board → ML MB bản cuối → chuỗi AI MB → bundle MB | service | AI MB 0 lượt |
| 17:25–17:59 · 17:42 · 17:45 | "ĐÃ XONG" MB · AI MB dự phòng · chấm model MT | cron · service | AI 0 lượt |
| **17:55 → 17:56 → 17:58:00** | T-chốt MB + `mb_prediction_watchdog` → khoá `/choi` MB → **FINAL MB** | service · cron | giữ (vá `scheduler.py:922/977` cùng G3b) |
| 18:02 · 18:05 | chốt chặn hạn theo giây `_v10891` · tự kiểm nhất quán `_v10900` (26 phép) | cron | giữ |
| ~18:15 / 18:30 · 18:45 | xổ MB / `auto_mb`: cào MB → chấm ngày · chấm model MB | service | giữ |
| 19:00 | cổng lợi thế QD-013 `_v10945` (nhãn theo câu 9) | cron | giữ |
| 20:00 · 20:20 | chấm ngày dự phòng (`auto_daily_eval`) · chấm model đối soát (`auto_model_daily_eval`) | service | giữ |
| 20:45 | `_v10861` chấm phần hiển thị `/choi` — **chỉ còn** nếu chạy khô G4 chưa chứng minh bỏ được (mục 3.3 bước 3) | cron | như cột trái |
| *(tới khi anh ký câu 14b)* | dây chuyền luật: đào luật T2 00:30 · xếp hạng MB 04:45 + 20:30 · canh 17:00 · chấm 20:15 | service | dừng |
| *(tới khi anh ký câu 6)* | tối ưu trọng số CN 03:00 | service | dừng |

### 1.3 Hằng tuần (anh hỏi 19:23 về «… học tập retrain …»)

| cơ chế | số đo | trong hệ final |
|---|---|---|
| học lại 4 ML mỗi CN 02:00 + lưới đỡ `_v10646` 06:30 (model > 8 ngày ⇒ tự học lại; chụp checkpoint 28 tệp, giữ 6 bản) | bản đóng băng ≈ bản học lại (cửa sổ hẹn trước MN +2,8 điểm cho bản đóng băng, z +0,52 — `pb_hoc_tap.md` kết luận 1); `_v10646` đã cứu 4 lần (15/06 · 24/06 · 03/07 · 13/07) | **GIỮ** — miễn phí, ổn định; dừng thì phải sửa 3 bộ canh mà không được gì đo được |
| tối ưu trọng số CN 03:00 | cổng QD-079 chặn ghi **33/33** lần; trọng số đứng yên từ 13/09 03:16; 16–20 phút CPU/tuần | **DỪNG** nếu câu 6 (F10) — không đổi số |
| dây chuyền luật + `MINED_RULES_MODE='soft'` (`main.py:124`) | ~75 họ luật đã thử, không họ nào giữ được lợi thế khi đo tiến (`quy_luat/quy_luat.md` §0 ý 1–2) | **DỪNG** nếu câu 14b — đổi số official ⇒ gom vào gói G3b (F11) |
| xếp hạng / thăng hạng model | không có máy tự thăng hạng; "giải đấu model hằng tuần" của QD-080 chưa từng có mã | để nguyên trên giấy; QD mới của gói G3b ghi `thay_the` phần này |
| ghi đè MN V10640 | 175 ngày z +0,58 | **GIỮ tới 26/02/2027** (QD-081 6c, FU-183) rồi tắt nếu vẫn ≈ 0 |

### 1.4 Hằng tháng

- **20:30 ngày 1:** G6 `_v11212_tong_ket.py` (chỉ đọc DB; đã cài 22:49 29/11; lần đầu 01/12). Sau F08 in thêm mục [8] "bản tin tháng" một trang
  (9 dòng: máy có ra số đủ không · bạch thủ so ngẫu nhiên · tiền theo thước so kỳ vọng −2% ± dao động · tiền thật nếu anh ghi ví · chi phí tháng ·
  việc đang chờ anh · câu cố định "không có cách chọn số nào lời hơn về lâu dài").
- **Báo anh:** tin nhắn (nếu câu 11 = có) hoặc ngay câu trả lời đầu tiên của phiên đầu tháng.
- **Một cửa sổ bảo trì** sau G6 (F13): chỉ sửa những gì bản tin / điểm đọc báo; mỗi việc một bản đóng.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 1.5 Hằng năm

- **20:40 ngày 01/01:** kiểm nguồn kết quả xổ `_v11212_kiem_nguon_xo.py` (90 phép đăng ký trước). Mong đợi `KHONG_CO_QUY_LUAT_KHAI_THAC` ⇒ không
  làm gì. Chỉ khi in `CO_DAU_HIEU` mới gọi anh — và vẫn phải qua đủ các bước ở mục 9.
- **26/02/2027:** mốc tắt lớp ghi đè MN V10640 nếu vẫn ≈ 0 (QD-081 6c).

### 1.6 Anh thấy gì trên trang (sau G4, qua ảnh anh đã duyệt)

- **`/du-doan` (công khai):** số 3 miền như nay + một câu ngắn **không có số**: "Chưa có lợi thế đo được so với chọn ngẫu nhiên." (QD-084 khoản 5 —
  câu không số để khỏi cũ đi thành sai). Khi đăng nhập admin **không còn** khung "NÊN CHƠI / NÊN BỎ HÔM NAY".
- **`/choi` (admin):** số official khoá trước giờ xổ (MN bạch thủ · MT/MB song thủ nếu câu 1 = A); nhãn CHƠI / CÂN NHẮC / NGHỈ kèm dòng "không phải
  tín hiệu lợi thế — chỉ là gợi ý mức vốn" (anh chọn 29/11 ~12:35); **tiền thật** nếu luôn đánh đúng cách này, tính **theo nháy** (câu 3), cạnh đường
  kỳ vọng −2%; "số ngày trúng" làm chỉ số ổn định; ô cố định "Có cách nào lời hơn không? — Không, về lâu dài"; cược phụ có nền bên cạnh.
  **Không còn:** "P&L 60 ngày" · "Ổn định 2 nửa" · "Method khác" · dòng "Form realtime … ↗ đang lên" · "Method tuần này … auto theo P&L 60d".
- **Mỗi tháng:** một bản tin. Ngoài ra **không cần** mở `/monitoring` hay trang đo nào.

### 1.7 Phụ thuộc bên ngoài còn lại

Sau gói G3b chỉ còn **nguồn cào kết quả xổ** (trang nguồn đổi định dạng ⇒ phép `scrape_MN/MT/MB` của `_v10647` báo) và **nhà cung cấp máy chủ**
(+ dịch vụ tin nhắn nếu câu 11 = có). Không còn khoá API model, không còn số dư phải nạp. Trước G3b còn thêm 3 tài khoản trả tiền (Anthropic ·
Google · OpenRouter — `tktg_03_out.txt` [8]).

### 1.8 Đếm bộ phận tự chạy (tái lập: `tkf_01_out.txt` [A])

| mốc | dòng cron (lượt/ngày) | job service (lượt/ngày) | khối đo nhúng | điểm tự gọi máy bóng | nhánh BT SWAP | model AI trả tiền | **tổng** |
|---|---|---|---|---|---|---|---|
| hôm nay — sau G2a (DEPLOYED) | 52 (214,2) | 42 (419,6) | 23 | 3 | 1 | 5 | **126** |
| **sau G4** (07/12) — dừng `_v10861` 20:45 + dừng tối ưu | 19 (181,2) | 24 (116,3) | 2 | 0 | 1 | 5 | **51** |
| sau G4 — giữ `_v10861` *hoặc* giữ tối ưu (một trong hai) · giữ cả hai | 19–20 | 24–25 | 2 | 0 | 1 | 5 | 52 · 53 |
| **sau gói G3b** (14/12, nếu anh ký) | 18 (180,2) — 19 nếu giữ `_v10861` | 19 (112,1) | 2 | 0 | 0 | 0 | **39** (40) |
| nhánh câu 1 = B, sau G4 (cận trên) | 48 (210,2) | 30 (408,4) | 2 | 0 | 1 | 5 | 86 |

**Đọc bảng:** con số tổng là **chỉ số tóm tắt** — nó cộng chung những thứ khác đơn vị (một dòng `_v10979` chạy 146 lượt/ngày được tính bằng một
nhánh mã chết), nên không đọc là "giảm 70% khối việc" (giám khảo 2 §2.1). Khối việc thật xem cột lượt/ngày: job trong service giảm ~3,6 lần
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
**trước** G4 nên mọi mốc sau 04/12 +1.

---

## 2. Giữ lại · Dừng · Gỡ bỏ (tên thật)

### 2.1 GIỮ

| nhóm | tên thật | vì sao giữ |
|---|---|---|
| đường ra số (service) | `auto_free_predict` 05:00 · `auto_ai_mn` 05:15 · `auto_ai_mt` 16:42 · `auto_ai_mb` 17:42 · `v10782_t10_chot_mn/mt/mb` 15:40/16:55/17:55 · `auto_mn` 16:30 · `auto_mt` 17:30 · `auto_mb` 18:30 · `auto_model_daily_eval_mn/mt/mb` 16:50/17:45/18:45 · `auto_model_daily_eval` 20:20 · `auto_daily_eval` 20:00 · `auto_retrain` CN 02:00 · `mb_prediction_watchdog` · `v10785_watchdog` + `v10785_watchdog_startup` (19 job — `tkf_01_out.txt` [A]) | là đường ra số và chấm; ba job AI vẫn đăng ký sau G3b (0 lượt gọi) vì không cần sửa mã chuỗi |
| bộ canh (cron) | `_v10646` 06:30 · `_v10647` :05 · `_v10648` 07:00 (tới khi tắt cả tối ưu lẫn luật) · `_v10660` 14:45 · `_v10800` T2 08:10 · `_v10834` 15:43/16:56/17:56 · `_v10891` 18:02 · `_v10900` 18:05 · `_v10945` 19:00 · `_v10979 --no-lane` ×4 · `_v10861` 20:45 (chỉ khi chưa bỏ được — mục 3.3) | đã chặn/bắt lỗi thật: `_v10646` cứu học lại 4 lần, `_v10648` chạy bù 4 + 3 lần, `_v10891` official 372/372 đúng hạn, `_v10660` 116/116 lượt sạch (`tieu_chi/tieu_chi.md` §10; AT §5) |
| cơ chế trong mã | cổng đóng băng `_v10782` (single-flight + `late=1`: 0 dòng official ghi sau giờ xổ 23/07 → 29/11) · cách ly nhà cung cấp + roster gọi token + `output_eligible` fail-closed (11/11 chặn Claude hết tiền trong 1,4 giây) · cảnh báo `OFFICIAL_MODEL_MISSING` · luật luôn ra số (nhãn DEGRADED khi thiếu) · ghi đè MN V10640 tới 26/02/2027 · cổng thử nghiệm `_v11208` (K4) · cổng commit | là các cổng có bằng chứng chặn lỗi thật (AT §5) |
| bảng | 4 bảng khoá `predictions` · `final_bundles` · `lottery_results` · `model_daily_eval` (không cắt dòng nào) · `/choi`: `money_board_lock` · `money_board_daily_lock` · `money_board_verdict_lock` · `money_board_log` · `v10861_choi_display_output` · đầu vào: `draw_availability_daily` · `training_history` · `app_settings` · canh: `system_health` · `system_alerts` · `v10891_deadline_guard` · `v10900_consistency_guard` · `no_lookahead_audit` · `edge_gate_daily` · `ml_retrain_guard_log` · `weekly_guard_log` · `v10800_selfcheck_log` · `scheduler_logs` · ~200 bảng đo / lane: ngừng ghi, **giữ nguyên** làm bằng chứng | QD-082; `_v11055` K1 + QD-055/058/059/063 soi tồn tại bảng |
| trang | `/du-doan` · `/choi` · `/login` · `/settings` · `/search` · `/monitoring` (khối máy đã dừng gắn nhãn, **không gỡ hàm**) · `/du-doan-test` `/nghiem-thu` `/pnl-tracker` `/v82-monitor` `/accuracy` `/filter` (lưu trữ có nhãn) · `/` `/app` `/user-view` (để nguyên — chưa soát ai dùng) | C22 của `_v10900` khoá "số hàm `load*` chỉ được tăng" ⇒ gỡ hàm là LỆCH vĩnh viễn; lượt xem 12–26/11 rơi vào quãng dự án đứng 71 ngày nên chỉ chứng minh "không ai xem trong 3 ngày có hoạt động", không chứng minh "không cần" (`KE_HOACH_DON_DEP_20261126.md:111`) |
| tệp phải giữ dù lịch đã dừng | `_v10861` · `_v10879` · `_v10872` · `_v10821` / `_v10829` · `_v10891` · `_v10945` · `_v10725` · `mb_rule_ranker.py` · 3 tệp `migration_*.py` · thư mục `scripts/` ở gốc · 27 tệp mà `kiem_code` / `go_ve` của quyết định ACTIVE trỏ tới | bị import hoặc bị sổ quyết định gọi (`tktg_01_g2_out.txt:634`; `KE_HOACH_DON_DEP_20261126.md` §4 Đợt 0a) |

### 2.2 DỪNG

| nhóm | tên thật | khi nào · tầng |
|---|---|---|
| Đợt 1 | 18 dòng cron (V11196 · V11197 · V11204) + 5 job đã tắt gỡ hẳn (V11210) | 26–28/11 · **DEPLOYED** |
| G2a | 15 script / 23 dòng: `_v10642_slice_health` · `_v10642_model_progress` · `_v10658_slice_recommendation` ×3 · `_v10730_pnl_forward_track` · `_v10733_consensus_freeshadow_shadow` · `_v10737_output_final_lab_shadow` ×4 · `_v10744_rescue_candidate_monitor` · `_v10789_selector_shadow` ×4 · `_v10801_ml_mark_ab_shadow` · `_v10803_chase_bias_shadow` · `_v10821_total_v2_shadow` · `_v10844_mb_whatif` · `_v10871_model_quality_ledger` · `_materialize_anti_trap_shadow` · `_materialize_do_tre_shadow` | 29/11 22:49 · **DEPLOYED** — ghi "đã dừng hẳn" sau F01 |
| G4 — cron nhóm B | 12 script / 33 dòng: `_mb_advanced_lane_daily.sh` ×2 (kéo theo `_v10679`, `_v10680` đang chạy trong `.sh:16-17`) · `_mt_advanced_lane_daily.sh` · `_v10703` · `_v10822` ×3 · `_v10832` ×3 · `_v10872` ×4 · `_v10879` ×14 · `_v10725` · `_v10829` · `_mb_perpos_daily.sh` · `_v10644` · `_v10677` — cộng `--no-lane` cho 4 dòng `_v10979` — cộng `_v10861` 20:45 nếu bỏ được | T2 07/12 · ĐỀ XUẤT (câu 1) |
| G4 — service | 17 job thử nghiệm: `du_doan_test_pre_result_trigger` (mỗi 5 phút) · chuỗi đêm `lag1_adaptive_exploit_signal_materializer` 23:35 → `adaptive_exploit_v67_materializer` 23:40 → `consensus_v1_materializer` 23:45 → `hybrid_v1_materializer` 23:48 → `drift_monitor_materializer` 23:50 · `v77_post_cascade_rerun` 19:00 · `v77_fast_incident_monitor` 19:05 · `v79_ai_no_token_cross_verify` · `v78_prompt_shadow_audit` · `v80_shadow_completion` · `v93_p0_shadow_audits` · `v94_safe_batch` · `v95_data_integrity_audit` · `v96_master_tracker` (19:08–19:22) · `du_doan_test_safety_net_backfill` 19:25 · `auto_cau_weekly_rerank` T2 04:50 | T2 07/12 · ĐỀ XUẤT — 5 job đầu nuôi `/choi` MT nên phải cùng câu 1 |
| G4 — khối đo nhúng | 17 khối trong `_materialize_closeout_measurements` (`OUTPUT_FORENSICS` · `FRESHNESS_CHAIN` · `EXT_MEASUREMENTS` · `WAVE1_CONTROL` · `CCPD` · `PP1-WATCH` · `CAU-FWD` · `DEPLOY-VERIFY` · `PATTERN-REASONING` · `AGG-SIGNAL` · `MB-RF-SHADOW` · `VERDICT-DIST` · `PROMPT-SECTION` · `OUTPUT-POLICY-REPLAY` · `SHADOW-PROMOTION-SCORECARD` · `MULTI-LANE-SHADOW-P0` · `DU-DOAN-TEST-CLOSEOUT`) + 3 lời gọi cuối chấm model (`scheduler.py:9439-9441`) + `SHADOW_DAILY_COMPARISON` + 3 điểm tự gọi máy bóng (`scheduler.py:5779`, `:8246`, `_v10785_late_fill.py:276`); **giữ** `MONEY-BOARD` và `DRAW-AVAIL` | T2 07/12 · ĐỀ XUẤT |
| G4 — `/choi` | bộ chọn phương pháp theo tuần (`_v10759_money_board.py:585-617`) | T2 07/12 · ĐỀ XUẤT (câu 1) |
| nếu anh ký | `auto_weight_optimizer` CN 03:00 (câu 6, cùng restart G4) · 5 LLM `claude-opus-4-6` · `claude-sonnet-4-6` · `gemini-2.5-flash` · `glm-5.1` · `gpt-oss-120b` ⇒ `RETIRED` (câu 14a) · 5 job luật `auto_weekly_mining` · `auto_mined_rule_eval` · `auto_mb_rule_rerank` · `auto_mb_rule_rerank_morning` · `auto_mb_rule_guard` + `MINED_RULES_MODE='off'` (câu 14b) · `_v10648` (khi cả tối ưu lẫn luật đã tắt) — đây là việc TẮT, không phải số đo (PRJ-SELECTION-WINDOW không áp dụng) | T2 14/12 · ĐỀ XUẤT |

### 2.3 GỠ BỎ (làm sau cùng, có điều kiện — dừng trước, gỡ sau)

| cái gì | vì sao gỡ hẳn (không chỉ dừng) | điều kiện trước | ai duyệt |
|---|---|---|---|
| khối BT SWAP `scheduler.py:5059-5094` (và nhánh chỉ hạ strength nếu câu 14a) | `UPDATE` thẳng `predictions` 124 lần (24/04 → 07/09); chết từ 14/09 nhưng **tự sống lại** nếu bật cửa khẩn cấp roster; tài liệu ghi ngược ("Does NOT swap numbers") | cùng gói G3b, sau chạy khô | anh (câu 14c) |
| đăng ký 2 job MB-manual (`scheduler.py:9272-9324`, cờ `MB_MANUAL_EXPERIMENT_ENABLE=False`) | lật cờ là chạy lại | cùng G4 | trong gói G4 |
| chữ / khung nói sai trên trang (mục 1.6 + mục 3.3 bước 4–6) | gieo hy vọng giả, hoặc là số đã rút lại | cùng G4, qua ảnh | anh (câu 4) |
| ~249 script chạy một lần trên máy chủ → thư mục lưu trữ kèm INDEX (`web/backend` ~537 → ~284 tệp) | 72–78% kết quả tìm kiếm rơi vào script chạy một lần | như trên + `git mv` ở kho riêng trước | anh (câu 15) |
| tệp DB rác (`data/lottery.db` · `_stale_archive` · `v15.bak` · `memory_14d` · `lottery_ai_stale.db` · tệp 0 byte) · 3 bản DB cũ (~2,0 GB) | chiếm đĩa | chép về máy anh trước | anh (câu 15) |
| bảng chết (`gan_signal_shadow_v100` 67,3 MB · 9 bảng V101–V104 57,5 MB · 19 bảng replay ~8,2 MB) | **không gấp** — ổ còn ~23,8 GB | gỡ mọi chỗ mã còn trỏ tới + xuất `.csv.gz` kèm DDL + sha256 + VACUUM lúc yên — **để sau ≥ 3 tháng** | anh |

*(Nguồn mục 2.3: `docs/KE_HOACH_DON_DEP_20261126.md` §2, §4 · `ma_nguon/ma_nguon.md` §2–§5 · `bu/co_che_bt_swap_v105.md` §1, §6.)*

---

## 3. Danh sách thay đổi F01–F20

> **Ưu tiên:** P0 làm ngay / chặn rủi ro lớn · P1 trong 2 tuần · P2 sau, không gấp. **Công sức** là ước lượng của agent, không phải số đo.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 3.1 Bảng tổng

| mã | việc | vì sao + nguồn | làm gì cụ thể | rủi ro | gỡ về | anh phải quyết? | ưu tiên | công sức | phụ thuộc |
|---|---|---|---|---|---|---|---|---|---|
| **F02** | Trang câu hỏi một trang + Câu 1 bằng ảnh | G4 chờ Câu 1 (FU-468, hạn 03/12); anh 13:46 không xem được trang mã; bảng nhiều câu từng không ai trả lời (duyệt gộp 22/08: 0/7 — `DONG_THOI_GIAN_TOAN_BO.md` §6 ý 11) | gửi ảnh `bao_cao_cuoi/bu/cau_1_anh_khung_tra_loi.png` + `cau_1_anh_demo_muc3_den_cau1.png` (chú thích: ô "theo dõi giấy" trong ảnh là bản cũ — nay khuyến nghị KHÔNG) + mục 8 bản này dạng chữ ngắn; ghi sổ tương tác | anh trả lời muộn ⇒ G4 dời 14/12 | — | trả lời câu 1–13 | **P0** | 1 lượt | — |
| **F05** | Hướng dẫn vận hành một trang | cửa khẩn cấp roster trả lại toàn bộ model gọi token (`_v11185_roster_goi_token.py:276-291`) ⇒ gọi trả tiền lại **và** đủ điều kiện để BT SWAP sửa `predictions` (suy từ mã, chưa thử); cửa bảo trì cho gọi trước bước cách ly (`:448-458`); khoá cài đặt có mặc định ẩn (`scheduler.py:8304, 8470`: thiếu khoá tối ưu ⇒ coi là bật; thiếu `ai_predict_mn_time` ⇒ MN 04:15); hai cửa đang **tắt** (ảnh chụp 23:58) — AT F05a · F07 · F19 · §11 | một trang trong kho riêng: (1) quy trình 5 bước khi một model rơi (tra tệp cách ly trước · không nạp · không thay bằng model bóng · không bật cửa khẩn cấp · ghi sổ "model X hết tiền ngày …, không nạp theo G3a"); (2) danh sách **cấm dùng làm gỡ về**: cửa khẩn cấp roster · cửa bảo trì · đặt lại git trên máy chủ · deploy khi chưa chạy `_v11143` đồng bộ ba đường · sửa dòng lịch sử 4 bảng khoá; (3) bảng cờ / khoá nguy hiểm (giá trị hiện tại · bật/xoá thì sao · ai được đổi; **tắt bằng đặt giá trị, cấm xoá khoá**); (4) cách gỡ về từng gói | không | sửa tài liệu | không | **P0** | ½ phiên | — |
| **F07** | Hết báo động giả / xanh giả | `_v10647_system_health.py:48` MN = 5 trong khi bundle MN tạo 05:16–05:31 ⇒ log ghi **121 băng-rôn CRITICAL**, mỗi ngày một lượt 01/08 → 29/11 (đếm từ log; việc chúng rơi vào lượt 05:05 là **suy từ mã + thứ tự dòng, chưa tái hiện** — `tieu_chi.md:221-224`); `_v10834_lock_freeze.py` luôn thoát 0, không kiểm khoá có được tạo (393/393 "ok" kể cả 7 ngày MB không có khoá — `tieu_chi.md` B6); C25 đỏ 40 ngày không ai xử (`tieu_chi.md:169`) | MN 5 → 6 · `_v10834` in `KHONG_CO_KHOA <miền>` + thoát 1 khi sau lượt không có dòng khoá miền đó · C25: đọc 5 lượt gần nhất — chỉ do model bỏ trường thì hạ INFO kèm tên model, đường ghi hỏng thì sửa ghi · thử chặn RM-15 hai chiều cả ba · **không** vá "mẫu số cứng 15" của `_v10861` (mã đã theo roster từ V11210 — giám khảo 1 K02–K05) | che báo thật nếu sửa sai ⇒ thử chặn hai chiều; mốc 06:05 làm lỗi "không có bundle MN" báo muộn tối đa ~1 giờ (vẫn còn > 9 giờ tới FINAL MN) | chép lại bản `.pre_vNNNNN` | không (lỗi rõ, có bằng chứng) | P1 | ½–1 phiên | F03; deploy cùng F04 (04/12, không restart) |
| **F09** | Gói công cụ agent (cổng commit + sổ) | hook commit Claude Code thiếu `_v11015` chống cắt cụt (sinh sau vụ mất 21.583 dòng CHANGELOG 07/08) trong khi 40/40 commit gần nhất qua Claude Code, và vẫn chạy `_v11028` thi hành QD-041 đã hết hạn 21/08 (`tkf_01` B20); sổ chạy `kiem_code` cả mục SUPERSEDED (`tkf_01` B21) ⇒ dừng `_v10725` làm QD-027 TRÔI giả; cổng báo cáo toàn dải luôn đỏ vì 39 bản nợ di sản anh đã xếp (QD-075 khoản 7 — `tkf_01` B17); FU-480 | (a) một danh sách cổng dùng chung hai hook, thêm `_v11015` · (b) bỏ `_v11028`, ghi `thay_boi` (RM-19) · (c) sổ bỏ qua phép của mục `SUPERSEDED*` / `thay_boi` toàn phần, in danh sách bị bỏ qua (mục thay một phần vẫn kiểm) · (d) miễn trừ đúng 39 bản QD-075 (7) · (e) FU-480 (a): miễn trừ hẹp "RÚT LẠI — RL-" · (f) `_v11027 --chup` lại sổ mục (chụp còn ở 08/08) · mỗi cổng thử chặn hai chiều trên git thật | nới nhầm ⇒ phép thử phải có một vi phạm giả vẫn bị chặn | `git revert` từng commit nhỏ | câu 8 (một chữ ký cả gói) | P1 | ~1 phiên | (c) nên xong trước F06; chưa có câu 8 thì G4 sửa riêng phép QD-027 + OD-20260801-B |
| **F10** | Dừng tối ưu trọng số đúng cách | cổng QD-079 chặn ghi 33/33 lần; `_v10648_weekly_guard.py:92-102` tự chạy lại khi mốc > 9 ngày; thiếu khoá ⇒ mã coi là bật (`scheduler.py:8304`), job chỉ đăng ký lúc khởi động (`:8342`); `optimizer_once.log` 140,6 MB không xoay (ảnh chụp 23:57) | đặt `system.weight_optimizer_enabled = "0"` (ghi TRƯỚC/SAU, **không xoá khoá**) → có hiệu lực ở restart G4 · cùng lượt tắt nhánh tối ưu của `_v10648`, bỏ phép `weight_optimizer` (`_v10647`), phép 2 (`_v10800`) · giữ `learned_weights` (QD-081, FU-400) · trích dòng `[QD-079]` / `DONE … best_lift` rồi xoay log | không đổi số (trọng số đứng yên 11 tuần) | đặt lại "1" + chép lại 3 tệp | câu 6 | P1 | nhỏ | F06 (cùng restart) |
| **F12** | Rút lại tại chỗ gốc — một lượt (PRJ-RETRACTION-001) | (1) "lỗ 133,25 triệu (−23% vốn)" còn trong QD-013 `vi_sao`, chưa có trong `SO_RUT_LAI.json` — thật là **thước giả định**, đếm thiếu 7 lần về 2 nháy; đúng: −99,0 tr trên vòng quay 579,15 tr (`bu/v10945_133tr_trich_nhu_that.md`; `tkf_01` B16, B18, B37); (2) CHANGELOG §V11184 (`CHANGELOG.md:1543-1546`) ghi "ĐÃ NỐI … cổng thăng hạng … không đạt thì tự động gỡ về" — mã `_v10646_retrain_guard.py:99-117` chỉ chụp checkpoint (`tkf_01` B15); (3) docstring `_v10945_edge_gate.py:33-34` còn số RL-053; (4) CHANGELOG V10.4 "Does NOT swap numbers" ngược mã BT SWAP; (5) FU-466 · FU-473 | ghi chú đủ 4 phần (chỗ gốc · nguyên văn câu sai · điều đúng kèm phép đo tái lập · quyết định đã dựa vào) bằng công cụ chỉ-chèn (như `_v11217_rut_lai.py`) + mục mới trong `SO_RUT_LAI.json`; QD-013 thêm trường rút lại, không sửa chữ cũ; nói với anh một câu: "con số −133,3 triệu không phải tiền anh đã mất" | cổng cửa sổ chọn chặn ghi chú ở kho công khai (FU-480) | bỏ dòng chèn (bản cũ = bản mới bỏ dòng chèn) | không | P1 | 1 phiên, **một** lượt kiểm máy | câu 8(e) cho phần công khai |
| **F14** | Giấy tờ một lượt sau G4 | 167 mục treo · 118 quá hạn (cũ nhất hạn 06/08) · 113 mã FU thụt lề bộ đọc không thấy (76 còn nhãn mở) · FU-403 / FU-290 ghi sai trạng thái · PLAYBOOK §1 vẫn "truth 15/07" · 3 roadmap chưa vào `archive/` · QD-049 ACTIVE ngược mã V11136 (`DONG_THOI_GIAN_TOAN_BO.md` §4.1; `tkf_01` B16) | đóng FU vô nghĩa sau QD-085 bằng khối có `thay_boi` (không đóng hàng loạt mù; **không đóng** mục anh khoá: FU-195 · 400 · 183 · 397 · 456/340/338 · 345 · 392 — QD-081; FU-208 luật đứng) · sửa bộ đọc FU thấy khối thụt lề · sửa FU-403 / FU-290 · PLAYBOOK §1/§5 theo mục 1 · roadmap đã xong vào `docs/archive/` · thi hành câu 10 · bảng "KHÔNG cần anh làm" + bảng 52 giả thuyết của anh (`bu/bang_gia_thuyet_owner_ket_qua.md`) vào `docs/` làm tài liệu tra cứu | đóng nhầm mục còn sống ⇒ có danh sách trừ ra | `git revert` | câu 10 | P1 | 1 phiên | F06 |
| **F15** | Giữ riêng bản trace duy nhất 03/04 → 31/05 | bản duy nhất (11.734.186 byte, 2.880 lượt, 27 model) chỉ còn trong `artifacts/live_sync/20260531_212842/from_vps/` ở máy anh — đúng thư mục nằm trong danh sách dọn (AT R9 · `bu/trace_cu_04_05_va_token_thang_5.md`) | chép sang thư mục lưu trữ cố định ở máy anh + ghi sha256 (16 ký tự đầu `eb2292cc396ca589`) + đưa vào danh sách "cấm xoá" | không | không cần | không | P1 | 15 phút | — |
| **F16** | Cổng lợi thế QD-013: giữ chạy, nhãn theo câu 9 | cổng tự "MỞ" 7 ngày cho MB (22/10 → 23/11, z 2,05–2,31) vì đọc lại cửa sổ 90 ngày mỗi ngày mà không hiệu chỉnh nhìn nhiều lần; là cơ chế tự chấm của FU-208 (luật đứng anh ký 09/08); rẻ (1 lượt/ngày) | giữ mã; chữ RL-053 sửa ở F06 (panel) và F12 (docstring); nếu câu 9 = giữ + nhãn: panel thêm "mở do may là bình thường — không dùng để đặt tiền" (qua ảnh) + G6 một dòng/tháng; QD mới thay một phần QD-013 (cổng không còn là điều kiện đặt lại tiền; tiền cược theo G5) | không về hệ; về tiền thì giảm rủi ro | bỏ nhãn | câu 9 — ĐỔI QĐ | P2 | nhỏ | F06 (ảnh) |
| **F17** | Xoay vòng log (3D) | `web/backend/logs` 163 MB không xoay; `optimizer_once.log` +~10 MB/tuần (`KE_HOACH` §2) | logrotate (copytruncate + nén) cho log còn sống; nén log của job đã dừng; trích trước dòng bằng chứng QD-079; không đụng `v11067_khoa_db.jsonl` | mất vài dòng lúc xoay | bỏ cấu hình logrotate | câu 15 | P2 | nhỏ | F04 |
| **F20** | Hai sửa nhỏ về đọc dữ liệu | `training_history.created_at` có hai quy ước giờ (FU-479); `final_bundles.created_at` là giờ tạo **lần đầu** nên thước `_v11212.bundle()` lọc chưa đủ (FU-478 — từ 05/07 cổng freeze đã che, ảnh hưởng chủ yếu 01/07–04/07) | bổ sung bảng §55 hai quy ước (đủ các mặt đang giữ bảng §55); `bundle()` kiểm thêm `bundle_version` + log `t10_chot` | không | `git revert` | không | P2 | ½ phiên | cửa sổ bảo trì tháng 12 |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

1. **Một dòng cron 01:30 mỗi ngày** — giờ vắng job, ngoài mọi khung, trước học lại CN 02:00. Thêm bằng công cụ crontab (`_v11213_crontab_g2.py`,
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   **hai tệp là một cặp** (CLAUDE.md "Toàn vẹn dữ liệu sống").
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
4. **Giữ 3 bản mới nhất trên máy chủ** (mỗi bản ~1,1 GB chưa nén; mức nén **chưa đo** — đo ở lượt đầu rồi chỉnh). Thư mục quyền 700, tệp 600.
   Không vào git, không lên kho công khai. Nơi lưu / khoá truy cập chỉ ghi ở kho riêng.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   phải mã hoá trước khi gửi.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   việc **xoá dòng** — từng có 53% id `predictions` đã cấp mà không còn dòng, không có ghi chép vì sao (AT R3).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
8. **Thử chặn RM-15:** xoá bản mới nhất trên bản thử ⇒ `_v10647` WARN; bản đủ ⇒ OK; số dòng giảm giả ⇒ WARN.

### 3.3 F06 — Gói G4 (chi tiết)

**Chuẩn bị (02/12 → 06/12, ngoài khung cấm):**
1. Soát người đọc hai khối `FRESHNESS_CHAIN` và `WAVE1_CONTROL` (G2 `missed[2]` — chưa ai soát) trước khi bọc cờ.
2. **Một cờ** `EXPERIMENT_JOBS_ENABLED = False` trong `scheduler.py` bọc: 17 `add_job` thử nghiệm · 17 khối trong
   `_materialize_closeout_measurements` (giữ `MONEY-BOARD` `:518-531` và `DRAW-AVAIL` `:737-751`) · 3 lời gọi `:9439-9441` · `SHADOW_DAILY_COMPARISON`
   (`:1899-1930`) · 3 điểm tự gọi máy bóng · gỡ đăng ký 2 job MB-manual. Cờ này chỉ là đường gỡ về cho **phần job trong service**.
3. **Crontab** (qua công cụ): dừng 12 script nhóm B / 33 dòng; thêm `--no-lane` cho 4 dòng `_v10979` (sửa công cụ để làm được; giữ nguyên 5 trường
   lịch để QD-083 K2 xanh). **`_v10861` 20:45:** mặc định **giữ**; chỉ dừng khi chạy khô chứng minh lịch sử `/choi` đủ 3 miền × 7 ngày (kể cả MN thứ
   Bảy) mà không cần lượt 20:45 — thường đi cùng câu 3 (bảng lịch sử viết lại theo thước theo nháy, đọc số đã khoá + `lottery_results`). Khi dừng thì
   gỡ `_v10861` khỏi danh sách `GIU` của công cụ (`tkf_01` B19); tệp luôn giữ vì `_v10759:755-791` và `_v10900` C2/C6 import nó (phản biện G2
   `tktg_01_g2_out.txt:703` từng đề nghị giữ hẳn — vì vậy mới có phép chạy khô này).
4. **`/choi` theo câu 1 + câu 3 + ảnh câu 4** (nền là demo `web/frontend/_v11213_demo_choi_trung_thuc.html` v2): A = thay bộ chọn tuần
   (`_v10759_money_board.py:585-617`) bằng số official; dòng "không phải tín hiệu lợi thế — chỉ là gợi ý mức vốn"; bỏ "P&L 60 ngày" · "Ổn định 2 nửa" ·
   "Method khác" · "Method tuần này … auto theo P&L 60d" · dòng "Form realtime" (`choi.html:685-694`; chỉ gỡ dòng hiển thị, nhãn vẫn tính như cũ vì anh
   giữ nhãn); tiền thật ngoài cửa sổ chọn + đường kỳ vọng −2%; nếu câu 3 = có: cột tiền theo nháy, "1/1" thành "số ngày trúng", bỏ câu "1/1 là thước ổn
   định để quyết định" (`choi.html:833`); ô cố định "Có cách nào lời hơn không? — Không, về lâu dài" (180 cách, cách lời nhất chỉ bằng mức may nhất khi
   cả 180 cách đều đoán bừa, p = 0,179 — `CHANGELOG.md:207`; nguồn xổ 7 năm: 0/42 phép khai thác được, 16 loại trừ ở mức hoà vốn, 26 chưa đủ mẫu để
   loại hẳn — `CHANGELOG.md:273`); nền cạnh "% trúng" cược phụ (xiên 2: 7,00% / nền 6,55% · xiên 3: 1,94% / 1,14% · 3 càng: 3,98% / 3,85% — `lane_choi.md:321-323`).
5. **`/du-doan`:** câu ngắn không số "Chưa có lợi thế đo được so với chọn ngẫu nhiên."; ẩn khung admin "NÊN CHƠI / NÊN BỎ" (không gọi `loadPlayReco`
   ở `du-doan.html:1182, 1304`; **giữ hàm**). Khung này dựa hằng số backtest V10753 ("MT song-thủ là cỗ máy lời (+102M)" — `main.py:10697-10716`), mà
   V10753 nằm trong chuỗi backtest đã rữa (`CHANGELOG.md:9783`); nó còn khuyên MB đánh 1 số trong khi `/choi` đánh MB song thủ — hai chỗ gợi ý ngược nhau.
6. **`/monitoring`:** nhãn "đã dừng theo QD-085 · dữ liệu tới <ngày cuối>" cho khối máy đã dừng (ngày lấy từ `MAX(date)` của bảng); **không gỡ hàm**
   (C22); sửa chữ RL-053 tại chỗ (`monitoring.html:2063-2065`: thiệt cài sẵn **2,0%** cả ba miền, hoà vốn là kỳ vọng nháy ≥ 0,1837 / 0,2755 — theo
   `SO_RUT_LAI.json` RL-053); gỡ "Edge bền: MN" (`main.py:13376`) · "số để chơi" / "★ edge bền" (`monitoring.html:4840, 4854`) · `monitoring.html:2398` +
   docstring `_v10803:10` "bias THẬT" (RL-057/058, FU-475 b).
7. **Người canh sửa cùng lượt:** `_v10647` bỏ `shadow_scoreboard` + `postdraw_settle` · `_v10900` C5/C17/C18 về "OK kèm lý do" (giữ mã phép vì
   OD-20260803-B) · `_v10800` phép 5 và 8 · cảnh báo thiếu model (C10, trong `scheduler.py`) tách **"thiếu đã biết — đang cách ly, không nạp theo G3a"**
   (chỉ khi lỗi trong tệp cách ly là 401/402/403) khỏi **"thiếu bất ngờ"** (vẫn CRITICAL) — kẻo mỗi lần một hãng cạn tiền là báo động giả hằng ngày.
8. **Sổ (một script):** OD-20260801-B `cron_bat` chỉ còn `_v10834`, phép `cron_tat` soi cả nội dung `.sh`; QD-027 phép [4] (`_v10990:134`) ghi `thay_boi`;
   chạy thử QD-024 / QD-028; **ĐỔI QĐ** "An toàn cứng … lane test đúng 20/20" đủ sáu mặt (sửa `CLAUDE.md` rồi sinh lại `AGENTS.md`/`GEMINI.md`; các mặt
   sửa tay thì sửa tay — `tkf_01` B26).
9. **Cùng restart:** F10 nếu câu 6 = dừng.
10. **Thử:** chạy khô trên bản sao thư mục (chép `web/backend` sang thư mục tạm thì DB tự trỏ bản chép); `py_compile` + khởi động thử trên bản sao;
    thử chặn RM-15 từng guard đã sửa; quét ngược **có phân loại** (§60.3) tên 17 job / 17 khối / chữ đã gỡ.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
"Added job" (24 nếu câu 6 = dừng), 0 Traceback → `/api/health` 200 → băm 4 bảng khoá trước = sau (chỉ tăng tự nhiên).

**Vì sao thứ Hai 07:30:** luật của đợt dọn dẹp "việc nào làm đổi đầu vào của method /choi đang khoá thì chỉ áp vào thứ Hai" (`KE_HOACH_DON_DEP_20261126.md:221`);
khoá tuần được tạo 15:43 thứ Hai (36/36 lần — G2 mục `_v10834`); 07:30 nằm ngoài 05:00–06:30 và 15:00–18:45, sau `_v10648` 07:00, không có job nào ở 07:xx.
Anh trả lời câu 1 sau 06/12 ⇒ dời sang thứ Hai 14/12 (gói G3b dời 21/12); trong lúc chờ, `_v10644` gắn nhãn REVIEW mềm cho bảng nhóm A (chỉ là nhãn).

**Nhánh câu 1 = B:** giữ 5 job nuôi `/choi` MT (job mỗi 5 phút + chuỗi đêm V66 → V71) và các lane cron ghi hai phương pháp đang khoá — cận trên 7 script /
28 dòng (`tkf_01_out.txt` [A]); danh sách tối thiểu phải soát người ghi của đúng `MT_HYBRID_V1 + MT_ADAPTIVE_BUDGET_SELECTOR_V1` và
`MB_SCREEN_ADAPTIVE_V1` trước khi làm (chưa soát); bộ chọn tuần thay bằng khoá cố định. Bộ phận tự chạy ~86 thay vì ~51. **B không đi cùng G3b được**:
`MT_HYBRID_V1` cần ≥ 3 phiếu AI (`_materialize_experimental_preview_shadow.py:377-382`).

**Kiểm hôm sau (RM-16):** 3 bundle trước hạn · `/choi` khoá đúng số official · log của mọi job đã dừng không có dòng mới · `du_doan_test_bundles` không
có dòng mới · `_v10900` không lệch mới · `_v10920_decision_ledger` 0 TRÔI · thứ Hai sau `_v10800` n_fail = 0.

### 3.4 F08 — Một điểm đọc chạy thật (chi tiết)

- **(a) Script đọc sức khoẻ production** — chỉ đọc (DB `mode=ro` + `query_only`), thời gian chờ ≤ 60 giây, gọi từ `_v10920_session_start.py`, in ≤ 7 dòng:
  FINAL đúng hạn 3 miền × 7 ngày (`v10891_deadline_guard`) · số CRITICAL / WARN thật (`system_health`) · `system_alerts` mới · `_v10900` LỆCH · `_v10800`
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  Không đọc được máy chủ ⇒ in "không đọc được production" và đi tiếp, **không chặn** phiên.
- **(b) Hook đầu phiên (SessionStart) cho Claude Code** chạy lệnh trên — hiện `CLAUDE.md` §0 ghi "Hook sessionStart tự chạy" nhưng chỉ Cursor có; 40/40 commit
  gần nhất qua Claude Code. Thử chặn RM-15: mở phiên mới ⇒ thấy dòng sức khoẻ; tắt mạng ⇒ thấy "không đọc được" và phiên vẫn chạy.
- **(c) G6 thành bản tin cho anh:** thêm mục [8] "bản tin tháng" + một tệp JSON nhỏ ở **cuối** bản in (7 mục cũ giữ y hệt để tái lập); vô hiệu ba phần viết
  một lần của `_v11212_tong_ket.py` (`:46` bảng giai đoạn cứng · `:229-231` mục [2] cứng từ 25/11 · `:318` tái lập đúc kết 27/11 — `tkf_01` B27). Làm
  **sau** lượt 01/12 (lượt đầu dùng bản hiện tại), thử bằng `--den 2026-11-30` so với bản agent soạn tay ngày 02/12.
- **(d) Nếu câu 11 = có:** `_v10647` (đã chạy mỗi giờ — không thêm dòng cron) gửi tin nhắn cho đúng **3 lỗi chặn**: không có bundle official trước FINAL ·
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  không ghi log, không vào git. Thử chặn RM-15: giả lập từng lỗi trên bản thử ⇒ có tin; trạng thái sạch ⇒ không tin.

### 3.5 F11 — Gói "đổi đường ra số một lần": G3b + gỡ luật + gỡ BT SWAP (chi tiết)

**Vì sao gom:** cả ba đều đổi mã đường official ⇒ một chạy khô, một chữ ký, một restart thay vì ba.

**Vì sao chọn G3b (không vì giá — lời anh 02/09 ~11:45):** 5 LLM = 3 tài khoản trả tiền; đã hai lần "hết tiền" (13/09, 11/11); 712 ô trễ > 180 giây
(`tktg_01_g2_out.txt:31`); prompt 50–55 nghìn ký tự tự mâu thuẫn 9–10 cặp câu (`prompt/prompt.md` §0 ý 5, §6 ý 4–5); dây chuyền luật = 5 job + đào lại
hằng tuần; BT SWAP sửa thẳng bảng dự đoán. **Chất lượng:** trung bình 5 LLM so với 4 ML cùng ngày **không phân biệt được** —
+0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền (`bao_cao_cuoi/bu/bt_swap_05_out.txt:3`); cặp chênh nhất `claude-opus-4-6` vs `meta-learning` z +2,06 nhưng
trong 20 cặp Bonferroni ≈ 0,40 ⇒ không cặp nào khác nhau thật (`model/model.md:453`); ~75 họ luật, không họ nào giữ được lợi thế khi đo tiến
(`quy_luat/quy_luat.md` §0); BT SWAP 124 lần: 25 lần "cứu"
vs 23 lần "hại", p 0,885 — chưa được phép kết luận (`bu/co_che_bt_swap_v105.md` §1).

**Chuẩn bị:** vá **1 lỗi CHẶN + 8 NẶNG** của V11215 (CHANGELOG §V11215: lệnh chép bản sao có thể chép theo tệp bí mật — chi tiết chỉ ở kho riêng · phép
phụ thuộc giờ chạy · ngưỡng `incomplete_bundle` sai với mã · phép `/choi` không dựng lại chuỗi · đường gọi thẳng API · gỡ về thiếu 2 script · không trần
RAM · 2 NẶNG về người đọc); **đổi tên `data/stat_weights_config.json` ở máy local** (git bỏ qua, có ở local, không có trên máy chủ, mà
`statistical_analyzer.py:768-786` ưu tiên nó hơn trọng số đã học ⇒ phát lại ở local dùng trọng số khác production — `tkf_01` B31).

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
`created_at` dòng tái sinh về giờ gốc): phải tính cờ `MB_PROMPT_DOCTRINE_ENABLE=1` (khối luật MB **đang vào prompt MB official** — `gpt_analyzer.py:5502-5506`,
ảnh chụp 23:58 — nên phần (b) đổi số MB thật nếu còn LLM); gộp vá FU-217 (combo-super đọc `ml_probability`/`probability` mặc định 0,5 trong khi LSTM ghi
`lstm_probability` — `combo_super.py:1010-1013`, `lstm_predict.py:342`) và FU-474 (`NameError MANUAL_RULE_BONUS`) vào **cùng** lần so — hai vá này đổi
phiếu combo-super nên cần mã QD. Kết quả: bảng số khác theo miền-ngày, tách ba phần để anh ký riêng.

**Khi anh ký:** (a) 5 LLM `RETIRED` + `output_eligible False` (§59 "dừng hẳn"), nâng `ROSTER_VERSION`, vá `scheduler.py:922/977` (MB watchdog báo
"incomplete" giả nếu không vá); (b) `MINED_RULES_MODE='off'` + tắt 5 job luật + `_v10648` (khi F10 đã làm) + bỏ phép `mined_rules` (`_v10647`), phép 4
(`_v10800`); (c) gỡ khối `scheduler.py:5059-5094` — nếu (a) đã ký thì gỡ luôn nhánh chỉ hạ strength (không còn model AI nào nên cả khối vô tác dụng);
nếu (a) không ký thì chỉ gỡ nhánh đổi số, giữ nhánh hạ strength (chưa đo được giá trị; gỡ nó là đổi phiếu). Một script sửa 16 phép sổ; sửa câu chữ §59
sàn "AI ≥ 3" + "An toàn cứng 11/11 ⇒ 7/7" đủ sáu mặt; QD mới ghi `thay_the` (QD-013 · 025 · 048 · 080 — gồm "giải đấu model hằng tuần" · 081 · 084 · 085
một phần).

**Nếu anh không ký (a):** hệ cũng tự về chỉ-ML khi từng hãng cạn tiền (G3a), nhưng theo cách lộn xộn: mỗi lần cạn là một đợt báo thiếu model (đã tách
"thiếu đã biết" ở G4), prompt tự mâu thuẫn còn đó. OpenRouter còn 6,29 USD ngày 24/11, tiêu 0,05–0,14 USD/ngày ⇒ cạn khoảng **07/01 → 29/03/2027**
(suy ra, giả định mức tiêu tháng 11 — `tkf_01_out.txt` [C]); Anthropic, Google không đoán được (không có số dư trong kho).

---

## 4. Chi phí sau cùng — so với hiện tại, ghi đúng tầng

### 4.1 Bảng chi phí

| khoản | hiện tại (sau G2a) | sau G4 | sau gói G3b (nếu anh ký) | tầng · nguồn |
|---|---|---|---|---|
| lượt gọi model AI / tháng | ~454 (tháng 10) · ~362 (tháng 11) — cận dưới theo trace | như nay | **0** | REPORT_PROVEN cận dưới (`pb_lane_tien.md` L1); "0" là thiết kế V11215, **chưa chạy khô** |
| token model AI / tháng | 14,1 triệu (tháng 10) · 10,8 triệu (tháng 11) | như nay | 0 | `tien.md` E5 (`tien/out/t05_trace_token.txt`) |
| USD model | đo được **chỉ OpenRouter**: nạp 510, còn 6,29 ⇒ ≈ 503,7 USD luỹ kế tới 24/11; tháng 11 tiêu 0,05–0,14 USD/ngày · DeepSeek 19,94 USD nằm yên (ngoài roster) · Anthropic: số nạp không ghi · Google: không có hoá đơn | như nay (không nạp — G3a) | 0 | `tien.md` E12–E16 |
| tài khoản trả tiền phải giữ | 3 (Anthropic · Google · OpenRouter) | 3 | **0** | `tktg_03_out.txt` [8] |
| công máy — cron | 52 dòng · 214,2 lượt/ngày | 19 dòng · 181,2 | 18 dòng · 180,2 | REPORT_PROVEN trên ảnh chụp (`tkf_01_out.txt` [A]) |
| công máy — job trong service | 42 job · 419,6 lượt/ngày | 24 · 116,3 | 19 · 112,1 | như trên |
| bộ phận tự chạy (chỉ số tóm tắt) | 126 | 51 | 39 | như trên |
| máy chủ | 2 vCPU · RAM 3,9 GB không swap · giá thuê chỉ anh có | không đổi | không đổi | `tien.md` E23 · `tkat_02_vps_out.json` |
| công agent | 4 workflow tối 29/11 = **10,67 triệu token** ≈ cả tháng 11 của mọi model | mục tiêu: 1 phiên/tháng đọc G6 + cửa sổ bảo trì + phiên sự cố; mỗi workflow ghi tổng token | như cột trước | `tien.md` E25 · F13 — **mức giảm chưa đo** |
| thời gian của anh | trang 11 câu + 10 câu an toàn + nhiều bảng cũ chưa trả lời | một trang câu hỏi (mục 8) · sau đó ~5 phút/tháng đọc bản tin | như cột trước | — |
| tiền cược (G5 — anh quyết) | không có sổ sau 20/05 | nếu đặt: kỳ vọng −2% vòng quay (bảng 4.2) | như cột trước | `tien.md` F1 (thiệt cài sẵn 2,00% cả 3 miền) |

**Đọc bảng:** sau hai gói, tiền chạy hằng tháng chỉ còn **máy chủ** (anh biết số) và **tiền cược nếu anh đặt**. Tiền API về 0 là thiết kế, chưa chạy khô.
Phần "đầu tư quá lớn" trong quá khứ **không đo được đủ**: kho chỉ có OpenRouter ≈ 503,7 USD và DeepSeek ~20 USD nạp mới; Anthropic / Google / máy chủ /
công cụ lập trình chỉ anh có số (câu 18).

### 4.2 Tiền cược — để anh tự quyết (toán thuần dưới giả định ngẫu nhiên đã kiểm ở V11212; `tkf_01_out.txt` [C], khớp `tien.md` F6 · C16)

| cách đánh | vốn | kỳ vọng | dao động (±1 độ lệch chuẩn) | xác suất còn lời |
|---|---|---|---|---|
| không đặt | 0 | **0đ** | 0 | — |
| một ngày MN bạch thủ 3 đài × 50 điểm | 2,70 tr | −54 nghìn | ±3,58 tr | — |
| một tháng như trên | 81,0 tr | −1,62 tr | ±19,6 tr | 47% |
| 12 tháng như trên | 972 tr | −19,4 tr | ±68,0 tr | 39% |
| 36 tháng như trên | 2.916 tr | −58,3 tr | ±117,7 tr | 31% |
| đánh đủ `/choi` như 5 tháng qua (~245 tr/tháng) | ~245 tr/tháng | −4,9 tr/tháng | — | 1 tháng 44% · 12 tháng 31% · 36 tháng ~19% |

**Thước 1/1 và tiền thật:** một đài MN/MT có 18 giải ⇒ xác suất một số về ít nhất một nháy là 16,55%; nếu chỉ đếm "có về hay không" (1/1) thì kỳ vọng
−9,90% (MB 27 giải: −13,74%); nhưng nhà cái trả **theo từng nháy** ⇒ tiền thật −2,00% cả ba miền (`tkf_01_out.txt` [C]). Đó là lý do câu 3.

---

## 5. Cách biết hệ đang chạy đúng (ít phép, có ngưỡng số)

**Mỗi ngày — máy tự ghi, điểm đọc đầu phiên (F08) đọc, tin nhắn (câu 11) báo khi đỏ:**

| # | phép | xanh khi | đỏ khi | đọc ở | nền đã có |
|---|---|---|---|---|---|
| 1 | FINAL đúng hạn | 3/3 miền `DUNG_HAN` | bất kỳ miền nào `CHUA_CO` / `TRE_HAN` | `v10891_deadline_guard` 18:02 | 124 ngày qua official 372/372 đúng hạn |
| 2 | khoá `/choi` trước giờ xổ | 3/3 dòng khoá trước 15:43 / 16:56 / 17:56 | thiếu một miền (`_v10834` thoát 1 sau F07) | `money_board_daily_lock` | 7 ngày MB thiếu khoá 24–30/08 từng không ai thấy |
| 3 | cào kết quả | 3/3 miền có kết quả ≤ 1 giờ sau giờ xổ | thiếu sau +1 giờ | `system_health` `scrape_*` | — |
| 4 | sức khoẻ hệ | 0 CRITICAL thật trong ngày | ≥ 1 CRITICAL | `system_health` | sau F07: CRITICAL giả 05:05 = 0 |
| 5 | tự kiểm nhất quán | 0 LỆCH (C25 đã xử hoặc hạ INFO) | ≥ 1 LỆCH mới | `v10900_consistency_guard` 18:05 | 26 phép |
| 6 | không nhìn trước | `SO_THAT_HINDSIGHT=0 SO_BI_SUA=0` | > 0 | log `_v10660` 14:45 | 116/116 lượt sạch |
| 8 | đủ model | trước G3b: 11/11 model có dòng trong `predictions` (đếm `predictions`, **không** đếm `model_count` — số này là sau cổng BT nên MB thường 7–9) hoặc thiếu đã biết đang cách ly; sau G3b: 7/7 phiếu | thiếu bất ngờ 2 ngày liền | `system_alerts` `OFFICIAL_MODEL_MISSING` | cảnh báo có từ 28/11, nổ thật lần đầu 29/11 18:31 |

**Mỗi tuần:** CN `training_history` đủ **12/12** dòng OK (4 ML × 3 miền; 20 CN liền OK từ 19/07) · thứ Hai 08:10 `_v10800` **n_fail = 0** · bản sao
tuần ngoài máy chủ ≤ 8 ngày tuổi.

**Mỗi tháng:** log G6 có dòng `TONG_KET_V11212=XONG` của tháng **trước ngày 2** · tiền theo thước nằm trong ±2 độ lệch chuẩn quanh −2% (phần lớn các
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

**Mỗi năm:** 01/01 log kiểm nguồn in `KHONG_CO_QUY_LUAT_KHAI_THAC`.

**Sau mỗi gói (G4, G3b):** crontab đọc lại đúng số dòng (19 rồi 18 — cộng 1 nếu giữ `_v10861`) · journal đúng số "Added job" (24–25 rồi 19) · PID đổi đúng
một lần · `/api/health` 200 · băm 4 bảng khoá chỉ tăng tự nhiên · ngày hôm sau log mọi job đã dừng không có dòng mới · `_v10920_decision_ledger` 0 TRÔI.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
ngày 1–2 · "model thiếu bất ngờ" 2 ngày liền (chỉ còn liên quan nếu anh không ký G3b) · kiểm nguồn năm in `CO_DAU_HIEU`.

---

## 6. Điều KHÔNG làm (và vì sao)

1. **Không thêm model / lane / luật / thử nghiệm nhằm nâng tỉ lệ trúng** — QD-085 G1, cổng K4; kể cả kiểm phương pháp gốc 107 vị trí của anh (đó là thử
   nghiệm mới, cần mã QD; em không khuyến nghị: kỳ vọng vẫn −2%, chênh cỡ hoà vốn cần ~80.754 ngày ≈ 221 năm mới thấy — `bu/phuong_phap_goc_owner_107_vi_tri.md:132`).
2. **Không chọn / đổi / cắt model theo thành tích, không hiện bảng "model chuẩn nhất"** (QD-084 khoản 6) — không model nào phân biệt được với ngẫu nhiên.
3. **Không nạp thêm tiền API (G3a); không bật cửa khẩn cấp roster, cửa bảo trì, hay lật cờ MB-manual để "cứu" khi model rơi** — cả ba hồi sinh thứ đã chết (F05).
4. **Không vá "mẫu số cứng 15" của `_v10861`** — mã đã so với `len(canon)` theo roster từ V11210 (28/11); "vá" lại là đụng mã đang đúng (giám khảo 1 K02–K05).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   bản trace 03/04 → 31/05 đã được chép riêng.
6. **Không sửa dòng lịch sử của 4 bảng khoá** (kể cả 124 dòng BT SWAP — số gốc còn đủ trong `verdict_reason`); không bù 286 dòng HISTORY cũ, không bù 22 báo
   cáo cũ (chế dữ liệu — RM-17); sổ tương tác, sổ rút lại chỉ thêm.
7. **Không gỡ hàm `load*` của panel (C22); không thêm trang mới, máy tính ngân sách, thẻ bản tin, đèn trên trang** — giữ gọn; bảng ngân sách đã nằm ở mục 4.2,
   anh muốn đưa lên trang thì hỏi.
8. **Không deploy / sửa crontab / restart trong 05:00–06:30 và 15:00–18:45**; tránh thêm T2 00:30 (đào luật, nếu còn), CN 02:00–03:30, phút :04–:06;
   chạy khô nặng tránh 20:15–21:35.
9. **Không xoá khoá cài đặt** (mặc định ẩn: tối ưu coi là bật, MN chạy 04:15) — tắt bằng đặt giá trị; không đưa `data/*.json` từ máy local lên máy chủ.
10. **Không đổi lịch `_v10979`** (QD-083 K2 soi đúng 5 trường lịch; QD-020 là lời anh) — chỉ thêm `--no-lane`.
11. **Không "dừng" chỉ bằng chú thích crontab khi còn người gọi ẩn** (`.sh` gọi script con; `_v10979` → `_v10879`; lưới đỡ trong service).
12. **Không dựng công cụ deploy chung mới hay luật mới** ngoài đúng các câu chữ hai gói bắt buộc phải sửa (§59 · "An toàn cứng" · "lane test 20/20"); hai lần
    deploy lớn dùng đường tải lên đã có (gửi byte + kiểm sha) + `_v11143` chạy tay trước.
13. **Không chạy kiểm chéo nhiều lượt agent cho một việc** — một phản biện là đủ; mỗi workflow ghi tổng token.
14. **Không dùng cổng lợi thế, "đang lên", "edge bền", "điểm sáng" để quyết đặt tiền**; một "điểm sáng" chỉ được nêu khi lặp lại ở nơi chưa nhìn
    (PRJ-EXPERIMENT-GATE-001 khoản 4).
15. **Không dựng bộ đếm lượt xem để làm ngưỡng tắt hẳn** — thêm một bộ phận chỉ để đo; ngưỡng tắt hẳn là quyết định của anh (câu 17).
16. **Không sửa venv** (thư viện CUDA thừa trên máy không GPU) — rủi ro lớn hơn lợi.
17. **Không ghi Notion** (§57.1); không đưa điểm yếu bảo mật, địa chỉ máy chủ, khoá lên kho công khai.
18. **Không hỏi anh đơn giá API** (lời anh 02/09) — chi phí chỉ để báo, không là tiêu chí chọn.

---

## 7. Lịch 2 tuần (30/11 → 13/12/2026)

> Mỗi ngày có thay đổi = **một bản đóng** (số hiệu qua `_v11044` · bốn mặt §63 · commit · báo cáo công khai) — luật hiện hành, chỉ ít lần hơn.

| ngày | việc | ai | xong khi |
|---|---|---|---|
| **T2 30/11** | sáng: **F02** gửi anh trang câu hỏi + ảnh Câu 1 · 08:10 `_v10800` lượt đầu chạy mã V11210 → đọc log (RM-16) · **F05** hướng dẫn vận hành (chỉ tài liệu) · **F15** chép riêng trace 03/04 → 31/05 + sha · đổi tên `data/stat_weights_config.json` ở máy local (15 phút, phần chuẩn bị F11) · 15:43 khoá tuần `/choi` — không đụng · **sau 22:46: F01** | agent | 15 log không có dòng mới sau 22:49 29/11 · `_v10647` 13/13 · `_v10900` không lệch mới · sổ 0 TRÔI ⇒ FU-469 `CLOSED_PASS` |
| T3 01/12 | **F03** sửa khung giờ nếu đã có câu 7 (deploy ~10:00) · **F08** (a) script đọc sức khoẻ + (b) hook nếu đã có câu 8 · **F09** phần sổ (c) nếu đã có câu 8 · **20:30 G6 chạy lần đầu** (bản hiện tại) | agent · máy | thử chặn RM-15 hai chiều từng phần |
| T4 02/12 | đọc log G6 → gửi anh bản tin tháng 11 (ảnh + chữ) · soạn gói G4: soát `FRESHNESS_CHAIN` / `WAVE1_CONTROL`, chạy khô trên bản sao thư mục, thử chặn từng guard, script sửa sổ · chụp 4 ảnh demo gửi anh (câu 4) | agent | danh sách thử chặn toàn đạt |
| **≤ T5 03/12** | anh trả lời **nhóm A (câu 1–13)** | anh | — |
| CN 06/12 | rà lần cuối gói G4; 02:00 học lại → `training_history` 12/12 OK | agent | — |
| **T2 07/12 ~07:30** | **G4 (F06 + F10 nếu câu 6)** — một lần restart, so PID, băm 4 bảng · 15:43 khoá ngày theo cách mới · 18:02 / 18:05 đọc `_v10891` / `_v10900` | agent | journal 24–25 "Added job" · crontab 19–20 dòng · PID đổi đúng một lần · `/api/health` 200 |
| T3 08/12 | kiểm RM-16 ngày đầu sau G4 (mục 3.3 "Kiểm hôm sau") · bản đóng G4 · bắt đầu vá G3b (1 CHẶN + 8 NẶNG) | agent | log job đã dừng không có dòng mới · sổ 0 TRÔI |
| T4 09/12 – T5 10/12 | chạy khô gói **F11** trên bản sao (ngoài 05:00–06:30 · 15:00–18:45 · 20:15–21:35; trần RAM) → bảng số khác theo miền-ngày | agent | bảng đủ 3 miền × 30 ngày |
| T6 11/12 | trình anh **câu 14** (ảnh + 8 dòng lời thường) | agent → anh | — |
| T7 12/12 | **F14** giấy tờ một lượt | agent | — |
| CN 13/12 | nếu anh ký: chuẩn bị restart F11 thứ Hai 14/12 ~07:30; nếu không: bắt đầu **đóng băng mã** (F13) · một trang tổng kết 2 tuần cho anh | agent → anh | — |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
tắt ghi đè MN nếu vẫn ≈ 0 · 01/03/2027 bản tin tháng thứ ba — xem lại câu 17. Nếu anh trả lời câu 1 sau 06/12 thì G4 dời sang 14/12, F11 sang 21/12.)*

---

## 8. Câu hỏi anh phải trả lời

> Mỗi câu chọn **một**. ⭐ = em khuyến nghị. **Không trả lời = giữ nguyên như hôm nay.** Anh nhắn một câu "đồng ý nhóm A theo khuyến nghị" cũng được —
> câu nào là ĐỔI QĐ thì em ghi `thay_the` / `thay_boi` vào sổ khi anh đồng ý. Câu 14 em trình sau chạy khô; câu 15–18 lúc nào cũng được.

### 8.1 Bảng câu hỏi

| # | câu hỏi (lời thường) | ⭐ khuyến nghị | vì sao (một dòng) | không trả lời thì | chặn gì · hạn | mã cũ |
|---|---|---|---|---|---|---|
| **— nhóm A, trước thứ Năm 03/12 —** | | | | | | |
| **1** | `/choi` dùng một cách **cố định** nào? A = số official `/du-doan` (MN bạch thủ · MT/MB song thủ) · B = giữ phương pháp đang khoá, thôi đổi theo tuần | ⭐ **A** | A và B cùng kỳ vọng −2%; A dừng được 12 script cron + 17 job lane và gỡ được số "lời" ảo; B phải giữ tới 7 script + 5 job và không đi cùng G3b được | G4 dời sang 14/12; hệ giữ nguyên | F06 · 03/12 | Câu 1 · FU-468 |
| **2** | Theo dõi "trên giấy" lane `MT_HYBRID_V1` thêm 143 ngày? | ⭐ **không** | lane cần ≥ 3 phiếu AI — G3a/G3b đưa về 0, nên thứ được theo dõi không còn là cách đã "lời"; kiểm độc lập xếp `MAY_RUI` | không theo dõi | F06 · 03/12 | FU-471 |
| **3** | Tiền trên `/choi` tính **theo nháy** (đúng cách nhà cái trả), còn "1/1" chỉ giữ làm **số ngày trúng**? | ⭐ **có** — ĐỔI khoá của anh 30/07 | thước 1/1 cho kỳ vọng −9,9% (MN/MT) và −13,7% (MB), tiền thật chỉ −2,0% — tức đúng con số 10%/14% đã rút ở RL-053 | bảng lịch sử giữ "Lãi 1/1" như nay | F06 | D-A |
| **4** | Duyệt 4 **ảnh** demo: thẻ `/choi` trung thực · `/du-doan` thêm câu "chưa có lợi thế đo được" + ẩn khung NÊN CHƠI/NÊN BỎ · nhãn "đã dừng" cho khối đo · chữ cổng lợi thế đã sửa | ⭐ **duyệt** | giao diện chỉ đổi khi anh duyệt ảnh; anh 13:46 không xem được trang mã | giao diện giữ nguyên | F06 · trước G4 | Câu 11 |
| **6** | Dừng job tối ưu trọng số Chủ nhật 03:00? | ⭐ **dừng** | cổng QD-079 chặn ghi 33/33 lần; trọng số đứng yên từ 13/09; dừng không đổi số nào | job chạy tiếp | F10 | Câu 9a |
| **7** | Chốt khung cấm deploy **05:00–06:30 + 15:00–18:45** và ghi việc dời MN sang 15:00 (QD-036) là không thi hành? | ⭐ **đồng ý** — ĐỔI QĐ nhỏ | công cụ "nguồn duy nhất" đang cho deploy lúc 05:10, đúng lúc chuỗi AI MN chạy; MN chưa bao giờ dời | agent vẫn tự giữ khung này khi làm, chỉ chưa sửa công cụ | F03 | AT3 |
| **8** | Gói công cụ của agent — **một chữ ký**: hook đầu phiên cho Claude Code · thêm cổng chống cắt cụt `_v11015` · bỏ cổng hết hạn `_v11028` (QD-041) · sổ quyết định bỏ qua mục đã bị thay · miễn trừ 39 báo cáo nợ di sản (QD-075 khoản 7) · FU-480 (a) miễn trừ hẹp cho ghi chú rút lại | ⭐ **đồng ý cả gói** | bảo vệ giữ nguyên hoặc tăng, hết đèn đỏ / xanh vĩnh viễn; mỗi cổng thử chặn hai chiều trên git thật | giữ nguyên; G4 tự sửa riêng phép QD-027 | F08 · F09 · FU-480 hạn 06/12 | AT2 · AT7 · FU-480 |
| **9** | Cổng lợi thế QD-013: giữ chạy + nhãn "mở do may là bình thường — không dùng để đặt tiền" (tiền cược theo G5) · hoặc tắt | ⭐ **giữ + nhãn** — ĐỔI QĐ một phần QD-013 | cổng đã "mở" 7 ngày cho MB (22/10 → 23/11) chỉ vì đọc lại mỗi ngày không hiệu chỉnh nhìn nhiều lần | giữ chạy, chỉ sửa chữ đã rút | F16 | Câu 9f · D-B |
| **10** | Ghi sổ theo khuyến nghị: QD-049 ⇐ "luôn ra số, thiếu model thì nhãn DEGRADED" · FU-444 ký "không bù" 22 báo cáo cũ · FU-453 để nguyên rồi đóng · FU-270 đóng khi lane dừng | ⭐ **đồng ý cả gói** | mã đã ra số nhãn DEGRADED từ 29/08 (V11136); bù báo cáo hồi cứu là chế dữ liệu (RM-17); hai mục kia hết đối tượng sau QD-085 / G4 | sổ giữ hai điều ngược nhau | F14 | D-D · AT5 |
| **12** | Sau hai gói: **đóng băng mã**, chỉ sửa khi sự cố hoặc trong một cửa sổ bảo trì mỗi tháng, mỗi việc một lượt kiểm? | ⭐ **đồng ý** | công agent là khoản tốn lớn nhất còn lại (10,67 triệu token một tối) | sửa theo yêu cầu như nay | F13 | mới |
| **— nhóm B, sau chạy khô (~11/12) —** | | | | | | |
| **14** | Gói đổi đường ra số một lần — ký từng phần: a chỉ model miễn phí (G3b) · b gỡ dây chuyền luật khỏi đường ra số · c gỡ khối BT SWAP | ⭐ **đồng ý cả ba** — ĐỔI QĐ (§59 sàn AI ≥ 3 · QD-013/025/048/080/081/084/085 một phần) | AI và ML không phân biệt được (+0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền); ~75 họ luật, không họ nào giữ được lợi thế khi đo tiến; BT SWAP sửa thẳng bảng dự đoán 124 lần | giữ nguyên đội 5 AI, luật, BT SWAP | F11 · sau G4 | Câu 2 · Câu 7 · Đ2 |
| **— nhóm C, lúc nào cũng được —** | | | | | | |
| 16 | Tiền cược (G5 — việc của anh): anh còn đặt không? Nếu có: ngân sách tháng ___ và có ghi ví **trước** giờ chốt? | ⭐ nếu đặt: ngân sách cố định, ghi ví trước giờ chốt | dừng đặt là cách duy nhất kỳ vọng 0đ; một tháng MN 3 đài × 50 điểm: −1,6 tr ± 19,6 tr | bản tin ghi "tiền thật: không có sổ" | — | Câu 4 |
| 17 | Khi nào **tắt hẳn** cả hệ (thôi ra số)? | ⭐ **chưa đặt bây giờ** — xem lại ở bản tin tháng thứ ba (01/03/2027) | sau hai gói, chi phí còn lại chủ yếu là máy chủ; tắt hẳn là đổi luật "luôn ra số" nên phải là quyết định riêng | hệ chạy tiếp | F13 | TT §7.2 |
| 18 | Số chỉ anh có: giá máy chủ · tổng chi Anthropic / Google · tiền nạp 25/11 | ⭐ **cho số nếu tiện** | kho chỉ đo được OpenRouter ≈ 503,7 USD và DeepSeek ~20 USD nạp mới | bản tin ghi "chưa có số" | — | Câu 10 |

### 8.2 KHÔNG cần anh làm — vì …

| việc | vì sao |
|---|---|
| nạp tiền cho bất kỳ hãng AI nào | G3a đã duyệt ngưng nạp; hết tiền thì hệ tự cách ly và vẫn ra số (11–24/11 không có Opus vẫn ra bundle 14/14 ngày cả 3 miền) |
| làm gì với 19,94 USD DeepSeek | để yên — DeepSeek ngoài roster nên không ai gọi |
| chọn "model nào chuẩn nhất" | không model nào chuẩn hơn ngẫu nhiên; QD-084/085 khoá không thêm / cắt theo thành tích |
| thử phương pháp, luật, lane mới | kiểm nguồn 7 năm không có quy luật; máy tự kiểm lại mỗi năm |
| kiểm G2a đã dừng chưa | agent làm (F01) |
| quyết về học lại ML hằng tuần | giữ nguyên — miễn phí, ổn định |
| mở `/monitoring` hay trang đo hằng ngày | chỉ cần bản tin tháng |
| rút lại số sai, sửa sổ, sửa báo động giả, giấy tờ | agent làm (F07 · F12 · F14) |
| ghi hay sửa gì trên Notion | Notion chỉ đọc (§57.1) |

---

## 9. Khi nào mở lại nghiên cứu "nâng tỉ lệ trúng"

**Chỉ khi đủ cả năm điều kiện**, theo đúng thứ tự:

1. **Kiểm nguồn hằng năm in `CO_DAU_HIEU`** (`_v11212_kiem_nguon_xo.py`, 20:40 ngày 01/01; 90 phép đăng ký trước, α họ 0,01). Họ phép này mỗi năm có ≤ 1%
   khả năng báo nhầm; chạy 10 năm thì khả năng có ít nhất một lần báo nhầm là ~9,6% (`tkf_01_out.txt` [C]) — vì thế các bước sau là bắt buộc.
2. **Dữ liệu được kiểm sạch** (RM-13): ví dụ lỗi nhãn đài kiểu 2020–2021 là lỗi nguồn, không phải "quy luật".
3. **Dấu hiệu lặp lại trên dữ liệu SAU ngày báo**, ở chỗ chưa nhìn (PRJ-EXPERIMENT-GATE-001 khoản 4) — một lần mở do may không đủ.
4. **Dấu hiệu đủ lớn để thắng phần thiệt cài sẵn:** phải hơn ngẫu nhiên ≥ +2,04% số nháy chỉ để hoà vốn; muốn chứng minh một cách đánh chỉ vừa hoà vốn
   cần ~81.645 lượt số-đài ở MN/MT (~75 năm nếu 1 số × 3 đài/ngày — `tien.md` F5). Dấu hiệu nhỏ hơn mức này thì về tiền vẫn là lỗ.
5. **Anh cấp mã QD + đăng ký trước** trong `docs/DANG_KY_THU_NGHIEM.json` (giả thuyết · sản phẩm · nền · MDE · n cần · ngưỡng · ngày bắt đầu · ngày đọc);
   cổng `_v11208` tự tính n cần, > 120 ngày phải có `owner_duyet` (cổng K4).

Không có điều kiện nào ở trên là "một tháng lời", "cổng lợi thế mở", "model X đang lên", hay "một phương pháp mới nghe hợp lý". Thiếu một điều kiện ⇒ hệ giữ
nguyên như mục 1.

---

## 10. Bản tổng hợp đã ghép · sửa · bỏ gì (truy vết nhận xét hai giám khảo)

### 10.1 Ghép từ hai bản kia

| từ | ý | vào | ghi chú kiểm nguồn |
|---|---|---|---|
| TT F01 | gửi Câu 1 bằng ảnh + 5 dòng | F02 | ảnh có sẵn ở `bu/` |
| TT F03 | ẩn khung "NÊN CHƠI / NÊN BỎ" `/du-doan` admin, giữ hàm | F06 bước 5 | `tkf_01` B06, B07 |
| TT F04 · §4.2 | bỏ số trong cửa sổ chọn, dòng "Form realtime", thêm nền cược phụ, ô "Có cách nào lời hơn không?" | F06 bước 4 | thêm câu "26/42 chưa đủ mẫu để loại hẳn" theo giám khảo 2 (`tkf_01` B36) |
| TT F05 · D-A | một thước tiền theo nháy; "1/1" thành số ngày trúng | F06 bước 4 + câu 3 | `tkf_01` B04, B05, [C] |
| TT F06 | G6 mục [8] + JSON; vô hiệu 3 phần viết một lần | F08 (c) | `tkf_01` B27 |
| TT F08 · AT §9 #10 | sửa chữ RL-053 tại chỗ (panel + docstring) | F06 bước 6 · F12 | `tkf_01` B08, B09 |
| TT F09 | rút lại "−133,3 tr (−23% vốn)" đủ 4 phần | F12 | `tkf_01` B16, B18, B37 |
| TT F10 | gỡ nhãn nói quá trên giao diện | F06 bước 6 | **bỏ** `combo_super.py:544` — là chú thích mã, không lên trang (giám khảo 1 K40) |
| TT §7 · F14 | tiêu chí dừng / mở lại thành văn | F13 · mục 9 · câu 17 | **không** đặt ngưỡng mặc định ⭐, **không** dựng bộ đếm lượt xem (giám khảo 2) |
| TT §10.2 · F16 | bảng "KHÔNG cần anh làm" · bảng 52 giả thuyết của anh làm tra cứu | mục 8.2 · F14 | trả lời 19:23 «… anh không thể nhớ nổi nữa …» |
| TT D-D · AT AT5 | QD-049 ⇐ luôn ra số + DEGRADED | câu 10 · F14 | `tkf_01` B16 |
| AT F02 (a) | `_v11015` vào hook Claude Code | F09 (a) | `tkf_01` B20 |
| AT F03 | một khung cấm 05:00–06:30 + 15:00–18:45 | F03 | `tkf_01` B01 |
| AT F04 | `_v10834` xanh giả · C25 · `_v10647` 05:05 | F07 | phần `_v10861` bỏ (xem 10.3) |
| AT F05a · §8.3 · §11 · F19 · #25 | cảnh báo cửa khẩn cấp / cửa bảo trì · lối cấm gỡ về · bảng cờ/khoá · cấm xoá khoá | F05 | `tkf_01` B13, B32 |
| AT F07 | quy trình 5 bước khi model hết tiền · C10 tách "thiếu đã biết" | F05 · F06 bước 7 | cần ngay cả khi chưa có G3b |
| AT F09 | đổi tên `data/stat_weights_config.json` ở máy local | F11 chuẩn bị (làm sớm 30/11) | `tkf_01` B31 |
| AT F10 · #25 | tắt tối ưu bằng đặt "0", không xoá khoá | F10 | `tkf_01` B13 |
| AT F12 | rút lại câu V11184 "ĐÃ NỐI cổng thăng hạng" — dòng đúng `CHANGELOG.md:1543-1546` (AT dẫn nhầm `:1432-1435`) | F12 | `tkf_01` B15 |
| AT F13 (a) · (b) | điểm đọc đầu phiên + hook; kênh đẩy tuỳ anh | F08 · câu 11 | `tkf_01` B02, B03 |
| AT F14 (một phần) | bỏ `_v11028` · miễn trừ 39 bản nợ di sản · FU-480 (a) · sổ bỏ qua mục đã thay · `_v11027 --chup` | F09 | `tkf_01` B17, B21 |
| AT F16 · F17 · F20 · F21 | dời script chết có quyền ghi 4 bảng · giữ trace 03/04 → 31/05 · log · §55 | F18 · F15 · F17 · F20 | thêm danh sách "cấm dời" 27 tệp sổ trỏ tới (AT thiếu — giám khảo 2) |
| AT §9 #13 · #14 · #15 | FU-217 · FU-474 · cờ doctrine MB = 1 | F11 chạy khô | `tkf_01` B30, B33 |

### 10.2 Sửa trong khung TGVH theo giám khảo

*(Cột trái dùng số F của bản khung `tk_toi_gian_van_hanh.md`; số F trong ngoặc ở cột phải là số của bản final này.)*

| chỗ trong TGVH | sửa thành |
|---|---|
| F15 + F08 "Anh quyết: không" | một chữ ký (câu 8) + ghi `thay_boi` (RM-19) — vì đụng cổng gắn với quyết định của anh |
| F07 "một điểm đọc" | kèm hook đầu phiên Claude Code + thử chặn (F08 b) — trước đó "một điểm đọc" có thể không bao giờ chạy |
| F11 chỉ thêm nhãn cổng lợi thế | sửa chữ RL-053 tại chỗ (F06 · F12) + nhãn theo câu 9 (F16) — để nguyên chữ đã rút là `PRJ_RETRACTION_SILENT` |
| F14 giao diện | thêm ẩn khung "NÊN CHƠI / NÊN BỎ" `/du-doan` admin |
| F02 bước (2) dừng `_v10861` 20:45 | mặc định giữ; chỉ dừng khi chạy khô chứng minh lịch sử `/choi` không cần nó (mục 3.3 bước 3) |
| "chất lượng như nhau" | "không phân biệt được (+0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền)", có ghi nguồn (RM-04) |
| "gỡ về một lệnh" | chỉ đúng cho phần job trong service; gỡ về cả gói G4 là nhiều bước (F06) |
| F04 "121 ngày CRITICAL" | tách phần **đếm được** (121 băng-rôn trong log) với phần **suy ra** (rơi vào lượt 05:05) |
| F14 "36/39 panel" | kèm câu dè chừng `KE_HOACH:111` |
| §3 "Anh xem gì … Hết." | thêm 3 chỗ trang phải sửa (mục 1.6) |
| §11 ý 8 "cấm kênh đẩy" | thành câu hỏi cho anh (câu 11) |
| F02 chỉ có nhánh A | thêm nhánh câu 1 = B (mục 3.3) |
| F05 tắt tối ưu | thêm "cấm xoá khoá cài đặt" (F10 · F05) |
| F06 chạy khô G3b | phải tính cờ doctrine MB đang bật (F11) |

### 10.3 Bỏ (và vì sao)

| bỏ | vì sao |
|---|---|
| vá "mẫu số cứng 15" của `_v10861` (TT F11, AT F04) | mã đã so với `len(canon)` theo roster từ V11210; dòng 326 chỉ là nhãn chữ (giám khảo 1 K02–K05; giám khảo 2 K02) |
| `combo_super.py:544` trong danh sách nhãn nói quá (TT F10) | chú thích mã, không lên trang, không vào prompt |
| G4 Chủ nhật 06/12 (TT) · thứ Bảy 05/12 ~21:00 (AT) | trái luật "đổi đầu vào `/choi` chỉ vào thứ Hai"; 21:00 nằm trong dải bận 20:15–21:35 |
| ngưỡng mặc định ⭐ "tắt hẳn cả hệ" + bộ đếm lượt xem (TT §7.2) | tắt hẳn là đổi luật "luôn ra số" mà TT chưa ghi ĐỔI QĐ; bộ đếm chưa có (thêm bộ phận) |
| nhãn "không dùng để đặt tiền" chỉ qua duyệt ảnh (TT F08) | đảo nghĩa QD-013 ⇒ phải đi cùng chữ ký câu 9 |
| giao diện v3 của TT (biểu đồ + dải, máy tính ngân sách, thẻ bản tin, cờ ví) | trái hướng tinh gọn anh duyệt 12:06; giữ demo v2 + 4 sửa trung thực; bảng ngân sách ở mục 4.2; ví chỉ sửa nếu anh muốn (câu 16) |
| công cụ deploy chung mới + luật "mọi deploy qua công cụ này" (AT F02 b) | thêm công cụ + luật mới, tự mâu thuẫn với "đóng băng sáu mặt luật" (giám khảo 2); dùng đường tải lên đã có + `_v11143` |
| bảng "mốc cấu hình" + đổi C22 sang danh mục kỳ vọng (AT F22) | không cần trong 2 tuần — giữ hàm, chỉ gắn nhãn |
| nhãn "BÃI BỎ" tại chỗ cho §52F… + bỏ số trạng thái khỏi văn bản luật (AT F14 phần luật) | dời sang cửa sổ bảo trì tháng — không chạm luật sáu mặt trong 2 tuần ngoài phần hai gói bắt buộc |
| kiểm sống G2a "06:30–15:00" (TT) / "sau lượt 18:05" (AT) | chưa phủ các lượt 19:05–22:45 ⇒ kiểm sau 22:46 (F01) |
| số "293 lượt cổng commit" (AT) | nguồn ghi 291 (giám khảo 1 K54) — bản này không dùng số đó |

---

## 11. Ba lớp nguồn lệch nhau (§62) — chỉ những chỗ chạm thiết kế

| lệch | OWNER_SAID | DOC_SAID | CODE_DID | xử |
|---|---|---|---|---|
| hook đầu phiên | 31/05 ~14:00 «… Cần cơ chế theo dõi cảnh báo NGAY.» | `CLAUDE.md` §0: "Hook `sessionStart` tự chạy lệnh đầu" | Claude Code chỉ có PreToolUse; briefing đứng từ 06/09 (`tkf_01` B02, B03) | F08 (b) |
| khung deploy | 06/08 ~15:5x (QD-036) «ok em vậy theo em 15h đi em , tiến hành các đề xuất em em đi , anh thấy hợp lý đo kỹ càng càng tốt» | `_v10997`: "khung chỉ đúng khi MN đã dời" | MN vẫn 05:15 (ảnh chụp 23:57); `_v10997` cho deploy 05:10 | F03 · câu 7 |
| thước tiền `/choi` | 30/07 ~00:29 «… cái 1/1 ổn định lâu dài là cái đang quan tâm nhất» | RL-053: lô trả theo nháy, thiệt 2% | `_v10877` tính 1/1 bỏ nháy; `choi.html:833` "1/1 là thước ổn định để quyết định" | câu 3 |
| `_v10861` giữ hay dừng | — | CHANGELOG §V11216 nhóm C "giữ" · `_v11213_crontab_g2.py` `GIU` | phán quyết cuối G2 `STOP_AFTER_G4`; phản biện G2 đề nghị giữ | F06 bước 3 (chạy khô quyết) |
| mẫu số `_v10861` | — | `tieu_chi.md` B11 · TT F11 · AT F04: "mẫu số cứng 15" | `len(canon)` theo roster từ V11210 | bỏ vá (mục 10.3) |
| lane đã cho nghỉ | 01/08 (OD-20260801-B, sổ không ghi giờ) «Còn luồng thì anh thấy cũng bắt đầu rối rồi đó, mất kiểm soát rồi đó. Nào là lane test, nào là choi, nào là nghiem thu, nào là offical v.v... cần xem xử lý luôn đi» | sổ: `_v10679`, `_v10680` nghỉ — phép `cron_tat` xanh | cả hai vẫn chạy trong `_mb_advanced_lane_daily.sh:16-17` | F06 dừng `.sh` + phép soi nội dung `.sh` |
| BT SWAP | — | CHANGELOG V10.4 "Does NOT swap numbers" | 124 lần đổi số trong `predictions` 24/04 → 07/09 | F11 (c) · F12 |
| ra số khi thiếu model | — (sổ không có nguyên văn đủ cho câu này) | QD-049 ACTIVE "bundle chưa đủ thì không trả số" | V11136: còn ≥ 1 model thì ra số nhãn DEGRADED | câu 10 |
| học lại an toàn | — | `CHANGELOG.md:1543-1546` "ĐÃ NỐI … cổng thăng hạng … tự động gỡ về" | `_v10646_retrain_guard.py:99-117` chỉ chụp checkpoint | F12 |
| giá có phải tiêu chí | 02/09 ~11:45 «giá Token ko quan trọng …» | QD-085 G3b "chỉ model miễn phí" | chưa đổi gì (G3b chưa chạy) | F11 lấy lý do độ bền; anh ký thì ghi `thay_the` |

---

## 12. Chưa kiểm được — vì …

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
2. **G2a "dừng hẳn"** — chờ F01 (sau 22:46 ngày 30/11).
3. **Người đọc `FRESHNESS_CHAIN`, `WAVE1_CONTROL`** — chưa ai soát (G2 `missed[2]`); phải soát trước khi bọc cờ ở F06.
4. **Danh sách tối thiểu cho nhánh câu 1 = B** — chưa soát người ghi đúng hai phương pháp; số 86 là cận trên.
5. **Lịch sử `/choi` có cần lượt `_v10861` 20:45 không** — mới suy từ mã; F06 bước 3 quyết bằng chạy khô.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
7. **Mức tăng DB/ngày sau G4; CPU/RAM từng job** — chưa đo.
8. **Mã giao diện trên máy chủ** (`choi.html`, `du-doan.html`, `monitoring.html`) — mới đọc bản local (RM-13); `scheduler.py` / `main.py` đã được G2 so sha
   với máy chủ, các tệp HTML thì chưa.
9. **C25 hỏng thật hay model bỏ trường** — chưa đọc 5 lượt gần nhất (F07 làm).
10. **Có `kiem_code` nào trong sổ đếm cứng số phép của `_v10647` / `_v10900`** — chưa quét; F07 / F10 / F06 bỏ-thêm phép `_v10647` (13 → 10) phải chạy sổ trên
    bản thử trước.
11. **USD Anthropic / Google, giá máy chủ** — chỉ anh có (câu 18).
12. **Chi phí final ở tầng thật** — G3b chưa chạy khô; "0 lượt gọi" là thiết kế.
13. **Kênh tin nhắn** — chưa thiết kế chi tiết; chỉ làm khi câu 11 = có.
14. **Model ML nạp lại checkpoint có cần restart không** — phải kiểm trước khi viết phần "trả model về checkpoint tuần trước" trong F05.

---

## 13. Tái lập (RM-11)

```text
thư mục: <đường dẫn máy dev>
python -I -B tkf_01_kiem_final.py > tkf_01_out.txt     # chỉ đọc tệp local, không mạng, không DB — [A] đếm bộ phận theo mốc của bản final ·
                                                         # [B] 38 phép kiểm sự thật (38/38 PASS) · [C] toán thuần · thoát 0, dòng cuối TKF_01=XONG
```

sha256 (16 ký tự đầu): `tkf_01_kiem_final.py` 3b9a724b34e67e90 · `tkf_01_out.txt` 36f3970a1e6c7c52.
Dùng lại (không làm lại): `tktg_03_dem_ket_cuc.py` → `tktg_03_out.txt` (f4f3100c725bace5 — đếm gốc của bản khung) · `gk1_kiem_chung.py` →
`gk1_kiem_chung_out.txt` (54/54 PASS, 63dd8c0be4b7d384) · `..\giam_khao_2\gk2_02_kiem_bang_chung.py` → `gk2_02_out.txt` (23 phép) · `tktt_01_tinh_phu.py` →
`tktt_01_out.txt` · ảnh chụp chỉ-đọc máy chủ `tkat_02_vps_out.json` (23:57) và `tkat_03_vps_co_env.txt` (23:58) của bước thiết kế an toàn.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
