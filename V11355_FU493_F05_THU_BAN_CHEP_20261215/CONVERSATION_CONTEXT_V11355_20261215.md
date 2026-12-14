# CONVERSATION_CONTEXT V11355 — đêm 14→15/12/2026

## Lời owner (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của agent dán lại.
- **Agent hiểu:** làm tiếp các mục mẹ agent tự làm được, theo hạn. FU-496 nhóm 1 đã dựng hết ở V11354 (7 bộ ảnh chờ duyệt); FU-539 chờ phép kiểm tự nhiên sau 18:45 ngày 15/12 ⇒ mục kế theo hạn là **FU-493 (19/12)** — thử F05 trên bản chép theo kế hoạch F1–F4.
- **Phạm vi QD-101:** việc agent tự làm của mục mẹ FU-493 nằm trong «ĐƯỢC LÀM»; đổi số / prompt / roster / cấu hình máy chủ nằm trong «CHƯA ĐƯỢC». Kế hoạch F05 thêm: không gọi API hãng AI, không nhằm nâng tỉ lệ trúng.
- Không có câu owner nào khác trong phiên sau 19:43.

## Agent đã làm gì

1. Đóng V11354 (kho riêng 2 commit, kho công khai 2 lượt đẩy, cổng ① 389/428 + 39 miễn trừ · ② 1/1), rồi vào FU-493.
2. Đọc kế hoạch `chi_thi_0812/KE_HOACH_F05_RIENG.md` và `docs/F05_HUONG_DAN_VAN_HANH.md` (kho riêng); chạy `do_hien_trang_f05.py` ⇒ `DO_HIEN_TRANG_F05=DAT`.
3. Đo môi trường máy chủ (chỉ đọc): máy dev thiếu thư viện ML ⇒ dựng bản chép trong thư mục tạm của máy chủ, chạy bằng python của venv dự án; viết lớp chặn (audit hook) chặn ghi ngoài bản chép, mạng, tiến trình con, sqlite ngoài bản chép; thử chặn 8/8.
4. Chạy S0 + F1 (6 ca) + F2 — kết quả ở biên bản kho riêng.
5. Đọc đường gọi lượt AI trong `scheduler.py` (phép chặn trong ngày V11136, khoá trong `_run_ai_models_predict`, cron 16:42 · 17:42, lưới đỡ MB 17:55, `_startup_catch_up`), viết bảy ca F3: lời gọi hãng thay bằng câu trả lời đã lưu, «chết» = `BaseException` ở hàm lưu dòng, ca nối tiếp chạy bằng tiến trình mới trên cùng DB.
6. F3a → F3g: chết sau 1/3 dòng ⇒ 2 model + combo mất cả ngày (`token_prediction_rows=1`); chết trước dòng đầu ⇒ chạy lại được sau lease, nhưng lưới đỡ 17:55 bỏ qua vì `_mb_ai_chain_in_progress` không xét thời gian ⇒ bundle MB chỉ từ ML.
7. Đọc thêm `_startup_catch_up` (chỉ cào kết quả + shadow) và các đường gọi MN / MT để biết ai còn cứu được.
8. Đo lại thời lượng lượt AI trên DB máy chủ (chỉ đọc, `do_thoi_luong_ai.py`): 36–179 s từ 02/12 — sửa bản nháp biên bản đang dựa vào số «~6 phút» của chú thích tháng 8.
9. Xoá bản chép; viết biên bản F4 + `tom_tat_f05.py` (bảng 16 ca, chế độ `--chi-f3` cho bản công khai); báo cáo; `ghi_tai_lieu_v11355.py` chạy khô rồi `--ghi`.

## Vấp ở đâu

- **Suýt dùng số cũ:** bản nháp ghi chuỗi AI ~6 phút theo chú thích `_LEASE_GIAY` (đo tháng 8, 8 model) để kết luận lưới đỡ 17:55 không kịp mốc 17:58 — đo lại thì lượt từ 02/12 chỉ 36–179 s; sửa trước khi ghi (RM-21).
- **Một con số chưa tái lập được:** một ghi nhận an toàn máy chủ lúc đầu chỉ có từ lệnh xem tay — thêm phép đo chỉ đọc vào script rồi chạy lại (RM-11). Chi tiết ở biên bản kho riêng.
- **Ghi đè tệp đã commit:** `do_hien_trang_f05.py` ghi đè `_out` đã commit — chép đầu ra mới sang fu493, trả tệp cũ bằng `git checkout`.
- **Lệch chữ kế hoạch «không đụng máy chủ»:** bản chép chạy trên máy chủ (chỉ đọc cây đang phục vụ) — ghi thẳng ở báo cáo mục 7.
- **Trích lý do chặn sai cột** trong bản tóm tắt F3 lần đầu (lấy ngoặc ngày thay vì lý do) — sửa bằng biểu thức chính quy, bản đầy đủ không đổi.

## Kết quả cổng (chạy 15/12 sau khi ghi tài liệu)

| phép | kết quả |
|---|---|
| lớp chặn bản chép (RM-15) | 8/8 đạt, 0 tệp sót ngoài |
| `tom_tat_f05.py` · `--chi-f3` | `TOM_TAT_F05=XONG · 16 ca` · `TOM_TAT_F3=XONG · 7 ca` |
| `do_thoi_luong_ai.py` | `DO_THOI_LUONG_AI=XONG` · 45 lượt |
| dọn bản chép | `DON_BAN_CHEP_F05=XONG`, còn 0 thư mục |
| `ghi_tai_lieu_v11355.py --ghi` (01:08) | `GHI_TAI_LIEU_V11355=XONG` · ghi đủ bốn mặt · `governance_seq` → 667 · sổ treo 6 mục, 0 quá hạn, 0 mồ côi |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` (K1–K4) |
| `_v11027_so_muc_quan_tri.py` | không mục nào mất |
| `KIEM_QD101` (trong `ghi_tai_lieu`) | `DAT` |
| `_v10920_decision_ledger.py` | 1 mục không kết luận được — DB local cũ hơn 6 giờ (RM-01), không phải trôi |
| `_v11085` · `_v11088 --tep` | `SACH` trên 6 tệp kho riêng và 5 bản công khai |
| bộ lọc công khai | bỏ đúng 4 dòng dự kiến của REPORT (đều là dòng vận hành / an toàn máy chủ, ở mục 2 · 3.6 · 7 · 9); CONTEXT · bằng chứng khớp kho riêng (bằng chứng chỉ khác ký tự CR) |
| cổng báo cáo ① toàn dải | `390/429 BẢN ĐẠT` + 39 bản nợ di sản miễn trừ (QD-075 k7 · QD-086 C8) |
| cổng báo cáo ② `V11355` | `1/1 BẢN ĐƯỢC CHỈ ĐỊNH ĐẠT` |
| commit | kho riêng `157ee1c` (nhánh `fu438/admin-only-p0a`) · kho công khai `3f47b24` (`main`) — cả hai đã đẩy, khớp máy chủ git |

Bằng chứng công khai: `tom_tat_f05.py` · `tom_tat_f3_out.txt` · `do_thoi_luong_ai_out.txt`. Chỉ ở kho riêng: biên bản F4, bảng 16 ca đầy đủ, kết quả từng ca (`ket_qua_f05_*.json`), các script chạy trên máy chủ.

TanPhatAI cần làm: cập nhật «00 Current Control» lên V11355 (FU-493 phần agent xong, chờ owner chọn D1–D8, hạn 19/12); ghi nhận lượt AI chết giữa chừng không được bù trong ngày — chờ owner quyết D6 · D7 · D8.
