# CONVERSATION_CONTEXT — `V11412` (`QD-111`, `2027-01-01 16:54 VN`)

- **Yêu cầu Owner (`2027-01-01 14:58:23+07:00`, ghi nguyên văn tại `docs/SO_TUONG_TAC_OWNER.md`):**
  1. Đứng yên tuyệt đối trước giờ live (`0` thêm tiền kiểm, `0` đổi cấu hình/lịch, giữ `QD-111`: chỉ `MN 01/01`, ẩn số tới `16:45`, không mở `MT/MB`, không bật lịch lặp).
  2. Sau mốc `16:48 VN`: giao **`3` biên nhận kỳ `MN 01/01` trước** (`15:36` `SEAL` · `15:50` `FREEZE` + `lock_proof` · `16:48` `SCORE` tách `BT`/`ST`), đối chiếu dashboard `https://srv2277540.hstgr.cloud/shadow`, rồi mới tổng hợp `6` tuyến & đẩy báo cáo công khai đã lọc dữ liệu nhạy cảm (ghi rõ chạy thật vs tự kiểm đơn vị).
  3. Làm rõ `T3` `0%/100%` của `ML_CAND_0301` là tự kiểm khung (chưa phải retrain `03/01`), `W_126` `90` sự kiện gồm `62` trượt thật + `28` `TOTAL` vẫn trúng số khác; giữ `Phiếu v2.1` bảo vệ `Final A` (`03/01 02:00`) ở `NOT_DEPLOYED` chờ duyệt riêng.
- **Kết quả kỳ live `MN 01/01` (`Hermes v3.1`, tách biệt `B-WAVE1`/`Pilot`):**
  - `SEAL` `15:36:32+07:00` (`ade799ba...`, `\$0,084745`, `["52","13"]`) · `FREEZE` `15:50:09+07:00` (`bb58a14e...`, `lock 15:43:01` `1` số `["16"]`, `Final A ["16","13"]`) · `SCORE` `16:51:34+07:00` (`761b0041...`, sau vá `SyntaxError` `sc_py` `relay 1.3 -> 1.3.1`, `0` gọi lại `seal`/`freeze`): **`BT`: `Final A 16` TRÚNG (`1/1`) vs `Hermes 52` TRƯỢT (`0/1`)** · `ST≥1` chính thức: **`không đủ điều kiện` (thiếu khóa `2` số)**. Dashboard `/shadow` khớp `1-1` (`all_checks_pass=true`).
  - `B-WAVE1 MN 01/01`: cách ly đúng quy chế (`V10640 specialist` nâng `#3 "16"` lên `#1`, `HOP_LE_DA_CHAM` giữ `9/45`).
- **Ranh giới giữ nguyên:** `0` sửa `web/`/`vietnix` · `0` lịch lặp Hermes · `0` `git push` kho mã nội bộ · `26/26` mã (`0` đóng) · `Phiếu v2.1 NOT_DEPLOYED`.
- **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
