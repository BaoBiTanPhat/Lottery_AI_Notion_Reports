# Phiếu cài FU-539 3(a) + đề xuất 1 — lượt bổ sung đài thiếu + cảnh báo cào (QD-103)

Owner 15/12/2026 10:53:58: «Phàn 3 · 1/ làm · 2/a · 3/a, thiếu phải cào cho đủ cái này đã nhắc nhiều lần rồi … kiểm tra hàng ngày ở mốc sau giờ sổ
để có dữ liệu mới liên tục.» Thiết kế: `THIET_KE_3A_DE_XUAT_1.md` (phương án B). Bộ cài: `cai_fu539d.py` (kho riêng).

Thay đổi:

| tệp | trước → sau | vì sao |
|---|---|---|
| `web/backend/scheduler.py` | `6f7097a987b891c8` → `42624287ff805250` | 5 job bổ sung (17:05 · 18:05 · 19:05 · 19:40 · 04:40) + hàm `_bo_sung_dai_thieu` + câu nhật ký khớp hành vi (VERIFY_DEFERRED ×3 · DOWNSTREAM_BLOCKED ×2 · FALLBACK_BLOCKED — đề xuất 2 (a) giữ hành vi, sửa câu như đã hứa) |
| `web/backend/_v20261215_canh_bao_cao.py` | chưa có → `9e835b03d98ce918` | cảnh báo cào hỏng / thiếu đài, phủ cả MB; cron 17:10 · 18:10 · 19:10 · 19:45 · 04:45 (3 dòng, dấu «FU-539 canh bao cao») |
| `web/backend/_v20261207_kiem_qd099.py` | máy chủ KHÔNG có tệp này ⇒ không thêm | bộ kiểm câu nhật ký chỉ chạy ở kho |

KHÔNG đổi: số · prompt · roster · quyền · giờ 20 job cũ · lịch dự đoán · lược đồ bảng. Lượt bổ sung chỉ THÊM đài thiếu, không ghi đè, dò khi đủ, KHÔNG gọi
dự đoán nào.

## 1. Quyền

- Không route mới, không đổi route cũ. Khách chưa đăng nhập: `/choi` · `/api/admin/money-board` · `/api/admin/master-board` phải giữ 401 (kiểm trước cài
  15/12 12:23: 401 cả ba).
- Lượt bổ sung chạy trong tiến trình dịch vụ (như job cào chính), ghi đúng những bảng job cào chính đã ghi khi đủ đài: `lottery_results` (chỉ THÊM dòng
  đài chưa có) · cờ `daily_stats.{miền}_updated/_verified` · `draw_availability_daily` · `scheduler_logs`, và phần dò (`verify_prediction` ·
  `verify_final_bundle`) như job chính. Không thêm lệnh ghi nào ngoài phạm vi QD-103 3(a).
- Cảnh báo cào là script đứng riêng, KHÔNG import scheduler, chỉ ghi `system_alerts` (kiem_qd103 K5 soát bằng máy), đọc DB qua `mode=ro`.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Cài ngày 15/12 trong khung 12:30–14:30, ngoài 05:00–06:30 và 15:00–18:45; không chạy ở phút :04–:06. Bộ cài tự từ chối trong khung cấm chung và
thêm 19:35–20:30 (lượt bổ sung 19:40 · cảnh báo 19:45 · job chấm 20:00 · 20:20) · 03:15–03:25 · 03:45–03:55 · 04:35–05:00. Khung trưa không có job đánh
giá model nào chạy (16:50 · 17:45 · 18:45 · 20:20) ⇒ băm 4 bảng khoá không bị lượt REPLACE làm lệch giả.

## 3. Phép kiểm riêng từng thay đổi (RM-15: đạt trên mã mới, trượt trên mã cũ)

