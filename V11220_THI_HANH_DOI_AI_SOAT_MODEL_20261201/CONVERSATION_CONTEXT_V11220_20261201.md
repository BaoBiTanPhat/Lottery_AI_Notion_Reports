# CONVERSATION CONTEXT — V11220 · Owner yêu cầu thi hành sớm · gói đổi đội AI đã cài · soát kỹ model không token, combo-super, miền/thứ/đài · 01/12 18:42 → ~20:10 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 18:42:34 | *"Vấn đề anh cần em xem thật kỹ  và tiến hành xử lý luôn nếu đã quyết , kéo dài làm gì cho mất thời gian và mệt mỏi. ⏎ -3 model Ai anh cần em xem lại : claude-opus-4-6, gemini-2.5-flash, gpt-oss-120b, tại sao quyết định các model này mà không phải là các model cao hơn gpt sao không dùng  gpt 5 mini v.v... opus , gemini thì sao? có cần anh add key hãng vào không em? ⏎ - các model notoken câc phương pháp thuật toán học máy , nạp tích lũy số liệu diễn ra thế nào?  ⏎ - model combo-super cũng cần xem lại cơ chế thuật toán thật kỹ chọn số như thế nào , tổ hợp đã chạy kết hợp giữa các model no token và model AI  đã đúng chưa ? chứ model AI đang chạy các model này mà tổ hợp lại kết hợp với các model khác thì không ổn nha em ⏎ - Cơ chế thuật toán độc lập riêng lẻ miền thứ đài cũng cần xem kỹ nha em. ⏎ - hôm nay hết chu kỳ quay rồi em xem thử và tổng kết xử lý tiếp . kế hoạch tinh gọn cần triển khai sớm đi em. dài ngày quá mệt mỏi rồi"* | YÊU_CẦU + HỎI + ĐỔI_ƯU_TIÊN |

Cách đọc: «tiến hành xử lý luôn nếu đã quyết» + «kế hoạch tinh gọn cần triển khai sớm» = YÊU CẦU đổi mốc (ghi QD-088). «tổ hợp lại kết hợp với các model
khác thì không ổn» = điều owner yêu cầu cho combo-super (khớp QD-087: pool AI combo-super = đúng 3). Các câu còn lại là HỎI — agent trả lời bằng số đo,
không phải quyết định.

## 2. Thứ tự thật

1. 18:45 — hết khung cấm 15:00–18:45. Đọc lại QD-086 · QD-087 · thiết kế hệ final §2–§3. So mã máy chủ với kho: lõi khớp (chỉ khác ký tự xuống dòng),
   9 tệp lane thử khác.
2. ~18:55 — mở ba nhánh soát CHỈ ĐỌC chạy song song: model không token · combo-super · miền/thứ/đài. Cùng lúc agent chính: kết quả 01/12 · so trúng bạch
   thủ ~50 model AI (kể cả bản lớn hơn từng chạy song song) · khoá và danh sách model gọi được của ba hãng · tài liệu API Claude (tham số nhiệt độ).
3. ~19:00 — sửa ở máy dev: đội AI 3 model (roster) · phép tự kiểm R11 · danh mục AI combo-super 3 · nhánh khoá OpenRouter · tắt cổng phiếu miền Bắc · mốc
   05:05 → 06:05 · bộ kiểm 10 phiếu. Thử: tự kiểm 35/35 + thử chặn hai chiều · bộ kiểm 9/9 · thử chặn 05:05 trên DB thật (chỉ đọc).
4. ~19:05 — chạy thử trên BẢN SAO ở máy chủ (mã cũ vs mã mới, cùng DB chép, không gọi model): 21 miền-ngày 0 đổi số; xoá bản sao.
5. ~19:05–19:15 — ba nhánh soát báo về; agent chính tự kiểm lại ba điểm nặng nhất trong mã (rò đáp án LSTM · cầu luật combo ghi cứng · Knowledge Base 26/04).
   Đo độ trễ ba model AI (gpt-oss-120b chậm nhất 710 s so với hạn cứng combo 300 s).
