# BẢNG QUYẾT ĐỊNH Q1–Q7 — GIỮ / SỬA / CÁCH LY (06/12/2026)

> Theo chuẩn đo TanPhatAI đề xuất (owner chuyển 06/12 ~13:35): mỗi câu ghi phương án · đổi gì · tác động FINAL **đã đo** · đường ảnh hưởng ngoài
> combo · giới hạn mẫu · gỡ về · ai quyết. Nguồn số: `docs/phien_20261206/phat_lai/TAC_DONG_FINAL.md` (V11291, phát lại trên bản chép, bước 0 tái tạo
> FINAL 90/90) · V11293 (Q7) · V11294 (Q12) · bản đồ `BAN_DO_DAU_CUOI.md` mục 5.
>
> **Đọc số thế nào:** «đổi» = số miền-ngày mà ít nhất thẻ đó khác FINAL đã công bố (BT, 3 càng theo giá trị; lô 2, xiên theo tập). Tất cả là
> **phát lại** (REPORT_PROVEN), không phải lượt thật; **không chấm trúng/trượt** và **không dùng để chọn phương án theo kết quả xổ** (QD-085 G1 —
> kiểm nguồn 7 năm không thấy quy luật khai thác). Câu hỏi là **tính đúng / nghĩa đúng**; số đổi chỉ cho biết quyết xong thì số công bố xê dịch bao nhiêu.
> Nhiều phép đo trên cùng 90 miền-ngày **không** phải nhiều lần kiểm độc lập.
>
> **Ai quyết:** mọi phương án đổi số official cần mã QD của anh + phiếu cài 6 mục (PRJ-INSTALL-CHECKLIST-001) + cài sau 18:45 (QD-086 C7) + kiểm sống.

## Q1 · LSTM MB cộng tay +0,05 cho đuôi ĐB MT hôm nay (lớp 1.06)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| **giữ** | không | — | phiếu mang tên LSTM thực chất là luật tay: 13/14 ngày cả hai số LSTM MB = đuôi ĐB MT(D) |
| **sửa (khuyến nghị a): bỏ phần cộng** | LSTM MB trả số của chính mô hình | BT **0–1/4** · lô 2 1/4 · ≥ 1 thẻ 3/4 (02–05/12) | **n = 4 — chưa được phép kết luận** (RM-04); 26 ngày tham khảo không qua bước 0 |
| giữ nhưng đổi tên | ghi «luật tay đuôi ĐB MT(D)» trong mô tả FINAL | 0 | — |
| **(c) tách tín hiệu [bổ sung V11297 — theo TanPhatAI]** | LSTM MB trả số của chính mô hình; đuôi ĐB MT(D) ghi thành một tín hiệu RIÊNG có tên (vết + bảng đo) để còn đo được giá trị — không trộn vào xác suất LSTM | phiếu LSTM như (a) | giữ khả năng kiểm tín hiệu; cần thêm chỗ ghi |

Đường ngoài combo: phiếu LSTM MB vào FINAL trực tiếp (1/10 phiếu) + smart-ensemble khi LSTM được chọn + combo khi LSTM lọt top-3. Gỡ về: `lstm_predict.py` bản trước + restart, so PID.

## Q2 · 3 ML MB học với MT < D nhưng chốt với MT ≤ D (lớp 1.04)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| giữ | không — đặc trưng lúc chốt khác nghĩa lúc học | — | meta đổi số 8/14 · xgb 9/14 · rf 8/14 ngày so với lúc chưa có MT(D) |
| **sửa phía học (khuyến nghị)** | lượt học MB dựng đặc trưng chéo với MT ≤ D | **chưa đo** — cần học lại trên bản chép rồi suy luận lại | số chỉ đổi từ lượt sau học |
| sửa phía chốt (hướng ngược) | chốt bằng MT tới D−1 — bỏ kênh cùng ngày QD-092 (1) giữ | BT 0/4 (1/4 tuỳ khoá băm) · lô 2 2/4 | n = 4 |

**Điều kiện 1 (giờ MT về hệ thống) — ĐẠT 90/90 ngày (07/09–05/12) ở mức giờ ghi dòng** [bổ sung V11296: đủ đài theo lịch từng thứ · đủ 18 giải mỗi đài · mọi dòng MN/MT ngày D ghi trước lượt ML MB — `docs/phien_20261206/q2/du_dai_mt.py` 90/90; bảng chỉ ghi bằng INSERT OR REPLACE nên created_at là giờ ghi cuối]: lượt ML MB `rerun_post_mt` luôn chạy SAU khi MT ghi xong (trung bình 20 giây, tối đa
42 giây), xong trước hạn 17:58 cả 90 ngày; MT ghi xong muộn nhất 17:35 (`docs/phien_20261206/q2/gio_mt_ve.py`). Còn 3 điều kiện (cùng định nghĩa học/chốt ·
không rò · so theo thời gian trên tập chưa dùng để chọn) — kiểm trong lượt học lại trên bản chép. Gỡ về: cờ `meta_data_collector.py:594-597` + checkpoint
`pre_retrain` + restart.

