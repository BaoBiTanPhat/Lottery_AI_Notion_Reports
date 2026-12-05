# V10795 — "Con 31 từ đâu ra" + tổng lực 3 miền × 3 luồng + backtest combo 89-31 (14/07, READ-ONLY)

**Con 31 (owner win 13/07 MB): KHÔNG phải may mắn.** Echo cầu chéo cùng ngày: 17:30 MT xổ BT official MT 31 TRẬT → 17:35 AE MB bắt lại (flow `cross_region_sameday`, +5.5pp/90d, trace đầy đủ) → 18:15 MB: 31 VỀ. Con 41 cùng họ (`per_model_lag1`, meta-learning trật hôm trước) — trượt. Đúng tín hiệu cross MT→MB +7pp của V10788; caption K12 /choi hiển thị cơ chế từng ngày.

**Quy luật tới mức nào (90d):** MB cross_sameday 27% · per_model_lag1 28% (nền 24.8%) — lift thật nhưng khiêm tốn; MT 34-45%. /choi lãi bền nhờ TỔNG HỢP flow + verdict guard + khóa tuần, không phải 1 quy luật đơn.

**"89-31 thì quá đẹp":** backtest 5 biến thể (39d MB, 64d MT, causal): V0 top1+top1 (= fix V10794 đã deploy sáng nay) ăn-ngày cao nhất 24/39, 2 nửa đều dương; V1 "89-31" nửa đầu −9.4M = hindsight 1 ngày; MT V0 +75.6M đè V1/V2. **GIỮ V0 — không đổi code.**

**Tổng lực 30d:** /choi +68.1M (MT +45.2 · MB +14.5 · MN +8.4) · lane MB AE +57.5M mạnh nhất hệ · official MT +30.3M, MB BT 13% mắt xích yếu (K11a đang trị, chốt 16/07). MN tuần lạnh: guard E5 né đúng, chỉ −1.2M.

> ⚠ **RÚT LẠI — RL-102 (05/12/2026, V11278 · FU-508):** «LANE AE có edge THẬT nhưng khiêm tốn … combined z=+1.78 (p≈0.038)» · «AE/lane đang là mặt có edge thật (z=+1.78)» (V10787 / V10788, 08–09/07/2026) · «MB AE +57.5M mạnh nhất hệ» · «MB AE +54.9M là dòng mạnh nhất hệ» (V10795 / V10791, 12–14/07) — số đo 59 ngày / 30 ngày ngay sau khi chọn, một phép không hiệu chỉnh «may nhất trong K». Đo tiến TRỌN ĐỜI từng lane (lọc ≤ hạn §55, nền từng ngày — `docs/tong_ket_20261129/lane_choi/s04_tinh.py` → `lane_choi.md`): **MB AE 149 ngày bạch thủ 19,5% vs nền 23,7% (z −1,23), tiền −29,6tr (z −0,83)** — ĐẢO DẤU so với «mạnh nhất hệ»; MN AE 59 ngày 52,5% vs nền 42,9% (z +1,50); MT AE 170 ngày 40,6% vs nền 35,1% (z +1,52), tiền +110,3tr (z +2,81) nhưng trong họ 88 chuỗi lane p «may nhất» = 0,274 ⇒ MAY RỦI; khối chưa ai nhìn 07/05 → 30/06 (V11214 [F]) MT AE bạch thủ z +0,33 ⇒ «edge thật» không đứng. Đo lại: `docs/tong_ket_20261129/lane_choi/s04_tinh.py` · `web/backend/_v11214_so_sanh_phuong_phap.py`. Quyết định đã dựa vào: /choi MB khoá số theo lane AE («vai /choi MB = echo AE», V10791) và lane AE / HYBRID từng là thành phần /choi — từ 02/12 /choi dùng số official cố định (QD-086 C1 · FU-468), lane test đã dừng (G4 · QD-089). Chi tiết: sổ rút lại (kho riêng) RL-102.

> ⚠ **RÚT LẠI — RL-073 (02/12/2026, V11234):** số /choi «theo verdict» (stake-adjusted) dùng khuyến nghị ghi SAU giờ xổ ⇒ nhìn trước kết quả. Số khoá sạch, luôn đánh đủ, theo nháy: tuần 06–13/07 +29,6tr · 04/07 → 14/07 +26,6tr (trước 04/07 không có số khoá) · 13/07 +0,8tr · 14/07 −9,0tr. Chi tiết: sổ rút lại (kho riêng) RL-073.

**Bài học:** tách vai chạy đúng (13/07 MB cả official 89✓ lẫn /choi 31✓); chuẩn mới: đổi cặp /choi phải backtest ≥39 ngày 2-nửa-dương.

**Nhắc:** 14/07 tối verify combo lock · 16/07 K11a d7 · 17/07 K15 d7 · 23/07 selector 14d · CP-L6 chờ anh quyết (đề xuất dời 19/07).

**Chi tiết:** GitHub `Lottery_AI_Notion_Reports/V10795_WIN31_FORENSIC_TOTAL_FORCE_20260714_PUBLIC_SAFE/BAO_CAO_V10795.md`
