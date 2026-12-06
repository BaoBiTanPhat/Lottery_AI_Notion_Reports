# MA TRẬN A-10 → PROMPT AI CHÍNH THỨC ĐANG PHỤC VỤ (FU-525) — 06/12/2026

> Yêu cầu owner A-10 «Prompt thuần ngữ cảnh» (04/09/2026 23:27) — nguyên văn chép từ Notion Current Control: `docs/phien_20261206/fu525/a10_nguyen_van.md`.
> Tầng (RM-12): **REPORT_PROVEN** — đọc payload thật + mã đang phục vụ; không đổi mã, không gọi AI, không chấm trúng/trượt (QD-085 G1).
> Trạng thái: **CO** đạt · **THIEU** thiếu · **VI_PHAM** trái yêu cầu · **CHUA_KIEM_DUOC** chưa chứng minh được · **KHONG_AP_DUNG**.

## 0. Bằng chứng nền — prompt nào, gửi đi thật ra sao

| điểm | kết quả | kiểm bằng |
|---|---|---|
| **Payload thật** | Dựng lại prompt từ hàm đang phục vụ trên bản sao máy chủ (mã `gpt_analyzer.py` = bản đang chạy, băm bỏ CR `ff0db2020a70cb0c`) ⇒ **khớp `runtime_prompt_sha256` trong trace ở 12/12 lượt**: MN 06/12 (3 model) · MN · MT · MB 05/12 (9 lượt). Ba model cùng miền-ngày nhận **đúng một chuỗi** | `dump_khop_bam.py` · `ghep_payload.py` (GHEP_PAYLOAD=DAT) |
| **Dựng lại được về sau** | Đầu vào chỉ phụ thuộc ngày dự đoán ⇒ lượt 05/12 dựng lại lúc 06/12 vẫn khớp băm từng ký tự (chừng nào mã dựng prompt chưa đổi) | như trên |
| **Phần gửi đi thật (tầng gọi hãng)** | = chuỗi đã băm **+ một câu đuôi cố định**: claude-opus-4-6 và gemini-2.5-flash thêm 86 ký tự cuối system («QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.» — `gpt_analyzer.py:3440/3450` · `:3545`); gpt-oss-120b thêm 72 ký tự cuối user («QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.» — `:4021`). Kèm tham số: temperature 0 (claude · gemini), `response_mime_type=application/json` (gemini). Giữa điểm băm (`:6141-6147`) và lần gọi đầu (`:6411`) **không** có lệnh sửa prompt | đọc mã (06/12) |
| **Lệch tài liệu ↔ mã** | Chú thích `:6138-6140` «VÂN TAY PHỦ TRỌN PAYLOAD gửi đi» nói quá: băm **không** phủ câu đuôi ở tầng gọi hãng. Vì câu đuôi là hằng số nên nội dung gửi đi vẫn xác định trọn — nhưng cần ghi đúng | `DOC_SAID ≠ CODE_DID` |
| **Giờ gửi** | 12/12 lượt xong trước hạn chốt: MN 05:15 (hạn 15:45) · MT 16:40 (16:58) · MB 17:33 (17:58) — giờ trace là giờ VN, trùng `predictions.created_at` (+07:00) | ảnh chụp DB 07:19 |
| **Cấu trúc** | Phần system (dòng 1–121) **giống hệt từng byte** ở cả 4 payload; bộ luật 14 mục giống hệt; chỉ prompt MB thêm 1 dòng (MB05:284). Khác nhau chỉ ở phần dữ kiện của ô | diff 4 tệp |
| **Knowledge Weights** | Chỉ được gọi trong combo (`combo_super.py:2223-2224`); ngoài ra chỉ `test_knowledge.py` (tệp thử) — không đi vào prompt AI | grep toàn `web/backend` |

Số dòng dưới đây theo payload **MN 06/12** (`dump/2026-12-06/payload_MN_2026-12-06.txt`, 346 dòng; phần system 1–121 trùng số dòng ở cả 4 tệp).

## 1. Câu 1 — điều kiện đúng miền × thứ × bộ đài / giải nguồn × lag × cutoff

