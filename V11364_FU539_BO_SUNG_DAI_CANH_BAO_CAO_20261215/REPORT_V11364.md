# REPORT V11364 — FU-539: lượt bổ sung đài thiếu sau giờ xổ + cảnh báo cào hỏng / thiếu đài ĐÃ CÀI 15/12 12:28:44 (QD-103 Phần 3: 1 làm · 2 (a) · 3 (a))

**Ngày:** 15/12/2026 (11:55 → 12:55) · **Tầng:** `DEPLOYED` + đã kiểm thứ đang phục vụ (sha tệp máy chủ · nhật ký khởi động 24 job · cron 3 dòng · tệp
cảnh báo chạy chỉ đọc trên máy chủ) · **chưa chạy tự nhiên** — lượt thật đầu tiên 17:05 (bổ sung MN) · 17:10 (cảnh báo) hôm nay · **Căn cứ:** QD-103
(owner 15/12/2026 10:53:58).

## 1. Tóm tắt

- **Đã cài lúc 12:28:44** (ngoài mọi giờ cấm, phiếu cài 6 mục): **5 job bổ sung đài thiếu** trong scheduler — 17:05 MN · 18:05 MT · 19:05 MB (35 phút sau
  giờ cào từng miền) · 19:40 cả ba miền · 04:40 sáng hôm sau cả ba miền (ngày hôm qua) — và **tệp cảnh báo cào đứng riêng** chạy bằng cron 17:10 · 18:10 ·
  19:10 · 19:45 · 04:45. Một lần khởi động lại: PID 4028123 → 4045961 · job 19 → 24 (đúng 19 + 5) · 0 Traceback · khách vẫn 401 · nội dung dòng cũ 4 bảng
  khoá giữ nguyên. **Không đổi** số · cách chấm · prompt · roster · bộ chọn model · giờ của 19 job cũ · lược đồ bảng.
- **Lượt bổ sung làm gì:** đủ đài + đủ thẻ giải + đã dò ⇒ thoát, không cào (ngày thường chỉ tốn một dòng nhật ký). Thiếu ⇒ cào bằng đúng bộ cào đang chạy
  (bộ chọn v3) ⇒ **chỉ THÊM** đài chưa có, đủ thẻ giải, có trong lịch thứ đó ⇒ đủ thì dò. **Không** ghi đè đài / ô đã có · **không** dò khi chưa đủ ·
  **không** gọi dự đoán nào · **không** chạy chồng job cào chính · cờ đã dò bật mà còn thiếu (khoá L1) ⇒ không làm gì, chỉ báo · không đọc được lịch, hoặc
  bảng kết quả có đài **ngoài lịch** ⇒ không làm gì, báo «cần người xem».
- **Cảnh báo cào (đề xuất 1, phủ cả MB):** không có kết quả ⇒ `SCRAPE_NO_RESULT` CRITICAL · có đài ngoài lịch ⇒ `SCRAPE_SCHEDULE_MISMATCH` CRITICAL · thiếu
  đài / thiếu ô ⇒ `SCRAPE_INCOMPLETE` WARNING (lên CRITICAL ở lần cuối 19:45 / 04:45) · đủ lại ⇒ tự đóng cảnh báo đang mở + ghi `SCRAPE_FILLED` INFO.
- **Thử trước cài:** 15 ca đầu–cuối trên bản chép (job cào thật · job bổ sung thật · cảnh báo thật · đồng hồ giả · khoá mạng · nguồn = trang thật đã lưu) —
  mỗi ca mã mới đạt mọi phép, mã cũ trượt ít nhất một phép ⇒ 15/15 · phép đăng ký job gọi `init_scheduler()` thật ⇒ 8/8 · `kiem_qd103.py` thêm K4 (lượt
  bổ sung không gọi dự đoán, không ép dò) + K5 (cảnh báo chỉ ghi `system_alerts`) ⇒ thử chặn 17/17.
- **Một lỗi bắt được TRƯỚC khi cài:** bản nháp coi «đủ» theo **số dòng** ⇒ 2 đài sai ngày + 3 đài đúng = 5 ≥ 3 sẽ bị coi là đủ và **dò bằng đuôi sai**. Đã
  sửa: so **tập tên đài** với lịch; có đài ngoài lịch ⇒ không cào / thêm / dò + cảnh báo lệch lịch (ca F2L · F2X).
