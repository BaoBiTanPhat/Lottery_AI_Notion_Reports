# V106.38-R8F — UNIFIED PER-SLICE SHADOW PREDICTOR + RANKING AUDIT (PUBLIC-SAFE)

> Public-safe. Không code business, dòng DB thô, API key, IP/path server. Không claim *_FIXED.
> Read-only/shadow. 0 thay đổi official (0 ghi, mode=ro). 0 token.

- **Auditor**: Opus 4.7 | 2026-05-30 | Chain: R8 → … → R8E → **R8F**

## 1. RANKING AUDIT (trả lời nghi vấn "output cứng nhắc")
- Weight model hiện tại = region-level + cửa sổ 30 ngày + base lô-gần-random → **weight gần đều (nhiễu)**, KHÔNG theo thứ/đài, còn lẫn model đã loại.
- Per-(region×weekday) WR biến thiên rộng (vd 33%..58%) — tín hiệu thật bị region-weight làm phẳng.
- A2 (shadow) sửa: ranking **linh hoạt theo thứ** (MN top-1 đổi 6/7 thứ) + chỉ model active.

## 2. B1 — UNIFIED SHADOW PREDICTOR (backtest 70 ngày, BT lô-hit vs official)
| Miền | Cơ chế | Unified | Official | Δ |
|---|---|---|---|---|
| **MB** | **freq_hot (token-free)** | **34.3%** | 18.6% | **+15.7pp** |
| MT | ML-free vote | 24.3% | 21.4% | +2.9pp |
| MN | per-slice ranking | 20.0% | 22.9% | −2.9pp |

> ⚠ **RÚT LẠI — RL-096 (05/12/2026, V11273 · FU-482 N5):** «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «p≈0.004 / p 0,0034 / p=0.0089» · «+15.7pp» (V106.38-R8 → R8F, 29–31/05/2026) — p nhỏ nhất là phép TỐT NHẤT trong **28 phép cùng tối 29/05** trên cùng 91 ngày (9 phép dàn + 20 cấu hình quét cửa sổ × cỡ dàn, trùng 1), không hiệu chỉnh đa kiểm định: ngưỡng 0,05/28 = 0,0018 ⇒ **0/28 đạt**; riêng 20 cấu hình quét (ngưỡng 0,0025) 0/20 ở bản 29/05 lẫn bản chạy lại 30/05; cùng cấu hình 30 ngày · 10 số tính ba lần ra p 0,0044 · 0,0089 · 0,0138 — không ổn định. «+15.7pp» (34,3% vs 18,6%) so với official đang lạnh, không so với nền — V10641 (30/05) đã gọi là ARTIFACT, lift cấu trúc toàn lịch sử ~0 (W30 +0,5 điểm, p 0,30). Đo dài hạn ĐĂNG KÝ TRƯỚC (V11212 phép T5, MB, 10 số nóng nhất 30 ngày, 2.443 ngày 2020 → 11/2026): **+1,59% tương đối, khoảng [−3,01%; +6,19%]**, hai nửa p 0,53 / 0,21 ⇒ không có dấu hiệu. Đo lại: `docs/phien_20261205/fu482/n5_mb_freq.py` ở kho riêng — kết quả chép ở `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào (cùng họ số nóng MB): V10656 (31/05, owner duyệt) đưa lớp đè bạch thủ MB hot30 vào official — V10677 (02/06 22:50) thay bằng d_w06 sau chuỗi thua 11 ngày; lane bóng A1 MB freq (roadmap G0-3) chỉ chạy bóng. Chi tiết: sổ rút lại (kho riêng) RL-096.

## 3. ĐỌC TRUNG THỰC
- **MB freq_hot** là ứng viên mạnh nhất + miễn phí → nên thử qua lane/shadow live trước khi bàn deploy.
- MT ml-free hơn nhẹ. MN ranking KHÔNG hơn official (AI MN đã tốt) → cần lever khác hoặc chấp nhận trần.
- Giới hạn: chỉ MB freq forward được từ IDE (thuần lịch sử); MN/MT cần pipeline model.
- n=70, trần xổ số thấp → KHÔNG claim "đã cải thiện"; cần forward proof.

## 4. AN TOÀN
Official 0 ghi (mode=ro); 0 token; 0 deploy/cron/push-production; forward-log seeded 3 miền (chấm tiến). Mọi việc deploy/drop/token = owner-gated.

## 5. CÒN LẠI (đầy đủ, không sót)
- Owner-gate (14): push private/commit, Phase B drop/merge, deploy 5 VIEW, backfill tên đài, **deploy per-slice weighting**, LIMIT 12 token MB, cap MB forward (token), Cohere removal, admin board, cron, FU-V10628R1, UI/API smoke.
- Data-bound: 5 lane probation + MB-weekday-gap + CP-66.7/66.8 → 2026-06-03; FU-71 → 2026-08-23.
- Watch: provider badge, hard-locks, live-eligible-count-zero.
- Roadmap kiểm soát: `docs/ACTIVE_ROADMAP_STANDARDIZATION_ACCURACY.md`.
