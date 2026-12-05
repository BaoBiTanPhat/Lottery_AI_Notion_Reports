# V11284 — QD-096: duyệt ảnh FU-521 (nhãn «Luật: TẮT» · huy hiệu bảng luật đóng băng) + ảnh FU-522 (hai chỗ mã chép số đã rút) · Phase 20 sau cổng 14b — đã cài 05/12

> Phiên: 05/12/2026 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** (8 tệp đang chạy trên máy chủ, đọc lại sha) · FU-522 **RUNTIME_PROVEN**
> (hàm route gọi trả bản mới) · FU-521 ①② chờ lượt combo đầu sau cài (06/12 05:15) · ③ DEPLOYED. Không đổi số chính thức; prompt official không đổi
> ký tự nào.

## 1. Tóm tắt

QD-096 đã cài — ảnh FU-521 (trang Cài đặt ô «Luật: TẮT» + khung Lý giải theo trường `trang_thai_luat` combo ghi từ lượt sau cài; /monitoring 6 huy hiệu «⏸ đã dừng …» cho bảng luật đóng băng) · ảnh FU-522 (dòng P4 CROSS_REGION_LEAKAGE «đã rút» RL-101 · chuỗi `PLAY_RECOMMENDATION` MT nhãn rút lại RL-098) · Phase 20 prompt AI cũ sau cổng 14b; cài 21:41 05/12 (một lần khởi động lại): PID 2536965 → 2670665 · «Added job» 19 (job luật 0) · dòng «DỪNG — QD-095 (A)» 3 · Traceback 0 · admin ⇒ 401.

- Ảnh «SAU» dựng từ chính mã mới (chạy thật hàm `settings.js` / đoạn JS bảng P4 với lý giải combo MN 05/12 thật): `docs/phien_20261205/qd096/anh_sau_qd096.png`.
- Phase 20: phép thử dump prompt trên bản sao 9/9 ĐẠT — prompt Y HỆT ở cấu hình production và ở lane cũ; mã cũ + 1 luật tay bật ⇒ chèn khối luật;
  mã mới ⇒ chặn; mở cờ 14b ⇒ khối quay lại (cổng theo đúng cờ).

## 2. Owner yêu cầu gì (nguyên văn)

05/12/2026 10:08:56 — *«đồng ý khuyến nghị làm tiếp đi em»* — trả lời bảng 3 câu cuối tin tổng kết sáng 05/12 (~08:5x): 1 duyệt ảnh FU-521 (khuyến nghị «ok
ảnh») · 2 duyệt ảnh FU-522 (khuyến nghị «ok ảnh», cài chung FU-521 một lần khởi động lại, có thể tối nay 21:40–23:20) · 3 cho phần prompt AI cũ (Phase 20)
dùng chung công tắc tắt luật như combo (khuyến nghị «Có», gộp cùng lần cài). Ghi `docs/SO_TUONG_TAC_OWNER.md` · QD-096.

05/12/2026 12:24:38 — *«có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em.»* — trả lời câu hỏi cuối tin tổng kết 11:00 (làm MỘT ảnh
đề xuất gộp cho các chỗ «ngoài ảnh» phát hiện lúc quét ngược QD-096 + lỗi ngày UTC). Đã làm ở bản RIÊNG chiều 05/12 (FU-523: ảnh + báo cáo công khai,
chưa đổi mã — chờ duyệt ảnh, QD-086 C4); không thuộc lượt cài này. Ghi `docs/SO_TUONG_TAC_OWNER.md`.

05/12/2026 14:32:04 — *«Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em»* (+ một bài phân tích dán kèm:
4 điểm kiểm soát trước «final»). Đã trả lời ở bản RIÊNG chiều 05/12 (V11281: 4/4 điểm đúng; combo-super còn 3 lớp đổi điểm trước khi chọn số — FU-524
chờ anh quyết; FU-525 ma trận prompt A-10); không thuộc lượt cài này, không đổi phạm vi cài QD-096.

