# Tóm tắt cho anh — tổng kết toàn bộ hệ thống dự đoán (18/01 → 29/11/2026)

> Bản đầy đủ: `TONG_KET_TOAN_BO_HE_THONG_20261130.md` (cùng thư mục). **Độ tin của các số:** phần lớn số được **đo lại trên dữ liệu thật** (đọc chỉ-đọc
> DB máy chủ, có script làm lại được — `REPORT_PROVEN`); một phần chỉ **chép lại từ tài liệu** (CHANGELOG, báo cáo cũ, số Notion — `DOC_SAID`, phần lớn
> không làm lại được); sổ ví tiền thật là số anh tự ghi. G2a = **đã cài lên máy chủ** 22:49 ngày 29/11, đọc lại thấy khớp từng byte (`DEPLOYED`), **chờ
> kiểm khi chạy tối 30/11**; mọi thứ khác = **đề xuất**.

## Từ cần biết

- **Nền** = tỉ lệ trúng nếu chọn số ngẫu nhiên · **z** = độ lệch so với ngẫu nhiên, |z| dưới 2 coi như may rủi.
- **Thước** = tiền giả định nếu luôn đánh 50 điểm/số/đài — **không phải tiền anh đã đặt**.
- **Cửa sổ chọn** = những ngày đã dùng để chọn ra một cách; số đẹp trong đó **không phải bằng chứng** · **đo tiến** = đo trên ngày chưa nhìn.
- **"Chưa được phép kết luận"** = mẫu quá nhỏ để nói có hay không.
- **Lane** = luồng thử chạy song song với số chính thức `/du-doan` · **FINAL** = giờ mọi số phải xong (MN 15:45 · MT 16:58 · MB 17:58).
- **BT SWAP** = nhánh mã từng tự đổi số #1 của model khi nhiều model trùng số (124 lần, 24/04 → 07/09).
- **G2a / G4** = hai bước dừng máy thử nghiệm (G2a đã cài 29/11 · G4 đề xuất 07/12) · **G3b** = chỉ dùng model miễn phí · **G6** = bản tin tháng + kiểm
  nguồn năm · **chạy khô** = chạy thử trên bản sao, không đụng hệ thật.

## Đã thử bao nhiêu — mỗi điều anh hỏi một số (mọi số là cận dưới, không cộng dọc)

| anh hỏi | số | kết quả |
|---|---|---|
| phương pháp chọn số | ≈ 386 cách | 0 cách hơn ngẫu nhiên đo được |
| prompt | ≥ 63 lần đổi | 10 phép đo có đối chứng, 0 đạt về trúng |
| cơ chế (cổng · bộ canh · mốc giờ) | 81 (hợp với 67 cơ chế học = 147 khác nhau, đã trừ 1 chỗ trùng) | 0 cổng làm số trúng hơn; 19/97 cơ chế đã chặn hoặc tự chữa lỗi thật |
| quy luật soi cầu | 75 họ (104 tính cả phần bổ sung) | 0 họ giữ được lợi thế khi đo tiến |
| model | 63 tên | không phát hiện model nào hơn ngẫu nhiên |
| học tập / retrain | 67 cơ chế | không cơ chế nào có bằng chứng làm trúng hơn |
| tiêu chí | ≥ 15 (7 ngưỡng anh đã ký + 8 lần đổi thước chấm) | 4 tiêu chí học tập anh từng khoá chưa bao giờ thành máy |
| lane test | 85 lane × miền | 0 lane có lợi thế đo được |
| test, thử nghiệm | 135 phép đo có tên | đạt về trúng/tiền: 0 (kiểm thử mã thì có ≥ 51 tệp thử) |
| kế hoạch, lịch | 384 | 82 đúng hẹn (21%) · 132 bỏ (34%) |
| yêu cầu sửa code | ≥ 194 lần sửa có ghi sổ | giữ được: hàng rào giờ, vá lỗi câm 08/08, học lại ổn từ 19/07 · phải tắt: ≥ 20 lần đổi số chính thức |
| việc anh giao / agent hẹn | 329 | 296 (≈ 90%) chưa xong |
| từng giai đoạn | 10 giai đoạn | không khúc thời gian nào của số chính thức khác nền có ý nghĩa; 25 lần đổi hướng, 7 lần chốt "dừng" không giữ |
| Notion | ≥ 76 trang đã đọc (≈ 292 trang biết tên) | lạc hậu từ 10/09; 16 quyết định chỉ có trên Notion |
| luận điểm, lời anh | 783 câu đã trích | trong tranh luận có phán, anh đúng 91/135 lần (sau soát 97/146) |

## Trả lời thẳng

1. **Model nào chuẩn nhất?** Không phát hiện model nào chuẩn hơn chọn ngẫu nhiên. Trong 19 model đủ ngày để so, đứng đầu `claude-opus-4-6` 37,1% so với
   nền 34,1% (z +1,41) — so 19 model thì đẹp cỡ đó chỉ do may với xác suất 0,716. Model trả tiền không phân biệt được với model miễn phí (+0,86 ± 1,47 điểm).
