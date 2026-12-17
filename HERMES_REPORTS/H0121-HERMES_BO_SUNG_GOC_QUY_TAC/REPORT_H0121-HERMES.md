# H0121-HERMES — BỔ SUNG LUỒNG GỐC, NHÃN GIỜ MN, QUY TẮC XẾP HẠNG & TELEGRAM GỌN

**Ngày:** 17/12/2026 15:20–15:35 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0121-HERMES
**Căn cứ:** phản hồi owner/agent khác sau H0120: 6 luồng chủ yếu tầng ngọn; chưa có prompt/model/rule gốc; chưa có quy tắc xếp hạng cụ thể; cần nhãn đúng giờ MN bổ sung; Telegram gọn FINAL+SHADOW; kiểm contract sản phẩm; chờ log thực MT/MB/19:42.

## 1. Bổ sung luồng gốc (không gọi thêm API — dùng chung 5 phiếu/kết quả xổ Hermes)
| Nhóm | Luồng mới |
|---|---|
| Model đơn (gốc) | `CLAUDE_ONLY`, `GEMINI_ONLY`, `GPT5_ONLY`, `KIMI_ONLY` (cùng `GPTOSS_ONLY` đã có) |
| Quy tắc tần suất (gốc) | `GOC_FREQ7` (cửa sổ 7 ngày), `GOC_FREQ14` (14 ngày) — cùng `BASELINE` 30 ngày |
| Phối ghép/ngọn | giữ `MAJ3_BASE` (FINAL tạm), `GPTOSS_BASE_MAJ` (SHADOW), `AI_MAJORITY`, `AI_WEIGHTED`, `GPTOSS_ONLY` |

Tổng **12 luồng được chấm** (không kể bản sao `MAJ3_BASE` trùng `HERMES-PLATFORM-1.0`). MN 17/12 đã bổ sung đủ từ phiếu 10:09; MT/MB sẽ sinh đủ khi chạy 16:36/17:36.
Chưa làm trong đợt này: prompt mới/model mới/ML — nằm hàng đợi sandbox tiếp theo, chưa tuyên bố đã cải tiến gốc toàn diện.

## 2. Nhãn giờ MN — đúng bản chất bổ sung
- Phiếu 5 AI MN sinh lúc **10:09:27** (trước giờ xổ).
- Các luồng mở rộng (`AI_MAJORITY`, `AI_WEIGHTED`, `GPTOSS_ONLY`, `CLAUDE_ONLY`, `GEMINI_ONLY`, `GPT5_ONLY`, `KIMI_ONLY`, `GOC_FREQ7`, `GOC_FREQ14`) **tạo bổ sung lúc 15:10–15:22** từ phiếu đã lưu; payload ghi `nguon_phieu_luc=10:09`, `tao_bo_sung_luc=15:10–15:22`, `created_at` thực, status `CHOT_HERMES_PLATFORM_BO_SUNG`.
- Đăng ký TN bổ sung 17/12 15:10 (không ghi lùi); **không trình bày như 12 luồng đã đăng ký trước lúc sinh phiếu 10:09**. Các luồng gốc 10:09 (FINAL/GPTOSS/BASELINE) giữ created_at 10:09.

## 3. Quy tắc xếp hạng & đổi FINAL/SHADOW (công bố trước)
- **Kỳ khóa 60 ngày đầu:** 17/12/2026 → 14/02/2027; **không đổi FINAL giữa kỳ**. Hàng ngày chấm tất cả luồng; hàng tuần sàng lọc; cuối kỳ xem xét đổi cho kỳ tiếp theo.
- **Hợp lệ:** dự đoán khóa trước cutoff; đủ 5 sản phẩm (thiếu ghi rõ); không lỗi/trễ; số kỳ hợp lệ ≥ **90%** kỳ có xổ.
- **Thiếu kỳ:** tính **0 thắng / 0 P/L** vào mẫu (không xóa) + cờ `thieu`; nếu thiếu >10% → **không đủ tư cách làm FINAL**.
- **Thứ tự xếp hạng:** (1) P/L Song thủ/ROI trên cùng kỳ; (2) tỷ lệ BT & Lô2; (3) Xiên2, Xiên3, 3 càng; (4) độ ổn định: tỷ lệ ngày P/L ≥ 0, mức lỗ sâu nhất; (5) chi phí báo riêng — không quy đổi rẻ hơn thành dự đoán tốt hơn.
- **Đồng hạng:** giữ luồng hiện hành (incumbent); muốn thay phải hơn về ROI và không kém ổn định.
- **Đổi FINAL:** chỉ áp dụng cho kỳ kế tiếp, công bố trước, không sửa số đã phát; SHADOW = luồng xếp kế tiếp.
- **Chưa đủ 60 ngày/kết luận thống kê:** chỉ sàng lọc, không gọi “tốt nhất/ổn định nhất”; muốn kết luận cần ~2.200 ô ≈ 2 năm.

## 4. Chấm sản phẩm & hợp đồng dữ liệu
- `hermes_platform_cham.py`: kiểm `xien2` đủ 2 số khác nhau, `xien3` đủ 3 số khác nhau, `ba_cang` đúng 3 chữ số; ghi `san_pham_thieu` nếu thiếu; Xiên chỉ thắng khi cùng một đài có đủ các số (đúng contract).
- Chấm đủ 5 sản phẩm + P/L Song thủ; lưu `hermes_eval` theo `(date, region, method)`; ledger riêng `data/pl_song_thu_theo_phuong_phap.jsonl`.

## 5. Telegram gọn
- Tin chấm Telegram nay chỉ gồm **FINAL & SHADOW** (tóm tắt điểm/P/L/ROI) + ghi chú chi tiết lưu DB; **không gửi bảng 12 luồng rời** để tránh rối. Bảng đầy đủ vẫn có trong `hermes_eval`/ledger/print log.

## 6. Trạng thái lúc 15:25 & việc chờ
- Chưa tới 16:36; MT/MB vẫn `TAM_SOM_1009_*`; **0 dòng `hermes_eval`** 17/12.
- Chờ log thực 16:36 MT / 17:36 MB / 19:42 chấm; sẽ báo thời điểm khóa, output từng luồng, thiếu/trễ/lỗi, chi phí.
- Hàng đợi gốc tiếp theo (chưa chạy, sẽ đăng ký trước): prompt alt, model mới, ML, quy tắc sinh số khác; giữ 12 luồng hiện tại làm đối chứng.
