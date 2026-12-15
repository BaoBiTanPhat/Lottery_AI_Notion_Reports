# REPORT V11370 — tối 15/12: QD-104 Hermes cô lập (hướng anh đã duyệt) · FU-493 sơ đồ phụ thuộc model → bộ gộp → FINAL · lịch nghỉ Tết 2027 · sửa bộ đọc D7 + 3 lượt D7 tối nay

**Ngày:** 15/12/2026 (18:52 → 19:5x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23) kèm bài TanPhatAI dán nguyên khối · **Không cài gì,
không khởi động lại máy chủ.**

**Tầng từng phần (RM-12):**
- QD-104: ghi sổ quyết định; phép máy `kiem_qd104.py` đạt trên mã trong kho.
- Sơ đồ phụ thuộc: `CODE_READ`. Tác tử con đọc mã trong kho; em tự mở mã soát lại 2 khẳng định nặng nhất. Chưa so với mã trên máy chủ, chưa chạy thử.
- Lịch Tết 2027: tra web. Ba lớp tách riêng: công bố chính thức · báo đưa tin · suy theo lệ.
- Bộ đọc D7: công cụ trên máy dev, `CODE_PUSHED`.
- 3 lượt D7 tối nay: lượt chạy tự nhiên trên máy chủ, đọc chỉ đọc.

## 1. Tóm tắt

- **Hermes — QD-104 đã vào sổ:**
  - Hermes là hạ tầng nghiên cứu, học tập và thử nghiệm tự động **cô lập** của cùng dự án.
  - **Không** vào đường số chính thức. Chuyển sang chính thức là một gói riêng anh duyệt.
  - QD-084 và QD-085 G1 vẫn giữ cho đường chính thức. QD-104 chỉ là ngoại lệ có phạm vi.
  - Phép máy: không mô-đun chạy thật nào trong 74 tệp của `web/backend` nạp hay gọi Hermes. Thử chặn đạt 8/8.
  - Đã nhắn phiên Hermes. Phiên đó đã chép QD-104 sang bản chép và ghi phạm vi vào lời dặn đầu phiên của Hermes.
- **FU-493 — «bỏ một model hỏng rồi chạy tiếp» chưa an toàn với mã hiện nay.** Ba lý do:
  - Một ML hỏng chạm **3–4/10 phiếu**, không phải 1/10. Lý do: smart-ml, smart-ensemble và combo-super tự bù mà không báo.
  - Có **8 chỗ vẫn báo «đủ»** khi đang thiếu model. Chỗ lớn nhất: bỏ cờ một model thì mẫu số tự co từ 10 xuống 9 và mọi phép kiểm xanh lại.
  - Hai điểm em tự soát trên mã:
    - thiếu hoặc hỏng một tệp ML lúc 04:00 thì **dừng cả lượt ML của cả 3 miền** ([scheduler.py:6805-6812](../../../web/backend/scheduler.py));
    - học lại LSTM **ghi đè tệp đang phục vụ ngay trong vòng học** ([lstm_model.py:216](../../../web/backend/lstm_model.py)).
  - Hai điểm này củng cố khuyến nghị D3 + D4 (lưu bản model sau học · soát vân tay khi nạp) trước lượt học Chủ Nhật 20/12.
- **Lịch Tết 2027:**
  - Mùng 1 là thứ Bảy 06/02/2027. Tới 15/12/2026 **chưa thấy công bố** lịch nghỉ xổ số của miền nào.
  - Theo lệ 2025–2026 (khớp từng ngày với số đo DB): MB nghỉ 4 ngày, từ 29 Chạp tới mùng 3. MN và MT không nghỉ.
  - Năm 2027 suy theo lệ: MB nghỉ 05–08/02. Đây chỉ là **suy theo lệ**, không phải lịch chính thức.
  - Bảng ngày nghỉ MB trong mã **chỉ để báo** (không làm bỏ cào, không làm bỏ dự đoán). Bảng 2027 có 5 ngày ghi «nghỉ» trái lệ.
