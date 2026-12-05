# CONVERSATION CONTEXT V10795 (14/07/2026)

## Owner message (14/07/2026 09:26, verbatim)

> Trước khi fix các đề xuất an toàn, em xem lại 1 lần nữa dùm anh toàn diện tổng lực nhé. Hôm Qua anh mới vừa win 31 ở MB số này từ đâu ra , xuyên suốt trong /choi thì đó là may mắn hay quy luật gì , phương pháp gì nếu ra 89-31 thì quá đẹp luôn em. Xem thử dùm anh tổng lực 3 miền, 3 luồng lane, offical, /choi. Bài học đúc kết và đề xuất chỉnh sửa thật an toàn, cải tiến nâng cao tỷ lệ trúng nha em

## Agent execution summary

- Sync live (manifest `20260714_092825`), 5 probe READ-ONLY `_v10795_*.py`.
- Forensic con 31: echo `cross_region_sameday` MT→MB (MT BT 31 trật 17:30 → AE MB echo 17:35 → MB 18:15 về) — cơ chế đã đo +7pp từ V10788, có trace + caption K12 sống.
- Flow edge 90d: MB 27-28% vs nền 24.8%; /choi thắng nhờ tổng hợp flow + verdict guard.
- Backtest 5 biến thể cặp combo (39d MB, 64d MT): V0 top1+top1 bền nhất (ăn-ngày cao nhất, 2 nửa dương); "89-31" (V1) hindsight 1 ngày (nửa đầu −9.4M) → GIỮ V0, không code change.
- Tổng lực 30d: /choi +68.1M · lane MB AE +57.5M · official MT +30.3M, MB BT 13% yếu (K11a trị, chốt 16/07); MN guard E5 né tuần lạnh đúng.

> ⚠ **RÚT LẠI — RL-102 (05/12/2026, V11278 · FU-508):** «LANE AE có edge THẬT nhưng khiêm tốn … combined z=+1.78 (p≈0.038)» · «AE/lane đang là mặt có edge thật (z=+1.78)» (V10787 / V10788, 08–09/07/2026) · «MB AE +57.5M mạnh nhất hệ» · «MB AE +54.9M là dòng mạnh nhất hệ» (V10795 / V10791, 12–14/07) — số đo 59 ngày / 30 ngày ngay sau khi chọn, một phép không hiệu chỉnh «may nhất trong K». Đo tiến TRỌN ĐỜI từng lane (lọc ≤ hạn §55, nền từng ngày — `docs/tong_ket_20261129/lane_choi/s04_tinh.py` → `lane_choi.md`): **MB AE 149 ngày bạch thủ 19,5% vs nền 23,7% (z −1,23), tiền −29,6tr (z −0,83)** — ĐẢO DẤU so với «mạnh nhất hệ»; MN AE 59 ngày 52,5% vs nền 42,9% (z +1,50); MT AE 170 ngày 40,6% vs nền 35,1% (z +1,52), tiền +110,3tr (z +2,81) nhưng trong họ 88 chuỗi lane p «may nhất» = 0,274 ⇒ MAY RỦI; khối chưa ai nhìn 07/05 → 30/06 (V11214 [F]) MT AE bạch thủ z +0,33 ⇒ «edge thật» không đứng. Đo lại: `docs/tong_ket_20261129/lane_choi/s04_tinh.py` · `web/backend/_v11214_so_sanh_phuong_phap.py`. Quyết định đã dựa vào: /choi MB khoá số theo lane AE («vai /choi MB = echo AE», V10791) và lane AE / HYBRID từng là thành phần /choi — từ 02/12 /choi dùng số official cố định (QD-086 C1 · FU-468), lane test đã dừng (G4 · QD-089). Chi tiết: sổ rút lại (kho riêng) RL-102.

- Governance: CHANGELOG V10795, SSOT, FU-V10795-WIN31-FORENSIC, AUTOMATION_STATE seq 256, HISTORY, Notion, push 2 repo.

> ⚠ **RÚT LẠI — RL-073 (02/12/2026, V11234):** số /choi «theo verdict» (stake-adjusted) dùng khuyến nghị ghi SAU giờ xổ ⇒ nhìn trước kết quả. Số khoá sạch, luôn đánh đủ, theo nháy: tuần 06–13/07 +29,6tr · 04/07 → 14/07 +26,6tr (trước 04/07 không có số khoá) · 13/07 +0,8tr · 14/07 −9,0tr. Chi tiết: sổ rút lại (kho riêng) RL-073.
