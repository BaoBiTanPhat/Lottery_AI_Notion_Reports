# H0142-HERMES — TỰ SOÁT SAU H0141: 15/38 vs 16/38 · ABLATION 5 AI · SỬA SKILL TRẠNG THÁI RÚT LẠI · PHẠM VI BACKUP

**Ngày:** 17/12/2026 20:45–21:00 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0142-HERMES
**Căn cứ:** owner yêu cầu «xem tiếp, phân tích lại, kiểm tra lại xem còn thiếu sót gì» sau H0141 và bản kiến nghị tổng hợp v2.

## 1. Sửa điểm số học: 15/38 không phải 16/38
| Chỉ số trên 180 ô cache (60 ngày) | Kết quả | Ý nghĩa |
|---|---:|---|
| Nhóm đồng thuận ≥3/5 | 142/180 (78,9%) | trúng 59/142 = **41,5%** |
| Nhóm fallback — **baseline được dùng** | 38/180 (21,1%) | trúng **15/38 = 39,5%** |
| Nhóm fallback — **số AI nhiều phiếu nhất** | 38/180 | trúng **16/38 = 42,1%** |
| Tổng MAJ3_BASE (fallback baseline) | 180 | 59+15 = **74/180 = 41,1%** |
| Tổng theo nhóm H0137 (fallback top-AI) | 180 | 59+16 = **75/180 = 41,7%** |
- **Cả hai số đúng nhưng khác định nghĩa.** H0141 dùng baseline fallback = 15/38 → 74/180; H0137 dùng số đa số AI ở nhóm fallback = 16/38 → 75. **Không thay 15/38 bằng 16/38.** 73/180 (H0135) và 76/180 (H0125, T1-OSS) vẫn cần bảng định nghĩa riêng; chưa gộp bừa.
- Trên cùng nhóm 142 vs 38 là hai nhóm ngày khác nhau → chênh 41,5% vs 39,5% **chưa đo được giá trị thực của đồng thuận**; phải so các phương pháp trên cùng ngày khi có đủ dữ liệu.

## 2. Kiểm 5 AI có độc lập không — mới chỉ đo đầu ra
- Cả 5 AI dùng chung **nguồn kết quả xổ Hermes và cùng khung prompt** (`prompt_ai`), chỉ khác model/hãng → **56% cặp khác BT không chứng minh độc lập thống kê**; phải so nguồn vào và ablation.
- **Ablation offline (T1, không gọi API)** — bỏ lần lượt từng AI khỏi 5, ngưỡng đồng thuận ≥3/4 còn lại, fallback baseline (n=180):
| Bỏ model | Đồng thuận | BT thắng toàn bộ | Tỷ lệ |
|---|---:|---:|---:|
| Không bỏ (đủ 5, ≥3/5) | 142 | 74 | 41,1% |
| bỏ `claude-opus-4-6` | 75 | 73 | 40,6% |
| bỏ `gemini-3-flash` | 109 | 78 | 43,3% |
| bỏ `gpt-5-mini` | 86 | 74 | 41,1% |
| bỏ `gpt-oss-120b` | 92 | 69 | 38,3% |
| bỏ `kimi-k2.5` | 108 | 76 | 42,2% |
- Khác biệt 69–78/180, n nhỏ; không kết luận model nào tốt/xấu; **chưa đủ căn cứ thêm model thứ 6**; cần forward + ablation trên dữ liệu mới.
- Baseline fallback đọc bảng kết quả với điều kiện ngày `< date` (mã `thong_ke`), nhưng **chưa chứng minh dữ liệu lịch sử chưa bị sửa tại thời điểm dự đoán** → giới hạn cần kiểm tiếp.

## 3. Sửa Memory/Skill — không chỉ sửa báo cáo
- Grep skill phát hiện 2 tệp vẫn nhắc kết luận cũ:
  - `~/.hermes/skills/lottery/lottery-ban-sao-van-hanh/references/hermes-platform-da-luong.md` — đã thay bằng **RÚT LẠI z −7,9/23,9%**, nền đúng k khác nhau, kết quả H0140 z +1,17; bổ sung phân biệt 15/38 vs 16/38.
  - `.../references/du-doan-total-va-prompt.md` — đánh dấu khối oracle gap cũ là **ĐÃ RÚT LẠI (RL-133, H0140)** trước khi chép lịch sử.
