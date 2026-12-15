# REPORT V11366 — FU-539 soát bốn mục + đầu vào thiếu · FU-493 thử D3/D4 trên bản chép · câu «model hỏng thì làm gì» viết lại · gói cập nhật Current Control

**Ngày:** 15/12/2026 (13:3x → 14:3x) · **Tầng:** `REPORT_PROVEN` (đo chỉ đọc trên DB máy chủ) + bản thử `CODE_PUSHED` vào thư mục phiên (CHƯA cài) ·
**không cài gì lên máy chủ** (không đổi mã đang phục vụ, không khởi động lại, không đổi dữ liệu; bản chép thử dựng trong thư mục tạm máy chủ rồi xoá) ·
**Căn cứ:** owner «Xem xử lý tiếp nha em» kèm hai bài phân tích dán vào (15/12 ~13:3x).

## 1. Tóm tắt

- **FU-539 — soát bốn mục anh chuyển + một mục đầu vào** (`chi_thi_1512/fu539/SOAT_FU539_BON_MUC_20261215.md`):
  1. **Nhánh V5.3 so tên đài thô:** không thấy ghi đè — nhánh này mới thêm đài đúng một ngày (28/03/2026, 5 tên, cả 5 đã quy chuẩn). Dữ liệu có **1 dòng trùng
     danh tính từ 21/08/2021** (MT «Đắc Nông» + «Đắk Nông»), có trước nhánh V5.3 — chỉ báo, không xoá (QD-102).
  2. **Nguồn trả trang sai ngày:** đã chặn từ V11342 — cả 3 nguồn × 3 miền so ngày in trên trang; lệch / không đọc được ⇒ bỏ nguồn đó lượt đó.
  3. **Vừa cào vừa bổ sung:** chiều thuận + hai lượt bổ sung chồng nhau đã chốt (ca thử JC). Chiều ngược chỉ xảy ra khi bấm «Chạy ngay» tay đúng lúc lượt bổ
     sung đang chạy; khoá UNIQUE chặn dòng đôi. Đề xuất E1 (tuỳ anh, em khuyên chưa làm).
  4. **Lịch nghỉ:** MB nghỉ đúng 4 ngày mỗi Tết, 7/7 năm (ngày trước mùng 1 → mùng 3); MN, MT chưa từng nghỉ Tết. Cảnh báo cào V11364 **không đọc lịch nghỉ**
     ⇒ **05–08/02/2027 MB sẽ báo «KHÔNG CÓ KẾT QUẢ» giả 4 ngày**. Lịch nghỉ có sẵn trong mã sai 10 ngày (ghi nghỉ nhưng MB vẫn xổ). Đề xuất **E2 — cần anh,
     hạn trước 04/02/2027**.
  5. **MB/MT dự đoán khi miền trước còn thiếu đài:** dấu vết đã có (`[UPSTREAM_COVERAGE]`); 494 lượt 12/04 → 14/12, **0 lượt thiếu**.
- **FU-493 — thử D3 + D4 (+ D1 thử nạp) trên bản chép** (`chi_thi_1512/hoc_lai/d3d4/THU_BAN_CHEP_D3D4_20261215.md`): dựng bản thử bộ học lại chụp thêm model
  SAU khi học (giữ 12 checkpoint = 6 tuần) + tệp mới kiểm sáng **chỉ báo** (so dấu vân tay 18 tệp + thử nạp đúng đường lượt sáng). 12 ca (11 ca mã mới + ca đối chứng C1c chạy mã cũ) đều ra như mong:
  mã cũ không có mốc sau học nên không bắt được model bị thay; mã mới bắt được model bị thay (6/18), tệp rác, tệp rỗng, và trả về đúng **model vừa học**.
  **Chưa cài** — chờ anh chọn. Câu nguyên tắc D2 viết lại theo hợp đồng roster (10 phiếu), sàn số phiếu (1 phiếu, nhãn «thiếu phiếu»), và cảnh báo.
- **Bộ đọc lượt tự nhiên FU-539** (`fu539/doc_tu_nhien_539d.py`): thêm xếp loại từng dòng nhật ký (đủ ngay / phải bổ sung / còn thiếu / lỗi / bỏ qua) + so số
  đã chốt với ảnh chụp sau hạn (`--chup`) + so tên đài với lịch — bộ thử 31/31. Lượt đọc tự nhiên đầu tiên 17:16 hôm nay (ghi ở version sau).
