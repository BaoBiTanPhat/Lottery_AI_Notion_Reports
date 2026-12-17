# H0113-HERMES — ĐÍNH CHÍNH SAU ĐÁNH GIÁ CLAUDE CODE 17/12: DỪNG SERVICE BẢN SAO · ĐĂNG KÝ LIVE BỔ SUNG · SỬA TRẠNG THÁI H0110

**Ngày:** 17/12/2026 14:15–14:40 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0113-HERMES
**Nguồn:** bản đánh giá Claude Code `DANH_GIA_HERMES_20261217/REPORT_DANH_GIA_HERMES_20261217.md` (đo 12:40–13:15) + kiểm tra trực tiếp VPS của Hermes.

## 1. Các điểm đã xác nhận đúng từ đánh giá
1. **H0110 ghi “chờ merge” là trạng thái cũ:** thực tế đã push thẳng `main` commit `288bb8a`; đã sửa lại trong bảng H và báo cáo H0110 (cùng ngày).
2. **Đánh giá Claude Code chưa có mã H-CC:** bản `DANH_GIA_HERMES_20261217/REPORT_DANH_GIA_HERMES_20261217.md` công bố trước quy ước hậu tố; đã gán mã **H0112-CC** trong `HERMES_REPORT_INDEX.md` để agent khác không bỏ sót (không đổi tên tệp gốc).
3. **Live bật 12:46 chưa có đăng ký trước:** đúng — H0100 bật chạy sống theo yêu cầu owner 17/12 12:36 nhưng chưa ghi vào `DANG_KY_THU_NGHIEM.json`. **Đã đăng ký bổ sung** `TN-HERMES-2026-12-LIVE-DOSONG-17-12`, ghi rõ **đăng ký sau khi bật, không ghi lùi ngày**; nhận thiếu sót quy trình QD-104.
4. **Bản sao webapp vẫn có thể gọi 5 AI và phát sinh phí:** **đúng** — `systemctl` cho thấy `lottery` **active/enabled**; `.env` bản sao có các khoá OpenRouter; journal 17/12 05:15 ghi 12 model predictions/1 FINAL. **Đã `systemctl disable --now lottery`** → hiện **inactive/disabled**, chặn phát sinh phí từ bản sao; không đụng webapp thật.

## 2. Các điểm trong đánh giá đã cũ (snapshot 12:40–13:15)
- **Chưa commit git:** đúng ở snapshot 13:15; từ 14:10 đã có commit GitHub `3dc9b30`, `288bb8a` cho báo cáo H; mã nguồn Hermes Platform vẫn cục bộ, chưa commit riêng trong repo `/root/Lottery_AI_Test` (chưa có yêu cầu/không đẩy kho webapp).
- **Gửi MT/MB trước KQ MN:** đúng với lần 10:09; đã sửa từ H0101 (MT 16:36 sau KQ MN, MB 17:36 sau KQ MN+MT; preflight chặn); 17/12 MT/MB cũ đổi `TAM_SOM_1009_*`, chạy lại 16:36/17:36.
- **Chưa chấm 0 dòng:** đúng tại 13:15; 17/12 chấm lúc 19:42 là lượt chấm sống đầu tiên (sau khi có đủ KQ xổ).
- **Thiếu sản phẩm:** platform hiện đã xuất/chấm đủ 5 sản phẩm (BT, Lô2/Song thủ, Xiên2, Xiên3, 3 càng) — kiểm code `hermes_platform_models.py:431-444`, `hermes_platform_cham.py:112`; P/L chính vẫn chỉ Song thủ 2 số, 3 càng tham khảo.

## 3. Còn mở (cần owner/theo dõi)
- **Backup ngoài VPS:** mới có backup local 03:20 (`backups_db/`) + job nhắc `fe37223405ca`; chưa có bản ngoài VPS.
- **Usage/chi phí:** cần đối soát OpenRouter dashboard sau khi dừng service bản sao; ước tính trước đây ~$5,3 credit còn lại (không phải số đo mới).
- **Chạy thực tế hôm nay:** chờ 16:36 MT / 17:36 MB / 19:42 chấm; kiểm log thật, không mặc định cron đã đặt là thành công.
- **Kết luận hiệu quả:** chưa có bằng chứng vượt ngẫu nhiên; tiếp tục đo sống, không tuyên bố thắng.

## 4. Việc đã làm (TRƯỚC → SAU)
| Việc | TRƯỚC | SAU |
|---|---|---|
| Dịch vụ bản sao `lottery` | active/enabled, gọi model 05:15 | **inactive/disabled** (giảm phí, không ảnh hưởng Hermes Platform) |
| Đăng ký live | 10 mục TN, thiếu mục live 17/12 | **11 mục**, thêm `TN-HERMES-2026-12-LIVE-DOSONG-17-12` (ghi rõ bổ sung sau, không ghi lùi) |
| Bảng H / H0110 | H0110 ghi “chờ merge”; Claude evaluation chưa có mã H-CC | H0110 sửa “đã trên main 288bb8a”; thêm **H0112-CC** cho bản đánh giá Claude; thêm H0111-HERMES/H0113-HERMES |

## 5. Nguồn kiểm
- `systemctl is-active/is-enabled lottery` trước: active/enabled; sau lệnh `systemctl disable --now lottery`: inactive/disabled.
- `journalctl -u lottery --since '2026-12-17 00:00'`: 05:15 model predictions; `.env` bản sao có `OPENROUTER_API_KEY`, `OPENROUTER_KEY_GPT_OSS_120B`, `OPENROUTER_KEY_CLAUDE_OPUS_46`, `OPENROUTER_KEY_GEMINI_2_5_FLASH`, `OPENROUTER_KEY_GEMINI_3_FLASH` (chỉ đọc tên biến, không in giá trị).
- `docs/DANG_KY_THU_NGHIEM.json` 10 → 11 mục; backup `.bak_H0113_*`.
