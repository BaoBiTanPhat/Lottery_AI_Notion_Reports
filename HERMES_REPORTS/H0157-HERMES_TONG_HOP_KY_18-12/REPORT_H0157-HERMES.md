# H0157-HERMES · Tổng kết kỳ 18/12/2026 — từ từng mô hình đến kết quả cuối

**Nội bộ anh Tân · giờ Việt Nam.** Kỳ quay ngày 18/12. Bắt đầu kiểm lúc 23:41 ngày 18; hoàn thiện sau nửa đêm ngày 19/12. Không gộp số dự đoán ngày 19 hay ngày chạy thử 17. Nguồn: nhật ký, phiếu và kết quả Hermes, bản sao trước chấm, dữ liệu xổ công khai lưu theo ngày; phần WebApp dùng hồ sơ Claude Code đã xuất (mục 7). **Không có phiếu WebApp ngày 18 từ hệ thật để kết luận thắng thua cùng ngày.**

## 1. 📌 Tóm tắt cho anh

1. Đủ đầu ra và biên nhận trước hạn ở 3/3 miền, nhưng không phải cả ba đều chạy tự động trơn tru. MN cần giao lại; MT cần can thiệp sau lỗi chờ kết quả; MB chạy theo lịch.
2. 6 đài, 117 số giải khớp bản công khai đã lưu; 36/36 dòng chấm và 12/12 tổng tiền khớp phép tính độc lập. Đây là ngày đầu của 42 ô dự kiến, không phải kết luận hết đợt.
3. Luồng chính MAJ3_BASE mô phỏng song thủ: mức tính 12.800.000 đ, thu 14.700.000 đ, **lãi 1.900.000 đ (+14,84%)**. Tất cả khoản thu đến từ lô miền Nam; đề không trúng. Đối chứng chính trùng cả ba cặp.
4. MN: cả năm AI đều trúng đủ cặp; hai AI có xiên ba trúng nhưng xiên ba dùng chung trượt. Trước đây báo theo luồng đã che mất khác biệt ở phiếu riêng.
5. MT: mọi chính của AI trượt. Chỉ GPT-OSS có phụ 80 về; nền 30 ngày cũng có. Đa số phụ đưa 76 vào cặp. Không phải lỗi cộng phiếu.
6. MB: cả năm AI cùng chọn 04, mọi số phụ của năm AI đều trượt. Đổi trọng số giữa những cặp này không tạo được số trúng. Nền ngắn ngày có 97 về.
7. Luồng 7 và 14 ngày cùng trúng chính cả ba miền, nhưng cùng trúng hai số được một miền. Không lấy ngày đẹp chọn lại phương pháp.
8. Trên WebApp, nhận xét của anh có ví dụ cụ thể ở MT ngày 17. Chưa đủ bằng chứng AI luôn hơn học máy, hay cách tổng hợp Hermes hơn WebApp.
9. Đã sửa báo cáo, chấm, sổ tiền, biên nhận, giám sát. Cổng nguồn trước phát mới thử riêng, chưa áp dụng. Không sửa dự đoán đã phát, không chạy bổ sung mô hình, không thay lịch hoặc luật chọn.
10. Đã soạn một gói riêng để chuyển Claude Code. Chưa đăng GitHub. Điểm ưu tiên: lệch giải ĐB Bình Định ngày 17 và hồ sơ thật ngày 18.

## 2. ⏱ Dòng thời gian, gộp các phiên

| Giờ | Đã kiểm | Nhận định |
|---|---|---|
| 00:49–00:58 | H0146–H0148 được ghi phiên bản sau nửa đêm, tiêu đề từ tối 17. | Kế hoạch và 19 câu hỏi, không phải 19 kết quả kiểm chứng. |
| 03:26 | Lịch sao lưu cục bộ hoàn tất. H0151 nội bộ đã thử phục hồi dữ liệu trước dự đoán. | Không thay cho bản lưu ngoài máy hay phục hồi cả tác tử. |
| 07:06:01 → 07:06:52 | Tác vụ MN; ghi bộ 07:06:21. Kết quả giao lần đầu thất bại dù lịch báo hoàn tất. | Sổ gửi lại khớp lúc 08:51:48, sau lưu 1 giờ 45 phút 27 giây; không chứng minh đã xem. |
| 08:45–09:00 | H0149 xử lý giao lại, H0150 giải thích số lặp. | Đính chính việc gán tỷ lệ lặp và gọi các AI độc lập ở mục 5. |
| 13:08–13:44 | H0151 **nội bộ** kiểm toàn hệ, phát hiện lỗi chấm và giám sát. | Không nhầm với H0151 trên kho báo cáo nói về MT. |
| 16:37:04 → 16:38:49 | Lượt MT tự động thất bại do chưa có đủ dữ liệu MN khi lịch cũ ngừng chờ. | H0151 về MT ghi có can thiệp. Bản sao trước chấm cho thấy MN nạp 16:56:17, phiếu MT 16:56:34, bộ 16:56:39, giao 16:56:40. **Còn 80 giây** đến 16:58. Không ghi thành tự động thành công. |
| 17:02–17:40 | H0152 tổng hợp, H0153 ghi thay khâu chờ. Bản sao trước chấm có MT nạp 17:37:02. Phiếu MB 17:37:09, bộ 17:37:13, giao 17:37:14. | Trước hạn 17:58. Giờ nạp này là dấu của lần ghi còn giữ trong bản sao; không khẳng định lần đầu nguồn xuất hiện. |
| 18:40–18:52 | Phiên đối soát tách nguồn, dựng bộ kiểm và lọc lũy kế ngày thử. | Đối chiếu bản sao trước chấm: 18 phiếu và 39 bộ khớp nguyên dòng với sau chấm. 39 bộ gồm tên phụ MAJ3_BASE; chỉ 36 khóa phương pháp được chấm. |
| 19:43:02 → 19:43:06 | Lịch chấm 19:42 thực chạy. Cơ sở dữ liệu ghi 19:43:05; sổ ghi 1 phần bản tin 19:43:06. | Dựng lại nội dung trên bản cách ly khớp mã băm bản tin. Hai lượt mô phỏng cùng dữ liệu chỉ gọi hàm giao giả một lần. Không suy ra không thể trùng khi mạng mất xác nhận. |
| 21:30–23:05 | H0154–H0156 về hạn mức ứng dụng điều khiển. | Lấy kết luận sau đính chính: việc chuyển mô hình do người dùng xác nhận; không khẳng định tự đổi. Chi tiết mức tính của nhà cung cấp còn chờ xác minh, không đồng nhất với chi phí dự đoán. |
| 23:41 → rạng sáng 19 | H0157 kết sổ, so hai hệ, sửa công cụ Hermes, kiểm trước/sau, dựng bảng. | Không phát lại tin, không triển khai sang WebApp. |