## 3. Đào bới / phát hiện

1. Phase 20 (`gpt_analyzer.create_analysis_prompt`, khối «QUY LUẬT SOI CẦU [LEGACY REFERENCE]» + mệnh lệnh hội tụ / chốt gấp): đường official đã bỏ qua
   từ 03/12 (prompt thuần ngữ cảnh FU-519 · QD-094 — `if _ctx_only: raise …` đứng trước); 0/160 luật tay đang bật ⇒ cổng mới là lớp chặn thứ hai.
2. `main.py` nạp lỗi bằng `RuntimeError` (không phải `ImportError`) khi thiếu `SESSION_SECRET` (V11049) — đo trên bản sao 05/12: nhánh dự phòng
   chỉ bắt `ImportError` sẽ rơi xuống «Cảnh báo … injection error». Cổng Phase 20 bắt `Exception` ⇒ đọc cờ lỗi kiểu nào cũng về `'off'`.
3. Máy dev thiếu gói `anthropic` / `google-genai` ⇒ dump cục bộ chỉ dựng được prompt lượt `gpt-oss-120b` (mỗi miền 1). Phase 20 nằm trong
   `create_analysis_prompt`, không phụ thuộc model ⇒ đủ để thử cổng; số lượt ghi đúng 3/miền-model chụp được, không ghi «9».
4. Khối luật khác trên /monitoring (theo ghi chú ảnh FU-521): tab Rules V87 (đọc `mined_rules` · `mined_rule_effectiveness`) ⇒ huy hiệu ở tiêu đề
   thẻ con; Source Semantics phần «mined_rules keyed» ⇒ huy hiệu ở đầu mục (khung còn đọc dữ liệu sống nên KHÔNG vào nhóm «cũ»); chase-bias · total-v2
   đã có huy hiệu G4 (bảng không phải bảng luật); «🔬 MB chỉ D-1 — so sánh shadow rule» đọc `shadow_rule_d1_comparison` — máy ghi
   `_run_shadow_rule_d1_recent` tắt từ V11221 G4 (cờ `EXPERIMENT_JOBS_ENABLED`), dữ liệu tới 01/12, đợt G4 bỏ sót ⇒ gắn «đã dừng theo QD-085».
5. Ngày huy hiệu đo trên DB máy chủ (mode=ro): `mined_rule_effectiveness.date` 2026-12-04 · `mined_rules.mined_at` 2026-11-30 ·
   `shadow_rule_d1_comparison.date` 2026-12-01 — bảng đóng băng, bộ sửa đo lại lúc ghi phải trùng.
6. Quét ngược (§60.3, `quet_nguoc_qd096_out.txt`): phải xử 0 · đường ra số đã gác 3 (combo PHASE 3c ×2 · Phase 20) · giao diện đã
   xử 8 · giao diện ngoài ảnh (ghi nhận) 2 (thẻ «Manual Rules WR» khu quản lý luật tay) · hàm không ai gọi 4
   (`main._extract_prize_tails_from_rules` · `knowledge_weights.get_p1_rules_numbers` — chỉ khối `__main__` / `test_knowledge.py`) · demo 1
   (ảnh G4 ở máy dev, không có trên máy chủ) · mã 33 · chú thích 4. SQL thẳng vào `pattern_rules`: `filter_2_so_cuoi` (route
   xem `/api/filter-2-so-cuoi` · `/api/review-hub/filter` — không ra số).
