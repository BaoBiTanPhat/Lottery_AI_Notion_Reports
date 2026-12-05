# V11285 — Rà hai bài phân tích owner dán 23:01: đúng gần hết — FU-523 làm bản v2 (nhãn theo bằng chứng, thử trạng thái, ranh giới ngày) · FU-524 mô tả lại cho đúng: PHASE 3 cũng là gộp CÓ TRỌNG SỐ · số 49,5% trên thẻ trộn hai cách đếm (05/12/2026)

> Phiên: 05/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc mã + một phép đếm chỉ đọc trên DB máy chủ; không đổi mã, không cài.

## 1. Tóm tắt

Anh dán hai bài (người viết xưng «em», đọc báo cáo công khai + Notion, tự ghi chưa kiểm VPS/DB) và nhắn «Xem thêm dùm anh nhé em». **Kết luận: cả hai
bài đúng ở gần hết các ý; ba chỗ bài chỉ ra là lỗi THẬT trong đề xuất của em và em nhận.** Em đã kiểm từng câu trên mã + DB máy chủ:

| bài | ý | kiểm thật | đánh giá |
|---|---|---|---|
| 1 | chưa tuyên bố «final»; FU-521 chưa nghiệm thu sống | đúng — kiểm sống FU-521 07:05 sáng 06/12 | đúng |
| 1 | «gỡ ba lớp là chỉ còn gộp» chưa đúng bản chất — PHASE 3 «chấm theo WR động» làm gì? | **đúng** — PHASE 3 là phép gộp CÓ TRỌNG SỐ với ~7 bước riêng (mục 3.3); câu «combo chỉ còn gộp câu trả lời chính thức» của em ở V11281 là mô tả thiếu | đúng — em sửa mô tả FU-524 |
| 1 | 7/90 BT official là trong phép phát lại, không phải 7 lượt thật đã bị đổi | đúng — V11281 mục 3.1 đã ghi giới hạn này; nói lại cho rõ | đúng |
| 1 | FU-525 ma trận chỉ đọc; cổng Phase 20 không chứng minh cả prompt đạt | đúng | đúng — giữ FU-525 hạn 08/12 |
| 2 | thẻ «TẮT» suy từ THIẾU dữ liệu, không từ công tắc | **đúng** — `de_xuat_sua.py` a1 hiện «TẮT» khi không có dòng `manual_rules`; «không có dữ liệu» ≠ «đang tắt» | lỗi thật — sửa ở v2 |
| 2 | «đã dừng» suy từ ảnh chụp cũ hơn hôm qua | **đúng** — dữ liệu cũ có thể do job lỗi; cần ba trạng thái: đã dừng (có quyết định / công tắc) · dữ liệu cũ (chưa rõ vì sao) · không xác định | lỗi thật — sửa ở v2 |
| 2 | V98 «không phải lỗi đang mở» quá rộng | **đúng** — một trạng thái cũ vẫn có thể ứng với việc còn mở ở nơi khác | lỗi thật — sửa ở v2: «ảnh chụp, không cập nhật — tra sổ theo dõi» |
| 2 | 49,5% (thẻ) và 59,6% (phép đo) đặt cạnh nhau dễ hiểu nhầm | **đúng, và nặng hơn bài nói** — thẻ trộn HAI cách đếm (mục 3.2) | đúng — v2 ghi định nghĩa / mẫu số / nguồn |
| 2 | phải thử bật / tắt / thiếu dữ liệu / lỗi API + ranh giới 00:00 · 07:00 · sang tháng / năm; chứng minh chỉ đổi hiển thị | đúng — `kiem_de_xuat.py` K1–K5 chỉ kiểm mốc, cú pháp, dấu, ngày ảnh | đúng — thêm ở v2 |
| 2 | ảnh dựng trước lượt cài QD-096 | một phần: phía TRƯỚC của ảnh đã chạy bản làm việc SAU QD-096 (cùng sha bộ cài vừa cài — manifest «moi»); nhưng lượt combo đầu tiên có trường TẮT là 05:15 06/12 ⇒ v2 dựng SAU kiểm sống FU-521 | đúng một phần |
| 2 | `hot_cold` 90 ngày 50,4% vs 40,3%: cần kiểm chứng, không bác vì «may rủi» | em không bác vì may rủi — em ghi «không phải điểm sáng vì trọn đời không lặp lại» (PRJ-EXPERIMENT-GATE-001 mục 4); kiểm chứng đúng nghĩa = đọc TIẾN trên ngày chưa nhìn, phải đăng ký trước + mã QD (QD-085 G1 · K4) | đúng hướng — để anh quyết |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 05/12 23:01:17 | *"Xem thêm dùm anh nhé em"* + hai bài phân tích dán kèm | HỎI (**bản này**) |
| 05/12 14:32:04 | *"Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em"* | HỎI (V11281) |
| 05/12 12:24:38 | *"có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em."* | YÊU_CẦU (FU-523 — V11280) |
| 05/12 10:08:56 | *"đồng ý khuyến nghị làm tiếp đi em"* | XÁC_NHẬN (QD-096 — V11284) |