- **Đề xuất 2 (a) xong như đã hứa:** giữ hành vi chuỗi MB; sửa 6 câu nhật ký «không có lượt cào lại / dò theo lịch» cho khớp hành vi mới; phép
  `_v20261207_kiem_qd099.py` ghim chữ mới, cấm chữ cũ (thử chặn 57/57).
- **Bộ đọc lượt tự nhiên bản đầu báo đạt giả** (đọc 12:33, chưa lượt nào chạy, vẫn `DAT`) — đã sửa: đọc sớm ⇒ `CHUA_TOI_GIO`; mỗi mốc đã tới giờ phải có
  đúng một dòng kết quả / một lần chạy; thử chặn 15/15.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 10:53:58 | «… Phàn 3 1/ làm 2/a 3/a, thiếu phải cào cho đủ cái này đã nhắc nhiều lần rồi thiếu khả năng là đài sổ muộn vượt mốc nên mới thiếu anh nghĩ lý do là đây. Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu mới liên tục . …» (toàn văn ở REPORT_V11363 mục 2 · QD-103 `nguyen_van`) | XÁC_NHẬN · YÊU_CẦU |

- Bản này làm **Phần 3**: 1 (cảnh báo) · 2 (a) (giữ chuỗi MB, sửa câu nhật ký) · 3 (a) (lượt bổ sung — cách «kiểm tra hàng ngày ở mốc sau giờ sổ» anh nêu).
  Phần 2 đã cài ở V11363. **Phần 1 (FU-493 D1–D8) anh chưa trả lời.**
- Không có lời owner mới **trong phiên này** từ 10:53:58. Các lời owner ~12:10 → 12:24 về máy chủ mới cho Hermes thuộc **phiên song song** «Hostinger KVM 2
  cho Hermes» — phiên đó tự ghi 4 dòng sổ tương tác; bản này không làm việc đó, không commit 4 dòng đó.

## 3. Đào bới / phát hiện

### 3.1 Mã đã dựng (`web/backend/scheduler.py`, khối FU-539 sau `_sync_auto_update`)

- `_bo_sung_dai_thieu(miền, ngày, lượt)` (`scheduler.py:2734`): đọc kỳ vọng số đài (`EXPECTED_STATION_COUNT`) + lịch thứ đó (`scraper._v3_lich`, cùng hàm
  bộ cào dùng) ⇒ thứ tự xét: không có kỳ vọng ⇒ SKIP · job cào chính miền này đang chạy ⇒ SKIP · cờ dò đã bật: đủ ⇒ SKIP, thiếu ⇒ VAN_THIEU «khoá L1» ·
  không đọc được lịch ⇒ VAN_THIEU · có đài ngoài lịch ⇒ VAN_THIEU «cần người xem» · đủ mà chưa dò ⇒ dò · thiếu ⇒ cào `scrape_region` ⇒ thêm đài thiếu (tên so
  sau quy chuẩn theo miền + thứ ở cả hai phía) ⇒ đủ thì dò.
- `_run_bo_sung_dai_job(phạm vi, lượt)` (`scheduler.py:2869`): khoá không chặn (lượt khác đang giữ ⇒ bỏ lượt) · lượt 04:40 dừng ở 04:55 (không chồng lượt
  sáng 05:00) · lỗi một miền ghi `BO_SUNG_DAI_LOI` rồi đi tiếp miền sau. Giờ VN lấy từ `vn_timezone.vn_now` (một nguồn cho cả hệ).
- `_sync_auto_update` đánh dấu miền đang cào (`_FU539_CAO_DANG_CHAY`) và bỏ dấu trong `finally`.
- `init_scheduler` thêm 5 job (`scheduler.py:8602` · `:8610` · `:8618`), mỗi job `max_instances=1` · `coalesce` · trễ cho phép 600 giây.

### 3.2 Lỗi «đếm số dòng» bắt được trước cài

Bản nháp: `đủ = số dòng ≥ kỳ vọng và không đài nào thiếu ô`. Ca thử F2L (MT thứ Bảy có 2 đài thứ Sáu lọt vào bảng + 3 đài đúng): 5 ≥ 3 ⇒ coi là đủ ⇒ dò bằng
đuôi của cả 5 đài. Sửa: tính thêm `đài ngoài lịch = tập tên trong bảng − tập tên theo lịch`; có đài ngoài lịch ⇒ không cào / thêm / dò, ghi VAN_THIEU, cảnh
báo `SCRAPE_SCHEDULE_MISMATCH` CRITICAL. Ca F2X: nguồn trả bảng đài thứ Sáu (hai nguồn khớp nhau) ⇒ bộ chọn v3 bỏ «ngoài lịch», không thêm đài nào.