Mốc thời gian từ `cron/executions.db`, `hermes_predictions`, `hermes_bundles`, hai sổ giao, `NHAT_KY_HERMES.md`, `TONG_HOP_SANG_18-12_20261218.md`, `kiem_ngu_canh.py`. H0154 ghi trong chú thích mã lọc lũy kế không phải báo cáo H0154 điều tra hạn mức. Giữ lịch sử, phân biệt bằng tên tệp và thời điểm. Trên nhánh chính kho báo cáo, mốc gần nhất đọc được là H0152 `32d6696` lúc 17:02:25. Bản H0153 và mục lục đã có ở cây cục bộ nhưng chưa có bằng chứng lên nhánh chính. Không can thiệp tệp đang chờ của phiên khác.

## 3. 🧭 Yêu cầu, quyết định và phạm vi

- Yêu cầu sau xổ: kiểm tổng lực, làm phần thuộc Hermes, giải thích trúng/trượt, xem riêng từng AI, so với WebApp và yêu cầu Claude Code kiểm phía đó. Nguyên văn nằm trong `SO_TUONG_TAC_OWNER_HERMES.md`. Không xem quan sát của anh là quyết định thay luồng hoặc cấp thêm kinh phí.
- Giữ ngày 17 làm chạy thử; đợt nội bộ 18–31/12 có 42 ngày–miền dự kiến theo đăng ký. Luồng chính `MAJ3_BASE`, đối chứng `GPTOSS_BASE_MAJ`, 12 phương pháp tổng cộng. Ngày 24 chỉ rà; 31 tổng kết. Chấm từng sản phẩm theo mẫu hợp lệ, không biến lượt thiếu thành trượt. Lũy kế đợt có một ngày.
- QD-104 cho phép nghiên cứu cô lập trong phạm vi, không biến số Hermes thành số chính thức WebApp, không tự cho phép chi thêm. Không mở thử nghiệm mới nâng tỷ lệ trúng; chưa có quyết định tương ứng thay QD-085 G1. Giữ việc đọc và kiểm an toàn tách khỏi đổi phương pháp. Chưa sửa sổ đăng ký gốc, không ghi lùi.

## 4. 🛠 Thay đổi kỹ thuật và kiểm chứng

Các thay đổi sau chấm không dùng để sửa lịch sử. Trước sửa đã sao lưu 21 tệp kể cả bản SQLite Hermes qua kiểm toàn vẹn, lưu cục bộ `H0157_truoc`; không chuyển ra ngoài. Phiên bản làm việc `ad40387` có thay đổi chưa ghi thành phiên bản Git, không đồng nhất với phiên bản kho công khai.

