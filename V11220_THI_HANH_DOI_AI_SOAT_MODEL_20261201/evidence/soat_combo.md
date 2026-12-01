# Soát combo-super (nhánh soát chỉ đọc, 01/12/2026)

> Tầng (RM-12): `REPORT_PROVEN` — đọc mã local (khớp VPS) + DB VPS `mode=ro` + journal (giữ từ 24/11 20:30). Cửa sổ DB 02/10 → 01/12 = 61 ngày × 3 miền =
> 183 lượt combo. Script tái lập: `soat_combo/q1…q8`. Agent chính tự kiểm lại trong mã: cổng §AB-D giao pool với roster từng miền (`combo_super.py:1292-1313`),
> gọi AI riêng (`combo_super.py:1143-1156`), thiếu nhánh openrouter (`ensemble_voting.py:87-110`), cầu luật ghi cứng `'soft'` + `now()` (`knowledge_weights.py:307-308`).

## (a) Giải thích

1. **Chọn số thế nào.** Mỗi lượt, mỗi miền: chấm 4 ML + các AI mà roster miền đó cho phép; điểm = tỉ lệ trúng bạch thủ (2×7 ngày + 30 ngày)/3; lấy 3 model
   điểm cao nhất, bắt buộc ≥ 1 ML và ≥ 1 AI. Rồi tự chạy lại 4 ML và **tự hỏi lại** AI đã chọn (không dùng câu trả lời chính thức), trộn điểm, ra 2 số, nộp
   như 1 phiếu trong bảng tổng `/du-doan`.
2. **Có lấy AI ngoài đội không?** So với roster đang chạy (trước V11220): không — 0/183 lượt. So với đội 3 AI của QD-087: MN dùng claude-sonnet-4-6 38/61
   ngày; glm-5.1 được chọn 47 lần ở MT/MB nhưng lần nào cũng hỏng.
3. **GPT không dùng được trong combo.** gpt-oss-120b được chọn 80 lần, chưa chạy được lần nào (thiếu đường lấy khoá OpenRouter) ⇒ 54/183 lượt chỉ còn ML;
   MT 34/61 ngày. **Đã sửa V11220.**
4. **Không ghép đúng câu trả lời chính thức.** Phần AI khác câu chính thức của chính model đó 136/150 lần; phần ML ở MB khác bản chính thức 195/244 lần (chạy
   ML không có dữ liệu cùng ngày).
5. **Số thứ hai thường không do model chọn.** 19/20 lượt 25/11 → 01/12 bị chèn bắt buộc một số từ «luật đào»; 14/19 lượt số chèn là số không model nào chọn.
   Đặt `MINED_RULES_MODE='off'` (câu 14b) KHÔNG tắt được đường này.
6. **Sau khi đổi roster:** combo tự bỏ sonnet và glm; nếu chưa sửa khoá OpenRouter thì chỉ còn 2 AI (dưới sàn §59) — đã sửa cùng V11220.
7. **Ảnh hưởng số official:** combo là 1 phiếu; bỏ phiếu combo thì top-1 đổi ~10/183 ngày (MN 2 · MT 5 · MB 3 — ước lượng).

## (b) Bằng chứng (trích)