### 3.3 Giờ VN

Bản nháp đọc `ZoneInfo("Asia/Ho_Chi_Minh")` trong `try … except ImportError` — máy thiếu dữ liệu múi giờ ném `ZoneInfoNotFoundError` (không phải
`ImportError`) ⇒ job vỡ. Đổi sang `vn_now()` như `_add_log`.

### 3.4 Thử đầu–cuối 15 ca (`fu539/thu_bo_sung_dai.py` ⇒ `thu_bo_sung_dai_out.txt`, 276 giây)

| ca | tình huống | mã mới | mã cũ trượt |
|---|---|---|---|
| N0 | ngày thường đủ 4/4 — lượt 17:05 thoát, cảnh báo im | 8/8 | 2/8 |
| A2L | mọi nguồn thiếu TP. HCM suốt vòng chờ; 17:05 nguồn đủ ⇒ thêm + dò + `SCRAPE_FILLED` | 10/10 | 6/10 |
| A2N | TP. HCM thiếu mãi ⇒ WARNING 17:10 · CRITICAL 19:45 · 04:45 không ghi trùng | 9/9 | 5/9 |
| R1 | khởi động lại giữa vòng chờ (3/4, không job chính chạy tiếp) ⇒ 17:05 điền | 7/7 | 4/7 |
| F2L | bảng có 2 đài sai ngày ⇒ không thêm, không dò, cảnh báo lệch lịch | 8/8 | 2/8 |
| F2X | nguồn trả bảng đài thứ khác ⇒ không thêm đài ngoài lịch | 7/7 | 2/7 |
| D1F | Long An thiếu 2 ô G4 lúc 17:05 (không thêm) ⇒ 19:40 đủ ⇒ thêm + dò + đóng cảnh báo | 8/8 | 6/8 |
| SK | đủ + đã dò cả ba miền ⇒ mọi lượt thoát, không cào | 7/7 | 2/7 |
| E1F | MB không nguồn nào có ⇒ 19:10 `SCRAPE_NO_RESULT`; 19:40 có ⇒ điền + đóng | 8/8 | 6/8 |
| KL | cờ dò đã bật mà 3/4 (khoá L1) ⇒ không cào / thêm / dò | 6/6 | 1/6 |
| JC | job cào chính đang chạy · lượt khác giữ khoá ⇒ cả hai bỏ lượt | 6/6 | 2/6 |
| TC | nguồn trả TP. HCM dưới tên «HCM» với một ô khác ⇒ không ghi đè, chỉ thêm Long An | 6/6 | 3/6 |
| SA | 04:40 điền ngày hôm qua; 04:56 dừng | 6/6 | 4/6 |
| LO | ghi DB lỗi ở MN và MT ⇒ `BO_SUNG_DAI_LOI`, job không sập, vẫn xét MB | 5/5 | 2/5 |
| KL2 | không đọc được lịch ⇒ không cào, không thêm | 5/5 | 1/5 |

Mọi ca còn soát chung: không hàm dự đoán nào được gọi trong lượt bổ sung · không `BO_SUNG_DAI_LOI` (trừ LO). Hàm được gọi khi dò (ca SA): `verify_prediction` ·
`verify_final_bundle` · `classify_day_status` · `_v11210_bao_thieu_model` · `_materialize_closeout_measurements` — đúng chuỗi dò sẵn có, không có lệnh dự
đoán.

### 3.5 Phép đăng ký job (`fu539/thu_dang_ky_job.py`)

Gọi `init_scheduler()` thật trên bản chép (APScheduler `start(paused=True)`, lượt bù khởi động thay bằng hàm rỗng, khoá mạng), so hàm · tham số · trigger ·
`max_instances` · `coalesce` · trễ cho phép: mã cũ 20 job · mã mới 25 · 5 job mới đúng giờ / tham số · 20 job cũ y hệt ⇒ 8/8. Trên máy chủ nhật ký khởi động
đếm «Added job» 19 → 24 — chênh **+5 ở cả hai nơi**; lệch nền 20 ↔ 19 có từ trước, chưa tra nguyên nhân (phép so dùng chênh lệch).

### 3.6 Kiểm trước cài trên máy chủ (12:23, chỉ đọc)