| Mặt | Trước → sau | Phép kiểm và giới hạn |
|---|---|---|
| Giám sát chiều | Trước xem kho cũ, có thể gọi chấm của hệ cũ. Nay `kiem_cao_kq_chieu.py` gọi `giam_sat.py` chỉ đọc kho Hermes: đài/giải, phiếu, luồng, sản phẩm, giờ và biên nhận. Không tự chấm hoặc phát số. | 18/18 ca cách ly đạt, chạy chương trình tại chỗ không cảnh báo sai lúc kiểm. Chưa thấy lượt tự động ngày tiếp theo. Giữ nguyên giờ nên đây chưa phải cảnh báo ngay sau MN hay sau chấm tối. |
| Chấm | Từng chấp nhận thiếu đài, quá hạn và số rỗng thành 00/000. Nay `an_toan_cham.py` đối chiếu cấu trúc, ngày và mốc; bỏ miền thiếu kết quả, loại sản phẩm hỏng, giữ BT hợp lệ khi thiếu ba càng. Cặp hỏng không tính tiền. | `test_cham_an_toan.py`: trước 4/5 không đạt, sau 5/5 đạt. Bài kiểm lặp 36 ô giữ nguyên kết quả trên dữ liệu đủ. Không áp quy tắc định dạng ngược để sửa phiếu. |
| Sổ tiền | Bản ghi đầu từng lấn bản sau. Nay khóa lần ghi, thêm dòng đính chính gắn mã bản trước khi tổng thay đổi, đọc bản hiệu lực theo ngày–phương pháp, từ chối hạ số miền. | `thu_so_cham.py`: bản thử thiếu MN chỉ tính 2 miền; bổ sung đủ thì bảng và sổ cùng +9.550.000 đ ngày thử, chấm lặp không cộng trùng. Không cộng dòng thô khi có đính chính. Chưa kiểm mất điện đúng giữa ghi hai nơi. |
| Giao tin | Thêm khóa và kiểm biên nhận theo kỳ, từ chối giao lại khi đã có, sổ hỏng hoặc xung đột. Hết lượt mà không xác nhận thì trả lỗi cho lịch, không báo thành công. | `test_gui_an_toan.py`: trước 5 ca không đạt, sau 5 đạt bằng hàm gửi giả. Có cảnh báo trạng thái không đồng nghĩa đã có người đọc. Rủi ro mất xác nhận sau khi bên nhận đã nhận vẫn còn. |
| Trình bày | Thêm `ket_ngay.py` và `bang.py`; cuối `hermes_platform_evening.sh` có bước xuất cục bộ sau khi chấm thành công, không thêm lịch, không gửi thêm tin. | Bảng kỳ này đã dựng, kiểm trên màn hình hẹp và rộng, đối chiếu từng cột. `test_moc_xuat.py` chạy riêng lệnh xuất vào nơi cách ly. Nếu thiếu phiếu, biên nhận hoặc lệch sổ thì không coi bộ bài là đủ. Chưa xác minh tự chạy ngày mai. |

**Bộ thử lỗi gốc `thu_loi.py`**: từ 5/20 lên 13/20 sau sửa chấm rồi **15/20** sau sửa giao. Còn 5 ca không đạt, liệt kê ở mục 6. Đây là ca cố tình gây lỗi, không phải tỷ lệ hỏng trong vận hành. Các bộ kiểm khác kiểm điều kiện khác, không cộng để che lỗi đỏ. Bốn bảng Hermes không đổi mã băm sau xử lý. Không đổi câu lệnh dự đoán, mô hình, thuật toán, hệ số, giờ chốt hoặc tiền cược. Các sửa ở `hermes_platform_models.py` chỉ ở lối gửi và báo lỗi giao. Lùi bản: so mã băm với bản `H0157_truoc`, dừng ghi, phục hồi đúng tệp của bước gặp lỗi ngoài giờ nhạy cảm; không thay DB hay xóa lịch sử để quay về.

## 5. 📊 Chấm ngày 18 và kiểm từ gốc đến ngọn

### 5.1 Luồng chính — chỉ tính tiền song thủ 2 số

| Miền | Chính–phụ | Mức tính | Thu lô | Thu đề | Lãi/lỗ |
|---|---|---:|---:|---:|---:|
| Nam | 57–12 · đủ hai | 6.000.000 đ | 14.700.000 đ | 0 đ | 🟢 +8.700.000 đ |
| Trung | 87–76 · trượt | 4.000.000 đ | 0 đ | 0 đ | 🔴 −4.000.000 đ |
| Bắc | 04–92 · trượt | 2.800.000 đ | 0 đ | 0 đ | 🔴 −2.800.000 đ |
| **Ngày và lũy kế từ 18/12** | **1 đủ · 0 một phần · 2 trượt** | **12.800.000 đ** | **14.700.000 đ** | **0 đ** | **🟢 +1.900.000 đ** |

`khuon.py:score` kiểm độc lập theo từng giải, khớp `hermes_eval` và sổ. Mỗi số mỗi đài: lô 50.000 đ nhân 18 vị trí ở MN/MT hoặc 27 ở MB; đề 50.000 đ mỗi vị trí (ĐB và giải tám ở MN/MT; ĐB ở MB). Lô trả 98 lần ở MN/MT, 99 ở MB; đề 95 lần. Tiền là mô phỏng theo dữ liệu thật. Đếm nháy khi tính thu, không đếm hai nháy cùng số là trúng cả cặp. Chỉ tiền song thủ, xiên và ba càng không tính. Tỷ suất là tổng lãi/lỗ chia tổng mức tính, không lấy trung bình ba tỷ suất miền.

- MN: 57 xuất hiện ở Bình Dương giải sáu **5257** và Vĩnh Long giải tư **43257**; 12 ở Vĩnh Long giải tư **50312**. Xiên 57–12 trúng cùng Vĩnh Long. Xiên 57–12–25 trượt và 039 trượt.
- MT: 87–76 không xuất hiện. Xiên 76–80 trượt dù 80 về tại Ninh Thuận giải tư **91280**; xiên 76–80–87 và 780 trượt. Có 80 không đồng nghĩa trúng xiên.
- MB: 04–92, xiên 04–92, xiên 04–92–19 và 489 đều trượt. Tổng BT 1/3, đủ song thủ 1/3, xiên hai 1/3, xiên ba 0/3, ba càng 0/3. Không kết luận về lợi thế chỉ từ một ngày.

### 5.2 Gốc — mô hình thực sự đã chọn gì?

