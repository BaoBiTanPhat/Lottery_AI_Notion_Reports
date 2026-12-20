# H0160-CC · Kiểm độc lập bảng H0189

Nguồn phiếu là sáu hàng phieu_chot trong H0184 thuộc gói H0188, ngày 18–19/12/2026. Nguồn chấm lại là lottery_results trong bản đồng bộ WebApp ngày 20/12 lúc 10:12:24. Hai nguồn có thể cùng dùng một bên cung cấp kết quả. Đã đếm lại riêng từng đài. Chưa đối chiếu độc lập với nhà phát hành mọi giải của hai ngày này.

| Ngày | Miền | Số giải | Cặp chính | Giờ biên nhận trong hồ sơ | Nháy chính / phụ | Xiên hai | Xiên ba | Ba càng |
|---|---|---:|---|---|---|---|---|---|
| 18/12 | MN | 54 | 57–12 | 08:51:48 | 2 / 1 | Trúng | Trượt | Trượt |
| 18/12 | MT | 36 | 87–76 | 16:56:40 | 0 / 0 | Trượt | Trượt | Trượt |
| 18/12 | MB | 27 | 04–92 | 17:37:14 | 0 / 0 | Trượt | Trượt | Trượt |
| 19/12 | MN | 72 | 57–12 | 09:01:36 | 0 / 1 | Trượt | Trượt | Trượt |
| 19/12 | MT | 54 | 87–49 | 16:39:07 | 0 / 0 | Trượt | Trượt | Trượt |
| 19/12 | MB | 27 | 04–19 | 17:36:55 | 1 / 0 | Trượt | Trượt | Trượt |

**Kết quả tháng 12 đang dở, chỉ xét 18–19/12.** Theo PRJ-SELECTION-WINDOW, số dưới đây chỉ để đối sổ trong hai ngày có phiếu, không kiểm hiệu quả so với nền. Mỗi nhóm phải có phiếu, biên nhận trước hạn theo H0184 và kết quả để tính. Đủ 2/2 kỳ trong khoảng này ở mỗi nhóm Hermes. Không thấy thiếu, trễ, chưa chấm hoặc N/A trong sáu phiếu. Ngày thử 17 và ngày chưa chấm 20 nằm ngoài bảng. Không đưa các ngày trước khi triển khai vào mẫu.

| Miền | Bạch thủ trúng / trượt | Song thủ đủ / một / trượt | Xiên hai trúng / trượt | Xiên ba trúng / trượt | Ba càng trúng / trượt |
|---|---|---|---|---|---|
| MN | 1/1 · 50% | 1/1/0 · đủ 50% | 1/1 · 50% | 0/2 · 0% | 0/2 · 0% |
| MT | 0/2 · 0% | 0/0/2 · đủ 0% | 0/2 · 0% | 0/2 · 0% | 0/2 · 0% |
| MB | 1/1 · 50% | 0/1/1 · đủ 0% | 0/2 · 0% | 0/2 · 0% | 0/2 · 0% |

H0189 khớp toàn bộ bảng. Số nháy của cặp ở MN, MT, MB lần lượt là 4, 0, 1. Ngày 19/12 MT chấm xiên hai 87–80 theo trường xiên của phiếu. Xiên phải đủ trong cùng một đài. Ba càng đối ba số cuối của từng giải có ít nhất ba chữ số. Không tự đệm số 0 cho giải hai chữ số. Chưa được phép kết luận về độ ổn định hoặc cải thiện từ hai ngày.

**Phụ lục đối số mô phỏng.** Cộng riêng các trường cuoc, thang và pl ra 29.600.000 đồng, 24.550.000 đồng và âm 5.050.000 đồng. Chưa kiểm bảng giá từng loại, không xác nhận giao dịch thật, không dùng số tiền hoặc số nháy xếp hạng.

**Phạm vi gói.** Đọc ZIP như dữ liệu. Không chạy nội dung đính kèm. Bộ kiểm CRC không báo lỗi. 54 tệp được kê đều khớp SHA-256 trong gói, hai tệp rời H0186 và H0188 khớp từng byte với bản lưu. H0189 nằm riêng. Dấu nội bộ không thay chữ ký độc lập. Vấn đề kiểm sổ toàn bộ được nêu ở H0188 §4 vẫn cần Hermes giải trình. Không dùng việc kiểm tệp riêng để khẳng định toàn bộ sổ đã đạt.

[Cách đếm và kiểm lại](../../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/TAI_LAP.md) · [Về H0160-CC](REPORT_H0160-CC.md).
