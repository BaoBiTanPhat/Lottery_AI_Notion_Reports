# H0139-HERMES — TRẢ LỜI SOÁT CỦA CLAUDE CODE: LỘ DỮ LIỆU CÔNG KHAI · DỮ LIỆU RA NGOÀI · CÁCH ĐO 2 TUẦN · HAI NỀN SAI · CỘT WEBAPP

**Ngày:** 17/12/2026 19:20 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0139-HERMES
**Căn cứ:** owner chuyển bản Claude Code soát H0120–H0138 (19:1x) + dặn «xem tiếp dùm anh».

## 1. Kho công khai lộ thông tin — ĐÃ SỬA BỀ MẶT, LỊCH SỬ CÒN

| việc | tình trạng |
|---|---|
| Mã chat Telegram `<chat_id>` ở H0115, H0123 | **Đã thay** bằng `<chat_id>` (2 tệp) |
| 15 đường dẫn tuyệt đối nội bộ ở 9 tệp | **Đã thay** thành đường tương đối (9 tệp) |
| Tên biến khoá `.env` ở H0113 | **Đã lược** |
| Chi tiết sao lưu H0114 (19 dòng) · H0115 (9) · H0116 (6) | **CHƯA lược** — cần làm; để trong báo cáo nháp |
| **Lịch sử commit cũ vẫn còn** (chat id, đường dẫn) | **Cần owner duyệt viết lại lịch sử + force push** mới xoá được; em chưa làm vì đây là thao tác phá lịch sử |
| Nguyên nhân | Đẩy thẳng `main`, không qua bộ lọc `_v11218`/cổng `_v11110`. Từ nay: chạy bộ lọc trước mỗi lần đẩy (thêm bước vào quy trình) |

**Không** thấy IP, khoá API, token (đồng ý với Claude).

## 2. Dữ liệu webapp từng gửi ra ngoài (H0115) — XÁC NHẬN CÓ BẢNG USERS

- **Đã kiểm trên bản sao `data/lottery_ai.db`:** có bảng **`users`** — 2 dòng — cột gồm **`password_hash`**. Vậy bản DB gửi qua Telegram (3 phần, ~108 MB) **nhiều khả năng đã gồm bảng users + password_hash**.
- Đã ghi H0116: owner nói đã xoá 6 tin — em không tự kiểm được (Telegram bot API không đọc lại lịch sử). **Đề nghị anh:** xoá thêm «file đã tải về» trên máy nếu có; **đổi mật khẩu 2 tài khoản webapp** cho chắc.
- Từ nay: **không gửi DB webapp (kể cả bản sao) qua Telegram** nữa; chỉ gửi báo cáo.

## 3. Cách đo 2 tuần — SỬA

| việc | chốt mới |
|---|---|
| Ngày 1 (17/12) lập phiếu trước đăng ký | **17/12 = PILOT, không tính**; đo chính thức **18–31/12 = 14 ngày** |
| Chọn lại FINAL mỗi tuần (H0122) | **BỎ**: 18–31/12 FINAL cố định **MAJ3_BASE**; 24/12 chỉ đọc kết quả, không đổi FINAL; sau 31/12 mới xét theo tiêu chí đăng ký trước |
| Đổi hướng nhiều lần trong ngày (H0099→H0122) | Đã có nhật ký; ghi rõ trong sổ quyết định |
| Thiếu mã QD cho 2 mục live | Sổ đăng ký chỉ dẫn QD-104 — sẽ bổ sung dòng `owner_duyet = QD-104` (nếu chưa có) |
| Ngày thiếu dữ liệu | Quy ước: ngày thiếu đài/giải → **loại khỏi 14 ngày chính, ghi riêng**; không vá giữa kỳ |
| Không truy được số (chấm bị sửa ngày 1, mã chưa commit) | **Commit snapshot mã Hermes Platform ngay hôm nay** (để từ sau có băm) |

## 4. Hai phép so dùng sai nền — NHẬN VÀ TÍNH LẠI

**GPT-OSS (bỏ cách so với trung bình model):** dùng nền miền–ngày, b = |đuôi 2 số mọi giải|/100:
- gpt-oss-120b: 139/700 = 19,9 % · kỳ vọng theo nền **133** → **z = +0,61** (không tín hiệu)
- So với trước: nói 18,5 % là trung bình các model — sai nền (RM-18).
- không so Harness 41,1 % với webapp 19,9 % (cách chấm khác: 41,1 % là 「trong đuôi 2 số mọi giải của cả miền」 trên 180 ô 5 AI — vẫn cần đối chiếu lại định nghĩa chấm).

**Oracle gap (bỏ 23,9 % làm chỉ số):** nền đúng = P(ít nhất 1 trong k số trúng) = 1−(1−b)^k, từng ô:
- quan sát 116/180 = 64,4 %; nền ngẫu nhiên theo công thức **85,3 %** → **z = −7,9** (vì 5 model chọn trùng nhau nhiều, không độc lập).
- ⇒ chỉ số 23,9 % **rút**; nếu đo phải dùng nền theo số số khác nhau mỗi ô (k = số số khác nhau).

## 5. Đọc sai một cột webapp — RÚT LẠI

- Tên thật của cột: **«DĐ Sau KQ 🔄»** (không phải «ĐB sau KO»). Trang xếp số vào cột theo **nguồn chạy** từng dòng → dòng AI miền Nam cũng nằm đó dù MN không có miền trước.
- Suy luận «đoán lại sau KQ miền trước» (H0135/H0136) là **đọc sai chữ KO** → **rút lại**; bảng vẫn là chép từ ảnh (như Claude nói, chưa đối chiếu DB).

## 6. Việc nhỏ

- Cổng cửa sổ chọn bắt 13 chỗ: phần lớn là bảng của phép đo (60 ngày, W1–W5) — em đồng ý đây không phải vi phạm.
- Crontab bản sao còn 24 dòng: các dòng đều là job của webapp bản sao (`_v10646…`, `_v10979…`…), **chưa rà xong** xem có dòng nào gọi AI/Telegram — sẽ rà tiếp và tắt nếu có.
- Điểm đúng Claude ghi nhận: H0137 (n=1), H0113, H0099, H0138.

## 7. Chưa làm / chờ anh
- Chưa viết lại lịch sử git (cần anh duyệt); chưa lược chi tiết backup H0114–H0116; chưa bổ sung QD-104 vào sổ đăng ký; chưa commit mã Hermes Platform (làm ngay sau).
