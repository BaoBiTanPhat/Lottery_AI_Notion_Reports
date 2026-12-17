# H0110-HERMES — PHÂN VAI BÁO CÁO WEBAPP · CLAUDE CODE · HERMES

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Tầng:** `DOC_SAID` + `OWNER_SAID` (17/12/2026)
**Mục đích:** chuẩn hoá cách đánh số, đặt tên, xếp mục lục và đẩy báo cáo lên kho `BaoBiTanPhat/Lottery_AI_Notion_Reports` để các agent không nhầm giữa báo cáo webapp (V), Claude Code về Hermes (H-CC), và Hermes tự báo cáo (H-HERMES).

## 1. Quy ước chốt
- **`Vxxxxx`** = báo cáo **webapp** (kể cả khi nội dung nói về Hermes). Do Claude Code/agent webapp viết; mục lục `REPORT_INDEX.md` của webapp (máy sinh — không sửa tay).
- **`Hxxxx-CC`** = báo cáo **Claude Code phân tích/đánh giá hạ tầng Hermes**.
- **`Hxxxx-HERMES`** = báo cáo **Hermes tự làm** (vận hành, nghiên cứu, thí nghiệm, sửa lỗi…).
- Dải H dùng chung cho hạ tầng Hermes; số H cấp tuần tự theo `HERMES_REPORT_INDEX.md`; không dùng lại số cũ; không đổi số đã phát.

## 2. Thư mục & mẫu
- Hermes: `HERMES_REPORTS/Hxxxx-HERMES_<TEN>_<YYYYMMDD>/REPORT_Hxxxx-HERMES.md`
- Claude Code về Hermes: `HERMES_REPORTS/Hxxxx-CC_<TEN>_<YYYYMMDD>/REPORT_Hxxxx-CC.md`
- Webapp: giữ nguyên `Vxxxxx_<TEN>_<YYYYMMDD>/REPORT_Vxxxxx.md` (không đổi).
- Ngoại lệ lịch sử: gói `HERMES_PLATFORM_20261217/` (H0104-HERMES) giữ nguyên; bảng H trỏ tới.
- Đầu báo cáo bắt buộc: mã + hậu tố · ngày VN · người viết · hạ tầng · tầng bằng chứng (`OWNER_SAID`/`CODE_DID`/`DOC_SAID`/`REPORT_PROVEN`) · phạm vi đã làm/chưa làm · kiểm chứng thật · việc còn treo/ai chặn/hạn.
- Bảo mật: không token/khoá/mật khẩu; báo cáo webapp nhạy cảm không chép nguyên văn sang H; H chỉ dùng dữ liệu Hermes Platform + kết quả xổ công khai.

## 3. Trạng thái hiện tại (17/12/2026)
- Bảng H: `HERMES_REPORT_INDEX.md` trên `main` — các dòng H0100-H0106 là **H-HERMES** (ghi rõ hậu tố trong bảng).
- Chưa có báo cáo `H-CC` nào; khi Claude Code soi hạ tầng Hermes sẽ dùng `Hxxxx-CC`.
- Báo cáo webapp V11369/V11370 (về bàn giao/quan hệ Hermes) vẫn là **V — webapp**, không phải H.
- Tài liệu chuẩn: `PHAN_VAI_BAO_CAO.md` ở gốc repo report; bảng H dẫn link tới tài liệu này.

## 4. Việc đã làm
- Tạo `PHAN_VAI_BAO_CAO.md` (gốc repo) + `HERMES_REPORTS/H0110-HERMES_PHAN_VAI_BAO_CAO_20261217/REPORT_H0110-HERMES.md`.
- Cập nhật `HERMES_REPORT_INDEX.md`: thêm cột hậu tố/người viết, thêm H0110-HERMES, dẫn link tài liệu; không sửa `REPORT_INDEX.md` (webapp).
- Commit + push nhánh `hermes/H0110-phan-vai-bao-cao`; **đã push thẳng main commit `288bb8a`**; trạng thái “chờ merge” đã sửa ngày 17/12 (H0113).

## 5. Nguồn
- Owner 17/12/2026: «tổng hợp lại phân vai báo cáo cho chuẩn chỉnh và đẩy lên report để các agent hiểu… tránh nhầm lẫn giữa báo cáo của claudecode cho webapp, claudecode cho hermes, và chính em báo cáo cho chính mình».
- `PHAN_VAI_BAO_CAO.md` · `HERMES_REPORT_INDEX.md` · `docs/hermes/H0106_DOC_BAO_CAO_GITHUB_VE_HERMES.md`.
