# Audit đường MB đầu-cuối — PHẦN 1 (09/12/2026, V11331) — chỉ đọc · phản thực tế có nhãn · không chấm model

> Theo bài TanPhatAI owner chuyển 09/12 ~12:00 (*«MB: audit đầu-cuối dữ liệu MT → model/prompt → guard/strength → combo → FINAL; kiểm riêng ca 19/11 nếu
> tái lập được. Báo điều đã chứng minh, chưa chứng minh và giới hạn. Không kết luận “MB không có lỗi” chỉ từ các phép đã chạy; không tự bỏ lớp có thể hữu
> ích.»*). Mọi phép dưới đây: DB máy chủ chỉ đọc hoặc bản chép (ảnh chụp đồng bộ 09/12 12:27); một lượt suy luận LSTM chạy lại trên máy chủ trong thư mục
> tạm (chỉ đọc). **Không đổi gì đang chạy, không đổi cách chọn số, không chấm trúng/trượt của model (QD-085 G1).** Không gọi AI.

## 0. Ba câu ngắn

1. **Đường MB CÓ một cơ chế riêng chưa xử lý:** sau khi MT về, lượt chạy lại 17:30 lấy đuôi giải ĐB các đài MT cùng ngày và **cộng thẳng +0,05** vào xác suất
   LSTM MB. Phép cộng đó **đổi số hạng 1 của LSTM MB 127/130 ngày** (01/08 → 08/12); hạng 1 LSTM lượt 17:30 là một đuôi ĐB MT **130/130 ngày**; bạch thủ
   FINAL MB là đúng con số do phép cộng đẩy lên **16/130 ngày**, là một đuôi ĐB MT **23/130 ngày**.
2. **Ca 19/11 — phản thực tế (bước 0 khớp):** dữ liệu MT sai (Bình Định 83, đúng 93) **có đổi** bạch thủ FINAL MB: đuôi đúng ⇒ **87**, thật ⇒ **83**. Nhưng 83
   **không do đuôi sai tạo ra** — 83 là hạng 1 gốc của LSTM; bỏ hẳn phép cộng thì vẫn 83. Cả 83 lẫn 87 không về ngày đó.
3. **Điều này không nói MB «chọn kém hơn»:** nếu kết quả xổ ngẫu nhiên đều (V11212 không bác được), đổi cách chọn không đổi kỳ vọng. Cái cơ chế này làm là
   **kéo phiếu MB về chép đuôi ĐB MT** và **mang lỗi dữ liệu MT sang MB** — vấn đề toàn vẹn và minh bạch, không phải vấn đề tỉ lệ trúng.

## 1. Bản đồ đường MB — từng lớp

