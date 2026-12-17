# H0141-HERMES — ĐO CHÍNH THỨC 18–31/12: ĐĂNG KÝ TRƯỚC · KIỂM MAJ3_BASE · LỌC CÔNG KHAI TRƯỚC PUSH

**Ngày:** 17/12/2026 20:25–20:40 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0141-HERMES
**Căn cứ:** 3 bản phân tích owner chuyển sau H0140 (vai trò; đo 14 ngày; kiểm MAJ3_BASE; tự học; bảo mật; nghiên cứu gốc–ngọn).

## 1. Đăng ký trước đợt đo chính thức 18–31/12/2026 (đã đóng băng trước 18/12)
- Thêm `TN-HERMES-2026-12-14NGAY-CHINHTHUC-18-31` vào `DANG_KY_THU_NGHIEM.json` (12 → **13 mục**) lúc 17/12/2026 20:30, trước ngày đo 18/12 07:05.
- **17/12 = PILOT**, tách khỏi 14 ngày chính; **18–31/12 = 14 ngày chính thức**.
- **FINAL cố định `MAJ3_BASE` (`HERMES-PLATFORM-1.0`)**; SHADOW chính `GPTOSS_BASE_MAJ`; 12 luồng còn lại chạy/chấm nội bộ. **Không đổi FINAL/SHADOW/lịch live 18–31/12**.
- Cách chấm: coverage `n/3 kỳ` báo riêng; tỷ lệ trúng/P/L/ROI chỉ trên kỳ có dự đoán + kết quả hợp lệ; sản phẩm `x/valid` riêng; không tính 0 thắng/0 P/L cho kỳ thiếu; P/L Song thủ tách BT khỏi lô2 partial; ghi n + nền ngẫu nhiên.
- Ngày thiếu đài/giải: **loại khỏi 14 ngày chính, ghi riêng**, không vá giữa kỳ.
- 24/12 20:10 chỉ rà soát vận hành 18–24/12, **không đổi FINAL**; 31/12 20:10 tổng kết 18–31/12 + tổng chi phí API. Đã sửa prompt 2 cron `ca5f6203ff52`/`ce5ab03850bc` khớp H0139.

## 2. Kiểm MAJ3_BASE trên 180 ô sandbox (`run_60ngay_2026-12-16`)
| Chỉ số | Kết quả (n=180) |
|---|---|
| Có đồng thuận ≥3/5 AI cùng BT | **142/180 = 78,9%** |
| Phải fallback baseline | **38/180 = 21,1%** |
| BT trúng nhánh đồng thuận | **59/142 = 41,5%** |
| BT trúng nhánh fallback | **15/38 = 39,5%** |
| Tổng BT trúng (MAJ3_BASE) | **74/180 = 41,1%** |
| Phân bố số AI cùng chọn 1 BT | 2 phiếu: 38 ô · 3: 80 · 4: 43 · 5: 19 |
| Cặp AI chọn cùng BT | 792/1800 cặp = **44%** (khác 56%) |
- **Nhận xét:** nhánh đồng thuận chỉ hơn fallback 2 điểm % (59/142 vs 15/38), n=38 rất nhỏ → chưa kết luận; 5 AI có tín hiệu khác nhau đáng kể (56% cặp khác BT); fallback baseline tính từ dữ liệu trước ngày dự đoán (hàm `thong_ke` chỉ đọc ngày `< date`), không dùng dữ liệu tương lai. **Không đổi MAJ3_BASE giữa kỳ; chỉ số này là chẩn đoán, không phải bằng chứng thắng.**
- Con số 74/180 ở đây tính theo định nghĩa «BT chính ∈ tập đuôi 2 số mọi giải» trên cache 180 ô; còn 3 số 73/75/76 trong H0125/H0135/H0137 vẫn cần bảng định nghĩa riêng (việc 18–20/12) — không gộp bừa.

## 3. Bảo mật & quy trình trước push
- Đã tạo script `kiem_cong_khai_truoc_push.py` quét `HERMES_REPORTS` + bảng H: chat_id, đường dẫn tuyệt đối nội bộ, tên biến `.env`, mẫu khoá.
- Chạy trên repo hiện tại: **0 hit** (exit 0) — không còn chat_id thật/đường dẫn nội bộ/chuỗi khoá thật trong báo cáo H. H0140 cũng đã lược cụm đường dẫn tuyệt đối.
- Cam kết: **không gửi DB (kể cả bản sao) qua Telegram**; chỉ gửi báo cáo; lọc bắt buộc trước mỗi lần push.
- **Chờ owner duyệt:** force-push/rewrite lịch sử cũ; đổi mật khẩu 2 tài khoản webapp + xoá file DB đã tải về; các sandbox T2 (~$1–2), T5, T8, T9.

## 4. Nghiên cứu & kế hoạch
- **Không dừng nghiên cứu:** trong phạm vi shadow/sandbox an toàn đã đăng ký, tiếp tục thử gốc (prompt/model/ML/quy tắc) và ngọn (ranking/combo/TOTAL); không tác động live 18–31/12; lưu cả kết quả xấu/lỗi/chi phí; không tuyên bố thắng.
- Bổ sung model thứ 6: chỉ khi đo được giá trị tăng thêm so với 5 AI hiện tại — chưa làm.
- Self-learning: chọn lỗi baseline/oracle gap làm ca kiểm tra; tạo Skill kiểm trạng thái kết luận (RETRACTED/SUPERSEDED) và kiểm trên ca mới — đang chuẩn bị (18–20/12).
- Chưa lược chi tiết backup H0114–H0116; chưa lập bảng raw records 17/12; chưa thống nhất 3 định nghĩa BT 60 ngày.

## 5. Trạng thái & kiểm
- 17/12 đã chấm pilot xong (12 eval/miền); 18/12 07:05 bắt đầu ngày chính thức 1; chưa có kết quả 18/12.
- H0141 phủ 3 bản phân tích; giữ vai trò: Hermes tự chủ hạ tầng Hermes; Claude Code/webapp riêng; báo cáo H ≠ V.
- GitHub: H0141 + bảng H push main (commit sau khi đẩy); bản lọc trước push 0 hit.
