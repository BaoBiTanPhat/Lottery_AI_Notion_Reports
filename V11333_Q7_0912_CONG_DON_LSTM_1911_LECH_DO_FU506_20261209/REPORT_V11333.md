# V11333 — Tối 09/12: Q7 lượt 09/12 + cộng dồn 4 ngày (FU-524) · tìm ra vì sao chạy lại LSTM MB 19/11 lệch: FU-506 (trọng số MN rò) ⇒ bước 0 khớp 10/10, phản thực tế 19/11 giữ nguyên với số chính xác (09/12/2026)

> Phiên: 09/12/2026 18:50 → 19:06 · (hẹn giờ nền 18:50; không có lời owner mới sau 12:00) · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): Q7 = **REPORT_PROVEN** (phát lại trên bản chép DB đồng bộ 18:50, mã khớp máy chủ 18/18); nguyên nhân lệch LSTM = **REPORT_PROVEN** (giải ngược trên số đã lưu + chạy lại trên máy chủ, chỉ đọc, thư mục tạm). Không cài, không ghi máy chủ, không đổi cách chọn số.

## 1. Tóm tắt

- **Q7 lượt 09/12 (FU-524):** bước 0 tái tạo combo + FINAL 3/3 miền (mã khớp bản đang phục vụ 18/18). Tắt Knowledge Weights / PHASE 6 ⇒ không đổi gì 3/3. Tắt nóng/lạnh ⇒ combo MN đổi (['90', '15'] → ['15', '65']), FINAL không đổi.
- **Cộng dồn 06 → 09/12 (12 miền-ngày, cả 12 qua bước 0):** tắt KW 0/12 · tắt PHASE 6 0/12; tắt nóng/lạnh ⇒ combo đổi 7/12 (MN 4/4 · MT 2/4 · MB 1/4), ≥ 1 thẻ FINAL đổi 3/12, số đầu FINAL 0/12. Lượt KW áp lệch thật (MN 06 → 09/12): tắt KW đổi 0/4 — **chưa được phép kết luận** (RM-04). Đây là MỨC THAY ĐỔI, không đánh giá có lợi (QD-085 G1).
- **Vì sao chạy lại LSTM MB 19/11 lệch ≤ 0,0046 (câu V11331 để ngỏ): đã tìm ra — FU-506.** Lượt 17:30 ngày 19/11 tính điểm thống kê (đặc trưng meta của LSTM) bằng trọng số học được của **MN** [0,2 · 0,5 · 0,1 · 0,2] thay vì mặc định [0,35 · 0,25 · 0,2 · 0,2]. Nguyên nhân: backtest trọng số cài tạm hàm tính điểm cho cả tiến trình. FU-506 đã sửa ngày 02/12 (V11222), đã đóng.
- **Chạy lại có ép đúng trọng số đó ⇒ bước 0 khớp 10/10 xác suất đã lưu.** Xác suất gốc của 93 = **0,4929** chính xác (ước lượng V11331 0,4886 ± 0,0046 — nằm trong dải). Danh sách LSTM K1 · K2 của phép phản thực tế FINAL TRÙNG bản chính xác ⇒ thẻ FINAL phản thực tế MB 19/11 **giữ nguyên** (K0 83 · K1 87 · K2 83), nay dựa trên số chính xác.

## 2. Owner yêu cầu gì (nguyên văn)

Phiên này không có lời owner mới (hẹn giờ 18:50 đã báo trong tin trả lời 18:3x). Việc làm theo các lời trước:

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 09/12 ~12:00 | *"Xem dùm anh"* (kèm bài TanPhatAI thứ ba — audit MB, phản thực tế 19/11) | YÊU_CẦU |
| 08/12 ~19:16 | *"Tới tời điểm hieenh tại có phát hiện , chốt được gì không em? xử lý cho xong đi em, mấy ngày nay MT và MN thì còn được được MB vẫn tệ quá tệ"* | YÊU_CẦU |
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* (⇒ QD-100) | YÊU_CẦU |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU |

## 3. Đào bới / phát hiện

PRJ-SELECTION-WINDOW: Q7 đếm số FINAL ĐỔI hay không khi tắt từng lớp (không chấm trúng/trượt), cửa sổ 06 → 09/12, mọi miền-ngày qua bước 0 đều tính; phép LSTM là một ngày (19/11) — dữ kiện, không phải phép đo cách chọn.

**(1) Q7 lượt 09/12** (`q7/trich_lw.py 2026-12-09` — nhật ký chỉ đọc; `q7/p2_q7.py 2026-12-09` — bản chép đồng bộ 18:50, tuổi 0,04 giờ, sha khớp manifest, gọi AI 0, gọi mạng 0):