✓ về, × không về. Bảng chấm theo **phiếu lưu sau chuẩn hóa** trong `hermes_predictions.raw_json`, không phải phiếu nguyên văn nhà cung cấp. Kiểm khớp với `inputs` của bộ cuối. Tiền từng dòng là phương án riêng trên cùng mức tính 12.800.000 đ/ngày.

| Phiếu riêng | MN | MT | MB | Xiên 2 · Xiên 3 · 3 càng (số miền trúng) | Lãi/lỗ song thủ |
| --- | --- | --- | --- | --- | --- |
| Claude Opus 4.6 | 57✓–12✓ | 49×–87× | 04×–92× | 1 · 1 · 0 | 🟢 +1.900.000 đ |
| Gemini 3 Flash | 57✓–12✓ | 87×–76× | 04×–49× | 1 · 1 · 0 | 🟢 +1.900.000 đ |
| GPT-OSS 120B | 57✓–12✓ | 87×–80✓ | 04×–92× | 0 · 0 · 0 | 🟢 +6.800.000 đ |
| GPT-5 mini | 57✓–12✓ | 87×–76× | 04×–37× | 1 · 0 · 0 | 🟢 +1.900.000 đ |
| Kimi K2.5 | 34✓–12✓ | 87×–14× | 04×–92× | 1 · 0 · 0 | 🔴 −3.000.000 đ |
| Nền 30 ngày | 57✓–12✓ | 76×–80✓ | 04×–92× | 1 · 0 · 0 | 🟢 +6.800.000 đ |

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

**Vì sao hôm nay có kết quả này?** Đây là truy nguyên cách chọn và số thực về, không phải giải thích nguyên nhân của kỳ xổ.

- **MN — gốc lẫn ngọn chọn đúng cặp.** 4/5 AI chọn chính 57, Kimi chọn 34 cũng về; 5/5 phụ chọn 12. Tần suất ba mươi ngày trước: 57 và 12 cùng 29 lần mọi giải, riêng 57 có 6 lần ĐB. Đó là lý do hợp lý cho sự hội tụ, không phải năm nguồn độc lập. Claude và Gemini có xiên **57–12–87** trúng Vĩnh Long; bộ dùng chung thay bằng **57–12–25**, trượt. Không coi 87 biết sau xổ là lý do đổi ngay.
- **MT — trượt ở cả hai tầng nhưng khác nhau.** 4 phiếu chính 87, 1 phiếu 49, cả hai số không về. Khi loại phụ trùng chính 87 của Claude, số phụ 76 có 2 phiếu, 80 và 14 mỗi số 1. 76 dẫn tần suất mọi giải 24 lần; 80 có 22. GPT-OSS giữ phụ 80, nền 30 ngày giữ cặp 76–80. Vì vậy, cả hai chỉ về một số nhưng nhận 4.900.000 đ trên mức 4.000.000 đ, lãi 900.000 đ miền này. **Chênh 4.900.000 đ** so với cặp chính. Cách tổng hợp đã bỏ 80 khỏi song thủ, không bỏ khỏi mọi sản phẩm. AI không có BT nào đúng; 70 của hai nền ngắn ngày về giải nhất Gia Lai 99870.
- **MB — vấn đề chính nằm ở độ đa dạng đầu vào.** Cả 5 chọn 04. Phụ 92 có 3 phiếu, 49 và 37 mỗi số 1. Không số nào trong các cặp AI về. Chỉ đổi cách xếp hạng các cặp này không lấy được 97 của hai nền ngắn ngày (Hải Phòng giải năm 3397). 97 và 08 có mặt trong thống kê mọi giải, mỗi số 14 lần; bản thân dữ liệu có số này, nhưng không phiếu AI nào đưa vào cặp. Không đánh đồng với lỗi thu kết quả.

Nguồn: `kiem_ngu_canh.py` tái dựng bằng hàm thống kê, đối chiếu lại từng đuôi trong kho, kiểm được một nội dung câu lệnh phân biệt trên 5 AI mỗi miền; không có dấu vết đầy đủ để khẳng định từng byte mà nhà cung cấp thực nhận. Chẳng hạn lời giải thích tự nêu có thể nói “đứng đầu” khi thực tế bằng tần suất. Không coi điểm 8/10 là xác suất 80%.

### 5.3 Ngọn — 12 cách chọn chấm như thế nào?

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

- Cùng phiếu mà khác cách phối không tạo thêm kỳ quay. Số cặp khác nhau MN 4, MT 7, MB 4. Mọi luồng trong một miền dùng chung xiên 2, xiên 3, ba càng vì mã sao bộ rồi chỉ thay cặp. Chỉ nên dùng cột gốc ở trên để so các sản phẩm riêng. Không viết lại số cũ; bảng mới tính song song.
- MAJ3 dùng phiếu AI khi ít nhất ba phiếu thống nhất bạch thủ. Phụ lấy đa số trong cột phụ, loại trùng chính, hòa xét tổng mức rồi số nhỏ. Nếu không đủ đồng thuận mới dùng nền. Đối chứng GPTOSS_BASE_MAJ dùng phiếu GPT-OSS ở nhánh dự phòng. Hôm nay 3/3 đều đồng thuận, do đó hai nhánh không khác nhau. `GPTOSS_ONLY` là tên khác, không nhầm với đối chứng chính.
- GPT-OSS cũng là **bộ tổng hợp riêng** tạo bộ sản phẩm, sau đó mã thay cặp bằng MAJ3 khi hợp lệ (`hermes_platform_models.py:255–267,311–334,441–509`). Không giữ độc lập cặp gốc của lượt tổng hợp trước thay, không thể kết luận AI tổng hợp đã hơn hay kém chính xác bao nhiêu. Một số sản phẩm có thể được bổ khuyết khi phản hồi thiếu, chưa lưu trọn cờ phân biệt trước/sau. Không được gắn toàn bộ thành tích cho AI.
- Hai nền 7 và 14 ngày cùng đạt 3/3 BT, lãi 6.850.000 đ nhờ 70 ở MT, 97 ở MB và cùng đủ cặp ở MN. GPT-OSS đơn và nền 30 ngày cùng lãi 6.800.000 đ nhưng không phải cùng tất cả các cặp. Đây là kết quả một ngày sau quan sát nhiều nhánh; chưa thay đường đo.

