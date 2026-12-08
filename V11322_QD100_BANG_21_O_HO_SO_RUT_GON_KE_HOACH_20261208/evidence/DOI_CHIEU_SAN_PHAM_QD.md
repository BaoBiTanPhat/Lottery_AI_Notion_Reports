# Đối chiếu cách mã tạo từng sản phẩm ↔ quyết định nghiệp vụ của owner (08/12/2026 · theo bài TanPhatAI mục 1 · QD-100)

> Câu TanPhatAI: «Việc mục 6 sửa mô tả cho khớp code giúp người đọc biết code đang làm gì, nhưng không tự chứng minh cách code tạo từng sản phẩm đã đúng yêu
> cầu anh. Đặc biệt cần đối chiếu lại mô tả bạch thủ, xiên 2 và trường hợp ghi đè MN với quyết định nghiệp vụ.»
> Mã: `main.py` `generate_final_bundle` (đọc 08/12, kho = máy chủ — V11313 `sha_dang_phuc_vu`). Quyết định: `docs/OWNER_DECISION_LEDGER.json` (lọc các mục nhắc
> bạch thủ · xiên · lô 2 · ghi đè · V10640). Chỉ đọc — không đổi gì.

| sản phẩm | mã đang làm | quyết định owner còn hiệu lực | khớp? | việc |
|---|---|---|---|---|
| **Bạch thủ** | hạng 1 bảng FINAL (gộp phiếu mọi model chính thức); MN có lớp ghi đè V10640 | OD-20260801-A «Tắt 5 lớp ghi đè bạch thủ đang làm tệ đi; giữ lớp V10640 của MN» · QD-081 6c «GIỮ ghi đè V10640 MN, đọc theo chênh so với không ghi đè, mốc mới 26/11/2026 → 26/02/2027» | **KHỚP** | FU-183 đo tới 26/02/2027 |
| **Ghi đè MN (V10640)** | đổi bạch thủ khỏi hạng 1 khi bộ chọn chuyên biệt khác hạng 1 (3/93 bundle tới 14/11; 0/21 lần từ 15/11) | như trên | **KHỚP** | vết ngày ghi đè đã sửa (Q11 mục 5, phát lại 3 ngày ghi đè giống từng byte) |
| **Thẻ «Lô 2 Số (tham khảo)»** | bạch thủ + số cao nhất còn lại; chấm RIÊNG (`lo2_status`) | NOTION-D-18 (bản ghi Notion của TanPhatAI, nhãn OWNER LOCKED) «UI gồm BT · Xiên 2 · Xiên 3 · 3-càng; không Lô 2/Lô 3; số phụ chấm riêng, không cộng BT» | **MỘT PHẦN** — chấm riêng đúng ý; TÊN «Lô 2» trái chữ «không Lô 2» (ghi nhận từ 03/12) | đổi tên thẻ thành «Số phụ» — đổi giao diện ⇒ ảnh duyệt (đưa vào ảnh FU-523 phần 2) |
| **Lô 3 Càng** | đuôi bạch thủ + chữ số đứng trước nhiều nhất 180 ngày (lỗi ⇒ chữ số đầu + 1) | D-18 «3-càng» | **KHỚP** (tên «Lô 3 Càng» = 3-càng) | — |
| **Xiên 2** | hạng 1 + hạng 2 bảng FINAL — KHÔNG theo bạch thủ đã ghi đè | không có quyết định nói xiên 2 phải / không phải chứa bạch thủ ghi đè (FU-429: «Xiên dựng theo hạng trước ghi đè là thiết kế — đổi là đổi số, cần QD») | **CHƯA CÓ QUYẾT ĐỊNH** — là thiết kế | câu hỏi cho anh (dưới) |
| **Xiên 3** | hạng 1-2-3 khi điểm hạng 3 ≥ 0,40 × hạng 1 | D-18 có thẻ «Xiên 3»; ngưỡng 0,40 KHÔNG có quyết định riêng (mặc định thiết kế, tham số duy nhất của bảng chính sách mà mã đọc) | **KHỚP** về thẻ; ngưỡng chưa có QD | ghi nhận (không đổi — A-10 câu 4 cấm tự duyệt ngưỡng) |

> PRJ-SELECTION-WINDOW: bảng này không tuyên bố hiệu quả nào của bạch thủ — «180 ngày» là tham số chọn chữ số đứng trước của Lô 3 Càng; «chênh» là chữ trong
> QD-081 6c (cách đo của FU-183), không phải kết quả đo.

**Câu hỏi cho anh (không gấp — chỉ ảnh hưởng ngày có ghi đè MN, hiện 0 lần từ 15/11):** ngày bạch thủ MN bị ghi đè, **xiên 2 nên theo hạng 1 + 2 như nay**
(có thể không chứa số bạch thủ) **hay chứa số bạch thủ đã ghi đè**? Đổi là đổi số chính thức ⇒ cần mã QD + phiếu cài + phát lại các ngày ghi đè cũ. Em khuyến nghị
**giữ như nay** cho tới khi FU-183 đo xong lớp ghi đè (26/02/2027): đổi xiên 2 bây giờ sẽ trộn thêm một biến vào phép đo đó.

> ⚠ **ĐÍNH CHÍNH — RL-114 (08/12/2026 · bài TanPhatAI owner chuyển 08/12 chiều · DOI_CHIEU_SAN_PHAM_QD.md mục câu hỏi xiên 2 (V11322)):** phép đo FU-183 (`_v10918_override_watch.compute_view`) chỉ đọc số bạch thủ của bundle MN và số hạng 1 khi không ghi đè — **không đọc xiên 2** ⇒ đổi xiên 2 ngày ghi đè không làm thay đổi phép đo đó. Câu «đổi xiên 2 bây giờ sẽ trộn thêm một biến vào phép đo đó» là SAI và khuyến nghị «giữ tới khi FU-183 đo xong (26/02/2027)» không có căn cứ phải chờ: đây là câu hỏi sản phẩm, anh quyết lúc nào cũng được. Ví dụ trước/sau: 19 ngày ghi đè từ 01/08 · 8 ngày xiên 2 sẽ đổi cặp · 0 ngày đổi trạng thái dò (`XIEN2_NGAY_GHI_DE.md`, V11325). Quyết định đã dựa vào câu sai: chưa có (anh chưa quyết). Chi tiết: sổ rút lại (kho riêng) RL-114.
