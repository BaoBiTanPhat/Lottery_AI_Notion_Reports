# V11339 — Rạng sáng 12/12: owner «Sao các model AI dự đoán chuẩn nhiều hit ko lấy, total cách gì?» — đúng với 10–11/12 (11/12 MN cả 3 AI trúng bạch thủ, FINAL chọn 48 của nhóm ML và trượt); FINAL là bỏ phiếu có trọng số (tỉ lệ bạch thủ 30 ngày × strength/10 × nhãn × lane × vị trí) — tính lại khớp điểm đã lưu 0 lệch; phía ML có 6/10 phiếu và trọng số 30 ngày cao hơn ở MN; nhưng cả 133 ngày nghe AI KHÔNG tốt hơn (ngày ≥ 2 AI đồng thuận, MN: số AI trúng 30% · FINAL 38% · nền 43%); nhãn «CHOT_1_SO» của claude bị tính ×1,0 thay vì ×1,5 (12/12/2026)

> ⚠ **ĐÍNH CHÍNH RL-119 — tiêu đề ghi «CHOT_1_SO … bị tính ×1,0 thay vì ×1,5» (V11342, 12/12/2026):** dữ kiện «CHOT_1_SO tính ×1,0, CHOT_HA ×1,5» ĐÚNG; phần «thay vì ×1,5» (ngụ ý đúng ra phải ×1,5) KHÔNG có căn cứ. Trong prompt, «chốt 1 số» dùng cho cả hai nghĩa: bằng chứng mạnh chỉ cho 1 số (`gpt_analyzer.py:595`, nói về confidence) và bậc YẾU strength < 4 (`:397` «TÍN HIỆU YẾU — vẫn phải chốt 1 số», ví dụ strength 3/10 ghi «→ CHỐT 1 SỐ: 12» `:767`); trường `decision` không có danh sách giá trị cho phép. Dữ liệu 01/11 → 11/12: 18 câu CHOT_1_SO của claude có strength 3,4–6,4 (14/18 ở bậc 4–6,9, 4/18 dưới 4, không câu nào ≥ 7); 34/82 câu trả lời của claude dùng nhãn ngoài bộ mã FINAL nhận; tính CHOT_1_SO ×1,5 (R7) không đổi bạch thủ ngày nào. Việc thật là hợp đồng nhãn thiếu danh sách giá trị — đổi thì đổi số ⇒ anh quyết (QD) + quét PRJ-PROMPT-COHERENCE. Chưa quyết định nào của anh dựa trên câu này (FU-531 chờ). Chi tiết: `nhan_claude_strength_1212_out.txt` · `so_cap_cach_total_1212_out.txt` · sổ rút lại (kho riêng) RL-119.

> Phiên: 12/12/2026 00:54 → 01:00 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (DB máy chủ chỉ đọc · đọc mã `main.py` đang phục vụ). Không sửa mã, không đổi số / chấm / quyền / giao diện, không gọi AI.

## 1. Tóm tắt

- **Anh nói đúng về 10–11/12:**
  - 11/12 MN: **cả 3 AI trúng bạch thủ** (claude 78 · gemini 78 · gpt-oss 24), FINAL chọn **48** (random-forest · xgboost · smart-ml · smart-ensemble) và trượt.
  - 11/12 MB: cả 3 AI trúng (78 · 61 · 42), FINAL chọn 66 và trượt. 11/12 MT: claude 78 trúng, FINAL 07 trượt.
  - 10/12 MT: claude + gemini cùng chọn **78** và trúng; FINAL chọn **87** (8 phiếu) và trượt.
