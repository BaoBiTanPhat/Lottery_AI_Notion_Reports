# Q12 · FU-531 — BẢN 4 (07/12/2026 tối): bảng từng mục ĐÃ SỬA theo 14 điểm phản biện độc lập lần 2 — trình anh duyệt TỪNG MỤC

> **Căn cứ:** QD-099 (h) — chỉ thị owner chuyển 07/12 ~11:13 (nguyên văn đầu `Q12_BAN3.md`): đồng ý **nguyên tắc**, không phải duyệt toàn bộ Q12; mỗi mục ghi
> trước → sau · dữ kiện thêm/bớt · tác động AI / bộ đọc / phiếu · quyết định liên quan · phép kiểm; **mục có thể đổi hành vi dự đoán hoặc vượt phạm vi duyệt phải
> trình trước khi cài**; không gán chú thích G5 là lời owner khi chưa truy được nguồn.
> **Bảng này THAY bảng bản 2** (`Q12_TUNG_THAY_DOI.md` — giữ nguyên làm lịch sử, không sửa). **CHƯA SỬA PROMPT NÀO.**
> **Tầng (RM-12): REPORT_PROVEN** — đọc payload thật (băm khớp trace 9/9 ở bản 3), mã đang phục vụ (`gpt_analyzer.py` = máy chủ), sổ quyết định, tài liệu. Không gọi AI,
> không chấm trúng/trượt (QD-085 G1).
> Ký hiệu: `P` = dòng payload thật MN 06/12 (`dump/2026-12-06/payload_MN_2026-12-06.txt`) · `GA` = `web/backend/gpt_analyzer.py` · **[B4-n]** = chỗ sửa theo điểm n
> của phản biện lần 2 (`Q12_BAN3.md` §3).

## 0. Tự kiểm 14 điểm phản biện lần 2

Bản 3 còn 10 điểm agent chưa tự kiểm (◯: 2 · 3 phần tỉ lệ · 6 · 7 · 8 · 9 · 10 · 11 · 12 · 13 phần còn lại). Nay kiểm đủ bằng một script chỉ đọc, chạy lại được:
`q12_ban4_tu_kiem.py` → `q12_ban4_tu_kiem_out.txt` **Q12_BAN4_TU_KIEM=DAT · 14/14 phép khớp** — cả 14 điểm phản biện nêu đều đúng. Soát tay thêm trên payload MT 06/12 ·
MB 06/12 · MB 05/12: cả ba prompt đều in đủ ba công thức nguồn MN/MT/MB (MN06:291-293 · MT06:317-319 · MB06:332-334); nguồn của prompt MB nhiều đài nhất
(MB05 13 đài · MB06 14 đài, so với MN06 8 · MT06 11).

| điểm | kết luận tự kiểm | phép |
|---|---|---|
| 1 | A1: ba dòng ngưỡng do mã dựng — «CHỐT HẠ» ở đường thuần GA:738-739 · 755 · 761 · 2007-2008 (hằng gốc) · 2027-2028 (khuôn dựng) · 3189 | [A1] |
| 2 | A1: «SKIP» 0 lần ở 4 prompt thật, 0/232 câu trả lời ⇒ liệt kê nhãn SKIP là lệnh mới; QD-094 phạm vi «KHÔNG đổi bộ gộp phiếu» ⇒ Q5 ngoài phạm vi | [2] |
| 3 | D3: MN06 53 đuôi → 153 nếu đưa đủ giải ⇒ xác suất một số cho trước đạt «≥ 3 lần» 1,62% → 19,81% (giả định đuôi đều như P131) | [3] |
| 4 | D6: phép đo V10818 đủ ba miền — MB 33,6 vs 40,3 · MN 41,8 vs 44,0 · MT 38,1 vs 35,3 (ngược chiều) | [D6] |
| 5 | bảng duyệt QD-094 `:68` có câu «chưa có quy luật…» + 0/42 + 60,0 vs 60,4; không có dòng P135 | [5] |
| 6 | A14: P345 nằm trong §14 (P338-345) ⇒ chỉ nói về §14; P343 là luật độ rộng; P245 mới là nhãn cả gói | [6] |
| 7 | D4: QD-037 G5 chỉ GỠ khối dữ liệu «SỐ SẮP ĐẾN CHU KỲ VỀ»; G3 là dòng kế hoạch — lời anh nguyên văn QD-037 không nhắc G3 / G5 | [7] |
| 8 | D5: A-10 câu 3 — ô thiếu bằng chứng vẫn phải ghi `NO_VERIFIED_WINDOW` ⇒ «ô chưa rà ⇒ chưa ghi» không đạt | [8] |
| 9 | C5: cổng QD-094 dựng khối ĐIỀU KIỆN với nguồn rỗng `{}` · C3: phép K4 đòi đúng dòng băm cũ | [9] |
| 10 | §60: P21 · P53 · P67 · P73 · P79 · P98 · P104-110 · P135 · P239 · P298 · P340 đúng nội dung tại dòng — nay có mục xử từng dòng | [10] |
| 11 | mã cũ `MA_TRAN_A10.md` §5 khác nghĩa mã bản 2 ⇒ bảng đổi mã ở mục 1 | [11] |
| 12 | bộ đọc số chính thức không đọc danh sách cấp đỉnh; «ưu tiên danh sách» chỉ ở bộ đo vết | [12] |
| 13 | «hợp đồng đầu ra»: JSON mẫu P82-120 · §13 P318-337 chứa P325 (A13) · P331 (A6) · P334 (A8); P315 (A10) đòi thêm trường; «ràng buộc miền» = P232 | [13] |
| 14 | gốc chú thích P2-H1 = trang Notion agent viết ~15/03, không có nguyên văn anh (V11299) | [14] |