- **Gói cập nhật «00 · Current Control»** cho TanPhatAI (V11331 → V11365): `chi_thi_1512/goi_current_control/GOI_CAP_NHAT_CURRENT_CONTROL_20261215.md` —
  11 chủ đề, tách lời owner khỏi lời agent, không mục nào gọi «FINAL». Notion chỉ đọc; agent không ghi.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~13:3x (giờ ước — tin IDE không mang giờ) | «Xem xử lý tiếp nha em» | YÊU_CẦU |

Kèm theo là **hai bài phân tích dán vào** (không phải lời owner gõ — là tài liệu anh chuyển; em làm theo phần anh bảo «xem xử lý tiếp»):
- **Bài 1** nhận xét V11363–V11365, nêu 6 chỉ thị: (1) Lottery là phạm vi chính, tệp / job / DB dùng chung phải khai và qua cổng, soát nội dung đã stage trước
  mỗi commit · (2) FU-539 báo từng lượt tự nhiên bằng nhật ký + dữ liệu + cảnh báo, phân biệt đủ ngay / phải bổ sung / còn thiếu / lỗi, chứng minh số đã chốt
  không đổi, soát nhánh tên đài thô · lịch nghỉ · nguồn sai ngày · vừa cào vừa bổ sung, không lấy PASS của bộ đọc làm bằng chứng duy nhất · (3) prompt giữ
  nguyên runtime, phê bình tệp 21 chỗ · (4) học lại: chuẩn bị lưu model sau học, kiểm dấu vân tay, thử nạp và trả về trên bản chép; trình phương án model
  hỏng bằng lời thường; không tự đổi nguyên tắc · (5) giao diện: so ảnh đã duyệt, xem trình duyệt admin, thử gỡ từng đợt trên bản chép · (6) gói cập nhật
  Current Control V11331 → V11365, tách quyết định owner khỏi lời báo cáo, không gọi FINAL.
- **Bài 2** nói lại về Hermes: Hermes là hạ tầng thử nghiệm mới **của Lottery** (tự học hằng ngày, so dự đoán với hệ hiện tại), và nêu chỗ vênh với QD-084 /
  QD-085 G1 (đóng mục tiêu nâng tỉ lệ trúng). Bài đề xuất anh trả lời «Duyệt gói tài liệu và thử nghiệm Hermes; thay hệ chính thức trình anh riêng.» —
  **anh chưa nói câu đó**; «xem xử lý tiếp» không phải giấy duyệt QD. Em không coi là đã duyệt (xem mục 9).

Bản này làm chỉ thị (2) phần soát tĩnh, (4) và (6). Chỉ thị (2) phần lượt tự nhiên đọc tối nay; (3), (5) và câu Hermes ở version sau.

## 3. Đào bới / phát hiện

### 3.1 Nhánh V5.3 so tên đài thô (`fu539/soat_ten_dai_v53.py`, DB máy chủ chỉ đọc)
16.081 dòng 01/01/2020 → 14/12/2026. P1 tên chưa quy chuẩn: 1 dòng (MT «Đắc Nông»). P2 trùng danh tính: 1 ngày-miền (21/08/2021 MT). P3 nhánh V5.3 đã thêm
đài: chỉ 28/03/2026, 5 tên, 0 tên chưa quy chuẩn ⇒ `GHI_DE_V53=KHONG_THAY_DAU_HIEU` · `TRUNG_DANH_TINH_TRONG_DU_LIEU=1 ngày-miền (2021-08-21 MT)`.

### 3.2 Nguồn sai ngày (đọc mã)
`scraper._ngay_trang` + `_bo_nguon_ngay` ở cả minhngoc · xskt · xsdp, ba miền; lượt bổ sung dùng đúng `scrape_region`. Bộ thử V11342 32/32 (có ca thật trang xskt
«8/12» chứa bảng «01/09»). Không thấy kẽ hở còn lại.

### 3.3 Vừa cào vừa bổ sung (đọc mã + bộ thử V11364 ca JC)
Ba đường gọi job cào chính: lịch 16:30 · 17:30 · 18:30 · lượt bù khi khởi động (chỉ khi miền chưa có dòng nào, lúc dịch vụ vừa lên) · «Chạy ngay» tay (cấm sau khi
miền đã dò). Chỉ đường cuối trùng được với lượt bổ sung đang chạy.

