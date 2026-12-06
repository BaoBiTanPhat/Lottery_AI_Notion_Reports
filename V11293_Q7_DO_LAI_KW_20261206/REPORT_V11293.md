# V11293 — Q7 đo lại trên lượt MN 06/12 (Knowledge Weights LỆCH): tắt KW ⇒ combo và FINAL KHÔNG đổi · công tắc KW chạy theo «trúng cả hai số 7 ngày» (06/12/2026)

> Phiên: 06/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** cho tác động FINAL (phát lại trên bản chép, mã khớp bản đang phục
> vụ 18/18) · **RUNTIME_PROVEN** cho trạng thái KW lượt 05:15 (dòng combo đã lưu + nhật ký dịch vụ). Không đổi mã, không cài, không gọi API, không chấm trúng/trượt.

## 1. Tóm tắt

- **Câu Q7 (FU-524) cần đo lại vì sáng nay KW MN chuyển sang chế độ LỆCH** (V11292): số chỉ có ML ×0,75 · số có AI ×1,35. Số «Q7 0/11» của V11291 không trả lời
  được câu này: cả 11 lượt tầng S đó KW ở trung tính (MN · MB) hoặc đồng dạng (MT) — tắt KW khi đó không thể đổi thứ hạng (bản đồ 3.17).
- **Phát lại lượt MN 06/12** bằng đúng khung p2 V11291 (bản chép DB đồng bộ 07:19, sha khớp; hệ số PHASE 6 đúng lượt trích từ nhật ký 05:15:40; KW = tham số đã lưu):
  bước 0 tái tạo **combo đã lưu `49, 57` (5,2 · SKIP)** và **FINAL bản 1 (BT 81 · lô 2 [81, 50] · 3 càng 781 · xiên 2 [81, 50])** đủ 5 thẻ.
  - **Tắt KW ⇒ combo vẫn `49, 57`; FINAL không đổi thẻ nào.** Tắt PHASE 6 ⇒ không đổi. Tắt nóng/lạnh ⇒ combo `49, 81` (số 2 đổi), FINAL không đổi. Tắt cả ba ⇒
    combo `49, 81`, FINAL không đổi.
  - n = 1 lượt ⇒ **chưa được phép kết luận** về tần suất (RM-04). Số mẫu lớn hơn vẫn là bộ «k» V11291 — **phản thực tế** (combo chạy mã hiện tại trên 90 miền-ngày,
    KW đúng từng ngày): combo đổi bộ 2 số 13/90; FINAL BT 0/62 · lô 2 1/62 · 3 càng 0/62 · xiên 2 1/62 · xiên 3 3/62.
- **Công tắc KW đọc gì (đọc mã, không đoán theo tên — RM-10):** biến `ai_accuracy_7d` (knowledge_weights.py:118-154, docstring «AI accuracy») thật ra là **tỉ lệ ngày
  dòng combo-super có status WIN trong 7 ngày**, và với 2 số **WIN = trúng CẢ HAI số** (database.py:2930-2956; trúng 1/2 là PARTIAL). MN · MB (tuần học 42): ≥ 2/7 ⇒
  lệch; < 2/7 ⇒ trung tính. MT (tuần học 2): chỉ lệch khi ≥ 4/7.
- **Nền ngẫu nhiên** (2 số khác nhau chọn ngẫu nhiên cùng có mặt trong đuôi đã xổ, kết quả 01/06–05/12): **MN 18,3%/ngày** (3 đài 17,1% · 4 đài 26,0%) · MT 12,6% ·
  MB 5,5% ⇒ nếu chỉ do may rủi, KW MN ở chế độ lệch khoảng **38%** số lượt · MB 5%. Đây là **công tắc chạy theo may rủi 7 ngày**.
