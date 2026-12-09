# V11332 — Tối 09/12: bộ tự kiểm 18:05 chạy thật — C27 ĐẠT (27 phép) ⇒ đóng FU-535, tách phần đã chạy thật với 4 nhánh hiếm chưa gặp lượt thật · cộng liên miền ở LSTM chỉ có ở MB (MT · MN 0/130 ngày) (09/12/2026)

> Phiên: 09/12/2026 18:07 → 18:16 · (hẹn giờ nền 18:07; không có lời owner mới sau 12:00) · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): C27 + đường thường Q11 nhóm A = **RUNTIME_PROVEN** (đọc DB + nhật ký máy chủ, chỉ đọc); 4 nhánh hiếm = **DEPLOYED** (thử trên bản chép / phép tĩnh lúc cài) — KHÔNG phải nghiệm thu chạy thật; cộng liên miền MT · MN = **REPORT_PROVEN** (ảnh chụp DB 12:27, chỉ đọc). Không cài, không ghi máy chủ.

## 1. Tóm tắt

- **Bộ tự kiểm 18:05 ngày 09/12 — lượt chạy thật đầu tiên có phép C27:** 27 dòng · 27 check_id · `C27_ban_chep_han_chot` OK lúc 18:05:04; mã đang phục vụ 4/4 sha bản cài tối 08/12 (V11328); PID 3141846 không đổi; nhật ký từ 00:00: Traceback 0.
- **FU-535 ĐÓNG — tách đúng tầng, không gộp «đã cài» với «đã chạy thật» (QD-100 điểm 1):**
  - **đã chạy thật:** mục 1 (MB cắt trần 08/12) · 5b + 5c (6 bundle 08–09/12) · 8 (nhật ký lane official, 2 ngày, 0 chữ shadow) · 9 (05:00 09/12, 3/3 miền);
  - mục 6: dữ liệu mô tả trên DB máy chủ — đã đọc lại sau cài 08/12; không lượt chạy nào đọc cột này;
  - **4 nhánh hiếm CHƯA gặp lượt thật nào (08/12 + 09/12):** mục 7 (sửa JSON bị cắt) · mục 14 (combo SKIP do ngưỡng) · 5a (ngày ghi đè MN — FU-429) · mục 15 (VERIFY_DEFERRED). Đã thử trên bản chép (7 · 14 · 5a) hoặc phép tĩnh (15) lúc cài — tầng DEPLOYED.
- **FU-531:** phần C2b (phép C27) đã chạy thật; C2a · C3a chỉ là chú thích (không có hành vi chạy). A/D vẫn chờ anh từng mục; C1 còn làm được theo nguyên tắc.
- **FU-541 phần 2 — câu «MT có cùng cơ chế không»:** phép cộng 0,05 ở LSTM **chỉ có ở MB.** LSTM MT và LSTM MN 01/08 → 08/12: 130/130 dòng mỗi miền là lượt 05:00 (`auto_daily`), không có danh sách đuôi được cộng ⇒ 0 ngày. Mã giải thích được: nhánh chạy lại MT sau khi MN xổ tắt từ V10766 (`scheduler.py:6137`); nhánh chạy lại MN (trigger MB) không nằm trên đường tự động — chỉ gọi khi bấm dự đoán tay (`main.py:7432-7447`) hoặc bộ thử (`scheduler.py:6144-6147`), 130 ngày qua không lượt nào. **Prompt AI MT có khối đuôi MN cùng ngày không: CHƯA ĐO** — mã có đoạn cho phép (`gpt_analyzer.py:4489-4490`), phải dump từ hàm đang phục vụ mới kết luận (RM-14).

## 2. Owner yêu cầu gì (nguyên văn)

Phiên này không có lời owner mới (hẹn giờ 18:07 đã báo trong tin trả lời trưa 09/12). Việc làm theo các lời trước:

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 09/12 ~12:00 | *"Xem dùm anh"* (kèm bài TanPhatAI thứ ba; trong bài — chữ TanPhatAI, không phải lời owner — có ý «đã cài» khác «đã nghiệm thu chạy thật») | YÊU_CẦU |
| 08/12 ~19:16 | *"Tới tời điểm hieenh tại có phát hiện , chốt được gì không em? xử lý cho xong đi em, mấy ngày nay MT và MN thì còn được được MB vẫn tệ quá tệ"* | YÊU_CẦU |
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* (⇒ QD-100 — điểm 1: báo riêng «đã cài» / «đã chạy thật») | YÊU_CẦU |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU |

