# H0122-HERMES — SỬA QUY TẮC CHỌN FINAL (SÀNG LỌC TUẦN, KHÔNG KHÓA 60 NGÀY) & TÁCH KỲ THIẾU KHỎI ĐIỂM SỐ

**Ngày:** 17/12/2026 15:22–15:26 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0122-HERMES
**Căn cứ:** phản hồi sau H0121: (1) không khóa FINAL 60 ngày cứng; (2) không biến kỳ thiếu thành 0 thắng/0 P/L trong mẫu; tách tỷ lệ đúng giờ/đầy đủ khỏi tỷ lệ trúng/P/L; điều kiện đủ 5 sản phẩm xét theo từng sản phẩm.

## 1. Quy tắc chọn FINAL/SHADOW — sửa lại
- **Khóa từng kỳ đã chốt:** mỗi ngày dự đoán khóa trước giờ chốt; không sửa ngược số đã phát.
- **Đánh giá định kỳ:** hàng ngày chấm; **cuối mỗi tuần sàng lọc** (bắt đầu sau 7 ngày dữ liệu, 24/12/2026); được chọn luồng cho **tuần/kỳ kế tiếp** theo tiêu chí công bố trước; **không khóa cứng 60 ngày**.
- **Tiêu chí xếp hạng:** P/L Song thủ/ROI trên **cùng kỳ hợp lệ** → tỷ lệ BT/Lô2 → Xiên2/Xiên3/3 càng → độ ổn định (tỷ lệ ngày P/L≥0, lỗ sâu nhất) → chi phí báo riêng (không quy đổi rẻ thành tốt).
- **Đồng hạng:** giữ luồng hiện hành (incumbent); muốn thay phải hơn ROI và không kém ổn định.
- **Đổi FINAL:** công bố trước khi kỳ mới bắt đầu; không sửa kết quả cũ; SHADOW = luồng kế tiếp.
- **Dài hạn:** vẫn tiếp tục đo sau khi đổi để biết lựa chọn có bền; ~2.200 ô chỉ là ước lượng cho kết luận thống kê, **không phải điều kiện cứng để nghiên cứu/sàng lọc**.

## 2. Tách kỳ thiếu khỏi điểm số — sửa scorer
- **Tỷ lệ đúng giờ/đầy đủ (coverage):** đếm trên tổng số kỳ dự kiến (3 miền/ngày) — `phủ n/3 kỳ`; ghi riêng các lượt thiếu/lỗi/trễ.
- **Tỷ lệ trúng, P/L, ROI:** chỉ tính trên **kỳ có dự đoán + có kết quả chấm hợp lệ** (mẫu số ghi rõ); **không tính 0 thắng/0 P/L cho kỳ thiếu**.
- **So sánh công bằng:** các luồng so trên **cùng kỳ hợp lệ**; bảng vẫn hiển thị phần thiếu để không che lỗi.
- **Theo từng sản phẩm:** BT/Lô2/Xiên2/Xiên3/3 càng có mẫu số riêng (`x/valid`); luồng thiếu 3 càng không bị coi là mất BT; nhưng nếu thiếu sản phẩm thì **không giả làm bộ FINAL đầy đủ** và ghi `san_pham_thieu`.
- Đã sửa `hermes_platform_cham.py`: summary in `📊 ...: phủ nrg/3 kỳ · BT x/valid · Lô2 ... · Xiên2 ... · Xiên3 ... · 3 càng ... · P/L(kỳ hợp lệ) · ROI`; `hermes_eval` giữ `san_pham_thieu`; thiếu bundle/kết quả không tạo dòng eval ảo.
- Telegram vẫn gọn: chỉ FINAL & SHADOW summary; chi tiết 12 luồng lưu DB/ledger.

## 3. Trạng thái thực tế & việc chờ
- Hiện 15:25, **chưa tới 16:36**; MT/MB 17/12 vẫn `TAM_SOM_1009_*`; **0 dòng `hermes_eval`** 17/12.
- Chờ log thực 16:36 MT (sau KQ MN) → 17:36 MB (sau KQ MN+MT) → 19:42 chấm; sẽ báo thời điểm khóa, coverage, output từng luồng, lỗi/trễ/chi phí.
- Tiếp tục thử gốc (prompt/model/ML/quy tắc mới) trong sandbox/đăng ký trước; các luồng hiện tại làm đối chứng; không đổi live giữa kỳ.

## 4. Kiểm & GitHub
- `py_compile` models/cham OK; MN 17/12 có 12 luồng; `cham --date 2026-12-17` chạy không lỗi (chưa có KQ xổ 17/12).
- Báo cáo H0122 + bảng H đẩy `main` (commit sau khi đẩy); bản vá H0121 giữ làm lịch sử.
