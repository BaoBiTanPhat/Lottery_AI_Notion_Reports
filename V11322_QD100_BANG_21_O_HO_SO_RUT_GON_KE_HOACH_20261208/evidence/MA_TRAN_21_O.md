# Bảng 21 ô miền × thứ — cửa sổ theo A-10 câu 3–4 (QD-100 điểm 3) · 2026-12-08 11:55 · DB máy chủ (chỉ đọc) + mã

> Mọi ô: `REQUIREMENT_LOCKED · VALUE_PENDING_EVIDENCE` ⇒ **`NO_VERIFIED_WINDOW`** — không ô nào có bằng chứng ngoài mẫu theo ô; không lấp bằng mặc định toàn hệ;
> không tự duyệt ngưỡng (A-10 câu 4). «n cần» theo ô CHƯA tính: chưa có phép thử nào đăng ký cho ô (RM-21 cấm mượn n của thước khác; mở phép thử mới cần mã QD —
> PRJ-EXPERIMENT-GATE-001 · QD-085 G1). Mỗi ô chỉ có ~52 lượt xổ / năm.

| ô | đài (8 tuần gần nhất) | số đài (mã) | lượt 365 ngày | chính sách AI theo ô (mã `main.py`) | cửa sổ payload hiện tại | ngoài mẫu theo ô | trạng thái |
|---|---|---|---|---|---|---|---|
| MN × Thứ Hai | Cà Mau, TP. HCM, Đồng Tháp | 3 | 53 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Thứ Ba | Bạc Liêu, Bến Tre, Vũng Tàu | 3 | 52 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Thứ Tư | Cần Thơ, Sóc Trăng, Đồng Nai | 3 | 52 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Thứ Năm | An Giang, Bình Thuận, Tây Ninh | 3 | 52 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Thứ Sáu | Bình Dương, Trà Vinh, Vĩnh Long | 3 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Thứ Bảy | Bình Phước, Hậu Giang, Long An, TP. HCM | 4 | 52 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MN × Chủ Nhật | Kiên Giang, Tiền Giang, Đà Lạt | 3 | 52 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Hai | Phú Yên, Thừa Thiên Huế | 2 | 53 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Ba | Quảng Nam, Đắk Lắk | 2 | 52 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Tư | Khánh Hòa, Đà Nẵng | 2 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Năm | Bình Định, Quảng Bình, Quảng Trị | 3 | 52 | AI_PRIMARY | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Sáu | Gia Lai, Ninh Thuận | 2 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Thứ Bảy | Quảng Ngãi, Đà Nẵng, Đắk Nông | 3 | 52 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MT × Chủ Nhật | Khánh Hòa, Kon Tum, Thừa Thiên Huế | 3 | 52 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Hai | Hà Nội | 1 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Ba | Quảng Ninh | 1 | 51 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Tư | Bắc Ninh | 1 | 51 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Năm | Hà Nội | 1 | 51 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Sáu | Hải Phòng | 1 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Thứ Bảy | Nam Định | 1 | 52 | AI_SUPPORT | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |
| MB × Chủ Nhật | Thái Bình | 1 | 52 | AI_BLOCKED | mặc định toàn hệ | không có | **NO_VERIFIED_WINDOW** |

- Cột «chính sách AI theo ô» là bảng trong `main._get_ai_policy_for_region_weekday` (chỉ có chiều miền × thứ, KHÔNG có chiều cửa sổ); `main.py`: 1 chỗ gọi, trong ['_materialize_wave1_control_surfaces_daily'] — hàm ghi bảng QUAN SÁT ngày đã đóng, không vào phiếu / số; cũng là một luật theo ô chưa có bằng chứng (ghi nhận, không phải cửa sổ).
- Ứng viên lịch sử 1W–8W · 12W · 16W: chỉ là `HISTORICAL_CANDIDATES_TO_REVALIDATE` (backtest trong mẫu) — A-10 câu 3.
- Phép toàn hệ ngoài mẫu duy nhất (V11212, nguồn xổ 2020–2026): không có quy luật khai thác được — không lắp theo ô.
- Đài 8 tuần nhiều hơn số đài trong mã ở: không ô nào (đổi lịch / đài phụ — chỉ ghi nhận, không sửa).

BANG_21_O=XONG · 21/21 ô NO_VERIFIED_WINDOW · cột đài DB «station»