### 5.4 Khác biệt ngữ cảnh, AI, học máy và tổng hợp

| Tầng | Hermes — mã và dữ liệu 18/12 | WebApp — bản kiểm đã công bố, chưa xác minh 18/12 |
|---|---|---|
| Ngữ cảnh | Lệnh hệ thống ngắn, chung 5 AI. Với từng miền: 30 ngày trước, 10 đuôi ĐB, 12 đuôi mọi giải và 6 đuôi ba chữ số dẫn đầu; 8 ngày gần nhất ở mức đuôi ĐB. MT thêm đuôi ĐB MN cùng ngày, MB thêm MN+MT. | Hồ sơ SP-5.0 / RR-18.0 / CTX-20.0 / PB-22.0. Hệ thống và kỷ luật trả lời → ngữ cảnh và luật theo miền → thứ, đài, số cơ hội và mốc → khối số nguồn hôm trước, miền đã xổ cùng ngày → yêu cầu nhãn, mức, định dạng và câu đuôi theo hãng. Không gán các đề xuất chỉnh sửa sau đó thành phiên bản đã chạy. |
| Dữ liệu theo thời điểm | Phân tách kho riêng. Đơn giản, truy ngược được phiếu. Ngày 18, MT chỉ nhận thêm đuôi 95, 72, 18; MB thêm 65, 36. Không có toàn bộ giải vừa xổ trong phần cùng ngày. | V11360: MN lấy ba miền ngày trước, MT thêm MN hôm nay, MB thêm MN và MT hôm nay; có số nguồn theo đài/giải, có quy tắc độ trễ. Bản kiểm khớp 60/60 dấu vết nội dung, 20/20 ô có chung chuỗi cho ba AI trước câu đuôi; không chứng minh các AI độc lập. |
| AI và hậu xử lý | Claude Opus 4.6, Gemini 3 Flash, GPT-5 mini, GPT-OSS 120B, Kimi K2.5. Nhiệt độ cấu hình 0. Có trùng lặp do cùng ngữ cảnh; không nên coi số model là số ý kiến độc lập. | Claude Opus 4.6, Gemini **2.5** Flash, GPT-OSS 120B theo đội từ 02/12. GPT-OSS chỉ là phiếu. Theo V11360 và V11381 có xung đột chỉ dẫn và nhãn ngoài từ vựng, nên thông tin nhiều hơn không tự bảo đảm kết quả tốt hơn. |
| Học máy và ghép | Không có mô hình học máy huấn luyện riêng hoạt động trong 12 luồng. Nền tần suất mọi giải cộng nửa tần suất ĐB không phải ML. | XGBoost, rừng ngẫu nhiên, Meta, LSTM; Smart ML, Smart Ensemble và Combo-Super có thể dùng lại nguồn gốc. LSTM MB có lớp bổ sung từ MT, thành tích cột đó không đo thuần LSTM. Cần tách mô hình thuần và sau bổ sung. |
| Tổng hợp | Quy tắc đồng thuận rõ, ít thành phần, dễ giải thích. Điểm yếu: nếu cả nhóm cùng bám một bảng, bỏ sót số khác; chọn phụ không theo điểm các số chính khác. | Cổng theo miền, lịch sử BT/thắng, mức tự tin, phán quyết, lượt, vị trí trong cặp, hệ số giảm hội tụ, xếp hạng và luật chốt. Có thể tận dụng nguồn ngoài AI, cũng có thể cộng nhiều lần một nguồn qua các mô hình phụ thuộc. Cần kiểm phiên bản giờ chốt. |

Nguồn: mã Hermes `hermes_platform_models.py:58–64,111–164,193–267,311–334,441–509`; hồ sơ Claude Code ngày 16 phần kiến trúc §3, ngày 17 §2.3 và §3.1–3.2; V11360 dòng 11–24, 55–81; V11371 phần rà câu; V11381 và `TRUY_TOTAL_1712_20261217.md` §2–5. Không lấy mã bản sao làm bằng chứng về cấu hình WebApp đang chạy.

### 5.5 Kiểm quan sát “AI WebApp có vẻ ổn ở MT và MN”

**Cửa sổ 14/09–17/12/2026 của WebApp**, bạch thủ về ít nhất một lần, lấy số liệu theo miền từ tệp gộp V11381. Kiểm lại tử số/mẫu số và tỷ lệ, không tự nhận đã truy vấn kho WebApp. Khác số ngày do thay đội hoặc thiếu phiếu. Nền là xác suất tham chiếu theo số giải của miền; không lấy tỷ lệ toàn miền làm nền riêng của một mô hình nếu tập ngày không giống.