## 3. Đào bới / phát hiện

PRJ-SELECTION-WINDOW: mọi phép trong mục này đếm CƠ CHẾ (nhánh có chạy / không, có danh sách cộng / không) — không chấm trúng/trượt; lượt Q11: 08/12 + 09/12; phép LSTM: 01/08 → 08/12.

**(1) Bộ tự kiểm 18:05 ngày 09/12** (`dot_toi_0812/kiem_tu_nhien_toi.py 2026-12-09 --chi-c27`, đo 18:07:14, chỉ đọc):

| mục | kết quả |
|---|---|
| mã đang phục vụ | `scheduler.py` d22966be1484e0ba · `gpt_analyzer.py` 86abf4e39358e95b · `_v10979_early_block.py` 5ec0f3834c79fa3e · `_v10900_consistency_guard.py` e4b3949c666fc349 (= bản cài 08/12) · PID 3141846 |
| bộ tự kiểm 09/12 | 27 dòng · 27 check_id · C27 OK 18:05:04 |
| nhật ký từ 00:00 | Traceback 0 · VERIFY_DEFERRED 0 |

**(2) Q11 nhóm A — từng mục theo lượt thật 08/12 + 09/12** (`q10_q11/q11_dot1/kiem_tu_nhien_q11_dot1.py` + `kiem_tu_nhien_q11_dot1b.py`, chỉ đọc; tệp 08/12 đã commit, tệp 09/12 mới — không đè tệp cũ):

| mục | nội dung | lượt thật 08/12 | lượt thật 09/12 | tầng |
|---|---|---|---|---|
| 1 | lưu strength gốc MB trước trần 6,0 | MB cắt trần 1 lần (gpt-oss-120b 7,0 → 6,0); trường «trước trần» có ở analysis_text + vết | cắt trần 0 lần | RUNTIME_PROVEN (08/12) |
| 5a | vết bundle ngày ghi đè MN (FU-429) | «V10640-OVERRIDE]» 0 | 0 | DEPLOYED — phát lại bundle 14 ca lúc cài (V11312) |
| 5b · 5c | nguồn giải theo đội · số phiếu theo hệ số làn | bundle MN 1394 · MT 1396 · MB 1398: đủ 10 làn có hệ số (= số model) | bundle MN 1400 · MT 1402 · MB 1404: đủ 10 làn | RUNTIME_PROVEN |
| 6 | mô tả `prediction_policies` (5 dòng) | cài 07:08, đọc lại trên DB máy chủ; gate xiên 3 giữ 0,40 | — | DEPLOYED (dữ liệu mô tả; không lượt nào đọc cột này) |
| 7 | nhánh sửa JSON bị cắt ghi vết | «Repaired truncated JSON» 0 · «Lenient-repaired JSON» 0 | 0 · 0 | DEPLOYED — thử 1 câu trả lời bị cắt trên bản chép lúc cài (V11311) |
| 8 | chữ nhật ký lane official | lane=official 9 · shadow 0 · [OFFICIAL] 9 · AI_wt 3 (đếm dồn tới lượt MB) | lane=official 9 · shadow 0 · [OFFICIAL] 9 · AI_wt 3 | RUNTIME_PROVEN |
| 9 | vết smart-ensemble ghi cặp ML thật | (cài tối 08/12) | 05:00: 3/3 miền `cap_ml` đúng (V11330) | RUNTIME_PROVEN |
| 14 | vết combo «SKIP cố định do ngưỡng» | 3/3 lượt SKIP do thiếu đồng thuận; «ngưỡng > nguồn» không | 3/3 như vậy | DEPLOYED — phát lại combo lúc cài (V11311; làm có điều kiện, RL-109) |
| 15 | chữ nhật ký VERIFY_DEFERRED / DOWNSTREAM_BLOCKED | 0 | 0 | DEPLOYED — phép tĩnh cây cú pháp giống hệt ngoài chữ nhật ký (V11328) |

Cả 4 nhánh hiếm chỉ đổi vết / chữ nhật ký, không đổi số / chấm / quyền (QD-099 Q11 nhóm A).