Hai bài dán kèm là dữ liệu đầu vào, không phải lệnh: em kiểm từng câu; đề xuất trong bài (chỉnh FU-523, chưa cài) trùng hướng owner đã giao (QD-086 C4).

## 3. Đào bới / phát hiện

### 3.1 Bài 1 · Bài 2 — kiểm từng ý

Xem bảng mục 1. Hai ý cần số đi kèm ở 3.2 · 3.3.

### 3.2 Vì sao thẻ «ML Consensus WR» 49,5% mà phép đo lại ra 59,6% — bảng có HAI bộ ghi đếm khác nhau

`do_luot_bo_cham_out.txt` (DB máy chủ, chỉ đọc):

```
BỘ GHI bảng pattern_effectiveness — DB máy chủ (chỉ đọc)
bộ chấm hằng ngày: 254 lượt trong 254 ngày (tối đa 1 lượt/ngày) · đầu 2026-03-27 11:38:00 · cuối 2026-12-05 11:33:36 (scheduler_logs UTC — giờ VN = UTC + 7) · giờ chạy UTC {'11': 254}
trần «dùng» của bộ chấm hằng ngày = 254 lượt × 3 miền = 762 cho mỗi yếu tố
   ai_confirm     Σ dùng  1894 · Σ đúng   867 · thẻ 45.8% · vượt trần bộ chấm hằng ngày: 1132 ⇒ có bộ ghi KHÁC (đếm theo từng số)
   cross_region   Σ dùng  1731 · Σ đúng   741 · thẻ 42.8% · vượt trần bộ chấm hằng ngày: 969 ⇒ có bộ ghi KHÁC (đếm theo từng số)
   hot_cold       Σ dùng  1018 · Σ đúng   470 · thẻ 46.2% · vượt trần bộ chấm hằng ngày: 256 ⇒ có bộ ghi KHÁC (đếm theo từng số)
   hot_streak     Σ dùng     3 · Σ đúng     1 · thẻ 33.3% · vượt trần bộ chấm hằng ngày: 0 ⇒ không vượt
   manual_rule    Σ dùng     5 · Σ đúng     4 · thẻ 80.0% · vượt trần bộ chấm hằng ngày: 0 ⇒ không vượt
   ml_consensus   Σ dùng  2039 · Σ đúng  1010 · thẻ 49.5% · vượt trần bộ chấm hằng ngày: 1277 ⇒ có bộ ghi KHÁC (đếm theo từng số)
⇒ số trên thẻ trộn HAI cách đếm (theo miền-ngày «≥1 số trúng» + theo từng số) — không có một định nghĩa duy nhất, không so được với phép đo lại một-lượt-mỗi-miền-ngày (RM-11).
```

- Bộ chấm hằng ngày (`scheduler.py:1913` → `pattern_tracker`): **1 lượt/ngày** (254 lượt trong 254 ngày từ 27/03 — log có từ ngày đó), mỗi miền-ngày cộng 1
  «dùng», «đúng» nếu **ít nhất một** số mang yếu tố trúng — đúng định nghĩa phép đo lại V11280 (59,6% trọn đời, chưa lọc).
- Bộ ghi khác: `run_backfill_training.update_effectiveness` (và `run_full_training.py` cùng kiểu) đếm **theo TỪNG SỐ** — mỗi số mang yếu tố 1 «dùng»,
  trúng 1 «đúng» (tỉ lệ thấp hơn); chương trình backfill còn `DELETE FROM pattern_effectiveness` trước khi ghi lại.
