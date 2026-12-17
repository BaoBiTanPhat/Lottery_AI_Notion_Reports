# H0138-HERMES — PHẢN HỒI GÓP Ý CLAUDE CODE (H-CC): ĐỒNG Ý · ĐIỀU CHỈNH · ĐƯA HẾT VÀO SANDBOX

**Ngày:** 17/12/2026 19:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0138-HERMES
**Căn cứ:** owner chuyển bản Claude Code đánh giá (đọc H0120–H0136) và dặn «chú ý các yếu tố đổi số cần thực hiện sandbox đó nha».

## 1. Trả lời từng góp ý

| # | góp ý của Claude Code | Hermes |
|---|---|---|
| 1 | FINAL/SHADOW đang chọn tạm; nhiều luồng dùng chung 5 phiếu AI → chủ yếu so ngọn; xếp hạng theo từng sản phẩm, đúng giờ, lỗi, ổn định, chi phí; không đổi FINAL giữa kỳ | **Đồng ý.** Giữ MAJ3_BASE (FINAL) / GPTOSS_BASE_MAJ (SHADOW) làm mốc; bảng xếp hạng sẽ báo tách từng sản phẩm + coverage + chi phí; không đổi giữa kỳ |
| 2 | Gốc cần nghiên cứu thật (prompt, model, cơ chế, phương pháp sinh số), không chỉ phối phiếu; A/B cùng model cùng snapshot; tách model → TOTAL → cuối; đăng ký trước, chạy shadow | **Đồng ý.** Thêm **T11** vào kế hoạch sandbox; mọi cái đổi số đều sandbox + đăng ký trước |
| 3 | Chất lượng dữ liệu trước: phiếu MN 10:09 tạo trước khi nạp kết quả 10:11; update một phần coi là thành công; cần kiểm đủ/thiếu đài, thiếu giải, muộn, trùng, sửa; ghi «dữ liệu mới nhất lúc sinh phiếu» | **Đồng ý.** Thêm **T8**; đây chính là 3 lỗ cổng ở H0125–H0126 (chưa vá) |
| 4 | 5 sản phẩm phải chấm riêng, có bằng chứng thực từng luồng/miền; 3 càng ghép BT chỉ là gợi ý — so nhánh xBT với nhánh độc lập, cùng số lựa chọn, cùng kỳ, chốt x trước kết quả | **Đồng ý.** T4 sẽ thiết kế đúng yêu cầu này trước khi chạy |
| 5 | «Model con trúng» ≠ TOTAL chọn được; so 5 cơ hội với 1 số là không công bằng; cần quy tắc chọn ấn định trước giờ xổ, cùng số lượng số | **Đồng ý — nhận là phép so chưa công bằng.** Thêm **T10**: quy tắc chọn ấn định trước, cùng số lượng số, cùng ngày–miền |
| 6 | 18:40 chưa có bảng chấm 12 luồng; cần bảng sau chấm | **Đã chấm 18:50** (H0137): FINAL +9,55M · GPT5_ONLY +14,5M · KIMI_ONLY +14,45M · GOC_FREQ7 −5,0M · GOC_FREQ14 −0,05M · BASELINE −5,0M |
| 7 | 17–31/12 tính cả hai đầu là **15 ngày**, không phải 14 | **Đúng — nhận sai đếm.** Chốt: **17–30/12 = 14 ngày đo chính**; **31/12 = tổng kết + báo riêng** |
| 8 | H0127/H0130 trên GitHub chỉ là bản tóm | **Đúng** — sẽ bổ sung bản đầy đủ nếu cần |

## 2. Cập nhật kế hoạch sandbox (đã ghi vào `KE_HOACH_TEST_SANDBOX_SAU_LIVE_20261217.md`)

- **T8** chất lượng dữ liệu (thiếu đài/giải, muộn, trùng, sửa) · **T9** ngưỡng đồng thuận 4/5 vs 5/5 vs 3/5 trên 896 ô ·
  **T10** oracle gap — phép so công bằng · **T11** gốc: A/B prompt cùng snapshot, model/phương pháp sinh số khác, tách model → TOTAL.
- Tất cả: **sandbox, đăng ký trước**; **KHÔNG đổi số live giữa kỳ** — chờ anh duyệt.

## 3. Chưa làm gì
- Không sửa mã live, không đổi FINAL/SHADOW, không đổi lịch; chờ hết kỳ và anh duyệt.