| # | lớp | mã | điều đã CHỨNG MINH | CHƯA chứng minh / giới hạn |
|---|---|---|---|---|
| 1 | dữ liệu MT → MB | `scheduler.py` khối «V6.8 FRESH DATA WIRING» (đọc `tail_db` các đài MT ngày D) | nhật ký 19/11: 17:30:01 Bình Định ghi (ĐB sai) → 17:30:15 «Fresh tails: ['83', '87', '08']» — 14 giây sau | — |
| 2 | LSTM MB | `lstm_predict.py` «CROSS_BOOST = 0.05» (cộng sau sigmoid) | đổi hạng 1: 127/130 ngày; hạng 1 lượt 17:30 = đuôi ĐB MT: 130/130 (`anh_huong_cong_lien_mien_mb_out.txt` — tính thẳng từ xác suất đã lưu) | chạy lại suy luận 19/11 trên máy chủ CHƯA khớp tuyệt đối lượt thật (lệch ≤ 0,0046 / số) dù mã = bản máy chủ giữ trước V11222 (sha trùng), model = bản chụp trước học lại 22/11 (val_loss trùng 16 chữ số), dữ liệu MB 30 ngày trùng từ 26/11 — nguyên nhân chưa rõ (RM-11: không dùng bản chạy lại làm căn cứ, chỉ làm ước lượng) |
| 3 | meta · xgboost · random-forest | `meta_predict` / `ml_predict` với `include_same_day_cross` (FU-494, đọc mã V11287) | học đặc trưng liên miền MT tới D-1; lượt chốt nạp MT(D) | tác động lên số chọn chưa đo; 19/11: 83 không nằm trong top-5 của ba model này |
| 4 | smart-ensemble (meta + lstm) · smart-ml (xgb + rf) | gộp theo WR (`p3_chung.gop_smart` = bản sao `scheduler.py`) | 19/11: dựng lại khớp 10/10 thứ hạng đã lưu; smart-ensemble lấy hạng 1 của LSTM (WR LSTM 32,1% > meta 21,4%) | — |
| 5 | AI MB (3 model) | `gpt_analyzer.py` khối «Miền cùng ngày trước target (prior-region tails)» | prompt MB có đuôi MN(D) + MT(D) theo thiết kế | chưa dựng lại prompt 19/11 khớp băm (làm được — `fu525/dump_khop_bam.py`); gemini 17:31 chọn [27, 83] — chưa biết do khối MT(D) hay không; không gọi lại AI |
| 6 | guard / strength | Q11 đợt 1 (V11326): cắt trần strength MB chạy thật, có vết `strength_truoc_tran_mb` | đã cài + chạy thật 3 miền | tác động riêng lên FINAL MB chưa đo trong audit này (Q12 chỉ đo biên đồng loạt) |
| 7 | Knowledge Weights | V11327 (Q7) | MB KHÔNG áp KW | — |
| 8 | nóng / lạnh | V11327 (Q7) | 08/12: tắt nóng/lạnh ⇒ combo MB 75-55 → 55-27 ⇒ FINAL MB đổi lô 2 + xiên 2 | một ngày — chưa được phép kết luận (RM-04); đo tiếp FU-524 |
| 9 | combo-super | từ V11222 chỉ gộp câu trả lời đã lưu; 19/11 (trước V11222) tự chạy lại LSTM KHÔNG cộng | 19/11: danh sách không cộng [83, 99, 53, …] = hạng gốc tính từ số lưu | — |
| 10 | FINAL | `main.py` bảng điểm (bản sao `p3_chung.dung_bang` · `the_final`) | 19/11: dựng lại khớp điểm top-10 + 5 thẻ; bạch thủ = hạng 1 bảng điểm | — |

## 2. Ca 19/11 — phản thực tế (`phan_thuc_te_final_mb_1911_out.txt`)

**Nhãn: PHẢN THỰC TẾ — không thay lịch sử đã công bố, không sửa bundle / dự đoán đã lưu.** Bước 0: bộ dựng FINAL ra đúng điểm top-10 + 5 thẻ đã lưu; smart-ensemble
dựng lại đúng 10 thứ hạng đã lưu. Danh sách LSTM phản thực tế dựng THẲNG từ xác suất đã lưu (phép cộng là cộng sau sigmoid): gốc 83 = 0,5245 · 87 = 0,4997 · 08 = 0,4949.
Giữ nguyên phiếu meta / xgboost / random-forest (cũng nạp MT(D) — chưa phát lại) và phiếu AI (không gọi lại AI).

| kịch bản | phiếu LSTM | phiếu smart-ensemble | bạch thủ | lô 2 | xiên 2 | xiên 3 | 3 càng |
|---|---|---|---|---|---|---|---|
| K0 thật (đuôi Bình Định SAI 83) | 83 · 87 | 83 · 32 | **83** | 83 · 45 | 83 · 45 | 83 · 45 · 32 | 583 |
| K1 đuôi ĐÚNG 93 | 87 · 08 | 87 · 32 | **87** | 87 · 45 | 87 · 45 | 87 · 45 · 32 | 687 |
| K2 bỏ phép cộng liên miền | 83 · 99 | 83 · 32 | **83** | 83 · 45 | 83 · 45 | 83 · 45 · 32 | 583 |