| Nguồn WebApp (BT) | Nam | Trung | Bắc |
| --- | --- | --- | --- |
| claude-opus-4-6 | 37/81 (45,7%) | 29/81 (35,8%) | 31/81 (38,3%) |
| gemini-2.5-flash | 36/95 (37,9%) | 32/94 (34,0%) | 21/95 (22,1%) |
| gpt-oss-120b | 39/93 (41,9%) | 37/92 (40,2%) | 24/92 (26,1%) |
| xgboost | 35/95 (36,8%) | 33/95 (34,7%) | 17/95 (17,9%) |
| random-forest | 42/95 (44,2%) | 37/95 (38,9%) | 24/95 (25,3%) |
| meta-learning | 39/95 (41,1%) | 26/95 (27,4%) | 22/95 (23,2%) |
| lstm | 48/95 (50,5%) | 41/95 (43,2%) | 24/95 (25,3%) |
| smart-ml | 44/95 (46,3%) | 36/95 (37,9%) | 28/95 (29,5%) |
| smart-ensemble | 41/95 (43,2%) | 37/95 (38,9%) | 24/95 (25,3%) |
| combo-super | 50/95 (52,6%) | 33/95 (34,7%) | 22/95 (23,2%) |
| TOTAL | 43/95 (45,3%) | 35/95 (36,8%) | 28/95 (29,5%) |
| Nền theo số giải | 43,20% | 35,21% | 23,77% |

Có điểm đáng theo dõi: GPT-OSS ở Trung 37/92, Claude ở Nam 37/81. Nhưng Gemini thấp hơn nền tham chiếu cả hai miền; LSTM và một số mô hình học máy vẫn có kỳ trúng. Theo V11381, phép kiểm học lại LSTM ngoài dữ liệu chọn gần mức ngẫu nhiên, có vấn đề phương pháp và độ ổn định; điều này không đồng nghĩa mọi đầu ra mang tên ML đều trượt. Không chọn người thắng sau nhiều phép so. Số trúng miền Bắc của Claude cũng cần kiểm độc lập do khác mẫu ngày và đã nhìn nhiều cột. Cần bảng cùng ngày, nhất là đội hiện hành, trước khi quy luận điểm cho cả nhóm.

**Truy đúng một ngày có phiếu thật của WebApp: 17/12**. Đây là ngày chạy thử Hermes, không phải ngày 18. Từng dòng WebApp dưới đây kiểm lại từ bản xuất, loại nhánh không bỏ phiếu, phiếu trễ và ngoài phạm vi. Không bổ số thứ hai khi mô hình chỉ trả một số.

| Phiếu WebApp ngày 17/12 | MN | MT | MB |
| --- | --- | --- | --- |
| claude-opus-4-6 | 06✓ | 44✓–12✓ | 44× |
| gemini-2.5-flash | 30✓–54× | 44✓–45× | 47× |
| gpt-oss-120b | 97×–30✓ | 44✓–84✓ | 06✓–44× |
| xgboost | 66×–43× | 51×–09× | 61×–81× |
| random-forest | 66×–70✓ | 09×–25× | 81×–61× |
| meta-learning | 66×–38✓ | 51×–09× | 61×–45× |
| lstm | 02✓–87✓ | 11×–89× | 27×–37✓ |
| smart-ml | 66×–70✓ | 09×–51× | 61×–81× |
| smart-ensemble | 02✓–66× | 09×–51× | 27×–61× |
| combo-super | 30✓–54× | 09×–44✓ | 44×–47× |

- Nam: các AI có 06 và 30 về nhưng 66 đứng đầu do nhiều phiếu liên quan học máy. Cặp 66–30 chỉ về một số. Trung: cả 3 AI chính cùng chọn 44 trúng; 09 và 51 xếp trước, 44 chỉ hạng 3. Cùng nêu 44 xuất hiện ở MN không tạo ba dẫn chứng độc lập. Bắc: 06 của GPT-OSS về nhưng hạng 5. **Đây là ví dụ tổng hợp làm mất số trúng, không phải bằng chứng tính sai điểm.**
- Theo cùng công thức tiền trên nhãn đối chiếu ngày 17: WebApp 66–30 / 09–51 / 61–44, mức 14.800.000 đ, thu 4.900.000 đ, 🔴 −9.900.000 đ. Hermes chạy thử 57–12 / 87–76 / 04–19, mức 14.800.000 đ, thu 24.350.000 đ, 🟢 +9.550.000 đ. Phần MN Hermes hôm đó có bất thường dữ liệu và bổ sung luồng sau khi có phiếu; không đưa vào phép đo chính.
- **Khác nguồn cần kiểm khẩn:** ĐB Bình Định 17/12 trong tệp V11381 là **443427**, còn trong Hermes, Minh Ngọc và XSKT là **443472**. Đọc lại nguồn công khai lúc 23:50 cũng ra 443472. Thay đúng nhóm giải này rồi so hai cách, không đổi kết quả các cặp đơn WebApp được xét và các bộ cuối của hai bên. Chưa thể loại khả năng ảnh hưởng dữ liệu đầu vào MB và kỳ sau. Không biết do thời điểm thu, lỗi dữ liệu hay xử lý lúc xuất. Chưa có biên bản gốc của đài. Không ghi đè kho nào.