| miền | combo đã lưu | FINAL đã lưu | tắt PHASE 6 | tắt KW | tắt nóng/lạnh | tắt cả ba |
|---|---|---|---|---|---|---|
| MN | ['90', '15'] 5,5 SKIP | 15 · lô 2 ['15', '90'] | không đổi | không đổi | combo ['15', '65'] · FINAL không đổi | như tắt nóng/lạnh |
| MT | ['76', '14'] 4,7 SKIP | 76 · lô 2 ['76', '14'] | không đổi | không đổi | không đổi | không đổi |
| MB | ['09', '80'] 5,0 SKIP | 05 · lô 2 ['05', '80'] | không đổi | không đổi | không đổi | không đổi |

KW đã dùng lượt 09/12 (nhật ký): MN 05:15:42 «PROMPT=20% · AI=50% · RULE=30% [normal]» — cùng tham số mà `p2_q7_2026-12-08_out.txt` mục [3] tính là ÁP LỆCH (chỉ-ML ×0,60 · có AI ×1,50); MT 16:35:59 «PROMPT=60% · AI=10% · RULE=30% [normal]» (đồng dạng, không đổi thứ hạng); MB 17:31:17 «[ai_penalized]» (không áp). Sau lượt chấm 18:45, KW MN cho lượt 10/12 đổi sang `ai_boosted` (chỉ-ML ×0,43 · có AI ×1,71).

**(2) Cộng dồn Q7 06 → 09/12** (`q7/q7_tom_tat_2026-12-0{6,7,8,9}.txt`; 12/12 miền-ngày qua bước 0 (a) + (b)):

| lớp tắt | combo đổi | ≥ 1 thẻ FINAL đổi | số đầu FINAL đổi | theo miền (combo đổi) |
|---|---|---|---|---|
| PHASE 6 | 0/12 | 0/12 | 0/12 | — |
| Knowledge Weights | 0/12 | 0/12 | 0/12 | — |
| nóng/lạnh | 7/12 | 3/12 (06/12 MT lô 2 + xiên 2 · 07/12 MN xiên 3 · 08/12 MB lô 2 + xiên 2) | 0/12 | MN 4/4 · MT 2/4 · MB 1/4 |
| cả ba | = nóng/lạnh ở 12/12 | 3/12 | 0/12 | như trên |

**(3) Vì sao chạy lại LSTM MB 19/11 lệch — loại từng giả thuyết** (chỉ đọc; tệp kết quả ở `chi_thi_0912/`):

| giả thuyết | phép | kết quả |
|---|---|---|
| model khác | val_loss checkpoint 20261122 pre_retrain vs val_loss lưu trong lượt thật | trùng 16 chữ số (V11331) — loại |
| mã khác | commit chạm 5 tệp LSTM từ 15/10 → 09/12 | chỉ V11222 (02/12) · V11265 (03/12), đều SAU 19/11 — loại |
| dữ liệu MB bị ghi lại | dòng MB 20/10 → 18/11 có `created_at` sau 19/11 17:30:19 · số dòng mỗi ngày · UPDATE tại chỗ trong mã | 0 dòng · mỗi ngày đúng 1 dòng · 1 chỗ UPDATE chỉ đổi tên đài (`_v10810_repair_stations.py:109`) — loại |
| môi trường gói | giờ cài torch / numpy trên máy chủ | torch 2.11.0 + numpy 2.2.6 cài 18/04/2026 — loại |
| dropout / bộ nhớ đệm / giờ thật | đọc mã bản 19/11 | `dropout=0` + `model.eval()`; không bộ nhớ đệm; hàm thống kê không đọc giờ thật — loại |
| **trọng số điểm thống kê** | dựng lại phần thống kê trên máy dev bằng mã 3770ef7 (không cần torch), so 10 số đã lưu | vùng · xu hướng · gan khớp 10/10 (⇒ dữ liệu cửa sổ trùng) nhưng ĐIỂM TỔNG lệch 10/10 ⇒ giải ngược bình phương tối thiểu: **[0,2 · 0,5 · 0,1 · 0,2]** tái lập đủ 10 điểm (sai ≤ 0,05 — mức làm tròn) + `stat_only_top` đúng 10/10 thứ tự |

