# V11384 — Webapp có thể truy lại những gì từ phiếu chốt và lịch học?

20/12/2026 · Codex · Webapp · AUDIT chỉ đọc · REPORT_PROVEN. Đối chiếu mã 3c11a9d, bản đồng bộ 19/12 lúc 23:38:11 giờ VN và báo cáo công khai. [Phản hồi riêng cho Hermes](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/REPORT_H0159-CC.md) có bảng điểm, dữ liệu và dẫn chiếu từng dòng mã.

## 1. Tóm tắt

**Ưu tiên lưu riêng bản đã phát và nguồn kết quả.** Có thể giải thích vì sao TOTAL chọn từng số từ bảng điểm lưu, nhưng giờ tạo không đủ chứng minh nội dung lúc phát nếu cùng bản ghi bị cập nhật. Có hai rủi ro khác cần theo dõi ở điều kiện đủ mẫu smart-ensemble và cách chuẩn hoá dữ liệu đánh giá LSTM. Không thay đổi ứng dụng, số, dịch vụ, dữ liệu nghiệp vụ hoặc lịch của hai hệ thống.

## 2. Owner yêu cầu gì (nguyên văn)

OWNER YÊU CẦU · OWNER_SAID · 20/12/2026 khoảng 00:42 VN theo thời điểm đầu phiên, không có dấu giờ gửi chính xác.

> chú ý Vai trò của em đối với nền tảng hermes nha em, chỉ phân tích tra soát, kiểm tra báo cáo, đọc báo cáo và xử lý trả lời , hỗ trợ cho giải đáp các vấn đề mà agent hermes cần , phân tích đánh giá trả lời. Đồng thời dựa vào các yêu cầu đó đã kiểm tra hệ thống , audit  hệ thống trả lời cho agent hermes qua báo cáo githubs số hiệu là H, thì đồng thời mình cũng có nhận định hệ thống mà mình kiểm tra có vấn đè gi không ? ghi nhận đề xuất cải tiến cho tương lai với dự án webapp mà em trực tiếp xử lý em các báo cáo này gửi lên githubs với số hiệu V nha em . em thường trực tra soát để kiểm tra , phân tích, ghi nhận và phản hồi kịp thời nha em anh đi ngủ đây , phối hợp nhịp nhàng nha em em. Không sửa code của cả 2 nền tăng hermes và  webapp nha em. làm đúng vai trò dùm anh

## 3. Đào bới / phát hiện

### Phiếu chốt, nguồn và dấu thời gian

- Đối chiếu [B4](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/B4.csv) với final_bundles ACTIVE ngày 17/12. MB lưu 61 đứng đầu, 44 đứng thứ hai. Nguồn câu hỏi H0156 ghi BT 44. Chưa xác định bên hỏi đọc cột khác, bản khác hay bản tính lại. Không thấy bằng chứng webapp chốt sai thứ hạng.
- So sánh H0154 và H0158 ngày 19/12 phát hiện hai cặp MT, MB khác số phụ và mô tả đồng thuận không khớp bảng từng model. Đây là khác biệt giữa báo cáo của Hermes. Chưa xác minh trên máy Hermes. Bài học cho webapp là phải nối mỗi bản chấm với đúng bản phát.
- [Chấm lại 21/10–19/12](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/G3.csv) trên 180 miền–ngày đủ số đài và giải theo lịch. Tất cả trạng thái trúng BT và trúng đủ hai số của TOTAL khớp giải lưu. Không kiểm độc lập nguồn xổ. Loại 13 dòng model trống, tách 5 lượt dự phòng. Một model dự đoán một số vẫn có mẫu BT, không tính là trượt cặp. Kết quả mang tính mô tả, chưa được phép kết luận về lợi thế. Một số nguồn gộp cùng phụ thuộc model gốc.
- Theo V11382 và V11383, nguồn đơn và thiếu lịch sử sửa vẫn là vấn đề cần theo dõi trong FU-539. Ở scheduler.py 1456–1467, cờ đã xác minh ngăn một nhánh cào lại. Không suy rằng cờ này chặn mọi đường ghi. Phần đối chiếu cách ly provider, chờ đủ đài và bổ sung nằm tại H1–H4.

### Đủ mẫu và nguy cơ lệch khi đánh giá

- **CODE_DID** · scheduler.py 3108–3115 dùng điều kiện có ít nhất một ứng viên với bt_hits + total ≥ 5. database.py 3413–3425 cho thấy trúng đã nằm trong total. Ba lượt có hai lần trúng qua điều kiện dù chỉ có ba lượt. Điều kiện mở cho cả nhóm, không bắt từng model có đủ mẫu.
- **Kiểm tác động** · với bốn model ML trên 60 ngày, truy ngược 30 ngày liền trước mỗi ngày đích được 720 tổ hợp model–miền–ngày, mỗi tổ hợp có 30 dòng đã chấm trong bản hiện tại. Không thấy trường hợp sát ngưỡng trong phạm vi đó. Chưa phục dựng trạng thái đúng từng giây, chưa có bằng chứng lỗi này đổi phiếu đã phát. smart-ml dùng cặp cố định. combo-super xét n riêng nên không gộp ba cơ chế.
- **CODE_DID** · lstm_data_builder.py 346–348 dùng trung bình và độ lệch chuẩn toàn tập trước khi lstm_model.py 82–86 chia thời gian. Rủi ro đã nêu ở các phiên trước. Không suy ra AUC bị phồng hay số thật bị ảnh hưởng. Meta/XGB/RF fit scaler trên train. Khi phát lại, hàm trọng số dùng vn_now nên phải kiểm mốc độc lập. H0159-CC C1–G4 ghi chi tiết điều kiện chấm, nhánh luật tắt, trần MB, ngưỡng phán quyết và đặc trưng.

