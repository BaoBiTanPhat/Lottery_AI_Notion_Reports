# H0119-HERMES — GHI NHẬN ĐỊNH HƯỚNG: HERMES TỰ CHỦ GỐC–NGỌN · WEBAPP LÀ ĐỐI CHỨNG · SANDBOX & ĐO THỰC TẾ

**Ngày:** 17/12/2026 14:59–15:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0119-HERMES
**Nguồn:** các bản phân tích/ghi chú owner chuyển ngày 17/12 (định hướng Hermes tự chủ; sandbox; đo thực tế; không lấy webapp làm trung tâm).

## 1. Vai trò & phạm vi (ghi nhận chính thức)
- **Hermes là hệ thống dự đoán và nghiên cứu riêng của dự án**, có agent thường trực trên hạ tầng Hermes để tự đọc, phân tích, thử nghiệm, vận hành, tích lũy kinh nghiệm.
- **Webapp là tiền đề để học nhanh hơn** (dữ liệu, tài liệu, phương pháp, kết quả đo, lỗi đã gặp) và là **mốc đối chứng khi có dữ liệu phù hợp** — không phải khuôn mẫu để sao chép đội hình/TOTAL/FINAL; không phải điều kiện để Hermes được chạy hay phải chờ webapp thay đổi.
- **Notion là kho tri thức** cần đọc kỹ để hiểu bối cảnh/rút kinh nghiệm; không áp máy móc yêu cầu webapp sang Hermes.
- **Agent Hermes tự làm chủ hạ tầng Hermes**; Claude Code có thể đọc/phân tích/báo cáo về Hermes khi được giao nhưng không làm thay vai trò thường trực của Hermes; việc webapp thuộc phía webapp.
- **Không trộn hạ tầng:** báo cáo H (Hermes) ≠ V (webapp); mọi đầu vào dự đoán lấy từ `HERMES_PLATFORM` (kết quả xổ công khai + phiếu Hermes); **không đọc** `predictions`/`final_bundles` webapp bản sao.

## 2. Hermes phải làm đến đâu — 4 lớp
1. **Gốc:** dữ liệu, prompt, model AI/ML, cơ chế, phương pháp truyền thống và quy luật soi cầu để từng model sinh dự đoán.
2. **Ngọn:** phối ghép, combo, TOTAL truyền thống và AI hỗ trợ để chọn kết quả cuối.
3. **Đo thực tế:** chạy realtime trước giờ xổ; FINAL và SHADOW riêng của Hermes; phương án khác theo dõi nội bộ; xem riêng từng sản phẩm: **BT/lô 2, xiên 2, xiên 3, 3 càng**.
4. **Tích lũy & cải tiến:** lưu đúng/sai, lỗi, chi phí, nguyên nhân; so sánh công bằng để quyết định hướng tiếp. **Chạy đo sống không đồng nghĩa tự quyết định dùng tiền.**

## 3. Nguyên tắc nghiên cứu & đo (ghi nhận)
- **Sandbox trước** để bảo vệ hệ đang chạy; không để dữ liệu tương lai/thông tin sau giờ chốt lọt vào thử nghiệm; giữ nguyên đầu vào + phiên bản model/prompt.
- **Ghi đủ cả kết quả tốt, xấu, lỗi và chi phí**; so đối chứng cùng kỳ/cùng điều kiện; không chỉ chọn nhánh đẹp nhất.
- **AI chạy lùi ngày:** sandbox không tự loại được khả năng model đã biết kết quả quá khứ → cần **đo realtime trước giờ xổ**; backtest lùi ngày chỉ là thăm dò, không phải bằng chứng tuyệt đối.
- **Kiểm chứng, tái lập, báo rõ giới hạn** trước khi đề xuất áp dụng; chưa đủ bằng chứng thì **tiếp tục nghiên cứu**, không tuyên bố hiệu quả, không đứng yên.
- Khi có phương án đạt: trình rõ **áp dụng vào đâu, thay đổi gì, cách quay lại**; không tự đưa kết quả thử sang webapp.
- **Không bỏ ý tưởng TOTAL/combo/weighted:** chuyển các hướng phù hợp sang dữ liệu Hermes riêng, thử sandbox + đăng ký trước; so cùng điều kiện truyền thống/AI/combo/biến thể gốc–ngọn; không đổi live giữa kỳ.

## 4. Hiện trạng 17/12 lúc 14:59 (đồng bộ canonical H0117)
- Live đo **ngày 1**: MN đã sinh 10:09 → **BT 57 · Song thủ 57-12**; **MT 16:36** sau KQ MN, **MB 17:36** sau KQ MN+MT, **chấm 19:42**; hiện MT/MB 10:09 vẫn `TAM_SOM_1009_*` (không chấm), **0 dòng `hermes_eval`**.
- 5 sản phẩm xuất/chấm đủ (BT · Lô2/Song thủ · Xiên2 · Xiên3 · 3 càng); P/L chính Song thủ 2 số; 3 càng tham khảo.
- Phương pháp live: `MAJ3_BASE` + đối chứng `GPTOSS_BASE_MAJ`/`BASELINE`; 5 AI + baseline. Đăng ký TN **11 mục** (live bổ sung sau, không ghi lùi).
- Kết quả nghiên cứu đến nay: **chưa có phương pháp nào vượt ngẫu nhiên** (RL-129/130/131; webapp thật W2–W5 ≈ ngẫu nhiên; W1 loại; `maj3_base` in-sample). Mục tiêu 1 tuần: có dữ liệu thực tế để sàng lọc/định hướng, **không hứa tăng tỷ lệ trúng**.
- Backup: chỉ local VPS (copy 03:20 GIU=3; Platform DB 03:25; state Hermes CN 03:35); **chưa có ngoài VPS** — giữ lịch nhắc **10/01/2027**; service bản sao `lottery` inactive/disabled (H0113).
- Còn mở: log thực 16:36/17:36/19:42; usage/chi phí OpenRouter; rà crontab bản sao 24 dòng (giữ backup 03:20); commit mã Hermes Platform vào git nội bộ.

## 5. Hàng đợi nghiên cứu (chưa chạy, sẽ đăng ký trước)
| Nhóm | Nội dung |
|---|---|
| Gốc | prompt variants; model AI/ML; quy tắc sinh số; dữ liệu/đặc trưng |
| Ngọn | majority; weighted vote; combo; TOTAL truyền thống + AI; fallback |
| Đo | realtime trước xổ (chính); sandbox tách thời gian (thăm dò); so chọn ngẫu nhiên cùng ô; ghi lỗi/chi phí |
| Sản phẩm | chấm riêng BT/lô2, xiên2, xiên3, 3 càng |

## 6. Việc đã sửa gần đây (liên quan)
- H0114 sửa số khớp H0093: 5 AI BT 73/180, Lô2 27, Xiên2 14, Xiên3 2, 3 càng 6, +52,15M; baseline 69/180, +57,2M (H0118).
- H0117 sửa giờ 14:45–14:57; chain GitHub: `ed24b4f` (H0118), trước đó `5c591d8` (H0117).
- Quy ước báo cáo: H-CC / H-HERMES / V; bảng `HERMES_REPORT_INDEX.md`.

## 7. Nguồn
- Ghi chú/định hướng owner chuyển 17/12/2026 (Hermes tự chủ gốc–ngọn; webapp đối chứng; sandbox; temporal split; ghi lỗi/chi phí).
- `TRANG_THAI_CHUAN_HERMES.md/.json`; `NHAT_KY_HERMES.md` H0117–H0119; GitHub `HERMES_REPORT_INDEX.md`.