| vế | trạng thái | payload | ghi chú |
|---|---|---|---|
| miền | **CO** | 124 · 128 · 232 | đúng ô ở cả 4 payload |
| thứ | **CO** | 123 · 128 | đúng lịch (06/12 Chủ Nhật · 05/12 Thứ Bảy); thứ quyết định bộ đài ⇒ số đuôi lô ⇒ nền b |
| bộ đài | **CO** | 125 · 128-129 · 131 | đúng lịch; số đuôi lô 54 · 72 · 54 · 27 ⇒ nền b 41,9 · 51,5 · 41,9 · 23,8% (tính lại 1 − 0,99ⁿ khớp) |
| lag (độ trễ nguồn) | **CO** | 130 · 139/148/174 · RR §8 289-293 | đúng công thức: MN = 3 nguồn D-1 · MT = D-1 + MN(D) · MB = D-1 + MN(D) + MT(D); không rò kết quả ngày đích |
| cutoff | **CO** | 129 | hạn chốt 15:45 · 16:58 · 17:58 đúng §55; giờ gửi trước hạn 12/12. Rủi ro trôi: `_HAN_CHOT_THUAN` (`gpt_analyzer.py:908`) là **bản chép thứ 5** giờ chốt, nằm ngoài 4 mô-đun §55 và ngoài bộ tự kiểm 18:05 |
| tự lập luận, không số chọn sẵn | **CO** | 9 · 306 | 0 số do hệ/model khác chọn; dấu ô nhiễm trace 0 ở 12/12 lượt |
| **giải nguồn** | **VI_PHAM** | 47 · 295-298 | Prompt chỉ đưa 6/18 giải MN/MT (ĐB · G1 · G2 · G5 · G7 · G8) và 11/27 số MB, rồi ghi «Giải khác không đưa vào — **giới hạn của dữ liệu**, không phải nhận định» (47). **Sai sự thật:** DB có đủ 18/18 giải mỗi đài (đọc ảnh chụp 06/12: 4 đài MN 05/12 đều 18 giải). Tập giải là hằng `_GIAI_THUAN` (`:912-916`) — đúng tập ⭐ của học thuyết V6.1 (commit `b43ebc9`: «ĐB (⭐1) > G8 (⭐2) > G7 (⭐3) > G1 (⭐4) > G2 (⭐5) · **G3-G6 KHÔNG soi — không có pattern đặc biệt**») ⇒ một quy luật chưa kiểm chứng đội lốt giới hạn dữ liệu (thuộc câu 2) |
| giải nguồn trong khối ĐIỀU KIỆN | **THIEU** | 8 · 236 · 127-135 | dòng 8 và YÊU CẦU mục 2 nói khối ĐIỀU KIỆN có «giải nguồn» — khối thật không có |
| quy luật riêng của ô | **THIEU** | 132-135 · 1-121 | mọi chỉ dẫn/luật giống hệt ở 3 miền; trạng thái bằng chứng là một câu tĩnh toàn hệ (`:975-978`) — không có điều kiện/quy luật nào riêng ô miền × thứ × bộ đài |
| lịch sử đài «theo thứ» | **VI_PHAM** | 213-228 · 238 | Tiêu đề «(MN, Chủ Nhật)» và YÊU CẦU mục 4 «FOCUS VÀO THỨ» — nhưng truy vấn lấy 3 kỳ gần nhất **không lọc thứ** (`:3107-3112`, `LIMIT 3`). Thấy thật: MN 05/12 TP. HCM 30/11 (T2) · 28/11 (T7) · 23/11 (T2); MT 05/12 Đà Nẵng có 2/3 kỳ Thứ Tư. MN 06/12 đúng vì 3 đài chỉ xổ Chủ Nhật |
| «KẾT QUẢ NGÀY TRƯỚC» | **VI_PHAM** | 208-211 · 130 | `last_results[:3]` (`:2946`) ⇒ MN Chủ Nhật mất TP. HCM (3/4 đài) trong khi ĐIỀU KIỆN ghi 4 đài; khối còn **lặp lại** ĐB/G8 đã có ở NGUỒN 3 ⇒ cùng một gốc xuất hiện hai lần, trái RR §3 (269) |
| lẫn luật miền khác | **VI_PHAM** (nhẹ) | 260 · 275 · 283 · 342-343 | prompt MN/MT mang 4 mệnh lệnh riêng MB + «nhóm no-token» (bộ luật là một chuỗi tĩnh in cho mọi miền) |

## 2. Câu 2 — không bộ số / top-k / ranking / boost / avoid trá hình; điều kiện phải trung lập đủ 5 trường