- **«Total» tính thế nào** (`main.py:10132-10184`, tính lại từng phiếu khớp điểm đã lưu, 0 lệch):
  - mỗi phiếu = **tỉ lệ bạch thủ 30 ngày của chính model** (chuẩn hoá, tổng = 1) × **strength/10** (model tự chấm) × **nhãn** (CHOT / CHOT_HA ×1,5 · SKIP ×0,7 hoặc ×0,4 · nhãn khác ×1,0) × **lane** (MT lượt AI ×0,95) × **vị trí** (số đầu ×1,0 · số thứ hai ×0,75–0,9); cộng theo từng số, cao nhất thành bạch thủ.
  - 11/12 MN: 48 = 0,0515 + 0,0655 + 0,1091 + 0,0739 = **0,300** (4 phiếu ML); 78 = gemini 0,0966 + claude 0,0195 + combo-super 0,0318 = **0,148**.
- **Vì sao AI thua phiếu:**
  - (1) **Số phiếu:** trong 10 phiếu, 4 ML + smart-ml + smart-ensemble (hai bộ gộp từ chính 4 ML) = **6 phiếu phía ML**; AI 3; combo-super trộn cả hai. Việc «đếm lặp» này đã đo 06/12 (đổi bạch thủ 30/90 ngày) và giữ theo QD-087.
  - (2) **Trọng số 30 ngày ở MN đang nghiêng về ML:** ML 37–57% · AI 20–37% (ở MB thì ngược lại, AI nặng hơn).
  - (3) **claude tự chấm strength thấp** (3,4–4,4 ⇒ ×0,34–0,44) và hay dùng nhãn **«CHOT_1_SO»** (18/33 câu trả lời gần nhất) — mã chỉ nhận «CHOT / CHOT_HA» ⇒ «chốt 1 số» bị tính ×1,0, **nhẹ hơn «chốt hạ» ×1,5**. Phiếu claude ngày 11/12 chỉ nặng 0,0195 (bằng 1/5 phiếu gemini). Chỗ này đã ghi ở phiếu Q12 (mục A1, chờ anh); riêng hai ngày 10–11/12, sửa nhãn cũng không lật kết quả (78 lên ~0,158, vẫn dưới 0,300 · 0,527).
- **Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày:**
  - Tỉ lệ bạch thủ trúng 01/08 → 11/12: MN — FINAL **45,9%** · nhóm AI **39,6%** · nhóm ML 44,2% · nền 43,3%; MT — FINAL 34,6% · AI 37,1% · ML 35,5% · nền 35,3%; MB — FINAL 28,6% · AI 25,1% · ML 23,1% · nền 23,8%.
  - Những ngày **≥ 2 AI cùng chọn một bạch thủ** (đúng trường hợp «AI đồng ý mà không lấy»): MN 50 ngày — số AI trúng **30%**, FINAL cùng những ngày đó **38%**, nền 43%; MT 34 ngày — 38% · 38%; MB 43 ngày — 23% · 28%.
  - Mọi nhóm đều nằm trong dải may rủi quanh nền. Ngày nào cũng có model trúng, model trượt; chọn «model vừa trúng» sau khi biết kết quả là nhìn ngược (PRJ-SELECTION-WINDOW). Trọng số 30 ngày cũng chạy theo nhóm «đang hên» — nên tháng này ML nặng ở MN, AI nặng ở MB.

> ⚠ **ĐÍNH CHÍNH RL-120 — câu «Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày» nói quá (V11342, 12/12/2026):** ba tỉ lệ dưới là tỉ lệ từng nhóm, không ghép cặp theo ngày; ở MT nhóm AI còn cao hơn FINAL (37,1% · 34,6%). So cặp với FINAL trên CÙNG tập ngày, cách «đa số AI»: MN +3 nháy / 106 ngày (z +0,29) · MT +7 / 117 (z +0,79) · MB −4 / 118 (z −0,60) ⇒ CHƯA PHÂN BIỆT ĐƯỢC, không phải «Không». Lý do kỳ vọng không có cách nghe nào trúng hơn về lâu dài là kiểm nguồn xổ 7 năm (QD-085 G1, 90 phép), không phải phép đo 133 ngày. Chi tiết: `so_cap_cach_total_1212_out.txt` · sổ rút lại (kho riêng) RL-120.

## 2. Owner yêu cầu gì (nguyên văn)