7. Trang khác còn đọc bảng luật đóng băng (ngoài ảnh — không đổi trong bản này): `/du-doan-test` khung doctrine — MB còn ghi «ĐANG CHẠY OFFICIAL THẬT»
   · «đã áp doctrine» dù prompt official thuần ngữ cảnh từ lượt 04/12 (V11266 · trace V11269), bảng `mined_rules_mb_daily` / `mb_rule_context` dừng 04/12;
   MN/MT lịch «xếp hạng rules 20:35» dừng 27/11 (V11204) ⇒ đề xuất ở FU-523. `review-dashboard.html`: soát lại chiều 05/12 — trang ĐÃ GỠ từ 03/12
   (FU-497: `/review-dashboard.html` 404 · `/review-dashboard` 307 → `/filter` 410) ⇒ không ai thấy; câu «review-dashboard còn đọc bảng luật đóng
   băng» trong tin 11:00 là chưa đúng (đính chính ở FU-523).
8. Bảng P4 V98 còn dòng khác mang số cũ (vd D_2_REGION_GATED «MN +11.67pp BOOST») — ngoài ảnh FU-522, chưa ai đo lại ⇒ đề xuất nhãn «ảnh chụp 09/05/2026»
   cho cả khung V98 ở FU-523.

## 4. Hướng xử lý và vì sao chọn

- Phase 20 đi sau ĐÚNG cổng `MINED_RULES_MODE` của 14b như combo PHASE 3c (QD-095 C1) — một điều kiện, gỡ về một chỗ; phạm vi `'all'` (các giá trị
  khác của `MINED_RULES_APPLY_TO` là luồng khác).
- Combo ghi MỘT trường `trang_thai_luat` (ảnh ②: «Lý giải combo ghi thêm MỘT trường trạng thái luật»), không sửa dòng đã lưu ⇒ giao diện tự chọn nhánh;
  dòng cũ hiện như trước (đúng ảnh ①).
- Huy hiệu cùng kiểu G4 (`.v11221-da-dung` + `data-v11221-bang/ngay`) ⇒ bộ lọc tự xếp khung vào nhóm «cũ» và phép ngày G4 (`kiem_ngay_cuoi.py --vps`) tự
  soát thêm 4 khung mới; hai huy hiệu trong nội dung (V87 · Source Semantics) do phép QD-096 K4 soát.
- Không đổi số lần `setInterval(` / hàm `load*` của monitoring.html (C22: 2 → 2 · 76 → 76).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| `gpt_analyzer.py` Phase 20 | `active_rules = get_pattern_rules(...)` mọi lượt không thuần ngữ cảnh | chỉ khi `_rm_p20 != 'off' and _ra_p20 == 'all'` (cờ đọc từ `main`, lỗi ⇒ 'off'); không thì `[]` + in «[Phase 20] ⏸️ luật tay TẮT theo cổng 14b» | V11284 | K1 (ast) · dump 9/9 |
| `combo_super.py` lý giải | không có trường trạng thái luật | `reasoning_data["trang_thai_luat"] = {trang_thai: TAT/BAT, mined_rules_mode, pham_vi, can_cu}` theo cổng PHASE 4 | V11284 | K2 (ast) |
| `settings.js` / `settings.html` | ô «Manual Rules X%» + gợi ý «⚡ Weights sẽ tự điều chỉnh…»; khung Lý giải «Manual Rules: X%» | lý giải TẮT ⇒ ô «TẮT / Luật» màu nhạt + gợi ý «Luật đào + luật tay không cộng điểm từ 03/12…»; khung Lý giải «Luật: TẮT (QD-091 14b · QD-095 — không cộng điểm)»; dòng cũ như trước · `settings.js?v=20261205-qd096` | V11284 | K3 · ảnh SAU |
| `monitoring.html` huy hiệu | 4 khung luật + tab Rules V87 + phần «mined_rules keyed» không nhãn | 6 huy hiệu «⏸ đã dừng theo QD-095 / QD-085 · dữ liệu tới DD/MM» (ngày = DB) | V11284 | K4 · `kiem_ngay_cuoi --vps` |
| `_v98_command_center.py` P4 | CROSS_REGION_LEAKAGE mức P0 · trạng thái thu thập 30 ngày · số spillover V94 (đã RÚT LẠI — RL-101) | mức «đã rút» · «ĐÃ RÚT LẠI (không còn là lỗi mở)» · tham chiếu RL-101 (số đo ngoài cửa sổ chọn — PRJ-SELECTION-WINDOW-001) · «RL-101 · FU-522» | V11284 | K5 · `build_payload` |
| `monitoring.html` bảng P4 | nền theo P0/P1 | dòng «đã rút» nền #f5f5f5, chữ mức #555 | V11284 | K5 |
| `main.py` `PLAY_RECOMMENDATION` MT | chuỗi «warn» chép số đã RÚT LẠI (RL-098) | nhãn rút lại RL-098 | V11284 | K6 |
| (mới) `_v20261205_kiem_qd096.py` · `_v20261205_cai_qd096.py` | — | phép máy K1–K6 + thử chặn 10/10 · bộ cài (kiểm trước · thử sau · cài) | V11284 | sổ QD-096 |
| máy chủ (sha) | gpt_analyzer.py ac20c062caa25845 · combo_super.py 48340cb4120e346a · _v98_command_center.py 57fd9fad1221047f · main.py 6ae084efc2b9aefa · settings.js b0ea019e9aceb976 · settings.html 09895b458ce43bc6 · monitoring.html f07682063d66cca9 · _v20261205_kiem_qd096.py MISSING | gpt_analyzer.py ff0db2020a70cb0c · combo_super.py b1145f6a9bd05f7c · _v98_command_center.py b98201826509f454 · main.py 849ae5250dea308a · settings.js 610552bfd1172c62 · settings.html ae95b543884da255 · monitoring.html 0bb71d13d4ea2f69 · _v20261205_kiem_qd096.py 98214799325e5b62 | V11284 · 21:41 | bộ cài bước 3 |
| FU-521 · FU-522 | OWNER_DECISION_NEEDED · OWNER_DECISION_NEEDED | DEPLOYED_PENDING_LIVE_VERIFY (06/12) · CLOSED_PASS | V11284 | — |

