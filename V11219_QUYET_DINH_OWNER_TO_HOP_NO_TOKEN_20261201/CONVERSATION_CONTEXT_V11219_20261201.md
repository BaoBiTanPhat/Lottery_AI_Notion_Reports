# CONVERSATION CONTEXT — V11219 · Owner chốt bộ câu tổng kết · G2a chạy sống · soát model không gọi token · tổ hợp top-3 · 30/11 09:00 → 01/12 ~14:30 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 30/11 09:00:50 | *"vẫn chưa hiểu chưa rõ ràng lắm em anh cần quyết nhưng vấn đề gì"* | HỎI |
| 01/12 10:02:06 | *"1/ 1A nha em ⏎ 2/ 5C nha em ⏎ 3/ không cần thiết ⏎ 4/ chưa cần thiết có gì bí mật lắm đâu mà lo lắng em ⏎ 5/ anh chỉ cần 3 model ai xuất sắc để phối hợp với model no token thôi là đủ . GPT, Claude  và gemini  . Chú ý các model no token cần kiểm tra lại còn thiếu sót , lỗi , hỏng gì không nha em ⏎ 8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết ⏎ ⟨…đoạn dán lại…⟩ ⏎ ==> các điều này cần hiểu rõ nó có mang được lợi ích gì cho anh không? nó có cải thiện được không? nếu kết hợp thành 1 tổ hợp mạnh hơn thì sao? em đã tư duy tính toán thử chưa? ⏎ ==> việc sau thời gian chạy cả final và test . thì đánh giá mạnh yếu , kết hợp tổ hợp thì sao em?  em cần tính toán cân nhắc kỹ lưỡng nha em"* | XÁC_NHẬN + YÊU_CẦU + HỎI |
| 01/12 13:23:59 | *"ok em đồng ý với các khuyến  nghi nhưng có 1 điều là sao top 3 mặc dù tỉ lệ tăng nhẹ nhưng đã có thấy tiền dương +117,8 triệu thay vi lỗ , nó đang dương mà em xem không tìm hiểu kỹ để có 1 quyết định + tiền thật sự đúng đắn chắc chắn hơn ah"* (kèm ảnh chụp bảng kết quả tổ hợp của agent) | XÁC_NHẬN + HỎI |

Cách đọc "1/ … 5/" (theo tin agent 30/11 09:02): 1 = Câu 1 (`/choi`) · 2 = Câu 5 (một việc vận hành máy chủ — chi tiết chỉ ở kho riêng) · 3 = Câu 11 (tin nhắn
điện thoại) · 4 = Câu 13 (an toàn máy chủ) · 5 = Câu 14 (đội model). "8 việc phụ" = 8 gạch đầu dòng phủ Câu 2 · 3 · 4 · 6 · 7 · 8 · 9+10 · 12. "các khuyến
nghi" lúc 13:23:59 = Câu A + Câu B trong tin agent 10:44 + kế hoạch gói thứ Hai 07/12.

## 2. Thứ tự thật

1. 30/11 09:02 — trả lời câu hỏi 09:00:50 bằng lời thường (5 việc chính + 8 việc phụ, không mã, không thuật ngữ).
2. 01/12 10:02:06 — owner chốt. 10:04 ghi sổ tương tác; mở song song hai agent con chỉ đọc: soát model không gọi token + đội LLM · tính tổ hợp 64 biến thể.
   10:05 kiểm sống G2a. 10:07 trả lời "các mục đổi QĐ có lợi gì" (không mục nào làm trúng hơn; lợi ích là hệ gọn, tiền hiện đúng, sổ khớp máy).
3. 10:28 agent soát xong ⇒ agent chính tự đọc mã máy chủ xác nhận lỗi khoá OpenRouter ⇒ 10:29 báo owner (kèm việc agent con lỡ tạo một tệp tạm trên
   máy chủ rồi xoá sau ~1 phút).
4. 10:43 tính tổ hợp xong ⇒ đối chiếu các số chính với tệp kết quả ⇒ 10:44 báo owner: KHÔNG ĐẠT; hỏi Câu A (đúng 3 model) và Câu B (tắt cổng miền Bắc).
5. 13:13 → 13:41 — ghi QD-086 vào sổ quyết định (QD-049 bị thay) · kiểm sống G2a lần 2 (bộ tự kiểm mỗi giờ) · bộ kiểm sổ chạy trên máy chủ: 0 TRÔI.
6. 13:23:59 — owner đồng ý khuyến nghị và hỏi về +117,8 triệu ⇒ ghi QD-087 · dựng 4 phép đo mới (chạy như thật · nửa đầu/nửa sau · giải phẫu · ngoài mẫu)
   + biểu đồ ⇒ gửi owner biểu đồ và câu trả lời.