- Không còn skill/memory nào trích z −7,9/23,9 làm sự thật (grep chỉ còn ghi chú rút lại).

## 4. Định hướng & quyền nghiên cứu
- **Không hoãn T4 (3 càng) và T11 (A/B prompt) đến sau 31/12**: giữ nghiên cứu gốc–ngọn song song trong sandbox/shadow; T1 phân tích offline tự chạy (đăng ký trước); T2 có chi phí API chờ hạn mức owner; T3 mọi thay đổi live/dữ liệu nhạy cảm/force-push cần owner duyệt từng cái.
- **QD-104** cho phép Hermes nghiên cứu cô lập; không nói «mọi nghiên cứu Hermes bị cấm» và không cần QD mới cho sandbox cô lập. Thay đổi đường chính thức/webapp vẫn theo QD-085 G1 và cần owner quyết.
- Không đọc DB webapp bản sao (giữ ranh giới đã chốt); chỉ dùng kết quả xổ công khai/kho Hermes.

## 5. Bảo mật — phạm vi DB từng gửi (chỉ kiểm nội bộ, không gửi lại DB)
- Manifest `backups_db/sao_luu_ngoai_VPS_telegram.jsonl`: **6 tin (message_id 197–202)** đã gửi ngày 17/12 14:32–14:35: `hermes_platform_...sqlite.gz`, `hermes_state_...tar.gz`, `prediction_trace_...jsonl.gz`, và `lottery_ai_20261217_0320.db.gz` chia **3 phần** (message 200–202, tổng ~108 MB).
- Kiểm bản gốc nội bộ `data/lottery_ai.db` (không in giá trị): có bảng `users` **2 dòng**, cột có `password_hash`. File gửi có cùng gốc `lottery_ai_20261217_0320.db.gz` (sha256 trong manifest) → **khả năng cao các phần đã gửi chứa bảng users/password_hash**; không thể kiểm file đã xoá trên Telegram. Không chuyển tiếp DB để kiểm.
- **Đề nghị owner:** đổi mật khẩu 2 tài khoản webapp, xoá file DB đã tải về; việc này owner/Claude Code xử lý, Hermes không tự làm. Lịch sử Git cũ vẫn chờ owner quyết định rewrite/force-push.

## 6. Đo lường & báo cáo
- 17/12 = pilot; 18–31/12 = 14 ngày chính (42 kỳ–miền dự kiến), **không bỏ kỳ thiếu khỏi mẫu cần chạy**: báo coverage `n/3` trên kỳ dự kiến + điểm trúng/P-L/ROI chỉ trên kỳ hợp lệ; ghi riêng thiếu/lỗi/trễ; không ép đủ output bằng chạy muộn.
- P/L chỉ tham khảo, tách BT khỏi lô2 partial; thước chính là chất lượng chấm từng sản phẩm + coverage + đúng giờ + lỗi + chi phí. 14 ngày chỉ đủ cho vận hành/sàng lọc, chưa chứng minh lợi thế; ~2.200 ô chỉ là ước lượng, không phải điều kiện cứng.
- Còn mở: lược backup H0114–H0116; bảng raw 17/12; định nghĩa 73/76; Skill tự học có kiểm chứng; bộ lọc công khai đã pass 0 hit H0141 nhưng không thay thế kiểm tra secret scanning chuyên sâu.

## 7. Việc cần owner quyết (không tự làm)
- Xác nhận MAJ3_BASE là FINAL tạm 18–31/12 (nguồn duyệt QD-104); thước nghiệm thu 31/12 (vận hành+chất lượng chấm); hạn mức chi phí T2; rewrite git history/force-push; đổi mật khẩu webapp/xoá DB tải về; nơi backup ngoài VPS.
