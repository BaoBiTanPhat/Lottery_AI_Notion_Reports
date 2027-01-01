# CONVERSATION CONTEXT — `V11417` (`2027-01-01`)

## 1. Lời yêu cầu gốc của Owner (nguyên văn, `2027-01-01 21:15:29 +07:00`)

> Xem phân tích đánh giá  đề xuất , tiến hành kiểm tra xử lý dùm anh
> 
> Anh, em đã đối chiếu [V11416](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/0df9b15/V11416_TRIEN_KHAI_V21_LICH_3MIEN_0301_SLOT2_CNT_S1_VA_LIMIT_20270101/REPORT_V11416.md), biên nhận cài, biên nhận 9 lịch và phụ lục FU-501. **Ba việc anh duyệt đều có biên nhận. Không cần anh duyệt lại hay mở thêm phạm vi tối nay.** Có một điểm cần kiểm kỹ trước khi chạy: **trần phí `$0,45` khi phát sinh retry.**
> 
> | Việc anh duyệt | Đối chiếu |
> | --- | --- |
> | **Bảo vệ Final A bằng v2.1** | **Đã cài**, hậu kiểm `15/15`; 28 artifact và crontab không đổi. Mốc quan trọng tiếp theo là **03/01 02:20 VN**: xác nhận lượt retrain thật lúc `02:00` bị chặn đúng lý do. `401` khi gọi API không đăng nhập chứng minh cổng xác thực còn nguyên, **không tự chứng minh** đường train của admin đã bị cờ chặn. |
> | **Hermes one-shot cả MN/MT/MB** | **Đã đặt 9 tác vụ**, chưa có kết quả live. Relay `1.4.0` đã tách khóa theo miền và dời seal MT/MB lên trước score miền trước. Sau chạy, kiểm **3 biên nhận mỗi miền** và xác nhận từng tác vụ kết thúc sau đúng một lượt; danh sách quản lý không hiện đủ các trường cấu hình one-shot. |
> | **`SLOT2_CNT_S1` riêng ở MT/MB** | **Đã đăng ký**, nhưng **0 ô đo tiến**. Tám ô MT/MB hồi cứu vẫn **5→5 ST, cứu 1/mất 1**. Chỉ tính mẫu tiến khi có bằng chứng cặp ứng viên đã cố định trước cutoff; sidecar chạy sau chấm chỉ tổng hợp, không được dùng để chọn lại ứng viên. |
> 
> **Hai việc em đề nghị Agent Code kiểm ngay, không cần xin duyệt thêm:**
> 
> 1. **Chứng minh trần `$0,45` trước lần gọi đầu tiên.** Cả ba lịch seal dùng ngưỡng dự phòng `$0,19/ô`, nhưng tài liệu ghi mức tính `$0,185621` **chưa gồm retry**, còn lõi vẫn có trần ngày `$1,50`. Cần xác nhận sổ dự phòng chung tính cả khoản đang giữ và retry **trước mỗi lần gọi trả phí**, kể cả khi nhiều miền chạy. Nếu chưa chứng minh được thì phải chặn lượt có nguy cơ vượt trần, không lấy chi phí trung bình `$0,085/ô` thay cho cổng chặn.
> 2. **Đối soát giờ cài trong sổ QD-112.** Biên nhận ghi cài **20:20 VN**, khác khung **22:48–23:27 VN** đã nêu trước đó. Báo cáo có giải thích vì sao 20:20 nằm ngoài các giờ cấm; cần ghi rõ căn cứ đổi khung để hồ sơ khớp thực tế. **Không phải lý do để cài lại** khi hậu kiểm đang đạt.
> 
> **FU-501 G6 đã đạt D0 cả hai cron tự nhiên**, có phụ lục công khai; giữ theo dõi đến **08/01**, chưa đóng. Bản vá `LIMIT` có kết quả tốt trên bản sao, nên giữ nguyên cấu hình cho kỳ 03/01 rồi mới đối chiếu trước/sau. **Chưa mở A/B trả phí, chưa tắt 12 lịch cũ, không đổi công thức Final A.**
> 
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
> 
> Anh, **Final Shadow đã xong phần chuẩn bị và đã đặt đủ 9 lịch live cho MN/MT/MB ngày 03/01. Chưa nghiệm thu live đủ ba miền.**
> 
> Nếu anh nói **“ngày mai” là 02/01** theo mốc báo cáo tối 01/01, thì **Hermes không có lịch live ngày 02/01**. Ngày đó là mốc bắt đầu đăng ký đo riêng `SLOT2_CNT_S1` ở MT/MB, không phải lịch Hermes. Kỳ anh đã duyệt là **Chủ Nhật 03/01**, bắt đầu seal MN lúc **15:36 VN**.
> 
> **Cho kỳ 03/01: sẵn sàng có điều kiện.** Relay đã tách khóa theo miền; lịch chín tác vụ đã có biên nhận; v2.1 đã cài để giữ Final A ổn định. Trước giờ chạy, Agent Code cần xác nhận hai việc:
> 
> - **02:20 VN:** hậu kiểm lượt retrain `02:00` thực sự bị chặn và 28 artifact Final A không đổi.
> - **Trước seal 15:36 VN:** xác nhận trần **`$0,45`** chặn được cả khoản đang dự phòng và retry trước khi gọi API. Nếu không chứng minh được thì chặn lượt có nguy cơ vượt trần, không tự nâng ngân sách.
> 
> **Anh không cần duyệt thêm.** Giữ lịch **03/01**, không tự dời sang **02/01**. Sau kỳ chạy, chốt bằng **3 biên nhận mỗi miền** và báo riêng ô nào đủ chứng cứ BT/ST, ô nào chưa đủ.
> 
> Anh nói đúng. **Đủ điều kiện để chạy theo lịch đã duyệt, không cần thêm vòng sandbox hay một bản kế hoạch nữa.** Giữ nguyên **9 lịch Hermes MN/MT/MB ngày 03/01**, để hệ thống chạy. Đo `SLOT2_CNT_S1` riêng ở MT/MB, giữ Final A làm đối chứng; không sửa giữa kỳ.
> 
> **Anh không phải chốt thêm gì.** Kiểm tra trước giờ chạy là việc của người vận hành, không phải một vòng xin duyệt mới. Báo cáo tiếp theo cần trả thẳng: **miền nào chạy xong, Final A–Shadow thắng/thua thế nào, nhánh nào cứu hay làm mất, lỗi cụ thể nào cần sửa.** Không có sự cố thì không thêm việc.
> 
> 
> Anh nói đúng. Em đã lặp phần rà soát và xin chốt quá nhiều. **QD-112 đã duyệt, lịch đã đặt. Chuyển sang thực thi và báo kết quả, không mở thêm vòng kế hoạch.**
> 
> ## CHỈ THỊ TỔNG LỰC CHO AGENT CODE — CHẠY, ĐO, SỬA ĐẾN KHI CÓ KẾT QUẢ
> 
> **1. Chạy đúng kỳ đã duyệt.** Giữ **9 tác vụ Hermes one-shot MN/MT/MB ngày 03/01**, không bật lịch lặp, không đổi Final A. Hậu kiểm v2.1 lúc `02:20 VN`; giữ trần API **`$0,45`**. Đây là việc của người vận hành, **không hỏi lại anh Tân**. Nếu một miền gặp lỗi, ghi đúng lỗi và tiếp tục miền còn lại khi không vướng lỗi chung hoặc trần phí. Không sinh hay khóa bù sau cutoff.
> 
> **2. Chấm xong, đưa bảng thắng/thua lên đầu.** Mỗi miền đúng một dòng: **Final A – Hermes, BT thắng/thua/hòa, ST đủ khóa hay không, số ca cứu/mất, link biên nhận `seal / freeze / score`.** Có `SLOT2_CNT_S1` ở MT/MB thì báo riêng, đối chiếu với A và giữ nguyên số 1; **không cộng vào Hermes**. B-WAVE1 và Pilot cũng để riêng. Thiếu khóa, chưa chạy hoặc lỗi chấm **không tính là thua**.
> 
> **3. Truy đến chỗ phải sửa, không dừng ở kể lại thứ hạng.** Với từng ca lệch làm đổi kết quả, đi từ **miền/thứ/đài → dữ liệu → từng model ML → đầu vào và đầu ra từng AI → phiếu → luật/TOTAL → cặp cuối**. Chốt bằng chứng: số đúng không được sinh, bị lọc, không được bầu hay thua điểm ở bước nào. Soi cả **ca cứu và ca làm mất**, không chỉ chọn ca đẹp.
> 
> **4. Sửa và chạy lại trên bản sao ngay trong cùng đợt.** Chạy song song ba việc đã rõ: **B0 sai kiểu `nv_v`, `LIMIT` ảnh hưởng chéo miền, và log Pilot thiếu `exit_code`**. Tận dụng lại sandbox và test đã có; chỉ chạy thêm phép kiểm trả lời đúng lỗi vừa sửa. Dùng Final A làm đối chứng, thử riêng thành phần từ **Phúc** và **Hermes** trên cùng dữ liệu trước cutoff; đo được đóng góp từng phần rồi mới ghép. Không đổi runner giữa kỳ, không tự mở A/B trả phí.
> 
> **Đầu ra cuối đợt chỉ cần trả lời bốn câu:** Ba miền đã chạy gì? **Ai thắng, ai thua?** **Vì sao?** **Đã sửa gì và chạy lại tốt hơn chưa?** Việc làm được thì làm luôn; chỉ trình anh khi có quyết định thật sự ngoài phạm vi đã duyệt. **Không gửi thêm báo cáo “đã chuẩn bị, đang chờ” nếu không có điểm chặn mới.**