**So BT trên cùng 180 ô ngày–miền 18/10–16/12**. Ghép đúng ngày, miền, loại bản WebApp không chứng minh trước hạn, đối chiếu lại trúng lô bằng đuôi giải Hermes. Nguồn `doi_chieu.py`, tệp xuất `final_bundles_5cua_so.csv` W5 và `doi_chieu_180.csv`. Không dùng các bài đo khác tập ngày.

| Miền | Ô chung | Hermes (dựng lại) | WebApp (xuất từ sổ) | Cùng trúng | Chỉ Hermes | Chỉ WebApp |
| --- | --- | --- | --- | --- | --- | --- |
| MN | 60 | 32 | 24 | 14 | 18 | 10 |
| MT | 60 | 22 | 24 | 11 | 11 | 13 |
| MB | 60 | 20 | 15 | 5 | 15 | 10 |
| Gộp | 180 | 74 | 63 | 30 | 44 | 33 |

**Không kết luận TOTAL Hermes tốt hơn.** Hermes 74/180 (41,11%) là hồi cứu trên mẫu đã tham gia chọn phương pháp, WebApp 63/180 (35,00%) là dữ liệu bản xuất. Riêng Trung, WebApp 24 còn Hermes 22. Chỉ 44 so với 33 ô trúng riêng; dữ liệu có thể phụ thuộc theo ngày, AI chạy lùi có thể biết kết quả. Hai bên không có cùng đầu vào, nên phép so cả hệ không tách tác dụng của TOTAL. Một phép so đúng hơn cần khóa tập phiếu đầu vào tương đương và giờ chốt, không dùng số tốt nhất sau xổ. Tới ngày 18, chưa có dữ liệu WebApp cùng ngày nên không thể nêu ai thắng hôm nay.

**Đính chính số lặp:** H0150, H0152, H0153 từng dùng chuỗi AI tổng hợp cũ để giải thích MAJ3. Đếm lại cột `maj3` của từng miền giữa các ngày liền nhau là MN 42/59, MT 36/59, MB 49/59. Không coi các tỷ lệ gán nhầm làm căn cứ loại trừ lỗi bộ nhớ đệm hay kết luận số kỳ độc lập. Kết quả tính lại không thay đổi dự đoán. Đã sửa hướng dẫn kỹ năng. Tự học qua một bài kín ở phiên mới vẫn chưa được nghiệm thu.

## 6. ⚠️ Chưa đóng và ảnh hưởng của từng việc

| Việc | Hiện trạng, ảnh hưởng và xử lý |
|---|---|
| Đầu vào trước sinh số | Các ca A1–A4 của bộ thử cũ vẫn đỏ: MN không bắt buộc đủ hôm trước; cập nhật một phần có thể báo đạt; mất ngày lùi cửa sổ; có số đài nhưng thiếu giải. Dù vậy, dữ liệu đã kiểm của kỳ 18 đủ, không gán lỗi cho kết quả thua. `cong_thu.py` đạt 10/10 ca kiểm riêng, **chưa tác động đường phát**. Cần thử tích hợp, kiểm lịch ngày có 3 đài ở MT và 4 đài ở MN, ngoại lệ ngày nghỉ, nguồn thay đổi, nạp lại và quy trình quay về. Không áp dụng nếu chưa xác nhận việc dừng phát khi không đủ nguồn. |
| Giao tin mất xác nhận | Ca B5 chưa đạt: cùng một tín hiệu trả về sai có thể là chưa gửi hoặc đã giao nhưng mất phản hồi. Chặn gửi lại khi đã có biên nhận không giải quyết trường hợp này. Không hứa giao đúng một lần. Cần phân loại lỗi kênh, không tự phát lại khi chưa xác định. Giám sát hiện không có mốc riêng ngay sau MN. |
| Theo dõi ngày tiếp | Vòng chờ MT đã kéo đến 16:56; hôm nay dấu nạp trong bản trước chấm 16:56:17 nên chưa thể khẳng định vòng mới tự cứu được ca giống hệt. Nhánh chờ MB có kiểm tối thiểu 2 đài MT, không thay kiểm đủ theo thứ. Cần kiểm lại lúc hoàn thành bộ chứ không chỉ lúc vào hàm. Không tự nới giờ chốt. |
| Cách chấm và sổ đo | Tránh chấm thiếu thành trượt; không sửa phiếu cũ. Hai nơi ghi sổ và bảng chấm chưa phải một giao dịch nguyên tử; khi gián đoạn phải đối soát trước khi dùng lũy kế. `kiem_chuan.py` còn ghi nhận lỗi trường số ngày ở 8/13 mục đăng ký, gồm việc lẫn số ô và ngày. Không sửa lùi; cần tách kỳ theo dõi vận hành khỏi cỡ mẫu suy luận. |
| Nghiên cứu | T1–T3 có kiểm sơ bộ; T4 ba càng hồi cứu, chưa kiểm tiến; T5 kiểm riêng; T6 độ tin cậy chưa hoàn thành; T7 chẩn đoán từng ca; T8 đã so đài, giải và bản lưu; T9 chưa kiểm đủ các ngưỡng; T10 đã kiểm lại nền và ghép ngày; T11 so câu lệnh, T12 học máy còn đề xuất. H0146 là kế hoạch, không thấy tác vụ thường trực tự nghiên cứu đã hoàn thành. Không tự bổ sung API, không bê kết quả WebApp vào phiếu. |
| Phí, hạn mức | Ngày 18 có 15 phiếu AI ghi phí, 26.143 đơn vị văn bản, **0,0615721095 USD** từ `usage.cost`. Chưa gồm đủ các lượt tổng hợp, lỗi, gọi lại, chi phí điều khiển. Không nhân theo số nhánh; không khẳng định tổng hóa đơn hoặc số dư. H0154 nói tự đổi nhà cung cấp, H0155 đính chính là thao tác được anh xác nhận. H0156 là bằng chứng cho hỗ trợ, chưa gửi yêu cầu. Không chỉnh cấu hình hạn mức. |
| Sao lưu, bảo mật | Theo H0151 nội bộ §6, gói cũ khớp nhật ký gửi có hai tài khoản mang dữ liệu mật khẩu đã băm. Không kết luận bị xâm nhập. Chưa có bằng chứng quản trị xác nhận xử lý; không gửi lại bản sao. Giữ nhắc nơi lưu ngoài máy 10/01, không chuyển tự động. Chưa xác nhận phục hồi trọn các phiên, lịch mới. Rủi ro lịch sử kho cần chủ kho giải quyết, không tự viết lại. |

