# FU-539 — Hồ sơ 5 dòng kết quả xổ lệch: từng dòng · tác động rộng · chạy thử sửa/gỡ trên bản chép · thiết kế đối soát D-1 (08/12/2026 chiều)

> Theo bài TanPhatAI owner chuyển 08/12 ~14:05 (nguyên văn: `chi_thi_0812/BAI_TANPHATAI_0812_CHIEU_NGUYEN_VAN.md`). Owner chỉ nói «Xem dùm a» ⇒ đây là
> phần CHUẨN BỊ: **chưa sửa DB máy chủ, chưa cài gì, chưa đổi luồng cào**. Mọi phép dưới đây chỉ ĐỌC máy chủ (DB mode=ro) hoặc chạy trên BẢN CHÉP ở máy dev.
> Phép: `q2/nguon_thu_ba_fu539.py` · `q2/tac_dong_rong_fu539.py` · `q2/thu_sua_go_fu539.py` · `q2/ban_do_doc_ket_qua.py` (đầu ra `*_out.txt` cùng thư mục).

## 0. Tóm tắt

| câu hỏi | trả lời | tầng |
|---|---|---|
| 5 giá trị DB có sai thật không? | 5/5: **ba trang công khai** (minhngoc · xskt · xoso.com.vn) cùng một giá trị, **không trang nào** có giá trị DB; tiêu đề trang đúng đài + đúng ngày. Chưa đối chiếu công bố gốc của công ty xổ số kiến thiết từng tỉnh. | REPORT_PROVEN |
| Sửa 5 dòng có làm đổi gì đang hiển thị / đã lưu? | Trong 5 miền-ngày này: **không** món FINAL nào, **không** số /choi nào (kể cả tiền tính theo số nháy), **không** dòng dự đoán / chấm điểm nào đổi. Chạy thử trên bản chép: chỉ đúng giải lệch đổi, mọi thứ khác băm y nguyên, gỡ về trùng băm gốc (13/13). | REPORT_PROVEN (bản chép) |
| Có gì sẽ còn lệch sau khi sửa? | 6 bảng **chẩn đoán / shadow** giữ **bản chép** đuôi kết quả cũ — sửa bảng gốc không tự sửa chúng. 3 bảng shadow có 11 dòng chấm/tiền phụ thuộc số đổi. Không bảng nào trong số này là đầu vào ra quyết định (đường dự đoán đang đóng băng). | REPORT_PROVEN |
| Dữ liệu học / prompt đã dùng số sai chưa? | Rồi — mọi lượt đọc `lottery_results` sau mỗi ngày sai (122 mô-đun đang chạy có đọc bảng này) đã thấy số sai. Không sửa lại quá khứ được (và không được backfill); sau khi sửa, mọi lượt đọc mới thấy số đúng. | REPORT_PROVEN (bản đồ mã) |
| MB 19/11 chọn 83 có phải do đuôi ĐB MT sai? | **Chưa chứng minh.** MB hay bám đuôi ĐB MT (23/130 ngày = 17,7% so với nền 2,4%). Kết quả MB 19/11 **không có cả 83 lẫn 93** ⇒ nếu MB chọn 93 (đuôi đúng) thì vẫn trượt; chọn số khác thì chưa biết. | REPORT_PROVEN (tần suất) · chưa phát lại |

> ⚠ **ĐÍNH CHÍNH RL-116 — dòng «MB 19/11 chọn 83…» của bảng trên (V11331, 09/12/2026):** đã phát lại PHẢN THỰC TẾ (bước 0 khớp: bộ dựng FINAL + smart-ensemble; chỉ đổi lớp LSTM + smart-ensemble, giữ phiếu meta / xgboost / random-forest và AI): đuôi ĐB Bình Định ĐÚNG (93) ⇒ +0,05 dồn vào 93 · 87 · 08 ⇒ LSTM MB hạng 1 = 87 ⇒ bạch thủ FINAL 87 (không phải 93); bỏ hẳn cơ chế cộng liên miền ⇒ vẫn 83. Cả 83 lẫn 87 không về MB 19/11 (một ngày — dữ kiện, không phải phép đo cách chọn). Chi tiết: `phan_thuc_te_final_mb_1911_out.txt`, V11331 · sổ rút lại (kho riêng) RL-116.

## 1. Từng dòng — hồ sơ 5 bản ghi