- **Cửa sổ hiện tại MN:** WIN 03/12 và 05/12 ⇒ **KW MN còn lệch chắc chắn tới hết lượt 10/12** ⇒ đo thêm 4 lượt thật (07–10/12) bằng cùng phép.
- **Khuyến nghị Q7 giữ nguyên: cách ly KW (hệ số về 1,0), cùng gói FU-524.** Chức năng có thể mất nếu cách ly: «dồn trọng số về AI khi AI đang tốt» — nhưng mã không
  đo AI, nó đọc kết quả trúng-cả-hai-số của chính combo ⇒ không có chức năng thật nào mất. Tác động FINAL khi lệch: nhỏ (06/12 MN: 0; bộ «k»: BT 0/62).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097; khuyến nghị đã duyệt khoản (4): đo tác động THẬT lên FINAL, không mặc định gỡ | XÁC_NHẬN (căn cứ) |

Không có lời owner mới sau 01:05:58.

## 3. Đào bới / phát hiện

- Ảnh chụp DB 02:57 chưa có lượt 05:15 ⇒ đồng bộ lại 07:19 (manifest 20261206_071935, sha khớp).
- `final_bundles` MN 06/12 hiện là **bản 1** (id 1382, ghi 05:15:40 ngay sau combo); bản 2 ghi lúc chốt 15:40 ⇒ tối nay so bản 2 với bản 1.
- MT · MB 06/12 mới có 7 dòng ML lúc 05:00; lượt AI + combo chạy chiều (~16:40 · ~17:33) ⇒ chưa đo được Q7 cho hai miền này.
- Hệ số PHASE 6 đúng lượt MN 06/12 (nhật ký 05:15:40): dow=6 · ml_consensus 2,0 · ai_confirm 2,0 · cross_region 2,0 · hot_cold 2,0; dòng KW nhật ký «PROMPT=25% · AI=45% · RULE=30%
  [ai_slightly_penalized]» khớp `reasoning_json`.
- Cửa sổ 7 ngày đang dùng (đọc status đã dò 29/11–05/12): MN LOSE · LOSE · LOSE · PARTIAL · **WIN 03/12** · LOSE · **WIN 05/12** ⇒ 2/7 = 28,6% (khớp số đã lưu) · MT 1/7 · MB 0/7.
- Tái lập số đếm chế độ KW 01/10–06/12 từ tham số đã lưu (RM-11): MN lệch **50/67** (= 49/66 của bản đồ + lượt 06/12) · MT 14/66 (cuối 21/11) · MB 7/66 (cuối 16/11) —
  khớp bản đồ 3.17 (nguồn c3). Tuần học MT dao động 1–4 trong cùng khoảng (MIN(last_updated) trôi — lỗi (1) đã ghi ở 3.17).
- Chênh giữa «MN lệch 50/67 lượt» và «~38% nếu chỉ may rủi» **không phải phép đo chất lượng combo** và không được dùng như vậy: một cửa sổ, không đăng ký trước, gồm cả
  lượt trước V11222 (QD-085 G1 · RM-03 · PRJ-SELECTION-WINDOW-001 — ghi đủ hai số chỉ để mô tả công tắc).

## 4. Hướng xử lý và vì sao chọn

- Dùng **đúng** khung p2 đã qua kiểm đối nghịch ở V11291 (bước 0 tái tạo FINAL 90/90) — không viết lại logic; tệp bọc `p2_q7.py` chỉ đổi tên đầu ra + tệp c3 bổ sung
  hệ số PHASE 6 lượt 06/12 (`trich_lw.py`, chỉ đọc nhật ký). Như vậy số mới so được thẳng với số V11291.
- Nền tính trên **kết quả xổ** (không trên số model chọn) — chỉ để mô tả công tắc, không chấm model (QD-085 G1).
- Không đổi khuyến nghị khi chưa có số mới ngược chiều; nêu rõ n = 1.

## 5. Đã làm gì