## 1. Bảng đổi mã — duyệt theo mã bản 4 [B4-11]

`MA_TRAN_A10.md` §5 (V11295) dùng mã cũ, khác nghĩa — kể cả ghi chú [PB V11297] trong đó («A6 trái QD-094 GIỮ kết quả ngày trước · A9 trái QD-037 G3» = D1 (b) · A5 dưới đây).

| cũ | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | B1 | B2 | B3 | B4 | C1–C4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **bản 4** | A1 | A2 | A3 | A4 | **D3 (b)** | **D1 (b)** | **D2 (a)** | **A9** | **A5** | **A6** | **A10** | D4 | D3 (a) | D5 | D6 | C1–C4 |

Mã mới ở bản 4: **A15** (tách từ A1 — liệt kê nhãn SKIP).

## 2. Đường máy của câu trả lời AI [B4-12]

- **Số:** bộ đọc chính thức (`scheduler.py`, khối đọc số của lượt AI chính thức) lấy `prediction.main_number` / `secondary_number`, lùi về `prediction.numbers` —
  **không bao giờ đọc danh sách số cấp đỉnh**. Thứ tự «ưu tiên danh sách cấp đỉnh» chỉ có ở **bộ đo vết** `selected_source_prizes` (GA:6517-6553); bản 2 và
  `do_bo_doc_out.txt` dòng 4 gọi nhầm nó là «bộ đọc». Kết luận «không đổi số» của A4 giữ nguyên (càng vững).
- **`decision`:** `scheduler.py:4647` → guard chỉ xét khi CHOT / CHOT_HA (`prediction_guard.py:204 · 297 · 330`) → hệ số phiếu FINAL CHOT/CHOT_HA ×1,5 · SKIP ×0,7 / ×0,4 ·
  nhãn khác ×1,0 (`main.py:10144-10153`). Hiện (232 câu trả lời 06/11–06/12): CHOT_HA 211 · DE_XUAT 9 · trống 7 · CHOT_1_SO 5.
- **`strength`:** MB cắt ≤ 6,0 ngay sau câu trả lời (GA:6502-6515) → `calibrate_strength` → lọc nóng/lạnh → guard → FINAL nhân strength/10.
- **`confidence` · `near_miss_shortlist` · 3 trường §13:** chỉ vết / hiển thị / bảng giám sát — không vào điểm, trọng số, guard.

## 3. Nhóm A — đổi CHỮ model đọc ⇒ mọi mục có thể đổi hành vi AI ⇒ TRÌNH TRƯỚC KHI CÀI