## Q3 · smart-* chọn 2 số theo thứ tự băm (lớp 1.26 · FU-530)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| giữ | không — số FINAL phụ thuộc lần khởi động lại | so giữa các khoá băm: **≥ 1 thẻ 51/90 · BT 27/90** | số «trước» cũng chỉ là một lần rút theo khoá |
| **sửa (khuyến nghị a): xếp vùng giao theo tổng hạng, hoà theo số** | tất định, có nghĩa | so FINAL đã công bố: **BT 15/90** · lô 2 19/90 · ≥ 1 thẻ 31/90 | CONV ước lượng 10/90 ngày |
| cố định khoá băm (b) | tất định nhưng thứ tự vẫn vô nghĩa | chưa đo | — |

Phép thử «hai tiến trình khác khoá băm ra cùng phiếu» trên đúng hai hàm thật (bản sửa 2 dòng): xem `docs/phien_20261206/q3/thu_xac_dinh_out.txt`.
Đường ngoài combo: phiếu smart-ml / smart-ensemble vào FINAL trực tiếp (2/10 phiếu). Gỡ về: `scheduler.py` bản trước + restart, so PID.

## Q4 · Gói chỉnh strength (2B.01 · 2B.06 · 1.20 · kèm 2B.07 Fix7 · 2B.09 trần MB)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| (a) giữ | nhóm «≥ 7» trống ⇒ coi 50% ⇒ ×1,3 không dựa dữ liệu (MB luôn trống) | — | Fix7 MB gần như không bao giờ hạ CHỐT |
| **(b) sửa riêng phần lỗi (khuyến nghị)** | nhóm trống ⇒ ×1,0 (vế đo được) | **BT 6/90** · lô 2 11/90 · ≥ 1 thẻ 22/90 (MN 0 · MT 3 · MB 3) | vế «chia nhóm theo strength gốc», 2B.06, 1.20 **chưa đo**; đo một bước, không mô phỏng vòng phản hồi |
| (c) tắt riêng MB | — | chưa đo riêng | để nguyên lỗi tự phản hồi ở MN/MT |
| tắt cả gói | bỏ 5 lớp chỉnh | BT 26/90 · lô 2 36/90 · ≥ 1 thẻ 64/90 | — |

**Chứng minh nhánh lỗi [V11297]:** `strength_calibrator.py:152-155` trả **0,5 khi nhóm rỗng**; MB nhóm strength ≥ 7 luôn rỗng (trần 6,0) ⇒ 0,5 so với tỉ lệ WIN chung thấp ⇒ nhánh `min(1.3, …)` = ×1,3 (`:170-172`) không dựa dữ liệu nào. Đường ngoài combo: chỉnh strength/verdict phiếu AI + smart-* ⇒ hệ số phiếu trong FINAL. Gỡ về: `strength_calibrator.py` / `prediction_guard.py` bản trước.

## Q5 · Nhãn verdict ngoài từ vựng (2B.08)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| giữ | CHOT_1_SO ×1,0 và thoát guard | — | — |
| **(1) chuẩn hoá ở mã (khuyến nghị)** | CHOT_1_SO = CHOT_HA (qua guard); nhãn khác ×1,0 ghi «trung tính» | **BT 1/90** (MB 04/12) · lô 2 0/90 | n = 4 phiếu có nhãn lạ · **[V11297] cả 4 phiếu bị guard hạ SKIP ⇒ hệ số ×1,0 → ×0,7 hoặc ×0,4** (`main.py:10143-10153`: CHOT/CHOT_HA ×1,5 · SKIP ×0,7/×0,4 · nhãn khác ×1,0) — sửa nhãn làm phiếu NHẸ ĐI, đúng rủi ro TanPhatAI nêu; 30 ngày: 21/232 câu trả lời có nhãn ngoài từ vựng hoặc trống (`docs/phien_20261206/fu525/do_bo_doc.py`) |
| sửa ở prompt | gỡ mâu thuẫn «chốt hạ» — thuộc **Q12** (FU-531) | không đo ngoại tuyến được | cần mã QD (prompt đóng băng) |

