# V11346 — Tối 14/12: dọn sổ theo dõi theo lời anh 18:40 — 34 mục treo còn 6 (0 quá hạn) · đóng 10 câu chờ anh theo hiện trạng · huỷ 5 mục lỗi thời · gộp 13 mục vào 4 mục mẹ · QD-101 · vá công cụ dời ảnh chụp nhận nhầm QD-100 làm giấy dời

> Phiên: 14/12/2026 18:40 → 19:00 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): sổ theo dõi + sổ quyết định = **REPORT_PROVEN**; vá công cụ dời ảnh chụp + phép kiểm = **CODE_PUSHED** (công cụ chỉ chạy trên máy dev). **Máy chủ không đổi, không đổi số, không đổi DB.**

## 1. Tóm tắt

- **Sổ theo dõi: 34 mục treo → 6, quá hạn 18 → 0.** Không còn mục nào chỉ nằm chờ một câu của anh.
- **10 mục chờ anh — chốt hiện trạng rồi đóng.** Hiện trạng của cả mười không gây hại; đổi lại mục nào thì cần mã QD mới:
  - FU-462 không dời ảnh chụp DB cũ
  - FU-541 giữ (a)
  - FU-516 giữ ba model ACTIVE, cửa khẩn cấp vẫn tắt
  - FU-540 xiên 2 giữ hạng 1 + 2
  - FU-529 Q10 như nay
  - FU-524 giữ ba lớp
  - FU-531 giữ nhãn
  - FU-537 giữ cổng rút lại như nay và chế độ cảnh báo
  - FU-542 vế (ii) giữ như nay; vế (i) cài cùng FU-539
  - FU-533 kế hoạch B hết lý do tồn tại
- **5 mục lỗi thời — huỷ:** FU-285 (QD-085 G1), FU-318 (đường dự đoán đóng băng), FU-294, FU-296, FU-324.
- **13 mục gộp vào 4 mục mẹ, mỗi mẹ là một việc:**
  - FU-539 — bộ cào 539c v3 cộng **một** lượt cài gộp FU-434, FU-488 và FU-542 (i).
  - FU-496 — **một** bộ ảnh giao diện, anh duyệt từng khung. Gộp FU-523, FU-538, FU-500, FU-154, FU-155 và FU-429.
  - FU-501 — chuẩn bị G6 ngày 01/01. Gộp FU-327 và FU-478.
  - Mục vận hành máy chủ — ba việc hạ tầng, anh hoãn theo QD-086 C13. Gộp FU-263, FU-267 và FU-387.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Sáu mục còn mở** — 5 mục trong bảng dưới + mục vận hành máy chủ ghi ở dòng ngay sau bảng (dòng đó chỉ có ở kho riêng); chi tiết ở mục 9:

  | mục | việc | hạn |
  |---|---|---|
  | FU-539 | bộ cào + lượt cài gộp | 16/12 |
  | FU-496 | bộ ảnh giao diện | 17/12 |
  | FU-493 | thử model hỏng / mất lượt (F1–F4) trên bản chép | 19/12 |
  | FU-501 | chuẩn bị G6 | 30/12 |
  | FU-183 | ghi đè V10640, chờ lần xét lại | 26/02/2027 |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

- **Lỗ hổng có thật, đã vá: công cụ dời ảnh chụp nhận nhầm QD-100 làm giấy dời.**
  - QD-100 điểm 6 chính là câu cấm dời khi chưa có mã QD duyệt phạm vi, vậy mà `--qd QD-100` vẫn lọt. QD-101 mới cũng sẽ lọt nếu không chặn.
  - Đã thêm danh sách QD cấm (`QD_CAM_DOI`).
  - Thử chặn đạt 19/19; mã cũ trượt đúng hai ca mới.
  - Phép kiểm QD-100 cũng loại hai QD này khỏi «giấy duyệt»: thử chặn 8/8, mã cũ trượt hai ca mới.
- **Sổ ghi lệch với mã (FU-429):**
  - Phần bản ghi FINAL ngày ghi đè đã cài từ **07/12 21:50** (Q11-5a, QD-099; phép kiểm QD-099 ĐẠT), nhưng khối theo dõi vẫn đứng ở 06/12.
  - Phần còn lại là hiển thị, tức khung ① của FU-523 ⇒ gộp vào FU-496.