scheduler `6f7097a987b891c8` (= git HEAD) · tệp cảnh báo chưa có · cron dấu FU-539: 0 / 178 dòng · PID 4028123 · health 200 · `/choi` + 2 route admin 401 ·
«Added job» 19 · job bổ sung 0/5 · Traceback 0 ⇒ `KIEM_TRUOC_FU539D=DAT`.

### 3.7 Phát hiện có sẵn (không do bản này): nhánh V5.3 so tên đài thô

`scheduler.py:1474` (nhánh V5.3 trong `_run_auto_update`, cào lại khi đã có một phần): `new_stations = [r for r in fresh_results if r['station'] not in
existing_stations …]` — so tên **chưa quy chuẩn**. Nếu nguồn trả một đài đã có dưới tên khác (ca TC: «HCM»), nhánh này coi là đài mới rồi
`save_lottery_result` (quy chuẩn tên + INSERT OR REPLACE) có thể ghi đè dòng đã có. **Chưa đo** có xảy ra thật không (cần soát bộ cào có quy chuẩn tên trước
khi trả hay không). Lượt bổ sung mới **không** dùng cách so này. Ghi vào theo dõi FU-539, không sửa ở bản này.

### 3.8 Bộ đọc lượt tự nhiên đạt giả

`doc_tu_nhien_539d.py` bản đầu chỉ xét các mốc theo giờ hiện tại, không theo lượt được hỏi ⇒ 12:33 (chưa lượt nào chạy, tệp nhật ký cảnh báo chưa có) in
`TU_NHIEN_539D_1710=DAT`. Đã xoá tệp đầu ra đó; viết lại phần phán (đọc trước giờ lượt ⇒ `CHUA_TOI_GIO`, không ghi tệp; mỗi mốc bổ sung đã tới giờ +5 phút
phải đúng một dòng kết quả mỗi miền; mỗi mốc cảnh báo +2 phút phải đúng một lần chạy xét đúng ngày, có `CANH_BAO_CAO=XONG`) ⇒ `thu_doc_tu_nhien_539d.py`
15/15; chạy lại thật 12:35 ⇒ `CHUA_TOI_GIO`, không tệp.

### 3.9 Hệ quả vận hành đã biết

- Ngày không xổ (Tết) cảnh báo sẽ ghi `SCRAPE_NO_RESULT` CRITICAL — tệp cảnh báo đọc lịch theo thứ, không có lịch nghỉ. Nhiễu đã biết, xử khi tới.
- Ngày lượt bổ sung thật sự điền đài: `lottery_results` thêm dòng, phần dò cập nhật `predictions` / `final_bundles` — như job cào chính làm khi đủ đài; băm 4
  bảng khoá ngày đó đổi tự nhiên, không phải lỗi.

## 4. Hướng xử lý và vì sao chọn

- **«Kiểm tra hằng ngày sau giờ xổ», không nới vòng chờ:** từ 14/04 chưa ngày nào cần chờ quá 1.125 giây (V11363); nới vòng chờ của job MN sẽ chồng giờ job
  cào MT. Lượt riêng bắt đúng các ca vòng chờ không cứu được: nguồn hỏng lâu · khởi động lại giữa vòng chờ · một đài thiếu ở mọi nguồn.
- **35 phút sau giờ cào:** vòng chờ 30 phút + 5 phút đệm ⇒ không chạy khi job chính còn chờ (thêm chốt đánh dấu miền đang cào). **19:40:** sau lượt MB 19:05,
  trước job đánh giá dự phòng 20:00. **04:40:** trước lượt sáng 05:00, tự dừng 04:55.
- **Không gọi dự đoán:** `_rerun_free_models_after_scrape` ghi đè dự đoán (INSERT OR REPLACE) không kiểm giờ khoá; chuỗi AI miền sau đã qua mốc khoá ở mọi
  giờ chạy của lượt này. Dự đoán MB đọc MN từ DB lúc chạy, nên MN điền lúc 17:05 vẫn tới MB qua đường sẵn có.
