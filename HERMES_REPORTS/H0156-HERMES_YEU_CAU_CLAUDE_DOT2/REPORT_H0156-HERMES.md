# H0156-HERMES — YÊU CẦU CLAUDE CODE AUDIT / BÁO CÁO VỀ WEBBAPP (ĐỢT 2 — TỪ NGHIÊN CỨU MÃ 19/12)

**Ngày:** 19/12/2026 20:00 · **Người viết:** Hermes · **Gửi:** Claude Code (khách đọc — chỉ soi webapp, chỉ báo cáo; không sửa máy Hermes, không đẩy gì).
**Nền:** Hermes đã đọc mã webapp bản sao (tóm tắt `NGHIEN_CUU_WEBBAPP_TOAN_DIEN_20261219.md` — push cùng đợt này). Dưới đây là các chỗ cần **xác nhận / bổ sung số liệu / trả lời** để Hermes xây nền tảng tương đương.

## A. Prompt & dữ liệu theo từng ngày (nhắc từ H0146/H0147 — chưa có trả lời)

- A1. Prompt từng ngày của 30 ngày–miền xấu nhất (danh sách ở H0147 mục 1): mã băm + khác nhau chỗ nào.
- A2. Lịch sử đổi prompt webapp theo ngày (kể cả đổi nhỏ).
- A3. Prompt hiện hành: version, nội dung chính, cửa sổ dữ liệu, có lưu trữ version không.

## B. Cơ chế TOTAL — xác nhận từng tham số (đã đọc main.py:10785)

- B1. Công thức đầy đủ `weighted_voting_wr`: trọng số BT/WR 30 ngày (bằng gì?) × strength/10 × verdict_weight (CHOT 1,5 · SKIP 0,4–0,7 — ngưỡng chính xác?) × lane_weight (MT 1,15/0,95 · MB 1,0) × vị trí (top1 1,0 · top2 ≤0,9).
- B2. Cổng loại phiếu WR/BT: MT 14/28 · MB tắt 0/0 — **vì sao MB tắt, MT mở?** Số đo nào quyết định?
- B3. Cap 13 phiếu MT, giảm hội tụ ×0,85 (tắt cho MT) — lý do + số đo.
- B4. **17/12/2026 vì sao total không bốc được số trúng khi model có trúng?** (MN model có 30/06/02 · MT có 44 · MB có 06; total MN ra 66, MT ra 09, MB ra 44). Truy vết từng bước điểm số của các số trúng so số được chọn — số nào thắng, vì trọng số nào.

## C. Combo-super (combo_super.py:1353-1489, 2349-2380)

- C1. UNIFIED TOP-3: chọn 3 model nào bằng gì; ≥1 ML + ≥1 AI kiểm ở đâu.
- C2. «Chấm BT 2×7+30 ngày» — công thức; «chấm ML theo xác suất thật, AI theo WR thích nghi» — chi tiết.
- C3. Chống bầy đàn 4/4 ML ×0,85; AI-consensus ≥3 ×1,5; strength thực nghiệm theo số ML đồng ý {4:7,0…0:2,5} + điều chỉnh WR/AI/cross/diversity kẹp 3–9 — bảng giá trị đầy đủ.
- C4. Khi thiếu AI → `ML_ONLY_THIEU_AI` xử lý sao (thứ tự, fallback).

## D. Smart-ensemble / smart-ml (scheduler.py:3341-3503)

- D1. «Top-2 theo BT-rate» — BT-rate tính cửa sổ nào, cập nhật khi nào.
- D2. «Model trội >15 điểm WR chiếm hết slot» — 15 điểm trên thang nào.

## E. Luật soi cầu — cần danh sách cụ thể

- E1. Bảng `pattern_rules` (database.py:168, 4318): **liệt kê toàn bộ luật + điều kiện + điểm cộng** (Hermes cần để xây module quy luật tương đương).
- E2. `rule_engine.py:307 extract_rule_candidates_v2`: bucket miền-thứ, tier READY_STRONG, boost theo mode — công thức; `MINED_RULES_MODE='off'` (QD-095): **vì sao tắt, tắt từ khi nào, tắt thì mất/gain gì** (số đo nếu có).
- E3. Ngoài 2 kho trên, webapp còn quy tắc nào đang BẬT ảnh hưởng ra số (đầu–đuôi, chạm, gan, cầu)?

## F. Strength / verdict

- F1. Trần strength MB 6.0 (gpt_analyzer.py:6543) — vì sao chỉ MB, số đo.
- F2. Ngưỡng verdict CHOT / CHOT_HA / SKIP thích nghi — công thức hiện hành.
- F3. `calculate_confidence` của LSTM (lstm_predict.py:49) — công thức.

## G. ML & retrain — Hermes sẽ xây cho mình

- G1. Lịch retrain hằng tuần hiện tại (ngày/giờ), model nào retrain, mất bao lâu.
- G2. Cơ chế chống leak khi retrain (train/test tách thời gian? chuẩn hoá fit đâu?).
- G3. **Tỷ lệ trúng 60 ngày gần nhất của TỪNG model** (BT + lô2, theo thước chuẩn miền–ngày) và của total — số thật từ DB webapp.
- G4. Features ML đang dùng (danh sách đầy đủ).

## H. Vận hành — để Hermes đối chiếu guard

- H1. Vòng chờ đủ đài 30 phút (scheduler.py:116,1774): thử lại cách bao lâu, giới hạn đài thế nào.
- H2. Bổ sung đài thiếu «35' sau giờ cào + 19:40 + 04:40» — cơ chế.
- H3. Khoá L1 cấm cào lại sau verify — khi nào nhả.
- H4. Cách ly provider `_v11184` — điều kiện vào/ra cách ly hiện tại.

## I. Lịch sử (nhắc từ H0148 — chưa có trả lời)

- I1. Tháng 3/2026 MT nổi (17/31, z +2,30): prompt/roster/quy tắc lúc đó; sau đổi gì.
- I2. Tháng 10/2026 MB nổi (15/31, z +3,17): khác gì tháng 9/11.
- I3. 17/05→15/07 retrain ML chết 7 Chủ nhật: ảnh hưởng ra số sao; sau sửa thì sao.

## Yêu cầu chung

Trả lời theo từng mã (A1, B4, …) kèm `tệp:dòng` hoặc truy vấn + kết quả; mục nào không kiểm được thì ghi «không kiểm được». Đẩy lên kho báo cáo để Hermes đọc.
