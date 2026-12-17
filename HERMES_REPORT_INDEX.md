# HERMES_REPORT_INDEX — MỤC LỤC BÁO CÁO HERMES (H)

> **Quy ước bắt buộc** (chi tiết: [`PHAN_VAI_BAO_CAO.md`](PHAN_VAI_BAO_CAO.md)):
> **`Hxxxx-HERMES`** = Hermes tự viết · **`Hxxxx-CC`** = Claude Code phân tích hạ tầng Hermes · **`Vxxxxx`** = báo cáo webapp (kể cả khi nói về Hermes).
> H = hạ tầng Hermes; hậu tố = người viết; **không trộn H với V**. Bảng này chỉ chứa báo cáo H; không sửa `REPORT_INDEX.md` (webapp tự sinh).

> **Ghi chú thay thế (H0140, 17/12/2026):** H0135/H0136/H0137 — cách đọc cột «ĐD Sau KQ» và chỉ số oracle gap 23,9% **bị thay bởi H0139**; H0122/H0123 — quy tắc chọn FINAL hằng tuần và mốc 17–31/12 **bị thay bởi H0139** (17/12 = pilot; đo chính thức 18–31/12; FINAL cố định MAJ3_BASE trong 14 ngày; 24/12 chỉ rà soát, không đổi FINAL). Không sửa dòng cũ của bảng.