## 6. Cổng kiểm

Chạy khô (`sua_qd096_chay_kho_out.txt`): phép QD-096 trên mã CŨ TRƯỢT cả 6 (đối chứng âm) · mã MỚI ĐẠT 6/6 · thử chặn 10/10 · phép QD-095 ĐẠT + thử chặn
7/7 · phép 14b ĐẠT + thử chặn 11/11 · `_v11001_kiem_prompt` ĐẠT · C22 giữ nguyên. Dump Phase 20 (`thu_phase20_out.txt`): P1 mặc định A≡B (6 tệp) · P2 lane off A≡B (6 tệp) · P3 mã cũ + 1 luật bật … 9/9.
Thử phép sau-cài trên mã cũ (`cai_qd096_thu_sau.txt`) ĐẠT (mọi phép đọc đúng bản cũ). Bộ cài `web/backend/_v20261205_cai_qd096.py --cai`: bước 0 (khung giờ ·
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
KIEM_QD096=DAT · KIEM_QD095=DAT · DOT_TOI_20261203=DAT · `build_payload` V98 mức 'đã rút' · /settings.js?v=… + /settings đúng sha mới
· huy hiệu khớp DB máy chủ 36 nhãn · lệch 0 · _v10647 14 phép OK · QD-027 ĐẠT) → 4 bảng khoá (predictions = (+0) · final_bundles = (+0) · lottery_results = (+0) · model_daily_eval = (+0)).
`_v10920` sau cài: 0 TRÔI. Cổng báo cáo ① ②.

## 7. Vướng vấp

