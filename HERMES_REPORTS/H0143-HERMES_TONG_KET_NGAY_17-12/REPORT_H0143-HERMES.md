# H0143-HERMES — TỔNG KẾT NGÀY 17/12/2026: LÀM GÌ · HỌC GÌ · TÍCH LUỸ GÌ (GỘP 2 PHIÊN)

**Ngày:** 17/12/2026 21:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0143-HERMES
**Căn cứ:** owner 17/12 ~21:00 (voice): «Tổng kết lại hôm nay làm gì, học gì, tích luỹ gì? Xem cho kỹ 2 phiên trò chuyện dùm anh… đừng làm rối không nhất quán».

---

# TỔNG KẾT NGÀY 17/12/2026 — LÀM GÌ · HỌC GÌ · TÍCH LUỸ GÌ

> Gộp **2 phiên** trong ngày (phiên sáng–chiều: H0060B→H0139 · phiên tối: H0140–H0142).
> Mọi số ở đây là bản **đã sửa** sau soát (ưu tiên H0139–H0142, không lặp lại số đã rút).

## 1. LÀM GÌ — theo khối giờ

| giờ | việc | mã |
|---|---|---|
| 08:00–09:45 | Chẩn đoán vì sao không có tin Telegram; gửi lại output; **chốt output đủ 5 sản phẩm**, tiền chỉ Song thủ 2 số (hoàn tác việc bỏ xiên/3 càng) | H0074–H0082 |
| 10:00–12:15 | Dừng pipeline trùng webapp (12 phiếu chung) → **dựng Hermes Platform riêng** (SQLite riêng, không đọc DB webapp); chạy live 3 miền 17/12; backtest 60 ngày 5 AI; sàng lọc 17 phương pháp; **5 cửa sổ 896 ô** (maj3_base +283,9M, z≈1,21 — chưa đủ); đọc báo cáo Claude: webapp thật ≈ ngẫu nhiên | H0083–H0098 |
| 12:25–13:05 | Hiểu P/L là thước đo đầu tư → bật live; **sửa thứ tự miền** MN 07:05 · MT 16:36 · MB 17:36; đúc kết quy trình + preflight miền trước | H0099–H0102 |
| 13:05–14:30 | GitHub MCP (403 → token irissnss) → push nhánh, PR #1 merge main; **quy ước hậu tố H** (`Hxxxx-HERMES` / `Hxxxx-CC` / `Vxxxxx`); bảng mục lục H; **phân vai báo cáo** (Claude đọc webapp, Hermes đẩy báo cáo GitHub) | H0103–H0110 |
| 14:20–15:00 | Sửa sau đánh giá Claude: dừng service bản sao, đăng ký bổ sung; tổng hợp toàn bộ hiện trạng; **lỗi backup Telegram** (gửi 6 tệp gồm DB webapp) → hoàn nguyên, tắt job, trở lại backup local | H0113–H0117 |
| 15:05–16:05 | **12 luồng live/shadow**; thêm luồng gốc; sửa quy tắc chọn FINAL; **kế hoạch đo 2 tuần** (sau đổi 18–31/12); phân vai, căn dặn agent | H0119–H0123 |
| 16:20–18:10 | Sandbox: 3 càng ghép BT (86,8 % nếu mua cả 10; ≈9,9 % chọn 1) · cổng «đủ kết quả» (2 lỗ) · «không nạp MN» · same_day (nhiễu) · số đủ ngày MN · kiểm MN→MT (p 0,92) · kiểm MB 17:36; gom báo cáo + kế hoạch; **chỉ thị Claude soi gốc rễ webapp**; đẩy H0124–H0135 lên GitHub | H0124–H0136 |
| 18:40–19:10 | Chấm sớm ngày 1 (18:50): **FINAL +9,55M**; đánh giá trúng/trượt + đề xuất test; phản hồi góp ý Claude (nhận sai đếm 15 ngày → 14) | H0136–H0138 |
| 19:15–19:35 | Trả lời soát Claude: **scrub chat_id / đường dẫn / tên biến .env**; xác nhận DB sao có bảng `users`+`password_hash`; chốt **17/12 = pilot, đo 18–31/12**; bỏ chọn FINAL mỗi tuần; tính lại nền GPT-OSS (z +0,61) và oracle gap; rút lại cột «ĐB sau KO» | H0139 |
| 20:05–21:00 | **Phiên 2:** scrub lại + đánh dấu thay thế ở index; sửa prompt cron 24/12 & 31/12; kiểm dữ liệu 17/12 đủ 3 miền; oracle gap tính đúng theo k (z **+1,17**, rút z −7,9); **đăng ký trước TN 14 ngày chính thức** (18–31/12); kiểm MAJ3_BASE 180 ô (đồng thuận 78,9 %); **lọc công khai trước push** (`kiem_cong_khai_truoc_push.py`); ablation 5 AI; sửa skill rút lại | H0140–H0142 |

## 2. HỌC GÌ — bài học đã thành luật/sổ

