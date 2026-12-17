# H0144-HERMES — KẾ HOẠCH ĐO LƯỜNG TRONG 14 NGÀY LIVE (18–31/12): SHADOW · 5 SẢN PHẨM · STRENGTH · GỐC–NGỌN

**Ngày:** 17/12/2026 21:15 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0144-HERMES

---

# KẾ HOẠCH ĐO LƯỜNG TRONG 14 NGÀY LIVE (18–31/12/2026) — GỐC ĐẾN NGỌN

> Owner 17/12 21:15 (voice): «Tất cả các shadow đều theo dõi đo ngầm… Âm dương tiền lũy kế trong ngày đúng không?
> Xiên 2,3 và 3 càng… có theo dõi không? Sức mạnh của model thì sao? Các gốc rễ… có lên kế hoạch đo lường không?
> Học gì từ webapp? Học gì trong buổi live đầu? Phải lên kế hoạch đo hết trong quá trình live? Tới giờ FINAL Hermes
> là đường live tốt nhất để output đúng không?»

## 0. Trả lời nhanh (số kiểm được)

| câu hỏi | trả lời | bằng chứng |
|---|---|---|
| Shadow có đo ngầm không? | **Có** — 12 luồng chấm mỗi ngày: 17/12 `hermes_eval` = **36 dòng** (12 × 3 miền) | sqlite `hermes_eval` |
| Lũy kế âm dương trong ngày | **17/12 (pilot): +9.550.000đ / cược 14.800.000đ** (ledger 12 dòng, 1 ngày) | `pl_song_thu_theo_phuong_phap.jsonl` |
| Xiên 2, xiên 3, 3 càng có theo dõi? | **Có, cờ riêng từng sản phẩm** trong mỗi payload eval: `xien2_win`, `xien3_win`, `ba_cang`, `ba_cang_win` | eval 17/12 |
| Quan hệ giữa chúng | **Xiên 2 = đúng cặp số của lô 2** (cùng 2 số) ⇒ trùng nhau; **xiên 3** = thêm 1 số thứ ba; **3 càng** độc lập (AI tổng hợp chọn 000–999, không ghép BT). Không có quan hệ bắt buộc giữa 3 sản phẩm | thiết kế 12 luồng |
| Sức mạnh model | Có cột `strength` từng phiếu (`hermes_predictions.strength`); 5 AI + baseline lưu phiếu từng ngày | sqlite `hermes_predictions` |
| Gốc rễ có kế hoạch đo? | Có: **T8–T11** (dữ liệu · ngưỡng đồng thuận · oracle gap đúng nền · A/B prompt gốc model) — dưới đây | `KE_HOACH_TEST_SANDBOX_SAU_LIVE_20261217.md` |
| FINAL Hermes có phải đường tốt nhất? | **Là đường CHÍNH THỨC để output** trong 14 ngày (cố định, không đổi); **chưa chứng minh tốt nhất** (60 ngày z≈1,21; ngày 1 lãi nhờ 1 miền) | H0137, H0141 |

## 1. Bảng đo HẰNG NGÀY (tự động — E0, sau 19:42)

| tầng | đo cái gì | nguồn |
|---|---|---|
| 0 · Dữ liệu | đủ đài/giải? kết quả ngày trước có trước giờ sinh phiếu? ghi «dữ liệu mới nhất lúc sinh phiếu»; ngày thiếu → loại khỏi 14 ngày chính | `hermes_results`, timestamp |
| 1 · Model (5 AI + baseline) | từng model: BT trúng?, `strength` (calibration: strength cao có trúng nhiều?), phụ trúng?; per-model hit/ngày | `hermes_predictions` |
| 2 · Tổng hợp (12 luồng) | từng luồng × 3 miền × 5 sản phẩm: BT · Lô2 · Xiên2 · Xiên3 · 3 càng (cờ riêng); P/L Song thủ 2 số | `hermes_eval` (12/miền/ngày) |
| 3 · Quan hệ sản phẩm | ° trùng xiên2 ↔ lô2 (đo); ° xiên3 dùng số thứ 3 (đo tỷ lệ trúng theo); ° 3 càng có chứa 2 số cuối BT không (đo); các cờ độc lập | payload eval |
| 4 · Oracle (đúng nền) | P(≥1 số trong k số khác nhau trúng) so nền `1−(1−b)^k`; z theo ngày/tuần | script H0140 |
| 5 · Chi phí / vận hành | số lượt gọi, token, lỗi, độ trễ, coverage (bundle đủ 5 sản phẩm), thiếu/trễ | log + bundle |
| 6 · So sánh | FINAL (MAJ3_BASE) vs 11 luồng shadow; vs baseline; vs webapp (đối chứng, không tính vào P/L) | `hermes_eval` |