- 12/12/2026 ~00:54: *"May rủi ah? Sao các model AI dự đoán chuẩn nhiều hit ko lấy , total cách gì ? các model ML dự đoán sai lại chọn. Kiểm tra kỹ dùm anh nha em"*
- Câu trước (V11338): 12/12 ~00:19 *"… tự nhiên MN và MT dự đoán tệ vậy em? nguyên nhân lý do là gì ? có thay đổi nào ảnh hưởng không em?"*

## 3. Đào bới / phát hiện

1. **Đọc mã chấm FINAL** (`main.py` `generate_final_bundle`, bản đang phục vụ = bản trong kho):
   - Cổng loại phiếu (`:9924-9990`): MN loại model có tỉ lệ bạch thủ 30 ngày < 15% (hoặc WR < 30%), MT < 14% / 28%, MB tắt cổng (QD-087). 05 → 11/12 không model nào bị cổng loại: 21/21 miền-ngày «tổng 10 · được chấm 10», lý do loại rỗng (`chi_thi_1212/cong_loai_phieu_0511.py` — đọc đúng khoá `model_exclusion_reasons` · `quality_filtered_models` · `wr_gate_filtered`; tỉ lệ 30 ngày thấp nhất MN 20%).
   - Trọng số (`get_model_bt_rates`, `database.py:3344`): tỉ lệ «số đầu ∈ số trúng» 30 ngày, chuẩn hoá tổng 1.
   - Điểm phiếu (`:10132-10184`) như mục 1; PP1 giảm hội tụ (×0,85 khi số có ≥ 3 phiếu — 11/12 MN không kích hoạt); PP5 tắt.
2. **Từng ngày 05 → 11/12** (`chi_thi_1212/ai_ml_final_1212.py` mục A — phiếu, strength, nhãn, trọng số 30 ngày, điểm đã lưu):
   - 05–09/12 MN · MT trúng nhờ chính các số nhóm ML dồn phiếu (05/12 MN 69 · 06/12 81 · 07/12 10 · 08/12 62 · 09/12 15; MT 05/12 75 · 07–09/12 76) — AI cùng những ngày đó phần lớn trượt (vd 06/12 MN cả 3 AI chọn 34, trượt; 07/12 MN 97 · 75 · 75 trượt).
   - 10–11/12 đảo lại: AI trúng, nhóm ML trượt (mục 1).
3. **Điểm từng phiếu, đúng số đã lưu** (`chi_thi_1212/giai_thich_diem_1112.py`): 11/12 MN số 48 (4 phiếu, cộng 0,3000) và 78 (3 phiếu, 0,1479); 10/12 MT số 87 (8 phiếu, 0,5271) và 78 (2 phiếu, 0,0821) — nhân lại từng thừa số ra đúng điểm lưu, **0 phiếu lệch**.
4. **Tỉ lệ bạch thủ 133 · 30 · 14 ngày** (mục B; mỗi (ngày, miền, model) một dòng chính thức, tạo trước giờ FINAL; nền = 1 − 0,99^số đuôi của chính ngày đó):
   - 133 ngày MN: claude 49,6% · gemini 33,1% · gpt-oss 37,2% · meta 42,9% · lstm 44,4% · xgboost 42,9% · random-forest 46,6% · smart-ml 45,9% · smart-ensemble 45,9% · combo-super 45,3% · FINAL 45,9% · nền 43,3%.
   - 30 ngày MN: nhóm AI 30,7% · nhóm ML 44,2% · FINAL 43,3% (n nhỏ — chưa được phép kết luận, RM-04).
   - Với ~39 phép so (13 model × 3 miền), một hai model lọt ra ngoài khoảng tin cậy là chuyện bình thường (gemini MN 133 ngày 33,1%, dưới nền) — không phải bằng chứng model đó «hỏng» hay model khác «giỏi».