- **QD-101** vào sổ quyết định:
  - Ghi nguyên văn lời anh 18:40 và danh sách từng mục.
  - Phép kiểm `web/backend/_v20261214_kiem_qd101.py`: 28 mục phải còn đóng, công cụ dời phải chặn QD cấm. Thử chặn 3/3.
- **Việc anh có thể làm:** xoá tay một thư mục tạm 8 KB của bộ thử FU-462 trên máy dev. Em bị cổng an toàn của Claude Code từ chối lệnh xoá và không tìm cách vòng qua.
- **Cửa sổ đo (PRJ-SELECTION-WINDOW):**
  - Bản này không đo tỉ lệ mới.
  - Số bạch thủ nhắc lại ở FU-524 (0/15) là phát lại cố định 06 → 10/12, 15 miền-ngày, không chọn cửa sổ theo kết quả.
  - Không trích cửa sổ trượt nào (14 · 30 · 90 · 180 ngày).

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~18:36:** *"báo cáo này có bao gồm các thông tin tổng kết và đề xuất không em? trên giuhubs ah em"* — em đã trả lời ngay trong lượt trước (V11345 bổ sung, commit 4672601). Bản V11345 trên GitHub có tổng kết và đề xuất; chỗ thiếu là 18 mục quá hạn chỉ được nêu tên.
- **14/12/2026 ~18:40:** *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"*
- **Em hiểu lời 18:40 như sau** (ghi trong QD-101, trường `nguyen_van_ghi_chu`):
  - thôi trình đề xuất;
  - mục lỗi thời, đã xong hoặc trùng ⇒ đóng, kèm bằng chứng;
  - việc em làm được ⇒ làm;
  - câu chờ anh ⇒ chốt hiện trạng.
- Danh sách từng mục là em lập theo lời này; anh chưa xem từng mục. Muốn mở lại mục nào, anh chỉ cần một câu.
- Không có lời owner nào khác sau 18:40.

## 3. Đào bới / phát hiện

### 3.1 Rà 34 mục — đọc khối mới nhất của từng mục bằng `_v10958_fu_reader`

