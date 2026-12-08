# V11323 — FU-538: lịch sử /choi khi kết quả bị sửa sau xác minh · cờ xác minh cũ · xác minh lại — đo trên bản chép trùng sha máy chủ (08/12/2026)

> Phiên: 08/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc máy chủ (DB mode=ro + sha mã); hàm chạy trên bản chép;
> không cài, không đổi gì đang chạy. Căn cứ: QD-100 (owner 08/12 ~11:32 «Xem xử lý tiếp đi em» + bài TanPhatAI: «Vẫn nên có ca kiểm khi kết quả bị sửa sau xác minh hoặc cờ
> xác minh cũ»).

## 1. Tóm tắt

| ca | kết quả |
|---|---|
| C0 nền (02 → 08/12) | 18/21 dòng đã dò · 30 số — dấu ✓/✗ + số nháy của hàm trùng bộ dò độc lập |
| C1 sửa một giải sau khi dò (cờ vẫn 1) | hàm chấm lại theo dữ liệu MỚI ngay lần mở trang kế tiếp (số 10 ✓ → ✗, tiền 4,9 tr → 0) — **không để dấu vết** trên dòng |
| C2 cờ 1 nhưng mất một đài | **KHÔNG ĐẠT** — vẫn hiện ✓/✗ + tính tiền trên 2/3 đài (lỗi tiềm ẩn) |
| C3 dò lại (cờ 0 → 1) | đúng: cờ 0 ⇒ chờ, không tính tiền; cờ 1 ⇒ theo dữ liệu mới |
| C4 cột `actual_hit` | chỉ được ghi, không nơi nào đọc ⇒ không phải nguồn hiển thị |
| dữ liệu thật 60 ngày | C2 xảy ra **0/177** miền-ngày · C1 xảy ra **0/389** đài-ngày · không đường mã nào xoá dòng kết quả |

Đề xuất vá C2 (một nguồn số đài với bộ dò) — **chờ anh**, không gấp. Chi tiết: `evidence/KET_QUA_FU538.md`.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — kèm bài TanPhatAI (QD-100); câu liên quan: «Vẫn nên có ca kiểm khi kết quả bị sửa sau xác minh hoặc cờ xác minh cũ.» | YÊU_CẦU |

## 3. Đào bới / phát hiện

- Hàm lịch sử /choi KHÔNG lưu kết quả chấm: mỗi lần mở trang nó đếm lại đuôi từ bảng kết quả xổ ⇒ dữ liệu đổi là dấu đổi theo, không có dấu vết.
- Điều kiện chấm hiện nay: cờ dò của miền-ngày = 1 VÀ có ít nhất một đài — không so số đài với số đài mong đợi (bộ dò dùng bảng số đài theo miền × thứ
  khi đặt cờ, hàm lịch sử thì không).
- Ghi kết quả đi qua một hàm «INSERT OR REPLACE» (gọi ở 7 chỗ) ⇒ cào lại / nhập tay sau khi dò có thể ghi đè; không có đường mã nào xoá dòng kết quả.
- Cột `actual_hit` của bảng đầu ra /choi được ghi lúc tính bảng nhưng không nơi nào đọc (quét mã) — không gây lệch hiển thị.
- 60 ngày thật: 0 miền-ngày thiếu đài khi cờ = 1; 0 dòng kết quả ghi lại sau giờ dò ⇒ cả hai ca chưa xảy ra.

## 4. Hướng xử lý và vì sao chọn

- Đo trên bản chép mô-đun trùng sha máy chủ (8/8 tệp, kể cả các tệp được quét mã) — kết luận nói về mã đang chạy, không phải bản trong kho.
- Ca dựng bằng sửa DB tạm từ dữ liệu thật; so với bộ dò độc lập viết riêng; thử chặn cả hai phép chính (RM-15).
- Không vá ngay: đổi hiển thị (ca hiếm) cần ảnh duyệt + phiếu cài; 0 lần trong 60 ngày ⇒ không gấp.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| phép FU-538 | chưa có ca sửa sau dò / cờ cũ | `fu538/kiem_choi_sau_xac_minh.py` (T0 · T1 · C0–C7 · 2 thử chặn) | V11323 | 11 phép đạt · C2 không đạt (FINDING) |
| kết quả + đề xuất | — | `fu538/KET_QUA_FU538.md` | V11323 | — |

## 6. Cổng kiểm

- Không cài. Thử chặn: bộ dò độc lập bỏ một đài ⇒ C0 lệch 5 số; bản vá thử ⇒ đủ đài vẫn chấm, thiếu đài chuyển chờ. `_v11085` · `_v11088` · `_v11062 --kiem` ·
  `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bản chép thiếu một mô-đun phụ (`station_identity`) và đầu ra tiến trình con mặc định không phải UTF-8 — đã thêm vào danh sách chép + đối chiếu sha; chạy lại.

## 8. Gỡ về

- Không đổi gì đang chạy — không có gì để gỡ.

## 9. Theo dõi tiếp

- **Chờ anh:** vá C2 (cách a: tách bảng số đài ra mô-đun dùng chung — em khuyến nghị) — cần ảnh duyệt + phiếu cài. C1: em khuyến nghị CHƯA làm.
- FU-538 chuyển `MEASURED_BUT_NOT_FIXED` (hạn 13/12 giữ nguyên).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» + bài TanPhatAI (QD-100) | `SO_TUONG_TAC_OWNER.md` · `chi_thi_0812/BAI_TANPHATAI_0812_NGUYEN_VAN.md` |
| `CODE_DID` | chấm lại từ bảng kết quả mỗi lần đọc; điều kiện = cờ + ≥ 1 đài; ghi kết quả bằng INSERT OR REPLACE; actual_hit không ai đọc | `evidence/kiem_choi_sau_xac_minh_out.txt` (sha mã máy chủ 8/8) |
| `DOC_SAID` | mô tả hàm: «Cờ chỉ được đặt khi đủ đài + đủ giải» — đúng lúc ĐẶT cờ, nhưng hàm không kiểm lại khi ĐỌC | `_v10877_choi_history._da_do` (docstring) |

TanPhatAI cần làm: ghi FU-538 đo xong — C2 (cờ 1 mà mất đài ⇒ vẫn ✓/✗ + tính tiền trên đài còn lại) là lỗi tiềm ẩn 0 lần / 60 ngày, đề xuất vá chờ owner;
C1 chấm theo dữ liệu mới, không dấu vết, 0 lần / 60 ngày; không có mã đi trước tài liệu.
