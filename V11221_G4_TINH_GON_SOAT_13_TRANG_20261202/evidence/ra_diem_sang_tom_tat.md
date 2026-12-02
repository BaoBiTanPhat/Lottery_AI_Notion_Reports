# Rà điểm sáng — tóm tắt (V11221 · 02/12/2026 · CHỈ ĐỌC DB VPS · tầng REPORT_PROVEN)

**Câu owner (02/12 sau 00:45):** «Có phát hiện nào tốt , kết hợp , đúc kết , hợp nhất để đưa vào final tinh gọn cuối cùng không em? … nếu tốt, có thể áp dụng và
xử lý luôn để có hiệu quả ngay nha em. xem lại thật kỹ và tỉ mỉ nha em.»

**Kết luận: không ứng viên nào đạt.** 218 khung nhìn đã thử; 0 đạt đủ 5 tiêu chí đăng ký trước; 0 qua tiêu chí 2 (tiền dương + z ≥ 2 + p Holm < 0,05).
Không có gì để «áp dụng ngay» cho tỉ lệ trúng / tiền — đúng với QD-085.

## Tiêu chí (đăng ký TRƯỚC khi tính, không đổi)
(1) mỗi miền ≥ 120 miền-ngày chạy thật sau khi ra đời · (2) tiền theo nháy gộp > 0 VÀ z so nền ≥ 2 VÀ p Holm (trên toàn bộ khung nhìn) < 0,05 ·
(3) trên nền cả 3 miền, hoặc ≥ 2 miền và miền còn lại z > −1 · (4) trên nền ở cả hai nửa giai đoạn · (5) McNemar so official trên ngày khác nhau p < 0,05, cùng hướng có lợi.

## Cách đo
Một dòng/miền/ngày (trùng ⇒ dòng tạo sớm nhất); chỉ dòng tạo TRƯỚC giờ xổ (MN 16:15 · MT 17:15 · MB 18:15); không dòng chấm lại / backfill; chỉ sau ngày
ra đời. Trúng = số về lô ở bất kỳ đài nào của miền; nền từng ngày = 1 − C(100−D,k)/C(100,k) (D = số đuôi khác nhau). Tiền theo nháy 50 điểm/số/đài,
18k MN·MT · 27k MB, trả 98k/nháy, vốn theo số đài đúng ngày. VIF đo lại trên chính từng chuỗi (0,84–1,17; chỉ dùng khi > 1). Mỗi phương pháp xét 2 khung
nhìn: BT (số thứ nhất) và ST (hai số đầu).

## Đã thử (218 khung nhìn)
predictions — từng model (official/chuỗi và shadow) 128 · du_doan_test_bundles — 29 họ lane 58 · mb_experimental_preview_shadow 16 · biến thể v10765
TÍNH LẠI từ dòng predictions trước giờ xổ 8 · v10789 selector (không backfill) 6 · official final_bundles 2.

## Điểm sáng từng thấy — đo đúng thì không còn
- **v10765 wplur_rf2_ml** (bảng lưu ghi MN +123,8 tr): tính lại từ dữ liệu có trước giờ xổ, sau ngày ra đời 06/07 — song thủ MN +113,1 tr (z +2,36) nhưng
  MT −56,9 · MB −88,7 ⇒ gộp −32,5 tr, z +0,81; không lặp lại ở miền khác.
- **lane HYBRID_V1 bạch thủ** (+165,9 tr, z +2,26 — cao nhất): MN chỉ 59 ngày (lane MN nghỉ 06/07) ⇒ thiếu mẫu; p Holm 1,00.
- **combo-no-token bạch thủ MT** +128,3 tr (z +2,57) nhưng MN −54,1 · MB −48,0 ⇒ trượt tiêu chí 3.
- **deepseek-reasoner song thủ** (đủ mẫu, z +2,00, McNemar 82–56 p 0,033) — p Holm 1,00; model đã ngừng từ 13/09 (hết tiền).
- **lane nghiệm thu «bản mới»** bạch thủ +5,8 tr, z +1,37, McNemar 45–39 p 0,586.
- 3/218 khung nhìn có McNemar p < 0,05 — ít hơn mức ~11 khung nhìn kỳ vọng do may khi thử 218 lần.

## Không đưa vào (và vì sao)
- v10772 (MB, 15 biến thể) và v10765 GIÁ TRỊ LƯU: bảng bị tính lại sau giờ xổ (computed_at), không chứng minh được lọc 1 ⇒ v10765 tính lại từ đầu vào
  trước giờ xổ (ở trên); v10772 chỉ có MB ⇒ trượt tiêu chí 1 dù tính cách nào (số lưu từ 14/07: random-forest −67,1 · rf_cond −42,6 · wplur_rf2_cond −62,2 tr).
- experimental_preview_shadow V67/V70/V73 (EXPLOIT · CONSENSUS · HYBRID): dòng trước giờ xổ bị ghi đè lúc 19:00 (V77) ⇒ 0–2 dòng; bản trước xổ của
  cùng lane trong du_doan_test_bundles ĐÃ chấm (ở trên).
- consensus_freeshadow · output_final_lab · rescue_candidate · v10821 total_v2 (ghi 20:50–22:45), v10829 rule_cond (21:00), v10801 mark A/B (19:05),
  v10869 roster A/B (tính lại), slice_recommendation (17:55 — chỉ MB trước xổ): không có dòng trước giờ xổ đủ 3 miền; phần lớn đã rút lại (RL-057/059/061/064).
- 180 phương pháp /choi (V11214) và tổ hợp top-3 (V11219) — không làm lại: V11214 cách lời nhất chỉ bằng mức may nhất khi cả 180 cách đoán bừa (p 0,179);
  V11219 tổ hợp top-3 trên ngày chưa từng thấy hạng 12/32.

## Tái lập
`r10_danh_gia.py` (chạy trên VPS, chỉ đọc) → `r10_out.json.txt` · `r11_bang.py` → `r11_bang_out.txt` · `r12_chi_tiet_out.txt` · bảng `tom_tat_bang.md`.
Kiểm kê nguồn: `r00` · `r01` · `r02` · `r03` (+ `_out`).
