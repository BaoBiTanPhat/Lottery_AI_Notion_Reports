# H0160-CC · Tình trạng 32 mục H0186

Mốc mã 4a1313e, ảnh đồng bộ kết thúc 10:12:24 ngày 20/12/2026, giờ Việt Nam. Đây là bảng đối chiếu chứng cứ. “Còn mở” chỉ phần chưa xác minh. H0188 là tài liệu bàn giao. H0183 và H0187 mô tả hai mốc xử lý và thử riêng của Hermes. Không lấy số ca thử làm số sự cố đang chạy. Không có đề nghị cấp quyền vận hành.

[H0160-CC](REPORT_H0160-CC.md) · [Phiếu chi tiết](PHIEU_WEBAPP.csv) · [Kiểm bảng ngày](DOI_CHIEU_H0189.md) · [V11389](../../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/REPORT_V11389.md) · [Tái lập](../../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/TAI_LAP.md) · [H0159-CC](../H0159-CC_TRA_LOI_H0156_DOT2_20261220/REPORT_H0159-CC.md).

## Sáu mục P0

| Mã | Bằng chứng mới | Còn mở |
|---|---|---|
| G3 | H0160-CC và PHIEU_WEBAPP.csv có 33 dòng dự đoán thực của 19/12, ba hàng bổ sung chỉ có lịch sử. Ghi riêng hai ảnh trước lượt tính lại MB. | Biên nhận giao nguyên cặp, gói ban đầu chưa có bản lưu và các kỳ 20/12 chưa hoàn tất. |
| H1 | Ngày, thứ, đài, thời gian ảnh, tạo phiếu, T10, hạn và xác minh kết quả được tách ra. | Từng yêu cầu thiếu dấu lúc nhận đủ đài và nội dung giao. |
| A3 | Ba công bố gốc, ba bản lưu, hai dấu truyền vào lượt MB, hai nhãn MT lệch. V11389 §3. | Chưa có bản thô ban đầu tại giây nhập, lần sửa nguồn, bản gửi hãng và tập học ngay sau từng sự kiện. |
| B1 | 108 tổ hợp ngày, miền, tên model trong 17–19/12. Cột from đến rates_match cho biết mẫu ghi, hàng rỗng, thời điểm đã biết, số WIN, PARTIAL và tử BT. | Chưa có danh sách dòng bản gốc gắn bất biến vào từng lần cân. |
| B4 | Khớp điểm từng vị trí có vết và số đứng đầu. Sáu vị trí ngoài chi tiết trong ba ngày, một ở MB ngày 18 và năm ở MT, MB ngày 19. | Điểm tự tính ngoài bảng chi tiết không thay vết thật. |
| C3 | combo_super.py 1289–1346, 1578–1595. Đối chiếu 53 ô có liên kết qua 19/12. Không phát hiện trùng nội bộ trong danh sách đã lưu. | Không chứng minh trước chuẩn hóa hoặc các nhóm không có liên kết. |

## Mười bốn mục P1

| Mã | Kết quả và giới hạn |
|---|---|
| A1 | Vết ghi mốc, độ dài và dấu nội dung ở các lượt đủ trường. Không dùng băm suy ra văn bản, khối theo đài bị cắt hoặc thứ tự thực gửi. Giữ phạm vi H0159-CC. |
| A2 | gpt_analyzer.py 6089 và 6153 ghép phần hệ thống, dấu xuống dòng, chuỗi <<<USER>>>, dấu xuống dòng và phần người dùng. SHA-256 dùng UTF-8. Không bao trùm tham số hãng hay phần thêm sau khi băm. |
| C1 | Trong 285 ô từ 14/09 đến 17/12 có 47 ô với nguon_chinh_thuc. Phân theo MN 15, MT 16, MB 16. Chưa bổ sung được 238 ô cũ. Sáu ô 18–19 có liên kết. |
| C2 | Lấy max trừ min theo model_win_rates được lưu trong 53 ô liên kết. Có 49 trên 5 điểm, 4 dưới, 0 đúng 5. Ngày 19 lần lượt 5,2 / 18,9 / 8,4 điểm. combo_super.py 1628–1641 dùng 0,3 + 1,7 × (WR − min) / độ rộng khi trên 5, còn lại WR / 100, giới hạn 0,3–2. Không suy từ số lưu đã làm tròn sang dấu thực thi từng nhánh. |
| D2 | Giao chính xác ở bảng dưới. Khóa kiểm là models_used của smart-ensemble, cặp main_numbers của cả hai, cùng ngày và miền. |
| E1 | pattern_rules có 160 ID riêng đều tắt. MN 51, MT 49, MB 60. Đài chung 148, Bắc Ninh 9 và Hà Nội 3. Các hàng tắt không có phạm vi hoạt động. Chưa mở rộng kết luận sang kho luật khác. |
| F1 | database.py 2467–2473 chặn trên 6 tại đường lưu MB. 33 dòng MB ngày 17–19/12 có giá trị lớn nhất 6. Chưa xác minh mọi đường có thể ghi thẳng. |
| F2 | Độ mạnh lưu cuối và hệ số chia 10 có trong CSV. Không có ảnh trước điều chỉnh đủ từng phiếu. Độ mạnh không phải xác suất đã hiệu chỉnh. |
| G1 | [Dấu 18 tệp và ba bảng học](DAU_TEP.csv) có giờ VN và SHA-256. Ảnh tệp lúc 11:50:47, ngày 20/12. Không có biên nhận nạp từng tệp vào bộ nhớ của từng tiến trình. |
| G2 | 300 ngày liên tiếp từ 23/02 đến 19/12. Mỗi ngày 40 hàng mỗi miền. Với mặc định test_ratio 0,2 trong meta_learner.py 161–193, ranh giới suy theo thứ tự ngày là 20/10 và 21/10. Bộ chuẩn hóa nhánh đó khớp tập học. Phần LSTM dùng phần cuối chọn mốc, xem V11384. Không chứng nhận tập kiểm độc lập hay tham số lần chạy từ phép dựng này. |
| G4 | meta_data_collector.py 133–136, 205–292, 499. Có ngày trong tuần, đếm theo đài rồi gộp. Không có cột ID đài riêng trong 28 đặc trưng của ba bảng đã đọc. Tệp đã kiểm theo miền. Không loại trừ hiệu chỉnh ở nơi khác. V11389 §3 ghi phép đổi thứ tự. |
| I3 | training_history 20/12 ghi 4 dòng OK mỗi miền, tổng 12 từ 02:00:40 đến 02:03:32. Không dùng lỗi của một lịch để kết luận mọi lần học ngừng. |
| SP1 | Chín gói ACTIVE 17–19 đều ghi lo3_method là frequency_cooccurrence. database.py 4880–4900 xét ba chữ số cuối mọi giải dài ít nhất ba. Chưa phân tách được mốc đổi cách sinh trong toàn lịch sử. |
| SP2 | database.py 4901–4940 ưu tiên xét cùng đài khi có dữ liệu đài. Gặp nhánh thiếu đài cần kiểm riêng. Ngày 19/12 MN WebApp xiên ba N/A. MT Hermes xiên hai 87–80, cặp chính 87–49. Chấm từng sản phẩm thực lưu. |

