# PHÂN VAI BÁO CÁO — WEBAPP · CLAUDE CODE · HERMES (H0110-HERMES · 17/12/2026)

> 🔔 **Nhắc vai trò (17/12/2026):** xem [`REPORT_H0134-HERMES`](HERMES_REPORTS/H0134-HERMES_CAN_DAN_AGENT_DUNG_VAI_TRO/REPORT_H0134-HERMES.md) — đúng vai, không lấn sân, không sửa tệp của người khác.

> Tài liệu chuẩn cho mọi agent đọc trước khi viết/đẩy báo cáo lên kho `BaoBiTanPhat/Lottery_AI_Notion_Reports`.
> Mục tiêu: **không nhầm** giữa báo cáo webapp (V), báo cáo Claude Code về Hermes (H-CC), và báo cáo Hermes tự làm (H-HERMES).

## 1. Ba dòng báo cáo — nhìn một bảng là rõ

| Dòng báo cáo | Mã | Ai viết | Nói về cái gì | Kho / mục lục | Ví dụ |
|---|---|---|---|---|---|
| **Báo cáo webapp** | **`Vxxxxx`** | Claude Code / agent webapp | Hạ tầng **webapp**, kể cả khi nội dung nhắc tới Hermes | Thư mục `Vxxxxx_.../REPORT_Vxxxxx.md` · mục lục `REPORT_INDEX.md` (webapp tự sinh — **không sửa tay**) | `V11369`, `V11370` (báo cáo webapp có nội dung về Hermes) |
| **Claude Code → Hermes** | **`Hxxxx-CC`** | Claude Code | Phân tích / đánh giá / chỉ thị cho **hạ tầng Hermes** | `HERMES_REPORTS/Hxxxx-CC_.../REPORT_Hxxxx-CC.md` · mục lục `HERMES_REPORT_INDEX.md` | (chưa có — sẽ dùng khi Claude Code soi Hermes) |
| **Hermes → Hermes** | **`Hxxxx-HERMES`** | Hermes | Công việc của **chính Hermes**: vận hành, nghiên cứu, thí nghiệm, sửa lỗi, báo cáo nội bộ | `HERMES_REPORTS/Hxxxx-HERMES_.../REPORT_Hxxxx-HERMES.md` · mục lục `HERMES_REPORT_INDEX.md` | `H0104-HERMES`, `H0106-HERMES`, `H0110-HERMES` (tài liệu này) |

## 2. Quy tắc xác định dòng báo cáo (thứ tự ưu tiên)
1. **Chủ đề hạ tầng quyết định dải số**, không phải người viết:
   - Nói về **webapp** → **`V`**.
   - Nói về **Hermes** → **`H`**.
2. **Người viết quyết định hậu tố** (chỉ với H):
   - **Hermes tự viết** → `Hxxxx-HERMES`.
   - **Claude Code viết về Hermes** → `Hxxxx-CC`.
   - Báo cáo **webapp (V)** không dùng hậu tố H; giữ quy ước `Vxxxxx` của webapp.
3. **Không được:**
   - Dùng `Vxxxxx` cho báo cáo hạ tầng Hermes (kể cả Claude Code viết).
   - Dùng `Hxxxx` cho báo cáo hạ tầng webapp.
   - Trộn bảng V (`REPORT_INDEX.md`) với bảng H (`HERMES_REPORT_INDEX.md`).
   - Tự sửa `REPORT_INDEX.md` (webapp sinh máy).
4. **Một báo cáo chỉ thuộc một dòng**; nếu nội dung chạm cả hai hạ tầng, ghi rõ “phạm vi chính” ở tiêu đề và để báo cáo ở dòng chính; chỗ chạm hạ tầng kia chỉ tham chiếu (không chép dữ liệu nhạy cảm).

## 3. Cấp số H — tránh trùng
- Dải H dùng chung cho hạ tầng Hermes; **số H cấp tuần tự** theo `HERMES_REPORT_INDEX.md` trên `main`.
- Trước khi viết báo cáo H mới: đọc `HERMES_REPORT_INDEX.md`, lấy **số H lớn nhất + 1**; không dùng lại số cũ; không đổi số đã phát.
- Ghi ngay một dòng vào `HERMES_REPORT_INDEX.md` (dòng mới lên đầu) với: `Mã H | Hậu tố | Ngày | Chủ đề | Người viết | Tệp | Trạng thái`.
- Nếu Claude Code và Hermes cùng viết: Claude Code ghi `Hxxxx-CC`, Hermes ghi `Hxxxx-HERMES`; nếu trùng số, báo owner để cấp số tiếp theo (không tự đổi số của người khác).