| mã | TRƯỚC (nguyên văn · dòng) | SAU (đề xuất) | dữ kiện · tác động AI / máy | QD / khoản GIỮ (lớp nguồn) | phụ thuộc · kiểm riêng |
|---|---|---|---|---|---|
| **A1** [B4-1 · B4-2] | «Strength ≥ 8: CHỐT HẠ 1 SỐ …» · «Strength 6-7.9: CHỐT HẠ 1-2 SỐ …» (P51-52 — **mã dựng** từ ngưỡng Cài đặt 6/8, `_ap_nguong_strength` GA:2006-2032) · «→ CHỐT HẠ: 64 (chính), 46 (phụ …)» (P68) · «→ CHỐT HẠ: 47 (chính) …» (P74) · «6. Đưa ra CHỐT HẠ rõ ràng …» (P240) | «CHỌN 1 SỐ» · «CHỌN 1–2 SỐ» · «→ CHỌN: …» · «6. Đưa ra lựa chọn rõ ràng …»; **giữ nhãn máy `CHOT_HA`** trong JSON mẫu (P113). **Sửa đồng bộ** GA:738-739 (chữ tĩnh) · 2007-2008 (hằng gốc) · 2027-2028 (khuôn dựng) · 755 · 761 · 3189 — sửa riêng chữ tĩnh thì hàm không thấy đủ dòng gốc ⇒ prompt quay về ngưỡng tĩnh **7/4** thay **6/8**. «đi kèm Q5» **bỏ khỏi A1** (Q5 = đổi bộ gộp phiếu, ngoài phạm vi QD-094) | không thêm/bớt dữ kiện. **Đầu vào máy:** chữ ra lệnh đổi có thể đổi tỉ lệ nhãn `decision` ⇒ guard + hệ số FINAL; hướng đổi không đoán trước — chỉ đo tiến | QD-094 «không nói quá» (vế cấm P248 · P339 GIỮ; A1 gỡ chỗ prompt tự trái vế cấm — PRJ-PROMPT-COHERENCE-001) · «hợp đồng đầu ra» (nhãn P113 giữ) · ngưỡng 6/8 (agent ghi GIỮ khi thi hành QD-094 — DOC_SAID `REPORT_V11266:61`) | đi cùng A7 (P53 cùng khuôn); kiểm: dump ⇒ P51-53 mang đúng ngưỡng Cài đặt; tỉ lệ nhãn decision trước/sau (`do_bo_doc.py`) |
| **A15** [B4-2 · mới] | (không có) — prompt không liệt kê nhãn hợp lệ; «SKIP» 0 lần ở 4 prompt thật | (bản 2 gói trong A1) liệt kê nhãn hợp lệ `CHOT_HA \| SKIP` | **LỆNH MỚI**, không phải sửa chữ: mở lựa chọn SKIP ⇒ phiếu ×0,7 / ×0,4; nếu model hiểu SKIP là «không đưa số» ⇒ câu trả lời rỗng ⇒ mất phiếu | QD-094 BỎ «accept SKIP» (MB HARD MODE — `danh_gia_0312_1100.md:65`) — A15 mở lại SKIP theo đường khác | **khuyến nghị KHÔNG làm** |
| **A2** | ba thang: CAO / TRUNG BÌNH / THẤP (JSON P116) · HIGH / MEDIUM / LOW (P272-275) · % trần MB (P342); «Nếu evidence mạnh chỉ cho 1 số → confidence = CAO. KHÔNG bịa thêm số 2» (P312). P339 là câu CẤM, không phải thang | một thang CAO / TRUNG BÌNH / THẤP; P272-275 viết theo thang đó (MB khởi điểm tối đa TRUNG BÌNH); bỏ P312 (vế «không bịa số 2» còn ở P60 · P264); P339 giữ | confidence không vào máy, nhưng model đọc ⇒ có thể đổi mức khai | QD-094 «không nói quá» + «trần confidence» (`:65`) | **phụ thuộc D6** (thang % P342) — trình cùng |
| **A3** | ví dụ 1: số phụ 46 = đảo của 64 (P68) · JSON mẫu `"main_number": "64"` · `"secondary_number": "46"` (P96-97) | đổi SỐ ví dụ để số phụ không là biến thể của số chính (vd 64 / 27); giữ nguyên cấu trúc, trường JSON. Câu lý giải của luật P254 («hai số biến thể … cùng sai một lượt») trái P131 (đuôi độc lập) và trái phép đo gốc ở MT ⇒ **luật GIỮ, câu lý giải xử ở D6** | ví dụ dạy bằng mẫu ⇒ có thể đổi cách chọn số phụ; số phụ vào FINAL | QD-094 «hợp đồng đầu ra» (giá trị JSON mẫu) · «kỷ luật hình thức» (đồng chiều) | kiểm: dump; đếm cặp biến thể trong câu trả lời trước/sau (chỉ đo) |
| **A4** [B4-12] | «Thứ tự áp dụng … Width > Diversity > Recency > Caution» (P287) · `numbers[0]` / `numbers[1]` (P310 · P313) · `main_numbers[1]` (P327) · «OUTPUT BẮT BUỘC (thêm vào JSON response — được parser bỏ qua nếu thiếu, nhưng nên có)» (P322) | «Width > Caution» (Diversity trỏ «đa dạng model» cũ, Recency trỏ «chuỗi thua» cũ — đều là thành tích đã bỏ) · `prediction.main_number` / `secondary_number` · giữ vế «bỏ qua nếu thiếu», bỏ chữ «BẮT BUỘC» (không model nào bị kiểm 3 trường: `PHASE_FIRST_CONTRACT_MODELS = set()`, GA:1236) | không đổi số (bộ đọc chính thức không đọc danh sách cấp đỉnh; 0/232 câu dùng nó); đổi thứ tự xử mâu thuẫn ⇒ hành vi nhỏ | QD-094 «hợp đồng đầu ra» (§12-§13) — chỉ sửa trỏ trường cho đúng mã | kiểm: dump |
| **A5** | «GAN cao KHÔNG có nghĩa "sắp ra" — chỉ là thông tin tham khảo» (P37) | **GIỮ NGUYÊN (khuyến nghị)** | — | QD-037 G3 — **lớp DOC_SAID**: dòng kế hoạch «G3 GIỮ `GAN cao KHÔNG có nghĩa "sắp ra"`» (CHANGELOG, bảng G1–G8) do agent soạn khi thi hành; lời anh nguyên văn QD-037 không nhắc G3 [B4-7] | — |
| **A6** [B4-13] | «Không được copy số mạnh phổ biến vào main mà không ghi justification.» (P331 — trong «KỶ LUẬT» của §13) | bỏ câu (trỏ «bộ số mạnh» đã gỡ — PRJ-PROMPT-COHERENCE-001) | rất nhỏ | **«hợp đồng đầu ra»** — P331 thuộc §13 (bản 2 ghi «—», sót) | kiểm: dump |
| **A7** [B4-10] | «MỤC TIÊU SỐ 1 = chọn 1 SỐ DUY NHẤT cho BẠCH THỦ có xác suất trúng lô CAO NHẤT.» (P309) · «Strength < 6: TÍN HIỆU YẾU — vẫn phải chốt 1 số (chọn có xác suất cao nhất) …» (P53 — **sót ở bản 2**) · «Phân tích pattern riêng của từng đài …» (P237) | «… số có lập luận mạnh nhất từ dữ kiện» (P309 · P53) · «… mọi pattern ghi rõ là giả thuyết» (P237) | đổi mục tiêu nêu cho model ⇒ có thể đổi số chọn và cách tự chấm | không chạm khoản GIỮ rõ; nếu «hợp đồng đầu ra» gồm §12 thì P309 chạm | **P53 do mã dựng cùng khuôn A1** ⇒ sửa cùng đợt A1; kiểm: dump |
| **A8** [B4-10 · B4-13] | nền không ghi thước (P41 · P134; P131 đã ghi) · «Tiêu chí WIN đạt chuẩn:» (P334, §13) · «Đuôi Giải ĐB và G8 từ TẤT CẢ đài nguồn» (P15 — MB không có G8) · «không chứa tỉ lệ thắng» (P9) · «KHÔNG tự khai tỉ lệ thắng — prompt không cung cấp số đó …» (P340 — **sót ở bản 2**) | ghi thước từng nền (P41 · P134 — chỉ thêm thước, không đổi số) · «Tiêu chí đạt chuẩn định dạng:» · «G8 (MN/MT)» · P9 · P340 nói «không chứa thành tích model»; phần P245 sửa trong A14 | rất nhỏ | QD-094 THÊM (P134 trong khối THÊM) · **«hợp đồng đầu ra»** (P334 thuộc §13 — sót ở bản 2) | **phụ thuộc D6**: P342 (trần 52% / 60% gốc là thành tích nhóm model) làm câu «không chứa thành tích model» sai nếu D6 không duyệt |
| **A9** [B4-13] | lệnh riêng MB in ở mọi prompt: «MB: 1 đài/ngày (27 giải) — dữ kiện mỏng hơn MN/MT …» (P260) · P275 · P283 · P342-343; **cả ba prompt in đủ ba công thức nguồn** (bản 2 chỉ nêu prompt MN); «nhóm no-token» (P342) ở mọi prompt AI | mỗi prompt chỉ in công thức nguồn của chính miền; luật MB (P260 · P275 · P283 · P343) chỉ in ở prompt MB; bỏ vế «nhóm no-token» ở mọi prompt; P260 nói đúng: ô MB có 27 đuôi lô (ô MN 54–72 · ô MT 36–54) — còn dữ liệu NGUỒN của prompt MB lại nhiều đài nhất (13–14) | prompt MN/MT ngắn hơn; MB gần như không đổi | **«trần confidence»** (P342 dời chỗ in, vẫn giữ cho MB). Bản 2 ghi «QD-094 GIỮ ràng buộc miền» là **trích nhầm** — câu đó là P232, A9 không đụng | phụ thuộc D6 (P342); kiểm: dump 3 miền |
| **A10** [B4-13] | «BẮT BUỘC ghi reasoning: "🎯 BT pick: XX — lý do: ..." TRƯỚC khi format output» (P315) ↔ câu đuôi theo hãng «chỉ JSON» (ngoài điểm băm) | **(b) khuyến nghị:** ghi lý do vào trường SẴN CÓ `main_reason` (P98), bỏ vế «TRƯỚC khi format output» — không thêm trường · (a) thêm trường JSON mới cho «BT pick — lý do» | Gemini đang ép JSON (GA:3544) nên vốn không làm được P315; bộ tách JSON chịu được chữ đứng trước ⇒ bộ đọc không rủi ro; đổi chỗ viết lập luận có thể đổi lập luận | (a) chạm **«hợp đồng đầu ra»** (bản 2 ghi «—», sót) · (b) không thêm trường | không kiểm được hiện model có viết «BT pick» trước JSON không (`analysis_text` chỉ lưu JSON đã tách) |
| **A11** | P8 + YÊU CẦU 2 («Đọc khối ĐIỀU KIỆN: miền · thứ · đài · giải nguồn …», P236) nói ĐIỀU KIỆN có «giải nguồn» — khối ĐIỀU KIỆN (P127-135) không có | thêm dòng «Giải nguồn: …» vào ĐIỀU KIỆN | thêm 1 dòng điều kiện (trùng nội dung P47) | **QD-094 THÊM «giải nguồn»** (`:68`) — anh đã duyệt, mã chưa có (OWNER_SAID ≠ CODE_DID) ⇒ chỉ cần anh xác nhận lại | nội dung dòng theo D3; **cài cùng C5** (bật C5 trước ⇒ QD-094 TRÔI) |
| **A12** [B4-5 · B4-10] | «Đếm "nguồn evidence" cho mỗi ứng viên …» (P40) · «… ô "3 nguồn" còn THẤP hơn nền …» (P41) · `"main_reason": "Lý do chọn số chính + nguồn evidence"` (P98 — sót) · «· Hội tụ nhiều nguồn: không hơn nền (mục 6 phần phương pháp).» (P135 — sót; nằm ngay dưới «NGUỒN 1..N» P130) — trong khi «NGUỒN 1..N» (P45 · P130) = nguồn miền-ngày | đổi chữ thành «loại bằng chứng» (trùng pha · độ dày · ĐB/G8 · ảnh đối) ở P40-41 · P98 · P135, hoặc định nghĩa rõ một lần | «ô 3 nguồn thấp hơn nền» dễ đọc thành «có mặt ở cả 3 miền nguồn» — thước chưa từng đo (RM-21) ⇒ có thể đổi cách né/chọn số | P135 **không** thuộc chữ anh duyệt ở `:68` (agent thêm khi thi hành) ⇒ sửa được trong A12 | kiểm: dump |
| **A13** | `near_miss_shortlist`: «1–3 số khác có evidence mạnh nhưng KHÔNG được chọn làm main» (P325, §13) · «Lô 2, Lô 3, Xiên 2, Xiên 3 = THỨ YẾU …» (P314) | **GIỮ NGUYÊN (khuyến nghị đổi so bản 2)** — near_miss là danh sách số KHÔNG chọn, không trái «không bao giờ 3 số»; «Lô 3, Xiên 3» là sản phẩm FINAL, thừa nhưng không mâu thuẫn | trường vết; không vào FINAL | «hợp đồng đầu ra» (§13) — sửa sẽ chạm | — |
| **A14** [B4-6] | «Gói này chỉ còn nguyên tắc trình bày — không chứa thành tích model, tỉ lệ thắng hay số chọn sẵn.» (P245 — nhãn cả gói dưới tiêu đề CONTEXT PACK P244; gói thật có luật chọn số P254 · 278-280 · 301-306 · 309-316) · «Prompt chỉ gồm DỮ KIỆN … và ĐIỀU KIỆN …» (P8) | P245: «Gói này gồm nguyên tắc trình bày và luật chọn số (độ rộng · thu hẹp · bạch thủ) — không chứa thành tích model hay số chọn sẵn» · P8: nêu thêm «phương pháp / luật lập luận». **P345 KHÔNG sửa** — «Khối này chỉ ràng buộc cách nói …» là câu kết §14 KHÔNG NÓI QUÁ (P338-345); bản 2 đọc sai phạm vi | rất nhỏ | P245 · P8: không chạm khoản GIỮ; P345 thuộc «không nói quá» — không đụng | kiểm: dump |

