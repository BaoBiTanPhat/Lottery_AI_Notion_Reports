# Soát người ĐỌC dữ liệu của các job luật sau đợt tối 03/12/2026 (RM-20) — trình owner quyết dừng (G2)

> Tầng (RM-12): REPORT_PROVEN — đọc mã (scheduler · main · gpt_analyzer bản sau đợt tối + bước 2 FU-519 · các mô-đun luật · trang giao diện)
> và crontab máy chủ (chỉ đọc). Một agent con soát chéo toàn kho; agent chính kiểm lại các điểm then chốt (cờ .env máy chủ · bộ canh
> `_v10648` / `_v10647` / `_v10800` · crontab). Không đổi mã, không ghi DB. RM-20: «bảng chết là bảng không ai ĐỌC, không phải không ai GHI».

## 1. Job nào còn chạy

| job | giờ | đăng ký | việc |
|---|---|---|---|
| `_run_mb_rule_guard` | 17:00 hằng ngày | vô điều kiện | lưới đỡ: dựng lại bảng luật MB nếu cũ > 2 ngày |
| `_run_mined_rule_eval` | 20:15 hằng ngày | vô điều kiện | chấm luật đào ⇒ `mined_rule_effectiveness` |
| `_run_mb_rule_rerank` | 20:30 + 04:45 hằng ngày | vô điều kiện | xếp lại luật MB ⇒ `mined_rules_mb_daily` · `mb_rule_context` · `mb_t2_manual_daily` · `mb_rerank_log` |
| `_run_weekly_rule_mining` | thứ Hai 00:30 | `MINED_RULES_WEEKLY_REFRESH_ENABLE=True` | đào luật tuần ⇒ `mined_rules` · `mining_log` · bảng `rule_key_*` |
| `_run_mb_manual_rolling` · `_run_mb_manual_experiments` | 20:25 · 23:50 | **KHÔNG đăng ký** (`MB_MANUAL_EXPERIMENT_ENABLE=False` · `EXPERIMENT_JOBS_ENABLED=False`) | — |

Ngoài lịch của dịch vụ (crontab máy chủ, đã đọc 03/12): `_v10648_weekly_guard` 07:00 hằng ngày — **tự chạy đào luật** khi `mined_rules` cũ > 9
ngày · `_v10647_system_health` phút :05 mỗi giờ — WARN khi > 14 ngày (banner /monitoring) · `_v10800_timetable_selfcheck` thứ Hai 08:10 — phép
«4.rules_fresh» (luật ≤ 9 ngày, `mb_rule_context` ≥ hôm qua).

## 2. Sau tối nay ai còn ĐỌC

| người đọc | ảnh hưởng số chính thức? | ghi chú |
|---|---|---|
| bộ gộp / combo-super / cross_region / `_make_prediction` (qua `rule_engine`) | **không** — `MINED_RULES_MODE='off'` (14b) chặn trước mọi lần đọc | |
| prompt AI chính thức | **không** — bản thuần (FU-519) không đọc bảng luật; bản cũ cũng tắt khối MB RULE STACK (`_GO_MB_RULE_STACK_14B`) | trước FU-519: prompt MB bản cũ ĐỌC `mined_rules_mb_daily` · `mb_rule_context` qua cờ .env `MB_PROMPT_DOCTRINE_ENABLE=1` (máy chủ đặt từ 05/06) — chỗ sót của 14b, gỡ tối nay |
| các job luật đọc lẫn nhau | không | đào tuần → chấm 20:15 · xếp MB; chấm → xếp MB · cổng promote/demote |
| bảng quản trị /monitoring (rule-summary · shadow-rules-emit · rule-offset · master-board tab Rules · chase-bias · total-v2 · source-semantics) | không | admin; dừng job ⇒ bảng đứng ở dữ liệu cũ |
| thẻ doctrine MB trên `/du-doan-test` | không | admin, trang lưu trữ từ G4 |
| trang `/filter` (review-dashboard) | không | gỡ tối nay (FU-497 ⇒ 410) |
| `_v10647` · `_v10648` · `_v10800` | không | `_v10648` sẽ TỰ ĐÀO LẠI sau 9 ngày; hai bộ còn lại báo WARN / FAIL giả |
| một dòng log `RULE_QUALITY_ALERT` trong `_run_ai_predict_job` | không | chỉ ghi log |

