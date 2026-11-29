# V10821 — Ngày-1 RULES-FIRST + TOTAL-V2 shadow (18/07/2026)

**Owner flag 19:39:** "Total và /choi cần có 1 phương pháp mới với tín hiệu dàn trải ở các model và ở bt và số phụ? cần kiểm tra và có kế hoạch cụ thể."

**Ngày-1 trial V10820 (PB-18.1):**
- Tuân thủ 21/21 main trong danh sách rules (100%, baseline 24-30%); biến-thể phụ 0/21.
- LLM official any 15/21 (MN 6/7 · MT 5/7 với 2 WIN · MB 4/7); bầy shadow bám 67 ngoài rules — 67 KHÔNG về.
- GĐB-đảo: ứng viên 54 VỀ lô MB ngay ngày-1 (mai theo dõi 62).
- Hệ thống sạch: 28 trace PB-18.1, 0 lỗi journal, scorer + eval đủ.
- **Điểm trừ: bundle BT 0/3** — MN số 13 VỀ nằm 2 main + 2 phụ mà bundle chốt 31 (7 phiếu main); MB 86 VỀ nằm 1 main + 3 phụ mà chốt 93. Tầng vote cũ chỉ đếm main, số phụ chìm, không neo rules.

**Backtest 165 ngày (leak-safe 0%):** M2s COVERAGE-RULES (1 model = 1 phiếu mỗi số chạm kể cả phụ + ưu tiên số trong rules) BT-lô **MN 48.6% / MT 44.3% / MB 32.9%** vs bundle hiện tại 42.9/39.3/21.4; 60 ngày gần +10/+8.3/+15pp. DÀN-4 any MN 88.6/MT 82.9/MB 68.6.

> ⚠ **RÚT LẠI — RL-064 (29/11/2026, V11217):** backtest 165 ngày M2s COVERAGE-RULES «leak-safe … thắng bundle +5.7→+11.6pp BT» (và «60d gần +10/+8.3/+15pp») — SAI: backtest dựng bằng union MRE SAU giờ xổ (V10874 đo «Union hậu-xổ thổi phồng ~+12pp»), nên mọi số backtest trong khung này (kể cả các biến thể V10823/V10824) không dùng làm căn cứ. Lane trước giờ xổ 21/07→28/11 (n 381): M2s − M0 bạch thủ −0,26pp (KTC95 −6,3…+5,8) ⇒ phán quyết `KHONG_DAT` · quyết định đã dựa vào: chọn M2s làm phương pháp lane — luồng số CHƠI mỗi ngày của owner — cùng shadow TOTAL-V2 để đo tiến; không đổi writer official; owner còn đặt tiền thật tới 01/08 (V10945) nhưng trong kho không có bằng chứng owner đã đặt theo lane · tái lập: kho riêng `docs/g2_20261129/dot2b/scripts/pq_v10821.py` · `pb_v10821.py`.

**Đã deploy (shadow, ZERO đụng /du-doan //choi/writer):** bảng `v10821_total_v2_daily` (backfill 471 rows) + cron 19:14 + API `/api/admin/total-v2` + panel 🧮 TOTAL-V2 /monitoring (60s). Restart gate chờ daily-eval xong; hash 3 bảng IDENTICAL + eval natural growth.

**Kế hoạch:** forward 19→28/07 đọc cùng cửa sổ trial V10820. 25/07 giữa kỳ (M2s−M0 giữ dấu +). **28/07 chốt: ≥ +5pp BT gộp 3 miền → trình owner ký promote scoring bundle = coverage-rules (/choi tự hưởng); ≤ +2pp → đóng giữ M0.** Play-style dàn-4 cho /choi = kèo vốn riêng owner quyết sau.

**Chi tiết đầy đủ:** GitHub `Lottery_AI_Notion_Reports/V10821_TOTAL_V2_20260718/`