| vế | trạng thái | payload | ghi chú |
|---|---|---|---|
| bộ số do hệ thống/model chọn sẵn | **CO** | toàn payload | 0; 24 dấu của các khối QD-094 BỎ đều vắng ở 4 tệp |
| nền b | **CO** | 131 | có công thức + giả định (mỗi đuôi ngẫu nhiên đều) |
| **boost/avoid bằng văn xuôi** | **VI_PHAM** | 21 · 29-33 · 41 · 254 | Thang Strength **cộng điểm** cho số theo tính chất: lặp nhiều (30), nhiều đài cùng báo (29), có ở ĐB/G8 (31), nhịp liên tiếp (32) + «BIÊN MẠNH = số lặp nhiều nhất» (21) ⇒ boost không provenance/nền. KỶ LUẬT HÌNH THỨC (254) = avoid nhóm biến thể; câu đo «ô 3 nguồn thấp hơn nền» (41) = avoid ngầm |
| tập giải theo thứ hạng ⭐ cũ | **VI_PHAM** | 47 | xem câu 1 «giải nguồn» |
| mệnh lệnh trỏ bộ số đã gỡ | **VI_PHAM** | 331 | «Không được copy **số mạnh phổ biến** vào main…» — bộ số đồng thuận đã gỡ khỏi prompt (QD-094 BỎ); model có thể tự suy «số phổ biến» |
| tuyên bố định lượng đủ 5 trường (provenance · baseline · sample · uncertainty · evidence status) | **THIEU** | 41 · 133 · 134 · 253-254 · 342 · MB05:284 · 28-33 | **Hội tụ 3 nguồn** (41): thiếu n (≈302), thước «nguồn» cũ 5 loại nay không còn, đo một cửa sổ 07/08. **Kiểm nguồn 0/42** (133): thiếu mã phép (V11212), thiếu nền. **Luật đào 60,0% vs 60,4%** (134): nền của thước khác, không định nghĩa «trúng». **KỶ LUẬT HÌNH THỨC «đã đo riêng»** (253-254): thiếu cả 5. **Trần MB 52% / 60%** (342): gốc `docs/CP_7_9_LUU_TRU.md:67` «ceiling 52% cho best AI, 60% cho best no-token» = trần thành tích nhóm model (owner GIỮ theo QD-094 nhưng chưa chuyển trung lập). **Thang Strength**: ngưỡng 6/8 đọc từ trang Cài đặt (không mã QD — bản đồ 2.08). **«MB mỏng hơn 3-4 lần»** (MB05:284): theo số đuôi lô chỉ 2–2,7 lần |
| ví dụ định dạng | **VI_PHAM** | 64-68 · 96-97 · 254 | Ví dụ 1 và JSON mẫu lấy **46 (đảo vị trí của 64) làm số phụ** và gọi là «evidence độc lập» — đúng điều dòng 254 cấm; JSON mẫu và ví dụ ở KỶ LUẬT HÌNH THỨC không ghi «giả định» |
| ví dụ có neo model không | **CHUA_KIEM_DUOC** | — | số ví dụ trùng đuôi thật 6–12/17 tuỳ payload (tác nhân đếm); không chứng minh được neo bằng payload + mã |
| cổng máy kiểm câu 2 theo nghĩa | **THIEU** | — | `runtime_prompt_contam_hits` chỉ đếm 5 chuỗi; «dấu ô nhiễm 0» không chứng nhận câu 2 |

## 3. Câu 3 và 4 — cửa sổ, `NO_VERIFIED_WINDOW`, ma trận miền × thứ × cửa sổ

| vế | trạng thái | ghi chú |
|---|---|---|
| mốc 1W–8W · 12W · 16W | **CO** | không còn ở payload nào |
| cửa sổ trong payload | **VI_PHAM** | mọi cửa sổ là **mặc định toàn hệ**: lịch sử đài 3 kỳ (không lọc thứ) · nguồn D-1 cố định · «đo 90 ngày» (07/08, tĩnh) · «3/6 → 29/11» (tĩnh) — không cửa sổ nào riêng ô |
| nhãn `NO_VERIFIED_WINDOW` | **THIEU** | 0 nhãn theo ô ở cả 4 payload; chỉ một câu toàn hệ «chưa có quy luật nào được kiểm chứng ngoài cửa sổ chọn» (10 · 132) — đúng tinh thần nhưng không theo ô như câu 3 đòi |
| ma trận 21 ô `REGION_WEEKDAY_WINDOW_MATRIX` | **THIEU** | không có trong mã/dữ liệu (chỉ có chữ ở `_v11264_ghi_tai_lieu.py:64`) |
| xác minh bằng mã hiện hành + backtest gốc + ngoài thời gian | **THIEU** | mã hiện hành: CÓ (payload khớp băm); backtest gốc / ngoài thời gian cho cửa sổ nào: không có |
| ngưỡng chưa duyệt bằng bằng chứng | **VI_PHAM** | Strength 6/8 (sửa trên trang Cài đặt 25/02/2026, không mã QD — FU-500) · trần MB 52/60 (CP-7.9) — không ngưỡng nào có bằng chứng; câu 4 cấm tự duyệt ngưỡng |

