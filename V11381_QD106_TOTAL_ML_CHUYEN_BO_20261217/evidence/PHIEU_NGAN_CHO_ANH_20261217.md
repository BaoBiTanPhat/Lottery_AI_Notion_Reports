# Phiếu ngắn cho anh — 17/12/2026 (V11381 · QD-106)

> Anh **chưa cần quyết ngay** (đúng lời bài một: «trình phiếu ngắn, dễ chọn trước»). Mỗi câu: **là gì · hiện nay · nếu đổi · rủi ro · em khuyên**.
> Mọi lựa chọn có cài đều cần **mã QD** + phiếu cài 6 mục; không lựa chọn nào hứa tăng tỉ lệ trúng (QD-085). Chi tiết ở hồ sơ ghi cuối mỗi câu.
> **Trả lời gọn** một dòng, ví dụ: «FU-539 G + ROUTE · Q1-B Q2-a Q3 có · W-a · D2(a) · Q6(b) · NHAN-hiển thị · TRUNG giữ · ASOF sửa · LSTM để sau ·
> THU không chạy» — hoặc «để sau».

## A. FU-539 — chống ghi đè kết quả xổ đã chốt

**Là gì:** chặn việc kết quả xổ của miền đã chốt bị ghi đè (cào lại muộn · ghi tay · route API · hai lệnh SQL thẳng), **và** vẫn đính chính được khi
bản cào đầu tiên sai (đúng câu bài một: «“ghi trước thắng” không được biến kết quả cào sai đầu tiên thành dữ liệu không thể đính chính»).
**Hiện nay:** chốt ghi `save_lottery_result` ghi đè không soát; 10 ca thử trên bản chép: **4 ca nặng** (ghi muộn · push bí danh · update bí danh ·
nhập Excel). Lượt theo lịch không gọi các đường này — chỉ khi có người chạy tay hay gọi route.

| mã | làm gì | 10 ca: an toàn / nhẹ / **nặng** | sửa được kết quả sai sau giờ dò? | cái giá |
|---|---|---|---|---|
| A giữ | — | 3 / 2 / **4** | được nhưng im lặng, không nhật ký, không chấm lại | — |
| C K1-DB (V11380) | khoá giao dịch DB ở chốt ghi | 5 / 3 / 1 | qua `ghi_de=True`, không nhật ký | bản đến trước thắng cả trước giờ dò |
| D hep_e2 | C + dòng 1604 + E2 + soát cờ, **bỏ** khoá bộ nhớ | 70 ca cũ / mới: nặng **0** (= K1 + K2 + K1-DB 70/70) | như C | như C |
| F | D + **đường sửa có chủ ý** (công cụ có nhật ký người + lý do, một giao dịch, chấm lại) | 5 / 3 / 1 | **được, đủ** (5/5 ca; ô số FINAL không đổi 111/111) | thêm công cụ chạy tay + 2 bảng nhật ký |
| **G** | F + **3 trigger** chặn mọi lệnh ghi sau dò không có giấy phép | **7 / 2 / 0** | như F | bộ nhập Excel không chạy trên ngày đã dò; bản đúng đến sau (trước giờ dò) phải qua công cụ |
| **ROUTE** (riêng) | sửa hai chỗ hỏng có từ trước: `/api/update` trả 500 vì `logger` không định nghĩa (`main.py:6976/6984` — em soát lại mã: đúng) · `/api/sync/push` đếm sai số ghi (`:6929`) | — | — | đổi `main.py` |

