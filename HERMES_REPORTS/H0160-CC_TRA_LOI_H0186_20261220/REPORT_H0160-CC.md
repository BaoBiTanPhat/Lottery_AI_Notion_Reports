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

## Bổ sung kiểm tra G3, H1, B1 và B4

[Phiếu và điểm webapp](PHIEU_WEBAPP.csv) · [Đối chiếu 32 mục](DOI_CHIEU_H0186.md) · [Dấu tệp đang có trên máy WebApp](DAU_TEP.csv) · [Kiểm nguồn, cột học và cách tái lập](../../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/REPORT_V11389.md) · [Chấm lại bảng H0189 trên bản đọc](DOI_CHIEU_H0189.md).

### Ngày 19/12 · thứ Bảy · giờ Việt Nam

| Miền | Đài có kết quả trong ngày | Mốc của phiếu còn lưu | Bản ACTIVE v2 và lượt chốt T10 | Hạn |
|---|---|---|---|---|
| MN | TP. HCM, Bình Phước, Hậu Giang, Long An | Nhóm máy và ghép lúc 05:00:07–10. AI và Combo Super 05:16:01–02. | 94–00 lúc 05:16:02. T10 ghi 94 lúc 15:40. | 15:45 |
| MT | Đà Nẵng, Quảng Ngãi, Đắk Nông | Nhóm máy và ghép 05:00:02–05. Đài MN cuối tạo 16:39:41. AI và Combo Super 16:40:49–50. | 47–28 lúc 16:40:50. T10 ghi 47 lúc 16:55. | 16:58 |
| MB | Nam Định | Bảy phiếu cập nhật sau MT từ 17:31:05 đến 17:31:10. AI và Combo Super 17:32:12–13. | 03–10 lúc 17:32:13. T10 ghi 03 lúc 17:55. | 17:58 |

Số giờ trong CSV là giờ tạo dòng, kiểm theo từng nguồn, có thể sau lúc gọi. Mốc đề cập đài đã lưu, chưa có bản kê đài dự kiến kèm từng yêu cầu hoặc biên nhận phát đầy đủ. Các phiếu ghi sáng sớm chưa thể dựa trên kết quả MN, MT cùng ngày. Mốc cuối của đài MT là 17:31:03, MB 18:31:03. Chưa chứng minh lần sửa muộn nào. Mỗi miền chỉ thấy một dòng gói trong final_bundles ngày 19. Chưa biết nguyên cặp từng phiên bản trước và nội dung trên máy khách.

**MB có ba mốc truy được từ scheduler_logs và predictions.** Cột đầu là ảnh trước khi tính lại sau MN, cột giữa là ảnh trước lượt sau MT. Lượt đầu tiên của ngày không nhất thiết trùng ảnh thứ nhất. Bảy dòng cuối thuộc nhánh chạy lại, không gộp với phiếu ban đầu để đo chất lượng.

| Nguồn | 16:39:42 | 17:31:04 | Sau MT |
|---|---|---|---|
| combo-no-token | 84–77 | 84–77 | 02–77 |
| LSTM | 75–22 | 90–36 | 15–41 |
| meta-learning | 02–77 | 02–77 | 50–85 |
| random-forest | 77–34 | 77–34 | 77–34 |
| smart-ensemble | 02–84 | 02–84 | 02–03 |
| smart-ml | 20–84 | 20–84 | 20–10 |
| xgboost | 02–20 | 02–20 | 10–02 |

### Cách đọc PHIEU_WEBAPP.csv

- Đọc cột số dưới dạng văn bản để giữ số 0 đầu. Mỗi hàng là một ngày, miền, tên model. Các cột từ ngày đầu cửa sổ đến rates_match mô tả lịch sử được dùng để cân phiếu. Các cột sau đó mô tả bản ngày đích. Ba ngày 17–19/12 để kiểm đường tính. Riêng 17/12 không tính vào bảng H0189.
- Đếm 30 ngày trước ngày đích, lọc status WIN, PARTIAL và LOSE. Dùng ngày của kết quả, kiểm verified_at trước giờ tạo phiếu hiện tại. Tất cả 108 hàng đối chiếu trùng tử số và mẫu BT, tỷ lệ BT và WR đã lưu. Đối với WR, tỷ lệ được lưu đến một chữ số lẻ, không thấy tử số gốc riêng trong gói. Tử WR tính lại bằng WIN cộng nửa PARTIAL. Tử BT là số đầu xuất hiện trong hit_numbers. Mẫu n gồm cả phiếu rỗng đã có nhãn. Cửa sổ ngày 19 có lần lượt 1, 5, 3 dòng rỗng ở MN, MT, MB khi cộng tất cả tên model. Cột rerun đếm riêng lượt tính lại trong mẫu của hệ thống. Đây là kiểm cách cân thực tế, không dùng mẫu này để suy khả năng chọn lần đầu.
- Ngày 19, mỗi miền có 11 phiếu lưu, đều có số và đúng hạn. Combo không token ngoài danh sách biểu quyết FINAL. Tên chỉ có lịch sử mang nhãn only_history, gồm Sonnet ở MN và GLM ở MT, MB. Không đủ căn cứ gọi đó là mất phiếu. Ngày 19 GPT-OSS ở MN và Opus ở MT, MB chỉ có một số. Không điền số phụ thay.
- Điểm vị trí bằng trọng số BT khi đủ 5 lượt, nếu thiếu lấy WR, nhân độ mạnh chia 10, hệ số nhãn, hệ số nhánh và hệ số vị trí. main.py 10135–10210. Dòng ngoài đội bỏ trống điểm. Cột raw tính lại từ trọng số đã lưu. Cột saved lấy từ score_breakdown. Chữ not_in_detail chỉ vị trí không hiện ở bảng rút gọn. Không dùng điểm tự tính như vết gốc.
- Ngày 19 lần lượt có 19, 19, 19 vị trí hợp lệ, ứng với 10, 12, 13 số phân biệt. Chi tiết lưu 19, 17, 16 vị trí. Năm vị trí thiếu là MT Combo Super và LSTM, MB Combo Super và hai vị trí RF. Tất cả điểm thành phần có vết khớp sai số làm tròn bốn chữ số lẻ. Tổng tính lại khớp từng số đã lưu trong bảng xếp hạng. Cặp đứng đầu khớp bản ACTIVE. Việc giao nguyên cặp vẫn để mở.

