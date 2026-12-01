# V11219 — Owner chốt bộ câu tổng kết (QD-086 · QD-087) · G2a chạy sống đạt · combo-super không gọi được model qua OpenRouter · "tổ hợp top-3 +117,8 triệu" là may của một giai đoạn

> **Phiên bản:** V11219 (kho riêng `49f55e7` · V11219b `8d5d036`) · **Ngày:** 30/11/2026 09:00 → 01/12/2026 ~14:30 ICT · **governance_seq:** 533 ·
> **Tầng (RM-12):** số đo `REPORT_PROVEN` (đọc DB production chỉ đọc, có script) · lỗi mã `CODE_READ` (đọc mã máy chủ, md5 khớp kho) · G2a `RUNTIME_PROVEN` ·
> quyết định owner đã vào sổ, **chưa thi hành** (gói thứ Hai 07/12) · runtime **không đổi**. **Bằng chứng:** `evidence/` (bản lọc) · biểu đồ
> `evidence/th10_tien_cong_don.png`.

## 1. Tóm tắt

- **Owner đã chốt** bộ câu của tổng kết V11218: `/choi` dùng số chính thức cố định (Câu 1 = A) · 9 câu phụ theo khuyến nghị · không nhắn tin điện thoại ·
  hai việc vận hành / an toàn máy chủ (chi tiết chỉ ở kho riêng) · đội AI chỉ 3 model — **claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b** — phối
  hợp với 7 model không gọi token · tắt cổng loại phiếu ở miền Bắc. Ghi sổ thành **QD-086** và **QD-087**; QD-049 bị thay (sổ nay khớp máy: thiếu
  model vẫn ra số, gắn nhãn DEGRADED).
- **G2a (dừng 15 script / 23 dòng lịch ngày 29/11) chạy sống đạt 4/4** — FU-469 đóng.
- **Soát model không gọi token:** 7 phiếu có số đủ 91/91 ngày ở cả 3 miền, học lại 13/13 tuần OK. Lỗi thật nặng nhất: **combo-super không gọi được hai
  model qua OpenRouter** (gpt-oss-120b, glm-5.1) — ở miền Trung 40/78 ngày combo-super chỉ chạy bằng ML. Thêm 5 lỗi / cảnh báo nhẹ hơn (FU-484…488).
- **Câu owner hỏi — gộp thành tổ hợp có mạnh hơn không:** 64 biến thể, 633 ngày-miền: **KHÔNG ĐẠT** (biến thể đẹp nhất p hiệu chỉnh 0,268; xếp hạng bừa cũng đẹp như vậy).
- **Câu owner hỏi — vì sao không dùng tổ hợp đang lời +117,8 triệu:** chạy lại như thật vẫn +80,5 triệu (số chính thức cùng khoảng −96,0) — nhưng nửa sau giai đoạn gần như cách gộp
  nào cũng lời (25/32), và trên 2 tháng tổ hợp **chưa từng thấy** (02/03 → 03/05) chỉ +22,0 triệu, hạng 12/32, ngang số chính thức. Tầng: **CHƯA ĐƯỢC
  PHÉP KẾT LUẬN** có lợi thế; khuyến nghị không đặt tiền thật theo nó. Owner đang chọn: giữ khuyến nghị hay theo dõi trên giấy.

## 2. Owner yêu cầu gì (nguyên văn)

