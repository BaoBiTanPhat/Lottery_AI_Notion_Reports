# H0123-HERMES — CHỐT KẾ HOẠCH ĐO SỐNG 2 TUẦN (17–31/12/2026) · MỐC RÀ SOÁT 24/12 & 31/12

**Ngày:** 17/12/2026 15:58–16:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0123-HERMES
**Căn cứ:** owner chuyển định hướng: đo live song song **hai tuần** để có cơ sở so sánh/quyết định hướng tiếp; tuần đầu rà soát vận hành + sàng lọc; hai tuần tổng hợp từng miền/sản phẩm/luồng; chưa chắc đủ chứng minh lợi thế lâu dài.

## 1. Mốc thời gian (giờ VN)
| Mốc | Ngày giờ | Việc | Job Hermes |
|---|---|---|---|
| Khởi đầu | 17/12/2026 | LIVE ngày 1: MN 57-12; MT 16:36; MB 17:36; chấm 19:42 | — |
| **Rà soát tuần 1** | **24/12/2026 20:10** | Coverage 7 ngày 17–24/12, thiếu/trễ/lỗi, đúng giờ khóa, đủ 5 sản phẩm, xếp hạng 12 luồng trên cùng kỳ hợp lệ, FINAL tạm vs SHADOW, chi phí; sàng lọc; nếu đổi FINAL cho tuần kế tiếp theo quy tắc H0122 | `ca5f6203ff52` (one-shot, Telegram owner) |
| **Tổng kết 2 tuần** | **31/12/2026 20:10** | Tổng hợp theo miền/sản phẩm/luồng 17–31/12; so sánh, lựa chọn tiếp tục/điều chỉnh/kiểm thêm; ghi rõ 2 tuần chỉ định hướng, chưa kết luận lợi thế lâu dài | `ce5ab03850bc` (one-shot, Telegram owner) |

- Các job đã tạo trong Hermes cron, timezone Asia/Ho_Chi_Minh, repeat 1, deliver `telegram:5005499003`; đã kiểm next run đúng **24/12 20:10** và **31/12 20:10**.
- Không đổi lịch live hằng ngày: MN 07:05 (`91367e80688d`) · MT 16:36 (`793683fc6237`) · MB 17:36 (`57a1020945fc`) · chấm 19:42 (`bd21bc4c28bf`).

## 2. Nguyên tắc trong 2 tuần
- Giữ các luồng hiện tại (12 luồng) chạy liên tục làm đường so sánh; FINAL tạm `MAJ3_BASE`, SHADOW `GPTOSS_BASE_MAJ`.
- Chấm đủ 5 sản phẩm (BT/Lô2/Xiên2/Xiên3/3 càng), mẫu số riêng từng sản phẩm; coverage `n/3 kỳ` báo riêng; **không tính 0 thắng/0 P/L cho kỳ thiếu** (H0122).
- Cải tiến gốc/ngọn thử trong sandbox/shadow, đăng ký trước; nếu sửa lỗi/thay phiên bản ghi rõ thời điểm, giữ lịch sử trước–sau; không đổi live giữa kỳ, không sửa số cũ.
- Sau tuần 1: sàng lọc + quyết định cho kỳ kế tiếp theo tiêu chí công bố. Sau 2 tuần: tổng kết, trình owner chọn tiếp tục/điều chỉnh/kiểm thêm; **không tuyên bố thắng lâu dài**.
- ~2.200 ô chỉ là ước lượng cho kết luận thống kê, không phải điều kiện cứng để nghiên cứu/sàng lọc.

## 3. Việc đã làm
- Tạo 2 cron one-shot: `ca5f6203ff52` (24/12 20:10), `ce5ab03850bc` (31/12 20:10).
- Cập nhật `DANG_KY_THU_NGHIEM.json` mục `TN-HERMES-2026-12-LIVE-DA-LUONG-17-12` thêm mốc rà soát 24/12 & tổng kết 31/12 (không đổi phương pháp).
- Ghi H0123 + canonical; đẩy bảng H + báo cáo lên `main` (commit sau khi đẩy).

## 4. Trạng thái lúc 16:00
- Chưa tới 16:36; MT/MB 17/12 vẫn `TAM_SOM_1009_*`; **0 dòng `hermes_eval`** 17/12.
- Sẽ kiểm log thực 16:36 MT, 17:36 MB, 19:42 chấm 12 luồng.