- **Bộ đọc D7 đạt giả khi đọc sau giờ — đã sửa:**
  - Bản cũ chỉ xem 8 dòng cuối của nhật ký. Đọc lượt 16:53 lúc 18:50 thì nó lấy dòng của lượt 18:10.
  - Bản mới tìm đúng lần chạy của từng lượt. Thử chặn đạt 8/8; ca đạt giả cũ nay trượt.
  - Đọc lại 3 lượt tối nay bằng bản mới: 16:53 · 17:53 · 18:10 đều **có đúng một lần chạy**, có dòng kết quả, 0 Traceback.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN |

**Bài dán kèm theo:**
- Là chữ của TanPhatAI, anh chuyển nguyên khối, không phải lời anh gõ. Chép nguyên văn ở `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`.
- Khối «Chỉ thị đề xuất gửi agent code» có 6 mục: Hermes · FU-539 · FU-493 · prompt · FU-496 · báo cáo. Em làm theo vì anh kèm lời «xem và xử lý tiếp» (tiền lệ QD-099 · QD-102).

**Riêng Hermes:**
- Bài dán viết *«Ở lượt trước anh đã đồng ý làm theo đề xuất»*.
- Trang Notion «Hermes — Nghiên cứu, học tập và đối chứng» ghi anh duyệt bằng lời với TanPhatAI: *«làm theo đề xuất của em đi em»*. Em đọc trang này ở chế độ chỉ đọc; trang sửa lần cuối 15/12 14:03.
- Lời đó anh nói với TanPhatAI, không có trong kho. Câu anh gõ cho phiên này là dòng trong bảng trên.

## 3. Đào bới / phát hiện

1. **Trang Notion Hermes (chỉ đọc).** Bốn mục:
   - quyền và ranh giới;
   - vòng lặp tích luỹ;
   - đối chứng công bằng, không rò dữ liệu;
   - các kiểm tra ưu tiên cho agent IDE.
   Trang tự ghi: *«Phê duyệt này không chứng minh hạ tầng đã được dựng, đã chạy hay có lợi thế»*. Cấu hình và quota: `NOT_CHECKED`.
2. **Các công cụ coi QD là giấy duyệt.** Em soát trước khi ghi QD-104:
   - `doi_anh_chup_f19.py` nhận QD nhắc «FU-462»;
   - `kiem_qd100.qd_duyet` dò «FU-537» · «FU-523 khung».
   QD-104 không chứa ba chuỗi này. `so_qd104.py` có chốt chặn.
3. **Đường chính thức có nhắc Hermes không:**
   - 74 mô-đun chạy thật (tệp `.py` không tiền tố «_» trong `web/backend`) có 0 chỗ nhắc.
   - Bản nháp đầu của phép kiểm ghi tay danh sách tệp, có hai tên đoán `smart_ml.py` · `smart_ensemble.py` không tồn tại (RM-10). Phép kiểm khi đó lặng lẽ bỏ qua hai tên này.
   - Đã sửa: đếm thật mọi mô-đun, có sàn 60 tệp và 10 tệp bắt buộc.