2. **Cách chọn số nào tốt nhất?** Không có cách nào hơn ngẫu nhiên đo được. Đã thử ≈ 386 cách; 280 chuỗi sạch cả đời (cách đứng đầu p 0,47–0,49) và 180
   chuỗi trong cửa sổ chuẩn 01/07 → 28/11 (5 chuỗi lời đậm — đúng bằng số đoán bừa tự ra) cùng nói: may rủi. Số chính thức trúng 33,9% so với nền 34,0%.
3. **Prompt có giúp không?** Chưa đo được lần nào prompt làm trúng hơn: ≥ 63 lần đổi, 10 phép đo có đối chứng, 0 đạt — và các phép đều thiếu sức từ lúc
   dựng. Prompt chỉ đổi được hành vi model (bớt chụm vào một số).
4. **Luật soi cầu?** 0/75 họ luật giữ được lợi thế khi đo trên ngày chưa nhìn. Kiểm 7 năm kết quả xổ: không có quy luật nào khai thác được.
5. **Học lại / retrain?** Chưa đo được học lại làm trúng hơn (bản đóng băng 02/08 so với bản học lại: z +0,52 — không phát hiện khác biệt, chưa được phép
   kết luận); vẫn nên giữ học lại để model không bị đứng.
6. **Lane test và /choi?** 85 lane × miền, 0 lane có lợi thế đo được. `/choi` +24,35 tr theo thước, z +0,64 — may rủi. Câu 1 còn chờ anh.
7. **Tiền?** Tiền anh đặt **có sổ chỉ 14 ngày** (07–20/05): lãi +14,9 tr — chưa được phép kết luận; 21/05 → 01/08 anh vẫn chơi nhưng **không có sổ**, nên lỗ
   thật của anh không đo được. Mọi số khác là thước: bạch thủ −123,0 tr · lô −94,1 tr · `/choi` +24,35 tr (từ 04/07). Theo tháng: bạch thủ dương 2/8 tháng ·
   lô 4/8 · `/choi` 3/5 — dấu đổi theo tháng là may rủi. Số "lỗ 133,3 tr" báo anh ngày 01/08 là **đếm sai** — đúng −98,95 tr theo thước (quyết định dừng tiền
   thật vẫn đúng). Chi phí đo được: OpenRouter ≈ 503,71 USD; Anthropic, OpenAI, Google không có hoá đơn trong kho. Lô tự giữ 2% mỗi đồng đặt.
8. **Vì sao đo lâu mà không ra gì?** Không có gì để tìm (kết quả xổ ngẫu nhiên) và đo không đủ sức (thử nghiệm 14–60 ngày cho câu hỏi cần ~590–775 ngày
   mỗi miền). Thêm: 65 số đã phải rút lại vì công bố trước khi kiểm — 8 là số đẹp trong cửa sổ chọn, 7 nêu trước khi kiểm, còn lại sai nền/thước, nói quá,
   không tái lập được hoặc đọc sai nguồn.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   (chỉ là số đếm thô — lượt chạy lịch máy thật chỉ giảm ~16%, việc trong dịch vụ giảm ~3,6 lần).
10. **Anh cần quyết gì?** 13 câu nhóm A trước thứ Năm 03/12 — nhắn "đồng ý nhóm A theo khuyến nghị" là đủ, **nhưng câu 1, 3, 7, 9, 10 là đổi quyết định
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
    ~10 phút · mấy việc bảo mật chỉ anh làm được (câu 13). Câu nào chưa trả lời thì hệ giữ nguyên.
11. **Các ngày sau khi anh nạp tiền (25 → 29/11)?** 15 ngày-miền, theo thước: bạch thủ −3,5 tr (trúng 5/15, ngẫu nhiên 5,2) · lô 2 số −26,5 tr · `/choi`
    +8,9 tr — chưa được phép kết luận. Tiền nạp mua được **số lượng** (Opus về hàng chính 3 miền, Sonnet thêm ở MN), **không mua được độ trúng**. Riêng 29/11:
    số chính thức trượt cả bạch thủ lẫn song thủ ở 3 miền.
12. **Notion có gì anh không nhớ?** Notion là sổ chính tháng 1–5, rồi lạc hậu từ 10/09 (không biết QD-075 → QD-085). 16 quyết định anh khoá 24–27/08
    (D-13 … D-29) chỉ có trên Notion; 4 tiêu chí học tập anh từng khoá chưa bao giờ thành máy (sửa chính sách trước khi học lại · học lại xong mới chạy
    miền sau · gieo hạt ngẫu nhiên trước khi so · AUC lệch > 0,02 là nhiễu). Đừng tra trạng thái hiện tại trên Notion.
13. **Tranh luận, yêu cầu, kế hoạch đi tới đâu?** Trong tranh luận có phán, anh đúng 91/135 lần (sau soát 97/146), chủ yếu về cách làm việc; anh bắt đúng lỗi
    đo 43/57 lần. 384 kế hoạch chỉ 82 đúng hẹn; 329 việc bỏ dở còn 296 chưa xong. Điểm hỏng nằm ở **quy trình của agent**, không ở chỗ anh yêu cầu nhiều.