- **Dò không ép, giữ khoá L1, giữ cổng đủ đài (B-STRICT):** cùng luật với job cào chính — QD-102 «không hạ chuẩn soát, không ghi đè dữ liệu».
- **Cảnh báo là tệp đứng riêng chạy bằng cron** (như D7): vẫn chạy khi dịch vụ chính hỏng; không import scheduler; chỉ ghi `system_alerts`.

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `web/backend/scheduler.py` | khối FU-539 (hai hàm + chốt + 5 job) · 6 câu nhật ký + chú thích khớp hành vi (đề xuất 2 (a)) — sha `6f7097a987b891c8` → `42624287ff805250` |
| `web/backend/_v20261215_canh_bao_cao.py` (mới) | cảnh báo cào phủ ba miền — sha `9e835b03d98ce918` |
| `web/backend/_v20261207_kiem_qd099.py` | ghim câu nhật ký mới, cấm câu cũ (chỉ ở kho; máy chủ không có tệp này) |
| `chi_thi_1512/kiem_qd103.py` | thêm K4 · K5 + 9 ca thử chặn (T8 · T8b · T8c · T9–T14) |
| `chi_thi_1512/fu539/thu_bo_sung_dai.py` (+ `_out.txt` · `_out.json`) | 15 ca đầu–cuối, mã mới ↔ mã cũ |
| `chi_thi_1512/fu539/thu_dang_ky_job.py` (+ `_out.txt`) | phép đăng ký job |
| `chi_thi_1512/fu539/phieu_cai_fu539d.md` | phiếu cài 6 mục |
| `chi_thi_1512/fu539/cai_fu539d.py` (+ `_kiem_truoc_out` · `_cai_out` · `_sau_cai_out` · `_moc.json`) | bộ cài — **kho riêng** (mở kết nối máy chủ) |
| `chi_thi_1512/fu539/doc_tu_nhien_539d.py` (kho riêng) + `thu_doc_tu_nhien_539d.py` (+ `_out.txt`) | bộ đọc lượt tự nhiên + thử chặn phần phán |
| `chi_thi_1512/BANG_VIEC_MO_20261215.md` | dòng FU-539 |
| sổ theo dõi · sổ quyết định | FU-539 khối cập nhật (giữ hạn 16/12) · QD-103 `kiem_code` thêm K4/K5 |

## 6. Cổng kiểm

**Phiếu cài (PRJ-INSTALL-CHECKLIST-001) — trích `fu539/phieu_cai_fu539d.md`:**

| mục | nội dung |
|---|---|
| 1 Quyền | không route mới; khách: `/choi` + 2 route admin 401; lượt bổ sung chỉ ghi những bảng job cào chính đã ghi khi đủ đài; cảnh báo chỉ ghi `system_alerts`, đọc DB `mode=ro` |
| 2 Giờ cấm | cài 12:28:44 — ngoài 05:00–06:30 · 15:00–18:45 · phút :04–:06; bộ cài còn tự tránh 19:35–20:30 · 03:15–03:25 · 03:45–03:55 · 04:35–05:00 |
| 3 Phép riêng | lượt bổ sung `thu_bo_sung_dai.py` 15/15 · đăng ký job `thu_dang_ky_job.py` 8/8 · câu nhật ký `kiem_qd099` 57/57 · ràng buộc máy `kiem_qd103` K4/K5 17/17 |
| 4 Điểm dừng | Traceback · PID không đổi · health ≠ 200 · khách không 401 · «Added job» ≠ 24 · thiếu job bổ sung · sha phục vụ sai · cron ≠ 3 dòng · cảnh báo chạy trên máy chủ không ra XONG · nội dung dòng cũ 4 bảng khoá lệch |
| 5 Gỡ về | `cai_fu539d.py --go-ve` (~2 phút) — trả `scheduler.py` bản cũ giữ trên máy chủ (kiểm sha trước khi trả) · cất tệp cảnh báo · bỏ 3 dòng cron · khởi động lại một lần · so sha / PID / cron |
| 6 Kiểm sau cài | thứ đang phục vụ: sha 2 tệp máy chủ · nhật ký khởi động 24 job + 5/5 job bổ sung · tệp cảnh báo chạy trên máy chủ (phát lại 14/12 19:45 + bây giờ) |

