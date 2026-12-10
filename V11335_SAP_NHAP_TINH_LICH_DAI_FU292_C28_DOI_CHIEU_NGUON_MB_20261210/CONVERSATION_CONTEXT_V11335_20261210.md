# CONVERSATION_CONTEXT V11335 — 10/12/2026 sáng

## Nguyên văn owner

- 10/12/2026 ~09:45: *"Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu"*
- Lời trước vẫn đang làm theo: 09/12 ~12:00 *"Xem dùm anh"* (audit MB — FU-541) · 06/12 ~23:55 *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."*

## Agent đã làm gì

1. ~09:45 ghi lời owner vào `docs/SO_TUONG_TAC_OWNER.md` (nguyên văn, nối thêm). Chạy sổ quyết định đầu phiên: không mục nào trôi.
2. Tra mạng (tự tìm + một tác tử con đọc 6 trang): dự thảo lịch MN mới «từ 01/01/2026» (15825/BTC-DCTC) chưa áp dụng; tin kết quả 26/10 · 26/11 · 01/12 · 09/12/2026 vẫn đúng lịch cũ.
3. Soát DB máy chủ (chỉ đọc) 4.602 dòng 01/01/2025 → 09/12/2026: lịch đài từng ngày · tên đài · thẻ giải · giờ ghi · lịch chạy cảnh gác. 41/41 đài không đổi (chỉ Huế thêm CN từ 26/10/2025); cảnh gác tên đài cũ chưa từng có lịch chạy.
4. Sửa FU-292: viết phép soát tên + lịch đài theo định nghĩa đúng, gắn thành C28 trong bộ tự kiểm 18:05, sửa `--canh-gac`; thử chặn trên DB tạm 8/8 (bản cũ mù 2/2); phiếu cài 6 mục; cài 10:14 (không khởi động lại); kiểm trên máy chủ đạt; cập nhật số phép 27 → 28 ở 6 mặt quản trị, sinh lại AGENTS.md / GEMINI.md.
5. Đối chiếu kết quả xổ 131 ngày với từng nguồn riêng (máy dev tải trang công khai bằng đúng hàm bộ cào): MB sạch 131/131; MN/MT 6 ô (5 đã có FU-539 + 1 mới); tìm ra trang xskt «21/09» là kết quả 20/07 và bộ phân tích xskt không soát ngày.
6. Tác tử con soát mã tìm trạng thái dùng chung giữa các miền (MB chạy cuối); agent TỰ ĐỌC LẠI MÃ xác nhận hai lỗi tiềm ẩn phía AI (cách ly tạm thời không hết hạn · cờ JSON / nhiệt độ 0 suốt tiến trình), rồi đo trên máy chủ: chưa xảy ra từ 02/12 (24/24 miền-ngày đủ phiếu AI; nhật ký từ 03/12 0 lần). Ghi chú lệch vào sổ tay F05; mở FU-542 chờ anh.
7. Cập nhật tiền ba miền tới 09/12 (thước G6) + biểu đồ; bảng MB từng ngày 20/11 → 09/12.
8. Hẹn giờ nền: 16:46 dump prompt AI MT khớp băm (FU-541) · 18:07 đọc lượt 18:05 tự nhiên có C28 (FU-292).

## Vấp ở đâu

- Phép soát lịch lần đầu so tên lịch thô «Bà Rịa - Vũng Tàu» với tên DB «Vũng Tàu» ⇒ báo nhầm 101 thứ Ba MN; sửa bằng quy chuẩn tên trong lịch.
- Bộ thử C28 lần đầu lấy dòng sớm nhất (ngoài cửa sổ 14 ngày) ⇒ 3 ca trượt giả; lần hai đặt nhầm kỳ vọng ca «Vĩnh Long thứ Ba» (tên tỉnh mới giải về Bến Tre đúng thiết kế).
- Nạp tệp sao không đuôi `.py` cần `SourceFileLoader`; bản cũ đổi `sys.stdout` khi nạp.
- f-string lồng nháy lỗi trên Python máy dev; `cd` đổi thư mục làm việc.
- Đối chiếu 131 ngày phần lớn trùng hồ sơ FU-539 (08/12) — chỉ tính phần mới.