4. **Sơ đồ phụ thuộc model** (tác tử con, `hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md`, 12 mục `CHUA_XAC_MINH`). Chính:
   - **Roster đọc từ mã:** 10 dòng `output_eligible: True` trong `model_registry.py`; combo-no-token chạy nhưng không bỏ phiếu.
   - **Thiếu tệp hay hỏng tệp khác nhau:**
     - thiếu tệp ML hoặc tệp 0 byte ⇒ phép kiểm 04:00 dừng cả lượt. MN và MT mất toàn bộ ML cả ngày, vì không có lượt chạy lại;
     - tệp hỏng nhưng còn dung lượng thì lọt phép kiểm, chỉ model đó lỗi.
   - **Học lại ghi thẳng lên tệp đang phục vụ, không nguyên tử:**
     - meta-learning cắt rỗng tệp trước khi ghi;
     - xgboost / random-forest ghi model → scaler → metrics thành ba lần rời;
     - lstm ghi đè từ những vòng học đầu.
   - **Thiếu scaler ở lượt chạy lại MB** ⇒ số không chuẩn hoá vẫn được ghi, không cảnh báo.
   - **8 chỗ «thiếu mà vẫn báo đủ»:**
     - (a) dòng AI rỗng được tính là đã ra số (`main.py:569-601`);
     - (b) bảng hoàn tất hằng ngày đếm bất kỳ dòng nào;
     - (c) `_record_draw_availability` ở MT/MB chỉ đếm AI;
     - (d) phiếu gộp thoái hoá vẫn được đếm đủ;
     - (e) mẫu số tự co theo cờ / roster;
     - (f) `_v11210_bao_thieu_model` chỉ chạy sau giờ xổ;
     - (g) `model_count` đếm sau cổng BT/WR;
     - (h) dòng ML cũ của MB được tính như mới khi lượt chạy lại lỗi.
   - **Em tự soát hai điểm trên mã trong kho:**
     - [scheduler.py:6805-6812](../../../web/backend/scheduler.py): `if not preflight['ok']: … return` — đúng là dừng cả lượt;
     - [lstm_model.py:216](../../../web/backend/lstm_model.py): `torch.save` vào `lstm_{region}.pt` mỗi lần mất mát kiểm định giảm — đúng là ghi đè tệp đang phục vụ ngay trong vòng học.
5. **Lịch Tết 2027** (tác tử con, `fu539/LICH_NGHI_TET_2027_TRA_CUU_20261215.md`):
   - **Ngày Tết:** mùng 1 = 06/02/2027. Tháng Chạp chỉ 29 ngày, nên 05/02 là 29 Chạp.
   - **Chưa thấy công bố** cho MB/MT/MN. Các bài «lịch nghỉ Tết 2027» tìm được đều là lịch công chức (04–10/02).
   - **Lệ các năm trước:** xskt.com.vn đăng tin «dự kiến» khoảng 9–10 tuần trước Tết (01/12/2024 · 30/11/2025), không có số văn bản gốc. Năm nay đã chậm hơn lệ đó ít nhất 2 tuần.
   - **MN:** Bộ Tài chính duyệt 88 kỳ vé Xuân 30/01 → 26/02/2027. Tác tử con suy ra là quay đủ mọi ngày; đây là suy luận, không phải lịch quay.
   - **Bảng ngày nghỉ MB trong mã** `MB_LOTTERY_HOLIDAYS` ([scheduler.py:72-105](../../../web/backend/scheduler.py)):
     - 2027 ghi 05–10/02 + 30/04 · 01/05 · 02/09; theo lệ thì 09/02 · 10/02 · 30/04 · 01/05 · 02/09 MB vẫn quay;
     - 2025–2026 cũng có 10 ngày ghi nghỉ mà MB vẫn xổ.
   - **Bảng chỉ để báo** — em đọc mã:
     - `is_lottery_day` luôn trả có xổ ([scheduler.py:150-164](../../../web/backend/scheduler.py)); ngày ghi sai chỉ đẻ một dòng nhật ký «có thể nghỉ» + cờ `holiday_advisory`;
     - không mất dữ liệu: DB đủ MB ở cả 10 ngày ghi sai.
   - **Nhãn ngày Tết trong khối ngữ cảnh V2:** `_v10781_context_pack_v2.py` gắn nhãn «xổ số vẫn quay bình thường» vào ngày Tết, sai với MB. Khối này chỉ được làn thử `_v10781_prompt_v2_lane.py` nạp (làn thử đã dừng, QD-086 C1). Dò 3 bản prompt thật 14/12: «V2-DAY-TRAITS» xuất hiện 0 lần ⇒ không vào prompt chính thức.
6. **Bộ đọc D7 đạt giả.** Điều kiện đạt cũ là «có dòng `CANH_BAO_LUOT_AI=` trong 8 dòng cuối nhật ký». Đọc lúc 18:50 thì cả 3 lượt đều «ĐẠT» theo cùng dòng của lượt 18:10. Ba tệp kết quả bản cũ được giữ làm bằng chứng (`d7/doc_tu_nhien_d7_20261215_{1653,1753,1810}_BAN_CU_out.txt`). Đây là cùng lỗi bộ đọc FU-539 đã sửa lúc 12:33.

