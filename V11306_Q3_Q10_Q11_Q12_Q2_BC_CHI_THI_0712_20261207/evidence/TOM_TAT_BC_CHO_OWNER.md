# B/C — tóm tắt audit ML đợt 1 cho anh (07/12/2026) · CHƯA SỬA GÌ, CHƯA ĐỔI MODEL (QD-099 (i))

> Chỉ thị: «Chưa đổi đội AI chính thức, chưa gộp duyệt hai thay đổi ML. Tiếp tục audit LSTM, phần dữ liệu dùng để học/kiểm định, lineage và tác động từng
> lớp.» Báo cáo đầy đủ: `AUDIT_LSTM_ML.md` (một tác tử con chỉ đọc làm, mỗi số có script trong thư mục này). **Agent chính đã tự kiểm lại** các điểm then chốt:
> đoạn mã cộng (`lstm_predict.py:180-197`), số tháng (`a1_..._out.txt` dòng tổng), mốc V10766 (commit `0887800`, 01/07/2026), và **mã ML trên máy chủ = kho**
> (8/8 tệp khớp sha — `so_sha_ma_ml_0712_out.txt`; báo cáo audit ghi «chưa kiểm» điểm này — nay đã kiểm). Không đo tỉ lệ trúng (QD-085 G1).

## Phát hiện (đã kiểm)

1. **Hai số LSTM của miền Bắc gần như là đuôi giải ĐB miền Trung cùng ngày, không phải số model tự chọn.** Lượt chạy lại sau khi MT xổ cộng **+0,05** vào xác
   suất các đuôi ĐB MT (`lstm_predict.py:188-197`, có từ 19/03/2026 — V6.8). Xác suất của chính model gần như phẳng (hạng 1 → hạng 10 chỉ cách ~0,01) nên
   phép cộng thắng gần như luôn. Từ 04/2026: **≥ 1 số trùng 99,2% ngày · cả 2 số trùng 92,0%** (ngẫu nhiên: 4,8% · 0,04%); ngày không cộng chỉ 1/32 trùng.
   Chú thích mã «T = 1,5 làm nhọn» sai — chia cho 1,5 làm **phẳng** thêm.
2. **Cột «DĐ Trước» của LSTM MB** là đuôi ĐB **miền Nam** theo cùng cách (cả 2 số 96,0% ngày). **MT** từng bị y hệt (cộng đuôi ĐB MN) tới 01/07/2026 thì
   V10766 bỏ; **MB chưa từng bỏ**. MN không có đường này.
3. **Tác động lên số chính thức MB:** LSTM chiếm **12,6%** điểm phiếu FINAL MB; 66/245 ngày bộ 2 số FINAL MB chứa đuôi ĐB MT (34 ngày là bạch thủ), LSTM bỏ
   phiếu 70/72 số đó, là phiếu quyết định (ước lượng) ~50/72. Thước chấm làm trọng số chấm đúng 2 số đã cộng ⇒ «trọng số LSTM MB» thực chất là trọng số của
   «chép đuôi ĐB MT».
4. **Học / kiểm định:** 4 model đều tách 80/20 theo thời gian (không trộn). Nhưng LSTM dùng CÙNG 20% mới nhất để chọn epoch VÀ báo AUC; chuẩn hoá tính cả 20%
   đó; không đặt seed; checkpoint MB dừng ở epoch ≤ 2 trong 79% dòng. 3 cây: không dùng tập test để dừng sớm; XGB/RF seed 42, **LightGBM + lấy mẫu âm không
   seed**. AUC đã ghi không vượt mức mà riêng «số đài mỗi ngày» đã đạt (MT 0,559) ⇒ AUC hiện không chứng minh model học được gì.
5. **Lệch học / chạy** (10 chỗ, mục 3 báo cáo) — gồm Q2 (đặc trưng MT cùng ngày) — đang đo 08/12 trên bản chép (`q2/KE_HOACH_Q2_BAN2.md`).

## Việc anh quyết — TÁCH RIÊNG từng việc, không gộp (em không làm khi chưa có mã QD)

| # | việc | đổi số chính thức? | ghi chú |
|---|---|---|---|
| C1 | bỏ phép cộng +0,05 đuôi ĐB MT ở LSTM MB (như V10766 đã làm cho MT) | **CÓ** — LSTM MB ra số model tự chọn; FINAL MB đổi ở các ngày LSTM quyết định | cần mã QD + phiếu cài + đo tiến; không tuyên bố trúng hơn / kém hơn |
| C2 | kiểm định LSTM sạch: tập chọn epoch tách khỏi tập báo AUC · chuẩn hoá chỉ trên tập học · đặt seed | **CÓ** từ lượt học lại kế tiếp | AUC báo đúng nghĩa hơn |
| C3 | đặt seed LightGBM + lấy mẫu âm (học lại lặp lại được) | **CÓ** một lần | tất định |
| C4 | lệch đặc trưng MT cùng ngày (Q2) | chưa — đang đo trên bản chép | kết quả 08/12 |
| B | đổi đội AI | — | **chưa đổi**; nếu anh muốn khảo sát, em trình kế hoạch chạy bóng riêng (phép đo đọc dữ liệu · tính toán · tuân thủ; trần tiền API; đăng ký + mã QD) |
