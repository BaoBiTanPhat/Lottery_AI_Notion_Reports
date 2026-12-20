# V11391 — Kiểm soát và đối chiếu kết quả xổ số trên WebApp

**Báo cáo đề xuất cho người quản trị** · 20/12/2026 · giờ Việt Nam · Tiếp [V11389](../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/REPORT_V11389.md) · REPORT_PROVEN

[15 lượt ghi theo ngày và miền](DOI_CHIEU_15_KY.csv) · [Bằng chứng và cách kiểm lại](BANG_CHUNG.md) · [14 tình huống cần nghiệm thu](NGHIEM_THU.md)

## 1. Tóm tắt

**Ưu tiên cao nhất là xác nhận đúng giá trị từng giải trước khi dùng làm kết quả chính thức, chấm chính thức hoặc lập bảng học.** Đề xuất cho xem sớm với nhãn “Chờ xác nhận”, kiểm lại mọi đài kể cả khi đã đủ giải, giữ riêng những kỳ bất đồng và ghi lịch sử đính chính. Chưa thay đổi cách vận hành.

Kỳ miền Trung 17/12 cho thấy lý do. WebApp nhận đủ ba đài từ một ứng viên, ghi số đặc biệt Bình Định **443427**, chấm và chuyển đuôi 27 sang lượt tính miền Bắc. [Công bố của Bình Định](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-17-12-2026/) ghi **443472**. Ba lần bổ sung sau đó đều dừng do đã đủ và đã dò. Hai đánh giá “đủ dữ liệu” và “đúng với công bố” cần có hai bằng chứng riêng.

**Đề nghị ưu tiên theo thứ tự sau.**

| Ưu tiên | Việc cần làm nếu được duyệt | Điều kiện hoàn tất |
|---|---|---|
| 1. Ngăn lan truyền | Khoanh ba trường đã xác minh lệch và đầu ra liên quan. Đối lại nguồn trước khi chấm chính thức, truyền sang miền sau, lập bảng học hoặc phát hành dữ liệu chính thức. | Biết được từng phiên bản nào đã dùng trường nào. Không có dữ liệu đang tranh chấp được coi là chuẩn. |
| 2. Phát hiện sai sớm | Thêm bước kiểm từng giải với bản phát hành, độc lập với cờ đã dò. Báo động khi xung đột, nguồn đơn kéo dài hoặc chính bước đối chiếu không chạy. | Người trực thấy rõ đài, giải, vị trí, hai giá trị, nguồn, giờ và tác vụ bị ảnh hưởng. |
| 3. Sửa có kiểm soát | Lưu phiên bản gốc, phiên bản hiệu chỉnh và phê duyệt. Bao phủ đường tự động, API và nhập tệp. | Truy ngược được trước và sau. Chấm lại có phiên bản, giữ nguyên số đã phát. |

## 2. Owner yêu cầu gì (nguyên văn)

**OWNER YÊU CẦU · OWNER_SAID**

> các vấn đề liên quan đến dự án webapp mà em đang quản trị đề xuất như nào em? chứ sai lẹch dữ liệu xổ số là không tốt rồi em? và cơ chế kiểm soát đôi chiếu là gì ? đề xuất push báo cáo đi đừng code fix gì nha em

Phạm vi lượt này gồm kiểm chứng chỉ đọc và đăng báo cáo V. Không sửa ứng dụng, không cập nhật kết quả, không đổi phiếu hay huấn luyện lại.

## 3. Đào bới / phát hiện

### 3.1. Cơ chế đang hoạt động

**CODE_DID** · Bộ lấy kết quả có ba trang tra cứu. Nó kiểm ngày, đài, độ dài số, đài trùng, so các nhóm giải chung giữa những nguồn về kịp và xét xung đột. Sau đó hệ thống kiểm thẻ giải, số đài và thực hiện chấm. Có ba giới hạn quan trọng.

- **Có thể chọn khi chỉ còn một ứng viên.** Nếu nguồn hợp lệ không gặp điều kiện loại, hệ thống có thể nhận dữ liệu dù chưa có nguồn thứ hai xác nhận. Khi nhiều ứng viên cùng đạt, ưu tiên nhiều đài hơn rồi thứ tự về.
- **So được một phần vẫn có thể ghi khớp.** Ngày 15/12 miền Trung, một ứng viên có hai đài, bên kia có một đài. Cả hai được ghi một lượt ủng hộ. Dấu này chưa xác nhận tất cả giải của cả hai đài. Hai website còn có thể cùng lấy từ một nơi.
- **Lượt bổ sung chủ yếu tìm thiếu.** Cảnh báo hiện có xem thiếu đài, thiếu ô và lệch lịch. Khi đủ đài, đủ thẻ và cờ đã dò bật, tác vụ bổ sung không lấy lại công bố để so từng số. Cờ này không bảo đảm tính chính xác.