- Σ «dùng» `ml_consensus` 2039 > trần bộ chấm hằng ngày 762 (254 × 3); kể cả nếu bộ chấm chạy từ 04/02 (ngày có lý giải đầu tiên — thêm tối đa 153) vẫn dư
  > 1.100 ⇒ số trên thẻ **trộn hai định nghĩa**, không tái lập được theo một định nghĩa (RM-11). Và PHASE 6 trọng số học (FU-524) lấy hệ số từ CHÍNH các ô này.

### 3.3 FU-524 — đường đi đầy đủ: phiếu nguồn → combo-super → bundle → FINAL (đọc mã đang phục vụ)

**A. combo-super (`combo_super.run_combo_super`)** — một trong 10 phiếu official (QD-087):

| bước | làm gì | mã |
|---|---|---|
| 0 chọn model | UNIFIED TOP-3 theo bạch thủ (2×7 ngày + 30 ngày)/3, nhóm đủ ≥5 lượt / 7 ngày xếp trước, bảo đảm ≥1 ML + ≥1 AI — đây là cửa sổ MÃ dùng để chọn, không phải tuyên bố hiệu quả (PRJ-SELECTION-WINDOW-001) | V11222 · `_cham_diem_du_tuyen` |
| 1–2 câu trả lời | đọc câu trả lời CHÍNH THỨC đã lưu của model được chọn (không gọi provider, không chạy lại ML) | V11222 · `_doc_tra_loi_chinh_thuc` |
| 3a WR động | WR (2×7 ngày + 30 ngày)/3 từng model ⇒ hệ số 0,3–2,0 (chuẩn hoá min–max giữa các model có mặt) | `_get_dynamic_win_rates` · `_adaptive_weight` |
| 3b điểm ML | Σ hệ số × xác suất ML (thiếu thì hệ số theo vị trí) | ~1663 |
| 3c bầy đàn ML | 4/4 ML cùng chọn mà không AI nào ⇒ ×0,85 | ~1718 |
| 3d điểm AI | hệ số × hệ số AI × hệ số vị trí; hệ số AI: MN/MT **1,0**; MB theo WR 14 ngày của AI tốt nhất (≥30% 0,5 · 20–30% 0,3 · 10–20% 0,15 · <10% 0,10) | ~1725–1800 |
| 3e đồng thuận AI | ≥3 AI cùng chọn (top-2 mỗi AI) ⇒ ×1,5 hoặc chèn ở trung vị ×1,2 | ~1842 |
| 3f đa dạng | có cả ML lẫn AI ⇒ +0,15 × min(số AI, 2) | ~1866 |
| 3g đồng thuận ML theo miền | 4/4 · 3/4 · 2/4 ML ⇒ ×(1 + 0,40/0,25/0,10) MN · 0,45/0,30/0,12 MT · 0,55/0,40/0,18 MB | `REGION_SCORING` · ~1870 |
| 3h xgboost | MN: số xgboost đứng đầu ×1,10 | ~1881 |
| — liên miền | CHỈ ghi vết, không cộng điểm (V6.1) | ~1892 |
| 3c luật tay · 4 luật đào | TẮT (QD-095 C1 · 14b) | ~1935 · ~1990 |
| **6 trọng số học** | ± theo `get_learned_weights` — từ các ô trộn hai cách đếm (3.2) | ~2186 |
| **KW** | × theo «tuần học» (lỗi MIN(last_updated)) | ~2218 |
| sắp | điểm → số phiếu → xác suất ML | 2255 |
| **nóng/lạnh** | z tần suất 30 ngày ⇒ ×0,3 / 0,7 / 1,2 / 1,5 rồi sắp lại | 2262 |
| chọn | top-2, ngưỡng chênh điểm 30% | `COMBO_TOP_N = 2` · `SCORE_GAP_THRESHOLD = 0.30` |

> ⚠ **RÚT LẠI — RL-106 (06/12/2026, V11290)** — «lạnh ×0,3» SAI: mã đang chạy nhân LẠNH ×0,6 (combo_super.py:669); ×0,3 chỉ còn trong chú thích cũ (combo_super.py:607) — sổ theo dõi đã ghi từ 21/08 (FU-394 · QD-069: nhánh ×0,3 là mã chết). Đúng: lạnh ×0,6 · mát ×0,7 · ấm ×1,2 · nóng ×1,5.