- Gốc của 93 không được lưu: ước lượng 0,4886 từ bản chạy lại (chưa khớp tuyệt đối); kết luận K1 (hạng 1 = 87) **đứng vững** qua cả dải lệch đo được (±0,0046).
- Một ngày, một dữ kiện: 83 · 87 đều không về MB 19/11 — **không** dùng làm phép đo cách chọn.
- Rút lại câu cũ: hồ sơ FU-539 §2.4 «Khả năng cao 83 đến từ đuôi sai» — **RL-116** (chỉ đúng một nửa).

## 3. Điều đã chứng minh · chưa chứng minh · giới hạn

| | nội dung |
|---|---|
| **ĐÃ CHỨNG MINH** | cơ chế cộng +0,05 ở LSTM MB (mã + nhật ký); đổi hạng 1 LSTM 127/130 ngày; bạch thủ FINAL = số do phép cộng đẩy lên 16/130 ngày; 19/11: dữ liệu MT sai đổi bạch thủ 87 → 83 (ở lớp LSTM + smart-ensemble, các phiếu khác giữ như lưu) |
| **CHƯA CHỨNG MINH** | tác động của dữ liệu MT(D) qua meta / xgb / rf và qua prompt AI; vì sao chạy lại LSTM 19/11 lệch ≤ 0,0046; MT có cùng cơ chế với đuôi MN(D) không (lượt `rerun_post_mn` — mã dùng chung) |
| **GIỚI HẠN** | không chấm model / không so tỉ lệ trúng (QD-085 G1); một ngày phản thực tế không nói gì về hiệu quả; dưới giả định xổ ngẫu nhiên đều (V11212 không bác được), đổi cách chọn không đổi kỳ vọng — đây là chuyện toàn vẹn dữ liệu và minh bạch |

## 4. Việc tiếp (FU-541 · hạn 13/12 — cùng hạn FU-494)

1. Dựng lại prompt AI MB 19/11 khớp băm (`dump_khop_bam.py`) ⇒ xem khối MT(D) có chứa «83» và vị trí trong prompt.
2. Phát lại meta / xgb / rf MB 19/11 với MT(D) đúng trên bản chép (cần bản chép DB đã sửa 1 dòng — máy chủ /tmp, chỉ đọc DB gốc).
3. Đo cơ chế cộng ở MT (đuôi MN(D)) giống mục 2 — cùng mã.
4. Tìm nguyên nhân bản chạy lại LSTM lệch ≤ 0,0046 (nếu tìm được ⇒ bước 0 khớp tuyệt đối).
5. Sau đủ 1–4: trình anh ba lựa chọn — (a) giữ như nay · (b) tắt phép cộng liên miền ở LSTM (đổi số ⇒ phiếu cài + mã QD, sau 18:45) · (c) giữ nhưng gắn nhãn
   rõ trên /du-doan «phiếu LSTM MB lượt 17:30 = đuôi ĐB MT cộng 0,05» (giao diện ⇒ ảnh duyệt trước, QD-086 C4). **Không đổi gì trước khi anh chọn.**

## 5. Cập nhật tối 09/12 (V11332 · V11333) — mục 3 và mục 4 đã có câu trả lời