**(3) Cộng liên miền ở LSTM theo từng miền** (`chi_thi_0912/anh_huong_cong_lien_mien_mb.py --mien MT|MN`, ảnh chụp 12:27, chỉ đọc):

| miền | ngày có lượt chạy lại kèm danh sách cộng | dòng LSTM theo (run_source, có vết `_v68_traceability`) |
|---|---|---|
| MB | 130 (đã báo V11331: đổi hạng 1 LSTM 127/130 ngày) | `rerun_post_mt`, có vết: 130 |
| MT | 0 | `auto_daily`, không vết: 130 |
| MN | 0 | `auto_daily`, không vết: 130 |

Đọc mã khớp số đo: `_rerun_free_models_after_scrape` — trigger MN ⇒ chỉ chạy lại MB (`_V10766_SKIP_MT_REPREDICT = True`, `scheduler.py:6137`); trigger MT ⇒ chỉ MB (`:6143`); trigger MB ⇒ MN · MT nhưng đường tự động không gọi — chỉ bấm dự đoán tay (`main.py:7432-7447`) hoặc bộ thử (`:6144-6147`). Vết ghi `trigger_region = 'MT,MN'` là bảng nguồn của MB (`source_map`), KHÔNG phải miền lấy đuôi — đuôi lấy theo miền vừa xổ (`:6180-6200`).

**(4) Prompt AI MT:** mã có đoạn «MT xổ SAU MN → ĐƯỢC dùng MN(D) cùng ngày làm tín hiệu nóng» (`gpt_analyzer.py:4489-4490`, `MT_EXPERT_DOCTRINE`, ghi «V10707 shadow A/B») và khối «Miền cùng ngày trước target» (`:5784-5792`). Chưa biết hai đoạn này có vào prompt official MT không — **chưa đo**, không suy từ mã (RM-14 · PRJ-PROMPT-COHERENCE-001).

## 4. Hướng xử lý và vì sao chọn

- Đóng FU-535 vì kế hoạch nghiệm thu từng mục (`q10_q11/Q11_TACH_NHOM_0712.md`) đã đạt: đường thường chạy thật; nhánh hiếm theo đúng phép đã định từ đầu (thử bản chép / phép tĩnh). Nhưng ghi rõ 4 nhánh hiếm là DEPLOYED, không nâng tầng (RM-12).
- Không mở FU riêng cho 4 nhánh hiếm: cả 4 chỉ đổi vết / nhật ký, không đổi số; 5a đã nằm trong FU-429 (đang mở, hạn 13/12). Gặp lượt thật mà vết sai ⇒ mở FU mới.
- Phép đo MT · MN dùng lại đúng script đo MB (thêm `--mien`), kiểm chữ + số đầu ra MB giữ nguyên (chạy lại: chỉ dòng tuổi ảnh chụp khác) rồi trả tệp MB đã commit.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| FU-535 | `DEPLOYED_PENDING_LIVE_VERIFY` (chờ C27) | `CLOSED_PASS` — kèm bảng tầng từng mục | V11332 | `kiem_tu_nhien_toi_2026-12-09_c27_out.txt` KIEM_TU_NHIEN_TOI=DAT · `kiem_tu_nhien_q11_dot1_2026-12-09_MN_MT_MB_out.txt` · `kiem_tu_nhien_q11_dot1b_2026-12-09_out.txt` |
| FU-531 | «Lượt C27 đầu tiên 18:05 09/12» | C27 đã chạy thật — ĐẠT | V11332 | như trên |
| FU-541 | câu «MT có cùng cơ chế không» còn mở | LSTM: chỉ MB; prompt AI MT: chưa đo | V11332 | `anh_huong_cong_lien_mien_mt_out.txt` · `anh_huong_cong_lien_mien_mn_out.txt` |
| script đo cộng liên miền | chỉ MB | `--mien MT/MN`; chữ theo miền; miền 0 ngày in phân bố run_source | V11332 | chạy lại MB: chỉ dòng tuổi ảnh chụp khác bản đã commit |

## 6. Cổng kiểm