| # | ngày · miền · đài | giải | DB (cũ) | đúng | trang đã so | dòng DB ghi lúc | id | số đổi trạng thái lô (S) | số chỉ đổi số nháy (N) | mức tin cậy |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11/10 · MT · Khánh Hòa | Đặc Biệt | 718519 | **158572** | minhngoc · xskt · xoso.com.vn | 17:30:00 | 15762 | — | 19: 2→1 · 72: 1→2 | CAO |
| 2 | 19/11 · MT · Bình Định | Đặc Biệt | 690583 | **690593** | minhngoc · xskt · xoso.com.vn | 17:30:01 | 16017 | 83: 1→0 | 93: 1→2 | CAO |
| 3 | 18/10 · MN · Kiên Giang | Giải ba | 33429 | **33439** | minhngoc · xskt · xoso.com.vn | 16:35:36 | 15806 | 29: 1→0 · 39: 0→1 | — | CAO |
| 4 | 23/10 · MN · Vĩnh Long | Giải tư | 87992 | **87962** | minhngoc · xskt · xoso.com.vn | 16:39:39 | 15837 | 92: 1→0 | 62: 1→2 | CAO |
| 5 | 21/11 · MN · Bình Phước | Giải ba | 09268 | **09269** | minhngoc · xskt · xoso.com.vn | 16:40:40 | 16029 | 69: 0→1 | 68: 3→2 | CAO |

- **Mức tin cậy CAO** = ba trang công khai khác giao diện cùng một giá trị, không trang nào có giá trị DB, tiêu đề trang đúng đài + ngày. **Không** gọi là «nguồn
  chính thức»: cả ba là trang tổng hợp, có thể chung một nguồn gốc. Muốn chắc tuyệt đối: đối chiếu tờ kết quả của công ty XSKT từng tỉnh (chưa làm — mỗi
  công ty một trang, không có đường lưu trữ chuẩn).
- Giá trị cũ đầy đủ (id · prizes_json · tail_db · tail_g8 · created_at) giữ ở `thu_sua_go_fu539_anh_truoc.json` — dùng lại làm ảnh trước khi anh duyệt sửa.
- Bằng chứng trang thứ ba: `nguon_thu_ba_fu539_out.txt` (đường dẫn trang, HTTP 200, số lần thấy giá trị DB = 0 / giá trị đúng = 1 ở cả 5).
- **Kiểm ngày–đài–giải–định dạng** (TanPhatAI nêu): phép so V11324 so TỪNG GIẢI (không chỉ đếm dòng); trang thứ ba kiểm tiêu đề đúng đài + ngày. Ca trang trả
  SAI NGÀY đã gặp: xskt lưu trữ 05/12 trả kết quả 04/12 — chính là nguồn gốc của **8/8** đài-ngày «khớp một nguồn / lệch một nguồn» (đều ngày 05/12), không phải
  lỗi DB. Bộ đối soát D-1 (mục 4b) phải loại trang sai ngày trước khi so.

## 2. Tác động rộng (`tac_dong_rong_fu539_out.txt` — quét 96 bảng có cột ngày + miền trên DB máy chủ, chỉ đọc)

### 2.1 Nơi ra quyết định / hiển thị — không đổi

| nơi | tính theo | kết quả trong 5 miền-ngày |
|---|---|---|
| bundle FINAL (bạch thủ · lô 2 · lô 3 · xiên 2 · xiên 3) | có/không + số nháy (tiền) | 0 món chứa số thuộc S hay N; chấm lại bằng bộ dò độc lập trên dữ liệu ĐÃ SỬA = trạng thái đang lưu |
| /choi (lịch sử ✓/✗ + tiền theo số nháy) | có/không + số nháy | số /choi: 11/10 MT [24, 91] · 18/10 MN [79] · 23/10 MN [69] · 19/11 MT [97, 27] · 21/11 MN [16] — 0 số thuộc S hay N; chạy hàm thật `compute_view` trên bản chép trước/sau sửa: y nguyên |
| `predictions` · `model_daily_eval` | `hit_count` = số lượng số trúng (`database.py:1052`), không theo nháy | 0 dòng có số thuộc S; số thuộc N vẫn «có» nên cờ trúng không đổi |

### 2.2 Bảng chẩn đoán / shadow — sẽ còn bản chép cũ sau khi sửa