> ⓘ **Bổ sung phạm vi (20:56 03/12/2026, V11267) — không phải rút lại:** bảng này soát người đọc dữ liệu CỦA CÁC JOB LUẬT (luật đào). Combo-super còn đọc một nguồn luật khác — luật tay `pattern_rules` (PHASE 3c «Prize-Based Pre-filter», `combo_super.py` ~1911–2132) — KHÔNG qua cổng `MINED_RULES_MODE`. Đo trên máy chủ: 0/160 luật đang bật ⇒ hiện không đổi số (chi tiết dưới câu kết luận mục 4).

Bảng chỉ ghi, không ai đọc lúc chạy: `mb_rerank_log` · `mb_t3_prereg_daily` (rỗng) · `mb_t2_manual_daily` (mọi người đọc đã dừng / không đăng ký).

## 3. Lưới đỡ làm việc dừng lẻ vô hiệu

- dừng xếp MB (20:30 / 04:45) mà giữ guard 17:00 ⇒ guard dựng lại khi bảng cũ > 2 ngày;
- dừng đào tuần mà giữ `_v10648` ⇒ bộ canh tự đào lại sau 9 ngày;
- dừng chấm 20:15 ⇒ bước 4 của đào tuần chấm bù 112 ngày theo lô (chấm SAU khi đã biết kết quả).

## 4. Đề xuất cho owner (chưa làm gì — không tự tắt)

Sau 14b (QD-091) + FU-519 (QD-094): **không đường ra số nào đọc dữ liệu luật**. Các job chỉ còn nuôi bảng quản trị và tự canh nhau.

> ⓘ **Bổ sung phạm vi (20:56 03/12/2026, V11267):** câu trên đúng cho dữ liệu của các job luật (luật đào). Ngoài phạm vi đó, combo-super PHASE 3c truy vấn bảng luật tay `pattern_rules` ở mọi lượt, không qua cổng 14b. Đo trên DB + journal của dịch vụ (`docs/phien_20261203/rm20/do_pha3c_pattern_rules.py`, chỉ đọc): 0/160 luật đang bật · 0/99 dòng combo-super từ 01/11 có `prize_prefilter` bật · journal từ 27/11 có 0 dòng cộng / chèn (đối chứng: 21 lượt combo có in vào journal) ⇒ hiện KHÔNG đổi số. Nhánh «chèn số» (V9.6) là mã chết — bảng không có cột `production_tier`; nhánh `+0,50` «hội tụ đa giải» sẽ sống lại nếu bật lại một luật dạng giải ⇒ đưa vào FU-520 (C) cho owner quyết.

- **(A) — khuyến nghị:** dừng 4 job (guard 17:00 · chấm 20:15 · xếp MB 20:30/04:45 · đào tuần) + bộ canh `_v10648` (crontab) cùng một lượt;
  dạy lại `_v10647` · `_v10800` (bỏ phép độ tươi luật, như G4 đã làm cho phần khác); các bảng quản trị luật hiện «dữ liệu luật đóng băng từ
  ngày dừng» — đổi giao diện ⇒ gửi ảnh duyệt trước (QD-086 C4). Gỡ về: bật lại job + crontab.
- **(B):** giữ nguyên, các job chạy tiếp để xem — tốn tài nguyên máy chủ mỗi ngày, không ảnh hưởng số.

Mọi đổi job / crontab làm sau 18:45 như các lượt khác, kèm phép canh «job đã dừng» chứng minh chặn được (RM-15).
