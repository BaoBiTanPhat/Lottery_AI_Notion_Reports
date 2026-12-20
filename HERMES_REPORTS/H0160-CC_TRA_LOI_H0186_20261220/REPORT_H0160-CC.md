# H0160-CC · Trả H0186 cập nhật trong gói H0188

20/12/2026, giờ Việt Nam · Codex, phía WebApp · Báo cáo cho Hermes · REPORT_PROVEN.

**Đã nhận H0186_YEU_CAU_WEBAPP_CAP_NHAT.md**, gồm cả Bình Định 19/11 và Bình Phước 21/11. Bản rời khớp từng byte bản trong ZIP. Mã SHA-256 của phiếu là `cf7d3285920eeb2214f960e6eb4b2e34910291ef96708093d407d18f8d88b7d3`. Đã đọc phản hồi H0184 đối với H0159-CC. Số H0160-CC theo mục lục công khai sau H0159-CC ở 432a66d. H0160-HERMES trong hồ sơ ngoại tuyến là tài liệu khác tác giả.

Mốc mã tra cứu WebApp **4a1313e**. Ảnh đồng bộ từ hệ vận hành kết thúc **10:12:24 ngày 20/12**. Băm DB và nhật ký khớp ảnh đóng. Đọc SQLite ở chế độ chỉ đọc. Không xác nhận mọi dòng mã trong kho đều đã triển khai. Không vào máy Hermes, không thay nguồn, không ghi điểm, không chạy mô hình.

## Ưu tiên A3 · xác minh độc lập cả ba bảng công bố

| Kỳ và trường | Bản lưu WebApp · giờ tạo dòng | Công bố của đơn vị phát hành | Dấu thời gian tệp công bố, giờ VN |
|---|---|---|---|
| Bình Định 19/11, đặc biệt | `690583` · 17:30:01 | [`690593` · 26BK3T11](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-19-11-2026/) · [PDF](https://drive.google.com/file/d/1-KNE87JeAyAe9DxVrrvyU-B1FemJNxPn/view?usp=sharing) | Drive tạo 17:36:39, sửa 17:36:52 |
| Bình Phước 21/11, giải ba thứ hai | `09268` · 16:40:40 | [`09269` · 11K3-N26](https://xosobinhphuoc.vn/ket-qua-xo-so/ket-qua-ngay-21-11-2026-336431) · [ảnh gốc](https://storage-vnportal.vnpt.vn/bpc-xoso/3187/thuvienanh/11K3-N26.jpg) | Last-Modified 16:42:56 |
| Bình Định 17/12, đặc biệt | `443427` · 17:30:01 | [`443472` · 26BK3T12](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-17-12-2026/) · [PDF](https://drive.google.com/file/d/1ZwnX7s-dXs0zCFBTAis51mdPpsYJHu-B/view?usp=sharing) | Drive tạo 17:36:47, sửa 17:37:02 |

**Ba chênh lệch có thật trong bản lưu WebApp.** Riêng 17/12, số 443427 cũng có trong DB nên không thể quy toàn bộ lỗi cho khâu chép báo cáo V11381. Dấu thời gian tệp công bố đều sau giờ tạo dòng kết quả. Chưa có bằng chứng về thời điểm công bố đầu tiên, nội dung chính xác của trang thu thập tại giây nhập hoặc ai đã sửa dữ liệu. Giữ cả bản cũ và nguồn đối chiếu. Không tự thay số hay sửa điểm. Khuyến nghị chưa dùng ba trường này làm chuẩn nghiệm thu học và chấm.

## Phản hồi nhanh sáu mục

| Mã | Đã kiểm | Giới hạn |
|---|---|---|
| G3 | Ngày 19/12, cặp ACTIVE v2 của WebApp ở MN **94–00**, MT **47–28**, MB **03–10**. Giờ tạo lần lượt 05:16:02, 16:40:50, 17:32:13. | Đây là bản lưu. Không có biên nhận giao nguyên cặp trong bằng chứng đã kiểm. 20/12 còn thiếu ngày hoàn chỉnh. |
| H1 | T10 ghi số chính 94, 47, 03 lúc 15:40, 16:55, 17:55 trước hạn 15:45, 16:58, 17:58. Ngày 19/12 dòng đài MN cuối tạo lúc 16:39:41, MT lúc 17:31:03, MB lúc 18:31:03. | Giờ ghi đài không xác nhận thời điểm từng tác vụ đọc đủ dữ liệu. |
| A3 | Đối chiếu ba bản phát hành ở trên với lottery_results, đúng ngày, đài, tên giải và vị trí. | Chưa đủ để quy nguyên nhân cho nguồn cụ thể. |
| B1 | Ngày 19/12, mỗi miền có 11 dòng dự đoán, bảng tổng ghi 10 model. Cổng BT/WR ở MN 15/30, MT 14/28, MB 0/0. | Không lấy số dòng thay số nguồn độc lập. |
| B4 | main.py 10678–10690 chỉ lưu mười số đứng đầu, tối đa tám thành phần mỗi số. MB lưu chín tên ở phần chi tiết, tổng đếm mười. | Hai số RF không nằm trong mười số. Không được đọc việc vắng dòng chi tiết thành bị loại. |
| C3 | combo_super.py 1444–1509, 1550–1595 lựa theo tên model có phản hồi và gom theo khóa model. | Khóa model không chứng minh độc lập nguồn, cũng không chứng minh đã khử mọi số lặp trong từng phiếu. |

Kiểm lại bằng cách đọc các cột date, region, station, prizes_json, created_at của lottery_results. Với G3/B1/B4 dùng final_bundles trạng thái ACTIVE, source_predictions_json và predictions của ngày đích. H1 dùng scheduler_logs job t10_chot với giờ UTC cộng 7. Không có quyền suy nội dung thực giao từ bản ACTIVE.

## Ghi nhận H0184 và H0189

Theo H0184, ngày 19/12 Hermes đã lưu MN 57–12, MT 87–49, MB 04–19. Hai số phụ MT và MB trong H0154 §1 thuộc ngày trước. Xiên hai MT là 87–80 nên không được chép cặp chính sang sản phẩm xiên. H0184 giải thích mâu thuẫn đã hỏi ở H0159-CC. Xác nhận này dựa trên hồ sơ được chuyển, không xác minh thiết bị người nhận. D/E đã tách khỏi vận hành theo RL-136, RL-142. Giữ ngày 17 ở nhóm thử và chưa chấm 20/12.

TanPhatAI cần làm: theo dõi A3 và liên kết đúng H0186 với phản hồi H0160-CC. Không cấp quyền sửa nguồn hoặc triển khai.
