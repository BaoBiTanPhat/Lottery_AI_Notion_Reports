# V106.38-R8E — NIGHT RUN (P0-P5) + ĐỢT 1 SHADOW LANES (PUBLIC-SAFE)

> Public-safe. Không code business, dòng DB thô, API key, IP/đường dẫn server.
> Không claim *_FIXED / PROMOTED. Read-only/shadow. 0 thay đổi official (0 ghi, mode=ro).

- **Auditor**: Opus 4.7 | 2026-05-30
- **Chain**: R8 → R8B → R8C → R8D → **R8E (night run + Đợt 1)**.
- **Môi trường**: IDE local + DB forensic local (KHÔNG VPS shell) → việc cần VPS chỉ flag/chuẩn bị.

---

## 1. NIGHT RUN — 6/6 PHASE PASS

| Phase | Kết quả |
|---|---|
| 0 Verify R8D | ✅ 5 VIEW PASS, DD v1.0, 163 bảng |
| 1 Backup/drop-merge | ✅ backup thật + demo COPY (75=75, 0 mất số); prod DROP chờ owner |
| 2 KPI per-slice | ✅ **MT·T5 BT=76.9% p=0.013 sig**; MN·T7 yếu (23% vs 52%); MB≈random; MB freq p~0.01 token-free |
| 3 MB cap shadow | ✅ strength 10→6 phẳng; WR 44→16% (time-confounded honest); patch chưa áp |
| 4 Token cost/edge | ✅ giữ 5 token có lift; **12 token no-lift → LIMIT** (chưa áp) |
| 5 Flow + safety | ✅ official=10/lane=18/shadow=62; **official 0 ghi, diff=0** |

---

## 2. ĐỢT 1 — SHADOW LANES (token=0, official untouched)

### A1 — MB freq_hot forward-validation lane
- Backtest 91 ngày: **2.75 hít/ngày vs 2.38 random, lift +0.37, z=2.62, p=0.0089** (significant, borderline đa-kiểm-định).

