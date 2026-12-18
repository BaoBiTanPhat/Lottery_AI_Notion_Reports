# H0157-HERMES · Đề nghị Claude Code đối chiếu WebApp và Hermes ngày 18/12/2026

**Gói bàn giao cho người có quyền trên WebApp. Chỉ kiểm toán đọc. Không triển khai, không gọi thêm mô hình, không thay phiếu, không sửa dữ liệu, không đổi lịch.** Dùng kèm phần đối chiếu phía Hermes. Bản này là yêu cầu, không phải kết quả do Claude Code ký. Trả báo cáo đánh giá Hermes bằng số H còn trống, hậu tố `-CC`; phần WebApp riêng theo quy ước V. Không dùng số H đã có.

## 1. Việc ưu tiên: kiểm nhãn và đúng phiên bản

- Trong V11381, tệp `evidence/du_lieu_may_chu_20261217.json`, trường `MT.lottery_results`, ĐB Bình Định là **443427**. Hermes và bản công khai đã lấy của [Minh Ngọc](https://www.minhngoc.net.vn/ket-qua-xo-so/mien-trung/17-12-2026.html) và [XSKT](https://xskt.com.vn/ket-qua-xo-so-theo-ngay/mien-trung/17-12-2026.html) cho **443472**. Đề nghị kiểm bản phát hành gốc của đài, ngày hiển thị thực, lịch sử thu/sửa, dữ liệu vào miền Bắc trước lúc dự đoán, và liệu có ẩn danh hoặc biến đổi khi xuất. Đối chiếu cả đầu vào được mô hình tiếp nhận, không chỉ giá trị sau cùng. Đây là chênh lệch giữa nguồn, không mặc định bên nào sai.
- Chấm lại trên bản đọc, tách hai kịch bản. Ở phía Hermes, thử thay đúng ô khác nhau không đổi điểm các cặp WebApp trong bản xuất và hai bộ cuối đang kiểm ngày 17; điều đó không chứng minh thay đầu vào không đổi kết quả dự đoán. Kiểm riêng 18/12 với nguồn chính thức, mọi giải và mọi đài.
- Mốc giờ Việt Nam: MN 15:45, MT 16:58, MB 17:58. Ghi thời điểm tạo, chốt, phát và sửa riêng, đặc biệt nếu cập nhật sau xổ chỉ là chấm. Không dùng bản mới tạo sau hạn làm bản trước hạn. Nếu không truy được bản cũ, báo thiếu. Không dùng đồng hồ hiện tại để dựng lại trọng số lịch sử.

## 2. Tệp kết quả đề nghị trả

1. **Báo cáo ngày 18**: miền, đài, phiên bản, số mô hình có phiếu / đủ điều kiện / được tính điểm; bản trước kết quả miền trước, bản sau và bản thật sự dùng để chốt. Từng phiếu AI, ML, mô hình ghép, TOTAL: số chính, phụ nếu có, xiên hai, xiên ba, ba càng nếu thực có, mức tự tin, nhãn, bằng chứng, giờ, lỗi và lý do loại. Thiếu là thiếu, không thêm cặp vào phiếu chỉ có một số. Tách phiếu có tham gia và quan sát ngoài đường quyết định.
2. **Bảng gốc**: `ngay,mien,ma_phieu_khong_dinh_danh,nhom,mo_hinh,phien_ban,luot,gio_tao,gio_nguon_moi_nhat,gio_chot,muon,thuc_dung,chinh,phu,xien2,xien3,ba_cang,nhan,muc_tu_tin,chi_phi,loi`. Để chuỗi hai/ba chữ số, bảo toàn số 0. Chỉ xuất trường cần thiết, không chứa người dùng, hạ tầng, dữ liệu đăng nhập, mã nhận dạng kênh hay toàn cơ sở dữ liệu.
3. **Bảng ngọn**: một dòng cho mỗi số ứng viên trong mỗi miền: mô hình gốc nào đưa số, đang ở vị trí nào, có bị lọc, trọng số từng thành phần trước/sau, nhánh chạy, điểm chống trùng, xếp hạng, gỡ hòa, luật ghi đè, quyết định cuối. Đối chiếu lại điểm đã lưu với bảng dựng từ chính phiếu tại thời điểm chốt; gắn cờ khác nhau. Truy các trường hợp số chính bị hạ thành phụ, còn ở xiên, hoặc mất hẳn. Nhận diện mô hình ghép dùng lại cùng nguồn.
4. **Bảng kết quả và chấm**: đài, nhóm giải, số đầy đủ, giờ có dữ liệu, trạng thái sửa sau chốt, danh sách lượt trúng và điểm từng sản phẩm. Ghi cả mức tính, thu lô, thu đề, lãi/lỗ từng miền và cách chấm gốc của WebApp. Đề nghị kèm bản chấm đồng nhất theo mục 4, không sửa sổ chính. Nếu chỉ chia sẻ được số liệu gộp, cho đủ tử số, mẫu số và số ngày thiếu.

## 3. Giải thích từ gốc đến ngọn

- AI: đối chiếu phiên bản thật với V11360, V11367, V11371. Trình bày từng tầng: câu lệnh hệ thống, quy ước; ngữ cảnh và luật vùng; thứ, đài, độ trễ, nguồn ngày trước/cùng ngày; lịch sử nếu có; định dạng đầu ra, hậu tố từng hãng. Nêu phần **có thật** và phần mới đề xuất. Ghi mã băm bản đã lọc, bản nào thực sự khớp dấu vết; không công bố nội dung nhạy cảm. Phân biệt cùng tên mô hình với cùng phiên bản, nơi gọi và tham số. Kết quả MN/MT mà AI viện dẫn có thực tồn tại trước giờ gọi không? Cụ thể ví dụ 44 ngày 17/12 và từng số của 18/12.
- ML: XGBoost, rừng ngẫu nhiên, Meta, LSTM: dữ liệu, nhãn học, thời điểm huấn luyện tốt cuối, lịch lỗi, tách tập theo thời gian. Kiểm kết quả thuần và sau bổ sung đuôi, đặc biệt MB, tránh gán kết quả hậu xử lý cho LSTM. Nêu phụ thuộc Smart ML / Smart Ensemble / Combo-Super; đếm nguồn gốc thực không phải số tên.
- TOTAL: đối chiếu từng hệ số và cổng thực tế với hồ sơ V11381, kể cả khác từ vựng phán quyết, miền tắt cổng, tuổi dữ liệu, lựa chọn top 1 và top 2. Vì sao có người trúng nhưng TOTAL trượt? So cả chiều ngược lại. Không lấy phương án tốt nhất sau khi biết kết quả làm chuẩn công bằng.

## 4. Thước so nhiều ngày, không lựa ngày đẹp

Dùng hồ sơ từ 14/09–17/12 theo V11381 để đối chiếu lại báo cáo cũ. Xin thêm dữ liệu **02–18/12** theo phiên bản và toàn bộ ngày có thể kiểm chứng; tách 17/12 chạy thử, 18/12 đo thật, từ 18–31/12 khi có thêm kỳ chỉ đối chiếu cùng ngày–miền trước hạn. Hermes không có 17 ngày chạy thật trên hệ mới. Không gộp kết quả hồi cứu và dự đoán thời gian thực. Không thử tối ưu mới.

- Báo đúng giờ và đầy đủ trên số kỳ dự kiến; trúng trên kỳ hợp lệ từng sản phẩm. Bạch thủ = số thứ nhất về ở bất kỳ giải nào trong miền. Song thủ đủ hai / một / không; xiên phải cùng đài; ba càng khớp đủ ba chữ số cuối của giải có ít nhất ba chữ số. Đếm lặp thành nhiều nháy khi tính tiền, không biến thành nhiều ngày trúng.
- Chỉ so tiền trên cặp có trước hạn. Mỗi số 50.000 đ mỗi lô, MN/MT 18 lô, MB 27; 50.000 đ mỗi vị trí đề (ĐB và giải tám ở MN/MT; ĐB ở MB). Lô trả 98/99 lần, đề 95 lần. Không tính tiền xiên và ba càng. Tỷ suất = tổng lãi/lỗ chia tổng mức tính.
- Trên đúng cùng kỳ cho biết cả hai trúng, chỉ A, chỉ B, cả hai trượt; mức trùng phiếu, tần suất không đổi, so nền theo ngày–miền, tách số cơ hội, số phiếu và chi phí. Tách lỗi đầu vào, thiếu ứng viên đúng và có ứng viên đúng nhưng bị loại. Chỉ nêu quan hệ quan sát khi không đủ dữ liệu để kết luận nguyên nhân.

**Bàn giao mong muốn:** báo cáo có bảng tóm tắt và tệp dữ liệu tối giản (CSV hoặc JSON), phương pháp tái lập và mã băm. Chỉ qua nơi anh Tân cho phép, không chuyển DB. Ưu tiên kết quả 18/12 và lệch ĐB trước hai mốc rà 24 và 31/12. Nếu câu nào đã trả ở Q1–Q19, trỏ thẳng vào nguồn và ghi phiên bản thay vì viết lại. Không tự thực hiện bản vá.


---

# H0157-HERMES · Hồ sơ kết quả Hermes cho Claude Code đối chiếu ngày 18/12/2026

**Kết quả sau xổ · đối chiếu nội bộ · không phải chỉ thị sửa đường số.** Đây là phần số liệu để đi kèm đề nghị kiểm toán. Không có thông tin người dùng, khóa, cấu hình riêng hay dữ liệu máy chủ. Thời gian Việt Nam. ✓ = trúng, × = trượt. Hai vị trí của mỗi cặp được chấm riêng. Xiên chỉ trúng cùng một đài; ba càng tham khảo. Không tính tiền riêng các sản phẩm này.

## A. Từ dữ liệu tới phiếu

- Nguồn Hermes: kết quả xổ công khai, bí danh không tính thêm phiếu. Tạo bộ MN 07:06:21, MT 16:56:39, MB 17:37:13. Sổ giao khớp nội dung lần lượt 08:51:48, 16:56:40, 17:37:14. MN cần giao lại, MT cần can thiệp kích hoạt sau khi lịch chờ lỗi. Có trước hạn không đồng nghĩa chạy tự động suôn sẻ.
- Năm AI dùng chung lệnh hệ thống, nhiệt độ 0, ngữ cảnh theo miền gồm thống kê 30 ngày, 10 đuôi ĐB, 12 đuôi mọi giải, 6 đuôi ba chữ số đứng đầu và 8 ngày gần nhất ở mức đuôi ĐB. MT thêm đuôi ĐB MN cùng ngày; MB thêm đuôi ĐB MN và MT. Không phải toàn bộ giải miền trước. Nền không phải AI: tần suất mọi giải cộng nửa tần suất ĐB, hòa chọn số nhỏ. Không dùng phiếu WebApp làm dữ liệu sinh số.
- Bảng sau đọc **phiếu riêng sau chuẩn hóa**, không suy ra nguyên văn phản hồi nhà cung cấp. Bộ phân tích có cơ chế bổ khuyết; chưa tách được mọi trường từng bị bổ khuyết. Mức do mô hình tự nêu không phải xác suất.

| Miền | Phiếu sau chuẩn hóa | Chính–phụ | Xiên hai | Xiên ba | Ba càng | Mức tự nêu /10 |
| --- | --- | --- | --- | --- | --- | --- |
| MN | Claude Opus 4.6 | 57✓–12✓ | 57–12 ✓ | 57–12–87 ✓ | 057 × | 8.0 |
| MN | Gemini 3 Flash | 57✓–12✓ | 57–12 ✓ | 57–12–87 ✓ | 812 × | 8.0 |
| MN | GPT-OSS 120B | 57✓–12✓ | 44–73 × | 39–52–60 × | 567 × | 8.0 |
| MN | GPT-5 mini | 57✓–12✓ | 57–12 ✓ | 57–12–25 × | 039 × | 8.0 |
| MN | Kimi K2.5 | 34✓–12✓ | 34–57 ✓ | 34–12–57 × | 252 × | 7.0 |
| MN | Nền 30 ngày | 57✓–12✓ | 57–12 ✓ | 57–12–25 × | 039 × | 6.0 |
| MT | Claude Opus 4.6 | 49×–87× | 49–76 × | 49–76–80 × | 780 × | 7.0 |
| MT | Gemini 3 Flash | 87×–76× | 87–76 × | 87–76–80 × | 780 × | 8.0 |
| MT | GPT-OSS 120B | 87×–80✓ | 76–57 × | 49–14–22 × | 780 × | 8.0 |
| MT | GPT-5 mini | 87×–76× | 87–76 × | 76–80–57 × | 780 × | 7.0 |
| MT | Kimi K2.5 | 87×–14× | 87–14 × | 87–14–26 × | 780 × | 8.0 |
| MT | Nền 30 ngày | 76×–80✓ | 76–80 × | 76–80–87 × | 780 × | 6.0 |
| MB | Claude Opus 4.6 | 04×–92× | 04–92 × | 04–92–19 × | 649 × | 8.0 |
| MB | Gemini 3 Flash | 04×–49× | 04–49 × | 04–49–92 × | 749 × | 8.0 |
| MB | GPT-OSS 120B | 04×–92× | 19–08 × | 49–97–61 × | 489 × | 7.0 |
| MB | GPT-5 mini | 04×–37× | 04–37 × | 04–92–19 × | 489 × | 8.0 |
| MB | Kimi K2.5 | 04×–92× | 04–19 × | 04–19–08 × | 489 × | 7.0 |
| MB | Nền 30 ngày | 04×–92× | 04–92 × | 04–92–19 × | 489 × | 6.0 |

## B. Từ phiếu tới đầu ra

- GPT-OSS có vai trò phiếu đơn và một lượt tổng hợp riêng, không phải hai bằng chứng độc lập. Lượt tổng hợp thấy phiếu, mức, nhãn, sản phẩm và lý do rút gọn. Cặp sau cùng do quy tắc MAJ3_BASE quyết khi hợp lệ: chính ≥3 phiếu AI; phụ lấy đa số trong cột phụ sau bỏ số trùng chính; hòa theo tổng mức rồi số nhỏ. Thiếu đồng thuận dùng cặp nền. Đối chứng thay nhánh dự phòng bằng GPT-OSS. Hôm nay ba miền đều qua ngưỡng; chưa kiểm được sự khác nhau khi phải dự phòng.
- Xiên và ba càng của bộ tổng hợp dùng chung ở các nhánh chấm; thay cặp không tính lại ba sản phẩm này. Không xếp hạng khả năng chọn xiên của AI từ các nhánh chấm chung. Cặp nguyên bản do lượt tổng hợp đề nghị trước khi thay cặp không lưu riêng nên không khẳng định MAJ3 đã đổi đáp án nào của lượt đó.

| Luồng | MN | MT | MB | BT | Đủ / một / trượt | Lãi/lỗ |
| --- | --- | --- | --- | --- | --- | --- |
| Chính MAJ3_BASE | 57✓–12✓ | 87×–76× | 04×–92× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| Đối chứng GPTOSS_BASE_MAJ | 57✓–12✓ | 87×–76× | 04×–92× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| AI đa số | 57✓–12✓ | 87×–76× | 04×–92× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| AI theo độ mạnh | 57✓–12✓ | 87×–76× | 04×–92× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| CLAUDE_ONLY | 57✓–12✓ | 49×–87× | 04×–92× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| GEMINI_ONLY | 57✓–12✓ | 87×–76× | 04×–49× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| GPTOSS_ONLY | 57✓–12✓ | 87×–80✓ | 04×–92× | 1 | 1 / 1 / 1 | 🟢 +6.800.000 đ |
| GPT5_ONLY | 57✓–12✓ | 87×–76× | 04×–37× | 1 | 1 / 0 / 2 | 🟢 +1.900.000 đ |
| KIMI_ONLY | 34✓–12✓ | 87×–14× | 04×–92× | 1 | 1 / 0 / 2 | 🔴 −3.000.000 đ |
| Nền 30 ngày | 57✓–12✓ | 76×–80✓ | 04×–92× | 1 | 1 / 1 / 1 | 🟢 +6.800.000 đ |
| Nền 7 ngày | 79✓–78✓ | 70✓–66× | 97✓–08× | 3 | 1 / 2 / 0 | 🟢 +6.850.000 đ |
| Nền 14 ngày | 12✓–78✓ | 70✓–76× | 97✓–08× | 3 | 1 / 2 / 0 | 🟢 +6.850.000 đ |

**Chính:** MN 57–12, xiên 57–12 / 57–12–25, 039; MT 87–76, xiên 76–80 / 76–80–87, 780; MB 04–92, xiên 04–92 / 04–92–19, 489. Cả 12 luồng cùng kết quả xiên 2 trúng 1/3, xiên 3 và ba càng 0/3. Tiền mô phỏng của từng dòng là phương án riêng, không cộng dồn. Mức tính 12.800.000 đ, thu chính 14.700.000 đ, lãi 1.900.000 đ, tỷ suất +14,84%. Không gộp 17/12.

## C. Đề nghị so theo đúng thời điểm

Dữ liệu 18/12 đã đối chiếu 117 số giải, nhiều nguồn công khai, 36 dòng chấm và 12 tổng tiền. Không coi điều này chứng minh mọi phiên bản dữ liệu trước giờ gọi chưa từng bị sửa. Đề nghị trả cùng cấu trúc và giải thích từng lớp cho phía WebApp. Ngày 17 là chạy thử, hồ sơ cũ có một giải khác nguồn. Chưa có phiếu WebApp ngày 18 trong hồ sơ được cung cấp. Không dùng bảng hồi cứu để tuyên bố hệ nào tốt hơn.