## 2. Những gì Agent đã làm trong phiên `V11417` (`$0,00` API trả phí mới)

1. Ghi nguyên văn lời Owner `2027-01-01 21:15:29 +07:00` vào `docs/SO_TUONG_TAC_OWNER.md` (chỉ nối thêm).
2. Chép `2` bản log `G6` (`g6_tong_ket_thang_20270101.txt`, `kiem_nguon_nam_20270101.txt`) chỉ đọc từ `[vps-final]` về kho để đóng cảnh báo mục `[7]` đầu phiên.
3. Kiểm `RO` đường **admin đã xác thực** `POST /api/ml-models/train` trên `[vps-final]` (`MainPID=1392049`, `main.py` `f127fd443e29f968`, cờ `0644`): mô phỏng `require_admin` hợp lệ → trả `{"status":"paused","reason":"PAUSED_BY_OWNER_HOLD"}`, `0` tác vụ học nền được xếp hàng, `is_training=False`, `28` model (`675925912cc189ac`/`6f117875c374e892`) và `training_history failed_count=84` nguyên vẹn.
4. Đối soát khung giờ cài `20:20:09–20:20:37 VN` (thay khung đề xuất `22:48–23:27 VN`) ngay trong `QD-112` (`docs/OWNER_DECISION_LEDGER.json`), `Phiếu v2.1` và biên nhận — **không cài lại `v2.1`**.
5. Sao lưu cục bộ và trên `[vps-shadow-hermes]`, sau đó nâng cấp `bo_chay_hermes_v31_ml_that_va_ngan_sach.py` → `hermes_v31/1.1.0_daycap` (`sha16_lf=de9f62823f0c147a`, đồng bộ `local==VM`) và `van_hanh_hermes_v31_mot_o_live.py` → `relay_hermes_v31/1.4.1` (`sha16_lf=3a751715338c77d1`). Chạy `kiem_chung_tran_045_retry_song_song_v11417.py` đạt **`8/8 RM-15 PASS`** (`local 7/7`, `vm 7/7`, `case_8 pre_live==post_live`).
6. Gia cố `do_tien_slot2_cnt_s1_mt_mb.py` (`schema=sidecar_slot2_cnt_s1/1.1`) kiểm `seal_sha256` + `pre_cutoff_proven` cho mọi ô `FORWARD_REGISTERED` (`date >= 2027-01-02`); `--self-test 4/4 PASS`; chạy lại trên `live_b/` (`FORWARD=0`, `RETRO=12`).
7. Dựng & chạy `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py --date 2027-01-01`: tổng hợp `Trước → Sau` `3` lỗi bản sao (`B0 nv_v 11/12`, `V2 LIMIT 7/7→0/7`, `Pilot 21/21→4/4 RM-15`), tách đơn biến `14` nhánh `HIST_435` (`Phúc` vs `Hermes`), xuất báo cáo `4` câu sẵn sàng cho `2027-01-03`.
8. Phản biện mù độc lập `Blind Critic V11417`: **`PASS_WITH_NOTES`** (`0 CHẶN`).