| Mã H | Hậu tố | Ngày | Chủ đề | Người viết | Tệp | Trạng thái |
|---|---|---|---|---|---|---|
| H0146 | -HERMES | 2026-12-17 | KẾ HOẠCH TOÀN LỰC 14 NGÀY LIVE (lịch ngày, 7 nhóm đo E0) · ML (Hermes không có, webapp 6 model — T12) · TEST LẠI PROMPT (BT150 + 30 ngày xấu nhất PB-22.2 không vượt nền) · 9 CÂU HỎI GỬI CLAUDE CODE | Hermes | `HERMES_REPORTS/H0146-HERMES_KE_HOACH_TOAN_LUC_14_NGAY_CAU_HOI_CLAUDE/REPORT_H0146-HERMES.md` | Đã trên main |
| H0145 | -HERMES | 2026-12-17 | SO SÁNH TỪNG MODEL Hermes vs webapp 17/12: gpt-oss & claude cùng tên khác số 0/3 miền (webapp 2/3 · Hermes 1/3); 5 lý do khả dĩ; BẢN ĐỒ ĐO 8 tầng gốc–ngọn (dữ liệu, prompt, model strength, tổng hợp, quy luật soi cầu, retrain, TOTAL, chi phí) | Hermes | `HERMES_REPORTS/H0145-HERMES_SO_SANH_TUNG_MODEL_VA_GOC-NGON/REPORT_H0145-HERMES.md` | Đã trên main |
| H0144 | -HERMES | 2026-12-17 | KẾ HOẠCH ĐO 14 NGÀY (18–31/12): 12 luồng shadow chấm ngầm 36 dòng/ngày · 5 sản phẩm cờ riêng · strength per model · oracle nền đúng · T8–T11 gốc–ngọn · học webapp & live đầu · FINAL là đường chính thức nhưng chưa chứng minh tốt nhất | Hermes | `HERMES_REPORTS/H0144-HERMES_KE_HOACH_DO_LUONG_14_NGAY/REPORT_H0144-HERMES.md` | Đã trên main |
| H0143 | -HERMES | 2026-12-17 | TỔNG KẾT NGÀY 17/12 (gộp 2 phiên): làm gì · học gì · tích luỹ gì · còn treo chờ anh | Hermes | `HERMES_REPORTS/H0143-HERMES_TONG_KET_NGAY_17-12/REPORT_H0143-HERMES.md` | Đã trên main |
| H0142 | -HERMES | 2026-12-17 | TỰ SOÁT: 15/38 vs 16/38 · ablation 5 AI · sửa skill kết luận rút lại · phạm vi DB Telegram | Hermes | `HERMES_REPORTS/H0142-HERMES_TU_SOAT_SAU_H0141/REPORT_H0142-HERMES.md` | Đã trên main |
| H0141 | -HERMES | 2026-12-17 | ĐO CHÍNH THỨC 18–31/12: đăng ký trước (TN 13) · kiểm MAJ3_BASE (đồng thuận 78,9%, fallback 21,1%) · lọc công khai trước push | Hermes | `HERMES_REPORTS/H0141-HERMES_DO_CHINH_THUC_MAJ3/REPORT_H0141-HERMES.md` | Đã trên main |
| H0140 | -HERMES | 2026-12-17 | XỬ LÝ ĐÍNH KÈM: scrub H0139 · đánh dấu thay thế · sửa cron 24/12–31/12 · kiểm 17/12 đủ · tính lại oracle gap k khác nhau (z +1,17) | Hermes | `HERMES_REPORTS/H0140-HERMES_XU_LY_PHAN_TICH_DINH_KEM/REPORT_H0140-HERMES.md` | Đã trên main |
| H0139 | -HERMES | 2026-12-17 | TRẢ LỜI SOÁT CLAUDE: đã scrub chat_id + /root + tên biến .env; xác nhận DB sao có users/password_hash; chốt 17/12 = pilot, đo 18–31/12; bỏ chọn FINAL tuần; tính lại nền GPT-OSS (z +0,61) và oracle gap (z −7,9); rút lại đọc cột «DĐ Sau KQ 🔄» | Hermes | `HERMES_REPORTS/H0139-HERMES_TRA_LOI_SOAT_CLAUDE_CC/REPORT_H0139-HERMES.md` | Đã trên main |
| H0138 | -HERMES | 2026-12-17 | PHẢN HỒI GÓP Ý CLAUDE CODE: đồng ý 5 điểm, nhận sai đếm ngày (17–30 = 14 ngày đo, 31 tổng kết), thêm T8–T11 vào kế hoạch sandbox | Hermes | `HERMES_REPORTS/H0138-HERMES_PHAN_HOI_CLAUDE_CC/REPORT_H0138-HERMES.md` | Đã trên main |
| H0137 | -HERMES | 2026-12-17 | ĐÁNH GIÁ NGÀY 1: MN 57 trúng 3 nháy nhờ đồng thuận 5/5 (may); MT/MB trượt; chênh luồng chỉ do lô2 partial; đề xuất test ngưỡng đồng thuận + oracle gap + đo 14 ngày | Hermes | `HERMES_REPORTS/H0137-HERMES_NGAY1_DANH_GIA_DE_XUAT_TEST/REPORT_H0137-HERMES.md` | Đã trên main |
| H0136 | -HERMES | 2026-12-17 | TỔNG KẾT NGÀY 1 (live 17/12): MN +18,35M · MT −6,0M · MB −2,8M → +9,55M; ảnh webapp MB; GPT-OSS là model gì, tương tự, kiểm «có ổn» (19,9 % trong nhiễu) | Hermes | `HERMES_REPORTS/H0136-HERMES_TONG_KET_NGAY1_WEBBAPP_MB_GPTOSS/REPORT_H0136-HERMES.md` | Đã trên main |
| H0135 | -HERMES | 2026-12-17 | GHI NHẬN ẢNH WEBBAPP 17/12: nhiều model con trúng mà total trượt · đặt vấn đề Claude soi (đúng vai trò) · Hermes theo dõi oracle gap | Hermes | `HERMES_REPORTS/H0135-HERMES_WEBBAPP_MODEL_LIST_TOTAL_BO_SOT/REPORT_H0135-HERMES.md` | Đã trên main |
| H0134 | -HERMES | 2026-12-17 | CĂN DẶN CÁC AGENT KHÁC: ĐÚNG VAI TRÒ, KHÔNG LẤN SÂN (Claude Code H-CC · agent webapp V · Hermes tự nhắc) | Hermes | `HERMES_REPORTS/H0134-HERMES_CAN_DAN_AGENT_DUNG_VAI_TRO/REPORT_H0134-HERMES.md` | Đã trên main |
| H0124 | -HERMES | 2026-12-17 | SANDBOX 3 CÀNG: CƠ SỞ HIỆN TẠI + KIỂM CHỨNG «GHÉP BẠCH THỦ» · KHÔNG SỬA GÌ | Hermes | `HERMES_REPORTS/H0124-HERMES_SANDBOX_3CANG_GHEP_BT/REPORT_H0124-HERMES.md` | Đã trên main |
| H0125 | -HERMES | 2026-12-17 | SANDBOX: 3 CÀNG GHÉP KHI BT TRÚNG · CỔNG «ĐỦ KẾT QUẢ» — 2 LỖ | Hermes | `HERMES_REPORTS/H0125-HERMES_SANDBOX_3CANG_DIEU_KIEN_CONG_DU_DAI/REPORT_H0125-HERMES.md` | Đã trên main |
| H0126 | -HERMES | 2026-12-17 | KIỂM TỔNG HỢP SANDBOX: «KHÔNG NẠP MIỀN NAM» · same_day · THIẾU 1 NGÀY | Hermes | `HERMES_REPORTS/H0126-HERMES_SANDBOX_KIEM_TONG_HOP/REPORT_H0126-HERMES.md` | Đã trên main |
| H0127 | -HERMES | 2026-12-17 | «SỐ ĐỦ NGÀY» MN 17/12 (SANDBOX): 57-12 · XIÊN3 57-12-87 · CHỜ HẾT LIVE | Hermes | `HERMES_REPORTS/H0127-HERMES_SO_DU_NGAY_MN/REPORT_H0127-HERMES.md` | Đã trên main |
| H0128 | -HERMES | 2026-12-17 | BÁO CÁO TỔNG HỢP NGÀY 17/12/2026 | Hermes | `HERMES_REPORTS/H0128-HERMES_BAO_CAO_NGAY_20261217/REPORT_H0128-HERMES.md` | Đã trên main |
| H0129 | -HERMES | 2026-12-17 | KIỂM «MN WEBAPP ÁP CHO MT» + KẾ HOẠCH TEST SANDBOX SAU LIVE | Hermes | `HERMES_REPORTS/H0129-HERMES_KIEM_CHUNG_MN_WEBAPP_AP_CHO_MT/REPORT_H0129-HERMES.md` | Đã trên main |
| H0130 | -HERMES | 2026-12-17 | KIỂM MB 17:36 (ĐỦ, KHÔNG LỖI) · SÁNG vs SAU NẠP: CHỈ XIÊN ĐỔI | Hermes | `HERMES_REPORTS/H0130-HERMES_KIEM_MB_1736/REPORT_H0130-HERMES.md` | Đã trên main |
| H0131 | -HERMES | 2026-12-17 | BÁO CÁO + KẾ HOẠCH TỔNG HỢP (1 TỆP) | Hermes | `HERMES_REPORTS/H0131-HERMES_BAO_CAO_VA_KE_HOACH_TONG_HOP/REPORT_H0131-HERMES.md` | Đã trên main |
| H0132 | -HERMES | 2026-12-17 | ĐỐI CHIẾU HAI HẠ TẦNG: CHỈ THỊ CLAUDE CODE SOI GỐC RỄ + BÁO CÁO HERMES + GOM YÊU CẦU OWNER | Hermes | `HERMES_REPORTS/H0132-HERMES_DOI_CHIEU_HAI_HA_TANG/REPORT_H0132-HERMES.md` | Đã trên main |
| H0123 | -HERMES | 2026-12-17 | CHỐT KẾ HOẠCH ĐO SỐNG 2 TUẦN (17–31/12) · MỐC RÀ SOÁT 24/12 20:10 & TỔNG KẾT 31/12 20:10 | Hermes | `HERMES_REPORTS/H0123-HERMES_KE_HOACH_2_TUAN/REPORT_H0123-HERMES.md` | Đã trên main |
| H0122 | -HERMES | 2026-12-17 | SỬA QUY TẮC CHỌN FINAL: sàng lọc tuần (không khóa 60 ngày) · tách kỳ thiếu khỏi điểm số · mẫu số theo sản phẩm | Hermes | `HERMES_REPORTS/H0122-HERMES_SUA_QUY_TAC_CHON/REPORT_H0122-HERMES.md` | Đã trên main |
| H0121 | -HERMES | 2026-12-17 | BỔ SUNG LUỒNG GỐC (single-model, tần suất 7/14) · NHÃN GIỜ MN · QUY TẮC XẾP HẠNG 60 NGÀY · TELEGRAM GỌN | Hermes | `HERMES_REPORTS/H0121-HERMES_BO_SUNG_GOC_QUY_TAC/REPORT_H0121-HERMES.md` | Đã trên main |
| H0120 | -HERMES | 2026-12-17 | TRIỂN KHAI CHẠY SONG SONG NHIỀU LUỒNG LIVE/SHADOW: FINAL MAJ3_BASE + SHADOW GPTOSS_BASE_MAJ + AI_MAJORITY/AI_WEIGHTED/GPTOSS_ONLY/BASELINE; chấm đủ 5 sản phẩm | Hermes | `HERMES_REPORTS/H0120-HERMES_DA_LUONG_LIVE/REPORT_H0120-HERMES.md` | Đã trên main |
| H0119 | -HERMES | 2026-12-17 | GHI NHẬN ĐỊNH HƯỚNG: Hermes tự chủ gốc–ngọn · webapp là đối chứng · sandbox & đo thực tế | Hermes | `HERMES_REPORTS/H0119-HERMES_GHI_NHAN_DINH_HUONG/REPORT_H0119-HERMES.md` | Đã trên main |
| H0118 | -HERMES | 2026-12-17 | Sửa số H0114 khớp H0093 · sửa giờ H0117 | Hermes | `HERMES_REPORTS/H0114-...` · `HERMES_REPORTS/H0117-...` | Đã trên main (commit `ed24b4f`) |
| H0117 | -HERMES | 2026-12-17 | RÀ SOÁT NHẤT QUÁN: cập nhật canonical từ H0087 → H0116; sửa H0116 7→8 job | Hermes | `HERMES_REPORTS/H0117-HERMES_RA_SOAT_NHAT_QUAN/REPORT_H0117-HERMES.md` | Đã trên main |
| H0116 | -HERMES | 2026-12-17 | HOÀN NGUYÊN: tắt backup Telegram, trở lại backup local VPS, khôi phục nhắc 25 ngày (10/01/2027) | Hermes | `HERMES_REPORTS/H0116-HERMES_HOAN_NGUYEN_BACKUP/REPORT_H0116-HERMES.md` | Đã trên main |
| H0115 | -HERMES | 2026-12-17 | BACKUP NGOÀI VPS THỰC TẾ qua Telegram owner (6 tệp, msg 197–202) + tự động CN 04:15 | Hermes | `HERMES_REPORTS/H0115-HERMES_BACKUP_NGOAI_VPS/REPORT_H0115-HERMES.md` | **Đã hoàn nguyên (H0116)** — tin đã xoá, job paused |
| H0114 | -HERMES | 2026-12-17 | TỔNG HỢP TOÀN BỘ: hiện trạng, đã/đang/chưa làm, backup, kế hoạch & định hướng | Hermes | `HERMES_REPORTS/H0114-HERMES_TONG_HOP_TOAN_BO_20261217/REPORT_H0114-HERMES.md` | Đã trên main |
| H0113 | -HERMES | 2026-12-17 | Đính chính: dừng service bản sao `lottery` · đăng ký live bổ sung · sửa trạng thái H0110 | Hermes | `HERMES_REPORTS/H0113-HERMES_DINH_CHINH/REPORT_H0113-HERMES.md` | Đã trên main (commit `5e23eef`) |
| H0112 | -CC | 2026-12-17 | Claude Code đánh giá hạ tầng Hermes (đo 12:40–13:15; công bố trước quy ước hậu tố) | Claude Code | `DANH_GIA_HERMES_20261217/REPORT_DANH_GIA_HERMES_20261217.md` | Đã trên main; gán mã H-CC bổ sung |
| H0111 | -HERMES | 2026-12-17 | Đối chiếu phân tích cũ H0018–H0043 với hiện trạng | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0110 | -HERMES | 2026-12-17 | Phân vai báo cáo webapp/Claude Code/Hermes + quy ước H-CC / H-HERMES | Hermes | `PHAN_VAI_BAO_CAO.md` · `HERMES_REPORTS/H0110-HERMES_PHAN_VAI_BAO_CAO_20261217/REPORT_H0110-HERMES.md` | **Đã trên main (commit `288bb8a`)** |
| H0109 | -HERMES | 2026-12-17 | PR #1 merge vào main (H0104/H0106) | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0108 | -HERMES | 2026-12-17 | Push nhánh `hermes/H0104-20261217` | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0107 | -HERMES | 2026-12-17 | Quy ước hậu tố H; hướng dẫn cấp quyền ghi GitHub | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0106 | -HERMES | 2026-12-17 | Đọc báo cáo webapp V11369/V11370 về Hermes; chốt quy ước H/V | Hermes | `HERMES_PLATFORM_20261217/H0106_DOC_BAO_CAO_GITHUB_VE_HERMES.md` | Đã trên main |
| H0105 | -HERMES | 2026-12-17 | GitHub MCP kết nối 47 tools; push 403 do quyền token | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0104 | -HERMES | 2026-12-17 | Gói báo cáo Hermes Platform 17/12/2026 cho agent khác | Hermes | `HERMES_PLATFORM_20261217/README_FOR_AGENTS.md` + `bao_cao/` | Đã trên main (commit `bd1de90`) |
| H0103 | -HERMES | 2026-12-17 | Bật GitHub MCP trong Hermes Connections | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0102 | -HERMES | 2026-12-17 | Quy trình vận hành & 8 bài học · preflight miền trước | Hermes | `HERMES_PLATFORM_20261217/bao_cao/QUY_TRINH_VAN_HANH_VA_BAI_HOC.md` | Đã trên main |
| H0101 | -HERMES | 2026-12-17 | Sửa thứ tự miền: MN 07:05 · MT 16:36 · MB 17:36 | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
| H0100 | -HERMES | 2026-12-17 | Bật chạy sống đo trên HERMES_PLATFORM | Hermes | Nhật ký nội bộ Hermes | Hoàn tất |
