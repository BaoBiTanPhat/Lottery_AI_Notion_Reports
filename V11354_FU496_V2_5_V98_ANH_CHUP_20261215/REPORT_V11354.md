# V11354 — Đêm 14→15/12: FU-496 khung v2-5 — /monitoring «🎯 V98 Command Center» là ảnh chụp 09/05/2026 vẫn tô đỏ 10 «❌ NOT FIRED» mỗi ngày dù máy ghi đã dừng có chủ ý ở G4 — TRƯỚC | SAU chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11353) → 15/12 → 00:25 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (hàm `build_payload` đang phục vụ chạy trên máy chủ 23:46 14/12, tiến trình riêng, DB mở chỉ đọc, chặn mạng) + đọc mã kho = máy chủ (băm khớp 5 tệp); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **v2-5**, cũng là **bản 2 của FU-523 ④** (đề xuất 05/12 cho đúng khung này, chưa cài; bài phân tích anh dán 05/12 23:01:17 chỉ ra câu «không phải lỗi đang mở» của bản 1 là quá rộng — V11285 lỗi #2). Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_v2_5.png` (TRƯỚC | SAU đề xuất A, thêm dải P3 khi mở mục gập).
- **Khung là ảnh chụp ngày dựng 09/05/2026 (V98 · FU-176)**, tự làm mới 60 giây nên trông như đang sống:

  | nhóm | khung | thật |
  |---|---|---|
  | ghi cứng cả bảng | P1 SSOT · P2 Runtime parity · P4 Accuracy root cause · P10 Sync checklist | chữ của ngày 09/05 («STALE» · «UNVERIFIED» · «PENDING (will publish in Phase 2)» · P0 · OWNER_GATE_REQUIRED) — không đọc gì |
  | trộn | P3 · P5 · P6 · P8 | đếm dòng thật + danh sách job / FU-169…175 / SP-4.1 / «Next gate 2026-05-21» ghi cứng |
  | đếm | P7 · P9 | đọc bảng shadow |

- **P3 tô đỏ 10 «❌ NOT FIRED» + 1 «UNCLEAR» mỗi ngày.** Thật: 10 máy ghi (9 job V93–V96 · V66.1–V76 + lane thử C16) đăng ký qua `_them_job_thu_nghiem`, chỉ chạy khi `EXPERIMENT_JOBS_ENABLED = True`; công tắc = **False** (`scheduler.py:358`, G4 · V11221 · QD-085 · QD-086 C1 · owner duyệt 4 ảnh G4 ở QD-089). Nhật ký job cuối **01/12 19:16–23:50** giờ VN; bảng nguồn cuối 01/12 (ngày đích 02/12 với V67 · V70 · V73 · C16). Job thứ 11 — **V81** — tắt 31/05 (V10644), gỡ ở **V11210 (QD-083)**; bảng cuối 30/05. ⇒ chữ «NOT FIRED» đọc như lỗi đang mở, trong khi máy ghi dừng có chủ ý.
- **Mọi mã FU khung nêu đều đã đóng** trong sổ theo dõi của kho: FU-160 · FU-162 huỷ, FU-161 đóng ở mức tài liệu, FU-165 · FU-168 · FU-169…175 đóng / xong; mã dạng FU-V96-AUDIT-* · FU-V97.1-* không có trong sổ.
- **Hai phát hiện kèm (ghi nhận, không sửa ở bản này):** (1) **P7 hỏng từ ngày dựng** — câu đọc bảng V94 dùng cột `region` · `would_save` · `would_break` · `false_promotion` mà bảng chưa từng có (lược đồ tạo 08/05 đã là `target_region` …), lỗi bị nuốt ⇒ khung P7 luôn rỗng; (2) **sổ theo dõi trên máy chủ là bản 09/08/2026** — chỉ ảnh hưởng tab «FU History» của khung F (V11352), đã ghi bổ sung vào dòng F của kế hoạch bộ ảnh.
- **Đề xuất** `fu496/de_xuat_v2_5.py`: **A (khuyến nghị) — thu gọn tại chỗ:** bảng «🗄️ Nguồn từng bảng» lên đầu khung (14 bảng: khung · bảng · máy ghi · ngày cuối · số dòng · trạng thái máy ghi ba trạng thái theo công tắc / quyết định), 10 bảng cũ vào mục gập «chỉ để tra lịch sử», P3 ghi «⏸ ĐÃ DỪNG (G4)» / «⏸ ĐÃ GỠ (V11210 · QD-083)», huy hiệu «🗄️ ảnh chụp 09/05/2026». **B — gỡ hẳn khung:** cần mã QD **và** quyết hạ mốc cổng C22 (gỡ hàm nạp làm C22 đỏ vĩnh viễn).
- **Kiểm bằng máy:** K1–K7 đạt — ma trận 16 ca (P3 mã cũ 10 «NOT FIRED» ⇒ mã mới 0) · payload thật 9/9 (thêm phép chặn cụm «không phải lỗi đang mở» — thử chặn: đưa câu cũ lại ⇒ 8/9, thoát 1) · C22 giữ nguyên · khung P4 và cổng QD-096 không đổi.
- **Không đổi số nào:** chỉ đổi cách trình bày và chữ trạng thái; số đếm bảng giữ nguyên.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 14/12 ~19:43 | *"Xem tiếp xử lý dùm anh"* (kèm tin tổng kết V11346 của agent dán lại) | YÊU_CẦU |