7. ~14:00 → 14:30 — sổ theo dõi (FU-483…488 mới, 13 mục cập nhật) · bốn mặt version (seq 533) · commit kho riêng `49f55e7` · bài này.

## 3. Điều quan trọng nhất cho người đọc sau

- **Quyết định đã vào sổ nhưng CHƯA thi hành:** `/choi` số chính thức cố định · đội AI 3 model · tắt cổng loại phiếu miền Bắc — tất cả ở gói thứ Hai 07/12,
  chạy thử trên bản sao trước. Hôm nay hệ vẫn chạy như cũ (11 phiếu/miền).
- **combo-super đang không gọi được hai model qua OpenRouter** — lỗi mã, không phải hết tiền. Phải sửa cùng lượt đổi đội AI, nếu không pool AI của nó chỉ
  còn 2 (dưới sàn 3).
- **"+117,8 triệu" của tổ hợp top-3:** chạy lại như thật vẫn +80,5 triệu, nhưng nửa sau giai đoạn gần như cách gộp nào cũng lời (25/32) và trên 2 tháng nó
  chưa từng thấy chỉ +22,0 triệu (hạng 12/32). Tầng: CHƯA ĐƯỢC PHÉP KẾT LUẬN. Đừng trích con số này như một lợi thế.

## 4. Cổng báo cáo

| cổng | kết quả |
|---|---|
| `_v11085` cổng rút lại (`--tep`, 2 tệp bài + 2 tệp bằng chứng .md) | SẠCH |
| `_v11088` cổng cửa sổ chọn (cùng 4 tệp) | lần đầu bắt 3 chỗ trong `evidence/soat_no_token_20261201.md` (tiêu chí mã «bạch thủ 30 ngày» · cột tham khảo một cửa sổ · bảng mô tả script) ⇒ thêm 3 ghi chú nói rõ loại số, KHÔNG sửa cổng ⇒ SẠCH |
| đối chiếu MÁY câu trích (`_v11217_kiem_trich.py --rong`) | 4/4 câu «» khớp cùng một tệp nguồn · lời owner trong *"…"* đối chiếu với sổ quyết định + sổ tương tác: 0 mảnh thiếu |
| quét lộ (địa chỉ máy chủ · đường dẫn máy · lệnh đăng nhập máy chủ · khoá · việc vận hành / an toàn máy chủ) | bằng chứng: bỏ 2 dòng chỉ-kho-riêng; quét lại 0 |
| `_v10921_report_gate.py` ② V11219 (sau khi đẩy `c9ad894`) | ĐẠT — đủ 9 phần, đã commit, evidence 8 tệp |
| `_v10921_report_gate.py` ① toàn dải | thoát 1: 39/295 bản thiếu hoặc chưa đủ — đúng 39 nợ CŨ như lượt V11218 (22 bản thiếu hẳn = danh sách FU-444, owner đã ký «không bù» qua QD-086 C10; miễn trừ ở cổng nằm trong gói công cụ C8, chưa làm); V11219 ĐẠT |

## 5. Vấp ở đâu

- Câu trả lời 10:44 dựa trên phép "may nhất trong 64" là đúng nhưng chưa đủ thuyết phục người chơi: thiếu phép "chạy như thật" và "ngoài mẫu". Owner phải
  hỏi lại — lẽ ra làm luôn từ đầu.
- Máy dev không có thư viện vẽ — chạy trong môi trường dùng một lần; ba lượt sửa chữ đè.
- Mã đọc FU-481 suýt trùng FU-480 — bắt được trước khi ghi.
- Kiểm trước khi đẩy bắt được: tệp NEXT_ACTION.md (máy sinh) của kho công khai đã chép tiêu đề hai mục vận hành / an toàn máy chủ từ ~27/11 ⇒ sửa bộ sinh `_v11083_sinh_dieu_huong.py` lọc bằng đúng bộ lọc công khai, chỉ in số mục bị ẩn (V11219b). Thử: bản sinh trước sửa có 2 dòng, sau sửa 0 dòng + một dòng ghi «2 mục … chỉ ghi ở kho riêng».

## 6. Điều CỐ Ý không làm

- Không đổi runtime / lịch chạy / roster hôm nay (khung 15:00–18:45 sắp tới; gói gom một lượt 07/12 sau chạy thử).
- Không tự mở theo dõi giấy cho tổ hợp top-3 — từ 29/11 thử nghiệm mới phải có mã QD của owner (cổng K4).
- Không tắt cổng loại phiếu ở miền Nam / miền Trung — owner chỉ duyệt miền Bắc.
- Không ghi Notion (chỉ đọc, §57.1). Không đưa chi tiết vận hành / an toàn máy chủ lên kho công khai.

## 7. Câu phải nhớ

Một con số đẹp chỉ đáng tin khi nó vẫn đẹp ở những ngày chưa dùng để chọn ra nó — +117,8 triệu không qua được phép đó.
