# FU-537 — phân loại từng chỗ bị chặn MỚI nếu siết cổng rút lại `_v11085` (08/12/2026 ~10:30, chỉ đọc)

> Số đếm tái lập bằng `dem_truoc_siet.py` (kết quả `dem_truoc_siet_out.txt` · chi tiết `dem_truoc_siet_chi_tiet.json`; đối chứng phương án a = cổng thật
> 2141/2141 tệp). **Phân loại dưới đây là ĐỌC từng chỗ** (RM-09 — cấm kết luận bằng đếm chuỗi), không phải phép máy. Chưa sửa cổng, chưa sửa sổ, chưa sửa
> tệp nào của kho công khai.

## Tóm tắt

| phương án | chỗ MỚI | thiếu rút lại thật (không có ghi chú trong tệp) | đã có ghi chú trong tệp nhưng cách > 6 dòng | báo động giả |
|---|---|---|---|---|
| **b** — từ khoá ngoài ngoặc + từ khoá viết hoa so đúng hoa | 26 | 6 | 2 | **18** |
| **c** — từ khoá ngoài ngoặc + chỉ «KHÔNG PHẢI» so đúng hoa | 11 | 3 | 2 | 6 |

Cả b và c qua thử chặn 6 ca (ca gốc FU-537 REPORT_V11266 bản 97dea29 bị chặn · bản đã chèn RL-111 sạch · T1 · T2 · T7 · ca mù dựng) — `THU_CHAN_SIET=DAT`.
Hiện (phương án a) cổng ĐÃ có **17 chỗ trong 14 tệp cũ** sẽ chặn nếu tệp đó bị sửa (danh sách khoá `a` trong tệp chi tiết).

## Từng chỗ (số thứ tự theo khoá `b` của tệp chi tiết)