## 4. Nhóm D — đổi DỮ KIỆN AI nhận / đầu vào máy ⇒ TRÌNH TRƯỚC KHI CÀI, quyết riêng từng mục

| mã | TRƯỚC | phương án | dữ kiện · tác động | QD / khoản GIỮ | phụ thuộc · kiểm riêng |
|---|---|---|---|---|---|
| **D1** | «KẾT QUẢ NGÀY TRƯỚC» cắt 3 đài (`last_results[:3]`, GA:2946) — chỉ hiện lỗi ở ô MN × Chủ Nhật (MN06 3/4 đài, thiếu TP. HCM — dữ kiện vẫn ở NGUỒN 3); khối lặp ĐB/G8 đã có ở NGUỒN (cả 4 prompt) và cộng thêm cho tiêu chí «Có mặt ở ĐB/G8» (P31) | **(a) khuyến nghị:** lấy đủ đài + câu nhãn «cùng gốc với NGUỒN n — không phải bằng chứng thứ hai», n lấy đúng nguồn của miền trong khối ĐIỀU KIỆN (MN06: NGUỒN 3 · MT06: NGUỒN 2 · MB06: NGUỒN 3) · (b) bỏ khối | (a) thêm đài thiếu ở ô MN × CN + **đổi chữ ở cả 3 miền** (câu nhãn) · (b) bớt khối | QD-094 GIỮ «kết quả ngày trước» ⇒ (b) cần anh đổi QD-094 | kiểm: dump MN Chủ Nhật đủ đài; câu nhãn trỏ đúng NGUỒN |
| **D2** | «🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Chủ Nhật):» (P213) + «4. **FOCUS VÀO THỨ**: Chủ Nhật — xem lịch sử các đài xổ hôm nay» (P238) — truy vấn 3 kỳ gần nhất không lọc thứ (GA:3107-3112). Lệch thật: MN 07/12 (Thứ Hai) có kỳ TP. HCM Thứ Bảy 05/12 · 28/11; MT 06/12 (Chủ Nhật) có Khánh Hòa Thứ Tư 02/12 · 25/11, Thừa Thiên Huế Thứ Hai 30/11 · 23/11; MN06 · MB06 không lệch | **(a) khuyến nghị:** lọc đúng thứ, ghi rõ «3 kỳ gần nhất cùng thứ — cửa sổ chưa kiểm chứng» (A-10 câu 3) · (c) thêm khối RIÊNG «kỳ gần nhất mọi thứ» có nhãn · (b) giữ dữ kiện, đổi tiêu đề, bỏ «FOCUS VÀO THỨ» | (a) đổi dữ kiện ở đài xổ 2 buổi/tuần | QD-094 GIỮ «lịch sử đài hôm nay» — (a) (c) trong phạm vi giữ | kiểm: dump MN Thứ Hai / MT Chủ Nhật — mọi kỳ đúng thứ |
| **D3** [B4-3 · B4-14] | «Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số). Giải khác không đưa vào — giới hạn của dữ liệu …» (P47) — **sai sự thật**: dữ liệu có đủ giải, tập do mã chọn. Đường thuần lấy tập từ `_GIAI_THUAN` (GA:912-916); `PRIORITY_PRIZES` chỉ ở nhánh không thuần | **(b) khuyến nghị lúc này (đổi so bản 2):** giữ tập giải, sửa P47 đúng sự thật: «Tập giải này do hệ thống chọn — chưa kiểm chứng là tốt hơn tập khác; các giải còn lại có kết quả nhưng không đưa vào» · (a) đưa đủ giải hợp lệ (trước giờ chốt, đúng miền/đài) | (b) đổi 1 câu · (a) thêm 12 số mỗi đài MN/MT, 16 số MB: prompt dài thêm **1.171–2.305 ký tự** (MN07 +1.171 · MN06 +1.333 · MT06 +1.819 · MB06 +2.305 — không phải «~2–3 nghìn»); **kéo theo tiêu chí Strength P30**: MN06 53 → 153 đuôi ⇒ xác suất một số cho trước đạt «≥ 3 lần» 1,62% → 19,81% ⇒ strength tự chấm dễ phồng ⇒ guard + FINAL ⇒ **(a) chỉ nên đi cùng D4 (a)**; phải sửa `_GIAI_THUAN` + P47 (GA:734) + §9 (P296-298, GA:848-851) + dòng A11 | QD-094 GIỮ «dữ liệu nguồn» (`:67` không nói tập giải) · THÊM «giải nguồn» (A11). **G5:** chú thích mã «P2-H1: Owner SSOT includes G5 for MN/MT» (GA:2558) — **nguồn chưa xác minh, không phải lời anh**: gốc là trang Notion «18_CODE_VS_OWNER_ALIGNMENT» agent viết ~15/03, không có nguyên văn anh (V11299); không còn là «tìm trong tài liệu: 0», và không xếp vào cột quyết định | kiểm: dump + đo độ dài; (a): phân bố strength trước/sau |
| **D4** [B4-7 · B4-10 · B4-13] | thang Strength 5 tiêu chí (P28-33): trùng pha nhiều đài · độ dày đuôi · có ở ĐB/G8 · nhịp liên tiếp · ảnh đối — cả 5 cộng điểm theo tính chất số; tên đúng: **«luật tự chấm chưa kiểm chứng»**, trái §6 «không cộng điểm» nhiều nguồn (P39-41) và §5 «mỗi lượt xổ độc lập» (P36). Dòng cùng họ **sót ở bản 2**: «BIÊN MẠNH = số lặp nhiều nhất» (P21) · lý giải strength trong ví dụ (P67 · P73 · P79) · JSON `strength.breakdown` (P104-108: phase_match · frequency · db_g8_presence · cycle_rhythm · mirror_support) + `convergence_count` (P110) · «5. Tính điểm Strength chi tiết» (P239) · «… tính điều này khi đếm độ dày» (P298) | **(a) khuyến nghị:** thay thang bằng tự chấm **chất lượng bằng chứng** trung lập (độc lập nguồn · đúng ô · đủ dữ kiện), không cộng điểm theo tần suất / nhiều đài / nhịp; sửa đồng bộ mọi dòng cùng họ · (b) giữ, ghi «quy ước tự chấm — chưa kiểm chứng» — **(b) không gỡ được hai câu bảo ngược nhau** (PRJ-PROMPT-COHERENCE-001) | **tác động lớn nhất:** strength tự chấm đi qua calibrate → lọc nóng/lạnh → guard → FINAL ×strength/10; hệ số calibrate động (14 ngày) và ngưỡng guard 6/8 · sàn MB 6 đang chỉnh trên **thang cũ** ⇒ đổi nghĩa thang thì các hệ số này lệch theo | **«hợp đồng đầu ra»**: JSON `strength.breakdown` + `convergence_count` (sót ở bản 2) · ngưỡng 6/8 (DOC_SAID). **Bỏ «QD-037 G5» khỏi căn cứ:** G5 chỉ GỠ khối dữ liệu «⏰ SỐ SẮP ĐẾN CHU KỲ VỀ», không quyết gì về tiêu chí P32 — «cùng họ» là suy luận của agent | **đợt cài riêng**, sau khi các mục nhỏ chạy tự nhiên đủ 3 miền; kiểm: phân bố strength + nhãn trước/sau; thêm cặp «nhịp chu kỳ ↔ mỗi lượt độc lập» vào C1 (cổng V2 hiện không dò — `v11165_k9_contam_v2.py:112-114`) |
| **D5** [B4-8] | «- Trạng thái bằng chứng: CHƯA có quy luật nào được kiểm chứng ngoài cửa sổ chọn.» + hai dòng số (P132-134) — một câu toàn hệ | **(c) khuyến nghị — mới ở bản 4:** GIỮ NGUYÊN câu chung anh duyệt (P132-134) và THÊM một dòng nhãn của chính ô, vd «Cửa sổ đã kiểm chứng cho ô MN × Chủ Nhật: NO_VERIFIED_WINDOW» — hôm nay cả 21 ô đều mang nhãn này (chưa ô nào có bằng chứng; ô nào sau này có thì ghi cửa sổ + nguồn) · (a) bản 2: rà từng ô, «ô chưa rà ⇒ chưa ghi» — **không đạt A-10 câu 3** · (b) giữ nguyên | (c) thêm 1 dòng mỗi prompt | A-10 câu 3 ↔ QD-094 (anh duyệt NGUYÊN câu chung P132-134) — **(c) giữ được cả hai**; (a) (b) vẫn cần anh chọn giữa hai quyết định | kiểm: dump 3 miền có dòng nhãn đúng ô |
| **D6** [B4-4 · B4-5] | bốn câu «đã đo» thiếu trường: ① «… ô "3 nguồn" còn THẤP hơn nền có ý nghĩa …» (P41 — n = 302; thước «nguồn» lúc đo là 5 loại nguồn cũ, nay prompt dùng «nguồn» = miền-ngày) · ② «KỶ LUẬT HÌNH THỨC (đã đo riêng):» + câu lý giải luật số phụ (P253-254) · ③ «Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.» (P342) · ④ «MB = 1 đài/ngày → dữ kiện mỏng hơn MN/MT 3-4 lần …» (chỉ prompt MB — MB06:292 · MB05:284) | ① ghi đủ thước + n + ngày đo, hoặc bỏ con số (số đo lại n = 305, z −2,46 — trích audit, agent chưa tự kiểm) · ② **GIỮ luật** (QD-094); bỏ chữ «(đã đo riêng)» và câu lý giải — phép đo gốc V10818 ghi đủ ba miền là **MB 33,6% vs 40,3% · MN 41,8% vs 44,0% · MT ngược chiều 38,1% vs 35,3%**; chỉ trích số MB là chọn lọc (PRJ-SELECTION-WINDOW-001 mục 3), và đó là số trúng của câu trả lời model (trái P9) · ③ GIỮ trần (QD-094), thay con số bằng trần theo nhãn «MB tối đa TRUNG BÌNH» — gốc «ceiling 52% best AI · 60% best no-token» (CP-7.9) là thành tích nhóm model, đúng phần QD-094 BỎ · ④ bỏ — «3-4 lần» sai cả ô MN (54–72 / 27 = 2,0–2,7 lần) lẫn ô MT (36–54 / 27 = 1,3–2,0 lần), và dữ liệu nguồn của prompt MB lại nhiều nhất | thêm/bớt câu thông tin, không thêm số dự đoán. **Không thuộc D6** [B4-5]: «0/42» (P133) · luật đào 60,0 / 60,4 (P134) — anh duyệt câu «chưa có quy luật …» kèm hai con số ở bảng `:68`; **chữ câu P133-134 do agent viết** khi thi hành; **P135 không có ở `:68`** (xử ở A12). Bản 2 nói rộng «chữ anh THÊM nguyên văn» | QD-094 `:65` (BỎ thành tích · GIỮ trần confidence · không nói quá) · `:67` (kỷ luật hình thức) · `:68` (câu trạng thái) | A2 · A8 · A9 phụ thuộc D6; kiểm: dump |
| **D7** [B4-13] | mã cắt Strength MB ≤ 6,0 sau câu trả lời (GA:6502-6515, «V14 MB-HARD») trong khi prompt MB vẫn nói «Strength ≥ 8: CHỐT HẠ 1 SỐ» (P51) | **(b) khuyến nghị: giữ**, ghi là chỗ mã ≠ chữ đã biết, xét lại sau A1 · D4 · (a) prompt MB ghi rõ trần strength 6,0 (câu dựng tương thích `_ap_nguong_strength`) | (a): đường thật ở MB — AI ≥ 8 → cắt 6,0 → calibrate ×0,3–1,5 → guard sàn MB 6 ⇒ CHOT_HA MB có hệ số < 1 thành SKIP (×0,7 / ×0,4); nói trần cho model có thể đẩy nó sang nhãn khác (×1,0, không qua guard) ⇒ hướng đổi trọng số FINAL **không đơn điệu** | **không chạm khoản GIỮ trực tiếp**: «ràng buộc miền» là P232 (bản 2 trích nhầm); «trần MB» của QD-094 là trần **confidence** (P342), D7 là mức cắt **strength** | (a): nhãn + strength MB trước/sau |