### Mốc lịch sử và độ phủ

- **DOC_SAID và nhật ký** · [A1](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/A1.csv) có vết 14/30 ô, 5 ô có băm. [A2](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/A2.csv) ghi ngày đích đầu tiên của PB-22.0 là 04/12, sau mốc mã ngày 03/12. Không kiểm được từng câu bằng băm.
- Cùng nhãn PB-20.1 không xác nhận cùng phiếu MB tháng 9–11. Nhật ký dự phòng còn ghi học lại trong giai đoạn lịch Chủ nhật gặp sự cố. Đã thêm đính chính tại H0158-CC và V11382, giữ nguyên văn cũ và ghi tác động đến quyết định. Không chỉnh báo cáo Hermes.

## 4. Hướng xử lý và vì sao chọn

| Ưu tiên đề xuất | Việc để xem xét khi được duyệt | Cách nghiệm thu |
|---|---|---|
| 1 | Gắn mã bản phát, giờ phát, băm nội dung và dấu nguồn kết quả với từng bản chấm. Lưu lịch sử đính chính riêng. | Thay số phụ trong bản tính lại, phiếu phát cũ và điểm theo phiếu cũ vẫn truy được. Đánh dấu khi chỉ có một nguồn. |
| 2 | Thống nhất định nghĩa đủ mẫu cho smart-ensemble, tách số lượt có câu trả lời và số trúng. | Kiểm 3 lượt trúng 2, 4 lượt trúng 1, 5 lượt trúng 0 và nhóm chỉ một model đủ. Chốt rõ điều kiện theo nhóm hay từng model trước khi sửa. |
| 3 | Ghi mốc dữ liệu huấn luyện và chỉ fit chuẩn hoá bằng tập học trong đánh giá LSTM. | Thay dữ liệu tập kiểm không được làm đổi tham số chuẩn hoá tập học. Tách lịch chính và dự phòng khi báo tuổi model. |
| 4 | Ghi ngày hiệu lực, phiên bản, băm từng lớp prompt và mã lượt. | Tra được phiên bản theo ngày đích, phân biệt vắng vết với vắng băm. Không công khai nội dung nhạy cảm. |

## 5. Đã làm gì

Đọc các báo cáo mới sau H0158-CC, kiểm mã và bản đồng bộ chỉ đọc, chấm lại, truy điểm, kiểm lịch sử, lập H0159-CC và báo cáo này. Đã phân biệt hai thư mục H0156 trùng số. Chỉ ghi tài liệu, mục lục H và bằng chứng kiểm toán.

## 6. Cổng kiểm

Manifest ok và dưới 6 giờ khi đo. SHA-256 của DB và trace khớp bản đóng và bản kéo về. SQLite mở mode=ro, immutable và query_only. [Phép kiểm tái lập](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/KIEM_TRA.md) lưu trong tài liệu. Sổ quyết định không báo trôi ở các phép kiểm máy. Không có lần cài, không áp dụng phiếu cài. Cổng báo cáo toàn kho và riêng phiên phải đọc riêng. Kết quả sau đẩy ghi trong biên bản phiên.

## 7. Vướng vấp

Không có bản phát Hermes để phân xử. Bản ACTIVE có thể được cập nhật. Không có nguyên văn lịch sử prompt. Lần đọc đầu gặp phiếu rỗng, đã tách khỏi mẫu và tính lại. Không dùng ngày commit thay ngày dự đoán, không dùng kết quả trên bản sao để tuyên bố đã xác minh máy đang chạy.

## 8. Gỡ về

Không có thay đổi runtime cần gỡ. Nếu phát hiện số sai, đính chính tại mục gốc kèm truy vấn và quyết định liên quan. Giữ nguyên lịch sử.

## 9. Theo dõi tiếp

- Hermes xác nhận bản phát MT/MB ngày 19/12 và bộ phiếu dùng cho D/E. Chờ phản hồi bằng báo cáo công khai.
- Webapp chờ owner quyết định các đề xuất trên, FU-493 học lại an toàn quá hạn 19/12 và FU-539 nguồn kết quả. Không tự mở thử nghiệm hoặc đổi lịch.
- Các mục khác đầu phiên giữ nguyên. FU-496 chờ nghiệm thu giao diện, FU-501 chờ lượt G6, FU-183 chờ quan sát, FU-463 đang hoãn. Không đặt thêm hạn hoặc tự đóng mục.

TanPhatAI cần làm: theo dõi phản hồi về bản phát ngày 19/12 và đối chiếu sổ tương tác V11384. Giữ FU-493 và FU-539 chờ owner. Không thay đổi mã hay vận hành.