14. **Phương pháp gốc 107 vị trí MB của anh?** Chưa từng được kiểm đúng đặc tả, nên không thể nói nó sai. Kiểm bây giờ là thử nghiệm mới, cần mã QD của anh
    — em khuyến nghị không, vì kỳ vọng vẫn −2%.

## Hệ final

- Mỗi ngày một đường: 05:00 ra số → chốt → khoá `/choi` 2 phút trước FINAL (MN 15:45 · MT 16:58 · MB 17:58) → cào kết quả → chấm.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Bản tin tháng tự động (20:30 ngày 1, lần đầu 01/12) + kiểm nguồn xổ mỗi năm (20:40 ngày 01/01) — đã cài 29/11.
- Dừng máy thử nghiệm: G2a **đã cài lệnh dừng** 15 script / 23 dòng lịch máy (29/11 22:49 — đã cài, đọc lại khớp từng byte; chỉ ghi "đã dừng hẳn" sau khi
  kiểm khi chạy tối 30/11); G4 dừng phần còn lại thứ Hai 07/12 (chờ Câu 1).
- Trang nói thật: `/du-doan` thêm câu "chưa có lợi thế đo được"; `/choi` tính tiền theo nháy, bỏ số "lời" trong cửa sổ chọn — chỉ đổi qua ảnh anh duyệt.
- Nếu anh ký (14/12): chỉ model miễn phí + gỡ luật + gỡ BT SWAP ⇒ không còn tài khoản API phải nạp — **đây là đổi quyết định cũ** (sàn "pool AI ≥ 3",
  QD-084 "không thêm / cắt model", QD-013, QD-018 …; xem câu 14).
- Sau đó đóng băng mã, một cửa sổ bảo trì mỗi tháng; không thử nghiệm mới (QD-085).

## 5 quyết định quan trọng nhất

1. **Câu 1** — `/choi` dùng một cách cố định: **A** = số chính thức `/du-doan` (MN bạch thủ · MT/MB song thủ) hay **B** = giữ phương pháp đang khoá, thôi đổi
   theo tuần? ⭐ **A**. Trên 388 ngày-miền: A −90,4 tr, `/choi` +24,4 tr — chênh +114,75 tr nhưng z +1,65, chưa đủ để nói không phải may; gần hết phần chênh từ
   MT, gắn với lane `MT_HYBRID_V1` mà 7 tuần chưa ai nhìn ra z −0,01. Em khuyên A **vì gọn, không vì lời** — A và B cùng kỳ vọng −2%. *(Đổi quyết định: A kéo
   theo G4 bỏ luật "lane test 20/20".)*
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
3. **Câu 8** — em xin sửa công cụ tự kiểm của chính em cho hết đèn đỏ / xanh giả (bước tự đọc sức khoẻ hệ khi mở phiên, cổng chặn tệp bị cắt cụt, cho phép
   gắn ghi chú rút lại vào báo cáo cũ — FU-480): ⭐ **đồng ý** — số dự đoán không đổi, không tốn tiền.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
5. **Câu 14** — (sau chạy khô ~11/12) chỉ model miễn phí + gỡ luật + gỡ BT SWAP: ⭐ **đồng ý cả ba** — vì độ bền, không vì giá. **Đổi quyết định:** sàn §59
   "pool AI ≥ 3", câu "an toàn cứng 11/11", QD-084 khoản 6, QD-013, QD-018 và một phần QD-025/048/080/081/085.

*Đủ 18 câu ở Phần IV (a) bản đầy đủ, cộng 9 câu phụ (nhóm D, không gấp, không chặn việc nào). Bộ câu này đánh số lại: "Câu 2, Câu 3" anh trả lời lúc 12:39
ngày 29/11 là của bộ trước (đã đưa vào thiết kế), không phải câu 2, 3 mới. Tiền cược (câu 16) là việc của anh — chỉ dừng đặt mới có kỳ vọng 0đ.*

## Việc tiếp theo có ngày

| ngày | việc |
|---|---|
| 30/11 sáng | gửi anh trang câu hỏi + ảnh Câu 1 · chép riêng bản trace duy nhất 03/04 → 31/05 · chép 13 phụ lục + tệp bù + thiết kế khỏi vùng tạm sang kho |
| 30/11 sau 22:46 | kiểm khi chạy G2a (FU-469) rồi mới ghi "đã dừng hẳn" |
| 01/12 20:30 · 02/12 | bản tin tháng (G6) chạy lần đầu · gửi anh bản tin tháng 11 |
| ≤ 03/12 | **anh trả lời nhóm A (câu 1–13)** |
| 06/12 | hạn FU-480 (5 ghi chú rút lại ở kho công khai) |
| 07/12 ~07:30 | G4 — một lần khởi động lại |
| 11/12 · 14/12 ~07:30 | trình anh câu 14 · gói G3b nếu anh ký |