## 5. Nhóm C — không đổi hành vi AI (kèm điều kiện)

| mã | việc | điều kiện / ghi thêm | loại |
|---|---|---|---|
| **C1** | cổng máy kiểm A-10 câu 2 theo nghĩa (cổng V2 hiện chỉ dò 3 cặp mâu thuẫn cố định) | chạy ngoài đường phục vụ (commit / đầu phiên); **không gộp vào `kiem_qd094.py` trước khi A1 · A3 · D4 cài** (cổng sẽ đỏ); thêm cặp «nhịp chu kỳ ↔ mỗi lượt độc lập»; thử chặn RM-15 | làm được theo nguyên tắc |
| **C2** | `_HAN_CHOT_THUAN` vào bộ tự kiểm giờ chốt (ít nhất 8 bản chép hạn chốt: GA:908 · `main.py:705` · `scheduler.py:6924` · `_v10979_early_block.py:72` …) | kèm sửa chú thích `_v10979_early_block.py:70-71` («C10 canh việc này» — C10 so `FREEZE_MARKS`, không so `HAN`) | làm được |
| **C3** | (a) sửa chú thích «vân tay phủ trọn payload» (GA:6138-6147) · (b) băm thêm câu đuôi theo hãng | (a) gộp đợt cài `gpt_analyzer.py` của Q11; kèm **rút lại ở chỗ gốc** (kiem_code QD-094 trong sổ · bảng mục 5 `REPORT_V11266`) đủ 4 phần PRJ-RETRACTION-001 · (b) đổi nghĩa vết so qua các ngày; ba model không còn chung một băm; câu đuôi đổi theo đường thật (gemini lỗi 503 lùi sang OpenRouter, GA:3573); phải sửa cùng phép K4 của cổng QD-094 + `dump_khop_bam.py` | (a) làm được · (b) **trình** |
| **C4** | khoá ngưỡng Strength 6/8 **và** `rule_min_strength_for_chot_*` (guard: sàn MB 6 · MN/MT 5) theo QD — hiện sửa được trên trang Cài đặt không qua QD | gộp FU-500 | **trình** (quyền cấu hình) |
| **C5** | cổng QD-094 soi đủ vế «giải nguồn» (hiện dựng ĐIỀU KIỆN với nguồn rỗng `{}`) | **cài cùng A11** — bật trước ⇒ sổ quyết định báo QD-094 TRÔI | theo A11 |
| **C6** | (a) sửa docstring Gemini GA:3518-3519 (nói `thinking_budget=0` tắt suy nghĩ — cấu hình gọi không đặt; chú thích GA:3527 đã đúng) · (b) đặt thật `thinking_budget=0` | (a) gộp đợt Q11 · (b) đổi hành vi Gemini | (a) làm được · (b) **trình** |
| **C7** | ghi rút lại trạng thái cũ «REGION_WEEKDAY_WINDOW_MATRIX 21 ô — PARTIAL» (`artifacts/v11166_s3_ke_hoach.json:145-146`) | đủ 4 phần PRJ-RETRACTION-001 | làm được |