Giờ là **giờ máy lúc gửi** (bản chép phiên Claude Code). ⟨…⟩ = owner dán lại chữ của agent, không phải lời owner.

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 30/11 09:00:50 | *"vẫn chưa hiểu chưa rõ ràng lắm em anh cần quyết nhưng vấn đề gì"* | HỎI | ĐÃ_LÀM — 09:02 viết lại bằng lời thường: 5 việc chính + 8 việc phụ, cách trả lời một dòng |
| 01/12 10:02:06 | *"1/ 1A nha em ⏎ 2/ 5C nha em ⏎ 3/ không cần thiết ⏎ 4/ chưa cần thiết có gì bí mật lắm đâu mà lo lắng em ⏎ 5/ anh chỉ cần 3 model ai xuất sắc để phối hợp với model no token thôi là đủ . GPT, Claude  và gemini  . Chú ý các model no token cần kiểm tra lại còn thiếu sót , lỗi , hỏng gì không nha em ⏎ 8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết ⏎ ⟨…đoạn dán lại…⟩ ⏎ ==> các điều này cần hiểu rõ nó có mang được lợi ích gì cho anh không? nó có cải thiện được không? nếu kết hợp thành 1 tổ hợp mạnh hơn thì sao? em đã tư duy tính toán thử chưa? ⏎ ==> việc sau thời gian chạy cả final và test . thì đánh giá mạnh yếu , kết hợp tổ hợp thì sao em?  em cần tính toán cân nhắc kỹ lưỡng nha em"* | XÁC_NHẬN + YÊU_CẦU + HỎI | ĐÃ_LÀM — QD-086 · trả lời lợi ích từng mục đổi QĐ (10:07) · soát no-token (10:29) · phép tính tổ hợp (10:44) |
| 01/12 13:23:59 | *"ok em đồng ý với các khuyến  nghi nhưng có 1 điều là sao top 3 mặc dù tỉ lệ tăng nhẹ nhưng đã có thấy tiền dương +117,8 triệu thay vi lỗ , nó đang dương mà em xem không tìm hiểu kỹ để có 1 quyết định + tiền thật sự đúng đắn chắc chắn hơn ah"* | XÁC_NHẬN + HỎI | ĐÃ_LÀM — QD-087 · đo thêm 4 việc + biểu đồ · CHỜ_OWNER chọn "giữ" hay "theo dõi giấy" |

Đoạn owner dán lại (10:02:06) là chữ của agent 30/11 09:02: *"Đồng ý các câu dưới đây tức là anh ký đổi điều anh từng chốt: … Câu 1 bỏ luật "lane test
20/20" anh chốt ngày 10/05 … Câu 3 đổi điều anh nói ngày 30/07 … Câu 7, 9, 10 chỉnh vài quyết định cũ cho khớp thực tế."* Không có lời owner nào khác
trong phiên tới lúc viết bài.

## 3. Đào bới / phát hiện

**3.1 Kiểm sống G2a (FU-469)** — 01/12 10:0x và 13:2x, chỉ đọc: (1) 15 log của job đã dừng không có dòng mới sau mốc ghi cuối 29/11; lịch chạy còn 52 dòng,
đúng bản cài 29/11; tiến trình web không đổi; health 200 · (2) bộ tự kiểm mỗi giờ chạy 13 phép, không còn hai phép đọc bảng đã dừng; mọi lượt xanh trừ
05:05 (báo đỏ giả có từ trước — FU-487) · (3) bộ tự kiểm 18:05 ngày 30/11 chỉ lệch C25 — đã lệch từ lượt 29/11 18:05, trước G2a · (4) sổ quyết định 0 TRÔI.

**3.2 Soát model không gọi token** (agent con, chỉ đọc, 10:07–10:30; agent chính tự đọc lại mã máy chủ để xác nhận lỗi 1) — bản đủ `evidence/soat_no_token_20261201.md`:

