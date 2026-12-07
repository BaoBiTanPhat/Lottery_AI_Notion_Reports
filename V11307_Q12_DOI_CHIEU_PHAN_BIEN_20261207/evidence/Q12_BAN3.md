# Q12 · FU-531 — BẢN 3 (07/12/2026): duyệt NGUYÊN TẮC (QD-099 (h)) ⇒ phân loại từng mục theo «có đổi hành vi AI không» + kiểm trên prompt THẬT

> Chỉ thị (owner chuyển ~11:13): «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn
> bộ bản Q12. Mỗi mục ghi trước → sau, dữ kiện thêm/bớt, tác động đến AI/bộ đọc/phiếu, quyết định liên quan và phép kiểm. Giữ các nội dung Owner đã quyết giữ;
> nơi A-10 và QD-094 hoặc quyết định khác có thể xung đột thì trình rõ. Phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng. **Mục có thể đổi
> hành vi dự đoán hoặc vượt phạm vi duyệt phải trình trước khi cài.** Không gán chú thích G5 là lời Owner khi chưa truy được nguồn.»
> Bảng từng mục (trước → sau · tác động · QD): `Q12_TUNG_THAY_DOI.md` (bản 2, đã sửa theo phản biện độc lập 06/12) — **vẫn là bảng hiện hành**; bản 3 THÊM
> phân loại + kiểm prompt thật + phản biện độc lập lần 2. **CHƯA SỬA PROMPT NÀO.**

## 1. Kiểm trên prompt THẬT (07/12)

- Dump từ hàm ĐANG PHỤC VỤ, băm **khớp trace production 9/9**: MN 07/12 · MT 06/12 · MB 06/12 × claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b
  (`dump_khop_bam_2026-12-07_MN_out.txt` · `dump_khop_bam_2026-12-06_MT_MB_out.txt`; `gpt_analyzer.py` sha ff0db2020a70cb0c = máy chủ).
- **Dòng «TRƯỚC» của cả 21 mục (A1–A14 · D1–D7) còn NGUYÊN VĂN ở prompt thật của cả 3 miền** (`q12_ban3_kiem_out.txt`, Q12_BAN3_KIEM=DAT) ⇒ bảng bản 2
  vẫn áp đúng cho prompt đang chạy, ở cả MN · MT · MB.
- **Phần nối thêm theo hãng** (ngoài điểm băm, đọc từ mã đang phục vụ): claude-opus-4-6 (`_call_anthropic`) và gemini-2.5-flash (`_call_gemini`) nối 86 ký tự
  vào cuối **system** «QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.»; gpt-oss-120b (`_call_openrouter`) nối 72 ký tự vào
  cuối **user** «QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.» Bản dump không chứa câu này ⇒ đúng là thêm sau điểm băm. Câu này mâu
  thuẫn với dòng prompt «BẮT BUỘC ghi reasoning … TRƯỚC khi format output» (mục A10 — đã có trong bảng).

## 2. Phân loại theo chỉ thị

| nhóm | mục | phân loại | vì sao |
|---|---|---|---|
| A (sửa chữ) | A1–A14 | **TRÌNH TRƯỚC KHI CÀI** | đổi chữ AI ĐỌC ⇒ có thể đổi câu trả lời (số · strength · nhãn decision) — kể cả mục «rất nhỏ»; A1 còn đổi đầu vào máy (nhãn decision ⇒ guard + hệ số phiếu FINAL) |
| D (đổi dữ kiện) | D1–D7 | **TRÌNH TRƯỚC KHI CÀI** | đổi dữ kiện AI nhận / đầu vào máy; D4 tác động lớn nhất (thang tự chấm strength ⇒ trọng số FINAL) |
| C (cổng / vận hành) | C1 · C2 · C5 · C7 | **làm được theo nguyên tắc** (không đổi chữ prompt) | cổng kiểm trên máy dev · bộ tự kiểm giờ chốt · ghi rút lại trạng thái cũ |
| | C3 · C6 | **chỉ phần chú thích** làm được (gộp đợt cài `gpt_analyzer.py` của Q11 đợt 1, 08/12); phần «băm cả câu đuôi» (C3) đổi nghĩa vết so sánh qua các ngày, «đặt thật thinking_budget=0» (C6) đổi hành vi Gemini ⇒ **trình** | |
| | C4 | **trình** (quyền cấu hình — gộp FU-500) | |