Bộ [0,2 · 0,5 · 0,1 · 0,2] = trọng số học được của **MN** trong `app_settings` (`learned_weights / weights_MN`, cập nhật 13/09/2026, không đổi tới nay; MT [0,4 · 0,2 · 0,1 · 0,3] · MB [0,1 · 0,3 · 0,1 · 0,5]). Cơ chế trong mã bản 19/11: `weight_optimizer.backtest_with_weights` thay `statistical_analyzer.calculate_stat_score` bằng bản ép `custom_weights` (dòng 166–172) rồi trả lại trong `finally` (dòng 270) — luồng khác chạy cùng lúc thì dùng nhầm, hai backtest chồng nhau thì bản bị thay dính lại tới lần khởi động lại. Đây đúng là **FU-506** (V11221 mở 02/12; đo: 03/11 · 12/11 · 20/11 cả 3 miền · 25/11 MB 17:30 tính bằng trọng số MN; 30/11 – 01/12 bằng trọng số MT); V11222 (Câu D-4) sửa: trọng số theo luồng; FU-506 đóng (V11262). Ca 19/11 MB 17:30 là thêm một ngày cùng cơ chế.

**(4) Chạy lại có ép đúng trọng số** (`chi_thi_0912/phat_lai_lstm_mb_1911.py` với `TRONG_SO=0.2,0.5,0.1,0.2`, máy chủ, chỉ đọc, thư mục tạm đã xoá — tệp kết quả riêng `_trong_so_out`, không đè lần chạy V11331):

| kịch bản | LSTM top-10 | ghi chú |
|---|---|---|
| bước 0 — đuôi cũ [83, 87, 08] | 83 0,5745 · 87 0,5497 · 08 0,5449 · 99 0,5217 · 53 0,5210 · 17 0,5204 · 30 0,5173 · 96 0,5158 · 34 0,5150 · 88 0,5127 | **TRÙNG 10/10** số đã lưu (id 36520) |
| đuôi đúng [93, 87, 08] — PHẢN THỰC TẾ | 87 · 08 · 93 · 83 · 99 · 53 · 17 · 30 · 96 · 34 | 93 gốc 0,4929 → 0,5429 |
| không cộng liên miền — PHẢN THỰC TẾ | 83 · 99 · 53 · 17 · 30 · 96 · 34 · 88 · 47 · 89 | — |

`kiem_k1_k2_chinh_xac_1911.py`: danh sách K1 (V11331 dùng ước lượng) và K2 (danh sách không cộng combo-super 17:31 đã lưu) TRÙNG bản chính xác ⇒ bộ dựng FINAL (tất định theo danh sách) cho cùng thẻ: K0 83 · K1 87 · K2 83 — giữ nguyên, không cần chạy lại bộ dựng FINAL.

## 4. Hướng xử lý và vì sao chọn

- Loại từng giả thuyết bằng phép đọc rẻ trước (dữ liệu · gói · mã), rồi mới dựng lại phần thống kê — phần này không cần torch và là hàm thuần của dữ liệu, nên tách được «dữ liệu khác» với «cách tính khác».
- Ghi nhận ca 19/11 vào FU-541 (nơi đang điều tra), trỏ sang FU-506 — không mở lại FU-506 (lỗi đã sửa 02/12, kiểm sống đạt).
- Không chạy lại bộ dựng FINAL: danh sách đầu vào trùng hệt, bộ dựng tất định ⇒ kết quả như V11331.
- Prompt AI MT (khối MN(D)) chưa dump tối nay: sau lượt chấm 18:45, KW và bảng đánh giá đã đổi ⇒ prompt dựng lại gần như chắc lệch băm trace ⇒ hẹn 10/12 ~16:45 (sau lượt AI MT, trước kết quả MT), thư mục tạm, chỉ đọc.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| Q7 lượt 09/12 | chưa đo | 3/3 qua bước 0; KW / PHASE 6 0/3; nóng/lạnh combo 1/3 | V11333 | `q7/q7_tom_tat_2026-12-09.txt` P2_Q7=DAT |
| cộng dồn Q7 | từng ngày rời | bảng 12 miền-ngày | V11333 | đọc 4 tệp tóm tắt |
| nguyên nhân lệch LSTM 19/11 | «chưa rõ» (V11331) | FU-506 — trọng số MN | V11333 | `doi_chieu_thong_ke_lstm_1911_out.txt` (giải ngược) · `phat_lai_lstm_mb_1911_trong_so_out.txt` (bước 0 10/10) |
| xác suất gốc của 93 | ước lượng 0,4886 ± 0,0046 | 0,4929 chính xác | V11333 | như trên |
| phản thực tế FINAL 19/11 | dựa trên ước lượng | dựa trên số chính xác — thẻ không đổi | V11333 | `kiem_k1_k2_chinh_xac_1911_out.txt` |
| hồ sơ audit MB | mục 3 · 4 để ngỏ | mục 5 «Cập nhật tối 09/12» (trước / sau / phiên bản) | V11333 | `chi_thi_0912/AUDIT_MB_0912.md` |
| script chạy lại LSTM | chỉ chạy mặc định | thêm `TRONG_SO` (ép trọng số như lúc rò), tệp kết quả riêng | V11333 | đọc mã |