Không có câu nào khác của owner từ 19:43 tới lúc ghi báo cáo này. Căn cứ phạm vi:

- **QD-101** (owner 14/12 ~18:40 *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"*): «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt».
- **QD-086 C4:** thay đổi giao diện phải có ảnh owner duyệt trước.
- **05/12 23:01:17** owner *"Xem thêm dùm anh nhé em"* kèm hai bài phân tích dán vào tin — trong đó lỗi #2 của FU-523 bản 1: «V98 "không phải lỗi đang mở" quá rộng». Sổ tương tác dòng 800–801 (V11285).

## 3. Đào bới / phát hiện

### 3.1 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (băm bỏ CR): `monitoring.html` 0bb71d13d4ea · `_v98_command_center.py` b98201826509 · `scheduler.py` 6f7097a987b8 · `_v10958_fu_reader.py` ccf3bc4c6e7b · `main.py` 245d0219cacf — **KHỚP** cả năm; lúc đọc dữ liệu 23:46 băm hai tệp khung đọc lại cũng khớp.

### 3.2 Tra trước khi làm (A54): khung này đã có ba lượt trước

- **FU-176 (V98, 09/05/2026):** dựng khung 10 bảng, chỉ đọc, chỉ admin.
- **FU-522 → QD-096 (cài 05/12):** dòng `CROSS_REGION_LEAKAGE` của P4 đã đổi thành «ĐÃ RÚT LẠI — RL-101». Bản này **giữ nguyên** dòng đó (K7: hàm P4 không đổi, cổng QD-096 cho kết quả giống hệt trên mã cũ và mã mới).
- **FU-523 ④ bản 1 (V11280, 05/12, chưa cài):** huy hiệu «⏸ đã dừng theo QD-085 · dữ liệu tới 02/12» (một ngày gộp cho 13 bảng) + ghi chú «… **không phải lỗi đang mở**». V11285 ghi bản 2 phải: bỏ câu đó; ghi «ảnh chụp 09/05/2026, không cập nhật — có thể còn việc mở ở nơi khác: tra sổ theo dõi»; ngày **từng** bảng nguồn, không gộp. FU-523 gộp vào FU-496 ở V11346.

**Vấp:** bản nháp đầu của v2-5 (dựng trước khi soát lại FU-523 ④) **lặp lại đúng câu «không phải lỗi đang mở»** trong ghi chú khung. Soát lúc viết báo cáo thì bắt được; đã sửa câu, thêm phép K3 chặn cụm này và thử chặn (mục 6), dựng lại ảnh. Ảnh trong bản này là ảnh sau sửa.

### 3.3 P3 — vì sao «❌ NOT FIRED» sai nghĩa

1. **Mã khung** (`_v98_command_center.py:95-150`): mỗi dòng đếm bản ghi của ngày đích (hôm nay / ngày mai); 0 dòng ⇒ «❌ NOT FIRED», không xét máy ghi còn được bật hay không. C16 không có cột ngày ⇒ luôn «UNCLEAR».
2. **Công tắc:** `scheduler.py:358 EXPERIMENT_JOBS_ENABLED = False`; `_v11221` hàm `_them_job_thu_nghiem` (`:370`) chỉ đăng ký job khi công tắc bật. Soát bằng `ast`: cả 9 máy ghi V93.1 · V94.1 · V95 · V96 · V66.1 · V67 · V70 · V73 · V76 và hai job lane thử (`du_doan_test_pre_result_trigger` · `du_doan_test_safety_net_backfill`) đều đăng ký qua hàm này.
3. **Nhật ký job** (`scheduler_logs`, lưu UTC — §55 cộng 7): lượt cuối 01/12 12:16–16:50 UTC = **19:16–23:50 giờ VN**, mỗi job 205–207 lượt. Không có lượt nào sau đó.
4. **Bảng nguồn** (đọc 23:46, chỉ đọc): 

   | bảng | ngày cuối | số dòng |
   |---|---|---|
   | `ai_region_specialist_provider_shadow_results` (V81) | 30/05 | 219 |
   | `v93_wr_gate_filter_audit_shadow` · `v94_cross_region_spillover_aware_shadow` · `v95_data_freshness_audit_shadow` · `v96_master_tracker_daily_snapshot` | 01/12 | 15.028 · 25.820 · 15.030 · 207 |
   | `lag1_adaptive_exploit_signal_shadow` · `test_lane_signal_drift_monitor` | 01/12 | 100.601 · 2.508 |
   | `adaptive_exploit_v67_candidate_trace` · `consensus_v1_trace` · `hybrid_v1_trace` · `du_doan_test_model_budget_daily` | 02/12 (ngày đích) | 2.075 · 1.585 · 672 · 590 |
   | `v95_ai_context_completeness_shadow` (P6) · `v93_mn_save_signal_per_method_shadow` (P7) · `v94_cross_region_leakage_continuous_monitor` (P8) | 01/12 | 9.545 · 5.235 · 4.266 |

5. **Crontab:** không còn dòng chạy nào cho lane thử / `_v98_` / `_materialize_v9` (`_v10703`: 0 dòng chạy, 1 dòng chú thích).

⇒ 10/11 dòng P3 là máy ghi **dừng có chủ ý** có căn cứ (công tắc G4 hoặc QD-083), không phải lỗi. Chỉ đọc theo công tắc / quyết định — không suy từ tuổi dữ liệu (bài học V11285).

### 3.4 Các khung ghi cứng — đọc từ mã

- **P1 · P2 · P4 · P10** (`_v98_command_center.py:48-93` · `:152-194` · `:367-383`): trả về từ điển cố định — commit, phiên bản, mức P0, trạng thái «PENDING» của ngày 09/05.
- **P3 · P5 · P6 · P8:** P5 = 5 dòng đọc từ ảnh chụp V96 (`FU-V96-AUDIT-1..5`) + 7 dòng FU-169…175 ghi cứng (`:212-221`); P6 = «SP-4.1 (V97, 2026-05-08)» + danh sách trường ghi cứng + đếm hôm nay (rỗng); P8 = đếm hôm nay (0) + «Next gate 2026-05-21» ghi cứng.
- Ngày hôm nay trong khung dùng `date.today()` — máy chủ chạy giờ +07 nên đúng giờ VN (đo `tzname` = +07).

### 3.5 Trạng thái FU khung nêu — sổ theo dõi của kho

FU-160 `CANCELLED` · FU-161 `DEPLOYED_DOCS_ONLY` · FU-162 `CANCELLED` · FU-164 `CANCELLED` · FU-165 · FU-168 · FU-171 · FU-173 · FU-174 · FU-175 `CLOSED` · FU-169 · FU-172 `DONE` · FU-170 `RESOLVED`. Mã FU-V96-AUDIT-* · FU-V97.1-* không có trong sổ (mã riêng của V96–V97). ⇒ ghi chú khung nói đúng điều đó và trỏ «việc treo hiện tại: sổ theo dõi», không nói «không phải lỗi đang mở».

### 3.6 P7 hỏng từ ngày dựng (ghi nhận, chưa sửa)

`_panel_bundle_conversion` (`:269-305`) đọc bảng V94 bằng `SELECT region, …, SUM(would_save), SUM(would_break), SUM(false_promotion), SUM(in_actual_target)`. Bảng thật có `target_region` · `in_actual_target` · `selected_for_test_lane` … — **không** có bốn cột kia; lỗi `no such column: region` bị khối `except sqlite3.OperationalError` nuốt ⇒ danh sách luôn rỗng. Lược đồ ở commit tạo bảng (`1cd2833`, 08/05) đã là `target_region` ⇒ **chưa từng hiện** từ ngày dựng 09/05. Phần V93 của P7 chạy đúng, rỗng vì cửa sổ 5 ngày không còn dữ liệu (bảng dừng 01/12). Đề xuất A **không sửa** câu này (khung cũ chỉ còn để tra lịch sử); bảng «Nguồn từng bảng» vẫn đếm đúng bảng V94.

### 3.7 Sổ theo dõi trên máy chủ là bản 09/08/2026

Đọc trạng thái FU bằng bộ đọc của máy chủ thì ra FU-160 · FU-162 · FU-164 `AWAITING_OWNER_OK` — lệch sổ kho (`CANCELLED`). Tệp `docs/FOLLOW_UP_TRACKER.md` trên máy chủ: sửa lần cuối 09/08/2026 (V11050), 634 KB; bản kho 1,62 MB, băm khác. Trong các mô-đun `main.py` nạp, chỉ `_v87_master_board` (khung F · tab «FU History» 267 mục) đọc tệp này. V11352 (khung F) chỉ khẳng định «payload thật» — đúng là payload máy chủ đang trả — nên **không cần rút lại**; em ghi bổ sung vào dòng F của `KE_HOACH_BO_ANH.md` để anh biết khi chọn A/B cho khung F. Chép sổ lên máy chủ là việc cấu hình máy chủ ⇒ ngoài phạm vi QD-101, chờ anh quyết.

### 3.8 Ai còn đọc thứ sẽ đổi (§60.2) — K4

Quét `web/` theo khoá payload V98 / chuỗi P3: 7 tệp — `_v98_command_center.py` (sửa ở đây) · `monitoring.html` (sửa ở đây) · `main.py` (route chỉ gọi `build_payload`, không đọc khoá) · `_v20261205_cai_qd096.py` + `_v20261205_kiem_qd096.py` (đọc khung P4 — không đổi, K7) · `_tmp_mon_0.js` + `_v10823_js_check.js` (bản chép cũ, không phục vụ). Chưa phân loại: 0.

### 3.9 Cổng C22 khoá việc gỡ hẳn

`_v10900_consistency_guard.kiem_giao_dien` (C22) đòi số hàm `load…` và `setInterval(` của `monitoring.html` không bao giờ thấp hơn mốc cao nhất, kích thước không giảm quá 10%. Gỡ `loadV98CommandCenter` ⇒ C22 đỏ vĩnh viễn. Hạ mốc C22 là quyết định của anh ⇒ phương án B cần mã QD. Phương án A giữ hàm nạp: load* 76→76 · setInterval 2→2 · 660.810→663.875 byte.

## 4. Hướng xử lý và vì sao chọn

- **A (khuyến nghị) thu gọn tại chỗ** thay vì gỡ: không đụng C22, không mất lịch sử (10 bảng cũ vẫn mở được trong mục gập), và người xem thấy ngay câu trả lời đúng cho câu hỏi khung từng trả lời sai — «máy ghi nào còn chạy».
- **Nhãn buộc vào bằng chứng:** bảng nguồn ghi ba trạng thái — «⏸ đã dừng» chỉ khi công tắc G4 nói tắt (kèm QD-085 · QD-089) hoặc job đã gỡ (V11210 · QD-083); công tắc bật mà bảng cũ ⇒ «dữ liệu cũ — chưa rõ vì sao»; đọc công tắc / bảng lỗi ⇒ «không xác định». Công tắc đọc trong tiến trình (`sys.modules["scheduler"]`) nếu là bool, không thì đọc phép gán trong `scheduler.py` bằng `ast` (đúng một phép gán, phải là bool). Bật lại G4 thì nhãn tự về «đang ghi» / «dữ liệu cũ» mà không phải sửa chữ.
- **Số thật thắng nhãn:** dòng P3 có bản ghi hôm nay ⇒ «✅ FIRED» dù công tắc tắt.
- **Ghi chú khung đúng yêu cầu V11285:** «ảnh chụp, không cập nhật — có thể còn việc mở ở nơi khác: tra sổ theo dõi»; ngày cuối của **từng** bảng trong bảng nguồn.
- **Không sửa P7 và không chép sổ lên máy chủ** ở bản này: P7 nằm trong khung cũ chỉ để tra; chép sổ là cấu hình máy chủ (QD-101 «CHƯA ĐƯỢC»).

## 5. Đã làm gì

1. So băm 5 tệp với máy chủ — khớp (3.1).
2. Đọc mã khung (`_v98_command_center.py` 413 dòng), hàm nạp trang (`monitoring.html:9367-9576`, tiêu đề `:2843`, ghi chú `:2844-2846`, bộ lọc nhóm CŨ `:8537`), route (`main.py:19479`), công tắc G4 + hàm đăng ký (`scheduler.py:358` · `:370`).
3. Tra ba lượt trước của khung (3.2) — sau khi bắt lỗi lặp câu bản 1.
4. `fu496/doc_du_lieu_v2_5.py` (kho riêng) — chạy hàm `build_payload` đang phục vụ trên máy chủ: DB mở chỉ đọc, chặn mạng, không ghi bytecode, không nạp `scheduler` (công tắc đọc bằng `ast`), crontab chỉ đếm dòng; thêm ngày cuối / số dòng 14 bảng, nhật ký job, trạng thái FU, lỗi P7, cột bảng V94. Ra `du_lieu_v2_5.json` (kho riêng).
5. `fu496/de_xuat_v2_5.py` — backend 6 chỗ (khối hằng + 2 hàm `_cong_tac_g4` · `_trang_thai_nguon`, P3 ghi «⏸», 4 khoá payload mới) · trang 5 chỗ (huy hiệu · ghi chú · màu dòng ⏸ · bảng nguồn + mục gập · huy hiệu meta). Phép K1–K7:
   - K1 áp được (chuỗi cũ khớp đúng 1 lần, bản LF) · backend biên dịch · `node --check` cũ / mới đạt;
   - K2 ma trận 16/16 (G4 tắt / bật × bảng có / thiếu × ngày cuối hôm qua / cũ; công tắc trong tiến trình / tệp / hai phép gán / không có tệp / không phải bool; P3 mã cũ 10 «NOT FIRED» + 1 «UNCLEAR» ⇒ mã mới 0 + V81 «ĐÃ GỠ» + 10 «ĐÃ DỪNG (G4)»; có dòng hôm nay ⇒ «✅ FIRED»);
   - K3 payload thật 9/9 (TRƯỚC 10 «NOT FIRED» ⇒ SAU 0 · bảng nguồn 14 dòng ⏸ · P0 / OWNER_GATE_REQUIRED của bảng cũ chỉ còn trong mục gập · ngày từng bảng đúng · trang mới + backend cũ không lỗi · meta có ngày ảnh chụp · **không còn cụm «không phải lỗi đang mở»**);
   - K4 quét ngược 7 tệp, chưa phân loại 0 · K5 trang 5 khối đổi, tất cả trong khung V98 / hàm nạp · K6 C22 giữ nguyên · K7 hàm P4 không đổi, cổng QD-096 giống hệt trên mã cũ / mới.
6. `fu496/anh_v2_5.py` (kho riêng) — ảnh trong Edge không giao diện: CSS trang + hàm nạp nguyên văn, payload thật; cột TRƯỚC thay P1 · P2 bằng một dải xám ghi rõ «ẩn trong ảnh công khai» (chi tiết vận hành máy chủ ghi cứng ngày 09/05). Đã xem ảnh (sau sửa ghi chú).
7. `fu496/KE_HOACH_BO_ANH.md` — dòng v2-5 «đã dựng» + mục ảnh + ghi chú cài; dòng F thêm phần sổ máy chủ 09/08.
8. `fu496/ghi_tai_lieu_v11354.py` — chạy khô, rồi `--ghi`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `so_sha_trang.py` (5 tệp) | KHỚP |
| `doc_du_lieu_v2_5.py` | `DOC_DU_LIEU_V2_5=XONG` 23:46 14/12 · băm hai tệp khung đọc lại khớp kho |
| `de_xuat_v2_5.py` | `DE_XUAT_V2_5=AP_DUOC` (K1–K7) — đầu ra `de_xuat_v2_5_out.txt` |
| thử chặn phép mới ở K3 (RM-15) | đưa câu «không phải lỗi đang mở» lại vào bản chép tạm ⇒ K3 8/9, `DE_XUAT_V2_5=CHUA_DAT`, thoát 1; bản chép tạm đã xoá |
| `anh_v2_5.py` | `ANH_V2_5=XONG`, đã xem ảnh |
| `ghi_tai_lieu_v11354.py` chạy khô / `--ghi` | xem bản ngữ cảnh mục «Kết quả cổng» |
| `_v11062` · `_v11027` · QD-101 · `_v10920` · `_v11085` / `_v11088` · `_v10921` ① ② | xem bản ngữ cảnh mục «Kết quả cổng» |

**Phiếu cài (khi anh duyệt A):** chưa lập ở bản này vì chưa cài. Khi cài: hai tệp `monitoring.html` + `_v98_command_center.py` cùng lượt, khởi động lại `lottery` (mô-đun nạp lười trong route), so PID trước / sau, băm 4 bảng khoá, kiểm route thật trả 4 khoá mới + trang hiện bảng nguồn; ngoài giờ cấm QD-086 C7.

## 7. Vướng vấp

- **Lặp lại câu sai của bản 1** — ghi chú khung bản nháp có «không phải lỗi đang mở», đúng lỗi #2 anh đã chỉ ra 05/12. Nguyên nhân: em tra kế hoạch bộ ảnh (dòng v2-5 ghi «nối FU-160/161/162/165/168 · ngày từng bảng nguồn») nhưng chưa mở lại V11285 / FU-523 ④ trước khi viết câu chữ — cùng bài học V11353 («tra kế hoạch + sổ theo dõi theo từ khoá thẻ **trước** khi đào»). Bắt được trước khi gửi; đã sửa + thêm phép chặn + thử chặn.
- **K5 lần đầu treo hơn 10 phút** — so khác biệt theo từng ký tự trên tệp ~1 MB ⇒ đổi sang so theo dòng (2 giây). Em dừng ba tác vụ nền của chính em.
- **K3 lần đầu báo trượt giả** — câu giải thích `ghi_chu_fu` có chữ «OWNER_GATE_REQUIRED» hợp lệ ⇒ loại câu đó khỏi phép dò.
- **K4 danh sách cứng quá chặt** ⇒ đổi sang phân loại từng tệp.
- **Ảnh đầu:** màu tiêu đề khó đọc, cột chật, dải P3 nằm ngoài khung ⇒ bỏ màu chữ ép, thêm `nowrap`, bọc dải vào khung. Qua nửa đêm ngày đích tự nhảy 15/16 ⇒ chép `expected_date` từ payload thật.
- **Em từng nói «6/10 bảng ghi cứng»** — đếm lại chính xác: 4 ghi cứng cả bảng + 4 trộn + 2 đếm (mục 1).

## 8. Gỡ về

Không áp dụng cho máy chủ vì lượt này không cài, không đổi mã đang phục vụ, không ghi DB (đọc máy chủ chỉ đọc, không để lại tệp). Tệp mới chỉ nằm trong `docs/phien_20261206/chi_thi_1412/fu496/` + bốn mặt tài liệu ⇒ gỡ = `git revert` commit V11354. Khi cài sau này: phiếu cài 6 mục (`PRJ-INSTALL-CHECKLIST-001`) ghi lệnh trả lại hai tệp.

## 9. Theo dõi tiếp

| việc | hạn | ai chặn | chặn ở đâu |
|---|---|---|---|
| FU-496 — 7 bộ ảnh chờ anh duyệt: tab «Hiệu quả» A/B (`anh_cai_dat.png`) · a3b (`anh_a3b.png`) · v2-11 (`anh_ngay_vn.png`) · G3 (`anh_g3.png` + `anh_g3_mb.png`) · F A/B (`anh_f.png`) · v2-3 (`anh_v2_3.png`) · **v2-5 A/B (`anh_v2_5.png`)** | 17/12 | owner | chọn ảnh (QD-086 C4); v2-5 B cần thêm mã QD + quyết mốc C22 |
| FU-496 — a3c + a3d giao diện sáng · G3-số (phần luật trong «Điểm tổng hợp / Tin cậy») | 17/12 | owner | cần quyết / mã QD |
| Sổ theo dõi trên máy chủ bản 09/08 (khung F tab «FU History») | — | owner | chép sổ lên máy chủ = cấu hình máy chủ, ngoài QD-101 |
| P7 khung V98 hỏng từ ngày dựng | — | — | ghi nhận; theo A khung cũ chỉ còn để tra, không sửa |
| FU-539 — kiểm tự nhiên bộ cào 539c v3 | 16/12 | agent | sau 18:45 ngày 15/12 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) |
| FU-493 — F05 trên bản chép | 19/12 | agent | — |
| FU-501 — chuẩn bị G6 | 30/12 | agent | — |
| FU-183 | 26/02/2027 | — | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · 14/12 ~18:40 ⇒ QD-101 «… dựng bộ ảnh …» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» · 05/12 23:01:17 *"Xem thêm dùm anh nhé em"* + bài phân tích chỉ ra «V98 "không phải lỗi đang mở" quá rộng» | `docs/SO_TUONG_TAC_OWNER.md` (dòng 800–801) · `OWNER_DECISION_LEDGER.json` QD-101 · QD-086 · V11285 |
| `CODE_DID` | công tắc G4 = False, 10 máy ghi chỉ đăng ký khi bật; V81 gỡ ở V11210; nhật ký job cuối 01/12 19:16–23:50 VN; bảng nguồn cuối 01–02/12; P3 tính «NOT FIRED» chỉ từ số dòng; P7 đọc cột không tồn tại từ 09/05 | `scheduler.py:358` · `:370` · `_v98_command_center.py:95-150` · `:269-305` · `du_lieu_v2_5.json` (kho riêng) · commit `1cd2833` |
| `DOC_SAID` | khung tự mô tả «10 read-only panels … Auto-refresh 60s» và tô P3 «❌ NOT FIRED»; P4 / P5 ghi FU-160 · 162 · 165 · 168 · 169…175 như việc đang mở; kế hoạch bộ ảnh dòng v2-5; FU-523 ④ bản 1 «không phải lỗi đang mở» | trang /monitoring (dữ liệu route) · `KE_HOACH_BO_ANH.md` · `docs/phien_20261205/de_xuat_gop/de_xuat_sua.py` |
| lệch | giao diện (`DOC_SAID`) nói «NOT FIRED» / P0 đang mở trong khi máy ghi dừng có chủ ý và FU đã đóng (`CODE_DID` + sổ theo dõi); sổ theo dõi máy chủ (09/08) lệch sổ kho | mục 1 · 3.3 · 3.5 · 3.7 |

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11354 — FU-496 khung v2-5 xong (= FU-523 ④ bản 2, sửa đúng lỗi #2 của bản 1), nay 7 bộ ảnh chờ owner duyệt, chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận khung /monitoring «V98 Command Center» là ảnh chụp 09/05/2026 — «❌ NOT FIRED» ở P3 là máy ghi dừng có chủ ý (G4 · V11210), chữ P0 / OWNER_GATE_REQUIRED là của ngày 09/05; việc treo hiện tại tra sổ theo dõi; (3) ghi nhận sổ theo dõi trên máy chủ là bản 09/08/2026 (chỉ tab «FU History» khung F đọc), chờ owner quyết có chép lên không; (4) code không đi trước tài liệu ở bản này (không cài).