Lệch nhật ký ↔ mã: dòng log «V3.0 ML-Prob Weighted: MN (AI_wt=0.1, …)» in `REGION_SCORING['ai_weight_mult']`, nhưng mã thật đặt hệ số AI của MN/MT
= **1,0** (bước 3d) — đọc log dễ tưởng AI ở MN gần như không có tiếng.

**B. bundle official (`main.generate_final_bundle`, main.py:9810)** — mỗi phiếu: trọng số BT (≥5 mẫu BT, không thì WR) × strength/10 × hệ số verdict
(1,5 / 1,0 / 0,7 / 0,4) × hệ số lane × hệ số vị trí (top1 1,0 · top2 0,7–0,9); phạt bầy đàn khi ≥3 phiếu cùng số; xếp hạng ⇒ bạch thủ + lô.
**C. ghi đè V10640 MN** (sau bỏ phiếu, chỉ bạch thủ): số được nhiều phiếu nhất từ nhóm model «specialist» (hoà thì điểm, rồi thứ hạng) —
`_materialize_experimental_preview_shadow._choose_specialist`; giữ theo QD-081 6c. **D. FINAL** khoá theo mốc §55; **/choi** dùng số official cố định
(QD-086 C1 · FU-468); **chấm** WIN/LOSE theo từng sản phẩm. Lượt thật từng chặng ⇒ FU-525 (hạn 08/12).

⇒ Ba lớp FU-524 nằm **sau** bước gộp có trọng số (3a–3h). Mô tả đúng của hướng (A) là: **bỏ ba lớp chỉnh điểm sau bước gộp; giữ PHASE 3** — không
phải «chỉ còn gộp thuần».

### 3.4 Ảnh FU-523 và bản sau QD-096

Phía TRƯỚC của ảnh V11280 chạy bản làm việc ĐÃ mang thay đổi QD-096 — đúng 7 tệp bộ cài vừa đặt lên máy chủ (sha «moi» trong manifest = sha máy chủ sau
cài, bước 3 bộ cài 21:45). Điều chưa thấy được trước 06/12 là lượt combo đầu tiên CÓ trường `trang_thai_luat` (05:15 06/12) ⇒ v2 dựng sau kiểm sống FU-521.

## 4. Hướng xử lý và vì sao chọn

**FU-523 — bản v2 (chưa cài, chờ anh duyệt lại ảnh):**
1. a1 «Luật tay»: đọc **trạng thái công tắc** (trường `trang_thai_luat` combo ghi từ QD-096) tách khỏi **kết quả chấm**: TẮT chỉ khi công tắc nói TẮT; không có
   lượt chấm ⇒ «chưa có dữ liệu»; không đọc được ⇒ «không xác định».
2. a2 thẻ: nhãn ghi nguồn + phạm vi («≥2 phiếu ML — chủ yếu combo-no-token»); mỗi thẻ ghi mẫu số + ngày cập nhật; chú giải nói thẳng số trên thẻ trộn hai
   cách đếm (3.2) — không so với nền; hoặc anh chọn gỡ hẳn lưới thẻ.
3. b khung doctrine: tách ba dòng — prompt official (theo công tắc thuần ngữ cảnh) · bảng xếp hạng luật · các lớp khác (FU-524); không một nhãn «ĐÃ DỪNG» chung.
4. Ba trạng thái cho mọi nhãn «dừng»: **đã dừng** (sổ quyết định / công tắc nói dừng — kèm mã QD) · **dữ liệu cũ** (ngày cuối cũ, chưa rõ vì sao) ·
   **không xác định** (lỗi đọc) — không suy «đã dừng» từ tuổi dữ liệu.
5. d V98: bỏ câu «không phải lỗi đang mở»; ghi «ảnh chụp 09/05/2026, không cập nhật — có thể còn việc mở ở nơi khác: tra sổ theo dõi (FU-160 · FU-161 ·
   FU-162 · FU-165 · FU-168)»; ngày từng bảng nguồn trong chú thích, không gộp thành một ngày.
6. e ngày VN: thử tự động ranh giới 23:59/00:00 · 06:59/07:00 · 31/12→01/01 · 28–29/02; không có lượt hôm nay/hôm qua; lỗi API ⇒ hiện «không đọc được» (không
   hiện như «chưa có lượt»); /pnl-tracker chỉ đổi ngày mặc định của ô nhập.
7. Phép máy mới: ma trận trạng thái × kết quả hiển thị (chạy đúng hàm trang); chứng minh chỉ đổi hiển thị (danh sách hàm đổi của main.py chỉ gồm hai hàm khung
   doctrine — ast); ảnh v2 dựng SAU kiểm sống FU-521 07:05 06/12.