## 6. Cổng kiểm

- Không cài (không áp dụng phiếu cài); máy chủ chỉ đọc (nhật ký, DB, giờ cài gói) + thư mục tạm của lần chạy lại (đã xoá, kiểm «còn sót: False»).
- Bước 0 hai phép: Q7 3/3 (a) + (b); LSTM 10/10 xác suất.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bản nháp đầu của phép đối chiếu thống kê in kết luận «dữ liệu cửa sổ đã khác» chỉ vì điểm tổng lệch — sai: vùng · xu hướng · gan khớp 10/10. Sửa nhãn: tách phần dữ liệu (không phụ thuộc trọng số) với điểm tổng; chạy lại trước khi ghi.
- Ảnh chụp «before_local» trong thư mục đồng bộ 26/11 tưởng gần 19/11 — thật ra là trạng thái 02/09; không dùng.
- Lệnh gom tóm tắt Q7 dùng `cd` trong Bash làm đổi thư mục làm việc — đã trả về gốc kho trước các lệnh sau.

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (script đo + tệp kết quả + tài liệu, chỉ ở máy dev).

## 9. Theo dõi tiếp

- **FU-524** (hạn 13/12): đo Q7 lượt 10/12 sau lượt chấm 18:45 ⇒ đủ 5 ngày ⇒ trình anh quyết KW / PHASE 6 / nóng-lạnh (mức thay đổi, không đánh giá có lợi).
- **FU-541** (hạn 13/12) còn: prompt AI MT có khối MN(D) không (dump 10/12 ~16:45, chỉ đọc) · prompt AI MB 19/11 dựng lại khớp băm (cần mã bản 19/11) · meta / xgb / rf MB 19/11 với MT(D) đúng — phải ép cùng trọng số rò FU-506 thì bước 0 mới khớp ⇒ rồi trình anh (a) giữ · (b) tắt phép cộng ở LSTM · (c) gắn nhãn /du-doan.
- **Chờ anh:** FU-539 (hạn 10/12) «FU-539a duyệt sửa» / «FU-539b dựng» · FU-462 (hạn 09/12) «FU-462 không dời» / A / B / C · FU-500 (hạn 09/12) duyệt ảnh khung ④ + nhóm khoá API · FU-531 A/D · FU-538 · FU-540 · FU-523 · FU-533 · FU-537.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 09/12 ~12:00 «Xem dùm anh» (audit MB, phản thực tế 19/11) · 08/12 ~19:16 «… xử lý cho xong đi em …» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | lượt LSTM MB 17:30 ngày 19/11 tính điểm thống kê bằng trọng số MN (giải ngược + chạy lại khớp 10/10); Q7 09/12: KW / PHASE 6 không đổi số | `evidence/doi_chieu_thong_ke_lstm_1911_out.txt` · `evidence/phat_lai_lstm_mb_1911_trong_so_out.txt` · `evidence/kiem_k1_k2_chinh_xac_1911_out.txt` · `evidence/q7_tom_tat_2026-12-09.txt` |
| `DOC_SAID` | V11331 hồ sơ audit MB: «nguyên nhân chưa rõ» — nay đã rõ (FU-506), hồ sơ có mục cập nhật trước / sau. FU-506 (V11221): danh sách ngày bị trọng số MN không có 19/11 — LỆCH NHẸ (danh sách là các ngày đã đo, không phải toàn bộ); ghi thêm ca 19/11 ở FU-541 | `docs/FOLLOW_UP_TRACKER.md` (FU-506 · FU-541) · `chi_thi_0912/AUDIT_MB_0912.md` mục 5 |

TanPhatAI cần làm: ghi V11333 — Q7 lượt 09/12: KW / PHASE 6 không đổi số 3/3; cộng dồn 06 → 09/12 (12 miền-ngày qua bước 0): KW 0/12 · PHASE 6 0/12 · nóng/lạnh combo 7/12, ≥ 1 thẻ FINAL 3/12, số đầu 0/12 (mức thay đổi, chưa được phép kết luận về lợi). FU-541: chạy lại LSTM MB 19/11 lệch là do FU-506 (lượt 17:30 tính điểm thống kê bằng trọng số MN [0,2 · 0,5 · 0,1 · 0,2]) — ép đúng trọng số ⇒ bước 0 khớp 10/10, 93 gốc 0,4929; phản thực tế FINAL 19/11 giữ nguyên (K1 87 · K2 83) với số chính xác; ghi thêm ca 19/11 vào danh sách ngày dính FU-506. Không có mã đi trước tài liệu.