| loại | bảng | số chỗ |
|---|---|---|
| giữ **bản chép đuôi kết quả** (một ô chứa gần đủ đuôi của miền-ngày) | `candidate_drop_stage_daily.actual_full_tails_json` · `output_policy_replay_daily.actual_tails_json` · `shadow_results.actual_tails_json` · `shadow_daily_comparison.actual_tail` · `strongest_vs_final_conversion_daily.actual_full_tails_json` · `experimental_preview_shadow.prior_region_context_json` | 27 ô-bảng × miền-ngày (5 miền-ngày; bảng `experimental_preview_shadow` chỉ 2 ngày MT) |
| dòng có số ứng viên thuộc S (cờ trúng lưu trong dòng có thể sai) | `ma_doi_chung_shadow` (4 dòng) · `v94_cross_region_spillover_aware_shadow` (1 dòng) | 5 dòng |
| dòng có số ứng viên thuộc N ở bảng có cột nháy/tiền | `output_final_lab_shadow` (2) · `v10789_selector_shadow` (4) | 6 dòng |
| tổng hợp nháy toàn miền-ngày, không lưu số ứng viên | `edge_gate_daily` (`he_nhay_pct` · `bua_nhay_pct`) | phép này không dò được — bảng chẩn đoán |

- Phép lọc «bản chép» bắt nhầm **`predictions.analysis_text`** (3 ô): đó là văn bản phân tích của model viết TRƯỚC giờ xổ, chứa nhiều số nên trùng ngưỡng —
  **không** phải bản chép kết quả (RM-09: phân loại, không đếm thô). Tổng 30 ô-bảng ở đầu ra = 27 bản chép thật + 3 bắt nhầm.
- Đề xuất: **để nguyên** các bảng chẩn đoán làm lịch sử, ghi trong sổ đính chính rằng chúng chứa giá trị cũ; **không** chạy lại bộ dựng của các lane cũ cho
  các ngày đó (nhiều lane đã dừng — chạy lại là tạo dữ liệu mới gắn nhãn ngày cũ).

### 2.3 Dữ liệu học · đặc trưng · prompt — đã thấy số sai, không sửa ngược được

- Bản đồ điểm đọc (`ban_do_doc_ket_qua_out.txt`): bao đóng import của `main.py` + `scheduler.py` + các tệp crontab gọi = mã đang chạy; **122 mô-đun / 461 dòng**
  nhắc `lottery_results` — gồm dựng đặc trưng ML, khối dữ liệu prompt AI (`gpt_analyzer.create_analysis_prompt` · `_get_region_full_tails`), combo-super,
  bộ lọc 2 số cuối, chấm tiền, bảng tiền, /choi, và nhiều lane shadow.
- Hệ quả: các lượt dự đoán / học lại sau mỗi ngày sai đã đọc số sai (2–3 số lệch ±1 nháy trong các cửa sổ tần suất; riêng MB cùng ngày đọc đuôi ĐB MT).
  **Không** sửa lại dự đoán đã chốt, **không** backfill. Sau khi sửa, mọi lượt đọc mới thấy số đúng; ML học lại theo lịch tuần.
- Prompt đã gửi chỉ lưu BĂM trong vết ⇒ muốn xem đúng nguyên văn prompt MB 19/11 có chứa «83» không: dựng lại prompt khớp băm (cách đã làm ở `dump_khop_bam.py`)
  — chưa làm, làm được nếu anh cần.

### 2.4 Miền Bắc 19/11 (FU-494: lượt 17:30 MB cộng điểm cho đuôi ĐB miền Trung)

| điều đo được | giá trị |
|---|---|
| dòng Bình Định (ĐB sai, đuôi 83) ghi lúc | 17:30:01 |
| bundle MB ghi lúc | 17:31:21 (sau 80 giây) — bạch thủ 83, lô 2 [83, 45] — LOSE / LOSE |
| đuôi ĐB MT cùng ngày (DB) | Bình Định 83 (sai, đúng 93) · Quảng Bình 87 · Quảng Trị 08 |
| bạch thủ MB ∈ đuôi ĐB các đài MT cùng ngày, 31/07 → 07/12 | **23/130 ngày (17,7%)**; nền chọn ngẫu nhiên 1 − 0,99^2,42 = **2,4%** (RM-18); 13/23 ngày trùng rơi vào 17/11 → 03/12 |
| MB 19/11 có 83 / có 93 | **0 / 0 nháy** |

