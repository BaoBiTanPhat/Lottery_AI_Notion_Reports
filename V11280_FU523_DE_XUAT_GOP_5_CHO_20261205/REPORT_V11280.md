# V11280 — FU-523: ảnh đề xuất gộp 5 chỗ «ngoài ảnh» QD-096 — CHƯA đổi mã, chờ owner duyệt ảnh (05/12/2026)

> Phiên: 05/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đo chỉ đọc trên DB máy chủ + chạy khô mã đề xuất;
> không đổi mã chạy, không cài, không khởi động lại. Ảnh: `docs/phien_20261205/de_xuat_gop/anh_de_xuat_gop.png` (kèm trong `evidence/`).

## 1. Tóm tắt

Lúc 11:00 em liệt kê năm chỗ «ngoài ảnh» phát hiện khi quét ngược QD-096 và hỏi anh có muốn một ảnh đề xuất gộp không. Anh trả lời 12:24:38 «có làm đi em,
báo cáo chi tiết đầu đủ lên github report luôn nha em.» Bản này là ảnh gộp đó — mỗi chỗ một cặp TRƯỚC | SAU dựng bằng chính hàm/HTML/CSS của trang
(bản đang có và bản đề xuất) trên số đo thật từ DB máy chủ — và báo cáo chi tiết từng chỗ. **Chưa đổi một dòng mã nào**: đổi giao diện phải chờ anh
duyệt ảnh (QD-086 C4). Lượt cài QD-096 tối nay không bị ảnh hưởng (8 tệp trong manifest QD-096 vẫn đúng sha — phép K3).

| # | chỗ | đo thật cho thấy | đề xuất |
|---|---|---|---|
| ① | trang Cài đặt › 📊 Hiệu Quả Pattern — 5 thẻ «… WR» | thẻ Luật tay hiện «-» (bảng chưa từng có yếu tố tên `manual_rules`); số trên **mọi** thẻ gần như chìm (CSS); «WR» không có nền, nền ngẫu nhiên 28,3–69,0% | a1 «TẮT» · a2 bỏ tô màu theo ngưỡng + nhãn đúng nghĩa + chú giải · a3 một khối CSS cho chữ số đọc được (15 thẻ của trang) |
| ② | /du-doan-test › khung doctrine | MB ghi «ĐANG CHẠY OFFICIAL THẬT» · «đã áp doctrine» nhưng từ lượt 04/12 prompt official thuần ngữ cảnh (V11266 · trace V11269); MT ghi «official MT chốt bằng override nt_consensus» — sai từ 01/08 | nhãn «⏸ đã dừng theo QD-094 · QD-095» đọc theo **công tắc thật**; bảng xếp hạng «CUỐI CÙNG»; lịch + ghi chú MN/MT đúng hiện trạng |
| ③ | review-dashboard | trang **đã gỡ từ 03/12** (FU-497): `.html` 404 · đường cũ 307 → `/filter` 410 | **không đổi** — câu em nói lúc 11:00 là chưa đúng (đính chính) |
| ④ | /monitoring › khung V98 | ảnh chụp 09/05/2026 đứng yên; nguồn dừng ở G4 (dữ liệu tới 02/12); P3 in 10 «❌ NOT FIRED»; P4 9 dòng trạng thái 05/2026 | huy hiệu G4 «⏸ đã dừng theo QD-085 · dữ liệu tới 02/12» + ghi chú «ảnh chụp — không phải lỗi đang mở» |
| ⑤ | ngày theo giờ UTC | ô Trọng số nguồn trước 07:00 VN đọc lượt combo HÔM QUA (06:30 sáng 06/12 sẽ còn hiện «Manual Rules 26%» dù lượt 06/12 đã ghi TẮT); cùng họ ở search · accuracy · pnl-tracker | ngày lịch Việt Nam (`Intl` · Asia/Ho_Chi_Minh); chưa có lượt hôm nay thì lấy hôm qua và ghi rõ ngày |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại | thuộc |
|---|---|---|---|
| 05/12 10:08:56 | *"đồng ý khuyến nghị làm tiếp đi em"* | XÁC_NHẬN | QD-096 (ảnh FU-521 + FU-522 + Phase 20) — cài 21:41 tối nay, báo cáo ở bản cài QD-096 |
| 05/12 12:24:38 | *"có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em."* | YÊU_CẦU | **bản này** (FU-523) |