**FU-524 — anh quyết sau khi đọc mục 3.3** (không đổi khuyến nghị, đổi cách nói): (A) bỏ ba lớp chỉnh điểm SAU bước gộp (PHASE 6 · KW · nóng/lạnh) — PHASE
3 giữ nguyên, ghi rõ bảy bước của nó · (B) giữ · (C) một phần. Thêm một lý do cho (A): PHASE 6 lấy hệ số từ các ô trộn hai cách đếm (3.2).

**FU-525** giữ hạn 08/12; bảng 3.3 là khung, FU-525 thêm lượt thật từng chặng + ma trận prompt A-10.

## 5. Đã làm gì (CODE_DID)

Không đổi mã chạy. Mới: `docs/phien_20261205/ra_phan_tich_2/do_luot_bo_cham.py` (+ `_out.txt`) · `ghi_tai_lieu_ra_phan_tich_2.py`. Đọc: `combo_super.py`
(PHASE 3 · `REGION_SCORING` · `_get_dynamic_win_rates`) · `main.generate_final_bundle` · `_choose_specialist` · `pattern_tracker` · `run_backfill_training`.
Sổ theo dõi: FU-523 → `READY_TO_BUILD_UI_TEST_ONLY` (v2); FU-524 cập nhật mô tả (vẫn `OWNER_DECISION_NEEDED`).

## 6. Cổng kiểm

Phép đếm chỉ đọc (mục 3.2). Cổng phiên: `_v11085` · `_v11088` · `_v11027` · cổng báo cáo ① ② V11285 · `_v11062 --kiem` · `_v10920` (kết quả ghi ở commit).

## 7. Vướng vấp

Ba lỗi trong đề xuất FU-523 của em do bài 2 chỉ ra (TẮT suy từ thiếu dữ liệu · «đã dừng» suy từ tuổi dữ liệu · V98 «không phải lỗi đang mở») và một câu
mô tả thiếu ở V11281 («combo chỉ còn gộp») — em nhận cả bốn; gốc chung: nhãn viết theo điều em TIN là đúng hôm nay, chưa buộc vào nguồn bằng chứng.

## 8. Gỡ về

Không áp dụng — chỉ tài liệu + phép đếm chỉ đọc.

## 9. Theo dõi tiếp

- 07:05 06/12: kiểm FU-233 + kiểm sống FU-521 ⇒ rồi dựng **FU-523 v2** (mục 4) + phép máy mới, gửi anh duyệt lại ảnh.
- **FU-524** (`OWNER_DECISION_NEEDED` · hạn 13/12): anh quyết sau mục 3.3. **FU-525** (hạn 08/12): lượt thật từng chặng + ma trận prompt A-10.
- Muốn kiểm chứng `hot_cold` (≥3 phiếu ML) trên ngày chưa nhìn: phải đăng ký trước + mã QD (QD-085 G1 · cổng K4) — em không khuyến nghị.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 23:01:17 «Xem thêm dùm anh nhé em» + hai bài dán kèm | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | thẻ WR trộn hai bộ ghi; PHASE 3 bảy bước; hệ số AI MN/MT = 1,0 | `do_luot_bo_cham_out.txt` · `combo_super.py` · `run_backfill_training.py` |
| `DOC_SAID` | V11281 «combo chỉ còn gộp câu trả lời chính thức» · log «AI_wt=0.1» MN · đề xuất FU-523 v1 (TẮT / đã dừng / không phải lỗi mở) | REPORT_V11281 · nhật ký dịch vụ · `de_xuat_gop/de_xuat_sua.py` |

**Lệch (finding bắt buộc):** `DOC_SAID` (V11281 · log · đề xuất v1) ≠ `CODE_DID` ở bốn chỗ — đã nêu, sửa mô tả ở bản này, sửa đề xuất ở FU-523 v2.

TanPhatAI cần làm: FU-523 → `READY_TO_BUILD_UI_TEST_ONLY` (v2 sau 07:05 06/12 — không duyệt ảnh v1); FU-524 ghi mô tả mới «bỏ ba lớp sau bước gộp, giữ PHASE
3»; ghi nhận thẻ «… WR» trộn hai cách đếm (V11285 mục 3.2); không có mã đi trước tài liệu.