**Mục đã có quyết định owner — chỉ cần anh xác nhận lại trước khi cài:** A11 (thêm dòng «Giải nguồn: …» vào khối ĐIỀU KIỆN — QD-094 anh duyệt THÊM nhưng mã chưa
có: OWNER_SAID ≠ CODE_DID) — kéo theo C5 (cổng QD-094 soi đủ vế «giải nguồn»; bật C5 TRƯỚC khi sửa A11 thì sổ quyết định đỏ «TRÔI» tới khi A11 cài ⇒ làm cùng lúc).

**Xung đột phải anh chọn (không tự quyết):** D5 — A-10 câu 3 (nhãn theo ô miền × thứ) ↔ QD-094 (anh duyệt NGUYÊN câu chung 132–134) · D1 (b) bỏ khối «kết quả
ngày trước» — QD-094 GIỮ ⇒ em chỉ làm được (a) · A5 — QD-037 G3 GIỮ cả câu GAN ⇒ khuyến nghị giữ nguyên · D6 — giữ trần confidence MB (QD-094) nhưng đổi con số
52%/60% (gốc là thành tích nhóm model — phần QD-094 ghi BỎ). **G5 (D3):** chú thích mã «P2-H1: Owner SSOT includes G5 for MN/MT» (`gpt_analyzer.py:2558`)
**chưa truy được nguồn** — không coi là lời anh; trang Notion «Hệ Thống Quy Luật Cross-Region» (12/02, TanPhatERP Team) dùng 5 góc G8/G7/G2/G1/ĐB cho đối chiếu
liên miền — **không** phải nguyên văn anh (đính chính V11300).

## 3. Phản biện độc lập lần 2

Một tác tử chỉ đọc, KHÔNG được xem phân loại ở mục 2, tự phân loại từng mục (đổi hành vi AI? chạm QD giữ? trích đúng? sai sót?) — kết quả: `PHAN_BIEN_DOC_LAP_BAN3.md`
(xong 07/12 ~13:05). **Đối chiếu (07/12 13:2x):**

**Phân loại — KHỚP.** Phản biện: mọi mục A (trừ A5 nếu giữ nguyên như khuyến nghị) và mọi mục D **có thể đổi hành vi AI**; A1 · D4 · D7 đi thẳng vào đầu vào máy
(nhãn decision / strength ⇒ guard + hệ số phiếu FINAL), D3 (a) đi gián tiếp; C1–C7 không đổi hành vi AI **kèm điều kiện** (C1 không nằm trên đường phục vụ · C3 chỉ
đổi cách băm · C4 chỉ khoá theo QD, giữ 6/8 · C6 chỉ sửa chú thích). Trích «TRƯỚC»: dò > 70 đoạn, 0 lệch số dòng; cả 4 payload băm lại khớp tiền tố trace.

**Sai sót của bản 2 phản biện chỉ ra** — ✔ = agent đã tự kiểm lại · ◯ = phản biện nêu, agent chưa tự kiểm:

| # | mục | sai sót / thiếu | kiểm |
|---|---|---|---|
| 1 | A1 | 3 dòng «Strength ≥ … CHỐT HẠ …» do `_ap_nguong_strength` DỰNG (`gpt_analyzer.py:2006-2032`): hàm chỉ thay ngưỡng khi thấy đúng 3 dòng gốc `_NGUONG_STRENGTH_GOC` — sửa chữ tĩnh thì hàm bỏ qua ⇒ prompt quay về ngưỡng **7/4** thay **6/8** của Cài đặt. Sửa A1 phải sửa cả hằng + khuôn dựng | ✔ đọc mã |
| 2 | A1 | «liệt kê nhãn hợp lệ CHOT_HA \| SKIP» là LỆNH MỚI (SKIP 0 lần trong 4 prompt, 0/232 câu trả lời); «đi kèm Q5» là đổi bộ gộp phiếu — ngoài phạm vi QD-094 | ◯ |
| 3 | D3 | đường thuần lấy tập giải từ `_GIAI_THUAN` (`gpt_analyzer.py:912-916`), không phải `PRIORITY_PRIZES`; thêm đủ giải làm prompt dài thêm **1.171–2.305 ký tự** (không phải «~2–3 nghìn»); thiếu tác động lên tiêu chí Strength «độ dày đuôi» (tỉ lệ số đạt «≥ 3 lần» ≈ 1,6% → ≈ 20%) | ✔ mã + độ dài tái lập (`phan_bien_ban3/uoc_do_dai_d3_out.txt`) · ◯ tỉ lệ ≥ 3 lần |
| 4 | D6 | chỉ trích số MB của V10818 (33,6% vs 40,3%) là chọn lọc — cùng phép đo MT ngược chiều (38,1 > 35,3), MN âm nhẹ (41,8 vs 44,0) | ✔ CHANGELOG |
| 5 | đầu bảng · D6 | «0/42 · 60,0/60,4 là chữ anh THÊM nguyên văn» nói rộng: bảng duyệt QD-094 dòng 68 duyệt câu «chưa có quy luật …» kèm hai con số; dòng P135 không có trong bảng | ✔ bảng duyệt |
| 6 | A14 | đọc sai phạm vi «Khối này» ở P345 — câu chỉ nói về §14 | ◯ |
| 7 | D4 | trích QD-037 G5 làm căn cứ là nói quá — G5 chỉ gỡ khối «SỐ SẮP ĐẾN CHU KỲ VỀ» | ◯ |
| 8 | D5 | «ô chưa rà ⇒ chưa ghi» chưa đạt A-10 câu 3 (ô thiếu bằng chứng vẫn phải có nhãn) | ◯ |
| 9 | C3 · C5 | C3 làm hỏng phép K4 của cổng QD-094 (`kiem_qd094.py:67`); C5 làm QD-094 «TRÔI» tới khi A11 cài ⇒ phải đi cùng sửa cổng / A11 | ◯ (C5 khớp nhận định mục 2) |
| 10 | §60 | dòng cùng họ bị sót: P53 · P340 · P98 · P135 · P67/73/79 · P104-110 · P239 · P298 · P21 | ◯ — bổ sung vào bảng trước khi trình duyệt từng mục |
| 11 | đánh số | A6 · A9 của `MA_TRAN_A10.md` §5 là mã CŨ, khác nghĩa A6 · A9 của bản 2 ⇒ chỉ dùng số của `Q12_TUNG_THAY_DOI.md` bản 2 | ◯ |
| 12 | bộ đọc | «bộ đọc ưu tiên danh sách cấp đỉnh» thật là bộ đo vết (`gpt_analyzer.py:6525-6553`), không phải bộ đọc chính thức (`scheduler.py:4617-4622`) — kết luận «không đổi số» vẫn giữ | ◯ |
| 13 | QD-094 | «hợp đồng đầu ra» còn bị chạm ở A6 · A8 (P334) · A10 · A13 · D4 (bản 2 chưa ghi); «ràng buộc miền» KHÔNG bị A9 · D7 chạm — câu thật ở P232 (`gpt_analyzer.py:3196`) | ✔ vị trí câu · ◯ phần còn lại |
| 14 | D3 · G5 | câu bản 2 «tìm trong tài liệu: 0» đã cũ — V11299 truy ra gốc là trang Notion agent viết ~15/03, không có nguyên văn anh (`ml_giai_doan/DONG_THOI_GIAN_PROMPT.md:33-36`) | ✔ |

Lịch sử đài KHÔNG lọc thứ (D2) hiện ở prompt thật: MN 07/12 (thứ Hai) có kỳ TP. HCM thứ Bảy; MT 06/12 có Khánh Hòa thứ Tư, Thừa Thiên Huế thứ Hai · khối «kết quả ngày
trước» MN 06/12 cắt còn 3 đài (D1) — `phan_bien_ban3/kiem_trich_q12_out.txt`. **Kết luận:** không mục A/D nào được cài khi chưa có duyệt từng mục; trước khi trình,
bảng bản 2 phải sửa theo 14 điểm trên (đặc biệt A1 — sửa sai cách sẽ làm ngưỡng quay về 7/4).

## 4. Kiểm sau cài (cho mọi mục được duyệt — giữ như bản 2)

Dump lại prompt từng miền sau lượt thật đầu tiên có mã mới (băm khớp trace) + so câu nối theo hãng · ma trận A-10 · so trước–sau từng mục · A1/D4/D7: tỉ lệ nhãn
decision và phân bố strength trước/sau · báo riêng «đã cài» và «đã chạy tự nhiên».