## 4. Hướng xử lý và vì sao chọn

- **Ghi QD-104 ngay, không hỏi lại:**
  - anh đã chuyển xác nhận kèm lời «xem và xử lý tiếp»;
  - bài dán nói thẳng *«cần chuyển lại cho agent để tránh nó tiếp tục hiểu là anh chưa chốt hướng»*;
  - hỏi lại một việc đã nói là `§52_OWNER_REREMINDER`.
  Phạm vi chép **đúng** trang Notion, không rộng hơn. Phép máy chỉ soát được phía mã chính thức; hạ tầng Hermes thuộc phiên Hermes.
- **Sơ đồ phụ thuộc và lịch Tết giao tác tử con chạy song song:** cả hai chỉ đọc, đầu vào rõ, một tệp kết quả. Em tự soát lại khẳng định nặng nhất trước khi báo.
- **Không sửa gì trên máy chủ:**
  - lịch Tết thuộc đề xuất E2, còn chờ anh;
  - D3 / D4 còn chờ anh chọn;
  - đổi cơ chế đang chạy cần hồ sơ riêng (QD-104 c).
- **Sửa bộ đọc D7 ngay:** công cụ trên máy dev, chỉ đọc. Để nguyên thì ghi nhận «đã chạy tự nhiên» sai bằng chứng.
- **Nhường số V11369 cho phiên Hermes** (mục 7): hai tệp của phiên Hermes đã nằm ở đường dẫn V11369; phiên em có đủ nội dung để dựng lại ⇒ ít xáo trộn nhất.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | chép nguyên văn bài anh chuyển 18:52:23 | `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` |
| 2 | ghi QD-104 + một dòng sổ tương tác (append) | `chi_thi_1512/so_qd104.py` ⇒ `docs/OWNER_DECISION_LEDGER.json` · `docs/SO_TUONG_TAC_OWNER.md` |
| 3 | phép máy + thử chặn QD-104 | `chi_thi_1512/kiem_qd104.py` |
| 4 | nhắn phiên Hermes phạm vi QD-104 | (tin giữa hai phiên; phiên Hermes trả lời đã chép sang bản chép) |
| 5 | sơ đồ phụ thuộc model → FINAL (tác tử con) + em soát 2 điểm | `chi_thi_1512/hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` |
| 6 | tra lịch nghỉ Tết 2027 (tác tử con) + em đọc mã dùng bảng ngày nghỉ | `chi_thi_1512/fu539/LICH_NGHI_TET_2027_TRA_CUU_20261215.md` |
| 7 | sửa bộ đọc D7 (tìm đúng lần chạy của lượt; đọc trước giờ ⇒ «chưa tới giờ», không ghi tệp) + bộ thử 8 ca | `chi_thi_1512/d7/doc_tu_nhien_d7.py` · `d7/thu_doc_tu_nhien_d7.py` · `_out.txt` |
| 8 | đọc lại 3 lượt D7 tối nay bằng bộ đọc đã sửa; giữ 3 tệp bản cũ | `d7/doc_tu_nhien_d7_20261215_{1653,1753,1810}_out.txt` · `…_BAN_CU_out.txt` |
| 9 | bốn mặt + sổ theo dõi (FU-493) + bảng việc mở | `chi_thi_1512/ghi_tai_lieu_v11370.py` |

**Kết quả D7 tối nay** (bộ đọc đã sửa, đọc 18:53):

| lượt | lần chạy trong cửa sổ | dòng kết quả của lượt | Traceback |
|---|---|---|---|
| 16:53 | 1 (16:53:01) | `CANH_BAO_LUOT_AI=XONG MN=XONG MT=XONG` (MB chưa tới hạn) | 0 |
| 17:53 | 1 (17:53:01) | `CANH_BAO_LUOT_AI=XONG MN=XONG MT=XONG MB=XONG` | 0 |
| 18:10 | 1 (18:10:01) | `CANH_BAO_LUOT_AI=XONG MN=XONG MT=XONG MB=XONG` | 0 |