- `docs/phien_20261206/q7/trich_lw.py 2026-12-06` ⇒ `c3_bo_sung_2026-12-06.json` · `trich_lw_2026-12-06_out.txt` (TRICH_LW=DAT, MN; MT · MB chưa có lượt).
- `docs/phien_20261206/q7/p2_q7.py 2026-12-06` ⇒ `p2_q7_2026-12-06_out.json` · `_out.txt` · `q7_tom_tat_2026-12-06.txt` (P2_Q7=DAT; gọi AI 0 · gọi mạng 0; bản chép đã xoá).
- `docs/phien_20261206/q7/q7_nen_win.py` ⇒ `q7_nen_win_out.txt` (Q7_NEN_WIN=DAT).
- Bản đồ (riêng + công khai): dòng cập nhật Q7 dưới dòng V11292 · ghi chú ô «đang bật» dòng 3.17. Khối FU-524.

## 6. Cổng kiểm

`TRICH_LW=DAT` · `P2_Q7=DAT` (bước 0 combo + bundle khớp; so mã 18/18) · `Q7_NEN_WIN=DAT` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` ·
`_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Ảnh chụp sáng sớm chưa có lượt 05:15 — đồng bộ lại trước khi phát lại (RM-01 vẫn cho phép ảnh cũ 4,4 giờ, nhưng ảnh đó không chứa lượt cần đo).
- Khung p2 ghi kết quả vào thư mục phat_lai theo tên cố định — tệp bọc đổi tên rồi chuyển sang q7/ để không đè kết quả V11291 đã commit.

## 8. Gỡ về

Chỉ tài liệu + phép đo chỉ đọc ⇒ `git revert`.

## 9. Theo dõi tiếp

- FU-524 · QD1312-4 — Q7: đo tiếp mỗi sáng 07–10/12 (KW MN chắc chắn còn lệch) bằng `trich_lw.py <ngày>` + `p2_q7.py <ngày>`; tối nay: FINAL MN bản 2 (15:40) so bản 1, và
  MT · MB 06/12 sau lượt combo chiều. Bảng quyết định Q1–Q7 chờ anh (khuyến nghị Q7: cách ly KW).
- FU-521 · UI1012-1 — kiểm sống MT · MB ~17:45 hôm nay (hẹn giờ máy).
- FU-526 (/choi v2 — chờ anh duyệt ảnh) · FU-529 (Q10) · Q11 — chờ anh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01:05:58 *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* (QD-097; khoản (4) đo tác động thật lên FINAL) | sổ quyết định QD-097 |
| `CODE_DID` | lượt MN 06/12 KW lệch (0,25/0,45); phát lại: tắt KW không đổi combo/FINAL; `ai_accuracy_7d` = tỉ lệ WIN (trúng 2/2) của combo-super 7 ngày | `q7_tom_tat_2026-12-06.txt` · knowledge_weights.py:132-151 · database.py:2930-2956 |
| `DOC_SAID` | tên biến/docstring «AI accuracy (win rate %)» · bản đồ 3.17 «Không thấy (hiện trung tính)» · V11292 «Q7 nay có thể đổi số» | knowledge_weights.py:118-121 · BAN_DO_DAU_CUOI.md 3.17 · REPORT_V11292 |

**Lệch:** `DOC_SAID` (tên «độ chính xác AI») ≠ `CODE_DID` (tỉ lệ combo trúng cả hai số) — ghi vào bản đồ Q7, không đổi mã. `DOC_SAID` bản đồ 3.17 «trung tính» ≠ `CODE_DID`
từ 06/12 (MN lệch) — trạng thái đổi, ghi chú tại ô. V11292 «có thể đổi số» nay đã đo: lượt 06/12 không đổi.

TanPhatAI cần làm: ghi Q7 đo lại lượt MN 06/12 — tắt KW không đổi combo và FINAL (n = 1, chưa được phép kết luận); ghi «ai_accuracy_7d» = tỉ lệ ngày combo trúng cả hai số trong 7 ngày (không phải độ chính xác AI), KW MN còn lệch tới hết lượt 10/12; FU-524 vẫn chờ anh quyết (khuyến nghị cách ly KW); không có mã đi trước tài liệu.