Câu hỏi mà lời 12:24:38 trả lời (tin tổng kết 11:00, bảng «Câu anh có thể trả lời»): *«Bốn chỗ "ngoài ảnh" ở trên và lỗi ngày UTC: anh có muốn em làm
một ảnh đề xuất gộp không?»* — em khuyến nghị «Có, em làm sau lượt cài tối nay, chưa đổi gì khi chưa duyệt». Anh bảo làm ⇒ em làm ngay chiều nay
(chỉ ảnh + báo cáo, không đụng 7 tệp đã khoá cho lượt cài 21:41). Cả hai lời ghi ở `docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

Mọi phép đo chạy **thẳng trên DB máy chủ, chỉ đọc** (`mode=ro` + `PRAGMA query_only=1`), tệp đo commit kèm (RM-11). Hàm khung doctrine và P3 V98 được
gọi **đúng bản đang phục vụ** (tách từ mã máy chủ, kết nối chỉ đọc) — không đo trên tài liệu (RM-14).

### 3.1 ① Thẻ «Manual Rules WR» — đang hiện «-», không phải số cũ

`settings.js loadEffectiveness` gọi `/api/effectiveness?min_samples=0` (= bảng `pattern_effectiveness`, gộp mọi miền / thứ) và đặt thẻ theo `factor_type`:
`manual_rules → eff-manual-rules`. Bảng trên máy chủ (đo 2026-12-05 12:42:44):

| yếu tố (`factor_type`) | thẻ trang Cài đặt | số ô | Σ dùng | Σ đúng | thẻ hiện | ô cập nhật mới nhất | lần cuối có trong lý giải combo |
|---|---|---|---|---|---|---|---|
| `ai_confirm` | AI Confirm WR | 21 | 1891 | 865 | 45.7% | 2026-12-04T18:32 | combo-no-token 2026-12-05 · combo-super 2026-12-04 |
| `cross_region` | Cross Region WR | 21 | 1729 | 740 | 42.8% | 2026-12-04T18:32 | combo-no-token 2026-12-05 · combo-super 2026-12-05 |
| `hot_cold` | Hot/Cold WR | 21 | 1015 | 468 | 46.1% | 2026-12-04T18:32 | combo-no-token 2026-12-05 · combo-super 2026-12-05 |
| `hot_streak` | (không thẻ nào đọc tên này) | 3 | 3 | 1 | 33.3% | 2026-02-20T01:48 | combo-super 2026-02-18 |
| `manual_rule` | (không thẻ nào đọc tên này) | 5 | 5 | 4 | 80.0% | 2026-02-20T01:48 | combo-super 2026-02-19 |
| `ml_consensus` | ML Consensus WR | 21 | 2036 | 1008 | 49.5% | 2026-12-04T18:32 | combo-no-token 2026-12-05 · combo-super 2026-12-05 |
| `manual_rules` | Manual Rules WR | 0 | 0 | 0 | «-» | — | `active_rules_applied` (luật gắn vào lý giải) lần cuối 2026-12-03 |

⇒ yếu tố tên `manual_rules` **chưa từng** được chấm (5 lượt duy nhất mang tên cũ `manual_rule`, 19–20/02/2026, trước khi đổi tên) ⇒ thẻ luôn «-».
Luật tay tắt theo 14b (03/12) + QD-095 C1 (04/12) và 0/160 luật đang bật ⇒ sẽ không bao giờ có số. Đề xuất a1: thẻ hiện «TẮT» + chú giải, có dữ liệu
thì tự hiện số như cũ.

### 3.2 ① Chữ số trên MỌI thẻ gần như chìm — màu theo ngưỡng chưa bao giờ hiện

CSS `.stat-value` (settings.html:985) tô chữ bằng `var(--gradient)` = `linear-gradient(135deg, #0D1F17 0%, #1B4D35 100%)` qua
`-webkit-text-fill-color: transparent` · `background-clip: text`, đặt trên nền `.stat-card` cũng là gradient xanh tối (#142E22 → #1B4D35). Hai hệ quả:
(1) số gần như không đọc được — ảnh TRƯỚC chụp đúng như trang thật; (2) màu xanh / đỏ mà JS gán theo ngưỡng (`el.style.color` ≥30% xanh · ≥15% · còn lại
đỏ) **không bao giờ hiện**, vì chữ được tô bằng nền chứ không bằng `color`. Cùng lớp: **15 thẻ** của trang Cài đặt — thống kê DB ×4 · phiên bản / khớp /
lệch ×3 · lịch chạy ×3 · hiệu quả ×5; không có luật `[data-theme=light]` nào cho `.stat-card` ⇒ nền thẻ tối ở cả hai chế độ; không JS nào gán màu cho 10
thẻ ngoài lưới hiệu quả. Đề xuất a3: một khối CSS — chữ sáng cố định (`#e6f4ea`), `-webkit-text-fill-color: currentColor`.

### 3.3 ① «WR» là gì — và tên thẻ sai nghĩa

Bộ chấm (`scheduler.py:1913` → `pattern_tracker.run_pattern_tracker` → `evaluate_prediction_factors`) lấy lý giải của `combo-no-token`, không có thì
`combo-super`; mỗi miền-ngày cộng 1 «dùng» cho mỗi loại yếu tố và cộng 1 «đúng» nếu **ít nhất một** số mang yếu tố đó nằm trong bảng kết quả **cả ngày**
của miền (mọi giải, mọi đài — `database.get_all_tails['all']`). Lý giải có đúng 2 số ⇒ mỗi yếu tố gắn 1 hoặc 2 số. Định nghĩa yếu tố khác nhau giữa
hai nguồn:

| yếu tố | `combo-no-token` (scheduler.py:3880–3910) | `combo-super` (combo_super.py:2583–2625) |
|---|---|---|
| `ml_consensus` | mọi số (số phiếu ML / số model) | số có ML chọn |
| `ai_confirm` | **≥2 phiếu ML** (không có AI) | có AI xác nhận |
| `cross_region` | số trong nhóm liên miền | số trong nhóm liên miền |
| `hot_cold` | **≥3 phiếu ML** | xác suất ML > 0,6 |

Sau lọc (mục 3.4), dòng được chấm: 833 `combo-no-token` · 16 `combo-super` ⇒ ~98% lượt chấm dùng định
nghĩa cột trái: thẻ «AI Confirm» thật ra là «≥2 phiếu ML», «Hot/Cold» là «≥3 phiếu ML». Đề xuất a2: nhãn ghi nghĩa thật kèm tên cũ.

### 3.4 ① Đo nền cho 4 thẻ còn sống — RM-18 · PRJ-SELECTION-WINDOW-001

Nền đúng cho phép đếm «≥1 trong k số ra trong bảng kết quả cả ngày»: chọn k số khác nhau ngẫu nhiên, D = số đuôi KHÁC NHAU đã ra hôm đó ⇒
`1 − C(100−D, k) / C(100, k)` (RM-18: nền của bộ k, không phải nền 1 số). Mỗi miền-ngày một lượt; ba miền xổ ba bảng kết quả riêng ⇒ không có cụm cùng
ngày cho cùng bảng; z tính thẳng từ phương sai Bernoulli từng lượt — không mượn hằng số VIF của thước khác (RM-21). Phép lọc `PRJ-SELECTION-WINDOW-001`:
(1) bỏ dòng tạo SAU hạn §55 (MN 15:45 · MT 16:58 · MB 17:58) · (2) bỏ lane thử · (3) báo cả trọn đời lẫn 90 ngày gần nhất (cửa sổ 90 ngày đặt trong mã
TRƯỚC lần chạy đầu). Dòng bộ chấm chọn: 902 miền-ngày · 10 dòng tạo sau hạn · 42 dòng giờ tạo không theo dạng có offset.

| thẻ — tên cũ (nghĩa thật) | thẻ đang hiện (cộng dồn) | trọn đời: THẬT · nền · chênh · z (n) | 90 ngày 06/09→04/12: THẬT · nền · chênh · z (n) |
|---|---|---|---|
| ML Consensus WR (mọi số combo, có phiếu ML) | 49.5% | 59,1% · 57,7% · +1,5 · z +0,90 (849) | 64,4% · 55,9% · +8,6 · z +2,92 (270) |
| AI Confirm WR (≥2 phiếu ML) | 45.7% | 50,8% · 49,1% · +1,8 · z +1,07 (836) | 55,4% · 48,2% · +7,2 · z +2,48 (267) |
| Cross Region WR (số trong nhóm liên miền) | 42.8% | 44,6% · 43,6% · +1,0 · z +0,57 (697) | 46,9% · 42,1% · +4,8 · z +1,54 (228) |
| Hot/Cold WR (≥3 phiếu ML) | 46.1% | 45,3% · 40,8% · +4,5 · z +2,55 (702) | 50,4% · 40,3% · +10,1 · z +3,28 (232) |

Theo miền (đã lọc):

| yếu tố · miền | trọn đời THẬT · nền · z | 90 ngày THẬT · nền · z |
|---|---|---|
| ml_consensus · MN | 71,5% · 69,0% · z +0,94 | 80,0% · 67,2% · z +2,60 |
| ml_consensus · MT | 62,0% · 59,9% · z +0,74 | 67,8% · 58,3% · z +1,85 |
| ml_consensus · MB | 44,0% · 44,2% · z −0,08 | 45,6% · 42,1% · z +0,66 |
| ai_confirm · MN | 61,3% · 59,1% · z +0,79 | 69,7% · 58,7% · z +2,18 |
| ai_confirm · MT | 53,2% · 50,7% · z +0,87 | 57,8% · 49,2% · z +1,69 |
| ai_confirm · MB | 38,4% · 37,8% · z +0,20 | 38,6% · 36,5% · z +0,42 |
| cross_region · MN | 54,4% · 53,7% · z +0,21 | 61,3% · 52,2% · z +1,64 |
| cross_region · MT | 49,8% · 45,7% · z +1,27 | 53,4% · 43,6% · z +1,73 |
| cross_region · MB | 30,7% · 32,2% · z −0,49 | 27,5% · 31,3% · z −0,75 |
| hot_cold · MN | 53,9% · 49,9% · z +1,26 | 56,1% · 48,1% · z +1,48 |
| hot_cold · MT | 49,6% · 43,0% · z +2,11 | 57,1% · 43,4% · z +2,53 |
| hot_cold · MB | 32,6% · 29,6% · z +1,02 | 37,0% · 28,3% · z +1,68 |

Bộ chấm dùng nguyên dòng không lọc — chênh lệch nhỏ vì chỉ 10 dòng tạo sau hạn:

| yếu tố | trọn đời — mọi dòng bộ chấm chọn | trọn đời — chỉ dòng tạo SAU hạn | trọn đời — lọc ≤ hạn + official |
|---|---|---|---|
| ml_consensus | 59,6% · nền 58,2% · z +0,91 (897) | 90,0% · nền 69,4% (10) | 59,1% · nền 57,7% · z +0,90 (849) |
| ai_confirm | 51,6% · nền 49,7% · z +1,16 (882) | 77,8% · nền 54,6% (9) | 50,8% · nền 49,1% · z +1,07 (836) |
| cross_region | 45,4% · nền 44,0% · z +0,79 (712) | 70,0% · nền 50,9% (10) | 44,6% · nền 43,6% · z +0,57 (697) |
| hot_cold | 45,3% · nền 40,8% · z +2,52 (709) | 33,3% · nền 43,1% (6) | 45,3% · nền 40,8% · z +2,55 (702) |

Kiểm đường rò: `save_prediction` ghi bằng `INSERT OR REPLACE` và đặt `created_at` = giờ ghi (database.py) — lần ghi đè nào cũng làm mới giờ tạo, kèm đóng
băng sau mốc 55' và khoá sau khi chấm; `save_prediction_reasoning` (sửa `reasoning_json` không đổi `created_at`) chạy CÙNG lượt ngay sau dòng dự đoán
(`scheduler.py:3858 → 3990`; combo-super `combo_super.py:2911`) ⇒ giờ tạo phản ánh đúng lúc nội dung được ghi; dòng MT `rerun_post_mn` / MB
`rerun_post_mt` tạo trước hạn của chính miền đó (dùng kết quả miền KHÁC — hợp lệ).

**Đọc kết quả (RM-03 · RM-04 · PRJ-EXPERIMENT-GATE-001 mục 4):** trọn đời chênh nền +1,0…+4,5
điểm; cửa sổ 90 ngày cao hơn (+4,8…+10,1 điểm) nhưng trọn đời KHÔNG lặp lại ở mức đó ⇒ không phải
«điểm sáng»; bốn thẻ cùng dựa trên đúng 2 số mỗi ngày nên không phải bốn phép độc lập, và z chưa hiệu chỉnh cho số phép đã nhìn. QD-085 G1 đã đóng mục
tiêu nâng tỉ lệ trúng (kiểm nguồn xổ 7 năm V11212) ⇒ **không mở thử nghiệm, không đổi trọng số** — chỉ sửa CÁCH HIỂN THỊ: nền ngẫu nhiên của chính phép
đếm này đã 28,3–69,0% nên ngưỡng tô xanh 30% không mang nghĩa «tốt».

### 3.5 ② /du-doan-test khung doctrine — chữ «đang chạy» sai từ lượt 04/12

- Payload THẬT ngày 04/12 (hàm `_build_mb_doctrine_live` đang phục vụ, chỉ đọc): official MB BT **57** (lose) ·
  bảng xếp hạng lượt T6 2026-12-04 (MANUAL đối chiếu 3). Trang in
  «Official MB hôm nay (đã áp doctrine)» · «🧭 PHƯƠNG PHÁP MỚI MB: Rules → Prompt (ĐANG CHẠY OFFICIAL THẬT)» · «doctrine áp thẳng vào số official MB».
- Thực tế: prompt AI chính thức thuần ngữ cảnh từ V11266 (cài 19:18 03/12 · QD-094); trace 04/12 (V11269): MB 17:30 / 17:31 `CONTEXT_ONLY_V2`, «không có
  khối MB RULE STACK» ⇒ lượt MB 03/12 là lượt cuối có doctrine. Bộ xếp hạng luật MB dừng 21:44 04/12 (QD-095 A): `mined_rules_mb_daily` tới
  2026-12-04 · `mb_rule_context` tới 2026-12-04.
- MN/MT: `mined_rules_mn_daily` / `mined_rules_mt_daily` tới 2026-11-27 (V11204 mục 1B dừng `_v10708_mnmt_rule_ranker` · QD-083);
  `mn_rule_context` tới 2026-08-01 · `mt_rule_context` tới 2026-07-30; lượt A/B doctrine cuối: MN 2026-08-01 ·
  MT 2026-07-30. Trang vẫn in «Lịch tự động: xếp hạng rules 20:35 (sau chấm điểm 20:15) + lưới 04:40 …».
- Ghi chú MT in «⚠️ QUAN TRỌNG: official MT chốt số bằng override nt_consensus (CHỈ model no-token) …» — sai từ 01/08/2026: `OVERRIDE_CONFIG` lớp V10640
  `"MT": {"enabled": False, "chooser": "nt_consensus"}` (OD-20260801-A). Ghi chú MN nhắc bộ chọn `d_w06` — MN nay `"chooser": "specialist"`. Đã đối
  chiếu tệp trên máy chủ: sha `_v10640_official_perslice_override.py` máy chủ = kho (RM-13).
- Đợt G4 (V11221) đã gắn nhãn ⏸ cho nhánh MN/MT của khung (phần «Tích lũy») nhưng **sót nhánh MB**.
- Đề xuất: backend ghi `da_dung` khi `gpt_analyzer.context_only_cho_lane(False)` là thật (công tắc tắt ⇒ tự về chữ cũ) và `rule_stack.da_dung` khi
  ảnh chụp xếp hạng cũ hơn hôm qua; trang dùng nhãn cùng kiểu G4 (`g4LabelTheo('QD-094 · QD-095', …)`).

### 3.6 ③ review-dashboard — đã gỡ từ 03/12, không cần đổi

Đo trên máy chủ 05/12 (không theo chuyển hướng): `/review-dashboard.html` → 404 · `/review-dashboard` → 307
về `/filter` · `/filter` → 410 (trang báo «📋 Trang Review đã gỡ (03/12/2026)» — FU-497 · QD-091 câu 14b). Tệp `review-dashboard.html` còn trên đĩa
(C22 canh kích thước) nhưng không đường nào phục vụ ⇒ không ai thấy. **Đính chính:** tin 11:00 em ghi «review-dashboard còn đọc bảng luật đã đóng băng»
— chưa đúng; bộ ghi tài liệu QD-096 (chưa đăng) đã sửa trước khi đăng tối nay. Mã API cũ của trang này còn trong `main.py`, không trang nào gọi — gỡ hay
giữ là việc dọn mã ở khung bảo trì, không thuộc ảnh.

### 3.7 ④ /monitoring khung V98 — ảnh chụp 09/05/2026

- Khung đã được bộ lọc trang xếp vào nhóm «🗄️ CŨ / đã kết luận» (từ khoá «command center» · «v98») ⇒ không hiện ở chế độ «⭐ Trọng tâm» mặc định.
- 13 bảng nguồn động — MAX ngày: `v96_master_tracker_daily_snapshot` 2026-12-01 · `v95_ai_context_completeness_shadow` 2026-12-01 · `v94_cross_region_spillover_aware_shadow` 2026-12-01 · `v93_mn_save_signal_per_method_shadow` 2026-12-01 · `v94_cross_region_leakage_continuous_monitor` 2026-12-01 · `v95_data_freshness_audit_shadow` 2026-12-01 · `ai_region_specialist_provider_shadow_results` 2026-05-30 · `v93_wr_gate_filter_audit_shadow` 2026-12-01 · `lag1_adaptive_exploit_signal_shadow` 2026-12-01 · `adaptive_exploit_v67_candidate_trace` 2026-12-02 · `consensus_v1_trace` 2026-12-02 · `hybrid_v1_trace` 2026-12-02 · `test_lane_signal_drift_monitor` 2026-12-01 ⇒ «dữ liệu tới 02/12».
- P3 «Natural-Fire» (hàm đang phục vụ, con trỏ chỉ đọc): 10 dòng «❌ NOT FIRED» + 1 «UNCLEAR» — job đã dừng CÓ CHỦ Ý ở G4, nhìn như báo lỗi.
- P4: 9 dòng ngoài dòng đã rút (QD-096) mang trạng thái 05/2026 (P0 / P1 · OWNER_GATE_REQUIRED · 30D_EVIDENCE_COLLECTING …). Bốn số trong đó — D_2 «MN +11.67pp
  BOOST» · CHON_CAN_THAN «main_hit 36.4% > CHOT_HA 22%» · «14/19 AI pick 56» · «prod 47.6–52.4%» — **không có** trong `docs/SO_RUT_LAI.json` (tra 05/12: 0
  lần cho từng chuỗi; ba lần «47.6» là số tiền «+47.65M» khác hẳn) ⇒ chưa ai đo lại, chưa thể gọi là sai để rút (PRJ-RETRACTION-001 chỉ áp cho số đã
  biết sai). Đề xuất: huy hiệu + ghi chú; việc đo lại bốn số là câu hỏi cho anh (mục 9).

### 3.8 ⑤ Ngày theo giờ UTC — ô Trọng số nguồn và cùng họ (RM-07)

- `settings.js:1705` `new Date().toISOString().split('T')[0]` = ngày **UTC** ⇒ 00:00–07:00 giờ VN ra ngày hôm qua. Lượt combo chạy 05:15 ⇒ 05:15–07:00 trang
  đọc lượt HÔM QUA dù lượt hôm nay đã có. Sau cài QD-096 tối nay: 06:30 sáng 06/12 trang sẽ đọc lượt 05/12 (tạo 2026-12-05T05:15,
  chưa có trường `trang_thai_luat`) ⇒ còn hiện «Manual Rules 26%» — ảnh ⑤ chạy đúng hàm với đồng hồ giả 06:30.
- `settings.js:926` ngày mặc định khung Lý giải — cùng lỗi.
- Cùng họ: `search.html:1231 · 1238` (ngày tra cứu + nút nhanh) · `accuracy.js:523–524` (khoảng backtest) — lệch một ngày trước 07:00. `pnl-tracker.html:1104`
  `todayVN()` cộng `(getTimezoneOffset()/60 + 7)` giờ = **0** với trình duyệt giờ VN ⇒ trả ngày UTC — nhưng `reloadAll()` đặt lại ô ngày bằng `snap.today`
  (giờ VN của máy chủ) ngay sau ⇒ hiện không gây lệch; vẫn sửa để không phụ thuộc may. Mẫu đúng sẵn có: `review-dashboard.html` `getVNDateISO()` (V10964).
- Đề xuất thêm: chưa có lượt hôm nay (00:00–05:15) thì lấy lượt hôm qua và ghi rõ «(lượt combo DD/MM · miền)»; không còn bày số cứng 70/0/30 khi không có
  lượt nào (trước đây nhánh này còn hiện nhãn «Manual Rules 30%»).

### 3.9 Cùng họ — ghi nhận, KHÔNG đưa vào đề xuất này

- `settings.js:1275` bảng luật tay (tab «📋 Quy Luật Thủ Công») tô màu WR từng luật theo ngưỡng 50/30 — cùng kiểu «ngưỡng không nền»; 160 luật đều tắt,
  bảng là lịch sử (thêm luật đã khoá từ G4).
- «WR» không nền còn được đổi thành trọng số học: `database.get_learned_weights` (WR → hệ số) — `combo_super.py` gọi ở 1101 · 2191 · 2448 · 2652. Không đổi:
  QD-085 G1 (nguồn xổ không có quy luật khai thác được ⇒ đổi trọng số không đổi kỳ vọng).
- Tên yếu tố cũ `hot_streak` (3 lượt) · `manual_rule` (5 lượt) tháng 02/2026 còn trong bảng — không thẻ nào đọc.

## 4. Hướng xử lý và vì sao chọn

- **Một ảnh, năm cặp TRƯỚC | SAU, dựng từ mã** (không vẽ tay): `de_xuat_sua.py` là các phép biến đổi thuần trên chuỗi, mỗi mốc khớp đúng một lần; ảnh dựng từ
  chính các hàm đó; khi anh duyệt, bộ cài dùng lại đúng các hàm đó — thứ anh duyệt là thứ được cài.
- **Nhãn đọc dữ liệu thật, không viết cứng** (§60): «đã dừng» của khung MB theo công tắc thuần ngữ cảnh đang chạy; «CUỐI CÙNG» theo tuổi ảnh chụp xếp hạng;
  huy hiệu V98 cùng lớp G4 để `kiem_ngay_cuoi.py --vps` đối chiếu ngày với DB — có QD bật lại thì nhãn tự về chữ cũ.
- **Chỉ sửa hiển thị** — không đổi trọng số, không đổi luật, không mở thử nghiệm (QD-085 G1 · PRJ-EXPERIMENT-GATE-001).
- **Cài sau khi duyệt** ở khung bảo trì (QD-086 C12) — gợi ý 13/12 cùng FU-462, hoặc khung tối gần nhất nếu anh muốn sớm: một lần khởi động lại (main.py),
  đổi số phiên bản `settings.js?v=` để trình duyệt nạp bản mới; phép máy + thử chặn (RM-15) + kiểm sống như QD-096.

## 5. Đã làm gì (CODE_DID)

Trạng thái mọi dòng dưới: **ĐỀ XUẤT — chưa ghi tệp thật** (`kiem_de_xuat.py` K3: 8 tệp manifest QD-096 đúng sha · `de_xuat_sua.py` không mở tệp nào để ghi).

| mặt | TRƯỚC | SAU (đề xuất) | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| settings.html `.stat-value` (a3) | chữ tô bằng `var(--gradient)` tối, text-fill trong suốt | thêm khối CSS: `background: none` · `-webkit-text-fill-color: currentColor` · `color: #e6f4ea` | V11280 (đề xuất) | K5 · ảnh ① |
| settings.html nhãn 5 thẻ (a2) | «ML Consensus WR» · «AI Confirm WR» · «Cross Region WR» · «Hot/Cold WR» · «Manual Rules WR» | «Mọi số combo · ML Consensus» · «≥2 phiếu ML · AI Confirm» · «Số liên miền · Cross Region» · «≥3 phiếu ML · Hot/Cold» · «Luật tay · Manual Rules» + chú giải nền dưới lưới | V11280 | K5 · ảnh ① |
| settings.js `loadEffectiveness` (a1 · a2) | tô màu theo ngưỡng 30%/15%; không dữ liệu ⇒ «-» | không tô theo ngưỡng; `manual_rules` không dữ liệu ⇒ «TẮT» + chú thích (QD-091 14b · QD-095) | V11280 | K5 |
| settings.js ngày (e) | `toISOString()` (UTC) ở ô trọng số + khung Lý giải; không có lượt ⇒ 70/0/30 | `_ngayVN()` (Intl · Asia/Ho_Chi_Minh); hôm nay → hôm qua, ghi rõ ngày lượt; không có lượt ⇒ «—» | V11280 | K5 · ảnh ⑤ |
| du-doan-test.html khung doctrine (b) | MB «ĐANG CHẠY OFFICIAL THẬT» · «đã áp doctrine» · «doctrine áp thẳng…»; tiêu đề xếp hạng «cho lượt …» | có `da_dung` ⇒ «(ĐÃ DỪNG)» + nhãn «⏸ đã dừng theo QD-094 · QD-095 · dữ liệu tới …» + «không còn áp doctrine từ lượt 04/12»; xếp hạng cũ ⇒ «Bảng luật xếp hạng CUỐI CÙNG … chỉ để tra lịch sử» | V11280 | K5 · ảnh ② |
| main.py `_build_mb_doctrine_live` · `_build_doctrine_ab_watch` (b) | lịch + ghi chú MB/MN/MT cũ | `da_dung` theo `context_only_cho_lane`; `rule_stack.da_dung` theo tuổi ảnh chụp; lịch + ghi chú đúng hiện trạng (MT: lớp ghi đè tắt từ 01/08) | V11280 | K2 (ast) · K5 |
| monitoring.html khung V98 (d) | tiêu đề không nhãn · «10 read-only panels … Auto-refresh 60s» | huy hiệu `.v11221-da-dung` 13 bảng · ngày 2026-12-02 + ghi chú «Ảnh chụp ngày 09/05/2026 … không phải lỗi đang mở» | V11280 | K5 · ảnh ④ |
| search.html · accuracy.js · pnl-tracker.html (e) | `toISOString` UTC · `todayVN()` cộng lệch = 0 | hàm ngày lịch Việt Nam | V11280 | K2 · K5 |
| review-dashboard (c) | — | không đổi (đã gỡ 03/12) | — | đo HTTP |

Tệp mới (kho riêng, `docs/phien_20261205/de_xuat_gop/`): `do_nguon_5_cho.py` (+ `_out_20261204/05.json|.txt`) · `do_nen_the_wr.py` (+ out) ·
`do_gio_tao_dong_cham.py` (+ out) · `de_xuat_sua.py` · `anh_de_xuat_gop.py` (+ `.png` · `.html`) · `kiem_de_xuat.py` (+ out) · `ghi_tai_lieu_fu523.py` ·
`do_nguon_5_cho_cong_khai.txt`. Sửa: `fu486/dong_fu486.py` · `fu520/dong_fu520.py` · `qd096/ghi_tai_lieu_qd096.py` (mục owner yêu cầu thêm 12:24:38 · bỏ câu
«không có lời owner mới» · đính chính review-dashboard · theo dõi FU-521/522/523 đúng hiện trạng).

## 6. Cổng kiểm

```
K1  chạy khô: 8 tệp · mọi mốc khớp đúng 1 lần · 99 dòng mới ⇒ ĐẠT
K2  main.py đề xuất qua ast.parse · node --check 24 khối (cũ + đề xuất) · lỗi 0 ⇒ ĐẠT
K3  8 tệp manifest QD-096 đúng sha «moi»: tất cả · de_xuat_sua.py mở-để-ghi: 0 ⇒ ĐẠT
K4  ảnh dựng sau lần sửa cuối của 5 tệp nguồn ⇒ ĐẠT
K5  a1 TẮT ✓ · a2 bỏ ngưỡng màu ✓ · a3 CSS chữ số ✓ · a2 chú giải ✓ · b nhãn QD-094 · QD-095 ✓ · b công tắc thật ✓ · d huy hiệu V98 ✓ · e _ngayVN ✓ · e hết ngày UTC ✓ ⇒ ĐẠT
```

Chạy khô ảnh: Edge headless, đồng hồ giả trong khung ⑤ (06:30 06/12); mỗi khung chạy đúng hàm của trang. Bản mẫu báo cáo QD-096 sau khi sửa qua `_v11085`
(rút lại) + `_v11088` (cửa sổ chọn) SẠCH. Cổng phiên: `_v11085` · `_v11088` kho công khai · `_v11027_so_muc_quan_tri` · cổng báo cáo ① toàn dải + ② V11280 ·
`_v11062_nang_version --kiem` · `_v10920` (kết quả ghi ở commit).

## 7. Vướng vấp

- Hai lần heredoc làm hỏng `\n` trong mã Python dán vào lệnh (đúng bẫy đã ghi) — một lần phép assert chặn trước khi ghi; chuyển sang công cụ sửa tệp.
- Gọi sai tên tệp cổng (`_v11085_tu_khoa_rut_lai.py` — tên ĐOÁN) ⇒ RM-10: tra `ls` lấy tên thật `_v11085_cong_rut_lai.py` · `_v11088_cong_cua_so_chon.py`.
- Ảnh lần đầu: khung ② / ④ bị cắt, cặp MT rơi xuống dòng (lề `.cot+.cot` cộng dồn) ⇒ đổi sang hàng flex, tăng chiều cao, khung V98 chỉ vẽ P4 (P3 ghi bằng chữ).
- Số trên thẻ trong ảnh mờ ⇒ tra CSS mới thấy đó là lỗi THẬT của trang (mục 3.2) — câu nháp «bốn thẻ tô XANH khi ≥30%» của chính em chỉ đúng ở mã, không
  đúng ở mắt người xem ⇒ sửa lời ảnh + thêm a3.
- Phép K5 lần đầu TRƯỢT giả: chuỗi ngưỡng 30% còn ở bảng luật tay (settings.js:1275, ngưỡng 50/30) — phép soi trúng chỗ khác ⇒ phép soi đúng dòng thẻ hiệu
  quả; chỗ kia ghi nhận cùng họ (mục 3.9).
- Kết quả 90 ngày ra cao (z tới +3,28) ⇒ KHÔNG báo như tín hiệu: chạy thêm phép lọc giờ tạo + lane và kiểm đường rò trước
  (mục 3.4) — trọn đời không lặp lại.
- Đính chính lời của chính em lúc 11:00: «review-dashboard còn đọc bảng luật đã đóng băng» (mục 3.6).

## 8. Gỡ về

Không áp dụng — chỉ tài liệu + công cụ đo chỉ đọc; không tệp chạy nào đổi, không cài, không khởi động lại. Gỡ tài liệu: `git revert` commit này.

## 9. Theo dõi tiếp

- **FU-523** (mới · `OWNER_DECISION_NEEDED` · hạn 13/12): chờ anh duyệt ảnh — từng mục a1 · a2 · a3 · b · d · e duyệt riêng được; duyệt xong ⇒ phép máy + thử chặn
  + cài ở khung bảo trì (gợi ý 13/12 cùng FU-462) + kiểm sống. Chặn ở: owner (QD-086 C4).
- Câu hỏi kèm cho anh: có mở đợt đo lại bốn số còn lại ở bảng P4 V98 (như FU-482 / FU-508) không — khuyến nghị «không cần»: khung đã ở nhóm CŨ và sẽ mang
  nhãn «ảnh chụp 09/05»; không quyết định nào hiện dựa trên bốn số đó.
- **FU-486** đọc 17:45 hôm nay · **FU-520** kiểm sống 20:35 · **QD-096** (FU-521 · FU-522) cài 21:41 khung 21:40–23:20 · **FU-233** + kiểm sống **FU-521** 07:05
  sáng 06/12 · **FU-454** thứ Hai 07/12 · **FU-441** (hạn 09/12, sau lượt cài tối nay) · **FU-462** khung bảo trì 13/12 · **FU-500** chờ owner · **FU-496 · FU-505**
  hạn 10/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 05/12 12:24:38 «có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em.» · 10:08:56 «đồng ý khuyến nghị làm tiếp đi em» (QD-096) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | mục 3 — số đo chỉ đọc trên DB máy chủ; hàm khung doctrine / P3 V98 chạy đúng bản đang phục vụ; ảnh dựng từ mã | `docs/phien_20261205/de_xuat_gop/do_*_out.*` · `kiem_de_xuat_out.txt` · `docs/phien_20261205/de_xuat_gop/anh_de_xuat_gop.png` |
| `DOC_SAID` | chữ trên trang: khung doctrine MB «ĐANG CHẠY OFFICIAL THẬT» · MT «official MT chốt số bằng override nt_consensus» · lịch «xếp hạng rules 20:35»; khung V98 «10 read-only panels … Auto-refresh 60s» + P0 / PENDING | `web/frontend/du-doan-test.html` · `web/backend/main.py` `_build_*doctrine*` · `web/frontend/monitoring.html` · `web/backend/_v98_command_center.py` |

**Lệch (finding bắt buộc):** `DOC_SAID` ≠ `CODE_DID` ở ba chỗ — (1) khung doctrine MB nói doctrine đang áp vào official, mã đang chạy thuần ngữ cảnh từ lượt
04/12 (V11266 · trace V11269); (2) ghi chú MT nói official MT chốt bằng override `nt_consensus`, lớp đó `enabled: False` từ 01/08 (OD-20260801-A); (3) lịch MN/MT
«xếp hạng rules 20:35 + lưới 04:40» — bộ xếp hạng dừng 27/11 (V11204). Cả ba đều nằm trong đề xuất (b). `OWNER_SAID` ≠ `CODE_DID`: không. `OWNER_SAID` ≠
`DOC_SAID`: không.

TanPhatAI cần làm: thêm FU-523 (`OWNER_DECISION_NEEDED`, hạn 13/12 — chờ owner duyệt ảnh `docs/phien_20261205/de_xuat_gop/anh_de_xuat_gop.png`) vào sổ theo dõi; ghi đính chính «review-dashboard đã gỡ từ
03/12 (FU-497)»; QD-096 có mã đi trước tài liệu ở bản làm việc từ sáng 05/12 (chưa commit, chưa cài — cài 21:41, sổ tương tác dòng 05/12 10:08:56); bản FU-523
không có mã đi trước tài liệu.
