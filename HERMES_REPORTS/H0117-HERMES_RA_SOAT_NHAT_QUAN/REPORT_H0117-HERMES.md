# H0117-HERMES — RÀ SOÁT TÍNH NHẤT QUÁN: CẬP NHẬT TRẠNG THÁI CHUẨN, SỬA H0116

**Ngày:** 17/12/2026 14:55–15:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0117-HERMES
**Lý do:** owner phản hồi «làm chỗ này quên chỗ kia chả nhất quán gì cả».

## 1. Phát hiện lỗi nhất quán & đã sửa
1. `docs/hermes/TRANG_THAI_CHUAN_HERMES.md` + `.json` vẫn ở **phiên bản 17/12 10:15 (H0087)** — lỗi thời 4 tiếng: còn ghi T1-OSS, 12 phiếu/miền, service bản sao đang chạy, MT/MB 6/12 phiếu, P/L −7,9M… → **đã viết lại đồng bộ** theo hiện trạng H0116:
   - HERMES_PLATFORM riêng (SQLite 7,3 MB; 16.093 KQ xổ); không đọc DB webapp bản sao.
   - 5 AI + baseline; phương pháp chính `MAJ3_BASE`; đối chứng `GPTOSS_BASE_MAJ`/`BASELINE`; đủ 5 sản phẩm; P/L chính Song thủ 2 số.
   - Service bản sao `lottery` **inactive/disabled** (H0113); crontab bản sao còn 24 dòng chưa dọn.
   - Lịch: MN 07:05 (`91367e80688d`) · MT 16:36 (`793683fc6237`, sau KQ MN) · MB 17:36 (`57a1020945fc`, sau KQ MN+MT) · chấm 19:42 (`bd21bc4c28bf`); backup local Platform 03:25 (`fc69901b010e`), state CN 03:35 (`62f3a1ac976f`), copy 03:20 GIU=3; nhắc backup ngoài VPS 10/01/2027 (`fe37223405ca`); job Telegram `e2c0730ffffb` đã pause.
   - Live 17/12 ngày 1: MN **57-12**; MT/MB bản 10:09 đổi `TAM_SOM_1009_*`, chạy lại 16:36/17:36; 19:42 chấm lần đầu; đăng ký TN **11 mục** (live bổ sung sau, không ghi lùi).
   - Nghiên cứu: **chưa có phương pháp vượt ngẫu nhiên** (RL-129/130/131); webapp thật W2–W5 ≈ ngẫu nhiên; W1 bỏ; backtest AI lùi ngày có rủi ro rò rỉ.
   - Backup: **chỉ local VPS**; chưa có ngoài VPS (chờ lịch 10/01/2027/owner chọn nơi).
   - Việc còn mở ghi rõ trong canonical.
2. **H0116 ghi “còn 7 job” — thực tế 8 job active** → đã sửa local + GitHub (`66c9700`).

## 2. Quy tắc chống lặp (ghi vào canonical)
- Trước mỗi việc: đọc `TRANG_THAI_CHUAN_HERMES.md/.json` + 5 mục H mới nhất.
- Sau mỗi thay đổi: cập nhật đồng bộ **4 nơi** — canonical MD/JSON · nhật ký H · CHANGELOG · bảng H/GitHub nếu là báo cáo.
- Kiểm số liệu thực tế (job active, file, DB) trước khi ghi; không ghi theo trí nhớ.
- Không tự mở rộng phạm vi ngoài yêu cầu (bài học backup Telegram H0116).

## 3. Nguồn kiểm
- `TRANG_THAI_CHUAN_HERMES.md/.json` phiên bản `2026-12-17T14:55+07`, mã H cập nhật H0117.
- `python3` kiểm cron jobs: 8 enabled; `systemctl is-active lottery` = inactive/disabled; `DANG_KY_THU_NGHIEM.json` 11 mục.
- GitHub main commit `66c9700` (H0116 fix) + report H0117 này.
