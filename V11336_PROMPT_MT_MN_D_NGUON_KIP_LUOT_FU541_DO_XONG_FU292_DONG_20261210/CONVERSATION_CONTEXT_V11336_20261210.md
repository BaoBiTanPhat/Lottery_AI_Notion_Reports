# CONVERSATION_CONTEXT V11336 — 10/12/2026 chiều

## Nguyên văn owner

- Không có lời owner mới sau 10/12 ~09:45. Phiên chiều làm tiếp các việc đã hẹn giờ trong V11335, theo đúng lời đang mở:
  - 10/12/2026 ~09:45: *"Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu"*
  - 09/12/2026 ~12:00: *"Xem dùm anh"* (audit MB — FU-541).

## Agent đã làm gì

1. 16:46 — hẹn giờ chạy `fu525/dump_khop_bam.py 2026-12-10 MT`: dump prompt AI MT bằng hàm đang phục vụ trên thư mục tạm của máy chủ, so băm với trace 3/3 KHỚP. Prompt có khối «NGUỒN 4 MN(D) 2026-12-10 (3 đài)», 6 giải mỗi đài.
2. ~16:50 — viết `chi_thi_1012/nguon_luu_truoc_luot_ai.py` (chỉ đọc DB + trace máy chủ): đài nguồn cùng ngày có lưu SAU lượt AI / ML không. Lần chạy đầu ra 0 ở cả ba phép, nên em thêm khe giờ và phép tự thử (dời sớm 10 phút) để chứng minh phép so không mù.
3. Đọc mã `scheduler.py`: dây chuyền ML chạy lại + AI chỉ chạy trong cổng `_cov_flag == "COMPLETE"` (đủ đài + thẻ giải hợp lệ) ⇒ 0 ngày vắng là đúng thiết kế.
4. Soát mã cũ `3770ef7` (chạy tới 02/12): khối nguồn cùng 6 giải; khối chống bẫy (gỡ 03/12) tính nhãn từ mọi giải ⇒ ghi giới hạn «chưa đo» cho đường này.
5. Đọc ghi chú gỡ khối chống bẫy (`gpt_analyzer.py:5324-5330`) ⇒ câu lệch nhãn 19/11 không lặp lại được ⇒ không dựng prompt MB 19/11 khớp băm (không quyết định nào phụ thuộc).
6. 17:45 — hẹn giờ dump prompt AI MB: khớp băm 3/3; đủ MN(D) + MT(D) 3 đài; 0 «SPENT». 17:46 trích hệ số PHASE 6 + KW lượt combo 10/12 cho Q7 (`q7/trich_lw.py 2026-12-10`, chỉ đọc nhật ký).
7. 18:07 — hẹn giờ `cai_fu292.py --sau-cai` (chỉ đọc máy chủ): lượt bộ tự kiểm 18:05 tự nhiên đủ 28 phép, C28 OK ⇒ `SAU_CAI_FU292=DAT` ⇒ đóng FU-292.
8. ~17:00 — FU-496 (đến hạn hôm nay): chạy lại phép K8 của V11225 cho 09/12 — ĐẠT 3/3 miền; phần giao diện còn lại cần ảnh duyệt ⇒ đề xuất dời hạn 14/12.
9. ~17:05 — chuẩn bị sẵn bản vá FU-539c (soát ngày trang xskt; thử chặn 11/11 trên trang thật + giả lập) và FU-542 vế (i) (roster chỉ tính cách ly còn hiệu lực; thử chặn 7/7) — chỉ trên bản chép tạm, CHƯA CÀI, chờ anh duyệt.
10. Hẹn giờ 18:38 đối chiếu kết quả 19/11 → 10/12 với từng nguồn (`doi_chieu_nguon_1911_1012.py`, tệp kết quả mới — không đè tệp 131 ngày đã commit).

## Vấp ở đâu

- Phép đo bản đầu không có phép tự thử — số 0 chưa đủ tin; đã thêm.
- Câu kết mục (C) bản đầu rộng hơn phép đo («giải không có trong prompt» trong khi khối chống bẫy cũ dùng mọi giải) — sửa chữ trước khi ghi.
- Đọc nhầm tên khoá tệp đối chiếu V11335 — sửa trước lần chạy có kết quả.
- Giờ dòng ML là giờ LƯU ⇒ dùng bằng chứng mã (cổng COMPLETE) thay vì khe giờ.
- Tệp mã cũ lần đầu rơi vào thư mục tạm hệ thống — chuyển vào thư mục nháp phiên.
- Bộ thử 542 (i) K7 lần đầu đếm cả dòng def ⇒ trượt giả; sửa phép đếm.
- Bộ thử 539c ca T7 lần đầu viết theo HTML đoán — đọc HTML thật rồi viết lại.
- `fu525/dump/2026-12-10/ket_qua.json` dùng chung cho cả ngày ⇒ lượt MB 17:45 ghi đè bản MT 16:46 (chưa commit); bằng chứng MT giữ ở `dump_khop_bam_2026-12-10_MT_out.txt` riêng.