6. 19:09 — ghi sổ tương tác (nguyên văn khớp bản chép phiên). 19:20–19:23 — 4 ảnh demo G4.
7. 19:30:11 — cài gói đổi đội AI (một restart). Sau đó: sổ quyết định (QD-088) · sáu mặt luật · bốn mặt version · sổ theo dõi · commit · bài này.

## 3. Điều quan trọng nhất cho người đọc sau

- **Đã chạy thật trên máy chủ:** đội AI mỗi miền đúng claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b; 10 phiếu/miền; cổng phiếu miền Bắc tắt;
  combo-super gọi được gpt-oss-120b. Lượt thật đầu tiên: 02/12 05:15 (miền Nam).
- **Chưa làm, chờ owner:** G4 (4 ảnh) · Câu C (giữ / đổi model AI — khuyến nghị giữ) · Câu D (gói "sửa cho đúng": combo-super chỉ gộp câu trả lời chính
  thức · gỡ Knowledge Base cũ + luật viết cứng khỏi lời nhắc AI · sửa LSTM / đặc trưng meta-xgb-rf / nhãn smart-ensemble — đổi số chính thức, không làm
  trúng hơn).
- **Đừng trích như lợi thế:** không model AI nào (kể cả bản lớn hơn) trúng hơn mức ngẫu nhiên; tiền đánh số chính thức 01/07 → 30/11 nằm trong dao động
  may rủi quanh −2%.

## 4. Cổng báo cáo

| cổng | kết quả |
|---|---|
| chạy thử trên bản sao (mã cũ vs mã mới, 21 miền-ngày, không gọi model) | 0 miền-ngày đổi số chính thức · `CHAY_KHO_V11220=DAT` |
| tự kiểm đội AI | 35/35 · thử chặn: thêm model lạ vào miền Nam ⇒ 2 phép hỏng, khôi phục ⇒ 35/35 |
| bộ kiểm 10 phiếu (FU-465a) trên máy chủ | 10/10 — kể cả phát lại lịch sử theo đội đúng ngày (14/09 → 01/12 đội 4 model, từ 02/12 đội 3) |
| báo động 05:05 — thử chặn hai chiều trên dữ liệu thật (chỉ đọc) | 05:05 chưa có số ⇒ OK · 06:05 chưa có ⇒ CRITICAL · có số ⇒ OK |
| cài | `CAI_DOI_AI_V11220=XONG` — chi tiết mục 5 |
| sổ quyết định (chạy phép máy trên máy chủ) | lượt 19:37: 1 TRÔI — QD-081 khoản 6a «giữ glm-5.1» chưa ghi bị QD-087 thay (sót từ V11219) ⇒ ghi quan hệ thay thế hai chiều + đảo phép 6a (thử chặn hai chiều) ⇒ lượt 19:49 (sau khi đồng bộ bản chụp dữ liệu): **0 TRÔI** |
| sáu mặt luật | đồng bộ — 4 mặt sửa tay + 2 mặt sinh lại, mỗi tệp đổi đúng 2 dòng |
| cổng rút lại · cổng cửa sổ chọn — 6 tệp bằng chứng + 2 tệp bài | rút lại SẠCH · cửa sổ chọn: lần đầu bắt 3 chỗ (bảng so model AI 2 · soát model không token 1) — đều là số không chọn cửa sổ hoặc độ dài dữ liệu đầu vào ⇒ thêm ghi chú loại số, không sửa cổng ⇒ SẠCH |
| đối chiếu câu trích bằng máy | 6 câu «» · 6 khớp cùng một tệp nguồn · 0 rải rác · 0 không thấy |
| quét lộ (địa chỉ máy chủ · đường dẫn máy · lệnh đăng nhập · khoá · vận hành / an toàn máy chủ) | 0 chỗ trên 2 tệp bài + 6 tệp bằng chứng (bằng chứng đi qua bộ lọc công khai; che thêm 1 dòng tên tệp trạng thái nội bộ) |
| cổng báo cáo ② V11220 · ① toàn dải | chạy sau khi đẩy — kết quả ghi ở CONVERSATION_CONTEXT |