## 6. Phụ thuộc · đợt cài · kiểm sau cài

**Phụ thuộc phải trình cùng:** A2 · A8 · A9 ↔ D6 · A11 ↔ D3 · A11 ↔ C5 · A1 ↔ A7 (P53) ↔ `_ap_nguong_strength` ↔ D7 ↔ C4 · D3 (a) ↔ D4 · C1 ↔ A1 / A3 / D4 ·
C3 (b) ↔ `dump_khop_bam.py` + K4 · A8 ↔ A14 (cùng ý ở P245).

**Đợt cài đề xuất** (chỉ các mục anh duyệt; mỗi đợt một phiếu cài 6 mục — PRJ-INSTALL-CHECKLIST-001; cài sau 18:45, ngoài phút :04–:06, một lần khởi động lại — QD-094):

1. **Đợt 1 — chữ, không đi thẳng vào đầu vào máy:** A2 + D6 · A3 · A4 · A6 · A7 (P309 · P237) · A8 · A9 · A10 (b) · A11 + C5 · A12 · A14 · D1 (a) · D2 (a) · D3 (b) · D5 (c).
2. **Đợt 2 — đầu vào máy:** A1 + A7 (P53) — sửa đồng bộ hằng + khuôn dựng ngưỡng.
3. **Đợt 3 — D4 (a)** (và D3 (a) nếu anh muốn) — sau khi đợt 1–2 chạy tự nhiên đủ 3 miền.
4. C1 · C2 · C7 không cài máy chủ (máy dev / tài liệu); C3 (a) · C6 (a) gộp đợt cài `gpt_analyzer.py` của Q11.

