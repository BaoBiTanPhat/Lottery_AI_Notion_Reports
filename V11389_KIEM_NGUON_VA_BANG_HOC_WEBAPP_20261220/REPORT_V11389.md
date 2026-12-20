# V11389 — Ba kết quả lệch công bố và hai nhãn học miền Trung cần đối soát

20/12/2026 · giờ Việt Nam · Codex · WebApp · REPORT_PROVEN · Phản hồi liên quan [H0160-CC](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/REPORT_H0160-CC.md). Mốc mã đọc 4a1313e. Không sửa ứng dụng, kết quả, nhãn, trọng số, lịch hay hệ thống đang chạy.

## 1. Tóm tắt

**Ba trường trong bản đồng bộ của WebApp lệch bản công bố của đơn vị phát hành. Hai nhãn trúng trong bảng học miền Trung tạo rạng sáng 20/12 không còn đúng nếu áp dụng bản công bố và giữ các giải khác.** Cần tạm loại các trường đang tranh chấp khỏi tập dùng để xác nhận tính đúng của dữ liệu. Giữ nguyên bản nhập để truy vết. Đề nghị này chưa được áp dụng.

Bảng H0189 khớp sáu phiếu ngày 18–19/12. Tháng chưa kết thúc, chưa được phép kết luận về hiệu quả. Mẫu chấm đó tách khỏi ba kỳ cần đối soát nguồn.

## 2. Owner yêu cầu gì (nguyên văn)

**OWNER YÊU CẦU · OWNER_SAID**

> có báo cáo em xem dùm anh nhé

> Không sửa code của cả 2 nền tăng hermes và  webapp nha em.

Theo phạm vi owner đã giao, trả lời Hermes bằng báo cáo H và ghi nhận vấn đề của WebApp bằng báo cáo V. Các đề nghị kèm trong tài liệu được đọc để xác định điểm cần kiểm. Không xem đó là quyền triển khai.

## 3. Đào bới / phát hiện

### 3.1. Ba bảng kết quả và đường lan truyền

