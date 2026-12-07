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

Một tác tử chỉ đọc, KHÔNG được xem phân loại ở mục 2, tự phân loại từng mục (đổi hành vi AI? chạm QD giữ? trích đúng? sai sót?) — kết quả: `PHAN_BIEN_DOC_LAP_BAN3.md`;
đối chiếu với mục 2 ở báo cáo V11306.

## 4. Kiểm sau cài (cho mọi mục được duyệt — giữ như bản 2)

Dump lại prompt từng miền sau lượt thật đầu tiên có mã mới (băm khớp trace) + so câu nối theo hãng · ma trận A-10 · so trước–sau từng mục · A1/D4/D7: tỉ lệ nhãn
decision và phân bố strength trước/sau · báo riêng «đã cài» và «đã chạy tự nhiên».