1. **Output là output, tiền là tiền** — output luôn đủ 5 sản phẩm; P/L chỉ tính Song thủ 2 số (lô + đề) (owner sửa 2 lần trong ngày).
2. **Nền so sánh phải đúng lớp (RM-18):**
   - Không so 1 số FINAL với 「≥1 trong 5 AI trúng」 → nền đúng `1−(1−b)^k` với **k = số số KHÁC nhau** (tính lại z +1,17; bản z −7,9 rút).
   - Không so model với «trung bình các model» → nền là **tỷ lệ đuôi miền–ngày** (GPT-OSS z +0,61 — không hơn ngẫu nhiên).
   - Không so 41,1 % (Hermes, 180 ô) với 19,9 % (webapp) — hai cách chấm khác nhau.
3. **Đăng ký trước mới tính:** phiếu MN 10:09 lập trước đăng ký 12:46 → **17/12 = pilot**; đo chính thức 18–31/12 = 14 ngày; không chọn lại FINAL theo tuần khi n nhỏ (42 ô).
4. **Không đọc cột webapp theo tên đoán** — cột thật «DĐ Sau KQ 🔄» theo **nguồn chạy**, không phải «đoán lại sau KQ miền trước» → rút lại (RL-134).
5. **Kho công khai phải lọc trước khi đẩy**: chat_id, đường dẫn máy, tên biến `.env` (đã scrub; lịch sử cũ chờ rewrite). **Không gửi DB qua Telegram** — bản sao có `users` + `password_hash`.
6. **Đếm ngày:** 17–31 = 15 ngày; 18–31 = 14 ngày.
7. **n nhỏ không kết luận** (n=1 ngày, 3 kỳ → không nói lợi thế); cảnh giác số «đẹp» (ROI +64,5 % hôm 17/12).
8. **3 càng ghép BT:** 86,8 % nếu mua cả 10 con → chọn 1 con chỉ ≈9,9 %; chưa được chứng minh thắng.
9. **Đồng thuận không đơn điệu:** 60 ngày — 5/5: 31,6 % · 4/5: 53,5 % · 3/5: 37,5 % · 2/5: 42,1 % (n nhỏ) → chưa có luật «càng đồng thuận càng tốt».

## 3. TÍCH LUỸ GÌ — tài sản để lại

- **Hermes Platform**: `hermes_platform.sqlite` (16k kết quả xổ, `hermes_results`), `hermes_predictions`, `hermes_bundles`, `hermes_eval`, ledger P/L; **12 luồng** chấm; mã snapshot commit **`ad40387`** (repo Lottery_AI_Test).
- **Số liệu nền:** 60 ngày 5 AI (180 ô) · 5 cửa sổ 896 ô · 180 ô đồng thuận · bảng GPT-OSS/55 model (nền miền–ngày) · oracle gap (z +1,17).
- **Đăng ký thí nghiệm:** 13 mục — thêm `TN-HERMES-2026-12-14NGAY-CHINHTHUC-18-31` (18–31/12; FINAL cố định MAJ3_BASE; SHADOW GPTOSS_BASE_MAJ; ngày thiếu loại khỏi mẫu chính; 24/12 rà, 31/12 tổng kết).
- **Sổ rút lại:** RL-132 (nền GPT-OSS) · RL-133 (oracle gap) · RL-134 (cột DĐ Sau KQ) + RL-131 (maj3_base in-selection, từ trước).
- **Báo cáo công khai:** H0124→H0142 trên GitHub `main` (commit tới `0ca209b`), `HERMES_REPORT_INDEX.md`; quy ước H; `PHAN_VAI_BAO_CAO.md`; `kiem_cong_khai_truoc_push.py`.
- **Kế hoạch:** đo 18–31/12 (FINAL cố định, không đổi giữa kỳ) → 24/12 rà soát → 31/12 tổng kết; sandbox T1–T11 (T8 dữ liệu, T9 ngưỡng đồng thuận, T10 oracle gap công bằng, T11 A/B prompt gốc).
- **Skill/công cụ:** sửa `lottery-ban-sao-van-hanh/references` (rút oracle z −7,9); cron 24/12 · 31/12 đã chỉnh; 2 bot Telegram (Hermes + DDXS) chạy ổn định.
- **Kết quả ngày 17/12 (pilot):** FINAL **+9,55M** (MN +18,35 · MT −6,0 · MB −2,8); BT 1/3 · Lô2 1/3 · X2 1/3; GPT5_ONLY +14,5M · KIMI_ONLY +14,45M; BASELINE −5,0M.

## 4. CÒN TREO — chờ anh

1. **Đồng ý viết lại lịch sử git + force-push** để xoá chat_id/đường dẫn trong commit cũ.
2. **Đổi mật khẩu 2 tài khoản webapp** (bản DB gửi Telegram 14:32 có `password_hash`); xoá file DB đã tải về máy.
3. Duyệt chạy sandbox: T2 (same_day lặp, ~$1–2) · T5 (vá 3 lỗ cổng) · T8/T9/T10 · T4 (3 càng) · T11 (A/B prompt).
4. Lược chi tiết backup H0114–H0116 trên GitHub; thống nhất bảng định nghĩa BT (73/74/75/76).