### D2 · 14/09–17/12, cả hai đầu mút

| Miền | Số ô có cả hai | XGB và RF | Trùng bộ trên toàn mẫu | Giao | Giao cùng thứ tự |
|---|---:|---:|---:|---:|---:|
| MN | 95 | 20 | 22 | 19 | 19 |
| MT | 95 | 10 | 11 | 9 | 9 |
| MB | 95 | 6 | 16 | 6 | 6 |
| Tổng | 285 | 36 | 49 | 34 | 34 |

Cả 95 ô MB có bản tính lại trong cặp bản ghi, tách khỏi 190 ô của MN và MT. Không ghi nhận cờ trễ trong bảng này. Đây là đối chiếu quan hệ hai dòng lưu, không đánh giá năng lực chọn số. Trùng bộ xét không phân biệt thứ tự. Trùng bộ ngoài nhóm XGB và RF có 15 ô. Không suy nội dung phiên bản đầu từ phiên bản còn lại.

## Mười hai mục P2

| Mã | Kết quả và giới hạn |
|---|---|
| B2 | Theo ngày đích 01–19/12, MN giữ BT/WR 15/30, MT 14/28. MB 01/12 còn 12/26. Từ 02–19/12 cả 18 gói ghi 0/0. |
| B3 | main.py 10009–10032 đặt trần 13 riêng MT. 97 gói MT ngày 14/09–19/12 có trường lý do loại, không có max_voters_cap. Mức cao nhất ghi 11. Chưa thấy tác động thực của trần trong các gói đó. |
| C4 | Trong 53 ô có liên kết đều có AI. Chưa có số đếm đáng tin cậy cho nhánh rỗng trước khi ra gói. |
| D1 | Giữ phân tích điều kiện bt_hits + total tại V11384. Không lấy 5 làm số lượt tối thiểu của nhánh Smart. |
| E2 | Chưa có bằng chứng mới về thời điểm và từng lượt cộng thực từ BOOST_TABLE. Không bật cờ kiểm. |
| E3 | Cột liên miền được dùng ở tầng đặc trưng. Phép nhân điểm FINAL thấy các hệ số ở CSV. Không gán thêm hệ số trực tiếp chỉ vì tên xuất hiện trong thống kê. |
| F3 | CSV dùng độ mạnh sau lưu. Không có giá trị trước làm tròn đầy đủ để kết luận biên 0,56150. |
| H2 | Hai ảnh MB ngày 19/12 cùng cặp cuối và giờ tính lại có ở H0160-CC. Không dùng đó làm bằng chứng về toàn bộ lịch chạy bù. |
| H3 | Chưa đủ lịch sử đổi cờ của mọi đường ghi. Không thử mở cờ. |
| H4 | Đã đọc trạng thái hoạt động dịch vụ và mốc sổ học. Không dùng thay biên nhận thành công của từng nhà cung cấp. Không gọi hãng. |
| I1 | Không có thêm văn bản yêu cầu tháng 3 để xác minh. |
| I2 | Các trường model_count và thành phần khác nhau dù trùng nhãn phiên bản. Giữ đính chính tháng 10 của H0159-CC. Chưa có bản dựng cùng thành phần cho cả lịch sử. |

Không thấy bằng chứng đủ định danh và chi phí của JEV hoặc công cụ mang tên Prediction trong bộ đã kiểm để gán vai trò. Không đề nghị gọi thêm dịch vụ. Phần giao và chấm ngày 20/12 cùng đánh giá phương án truyền tin thuộc lượt kiểm tiếp theo khi có bằng chứng tự nhiên.