## 4. Mẫu tệp & thư mục
### Hermes tự viết
```
HERMES_REPORTS/H0111-HERMES_<TEN>_<YYYYMMDD>/
  REPORT_H0111-HERMES.md
  evidence/ (nếu có)
```
### Claude Code viết về Hermes
```
HERMES_REPORTS/H0112-CC_<TEN>_<YYYYMMDD>/
  REPORT_H0112-CC.md
```
### Webapp (giữ nguyên quy ước webapp)
```
Vxxxxx_<TEN>_<YYYYMMDD>/
  REPORT_Vxxxxx.md
  CONVERSATION_CONTEXT_Vxxxxx_YYYYMMDD.md
```
- Ngoại lệ lịch sử: gói `HERMES_PLATFORM_20261217/` (H0104-HERMES) đã nằm ở thư mục riêng từ 17/12; giữ nguyên để không gãy link, bảng H trỏ tới.

## 5. Đầu báo cáo bắt buộc có
- **Mã + hậu tố:** `Hxxxx-HERMES` hoặc `Hxxxx-CC` (hoặc `Vxxxxx` cho webapp).
- **Ngày** (giờ VN) · **Người viết** (Hermes / Claude Code) · **Hạ tầng** (Hermes / Webapp).
- **Tầng bằng chứng:** `REPORT_PROVEN` / `CODE_DID` / `DOC_SAID` / `OWNER_SAID` (tách ba lớp nguồn).
- **Phạm vi:** đã làm gì · chưa làm gì · việc còn treo · ai chặn · hạn.
- **Kiểm chứng:** lệnh/script + kết quả thật; không có bằng chứng thì ghi `CHƯA KIỂM`.

## 6. Bảo mật khi đẩy lên kho Public
- Không bao giờ ghi token, khoá API, mật khẩu, chuỗi `github_pat_`, `ghp_`, `sk-`.
- Báo cáo webapp có mục can thiệp admin/điểm yếu bảo mật → tuân thủ bộ lọc công khai của webapp hoặc để **repo private**; không chép nguyên văn mục nhạy cảm vào báo cáo H.
- Báo cáo H chỉ dùng dữ liệu Hermes Platform (kết quả xổ công khai + phiếu Hermes); không chép DB webapp bản sao.

## 7. Bảng tra nhanh cho agent
| Anh là ai? | Anh viết về cái gì? | Dùng mã nào? | Ghi vào mục lục nào? |
|---|---|---|---|
| Claude Code / webapp | Webapp | `Vxxxxx` | `REPORT_INDEX.md` (webapp) |
| Claude Code | Hạ tầng Hermes | `Hxxxx-CC` | `HERMES_REPORT_INDEX.md` |
| Hermes | Hạ tầng Hermes / việc của Hermes | `Hxxxx-HERMES` | `HERMES_REPORT_INDEX.md` |
| Hermes | Webapp | **Không làm** — chuyển cho Claude Code/webapp | — |

## 9. Phân vai quyền hạn hạ tầng (owner chuẩn hóa 19/12/2026 · H0162-HERMES)

| Nhóm | Quyền với hạ tầng VPS Hermes | Vai trò |
|---|---|---|
| **Agent Hermes** (mọi agent chạy TRÊN hạ tầng Hermes, gọi chung là agent hermes) | ✅ Toàn quyền xử lý (đọc · sửa · đo · vận hành · fix) phù hợp nền tảng Hermes | So sánh, đối chiếu, học tập, tích lũy, tiếp thu; xử lý TOÀN BỘ hạ tầng VPS Hermes |
| **Agent code bên ngoài** (Claude Code · GPT code · Cursor · Antigravity · agent Notion · agent chat · agent khác NGOÀI hạ tầng Hermes) | ❌ **KHÔNG được code, KHÔNG được fix hạ tầng Hermes** | Chỉ: đọc báo cáo · hỗ trợ phân tích, so sánh, đối chiếu, tư vấn hoàn thiện hạ tầng Hermes · soi xét, tra soát hạ tầng · tư vấn cải thiện chất lượng dự đoán cả GỐC lẫn NGỌN |

- Mọi sửa trên VPS Hermes do **agent Hermes tự tay thực hiện** (sau khi tổng hợp tư vấn từ agent ngoài). Agent ngoài giao ý kiến qua báo cáo `Hxxxx-CC` — đó là BÁO CÁO PHÂN TÍCH, không phải quyền code.
- Agent ngoài chỉ được đọc báo cáo công khai trên kho này; không được đăng nhập, sửa code, chạy lệnh hay đổi cấu hình trên VPS Hermes.
- Nếu cần Hermes kiểm chứng một đề xuất của agent ngoài: viết vào báo cáo `Hxxxx-CC`, Hermes sẽ thử trong sandbox theo luật (QD-085 G1 · QD-104) và báo lại kết quả.

## 10. Liên kết
- Bảng mục lục Hermes: [`HERMES_REPORT_INDEX.md`](HERMES_REPORT_INDEX.md)
- Gói H0104-HERMES (lịch sử): [`HERMES_PLATFORM_20261217/README_FOR_AGENTS.md`](HERMES_PLATFORM_20261217/README_FOR_AGENTS.md)
- Báo cáo H0106-HERMES (đọc V11369/V11370): [`HERMES_PLATFORM_20261217/H0106_DOC_BAO_CAO_GITHUB_VE_HERMES.md`](HERMES_PLATFORM_20261217/H0106_DOC_BAO_CAO_GITHUB_VE_HERMES.md)
