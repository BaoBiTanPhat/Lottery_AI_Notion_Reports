# H0106 — ĐỌC BÁO CÁO GITHUB VỀ HERMES (V11369 · V11370) · CHỐT QUY ƯỚC H = HERMES, V = WEBAPP

**Ngày:** 17/12/2026 · **Mã H:** H0106 · **Việc:** đọc 2 báo cáo webapp có nhắc Hermes trên kho `BaoBiTanPhat/Lottery_AI_Notion_Reports`.

## 1. Quy ước số hiệu
- **`Hxxxx`** = báo cáo của **Hermes** (hạ tầng Hermes, `HERMES_PLATFORM`, `docs/hermes/`).
- **`Vxxxxx`** = báo cáo của **webapp** (kể cả khi nội dung nói về Hermes).
- Không trộn số H với số V; báo cáo Hermes đẩy lên GitHub sẽ có **bảng mục lục `HERMES_REPORT_INDEX.md`** (mã H, ngày, chủ đề, tệp, trạng thái).

## 2. Đã đọc (V — webapp; chỉ đọc)
| Mã | Tệp | Nội dung chính về Hermes |
|---|---|---|
| `V11369` | `V11369_HERMES_BAT_BAN_CHEP_DA_CO_CHUA_CO_20261215/REPORT_V11369.md` | Bàn giao Hermes 15/12: bản chép đã bật (DEPLOYED), 6/6 đài khớp; ~10,7k tệp đo kiểm; QD-104; **đã có/chưa có**: ghi GitHub không đường (đúng thiết kế), Notion chưa chặn ghi kỹ thuật, khoá dự đoán chưa đủ 3 AI, chưa có nguồn số chính thức để đối chứng, việc bảo mật hạ tầng chờ; FU-544 4 vế. |
| `V11370` | `V11370_QD104_HERMES_FU493_PHU_THUOC_D7_20261215/REPORT_V11370.md` | QD-104 vào sổ (Hermes cô lập, không vào đường chính thức, QD-084/085 G1 giữ cho chính thức); FU-493 phụ thuộc model: 10 model (combo-no-token không bỏ phiếu), thiếu tệp ML dừng cả lượt, LSTM ghi đè tệp đang phục vụ, 8 chỗ «thiếu mà báo đủ»; lịch Tết 2027 chưa công bố; sửa bộ đọc D7 đạt giả. |

## 3. Áp dụng cho Hermes (không sửa webapp)
1. **Không đọc DB webapp bản sao**, không ghi/chỉnh webapp; chỉ đọc V-report và CSV webapp thật do Claude xuất (read-only).
2. **Hạ tầng Hermes tự chịu trách nhiệm:** HERMES_PLATFORM (SQLite riêng, 16.093 dòng KQ xổ), cron 07:05 MN / 16:36 MT / 17:36 MB / 19:42 chấm; preflight miền trước; P/L là thước đo đầu tư.
3. **Nhắc lại việc chưa có từ V11369:** Notion chỉ đọc bằng luật chữ (chưa chặn kỹ thuật) — Hermes không ghi Notion; không dùng khoá của hệ thật; không tạo đường vào máy thật.
4. **GitHub:** owner đã cho phép xuất báo cáo; MCP `github` đã kết nối (47 tools). Quyền ghi repo `BaoBiTanPhat/...` đang thiếu (token `irissnss` bị 403) — chờ owner chọn repo/collaborator; gói H0104 + bảng H đã sẵn sàng.

## 4. Bảng mục lục Hermes (sẽ đẩy GitHub)
Tệp `HERMES_REPORT_INDEX.md` (trong gói `GITHUB_EXPORT_20261217/`): bảng H0104, H0105, H0106; các báo cáo H sau này thêm dòng mới, không sửa số cũ.

## 5. Nguồn
- `V11369_.../REPORT_V11369.md` (đã đọc 167 dòng, 17/12/2026).
- `V11370_.../REPORT_V11370.md` (đã đọc 202 dòng, 17/12/2026).
- `docs/hermes/GITHUB_EXPORT_20261217/REPORT_INDEX_HERMES.md`.