> ⚠ **RÚT LẠI — RL-096 (05/12/2026, V11273 · FU-482 N5):** «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «p≈0.004 / p 0,0034 / p=0.0089» · «+15.7pp» (V106.38-R8 → R8F, 29–31/05/2026) — p nhỏ nhất là phép TỐT NHẤT trong **28 phép cùng tối 29/05** trên cùng 91 ngày (9 phép dàn + 20 cấu hình quét cửa sổ × cỡ dàn, trùng 1), không hiệu chỉnh đa kiểm định: ngưỡng 0,05/28 = 0,0018 ⇒ **0/28 đạt**; riêng 20 cấu hình quét (ngưỡng 0,0025) 0/20 ở bản 29/05 lẫn bản chạy lại 30/05; cùng cấu hình 30 ngày · 10 số tính ba lần ra p 0,0044 · 0,0089 · 0,0138 — không ổn định. «+15.7pp» (34,3% vs 18,6%) so với official đang lạnh, không so với nền — V10641 (30/05) đã gọi là ARTIFACT, lift cấu trúc toàn lịch sử ~0 (W30 +0,5 điểm, p 0,30). Đo dài hạn ĐĂNG KÝ TRƯỚC (V11212 phép T5, MB, 10 số nóng nhất 30 ngày, 2.443 ngày 2020 → 11/2026): **+1,59% tương đối, khoảng [−3,01%; +6,19%]**, hai nửa p 0,53 / 0,21 ⇒ không có dấu hiệu. Đo lại: `docs/phien_20261205/fu482/n5_mb_freq.py` ở kho riêng — kết quả chép ở `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào (cùng họ số nóng MB): V10656 (31/05, owner duyệt) đưa lớp đè bạch thủ MB hot30 vào official — V10677 (02/06 22:50) thay bằng d_w06 sau chuỗi thua 11 ngày; lane bóng A1 MB freq (roadmap G0-3) chỉ chạy bóng. Chi tiết: sổ rút lại (kho riêng) RL-096.

- Token cost: **ZERO** (chỉ đếm tần suất).
- Đã seed forward-log để chấm tiến hằng ngày.

### A3 — deep-dive 2 slice
- **MT·T5 (mạnh)**: top model là **ML FREE** — combo-no-token 84.6%, random-forest 84.6%, meta-learning 76.9%. → lane MT·T5 nên dựng từ cụm ML free (không token).
- **MN·T7 (yếu)**: KHÔNG thiếu tín hiệu — gemini-2.5-pro hit **81.8%**, gemini-2.5-flash 75% trên T7, nhưng bundle official chỉ 23% → **lỗi SELECTION** (bundle bỏ qua model giỏi của T7). → per-slice weighting sẽ sửa.

---

## 3. PHÁT HIỆN CHỐT
- Edge token-free thật: MB freq_hot (p~0.009) + MT·T5 dùng ML free.

> ⚠ **RÚT LẠI — RL-096 (05/12/2026, V11273 · FU-482 N5):** «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «p≈0.004 / p 0,0034 / p=0.0089» · «+15.7pp» (V106.38-R8 → R8F, 29–31/05/2026) — p nhỏ nhất là phép TỐT NHẤT trong **28 phép cùng tối 29/05** trên cùng 91 ngày (9 phép dàn + 20 cấu hình quét cửa sổ × cỡ dàn, trùng 1), không hiệu chỉnh đa kiểm định: ngưỡng 0,05/28 = 0,0018 ⇒ **0/28 đạt**; riêng 20 cấu hình quét (ngưỡng 0,0025) 0/20 ở bản 29/05 lẫn bản chạy lại 30/05; cùng cấu hình 30 ngày · 10 số tính ba lần ra p 0,0044 · 0,0089 · 0,0138 — không ổn định. «+15.7pp» (34,3% vs 18,6%) so với official đang lạnh, không so với nền — V10641 (30/05) đã gọi là ARTIFACT, lift cấu trúc toàn lịch sử ~0 (W30 +0,5 điểm, p 0,30). Đo dài hạn ĐĂNG KÝ TRƯỚC (V11212 phép T5, MB, 10 số nóng nhất 30 ngày, 2.443 ngày 2020 → 11/2026): **+1,59% tương đối, khoảng [−3,01%; +6,19%]**, hai nửa p 0,53 / 0,21 ⇒ không có dấu hiệu. Đo lại: `docs/phien_20261205/fu482/n5_mb_freq.py` ở kho riêng — kết quả chép ở `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào (cùng họ số nóng MB): V10656 (31/05, owner duyệt) đưa lớp đè bạch thủ MB hot30 vào official — V10677 (02/06 22:50) thay bằng d_w06 sau chuỗi thua 11 ngày; lane bóng A1 MB freq (roadmap G0-3) chỉ chạy bóng. Chi tiết: sổ rút lại (kho riêng) RL-096.

- MN·T7 là lỗi chọn (selection), không phải thiếu tín hiệu → khẳng định hướng per-slice model-weighting.
- 12 token-AI MB không lift → tiết kiệm được khi LIMIT.

---

## 4. LỘ TRÌNH KIỂM SOÁT
Toàn bộ việc còn lại được quản trong roadmap tuần tự (4 đợt): Đợt 1 (shadow, đang chạy) · Đợt 2 (production, chờ owner) · Đợt 3 (per-slice/cap/token) · Đợt 4 (data-bound 2026-06-03).

## 5. CHỜ OWNER (production/VPS/token)
Phase B drop/merge · deploy 5 VIEW · backfill tên đài · cap MB forward (token) · LIMIT weight · cron. Official chỉ đụng khi owner bấm nút + backup.

**An toàn**: official 0 ghi (mode=ro); 0 promote lane; 0 token; 0 deploy/cron. Đợt 1 = shadow/read-only.
