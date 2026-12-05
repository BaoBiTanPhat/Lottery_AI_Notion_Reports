# CONVERSATION CONTEXT V10788 — 09/07/2026

## Nguyên văn owner (09/07 09:26)

> "Cái vấn đề mà số miền trước ra miền sau và số trật hày hôm qua hay ra lại ngày hôm sau là anh đang nói với ML có lẻ đang tổng hợp sớm hoặc muộn với các mốc không hợp thời điểm nên thấy có vẻ như thế ML MT dạo này tổng hợp tệ hăn kiểm tra toàn bộ các mốc xem mốc nào ổn định và có hoạt động đúng như thiết kế không?
> Từ các vấn đề anh đề cập em đào bới soi xét đúc kết và đề xuất giúp a hướng xử lý an toàn chính xác hơn đi em. dữ liệu có nhiều và trung thực mà không tìm ra thì quá dỡ"

## Bối cảnh chuỗi phiên trước (V10787 A-F, 08/07)

- Owner: "office 1 đường, lane test 1 nẻo, /choi 1 kiểu" → đo bù trừ: gộp cặp thua mặt tốt nhất cả 3 miền.
- Owner: "3 luồng cũng đoán mò à?" → official-BT ≈ random (MB dưới random z=−1.53); lane AE edge thật z=+1.78.

> ⚠ **RÚT LẠI — RL-102 (05/12/2026, V11278 · FU-508):** «LANE AE có edge THẬT nhưng khiêm tốn … combined z=+1.78 (p≈0.038)» · «AE/lane đang là mặt có edge thật (z=+1.78)» (V10787 / V10788, 08–09/07/2026) · «MB AE +57.5M mạnh nhất hệ» · «MB AE +54.9M là dòng mạnh nhất hệ» (V10795 / V10791, 12–14/07) — số đo 59 ngày / 30 ngày ngay sau khi chọn, một phép không hiệu chỉnh «may nhất trong K». Đo tiến TRỌN ĐỜI từng lane (lọc ≤ hạn §55, nền từng ngày — `docs/tong_ket_20261129/lane_choi/s04_tinh.py` → `lane_choi.md`): **MB AE 149 ngày bạch thủ 19,5% vs nền 23,7% (z −1,23), tiền −29,6tr (z −0,83)** — ĐẢO DẤU so với «mạnh nhất hệ»; MN AE 59 ngày 52,5% vs nền 42,9% (z +1,50); MT AE 170 ngày 40,6% vs nền 35,1% (z +1,52), tiền +110,3tr (z +2,81) nhưng trong họ 88 chuỗi lane p «may nhất» = 0,274 ⇒ MAY RỦI; khối chưa ai nhìn 07/05 → 30/06 (V11214 [F]) MT AE bạch thủ z +0,33 ⇒ «edge thật» không đứng. Đo lại: `docs/tong_ket_20261129/lane_choi/s04_tinh.py` · `web/backend/_v11214_so_sanh_phuong_phap.py`. Quyết định đã dựa vào: /choi MB khoá số theo lane AE («vai /choi MB = echo AE», V10791) và lane AE / HYBRID từng là thành phần /choi — từ 02/12 /choi dùng số official cố định (QD-086 C1 · FU-468), lane test đã dừng (G4 · QD-089). Chi tiết: sổ rút lại (kho riêng) RL-102.

- Owner: "ML MT thảm hại khi thay đổi" + "output đang bám theo ML" → xác nhận: 13/14 ngày official MT = số khối ML chụm; meta-learning 0/7 vẫn giữ ghế.
- Owner: "MB tín hiệu đầy trời mà total như củ chuối" → 15 model + 14/22 lane cầm 77✓ mà official 44✗; doctrine 4-ML mù trước cụm AI.
- Owner: "không có 59 ở đơn model MB, MT 63/37 không thấy mà official lại đề xuất" → giải thích AE echo có chủ đích (số thua hôm trước / miền trước).

## Phiên này (V10788) — trả lời câu hỏi mốc

1. Audit 7 probe toàn bộ mốc: giờ chạy thật vs thiết kế (7 ngày), dedupe, cuốn chiếu 2 mốc, race T-10, retrain, echo base-rate 60d, chasing 30d, persistence.
2. Kết luận: mốc giờ sạch 100%; mốc hỏng = cấu trúc phiếu (khối ML 04:00 chụm chiếm official) + trọng số 30d nguội + MB động lực học ngược.
3. Deploy panel ⏱ MỐC & NHỊP `/monitoring` (hash 4 bảng IDENTICAL).
4. Đề xuất K13 RECENCY_WEIGHT_V1 shadow (mới) + nhắc K9/K10/K11a chờ ký.