## 7. 📎 Chứng cứ, bản xem và việc tiếp

- Bản trực quan: `KET_QUA_20261218/Bang_Hermes_20261218.html`. Dòng gốc lấy theo phiếu sau chuẩn hóa; chọn từng miền xem căn cứ mô hình và bảng giải. Dòng luồng lấy theo chính bộ đã chấm. Tệp bảng tính `phieu_va_luong.csv` có 18 hàng gốc và 36 hàng luồng; khi nhập vào bảng tính chọn kiểu văn bản cho cột số để giữ số 0.
- `KET_QUA_20261218/du_lieu.json`, `doi_chieu.json`: chi tiết Hermes và so sánh từ tệp đã xuất. `docs/hermes/_tools/doi_soat_ngay/` chứa `ket_ngay.py`, `doi_chieu.py`, `khuon.py`, `giam_sat.py`, `an_toan_cham.py`, `bang.py`, các phép kiểm và hai bản công khai `nguon_20261217.json`, `nguon_20261218.json`. Ngày 18: MN có hai nguồn đọc được, MT và MB mỗi miền ba; nguồn MN còn lại không trả dữ liệu hợp lệ. Các địa chỉ khác nhau không khẳng định nguồn cung cấp tách biệt. Không truy cập máy WebApp.
- `docs/hermes/_tools/h0157/` có `kiem_ngu_canh.py`, `thu_bang.py`, `cong_thu.py`, `test_cong.py`, `bang_chung.txt`. Các phép hồi quy gồm cả ca trượt; `kiem_chuan.py` có bộ kiểm tham chiếu riêng, không che được lỗi đăng ký. Lệnh tái lập từ thư mục dự án, không gọi mô hình: `venv/bin/python3 -B docs/hermes/_tools/doi_soat_ngay/ket_ngay.py 2026-12-18 THU_MUC_RIENG --doi-nguon`; tiếp theo chạy `doi_chieu.py THU_MUC_RIENG` và `bang.py 2026-12-18 THU_MUC_RIENG` cùng trình Python và đường dẫn chương trình. Không dùng lệnh chấm thật để thử lại.
- Tài liệu WebApp: [V11360 · nội dung lệnh](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/32d669685bcd785d3e9d2eadce511a0d5658816f/V11360_PROMPT_PAYLOAD_THAT_TUNG_HANG_20261215/REPORT_V11360.md), [V11381 · truy tổng hợp](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/32d669685bcd785d3e9d2eadce511a0d5658816f/V11381_QD106_TOTAL_ML_CHUYEN_BO_20261217/evidence/TRUY_TOTAL_1712_20261217.md), `du_lieu_may_chu_20261217.json`, `do_lich_su_total_20260914_20261217_out.json` cùng thư mục bằng chứng. Phần 180 ô dùng bản xuất Claude Code ngày 17/12. Báo cáo cũ đối chiếu RL-129–134; không dùng cách so nhiều cơ hội với một cơ hội để quy lỗi TOTAL.
- Mốc theo dõi: đối chiếu lại sau các lượt ngày 19, đặc biệt miền Trung và Bắc; ngày 24/12 rà độ phủ, giờ, giao tin, phiên bản và phí, ngày 31/12 tổng hợp từng miền/sản phẩm trên kỳ ghép chung và báo riêng lỗi vận hành. Không đổi FINAL theo kết quả một ngày.

**Cần phối hợp:** Hermes đã làm xong phần phân tích theo dữ liệu có và chuẩn bị `KET_QUA_20261218/H0157_HERMES_GUI_CLAUDE_CODE.md` chứa cả yêu cầu lẫn phiếu Hermes. Kho báo cáo chỉ đọc với em; chưa đăng hoặc giao cho Claude Code. Anh chuyển đúng gói đó để đề nghị phản hồi nhãn Bình Định và dữ liệu WebApp ngày 18 trước mốc rà 24/12. Không đưa báo cáo nội bộ này lên kho công khai.