### 3.2. Kỳ Bình Định 17/12

| Mốc, giờ Việt Nam | Bằng chứng |
|---|---|
| 17:30:01 | Nhật ký bộ chọn MT chỉ có XSKT, ba đài, không ứng viên khác xác nhận. Dòng Bình Định ghi 443427 cùng giây. Hệ thống ghi đủ 3/3 đài, mỗi đài 18 ô, hoàn thành chấm gói. |
| 17:30:01–17:30:06 | Nhật ký lượt MB có đuôi 27 trong dữ liệu MT vừa nhận. Phiếu LSTM sau lượt tính lại có 27. Chưa kết luận nếu đổi nguồn sẽ ra cặp nào. |
| 17:36:47 | Thời điểm tạo tệp [PDF công bố 443472](https://drive.google.com/file/d/1ZwnX7s-dXs0zCFBTAis51mdPpsYJHu-B/view?usp=sharing). Đây là dấu tệp, chưa xác định giờ công bố đầu tiên. |
| 18:05, 19:40 và 04:40 hôm sau | Ba lượt bổ sung ghi rõ đã đủ và đã dò nên bỏ qua. |
| 02:01:17 ngày 20/12 | Bảng học MT vẫn chứa nhãn trúng cho 27 ngày 17/12. Với bảng công bố và các giải khác giữ nguyên, nhãn đúng là trượt. |

**Đã tìm thấy đường lọt qua kiểm soát.** Chưa có ảnh trang gốc đúng giây nhập để chỉ ra lỗi phát sinh ở nguồn, khâu đọc, chuyển đổi hay ghi. Chưa có căn cứ quy trách nhiệm cho nhà cung cấp.

### 3.3. Mức phổ biến trong năm ngày đã kiểm

Từ 15 đến 19/12, ghép từng lượt lấy dữ liệu với lần lưu cùng miền, cùng giây và cùng số đài. **9/15 lượt ghi chỉ có một ứng viên**, gồm 4 lượt miền Nam, 2 miền Trung, 3 miền Bắc. Một lượt có hai ứng viên khác số đài và năm lượt có hai ứng viên cùng số đài. **45/45 lượt bổ sung** ghi lý do bỏ qua vì đủ và đã dò. Không kết luận 9 kỳ có lỗi. Muốn biết tỷ lệ sai phải đối từng bảng với công bố gốc.

**DOC_SAID** · [V11389](../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/REPORT_V11389.md) đã đối chiếu hai kỳ khác. [Bình Định 19/11](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-19-11-2026/) lưu 690583, công bố 690593. [Bình Phước 21/11](https://xosobinhphuoc.vn/ket-qua-xo-so/ket-qua-ngay-21-11-2026-336431) lưu giải ba thứ hai 09268, công bố 09269. Hai kỳ tháng 11 thuộc phiên bản trước. Chưa có nhật ký tương ứng để gán cùng nguyên nhân.

Giữ nguyên phiếu tại từng kỳ thì trạng thái năm sản phẩm FINAL của đúng miền đó không đổi. Hai nhãn học MT liên quan 83 và 27 phải được đối lại. Nhãn 68 của MN vẫn trúng vì còn hai nháy. Không thể thay đồng loạt một đuôi bằng đuôi khác trên mọi bảng.

## 4. Hướng xử lý và vì sao chọn

### 4.1. Tách trạng thái nguồn khỏi trạng thái chấm

Đề xuất lưu trạng thái cho từng ô theo **ngày quay, miền, mã đài chuẩn, kỳ, giải và vị trí**. Lưu chữ số dưới dạng văn bản. Mỗi đài có danh sách ô kỳ vọng theo lịch, mỗi miền có danh sách đài kỳ vọng. Chỉ đánh dấu xác nhận cả miền khi đủ mọi ô bắt buộc. Có thể hiển thị hai cột riêng cho người quản trị, ví dụ “Đã chấm tạm” và “Chờ xác nhận nguồn”.

| Trạng thái nguồn đề xuất | Khi nào dùng | Hành động cho phép |
|---|---|---|
| Thiếu hoặc sai cấu trúc | Không xác định được ngày, đài, kỳ, thiếu hoặc thừa ô, sai độ dài | Giữ bản nhận và lỗi. Không dùng để tính. |
| Chờ xác nhận | Mới có một nguồn, hoặc chưa xác định được xuất xứ và bản công bố | Hiển thị tạm kèm giờ nhận. Tiếp tục tìm nguồn. |
| Khớp nguồn tham khảo | Hai nguồn khác xuất xứ khớp đủ từng ô, chưa có công bố | Có thể chuẩn bị bản xem trước, không dùng làm chuẩn học hoặc công bố là đã xác nhận. |
| Bất đồng | Cùng kỳ nhưng khác giá trị, khác thứ tự chưa giải thích được hoặc có bản đính chính | Khóa sử dụng dữ liệu liên quan, mở vụ việc. Giữ cả hai bản. |
| Đã xác nhận | Đã kiểm đúng bản công bố của đơn vị phát hành, đúng kỳ và đủ từng ô. Mọi bất đồng đã có kết luận lưu vết | Cho phép dùng đúng phiên bản đã xác nhận cho bước tiếp theo. |

**Quy tắc phân xử.** Ưu tiên công bố của đơn vị phát hành cho đúng kỳ và đài. Nếu các trang đăng lại cùng một xuất xứ thì tính là một nguồn. Khi có bất đồng không bỏ phiếu theo đa số và không tự ghi đè. Tệp ảnh không đọc chắc, công bố chưa xuất hiện hoặc hai bản chính thức mâu thuẫn thì giữ chờ và chuyển người kiểm. Người duyệt ghi căn cứ, thời điểm và phiên bản được chấp nhận.

### 4.2. Kiểm ở ba thời điểm

1. **Lúc nhận và trước tác vụ phụ thuộc.** Lưu từng bản nguồn cùng giờ nhận, giờ công bố nếu biết, đường dẫn, dấu tệp, số giải đã đọc và phiên bản bộ đọc. So từng vị trí và số lần xuất hiện. Khi cần kết quả miền trước nhưng chưa xác nhận kịp hạn, đề xuất dừng nhánh phụ thuộc và ghi thiếu đầu vào. Các nhánh độc lập có thể tiếp tục. Không phát lại phiếu đã khóa.
2. **Sau kỳ xổ.** Kiểm lại khi thấy bản công bố và tại các mốc bổ sung hiện hữu, kể cả đã đủ và đã chấm. Đề xuất rà toàn bộ đài của ngày ở mốc 19:40. Đối từng ô với bản đã lưu và mở cảnh báo nếu còn chênh hoặc còn thiếu công bố. Mốc 04:40 dùng làm lượt theo dõi tiếp.
3. **Trước khi lập bảng học, chấm chính thức, xuất dữ liệu hoặc gửi sang hệ khác.** Đọc danh sách phiên bản đã xác nhận cho toàn cửa sổ đầu vào, kể cả đặc trưng liên miền. Lần học 02:00 diễn ra trước lượt 04:40. Kiểm ngay trước từng lần chạy, cả chạy tay và dự phòng. Nếu thiếu bản xác nhận của dữ liệu bắt buộc, giữ bộ mô hình đã kiểm gần nhất. Không tự bỏ hàng để đủ điều kiện chạy.

Đánh đổi cần cân nhắc là có thể chậm hoặc thiếu một lượt phụ thuộc khi công bố đến muộn. Đề xuất chạy quan sát trước để đo số kỳ sẽ bị chặn và thời gian chờ theo từng đài. Không tự hạ chuẩn sau khi hết giờ.

### 4.3. Khi phát hiện sai sau khi đã dùng

- **Nhận diện** từng bản đã dùng, ai nhận, phiếu nào đã chấm, thống kê, nhãn học, đặc trưng ngày sau và bản xuất liên quan. Dừng công nhận kết quả phái sinh chưa kiểm. Không đóng cả ba miền nếu đã tách được phụ thuộc.
- **Đối chiếu và phê duyệt** trên bản sao, có người kiểm và người duyệt đối với thay đổi bản đã xác nhận. Ghi bản trước, bản sau, số giải, lý do, bằng chứng và giờ trong cùng giao dịch. Chặn hai tiến trình cùng ghi, buộc đường API và nhập tệp tuân cùng nguyên tắc.
- **Tính lại có giới hạn** trên bản sao. Giữ nguyên số và thời điểm từng phiếu đã phát. Ghi phiên bản chấm mới, tách trường hợp chỉ đổi nháy khỏi trường hợp đổi nhãn. So cả bảng tổng hợp, model_daily_eval và tập học. Nếu dữ liệu từng đến Hermes, chuyển thông báo đính chính theo mã bản xuất và chờ bên nhận đối soát. Việc chuyển hay sửa cần đúng quyền từng bên.
- **Đóng vụ việc** khi đã đối lại bản nguồn cùng mọi đầu ra bị ảnh hưởng, hoặc liệt kê rõ phần còn cách ly. Nếu tính lại sai, trả tham chiếu về bản đã xác nhận an toàn, giữ bản đang tranh chấp ngoài luồng sử dụng và giữ lịch sử.

### 4.4. Các việc WebApp cần ưu tiên kế tiếp

| Hạng mục | Đề xuất |
|---|---|
| Lịch sử nguồn | Rà trước ba kỳ đã biết, sau đó rà các lượt chỉ có một ứng viên và cửa sổ dữ liệu thực sự đã dùng để học. Báo kỳ chưa lấy được công bố riêng. Không sửa hàng loạt theo dữ liệu của một trang. |
| Kiểm soát ghi, FU-539 | Kế thừa đề xuất G và kiểm đường API của [V11381](../V11381_QD106_TOTAL_ML_CHUYEN_BO_20261217/REPORT_V11381.md). Giữ phiên bản đầu để truy vết, cho phép đính chính có phê duyệt. Khóa ghi đơn thuần có thể giữ luôn giá trị sai đến trước. |
| Học an toàn, FU-493 | Gắn bộ nhãn, đặc trưng và tệp mô hình với phiên bản nguồn. Đối lại đầu vào trước học, xác nhận bộ nạp và phương án phục hồi trước khi đổi phiên bản phục vụ. |
| Tính ổn định của cột liên miền | V11389 ghi nhận 14.643/36.000 ô thay đổi khi đổi thứ tự đài. Tách khỏi lỗi nguồn. Xác định rõ cửa sổ ngày hay số dòng, cách xử lý ngày biên và thứ tự đài cố định. Kiểm trên bản sao trước khi thay đổi. |
| Khả năng truy vết | Gắn từng lượt gửi, cặp đã khóa, biên nhận và các thành phần tính điểm với phiên bản dữ liệu nguồn. Không dùng bảng rút gọn để kết luận một phiếu đã bị loại. |

## 5. Đã làm gì

Đã kiểm các đường nhận, ghi, chấm, bổ sung, cảnh báo và đầu vào học. Đã ghép nhật ký với dữ liệu lưu, lập [bảng đối chiếu](DOI_CHIEU_15_KY.csv) và [bộ tiêu chí nghiệm thu](NGHIEM_THU.md). Chỉ công bố kết quả tổng hợp, thời gian và tên nguồn tra cứu. Không đăng nhật ký thô hoặc cơ sở dữ liệu.

## 6. Cổng kiểm

Đã kiểm tuổi và băm bản đồng bộ, đọc SQLite ở chế độ chỉ đọc, đối chiếu tệp phục vụ và kiểm lại bảng 15 kỳ. [Bằng chứng và cách tái lập](BANG_CHUNG.md) nêu mốc, vị trí mã, cách ghép và điều kiện loại. Chưa chạy các ca nghiệm thu đề xuất. Không có đợt cài.

## 7. Vướng vấp

Chưa có bản gốc lúc nhận và mã liên kết bất biến từ phản hồi nguồn đến dòng lưu. Tín hiệu cùng giây cho phép khoanh đường xử lý, chưa đủ để khẳng định nguyên nhân ban đầu. Bản phát hành có thể xuất hiện muộn, một số kỳ cần người đọc ảnh. Không thể hứa vừa xác nhận ngay mọi kỳ vừa giữ nguyên toàn bộ thời hạn hiện nay.

## 8. Gỡ về

Lượt này không có thay đổi vận hành cần gỡ. Nếu sau này được duyệt thử, bắt đầu bằng quan sát trên bản sao. Dừng nếu có ghi nhầm vào bản thật, mất lịch sử, thay số đã phát hoặc đưa dữ liệu bất đồng vào bảng được công nhận.

## 9. Theo dõi tiếp

Đề xuất trước mắt chỉ quan sát và đối chiếu, thống kê số ô đã xác nhận trên số ô theo lịch, số kỳ còn chờ, tuổi từng vụ việc, thời gian chờ trước mỗi hạn và số đầu ra cần kiểm lại. Chỉ xem xét chuyển sang chặn thật sau khi kiểm cả ca dữ liệu đúng lẫn ca sai, xử lý được đính chính và có quyết định riêng.

TanPhatAI cần làm: ghi nhận ưu tiên kiểm nguồn từng giải, tách cờ đã chấm khỏi xác nhận nguồn và liên kết FU-539 với FU-493. Chưa cho phép sửa code, thay dữ liệu hoặc triển khai.