### A3 · đã tìm được vết sau khi nhập

| Ca | Vết trên WebApp | Giới hạn kết luận |
|---|---|---|
| Bình Định 19/11 | MT có đuôi đặc biệt 83. Nhánh MB nhận 83, 87, 08 lúc 17:30:15. LSTM từ 79–92 sang 83–87 lúc 17:30:19. Số 83 có phiếu LSTM, smart-ensemble và Gemini trong FINAL 83–45. Bảng học MT ngày 20/12 ghi 83 trúng. | Chưa có bản yêu cầu gửi hãng để xác định Gemini đã thấy gì. Không kết luận thay 83 sẽ đổi FINAL. |
| Bình Phước 21/11 | Dòng bị lệch ở giải ba. Nhánh chỉ lấy đặc biệt ngày đó ghi 02, 18, 25 lúc 16:40:56. Bảng học MN có 68 trúng. Toàn miền vẫn còn hai nháy 68 sau đối chiếu. | Không thấy hàng 69 ở ngày và miền ấy trong bảng học. Cột tần suất và các đường lấy mọi giải cần kiểm riêng. |
| Bình Định 17/12 | MT có đuôi 27. Nhánh MB nhận 27, 66, 37 lúc 17:30:01. LSTM từ 57–06 sang 27–37 lúc 17:30:06. FINAL 61–44. Bảng học MT ghi 27 trúng. | Chưa xác nhận nội dung gốc từng yêu cầu AI. Không có phép phát lại chứng minh cặp giả định 72–37. |

Hai hàng nhãn MT sẽ đổi thành trượt nếu giữ nguyên mọi giải còn lại và tập dòng. Không ghi lại bảng. Cả ba kỳ tại đúng miền phát hiện đều giữ nguyên trạng thái năm sản phẩm FINAL khi giữ phiếu cố định. Không suy điều này cho lần dự đoán khác. Xem V11389 §3 và phụ lục tái lập.

### C3 · trước và sau bộ đếm Combo Super

combo_super.py 1289–1346 bỏ shadow, trễ và rỗng, chọn theo khóa model. Một khóa được gán lại sẽ giữ lần gán sau. Phần ML nối phần xếp sau khi loại số đã có ở cặp chính. Việc tạo từ điển xác suất không loại mọi giá trị lặp trong danh sách. Phần AI thêm số ba khi phù hợp và chưa có trong cặp. Đo tiếp các trường nguon_chinh_thuc, ml_models_actual, ai_models, number_voters. Không suy tính độc lập từ số khóa.

| Ngày 19 | Ba nguồn lưu | Vị trí đầu vào / số khác nhau | Lượt ghi ở number_voters / số khác nhau |
|---|---|---|---|
| MN | LSTM, Gemini, GPT-OSS | 13 / 13 | 10 / 10 |
| MT | meta-learning, Opus, GPT-OSS | 8 / 7 | 8 / 7 |
| MB | LSTM, GPT-OSS, Gemini | 14 / 12 | 11 / 10 |

Trong 53 ô có liên kết nguồn từ 14/09 đến 19/12, 159 danh sách nguồn không lặp số trong cùng danh sách. Không thấy tên model lặp trong cùng danh sách bỏ phiếu cho một số. Hai nguồn khác nhau cùng ủng hộ một số là trường hợp riêng. Không thấy vết đầy đủ trước chuẩn hóa, không xác nhận điều này cho các ô không có liên kết. Chưa đủ dữ liệu 20/12, không đưa số chưa chấm vào đây.

TanPhatAI cần làm: gắn H0160-CC với H0186 cập nhật, ưu tiên đối chiếu hai nhãn MT và nguồn A3. Giữ nguyên phiếu và lịch sử đến khi có quyết định riêng.
