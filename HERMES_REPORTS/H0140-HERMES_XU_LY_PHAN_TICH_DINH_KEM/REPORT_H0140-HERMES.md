# H0140-HERMES — XỬ LÝ PHÂN TÍCH ĐÍNH KÈM: SCRUB H0139 · ĐÁNH DẤU THAY THẾ · SỬA CRON · KIỂM 17/12 · TÍNH LẠI ORACLE GAP

**Ngày:** 17/12/2026 20:05–20:20 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0140-HERMES
**Căn cứ:** 2 bản phân tích owner chuyển (Claude Code đọc H0110–H0139 + bản phản biện độc lập) và chỉ thị «xử lý dùm anh».

## 1. LÀM NGAY — kết quả thật
| Việc | Kết quả |
|---|---|
| **Sửa H0139 lộ chat_id** | Đã thay chuỗi thật bằng `<chat_id>` trong `REPORT_H0139-HERMES.md`; thay cụm đường dẫn tuyệt đối nội bộ còn lại bằng «đường dẫn tuyệt đối nội bộ». Grep lại working tree: **0** chat_id thật, **0** đường dẫn tuyệt đối nội bộ, **0** chuỗi khoá thật (`github_pat_`/`ghp_`/`sk-...`). Chỉ còn chuỗi quy ước `sk-` trong `PHAN_VAI_BAO_CAO.md` (văn bản cấm ghi khoá — không phải khoá). |
| **Lịch sử git còn chat_id** | Chưa viết lại/force push — **chờ owner duyệt**. Các commit cũ vẫn còn; cần owner quyết định trước. |
| **Đánh dấu báo cáo bị thay thế** | Đã thêm ghi chú đầu `HERMES_REPORT_INDEX.md`: H0135/H0136/H0137 (cách đọc cột «ĐD Sau KQ»/oracle gap 23,9%) và H0122/H0123 (chọn FINAL tuần, mốc 17–31/12) **bị thay bởi H0139**; không sửa dòng cũ. |
| **Cron 24/12 & 31/12** | Đã sửa prompt 2 job khớp H0139: `ca5f6203ff52` 24/12 20:10 **rà soát giữa kỳ 18–24/12, KHÔNG đổi FINAL**; `ce5ab03850bc` 31/12 20:10 **tổng kết đợt chính thức 18–31/12**; 17/12 là pilot tách riêng. Next run giữ đúng 24/12 & 31/12. |
| **Kiểm dữ liệu 17/12** | Đủ 3 miền: MN 3 đài, MT 3 đài, MB 1 đài (`hermes_results`); 12 dòng `hermes_eval` mỗi miền; 47 bundle; ledger 12 dòng. **17/12 = pilot, không tính vào 14 ngày chính 18–31/12**; không vá live. |
| **Snapshot mã** | Local commit **`ad40387`** (`H0139: commit snapshot ma Hermes Platform`) đã có trên repo nội bộ; không đẩy code lên kho công khai. |
| **Crontab bản sao** | Đã rà 24 dòng active: tất cả là job webapp bản sao; job backup 03:20 (`_v11223_sao_luu_dem.py`) giữ; grep tĩnh các script theo lệnh cron **không thấy** chuỗi gọi AI/Telegram (`openrouter/api.telegram/sendMessage/goi_or/requests.post/tele_ddxs`). Chưa tắt dòng nào — chờ owner duyệt. |

## 2. Đo lường — sửa nền Oracle Gap
- **Tính lại từ 180 ô sandbox `run_60ngay_2026-12-16`** (chỉ 5 AI, bỏ baseline; `b = |tập đuôi 2 số mọi giải|/100`; `k` = số **số khác nhau** AI chọn mỗi ô; `p = 1−(1−b)^k`):
  - n = 180; quan sát **116/180 = 64,4%**;
  - kỳ vọng theo nền **108,72/180 = 60,4%**;
  - **z = +1,17** (không có ý nghĩa thống kê).
  - Phân bố k: 1 số: 19 ô · 2 số: 77 ô · 3 số: 78 ô · 4 số: 6 ô.
- ⇒ **RÚT LẠI** cách nêu cũ **z = −7,9 / gap 23,9%** (dùng k=5 độc lập, sai vì các AI chọn trùng nhau nhiều). Không dùng −7,9 làm kết luận Hermes yếu/hơn nền.
- **Ba con số BT 60 ngày (73/180, 76/180, 75/180)** vẫn cần lập bảng định nghĩa riêng (phương pháp/chấm khác nhau) — ghi việc 18–20/12, chưa gộp bừa.
- **Đã có:** QD-104 trong `owner_duyet` của 2 mục live; mẫu chấm đã tách coverage/kỳ hợp lệ/sản phẩm (H0122); báo cáo hằng ngày cần giữ mẫu cố định.

## 3. Còn cần OWNER duyệt — Hermes không tự làm
- Viết lại lịch sử git + force push để xoá chat_id/đường dẫn cũ (thao tác phá lịch sử).
- Đổi mật khẩu 2 tài khoản webapp + xoá file DB đã tải về máy (DB bản sao từng gửi Telegram có thể chứa `users.password_hash`).
- Các sandbox T2 (~$1–2), T4, T5, T8–T11; mọi thay đổi làm đổi số dự đoán.

## 4. Ngoài phạm vi Hermes
- IP VPS thật (57 tệp báo cáo Vxxxxx) và mảnh khoá ở V10814 thuộc **webapp/V** — Hermes không sửa; chuyển agent webapp/owner xử lý bằng bộ lọc công khai.

## 5. Chưa làm / còn mở
- Chưa lược chi tiết backup ở H0114–H0116 (đang chờ; nội dung không chứa khoá thật nhưng nên gọn).
- Chưa thống nhất 3 định nghĩa BT 60 ngày; chưa lập bảng raw records 17/12 đầy đủ; chưa làm test Self-Learning/Skill kiểm trạng thái tri thức.
- Không đổi FINAL/SHADOW/lịch live từ 18/12 đến 31/12; 17/12 chỉ pilot.
