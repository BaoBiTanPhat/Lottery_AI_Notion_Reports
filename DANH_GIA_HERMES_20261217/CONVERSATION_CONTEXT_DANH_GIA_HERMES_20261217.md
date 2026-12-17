# Ngữ cảnh phiên — Đánh giá Hermes (17/12/2026)

> Việc **phân tích, chỉ đọc**. Không mang số V vì không đổi gì trong kho `Lottery_AI_Test` hay trên máy nào (cùng kiểu với thư mục `AUDIT_IDE_01_05_…`).
> Báo cáo chính: `REPORT_DANH_GIA_HERMES_20261217.md` (bản đã lọc cho kho công khai).

## 1. Owner nói gì (nguyên văn, giờ Việt Nam)

| giờ | nguyên văn | loại |
|---|---|---|
| 17/12 12:17:17 | *«đừng lẫn lộn giữa phân tích báo cáo với xử lý nha em.»* | CHIA_SẺ (cách làm) |
| 17/12 12:51:45 | *«em đọc tài liệu notion , đọc code báo cáo của dự án vps hermes toàn bộ phân tích đánh giá hermes đã lafmg được gi làm tới đâu? có chỗ nào thiếu sót, chưa đạt không phân tích đánh giá nhận xét dùm anh thử nhé»* | YÊU_CẦU |
| 17/12 13:23:22 | *«kết nối với githubs report như nào em , cần agents của hermes cũng kết nối vào githubs report để đọc các báo cáo và đẩy báo cáo lên tập trung ở đây để các agent cùng soi cùng phân tích cho thuận tiện hơn ah em ⏎ bảng báo cáo trên em đẩy lên githubs report và vps hermes dùm anh luôn nha em»* | HỎI + YÊU_CẦU |

## 2. Agent đã làm gì

1. **Đọc ba nguồn, chỉ đọc:**
   - trang Notion của Hermes;
   - kho `Lottery_AI_Test`: sổ HM, FU-544, hồ sơ bàn giao;
   - máy Hermes: dịch vụ, cron, sổ H, nhật ký phiên, tệp nền tảng.

   Ba tác tử con đọc song song. Agent kiểm lại tại chỗ những điểm nặng nhất (khoảng 13:15–13:17): cron đang bật, sổ đăng ký thử nghiệm, git log, lịch khởi động lại dịch vụ.
2. **Viết báo cáo đánh giá:** đã giao gì · đã làm được gì · từng yêu cầu tới đâu · thiếu sót · nhận xét. Mỗi ý kèm nguồn và tầng (`DOC_SAID` / `RUNTIME` / `FILE`).
3. **Đẩy bản đầy đủ lên máy Hermes**, 13:27. Thư mục `docs/ban_giao_hermes/DANH_GIA_HERMES_20261217/`, 4 tệp, mã băm khớp 4/4. Agent không commit gì trên máy Hermes.
4. **Lập bản công khai:** bỏ chi tiết an toàn máy, rồi chạy bộ lọc và các cổng của kho công khai trước khi đẩy.

## 3. Vướng vấp

- Một tác tử con đếm **8** lần khởi động lại dịch vụ ngày 16/12. Agent đếm lại trên nhật ký hệ thống được **9**, sót lượt 09:23. Báo cáo ghi 9.
- Bản nháp ghi nhầm giờ kiểm lại là «13:45–13:55»; giờ thật khoảng 13:15–13:17. Đã sửa trước khi nộp.
- Khi so mã băm, bản trên Windows có thêm dấu `*` (chế độ nhị phân), nên phép so thô báo lệch. So riêng phần mã băm và tên tệp thì khớp 4/4.

## 4. Ba lớp nguồn

- `OWNER_SAID`: mục 1 ở trên.
- `CODE_DID`: không có — việc này không đổi mã hay dữ liệu nào.
- `DOC_SAID` / `RUNTIME`: ghi theo từng dòng trong báo cáo chính.

TanPhatAI cần làm: không có — đây là bản phân tích; không đổi gì trong kho hay trên máy nào.