**Em khuyên: «FU-539 G + ROUTE»** — **đổi so với V11380** (em từng khuyên «K1-DB»): G thêm đường sửa có chủ ý (đáp đúng câu «không biến bản sai đầu
tiên thành không đính chính được») và trigger chặn hai lệnh SQL thẳng mà K1-DB không chặn; khoá bộ nhớ K1 + K2 không thêm gì khi đã có khoá DB. Gỡ về
bản vá đã thử 10/10. Chưa thử: chạy thật trên máy chủ · trigger trên DB đủ 16.100 hàng · ngày cũ không có dòng `daily_stats` thì trigger không bảo vệ ·
chấm lại `model_daily_eval` theo ngày (chưa có hàm). E2 (cảnh báo giả ngày Tết MB) vẫn cần anh trước 04/02/2027.
Trả lời gọn: «FU-539 G + ROUTE» / «FU-539 F» / «FU-539 K1-DB» / «FU-539 K để nguyên». Hồ sơ: `fu539/FU539_BIEN_THE_HEP_DUONG_SUA_20261217.md` mục 9.

## B. Học lại an toàn (FU-493) — muốn kịp lượt học Chủ Nhật 20/12 02:00 thì quyết trước tối 19/12

| câu | là gì | hiện nay | nếu đổi | rủi ro | em khuyên |
|---|---|---|---|---|---|
| **Q1** cách thay bộ | bộ model mới thay bộ đang phục vụ thế nào | học lại ghi thẳng từng tệp vào thư mục đang phục vụ; lượt đọc có thể gặp bộ trộn cũ / mới | **B**: dựng đủ bộ ở thư mục phiên bản → kiểm → đổi một con trỏ; lượt đọc ghim thư mục đầu lượt | sửa 3 chỗ đọc thư mục + bộ học lại; một lần đổi cấu trúc thư mục (gỡ về vài phút) | **Q1-B** — bộ thử: 0 lượt trộn, 0/20 lần bị giết để lại bộ trộn, không cần phục hồi. Thay câu VR-d |
| **Q2** `/api/ml-models/train` | API admin học xgb / rf một miền | không khung giờ cấm, không chụp checkpoint, không trang nào gọi | **a** khoá (báo «dùng nút học lại») | mất một nút chưa ai dùng | **Q2-a** — để nguyên thì mọi cách thay bộ vẫn có thể mất bản học im lặng |
| **Q3** khoá chung | mọi đường học lại giữ cùng một khoá tệp | khoá chỉ trong một tiến trình; cron 06:30 chạy tiến trình khác | thêm khoá tệp | lượt đến sau bị từ chối + cảnh báo | **có**, cài cùng Q1 |
| VR-b · VR-c | thay cả bộ hay theo miền · chặn thay khi AUC tụt | như hồ sơ V11379 | — | — | vẫn khuyên **cả bộ** · **chưa chặn** (đổi hạt giống đã làm AUC dao động tới 0,035 > ngưỡng 0,02) |
| VR-a · VR-d (V11379) | học vào vùng riêng · bịt khe đổi tên | V11379 khuyên «VR-a có · VR-d có» | Q1-B thay bước đổi tên lần lượt của VR-a và thay VR-d | — | trả lời Q1 là đủ, không cần trả lời VR-a / VR-d riêng |

Hồ sơ: `vr_watchdog/PHIEU_RIENG_HOC_LAI_AN_TOAN_20261217.md` (kèm phiếu cài 6 mục dự thảo cho Q1-B + Q2-a + Q3).

## C. Watchdog MB · model thiếu

| câu | hiện nay | em khuyên |
|---|---|---|
| **Q4** watchdog MB 17:55 | nhánh sửa bundle không bao giờ chạy (đòi ≥ 8 dòng AI, MB có 4); log ghi «Running AI chain now» dù bị chặn; lưới thật là lượt chốt 17:55 | **W-a**: giữ job, sửa chữ log cho đúng, thêm cảnh báo khi 17:56 MB vẫn thiếu bundle — không đổi số |
| **Q5** D2 (một tệp model thiếu ⇒ huỷ lượt ML sáng cả 3 miền) | mã 14/04/2026, không có quyết định của anh; xảy ra 1 lần (16/04) | **D2(a) giữ** bây giờ — **đổi so với V11366** (em từng khuyên «D2 b»): sơ đồ phụ thuộc V11370 cho thấy bỏ model hỏng rồi chạy tiếp vẫn còn 8 chỗ báo đủ; có Q1-B thì bộ thiếu tệp bị từ chối từ lúc dựng, ca này gần như hết |
| **Q6** phiếu thoái hoá im lặng (smart-ml · smart-ensemble · combo-super · thiếu scaler) | vẫn ghi như phiếu đủ, vết chỉ trong `analysis_text` | **(b)** gắn nhãn + cảnh báo, không đổi số |

