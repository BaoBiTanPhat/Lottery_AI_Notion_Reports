# H0120-HERMES — TRIỂN KHAI CHẠY SONG SONG NHIỀU LUỒNG LIVE/SHADOW TRÊN HERMES_PLATFORM

**Ngày:** 17/12/2026 15:05–15:20 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0120-HERMES
**Căn cứ:** yêu cầu owner 17/12: nhiều luồng live/SHADOW song song trên hạ tầng Hermes; FINAL HERMES — thử nghiệm, SHADOW đối chứng, còn lại chấm nội bộ; khóa trước giờ chốt; chấm từng miền/từng sản phẩm; sàng lọc ngày + tổng kết tuần; không gọi nhánh tốt nhất khi chưa đủ số đo.

## 1. Các luồng chạy song song (từ 17/12)
| Vai trò | Tên lưu DB | Cơ chế |
|---|---|---|
| **FINAL HERMES — thử nghiệm** | `HERMES-PLATFORM-1.0` (nhãn `MAJ3_BASE`) | ≥3/5 AI cùng BT → BT đó + phụ đa số AI; không đủ → baseline |
| **SHADOW đối chứng chính** | `GPTOSS_BASE_MAJ` | ≥3/5 AI cùng BT → AI + phụ; không đủ → phiếu gpt-oss-120b |
| Nội bộ | `AI_MAJORITY` | BT xuất hiện nhiều nhất trong 5 AI (≥2 phiếu), phụ đa số |
| Nội bộ | `AI_WEIGHTED` | Cộng `strength` theo BT của 5 AI, phụ đa số có trọng số |
| Nội bộ | `GPTOSS_ONLY` | Dùng nguyên phiếu gpt-oss-120b |
| Đối chứng | `BASELINE` | Tần suất 30 ngày Hermes (truyền thống) |

- Tất cả luồng **dùng chung 5 phiếu AI đã sinh** — không gọi thêm API, không tăng chi phí model.
- **MN 17/12** đã sinh phiếu 10:09 trước giờ xổ → backfill đủ 6 luồng (không gọi AI thêm): FINAL 57-12, SHADOW 57-12, AI_MAJORITY 57-12, AI_WEIGHTED 57-12, GPTOSS_ONLY 57-12, BASELINE 12-25.
- **MT/MB 17/12**: bản 10:09 vẫn `TAM_SOM_1009_*` (không tính); 16:36/17:36 sẽ sinh lại **đủ các luồng** sau khi có KQ miền trước.
- Mọi luồng lưu `hermes_bundles` trước giờ chốt; không sửa đè lịch sử.

## 2. Chấm điểm & bảng xếp hạng
- `hermes_platform_cham.py` đã sửa để chấm **tất cả luồng** cho mỗi miền, lưu `hermes_eval` theo `(date, region, method)`.
- Chấm đủ 5 sản phẩm: **BT · Lô2/Song thủ · Xiên2 · Xiên3 · 3 càng**; P/L chính Song thủ 2 số.
- Ledger mới theo phương pháp: `data/pl_song_thu_theo_phuong_phap.jsonl`; báo Telegram có **bảng xếp hạng luồng** (BT/Lô2/Xiên2/Xiên3/3 càng, P/L, ROI ngày + luỹ kế).
- 19:42 hôm nay là lượt chấm đầu tiên; hiện `hermes_eval` 17/12 = **0 dòng** (chưa có KQ xổ 17/12 trong kho Hermes lúc 15:10).
- Chi phí báo riêng; không coi rẻ hơn là dự đoán tốt hơn.

## 3. Tiêu chí chọn FINAL/SHADOW & thời điểm
- **FINAL hiện hành: `MAJ3_BASE` — trạng thái thử nghiệm, giữ tạm**, không tuyên bố tốt nhất/ổn định nhất.
- **SHADOW hiện hành: `GPTOSS_BASE_MAJ`** (đối chứng chính).
- Không đổi FINAL giữa kỳ; khi đổi cho **kỳ tiếp theo** phải theo quy tắc công bố trước: hiệu quả theo sản phẩm + độ ổn định + đủ mẫu + đúng giờ + chi phí; không đổi ngược số đã phát.
- Kết quả ngày/tuần chỉ dùng **sàng lọc hướng thử tiếp**, chưa kết luận thắng bền vững (cần ~2.200 ô ≈ 2 năm; 1 tuần chỉ có dữ liệu thực tế ban đầu).
- Hàng đợi tiếp: các biến thể prompt/model/ML (gốc), combo/TOTAL/weighted (ngọn) — thử trên dữ liệu Hermes riêng, sandbox + đăng ký trước; không đổi live giữa kỳ.

## 4. Đăng ký & kiểm
- `DANG_KY_THU_NGHIEM.json`: thêm **`TN-HERMES-2026-12-LIVE-DA-LUONG-17-12`** (10 → 12 mục), ghi rõ bổ sung 17/12 15:10 sau khi MN có phiếu 10:09, không ghi lùi; owner duyệt QD-104; không đổi FINAL tạm.
- `py_compile` models/cham: OK; test `cham --date 2026-12-17` chạy đủ 6 luồng, báo «chưa có kết quả xổ» (chưa có KQ 17/12 lúc 15:10), không lỗi.
- Chưa đổi webapp; không đọc DB webapp bản sao.

## 5. Việc còn lại hôm nay
- 16:36 MT (sau KQ MN) → 17:36 MB (sau KQ MN+MT) → 19:42 chấm tất cả luồng, gửi bảng xếp hạng; kiểm log thực tế.
- Cập nhật báo cáo ngày 1 + sàng lọc tuần; ghi lỗi/trễ/chi phí nếu có.