- Không cài (không áp dụng phiếu cài); máy chủ chỉ đọc (DB + nhật ký).
- Phép kiểm chạy lại không đè tệp đã commit: tệp 09/12 mang tên ngày mới; `git status` sau mỗi lần chạy.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Trong tin ngắn giữa phiên (~18:12) em nói «hai nhánh hiếm chưa gặp ngày thật» trước khi đọc lại kết quả 08/12 — đúng là **bốn** (thêm mục 7 · 14). Đính chính trong tin cuối gửi anh.
- Lần sửa script đo chiều 09/12 (chưa commit) đổi một dòng chữ đầu ra MB («đuôi ĐB MT cùng ngày» → «miền trước») — phát hiện khi chạy lại MB và so với bản đã commit; đưa về chữ theo miền, chạy lại: chỉ dòng tuổi ảnh chụp khác; trả tệp MB đã commit.
- Lần chạy `--mien MT` đầu tiên (chiều 09/12) đọc nhầm «MT» là ngày bắt đầu và đè tệp MB đã commit — trả bằng git, xoá tệp sai, sửa cách đọc tham số (giá trị sau `--mien` không phải ngày).

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (tài liệu + script đo + đầu ra đo chỉ ở máy dev).

## 9. Theo dõi tiếp

- **FU-541** (hạn 13/12) phần 2 còn: prompt AI MB 19/11 dựng lại khớp băm · meta / xgb / rf với MT(D) đúng trên bản chép máy chủ (ngoài 15:00–18:45) · nguyên nhân bản chạy lại LSTM lệch ≤ 0,0046 · prompt AI MT có khối MN(D) không (dump hàm đang phục vụ) ⇒ trình anh (a) giữ · (b) tắt phép cộng ở LSTM · (c) gắn nhãn /du-doan.
- **FU-524** (Q7): đo lượt 09/12 sau đồng bộ DB 18:45 (tối nay).
- **FU-429** (hạn 13/12): nhánh ghi đè 5a vẫn chưa gặp ngày thật.
- **Chờ anh:** FU-539 (hạn 10/12) «FU-539a duyệt sửa» / «FU-539b dựng» · FU-462 (hạn hôm nay) «FU-462 không dời» / A / B / C · FU-500 (hạn hôm nay) duyệt ảnh khung ④ + nhóm khoá API · FU-531 A/D · FU-538 · FU-540 · FU-523 · FU-533 · FU-537.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 09/12 ~12:00 «Xem dùm anh» (bài TanPhatAI thứ ba) · 08/12 ~11:32 «Xem xử lý tiếp đi em» (⇒ QD-100 điểm 1: báo riêng đã cài / đã chạy thật) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bộ tự kiểm 18:05: 27 check_id, C27 OK; Q11 nhóm A đường thường chạy thật 08–09/12; 4 nhánh hiếm 0 lần cả hai ngày; LSTM MT · MN 130/130 `auto_daily` không danh sách cộng | `evidence/kiem_tu_nhien_toi_2026-12-09_c27_out.txt` · `evidence/kiem_tu_nhien_q11_dot1_2026-12-09_MN_MT_MB_out.txt` · `evidence/kiem_tu_nhien_q11_dot1b_2026-12-09_out.txt` · `evidence/anh_huong_cong_lien_mien_mt_out.txt` · `evidence/anh_huong_cong_lien_mien_mn_out.txt` |
| `DOC_SAID` | FU-535 (V11330): «chờ `--chi-c27` sau 18:05 ⇒ đóng nếu đạt» — khớp. LỆCH NHẸ: sổ chỉ nêu 2/4 nhánh hiếm chưa gặp lượt thật (5a — V11326; 15 — V11330), không nêu mục 7 · 14 ⇒ khối đóng V11332 nêu đủ 4 | `docs/FOLLOW_UP_TRACKER.md` (FU-535) |

TanPhatAI cần làm: ghi V11332 — bộ tự kiểm 18:05 ngày 09/12 chạy thật: 27 phép, C27 OK ⇒ FU-535 ĐÓNG (CLOSED_PASS) với bảng tầng: đường thường chạy thật (mục 1 · 5b · 5c · 8 · 9); 4 nhánh hiếm (7 · 14 · 5a · 15) mới ở tầng DEPLOYED (thử bản chép / phép tĩnh lúc cài) — không ghi là «đã nghiệm thu chạy thật»; FU-531 phần C27 đã chạy thật, A/D vẫn chờ owner; FU-541: cộng liên miền ở LSTM chỉ có ở MB (MT · MN 0/130 ngày), prompt AI MT có khối MN(D) chưa đo. Không có mã đi trước tài liệu.