| mục | trước | xử lý V11346 | căn cứ |
|---|---|---|---|
| FU-462 | chờ anh · hạn 09/12 | **đóng — không dời (D)** | cùng ổ ⇒ dời không giải phóng byte nào; dời làm gãy phép tái lập tổng kết 29/11 |
| FU-541 | chờ anh · 13/12 | **đóng — giữ (a)** | giữ không phải vì đã chứng minh có ích (QD-085 G1); căn cứ «chặn ở gốc» đã rút (RL-117) |
| FU-516 | chờ anh · 13/12 | **đóng — giữ, cửa khẩn cấp tắt** | hiểm hoạ khi bật cửa khẩn cấp đã ghi ở F05 dòng 32 |
| FU-540 | chờ anh · 13/12 | **đóng — xiên 2 như nay** | từ 15/11 không có ngày ghi đè nào (FU-543); đổi = đổi số |
| FU-529 | chờ anh · 13/12 | **đóng — như nay (QD-099 f)** | không thêm vé; ảnh 4 lựa chọn giữ làm tham chiếu |
| FU-524 | chờ anh · 16/12 | **đóng — giữ ba lớp** | phát lại: tắt nóng/lạnh đổi ≥ 1 thẻ FINAL 3/15, bạch thủ 0/15 (RL-122); không chứng minh lớp nào có lợi / hại |
| FU-531 | chờ anh · 16/12 | **đóng — giữ nhãn** | đề xuất «tính như CHỐT» đã rút (RL-119); giữ như QD-094 |
| FU-537 | chờ anh · 15/12 | **đóng — giữ cổng + cảnh báo e** | cổng không đổi (QD-100 K2 vẫn canh); soát chéo SO_RUT_LAI trước mỗi lần đẩy |
| FU-542 | chờ anh · 13/12 | **đóng — (i) gộp FU-539 · (ii) như nay** | (i) bản vá thử 7/7, hôm nay không đổi model nào được gọi; (ii) đổi luồng gọi AI chính thức ⇒ QD |
| FU-533 | chờ anh · 24/12 | **huỷ** | kế hoạch B chỉ để thông tin cho FU-541 — đã đóng giữ (a) |
| FU-285 | chặn · 15/12 | **huỷ (lỗi thời)** | so đóng băng vs học lại là thử nghiệm nâng trúng — QD-085 G1 |
| FU-318 | sẵn chưa cài · 15/12 | **huỷ (lỗi thời)** | chưa từng lên máy chủ; đường dự đoán đóng băng (QD-084) |
| FU-294 | đo xong · 16/12 | **huỷ** | bộ đọc theo dõi + bản tin đầu phiên đã bêu mục mồ côi / lệch nhãn |
| FU-296 | đo xong · 16/12 | **huỷ** | prompt đóng băng; PRJ-PROMPT-COHERENCE đã đòi dump + quét mỗi lần đổi |
| FU-324 | đo xong · 13/12 | **huỷ dự án riêng** | lối ghi mới bị chặn lúc commit; lối cũ sửa khi chạm tệp |
| FU-154 · FU-155 | đo xong · 15/12 | **gộp FU-496** | tab Phase trống — gỡ tab hay chép thư mục là một khung ảnh |
| FU-500 | chờ anh · 09/12 | **gộp FU-496** | khung ④ trang Cài đặt; nhóm khoá API giữ như nay |
| FU-523 | chờ ảnh duyệt · 13/12 | **gộp FU-496** | 4 khung phần 1 vào bộ ảnh chung, vẫn duyệt từng khung (QD-100 K3) |
| FU-538 | chờ ảnh duyệt · 13/12 | **gộp FU-496** | ảnh lịch sử /choi vào bộ ảnh chung |
| FU-429 | đo xong · 13/12 | **gộp FU-496** | phần bản ghi đã cài 07/12 (mục 3.3); còn phần hiển thị = khung ① |
| FU-263 · FU-267 · FU-387 | đo xong · 13/12 | **gộp vào mục vận hành máy chủ** | việc hạ tầng — anh hoãn (QD-086 C13) |
| FU-327 · FU-478 | 13/12 · 16/12 | **gộp FU-501** | phép kiểm cho lượt G6 01/01; soát 14/12: chưa làm |
| FU-434 · FU-488 | 13/12 | **gộp FU-539** | cùng tệp `scheduler.py` ⇒ một lượt cài (mục 3.4) |
| FU-539 · FU-496 · FU-493 · FU-501 | 13/12 → 01/01 | **giữ mở — mục mẹ, hạn mới** | việc em làm, có ngày |
| FU-183 | 26/02/2027 | **giữ, không đổi** | chờ mốc xét lại ghi đè (luật khai trước) |
| mục vận hành máy chủ | 02/03/2027 | **giữ, không đổi** | anh hoãn (QD-086 C13) |

### 3.2 Công cụ dời ảnh chụp nhận nhầm QD cấm làm giấy dời

- **Cách công cụ xét giấy duyệt:** `qd_duyet_pham_vi` coi một QD là giấy duyệt nếu đủ ba điều: có trong sổ, trạng thái `OWNER_APPROVED…`, và nội dung có nhắc «FU-462».
- **Lỗ hổng:** QD-100 đủ cả ba điều, nên `--qd QD-100` lọt, dù điểm 6 của QD-100 là câu **cấm** dời khi chưa có mã QD duyệt phạm vi. QD-101 nhắc FU-462 để đóng, nên cũng sẽ lọt nếu không chặn.
- **Đã sửa:** thêm `QD_CAM_DOI = {QD-100, QD-101}`.
- **Phép kiểm QD-100 có cùng lỗ:** nó tự thả khi gặp QD «có nhắc FU-537». Nếu không vá, nó sẽ đọc QD-101 (giữ cổng như nay) thành «cổng được đổi theo QD-101». Đã thêm danh sách loại `KHONG_PHAI_GIAY_DUYET`.
- **Thử chặn (RM-15):**

  | công cụ | mã cũ | mã mới |
  |---|---|---|
  | `thu_chan_doi_f19.py` | 17/19 — trượt T3f (QD-100), T3g (QD-101) | **19/19** |
  | `kiem_qd100.py --thu-chan` | 6/8 — trượt T6 (bỏ chặn), T7 (QD-101 nhắc FU-537) | **8/8** |