## 4. Mạch lạc prompt (PRJ-PROMPT-COHERENCE-001) — hai chỗ bảo ngược nhau · mệnh lệnh treo · nhãn sai

| # | mức | chỗ | nội dung |
|---|---|---|---|
| M1 | **CAO** | 51-53 · 68 · 74 · 113 · 240 ↔ 248 · 339 | «CHỐT HẠ» vừa bị **ra lệnh** (§8, ví dụ, JSON `decision: CHOT_HA` là giá trị mẫu duy nhất, YÊU CẦU mục 6) vừa bị **cấm** (NGUYÊN TẮC, §14) |
| M2 | **CAO** | 29-30 · 67 · 73 · 88 · 110 · 298 ↔ 40-42 · 240 · 268 | thang Strength + ví dụ + JSON (`frequency`, `convergence_count`) + RR §9 cộng điểm độ dày / nhiều đài — ngược «độ dày bằng chứng — KHÔNG có điểm thưởng» |
| M3 | **CAO** | 68 · 96-97 ↔ 254 · 58 | ví dụ dạy số phụ là đảo vị trí số chính — luật cấm đúng việc đó |
| M4 | **CAO** (MB) / TB | 272 ↔ 312 ↔ 339 · 116 · 342 | confidence: «HIGH chỉ khi ≥2 loại evidence» ↔ «evidence mạnh cho 1 số ⇒ CAO» ↔ cấm «tin cậy cao»; ba thang khác nhau (CAO/TRUNG BÌNH/THẤP · HIGH/MEDIUM/LOW · %) |
| M5 | TB | 309 ↔ 131-135 | «xác suất trúng CAO NHẤT» trong khi mọi số cùng nền b và chưa có quy luật kiểm chứng |
| M6 | TB | 237 ↔ 10 · 132 | «Phân tích **pattern riêng** của từng đài» ↔ chưa có quy luật nào được kiểm chứng |
| M7 | TB | 287 | «Width > Diversity > Recency > Caution»: Diversity, Recency không được định nghĩa ở đâu (mệnh lệnh treo) |
| M8 | THẤP | 310 · 313 · 327 | trỏ `numbers[0]` / `numbers[1]` / `main_numbers[1]` — JSON mẫu không có (dùng `prediction.main_number`) |
| M9 | THẤP | 322 | «OUTPUT BẮT BUỘC … parser bỏ qua nếu thiếu» — tự mâu thuẫn; ba trường không có trong JSON mẫu |
| M10 | TB | 208-211 ↔ 130 · 213 | dữ kiện không nhất quán: KẾT QUẢ NGÀY TRƯỚC 3/4 đài vs ĐIỀU KIỆN 4 đài; lịch sử «theo thứ» chứa kỳ khác thứ |
| M11 | THẤP | câu đuôi tầng gọi hãng ↔ 315 | «chỉ JSON» ↔ «BẮT BUỘC ghi reasoning "🎯 BT pick…" TRƯỚC khi format output» |
| M12 | THẤP | 37 | «GAN cao KHÔNG có nghĩa sắp ra — **chỉ là thông tin tham khảo**»: câu owner giữ (QD-037), nhưng vế đuôi ngầm nói có dữ liệu gan — payload không có |
| M13 | THẤP | 9 · 245 ↔ 134 · 342 | «không chứa tỉ lệ thắng» nhưng có tỉ lệ trúng luật đào (60,0%/60,4%) và trần % |
| M14 | THẤP | 41 · 131 · 134 | ba con số «nền» khác thước (33,4% · 41,9% · 60,4%) không ghi thước (RM-18) |
| M15 | THẤP | 334 | chữ «WIN» dùng cho tiêu chí định dạng — khác nghĩa WIN khi chấm (trúng cả hai số) |
| M16 | THẤP | 15 | «G8 từ TẤT CẢ đài nguồn» — MB không có G8 |

## 5. Đề xuất sửa — CHƯA LÀM, cần anh quyết (Q12)

Sửa prompt là đổi đầu vào AI ⇒ câu trả lời AI có thể đổi ⇒ số AI và FINAL có thể đổi. Tác động lên FINAL **không đo được ngoại tuyến** (phải gọi AI thật) — chỉ quan sát tiến, và **không phải thử nghiệm nâng tỉ lệ trúng** (mục tiêu là đúng hợp đồng A-10, QD-085 G1 giữ). Cài cần mã QD (prompt đang đóng băng theo QD-084/QD-094) + phiếu cài 6 mục (PRJ-INSTALL-CHECKLIST-001) + dump lại khớp băm sau cài.

