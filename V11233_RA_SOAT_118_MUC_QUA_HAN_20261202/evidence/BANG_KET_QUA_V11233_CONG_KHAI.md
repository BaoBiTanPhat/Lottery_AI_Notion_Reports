# Kết quả rà 118 mục FOLLOW-UP quá hạn — V11233 · 02/12/2026

> Theo QD-071: rà lại một lượt, mỗi mục một kết cục có căn cứ, mục còn giữ có hạn mới. Đề xuất gốc của agent rà: `BANG_RA_SOAT_QUA_HAN_20261202.md`; agent chính kiểm máy rồi đổi 3 đề xuất, đóng thêm 3 mục sau hai phép chỉ đọc.

| kết cục | số mục |
|---|---:|
| ĐÓNG — đã bị thay (`CANCELLED`) | 46 |
| ĐÓNG — đã làm ở bản sau (`CLOSED_PASS`) | 29 |
| ĐÓNG — gộp vào mục khác (`CLOSED`) | 9 |
| GIỮ — agent làm | 19 |
| GIỮ — chờ owner trả lời | 13 |
| GIỮ — theo dõi | 2 |
| **tổng** | **118** |

## Mục đóng

| FU | mã đọc | kết cục | căn cứ (rút gọn) |
|---|---|---|---|
| FU-222 | HT0822 | `CLOSED_PASS` | V11014 bỏ «BẮT BUỘC chọn từ DANH SÁCH» + V11016 gỡ dòng hợp nhất (gpt_analyzer.py:4443–4465). |
| FU-235 | HT0919 | `CLOSED_PASS` | V11014: official «bỏ mọi mệnh lệnh ép chọn», vẫn đưa luật làm bằng chứng (gpt_analyzer.py:4452). |
| FU-278 | SC1308 | `CLOSED_PASS` | Đo lại CHỈ ĐỌC trên DB máy chủ 02/12 ~12:45 (`docs/phien_20261202/ra_soat_qua_han/kiem_song_fu456_fu278.py` + `_out.txt`): 30 ngày 02/11→01/12 `no_lookahead_audit` có **0** dòng `LATE_FREEZE`; `predictions` 1.219 dòng · `final_bun… |
| FU-298 | QD2008 | `CLOSED_PASS` | V11014 mục 4 «Bỏ cộng điểm §5g theo số nguồn»; prompt §5g nay ghi «KHÔNG có điểm thưởng» (gpt_analyzer.py:365). |
| FU-307 | DO1208 | `CLOSED_PASS` | Định nghĩa gốc của V10978: «57/90 ô (63%) chốt với ít hơn 15 phiếu» (kho công khai `REPORT_V10978.md:95`) = `model_count` < 15 — phiếu SAU cổng WR/BT. FU-243 (V10988) đo lại đúng định nghĩa đó ra **57/91 ô** (MT 30/30 · MB 25/30 ·… |
| FU-314 | SC1208 | `CLOSED_PASS` | `_v10958_fu_reader._han_cua_khoi` quy cả hai dạng về `date` (`_parse_date` · `_ddmm_thanh_ngay`); cổng J5 thuộc lịch QD-021 đã bị thay. |
| FU-316 | KS1408 | `CLOSED_PASS` | V11106: dòng «D-1 cross-region tail pool» nay in «N distinct tails» (gpt_analyzer.py:6029), không còn danh sách đuôi. |
| FU-335 | TK1808 | `CLOSED_PASS` | CLAUDE.md «BẢNG QUY HOẠCH SÁU MẶT» (V11028) ghi vai trò từng mặt và «KHÔNG cần sáu mặt giống nhau». |
| FU-346 | TK0808-2 | `CLOSED_PASS` | Sổ quyết định: QD-044 `ACTIVE_DA_XAC_NHAN` — mã QD-044 đã được xác nhận. |
| FU-366 | KS1808-2 | `CLOSED_PASS` | V11217 kiểm sau cài: `_v10900.run_checks()` trên VPS «26 phép · lệch 1: C25» ⇒ C23/C24 chạy OK. |
| FU-368 | SC1308 | `CLOSED_PASS` | V11221 G4 gửi `_v10900_consistency_guard.py` theo manifest sha `40d4e7b1b0e20f66` (gửi byte + kiểm sha) ⇒ local = VPS. |
| FU-371 | HT1608 | `CLOSED_PASS` | V11044 `_v11044_cong_so_hieu.py` (FU-369 CLOSED): cổng cấp số hiệu «quét SÁU nơi». |
| FU-372 | KS1608-2 | `CLOSED_PASS` | V11044: cổng số hiệu quét cả `git log` (nguồn thứ 6, đúng ca hai commit V11037). |
| FU-374 | HT1608-2 | `CLOSED_PASS` | V11044: cổng quét «mã đọc trong tiêu đề» (`kb['MD']`) khi cấp mã mới. |
| FU-406 | HT2508 | `CLOSED_PASS` | V11088 dựng `_v11088_cong_cua_so_chon.py` (SELECTION-WINDOW) · V11107 dựng `_v11107_cong_prompt_mo_coi.py` (PRJ_PROMPT_DANGLING). |
| FU-411 | HT2508-2 | `CLOSED_PASS` | V11222 D-2 gỡ mục 11 RULE TAILS + khối, dump + quét 4 thứ «QUET_PROMPT_V11222=SACH»; rào §18 giữ (nay §17, gpt_analyzer.py:661). |
| FU-415 | SC2108 | `CLOSED_PASS` | V11120: `.claude/settings.json` «SỬA LỖI ĐƯỜNG DẪN TƯƠNG ĐỐI» — hook dùng đường dẫn tuyệt đối. |
| FU-419 | HT2108-3 | `CLOSED_PASS` | V11106 GĐ-1 đã deploy lối (a): dòng D-1 nay «77 distinct tails». |
| FU-420 | QD2208 | `CLOSED_PASS` | V11102: «Owner chọn hướng (a): QD-066 THAY QD-021/027/065»; khai QD-071. |
| FU-421 | SC2408 | `CLOSED_PASS` | V11106 ①: khoá phá hoà ở 3 chỗ + đường lùi `model_rates={}` «nay KÊU LÊN» (bảng `wr_fallback_rong_v11106`). |
| FU-423 | KS2508 | `CLOSED_PASS` | V11104: rút lại chẩn đoán cầu dao (nhãn «GHI ĐÚNG SỰ THẬT. Không có gì để vá») + `_v11104_dem_bundle_thieu_nguoi.py`. |
| FU-424 | KS2308 | `CLOSED_PASS` | V11104 «FU-424 ĐỔI NHÃN»: QD-056 «chuyển TRÔI → KHÔNG KẾT LUẬN ĐƯỢC» khi dữ liệu local cũ. |
| FU-425 | SC2608 | `CLOSED_PASS` | V11106 ②: sửa cả `_model_call_start` + cờ chéo `LECH_DONG_HO` (scheduler.py:4131). |
| FU-426 | SC2608-1 | `CLOSED_PASS` | V11106 ③: đường rỗng ghi `reasoning_json` + `raw_response[:2000]` (`_persist_official_diagnostic_empty_row`). |
| FU-428 | HT2608 | `CLOSED_PASS` | V11107 «FU-428 GỠ HAI MỆNH LỆNH MỒ CÔI» + V11144 «GỠ HAI MỆNH LỆNH MỒ CÔI KHỎI PROMPT» (CHANGELOG:6617 · :4638); cổng `PRJ_PROMPT_DANGLING` dựng ở V11107. |
| FU-435 | QD2708 | `CLOSED_PASS` | Lối 3 đã thành mã V11136 P0-B; QD-086 C10: «luôn ra số, thiếu model thì nhãn DEGRADED». |
| FU-442 | SC2608-4 | `CLOSED_PASS` | V11122 «VÁ BA LỖ CỦA CỔNG A55»; CLAUDE.md §0 nay bắt chạy cổng toàn dải trước. |
| FU-456 | DOLX-456 | `CLOSED_PASS` | Đọc CHỈ ĐỌC DB máy chủ 02/12 ~12:45 (`kiem_song_fu456_fu278.py`): `rule_mining_runs` dòng 2026-11-30 · nguồn `GHI_LUC_DAO` · `so_khoa` 105 · ghi 00:30:18; `rule_key_lan_dao` 2026-11-30 = 105 khoá ⇒ đúng điều kiện đóng ghi trong mụ… |
| FU-185 | DD0809 | `CANCELLED` | QD-089 G4 (V11221) tắt cron `_mb_advanced_lane_daily.sh` + `_v10679` + `_v10680`: «không còn dòng cron đang chạy». |
| FU-192 | XH0809 | `CANCELLED` | QD-087 A: «đội AI mỗi miền = claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b» — glm-5.1 rút; QD-084 k6 không thêm model. |
| FU-193 | XH0807 | `CANCELLED` | QD-085 G1: «không model/lane/luật/thử nghiệm mới nhằm nâng tỉ lệ trúng»; combo-super đã viết lại ở V11222 D-1. |
| FU-201 | TDLX-201 | `CANCELLED` | V11222 D-1 (FU-265): nhóm đủ 5 lượt xếp trước, nhóm chưa đủ «chỉ để bù chỗ trống»; QD-085: không model nào hơn ngẫu nhiên. |
| FU-205 | TDLX-205 | `CANCELLED` | QD-085 G1: «không … thử nghiệm mới nhằm nâng tỉ lệ trúng» — phép đo 14 ngày thước lọc combo hết mục đích. |
| FU-210 | DO0806-1 | `CANCELLED` | QD-085 · V11212 «KHONG_CO_QUY_LUAT_KHAI_THAC»; V11206 «chưa có lợi thế đo được» ⇒ không có «lợi thế MT» để đào gốc. |
| FU-216 | XH0809-1 | `CANCELLED` | QD-085 G1 + QD-089 G4 (lane · máy bóng dừng): «không … thử nghiệm mới nhằm nâng tỉ lệ trúng». |
| FU-221 | TKLX-221 | `CANCELLED` | CLAUDE.md §57.1 (V10962): Notion «không được dùng để tra trạng thái hiện tại» — không còn việc cho agent. |
| FU-223 | HT0807 | `CANCELLED` | QD-084 k4: «không thêm model/lane/thử nghiệm»; A/B prompt nay cần mã QD mới (cổng K4, QD-085 G1). |
| FU-226 | HT0810-2 | `CANCELLED` | QD-085 G1 (A/B = thử nghiệm, cần mã QD); QD-087 A: claude-sonnet-4-6 · deepseek-reasoner không còn trong đội. |
| FU-228 | DO1908-2 | `CANCELLED` | QD-085 G1; V11218: «chưa đo được học lại làm trúng hơn (đóng băng vs học lại z +0,52)». |
| FU-229 | SC2008-2 | `CANCELLED` | QD-089 G4 (V11221) tắt cron `_v10725_champion_selector` — đúng nhánh «tắt cron + ghi DEAD» của chính mục. |
| FU-230 | DO2008-2 | `CANCELLED` | QD-084 k4 đóng băng + QD-087 B owner chốt lại cổng phiếu; V11219: «top-3 còn top-3 tuần sau 13% = bốc thăm». |
| FU-231 | HT0810-1 | `CANCELLED` | V11014 đã bỏ ép chọn trên official («bỏ mọi mệnh lệnh ép chọn», gpt_analyzer.py:4452) ⇒ shadow QD-016 hết đối tượng; QD-085 G1. |
| FU-232 | SC2008-3 | `CANCELLED` | QD-084 k4 đóng băng; V11222 D-1 ghi rõ «Không đổi: cách chọn top-3 … và cách chấm/gộp». |
| FU-234 | DO0905 | `CANCELLED` | QD-085 G1: «không … luật/thử nghiệm mới nhằm nâng tỉ lệ trúng»; V11217: `_v10829` luật «KHÔNG ĐẠT». |
| FU-243 | SC1008-3 | `CANCELLED` | QD-087 B: owner rà lại cổng phiếu — «tắt … ở MB», MN 15% · MT 14% giữ; V11210/V11220 mẫu số theo roster = 10/miền. |
| FU-253 | SC1008-2 | `CANCELLED` | QD-089 G4 (V11221) tắt cron `_v10872_deherd_selector` (4 dòng) — lane de-herd không còn chạy. |
| FU-275 | DO1208 | `CANCELLED` | QD-089 G4: cron `_du_doan_test_engine` tắt, /du-doan-test thành «Trang lưu trữ» (V11221) — bảng thôi làm mới có chủ ý. |
| FU-277 | KS1908 | `CANCELLED` | QD-085 G2 «dừng bộ máy thử nghiệm … giữ bảng làm bằng chứng»; V11217 phán quyết cuối đã lọc trễ · chạy lại · cửa sổ chọn; lỗ thước G6 còn ở FU-478. |
| FU-282 | SC0708 | `CANCELLED` | QD-086 C7: «việc dời lịch sinh số MN sang 15:00 (QD-036) ghi là KHÔNG thi hành». |
| FU-286 | DO2708 | `CANCELLED` | QD-085 G1 (đo tiến xếp hạng luật = việc nâng trúng); V11217: `_v10829` luật «KHÔNG ĐẠT». |
| FU-290 | QD0808 | `CANCELLED` | QD-089 (2): «Câu C = GIỮ đội AI»; QD-084 k6 «không thêm model» ⇒ không thử model thinking ở shadow. |
| FU-295 | QD2108 | `CANCELLED` | QD-085 G1: «không … luật … mới nhằm nâng tỉ lệ trúng» ⇒ không bật/gộp vào prompt; giữ `ARCHIVE_ONLY` như hiện trạng. |
| FU-303 | KS0808 | `CANCELLED` | QD-085 G2 (máy đo dừng); phép đo còn lại là G6 chạy thẳng DB VPS `mode=ro` (`_v11212_tong_ket.py:413`), không qua bản local. |
| FU-309 | DD1908 | `CANCELLED` | QD-085 G2 «giữ bảng làm bằng chứng»; V11221 gắn 32 nhãn «⏸ đã dừng · dữ liệu tới <ngày>» suy từ dữ liệu thật. |
| FU-310 | SC1108 | `CANCELLED` | QD-089 (QD-027 `thay_boi_mot_phan`): `_v10990` [4] «chỉ trượt khi job CÒN lịch chạy mà bảng rỗng». |
| FU-313 | KS2108 | `CANCELLED` | QD-085 G1 + cổng K4 `_v11208` (khai nền · MDE · n cần · ngưỡng trước ngày đầu) + cổng cửa sổ chọn `_v11088`. |
| FU-315 | QD0808 | `CANCELLED` | V11102 · QD-071: QD-021 `SUPERSEDED_BY_QD066`, «các mục quá hạn là giữ có chủ đích»; ba ngày 08–15/08 đã qua. |
| FU-319 | QD1408 | `CANCELLED` | QD-086 C1: «/choi dùng số chính thức … cố định (MN bạch thủ · MT/MB song thủ)»; QD-085 G1. |
| FU-320 | SC1408 | `CANCELLED` | QD-085 G1: A/B 28 vs 22 đặc trưng 14 ngày là thử nghiệm nâng trúng — cần mã QD mới (cổng K4). |
| FU-326 | KS1408 | `CANCELLED` | QD-085 G2 (máy đo trước/sau dừng); V11217 phán quyết cuối lọc theo giờ tạo bản ghi (PRJ-SELECTION-WINDOW-001). |
| FU-350 | SC1308-2 | `CANCELLED` | QD-087 A: deepseek-reasoner không còn trong đội; lượt rỗng của đội hiện tại đang theo dõi ở FU-504. |
| FU-352 | TK0808-4 | `CANCELLED` | QD-084 k6 «không thêm model» + QD-085 G1 — không còn phép so nhóm model; bài học giữ nguyên trong sổ. |
| FU-365 | DD2208 | `CANCELLED` | QD-089 (3b) · V11222 D-2 gỡ Knowledge Base (nơi 229 dòng sai đi vào prompt); owner đã chọn phương án A (V11037), C24 vẫn canh. |
| FU-405 | DO2308 | `CANCELLED` | QD-086 C7: dời lịch MN «ghi là KHÔNG thi hành»; QD-085 G1 — không đo «chốt muộn có trúng hơn». |
| FU-407 | DO2508 | `CANCELLED` | QD-085 G1; CLAUDE.md PRJ-EXPERIMENT-GATE k5: «không phương pháp chọn số nào đổi được kỳ vọng −2% của lô». |
| FU-410 | KS2108-2 | `CANCELLED` | Bốn mục đã có chỗ: D3 → V11222 D-2 · FU-290A → QD-087 · #12 latency_score → G4 · D2 `MINED_RULES_MODE` → Câu 14b (FU-481). |
| FU-417 | DO2108-2 | `CANCELLED` | QD-085 G3a «ngưng nạp thêm tiền API»; QD-087 chọn đội «theo ĐỘ BỀN, không theo thành tích» — không còn bàn cắt theo tiền. |
| FU-422 | DO2908 | `CANCELLED` | G4 (V11221): `_materialize_closeout_measurements` thoát sớm — «17 khối đo nhúng đã dừng (QD-085)» (scheduler.py:415). |
| FU-431 | DO2408 | `CANCELLED` | QD-084 k6: «không thêm model» ⇒ luật «đo trùng trước khi thêm ML thứ 5» không còn dịp áp. |
| FU-433 | DO2708 | `CANCELLED` | QD-084 k6 + QD-085 G1: không còn quyết định THĂNG model nên thước cặp không còn dùng. |
| FU-446 | DO0809 | `CANCELLED` | QD-084 k4 đóng băng; V11172: «Mệnh đề “12 model rơi về 0,70” KHÔNG quan sát được ở runtime»; chỉnh hệ số = tinh chỉnh chọn số (QD-085 G1). |
| FU-447 | BC0809 | `CANCELLED` | QD-086 C8 (V11226): cổng ① miễn trừ ĐÚNG 39 nợ di sản đóng băng QD-075 k7. Thân mục nêu 18 mã phiên bản: 16 nằm trong danh sách `NO_DI_SAN_QD075`; hai mã còn lại V11145 · V11167 nay ĐẠT cổng ② (chạy 02/12). |
| FU-448 | DO0809-2 | `CANCELLED` | V11222 D-2 gỡ mục 11 «RULE TAILS» (khối có mặt 0/180 lượt official) ⇒ thứ tự MRE trong ngày hết ảnh hưởng. |
| FU-450 | QD0409 | `CANCELLED` | G4 (V11221) dừng writer bảng xét thăng hạng (scheduler.py:415); QD-084 k6 «không thêm model». |
| FU-213 | HT0815 | `CLOSED` | → **FU-493**. Phép so AUC cũ/mới trên HAI cửa sổ khác nhau là lỗi của chính cổng học lại (cổng tự gỡ trước 15/07 so đúng kiểu này); học lại vẫn chạy mỗi Chủ nhật 02:00 ⇒ không hết đối tượng. Việc còn lại — giữ bộ kiểm cố định mỗi … |
| FU-217 | SCLX-217 | `CLOSED` | → **FU-492**. Tiêu đề đã ghi «SỬA ở Câu D-1 (V11222, gộp FU-492)»; kiểm sống 03/12 theo FU-506. |
| FU-265 | DOLX-265 | `CLOSED` | → **FU-492**. Tiêu đề đã ghi «SỬA ở Câu D-1 (V11222, gộp FU-492)»; kiểm sống 03/12 theo FU-506. |
| FU-288 | KS1408 | `CLOSED` | → **FU-493** cho phần DT-03 (học lại chỉ nạp mô-đun, chưa chạy đường tính thật vào sandbox). DT-04 (tối ưu trọng số) hết đối tượng: QD-086 C6 dừng job · DT-05 (đối chứng luật): QD-085 G1 + `_v10829` phán quyết cuối `KHONG_DAT` (V1… |
| FU-306 | TK1708 | `CLOSED` | → **FU-300**. Sơ đồ 14 tệp chạm luật là đầu vào của phương án FU-300 (gắn Câu 14b «dây chuyền luật»). |
| FU-432 | DD3008 | `CLOSED` | → **FU-285**. Hạn cứng 02:00 30/08 đã qua; FU-285 đã ghi «thư mục đóng băng thiếu lstm/meta». |

## Mục giữ — hạn mới

| FU | mã đọc mới (cũ) | loại | hạn mới | việc / câu hỏi |
|---|---|---|---|---|
| FU-304 | TK0312 (TK1108) | GIU_AGENT | 2026-12-03 | Chèn ghi chú rút lại «DO_TIEN 15 → 45» tại REPORT_V11003_V11005 (~dòng 110) + trang V6, ghi sổ RL — cùng lượt FU-482. Đổi số: không. |
| FU-377 | TK0312-1 (TK1608) | GIU_AGENT | 2026-12-03 | Chèn đính chính tại chỗ gốc khung 03/07 + ghi sổ RL (PRJ-RETRACTION-001), cùng lượt FU-482. Đổi số: không. |
| FU-436 | SC0312-1 (SC2708) | GIU_AGENT | 2026-12-03 | Chèn rút lại tại REPORT_V11109 (~dòng 241 «p90 = 339s > 300s») + ghi sổ RL — cùng lượt FU-482. Đổi số: không. |
| FU-437 | UI0312-2 (UI2708) | GIU_AGENT | 2026-12-03 | Chỉ còn chèn rút lại «Không ai ký điều đó» tại REPORT_V11110 (~dòng 88); vế «luôn xuất số» đã bị QD-086 C10 thay. Đổi số: không. |
| FU-445 | KS0312-2 (KS3108) | CAN_OWNER | 2026-12-03 | Anh mở /du-doan → MT ngày 28/08 có thấy bạch thủ 11 kèm nhãn DEGRADED không? (agent không tự đăng nhập phiên admin) |
| FU-308 | TK0512 (TK1208) | GIU_AGENT | 2026-12-05 | Đánh dấu V10770 SUPERSEDED trong SSOT; bảng cơ chế 3 miền dựa PLAYBOOK §1 «Nhịp ngày HIỆN HÀNH» (V11230). Đổi số: không. |
| FU-454 | KS0712-1 (KS2411) | GIU_THEO_DOI | 2026-12-07 | Đọc kết quả `_v10800` lượt 30/11 (chưa thấy ai ghi) và lượt thứ Hai 07/12 08:10 — lượt đầu sau G4; phải chỉ đỏ ở chỗ hỏng thật. Tới 07/12. |
| FU-188 | BC0912 (BC0808) | CAN_OWNER | 2026-12-09 | Áp «không bù» như FU-444 (QD-086 C10) cho 4 báo cáo 31/07 (V10896 · V10901 · V10905 · V10906) không? (kho công khai đã sạch) |
| FU-224 | UI0912-1 (UI0806) | CAN_OWNER | 2026-12-09 | API lọc 2 số cuối (giao diện không dùng): bỏ hay giữ? — 4/5 hạng mục kia đã có kết cục (viewer V11046 · lưu trữ G4 · user-view V11224b). |
| FU-250 | KS0912-1 (KS0806) | GIU_AGENT | 2026-12-09 | Thêm docstring «mã thoát không là cổng» cho `_v10861` + `_v10921_rule_a55`; bỏ `_v10958_fu_reader` (thư viện) khỏi danh sách. Đổi số: không. |
| FU-255 | DD0912-2 (DD0807) | CAN_OWNER | 2026-12-09 | Duyệt mục 4 demo `_v11210_demo_nhan_preview.html` (khối «Cảnh báo hệ thống» `system_alerts` trên /monitoring) để đưa lên trang sống không? (mục 1–3 đã thay bằng 4 ảnh G4) |
| FU-261 | QD0912 (QD1308-2) | CAN_OWNER | 2026-12-09 | Làm «xong = bất động» (t10_chot bỏ lượt khi miền đã đủ output — đụng writer `final_bundles`) trong cửa sổ bảo trì, hay đóng và giữ hai mốc giờ như nay? |
| FU-266 | DD0912 (DD1208) | GIU_AGENT | 2026-12-09 | `_v10921_report_gate.py` chưa có phép bắt `git fetch` hỏng (0 chỗ «fetch») — thêm + thử chặn RM-15. Đổi số: không. |
| FU-289 | DD0912-1 (DD1408) | GIU_AGENT | 2026-12-09 | 35 mục treo chưa có hạn (đếm 02/12): gán hạn hoặc trình đóng từng mục; dựng cổng chặn mục mới không hạn. Đổi số: không. |
| FU-299 | SC0912-1 (SC2008) | CAN_OWNER | 2026-12-09 | MB thiếu MN(D) ở tầng ML (`_ADJACENT_REGIONS['MB'] = ['MT']`, lệch spec owner) — sửa + học lại (đổi số official) trong cửa sổ bảo trì, hay ghi «không làm» theo QD-085? |
| FU-301 | SC0912-2 (SC1708) | CAN_OWNER | 2026-12-09 | Chuẩn hoá múi giờ toàn hệ (536 chỗ `now`/`localtime`) — làm dần trong cửa sổ bảo trì tháng, hay đóng và chỉ giữ bảng 5 quy ước §55 (V11224)? |
| FU-302 | TK0912 (TK1908) | GIU_AGENT | 2026-12-09 | Gắn nhãn «mô phỏng — không phải tiền thật» cho `pnl_daily_summary` và /pnl-tracker (cột cờ hoặc RETIRED). Đổi số: không. |
| FU-337 | SC0912-3 (SC2108) | CAN_OWNER | 2026-12-09 | Prompt AI vẫn bơm «TOP 5 GỢI Ý … Gan» + «GAN CAO» + «HOT» (gpt_analyzer.py:2426, trái V11001) — gỡ nốt (đổi số official một số ngày) không? (A4 đã vá V11033) |
| FU-375 | BC0912-1 (BC1608) | CAN_OWNER | 2026-12-09 | Áp «không bù» như FU-444 (QD-086 C10) cho 8 commit 25/07 (V10846 · V10847 · V10850–V10854, trước A55) không? |
| FU-409 | DD0912-3 (DD2208) | CAN_OWNER | 2026-12-09 | 48 bản vá cũ (mục lục `artifacts/v11087_ban_va/`) — đóng hẳn không áp (Câu D đã sửa đường dự đoán, lane đã dừng) hay rà từng bản? |
| FU-441 | KS0912-2 (KS2608) | GIU_AGENT | 2026-12-09 | V11226 đã cắm SessionStart + `_v11015` vào hook commit (QD-086 C8); còn cổng chặn deploy (`governance_guard` / `_v11143`, luật §56 đã ký) cho Claude Code. Đổi số: không. |
| FU-443 | SC0912-4 (SC2608-5) | CAN_OWNER | 2026-12-09 | Thêm khoá tiến trình cho `_doc_prepend.prepend()` để hai tiến trình ghi cùng lúc không nuốt nhau — anh duyệt không? |
| FU-257 | SC1312 (SC0806) | GIU_AGENT | 2026-12-13 | `/api/health` còn khai cứng Cohere = 1 và «15 output-eligible + 10 SHADOW_AUTO» (main.py:4431, :20088) — suy từ dữ liệu thật. Đổi số: không · cửa sổ bảo trì tháng. |
| FU-324 | KS1312 (KS1408) | GIU_AGENT | 2026-12-13 | Dọn lối ghi không đóng tay bằng MỘT mô-đun ghi an toàn dùng chung + phép chạy thật sau sửa. Hiện chỉ có cổng chặn lối MỚI lúc commit (`_v11019`) + cổng chống cắt cụt `_v11015 --staged` (V11226) — lối CŨ còn nguyên ⇒ chưa xong. Đụn… |
| FU-327 | KS1312-1 (KS1808) | GIU_AGENT | 2026-12-13 | Nối `_v11033_cong_nguon_rong` vào 2 script G6 (`_v11212_tong_ket` · `_v11212_kiem_nguon_xo`) + thử chặn RM-15. Đổi số: không. |
| FU-429 | SC1312-2 (SC2608-2) | GIU_AGENT | 2026-12-13 | Ghi thêm `override_layer` · `pre_override_top1`, tính lại 3 trường mô tả sau ghi đè + cổng; đụng writer `final_bundles` ⇒ chạy khô, cửa sổ bảo trì. Đổi số: không. |
| FU-434 | SC1312-3 (SC2608-3) | GIU_AGENT | 2026-12-13 | Nhánh hết giờ AI official (scheduler.py:4558–4570) chưa ghi dòng chẩn đoán — gọi `_persist_official_diagnostic_empty_row('TIMEOUT')` + thử chặn. Đổi số: không. |
| FU-294 | KS1612 (KS1108) | GIU_AGENT | 2026-12-16 | Dựng phép quét «một mã – một trạng thái» cho trang/báo cáo trình owner (công cụ local, ưu tiên thấp). Đổi số: không. |
| FU-296 | KS1612-1 (KS1408-1) | GIU_AGENT | 2026-12-16 | Mở rộng `_v11107` đối chiếu luật cứng H*/S* với lớp có trong `PROMPT_VERSIONS` (ưu tiên thấp). Đổi số: không. |

*Cửa sổ bảo trì tháng 12 = 2026-12-13 là ĐỀ XUẤT — QD-086 C12 chưa có ngày; owner chốt.*


*8 mục về hạ tầng / xác thực / an toàn máy chủ chỉ ghi ở kho riêng.*
*Thêm 2 dòng (FU-437b · FU-462) chỉ ở kho riêng — bộ lọc kho công khai bỏ. Bảng công khai có 109/118 dòng.*