**Kiểm sau cài (mỗi đợt):** ① dump prompt từng miền sau lượt thật đầu tiên — băm khớp trace; đối chiếu câu đuôi theo hãng · ② ma trận A-10 trên payload mới — mục
duyệt chuyển sang CÓ · ③ diff chữ trước–sau từng mục + độ dài · ④ A1 · D4 · D7 (và D3 (a)): tỉ lệ nhãn `decision` + phân bố strength trước/sau — ~9 câu trả lời AI
mỗi ngày ⇒ vài ngày đầu **«chưa được phép kết luận»** (RM-03 · RM-04); không chấm trúng/trượt để đánh giá (QD-085 G1) · ⑤ báo riêng **đã cài** (sha · PID) và
**đã chạy tự nhiên** (lượt thật có băm khớp bản dump mới).

## 7. Phiếu quyết — anh trả lời theo mã

| mã | việc | khuyến nghị của em | loại |
|---|---|---|---|
| A1 | bỏ chữ ra lệnh «CHỐT HẠ», giữ nhãn máy `CHOT_HA`; sửa đồng bộ chỗ mã dựng ngưỡng | **LÀM** (đợt 2) | đầu vào máy |
| A15 | thêm danh sách nhãn hợp lệ «CHOT_HA \| SKIP» | **KHÔNG** | lệnh mới |
| A2 | một thang confidence | **LÀM** cùng D6 | chữ |
| A3 | đổi số ví dụ phụ (không biến thể), giữ cấu trúc JSON | **LÀM** | chữ · ví dụ |
| A4 | sửa trỏ trường + thứ tự xử mâu thuẫn | **LÀM** | chữ |
| A5 | câu GAN | **GIỮ NGUYÊN** | — |
| A6 | bỏ «số mạnh phổ biến» | **LÀM** | chữ (§13) |
| A7 | «xác suất cao nhất» → «lập luận mạnh nhất» (P309 · P53 · P237) | **LÀM** (P53 cùng đợt A1) | chữ |
| A8 | ghi thước nền · nhãn đúng | **LÀM** cùng D6 | chữ |
| A9 | luật MB chỉ ở prompt MB; mỗi prompt chỉ công thức của mình | **LÀM** cùng D6 | chữ |
| A10 | lý do vào `main_reason` | **LÀM (b)** | chữ |
| A11 | thêm «Giải nguồn» vào ĐIỀU KIỆN (anh đã duyệt ở QD-094) | **LÀM** cùng C5 — anh xác nhận lại | thi hành QD-094 |
| A12 | đổi «nguồn evidence» thành «loại bằng chứng» | **LÀM** | chữ |
| A13 | near_miss · «Lô 3, Xiên 3» | **GIỮ NGUYÊN** | — |
| A14 | nhãn gói P245 · P8 (không sửa P345) | **LÀM** | chữ |
| D1 | đủ đài + câu nhãn «cùng gốc» | **(a)** | dữ kiện |
| D2 | lịch sử đài lọc đúng thứ | **(a)** | dữ kiện |
| D3 | sửa câu P47 cho đúng; đủ giải chỉ cùng D4 | **(b)** | dữ kiện |
| D4 | thang strength → chất lượng bằng chứng | **(a)**, đợt riêng | đầu vào máy — lớn nhất |
| D5 | giữ câu chung + nhãn từng ô | **(c)** | dữ kiện |
| D6 | bốn câu đã đo: ① ghi đủ / bỏ số · ② giữ luật, bỏ lý giải · ③ trần MB theo nhãn · ④ bỏ | như mục 4 | dữ kiện |
| D7 | báo trần strength MB cho model | **GIỮ (b)** | — |
| C3 (b) · C4 · C6 (b) | băm câu đuôi · khoá cấu hình · tắt suy nghĩ Gemini | trình riêng (C4 gộp FU-500) | — |

**Làm được theo nguyên tắc, không chờ duyệt từng mục:** C1 · C2 · C7 · C3 (a) · C6 (a); C5 đi cùng A11.