⇒ Khả năng cao 83 đến từ đuôi sai, nhưng **chưa chứng minh**. Nếu MB chọn 93 (đuôi đúng) thì **vẫn trượt**. Muốn chắc phải PHÁT LẠI lượt 17:30 MB trên bản
chép với đuôi đúng — kết quả mang nhãn **phản thực tế**, không thay lịch sử đã công bố. Chưa làm (cần môi trường ML trên bản chép).

> ⚠ **ĐÍNH CHÍNH RL-116 — câu «Khả năng cao 83 đến từ đuôi sai» ngay trên chỉ đúng một nửa (V11331, 09/12/2026):** 83 KHÔNG do đuôi sai tạo ra — xác suất GỐC của 83 trong LSTM là 0,5245 (lưu 0,5745 trừ 0,05), vẫn đứng hạng 1 khi không cộng; đuôi sai làm 83 GIỮ hạng 1 và chặn 87 (đuôi ĐB Quảng Bình, gốc 0,4997) vượt lên. Phản thực tế: đuôi đúng ⇒ bạch thủ 87; không cộng ⇒ 83; cả hai không về. Điều chắc hơn: dù dữ liệu đúng hay sai, cơ chế cộng +0,05 đẩy bạch thủ MB về một đuôi ĐB MT (FU-494). Chi tiết: `phan_thuc_te_final_mb_1911_out.txt`, V11331 · sổ rút lại (kho riêng) RL-116.

## 3. Chạy thử sửa rồi gỡ về trên bản chép (`thu_sua_go_fu539_out.txt` — 13/13 ĐẠT)

| phép | kết quả |
|---|---|
| T0 · T1 | mã dùng thử trùng sha máy chủ 5/5 · 5 dòng của bản chép (ảnh chụp 08/12 06:35) TRÙNG DB máy chủ từng trường |
| T4 sửa | qua **đúng hàm ghi đang phục vụ** `database.save_lottery_result`, có **chốt**: đọc lại dòng hiện tại, khác giá trị cũ đã duyệt ⇒ không ghi dòng nào |
| T5a | mỗi dòng chỉ đổi đúng giải lệch (+ `tail_db` với 2 giải ĐB: 19→72 · 83→93); chuỗi JSON giữ định dạng cũ |
| T5b · T5c | 16.030 dòng kết quả khác + `predictions` · `final_bundles` · `model_daily_eval` băm y nguyên |
| T5d · T5e | /choi 5 miền-ngày y nguyên · chấm lại FINAL trên dữ liệu đã sửa = trạng thái đang lưu |
| T6 gỡ về | trả 5 dòng từ ảnh trước (giữ id + giờ ghi gốc) ⇒ băm `lottery_results` **trùng** trước khi sửa |
| T7 thử chặn | dòng bị đổi trước khi sửa ⇒ chốt dừng, 0 dòng ghi · ảnh trước hỏng 1 ký tự ⇒ phép so băm báo lệch |

Hệ quả cần anh biết: hàm ghi là «INSERT OR REPLACE» ⇒ 5 dòng sửa nhận **id mới** và **giờ ghi = lúc sửa** (giờ ghi gốc chỉ còn trong ảnh trước). Bộ đếm id tự
tăng nhảy 5 số, gỡ về không lùi bộ đếm (vô hại). Cách thay thế — UPDATE tại chỗ giữ id + giờ ghi — chưa chạy thử; em khuyến nghị đúng hàm ghi + chốt + ảnh trước.

## 4. Đề xuất — chờ anh quyết (dữ liệu chính thức: agent không tự sửa)

### (a) Sửa 5 dòng — phiếu cài riêng, sau 18:45

| mục phiếu | nội dung dự kiến |
|---|---|
| 1 Quyền | chỉ ghi 5 dòng `lottery_results` (khoá ngày · miền · đài); không đổi mã; không đụng FINAL / predictions / model_daily_eval / bảng chẩn đoán |
| 2 Giờ | sau 18:45 và sau khi lượt đánh giá model tối xong; tránh phút :04–:06 và 19:58–20:30 |
| 3 Phép kiểm riêng | T5a–T5e chạy lại trên DB máy chủ (chỉ đọc) sau khi sửa + đối chiếu lại ba trang công khai |
| 4 Điểm dừng | chốt thấy dòng khác giá trị cũ ⇒ dừng; số dòng đổi ≠ 5 hoặc băm dòng khác đổi ⇒ gỡ ngay |
| 5 Gỡ về | ảnh trước `thu_sua_go_fu539_anh_truoc.json` + lệnh trả id + giờ ghi gốc — đã chạy thử (T6 · T7b) |
| 6 Kiểm sau cài | đọc DB máy chủ: 5 dòng mới đúng giá trị; route /choi thật 5 miền-ngày không đổi; bảng 4 khoá (trừ `lottery_results` 5 dòng) băm y nguyên |

