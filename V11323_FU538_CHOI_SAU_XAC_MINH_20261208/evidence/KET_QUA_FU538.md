# FU-538 — Lịch sử /choi khi kết quả bị sửa sau xác minh · cờ xác minh cũ · xác minh lại (08/12/2026)

> Theo bài TanPhatAI owner chuyển 08/12 ~11:32 (QD-100): «Vẫn nên có ca kiểm khi kết quả bị sửa sau xác minh hoặc cờ xác minh cũ.»
> Phép: `docs/phien_20261206/fu538/kiem_choi_sau_xac_minh.py` · đầu ra `kiem_choi_sau_xac_minh_out.txt`. Chỉ ĐỌC máy chủ (DB mode=ro); hàm của route
> `/api/admin/choi-history` (`_v10877_choi_history.compute_view`) chạy trên bản chép mô-đun **trùng sha máy chủ 8/8 tệp**, DB tạm dựng từ dữ liệu máy chủ
> 02 → 08/12. Không ghi máy chủ, không gọi API hãng AI, không đổi gì đang chạy.

## Kết quả từng ca

| ca | dựng trên bản chép | hàm đang phục vụ làm gì | đánh giá |
|---|---|---|---|
| C0 nền | dữ liệu thật 02 → 08/12 | 18/21 dòng đã dò · 30 số: dấu ✓/✗ + số nháy **trùng** bộ dò độc lập viết riêng | đúng |
| C1 sửa MỘT giải sau khi đã dò (cờ vẫn 1) | Cà Mau 07/12, giải sáu «8810» → «8800» | số 10 đổi ✓1 → ✗0 ngay lần mở trang kế tiếp; tiền nhận 4.900.000đ → 0; dòng lịch sử **không có dấu nào** cho biết kết quả đã đổi sau khi dò | chấm theo dữ liệu MỚI (đúng nếu là đính chính) — không để dấu vết |
| C2 cờ = 1 nhưng MẤT một đài | xoá dòng Đồng Tháp 07/12 | vẫn hiện ✓/✗ và tính tiền trên **2/3 đài** (chi 2.700.000đ → 1.800.000đ): hàm chỉ xét cờ + «có ít nhất một đài» | **KHÔNG ĐẠT** — lỗi tiềm ẩn |
| C3 dò lại | cờ về 0 rồi lại 1 (trên bản C1) | cờ 0 ⇒ chờ, không tính tiền; cờ 1 ⇒ hiện theo dữ liệu mới | đúng |
| C4 nguồn «trúng» khác | cột `actual_hit` của bảng đầu ra /choi | chỉ được GHI (lúc tính bảng), **không nơi nào đọc** (quét `web/backend` + `web/frontend`) | không phải nguồn hiển thị |

## Dữ liệu thật 60 ngày (10/10 → 08/12/2026 · DB máy chủ chỉ đọc)

| phép | kết quả | nghĩa |
|---|---|---|
| C5 miền-ngày cờ = 1 mà số đài < số đài trong mã (bảng 21 ô) | **0 / 177** | ca C2 chưa xảy ra lần nào |
| C6 dòng đài-ngày ghi LẠI sau giờ dò bundle | **0 / 389** | ca C1 chưa xảy ra lần nào (giờ ghi là lần ghi cuối; bảng không giữ giá trị cũ) |
| C7 đường mã xoá / ghi đè dòng kết quả | xoá: **0 chỗ** · ghi đè: 1 hàm (`save_lottery_result`, «INSERT OR REPLACE») gọi ở 7 chỗ | C1 có đường mã (cào lại / nhập tay); C2 chỉ xảy ra khi thao tác tay trên DB |

## Thử chặn (RM-15)

- Bộ dò độc lập bỏ một đài ⇒ C0 lệch 5 số (phép so bắt được sai khác).
- Bản vá THỬ trên bản chép (thêm điều kiện «đủ số đài theo mã») ⇒ đủ đài vẫn chấm, thiếu đài chuyển sang chờ; mã đang phục vụ thiếu đài vẫn chấm ⇒ phép C2
  phân biệt được mã đúng / mã sai. Bản vá thử **chỉ để chứng minh phép kiểm**, không phải mã cài.

## Đề xuất — chờ anh (không gấp: 0 lần trong 60 ngày)

1. **Vá C2:** `compute_view` chỉ chấm khi số đài ≥ số đài mong đợi — dùng ĐÚNG bảng mà bộ dò dùng khi đặt cờ (`scheduler.EXPECTED_STATION_COUNT`). Hai cách:
   (a) tách bảng đó ra một mô-đun nhỏ dùng chung (sửa 2 tệp, một nguồn) — em khuyến nghị; (b) chép bảng vào mô-đun lịch sử (nhanh, nhưng hai bản phải
   khớp — cần thêm phép kiểm). Đây là đổi hiển thị trong ca hiếm ⇒ cần ảnh duyệt (QD-086 C4) + phiếu cài 6 mục, cài sau 18:45.
2. **C1 (không khuyến nghị làm lúc này):** ghi chú «kết quả cập nhật sau khi dò» khi giờ ghi một đài muộn hơn giờ dò bundle. 0 lần / 60 ngày; phép C5 · C6
   chạy lại được bất cứ lúc nào bằng lệnh trên.