| # | tệp:dòng | mục | thuộc c? | loại | vì sao |
|---|---|---|---|---|---|
| 1 | V10776 NOTION_SYNC_PAYLOAD:62 | RL-070 | — | **thiếu rút lại** | khẳng định «+68.8M BỀN»; chỉ được tha nhờ dòng 66 «Đính chính quy trách nhiệm V10775» (không liên quan) |
| 2 | V11111 REPORT:82 | RL-074 | c | báo động giả | câu sai trích NHIỀU DÒNG (« ở dòng 81, » ở dòng 83) trong mục «Nguyên văn câu sai» — cổng chỉ nhận ngoặc trên cùng dòng |
| 3 | V11165 evidence LAN1_h2-knowledge:5 | RL-002 | — | **thiếu rút lại** | dùng «0/105 qua cổng» như mệnh đề sống; tha nhờ «Một đính chính có lợi: A1 của V11024…» (không liên quan) |
| 4 | V11170 REPORT:335 | RL-031 | c | **thiếu rút lại** | «NULL 17.283/17.283 dòng» khẳng định sống; tha nhờ «không phải» ở dòng 333 · 338 (không liên quan); tệp không nhắc RL-031 |
| 5 | V11174 CONVERSATION_CONTEXT:46 | RL-029 | c | **thiếu rút lại** | «thay bằng VA-2′ sửa phía ĐỌC»; tha nhờ «không phải» dòng 41 (không liên quan); tệp không nhắc RL-029 |
| 6 | V11174 REPORT:585 | RL-028 | c | ghi chú xa | ghi chú RL-028 ở dòng 24 (đầu báo cáo); dòng 585 cách xa; ở a tha nhờ «không phải» dòng 579 |
| 7 | V11174 REPORT:585 | RL-030 | c | **thiếu rút lại** | «Ghi KHÔNG có quyết định nào chặn ở owner» — tệp không nhắc RL-030 |
| 8 | V11174 REPORT:211 | RL-034 | c | báo động giả | ghi chú rút lại ĐÚNG («~~…~~ *(bản gốc — **ĐÃ RÚT**, `RL-034` …)*»): cổng coi `*` là dấu ngoặc ⇒ «ĐÃ RÚT» trong chữ nghiêng bị coi là trong ngoặc |
| 9 | V11178 CONVERSATION_CONTEXT:82 | RL-037 | — | **thiếu rút lại** | «Mọi tiền đề kỹ thuật của A đều đạt»; tha nhờ «bỏ qua đính chính» dòng 88 (nói về V11177, không liên quan) |
| 10–11 | V11182 NOTION_SYNC_DELTA_PACKET:26 | RL-040 | — | báo động giả | «— đã rút bằng `RL-040`, giá trị đúng là» — chữ thường |
| 12 | V11217 REPORT:145 | RL-062 | — | báo động giả | dòng bảng sổ rút lại (đang nói VỀ việc rút) |
| 13 | V11217 evidence phan_quyet_dot2b:296 | RL-060 | c | báo động giả | «Nguyên văn: «Verify …: EV-gate net +30M …» — ngoặc không đóng trên cùng dòng (dòng dài, chữ ⏎) |
| 14–15 | V11217 evidence rut_lai_RL054:53 | RL-059 | — | báo động giả | phần «Quyết định đã dựa vào» của chính một bản rút lại — «bị bác» chữ thường |
| 16–18 | V11218 evidence TONG_KET:730 | RL-014 · 024 · 060 | — | báo động giả | «Số / câu đã rút lại — không dùng làm căn cứ: …» — chữ thường |
| 19 | V11218 evidence TONG_KET:893 | RL-079 | — | báo động giả | «Rút lại chưa trọn …» — chữ hoa đầu câu |
| 20–21 | V11218 evidence TONG_KET:1192 · 1204 | RL-083 | — | báo động giả | «còn nợ rút lại: z = 2,81» — chữ thường |
| 22 | V11287 REPORT:101 | RL-104 | c | báo động giả | «Câu ở REPORT_V11286.md:23 «theo luật của anh QD-086 C12 — … th…» — trích bị cắt, ngoặc không đóng |
| 23 | V11287 REPORT:78 | RL-105 | c | ghi chú xa | ghi chú RL-105 ở dòng 114 (sau bảng, đúng kiểu chèn «khối»); dòng 78 cách 36 dòng; ở a tha nhờ «không phải» dòng 83 |
| 24 | V11307 evidence PHAN_BIEN_DOC_LAP:43 | RL-024 | c | báo động giả | dấu hiệu «73/79» khớp số dòng prompt «P67/73/79» — dấu hiệu trong sổ quá ngắn |
| 25 | V11307 evidence Q12_BAN3:62 | RL-024 | c | báo động giả | như 24 |
| 26 | V11311 REPORT:21 | RL-109 | — | báo động giả | chính đoạn rút lại RL-109 (trích nhiều dòng + «sai một nửa») |

## Đọc ra

1. **Điểm mù FU-537 có thật trong kho, không chỉ một ca:** 6 chỗ khẳng định kết luận đã rút mà KHÔNG có ghi chú rút lại trong tệp (RL-002 · RL-029 · RL-030 ·
   RL-031 · RL-037 · RL-070) — cổng hiện tha chúng nhờ một cụm «không phải» / «đính chính» không liên quan nằm trong ±6 dòng. Đây là **nợ rút lại** theo
   PRJ-RETRACTION-001, độc lập với việc siết hay không.
2. **Siết toàn bộ (b) ồn:** 18/26 là báo động giả, chủ yếu vì chữ rút lại viết thường («đã rút», «rút lại», «bị bác») là cách viết đúng.
3. **Siết hẹp (c) ít ồn hơn:** 6/11 báo động giả, do ba điểm yếu sẵn có của cách nhận ngoặc (ngoặc nhiều dòng · `*` chữ nghiêng · trích bị cắt) và một dấu hiệu
   quá ngắn (RL-024 «73/79»). Bỏ sót 3/6 chỗ thiếu rút lại (1 · 3 · 9 — tha nhờ «đính chính» chữ thường).
4. Báo động giả chỉ phát khi TỆP ĐÓ bị sửa (cổng quét tệp mới/đổi) — tệp cũ hiếm khi sửa; báo cáo mới gặp thì viết nhãn RÚT LẠI chữ hoa ngoài ngoặc là qua.