| Khẳng định | Nguồn |
|---|---|
| Pool ML 4 · pool AI 5 (trước V11220): sonnet · flash · opus · glm · gpt-oss (2 cuối qua openrouter) | `combo_super.py:64-69, 74-138` |
| Pool AI giao roster (CORE+CHALLENGER, trừ cách ly); journal `[COMBO_ROSTER_GATE]` khớp | `combo_super.py:1292-1313`; `_v11185_roster_goi_token.py:256-354` |
| Điểm: `model_daily_eval.bt_hit`, bỏ lượt rỗng + shadow | `combo_super.py:321-388, 391-425` |
| Top-3 lấy từ `wr_dict` gồm cả model chưa đủ 5 lượt (FU-265) | `:246-247, 1323-1335` |
| ≥ 1 ML / ≥ 1 AI bằng cách thay suất thứ 3 | `:1337-1343` |
| ML chạy lại không truyền dữ liệu cùng ngày | `:985-998` so `scheduler.py:2023-2055` |
| AI gọi mới `execution_class='combo_super'`; vân tay chứa execution_class ⇒ không dùng lại câu chính thức | `combo_super.py:1143-1156`; `gpt_analyzer.py:6862-6880` |
| Trọng số AI: MN/MT 1,0; MB 0,10–0,50 | `combo_super.py:1604-1645` |
| Chèn số luật P1: tối đa 3 đuôi từ luật đào, chế độ `'soft'` + ngày `now()` cứng; `pattern_rules` 160/160 `is_active=0` | `knowledge_weights.py:304-326`; `combo_super.py:2158-2215` |
| Câu chính thức có trước khi combo chạy ở 272/277 lượt chọn | so `created_at` |
| meta-learning + lstm luôn nhận xác suất 0,5 (journal `probs=[0.5,0.5,0.5]`) | `meta_predict.py:272`; `lstm_predict.py:342` vs `combo_super.py:1013` |

## (c) Lỗi

| # | Mức | Lỗi | Đổi số official? | Theo dõi |
|---|---|---|---|---|
| 1 | CAO | Khoá OpenRouter thiếu ⇒ gpt-oss/glm không bao giờ gọi được | Có | FU-483 — **đã sửa V11220** |
| 2 | CAO | Đường chèn số luật bỏ qua `MINED_RULES_MODE`, ép số luật vào 2 số ra | Có, gần như mọi lượt | FU-491 |
| 3 | TB | AI là lần gọi thứ hai, khác câu chính thức 136/150 | Có | FU-492 |
| 4 | TB | ML của combo ở MB lệch bản chính thức 195/244 | Có | FU-492 |
| 5 | TB | FU-217 mở rộng: meta-learning cũng nhận 0,5 phẳng | Có | FU-492 |
| 6 | TB | FU-265: 4 ô chọn model < 5 lượt đã xảy ra (25/11 MB · 26/11 MN · 26/11 MT · 27/11 MB) | Có | FU-492 |
| 7 | THẤP | FU-474: phần `meta` trong lý giải rỗng 63/183 | Không | FU-474 |
| 8 | THẤP | Nhánh chết / chú thích lệch mã (`REGION_SCORING.ai_weight_mult` chỉ in; thưởng ≥ 3 ML, chống bầy đàn không thể kích hoạt khi chọn ≤ 2 model mỗi loại) | Không | FU-492 |

## (d) Đề xuất (chưa áp dụng ngoài E1)

- **E1 — sửa khoá OpenRouter** (`ensemble_voting.py`) — **đã làm V11220**. Lưu ý: hạn cứng combo 300 s (`scheduler.py:41, 5155-5163`), gọi AI tuần tự;
  gpt-oss p50 25–39 s, p90 182 s, max 228–710 s ⇒ có thể TIMEOUT một số ngày (FU-483 theo dõi).
- **Phương án owner quyết (khuyến nghị):** combo dùng lại câu trả lời chính thức đã lưu trong `predictions` (có sẵn trước combo ở 272/277 lượt) ⇒ bỏ hẳn chuyện
  khoá, độ trễ, lỗi #3; đổi phần số AI của combo.
- **E2 — một nguồn sự thật cho pool AI** (dựng từ roster + registry, bỏ `AI_MODELS` tĩnh; sửa kèm `_v11210` K8 · `_v10985_bang_chung.py:151-152`).
- **E3 — FU-265:** nhóm đủ mẫu đứng trước khi chọn top-3; ghi `COMBO_AI_POOL_BELOW_FLOOR` khi pool AI < 3; không lấy model ngoài roster lấp chỗ.

**Chưa kiểm được:** mức đổi số official do từng lỗi riêng (cần phát lại) · tần suất chèn số luật trong 60 ngày (không lưu DB, journal chỉ 20 lượt) · FU-265
4 ô là cận dưới.