## Q6 · Nóng/lạnh sau khi trả lời (2B.02 · 3.18 · 3.13)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| giữ, ghi «chưa xác minh» | — | — | mã làm khác lời anh 06/08 («gan , cold , hot nó chả tích sự gì») — QD-037 chỉ ghi gỡ khỏi prompt |
| **tắt 3 lớp (khuyến nghị nghiêng «có phủ»)** | (1) ± strength phiếu AI · (2) lọc combo · (3) +0,3 liên miền | (1) **BT 1/90** · (2) **BT 1/11** (FINAL công bố) · phản thực tế BT 6/90 | lớp (3) 3.13 **[CẬP NHẬT V11296 — đã đo]** FINAL công bố 0/12 (2 số combo đổi 0, strength combo đổi 5/12) · phản thực tế xiên 3 1/63 (strength đổi 33/63) — `docs/phien_20261206/q6/q6_313_tom_tat.txt`; lượt MN 06/12: tắt (2) đổi số 2 combo 57→81, FINAL không đổi **[CẬP NHẬT V11302 — lượt thật đo từ 06/12 (khung p2, bước 0 khớp): tắt (2) ⇒ FINAL đổi 2/4 lượt — MT 06/12 lô 2 + xiên 2 (65 → 09) · MN 07/12 xiên 3 ([10, 62, 51] → không ra xiên 3); MN · MB 06/12 không đổi; BT 0/4 — `docs/phien_20261206/q7/q7_tom_tat_2026-12-06.txt` · `q7_tom_tat_2026-12-07.txt`]** |

**[Bổ sung V11297 — theo TanPhatAI]** Không số đo nào ở đây nói lớp nóng/lạnh có ích hay vô ích: QD-085 G1 không cho chấm theo trúng/trượt; số «đổi» chỉ là mức xê dịch số công bố. Tương tác đã đo: tắt (2) lọc combo + (3) 3.13 cùng lúc trên FINAL công bố 12 miền-ngày ⇒ BT 1 · 3 càng 1 · xiên 3 1 (`docs/phien_20261206/q6/q6_313_tom_tat.txt`). Câu Q6 là câu NGHĨA: lời anh 06/08 có phủ 3 lớp này không — anh có thể quyết từng lớp. Đường ngoài combo: lớp (1) ở phiếu AI (ngoài combo). Gỡ về: `combo_super.py` / `scheduler.py` bản trước.

## Q7 · PHASE 6 và Knowledge Weights trong combo (3.16 · 3.17)

| phương án | đổi gì | FINAL đã đo | giới hạn |
|---|---|---|---|
| giữ | KW bật/tắt theo «tỉ lệ ngày combo trúng cả hai số trong 7 ngày» (≥ 2/7 ⇒ lệch; nền ngẫu nhiên MN 18,3%/ngày ⇒ lệch ~38% số lượt nếu chỉ may rủi) | — | tên `ai_accuracy_7d` sai nghĩa; «tuần học» = MIN(last_updated) |
| sửa thước | KW đọc đúng độ chính xác AI + sửa «tuần học» | **chưa đo** — phải định nghĩa thước mới trước | — |
| **cách ly (khuyến nghị): hệ số về 1,0** | bỏ công tắc may rủi | FINAL công bố: PHASE 6 0/11 · KW 0/11 · lượt MN 06/12 (KW lệch) 0/1 **[CẬP NHẬT V11302: + lượt MN 07/12 ⇒ 0/2]**; phản thực tế KW đúng từng ngày: combo đổi bộ 2 số 13/90, FINAL BT 0/62 · lô 2 1/62 · xiên 3 3/62 | KW lệch thật mới có 1 lượt trên FINAL công bố (n = 1); đo tiếp mỗi sáng tới 10/12 **[V11302: nay 2 lượt — vẫn chưa được phép kết luận]** |

Đường ngoài combo: **KW: không có** — chỉ được gọi ở `combo_super.py:2223-2224`. **[ĐÍNH CHÍNH V11296 — câu cũ «không có» chỉ đúng với KW]** Nguồn của PHASE 6 (`get_learned_weights` · `pattern_effectiveness`) còn được ĐỌC ở: lượt AI chính thức (`scheduler.py:4342-4357` · `5925-5936`) — prompt thuần BỎ khối này (`gpt_analyzer.py:2973-2974`); combo-no-token (`scheduler.py` ~3917 — không bỏ phiếu FINAL nhưng chính nó được pattern tracker chấm để GHI `pattern_effectiveness`); watchdog MB (chỉ ghi nhật ký); đường chạy tay `main.py:8904-8920` · `ensemble_voting`; shadow. Trên đường ra số official (quét 06/12) chỉ combo dùng hệ số này để đổi điểm. Gỡ về: `combo_super.py` về sha trước + restart.

## Câu đi kèm (không thuộc Q1–Q7 nhưng cùng gói quyết)

- **Q12 (FU-531):** gói sửa prompt theo ma trận A-10 — `docs/phien_20261206/fu525/MA_TRAN_A10.md` mục 5.
- **Đếm lặp 3 phiếu gộp** (5.07): bỏ khỏi bỏ phiếu ⇒ BT 30/90 — khuyến nghị **giữ** theo QD-087 và ghi rõ «10 phiếu không phải 10 nguồn độc lập».