| phép | kết quả |
|---|---|
| `thu_bo_sung_dai.py` | `THU_BO_SUNG_DAI=DAT` · 15/15 (mỗi ca mã cũ trượt ≥ 1 phép) |
| `thu_dang_ky_job.py` | `THU_DANG_KY_JOB=DAT` · 8/8 |
| `kiem_qd103.py` · `--thu-chan` | `KIEM_QD103=DAT` · 17/17 |
| `_v20261207_kiem_qd099.py` · `--thu-chan` | `KIEM_QD099=DAT` · 57/57 |
| `cai_fu539d.py` kiểm trước (12:23) | `KIEM_TRUOC_FU539D=DAT` |
| `cai_fu539d.py --cai` (12:28:29 → 12:31:5x) | `CAI_FU539D=DAT` · sha máy chủ = bản cài · cron 178 → 181 (3 dòng dấu) · PID 4028123 → 4045961 · «Added job» 24 (mong 24) · job bổ sung 5/5 · Traceback 0 · khách 401 · cảnh báo trên máy chủ: 14/12 19:45 `MN=DU MT=DU MB=DU` · 12:31 `chua_toi_gio_phan` · 4 bảng khoá: predictions `4b65c7f7bb9fd916` · final_bundles `ccf975c5338e7a93` · lottery_results `4ac3d8a3174eb1ba` · model_daily_eval `9b7083332f315c54` giữ nguyên |
| `cai_fu539d.py --sau-cai` (12:32:55, chạy riêng) | `SAU_CAI_FU539D=DAT` |
| `thu_doc_tu_nhien_539d.py` | `THU_DOC_TU_NHIEN_539D=DAT` · 15/15 |
| `doc_tu_nhien_539d.py --luot 1710` lúc 12:35 | `CHUA_TOI_GIO` (đúng — chưa tới giờ), không ghi tệp |
| `kiem_qd102.py` | `KIEM_QD102=DAT` |

Cổng tài liệu + bộ lọc công khai + cổng báo cáo: `CONVERSATION_CONTEXT_V11364`.

## 7. Vướng vấp

- Lỗi «đếm số dòng» (3.2) và lỗi giờ VN (3.3) — cả hai bắt được khi tự soát lại mã trước khi viết bộ cài; ca F2L · F2X · KL2 thêm vào bộ thử từ đó.
- `thu_dang_ky_job.py` bản đầu báo 7 job «đổi» giả: tham số `functools.partial` mang địa chỉ bộ nhớ, trigger kiểu ngày dựng từ giờ thật ⇒ chuẩn hoá (tên +
  tham số; trigger ngày chỉ so kiểu).
- `kiem_qd103.py` ca T8 trượt lần đầu: `_rerun_free_models_after_scrape` không chứa chữ «predict» ⇒ mẫu cấm rộng hơn (`rerun|combo|smart|…`) + danh sách gọi
  được.
- Soát lại bộ cài trước khi chạy tìm 3 lỗi: chốt gỡ về chặn nhầm khi tệp «nếu có» vắng · biểu thức kiểm gỡ về rối · chuỗi sha phép thử không khớp đầu ra
  `thu_dang_ky_job` ⇒ sửa cả ba, chạy lại phép đăng ký job.
- **Dòng cuối `cai_fu539d_cai_out.txt` sai chữ:** «lượt chạy thật đầu tiên: bổ sung 04:40 + cảnh báo 04:45 ngày mai» — câu viết cứng từ lúc định cài tối. Cài
  trưa nên lượt thật đầu tiên là **17:05 bổ sung MN · 17:10 cảnh báo hôm nay**. Tệp đầu ra giữ nguyên (bằng chứng lượt đã chạy); bộ cài sửa để tính theo
  giờ cài.
- Bộ đọc lượt tự nhiên đạt giả (3.8).

## 8. Gỡ về

`python docs/phien_20261206/chi_thi_1512/fu539/cai_fu539d.py --go-ve` — trả `scheduler.py` bản cũ (kiểm sha `6f7097a987b891c8` trước khi trả) · cất tệp
cảnh báo khỏi thư mục mã · bỏ 3 dòng cron mang dấu · khởi động lại một lần · so sha / PID / cron (~2 phút). Kho: `git revert` commit của bản này. Dữ liệu
lượt bổ sung đã điền (dòng đài đúng + cờ dò) và cảnh báo đã ghi: **giữ** — là dữ liệu đúng, không ghi đè; cảnh báo đóng bằng nút «đã xử lý».

## 9. Theo dõi tiếp