- **Chưa dời gì:** ảnh chụp ở chỗ cũ, mục lục dời chưa có.

### 3.3 Sổ ghi lệch với mã — FU-429 (DOC_SAID ≠ CODE_DID)

- **Mã đã làm:** lượt cài 07/12 21:50 (Q11-5a, QD-099) sửa `main.py`. Từ đó, ngày ghi đè thì vết bundle tả **bạch thủ thật**. Phép kiểm `_v20261207_kiem_qd099.py` chạy lại 14/12: ĐẠT.
- **Sổ ghi:** khối FU-429 mới nhất là V11287 (06/12), vẫn ghi việc này chưa làm.
- **Giữ nguyên:** 19 ngày ghi đè cũ giữ bản ghi đã lưu — không viết lại FINAL đã chốt.
- **Chưa nghiệm thu bằng ngày thật:** từ 15/11 chưa có ngày ghi đè nào.

### 3.4 Soát lại trong mã các mục gộp vào lượt cài FU-539

- **FU-434 là lỗi thật.**
  - Trong `_process_ai_model_result` (`scheduler.py`), nhánh hết giờ chỉ ghi nhật ký `TIMEOUT` rồi trả False.
  - Nhánh lỗi và nhánh không có kết quả đều gọi `_persist_official_diagnostic_empty_row`; riêng nhánh hết giờ thì không.
  - Trước khi sửa phải soát các bộ đếm coi «có dòng» là «có phiếu».
- **FU-488:** 4 chú thích cũ trong `scheduler.py` vẫn còn:
  - `:1715` và `:1756` ghi «re-predict … cho MT+MB»;
  - `:6105-6112` ghi «MN có kết quả ⇒ re-predict MT» và «combo-super 1 lần thủ công».

  Nhãn `mt_rerun_post_mn_boost` trong `main.py` không chỗ nào đọc và chỉ là metadata ⇒ giữ.
- **FU-327, FU-478:** hai script G6 chưa gọi cổng nguồn rỗng; `_v11212_tong_ket.bundle()` chưa soát `bundle_version` ⇒ đúng là chưa làm, gộp vào FU-501.

### 3.5 Soát phụ thuộc trước khi đóng

- Quét 56 script trong `kiem_code` của sổ quyết định để tìm chỗ xét trạng thái 28 mục sắp đóng.
- Chỉ `kiem_qd100.py` xét «QD duyệt nhắc FU-462 / FU-537 / FU-523 khung» — đã vá ở mục 3.2.
- `_v20261207_kiem_qd099.py` nhắc FU-429 ở dấu hiệu mã: ĐẠT, không phụ thuộc trạng thái sổ.
- Chạy khô trên **bản chép** sổ theo dõi trước khi ghi thật: còn đúng 6 mục treo · 0 quá hạn · 0 mồ côi · 28 mục mang nhãn đóng · phép kiểm QD-101 đạt.

## 4. Hướng xử lý và vì sao chọn

- **Ba luật dọn**, theo đúng lời anh «quá lỗi thời hoặc là phù hợp tương thích»:
  - Câu chờ anh mà hiện trạng không hại ⇒ **chốt hiện trạng**, đóng. Đổi lại cần mã QD mới, nên không đổi gì đang chạy.
  - Mục mà căn cứ đã mất (QD-085 G1, QD-084, đã có công cụ thay) ⇒ **huỷ**.
  - Mục cùng một việc hoặc cùng một lượt cài ⇒ **gộp** vào mục mẹ: một bộ ảnh, một lượt cài, một lượt chuẩn bị G6, một lượt hạ tầng.
- **Vì sao không đóng hết:**
  - Bốn mục mẹ là việc thật của em, có ngày.
  - FU-183 chờ mốc xét lại ghi đè 26/02/2027 theo luật khai trước.
  - Mục vận hành máy chủ là việc anh tự hoãn (QD-086 C13).