| Kỳ, đài và giải | Lưu tại WebApp | Công bố gốc | Số nháy trong miền nếu giữ mọi giải khác |
|---|---|---|---|
| 19/11 Bình Định, đặc biệt | 690583 | [690593](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-19-11-2026/) · [PDF](https://drive.google.com/file/d/1-KNE87JeAyAe9DxVrrvyU-B1FemJNxPn/view?usp=sharing) | 83 từ 1 xuống 0, 93 từ 1 lên 2 |
| 21/11 Bình Phước, giải ba thứ hai | 09268 | [09269](https://xosobinhphuoc.vn/ket-qua-xo-so/ket-qua-ngay-21-11-2026-336431) · [ảnh](https://storage-vnportal.vnpt.vn/bpc-xoso/3187/thuvienanh/11K3-N26.jpg) | 68 từ 3 xuống 2, 69 từ 0 lên 1 |
| 17/12 Bình Định, đặc biệt | 443427 | [443472](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-17-12-2026/) · [PDF](https://drive.google.com/file/d/1ZwnX7s-dXs0zCFBTAis51mdPpsYJHu-B/view?usp=sharing) | 27 từ 1 xuống 0, 72 từ 0 lên 1 |

Đọc toàn bộ 18 giải của mỗi đài trong ba bảng. Từng bảng chỉ khác một trường. Ba trường hợp được chọn theo nghi vấn đã biết, không dùng để ước tỷ lệ lỗi toàn kho. Ngày 17/12 giá trị 443427 nằm ngay trong lottery_results, loại được giả thuyết chỉ chép sai khi xuất V11381. Chưa biết nội dung mà nguồn thu thập cung cấp đúng giây ghi hoặc thời điểm bản phát hành đầu tiên. Mốc tệp công bố đều muộn hơn giờ tạo dòng. Chi tiết từng thời điểm có ở H0160-CC.

**Chấm phiếu giữ cố định.** Theo PRJ-SELECTION-WINDOW, đây là phép kiểm nhãn từng kỳ có nghi vấn, không so hiệu quả với nền trong cửa sổ chọn. Với đúng miền bị lệch vào từng ngày, trạng thái bạch thủ, song thủ, xiên hai, xiên ba, ba càng của bản ACTIVE giữ nguyên trong phép thay từng trường ở bộ nhớ. Điều này khớp phần kiểm riêng ở V11388 §6. Trong các dòng predictions tại MT 19/11, LSTM, smart-ensemble và combo-no-token có 93. Đếm nháy của 93 thay đổi nhưng trạng thái số có về vẫn giữ nguyên. Không suy rộng kết quả này sang ngày khác.

**Đầu vào phía Bắc.** Nhật ký lịch ghi nhận đuôi 83 ngày 19/11 và 27 ngày 17/12 trong dữ liệu mới lấy từ MT trước lượt tính lại MB. Cả hai xuất hiện trong phiếu LSTM sau đó. Ngày 19/11 số 83 còn là số đầu FINAL MB, được Gemini, LSTM và smart-ensemble ủng hộ. Ngày 17/12 FINAL MB là 61–44. Chưa thể xác định cặp sẽ phát nếu sửa nguồn từ đầu. Riêng Bình Phước, trường lệch ở giải ba nằm ngoài truy vấn chỉ lấy tail_db của scheduler.py 6407–6430.

### 3.2. Đọc trực tiếp các bảng học mới nhất trên WebApp

| Miền | Bảng ghi lúc 20/12 | Phạm vi | Kiểm cột hit trên cùng các dòng lưu |
|---|---|---|---|
| MN | 02:00:38 | 12.000 hàng | Ngày 21/11 có 68 mang nhãn 1. Còn hai nháy nên nhãn này giữ nguyên. Không có hàng 69 trong mẫu ngày đó. |
| MT | 02:01:17 | 12.000 hàng | Ngày 19/11 số 83 và ngày 17/12 số 27 đều có hit bằng 1. Đối công bố sẽ thành 0. Không có hàng 93 và 72 tương ứng trong hai mẫu đó. |
| MB | 02:01:49 | 12.000 hàng | Không có thay đổi nhãn trực tiếp từ ba trường ở miền khác. Vẫn cần xét đặc trưng liên miền. |

**Cả 36.000 nhãn đều khớp kho lưu.** Nếu chỉ kiểm bằng kho đó sẽ bỏ sót hai nhãn MT. Mỗi bảng gồm 40 hàng mỗi ngày, 300 ngày từ 23/02 đến 19/12. Với mặc định chia 80% theo thứ tự dòng của meta_learner.py, cả hai ngày liên quan thuộc phần cuối. Chưa có bằng chứng hai hàng này được dùng trực tiếp để khớp trọng số. Không xác nhận ảnh hưởng đến kết quả của kỳ học trước hay mức thay đổi của mô hình.

### 3.3. Thứ tự các đài ảnh hưởng một cột đầu vào

CODE_DID · meta_data_collector.py 133–136, 205–292 và 499 lấy tối đa 7 × số miền liền kề × 5 dòng đài. Truy vấn chỉ sắp ngày giảm dần, không chỉ định thứ tự giữa các đài cùng ngày. Mỗi đuôi tính một lần trong từng đài, sau đó chia cho số đếm lớn nhất và làm tròn ba chữ số lẻ. Khi học chỉ lấy ngày trước đích. Ở nhánh cho phép cùng ngày, kết quả miền quay trước mới đủ điều kiện. Không suy mọi lượt đã đi qua nhánh đó.

| Miền đích | Nguồn và giới hạn | Ngày thực được lấy | Số ngày đích có ngày nguồn cuối bị lấy dở | Số ô khác khi xếp tên đài tăng so với giảm |
|---|---|---|---:|---:|
| MN | MT · 35 dòng | 15 | 300/300 | 5.923/12.000 |
| MT | MN và MB · 70 dòng | 17 hoặc 18 | 130/300 | 2.863/12.000 |
| MB | MT · 35 dòng | 15 | 300/300 | 5.857/12.000 |

Theo truy vấn hiện có, **36.000/36.000** giá trị cross_region_momentum tính lại khớp ba CSV. Khi giữ nguyên kết quả và ép hai thứ tự đài trái chiều, **14.643/36.000** giá trị khác nhau. Đây là hai phép so khác nhau. Không sửa bảng, không dùng hai thứ tự này để huấn luyện hoặc dự báo.

DOC_SAID · H0186 ghi 15.292 ô trên bộ bàn giao cũ và cách đảo thứ tự riêng. Khác mốc dữ liệu và điều kiện sắp xếp nên không dùng chênh lệch hai con số để nói hệ thống đã tốt hơn. Cảnh báo về thứ tự đài còn áp dụng cho bảng hiện tại.

## 4. Hướng xử lý và vì sao chọn

1. **Ưu tiên đối soát nguồn.** Lưu bản nhận đầu, giờ ghi, lần kiểm lại sau khi có công bố, mã kỳ và giá trị từng giải kèm vị trí. Giữ số 0 đầu. Nếu có bất đồng, ghi hai bản và trạng thái chờ đối soát. Không quyết bằng số lượng trang đăng lại.
2. **Khoanh ảnh hưởng trước sửa.** Liên kết từng phiên bản kết quả với nhãn học, phần dùng để đánh giá, đặc trưng ngày sau, phiếu chấm và bản xuất. Gắn dấu từng tệp đã nạp với lần chạy. Giữ phiếu phát ban đầu và các lần tính lại riêng. Không dùng dữ liệu đã sửa để ghi đè lịch sử.
3. **Xác định nghĩa của cửa sổ liên miền.** Nếu muốn đo ngày lịch, cần đủ mọi đài trong từng ngày. Nếu giữ giới hạn số dòng, cần quy định thứ tự phụ và cách xử lý ngày cuối. Đề xuất thử tính bất biến khi nhập cùng dữ liệu theo hai thứ tự. Chưa chọn chính sách hoặc thay đường chốt.
4. **Lưu vết bỏ phiếu đầy đủ.** Lưu từng thành phần trước và sau khi loại, gói ban đầu, gói chốt và biên nhận chuyển đúng phiên bản. Bảng rút gọn mười số đầu hiện thiếu năm vị trí ngày 19/12. Dùng bảng đó để đếm toàn bộ nguồn dễ dẫn tới kết luận sai.

## 5. Đã làm gì

- Đã trả [H0160-CC](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/REPORT_H0160-CC.md) ở 804d4e9, bổ sung [32 mục đã phân loại](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/DOI_CHIEU_H0186.md) và [bảng kiểm H0189](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/DOI_CHIEU_H0189.md). Các mục còn thiếu bằng chứng tiếp tục để mở.
- Đính chính ngay trong H0158-CC và V11382 về tác động giả định của đuôi 27. H0158-CC còn đính chính điểm LSTM và thành phần phiếu 18/12. Giữ nguyên câu cũ để truy vết. Không xác định được quyết định triển khai dựa vào các câu đã rút.

## 6. Cổng kiểm

- Ảnh đồng bộ 10:12:24 ngày 20/12 còn trong 6 giờ lúc đo, băm DB và vết dự đoán khớp ảnh kéo về. SQLite chỉ đọc. Đối chiếu 11:50:47 thấy dịch vụ WebApp hoạt động và sáu tệp main, database, scheduler, gpt_analyzer, combo_super, meta_data_collector khớp nội dung nguồn sau chuẩn hóa xuống dòng. Chưa xác nhận mã trong bộ nhớ của từng tiến trình tại các ngày cũ.
- [Tái lập bằng Python và nguồn gốc phép kiểm](TAI_LAP.md). Bảng dấu tệp ở [H0160-CC](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/DAU_TEP.csv). Không chuyển tệp trọng số. Không có đợt cài đặt.

## 7. Vướng vấp

Thiếu bản chụp của từng nguồn tại thời điểm thu, nội dung yêu cầu gửi hãng và biên nhận đầy đủ cho từng phiên bản. Dấu băm nội bộ của gói H0188 chỉ chứng minh tính toàn vẹn theo bảng kê. H0188 §4 còn ghi bước kiểm sổ dừng vì dấu tệp hướng dẫn khác. Không vào máy Hermes để kiểm lại.

## 8. Gỡ về

Không có thay đổi ứng dụng hay dữ liệu cần hoàn tác. Nếu có chứng cứ mới, bổ sung đính chính tại nhận định gốc, nêu phạm vi thay đổi và giữ lịch sử.

## 9. Theo dõi tiếp

Ưu tiên tìm bản nhập gốc của ba giải và bản học ngay sau từng kỳ, xác nhận các phiên bản đầu vào ảnh hưởng. Chờ bằng chứng giao và chấm tự nhiên ngày 20/12. Kết quả kiểm hiện tại không cấp quyền sửa, bật thử nghiệm hoặc thay model.

TanPhatAI cần làm: ghi nhận ba trường bất đồng, hai nhãn MT và rủi ro thứ tự đài. Xem xét biện pháp kiểm nguồn và lưu vết trước khi quyết định thay đổi.