### 3.4 Lịch nghỉ (`fu539/do_ngay_nghi_lich_su.py`, DB máy chủ chỉ đọc)
MN 29 ngày vắng · MT 29 · MB 50 — toàn bộ là đợt dịch 04/2020, 07–08/2021 và **MB Tết 4 ngày × 7 năm**. `MB_LOTTERY_HOLIDAYS` (chỉ tham khảo, không chặn) có
2025–2027; 10 ngày trong đó MB vẫn xổ: 2025-02-01 · 2025-02-02 · 2025-04-07 · 2025-04-30 · 2025-05-01 · 2025-09-02 · 2026-04-26 · 2026-04-30 · 2026-05-01 ·
2026-09-02. `_v20261215_canh_bao_cao.py` không đọc lịch nghỉ (đọc mã).

### 3.5 Đầu vào thiếu (`fu539/do_dau_vao_thieu.py`, DB máy chủ chỉ đọc)
494 dấu `[UPSTREAM_COVERAGE]` 12/04 → 14/12/2026 (một dấu MT + một dấu MB mỗi ngày), 0 dấu thiếu.

### 3.6 Học lại — thử D3/D4 trên bản chép (`hoc_lai/d3d4/`)
- Bản chép thư mục tạm máy chủ: mã `web/backend` · `data/models` · 2 checkpoint mới nhất · DB mới chỉ có lược đồ 3 bảng (không chép dòng nào). Lớp chặn audit
  hook: 0 lần chặn.
- Tệp bộ học lại đang phục vụ khớp bản trong kho (`aaa22a642f70d93b`, bỏ CR). 6 checkpoint hiện có 298 MB; đĩa 39 GB, trống 19 GB.
- Kết quả 12 ca (11 ca mã mới + ca đối chứng C1c): xem biên bản §2. Đáng nhớ: **C0 — model đang phục vụ không khớp trọn checkpoint nào** (khẳng định lại số đo 15/12: model học 13/12 không có
  bản thứ hai). Lượt kiểm đầu 9,7 giây (nạp thư viện lần đầu), các lượt sau 1,2–1,4 giây — trả lời ô «chưa đo» của D1.
- Đã đọc mã thêm: trang dự đoán vẫn ra bộ số chính thức khi còn ≥ 1 phiếu, gắn nhãn «thiếu phiếu» (quy tắc V11136, `main.py` khối `publish_gate`) ⇒ «số
  phiếu tối thiểu» hiện là 1.

### 3.7 Gói Current Control
Tác tử nền soạn, chỉ đọc (Notion chỉ đọc, không commit). Trang Notion lúc ~14:05 vẫn ghi «đối chiếu bổ sung đến V11331»; Notion ghi sửa lần cuối 15/12 14:03:41
— không rõ ai sửa phần nào (gói ghi ở mục «chỗ không chắc»). Em soát: không chữ «FINAL» làm trạng thái, không địa chỉ / tên máy / đường dẫn máy chủ.

## 4. Hướng xử lý và vì sao chọn

- **Học lại: dựng + thử, KHÔNG cài.** D1–D8 anh chưa chọn; QD-102 cho dựng và thử trên bản chép. Bản kiểm sáng làm dạng **chỉ báo** (tệp đứng riêng, cron) để
  **không đổi nguyên tắc** «model hỏng thì làm gì» — đúng chỉ thị (4) «không tự đổi nguyên tắc»; nâng lên «chặn đúng model hỏng» chỉ khi anh chọn D2 (b).
- **Học giả trong bản chép** (chép model checkpoint cũ đè lên) thay vì học thật: học thật tốn ~3 phút CPU + LSTM giữa ngày, gần hạn MN 15:45. Học giả đủ để thử
  đường chụp / so / trả về; không nói gì về chất lượng học. Học thật trên bản chép làm được sau 20:30 nếu anh muốn trước khi cài.
- **FU-539: đo + đề xuất, không sửa.** E1 (chốt chiều ngược) lợi ích thấp và phải khởi động lại ⇒ khuyên chưa làm. E2 (lịch nghỉ cho cảnh báo) đổi hành vi
  cảnh báo ⇒ cần anh; có hạn thật (Tết 2027). Dòng trùng 2021 ⇒ chỉ báo (QD-102 cấm ghi đè dữ liệu).