- **Vì sao không cài gì ở bản này:** dọn sổ là việc giấy tờ. Lượt cài FU-539 cần 539c v3 thử xong trên bản chép, kèm phiếu cài 6 mục — mục 9.

## 5. Đã làm gì

- `docs/phien_20261206/chi_thi_1412/ghi_tai_lieu_v11346.py` (chạy khô trên bản chép trước, rồi `--ghi`):
  - 28 khối đóng và 5 khối mục mẹ prepend vào `docs/FOLLOW_UP_TRACKER.md`;
  - QD-101 vào `docs/OWNER_DECISION_LEDGER.json`; mô tả phép kiểm QD-100 sửa «6/6» thành «8/8»;
  - bốn mặt version;
  - dòng kết quả trong sổ tương tác.
- `docs/phien_20261206/fu462/doi_anh_chup_f19.py`: thêm `QD_CAM_DOI`. Kèm theo `thu_chan_doi_f19.py` có thêm ca T3f và T3g.
- `docs/phien_20261206/chi_thi_0812/kiem_qd100.py`: thêm `KHONG_PHAI_GIAY_DUYET`; K1 soát thêm việc công cụ dời có chặn QD cấm; thêm ca thử T6 và T7.
- `web/backend/_v20261214_kiem_qd101.py` (mới): K1 và K2, kèm `--thu-chan`.

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| chạy khô `ghi_tai_lieu_v11346.py` trên bản chép | 33 khối · còn 6 mục treo · 0 quá hạn · 28 mục nhãn đóng · 0 mồ côi |
| `thu_chan_doi_f19.py` | mã cũ 17/19 (trượt T3f · T3g) → **19/19** |
| `kiem_qd100.py --thu-chan` · `kiem_qd100.py` | mã cũ 6/8 (trượt T6 · T7) → **8/8** · `KIEM_QD100=DAT` |
| `_v20261214_kiem_qd101.py` trước ghi · sau ghi · `--thu-chan` | trước ghi `TRUOT ['K1']` (0/28 — đúng trạng thái trước) · sau ghi **`KIEM_QD101=DAT`** (28/28 · K2 ✓) · thử chặn **3/3** |
| `_v10920_decision_ledger` | **0 TRÔI** · QD-101 🟢 khớp 1/1 · QD-100 🟢 · 23 đã thay thế · 1 chưa kết luận (DB cục bộ cũ, RM-01 — như trước bản này) |
| `_v11085` rút lại · `_v11088` cửa sổ chọn | REPORT · CONTEXT V11346: **SACH** · **SACH** (không chặn chỗ nào, không sửa cổng) |
| `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` | **ĐẠT** (governance_seq 658) · không mục nào biến mất |
| công cụ đẩy công khai | ghi ở thông điệp commit kho riêng |
| report gate ① toàn dải + ② `V11346` | chạy SAU khi đẩy công khai — ghi ở thông điệp commit kho riêng |

Phiếu cài: **không áp dụng** — không cài gì lên máy chủ. Băm 4 bảng khoá: không áp dụng (không ghi DB).

## 7. Vướng vấp

- **Không xoá được thư mục tạm của FU-462.** Lệnh xoá thư mục tạm 8 KB của bộ thử FU-462 (trên máy dev) bị cổng an toàn của Claude Code từ chối. Em không vòng qua cổng; anh xoá tay nếu muốn.
- **Phép kiểm cũ hiểu ngược QD mới.** Kế hoạch ban đầu chỉ đóng mục trong sổ. Soát trước khi ghi mới thấy: một QD mới nhắc FU-462 / FU-537 sẽ bị hai phép kiểm cũ hiểu thành **giấy duyệt** — và QD-100 vốn đã lọt từ 08/12. Vá trước, ghi sau.
- **Sổ đứng sau mã ở FU-429.** Khối theo dõi đứng ở 06/12 dù phần bản ghi đã cài 07/12. Lỗi cũ: lượt cài Q11-5 không cập nhật khối FU-429.

## 8. Gỡ về