| việc | ai | chặn ở đâu |
|---|---|---|
| FU-539 lượt tự nhiên: bổ sung 17:05 · 18:05 · 19:05 · 19:40 + cảnh báo 17:10 · 18:10 · 19:10 · 19:45 (`doc_tu_nhien_539d.py --luot 1710 / 1810 / 1910 / 1945`) | agent 17:16 · 18:16 · 19:16 · 19:51 | chờ giờ |
| FU-539 lượt sáng 16/12: bổ sung 04:40 + cảnh báo 04:45 (`--luot 0445 --ngay 2026-12-15`) | agent 04:51 | chờ giờ |
| FU-539 lượt cào tự nhiên 15/12 (MN 16:30 · MT 17:30 · MB 18:30 — `kiem_tu_nhien_539c3.py`) | agent 18:50 | chờ giờ |
| FU-493 D7 lượt tự nhiên 16:53 · 17:53 · 18:10 | agent 18:50 | chờ giờ |
| FU-539: nhánh V5.3 so tên đài thô (3.7) — đo bộ cào có quy chuẩn tên trước khi trả không; nếu không thì trình cách sửa | agent | bản sau; sửa cần QD (đổi hành vi ghi kết quả) |
| FU-539: ngày Tết — cảnh báo `SCRAPE_NO_RESULT` giả (3.9) | agent | trước Tết (tháng 2/2027) |
| **FU-493 Phần 1 — D1–D8 an toàn học lại** (khuyến nghị: D1 có · D2 (b) · D3 có · D4 có · D5 có · D6 có · D8 chưa) — **D3 + D4 phải cài trước Chủ Nhật 20/12 02:00** | anh | chưa trả lời — `chi_thi_1512/CAU_HOI_OWNER_GIAI_NGHIA_20261215.md` Phần 1 |
| FU-496: xem 3 khung đợt 2 + 4 khung đợt 1 trên trình duyệt | anh | đăng nhập admin |
| prompt — chọn (a) / (b) / (c) hoặc số mục (`prompt/21_CAU_LECH_PROMPT_20261215.md`) | anh | sửa mục nào cũng cần mã QD mới |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «3/a, thiếu phải cào cho đủ … Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu mới liên tục» — 15/12/2026 10:53:58 | QD-103 `nguyen_van` · `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | 5 job bổ sung + tệp cảnh báo đang phục vụ từ 12:28:44 (sha máy chủ `42624287ff805250` · `9e835b03d98ce918`, 24 job, 3 dòng cron); chưa chạy lượt thật nào lúc viết | `fu539/cai_fu539d_cai_out.txt` · `cai_fu539d_sau_cai_out.txt` · `scheduler.py:2734` · `:2869` · `:8602–8618` |
| `CODE_DID` | lượt bổ sung không gọi hàm dự đoán nào; chỉ thêm đài chưa có, trong lịch, đủ thẻ giải | `kiem_qd103.py` K4 · `thu_bo_sung_dai_out.txt` (phép chung mọi ca) |
| `DOC_SAID` | nhật ký cũ: «Chưa dò: H2 đã nghỉ (V17.11) ⇒ KHÔNG có lượt cào lại/dò theo lịch» | `scheduler.py` (VERIFY_DEFERRED, trước bản này) |

**Lệch đã thấy:** `DOC_SAID` (câu nhật ký «không có lượt cào lại / dò theo lịch») ≠ `CODE_DID` sau bản này (có lượt bổ sung theo lịch) ⇒ sửa 6 câu cùng lần
cài, phép `kiem_qd099` ghim chữ mới. `OWNER_SAID` hai cách («nới thời gian verify» hoặc «kiểm tra hàng ngày sau giờ sổ») ↔ `CODE_DID`: làm cách thứ hai,
vòng chờ 30 phút giữ nguyên (lý do mục 4). `DOC_SAID` (dòng cuối đầu ra bộ cài «lượt đầu 04:40 ngày mai») ≠ thật (17:05 hôm nay) — ghi ở mục 7.

TanPhatAI cần làm: ghi FU-539 lượt bổ sung đài thiếu + cảnh báo cào là **DEPLOYED 15/12 12:28:44, đã kiểm thứ đang phục vụ, chưa chạy tự nhiên** (lượt đầu
17:05 / 17:10); ghi QD-103 nay có phép máy cho cả phần FU-539 (`kiem_qd103.py` K4/K5); ghi số job máy chủ 19 → 24; ghi FU-493 Phần 1 (D1–D8) **vẫn chưa có
câu trả lời của anh**, D3 + D4 phải cài trước 20/12 02:00; theo dõi phát hiện nhánh V5.3 so tên đài thô. Code đi trước tài liệu: cài 12:28 trước khi ghi sổ
— dòng sổ tương tác 15/12 10:53:58 (kết quả · V11364).
