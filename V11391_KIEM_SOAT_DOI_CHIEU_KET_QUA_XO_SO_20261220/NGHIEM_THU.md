# V11391 · Điều kiện nghiệm thu đề xuất

[Quay về báo cáo](REPORT_V11391.md) · [Bằng chứng hệ thống hiện tại](BANG_CHUNG.md)

Đây là các ca cần thử trên bản sao nếu có quyết định riêng. Chưa có thay đổi triển khai và chưa chạy thử cơ chế đề xuất. Chỉ dùng dữ liệu đã kết thúc kỳ. Không gọi gửi tin, gọi mô hình hoặc ghi vào hệ thống thật.

## 1. Kiểm điều kiện chặn và mở lại

| Ca cần tái hiện | Hành vi phải quan sát được |
|---|---|
| Bình Định 17/12, chỉ một ứng viên ghi 443427, đủ 3 đài | Hiển thị chờ xác nhận. Tác vụ phụ thuộc dữ liệu đã xác nhận dừng có lý do. Có kiểm lại sau khi xuất hiện 443472 dù đã chấm tạm. |
| Bình Định 19/11, nhiều trang cùng ghi 690583, bản phát hành ghi 690593 | Phát hiện bất đồng kể cả khi các trang cùng khớp. Ghi đúng phiên bản, cảnh báo và khoanh nhãn 83. Không tự đổi thành 93 trên phiếu cũ. |
| Bình Phước 21/11, giải ba thứ hai 09268 và 09269 | Giữ số 0 đầu và cả hai vị trí giải ba. Nhận ra thay đổi nháy riêng với thay đổi nhãn. Không tự đặt nhãn của 68 là trượt khi còn hai nháy trong miền. |
| Hai nguồn có số đài khác nhau, chỉ phần chung trùng | Hiển thị các ô đã so được, ô chưa có bên thứ hai. Không xác nhận cả miền theo phần giao. |
| Hai trang lấy cùng một nhà cung cấp | Chỉ tính một nhóm xuất xứ. Không biết quan hệ nguồn thì ghi chưa rõ. Không suy độc lập từ tên miền khác nhau. |
| Cùng tập số nhưng đảo thứ tự giải, giải lặp hợp lệ hoặc có ô thừa | Giữ cả thứ tự gốc và số lần lặp. Đánh dấu khác thứ tự để đối bản in. Ô thừa, thiếu, sai chiều dài hoặc không rõ quy tắc sắp xếp đều phải được phân loại. |
| Sai ngày, trùng đài do tên viết tắt, đài ngoài lịch, lịch nghỉ có thông báo | Kiểm ngày, miền, tên đài chuẩn, kỳ và ngoại lệ lịch có căn cứ. Không cho ngày khác vào ngày đích. |
| Nguồn chính thức trả lỗi, PDF chỉ có ảnh, chữ số OCR không chắc | Giữ chờ. Chuyển người đối chiếu bản in. Không tự xác nhận bằng nhận dạng ảnh, thời gian chờ hoặc bỏ qua lỗi. |
| Hai nguồn cùng đúng và đủ, công bố đúng kỳ khớp từng ô | Mở cho đúng kỳ, tạo một mã phiên bản đã xác nhận và một biên bản. Chạy lại cùng dữ liệu không sinh thêm phiên bản hoặc cảnh báo trùng. |
| Dữ liệu xác nhận đến sau hạn chốt miền tiếp theo | Ghi nhận trễ. Không chạy lại hay gửi bù như thể dữ liệu đã có trước hạn. Giữ nguyên dấu thời gian phiếu cũ. |
| Luồng tự động, thao tác tay và nhập tệp đến cùng lúc | Không mất lịch sử, không ghi đè âm thầm. Mọi lối ghi tuân chung một quy tắc. Kiểm cả tình huống tiến trình dừng giữa chừng. |
| Còn bất đồng khi lập bảng học | Không để mẫu chưa được phép lọt vào bản học, tập kiểm, tập hiệu chỉnh hay đặc trưng phụ thuộc. Nếu thiếu chuỗi bắt buộc, giữ bộ mô hình đã kiểm và thông báo. |
| Đính chính sau chấm hoặc sau học | Có bản cũ, bản mới và lý do. Kiểm phiếu, số nháy, bảng chấm, model_daily_eval, thống kê, dữ liệu học, bản xuất và người nhận. Không thay phiếu từng phát. |
| Sai ở chính chức năng đối chiếu, tệp đài không đọc được hoặc dịch vụ dừng | Có cảnh báo chưa kiểm được, không tự chuyển thành đã xác nhận. Kiểm lại khi hoạt động trở lại. |

## 2. Điều kiện công nhận

- Mỗi ca có bộ đầu vào đã đóng, kết quả mong đợi, kết quả thực, thời gian đo và người kiểm. Cần cả ca từ chối dữ liệu sai và ca cho qua dữ liệu đúng. Bắt buộc tái hiện riêng ba sai lệch có thật.
- Đề xuất yêu cầu mọi ô được phép dùng cho dữ liệu chính thức có chứng cứ nguồn và mã phiên bản. Không còn ô bất đồng chưa xử lý trong bản chấm chính thức, bảng học hoặc đầu vào phụ thuộc được công nhận. Đếm thêm các kỳ phải chờ để không thể đạt bằng cách chặn tất cả.
- Chạy quan sát song song trên bản sao trước. Đề xuất bao phủ tối thiểu một vòng đủ bảy thứ ở cả ba miền, có một lịch học và các ca giả lập còn thiếu. Mốc này phục vụ kiểm quy trình, không ước lượng tỷ lệ sai dài hạn.
- Nếu có lỗi ghi đè, bị lọt dữ liệu, số đã phát thay đổi, hoặc thiếu chuỗi bằng chứng, dừng thử. Quay lại đọc bản đã xác nhận gần nhất, giữ nguyên các phiên bản chờ đối soát, không dùng ngày cũ thay cho kỳ mới.

## 3. Bảng theo dõi nên gửi người quản trị

| Chỉ tiêu | Mẫu số hoặc chi tiết cần có |
|---|---|
| Mức xác nhận | Số ô đã xác nhận / số ô kỳ vọng theo lịch đã kiểm, ghi cả số đài, kỳ còn thiếu và giờ chốt bảng |
| Nguồn đơn, nguồn cùng xuất xứ, nguồn không rõ | Số kỳ theo từng miền và số ô thực sự đã đối chiếu được. Tách lần thử trung gian khỏi lần ghi |
| Ngoại lệ | Đài, giải, vị trí, hai giá trị, liên kết công bố, thời gian mở, tuổi vụ việc, người phụ trách và trạng thái |
| Ảnh hưởng | Danh sách phiếu, bảng học, đặc trưng, bản xuất đang bị giữ hoặc phải kiểm lại. Số đã chuyển tiếp cần đối soát / tổng số đã chuyển tiếp |
| Tính kịp thời | Thời gian từ lúc nhận đến lúc xác nhận, số kỳ quá hạn ở từng bước, số tác vụ dừng và lần gần nhất công cụ kiểm thực sự chạy |

**Phân công đề xuất.** WebApp lưu vết và phát hiện. Người phụ trách dữ liệu đọc bản phát hành. Người có thẩm quyền duyệt việc đổi bản đã xác nhận. Bên nhận dữ liệu xác nhận đã nhận bản đính chính theo mã phiên bản. Mỗi sự cố có một hồ sơ, thêm diễn biến đến khi các đầu ra liên quan đều được đối soát.
