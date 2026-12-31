# V11400 — Kiểm toán 6 điểm Shadow/FINAL, Luật theo dõi 7 ngày, Khôi phục lịch Shadow 7 mốc và Hồ sơ màn hình chỉ xem S-DASH (bản công khai đã lọc)

> **Đính chính thuật ngữ (`PRJ-RETRACTION-001` · `27/12/2026`):**
> - **Chỗ gốc:** `REPORT_V11400.md`, commit `dc718bb`, ngày `27/12/2026`, mục `9.1` (dòng `F-539b` và `F-539c`).
> - **Nguyên văn câu mơ hồ cũ:** `F-539b` ghi `"chứng từ công ty"`; `F-539c` ghi `"Chứng từ gốc"` / `"chứng từ gốc"`.
> - **Nội dung đúng:** cụm chính xác là **`"bản công bố kết quả chính thức của đơn vị xổ số phát hành"`** (trang công bố chính thức, bản PDF hoặc ảnh bảng kết quả do đơn vị xổ số phát hành công bố) — **không** phải hóa đơn, hồ sơ kế toán hay giấy tờ nội bộ của doanh nghiệp Owner. Agent Code tự tra nguồn công khai trước và ghi đủ **`ngày, đài, giải, giá trị WebApp đã lưu, giá trị công bố, link nguồn`**; chưa tìm được nguồn thì ghi **`CHƯA_XÁC_MINH`**. Owner chỉ duyệt phương án hiệu chỉnh từng ô khi đã có bằng chứng; **không yêu cầu Owner gửi giấy tờ doanh nghiệp** và **không sửa DB khi chưa có quyết định riêng**.
> - **Quyết định đã dựa trên câu mơ hồ cũ:** `không có` (chưa có ô DB nào bị sửa hay quyết định nào căn cứ vào cụm từ cũ).

> **Phạm vi bản này:** Bản báo cáo **đã lọc sạch thông tin bảo mật và hạ tầng** cho mốc phiên **`2026-12-28 19:05 VN`** (gồm bản gốc `21:15`, đính chính `PRJ-RETRACTION-001` tại `af90fc5`, phụ lục `S-DASH v1.2 / S-HIST / S-EVAL1` tại mục `10`, phụ lục sáng `28/12` tại mục `11`, và **phụ lục kiểm toán giữa kỳ `45` ô tại mục `12`**). Chỉ công bố tài liệu trên kho Reports; **không** đẩy kho mã nguồn, **không** đăng bù `12` bản cũ (`V11386–V11388`, `V11390`, `V11392–V11399`), **không** sửa bản `V10925` (`FU-550`), **không** nêu số dự đoán chưa xổ.

## 1. Tóm tắt

- **Mục đích phiên:** tổng hợp kiểm toán 6 điểm đối chiếu `SHADOW_V2 v2.2` và `FINAL` sau 2 ngày chạy thật (`26–27/12`), luật hóa **quy định theo dõi đủ 7 ngày trước khi đóng hẳn** vào `PRJ-NO-DROP-001` và cổng máy, xác minh/khôi phục lịch Shadow `7` mốc, hoàn tất bản xem trước + diff + kiểm thử bản sao cho màn hình chỉ xem `S-DASH`, và công bố bản báo cáo đã lọc này để TanPhatAI đối chiếu trực tiếp.
- **Kết luận chính tại mốc `27/12/2026 21:15 VN`:**
  - **Shadow `SHADOW_V2 v2.2` (Đợt 1, 15 ngày):** đã hoàn tất **`2/15` ngày (`6/6` ô `SCORED_OK`)**, đối chiếu `30/30` tệp bằng chứng khớp `100%` SHA-256 giữa máy chạy Shadow và bản lưu ngoài. Mẫu ghép cặp đủ chứng cứ cutoff: **Bạch thủ `SHADOW_BASE 2/5 (40,0%)` vs `FINAL 0/5 (0,0%)`** (cứu `2`, mất `0`, `p=0.5`), **Song thủ `3/4 (75,0%)` vs `3/4 (75,0%)`** (`p=1.0`) → **`CHUA_DU_BANG_CHUNG` (`RM-04`)**. Không đủ cơ sở nói Shadow dự đoán tốt hơn; giữ nguyên `7` tệp lõi suốt Đợt 1.
  - **Kỳ học lại `FINAL` Chủ Nhật `27/12`:** chạy xong `02:00–02:03 VN`, **`rc=0`**, `12/12` model học xong, điểm quay lui trước học `28/28` SHA-256 khớp, lượt sáng nạp chạy thật `21/21` dòng ML + `3/3` AI MN, mốc `06:30` xác nhận `FRESH_SKIP`. Lưu ý: `6/6` `[LSTM-PREDICT]` rơi fallback độ tin cậy (`VERY_LOW`), tách rõ không phải lỗi nạp model/scaler. **`FU-493-CORE` gốc vẫn mở** (`NO-GO` cài khi chưa qua kiểm Linux lab).
  - **`F-539a` (chặn ghi sai kết quả xổ mới):** đạt `13/13` khẳng định trên bản sao (`0` DDL trên bảng kết quả gốc, chỉ thêm bảng cách ly độc lập), dry-run `5/5` tệp đạt `py_compile`; **đã đặt lịch triển khai đêm `27/12 22:48–23:27 VN` theo `QD-109`, chưa có bằng chứng đã cài** (`D0=28/12` chỉ là **dự kiến**).
  - **Lịch Shadow (`S-DEV`):** xác minh `0` lịch trùng trên các bộ lập lịch đã kiểm; đã khôi phục **`4` nhóm timer, đủ `7` mốc (`15:34/15:50 · 16:47 · 17:03/17:47 · 18:03/18:50`)** + **`1` mốc kiểm lại `28/12 14:30 VN`**. **Nguyên nhân `4` timer cũ biến mất: `CHƯA_XÁC_MINH`.**
  - **Màn hình chỉ xem `S-DASH` (bản sao):** xong thiết kế **1 menu `Shadow`**, **2 tab mở thẳng** (`/admin/shadow` — Shadow trực quan, `/admin/shadow/compare` — So sánh Shadow ↔ FINAL) dùng chung phiên admin trên ứng dụng chính; qua **`21/21` ca kiểm thử bản sao**, cảnh báo thiếu lượt theo lịch hôm nay (`< 26` giờ) và diễn tập cập nhật gói **`6 → 7` ô bằng dữ liệu giả lập**. Đã duyệt có điều kiện cho một **đêm riêng từ `29/12` trở đi** (không trùng `F-539a` hay đêm Bến Tre `28/12`); **hiện chưa cài**.
  - **Luật theo dõi 7 ngày (`PRJ-NO-DROP-001` Khoản 6):** đã đưa vào đủ `6` mặt quy tắc và cổng máy `kiem_chong_roi_viec.py` (`8/8` ca chặn rơi mục & chặn đóng non). Đã áp hồi tố **`F-KEY`** và **`S-KEY`** sang **`NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY`** (`D0=26/12 ĐẠT · D+1=27/12 ĐẠT · D+3=29/12 CHỜ · D+7=02/01/2027 CHỜ`). Hiện **`23/23` mã, `0` rơi dòng, `0` đóng hẳn**.
  - **Đối soát vận hành phụ trợ `lottery-scope15` ngày `27/12`:** đạt cả hai mốc **`19:35:07`** và **`21:15:07`** (`{'FINAL_ONLY': 21, 'PAIRED': 21} missing 0`); còn chờ mốc **`22:35`**.
  - **Sổ quyết định `_v10920_decision_ledger.py`:** đã chạy trọn (`4m37s`, `exit 0`, `2026-12-27 20:15:05 VN`): **`0` quyết định trôi trong phạm vi kiểm được**, `23` đã bị thay, **`1` phép `KHÔNG KẾT LUẬN ĐƯỢC`** (`QD-056`, do DB cục bộ cũ `97.2` giờ theo `RM-01`).

## 2. Owner yêu cầu gì (nguyên văn)

Các chỉ thị quản trị và kỹ thuật đã được Owner chốt trong phiên `27/12/2026` (trích phần an toàn công khai):

- `19:37:18`: *«Chốt F-539a đêm 27/12, 22:48–23:27 theo QD-109, chỉ cài khi cổng production và đường lui đạt; trượt cổng thì dời 29/12, giữ riêng Bến Tre đêm 28/12.»*
- `19:59:14`: Yêu cầu dựng bản xem trước màn hình Shadow chỉ xem trên ứng dụng chính (`3` bảng riêng tách bạch), bổ sung luật bắt buộc **theo dõi đủ 7 ngày trước khi đóng hẳn** vào `PRJ-NO-DROP-001` và cổng máy (áp hồi tố `F-KEY`/`S-KEY`, báo cáo 2 phần, thêm mã `S-DASH`), chạy có log `_v10920_decision_ledger.py`.
- `20:41:35`: *«Duyệt xác minh và khôi phục đúng phần lịch Shadow bị thiếu, sau khi loại lịch trùng. Kiểm lại trước 14:30 ngày 28/12; đủ bảy mốc, không bỏ 15:50.»* · *«Duyệt có điều kiện S-DASH ở một đêm riêng từ 29/12, không trùng F-539a hoặc Bến Tre. Chỉ bàn giao link thật khi đã kiểm quyền, xác nhận gói ngày mới tự cập nhật sau xổ và có đường lui.»* · Chốt kiến trúc `1` menu `Shadow`, `2` tab: «Trực quan» (`/admin/shadow`) và «So sánh FINAL» (`/admin/shadow/compare`), dùng chung phiên admin.
- `21:15:17`: Yêu cầu xuất bản báo cáo đã lọc cho phiên hiện tại lên kho Reports công khai để đối chiếu trực tiếp, không push kho mã, không đăng bù `12` bản cũ hay sửa `FU-550`; lấy bằng chứng thật của `F-539a`, `scope15` `21:15/22:35` và lịch Shadow, giữ nguyên mọi ngoại lệ trong `7.A`.

## 3. Đào bới / phát hiện

### 3.1. Đối chiếu nguồn 3 lớp (§62 / A60)

| Lớp | Nội dung đã xác minh tại mốc `27/12/2026 21:15 VN` |
|---|---|
| **`OWNER_SAID`** | Chốt cài có điều kiện `F-539a` đêm `27/12` (`QD-109`), giữ riêng Bến Tre đêm `28/12` (`QD-108`), duyệt luật theo dõi 7 ngày trước khi đóng hẳn, duyệt khôi phục lịch Shadow `7` mốc + kiểm `28/12 14:30`, duyệt có điều kiện `S-DASH` đêm riêng `>= 29/12`, duyệt công bố riêng báo cáo phiên hiện tại đã lọc lên kho Reports. |
| **`CODE_DID`** | Commit nội bộ trên kho mã riêng tới `e9acf3a` (`0` push kho mã, `0` sửa nhánh phục vụ trực tiếp trên máy chủ): nâng cấp quy tắc `6` mặt + cổng máy `kiem_chong_roi_viec.py` (`8/8`), chạy `_v10920` (`4m37s`, `0 TRÔI`), dựng bộ `S-DASH` bản sao (`21/21` ca kiểm thử + dry-run `6 → 7` ô bằng dữ liệu giả lập), khôi phục `4` nhóm timer Shadow (`7` mốc) + lịch kiểm `28/12 14:30`. |
| **`DOC_SAID`** | Sổ gốc duy nhất Mục `7.A` giữ đủ **`23/23` mã**, `0` rơi dòng, `0` đóng hẳn. `FOLLOW_UP_TRACKER.md` chỉ tham chiếu về `7.A`. Bản công khai này chỉ ghi nhận các sự kiện đã có bằng chứng tại `21:15 VN` và giữ nguyên mọi mục chưa xác minh. |

### 3.2. Kết quả kiểm toán 6 điểm và phát hiện quan trọng

1. **Bằng chứng live Shadow (`30/30` tệp):** toàn bộ `6` lượt `26–27/12` × `5` loại tệp khớp `100%` SHA-256 giữa máy Shadow và bản lưu ngoài. Tính lại độc lập Ngày `2` (`MN 45`, `MT 48`, `MB 25` đuôi, `3/3` `FINAL`, `21/21` ô nhánh) khớp `100%`. Con số `18` trong báo cáo trước chỉ đếm `3` loại tệp (`receipt/attest/score`).
2. **Đóng băng trước xổ (`L6`) & chứng cứ đối chứng:** cả `3` snapshot trước xổ `27/12` đều thỏa `verified_at=None`, `updated_at <= cutoff`, `7/7` `cutoff_checks=True`. Tuy nhiên lock MN `27/12` chỉ phủ Bạch thủ nên Song thủ MN `27/12` vẫn bị loại khỏi mẫu ghép cặp (`ST n=4/6`). Lỗi gốc `L1–L6` / `F-TOTAL` vẫn giữ riêng, không đóng theo audit snapshot.
3. **Khớp mã nguồn sản xuất:** `10/10` tệp đối chiếu `F-539a` (và `13/13` tệp liên quan `S-DASH`) khớp `100%` băm LF giữa kho nội bộ và bản đang phục vụ; chênh băm thô trước đó chỉ do LF/CRLF. Tuy nhiên **phải kiểm lại băm ngay trước đêm cài `S-DASH`**, vì `F-539a` và Bến Tre có thể đã thay đổi tệp.
4. **Hạn chế của Shadow Đợt 1 (bắt buộc ghi kèm bảng kết quả):**
   - Tách nhãn tuần model `FINAL` giữa `26/12` (`FINAL_MODEL_WEEK_20261220`) và `27/12` (`FINAL_MODEL_WEEK_20261227`).
   - Tỷ lệ thiếu số phụ `0/49` trên Shadow vs `4/18` (`22,2%`) trên `FINAL` thuộc hai luồng khác cấu hình, chưa cô lập riêng tác động prompt.
   - `9` model AI hội tụ **`46/49` (`93,9%`)** số chính, **`TOTAL_SHADOW_WITH_CS` trùng `SHADOW_BASE` `6/6`**, **`Opus P0` và `P1` trùng số chính `6/6`** (`BT 2/6, ST 6/6`), `deepseek-v4-pro` trễ hạn **`5/6` (`83,3%`)**.
5. **Bằng chứng `lottery-scope15` ngày `27/12`:** đã đạt **`19:35:07`** và **`21:15:07`** (`scores 2026-12-27 {'FINAL_ONLY': 21, 'PAIRED': 21} missing 0`); còn chờ mốc **`22:35`**.
6. **Chẩn đoán `_v10920_decision_ledger.py`:** kết nối và probe chỉ đọc mất ~`10.5s`; thời gian chạy lâu do `2` lệnh cục bộ vượt `30s` (`_v11050_kiem_drift.py` và `_v11050_kiem_cong.py → _v11020_cong_doan_ten.py`). Khi chạy trọn (`4m37s`, `exit 0`), **`0` quyết định trôi trong phạm vi kiểm được**; duy nhất `QD-056` ở trạng thái **`KHÔNG KẾT LUẬN ĐƯỢC`** vì DB cục bộ cũ `97.2` giờ (`RM-01`).

## 4. Hướng xử lý và vì sao chọn

- **Tách từng bản cài theo đêm riêng, không gộp:**
  - Đêm `27/12` (`22:48–23:27`): riêng **`F-539a`** theo `QD-109`; trượt cổng thì quay lui/dời `29/12`.
  - Đêm `28/12`: giữ riêng **`F-BT`** (loại Bến Tre MN Thứ Ba xuyên `7` tầng, giữ nguyên dữ liệu xổ thô), kiểm tác động lượt MN Thứ Ba `29/12`.
  - Đêm trống kế tiếp **`>= 29/12`**: riêng **`S-DASH`** (`29/12` nếu `F-539a` xong đêm `27/12`, `30/12` nếu `F-539a` dời `29/12`).
- **Tách `3` bản `F-PROMPT` (`A` hợp đồng prompt · `B` parser · `C` khử cộng đúp đầu vào `TOTAL`):** do lỗi thiếu số phụ tái diễn `4/18` (`3/9` ngày `27/12`), tách riêng giúp xác định đúng nguyên nhân và quay lui từng bản.
- **Giữ thứ tự `ML-T3` trước `ML-T1`; `ML-T2`/`ML-T4` và `FU-493-CORE` tiếp tục kiểm tương thích/Linux lab.**
- **Giữ luật 7 ngày (`D0 · D+1 · D+3 · D+7` + lượt vận hành thật):** tránh đóng non sau một lần kiểm đơn lẻ.

## 5. Đã làm gì

- **Quản trị & quy tắc:** nâng `V11400` đồng bộ 4 mặt (`§63`), cập nhật `PRJ-NO-DROP-001` Khoản 6 trên `6` mặt quy tắc + `.agents/rules/00_bat_dau_antigravity.md`, nâng cấp cổng máy `kiem_chong_roi_viec.py` (thêm chặn đóng non `PRJ_PREMATURE_CLOSE_VIOLATION` & `LEGACY_CLOSE_WITHOUT_7D_WATCH`).
- **Khôi phục lịch Shadow (`S-DEV`):** kiểm `0` trùng lặp trên các bộ lập lịch đã kiểm; khôi phục `4` nhóm timer hằng ngày đủ **`7` mốc (gồm `15:50`)** + **`1` lịch kiểm `28/12 14:30`**.
- **Hoàn thiện gói `S-DASH` bản sao (`0` sửa trực tiếp ứng dụng):** bản xem trước 2 tab (`#visual` / `#compare`), diff bản sao sạch có đủ `2` route (`/admin/shadow`, `/admin/shadow/compare`) + cảnh báo thiếu lượt theo lịch hôm nay (`MN 16:55`, `MT 17:55`, `MB 18:58`, không chờ `26` giờ) + lọc phòng thủ bậc 2 cả Bảng 1/2/3, công cụ đẩy gói một chiều kèm `--dry-run`, phiếu cài `6` mục `v1.1`.
- **Đối chiếu & công bố:** xuất phiếu kỳ vọng đối chiếu `FU-496` (dựa trên dữ liệu đã xổ ngày `27/12`) + hướng dẫn kiểm `FU-545`, đăng riêng báo cáo đã lọc **`V11400`** này lên kho Reports công khai và sinh lại chỉ mục.

## 6. Cổng kiểm

| Cổng / Kiểm thử | Kết quả |
|---|---|
| `_v11062_nang_version.py --kiem` | `ĐẠT` (`V11400`, `governance_seq=712`) |
| `_v11044_cong_so_hieu.py` | `KHOP` |
| `_v10925_rule_sync_check.py --check` | `ĐẠT` (`6` mặt đồng bộ) |
| `_v11027_so_muc_quan_tri.py` | `ĐẠT` (không mất mục) |
| `kiem_nap_quy_tac.py` | `ĐẠT` |
| `kiem_chong_roi_viec.py --kiem` / `--thu-chan` | `23/23` `rc=0` / `THU_CHAN_PRJ_NO_DROP=DAT` (`8/8` ca) |
| `_v11208_cong_thu_nghiem.py` | `SACH` |
| `_v10920_decision_ledger.py` | `exit 0` (`4m37s`), `0` TRÔI (phạm vi kiểm được), `23` bị thay, `1` `QD-056` `KHÔNG KẾT LUẬN ĐƯỢC` (`RM-01`) |
| `S-DASH` `RM-15` (trên bản sao cách ly) | **`21/21 ALL_TESTS_PASS`**, `git apply --check rc=0` (bản sạch & xếp chồng), `node --check 2/2`, `4/4` đường tĩnh `404` |
| `S-DASH` diễn tập cập nhật gói ngày mới | `DRY_RUN_PASS` (**`6 → 7` ô bằng dữ liệu giả lập**, `is_stale: true → false`, chưa ghi sản xuất) |
| Commit nội bộ kho mã | `ad508b6`, `e9acf3a` qua `15/15` cổng pre-commit (`0` push kho mã) |

## 7. Vướng vấp

- **Nguyên nhân `4` timer Shadow cũ biến mất:** chưa xác minh được (`CHƯA_XÁC_MINH`); không kết luận do khởi động lại ngữ cảnh. Máy dev vẫn là điểm phụ thuộc của `S-DEV`.
- **Dữ liệu cục bộ cũ `97.2` giờ:** khiến `QD-056` trong `_v10920` trả `KHÔNG KẾT LUẬN ĐƯỢC` (`RM-01`); chưa tự đồng bộ giữa phiên.
- **Bản xem trước `S-DASH` vs nghiệm thu thật:** ô thứ `7` trong dry-run là dữ liệu giả lập và `404` đường tĩnh là kiểm trước cài — **chưa thay thế** nghiệm thu quyền & gói thật sau cài từ thiết bị khác.
- **Lệch lịch sử ngoài phạm vi `F-539a`:** `F-539a` chỉ chặn ghi sai mới và không tự sửa các giá trị lịch sử đã nêu trong `V11389`/`V11391` (`F-539b/c` vẫn mở riêng).
- **Kho báo cáo công khai:** trước khi đăng `V11400`, toàn dải có `13/474` bản thiếu báo cáo công khai; sau khi đăng riêng `V11400`, còn **`12` bản cũ** (`V11386–V11388`, `V11390`, `V11392–V11399`) và `FU-550` (`V10925`) chờ quyền riêng.

## 8. Gỡ về

- **`F-539a` / `F-BT` / `S-DASH`:** mỗi bản đều có bản sao lưu trước cài + mã băm kiểm chứng + quy trình quay lui `< 60` giây (tránh phút `:04–:06`); không phục hồi đè dữ liệu mới hợp lệ chưa bảo toàn.
- **Báo cáo công khai `V11400`:** chỉ là tài liệu trên kho Reports; nếu cần rút lại hoặc đính chính thì thực hiện theo `PRJ-RETRACTION-001` hoặc `git revert` riêng trên kho Reports, không ảnh hưởng mã nguồn hay dữ liệu sản xuất.

## 9. Theo dõi tiếp

### 9.1. Bảng lũy kế `25/25` mã (đã lọc hạ tầng — `0` rơi dòng, `0` đóng hẳn)

| Mã | Trạng thái | Mốc 7 ngày / Cổng đóng | Người làm · Nguồn cần lấy · Mốc kiểm |
|---|---|---|---|
| `F-KEY` | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | `D0=26/12 ĐẠT · D+1=27/12 ĐẠT · D+3=29/12 CHỜ · D+7=02/01/2027 CHỜ` | Agent Code · log lượt gọi AI thật · `29/12`, `02/01` |
| `F-493` | Kỳ `27/12` `ĐẠT` · gốc `ĐÃ_SỬA_BẢN_SAO` | `FU-493-CORE` qua Linux lab & cài riêng | Agent Code · môi trường Linux lab · sau `28/12` |
| `F-539a` | **`ĐÃ_TRIỂN_KHAI`** (`27/12 22:50:52`, `RM-16` đạt) | Chờ kỳ xổ thật `28/12` xác nhận `D0` (`19:10`) → `D+1=29/12 · D+3=31/12 · D+7=04/01/2027` | Agent Code · log ghi kết quả `28/12` & bảng cách ly · `28/12 19:10` |
| `F-539b` | `ĐÃ_PHÁT_HIỆN` | QD riêng từng ô + nhật ký trước/sau (chỉ duyệt khi đã có bằng chứng; không sửa DB nếu chưa có QD riêng) | Agent Code (tự tra) + Owner (duyệt từng ô) · bản công bố kết quả chính thức của đơn vị xổ số phát hành (ngày, đài, giải, WebApp vs công bố, link nguồn; thiếu ghi `CHƯA_XÁC_MINH`; không yêu cầu Owner gửi giấy tờ doanh nghiệp) · sau `04/01/2027` |
| `F-539c` | `ĐÃ_PHÁT_HIỆN` | Bản công bố kết quả chính thức của đơn vị xổ số phát hành cho `id=31`, `KG 18/10`, `ĐN 02/09` (thiếu ghi `CHƯA_XÁC_MINH`) + `E2` Tết MB | Agent Code (tự tra) + Owner (duyệt từng ô) · bản công bố kết quả chính thức của đơn vị xổ số phát hành (ngày, đài, giải, WebApp vs công bố, link nguồn; thiếu ghi `CHƯA_XÁC_MINH`; không yêu cầu Owner gửi giấy tờ doanh nghiệp) · sau `04/01/2027` |
| `F-BT` | `ĐÃ_SỬA_BẢN_SAO` (`6/6` tầng), **đã qua tiền kiểm sau `F-539a`** | Đêm riêng `28/12 22:48–23:27` (`QD-108`) → MN Thứ Ba `29/12` + `7` ngày | Agent Code · log cài & `RM-16` · `28/12 22:48` |
| `F-PROMPT` | `ĐÃ_SỬA_BẢN_SAO` (tách A/B/C), **chưa cài** | Tái diễn `4/18`; duyệt riêng từng bản + lượt AI thật | Owner + Agent Code · phiếu A/B/C · sau `28/12` |
| `F-ML` | `ĐÃ_SỬA_BẢN_SAO` (`T3`/`T1` có phiếu) | Duyệt riêng `T3` trước `T1` sau; `T2`/`T4` kiểm tương thích | Owner + Agent Code · phiếu `T3/T1` · sau `28/12` |
| `F-TOTAL` | `ĐÃ_PHÁT_HIỆN` + bộ đo cô lập | Đối chứng tiến cứu đủ mẫu | Agent Code · mẫu `15` ngày · cuối đợt |
| `F-545` | `ĐÃ_TRIỂN_KHAI` (chờ nghiệm thu phiên thật) | Chuỗi hết phiên → đăng nhập lại → về đúng trang | Owner + Agent Code · hướng dẫn `60s` · `28/12` |
| `F-546/547` | `FU-546`: `ĐÃ_SỬA_BẢN_SAO` · `FU-547`: `ĐÃ_PHÁT_HIỆN` | Duyệt cài đêm riêng `FU-546` | Owner · phiếu riêng `FU-546` · sau `28/12` |
| `F-496` | `ĐÃ_TRIỂN_KHAI` (`DEPLOYED_PENDING_LIVE_VERIFY`) | Mở `7` trang thật đối chiếu `5` điểm + `804 px` | Owner + Agent Code · phiếu kỳ vọng `27/12` · `28/12` |
| `F-GON` | `ĐÃ_PHÁT_HIỆN` (`RM-20`, `0` xóa) | Lô nhỏ có backup + replay `3` miền | Agent Code + Owner · danh sách `RM-20` · sau `08/01/2027` |
| `F-QT` | `V11400` đã đăng (`dc718bb` → `af90fc5` → `9bac1ba` → phụ lục `28/12`) | `12` bản cũ + `FU-550` + push kho mã (`57d1ff1` local) + `QD-104` + `QD-056` + `H0018/H0020/H0021` + `modelVersion` | Owner/Agent Code · chi tiết mục `9.2` · `28–29/12` |
| `S-HT` | `ĐÃ_TRIỂN_KHAI` (`7/7` lõi, hạn máy `15/01`) | Xuất gói bằng chứng ngoài máy `<= 12/01/2027` | Agent Code · manifest bằng chứng · `<= 12/01/2027` |
| `S-KEY` | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | `D0=26/12 ĐẠT · D+1=27/12 ĐẠT · D+3=29/12 CHỜ · D+7=02/01/2027 CHỜ` | Agent Code · lượt gọi thật `core 4/4` · `29/12`, `02/01` |
| `S-PROMPT` | Đang đo live (`2/15`, `P0=P1` BT `6/6`) | Đọc cuối đợt `09/01/2027` | Agent Code · dữ liệu `15` ngày · `09/01/2027` |
| `S-ML` | `ĐÃ_TRIỂN_KHAI` (Ridge + CS, cố định lõi) | Giữ nguyên suốt `15` ngày | Agent Code · `7` tệp lõi · `09/01/2027` |
| `S-LIVE` | Đang chạy live (`2/15` ngày, `6/6` `SCORED_OK`) · `scope15 27/12` `3/3` ĐẠT | Đủ `15` ngày (`<= 09/01/2027`), kèm `scope15` tách riêng | Agent Code · log & biên nhận hằng ngày · `28/12 14:30 / 15:34` |
| `S-DEV` | `ĐÃ_PHÁT_HIỆN` (đã khôi phục `7` mốc) | Nguyên nhân mất timer cũ `CHƯA_XÁC_MINH`; nghiệm thu bằng lượt thật | Owner + Agent Code · log kiểm `14:30` & `7` mốc · `28/12` |
| `S-TOTALVAR` | Ngoài lõi `v2.2` (bộ đo cô lập sẵn) | Đo tách riêng cuối đợt `15` ngày | Agent Code · bảng kết quả `15` ngày · `09/01/2027` |
| `S-DASH` | `ĐÃ_SỬA_BẢN_SAO` (`v1.2`, `25/25`) · khung ưu tiên dự kiến `29/12 22:48–23:27` | Sau `F-BT` đêm `28/12` (dời `30/12` nếu `F-BT` dời/trượt) → bàn giao truy cập & `D0` thật + `D+1/3/7` | Agent Code · kiểm SHA sau `F-BT`, điện thoại, gói thật · `29/12` (hoặc `30/12`) |
| `S-HIST` | `ĐÃ_SỬA_BẢN_SAO / DIỄN_TẬP_2_NGÀY_ĐẠT` (`30/30` tệp, `42/42` nhánh) | Xuất & diễn tập khôi phục/tính lại offline trọn **`15/15` ngày trước `12/01/2027`** + `7` ngày | Agent Code · manifest & bản lưu ngoài máy · `<= 12/01/2027` |
| `S-EVAL1` | `ĐANG_THU_THẬP_ĐỢT_1` (`2/15`, sẵn công cụ tái lập `4` câu hỏi) | Tổng kết sau `09/01/2027` + đề xuất Đợt 2 theo `PRJ-SELECTION-WINDOW-001` | Agent Code · dữ liệu `15` ngày · `> 09/01/2027` |
| `S1-REF` | `BLOCKED` (tách khỏi `SHADOW_V2`) | Giữ nguyên `BLOCKED`, không nới quyền gốc | — |

### 9.2. Ngoại lệ `CHƯA_ĐỐI_SOÁT` / chờ nguồn (`người làm · nguồn cần lấy · mốc kiểm`)

- **`scope15` mốc `22:35` (`27/12`):** **`ĐÃ_ĐẠT`** (`22:35:07`: `FINAL_ONLY=21`, `PAIRED=21`, thiếu `0`, `1.791s CPU`) — lưu ý log này **trước** lúc cài `F-539a` (`22:50:52`), không thay bằng chứng sau cài; sáng `28/12` niêm phong sạch `3/3` (`08:10 / 08:19 / 08:28`).
- **`QD-056` (`RM-01` DB cục bộ `97.2` giờ):** Agent Code · chạy đồng bộ chỉ đọc an toàn rồi chạy lại `_v10920` · mốc **`28–29/12`**.
- **`QD-104` (còn `ACTIVE` sau khi dừng Hermes):** Owner duyệt đóng riêng `RM-19` · sổ quyết định · mốc **`29/12`**.
- **`H0018/H0020/H0021`:** Owner (nếu còn bản gốc) / Agent Code (giữ nhãn `CHƯA_ĐỐI_SOÁT`) · bản gốc `3` báo cáo · mốc **`29/12`**.
- **`modelVersion` lịch sử Google `FINAL`:** Agent Code · giữ `CHƯA_ĐỐI_SOÁT` cho lịch sử từ `01/12` (DB/trace không lưu trường này) · đề xuất thêm log ở phiếu riêng sau `29/12`.
- **`12` bản báo cáo cũ thiếu (`V11386–V11388`, `V11390`, `V11392–V11399`) & `FU-550` (`V10925`):** chờ Owner duyệt quyền riêng từng nhóm.

**TanPhatAI cần làm:** đối chiếu trực tiếp bản báo cáo `V11400` này (gồm phụ lục mục `10` cho `S-DASH v1.2 / S-HIST / S-EVAL1`) trên kho Reports công khai; sau khung `27/12 22:48–23:27` và ngày `28/12`, kiểm chứng tiếp ba bằng chứng vận hành thật: kết quả `F-539a` (`đã cài / quay lui / hoãn / chưa có log`), `scope15 22:35`, log `7` mốc Shadow Ngày `3/15` (đặc biệt `15:50`), và trạng thái triển khai thật của `S-DASH v1.2` ở đêm trống kế tiếp từ `29/12`.

## 10. Phụ lục cập nhật 27/12 22:12 VN — S-DASH v1.2 (25/25), S-HIST (diễn tập offline 2/15 ngày) và S-EVAL1

*Mốc nội bộ trên kho mã riêng (chưa push): **`dcf4e50`** (`15/15` cổng pre-commit ĐẠT, `0` sửa nhánh phục vụ trực tiếp, `0` cài thêm lên `FINAL` tối `27/12`, giữ nguyên `7` tệp lõi `SHADOW_V2 v2.2` và lịch Shadow).*

### 10.1. `S-DASH v1.2` — lịch sử append-only, `5` bộ lọc, tách phiên bản & giữ bản chấm lại (CHƯA CÀI)

- **Gói dữ liệu `webapp_admin_shadow_feed/1.1`:** chính sách `APPEND_ONLY_NO_OVERWRITE_KEEP_REVISIONS` (gộp khóa `(wave_id, date, region)`, cổng fail-closed `HISTORY_SHRINK_BLOCKED` bảo toàn toàn bộ kỳ cũ khi thư mục nguồn xoay sang ngày/đợt mới). Đọc toàn bộ bản `*__score_v*.json` để giữ đủ **`revision_history`** (`v1` gốc + bản điều chỉnh `v2...` + lý do `correction_ref`).
- **Giao diện `1` menu `Shadow`, `2` tab mở thẳng (dùng chung `1` phiên admin):**
  - **Thanh lọc lịch sử `5` chiều:** `Đợt / Ngày / Miền / Nhánh / Model AI`.
  - **Tab 1 — Trực quan (`/admin/shadow`):** lọc động `7` nhánh Shadow và `9` model AI (+ Opus P1 riêng), tính lại số lượt có phiếu, BT/ST trúng–trượt, phiếu trễ (`LATE_AFTER_DEADLINE`) và không chạy/lỗi (không tính thua); bảng vận hành hiển thị giờ niêm phong, chứng thực, chấm, **`Phiên bản Shadow`**, **`Phiên bản FINAL`**, **`Lần chấm`** và khung riêng liệt kê lượt thiếu theo lịch.
  - **Tab 2 — So sánh FINAL (`/admin/shadow/compare`):** bộ chọn **nhánh so sánh cố định** (không ghép nhánh thắng từng ngày), mẫu số riêng BT/ST, đủ **`4` nhóm `cứu / mất / cùng trúng / cùng trượt`** + `p` McNemar; bảng con tách **`Phiên bản FINAL × Phiên bản Shadow`**; chi tiết từng lượt kèm phiên bản & lần chấm; bảng phụ thiếu lock lọc đồng bộ.
  - **Sửa chuyển hướng `401`:** giữ nguyên `window.location.pathname` để đăng nhập lại quay đúng tab `/admin/shadow/compare`.
- **Kiểm thử bản sao (KHÔNG thay nghiệm thu live):**
  - `RM-15`: **`25/25 ALL_TESTS_PASS`** (thêm `4` ca: đủ `5` bộ lọc/phiên bản/`4` nhãn/`401` pathname · gộp append-only `26–27/12` + chỉ `28/12` → `7` ô · chấm lại giả `v1+v2` kèm `AUDIT_FIX_TEST` · mọi lượt thật có đủ phiên bản & lịch sử chấm); `git apply --check rc=0` cả trên bản sạch lẫn xếp chồng sau `F-539a + F-BT + FU-546`; `node --check 2/2`; `0` IP/khóa lộ.
  - Diễn tập đẩy gói (`--dry-run`): **`DRY_RUN_PASS`** (kịch bản thêm `28/12` không mất `26–27/12` + kịch bản chấm lại `v1+v2` + `TEST_CORRECTION_REASON`, chưa ghi sản xuất).
- **Lịch cài giữ nguyên:** đêm trống riêng từ **`29/12/2026`** (không trùng `F-539a`/`F-BT`). Chỉ bàn giao link thật sau khi Owner mở từ điện thoại bằng `1` phiên admin, vào đủ `2` tab, xem lại ngày cũ và xác nhận gói ngày mới **thật** tự cập nhật sau xổ mà không mất lịch sử.

### 10.2. Tách riêng `S-HIST` — lưu trữ & diễn tập khôi phục/chấm lại offline (`2/15` ngày)

- Đã lập manifest kiểm chứng **`30/30` tệp** (`6` lượt `26–27/12`) kèm kích thước byte, `SHA-256` và kiểm checksum nội bộ (`receipt`, `attestation`, `benchmark`, `results`).
- Đã diễn tập **tính lại hoàn toàn offline** bằng `score_single_cell()` trong thư mục tạm sạch (không cần máy Shadow): **`DRILL_2OF15_DAYS_OFFLINE_PASS`** — khớp **`6/6` ô, `42/42` nhánh (`100%`), `0` sai lệch** (BT `2/5 vs 0/5`, ST `3/4 vs 3/4`).
- **Giới hạn trung thực:** đây là bằng chứng có thể khôi phục **`2/15` ngày hiện có**, **chưa phải** nghiệm thu lưu trữ trọn đợt. Cổng đóng yêu cầu xuất gói & thử khôi phục/tính lại trọn **`15/15` ngày trước `12/01/2027`** (trước hạn máy Shadow `15/01/2027`) + đủ `7` ngày theo dõi.

### 10.3. Tách riêng `S-EVAL1` — đánh giá cuối Đợt 1 (`PRJ-SELECTION-WINDOW-001`)

- Đã dựng công cụ tái lập `4` câu hỏi bắt buộc (nhánh cứu/mất trên mẫu ghép cặp tách BT/ST & phiên bản `FINAL`, model hay trễ kèm latency, `P0` vs `P1` trên cùng Opus, `TOTAL_SHADOW_WITH_CS` vs `SHADOW_BASE`) kèm khung ràng buộc **`PRJ-SELECTION-WINDOW-001`**.
- Bản nháp chạy trên `2/15` ngày gắn nhãn cứng **`INTERIM_2OF15_NOT_FOR_DECISION_RM04`** (`P0=P1` BT `6/6` / pair `4/6`; `TOTAL_WITH_CS==SHADOW_BASE` `6/6`; model trễ nhiều nhất `deepseek-v4-pro` `5/6`). **Không** sửa lõi giữa Đợt 1, **không** dùng dữ liệu Đợt 1 để chứng minh Đợt 2 tốt hơn; chỉ tổng kết chính thức sau **`09/01/2027`**.

### 10.4. Ngoại lệ `CHƯA_ĐỐI_SOÁT` giữ nguyên đầy đủ (không mất dòng, không gộp đóng)

- **`H0018/H0020/H0021`:** `CHƯA_ĐỐI_SOÁT` · Owner (nếu còn bản gốc) / Agent Code · bản gốc `3` báo cáo · mốc **`29/12`**.
- **`modelVersion` lịch sử Google `FINAL`:** `CHƯA_ĐỐI_SOÁT` · Agent Code · DB/trace từ `01/12` không lưu trường này · đề xuất thêm log ở phiếu riêng sau **`29/12`**.
- **`scope15 22:35` (`27/12`):** đã hoàn tất (`22:35:07`, `FINAL_ONLY=21`, `PAIRED=21`, thiếu `0`, trước lúc cài `F-539a`); **`QD-056` (`RM-01`) · `QD-104` (`RM-19`) · `12` bản báo cáo cũ thiếu · `FU-550` (`V10925`):** giữ nguyên mở theo mục `9.2`.

## 11. Phụ lục cập nhật 28/12 10:45 VN — Kết quả F-539a (27/12 22:50:52), scope15 22:35, tiền kiểm F-BT & khung dự kiến S-DASH

*Mốc nội bộ trên kho mã riêng (chưa push): **`57d1ff1`** (`15/15` cổng pre-commit ĐẠT, `0` push kho mã, `0` đăng bù `12` bản cũ hay `FU-550`).*

### 11.1. Kết quả `F-539a` tối `27/12` (`QD-109` — giữ đủ cả `2` lần trong nhật ký)

- **Lần 1 (`22:49:43`):** tự quay lui an toàn do lỗi so kiểu dữ liệu (`tuple` vs `list`) ở câu lệnh kiểm cấu trúc bảng kết quả; đã xác minh cấu trúc bảng gốc không đổi và dịch vụ gốc trả `200`.
- **Lần 2 (`22:50:35–22:50:52`):** sửa phép so sang `list`, áp vá sạch, biên dịch `5/5` tệp đạt, dịch vụ hoạt động `HTTP 200`, hai API quản trị bảng cách ly không cookie trả `401`, `0` Traceback, nạp đủ `24` tác vụ lịch; **`4/4` bảng khóa khớp `100%` số dòng & mã băm trước = sau**, cấu trúc bảng kết quả gốc không đổi (`8` cột), bảng cách ly mới đủ **`18` cột + `2` index riêng** (`0` dòng).
- **Trạng thái hiện tại:** **`ĐÃ_TRIỂN_KHAI`** (chưa đóng hẳn — kỳ xổ thật **`28/12`** mới là mốc xác nhận **`D0`**, sau đó theo dõi đủ `D+1=29/12 · D+3=31/12 · D+7=04/01/2027`).
- **Kiểm sáng `28/12 10:43 VN`:** từ sau lúc cài đến sáng có `2.119` dòng nhật ký (`0` Traceback, `0` Error), `25/25` dự đoán sáng (`MN 11 · MT 7 · MB 7`) đều đủ & `0` trễ, `06:30` xác nhận `FRESH_SKIP`, bảng cách ly `0` dòng.

### 11.2. Kết quả `scope15` (`27/12 22:35` & sáng `28/12`)

- **Mốc `27/12 22:35:07`:** `FINAL_ONLY=21`, `PAIRED=21`, thiếu `0`, `1.791s CPU` (trạng thái thành công). **Lưu ý:** log này có **trước** lúc cài `F-539a` (`22:50:52`), nên không dùng thay bằng chứng sau cài.
- **Sáng `28/12`:** niêm phong sạch **`3/3` miền** (`08:10 MN · 08:19 MT · 08:28 MB`).

### 11.3. Tiền kiểm `F-BT` đêm `28/12` & khung dự kiến `S-DASH v1.2` đêm `29/12`

- **`F-BT` (đêm riêng `28/12 22:48–23:27 VN` theo `QD-108`):** đã đối chiếu `7/7` tệp bản nền sau `F-539a` (`5` tệp trùng khít bản kho, `2` tệp đã cập nhật bởi `F-539a`), kiểm `git apply --check --ignore-space-change OK` (`0` xung đột logic với `F-539a`; chênh duy nhất là kết thúc dòng CRLF trên `station_identity.py`). Đã đặt lịch triển khai có điều kiện riêng đêm `28/12` (sao lưu + `RM-16` + tự quay lui `< 60s`).
- **`S-DASH v1.2` (`/admin/shadow` & `/admin/shadow/compare` — CHƯA CÀI, không cần đợi hết `15` ngày Shadow):**
  - Đã qua `git apply --check` trực tiếp trên bản nền sau `F-539a`.
  - **Khung ưu tiên dự kiến:** **`29/12/2026 22:48–23:27 VN`** (chỉ xác nhận giờ cài cuối cùng sau khi biết kết quả `F-BT` đêm `28/12` và kiểm lại bản nền sau `F-BT`). Nếu `F-BT` phải dời sang `29/12` hoặc trượt tiền kiểm ⇒ **`S-DASH` tự dời sang đêm `30/12/2026 22:48–23:27 VN`**.
  - **Hai tầng bàn giao rõ ràng:** link mở được bằng `1` phiên admin từ điện thoại ⇒ báo **`đã bàn giao truy cập`**; xem lại kỳ cũ và thấy dữ liệu **thật** kỳ mới tự cập nhật không mất lịch sử ⇒ mới báo **`đạt nghiệm thu ban đầu (D0)`**.

### 11.4. Các mốc kế tiếp trong ngày `28/12`

- **`14:30 VN`:** kiểm lại lịch Shadow đủ `4` nhóm/`7` mốc (gồm `15:50`), tiếp tục lấy biên nhận, chứng thực và chấm thật Ngày `3/15`.
- **`19:10 VN`:** kiểm chỉ đọc kỳ xổ thật `28/12` để xác nhận **`D0`** cho `F-539a`.
- **`22:48–23:27 VN`:** triển khai có điều kiện riêng **`F-BT`**, rồi chạy kiểm lại nền cho **`S-DASH v1.2`**.
- **Ngoại lệ giữ nguyên `CHƯA_ĐỐI_SOÁT`:** `H0018/H0020/H0021` (`29/12`) · `modelVersion` lịch sử Google `FINAL` (sau `29/12`) · `QD-056` · `QD-104` · `12` báo cáo cũ thiếu · `FU-550`.

## 12. Phụ lục kiểm toán giữa kỳ 28/12 19:05 VN — Đính chính mốc chu kỳ (Ngày 3/15), ma trận 45 ô, khôi phục offline 9/9 ô & kiểm tra thực tế FINAL/WebApp

> **Đính chính mốc thời gian thật:** Xác minh trực tiếp trên đồng hồ hệ thống lúc **`28/12/2026 ~19:00 VN`**: **chu kỳ live `SV2-WAVE1` (`26/12/2026 → 09/01/2027`) CHƯA kết thúc — hiện mới là Ngày `3/15` (`9/45` ô đã chấm, `36/45` ô `29/12 → 09/01` là `CHUA_DEN_NGAY`).** Giữ nguyên toàn bộ lịch live `12` ngày còn lại.
> **Rà soát độc lập:** **`CHƯA RÀ SOÁT ĐỘC LẬP`** bởi người không trực tiếp triển khai.

### 12.1. Tổng hợp một trang kiểm toán giữa kỳ (`28/12 19:05 VN`)

| Hạng mục | Số liệu thực tế đã xác minh |
|---|---|
| **Ma trận `45` ô dự kiến (`15` ngày × `3` miền)** | **Dự kiến `45` · đến hạn `9` · có đủ bằng chứng `9` · ô thiếu/lỗi `0` · chưa đến ngày `36`** (giữ nguyên mẫu số `45`, không bổ sung hồi tố) |
| **Đối chiếu máy Shadow ↔ bản lưu ngoài máy** | **`45/45` tệp khớp `100%` SHA-256 (`0` lệch)**; đã đóng băng checkpoint ngoài máy kèm bản sao bộ chấm `v2.2` |
| **Khôi phục & chấm lại offline (`S-HIST`)** | **`9/9` ô · `63/63` nhánh khớp `100%` (`0` lệch)** — nhãn **`CHECKPOINT_3OF15_DAYS_OFFLINE_PASS_NOT_FULL_WAVE`** *(không thay thế đợt cuối `15/15` trước `12/01/2027`)* |
| **Hiệu quả ghép cặp `SHADOW_BASE` ↔ `FINAL` (`S-EVAL1`)** | **BT (`n=8/9`):** `2/8 (25,0%)` vs `1/8 (12,5%)` (cứu `2` / mất `1` / cùng trúng `0` / cùng trượt `5`, `p=1.0`) · **ST (`n=6/9`):** `4/6 (66,7%)` vs `5/6 (83,3%)` (cứu `0` / mất `1` / cùng trúng `4` / cùng trượt `1`, `p=1.0`) → **`CHUA_DU_BANG_CHUNG (RM-04)`** |
| **Phụ trợ `S-EVAL1` (`Q2 / Q3 / Q4`)** | `deepseek-v4-pro` trễ **`8/9`**, `deepseek-v4.1-flash` trễ **`1/9`**, `claude-opus-4.6` trễ **`0/9`** (trễ không tính thua); **`Opus P0 = P1` BT `9/9`, cặp `7/9`**; **`TOTAL_SHADOW_WITH_CS == SHADOW_BASE` `9/9`** |
| **Hai link `S-DASH`** | **CHƯA CÀI (`404`)** — kiểm trực tiếp cả `2` route trang & API đều `404` (`đã cài=CHƯA · bàn giao=CHƯA · D0=CHƯA · đủ 7 ngày=CHƯA`). Dự kiến đêm **`29/12 22:48–23:27 VN`** (dời `30/12` nếu `F-BT` dời/trượt) |
| **`F-539a` (`D0` thật `28/12`)** | **`NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY`** (`D0=28/12 ĐẠT` luồng ghi hợp lệ: **`6/6` đài** `MN 3 / MT 2 / MB 1`, `3.168` dòng log `0` Traceback/`0` Error/`0` quarantine; *chưa có ca dữ liệu sai tự nhiên kích hoạt trên production*) → `D+1=29/12 · D+3=31/12 · D+7=04/01/2027` |
| **`F-BT` · `FU-545` · `FU-496`** | `F-BT`: **chưa cài** (lịch đêm riêng `28/12 22:48–23:27`) · `FU-545`: đã cài, ngày `28/12` có `4` lượt `303`, **`0` đăng nhập lại thành công** · `FU-496`: đã cài, chưa nghiệm thu đủ `7` trang thật |
| **Sự cố `S-DEV` (đã chốt nguyên nhân gốc)** | Cả `4/4` nhóm lịch gốc vẫn sống ngầm và nổ đúng giờ (trước chỉ ẩn trên giao diện danh sách sau nén ngữ cảnh); đã hủy đủ `4/4` bản trùng, `0` chồng giờ |
| **Sổ lũy kế & `6` ngoại lệ** | **`25/25` mã còn mở (`0` đóng hẳn, `0` rơi dòng)** + giữ đủ `QD-056`, `QD-104`, `H0018/H0020/H0021`, `modelVersion` lịch sử, `12` bản báo cáo cũ thiếu, `FU-550` |

### 12.2. Ngoại lệ `6` mục ngoài bảng chính (giữ nguyên mở, đủ `7` trường tóm tắt)

- **`QD-056` (`RM-01`):** `KHÔNG_KẾT_LUẬN_ĐƯỢC` (DB cục bộ cũ `> 6h`) → Agent Code đồng bộ chỉ đọc & chạy lại sổ quyết định, hạn `29/12`.
- **`QD-104` (`RM-19`):** `ACTIVE` lệch thực tế sau khi dừng Hermes → Owner duyệt đóng riêng, hạn `29/12`.
- **`H0018/H0020/H0021`:** `CHƯA_ĐỐI_SOÁT` (thiếu bản gốc `3` báo cáo) → Owner/Agent Code giữ nhãn nếu chưa tìm thấy bản gốc, hạn `29/12`.
- **`modelVersion` lịch sử Google `FINAL`:** `CHƯA_ĐỐI_SOÁT` (không suy diễn từ tên model vì DB/trace từ `01/12` không lưu) → phiếu riêng thêm log lượt mới sau `29/12`.
- **`12` báo cáo cũ thiếu (`V11386–V11388`, `V11390`, `V11392–V11399`) & `FU-550` (`V10925`):** giữ mở chờ Owner cấp quyền đăng riêng từng nhóm.

### 12.3. Việc Owner cần quyết ngay (không cần quyết thêm cho đêm `28/12`)

- **Không cần duyệt thêm tối `28/12`:** giữ lịch `F-BT` đêm `28/12 22:48–23:27 VN` và chu kỳ live Ngày `4–15/15`.
- **Các việc chờ quyết riêng sau `28/12`:** đóng `QD-104` *(đính chính mục `13.5`: giữ mở, chưa trình đóng)* · quyền `12` báo cáo cũ / `FU-550` / push kho mã · chọn thời điểm kiểm `FU-545` & `FU-496` (`7` trang thật) · quyết định từng gói `F-PROMPT` / `F-ML` / `FU-546` / Linux lab `FU-493-CORE`.

## 13. Phụ lục 28/12 19:25 VN — Kết quả sau xổ riêng ngày 28/12 (3 bảng), đối soát lịch Shadow Ngày 3 & đính chính QD-104 / FU-545

> **Đối soát nguồn gốc:** Đối chiếu chéo trực tiếp DB sản xuất (chỉ đọc) với `5` tệp bằng chứng từng miền ngày `28/12` (`final_bundles`, `lottery_results`, `play_tails`, `predictions`): **`0` sai lệch (khớp `100%`)**.
> **Nguyên tắc:** Lượt `LATE_AFTER_DEADLINE` **KHÔNG tính là thua**. Hai link `S-DASH` hiện vẫn trả `404` (chưa cài); bảng dưới đây gửi trực tiếp kết quả ngày `28/12`, không chờ `S-DASH`.

### 13.1. Bảng 1 — `FINAL` ngày `28/12/2026` (`MN / MT / MB` — kèm kết quả thực tế & nguồn)

| Miền | Bundle ID · Phiên bản | Dự đoán `FINAL` (BT / Cặp ST) | Đài & Đuôi thật (ĐB / G8 · tổng đuôi) | BT thực tế | ST thực tế | Chốt lúc / Chấm lúc | Nguồn đối chiếu |
|---|---|---|---|---|---|---|---|
| **`MN`** | `id=1514` · `v2` (`ACTIVE`, `model_count=10`) | BT **`50`** / ST `50–18` | TP. HCM (ĐB `83`, G8 `59`) · Đồng Tháp (ĐB `70`, G8 `05`) · Cà Mau (ĐB `51`, G8 `16`) (`43` đuôi) | **`LOSE`** | **`LOSE`** | `05:15:44` / `16:38:41` | `final_bundles.id=1514`; `lottery_results.id=16272,16273,16274`; `results_164744 (a98ef1abddbc8195)` |
| **`MT`** | `id=1516` · `v2` (`ACTIVE`, `model_count=10`) | BT **`93`** / ST `93–70` | Thừa Thiên Huế (ĐB `26`, G8 `18`) · Phú Yên (ĐB `97`, G8 `29`) (`31` đuôi) | **`LOSE`** | **`PARTIAL`** (trúng `70`) | `16:39:33` / `17:30:01` | `final_bundles.id=1516`; `lottery_results.id=16275,16276`; `results_174736 (7b9e685722e165f4)` |
| **`MB`** | `id=1518` · `v2` (`ACTIVE`, `model_count=10`) | BT **`99`** / ST `99–26` | Hà Nội (ĐB `76`, G8 `79`) (`25` đuôi) | **`WIN`** (trúng `99`) | **`PARTIAL`** (trúng `99`) | `17:30:46` / `18:32:07` | `final_bundles.id=1518`; `lottery_results.id=16277`; `results_185011 (b02f3d0526519e7f)` |

**Tóm tắt `33` phiếu thành phần `FINAL` ngày `28/12` (`3` AI + `7` ML + `combo-super` mỗi miền, `0` trễ):**

| Miền | `3` phiếu AI (`pred.id` · số · trạng thái) | Điểm đáng chú ý nhóm ML / `combo-super` |
|---|---|---|
| **`MN`** | `claude-opus-4-6` (`39810`, **`59` — 1 số `CHOT_1_SO`, `WIN`**) · `gemini-2.5-flash` (`39811`, `79–40`, `PARTIAL` `79`) · `gpt-oss-120b` (`39812`, `79–67`, `PARTIAL` `79`) | `lstm` `22–69` **`WIN`**; `smart-ensemble` `22–50` / `combo-no-token` `50–22` `PARTIAL` (`22`); `smart-ml` / `meta-learning` / `random-forest` `50–18`, `xgboost` `50–77`, `combo-super` `57–44` đều `LOSE` |
| **`MT`** | `claude-opus-4-6` (`39831`, **`59` — 1 số `CHOT_1_SO`, `LOSE`**) · `gemini-2.5-flash` (`39832`, `70–05`, **`WIN`**) · `gpt-oss-120b` (`39833`, `59–34`, `LOSE`) | `combo-super` `13–70` `PARTIAL` (`70`); cả `7/7` phiếu ML (`smart-ensemble`, `smart-ml`, `meta-learning`, `lstm`, `xgboost`, `random-forest`, `combo-no-token`) đều `LOSE` |
| **`MB`** | `claude-opus-4-6` (`39852`, **`89` — 1 số `CHOT_1_SO`, `LOSE`**) · `gemini-2.5-flash` (`39853`, `83–26`, `LOSE`) · `gpt-oss-120b` (`39854`, `90–16`, `LOSE`) | `smart-ml` `99–02` & `meta-learning` `99–78` **`WIN`**; `combo-no-token` `99–97`, `xgboost` `99–07`, `random-forest` `58–79`, `combo-super` `58–79` `PARTIAL`; `smart-ensemble` `07–97`, `lstm` `97–26` `LOSE` |

> **Cảnh báo `F-PROMPT` tái diễn `28/12`:** `claude-opus-4-6` trên `FINAL` tiếp tục trả **`1` số (`CHOT_1_SO`) ở cả `3/3` miền** ⇒ lũy kế `3` ngày `26–28/12`: **`7/27` (`25,9%`)** lượt AI trên `FINAL` trả `1` số (riêng `claude-opus-4-6`: **`6/9` = `66,7%`**), so với ~~`0/76` (`0%`)~~ **⚠️ [ĐÃ RÚT LẠI — xem mục `15.3`: đúng là `0/72` `P0` (`81` dự kiến) hoặc `0/81` `P0+P1` (`90` dự kiến), `9` lượt trễ]**.

### 13.2. Bảng 2 — `Shadow` ngày `28/12/2026` (`MN / MT / MB` — đủ `7` nhánh & `9` model AI + `Opus P1`)

**Miền `MN` (`43` đuôi · `sealed 15:34:41` · `attest 15:50:11` · `scored 16:47:45` · `SCORED_OK` · `v1=098a2bbe3c6d3445`, `score=5a3f66ee3fe43cc8`):**

| Nhánh | Cặp số | BT / ST | Số trúng (BT / ST) | Đối chiếu `FINAL` (BT / ST) |
|---|---|---|---|---|
| `SHADOW_BASE` | `56–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `SH_COMBO_SUPER` | `56–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `TOTAL_SHADOW_WITH_CS` | `56–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `SH_ML_ONLY` | `02–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `SH_AI_P0_ANCHOR` | `56–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `SH_AI_P1_ANCHOR` | `56–03` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| `SH_T_DIVERSE_SECOND` | `56–02` | `LOSE` / `LOSE` | `—` / `—` | `CUNG_TRUOT` / `KHONG_DU_CHUNG_CU_DOI_CHUNG` |

| Model AI / Slot (`MN`) | Nhóm | Trạng thái | Cặp số | BT / ST | Trúng (ST) | Latency (ms) |
|---|---|---|---|---|---|---|
| `claude-opus-4.6` | `priority_day1` | `OK_LIVE_AI` | `56–03` | `LOSE` / `LOSE` | `—` | `7344` |
| `gemini-3.5-flash` | `priority_day1` | `OK_LIVE_AI` | `56–03` | `LOSE` / `LOSE` | `—` | `5350` |
| `gpt-5-mini` | `priority_day1` | `OK_LIVE_AI` | `56–03` | `LOSE` / `LOSE` | `—` | `6958` |
| `kimi-k2.5` | `priority_day1` | `OK_LIVE_AI` | `56–28` | `LOSE` / `LOSE` | `—` | `3826` |
| `gpt-oss-120b` | `benchmark_5` | `OK_LIVE_AI` | `56–52` | `LOSE` / **`WIN`** | `52` | `4793` |
| `deepseek-v4-pro` | `benchmark_5` | `LATE_AFTER_DEADLINE` | — | không tính thua | `—` | — |
| `claude-sonnet-5` | `benchmark_5` | `OK_LIVE_AI` | `03–56` | `LOSE` / `LOSE` | `—` | `3505` |
| `deepseek-v4.1-flash` | `benchmark_5` | `LATE_AFTER_DEADLINE` | — | không tính thua | `—` | — |
| `gemini-3-flash-preview` | `benchmark_5` | `OK_LIVE_AI` | `03–56` | `LOSE` / `LOSE` | `—` | `4919` |
| `claude-opus-4.6__P1` | `P1_ANCHOR` | `OK_LIVE_AI` | `56–03` | `LOSE` / `LOSE` | `—` | `6510` |

**Miền `MT` (`31` đuôi · `sealed 16:47:44` · `attest 17:03:08` · `scored 17:47:37` · `SCORED_OK` · `v1=12548adbd334f4dd`, `score=a379482c128a5757`):**

| Nhánh | Cặp số | BT / ST | Số trúng (BT / ST) | Đối chiếu `FINAL` (BT / ST) |
|---|---|---|---|---|
| `SHADOW_BASE` | `52–03` | `LOSE` / **`WIN`** | `—` / `03` | `CUNG_TRUOT` / `CUNG_TRUNG` |
| `SH_COMBO_SUPER` | `52–03` | `LOSE` / **`WIN`** | `—` / `03` | `CUNG_TRUOT` / `CUNG_TRUNG` |
| `TOTAL_SHADOW_WITH_CS` | `52–03` | `LOSE` / **`WIN`** | `—` / `03` | `CUNG_TRUOT` / `CUNG_TRUNG` |
| `SH_ML_ONLY` | `03–95` | **`WIN`** / **`WIN`** | `03` / `03,95` | **`SHADOW_CUU_KY`** / `CUNG_TRUNG` |
| `SH_AI_P0_ANCHOR` | `52–03` | `LOSE` / **`WIN`** | `—` / `03` | `CUNG_TRUOT` / `CUNG_TRUNG` |
| `SH_AI_P1_ANCHOR` | `52–03` | `LOSE` / **`WIN`** | `—` / `03` | `CUNG_TRUOT` / `CUNG_TRUNG` |
| `SH_T_DIVERSE_SECOND` | `52–95` | `LOSE` / **`WIN`** | `—` / `95` | `CUNG_TRUOT` / `CUNG_TRUNG` |

| Model AI / Slot (`MT`) | Nhóm | Trạng thái | Cặp số | BT / ST | Trúng (ST) | Latency (ms) |
|---|---|---|---|---|---|---|
| `claude-opus-4.6` | `priority_day1` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `7345` |
| `gemini-3.5-flash` | `priority_day1` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `4736` |
| `gpt-5-mini` | `priority_day1` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `9153` |
| `kimi-k2.5` | `priority_day1` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `13193` |
| `gpt-oss-120b` | `benchmark_5` | `OK_LIVE_AI` | `26–56` | **`WIN`** / **`WIN`** | `26,56` | `7038` |
| `deepseek-v4-pro` | `benchmark_5` | `LATE_AFTER_DEADLINE` | — | không tính thua | `—` | — |
| `claude-sonnet-5` | `benchmark_5` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `5466` |
| `deepseek-v4.1-flash` | `benchmark_5` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `4563` |
| `gemini-3-flash-preview` | `benchmark_5` | `OK_LIVE_AI` | `52–93` | `LOSE` / `LOSE` | `—` | `3220` |
| `claude-opus-4.6__P1` | `P1_ANCHOR` | `OK_LIVE_AI` | `52–03` | `LOSE` / **`WIN`** | `03` | `15579` |

**Miền `MB` (`25` đuôi · `sealed 17:47:35` · `attest 18:03:07` · `scored 18:50:12` · `SCORED_OK` · `v1=9ff89aa775abd2b8`, `score=d851bd16b7cb8794`):**

| Nhánh | Cặp số | BT / ST | Số trúng (BT / ST) | Đối chiếu `FINAL` (BT / ST) |
|---|---|---|---|---|
| `SHADOW_BASE` | `81–52` | `LOSE` / `LOSE` | `—` / `—` | **`SHADOW_MAT_KY`** / **`SHADOW_MAT_KY`** |
| `SH_COMBO_SUPER` | `81–52` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |
| `TOTAL_SHADOW_WITH_CS` | `81–52` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |
| `SH_ML_ONLY` | `81–97` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |
| `SH_AI_P0_ANCHOR` | `81–52` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |
| `SH_AI_P1_ANCHOR` | `81–52` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |
| `SH_T_DIVERSE_SECOND` | `81–97` | `LOSE` / `LOSE` | `—` / `—` | `SHADOW_MAT_KY` / `SHADOW_MAT_KY` |

| Model AI / Slot (`MB`) | Nhóm | Trạng thái | Cặp số | BT / ST | Trúng (ST) | Latency (ms) |
|---|---|---|---|---|---|---|
| `claude-opus-4.6` | `priority_day1` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `6355` |
| `gemini-3.5-flash` | `priority_day1` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `5794` |
| `gpt-5-mini` | `priority_day1` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `7619` |
| `kimi-k2.5` | `priority_day1` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `3318` |
| `gpt-oss-120b` | `benchmark_5` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `2930` |
| `deepseek-v4-pro` | `benchmark_5` | `LATE_AFTER_DEADLINE` | — | không tính thua | `—` | — |
| `claude-sonnet-5` | `benchmark_5` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `3234` |
| `deepseek-v4.1-flash` | `benchmark_5` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `17572` |
| `gemini-3-flash-preview` | `benchmark_5` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `2850` |
| `claude-opus-4.6__P1` | `P1_ANCHOR` | `OK_LIVE_AI` | `81–52` | `LOSE` / `LOSE` | `—` | `7454` |

### 13.3. Bảng 3 — So sánh `Shadow ↔ FINAL` CHỈ RIÊNG ngày `28/12/2026` (`SHADOW_BASE`) & Lũy kế `3` ngày

| Miền (`28/12`) | `FINAL` (cặp · BT / ST) | `SHADOW_BASE` (cặp · BT / ST) | BT hợp lệ? | Kết luận BT | ST hợp lệ? (Lý do) | Kết luận ST |
|---|---|---|---|---|---|---|
| **`MN`** | `50–18` · `LOSE` / `LOSE` | `56–03` · `LOSE` / `LOSE` | Hợp lệ | `CUNG_TRUOT` | **Loại** (`LOCK_ONLY_COVERS_BT_NOT_ST`) | `KHONG_DU_CHUNG_CU_DOI_CHUNG` |
| **`MT`** | `93–70` · `LOSE` / `WIN` | `52–03` · `LOSE` / `WIN` | Hợp lệ | `CUNG_TRUOT` | Hợp lệ | `CUNG_TRUNG` |
| **`MB`** | `99–26` · `WIN` / `WIN` | `81–52` · `LOSE` / `LOSE` | Hợp lệ | **`SHADOW_MAT_KY`** | Hợp lệ | **`SHADOW_MAT_KY`** |

*(Quy ước chấm Song thủ ghép cặp: trúng `≥ 1/2` số là `WIN`, nên `PARTIAL` của `FINAL` ở MT trúng `70` và MB trúng `99` đều tính `ST WIN`.)*

- **Riêng ngày `28/12` (`SHADOW_BASE`):** **BT (`n=3/3`) `0/3` vs `FINAL 1/3`** (`+0 / -1 / 0 / 2`) · **ST (`n=2/3`) `1/2` vs `FINAL 2/2`** (`+0 / -1 / 1 / 0`, loại `MN`). *(Nhánh phụ `SH_ML_ONLY` MT `03–95` đạt `BT WIN` / `SHADOW_CUU_KY`; AI đơn `gpt-oss-120b` đạt `ST WIN` MN & `BT+ST WIN` MT.)*

**Lũy kế `3` ngày (`26–28/12/2026`, `9/45` ô) & Lý do loại từng ô (`1` BT / `3` ST — `CHUA_DU_BANG_CHUNG, RM-04`):**

| Hạng mục | Mẫu hợp lệ | `SHADOW_BASE` | `FINAL` | Cứu / Mất / Cùng trúng / Cùng trượt | Ô bị loại & mã lý do gốc |
|---|---|---|---|---|---|
| **Bạch thủ (BT)** | `8/9` | `2/8 (25,0%)` | `1/8 (12,5%)` | `2 / 1 / 0 / 5` | `2026-12-26:MN` (`THAM_DO_TRUOC_XO` · **`LOCK_ROW_MISSING`**, `score=075df40ecfef039a`) |
| **Song thủ (ST)** | `6/9` | `4/6 (66,7%)` | `5/6 (83,3%)` | `0 / 1 / 4 / 1` | `2026-12-26:MN` (**`LOCK_ROW_MISSING`**) · `2026-12-27:MN` (**`LOCK_ONLY_COVERS_BT_NOT_ST`**, `score=d93dfb77b0f2a044`) · `2026-12-28:MN` (**`LOCK_ONLY_COVERS_BT_NOT_ST`**, `score=5a3f66ee3fe43cc8`) |

### 13.4. Đối soát lịch `Shadow` trước Ngày `4/15` (`ID giữ / ID hủy / 7 mốc / lần chạy kế`) & Nhật ký kích hoạt Ngày `3`

| Nhóm mốc | Lịch (giờ VN) | ID **GIỮ** (đang chạy) | ID **ĐÃ HỦY** (bản trùng) | Lần chạy kế tiếp | Nhật ký Ngày `3` (`28/12`) |
|---|---|---|---|---|---|
| MN (`2` mốc) | `15:34` & **`15:50`** | **`task-2012`** *(ẩn sau nén ngữ cảnh, nổ thật `2/2` mốc)* | ~~`task-3274`~~ *(hủy `15:34:42`)* | **`29/12 15:34 VN`** | `15:34` **kép** → chạy relay **`1` lần**, hủy `task-3274`; `15:50` **đơn** → chạy relay `1` lần |
| MT (`1` mốc) | `16:47` | **`task-2013`** *(ẩn sau nén ngữ cảnh, nổ thật `1/1` mốc)* | ~~`task-3275`~~ *(hủy `16:47:00`)* | **`29/12 16:47 VN`** | `16:47` **kép** → chạy relay **`1` lần**, hủy `task-3275` |
| MT/MB (`2` mốc) | `17:03` & `17:47` | **`task-2014`** *(ẩn sau nén ngữ cảnh, nổ thật `2/2` mốc)* | ~~`task-3276`~~ *(hủy `17:03:00`)* | **`29/12 17:03 VN`** | `17:03` **kép** → chạy relay **`1` lần**, hủy `task-3276`; `17:47` **đơn** → chạy relay `1` lần |
| MB (`2` mốc) | `18:03` & `18:50` | **`task-2015`** *(ẩn sau nén ngữ cảnh, nổ thật `2/2` mốc)* | ~~`task-3277`~~ *(hủy `18:03:00`)* | **`29/12 18:03 VN`** | `18:03` **kép** → chạy relay **`1` lần**, hủy `task-3277`; `18:50` **đơn** → chạy relay `1` lần |

*(Cả `4` mốc kép `15:34 / 16:47 / 17:03 / 18:03` đều chỉ gọi relay **`1` lần**, `0` chạy đè, `overlap_detected=false`, `0` tệp trùng lặp. Không tạo/hủy thêm lịch nào theo suy đoán. Lịch đêm riêng `28/12 22:48–23:27 VN` cho `F-BT` giữ nguyên và sẽ mở đầu báo cáo bằng đúng `3` dòng: `D0 F-539a`, kết quả `F-BT`, và chốt đêm `29/12` hay chuyển `30/12` cho hai link `S-DASH`.)*

### 13.5. Đính chính hai câu chữ (`QD-104` và `FU-545`)

- **`QD-104` (GIỮ MỞ, CHƯA trình đóng):** Trên máy chủ nghiên cứu cô lập lúc **`25/12/2026 14:13 VN`**, chỉ dừng/vô hiệu **`hermes-gateway.service`**, **`caddy.service`** và gỡ **`24` dòng cron Hermes** (đã sao lưu trước, `0` xóa dữ liệu cũ), trong khi `SHADOW_V2 v2.2` chạy tách biệt trên cùng máy đó. Mặt khác `QD-104` trong sổ quyết định vẫn bao phủ cả phạm vi `(b)–(f)` (`FU-539`, `FU-493`, `prompt`, `FU-496`, kỷ luật báo cáo) còn mở ⇒ **giữ `QD-104` ở `ACTIVE`, chưa trình đóng**.
- **`FU-545`:** ghi chính xác là **`"không quan sát thấy POST /api/login trong cửa sổ kiểm; chưa nghiệm thu đăng nhập lại"`** (không diễn giải thành đã thử đăng nhập và thất bại). `FU-496` vẫn chờ kiểm đủ `7` trang thật.

## 14. Phụ lục 28/12 19:45 VN — Mổ xẻ 4 tuyến ngày 28/12: đính chính nhãn MB & mẫu số đuôi, truy vết đài/giải, giải trình 25 ↔ 33, nguyên nhân gốc Opus 1-số & DeepSeek trễ

> **Kiểm chéo nguồn gốc:** `prizes_json` DB sản xuất (chỉ đọc) ↔ `play_tails_sorted` (`live_15d` ngày `28/12`): **`0` sai lệch**. Chưa gọi là kiểm toán toàn chu kỳ `15` ngày; chưa đóng mã nào; chưa đổi lõi `SHADOW_V2 v2.2` hay `FINAL`.

### 14.1. Đính chính nhãn `G8` ở MB & xác nhận mẫu số `43 / 31 / 25` đuôi phân biệt

- **Nhãn `G8` ở MB (`Hà Nội`, `lottery_results.id=16277`):** DB gốc **KHÔNG có Giải tám (`G8`)**, chỉ có `8` nhóm giải từ `Giải Đặc Biệt` → `Giải bảy` (**`27`** lượt giải, **`25`** đuôi phân biệt), **`Giải bảy = ['79', '70', '78', '96']`**. `scraper.py` cố tình lưu số đầu `Giải bảy` (`79`) vào cột SQLite cố định `tail_g8` cho MB.
  - **Tập chấm BT / ST của `FINAL` và `Shadow`: KHÔNG bị sai, KHÔNG phải chấm lại ngày `28/12`** (cả hai quét đủ `27` lượt giải từ `prizes_json`, không đọc cột `tail_g8`).
  - **Lỗi chỉ ở nhãn hiển thị** (đúng phải in `G7: 79, 70, 78, 96`) và `hit_level` của số `79` trong bảng `predictions` (`scraper.py:1386`). Chuẩn hóa ở `S-DASH` và các báo cáo ngày kế tiếp.
- **Mẫu số đuôi (`số đuôi phân biệt / tổng lượt giải`):**
  - **`MN`:** **`43` đuôi phân biệt / `54` lượt giải** (`TP. HCM` `18/15`, ĐB `83`, G8 `59`; `Đồng Tháp` `18/16`, ĐB `70`, G8 `05`; `Cà Mau` `18/17`, ĐB `51`, G8 `16`).
  - **`MT`:** **`31` đuôi phân biệt / `36` lượt giải** (`Thừa Thiên Huế` `18/17`, ĐB `26`, G8 `18`; `Phú Yên` `18/16`, ĐB `97`, G8 `29`).
  - **`MB`:** **`25` đuôi phân biệt / `27` lượt giải** (`Hà Nội` `27/25`, ĐB `76`, **G7: `79,70,78,96`** — không có G8).

### 14.2. Truy vết `ngày/thứ (28/12, Thứ Hai) → miền → đài → giải → số đầy đủ → đuôi` & tách riêng `0/2 · 1/2 · 2/2`

| Miền | Đối tượng | Cặp | BT | **Mức trúng cặp** | Ngưỡng `≥ 1/2` | Truy vết từng số trúng (`đài · giải · số đầy đủ → đuôi`) |
|---|---|---|---|---|---|---|
| `MN` | `FINAL (id=1514)` | `50–18` | `LOSE` | **`0/2`** | Không đạt | không có số nào về |
| `MN` | `SHADOW_BASE` | `56–03` | `LOSE` | **`0/2`** | Không đạt | không có số nào về |
| `MN` | `FINAL · claude-opus-4-6 (39810, 1 số)` | `59` | **`WIN`** | **`1/1`** | — | `59`: TP. HCM · Giải tám (`59`) |
| `MN` | `FINAL · lstm (39793)` | `22–69` | **`WIN`** | **`2/2`** | Đạt | `22`: Cà Mau · G4 (`86522`) ; `69`: Đồng Tháp · G4 (`88269`), Cà Mau · G4 (`07969`) |
| `MN` | `FINAL · gemini / gpt-oss (39811/39812)` | `79–40 / 79–67` | **`WIN`** | **`1/2`** | Đạt | `79`: Đồng Tháp · G4 (`67879`) |
| `MN` | `Shadow · gpt-oss-120b (P0)` | `56–52` | `LOSE` | **`1/2`** | Đạt | `52`: Đồng Tháp · G4 (`68552`) |
| `MT` | `FINAL (id=1516)` | `93–70` | `LOSE` | **`1/2`** | Đạt | `70`: **Phú Yên** · G6 (`7570`) |
| `MT` | `SHADOW_BASE` | `52–03` | `LOSE` | **`1/2`** | Đạt | `03`: **Phú Yên** · G4 (`65403`) |
| `MT` | `SH_ML_ONLY` | `03–95` | **`WIN`** | **`2/2`** | Đạt | `03`: **Phú Yên** · G4 (`65403`) ; `95`: **Phú Yên** · G3 (`04895`) |
| `MT` | `FINAL · gemini-2.5-flash (39832)` | `70–05` | **`WIN`** | **`2/2`** | Đạt | `70`: **Phú Yên** · G6 (`7570`) ; `05`: **Phú Yên** · G4 (`76805`) |
| `MT` | `Shadow · gpt-oss-120b (P0)` | `26–56` | **`WIN`** | **`2/2`** | Đạt | `26`: **Thừa Thiên Huế** · ĐB (`246126`) ; `56`: **Phú Yên** · G4 (`17756`) |
| `MB` | `FINAL (id=1518)` | `99–26` | **`WIN`** | **`1/2`** | Đạt | `99`: Hà Nội · G3 (`14899`), G5 (`0099`) — **`2` nháy** |
| `MB` | `SHADOW_BASE` | `81–52` | `LOSE` | **`0/2`** | Không đạt | không có số nào về |
| `MB` | `FINAL · smart-ml (39842)` | `99–02` | **`WIN`** | **`2/2`** | Đạt | `99`: G3 (`14899`), G5 (`0099`) ; `02`: G5 (`6102`) |
| `MB` | `FINAL · meta-learning (39848)` | `99–78` | **`WIN`** | **`2/2`** | Đạt | `99`: G3 (`14899`), G5 (`0099`) ; `78`: G7 (`78`) |
| `MB` | `FINAL · random-forest / combo-super` | `58–79` | `LOSE` | **`1/2`** | Đạt | `79`: G7 (`79`) |

- **Xếp hạng `FINAL` vs hội tụ `Shadow` (chỉ mô tả, chưa kết luận khâu chọn sai):**
  - `MN`: `FINAL` chọn `50` (`0.3589`, `5` ML) & `18` (`0.1775`, `3` ML) trên `22` (`0.1637`) & `79` (`0.0996`, `2` AI); `Shadow` hội tụ `56` (`5/7` AI `P0` hợp lệ + `recency_base=['03','56']`).
  - `MT`: `FINAL` chọn `93` (`0.2404`, `4` ML) & `70` (`0.1195`, `combo-super`+`Gemini`); `Shadow` hội tụ `52` (`7/8` AI `P0` + `recency_base=['03','52']`). Đáng lưu ý riêng ở MT: `FINAL`, `SHADOW_BASE`, `SH_ML_ONLY` và `Gemini FINAL` đều chỉ trúng ở **`Phú Yên`**; riêng `Shadow gpt-oss-120b` (`26–56`) trúng trên cả **`Thừa Thiên Huế` (`ĐB 26`) lẫn `Phú Yên` (`G4 56`)**. Không biến dự đoán cấp miền thành mẫu độc lập cấp đài.
  - `MB`: sau `rerun_post_mt`, `FINAL` chọn `99` (`0.1417`, `3` ML: `xgboost`/`meta-learning`/`smart-ml`) & `26` (`0.1000`, `gemini`+`lstm`); `Shadow` hội tụ `81` (`8/8` AI `P0` + `recency_base=['81','08']`, trong khi `ridge=['97','04']`).

### 14.3. Giải trình mẫu số `25` dự đoán sáng (`10:43`) ↔ `33` phiếu thành phần sau xổ (`16:39 / 17:30`)

| Mốc giờ (`28/12`) | `MN` | `MT` | `MB` | Tổng trong DB | Giải thích |
|---|---|---|---|---|---|
| **`10:43` (báo sáng)** | `11` (`7` ML `05:00` + `3` AI + `1` `combo-super` `05:15`) | `7` (`7` ML `05:00`) | `7` (`7` ML `05:00`) | **`25`** (`0` trễ) | Báo sáng chụp lúc MT và MB chưa chạy chuỗi AI chiều |
| **`16:39` (sau xổ MN)** | `11` | `11` (`+4`: `3` AI + `1` `combo-super`) | `7` | **`29`** (`0` trễ) | Bổ sung chuỗi AI/`combo-super` cho MT |
| **`17:30` (sau xổ MT)** | `11` | `11` | `11` (`7` ML `rerun_post_mt` ghi đè dòng sáng, lưu cặp sáng ở `pre_result_numbers` + `+4` AI/`combo-super`) | **`33`** (`0` trễ) | Đủ `11` phiếu cuối ngày × `3` miền |

Hai số cùng đúng tại hai thời điểm khác nhau; **không dùng thay nhau**.

### 14.4. Hồ sơ nguyên nhân gốc `F-PROMPT` (`claude-opus-4-6` trả `1` số `3/3` miền ngày `28/12`)

| `pred.id` | Miền | Đầu ra gốc `analysis_text.prediction` | Sau parser (`predictions`) | Parser làm rơi số phụ? | Kết quả |
|---|---|---|---|---|---|
| `39810` | `MN` | `main="59", secondary=None, reason=None` | `['59']` (`pick_count=1`, `CHOT_1_SO`) | **KHÔNG** | `WIN` (`59`) |
| `39831` | `MT` | `main="59", secondary=None, reason=None` | `['59']` (`pick_count=1`, `CHOT_1_SO`) | **KHÔNG** | `LOSE` |
| `39852` | `MB` | `main="89", secondary=None, reason=None` | `['89']` (`pick_count=1`, `CHOT_1_SO`) | **KHÔNG** | `LOSE` |

- Cả `3/3` lượt ngày `28/12`, model tự trả `secondary_number: null, secondary_reason: null` kèm giải thích *"không có số phụ đủ evidence độc lập → chỉ chốt 1 số"*. Parser (`gpt_analyzer.py:1257, 1264, 1727, 4793`) **KHÔNG làm rơi số phụ**; hợp đồng hiện tại chủ động cho phép `CHOT_1_SO`.
- Chênh lệch **`7/27` (`25,9%`) `FINAL` vs ~~`0/76` (`0%`)~~ ⚠️ [ĐÃ RÚT LẠI — xem mục `15.3`: đúng là `0/72` `P0` hoặc `0/81` `P0+P1`, `9` lượt trễ] `SHADOW_V2`** **không tự chứng minh** nguyên nhân chỉ do prompt (khác hạ tầng, schema và cách tính mẫu). **Chưa vội cài `F-PROMPT`** — giữ tách `3` bản vá `F-PROMPT-A/B/C` chờ duyệt riêng.

### 14.5. Hồ sơ nguyên nhân gốc `deepseek-v4-pro` trễ `8/9` (và `deepseek-v4.1-flash` trễ `1/9`)

- Nhóm `benchmark_5` chạy song song **không chặn** nhóm cốt lõi với ngân sách chờ thêm **`benchmark_grace_sec = 15.0s`** (`cửa sổ thực = core_ai_done_sec + 15.0s`, `shadow_v2_generator.py:820, 949, 959–1005`). Quá hạn ghi `BENCHMARK_EXCEEDED_CUTOFF_DEADLINE:15.0s_NON_BLOCKING` (**không phải lỗi sập API, không tính thua**; trong smoke test trước `deepseek-v4-pro` từng mất `70,61s`).
- Trên `9` ô `26–28/12`:
  - **`deepseek-v4-pro`:** trễ **`8/9`** (cửa sổ `22,35s–33,66s`); về kịp duy nhất **`26/12 MB`** (`10.472 ms`, `Alibaba`, `1.106` reasoning tokens).
  - **`deepseek-v4.1-flash`:** trễ **`1/9`** ở **`28/12 MN`** đúng lúc cửa sổ chờ co xuống ngắn nhất **`22,35s`** (trong khi `27/12 MB` mất `22.675 ms` vẫn kịp nhờ cửa sổ `30,22s`).
- **Quyết định Đợt 1:** giữ nguyên `7` tệp lõi suốt `15` ngày; đề xuất đo độ trễ nền tách khỏi hạn chặn cutoff cho Đợt 2 (`SHADOW_V2.3`).

## 15. Phụ lục 28/12 21:45 VN — Kiểm toán giá trị thành phần (MT/MB 28/12 & ablation 9 ô), rút lại `0/76`, sổ Retrain, truy vết `hit_level='G8'` MB & đề cương đối chứng khóa trước

> **Phạm vi:** Kiểm toán **chỉ đọc** trên `9/45` ô (`26–28/12/2026`, Ngày `1–3/15`) — **`CHỈ MÔ TẢ / CHUA_DU_BANG_CHUNG (RM-04)`**. Giữ nguyên `7` tệp lõi `SHADOW_V2 v2.2`, chưa đổi prompt, lịch retrain hay cơ chế tổng hợp giữa Đợt 1.

### 15.1. Bảng ứng viên & trọng số trước/sau tổng hợp (`MT` và `MB` ngày `28/12/2026`)

- **Công thức thật (`shadow_v2_generator.py:585–745, 1015`):**
  - `SHADOW_BASE` (`TOTAL_SHADOW_NO_CS`): `6` vé đều trọng số `1.0` (`ridge` + `recency_base` + **`4` AI cốt lõi `priority_day1`**; `#1=1.00, #2=0.75`). **Nhóm `benchmark_5` (gồm `gpt-oss-120b`) có trọng số `0` trong tổng hợp.**
  - `SH_COMBO_SUPER`: cân bằng họ `50/50` (`1.0` AI cốt lõi + `0.65` `ridge` + `0.35` `recency_base`). `TOTAL_SHADOW_WITH_CS`: `SHADOW_BASE + 0.5 × SH_COMBO_SUPER`.

**`MT 28/12` (`31` đuôi phân biệt — `SHADOW_BASE=['52','03']`, `SH_ML_ONLY=['03','95']`, `SH_COMBO_SUPER=['52','03']`):**

| Hạng | Ứng viên | Trúng? | Điểm `SHADOW_BASE` | Chi tiết cộng phiếu | Điểm `SH_COMBO_SUPER` (`50/50`) | Điểm `SH_ML_ONLY` |
|---|---|---|---|---|---|---|
| `1` | **`52`** | không | **`4.75`** | `recency:#2(0.75)` + `4/4` AI core `#1(4.00)` | `1.2625` | `0.75` |
| `2` | **`03`** | **CÓ** | **`4.00`** | `recency:#1(1.00)` + `4/4` AI core `#2(3.00)` | `1.1000` | `1.00` |
| `3` | **`95`** | **CÓ** | **`1.00`** | `ridge:#1(1.00)` | `0.6500` | `1.00` |
| `4` | **`90`** | không | **`0.75`** | `ridge:#2(0.75)` | `0.4875` | `0.75` |

*`4/4` AI cốt lõi chọn giống hệt `['52','03']` đè `ridge ['95','90']` tỷ lệ **`4.75 : 1`**; `gpt-oss-120b` (`['26','56']`, trúng `2/2`) nằm ở `benchmark_5` nên trọng số `0`.*

**`MB 28/12` (`25` đuôi phân biệt — `SHADOW_BASE=['81','52']`, `SH_ML_ONLY=['81','97']`, `SH_COMBO_SUPER=['81','52']`):**

| Hạng | Ứng viên | Trúng? | Điểm `SHADOW_BASE` | Chi tiết cộng phiếu | Điểm `SH_COMBO_SUPER` (`50/50`) | Điểm `SH_ML_ONLY` |
|---|---|---|---|---|---|---|
| `1` | **`81`** | không | **`5.00`** | `recency:#1(1.00)` + `4/4` AI core `#1(4.00)` | `1.3500` | `1.00` |
| `2` | **`52`** | không | **`3.00`** | `4/4` AI core `#2(3.00)` | `0.7500` | `0.00` |
| `3` | **`97`** | không | **`1.00`** | `ridge:#1(1.00)` | `0.6500` | `1.00` |
| `4` | **`04`** | không | **`0.75`** | `ridge:#2(0.75)` | `0.4875` | `0.75` |
| `5` | **`08`** | không | **`0.75`** | `recency:#2(0.75)` | `0.2625` | `0.75` |

*Cả `SHADOW_BASE` lẫn `SH_ML_ONLY` lẫn `ridge` đều trượt `0/2` ở MB `28/12` — không thể nói chọn Ridge thì đã cứu được MB.*

### 15.2. Mức trùng lặp đồng thuận & Bảng tách thành phần (`ablation`) `9` ô vs ngẫu nhiên lý thuyết (`CHỈ MÔ TẢ`)

- **Trùng lặp (`9` ô `26–28/12`):** `4/4` AI core chọn cùng BT: **`8/9`** · AI `P0` đúng hạn chọn BT trùng `recency_base`: **`49/72` (`68,1%`)** · `SH_COMBO_SUPER == SHADOW_BASE`: **`4/9`** · `TOTAL_SHADOW_WITH_CS == SHADOW_BASE`: **`9/9`** · `Opus P0 == P1`: BT **`9/9`**, cặp **`7/9`**.

| Cấu hình (`26–28/12`, `CHUA_DU_BANG_CHUNG — RM-04`) | Đúng hạn / Dự kiến | **BT** | **`0/2`** | **`1/2`** | **`2/2`** | **ST `≥ 1/2`** |
|---|---|---|---|---|---|---|
| **Ngẫu nhiên lý thuyết (không hoàn lại, `RM-18`)** | *(kỳ vọng)* | **`3.29/9`** | `3.69` | `4.04` | `1.27` | **`5.31/9`** |
| `recency_base` (quy tắc đơn giản gần đây) | `9/9` | `4/9` | `3` | `6` | `0` | `6/9` |
| `ridge_only` | `9/9` | `3/9` | `4` | `5` | `0` | `5/9` |
| `SH_ML_ONLY` (`ridge + recency_base`) | `9/9` | `5/9` | `4` | `3` | `2` | `5/9` |
| `AI_only_4core` (bỏ ML) | `9/9` | `2/9` | `3` | `6` | `0` | `6/9` |
| `SH_AI_P0_ANCHOR` / `SH_AI_P1_ANCHOR` | `9/9` | `2/9` / `2/9` | `2` / `2` | `7` / `6` | `0` / `1` | `7/9` / `7/9` |
| `SH_COMBO_SUPER_50_50` | `9/9` | `2/9` | `4` | `5` | `0` | `5/9` |
| **`SHADOW_BASE` (hiện tại)** | `9/9` | **`2/9`** | `3` | `6` | `0` | **`6/9`** |
| `TOTAL_SHADOW_WITH_CS` | `9/9` | `2/9` | `3` | `6` | `0` | `6/9` |
| `SH_T_DIVERSE_SECOND` | `9/9` | `2/9` | `4` | `5` | `0` | `5/9` |
| `FINAL_paired_only` (ô đủ lock) | BT `8/9`, ST `6/9` | `1/8` | `1` | `5` | `0` | `5/6` |

*Mẫu `n=9` ô — chênh lệch `1–2` lượt nằm trong biến động ngẫu nhiên; **KHÔNG chọn cấu hình thắng từ bảng này**.*

### 15.3. Rút lại mẫu số AI Shadow `0/76` (`PRJ-RETRACTION-001` đủ `4` phần)

1. **Chỗ gốc:** mục `## 13.1` & `## 14.4` báo cáo này (`28/12/2026`).
2. **Nguyên văn câu sai:** `"0/76 (0%) lượt AI hợp lệ trên SHADOW_V2"`.
3. **Điều đúng (tái lập `9/9` tệp `v1.json`):** Tổng **`90` lượt dự kiến** (`81` `P0` + `9` `Opus P1`) → **`81` lượt `OK_LIVE_AI` đúng hạn** (`72` `P0` + `9` `P1`), **`9` lượt `LATE_AFTER_DEADLINE`** (`8` `deepseek-v4-pro` + `1` `deepseek-v4.1-flash`), **`0` lượt trả 1 số** ⇒ đúng là **`0/72` (`0%`) trên `P0` (`81` dự kiến)** hoặc **`0/81` (`0%`) trên `P0+P1` (`90` dự kiến)**. Con số `76` sai do trộn mẫu `P0` Ngày `1–2` (`49`) với `P0+P1` Ngày `3` (`27`).
4. **Quyết định dựa trên số sai:** **KHÔNG có quyết định Owner nào dựa trên `0/76`.**

### 15.4. Sổ Retrain có mốc dữ liệu & Kiểm toán luồng `hit_level='G8'` ở MB

- **Sổ Retrain `FINAL` (`4` Chủ Nhật gần nhất: `06/12`, `13/12`, `20/12`, `27/12 02:00:38–02:03:06`):**
  - Ở lượt học `27/12` (`12` model, `samples=2400` cây/meta & `100` LSTM): cả **`3/3` model cây/meta của `MB` đều có `auc < 0.50`** (`xgboost=0.4780`, `random-forest=0.4823`, `meta-learning=0.4915`); `MN` `0.5018–0.5103`; `MT` `0.5374–0.5588`; `LSTM` `0.5008–0.5100`.
  - **Khuyết thiếu schema:** bảng `training_history` **chưa lưu cột `data_cutoff_date` và `feature_set_version`**.
- **Sổ Retrain `SHADOW_V2` (`9` lượt `26–28/12`):** đủ `model_version`, `snapshot_exported_at`, `sealed_at`, `split_days=62/14/14`, `test_mse` (`MN ~0.242`, `MT ~0.227`, `MB ~0.183`), `reload_exact_match=True`.
- **Kiểm toán `hit_level='G8'` ở MB (bằng chứng DB thật + mã nguồn):**
  - DB `predictions` (`MB`): **`87` dòng lịch sử**, **`11` dòng `30` ngày gần nhất**, **`2` dòng riêng ngày `28/12`** (`random-forest id=39851`, `combo-super id=39855`) mang **`hit_level='G8'`**.
  - Có đi vào: **(1) UI / báo cáo** (`app.js:1871`, `user-view.js:493`, `main.py:7026..7197`); **(2) ~~Prompt AI `FINAL` khối `DH-1.0`~~ ⚠️ [ĐÍNH CHÍNH `RM-14` — xem mục `16.2`: đo trên hàm serve thật xác nhận `DH-1.0` ĐÃ TẮT ở production (`has_DH10=False` trên `MN/MT/MB` khi `LANE=all`); `hit_level='G8'` MB chỉ đi vào UI/API và nhánh legacy nếu tắt chế độ thuần ngữ cảnh]** (`gpt_analyzer.py:2680, 2701, 5088, 5111`). Không đi vào `rule_engine.py` (`mined_rule_eval.py` đọc tên giải gốc từ `prizes_json`) hay retrain ML.
  - **Kết luận:** sửa nhãn hiển thị trên dashboard **CHƯA ĐỦ để đóng**; cần phiếu vá backend riêng sau Đợt 1.

### 15.5. Đề cương đối chứng khóa TRƯỚC cho Ngày `4–15/15` (`29/12 → 09/01/2027`)

- **AI/Prompt (`F-PROMPT` · `S-PROMPT`):** so `P0` vs `P1` trên cùng `Opus`, cùng snapshot/ngân sách; tách đúng hạn, `1/2` số, định dạng, lặp lại và số trúng; kiểm tách `gpt_analyzer.py:5088, 5111`. Hạn: `10–12/01/2027`.
- **ML/Retrain (`F-ML` · `S-ML`):** kiểm định cuốn chiếu (`≤ D-1 → D`): không retrain / tuần / tháng, tách trước/sau xổ từng miền; bổ sung `data_cutoff_date` & `feature_set_version` ở phiếu riêng sau `09/01/2027`.
- **Tổng hợp (`F-TOTAL` · `S-TOTALVAR`) & Độ tin cậy (`S-EVAL1`):** so đủ `ngẫu nhiên · recency_base · ridge · SH_ML_ONLY · AI-only · 50/50 · SHADOW_BASE · WITH_CS · DIVERSE_2` trên trọn `45` ô; báo cả mẫu dự kiến lẫn mẫu hợp lệ + CI; kết thúc chốt `1/3` nhãn (`CÓ CẢI THIỆN` / `KHÔNG THẤY CẢI THIỆN` / `CHƯA ĐỦ BẰNG CHỨNG`). **Nếu phức tạp không vượt nhất quán phương án đơn giản ⇒ khuyến nghị giữ phương án đơn giản.** Giữ nguyên lịch vận hành đêm `28/12` (`F-BT` + chốt `29/12` hay `30/12` cho `S-DASH`) và mọi mốc `D0/D+1/D+3/D+7`.

## 16. Phụ lục 28/12 22:10 VN — Bản đồ `FINAL` đang chạy thật, đếm tầng Prompt tái dựng production, `3` ca ưu tiên & Ma trận kế thừa `FINAL → Shadow → Phúc / Hermes`

> **Trạng thái:** **`ĐÃ DỰNG ĐỦ 3 SẢN PHẨM ĐỐI SOÁT — CHƯA CHỐT "ĐÃ KIỂM TOÁN ĐẦY ĐỦ"`** (còn thiếu rà chéo độc lập, payload HTTP lịch sử nguyên văn của `FINAL` và trọn `45` ô cuối đợt). Xác minh từ cấu hình production, `24` job lịch thật, journal `28/12`, DB chỉ đọc và gọi thẳng hàm đang serve (`RM-10` / `RM-14`).

### 16.1. Bản đồ "`FINAL` đang chạy thật" (`24` job, `4` ML học thật, `4` lớp tổng hợp, `3` AI core)

- **Biến môi trường đang bật:** `LLM_CONTEXT_ONLY_V2_LANE=all` (`SP-5.0`, `RR-18.0`, `CTX-20.0`, `PB-22.0`).
- **`24` job APScheduler đang bật:** `04:40` bù đài · `05:00` ML (`7` phiếu × `3` miền) · `05:15` AI MN · `15:40/16:55/17:55` T-chốt bundle · `16:30/17:30/18:30` cào + xác minh + rerun MB (`16:39`, `17:30`) · `16:42/17:42` AI MT/MB · `17:05/18:05/19:05/19:40` bù đài · `17:55` MB Watchdog · `Sun 02:00` Auto Retrain · `16:50/17:45/18:45` + `20:00/20:20` Eval · `15m` heartbeat / `+120s` startup recovery.
- **Đội hình ML & tổng hợp (`8` tên + `final_bundles`):**

| # | Tên phát phiếu | Trạng thái | Loại / Mã nguồn thật | Feature / Artifact / Quy tắc |
|---|---|---|---|---|
| 1 | `meta-learning` | `ĐANG CHẠY` → vào `FINAL` | Học thật (`LightGBM`, `meta_learner.py`) | **`28` `FEATURE_COLS`**, `samples=2400`, `meta_learner_{R}.pkl` (`27/12`, `MB AUC=0.4915`) |
| 2 | `xgboost` | `ĐANG CHẠY` → vào `FINAL` | Học thật (`XGBClassifier`, `ml_models.py`) | **Cùng `28` `FEATURE_COLS`**, `samples=2400`, `xgboost_{R}.joblib` (`27/12`, `MB AUC=0.4780`) |
| 3 | `random-forest` | `ĐANG CHẠY` → vào `FINAL` | Học thật (`RandomForestClassifier`, `ml_models.py`) | **Cùng `28` `FEATURE_COLS`**, `samples=2400`, `random-forest_{R}.joblib` (`27/12`, `MB AUC=0.4823`) |
| 4 | `lstm` | `ĐANG CHẠY` → vào `FINAL` | Học thật (`PyTorch TailLSTM+SelfAttention`) | `samples=100`, `lstm_{R}.pt` (`27/12`, `MB val_loss=0.2661, epoch=1`), boost cross-region `+0.05`, fallback `LOW → top-10` |
| 5 | `smart-ensemble` | `ĐANG CHẠY` → vào `FINAL` | Tổng hợp ĐỘNG (`scheduler.py:3104–3196`, *không phải `ensemble_predict.py`*) | Chọn **động Top-2 theo `bt_rate` `30` ngày** (`V16.5`, không cố định `Meta+LSTM`; `28/12`: `MN meta+lstm`, `MT lstm+rf`, `MB lstm+xgb`); khóa phá hòa `(rank_a+rank_b, min, num)` + WR interleave |
| 6 | `smart-ml` | `ĐANG CHẠY` → vào `FINAL` | Tổng hợp (`scheduler.py:3435–3444`) | Giao nhau `XGBoost (top 10) + Random Forest (top 10)`, ưu tiên overlap |
| 7 | **`combo-no-token`** | `ĐANG CHẠY` nhưng **`EVAL-ONLY` (bị lọc khỏi `FINAL`)** | Tổng hợp (`scheduler.py:3768–3775`) | Cả `4` ML + cross-region boost; bị loại theo `V17.18 / V11093` (`11 raw → 10 output-eligible`) |
| 8 | `combo-super` | `ĐANG CHẠY` → vào `FINAL` | Tổng hợp AI+ML (`combo_super.py` V6.0 Unified Top-3) | BT `2×7d + 30d`; `MN 28/12`: `meta+lstm+gpt-oss`; `MB 28/12`: `rf+gpt-oss+gemini` |
| 9 | `final_bundles` | `ĐANG CHẠY` (đầu ra chính) | `main.py:9828` (`v1_aggregated_top1`) | `10` phiếu eligible; `WR × strength × verdict × position` (`30d` BT rate) |

- **Đội hình AI:** `ĐANG CHẠY (3)` = `claude-opus-4-6`, `gemini-2.5-flash`, `gpt-oss-120b`; `ĐÃ TẮT / QUARANTINED` = `gpt-5-mini`, `gpt-5.4`, `deepseek-reasoner`, `gemini-2.5-pro`.
- **Tách `3` việc:** train artifact (`27/12 02:00–02:03`) ≠ đổi artifact (`0` lần ngày `28/12`) ≠ chạy lại dự đoán (`MB 28/12` rerun `16:39` `fresh_tails=3` & `17:30` `fresh_tails=2` trên cùng artifact `27/12`).

### 16.1b. Bổ sung chi tiết `2A`: nhãn học, chia train/test, không có cổng từ chối retrain, tie-break/cờ thật & module `KHÔNG CHẠY`

- **Nhãn học & cửa sổ train (`4` model học thật):**
  - Nhãn nhị phân `hit ∈ {0, 1}` (đuôi `00–99` có về ở bất kỳ giải nào của miền đích ngày đích hay không).
  - `meta-learning` (`LightGBM`, fallback `LogisticRegression`), `xgboost`, `random-forest`: `DAYS_BACK=300` ngày lịch (`28` `FEATURE_COLS`, `samples=2400`), chia theo thời gian **`80/20`** (không xáo trộn), `StandardScaler` fit chỉ trên `X_train`, trọng số thời gian, dùng tham số Optuna nếu có.
  - `lstm` (`PyTorch BiLSTM + SelfAttention`, `FocalBCELoss γ=2`, `Mixup α=0.3`, `LabelSmoothing 0.05`, `Temperature 1.5`): tối đa `2200` bản ghi gần nhất (`SEQ_LEN=30` + `28` đặc trưng `tinh_meta_lstm` từ `V11222`), chia theo thời gian **`80/20`** (*lưu ý `test` kiêm tập `val` cho early stopping `patience=15`, chính là lý do `ML-T4` đề xuất tách `70/15/15`*).
- **Cổng từ chối chất lượng retrain (phát hiện quan trọng):** **KHÔNG có** — cả `meta_learner.py:196`, `ml_models.py`, và `lstm_model.py:216` đều **ghi đè vô điều kiện** khi không có lỗi ngoại lệ (kể cả khi `MB 27/12` `3/3` cây/meta `AUC < 0.50`: `0.4780 / 0.4823 / 0.4915`). Chỉ có checkpoint dự phòng fail-closed trước train (`28` tệp) và cảnh báo log tụt AUC.
- **Đính chính `smart-ensemble` (`RM-10` / `RM-14`):** thực tế chọn **động Top-2 theo `bt_rate` `30d`** (`V16.5`, fallback WR `14d` nếu `<5` mẫu, fallback `meta+lstm` nếu lỗi) — ngày `28/12`: `MN meta+lstm` (`56.7%/50.0%`), `MT lstm+rf` (`43.3%/43.3%`), `MB lstm+xgb` (`23.3%/23.3%`); khóa phá hòa overlap `(rank_a+rank_b, min, num)`, còn lại xen kẽ WR (`|wr_a−wr_b| > 15%` dominant).
- **Công thức, bộ lọc & cờ thật các lớp tổng hợp (`28/12`):**
  - `smart-ml`: cố định `XGB + RF`, cùng khóa phá hòa & WR interleave (`15%`).
  - `combo-no-token` (`EVAL-ONLY`, bị lọc `11→10`): `4` ML, trọng số WR thích nghi `[0.5, 1.5]` × `1/(1+0.15*rank)`, Cross-Region boost TẮT (`V6.4`), `MINED_RULES_MODE='off'`, cắt `score/top < 0.20`, ép đa dạng nếu cùng `1` model.
  - `combo-super` (`V6.0 Unified Top-3`): `4` ML + `3` AI, top-3 theo BT `2×7d+30d` (`≥5` mẫu xếp trước), `P1 rules` đã gỡ (`V11222`), `MINED_RULES_MODE='off'`, sắp `(-score, -n_voters, -ml_prob)`, Hot/Cold post-filter, cắt `SCORE_GAP_THRESHOLD=0.40`.
  - `final_bundles` (`v1_aggregated_top1`): `10` model eligible; **BT Gate** (`MN 15%/30%`, `MT 14%/28%`, **`MB 0/0` TẮT** theo `QD-087`); **PP-1** (`0.85` ở `MN/MB`, **TẮT `1.0` ở `MT`**); **PP-5 `ENABLE_FAMILY_BONUS=False`**; **3 cờ override cũ LIVE = `False`** (`_V10767`, `_V10789`, `_V10790`); sắp cuối `key=lambda x: -x[1]` (chưa có tie-breaker thứ hai tường minh).
- **Module/cơ chế `KHÔNG CHẠY` ở đường dự đoán production:** `ensemble_predict.py` (`0` ref), `advanced_modes.py` (`0` ref), `stat_weight_optimizer.py` (`0` ref), `optuna_tune.py` (chỉ tra tham số khi train), `rule_engine.py` & `mined_rule_eval.py` (`MINED_RULES_MODE='off'`), và `3` cờ `_v10767/_v10789/_v10790` (`False`).

### 16.2. Đếm tầng Prompt tái dựng production (`RM-14`) & `3` ca ưu tiên

> *Nhãn: **`TÁI DỰNG TỪ CODE/CẤU HÌNH PRODUCTION — CHƯA XÁC MINH PAYLOAD LỊCH SỬ NGUYÊN VĂN`** (`ctx_pack` khớp từng ký tự log thật: `MN 585ch`, `MB 692ch`).*

- **Độ dài `SYS + USER` (`PB-22.0`, `LANE=all`):** `MN = 16.800 ch` (`SYS 5.866 + body 5.814 + ctx 585 + RR 4.533`) · `MT = 17.038 ch` (`body 6.052 + ctx 585`) · `MB = 17.101 ch` (`body 6.008 + ctx 692`).
- **Tách `3` nhóm tầng:** **(a) `4` khối LUÔN GỬI** (`SP-5.0` `5.866ch` · `USER BODY` `9` đề mục · `CTX-20.0` `585/692ch` · `RR-18.0` `4.533ch`, `14` điều); **(b) `9` khối CŨ ĐÃ TẮT** (`[THỐNG KÊ]`, `Phase 11`, `12`, `14A`, `15a`, `15b`, `16`, `20`, và **`DH-1.0` `has_DH10=False` trên `MN/MT/MB`**); **(c) Có điều kiện / fallback** (cảnh báo MB `1` đài `+107ch`; `PHASE_FIRST` `28/12` tắt; retry `28/12` = `0`).
- **3 ca ưu tiên:**
  1. **`Opus` trả `1` số `3/3` miền `28/12`:** thủ phạm thật ĐANG BẬT là **`CTX-20.0`** (*"Không có evidence độc lập → chỉ chốt 1 số chính"*) + **`RR-18.0` Điều `10` & `13`** (`:816–817, 853–869, 885`) — không phải `DH-1.0 :5111`, không phải parser rơi số.
  2. **`MB 28/12` rerun `17:30`:** cùng artifact `27/12` (`0` retrain); thêm `MT 28/12` (`fresh_tails=2`: `97, 26`) tạo cross-region boost `+0.05` trong LSTM → `bundle id=1518` chốt `99–26`.
  3. **`G8 → DH-1.0` MB (đính chính `RM-14` cho `## 15.4`):** ở production `LANE=all`, **`DH-1.0` đã tắt** (`has_DH10=False`). Đo SQL giả định nếu bật nhánh legacy: `14` ngày gần nhất (`165` dòng MB) `win_g8 = 0` (`dh_with_g8=5` vs `dh_without_g8=5`, **`0%` đổi**); toàn lịch sử (`6.157` dòng MB) `win_g8=3 / partial_g8=84` (`324` vs `321`). Vẫn giữ việc vá backend riêng vì `hit_level='G8'` MB (`87` dòng lịch sử) vẫn đi vào UI & API.

### 16.2b. Bổ sung chi tiết `2B`: đủ `5` nhóm câu hỏi Prompt & `3` lượt ví dụ thật ngày `28/12`

- Cả `3` AI đang bật nhận **cùng `1` cấu trúc prompt** (`SP-5.0 → USER BODY → CTX-20.0 → RR-18.0`); chỉ khác đường gọi provider & retry/fallback kỹ thuật (OpenRouter có multi-stage `json_mode`/`temp` fallback + backoff `429`).
- **5 nhóm kiểm (`2B`):** (1) *Chỉ dẫn & ưu tiên:* `RR-18.0` nằm cuối nên chi phối mạnh nhất; cả `CTX-20.0` và `RR-18.0 §10 & §13` đều ưu tiên `1 số mạnh >>> 2 số trung bình`; (2) *Dữ liệu & ngữ cảnh:* có dùng kết quả cùng ngày miền trước cho miền sau (`MN→MT`, `MN+MT→MB`), `Phase 17` (`3` kỳ MN/MT, `1` kỳ MB), `V2.4 Phase 3` (đã bỏ `top=`); (3) *Quy tắc soi cầu & ứng viên:* **KHÔNG** đưa `rule_engine`, `ML`, `9` khối cũ hay `DH-1.0`; (4) *Lọc, rút gọn & fallback:* cảnh báo `MB = 1 đài` (`+107ch`), `PHASE_FIRST` tắt (`28/12`), scheduler `attempt 1/2` (**`0` lần AI retry/fallback ngày `28/12`**); (5) *Đầu ra & hậu xử lý:* parser (`gpt_analyzer.py:6544–6570`) list → nested `prediction.*` → flat (`[-2:].zfill(2)`, giữ `1` số khi `secondary_number` là `null`/`""`, không bịa số phụ) → `final_bundles` (`10` eligible & qua `BT Gate`).
- **`3` lượt ví dụ thật ngày `28/12` (đọc sau xổ):**
  1. *Bình thường (`2` số):* `MN` `gemini-2.5-flash` (`auto_daily`, `attempt 1`, `6.102ch`) → `["79", "40"]`, `CHOT_HA`, `strength=7.1` → `bundle 1514` (`79` `#4`, `40` `#5`; `PARTIAL`, trúng `79`).
  2. *Chốt `1` số:* `MB` `claude-opus-4-6` (`ai_chain`, `attempt 1`, `7.178ch`) → JSON gốc `secondary_number: null` → parser giữ `["89"]`, `CHOT_1_SO`, `strength=6.0` → `bundle 1518` (`89` `#7`; `LOSE`).
  3. *`rerun` & `fallback`:* `MB 17:30` `rerun_post_mt` (`0` AI fallback; có **`LSTM` fallback thật**): `lstm` (`pre=["83","51"] → ["97","26"]`, `adaptive_mode="fallback"`, `LOW -4.7% → top-10`, cùng artifact `27/12` + boost `+0.05` từ `MT 97,26`) & `smart-ensemble` (`cap_ml=["lstm","xgboost"]`, `pre=["70","83"] → ["07","97"]`, `overlap=["07"]`) → `bundle 1518` (`model_count=10`, `is_fallback=0`, chốt `99–26`, `BT WIN`, `ST 1/2`).

### 16.3. Ma trận kế thừa `FINAL → Shadow v2.2 → Nguồn Phúc / Hermes` (`6` cột)

| Thành phần | `FINAL` chạy gì | Nguồn gốc | `Shadow v2.2` dùng gì | Trạng thái | Lý do / Bằng chứng |
|---|---|---|---|---|---|
| Luật đài MN Thứ Ba loại `Bến Tre` | Chưa cài (`F-BT`) | **Nguồn Phúc** | `ma_tran_mien_thu_dai_v1.json` | **`KẾ THỪA`** | Khóa cứng đầu vào; chờ kỳ Thứ Ba live `29/12` |
| Kỷ luật `2` số khác nhau, cấm đảo/±1 | Cho phép `1` số (`7/27`) | **Nguồn Phúc** | `SH_P1_PHUC_DISCIPLINE` (`Opus`) | **`SỬA / THỬ RIÊNG`** | `0/72 P0` & `0/81 P0+P1` trả 1 số |
| Top-8 & đường hầm cược Phúc | Không | **Nguồn Phúc** | Không | **`BỎ`** | Hồi cứu `108/300 < 110/300`; cấm tự cược `20/12` |
| `write-once` tách trước/sau `TOTAL` | Ghi đè `updated_at` (`L6`) | **Hermes** | `O_CREAT\|O_EXCL`, attest ngoài máy | **`KẾ THỪA`** | `9/9` ô, `45/45` tệp khớp SHA-256 |
| Cổng cấu trúc chữ số giải | `539c v3` (+`F-539a`) | **Hermes** | `CHO_KET_QUA (30)` | **`KẾ THỪA`** | Chặn chấm non khi thiếu/lỗi nguồn |
| `TOTAL` D/E, 14d, JEV | Không | **Hermes** | Không | **`BỎ`** | `100–105/300 < 110/300`; **chạy máy Hermes ≠ kế thừa thuật toán Hermes** |
| Dữ liệu cùng ngày (`MN→MT`, `MN+MT→MB`) | `rerun` + boost `+0.05` + prompt | **`FINAL`** | `cross7` (`0.20` trong `rank_base`) | **`SỬA`** | Cùng quyền nguồn, khác cách sử dụng |
| Prompt `PB-22.0` (`16.8–17.1k ch`) | Đang chạy | **`FINAL`** | `SH_P0` (`1.2k ch` + `top12` sẵn) | **`THAY`** | `4/4` AI đồng thuận BT `8/9` |
| `4` ML học thật (`28` features) | Đang chạy (`MB AUC<0.50`) | **`FINAL`** | `Ridge` (`8` feat) + `recency_base` | **`THAY` (`CHƯA TÍCH HỢP`)** | AUC và MSE không so trực tiếp |
| `smart-ensemble`, `smart-ml`, `combo-super` V6.0 | `10` phiếu `v1_aggregated_top1` | **`FINAL`** | `SHADOW_BASE` (`6` vé đều) + `50/50` | **`THAY`** | `CS==SB` `4/9`; `WITH_CS==SB` `9/9` |
| `VAR_FAM_CAP` & `VAR_MB_KEEP_BT_ALT_ST` | Chưa áp | Nguồn khác | Ngoài `7` tệp lõi | **`CHƯA TÍCH HỢP`** | Đánh giá cuối đợt `S-TOTALVAR` |
| `hit_level='G8'` MB | `87` dòng lịch sử | **`FINAL`** | Chấm thẳng từ `prizes_json` | **`BỎ`** | Giữ phiếu vá backend riêng cho `FINAL` |

*(Hai ca truy vết trọn dòng `MN 28/12` và `MB 28/12` chi tiết nằm ở mục `3.1` hồ sơ nội bộ.)*


## 17. Phụ lục 28/12 22:32 VN — Kế hoạch làm lại Tuyến `A–B–C`, `3` đầu việc ưu tiên (`F-ML` cổng retrain, mổ xẻ `MB 99–26`, đối chứng `9` ô) & Phiếu duyệt sandbox AI `2–3` tuần

> **Trạng thái:** **`ĐÃ HOÀN TẤT BẢN SAO & ĐỀ CƯƠNG — CHƯA GỌI AI TRẢ PHÍ, CHƯA ĐỔI FINAL, GIỮ NGUYÊN 7 TỆP LÕI SHADOW V2.2`**. Giữ `SHADOW_V2 v2.2` ở vai trò **đo và đối chứng (Tuyến B)**, không nâng lên `FINAL`.

### 17.1. Kiến trúc `3` tuyến (`A — B — C`)

- **Tuyến A (`FINAL` đối chứng):** tái hiện đúng `10` phiếu `output-eligible` (`v1_aggregated_top1`) — khớp **`9/9` BT & `9/9` lô-2** của `26–28/12` *(ghi rõ phần chưa tái dựng: payload HTTP lịch sử AI và chênh cutoff `FINAL` vs `Shadow`)*.
- **Tuyến B (`Shadow v2.2`):** giữ nguyên `7` tệp lõi + lịch Đợt 1 (`9/45` ô `SCORED_OK`) để đo chi phí, độ trễ và độ lệch so với `FINAL`.
- **Tuyến C (`FINAL + đúng 1 yếu tố`):** đổi đúng `1` biến mỗi nhánh (`C-PROMPT`, `C-ML`, `C-TOTAL`, `C-PHUC`).

### 17.2. `F-ML` — Prototype cổng nhận/từ chối model sau retrain (`70/15/15`, bản sao dev)

- **Phạm vi:** chạy `100%` cục bộ trên bản sao dev (`200` ngày/miền, `2025-07-30..2026-02-14`, `0` ghi đè model thật, **`0` chạy huấn luyện trên máy chủ đang phục vụ**). Tách cứng `3` tập không chồng lấn: `train 70%` (`baseline_old 60%`) · `val_earlystop 15%` · `holdout_eval 15%` (`30` ngày cuối, `0` chồng lấn).
- **Chứng minh chặn `RM-15` (`4/4` ca giả lập đều chặn `KEEP_CURRENT`):** `constant_pred` · `nan_pred` · `inverted_auc_degraded` (`LL 1.161 > 0.542+0.005`) · `missing_feature_cols`.
- **Kết quả `9` cặp trên cùng `holdout_eval 30d`:** `3/9` **`CANDIDATE_ACCEPT`** (`MN rf`, `MT meta`, `MT rf`) · `2/9` **`CANDIDATE_REJECT_KEEP_CURRENT`** (`MN meta`: `AUC 0.5053→0.4933`; `MT xgb`: `BT@1 7/30→5/30`) · `4/9` **`INVESTIGATE_DRIFT_HOLD_PROMOTION`** (`MN xgb` và **cả `3/3` cây/meta `MB` đều `<0.50` ở cả cũ lẫn mới: `0.452–0.492`**).
- **`LSTM 70/15/15` (dẫn bằng chứng PyTorch thật đã kiểm trước đó):** `Train 56 / Val 12 / Test 12`, `scaler_leak_diff=0.0`, `auc=0.5226`, `val_loss=0.2648`.
- **Lưu ý phiên bản:** khi nạp kiểm chỉ đọc model cũ có cảnh báo lệch `scikit-learn 1.8.0 → 1.9.1`; cổng thật trên máy chủ bắt buộc khóa đúng phiên bản thư viện & đủ `10` trường sổ mốc dữ liệu (`data_cutoff_date`, `feature_set_version`, `split_boundaries`, `old/candidate sha256`, metrics cũ/mới, `decision`, `reasons`, `rollback_path`).

### 17.3. `F-PROMPT / F-TOTAL` — Mổ xẻ định lượng quyết định `MB 28/12`: `99–26`

- **Mắt xích dữ liệu → model:** `05:00` (chưa có KQ ngày) → `16:39` (`+MN 3 đuôi`) → `17:30` (`+MT 2 đuôi: 97, 26`, **không retrain**). **`XGBoost / Meta-Learning / Random Forest / Smart-ML` tự đổi sang `99` qua `cross_region_momentum`** (**KHÔNG** do boost `LSTM`); **boost `+0.05` của `LSTM`** chỉ đổi trực tiếp `lstm` (`97: 0.5035→0.5535`, `26: 0.4983→0.5483`, vẫn rơi `LOW -4.7% → top-10`) và lan sang `smart-ensemble` (`overlap=['07']`, `#2='97'`). `3` AI + `combo-super` chạy `1` lần lúc `17:30:45`; `combo-no-token` bị lọc (`11→10`).
- **Mắt xích điểm & kết luận phản thực (`bundle 1518`):**
  - **`99` (`#1`, `0.1417`, `BT WIN`):** `xgboost (0.0797) + meta-learning (0.0436) + smart-ml (0.0185)` — **`100%` họ cây/meta lặp cùng tín hiệu (`0%` AI, `0%` LSTM boost)**; dù cả `3` model đó đều `AUC < 0.50` ngày `27/12`.
  - **`26` (`#2`, `0.1000`, `LOSE`):** `lstm (0.0587) + gemini-2.5-flash (0.0413)` — nếu không có boost `LSTM`, `26` chỉ còn `0.0413` (**tụt xuống hạng `#10`**).
  - Các hạng tiếp: `97 (0.0854)`, `07 (0.0823)`, `58 (0.0801)`, `79 (0.0656)`, `89 (0.0618)`, `90 (0.0538)`, `83 (0.0475)`, `16 (0.0468)`.

### 17.4. `S-EVAL1 + F-TOTAL` — Đối chứng `9` ô `26–28/12`: Tuyến A vs B vs C-TOTAL *(chỉ mô tả, `RM-04`)*

- **Độ lệch trọng số phát hiện ở Tuyến A (`FINAL`):** **`ML_TREE_META` (`5` phiếu dẫn xuất cùng họ) đang chiếm `47.8%–68.3%` tổng điểm**, lấn át `AI_TOKEN` (`15.7%–37.2%`) và `ML_SEQ_COMBO` (`13.2%–19.4%`).
- **Biến thể cô lập `1` yếu tố (`C-TOTAL`):** giữ nguyên `100%` `10` phiếu `FINAL`, chỉ cân bằng tổng trọng số mỗi họ = **`1/3`**:

| Tuyến (`n=9`, **CHỈ MÔ TẢ — CHƯA CHỐT THẮNG**) | `BT` | `ST 0/2 · 1/2 · 2/2` | `ST ≥ 1/2` |
|---|---:|---:|---:|
| **A — `FINAL` đối chứng** (`9/9` khớp bundle) | `1/9` | `4 · 5 · 0` | `5/9` |
| **B — `Shadow v2.2` (`SHADOW_BASE`)** | `2/9` | `3 · 6 · 0` | `6/9` |
| **C — `FINAL + cân bằng 3 họ 1/3`** | `4/9` | `4 · 4 · 1` | `5/9` |

*(Ghi chú: so ghép cặp chính thức `A ↔ B` giữ nguyên mẫu số `8` BT / `6` ST đủ `lock`.)*

### 17.5. Phiếu trình duyệt `1` lần — Đợt gọi AI thật sandbox `2–3` tuần *(CHƯA CHẠY)*

1. **Model AI:** `3` model đang bật trên `FINAL` (`claude-opus-4-6`, `gemini-2.5-flash`, `gpt-oss-120b`), khóa phiên bản & timeout.
2. **Số lượt:** `14` ngày (`252` lượt = `14 × 3 × 3 × 2` nhánh prompt) hoặc `21` ngày (`378` lượt); lưu đủ prompt, raw JSON, độ trễ, lỗi, fallback và chi phí.
3. **Trần chi phí cứng:** ước tính `\$0,06–\$0,12/lượt`; **trần `\$30` (`2` tuần) / `\$45` (`3` tuần)**, tự ngắt ở `90%`.
4. **Dữ liệu gửi ra ngoài:** chỉ kết quả xổ số công khai `3` miền tại cutoff + prompt khóa; `0` bí mật/dữ liệu nội bộ; `0` ghi DB chính / web chính / lịch live.
5. **Ngày bắt đầu & đóng băng:** dự kiến `01–02/01/2027` (sau `F-BT` / `S-DASH` và tiền kiểm sandbox); đóng băng cấu hình suốt đợt.
6. **Chấm & dừng:** đo riêng `BT`, `ST (0/2 · 1/2 · 2/2)`, chất lượng số phụ, đúng hạn, ghép cặp; dừng ngay nếu chạm `90%` trần, lỗi/trễ `>15%` liên tiếp `2` ngày hoặc rò dữ liệu sau xổ; hết đợt bằng chứng yếu ⇒ báo **`CHƯA ĐỦ BẰNG CHỨNG`**.


## 18. Phụ lục 28/12 23:17 VN — Kết quả `F-BT` sau cài đã lọc, đối chiếu `S-DASH` `3` nhóm tệp, tách bảng `8 BT / 6 ST`, phương án trước retrain `03/01` & Phiếu sandbox `C-PROMPT v2`

> **Ba trạng thái tách riêng (không gộp):** **(1) `F-BT`:** `ĐÃ_TRIỂN_KHAI` (`28/12 22:50:14`, đạt `RM-16`) — **`29/12 kiểm D0`**, chưa ghi `D0 đạt`. **(2) `S-DASH`:** chốt lịch đêm `29/12 22:48–23:27 VN` — **chưa cài, chưa mở**. **(3) `A–B–C` & cổng retrain:** mới thử trên bản sao dev, chưa đổi `FINAL` / `7` tệp lõi `SHADOW_V2 v2.2`.

### 18.1. `F-BT` — Kết quả triển khai đã lọc (`28/12 22:50:14 VN`)

- Đạt toàn bộ tiền kiểm & `RM-16`: bản sao lưu đầy đủ trước cài, `py_compile` `7/7`, test hàm quy tắc (`MN T3`: `play=['Vũng Tàu','Bạc Liêu']`, `excl=['Bến Tre']`; kiểm soát âm tính `MN T4` & `MT T3`: `excl=[]`), dịch vụ ổn định (`/api/health 200` sau `7,04s`, **`0` Traceback**, **`24` việc lịch**, **`4/4` bảng khóa khớp `100%` số dòng/băm/schema**).
- **Trạng thái sổ:** **`29/12 kiểm D0`** (chưa ghi `D0 đạt`; chỉ tính `D+1/D+3/D+7` từ `D0` thực tế của kỳ MN Thứ Ba `29/12`).

### 18.2. `S-DASH v1.2` — Chốt ca `29/12 22:48–23:27 VN`, `3` nhóm tệp & `2` mốc nghiệm thu

- **Kiểm áp bản vá trên nền thật sau `F-BT`:** `git apply --check --ignore-space-change rc=0`, `stderr=""`.
- **`3` nhóm tệp đối chiếu:** **(1) Tệp kiểm nền:** `15` tệp (`main.py` + `14` HTML; `login.html` & `user-view.html` không sửa); **(2) Tệp bị sửa:** `13` tệp (`main.py` + `12` HTML thanh bên); **(3) Tệp tạo mới:** `1` tệp giao diện (`shadow-dashboard.html`) + `1` gói JSON riêng ngoài DB.
- **Tách `2` mốc nghiệm thu:** **Mốc 1 — Bàn giao truy cập** (Owner mở được `/admin/shadow` & `/admin/shadow/compare` trên điện thoại bằng `1` phiên admin) ≠ **Mốc 2 — Nghiệm thu dữ liệu** (xem kỳ cũ `26–28/12`, có gói thật cập nhật `29/12`, không mất lịch sử → mới chốt `D0` và đếm `D+1/D+3/D+7`).

### 18.3. Tách bảng `A–B–C` (`9` ô vs `8 BT / 6 ST`), chống rò `F-ML` & phương án trước retrain `03/01/2027`

- **Bảng ghép cặp hợp lệ (`8` BT / `6` ST đủ `lock`, *chỉ mô tả `RM-04`*, lưu ý chênh cutoff `FINAL` vs `Shadow`):**
  - `A — FINAL`: `BT 1/8`, `ST 0/2=1 · 1/2=5 · 2/2=0` (**`≥1/2 = 5/6`**)
  - `B — Shadow v2.2`: `BT 2/8`, `ST 0/2=2 · 1/2=4 · 2/2=0` (**`≥1/2 = 4/6`**)
  - `C — FINAL + cân bằng 3 họ 1/3`: `BT 3/8`, `ST 0/2=3 · 1/2=2 · 2/2=1` (**`≥1/2 = 3/6` — ST giảm so cả `A` và `B`**)
  - *(Tách riêng khỏi bảng mô tả đủ `9` ô ở `## 17.4`: khớp `9/9` là tái lập đầu ra của `A`, không phải xác nhận cả `9` ô đủ lock; **không** nâng `C`.)*
- **`F-ML` chống rò & khóa phiên bản:** `holdout_eval` (`30d` cuối) không dùng cho train, scaler, siêu tham số hay chỉnh ngưỡng của cả bản đối chứng lẫn ứng viên; **`3/9 CANDIDATE_ACCEPT` không phải quyền đưa model lên `FINAL`**. Khóa bộ phiên bản production thật: `python 3.10.12 · numpy 2.2.6 · pandas 2.3.3 · sklearn 1.7.2 · lightgbm 4.6.0 · xgboost 3.2.0 · joblib 1.5.3 · torch 2.11.0+cpu`.
- **Phương án trước kỳ retrain `03/01/2027 02:00 VN` *(không tự tắt lịch production)*:** **(1) Khuyến nghị:** giữ lịch + kiểm chỉ đọc `03/01 02:20` so checkpoint `28/28` tệp cũ vs bản mới `03/01` trên tập kiểm độc lập (phát hiện thoái hóa nặng ⇒ trình Owner phục hồi `< 60s` trước `05:00`); **(2) Dự phòng:** chỉ hoãn sạch bằng `patch_fu493_pause_caller.diff` vào đêm trống `30–31/12` nếu Owner duyệt riêng.

### 18.4. Phiếu sandbox `C-PROMPT v2` — Đã sửa toán học ngân sách (`14` ngày / trần `\$25`, *CHƯA DUYỆT*)

- **Phạm vi khóa chặt:** CHỈ đo `2` biến thể prompt (`P_FINAL_GOC` vs `P_C1_2SO_CO_DIEU_KIEN`) trên `3` AI thật (`14` ngày = **`252` lượt = `126` cặp = `84` lượt/model**).
- **Dự toán theo token thật `20–28/12` & giá OpenRouter:**
  - `claude-opus-4-6` (`\$5/\$25` per `1M`): TB `\$9,07` · mức cao `\$14,11` · +`20%` retry = **`\$16,93`**
  - `gemini-2.5-flash` (`\$0,30/\$2,50` per `1M`): TB `\$0,65` · mức cao `\$1,06` · +`20%` retry = **`\$1,27`**
  - `gpt-oss-120b` (`\$0,09/\$0,36` per `1M`, gồm reasoning): TB `\$0,32` · mức cao `\$0,46` · +`20%` retry = **`\$0,56`**
  - **Tổng `252` lượt:** TB `\$10,04` · mức cao `\$15,63` · +`20%` retry `\$18,76` · +`5,5%` phí = **`\$19,80`**.
- **Trần cứng & giữ chỗ theo cặp:** trần **`\$25,00`**, ngưỡng ngắt `90%` = **`\$22,50` > `\$19,80`** (khắc phục lỗi `\$30,24 > \$27` bản `v1`). Trước khi gọi bất kỳ cặp nào, giữ chỗ chi phí tối đa cả đôi (`\$0,36` Opus · `\$0,03` Gemini · `\$0,015` GPT-OSS); vượt `\$22,50` thì **không mở cặp mới**.
- **Xử lý mất cặp & kết luận:** `1` nhánh trễ/lỗi ⇒ loại cả đôi (`INCOMPLETE_PAIR_LATE_OR_ERROR`), luôn báo đủ mẫu dự kiến (`126` cặp / `252` lượt). Đo `3` thước chất lượng số phụ (`secondary_only_hit_rate`, `secondary_rescue_rate`, `net_bt/st_delta`). Cần **`>= 85%` cặp hoàn chỉnh (`>= 107/126`)**; không đủ ⇒ kết luận **`CHƯA ĐỦ BẰNG CHỨNG`**.


## 19. Phụ lục 28/12 23:28 VN — Khóa `Pilot C-PROMPT v2.1` (`14` ngày / `>=108/126` & `>=36/42` mỗi model), xác minh nạp checkpoint `18/18` trước `03/01` & chống rơi việc `29/12`

> **Trạng thái:** **`CHƯA DUYỆT CHI PHÍ PILOT · CHƯA CHẠY AI THẬT · CHƯA BÀN GIAO 2 LINK S-DASH`**. Khóa cứng **`14` ngày duy nhất** (không gia hạn vì thấy 1 phương án sắp thắng; kết quả *chưa thấy cải thiện / chưa đủ bằng chứng* vẫn là kết quả đáng tin).

### 19.1. Khóa tiêu chí `Pilot C-PROMPT v2.1` (`14` ngày · `252` lượt / `126` cặp · trần `\$25`)

- **Đính chính ngưỡng `>= 85%`:** **`ceil(0,85 × 126) = >= 108/126` cặp hoàn chỉnh** (sửa `107` ở `## 18.4` vì `107/126 = 84,92% < 85%`) **VÀ** **`>= 36/42` cặp hoàn chỉnh cho MỖI model** (`Opus`, `Gemini`, `GPT-OSS`). Luôn báo đủ `126` cặp dự kiến, số hoàn chỉnh, trễ/lỗi và lý do mất cặp. Tách **`ĐỦ DỮ LIỆU ĐỂ ĐỌC`** ≠ **`CÓ CẢI THIỆN`**.
- **Độc lập & chỉ số khóa trước:** **`42` kỳ miền-ngày độc lập (`14 × 3`)**, không coi `126` cặp là `126` kỳ độc lập; cùng snapshot trước cutoff, lưu `SHA-256` trước xổ. Đo **(1) giá trị số phụ** (`secondary_rescue_rate` + `secondary_only_hit_rate` vs nền đơn `b_region`); **(2) `BT guard`** (`net_bt_delta >= -2` cặp/model, không giảm `>2pp` tổng); **(3) `timeliness guard`** (`P_C1 >= 90%` đúng hạn, không kém `P_FINAL_GOC` quá `3pp`). Chỉ trả lời câu hỏi Prompt — không suy sang ML/trọng số/Shadow.
- **Trần chi phí thực tế (dự toán `\$19,80` không phải cam kết hoàn tất `252` lượt):** kiểm `spent_actual_usd + in_flight_reserved_usd + new_pair_max_reserve_usd <= \$22,50` (`90%` trần `\$25,00`) trước mỗi cặp; giữ chỗ cả đôi (`\$0,36` Opus · `\$0,03` Gemini · `\$0,015` GPT-OSS); giới hạn cứng **tối đa `1` retry kỹ thuật/lượt**. Chờ Owner duyệt đúng `1` dòng chi phí: `14 ngày, trần \$25, bắt đầu 01/01/2027 (hoặc 02/01/2027 nếu chưa xong tiền kiểm)`.

### 19.2. Xác minh checkpoint trước retrain Chủ Nhật `03/01/2027 02:00 VN`

- **Nhắc lại trung thực:** kiểm lúc `02:20` là kiểm **sau** khi job có thể đã ghi đè model, **không** phải cổng ngăn ghi đè.
- **Bằng chứng nạp thật (chỉ đọc, `28/12 23:27 VN`):** checkpoint `20261227_020000__pre_retrain` (`29` tệp) nạp sạch **`18/18` tệp model/scaler/LSTM trong `2,796s`** (`errors=0`, `0` cảnh báo lệch phiên bản) trên đúng môi trường production (`python 3.10.12 · sklearn 1.7.2 · lgbm 4.6.0 · xgb 3.2.0 · torch 2.11.0+cpu`). Phép so cũ/mới chạy `< 15s` trước `05:00`.
- **Ma trận thẩm quyền:** Agent **không tự tắt lịch retrain và không tự phục hồi**. Trình Owner quyết trước `31/12 20:00 VN` giữa: **(A — Khuyến nghị)** giữ lịch `03/01 02:00` + hậu kiểm `02:20` (chọn rõ: ủy quyền trước phục hồi tự động khi gặp lỗi cứng hay chờ lệnh tay trước `05:00`); hoặc **(B)** cài cờ hoãn sạch đêm `30–31/12`.

### 19.3. Chống rơi việc ngày `29/12`

- Hai lịch đã đặt (`29/12 19:05` kiểm tổng hợp và `29/12 22:48` cài có điều kiện `S-DASH v1.2`) **chỉ là lịch đã đặt, chưa phải kết quả**. Trước phiên Shadow `29/12`, chỉ đọc đối chiếu nhóm lịch gốc đủ `7` mốc, không tạo lịch trùng nếu giao diện ẩn. Giữ đủ **`D+1=29/12 · D+3=31/12 · D+7=04/01/2027`** cho `F-539a` & `S-DEV`, đủ `25` mã, `6` ngoại lệ và kiểm tra con `FU-545`/`FU-496`.


## 20. Phụ lục 28/12 23:44 VN — `3` chốt tiền kiểm `Pilot C-PROMPT v2.1` (`6/6` giả lập ĐẠT), Bản đồ hạ tầng code `FINAL` sau `F-BT` (`7` cột) & đối chiếu `18/28/29/32` tệp checkpoint

> **Trạng thái:** **`ĐÃ QUA TIỀN KIỂM GIẢ LẬP C-PROMPT v2.1 (6/6, $0) · CHƯA DUYỆT CHI PHÍ PILOT · CHƯA CHẠY AI THẬT · CHƯA BÀN GIAO 2 LINK S-DASH`**. Nhấn mạnh: **`25/25` là đủ mã trong sổ, `0/25` đã đóng hẳn.**

### 20.1. `3` chốt tiền kiểm `Pilot C-PROMPT v2.1` (`14` ngày · trần `\$25` · không gia hạn)

1. **Neo đúng gốc `FINAL` sau `F-BT`:** git nền `68f0ea6` + `F-539a` + `F-BT` (`28/12 22:50:14`, `29/12 kiểm D0`), `LANE=all` (`PB-22.0`). Lưu nguyên văn prompt gửi trong sandbox; **`P_C1` CHỈ khác `P_FINAL_GOC` ở đúng `1` điều khoản chốt số phụ**. Phần gốc tái dựng từ code ghi đúng là **tái dựng**.
2. **Khóa cách chấm `2` mẫu số số phụ:** tách `BT`, `ST 0/2 · 1/2 · 2/2`, số phụ trúng khi số chính trượt, số phụ bỏ trống; báo **cả tỷ lệ trên toàn bộ cặp hợp lệ VÀ tỷ lệ khi có số phụ** để ép 2 số không tự hóa thành "cải thiện". Đài chỉ truy vết trúng ở đâu, **không** nhân thành mẫu độc lập.
3. **Chạy thử cổng ngân sách/cặp bằng dữ liệu giả (`6/6` ĐẠT, `0` API call, `\$0`) & tách khỏi máy Hermes (`15/01`):**
   - `ca1_normal_126_pairs`: đủ `126` cặp (`252` lượt), `0` nửa cặp, `< \$22,50`.
   - `ca2_hard_stop_22_50_with_inflight_and_fee`: ngắt cứng tại `spent + in_flight + pair_reserve > \$22,50` (tính cả `5,5%` phí), `0` nửa cặp.
   - `ca3_retry_cap_max_1`: chặn cứng `1` retry kỹ thuật/lượt (tối đa `2` HTTP call), tính đủ phí cả lần lỗi.
   - `ca4_incomplete_pair_kept_in_denominator`: giữ nguyên cặp trễ/lỗi (`INCOMPLETE_PAIR_LATE_OR_ERROR`) trong mẫu số vận hành `126` cặp.
   - `ca5_sample_gate_108_and_36_per_model`: `107/126 → FAIL`; `108/126` nhưng `Opus=35/42 → FAIL`; `108/126` & cả `3` model `>= 36/42 → PASS` (*đủ để đọc, không suy là thắng*).
   - `ca6_secondary_dual_denominator`: chứng minh thêm số phụ sai khiến tỷ lệ có điều kiện giảm `0,50 → 0,25` trong khi tỷ lệ tổng giữ nguyên `0,25`.
   - **Hạ tầng độc lập trước hạn VPS `15/01/2027`:** toàn bộ pilot `C-PROMPT v2.1` chạy & lưu trên máy dev + bản sao ngoài riêng, **`0` phụ thuộc máy Hermes `15/01`** (kể cả khi bắt đầu `02/01`).

### 20.2. Bản đồ hạ tầng code `FINAL` `7` cột tách `TRƯỚC F-BT` vs `SAU F-BT`

- Đã lập đầy đủ `12` hàng × `7` cột (`code/cờ → dữ liệu & cutoff → phương pháp/tầng prompt → vào chốt hay chỉ chấm thử → Shadow giữ/sửa/thay/bỏ → nguồn gốc FINAL/Phúc/Hermes → bằng chứng & đối chứng`).
- Tách rõ **`TRƯỚC F-BT`** (gộp Bến Tre T3 MN) vs **`SAU F-BT 28/12 22:50:14`** (loại Bến Tre khỏi dự đoán/ML/chấm, giữ thô KQ gốc; **`29/12 kiểm D0`**).
- Xác nhận lại ranh giới: `Pilot C-PROMPT v2.1` **chỉ** kiểm `1` điều khoản prompt — chưa kiểm việc thay `4` model ML bằng `Ridge`/`recency`, thay cách tổng hợp phiếu, hay giá trị riêng của từng quy tắc Phúc/Hermes.

### 20.3. Đối chiếu `18 / 28 / 29 / 32` tệp checkpoint vs live trước retrain `03/01/2027 02:00`

| Mức đếm | Số lượng | Thành phần chính xác |
|---|---:|---|
| **Tệp artifact nạp RAM** | **`18` tệp** | `3` meta `.pkl` + `3` xgb `.joblib` + `3` xgb scaler + `3` rf `.joblib` + `3` rf scaler + `3` lstm `.pt` (`18/18` nạp sạch `2,796s`, `0` lỗi) |
| **Bản sao từ thư mục model** | **`28` tệp** | `18` artifact + `9` `*_metrics.json` + `1` nhật ký huấn luyện JSON |
| **Tổng tệp trong checkpoint `27/12`** | **`29` tệp** | `28` tệp sao chép + `1` `_MANIFEST.json` |
| **Tổng tệp thư mục model live (`27/12`)** | **`32` tệp** | `28` tệp trên + `3` `meta_learner_*.pkl.bak` + `1` `.last_optimizer_run` |

- **Lưu ý:** `pre_retrain` `27/12` chỉ chứng minh **khả năng đọc artifact**, không mặc nhiên là bộ quay về `03/01`. Trước `03/01 02:00` phải chụp checkpoint mới từ đúng bộ đang phục vụ + diễn tập khôi phục kèm kiểm dự đoán; ưu tiên trình Owner **A2** (hậu kiểm + phục hồi theo lệnh tay có người trực & manifest/diễn tập) hoặc **B** (hoãn riêng đêm `30–31/12`) trước **`31/12 20:00 VN`**. Không tự tắt lịch hay tự phục hồi.

---

## 21. Phụ lục 29/12 00:01 VN — Duyệt chi phí & tiền kiểm chương trình gọi API thật `C-PROMPT v2.1` (`8/8`, `\$0`), diễn tập khôi phục + dự đoán `12/12` `F-ML`, kiểm toán tái hiện `Tuyến A` `6` chặng & tách hạn `S-EVAL1`

### 21.1. `Pilot C-PROMPT v2.1` — Trạng thái mới & tách hạn

- **Trạng thái ghi sổ:** **`ĐÃ DUYỆT CHI PHÍ — ĐÃ QUA TIỀN KIỂM CHƯƠNG TRÌNH GỌI API THẬT (8/8, \$0) — CHỜ MỐC MỞ 01/01 HOẶC 02/01/2027 (CHƯA CHẠY AI THẬT)`**. *Đã duyệt chi phí không đồng nghĩa đã chạy.*
- **Ràng buộc đã khóa:** `14` ngày duy nhất, `3` model (`claude-opus-4-6`, `gemini-2.5-flash`, `gpt-oss-120b`), tối đa `126` cặp / `252` lượt, trần cứng `\$25`, ngắt thực tế `\$22,50` (`spent + in_flight + pair_reserve + 5,5%` phí + retry), **`0` tự gia hạn**, **nạp tiền tự động không nâng trần**, **`0` mở nửa cặp**, **`COST_UNKNOWN_FAIL_CLOSED`** (thiếu thông tin chi phí ⇒ dừng mở cặp mới).
- **Kết quả tiền kiểm trên CHÍNH chương trình sẽ gọi API (`chay_pilot_c_prompt_v2_1.py --mode preflight-dry-run`, `sha16=d49b853981b6388f`, `0` gọi API thật, `\$0`, `0` nửa cặp):** **`8/8` ĐẠT**:
  - `G1` Khóa diff đúng `1` điều khoản số phụ (trích AST `PB-22.0`, chặn sửa lén system prompt) · `G2` Trần `\$22,50` tính `in_flight`, bỏ qua `auto_topup_enabled=True`, chặn mở nửa cặp, lưu trạng thái bền vững trên đĩa · `G3` `COST_UNKNOWN_FAIL_CLOSED` · `G4` Tối đa `1` retry/lượt + cộng chi phí mọi attempt · `G5` `1` nhánh trễ/lỗi ⇒ gắn `INCOMPLETE_PAIR_LATE_OR_ERROR`, giữ mẫu số · `G6` Ghi bất biến `O_CREAT|O_EXCL` đủ nguyên văn prompt, model ID nhận về, provider, mã băm snapshot & biên nhận (`0` phụ thuộc máy ngoài sắp hết hạn `15/01`) · `G7` Cổng mẫu `>= 108/126` tổng & `>= 36/42` mỗi model · `G8` Chấm `2` mẫu số số phụ & `3` nhãn kết luận (`CO_CAI_THIEN` / `KHONG_THAY_CAI_THIEN` / `CHUA_DU_BANG_CHUNG`).
- **Tách rạch ròi `2` mốc hạn (không gộp):**
  - **Tổng kết Đợt 1 Shadow `15` ngày (`S-EVAL1`):** **`10–12/01/2027`**.
  - **Chốt kết quả `Pilot C-PROMPT v2.1` (`F-PROMPT`):** sau kỳ cuối **`14/01/2027`** *(nếu mở `01/01`)* hoặc **`15/01/2027`** *(nếu mở `02/01`)*.

### 21.2. `F-ML` — Diễn tập khôi phục + dự đoán thật `12/12` chỉ đọc vào thư mục tạm

- **Kết quả (`29/12 00:00:48 VN`):** **`PASS_12_OF_12_TMP_RESTORE_AND_PREDICT_READONLY`** (`9,933s` tổng, `0` ghi live, `0` `NaN`/hằng số).
  - Sao chép **`28/28` tệp phục vụ** (`serving_28_manifest_sha16 = 2da443c2887ca9aa`, tách `4` tệp phụ `.pkl.bak`/optimizer) sang thư mục tạm, đối chiếu SHA-256 **`28/28`**, ép `MODEL_DIR` trong RAM trỏ duy nhất vào thư mục tạm, chạy **`12/12`** cặp `(4 model × 3 miền)` trên ngày `2026-12-28` chỉ đọc + `4` lượt đối chiếu chiều `MB` sau `MT`, xóa sạch thư mục tạm (`cleanup=True`), xác nhận **`32/32` tệp live `pre == post`** và **`4/4` bảng DB `pre == post`**.
- **Quy tắc trước kỳ retrain Chủ Nhật `03/01/2027 02:00`:** trình Owner chọn **A2** (giữ lịch + hậu kiểm `02:20` + phục hồi theo lệnh tay) hoặc **B** (hoãn riêng `30–31/12`) trước **`31/12 20:00 VN`**. Nếu giữ lịch `03/01 02:00`, ngay trước job phải xác minh manifest live vẫn khớp **`2da443c2887ca9aa`**; nếu khác dù `1` tệp phải chụp mới và diễn tập lại. **Hậu kiểm `02:20` không ngăn lần ghi đè đầu tiên.**

### 21.3. Kiểm toán tái hiện `Tuyến A` đầu-cuối (`6` chặng, snapshot `26–28/12`)

| Chặng | Kết quả | Ghi chú trung thực |
|---|---|---|
| **1. Dữ liệu đầu vào (`26–28/12`)** | **Khớp `9/9` ô (`21/21` dòng)** | Dùng bản trích chỉ đọc production; DB máy dev cũ không thay thế được |
| **2. Luật miền–thứ–đài (`F-BT`)** | **Chờ kỳ Thứ Ba thật (`29/12`)** | `26–28/12` không rơi vào Thứ Ba; kiểm `D0` trên kỳ `MN` thật `29/12` |
| **3. Prompt `PB-22.0`** | **Không thể tái lập HTTP lịch sử** | DB không lưu payload HTTP AI lịch sử + LLM không tất định; bản tái dựng dùng làm đối chứng gốc cho pilot, không gọi là payload lịch sử |
| **4. `4` model ML thật (`28/12`)** | **`MT 4/4` khớp · `MB` chiều `4/4` khớp · `MN 4/4` lệch có chủ đích** | `MN` lệch vì diễn tập chạy SAU khi cài `F-BT` (`28/12 22:50`), nên cửa sổ lịch sử `MN` Thứ Ba đã lọc `Bến Tre` (chứng minh `F-BT` tác động đúng `MN`, `0` ảnh hưởng phụ `MT/MB`) |
| **5. Lọc `11 → 10` `output-eligible`** | **Khớp `9/9` ô** | `combo-no-token` bị loại đủ `9/9`; ở `3` ô (`26/12:MT`, `27/12:MN`, `27/12:MT`), `gpt-oss-120b` trả `SKIP` nên còn `9` model góp điểm vào bảng phân rã |
| **6. Tổng hợp `v1_aggregated_top1`** | **Khớp `9/9` BT & `9/9` lô-2** | Mẫu ghép cặp hợp lệ với Shadow vẫn giữ tách riêng (`8/9` BT, `6/9` ST) do thiếu lock `MN` và chênh cutoff |

---

## 22. Phụ lục 29/12 00:23 VN — Thực nghiệm song song `6` tuyến (`444` ô `DEV 276` · `UNTOUCHED_HOLDOUT 168`), cô lập nhân quả `MN F-BT` (`4/4`) + `MB 30d`, sổ truy nguồn `9` ô, cấu hình `Ứng viên B` & xanh `I2/I4` (`RC=0`)

### 22.1. Chốt cổng `I2/I4` & cô lập nhân quả `MN F-BT` + `MB 30d`

- **Bảng đo `I2` & cổng `I4`:** đã chạy `_v11027_kiem_cheo_6_mat.py` (**`RC_I2=0`**, **`DAT`** lúc `2026-12-29 00:02:59`) → `_v10921_report_gate.py V11400` trả **`RC_GATE_V11400=0`** (`1/1` đạt; toàn kho giữ trung thực `12/474` bản cũ thiếu báo cáo, `39` miễn trừ).
- **Cô lập nhân quả `MN 2026-12-28` (`F-BT OFF` vs `ON`, cùng snapshot & artifact `27/12`):** **`CHINH_XAC_100_PHAN_TRAM_DO_FBT`** — `F-BT OFF` khớp live sáng `28/12` **`4/4`** (`meta`, `xgb`, `rf`, `lstm`), `F-BT ON` đổi đúng **`4/4`**, `0` ảnh hưởng phụ `MT/MB`.
- **`MB 30d` (`2026-11-29..2026-12-28`, nhãn `RETROSPECTIVE_FIXED_ARTIFACT_20261227` — *mô tả trên artifact cố định, không phải bằng chứng tiến cứu*):** `meta` `cross` `BT 6→9 (+4/-1), ST 15→17 (+5/-3)` · `xgb` `cross` `BT 7→11 (+5/-1), ST 14→17 (+7/-4)` · `rf` `cross` `BT 8→6 (+1/-3), ST 10→13 (+3/-0)` · `lstm` `CROSS_BOOST +0.05` `BT 6→7 (+4/-3), ST 10→14 (+7/-3)`.

### 22.2. Bảng thực nghiệm trước–sau `444` ô (`DEV 276`: `08–10/2026` · `UNTOUCHED_HOLDOUT 168`: `11–12/2026` + `26–28/12`, `0` rò tương lai, loại `Bến Tre` T3)

*(Mốc ngẫu nhiên: `DEV` `BT 92,65 / ST 152,61` · `HO` `BT 56,28 / ST 92,80`. Lưu ý `A_FINAL` rơi dưới ngẫu nhiên trên `HO`!)*

| Nhánh | Thay đúng gì / Nguồn | `DEV (276)` `BT / ST` (`Δ`) | `HO (168)` `BT / ST` (`Δ`, `0/1/2`) | `z` ghép (`HO`) | Phân bổ `HO` (`MN · MT · MB`) | Quyết định |
|---|---|---:|---:|---:|---|---|
| **`A_FINAL`** | Mốc gốc `FINAL` | `100 / 162` | `54 / 91` (`77/74/17`) | — | `20/37 · 22/33 · 12/21` | **Mốc đối chứng** |
| **`D6_V2_SOFT_FAM_CAP`** | Trần mềm `ML_TREE_META <= 40%` *(khóa từ `DEV`)* | **`108(+8) / 168(+6)`** | **`59(+5) / 94(+3)`** (`74/75/19`) | `+1,04 / +0,60` | `+5/+2 · -2/-1 · +2/+2` | **GIỮ ĐO TIẾN (`B1`)** |
| **`SIMPLE_EQ_ELIG`** | Trọng số đều `1.0/0.75` trên `10` phiếu | `103(+3) / 157(-5)` | **`63(+9) / 99(+8)`** (`69/79/20`) | **`+2,18 / +1,63`** | `+2/+2 · +4/+4 · +3/+2` | **GIỮ ĐO TIẾN (`B2`)** |
| **`SIMPLE_CNT_S1`** | `combo-no-token` (`0` AI, sẵn có) | **`104(+4) / 170(+8)`** | **`63(+9) / 98(+7)`** (`70/77/21`) | `+1,52 / +1,09` | `+4/+3 · +4/+3 · +1/+1` | **GIỮ ĐO TIẾN (`B3`)** |
| **`D3_DROP_BOTH_SMART`** | Bỏ `smart-ml` + `smart-ensemble` | `98(-2) / 167(+5)` | `55(+1) / 92(+1)` (`76/71/21`) | `+0,18 / +0,22` | `+3/+1 · -3/0 · +1/0` | Theo dõi phụ |
| **`D2_DROP_SMART_ENSEMBLE`** | Bỏ riêng `smart-ensemble` | `100(0) / 166(+4)` | `52(-2) / 87(-4)` (`81/71/16`) | âm cả hai | — | **LOẠI** |
| **`H3_E3_BAYES60D_WEIGHT`** | **Hermes** (`E3` Bayes 60d ASOF) | `105(+5) / 161(-1)` | `50(-4) / 97(+6)` (`71/81/16`) | `-1,41 / +1,73` | `0/+1 · 0/+4 · -4/+1` | **LOẠI** *(làm tụt `HO BT` trong `LOO`)* |
| **`H1 / H4`** | **Hermes** (đa số AI / Luật H) | `99(-1)/166` · `94(-6)/155` | `53(-1)/91` · `52(-2)/96` | yếu/âm `BT` | — | **Giữ `A`** |
| **`P1 / P2 / P3`** | **Phúc** (`P120` / chống lặp / cấm biến thể) | `97(-3)/161` · `99(-1)/162` · `100/159(-3)` | `53(-1)/91` · `54/91` · `54/92(+1)` | ≈ `0` / âm | — | **Giữ `A`** |
| **`ML_RIDGE_8FEAT_ASOF`** | Ridge 8 đặc trưng ASOF | **`85(-15) / 162(0)`** | `59(+5) / 98(+7)` (`70/77/21`) | `+0,59 / +0,84` | dao động mạnh | **Không thay `4` ML `A`** |
| **`SIMPLE_F14_HERMES`** | Tần suất `14` ngày (`F14`) | **`89(-11) / 141(-21)`** | `61(+7) / 101(+10)` (`67/69/32`) | `+0,81 / +1,13` | dao động mạnh | **Chỉ làm mốc phụ** |
| **`F_CANDIDATE_B_HP_D`** | Ghép `H3 + P2 + D6` | `111(+11) / 166(+4)` | `54(0) / 94(+3)` (`74/76/18`) | — | bỏ `H3` ⇒ `59/94` | **Bỏ `H3`, giữ riêng `D6`** |

### 22.3. Cấu hình `Ứng viên B` & trạng thái `Tuyến E`

- **Bê nguyên từ `FINAL A` sang `B`:** `PB-22.0`, `3` AI + `4` ML, các cờ an toàn (`MINED_RULES_MODE='off'`, `MB BT Gate=0/0`, `PP-1=1.0`, `PP-5=False`), `F-539a`, `F-BT`.
- **Lớp kỹ thuật thêm vào `B` (không đổi số):** ghi bất biến `O_CREAT|O_EXCL`, biên nhận trước cutoff, replay offline, sổ truy nguồn `7` chặng (đã xuất đủ `9` ô `26–28/12`; ghi trung thực thiếu payload HTTP AI lịch sử).
- **Lớp chọn số đo song song (`0` chi phí AI mới):** **`B1` (`D6 40%`)**, **`B2` (`SIMPLE_EQ_ELIG`)**, **`B3` (`SIMPLE_CNT_S1`)** — đều gắn nhãn `UNG_VIEN_GIU_DO_TIEN_CUU` (chưa nâng `FINAL` live).
- **Tuyến E (`Pilot C-PROMPT v2.1`):** đã duyệt chi phí & qua tiền kiểm `8/8` (`\$0`). Biến môi trường khóa riêng hiện **chưa được nạp** trên máy chạy sandbox ⇒ chờ nạp khóa riêng ngoài chat để bắn cặp đầu tiên (`01–02/01/2027`). Không xin duyệt lại ngân sách.

---

## 23. Phụ lục 29/12 00:41 VN — Dừng sớm `SHADOW_V2 v2.2` (`3/15`), mở `B0/B1/B2/B3` trên nền `FINAL A`, kết quả lượt AI thật đầu tiên `Pilot C-PROMPT v2.1` (`2026-12-29 MN`, `\$0,1581`) & đính chính `3` điểm đọc `444` ô

### 23.1. Chốt dừng sớm `SHADOW_V2 v2.2` (`SV2-WAVE1`)

- **Trạng thái:** **`DỪNG SỚM — KHÔNG CHỌN LÀM ỨNG VIÊN`** ở mốc **`3/15` ngày (`9/45` ô)** theo chỉ thị Owner `29/12 00:33:31 VN` (không ghi là hoàn tất `15` ngày; giữ nguyên `100%` `45/45` tệp lịch sử, `0` xóa).
- **Đã tắt lịch riêng của `v2.2` hai lớp:** hủy `4/4` timer lặp cũ của `v2.2` **và** đặt chốt chặn fail-closed trong relay ngoài `7` tệp lõi — thử thực tế `relay auto` trả **`STOPPED_EARLY_NO_ACTION`, `ai_calls_made=0`, `ssh_calls_made=0`**. Không ảnh hưởng `FINAL` hay lịch kiểm `29/12`.

### 23.2. Mở Shadow mới trên nền `FINAL A` (`B0 / B1 / B2 / B3` — `0` chi phí AI mới)

- **Kiểm chứng `B0 == A_LIVE` trên `2026-12-28` (`rehearsal`, chưa tính live):** đạt **`3/3` miền (`MN`, `MT`, `MB`)** khớp `100%` `A_LIVE`, ghi rõ nguồn chênh từng số (`chay_ung_vien_b_song_song.py`, `write-once O_CREAT|O_EXCL`).
- **Đã mở lịch khóa & chấm tự động bắt đầu ngay `29/12/2026`:** **`15:46 VN`** (khóa `MN` trước xổ `16:15`), **`16:59 & 17:59 VN`** (khóa `MT`/chấm `MN`, khóa `MB`/chấm `MT`), **`18:52 VN`** (chấm `MB` + bảng ngày). Giữ nguyên `PB-22.0`, `3` AI, `4` ML và luồng `MB` chiều của `A`; **`B1` (`D6 40%`)**, **`B2` (`EQ_ELIG 1.0/0.75`)**, **`B3` (`CNT_S1`)** chạy song song không ghi đè `FINAL`.

### 23.3. Lượt AI thật đầu tiên `Pilot C-PROMPT v2.1` (`2026-12-29 MN`, **chưa công bố số trước xổ `16:15`**)

- **Đã tự kiểm tra khóa riêng ngoài chat (không in khóa, không dùng khóa `WebApp`):** khóa riêng đọc được và xác thực **`HTTP 200`** (`usage` trước lượt: `\$0,6167`, `is_free_tier=false`). **Không còn lỗi thiếu khóa.**
- **Snapshot `PB-22.0` thật sau `F-BT` (`2026-12-29 MN`):** xác nhận có `Bạc Liêu, Vũng Tàu` và **đã loại `Bến Tre`** (`4.032` ký tự).
- **Kết quả `3` cặp (`6` lượt, trước cutoff `15:45 VN`, chi phí thực tế `\$0,158111` / ngưỡng ngắt `\$22,50`, `opened_half_pairs=0`, `cost_unknown_halted=false`):**

| Cặp (`2026-12-29:MN`) | Trạng thái | Model / Provider trả về | Chi phí USD (gồm `5,5%`) | Chẩn đoán thực tế quan sát được |
|---|---|---|---:|---|
| **`claude-opus-4-6`** | `INCOMPLETE` (`ERROR/ERROR`) | `anthropic/claude-opus-4.6` · `Claude Platform on AWS` | **`\$0,156824`** (`1/1` attempt) | **`HTTP 200`**, bị cắt cụt giữa phân tích (`1.652` / `1.699` ch, chưa tới `{...}`) do **`max_tokens=1200` quá nhỏ** |
| **`gemini-2.5-flash`** | `INCOMPLETE` (`ERROR/ERROR`) | `null` | `\$0,000000` (`2/2` attempts) | **`HTTP 404`**: slug `google/gemini-2.5-flash` **không còn trên OpenRouter** (chỉ còn `-lite` / `-image` hoặc `google/gemini-3.5-flash`) — **cấm tự thay thế lén** |
| **`gpt-oss-120b`** | `INCOMPLETE` (`ERROR/ERROR`) | `openai/gpt-oss-120b` · `Crusoe` | **`\$0,001287`** (`1/1` attempt) | **`HTTP 200`**, `content` rỗng (`0` ch) do model suy luận tiêu hết `max_tokens=1200` cho phần `reasoning` |

- **Giữ trung thực mẫu số:** cả `3` cặp lỗi giữ nguyên biên nhận bất biến trong sổ `wave_20261229` (`\$0,158111` đã chi). **Hành động gỡ vướng:** tăng `max_tokens` lên **`16384`** (khớp mức cấu hình reasoning đã xác minh) và xin Owner chốt `1` dòng cho model Gemini (`google/gemini-3.5-flash` hay bỏ `gemini-2.5-flash` chạy `2` model còn sống trên OpenRouter) — **không tự thay thế model**.

### 23.4. Đính chính `3` điểm đọc báo cáo `444` ô

1. **Đổi nhãn `UNTOUCHED_HOLDOUT (168)` → `TAP_DANH_GIA_HOI_CUU`:** tách riêng **`159` ô lịch sử (`01/11–23/12`, từng nằm trong cửa sổ báo cáo cũ)** và **`9` ô đã xem (`26–28/12`)**; ghi rõ **`A = ACTIVE_LOCKED_LIVE`** (`A_live == replay` khớp `423/444` ô):
   - **`159` ô lịch sử:** `A 53/86 (73/69/17)` · **`B1` `57/86` (`+13/-9 BT`, `z=+0,85, p=0,395`; `ST z=0,00`)** · **`B2` `61/96` (`+12/-4 BT`, `z=+1,93, p=0,053, VIF=1,09`; `ST z=+2,21, p=0,027`)** · **`B3` `60/92` (`+20/-13 BT`, `z=+1,19, p=0,235`)**.
   - **`9` ô đã xem:** `A 1/5` · **`B1` `2/8` (`+1/-0 BT`, `+3/-0 ST`, `se_day=0` nên `z` không xác định)** · `B2` `2/3` (`ST z=-2,00`) · `B3` `3/6`.
2. **Đối chiếu phép `LOO`:** `+5 BT` là **bỏ `H3` khỏi bản ghép `H3+P2+D6`** (`54/94 → 59/94`); `-4 BT` là **thử `H3` riêng so với `A`** (`50/97` vs `54/91`). Hai phép so khác nhau; chốt không đưa `H3` vào `B`.
3. **`A` vs kỳ vọng ngẫu nhiên (`168` ô) & bỏ ngưỡng cố định `z > 2,9`:** `BT z=-0,372 (p=0,710, VIF=1,022)` · `ST z=-0,303 (p=0,762, VIF=0,875)` ⇒ **không chứng minh `A` kém ngẫu nhiên có ý nghĩa**.


---

## 24. Phụ lục cập nhật 29/12 01:15 VN — Audit `21/444` ô lệch replay · Khóa cứng `B-WAVE1` (`7` nhánh, `5/5 RM-15`, tách lịch `SEAL`/`CHAM_SAU_XO`) · Hiệu chỉnh tích hợp `Pilot C-PROMPT v2.1b` (`2` model) & Bảng chênh so với §23

> **Nguyên tắc an toàn trước giờ xổ `29/12`:** **KHÔNG** công bố bất kỳ số dự đoán 2 chữ số nào của ngày `2026-12-29`; **KHÔNG** in IP, mật khẩu, khóa API hay cấu hình SSH; **KHÔNG** sửa `web/` hay ghi DB live trên `vietnix`. Mọi bằng chứng bên dưới đều tái lập bằng script cục bộ (`0` gọi thêm API ngoài phạm vi hiệu chỉnh có giới hạn đã báo cáo).

### 24.1. Audit toàn bộ `21/444` ô lệch `sum(components)` vs `A_LIVE` (`kiem_21_o_lech_replay_20261229.py`)

Đối chiếu lại toàn bộ `444` ô (`01/08–28/12/2026`, `423/444` khớp tổng `components`):

| Phân nhóm nguyên nhân | Số ô | Phân bố tập & miền | Bằng chứng mã nguồn / dữ liệu |
|---|---:|---|---|
| **Nhóm 1 — `PP-1` dampener (`×0,85`)** | **`5`** | `DEV_276`: `5` (`MB 4`: `08-02/29/30/31`; `MN 1`: `08-05`) | Đọc trực tiếp `item["score"]` đã qua `pp1_convergence_dampener` (`factor=0,85`, `voters_threshold=3`) khớp **`5/5` (`100%`)** với `A_LIVE`. |
| **Nhóm 2 — `MN V10640` hậu xếp hạng** | **`16`** | **`100% MN`** (`DEV_276`: `13`; `RETRO_EVAL_159`: **`3`** là `11-07/11/14`; `VIEWED_9`: **`0`**) | Ghi đè Bạch thủ riêng MN sau bước xếp hạng tại `main.py:L10431–10445` (`_v10640_official_perslice_override.get_override_bt`, rồi đẩy `bach_thu` lên đầu `lo2`). |

**Kiểm độ bền xếp hạng `A_LIVE` vs `B1 / B2 / B3` (giữ nguyên vs loại `21` ô lệch):**

| Tập đo | `A_LIVE` (BT/ST) | `B1_D6_40` (BT/ST) | `B2_EQ_ELIG` (BT/ST) | `B3_CNT_S1` (BT/ST) | Xếp hạng BT / ST |
|---|---:|---:|---:|---:|---|
| **`159` ô lịch sử (giữ nguyên)** | `53 / 86` | `57 / 86` | **`61 / 96`** | `60 / 92` | `B2 > B3 > B1 > A` / `B2 > B3 > B1 = A` |
| **`156` ô lịch sử (loại `3` ô MN `V10640`)** | `51 / 83` | `55 / 83` | **`59 / 93`** | `57 / 89` | **Giữ nguyên 100%** cả BT lẫn ST (`159_bt_same=True`, `159_st_same=True`) |
| **`444` tổng (giữ nguyên)** | `154 / 253` | `167 / 262` | `166 / 256` | `167 / 268` | BT: `B3, B1, B2, A` · ST: `B3 > B1 > B2 > A` |
| **`423` tổng (loại `21` ô lệch)** | `145 / 239` | **`159 / 247`** | `155 / 240` | `156 / 252` | BT: `B1 > B3 > B2 > A` (`B1` nhích trên `B3` `+3`, cả hai vượt xa `A`); ST: **giữ nguyên** |

### 24.2. Khóa cứng `B-WAVE1` đêm `29/12` (`spec_b_wave1_locked_20261229.json` · `v1.1`)

- **Phiên bản nền `FINAL A` ghi tự động vào MỌI `seal.json` (`final_runtime_anchor`):** mã `68f0ea6 + FU-545 + F-539a + F-BT` (`main.py=8a9a9040d0f1bce4`, `gpt_analyzer.py=2563a60cad355d7a`, `serving_28_manifest_sha16=2da443c2887ca9aa`, `28/28` tệp phục vụ) — phát hiện tức thì nếu giữa đợt có retrain (`03/01`) hoặc bản vá live (`S-DASH`).
- **Đủ `7` nhánh chạy đồng thời (`0` gọi AI mới, `0` ghi live, `O_CREAT | O_EXCL` write-once):**
  - `A_LIVE` (đối chứng chính thức `final_bundles.lo2`) · `B0_A_TRACE` (dựng từ `item["score"]`, bắt buộc `== A_LIVE`) · **`A_FIX`** (`A` + **`F-PROMPT-C`** `ae80790558da1fb8`) · `B1_D6_CAP40` · `B2_EQ_ELIG` · **`B2_FIX`** (`B2` + **`F-PROMPT-C`**) · `B3_CNT_S1`.
- **Ánh xạ ticket `PRJ-NO-DROP-001` tường minh:**
  - *Đưa vào `A_FIX` / `B2_FIX`:* duy nhất **`F-PROMPT-C`** (`patch_f_prompt_c_khong_cong_dup_total.diff`, `ae80790558da1fb8` — đã kiểm `19/19`, phát hiện `3` cặp trùng thật trong `5.610` dòng lịch sử `>= 2026-08-01`, `0` lệch trên kỳ hợp lệ).
  - *Đã cài trên nền `FINAL A`:* `F-545`, `F-539a`, `F-BT`.
  - *Theo dõi tách riêng NGOÀI `B-WAVE1`:* `F-493`, `F-539b/c`, `F-PROMPT-A/B`, `F-ML` (`ML-T1..T4`), `F-546/547`, `F-496`, `F-GON`, `F-QT`, `S-DASH`.
  - *Nghi ngờ chưa chứng minh (KHÔNG đưa vào `A_FIX`):* `MB rf same-day cross`, luật chọn số `H3`/`P2`, thay `4` ML bằng `Ridge 8-feat`.
- **Sửa lịch chuẩn tách rạch ròi `SEAL_TRUOC_CUTOFF` vs `CHAM_SAU_XO` (hủy `3` lịch cũ `15:46/16:59/17:59` vốn trễ sau cutoff `1` phút!):**
  - **Khóa trước cutoff & trước xổ (`ExactTiming=True`, yêu cầu `sealed_before_cutoff=True` và `results_table_empty=True`):** `MN 15:44` (sau lock `15:43:01`, trước cutoff `15:45:00`) · `MT 16:57` (sau lock `16:56:01`, trước cutoff `16:58:00`) · `MB 17:57` (sau lock `17:56:01`, trước cutoff `17:58:00`).
  - **Chấm sau xổ (`CHAM_SAU_XO`):** `MN 16:46` · `MT 17:46` · `MB 18:52` (cấm backfill nếu thiếu `seal.json`).
- **Kiểm chứng `RM-15` & diễn tập (`0` gọi AI):**
  - `--cmd selftest`: **`5/5 PASS`** (`T1` thiếu bundle/phiếu ⇒ `INVALID_MISSING_TICKETS`; `T2` sau cutoff hoặc DB đã có kết quả ⇒ `INVALID_LATE_OR_POST_DRAW`; `T3` giả mạo `B0 != A_LIVE` ⇒ `B0_MISMATCH_FIX_BEFORE_COMPARE`; `T4` ghi đè `seal.json` ⇒ `FileExistsError`; `T5` bơm phiếu trùng `["68","68"]` + hỏng `["105","45"]` xác nhận `A_FIX`/`B2_FIX` khử đúng, `0` lệch trên kỳ sạch).
  - `--cmd rehearsal --date 2026-12-28`: **`3/3` `SEALED` & `SCORED_OK` (`b0_eq_a_live=3/3`)**, `final_runtime_anchor` khớp `2da443c2887ca9aa`, `a_fix_triggered=False` cả `3/3` miền (tức `A_FIX == A_LIVE` và `B2_FIX == B2_EQ_ELIG` ngày `28/12`).

### 24.3. Xác minh định tuyến `gemini-2.5-flash` của `FINAL` & Hiệu chỉnh tích hợp `Pilot C-PROMPT v2.1b` (`2` model)

- **Nguyên nhân gốc `google/gemini-2.5-flash` trả `HTTP 404` trên OpenRouter:** xác minh trực tiếp trong `web/backend/gpt_analyzer.py` (`L90, L217–218, L260–262, L274, L3518 _call_gemini, L5938, L5995–6006`) — `FINAL` gọi `gemini-2.5-flash` **trực tiếp qua Google `GEMINI_API_KEY`**, **KHÔNG** đi qua OpenRouter (`OPENROUTER_MODELS_SET` và `GOOGLE_OPENROUTER_FALLBACK` đều không chứa `gemini-2.5-flash`), còn OpenRouter đã gỡ slug `google/gemini-2.5-flash`. **Không tự thay thế lén** sang `-lite` hay `3.5-flash` → đề xuất **`Pilot C-PROMPT v2.1b` (`2` model: `claude-opus-4-6` + `gpt-oss-120b`, `84` cặp / `168` lượt, `>= 72/84` tổng & `>= 36/42` mỗi model, trần cứng `\$25`, ngắt `\$22,50`)**.
- **Tổng hợp `3` vòng hiệu chỉnh có giới hạn trên snapshot `2026-12-29:MN` (`0` số dự đoán `29/12`, `0` khóa API, `0` reset sổ ngân sách):**

| Vòng hiệu chỉnh | Model · `max_tokens` · Câu đuôi JSON (`L3443`) | Trạng thái cặp (`GOC / C1`) | `finish_reason` · `completion_tokens` (`reasoning`) | Chi phí cặp (gồm `5,5%` phí) |
|---|---|---|---|---:|
| **Lần 1 (`00:39`)** | `3` model · `1200` · Không | `0/3 COMPLETE` (`opus`/`gpt-oss` lỗi, `gemini 404`) | cắt cụt / rỗng / `HTTP 404` | `\$0,158111` |
| **Lần 2 (`calib_v2`)** | `gpt-oss-120b` · `8192` · Không | **`COMPLETE` (`OK / OK`)**, `has_secondary=True` cả 2 nhánh | **`stop / stop`** · `5800 (5547) / 4836 (4607)` · `38,4s / 28,2s` | **`\$0,003437`** |
| **Lần 2 (`calib_v2`)** | `claude-opus-4-6` · `3072` · Không | `INCOMPLETE` (`ERROR / ERROR`) | `length / length` · `3072 (0) / 3072 (0)` · `60,0s / 57,1s` | `\$0,254585` |
| **Lần 3 (`calib_v3`)** | `claude-opus-4-6` · `3072` · **Có (`gpt_analyzer.py:L3443`)** | `INCOMPLETE` (**`OK / ERROR`**) | **`stop (1864t, 36,0s, \$0,0955)`** / `length (3072t, 60,0s, \$0,1279)` | `\$0,223471` |

- **Sổ ngân sách lũy kế thật (`runs/wave_20261229/budget/budget_state.json`):** đã chi **`\$0,639604`** (`6` cặp mở, **`0` nửa cặp**, `cost_unknown_halted=False`, ngưỡng ngắt `\$22,50`, trần cứng `\$25,00`).
- **Dự toán `14` ngày × `2` model (`84` cặp = `42` Opus + `42` GPT-OSS, + `20%` dự phòng retry + `\$0,6396` đã tiêu):**
  - Theo đơn giá thực đo `calib_v3` (`\$0,2235` Opus + `\$0,0034` GPT-OSS): **`\$12,08`** (an toàn dưới ngưỡng ngắt `\$22,50`).
  - *Cảnh báo kịch bản xấu:* Nếu nâng `claude-opus-4-6` lên `6144–8192` token và rơi vào mức giả định `\$0,45/cặp`, tổng dự toán `+20%` retry `+ \$0,64` = **`\$23,49`** (vượt ngưỡng ngắt `\$22,50` — cổng fail-closed sẽ tự dừng mở cặp mới trước ngày `14`).
  - *Khuyến nghị gọn cho Owner chốt `1` dòng:* **Chạy `Pilot C-PROMPT v2.1b` (`2` model) với `gpt-oss-120b` (`8192`) đã `COMPLETE` và `claude-opus-4-6` (`max_tokens=4096` + câu đuôi `L3443`)** — không gọi thêm lượt thử tốn tiền ngoài đợt chính; giữ nguyên trần cứng `\$25` / ngắt `\$22,50` và `0` tự gia hạn.

### 24.4. Bảng chênh lệch so với §23 (`PRJ-NO-DROP-001` — `25/25` mã cố định, `0/25` đóng, `6` ngoại lệ)

| Mã | Thay đổi so với §23 (`4e70b39`) | Bằng chứng mới | Mốc `7` ngày còn thiếu · Ghi chú `A-Fix` |
|---|---|---|---|
| **`F-TOTAL`** | Nâng cấp `B-WAVE1` từ `4` → **`7` nhánh** (`+ A-Fix`, `+ B2-Fix`, `final_runtime_anchor`), khóa cứng đặc tả `v1.1`, kiểm toán xong `21/444` ô lệch (`5 PP-1`, `16 MN V10640`). | `ket_qua_audit_21_o_lech_20261229.json` · `ket_qua_selftest_b_wave1_20261229.json` (`5/5`) · `spec_b_wave1_locked_20261229.json` · rehearsal `3/3` (`2da443c2887ca9aa`) | Chờ kỳ thật đầu tiên **`29/12`** (`D0` → `D+1/3/7`). **`F-PROMPT-C`** là bản vá duy nhất nằm trong `A-Fix`/`B2-Fix`. |
| **`S-DEV`** | Hủy `3` cron cũ bị trễ sau cutoff (`15:46/16:59/17:59`), thay bằng **`4` cron tách rạch ròi** `SEAL_TRUOC_CUTOFF` (`15:44`, `16:57/17:57` ExactTiming) vs `CHAM_SAU_XO` (`16:46/17:46`, `18:52`). Giữ nguyên `task-4135` (`29/12 19:05`) & `task-4136` (`29/12 22:48`). | `manage_task` hủy `task-4396..4398` + tạo `task-4496..4499` | Kiểm chạy thật `SEAL`/`CHAM_SAU_XO` ngày **`29/12`** (`D0`). |
| **`F-PROMPT`** | Xác minh `FINAL` gọi `gemini-2.5-flash` qua Google direct `GEMINI_API_KEY` (`_call_gemini:L3518`). Hiệu chỉnh `calib_v2` & `calib_v3`: **`gpt-oss-120b` `8192` `COMPLETE` (`\$0,003437/cặp`)**; **`opus-4.6` `3072 + L3443` đạt `OK/ERROR` (`1864t` stop / `3072t` length)**; chi lũy kế **`\$0,639604`**. | `ket_qua_hieu_chinh_pilot_v2_1b_20261229.json` · `budget_state.json` (`0` nửa cặp) | Chờ Owner chốt `1` dòng mở **`Pilot v2.1b`** (`2` model, `84` cặp, `opus max_tokens=4096 + L3443`). |
| **`F-QT`** | Đăng phụ lục **`## 24`** lên `V11400` (`SECURITY_SCAN_HITS=0`, `0` số `29/12`), giữ nguyên `0` push kho mã riêng. | Commit mới trên `BaoBiTanPhat/Lottery_AI_Notion_Reports` | Giữ nguyên `6` ngoại lệ (`QD-056`, `QD-104`, `H0018/H0020/H0021`, `modelVersion`, `12` báo cáo cũ, `FU-550`). |
| **`21` mã còn lại** | **Không đổi trạng thái** so với §23 (`0/25` đóng hẳn): `F-KEY` (`D+3=29/12, D+7=02/01`), `F-493`, `F-539a` (`D+1=29/12, D+3=31/12, D+7=04/01`), `F-539b`, `F-539c`, `F-BT` (`29/12 kiểm D0`), `F-ML`, `F-545`, `F-546/547`, `F-496`, `F-GON`, `S-HT`, `S-KEY` (`D+3=29/12, D+7=02/01`), `S-PROMPT`, `S-ML`, `S-LIVE` (`DỪNG SỚM 3/15`), `S-TOTALVAR`, `S-DASH` (`29/12 22:48–23:27`), `S-HIST` (`<= 12/01`), `S-EVAL1` (`10–12/01`), `S1-REF` (`BLOCKED`). | Giữ nguyên trong sổ gốc `00_CHI_MUC_CHINH_S1_REF_CNT.md` Mục `7.A` | Kiểm theo từng mốc `D0/D+1/D+3/D+7`. |


---

## 25. Phụ lục cập nhật 29/12 01:28 VN — Xác nhận sẵn sàng sáng `29/12` cho `B-WAVE1` (`v1.2`, `6/6 RM-15`, tái hiện `V10640` MN) · Kiểm `3` ca trùng lịch sử `F-PROMPT-C` · Cổng tự dừng `Pilot v2.1b` (`9/9`, `\$0`) & Khôi phục đầy đủ chi tiết bảng `25/25`

> **Nguyên tắc an toàn:** `0` gọi API trả phí trong lượt này (`\$0,00` phát sinh, giữ sổ lũy kế `\$0,639604`); `0` sửa `web/`; `0` ghi `vietnix`; `0` số dự đoán `29/12`; `0` khóa API/IP/SSH; `0` push kho mã riêng.

### 25.1. Kiểm sẵn sàng đầu ngày `29/12` & gia cố `B-WAVE1` (`chay_ung_vien_b_song_song.py` `v1.2`)

- **Xác nhận sáng `29/12` (`--cmd morning-check` → `READY_FOR_FIRST_CUTOFF`):** `vietnix` `lottery=active` (`PID 1016842`), `NTPSynchronized=yes`, đọc trực tiếp `serving_28_manifest_sha16=2da443c2887ca9aa` (`28/28` tệp phục vụ), `main.py=8a9a9040d0f1bce4`, `gpt_analyzer.py=2563a60cad355d7a`, `station_identity.py=245822c600701287`, `today_counts={predictions:0, final_bundles:0, locks:0, lottery_results:0}`, `existing_live_receipts_count=0`. Lịch tự động **`6` tác vụ sạch, `0` trùng**: `4` cron `B-WAVE1` (`task-4496` `15:44`, `task-4497` `16:57/17:57`, `task-4498` `16:46/17:46`, `task-4499` `18:52`), `task-4136` (`22:48` `S-DASH`), và **`task-4135` (`19:05`) đã đồng bộ sang `D0 B-WAVE1 Ngày 1/15`** (bỏ chữ cũ `v2.2 Ngày 4/15`).
- **Gia cố `v1.2` trước kỳ thật đầu tiên:**
  1. **`B0_A_TRACE` tái hiện đủ `3` chặng:** `stage1_raw_sum → stage2_post_pp1 (×0,85) → stage3_post_v10640` (gọi chỉ đọc `_v10640_official_perslice_override.get_override_bt` trên `MN`). Nếu vẫn lệch `A_LIVE`, **vẫn giữ biên nhận trước cutoff** kèm `comparison_quarantined_until_b0_explained=True` để khoanh chặng lệch.
  2. **Biên nhận bền vững cho ô không hợp lệ (`__invalid.json`, write-once):** thiếu bundle/phiếu, thiếu lock `MT/MB`, lock mâu thuẫn `bach_thu`/`locked_at > cutoff`, trễ sau cutoff hoặc đã có kết quả ⇒ ghi `__invalid.json`, **không tạo `__seal.json`**, cấm backfill.
  3. **Thêm `--cmd daily-report`** xuất thẳng bảng `ngày/miền | giờ khóa thực | A/B0 khớp hay lệch | A-Fix kích hoạt? | nhánh đổi số & lý do | BT/ST 0/2·1/2·2/2 | lỗi/trễ/không hợp lệ`.
- **Kiểm chứng:** `--cmd selftest` **`6/6 PASS`** (`T1..T6`, gồm cả `T3` kiểm thêm xung đột lock & `T6` tái hiện `V10640` MN) · `--cmd rehearsal --date 2026-12-28` **`3/3 SEALED/SCORED_OK`**, `b0_eq_a_live=3/3`, `final_runtime_anchor` đọc thật từ VPS mỗi kỳ.

### 25.2. Kiểm chứng độc lập `3` ca trùng lịch sử của `F-PROMPT-C` (`kiem_3_ca_trung_lich_su_f_prompt_c_20261229.py`)

Quét toàn bộ `predictions >= 2026-08-01` (không trễ, không `shadow_auto_eval`) và `score_breakdown` của mọi `final_bundles ACTIVE`: **`39` dòng `main_numbers='[]'` đều `0/39` vào `score_breakdown`**; có đúng **`3` ca cặp trùng `["XX","XX"]` và cả `3/3` đều từng cộng đúp `top1 + top2`**:

| Kỳ | Model · cặp trùng | Điểm `top2` bị khử | `A_LIVE → A_FIX` | `B2 → B2_FIX` | Kết quả xổ thật (trung thực) |
|---|---|---:|---|---|---|
| **`2026-09-06 MB`** | `deepseek-reasoner` `["45","45"]` (`id=29721`) | `-0,0128` | `['13','98'] → ['13','98']` *(không đổi)* | **`['13','45'] → ['13','98']` *(đổi `#2`!)*** | `45` có về, `98` không về *(khử lỗi kỹ thuật, không cherry-pick)* |
| **`2026-09-06 MT`** | `claude-opus-4-6` `["20","20"]` (`id=29679`) | `-0,0120` | **`['39','20'] → ['39','66']` *(đổi `#2`!)*** | `['39','20'] → ['39','20']` *(không đổi)* | `39, 20, 66` đều trượt (`0/2`) |
| **`2026-09-30 MB`** | `gpt-oss-120b` `["64","64"]` (`id=32157`) | `-0,0230` | `['91','89'] → ['91','89']` *(khử `#3`: `64` từ `0,0494` suýt soán `89` `0,0495` xuống `0,0264`)* | `['91','50'] → ['91','50']` *(không đổi)* | `64` không về; `91` trúng BT |

Đối chứng kỳ sạch `2026-12-28` (`3/3` miền): `a_fix_triggered=False`, `equal_scores_exact=True` cả `3/3`.

### 25.3. Cổng bảo vệ `Pilot C-PROMPT v2.1b` (`9/9` preflight `\$0,00` — **chờ Owner chốt phạm vi `2` model**)

- **Khóa phạm vi:** `--pilot-profile v2.1b` (`claude-opus-4-6` `4096 + L3443` & `gpt-oss-120b` `8192`, `84` cặp dự kiến, `>=72/84` & `>=36/42`/model) **bắt buộc cờ `--confirm-v2-1b-scope-approved`** (đã kiểm `SCOPE_GUARD_RC=1`).
- **Tự tạm dừng riêng model bị cắt (`G9`):** nếu nhánh nào trả `finish_reason="length"`, runner vẫn ghi biên nhận cặp thiếu & tính đủ tiền rồi **khóa `paused_models[model]` bền vững trong `budget_state.json`** — tuyệt đối không âm thầm nâng token hay đổi model giữa đợt (`gpt-oss-120b` vẫn chạy bình thường).
- **Thống kê cắt/trễ tách riêng từng nhánh prompt:** trên `calib_v3` (`opus 3072+L3443`), **`P_FINAL_GOC` cắt `0/1` (`0%`) vs `P_C1` cắt `1/1` (`100%`) → `asymmetric_truncation_warning=True`**. Khi chạy chính thức phải báo riêng từng nhánh để tránh lệch chọn mẫu.
- **Không gọi thêm API trả phí** (`\$0,00` phát sinh; lũy kế giữ nguyên **`\$0,639604`**; `v2.1b` chỉ mở khi Owner chốt dòng duyệt phạm vi `2` model — không hỏi lại key).

### 25.4. Bảng chênh so với §24 & Khôi phục đầy đủ chi tiết `PRJ-NO-DROP-001` (`25/25`, `0/25` đóng)

- **Các mục khôi phục hiển thị rõ trong bàn giao:**
  1. **Phiếu backend `hit_level='G8'` MB** (`S-DASH` tách riêng): `87` dòng lịch sử / `11` dòng `30d` / `2` dòng `28/12` đi vào UI & `gpt_analyzer.py:5088` — sửa dashboard không tự đóng lỗi nhãn backend.
  2. **`S-HT` chưa diễn tập khôi phục**: backup `268,90 MB` đã kiểm đọc & `3/3` DB `quick_check=ok`, **chưa diễn tập khôi phục vào thư mục tạm** (hạn VPS `15/01/2027`, xuất gói `<= 12/01/2027`).
  3. **`S-DASH` tách `2` mốc**: Mốc 1 (điện thoại mở được `2` link) ≠ Mốc 2 (đối soát đúng dữ liệu & lịch sử → mới chốt `D0`).
  4. **`F-ML` còn chờ Owner chốt `A2` hay `B` trước `31/12 20:00 VN`**: nếu giữ lịch `A2`, bắt buộc kiểm SHA live khớp bộ artifact đang phục vụ **sát giờ job `03/01 02:00`**, không dùng biên nhận diễn tập cũ thay thế.
  5. **Giữ rõ các mục đang mở khác:** `F-493 CORE` (chờ Linux lab, chưa cài), `F-539b/c` (giữ DB tới sau `04/01/2027`), `F-545` (chờ phiên hết hạn → đăng nhập lại), `FU-546` (`12/12` bản sao, chưa cài) / `FU-547` (`ĐÃ_PHÁT_HIỆN`), `F-496` (chờ nghiệm thu `7` trang thật), `F-GON` (`RM-20`, `0` xóa, sau `08/01/2027`), và **đủ `6` ngoại lệ**: `QD-056`, `QD-104`, `H0018/H0020/H0021`, `modelVersion`, `12` báo cáo công khai cũ, `FU-550`.

| Mã | Thay đổi so với §24 (`7f07828`) | Bằng chứng mới | Mốc kế tiếp |
|---|---|---|---|
| **`F-TOTAL`** | Gia cố `B-WAVE1` `v1.2` (`V10640` 3 chặng, `__invalid.json`, `--cmd morning-check`, `--cmd daily-report`); kiểm xong **`3` ca trùng lịch sử `F-PROMPT-C`** | `ket_qua_3_ca_trung_lich_su_f_prompt_c_20261229.json` · `ket_qua_selftest_b_wave1_20261229.json` (`6/6`) · `ket_qua_kiem_san_sang_b_wave1_20261229.json` (`READY`) | Kỳ thật **`29/12 15:44 VN`** (`D0`) |
| **`S-DEV`** | Đồng bộ `task-4135` (`19:05`) sang `D0 B-WAVE1 Ngày 1/15`; xác nhận `6` lịch sạch `0` trùng | `manage_task` thay `task-4135` (giữ `task-4496..4499`, `task-4136`) | **`29/12 15:44 / 19:05 VN`** |
| **`F-PROMPT`** | Thêm khóa phạm vi `v2.1b` + tự tạm dừng riêng model bị cắt (`G9`) + thống kê cắt/trễ riêng từng nhánh (`9/9` preflight `\$0`) | `chay_pilot_c_prompt_v2_1.py` (`SCOPE_GUARD_RC=1`, `0` gọi API mới) | Chờ Owner chốt phạm vi `2` model |
| **`F-QT`** | Đăng `V11400 §25`; khôi phục hiển thị backend `G8` MB & diễn tập khôi phục `S-HT` + `6` ngoại lệ | Commit mới trên kho công khai | Rà `6` ngoại lệ `29/12` |
| **`21` mã còn lại** | Không đổi trạng thái (`0/25` đóng hẳn); giữ nguyên đủ mốc `D0/D+1/D+3/D+7` | `00_CHI_MUC_CHINH_S1_REF_CNT.md` Mục `7.A` | Theo lịch từng mã |


---

## 26. Phụ lục cập nhật 29/12 01:48 VN — Ghi nhận `2` quyết định Owner (`Pilot v2.1b` & `Retrain 03/01 A2/B`) · Khai mở chính thức `Pilot C-PROMPT v2.1b` (`2/84 COMPLETE`, `\$0,1931`, dự toán `\$10,33`) · Tự cải tiến Sandbox + Phản biện độc lập & Cổng `A2/B` (`4/4 RM-15`)

> **An toàn trước giờ xổ `29/12`:** **Không** nêu số dự đoán 2 chữ số nào của ngày `2026-12-29`; **không** in khóa API/IP/SSH; **không** sửa `web/`; **không** ghi DB live `vietnix`; **không** tạo lịch trùng `B-WAVE1`; **không** push kho mã riêng.

### 26.1. Hai quyết định Owner vừa chốt (`29/12/2026 01:34:48 VN`)

1. **`Pilot C-PROMPT v2.1b` (`2` model):** **ĐÃ DUYỆT** — `14` ngày (`2026-12-29 → 2027-01-11`), `84` cặp / `168` lượt dự kiến (`>= 72/84` tổng & `>= 36/42`/model), `claude-opus-4-6` `4096 + JSON-only L3443` & `gpt-oss-120b` `8192`, trần cứng `\$25,00` / ngắt `\$22,50` tính cả `\$0,639604` đã chi, không tự gia hạn, không đổi Gemini.
2. **Retrain `03/01/2027 02:00 VN` (`F-ML`):** **ĐÃ DUYỆT `A2` có điều kiện** (checkpoint khớp **100% `28` tệp đang phục vụ sát giờ job** + người trực hậu kiểm `02:20` + người có quyền quyết phục hồi trước `05:00`); **thiếu bất kỳ điều kiện nào ⇒ hoãn riêng kỳ `03/01` theo `B`**, **cấm tự động phục hồi (`auto_restore_allowed=False`)**.

### 26.2. Biên nhận chính thức đầu tiên của `Pilot C-PROMPT v2.1b` (`2026-12-29:MN`, **`2/84 COMPLETE`**, `0` số `29/12`)

- **Đặt `3` lịch tự động tách hẳn giờ `B-WAVE1` (`0` tạo lịch trùng `B-WAVE1`):** `15:18` MN (`task-4690`), `16:38` MT / `17:38` MB (`task-4691`), `18:57` `CHAM_SAU_XO` (`task-4692`).

| Cặp chính thức (`seal_receipt_sha256_16`) | Trạng thái cặp | `P_FINAL_GOC` (`finish` · tok · s · `has_sec` · USD) | `P_C1` (`finish` · tok · s · `has_sec` · USD) | Tổng cặp (gồm `5,5%` phí) |
|---|---|---|---|---:|
| **`v21b:2026-12-29:MN:claude-opus-4-6`** (`8155a143e3af2c7e`) | **`COMPLETE`** (`paused=False`) | `stop` · `1918t` · `40,8s` · `false` · `\$0,0959` | **`stop`** · **`1805t`** · `37,2s` · **`true`** · `\$0,0938` | **`\$0,189646`** |
| **`v21b:2026-12-29:MN:gpt-oss-120b`** (`e7283b7d66bc424a`) | **`COMPLETE`** (`paused=False`) | `stop` · `4444t (4236r)` · `18,5s` · `true` · `\$0,0017` | `stop` · `5289t (5085r)` · `44,0s` · `true` · `\$0,0017` | **`\$0,003428`** |

- **Sổ ngân sách lũy kế thật:** đã chi **`\$0,832677`** (`\$0,639604` cũ + `\$0,193074` Ngày 1 MN), **`0` nửa cặp**, `paused_models={}`, `cost_unknown_halted=False`, `asymmetric_truncation_warning=False` (`0%` cắt ở cả 2 nhánh).
- **Dự toán mới cả đợt `14` ngày từ đơn giá thật Ngày 1:** `41` cặp còn lại `+ 20%` dự phòng retry `+ \$0,8327` đã chi = **`\$10,33`** (thấp hơn một nửa ngưỡng ngắt **`\$22,50`**).

### 26.3. Báo cáo `5` mục tự cải tiến Sandbox có Subagent phản biện độc lập (`research` `524494c0`)

| Vòng | Vấn đề gì | Đã thử những gì | Số trước → sau | Agent phản biện kiểm được gì | Đã áp dụng vào nhánh nào |
|---|---|---|---|---|---|
| **1. `Pilot v2.1b` prompt** | `user_body` từ `CTX-20.0` đã chứa `_KY_LUAT_HINH_THUC`, nhưng `build_pair_prompts()` nối thêm lần `2` ⇒ câu ép `1` số lọt **`2` lần vào `P_C1`** (gây mâu thuẫn nội tại & cắt `length` ở `3072t`) | Khử lặp `_KY_LUAT_HINH_THUC`, tách câu ép `1` số khỏi stem chung, khớp thứ tự `gpt_analyzer.py:L6125–6130`, đối chiếu byte-for-byte `3` hằng AST với `vietnix` (`EXACT_MATCH_3_OF_3=True`) | `KL`: `[2,2] → [1,1]`; câu `1` số: **`[3,2] → [1,0]`**; Opus `calib_v3 → v21b Day-1`: **`OK/ERROR` (`3072t` cắt, `\$0,2235`) → `COMPLETE` (`1805t` stop, `\$0,1896`)** | **`PASS_CLEAN_TO_OPEN_DAY1`** (không rò sau cutoff, khớp `L3443`); phát hiện lỗi nhỏ `if/elif` che `length` khi `LATE` → đã vá ngay (`9/9` preflight `\$0`) | Áp dụng thẳng vào **`Pilot C-PROMPT v2.1b`** trước khi mở Cặp `1/84` |
| **2. Sandbox `B-Addon` (`444` ô)** | Kiểm xem có nên thêm `S_A_NO_V10640`, `S_B2_MB_CNT_ST`, hoặc bản ghép `S_B2_D6_HYBRID` cạnh `B2_EQ_ELIG` đơn giản | Chạy đối chứng 1-yếu-tố trên `DEV 276` · `RETRO 159` · `CLEAN 156` · `VIEWED 9` | `S_B2_D6_HYBRID`: `DEV 112/163 → RETRO 55/89` (`zBT=+0,33`, đảo dấu!); `S_B2_MB_CNT_ST`: không hơn có ý nghĩa so `B2` (`ST +3/-2` `p=0,65`); `S_A_NO_V10640`: đổi dấu `DEV -4` vs `RETRO +1` | **Phát hiện lỗi fallback `[:2]` làm `B2` lệch ảo `61→62` (`z=+1,93→+2,13`)** → đã sửa về full `a_rank` (`61/96` khớp `chuan_hoa`). Phán quyết: **`BỎ` `D6_HYBRID` & `MB_CNT_ST`**; `B2`/`NO_V10640` `CHƯA_ĐỦ_BẰNG_CHỨNG` | **Không mở `B_SANDBOX_SIDE_v1`**; giữ gọn `7` nhánh `B-WAVE1` đã khóa |

### 26.4. Cổng `A2 / B` cho Retrain `03/01/2027 02:00 VN` (`kiem_cong_a2_hoac_b_retrain_20270103.py`)

- **Kiểm thử `RM-15`:** **`4/4 PASS`** (`T1` đủ 3 điều kiện ⇒ `READY_FOR_A2`; `T2` lệch SHA ⇒ `HOLD_B`; `T3` thiếu người duyệt phục hồi trước `05:00` ⇒ `HOLD_B`; `T4` cố bật `auto_restore_allowed=True` ⇒ **`AUTO_RESTORE_FORBIDDEN`**).
- **Kiểm sống `vietnix` (`29/12 01:41`):** `live_manifest_sha16=2da443c2887ca9aa` (`28/28`) vs `model_checkpoints/20261227_020000__pre_retrain` **`87b9de72d1e4a38b`** (`checkpoint_matches_live_28=False`, do là ảnh TRƯỚC lượt học `27/12`); `patch_fu493_pause_caller.diff` `apply --check` **`True`**. Hiện trạng: **`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`** (thiếu checkpoint khớp bộ đang phục vụ sát giờ & xác nhận người quyết phục hồi trước `05:00` — hạn **`31/12 20:00 VN`**).

### 26.5. Bảng chênh so với §25 (`0d30096`) & Nhắc giữ nguyên `25/25` (`0/25` đóng) + `6` ngoại lệ

- **`F-PROMPT`:** đã duyệt phạm vi `2` model `v2.1b`, sửa lỗi lặp `_KY_LUAT_HINH_THUC` (critic `PASS`), **`2/84 COMPLETE`** (`\$0,832677` lũy kế, dự toán `\$10,33`), đặt `3` lịch `15:18 / 16:38 & 17:38 / 18:57` (`task-4690..4692`).
- **`F-ML`:** dựng xong cổng `A2/B` (`4/4 RM-15`, `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` tới khi đủ checkpoint sát giờ + người quyết phục hồi trước `05:00`, hạn `31/12 20:00`, `auto_restore_allowed=False`).
- **`S-KEY`:** ghi nhận trung thực **`v2.2` đã dừng ở `3/15` — KHÔNG lấy `"0 lỗi trên 0 lượt gọi"` làm bằng chứng đạt mốc `D+3`/`D+7`**.
- **`F-TOTAL` / `S-DEV`:** `B-WAVE1 v1.2` giữ nguyên `4` cron (`task-4496..4499`, `0` lịch trùng), chờ biên nhận khóa thật đầu tiên **`15:44 VN`** hôm nay; `task-4610` (`19:05`) & `task-4136` (`22:48` `S-DASH`) giữ nguyên.
- **Giữ rõ không rơi:** **backend `hit_level='G8'` MB** (`87` dòng lịch sử / `11` dòng `30d`), **`F-493 CORE` chờ Linux lab**, **`S-HT` chưa diễn tập khôi phục**, `S-DASH` tách `2` mốc (mở link ≠ đối soát dữ liệu `D0`), `F-539b/c`, `F-545`, `FU-546/547`, `F-496`, `F-GON`, và đủ **`6` ngoại lệ** (`QD-056`, `QD-104`, `H0018/H0020/H0021`, `modelVersion`, `12` báo cáo công khai cũ, `FU-550`).

---

## 27. Phụ lục cập nhật `29/12 09:45 VN` — Kiểm toán phép đo động `Pilot v2.1b`, bắt 2 lỗi sắp nổ trước `16:38 MT`, bằng chứng `F-KEY D+3 ĐẠT`, `F-BT` nửa sáng & mốc chốt `Retrain 03/01` (`$0,00` API mới, `0` rò số dự đoán `29/12`)

> **Tuân thủ cứng:** `0` nêu số dự đoán 2 chữ số của ngày `2026-12-29` trước giờ xổ (`16:15 MN / 17:15 MT / 18:15 MB`), `0` khóa API / IP / SSH, `0` sửa `web/`, `0` ghi live `vietnix`, `0` gọi API trả phí mới trong sáng nay (`\$0,00`).

### 27.1. Bảng trạng thái kỳ thật `A/B` (`B-WAVE1`) tại `09:45 VN` ngày `29/12`
- **Biên nhận `SEAL` kỳ thật:** **`0/45`** · **Ô đã chấm `BT/ST`:** **`0/45`** *(không báo lại «sẵn sàng» thay cho kết quả thật; không tính replay/pilot thay thế)*.
- **Lịch khóa & chấm kỳ đầu tiên hôm nay (`29/12`):** `MN` khóa `15:44` → chấm `16:46` · `MT` khóa `16:57` → chấm `17:46` · `MB` khóa `17:57` → chấm `18:52`.
- **Sửa mốc đọc đủ `15` ngày (`spec_b_wave1_locked_20261229.json`):** `29/12/2026` là **Ngày 1/15** ⇒ **`12/01/2027` là Ngày 15/15** (`10–11/01` chỉ là giữa đợt Ngày 13–14/15; đọc tổng kết đủ `15` ngày vào **`13–14/01/2027`**).
- **Gia cố `chay_ung_vien_b_song_song.py v1.2.1`:** khóa tiến trình HĐH không chặn (`b_wave1_active.lock`) + nhật ký `b_wave1_run_log.jsonl` (`started_at_vn`, `ended_at_vn`, `duration_sec`, `actions`) — **`7/7` ca selftest `RM-15` ĐẠT**.

### 27.2. Số cặp `Pilot C-PROMPT v2.1b` hoàn chỉnh & kiểm toán phép đo động thực tế
- **Tiến độ:** **`2/84` cặp hoàn chỉnh** (`2026-12-29:MN` — `claude-opus-4-6`: `1/42`, `gpt-oss-120b`: `1/42`; `0/84` đã chấm vì chưa qua giờ xổ `16:15`), `0` nửa cặp, `paused_models={}`, chi lũy kế **`\$0,832677`** (mức `\$10,33` mới là dự toán từ `2` cặp đầu; giữ ngắt `\$22,50` / trần `\$25,00`).
- **Kiểm toán lệnh khởi chạy kép `MN` (`budget_ledger.jsonl`):** `16` sự kiện = **`8` cặp `OPEN_PAIR` / `SETTLE_PAIR` khớp `1–1`**, mỗi cặp chính thức `v21b` mở & tất toán **đúng `1` lần** (`\$0,18964601` + `\$0,00342751`), `2` tệp biên nhận chính thức, `0` mở lặp, `0` nửa cặp; lệnh đầu thiếu `--pair-prefix v21b` bị chặn ngay tại `DUPLICATE_PAIR_ID` (`0` HTTP call, `\$0,00`).
- **Kiểm toán bất biến 1-biến-1-lần trên `prompt_sent_verbatim` đã lưu:** `stored_verbatim_hashes_match = true`, **`single_clause_delta_on_stored_verbatim.ok = true`** trên cả `2/2` biên nhận (`system_prompt` `5.952 == 5.952`; `user_prompt` `9.016` vs `9.340` chỉ khác điều khoản số phụ `139` vs `463` ch).
- **Đối chiếu động với ca sáng `FINAL 2026-12-29:MN` (`prediction_trace.jsonl`: `14.540` ch, SHA `809552d11b2e7b96...`, `3/3` model khớp byte-for-byte, `contam_hits=0`; `opus` `id=39895` & `gpt-oss` `id=39897` trên `FINAL` đều `pick_count=1`):**
  - **Khớp động:** `ctx_pack = 584 == 584` ch; `không tính: Bến Tre`, đài chơi `Bạc Liêu, Vũng Tàu`; `PHASE_FIRST_CONTRACT_MODELS` không áp dụng cho `gpt-oss-120b` sáng nay (`0` ch).
  - **`2` lệch động đã bắt được ở `2026-12-29:MN` (`REGIME_0` — vẫn hợp lệ A/B nội bộ, không ghi đè, không gọi lại):**
    1. `system_prompt`: Pilot `MN` dùng hằng AST `SYSTEM_PROMPT_THUAN` (`Strength ≥ 7: CHỐT HẠ 1 SỐ`), trong khi `FINAL` sáng `29/12` gọi `build_system_prompt(rules, thuan=True)` từ `17` rule DB (**`Strength ≥ 8: CHỐT HẠ 1 SỐ`**).
    2. `user_prompt` (`3.447` vs `3.543` ch, chênh `96` ch): snapshot đầu `MN` thiếu `_attach_owner_priority_meta` (`NGUỒN ?`) thay vì `NGUỒN 1 MB(D-1) · NGUỒN 2 MT(D-1) · NGUỒN 3 MN(D-1)`.
  - **`2` lỗi runtime sắp nổ lúc `16:38 MT` đã phát hiện & vá kịp bằng kiểm thử RO thật:** đổi `python3` → `/root/Lottery_AI_Test/venv/bin/python3` (tránh `ModuleNotFoundError: apscheduler`) và đổi `EXCLUDED_STATIONS_BY_REGION_WEEKDAY` → `EXCLUDED_PLAY_STATIONS_BY_SLOT` (đã test RO `MN/MT/MB` đạt `rc=0`).
  - **Nâng cấp cho `82/84` cặp còn lại từ `2026-12-29:MT` (`REGIME_1`):** trích động `build_system_prompt(analysis_rules, thuan=True)` (`SHA 2c7a613e...`, `Strength ≥ 8`), khóa HĐH không chặn (`pilot_v2_1b_active.lock`), nhật ký `started_at_vn / ended_at_vn / duration_sec / upstream_coverage_at_extract`, cổng đủ đài chính xác theo thứ trừ `Bến Tre` + kiểm giải không rỗng, tách điểm `scores_by_model` & `scores_by_regime` (**`10/10` preflight dry-run ĐẠT, `\$0,00`**).

### 27.3. Kết quả từng mốc đến hạn trong ngày `29/12` (tới `09:45 VN`)
| Mục | Kết quả thực tế tại `09:45 VN` | Còn chờ |
|---|---|---|
| **`F-KEY` `D+3`** | **`ĐẠT`** (`05:15:42`, `gpt-oss-120b` `id=39897`, `5.417` reasoning tokens, `openrouter_http_200=1`, `final_bundles.id=1520` `ACTIVE`, `0` lỗi `401/402/403/429`, `0` fallback, `0` Traceback, `0` alerts) | **`D+7 = 02/01/2027`** |
| **`F-BT` `D0`** | **Nửa trước xổ ĐẠT (`1/2` — chưa chốt `D0`):** `05:15:00` `[V2.4] Deep Focus: Thứ Ba, target=MN, đài=[Bạc Liêu, Vũng Tàu]` (`3/3` AI), `25/25` dự đoán sáng, `0` Traceback | `19:05` sau xổ kiểm thô giữ `Bến Tre` & chấm loại `Bến Tre` |
| **`S-KEY`** | **Sửa trung thực:** **KHÔNG** lấy `Pilot v2.1b` thay thế `D+3/D+7` của `SHADOW_V2 v2.2` đã dừng ở `3/15` (`CHƯA_ĐỦ_D3_D7_DO_V2_2_DỪNG_Ở_3_15`) | Quyết định đóng sổ lịch sử `v2.2` |
| **`F-539a` `D+1`** | Chưa đến giờ xổ | `19:05` kiểm `6/6` đài & cách ly |
| **`F-545` / `F-546`** | `access.log` sáng `29/12` (`0` IP): `4` lượt `GET /login?next=... 200`, `0` `POST /api/login 200`; `3` lượt `POST /api/login 401` (`01:44:17–19`) | Phiên đăng nhập lại `200` thật cho `FU-545`; duyệt riêng `FU-546` |
| **`S-DASH`** | Chưa cài | Đêm `29/12 22:48–23:27` (tách Mốc 1 mở link vs Mốc 2 dữ liệu/lịch sử) |
| **`F-ML` (`Retrain 03/01`)** | **`live_job_currently_paused_on_vps = false`** (`HOLD` chưa hoãn job trên VPS; `20261227_020000__pre_retrain` khác `2da443c2887ca9aa` vì chụp trước `27/12`, không phải lỗi model; `pause_patch_apply_check_ok=true`, `auto_restore_allowed=false`) | Đã lập phiếu `6` mục Phương án B (lưu ý bẫy `8` ngày `04/01 06:30`) + đặt lịch **`31/12 19:20 VN`** trước hạn `20:00` |
| **Mục mở khác** | `25/25` mã cố định, `0/25` đóng; giữ mở backend `G8` MB, `F-493 CORE` Linux lab, diễn tập khôi phục `S-HT` (`<= 12/01`), `F-496`, `F-539b/c`, `F-GON`, `6` nhóm ngoại lệ `F-QT` | Theo dõi đủ `D+7` |

---

## 28. Phụ lục cập nhật `29/12 10:12 VN` — Tiền kiểm nhãn nguồn `MT/MB` + cổng `G11`, tách `REGIME_0` (giữ nguyên `72/36`), nhánh `04/01 06:30`, chuỗi `4` cặp `303 → 200` `F-545` & đủ `D+3 = 31/12` `F-539a` (`$0,00` API mới, `0` rò số `29/12`)

### 28.1. Trạng thái kỳ thật tại `10:12 VN` (trước `15:44 / 16:38 / 19:05`)
- **`B-WAVE1` (`v1.2.2`, `7/7` selftest):** **`0/45` phiếu khóa, `0/45` ô chấm** (chưa tới kỳ đầu `MN 15:44`). Đã nâng `run_daily_report` xuất đủ `a_bundle_id`, `a_locked_at`, `b_sealed_at_vn`, `b0_equals_a_live`, `a_fix_triggered`, `b2_fix_triggered`, `changed_branches_vs_a`, `bt_st_vs_a_summary` (chỉ sau khi có `__score_v1.json`) và ghi rõ lý do mất ô nếu bị khóa tiến trình / trễ cutoff (`0` chạy bù sau xổ). Ngày 1 = `29/12` ⇒ Ngày 15 = `12/01/2027` (vẫn báo từng kỳ ngay sau chấm hằng ngày).
- **`Pilot C-PROMPT v2.1b`:** **`2/84` toàn đợt** ở **`REGIME_0`** (`2026-12-29:MN`, tính đủ chi phí `\$0,832677` lũy kế, giữ ngắt `\$22,50`, **KHÔNG gộp vào kết luận chính bám `FINAL` live**); **`0/82` ở `REGIME_1`** (chờ `MT 16:38 / MB 17:38`).

### 28.2. Bằng chứng 4 điểm đã khóa chặt vào code & sổ (`$0,00` gọi thử)
1. **Nhãn nguồn `MT/MB` & cổng `G11` trên `prompt_sent_verbatim` (`ket_qua_xac_minh_nhan_nguon_mt_mb_va_chuoi_303_20261229.json`):**
   - Tiền kiểm hàm trích trên dữ liệu lịch sử `2026-12-28` (`0` gọi AI): **`MT`** (`15.203` ch, SHA `49106267d4e538d9...`, `NGUỒN 1..4`, `0` `NGUỒN ?`) và **`MB`** (`15.352` ch, SHA `00daa6ed7ae02dc4...`, `NGUỒN 1..5`, `0` `NGUỒN ?`) **khớp `100%` byte-for-byte với `prediction_trace.jsonl` của `FINAL` live `28/12`**.
   - Đã thêm cổng fail-closed **`G11_REGIME1_VERBATIM_STRENGTH8_AND_NUMBERED_SOURCES`** trong `chay_pilot_c_prompt_v2_1.py` (**`11/11` dry-run ĐẠT**): từ `MT 16:38` & `MB 17:38` chiều nay, kiểm trực tiếp trên `prompt_sent_verbatim` cả `2` nhánh phải có **`Strength ≥ 8`**, **`0` `NGUỒN ?`** và **đủ nhãn nguồn đánh số theo miền**.
   - Tách riêng trong `van_hanh_pilot_v2_1b_tu_dong.py`: **`primary_regime1_final_aligned`** (**giữ nguyên ngưỡng đủ mẫu đã duyệt `>= 72` tổng & `>= 36`/model, `0` hạ ngưỡng**), tách khỏi `regime0_internal_ab_only_not_final_aligned`; lỡ cutoff / thiếu nguồn ghi `__missing.json` (`0` gọi bù).
2. **`F-ML` `Retrain 03/01` & nhánh `THRESHOLD_DAYS=8` sáng `04/01`:**
   - Xác minh `root` crontab thật trên `vietnix`: `30 6 * * * ... _v10646_retrain_guard.py`. Từ `mtime` bộ `28` tệp (`27/12 02:03:06`): `03/01 02:00` = `7,00d`, `03/01 06:30` = `7,19d` (`FRESH_SKIP`), **`04/01 06:30` = `8,19d > 8,0d`** ⇒ **sẽ tự chạy bù ngoài dự kiến** nếu không chặn backstop của chính kỳ `03/01`.
   - `live_job_currently_paused_on_vps = false`. Tại `task-4825` (`31/12 19:20 VN`), thiếu `A2` ⇒ **thực thi thật Phương án B đêm `31/12 22:48–23:27`** (không chỉ kiểm patch!), hậu kiểm **`03/01 02:20` + `04/01 06:40`**. **Ranh giới quyền:** chỉ bao phủ chu kỳ `03/01` — **CẤM tự mở rộng quyền hoãn sang kỳ `10/01` (`age=14,00d`) và CẤM tự phục hồi** (trước `08/01 20:00` trình Owner quyết riêng `10/01`).
3. **`F-545` & `FU-546` (`access.log` `29/12`, `0` IP):**
   - Thống nhất `4` lượt `303` và `4` lượt `GET /login?next=... 200` là **cùng `4` cặp `Bước 1 → Bước 2`** (`01:09:32–38` `/choi`; `01:17:17–20` `/monitoring`; `01:17:25` `/monitoring`; `01:17:26` `/choi`); **`Bước 3 (POST /api/login 200) = 0`**, **`Bước 4 (về trang đích 200) = 0`**.
   - `3` lượt `POST /api/login 401` (`01:44:17–19`) đến từ cùng `1` phiên ẩn danh không có `?next=` (`< 5` ngưỡng khóa) — **chưa chứng minh nguyên nhân là `FU-546`**.
4. **`F-539a` — khôi phục đủ `4` mốc (không rút gọn mất `D+3`):**
   - **`D0 = 28/12 ĐẠT` · `D+1 = 29/12 CHỜ (19:05)` · `D+3 = 31/12 CHỜ` · `D+7 = 04/01/2027 CHỜ`**.
   - Các mốc còn mở giữ nguyên: `F-BT` (đợi đủ 2 nửa sau `19:05` mới chốt `D0`), `F-KEY` (`D+3 ĐẠT`, chờ `D+7 = 02/01`), `S-KEY` (`KHÔNG_ĐỦ_D3_D7_DO_V2_2_DỪNG_SỚM_3_15`), `F-496` (7 trang thật), `S-DASH` (`22:48` tách mở 2 link vs đối soát dữ liệu), phiếu backend `G8` MB, `F-493 CORE`, diễn tập khôi phục `S-HT` (`<= 12/01`), `6` nhóm ngoại lệ `F-QT`.


---

## 29. Phụ lục cuối ngày `29/12/2026 19:10 VN` — Gói đối chiếu Ngày `1/15` (`B-WAVE1` `3/45` `SCORED_OK`) · `Pilot C-PROMPT v2.1b` Ngày `1/14` (`REGIME_1` `2/82`, `gpt-oss-120b` tự tạm dừng do `Crusoe length`) · `F-BT D0` (`2/2` nửa ĐẠT) · `F-539a D+1` ĐẠT · `F-KEY D+3` ĐẠT

> **Đính chính ngữ cảnh lịch (quan trọng):** Ngày `29/12/2026` là **Ngày `1/15`** của đợt `B-WAVE1` (`2026-12-29 → 2027-01-12`, **`3/45` ô đã chấm, `42/45` ô chưa đến ngày — KHÔNG phải kết thúc chu kỳ hay thiếu ô**), và **Ngày `1/14`** của `Pilot C-PROMPT v2.1b` (`2026-12-29 → 2027-01-11`). Trước đó kho công khai chỉ có `§28 (aabadef)` chụp lúc `10:12 VN` (trước giờ khóa/xổ chiều). **Không có gọi API mới (`\$0,00`), không sửa `web/`, không ghi DB `vietnix`, không push kho mã riêng.**
> **Thư mục bằng chứng gốc kèm cùng commit:** [`evidence_ngay1_20261229/`](evidence_ngay1_20261229/) — gồm `ma_tran_45_o_b_wave1_den_20261229.json`, `6` tệp biên nhận write-once `B-WAVE1__2026-12-29__{MN,MT,MB}__{seal,score_v1}.json`, `pilot_v2_1b_tong_hop_ngay1_20261229.json` (đã lược toàn văn prompt/raw response & `0` khóa API), và `kiem_toan_1905_fbt_d0_f539a_d1_20261229.json`.

### 29.1. Phần 1 — `Shadow B-WAVE1 vs FINAL A` (Ma trận `45` ô, `3/45` Ngày 1 `SCORED_OK`, tái chấm độc lập khớp `100%`)

- **Tổng hợp ma trận `45` ô (`2026-12-29..2027-01-12 × MN/MT/MB`):** **`3/45` `SCORED_OK`** · **`0` invalid** · **`0` missing** · **`0` overlap** · **`42/45` `CHUA_DEN_NGAY`**.
- **Neo runtime thực tế `3/3` miền giống hệt nhau:** `lottery_pid=1016842` · `serving_28_manifest_sha16=2da443c2887ca9aa` (`28/28`) · `main_py_lf_sha16=8a9a9040d0f1bce4` · `gpt_analyzer_lf_sha16=2563a60cad355d7a` · `station_identity_lf_sha16=245822c600701287` · `b0_equals_a_live=true` (`3/3`) · `a_fix_triggered=false` (`3/3`) · `b2_fix_changed_vs_b2=false` (`3/3`).
- **Tái chấm độc lập từ bảng thô `lottery_results` (`mode=ro`, loại `Bến Tre` cho MN Thứ Ba):** **`independent_rescore_all_exact_match = true`** (`3/3` miền, `7/7` nhánh).

| Miền (`29/12`) | `bundle` · khóa `A` · phủ lock | Giờ khóa `B` (< cutoff) | `B0==A` · `A-Fix` · đuôi hợp lệ | `A_LIVE` / `B0` / `A_FIX` | `B1_D6_CAP40` | `B2_EQ_ELIG` / `B2_FIX` | `B3_CNT_S1` |
|---|---|---|---|---|---|---|---|
| **MN** *(loại Bến Tre)* | `1520` · `15:43:01` · **`BT=✓, ST=✗`** *(ST thăm dò)* | `15:44:14` (`< 15:45`) | `✓` · `False` · `26` | `81–10` (`BT 0, ST 0/2`) | `45–13` (`BT 0, ST 0/2`) | `81–10` (`BT 0, ST 0/2`) | `10–81` (`BT 0, ST 0/2`) |
| **MT** | `1522` · `16:56:01` · `BT=✓, ST=✓` | `16:57:10` (`< 16:58`) | `✓` · `False` · `28` | `24–18` (`BT 0, ST 1/2`) | **`18–24` (`BT 1 ★, ST 1/2`)** | `24–18` (`BT 0, ST 1/2`) | `24–82` (`BT 0, ST 0/2`) |
| **MB** | `1524` · `17:56:02` · `BT=✓, ST=✓` | `17:57:10` (`< 17:58`) | `✓` · `False` · `24` | `83–10` (`BT 0, ST 0/2`) | `52–83` (`BT 0, ST 0/2`) | `83–33` (`BT 0, ST 0/2`) | `33–83` (`BT 0, ST 0/2`) |

- **Cộng dồn mô tả Ngày `1/15` *(chưa đủ mẫu kết luận)*:** **`A_LIVE` / `B0` / `A_FIX` / `B2` / `B2_FIX`**: `BT 0/3 · ST≥1 1/2` (mẫu có khóa `MT+MB`) · **`B1_D6_CAP40`**: `BT 1/3 · ST≥1 1/2` (`WIN_OVER_A` `BT` tại `MT`, nhờ đảo `18` `Quảng Nam Giải nhất: 41618` lên `#1`) · **`B3_CNT_S1`**: `BT 0/3 · ST≥1 0/2` (`LOSE_TO_A` `ST` tại `MT`).
- **Tỷ trọng họ điểm thô `ML_TREE_META`:** `MN 61,8%` · `MT 54,9%` · `MB 65,9%` (đều kích hoạt trần mềm `b1_cap_triggered=true` ở `B1`).
- **Chứng nhận `MN 29/12` áp đúng cùng phạm vi `F-BT` cho CẢ `FINAL` lẫn mọi nhánh `Shadow` (`Bạc Liêu + Vũng Tàu`, loại `Bến Tre`):**
  - **Các số CHỈ trúng tại `Bến Tre` (đã bị loại đồng nhất trên cả `FINAL` và `Shadow`):** `81` (`Giải năm: 3981`, số `#1` của `FINAL A_LIVE`/`B0`/`A_FIX`/`B2`/`B2_FIX` và `#2` của `B3`), `13` (`Giải tư: 91313`, số `#2` của `B1`), `24` (`Giải nhì: 84824`). **Không số nào trong số này về ở `Bạc Liêu` hoặc `Vũng Tàu`.**
  - **Số nhánh Shadow cứu được `MN 29/12`:** **`0/7`** (`mn_any_shadow_branch_rescued=false` — cả `7/7` nhánh đều `LOSE 0/2`).
  - **Chi tiết đài trúng hợp lệ `MT`/`MB`:** `MT`: `18` (`Quảng Nam: Giải nhất 41618`), `24`/`82` trượt cả 2 đài; `MB` (`Quảng Ninh`): `81` về `Giải bảy: 81`, còn `83, 10, 52, 33` đều trượt.

### 29.2. Phần 2 — `Pilot C-PROMPT v2.1b` Ngày `1/14` (tách chặt `REGIME_1` vs `REGIME_0`, giữ nguyên cổng `72/36`)

- **Sổ ngân sách (`budget_state.json` & `23` sự kiện `budget_ledger.jsonl`, `11` OPEN / `11` SETTLE):** đã chi lũy kế **`\$1,264753` / ngưỡng ngắt `\$22,50` (trần cứng `\$25,00`)**, **`0` nửa cặp**, `cost_unknown_halted=false`, `cells_waiting={}`.

| Cặp chính thức (`receipt_sha256_16`) | `REGIME` | Trạng thái | `P_FINAL_GOC` (`provider` · `tok/max` · `finish` · `pick`) | `P_C1` (`provider` · `tok/max` · `finish` · `pick`) | `G11` · `diff_guard` | Chi phí (USD) |
|---|---|---|---|---|---|---:|
| `MN:claude-opus-4-6` (`20215ff1bab49f14`) | `REGIME_0` | `COMPLETE` | AWS · `1918(0r)/4096` · `stop` · `(80, None)` | AWS · `1805(0r)/4096` · `stop` · `(80, 29)` | `N/A` · `✓` | `\$0,189646` |
| `MN:gpt-oss-120b` (`19da92eb35e9b940`) | `REGIME_0` | `COMPLETE` | PrimeIntellect · `4444(4236r)/8192` · `stop` · `(70, 89)` | Crusoe · `5289(5085r)/8192` · `stop` · `(70, 97)` | `N/A` · `✓` | `\$0,003428` |
| `MT:claude-opus-4-6` (`370dc9baf52e6dce`) | **`REGIME_1`** | `COMPLETE` | AWS · `1693(0r)/4096` · `stop` · `(18, None)` | AWS · `2463(0r)/4096` · `stop` · `(58, 92)` | **`✓ (4/4)` · `✓`** | `\$0,205276` |
| `MT:gpt-oss-120b` (`212375459dfaad8c`) | **`REGIME_1`** | **`INCOMPLETE` → tự tạm dừng** | **`Crusoe` · `8192(8189r)/8192` · `length` · `INVALID_JSON`** | **`Google` · `3635(2950r)/8192` · `stop` · `(18, None)`** | **`✓ (4/4)` · `✓`** | `\$0,004468` |
| `MB:claude-opus-4-6` (`3c673eb6a55c3f39`) | **`REGIME_1`** | `COMPLETE` | AWS · `1982(0r)/4096` · `stop` · `(58, None)` | AWS · `2768(0r)/4096` · `stop` · `(58, 94)` | **`✓ (5/5)` · `✓`** | `\$0,222332` |

*(Ghi chú chi tiết MB: `MT` gọi `16:47:07 → 16:49:07` `< 16:58`; `MB` gọi `17:38:43 → 17:40:14` `< 17:58`; `MB gpt-oss-120b` được bỏ qua sạch vì đang `paused_models`.)*

- **Điểm tách riêng theo `REGIME` *(không gộp `REGIME_0` vào kết luận chính; giữ nguyên cổng `>= 72` tổng & `>= 36`/model)*:**
  - **`primary_regime1_final_aligned` (`n=2/82`, chỉ `claude-opus-4-6` ⇒ `KHONG_DU_MAU`):** `P_FINAL_GOC` (`has_sec=0/2`): **`BT 1/2 (50%) · ST≥1 1/2 (50%)`** (`18` trúng `MT Quảng Nam G1:41618`) · `P_C1` (`has_sec=2/2`): **`BT 0/2 · ST≥1 0/2`**, `sec_rescue=0/2`.
  - **`regime0_internal_ab_only_not_final_aligned` (`MN n=2` Opus + GPT-OSS, KHÔNG gộp):** `P_FINAL_GOC` (`has_sec=1/2`): `BT 0/2 · ST≥1 1/2` (`sec_rescue=50% / 100%`) · `P_C1` (`has_sec=2/2`): `BT 0/2 · ST≥1 1/2` (`sec_rescue=50% / 50%`).
- **Tỷ lệ cắt/trễ từng nhánh:** `claude-opus-4-6`: `0/3` cắt & `0/3` trễ ở cả `2` nhánh (`asymmetric_truncation_warning=false`). `gpt-oss-120b`: `P_FINAL_GOC` **`1/2` cắt (`50%`)**, `P_C1` `0/2` cắt (`asymmetric_truncation_warning=true`) — lưu ý trên `MT`, nhánh bị cắt định tuyến vào **`Crusoe`** (`8189/8192` reasoning tokens), còn nhánh `stop` định tuyến vào **`Google`** (`2950/8192`). **Đang chờ Owner quyết định giữ tạm dừng `gpt-oss-120b` để `claude-opus-4-6` chạy sạch trọn `14` ngày** (không tự nâng `max_tokens` giữa đợt).

### 29.3. Phần 3 — Kiểm toán `FINAL A` & vận hành mốc `19:05 VN` ngày `29/12`

| Mã | Kết quả kiểm thật `29/12 19:05+ VN` (`vietnix` `mode=ro`, `PID 1016842`) | Lộ trình `7` ngày (`0` đóng non) |
|---|---|---|
| **`F-BT`** | **`D0 = 29/12 ĐẠT` (`2/2` nửa):** sáng `05:15` `[V2.4] Deep Focus: Thứ Ba, target=MN, đài=[Bạc Liêu, Vũng Tàu]`; sau xổ `lottery_results` thô **vẫn giữ `Bến Tre` (`id=16278`)**, `[VERIFY-BUNDLE] MN: bach_thu=LOSE, lo2=LOSE`, `81` (`G5:3981`) & `13` (`G4:91313`) chỉ trúng ở `Bến Tre` bị loại đúng luật; `MT`/`MB` hoạt động bình thường (`MT bundle=1522 verified 17:31:03`, `MB bundle=1524 verified 18:31:33`). | `D0=29/12 ĐẠT` · `D+1=30/12` · `D+3=01/01` · `D+7=05/01` |
| **`F-539a`** | **`D+1 = 29/12 ĐẠT`:** ghi đủ `6/6` đài (`id=16278..16283`), `quarantine_total=0`, `quarantine_today=[]`, `quarantine_logs_1500=0`, `traceback_all_today=0`, `traceback_1500=0`, `alerts_today=0`. *(Lưu ý trung thực: chưa có ca dữ liệu sai tự nhiên kích hoạt cách ly.)* | `D0=28/12 ĐẠT` · `D+1=29/12 ĐẠT` · `D+3=31/12` · `D+7=04/01` |
| **`F-KEY`** | **`D+3 = 29/12 ĐẠT` trọn ngày:** `openrouter_auth_err_all_today=0`, `openrouter_auth_err_1500=0` (gọi sáng `05:15:42` `HTTP 200`, `5.417` reasoning tokens + chiều sạch). | `D0=26/12` · `D+1=27/12` · `D+3=29/12 ĐẠT` · `D+7=02/01` |
| **`F-545`** | **Chưa nghiệm thu:** `access.log` `29/12` (`2.094` dòng, `0` IP): `login_next_200=8`, **`post_login_200=0`**, `post_login_401=3` (`< 5` ngưỡng `FU-546`, chưa chứng minh liên quan `FU-546`). | Chờ chuỗi `4` bước phiên admin thật |
| **`F-ML`** | **`retrain_pause_flag_exists=false`** (`live_job_currently_paused_on_vps=false`). `task-4825` (`31/12 19:20 VN`) sẽ kiểm `A2` trước, **CHỈ thực thi `B` nếu `A2` thiếu**; nếu dùng `B`, giữ cron `06:30` hoạt động, chặn riêng chạy bù kỳ `03/01`, hết hiệu lực đêm `09/01 22:48–23:27 VN`. | `task-4825` `31/12 19:20 VN` |
| **`S-DASH`** | **Chưa cài:** hẹn khung đêm **`29/12 22:48–23:27 VN`** (`task-4136`, có điều kiện riêng `S-DASH v1.2`). Tách riêng **Mốc 1** (truy cập `2` link) vs **Mốc 2** (dữ liệu & lịch sử). Phiếu backend `hit_level='G8'` MB vẫn mở riêng. | `task-4136` `29/12 22:48 VN` |
| **`S-LIVE v2.2`** | **Xác nhận dừng sạch:** `SV2_WAVE1_STOPPED_EARLY_20261229.json`, `0` thư mục/lượt chạy `2026-12-29` mới (`confirmed_zero_new_v2_2_runs=true`). | Đã chuyển sang `B-WAVE1` |

### 29.4. Phần 4 — Bảng quyết định tạm thời Ngày `1/15` & `PRJ-NO-DROP-001` (`25/25`, `0/25` đóng)

| Hạng mục | Đề xuất trạng thái quyết định (`đưa vào FINAL B / giữ nguyên A / loại / chưa đủ bằng chứng`) | Lý do ngắn gọn |
|---|---|---|
| **`B1_D6_CAP40`** | **`chưa đủ bằng chứng`** *(tiếp tục đo `B-WAVE1` tới `12/01/2027`)* | Ngày `1/15` dẫn đầu mô tả (`BT 1/3 · ST 1/2` vs `A 0/3 · 1/2`), nhưng `n=3/45` quá nhỏ |
| **`B2_EQ_ELIG` / `B2_FIX` / `A_FIX`** | **`chưa đủ bằng chứng`** *(tiếp tục đo `B-WAVE1`)* | Ngày `1/15` bằng `A_LIVE` (`BT 0/3 · ST 1/2`), `a_fix_triggered=false` |
| **`B3_CNT_S1` (0 AI)** | **`chưa đủ bằng chứng`** *(tiếp tục đối chứng)* | Ngày `1/15` thấp nhất (`BT 0/3 · ST 0/2`) |
| **`P_C1` (`Pilot C-PROMPT v2.1b`)** | **`chưa đủ bằng chứng`** *(giữ nguyên `A`, đo tiếp tới `11/01/2027`)* | `REGIME_1` mới `2/82` cặp (`BT 0/2 · ST 0/2` vs gốc `1/2 · 1/2`), chưa qua cổng `72/36` |
| **`gpt-oss-120b` trong Pilot** | **`chưa đủ bằng chứng` — đề nghị Owner giữ tạm dừng** | Bị cắt `8189/8192` reasoning tokens tại `MT P_FINAL_GOC` (`Crusoe`); không tự nâng `max_tokens` giữa đợt |
| **`F-BT` / `F-539a` / `F-KEY`** | **`giữ nguyên A` (đang chạy ổn định, theo dõi đủ `D+7`)** | Đã qua `D0` (`F-BT`), `D+1` (`F-539a`), `D+3` (`F-KEY`); không đóng non trước `D+7` |
| **`SHADOW_V2 v2.2`** | **`loại` khỏi ứng viên, lưu trữ lịch sử (`45/45` tệp)** | Đã dừng sớm ở `3/15`, xác nhận `0` lượt mới `29/12`; xuất gói ngoài VPS trước `12/01/2027` |
| **Toàn sổ `PRJ-NO-DROP-001`** | **`25/25` mã cố định, `0/25` đóng hẳn, `6` ngoại lệ giữ nguyên** | Không rơi mục; `S-HT` chưa diễn tập khôi phục; `F-493 CORE` chờ Linux lab; `F-496`, `F-539b/c`, `F-GON`, `G8` MB giữ mở |


---

## 30. Phụ lục tổng kiểm `25/25` mã (`29/12/2026 19:33 VN`) — Đính chính `dad9202` (`9` JSON + `1` MD) · Diễn tập khôi phục Hermes thư mục tạm (`3/3` DB `integrity_check=ok`) · Cổng `G12/G13` mở lại `gpt-oss-120b` khóa Provider (`13/13` dry-run `\$0,00`) & Phản biện độc lập

> **Nguyên tắc & phạm vi:** **`\$0,00` API trả phí mới (`0` HTTP call OpenRouter)** · `0` sửa `web/` · `0` ghi `vietnix` · `0` push kho mã riêng.
> **Số tệp trong commit này (nói rõ ngay từ đầu để tránh nhầm):** thư mục [`evidence_tong_kiem_20261229/`](evidence_tong_kiem_20261229/) chứa đúng **`3` tệp JSON** (`ket_qua_tong_kiem_25_ma_20261229.json`, `ket_qua_dien_tap_khoi_phuc_hermes_20261229.json`, `ket_qua_phan_bien_tong_kiem_25_ma_20261229.json`), cộng `1` tệp `REPORT_V11400.md` = **`4` tệp thay đổi trong commit**.

### 30.1. Đính chính `PRJ-RETRACTION-001` (`dad9202`) & tách gói `v2.2` vs `B-WAVE1`
- **Chỗ gốc:** `docs/SO_TUONG_TAC_OWNER.md` mục `2026-12-29 19:03:20` & tin báo cáo lượt trước.
- **Nguyên văn dễ nhầm:** *«thư mục `evidence_ngay1_20261229/` (`10` tệp)»* / *«`10` tệp bằng chứng gốc trong `evidence_ngay1_20261229/`»*.
- **Điều đúng tái lập được (`git -C E:\Lottery_AI_Notion_Reports show --stat dad9202`):** thư mục `evidence_ngay1_20261229/` có **đúng `9` tệp JSON**, cộng `1` tệp `REPORT_V11400.md` = `10` tệp thay đổi trong commit `dad9202`.
- **Quyết định bị ảnh hưởng:** `0` quyết định vận hành hay số liệu nào thay đổi.
- **Tách bạch 2 gói lịch sử:** **`SHADOW_V2 v2.2` đã dừng sớm ở `3/15` ngày (`9/45` ô, `45/45` tệp đã sao lưu ngoài Hermes VM, xuất chốt trước `12/01/2027`)** — tách hoàn toàn khỏi **`B-WAVE1` `15/15` ngày (`29/12–12/01/2027`, mới `3/45` ô `SCORED_OK`, `42/45` `CHUA_DEN_NGAY`, chỉ tổng kết sau chấm xong `12/01/2027 18:52`)**.

### 30.2. Phát hiện gốc & thiết kế cổng mở lại `gpt-oss-120b` (`G12/G13` `13/13` dry-run `\$0,00`)
- **Đối chiếu trực tiếp cấu hình `FINAL` live (`web/backend/gpt_analyzer.py:3947,4020-4045` & `45` lượt `15–29/12`):** `FINAL` dùng **`max_tokens=16384`**, `temperature=0`, `response_format=json_object`, `transforms=[]`; `reasoning_tokens` thực tế từng lên **`9.384 / 9.120 / 8.681`** (`3/45` lượt `> 8.000`, `0/45` `> 16.000`, `late=0`).
- **Vì sao 2 cặp `gpt-oss-120b` Ngày `1` trong `Pilot v2.1b` bị nhiễu:** cấu hình cũ đặt `8.192`, `temp=0.2` và **không khóa `provider`** nên cả 2 cặp đều lệch nhà cung cấp giữa 2 nhánh:
  - `2026-12-29:MN:gpt-oss-120b` (`REGIME_0`): `P_FINAL_GOC` trên **`PrimeIntellect`** vs `P_C1` trên **`Crusoe`**.
  - `2026-12-29:MT:gpt-oss-120b` (`REGIME_1`): `P_FINAL_GOC` trên **`Crusoe`** (`8.189/8.192` cắt `length`) vs `P_C1` trên **`Google`** (`2.950/8.192` `stop`).
- **Đã khóa mã & kiểm thử `\$0,00` (`13/13 PASS`, không gọi API trả phí mới):**
  1. Giữ nguyên `paused_models["gpt-oss-120b"]` trên cấu hình không khóa provider vừa lỗi để `claude-opus-4-6` chạy ổn định hết `14` ngày (`REGIME_1`, `2/41` sạch `AWS==AWS`; **ghi rõ cổng `72/36` cho `2` model không thể đạt trong `REGIME_1`**, `planned_total=84` là toàn đợt / `82` ô khả dụng cho `REGIME_1`).
  2. Dựng bộ chấm 2 trục (`G13`, `score_summary_2026-12-29.json` schema `1.3` — thay cho bản `1.2` nhúng trong `goi_doi_chieu_ngay1_20261229.json`): **Trục 1** (so model cùng bài trên `joint_completed_cells` song song `all_assigned_cells_operational`), **Trục 2** (chỉ đưa cặp `COMPLETE` cùng provider vào `clean_same_provider_pairs`; **đã cách ly đủ `2/2` cặp `gpt-oss-120b` trôi provider**; không dùng bảng tổng quan `regime0_internal_ab_only` hay `all_wave_operational_overview` để kết luận tầng prompt).
  3. Dựng cấu hình riêng **`gpt-oss-120b@PINNED_V2_2`** (`REGIME_2_GPT_OSS_PINNED_16K_SAME_PROVIDER`, `provider={"order":["Google"],"allow_fallbacks":false}`, `max_tokens=16384`, `temp=0.0`, `json_object`, `transforms=[]`, khóa sau cờ `--confirm-v2-2p-gptoss-approved`, `G12` chặn silent fallback `RC=1`). **Chưa gọi trả phí — chờ Owner duyệt `1` dòng trước `30/12 15:18`.**
- **Tham khảo `3` AI thật trên `FINAL` live `29/12` *(mô tả `n=3`, không gộp Pilot)*:** `claude-opus-4-6` (`MN 80 LOSE · MT 18,68 PARTIAL · MB 58 LOSE`), `gemini-2.5-flash` (`MN 59,05 PARTIAL · MT 18,29 WIN · MB 76,52 PARTIAL`), `gpt-oss-120b` (`MN 89 WIN · MT 18,68 PARTIAL · MB 18 LOSE`, `reasoning_tokens: 5417/4153/3424`, `late=0`).

### 30.3. Diễn tập khôi phục Hermes thư mục tạm (`S-HT`, `\$0,00`) & tổng hợp đối chiếu
- **`RESTORE_DRILL_PASS_TEMP_DIR_CLEANED`:** đối chiếu lại `SHA-256` khớp manifest (`281.959.524` B), duyệt đủ **`3.155/3.155`** tar members (`2.563` tệp, `588` thư mục, `4` special bỏ qua an toàn, **`0` lỗi**), đủ tệp cấu hình cốt lõi (`SOUL.md`, `config.yaml`, `Caddyfile`, `hermes-gateway.service`, `root_crontab.txt`), cả **`3/3` DB SQLite (`state.db` `39` bảng/`89.170` dòng, `kanban.db`, `projects.db`) đạt `PRAGMA integrity_check = ["ok"]`**, đã **xóa sạch thư mục tạm** (`temp_dir_cleaned_up=true`), giữ nguyên `.tar.gz` gốc.
- **Tra cứu `H0018/H0020/H0021` trong bản sao lưu Hermes:** **`0` tệp báo cáo gốc rời**; trong `state.db` có **`86 / 56 / 38` hit cột trên bảng gốc** (`delivery_obligations:1` + `messages.content:60/45/29` + `messages.reasoning_content:25/11/9` — *chưa khử trùng giữa 2 cột cùng message*; con số `154/98/66` trước đó đã cộng trùng `messages_fts` và `messages_fts_trigram`).
- **Tách bạch `21/444` lệch replay vs `3/5.610` lỗi cộng trùng `F-PROMPT-C`:** `21/444` (`5 PP-1 ×0,85` + `16 MN V10640`) là **lệch mô phỏng đã giải thích và khớp `100%` trong `B0 v1.2`**; còn `3/5.610` (`06/09 MB`, `06/09 MT`, `30/09 MB`) là **lỗi kỹ thuật thật trên `FINAL` đang theo dõi qua `A-Fix/B2-Fix`** (`29/12` `a_fix_triggered=false`).
- **Tổng hợp nghiên cứu Phúc / Hermes:** *Đã thử & giữ:* write-once/truy nguồn `B0` & đối chiếu đa nguồn `F-539a` (Hermes), loại `Bến Tre` MN Thứ Ba `F-BT` (Phúc). *Đã thử & loại:* `TOTAL D/E`, `14 ngày`, `JEV`, `H3`, `Ridge thay 4 ML` (Hermes); `top-8`, `P2`, auto-bet (Phúc). *Đang đo tiến cứu:* hợp đồng 2 số có điều kiện `C1` (`Pilot`).

### 30.4. Phản biện độc lập & danh sách đủ **`25/25` mã (`0/25` đóng hẳn)** + các mốc `QUÁ_HẠN / CHƯA_XÁC_MINH`
- **Subagent phản biện độc lập (`5b2dc52d`):** xác nhận nền số liệu `B-WAVE1`, `Pilot v1.3`, diễn tập khôi phục `S-HT`, `dad9202` (`9+1=10`), tách `FU-546`/`FU-547` và `0/25` đóng hẳn đều ĐÚNG; bắt được `7` điểm lệch văn bản/cộng trùng FTS trong `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`19:12`) — **đã sửa sạch toàn bộ `7/7` điểm ngay trong lượt này** (lưu nguyên văn trong `ket_qua_phan_bien_tong_kiem_25_ma_20261229.json`).
- **`4` việc con `QUÁ_HẠN / CHƯA_XÁC_MINH` (không giấu, không dời ngày giả):**
  1. **`F-493` (`FU-493-CORE` Linux lab):** hạn gốc `2026-12-19` — chưa có biên nhận Linux lab (không lấy Windows `16/16` thay Linux).
  2. **`F-496` (`7` trang thật):** hạn gốc `2026-12-24` & rà `2026-12-28` — chưa nghiệm thu bằng mắt đủ `7` trang thật.
  3. **`F-QT` (`QD-056` chạy lại `D-2` MN):** mốc `2026-12-29` — DB local cũ vi phạm `RM-01` (cổng `_v10925` & `_v10921` vẫn hoạt động).
  4. **`F-QT` (`H0018/H0020/H0021` bản gốc rời):** mốc `2026-12-29` — `0` tệp rời (`86/56/38` hit cột trong `state.db`, chưa khử trùng giữa `content`/`reasoning_content`).

| Nhóm | Mã đầy đủ (`25/25`, `0/25` đóng hẳn) | Trạng thái ngắn gọn |
|---|---|---|
| `1. FINAL A → B` | `F-TOTAL` · `S-EVAL1` · `S-DEV` · `S-TOTALVAR` | `B-WAVE1` `3/45 SCORED_OK`, `42/45 CHUA_DEN_NGAY`; `9` lịch sạch (`task-4610` đóng); `S-TOTALVAR` đo tách riêng |
| `2. Model & Prompt` | `F-PROMPT` · `S-PROMPT` | `REGIME_1` Opus `2/41` sạch; `gpt-oss` cũ `PAUSED`; `v2.2p-gptoss` (`REGIME_2`, `13/13` dry-run) chờ duyệt; `S-PROMPT` lưu trữ `v2.2` |
| `3. Lỗi & Vận hành A` | `F-KEY` · `F-493` · `F-539a` · `F-539b` · `F-539c` · `F-BT` · `F-ML` | `F-KEY` `D+3 ĐẠT`, `F-539a` `D+1 ĐẠT` (`quarantine=0`), `F-BT` `D0 ĐẠT` (MN vẫn thua `0/2`); `F-493 CORE` `QUÁ_HẠN`; `F-539b/c` mở; `F-ML` `pause_flag=false` chờ `task-4825` `31/12 19:20` |
| `4. Đăng nhập/UI/Dash` | `F-545` · `F-546/547` · `F-496` · `S-DASH` | `F-545` `0 POST 200`; **`FU-546`** bản sao `12/12` (chưa cài) · **`FU-547`** `MEASURED_BUT_NOT_FIXED` hạn `31/12`; `F-496` `QUÁ_HẠN`; `S-DASH` hẹn `22:48` tối nay (`G8` MB mở riêng) |
| `5. Shadow cũ & Backup` | `S-HT` · `S-KEY` · `S-ML` · `S-LIVE` · `S-HIST` · `S1-REF` | `S-HT` diễn tập khôi phục tạm ĐẠT (`3/3` DB `ok`); `S-LIVE` dừng `3/15`; `S-KEY` thiếu `D3/D7` trên `v2.2`; `S-ML` lưu trữ; `S-HIST` tách `v2.2` (`3/15`) vs `B-WAVE1` (`15/15`); `S1-REF` `BLOCKED` |
| `6. Quản trị & Dọn dẹp` | `F-GON` · `F-QT` | `F-GON` kiểm kê `RM-20` (`0` xóa); `F-QT` giữ đủ `6` ngoại lệ (`QD-056`, `QD-104`, `H0018/H0020/H0021`, `modelVersion`, `12` báo cáo cũ, `FU-550`) |


---

## 31. Phụ lục `29/12/2026 19:56 VN` — **`FINAL A vs Final Shadow (B-WAVE1)` đặt đầu (`v1.2.3`, `8/8 RM-15`)** · Cổng Canary `1` cặp `G14` cho `GPT-OSS` (`14/14` dry-run `\$0,00`) · Chuẩn hóa `VPS Hermes` / `kế hoạch 15 ngày` & `4` nhóm quá hạn

> **Số tệp trong commit này:** thư mục [`evidence_doi_chieu_shadow_20261229/`](evidence_doi_chieu_shadow_20261229/) chứa đúng **`3` tệp JSON** (`bao_cao_doi_chieu_a_vs_b_20261229.json`, `ket_qua_tong_kiem_25_ma_20261229.json`, `ket_qua_tien_kiem_chuong_trinh_that_c_prompt_v2_1.json`), cộng `1` tệp `REPORT_V11400.md` = **`4` tệp thay đổi**. **`\$0,00` API trả phí mới · `0` sửa `web/` · `0` ghi `vietnix` · `0` push kho mã.**

### 31.1. **`FINAL A vs Final Shadow (B-WAVE1)` — đứng đầu báo cáo**

- **Xác nhận đồng hồ thực & phạm vi kỳ đối chiếu:** thời điểm kiểm tra là **`2026-12-29 ~19:56 VN`** (cả đồng hồ máy dev lẫn máy chủ `vietnix` đều là tối `29/12`, NTP đồng bộ `yes`) ⇒ **chưa có bất kỳ kỳ xổ nào sau `29/12` diễn ra trên thực tế**. Trong **kế hoạch 15 ngày (`2026-12-29..2027-01-12`, `45` ô dự kiến)**: **`3/45` `HOP_LE_DA_CHAM` (`MN/MT/MB` ngày `29/12`)** · **`0` thiếu biên nhận** · **`0` không hợp lệ** · **`0` cách ly `B0 != A`** · **`42/45` `CHUA_DEN_LICH`**.

| Nhánh | BT: Thắng–Hòa–Thua vs `A` (`3` miền) | ST: Thắng–Hòa–Thua vs `A` (`2` miền đủ khóa `MT/MB`) | Thay đổi hit thô | Cơ chế & ghi chú |
|---|---|---|---|---|
| **`B0_A_TRACE`** | `0–3–0` | `0–2–0` | `0` thêm / `0` mất | `GIU_NGUYEN_CAP` `3/3` — tái hiện khớp `100%` `A_LIVE` |
| **`A_FIX`** (`F-PROMPT-C`) | `0–3–0` | `0–2–0` | `0` thêm / `0` mất | `live_trigger_count = 0` (chưa gặp cặp trùng trên kỳ thật này) |
| **`B1_D6_CAP40`** | **`1–2–0`** | `0–2–0` | `0` thêm / `0` mất | **`MT`: `CHI_DAO_THU_TU_1_2` (`24–18 → 18–24`, thắng BT, không tăng số hit ST)**; `MN` đổi cả 2 số (vẫn trượt); `MB` đổi BT giữ `83` (vẫn trượt) |
| **`B2_EQ_ELIG` / `B2_FIX`** | `0–3–0` | `0–2–0` | `0` thêm / `0` mất | `MB`: `DOI_SO_2_GIU_BT` (`83–10 → 83–33`, cả cũ lẫn mới đều trượt) |
| **`B3_CNT_S1`** (`0` AI) | `0–3–0` | **`0–1–1`** | **`0` thêm / `1` mất** | **`MT`: `DOI_SO_2_GIU_BT` (`24–18 → 24–82`, bỏ `18` trúng thay `82` trượt — mất `1` hit ST)** |

- **Khóa phạm vi `MN 29/12`:** `FINAL A` **vẫn thua `0/2`** khi loại `Bến Tre` (đúng luật `F-BT`); không nhánh nào cứu được `MN`. Không đưa `Bến Tre` trở lại và **không đổi `FINAL A` theo số liệu `1` ngày**.
- **Nâng cấp công cụ sau chấm (`chay_ung_vien_b_song_song.py v1.2.3`, `8/8 RM-15`):** `0` sửa logic chọn số hay biên nhận cũ (mã băm `live_b/2026-12-29/` khớp `100%` `dad9202`); nay `--cmd auto-score`, `--cmd daily-report`, và `--cmd wave-report` **tự động đặt khối `top_wave_comparison` (bảng Thắng–Hòa–Thua, phân rã cơ chế đổi số vs chỉ đảo thứ tự, ô thiếu quá giờ gắn `CHUA_XAC_MINH_THIEU_BIEN_NHAN` không chạy bù) và `3` bộ theo dõi `Final B` (`B1` lặp lại BT · `B3` mất ST · `F-PROMPT-C` kích hoạt/đổi hạng/lợi-hại) lên ĐẦU TIÊN**.

### 31.2. Cổng Canary `1` cặp có điều kiện cho `GPT-OSS` (`G14`, `14/14` dry-run `\$0,00`, chưa mở cả lịch `REGIME_2`)
- **Trạng thái:** cấu hình cũ không khóa provider vẫn `PAUSED`; chưa chạy thêm bất kỳ lượt trả phí nào (`\$0,00`). Đã thêm cổng **`G14_ONE_PAIR_CANARY_GATE_BEFORE_REGIME2_SCHEDULE`** (`14/14` dry-run `RC=0`):
  - Khi Owner duyệt **`1` cặp xác nhận đầu tiên** (`Google/16K/temp=0/json_object/transforms=[]`), chỉ mở lịch `REGIME_2` khi cả **`5/5` điều kiện** đạt: (1) cả 2 nhánh đi đúng `Google` (`0` fallback); (2) JSON hợp lệ & `finish_reason="stop"`; (3) khóa trước cutoff; (4) chi phí xác định & tổng chi `<= \$22,50` (`~\$0,24` chỉ là dự toán, giữ nguyên trần cứng `\$25,00`); (5) cặp `COMPLETE`, `model_auto_paused=False`. Trượt bất kỳ điều kiện nào ⇒ giữ pause, `0` tự đổi provider, `0` gọi bù.
- **Giới hạn phép đo `2` trục:** (a) so `GPT-OSS` vs `Opus` là trên **cấu hình thực chạy**, không quy thành sức mạnh nội tại tuyệt đối của model; (b) `P_FINAL_GOC vs P_C1` chỉ đo riêng **điều khoản số phụ** (kỷ luật JSON và thứ tự nguồn/ngữ cảnh cần phép thử 1-tầng riêng, không gộp `REGIME_2` vào `72/36`).

### 31.3. Chuẩn hóa thuật ngữ **`VPS Hermes`** / **`kế hoạch 15 ngày`** & `4` nhóm quá hạn
- **Chuẩn hóa 3 cụm từ về `VPS Hermes`:** (1) máy chủ = **`VPS Hermes`** (`srv2277540.hstgr.cloud`); (2) bản sao lưu = **`bản sao lưu của VPS Hermes`** — *«Đã diễn tập khôi phục bản sao lưu của VPS Hermes vào thư mục tạm; `3/3` cơ sở dữ liệu qua kiểm tra toàn vẹn. Chưa nghiệm thu khôi phục dịch vụ trên VPS Hermes.»*; (3) tài liệu tham khảo = **`tài liệu nghiên cứu lưu trên VPS Hermes`**.
- **Chuẩn hóa kế hoạch:** mọi chỗ `B-WAVE1` đều ghi là **kế hoạch 15 ngày (hiện đã chấm `3/45` ô)**, không ghi «15/15 ngày».
- **Đủ `4` trường cho `4` nhóm quá hạn *(giữ nguyên hạn gốc, không dời ngày)*:**

| Nhóm quá hạn | Hạn gốc | Người phụ trách | Việc kế tiếp | Mốc kiểm lại |
|---|---|---|---|---|
| **`F-493` (`FU-493-CORE` Linux lab)** | `2026-12-19` | `Agent Code + Owner` (chọn lab) | Chạy kiểm thử `FU-493-CORE` trên Linux cách ly (`0` đụng `FINAL`, không lấy Windows thay Linux) | `2026-12-30 19:05 VN` |
| **`F-496` (`7` trang thật)** | `2026-12-24` / `2026-12-28` | `Owner + Agent Code` | Xuất phiếu kỳ vọng mới cùng giờ Owner mở đủ `7` trang thật đối chiếu `5` điểm (`804 px` chờ duyệt ảnh) | `2026-12-30 19:05 VN` |
| **`F-QT` (`QD-056` `D-2` `RM-01`)** | `2026-12-29` | `Agent Code` | Kiểm đồng bộ manifest DB local `< 6h` theo `RM-01` trước khi chạy lại `_v11056_do_d2_mn.py` | `2026-12-30 19:05 VN` |
| **`F-QT` (`H0018/H0020/H0021` bản gốc rời)** | `2026-12-29` | `Agent Code + Owner` | Giữ thiếu bản gốc độc lập (mã trong `state.db` của bản sao lưu **VPS Hermes** không thay bản gốc); trình Owner quyết định đóng/miễn trừ | `2026-12-30 19:05 VN` |

- **Toàn sổ `PRJ-NO-DROP-001`:** giữ nguyên đủ **`25/25` mã (`0/25` đóng hẳn)** (`F-KEY`, `F-493`, `F-539a`, `F-539b`, `F-539c`, `F-BT`, `F-PROMPT`, `F-ML`, `F-TOTAL`, `F-545`, `F-546/547`, `F-496`, `F-GON`, `F-QT`, `S-HT`, `S-KEY`, `S-PROMPT`, `S-ML`, `S-LIVE`, `S-DEV`, `S-TOTALVAR`, `S-DASH`, `S-HIST`, `S-EVAL1`, `S1-REF`). Đang trực `task-4136` tối nay `22:48 VN` (`S-DASH v1.2`).


---

## 32. Phụ lục `29/12/2026 22:00 VN` — Phân rã cơ chế `B1/B2/B3/A_FIX` trên dữ liệu RO `~9 tháng`, bản đồ tầng `L1..L6`, phản biện `12/12` & nâng cấp runner `v1.2.4` (`10/10 RM-15`)

> **A vs Shadow `29/12`:** `B1` BT **`1–2–0`** / ST **`0–2–0`** (`MT` chỉ đảo `18↔24`, `0` thêm hit); `B3` BT `0–3–0` / ST **`0–1–1`** (`MT` mất `1` hit); `B0/A_FIX/B2/B2_FIX` hòa `0–3–0` / `0–2–0`; **kế hoạch 15 ngày (hiện đã chấm `3/45` ô)**.
>
> **Số tệp trong commit này:** thư mục [`evidence_phan_ra_co_che_20261229/`](evidence_phan_ra_co_che_20261229/) chứa đúng **`6` tệp JSON** (`manifest_trich_xuat_ro_20261229.json`, `ket_qua_phan_ra_co_che_b_va_final_a_20261229.json`, `ban_do_tang_final_a_va_so_de_xuat_20261229.json`, `ket_qua_phan_bien_phan_ra_co_che_20261229.json`, `ket_qua_selftest_b_wave1_20261229.json`, `bao_cao_doi_chieu_a_vs_b_20261229.json`) + `1` `REPORT_V11400.md` = **`7` tệp thay đổi**. **`\$0,00` API trả phí mới · `0` sửa `web/` · `0` ghi `vietnix` · `0` push kho mã.**

### 32.1. Bức tranh trung thực trên dữ liệu RO `vietnix` (`2026-04-06..2026-12-29`, `~9 tháng`, `804/804` bundle, `800` bảng chính)

- **Nguồn dữ liệu & chênh mẫu so với `§22–23`:** bản này trích **trực tiếp RO `vietnix`** (`mode=ro`, `PRAGMA query_only=ON`, `804` `final_bundles`, `16.291` `predictions`, `1.760` `lottery_results`, `494` `money_board_daily_lock`; `2.780.799` B nén giữ ngoài kho). Cửa sổ `W2_HOLDOUT` (`2026-11-01..2026-12-28`) ở đây có **`174` ô** (gồm cả `24–25/12`), khác với `159/168` ô DB máy dev cũ ở `§22–23` — đây là mở rộng từ nguồn thật mới hơn, **không âm thầm thay thế** số cũ.
- **So với nền ngẫu nhiên `1` số có trọng số theo miền (`RM-03`):**
  - `ALL_PRIMARY (n=800)`: `FINAL A` BT = **`32,62%`** (`261/800`) vs nền ngẫu nhiên **`33,46%`** (**`−0,84pp`**).
  - `POST_V10917 W1+W2 (n=450)`: `FINAL A` BT = **`34,44%`** (`155/450`) vs nền **`33,55%`** (**`+0,89pp`**).
  - Các nhánh `B` trên `ALL_PRIMARY`: `B1_D6_CAP40` `35,00%` (`+1,54pp`), `V_CAP_ON_A_0.40` `35,50%` (`+2,04pp`), `B3_CNT_S1` `35,88%` (`+2,42pp`), `B2_EQ_ELIG` `36,12%` (`+2,66pp`).
- **Đa kiểm định (`Bonferroni`), `VIF` thực nghiệm (`RM-21`) & sức mạnh thống kê:**
  - Trên mẫu gộp `ALL` ở **mọi cửa sổ**, **không biến thể nào đạt ngưỡng Bonferroni `14` phép (`p < 0,00357`)** (nhỏ nhất: `ALL_PRIMARY B2_EQ_ELIG/B2_FIX p=0,006093`, `V_CAP_ON_A_0.40 p=0,012812`). Riêng lát đơn miền `ALL_PRIMARY MT B3_CNT_S1 (n=266, +24 BT)` có `p` thô `= 0,001842` (`< 0,00357` nhưng **không qua** ngưỡng `42` phép biến thể×miền `p < 0,00119` và đảo chiều với `MB W1+W2 −4`).
  - `VIF` cụm ngày **đo riêng cho `A_LIVE` BT `3` miền gộp** (`RM-21`, không mượn `2,92`): `ALL_PRIMARY` = **`0,9704`** (`268` ngày ⇒ phát hiện `+5pp` ở sức mạnh `80%` cần **`~1.385` ô ≈ `464` ngày** gộp `3` miền); `POST_V10917` = **`1,0711`** (`150` ngày ⇒ **`~1.563` ô ≈ `521` ngày**). Vì vậy **kế hoạch 15 ngày (`45` ô) chỉ dùng để kiểm vận hành và cơ chế lệch, KHÔNG thể chứng minh hơn hẳn về thống kê**.
  - **Quy tắc kết thúc đợt 15 ngày:** nếu bằng chứng còn yếu hoặc tăng BT nhưng đánh đổi mất ST ⇒ **giữ nguyên `FINAL A` cùng các bản sửa tính đúng đã kiểm chứng, KHÔNG ép nâng `Final B`**.

> **Đính chính 29/12 (§33 — `PRJ-RETRACTION-001`, đủ 4 phần):**
> - **(i) Cỡ mẫu sức mạnh:** *Chỗ gốc:* `§32.1 (064e158)`. *Nguyên văn câu sai:* «cần `~1.385–1.563` ô ≈ `464–521` ngày… kế hoạch 15 ngày chỉ dùng để kiểm vận hành và cơ chế lệch, KHÔNG thể chứng minh hơn hẳn về thống kê». *Điều đúng (script tái lập `ma_tran_2x2_cap40_fpc_20261229.py`):* số cũ dùng sai thước (biến thiên BT đơn lẻ của `A`, không phải chênh lệch ghép cặp). Theo thước đúng «chênh lệch ghép cặp `A–(A+cap40)`, cụm ngày» trên `W1+W2 (n=450, 150d)`: `+5pp ≈ 214 ô (71,3 ngày)`, `+3pp ≈ 595 ô (198,3 ngày)`, quan sát post-hoc (`+2,0pp`) `≈ 1.338 ô (446,0 ngày)`; `ST` chính thức (`MT/MB n=95, 1,40 ô/ngày`, chỉ `7` cặp bất đồng): `+5pp ≈ 234 ô (167,1 ngày)`. *Quyết định dựa trên số sai:* không có quyết định vận hành hay đổi `FINAL` nào; chỉ cập nhật lại dòng `S-EVAL1` trong `7.A`.
> - **(iv) Nhãn `W2_HOLDOUT`:** *Chỗ gốc:* `§32.1–32.2 (064e158)`. *Nguyên văn:* «`W2_HOLDOUT`». *Điều đúng:* phải đọc là **`W2_SEL_B2`** — cửa sổ `01/11–28/12` đã dùng chọn `B2`, KHÔNG phải xác nhận độc lập. *Quyết định dựa trên nhãn sai:* không có; mọi tiêu chí tiến cứu chuyển sang prereg `2026-12-30..2027-01-12`.

### 32.2. Phân rã đơn nhân tố `B1/B2/B3`, `PP-1`, các lớp ghi đè, `F-PROMPT-C` & chẩn đoán `MN`

| Cơ chế / Nhánh | Cửa sổ & mẫu (`SELECTION_WINDOW` ghi rõ) | Kết quả chính (tái lập 100% bằng script kèm) | Đánh giá |
|---|---|---|---|
| **`B1_D6_CAP40 − A`** | `POST_V10917 W1+W2 (n=450)` · `W0 (n=347)` · `ALL (n=800)` | **`W1+W2: +13 BT = 0 (V_RAW−A: bỏ V10640 −3, bỏ PP-1 +3) + 13 (cap40 trên raw)`**. `ALL: +19 = +6 + 13`; `W0: +5 = +6 + (−1)` trong khi `pure cap40 trên A = +8` (**lệch tương tác không cộng tính `9` BT**). `W1` (`cap40`) và `W2` (`B2`) gắn `SELECTION_WINDOW`, không phải kiểm định độc lập. Dù `cap40` không kích hoạt, `B1` vẫn khác `A` ở `80/800` ô (`71` `W0`, `9` `W1`, `0` `W2`). | Phần lợi chính đến từ **`cap40`**, nhưng `MB W1+W2` `STexp −2`, `ST` chính thức (`n=97`) chỉ `+1 (p=1,0)` ⇒ **đo tiếp, chưa đổi `FINAL A`**. |
| **`B2_EQ_ELIG` (`1,0 / 0,75`)** | `W0 (+16, p=0,0226)` · `W1 (+2, STexp −5)` · `W2 [SELECTION_WINDOW] (+10, p=0,0309)` | Đổi số thứ `#2` ở **`232/800` ô**; `W1` mất `11` hit thô (`+20/−31`). | Biến động thay số `#2` cao — đo tiếp trong `B-WAVE1`. |
| **`B3_CNT_S1` (`4` ML, `0` AI)** | `W1+W2` theo miền: `MN +3` · **`MT +15` (`p` thô `0,0201`)** · **`MB −4`** | **`DOI_CHIEU`** theo miền; chỉ giữ cặp `A` ở `106/800` ô (`13,3%`). `29/12 MT` mất `1` hit `ST`. | Phân cực ngược chiều giữa `MT` và `MB` — chỉ dùng làm đối chứng. |
| **`PP-1` (`×0,85`, tắt `MT`)** | `2026-04-26..2026-09-19` (`155/800` ô có `events`) | **Ngừng kích hoạt sau `2026-09-19`** (`0/303` bundle từ `20/09` trở đi có `events`, mọi chênh `|stored−sum| ≤ 0,0002` ở `W2` là làm tròn `4` chữ số; trước `26/04` có `47` mục thưởng/điều chỉnh tiền `PP-1`). | Không phải tác nhân chính hiện hành; chỉ đọc. |
| **Ghi đè sau xếp hạng** | Tiền `V10917` (`W0`) · `V10640 MN` (`W1+W2`) | Tiền `V10917`: **`87` lần đổi** (`68` đổi BT/cả cặp: `BT −9, STexp −3`; `19` chỉ đổi `lo2[1]`: `BT 0, STexp −1`; tổng **`BT −9, STexp −4`**) — xác nhận tắt tại `V10917` `01/08` là đúng. **`V10640 MN`:** `n=19` (`W1=16 BT +4`, `W2=3 BT −1`, gộp `+3 BT, STexp −1`) — **chưa được phép kết luận (`RM-04`)**, giữ theo `QD-081 6c` tới **`2027-02-26`**. | Không đề xuất gỡ `V10640 MN` trước `2027-02-26`. |
| **`F-PROMPT-C` (`ae80790558da1fb8`)** | Toàn lịch sử `804` bundle | **`16` kích hoạt** (tìm đủ `3/3` ca trùng đã biết: `06/09 MB`, `06/09 MT`, `30/09 MB`), chỉ **`2` ca đổi hạng trên `A_LIVE` (`2026-07-22 MB`, `2026-09-06 MT`)**, **`BT 0/0/16`, `ST 0/0/16`**; `B2_FIX` `5` đổi (`BT 0/0/16`, `ST 0/2/14` ngẫu nhiên); **`788/788` đối chứng sạch non-short-circuit `0` lệch**. | **Sửa tính đúng (`SUA_TINH_DUNG`)**, không tính là cải thiện năng lực dự đoán. |
| **Chẩn đoán `MN` (giữ `F-BT`)** | `ALL_PRIMARY MN (n=268)` | Xác suất tập ứng viên `~9,9` số chứa ít nhất `1` số trúng = **`99,2%` vs nền ngẫu nhiên `99,2%` (`+0,1pp`)**; `A_LIVE` BT `42,2%` vs nền `41,3%` (`+0,9pp`); `W2` tụt `36,2%` (`−5,2pp`). | Nút thắt là **xếp hạng** (và tập ứng viên chưa cho thấy tín hiệu vượt nền ngẫu nhiên). |

> **Đính chính 29/12 (§33 — `PRJ-RETRACTION-001`, đủ 4 phần):**
> - **(iii) Câu về `B1` vs `A+cap40`:** *Chỗ gốc:* `§32.2 hàng B1_D6_CAP40 (064e158)`. *Nguyên văn câu sai:* «Phần lợi chính đến từ `cap40`». *Điều đúng (`ma_tran_2x2_cap40_fpc_20261229.py`):* `B1 ≠ A+cap40` (khác ở `80/800` ô khi `cap40` không kích hoạt: `39` ghi đè tiền `V10917` BT, `16` ghi đè tiền `V10917` `#2`, `21` `PP-1`, `4` `V10640 MN`; `0 KHAC`). Trên `W1+W2`, `B1` (`+13 BT`) gồm bỏ `PP-1`, bỏ `V10640`/ghi đè cũ, cộng `cap40` — **`A+cap40` thuần là `+9 BT`**. *Quyết định dựa trên số sai:* không có; giữ `B1` làm đối chứng phân rã, ưu tiên đo `A+cap40`.
> - **(ii) Chẩn đoán `MN`:** *Chỗ gốc:* `§32.2 hàng Chẩn đoán MN (064e158)`. *Nguyên văn câu sai:* «Nút thắt là xếp hạng». *Điều đúng (`ma_tran_2x2_cap40_fpc_20261229.py`):* `pool_hit 99,2%` đã bão hòa. Tách `2` phép thử trên `MN W1+W2 (n=150)`: (a) độ chính xác tập cùng kích thước = `+1,21pp`, `CI95 [−1,18, +3,60]pp`; (b) xếp hạng `A` trên cùng tập = `−0,63pp`, `CI95 [−8,49, +7,24]pp` — cả hai chứa `0` ⇒ **`chưa được phép kết luận`**. *Quyết định dựa trên câu sai:* không có; chỉ cập nhật lại dòng `F-TOTAL` trong `7.A`.

- **Caveat trước cutoff & mẫu `ST` chính thức:** `final_bundles.updated_at` là `NULL` ở `804/804` dòng nên `504` dòng `CREATED_BEFORE_CUTOFF_ONLY` không loại trừ tuyệt đối ghi đè tại chỗ; **`4` bundle có phiếu `score_breakdown` trễ (`28` phiếu, `15` sau xổ) đều đã bị loại khỏi bảng chính `800` dòng (`0` phiếu trễ trong bảng chính)**; `official_st` đủ khóa `2` số là **`n=97` (`MN=0, MT=30, MB=67`)** — **chưa được phép kết luận (`RM-04`)**.
- **Bản đồ tầng `L1..L6` & sổ đề xuất `7` trường:** xem [`ban_do_tang_final_a_va_so_de_xuat_20261229.json`](evidence_phan_ra_co_che_20261229/ban_do_tang_final_a_va_so_de_xuat_20261229.json) (`16/16` đề xuất đủ `nguon_goc / tang_tac_dong / gia_thuyet / ca_phan_vi_du / dieu_kien_loai / cua_so_da_do / trang_thai`; `F-BT`, `F-539a`, `F-PROMPT-C` gắn `SUA_TINH_DUNG`; giữ chuẩn thuật ngữ `VPS Hermes`, `bản sao lưu của VPS Hermes`, `tài liệu nghiên cứu lưu trên VPS Hermes`, `kế hoạch 15 ngày`).

### 32.3. Phản biện độc lập (`12/12` đã sửa), runner `v1.2.4` (`10/10 RM-15`) & tình trạng lịch hẹn

- **Phản biện độc lập (`7a3da527`):** `3 HIGH` + `5 MEDIUM` + `4 LOW` = **`12/12` đã sửa và kiểm chứng lại** ([`ket_qua_phan_bien_phan_ra_co_che_20261229.json`](evidence_phan_ra_co_che_20261229/ket_qua_phan_bien_phan_ra_co_che_20261229.json)). Nổi bật: `H-01` cô lập `F-PROMPT-C` không làm mất ghi đè tiền `V10917` *(lưu ý minh bạch: con số nháp «`8` ca đổi» chưa từng công bố công khai nên không cần rút lại bản công khai)*; `H-02` sửa cổng timestamp lock ISO-`'T'` fail-closed (trước đó nuốt lỗi `494/494` dòng `'T'` của `vietnix`!); `H-03` bổ sung `19` ghi đè tiền `V10917` chỉ đổi `lo2[1]`; `M-01` bỏ tautology `or True` và so khớp mảng `songthu` đúng thứ tự; `M-05` assert khớp **`3/3` miền × `7/7` nhánh = `21/21` cặp** với biên nhận niêm phong `29/12` và đối chứng sạch `788/788` non-short-circuit.
- **Runner `chay_ung_vien_b_song_song.py v1.2.4`:** bổ sung tách `failure_class` (`LOI_VAN_HANH / LOI_DU_LIEU / DU_DOAN_TRUOT / DU_DOAN_TRUNG`, kèm ghi chú `bt_failure_class` riêng từng nhánh), sửa `H-02/M-01/L-03/L-04`, đạt **`10/10 RM-15 PASS`**, LF `SHA-256 = 3fc5ff5cc3fd8237f7887739d26c250026ef5e02168f31bb9b266057269cebeb`, **`6/6` biên nhận `live_b/2026-12-29/` bất biến khớp `dad9202`**. Xác nhận mọi lock `18–29/12` đều khớp `lock_st[0]==bach_thu`.
- **Lịch hẹn (`S-DEV` & `S-DASH`):** **`10` lịch sạch đang chạy** (`4` `B-WAVE1` + `3` `Pilot v2.1b` + `task-4825` `31/12 19:20` + **`task-5389` `30/12 15:30` kiểm trước khóa có kiểm SHA `v1.2.4` & lock ISO-`'T'`** + **`task-5347` `30/12 19:05` kiểm toán Ngày 2**). **Lưu ý quan trọng:** lịch **`task-4136` (`S-DASH v1.2` `29/12 22:48`) báo `CLEARED` trong bộ hẹn giờ** (agent không chủ động hủy, chưa xác minh nguyên nhân) ⇒ **KHÔNG cài `S-DASH` tối `29/12`**; đề xuất dời khung **`30/12 22:48–23:27 VN`** chờ Owner xác nhận `1` dòng (và cập nhật bước đẩy dữ liệu sang gói `B-WAVE1`, không đẩy gói `v2.2` cũ).


---

## 33. Phụ lục `29/12/2026 22:20 VN` — Ma trận `2×2` (`A / A+cap40 / A+FPC / A+cap40+FPC`), săn lỗi ẩn, tách `2` phép thử `MN`, cỡ mẫu ghép cặp & khóa đăng ký trước (`prereg v1.1`)

> **A vs Shadow:** chưa có mẫu tiến mới sau `29/12` — **kế hoạch 15 ngày (hiện đã chấm `3/45` ô)**.
>
> **Số tệp trong commit này:** thư mục [`evidence_ma_tran_2x2_20261229/`](evidence_ma_tran_2x2_20261229/) chứa đúng **`5` tệp JSON** (`ket_qua_ma_tran_2x2_cap40_fpc_20261229.json`, `ket_qua_san_loi_an_20261229.json`, `dang_ky_truoc_ma_tran_2x2_20261229.json`, `ket_qua_phan_bien_ma_tran_2x2_20261229.json`, `ket_qua_phan_ra_co_che_b_va_final_a_20261229.json`) + `1` `REPORT_V11400.md` = **`6` tệp thay đổi**. **`\$0,00` API trả phí · `0` sửa `web/` · `0` sửa runner `v1.2.4` (`3fc5ff5c…`) · `0` ghi `vietnix` · `0` push kho mã.**

### 33.1. Ma trận `2×2` giữ nguyên pipeline `FINAL A` (tái lập `V10640 MN` **`EXACT 19/19`**, `0` false positive)

- **Cổng đồng nhất (`RM-15`):** `A == A_LIVE` trên `100%` ô `W1/W2/W3`; `A+FPC == A` trên `100%` ô sạch; `B1_ORIG` tái lập **`800/800`** (kể cả khi truyền `fallback=[]` chống tautology). `W0` đã loại `87` ô có ghi đè tiền `V10917` và chỉ báo như mẫu phụ **`W0_PIPELINE_KHAC`**. **`W1_DEV` (chọn `cap40`) và `W2_SEL_B2` (tên cũ `W2_HOLDOUT`, chọn `B2`) đều KHÔNG phải xác nhận độc lập.**

| Cửa sổ (`n`) | Biến thể | Ô đổi vs `A` | BT (`Δ`, `W–T–L`, `p` thô) | `ST` chính thức (`MN=0`) | `ST` thăm dò (`Δ`) | Hit thô (`+ / −`) |
|---|---|---|---|---|---|---|
| **`W1+W2` (`450`)** | `A` | `0` | `155` (`0`) | `48/95` (`0`) | `254` (`0`) | `0 / 0` |
| **`W1+W2` (`450`)** | **`A_CAP40`** | **`186`** | **`164` (`+9`, `20–419–11`, `0,1496`)** | **`49/95` (`+1`)** | `262` (`+8`) | `+46 / −32` |
| **`W1+W2` (`450`)** | `A_FPC` | `1` | `155` (`0`) | `48/95` (`0`) | `254` (`0`) | `0 / 0` |
| **`W1+W2` (`450`)** | `A_CAP40_FPC` | `188` | `163` (`+8`, `20–418–12`, `0,2153`) | `49/95` (`+1`) | `262` (`+8`) | `+46 / −32` |
| **`W1+W2` (`450`)** | `B1_ORIG` *(đối chứng)* | `218` | `168` (`+13`, `35–393–22`, `0,1112`) | `49/95` (`+1`) | `264` (`+10`) | `+49 / −36` |
| `W1_DEV` (`276`) | `A_CAP40` | `92` | `106` (`+6`, `12–258–6`, `0,2379`) | `20/39` (`0`) | `166` (`+4`) | `+22 / −13` |
| `W2_SEL_B2` (`174`) | `A_CAP40` | `94` | `58` (`+3`, `8–161–5`, `0,5811`) | `29/56` (`+1`) | `96` (`+4`) | `+24 / −19` |
| `W0` phụ (`260`) | `A_CAP40` | `21` | `83` (`−1`, `0–259–1`, `1,0`) | `0/0` | `141` (`−2`) | `+3 / −7` |

- **`A_CAP40` theo miền (`W1+W2`, `0` đảo dấu):** `MN`: `chg=65`, `BT +4 (4–146–0, p=0,125)`, `SToff 0/0`, `STexp +5` · `MT`: `chg=64`, `BT +4 (9–136–5, p=0,424)`, `SToff 18/29 (+0)`, `STexp +5` · `MB`: `chg=57`, `BT +1 (7–137–6, p=1,0)`, `SToff 31/66 (+1)`, `STexp −2`. *(Lưu ý: `W0` phụ đảo nhẹ `−1 BT` trên `21` ô đổi.)*
- **Tương tác `cap40 × FPC` (`W1+W2`):** trên nền `A`, `FPC` đổi `1` ô (`0` BT/`0` `SToff`); trên nền `cap40`, `FPC` đổi `2` ô (`2026-09-06 MT` `0/0`; **`2026-09-30 MB`: `['91','89'] → ['89','91']`, `dBT=−1`**, do phiếu trùng ở `#3` [`64`] làm co giãn lại toàn cục `sc_tree/sc_rem` của `cap40`). Riêng trên **`B2`**, `FPC` vẫn tách riêng (`5` đổi, `BT 0/0/16`, **`ST 0/2/14`** — `2` ca mất ST: `2026-07-22 MB`, `2026-09-06 MB`).
- **Truy `80` ô `B1 ≠ A` khi `cap40` không kích hoạt (`0` `KHAC`):** **`39` `GHI_DE_TIEN_V10917_BT` · `16` `GHI_DE_TIEN_V10917_SO2` · `21` `PP1_EVENT` · `4` `V10640_MN`**. (`25/55` ca tiền `V10917` và `1/4` ca `V10640_MN` có đồng xuất hiện `PP-1`.)

### 33.2. Săn lỗi ẩn (`3` điểm) · Tách `2` phép thử `MN` · Cỡ mẫu ghép cặp

- **Săn lỗi ẩn (`ket_qua_san_loi_an_20261229.json`):**
  1. **`PP-1` sau `19/09` (`303` bundle):** kết luận **`DU_LIEU_KHONG_DU_DIEU_KIEN`** (`enabled=true, threshold=3`, `factor=0,85` `202` `MN/MB` / `1,0` `101` `MT`; `66` dòng marker trong `score_breakdown`; **`max unique voters` cùng số: `{0: 254, 1: 32, 2: 17}`**, `0` ô `≥3`). Đối chiếu `FU-543`: `0` mâu thuẫn (cả `9` ca `PP-1` đều `≤ 12/09`).
  2. **Ghi đè chỉ đổi số `#2`:** `0` ô không có nhãn (`W0: 68+19`, `W1: 16`, `W2: 3`); fixture `lo2[1]`-only trên runner `v1.2.4` cho `b0_equals_a_live=False, quarantined=True`; `build_wave_comparison_report` và `run_daily_report` đều kiểm đủ cặp `lo2`.
  3. **Khóa, múi giờ, phạm vi đài thật (`494/494` lock, `804/804` bundle):** `parse_err = 0` trên toàn bộ `494/494`; giai đoạn `18–29/12` đạt **`0` lỗi trên `34/34` lock hiện có** *(thiếu `2` lock `MN` thứ Bảy: `19/12`, `26/12`)*; `34/34` `bundle.created_at < lock.locked_at` *(giả định `created_at` naive là `+07:00 VN`)*; **`0` lệch số đài trên `804/804` bundle**. **Giới hạn cố hữu:** `final_bundles.updated_at` là `NULL` ở `804/804` dòng; snapshot `predictions` thiếu `analysis_text`/`late`/`run_source`.
  > **Đính chính `PRJ-RETRACTION-001` (`29/12/2026`, `V11400 §34`):**
  > - **(1) Chỗ gốc:** `V11400 §33.2` mục 3, commit `2d5c664` (`29/12/2026 22:20 VN`).
  > - **(2) Nguyên văn câu sai/thiếu phạm vi:** *«giai đoạn `18–29/12` đạt `0` lỗi trên `34/34` lock hiện có (thiếu `2` lock `MN` thứ Bảy: `19/12`, `26/12`)»* (dễ gây hiểu nhầm chỉ thiếu 2 ngày lẻ hoặc là lỗi).
  > - **(3) Điều đúng + phép đo tái lập:** Trên `vietnix` RO, **`25/25` thứ Bảy `MN` từ `2026-07-11` đến `2026-12-26` cố ý KHÔNG có dòng `money_board_daily_lock`** theo luật chủ đích **`V10781 E5`** (owner ký `2026-07-05`, commit `f86d611`, `web/backend/_v10759_money_board.py:61-65, 529, 595-600, 792, 802-820`; `money_board_verdict_lock` tại `L1143-1149` không chặn `is_t7`). Dòng thứ Bảy `MN` duy nhất tồn tại là `2026-07-04` (`id=1`, `MN_ADAPTIVE_EXPLOIT_V1`, `songthu=["59","39"]`, `locked_at=2026-07-04T22:14:01+07:00` — trước ngày ký đúng `1` ngày, sau cutoff và lệch `bach_thu="68"`). Tái lập: `truy_goc_khoa_mn_thu_bay_20261229.py` (chỉ nội bộ) → [`evidence_khoa_hoi_quy_20261229/ket_qua_truy_goc_khoa_mn_thu_bay_20261229.json`](evidence_khoa_hoi_quy_20261229/ket_qua_truy_goc_khoa_mn_thu_bay_20261229.json).
  > - **(4) Quyết định đã dựa trên câu cũ:** **Không có** (`prereg v1.1` giữ nguyên bất biến; tác động kỳ vọng lên `prereg v1.1` là **`−2/42` ô `BT`**, **`0` ảnh hưởng sàn `ST` chính thức `≥ 20`**).
- **Tách `2` phép thử `MN` (`W1+W2 n=150`, cụm ngày):** (a) chất lượng tập cùng kích thước `~9,88` số: độ chính xác **`42,63%` vs nền `41,42%` (`+1,21pp`, `CI95 [−1,18, +3,60]pp`)**; (b) xếp hạng trên cùng tập: `A` **`42,0%` (`−0,63pp`, `CI95 [−8,49, +7,24]pp`)**, `A_CAP40` **`44,67%` (`+2,04pp`, `CI95 [−5,84, +9,93]pp`)** — **cả hai đều chứa `0` ⇒ `chưa được phép kết luận`**.
- **Cỡ mẫu ghép cặp (`d_i = metric(A+cap40) − metric(A)`, cụm ngày, `80%` power, `α=0,05` `2` phía):**
  - **BT (`W1+W2 n=450, 150d`, `mean=+2,0pp`, `CI95 [−0,41, +4,41]pp`, `VIF=0,9927`):** `+5pp ≈ 214 ô (71,3 ngày)` · `+3pp ≈ 595 ô (198,3 ngày)` · quan sát post-hoc (`+2,0pp`) `≈ 1.338 ô (446,0 ngày)`.
  - **`ST` chính thức (`MT/MB n=95, 68d`, thực tế `1,40` ô/ngày, chỉ `7` cặp bất đồng `4–88–3`, `VIF=1,0021`):** `+5pp ≈ 234 ô (167,1 ngày)` *(nếu `2,0` ô/ngày: `~117` ngày)* · `+3pp ≈ 650 ô (464,3 ngày)` · quan sát `≈ 5.279 ô (3.770,7 ngày)`.

### 33.3. Đăng ký trước (`prereg v1.1`), phản biện độc lập (`11/11`) & chốt vận hành `30/12`

- **Prereg khóa trước mẫu tiến (`dang_ky_truoc_ma_tran_2x2_20261229.json` v1.1, LF `SHA-256 = ae9b638c1b272613b640eb1ed1410a574fb6d9b022cc2b570dbb0916c943a453`):** mẫu tiến **`2026-12-30..2027-01-12` (`14` ngày/`42` ô; loại `29/12` đã xem)**; khóa `ma_tran_2x2` LF `1dbfa450…` & runner `v1.2.4` LF `3fc5ff5c…`; **`BT_W − BT_L >= 2`** trên `n >= 30`; **`st_official_ge1 >= 0`** kèm **sàn `st_official_n >= 20`** (`MT+MB`, dưới sàn ⇒ `CHUA_DU_MAU_ST`); không miền nào `BT ròng <= −2`; `FPC` chỉ đánh giá theo tính đúng. **Giới hạn trung thực (`H1`):** `__seal.json v1.2.4` chưa băm `source_predictions_json`/`predictions` thô nên cổng `7/7` chỉ chứng minh bất biến `7` cặp `lo2` + `top3`/trạng thái nhánh. **Câu chốt:** *«Không nhãn nào tự động đổi `FINAL A`; đề xuất đổi `FINAL` phải là quyết định riêng của Owner kèm phiếu cài. Giữ `A` + fix tính đúng là kết quả hợp lệ.»*
- **Phản biện độc lập (`835411c4`):** `2 HIGH` (`H1` mô tả vân tay `7/7`, `H2` tiêu chí BT/ST/lock) + `5 MEDIUM` (`M1..M5`) + `4 LOW` (`L1..L4`) = **`11/11` đã sửa và kiểm chứng lại**.
- **Chốt vận hành `30/12`:** giữ nguyên `B-WAVE1`, không chèn tổ hợp mới; `W3_LIVE` trong script phân rã đã mở tới `2027-01-12` (lát báo cáo, runner dùng `WAVE_PLANNED_DAYS=15`). Kiểm chỉ đọc `day_goi_s_dash_sau_xo.py`: **vẫn trỏ `shadow_v2_doc_lap/live_15d` (`v2.2`), chưa trỏ `B-WAVE1`** ⇒ **`S-DASH` chỉ cài khi Owner duyệt và đã cập nhật luồng sang `B-WAVE1`**. `GPT-OSS` vẫn chỉ xin duyệt `1` cặp canary `G14`. Cả hai báo riêng, không chặn `A/B`.

---

## 34. Phụ lục `29/12/2026 22:45 VN` — Truy gốc khóa `MN` thứ Bảy (`CO_CHU_DICH_V10781_E5`), hồi quy đảo `#1/#2` do trùng `#3`, thiết kế niêm phong đầu vào đợt kế & lịch `task-5526`

> **A vs Shadow:** chưa có mẫu tiến mới sau `29/12` — **kế hoạch 15 ngày (hiện đã chấm `3/45` ô)**.
>
> **Nhãn bắt buộc cho các kỳ `30/12/2026–12/01/2027`:** **`«replay sau xổ theo quy tắc đã khóa»`** (do `__seal.json v1.2.4` chưa băm `source_predictions_json` và `predictions` thô).
> **Đính chính phạm vi nhãn (`29/12/2026 23:10 VN`, `§34.3`):** nhãn **`«replay sau xổ theo quy tắc đã khóa»` CHỈ áp cho ma trận `2×2`**; **`7` nhánh `B-WAVE1` có biên nhận niêm phong riêng trước cutoff** (hai loại bằng chứng khác nhau, không đánh đồng).
>
> **Số tệp trong commit này:** thư mục [`evidence_khoa_hoi_quy_20261229/`](evidence_khoa_hoi_quy_20261229/) chứa đúng **`5` tệp sạch** (`4` JSON + `1` MD: `ket_qua_truy_goc_khoa_mn_thu_bay_20261229.json`, `ket_qua_hoi_quy_dao_12_20261229.json`, `ket_qua_selftest_niem_phong_dau_vao_20261229.json`, `ket_qua_phan_bien_khoa_hoi_quy_20261229.json`, `THIET_KE_BANG_CHUNG_TRUOC_CUTOFF_DOT_KE_20261229.md`; **`0` tệp `.py`** theo `C34-2`) + `1` `REPORT_V11400.md` = **`6` tệp thay đổi**. **`\$0,00` API trả phí · `0` sửa `web/` · `0` sửa runner `v1.2.4` (`3fc5ff5c…`) · `0` sửa `prereg v1.1` (`ae9b638c…`) · `0` ghi `vietnix` · `0` push kho mã.**

### 34.1. Bảng bằng chứng `5` cột (`nguyên nhân · đã sửa và kiểm · còn thiếu · ai · mốc`)

| Hạng mục | Nguyên nhân | Đã sửa và kiểm | Còn thiếu | Ai | Mốc |
|---|---|---|---|---|---|
| **`F-LOCK-MN`** *(mã thứ `26`)* | **KHÔNG phải lỗi — `CO_CHU_DICH_V10781_E5`:** Owner ký `V10781 E5` (`2026-07-05`, commit `f86d611`) cấu hình `NGHỈ THỨ 7` cho `MN` (`4` đài, vốn cao nhất tuần). `_v10759_money_board.py:61-65, 529, 595-600, 792, 802-820` cố ý bỏ qua chèn `money_board_daily_lock`; `money_board_verdict_lock` (`L1143-1149`) không chặn `is_t7`. | Truy gốc `vietnix` RO: `25/25` thứ Bảy `MN` (`2026-07-11..2026-12-26`) không có dòng khóa; dòng duy nhất `2026-07-04` (`id=1`, `MN_ADAPTIVE_EXPLOIT_V1`, sau cutoff `22:14:01+07:00`, lệch `bach_thu="68"`). `W1+W2` có `22/450` (`4,89%`) ô `MN` T7 vào bảng `2×2` qua `CREATED_BEFORE_CUTOFF_ONLY` (`W0`: `14` giữ, `2` loại tiền `V10917`). Cron `_v10834_lock_freeze.py` (`43 15`, `56 16`, `56 17`) chuyển hướng ra tệp log riêng (không vào `journalctl -u lottery`); `MN` `23/12` & `29/12` khóa đúng `15:43:01`. **Không viết bản vá giả.** Đã rút lại `4` phần tại `§33.2`. | Theo `prereg v1.1` (giữ nguyên): `2027-01-02` & `2027-01-09` `MN` sẽ bị loại khỏi mẫu **`BT` (`42 → 40`, là số ô BT *tối đa* có thể đủ điều kiện, không phải `40` ô đã đạt; vẫn `≥ 30`; `0` ảnh hưởng sàn `ST` chính thức `≥ 20` — `MT/MB = 28` ô)**. Chưa truy vấn riêng bảng `money_board_verdict_lock` trên `vietnix`. Tùy chọn chính sách (không phải lỗi): chỉ thêm khóa đo lường vốn `=0` nếu Owner duyệt riêng (khuyên giữ nguyên `V10781 E5`). | Agent Code *(Owner chỉ nếu đổi chính sách)* | `30/12 19:05` (`MN` T4 bắt buộc có lock) · `02/01` & `09/01` |
| **Hồi quy đảo `#1/#2` do trùng `#3`** | Trên `2026-09-30 MB` (`bundle 984`), `gpt-oss-120b` trùng cặp `64–64` ở hạng `#3`. Khi ghép `FPC` + `cap40`, bỏ `64` làm tăng tỉ trọng họ `ML_TREE_META` (`0,454793 → 0,485183`), kéo `sc_tree` giảm và `sc_rem` tăng nên `['91','89']` đảo thành `['89','91']` (`dBT=−1`). | Dựng `kiem_hoi_quy_dao_12_do_trung_hang3_20261229.py`: **`4/4 RM-15` ĐẠT** (gồm tái lập `2026-09-30 MB`, ca tối thiểu nhân tạo chỉ đảo khi có `cap40`, và phép thử âm `per-number cap` dùng điều kiện `AND` chặt sau `C34-3`). | Chưa chạy trên bản nâng đợt kế (giữ nguyên runner `v1.2.4` và `prereg v1.1` trong đợt `30/12–12/01`). | Agent Code | Trước đợt kế sau `12/01/2027` |
| **Sandbox `PP-1` sau `FPC`** | Tách riêng khỏi `prereg v1.1`: kiểm chứng việc tính lại số cử tri duy nhất `≥ 3` của `PP-1` sau khi loại phiếu trùng `FPC`. | `8` ca phantom (đủ `6/6` `known_6`), truyền `a_live` giữ tie-break (`C34-4`): **`changed_top2_count = 0`, `delta_bt = 0`, `delta_st_exploratory = 0`**. Phản biện độc lập kiểm thêm có bật `cap40` vẫn cho `0/8` đổi top-2. | Không bật `V10640 MN`/`cap40` và lệch làm tròn nhỏ `stored-vs-raw` trong bản sandbox gốc (đã ghi chú rõ trong JSON). | Agent Code | Giữ ngoài `prereg` |
| **Thiết kế niêm phong đầu vào đợt kế** | `__seal.json v1.2.4` chưa băm `source_predictions_json` và `predictions` thô nên `30/12–12/01` chỉ chứng minh bất biến `7` cặp `lo2` + `top3`/trạng thái nhánh. | Hoàn tất thiết kế `THIET_KE_BANG_CHUNG_TRUOC_CUTOFF_DOT_KE_20261229.md` và prototype dry-run (`4/4 RM-15` ĐẠT: `T1` lật `1` ký tự `verdict_reason`, `T2` đảo thứ tự dòng giữ nguyên hash, `T3` chặn ghi lần 2, `T4` từ chối sau cutoff). `0` SSH, `0` cron. | Khoảng cách trước khi chạy live đợt kế (`C34-5`): chưa triển khai `serving_models_manifest_sha256`, `code_lf_sha256.main_py`, ràng buộc `date/target_region`, chuẩn hóa `main_numbers` (list vs chuỗi JSON), tự kiểm chặn `results_table_empty=False`, test lật `1` ký tự `SPJ`, biên `now == cutoff`, và từ chối `datetime` naive. | Agent Code *(Owner duyệt sau `12/01`)* | Sau `12/01/2027` |
| **Lịch `19:05` ngày `30/12` (`task-5526`)** | Prompt `task-5459` cũ còn gộp `QD-104`, `12` báo cáo cũ, `FU-550` vào danh sách quá hạn, thiếu `F-LOCK-MN` và nhãn bắt buộc. | Hủy `task-5459`, tạo **`task-5526` (`5 19 30 12 *`)**: khóa đúng **`4` nhóm quá hạn** (`F-493 Linux lab`, `F-496 (7 trang)`, `QD-056 (D-2, RM-01)`, `H0018/H0020/H0021`), bảng A–Shadow từng miền + lý do ô thiếu, kiểm `F-LOCK-MN`, nhãn **`«replay sau xổ theo quy tắc đã khóa»`**, định dạng `5` cột và tiêu đề **«phụ lục kế tiếp (số § trống tiếp theo, dự kiến `§35`)»**. Giữ nguyên `9` lịch còn lại (`10` lịch sạch). | Chưa tới giờ chạy `30/12 19:05 VN`. | Agent Code | `30/12 19:05 VN` |

### 34.2. Phản biện độc lập (`60011085`), cập nhật sổ `7.A` (`26` mã) & `2` việc chờ Owner tách riêng

- **Phản biện độc lập (`60011085-3782-43eb-90c5-ed4eef1d2be4`):** **`PASS_WITH_FINDINGS`** — `0 HIGH`, **`3 MEDIUM`** (`C34-1`, `C34-2`, `C34-5`), **`4 LOW`** (`C34-3`, `C34-4`, `C34-6`, `C34-7`); **`7/7` đã xử lý** và ghi tại [`evidence_khoa_hoi_quy_20261229/ket_qua_phan_bien_khoa_hoi_quy_20261229.json`](evidence_khoa_hoi_quy_20261229/ket_qua_phan_bien_khoa_hoi_quy_20261229.json). Cả `2` script đã sửa đều chạy lại `exit 0`.
- **Cập nhật sổ `7.A` & cổng chống rơi việc:** bổ sung hợp lệ mã **`F-LOCK-MN`** (**`25 → 26` mã, `0` đã đóng**) và chạy lại `kiem_chong_roi_viec.py --chup` (lý do: thêm mã mới hợp lệ `F-LOCK-MN`, không rơi/xóa mã cũ) rồi `--kiem` (`RC=0`).
- **Hai việc chờ Owner tách riêng (không chặn `A/B`):**
  1. **`S-DASH` (`v1.2`):** `day_goi_s_dash_sau_xo.py` vẫn trỏ `shadow_v2_doc_lap/live_15d` (`v2.2`), chưa trỏ `B-WAVE1`; `task-4136` đã `CLEARED` — chỉ cài khi Owner duyệt **và** đã đổi luồng dữ liệu sang `B-WAVE1`.
  > **Đính chính `PRJ-RETRACTION-001` (`29/12/2026 23:10 VN`, `§34.3`):**
  > - **(1) Chỗ gốc:** `REPORT_V11400.md §32.3:1281` (commit `064e158`, `29/12 21:39` — lần đầu, vốn có ghi chú thận trọng *«agent không chủ động hủy, chưa xác minh nguyên nhân»*) và **`§34.2:1358`** (commit `b6d5861` kho `Lottery_AI_Notion_Reports`, `29/12 22:45`; bản sao nội bộ kho `Lottery_AI_Test` là `c97ecda`), cùng `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`7.A` `L218, 220, 225, 238`) và `SO_TUONG_TAC_OWNER.md:1143`. *(Lưu ý: `§33` commit `2d5c664` không nhắc `task-4136` hay `CLEARED`.)*
  > - **(2) Nguyên văn câu sai:** *«`task-4136` đã `CLEARED`»* (ở `§34.2:1358`, làm rơi ghi chú thận trọng của `§32.3:1281` và suy rằng tác vụ đã bị xóa).
  > - **(3) Điều đúng + bằng chứng:** **`task-4136` đã kích hoạt lúc `29/12 22:48:00 VN`**, kiểm điều kiện thấy `day_goi_s_dash_sau_xo.py:38,124,129` (tái lập được từ kho) còn trỏ `shadow_v2_doc_lap/live_15d` (`SV2-WAVE1`, `v2.2`) ⇒ **`NO-GO`, tự kết thúc (`iteration 1/1`)**, `0` sửa tệp, `0` restart `lottery`, `0` đẩy dữ liệu, chưa bàn giao `2` link. Quan sát `vietnix` chỉ đọc lúc `22:48:12`: `active`, `HEALTH=200`, `NO_SCOPE15_LOG` ở đường dẫn đoán *(các dữ kiện runtime `22:48:00`/`22:48:12` là quan sát phiên trực tiếp, **chưa lưu tệp biên nhận riêng**; chưa xác minh `scope15 22:35` và chưa đối chiếu `15` tệp nền vì đã dừng sớm ở điều kiện luồng dữ liệu)*. Nguyên nhân sai: suy từ việc tác vụ không còn hiện trong danh sách `manage_task`.
  > - **(4) Quyết định đã dựa trên câu sai:** *«không cài tối `29/12`»* — quyết định này **vẫn đúng** nhờ lý do độc lập (luồng còn trỏ `v2.2`). **Không tạo lại lịch cũ.**
  2. **`GPT-OSS` (`G14` Canary `1` cặp):** `14/14` dry-run `\$0,00`, `approved=false` — chờ Owner duyệt `1` dòng để chạy đúng `1` cặp xác nhận `Google/16K`.

### 34.3. Phụ lục đính chính `29/12/2026 23:10 VN` — Độ nhạy `2×2` bỏ `22` ô `MN` T7 (`S1=428`, `S2=261`), sửa `task-5389` → `task-5633`, siết `task-5526` → `task-5634` & thu hẹp nhãn

> **A vs Shadow:** chưa có mẫu tiến mới sau `29/12` — **kế hoạch 15 ngày (hiện đã chấm `3/45` ô)**.
>
> **Số tệp trong commit này:** bổ sung đúng **`2` tệp JSON sạch** (`ket_qua_do_nhay_2x2_bo_mn_thu_bay_20261229.json`, `ket_qua_phan_bien_do_nhay_va_dinh_chinh_20261229.json`; **`0` tệp `.py`**) vào [`evidence_khoa_hoi_quy_20261229/`](evidence_khoa_hoi_quy_20261229/) + `1` `REPORT_V11400.md` = **`3` tệp thay đổi**. **`\$0,00` API mới · `0` sửa `web/` · `0` sửa runner `v1.2.4` (`3fc5ff5c…`), `ma_tran_2x2` (`1dbfa450…`), `prereg v1.1` (`ae9b638c…`), hay JSON `2×2` đã công bố (raw `a33a3ddf…` / LF `28e65057…`).**

#### Bảng độ nhạy `2×2` — **`DO_NHAY_TRONG_CUA_SO_CHON`** *(không phải xác nhận độc lập; không sửa `prereg v1.1`; không chọn lại ngưỡng)*

| Lát (`n`) | Miền (`n`) | `A` BT% | `A_CAP40` (`ΔBT`, `W–T–L`, `p`) | `A_CAP40_FPC` (`ΔBT`, `W–T–L`, `p`) | `ST` chính thức (`A → CAP40`) | `FPC` đổi trên `CAP40` |
|---|---|---|---|---|---|---|
| **`FULL_450_TRUY_VET` (`450`)** | `ALL` (`450`) | `34,44%` | **`+9`** (`20–419–11`, `0,1496`) | **`+8`** (`20–418–12`, `0,2153`) | `48/95 → 49/95` (`+1`) | `2` (`dBT=−1`) |
| `FULL_450_TRUY_VET` | `MN` (`150`) | `42,00%` | `+4` (`4–146–0`, `0,125`) | `+4` (`4–146–0`, `0,125`) | `0/0` | `0` |
| `FULL_450_TRUY_VET` | `MT` (`150`) | `33,33%` | `+4` (`9–136–5`, `0,4240`) | `+4` (`9–136–5`, `0,4240`) | `18/29 → 18/29` | `1` (`0`) |
| `FULL_450_TRUY_VET` | `MB` (`150`) | `28,00%` | `+1` (`7–137–6`, `1,0`) | `+0` (`7–136–7`, `1,0`) | `30/66 → 31/66` (`+1`) | `1` (`−1`) |
| **`S1_BO_22_MN_T7` (`428`)** | `ALL` (`428`) | `33,18%` | **`+7`** (`18–399–11`, `0,2649`) | **`+6`** (`18–398–12`, `0,3616`) | `48/95 → 49/95` (`+1`) | `2` (`dBT=−1`) |
| `S1_BO_22_MN_T7` | `MN` (`128`) | `39,06%` | **`+2`** (`2–126–0`, `0,5`) | **`+2`** (`2–126–0`, `0,5`) | `0/0` | `0` |
| `S1_BO_22_MN_T7` | `MT` (`150`) | `33,33%` | `+4` (`9–136–5`, `0,4240`) | `+4` (`9–136–5`, `0,4240`) | `18/29 → 18/29` | `1` (`0`) |
| `S1_BO_22_MN_T7` | `MB` (`150`) | `28,00%` | `+1` (`7–137–6`, `1,0`) | `+0` (`7–136–7`, `1,0`) | `30/66 → 31/66` (`+1`) | `1` (`−1`) |
| **`S2_CHUAN_TIEN_CO_KHOA_HOP_LE` (`261`)** | `ALL` (`261`) | `37,16%` | **`+2`** (`7–249–5`, `0,7744`) | **`+2`** (`7–249–5`, `0,7744`) | `48/95 → 49/95` (`+1`) | **`0`** (`0`) |
| `S2_CHUAN_TIEN_CO_KHOA_HOP_LE` | `MN` (`128`) | `39,06%` | `+2` (`2–126–0`, `0,5`) | `+2` (`2–126–0`, `0,5`) | `0/0` | `0` |
| `S2_CHUAN_TIEN_CO_KHOA_HOP_LE` | `MT` (`42`) | `40,48%` | **`+0`** (`2–38–2`, `1,0`) | **`+0`** (`2–38–2`, `1,0`) | `18/29 → 18/29` | `0` |
| `S2_CHUAN_TIEN_CO_KHOA_HOP_LE` | `MB` (`91`) | `32,97%` | **`+0`** (`3–85–3`, `1,0`) | **`+0`** (`3–85–3`, `1,0`) | `30/66 → 31/66` (`+1`) | `0` |

- **Ghi chú kỹ thuật bắt buộc (`C343-3`, `C343-4`, `C343-5`):**
  1. Cổng **`64/64`** là **cổng đối chiếu khớp bản công bố `W1_W2_MAIN`** *(gọi lại `M.summarize_variant` trên `w12_rows` của `M.main()`, không phải phép tái tính độc lập thuật toán gốc)*.
  2. **`S2` loại `189` ô (`NO_LOCK_ROW: 36` = `22` `MN` T7 + `14` khác `2026-08-03..10-10`; `LOCK_AFTER_CUTOFF: 12` `2026-08-11..09-08`; `LOCK_BT_MISMATCH: 141` `2026-08-02..12-01` trước `V11221` ngày `2026-12-02 07:22 VN`, commit `bcdbdfd` — **`0` dòng loại sau `2026-12-01`**).** Hiệu ứng chọn mẫu rất mạnh quanh mốc `V11221`: **`MT` mất `108/150` (`72,0%`), `MB` mất `59/150` (`39,3%`)**, `MN` giữ `128/128` ngày thường; nền `BT` của `A` tăng (`MT 33,33% → 40,48%`, `MB 28,00% → 32,97%`); cả `2` ca `FPC` đổi trên `A_CAP40` (`2026-09-06 MT`, `2026-09-30 MB`) đều rơi vào nhóm `LOCK_BT_MISMATCH` ⇒ `S2` có `0` ô `FPC` đổi.
  3. **Hạn chế script (`C343-3`):** `do_nhay_2x2_bo_mn_thu_bay_20261229.py` chưa kiểm tường minh `'T' in locked_at`; phản biện độc lập `06ac360b` đã kiểm trực tiếp trên snapshot xác nhận `0` dòng thiếu `'T'` và `0` cặp `(date, region)` trùng khóa nên `261/189` chính xác.

#### Bảng bằng chứng `5` cột (`nguyên nhân · đã sửa và kiểm · còn thiếu · ai · mốc`)

| Hạng mục | Nguyên nhân | Đã sửa và kiểm | Còn thiếu | Ai | Mốc |
|---|---|---|---|---|---|
| **Độ nhạy `S1` (`428`) / `S2` (`261`)** | Mẫu lịch sử `W1+W2` (`450`) nhận `22` ô `MN` T7 qua `created_at`, khác chuẩn khóa hợp lệ của mẫu tiến. | Chạy `do_nhay_2x2_bo_mn_thu_bay_20261229.py` → `64/64` đối chiếu khớp `W1_W2_MAIN`, `PUB_SHA_UNCHANGED=True` (raw `a33a3ddf…` / LF `28e65057…`). `A_CAP40` đổi **`+9 → +7` (`S1`) → `+2` (`S2`)**; `ST` chính thức giữ nguyên **`48/95 → 49/95` (`+1`)**. | Không phải xác nhận độc lập (`DO_NHAY_TRONG_CUA_SO_CHON`). Cần thêm kiểm tường minh `'T' in locked_at` nếu chạy lại trên snapshot khác (`C343-3`). | Agent Code | Đọc mẫu tiến `13–14/01/2027` |
| **Lỗi giờ khóa `task-5389` → `task-5633`** | Mục (5) cũ đòi khóa `MN/MT/MB` `30/12` lúc `15:30`, trong khi cron `_v10834_lock_freeze.py` chỉ chạy `15:43:01 / 16:56:01 / 17:56:01` ⇒ sẽ báo `NO-GO` sai. | Hủy `task-5389`, tạo **`task-5633` (`30 15 30 12 *`)**: mục (5) ghi **`CHUA_DEN_GIO_KHOA`** (không tính `NO-GO`), nêu rõ kiểm trước giờ khóa không phải biên nhận thành công. | **Mới là lịch đặt, chưa phải biên nhận thành công.** | Agent Code | `30/12 15:30 VN` |
| **Lịch kiểm toán `task-5526` → `task-5634`** | Siết yêu cầu cho **`§35`**: mở đầu bằng bảng `A–Shadow` từng miền từ biên nhận riêng `B-WAVE1`, thu hẹp nhãn, chuẩn `F-LOCK-MN`, `QD-056 D2`, `S-DASH` cần dry-run trước. | Hủy `task-5526`, tạo **`task-5634` (`5 19 30 12 *`)**; giữ đủ `26` mã, đúng `4` nhóm quá hạn (`F-493`, `F-496`, `QD-056 D2`, `H0018/H0020/H0021`), `5` cột bắt buộc, `0` push cả `2` kho khi chưa có quyền. | **Mới là lịch đặt, chưa phải biên nhận thành công.** | Agent Code | `30/12 19:05 VN` (`§35`) |
| **Đính chính `task-4136` (`S-DASH`)** | Suy tác vụ bị xóa từ việc không còn hiện trong danh sách `manage_task`. | Rút lại đủ `4` phần `PRJ-RETRACTION-001` tại `§34.2:1358` + cập nhật `7.A`; ghi rõ `scope15 22:35` & `15` tệp nền `CHƯA_XÁC_MINH`. Không tạo lại lịch cũ. | `S-DASH` **chưa cài, chưa bàn giao**; chỉ trình lịch mới sau dry-run đọc đúng `B-WAVE1` và dữ liệu hiển thị khớp phiếu chấm (`HEALTH=200` không thay được kiểm đó). | Agent Code *(Owner duyệt sau dry-run)* | Chưa đặt lịch mới |
| **Thu hẹp nhãn & `F-LOCK-MN`** | Nhãn `«replay…»` ở `§34` viết rộng, dễ đánh đồng `7` nhánh `B-WAVE1` với ma trận `2×2`; `40` dễ hiểu nhầm là đã đạt. | Thu hẹp nhãn **`«replay sau xổ theo quy tắc đã khóa»` CHỈ áp cho ma trận `2×2`** (`7` nhánh `B-WAVE1` có biên nhận niêm phong riêng); ghi rõ **`40` là số ô BT tối đa**, `02/01` & `09/01` = **`NGHỈ_THEO_CHÍNH_SÁCH_V10781_E5`**, `30/12` `MN` bắt buộc có khóa. | Chưa truy vấn `money_board_verdict_lock` trên `vietnix` (không suy rộng sang bảng đó). | Agent Code | `30/12 19:05` · `02/01` & `09/01` |

- **Phản biện độc lập (`06ac360b-8bac-4917-b2bd-83b65b37bb4a`):** **`PASS_WITH_FINDINGS`** (`0 HIGH / 4 MEDIUM / 2 LOW`), đã xử lý **`6/6`** tại [`evidence_khoa_hoi_quy_20261229/ket_qua_phan_bien_do_nhay_va_dinh_chinh_20261229.json`](evidence_khoa_hoi_quy_20261229/ket_qua_phan_bien_do_nhay_va_dinh_chinh_20261229.json).
- **Lưu ý hiển thị `manage_task list`:** kiểm `23:09 VN` thấy `6` lịch (`task-4690..4692`, `task-4825`, `task-5633`, `task-5634`); `task-4496..4499` (`B-WAVE1`) **không hiện** trong danh sách — cùng hiện tượng UI đã gặp với `task-4136` (vẫn tự chạy đúng giờ), nên **KHÔNG suy là bị xóa** và **KHÔNG tạo lịch trùng**.
- **Số `§35` giữ nguyên cho kiểm toán ngày `30/12 19:05 VN` (`task-5634`), mở đầu bằng bảng `A–Shadow` từng miền.**


### 34.4. Rà soát song song 4 tuyến trước giờ cắt `30/12` (`2026-12-30 13:25 VN` — **`0` AI trả phí mới, `0` sửa `web/`, `0` số dự đoán `30/12`, `0` ghi đĩa trên cả hai VPS**)

> **Ghi chú phân tầng:** `## 35` được giữ riêng cho kiểm toán kết quả thật sau xổ **`30/12 19:05 VN`** (`task-5772`). Mục `34.4` này chỉ ghi bằng chứng thật đã kiểm trước giờ cắt `30/12`; `30/12` đang ở trạng thái **`CHUA_DEN_GIO_KHOA`**. Nhãn *«replay sau xổ theo quy tắc đã khóa»* **CHỈ** áp cho ma trận `2×2`, **KHÔNG** áp cho `7` nhánh `B-WAVE1` (có biên nhận niêm phong riêng trước cutoff).

#### 1. Mở đầu bằng kết quả thật `FINAL A vs Shadow` (`29/12/2026` — **`3/45` ô đã chấm; `30/12` `CHUA_DEN_GIO_KHOA`**)

| Miền | Bundle `A` · Khóa trước cutoff | `A_LIVE` (`BT / ST`) | `B0 == A` · `A_FIX` | `B1_D6_CAP40` (`BT / ST`) | `B2 / B2_FIX` (`BT / ST`) | `B3_CNT_S1` (`BT / ST`) | Đối chiếu ngoài `OP-GAP-01` |
|---|---|---|---|---|---|---|---|
| **MN** | `1520` · `lock=492` (`BT=true`, `ST=false`) | `["81","10"]` (`0 / 0`) *(loại Bến Tre theo `F-BT`)* | `true` · `false` | `["45","13"]` (`0 / 0`) | `["81","10"]` (`0 / 0`) | `["10","81"]` (`0 / 0`) | `SHA` khớp · `7/7 lo2` khớp · `S4/S5=PASS` |
| **MT** | `1522` · `lock=493` (`BT=true`, `ST=true`) | `["24","18"]` (`0 / 1`) | `true` · `false` | **`["18","24"]` (`1 / 1`)** *(đảo thứ tự)* | `["24","18"]` (`0 / 1`) | `["24","82"]` (`0 / 0`) *(mất `ST`)* | `SHA` khớp · `7/7 lo2` khớp · `S4/S5=PASS` |
| **MB** | `1524` · `lock=494` (`BT=true`, `ST=true`) | `["83","10"]` (`0 / 0`) | `true` · `false` | `["52","83"]` (`0 / 0`) | `["83","33"]` (`0 / 0`) | `["33","83"]` (`0 / 0`) | `SHA` khớp · `7/7 lo2` khớp · `S4/S5=PASS` *(caveat `F-002`: `pp1_events_count=0` cạnh `pp1_modified_numbers=["52"]`)* |

- **Sửa lịch `30/12` ngay trước giờ cắt:** đã hủy `task-5696`, `task-5697` *(loại rủi ro `15:46` định tạo lại cả cụm 4 daemon khi MT/MB và các lượt chấm chưa đến giờ)*, `task-5698`; thay bằng **`5` mốc tách miền**: **`task-5768`** (`15:30`), **`task-5769`** (`15:46` **chỉ MN**, cấm tạo lại cụm 4), **`task-5770`** (`16:50` chấm MN + tiền kiểm MT), **`task-5771`** (`17:50` hậu kiểm MT + tiền kiểm MB), **`task-5772`** (`19:05` `## 35`).

#### 2. Bảng `5` cột — kết quả `4` tuyến rà soát & `4` nhóm quá hạn *(giữ nguyên hạn gốc, `0/26` đóng sớm)*

| Hạng mục | Nguyên nhân | Đã sửa và kiểm | Còn thiếu | Ai | Mốc |
|---|---|---|---|---|---|
| **Tuyến 1 — Vận hành `S1..S6` & `OP-GAP-01`** | `chay_ung_vien_b_song_song.py` (`v1.2.4`, LF `3fc5ff5c…`, **khóa không sửa**) đọc `__score_v1.json` tại `L949/L1317` nhưng **chưa tự kiểm `seal_receipt_sha256` và `7/7 lo2`**; tệp `task-*.log` trên UI đều `0` byte. | Chạy `kiem_chuoi_van_hanh_va_khop_phieu_20261230.py`: **`4/4` tệp khóa khớp SHA**; **`3/3` ca biên `RM-15` đạt** (`E1_CHAY_TRUNG`, `E2_TRE_CUTOFF`, `E3_PHIEU_CHAM_KHONG_KHOP_PHIEU_KHOA`); `3/3` ô `29/12` khớp `SHA` & `7/7 lo2` *(ghi trung thực `MN seal 15:44:14` ghi `runner_version='1.2.2'` trước khi bản vá append `run_log` chạy từ `16:46:53`)*; `30/12 MN RO` = `1` bundle (`1526`), `0` kết quả, `CHUA_DEN_GIO_KHOA`. | Chạy cổng kiểm ngoài bắt buộc ở `16:50`, `17:50`, `19:05`; không sửa runner `v1.2.4` giữa đợt. | **Agent Code** | **`30/12 15:30 / 15:46 / 16:50 / 17:50 / 19:05`** |
| **Tuyến 2 — 6 tầng `L1..L6`, hồi quy `#3` dup & phản ví dụ** | Cần kiểm rạch ròi từng tầng trên nền `FINAL A`, tách `cap40` khỏi `FPC`, và chứng minh bằng ô thật lý do chưa ghép luật Phúc / Hermes / Ridge. | Chạy `ra_soat_6_tang_va_phan_vi_du_20261230.py`: **`9/9` khớp số `444` JSON** (`DEV=276`, `HO=168`, không ghi đè tệp cũ); hồi quy **`2026-09-30 MB` `#3` dup đạt `4/4 RM-15`**; giữ riêng **`A+cap40`** khỏi `FPC` (*lát `S2_261`: `+2/+2 BT`, `p=0,7744`, `MT +0`, `MB +0`, `SToff 48/95→49/95`; **loại `189/450` ô gồm `MN 22/150 (14,67%)`, `MT 108/150 (72,0%)`, `MB 59/150 (39,33%)`** ⇒ tín hiệu yếu, chưa đáng cài*); trích **`25/25` ô phản ví dụ thật** (`3` ô cho `H1..H4`, `P1`, `P3`, `ML_RIDGE_8FEAT_ASOF`, `D2_DROP_SMART_ENSEMBLE`; `1/1` cho `P2`) — tất cả **`KHONG_XET_GHEP`** *(riêng `PROP-HERMES-AUDIT-LOCK` bất biến `L6` đã áp ở Shadow)*. | Chờ dữ liệu tiến `B-WAVE1` tới `12/01/2027` (`45` ô) và `prereg 2×2 v1.1` (tối đa `40` ô BT). | **Agent Code** | **`12–14/01/2027`** |
| **Tuyến 3 — Phản biện độc lập (`e65deea0`)** | Cần kiểm chéo độc lập trực tiếp trên `6` biên nhận gốc `29/12`, `3` JSON mới, phiếu `FU-496`, `5` prompt lịch và bảo mật. | Verdicts: **`PASS_WITH_FIXES` (`0 HIGH / 1 MEDIUM / 4 LOW / 6 PASS`)**. Đã xử lý **`5/5`**: **`F-001` (`MEDIUM`)** siết regex hủy lịch thật (`task-4496..4499` về `cancel=False`, `task-5696..5698` = `cancel=True`); **`F-002`** ghi caveat `MB__seal.json`; **`F-003`** làm rõ mốc `run_log` `MN`; **`F-004`** ghi đủ mẫu số `MN 22/150`, `MT 108/150`, `MB 59/150`; **`F-005`** ghi rõ `81` `MN 1520` là tại đài Bến Tre. | Không còn lỗi `HIGH`/`MEDIUM` mở. | **Research Critic + Agent Code** | **Đã xong (`30/12 13:23`)** |
| **Quá hạn 1 — `F-493` Linux lab** *(hạn gốc `2026-12-19`)* | Máy dev Windows chưa có WSL/Docker để kiểm `FU-493-CORE` trên Linux cách ly. | Kiểm lại: `wsl --status` **`RC=50`**, `docker --version` thiếu (`FileNotFoundError`), xác nhận SHA LF **`8333fd352fadf42a`** (manifest) & **`acdd534bd2d04a42`** (diff) nguyên vẹn. | Thiếu môi trường Linux cách ly ngoài VPS live. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-19`** · soát `30/12 19:05` |
| **Quá hạn 2 — `F-496` 7 trang thật** *(hạn gốc `2026-12-24 / 2026-12-28`)* | Phiếu cũ `27/12` đã trễ `3` ngày; chưa có xác nhận mở mắt `7` trang thật của Owner. | Xuất **`PHIEU_KY_VONG_FU496_20261230.md`** từ `vietnix` RO (`28–29/12` & `30/11–29/12`, **`0` số `30/12`**); xác nhận tĩnh `settings.html:2740` giữ nguyên; kiểm HTTP ẩn danh `/monitoring` trả **`303 → /login?next=/monitoring`**. | Chờ Owner mở xác nhận `7` trang thật (`0` tự đóng). | **Owner + Agent Code** | **Giữ hạn gốc `24/12 & 28/12`** · soát `30/12 19:05` |
| **Quá hạn 3 — `QD-056 D2` (`RM-01`)** *(hạn gốc `2026-12-29`)* | Manifest dev `artifacts/live_sync/latest_manifest.json` đứng ở `2026-12-23` do `_sync_live_forensic_inputs.py` chép `1,13 GB` ra thư mục tạm trên `vietnix` (cấm trong đợt RO). | Chạy đúng logic `Đ1/Đ2/Đ2b/Đ2c/Đ2d/Đ3/Đ4` của `_v11056_do_d2_mn.py` **trực tiếp trên `vietnix` `mode=ro`** (`0` ghi tạm, tuổi **`0,0h < 6h`**): **`n=2.479` ngày (`2020-01-03..2026-12-29`)**, `D1 k=70,5 → D1+D2 k=91,1 (+29,2%)`, lợi thế **`+0,018pp` vs `+0,037pp`** (`CI95 ±0,225pp`), `Đ4` `chi_D2 = 75/3.991 (1,9%)` ⇒ **`KHÔNG_KHẢ_THI`**. | Chờ Owner chốt đóng `QD-056 D2` hay cập nhật lại manifest dev sau đợt RO. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-29`** · soát `30/12 19:05` |
| **Quá hạn 4 — `H0018/H0020/H0021` & sao lưu `docs/hermes`** *(hạn gốc `2026-12-29`)* | Chưa có bản sao lưu tài liệu `docs/hermes` ngoài VPS Hermes trước hạn `15/01/2027` và chưa đối chiếu bản gốc `H0018/H0020/H0021`. | **Xác minh RO trên VPS Hermes (`0` ghi):** `H0020` có tệp rời `H0020_XU_LY_PHAN_TICH_SKIP_MB_20261216.md` (`2.968` B); `H0018` & `H0021` **chưa từng có tệp rời** (xác nhận từ kiểm kê `16/12` `BAN_DO_HIEU_BIET_DAY_DU_20261216.md:65` & `TONG_HOP_DOT1_20261216.md:29`), hồ sơ gốc nằm ở `kiem_chung_ml_20261216.md`, `skip_impact_20261216.md`, `pit_mb_20261216.md`, `NHAT_KY_HERMES.md`, `CHANGELOG_HERMES.md` (**`0` lỗi kỹ thuật rơi khỏi `7.A`**). Đã **stream sao lưu RO** ra `hermes_docs_archive_20261230.tar.gz` (**`15.163.122` B, `2.396` tệp thường, `sha16=edc3f95ba953d252`**, đọc lại `tarfile` đạt). | Chưa chốt đóng `H0018/H0020/H0021` trong `7.A` chờ rà `30/12 19:05` & quyết định `QD-104`. | **Agent Code + Owner** | **Giữ hạn gốc `2026-12-29`** · soát `30/12 19:05` |
| **Kiểm sáng `30/12` (`F-BT D+1`, `F-KEY`, `F-539a`, `F-545`)** | Kiểm đầu ngày theo lịch `7` ngày (chưa có kết quả xổ `30/12`). | `F-BT D+1` nửa sáng **`ĐẠT`** (`05:15:00` giữ đủ `3` đài Thứ Tư: Cần Thơ, Sóc Trăng, Đồng Nai; `bundle=1526`); `F-KEY` `or_err=0`; `F-539a` `quarantine=0`, `system_alerts=0`; `F-545` `access.log` `566` dòng (`login_next_200=8`, `admin_303=5`, `post_login_200=0`, `post_login_401=0`). | Nửa sau xổ `F-BT D+1`, `F-LOCK-MN` (`30/12` bắt buộc có khóa), `F-539a D+2`, và đăng nhập thật `4` bước `F-545`. | **Agent Code + Owner** | **`30/12 19:05`** |

- **Tách riêng (chưa bàn giao / chưa duyệt — không chặn Shadow):** **`S-DASH`** chưa bàn giao URL (chờ dry-run đọc đúng `B-WAVE1` khớp phiếu chấm + khung cài riêng); **`GPT-OSS` Canary** (`Google/16K`) chưa được duyệt chạy trả phí (`REGIME_2` giữ dừng).
- **Ví dụ phản chứng tiêu biểu (Tuyến 2, chi tiết đầy đủ `25` ca trong JSON):** `H1/H3/P1` (`2026-08-07 MN` `DEV`, `A=["13","60"] → V=["60","93"]`, mất cả BT & ST) · `H2` (`2026-11-30 MB` `HO`, `A=["93","12"] → V=["12","93"]`, mất BT) · `H4` (`2026-11-01 MN` `HO`, `A=["65","53"] → V=["17","10"]`, mất cả BT & ST) · `P2` (`2026-09-06 MN` `DEV`, `A=["73","04"] → V=["04","78"]`, ca duy nhất/444 ô, mất BT) · `P3` (`2026-08-29 MT` `DEV`, `A=["02","20"] → V=["02","26"]`, mất ST) · `ML_RIDGE_8FEAT_ASOF` (`2026-11-02 MT` `HO`, `A=["02","75"] → V=["81","54"]`, mất cả BT & ST) · `D2_DROP_SMART_ENSEMBLE` (`2026-11-15 MT` `HO`, `A=["61","71"] → V=["71","18"]`, mất cả BT & ST).
- **Tệp bằng chứng công khai (`evidence_ra_soat_4_tuyen_20261230/`, đúng `4` JSON sạch, `0` `.py`, `SECURITY_SCAN_HITS_NEW=0`):** `ket_qua_kiem_chuoi_van_hanh_va_khop_phieu_20261230.json` · `ket_qua_ra_soat_6_tang_va_phan_vi_du_20261230.json` · `ket_qua_4_nhom_qua_han_va_fbt_20261230.json` · `ket_qua_phan_bien_4_tuyen_20261230.json`.


### 34.5. Hiện vật bổ sung theo phản biện sau `§34.4` (`2026-12-30 13:50 VN` — **chưa đến giờ khóa/xổ `30/12`, `0` đóng mã**)

> **Mở đầu nói thẳng:** Tại `~13:50 VN`, **chưa đến giờ khóa/xổ của cả `3` miền ngày `30/12`** (`MN` `15:44`, `MT` `16:57`, `MB` `17:57`; xổ xong `~18:40`) nên **chưa có bảng chấm `30/12`**. Mục `34.5` này chỉ đăng hiện vật bổ sung vừa hoàn tất theo phản biện sau `§34.4` (**không** phải báo cáo «đã sẵn sàng», **`0` đóng mã — giữ đủ `26/26`**, và **`## 35`** vẫn giữ riêng cho kết quả thật sau xổ **`30/12 19:05 VN`** `task-5901`).

| Hạng mục | Bằng chứng bổ sung đã kiểm (`0` AI trả phí mới, `0` SSH, `0` sửa `web/`, `0` push kho mã) | Trạng thái / Còn thiếu |
|---|---|---|
| **Cổng ngoài `OP-GAP-01 v1.1`** | Cập nhật `ket_qua_kiem_chuoi_van_hanh_va_khop_phieu_20261230.json` (`v1.1`, **`4/4 RM-15` đạt**, `4/4` tệp khóa nguyên SHA): kiểm đủ `6` điều kiện (băm khóa tính lại khớp, cutoff/bảng rỗng, đúng `date/region/mode/run_id/spec_version`, phạm vi đài MN Thứ Ba, `SCORE` dẫn đúng băm, **`7/7 lo2`** khớp + cờ `B0==A`). Ca `E4` chứng minh: ô sửa giả bị cách ly (`QUARANTINED_OP_GAP_01`, không cộng điểm tổng), ô sai miền `MT→MB` bị cách ly, ô `SEALED_WAITING_SCORE` che sạch số dự đoán. Hiện trạng `45` ô: **`3/45` `VALID_GATED_AB` (`29/12`), `42/45` `CHUA_DEN_GIO_KHOA`, `0` cách ly/lỗi/thiếu.** | Tách `2` mục backlog sau `12/01/2027`: **`RUNNER-NEXT-01`** (đưa `OP-GAP-01` vào thẳng runner đợt sau) & **`RUNNER-LOG-01`** (sổ lỗi ghi log `pp1_events_count=0` cạnh `pp1_modified_numbers=['52']` trên `29/12 MB__seal.json` bất biến — không gọi là đã sửa runner). |
| **Siết lịch `16:50 / 17:50 / 19:05`** | Giữ `task-4496..4499`, `4690..4692`, `4825`, `task-5768` (`15:30`), `task-5769` (`15:46` chỉ MN, cấm tạo lại cụm 4). Hủy `task-5770..5772` → thay bằng **`task-5899`** (`16:50`), **`task-5900`** (`17:50`), **`task-5901`** (`19:05` `## 35`): **`16:50/17:50` chỉ kiểm phiếu đã có bằng `--skip-ssh`, CẤM gọi `auto-score`/`score-region` hay kích chấm trùng**; `19:05` bắt buộc lọc `OP-GAP-01 v1.1` trước khi xuất `## 35`. | Đổi tên trường `kill_confirmation_seen_in_transcript` (`False` chỉ nghĩa không thấy lệnh kill trong lịch sử đã rà, **không** chứng minh lịch `30/12` đã chạy). |
| **Giải nén & đối chiếu `H0018/H0020/H0021`** | Đăng `ket_qua_doi_soat_giai_nen_h0018_h0020_h0021_20261230.json` (`0` SSH): giải nén thật **`2.396/2.396`** tệp thường từ bản sao lưu `hermes_docs_archive_20261230.tar.gz` (`15.163.122` B, `sha16=edc3f95ba953d252`) vào thư mục tạm (`0` lỗi, đã dọn sạch thư mục tạm), **`6/6` SHA khớp VPS Hermes**, toàn bộ dấu kiểm nội dung `H0018` / `H0020` / `H0021` đạt (`0` luận điểm rơi khỏi `7.A`). | **Giữ mở (`QUÁ_HẠN 2026-12-29`)** chờ Owner nghiệm thu (`0` tự đóng). |
| **`QD-056 D2`** | Ghi nhận trong `7.A`: **`ĐỀ_XUẤT_DỪNG_HƯỚNG_D2_KHÔNG_ĐỦ_LỢI_ÍCH`** (`n=2.479`, tập ứng viên `+29,2%` nhưng lợi thế `+0,018 → +0,037pp`, không cần xây lại luồng đồng bộ chỉ để thử tiếp `D2`). | Quyết định đóng chính thức tách riêng chờ Owner. |
| **`F-493` Linux lab** | Ghi rõ `SHA` khớp ≠ đã chạy Linux; cấm thử trên VPS live. Máy dev có `wsl.exe` nhưng chưa cài distro/kernel (`wsl -l -v rc=1`, `wsl --status rc=50`; `docker/vboxmanage/multipass` chưa cài). Đã trình `2` phương án cách ly: **`L1`** (WSL2 Ubuntu máy dev) · **`L2`** (VM/container Linux rời ngoài `vietnix`). | **Còn quá hạn (`2026-12-19`)**, chờ chọn `L1`/`L2` để lấy biên nhận chạy thật. |
| **`F-496` / `F-545` / `9` đề xuất** | `303` chỉ chứng minh chuyển hướng đăng nhập (chưa nghiệm thu `7` trang, chưa có lượt đăng nhập thành công). `9` đề xuất `KHONG_XET_GHEP` ghi rõ là **`CHƯA_GHÉP_ĐỢT_NÀY`**, không phải bác bỏ vĩnh viễn. `S-DASH` chưa bàn giao & `GPT-OSS` chưa duyệt vẫn tách riêng. | Khi Owner tiện: `1` phiên đăng nhập `F-545` + `7` trang `F-496` (bằng chứng riêng). |

- **Hiện vật mới trong `evidence_ra_soat_4_tuyen_20261230/` (đúng `2` JSON cập nhật/mới, `0` `.py`, `SECURITY_SCAN_HITS_NEW=0`):** `ket_qua_kiem_chuoi_van_hanh_va_khop_phieu_20261230.json` (`v1.1`) · `ket_qua_doi_soat_giai_nen_h0018_h0020_h0021_20261230.json`.


---

## 35. Kiểm toán sau xổ Ngày 2 (`30/12/2026 19:05 VN`) — Kết quả thật `FINAL A vs Final Shadow` (`6/45` ô `VALID_GATED_AB`), hậu kiểm `F-BT D+1` · `F-LOCK-MN` · `F-539a D+2`, `Pilot v2.1b` & Replay `2×2` tách riêng

> **Cổng kiểm & nguyên tắc báo cáo:** Toàn bộ bảng dưới đây chỉ lấy từ ô đạt **`VALID_GATED_AB`** của cổng kiểm ngoài **`OP-GAP-01 v1.1`** (`kiem_chuoi_van_hanh_va_khop_phieu_20261230.py --date 2026-12-30`, có đối chiếu `vietnix` RO, `RC=0`, `4/4` tệp khóa khớp SHA, `4/4` ca biên `RM-15` đạt): tính lại `seal_receipt_sha256` khớp biên nhận khóa trước cutoff, `SCORE` dẫn đúng SHA, **`7/7 lo2`** khớp tuyệt đối, đúng ngày/miền/phạm vi đài, `b0_equals_a_live=true`. **`\$0,00` API trả phí mới · `0` sửa `web/` · `0` ghi `vietnix` / `VPS Hermes` · `0` gọi `auto-seal` / `auto-score` / bù sau xổ · `0` push kho mã · `0/26` đóng mã.** Nhãn *«replay sau xổ theo quy tắc đã khóa»* **CHỈ** áp cho ma trận `2×2` (Mục 35.3b), **KHÔNG** áp cho `7` nhánh `B-WAVE1` (có biên nhận niêm phong riêng trước cutoff).

### 35.1. Mở đầu — Kết quả thật `FINAL A vs Final Shadow` ngày `30/12/2026` (`OP-GAP-01 v1.1`: `3/3` ô `VALID_GATED_AB`, lũy kế `6/45` ô)

| Miền | Bundle `A` · Khóa trước cutoff (`locked_at` · phạm vi) | Niêm phong `B-WAVE1` → Chấm (`seal_sha16` · `v1.2.4`) | `A_LIVE` (`BT / ST`) | `B0 == A` · `A_FIX` | `B1_D6_CAP40` (`BT / ST`) | `B2 / B2_FIX` (`BT / ST`) | `B3_CNT_S1` (`BT / ST`) | Kết luận từng ô (`hit_trace`) |
|---|---|---|---|---|---|---|---|---|
| **MN** | `1526` · `lock=495` (`15:43:01`, `["75"]`, `BT=true`, `ST=false`) | `15:44:11` (hạn `15:45:00`) → `16:46:48` (`240eecebcd407ea8`, `7/7 lo2`, `43` đuôi) | **`["75","45"]` (`1 / 2` td)** | `true` · `false` | **`["45","75"]` (`1 / 2` td)** *(đảo `#1↔#2`, `cap40=true`, `ML_TREE=67,6%`)* | `["75","45"]` (`1 / 2` td) | `["75","45"]` (`1 / 2` td) | **`VALID_GATED_AB`** · `75` Cần Thơ G4(`23675`), `45` Cần Thơ G4(`79145`) *(ST thăm dò, không cộng vào ST chính thức)* |
| **MT** | `1528` · `lock=496` (`16:56:01`, `["76","38"]`, `BT=true`, `ST=true`) | `16:57:06` (hạn `16:58:00`) → `17:46:47` (`678e56f652291393`, `7/7 lo2`, `31` đuôi) | **`["76","38"]` (`1 / 1`)** | `true` · `false` | **`["38","76"]` (`0 / 1`)** *(đảo `#1↔#2`, **mất BT**, `cap40=true`, `ML_TREE=60,9%`)* | `["76","82"]` (`1 / 1`) | `["76","82"]` (`1 / 1`) | **`VALID_GATED_AB`** · `76` Đà Nẵng G4(`38176`); `38`, `82` trượt |
| **MB** | `1530` · `lock=497` (`17:56:01`, `["44","91"]`, `BT=true`, `ST=true`) | `17:57:06` (hạn `17:58:00`) → `18:52:21` (`2261456fd992a87e`, `7/7 lo2`, `23` đuôi) | **`["44","91"]` (`1 / 1`)** | `true` · `false` | **`["91","44"]` (`0 / 1`)** *(đảo `#1↔#2`, **mất BT**, `cap40=true`, `ML_TREE=53,0%`)* | `["44","91"]` (`1 / 1`) | `["44","31"]` (`1 / 1`) | **`VALID_GATED_AB`** · `44` Bắc Ninh G3(`93244`); `91`, `31` trượt |

**Lũy kế `OP-GAP-01 v1.1` sau Ngày 2/15 (`29–30/12/2026`, `6/45` ô `VALID_GATED_AB`):**

- **Phân loại đủ `45` ô kế hoạch (`29/12–12/01/2027`):** `VALID_GATED_AB = 6` · `SEALED_WAITING_SCORE = 0` · `QUARANTINED_OP_GAP_01 = 0` · `INVALID_NO_BACKFILL = 0` · `MISSING_SEAL_NO_BACKFILL = 0` · `CHUA_DEN_GIO_KHOA = 39` *(trùng khớp `bao_cao_doi_chieu_a_vs_b_20261229.json`: `HOP_LE_DA_CHAM = 6`, `CHUA_DEN_LICH = 39`)*.
- **Cơ sở runtime chung `3/3` ô `30/12`:** `lottery_pid=1016842` · `serving_28_manifest_sha16=2da443c2887ca9aa` · `main_py_lf_sha16=8a9a9040d0f1bce4` · `v10640_applied=false` cả `3` miền · `a_fix_triggered=false` cả `3` miền · `scoreable_model_count=10` (`output_eligible_row_count=10`).
- **So sánh lũy kế (`W–T–L` so với `FINAL A`, chỉ trên ô `VALID_GATED_AB`):**

| Nhánh | `BT` (`n=6` ô `MN/MT/MB`) | `BT` ròng vs `A` | `ST` chính thức (`n=4` ô `MT/MB` đủ khóa 2 số) | Ghi nhận cơ chế (`6` ô) |
|---|---:|---:|---:|---|
| **`FINAL A` (đối chứng)** | **`3/6` (`50,0%`)** | — | **`3/4` (`75,0%`)** (`29/12 MT 1/2`, `30/12 MT 1/2`, `30/12 MB 1/2`) | `30/12` trúng **`3/3` BT** |
| **`B0_A_TRACE` / `A_FIX`** | `0–6–0` | `0` | `0–4–0` | `GIU_NGUYEN_CAP=6` (`B0==A` `6/6`) |
| **`B1_D6_CAP40`** | **`1–3–2`** (`2/6`) | **`−1`** | `0–4–0` | `CHI_DAO_THU_TU_1_2=4`, `DOI_BT_GIU_1_SO_CU=1`, `DOI_CA_2_SO=1` (`0` thêm/`0` mất raw hit) |
| **`B2_EQ_ELIG` / `B2_FIX`** | `0–6–0` | `0` | `0–4–0` | `GIU_NGUYEN_CAP=4`, `DOI_SO_2_GIU_BT=2` |
| **`B3_CNT_S1`** | `0–6–0` | `0` | **`0–3–1`** | `DOI_SO_2_GIU_BT=3`, `CHI_DAO_THU_TU_1_2=1`, `DOI_BT_GIU_1_SO_CU=1`, `GIU_NGUYEN_CAP=1` (mất `1` ST ở `29/12 MT`) |

- **Đọc đúng kết quả Ngày 2 (`RM-04`):** Ngày 1 (`29/12`), `B1_D6_CAP40` dẫn `1–2–0` (`+1` BT nhờ đảo thứ tự ở MT). Ngày 2 (`30/12`), `cap40` kích hoạt cả `3/3` miền và đảo `#1↔#2` cả `3/3`, làm mất **`2` BT** (`MT` và `MB`), kéo lũy kế xuống **`1–3–2` (`−1` BT)**. Với `n=6`, **chưa được phép kết luận** `B1` tốt hơn hay kém hơn `FINAL A` (dấu đổi ngay sau `1` ngày) — tiếp tục giữ nguyên cấu hình đo tới `12/01/2027`, **0 đổi `FINAL A`**.
- **Xác nhận lịch tự động `30/12` (từ `transcript.jsonl`):** cả **`4/4` daemon `B-WAVE1`** (`task-4496` `15:44:00`, `task-4497` `16:57:00` & `17:57:00`, `task-4498` `16:46:41` & `17:46:41`, `task-4499` `18:52:09`) và **`3/3` daemon `Pilot v2.1b`** (`task-4690` `15:18:31`, `task-4691` `16:38:28` & `17:38:28`, `task-4692` `18:57:28`) đều nổ đúng lịch — khẳng định nhãn `CLEARED` trên giao diện chỉ là hiện tượng hiển thị UI. Bốn mốc kiểm chỉ đọc (`task-5768` `15:30:19`, `task-5769` `15:46:20`, `task-5899` `16:50:34`, `task-5900` `17:50:28`) gây **`0` lần chấm trùng**.
- **Ghi nhận trung thực `RUNNER-LOG-01` (`30/12`):** ngoài `29/12 MB__seal.json` (`pp1_events_count=0`, `pp1_modified_numbers=["52"]`), ngày `30/12` **`MB__seal.json`** cũng ghi `pp1_events_count=0` cạnh `pp1_modified_numbers=["10"]` (`MN` & `MT`: `0` / `[]`). Không ảnh hưởng cặp `lo2` hay điểm chấm; giữ nguyên phiếu bất biến và xếp chung vào backlog `RUNNER-LOG-01` + `RUNNER-NEXT-01` sau `12/01/2027`.

### 35.2. Hậu kiểm chỉ đọc `FINAL` trên `vietnix` (`2026-12-30T19:07:07+07:00`, `PID 1016842`, `active`)

| Mục | Kết quả kiểm chứng sau xổ `30/12/2026` | Phân tầng / Mốc tiếp |
|---|---|---|
| **`F-BT D+1`** *(sửa tính đúng)* | **ĐẠT trọn ngày `D+1 = 30/12`:** sáng `05:15:00` `[V2.4] Deep Focus: Thứ Tư, target=MN, đài=[Cần Thơ, Sóc Trăng, Đồng Nai]` (`0` dòng `Bến Tre` trong journal & DB); sau xổ `lottery_results` `id=16284..16286` (Đồng Nai, Cần Thơ, Sóc Trăng), `MT` `id=16287..16288` (Đà Nẵng, Khánh Hòa), `MB` `id=16289` (Bắc Ninh); `3/3` bundle `1526/1528/1530` `ACTIVE`, `bundle_version=2`, `model_count=10`, `is_fallback=0`, `bach_thu_status='WIN'`. | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` · chờ **`D+3=01/01`**, **`D+7=05/01/2027`** |
| **`F-LOCK-MN`** *(giữ `V10781 E5`)* | **ĐẠT khóa bắt buộc MN Thứ Tư `30/12`:** `id=495` (`MN_BT1_OFFICIAL_V1`), `locked_at=2026-12-30T15:43:01+07:00` (ISO `'T'`, `<= 15:45:00`), `songthu=["75"]` khớp `bundle=1526.bach_thu="75"`. `MT` `id=496` (`16:56:01`, `["76","38"]`), `MB` `id=497` (`17:56:01`, `["44","91"]`). **`02/01` & `09/01`** = **`NGHỈ_THEO_CHÍNH_SÁCH_V10781_E5`** (không lỗi, không bù, không đổi chính sách). | Theo dõi **`31/12`**, **`02/01` & `09/01`** |
| **`F-539a D+2`** | **ĐẠT `D+2 = 30/12`:** `6` dòng `lottery_results` (`MN 3 · MT 2 · MB 1`), `lottery_results_quarantine` tồn tại (`total=0`, `since_20261227=0`, `since_20261230=0`), `system_alerts` từ `29/12 17:00` = **`0`** (cảnh báo cuối cùng `id=20` ngày `2026-12-13`). *Ghi chú trung thực: chưa có ca dữ liệu sai tự nhiên kích hoạt bảng cách ly trên production.* | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` · chờ **`D+3=31/12`**, **`D+7=04/01/2027`** |
| **`F-KEY`** | **ĐẠT ngày `30/12`:** `3/3` lượt `gpt-oss-120b` (`id=39982` MN `5.511` reasoning_tokens `WIN`, `id=40003` MT `4.118` `LOSE`, `id=40024` MB `5.219` `LOSE`); `journalctl` `4.009` dòng: **`or_err=0`**, **`traceback=0`**, `openrouter_200=3`. | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` · chờ **`D+7=02/01/2027`** |
| **`F-545`** | `access.log` + `access.log.1` ngày `30/Dec/2026` (`0` địa chỉ IP): `total_lines=889`, `login_next_200=8`, `admin_303=0`, `post_login_200=0`, `post_login_401=0`. Chưa có lượt đăng nhập thành công `4` bước hoàn chỉnh. | `ĐÃ_TRIỂN_KHAI` · chờ `1` phiên đăng nhập thử của Owner *(tách riêng khỏi `F-496`)* |

### 35.3. Hai luồng độc lập — báo riêng, KHÔNG gộp vào `B-WAVE1`

#### (a) `Pilot C-PROMPT v2.1b` (`score_summary_2026-12-30.json`, chấm `18:57:36 VN`)

- **Ngày `30/12` (`3/3` cặp `claude-opus-4-6` `COMPLETE`, `AWS==AWS`):** `MN` `\$0.21509403` (`43` đuôi) · `MT` `\$0.21722471` (`31` đuôi) · `MB` `\$0.21839972` (`23` đuôi). `gpt-oss-120b` cũ tiếp tục **`PAUSED`** (do lệch provider `REGIME_1`).
- **Lũy kế `REGIME_1` (`5/84` cặp kế hoạch; `Opus 5/42`, `gpt-oss-120b 0/42 PAUSED`; `two_model_gate_72_36_unreachable_in_regime1=true`):**
  - `P_FINAL_GOC`: `BT 2/5 (40,0%)` · `has_sec=0/5` · `0/2·1/2·2/2 = 3/2/0` (`ST≥1 40,0%`) · `sec_rescue=0,0%`.
  - `P_C1_2SO_CO_DIEU_KIEN`: `BT 1/5 (20,0%)` · `has_sec=5/5` · `0/2·1/2·2/2 = 3/2/0` (`ST≥1 40,0%`) · `sec_hit/rescue=20,0% (1/5)`.
- **Tách riêng `REGIME_0` (`2` cặp `29/12 MN`):** `BT 0/2`, `ST≥1 1/2` cả hai nhánh (`Opus` & `gpt-oss` cũ cách ly khỏi Trục 2 do lệch provider).
- **Cắt/trễ & ngân sách:** `Opus` `6/6 OK` cả hai nhánh (`trunc=0`, `late=0`); `gpt-oss-120b` `P_FINAL_GOC` `1/2 OK` (`trunc=1`, `50%`) vs `P_C1` `2/2 OK` (`asymmetric_truncation_warning=true`). Chi tiêu: **`\$1.915472 / \$22.50`** (trần cứng `\$25.00`, **`opened_half_pairs=0`**, `cost_unknown_halted=false`).

#### (b) Ma trận `2×2` — *«replay sau xổ theo quy tắc đã khóa»* (`prereg v1.1` `ae9b638c…` · nhãn replay **CHỈ** áp cho `2×2`)

- **Cửa sổ tiến (`2026-12-30..2027-01-12`):** tối đa **`40/42` ô `BT`** (trừ `2` thứ Bảy `MN` `02/01` & `09/01` do `V10781 E5`) · tối đa **`28` ô `ST` chính thức** (`MT/MB`, không ảnh hưởng sàn `ST ≥ 20`).
- **Kiểm vân tay bắt buộc `30/12`:** **`3/3` miền khớp `7/7` cặp `lo2` + `top3` + cờ nhánh** với biên nhận `B-WAVE1` đã niêm phong trước cutoff (`all_7of7_match=true`), `a_identity_ok=true` cả `3/3`, `lock_bt_eligible=true` cả `3/3` (`MN/MT/MB`), `lock_st_official_eligible=true` `2/2` (`MT/MB`). `V10640 MN` chạy chế độ `EXACT` (`665` dòng `model_daily_eval < 2026-12-30`).
- **Kết quả `3/40` ô `BT` (`2/28` ô `ST` chính thức) → nhãn quyết định: `CHUA_DU_MAU`** *(giữ tách riêng `A_CAP40` khỏi `A_FPC` / `A_CAP40_FPC`)*:

| Biến thể | `MN 30/12` (`BT`) | `MT 30/12` (`BT / ST`) | `MB 30/12` (`BT / ST`) | Lũy kế `BT` (`n=3/40`) | `ST` chính thức (`n=2/28`) |
|---|---|---|---|---:|---:|
| **`A`** (nền) | `["75","45"]` (`1`) | `["76","38"]` (`1 / 1`) | `["44","91"]` (`1 / 1`) | `3/3` (`0–3–0`) | `2/2` (`0–2–0`) |
| **`A_CAP40`** *(tách riêng)* | `["45","75"]` (`1`) | `["38","76"]` (`0 / 1`) | `["91","44"]` (`0 / 1`) | `1/3` (`0–1–2`, **`−2`**) | `2/2` (`0–2–0`) |
| **`A_FPC`** *(chỉ kiểm tính đúng)* | `["75","45"]` (`1`) | `["76","38"]` (`1 / 1`) | `["44","91"]` (`1 / 1`) | `3/3` (`0–3–0`, `fpc_ev=0`) | `2/2` (`0–2–0`) |
| **`A_CAP40_FPC`** | `["45","75"]` (`1`) | `["38","76"]` (`0 / 1`) | `["91","44"]` (`0 / 1`) | `1/3` (`0–1–2`, `fpc_ev=0`) | `2/2` (`0–2–0`) |
| **`B1_ORIG`** *(đối chứng phân rã)* | `["45","75"]` (`1`) | `["38","76"]` (`0 / 1`) | `["91","44"]` (`0 / 1`) | `1/3` (`0–1–2`, **`−2`**) | `2/2` (`0–2–0`) |

- **Hồi quy `#3` dup giữ nguyên:** `2026-09-30 MB` (`A=['91','89']`, `A_CAP40=['91','89']`, `A_FPC=['91','89']`, `A_CAP40_FPC=['89','91']`) **`4/4 RM-15 PASS`**; ghi nhận `2026-09-06 MT` là ca còn lại trong `2/16` ca đổi hạng của `FPC` trên `A_LIVE` (cùng `2026-07-22 MB`).

### 35.4. Bảng `5` cột — `4` nhóm quá hạn *(giữ nguyên hạn gốc)*, mục tách riêng & kiểm soát `26/26` mã (`0` đã đóng)

| Hạng mục | Nguyên nhân | Đã sửa và kiểm | Còn thiếu | Ai | Mốc |
|---|---|---|---|---|---|
| **Quá hạn 1 — `F-493` Linux lab** *(hạn gốc **`2026-12-19`**)* | Máy dev Windows chưa có WSL distro/kernel hoặc Docker để chạy thật `FU-493-CORE` trên Linux cách ly (`SHA` khớp ≠ đã chạy Linux; cấm thử VPS live). | Đã trình `2` phương án cách ly **`L1`** (WSL2 Ubuntu máy dev) · **`L2`** (VM/container Linux rời ngoài `vietnix`); `wsl -l -v rc=1`, `wsl --status rc=50`. | Biên nhận chạy thật `FU-493-CORE` trong Linux cách ly. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-19`** |
| **Quá hạn 2 — `F-496` `7` trang thật** *(hạn gốc **`2026-12-24 / 2026-12-28`**)* | Phiếu cũ trễ; chưa có xác nhận mở mắt `7` trang thật của Owner (`HTTP 303` chỉ chứng minh chuyển hướng, chưa nghiệm thu trang). | Đã xuất `PHIEU_KY_VONG_FU496_20261230.md` (`28–29/12` & `30/11–29/12`, ghi rõ `81` `MN 1520` là đài Bến Tre); kiểm tĩnh `settings.html:2740` giữ nguyên. | Xác nhận mở đối chiếu `7` trang thật của Owner *(ghi riêng khỏi `F-545`)*. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-24 / 2026-12-28`** |
| **Quá hạn 3 — `QD-056 D2`** *(hạn gốc **`2026-12-29`**)* | Manifest dev cũ do script đồng bộ chép `1,13 GB` tạm trên `vietnix`; phép đo trực tiếp RO `n=2.479` (`age=0,0h < 6h`) cho `D1 k=70,5 → D1+D2 k=91,1 (+29,2%)`, lợi thế `+0,018 → +0,037pp` (`CI95 ±0,225pp`), `Đ4` `75/3.991 (1,9%)` ⇒ **`KHÔNG_KHẢ_THI`**. | Ghi rõ **`ĐỀ_XUẤT_DỪNG_HƯỚNG_D2_KHÔNG_ĐỦ_LỢI_ÍCH`** (không cần xây lại luồng đồng bộ chỉ để thử tiếp `D2`). | Quyết định đóng chính thức riêng của Owner *(chưa tự đóng)*. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-29`** |
| **Quá hạn 4 — `H0018/H0020/H0021`** *(hạn gốc **`2026-12-29`**)* | Chưa nghiệm thu đóng sau sao lưu & đối chiếu toàn văn tài liệu `docs/hermes` trước hạn VPS Hermes `15/01/2027`. | Đã sao lưu RO `hermes_docs_archive_20261230.tar.gz` (`15.163.122` B, `sha16=edc3f95ba953d252`), giải nén thật **`2.396/2.396`** tệp (`0` lỗi, đã dọn tạm), **`6/6` SHA khớp VPS Hermes**, `0` luận điểm rơi khỏi `7.A`. | Quyết định nghiệm thu / đóng riêng của Owner *(đi cùng `QD-104`)*. | **Owner + Agent Code** | **Giữ hạn gốc `2026-12-29`** |
| **Tách riêng — `S-DASH` & `GPT-OSS` Canary** | `S-DASH`: `day_goi_s_dash_sau_xo.py` còn trỏ `v2.2` (`live_15d`, `task-4136` `NO-GO`). `GPT-OSS`: cấu hình `REGIME_1` cũ lệch provider & cắt nhánh. | Giữ `S-DASH` tách khỏi `B-WAVE1` (`0` chạm live); `G14` Canary `1` cặp `Google/16K` (`14/14` dry-run `\$0,00`, `approved=false`) giữ dừng. | `S-DASH`: dry-run đọc đúng `B-WAVE1` khớp phiếu chấm + lịch cài riêng. `GPT-OSS`: Owner duyệt riêng `1` cặp trả phí xác nhận. | **Agent Code + Owner** | Chưa đặt lịch mới |
| **Kế hoạch kế tiếp — `F-ML` (`task-4825`) & `B-WAVE1` / `Pilot`** | Kiểm cổng `A2/B` cho `Retrain 03/01/2027` trước hạn `31/12 20:00 VN`; giữ nguyên đo `15` ngày `B-WAVE1` & `Pilot v2.1b`. | Đã giữ nguyên `task-4825` (`31/12 19:20 VN`), `4/4` daemon `B-WAVE1`, `3/3` daemon `Pilot v2.1b`; giữ nguyên đủ **`26/26` mã (`0` đã đóng)** trong Mục `7.A`. | Chạy `task-4825` `31/12 19:20` (chỉ hoãn `B` nếu `A2` thiếu); giữ đo `B-WAVE1` tới `12/01/2027` (đọc `13–14/01/2027`). | **Agent Code** | **`31/12 19:20`** · **`12–14/01/2027`** |

- **Hiện vật bằng chứng công khai (`evidence_ngay2_20261230/`, `0` `.py`, `0` đường dẫn gốc máy chủ, `0` IPv4, `0` bí mật):** `B-WAVE1__2026-12-30__{MN,MT,MB}__{seal,score_v1}.json` (`6` phiếu) · `ket_qua_kiem_chuoi_van_hanh_va_khop_phieu_20261230.json` · `bao_cao_doi_chieu_a_vs_b_20261229.json` · `goi_doi_chieu_ngay2_20261230.json` · `score_summary_2026-12-30.json`.
---

## 36. Phụ lục cập nhật `30/12 ~23:25 VN` — Mổ xẻ gốc→ngọn `6/6` ô live (`29–30/12`), giải xong `4/4` ca lệch điểm (`B1`/`B3`), căn nguyên `RUNNER-LOG-01`, sửa `Pilot v1.4` & biên nhận `FU-493-CORE` Linux lab cách ly (`PROVEN_ON_POSIX`)

> **Phạm vi & ranh giới cứng:** `$0,00` API trả phí mới · `0` sửa `web/` · `0` ghi/deploy/restart `vietnix` · `0` sửa `4` tệp khóa (`chay_ung_vien_b_song_song.py` LF `3fc5ff5c…`, `ma_tran_2x2_cap40_fpc_20261229.py` LF `1dbfa450…`, `dang_ky_truoc_ma_tran_2x2_20261229.json` LF `ae9b638c…`, `ket_qua_ma_tran_2x2_cap40_fpc_20261229.json` `a33a3ddf…`) · `0` chạm `live_b/2026-12-{29,30}/*` · `0` chạm `SHADOW_V2` trên VM cách ly (`/var/lib/shadow-v2`: `84` tệp, SHA `349d608f…`) · `0` push kho mã. **Phản biện độc lập (`7a214cbf`) Pass 1 tái lập độc lập từ dữ liệu thô trước khi đọc kết luận nhóm (`ĐÃ_TÁI_LẬP`, `36/36` phép so: `21 SAME_PAIR + 11 PAIR_DIV_ZERO_PT + 4 POINT_DIV`, `0` lệch ẩn); Pass 2 `PASS_WITH_NOTES` (`contradictions=[]`).**

### 36.1. Giải mã dứt điểm `4/4` ca lệch điểm (`B1_D6_CAP40` & `B3_CNT_S1`) — kèm `LOO` & sửa `RM-13`

| # | Ô × Nhánh | Đổi cặp & điểm | Nguyên nhân gốc chính xác (đã kiểm độc lập `ĐÃ_TÁI_LẬP`) | Kiểm phản thực `LOO` (bỏ `1` phiếu / `1` model) |
|---|---|---|---|---|
| **1** | **`29/12 MT` × `B1_D6_CAP40`** | `24–18 → 18–24` · **`BT 0→1 (+1)`**, `ST 1→1` (`18`: *Quảng Nam G1 `41618`*) | `ML_TREE_META = 0,5016 / 0,9130` (**`54,94%`**), `sc_tree=0,728070`, `sc_rem=1,331551`. **`24`:** `0,2290 → 0,166728` (`−0,062272`) · **`18`:** `0,1440 → 0,191743` (`+0,047743`) · **chênh `+0,025015`**. `cap40` là yếu tố duy nhất (`PP-1=0`, `FPC=0`, `V10640 MN=False`). | Bỏ **`xgboost top1` `#90` (`0,0677`)** khôi phục `24` (`+0,000925`). `0` lượt bỏ trọn `1` model khôi phục `24`. |
| **2** | **`29/12 MT` × `B3_CNT_S1`** | `24–18 → 24–82` · **`ST` chính thức `1→0 (−1)`**, `BT 0→0` | **`KHONG_CO_TRONG_DAU_RA_ML`.** `0/4` ML gốc sinh `'18'` ở bất kỳ vị trí nào trong **`25` slot xếp hạng** (`5+10+5+5`), `0/3` ML dẫn xuất & `0/1` `combo-super` có `'18'`; ngược lại **`3/3` AI** (`ai_chain` `16:40:57 VN`) xếp `'18'` hạng **`#1`**. **Sửa `RM-13`:** đường chạy `auto_daily` thật là `scheduler.py:_run_combo_no_token_inner` (`L3753–4080`, **không** phải route manual `main.py:8599` mà Pass 1 dẫn nhầm ban đầu); trong bước `DIVERSITY` (`L3953–3965`), `'54'` (`1,60`, cũng trượt) bị thay bằng `'82'` (`1,50`, từ `lstm`). | Cả hai hàm đều xác nhận `0/4` ML gốc có `'18'`; chỉ ứng viên ML `lstm rank2` `'99'` là trúng trong top-6 nội bộ `combo-no-token`. |
| **3** | **`30/12 MT` × `B1_D6_CAP40`** | `76–38 → 38–76` · **`BT 1→0 (−1)`**, `ST 1→1` (`76`: *Đà Nẵng G4 `38176`*) | `ML_TREE_META = 0,4781 / 0,7848` (**`60,92%`**), `sc_tree=0,656599`, `sc_rem=1,535311`. **`76`:** `0,2333 → 0,153185` (`−0,080115`) · **`38`:** `0,1270 → 0,194985` (`+0,067985`) · **chênh `+0,041800`**. `cap40` là yếu tố duy nhất. | **`0` phiếu đơn và `0` model trọn vẹn** khôi phục `'76'` về `#1` dưới `cap40` (bỏ `gemini` `'38'` làm `76>38` nhưng lại đẩy `'82'` lên `#1` — trượt). |
| **4** | **`30/12 MB` × `B1_D6_CAP40`** | `44–91 → 91–44` · **`BT 1→0 (−1)`**, `ST 1→1` (`44`: *Bắc Ninh G3 `93244`*) | `ML_TREE_META = 0,4476 / 0,8453` (**`52,95%`**), `sc_tree=0,755407`, `sc_rem=1,275283`. **`44`:** `0,2436 → 0,190152` (`−0,053448`) · **`91`:** `0,1734 → 0,217183` (`+0,043783`) · **chênh `+0,027031`**. `cap40` là yếu tố duy nhất. | Khôi phục `'44'`: bỏ `xgboost top2` `#10` (`0,0791`), hoặc bỏ vé `'91'` của `lstm`/`gpt-oss`/`gemini`, hoặc bỏ trọn model `lstm`. |

- **Lưu ý không khái quát hóa sai:** Trên đúng `6` ô `29–30/12`, `B1_D6_CAP40` trùng khít `A + cap40` (`6/6`), nhưng trong `800` ô lịch sử có **`80/800` ô** `B1 != A` ngay cả khi `cap40` không kích hoạt (`PP1_EVENT: 21`, `GHI_DE_TIEN_V10917_BT: 39`, `SO2: 16`, `V10640_MN: 4`). **Mẫu số khóa chính thức giữ nguyên:** `BT` `n=6`, `ST` chính thức `n=4` (`MT/MB`; khóa `MN` `492`/`495` chỉ phủ `BT`).

### 36.2. Căn nguyên `RUNNER-LOG-01` (quét toàn bộ `804` gói lịch sử / `7.928` số)

- **Chỗ sinh cảnh báo giả:** `chay_ung_vien_b_song_song.py:423` kiểm `abs(s_stored - s_comp) > 1e-4`, trong khi `main.py:10224-10225` lưu `round(score, 4)` cho từng component nhưng cộng tổng bằng `float64` chưa làm tròn (`main.py:10209`).
- **Hiện tượng nhị phân IEEE-754 (`1–2` ULP):** `29/12 MB #52` (`0,1089` vs `0,109`) và `30/12 MB #10` (`0,094` vs `0,0941`) đều có `abs = 0.00010000000000000286 > 1e-4` dù `voter_count = 2 < 3` và `events=[]`.
- **Đối soát toàn lịch sử (`2026-04-06..2026-12-29`, `804` gói, `7.928` ứng viên):**
  - Tổng gắn cờ `> 1e-4`: **`540` gói / `871` số** (`689` số đúng `Dec 0.0001` nhưng `float64 > 1e-4`).
  - Dương tính giả thuần `1`-ULP (`events=[]`, `1e-4 < abs <= 0.00011`): **`378` gói / `553` số**.
  - `events=[]` vượt `0.00011`: **`14` gói / `14` số** (`4` trước `PP-1` `< 26/04`, `10` sau `PP-1` do cộng dồn làm tròn nhiều voters).
  - Sự kiện `PP-1` thật: **`156` gói / `189` số** (`148/172` có cờ `> 1e-4`; `8/17` không cờ do `MT factor=1,0`), kèm **`127`** số phụ `1`-ULP và **`5`** số phụ `> 0.00011` tình cờ nằm cùng gói `PP-1`.
  - **Cân đối chính xác:** gói `378 + 14 + (156 − 8) = 540` · số `553 + 14 + 172 + 127 + 5 = 871`.
- **Ảnh hưởng lên `lo2` và điểm `29–30/12`:** **`0.0`**. *(Ghi nhận vào backlog sửa ngưỡng `RUNNER-LOG-01` sau `12/01/2027`; không sửa runner `v1.2.4` đang khóa.)*

### 36.3. Phân tích gốc→ngọn `6/6` `FINAL A`, nền `RM-18` & bảng chủ `66` dòng (`11 model × 6 ô`)

| Ngày · Miền | `FINAL A` (`BT` / `ST`) | Phân loại gốc | `U_10` / `W` (trúng trong `U_10`) | Nền siêu bội `RM-18` (`BT` / `any in U_10`) | Cắt `ranked[:10]` (`main.py:10693`) |
|---|---|---|---|---|---|
| **`29/12 MN`** | `81–10` (`0` / `0`) | `TRUNG_TAI_DAI_DA_LOAI_FBT` (`81` `#1`, `13` `#4` chỉ về *Bến Tre*) | `10` / `26` (`3`) | `26,0%` / `95,85%` | `[]` |
| **`29/12 MT`** | `24–18` (`0` / `1`) | `CO_SO_TRUNG_NHUNG_XEP_SAU_TOP1` (`18` `#2`, `−0,0850` vs `24`) | `11` / `28` (`3`) | `28,0%` / `97,87%` | `['53']` |
| **`29/12 MB`** | `83–10` (`0` / `0`) | `CO_SO_TRUNG_NHUNG_XEP_SAU_TOP1` (`76` `#8`, `gemini`) | `8` / `24` (`1`) | `24,0%` / `89,87%` | `[]` |
| **`30/12 MN`** | `75–45` (`1` / `2`) | `CHON_DUNG_TOP1_VA_TRUNG` | `10` / `43` (`6`) | `43,0%` / `99,75%` | `[]` |
| **`30/12 MT`** | `76–38` (`1` / `1`) | `CHON_DUNG_TOP1_VA_TRUNG` | `11` / `31` (`4`) | `31,0%` / `98,71%` | `['37']` *(có về)* |
| **`30/12 MB`** | `44–91` (`1` / `1`) | `CHON_DUNG_TOP1_VA_TRUNG` | `11` / `23` (`3`) | `23,0%` / `95,28%` | `['74']` |

- **Tổng `RM-18` `6` ô:** kỳ vọng ngẫu nhiên `BT = 1,75/6` (thực tế **`3/6`**) · kỳ vọng `>= 1` số trúng trong `U_10 = 5,7733/6` (thực tế **`6/6`**). *Lưu ý cỡ mẫu `n=6` quá nhỏ — chưa được phép kết luận (`RM-04`).*
- **Tổng hợp `66` dòng (`bang_66_dong_model_mien_ngay_6_o_20261230.json`, `unique=66`, `sec_clean=True`):**
  - **`BASE_ML` (`24` dòng — `xgboost`, `random-forest`, `meta-learning`, `lstm`):** `BT 9/24 (37,5%)`, `ST≥1 12/24 (50,0%)`.
  - **`DERIVED_ML` (`18` dòng — `smart-ml`, `smart-ensemble`, `combo-no-token`):** `BT 8/18 (44,4%)`, `ST≥1 9/18 (50,0%)`.
  - **`DERIVED_HYBRID` (`6` dòng — `combo-super`):** `BT 3/6 (50,0%)`, `ST≥1 4/6 (66,7%)` *(danh sách `3` model con của từng kỳ: `CHUA_TRUY_DUOC_DO_KHONG_LUU`)*.
  - **`ACTIVE_AI` (`18` dòng — đúng `3` model `QD-087`):** `BT 9/18 (50,0%)` (`gemini-2.5-flash` `4/6`, `gpt-oss-120b` `3/6`, `claude-opus-4-6` `2/6`), `ST≥1 9/18 (50,0%)`, **`0/18` lượt bỏ phiếu trúng `BT` của `FINAL A`**, `18/18` khớp `DB↔trace`, `0` fallback/late, `0` lượt live/trace của `claude-sonnet-4-6`, `glm-5.1`, `gpt-5-mini`. `29/12 MN` cả `3/3` AI loại đúng *Bến Tre*; `30/12 MN` giữ đủ `3` đài T4; `MT lane_weight=0,95` xác minh `6/6` dòng.
- **Trường chưa được lưu trên production (ghi trung thực `CHUA_TRUY_DUOC_DO_KHONG_LUU`):** `openrouter_provider`, `google_model_version`, `full_prompt` nguyên văn trong `prediction_trace.jsonl` (`0` dòng trong `10.483` dòng journal từ `29/12`), và `combo-super` danh sách `3` model con.

### 36.4. Kế thừa `16` quy tắc (`FINAL gốc · Nguồn Phúc · Hermes`)

- Đã lập bảng đầy đủ `16` quy tắc (`ket_qua_tuyen4_final_phuc_hermes_20261230.json`): **`0` quy tắc chọn số của Nguồn Phúc hoặc Hermes gây ra `2` ca mất `BT` ngày `30/12` của `B1`** — **`100%`** do cơ chế nội bộ `cap40` của nhánh `B1_D6_CAP40`.
- Phản thực bỏ `mt_ai_chain_downweight=0,95` (`×1/0,95`): **`29/12 MT`** (`18`: `0,1440 → 0,1516 < 0,2290`) và **`30/12 MT`** (`38`: `0,1270 → 0,1337 < 0,2333`) đều **`changed_top2=False`**.

### 36.5. Sửa `2` lỗi báo cáo `Pilot C-PROMPT v2.1b` (schema **`1.4`**, `$0,00` API mới)

- **`dual_plan_denominators`:** ghi rõ song song **`5/84`** (kế hoạch gốc `2` model × `42` ô), **`5/82`** (`REGIME_1` sau tách `2` cặp `REGIME_0` `29/12 MN`), **`5/41`** (`Opus REGIME_1`), **`6/42`** (`Opus` cả wave), **`0/41 (PAUSED)`** (`gpt-oss-120b`).
- **Mẫu số `0/0` → `null` / `N/A`:** `P_FINAL_GOC` (`has_secondary_count=0`) trả `secondary_hit_when_present=null`, `secondary_rescue_when_present=null`, `secondary_when_present_label="N/A (0 cặp có số phụ)"` (đã cập nhật `score_summary_2026-12-30.json` schema **`1.4`**; `preflight-dry-run` **`14/14` PASS**, ngân sách giữ nguyên **`$1.915472 / $22.50`**).

### 36.6. Biên nhận `FU-493-CORE` trên Linux lab cách ly (`srv2277540` — **`PROVEN_ON_POSIX`**)

- **Tầng verdict bắt buộc:** **`LINUX_LAB_PROVEN_ISOLATED_VM — CHƯA_CÀI_WEBAPP`** *(không nâng lên `DEPLOYED` hay `ĐÃ_ĐÓNG`; `vietnix_ssh_calls=0`, `local_web_edits=0`, `paid_api_calls=0`)*.
- **Môi trường & toàn vẹn:** `Linux 6.8.0-155-generic x86_64`, `Python 3.10.22`, **`fcntl.flock`**, `manifest_verified_before_run="16/16"`, `diff_sha256=acdd534b…`, `base_commit=99c6e9ad…`.
- **Kết quả (`runner_total_wall_seconds=364,86s`, `step_a rc=0`, `step_b rc=0`, `all_pass=True`):**
  - **`P1` (`27/27` artifact SHA khớp):** **`21/21` cặp trùng khít**.
  - **`T1..T13` (`2/2` vòng):** **`ALL_PASS`**; `T8` **`fcntl.flock`**, `T11` POSIX lease, `T13a` `fsync(dir_fd)` (`linux_fcntl_lock_proven=True`, `linux_lease_proven=True`, `linux_fsync_dir_proven=True`).
  - **`T12` chi phí kiểm preflight:** `serving_default_sha256` trung vị **`42,13 ms`** (`0,0144%` ngân sách `5` phút PM, nhanh gấp **`70,4×`** so với `deep_dry_load` `2.967,42 ms`).
  - **Dọn dẹp & cách ly:** `repo_db_untouched=True`, `cleanup_verified=True`, **`shadow_v2_untouched=True`** (`84` tệp, SHA `349d608f…` khớp trước = sau).
  - **Phát hiện nhỏ trong test harness POSIX:** `ung_vien_builder.py:1526` và `chay_kiem_chung_ung_vien_fu493_core.py:1626` gọi `Path(...).resolve()` làm đứt symlink venv Linux (`pyvenv.cfg`); wrapper đã giữ symlink trong bộ nhớ mà không sửa tệp gói. **`0` dòng tương tự trong `16` tệp production của `fu493_core_candidate.diff`.**

### 36.7. Bảng `5` cột — tồn đọng sau `§36` (`26/26` mã, `0` đã đóng, giữ nguyên hạn gốc)

| Hạng mục | Nguyên nhân | Đã sửa và kiểm | Còn thiếu | Ai | Mốc |
|---|---|---|---|---|---|
| **`F-493` (`FU-493-CORE` Linux lab)** *(hạn gốc **`2026-12-19`**)* | Đã chạy thật trên VM Linux cách ly ngoài `vietnix`; chưa cài lên WebApp chính | **`PROVEN_ON_POSIX` (`16/16`, `P1 21/21`, `T1..T13 2/2`, `T12 42,13ms`, `cleanup=True`)**; harness `.resolve()` tách riêng (`0` trong diff prod) | Chờ Owner duyệt phiếu cài riêng + tách `W-a`, `Q6(b)` (**`CHƯA_CÀI_WEBAPP`**) | Owner + Agent Code | **`QUÁ_HẠN 2026-12-19`** |
| **`F-496` `7` trang thật** *(hạn gốc **`2026-12-24 / 2026-12-28`**)* | Chưa có xác nhận mở mắt `7` trang thật của Owner | Đã xuất `PHIEU_KY_VONG_FU496_20261230.md`; kiểm ẩn danh `HTTP 303` | Mở đối chiếu `7` trang thật & duyệt ảnh `804 px` | Owner + Agent Code | **`QUÁ_HẠN 24/12 & 28/12`** |
| **`QD-056 D2`** *(hạn gốc **`2026-12-29`**)* | Chờ quyết định đóng chính thức sau đề xuất dừng `D2` | Đo trực tiếp RO `n=2.479` (`+0,018 → +0,037pp`, tập `+29,2%`) | Owner chốt dừng chính thức | Owner | **`QUÁ_HẠN 2026-12-29`** |
| **`H0018/H0020/H0021`** *(hạn gốc **`2026-12-29`**)* | Chờ Owner nghiệm thu sau sao lưu & giải nén `2.396/2.396` tệp | Đã đối soát `6/6` SHA khớp VPS Hermes, `0` luận điểm rơi | Owner nghiệm thu đóng | Owner | **`QUÁ_HẠN 2026-12-29`** |
| **`F-TOTAL` / `RUNNER-LOG-01` & `F-PROMPT` (`v1.4`)** | Giải xong `4/4` ca lệch `B1`/`B3`, chứng minh `378/804` cờ giả `1`-ULP & sửa `2` lỗi báo cáo Pilot | `bang_66_dong` (`66/66`), `Pilot v1.4` (`14/14` dry-run, `5/84`, `5/82`, `5/41`, `N/A`) | Giữ đo `B-WAVE1` tới `12/01/2027`; sửa `RUNNER-LOG-01` sau `12/01`; `G14` Canary `gpt-oss` chờ duyệt | Agent Code + Owner | **`31/12` → `12–14/01/2027`** |

- **Hiện vật bằng chứng công khai (`evidence_mo_xe_6_o_20261230/`, `0` `.py`, `0` đường dẫn gốc máy chủ, `0` IPv4, `0` email, `0` bí mật):** `bang_66_dong_model_mien_ngay_6_o_20261230.json`, `ket_qua_tuyen1_total_20261230.json`, `ket_qua_tuyen2_ml_20261230.json`, `ket_qua_tuyen3_ai_prompt_20261230.json`, `ket_qua_tuyen4_final_phuc_hermes_20261230.json`, `ket_qua_phan_bien_doc_lap_4_o_lech_20261230.json`, `ket_qua_lab_linux_fu493_core_20261230.json`; cập nhật `evidence_ngay2_20261230/score_summary_2026-12-30.json` (schema **`1.4`**).

TanPhatAI cần làm: kiểm độc lập `4/4` ca lệch (`bang_66_dong` & `ket_qua_phan_bien_doc_lap`), đối chiếu `378/804` dương tính giả `1`-ULP (`RUNNER-LOG-01`), rà `FU-493-CORE` Linux lab (`PROVEN_ON_POSIX`, `CHƯA_CÀI_WEBAPP`, ghi nhận `.resolve()` chỉ ở test harness), xác nhận `Pilot v1.4` (`5/84` · `5/82` · `N/A`), và giữ nguyên **`26/26` mã (`0` đóng)** cho tới đủ mốc `D0/D+1/D+3/D+7`.
---

## 37. Phụ lục cập nhật `30/12 23:55 VN` — Đính chính `PRJ-RETRACTION-001` cho nhãn `MN cutoff_vn` & trỏ sang `V11401`

- **Chỗ gốc:** `evidence_mo_xe_6_o_20261230/bang_66_dong_model_mien_ngay_6_o_20261230.json` (bản `schema 1.0`, đăng tại commit `17ed488`, `30/12/2026`).
- **Nguyên văn câu/nhãn sai:** các bản ghi `MN` trong `lane_and_cutoff` ghi `"cutoff_vn": "2026-12-29T16:15:00+07:00"` (và `2026-12-30T16:15:00+07:00`) — tức dùng **giờ xổ `16:15`** làm giờ khóa.
- **Điều đúng kèm phép đo tái lập:** giờ khóa chuẩn `MN` là **`15:45:00+07:00`**, tách biệt giờ xổ **`16:15:00+07:00`**. Đã cập nhật `bang_66_dong_model_mien_ngay_6_o_20261230.json` lên **`schema 1.1`** (`66/66` dòng đủ `timing_audit`: `created_at_vn`, `cutoff_vn`, `draw_vn`, `margin_before_cutoff_seconds`, `created_before_cutoff`, `created_before_draw`). Kiểm `RM-15`: giả lập `MN 15:50:00` bị chặn đúng (`created_before_cutoff=False`, `-300,0s`); toàn bộ `66/66` bản ghi thật `29–30/12` đều `created_before_cutoff=True` (bản ghi `MN` đều tạo lúc `05:00–05:15`).
- **Quyết định bị ảnh hưởng:** **không** quyết định nào đổi trạng thái hợp lệ/muộn trên `29–30/12`, nhưng sửa dứt điểm trước khi dùng bảng cho các ngày sau.
- **Báo cáo đầy đủ lượt mổ GỐC sinh số vs NGỌN `TOTAL`, bản sao `RUNNER-LOG-01 v2`, phiếu riêng `F-PROMPT-C`, `428` ô tách `GỐC/NGỌN` & nêu rõ `FU-551`:** xem [REPORT_V11401.md](../V11401_MO_XE_GOC_SINH_SO_VA_TACH_GOC_NGON_20261231/REPORT_V11401.md).

---

## 38. Phụ lục cập nhật `31/12 00:48 VN` — Trỏ sang `V11402` (`# CHỈ THỊ TỔNG LỰC` 6 tuyến GỐC→NGỌN)

- **Báo cáo đầy đủ `V11402` (mở đầu bằng bảng thật `FINAL A vs Shadow` `6/45` ô, `9` mục `A55.3`, `4` dấu `§62`, `26/26` mã `Mục 7.A` `0` đóng + `FU-551` tường minh):** xem [REPORT_V11402.md](../V11402_CHI_THI_TONG_LUC_6_TUYEN_GOC_NGON_20261231/REPORT_V11402.md) (`evidence/` `5` JSON sạch, `0` `.py`, phản biện độc lập 2 lượt `PASS_WITH_NOTES`, `contradictions=[]`).
- **Tóm tắt 4 điểm chính:** (1) `F-BT` là sai lệch định nghĩa nhãn mục tiêu (`211/740` CSV, `791/2.928` NPZ) + `train-serve skew` sau `28/12 22:49`; (2) `1A` (`TOP_N_LUC_HOC=30` vs `40..100`, `optuna=False`) & `1B` (`xgb TRUE_RAW -10,00pp` / bỏ *Bến Tre* T3 `-3,33pp`) chưa có căn cứ đổi production; (3) `F-PROMPT-C v1.1` khớp trực tiếp `main.py` sống `vietnix` (`8a9a9040… → 169abe23…`, `rc=0`, `0` xung đột, `NOT_DEPLOYED`); (4) Cổng Retrain `03/01` `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (chờ `task-4825` `31/12 19:20 VN`), `lottery-scope15` `30/12 22:35` `30/30`.

---

## 39. Phụ lục cập nhật `31/12 01:20 VN` — Trỏ sang `V11403` (Đội song song A–F & đồng bộ chỉ mục công khai)

- **Báo cáo đầy đủ `V11403` (mở đầu bằng bảng thật `FINAL A vs Shadow` `6/45` ô, đủ `9` phần `A55.3`, `4` dấu `§62`, `26/26` mã `Mục 7.A` `0` đóng + `FU-551` tường minh):** xem [REPORT_V11403.md](../V11403_DOI_SONG_SONG_SUA_GOC_FBT_CHUAN_HOA_DOI_CHUNG_20261231/REPORT_V11403.md) (`evidence/` `6` JSON sạch, `0` `.py`, phản biện độc lập 2 lượt `PASS_WITH_NOTES`, `contradictions=[]`).
- **Tóm tắt 4 điểm chính:** (1) `patch_f_bt_bo_sung_dong_bo_ml_mn_20261231.diff` (`f0f2529c…`, RAM `211/740 → 0/537`, `791/2.928 → 0/2.137`, parity `7/7` `0.0`, `NOT_DEPLOYED`); (2) cổng Retrain `03/01` RO `01:07:41 VN` `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (`paused=false`, chưa có TTL tự hết hạn → gỡ đêm `09/01`); (3) vá `1` dòng POSIX sidecar (`326e8113…`) đạt `0o700/0o600` thật trên `srv2277540` (`shadow_v2_untouched=True`, `5/5` hooks `0.0`); (4) `100/100` `B0≠A_LIVE`, `58 vs 61`, `F-PROMPT-C v1.2` `3/3` thứ tự vá, `S-DASH v1.3` `17/17` & `DRY_RUN_PASS`, và chạy `_v11083_sinh_dieu_huong.py` sửa `LATEST_REPORT.json` / `NEXT_ACTION.md`.

---

## 40. Phụ lục cập nhật `31/12 10:40 VN` — Trỏ sang `V11404` (Kiểm sáng `31/12`, đối soát `13/13` tác vụ, giám sát ngoại lệ `RM-15 4/4` & `F-BT→MT` / `S-DASH v1.3`)

- **Báo cáo đầy đủ `V11404`:** xem [REPORT_V11404.md](../V11404_KIEM_KE_13_TAC_VU_VA_GIAM_SAT_NGOAI_LE_20261231/REPORT_V11404.md) (`evidence/` `6` JSON sạch, `0` `.py`, phản biện mù độc lập `2` lượt `PASS_WITH_NOTES`, `hard_data_contradictions=[]`).
- **Tóm tắt `4` điểm chính:** (1) sáng `31/12` `vietnix` sạch (`0` `Traceback`/`401`/`403`, `quarantine=0`, `alerts=0`, cờ hoãn retrain `false`, `2/3` AI `MN` `pick_count==1`); (2) đối soát đầu-cuối `13/13` tác vụ (`7/7` daemon `RUNNING`, `5` mốc `30/12` `RUNNING` thiếu `MaxIterations`, duy nhất **`task-4825` `19:20 VN` đang `CLEARED`**); (3) bộ giám sát ngoại lệ bản sao đạt `4/4 RM-15` (`CA_1=2`, `CA_2=3`, `CA_3=4`, `CA_4=0`) + `0` lần ngủ/tắt Windows `25–31/12`; (4) `F-BT→MT` (`meta max_prob_Δ=0,263`, xung đột `ML-T1` `2` chiều) & diff phụ `S-DASH v1.3` (`21/21 ALL_TESTS_PASS`, `NOT_DEPLOYED`).

---

## 41. Phụ lục cập nhật `31/12 20:50 VN` — Trỏ sang `V11405` (Kết quả `WIN/LOSE` Ngày 3 `31/12`, `9/45` ô `VALID_GATED_AB`)

- **Báo cáo đầy đủ `V11405`:** xem [REPORT_V11405.md](../V11405_KET_QUA_NGAY3_3112_FINAL_VS_SHADOW_9_45_20261231/REPORT_V11405.md) (`evidence/` `2` JSON sạch, `0` `.py`).
- **Tóm tắt:** `31/12` `A_LIVE` `BT 2/3`, `ST≥1 2/2` (`MN 0/2`, `MT 45–07 BT WIN 1/2`, `MB 80–82 BT WIN 1/2`); **`B1` `MB 80–44` trúng cả cặp `2/2` (`ST≥1` cùng `1`)**. Lũy kế `9/45`: `A` `BT 5/9, ST≥1 5/6`; `B1` `BT 4/9, ST≥1 5/6 (+1 raw)`; `B3` `BT 5/9, ST≥1 4/6`. `Pilot v2.1b` `31/12` `GOC BT 3/3` vs `C1 BT 2/3, ST≥1 3/3` (lũy kế `8/82`). `F-539a D+3`, `F-KEY 3/3`, `F-LOCK-MN` ĐẠT; `task-4825` đã chạy `19:20:52 VN` (`paused=false`, chờ Owner duyệt `B`).

---

## 42. Phụ lục cập nhật `31/12 21:10 VN` — Trỏ sang `V11406` (Điều tra tổng lực sau xổ `31/12`, Bậc thang `5` nhánh & Thử cảnh báo ngoài Windows)

- **Báo cáo đầy đủ `V11406`:** xem [REPORT_V11406.md](../V11406_DIEU_TRA_SAU_XO_3112_VA_UNG_VIEN_FINAL_MOI_20261231/REPORT_V11406.md) (`evidence/` `6` JSON sạch, `0` `.py`, phản biện 2 lượt `PASS_WITH_NOTES`).
- **Tóm tắt:** `MN 31/12` (`28` `Top-30` / `7` không sinh / `4` tầng sau rơi), `SCORE_ALL_100` âm OOS (`−6,67pp`), `2×2×2 MB` (`100% CAP40`), `8/8` Opus (`4/4` đổi `#1` từ shortlist, diff `denominator_note` `RM-15`), bậc thang `5` nhánh (`PHUC_2FAM` đảo chiều `−7 ST_all` trên `428`, khóa `FINAL-SC-V1-LOCKED-20270101`), tách `MB exit 1` (`0` chấm lại), khép `13/13` task, thử thật ngoài Win trên `/tmp` Linux `srv2277540` (`Ca A=0 / Ca B=3`), siết phiếu `B v1.2` (`paused=false`, chờ `P1/P2`).

---

## 43. Phụ lục cập nhật `31/12 21:40 VN` — Trỏ sang `V11407` (Điều phối 6 tuyến: `F-BT`/`ML-T1`, `PB-22.0`, `SC-V1`, Gói Hermes chạy lại ngoài VPS & `Final B` Sandbox)

- **Báo cáo đầy đủ `V11407`:** xem [REPORT_V11407.md](../V11407_DIEU_PHOI_6_TUYEN_FINAL_B_VA_GOI_HERMES_20261231/REPORT_V11407.md) (`evidence/` `6` JSON sạch, `0` `.py`/`.diff`, phản biện mù độc lập `2` lượt).
- **Tóm tắt:** Chốt sớm gói Hermes ngoài VPS (`3/3` DB `ok`, chạy lại `9/9` ô `63/63` nhánh `rc=0`) và `Final B` sandbox (`18/18 PASS`, `437/437` khớp) + sidecar `FINAL-SC-V1` (`selftest 12/12`, `rehearsal 9/9`, `live_sc_v1=0`); tách `F-BT v2-A`/`v2-B` khỏi `ML-T1`; xác định `pick_count==1` gốc do `PB-22.0` (`Opus 15,4%→77,8%`) và `ML_TREE_META` đè `37/126` & `4/9` ô; kiểm trực tiếp `13/13` task `21:25 VN` (`7/7` daemon + `task-4825` `RUNNING`); lộ trình hậu `15/01/2027` (`0` phụ thuộc `srv2277540`). Phương án B hoãn `Retrain 03/01` vẫn `paused=false`, chờ `P1`/`P2`.

---

## 44. Phụ lục cập nhật `31/12 22:55 VN` — Trỏ sang `V11408` (Chỉnh đúng trọng tâm `2` VPS: `Vietnix Final A` ↔ `Hermes Final Shadow v3.0`, `9` model/key, Prompt thật/`Nguồn Phúc` `5` năm & Walk-forward ML/Liên miền)

- **Báo cáo đầy đủ `V11408`:** xem [REPORT_V11408.md](../V11408_TONG_LUC_2_VPS_VIETNIX_HERMES_VA_GOC_PROMPT_ML_20261231/REPORT_V11408.md) (`evidence/` `6` JSON sạch, `0` `.py`/`.diff`, phản biện mù độc lập `2` lượt).
- **Tóm tắt:** Nhận thẳng `SV2-WAVE1` (`9` model `81/90`) dừng `29/12 00:36 VN`, hiện `0` biên nhận sau `28/12` trên `srv2277540`; key `/etc/shadow-v2/openrouter.env` nạp `OK` dưới `shadowv2-gen` (`0o400`, `sk-or-v1=true`, `len=73`, `0` lộ ký tự). Dựng `Hermes v3.0` (`16/16 PASS`) + phiếu bật live (`\$1,50/ngày`, `\$15/đợt`). `ARM_1` (`v2-A` + clean `MN` retrain) thắng sạch (`+0,0311 AUC` walk-forward `MN`, `+5 BT TOTAL MN`); `5`-năm `5.197` ô bác bỏ `PHUC_W90_KY` (`+0,09pp`, `z=+0,14`) & `RM-10` `XS70` là bot bóng đá; `B0 6/6/7` lỗi vs `B1..B4 0/0/0`; `A2_CAP50_FULL` duy nhất `dBT>0` trên `W_126`/`W_302` & `≥0` cả `3` cửa sổ; sổ kiểm `39` dòng (`15` `CHƯA_KIỂM`, `RM-15 6/6`).


## 45. Phụ lục cập nhật `31/12 23:28 VN` — Trỏ sang `V11409` (`QD-110`: `Hermes v3.1` dựng thật trên `srv2277540`, `10/10` provider `HTTP 200`, `1` ô live `one-shot` `2027-01-01 MN`, lô `\$3,00` `BLOCKED_PREFLIGHT`, tách `2×2` `ARM_1` & `3` đính chính `PRJ-RETRACTION-001`)

- **Báo cáo đầy đủ `V11409`:** xem [REPORT_V11409.md](../V11409_TRIEN_KHAI_CO_DIEU_KIEN_HERMES_V31_LO_3USD_VA_TACH_2X2_ARM1_20261231/REPORT_V11409.md) (`evidence/` `6` JSON sạch sau phản biện mù `2` lượt, `0` `.py`/`.diff`).
- **Tóm tắt:** Theo `QD-110`, đã dựng `/opt/final-shadow-v3/venv` (`9/9` thư viện khớp `vietnix`, `28/28` artifact SHA-256, `12/12` ML parity `0,0`/`6,0e-8`, `RM-15` đua `10` luồng ngân sách `0` cent vượt trần), Preflight E2E thật `10/10 HTTP 200` (`\$0.082472`, `gen_out=0`, **`0` lịch lặp trên `srv2277540`**), đặt `2` lịch `ONE-SHOT` `2027-01-01 MN`. Lô `\$3,00` `B0/B2/B4` dừng sạch `BLOCKED_PREFLIGHT` (`0/81`, `\$0,0000`, `401` key cũ + `404` `gemini-2.5-flash`). Đính chính đủ `3/3` điểm `V11408` theo `PRJ-RETRACTION-001` (`L1` tăng `AUC 6/6` nhưng tụt `TOTAL MN BT`, không ô nào `p<0,05`; `0/153` lượt chiều chạy trước nguồn; `MN 31/12` `3` nhánh song song & `PP-1` `1/5` marker). Cổng `"Hơn Final A"` `RM-15 6/6 PASS`, `CAP50_FULL` `OFF` mặc định, `26/26` mã (`0` đóng).


## 46. Phụ lục cập nhật `31/12 23:57 VN` — Trỏ sang `V11410` (Khóa chuỗi `seal 15:36 → freeze 15:50 → score 16:48`, thử `PP-1` `437` ô & rút lại `PRJ-RETRACTION-001` `0 / N_obs`)

- **Báo cáo đầy đủ `V11410`:** xem [REPORT_V11410.md](../V11410_KHOA_CHUOI_FREEZE_1550_THU_PP1_437_O_VA_RUT_LAI_MAU_SO_20261231/REPORT_V11410.md) (`\$0,00` API, `0` `.py`/`.diff`, `evidence/` JSON sạch).
- **Tóm tắt:** (1) vá `evidence_tier_bt`/`evidence_tier_st`, tách `bt/st_official_eligible` (không ép `ST` thiếu khóa vào mẫu), tách `freeze 15:50 → score 16:48` (`task-7251/7352/7353`, tổng `10` tác vụ `windows_dev`, `0` lịch lặp trên `srv2277540`, SHA-256 `7d2c84ff…` khớp `100%`, `RM-15 Ca A/B/C PASS`); (2) `PP-1` live `0/126` & `0/9` (lỗi đếm trùng `10` ca), `V1` đảo chiều `W_302 +8 BT → W_126 −1 BT`, chỉ `V4` dương nhẹ nhưng `HOLD`, giữ tắt `MT` (`V10749`); (3) rút lại `PRJ-RETRACTION-001` (`4/4` phần) mẫu số liên miền `V11409` (`5cb3e72`): `MT ai_chain 0/150`, `fallback 0/2`, `pm_union 0/152`, `t10_chot 0/150` (+ lỗi `attempt_marker=1` `28/08`); kiểm `RO` bản vá hoãn `Retrain 03/01` sinh bản rebase `NOT_DEPLOYED` (`0` offset, `hold_flag=False` `4/4`). **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**


## 47. Phụ lục cập nhật `01/01 00:32 VN` — Trỏ sang `V11411` (`QD-111`: bàn giao trạng thái `3` biên nhận `MN 01/01` & Link dashboard chỉ đọc `HTTPS` trên Hermes)

- **Báo cáo đầy đủ `V11411`:** xem [REPORT_V11411.md](../V11411_BAN_GIAO_TRANG_THAI_MN_0101_VA_LINK_DASHBOARD_HERMES_CHI_DOC_20270101/REPORT_V11411.md) (`\$0,00` API, `0` `.py`/`.diff`, `evidence/` `3` JSON sạch).
- **Tóm tắt:** (1) đọc trực tiếp `RO` `srv2277540` xác nhận `gen_out=0`, cả `3` biên nhận `MN 2027-01-01` (`15:36 / 15:50 / 16:48`) = **`Chưa chạy`** (`backfill_performed=false`); (2) đã triển khai dashboard chỉ đọc `HTTPS` tại **`https://srv2277540.hstgr.cloud/`** (`/shadow`) dưới `shadowv2-scorer` (`127.0.0.1:9121`, `ReadOnlyPaths=/`, sau `Caddy` HTTPS `443`, `5/5` đơn vị `RM-15`, `6/6` kiểm ngoài VPS `PASS`, cổng `9121` chặn ngoài, ẩn số trước giờ xổ, **«mở được trang, chưa có kỳ live đã chấm»**). **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