| # | phát hiện | bằng chứng | việc |
|---|---|---|---|
| tốt | 7 phiếu không gọi token + combo-no-token có số 91/91 ngày × 3 miền (01/09 → 30/11); không rỗng / sai khuôn / trùng; học lại 13/13 Chủ nhật; tự chấm bạch thủ 3.345 dòng khớp hệ, lệch 0 | `REPORT_PROVEN` | — |
| 1 | **combo-super không gọi được model qua OpenRouter**: hàm lấy khoá `ensemble_voting._get_api_key` chỉ có anthropic / openai / google / deepseek ⇒ combo-super ghi lỗi thiếu khoá rồi bỏ qua model, không báo động. gpt-oss-120b 108/108 · glm-5.1 53/53 lần hỏng từ 01/09; combo-super chỉ chạy ML: MN 12 · **MT 40** · MB 18 / 78 ngày ⇒ sàn §59 «pool AI ≥ 3» thủng trên thực tế ở MT/MB | `ensemble_voting.py:87-110` · `combo_super.py:1131-1138` | FU-483 · gói 07/12 |
| 2 | cổng loại phiếu theo bạch thủ 30 ngày ở miền Bắc: xgboost chỉ được tính 6/31 ngày (9,7% vs nền 23,9%, z −1,85 — may rủi) | `main.py:9757-9763` | FU-484 · owner duyệt tắt |
| 3 | smart-ensemble: nhánh "model trội" so nhãn `'meta'`/`'lstm'` với tên thật của cặp model ⇒ 96 lượt đủ điều kiện: đúng 27 · bỏ qua 50 · **ngược 19** | `scheduler.py:2959-2970` | FU-485 |
| 4 | LSTM MN/MT gần như đứng yên (MN số #1 giữ "17" suốt 22 → 30/11) — chỉ ghi nhận, không sửa theo chất lượng | dữ liệu `predictions` | FU-486 |
| 5 | báo đỏ giả 05:05 mỗi sáng: bộ tự kiểm đặt giờ xong số MN = 5 trong khi số MN tạo 05:16–05:17 | `_v10647_system_health.py:48` | FU-487 · gói 07/12 |
| 6 | cấu hình chết `mt_rerun_post_mn_boost 1.15` — nhánh không còn chạy từ V10766 | `main.py:10524` · `scheduler.py:6130` | FU-488 |

Agent con lỡ tạo một tệp tạm trên máy chủ (bản chép nhật ký hệ thống) và xoá sau ~1 phút — đã báo owner 10:29; không gì khác bị đụng tới.

**3.3 Gộp thành tổ hợp có mạnh hơn không (câu owner 10:02:06)** — bản đủ `evidence/to_hop_64_bien_the_20261201.md` · bảng 64 dòng `evidence/th06_bang_gon.txt`. Rổ mỗi miền 52–62
cách (số chính thức, từng model, lane thử, `/choi`); mỗi thứ Hai xếp hạng theo 14/30/60/90 ngày trước đó, lấy 1/3/5/10 cách đứng đầu bỏ phiếu cho tuần
sau; chỉ chấm tuần SAU cửa sổ xếp hạng (PRJ-SELECTION-WINDOW-001). 633 ngày-miền 04/05 → 30/11:

| | trúng bạch thủ / nền | tiền (thước 50 điểm/số/đài) | z tiền |
|---|---|---|---|
| số chính thức | 33,1% / 34,0% (z −0,49) | −135,6 tr | −1,36 |
| biến thể đẹp nhất trong 64 (BT · 30 ngày · top-3 · xếp theo vượt nền) | 38,1% / 34,0% (z +2,22) | +117,8 tr | +1,81 |

Phán quyết **KHÔNG ĐẠT**: p hiệu chỉnh cho 64 biến thể 0,268 (hoán vị ngày 0,298) · xếp hạng bừa trong cùng rổ cũng ra "biến thể đẹp nhất" z trung vị
+2,25 (p 0,563) · top-3 tuần này còn top-3 tuần sau 13% = bốc thăm · Spearman tuần → tuần +0,029 · đổi thứ tự phá hoà vô hại, z biến thể đẹp nhất chạy
+1,03 → +2,65. Kiểm chéo viết độc lập khớp 18/18 ô.

**3.4 Vì sao không dùng tổ hợp đang lời +117,8 triệu (câu owner 13:23:59)** — bốn phép đo mới (chỉ đọc, cùng dữ liệu, cùng thước): `evidence/th09_out.txt` · `th09b_out.txt` ·
`th09c_out.txt` · `th09d_out.txt` · biểu đồ `th10_tien_cong_don.png`.

| phép đo | kết quả | đọc thế nào |
|---|---|---|
| **chạy lại như thật**: từ 01/06, mỗi thứ Hai chọn biến thể đang dẫn đầu chỉ bằng các tuần đã xong | **+80,5 tr** (kỳ vọng ngẫu nhiên −23,3 ± 74,4 · z +1,39); số chính thức cùng khoảng −96,0 tr; 8 cách chạy như thật cho bạch thủ: +7,0 → +119,7 tr | không hoàn toàn do "nhìn rồi mới chọn" — điểm này phải nói thẳng |
| **cả rổ trong từng nửa** | 04/05 → 16/08: 9/32 biến thể bạch thủ lời thật (trung vị −21,4 tr) · 17/08 → 30/11: **25/32 lời** (trung vị +11,9 tr); tương quan thứ hạng tiền giữa hai nửa ρ −0,11 | nửa sau gần như cách gộp nào cũng lời — rổ gặp vận đỏ, chủ yếu nhóm lane miền Trung |
| **ngoài mẫu thật**: chấm đúng luật top-3 trên 02/03 → 03/05 (159 ngày-miền, không dùng để chọn nó) | **+22,0 tr** (kỳ vọng −6,7 ± 39,9 · z +0,72) · hạng **12/32** · 25% lần chọn số ngẫu nhiên làm được bằng · số chính thức +16,6 tr | ra khỏi giai đoạn đã chọn nó thì nó bình thường |
| **giải phẫu +117,8 tr** | MN +59,9 · MT +102,7 · **MB −44,8 tr** (ngoài mẫu MB cũng −31,5) · tháng 6 +50,2 · tháng 10 +66,2 · tháng 11 −24,2 · bỏ 10/633 ngày-miền lời đậm nhất còn +10,2 tr; bỏ 20 còn −66,2 tr | tiền dồn vào một miền, hai tháng, vài chục ngày |
| **dải chọn số ngẫu nhiên** (20.000 lần, cùng ngày, cùng kết quả xổ) | 90% nằm trong −156,6 … +108,0 tr; +117,8 vượt dải ở mức 4,4% — nhưng đó là mức cho MỘT cách định trước; cách đẹp nhất trong 64 thì vượt là bình thường | — |
| **nguyên liệu của tổ hợp** | khoảng nửa số ngày top-3 có lane thử (MN 106 · MT 115 · MB 108 / 211 ngày) + model đã ngừng từ 14/09 (deepseek-reasoner · gemini-2.5-pro · gpt-5.4 · gpt-5-mini) | không chơi lại được nguyên trạng sau khi G4 dừng lane |

Theo dõi trên giấy để biết chắc (đăng ký trước, đúng một tổ hợp): ≈ 10 tháng nếu lợi thế thật cỡ +4 điểm như đã thấy; 3–13 năm nếu chỉ +1…+2 điểm.

## 4. Hướng xử lý và vì sao chọn

- **Ghi sổ ngay, thi hành sau, mọi thay đổi runtime gom vào MỘT lượt thứ Hai 07/12 (~07:30, ngoài khung cấm 05:00–06:30 + 15:00–18:45), chạy thử trên
  bản sao trước:** G4 (dừng lane + `/choi` số chính thức) · đổi đội AI 3 model (10 phiếu/miền) · sửa khoá OpenRouter của combo-super · tắt cổng loại phiếu
  miền Bắc · tắt báo đỏ giả 05:05. Một lần restart thay vì năm.
- **Sửa khoá OpenRouter phải đi CÙNG lượt đổi đội AI:** sau khi rút sonnet và glm-5.1, pool AI combo-super còn đúng 3 — chỉ đủ 3 khi gpt-oss-120b gọi được.
- **Chọn 3 model theo ĐỘ BỀN, không theo thành tích** (không model nào hơn ngẫu nhiên): gemini-2.5-flash 272/273 dòng có số, chưa từng hết tiền ·
  claude-opus-4-6 0 lỗi khi tài khoản còn tiền · gpt-oss-120b là model GPT duy nhất chạy được không phải nạp thêm (gpt-5.4 đang cách ly vì tài khoản
  hết tiền; nạp lại trái G3a).
- **Cổng loại phiếu: chỉ tắt ở miền Bắc** — đúng phạm vi owner duyệt; miền Nam 31 ngày qua không loại phiếu không gọi token nào, miền Trung loại 2 ngày.
- **Không đặt tiền thật theo "tổ hợp top-3"** — khuyến nghị, owner quyết (G5). Không tự mở theo dõi trên giấy: từ 29/11 mọi thử nghiệm mới phải có mã QD
  (cổng K4), và nó cần giữ bộ máy lane mà owner vừa duyệt tắt.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| ghi quyết định 10:02:06 | 18 câu chờ (FU-481) | **QD-086** C1…C14 `ACTIVE`; QD-049 `SUPERSEDED_BY_QD086`; quan hệ thay một phần ở 9 mục cũ | V11219 | `_v11034` SẠCH · `_v10920` 0 TRÔI, QD-086 khớp 1/1 |
| ghi quyết định 13:23:59 | Câu A · Câu B chờ | **QD-087** `ACTIVE` (chưa thi hành) | V11219 | `_v11034` SẠCH (89 mục) |
| sổ theo dõi | — | mới FU-483…FU-488 · đóng FU-469 (`CLOSED_PASS`) · FU-471 · FU-453 · FU-444 · cập nhật FU-481 · 468 · 475 · 480 · 270 · 233 · 477 + hai việc vận hành (kho riêng) | V11219 | bộ đọc FU: 0 nhãn mồ côi |
| sổ tương tác owner | dòng 10:02:06 "ĐANG_LÀM" | +2 dòng (13:23:59 · dòng cập nhật của agent) — chỉ thêm | V11219 | phần cũ giữ nguyên byte |
| bốn mặt version | seq 532 | seq 533 · `last_version` V11219 | V11219 | `_v11062 --kiem` ĐẠT |
| bằng chứng | thư mục nháp | kho riêng `docs/phien_20261201/` (89 tệp; 2 tệp dump lớn không đưa vào git, có sha256) | V11219 | — |
| bộ sinh điều hướng kho công khai `_v11083_sinh_dieu_huong.py` | tệp NEXT_ACTION.md công khai chép thẳng tiêu đề mọi mục theo dõi — kể cả 2 mục vận hành / an toàn máy chủ | lọc bằng đúng bộ lọc của bản công khai; chỉ in SỐ mục bị ẩn | V11219b | sinh lại: 0 dòng chỉ-kho-riêng · trước sửa có 2 dòng |
| runtime · lịch chạy · roster · số dự đoán | — | **không đổi** | — | — |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| sổ quyết định × mã `_v10920_decision_ledger.py` | 0 TRÔI · QD-086 khớp 1/1 · QD-087 "không kiểm máy" (chưa thi hành) · 2 phép QD-046 / QD-056 "không kết luận được" vì DB máy dev cũ 49,5 giờ (RM-01, có từ trước) |
| quyết định × quyết định `_v11034` | SẠCH |
| bốn mặt `_v11062 --kiem` | ĐẠT |
| cấp số `_v11044` | KHỚP (V11219 · QD-086/087 · FU-483…488) |
| tự kiểm tái lập số sáng nay (th09 [0]) | tái lập đúng +117,8 / −26,8 / −135,6 tr rồi mới chạy tiếp |
| bảng màu biểu đồ (bộ kiểm màu) | đạt; màu cam dưới 3:1 ⇒ có nhãn chữ trực tiếp |
| cổng rút lại `_v11085` · cổng cửa sổ chọn `_v11088` · đối chiếu MÁY câu trích · quét lộ | chạy sau khi viết — kết quả ở `CONVERSATION_CONTEXT` mục 4 |
| cổng báo cáo `_v10921` ① toàn dải · ② V11219 | chạy sau khi đẩy — kết quả ở `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- **Câu trả lời đầu (10:44) chưa đủ cho owner:** em kết luận "KHÔNG ĐẠT" bằng phép "may nhất trong 64" nhưng chưa chạy lại như thật và chưa kiểm ngoài mẫu.
  Owner hỏi lại đúng chỗ đó (13:23:59). Kết quả bổ sung có một điểm nghiêng về phía tổ hợp (chạy như thật vẫn +80,5 tr) — ghi thẳng, không giấu.
- **Biểu đồ:** máy dev không có thư viện vẽ ⇒ chạy trong môi trường dùng một lần (không cài vào Python của máy); sửa ba lượt cho hết chữ đè.
- **Mã đọc trùng:** bản nháp đặt FU-481 mã `QD0612` (đã là của FU-480) ⇒ đổi `QD0612-1` trước khi ghi.
- **Nhận định của agent con cần sửa:** "đặt `MIN_BT_FOR_VOTING = 0` là tắt được cổng" — sai cho miền Bắc vì cấu hình riêng từng miền thắng; ghi đúng cách
  tắt vào FU-484 / QD-087.
- **Lộ tiêu đề hai mục vận hành / an toàn máy chủ trên kho công khai:** tệp máy sinh NEXT_ACTION.md chép tiêu đề mục theo dõi mà không lọc — bản đã đẩy từ ~27/11 có tiêu đề hai mục đó (không có khoá hay bí mật nào, nhưng nói rõ hiện trạng). Phát hiện khi kiểm trước khi đẩy bài này ⇒ sửa bộ sinh (V11219b); lịch sử git công khai vẫn còn bản cũ.
- **Sổ quyết định:** hai phép "không kết luận được" do DB máy dev cũ — không đồng bộ lại vì mọi phép đo của phiên chạy thẳng trên DB máy chủ.

## 8. Gỡ về

Không áp dụng cho runtime — bản này không deploy, không đổi lịch chạy / roster / `/du-doan` / `/choi` / prompt. Bộ sinh điều hướng: hoàn lại `8d5d036`. Sổ: hoàn lại commit kho riêng `49f55e7`
(QD-049 về `ACTIVE`, bỏ QD-086 / QD-087 và các khối sổ theo dõi) — bản trước có sẵn `*.pre_v11219` ở kho riêng.

## 9. Theo dõi tiếp

| việc | ai chặn | hạn |
|---|---|---|
| owner chọn "giữ" (khuyến nghị) hay "theo dõi giấy" tổ hợp top-3 (FU-481) | **owner** | 06/12 |
| gói thứ Hai: G4 + đổi đội AI 3 model + sửa khoá OpenRouter (FU-483) + tắt cổng miền Bắc (FU-484) + tắt báo đỏ giả 05:05 (FU-487) — chạy thử trên bản sao trước | agent (cần owner duyệt 4 ảnh demo trước phần giao diện) | 07/12 |
| 4 ảnh demo giao diện (Câu 4) | agent gửi · owner duyệt | trước 07/12 |
| một việc vận hành máy chủ owner đã chọn (chi tiết chỉ ở kho riêng) | agent | 04/12 |
| FU-480 (gắn 5 ghi chú rút lại — owner đã duyệt cách a) + FU-482 (17 đề xuất rút lại mới) | agent | 06/12 |
| FU-477 — bản tin tháng (chạy 20:30 hôm nay) có người đọc; gộp vào gói công cụ agent | agent | 07/12 |
| FU-485 · FU-486 · FU-488 — cửa sổ bảo trì tháng (QD-086 C12) | agent (FU-485 đổi số ⇒ owner duyệt) | LX |
| 14b gỡ dây chuyền luật · 14c gỡ BT SWAP · câu 15–27 | owner — không trả lời thì giữ nguyên | — |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 30/11 09:00:50 hỏi lại cần quyết gì · 01/12 10:02:06 chốt bộ câu + đòi kiểm model no-token + hỏi tổ hợp · 13:23:59 đồng ý khuyến nghị (Câu A, Câu B) + hỏi vì sao không dùng tổ hợp +117,8 tr | kho riêng `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-086 / QD-087 (nguyên văn, giờ máy) |
| `CODE_DID` | combo-super thiếu khoá OpenRouter · cổng loại phiếu ba miền (MN 15 · MT 14 · MB 12) · nhánh "model trội" so nhầm nhãn · báo đỏ 05:05 · mã ra số DEGRADED (V11136) đang chạy · runtime phiên này không đổi | `ensemble_voting.py:87-110` · `combo_super.py:1131-1138` · `main.py:9757-9763` · `scheduler.py:2959-2970` · `_v10647_system_health.py:48` (md5 mã máy chủ khớp kho) |
| `DOC_SAID` | đầu `combo_super.py` «4 ML + 4 AI = 8 models … GPT-5-mini … o4-mini» · registry «4ML + 7AI hybrid ensemble» · registry smart-ensemble «Smart Meta+LSTM» · QD-084 khoản 7 xếp combo-super vào nhóm không gọi token · QD-049 (phương án A — chưa đủ model thì API trả `bundle=None`, không in số) | `combo_super.py:1-16` · `model_registry.py:822/890` · sổ quyết định |

**Lệch:** `DOC_SAID` ≠ `CODE_DID` — combo-super thật là pool ML 4 + AI 5 và tự gọi AI (~250 lượt thành công từ 01/09); smart-ensemble thật chọn 2 ML bạch thủ
cao nhất, Meta+LSTM chỉ 69/273 miền-ngày ⇒ FU-483 / FU-485 sửa chữ. QD-049 ≠ mã ⇒ đã sửa sổ (QD-086 C10, owner duyệt). `OWNER_SAID` ≠ `CODE_DID`: đội AI
3 model + cổng miền Bắc tắt — **chưa thi hành** (gói 07/12, QD-087).

**TanPhatAI cần làm:** ghi nhận QD-086 (owner trả lời bộ câu tổng kết 01/12 10:02:06 — Câu 1 = A, QD-049 bị thay) và QD-087 (13:23:59 — đội AI đúng
claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b, tắt cổng loại phiếu miền Bắc); **code CHƯA đi trước tài liệu** ở bản này (chỉ ghi sổ — thi hành ở gói
thứ Hai 07/12); theo dõi FU-483 (combo-super không gọi được model qua OpenRouter — sàn §59 đang thủng ở MT/MB), FU-481 (owner chọn "giữ" / "theo dõi
giấy" tổ hợp top-3), FU-475 (gói 07/12); mọi chỗ nói "tổ hợp top-3 lời +117,8 triệu" phải đọc kèm mục 3.4 (ngoài mẫu chỉ +22,0 triệu, hạng 12/32 —
CHƯA ĐƯỢC PHÉP KẾT LUẬN).
