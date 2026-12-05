# V106.38-R8D — PHASE 1 VIEW CANONICAL + DATA DICTIONARY v1.0 (PUBLIC-SAFE)

> Public-safe. Không code business riêng, dòng DB thô, API key, IP/đường dẫn server.
> Không claim *_FIXED / PROMOTED. Read-only thực thi. 0 thay đổi bảng/số production.

- **Auditor**: Opus 4.7 | 2026-05-29
- **Tham chiếu**: R8 (truth) → R8B (dependency) → R8C (verify) → **R8D (Phase 1 thực thi an toàn)**.
- **Owner đã duyệt**: gói A (tên cột qua VIEW) + gói B (xóa rule_features + gộp cặp #4 sau backup).

---

## 1. PHASE 1 — VIEW CANONICAL (đã sinh + test, read-only)

5 VIEW core sinh ra, test PASS, **không ghi gì vào DB thật** (test qua ATTACH read-only):

| VIEW | Alias áp dụng | Rows | Test |
|---|---|---|---|
| v_predictions | target_region→region | 6282 | PASS |
| v_model_daily_eval | bt_number→bach_thu | 6064 | PASS |
| v_mined_rules | target_region→region, target_weekday→weekday | 105 | PASS |
| v_final_bundles | (đã canonical) | 273 | PASS |
| v_lottery_results | (đã canonical) | 14772 | PASS |

→ Code MỚI đọc `v_*` để dùng 1 tên chuẩn (`region`, `date`, `ai_model`, `weekday`, `bach_thu`). Bảng gốc + số liệu **nguyên vẹn**. 0 breakage cho code cũ.

SQL sẵn sàng deploy: `phase1_canonical_views.sql` (chỉ áp lên DB khi owner duyệt deploy).

---

## 2. DATA DICTIONARY v1.0 — SSOT (promote)
- 1 tên/khái niệm (mục 1) · nhãn flow (official/lane/shadow) · khóa per-slice `(flow, region, station, weekday)`.
- Đài canonical + lịch đài×thứ verified (HCM=T2+T7; Hà Nội=T2+T5; Thừa Thiên Huế=T2+CN).
- Model: KHÔNG gộp; registry 41 là SSOT; giữ row lịch sử.
- Cố ý CHƯA gộp các cái mơ hồ (phase_type/mined_at/score/confidence/main_numbers/source_*).

---

## 3. PHASE B — XÓA/GỘP (SQL sẵn sàng, CHỜ bấm nút + backup)
- **Xóa**: `rule_features` (0 dòng, 0 ref) — sau backup.
- **Gộp dup thật**: `ai_region_specialist_prompt_shadow_results` → `ai_prompt_context_audit_shadow` (75 dòng giống 100%). ⚠️ Cần consolidate 2 materializer (code) TRƯỚC khi DROP.
- **GIỮ** 2 cặp region-subset + 1 version + 1 khác-nghĩa + 8 bảng-trống-còn-dùng.
- SQL: `phase_b_drop_merge.sql` — **CHƯA chạy**, chờ owner bấm nút + backup.

---

## 4. AN TOÀN
- Phase 1 = sinh VIEW SQL + test trên DB tạm qua ATTACH read-only → **0 ghi vào DB thật, 0 đổi số**.
- docs/DATA_DICTIONARY.md = tài liệu SSOT (không phải runtime).
- Phase B (xóa/gộp bảng) = SQL sẵn sàng nhưng **chưa thực thi** (chờ backup + bấm nút + deploy gate).
- AI vẫn chạy tới 2026-06-03 để đo edge thật (MB frequency) — chuẩn hóa chạy song song, không chặn.

> ⚠ **RÚT LẠI — RL-096 (05/12/2026, V11273 · FU-482 N5):** «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «p≈0.004 / p 0,0034 / p=0.0089» · «+15.7pp» (V106.38-R8 → R8F, 29–31/05/2026) — p nhỏ nhất là phép TỐT NHẤT trong **28 phép cùng tối 29/05** trên cùng 91 ngày (9 phép dàn + 20 cấu hình quét cửa sổ × cỡ dàn, trùng 1), không hiệu chỉnh đa kiểm định: ngưỡng 0,05/28 = 0,0018 ⇒ **0/28 đạt**; riêng 20 cấu hình quét (ngưỡng 0,0025) 0/20 ở bản 29/05 lẫn bản chạy lại 30/05; cùng cấu hình 30 ngày · 10 số tính ba lần ra p 0,0044 · 0,0089 · 0,0138 — không ổn định. «+15.7pp» (34,3% vs 18,6%) so với official đang lạnh, không so với nền — V10641 (30/05) đã gọi là ARTIFACT, lift cấu trúc toàn lịch sử ~0 (W30 +0,5 điểm, p 0,30). Đo dài hạn ĐĂNG KÝ TRƯỚC (V11212 phép T5, MB, 10 số nóng nhất 30 ngày, 2.443 ngày 2020 → 11/2026): **+1,59% tương đối, khoảng [−3,01%; +6,19%]**, hai nửa p 0,53 / 0,21 ⇒ không có dấu hiệu. Đo lại: `docs/phien_20261205/fu482/n5_mb_freq.py` ở kho riêng — kết quả chép ở `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào (cùng họ số nóng MB): V10656 (31/05, owner duyệt) đưa lớp đè bạch thủ MB hot30 vào official — V10677 (02/06 22:50) thay bằng d_w06 sau chuỗi thua 11 ngày; lane bóng A1 MB freq (roadmap G0-3) chỉ chạy bóng. Chi tiết: sổ rút lại (kho riêng) RL-096.

---

## 5. CÒN LẠI (chờ)
- Owner bấm nút + backup → thực thi Phase B (xóa rule_features, refactor 2 materializer rồi gộp cặp #4).
- Deploy VIEW lên production (deploy gate riêng).
- Tiếp tục refactor code cũ dần sang đọc `v_*` (không vội).

---

**Bottom line**: Phase 1 hoàn tất an toàn — 5 VIEW canonical đã test PASS (0 đụng số), Data Dictionary v1.0 thành SSOT, SQL xóa/gộp sẵn sàng chờ bấm nút. Đạt mục tiêu "1 tên duy nhất đi tiếp" mà không phá 153 file. Tham chiếu đầy đủ R8→R8D.