5. **Ngày ≥ 2 AI đồng thuận** (mục C): MN 50 ngày (FINAL chọn số khác 35/50) — AI 15/50 = 30,0% · FINAL 19/50 = 38,0% · nền 43,0%; MT 34 ngày — 13/34 · 13/34; MB 43 ngày — 10/43 · 12/43.
6. **Nhãn claude:** 33 câu trả lời claude gần nhất có CHOT_1_SO 18 · SKIP 8 · CHOT_HA 4 · DE_XUAT 2 · DU_DOAN 1; gemini CHOT_HA 31; gpt-oss CHOT_HA 18 · SKIP 15. Mã chấm chỉ nhận CHOT / CHOT_HA là ×1,5 ⇒ CHOT_1_SO ×1,0 (Q12_BAN4 mục 2 · A1 đã ghi, chờ anh — FU-531).

## 4. Hướng xử lý và vì sao chọn

- **Không đổi gì khi chưa có anh quyết** (đổi cách bỏ phiếu = đổi số chính thức). Dữ liệu 133 ngày cho thấy không cách cân nào «nghe AI nhiều hơn» hay «nghe ML nhiều hơn» trúng hơn được về lâu dài (QD-085 G1: nguồn xổ không có quy luật).
- Hai chỗ **đáng sửa vì cho đúng, không phải để trúng hơn** — trình anh:
  - **(1) nhãn «CHOT_1_SO» tính như «CHỐT»** (×1,5): prompt bảo model «evidence mạnh chỉ cho 1 số» thì chốt 1 số — mà mã lại tính lời chốt mạnh nhất NHẸ hơn «chốt hạ». Nằm trong Q12 A1 (FU-531).
  - **(2) cân lại số phiếu hai phía** (6 phiếu ML-gộp vs 3 AI): ví dụ tính smart-ml + smart-ensemble như MỘT phiếu, hoặc chia đều hai nhóm. Đây là lựa chọn cân bằng, không phải đòn bẩy trúng; ngày 06/12 anh đã giữ cấu trúc theo QD-087.

> ⚠ **ĐÍNH CHÍNH RL-120 (V11342, 12/12/2026):** «Dữ liệu 133 ngày cho thấy không cách cân nào … trúng hơn được» gán nhầm căn cứ — so cặp 133 ngày chỉ cho «chưa phân biệt được» (đa số AI · đa số ML · 10 phiếu ngang nhau; chỉ MT 10 phiếu ngang nhau z +2,09, không qua ngưỡng Bonferroni); căn cứ cho «không trúng hơn được về lâu dài» là kiểm nguồn 7 năm QD-085 G1. Đề xuất «không đổi gì khi chưa có anh quyết» giữ nguyên. sổ rút lại (kho riêng) RL-120.

> ⚠ **ĐÍNH CHÍNH RL-119 — đề xuất (1) ở trên KHÔNG đứng (V11342, 12/12/2026):** «lời chốt mạnh nhất» sai — «chốt 1 số» trong prompt dùng cho cả bậc tín hiệu YẾU (< 4, ví dụ strength 3/10), còn câu «evidence mạnh chỉ cho 1 số» (`gpt_analyzer.py:595`) nói về confidence, không định nghĩa nhãn CHOT_1_SO. claude dùng CHOT_1_SO ở strength 3,4–6,4; tính nó ×1,5 đổi bạch thủ 0 ngày (R7). Thay đề xuất: anh chọn cách chốt hợp đồng nhãn — (i) liệt kê nhãn cho phép trong prompt · (ii) suy bậc từ strength, bỏ nhãn chữ · (iii) bỏ qua nhãn — cả ba đổi số ⇒ QD. Chi tiết: REPORT_V11342 mục 3 · sổ rút lại (kho riêng) RL-119.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| đo AI · ML · FINAL | — | `chi_thi_1212/ai_ml_final_1212.py` (mới, chỉ đọc) | V11339 | `AI_ML_FINAL=XONG` |
| cổng loại phiếu 05 → 11/12 | — | `chi_thi_1212/cong_loai_phieu_0511.py` (mới, chỉ đọc) — 0 model bị loại | V11339 | `CONG_LOAI_PHIEU=XONG` |
| giải thích điểm phiếu | — | `chi_thi_1212/giai_thich_diem_1112.py` (mới, chỉ đọc) — tính lại khớp điểm lưu | V11339 | `GIAI_THICH_DIEM=XONG · lệch 0` |
| mã · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Phép tính lại từng phiếu = điểm đã lưu (0 lệch) ⇒ cách đọc công thức đúng với mã đang chạy.
- Lọc cửa sổ chọn (PRJ-SELECTION-WINDOW): chỉ lấy dòng dự đoán tạo TRƯỚC giờ FINAL, không lấy shadow; báo cả 133 · 30 · 14 ngày, không chỉ 2 ngày anh thấy.
- Nền đúng cho phép so một số (RM-18): 1 − 0,99^số đuôi của từng miền-ngày.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- `score_breakdown` lưu dạng danh sách chứ không phải từ điển ⇒ lần đọc đầu lỗi; sửa phép đọc nhận cả hai dạng.
- Bản in mục B lần đầu bị cắt dòng — in lại đủ từ tệp kết quả trước khi trích số.
- Mục A của phép đo tìm khoá «exclusion_events» trong khi bản lưu dùng `model_exclusion_reasons` ⇒ câu «không model nào bị loại» chưa được kiểm; viết phép đọc đúng khoá rồi mới ghi (0 bị loại).