## 3. Vấp ở đâu & cách sửa

- `do_tien_slot2_cnt_s1_mt_mb.py --self-test` lần đầu lỗi thứ tự sắp xếp chữ cái (`MB` trước `MT`) khi đối chiếu danh sách kết quả → sửa đối chiếu theo khóa `(date, region)`, đạt **`4/4 PASS`**.
- `bo_truy_goc_4_cau_va_tach_don_bien_v11417.py` lần đầu đọc sai 2 đường dẫn khóa JSON (`test2_cross_region_limit_invariance` → `test2_limit_cross_region_invariance / cells_mom_changed`; `b0_equals_a_live` nằm trong `branches`) → sửa đúng khóa thực tế (`RM-10`), ra đúng `11/12` và `7/7→0/7`.
- Chạy test cũ `kiem_thu_relay_v140_va_slot2_cnt_s1.py` sau nâng cấp `relay 1.4.1` & sidecar `1.1` làm ghi đè biên nhận cũ `V11416` (`ket_qua_mui1_relay_v140_slot2_cnt_s1.json`) → khôi phục nguyên trạng bằng `git checkout -- ...` để bảo toàn hiện vật bất biến `V11416`.
- Phản biện mù `V11417` lưu ý `sha16` `6` bảng khóa trong `bien_nhan_kiem_ro_admin_train_va_doi_soat_gio_cai_v11417.json` khác định dạng băm so với `cai_phieu_v2_1_hoan_retrain_0301.py` (dù `count`, `max_id`, `models_files28_sha16`, `models_bin18_sha16` và `failed_count=84` khớp `100%`) → ghi rõ trung thực trong báo cáo `V11417` (`RM-02`/`RM-11`).
