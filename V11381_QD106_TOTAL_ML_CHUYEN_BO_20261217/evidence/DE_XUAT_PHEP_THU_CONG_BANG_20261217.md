# Đề xuất phép thử công bằng cho «cách chọn TOTAL» — CHỈ LÀ THIẾT KẾ, chưa chạy, chưa đăng ký

> **Phạm vi:** chỉ thị 7, bài dán thứ hai (`chi_thi_1712/BAI_TANPHATAI_1712_NGUYEN_VAN.md`).
> **Ràng buộc đang có hiệu lực:** `PRJ-EXPERIMENT-GATE-001` mục 5 + QD-085 G1 — từ 29/11/2026 mục tiêu «nâng tỉ lệ trúng» **đã đóng**. Mọi mục mới trong
> `docs/DANG_KY_THU_NGHIEM.json` phải có `owner_duyet` là mã QD (cổng K4); n cần > 120 ngày cũng phải có owner duyệt. Tài liệu này **không** đăng ký mục nào
> và không đổi số. Nó chỉ trả lời: *nếu anh muốn so các cách chọn khác nhau, phép so phải dựng thế nào để không tự lừa mình.*

## 1. Năm điều kiện công bằng (cả năm đều bắt buộc)

| # | điều kiện | vì sao | cách bảo đảm |
|---|---|---|---|
| 1 | **Cùng miền-ngày** | ngày dễ / khó khác nhau | mọi cách chọn chấm trên đúng cùng tập miền-ngày; thiếu một cách ⇒ bỏ cả miền-ngày |
| 2 | **Cùng số lựa chọn** | 5 cơ hội so với 1 số là không công bằng (H0138) | bạch thủ: đúng 1 số · lô 2: đúng 2 số · xiên 2: đúng 2 số · xiên 3: đúng 3 số · 3 càng: đúng 1 số 3 chữ số |
| 3 | **Cùng giờ cắt** | phiếu tạo sau giờ dựng TOTAL không có mặt lúc chọn (`PRJ-SELECTION-WINDOW-001`) | dùng **đúng** tập phiếu TOTAL đã dùng — dựng lại được, đã chứng minh khớp 17/12 (`dung_lai_total_1712.py`) |
| 4 | **Quy tắc chốt trước** | chọn quy tắc sau khi nhìn kết quả = rò ngược | ghi quy tắc + ngưỡng + ngày đọc vào sổ đăng ký **trước** ngày đầu; không nhìn giữa kỳ |
| 5 | **Tách sản phẩm** | gộp che mất nửa sự thật | báo riêng bạch thủ (trúng lô) · lô 2 · xiên 2 · xiên 3 · 3 càng · và tiền theo luật đang dùng; không cộng gộp thành một con số |

**Cấm dùng «model nào trúng sau xổ» làm cách chọn** — trước giờ xổ không biết. «Khoảng trống oracle» (56% miền-ngày, `TRUY_TOTAL_1712_20261217.md` §5) chỉ để
phát hiện, không phải mục tiêu: nó **bằng** mức ngẫu nhiên của ~7 số khác nhau.

## 2. Các cách chọn đem so (khai cố định trước, không thêm giữa kỳ)

| mã | cách chọn bạch thủ | ghi chú |
|---|---|---|
| R0 | **TOTAL hiện hành** (bỏ phiếu có trọng số, `main.py` generate_final_bundle) | mốc so |
| R1 | bỏ phiếu như R0 nhưng **mỗi model gốc tính một lần**: bỏ phiếu dẫn xuất (smart-ml · smart-ensemble · combo-super) | kiểm giả thuyết «nguồn trùng làm lệch» — §1 mục 4 hồ sơ truy |
| R2 | đa số **không trọng số** trên số chính của các model gốc; hoà ⇒ số có tổng trọng số R0 cao hơn | cách đơn giản nhất |
| N1 | **một model ngẫu nhiên** (hạt giống = ngày + miền, ghi trước) | nền «bốc một phiếu» |
| N2 | **một số ngẫu nhiên** 00–99 (hạt giống ghi trước) | nền tuyệt đối 1−0,99^T |

Lô 2 / xiên: số thứ hai theo đúng thứ hạng của chính cách chọn đó. 3 càng giữ nguyên cách ghép của R0 cho mọi cách (để chỉ thay một biến).

## 3. Đo tiến, không đo lùi

- Luật của kho: *«Đừng bật lại bằng backtest, chỉ bằng đo tiến»* (6 lần rữa V10655 → V10790). Vì vậy R1, R2, N1, N2 phải **tính lúc chạy thật**, ngay sau
  mỗi lần dựng TOTAL, ghi vào một bảng shadow có giờ tạo **trước** hạn §55. Không ghi đè, không xuất bản, không đụng `/du-doan`.
- Phát lại các ngày cũ chỉ dùng để **kiểm mã đúng** (ví dụ R0 dựng lại phải khớp bản lưu từng ngày), **không** dùng làm bằng chứng.

## 4. Cần bao nhiêu ngày (cổng `_v11208_cong_thu_nghiem.n_can_ngay`, alpha 0,05 hai phía, sức mạnh 0,80)

| nền | chênh muốn thấy | gộp 3 miền | MN riêng | MT riêng | MB riêng |
|---|---|---|---|---|---|
| 34,1% (chung) / 43,2 · 35,2 · 23,8% | +3 điểm % | 661 ngày | 2149 | 2011 | 1620 |
| | **+5 điểm %** | **240 ngày (~8 tháng)** | 775 | 728 | 592 |
| | +10 điểm % | 61 ngày | 194 | 184 | 152 |

Kiểm nguồn xổ 7 năm (V11212, 90 phép) và 42 model AI · 12 đời prompt (06/12) không thấy quy luật khai thác được. Vì vậy chênh +10 điểm là phi thực tế; mức
+5 cần ~8 tháng gộp ba miền — **vượt 120 ngày ⇒ cần owner duyệt**. Báo cáo phải ghi «chưa được phép kết luận» cho tới ngày đọc (RM-04). Một «điểm sáng»
chỉ được nêu khi **lặp lại ở miền khác hoặc cửa sổ khác** (`PRJ-EXPERIMENT-GATE-001` mục 4).

## 5. Muốn chạy thì cần gì

1. Anh quyết có chạy hay không — **mã QD mới** (cổng K4). Em không khuyên chạy để «nâng tỉ lệ trúng»: QD-085 đã đóng mục tiêu đó.
   Lý do duy nhất đáng cân nhắc là **kiểm cấu trúc**: phiếu dẫn xuất có làm TOTAL lệch về một khối model hay không.
2. Một mục trong `docs/DANG_KY_THU_NGHIEM.json` đủ 11 trường: giả thuyết · sản phẩm · nền · MDE · số miền/ngày · n cần · ngưỡng · ngày bắt đầu · ngày đọc …
3. Bảng shadow + mã tính R1/R2/N1/N2 sau mỗi lần dựng TOTAL: thay đổi mã chạy thật ⇒ **phiếu cài 6 mục** (`PRJ-INSTALL-CHECKLIST-001`), cài ngoài giờ cấm.
   Nếu có panel thì theo §52.
4. Ngày đọc cố định; giữa kỳ chỉ soát dữ liệu đủ / thiếu, không soát kết quả.