- Máy chủ không đổi ⇒ không có gì để gỡ trên máy chủ.
- **Sổ theo dõi** chỉ prepend. Gỡ = thêm khối mở lại mục cần mở, không xoá khối; sửa danh sách trong `_v20261214_kiem_qd101.py` cùng lúc.
- **QD-101:** xoá mục, hoặc ghi QD mới thay thế.
- **`QD_CAM_DOI`:** giữ — nó chặt hơn, không hại.
- **Tài liệu:** `git revert` commit V11346 ở hai kho.

## 9. Theo dõi tiếp

**Sáu mục còn mở:**

| mục | việc | ai làm · chờ gì | hạn |
|---|---|---|---|
| FU-539 | bộ cào 539c v3 (7 ca chưa bắt) rồi 539a (5 ô cũ có công bố gốc) · 539b; **một** lượt cài gộp FU-434 · FU-488 chữ · FU-542 (i) · chữ `prediction_guard` | em viết + thử trên bản chép, rồi cài kèm phiếu 6 mục ngoài giờ cấm (sau 18:45, sau lượt đánh giá model) | 16/12 |
| FU-496 | một bộ ảnh giao diện: /app · /accuracy · /user-view + FU-523 4 khung (+ phần 2) · FU-538 · FU-500 khung ④ · tab Phase · hiển thị ngày ghi đè | em dựng ảnh ⇒ **anh duyệt từng khung**; cài khung FU-523 cần mã QD nhắc đúng khung | 17/12 |
| FU-493 | thử model hỏng / mất lượt F1–F4 trên bản chép (F05, QD-100 điểm 7) | em làm, trước lượt học lại Chủ Nhật 20/12 | 19/12 |
| FU-501 | G6 01/01: tách trước/sau 02/12 · dòng cổng lợi thế · cổng nguồn rỗng (FU-327) · `bundle_version` (FU-478) | em làm | 30/12 |
| FU-183 | lớp ghi đè V10640 MN — luật khai trước, xét lại 26/02/2027 | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng (gộp FU-263 · FU-267 · FU-387) | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** chỉ FU-496 khi ảnh xong. Ngoài ra, thư mục tạm 8 KB nếu anh muốn xoá.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~18:36 *"báo cáo này có bao gồm các thông tin tổng kết và đề xuất không em? trên giuhubs ah em"* · ~18:40 *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"* | `docs/SO_TUONG_TAC_OWNER.md` · QD-101 |
| `CODE_DID` | công cụ dời nhận `--qd QD-100` (trước vá) · nhánh hết giờ không ghi dòng chẩn đoán · vết ngày ghi đè đã cài 07/12 · 4 chú thích cũ còn trong `scheduler.py` | `thu_chan_doi_f19_out.txt` · `scheduler.py` `_process_ai_model_result` · `_v20261207_kiem_qd099.py` ĐẠT |
| `DOC_SAID` | khối FU-429 (06/12) ghi phần bản ghi chưa làm · QD-100 `kiem_code` ghi thử chặn 6/6 | `docs/FOLLOW_UP_TRACKER.md` · `docs/OWNER_DECISION_LEDGER.json` |
| lệch | `DOC_SAID` ≠ `CODE_DID` ở FU-429 (đã ghi lại) · `OWNER_SAID` (QD-100 điểm 6 cấm dời) ≠ `CODE_DID` (công cụ coi QD-100 là giấy dời) — đã vá | mục 3.2 · 3.3 |

Code đi trước tài liệu: không — công cụ dời và phép kiểm vá cùng commit với sổ.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11346 — sổ theo dõi còn 6 mục (FU-539 · FU-496 · FU-493 · FU-501 · FU-183 + mục vận hành máy chủ ghi ở kho riêng), 0 quá hạn; bỏ khỏi danh sách theo dõi 28 mục đã đóng theo QD-101 (10 chốt hiện trạng · 5 huỷ · 13 gộp); (2) ghi QD-101: mọi mục «giữ hiện trạng» muốn đổi phải có mã QD mới, QD-101 không phải giấy duyệt dời / đổi cổng; (3) theo dõi FU-539 (lượt cài gộp, hạn 16/12) và FU-496 (bộ ảnh duyệt từng khung, hạn 17/12).