## 5. Vấp ở đâu

- Phép R11 của bộ tự kiểm đội AI hỏng sẵn trên máy chủ (30/32) do giả định trạng thái cách ly — sửa thành giả lập.
- Bản nháp công cụ cài đếm job sai khung và dùng mốc giờ journalctl không đọc được — bắt được khi rà trước giờ cài.
- Ước giờ sai: tưởng đã 19:35 khi mới 19:07 — kiểm lại giờ máy trước khi chọn khung cài.

## 6. Điều CỐ Ý không làm

- Không sửa các lỗi model không token / combo-super / lời nhắc AI dù đã rõ — mọi sửa đổi số chính thức, cần owner (Câu D).
- Không đổi model AI sang bản lớn hơn — không có số đo nào ủng hộ; đổi bản Claude mới còn phải sửa mã gọi.
- Không cài G4 — giao diện chỉ đổi sau khi owner duyệt ảnh (QD-086 C4).
- Không ghi Notion (chỉ đọc). Không đưa chi tiết vận hành / an toàn máy chủ lên kho công khai.

## 7. Câu phải nhớ

Model lớn hơn không đoán xổ số giỏi hơn — số đo 45 ngày cùng ngày nói vậy; thứ đáng tiền là hệ chạy đều và làm đúng điều nó nói.

## 8. Cổng báo cáo sau khi đẩy (`a06c1b7`)

| cổng | kết quả |
|---|---|
| `_v10921_report_gate.py` ② V11220 | **ĐẠT** — đủ 9 phần, đã commit, evidence 10 tệp |
| `_v10921_report_gate.py` ① toàn dải (chạy TRƯỚC ②) | thoát 1: 39/296 bản thiếu hoặc chưa đủ — đúng 39 nợ CŨ như lượt V11218/V11219 (22 bản thiếu hẳn = danh sách FU-444, owner đã ký «không bù» qua QD-086 C10; miễn trừ ở cổng nằm trong gói công cụ C8, chưa làm); V11220 ĐẠT |

## 9. Bản tin tháng G6 — lượt đầu 01/12 20:30 (đọc 20:36)

Chạy đúng giờ, `TONG_KET_V11212=XONG`; tái lập bảng đúc kết 27/11: KHỚP cả ba miền. Khoảng 01/07 → 01/12 (154 ngày), thước 50 điểm/số/đài, tính theo nháy (PRJ-SELECTION-WINDOW-001: một khoảng cố định từ đầu tháng 7 tới hôm nay, KHÔNG phải cửa sổ chọn — không có tuyên bố lợi thế nào):

| cách đánh (3 miền) | vòng quay | thật | kỳ vọng ngẫu nhiên | ±1 độ lệch | z |
|---|---|---|---|---|---|
| bạch thủ /du-doan | 980 tr | −73,6 tr | −19,6 tr | 68,3 tr | −0,79 |
| lô 2 số /du-doan | 1.960 tr | −132,5 tr | −39,2 tr | 96,0 tr | −0,97 |
| số khoá /choi, luôn đánh đủ | 1.236 tr | +8,4 tr | −24,7 tr | 76,4 tr | +0,43 |

Tháng 11: bạch thủ −14,4 · lô 2 số −38,6 · /choi −29,0 triệu. Cả ba cách đều trong dao động may rủi quanh mức thiệt 2%. Số bạch thủ miền Nam và song thủ miền Trung / miền Bắc khớp phép tính độc lập của agent (01/07 → 30/11 cộng ngày 01/12).