## D. TOTAL

| mã trả lời | là gì | hiện nay | nếu đổi | rủi ro | em khuyên |
|---|---|---|---|---|---|
| **NHAN** | nhãn phán quyết ngoài từ vựng (`CHOT_1_SO` của Claude từ 04/12, `DE_XUAT`, `UNKNOWN` …) — 5,2% phiếu | hàm chấm cho ×1,0 (CHOT_HA là ×1,5); trang hiện «Bỏ Qua» | **hiển thị**: trang hiện đúng nhãn (không đổi số, cần ảnh duyệt) · **chấm**: gộp `CHOT_1_SO` vào CHOT_HA (đổi số) | «chấm» đổi điểm ~5% phiếu; không có căn cứ trúng hơn | **NHAN-hiển thị**; giữ hệ số chấm |
| **TRUNG** | phiếu dẫn xuất trùng nguồn (smart-ml = smart-ensemble khi cùng cặp XGB + RF; combo-super đọc lại phiếu khác) | ~6,5/10 phiếu bắt nguồn từ 4 model ML; 36/285 miền-ngày hai phiếu smart trùng hệt | đo shadow «mỗi model gốc một phiếu» (R1) | cần mã QD + ~240 ngày mới đọc được | **giữ**; chỉ đo nếu anh muốn kiểm cấu trúc |
| **ASOF** | cửa sổ tỉ lệ model khi **phát lại ngày cũ** | chỉ cận dưới «hôm nay − 30» ⇒ phát lại ngày cũ dùng cả ngày sau (rò tương lai); đường chạy hằng ngày không bị | thêm ngày mốc cho hai hàm tỉ lệ, dùng ở `_backfill_bundles.py` + tạo bundle ngày cũ | đường sống không đổi số (đã chứng minh); chỉ công cụ phát lại đổi | **ASOF sửa** ở khung cài kế; tới lúc đó không dùng hai đường này làm bằng chứng |

Hồ sơ: `truy_total_1712/TRUY_TOTAL_1712_20261217.md` · `ml_kiem_dinh/ML_KIEM_DINH_20261217.md` mục 3.

## E. LSTM · phép thử

| mã | là gì | em khuyên |
|---|---|---|
| **LSTM** | học theo ba tập (học → chọn checkpoint → kiểm cuối độc lập), chuẩn hoá chỉ trên tập học, hạt giống cố định + băm | **để sau** — lỗi phương pháp là thật nhưng không làm phồng AUC đáng kể; LSTM ≈ ngẫu nhiên. Đổi cách học là đổi model ⇒ đăng ký thử nghiệm + mã QD |
| **THU** | phép thử công bằng R0–N2 | **không chạy** nếu mục tiêu là trúng hơn (QD-085 đã đóng); ~240 ngày gộp 3 miền ở +5 điểm |

## F. FU-496 — hạn hôm nay

Em đối chiếu 7 dòng trên **mã đang phục vụ** (sha 14/14 khớp) với dữ liệu bản chép tới 12/12: **7/7 khớp ảnh anh duyệt**. Còn 5 điểm chỉ trang thật
(đăng nhập admin) mới chứng minh: dữ liệu 17/12 · bề rộng màn hình thật (5 thẻ dòng 1 xếp hàng) · giao diện sáng dòng 5–7 · ngày phía máy chủ dòng 3 ·
các số phụ thuộc dữ liệu. Anh mở trang rồi trả lời «FU-496 xem xong, khớp» / «FU-496 lệch khung số …». Hồ sơ + ảnh: `fu496/DOI_CHIEU_7_DONG_FU496_20261217.md`.