Kèm **sổ đính chính** (giá trị cũ → mới · 3 trang · lý do · mã QD · giờ sửa) — dạng tệp trong kho, không thêm bảng DB. Muốn /choi hiện vết đính chính thì
thuộc FU-538 (cần ảnh duyệt riêng).

### (b) Đối soát D-1 chỉ cảnh báo — thiết kế (chưa dựng)

- **Giờ chạy:** mỗi sáng sau 06:30 cho ngày D-1, cả ba miền; tránh phút :04–:06.
- **Mỗi nguồn trước khi so phải qua 3 cửa** (loại nguồn, không loại đài): ① trang đúng NGÀY D-1 (đọc ngày in trên trang, không tin nhãn bộ phân tích) ·
  ② tên đài ∈ bộ đài theo lịch thứ (bảng 21 ô) · ③ đủ giải + đúng định dạng (MN/MT 9 giải 18 số · MB 8 giải 27 số; độ dài chữ số từng giải).
- **Nhãn từng đài-ngày** (chỉ KHỚP mới là sạch):

| nhãn | điều kiện |
|---|---|
| `KHOP` | ≥ 2 nguồn hợp lệ, tất cả trùng DB từng giải |
| `KHOP_MOT_NGUON` | đúng 1 nguồn hợp lệ, trùng DB — **chưa kiểm đủ**, không coi là sạch |
| `LECH` | các nguồn hợp lệ trùng nhau nhưng khác DB ⇒ cảnh báo, nêu giải + hai giá trị |
| `NGUON_BAT_DONG` | các nguồn hợp lệ khác nhau ⇒ chưa kết luận, cảnh báo |
| `SAI_NGAY_DAI` | nguồn trả ngày / đài khác ⇒ loại nguồn đó (ghi rõ), không tính là khớp |
| `THIEU_NGUON` · `KHONG_KIEM_DUOC` | không nguồn hợp lệ / lỗi tải ⇒ hiện «chưa kiểm được», **không** coi là sạch |

- **Không** sửa DB kết quả, **không** đổi cờ dò. Đầu ra: cảnh báo + bảng/panel theo §52 (bảng chẩn đoán + panel /monitoring) — đây là việc mới chạy hằng ngày ⇒
  cần anh duyệt + phiếu cài. Thử chặn trước khi cài: trang giả sai ngày / thiếu giải / lệch một số ⇒ đúng nhãn.
- Nếu đã có từ tháng 10: cả 5 dòng sai sẽ được báo ngay sáng hôm sau.

### (c) Cào lại lần hai — phương án riêng, CHƯA làm, chưa đề nghị duyệt

Rủi ro phải thiết kế trước: hoãn đặt cờ dò ⇒ /choi chờ lâu hơn; MT xác nhận muộn ⇒ lượt 17:30 MB (đọc đuôi ĐB MT, mục 2.4) đổi đầu vào; hai trang có thể chung
nguồn gốc nên «khớp» chưa chắc độc lập; hai nguồn bất đồng hoặc cùng chậm thì làm gì. Em đề nghị chờ (b) chạy một thời gian để biết lỗi lần cào đầu xảy ra
thường tới đâu rồi mới quyết (c).

## 5. Vì sao sai — giả thuyết, CHƯA chứng minh

Bốn trên năm giá trị sai chỉ lệch MỘT chữ số (33429/33439 · 87992/87962 · 09268/09269 · 690583/690593); Khánh Hòa sai hẳn. Cả năm dòng ghi đúng lúc lịch cào
(MN 16:35–16:40 · MT 17:30) và không đọc lại ⇒ phù hợp với việc đọc trang TRỰC TIẾP khi số còn đang quay / chưa đính chính. Không chứng minh được vì không lưu
trang gốc lúc cào; bộ đối soát (b) sẽ cho biết tần suất từ nay.