| chỗ trong hồ sơ | TRƯỚC (V11331, giữ nguyên ở trên) | SAU | phiên bản · kiểm |
|---|---|---|---|
| mục 4 việc tiếp · bảng mục 1 dòng 2 «nguyên nhân chưa rõ» | chạy lại LSTM 19/11 lệch ≤ 0,0046, nguyên nhân chưa rõ | **đã tìm ra — FU-506** (đã sửa 02/12, V11222): lượt 17:30 ngày 19/11 tính điểm thống kê bằng trọng số học được của **MN** [0,2 · 0,5 · 0,1 · 0,2] (lưu 13/09, không đổi tới nay) thay vì mặc định [0,35 · 0,25 · 0,2 · 0,2] — do backtest trọng số cài tạm hàm tính điểm cho cả tiến trình. Giải ngược từ 10 điểm đã lưu tái lập đủ 10 điểm + `stat_only_top`; vùng · xu hướng · gan khớp 10/10 ⇒ dữ liệu cửa sổ trùng. Chạy lại có ép đúng trọng số đó ⇒ **bước 0 khớp 10/10** | V11333 · `doi_chieu_thong_ke_lstm_1911_out.txt` · `phat_lai_lstm_mb_1911_trong_so_out.txt` |
| mục 2 «gốc của 93 ước lượng 0,4886 ± 0,0046» | ước lượng | **0,4929 chính xác** (nằm trong dải đã nêu); danh sách LSTM K1 · K2 của phép phản thực tế FINAL TRÙNG bản chạy lại chính xác ⇒ thẻ FINAL K0 83 · K1 87 · K2 83 **giữ nguyên** | V11333 · `kiem_k1_k2_chinh_xac_1911_out.txt` |
| mục 3 việc tiếp · bảng mục 3 «MT có cùng cơ chế với đuôi MN(D) không» | chưa đo | **không** — LSTM MT · MN 0/130 ngày có danh sách cộng (130/130 dòng `auto_daily`); nhánh chạy lại MT sau MN tắt từ V10766; nhánh chạy lại MN chỉ khi bấm dự đoán tay. Prompt AI MT có khối MN(D) hay không: **chưa đo** (dump hàm đang phục vụ 10/12 ~16:45, trước kết quả MT) | V11332 · `anh_huong_cong_lien_mien_mt_out.txt` · `_mn_out.txt` |

Đã loại trước khi tìm ra (V11333, chỉ đọc): dòng MB 30 ngày cửa sổ không bị ghi lại sau lượt thật (0 dòng `created_at` sau 19/11 17:30:19, mỗi ngày đúng 1 dòng) ·
torch 2.11.0 + numpy 2.2.6 cài 18/04/2026 · mã LSTM bản 19/11 không có bộ nhớ đệm, tắt dropout khi dự đoán · các hàm thống kê không đọc giờ thật.
Còn lại của FU-541: mục 1 (prompt AI MB 19/11 khớp băm) · mục 2 (meta / xgb / rf với MT(D) đúng — phải ép cùng trọng số rò FU-506 thì bước 0 mới khớp).

## 6. Cập nhật tối 09/12 (V11334) — mục 2 đã đo; mục 1 có bằng chứng gián tiếp, prompt khớp băm vẫn chưa làm

