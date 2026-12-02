# Kết quả rà 34 mục FOLLOW-UP treo KHÔNG HẠN — V11242 · 02/12/2026 (FU-289)

| kết cục | số mục |
|---|---:|
| ĐÓNG — đã làm | 2 |
| ĐÓNG — đã bị thay | 8 |
| ĐÓNG — gộp | 2 |
| GIỮ — agent làm, có hạn | 16 |
| GIỮ — chờ owner, hạn 09/12 | 6 |
| **tổng** | **34** |

| FU | kết cục | hạn | căn cứ / việc / câu hỏi |
|---|---|---|---|
| FU-160 | CANCELLED | — | Writer sáu bảng v93 / v94 (khối 19:00–19:25 V77–V96) dừng ở G4 (QD-089; PLAYBOOK §1); QD-085 G2 giữ bảng làm bằng chứng; đề xuất trong bảng là phương pháp nâng trúng — QD-085 G1. |
| FU-162 | CANCELLED | — | Như FU-160 — `v93_verdict_weight_recalibration_shadow` ngừng ghi ở G4; QD-085 G1 / G2. |
| FU-164 | CANCELLED | — | Như FU-160 — `v94_cross_region_spillover_aware_shadow` (ghi 19:18) ngừng ở G4; đo 122 ngày «chưa có lợi thế» (MT +2,33pp z +0,54 · MB −4,02pp z −1,04); QD-085 G1. |
| FU-300 | hỏi owner | 2026-12-09 | Kiến trúc mined_rules 3 bước — gắn Câu 14b «gỡ dây chuyền luật» (QD-086 C14) owner chưa trả lời: làm hay đóng? (Câu hỏi phạm vi, không phải tuyên bố hiệu quả; số đo luật khai mỏ đủ hai vế trong cửa sổ / ngoài cửa sổ chọn đã có ở RM-18 · V11073.) |
| FU-380 | CLOSED | — | → **FU-413**. Vá 21/08 đã lên máy chủ theo các lượt cài nguyên tệp `main.py` sau đó; nhưng danh sách dự phòng `_CANONICAL_OUTPUT_MODELS` (`main.py:9779`) lại lệch đội hiện hành (còn gpt-5.4 · glm-5.1 · deepseek-reasoner … — đội QD-087 là 3 AI) — cùng họ «bản sao roster trôi» của FU-413 (cửa sổ bảo trì). |
| FU-383 | hỏi owner | 2026-12-09 | Mâu thuẫn «P2 ↔ QD-053» (PHASE-FIRST đã bỏ 25/06): còn cần không sau QD-085 / QD-087 — đóng được không? |
| FU-387 | giữ | 2026-12-13 | (hạ tầng máy chủ — chi tiết ở kho riêng) |
| FU-390 | hỏi owner | 2026-12-09 | Mục này là luật đứng «CẤM đóng hàng loạt, rà theo nhãn» (cổng C26) — chuyển sang `STANDING_RULE` (không hạn, như 5 mục QD-054) không? |
| FU-393 | giữ | 2026-12-09 | Đối chiếu sha 25 tệp «drift» trên máy chủ với git sau các lượt cài tháng 11–12 — chỉ đọc. |
| FU-395 | CANCELLED | — | Gói 21/08 (C1–C6) hết khung (QD-041 hết 21/08); việc còn giá trị đã đi riêng: combo-super viết lại (Câu D-1, V11222) · gan gỡ khỏi prompt (V11001 · V11033 · FU-337) · chữ ký SP-4.x (sổ quyết định). |
| FU-396 | CANCELLED | — | QD-085 G2 dừng bộ máy đo tiến (giữ bảng làm bằng chứng); B1 anti-trap · B4 chốt gấp là phép đo nâng trúng — QD-085 G1. |
| FU-397b | giữ | 2026-12-09 | Đối chiếu `rule_engine.py` trên máy chủ với git (vá chặn nhìn trước 21/08 đã lên chưa) + còn ai gọi `get_active_rules()` sau Câu D — chỉ đọc. |
| FU-399 | hỏi owner | 2026-12-09 | Việc giao diện anh nêu 09/08 trên /filter (tab tổng quan) + khối «Số Gan — MN» — còn muốn làm không, sau khi gan đã gỡ khỏi prompt? |
| FU-401 | giữ | 2026-12-09 | Soát C25 (`_v10900`) sau Câu D-2 (PB-20.2): còn canh nhầm lane không — chỉ đọc. |
| FU-402 | giữ | 2026-12-09 | Đo lại sau G4: số dòng cron trong khung 16:30–16:58 (PLAYBOOK §1) + giờ chốt t10 MT 7 ngày — chỉ xử nếu còn chốt sát hạn. |
| FU-403 | CANCELLED | — | cron lane A/B (MT 16:52 · MB 17:45) dừng ở G4 (QD-089; PLAYBOOK §1 «Không còn chạy») ⇒ không còn chồng khung official. |
| FU-412 | CANCELLED | — | `_materialize_du_doan_test_model_budget.py` thuộc /du-doan-test — trang lưu trữ, `du_doan_test_*` dừng ở G4 (QD-089; PLAYBOOK §1 «Không còn chạy»). |
| FU-413 | giữ | 2026-12-13 | Hai bản sao roster (`gpt_analyzer.py` `PACK_RUNTIME_MODELS` · `_v10759_money_board.py` fallback) + gộp FU-380 (`main.py:9779` `_CANONICAL_OUTPUT_MODELS` còn đội 15 cũ) — đưa về đọc registry, cửa sổ bảo trì. |
| FU-414 | giữ | 2026-12-13 | Bảng `model_latency_cost_audit_daily` chết mà còn 2 điểm đọc sống trong `main.py` — gỡ điểm đọc hoặc gắn nhãn «đã dừng» — cửa sổ bảo trì. |
| FU-416 | CLOSED_PASS | — | Vá đã nằm trong mã: `gpt_analyzer.py:5940` `ranked = sorted(candidate_tails.items(), key=lambda x: (-x[1], x[0]))[:10]` (phá hoà theo đuôi — tiêu đề khối ghi «VÁ XONG 21/08 tối … RUNTIME_PROVEN»); chỉ nhãn status chưa cập nhật. |
| FU-418 | CANCELLED | — | QD-087 A (đội AI mỗi miền 3 model) + QD-089 G4 (lane · máy bóng dừng) ⇒ lane shadow không còn model / lượt nào chạy — câu «cửa ra» hết đối tượng. |
| FU-457 | CLOSED | — | → **FU-441**. V11226 đã thêm SessionStart + `_v11015 --staged` vào hook commit Claude Code; còn thiếu cổng chặn deploy và ba cổng commit `_v11044_cong_o_status` · `_v11048_kiem_legacy_treo` · `_v11050_kiem_bien_anchor` (có ở hook Cursor, grep 02/12) — đúng việc FU-441. |
| FU-458 | CLOSED_PASS | — | V11228 (02/12) dựng lại dòng «Nhịp hệ thống» /monitoring theo lịch thật; `monitoring.html` không còn «V10798» / «lane sớm MT 16:53» (grep 02/12 ~14:10). |
| FU-461 | hỏi owner | 2026-12-09 | Sự kiện kích hoạt đã xảy ra (đổi prompt Câu D-2, 02/12): gỡ khối «10B. OWNER ANTI-TRAP DOCTRINE» không? (QD-085 G1 đã đóng phép đo đối chứng đi kèm) |
| FU-478 | giữ | 2026-12-16 | `_v11212.bundle()` thêm phép kiểm `bundle_version` + log `t10_chot` — xong trước lượt G6 01/01 (công cụ đo, không đổi số đã công bố). |
| FU-485 | giữ | 2026-12-03 | Kiểm sống Câu D-3 (smart-ensemble) ngày 03/12 theo FU-506 (d). |
| FU-486 | giữ | 2026-12-03 | Kiểm sống Câu D-3 (LSTM) ngày 03/12 theo FU-506 (c). |
| FU-488 | giữ | 2026-12-13 | Cấu hình chết `mt_rerun_post_mn_boost` (chỉ nhãn metadata, 0 chỗ đọc) — sửa ở lần sửa writer `final_bundles` kế tiếp, kèm chạy khô sinh lại bundle — cửa sổ bảo trì. |
| FU-489 | giữ | 2026-12-03 | Kiểm sống Câu D-3 ngày 03/12 theo FU-506 (a)(d). |
| FU-490 | giữ | 2026-12-03 | Kiểm sống Câu D-2: dòng AI tạo sau restart 02/12 mang `PB-20.2` (`prediction_trace.jsonl`) — đọc 03/12. |
| FU-491 | giữ | 2026-12-03 | Kiểm sống Câu D-1 ngày 03/12 theo FU-506. |
| FU-492 | giữ | 2026-12-03 | Kiểm sống Câu D-1 ngày 03/12 theo FU-506 (b). |
| FU-494 | giữ | 2026-12-13 | (3) phần mã — override-watch đếm theo nháy — cài tối 02/12 (khung 19:30–19:55); (4) cầu luật combo khi phát lại · (6) MB học / dự đoán lệch đặc trưng — cửa sổ bảo trì. |
| FU-497 | hỏi owner | 2026-12-09 | Trang /review (/filter): «Tỷ lệ trúng 76,6%» · nhãn «Mạnh» không đặt cạnh nền · «rolling 90 ngày» sai — sửa chữ (không đổi số) hay gỡ trang (cùng Câu 14b)? |