| thay đổi | phép | kết quả trước cài |
|---|---|---|
| lượt bổ sung đài thiếu | `thu_bo_sung_dai.py` — 15 ca ĐẦU–CUỐI trên bản chép (job cào thật · job bổ sung thật · cảnh báo thật · đồng hồ giả · khoá mạng · nguồn = trang thật 12/12), mỗi ca chạy trên mã mới VÀ mã cũ | `THU_BO_SUNG_DAI=DAT` 15/15 (mã mới đạt mọi phép, mã cũ trượt ≥ 1 phép mỗi ca) |
| đăng ký 5 job | `thu_dang_ky_job.py` — `init_scheduler()` THẬT trên bản chép (APScheduler `start(paused=True)`) | `THU_DANG_KY_JOB=DAT` 8/8 — mới 25 job = cũ 20 + 5; 20 job cũ y hệt |
| câu nhật ký | `_v20261207_kiem_qd099.py` + `--thu-chan` | `KIEM_QD099=DAT` · thử chặn 57/57 |
| cảnh báo cào | các ca A2L · A2N · D1F · E1F · F2L · F2X · SK · SA của `thu_bo_sung_dai.py` gọi `CB.main` thật trên DB chép | đạt trong 15/15 ở trên |
| ràng buộc máy QD-103 | `kiem_qd103.py` K4 (thân lượt bổ sung không gọi dự đoán, không ép dò, đi qua bộ chọn v3 + lịch + thẻ giải + cờ L1, đủ 5 job) · K5 (cảnh báo không import scheduler, chỉ ghi `system_alerts`) + `--thu-chan` | `KIEM_QD103=DAT` · thử chặn 17/17 |

## 4. Điểm dừng (thấy là gỡ ngay bằng `--go-ve`)

- Traceback trong 3 phút đầu sau khởi động lại · PID không đổi · health ≠ 200 · khách không còn 401.
- «Added job» lần khởi động mới ≠ 24 (19 + 5) · nhật ký khởi động không có đủ 5/5 job bổ sung.
- sha tệp đang phục vụ ≠ bản cài · crontab không có đúng 3 dòng dấu «FU-539 canh bao cao».
- cảnh báo cào chạy chỉ-đọc trên máy chủ (phát lại 14/12 19:45 và bây giờ) không ra `CANH_BAO_CAO=XONG`.
- băm NỘI DUNG dòng cũ 4 bảng khoá lệch.

## 5. Gỡ về

`python docs/phien_20261206/chi_thi_1512/fu539/cai_fu539d.py --go-ve` (~2 phút): trả `scheduler.py` bản cũ (bản cũ giữ trên máy chủ lúc cài, đuôi
`.pre_fu539d_1512_<giờ>`, kiểm sha `6f7097a987b891c8` TRƯỚC khi trả) · cất tệp cảnh báo khỏi thư mục mã · bỏ 3 dòng cron mang dấu (bản crontab cũ giữ
cùng chỗ) · khởi động lại `lottery` một lần · so sha / PID / cron. Có chốt: tệp nào đã bị một đợt cài SAU đổi thì không trả gì (gỡ đợt sau trước).
Dữ liệu lượt bổ sung đã điền (dòng đài đúng, cờ dò) và cảnh báo đã ghi: GIỮ — là dữ liệu đúng, không ghi đè; cảnh báo đóng bằng nút «đã xử lý».

## 6. Kiểm sau cài (thứ ĐANG PHỤC VỤ, không phải bản trong kho)

- sha 2 tệp trên máy chủ = bản cài; nhật ký khởi động: «Added job» 24 và đủ 5 job bổ sung (dò chuỗi giờ `(17:05)` `(18:05)` `(19:05)` `(19:40)` `(04:40)`,
  mỗi chuỗi khớp đúng một tên job — đo trên bản chép 15/12).
- chạy `_v20261215_canh_bao_cao.py --chi-doc` TRÊN máy chủ (phát lại 14/12 19:45 + bây giờ).
- khách 401 · băm nội dung dòng cũ 4 bảng khoá.
- Lượt chạy thật: chiều nay bổ sung 17:05 · 18:05 · 19:05 · 19:40 + cảnh báo 17:10 · 18:10 · 19:10 · 19:45; sáng mai bổ sung 04:40 + cảnh báo 04:45 —
  đọc `scheduler_logs` (job_name `bo_sung_dai`) + `system_alerts` (SCRAPE_*) + `logs/canh_bao_cao.log` sau 19:45.

Ghi chú bảng khoá: ngày nào lượt bổ sung thật sự điền đài thiếu thì `lottery_results` có dòng mới và phần dò cập nhật `predictions` / `final_bundles`
— đúng như job cào chính làm khi đủ đài. Ngày đủ sẵn thì lượt bổ sung chỉ ghi một dòng nhật ký SKIP, không cào.