- **Tách hai kết luận trong phép soát tên đài** (lần chạy đầu in một cờ gộp «CO_DAU_HIEU» do dòng 2021): RM-09 — cờ gộp đọc như nhánh V5.3 có lỗi, sai sự thật.

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `chi_thi_1512/fu539/SOAT_FU539_BON_MUC_20261215.md` | biên bản soát bốn mục + E1/E2/E3 |
| `chi_thi_1512/fu539/doc_tu_nhien_539d.py` · `thu_doc_tu_nhien_539d.py` · `thu_doc_tu_nhien_539d_v11366_out.txt` · `chup_final_20261215_1408.json` | bộ đọc lượt tự nhiên: xếp loại · so ảnh chụp số chốt (`--chup`) · so tên đài với lịch; bộ thử 31/31; ảnh chụp thử 14:08 (trước hạn, không dùng để kết luận) |
| `chi_thi_1512/hoc_lai/d3d4/staging/_v10646_retrain_guard.py` | bản thử D3 (chụp sau học · giữ 12) — chưa cài |
| `chi_thi_1512/hoc_lai/d3d4/staging/_v20261215_van_tay_model.py` | bản thử D4 + D1 chỉ báo — chưa cài |
| `chi_thi_1512/hoc_lai/d3d4/THU_BAN_CHEP_D3D4_20261215.md` | biên bản + câu hỏi D2 viết lại bằng lời thường |
| `chi_thi_1512/goi_current_control/GOI_CAP_NHAT_CURRENT_CONTROL_20261215.md` | gói cập nhật Current Control cho TanPhatAI |
| `chi_thi_1512/ghi_tai_lieu_v11366.py` | bốn mặt + khối sổ theo dõi FU-539 · FU-493 + một dòng sổ tương tác |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `fu539/thu_doc_tu_nhien_539d.py` (bộ đọc mở rộng) | 31/31 (`THU_DOC_TU_NHIEN_539D=DAT`) |
| thử D3/D4 trên bản chép, 12 ca | 12/12 đúng mong đợi (11 ca mã mới + ca đối chứng C1c); mã cũ (C1c) không tạo mốc sau học ⇒ không bắt được model bị thay (RM-15: đạt trên mã mới, trượt trên mã cũ) |
| lớp chặn bản chép | 0 lần chặn ghi ngoài / mạng / tiến trình con; bản chép đã xoá (`DA_XOA`, còn 0 thư mục) |
| ba phép đo FU-539 | chỉ đọc (`mode=ro`); tệp `_out.txt` kèm |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `_v10920` · cổng báo cáo ① ② · `_v11085` · `_v11088` | điền ở `CONVERSATION_CONTEXT_V11366_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Phân loại sai dấu đầu vào (đã sửa trước khi ghi):** lần đo đầu kể 247/494 dấu là «thiếu» vì dấu MB ghi kiểu «3/3=OK,D2=OK», khác kiểu MT «COMPLETE D2=OK».
  Sửa phép phân loại theo dấu ✅/⚠️ + từ khoá thiếu ⇒ 0/494. Đúng loại lỗi RM-09 (khớp một chuỗi thay vì đọc ngữ cảnh).
- **Cờ gộp trong phép soát tên đài:** in «CO_DAU_HIEU» vì dòng 2021 ⇒ tách hai dòng kết luận.
- **Tệp bộ học lại xuống dòng kiểu Windows:** lần dựng bản thử đầu vấp vì chuỗi so không khớp CRLF ⇒ giữ đúng kiểu xuống dòng gốc; mã băm so với máy chủ tính
  sau khi bỏ CR.
- **Ghi đè tệp bằng chứng đã commit** (`thu_doc_tu_nhien_539d_out.txt` của V11364) khi chạy lại bộ thử ⇒ trả lại từ git; đầu ra mới mang tên `_v11366_out`.
- **Ca S5 trong bộ thử đọc** đặt sai mốc (17:00 vẫn hợp lệ cho MN) ⇒ sửa ca (15:40 / 17:30 / 18:30), không sửa mã đọc.
- **Bộ lọc công khai che nguyên dòng có một số từ khoá** ⇒ biên bản gọi «thử trên bản chép»; tệp `dien_tap_d3d4_out.txt` (dòng đầu sinh trước khi đổi chữ) chỉ để kho riêng.

## 8. Gỡ về

Không cài gì lên máy chủ ⇒ không có gì để gỡ trên máy chủ. Bản chép tạm đã xoá. Trong kho: xoá các tệp liệt kê ở mục 5 (không tệp nào được mã đang phục vụ
nạp). Bốn mặt tài liệu chỉ thêm khối mới (prepend / append), không sửa khối cũ.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| đọc lượt tự nhiên FU-539: 17:16 · 18:16 · 19:16 · 19:51 hôm nay · 04:51 ngày 16/12 + cào tự nhiên 18:50 + D7 16:53 · 17:53 · 18:10; ảnh chụp số chốt 15:50 · 17:00 · 18:00 | agent, chờ giờ | 16/12 |
| **FU-493: anh chọn D3 · D4 bản chỉ báo · D2** (dòng gọn ở biên bản §3) | **anh** | D3 trước **02:00 Chủ Nhật 20/12** |
| FU-539 **E2** lịch nghỉ Tết cho cảnh báo cào + sửa lịch tham khảo 2027 | **anh** | trước 04/02/2027 |
| FU-539 E1 (chốt chiều ngược khi «Chạy ngay») · E3 (câu đầu vào thiếu trong cảnh báo) | anh, tuỳ chọn — em khuyên chưa làm | — |
| dòng trùng 21/08/2021 MT | cần mã QD riêng nếu muốn dọn (QD-102 cấm ghi đè) | — |
| phê bình tệp 21 chỗ lệch prompt (chỉ thị 3) — runtime giữ nguyên | agent, version sau | — |
| câu Hermes: QD-084 / QD-085 G1 vênh hướng «Hermes tự học, so dự đoán» — trình anh câu hỏi + nhắn phiên Hermes đánh dấu chỗ vênh | agent soạn, **anh quyết** | — |
| giao diện FU-496: thử gỡ từng đợt trên bản chép (chỉ thị 5) · anh xem trên trình duyệt | agent · anh | 17/12 |
| chú thích `_v11184_retrain_an_toan.py` dòng 22–23 · 262 (câu «tự động gỡ về» đã rút lại RL-080) sửa cùng lần cài D3/D4 | agent, lúc cài | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem xử lý tiếp nha em» (15/12 ~13:3x, giờ ước) — kèm hai bài phân tích dán vào; bài 2 đề xuất câu duyệt Hermes mà **anh chưa nói** | sổ tương tác dòng V11366 |
| `CODE_DID` | cảnh báo cào không đọc lịch nghỉ; job cào chính không xem khoá lượt bổ sung; bộ học lại chỉ chụp TRƯỚC khi học; kiểm sáng chỉ xem «có và khác rỗng»; trang dự đoán ra số khi ≥ 1 phiếu | `_v20261215_canh_bao_cao.py` `phan_xet` · `scheduler.py` `_sync_auto_update` · `_v10646_retrain_guard.py` `_retrain` · `scheduler.py` `_preflight_check_model_artifacts` · `main.py` khối `publish_gate` (V11136) |
| `DOC_SAID` | chú thích `scheduler.py` «MN và MT chạy quanh năm, KHÔNG nghỉ Tết» — **khớp** số đo; `MB_LOTTERY_HOLIDAYS` ghi 30/4 · 1/5 · 2/9 · Giỗ Tổ là ngày nghỉ — **lệch** số đo (MB vẫn xổ 10/10 ngày đó) | `scheduler.py` khối HOLIDAY ADVISORY · `fu539/do_ngay_nghi_lich_su_out.txt` |

**Lệch phải báo:** `DOC_SAID` ≠ `CODE_DID`/dữ liệu ở lịch nghỉ tham khảo (10 ngày) — không gây hại hôm nay vì lịch chỉ để tham khảo, nhưng **không được** dùng nó cho
cảnh báo (sẽ giấu cảnh báo thật ngày 30/4 · 1/5 · 2/9). Đã đưa vào E2.

TanPhatAI cần làm: (1) dùng gói `chi_thi_1512/goi_current_control/GOI_CAP_NHAT_CURRENT_CONTROL_20261215.md` để cập nhật trang «00 · Current Control» từ V11331 lên V11365, rồi thêm V11366 theo báo cáo này (tầng `REPORT_PROVEN` + bản thử chưa cài) — không ghi «FINAL»; (2) ghi FU-493 đang chờ anh chọn **D3 · D4 bản chỉ báo · D2** (D3 trước 02:00 Chủ Nhật 20/12), bản thử đã sẵn trong `hoc_lai/d3d4/staging/`; (3) ghi FU-539 có đề xuất **E2 lịch nghỉ Tết cho cảnh báo cào, hạn trước 04/02/2027**, và lịch nghỉ tham khảo trong mã sai 10 ngày; (4) câu duyệt Hermes trong bài phân tích thứ hai **chưa phải lời owner** — chưa ghi là đã duyệt; (5) không có code đi trước tài liệu ở bản này (không cài gì).