| nhóm | sửa | đổi gì |
|---|---|---|
| **A — gỡ mâu thuẫn / treo / sai sự thật** (khuyến nghị làm trọn một gói) **[ĐÍNH CHÍNH V11296: A6 · A7 dưới đây ĐỔI DỮ KIỆN AI nhận — đã chuyển sang nhóm D; bảng từng thay đổi `Q12_TUNG_THAY_DOI.md`]** | A1 bỏ «chốt hạ»/`CHOT_HA` ở chỗ ra lệnh (giữ lệnh cấm nói quá) · A2 một thang confidence duy nhất, bỏ «confidence = CAO» ở §12 · A3 sửa ví dụ 1 + JSON mẫu (số phụ không là biến thể; mọi số ví dụ ghi «giả định») · A4 định nghĩa hoặc bỏ «Diversity/Recency»; `numbers[0]` → `prediction.main_number`; bỏ «BẮT BUỘC» mâu thuẫn ở §13 hoặc đưa 3 trường vào JSON mẫu · A5 sửa câu dòng 47 cho đúng sự thật · A6 bỏ khối «KẾT QUẢ NGÀY TRƯỚC» (lặp cùng gốc, cắt 3 đài) · A7 lịch sử đài lọc đúng thứ (YÊU CẦU mục 4 đòi theo thứ) · A8 in luật MB / «no-token» chỉ ở prompt MB · A9 bỏ vế «chỉ là thông tin tham khảo» của câu GAN (giữ phần owner giữ) · A10 bỏ «số mạnh phổ biến» · A11 câu đuôi tầng gọi hãng: cho phép phần reasoning hoặc bỏ yêu cầu ghi reasoning trước JSON | chữ prompt; không thêm dữ kiện mới (A6 · A7 đổi dữ kiện hiển thị) |
| **B — đụng cách chấm / dữ kiện** (quyết riêng từng mục) | B1 thang Strength bỏ điểm «độ dày / nhiều đài» (đang ngược §6) — đổi cách model tự chấm ⇒ đổi strength/verdict của phiếu AI · B2 tập giải nguồn: đưa đủ 18 giải (dữ liệu có sẵn) **hoặc** giữ 6 giải nhưng ghi rõ đó là lựa chọn theo học thuyết V6.1 chưa kiểm chứng · B3 in `NO_VERIFIED_WINDOW` cho mọi ô (hiện chưa ô nào có bằng chứng) + dựng ma trận 21 ô khi có bằng chứng · B4 các tuyên bố đã đo (hội tụ 3 nguồn · KỶ LUẬT HÌNH THỨC · trần MB · luật đào 60%): bổ sung đủ 5 trường **hoặc** bỏ theo câu 2 «drop/block» | dữ kiện + cách tự chấm |
| **C — cổng / vận hành** (không đổi số) | C1 cổng máy kiểm câu 2 theo nghĩa (thay đếm 5 chuỗi) · C2 đưa `_HAN_CHOT_THUAN` vào bộ tự kiểm giờ chốt · C3 sửa chú thích «vân tay phủ trọn payload» (hoặc băm cả câu đuôi) · C4 ngưỡng Strength 6/8 sửa được trên trang Cài đặt không qua QD — gộp FU-500 | mã kiểm / chú thích |

## 6. Giới hạn của ma trận này

- Năm tác nhân audit độc lập (không được gợi ý kết luận) đọc payload + mã; **bốn tác nhân phản biện bị ngắt vì hết hạn mức** (06/12 ~08:50). Agent tự soát lại: toàn văn payload MN 06/12 + lệnh kiểm cho mọi khẳng định tầng mã (câu đuôi gửi hãng · `[:3]` · `LIMIT 3` không lọc thứ · DB đủ 18 giải · gốc ⭐ V6.1 · gốc trần MB · KW chỉ trong combo · giờ gửi · dòng riêng MB). Hai mục chưa soát độc lập: số ví dụ trùng đuôi thật (6–12/17) và «ví dụ có neo» (để CHUA_KIEM_DUOC).
- Bản đầy đủ của tác nhân: `audit_a10_tho.json` (kho riêng); bảng rút gọn `audit_a10_rut_gon.txt`.
- Payload đầy đủ chỉ ở kho riêng (`dump/`); bản công khai chỉ trích đoạn.