| chỗ trong hồ sơ | TRƯỚC (giữ nguyên ở trên) | SAU | phiên bản · kiểm |
|---|---|---|---|
| bảng mục 1 dòng 3 (meta · xgboost · random-forest) «tác động lên số chọn chưa đo» | chưa đo | **19/11 đã đo — không đổi phiếu.** Ba dòng 17:30:19 có vết `include_same_day_cross=True` + `fresh_cross_tails_sample ['83', '87', '08']` (mã 3770ef7 chỉ ghi vết này khi bật) ⇒ có đọc MT(D). Cũng dính **FU-506**: điểm thống kê tính bằng trọng số MN (giải ngược: chỉ giả thuyết «rò MN» khớp đủ 3 model, 0/6 chỗ lệch mỗi model). Phát lại trên máy chủ (mã 3770ef7 toàn bộ `web/backend` · model bản chụp 20261122 trước học lại · ép trọng số MN · bản chép DB bỏ dòng sau lượt thật): **bước 0 trùng 3/3** (số + xác suất 4 chữ số); sửa Bình Định đúng 93 ⇒ **không model nào đổi**, xác suất trùng. Lý do: đặc trưng `cross_region_momentum` (nặng nhất ở meta 15,2 và random-forest 11,9) tính cho từng ứng viên; 20 ứng viên = top-20 thống kê MB, **83 và 93 đều không có** ⇒ đổi 83 → 93 không chạm ứng viên nào. Một ngày — ngày khác nếu đuôi sai nằm trong ứng viên thì có thể khác | V11334 · `doi_chieu_thong_ke_ml_1911_out.txt` · `phat_lai_ml_mb_1911_out.txt` · `vet_ml_ai_mb_1911_out.txt` |
| bảng mục 1 dòng 5 (AI MB) «gemini chọn [27, 83] — chưa biết do khối MT(D) hay không» | chưa biết | **Prompt 17:31 có ĐB Bình Định SAI** — bằng chứng gián tiếp: glm-5.1 chép lại khối «Bình Định: DB=83, G8=66, G7=38, G5=00, G1=54, G2=76» + Quảng Bình + Bình Thuận, **khớp giải đã lưu 12/12 giá trị** (model không thể tự biết các giải này). Lời model về 83: glm-5.1 loại 83 («PARTIAL_SPENT ở MT(D) hôm nay, dù là Python #1 (score 19)») — glm bị loại theo chất lượng, không bỏ phiếu; gemini-2.5-flash giữ 83 làm số thứ hai, một trong ba lý do là «Xuất hiện ở Giải ĐB của MN(D) Bình Thuận và MT(D) Bình Định» (ở Bình Thuận 83 là giải 8, không phải ĐB); gpt-oss-120b để 83 ngoài («High‑score tail in MB statistics, but no direct source/prize evidence»), không nhắc MT(D). **Độ nhạy:** bỏ số 83 khỏi phiếu gemini ⇒ thẻ thật K0 và thẻ K3 đều **không đổi**. Không gọi lại AI ⇒ không biết AI chọn gì với dữ liệu đúng. **Chưa giải thích:** theo mã 3770ef7, 83 với dữ liệu đã lưu = FULL_SPENT (MN + MT), với dữ liệu đúng = PARTIAL_SPENT (chỉ MN) — hai AI lại viết «PARTIAL_SPENT»; cần dựng lại prompt khớp băm | V11334 · `trich_ai_mb_1911_out.txt` · `phan_thuc_te_final_mb_1911_k3_out.txt` · `vet_ml_ai_mb_1911_out.txt` |
| mục 2 «Giữ nguyên phiếu meta / xgboost / random-forest (cũng nạp MT(D) — chưa phát lại)» | K1 chỉ đổi lớp LSTM | **K3 — LSTM + ML cùng theo đuôi đúng** (AI · combo-super · luật V6.5 giữ như lưu): bước 0 khớp (bộ dựng · smart-ensemble 10/10 · smart-ml 7/7 · phiếu ML); phiếu ML không đổi ⇒ thẻ K3 = K1: bạch thủ **87** · lô 2 87 · 45 · xiên 3 87 · 45 · 32 · 3 càng 687. Thẻ thật đổi khi CHỈ đổi phiếu LSTM + smart-ensemble | V11334 · `phan_thuc_te_final_mb_1911_k3_out.txt` |
| mục 3 «CHƯA CHỨNG MINH: tác động của dữ liệu MT(D) qua meta / xgb / rf và qua prompt AI» | chưa chứng minh | meta / xgb / rf 19/11: **đã đo — không đổi**. Prompt AI: **có giá trị sai** (lời model, khớp 12/12); AI chọn gì với dữ liệu đúng: **không đo được** (cấm gọi AI). Phiếu AI không quyết định thẻ thật ngày đó (độ nhạy) | V11334 |

Còn lại của FU-541: prompt AI MB 19/11 dựng lại khớp băm (kèm câu «PARTIAL_SPENT» / điểm «Python 19») · prompt AI MT có khối MN(D) không (dump 10/12 ~16:45, chỉ đọc)
⇒ trình anh (a) giữ · (b) tắt phép cộng liên miền ở LSTM · (c) gắn nhãn trên /du-doan. **Không đổi gì trước khi anh chọn.**