`system_alerts` không có dòng `AI_RUN_*` nào, tức không có cảnh báo giả. Dấu lượt AI chính thức hôm nay: 6 dòng, đủ RUNNING → SUCCESS cho cả 3 miền.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `kiem_qd104.py` | `KIEM_QD104=DAT` · K1 74 tệp soát, 0 vi phạm · K2 cổng `_v11208` SẠCH |
| `kiem_qd104.py --thu-chan` | `THU_CHAN_QD104=DAT (8/8)` — chèn import / chuỗi lệnh Hermes ⇒ trượt; chú thích ⇒ vẫn đạt; mất tệp bắt buộc / co dưới sàn ⇒ trượt |
| `d7/thu_doc_tu_nhien_d7.py` (chạy lại sau khi bỏ số hiệu khỏi chú thích) | `THU_DOC_D7=DAT (8/8)` — D1 (ca đạt giả cũ) nay trượt |
| `_v10920_decision_ledger.py` sau khi ghi QD-104 | không quyết định nào trôi · QD-104 🟢 khớp 1/1 · 1 phép không kết luận được (DB máy dev cũ, RM-01) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11370_20261215.md` sau khi chạy |

Phiếu cài: không áp dụng vì không cài gì lên máy chủ. Mọi phép đọc máy chủ đều mở DB `mode=ro` và chỉ đọc tệp nhật ký.

## 7. Vướng vấp

- **Tên tệp đoán trong phép kiểm QD-104** (RM-10). Nói ở mục 3.3; đã đổi sang đếm thật, có sàn.
- **Bộ đọc D7 đạt giả.** Nói ở mục 3.6. Ba tệp kết quả 18:50 của bản cũ được giữ nguyên tên `_BAN_CU_`, không xoá. Đây là cùng họ lỗi với bộ đọc FU-539
  sửa lúc 12:33 — lẽ ra phải rà cả họ ngay lúc đó (RM-07).
- **Va chạm số hiệu với phiên Hermes:**
  - cả hai phiên lấy V11369 từ `so_trong_tiep("V")` (phiên em 18:5x, phiên Hermes 19:18), vì cổng số hiệu chỉ thấy số đã ghi vào sáu nơi;
  - phiên em ghi `REPORT_V11369.md` (~19:21:4x) và `CONVERSATION_CONTEXT_V11369_20261215.md` (19:22:38); phiên Hermes ghi đè cả hai lúc 19:21:52 và 19:23:18;
  - không mất gì: em còn nguyên nội dung ⇒ dựng lại dưới V11370; hai tệp ở V11369 là của phiên Hermes;
  - lỗi phía em: em đã ghi trước chữ «V11369» vào chú thích hai tệp D7 trước khi cấp số (trái thói quen «không giữ trước số hiệu») — đã đổi sang gọi bằng
    tên, chạy lại bộ thử.
- **Thứ tự dòng sổ tương tác:** dòng 18:52:23 của phiên này nằm trước các dòng của phiên Hermes nối sau. Mỗi phiên chỉ stage dòng của mình; đã báo phiên Hermes.

## 8. Gỡ về

- QD-104: xoá mục khỏi sổ quyết định + `kiem_qd104.py`. Dòng sổ tương tác giữ lại (append-only).
- Bộ đọc D7: `git checkout` bản trước (`9ef9ee6`). Đây là công cụ máy dev, máy chủ không đổi.
- Hai hồ sơ tác tử con: chỉ là tài liệu, xoá tệp là xong.
- Không có gì trên máy chủ phải gỡ.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 lượt tự nhiên tối 15/12 (17:05 · 18:05 · 19:05 · 19:40 + cảnh báo) + đối chiếu thô | agent — bản kế tiếp sau lượt 19:45; lượt 04:40/04:45 sáng 16/12 | 16/12 |
| FU-539 tái hiện chạy đồng thời trên bản chép (QD-104 b) | agent (tác tử con đang chạy) | — |
| prompt: bảng từng câu trước / sau + nhãn không hợp lệ (QD-104 d) | agent (tác tử con đang chạy) · sau đó anh duyệt từng đợt | — |
| FU-493: anh chọn «D3 có · D4 bản chỉ báo có · D2 b» | **anh** | D3 trước 02:00 Chủ Nhật 20/12 |
| FU-493: 12 mục `CHUA_XAC_MINH` của sơ đồ (so sha mã máy chủ trước tiên) | agent | trước khi trình D2 / «chạy tiếp khi thiếu» |
| FU-539 E2 (cảnh báo đọc lịch nghỉ + sửa bảng 2027) · tra lại lịch Tết đầu 01/2027 và tuần 28/01 → 04/02 | **anh** quyết E2 · agent tra lại | trước 04/02/2027 |
| FU-496 anh xem 7 dòng trên trình duyệt + thử gỡ khi lỗi giữa chừng (QD-104 e) | **anh** xem · agent thử | 17/12 |
| Hermes: báo cáo «đã có / chưa có» phần hạ tầng (V11369 của phiên Hermes) · công cụ ghi của phiên Hermes nên dừng khi tệp đích đã tồn tại | phiên Hermes | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23). Lời duyệt Hermes «làm theo đề xuất của em đi em» là lời anh với TanPhatAI, do trang Notion và bài dán chuyển lại | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · Notion (chỉ đọc) |
| `CODE_DID` | 74 mô-đun chạy thật không nạp Hermes · phép kiểm 04:00 dừng cả lượt khi thiếu tệp ML · LSTM ghi đè tệp đang phục vụ trong vòng học · bảng ngày nghỉ MB chỉ để báo · bộ đọc D7 bản cũ lấy dòng của lượt khác | `kiem_qd104.py` · `scheduler.py:6805-6812` · `lstm_model.py:216` · `scheduler.py:150-164` · `d7/…_BAN_CU_out.txt` |
| `DOC_SAID` | bảng việc mở dòng FU-493: «⏳ 16:53 · 17:53 · 18:10 — agent đọc cùng lượt 18:50» · chú thích `scheduler.py:96` «Tết Đinh Mùi 2027: 05/02 - 10/02 (29 Chạp → Mùng 4)» | `BANG_VIEC_MO_20261215.md` · `scheduler.py` |

**Lệch phải báo:**
- `DOC_SAID` (chú thích bảng ngày nghỉ 2027) ≠ lệ đo được: MB nghỉ 29 Chạp → mùng 3, tức 4 ngày, không phải 6. Hậu quả chỉ là báo sai, không mất dữ liệu. Sửa nằm trong E2, chờ anh.
- `CODE_DID` (bộ đọc D7 bản cũ) đã có thể ghi «đã chạy tự nhiên» cho một lượt bằng dòng của lượt khác. Đã sửa. Đọc lại bằng bản mới thì cả 3 lượt có thật, nên kết luận cũ **đúng nhưng thiếu bằng chứng**; nay đã đủ.
- Về Hermes: V11366 / V11368 ghi câu duyệt trong bài dán chiều 15/12 *«không coi là quyết định»*. Lúc đó câu ấy đúng. Nay anh chuyển xác nhận ⇒ QD-104. Đây không phải rút lại số liệu.

TanPhatAI cần làm: (1) ghi V11370 vào «00 · Current Control»: **QD-104** đã vào sổ quyết định của kho (Hermes cô lập — phạm vi đúng trang Notion Hermes; QD-084 / QD-085 G1 vẫn giữ cho đường chính thức; phép máy `kiem_qd104.py`). Trang Notion Hermes có thể trỏ QD-104 thay cho «owner duyệt bằng lời»; (2) FU-493: ghi nhận sơ đồ phụ thuộc (tầng `CODE_READ`) — «bỏ một model hỏng rồi chạy tiếp» **chưa an toàn** với mã hiện nay (8 chỗ vẫn báo đủ); khuyến nghị D3 + D4 trước 20/12 giữ nguyên, câu chờ anh không đổi; (3) lịch Tết 2027 chưa công bố — không ghi lịch dự kiến như lịch chính thức; theo dõi tin đầu tháng 01/2027; (4) bộ đọc D7 đã sửa (đạt giả khi đọc sau giờ); (5) V11369 là bản của phiên bàn giao Hermes, V11370 là bản này — hai bản tách riêng. Không có code đi trước tài liệu trong bản này.