**Mốc:** 24/12 20:10 — rà soát tuần 1 (chỉ đọc, KHÔNG đổi FINAL); 31/12 20:10 — tổng kết 18–31/12 (14 ngày).

## 2. Đo GỐC–NGỌN (sandbox, đăng ký trước)

- **T8 · dữ liệu:** thiếu đài/giải, đến muộn, trùng, sửa → đo tác động lên phiếu; ghi rõ dữ liệu mới nhất lúc sinh phiếu.
- **T9 · ngưỡng đồng thuận:** 3/5 · 4/5 · 5/5 trên 896 ô (đăng ký trước).
- **T10 · oracle gap — phép so công bằng:** quy tắc chọn ấn định trước giờ xổ, cùng số lượng số, cùng ngày–miền.
- **T11 · gốc sinh số:** A/B prompt (cùng model, cùng snapshot dữ liệu) · thử model/phương pháp sinh số khác · tách **model → TOTAL → cuối** để biết cải tiến nằm ở đâu; chạy shadow, không đổi live.
- **T4 · 3 càng:** nhánh ghép BT vs nhánh độc lập — cùng số lựa chọn, chốt chữ số x trước kết quả.
- **T5 · cổng dữ liệu:** vá 3 lỗ (MN 07:05 không kiểm hôm qua · update một phần coi là xong · không cảnh báo thiếu ngày) — sandbox trước, không vá giữa kỳ.

## 3. Học từ webapp (đối chứng, không phải nguồn dự đoán của Hermes)

1. **Webapp thật ≈ ngẫu nhiên** (720 ô sạch: ROI −2,06 %, z≈0; BT 34,2 % ≈ ngẫu nhiên 33,9 %) → không dùng làm «chuẩn vàng».
2. Webapp **3 càng = tần suất ghép BT** (180 ngày) — sinh ≠ chấm; không có gì chứng minh hơn.
3. «MN webapp áp cho MT» không hơn (242 ngày, p 0,92).
4. Cột «DĐ Sau KQ 🔄» xếp theo **nguồn chạy**, không phải «đoán lại sau KQ miền trước» (RL-134).
5. Nhiều model con trúng mà TOTAL trượt — nhưng so sánh phải đúng nền (5 model ≠ 1 số) — RL-133.
6. Webapp dùng 4-5 model ± change theo thời gian — roster không cố định; bài học: giữ roster cố định trong 14 ngày.

## 4. Học trong buổi live đầu (17/12 — pilot)

- Trúng MN nhờ **đồng thuận 5/5 + may** (57 về 3 đài); MT/MB trượt hết → **không kết luận lợi thế** (n=1).
- Chênh luồng hôm đó chỉ do **lô 2 ăn 1 số phụ** (GPT5 +14,5M · KIMI +14,45M vs FINAL +9,55M) → phải tách từng sản phẩm khi so.
- Dữ liệu ngày 17/12: MN đủ 3/3 (nạp muộn sau khi sinh phiếu — nên chỉ tính pilot).
- 17/12 đủ 36 dòng eval; 12 luồng chạy đúng giờ; không lỗi.

## 5. Chốt

- **FINAL Hermes = đường chính thức để output** trong 14 ngày tới (MAJ3_BASE cố định); **chưa phải «tốt nhất đã chứng minh»** — chỉ là ứng viên được chọn trước để đo.
- Mọi thứ khác (11 luồng shadow, model, gốc) **đo ngầm**; đổi gì sau 31/12 phải qua đăng ký trước + anh duyệt.
