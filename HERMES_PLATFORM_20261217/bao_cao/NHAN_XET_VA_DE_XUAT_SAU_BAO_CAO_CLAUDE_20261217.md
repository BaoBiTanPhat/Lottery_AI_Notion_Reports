# NHẬN XÉT & ĐỀ XUẤT HERMES SAU BÁO CÁO CLAUDE CODE (H0099 · 17/12/2026)

## 1. Phân biệt hạ tầng
- Báo cáo Claude Code 17/12 soi **webapp thật (production)** — 5 câu trong `CAU_HOI_CAN_XAC_NHAN.md` là câu hỏi cho chủ webapp/Claude, **không phải câu hỏi cho Hermes**. Hermes không hỏi owner về webapp nữa; dùng báo cáo làm **thước đối chiếu đọc-only**.
- Hermes chỉ quyết định trên **hạ tầng Hermes**: `HERMES_PLATFORM` (SQLite riêng, 16.093 dòng kết quả xổ), không đọc `predictions`/`final_bundles` webapp bản sao.

## 2. Đã kiểm tra đối chiếu (file thật Claude xuất)
- `final_bundles_5cua_so.csv`: 864 dòng; W1 **52 trước / 92 sau giờ xổ**; W2–W5 **180/180 trước giờ xổ mỗi cửa sổ** (720/720 sạch) — khớp báo cáo.
- Tự cộng từ CSV: W2–W5 **−68.850.000đ/720 ô**, khớp báo cáo; W1 chỉ 52 ô sống +15,55M (92 ô sau ngày loại).
- `so_sanh_ban_chep.csv`: 7 dòng lệch (2 thiếu 15/12 MT/MB, 1 metadata 15/12 MN, 3 bộ số 16/12, 17/12 MN); 870/875 trùng khít tới 15/12 — khớp RL-129.
- Webapp thật W2–W5 ≈ ngẫu nhiên (ROI −2,06% vs kỳ vọng ngẫu nhiên −2,07%, z≈0,00) — khớp báo cáo.

## 3. Nhận xét của Hermes
1. **Không có bằng chứng Hermes hơn webapp hay hơn chọn ngẫu nhiên.** Webapp thật W2–W5 ≈ ngẫu nhiên; ứng viên Hermes `maj3_base` chọn trong W3–W5 (in-selection), ngoài cửa sổ W1+W2 chỉ +73,0M, z≈1,1.
2. **Backtest gọi 5 AI lùi ngày có rủi ro rò rỉ kiến thức** (`[CHƯA KIỂM]`): không dùng làm bằng chứng tuyệt đối; chỉ **forward paper** mới sạch.
3. **W1 webapp bỏ khỏi so sánh sống**; dùng W2–W5 (720 ô) làm chuẩn lịch sử.
4. **Bản sao ≠ webapp thật từ 16/12** (H0059); từ nay mọi so sánh webapp dùng CSV thật, không dùng bản sao.
5. **Live đang tắt; 17/12 không tính tiền**; không tiêu thêm credit cho backtest lùi ngày.

## 4. Đề xuất cho Hermes (trong thẩm quyền QD-104 — không đụng webapp)
| # | Việc | Ai làm / khi nào |
|---|---|---|
| 1 | Chốt nền so sánh lịch sử: W2–W5 720 ô + CSV webapp thật (read-only); bỏ W1 webapp; lưu `webapp_that_benchmark` riêng trong HERMES_PLATFORM | Hermes, ngay |
| 2 | Giữ **live tắt**, không Telegram/FINAL, không tính tiền; không chạy thêm backtest lùi ngày tốn credit | Hermes, bây giờ |
| 3 | Chuyển sang **paper-forward không tiền**: từ phiên kế tiếp, 5 AI sinh phiếu trước T-chốt, lưu DB Hermes; đánh giá `maj3_base`, `gptoss_base_maj`, baseline so với **chọn ngẫu nhiên**; đăng ký trước trong `DANG_KY_THU_NGHIEM.json` (QD-104), không đổi quy tắc giữa kỳ | Hermes, cần owner duyệt bắt đầu; ~$0,07/ngày (~$2/tháng), báo cáo tháng |
| 4 | Không đuổi theo 60 ngày: muốn phân biệt ROI +4,4% với nền −2,07% cần ~2.200 ô ≈ 2 năm; chấp nhận INCONCLUSIVE nếu chưa đủ | Hermes |
| 5 | Giữ nhất quán: một nguồn sự thật, một sổ P/L chuẩn; không đọc DB bản sao; không sửa webapp | Hermes |

## 5. Kết luận một dòng
Báo cáo Claude xác nhận **chưa có phương pháp nào (webapp thật hay Hermes) vượt được chọn số ngẫu nhiên**; Hermes nên **dừng backtest lùi ngày, giữ live tắt, chỉ theo dõi giấy (paper) đăng ký trước** nếu muốn tiếp tục nghiêm túc.