- Phép K3 lần đầu trượt ở chính phép: mốc «.o-luat-tat{» xuất hiện 2 lần (có dòng giao diện sáng) ⇒ mốc đổi thành nguyên dòng luật màu tối.
- Dump Phase 20 lần đầu TRƯỢT do phép thử: (1) dò sai tên khối («[LEGACY]» thay vì «[LEGACY REFERENCE]»); (2) đòi 9 lần chụp trong khi máy dev chỉ có
  gói của `gpt-oss-120b`; (3) `main.py` không nạp được khi thiếu `SESSION_SECRET` ⇒ dùng chuỗi GIẢ cho bản sao + sửa nhánh dự phòng thành `except Exception`
  (mục 3.2). Lần hai 9/9.
- Phép quét ngược lần đầu xếp nhầm hàm chỉ được gọi trong khối `__main__` thành «đường ra số chưa gác» ⇒ dò người gọi bằng ast, loại khối `__main__`.

## 8. Gỡ về

Máy chủ: chép bản `.pre_qd096_20261205` của 7 tệp (`gpt_analyzer.py` · `combo_super.py` · `_v98_command_center.py` · `main.py` · `settings.js` ·
`settings.html` · `monitoring.html`) về đúng chỗ cũ · xoá `_v20261205_kiem_qd096.py` · `systemctl restart lottery` · so PID. Kho: `git revert` commit này.
Dòng combo đã ghi `trang_thai_luat` không cần sửa (trường thừa, giao diện cũ bỏ qua).

## 9. Theo dõi tiếp

- FU-521 (hạn 06/12): kiểm sống — lý giải combo MN 05:15 06/12 có `trang_thai_luat` TAT · trang /settings (mã đang phục vụ) ô «TẮT / Luật» (ảnh headless).
- FU-523 (ngoài ảnh QD-096 — ảnh đề xuất gộp + báo cáo công khai chiều 05/12, chờ owner duyệt): thẻ «… WR» trang Cài đặt (Luật tay «-» · chữ số chìm ·
  «WR» không nền) · khung doctrine `/du-doan-test` · khung V98 (ảnh chụp 09/05) · ngày UTC (ô trọng số + cùng họ). review-dashboard: đã gỡ từ 03/12.
- FU-486 · FU-520 (đóng tối 05/12 — bản riêng) · FU-233 (06/12 07:05) · FU-454 (07/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 05/12/2026 10:08:56 «đồng ý khuyến nghị làm tiếp đi em» (QD-096) · 12:24:38 «có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em.» (FU-523 — bản riêng) · 14:32:04 «Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em» (V11281 — bản riêng) | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-096 |
| `CODE_DID` | mục 5 — 7 tệp + phép mới, một lần khởi động lại | `docs/phien_20261205/qd096/cai_qd096_dau_ra.txt` · `sua_qd096_chay_kho_out.txt` · `thu_phase20_out.txt` · `anh_sau_qd096.png` |
| `DOC_SAID` | ảnh duyệt FU-521 («Ô «Luật» hiện TẮT khi lý giải ghi trạng thái tắt» · «khối luật khác … đọc bảng luật thì gắn cùng huy hiệu») · ảnh FU-522 · REPORT V11272 mục 3.11 (Phase 20 «ngủ») | `docs/phien_20261204/qd095/anh_qd095_giao_dien.png` · `docs/phien_20261205/fu522/anh_fu522_giao_dien.png` |

Lệch: có — `DOC_SAID` ảnh FU-521 liệt kê khối luật khác «tab Rules master-board · chase-bias · total-v2 · source-semantics» ≠ `CODE_DID` soát thật: chase-bias ·
total-v2 không đọc bảng luật (đã có huy hiệu G4) và thêm khung «MB chỉ D-1» (đọc bảng so sánh luật, máy ghi tắt từ G4) ⇒ ghi đúng từng khung ở mục 3.4.

TanPhatAI cần làm: cập nhật sổ theo dõi — FU-521 `DEPLOYED_PENDING_LIVE_VERIFY` (hạn 06/12) · FU-522 `CLOSED_PASS`; sổ quyết định QD-096 mới (đã thi hành
cả ba câu; bổ sung cho QD-095 — khoản 3 + cổng C1 sang Phase 20); theo dõi kiểm sống FU-521 sáng 06/12; không có code đi trước tài liệu.