## 8. Gỡ về

- Chỉ đọc ⇒ không có gì để gỡ trên máy chủ. Tài liệu: `git revert` commit V11339.

## 9. Theo dõi tiếp

- Anh chọn: **«FINAL giữ nguyên»** · **«sửa nhãn CHOT_1_SO = CHỐT»** (Q12 A1 — FU-531) · **«cân lại phiếu AI / ML»** (nêu cách: gộp smart-ml + smart-ensemble làm 1 phiếu, hoặc chia đều hai nhóm). Hai mục sau đổi số ⇒ QD mới + phiếu cài, cài ngoài giờ cấm.
- Vẫn chờ anh: FU-539 (hạn hôm nay) · FU-524 · FU-541 · FU-542 · FU-496 · quá hạn FU-462 · FU-500.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 12/12 ~00:54 «May rủi ah? Sao các model AI dự đoán chuẩn nhiều hit ko lấy , total cách gì ? các model ML dự đoán sai lại chọn …» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | FINAL = Σ (BT30 × strength/10 × nhãn × lane × vị trí); 10 phiếu (6 phía ML); CHOT_1_SO ×1,0; 11/12 MN 48 = 0,300 vs 78 = 0,148; 133 ngày ngày ≥ 2 AI đồng thuận MN: AI 30% · FINAL 38% · nền 43% | `evidence/ai_ml_final_1212_out.txt` · `evidence/giai_thich_diem_1112_out.txt` · `evidence/cong_loai_phieu_0511_out.txt` |
| `DOC_SAID` | V11338 «trượt 10–11/12 là may rủi» — đúng ở tầm 133 ngày, nhưng thiếu phần «vì sao FINAL bỏ qua số AI» ⇒ nay bổ sung cơ chế · Q12_BAN4 mục 2: «nhãn khác ×1,0 … CHOT_1_SO» = `CODE_DID` (khớp) | `REPORT_V11338.md` · `docs/phien_20261206/fu525/Q12_BAN4.md` |

TanPhatAI cần làm: ghi V11339 — owner hỏi vì sao FINAL bỏ số AI trúng 10–11/12: FINAL bỏ phiếu có trọng số (BT 30 ngày × strength × nhãn × lane × vị trí), phía ML 6/10 phiếu + trọng số 30 ngày cao hơn ở MN; claude «CHOT_1_SO» bị tính ×1,0; nhưng 133 ngày nghe AI không tốt hơn (MN ngày ≥ 2 AI đồng thuận: AI 30% · FINAL 38% · nền 43%). Chờ anh chọn: giữ / sửa nhãn CHOT_1_SO (Q12 A1, FU-531) / cân lại phiếu AI-ML. Mã đi trước tài liệu: không.
