# Kế hoạch theo QD-100 điểm 2 + ca kiểm FU-538 (08/12/2026) — CHƯA chạy; chạy khi đủ điều kiện ghi ở từng mục

> Không mục nào nhằm nâng tỉ lệ trúng (QD-085 G1) và không mục nào thay model / DB / số chính thức. Mọi phép chạy trên **bản chép máy dev** hoặc **chỉ đọc**.
> Kế hoạch QD-100 điểm 7 (F05 / FU-493 — thử model hỏng và mất lượt trên bản chép) nằm ở **kho riêng** cùng tài liệu F05: vận hành máy chủ không công khai.

## A. Q2 — đối chiếu kết quả miền Trung với nguồn thứ hai (chỉ đọc)

**Vì sao:** Q2 dùng đặc trưng MT; bảng `lottery_results` không ghi kết quả lấy từ nguồn nào (bộ cào `scraper.py` chạy song song 3 trang công khai — minhngoc ·
xosodaiphat · xskt — trang nào về trước thì dùng, không so giá trị — bản đồ lớp 1.29). «Đủ dòng» không chứng minh «đúng giá trị».

| bước | làm gì | giới hạn |
|---|---|---|
| 1 | chọn 60 ngày MT gần nhất (≈ 2–3 đài/ngày, ~150 đài-ngày) | chỉ MT, đúng yêu cầu |
| 2 | với mỗi đài-ngày: đọc trang kết quả CÔNG KHAI của **hai** trong ba nguồn (trang lưu trữ theo ngày) — GET chỉ đọc, 1 yêu cầu / 2 giây, tên máy khách chung, không đăng nhập, lưu nguyên trang (kho riêng) để tái lập | không gửi thông tin dự án |
| 3 | so TỪNG giải (ĐB · G1 … G8) với `prizes_json` trên DB máy chủ (chỉ đọc) | không sửa DB |
| 4 | phân loại: khớp cả hai nguồn · lệch một nguồn (nguồn đó sai / trang đổi) · lệch cả hai (DB sai — FINDING) · nguồn không có trang ngày đó | báo cả số lệch |
| 5 | báo cáo + đề xuất (nếu có DB sai: trình anh cách sửa, không tự sửa — dữ liệu chính thức) | — |

Thước kết luận: «không lệch ở N/N đài-ngày trong 60 ngày» chỉ nói về 60 ngày đó; không suy ra toàn lịch sử.

## B. Q2 — kế hoạch kiểm hạt giống (seed) và mốc thời gian dữ liệu (cutoff) trên bản chép

**Vì sao:** Q2 ghi được «tất định 0/37» cho NHÁNH THỬ, nhưng production học lại hằng tuần KHÔNG đặt hạt giống (LightGBM + lấy mẫu âm · LSTM — audit V11306),
nên nhánh thử chỉ tái tạo được 3/111 phiếu production.

| bước | làm gì | phép đo | đổi gì |
|---|---|---|---|
| B1 | trên bản chép: học lại 3 cây MB + LSTM MB HAI lần với mã hiện hành (không seed) | số ngày 2 số đổi giữa hai lần học (độ «ngẫu nhiên» sẵn có của production) | không |
| B2 | cùng bản chép, đặt seed (C3) — học lại hai lần | phải ra 0 ngày đổi (tất định) | không |
| B3 | so B2 với production đã lưu | số ngày đổi nếu cài seed (= «đổi số một lần» của C3) | không |
| B4 | cutoff: với lượt chốt 17:30 MB, liệt kê từng đặc trưng + `created_at` của dòng dữ liệu nó đọc; mọi dòng phải ≤ giờ chạy (point-in-time) | số đặc trưng đọc dữ liệu tạo SAU giờ chạy (phải 0) | không |
| B5 | báo cả kết quả bất lợi + tài nguyên (thời gian máy) | — | — |

Đăng ký trước khi chạy: `docs/DANG_KY_THU_NGHIEM.json` (giả thuyết · thước · ngưỡng) với `owner_duyet` QD-100 — vì đây là phép kiểm TÁI LẬP, không phải thử nâng
trúng. Kết quả chỉ để anh quyết C2 / C3 (B/C); cài seed vẫn là quyết định riêng.

## C. FU-538 — ca kiểm thêm cho lịch sử /choi (FU-532 · FU-528 đã đóng trong phạm vi phép đã chạy)

Bài TanPhatAI 08/12: «Vẫn nên có ca kiểm khi kết quả bị sửa sau xác minh hoặc cờ xác minh cũ.» Chạy bằng phát lại mô-đun đang phục vụ (`_v10877_choi_history.py`)
trên BẢN CHÉP DB (không ghi máy chủ):

| ca | dựng | phải thấy |
|---|---|---|
| C1 kết quả bị sửa SAU xác minh | đổi giá trị một giải của ngày đã xác minh, giữ cờ `_verified` = 1 | ✓/✗ tính lại theo kết quả mới hay giữ cũ — ghi đúng hành vi; nếu lệch giữa chấm và hiển thị ⇒ FINDING |
| C2 cờ xác minh cũ | cờ `_verified` = 1 nhưng thiếu đài (dữ liệu bị xoá một đài sau xác minh) | không được hiện ✓/✗ khi kết quả không đủ — phải hiện «chờ / không xác định» |
| C3 cờ bật lại sau khi xác minh lại | xác minh lại sau C1 | hiển thị theo lần xác minh mới |
