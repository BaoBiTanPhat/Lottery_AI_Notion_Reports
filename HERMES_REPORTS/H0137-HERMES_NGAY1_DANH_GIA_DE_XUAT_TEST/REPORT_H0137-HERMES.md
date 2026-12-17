# H0137-HERMES — ĐÁNH GIÁ NGÀY 1 (17/12): VÌ SAO TRÚNG/TRƯỢT · MẠNH/YẾU · ĐỀ XUẤT TEST

**Ngày:** 17/12/2026 18:55 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0137-HERMES

---

# ĐÁNH GIÁ NGÀY 1 (17/12/2026) — VÌ SAO TRÚNG/TRƯỢT · MẠNH/YẾU · ĐỀ XUẤT TEST

> Đã chấm lúc 18:50 (chạy tay trước mốc 19:42; 19:42 chạy lại không trùng). Số 12 luồng từ `hermes_eval`/in.
> n = 1 ngày, 3 kỳ miền → chỉ nhận xét, **không kết luận lợi thế** (RM-04).

## 1. Kết quả 12 luồng (ngày 1)

| luồng | P/L | BT | ghi chú |
|---|---:|---|---|
| **FINAL MAJ3_BASE** | **+9.550.000đ** | 1/3 | ROI +64,5% · phủ 3/3 · Lô2 1/3 · X2 1/3 |
| SHADOW GPTOSS_BASE_MAJ | +9.550.000đ | 1/3 | giống FINAL hôm nay |
| AI_MAJORITY · AI_WEIGHTED · GPTOSS_ONLY · CLAUDE_ONLY · GEMINI_ONLY | +9.550.000đ | 1/3 | cùng số MN/MT/MB |
| GPT5_ONLY | **+14.500.000đ** | 1/3 | hơn nhờ lô2 MB 🟡 (1/2) → +2,15M |
| KIMI_ONLY | **+14.450.000đ** | 1/3 | hơn nhờ lô2 MT 🟡 (87-14, 14 về) → −1,1M thay vì −6M |
| GOC_FREQ7 | −5.000.000đ | 0/3 | |
| GOC_FREQ14 | −50.000đ | 0/3 | |
| BASELINE (tần suất 30 ngày) | −5.000.000đ | 1/3 | MN BT 12 ✅ nhưng lô2 🟡 |

## 2. Nguyên nhân trúng / trượt

- **MN (nguồn lãi duy nhất):** 5/5 AI + baseline cùng đề xuất **57-12** → **57 về 3 nháy** (An Giang `14157` · Bình Thuận `157` · Tây Ninh ĐB `465157`) + đề Tây Ninh 4,75M; 12 về 1 nháy (Bình Thuận `912`). → mọi luồng +18,35M.
  ↳ Vì sao trúng: **đồng thuận 5/5 + may** (57 nằm ở cả 3 đài — hiếm; ngoài ra dự đoán dùng dữ liệu thiếu 16/12).
- **MT (trượt):** 3/5 AI 87-76, gpt-5-mini 49-76, kimi 87-14 → 87/76 không về → trượt; 14 có về → KIMI_ONLY lô2 🟡 (chỉ mất 1,1M thay vì 6M).
- **MB (trượt):** 4/5 AI 04-19 (gpt-5-mini 04-08) → 04 không về (ĐB Hà Nội `92737`); 08 về → GPT5_ONLY lô2 🟡 (+2,15M).
- **Chênh lệch giữa các luồng (GPT5/KIMI hơn) chỉ là lô2 ăn 1 số phụ — không phải ưu thế thật.**
- **Nền 60 ngày — đồng thuận & trúng (180 ô, 5 AI, ngày–miền):**
  5/5: **6/19 = 31,6 %** · 4/5: **23/43 = 53,5 %** · 3/5: **30/80 = 37,5 %** · 2/5: **16/38 = 42,1 %**
  ⇒ **không đơn điệu** (5/5 thấp hơn 4/5 — n nhỏ, chưa kết luận; giả thuyết: 5/5 xảy ra khi các model bám cùng «số hot»).

## 3. Mạnh / yếu

**Mạnh**
- Hạ tầng ngày 1 chạy đúng: 13 bundle/miền, đủ 5 sản phẩm, đúng giờ, 0 lỗi, tele gửi, chấm đủ 12 luồng.
- MAJ3_BASE vận hành đúng thiết kế; đồng thuận MN 5/5 → trúng.
- Phát hiện có ích: **oracle gap 23,9 %** (60 ngày: final 40,6 % vs 「có ≥1 AI trúng」 64,4 %) — cần theo dõi.

**Yếu**
- **2/3 miền trượt** (MT −6,0M · MB −2,8M); nếu không có MN thì ngày −8,8M.
- **Chưa có bằng chứng lợi thế**: 60 ngày final BT 40,6 %, z≈1,21; n=1 ngày ROI +64,5 % **vô nghĩa thống kê**.
- Lợi thế của GPT5_ONLY/KIMI_ONLY hôm nay chỉ do partial — đừng nhầm.
- Đồng thuận 5/5 không hơn 4/5 trên 60 ngày → giả thuyết «càng đồng thuận càng tốt» **chưa được chứng minh**.

## 4. Đề xuất test kiểm chứng (sandbox · chưa áp dụng gì)

1. **Tiếp tục đo sống 2 tuần** như đã định (12 luồng, mốc 24/12 & 31/12) — không đổi giữa kỳ.
2. **Test ngưỡng đồng thuận** (4/5 vs 3/5 vs 5/5): mở rộng trên 896 ô đã có (đăng ký trước, chống chọn sau) — xem 5/5 thật sự kém hơn hay chỉ nhiễu.
3. **Tách «BT» khỏi «lô2»** khi so luồng: hôm nay hơn kém chỉ vì partial — báo cáo riêng từng sản phẩm.
4. **T2 same_day lặp** (nếu anh duyệt ~$1–2): hôm nay MT 16:37 có same_day mà BT không đổi.
5. **T5 vá 3 lỗ cổng** (test sandbox trước) · **T4 3 càng ghép** đăng ký trước.
6. **Theo dõi hằng ngày:** oracle gap · per-model hit (5 AI) · per-lane 5 sản phẩm — thêm vào E0.
7. **Giả thuyết mới cần đo:** «5/5 đồng thuận thấp hơn 4/5» — kiểm trên nhiều cửa sổ trước khi tin.

## 5. Kết luận 1 câu

Ngày 1 **lãi nhờ duy nhất miền Nam** (đồng thuận 57 trúng 3 nháy — may); MT/MB trượt; **chưa có bằng chứng lợi thế**, tiếp tục đo đủ 14 ngày + test ngưỡng đồng thuận và oracle gap trong sandbox.
