# Tổng kết toàn bộ hệ thống dự đoán xổ số — 18/01 → 29/11/2026 (bản 30/11/2026 · số hiệu dự kiến — cấp qua `_v11044_cong_so_hieu.py` khi đóng bản)

> **Bài này trả lời** các lời anh hỏi ngày 29/11 (nguyên văn ở bảng cuối phần mở đầu). **Biên tập:** 30/11/2026, từ ~01:35 giờ VN; **sửa lần 1 theo 4 người kiểm:** 30/11 ~02:45 (nhật ký `so_sua_lan1.md`).
> **Chỉ đọc** hai kho; bài này chỉ được ghi vào thư mục tổng kết tạm (`scratchpad\tong_ket\bao_cao_cuoi\`), chưa công bố.
> **Anh đọc nhanh:** đọc bản tóm tắt `TOM_TAT_CHO_OWNER_20261130.md`, hoặc nhảy thẳng tới **Phần 0** (bảng "đã thử bao nhiêu" + 11 câu trả lời). Phần "Khởi đầu" ngay dưới chỉ là phạm vi, cách làm, tầng bằng chứng và bảng thuật ngữ.

## Khởi đầu — phạm vi · cách làm · tầng bằng chứng · cách đọc

### Phạm vi

- **Thời gian:** toàn bộ kỳ vận hành 18/01 → 29/11/2026 (10 tháng 11 ngày), chia 10 giai đoạn GĐ01 → GĐ10.
- **Nội dung:** 13 chương — dòng thời gian · phương pháp chọn số · prompt · quy luật soi cầu · model · học tập/retrain · tiêu chí/cơ chế/cổng ·
  lane thử và `/choi` · tiền và chi phí · bộ máy đo lường · Notion · độ phức tạp · tranh luận và bài học quy trình. Sau đó: đánh giá tổng hợp,
  thiết kế hệ final, việc còn treo.
- **Không có trong bài:** đề xuất thử nghiệm, model hay luật mới nhằm nâng tỉ lệ trúng. Mục tiêu này đã đóng từ 29/11 (QD-085 G1).

### Cách làm

- **Chỉ đọc**, không đo gì mới ở bước biên tập. Nguồn: kho riêng `e:\Lottery_AI_Test` (975 phiên bản trong CHANGELOG · 1.191 commit dòng chính tại
  `d87baf6`) · kho công khai `e:\Lottery_AI_Notion_Reports` (725 commit nhánh chính tại `fd53279`) · Notion chỉ đọc (≥ 76 trang đã mở, §57.1) ·
  DB production chỉ qua **đọc chỉ-đọc** (`mode=ro` + `PRAGMA query_only=1`): ảnh chụp 29/11 trong khoảng 19:25 → 20:34 · đọc thẳng DB máy chủ
  23:21–23:23 (BT SWAP, 5 ngày sau nạp tiền) · ảnh chụp 23:57 (số đếm của Phần III: DB 1.115,1 MB, crontab, 4 bảng khoá) · lượt cài G2a 22:49 đọc lại
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  2.414 tin nhắn phía người dùng trên Cursor (ít nhất 251 không phải lời anh: 191 bản agent cha giao việc cho agent con · 60 tin hệ thống
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Số dòng `CHANGELOG.md:n` trong bài tính theo commit `d87baf6`** (trừ chỗ ghi rõ `@a385d79` — HEAD hiện tại, lệch ~111–137 dòng vì có mục mới chèn đầu tệp).
- **92 lượt agent chỉ đọc trong 9 workflow** (29/11 sau lời anh 19:18 → 30/11 ~01:33; đếm dòng `started` trong journal, 91 lượt trả kết quả): kiểm kê 13 lĩnh vực,
  quét 10 giai đoạn, phản biện độc lập và soát sót (29 lượt) · 3 người soát độ đủ + 15 tệp bù chỗ sót + 3 bản thiết kế hệ final + 2 giám khảo + 1 bản tổng
  hợp (24) · ghép 13 phụ lục, hai lượt (26) · rút gọn 13 chương (13) — cộng bước biên tập này.
- **Không** ghi DB, không deploy, không restart, không sửa crontab, không gọi API trả tiền, không ghi Notion.
- **Hai nơi ghi khác nhau ⇒ dùng giá trị trong `bu\mau_thuan_so.md`** (24 mâu thuẫn chính + 23 phụ đã giải) và ghi rõ. Bảng số chuẩn: Phụ lục A.

### Tầng bằng chứng (RM-12 — mỗi câu ghi đúng tầng, cấm tự nâng)

| loại câu | tầng | căn cứ |
|---|---|---|
| số đếm · tỉ lệ · z · tiền theo thước | `REPORT_PROVEN` | đo lại trên ảnh chụp chỉ-đọc hoặc dữ liệu đã lưu, có script tái lập (RM-11) |
| **G2a** — dừng 15 script / 23 dòng cron, vá `_v10647`, cài G6 | **`DEPLOYED`** (29/11 22:49:04) | lượt cài **đã đọc lại crontab từ máy chủ, khớp từng byte**: 73 → 52 dòng chạy · md5 `2c6d55d7` → `261cbbdb` · 23 dòng thêm tiền tố · +3 dòng G6 · `_v10647` 13/13 OK · `_v10900` 26 phép, lệch 1 (C25 — đã lệch từ lượt 18:05 trước G2a) · PID dịch vụ không đổi · `/api/health` 200 — `docs/g2_20261129/g2a_cai_20261129.json` và `g2a_cai_20261129_dau_ra.txt` |
| G2a **"đã dừng hẳn"** | `RUNTIME_PROVEN` — **CHƯA** | chờ kiểm sống **sau 22:46 ngày 30/11** (12/15 script có lượt chạy trong 19:05–22:45 nên kiểm buổi sáng chưa đủ): log 15 job không có dòng mới · `_v10647` 13/13 · `_v10900` 18:05 không lệch mới · sổ quyết định 0 TRÔI — FU-469 (`DEPLOYED_PENDING_LIVE_VERIFY`), việc F01 |
| mọi thứ ở Phần III và Phần IV | **ĐỀ XUẤT** | chưa làm gì trên hệ |
| câu về mã | `CODE_DID` trên mã local | chưa đối chiếu bản trên máy chủ, trừ chỗ ghi khác (RM-13) |
| số chỉ trích lại từ CHANGELOG, báo cáo cũ, sổ quyết định, sổ rút lại, số Notion chép lại | `DOC_SAID` | chép đúng chỗ gốc nhưng **không đo lại** ở bước này; số Notion phần lớn không tái lập được (chương 11) |
| sổ ví tiền thật, lời anh | `OWNER_SAID` | nguyên văn + giờ; sổ ví 14 ngày là số anh tự ghi |
| đếm tranh luận / lời than theo nhãn | — (không phải phép đo) | đếm theo nhãn tay trên các tệp giai đoạn (RM-09) |

*Nói thường:* `REPORT_PROVEN` = đã đo lại trên dữ liệu thật, có script làm lại được · `DEPLOYED` = đã cài lên máy chủ và đọc lại thấy khớp, **chưa** kiểm lúc chạy · `RUNTIME_PROVEN` = đã thấy chạy đúng trên máy chủ thật · `CODE_PUSHED` = mã đã đẩy lên kho git, chưa chắc đã chạy trên máy chủ · `CODE_DID` = điều mã làm (đọc mã) · `DOC_SAID` = điều tài liệu ghi · `OWNER_SAID` = lời anh nói. **Phần lớn** số trong bài là `REPORT_PROVEN`; chỗ nào chỉ trích tài liệu thì ghi `DOC_SAID` tại chỗ.

### Cách đọc

- **Phần 0** (~3.900 từ ≈ 7 trang A4 — dài hơn bản trước vì đã thêm các ý anh hỏi mà bản trước bỏ trống; đọc nhanh thì chỉ cần bảng 0.1 + câu in đậm đầu mỗi mục 0.2, hoặc đọc bản tóm tắt ~4 trang): bảng "đã thử bao nhiêu" + trả lời thẳng 11 câu — đọc xong là đủ để quyết. **Phần I:** 13 chương; mỗi chương có
  *Trả lời ngắn · Con số chính · Đã thử những gì · Đánh giá · Điều anh cần nhớ*. **Phần II:** đánh giá tổng hợp. **Phần III:** hệ final.
  **Phần IV:** việc còn treo, chỗ chưa kiểm được, đề xuất rút lại mới. **Phụ lục A:** số dùng ở nhiều chương — một giá trị chuẩn + nguồn.
  **Phụ lục B:** danh mục tệp chi tiết.
- Câu "*Chi tiết đầy đủ … Phụ lục mNN (tệp mNN.md)*" ở cuối mỗi chương trỏ tới tệp `muc2\mNN.md` — bản đầy đủ, không bỏ sót mục nào.
- **Thuật ngữ dùng xuyên bài:** *bạch thủ* = đánh 1 số · *song thủ / lô 2 số* = 2 số · *nền* = tỉ lệ trúng nếu chọn ngẫu nhiên · *z* = độ lệch so với
  ngẫu nhiên, \|z\| dưới 2 coi như may rủi · *p* = khả năng kết quả chỉ do may · *"may nhất trong K"* = so K cách cùng lúc thì cách đẹp nhất vẫn có
  thể chỉ là may · *cửa sổ chọn* = những ngày đã dùng để chọn ra cách, số đo trong đó **không phải bằng chứng** · *đo tiến / ngoài mẫu* = đo trên ngày
  chưa dùng để chọn · *thước tiền* = tiền giả định "nếu luôn đánh 50 điểm/số/đài", **không phải tiền anh đã đặt** · *vòng quay* = tổng tiền đặt giả
  định · *nháy* = số lần một số về trong một đài · *"chưa được phép kết luận"* = mẫu quá nhỏ để nói gì · *n cần* = số ngày phải đo mới đủ sức thấy
  một mức chênh · *official* = số chính thức `/du-doan` · *lane / shadow* = luồng thử chạy song song · *ngày-miền* = một miền trong một ngày ·
  *tr* = triệu đồng · *điểm* = điểm phần trăm.
- **Thuật ngữ thêm (dùng ở Phần 0 trước khi chương nào giải thích):** *bundle* = bộ số official ra mỗi ngày · *FINAL* = giờ mọi số phải xong (MN 15:45 ·
  MT 16:58 · MB 17:58) · *roster* = danh sách model được gọi và bỏ phiếu mỗi miền (QD-080) · *registry* = danh sách model đăng ký trong mã ·
  *BT SWAP* = nhánh mã tự đổi số #1 (bạch thủ) của model khi nhiều model trùng số (124 lần, 24/04 → 07/09) · *cron / crontab* = lịch chạy tự động
  của máy chủ / tệp ghi lịch đó · *job* = việc hẹn giờ chạy bên trong dịch vụ · *trace* = sổ ghi từng lượt gọi AI (không lưu chữ prompt) ·
  *token* = đơn vị hãng AI tính tiền · *OpenRouter* = cổng gọi nhiều hãng AI qua một tài khoản · *gói GỌN (QD-085)*: *G2a* = bước 1 dừng máy thử nghiệm
  chạy bằng cron (15 script / 23 dòng — đã cài 29/11) · *G3a* = ngưng nạp tiền API · *G3b* = chỉ chạy model miễn phí (đề xuất, chưa chạy khô) ·
  *G4* = bước 2 dừng nốt máy thử nghiệm + làm trang `/choi` trung thực (đề xuất 07/12) · *G5* = tiền cược anh tự quyết · *G6* = bản tin tháng + kiểm nguồn
  năm · *chạy khô* = chạy thử trên bản sao, không đụng hệ thật · *hook* = đoạn mã tự chạy khi agent mở phiên hoặc commit · *AUC* = thước 0–1 model
  học máy tự chấm (0,5 = bốc thăm) · *lift* = tỉ lệ trúng chia cho nền · *sức mạnh* = nếu lợi thế có thật, phép đo đủ hạn sẽ bắt được bao nhiêu phần
  trăm số lần · *α* = mức báo nhầm chấp nhận (0,05 = 5%) · *Bonferroni / Šidák* = cách hiệu chỉnh khi thử nhiều ô cùng lúc (Bonferroni: nhân p với số
  ô) · *McNemar* = phép so hai cách trên cùng các ngày, chỉ đếm ngày hai cách cho kết quả khác nhau · *χ²* = phép kiểm phân bố có đều không ·
  *Spearman* = tương quan thứ hạng (−1 … +1; gần 0 = thứ hạng không giữ) · `MAY_RUI` = nhãn phán quyết "không phân biệt được với may rủi" ·
  *doctrine* = khối "luật kinh nghiệm" viết sẵn bơm vào prompt (vd MB EXPERT DOCTRINE) · *RULES-FIRST* = khối prompt ép model chọn trong danh sách số
  do luật tính sẵn (18/07 → 07/08) · *V81* = bản prompt chuyên miền tháng 5 · *MDE* — hai nghĩa: ở chương 6 là bảng `model_daily_eval` (sổ chấm bạch
  thủ từng model, bài viết thẳng tên bảng); ở III.8 là *mức chênh nhỏ nhất cần thấy* khi đăng ký thử nghiệm.
- **Quy ước chữ:** «…» chỉ dùng cho **nguyên văn lời anh** (kèm giờ). Chữ của agent, của tài liệu, của mã đặt trong "…" hoặc `…`.

### Lời anh mà bài này trả lời (nguyên văn + giờ — `docs/SO_TUONG_TAC_OWNER.md:737-748`)

| giờ 29/11 | nguyên văn | trả lời ở |
|---|---|---|
| ~11:28 | «kiểm tra phân tích đánh giá tiếp các ngày qua sau khi add tiền vào bô sung model. Và phân tích tổng quan , toàn lực hơn nữa đề xuất xử lý mạnh mẻ tinh gọn chuẩn xác hơn nữa . hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh» | Phần 0 câu 11 (các ngày sau nạp tiền), câu 7 (lời/lỗ, theo tháng) · chương 5, 9 · Phần III |
| ~12:06 | «Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em» (⇒ QD-085) | Phần III (G2a đã cài; G3–G6) |
| ~12:39 *(sổ ghi ~12:35)* | «Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?» | Phần 0 câu 2, 6 · chương 8 · Phần IV (a) Câu 1 |
| ~13:17 | «khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em» | cả bài |
| ~13:26 | «ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em» | cả bài (đẩy kho công khai là việc của phiên chính) |
| ~18:53 | «Xong hết chưa tới đâu rồi sao im lặng vậy? hôm nay dự đoán ra sao ?» | Phần 0 câu 11 (kết quả 29/11 — agent đã trả lời trong chat lúc 19:07, sổ dòng 743) · Phần III: F08 điểm đọc · câu 11 tin nhắn |
| ~19:10 | «ủa em đang làm gì ? mục tiêu cuối cùng là xử lý cái gì? cho một hệ đo lường khá lâu đốt token , đôt thời gian , v.v...» | Phần 0 câu 8, 9 · Phần II.3 · Phần III |
| ~19:18 *(sổ ghi ~19:15)* | «Trong suốt quá trình vận hành hệ thống từ lúc cài đặt đến nay, đã thử bao nhiu phương pháp, prompt, cơ chế, quy luật soi cầu  v.v... tất tần tật , tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v... em cần kiểm tra phân tích cặn kẻ cụ thể chi tiết và viết bài bảng lại thật chi tiết đầu đủ  không bỏ sót điểm này. ⏎ Sau đó phân tích đánh giá và đề xuất điều chỉnh , fix như thế nào phương án gì để ra một hệ thống final cuối cùng đây . Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .» | Phần 0 · Phần I · Phần II · Phần III |
| ~19:23 | «Một số tiêu chí, cơ chế, học tập retrain mà anh không thể nhớ nổi nữa em cần tìm hiểu thêm , đọc thêm tài liệu notion liên quan , làm sao để rà soát lại toàn bộ từng ngóc nghách , không bỏ sót điểm nào để tổng kết toàn bộ , toàn lực hơn , cấm làm bừa làm cẩu thả nha em . hệ thống đã quá cũ kỹ rất rất nhiều thông tin cần xem xét đó em .» | chương 6, 7, 11, 12 · Phần IV (c) |
| 19:32 *(19:31:49; sổ ghi ~19:40 rồi đính chính nhầm ~19:28)* | «Còn nữa em sao em lại cứ thụ động vậy em? các luận điệm , các yêu cầu điều chỉnh code fix , test , thử nghiệm, các kế hoạch, lịch mà trước đây anh và em cùng nhau nghiên cứu và xử lý ở từng giai đoạn thực nghiện , chạy thử landtesst cấc thứ nữa em sao em lại bỏ qua chỗ này?» | chương 1, 8, 10 (test, thử nghiệm), 13 · Phần 0.1 dòng 8–14 · Phần II.4 |

*Giờ 19:23 (19:22:46) và 19:32 (19:31:49) là giờ máy trong bản chép phiên; dòng đính chính `SO_TUONG_TAC_OWNER.md:748` ghi «~19:28» là SAI — đã thêm dòng đính chính mới 30/11 (hai dòng gốc ghi ước "~19:30" / "~19:40"). Giờ 12:39 và 19:18 là **giờ máy lúc anh
gửi** (bản chép phiên Claude Code: 12:39:17 · 19:18:11); sổ ghi ước ~12:35 / ~19:15 — nên thêm một dòng đính chính vào sổ như dòng 748. Chín lời còn lại
lệch giờ máy ≤ ~1 phút. Đọc lại sổ lúc 30/11 01:35: vẫn 748 dòng — anh chưa trả lời Câu 1 sau 19:32.*

## Phần 0 — Tóm tắt cho anh (~7 trang; bản ngắn ~4 trang: `TOM_TAT_CHO_OWNER_20261130.md`)

### 0.1 Đã thử bao nhiêu — mỗi câu anh hỏi một số chính

**Không cộng dọc cột "số chính"**: các dòng khác đơn vị và chồng nhau có chủ đích (ví dụ 40 họ lane đã nằm trong ≈ 386 cách chọn số). Mọi số là
**cận dưới**. "dòng n" = dòng n của bảng mục 1–2 trong `bu\bang_da_thu_bao_nhieu.md` (định nghĩa đầy đủ và phần chồng đã khử ở đó).

| # | anh hỏi | số chính | đếm cái gì (một câu) | kết quả (một câu) | nguồn |
|---|---|---|---|---|---|
| 1 | «phương pháp» | **≈ 386** (± 15) | tên cách chọn số / gộp phiếu / bundle trong DB + CHANGELOG — chạy thật, phát lại hoặc chỉ trên giấy | 0 cách hơn ngẫu nhiên đo được: 180 chuỗi cửa sổ chuẩn 01/07→28/11 có 5 chuỗi z tiền > 1,96 — đoán bừa cũng tự ra ~4,5 | dòng 1 · chương 2 · `mau_thuan_so.md` D1 |
| 2 | «prompt» | **≥ 63** | lần đổi nội dung prompt (48 ở đường chính thức · 15 chỉ ở lane thử), qua 39 nhãn phiên bản | 10 phép đo có đối chứng: 0 đạt về trúng (1 đạt về độ phân tán) | dòng 2 · chương 3 |
| 3 | «cơ chế» | **81** (= 97 cơ chế của chương 7 − 16 mục đã đếm ở cơ chế học dòng 6); hợp với 67 cơ chế học = **147** cơ chế khác nhau (81 + 67 − 1 chỗ trùng: HT-48 K11a/K15 nằm trong A12) | cổng · bộ canh · mốc giờ · triển khai · quy trình agent không thuộc học tập | 0 cổng làm số trúng hơn; 19/97 cơ chế đã chặn hoặc tự chữa lỗi thật | dòng 3 · chương 7 |
| 4 | «quy luật soi cầu» | **75** họ (chương 4 tính cả 21 họ tìm thêm khi soát + 8 họ anh tự nêu ⇒ 104) | họ quy luật đã thử | 0 họ giữ được lợi thế khi đo tiến; kiểm nguồn xổ 7 năm: 0/42 chiến thuật khai thác được | dòng 4 · chương 4 |
| 5 | «model nào chuẩn nhất» | **63** (≥ 72 mã từng gọi thử) | tên model có dự đoán trong DB hoặc có trong registry | 0 model tách khỏi ngẫu nhiên sau hiệu chỉnh | dòng 5 · chương 5 |
| 6 | «học tập retrain» | **67** | máy học lại · tối ưu · xếp hạng · thăng hạng · vòng đời luật (HT-01…HT-67) | không cơ chế nào có bằng chứng làm tỉ lệ trúng tốt lên | dòng 6 · chương 6 |
| 7 | «tiêu chí» | **≥ 15** (nháp) | thước chấm "trúng / hơn ngẫu nhiên" (8 lần đổi thước) + 7 ngưỡng hành động anh đã ký | 7 ngưỡng: QD-013 (hơn ngẫu nhiên ≥ 3 điểm và z ≥ 2 mới đặt tiền lại) · QD-027 n ≥ 40 (nay `SUPERSEDED_BY_QD066`) · QD-028 N_min 12 · §59 sàn ML ≥ 4 / AI ≥ 3 · QD-080 roster 11/11 + giải đấu tuần (0 lần chạy) · QD-084 n cần > 120 ngày phải anh duyệt · QD-085 K4; thêm **4 tiêu chí học tập anh từng khoá chưa bao giờ thành máy** (bảng ở chương 11); danh mục đầy đủ **chưa có** (Phần IV c) | dòng 7 · chương 11 |
| 8 | «chạy thử landtesst» | **85** | lane × miền có dòng số trong bảng lane thử (83 tên lane) | 0 lane có lợi thế đo được | dòng 8 · chương 8 |
| 9 | «test , thử nghiệm» | **135** | phép đo / thử nghiệm có tên (mỗi cái một câu hỏi, có bảng/cron/ngưỡng riêng) | ĐẠT về trúng/tiền **0** · KHÔNG ĐẠT 61 (67 sau đọc bù 29/11) · chưa được phép kết luận 17 (18). *«test» theo nghĩa kiểm thử mã* (không phải phép đo trúng): ≥ 51 tệp thử trong `web/backend` (tên `test_*` · `*_test.py` · `*smoke*` · `thu_chan`); cổng mới phải thử chặn hai chiều (RM-15) | dòng 9 · chương 10 |
| 10 | «các kế hoạch, lịch» | **384** | kế hoạch · roadmap · lịch · checkpoint đã đặt | 82 xong đúng hẹn (21%) · 132 bỏ/không đọc (34%); cron đang bật: đỉnh 97 dòng (11/09) → 73 → **52 sau G2a** (`DEPLOYED` 22:49 29/11) | dòng 10 · `docs/g2_20261129/g2a_cai_20261129.json` |
| 11a | «yêu cầu điều chỉnh code fix» — đã làm | **≥ 194** | lần sửa lỗi/fix có ghi trong CHANGELOG (đếm máy theo tiêu đề, cùng một cách cho 10 giai đoạn) | nằm trong tổng 975 phiên bản có ghi sổ. Kết cục: sửa **giữ được** — hàng rào giờ (0/14.591 dòng số thật ghi sau giờ xổ) · vá lỗi câm gói ngữ cảnh 08/08 · học lại Chủ nhật ổn từ 19/07; sửa rồi **phải tắt** — ≥ 20 lần đổi official trên 1–2 ngày bằng chứng | dòng 11a · chương 1, 3, 6, 7 |
| 11b | — bỏ dở | **329** | việc anh yêu cầu hoặc agent đã hẹn mà các tệp giai đoạn ghi chưa xong | 235 chưa làm · 61 làm dở · 33 làm muộn/gián tiếp ⇒ **296 (≈ 90%) chưa xong** | dòng 11b · chương 13 |
| 13 | «đọc thêm tài liệu notion» | **≥ 76** | trang Notion thuộc dự án đã mở đọc nội dung | ≈ 292 trang biết tên: đã đọc ≥ 76 · ≈ 218 mới thấy tiêu đề (≈ 119 trong đó đã có trong CHANGELOG) · ~46 trang đáng mở chưa mở · 2 cơ sở dữ liệu không mở được (lỗi 404 / nguồn lỗi). **Kết luận:** Notion lạc hậu từ 10/09 (không biết QD-075 → QD-085); 16 quyết định D-13 … D-29 chỉ có trên Notion; 4 tiêu chí học tập chưa thành cổng máy — đừng tra trạng thái hiện tại trên Notion | dòng 13 · chương 11 |
| 14 | lời anh («các luận điệm», yêu cầu, chia sẻ) | **783** | câu nguyên văn của anh đã trích kèm giờ/nguồn | **Kết luận:** trong tranh luận có phán anh đúng 91/135 (sau soát 97/146); anh bắt đúng lỗi đo 43/57 lần; 30/52 giả thuyết anh phải nêu lại ≥ 2 lần. Bản gom Cursor (2.414 tin nhắn phía người dùng, ít nhất 251 không phải lời anh): 1.299 lời khác nhau chưa từng được trích; bước bù đã đọc tay 449 lời có từ khoá luật / phương pháp / học máy ⇒ còn ≈ 850 lời chưa đọc (không có từ khoá luật) | dòng 14 · chương 4, 13 · `bu\loi_owner_transcript_cursor_v10986.md` |

**Kết quả chung, một dòng:** không cách chọn số, model, họ luật, lane, prompt hay cơ chế học nào hơn chọn ngẫu nhiên **một cách đo được** khi đo ngoài
cửa sổ đã dùng để chọn nó — số đạt về trúng/tiền trong 135 phép đo = **0**.

### 0.2 Trả lời thẳng 11 câu

**(1) Model nào chuẩn nhất?** — **Không phát hiện model nào chuẩn hơn chọn số ngẫu nhiên.** Trong 63 model, chỉ **19** model có đủ ≥ 60 ngày-miền
official khi gộp 3 miền để so cùng thước (44 model còn lại không đủ 60 ngày-miền official: chạy ít ngày, chỉ chạy bóng hoặc chỉ đăng ký). Đứng đầu 19 (chấm đúng số model đưa ra,
trước khi hệ tự đổi số) là `claude-opus-4-6`: bạch thủ 169/455 ngày-miền = 37,1% so với nền 34,1%, z +1,41; đã so 19 model thì xác suất model cao
nhất đẹp cỡ đó chỉ do may là **0,716**. Năm model đầu (z so với ngẫu nhiên): `claude-opus-4-6` +1,41 · `gemini-2.5-pro` +1,38 · `combo-no-token` +1,14 ·
`smart-ensemble` +0,99 · `deepseek-reasoner` +0,69 — **cả năm đều trong mức may, không dùng để chọn model**. Ô đẹp nhất của một model ở một miền
(`combo-no-token` MT, 279 ngày, z +2,37): "may nhất trong 54 ô" (mô phỏng giữ tương quan) p 0,376 · cận trên Bonferroni ×54 = 0,609 — cả hai > 0,05
⇒ chưa được phép kết luận. Model trả tiền so với model miễn phí cùng ngày: **+0,86 ± 1,47 điểm, z +0,59** (817 ngày-miền) — không phân biệt được.
[chương 5 · `mau_thuan_so.md` B2, B3 · `bu\co_che_bt_swap_v105.md` §6.3–6.4]

**(2) Cách chọn số nào tốt nhất?** — **Không có cách nào hơn ngẫu nhiên đo được.** Đã thử ≈ 386 cách; đo lại được **280 chuỗi sạch cả đời** (≥ 30 ngày;
cách đứng đầu p 0,47–0,49); trong **cửa sổ chuẩn 01/07 → 28/11** (≥ 60 ngày) còn **180 chuỗi**: 5 chuỗi lời đậm (z > 1,96) — đúng bằng số mà đoán bừa
cũng tự ra (~4,5); p "may nhất trong 180" ≈ 0,13–0,18 — **cả hai phép cùng nói: may rủi**. Một trong hai lane lời nhất, `MT_HYBRID_V1`, +112,5 tr
(z +3,01, cửa sổ 01/07 → 28/11, V11214) — đo trong chính cửa sổ đã dùng để gọi nó là "lời nhất"; phần chưa ai nhìn: khối 07/05 → 30/06 +5,5 tr
(z +0,33); 7 tuần 11/05 → 30/06 ra −2,4 tr, **z −0,01** ⇒ `MAY_RUI`. Số chính thức `/du-doan`
30/03 → 29/11: 247/729 = **33,9% so với nền 34,0%** (z −0,10). Phương pháp gốc MB 107 vị trí của anh **chưa từng được kiểm đúng đặc tả**.
[chương 2, 8 · `mau_thuan_so.md` A3, D1, D3]

**(3) Prompt có giúp không?** — **Chưa đo được lần nào prompt làm trúng hơn.** ≥ 63 lần đổi nội dung qua 39 nhãn; 10 phép đo có đối chứng: 0 đạt về
trúng (các phép thiếu sức từ lúc dựng — vd prompt ba tầng T-B có 141 cặp bất đồng trên ~943 cặp cần); 30 ô thời kỳ ×
miền × thước: \|z\| lớn nhất 1,87 (ngưỡng hiệu chỉnh 3,14). Ba lần "thắng lớn" từng công bố đều do cách đo: V81 "+23,3 điểm" (219/219 dòng tạo sau
giờ xổ) · RULES-FIRST "gấp đôi" (đã rút lại, V11012) · doctrine MB (hồi về trung bình sau một cái hố). Prompt chỉ đổi được **hành vi** (độ phân tán
0,474 → 0,583). Prompt hôm nay dài 50–55 nghìn ký tự, có 9–10 cặp câu tự mâu thuẫn, nội dung đứng yên từ 01/09. [chương 3]

**(4) Luật soi cầu?** — **Không họ nào giữ được lợi thế khi đo tiến** (0/75 họ; 0/104 tính cả phần bổ sung). Bộ luật tuần đang chạy, đo tiến
07/08 → 28/11: MN +0,1 · MT +1,7 · **MB −6,2 điểm (z ≈ −2,37 — ô xấu nhất trong 3 miền, chưa hiệu chỉnh nhiều ô; đọc là: không có lợi thế, có thể hại)**;
các số +15,0 / +19,3 / +24,1 là đo trên chính những ngày đã dùng để chọn luật. Kiểm thẳng 7 năm kết quả xổ (V11212: 305.667 giải, 90 phép đăng ký
trước): lô rơi, gan 2–9 ngày, bạc nhớ, số hay về, miền trước ⇒ miền sau đã bị **loại trừ khi gộp 3 miền** (từng miền riêng nhiều phép vẫn "chưa loại
trừ" vì mẫu chưa đủ — chương 4); 0/42 chiến thuật khai thác được. Luật vẫn cộng điểm vào số chính thức ở 4 chỗ mà chưa ai đo ảnh hưởng. [chương 4]

**(5) Học lại / retrain?** — **Học lại giữ model không bị đứng; chưa đo được nó làm trúng hơn.** Bản đóng băng 02/08 so với bản học lại mỗi Chủ
nhật, cửa sổ hẹn trước MN 09/08 → 06/11 (n 180): 47,8% vs 45,0%, +2,8 điểm, **z +0,52 ⇒ không phát hiện khác biệt — chưa được phép kết luận**
(khoảng tin cậy 95% ≈ −7,8 … +13,4 điểm: chênh lớn theo cả hai chiều vẫn chưa loại trừ được). Giữ học lại vì lý do vận hành, không vì đã chứng minh gì về trúng. AUC lần mới cao hơn lần cũ 149/294 = 50,7% — như tung đồng xu.
Học lại Chủ nhật hỏng **7 trong 9 Chủ nhật liền** 17/05 → 12/07 (bộ canh báo vàng đúng 8 đợt nhưng không ai xử lý tới 15/07). Bộ tối ưu trọng số bị cổng chặn **33/33 lần** mà vẫn chạy mỗi Chủ
nhật. Thứ có ích đo được: bộ tự chữa cứu 4/4 lần. [chương 6 · `mau_thuan_so.md` C1, C5]

**(6) Lane test và /choi?** — **Không lane nào, không cách `/choi` nào lời thật.** 85 lane × miền; lane lời nhất (`MT_ADAPTIVE_EXPLOIT_V1` bạch thủ
+110,3 tr, 07/05 → 28/11) chỉ ngang mức "may nhất trong 88 chuỗi" (88 = các lane đủ ≥ 60 ngày sạch, tính riêng bạch thủ / song thủ; p tiền ≈ 0,10–0,13). `/choi` 388 ngày-miền khoá số (04/07 → 29/11): **+24,35 tr theo thước, z +0,64** — may rủi. Bộ tự chọn "phương pháp đang thắng"
mỗi tuần: +0,67…+0,81 tr/ngày trong cửa sổ dùng để chọn → **+0,013 tr/ngày** khi đánh thật (z +0,32). Khuyến nghị CHƠI/NGHỈ trước 28/11 ghi sau giờ
xổ ở 465/465 dòng ⇒ ảo. Đáng giữ: bộ khoá số trước hạn (cho số sạch để chấm). **Câu 1 (A hay B) còn chờ anh.** [chương 8 · `mau_thuan_so.md` A4, D1, D2]

**(7) Tiền: lời/lỗ thật bao nhiêu, tốn bao nhiêu?** — năm khoản, **không cộng lẫn**:
- **Tiền anh đặt thật có sổ: chỉ 14 ngày** (07 → 20/05, MN + MT): đặt 68,4 tr, thu 83,3 tr, **lãi +14,9 tr, z +0,90 ⇒ chưa được phép kết luận**.
  21/05 → 01/08 anh vẫn chơi nhưng **không có sổ**; từ 01/08 dừng tiền thật (QD-013).
- **Thước tiền** (giả định luôn đánh 50 điểm/số/đài — **không phải tiền đã mất**), 30/03 → 29/11: bạch thủ chính thức **−123,0 tr** trên vòng quay
  1.548,9 tr (z −1,07) · lô 2 số **−94,1 tr** (z −0,27) · số khoá `/choi` (04/07 → 29/11, 388 ngày-miền) **+24,35 tr** (z +0,64) — đều là may rủi quanh
  mức thiệt **2,00%** cài sẵn của lô.
- **Theo tháng (thước, bảng ở chương 9):** bạch thủ dương 2/8 tháng (04 → 11) · lô 2 số 4/8 · `/choi` 3/5 (07 → 11) — dấu đổi theo tháng là may rủi.
  Anh nhớ «mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn» (29/11 ~11:28): sổ tiền thật duy nhất (14 ngày 07–20/05)
  lại lãi +14,9 tr; quãng 21/05 → 01/08 anh vẫn chơi nhưng **không có sổ**, nên lỗ thật của anh **không đo được** — chỉ thước đo được. So với đầu tư:
  **không so được bằng sổ** — kho chỉ đo được ≈ 503,71 USD OpenRouter và ~20 USD DeepSeek.
- **Số "lỗ 133,3 tr (−23% vốn)" báo anh ngày 01/08 (V10945) là đếm sai**: quên 7 lần số về 2 nháy (34,3 tr). Đúng: **−98,95 tr** trên vòng quay
  579,15 tr (−17,1% vòng quay), z −1,67 — và đó là thước. Quyết định dừng tiền thật vẫn đúng (căn cứ chính: 15/15 tổ hợp không khác ngẫu nhiên);
  số sai **chưa vào sổ rút lại**.
- **Chi phí API đo được:** OpenRouter ≈ **503,71 USD** luỹ kế tới 24/11 · DeepSeek 19,94 USD nằm yên (ngoài roster) · Anthropic, OpenAI, Google
  **không có hoá đơn trong kho** — chỉ anh xem được. Token có bản ghi 01/06 → 29/11 ≥ 364,8 triệu, **58,9% vào model chưa từng bỏ phiếu**; lượt
  gọi AI cả kỳ ≥ 11.998.
- **Công agent:** riêng 4 workflow kiểm số Đợt 2b tối 29/11 (20 + 5 + 3 + 3 agent) đã dùng 10,67 triệu token ≈ token của mọi model dự đoán cả tháng 11
  (10,78 triệu) — đây là **cận dưới** của cả tối: 81 agent soát G2 và chính đợt tổng kết này (9 workflow · 92 lượt agent, 29/11 sau 19:18 → 30/11 ~01:33)
  **không ghi token** (journal workflow không có trường token) — **chưa đếm được**. Nay là khoản tốn nhất **tính theo token**; giá tiền của token agent,
  giá máy chủ và gói công cụ lập trình không có trong dữ liệu. [chương 9 · `tien.md` E25 · `mau_thuan_so.md` A1–A4, P23]

**(8) Vì sao đo lâu mà không ra gì?** — Hai gốc, cả hai đã có số:
- **(a) Không có gì để tìm:** kết quả xổ 7 năm không có quy luật khai thác được (V11212), nên 0/135 phép đo đạt về trúng/tiền là điều phải xảy ra.
- **(b) Đo không đủ sức:** mỗi thử nghiệm dựng 14–60 ngày, trong khi muốn thấy +5 điểm bạch thủ cần **~590–775 ngày mỗi miền** (≈ 240 ngày nếu gộp
  3 miền) — với +5 điểm gộp 3 miền, phép đo 14 ngày chỉ có sức mạnh 11%, 60 ngày 30%. Bảng n cần treo từ 10/08 ghi "115 ngày" là ở sức mạnh 50%
  (bắt được lợi thế thật 1 lần trên 2).
- **Cộng thêm — công bố trước khi kiểm:** 65 số đã phải rút lại (8 là số trong cửa sổ chọn · 7 nêu trước khi kiểm · còn lại sai nền/thước 8 · nói quá /
  nâng tầng 13 · không tái lập 9 · đọc sai nguồn 20 — Phần II.2) + ≥ 50 đính chính ngoài sổ ⇒ ≥ 115 lần đính chính.
- **Cộng thêm — có nút dựng mà không có nút đọc/đóng:** 183 bảng đo; 13 phép quá ngày đọc, còn 7 sau đọc bù 29/11; **292 ngày** từ tín hiệu đầu
  (10/02 "lift âm") tới quyết định đóng mục tiêu (QD-085, 29/11). [chương 1, 10, 13 · `mau_thuan_so.md` E1]

**(9) Hệ thống final là gì?** — **Một hệ ra số gọn, nói thật, không cố làm anh lời hơn** (không cách nào đổi được kỳ vọng −2%). Mỗi ngày một đường:
05:00 ra số → chốt → khoá `/choi` 2 phút trước FINAL (MN 15:45 · MT 16:58 · MB 17:58) → cào kết quả → chấm. Giữ bộ canh có bằng chứng chặn lỗi thật;
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
(20:40 ngày 01/01). Bộ phận tự chạy 126 hôm nay → ~51 sau G4 (07/12) → 39 sau gói G3b (14/12, nếu anh ký) — *chỉ là số đếm thô, cộng chung thứ khác
đơn vị; khối việc thật: lượt chạy cron chỉ giảm ~16%, job trong dịch vụ giảm ~3,6 lần (III.1)*. Sau hai gói: đóng băng mã, một cửa sổ bảo
trì mỗi tháng. Tầng: G2a `DEPLOYED`; mọi thứ khác là ĐỀ XUẤT. [Phần III · `thiet_ke\THIET_KE_FINAL.md` §0–§1]

**(10) Anh cần quyết gì?** — **13 câu nhóm A trước thứ Năm 03/12**; nhắn một câu "đồng ý nhóm A theo khuyến nghị" cũng được — **nhưng câu 1, 3, 7, 9
và 10 (đều thuộc nhóm A) là ĐỔI QĐ**: nhắn "đồng ý nhóm A" tức là ký đổi các quyết định đó (câu 1 kéo theo G4: bỏ luật "lane test 20/20" anh chốt
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
Telegram ~10 phút (câu 11) · mấy việc bảo mật chỉ anh làm được (câu 13). Câu nào chưa trả lời thì hệ **giữ nguyên như hôm nay**. Năm câu nặng nhất:
**Câu 1** `/choi` dùng một cách cố định — A = số chính thức `/du-doan` (MN bạch thủ · MT/MB song thủ), B = giữ phương pháp đang khoá, thôi đổi theo tuần.
Trên 388 ngày-miền: A −90,4 tr, `/choi` +24,4 tr — chênh +114,75 tr nhưng z +1,65, chưa đủ để nói không phải may; gần hết phần chênh từ MT gắn với
`MT_HYBRID_V1` (7 tuần chưa ai nhìn z −0,01). Em khuyên **A vì gọn, không vì lời** — A và B cùng kỳ vọng −2% (⭐ A — gỡ nút chặn G4) · **Câu 5** sao
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
(⭐ có) · **Câu 14** chỉ model miễn phí + gỡ luật + gỡ BT SWAP (⭐ đồng ý, em trình sau chạy khô ~11/12) — **ĐỔI QĐ**: thay sàn §59 "pool AI ≥ 3", câu
"an toàn cứng 11/11" của `CLAUDE.md`, QD-084 khoản 6 ("không thêm model, không cắt model theo chất lượng"), QD-013 ("dừng thêm/cắt model vặt"),
QD-018 ("không chạy song song ba thay đổi") và một phần QD-025/048/080/081/085. Ngoài 18 câu ở Phần IV (a) còn **9 câu phụ (nhóm D, câu 19–27)** — không
gấp, không chặn việc nào. *Bộ câu này đánh số lại:* "Câu 2, Câu 3" anh trả lời 29/11 ~12:39 (thêm dòng "không phải tín hiệu lợi thế" · bỏ bảng mức
đánh khỏi demo) đã đưa vào thiết kế (III.1 — trang `/choi` sau G4) — **không phải** Câu 2, 3 của bộ mới. [`THIET_KE_FINAL.md` §8]

**(11) Các ngày sau khi anh nạp tiền (25 → 29/11) và hôm nay 29/11 ra sao?** — 5 ngày × 3 miền = 15 ngày-miền, theo thước: official bạch thủ trúng
5/15 (ngẫu nhiên 5,2) −3,5 tr (z −0,22) · lô 2 số −26,5 tr (z −1,43) · số khoá `/choi` luôn đánh đủ +8,9 tr (z +0,67) ⇒ **chưa được phép kết luận**.
Tiền nạp mua được **số lượng**: Opus về hàng chính cả 3 miền, Sonnet là model thứ tư ở MN, số model AI có số mỗi ngày 7,9 → 12, MN hết thủng sàn §59;
**không mua được độ trúng** (13 model đều \|z\| ≤ 1,75; 5 ngày quá ít để nói gì). **Riêng 29/11:** official trượt cả bạch thủ lẫn song thủ ở cả 3 miền
(MN 47 / 47–46 · MT 27 / 27–10 · MB 48 / 48–60) — thước: bạch thủ −6,8 tr, lô 2 số −13,5 tr; số khoá `/choi` MN 47 trượt · MT 79–27 trượt · MB 55–27
có 55 về 1 nháy (−5,9 tr). Agent đã trả lời câu «hôm nay dự đoán ra sao ?» (18:53) trong chat lúc 19:07 — trễ 14 phút. [chương 5 ·
`bu\sau_nap_tien_du_5_ngay.md` §0 ý 1, 2, 4 · `docs/SO_TUONG_TAC_OWNER.md:743`]

## Mục lục

- **Khởi đầu — phạm vi · cách làm · tầng bằng chứng · cách đọc**
- **Phần 0 — Tóm tắt cho anh (~7 trang)**
   - 0.1 Đã thử bao nhiêu — mỗi câu anh hỏi một số chính
   - 0.2 Trả lời thẳng 11 câu
- **Phần I — Đã thử những gì (13 chương)**
   - 1. Dòng thời gian 10 giai đoạn (18/01 → 29/11/2026)
   - 2. Mọi phương pháp chọn số / gộp phiếu / bundle đã thử
   - 3. Prompt cho model AI — mọi phiên bản và thay đổi
   - 4. Quy luật «soi cầu», luật đào và thống kê
   - 5. Model — mọi model đã dùng và model nào chuẩn nhất
   - 6. Học tập, retrain và tối ưu — mọi cơ chế
   - 7. Tiêu chí, cơ chế, cổng và guard của đường ra số và vận hành
   - 8. Lane thử nghiệm và /choi — mọi lane, mọi phiên bản /choi
   - 9. Tiền thật và chi phí — đã đặt bao nhiêu, lỗ bao nhiêu, tốn bao nhiêu
   - 10. Bộ máy đo lường — mọi phép đo, ngưỡng và phán quyết
   - 11. Notion — những gì từng ghi ở đó và tiêu chí/cơ chế bị quên
   - 12. Độ phức tạp của hệ — mã nguồn, job, bảng dữ liệu, tài liệu, quy tắc quản trị
   - 13. Tranh luận owner–agent, yêu cầu sửa lặp lại và bài học quy trình
- **Phần II — Đánh giá tổng hợp**
   - II.1 Vì sao không cách nào thắng
   - II.2 Các loại thước sai từng tạo "điểm sáng" giả — và 65 mục đã rút lại
   - II.3 Bộ máy đo tốn gì
   - II.4 Lỗi quy trình
   - II.5 Điều đã học được THẬT (mỗi điều có số, dùng lại được)
- **Phần III — Hệ thống final**
   - III.1 Hệ trông thế nào
   - III.2 Giữ · Dừng · Gỡ
   - III.3 Hai mươi thay đổi F01–F20
   - III.4 Lịch 2 tuần (30/11 → 13/12/2026)
   - III.5 Chi phí sau cùng — ghi đúng tầng
   - III.6 Cách biết hệ đang chạy đúng (ít phép, có ngưỡng số)
   - III.7 Điều KHÔNG làm (và vì sao)
   - III.8 Khi nào mở lại nghiên cứu "nâng tỉ lệ trúng"
- **Phần IV — Việc còn treo, chỗ chưa kiểm được, đề xuất rút lại mới**
   - IV.a Những câu anh phải quyết
   - IV.b Đề xuất rút lại MỚI tìm thấy trong đợt này — **chưa vào sổ rút lại**
   - IV.c Chỗ chưa kiểm được — vì sao · cần gì
- **Phụ lục A — Bảng số chính đối chiếu (một giá trị chuẩn + nguồn)**
   - Còn để ngỏ — đã ghi cả hai, chưa chốt (không đổi kết luận nào)
- **Phụ lục B — Danh mục tệp phụ lục**
   - B.1 Mười ba phụ lục đầy đủ — `muc2\`
   - B.2 Mười ba chương rút gọn — `chuong\`
   - B.3 Thiết kế hệ final — `thiet_ke\`
   - B.4 Tệp bù chỗ sót — `bu\`
   - B.5 Ba người soát độ đủ — `soat\`
   - B.6 Tệp của bước biên tập — `bien_tap\` và gốc thư mục

## Phần I — Đã thử những gì (13 chương)

*Ghép nguyên 13 chương rút gọn (`chuong\c01.md` … `c13.md`) theo thứ tự. Chỉ sửa ở hai loại chỗ: (1) thống nhất số với `bu\mau_thuan_so.md` và (2) sửa tầng G2a theo bằng chứng cài — danh sách từng chỗ ở `bien_tap\bt_ghep_out.txt` mục [1]. Mỗi chương có ký hiệu nguồn riêng (ghi ở chính chương đó); "Phụ lục mNN" = tệp `muc2\mNN.md`.*

## 1. Dòng thời gian 10 giai đoạn (18/01 → 29/11/2026)

**Trả lời ngắn:** Hơn 10 tháng, 10 giai đoạn, giai đoạn nào cũng đổi cách làm: thêm model, lane thử, lớp ghi đè, luật soi cầu, prompt, đóng băng. Nhưng kết quả chính thức cả kỳ vẫn **ngang chọn ngẫu nhiên**: bạch thủ 33,9% so với nền 34,0% (z −0,10). Câu trả lời “không có quy luật để khai thác” lộ ra từ **10/02**, **292 ngày** sau (29/11) mới thành quyết định đóng mục tiêu (QD-085). “Đo mãi không ra” vì mỗi thử nghiệm chỉ dựng 14–60 ngày, trong khi muốn thấy +5 điểm bạch thủ cần ~590–775 ngày mỗi miền. [LS §0, §3 · gd01 §3.2 · DTG §6.2 · DUC_KET §3]

> **Thuật ngữ:** **bạch thủ** = chọn 1 số · **song thủ** = 2 số · **lô** = trúng nếu số về ở bất kỳ giải nào · **nền** = tỉ lệ trúng nếu chọn ngẫu nhiên · **z** = độ lệch so với ngẫu nhiên, |z| dưới 2 coi như may rủi · **p** = khả năng chỉ do may (càng nhỏ càng khó là may) · **“may nhất trong K”** = so K ô cùng lúc thì ô đẹp nhất vẫn có thể chỉ là may · **cửa sổ chọn** = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · **“chưa được phép kết luận”** = mẫu quá nhỏ để nói gì · **official** = đường ra số chính thức · **lane / shadow** = luồng thử chạy song song · **lớp ghi đè** = quy tắc thay số thắng phiếu trước khi công bố · **thước tiền** = tiền giả định, không phải tiền đã đặt.

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Thời gian · khối lượng | 18/01 → 29/11/2026 (10 tháng 11 ngày) · 10 giai đoạn · **975** phiên bản có ghi sổ CHANGELOG · 1.227 commit kho riêng · 730 kho công khai (mọi nhánh, tới 23:13–23:15 ngày 29/11) | DTG §1 · `bu/bang_da_thu_bao_nhieu.md` §3 · `bu/mts_06_out.txt` |
| Bạch thủ chính thức 30/03 → 29/11 | 247/729 = **33,9%** · nền 34,0% · z −0,10 | LS §0, §3 · `p03_tinh.txt` [4] |
| Lô 2 số chính thức 30/03 → 29/11 | 410/729 = **56,2%** · nền 55,9% · z +0,19 | như trên |
| Đã đo · đã chạy lane · đã đổi official | **135** phép đo có tên, **0** đạt về trúng/tiền · **85** lane × miền · ≥ 20 lần đổi official | `bang_da_thu` dòng 8–9 · DTG §6.8 |
| Cỡ mẫu cần để thấy +5 điểm bạch thủ | **~590–775 ngày mỗi miền** (≈ 240 ngày gộp 3 miền; sức mạnh 80%) — mỗi thử nghiệm chỉ dựng **14–60 ngày** | DUC_KET §3 · mau_thuan_so.md E1 |
| Từ tín hiệu đầu tới quyết định | 10/02 “lift âm so với ngẫu nhiên” → 29/11 QD-085: **292 ngày** | gd01 §3.2 · DTG §6.2 |
| Kiểm nguồn xổ 2020–2026 (V11212) | 305.667 giải · 90 phép đăng ký trước · **0/42** chiến thuật khai thác được | DUC_KET §6 |
| Kế hoạch · lịch · checkpoint | **384**: 82 đúng hẹn (21%) · 132 bỏ (34%) | DTG §3.1 |
| Việc anh yêu cầu / agent hẹn mà bỏ dở | **329**: 235 chưa làm · 61 làm dở · 33 đã làm (gần như đều muộn) | DTG §4.1 |
| Quãng đứng dài nhất | 15/09 03:22 → 24/11 22:50 = **71 ngày**; 9 việc có hạn 16–20/09 → **0** việc làm | DTG §1 · gd09 §11.1 |
| Tiền | sổ cược **thật** chỉ 14 ngày (07–20/05): đặt 68,4 tr, lãi +14,9 tr, z +0,90 — chưa được phép kết luận · **thước** 30/03 → 29/11 (số chuẩn, Phụ lục A #7, #8): bạch thủ −123,0 tr (z −1,07) · lô −94,1 tr (z −0,27) · số khoá `/choi` +24,35 tr (04/07 → 29/11, z +0,64) — đều là may rủi quanh mức thiệt 2%. *Riêng cửa sổ V11212 01/07 → 28/11 (khác cửa sổ, không so trực tiếp):* bạch thủ −65,0 · lô −110,3 · `/choi` +27,4 tr (z −0,68 · −0,76 · +0,68) | tien.md A2 · `mau_thuan_so.md` A3, A4 · CHANGELOG.md:161 · `p03_tinh.txt` [3] |

*Tầng (RM-12): mọi số là `REPORT_PROVEN` (đọc / đo lại từ dữ liệu), không phải `RUNTIME_PROVEN`.*

### Đã thử những gì

*“Số mục” do từng tệp giai đoạn tự đếm theo cách riêng — không cộng dọc (RM-09).*

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết | nguồn |
|---|---|---|---|---|---|
| **A. Kết quả theo tháng** | 54 ô (9 tháng × 3 miền × 2 sản phẩm) | tháng 07 tệ nhất (lô z −2,30) · tháng 10 không ai đụng mà đẹp nhất (bạch thủ z +2,42) | tháng 11 về nền (z −0,14) | dấu đổi qua tháng = may rủi; chưa tính “may nhất trong K” cho K = 54 ⇒ **chưa được phép kết luận** từ ô nào | LS §3, TK8 |
| **GĐ01** 18/01→30/04 · xây nhanh, đo âm vẫn đi tiếp | đo 153 · lane 53 | nhiều model AI + 4 ML bỏ phiếu; guard WR hạ 60→30→20→10% rồi tắt; khoá đo 14 ngày phá từ ngày 3 | 10/02 lift **âm**; tháng 04 z +1,00 | không phép đo nào chứng minh hệ hơn ngẫu nhiên | gd01 §2, §3 · LS §3 |
| GĐ01 · bổ sung: lời anh tháng 4 | 305 lời (288 chưa từng trích) | 12W/16W + Top 1–5 là yêu cầu của anh; DEC-001→020: 15/20 có câu anh tự gõ | không có đo tiến riêng | quyết V20 theo 1 ngày = **chưa được phép kết luận** | `bu/ban_chep_chat_thang_4.md` §0, §8 |
| **GĐ02** 01/05→20/05 · lane test ra đời | lane 2 luồng · đo không đếm riêng | `/du-doan-test` + shadow V66→V73 (“lose hôm qua → trúng hôm nay”); ví tiền thật 07–20/05 | tháng 05 z −0,95; số “thắng” của lane là replay/backfill trong cửa sổ chọn — **không phải bằng chứng** (“57,1%” chờ rút lại, FU-473) | lane không promote; ví thật **chưa được phép kết luận** | gd02 §0 · LS §3 · tien.md A2 |
| **GĐ03** 21/05→30/06 · đổi official 11 lần | 48 luận điểm · 50 nhóm lane | lớp ghi đè từng miền; doctrine A/B; 28/06 soi cầu overfit → dừng đào | 4 lớp ghi đè **âm khi bật** (−10,78 · −9,92 · −5,62 · −0,50pp; n 23–78); V107: 0/153.228 luật sống | mọi lớp đè ≤ nền; mọi “quy luật” về nền ngoài mẫu | gd03 §4, §5 |
| GĐ03 · bổ sung: lời anh 21/05→03/06 | 146 mục (136 chưa từng trích) | anh ⇄ AI tư vấn ngoài ⇄ agent IDE; 29/05 đo thẳng 91 ngày | MB tụt 40,0% → 23,3% → 9,7%; MB freq_hot “p 0,0034” **không tái lập** (0/20 cấu hình qua ngưỡng) | 29/05 agent đã viết “xổ số gần ngẫu nhiên” — sáu tháng trước V11212 | `bu/ban_chep_chat_21_05_den_03_06.md` §1, §6 |
| **GĐ04** 01/07→15/07 · tận dụng tối đa tín hiệu | đo 45 · lane 17 | 4 lần đổi official trong 24 giờ; 09/07 đôn lane K11a/K15 sau 2 ngày bằng chứng | official ≈ đoán mò (MB z −1,53); checkpoint 14/07: 1/14 được đọc; 5 lớp đè đo tiến 60 ngày mất 73,5 tr (thước), p = 0,0075 ⇒ tắt 01/08 | đổi trên mẫu 1–2 ngày rồi phải tắt | gd04 §5, §10 · DTG §2 · OD-20260801-A |
| **GĐ05** 16/07→31/07 · RULES-FIRST chạy thật | đo 41 · lane 12 | RULES-FIRST vào prompt (18/07); TOTAL-V2 (M2s); lane chống bầy đàn | M2s: số cũ rút lại (RL-064), đo tiến −0,26pp `KHONG_DAT`; chống bầy đàn chỉ đạt về **độ phân tán**, không về tỉ lệ trúng | “28/07 ĐỌC LỚN” không diễn ra; 10 phép đo tháng 6–7 phán 29/11: **0/10 đạt** | gd05 §4 · LS §8.1 |
| **GĐ06** 01/08→10/08 · cắt ghi đè, dừng tiền thật | đo + lane 27 · 56 quyết định | tắt 5 lớp ghi đè; **QD-013 dừng tiền thật**; đóng băng ký rồi tự phá (QD-014 bị QD-029 mở; QD-041 mở khoá 3 lần ngay ngày ký) | 15/15 tổ hợp không khác ngẫu nhiên; 0/38 model hơn chọn bừa; thước 90 ngày −99,0 tr, z −1,67 (số công bố cũ −133,3 tr đếm thiếu, chờ rút lại) | hệ không tách được khỏi ngẫu nhiên | gd06 §1 · tien.md B4 · LS §8 |
| **GĐ07** 11/08→20/08 · 10 ngày đóng băng | đo 23 · lane 8 · **0** chạm đường sinh số | lane prompt 3 tầng (T-B); ba luật PRJ | lợi thế theo cửa sổ 14 ngày +4,48 · 90 ngày −3,16 · 180 ngày +0,72pp ⇒ dấu đổi theo cửa sổ; T-B z +0,48 | **chưa được phép kết luận** — cửa sổ quá ngắn | gd07 §2, §6 |
| **GĐ08** 21/08→31/08 · mở gói, đo rất nhiều | đo 41 · lane 8 · ≥ 31 lần tự rút lại | kiểm toán TOTAL; D-28; D-30 đăng ký trước | không cách nào thắng M0 (cách bỏ phiếu official), M0 cũng không khác nền; FINAL 30,77% vs bốc ngẫu nhiên từ pool 33,72% (273 lượt, z ≈ −1,0 — cả hai tầng chưa vượt ngẫu nhiên); D-28 ⇒ NO-GO | không đủ sức đo: +3 điểm cần 867 ngày | gd08 §1, §6.2 · CHANGELOG.md:4785 (M0) |
| **GĐ09** 01/09→31/10 · nửa tháng dày nhất, rồi để hệ tự chạy | đo 47 · lane 16 | Grand Overhaul (Wave 3–5 không bắt đầu); 4 họ luật F1–F5; roster 8 → tối đa 4 LLM/miền | 5 đường đo không hơn ngẫu nhiên; 0/8.676 điều kiện; 0/156 ô xếp hạng; cắt nửa LLM p = 1,0 — chưa phát hiện khác biệt | tháng 10 đẹp: **chưa được phép kết luận** (không lặp ở tháng 11, chưa đăng ký trước); 9 hạn 16–20/09 → 0 việc làm | gd09 §6, §11 · MTL S7 |
| **GĐ10** 01/11→29/11 · quay lại, đóng hẳn mục tiêu | đo 38 · lane 16 | model chính cách ly 13 ngày vì hết tiền; cổng thử nghiệm (QD-084); kiểm nguồn xổ (V11212) | D-30 35,5% vs official 31,2%, p 0,523 ⇒ chưa kết luận (cần ≈ 10 tháng); 0/42 chiến thuật; 180 cách: không cách nào lời thật; `MT_HYBRID_V1` z +3,01 **trong mẫu** → 7 tuần chưa nhìn z −0,01 ⇒ `MAY_RUI` | **QD-085 đóng hẳn mục tiêu “nâng tỉ lệ trúng”**; G2a đã cài 22:49 29/11 — tầng `DEPLOYED` (lượt cài đọc lại crontab từ máy chủ, khớp từng byte: 73 → 52 dòng chạy, md5 `2c6d55d7` → `261cbbdb`); `RUNTIME_PROVEN` chờ kiểm sống 30/11 (FU-469) | gd10 §1, §6 · DUC_KET §6 · CHANGELOG V11214 · mau_thuan_so.md P8 · `docs/g2_20261129/g2a_cai_20261129.json` |
| **C. Đổi hướng lớn** | 25 lần · 7 lần chốt “dừng” không giữ | 28/06 “DỪNG đào” → vẫn đào tiếp 17/07 → 10/08; 01/08 cho 6 lane nghỉ → V10679/V10680 vẫn chạy 60/60 ngày | — | lệnh “dừng” không có cơ chế giữ | LS §6, §7.1 |
| **D. Mười luận điểm anh lặp lại** | 10 (đếm máy trên 783 câu nguyên văn — chỉ báo) | “Chạy thật / làm ngay” (97) · “Tốn kém” (45) · “Đo mãi không ra” (9) | “làm ngay” ⇒ đổi official, về sau ≤ nền, tắt 01/08; chưa từng có sổ chi phí API thật | dữ liệu đứng về phía anh ở “đo mãi không ra”; “prompt thuần ngữ cảnh”, “làm lại TOTAL” không về đích | DTG §5 |
| **E. Kế hoạch · lịch · checkpoint** | 384 | checkpoint 14/07: 1/14 được đọc; D-30 đọc trễ 58 ngày | 82 đúng hẹn (21%) · 132 bỏ (34%) | đúng hẹn dồn ở vận hành ngắn hạn; bỏ dồn ở đo dài hạn | DTG §3.1 |
| **F. Việc bỏ dở** | 329 | nhiều nhất GĐ09 (56); sổ FU 118 mục quá hạn | 235 chưa làm · 61 làm dở · 33 đã làm | cổng chỉ soi tài liệu, không thi hành việc treo | DTG §4.1 |

> ⚠ **RÚT LẠI — RL-097 (05/12/2026, V11273 · FU-482 N5):** câu của chính bản tổng kết này «MB freq_hot “p 0,0034” không tái lập» / «không tái lập từ tệp lưu» là **SAI** — p 0,0034 có thật trong tệp dàn `V10638R8_PROTOTYPE_DAN_20260529.json` (MB freq_hot dàn 10, z 2,93) và p 0,0044 có thật trong bản 29/05 20:20 của `V10638R8_MB_FREQ_PROTOTYPE_20260529.json` (cấu hình 30 ngày · 10 số), cả hai công bố ở kho công khai từ 29/05; số p 0,0138 · tốt nhất 0,012 · 3/20 là của bản CHẠY LẠI 30/05 08:04 — tệp CÙNG TÊN, chưa từng commit (nay chép nguyên vào `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/`); dòng IV.b trích tên tệp đã công bố nhưng số của bản chạy lại. Kết luận chính KHÔNG đổi: 0/20 cấu hình qua ngưỡng hiệu chỉnh ở cả hai bản, gộp 28 phép cùng tối 0/28 (RL-096). Đo lại: `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào: không có (câu chỉ dẫn tới đề nghị rút lại N5). Chi tiết: sổ rút lại (kho riêng) RL-097.

### Đánh giá

1. **Không được — không có gì để khai thác, và câu hỏi đến muộn 292 ngày:** 10/02 đã thấy lift âm; kiểm thẳng nguồn xổ chỉ làm 29/11 (0/42 chiến thuật) [gd01 §3.2 · DUC_KET §6].
2. **Không được — đo không đủ sức:** dựng 14–60 ngày, cần ~590–775 ngày mỗi miền; 273 lượt chỉ thấy chênh ≥ +9,3 điểm [DUC_KET §3 · gd08 §1.11].
3. **Không được — đổi nhanh trên mẫu nhỏ:** ≥ 20 lần đổi official; 4 lớp ghi đè âm khi bật; 5 lớp đè mất 73,5 tr (thước) trong 60 ngày đo tiến [DTG §6.8 · gd03 §5 · gd04 §5].
4. **Không được — đặt nhiều, giữ ít:** 384 kế hoạch chỉ 82 đúng hẹn; 7 lần chốt “dừng” không giữ; 71 ngày đứng ⇒ 0 việc [DTG §3.1 · LS §7.1 · gd09 §11.1].
5. **Không được — hỏng im lặng:** chuỗi V102–V105 chết 22 ngày; học lại Chủ nhật 7 lượt FAILED trong 9 tuần liền; stdout chết 72 ngày; model chính cách ly 13 ngày không ai biết [gd03 §10 · hoc_tap.md HT-01 · gd10 §1].
6. **Được — kết luận cuối đúng phương pháp:** V11212 commit đăng ký 11:44:18, chạy số thật 11:44:40; Đợt 2b phán đủ 10/10 phép [gd10 §2.6].
7. **Được — dừng tiền đúng lúc:** QD-013 (01/08) khi 15/15 tổ hợp không khác ngẫu nhiên; nén roster 13/09: lượt gọi ≥ 60,4 → ≥ 14,7/ngày, chưa phát hiện mất chất lượng (không phải chứng minh bằng nhau) [tien.md B · `bu/mts_05_out.txt` · MTL S7].
8. **Được — nguyên tắc dùng lại được:** bạch thủ là thước số 1 · luôn dự đoán, chấm sau · mốc FINAL + giờ VN · cổng thử nghiệm tự tính cỡ mẫu (27/11) [gd01 §8.17 · LS §6].

### Điều anh cần nhớ

- **975 phiên bản, 10 giai đoạn — kết quả chính thức ngang ngẫu nhiên** (bạch thủ 33,9% vs nền 34,0%) [LS §0].
- **“Không có quy luật” lộ từ 10/02**, nhắc lại ít nhất 5 lần (29/05 · 25/08 · 27/08 · 06/09 · 27/11), chỉ thành quyết định 29/11 [DTG §6.2 · `bu/ban_chep_chat_21_05_den_03_06.md` §1].
- **“Đo mãi không ra” là lỗi thiết kế phép đo:** 14–60 ngày cho câu hỏi cần ~590–775 ngày mỗi miền [DUC_KET §3].
- **Đổi official vội trên 1–2 ngày bằng chứng đều phải tắt; mọi “điểm sáng” không lặp lại ở chỗ chưa nhìn** — tháng 10 đẹp nhất lại là tháng không ai đụng [gd04 §5 · LS TK8].
- **Kế hoạch đặt nhiều, giữ ít:** 384 kế hoạch chỉ 82 đúng hẹn; 329 việc bỏ dở còn 296 chưa xong [DTG §3.1, §4.1].
- **Tiền:** sổ cược thật chỉ 14 ngày (chưa được phép kết luận); lô luôn thiệt cài sẵn 2,0% (RL-053) [tien.md A2].

*Ký hiệu nguồn: LS = `lich_su/lich_su.md` · DTG = `dong_thoi_gian/DONG_THOI_GIAN_TOAN_BO.md` · gdNN = tệp giai đoạn · DUC_KET = `docs/DUC_KET_HE_DU_DOAN_20261127.md` · MTL = `soat/mau_thuan_va_luat.md` · OD-… = `docs/OWNER_DECISION_LEDGER.json` · `bu/…`, `bang_da_thu` = tệp bù `bao_cao_cuoi/bu/` · `p03_tinh.txt` = `pb_lane_tien/out/`.*

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m01 (tệp m01.md).*


---

## 2. Mọi phương pháp chọn số / gộp phiếu / bundle đã thử

> Câu anh hỏi (29/11 ~19:18, nguyên văn, `docs/SO_TUONG_TAC_OWNER.md:745`): «… đã thử bao nhiu phương pháp, prompt, cơ chế, quy luật soi cầu  v.v... tất tần tật , tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v...»

**Trả lời ngắn:** Về chọn số, gộp phiếu và bundle (bộ số ra mỗi ngày), đã thử khoảng 386 cách (± ~15, 8 nhóm — đây là cận dưới); 280 chuỗi số đo lại được sạch cả đời. Không cách nào hơn ngẫu nhiên một cách đo được: cách đứng đầu chỉ đẹp ngang mức may thường gặp khi so 280 cách cùng lúc (p 0,47–0,49); trong cửa sổ chuẩn 01/07 → 28/11 còn 180 chuỗi (5 chuỗi z > 1,96, ngẫu nhiên kỳ vọng ~4,5; p 0,13–0,18) — cả hai phép cùng nói: may rủi. Số chính thức (official) `/du-doan` 30/03→29/11 trúng bạch thủ (đánh 1 số) 33,9%, nền 34,0% (nền = tỉ lệ trúng nếu chọn ngẫu nhiên). Phương pháp gốc 107 vị trí MB anh giao trước 18/01 chưa từng được kiểm đúng đặc tả.

*Cách đọc:* z = độ lệch so với ngẫu nhiên, ∣z∣ dưới 2 coi như may rủi · p = xác suất may rủi tự tạo ra kết quả bằng hoặc hơn (< 0,05 mới đáng xem) · may nhất trong K = so K cách cùng lúc thì cách đứng đầu gần như luôn có z ≈ 2–3 dù tất cả đều ngẫu nhiên · cửa sổ chọn = khoảng ngày đã dùng để chọn ra cách, số đo trong đó không phải bằng chứng; đo tiến = đo trên những ngày sau đó · điểm (pp) = điểm phần trăm · ngày-miền = một ngày của một miền · hạn = giờ chốt số · tiền = thước “nếu luôn đánh 50 điểm/số/đài” (thiệt cài sẵn 2,0%), **không phải tiền anh đã đặt**; tr = triệu đồng · lane = đường thử nghiệm · lớp ghi đè = thay số bầu của official bằng số của cách khác. **Tầng (RM-12):** mọi phán quyết là `REPORT_PROVEN` (đo trên dữ liệu thật đã lưu, ảnh chụp DB production 19:32 ngày 29/11), không phải `RUNTIME_PROVEN`; “chưa từng kiểm” của phần 107 vị trí là `CODE_DID` + `DOC_SAID`.

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Số cách đã thử | ≈ 386 tên (± ~15), 8 nhóm — cận dưới (chưa tính phương pháp gốc 107 vị trí của anh…) | PP §0, §7 · BDT dòng 1 · BU107 §0 #2 |
| Chuỗi số đo lại được sạch | 280 (tạo trước hạn hoặc trước giờ xổ, ≥ 30 ngày, đã bỏ 60 chuỗi trùng) | PP §7 · PPB [3] |
| Cách đứng đầu trong 280 chuỗi | z tiền +2,76 ⇒ p 0,472 · z trúng (`combo-no-token` MT) +2,42 (đến 28/11; đến 29/11: +2,37 — `mau_thuan_so.md` B3) ⇒ p ≥ 0,489 — mức may thường gặp | PPB [3] · MTS B3 |
| Official `/du-doan` 30/03→29/11 | 247/729 ngày-miền = 33,9% vs nền 34,0% (z −0,10) · tiền −123,0tr (z −1,07) | PP §2.3 · PB §2.5 · MTS A3 |
| Official theo 7 giai đoạn | không giai đoạn nào khác nền có ý nghĩa; tệ nhất 26/06→31/07, lúc chồng nhiều lớp ghi đè nhất (z −1,39 và −1,41) | PP §2.3 · PPB [4] |
| 10 lớp ghi đè official từng bật | lúc bật +7…+22 điểm (trong cửa sổ chọn) ⇒ đo tiến cả 10 âm hoặc về nền | PP §2.3–2.4 |
| `HYBRID_V1` — số **trong cửa sổ chọn** | gộp 3 miền 37,2% vs nền 31,8%, +176,3tr — phép gộp 3 miền đặt ra **sau** khi đã thấy MT đứng đầu ⇒ **không phải bằng chứng** (p 0,056 của "45 họ" cũng không dùng — MTS D1). **Phần chưa ai nhìn:** khối 07/05 → 30/06 +5,5tr (z +0,33); 7 tuần 11/05 → 30/06 z −0,01 ⇒ V11214 `MAY_RUI` | PP §4 · PPB [8] · CL:104 · MTS D1, D3 |
| Kiểm nguồn xổ 2020→2026 (V11212) | 305.667 giải · 90 phép đăng ký trước · 0/42 chiến thuật khai thác được | DL §3, A01 · DK §6 |
| Thiệt cài sẵn của lô | 2,0% mỗi lượt (797 lượt đài 01/08→29/11: −2,00% cả 3 miền) | PB §2.5 · RL-053 |
| Cỡ mẫu để thấy +5 điểm bạch thủ | ~590–775 ngày mỗi miền · ~240 ngày nếu gộp 3 miền | DK §3, §5 |
| Nhãn cơ chế lưu trong DB | 825/825 bundle cùng một nhãn ⇒ không tra được ngày nào chạy cơ chế nào | PP §2.1 · PPI |
| Phương pháp gốc 107 vị trí MB | chưa kiểm đúng đặc tả · 12 phép gần chỉ chạm 116/11.342 cặp vị trí (≈ 1%) | BU107 §0, §3 |

### Đã thử những gì

Số mục = số dòng phụ lục · bảng đếm = số tên trong ≈ 386.

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| **A00.** Phương pháp gốc của anh — 107 vị trí MB | 1 · không tính vào ≈ 386 | ghép 2 trong 107 chữ số bảng MB; xếp hạng theo lookback 15-30-60-90; lọc qua đuôi GĐB + G8 MN + MT; 1 con/ngày | chưa có số đo đúng đặc tả; 12 phép gần: bảng cầu −0,9 điểm (z −0,90), MB −3,1 điểm (z −1,97) [BU107 §0, §3] | **CHƯA KIỂM ĐÚNG ĐẶC TẢ** · kiểm bây giờ cần mã QD của anh (QD-085, cổng K4) |
| **A.** Cách ra số official `/du-doan` | 28 (A0–A27) · bảng đếm: 1 công thức lõi + 14 thành phần / cổng | bầu có trọng số `weighted_voting_wr` · PP-1 ×0,85 · roster QD-080 · bộ tối ưu trọng số | toàn kỳ 33,9% vs nền 34,0% (z −0,10); roster QD-080 bạch thủ z +1,36 (KHÔNG ĐẠT về trúng); trọng số tối ưu so với luật thô “nhiều phiếu nhất” −2,93 điểm (z −1,80 — chưa đủ mức kết luận, FU-400) [PP §2.3, §5.2 · MTS A3 · DL E01] | **không phát hiện lợi thế** (chưa chứng minh là không có — RL-043) · đang chạy |
| **B.** Mười lớp ghi đè official | 14 (B1–B14) · bảng đếm: 10 lớp | `specialist` MN · `nt_consensus` MT · `prior_region` MB · K11a / K15 lấy số lane | 10/10 âm hoặc về nền, vd `prior_region` MB 13,9% vs nền 23,8%; mô phỏng bỏ 5 lớp 35,6% vs thực tế 28,9% (McNemar 15/3, p 0,0075) [PP §2.4 · DL F04] | các lớp **KHÔNG ĐẠT** / không có lợi thế · tắt 5 lớp 01/08: đạt nhưng là phát hiện ÂM (về đúng nền, không tạo lợi thế) · `specialist` MN còn bật, **chưa được phép kết luận** (FU-183) |
| **C.** Model gộp, combo-super | 8 (C1–C8) · bảng đếm: 13 tên | `combo-super` (6 đời) · `combo-no-token` · `meta-learning` | z gộp 3 miền: smart-ml +0,37 · smart-ensemble +1,04 · combo-super +0,53 · meta-learning −0,52 (−135,3tr); `combo-no-token` MT +2,42 (đến 28/11; đến 29/11: +2,37) nhưng MN −0,13, MB −0,17; bỏ-một 0/21, thêm-một 0/44 [PP §3 · PPB [8] · MTS B3] | **KHÔNG CÓ LỢI THẾ** · `combo-no-token` MT **chưa được phép kết luận** (p ≥ 0,489) |
| **D.** Lane thử nghiệm có số trước giờ xổ | 31 (D1–D31) · 40 họ, 85 lane × miền; 5.005/16.320 dòng tạo sau hạn (loại) | `HYBRID_V1` · `ADAPTIVE_EXPLOIT_V1` · `DEHERD_V1` | `HYBRID_V1` gộp z +2,46 nhưng 7 tuần chưa ai nhìn z −0,01; `DEHERD_V1` z +1,42 (KHÔNG ĐẠT); bộ chấm lane đứng ~4 tháng (100% PENDING từ 09) [PP §4 · CL:104 · DL E28] | không lane nào có lợi thế đo được · `HYBRID_V1`, `ADAPTIVE_EXPLOIT_V1` **chưa được phép kết luận** |
| **E.** Bộ chọn · khuyến nghị · độ tin | 15 (E1–E15) · bảng đếm: ~22 tên | K10 / K13 · champion-selector · cổng lợi thế QD-013 · lớp độ tin · thẻ promote | K10/K13 z −1,18…+1,19; champion-selector gộp z −0,10; cổng QD-013 MB mở 7 ngày (z +2,05…+2,31) và độ tin MB CAO 11/21 (z +3,05) — cả hai không lặp ở MN/MT; thẻ promote 100% trúng vì nhãn = lượt này trúng [PP §5.1, §5.3 · DL A14, F16] | không cái nào có lợi thế đo được · cổng QD-013 MB và MB CAO **chưa được phép kết luận** · thẻ promote **vô nghĩa** |
| **F.** `/choi` — bảng vốn, cách chơi, bộ chọn tuần | 18 (F1–F18) · bảng đếm: ~95 tên | khoá phương pháp theo tuần · Output Final Lab 19 cách · khuyến nghị CHƠI / CÂN NHẮC / NGHỈ | bộ chọn tuần +0,81tr/ngày trong cửa sổ chọn ⇒ +0,013tr/ngày khi đánh thật (z +0,32); số khoá `/choi` +24,35tr (z +0,64); Output Lab MT +109,8tr trong cửa sổ (đã rút lại RL-059) ⇒ −59,1tr; khuyến nghị +123,47tr là số ảo (ghi từ giờ xổ trở đi) [PP §5.4 · PB §2.3 · PPC] | **KHÔNG ĐẠT** — ≈ ngẫu nhiên · số khoá **chưa được phép kết luận** · số “Bảng chơi theo khuyến nghị +79,4M” chờ rút lại (FU-466) |
| **G.** TOTAL / tổng hợp trên giấy và phép đo bundle khác | 15 (G1–G15) · bảng đếm: ~55 tên | TOTAL-V2 M0…M2s · đấu loại 15 phương pháp có hold-out · kiểm toán TOTAL V11116 | V11116: không phương pháp nào thắng M0 (M3 +2,84 điểm, p sau hiệu chỉnh 0,4611), M0 cũng không khác nền (z −0,35); M2s 35,7% vs M0 36,0% (n 381) [PP §5.2 · CL:4936–4983 · DL B04] | **KHÔNG ĐẠT** · chống bầy đàn chỉ đạt về quá trình (phân tán 0,47 → 0,61); tỉ lệ trúng: không phát hiện khác biệt (phép thiếu sức — chưa được phép kết luận) |
| **H.** Mốc giờ dự đoán, thói quen chọn số | 3 (H1–H3) | ML dự đoán lại cùng ngày · đuổi số vừa nổ hôm trước · “BT trượt → nổ miền khác” | dự đoán lại: trong cửa sổ chọn +13,1pp (z +2,40) ⇒ đo tiến +1,8pp (z +0,73); đuổi số −0,7pp (z −0,17); trượt → nổ miền khác 64% thật vs 64% mô phỏng ngẫu nhiên (p ~0,52) [PPC · DL B02, B03, G10] | **KHÔNG ĐẠT** · đuổi số **chưa được phép kết luận** |
| **I.** Phát lại · cứu số · tự chấm sau giờ xổ | 13 (I1–I13) · bảng đếm: ~120 tên | 18 phương pháp shadow P0 · 6 chính sách output phát lại · cứu số · Cohere rerank | chấm khi đã biết kết quả: `strongest_to_final_preservation` 100% (MB z +25,91); cứu số bản đầu rò dữ liệu tương lai (tự huỷ), bản sửa ≤ baseline; chính sách F 243 vs A 216 nhưng không lọc giờ tạo; Cohere 247 mẫu: giúp 0 · hại 0 [PP §5.5 · PPA · PPH] | **không dùng được để kết luận** · chính sách F **chưa được phép kết luận** |
| **J.** Grand Overhaul tháng 9 | 12 (J1–J12) · bảng đếm: ~16 tên | họ biến đổi chữ số F1–F4 · logistic ranker F5 · pool ứng viên | số trúng trong pool = ngẫu nhiên (MN z +0,32 · MT +1,16 · MB +0,14); F4 117.270 ô giữ 0; F5 thua cả baseline tần suất; J1–J3, J10, J11 chưa có số đo [PP §5.5 · DL F28, F29] | **KHÔNG ĐẠT** · không lên official |
| **K.** Phép kiểm tổng | 4 (K1–K4) | so cùng lúc 180 / 280 chuỗi và 45 họ · kiểm nguồn xổ 2020→2026 | 180 chuỗi (01/07→28/11): 5 chuỗi z tiền > 1,96 (ngẫu nhiên kỳ vọng ~4,5), p 0,129 / 0,179; 280 chuỗi p 0,472; 45 họ p 0,056 / 0,207 (phép gộp 45 họ đặt ra sau khi đã thấy MT đứng đầu — không dùng làm bằng chứng, MTS D1); nguồn xổ 0/42 [CL:94–96 · PPB [3], [8] · DL A01] | **KHÔNG ĐẠT** — mức may thường gặp · 45 họ **chưa được phép kết luận** · nguồn xổ `KHONG_CO_QUY_LUAT_KHAI_THAC` |

### Đánh giá

1. **Nguồn xổ không có gì để học** (0/42, bảng trên): đúng các nguồn mà các lane trông như có lời đã dùng — số về hôm trước, miền trước ⇒ miền sau (MN ⇒ MT −0,41% · MN ∪ MT ⇒ MB −0,19%) — đều ở mức hoà vốn [DL §3; DK §6].
2. **Nên mọi công thức chỉ sắp lại cùng một mớ phiếu:** bốc ngẫu nhiên trong nhóm số ứng viên (34,55%) và lấy số hạng 1 (33,10%) không khác nhau đo được (−1,45 điểm, n 423, z ≈ −0,6) — bước xếp hạng không mang thông tin [CL:4969–4982]; trọng số cao nhất chỉ hơn chia đều 1,28× ⇒ số ra cuối ≈ trung bình các phiếu [CL:3630–3632].
3. **Mỗi lần bật đều dựa vào cửa sổ chọn:** lớp ghi đè, Output Lab, TOTAL-V2, luật A → B, EV-gate, bộ chọn tuần… đều thắng trong cửa sổ chọn rồi về 0 hoặc âm khi đo tiến [bảng 2-F: PP §2.4; PPC; PB §2.3].
4. **Thước đo sai sinh điểm sáng giả** (10 loại chính ở Phần II.2; đủ 17 loại ở Phụ lục m02 bảng 2-G): `z = 2,81` của V10947 dùng nền 16,49% thay vì 35,1% (thước chuẩn cùng cửa sổ chỉ z +1,78); hợp luật dựng sau giờ xổ thổi phồng ~+12pp [DS §A3; MTS B3; PP §5.2].
5. **Cỡ mẫu không thể đủ** (bảng trên): lane chỉ chạy 120–200 ngày, nhiều thử nghiệm dựng cho 14–60 ngày [DK §3, §5].
6. **Lane trùng nhau nhiều:** 98/293 cặp lane cùng miền ra cùng bạch thủ ≥ 50% số ngày; đứng đầu đều là MT, đứng cuối đều là MN ⇒ may / rủi đi theo miền, không theo phương pháp [LC §4, §9].
7. **Về tiền:** lô thiệt cài sẵn 2,0% mỗi lượt; official −123,0tr (z −1,07), `/choi` +24,35tr (z +0,64), HYBRID +176,3tr (z +3,04 — số trong cửa sổ chọn, không phải bằng chứng; phần chưa ai nhìn z +0,33 / −0,01) — đều chưa vượt mức may rủi [PB §2.5; RL-053; MTS D3].
8. **Thứ duy nhất đạt ngưỡng là một phát hiện âm và vài phép đo quá trình** (tắt 5 lớp ghi đè · phân tán 0,47 → 0,61 · ra số đúng hạn 213/213) — không cái nào là tỉ lệ trúng hay tiền [DL §2.2].
9. **Phương pháp gốc của anh:** bước tìm «vị trí nào có chuỗi Trúng nhiều nhất» (đặc tả, trước 18/01) tự sinh “điểm sáng”: mô phỏng 300 lần trên kết quả giả lập ngẫu nhiên (không phải dữ liệu thật), cặp Top 1 trong 11.342 cặp trúng 17/30 ngày chỉ do may, ngày kế tiếp vẫn ~23,7% [BU107 §5].

### Điều anh cần nhớ

- Đã thử ≈ 386 cách, đo sạch 280 chuỗi cả đời: **không cách nào hơn ngẫu nhiên đo được** (cách đứng đầu p 0,47–0,49); trong cửa sổ chuẩn 01/07 → 28/11 còn 180 chuỗi (5 chuỗi z > 1,96, ngẫu nhiên kỳ vọng ~4,5; p 0,13–0,18) — cả hai cùng nói: may rủi [PP §0, §7; PPB [3]; MTS D1].
- Official `/du-doan` 8 tháng trúng 33,9% vs nền 34,0% (z −0,10); −123,0tr đúng cỡ thiệt 2% cài sẵn cộng may rủi. **Không phát hiện lợi thế** — chưa chứng minh tuyệt đối là không có lợi thế nhỏ (mẫu chưa đủ để thấy +3pp) [PP §2.3; MTS A3; RL-043].
- Bật thêm lớp cứu số chỉ làm tệ đi hoặc không đổi; tắt hết thì về nền [PP §2.3–2.4; DL F04].
- `HYBRID_V1`: số đẹp (+176,3tr gộp 3 miền, z +3,04) nằm **trong cửa sổ chọn** — không phải bằng chứng; phần chưa ai nhìn: khối 07/05 → 30/06 z +0,33, 7 tuần 11/05 → 30/06 z −0,01 ⇒ V11214 `MAY_RUI` [PPB [8]; CL:104; MTS D1, D3].
- Điểm sáng gần như đều từ cửa sổ chọn hoặc chấm sau khi biết kết quả; 12 số loại đó đã rút lại 29/11 (RL-054…065); `z = 2,81` của `combo-no-token` (đề xuất rút lại R4) và số HYBRID cũ (FU-473) **chưa rút — cấm trích như tín hiệu** [RL; MTS B3; CL:109–110].
- **Phương pháp gốc 107 vị trí MB của anh chưa từng được kiểm đúng đặc tả**; kiểm bây giờ là thử nghiệm mới nên cần mã QD của anh (QD-085 G1, cổng K4); bản bù khuyến nghị không mở, quyết định là của anh; kỳ vọng như bốc ngẫu nhiên (−2%) [BU107 §0, §6].

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m02 (tệp m02.md).*


---

## 3. Prompt cho model AI — mọi phiên bản và thay đổi

**Trả lời ngắn:** Từ 18/01 đến 29/11/2026, prompt (toàn bộ chữ gửi cho model AI mỗi lượt) có 63 mục thay đổi nội dung — 48 ở đường chính thức (đường ra số trên `/du-doan`), 15 chỉ ở lane thử — qua 39 nhãn phiên bản. Không lần nào làm tăng tỉ lệ trúng một cách đo được: 10 phép đo có đối chứng thì 0 đạt về trúng; ba lần "thắng lớn" từng công bố đều sụp vì cách đo. Prompt chỉ đổi được hành vi model (bớt chụm vào một số), không đổi được kết quả. Prompt hôm nay dài ~50–55 nghìn ký tự, tự mâu thuẫn ở 9–10 cặp câu, đứng yên từ 01/09.

> **Cách đọc.** *Lane thử / bóng* = chạy song song để đo, không bỏ phiếu · *bạch thủ* = 1 số · *nền* = tỉ lệ trúng nếu chọn ngẫu nhiên · *z* = độ lệch so với ngẫu nhiên, \|z\| dưới 2 coi như may rủi · *z cụm* = z có tính việc nhiều model cùng ngày không độc lập · *cặp bất đồng* = ngày một bản prompt trúng, bản kia trượt (cùng model) · *cửa sổ chọn* = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · *đo tiến* = đo trên ngày sau khi chốt cách làm · *dump* = in đúng prompt hàm đang chạy dựng ra · *trace* = sổ ghi từng lượt gọi AI (không lưu chữ prompt) · *lỗi câm* = model nhận chuỗi lỗi thay gói ngữ cảnh mà không ai hay · *phân tán* = số số chính khác nhau ÷ số model · "điểm" = điểm phần trăm · #n = mục n của Phụ lục m03 · «…» = nguyên văn lời anh.
>
> **Tầng (RM-12):** số tính lại từ DB/trace là `REPORT_PROVEN`; chữ "deploy" chỉ trích từ CHANGELOG (bước này chưa kiểm máy chủ) là `DOC_SAID`; **không thay đổi prompt nào đạt `RUNTIME_PROVEN` về tác dụng trúng.**

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Mục đã rà · thay đổi nội dung | **131** mục rà (107 + 20 ở tệp khác + 4 bù sau soát) · **63** mục thay đổi nội dung (48 chính thức · 15 lane thử; số lần đổi thật ≥ 63) · **39** nhãn phiên bản · **69** commit chạm `gpt_analyzer.py` | prompt.md §0, §3.1, §4; lich_su.md §4.3 |
| Phép đo có đối chứng/ngưỡng | **10 ⇒ 0 đạt về trúng** (1 đạt về phân tán) | prompt.md §5.1, §6; p04_out.json |
| 30 ô "thời kỳ prompt × miền × thước" | \|z\| lớn nhất **1,87**; ngưỡng cho 30 ô **3,14** (chỉ do may rủi, ô may nhất trong 30 đã kỳ vọng ≈ 2,1) | p04_out.json `THOI_KY_PROMPT`; prompt.md §5.1 |
| Sandbox gọi API thật | **206** lượt — không lượt nào có ý nghĩa thống kê về số chính | prompt.md §6 ý 1 |
| Độ phân tán (FU-287) | **0,474 → 0,583** (cùng cỡ đội hình); trúng cùng cửa sổ: MB −3,7 · MN −3,1 · MT +12,6 điểm, mọi \|z\| ≤ 1,04 | p04_out.json; DAO_SAU §C6 |
| Cỡ prompt | hôm nay (dump 29/11 19:34) MN **50.222** · MT **50.671** · MB **54.927** ký tự, dữ liệu xổ gốc chỉ **5,9–7,6%**; theo tháng từ 04/2026: **47.877–59.198** — "dọn" hàng chục lần mà gần như không ngắn đi | p03_out.json; prompt.md §2.1; p06_out.json |
| Token | **trung vị** ~**30,6 nghìn/lượt** (tháng 11; trung bình 06/05 → 29/11 ≈ 41,7 nghìn = 413,8 triệu ÷ 9.915) · **413,8 triệu / 9.915 lượt** (06/05 23:13 → 29/11), **58,3%** vào model chưa từng bỏ phiếu | p07_out.json; `tc45_09_out.json` (trace_cu E13) |
| Lỗi trong prompt đang chạy | **9** cặp câu ngược nhau (MN/MT) · **10** (MB) · **10** câu khuyên "chỉ ra 1 số" · **8** dấu số cũ tháng 3 · **2** số không tái lập (z −0,33 / +0,26) | p03_out.json; prompt.md §2.3 |
| Lỗi câm gói ngữ cảnh | **≈104 ngày** (26/04 16:49 → 08/08), **≥ 1.389** lượt; đường chính thức tháng 4–5: 0 lượt | trace_cu D1–D6, R7 |
| Đứng yên | nội dung prompt chính thức đứng yên từ **01/09** (~89 ngày); lane thử dừng từ **13/09** | prompt.md §3.2; #106 |

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---:|---|---|---|
| **A.** Thời kỳ đầu 18/01 → 28/03 | 27 | khung "pha Đảo gương / Giao trục" (#1) · Phase 12 "PYTHON TÍNH SẴN" (#7) · "CHÍNH SÁCH 7 LỚP" (#14) · khối gan (#17) · 3 ví dụ mẫu (#19) | lúc dựng **không đo**. Đo sau: gan 10–18 ngày trên 6,5 năm z MN +0,97 · MT +0,59 · MB +0,55; ví dụ mẫu dạy "phụ là biến thể" — MB trúng-ít-nhất-1 33,6% vs 40,3% | chưa từng chứng minh có ích; kỳ vọng +3–5% chưa bao giờ đạt · khối gan #17 **ĐÃ GỠ** 06/08, nhưng "GAN CAO"/"HOT" ở #18 **CÒN** · phần lớn **CÒN** |
| **B.** Chống bầy đàn, "BT North Star" 28/03 → 15/04 | 6 | "CONVERGENCE TRAP ALERT": "6/7 AI khác cũng sẽ chọn số này" (#29) · BT NORTH STAR (#31) · 4 khối SHADOW CONTEXT (#33) | không đo trước/sau; cảnh báo bắn ở 53,8% lượt | không đo được tác dụng · phần lớn **CÒN**; SHADOW CONTEXT chạy ở đường chính thức dù tên là "shadow" |
| **C.** 12W/16W, anti-trap, phase-first 16/04 → 30/04 | 10 | PHASE-FIRST (#34) · 3-LAYER 12W/16W (#35) · OWNER ANTI-TRAP theo trực giác của anh "đuôi đã ra ở miền trước cùng ngày → ít khả năng ra ở miền sau" (#37) | anti-trap đo tiến từ 10/08: 110 cặp, z +0,14 · PHASE-FIRST 34,0% vs chính thức 34,2% (không ghép cặp, chạm cả lượt lỗi câm) · "V20 day-1 MN +22,6pp" chỉ **1 ngày** | anti-trap **CLOSED_FAIL** (FU-397) nhưng vẫn **CÒN** · PHASE-FIRST "0 cải tiến, chỉ phình token", hợp đồng **TẮT** 25/06 · V20 day-1 **chưa được phép kết luận** · 3-LAYER **ĐÃ GỠ** 07/08 |
| **D.** Tháng 5 — prompt chuyên miền, bóng, D-2 | 16 | **V81 prompt chuyên miền** (#46) · "3 số → TỐI ĐA 2 số" theo lệnh anh 08/05 22:46 (#47) · lane bóng (#49–#51) · MN D-2 (#54) | V81 công bố MN +23,3 điểm — tính lại: **219/219 dòng tạo SAU giờ xổ** (z +2,57 chỉ vì đã thấy kết quả) · D-2: mẫu nhỏ, đo = 0 · lane bóng: không đo hiệu quả | V81 **ảo giác nhìn trước** (bác V10643), **DỪNG** · D-2 MN **BỎ** (QD-064) · "tối đa 2 số" là vệ sinh đúng, nhưng "top 3 optional" **VẪN CÒN** · lane bóng **DỪNG/TẮT** |
| **E.** Tháng 6 — doctrine MB chính thức, doctrine MN/MT bóng, lỗi câm | 6 | MB EXPERT DOCTRINE bật 05/06 (#60) · doctrine MN/MT A/B bóng (#62) · lỗi câm gói ngữ cảnh (#63) | doctrine MB (mô tả, không ngưỡng đăng ký trước): AI MB 16,4% vs nền 23,9% (z cụm −2,12) → 22,5% vs 23,8% (z cụm −0,27) · doctrine MN: 53 cặp, 12 bất đồng (thua 8, thắng 4), z −1,15 · MT: 50 cặp, 0 bất đồng | doctrine MB **hồi về trung bình từ một cái hố**, không phải lợi thế · **CÒN** · MN/MT **KHÔNG ĐẠT** (MN ngược chiều, MT vô hiệu) · lỗi câm vá 08/08; tác động lên so sánh model bóng 26/04 → 08/08: **chưa được phép kết luận** |
| **F.** Tháng 7 — khử bầy đàn, PROMPT_V2_AB, sandbox, RULES-FIRST | 11 | KHỬ BẦY ĐÀN (#66) · PROMPT_V2_AB_V1 (#68) · sandbox (#70, #72, #73) · A/B phụ lục (#71) · **RULES-FIRST** (#74) | khử bầy đàn: AI gộp 33,9% (nền 33,8%) → 34,5% (nền 34,2%), phiếu lại **tụ hơn** · V2_AB: 79 cặp, 32 bất đồng, z +0,71 · phụ lục: B 48,6% vs A 59,0% · RULES-FIRST 18/07–06/08: 33,3% vs nền 33,8% (n=60), z −0,08 | V2_AB **chưa được phép kết luận** (bỏ dở) · phụ lục **ĐÓNG** · RULES-FIRST "GẤP ĐÔI" 20,0% → 41,7% **đã rút lại** (V11012), **ĐÃ THAY** 07/08 · khử bầy đàn **CÒN BẬT**, làm nửa chừng |
| **G.** Tháng 8 — dọn lớn, đóng băng, prompt ba tầng | 21 | anh hỏi 02/08 ~16:5x «… Có khi nào do prompt không đúng không em? …» → V10959 (#77) · đóng băng QD-041 (#78) · gỡ gan/nóng/lạnh (#79) · **PROMPT BA TẦNG T-B** (#90) · bản đồ ngữ cảnh QD-067 (#92) | FU-284: MN +3,5 z +0,42 · MT +10,5 z +1,30 · MB −2,9 z −0,40 (RL-049) · T-B: 470 cặp, 141 bất đồng, z +0,76 | anh đúng: prompt gây hội tụ · đóng băng mà prompt vẫn đổi **6 lần trong 7 ngày** · FU-284 **chưa được phép kết luận** (bản đọc 20/08 **đã rút lại**) · FU-287 đạt về phân tán, **không về trúng** · T-B **KHÔNG ĐẠT** (FU-398); 3 mâu thuẫn gỡ ở lane **vẫn còn** ở đường chính thức · QD-067 **chưa thi hành** ở đường chính thức |
| **H.** Tháng 9 — ngữ cảnh thuần, rò prompt, dừng bóng | 5 | LLM_CONTEXT_ONLY_V2 "thuần ngữ cảnh" (#98) · rò prompt thử vào đường chính thức (#99) · nguyên mẫu ngoại tuyến (#101) | CONTEXT_ONLY_V2: 343 lượt, 32,1% vs nền 34,2% (z cụm −0,48) · bản cũ cùng kỳ: 314 lượt, 29,6% vs nền 34,2% (z cụm −1,18) — không ghép cặp, khác tập model · prompt "thuần" lại **dài hơn** (MN 54.121 vs 50.637) | **chưa được phép kết luận** · **DỪNG** 13/09 · nguyên mẫu chưa từng chạy live ("READY_FOR_NEXT_LIVE" **đã rút lại**, RL-035) · "token −74,7%" **đã rút lại** (RL-047) |
| **I.** Tháng 10–11 — đóng phép đo, đóng băng | 5 | đóng phép đo theo ngưỡng đăng ký trước (#103) · sàn ký tự gói ngữ cảnh FU-345 (#104) · QD-084/QD-085 (#106) | FU-398 \|z\| 0,76 · FU-397 z_MH −0,56 · FU-287 0,47 → 0,61 (0,61 bị thổi một phần do ít model) · lỗi gốc 64 ký tự: 0 lượt (đo lại 3.140 lượt) | FU-398 **KHÔNG ĐẠT** · FU-397 **CLOSED_FAIL** · FU-287 đạt (phân tán) · FU-345 **CLOSED_PASS** · từ 29/11 mọi thử nghiệm mới, kể cả thử prompt mới, cần mã QD của anh (QD-085 G1, cổng K4) |
| **J.** Bổ sung — tìm thấy ở tệp nguồn khác | 20 | độ sâu thống kê bị ghi đè 15/30/30 ngày (#109) · `learned_weights` (#111) · roadmap Notion kỳ vọng tổng +15–20% (#118) · DEHERD_V1 ở tầng chọn số (#124) · không có cổng máy cho "hai câu bảo ngược nhau" (#126) | `learned_weights`: **trong mẫu** TB +9,20 nhưng **dữ liệu giữ lại** TB −6,98 (n=23) vs đối chứng +0,27; 0/33 ứng viên qua hiệu chỉnh nhiều phép thử (Šidák) · DEHERD_V1 đo tiến 368 ngày-miền: 37,5% vs nền 34,1%, z +1,42 · phần lớn chưa từng đo tác dụng | DEHERD_V1 **KHÔNG ĐẠT** · roadmap Notion không pha nào đạt, **HẾT HIỆU LỰC** (QD-085) · phần lớn **CÒN** |
| **K.** Bổ sung sau soát — trace cũ 03/04 → 31/05, token tháng 5 | 4 | trace cũ còn đủ 2.880 lượt, 0 dòng hỏng (#128) · token có bản ghi từ 06/05 23:13 (#129) · USD trong trace là mã tự ước tính, không phải hoá đơn (#130) · ~15 ngày PB-18.0 chạy mà git không có bản mã (#131) | không có phép đo tỉ lệ trúng ⇒ không áp nền/z | chữ prompt tháng 4–5 **chưa kiểm được**, không dựng lại được nữa · CHANGELOG §V11031/§V11032 ghi lỗi câm "67 ngày", thật ra ≈104 ⇒ cần mục rút lại trong `docs/SO_RUT_LAI.json` (chưa có) |

### Đánh giá

1. **"Không phát hiện tác dụng"** (RL-043) — không phải "đã chứng minh bằng đúng nền"; cỡ mẫu đã có chỉ loại trừ được chênh lớn.
2. **Nguồn xổ không có quy luật:** V11212 kiểm 305.667 giải (01/01/2020 → 28/11/2026), 90 phép đăng ký trước ⇒ **0/42** chiến thuật có lợi thế (16 đã loại trừ tới mức hoà vốn · 26 chưa đủ mẫu để loại trừ). Prompt nào cũng chỉ là cách khác để chọn số ngẫu nhiên (DUC_KET §6).
3. **Phép đo thiếu sức từ lúc dựng:** T-B cần ~943 cặp bất đồng, có 141 · PROMPT_V2_AB cần ~246, có 32 · RULES-FIRST cần n≈82 mỗi cửa sổ, có 30 và 24 · thấy +5 điểm bạch thủ cần ~590–775 ngày mỗi miền, cửa sổ dựng chỉ 14–60 ngày (p04_out.json; DUC_KET §3.2) — đây là CỠ MẪU CẦN, không phải kết quả đo (PRJ-SELECTION-WINDOW không áp dụng).
4. **Đo sai chỗ:** đo ngay sau chuỗi xấu (RULES-FIRST trước đó −14,1 điểm dưới nền; doctrine MB trước đó z cụm −2,12) hoặc trên chỗ đã nhìn thấy (V81: 219/219 dòng sau giờ xổ; gan hội tụ +11,5 điểm **trong** cửa sổ đào luật — đã rút lại).
5. **Đổi nhiều thứ cùng lúc:** 6 lần đổi trong 7 ngày đóng băng; FU-284 đo gộp 3 biến ⇒ không tách được nhân quả.
6. **Prompt tự mâu thuẫn ⇒ phép đo mất nghĩa:** 9–10 cặp câu ngược nhau; kể cả T-B thắng cũng không có đường đưa vào đường chính thức.
7. **Cùng đọc một prompt thì chụm lại:** model đọc prompt trùng bạch thủ ~24–27% (≈24–27 lần kỳ vọng ngẫu nhiên 1% — thước QUÁ TRÌNH: mức trùng số giữa các model, không phải tỉ lệ trúng); 19 model AI chỉ cho 6,7 ý kiến/lượt (0,35/model) so với ML 0,60 (#77, #123).
8. **Cái được là vệ sinh, không phải trúng:** "tối đa 2 số", sửa sự thật về đài/tiêu đề, vá lỗi câm (08/08) và WEEKDAY SCAN, prompt tất định, D-1 hết thiên vị số nhỏ, gỡ 2 mệnh lệnh mồ côi, vân tay prompt.
9. **Cái giá:** prompt chiếm ~75–80% token mỗi lượt; tháng 5 có 9,0 triệu token (18,4%) đổ vào lượt bóng chỉ nhận chuỗi lỗi; ≥6 bảng đo prompt vẫn ghi hằng ngày (#107).
10. **Chọn phương án nào cho prompt — kết luận của bài:** không sửa prompt riêng. Nếu anh ký **câu 14a** (chỉ model miễn phí) ⇒ bỏ hẳn LLM khỏi đường ra số
    (= phương án D của bản kiểm kê) — prompt hết mâu thuẫn vì không còn model nào đọc nó. Nếu **không** ký 14a ⇒ prompt giữ nguyên (= phương án C) và
    9–10 cặp câu tự mâu thuẫn **vẫn nằm trong prompt đang chạy**. Phương án A của bản kiểm kê (prompt tối giản ~6–8 nghìn ký tự, `prompt.md` §7 ghi là
    khuyến nghị, cần mã QD của anh, làm sau G4) **không có trong Phần III** — bản thiết kế final không xét nó; nếu anh không ký 14a mà muốn bỏ mâu thuẫn
    thì A là đường còn lại. Không phương án nào hứa tăng trúng. (`scratchpad\tong_ket\prompt\prompt.md` §7)

### Điều anh cần nhớ

- **Chưa đo được lần nào prompt làm tăng tỉ lệ trúng:** 10 phép đo có đối chứng ⇒ 0 đạt (các phép thiếu sức: T-B có 141 / ~943 cặp cần); 30 ô đều \|z\| ≤ 1,87 (ngưỡng 3,14).
- **Ba lần "thắng lớn"** (V81 +23,3 điểm · RULES-FIRST "gấp đôi" · doctrine MB) **đều là lỗi cách đo** — đừng trích lại; V81 đã bị bác (V10643), "gấp đôi" đã rút lại (V11012).
- **Prompt đổi được hành vi; chưa đo được nó đổi kết quả:** bớt chụm (0,474 → 0,583); bị ép thì 35,8% lựa chọn rơi vào danh sách luật, nhưng số thật nằm trong danh sách chỉ 12,4% ≈ nền.
- **Đừng tin chữ "đã gỡ" trong tài liệu** (gan/nóng/lạnh, 3 mâu thuẫn T-B, câu khuyên ra ít) — dump 29/11 cho thấy vẫn còn; nhãn PB-20.1 che ≥ 5 nội dung khác nhau.
- **Từ 29/11, mọi thử nghiệm mới — kể cả thử một prompt mới — phải có mã QD của anh (QD-085 G1, cổng K4); đường dự đoán đóng băng từ 27/11 (QD-084 khoản 4).** Không còn lane thử prompt nào.
- **Sổ trace 03/04 → 31/05 chỉ còn một bản** (11,7 MB, trên máy dev) — nên giữ riêng trước mọi đợt dọn `artifacts/live_sync`.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m03 (tệp m03.md).*


---

## 4. Quy luật «soi cầu», luật đào và thống kê

**Trả lời ngắn:** Đã thử **104 họ quy luật** trên hàng trăm nghìn luật/ô; riêng anh tự nêu ít nhất 52 giả thuyết. **Không họ nào giữ được lợi thế khi đo tiến** (chấm trên những ngày *sau* khi đã chọn luật): bộ luật tuần đang chạy ra MN +0,1 · MT +1,7 · MB −6,2 điểm — MB còn kém chọn bừa. Lý do gốc: kiểm thẳng 7 năm kết quả xổ (V11212, 90 phép đăng ký trước) không thấy quy luật nào khai thác được, nên không luật soi cầu nào hơn được ngẫu nhiên. Dù vậy, mã vẫn để luật cộng điểm vào số official ở 4 chỗ, chưa ai đo ảnh hưởng.

> **Cách đọc:** **bạch thủ** = 1 số · **song thủ** = 2 số · **nền** = tỉ lệ trúng nếu chọn ngẫu nhiên, tính theo ngày (ngày nhiều đài nền cao hơn) · **điểm** = điểm phần trăm · **z** = độ lệch so với ngẫu nhiên; trị tuyệt đối dưới 2 coi như may rủi · **cửa sổ chọn** = những ngày đã dùng để chọn luật — số đo trong đó **không phải bằng chứng** · **kiểm đa phép** = hiệu chỉnh khi thử nhiều ô · **may nhất trong K** = thử K cách thì cách tốt nhất vẫn trông đẹp dù chỉ là may · n nhỏ ⇒ "chưa được phép kết luận" · mã A5, B3… = dòng của Phụ lục m04 (có nguồn).

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Họ quy luật đã thử · đạt khi đo tiến | **104** = 75 (tệp kiểm kê; `bang_da_thu_bao_nhieu.md` lấy 75 làm số chính) + 21 (tìm thêm khi soát) + 8 (anh tự nêu) · đạt khi đo tiến: **0** | m04 §4.1 |
| Luật / ô đã đem so | 285.696 luật quét (11 đợt đào nghiên cứu) · 0/153.228 luật qua kiểm đa phép · 0/117.270 ô "đại số chữ số" · 36 lần đào tuần × 2.908 tổ hợp, giữ 105 (không cộng dồn được) | CHANGELOG §V10672 · §V10673 · §V11182 · §V11002 |
| Bộ luật tuần đang chạy, đo tiến 07/08 → 28/11 | MN +0,1 (z +0,07) · MT +1,7 (z +0,78) · **MB −6,2 (z ≈ −2,37), kém nền**; trong cửa sổ chọn +15,0 / +19,3 / +24,1 — không phải bằng chứng | m04 A5, A6 · `q03_v11195_do_lai_luat_out.txt` |
| 28 luật "BH-pass" (V10668) | 2.387 ô → 268 → 232 → 28; lịch sử +13,0 → +4,0 khi dùng nền đúng → **đo tiến −0,4 (n 728, z −0,22)** | m04 B3 · `q05_out.txt` mục A |
| Ảo giác nền theo số đài | nền 1 số MN thứ Bảy (4 đài) 51,1%, ngày khác ~41%; "GĐB MB → MN/MT thứ Bảy" báo +12,1, nền đúng chỉ **+2,7 (z +1,06)** | m04 §4.2, B1 · `q08_out.txt` mục 2 |
| Rò dữ liệu bảng `v10829` | 585 số ghi lại *sau* lần đào: +11,5 (z +5,37) · 1.001 số sạch: **−0,2 (z −0,16)** | m04 §4.4 · `q07_out.txt` |
| Kiểm nguồn xổ 7 năm (V11212) | 305.667 giải, 01/01/2020 → 28/11/2026 · 90 phép · **0 khai thác được**; trong 42 phép độ nâng: 16 đã loại trừ (hoà vốn lô cần trúng hơn nền ≥ +2,04%), 26 chưa loại trừ được, không có dấu hiệu | m04 §4.6 · `kiem_nguon_xo_THAT_V11212.txt` |
| Phép đo có ngưỡng ghi trước, quá ngày đọc | 10 phép: 8 có bản đọc cuối (đều không đạt hoặc chưa được phép kết luận) · **2 chưa có** (H3b V10804, rule-adoption V10805); V10806, V10808 cũng chưa có | m04 §4.5 · `mau_thuan_so.md` dòng P22 |
| Luật còn chạy, còn cộng điểm | 4 chỗ cộng điểm vào số official, lớn nhất "CHỐT GẤP" +0,40 mỗi đuôi hội tụ, không có trần · 15 lịch luật chạy (29/11 chiều) → 13 sau G2a 22:49 (dừng `_v10803`, `_v10821`; tầng `DEPLOYED` — crontab đọc lại khớp từng byte) | m04 §4.8 · `combo_super.py:1987` · commit `0ce2678` · `docs/g2_20261129/g2a_cai_20261129_dau_ra.txt` [3] |
| Số / câu phải rút lại | đã rút lại: RL-002 · RL-035 · RL-049 · RL-055 · RL-058 · RL-064 · RL-065; **≥ 15** số/câu cần rút lại tại chỗ gốc, chưa có mục RL | m04 §4.9 · `SO_RUT_LAI.json` |

*Tầng (RM-12):* số đo REPORT_PROVEN (trích, không đo lại) · "4 chỗ cộng điểm" CODE_DID (đọc mã; kho trùng máy chủ ⇒ DEPLOYED), **chưa** RUNTIME_PROVEN · "G2a đã dừng job" `DEPLOYED` (lượt cài 22:49:04 đọc lại crontab từ máy chủ, khớp từng byte — `docs/g2_20261129/g2a_cai_20261129.json`), **chưa** RUNTIME_PROVEN (kiểm sống 30/11, FU-469).

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| 4A · Đào luật tự động và các tầng dùng luật | 27 | đào luật tuần (đang chạy); TOTAL-V2 "M2s"; điều kiện A→B; "CHỐT GẤP" | luật tuần MN +0,1 · MT +1,7 · MB −6,2 (A5); luật thật vs luật giả ở MB 65 vs 97, z −2,24 — luật giả còn hơn (A7); M2s −0,26, z −0,09 (A16); A→B 34,1% vs nền 34,0% (A17) | **KHÔNG ĐẠT**. Nhãn STRONG không hơn LIMITED (A4); 6.691/9.396 dòng chấm luật không xác minh được (A8); CHỐT GẤP: phép đo duy nhất đã tự rút lại, vẫn cộng điểm (A20). Rút lại: RL-002 · RL-055 · RL-064 |
| 4B · Ma trận luật liên miền theo thứ | 9 | 28 luật "BH-pass"; "GĐB MB D-1 → MN/MT thứ Bảy"; "luật vàng" thứ 6/7/CN | 28 luật −0,4, z −0,22 (B3); 11 ứng viên −0,5, z −0,17 (chấm 11 ô, chưa đúng 9 ô đăng ký) (B8); 0/153.228 luật qua kiểm đa phép (lịch sử, B9) | **KHÔNG ĐẠT** — ảo giác do nền + chọn lọc; sổ V10626 không có bản đọc (B6); B1, B3, B8 cần rút lại, chưa có mục RL |
| 4C · Soi cầu liên miền ("BẢNG CẦU") | 6 | đào cầu mở rộng; bảng cầu 105 cầu (đang chạy) | 2.317 lượt: 33,1% vs nền 34,0%, z −0,90; bỏ dòng ghi sau giờ xổ: z −1,03 (C5); cầu gắn đài nửa học → nửa thử MB 48 → 23%, dưới nền 24 (C1) | **KHÔNG ĐẠT** — quá khớp; không có chu kỳ tuần (C4); "rank1 +22pp" cần rút lại, chưa có mục RL (C6) |
| 4D · Họ giải đặc biệt (GĐB) | 6 | GĐB MB đảo 2 số đầu (anh nêu: 96763 → 69); GĐB xuôi (26890 → 26); phối 31 điều kiện | GĐB đảo n 135: 20,7% vs 23,7%, z −0,82 (D1); GĐB xuôi n 133: −4,2, z −1,13 (D5); "số về miền trước dễ về MB" trên mọi số (lịch sử) = đúng nền (D4) | **ĐÓNG / KHÔNG ĐẠT** — GĐB đảo đóng đúng ngưỡng **agent đăng ký trước** ngày 17/07 (V10816, ghi sẵn trong view: "≤ ~28% ⇒ đóng"); anh chưa ký riêng ngưỡng này; vài nhánh n < 15 chưa được phép kết luận (D3, D5) |
| 4E · Gan · nóng/lạnh · lô rơi · bạc nhớ · số hay về · chu kỳ | 11 | gan hội tụ (FU-394); gan/nóng/lạnh trong prompt (gỡ 06/08, QD-037) | luật gan 816 lượt (có phần chấm lùi): 34,3% vs 34,0%, z +0,18 (E3); 7 năm: lô rơi gộp +0,17% · bạc nhớ −0,96% · 41/41 đài không lệch (E8–E10) | **ĐÓNG**. Lô rơi, bạc nhớ, số hay về, gan 2–9 ngày **đã loại trừ khi gộp 3 miền** (từng miền riêng còn "chưa loại trừ": lô rơi MB [−2,13; +3,15] · bạc nhớ MN, MT · số hay về MN, MT · gan 5–9 cả ba miền); nóng/lạnh, gan ≥ 10 ngày chưa loại trừ được — không có dấu hiệu, **chưa được phép kết luận** (E5, E6); sau gỡ gan: chưa được phép kết luận, số MT công bố 20/08 đã rút lại (RL-049) (E2) |
| 4F · Nguồn D-1/D-2 · số thua · liên miền cùng ngày | 8 | D-2 cho MN; "số thua hôm qua về lại"; đuôi G2 MB → MN/MT | D-1 + D-2 cho MN +0,031 điểm, khoảng tin cậy 95% [−0,202; +0,265] (F3); sổ cái số thua net +1 / −6 (F4); lane "khai thác" ⇒ may rủi (F5); miền trước ⇒ miền sau 7 năm −0,28% (F7) | **Không có lợi thế**; D-2 "KHÔNG KHẢ THI" (QD-064); G2 MB "KHÔNG CÓ", đóng V11197 (F6); H3b không có bản đọc — **vẫn treo** (F8) |
| 4G · Biến đổi chữ số (đảo, đầu-đuôi, tổng, ±1) | 4 | biến đổi chữ số V10610; "Đảo Gương / Giao Trục ±1" trong prompt | chưa có đo tiến riêng; phản thực tế 9.211 dòng: net −1.308 (G1); "trượt ±1 có hàng xóm về" 65,7–86,5% nhưng phép rỗng cũng 67–89% (G3) | **HẠI** hoặc ảo giác tần suất; họ IDENTITY/REVERSE/COMPLEMENT/+1 khai tử (G2) |
| 4H · Điều kiện · lớp đè · chống đuổi số | 4 | 5 lớp đè bạch thủ; chống "đuổi số vừa nổ" (vụ số 51) | MB d_w06 −10,8 (z −1,46) · MB prior_region −9,9 (z −1,66) · MN specialist +2,2 (z +0,57) (H1); đuổi 35,2% vs không đuổi 35,9%, z −0,17 (H2); ACCEPT 22,7% vs nền 23,8% (H4) | **Không lớp nào có lợi thế**; hai lớp MB/MT tắt 12/07; chống đuổi số chưa được phép kết luận (đóng theo QD-085), "BIAS THẬT" đã rút lại (RL-058) |
| 4I · Bổ sung khi soát | 21 | "107 vị trí" (phương pháp gốc của anh); "đại số chữ số"; "đuôi 1 MB + hàng chục ngày mai"; thưởng số ≥ 3 nguồn | đại số chữ số 0/117.270 ô qua kiểm đa phép (I14); V10792 0/100 ô qua (I5); ô 3 nguồn 26,5% vs 33,4%, đo trên 90 ngày đã qua — đo lại trên VPS (V11010, RM-13): n 302, z −2,54 (bản local n 294, z −2,51) (I4); luật song thủ theo thứ ngược chiều luật, z −1,75 (I20) | **Không họ nào có lợi thế**; "107 vị trí" chưa từng đo đúng đặc tả (I1); "echo THẬT", "intuition CONFIRMED" n nhỏ — chưa được phép kết luận, chưa rút lại (I6, I7); RL-035, RL-065 đã rút lại; phần nhân điểm nóng/lạnh trong combo-super vẫn chạy, chưa từng đo (I16). Chưa từng thử: chạm, lô câm, cầu Pascal, cầu lật/kẹp/thông, lô kép, ngũ hành/con giáp/sổ mơ, nuôi lô/gấp thếp (I21) |
| 4J · Họ anh tự nêu (bổ sung sau soát) | 8 | luật cross-region anh ghi trên Notion 12/02; cửa sổ 4W–16W; bộ ba đuôi 869; soi cầu chéo miền 58/66/83 | chống bẫy "miền trước đã về" z +0,14 (J3); số thua miền trước → miền sau: MT z +0,54 · MB z −1,04 (J4); bộ 869: ô cao nhất dưới ngưỡng may nhất trong K = 225 (J7); 58/66/83: MN + MT phủ sẵn 67/100 đuôi, bản hẹp 0/18 tổ hợp đạt z ≥ 1,96 (J8) | **Không có lợi thế**; không cửa sổ nào cho lợi thế (J2); khối chống bẫy vẫn còn trong prompt, FU-461 hẹn gỡ (J3); J1 (N = 5), J6 (chỉ có số trong mẫu) chưa được phép kết luận |
| 4.11 · Giả thuyết anh tự nêu (G01–G52) | 52 | số thua hôm qua (nêu ≥ 9 lần) · gan (≥ 8 lần) · GĐB đảo · bộ đuôi 869 | 0/52 thắng chọn bừa ngoài mẫu; gần nhất `MT_HYBRID_V1`: trong mẫu z +3,01, 7 tuần ngoài mẫu z −0,01 ⇒ may rủi | đúng sự việc, không khai thác 11 · số không ủng hộ 26 · anh đúng 4 (đều không phải cách chọn số thắng) · cả hai một phần 3 · chưa được phép kết luận 3 · chưa kiểm 3 · câu hỏi đã trả lời 2 |
| 4.12 · Lần anh bắt lỗi cách đo (M01–M57) | 57 | phải chấm ở mức lô (M12); luật lấy MT cùng ngày đoán MN — 266/2.387 ô dùng dữ liệu tương lai (M14); nền bộ k số (M44) | không phải phép đo trúng — là đo có đúng không | **anh đúng 43** · agent đúng 9 · cả hai một phần 3 · câu hỏi 2 — chủ yếu là lỗi đo của agent. 184 dòng luận điểm của 8 bảng giai đoạn đã ánh xạ hết: 65 giả thuyết · 54 bắt lỗi · 39 quy trình · 26 agent tự nêu (m04 §4.13) |

### Đánh giá

1. **Không họ nào được** (0/104 đạt khi đo tiến). Mọi số "đẹp" đến từ sáu cơ chế:
   - ① **Đo trong cửa sổ chọn:** luật tuần +15,0 / +19,3 / +24,1 → đo tiến +0,1 / +1,7 / −6,2 (A5, A6).
   - ② **Nền trung bình bỏ qua số đài:** 28 luật +13,0 → +4,0 → −0,4 (B3); GĐB thứ Bảy +12,1 → +2,7 (B1).
   - ③ **So hàng nghìn ô rồi nhặt ô đẹp nhất:** nếu 2.908 tổ hợp đều là nhiễu, con tốt nhất vẫn có z ≈ +3,58 (A3); ô "đại số chữ số" tốt nhất +37,37 điểm, trong khi ngẫu nhiên đã kỳ vọng ~1,7 ô như thế (I14).
   - ④ **Bảng ghi lại sau khi biết kết quả:** +11,5 (z +5,37) → phần sạch −0,2 (A18); hợp luật dựng sau giờ xổ thổi phồng ~+12 điểm (A15).
   - ⑤ **Thước không có nền:** cổng ≥ 55% dưới mức ngẫu nhiên của 71/105 luật nên 104/105 luật tự "đạt" (A9).
   - ⑥ **n nhỏ đọc thành "có thật":** "echo THẬT" n 33–50, doctrine A/B 13 ngày, kiểm toán 01/05 trên 15 ngày — phép rộng hơn đều không ủng hộ (I6, A12, J4).
2. **Gốc rễ:** nguồn xổ 7 năm không có quy luật khai thác được (V11212). Muốn thấy lợi thế +5 điểm ở bạch thủ cần ~590–775 ngày mỗi miền (~240 ngày nếu gộp 3 miền, đăng ký trước); phép đo của hệ chỉ dựng 14–60 ngày, hai sổ luật lớn nhất 90 ngày (`DUC_KET_HE_DU_DOAN_20261127.md` §3, §5).
3. **Cái làm được:** bộ đo cuối cùng bắt được các ảo giác (GĐB đảo đóng đúng ngưỡng agent đã đăng ký trước 17/07 — anh chưa ký riêng ngưỡng này; Đợt 2b phản biện độc lập 10/10 đồng ý nhãn) — nhưng **muộn**: 10 phép quá ngày đọc, ≥ 15 số/câu chưa rút lại.
4. **Cái mất thật:** thời gian của anh và chi phí máy; ảnh hưởng của 4 chỗ cộng điểm lên bạch thủ official chưa từng đo (cần chạy khô trên bản sao). Gỡ luật không làm tỉ lệ trúng tăng, cũng không có bằng chứng sẽ làm giảm.

### Điều anh cần nhớ

- **0/104 họ quy luật giữ được lợi thế khi đo tiến.** Bộ luật tuần đang chạy: MN +0,1 · MT +1,7 · **MB −6,2 điểm (kém bốc ngẫu nhiên)**; các số +15 / +19 / +24 là đo trên chính những ngày đã dùng để chọn luật. Trong 52 giả thuyết anh tự nêu, 11 lần anh nhìn đúng sự việc (GĐB đảo 96763 → 69, bộ đuôi 869, 58/66/83…) nhưng cả 11 về nền khi đo trên ngày khác.
- **Gốc rễ:** 7 năm kết quả xổ không có quy luật khai thác được — lô rơi, gan 2–9 ngày, bạc nhớ, số hay về, miền trước ⇒ miền sau, đài A ⇒ đài B đã bị loại trừ **khi gộp 3 miền** (từng miền riêng nhiều phép vẫn "chưa loại trừ" vì mẫu chưa đủ — không phải tín hiệu).
- **Luật vẫn cộng điểm** vào số official ở 4 chỗ (CHỐT GẤP +0,40, không có trần), còn 15 lịch chạy (29/11 chiều; còn 13 sau G2a 22:49 — `DEPLOYED`, kiểm sống 30/11 còn chờ FU-469); ý định tắt (D2, gói 21/08) bị bỏ ngang. Guard `_v10648` tự đào lại luật nếu chỉ tắt job tuần.
- **Còn treo:** H3b, rule-adoption, V10806, V10808 chưa có bản đọc · ≥ 15 số/câu cần rút lại · "107 vị trí" chưa kiểm đúng đặc tả (kiểm bây giờ phải có mã QD theo QD-085) · FU-456 (lần đào 30/11 00:30) — chưa kiểm · FU-469 (kiểm sống G2a: log 15 job không có dòng mới sau giờ cài) — chờ; G2a hiện ở tầng `DEPLOYED`.
- **Anh và số đo:** anh bắt đúng lỗi đo 43/57 lần; 30/52 giả thuyết anh phải nêu lại ≥ 2 lần vì kết luận không được báo lại bằng lời của anh (ví dụ `KILL` 30/05 về đuôi giải nhì MB). Chính anh đã tự hạ giả thuyết số thua hôm qua: «…số ngày hôm qua có khả năng ra lại hôm sau là bình thường chỉ là yếu tố + điểm đừng quá ưu tiên…» (09/07 17:32, CC_V10790:9) — khớp số đo về sau.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m04 (tệp m04.md).*


---

## 5. Model — mọi model đã dùng và model nào chuẩn nhất

**Trả lời ngắn:** Anh hỏi «… tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v...» (29/11 ~19:18): **không phát hiện model nào chuẩn hơn chọn số ngẫu nhiên.** Trong 63 model đã dùng, đứng đầu gộp 3 miền là `claude-opus-4-6`: bạch thủ (1 số) trúng 169/455 ngày-miền (một miền trong một ngày) = 37,1%, nền (tỉ lệ trúng nếu chọn ngẫu nhiên) 34,1%, z +1,41 (z = độ lệch so với ngẫu nhiên; |z| dưới 2 coi như may rủi). Đã so 19 model (19 = model có ≥ 60 ngày-miền official khi gộp 3 miền) thì model cao nhất kiểu gì cũng trông đẹp — nếu cả 19 cùng chọn bừa, model cao nhất vẫn đẹp bằng hoặc hơn thế với xác suất 0,716; ô đẹp nhất của một model ở một miền (`combo-no-token` MT, z +2,37) cũng chỉ là may ("may nhất trong 54 ô", mô phỏng giữ tương quan: p 0,376 · cận trên Bonferroni ×54: 0,609 — cả hai > 0,05). Model trả tiền **không phân biệt được** với model miễn phí (+0,86 ± 1,47 điểm, z +0,59 — khoảng tin cậy 95% ≈ −2,0 … +3,7 điểm), và mọi lần thêm/cắt/thăng model đều dựa trên nhiễu.

### Con số chính

*Cách đọc:* official = luồng chính, bỏ phiếu ra bộ số `/du-doan` · shadow = chạy thử, không bỏ phiếu · cửa sổ chọn = khoảng ngày đã dùng để chọn model, số đo trong đó không phải bằng chứng · số gốc = số model thật sự đưa ra, trước khi hệ tự đổi (BT SWAP) · WR = tỉ lệ thắng theo thước cũ, không có nền · “tr” = triệu đồng theo thước chuẩn 50 điểm/số/đài, chỉ để so, **không phải tiền anh đã đánh**. Tầng (RM-12): `REPORT_PROVEN` — đo lại, chỉ đọc, trên DB production ngày 29/11; số theo bản phản biện độc lập; bản kiểm kê cùng kết luận.

| con số | giá trị | nguồn |
|---|---|---|
| Model đã dùng | **63 tên**: 57 có số trong DB (17.646 dòng, 29/01 → 29/11) + 6 chỉ đăng ký; kể cả 9 mã chỉ gọi thử là ≥ 72 mã. Nay bỏ phiếu 11/11 mỗi miền | `model.md` §1 mục 1, §3; `bang_da_thu_bao_nhieu.md` dòng 5 |
| Đứng đầu gộp 3 miền (bạch thủ, official, số gốc; 19 model có ≥ 60 ngày-miền) | `claude-opus-4-6` 169/455 = 37,1% / nền 34,1%, z +1,41; hạng hai `gemini-2.5-pro` 36,9% / 34,2%, z +1,38; hạng 3–5: `combo-no-token` +1,14 · `smart-ensemble` +0,99 · `deepseek-reasoner` +0,69; “may nhất trong 19” p **0,716** — cả bảng nằm trong mức may, **không dùng để chọn model** | `pb_model.md` §4 L2, §6; BU `co_che_bt_swap_v105.md` §6.3 |
| Ô cao nhất · đầu bảng từng miền | `combo-no-token` MT 41,9% / 35,2% (279 ngày), z +2,37, “may nhất trong 54” (mô phỏng giữ tương quan, 10.000 lượt) p 0,376 · cận trên Bonferroni ×54 = 0,609 — cả hai > 0,05 ⇒ **chưa được phép kết luận**; MN `claude-opus-4-6` +1,77 · MB `smart-ml` +1,19 | `p12_bang.md` P2, P3; `p04_TRON_giu.json` `chuoi` |
| 16 phép “may nhất trong K” · ô vượt ngưỡng | p 0,376 → 0,897 (số gốc 0,375 → 0,903), không phép nào dưới 0,05; 120 ô (kể cả shadow): 2 ô z > +1,96 (chọn bừa kỳ vọng 3,0–3,2) · 3 ô z < −1,96 (kỳ vọng 2,72) | `p12_bang.md` P3; `model.md` §6; BU `co_che_bt_swap_v105.md` §6.3 |
| LLM trả tiền − ML miễn phí, cùng ngày-miền | +0,86 điểm (±1,47), z +0,59, 817 ngày-miền; từ 14/09 +2,13 (±2,55), z +0,83 | `model.md` §6 |
| Ổn định thứ hạng | tương quan nửa đầu ↔ nửa sau −0,068 (số gốc −0,104); 45/92 chuỗi giữ cùng dấu | `model.md` §7; BU `co_che_bt_swap_v105.md` §6.6 |
| Bộ số official `/du-doan` | 247/729 = 33,9% / nền 34,0%, z −0,10; bạch thủ −123,0tr · lô 2 số −94,1tr | `model.md` §9; `mau_thuan_so.md` mục A3 |
| n cần để thấy +5 điểm ở một ô | MN 774 · MT 729 · MB 591–592 ngày; ô dài nhất có 288–289 ngày | `model.md` §1 mục 5; `mau_thuan_so.md` mục E1 |
| Chi phí (sự thật, không phải tiêu chí chọn) | ≥ 364,8 triệu token (ghi từ 01/06), 58,9% vào model chưa từng bỏ phiếu; USD đo được chỉ OpenRouter ≈ 503,7 USD | `tien/tien.md` E5–E7, E12 |
| BT SWAP (hệ tự đổi số #1 của model) | 124 lần, 24/04 → 07/09, 10 model; số thay trúng 46 · số gốc 44 · chọn bừa 40,6 | BU `co_che_bt_swap_v105.md` §1, §5 |
| Sau khi anh nạp tiền (25 → 29/11) | 15 ngày-miền: 13 model \|z\| ≤ 1,75; official bạch thủ 5/15 (kỳ vọng ngẫu nhiên 5,2), −3,5tr ⇒ **chưa được phép kết luận** (cố ý trích một cửa sổ: đúng 5 ngày anh hỏi lúc 11:28) | BU `sau_nap_tien_du_5_ngay.md` §0, §6, §7 |

### Đã thử những gì

Đo tiến = chỉ chấm số đưa ra **trước hạn chốt** (MN 15:45 · MT 16:58 · MB 17:58); quyết định thì đo **ngoài** cửa sổ chọn.

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| ML gốc (chạy trên máy, 0 đồng API) | 4 | `meta-learning` · `lstm` · `random-forest` · `xgboost`; học lại Chủ nhật, mẫu 300 ngày, 28 đặc trưng | gộp 3 miền, 847–849 ngày-miền mỗi model: z −0,56 (`xgboost`) → −0,20 (`lstm`) | không khác ngẫu nhiên · đã loại trừ lợi thế ≥ +5 điểm |
| ML gộp (0 đồng API) | 3 | `combo-no-token` (4 ML + liên miền) · `smart-ensemble` (top-2 trong 4 ML) · `smart-ml` (XGBoost + Random Forest) | gộp z +1,14 · +0,99 · +0,36; `smart-ml` đầu bảng song thủ (2 số) gộp, z +1,83; ô `combo-no-token` MT +2,37 không lặp ở MN/MB; 01/08 nó bị rút khỏi phiếu theo thước cũ “bạch thủ 25,64% < mặt bằng 30,77%” (V10937, cửa sổ ngắn) — dấu đổi theo cửa sổ: cả đời 35,9% vs nền 34,0%, z +1,14 (Phụ lục m05 dòng `combo-no-token`) | không khác ngẫu nhiên; ô `combo-no-token` MT **chưa được phép kết luận** |
| Lai ML + AI | 1 | `combo-super`: 4 ML + pool AI xếp chung theo bạch thủ, lấy top-3, ≥ 1 ML và ≥ 1 AI | gộp 35,0% / 34,2%, z +0,47 (mã tự ghi “WR=67% strict=53% (best!)”); hơn trung bình pool chỉ +0,61 (z +0,39) | không khác ngẫu nhiên · đã loại trừ ≥ +5 điểm. “4ML + 7AI” thật là 9 tên (RL-048); “`MODEL_OUTSIDE_ROSTER_HTTP_CALLS` \| `ZERO`” đã **rút lại** (RL-044): nó vẫn tự gọi 4 model ngoài roster/bị cách ly; pool còn 5 từ 28/11 |
| Gộp sơ khai (bầu 2–3 AI) | 3 | `ensemble-2models` · `ensemble-3models` · `combo-ai-3models` | 29/01 → 13/02, mỗi cái ≤ 4 ngày-miền hợp lệ | quá ít dữ liệu — chưa được phép kết luận |
| AI luồng chính (official ≥ 30 ngày-miền) | 13 | `claude-opus-4-6` · `gemini-2.5-pro` · `claude-sonnet-4-6` · `gemini-2.5-flash` · `gpt-5.4` · `gpt-oss-120b`… | cao nhất Opus 37,1% / 34,1% (z +1,41), thấp nhất `gpt-5.4` 32,2% / 34,2% (z −0,97); Opus MB 14/09 → 29/11 z +2,95 (63 ngày) nằm trong cửa sổ được nhìn nhiều nhất, còn 01/08 → 13/09 là −1,23 | không khác ngẫu nhiên (từng model: đã loại trừ ≥ +5 điểm, hoặc lợi thế nhỏ **chưa được phép kết luận**). “GLM-5.1 … cổng tự động đòi gỡ vì độ phủ 89,7% < 90%” đã **rút lại** (RL-050): 89,7% là ở MN |
| AI chủ yếu shadow (chạy thử, không bỏ phiếu) | 26 | `grok-4.20-multi-agent` · `gpt-5.5` · `qwen3-coder` · `gemini-3.5-flash`… | `grok-4.20` z +0,09 mà ăn 31,4% token; `gpt-5.5` từng được ghi “shadow MẠNH NHẤT cả 3 miền” → z +0,27; xấu nhất `qwen3-coder` −2,25 — hơn 40 model thì có 1–2 model ≤ −2 là bình thường | không khác ngẫu nhiên; 13/09 dừng gọi 11 model shadow (60,3% token) |
| AI chạy quá ít (thử đầu 02–03/2026) | 7 | `gpt-4o-mini` · `gemini-2.0-flash` · `gpt-5.1` · `gpt-4.1` · `gpt-3.5-turbo`… | nhiều nhất 18 ngày-miền (`gpt-5.1`); 09/03 loại `gpt-5.1` (“WR 40%”), `gpt-4.1` (“WR 0%”) | quá ít dữ liệu — chưa được phép kết luận |
| Chỉ đăng ký, 0 dự đoán | 6 | `wan-2.7` (video) · `pplx-embed-v1` (embedding) · `cohere-rerank-4-pro` (xếp hạng lại) — vốn không ra số; `gemma-4-26b` (lỗi 429) · `o3-deep-research` (rỗng) · `yi-1.5-34b-chat` (404) | không có số | không có dự đoán hợp lệ nào |
| Mã chỉ gọi thử (ngoài 63) | 9 | 8 mã trong tệp thử 17–18/01 (`o1`, `gpt-4o`, `claude-3-opus`…) + `claude-sonnet-4-6-thinking` | không có số chấm | không trả lời được “chuẩn hay không” |
| Thêm · cắt · thăng · nén roster | 29 quyết định đo lại trong/ngoài cửa sổ chọn | thăng `glm-5.1`, `gpt-oss-120b` (01/08); cắt 5 model theo “P&L 56 ngày” (05/07); nén 8 → 4 LLM mỗi miền (13/09, QD-080) | ngoài cửa sổ: `glm-5.1` +0,49 → −0,49 · `gpt-oss-120b` +0,64 → +0,02 · `gemini-3.5-flash` (đề cử) +1,13 → −0,11; trong 5 model cắt 05/07 chỉ `qwen3-coder` (−2,32) xấu rõ; giải đấu hằng tuần (QD-080) 0 lần chạy sau 13/09 | dựa trên nhiễu — thước cũ so “mặt bằng các model”, không so ngẫu nhiên |
| Chọn theo phong độ (hôm sau dùng model đang trúng nhiều nhất — cách combo-super chấm) | 1 họ (top-1 · top-3 · đáy-3 · 7/30 ngày…) | top-3, 773 ngày-miền | hơn trung bình pool +1,96 điểm (z +2,57) nhưng dồn vào 01/09 → 29/11 (+4,00, z +3,14), hai giai đoạn trước +1,42 (z 1,00) · +0,43 (z 0,34); đứng đầu khối 30 ngày +13,45 điểm = đúng mức may +13,94, khối sau còn +1,73 | không lặp ở cửa sổ khác ⇒ không phải “điểm sáng”; **chưa được phép kết luận**; cả họ chưa có p “may nhất trong K” |
| Trả tiền LLM thay ML miễn phí | 20 cặp LLM × ML | 5 LLM đang chạy so 4 ML gốc, cùng ngày-miền | +0,86 điểm, z +0,59 (817 ngày-miền); cặp chênh nhất Opus vs `meta-learning` z +2,06 (số gốc +2,19), nhưng tính đủ 20 cặp (Bonferroni) thì p ≈ 0,40 (số gốc ≈ 0,29); cắt nửa số LLM 13/09: p = 1,0 | **không phân biệt được** (khoảng tin cậy 95% ≈ −2,0 … +3,7 điểm — không loại trừ được chênh dưới ~3,7 điểm) |
| Bầu chung nhiều model (bộ số official) | 729 ngày-miền | đội hình bầu một bộ số; đồng thuận 5 model miễn phí MN (V10733) | z −0,10 (MN +0,47 · MT −0,60 · MB −0,07); ở MN, ~21 model/ngày chỉ ra 9,2 số khác nhau (bốc bừa 19,3); model hay chép số hôm qua (so với kết quả hôm trước z tới +11,46); V10733 “cạnh THẬT bền” đã **rút lại (RL-057)**: đo tiến 19/06 → 28/11 cả 4 ô dưới mức | không hơn ngẫu nhiên |
| BT SWAP: hệ tự đổi số #1 của model khi ≥ 6 model trùng số | 124 lần, 10 model (24/04 → 07/09) | đổi số của model có WR 30 ngày thấp nhất, ghi đè vào bảng, giữ giờ tạo; không có mục CHANGELOG, tài liệu duy nhất ghi “Does NOT swap numbers” | số thay trúng 46 · số gốc 44 · chọn bừa 40,6 (p 0,885); bảng chấm hằng ngày ghi điểm của hệ thành điểm model 110/110 lần; chấm số gốc đổi người dẫn đầu (Opus +1,41 thay `gemini-2.5-pro` +1,74), không đổi kết luận | **chưa được phép kết luận** giúp hay hại; chết từ 14/09 nhưng mã còn; gỡ hẳn cần anh duyệt (Đ2) |
| Nạp tiền 25/11 để chạy đủ model | 15 ngày-miền | Opus về hàng chính 3 miền, Sonnet thành model thứ tư (CHALLENGER) của MN | 13 model \|z\| ≤ 1,75 (Opus 4/14, ngẫu nhiên 4,8); AI có số mỗi ngày 7,9 → 12; 19,94 USD DeepSeek nằm yên vì ngoài roster | mua được số lượng, không mua được độ trúng — **chưa được phép kết luận** |

### Đánh giá

1. **Gốc không nằm ở chọn sai model:** kiểm nguồn xổ 01/01/2020 → 28/11/2026 (305.667 giải, 90 phép đăng ký trước): hai số cuối phân bố đều ở cả ba miền (χ² p 0,76 · 0,40 · 0,87), 0/42 chiến thuật có lợi thế khai thác được ⇒ không model nào học được gì.
2. **Vững, và thứ hạng là nhiễu:** 16 phép “may nhất trong K” và 7 biến thể bộ lọc đều không tách khỏi may; 10 chuỗi đẹp nhất nửa đầu ⇒ nửa sau z −0,37.
3. **Thêm/cắt/thăng phí công:** “0/34” model hơn nền đã có từ 06/08 (V11005) mà việc so/xếp hạng/nén roster còn kéo dài hơn ba tháng.
4. **Tiền LLM không mua được độ chuẩn:** +0,86 điểm (z +0,59); 58,9% token vào model chưa từng bỏ phiếu. Anh nói 06/08 (sổ QD-039 không ghi giờ) «…nếu mọi thứ rõ ràng thì có thể chỉ sử dụng 1 số model đẳng cấp thôi là đủ…» nhưng mã chỉ thu gọn thật từ 14/09 — lệch 38 ngày.
5. **Đo thêm không trả lời được:** lợi thế đủ hoà vốn +0,42 (MB) · +0,57 (MT) · +0,65 (MN) điểm cần MB ≈ 189 năm · MT ≈ 117 năm · MN ≈ 90 năm mỗi ô; phép kiểm bắt được lợi thế lớn (+15 điểm ≥ 97%), còn +5 điểm ở một ô bắt dưới 10% ⇒ lợi thế nhỏ **chưa được phép kết luận**.
6. **Cái được:** model miễn phí không phân biệt được với model trả tiền (+0,86 ± 1,47 điểm) ⇒ chạy không tốn tiền API mà chưa phát hiện mất gì (không loại trừ được chênh dưới ~3,7 điểm) — hướng G3b (phiếu còn 7 mỗi miền), đã thiết kế, **chưa chạy khô**, cần anh ký câu chữ mới cho sàn §59 “AI ≥ 3”; 11–24/11 thiếu Opus vẫn đủ bundle 14/14 ngày.
7. **Lỗi phương pháp không được lặp lại:** WR không nền (“WR=76% (best)”); so “mặt bằng các model” thay vì so ngẫu nhiên; không đo ngoài cửa sổ chọn; cắt theo “P&L 56 ngày”; để BT SWAP trộn điểm hệ vào điểm model; đọc nhầm múi giờ; thêm model trước khi tính n cần.
8. **Tầng và chỗ chưa kiểm:** BT SWAP — số chấm lại `REPORT_PROVEN`, “mã còn trên máy chủ, đang nạp” `DEPLOYED`, “không đổi số nào từ 08/09” `RUNTIME_PROVEN`; ảnh hưởng lên top-3 của combo-super và bộ số official **chưa kiểm được**.

### Điều anh cần nhớ

- **Không phát hiện model nào “chuẩn nhất”** — người đứng đầu gộp 3 miền (`claude-opus-4-6`, z +1,41) và đầu bảng từng miền đều nằm trong mức may.
- **Model miễn phí không phân biệt được với model trả tiền** (+0,86 ± 1,47 điểm, z +0,59) ⇒ nếu giữ hệ, chọn đội hình theo chi phí và độ ổn định, không theo “độ chuẩn”.
- **Mọi lần thêm/cắt/thăng model trước đây đều dựa trên nhiễu;** phân biệt +5 điểm cần ~2 năm cho mỗi model ở mỗi miền.
- **Các nhãn “WR=76% (best)”, “best!”, “trụ ổn định nhất”, “mạnh nhất” là thước cũ không có nền** — đừng dựa vào.
- **Nạp tiền 25/11 làm hệ chạy đủ model; chưa thấy làm trúng hơn** — 5 ngày, **chưa được phép kết luận**; 19,94 USD DeepSeek nằm yên.
- **BT SWAP chết từ 14/09 nhưng mã còn;** bật cửa gỡ về khẩn cấp roster (trả lại 8 model) thì nó có thể chạy lại im lặng — gỡ hẳn cần anh duyệt (Đ2).

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m05 (tệp m05.md).*


---

## 6. Học tập, retrain và tối ưu — mọi cơ chế

**Trả lời ngắn:** Hệ đã dựng **67 cơ chế** học, học lại (retrain — cho model học lại trên dữ liệu mới), tối ưu, xếp hạng, thăng hạng, cộng 25 mục ngoài danh mục (kế hoạch, tiêu chí và máy đổi số BT SWAP); **không cơ chế nào có bằng chứng làm tỉ lệ trúng tốt lên** — đúng chữ là *không phát hiện được lợi ích* ở cỡ mẫu hiện có (RL-043). Học lại mỗi Chủ nhật chạy đều nhưng so với bản đóng băng từ 02/08 thì không phát hiện khác biệt (z +0,52 — chưa được phép kết luận); bộ tối ưu trọng số bị cổng chặn 33/33 lần mà vẫn chạy. Không model nào đủ bằng chứng để gọi là chuẩn nhất, vì phong độ tháng trước gần như không báo trước tháng sau. Thứ có ích đo được chỉ là hạ tầng (bộ tự chữa cứu 4/4 lần); mọi kết luận ở tầng đo chỉ đọc `REPORT_PROVEN` hoặc đọc mã `CODE_DID` (RM-12).

### Con số chính

*Cách đọc:* **bạch thủ** = 1 số · **nền** = tỉ lệ trúng nếu chọn ngẫu nhiên · **điểm** = điểm phần trăm · **z** = độ lệch so với ngẫu nhiên, |z| dưới 2 coi như may rủi · **AUC** = thước 0–1 model tự chấm (0,5 = bốc thăm) · **cửa sổ chọn** = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · **giữ riêng / ngoài mẫu / đo tiến** = đo trên ngày chưa dùng để chọn · **official** = số công bố trên `/du-doan` · **tr** = triệu đồng lãi/lỗ tính trên sổ · ký hiệu nguồn như Phụ lục m06.

| Con số | Giá trị | Nguồn |
|---|---|---|
| Cơ chế học / tối ưu / xếp hạng / thăng hạng | **67**: ≈ 46 còn chạy hôm 29/11 · ≈ 15 đổi số official · ≈ 21 tắt / đứng / chết / chưa nối (sau G2a cài 22:49 29/11 — tầng `DEPLOYED`, `docs/g2_20261129/g2a_cai_20261129.json`; đếm theo CHANGELOG: ≈ 42 sống); thêm 25 mục S ngoài 67 | hoc_tap §2 (dòng Đếm); bang_da_thu_bao_nhieu.md dòng 6; CL § V11217 mục 3 |
| Học lại Chủ nhật 02:00 | 36 Chủ nhật: 29 OK · 7 FAILED — hỏng **7 trong 9 Chủ nhật liền** 17/05→12/07 (lỗi `I/O operation on closed file`); **20 Chủ nhật liền OK** từ 19/07 | hoc_tap HT-01; pb_hoc_tap §2.1a; mau_thuan_so.md C5 |
| Học lại có làm model khá lên | AUC lần mới hơn lần cũ **149/294 = 50,7%** (z +0,09) — như tung đồng xu; so nhóm AI cùng ngày, ML sau học lại +0,64 điểm (z +0,18) | hoc_tap T0; pb_hoc_tap §2.1b–c |
| AUC có đo việc chọn số | Không: bộ đoán chỉ biết thứ trong tuần đạt **0,5683** ở miền Trung; trong từng ngày 9 model chỉ **0,4775–0,5071** | hoc_tap T1; pb_hoc_tap §2.1h |
| Bản đóng băng 02/08 vs bản học lại (FU-285) | cửa sổ hẹn trước 09/08→06/11, miền Nam (n 180): **47,8% vs 45,0%**, nền 42,9%, **z +0,52** ⇒ không phát hiện khác biệt — **chưa được phép kết luận** (khoảng tin cậy 95% ≈ −7,8 … +13,4 điểm) | pb_hoc_tap §2.1g, L1; mau_thuan_so.md C1 |
| Bộ tối ưu trọng số Chủ nhật 03:00 | chặn **33/33** lần (20/09→29/11): trong mẫu +9,20 điểm → giữ riêng **−6,98** (n = 23); bộ đang chạy (13/09) ngoài mẫu **+1,02 (z +0,90)**; vẫn tốn 15,8–20,4 phút mỗi Chủ nhật, log 140.602.975 byte | hoc_tap T4, HT-18; pb_hoc_tap §2.2a–b |
| Phong độ tháng trước báo trước tháng sau | **r = +0,044** (237 cặp, z +0,67) | pb_hoc_tap §2.3; mau_thuan_so.md C4 |
| combo-super (chọn 3 model phong độ gần tốt nhất) | hơn trung bình nhóm **+0,61 điểm (z +0,39)** | hoc_tap HT-33; pb_hoc_tap §2.3b–d |
| K11a (MB) / K15 (MT) thay số official, 09–31/07 | MB 4/23 vs số bị thay 5/23 · MT 6/22 vs 7/22 ⇒ **mất 1 ngày trúng mỗi miền**; −4,9tr / −9,8tr | hoc_tap HT-48; pb_hoc_tap §2.3a |
| BT SWAP V10.5 (24/04→07/09) | đổi số #1 của model AI **124 lần**; số thay trúng 46 · số gốc 44 · chọn bừa kỳ vọng 40,6 (p 0,885) ⇒ chưa được phép kết luận; sổ chấm bạch thủ từng model (bảng `model_daily_eval`) ghi số hệ đổi như của model ở 110/110 lần đổi thật | mau_thuan_so.md B2; bu/co_che_bt_swap_v105.md |
| Bộ tự chữa 06:30 | cứu thật **4/4 lần** (15/06 · 24/06 · 03/07 · 13/07) | hoc_tap HT-03; pb_hoc_tap §2.1a |

### Đã thử những gì

| Nhóm | Số mục | Ví dụ tiêu biểu | Kết quả khi đo tiến | Phán quyết |
|---|---|---|---|---|
| **A. Học lại model ML** | 17 (HT-01…17) | học lại Chủ nhật 02:00 · bộ tự chữa 06:30 · checkpoint · cổng tự gỡ về · bản đóng băng FU-285 | AUC tăng 149/294 (z +0,09); không có bước nhảy sau học lại (+0,64 điểm, z +0,18); không khôn dần (mỗi 30 ngày MN +0,64 · MT −1,55 · MB −0,40 điểm); đóng băng vs học lại không phát hiện khác biệt (z +0,52, chưa được phép kết luận) (hoc_tap T0; pb_hoc_tap §2.1) | **không có bằng chứng làm trúng hơn**; chỉ hạ tầng có ích (tự chữa 4/4, còn 6 checkpoint); cổng thăng hạng + tự gỡ về (HT-10) **chưa nối** |
| **B. Tối ưu trọng số / tham số** | 10 (HT-18…27) | bộ tối ưu Chủ nhật 03:00 (lưới 69 bộ) · bộ canh tuần 07:00 · độ sâu thống kê tối ưu 10/02 · hệ số nhân tố · `strength_calibrator` | trong mẫu +9,20 → giữ riêng −6,98; 0/23 ứng viên hơn bộ mặc định; bộ 13/09 ngoài mẫu +1,02 (z +0,90); độ sâu tối ưu lift âm cả 3 miền vẫn lái prompt AI; hệ số nhân tố chấm không có nền (hoc_tap T4, HT-22, HT-24; pb_hoc_tap §2.2) | **không có ích** — may nhất trong 69; câu 13/09 “69/69 tổ hợp đều âm” đã rút (RL-042, nền phồng); chỉ bộ canh tuần có ích (chạy bù 4 lần) |
| **C. Bảng điểm model, chọn / đặt trọng số model** | 9 (HT-28…36) | sổ chấm `model_daily_eval` · trọng số bỏ phiếu theo bạch thủ 30 ngày · `prediction_guard` · combo-super top-3 · roster QD-080 (quyết định của anh) | r tháng → tháng +0,044; combo-super +0,61 (z +0,39); trọng số bỏ phiếu thua luật “nhiều phiếu nhất” −2,93 điểm (z −1,80, chưa đủ mức kết luận; FU-400) (pb_hoc_tap §2.3; hoc_tap HT-29; `CL:687-690`) | `model_daily_eval` là **thước đúng** cho số đã lưu (17.302/17.304); chọn theo điểm gần là chọn theo nhiễu; top-3 dựng lại +1,96 (z +2,57) ⇒ **chưa được phép kết luận**, không phải điểm sáng (mau_thuan_so.md C2) |
| **D. Xếp hạng / sổ đo** (không tự đổi số) | 11 (HT-37…47) | `model_progress` · `weakest_model_watch` · bảng chấm để thăng hạng · bảng so cặp McNemar · cổng lợi thế | bảng chấm thăng hạng **vòng tròn** (nhãn “ứng viên thăng hạng” trúng 100% = nhãn hôm nay trúng); bảng so cặp 1/108 dòng \|z\| ≥ 2; cổng lợi thế mở giả 7 lần cho MB vì đọc lại mỗi ngày (hoc_tap HT-42, 43, 45; pb_hoc_tap §2.3e) | **không bảng nào đủ để thăng hạng model**; HT-37 · 38 · 41 dừng 22:49 29/11 (theo CL § V11217; lượt cài G2a ở tầng `DEPLOYED` — crontab đọc lại khớp từng byte; kiểm sống 30/11 còn chờ, FU-469) |
| **E. Thăng hạng / champion–challenger** | 5 (HT-48…52) | K11a MB / K15 MT thay số official · champion selector · bộ chọn shadow K10/K13 · khoá tuần `/choi` | K11a/K15 −1 ngày trúng mỗi miền (−4,9tr / −9,8tr); champion selector gộp z −0,10, −77,8tr; K10/K13 z −1,18…+1,19; khoá tuần MB z +0,06 (n = 14) (hoc_tap HT-48…51; pb_hoc_tap §2.3a) | **không phát hiện lợi thế**; K11a/K15 n nhỏ ⇒ chưa được phép kết luận là có hại (đã tắt 01/08); khoá tuần ⇒ chưa được phép kết luận; 0 lần thăng hạng shadow trong 110 ngày; câu “MB 31% vs official 24%” (RL-054) và “K11a + K13 là lớp bắt tín hiệu” (RL-062) đã rút |
| **F. Vòng đời luật** | 7 (HT-53…59) | đào luật tuần (quét 2.908 tổ hợp, giữ 105) · chấm luật hằng ngày · xếp hạng luật · soi-cầu v2 · RULES-FIRST | không có thứ tự STRONG > CAUTION > LIMITED (MB CAUTION −14,70, z −3,22); con tốt nhất trong 2.908 tổ hợp vẫn có z ≈ +3,58 dù tất cả là nhiễu (cận trên); cổng 55% dưới mức ngẫu nhiên ở 71/105 luật; soi-cầu hạng 1 +22 điểm trong mẫu → −0,9 (z −0,90) (hoc_tap HT-53, 56, 57, T6; mau_thuan_so.md Q5) | **không có bằng chứng tín hiệu**; RULES-FIRST (danh sách trúng 12,4% ≈ nền) hại khi bật — đã gỡ |
| **G. Thích nghi trong làn thử** | 6 (HT-60…65) | V66 lag-1 · V67 ADAPTIVE_EXPLOIT · V76 drift · C-16 budget selector · Phase-15 tự học trong prompt | chưa có phép đo tác dụng; V76 drift báo RED 657 lần, tự gỡ về 0 lần; Phase-15 chưa đo A/B (FU-228) (hoc_tap HT-60…65) | **chưa đo được**; không đổi số official, riêng Phase-15 đổi số qua prompt |
| **H. Hạ tầng canh việc học** | 2 (HT-66, 67) | self-check tuần V10800 · `_v10647` system_health theo giờ | báo vàng đúng 8 đợt 09/06→12/07 nhưng không ai phản ứng tới 15/07; đỏ giả 05:05 mỗi sáng suốt 121 ngày; self-check đỏ giả 16 tuần (hoc_tap HT-66, 67) | báo đúng nhưng **không có kênh đẩy tới anh**; báo giả làm chìm báo thật |
| **I. Bổ sung ngoài 67 mục** (Notion, tệp khác) | 25 (S-01…S-25) | lộ trình 4 pha 19/01 (kỳ vọng +15–20%) · A/B mốc ML V10801 · D-28 signal-first · giải đấu model tuần · gieo hạt ngẫu nhiên · **BT SWAP V10.5** | lộ trình: không pha nào đạt; A/B mốc ML ngoài cửa sổ chọn +1,8 điểm (z +0,73) — +13,1 điểm trong cửa sổ chọn không lặp lại; D-28 NO-GO; BT SWAP 46 vs 44 vs kỳ vọng 40,6 (p 0,885) (notion B-01; Đợt2b; gd08:35; mau_thuan_so.md B2) | phần lớn **chưa từng thành máy**; A/B mốc ML **KHÔNG ĐẠT**; BT SWAP không có mục CHANGELOG, làm bẩn sổ chấm `model_daily_eval` |

### Đánh giá

- **Được — chỉ hạ tầng:** tự chữa cứu 4/4 lần; chạy bằng tiến trình con thì 20 Chủ nhật liền OK từ 19/07; còn 6 checkpoint để quay về (hoc_tap HT-03, HT-05, HT-09).
- **Học lại không được vì không có gì để học:** kiểm nguồn xổ V11212 (7 năm, 90 phép) không thấy quy luật khai thác được; thước AUC lại đo nhầm thứ (ngày có 2 hay 3 đài); LSTM / meta không gieo hạt ngẫu nhiên nên mọi so trước / sau lẫn nhiễu (S-21).
- **Tối ưu không được vì “may nhất trong K”** (thử K cách thì cách tốt nhất trông vẫn tốt do may): chọn bộ lớn nhất trong 69 trên chính cửa sổ đo ⇒ +9,20 thành −6,98 trên dữ liệu giữ riêng; trước 13/09 còn đếm nền phồng (RL-042).
- **Chọn model theo phong độ không được vì phong độ không bền:** r = +0,044; model đứng đầu khối 30 ngày hơn nền +13,45 điểm — chỉ bằng mức may +13,94 (pb_hoc_tap §2.3b–d).
- **Thăng hạng và vòng đời luật không được vì căn cứ nằm trong cửa sổ chọn:** K11a dựa trên 2 ngày + backfill 60 ngày, bỏ tuần đối chiếu; luật được chấm trên chính quá khứ đã sinh ra nó, bảng chấm còn bị viết lại lịch sử mỗi tuần (hoc_tap HT-48, HT-54, T6).
- **Cỡ mẫu quá nhỏ:** combo-super chỉ cần 5 lượt / 7 ngày để dự tuyển; muốn thấy hơn nền +5 điểm bạch thủ cần MN 774–775 · MT 728–729 · MB 590–592 ngày mỗi miền (α 0,05 hai phía · sức mạnh 80%; mau_thuan_so.md E1) — đặt cạnh để thấy cỡ chênh, không phải n cần riêng của thước chọn model (RM-21). Nên mọi câu “không có ích” ở đây đọc đúng là *không phát hiện được lợi ích* (RL-043).
- **Chỗ duy nhất z vượt 2** — top-3 dựng lại +1,96 điểm (z +2,57), dồn vào 01/09–29/11 — chưa đăng ký trước, chưa có p “may nhất trong K”, combo-super thật không ăn được ⇒ **chưa được phép kết luận**, không dùng làm lý do mở thử nghiệm (QD-085 G1; mau_thuan_so.md C2).
- **FU-285 “ngang nhau” cũng chỉ là không phát hiện khác biệt:** n cần của chính phép so cặp này chưa ai tính, không mượn số của thước khác (RM-21); câu “ngang nhau ⇒ học lại hằng tuần vô ích, cắt được” là chữ agent trong DOC.txt (V11002), anh chưa ký riêng (Phụ lục m06, 6.4 D1–D2).

### Điều anh cần nhớ

- **Học lại mỗi Chủ nhật giữ model không bị đứng; chưa đo được nó làm trúng hơn:** bản đóng băng 02/08 vs bản học lại không phát hiện khác biệt (+2,8 điểm, z +0,52, khoảng tin cậy 95% ≈ −7,8 … +13,4 — chưa được phép kết luận). AUC ghi mỗi tuần không nói gì về chọn số — sáng 29/11 cả 3 model miền Nam tụt về ~0,492 cũng không có nghĩa gì thêm (hoc_tap HT-10, T1).
- **Bộ tối ưu trọng số 0/33 lần ghi từ 20/09 mà vẫn chạy mỗi Chủ nhật.** Ngày 02/08 (khoảng 17:37–17:49) anh **chọn** phương án agent đề xuất trong câu hỏi trắc nghiệm: "(Khuyến nghị) Tắt bộ tối ưu trọng số (đang làm tệ đi) · đo xem 105 luật có giúp gì không · gỡ lệnh bắt buộc chọn từ danh sách. Làm từng cái một để biết cái nào ăn thua" (chữ của agent, anh bấm chọn — QD-018; bản chép phiên Cursor `eeb49d3c-…jsonl` dòng 6490) — bước tắt **chưa từng thi hành** (FU-233). Lưu ý trong mã: nếu chỉ ngừng job, mốc chạy cuối quá 9 ngày thì `_v10648` tự chạy lại bộ tối ưu, `_v10647` báo WARN, `_v10800` phép 2 báo FAIL (ma_nguon:660; tieu_chi C2, C3).
- **Không model nào đủ bằng chứng để gọi là chuẩn nhất:** phong độ tháng trước gần như không báo trước tháng sau (r = +0,044); bảng so cặp 1/108; 0 lần thăng hạng shadow trong 110 ngày (pb_hoc_tap §2.3; hoc_tap HT-43, HT-52).
- **BT SWAP V10.5 — máy đổi số ngoài mọi danh mục:** 24/04→07/09 đổi số #1 của model AI 124 lần, không có mục CHANGELOG, làm bẩn chính sổ điểm dùng để chọn model; từ 08/09 đổi 0 lần (mỗi miền còn 4 model AI, dưới ngưỡng 6) nhưng mã còn — **có thể sống lại** nếu cửa gỡ về khẩn cấp đưa roster về 8 model (mau_thuan_so.md B2).
- **Tài liệu nói khác mã, phát lại không đáng tin:** cổng thăng hạng / tự gỡ về (V11184) chỉ có trong bộ thử; độ sâu tối ưu 10/02 (lift âm) vẫn lái prompt AI; tệp trọng số chỉ có ở máy local (phát lại chạy local dùng trọng số khác production); phát lại số ML trên DB hôm nay chỉ khớp production MN 82/84 · MT 41/84 · MB 22/84 (hoc_tap F1–F3; mau_thuan_so.md C3).
- **Nhiều tiêu chí học tập chưa bao giờ thành máy** — kể cả cái anh khoá (học lại trước khi chạy lại miền sau, 11/05 23:14) và cái anh duyệt (giải đấu model tuần, 13/09 ~20:44, không chạy lần nào); thêm gieo hạt ngẫu nhiên, coi AUC lệch > 0,02 là nhiễu (notion B-12, D-03, D-06; gd09:160, 278).

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m06 (tệp m06.md).*


---

## 7. Tiêu chí, cơ chế, cổng và guard của đường ra số và vận hành

**Trả lời ngắn:** Bản kiểm kê chính đếm được **97 cơ chế** (cổng, mốc giờ, bộ canh, tiêu chí); bảng phụ lục có **117** dòng khi thêm 18 cổng đời cũ (Notion, lịch sử, sổ quyết định) và 2 dòng BT SWAP. **Không cổng nào làm số trúng hơn — 0 cổng.** Chỉ **19/97** cơ chế đã thật sự chặn hoặc tự chữa lỗi, đều là loại tự hành động (giữ đúng giờ, đóng băng số, tự chạy lại job chết, ngừng gọi nhà cung cấp hết tiền, chặn commit sai luật). Số còn lại: 25 giữ đúng (đứng vững nhưng chưa có sự kiện bắt riêng); phần kia chủ yếu là báo giả, báo đúng mà không ai nhận (**0 kênh** đẩy cảnh báo tới anh), chỉ thêm việc hoặc chỉ có trên giấy.

> **Thuật ngữ:** official = bộ số chính thức `/du-doan` · shadow = chạy thử song song, không ảnh hưởng số chính · guard = chương trình chạy theo lịch để tự kiểm · cron = lịch chạy tự động · deploy = đưa mã lên máy chủ · commit = lưu một bản thay đổi mã · FINAL = mốc mọi thứ phải xong (MN 15:45 · MT 16:58 · MB 17:58) · roster = danh sách model được gọi · BT SWAP = nhánh mã tự đổi số #1 của model khi nhiều model trùng số · bạch thủ = 1 số · điểm = điểm phần trăm · n = số lần đo · nền = tỉ lệ trúng nếu chọn ngẫu nhiên · z = độ lệch so với ngẫu nhiên, ∣z∣ dưới 2 coi như may rủi · p = xác suất ra kết quả như vậy chỉ do may (p lớn ⇒ không có bằng chứng) · cửa sổ chọn = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng.
>
> **Nguồn** viết tắt như Phụ lục m07. **Mốc dữ liệu:** DB máy chủ đọc chỉ-đọc 19:25–19:50 ngày 29/11. **Tầng bằng chứng (RM-12):** mặc định `REPORT_PROVEN` cho số đo trên DB/log thật; câu chỉ dựa vào đọc mã local là `CODE_DID`; `RUNTIME_PROVEN` = đã chứng minh khi chạy thật; `DOC_SAID` = chỉ tài liệu ghi, chưa kiểm máy chủ. Riêng lượt cài G2a 22:49 ngày 29/11 (dừng 15 script / 23 dòng cron, deploy 3 tệp, thêm G6 — CHANGELOG § V11217) ở tầng `DEPLOYED`: lượt cài đã đọc lại crontab từ máy chủ, khớp từng byte (73 → 52 dòng chạy, md5 `261cbbdb`), `_v10647` 13/13 OK, PID không đổi, `/api/health` 200 (`docs/g2_20261129/g2a_cai_20261129.json`); `RUNTIME_PROVEN` chờ kiểm sống 30/11 (FU-469).

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Cơ chế đã đếm | **97** (nhóm A–G); bảng phụ lục **117** dòng (+ 18 nhóm H + A24, A25); đếm cơ chế khác nhau, khử trùng với 67 cơ chế học: **147**, ngoài ra còn ≥ 21 cơ chế đã biết chưa khử trùng đủ — khác định nghĩa, không cộng dọc | TC §2 · `bang_da_thu_bao_nhieu.md` dòng 3 · Phụ lục 7.13 |
| Cổng làm tăng tỉ lệ trúng | **0** | TC §14 |
| Cơ chế đã chặn / tự chữa lỗi thật | **19/97** | TC C4, C5, A17, C7 · TL §3.8 |
| Hàng rào giờ | official **372/372** đúng hạn (124 ngày) · **0/14.591** dòng số thật ghi sau giờ xổ | TC B7 · TC C7 · q2 §2, §12 |
| Kênh đẩy cảnh báo tới anh | **0** | TC §2 |
| Báo giả / xanh giả | **14** đợt (phụ lục 7.6: 19 dòng); lớn nhất **8.471** cảnh báo giả về shadow 14/09 → 27/11; băng-rôn sức khoẻ đỏ giả mỗi sáng 05:05 suốt **121 ngày** (chưa vá) | TC §12 · q2 §5, §17 |
| Cổng lợi thế QD-013 (chỉ đặt tiền lại khi cổng mở) | mở giả **7 lần, đều MB** (22/10 → 23/11) / 357 lần chấm; MB 30 ngày gần nhất z −0,06 ⇒ chưa được phép kết luận | TC C8 · q3 §C · DL A14 |
| Cổng ghi trọng số QD-079 | chặn **33/33**; ứng viên +9,20 điểm trong mẫu ⇒ **−6,98** trên dữ liệu giữ lại (n 23) | TC C16 · HT T4 |
| EV-gate (chỉ chơi khi kỳ vọng dương), đo tiến NGOÀI cửa sổ chọn 19/06 → 28/11 | bản sạch **−146,9tr · ROI −12,4% · z −1,65** (bản module −136,2tr, z −1,51); số +30M / ROI +18,6% **đã rút lại (RL-060)** | SR RL-060 · `docs\g2_20261129\dot2b\phan_quyet_dot2b_workflow.json` |
| BT SWAP đổi số #1 của model | **124 lần** (24/04 → 07/09), không tài liệu nào ghi; số thay trúng 46 · số gốc 44 · p 0,885 ⇒ chưa được phép kết luận | `bu\co_che_bt_swap_v105.md` §1, §2, §5 |
| Khối lượng canh mỗi ngày | **52** phép kiểm con (**50** từ 22:49 ngày 29/11) · ~180 lượt cron guard + ~391 lượt guard trong service; job tối ưu ~16–20 phút mỗi Chủ nhật, 0 lần ghi trong 11 tuần (ước lượng, không phải hoá đơn) | TC §2, §14 · TC C16 · KH §2 · CHANGELOG § V11217 |

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| **A.** Cổng trên đường ra số official | 25 (23 + A24, A25) | lọc theo bạch thủ (A3) · top-3 combo-super (A15) · roster, cách ly (A16, A17) · BT SWAP (A24) | A3: phiếu bị loại trúng ngang phiếu giữ (MB 21,8% vs 21,7%; MN/MT n nhỏ ⇒ chưa được phép kết luận) · A12: 10/10 lớp ghi đè từng bật âm hoặc về nền, dù lúc bật đều “chứng minh” +7…+22 điểm khi chạy lại trên chính cửa sổ chọn · A15: +1,96 điểm/lượt chọn, z +2,57 nhưng chưa được phép kết luận; combo-super thật +0,61, z +0,39 · A17 chặn Claude hết tiền trong 1,4 giây · A23: trước 28/11 khuyến nghị `/choi` bị ghi đè sau giờ xổ ở 100% dòng từ 28/06; từ 28/11 khoá trước giờ chốt (`RUNTIME_PROVEN`) · A14 giấu bộ số MT 28/08 ⇒ anh mất một ngày số | bảo vệ thật A15 (vận hành) · A16 · A17 · A21–A23; giữ đúng A1 · A2 · A6 · A8 · A18–A20; chưa đo được A3 · A4 · A9 · A25; tắt A5 · A7 · A12 · A24; nhãn A10 · A11; báo giả A13; gây hại (đã sửa) A14 |
| **B.** Mốc giờ, đóng băng | 12 | FINAL + biên 2 phút (B1, B2) · lượt chốt cuối T-chốt (B3) · chốt chặn 18:02 (B7) | T-chốt cứu ra số 2 ngày (28/08, 07/09) · B7 tô đỏ khoá `/choi` MB không có trước giờ chốt 7 ngày liền 24→30/08, không ai xử · B11 `OFFICIAL_INCOMPLETE` giả 29–30/30 ngày (chưa vá) | bảo vệ thật B3–B5; giữ đúng B1 · B2 · B6 · B8 · B12; báo đúng, không ai xử B7; báo giả B9 · B11; chỉ thêm việc B10 |
| **C.** Bộ tự kiểm, canh định kỳ | 17 | tự kiểm 18:05 (C1) · sức khoẻ mỗi giờ (C3) · canh học lại (C4) · cổng QD-079 (C16) | C4 + C5 tự chạy lại job chết 4 + 7 = 11 lần; bản đóng băng vs học lại hằng tuần (MN 09/08 → 06/11): +2,8 điểm, z +0,52 — không phát hiện khác biệt, chưa được phép kết luận · C2 đỏ giả 16 thứ Hai liền · C10 bắt MB thiếu glm-5.1 lần đầu 29/11 18:31 (`RUNTIME_PROVEN`) | bảo vệ thật C4 · C5 · C10 · C16; giữ đúng C7; báo đúng, không ai xử C1; báo giả C2 · C3 · C9 · C11; nguy hiểm C8; chỉ thêm việc C6 · C12–C15 · C17 |
| **D.** Máy chủ, triển khai | 11 | chốt deploy của Cursor (D1) · khung giờ deploy (D2) · cổng đồng bộ ba đường (D3) · băm 4 bảng khoá (D6) | D3 bắt thật 31/08 hai bản vá sắp bị deploy xoá · khung cấm deploy có 5 định nghĩa · D2 cho deploy 05:10–05:20 lúc chuỗi AI MN chạy · D6 chỉ chứng minh không ghi bậy, không chứng minh dữ liệu đúng (RM-02) | bảo vệ thật D3 · D9; giữ đúng D5 · D6 · D7 · D8 · D11 (tay / từng script); nguy hiểm D2; không chạy (chỉ Cursor) D1 · D4; thiếu D10 (chi tiết chỉ ghi kho riêng) |
| **E.** Quy trình của agent | 15 | chốt commit của Claude Code (E1) · bốn mặt version (E7) · cổng cắt cụt (E3) · cổng thử nghiệm (E12) | E1: 293 lượt, 28 chặn, 0 lần bỏ qua · E7 chặn 7 lần · E3 không chạy với Claude Code dù sinh ra từ vụ mất 21.583 dòng CHANGELOG · E6 toàn dải trượt 68/68 · E12: thấy +5 điểm bạch thủ cần ~240 ngày gộp 3 miền, 590–775 ngày mỗi miền · E15: 13 cổng phụ 0 chỗ gọi | bảo vệ thật E1 · E5 · E7 · E13; giữ đúng E4 · E8 · E9 · E12 · E14; không chạy (chỉ Cursor) E2 · E3; báo giả E6; chỉ thêm việc E10 · E11 · E15 |
| **F.** Bảng cổng đời cũ V17 → V105 | 12 | cổng AI làm nguồn chính (F1) · cổng bơm luật vào prompt (F9) · sổ quản trị tín hiệu (F11) | F1, F6 còn ghi tới 29/11, không thấy ai đọc để quyết · F9 `PROMPT_INJECTION_GAP` 3.001 / PASS 75 rồi chết · F11 chết từ 22/05 mà trang vẫn đọc ra số cũ | chỉ thêm việc F1–F3 · F6–F8 · F12; giữ đúng F4 · F5; hết hiệu lực F9–F11 |
| **G.** Tiêu chí chỉ có trên giấy | 7 | trần 500 giây (G1) · dời sinh số MN sang 15:00 (G3) · QD-049 (G4) · luật đặt lại tiền (G5) | G1: 0 tệp mã có `LATE_FOR_FINAL` · G3 chưa làm — gốc lỗ khung deploy D2 · G4 ngược mã V11136 (RM-19) · G5 nguy hiểm nếu dùng · G7 có lịch từ 22:49 ngày 29/11, chưa chạy lượt nào | trên giấy G1–G7 |
| **H.** Đời cũ chỉ còn trong Notion, lịch sử, sổ quyết định | 18 | cổng tự tin (H1) · EV-gate (H2) · bộ chọn phương pháp tuần `/choi` (H3) · luồng thử khử bầy đàn DEHERD (H12) · đóng băng đường ra số (H17) | H1 không nhóm nào có ý nghĩa · H2 âm ngoài cửa sổ chọn · H3 lời TRONG cửa sổ chọn +0,67…+0,81tr/ngày, NGOÀI 250 ngày +0,013tr/ngày (z +0,32) · H12 MN z +1,85 · MT +1,50 · MB −0,81; p “may nhất trong 88” ≈ 0,40–0,43 (trúng) ⇒ chưa được phép kết luận · H17 prompt vẫn bị đổi 6 lần trong 7 ngày đóng băng đầu | không đạt H1 · H2; nguy hiểm H3; chưa đo được H12; báo giả H17; trên giấy H10 · H11 · H13 · H15 · H18; hết hiệu lực H5–H8; nhãn H4 · H9; giữ đúng H16; chỉ thêm việc H14 |

> **Số / câu đã rút lại — không dùng làm căn cứ:** RL-060 EV-gate +30M / ROI +18,6% · RL-044 `MODEL_OUTSIDE_ROSTER_HTTP_CALLS = ZERO` · RL-045 `UNBOUNDED_SHADOW_PROVIDER_CALLS = ZERO` · RL-014 trần MT 46/72 ngày (tái lập 45) · RL-024 73/79 bộ số (tái lập 64/79) · RL-052 FU-451(a) `RUNTIME_PROVEN` · RL-050 cổng đòi gỡ glm-5.1 · RL-053 thiệt cài sẵn 10% và 14% → 2,0% · RL-010 “nhánh lỗi chưa từng chạy” (thật: 270 lần) · RL-003, RL-021, RL-007, RL-023 báo sai của cổng E5, E7, D3 [SR].

### Đánh giá

- **Vì sao được:** 19 cơ chế bảo vệ thật đều **tự hành động, không cần người đọc** — chặn ở chỗ ghi số và chỗ gọi nhà cung cấp (0/14.591 dòng số thật ghi sau giờ xổ; lượt gọi AI ≥ 60,4 → ≥ 14,7/ngày mà không phát hiện khác biệt chất lượng), tự chạy lại job chết 11 lần, chặn 28/293 lượt commit [q2 §8, §9, §12 · PBL L1 · TL §3.8].
- **Không được 1 — cảnh báo không có người nhận:** 0 kênh đẩy; khoá `/choi` MB trễ 7 ngày (B7), MT chốt cách hạn 28 giây ngày 13/08 (C1), 239 lượt WARN tháng 6–7 (C3) — không ai xử; API băng-rôn sức khoẻ 0 lượt gọi ngày 28–29/11 [TC §2 · q2 §2, §5 · G2 `_v10647`].
- **Không được 2 — hằng số cứng không theo kịp hệ:** 7/9 cơ chế báo giả do số cũ — mẫu số 15 (A13, C11, B11), giờ chờ MN = 5 (C3), ngưỡng 8 lượt AI (B9), roster shadow rỗng (C9), ngưỡng trước 01/08 (C2) [q2 §1–§7, §17].
- **Không được 3 — cổng gắn vào công cụ, không gắn vào kho:** 4 cơ chế chỉ chạy trong Cursor (D1, D4, E2, E3) trong khi 40/40 commit gần nhất qua Claude Code ⇒ không cổng giờ deploy, không cổng chặn tệp bị cắt cụt [TC D1, E3 · TL §3.8].
- **Không được 4 — đọc lặp mỗi ngày, không hiệu chỉnh ⇒ cổng tiền mở giả:** 7 lần mở / 357 lần chấm, đều MB, không lặp lại ở MN/MT; hai cổng tiền / chơi đời cũ (H1, H2) KHÔNG ĐẠT khi đo tiến [q3 §C · DL A14 · SR RL-060].
- **Không được 5 — tích tụ, không ai gỡ:** 15 cổng phụ nằm im; 12 tiêu chí chỉ có trên giấy; một cơ chế đổi số model (A24) chạy 4,5 tháng mà không tài liệu nào ghi [Phụ lục m07].
- **Cổng chất lượng không đổi được kết quả:** lọc model theo bạch thủ / tỉ lệ thắng (A3, A4) loại 5,0% phiếu mà phiếu bị loại trúng ngang phiếu giữ; top-3 combo-super không bền theo tháng (r +0,044), sản phẩm thật chỉ +0,61 (z +0,39) [q2 §14 · `pb_hoc_tap.md` L4–L5]. Khớp kiểm nguồn xổ 7 năm: không có quy luật khai thác được, nên không cổng chọn số nào làm tốt hơn kỳ vọng −2% của lô [DK §6].

### Điều anh cần nhớ

- **Cổng chỉ giữ máy chạy đúng giờ, đúng quy trình — 0 cổng làm số trúng hơn** (nguồn xổ không có quy luật khai thác được).
- **Đáng giữ** (đã chặn lỗi thật hoặc là hàng rào chưa từng thủng): mốc FINAL + biên 2 phút + đóng băng (B1–B5, A8, A21, C7) · tự chữa (C4, C5) · roster + cách ly (A16, A17) · cảnh báo thiếu output (C10) · cổng commit Claude Code (E1).
- **Cảnh báo chỉ có ích khi anh mở `/monitoring`** (0 kênh đẩy). Báo giả chưa vá: `_v10647` đỏ mỗi sáng 05:05 (121 ngày; bản vá 22:49 ngày 29/11 không sửa giờ chờ MN) · `_v10861` báo thiếu giả 29–30/30 ngày · cổng báo cáo toàn dải luôn đỏ (68/68).
- **Ba chỗ có thể làm anh quyết sai:** cổng lợi thế mở giả 7 lần cho MB; khung deploy `_v10997` cho phép 05:10–05:20 lúc MN đang chạy (từ 22:49 ngày 29/11 lỗ này kín **riêng cho công cụ cài crontab G2**, các script deploy khác vẫn hở); trang `/choi` hiện lời trong cửa sổ chọn (+0,55tr/miền-ngày, đánh thật +0,07tr).
- **BT SWAP** làm bẩn bảng chấm model (không giúp, không hại đo được); nhánh đổi số chết từ 14/09 (roster còn 4 AI/miền) nhưng mã còn nguyên — bật cửa gỡ về khẩn cấp roster (8 model) là có thể chạy lại mà không báo (suy từ mã, chưa thử).
- **Chờ anh chốt:** trần 500 giây (Notion ghi khoá, mã chưa có) · QD-049 ngược mã V11136 · QD-036 dời sinh số MN sang 15:00 (chưa làm — gốc lỗ khung deploy) · cổng lợi thế giữ / siết / tắt (G2 xếp NEEDS_OWNER) · gỡ hẳn nhánh BT SWAP (Đ2, chạm đường official) · lối miễn trừ cho cổng cửa sổ chọn `_v11088` đang chặn cả việc rút lại đúng luật (FU-480).

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m07 (tệp m07.md).*


---

## 8. Lane thử nghiệm và /choi — mọi lane, mọi phiên bản /choi

**Trả lời ngắn:** Đã chạy 85 lane × miền có dòng số (83 tên · 31 khái niệm; 33 nếu tính cả 2 khái niệm chỉ có tên trong sổ — CONSENSUS_V1, PERPOS), thêm 115 dòng bảng lane phụ và 55 tên chỉ trên giấy; /choi qua 32 lần dựng/sửa và 29 phương pháp khoá tuần trong 22 tuần. Không lane nào, không cách /choi nào có lợi thế đo được: lane lời nhất (MT `MT_ADAPTIVE_EXPLOIT_V1`, +110,3tr) chỉ ngang mức “may nhất” khi đã soi 88 chuỗi (p ≈ 0,10–0,13); /choi +24,4tr trên 1.206tr vòng quay là may (z +0,64). Cách /choi tự chọn “phương pháp đang thắng” chỉ đẹp trong cửa sổ đã dùng để chọn — tuần đánh thật +0,013tr/ngày (z +0,32). Thứ đáng giữ duy nhất là bộ khoá số trước hạn: cho số sạch để chấm, không cho lời.

> **Cách đọc.** *lane* = luồng chọn số thử nghiệm chạy song song với số chính thức (*official*, /du-doan) · */choi* = trang “bảng quản lý vốn” (dựng 28/06) · *bạch thủ* = 1 số · *song thủ*, *lô 2 số* = 2 số · *nền* = tỉ lệ trúng nếu chọn ngẫu nhiên · *z* = độ lệch so với ngẫu nhiên, \|z\| dưới 2 coi như may rủi · *cửa sổ chọn* = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · *“may nhất trong K”* = soi K chuỗi thì chuỗi tốt nhất phải tốt cỡ nào mới không phải may (p > 0,05 ⇒ vẫn là may) · *ngày-miền* = một miền trong một ngày · *hạn §55* = MN 15:45 · MT 16:58 · MB 17:58 · «…» chỉ dùng cho lời anh.
>
> **Tiền** = thước *luôn đánh đủ 50 điểm/số/đài*, **không phải tiền anh đã đặt** (tiền đặt thật chỉ có ví 14 ngày 07/05→20/05: +14,9tr, z +0,90 — chưa được phép kết luận; pb_lane_tien.md §2.4); % là của vòng quay (mau_thuan_so.md Q6). Mọi số ở tầng `REPORT_PROVEN` (RM-12).

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Lane đã chạy | **85** lane × miền có số (83 tên · 31 khái niệm; 33 nếu tính cả CONSENSUS_V1, PERPOS chỉ có tên trong sổ) · 115 dòng bảng lane phụ (không phải số lane) · 2 lane D-30 · lane prompt ba tầng · 55 tên chỉ trên giấy | lane_choi.md §0, §2 · bang_da_thu_bao_nhieu.md dòng 8 |
| /choi đã đổi | **32** lần dựng/sửa (15/06→29/11) · **29** nhãn phương pháp khoá tuần, 22 tuần (MN 2 · MT 14 · MB 13) · 66 lần khoá tuần · 408 ngày-miền khoá số | lane_choi.md §0, §2 |
| Lane ≥ 60 ngày sạch | **88** chuỗi · 28 lời · 4 chuỗi z tiền > 1,96 (đoán bừa cũng ra ~2,2) — thực chất 2 lane MT | lane_choi.md §4 · pb_lane_tien.md §4.1 |
| Hai lane lời nhất (MT, trọn đời, ≤ hạn §55) | `MT_ADAPTIVE_EXPLOIT_V1` bạch thủ +110,3tr · z +2,81 · 170 ngày (07/05→28/11) · `MT_HYBRID_V1` trúng 42,2% vs nền 35,4% · z +2,03 · 204 ngày (07/05→29/11); may nhất trong 88, giữ tương quan: p tiền ≈ **0,10–0,13** · p trúng ≈ 0,40–0,43 | lane_choi.md Bảng A #6, #30, §4 · mau_thuan_so.md D1 |
| Phần chưa ai nhìn | `MT_HYBRID_V1` 7 tuần 11/05→30/06: −2,4tr · **z −0,01** (lợi thế thật thì phải ~+42 ± 22tr) ⇒ V11214: **MAY_RUI** · `MT_ADAPTIVE_EXPLOIT_V1` song thủ 01/07→28/11 +130,2tr z +3,24 nhưng 07/05→30/06 **−18,4tr** | lane_choi.md Bảng A #6, #30 · CHANGELOG.md:82, :101-105 · mau_thuan_so.md D3 |
| /choi 388 ngày-miền (04/07→29/11 theo `mau_thuan_so.md` A4 — bản gốc ghi 05/07, cùng 388 ngày-miền; khoá ≤ hạn §55) | **+24,35tr** / 1.206tr vòng quay; chọn bừa −24,1 ± 75,5tr ⇒ **z +0,64** · MN −9,2 · MT +57,8 · MB −24,2tr | lane_choi.md §5.3 · pb_lane_tien.md §2.3 |
| Tách theo nguồn tuần khoá (hậu kiểm) | 42 lần bộ chọn tự khoá (MT/MB, 250 ngày-miền) **+3,30tr** · z +0,32 · tuần 06/07 khoá theo quyết định anh ký 05/07 +30,25tr (14 ngày-miền — **chưa được phép kết luận**) · MN −9,20tr | C5a · cau_1_choi_tra_loi.md mục 3 #15 |
| Bộ chọn tuần TRONG → NGOÀI cửa sổ chọn | **+0,67…+0,81tr/ngày** trong 60 ngày dùng để chọn → **+0,013tr/ngày** tuần đánh thật · z +0,32 (250 ngày) | lane_choi.md §5.5 · pb_lane_tien.md L8 · mau_thuan_so.md D2 |
| Trang /choi và khuyến nghị | “lời dài hạn” hiện **+0,55tr** vs thật **+0,07 ± 0,19tr**/miền-ngày · khuyến nghị CHƠI/NGHỈ trước 28/11: **465/465** dòng ghi sau giờ xổ ⇒ ảo | CHANGELOG.md:146 · lane_choi.md §5.6 |
| Câu 1 — phương án A (số official cố định), cùng 388 ngày-miền | A −90,4tr · z −0,84 · chênh /choi − A **+114,75tr** (± 68,8) · **z +1,65** — gần hết từ MT (+128,8tr z +2,18, ô lớn nhất trong 3 ⇒ p ≈ 0,09) | lane_choi.md §5.4 · pb_lane_tien.md §2.3, §4.2 |
| Lane test 20/20 (anh khoá 10/05) | đủ ≥ 20 model: MN 88/208 · MT 82/203 · MB 17/139 ngày-miền; **31/10→29/11: 0/90** (giả định `model_count` = số model bỏ phiếu — chưa kiểm) | 8.g · `m08_lane20_out.txt` · `CURRENT_TRUTH_SSOT.md:9507@d87baf6` (= dòng 9545 ở HEAD) |
| n cần để thấy +5 điểm bạch thủ | MN 774–775 · MT 728–729 · MB 590–592 ngày mỗi miền (gộp ≈ 240); lane dài nhất có **208** ngày sạch | mau_thuan_so.md E1, P18 |

*Số dòng `CHANGELOG.md:n` theo commit `d87baf6`; mã A…V, mục 8.a–8.l: Phụ lục m08.*

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| **1. Lane chính** (A1–A90 · lane_choi.md Bảng A) | 90 dòng = 85 có số + 5 chỉ có tên | “đòi nợ” số thua hôm qua `*_ADAPTIVE_EXPLOIT_V1` · xếp tầng `*_HYBRID_V1` · khử bầy `*_DEHERD_V1` · sàng số `*_SCREEN_*` · luật TOTAL-V2/V3 · `*_NGHIEMTHU_1908_V1` | trong 88 chuỗi ≥ 60 ngày chỉ 2 lane MT có z > 1,96; `PROMPT_V2_AB_V1` MT z +2,42 nhưng n = 26, ở MN z −1,24; `*_SCREEN_*` MN/MT 0 ngày sạch / 221 dòng sau hạn | không lane nào có lợi thế; 2 lane MT = **may rủi**; n < 30 ⇒ **chưa được phép kết luận**; 14 lane × miền **không đo được sạch** |
| **2. Bảng lane phụ** (D1–D115 · Bảng D) | 115 dòng | K11a/K15 đẩy lane `OUTPUT_V1` **thẳng vào official** (MB 09/07, MT 10/07 → 31/07) · G2-MB: đuôi giải nhì MB hôm trước ⇒ MN/MT hôm sau | K11a MB 17,4% vs nền 23,5% · K15 MT 27,3% vs 35,5% (n 22–23); G2-MB M1 đo lùi z +2,28 → đo tiến z −1,85; challenger, backtest “v2” toàn hồi cứu; tầng HYBRID toàn ghi sau xổ | **không khác ngẫu nhiên** / **không đo được sạch**; K11a/K15 **chưa được phép kết luận** (tắt 01/08); bộ chấm lane **chết từ 08/2026** |
| **3. Hạ tầng lane** (H1–H8) | 8 | luật “lane test 20/20” · 17 job thử nghiệm trong service · dẹp 6 lane V10919 (01/08) · đưa PRIOR vào official MB 06/06→11/07 · roster A/B CP-L6 | 20/20: 0/90 từ 31/10; PRIOR trong official 36 ngày 13,9% vs nền 23,8%, z −1,40, −24,1tr; V10679/V10680 vẫn chạy 60/60 ngày dù OD-20260801-B cho nghỉ | 20/20 **không đạt từ tháng 8** (đếm theo cột `model_count`, giả định = số model bỏ phiếu — chưa kiểm); PRIOR **KHÔNG ĐẠT**; CP-L6 **ĐÓNG**; lệch §62 ⇒ FU-475 |
| **4. Phiên bản /choi** (V1–V32 · V30a–c) | 32 | 15/06 champion-selector → 18/06 “NÊN CHƠI” → 28/06 trang /choi + vá nhìn lén → 04/07 khoá tuần + khoá ngày → 05/07 MN bạch thủ official → 22/07 khoá đúng hạn → 31/07 biên 2 phút → 28/11 chốt khuyến nghị trước xổ → 29/11 demo /choi trung thực | V10725 theo khuyến nghị: z −0,10, −77,8tr; số đầu bảng “MT_SCREEN_LEAN +50M” ảo (bundle tạo sau xổ); V10753: không nhóm nào có ý nghĩa; V11210 (5 ngày-miền — chưa được phép kết luận): theo khuyến nghị −5,47tr vs luôn đánh −7,75tr | **không bề mặt nào có lợi thế**; đáng giữ: bộ khoá (V10771 · V10834 · biên 2 phút); demo = `CODE_PUSHED`, trang sống **chưa đổi** |
| **5. Nhãn khoá tuần** (B1–B29) | 29 | `MN_BT1_OFFICIAL_V1` 21 tuần · `MB_AI_CHAIN_PRESERVATION_V1` · cặp `MT_HYBRID_V1` + lane khác | chỉ MN đủ ≥ 30 ngày: 123 ngày 42,3% vs nền 41,6%, z +0,15, −8,7tr; 27 nhãn ≥ 5 ngày: z trúng −2,24…+2,28, đối xứng hai phía; ô lớn nhất (MB AI_CHAIN z +2,28) ⇒ p may nhất 0,255 | MN **không khác ngẫu nhiên**; nhãn khác n < 30 ⇒ **chưa được phép kết luận** |
| **6. Kết quả /choi** (C1–C22 · C5a, C5b) | C1–C22 + 2 | theo miền · phương án A · bộ chọn tuần · số “lời dài hạn” · xiên 2 / xiên 3 / 3 càng | 388 ngày-miền z +0,64; A z −0,84; bộ chọn ngoài cửa sổ z +0,32; cược phụ 12 ô, ô lớn nhất may nhất p ≈ 0,17; “theo khuyến nghị” +123,5tr z +2,66 nhưng ghi sau giờ xổ | **không khác ngẫu nhiên**; khuyến nghị cũ **ảo**; tuần 06/07 **chưa được phép kết luận** |
| **7. Phép đo có phán quyết** (E1–E21) | 21 | V11214 · V11212 · EV-gate · Output Lab · TOTAL-V2 · DEHERD · D-30 · prompt ba tầng | 180 cách: 80 lời, 5 có z > 1,96 (đoán bừa ~4,5), p ≈ 0,13–0,18; nguồn xổ 0/42 khai thác được; EV-gate −146,9tr z −1,65; Output Lab MT −59,1tr; TOTAL-V2 −0,26pp; D-30 DIRECT p 0,523 (n cần 897); prompt ba tầng \|z\| 0,76 | **không phép nào ĐẠT**; nguồn xổ **KHÔNG_CÓ_QUY_LUẬT_KHAI_THÁC** |
| **8. Tên chỉ trên giấy** (P1–P55) | 55 | `MT_CONVERSION_GATE_V3` · `*_AI_REGION_SPECIALIST_PROMPT_SHADOW_*` (phần lớn tháng 5) | không có dòng số nào | **CHỈ TRÊN GIẤY** |
| Tuyên bố cũ → đo tiến (8.h) | 21 | DEHERD “THẮNG OFFICIAL +7.9pp TRÊN 267 NGÀY” · AE “edge THẬT … p≈0.038” · Output Lab “+109.8M, ROI +21.6%” (RL-059) · EV-gate “+30M … sạch” (RL-060) | 0/21 đứng được: DEHERD MB đảo dấu z −0,81 · AE MB z −1,23 · Output Lab MT −59,1tr · EV-gate −146,9tr (bản sạch, MTS A5; RL-060 ghi bản module −136,2tr, z −1,51) | **đã rút lại:** RL-054 · 055 · 056 · 057 · 059 · 060 · 061 · 062 · 064 · 065; **chưa có mục rút lại:** DEHERD · V10990 · HYBRID theo tầng (FU-473) · CONSENSUS · V10753 · V10777 · V10787 · PERPOS |
| Cổng và sự cố /choi (8.i) | 12 dòng | MB 24–30/08 khoá sau xổ 7 ngày · `_chour()` không xét ngày · bộ chọn ghép lane đã nghỉ | `_v10891` 124 ngày: khoá /choi 8 trễ + 39 chưa có (18 là MN nghỉ T7); 392 dòng lọt chuỗi chọn, 0/42 lần khoá tuần (MT/MB) bị ảnh hưởng; `_v10834` 393/393 “ok” mà không kiểm khoá có được tạo | số khoá có lúc không sạch; V11212 loại 15 dòng khoá sau giờ xổ |

### Đánh giá

1. **Nguồn xổ không có quy luật để bám:** V11212 kiểm 7 năm, 90 phép đăng ký trước — 0/42 khai thác được; bị loại đúng thứ các lane “mạnh nhất” dùng: số thua hôm qua, cầu chéo miền, miền xổ trước (E4; CHANGELOG.md:82).
2. **Mẫu không bao giờ đủ:** cần ~590–775 ngày mỗi miền; lane dài nhất 208 ngày sạch, lane cũ dựng với cửa sổ đọc 14–60 ngày ⇒ 21 tuyên bố “lane X thắng”, 0 cái đứng được ở đo tiến (mau_thuan_so.md E1; 8.h).
3. **85 lane × miền ít cách khác nhau:** 98/293 cặp cùng miền trùng bạch thủ ≥ 50% số ngày; DEHERD ≡ NGHIEMTHU 97,5–100%; may/rủi đi theo miền — 9 chuỗi đầu đều MT, 5 chuỗi cuối đều MN (lane_choi.md §4, §9).
4. **Dữ liệu bẩn, không ai chấm:** 5.005/16.320 dòng lane (30,7%) tạo sau hạn; bảng xem trước bị ghi lại sau xổ (137/150 ngày khác số, FU-472); bộ chấm chết từ 08/2026, bảng điểm dừng 03/08 ⇒ hệ chưa từng tự ra phán quyết cho lane nào (lane_choi.md §9; D112, D113).
5. **“Chọn phương pháp đang thắng rồi đánh tuần sau” ≈ ngẫu nhiên:** V11214 [C] z +1,14 / +0,15 / +0,76 (cửa sổ 30/60/90 ngày); trừ MN, không nhãn nào đủ 30 ngày để đo (8.e; lane_choi.md §5.2).
6. **MN /choi chính là số official** (99/99 ngày từ 03/08 — chưa qua phản biện); MT +57,8tr từ `MT_HYBRID_V1` (MAY_RUI) cộng official MT kém nền; MB −24,2tr (8.d; KE_HOACH_DON_DEP_20261126.md:90-95).
7. **Kỳ vọng vẫn thiệt 2% vòng quay:** 797 lượt-đài 01/08→29/11 ra −2,00% cả 3 miền; đánh như 5 tháng qua ⇒ −4,8…−4,9tr/tháng; xác suất còn lời sau 12 tháng 31%, sau 36 tháng 19% (G5 ghi 20%) (tien.md C16; CHANGELOG.md:156, :164).
8. **Cái làm được — chỉ về đo:** khoá tuần + khoá ngày (V10771), khoá đúng hạn (V10834, biên 2 phút) cho 408 ngày-miền số khoá, 388 dùng được — nguồn sạch duy nhất; V11210 làm khuyến nghị chấm được từ 28/11.
9. **Số tin được tới đâu:** phản biện độc lập (trích DB riêng 20:34) tái lập 141/141 chuỗi lane + 28/28 nhãn /choi — **0 lệch**; bảng lane phụ, 55 tên trên giấy và các phép E **chưa có phản biện độc lập** (8.k).

### Điều anh cần nhớ

- **Không lane nào, không cách /choi nào lời thật.** Lời nhất (MT, +110,3tr) chỉ ngang mức may nhất trong 88 chuỗi; 7 tuần chưa ai nhìn của `MT_HYBRID_V1` ra z −0,01. Anh hỏi «… tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?» (29/11 ~12:39): đã tính lại 180 cách — 5 cách lời đậm, đúng bằng số đoán bừa cũng tự ra (~4,5).
- **Số “lời dài hạn” trên /choi luôn đẹp vì nằm trong cửa sổ chọn** (hiện +0,55tr vs thật +0,07 ± 0,19tr); khuyến nghị CHƠI/NGHỈ trước 28/11 ghi sau giờ xổ ⇒ mọi số “theo khuyến nghị” trước ngày đó là ảo.
- **+24,4tr của /choi là may (z +0,64)**, là thước chứ không phải tiền anh đặt; 42 lần bộ chọn tự khoá chỉ góp +3,3tr; /choi MN thực chất là số official.
- **Lane test 20/20 không đạt từ tháng 8** (17–18 model; 0/90 ngày-miền từ 31/10 — đếm theo cột `model_count`, với giả định `model_count` = số model bỏ phiếu, **chưa kiểm**) mà không cổng nào báo.
- **Câu 1 còn chờ anh** (sổ tương tác tới 19:32 ngày 29/11 chưa có dòng anh trả lời): A = số official cố định, dừng được hết bộ máy lane còn lại (12 script cron + 17 job thử nghiệm); B = giữ phương pháp đang khoá, thôi đổi tuần. **A không làm anh lời hơn, B cũng không** — A chỉ gọn hơn. Anh nhắn “Câu 1: A” (hoặc B) và “theo dõi giấy: không” (lý do: mã local, chưa đối chiếu máy chủ — RM-13) ⇒ `FU-475 · DD0612 · G4 + G2b · hạn 06/12`; 7 script lane nuôi /choi dừng cùng G4 (QD-085). Khung 10 dòng + ảnh demo: Phụ lục m08, 8.d.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m08 (tệp m08.md).*


---

## 9. Tiền thật và chi phí — đã đặt bao nhiêu, lỗ bao nhiêu, tốn bao nhiêu

**Trả lời ngắn:** Tiền anh thật sự đặt mà có sổ chỉ có 14 ngày (07/05 → 20/05/2026, MN + MT): đặt 68,4tr, lãi +14,9tr, nhưng z +0,90 (z = độ lệch so với ngẫu nhiên, \|z\| dưới 2 coi như may rủi) và mới 14 ngày nên **chưa được phép kết luận**; 21/05 → 01/08 anh vẫn chơi nhưng không có sổ, từ 01/08 dừng tiền thật (QD-013). Mọi số lời/lỗ khác chỉ là **thước tiền** (tiền giả định nếu luôn đánh 50 điểm mỗi số mỗi đài), không phải tiền anh đã mất: 30/03 → 29/11 bạch thủ (1 số) `/du-doan` −123,0tr (z −1,07), lô 2 số −94,1tr (z −0,27), số khoá `/choi` (từ 04/07) +24,35tr (z +0,64) — đều là may rủi quanh mức thiệt 2% cài sẵn của lô. Số "lỗ 133,3tr / 90 ngày" báo anh ngày 01/08 đếm sai (quên 7 lần số về 2 nháy = 34,3tr): đúng là −98,95tr trên vòng quay (tổng tiền đặt giả định) 579,15tr; quyết định dừng vẫn đúng, nhưng số sai **chưa vào sổ rút lại**. Về tốn kém: USD đo được chỉ có OpenRouter ≈ 503,71 USD (các hãng khác không có hoá đơn trong kho), 58,9% token từng đổ vào model chưa từng bỏ phiếu, và nay khoản tốn nhất tính theo token là công đo/kiểm của agent.

> **Cách đọc.** *song thủ / lô 2 số* = đánh 2 số · *nháy* = số lần số về trong một đài (2 nháy = thu gấp đôi) · thước tiền tính theo giá anh quy định (OD-20260726-A) · *nền* = tỉ lệ trúng nếu chọn ngẫu nhiên · *cửa sổ chọn* = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · *đo tiến* = đo trên các ngày sau đó · *chạy bóng* = model chạy, được chấm nhưng không bỏ phiếu · *token* = đơn vị hãng AI tính tiền · `/du-doan` = trang số dự đoán chính thức · `/choi` = trang số khoá để chơi · *tr* = triệu đồng · «…» chỉ dùng cho nguyên văn lời anh.
>
> **Tầng bằng chứng (RM-12):** sổ ví `OWNER_SAID` · thước `REPORT_PROVEN` (tái lập bằng script) · số dư hãng: đo qua cổng tra số dư 24–25/11 · USD tự khai trong CHANGELOG `DOC_SAID`. Không số tiền nào ở tầng `DEPLOYED` / `RUNTIME_PROVEN`; riêng số dòng cron sau G2a (nhóm VH) ở tầng `DEPLOYED`.

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Tiền anh đặt thật có sổ (07/05 → 20/05/2026, MN + MT) | vốn nhập 12,4tr · đặt 68,4tr · thu 83,3tr · **lãi +14,9tr** · ngẫu nhiên −1,37 ± 18,03tr · z +0,90 — **chưa được phép kết luận** | tien.md A1–A2 · pb_lane_tien.md §2.4 |
| Tiền anh đặt 21/05 → 01/08 và sau 01/08 | **không có sổ nào** — KHÔNG ĐO ĐƯỢC / CHƯA RÕ | tien.md A9, A12 |
| Thước 90 ngày tới 01/08 (V10945) | đúng **−98,95tr** trên vòng quay 579,15tr (−17,1% vòng quay) · ngẫu nhiên −11,58 ± 52,5tr · z −1,67; số công bố −133,25tr sót 7 lần về 2 nháy (34,3tr), **chưa vào sổ rút lại** | tien.md B2–B4 · pb_lane_tien.md §2.6 |
| Thước 30/03 → 29/11: bạch thủ · lô 2 số `/du-doan` · số khoá `/choi` (từ 04/07, khoá ≤ hạn §55) | vòng quay 1.548,9 · 3.097,8 · 1.205,5tr ⇒ **−123,0 · −94,1 · +24,35tr** (z −1,07 · −0,27 · +0,64) | tien.md C2–C5 · pb_lane_tien.md §2.3, §2.5 |
| Thước sau khi dừng tiền thật (01/08 → 29/11) | bạch thủ −31,9 · lô 2 số −44,1 · `/choi` +1,3tr (z −0,27 · −0,16 · +0,31) — riêng số `/choi` này lọc "khoá **trước giờ xổ**" (n 320 ngày-miền); theo bộ lọc chuẩn "khoá ≤ hạn §55" thì `/choi` 01/08 → 29/11 = −53,40 + 12,60 + 68,75 − 24,90 = **+3,05tr** (z chưa tính lại) | m09_tinh [3] · `p03_tinh.txt` [4] · `mau_thuan_so.md` A4 |
| Thiệt cài sẵn của lô | **2,00%** cả ba miền — mỗi 100.000đ đặt, lâu dài nhận lại 98.000đ | tien.md F1 |
| USD đo được | OpenRouter **≈ 503,71 USD** luỹ kế tới 24/11 (nạp 510, còn 6,29) · DeepSeek nạp ~20 USD ngày 25/11, **nằm yên 19,94** · Anthropic · OpenAI · Google **không có hoá đơn** | tien.md E12–E16 |
| Token model có bản ghi (01/06 → 29/11) | **364,8 triệu** (cận dưới) · **58,9%** vào model chưa từng bỏ phiếu · riêng `grok-4.20-multi-agent` 31,4% | tien.md E5–E7 |
| Lượt gọi AI (02 → 11/2026) | **≥ 11.998** (cận dưới) · cao điểm ~74/ngày (06–07) · từ 14/09 còn ≥ 9,9–14,7 lượt/ngày tuỳ giai đoạn | pb_lane_tien.md L1 · tien.md E4 · mau_thuan_so.md A1 |
| Token agent đo/kiểm tối 29/11 — **riêng 4 workflow Đợt 2b** | **10,67 triệu** ≈ token model dự đoán cả tháng 11 (10,78 triệu) — **cận dưới**: 81 agent G2 và 9 workflow tổng kết không ghi token; giá máy chủ, gói agent **không có** trong dữ liệu | tien.md E23, E25 |

**Theo tháng — thước tiền 3 miền gộp (luôn đánh đủ 50 điểm/số/đài; không phải tiền anh đã đặt):**

| tháng | token model (triệu) | bạch thủ `/du-doan` | lô 2 số `/du-doan` | số khoá `/choi` (khoá ≤ hạn §55) |
|---|---|---|---|---|
| 03 | không có bản ghi | −0,1 tr (5 ngày-miền) | −0,2 | — |
| 04 | không có bản ghi | **+7,5** (z +0,38) | **+39,5** (z +1,13) | — |
| 05 | ≥ 49,0 (từ 06/05 23:13) | −30,5 (z −0,87) | −46,3 (z −0,89) | — |
| 06 | 60,8 | −28,2 (z −0,81) | **+36,7** (z +1,05) | — |
| 07 | **175,8** | −39,85 (z −1,17) | −79,7 (z −1,67) | **+21,30** (z +0,79; từ 04/07) |
| 08 | 66,7 | −31,85 (z −0,91) | −93,1 (z −1,97) | −53,40 (z −1,54) |
| 09 | 36,6 | −18,4 (z −0,49) | **+26,9** (z +0,82) | **+12,60** (z +0,51) |
| 10 | 14,1 | **+36,75** (z +1,33) | **+63,7** (z +1,66) | **+68,75** (z +2,15) |
| 11 (→ 29) | 10,8 | −18,35 (z −0,49) | −41,6 (z −0,82) | −24,90 (z −0,56) |
| **cộng** | ≥ 364,8 từ 01/06 (≥ 413,8 từ 06/05) | **−123,0** (z −1,07) | **−94,1** (z −0,27) | **+24,35** (z +0,64) |

*Bạch thủ dương 2/8 tháng (04 → 11) · lô 2 số 4/8 · `/choi` 3/5 — dấu đổi theo cửa sổ (từng tháng) là may rủi; số toàn kỳ ở «Trả lời ngắn» là tổng của chính các tháng này. Ô `/choi` tháng 10 (z +2,15) và bạch thủ MB tháng 10
(z +3,17, may nhất trong 24 ô p ≈ 0,018) là ô đẹp nhất trong nhiều ô, không lặp ở tháng 11 ⇒ **chưa được phép kết luận**. Tháng tốn token nhất (07) lỗ
bạch thủ −39,85 tr; tháng 10 lời +36,75 tr; tháng ít model nhất (11, 10,8 triệu token) bạch thủ −18,35 tr — đều trong dao động. Nguồn: `muc2\m09.md` §9.4, TH6, TH7 · `pb_lane_tien\out\p03_tinh.txt` [4]
(cột `/choi` theo bộ lọc ≤ hạn §55; bảng §9.4 của m09 dùng lọc trước giờ xổ, cộng +21,6 tr) · `bu\trace_cu_04_05_va_token_thang_5.md` ý 5 (token tháng 5).*

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---:|---|---|---|
| **TT.** Tiền anh đặt thật (sổ ví, lời anh) | 14 | sổ ví 14 ngày (TT2) · mức đặt 50 hay 100 điểm/đài (TT10) · dừng từ 01/08 (TT11) | MN +11,2tr (z +0,89) · MT +3,7tr (z +0,36) · MB không có; máy chấm khớp 76/76; 27/28 lượt nhập **sau** giờ xổ; cùng 14 ngày thước chỉ +3,3tr | **chưa được phép kết luận** (n = 14 ngày); phần còn lại KHÔNG ĐO ĐƯỢC; mức đặt thật CHƯA RÕ |
| **V.** Số V10945 (01/08) từng ghi nhãn "tiền thật" — thật ra là thước | 14 | 90 ngày "−133,3tr" (V2) · "thiệt cài sẵn ~10% MN/MT, ~14% MB" (V7) | cách cũ không đếm nháy, sót 7 lần về 2 nháy = 34,3tr; đúng: 7 ngày −8,1tr · 30 ngày −31,85tr · 90 ngày −98,95tr (z −1,67); thiệt thật 2,0% (RL-053 đã rút) | **SAI**, chưa vào sổ rút lại (65 mục), 13 + 4 + 13 chỗ gốc chờ ghi chú; gọi thước là "tiền thật" là sai tầng (RM-12) |
| **TH.** Thước tiền `/du-doan` và `/choi` (chỉ số có trước giờ xổ) | 19 | bạch thủ · lô 2 số · số khoá `/choi` (TH2–TH5) · "điểm sáng" MB tháng 10 (TH7) · khuyến nghị CHƠI/NGHỈ (TH13) | ngày trúng bạch thủ 247 vs nền 248,2; MB tháng 10 z +3,17 (may nhất trong 24 ô p ≈ 0,018) rồi tháng 11 z −0,40; khuyến nghị cũ ghi sau giờ xổ 388/388 dòng; bộ chọn tuần TRONG cửa sổ +0,669…+0,813, NGOÀI +0,013tr/ngày; `/choi` vs official cố định: chênh +114,75tr nhưng p ≈ 0,09 — chưa đủ nói hơn | trong dao động; MB tháng 10 **chưa được phép kết luận**; khuyến nghị cũ **ẢO** (vá 28/11); đánh tiếp `/choi` ≈ −4,9tr/tháng |
| **GI.** "Lời trên giấy" đã công bố → đo tiến | 23 | 180 chuỗi số V11214 (GI1) · 88 chuỗi lane (GI2) · Output Lab (GI7) · EV-gate (GI8) | `MT_HYBRID_V1` +112,5tr (z +3,01) **trong** cửa sổ chọn → khối chưa ai nhìn −2,4tr (z −0,01); may nhất trong 180: p ≈ 0,13–0,18 · trong 88: p ≈ 0,10–0,13; Output Lab MT −59,1tr; EV-gate −146,9tr (z −1,65, bản sạch — MTS A5; RL-060 ghi bản module −136,2tr) | **MAY_RUI**; đã rút lại RL-057 · 059 · 060 · 061 · 062 · 064 · 065; V10777 "+7,6M" và "P&L +71,2M" **chưa vào sổ rút lại** |
| **AI.** Chi phí model AI — lượt gọi, token, USD | 25 | 46 LLM: 20 từng bỏ phiếu, 26 chỉ chạy bóng (AI1) · `grok-4.20-multi-agent` (AI9) · Anthropic (AI18) · 206 lượt sandbox thử prompt (AI25) | 58,9% token vào model chưa từng bỏ phiếu (tháng 7: 77,2%); 181,2 giờ chờ model; trace chỉ 370/8.114 lượt (4,6%) có USD; Anthropic hết tiền 11/11, Opus bị cách ly 13 ngày không ai biết; sandbox 0 lần đạt về tỉ lệ trúng | không model nào được chứng minh hơn ngẫu nhiên; chi phí chỉ đo được **một phần**; đã rút lại RL-044 · 045 · 047 |
| **VH.** Vận hành khác — lịch chạy, lưu trữ, công sức | 12 | cron (VH1) · job trong service (VH3) · 975 phiên bản · 1.191 commit (VH9) · cron V81 (VH11) | cron đỉnh 97 → 73 → **52** dòng sau G2a 22:49 ngày 29/11 (`DEPLOYED` — crontab đọc lại khớp từng byte lúc cài, `docs/g2_20261129/g2a_cai_20261129.json`); 42 job, 17 là thử nghiệm; 36/39 panel đo chỉ có lượt gọi trong đúng 1 ngày; V81 đốt token 22 ngày khi nguồn đã chết | phần lớn bảng đo không ai dùng; không tăng tỉ lệ trúng; giá máy chủ không có |
| **KS.** Cơ chế kiểm soát chi phí đã dựng | 11 | khoá token 1 lần/ngày (KS1) · sổ chi phí H-01 (KS3) · giới hạn AI theo miền (KS5) · cắt grok (KS8) · roster ≤ 4 LLM/miền (KS9) · G3a/G3b (KS11) | H-01 làm dở; giới hạn AI chưa từng áp trong 178 ngày; KS9 (13/09): lượt AI/ngày ≥ 60,4 → ≥ 14,7; căn cứ cắt grok là ước tính chưa đối soát; G3b chưa chạy khô (1 lỗi CHẶN + 8 NẶNG + 15 NHẸ) | KS9 hiệu quả lớn nhất nhưng trễ 38 ngày; G3a (ngưng nạp) hiệu lực, G3b CHƯA chạy |
| **KV.** Kỳ vọng toán học của lô | 6 | thiệt cài sẵn (KV1) · hoà vốn (KV3) · kiểm nguồn xổ 2020–2026 (KV4) · cần bao lâu để chứng minh (KV5) | thiệt 2,00% cả 3 miền (797 lượt đài); hoà vốn cần hơn ngẫu nhiên +2,04%; 90 phép đăng ký trước trên 305.667 giải: 0/42 chiến thuật khai thác được; chứng minh vừa hoà vốn cần MN ≈ 90 · MT ≈ 117 · MB ≈ 189 năm (1 số/ngày ở mọi đài) | **không cách chọn số nào đổi được kỳ vọng −2%** |
| **QĐ.** Quyết định của anh liên quan tiền | 8 | OD-20260726-A (QĐ1) · QD-013 (QĐ4) · QD-039 / QD-040 (QĐ5) · QD-080 (QĐ6) · QD-085 (QĐ8) | không áp dụng đo tiến; QD-013 dựa 15/15 tổ hợp không khác ngẫu nhiên; lời anh 06/08 tới 14/09 mới thành mã (tháng 08 còn 19 LLM) | QD-013 vẫn đúng; OWNER_SAID ≠ CODE_DID 38 ngày; ghi chú "trúng 1 đài" của OD-20260726-A sai — phải là mỗi nháy |
| **ĐX.** Đề xuất trong kiểm kê tiền | 1 | 9 đề xuất T1–T9 (tien.md §7) | không áp dụng; T1/T2 ⇔ G3b/G3a · T3 ⇔ G5 · T5 ⇔ G6 · T9 ⇔ G2a/G4 (G2a đã cài, G4 chưa) · T4 · T6 · T8 chưa quyết · T7 chưa vào sổ | chỉ ghi trạng thái |
| **cộng** | **133** | | | |

### Đánh giá

1. **Tiền thật là phần đo kém nhất:** sổ ví chỉ sống 14 ngày, bảng ví RETIRED 05/08, và thước không thay được sổ (cùng 14 ngày thước +3,3tr, ví +14,9tr). Vì vậy câu anh hỏi 29/11 ~11:28 «… mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh» **không trả lời được bằng sổ**, chỉ bằng thước (TT2, TT7, TT8).
2. **Một lỗi đếm phóng to lỗ 34,3tr:** V10945 đếm "đài trúng" thay vì nháy, trái với lời anh «2 náy thì x 2» (~04/2026). Kết luận không đổi chiều: −98,95tr vẫn tệ hơn mức ngẫu nhiên −11,58tr (z −1,67); QD-013 dựa vào 15/15 tổ hợp, không dựa vào số tiền (V3, V4, TT11).
3. **Lỗ đúng cỡ may rủi quanh −2%:** sau 01/08 cả ba cách \|z\| ≤ 0,31; cùng luật "mất 2%" sinh ra cả 14 ngày lãi +21,8% lẫn 90 ngày lỗ −17,1% vòng quay (TH2–TH5, TH17, 9.2).
4. **Mọi "lời lớn" đã công bố đều đo trong cửa sổ chọn** (Output Lab, EV-gate, khuyến nghị `/choi`, bộ chọn tuần); trang `/choi` hiển thị +0,55tr/miền-ngày, số thật +0,07 ± 0,19tr — không khác 0. Ra ngoài cửa sổ, tất cả về −2% hoặc tệ hơn (GI7, GI8, TH13, TH14, TH19).
5. **Nhiều model không mua được tiền thắng:** tháng tốn nhất (07, 175,8 triệu token) bạch thủ −39,85tr; tháng 10 (14,1 triệu) +36,75tr; tháng ít model nhất (11, 10,8 triệu) −18,35tr — đều trong dao động; cắt nửa LLM chưa phát hiện khác biệt (p = 1,0, V11184) (AI8, 9.4).
6. **USD gần như không đo được vì chưa bao giờ có sổ chi phí:** H-01 bỏ dở, 95% lượt không có `cost_estimate` vì lệch tên khoá; chi phí grok: hoá đơn khoá $36,31 hay ước tính $225,14 — chưa đối soát (KS3, AI12–AI16, 9.10 #6).
7. **Cắt lãng phí làm muộn:** roster ≤ 4 + dừng bóng vô hạn chỉ làm 13/09, trễ 38 ngày so với lời anh 06/08; lượt gọi/ngày giảm ~4 lần mà tiền không đổi chiều. Ý anh là cắt model không đo được giá trị, không phải cắt theo đơn giá — agent hiểu sai ít nhất bốn lần (KS9, QĐ5, 9.8).
8. **Về câu anh nói 29/11 ~19:18 «… Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .»:** từ 14/09 chi phí model đã nhỏ (≥ 9,9–14,7 lượt/ngày; OpenRouter 0,05–0,14 USD/ngày); phần tốn còn lại chủ yếu là công đo/kiểm của agent **tính theo token** (giá tiền token agent không có trong dữ liệu) — riêng 4 workflow Đợt 2b tối 29/11 đã bằng cả tháng 11 của model (cận dưới) (AI5, AI14, VH10).
9. **Cổng "đặt tiền lại" của QD-013 không an toàn:** chấm mỗi ngày mà không hiệu chỉnh việc nhìn nhiều lần ⇒ đã "mở" 7 ngày, toàn MB, theo đà MB tháng 10 (z +3,17, may nhất trong 24 ô p ≈ 0,018 — không lặp lại, chưa đăng ký trước ⇒ **chưa được phép kết luận**); tháng 11 MB z −0,40 (GI20, TH7).
10. **Rút lại chưa trọn ở chính con số đứng sau quyết định tiền:** −133,3tr chưa vào `SO_RUT_LAI` (65 mục), 13 + 4 + 13 chỗ gốc chưa gắn ghi chú; chữ RL-053 (đã rút 27/11) còn trong mã local trang quản trị — rút lại thiếu chỗ gốc là chưa rút (V10, V14).

### Điều anh cần nhớ

- **Tiền anh thật sự đặt mà có sổ chỉ 14 ngày: lãi +14,9tr, z +0,90 — chưa được phép kết luận.** Ngoài 14 ngày đó, mọi số lời/lỗ là thước giả định, không phải tiền anh đã mất (TT2, TT9).
- **Số "lỗ 133,3 triệu" là đếm sai; đúng là −98,95tr theo thước (−17,1% vòng quay).** Quyết định dừng tiền thật ngày 01/08 vẫn đúng; số cũ chưa được rút lại trong sổ (V4, QĐ4, V10).
- **Lô tự giữ 2% mỗi đồng đặt; kiểm nguồn xổ 7 năm không thấy cách chọn số nào gỡ được.** Bạch thủ MN 3 đài, một tháng đặt 81tr: kỳ vọng −1,6tr nhưng ± 19,6tr — vì vậy lúc lời lúc lỗ nặng; chứng minh một cách đánh chỉ vừa hoà vốn cần cỡ một đến hai thế kỷ (KV1, KV4–KV6).
- **Tiền API đo được: OpenRouter ≈ 503,71 USD; DeepSeek 19,94 USD còn nguyên** (ngoài roster QD-080); hoá đơn Anthropic · OpenAI · Google chỉ xem được trên trang của từng hãng (AI14, AI17–AI20).
- **58,9% token từng đổ vào model chưa từng bỏ phiếu; không model nào mua được độ chính xác.** Từ 14/09 chi phí model đã nhỏ; tốn nhất bây giờ là công đo/kiểm của agent **tính theo token** (giá tiền token agent không có trong dữ liệu) (AI8, VH10).
- **Chương này không khuyến nghị đặt tiền.** Theo QD-085 G5, tiền cược do anh tự quyết; về toán: mỗi 100.000đ đặt, lâu dài mất 2.000đ (TT13, KV1).

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m09 (tệp m09.md).*


---

## 10. Bộ máy đo lường — mọi phép đo, ngưỡng và phán quyết

**Trả lời ngắn:** Anh viết 29/11 ~19:18: «… Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .» — đúng vậy. Từ 04/2026 tới 29/11/2026 đã dựng **135 phép đo có tên**; **0 phép** cho thấy hệ trúng hơn hay lời hơn chọn ngẫu nhiên — chỉ 7 phép đạt về quá trình và 1 phát hiện âm (5 lớp ghi đè làm hại, tắt đi thì về đúng mức ngẫu nhiên). Hai gốc: kết quả xổ 7 năm không có quy luật khai thác được, và phép đo chỉ dựng 14–60 ngày trong khi muốn thấy +5 điểm bạch thủ cần ~590–775 ngày mỗi miền. Bộ máy chỉ làm được một việc có giá trị — cho thấy không có lợi thế nào đủ lớn để thắng phần thiệt 2% (V11212: 0/42 khai thác được — 16 đã loại trừ tới mức hoà vốn, 26 chưa đủ mẫu để loại hẳn lợi thế nhỏ) — nhưng tốn gấp nhiều lần mức cần.

*Thuật ngữ:* **bạch thủ** = 1 số · **song thủ** = 2 số · **nền** = tỉ lệ trúng nếu chọn ngẫu nhiên · **z** = độ lệch so với ngẫu nhiên, ∣z∣ dưới 2 coi như may rủi · **cửa sổ chọn** = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · **đo tiến** = đo trên ngày chưa nhìn · **may nhất trong K** = xác suất ngẫu nhiên tự ra con số đẹp nhất khi đã thử K cách · **sức mạnh** = nếu lợi thế có thật, đo đủ hạn sẽ thấy được bao nhiêu phần trăm số lần · **thước tiền** = lời/lỗ giả định luôn đánh 50 điểm/số/đài, không phải tiền anh đã đặt · tr = triệu đồng · pp = điểm phần trăm. Tầng bằng chứng (RM-12): các số là `REPORT_PROVEN` (trừ chỗ ghi `DOC_SAID` / `CODE_DID` / `DEPLOYED`); không số nào là `RUNTIME_PROVEN` về lợi thế.

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Phép đo / thử nghiệm có tên | **135**, chưa kể phép thử bên trong (90 · 180 · 24 ô · 38 model · 57 tổ hợp) | DL §0, §14 · BDT dòng 9 |
| Phép ĐẠT về trúng / tiền thật | **0** — đạt quá trình 7 · phát hiện âm 1 | DL §2, §2.2 |
| Phán quyết: bản kiểm kê → sau đọc bù 29/11 | KHÔNG ĐẠT 61 → 67 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 17 → 18 · KHÔNG CÓ NGƯỠNG 11 · CHƯA TỪNG ĐỌC 13 → 7 · KHÔNG ĐO ĐƯỢC 25 → 24 ⇒ hỏng từ thiết kế 49/135 (36%) → 42/135 (31%) | DL §2 · SS §5 · HT T3 · PBH L1 |
| Kiểm nguồn xổ 01/01/2020 → 28/11/2026 (V11212) | 90 phép đăng ký trước · 305.667 giải · **0/42** chiến thuật khai thác được | DL §3 · CHANGELOG.md:146 |
| 180 cách chọn số (V11214) | 5 chuỗi z > +1,96 — đúng mức ngẫu nhiên kỳ vọng ~4,5 · may nhất trong 180: p ≈ 0,13–0,18 | DL §4 · MTS D1 |
| Cần bao lâu để chứng minh +5 điểm bạch thủ | ~590–775 ngày mỗi miền · gộp 3 miền 718 miền-ngày ≈ 240 ngày ≈ 7,9 tháng (α 0,05 hai phía · sức mạnh 80%) | DK:41 · NC50 §2 · MTS E1 |
| Bảng n cần treo từ 10/08 | ghi “+5pp → 115 ngày (3,8 tháng)” = sức mạnh 50% ⇒ mô phỏng: lợi thế thật chỉ bắt được 50,4% số lần (hẹn 240 ngày: 81,3%) | NC50 §0, §1 dòng 4, 10 |
| Số đã công bố phải rút lại | **65** (RL-001 → RL-065; 12 mục ngày 29/11) + ít nhất 18 đề xuất rút chưa vào sổ | RL · MTS mục 5 · NC50 §4 |
| Bộ máy còn chạy | 183 bảng đo / lane · 1.808.160 dòng (109 còn ghi) · 73 dòng cron (ảnh 20:00 ngày 29/11; 52 sau G2a 22:49 — `DEPLOYED`, crontab đọc lại khớp từng byte) · 42 job service (17 thử nghiệm) + 20 khối đo nhúng | DL §6–§8 · MTS P8 · SS S2 · `g2a_cai_20261129.json` |
| Chi phí đo (chỉ đo được một phần) | 214,9 triệu token (58,9% token có bản ghi 01/06 → 29/11) vào model chưa từng bỏ phiếu · tối 29/11, riêng 4 workflow Đợt 2b: 10.674.433 token agent (cận dưới — G2 và đợt tổng kết không ghi token) ≈ token model dự đoán cả tháng 11 | TI E6 · TI E25 |

*Ký hiệu nguồn (DL, RL, NC50, MTS…) và mã A01…G36: xem Phụ lục m10.*

### Đã thử những gì

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| **A** · Kiểm tổng 27–29/11 | 14 phép | MT_HYBRID_V1 (A07) · bốn tháng 24 ô (A09) · cổng QD-013 (A14) | +112,5tr (z +3,01, cửa sổ chọn 01/07 → 28/11), một trong hai lane lời nhất trong 180 chuỗi ⇒ khối chưa ai nhìn 07/05 → 30/06 +5,5tr, z +0,33 (7 tuần 11/05 → 30/06 z −0,01); 2/24 ô ∣z∣ > 2, MN lô z +2,01 (chưa được phép kết luận) không lặp ở MT (+0,02) / MB (+0,35); MB “mở” 7 ngày, 30 ngày gần nhất z −0,06 | KHÔNG ĐẠT 10 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 3 · KHÔNG ĐO ĐƯỢC 1 |
| **B** · Đợt 2b 29/11 | 10 | Output Final Lab · TOTAL-V2 · điều kiện luật A→B · EV-gate | MT “+109,8tr” (đã rút lại RL-059) ⇒ −59,1tr; “+8,04pp” (dữ liệu sau giờ xổ, đã rút lại RL-064) ⇒ −0,26pp; z +3,67 trong cửa sổ chọn ⇒ z +0,02; “+30tr” (đã rút lại RL-060) ⇒ bản sạch −146,9tr, z −1,65 (MTS A5; RL-060 ghi bản module −136,2tr, z −1,51) | KHÔNG ĐẠT 6 · KHÔNG CÓ NGƯỠNG 2 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 2 |
| **C** · Đợt 2a 26/11 | 5 | ghép /nghiem-thu × official · prompt 3 tầng · bầy đàn | 19,01% vs 18,10% (z 0,99); 141 cặp lệch, z +0,76; độ phân tán 0,47 → 0,61; tỉ lệ trúng: không phát hiện khác biệt (phép thiếu sức — chưa được phép kết luận) | KHÔNG ĐẠT 4 · ĐẠT quá trình 1 |
| **D** · Đợt 1 27/11 | 4 | lane D-30 · lane CAP5 · gan hội tụ | n 93, p 0,523, ngoài cửa sổ nghiêng về official (35,1 vs 40,9); 0 cặp hợp lệ; −0,94 điểm | KHÔNG ĐẠT 1 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 1 · KHÔNG ĐO ĐƯỢC 2 |
| **E** · Đối chiếu 24–27/11 | 30 | luật soi cầu · trọng số vs luật thô · khuyến nghị CHƠI/NGHỈ | trong cửa sổ chọn z +7,3…+8,3 ⇒ đo tiến tới 28/11 MN z +0,07 · MT +0,78 (+1,7 điểm, n 423) · MB ≈ −2,37 (kém nền); −2,93 điểm, z −1,80; 388/388 dòng ghi sau giờ xổ ⇒ số ảo | ĐẠT quá trình 5 · KHÔNG ĐẠT 5 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 5 · KHÔNG ĐO ĐƯỢC 15 |
| **F** · Tháng 8–9/2026 | 36 | hệ vs đánh bừa · tắt 5 lớp ghi đè · 38 model vs chọn bừa | 15/15 tổ hợp không phân biệt được với ngẫu nhiên ⇒ dừng đặt tiền thật 01/08; McNemar 15/3, p 0,0075 ⇒ về đúng nền; 0/38 model vượt ngưỡng | ĐẠT — phát hiện ÂM 1 · ĐẠT quá trình 1 · KHÔNG ĐẠT 23 · KHÔNG CÓ NGƯỠNG 1 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 5 · KHÔNG ĐO ĐƯỢC 5 |
| **G** · Tháng 4–7/2026 | 36 | đấu loại 15 phương pháp TOTAL · đưa lane MB/MT vào official · 28 luật BH-pass | hold-out: không cách nào vượt DEHERD_V1 có ý nghĩa; chạy thật 4 tốt / 5 xấu (−4,9tr) · 3 tốt / 4 xấu (−9,8tr); đọc muộn 29/11: 60,0% vs nền 60,4% (z −0,22) | KHÔNG ĐẠT 12 · KHÔNG CÓ NGƯỠNG 8 · CHƯA ĐƯỢC PHÉP KẾT LUẬN 1 · CHƯA TỪNG ĐỌC 13 · KHÔNG ĐO ĐƯỢC 2 |
| Kiểm nguồn xổ 2020 → 2026 (A01) [DL §3] | 90 phép | đều 100 ô / từng đài · gan · nóng/lạnh · số hôm trước · đài A ⇒ B · miền trước ⇒ sau · bạc nhớ | 48 phép lệch: không phép nào lệch; 42 phép độ nâng: 0 khai thác được — 16 đã loại trừ ở mức hoà vốn, 26 chưa loại trừ vì mẫu chưa đủ (không phải tín hiệu) | KHÔNG CÓ QUY LUẬT KHAI THÁC |
| 180 cách chọn số (A05) [DL §4] | 180 chuỗi | 39 lane · 16 model · official · số khoá /choi × 3 miền × bạch thủ / song thủ | z > +1,96: 5 (ngẫu nhiên ~4,5); thứ hạng nửa đầu × nửa sau Spearman −0,013; “chọn cách đang lời nhất rồi đánh tuần sau” z +1,14 / +0,15 / +0,76 | KHÔNG ĐẠT — các z +3 là chuỗi may nhất trong 180 |
| 57 mục chờ dữ liệu sống (V11190) [DL §5.2] | 57 | lane G2-MB (FU-367) | 108 ngày, z cao nhất −0,52 | ĐẠT 19 (toàn cổng / hook / giao diện / lane đủ output / phân tán — 0 mục về tỉ lệ trúng) · TRƯỢT 12 · HẾT TIỀN ĐỀ 11 · CHƯA ĐỦ MẪU 2 · KHÔNG ĐO ĐƯỢC 4 · CẦN ANH NHÌN 9 |
| Phép quá hạn, không ai đọc [SS §5 · DL §9] | 13 phép + 159 mục FU đo treo | G08 · G18 · `_v10801` · FU-192 | 6 phép đọc bù 29/11 (5 KHÔNG ĐẠT, 1 chưa được phép kết luận), 7 vẫn chưa có bản đọc; `_v10801` nhánh “đóng” kích hoạt 12/08, 109 ngày sau mới ghi | FU-192 treo 112 ngày; FU-186 / FU-203 đóng trễ 111 ngày |
| Sổ rút lại [RL] | 65 mục + ≥ 18 đề xuất | RL-059 Output Lab · RL-064 TOTAL-V2 · RL-065 luật EV | 8 số cửa sổ chọn / rò dữ liệu đều mất khi đo tiến, 134–164 ngày mới rút; preset ra số cuối vẫn chọn theo số RL-059 | theo bảng chung G1–G6 (Phần II.2): G1 cửa sổ chọn 8 · G2 sai nền/thước 8 · G3 nâng tầng 13 · G4 không tái lập 9 · G5 đọc sai nguồn 20 · G6 nêu trước khi kiểm 7. *(Phụ lục m10 xếp theo cách khác: đếm/chép lệch 14 · chẩn đoán sai 11 · nâng tầng 9 · cửa sổ chọn 7 + rò dữ liệu 1 = 8 số ở cột trước · thước sai 7 …)* |
| Cron (G2 soát 29/11) [G2 · CL:9-13] | 38 script · 73 dòng | `_v10979` (báo xong sớm): ~146 / ~237 lượt/ngày | 81/81 agent soát ⇒ dừng ngay 12 · sau G4 9 · cần anh 8 · giữ 9; thêm 18 dòng dừng 26–27/11, 23 lệnh tắt cũ | A 15 script / 23 dòng dừng tối 29/11 (còn 52 dòng — `DEPLOYED` 22:49, kiểm sống 30/11 chờ FU-469) · B 12 / 33 chờ G4 · C 11 / 16 giữ |
| Job trong service [DL §8] | 42 job + 20 khối đo nhúng | — | 4 job không có chữ mô tả ngoài tên; 5/17 job thử nghiệm là nguồn số khoá /choi MT | CORE 21 · EXPERIMENT 17 · GUARD 4 |
| Bảng trong DB [DL §6 · SS S3] | 183 bảng đo / lane + 18 bảng cổng | bảng chấm “promote model” vòng tròn (PROMOTION trúng 100%) | 35/87 bảng shadow đã chết; 34 bảng đo + 10 bảng lane ghi hằng ngày mà không tệp nào đọc số; DB 1.099,6 MB (26/11; 29/11: 1.114,6 MB), tăng ~3,7 MB/ngày | đo / shadow 150 (88 còn ghi) · lane 33 (21 còn ghi) |
| Sổ theo dõi FU [DL §9] | 705 mã · 112 đã khép | — | — | CLOSED_PASS 70 (gần hết cổng / hook / giao diện) · CLOSED_FAIL 12 · CLOSED_REPORT 13 · CANCELLED 8 · “không có tín hiệu” 9 |
| CHANGELOG có cờ đo [DL §12] | 116 / 981 mục đủ ba cờ | — | — | cờ chỉ để lần theo, không phải phán quyết; 135 phép soạn tay từ đây |
| Sổ đăng ký thử nghiệm mới (cổng `_v11208`) [DL §11 · NC50 §1 dòng 26] | 0 mục | — | cổng không kiểm ngày đọc (khai 14 / 60 ngày vẫn qua) — `CODE_DID` mã local | chưa có hệ quả; đề xuất thêm phép kèm thử chặn (RM-15) |
| Bảng n cần treo từ 10/08 [NC50] | 4 dòng | công thức thiếu vế sức mạnh | ghi 29 / 45 / 115 / 319 ngày, đúng chuẩn 61 / 95 / 240 / 660; FU-400 đóng ở z −1,80 (sức mạnh của n 752 chỉ 52%) | sức mạnh 50% — một mắt xích, không phải nguyên nhân duy nhất |

*Nhóm A–G: DL §2.1. 10.15 và hai mục bổ sung (23 cặp số hai nguồn, 15 dòng đối chiếu, 14 chỗ sửa số) không đổi kết luận nào: “−133,3tr” của V10945 là thước tính sót, đúng −99,0tr (z −1,67); combo-no-token MT z +2,37 — "may nhất trong 54" (mô phỏng giữ tương quan) p 0,376 · cận trên Bonferroni ×54 = 0,609 — chưa được phép kết luận; đóng băng vs học lại không phát hiện khác biệt (MN +2,8 điểm, z +0,52 — chưa được phép kết luận).*

### Đánh giá

1. **Được — câu trả lời rõ, nhưng âm:** không phát hiện lợi thế nào đủ lớn để thắng phần thiệt 2% — 0/42 chiến thuật khai thác được (16 đã loại trừ tới mức hoà vốn, 26 chưa đủ mẫu để loại hẳn lợi thế nhỏ) [DL §3]; 180 cách chọn số chỉ 5 cách z > +1,96 ≈ mức ngẫu nhiên ~4,5 [DL §4].
2. **Được — gỡ cơ chế tự làm hại, dừng tiền đúng lúc:** tắt 5 lớp ghi đè (McNemar 15/3, p 0,0075) ⇒ MB −0,98pp, MT −0,08pp so nền — về đúng mức ngẫu nhiên, không lời thêm [DL:117]; dừng đặt tiền thật từ 01/08 (QD-013) vì 15/15 tổ hợp không khác đánh bừa [DL:114].
3. **Được — tự bắt lỗi:** 65 số sai đã rút, nhiều số bắt trước khi dùng; nhưng luật đo chỉ thành văn từ 08/2026 [RL · CLAUDE.md §61].
4. **Không được — không có gì để tìm:** nguồn xổ không có quy luật khai thác ⇒ 0/135 ĐẠT là điều phải xảy ra [DL §3].
5. **Không được — cỡ mẫu sai từ thiết kế:** luật đã ký N_min = 12 (QD-028), n ≥ 40 (QD-027), trong khi cần ~590–775 ngày mỗi miền; với +5 điểm gộp 3 miền, phép đo 14 ngày chỉ có sức mạnh 11%, 60 ngày 30% [SS S17 · DK:41 · NC50 §3].
6. **Không được — thắng thua không định, hoặc định sau khi nhìn:** 11/135 phép không ngưỡng; ít nhất 4/10 phép Đợt 2b đặt ngưỡng sau khi đã thấy số trong cửa sổ chọn [DL §2 · PQ2b].
7. **Không được — tới hạn không ai đọc, thước sai, nhìn nhiều lần:** 13 phép quá ngày đọc (còn 7 sau đọc bù); 25/135 không đo được (nhãn vòng tròn, rò cửa sổ, ghi sau giờ xổ, bộ chấm gãy từ 03/08); cổng QD-013 đọc mỗi ngày × 3 miền không hiệu chỉnh ⇒ MB “mở” giả 7 ngày (z +2,05…+2,31), không tài liệu nào ghi nhận [DL §2 · SS §5 · DL:64].
8. **Không được — chỉ có nút dựng, không có nút đọc và đóng** (§52) ⇒ 183 bảng, 159 mục đo treo, 35/87 bảng shadow chết vẫn trong DB; cùng câu trả lời lẽ ra có từ một buổi sáng kiểm nguồn xổ 29/11 (V11212) [DL §6 · §9].

### Điều anh cần nhớ

- **135 phép đo, 0 phép thắng** về trúng hay tiền. Thứ duy nhất “thắng” là phát hiện 5 lớp ghi đè làm hại — tắt đi thì về đúng mức ngẫu nhiên.
- **Số đẹp trong cửa sổ chọn đều mất khi đo tiến** — số chưa qua đo tiến không phải bằng chứng. 65 số đã rút lại; 8 số loại này nằm 134–164 ngày mới rút; ít nhất 18 số khác đề xuất rút chưa vào sổ.
- **Gốc rễ:** kết quả xổ 7 năm không có quy luật khai thác được (V11212). Bảng n cần dùng đặt hạn từ 10/08 ghi 115 ngày thay vì ~240 ngày gộp 3 miền, nên hạn đặt theo nó chỉ bắt được lợi thế thật 1 lần trên 2. Sửa câu chữ luật RM-21 cho khớp **cần anh ký**.
- **Cổng QD-013 “mở” 7 ngày ở MB** (22/10 → 23/11) vì đọc mỗi ngày mà không hiệu chỉnh việc nhìn nhiều lần — **chưa được phép kết luận** là lợi thế (không lặp ở MN/MT, tháng 11 MB z −0,40).
- **Bộ máy còn lớn:** chỉ nhóm C (11 script / 16 dòng cron) là canh gác / chốt giờ; nhóm B và 17 job thử nghiệm trong service chờ G4 (FU-475, cần anh quyết, hạn 06/12).
- **Khoản tốn nhất hiện nay (tính theo token) là công đo / kiểm của agent:** riêng 4 workflow Đợt 2b tối 29/11 đã dùng 10,67 triệu token agent ≈ toàn bộ token model dự đoán tháng 11 — cận dưới, vì 81 agent G2 và đợt tổng kết không ghi token.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m10 (tệp m10.md).*


---

## 11. Notion — những gì từng ghi ở đó và tiêu chí/cơ chế bị quên

**Trả lời ngắn:** Notion là sổ ghi chính của dự án tháng 01→05/2026, rồi thành sổ song song do TanPhatAI (agent ghi Notion thay anh) viết 23/07→04/10/2026. Bằng chứng trên đó dừng ở 10/09/2026: Notion không biết 42 phiên bản và 11 quyết định QD-075→QD-085 về sau. Phần anh hỏi «… học tập retrain mà anh không thể nhớ nổi nữa …» (29/11/2026 ~19:23) nằm ở đây: 4 tiêu chí học tập anh từng khoá chưa bao giờ thành cổng máy, 16 quyết định anh khoá 24–27/08 chỉ có trên Notion, ba cơ chế từ tháng 2–3 vẫn chạm số công bố mà chưa từng được kiểm chứng. Đo lại 29/11: chưa đo được học lại hằng tuần làm trúng hơn (đóng băng vs học lại z +0,52 — chưa được phép kết luận), và không kế hoạch hay tiêu chí nào trên Notion dẫn tới lợi thế khi đo tiến.

> **Cách đọc.** bạch thủ (BT) = 1 số · nền = tỉ lệ trúng nếu chọn ngẫu nhiên (định nghĩa đúng theo RM-21) · z = độ lệch so với ngẫu nhiên, ∣z∣ dưới 2 coi như may rủi · cửa sổ chọn = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · đo tiến = đo trên những ngày sau khi đã chọn · học lại (retrain) = model học lại dữ liệu mới · AUC = điểm phân biệt của model học máy, 0,5 = bốc thăm · W+P = tính cả trúng một phần; W-only = chỉ trúng trọn · lift = tỉ lệ trúng chia cho nền · n / N = cỡ mẫu.
>
> **Tầng bằng chứng (RM-12):** số “kho đo” (đo chỉ đọc trên DB production) là `REPORT_PROVEN`; số Notion chép lại lúc đó là `DOC_SAID` (phần lớn không tái lập được — Đánh giá 9); “mã local” là `CODE_DID`, chưa kiểm máy chủ; không có gì mới ở tầng `DEPLOYED` / `RUNTIME_PROVEN`. Ký hiệu nguồn như phụ lục (NO = bản kiểm kê Notion).

### Con số chính

| Con số | Giá trị | Nguồn |
|---|---|---|
| Trang / nguồn Notion đã mở đọc | 74 (≥ 76 tính cả 2 trang bước khác mở) → 60 mục kiểm kê | NO PHẦN G · BDT dòng 13 |
| Khoá tra chỉ Notion giữ | 11 khoá tra / 94 mẫu tra không có ở đâu trong kho | NO PHỤ LỤC Z |
| Mốc bằng chứng cuối của Notion | 10/09/2026 01:24 (V11173) ⇒ lạc hậu ≈80 ngày; sửa trang cuối 04/10 17:10 UTC (= 05/10 00:10 giờ VN) | NO A-01 · GD09:26, 187 |
| Notion không biết | 42 phiên bản V11174→V11216 (số V11203 để trống) · 11 quyết định QD-075→QD-085 | CL:405 · ODL (K3) · TL §2.8 |
| Quyết định chỉ có trên Notion | 16 trong 17 quyết định “OWNER LOCKED” D-13…D-29 (D-17 trùng OD-20260731-A) | NO A-02 · TL §4.4 · ODL |
| Tiêu chí học tập khoá trên Notion không thành cổng máy | 4/4 | NO C-02, B-12, A-08, D-03 · TC G2 |
| Học lại Chủ nhật | 36 Chủ nhật 29/03→29/11: 29 OK · 7 FAILED — hỏng 7 trong 9 Chủ nhật liền 17/05→12/07 | NO D-01 · PBH §2.1a · MTS C5 |
| AUC bản mới cao hơn bản cũ | 149/294 = 50,7% (z +0,09) — như tung đồng xu; 294 = cặp model × miền × lượt học lại | PBH §0 mục 2, §2.1b · MTS C6 |
| Bản đóng băng vs bản học lại (MN, cửa sổ hẹn trước) | 47,8% vs 45,0%, nền 42,9%, +2,8 điểm, z +0,52 ⇒ không phát hiện khác biệt — chưa được phép kết luận | PBH §0 mục 2 · MTS C1 |
| 28 luật “BH-pass” Notion để treo — đo tiến | n 728: 60,0% vs nền 60,4%, z −0,22 ⇒ không đạt | QL B3 |
| 479 bundle LIVE (Notion tự ghi 09/09) | bạch thủ 31,7% vs nền gộp 34,0% ⇒ `NO_EVIDENCE_OF_LIFT` | NO A-04 |
| Số Notion trùng sổ rút lại | 4/65 (RL-002 · RL-014 · RL-024 · RL-031) | K1 · SR |

**Tiêu chí anh đã đặt — có thành máy không** (bảng trả lời «Một số tiêu chí, cơ chế, học tập retrain mà anh không thể nhớ nổi nữa …», 29/11 ~19:23):

| # | tiêu chí | nguồn | thành máy chưa |
|---|---|---|---|
| 1 | hơn ngẫu nhiên ≥ 3 điểm **và** z ≥ 2 mới đặt tiền lại | QD-013 (01/08) | **có** — cổng `_v10945` 19:00 mỗi ngày; đã "mở" giả 7 ngày cho MB vì đọc mỗi ngày không hiệu chỉnh |
| 2 | khuyến cáo lane cần n ≥ 40 | QD-027 | **có** — `_v10725_champion_selector.py:211, :224` (`REC_MIN_LONG_N` = `REC_WD_MIN_N` = 40, mã local); sổ ghi `SUPERSEDED_BY_QD066` |
| 3 | cỡ mẫu tối thiểu N_min 12 | QD-028 | **có** — `_v10991_sample_gate.py:43` `MIN_N = 12` (mã local); nhưng xa n cần thật (MN 774 · MT 729 · MB 591 ngày mỗi ô) |
| 4 | sàn pool combo-super ML ≥ 4 · AI ≥ 3 | `CLAUDE.md` §59 | **có** trong mã; MN từng thủng sàn (2 AI) tới khi anh nạp tiền 25/11 |
| 5 | roster 11/11 mỗi miền + giải đấu model hằng tuần | QD-080 (13/09 ~20:44) | roster **có**; giải đấu tuần **0 lần chạy** |
| 6 | thử nghiệm có n cần > 120 ngày phải anh duyệt | QD-084 (27/11) | **có** — cổng `_v11208` từ 27/11 |
| 7 | từ 29/11 mọi thử nghiệm mới phải có mã QD | QD-085 G1 (cổng K4) | **có** — cổng `_v11208` K4 |
| 8 | "Do NOT retrain models until policy is fixed" — sửa chính sách trước, học lại sau | Notion C-02 (15/03) | **chưa** — 0 chỗ trong kho |
| 9 | học lại / làm mới dữ liệu xong mới chạy lại miền sau | lời anh 11/05 23:14 (Notion B-12) | **chưa** — 0 nhãn kiểm trong mã |
| 10 | gieo hạt ngẫu nhiên + đánh phiên bản trước mọi so sánh học lại | Notion A-08 (10/09) | **chưa** — LSTM / meta chưa gieo hạt (mã local) |
| 11 | AUC lệch > 0,02 là nhiễu, không phải cải thiện; đối chiếu bản đóng băng vs bản học liên tục | Notion D-03 Watchdog (sửa 11/08) | **chưa** — 4 chu kỳ "⏳ Chờ setup" |

*Dòng 1–7 = 7 ngưỡng hành động đã ký (`bu\bang_da_thu_bao_nhieu.md` dòng 7); dòng 8–11 = 4 tiêu chí học tập bị quên (Phụ lục m11 · `muc2\m11.md` A-08, B-12, C-02, D-03). Danh mục đầy đủ mọi tiêu chí chấm/đo qua thời gian vẫn chưa có (Phần IV c).*

### Đã thử những gì

| Nhóm (phụ lục) | Số mục | Ví dụ tiêu biểu | Kết quả khi đo tiến | Phán quyết |
|---|---|---|---|---|
| A. Lớp `00 · CURRENT CONTROL` (TanPhatAI, 23/07→04/10) | 16 | nguyên tắc đo lường 09/09; Grand Overhaul 5 sóng; Core Issues | Notion tự ghi: `NO_EVIDENCE_OF_LIFT` (CI-01); 0/13 model vượt có ý nghĩa sau Bonferroni (A-04, A-14) | LỊCH SỬ; nguyên tắc đo còn giá trị; Grand Overhaul hết hiệu lực (Wave 3/4/5 không bắt đầu) |
| B. Lịch sử sớm 01→05/2026 | 20 | Roadmap 19/01 hứa +15–30%; Phase 1.5 “7 phương pháp thống kê”; guard + strength (độ tự tin AI tự khai); MB_D_v2, Top2 A/B | 0 pha đạt; MB_D_v2 break_ratio 0,3379 > 0,05 ⇒ AUTO_DISABLE; Top2 A/B 0 chính sách qua cổng; gan 2–9 ngày, lô rơi, bạc nhớ, số hay về: kiểm 7 năm đã loại trừ khi gộp 3 miền (từng miền riêng một số phép chưa loại trừ) (B-16, B-19 · QL E5–E10) | phần lớn BỊ BÁC / HẾT HIỆU LỰC; guard, strength calibrator còn sống, chưa kiểm chứng |
| C. Chẩn đoán & thiết kế 03–05/2026 | 12 | P2-B0 (15/03); “Do NOT retrain models until policy is fixed”; khung 3 tầng “hệ CÓ thêm giá trị” | khung 3 tầng dùng nền sai (RM-18), nền đúng không phát hiện lợi thế (RL-043); C-12 “73% vs 43%” sai thước — nền đúng 83,5% vs 81,4% (z +0,65) (QL F2) | P2-B0 đúng hướng; C-03 BỊ BÁC; C-04 chưa được phép kết luận (N = 22–26/ô); C-02 tiêu chí bị quên; C-09 đã đảo ngược |
| D. Học tập / retrain / tiêu chí model | 12 | lịch học lại Chủ nhật; Watchdog “lệch > 0,02 = nhiễu”; đóng băng vs học liên tục; 28 luật “BH-pass”; ngưỡng gan | AUC mới > cũ 50,7% (z +0,09); đóng băng vs học lại z +0,52; luật đào: trong cửa sổ chọn +7,5 / +13,8 / +20,7 điểm, ngoài ≈ 0; 28 luật z −0,22; gan hội tụ z +0,18 (PBH · QL B3, E3) | D-08, D-09 BỊ BÁC; D-04 treo; D-05 chưa rõ; D-12 mất dấu (CSDL lỗi 404) |
| E. Việc liên quan Notion ở tệp khác | 9 | §52F “đồng bộ Notion bắt buộc” (06/05→12/05); luật ghi-Notion đã bỏ vẫn còn trong mặt luật; 6 kế hoạch không đóng; trọng số lane MB = 1,0 | E-06 mô phỏng hứa net +9, thực tế MB thua 8 ngày liền (GD01:122); V20 chỉ có số “day-1” ⇒ 1 ngày, chưa được phép kết luận | E-01 hết hiệu lực; E-06 BỊ BÁC; E-05 bỏ, không đóng; E-02 rủi ro agent đi ghi Notion |
| 11.2 Sổ quyết định Notion D-01…D-30 | 30 | D-16 trần 500 giây; D-14 thiếu official ⇒ DEGRADED; D-09 cấm promote M2s bằng backtest hậu-xổ | D-09 đúng: trước giờ xổ M2s − M0 −0,26 điểm (n 381) ⇒ không đạt (RL-064) | 16/17 chỉ ở Notion; D-16 chưa cài; D-04, D-07, D-15 lệch sổ kho; D-14 ngược QD-049; D-30 = QD-072 đã đóng |
| 11.3 Việc mở OI-01…OI-40 | 40 | OI-02 tính lại M2s trước giờ xổ; OI-09 khoá `/choi` trước FINAL; OI-36 CAP5 | OI-02 không đạt; OI-09 lỗi thật: MB thiếu khoá 7 ngày liền 24→30/08 (TC B7) | đóng băng 01/09; OI-11, OI-19, OI-23 Notion ghi CLOSED, sổ FU kho chưa đóng; 8 mục an ninh / hạ tầng chỉ ở kho riêng |
| 11.4 Core Issues CI-01…CI-18 | 18 | CI-01 `NO_EVIDENCE_OF_LIFT`; CI-09 ghi đè BT; CI-13 RNG chưa seed | khớp kho: V11212 0/42 cách chơi có lợi thế khai thác được (0/90 phép đăng ký trước) | phần lớn khớp; bốn mục Notion ghi sai đã có mục rút lại: CI-06 "payload thuần ngữ cảnh đã khai tử" → đúng là hoãn, chưa tốn token (RL-046) · CI-07 bộ hợp đồng ứng viên UCC chỉ có ở máy local, không có trên máy chủ (RL-019) · CI-09 ghi đè bạch thủ "73/79" → 64/79 tái lập được (RL-024; RL-022: 79/571) · CI-10 3 càng: 32 nhãn WIN sai đều ở dữ liệu dựng bù tháng 3 (RL-041) |
| 11.5 PD1…PD10 · C1…C9 · 10 cổng V105.27 | 29 | PD8 “WR(W+P) là thước SSOT”; PD9 mốc MN ≥ 60% · MT ≥ 55% · MB ≥ 45%; PD10 tắt guard 7 ngày | D-2 cho MN +0,031 điểm ⇒ không khả thi; MB_D_v2 AUTO_DISABLE (QL F3) | PD8 bị đảo 01/04; PD9 vô nghĩa với thước BT; PD10 HOLD không đóng — guard vẫn chạy; C2, C5 REFUTED; C7 BỊ BÁC |
| 11.6 Tiêu chí học tập / retrain H-01…H-27 | 27 | H-05 sửa chính sách trước retrain; H-09 học lại trước khi chạy lại miền sau; H-13 “lệch > 0,02 = nhiễu”; H-16 seed RNG; H-18 edge-gate 31/05 | tối ưu trọng số: trong mẫu +9,20, ngoài mẫu −6,98 (n = 23); bộ đang chạy “may nhất trong 69 bộ”: trong mẫu z +2,54 → 11 tuần sau z +0,90; cổng lợi thế kho mở giả 7 lần cho MB (HT-18 · TC C8) | 4 tiêu chí bị quên; chưa đo được học lại làm trúng hơn; H-10, H-11 (lưới đỡ) còn giá trị; H-20, H-21 treo; H-26: kho đếm lại 67 cơ chế |
| 11.7 Công thức nguồn (4 bản) · giải được soi (3 bản) | 7 | bản 11/05 thêm D-2 cho MN; bản 08/2026 bỏ G5 MN/MT | kiểm 7 năm, miền trước ⇒ miền sau cùng ngày: gộp −0,28% — đã loại trừ (QL F7) | bản cuối bỏ D-2 (QD-064); bỏ G5 không ghi lý do; MB tầng ML vẫn thiếu MN(D) (FU-299) |
| 11.8 Luật cross-region gốc của anh (12/02) | 6 | MT-01 (MB G7 cặp 2 → MT ngày sau); MN-03 (ĐB Quảng Nam đảo chữ số → MN) | MT-01 1,75× (n không ghi); MN-02 1,48×, MN-03 1,85× chỉ N = 5 ⇒ chưa được phép kết luận; “số về miền trước dễ về MB” 23,8% = đúng nền (z +0,06) (QL D4) | HẾT HIỆU LỰC từ 16/03; CSDL gốc lỗi 404 ⇒ không tái lập được |
| 11.9 Cơ chế thời Notion còn chạy, chưa kiểm chứng | 9 | `prediction_guard` (thắng 14 ngày < 40% ⇒ SKIP); `strength_calibrator`; `sliding_window` (tính một lần 10/02); `weight_optimizer` | chưa từng có thí nghiệm đối chứng; Notion 15/03: CHOT 43,8–45,2% < SKIP 57,9–62,0% (W+P, n không ghi); `weight_optimizer` 0 lần ghi từ 13/09 | còn chạm số công bố ⇒ ứng viên tắt khi dọn G4; tác dụng chưa được phép kết luận |
| 11.10 Số Notion đã rút lại | 11 | “0/105 luật qua cổng” (RL-002); “46/72” (RL-014); “73/79” (RL-024); M2s backtest hậu-xổ (RL-064) | M2s đo trước giờ xổ −0,26 điểm ⇒ không đạt | ĐÃ RÚT LẠI — cấm trích như tín hiệu; đúng là “0/105 kiểm ngoài mẫu”, 64/79 |
| 11.11 Việc Notion để treo | 15 | forward audit 28 luật (mốc 31/08); FU-285; FU-320; FU-299; D-16 | 28 luật không đạt — mốc 31/08 không ai đọc tới 29/11; FU-285 không phát hiện khác biệt (z +0,52 — chưa được phép kết luận) | đã đóng: FU-430, FU-394, D-30, SC-12; treo quá hạn: FU-320, FU-299; FU-285 BLOCKED (hạn 15/12) |

*Ngoài bảng:* 11.1 dòng thời gian · 11.12 — 11 chỗ chưa rõ · 11.13 độ phủ đọc · 11.14 — 20 chỗ hai nguồn nói khác; cần anh chốt (câu 21 nhóm D, Phần IV a): **M6** cổng DEHERD — Notion D-07 "≥ 21 ngày, dẫn official, không thua miền nào" khác sổ kho QD-068 (16,3 điểm / z 1,96 / 63 ngày), không bên nào ghi thay bên kia · **M8** sổ nào là sổ quyết định chính — luật chung trên Notion nói Notion, luật dự án (`CLAUDE.md` §56) nói `OWNER_DECISION_LEDGER.json` · **M16** FU-438 / FU-442 — Notion ghi đã đóng, sổ FU kho còn mở (cần mở báo cáo V11127 để xác nhận).

### Đánh giá

1. **Được — giữ lịch sử kho không có:** CHANGELOG có 0 tiêu đề mang ngày 01–02/2026; roadmap, Phase 1.5, luật cross-region 12/02, 4 bản công thức nguồn, 16 quyết định D-13…D-29 chỉ đầy đủ ở Notion [K2 · NO A-02, B-01…B-06].
2. **Được — đo tháng 3 đi trước kho:** P2-B0 (15/03) thấy PARTIAL thổi phồng WR 36–52 điểm, WR chỉ-WIN thật 11–14% ⇒ chuyển sang thước W-only/BT [NO C-01].
3. **Được — có chỗ đúng hơn sổ kho:** D-14 khớp mã V11136, còn QD-049 vẫn ACTIVE với nghĩa ngược [TC G4]; D-09 đúng (−0,26 điểm) [SR RL-064].
4. **Không được — 0 kế hoạch / tiêu chí dẫn tới lợi thế đo tiến:** roadmap +15–30% → 0 pha đạt; 28 luật “BH-pass” z −0,22; cross-region 7 năm −0,28%; gan hội tụ z +0,18 [NO B-01 · QL B3, F7, E3].
5. **Không được — số đẹp chỉ có trong cửa sổ chọn:** luật đào +7,5 / +13,8 / +20,7 điểm trong cửa sổ, ≈ 0 ngoài; bộ trọng số đang chạy là bộ may nhất trong 69 bộ, 11 tuần sau còn z +0,90; ngưỡng cỡ mẫu cũ thấp xa n cần thật (~590–775 ngày mỗi miền cho +5 điểm BT) [NO D-08 · HT-18 · MTS E1].
6. **Không được — tiêu chí học tập không thành cổng, đo sau xác nhận lo ngại:** AUC mới > cũ 50,7%; học lại chỉ nhích +0,6 điểm so với đối chứng (z +0,18, 39/78 lần tốt lên); đóng băng vs học lại z +0,52 [PBH §0, §2.1 · MTS C1, C6].
7. **Không được — lỗi thấy từ tháng 3 mà thí nghiệm sửa bị HOLD:** guard chọn tệ hơn; strength nghịch kết quả (MB, W-only: 63,6% ở strength < 2,5 vs 8,8% ở ≥ 7,0; n từng nhóm không ghi ⇒ chưa được phép kết luận về độ lớn); 8 tháng sau vẫn chạm số công bố [NO B-05, C-01 · HT-25, HT-32].
8. **Không được — hai sổ song song lệch cả hai chiều:** 16 quyết định chỉ ở Notion; 11 quyết định và 42 phiên bản kho không có trên Notion; anh trả lời «duyệt» SC-12 trên Notion 07/09/2026 00:21 mà IDE trễ 3 ngày mới biết [TL §2.8, §4.4 · GD09:121].
9. **Không được — số Notion phần lớn không tái lập được:** CSDL gốc lỗi 404; lift 1,48× / 1,85× chỉ N = 5; số W+P tháng 3 dùng nền sai thước; 4 số trùng sổ rút lại [NO D-12, B-02, C-03 · K1].
10. **Kết luận:** Notion chỉ nên là kho lịch sử. Giá trị còn lại là danh mục tiêu chí và cơ chế bị quên (phụ lục 11.6, 11.9) để anh quyết giữ hay bỏ khi dọn G4; 16 quyết định D-13…D-29 cần anh chốt một lần: vào sổ kho hay hết hiệu lực.

### Điều anh cần nhớ

- **Đừng tra trạng thái hiện tại trên Notion.** Bằng chứng dừng ở 10/09/2026; Notion không biết QD-084 (đóng băng đường dự đoán) và QD-085 (đóng hẳn mục tiêu “nâng tỉ lệ trúng”).
- **16 quyết định anh khoá 24–27/08 (D-13…D-29) chỉ nằm trên Notion.** D-16 (trần 500 giây) chưa từng cài; D-04, D-07, D-15 ngược hoặc lệch số với sổ kho (QD-084, QD-068, FU-208/QD-081); D-14 thì Notion đúng hơn (QD-049 cần sửa).
- **Bốn tiêu chí học tập chưa bao giờ thành cổng máy** (bảng "Tiêu chí anh đã đặt" ở trên, dòng 8–11). Đo 29/11: **chưa đo được** học lại hằng tuần làm trúng hơn (đóng băng vs học lại z +0,52 — chưa được phép kết luận; AUC mới hơn cũ 50,7% — như tung đồng xu).
- **Ba cơ chế tháng 2–3 vẫn chạm số công bố, chưa từng được kiểm chứng:** guard 40%, strength calibrator, độ sâu thống kê tính một lần 10/02 rồi đứng yên 9,5 tháng (lift âm chỉ do nền đếm cả đuôi trùng — RL-042 — nên **chưa được phép kết luận**). Cả ba là ứng viên tắt khi dọn G4.
- **Luật soi cầu gốc của anh (12/02) và 28 luật “BH-pass” đều không qua đo tiến.** Các số 1,75× / 1,48× / 1,85× không dùng làm căn cứ được; dữ liệu gốc đã mất (lỗi 404).
- **CLAUDE.md §57.1 ghi Notion “đứng đông từ 01/08/2026 16:43” — chưa đúng.** Lệnh anh 01/08/2026 11:04 «… không được cập nhật vào Notion nha em.» cấm Agent IDE ghi; TanPhatAI vẫn ghi tới 04/10 — câu này nên sửa.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m11 (tệp m11.md).*


---

## 12. Độ phức tạp của hệ — mã nguồn, job, bảng dữ liệu, tài liệu, quy tắc quản trị

**Trả lời ngắn:** Phần ra số cho anh nhỏ: theo tên khoảng 53 tệp mã, 21 job, 3 dòng cron khoá `/choi`, 23 bảng (≈ 231 MB), 2 trang. Còn lại là đo lường, thử nghiệm, quản trị và đồ bỏ hoang: 510/674 tệp mã trên máy chủ không ai nạp hay gọi; đo lường/thử nghiệm chiếm 17/42 job, 56/73 dòng cron, ~180–200/260 bảng, 7/14 trang — mà cả kỳ 135 phép đo/thử nghiệm có tên, đạt về trúng/tiền **0**. Hệ «quá cũ kỹ» (lời anh 29/11 ~19:23) vì mọc kiểu vá sau sự cố, chốt dừng mà không tắt hết, và chính cổng/quyết định đang khoá không cho gỡ. Đợt dọn từ 26/11 mới chạm lịch chạy (cron 90 → 73 dòng chạy → 52 sau G2a 22:49 ngày 29/11 — tầng `DEPLOYED`, crontab đọc lại khớp từng byte), chưa chạm bảng và tệp.

> **Lời anh:** «Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .» — 29/11 ~19:18 (sổ ghi ~19:15) · «… hệ thống đã quá cũ kỹ rất rất nhiều thông tin cần xem xét đó em .» — 29/11 ~19:23 (sổ ghi ~19:30, đã đính chính) [STO:745-748].
>
> **Cách đọc.** *tệp sống* = được service (chương trình chạy liên tục trên máy chủ) nạp hoặc cron đang bật gọi tới (đọc tĩnh) · *job* = việc hẹn giờ trong service · *cron* = lịch hẹn giờ của máy chủ · *shadow/lane* = chạy thử song song, không ảnh hưởng số chính · *cổng* = chương trình tự chặn khi vi phạm luật · *mặt* = tệp luật agent đọc · FU = việc theo dõi · RL = mục rút lại số sai · *G2a/G4* = hai bước dừng thử nghiệm của gói GỌN (QD-085); G4 dừng nhóm B cùng lúc làm `/choi` trung thực · *theo tên* = xếp theo tên tệp/bảng, chưa đọc từng cái · *z* = độ lệch so với ngẫu nhiên, \|z\| dưới 2 coi như may rủi · *cửa sổ chọn* = khoảng ngày đã dùng để chọn cách, số đo trong đó không phải bằng chứng · *may nhất trong K* = cách đẹp nhất trong K cách đẹp một phần nhờ may · *bạch thủ* = 1 số. Phán quyết chỉ nêu, không đề xuất.
>
> **Tầng (RM-12): `REPORT_PROVEN`** — đếm từ mã, crontab, DB, nhật ký, tệp thật chụp trên máy chủ 29/11 lúc 19:42–19:43; không số nào `RUNTIME_PROVEN`; G2a sau giờ chụp ở tầng `DEPLOYED` (lượt cài 22:49:04 đọc lại crontab từ máy chủ, khớp từng byte: md5 `261cbbdb`, 52 dòng chạy — `docs/g2_20261129/g2a_cai_20261129.json`); `RUNTIME_PROVEN` chờ kiểm sống 30/11 (FU-469). **Nguồn** (ký hiệu Phụ lục m12): MA ma_nguon.md · TL tai_lieu.md · LS lich_su.md · KH docs/KE_HOACH_DON_DEP_20261126.md · CL CHANGELOG.md @d87baf6 · MTS mau_thuan_so.md · BDT bang_da_thu_bao_nhieu.md · DTG DONG_THOI_GIAN_TOAN_BO.md · TI tien.md · DL do_luong.md · SM mau_thuan_va_luat.md · GD10 gd10.md · STO docs/SO_TUONG_TAC_OWNER.md · RL docs/SO_RUT_LAI.json.

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Lõi ra số (theo tên) | ≈ **53** tệp · **21** job · **3** dòng cron khoá `/choi` · **23** bảng ≈ 231 MB · **2** trang | MA §7 |
| Mã `.py` trên máy chủ | **674** tệp, **164** sống ⇒ **510** không ai nạp/gọi; **46%** số dòng `web/backend` (100.787/217.061) ở tệp không ai gọi; máy local thêm **1.393** tệp | MA §0, §2.1, §2.3, §2.6 |
| Job trong service | **42** (21 lõi · 17 thử nghiệm · 4 canh), ~**425** lượt/ngày; **17** khối đo nằm ngay trong job cào kết quả (BDT đếm 20, kể cả 3 bộ đo cuối job chấm model) | MA §3, §3.1; BDT dòng 3, 9 |
| Crontab lúc chụp | **170** dòng · **73** chạy · **38** chương trình · ~**237** lượt/ngày · **56/73** dòng đo lường/thử nghiệm; sau G2a (`DEPLOYED`, đọc lại lúc cài 22:49): **52** dòng chạy | MA §4, §7; MTS P8 |
| Cơ sở dữ liệu | **1.114,6 MB** · **260** bảng (+ ~3,7 MB/ngày); **~180–200** bảng đo lường tuỳ cách phân loại (theo tên 200 · 817 MB ≈ 73% DB; theo nội dung 183); ngừng ghi mà mã còn đọc **47** (144,7 MB) · không ai đọc **33** (28,2 MB) · rỗng **11** | MA §5, §5.1, §7; KH:106; DL:381; MTS P9 |
| Giao diện | **14** trang (người chơi cần 2) · **228** đường API; `/monitoring` 618 KB, 75 hàm nạp khi mở, 44 hàm tự làm mới mỗi 60 giây | MA §6, §6.1 |
| Tài liệu `docs/` | **665** tệp · **503,3 MB**, **486,9 MB (97%)** là bản sao dự án khác; 96/153 tài liệu gốc không mã/luật nào nhắc, **22** mồ côi tuyệt đối | TL §2.1, §2.3 |
| Quy tắc quản trị | **12** tệp luật · **422.552** ký tự (CLAUDE.md 51.502 tự nạp mỗi phiên) · **104** mục: **14** đủ sáu mặt, **79** chỉ một mặt · 21 RM · 52 mã vi phạm | TL §3.1–§3.7 |
| Sổ sách | quyết định **87** mục · FU **352** mã: **167** treo, **118** quá hạn, 52 chờ anh, chưa kể **76** mục nhãn mở bộ đọc không thấy (trong 113 mã đời đầu) · rút lại **65** mục | TL §4.1, §5.1–§5.2; BDT dòng 11b; DTG §4.1; RL |
| Công agent | một tối 29/11, riêng 4 workflow Đợt 2b: **10.674.433** token (cận dưới — 81 agent G2 và đợt tổng kết không ghi token) ≈ toàn bộ token model dự đoán tháng 11 (10.777.273) | TI E25 |

### Đã thử những gì

Đếm **đơn vị vật lý**, không cộng với số "đã thử bao nhiêu" ở chương khác; "kết quả khi đo tiến" = đà phình theo thời gian hoặc kết quả sau khi dọn.

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---:|---|---|---|
| **A.** Mã nguồn (MA §2, §8.1; KH:152) | 9 | 15 tệp không sống có câu ghi vào 4 bảng khoá, 6 trong đó gắn cứng đường DB kèm lệnh xoá/sửa `predictions` (đếm 26/11) | script `_v1xxxx_` mới trên máy chủ theo tháng: 05: 15 · 06: 26 · **07: 79** · 08: 50 · 09: 44 · 10: 0 · 11: 29 (chưa tệp nào sống); so với 26/11 thêm 27, mất 0 | lõi PHẢI GIỮ, RỦI RO mỗi lần sửa (`main.py` 22.164 dòng) · 510 tệp không sống: GÁNH NẶNG, ứng viên dời (anh chưa chốt), trừ danh sách cấm dời (27 tệp, `migration_*`, `scripts/`, tệp lane) |
| **B.** Job trong service (MA §3; LS §4.2; CL:238) | 6 | 5 job thử nghiệm là nguồn số khoá `/choi` MT; 17 khối đo chạy **bên trong** job ra số | lời gọi hẹn giờ 12 (03) → 45 (08–09) → 40 (11); 24 → 28/11: 420–425 lượt/ngày, 0 lượt lỗi; 5 job tắt từ 31/05 vẫn chạy rỗng mỗi tối tới 27/11 | lõi + canh PHẢI GIỮ · 17 job thử nghiệm CHỜ G4 · 5 job rỗng **ĐÃ GỠ** 28/11 · khối nhúng: chưa nguồn nào nói G4 có tắt không |
| **C.** Crontab (MA §4, §8.2; LS §4.1) | 8 | 35 tệp gốc của dòng đã tắt kéo theo 178 tệp — bật lại một dòng là cả chuỗi chạy lại | dòng đang bật: 16 (31/05) → 83 (31/07) → 71 (01/08) → **97** (đỉnh 11/09) → 90 (26/11) → 73 (27/11) → 52 (sau G2a, `DEPLOYED`) | nhóm A 15 chương trình / 23 dòng: dừng ở G2a · B 12 / 33: CHỜ G4 · C 11 / 16: PHẢI GIỮ; dòng không chạy 97 → 121 (agent tính, chưa đếm trên máy chủ) |
| **D.** Cơ sở dữ liệu (MA §5, §8.6; DL:384) | 13 | 4 bảng khoá 216,3 MB; `gan_signal_shadow_v100` 67,3 MB ngừng ghi từ 10/05 mà mã còn đọc | 741 MB / 251 bảng (21/08) → 1.099,6 / 257 (26/11) → 1.114,6 / 260 (29/11); bộ tự chấm 87 bảng shadow (ALIVE 52 · DEAD 35; 38 nhãn KEEP_DIAGNOSTIC không ngưỡng) — chấm mà không quyết | 23 bảng ra số PHẢI GIỮ · 47 bảng CHỜ gỡ điểm đọc (bảng của FU-391 và cặp cohere: giữ) · 33 bảng ứng viên phần lớn, **trừ** 4 bảng `v11178_*` (phép kiểm QD-076) và `v10810_*` (vật chứng) · bảng shadow còn ghi: không cắt theo tuổi |
| **E.** Giao diện (MA §6.1; KH:111; CL:19-20) | 4 | 7/14 trang là trang đo | nginx 12 → 26/11: 36/39 panel đo chỉ có lượt gọi trong đúng 1 ngày — cửa sổ chỉ 3 ngày có hoạt động ⇒ **chưa được phép kết luận** là không cần | 7 trang đo CHỜ (G4 + phép C22 khoá số hàm nạp chỉ được tăng) ⇒ gỡ panel phải sửa cổng cùng lúc |
| **F.** Tài liệu (TL §2) | 9 | `docs/Du Doan XS/` 211 tệp · 486,9 MB chép vào 24/06; CHANGELOG 3,10 MB · 975 phiên bản | tài liệu gốc sửa lần cuối theo tháng: đỉnh 08 (57 tệp), 10: 0; kho công khai từ V10921: 253/259 bản đủ hai tệp; Notion chậm 42 phiên bản (V11174 → V11216; số V11203 để trống) | kho công khai GIÚP THẬT · bản sao: ứng viên dời (sau soát người đọc) · 22 mồ côi: ứng viên lưu trữ (dò tên không chứng minh vô dụng) · Notion tách đôi: RỦI RO |
| **G.** Quy tắc quản trị (TL §3, §4) | 15 | 52 mã vi phạm, đa số dùng 0–9 lần; 6 chỗ luật đã bãi bỏ còn nằm nguyên văn; sổ quyết định: 8 mục mất đối tượng sau QD-084/085 mà sổ chưa ghi, 4 lệch thực tế (agent đọc từng mục) | cổng commit 293 lần, chặn 28; cổng báo cáo toàn dải trượt 68/68, bản thiếu đứng 39 từ 10/09 | cổng commit · RM · sổ rút lại · bốn mặt version: GIÚP THẬT · cổng báo cáo luôn đỏ ⇒ hết giá trị báo động · 79 mục một mặt: CHƯA XẾP |
| **H.** Chi phí bảo trì (TI E24–E25; KH:265-267; MTS P23) | 6 | 1.191 commit kho riêng (`d87baf6`) · 725 commit kho công khai (`fd53279`) | tiền API model dự đoán đo được một phần (OpenRouter ≈ 503,7 USD · DeepSeek 19,94 USD nằm yên · ba hãng không có hoá đơn); giá token agent, giá thuê máy: không có trong dữ liệu; CPU/RAM từng job: **chưa đo** | GÁNH NẶNG — tốn nhất hiện nay là công agent · xoay log ~150 MB, DB rác ~38,6 MB, 3 bản DB cũ ~2,0 GB: anh chưa chốt |
| Chín nguyên nhân hệ cũ kỹ — 12.I (LS §0, §4.1, §7.1; CL:33-34) | 9 | 7 lần chốt dừng (4 lần dừng đào/đo 28/06 · 29/07 · 01/08 · 10/09 + 3 lần khác) | không lần nào giữ được: cron đang bật 71 (01/08) → 97 (11/09); 2 lane nghỉ từ 01/08 vẫn chạy 60/60 ngày trong tệp `.sh` mà phép kiểm chỉ đọc crontab báo xanh | đủ 9 nguyên nhân ở Đánh giá ý 5 |
| Dọn dẹp 26/11 + gói GỌN — 12.H (GD10:288-325; CL:5-17; BDT dòng 10) | 40 + 7 | 27/11: cron 81 → 73 dòng, `_v10979` 240 → 146 lượt/ngày; 28/11: gỡ 5 job rỗng, báo giả `_v10785` 113 → 0/ngày | G2a cài 22:49:04 ngày 29/11 — `DEPLOYED` (crontab đọc lại khớp từng byte; kiểm sống 30/11 chờ FU-469); Đợt 0a gần như chưa làm (chỉ FU-451(a) đã rút, RL-052); Đợt 3 (bảng, log, DB cũ, dời ~249 script) anh chưa chốt; G4 chờ Câu 1 của anh | mới chạm lịch chạy, chưa chạm bảng và tệp · cả kỳ 384 kế hoạch/lịch: đúng hẹn chỉ 82 (21%), bỏ/không làm/không đọc 132 (34%) |
| Lệch số giữa các nguồn — 12.J (RL; GD10:292) | 28 | "424 job khác nhau" (sổ kiểm kê 21/08) — thật ra 424 là lượt/ngày, hệ có 42 job | đọc lại ở HEAD `a385d79`: sổ rút lại 0 mục nhắc "424", "16 bảng", "6,5 MB" ⇒ ba số sai của sổ 21/08 **chưa rút lại ở chỗ gốc** | ghi cả hai số, dùng số có phép đo tái lập |

### Đánh giá

1. **Được:** cổng commit chặn 28/293 commit sai (16 lần trích một cửa sổ chọn làm bằng chứng, 7 lần ghi phiên bản thiếu mặt), tốn 63,2 phút trong 96 ngày [TL §3.8]; dọn từ 26/11: cron đang bật 90 → 73 dòng, ~349 → ~237 lượt/ngày [KH:103; MA §4].
2. **Được một nửa — canh lúc chạy:** 52 phép kiểm con bắt 21 lỗi thật, kèm 14 đợt báo động giả, 9 lỗi lọt mọi cổng, 0 kênh đẩy cảnh báo tới anh [BDT dòng 3].
3. **Không được — đo không ra lợi thế:** Đợt 2b 10 phép: không đạt 6 · không có ngưỡng 2 · chưa được phép kết luận 2 · đạt 0 [SM §4]; V11214 tính lại 180 chuỗi cách chọn số (trong ≈ 386 ± 15 cách đã thử): 5 chuỗi z tiền > 1,96 (ngẫu nhiên kỳ vọng ~4,5), p "may nhất trong 180" ≈ 0,13–0,18; một trong hai lane lời nhất trong cửa sổ chọn 01/07 → 28/11 (`MT_HYBRID_V1` +112,5 tr, z +3,01, V11214) — ra ngoài cửa sổ chọn (7 tuần 11/05 → 30/06) z −0,01 ⇒ `MAY_RUI` (không phân biệt được với may rủi) [CL:82; BDT dòng 1; MTS D1, D3]; nguồn xổ 2020–2026, 90 phép đăng ký trước: không có quy luật khai thác được [CL:146].
4. **Không được — quản trị nặng hơn hệ được quản trị:** 422.552 ký tự luật, cổng báo cáo luôn đỏ, 118/167 việc treo quá hạn, hai sổ quyết định song song (kho ↔ Notion) [TL §3–§5].
5. **9 nguyên nhân hệ cũ kỹ [m12 §12.I]:** vá sau sự cố (21 RM, 65 lần rút lại số) · script một lần không dọn · chốt dừng mà bộ máy chạy tiếp · tắt cơ chế không tắt cron/bảng/mã · đo lường quấn vào đường ra số và tiền thật · cổng, quyết định khoá độ phức tạp · sổ kiểu nhật ký · kho ↔ Notion tách đôi · 71 ngày đứng (15/09 → 24/11) rồi mới dọn.
6. **Vì sao chưa gỡ ngay:** 5 job + 7 chương trình cron nhóm B nuôi số khoá `/choi` MT/MB ⇒ đợi G4; 17 khối đo chung hàm với money-board; C22 khoá số hàm nạp; QD-055/058/059/063 cấm DROP bảng; 27 tệp cấm dời [CL:9-29; KH:152].

### Điều anh cần nhớ

- **Lõi ra số nhỏ:** ≈ 53 tệp, 21 job, 3 dòng cron khoá `/choi` + 10 chương trình canh nhóm C, 23 bảng, 2 trang; còn lại là đo lường, thử nghiệm, quản trị.
- **Bộ máy đo không mua được tỉ lệ trúng mà vẫn tốn** (135 phép cả kỳ, 0 đạt về trúng/tiền; nguồn xổ không có quy luật; tốn nhất bây giờ (tính theo token) là công agent — riêng 4 workflow Đợt 2b một tối đã 10,67 triệu token, cận dưới) — dọn nó không mất gì về khả năng dự đoán đo được.
- **Hệ «quá cũ kỹ» (29/11 ~19:23) vì chồng lớp, không phải vì tuổi:** 510 tệp không ai gọi, 80 bảng ngừng ghi, 97 dòng cron không chạy nằm lại (sau G2a là 121 — agent tính: 170 + 3 dòng thêm − 52 dòng chạy, chưa đếm trực tiếp).
- **Dọn theo thứ tự, không xoá mù:** G2a → G4 (chờ Câu 1 của anh) → rồi mới tới bảng và tệp, sửa cổng + sổ quyết định cùng lúc. Không ai ghi chưa chắc là không ai đọc (RM-20); có bảng là vật chứng, có script là bằng chứng tái lập số đã công bố.
- **Số sai chưa rút lại:** ba số của sổ kiểm kê 21/08 ("424 job khác nhau" · "16 bảng ngừng ghi còn người đọc" · "6,5 MB"); câu ví dụ RM-21 ở 6 tệp luật ("3,8 tháng" để thấy hơn ngẫu nhiên +5 điểm phần trăm bạch thủ) là sức mạnh 50% — có lợi thế thật cũng chỉ bắt được 1 lần trên 2; chuẩn cổng `_v11208`: ~240 ngày gộp 3 miền, ~590–775 ngày mỗi miền. Sửa câu chữ luật cần anh ký [MTS E1, R1].

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m12 (tệp m12.md).*


---

## 13. Tranh luận owner–agent, yêu cầu sửa lặp lại và bài học quy trình

**Trả lời ngắn:** Trong các cuộc tranh luận có phán, anh đúng hoặc bắt được lỗi agent **91/135 lần (67%)** — sau soát **97/146 (66%)** — chủ yếu về cách làm việc: đo mãi, quên, cẩu thả, “chi phí” là lãng phí chứ không phải đơn giá. Agent đúng 19 lần, chủ yếu khi phản biện bằng số; còn mọi giả thuyết “có quy luật” của cả hai bên (10, sau soát 15) đều về nền khi đo ngoài mẫu. “Đo mãi không ra” là lỗi quy trình của agent: dựng thử nghiệm 14–60 ngày cho câu hỏi cần ~590–775 ngày mỗi miền, công bố trước khi kiểm (65 số phải rút lại trong sổ, ≥ 115 lần đính chính), và việc treo chỉ sống khi có phiên (296/329 việc chưa xong, 82/384 kế hoạch xong đúng hẹn). Viết thêm luật không chữa được: **17/21 luật “sai lầm lặp”** đã tái phạm sau khi thành luật.

> *Thuật ngữ:* **nền** = tỉ lệ trúng nếu chọn ngẫu nhiên · **z** = độ lệch so với ngẫu nhiên, |z| dưới 2 coi như may rủi · **n cần** = số ngày phải đo mới đủ sức thấy một mức chênh · **cửa sổ chọn** = khoảng ngày đã dùng để chọn cách làm (số đo trong đó không phải bằng chứng; **ngoài mẫu** = ngày nằm ngoài khoảng đó) · **bạch thủ** = 1 số · **lô** = trúng nếu số về ở bất kỳ giải nào · **rút lại** = đính chính ngay tại chỗ đã công bố · **RM** = sổ “sai lầm lặp” (`CLAUDE.md` §61) · **FU** = mục theo dõi · **QD** = quyết định của anh.
> *Tầng (RM-12):* số đo dưới đây là `REPORT_PROVEN`; riêng các chỗ đọc thẳng tài liệu trong kho (khối V10947, V20.3.37.94 trong `CHANGELOG.md`, số mục `docs/SO_RUT_LAI.json`, trạng thái QD-015…018) là `DOC_SAID`; không câu nào ở tầng `DEPLOYED` / `RUNTIME_PROVEN`. Đếm tranh luận / lời than là đếm theo nhãn, không phải phép đo (RM-09).

### Con số chính

| con số | giá trị | nguồn |
|---|---|---|
| Tranh luận anh – agent | 201 dòng, 135 có phán: anh đúng / bắt lỗi agent **91 (67%)**, agent đúng 19. Sau soát: 218 dòng, anh đúng **97/146 (66%)** | Phụ lục §13.1 (nhãn tệp giai đoạn, gom tay) |
| Lời anh chê / nhắc lại / phàn nàn | **195** trong 783 dòng nguyên văn (sau soát 241) | §13.2 · `loi_owner.json` |
| Số đã rút lại | trong sổ **65** (tháng 8: 7 · tháng 9: 40 · tháng 11: 18); **19** đã có việc / quyết định dựa vào; **13** sống 97–164 ngày mới bị rút. Cộng ngoài sổ (GĐ08 31 · GĐ09 9 · GĐ10 4 · GĐ05 6) ⇒ **≥ 115** lần đính chính | §13.3, §13.4, §13.9 · `docs/SO_RUT_LAI.json` |
| Luật “sai lầm lặp” tái phạm sau khi thành luật | **17/21 RM** (số tối thiểu ghi được); 14 RM ≥ 2 lần, 8 trong đó chưa thấy cổng máy riêng (tính cả đợt tổng kết 29/11: 15 và 9) | §13.5 · `CLAUDE.md` §61 |
| Việc anh giao / agent hẹn | 329 ⇒ 235 chưa làm · 61 làm dở · 33 đã làm (thường muộn / gián tiếp) ⇒ **296 (≈ 90%) chưa xong** | §13.6 · DONG_THOI_GIAN §4.1 |
| Kế hoạch / lịch / checkpoint | 384 ⇒ xong đúng hẹn **82 (21%)** · một phần / muộn 103 (27%) · bỏ **132 (34%)** · huỷ có ghi 25 (7%) · còn treo 42 (11%) | §13.10 · DONG_THOI_GIAN §3.1 |
| Cửa sổ thử nghiệm so với n cần | **14–60 ngày** cho câu hỏi cần **~590–775 ngày mỗi miền** | §13.11 ý 1 · `docs/DUC_KET_HE_DU_DOAN_20261127.md` §3.2, §4 |
| Từ tín hiệu “không hơn ngẫu nhiên” đầu tiên tới quyết định | **292 ngày** (10/02 → QD-085 29/11); 120 ngày kể từ V10945 (01/08) đo 15/15 tổ hợp không phân biệt được với ngẫu nhiên | Tóm tắt ý 6 · Đánh giá (DUC_KET §1) |
| Quãng không có phiên | **71 ngày** (15/09 → 24/11): 9 hạn 16–20/09 trôi 100% | §13.11 ý 7 · gd09 §11.1 |
| Chi phí của chính việc kiểm số | **10,67 triệu** token agent của riêng 4 workflow Đợt 2b tối 29/11 (cận dưới — 81 agent G2 và 9 workflow tổng kết không ghi token) ≈ token của mọi model dự đoán cả tháng 11 (10,78 triệu) | §13.9 · `tong_ket/tien/tien.md` mục 7 |

### Đã thử những gì

*Ở nhóm quy trình, “kết quả khi đo tiến” = kết cục khi đối chiếu tới 29/11.*

| nhóm | số mục | ví dụ tiêu biểu | kết quả khi đo tiến | phán quyết |
|---|---|---|---|---|
| Tranh luận anh – agent (§13.1) | 201 (sau soát 218) | GĐ05 (16–31/07) anh sửa agent 25/37 dòng; GĐ09 anh phải tự soi mã nguồn hai lần (13/09 ~22:00 · 14/09 ~12:49) mới chỉ ra chỗ agent báo quá | anh đúng 91/135 có phán; agent đúng 19, chủ yếu khi phản biện bằng số | anh đúng ở phần lớn tranh luận về cách làm việc |
| Giả thuyết “có quy luật” (trong §13.1) | 10 → 15 | giải nhì MB D-1…D-3 → MN: V10641 loại (hơn nền +0,0 điểm), FU-367 đo tiến 109 ngày 9/9 mức KHÔNG CÓ · biến đổi chữ số MB → MT: 0/153.228 luật sống sau kiểm nhiều phép thử (V107) | tất cả về nền ngoài mẫu | không có quy luật khai thác được — khớp V11212 (29/11) |
| Lời chê / nhắc lại (§13.2) | 195 (sau soát 241) | «Anh hết tin tưởng em rồi, quá cẩu thả, chểnh mảng, thiếu tư duy...» (31/07 15:17 · RP-V10900:5) | 182/195 dòng có ghi agent đã làm gì | lọc theo từ khoá, chỉ để định hướng (RM-09) |
| Mười luận điểm anh lặp lại L1–L10 (§13.7) | 10 nhóm (đếm lời theo từ khoá, một câu có thể vào nhiều nhóm): L1 đo mãi 9 · L2 tốn kém 45 · L3 đúc kết 47 · L4 quên 43 · L5 cẩu thả 32 · L6 mất kiểm soát 16 · L7 làm ngay 97 · L8 kết quả tệ 41 · L9 ngữ cảnh 26 · L10 cắt model / TOTAL 21 | L4 → dựng §56, §60–§63, ba luật PRJ, cổng commit · L9 → lane A/B T-B (11/08) · L10 → TOTAL v2 FU-449 (01/09) | cổng soi tài liệu, không thi hành việc treo; T-B `CLOSED_FAIL` 26/11; FU-449 `BLOCKED`, league 0 lần chạy | L1, L8: dữ liệu đứng về phía anh; L9 làm dở 4 tháng; L10 không về đích |
| Yêu cầu phải nhắc nhiều lần (§13.8) | 16 | chống quên ≥ 12 · báo cáo / đừng im lặng ≥ 10 · prompt thuần ngữ cảnh ≥ 8 · đừng đo hoài 7 · mobile 7 · hạn MT/MB ≥ 6 · “chi phí là lãng phí” ≥ 5 — vd «giá Token ko quan trọng việc này đã nói nhiều lần rồi em. Anh chỉ quan trọng chất lượng…» (02/09 ~11:45 · STO:650) · xong sớm thì báo 4 | hạn MT/MB đã khoá (§55); “đừng đo hoài” đóng hẳn 29/11 (QD-085); 29/11 anh hỏi lúc 18:53, agent mất **14 phút** mới trả lời (19:07, kèm lời hứa 20–30 phút báo một lần), 3 phút sau (19:10) anh lại hỏi «ủa em đang làm gì ? …» | chống quên: “vẫn quên có hệ thống” (118 FU quá hạn); ngữ cảnh làm dở; vế “xong sớm thì báo” chưa từng có |
| Rút lại trong sổ (§13.3, §13.9) | 65: G1 cửa sổ chọn 8 · G2 sai nền / thước 8 · G3 nâng tầng, nói quá 13 · G4 không tái lập 9 · G5 đọc sai nguồn / cột / cơ chế 20 · G6 nêu trước khi kiểm 7 | RL-059 preset từng miền chọn theo số backtest trong cửa sổ chọn — vẫn là preset tới nay · RL-064 chọn M2s làm lane số chơi của anh · RL-057 / RL-065 bảng “số để chơi” dựng trên số trong mẫu khi anh còn đặt tiền thật tới 01/08 | 11 số tháng 6–8 chỉ được đọc đúng thước ở Đợt 2b (26–29/11): 10 phép đo ⇒ **0 đạt** | hậu quả: CÓ 19 · MỘT PHẦN 17 · SUÝT 4 · KHÔNG 25 |
| Đính chính ngoài sổ (§13.4 a–d) | ≥ 50 (GĐ08 31 · GĐ09 9 · GĐ10 4 · GĐ05 6) | câu “bạch thủ 10” bị rút 4 lượt (rút cả bản rút lại) · MT_HYBRID_V1: trong cửa sổ chọn 01/07 → 28/11 z +3,01, phần chưa ai nhìn 07/05 → 30/06 z +0,33, 7 tuần ngoài mẫu 11/05 → 30/06 z −0,01 ⇒ may rủi (V11214) | GĐ08 ~3 lần/ngày; không mục nào vào sổ rút lại | cộng sổ: ≥ 115 lần đính chính |
| Nợ rút lại (§13.4 e) | 8 dòng | z = 2,81 của V10947 dùng nền 16,49% — chỉ bằng nửa nền thật 35,12% — vẫn nguyên trong `CHANGELOG.md` · “90 ngày −133,3 tr (−23% vốn)” · “27 model AI, ~56 lượt gọi/ngày” · “+5pp → 115 ngày (3,8 tháng)” nằm ngay trong câu luật RM-21 · “spillover CONFIRMED +13,70pp” (V20.3.37.94) | câu V10947 theo thước chuẩn: +6,70 điểm, z +1,78 (158 ngày) — trong mức may; −133,3 tr đúng là −98,95 tr, là thước chứ không phải tiền đã mất; 115 ngày là sức mạnh 50%; sổ vẫn 65 mục, 0 mục khớp | `PRJ_RETRACTION_SILENT` còn mở; sửa câu RM-21 ở 6 tệp luật cần anh ký |
| Luật “sai lầm lặp” RM-01…21 (§13.5) | 21 | RM-11 số phải tái lập ≥ 8 lần · RM-12 ghi đúng tầng ≥ 7 · RM-15 cổng phải thử chặn ≥ 7 · RM-18 nền đúng ≥ 5 · RM-07 vá stdout bốn lượt | 17/21 tái phạm sau khi thành luật; 14 ≥ 2 lần; chưa thấy cổng: RM-04, 09, 10, 11, 12, 13, 16, 17 | luật viết ra không thay được việc thi hành |
| Lỗi cùng họ trong chính đợt tổng kết 29/11 (bổ sung) | 10 chỗ sai thật (trong 24 mâu thuẫn chính + 23 phụ) | lượt gọi AI ghi theo **dòng** (~56/ngày) — đúng là ≥ 60,4/ngày (cận dưới, 01/08–13/09) · FU-285 “nhỉnh hơn” thật ra là không phát hiện khác biệt (MN +2,8 điểm, z +0,52 — chưa được phép kết luận) | RM-04 → 4 lần · RM-18 → ≥ 6 · RM-21 → ≥ 2 | 15 RM ≥ 2 lần, 9 chưa thấy cổng (thêm RM-21) |
| Việc bỏ dở (§13.6) | 329 (sau soát 333, thêm 24 chưa kiểm được) | 113 mã FU đời đầu nằm thụt lề nên bộ đọc không thấy (76/113 vẫn mở) · QD-015 anh duyệt 02/08 nhưng chưa từng dựng | 235 chưa làm · 61 làm dở · 33 đã làm; sổ FU 167 treo, 118 quá hạn, 82 “đã đo ra gốc mà chưa sửa” | 296/329 (≈ 90%) chưa xong |
| Kế hoạch / lịch / checkpoint (§13.10) | 384 | “đo → dựng panel → hẹn ngày đọc” rồi không đọc (checkpoint gộp 14/07: 1/14 được đọc; D-30 đọc trễ 58 ngày) · duyệt gộp 22/08: 7 câu, 0 câu được trả lời · prompt đổi 6 lần trong 7 ngày đóng băng | X 82 (21%) · M 103 · B 132 (34%) · H 25 · S 42 | xong đúng hẹn dồn vào vận hành ngắn hạn; bỏ dồn vào đo / đánh giá dài hạn |
| Bài học quy trình (§13.11) | 14 | dựng thử nghiệm trước khi tính n cần · mỗi lần đọc ~24 phép ⇒ vài \|z\| ≈ 2 là nhiễu: MN lô 2 số z +2,01 (thước `_v11212`: +1,88) không lặp ở MT/MB — chưa được phép kết luận · ≥ 20 lần đổi official trên 1–2 ngày bằng chứng, phần lớn về sau ≤ nền | A/B prompt ba tầng z +0,48 ⇒ chưa kết luận, `CLOSED_FAIL` 26/11; cách lời nhất trong 180 cách chọn số chỉ là mức may thường gặp (xác suất “may nhất trong 180” ≈ 0,13–0,18) | cổng `_v11208` tự tính n cần chỉ có từ 27/11 |
| Lời anh trong bản gom Cursor V10986 (bổ sung) | 449 lời (281 của anh · 137 văn bản soạn sẵn · 30 lời agent lẫn vào · 1 báo cáo dán lại) · 79 chủ đề | R13 áp luật MB sang MN/MT — đo ra HẠI, dừng · K02 than “đo mãi, block mãi” 11 lời · hai lần anh bắt lỗi chưa ai ghi (trang người xem còn index · 3 card MB bị tắt) | 200 có bản làm / đo · 61 trả lời trong phiên · 11 lời “đo mãi” anh đúng (đóng bằng QD-084/085) · 4 làm dở / bỏ dở · 5 chưa kiểm được | yêu cầu phần lớn được làm thật; mọi giả thuyết luật anh nêu mà đã đo đều không hơn nền |

### Đánh giá

**Được:**
- Những lần anh ép đã lôi ra lỗi thật: học lại Chủ nhật hỏng 7/9 Chủ nhật liền 17/05→12/07 · 5 tệp chạy bản cũ, `strength_calibrator.py` lệch 76 ngày.
- Minh bạch tăng: sổ rút lại 65 mục đủ bốn phần; V11217a chèn 47 ghi chú tại chỗ gốc, đối chiếu máy 169/169 câu trích.
- Phần cuối đi đúng phương pháp: V11212 đăng ký 90 phép **trước** khi chạy; cổng thử nghiệm QD-084 có thử chặn 7 ca.

**Không được:**
- Thi hành: 82/384 kế hoạch đúng hẹn; 296/329 việc chưa xong; 118 FU quá hạn; QD-015…018 vẫn `ACTIVE` sau QD-085.
- Công bố trước khi kiểm: ≥ 115 lần đính chính; 19 số sai đã kịp làm căn cứ; còn nợ z = 2,81 (V10947), 15 số khác và 3 chỗ mới thấy tối 29/11.
- Luật thay cho thi hành: 17/21 RM tái phạm; 8 RM tái phạm ≥ 2 lần chưa thấy cổng máy.
- Chậm quyết: 292 ngày từ tín hiệu đầu tới QD-085; trong 120 ngày sau V10945 hệ vẫn mở thêm hàng chục thử nghiệm. Không có sổ chi phí API thật ⇒ câu «đầu tư quá lớn» (29/11 ~11:28) không đo được bằng tiền.

**Kết luận thẳng:** điểm hỏng nằm ở **quy trình của agent** — không tính n cần trước, công bố trước khi kiểm, không có người / máy giữ việc treo khi hết phiên — không nằm ở chỗ anh yêu cầu quá nhiều.

### Điều anh cần nhớ

- Anh đúng ở phần lớn tranh luận về cách làm việc (91/135; sau soát 97/146). Các “quy luật” của cả hai bên thì đều về nền — nguồn xổ không có quy luật khai thác được (V11212).
- “Đo mãi không ra” là do **đo không đủ sức**, không phải do đo ít hay nhiều: cửa sổ 14–60 ngày cho câu cần ~590–775 ngày mỗi miền. Từ 27/11 cổng máy tự chặn thử nghiệm có n cần > 120 ngày nếu anh không duyệt bằng mã QD.
- Số nằm trong cửa sổ chọn **không phải bằng chứng**, dù đẹp đến đâu: 65 số đã rút lại, 19 số kịp làm căn cứ; 10 phép đo tháng 6–7 chỉ được phán quyết 26–29/11 ⇒ 0/10 đạt.
- Việc treo chỉ sống khi có phiên: 71 ngày không phiên ⇒ 9/9 hạn trôi; thêm luật không thay được người / máy thi hành (17/21 RM tái phạm).
- Còn nợ rút lại: z = 2,81 của V10947 (thước chuẩn: +6,70 điểm, z +1,78 — vẫn trong mức may), 15 số khác và 3 chỗ mới; một chỗ là “3,8 tháng” nằm ngay trong câu luật RM-21 — sửa câu luật cần anh ký.
- Phương pháp gốc của anh (MB 107 vị trí, trước 18/01) chưa từng được kiểm đúng đặc tả — không thể nói nó sai.

*Chi tiết đầy đủ, không bỏ sót mục nào: Phụ lục m13 (tệp m13.md).*

## Phần II — Đánh giá tổng hợp

*Tầng: mọi số ở phần này dẫn lại từ 13 chương (không đo mới) và giữ tầng của chỗ gốc — phần lớn `REPORT_PROVEN`, chỗ trích tài liệu là `DOC_SAID`; G2a `DEPLOYED`. Nguồn ghi trong ngoặc vuông.*

### II.1 Vì sao không cách nào thắng

1. **Nguồn kết quả xổ không có quy luật khai thác được.** V11212 (29/11) kiểm 305.667 giải từ 01/01/2020 tới 28/11/2026 bằng **90 phép đăng ký trước**
   (đăng ký lúc 11:44:18, chạy số thật lúc 11:44:40 — đúng phương pháp). 48 phép kiểm độ lệch: không phép nào lệch; hai số cuối phân bố đều ở cả ba miền
   (χ² p 0,76 · 0,40 · 0,87). 42 phép kiểm độ nâng: **0 khai thác được** — 16 đã loại trừ tới mức hoà vốn (lô rơi · bạc nhớ · số hay về · gan 2–9 ngày ·
   miền trước ⇒ miền sau −0,28% · đài A ⇒ đài B — loại trừ khi **gộp 3 miền**; từng miền riêng nhiều phép vẫn "chưa loại trừ": lô rơi MB
   [−2,13; +3,15] · bạc nhớ MN, MT · đài A ⇒ đài B MN, MT · số hay về MN, MT · gan 5–9 cả ba miền), 26 chưa đủ mẫu để loại hẳn (đó **không** phải tín hiệu). [chương 2, 4, 10 · `docs/DUC_KET_HE_DU_DOAN_20261127.md` §6]
2. **Thiệt cài sẵn của lô: 2,00% mỗi đồng đặt, cả ba miền.** Lô trả theo nháy; 797 lượt-đài 01/08 → 29/11 ra đúng −2,00%. Muốn hoà vốn phải hơn ngẫu
   nhiên ≥ +2,04% số nháy. Muốn **chứng minh** một cách đánh chỉ vừa hoà vốn (thước nháy · α 0,05 hai phía · sức mạnh 80% · số đài thật · 1 số/ngày ở
   mọi đài): MN ≈ 90 năm · MT ≈ 117 năm · MB ≈ 189 năm — cỡ một đến hai thế kỷ. [chương 9 · `mau_thuan_so.md` A6 · RL-053]
3. **Mọi công thức chỉ sắp lại cùng một mớ phiếu.** Bốc ngẫu nhiên trong nhóm số ứng viên (34,55%) và lấy số hạng 1 (33,10%) không khác nhau đo được
   (−1,45 điểm, n 423, z ≈ −0,6) — bước xếp hạng không mang thông tin; trọng số cao nhất chỉ hơn chia đều 1,28× ⇒ số ra cuối ≈ trung bình các phiếu;
   ở MN, ~21 model/ngày chỉ cho 9,2 số khác nhau (bốc bừa cho 19,3) vì cùng đọc một prompt. [chương 2, 5]
4. **Thử nhiều cách thì cách tốt nhất kiểu gì cũng trông đẹp ("may nhất trong K").** 180 chuỗi ⇒ 5 chuỗi z > 1,96 (đoán bừa kỳ vọng ~4,5); 2.908 tổ
   hợp luật nếu đều là nhiễu thì con tốt nhất vẫn có z ≈ +3,58; 54 ô model × miền ⇒ ô đẹp nhất z +2,37 vẫn là may. Thứ hạng không bền: tương quan nửa
   đầu ↔ nửa sau −0,068 (chấm số sau BT SWAP; chấm số gốc −0,104); phong độ tháng trước → tháng sau r +0,044. [chương 2, 4, 5, 6]
5. **Câu đúng chữ:** hệ **không phát hiện** lợi thế nào; nói "đã chứng minh không có lợi thế nhỏ" là sai chữ (RL-043) — cỡ mẫu hiện có chỉ loại trừ được
   chênh lớn. Nhưng một lợi thế nhỏ hơn 2% thì về tiền vẫn là lỗ (ý 2).

### II.2 Các loại thước sai từng tạo "điểm sáng" giả — và 65 mục đã rút lại

**Sáu cơ chế sinh số đẹp giả** (chương 4 Đánh giá; chương 2 ý 4):

| # | cơ chế | ví dụ có số | đo đúng thì ra |
|---|---|---|---|
| ① | đo trong cửa sổ chọn | bộ luật tuần +15,0 / +19,3 / +24,1 điểm · `MT_HYBRID_V1` z +3,01 · bộ chọn tuần `/choi` +0,67…+0,81 tr/ngày | đo tiến +0,1 / +1,7 / −6,2 · 7 tuần chưa nhìn z −0,01 · đánh thật +0,013 tr/ngày |
| ② | nền sai (bỏ qua số đài, so bộ k số với nền 1 số, mẫu số sai) | 28 luật "BH-pass" +13,0 · "GĐB MB → MN/MT thứ Bảy" +12,1 · V10947 "z = 2,81" (nền 16,49% thay vì 35,1%) · "thiệt cài sẵn 10%/14%" | +4,0 rồi đo tiến −0,4 (z −0,22) · +2,7 (z +1,06) · +6,70 điểm, z +1,78 · 2,00% (RL-053) |
| ③ | so hàng nghìn ô rồi nhặt ô đẹp nhất | ô "đại số chữ số" tốt nhất +37,37 điểm · 153.228 luật đem so | ngẫu nhiên đã kỳ vọng ~1,7 ô như thế · 0/153.228 qua kiểm đa phép |
| ④ | dữ liệu ghi sau khi biết kết quả | V81 prompt chuyên miền MN +23,3 điểm · bảng `v10829` +11,5 (z +5,37) · "theo khuyến nghị +123,47 tr" | 219/219 dòng tạo sau giờ xổ · phần sạch −0,2 (z −0,16) · 465/465 dòng ghi sau giờ xổ ⇒ ảo |
| ⑤ | thước không có nền | "WR=76% (best)" · "WR=67% strict=53% (best!)" · cổng ≥ 55% để luật "đạt" | combo-super hơn trung bình pool +0,61 (z +0,39) · cổng nằm dưới mức ngẫu nhiên ở 71/105 luật nên 104/105 tự "đạt" |
| ⑥ | n nhỏ đọc thành "có thật" | "echo THẬT" n 33–50 · V20 "day-1 MN +22,6pp" (1 ngày) · doctrine A/B 13 ngày | phép rộng hơn đều không ủng hộ — chưa được phép kết luận |

Thêm bốn kiểu đếm sai đã gặp: **đếm sai đơn vị** (V10945 đếm "đài trúng" thay vì nháy ⇒ phóng to lỗ 34,3 tr; "10.565 lượt gọi" thật ra là dòng còn lưu,
lượt gọi ≥ 11.998) · **chấm số đã bị hệ đổi** (BT SWAP đổi số #1 của model 124 lần ⇒ người dẫn đầu sai: `gemini-2.5-pro` +1,74 thay vì `claude-opus-4-6`
+1,41) · **đọc nhầm múi giờ** (dòng 14–18/02 không ghi múi là giờ UTC ⇒ một dòng tạo sau giờ xổ 17/02 lọt vào ô `combo-no-token` MT) · **8 lần đổi thước
chấm** trong kỳ (WR tính cả trúng phụ → chỉ WIN → bạch thủ là thước số 1 → nền đúng từng ngày → đếm nháy → chỉ bản ≤ hạn §55 → tách trong/ngoài cửa sổ
chọn → "may nhất trong K"). [chương 2, 5, 9 · `mau_thuan_so.md` A1, A2, B2, B3 · `bu\bang_da_thu_bao_nhieu.md` dòng 7]

**65 mục đã rút lại** (`docs/SO_RUT_LAI.json`, RL-001 → RL-065), nhóm theo loại lỗi — đọc tay từng mục (Phụ lục m13 bảng 13.3). Chữ trong "…" là chữ
**của agent đã rút**, cấm trích như tín hiệu:

| nhóm | loại lỗi | số mục | ví dụ |
|---|---|---|---|
| G1 | số trong cửa sổ chọn / backtest / trong mẫu trình như lợi thế | 8 | RL-059 Output Lab MT "+109.8M, ROI +21.6%" → đo tiến −59,1 tr · RL-060 EV-gate "+30M … sạch" → đo tiến bản module −136,2 tr (ROI −11,5%, z −1,51 — số ghi ở RL-060); bản bỏ bundle dựng bù −146,9 tr (ROI −12,4%, z −1,65 — MTS A5) · RL-064 M2s "THẮNG BUNDLE +5.7→+11.6pp" → −0,26 điểm |
| G2 | sai nền · sai thước · sai mẫu số | 8 | RL-053 thiệt cài sẵn 10%/14% → 2,00% · RL-042 "69/69 tổ hợp đều âm" (nền phồng) · RL-039 so bộ ~43 đuôi với nền của 1 đài |
| G3 | nâng tầng · nói quá kết luận | 13 | RL-002 "0/105 luật qua cổng" → 8/105 đạt `READY_STRONG`, đúng là "0/105 kiểm ngoài mẫu" · RL-043 "bằng đúng nền ngẫu nhiên" → "không phát hiện lợi thế" · RL-044 "`MODEL_OUTSIDE_ROSTER_HTTP_CALLS` = ZERO" → combo-super vẫn tự gọi model ngoài roster |
| G4 | số không tái lập · chép sai · đọc khi dữ liệu chưa đủ | 9 | RL-014 "46/72" không tái lập · RL-024 "73/79" → 64/79 · RL-049 FU-284 MT n 175 → 191 |
| G5 | đọc sai nguồn · sai cột · sai cơ chế · quét thiếu | 20 | RL-010 "nhánh lỗi chưa từng chạy" → đã chạy 270 lần · RL-050 glm-5.1 "89,7%" là của MN · RL-054 "K10/K13 MB 31% vs 24%" lấy nhầm bảng |
| G6 | nêu trước khi kiểm · khai thiếu · làm nửa chừng | 7 | RL-001 "đã ghi đè MẤT số +0,34pp" → không mất gì · RL-005 "ba miền tụ với nhau" → không tụ · RL-029 vá nửa chừng |
| **tổng** | | **65** | hậu quả: **19** mục đã kịp làm căn cứ cho việc / quyết định · 17 một phần · 4 suýt · 25 không; 13 mục sống 97–164 ngày mới bị rút |

Ngoài sổ còn ≥ 50 lần đính chính không mã (GĐ08 31 · GĐ09 9 · GĐ10 4 · GĐ05 6) ⇒ **≥ 115 lần đính chính** cả kỳ. Nợ rút lại mới tìm thấy trong đợt
này: Phần IV (b) — **chưa vào sổ**. [chương 13 · Phụ lục m13 §13.3, §13.4]

### II.3 Bộ máy đo tốn gì

| hạng mục | số | nguồn |
|---|---|---|
| phép đo / thử nghiệm có tên | **135** — 0 đạt về trúng/tiền; bên trong còn hàng trăm phép thống kê (V11212 90 · V11214 180 chuỗi · V11206 24 ô · V11190 57 mục) | chương 10 |
| bảng đo / lane trong DB | 183 bảng · 1.808.160 dòng (109 bảng còn ghi); ~180–200 trên 260 bảng là đo lường tuỳ cách phân loại; DB 1.114,6 MB, tăng ~3,7 MB/ngày | chương 10, 12 · `mau_thuan_so.md` P9 |
| job trong dịch vụ | 42 job (21 lõi · 17 thử nghiệm · 4 canh), ~420–425 lượt/ngày + 20 khối đo nhúng (17 trong job cào kết quả + 3 ở cuối job chấm model) | chương 12 · `bu\bang_da_thu_bao_nhieu.md` dòng 3 |
| lịch cron | đỉnh 97 dòng (11/09) → 73 (ảnh 20:00 ngày 29/11; 56/73 là đo lường/thử nghiệm; ~237 lượt/ngày) → **52 sau G2a** (`DEPLOYED` 22:49) | chương 12 · `g2a_cai_20261129.json` |
| mã nguồn | 674 tệp `.py` trên máy chủ, **510 không ai nạp hay gọi**; 46% số dòng `web/backend` nằm ở tệp không ai gọi | chương 12 |
| giao diện | 14 trang (người chơi cần 2), 7 trang là trang đo; `/monitoring` 618 KB, 75 hàm nạp khi mở | chương 12 |
| token model | ≥ 364,8 triệu token có bản ghi 01/06 → 29/11; **58,9% (214,9 triệu) vào model chưa từng bỏ phiếu**; riêng `grok-4.20-multi-agent` 31,4% | chương 9, 10 |
| USD đo được | OpenRouter ≈ 503,71 USD; phần còn lại không có hoá đơn trong kho | chương 9 |
| công agent | riêng 4 workflow Đợt 2b tối 29/11: 10,67 triệu token (cận dưới — 81 agent G2 và 9 workflow tổng kết không ghi token) ≈ token mọi model tháng 11; 975 phiên bản · 1.191 commit dòng chính · 725 commit kho công khai | chương 9, 12 · `mau_thuan_so.md` F1, P4 |
| sổ sách và luật | 352 mã FU (167 treo · 118 quá hạn) · 87 quyết định · 65 rút lại · 12 tệp luật 422.552 ký tự · cổng commit 293 lượt, chặn 28 · cổng báo cáo toàn dải đỏ 68/68 | chương 7, 12 |

**Đánh giá:** bộ máy đo làm được đúng một việc có giá trị — cho thấy không có lợi thế nào đủ lớn để thắng phần thiệt 2% (0/42 khai thác được; 26 phép
chưa đủ mẫu để loại hẳn lợi thế nhỏ) — nhưng câu trả lời đó lẽ ra có từ **một buổi sáng kiểm nguồn xổ** (V11212), không cần 135 phép đo, 183 bảng và hàng trăm triệu token. Dọn bộ máy này không mất gì về khả năng dự đoán. [chương 10, 12]

### II.4 Lỗi quy trình

1. **Dựng thử nghiệm trước khi tính n cần:** cửa sổ 14–60 ngày cho câu hỏi cần ~590–775 ngày mỗi miền; luật cỡ mẫu đã ký chỉ N_min 12 (QD-028), n ≥ 40
   (QD-027); bảng n cần 10/08 thiếu vế sức mạnh (115 ngày = sức mạnh 50%). Cổng tự tính n cần (`_v11208`) chỉ có từ 27/11. [chương 10, 13]
2. **Đổi nhanh trên mẫu nhỏ:** ≥ 20 lần đổi official trên 1–2 ngày bằng chứng, phần lớn về sau ≤ nền; 4 lần đổi official trong 24 giờ (GĐ04); 10/10 lớp
   ghi đè âm hoặc về nền khi đo tiến; 5 lớp đè, đo tiến 60 ngày, mất 73,5 tr theo thước (p 0,0075) rồi phải tắt 01/08. [chương 1, 2]
3. **Kế hoạch đặt nhiều, giữ ít:** 384 kế hoạch → 82 đúng hẹn (21%), 132 bỏ (34%). Kiểu bỏ phổ biến nhất là "đo → dựng panel → hẹn ngày đọc" rồi
   không đọc: checkpoint 14/07 chỉ 1/14 được đọc; D-30 đọc trễ 58 ngày; duyệt gộp 22/08: 0/7 câu được trả lời. [chương 1, 13]
4. **Việc treo chỉ sống khi có phiên:** 329 việc → 296 chưa xong; 118 FU quá hạn; 71 ngày 15/09 → 24/11 không ai mở phiên ⇒ 9/9 hạn 16–20/09 trôi.
   [chương 1, 13]
5. **Lệnh "dừng" không có cơ chế giữ:** 7 lần chốt dừng không giữ (28/06 "DỪNG đào" → vẫn đào 17/07 → 10/08; 01/08 cho 6 lane nghỉ → `V10679`/`V10680`
   vẫn chạy 60/60 ngày trong tệp `.sh`); đóng băng ký rồi tự phá (prompt đổi 6 lần trong 7 ngày đóng băng; QD-041 mở khoá 3 lần ngay ngày ký). [chương 1, 3, 12]
6. **Công bố trước khi kiểm:** 65 mục rút lại + ≥ 50 đính chính ngoài sổ ⇒ ≥ 115; 19 số sai kịp làm căn cứ. [chương 13]
7. **Luật viết ra không thay được thi hành:** 17/21 luật "sai lầm lặp" (RM) tái phạm sau khi thành luật; 8 RM tái phạm ≥ 2 lần chưa có cổng máy riêng
   (9 nếu tính RM-21 tái phạm ngay trong đợt tổng kết). [chương 13]
8. **Cảnh báo không có người nhận:** 0 kênh đẩy cảnh báo tới anh; học lại hỏng 7/9 Chủ nhật (báo vàng 8 đợt, không ai xử lý tới 15/07), chuỗi V102–V105 chết
   22 ngày, model chính bị cách ly 13 ngày vì hết tiền (từ 11/11) — không ai biết kịp. Lời anh 31/05 13:38 (bản chép phiên Cursor `ebf14df3-…jsonl` dòng 14531 · `artifacts/v10986/owner_messages_all.json` mục 1522): «Agent IDE làm việc quá chán , làm hệ thống anh tê liệt 21-22 ngày sai cả về cả showdow, sai cả về retrain , không có một tác dụng cơ sở nào trong 21-22 ngày qua . Cần 1 cơ chế theo dõi cảnh báo ngay chứ để hệ thống chạy âm thầm , không một cảnh báo nào thì quá nguy hiểm …» — tới nay vẫn chưa có kênh đẩy. *(Câu "hệ thống tê liệt 21-22 ngày mà KHÔNG một cảnh báo nào — quá nguy hiểm. Cần cơ chế theo dõi cảnh báo NGAY." ở `CHANGELOG.md:23167@d87baf6` (= dòng 23304 ở HEAD `a385d79`), mục V10647 giờ 14:00, là **chữ agent chép lại**, không phải nguyên văn.)* [chương 1, 6, 7 · `bu\ban_chep_chat_21_05_den_03_06.md` mục 176 (tệp dòng 277) xếp câu CHANGELOG là "agent diễn giải"]
9. **Anh phải nhắc lại:** 16 yêu cầu phải nhắc nhiều lần (chống quên ≥ 12 · báo cáo / đừng im lặng ≥ 10 · prompt thuần ngữ cảnh ≥ 8 · "chi phí là lãng phí,
   không phải đơn giá" ≥ 5); 30/52 giả thuyết anh phải nêu lại ≥ 2 lần vì kết luận không được báo lại bằng lời của anh; anh bắt đúng lỗi đo 43/57 lần; trong
   các tranh luận có phán, anh đúng 91/135 (sau soát 97/146). [chương 4, 13]
10. **Chậm quyết:** tín hiệu "không hơn ngẫu nhiên" có từ 10/02, được nhắc lại ít nhất 5 lần (29/05 · 25/08 · 27/08 · 06/09 · 27/11) — **292 ngày** sau mới
    thành quyết định đóng mục tiêu (QD-085). [chương 1]

**Kết luận thẳng:** điểm hỏng nằm ở **quy trình của agent** — không tính n cần trước, công bố trước khi kiểm, không có người / máy giữ việc treo khi hết
phiên — **không** nằm ở chỗ anh yêu cầu quá nhiều. [chương 13]

### II.5 Điều đã học được THẬT (mỗi điều có số, dùng lại được)

| # | điều học được | số | nguồn |
|---|---|---|---|
| 1 | Kết quả xổ không có quy luật khai thác được — mọi cách chọn số cùng kỳ vọng −2% | V11212: 305.667 giải · 90 phép đăng ký trước · 0/42 | chương 2, 4, 10 |
| 2 | Lô thiệt cài sẵn đúng 2,00% mỗi đồng đặt; chỉ dừng đặt mới có kỳ vọng 0đ | 797 lượt-đài ra −2,00% cả 3 miền | chương 9 · RL-053 |
| 3 | Số trong cửa sổ chọn không phải bằng chứng — luôn đo trên ngày chưa nhìn | `MT_HYBRID_V1` z +3,01 → −0,01 · luật tuần +15/+19/+24 → +0,1/+1,7/−6,2 | chương 2, 4, 8 |
| 4 | Phải tính n cần **trước** khi dựng thử nghiệm | +5 điểm bạch thủ: ~590–775 ngày mỗi miền, ≈ 240 ngày gộp | chương 10 · `mau_thuan_so.md` E1 |
| 5 | Model miễn phí không phân biệt được với model trả tiền | +0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền | chương 5 |
| 6 | Học lại hằng tuần: chưa đo được nó làm trúng hơn; giữ để model không bị đứng | đóng băng vs học lại +2,8 điểm, z +0,52 (khoảng tin cậy 95% ≈ −7,8 … +13,4 — chưa được phép kết luận) · AUC 50,7% | chương 6 |
| 7 | Chồng thêm lớp cứu số chỉ làm hại; tắt đi thì về đúng nền | 5 lớp đè: McNemar 15/3, p 0,0075 | chương 2, 10 |
| 8 | Hàng rào giờ và đóng băng số chạy tốt — đáng giữ | official 372/372 đúng hạn · 0/14.591 dòng số thật ghi sau giờ xổ | chương 7 |
| 9 | Cơ chế có ích là cơ chế **tự hành động**; cảnh báo không người nhận là vô dụng | 19/97 cơ chế tự chặn/chữa lỗi thật · bộ tự chữa 4/4 · 0 kênh đẩy | chương 6, 7 |
| 10 | Prompt đổi được hành vi; chưa đo được nó đổi kết quả | độ phân tán 0,474 → 0,583; tỉ lệ trúng không phát hiện khác biệt (các phép thiếu sức) | chương 3 |
| 11 | Đo đúng phương pháp là làm được: đăng ký trước, rồi mới chạy | V11212 đăng ký 11:44:18 → chạy 11:44:40; Đợt 2b phán đủ 10/10 phép | chương 1, 10 |
| 12 | Tiền thật phải có sổ ghi **trước** giờ chốt — thước không thay được sổ | cùng 14 ngày: ví +14,9 tr, thước chỉ +3,3 tr | chương 9 |

## Phần III — Hệ thống final

> **Rút gọn từ `thiet_ke\THIET_KE_FINAL.md`** (khung "tối giản vận hành" thắng ở cả hai giám khảo, ghép phần trung thực về tiền và các vá an toàn của hai
> bản kia; 38/38 sự thật nền đã kiểm lại bằng `tkf_01_kiem_final.py`). Chi tiết đầy đủ — tên job, dòng mã, bước gỡ về, truy vết giám khảo: tệp đó.
> **Tầng:** G2a `DEPLOYED` (22:49 29/11); "đã dừng hẳn" chờ F01. **Mọi thứ khác trong phần này là ĐỀ XUẤT.** Số đếm bộ phận là `REPORT_PROVEN` trên
> ảnh chụp chỉ-đọc 23:57 ngày 29/11.
> **Tôn trọng quyết định đang hiệu lực:** QD-085 (G1–G6) · QD-084 · QD-080 · QD-013 · luật "luôn ra số" · giao diện chỉ đổi qua **ảnh** anh duyệt · khung
> cấm 05:00–06:30 và 15:00–18:45. Chỗ nào đổi quyết định ghi **ĐỔI QĐ** để anh ký. **Không** có đề xuất thử nghiệm / model / luật mới nhằm nâng tỉ lệ trúng.

### III.1 Hệ trông thế nào

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
đêm, một bản tin mỗi tháng, một lần kiểm nguồn mỗi năm — và trang chỉ nói điều đo được.

**Vì sao như vậy:** kiểm 7 năm kết quả xổ (V11212) cho thấy không cách chọn số nào đổi được kỳ vọng −2%. Thứ còn tối ưu được chỉ là **ít hỏng · ít việc ·
ít tiền · nói thật**.

**Hằng ngày** (áp sau G4; cột cuối: khác gì sau gói G3b nếu anh ký):

| giờ (VN) | việc | sau gói G3b |
|---|---|---|
| CN 02:00 | học lại 4 ML × 3 miền (chụp checkpoint trước khi học) | giữ |
| 05:00 | 4 ML + `smart-ml` + `smart-ensemble` ra số 3 miền | giữ |
| 05:15 | chuỗi AI MN (roster QD-080) → bundle MN ~05:16–05:31 | job còn nhưng 0 lượt gọi AI; bundle từ ML + `combo-super` chỉ-ML |
| 06:30 · 07:00 | lưới đỡ học lại (`_v10646`) · lưới đỡ job tuần (`_v10648`) | `_v10648` dừng khi cả tối ưu lẫn luật đã tắt |
| mỗi giờ :05 | sức khoẻ hệ `_v10647` (13 phép → 10 sau các gói) | giữ |
| T2 08:10 | tự kiểm 11 bất biến `_v10800` (kết quả vào điểm đọc đầu phiên — F08) | giữ |
| 14:45 | cổng "không nhìn trước" `_v10660` | giữ |
| 15:40 → 15:43 → **15:45** | chốt MN → khoá `/choi` MN → **FINAL MN** | giữ |
| ~16:15–16:59 | xổ MN, cào kết quả, chấm, ML MB chạy lại, chuỗi AI MT → bundle MT | AI MT 0 lượt |
| 16:55 → 16:56 → **16:58** | chốt MT → khoá `/choi` MT → **FINAL MT** | giữ |
| ~17:15–17:59 | xổ MT, cào, chấm, ML MB bản cuối, chuỗi AI MB → bundle MB | AI MB 0 lượt |
| 17:55 → 17:56 → **17:58** | chốt MB → khoá `/choi` MB → **FINAL MB** | giữ |
| 18:02 · 18:05 | chốt chặn hạn theo giây `_v10891` · tự kiểm nhất quán `_v10900` (26 phép) | giữ |
| ~18:15–18:45 | xổ MB, cào, chấm ngày, chấm model MB | giữ |
| 19:00 | cổng lợi thế QD-013 `_v10945` (nhãn theo câu 9) | giữ |
| 20:00 · 20:20 | chấm ngày dự phòng · chấm model đối soát | giữ |
| *(tới khi anh ký câu 14b)* | dây chuyền luật (đào luật T2 00:30 · xếp hạng MB · canh · chấm 20:15) | dừng |
| *(tới khi anh ký câu 6)* | tối ưu trọng số CN 03:00 | dừng |

**Hằng tuần** (anh hỏi 19:23 về «… học tập retrain …»):

| cơ chế | số đo | trong hệ final |
|---|---|---|
| học lại 4 ML mỗi CN 02:00 + lưới đỡ `_v10646` 06:30 | bản đóng băng vs bản học lại: không phát hiện khác biệt (MN +2,8 điểm, z +0,52 — chưa được phép kết luận); lưới đỡ đã cứu 4 lần | **GIỮ** — miễn phí, ổn định; dừng thì phải sửa 3 bộ canh mà không được gì đo được |
| tối ưu trọng số CN 03:00 | cổng QD-079 chặn ghi 33/33 lần; trọng số đứng yên từ 13/09; 16–20 phút CPU/tuần | **DỪNG** nếu câu 6 — không đổi số |
| dây chuyền luật + chế độ luật "soft" | ~75 họ luật, không họ nào giữ được lợi thế khi đo tiến | **DỪNG** nếu câu 14b — đổi số official ⇒ gom vào gói G3b |
| ghi đè MN V10640 | 175 ngày z +0,58 | **GIỮ tới 26/02/2027** (QD-081, FU-183) rồi tắt nếu vẫn ≈ 0 |
| tự kiểm T2 `_v10800` | từng đỏ 16 thứ Hai liền mà không ai thấy | giữ; kết quả đi vào điểm đọc (F08) |

**Hằng tháng:** 20:30 ngày 1 — G6 `_v11212_tong_ket.py` (chỉ đọc DB; **đã cài 22:49 29/11, lần đầu chạy 01/12**). Sau F08 in thêm "bản tin tháng" một trang
(9 dòng: máy có ra số đủ không · bạch thủ so ngẫu nhiên · tiền theo thước so kỳ vọng −2% ± dao động · tiền thật nếu anh ghi ví · chi phí tháng · việc đang
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

**Hằng năm:** 20:40 ngày 01/01 — kiểm nguồn xổ `_v11212_kiem_nguon_xo.py` (90 phép đăng ký trước; **đã cài 22:49 29/11**). Mong đợi
`KHONG_CO_QUY_LUAT_KHAI_THAC` ⇒ không làm gì. Chỉ khi in `CO_DAU_HIEU` mới gọi anh, và vẫn phải qua đủ 5 điều kiện ở III.8. 26/02/2027: mốc tắt lớp ghi đè MN.

**Anh thấy gì trên trang (sau G4, qua ảnh anh đã duyệt):**
- `/du-doan` (công khai): số 3 miền như nay + một câu không có số: "Chưa có lợi thế đo được so với chọn ngẫu nhiên." Khi đăng nhập admin **không còn** khung
  "NÊN CHƠI / NÊN BỎ HÔM NAY" (khung này hứa "+102M" từ một backtest đã rữa).
- `/choi` (admin): số official khoá trước giờ xổ (MN bạch thủ · MT/MB song thủ nếu câu 1 = A); nhãn CHƠI / CÂN NHẮC / NGHỈ kèm dòng "không phải tín hiệu lợi thế —
  chỉ là gợi ý mức vốn" (anh chọn 29/11 ~12:39); tiền tính **theo nháy** (câu 3) cạnh đường kỳ vọng −2%; ô cố định "Có cách nào lời hơn không? — Không, về lâu dài".
  **Không còn:** "P&L 60 ngày" · "Ổn định 2 nửa" · "Method khác" · dòng "Form realtime … ↗ đang lên".
- Mỗi tháng một bản tin. **Không cần** mở `/monitoring` hay trang đo nào.

**Phụ thuộc bên ngoài còn lại:** sau gói G3b chỉ còn nguồn cào kết quả xổ và nhà cung cấp máy chủ (+ dịch vụ tin nhắn nếu câu 11 = có). Không còn khoá API
model, không còn số dư phải nạp. Trước G3b còn 3 tài khoản trả tiền (Anthropic · Google · OpenRouter).

**Đếm bộ phận tự chạy** (chỉ số tóm tắt — cộng chung thứ khác đơn vị, không đọc là "giảm 70% khối việc"; khối việc thật xem cột lượt/ngày):

| mốc | dòng cron (lượt/ngày) | job trong dịch vụ (lượt/ngày) | khối đo nhúng | model AI trả tiền | **tổng** |
|---|---|---|---|---|---|
| hôm nay — sau G2a (`DEPLOYED`) | 52 (214,2) | 42 (419,6) | 23 | 5 | **126** |
| **sau G4** (07/12) | 19 (181,2) | 24 (116,3) | 2 | 5 | **51** (52–53 nếu giữ `_v10861` hoặc tối ưu) |
| **sau gói G3b** (14/12, nếu anh ký) | 18 (180,2) | 19 (112,1) | 2 | 0 | **39** (40) |
| nhánh câu 1 = B, sau G4 (cận trên) | 48 (210,2) | 30 (408,4) | 2 | 5 | 86 |

*(Cột "tổng" còn cộng hai cột lược bớt cho gọn: điểm tự gọi máy bóng — 3 hôm nay và sau F04, 0 từ G4 — và nhánh BT SWAP — 1 tới khi gỡ ở gói G3b, 0 sau
đó; `tkf_01_out.txt` [A]. Job trong dịch vụ giảm ~3,6 lần; lượt cron chỉ giảm ~16% vì `_v10979` chiếm 146 lượt/ngày và được giữ theo QD-020.)*

### III.2 Giữ · Dừng · Gỡ

| nhóm | GIỮ | DỪNG | GỠ BỎ (làm sau cùng — dừng trước, gỡ sau) |
|---|---|---|---|
| đường ra số | ra số 05:00 · 3 chuỗi AI · 3 lượt chốt 15:40/16:55/17:55 · cào + chấm 3 miền · học lại CN · 2 watchdog (19 job) | — | — |
| bộ canh (cron) | `_v10646` · `_v10647` · `_v10648` (tới khi tắt tối ưu + luật) · `_v10660` · `_v10800` · `_v10834` khoá `/choi` · `_v10891` · `_v10900` · `_v10945` · `_v10979 --no-lane` ×4 · `_v10861` 20:45 (chỉ khi chưa bỏ được) | — | — |
| thử nghiệm cron | — | **G2a (`DEPLOYED` 29/11 22:49):** 15 script / 23 dòng — ghi "đã dừng hẳn" sau F01 · **G4 (07/12, ĐỀ XUẤT, câu 1):** nhóm B 12 script / 33 dòng (kể cả `_v10679`, `_v10680` đang chạy trong tệp `.sh`) | — |
| thử nghiệm trong dịch vụ | — | **G4:** 17 job thử nghiệm + 17 khối đo nhúng + 3 lời gọi cuối chấm model + 3 điểm tự gọi máy bóng; **giữ** khối `MONEY-BOARD` và `DRAW-AVAIL` | đăng ký 2 job MB-manual (lật cờ là chạy lại) |
| `/choi` | bộ khoá số trước hạn | bộ chọn phương pháp theo tuần (câu 1) | chữ / khung nói sai trên trang (qua ảnh, câu 4) |
| nếu anh ký (14/12) | — | tối ưu trọng số (câu 6) · 5 model AI trả tiền ⇒ `RETIRED` (câu 14a) · 5 job luật + chế độ luật "off" (câu 14b) | khối BT SWAP trong `scheduler.py` (câu 14c) — từng `UPDATE` thẳng bảng dự đoán 124 lần, có thể tự sống lại nếu bật cửa khẩn cấp roster |
| cơ chế trong mã | đóng băng `_v10782` (0 dòng official ghi sau giờ xổ 23/07 → 29/11) · cách ly nhà cung cấp + roster + fail-closed (chặn Claude hết tiền trong 1,4 giây) · cảnh báo thiếu model · luật luôn ra số (nhãn DEGRADED) · cổng thử nghiệm `_v11208` · cổng commit | — | — |
| bảng | 4 bảng khoá (không cắt dòng nào) · bảng `/choi` · bảng đầu vào · bảng canh · ~200 bảng đo / lane: **ngừng ghi, giữ nguyên làm bằng chứng** | — | bảng chết (`gan_signal_shadow_v100` 67,3 MB · 9 bảng V101–V104 · 19 bảng replay) — **không gấp**, để sau ≥ 3 tháng |
| trang | `/du-doan` · `/choi` · `/login` · `/settings` · `/search` · `/monitoring` (khối đã dừng gắn nhãn, **không gỡ hàm** — phép C22) · 6 trang đo cũ (`/du-doan-test` `/nghiem-thu` `/pnl-tracker` `/v82-monitor` `/accuracy` `/filter`) để lưu trữ có nhãn · `/` `/app` `/user-view` để nguyên (chưa soát ai dùng) | — | — |
| tệp | tệp bị import hoặc bị sổ quyết định trỏ tới (27 tệp + `migration_*` + `scripts/`) | — | ~249 script chạy một lần → thư mục lưu trữ kèm INDEX · 89 tệp `.bak` · 6 tệp chết có lệnh xoá/sửa `predictions` · tệp DB rác + 3 bản DB cũ ~2,0 GB (chép về máy anh trước) — câu 15 |

### III.3 Hai mươi thay đổi F01–F20

*P0 = làm ngay / chặn rủi ro lớn · P1 = trong 2 tuần · P2 = sau, không gấp. "câu n" = câu hỏi ở Phần IV (a).*

| mã | việc | vì sao (một dòng) | anh phải quyết? | ưu tiên | khi nào |
|---|---|---|---|---|---|
| **F01** | kiểm sống G2a rồi mới ghi "đã dừng" | G2a `DEPLOYED` nhưng 12/15 script có lượt trong 19:05–22:45 ⇒ kiểm buổi sáng chưa đủ (RM-16) | không | **P0** | **sau 22:46 ngày 30/11** |
| **F02** | trang câu hỏi một trang + Câu 1 bằng ảnh | G4 chờ Câu 1; anh 13:46 không xem được trang mã; bảng nhiều câu từng 0/7 câu được trả lời | trả lời câu 1–13 | **P0** | sáng 30/11 |
| **F03** | một khung cấm deploy 05:00–06:30 + 15:00–18:45 | công cụ khung giờ đang cho deploy lúc 05:10 — đúng lúc chuỗi AI MN chạy | câu 7 (ĐỔI QĐ nhỏ, QD-036) | **P0** | 01/12 (trước mọi deploy) |
| **F05** | hướng dẫn vận hành một trang | hai "cửa" có thể hồi sinh thứ đã chết (cửa khẩn cấp roster gọi lại model trả tiền và mở lại BT SWAP · cửa bảo trì đi trước cách ly); khoá cài đặt có mặc định ẩn | không | **P0** | 30/11 |
| **F06** | **gói G4** — một cờ, một restart | 17 job thử nghiệm không có cờ riêng; 5 job + 7 script nuôi số `/choi` MT/MB nên dừng lẻ thì `/choi` trống; `/choi` hiện số trong cửa sổ chọn (+0,55 tr/miền-ngày, thật +0,07 tr) | câu 1 · 2 · 3 · 4 (+ 6, 9) — ĐỔI QĐ ("lane test 20/20" · OD-20260801-B · QD-027 — sổ ghi `SUPERSEDED_BY_QD066`, chỉ còn phép kiểm `kiem_code` của nó được bộ kiểm sổ chạy · điều anh nói 30/07 00:29 «… cái 1/1 ổn định lâu dài là cái đang quan tâm nhất» — chưa có mã QD/OD) | **P0** | chuẩn bị 02–06/12 · **T2 07/12 ~07:30** |
| F07 | hết báo động giả / xanh giả | băng-rôn đỏ giả 05:05 (121 lần trong log); `_v10834` luôn báo "ok" kể cả 7 ngày MB không có khoá; C25 đỏ 40 ngày không ai xử | không (lỗi rõ) | P1 | 04/12 cùng F04, không restart |
| F08 | một điểm đọc chạy thật (+ tin nhắn nếu anh chọn) | 0 kênh đẩy tin tới anh; 9 lỗi thật lọt mọi cổng; Claude Code không có hook đầu phiên; 71 ngày không ai mở phiên ⇒ 100% hạn trôi | câu 8 (hook) · câu 11 (tin nhắn) | P1 | 01/12 (đọc + hook) · sau G6 01/12 (bản tin) · 04/12 (tin nhắn) |
| F09 | gói công cụ agent (cổng commit + sổ) | hook commit thiếu cổng chống cắt cụt `_v11015`; còn chạy cổng hết hạn `_v11028`; sổ chạy cả mục đã bị thay; cổng báo cáo đỏ vĩnh viễn; FU-480 | câu 8 (một chữ ký cả gói) | P1 | 01/12 (phần sổ) · 05/12 (phần cổng) |
| F10 | dừng tối ưu trọng số đúng cách | chặn ghi 33/33 lần; lưới đỡ tự chạy lại nếu chỉ ngừng job; log 140,6 MB không xoay | câu 6 | P1 | cùng restart G4 07/12 |
| F11 | **gói đổi đường ra số một lần:** G3b + gỡ luật + gỡ BT SWAP | 5 model AI = 3 tài khoản, đã 2 lần hết tiền, prompt tự mâu thuẫn 9–10 cặp câu; AI và ML **không phân biệt được** (+0,86 ± 1,47, z +0,59); luật không họ nào giữ lợi thế; BT SWAP sửa thẳng bảng dự đoán — chọn vì **độ bền, không vì giá** (lời anh 02/09); làm ba phần trong một lượt khác QD-018 ("không chạy song song ba thay đổi") — bảng chạy khô tách a/b/c để anh ký riêng, và mục tiêu đo tác dụng lên tỉ lệ trúng đã đóng (QD-085 G1) | câu 14 (ký từng phần — ĐỔI QĐ, gồm cả QD-018) | P1 | chạy khô 09–10/12 · trình anh 11/12 · **T2 14/12 ~07:30** nếu ký |
| F12 | rút lại tại chỗ gốc — một lượt | "−133,3 tr (−23% vốn)" còn trong QD-013 · CHANGELOG §V11184 "ĐÃ NỐI cổng thăng hạng" ngược mã · docstring còn số RL-053 · CHANGELOG V10.4 "Does NOT swap numbers" ngược BT SWAP · FU-466 · FU-473 | không (phần kho công khai cần câu 8e) | P1 | 05/12 |
| F13 | đóng băng mã + một cửa sổ bảo trì mỗi tháng + tiêu chí dừng / mở lại thành văn | công agent là khoản tốn lớn nhất còn lại tính theo token (riêng 4 workflow Đợt 2b một tối đã 10,67 triệu token ≈ cả tháng 11 của mọi model — cận dưới); đóng băng từng ký rồi tự phá | câu 12 (+ câu 17) | P1 | sau G4 + G3b (từ 13–14/12) |
| F14 | giấy tờ một lượt sau G4 | 167 FU treo · 118 quá hạn · 113 mã FU thụt lề bộ đọc không thấy · QD-049 ACTIVE ngược mã · PLAYBOOK §1 còn "truth 15/07" | câu 10 | P1 | 12/12 |
| F15 | giữ riêng bản trace duy nhất 03/04 → 31/05 | bản duy nhất (11,7 MB, 2.880 lượt, 27 model) nằm đúng thư mục có tên trong danh sách dọn | không | P1 | 30/11 (15 phút) |
| F16 | cổng lợi thế QD-013: giữ + nhãn | cổng tự "mở" 7 ngày cho MB (22/10 → 23/11) vì đọc lại mỗi ngày mà không hiệu chỉnh việc nhìn nhiều lần | câu 9 (ĐỔI QĐ một phần QD-013) | P2 | cùng G4 (qua ảnh) |
| F17 | xoay vòng log | `web/backend/logs` 163 MB không xoay; log tối ưu +~10 MB/tuần | câu 15 | P2 | sau F04 |
| F20 | hai sửa nhỏ về đọc dữ liệu | `training_history.created_at` có hai quy ước giờ (FU-479); `final_bundles.created_at` là giờ tạo lần đầu (FU-478) | không | P2 | cửa sổ bảo trì tháng 12 |

**Bốn thay đổi lớn, nói gọn:**
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **F06 gói G4:** một cờ `EXPERIMENT_JOBS_ENABLED = False` bọc 17 job + 17 khối đo nhúng + 3 lời gọi + 3 điểm gọi máy bóng · crontab qua công cụ dừng nhóm B ·
  `/choi` theo câu 1 + 3 + ảnh câu 4 · `/du-doan` thêm câu "chưa có lợi thế đo được", ẩn khung NÊN CHƠI/NÊN BỎ · `/monitoring` gắn nhãn "đã dừng", sửa chữ
  RL-053 · sửa người canh cùng lượt (tách "thiếu model đã biết — đang cách ly" khỏi "thiếu bất ngờ") · sổ quyết định sửa bằng một script · chạy khô trên bản sao
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  **một** restart → so PID → journal đủ số "Added job" → `/api/health` 200 → băm 4 bảng khoá chỉ tăng tự nhiên. Nếu anh trả lời Câu 1 sau 06/12 ⇒ dời sang 14/12.
- **F08 điểm đọc:** script chỉ đọc sức khoẻ production in ≤ 7 dòng ở đầu mỗi phiên (FINAL đúng hạn 3 miền × 7 ngày · CRITICAL/WARN thật · lệch `_v10900` ·
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  mỗi lỗi mỗi ngày.
- **F11 gói G3b:** vá trước 1 lỗi CHẶN + 8 NẶNG của bản thiết kế V11215 · chạy khô trên bản sao (tính cả cờ doctrine MB đang bật, gộp vá FU-217 và FU-474) ·
  bảng số khác theo miền-ngày tách 3 phần để anh ký riêng: (a) 5 model AI `RETIRED` · (b) dừng dây chuyền luật · (c) gỡ khối BT SWAP. Nếu anh không ký (a):
  hệ vẫn tự về chỉ-ML khi từng hãng cạn tiền (G3a), nhưng lộn xộn; OpenRouter còn 6,29 USD (24/11), tiêu 0,05–0,14 USD/ngày ⇒ cạn khoảng 07/01 → 29/03/2027
  (suy ra, giả định mức tiêu tháng 11).

### III.4 Lịch 2 tuần (30/11 → 13/12/2026)

*Mỗi ngày có thay đổi = một bản đóng (số hiệu qua `_v11044` · bốn mặt §63 · commit · báo cáo công khai).*

| ngày | việc | xong khi |
|---|---|---|
| **T2 30/11** | sáng: F02 gửi anh trang câu hỏi + ảnh Câu 1 · đọc log lượt `_v10800` 08:10 · F05 · F15 · đổi tên `data/stat_weights_config.json` ở máy local · chép 13 phụ lục `muc2\` + `bu\` + `thiet_ke\` từ vùng tạm sang kho riêng; đẩy bản đã lọc (không đường dẫn máy, không điểm yếu bảo mật) lên kho công khai cùng bài (lời anh 29/11 ~13:26) · **sau 22:46: F01** | 15 log không có dòng mới sau 22:49 29/11 · `_v10647` 13/13 · `_v10900` không lệch mới · sổ 0 TRÔI ⇒ FU-469 `CLOSED_PASS` |
| T3 01/12 | F03 nếu đã có câu 7 · F08 (a)(b) · F09 phần sổ nếu đã có câu 8 · **20:30 G6 chạy lần đầu** | thử chặn RM-15 hai chiều từng phần |
| T4 02/12 | đọc log G6 → gửi anh bản tin tháng 11 · soạn gói G4 (chạy khô trên bản sao, thử chặn từng guard) · chụp 4 ảnh demo (câu 4) | danh sách thử chặn toàn đạt |
| **≤ T5 03/12** | **anh trả lời nhóm A (câu 1–13)** | — |
| CN 06/12 | rà lần cuối gói G4; 02:00 học lại | `training_history` 12/12 OK |
| **T2 07/12 ~07:30** | **G4** (F06 + F10 nếu câu 6) — một restart · 15:43 khoá ngày theo cách mới · 18:02/18:05 đọc `_v10891`/`_v10900` | journal 24–25 "Added job" · crontab 19–20 dòng · PID đổi đúng một lần · `/api/health` 200 |
| T3 08/12 | kiểm RM-16 ngày đầu sau G4 · bản đóng G4 · bắt đầu vá G3b | log job đã dừng không có dòng mới · sổ 0 TRÔI |
| T4–T5 09–10/12 | chạy khô gói F11 trên bản sao | bảng đủ 3 miền × 30 ngày |
| T6 11/12 | trình anh **câu 14** (ảnh + 8 dòng lời thường) | — |
| T7 12/12 | F14 giấy tờ một lượt | — |
| CN 13/12 | nếu anh ký: chuẩn bị restart F11 thứ Hai 14/12 ~07:30; nếu không: bắt đầu đóng băng mã (F13) · một trang tổng kết 2 tuần | — |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
01/03/2027 bản tin tháng thứ ba — xem lại câu 17.*

### III.5 Chi phí sau cùng — ghi đúng tầng

| khoản | hiện tại (sau G2a) | sau G4 | sau gói G3b (nếu anh ký) | tầng · nguồn |
|---|---|---|---|---|
| lượt gọi model AI / tháng | ~454 (tháng 10) · ~362 (tháng 11) — cận dưới | như nay | **0** | REPORT_PROVEN cận dưới; "0" là thiết kế, **chưa chạy khô** |
| token model AI / tháng | 14,1 triệu (tháng 10) · 10,8 triệu (tháng 11) | như nay | 0 | `tien.md` E5 |
| USD model | chỉ đo được OpenRouter ≈ 503,7 USD luỹ kế tới 24/11 (tháng 11 tiêu 0,05–0,14 USD/ngày) · DeepSeek 19,94 USD nằm yên · Anthropic, Google: không có số | như nay (không nạp — G3a) | 0 | `tien.md` E12–E16 |
| tài khoản trả tiền phải giữ | 3 | 3 | **0** | `tktg_03_out.txt` [8] |
| công máy — cron | 52 dòng · 214,2 lượt/ngày | 19 · 181,2 | 18 · 180,2 | REPORT_PROVEN trên ảnh chụp |
| công máy — job trong dịch vụ | 42 · 419,6 lượt/ngày | 24 · 116,3 | 19 · 112,1 | như trên |
| máy chủ | 2 vCPU · RAM 3,9 GB không swap · giá thuê chỉ anh có | không đổi | không đổi | `tien.md` E23 |
| công agent | 4 workflow Đợt 2b tối 29/11 = 10,67 triệu token (cận dưới); 81 agent G2 và **chính đợt tổng kết này** (9 workflow · 92 lượt agent) **chưa đếm token** — journal workflow không ghi token | mục tiêu: 1 phiên/tháng đọc G6 + cửa sổ bảo trì + phiên sự cố; mỗi workflow ghi tổng token | như cột trước | `tien.md` E25 — **mức giảm chưa đo** |
| tiền cược (G5 — anh quyết) | không có sổ sau 20/05 | nếu đặt: kỳ vọng −2% vòng quay | như cột trước | `tien.md` F1 |

**Đọc bảng:** sau hai gói, tiền chạy hằng tháng chỉ còn **máy chủ** (anh biết số) và **tiền cược nếu anh đặt**. Phần "đầu tư quá lớn" trong quá khứ **không đo
được đủ**: kho chỉ có OpenRouter ≈ 503,7 USD và DeepSeek ~20 USD; Anthropic / Google / máy chủ / công cụ lập trình chỉ anh có số (câu 18).

**Tiền cược — để anh tự quyết** (toán thuần dưới giả định ngẫu nhiên đã kiểm ở V11212; `tkf_01_out.txt` [C]):

| cách đánh | vốn | kỳ vọng | dao động (±1 độ lệch chuẩn) | xác suất còn lời |
|---|---|---|---|---|
| không đặt | 0 | **0đ** | 0 | — |
| một ngày MN bạch thủ 3 đài × 50 điểm | 2,70 tr | −54 nghìn | ±3,58 tr | — |
| một tháng như trên | 81,0 tr | −1,62 tr | ±19,6 tr | 47% |
| 12 tháng như trên | 972 tr | −19,4 tr | ±68,0 tr | 39% |
| 36 tháng như trên | 2.916 tr | −58,3 tr | ±117,7 tr | 31% |
| đánh đủ `/choi` như 5 tháng qua (~245 tr/tháng) | ~245 tr/tháng | ≈ −4,8…−4,9 tr/tháng (khác cách làm tròn vòng quay) | — | 1 tháng 44% · 12 tháng 31% · 36 tháng ~19–20% |

*Thước "1/1" (chỉ đếm có về hay không) cho kỳ vọng −9,90% (MN/MT) và −13,74% (MB); nhà cái trả **theo từng nháy** ⇒ tiền thật −2,00% cả ba miền. Đó là lý do câu 3.*

### III.6 Cách biết hệ đang chạy đúng (ít phép, có ngưỡng số)

| # | phép (mỗi ngày) | xanh khi | đỏ khi | đọc ở |
|---|---|---|---|---|
| 1 | FINAL đúng hạn | 3/3 miền `DUNG_HAN` (124 ngày qua: official 372/372 đúng hạn) | một miền `CHUA_CO` / `TRE_HAN` | `v10891_deadline_guard` 18:02 |
| 2 | khoá `/choi` trước giờ xổ | 3/3 dòng khoá trước 15:43 / 16:56 / 17:56 | thiếu một miền (`_v10834` thoát 1 sau F07) | bảng khoá ngày |
| 3 | cào kết quả | 3/3 miền có kết quả ≤ 1 giờ sau giờ xổ | thiếu sau +1 giờ | `system_health` |
| 4 | sức khoẻ hệ | 0 CRITICAL thật trong ngày | ≥ 1 CRITICAL | `system_health` |
| 5 | tự kiểm nhất quán | 0 LỆCH (C25 đã xử hoặc hạ INFO) | ≥ 1 LỆCH mới | `_v10900` 18:05 |
| 6 | không nhìn trước | `SO_THAT_HINDSIGHT=0 SO_BI_SUA=0` (116/116 lượt sạch) | > 0 | log `_v10660` 14:45 |
| 8 | đủ model | trước G3b: 11/11 model có dòng trong `predictions` (đếm `predictions`, không đếm `model_count`) hoặc thiếu đã biết đang cách ly; sau G3b: 7/7 phiếu | thiếu bất ngờ 2 ngày liền | `system_alerts` |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
**Mỗi năm:** 01/01 kiểm nguồn in `KHONG_CO_QUY_LUAT_KHAI_THAC`. **Sau mỗi gói:** crontab đọc lại đúng số dòng · journal đúng số "Added job" · PID đổi đúng một
lần · `/api/health` 200 · băm 4 bảng khoá chỉ tăng tự nhiên · hôm sau log mọi job đã dừng không có dòng mới · sổ quyết định 0 TRÔI.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
"model thiếu bất ngờ" 2 ngày liền · kiểm nguồn năm in `CO_DAU_HIEU`.

### III.7 Điều KHÔNG làm (và vì sao)

1. **Không thêm model / lane / luật / thử nghiệm nhằm nâng tỉ lệ trúng** — QD-085 G1, cổng K4. Kể cả kiểm phương pháp gốc 107 vị trí: đó là thử nghiệm mới, cần
   mã QD của anh; em không khuyến nghị vì kỳ vọng vẫn −2%.
2. **Không chọn / đổi / cắt model theo thành tích** (QD-084 khoản 6: "không thêm model, không cắt model theo chất lượng"); **không hiện bảng "model chuẩn nhất" trên trang** — vế này là đề xuất của bài, không phải chữ của QD-084 — vì không model nào phân biệt được với ngẫu nhiên (bảng 5 model đầu ở Phần 0 câu 1 chỉ để anh biết, không dùng để chọn).
3. **Không nạp thêm tiền API (G3a); không bật cửa khẩn cấp roster, cửa bảo trì hay cờ MB-manual để "cứu" khi model rơi** — cả ba hồi sinh thứ đã chết (F05).
4. **Không vá "mẫu số cứng 15" của `_v10861`** — mã đã theo roster từ V11210; "vá" lại là đụng mã đang đúng.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
   03/04 → 31/05 đã chép riêng.
6. **Không sửa dòng lịch sử của 4 bảng khoá** (kể cả 124 dòng BT SWAP — số gốc còn đủ); không bù báo cáo cũ hay dòng HISTORY cũ (chế dữ liệu — RM-17);
   sổ tương tác, sổ rút lại chỉ thêm.
7. **Không gỡ hàm của panel (C22); không thêm trang mới, máy tính ngân sách, đèn trên trang** — giữ gọn.
8. **Không deploy / sửa crontab / restart trong 05:00–06:30 và 15:00–18:45**; tránh CN 02:00–03:30 và phút :04–:06; chạy khô nặng tránh 20:15–21:35.
9. **Không xoá khoá cài đặt** (mặc định ẩn: tối ưu coi là bật, MN chạy 04:15) — tắt bằng đặt giá trị.
10. **Không đổi lịch `_v10979`** (QD-083 soi đúng 5 trường lịch; QD-020 là lời anh) — chỉ thêm `--no-lane`.
11. **Không "dừng" chỉ bằng chú thích crontab khi còn người gọi ẩn** (tệp `.sh` gọi script con; lưới đỡ trong dịch vụ).
12. **Không dựng công cụ deploy chung mới hay luật mới** ngoài đúng các câu chữ hai gói bắt buộc phải sửa.
13. **Không chạy kiểm chéo nhiều lượt agent cho một việc** — một phản biện là đủ; mỗi workflow ghi tổng token.
14. **Không dùng cổng lợi thế, "đang lên", "edge bền", "điểm sáng" để quyết đặt tiền**; một "điểm sáng" chỉ được nêu khi lặp lại ở nơi chưa nhìn.
15. **Không ghi Notion** (§57.1); **không đưa điểm yếu bảo mật, địa chỉ máy chủ, khoá lên kho công khai**.
16. **Không hỏi anh đơn giá API** (lời anh 02/09 ~11:45: «giá Token ko quan trọng việc này đã nói nhiều lần rồi em. Anh chỉ quan trọng chất lượng, API đắt mà chất lượng, ít nhưng mà chất lượng là được, đơn giá em nghỉ là em rõ đi hỏi câu hỏi dư thừa quá» — `SO_TUONG_TAC_OWNER.md:650`).

### III.8 Khi nào mở lại nghiên cứu "nâng tỉ lệ trúng"

Chỉ khi **đủ cả năm điều kiện**, đúng thứ tự:

1. **Kiểm nguồn hằng năm in `CO_DAU_HIEU`** (90 phép đăng ký trước, α họ 0,01). Mỗi năm có ≤ 1% khả năng báo nhầm; chạy 10 năm thì khả năng có ít nhất một lần
   báo nhầm ~9,6% — vì thế các bước sau là bắt buộc.
2. **Dữ liệu được kiểm sạch** (RM-13): lỗi nhãn đài kiểu 2020–2021 là lỗi nguồn, không phải "quy luật".
3. **Dấu hiệu lặp lại trên dữ liệu SAU ngày báo**, ở chỗ chưa nhìn (PRJ-EXPERIMENT-GATE-001 khoản 4).
4. **Dấu hiệu đủ lớn để thắng phần thiệt cài sẵn:** hơn ngẫu nhiên ≥ +2,04% số nháy chỉ để hoà vốn; muốn chứng minh một cách đánh chỉ vừa hoà vốn cần
   MN ≈ 90 · MT ≈ 117 · MB ≈ 189 năm (thước nháy, α 0,05 hai phía, sức mạnh 80% — chuẩn ở `mau_thuan_so.md` A6; bản thiết kế ghi "~81.645 lượt số-đài,
   ~75 năm" theo cách tính một phía, 3 đài/ngày — đã thay bằng chuẩn chung).
5. **Anh cấp mã QD + đăng ký trước** trong `docs/DANG_KY_THU_NGHIEM.json` (giả thuyết · sản phẩm · nền · mức chênh nhỏ nhất cần thấy (MDE) · n cần · ngưỡng · ngày bắt đầu · ngày đọc); cổng
   `_v11208` tự tính n cần, > 120 ngày phải có anh duyệt.

**Không** có điều kiện nào là "một tháng lời", "cổng lợi thế mở", "model X đang lên" hay "một phương pháp mới nghe hợp lý". Thiếu một điều kiện ⇒ hệ giữ nguyên.

## Phần IV — Việc còn treo, chỗ chưa kiểm được, đề xuất rút lại mới

### IV.a Những câu anh phải quyết

> ⭐ = em khuyến nghị. **Không trả lời = giữ nguyên như hôm nay** — không có gì tự đổi. Anh nhắn một câu "đồng ý nhóm A theo khuyến nghị" cũng được; câu nào
> là ĐỔI QĐ thì em ghi `thay_the` / `thay_boi` vào sổ quyết định khi anh đồng ý (RM-19). Nguồn: `thiet_ke\THIET_KE_FINAL.md` §8.
> **Bộ câu này đánh số lại so với bộ câu trước:** "Câu 2, Câu 3" anh trả lời 29/11 ~12:39 («Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết») là của
> bộ trước — Câu 2 cũ = thêm dòng "không phải tín hiệu lợi thế" dưới nhãn CHƠI / CÂN NHẮC / NGHỈ · Câu 3 cũ = bảng mức đánh trong demo. Hai ý đó **đã đưa
> vào thiết kế** (III.1 — trang `/choi` sau G4), **không phải** Câu 2, Câu 3 dưới đây. Mã câu cũ của từng câu: cột "mã cũ" ở `thiet_ke\THIET_KE_FINAL.md` §8.1.

**Nhóm A — trước thứ Năm 03/12:**

| # | câu hỏi (lời thường) | ⭐ khuyến nghị | vì sao (một dòng) | không trả lời thì | chặn gì · mã cũ |
|---|---|---|---|---|---|
| **1** | `/choi` dùng một cách **cố định** nào? A = số chính thức `/du-doan` (MN bạch thủ · MT/MB song thủ) · B = giữ phương pháp đang khoá, thôi đổi theo tuần | ⭐ **A** — ĐỔI QĐ (kéo theo gói G4/F06: luật «lane test 20/20» anh chốt 10/05 · OD-20260801-B) | A và B cùng kỳ vọng −2%; A dừng được 12 script cron + 17 job lane và gỡ được số "lời" ảo; B phải giữ tới 7 script + 5 job và không đi cùng G3b được | G4 dời sang 14/12; hệ giữ nguyên | F06 · FU-468 |
| 2 | Theo dõi "trên giấy" lane `MT_HYBRID_V1` thêm 143 ngày? *(nghĩa là: không chơi, không đổi số nào — chỉ để máy tính tiếp xem lane này còn "lời" không; anh không được / mất gì về tiền)* | ⭐ **không** | lane cần ≥ 3 phiếu AI — G3a/G3b đưa về 0, nên thứ được theo dõi không còn là cách đã "lời"; kiểm độc lập xếp `MAY_RUI` | không theo dõi | F06 · FU-471 |
| 3 | Tiền trên `/choi` tính **theo nháy** (đúng cách nhà cái trả), còn "1/1" chỉ giữ làm **số ngày trúng**? | ⭐ **có** — ĐỔI điều anh nói 30/07 00:29 «… cái 1/1 ổn định lâu dài là cái đang quan tâm nhất» (chưa có mã QD/OD) | thước 1/1 cho kỳ vọng −9,9% (MN/MT) và −13,7% (MB), tiền thật chỉ −2,0% — đúng con số 10%/14% đã rút ở RL-053 | bảng lịch sử giữ "Lãi 1/1" như nay | F06 |
| 4 | Duyệt 4 **ảnh** demo: `/choi` trung thực · `/du-doan` thêm câu "chưa có lợi thế đo được" + ẩn khung NÊN CHƠI/NÊN BỎ · nhãn "đã dừng" cho khối đo · chữ cổng lợi thế đã sửa | ⭐ **duyệt** | giao diện chỉ đổi khi anh duyệt ảnh; anh 13:46 không xem được trang mã | giao diện giữ nguyên | F06 (trước G4) |
| 6 | Dừng job tối ưu trọng số Chủ nhật 03:00? | ⭐ **dừng** | cổng QD-079 chặn ghi 33/33 lần; trọng số đứng yên từ 13/09; dừng không đổi số nào | job chạy tiếp | F10 |
| 7 | Chốt khung cấm deploy **05:00–06:30 + 15:00–18:45**, ghi việc dời MN sang 15:00 (QD-036) là không thi hành? *(nghĩa là: em không cài mã mới lên máy chủ trong hai khung giờ đang ra số; giờ ra số MN giữ như nay, không dời sang 15:00 như QD-036 từng ghi — số dự đoán không đổi, không tốn tiền)* | ⭐ **đồng ý** — ĐỔI QĐ nhỏ | công cụ "nguồn duy nhất" đang cho deploy lúc 05:10, đúng lúc chuỗi AI MN chạy; MN chưa bao giờ dời | agent vẫn tự giữ khung này, chỉ chưa sửa công cụ | F03 |
| **8** | *(nghĩa là: em xin sửa công cụ tự kiểm của chính em để hết đèn đỏ / xanh giả — số dự đoán không đổi, không tốn tiền, anh không phải làm gì)* Gói công cụ của agent — **một chữ ký**: hook đầu phiên cho Claude Code · thêm cổng chống cắt cụt `_v11015` · bỏ cổng hết hạn `_v11028` (QD-041) · sổ quyết định bỏ qua mục đã bị thay · miễn trừ 39 báo cáo nợ di sản (QD-075 khoản 7) · **FU-480 (a)** miễn trừ hẹp cho ghi chú rút lại | ⭐ **đồng ý cả gói** | bảo vệ giữ nguyên hoặc tăng, hết đèn đỏ / xanh vĩnh viễn; mỗi cổng thử chặn hai chiều trên git thật | giữ nguyên; G4 tự sửa riêng phép QD-027 | F08 · F09 · FU-480 (hạn 06/12) |
| 9 | Cổng lợi thế QD-013: giữ chạy + nhãn "mở do may là bình thường — không dùng để đặt tiền" · hoặc tắt | ⭐ **giữ + nhãn** — ĐỔI QĐ một phần QD-013 | cổng đã "mở" 7 ngày cho MB (22/10 → 23/11) chỉ vì đọc lại mỗi ngày không hiệu chỉnh việc nhìn nhiều lần | giữ chạy, chỉ sửa chữ đã rút | F16 |
| 10 | *(nghĩa là: sửa sổ sách cho khớp với máy đang chạy — số dự đoán không đổi)* Ghi sổ theo khuyến nghị: QD-049 ⇐ "luôn ra số, thiếu model thì nhãn DEGRADED" · FU-444 ký "không bù" 22 báo cáo cũ · FU-453 để nguyên rồi đóng · FU-270 đóng khi lane dừng | ⭐ **đồng ý cả gói** — **ĐỔI QĐ**: QD-049 (đang `ACTIVE`, nguyên văn "B1 - phe chuan hanh vi hien tai cua /du-doan (bundle=None, empty=True o main.py:10704 la DUNG THIET KE)" — tức chưa đủ model thì không trả số) được thay bằng QD mới "luôn ra số, thiếu model thì nhãn DEGRADED" (khớp mã V11136 và D-14 trên Notion); ghi `thay_the` / `thay_boi` theo RM-19 | mã đã ra số nhãn DEGRADED từ 29/08 (V11136); bù báo cáo hồi cứu là chế dữ liệu (RM-17) | sổ giữ hai điều ngược nhau | F14 |
| 12 | Sau hai gói: **đóng băng mã**, chỉ sửa khi sự cố hoặc trong một cửa sổ bảo trì mỗi tháng, mỗi việc một lượt kiểm? | ⭐ **đồng ý** | công agent là khoản tốn lớn nhất còn lại tính theo token (riêng 4 workflow Đợt 2b một tối đã 10,67 triệu token — cận dưới) | sửa theo yêu cầu như nay | F13 |

**Nhóm B — sau chạy khô (~11/12):**

| # | câu hỏi | ⭐ khuyến nghị | vì sao | không trả lời thì | chặn gì |
|---|---|---|---|---|---|
| **14** | Gói đổi đường ra số một lần — ký từng phần: **a** chỉ model miễn phí (G3b) · **b** gỡ dây chuyền luật khỏi đường ra số · **c** gỡ khối BT SWAP | ⭐ **đồng ý cả ba** — ĐỔI QĐ: §59 sàn "pool AI ≥ 3" · câu "an toàn cứng 11/11" của `CLAUDE.md` · QD-084 khoản 6 ("không thêm model, không cắt model theo chất lượng") · QD-013 ("dừng thêm/cắt model vặt") · QD-018 ("không chạy song song ba thay đổi" — bảng chạy khô tách a/b/c để anh ký riêng) · một phần QD-025/048/080/081/085 | AI và ML không phân biệt được (+0,86 ± 1,47 điểm, z +0,59, 817 ngày-miền); ~75 họ luật không họ nào giữ được lợi thế khi đo tiến; BT SWAP sửa thẳng bảng dự đoán 124 lần. Chọn vì **độ bền** (3 tài khoản, 2 lần hết tiền, prompt tự mâu thuẫn), **không vì giá** | giữ nguyên đội 5 AI, luật, BT SWAP | F11 · sau G4 |

**Nhóm C — lúc nào cũng được:**

| # | câu hỏi | ⭐ khuyến nghị | vì sao |
|---|---|---|---|
| 16 | Tiền cược (G5 — việc của anh): anh còn đặt không? Nếu có: ngân sách tháng ___ và có ghi ví **trước** giờ chốt? | ⭐ nếu đặt: ngân sách cố định, ghi ví trước giờ chốt | dừng đặt là cách duy nhất kỳ vọng 0đ; một tháng MN 3 đài × 50 điểm: −1,6 tr ± 19,6 tr |
| 17 | Khi nào **tắt hẳn** cả hệ (thôi ra số)? | ⭐ **chưa đặt bây giờ** — xem lại ở bản tin tháng thứ ba (01/03/2027) | sau hai gói, chi phí còn lại chủ yếu là máy chủ; tắt hẳn là đổi luật "luôn ra số" nên phải là quyết định riêng |
| 18 | Số chỉ anh có: giá máy chủ · tổng chi Anthropic / Google · tiền nạp 25/11 | ⭐ **cho số nếu tiện** | kho chỉ đo được OpenRouter ≈ 503,7 USD và DeepSeek ~20 USD |

**Nhóm D — câu phụ rải trong bài (không gấp, không chặn việc nào; không trả lời thì giữ nguyên):**

| # | câu hỏi (lời thường) | không trả lời thì | ở đâu trong bài |
|---|---|---|---|
| 19 | Trần 500 giây cho chuỗi ra số (Notion D-16 ghi "khoá", mã chưa có) — cài hay bỏ? | không có trần; FINAL + biên 2 phút vẫn giữ giờ | chương 7 "Chờ anh chốt" · chương 11 |
| 20 | 16 quyết định D-13 … D-29 chỉ có trên Notion — chép vào sổ kho hay ghi hết hiệu lực? | sổ kho giữ như nay; Notion chỉ là kho lịch sử | chương 11 Đánh giá 10 |
| 21 | Ba chỗ Notion ↔ kho nói khác: M6 ngưỡng cổng DEHERD · M8 sổ nào là sổ quyết định chính · M16 FU-438 / FU-442 đã đóng chưa | agent theo luật dự án: `OWNER_DECISION_LEDGER.json` là nơi duy nhất (§56) | chương 11 (dưới bảng "Đã thử") |
| 22 | Ký câu chữ mới cho ví dụ RM-21 ở 6 tệp luật ("3,8 tháng" → ~240 ngày gộp 3 miền / ~590–775 ngày mỗi miền) | câu cũ còn nguyên (sai — đó là sức mạnh 50%) | chương 10, 12, 13 · IV.b N2 |
| 23 | Duyệt sửa `CLAUDE.md` §0 (hook đầu phiên chỉ Cursor có) · §55 (`_v10900` 24 → 26 phép) · §57.1 (Notion "đứng đông từ 01/08" — TanPhatAI ghi tới 04/10) | câu cũ còn nguyên | IV.b (cuối) · đoạn ba lớp nguồn cuối bài |
| 24 | Có kiểm phương pháp gốc 107 vị trí MB của anh không? (là thử nghiệm mới — cần mã QD) | không kiểm; em khuyến nghị không, vì kỳ vọng vẫn −2% | chương 2 · III.7 ý 1 · IV.c |
| 25 | Tiền đặt thật 21/05 → 01/08: mức 50 hay 100 điểm/đài, có đánh MB không? | ghi "không đo được" | chương 9 · IV.c (2) |
| 26 | Cơ cấu cược "đầu đuôi" anh tả ~02/05 — đánh thật từ ngày nào? | thước tiền không gồm "đầu đuôi" | IV.c (1) |
| 27 | Cho phép đọc nguồn ngoài phạm vi (dự án tiền thân · 2 thư mục Google Drive · kho GitHub tài khoản cũ · bản gốc DDXS) và chia sẻ 2 CSDL Notion cho tích hợp đọc? | không đọc — kết luận chung không đổi | IV.c (1) |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
làm được (câu 13).

**KHÔNG cần anh làm — vì …** (`thiet_ke\THIET_KE_FINAL.md` §8.2):

| việc | vì sao |
|---|---|
| nạp tiền cho bất kỳ hãng AI nào | G3a đã duyệt ngưng nạp; hết tiền thì hệ tự cách ly và vẫn ra số (11–24/11 không có Opus vẫn ra bundle 14/14 ngày cả 3 miền) |
| làm gì với 19,94 USD DeepSeek | để yên — DeepSeek ngoài roster nên không ai gọi |
| chọn "model nào chuẩn nhất" | không phát hiện model nào chuẩn hơn ngẫu nhiên; QD-084/085 khoá không thêm / cắt theo thành tích |
| thử phương pháp, luật, lane mới | kiểm nguồn 7 năm không có quy luật; máy tự kiểm lại mỗi năm |
| kiểm G2a đã dừng chưa | agent làm (F01) |
| quyết về học lại ML hằng tuần | giữ nguyên — miễn phí, ổn định |
| mở `/monitoring` hay trang đo hằng ngày | chỉ cần bản tin tháng |
| rút lại số sai, sửa sổ, sửa báo động giả, giấy tờ | agent làm (F07 · F12 · F14) |
| ghi hay sửa gì trên Notion | Notion chỉ đọc (§57.1) |

**Câu 1 — khung trả lời gửi anh** (`bu\cau_1_choi_tra_loi.md` §1; ảnh `bu\cau_1_anh_khung_tra_loi.png` + `bu\cau_1_anh_demo_muc3_den_cau1.png`):
- Em khuyến nghị A **không phải vì A lời hơn** — mọi cách chọn số mất như nhau về lâu dài (cứ 100.000đ đánh lô trung bình mất 2.000đ).
- Trên đúng 388 ngày-miền `/choi` đã khoá số (thước, không phải tiền anh đặt): A ra −90,4 tr, `/choi` ra +24,4 tr, chênh +114,75 tr — nghe lớn nhưng z +1,65,
  dưới mốc 1,96, tức chưa đủ để nói không phải may; gần hết phần chênh đến từ MT (+128,8 tr, z +2,18 — ô lớn nhất trong 3 ô nên p ≈ 0,09).
- Máy `/choi` tự chọn lại phương pháp mỗi tuần (42 lần khoá tuần = 21 tuần × 2 miền MT/MB, 250 ngày-miền; cả kỳ `/choi` chỉ có 22 tuần) chỉ được +3,3 tr = +0,013 tr/ngày (z +0,32); khoảng +30 tr nằm trong đúng một tuần
  06/07 (14 ngày-miền — quá ít để kết luận); MN −9,2 tr.
- Phần chênh ở MT gắn với `MT_HYBRID_V1`: 7 tuần chưa ai nhìn ra −2,4 tr (z −0,01) ⇒ `MAY_RUI`. Tính lại đủ 180 cách: không cách nào lời thật.
- Chọn A vì **gọn nhất**: số giống hệt `/du-doan`, dừng được hết bộ máy thử nghiệm còn lại. **A không làm anh lời hơn, B cũng không** — muốn lỗ ít hơn chỉ có
  cách đánh ít hơn (G5).
- Anh chỉ cần nhắn hai ý: **"Câu 1: A"** (hoặc B) và **"theo dõi giấy: không"**. Chú ý: ô "theo dõi trên giấy" trong ảnh demo là bản cũ (V11214) — nay khuyến
  nghị KHÔNG (V11216).
- **Trạng thái:** sổ tương tác đọc lại 30/11 01:35 vẫn 748 dòng ⇒ anh **chưa trả lời** Câu 1; ảnh **chưa tới tay anh** (gửi ảnh là việc F02 của phiên chính).

**FU-480 — 5 ghi chú rút lại chưa gắn được vào 3 báo cáo công khai cũ** (`OWNER_DECISION_NEEDED`, hạn 06/12): V11217 chèn 22 ghi chú rút lại vào 18 báo cáo
công khai cũ; cổng cửa sổ chọn `_v11088` của kho công khai quét **cả tệp bị sửa** và chặn chữ cũ trong 3 tệp (V10803 — đúng câu đã rút RL-058; V11009 — câu
đếm chỗ mã nối dây, báo động giả). Đã đẩy 17 ghi chú / 15 tệp; **5 ghi chú / 3 tệp chưa đẩy**. Ba lựa chọn: **(a)** anh duyệt miễn trừ hẹp ("RÚT LẠI — RL-" ·
"vào ML =" · "vào prompt =") kèm thử chặn RM-15 (một câu vi phạm giả vẫn phải bị chặn) · **(b)** bỏ qua cổng một lần cho đúng 3 tệp, có ghi lý do · **(c)** để
nguyên — RL-058 / RL-063 đã đủ ở báo cáo V11217 và kho riêng. ⭐ **(a)** — hai luật đang đá nhau: cổng tự dặn "ghi RÚT LẠI cho chỗ đó" nhưng chính cổng chặn
việc ghi. Đi cùng câu 8. Agent **không** tự nới cổng (chế độ tự động đã chặn lệnh sửa sổ cổng — đúng luật). [`docs/FOLLOW_UP_TRACKER.md` FU-480]

### IV.b Đề xuất rút lại MỚI tìm thấy trong đợt này — **chưa vào sổ rút lại**

> Đọc `docs/SO_RUT_LAI.json` lúc biên tập: vẫn **65 mục** (RL-001 → RL-065), không mục nào khớp các dòng dưới. Mỗi dòng đã có đủ bốn phần của
> PRJ-RETRACTION-001 (chỗ gốc · nguyên văn câu sai · điều đúng kèm phép đo · quyết định đã dựa vào) trừ chỗ ghi khác. Chữ trong "…" là chữ của agent/tài liệu.
> Việc ghi sổ và gắn ghi chú tại chỗ gốc là của phiên có quyền ghi kho (F12); riêng câu chữ luật cần anh ký.

| # | chỗ gốc (đã công bố) | nguyên văn câu sai | điều đúng + phép đo tái lập | quyết định đã dựa vào |
|---|---|---|---|---|
| N1 | `CHANGELOG.md` § V10945 · QD-013 `bang_chung.tien` (+ QD-014 `vi_sao`) · kho công khai `V10945_…`, `V10973_…/REPORT_V10973.md:33` + `evidence/bang_doi_chieu.*` · `_v10973_build_report.py:22` — đủ 13 chỗ ở `bu\v10945_133tr_trich_nhu_that.md` | "vốn 579,2tr / thu 445,9tr / lỗ −133,3tr (−23%)", có chỗ gọi là "tiền thật" | **thước** 90 ngày 03/05 → 01/08: −98,95 tr trên vòng quay 579,15 tr (−17,1% vòng quay), ngẫu nhiên −11,6 ± 52,5 tr, z −1,67 — cách cũ quên 7 lần về 2 nháy (34,3 tr) — `tien/out/t06_tien.txt` [B] · `pb_lane_tien/out/p03_tinh.txt` [5] | QD-013 dừng tiền thật — **vẫn đứng** (căn cứ chính 15/15 tổ hợp không khác ngẫu nhiên) |
| N2 | bảng "BẢNG n-CẦN CHUẨN" `docs/FOLLOW_UP_TRACKER.md` (`:6229-6256, :6273@d87baf6`) · `docs/CURRENT_TRUTH_SSOT.md:2193` · CHANGELOG § V11057, § V11058 · câu ví dụ RM-21 ở 6 tệp luật (`CLAUDE.md:178` · `AGENTS.md:182` · `GEMINI.md:182` · `.cursorrules:316` · `.Antigravityrules.md:144` · `.AGENT.md:154`) · kho công khai V11057/V11058 | "+5pp → 115 ngày (3,8 tháng)" | đó là sức mạnh 50%; chuẩn cổng `_v11208` (α 0,05 hai phía · 80%): ~240 ngày gộp (718 miền-ngày) · MN 774–775 · MT 728–729 · MB 590–592 — `bu\n_can_suc_manh_50_tinh.py` | mọi hạn đo đặt theo bảng (vd FU-400 hẹn "còn ~94 ngày", kết thúc ở z −1,80 với sức mạnh chỉ 52%). Bảng phải giữ tiêu đề (QD-058 khoá chuỗi); **câu chữ RM-21 cần anh ký** |
| N3 | `docs/DUC_KET_HE_DU_DOAN_20261127.md:29, :50` · CHANGELOG § V11206 · kho công khai `V11206_…/REPORT_V11206.md:31`, `V11208_…/evidence/DUC_KET_HE_DU_DOAN_20261127.md:29, :50` | "đội hình lớn: 27 model AI, ~56 lượt gọi/ngày (01/08–13/09)" | 27 model mọi nhóm = **19 AI** (9 bỏ phiếu + 10 chỉ chạy bóng) + 4 ML gốc + 3 ML gộp + 1 lai; lượt gọi ≥ 60,4/ngày (~56 là **dòng** có số còn lưu) — `soat\mtl_05_dem_model_cua_so.py` · `bu\mts_05_luot_goi_ai.py` | QD-084 — không đổi (lý do là không phát hiện model nào hơn ngẫu nhiên, không phải số model) |
| N4 | CHANGELOG § V10947 · kho công khai `V10947_LUONG_NAO_DE_CHOI_20260801/REPORT_V10947.md:38, :45` | "combo-no-token · MT · 21,56% so với bừa 16,49% · +5,07pp · z = 2,81" | nền thật 35,1%; cùng cửa sổ 08/02 → 31/07, thước chuẩn: 158 ngày · 41,8% vs 35,1% · +6,70 điểm · **z +1,78** — `bu\mts_02_combo_no_token_mt.py`. (Số "+3,01pp z +0,57" của `docs/DAO_SAU_LICH_SU_20260821.md` §A3 dùng bộ lọc không ghi rõ — cũng không tái lập được) | không quyết định nào bị đảo chiều (V10952 một ngày sau đã chặn bật lại); số chỉ bị trích lại |
| N5 | phiên 29/05 (`Báo Cáo 38`, dòng 1013, 1240) · V106.38-R8 / R8E / R8F | "edge thật duy nhất": MB freq_hot dàn 10 "+0,41 hít/ngày, z 2,93, p 0,0034" rồi "p=0,0044 … borderline" | tệp kết quả lưu 30/05 08:04 cùng cấu hình: p 0,0138; tốt nhất p 0,012; đã thử 20 cấu hình, ngưỡng hiệu chỉnh 0,0025 ⇒ **0 cấu hình đạt** (RM-11 + RM-18) — `V10638R8_MB_FREQ_PROTOTYPE_20260529.json` · `bu\ban_chep_chat_21_05_den_03_06.md` §6 | V10656 (31/05) đưa lớp đè MB hot30 vào official — bị thay ngày 02/06 |
| N6 | CHANGELOG § V11031 / § V11032 | "LỖI CÂM 67 NGÀY", "Từ 02/06/2026" | lỗi câm gói ngữ cảnh kéo dài **≈ 104 ngày** (26/04 16:49 → 08/08), ≥ 1.389 lượt — trace cũ 03/04 → 31/05 còn đủ 2.880 lượt — `bu\trace_cu_04_05_va_token_thang_5.md` | các phép so model bóng 26/04 → 08/08 (PHASE-FIRST, cắt model 05/07, "gpt-5.5 shadow mạnh nhất") — chưa được phép kết luận |
| N7 | `CHANGELOG.md:1432-1435@d87baf6` (= dòng 1543-1546 ở HEAD `a385d79`; § V11184) | "ĐÃ NỐI … cổng thăng hạng … không đạt thì tự động gỡ về" | mã `_v10646_retrain_guard.py:99-117` chỉ chụp checkpoint, không có cổng thăng hạng / tự gỡ về (`CODE_DID` mã local) — `thiet_ke\tkf_01_out.txt` B15 | hiểu nhầm rằng học lại có lưới tự gỡ về |
| N8 | CHANGELOG khối V10.4 | "Does NOT swap numbers" | nhánh BT SWAP đổi số #1 của model **124 lần** 24/04 → 07/09 bằng `UPDATE predictions` (mã local `scheduler.py:5059-5094`) — `bu\co_che_bt_swap_v105.md` §1 | bảng chấm model ghi số hệ đổi thành điểm model 110/110 lần ⇒ người dẫn đầu cả đời từng ghi sai (`gemini-2.5-pro` +1,74 thay vì `claude-opus-4-6` +1,41) |
| N9 | `docs/KIEM_KE_DON_DEP_20260821.md:55` (sổ kiểm kê 21/08) | "424 job khác nhau" · "16 bảng" ngừng ghi còn người đọc · "6,5 MB" | "424" là **lượt/ngày** — hệ có 42 job; bảng ngừng ghi mà còn người đọc ngày 21/08 đúng là 27 bảng, 131,1 MB (13 bảng bị sót); "6,5 MB" đúng là **8,17 MB** khi tính cả chỉ mục (`docs/KE_HOACH_DON_DEP_20261126.md:151`); đếm lại 29/11: 47 bảng, 144,7 MB — Phụ lục m12 §12.J | không có quyết định nào đã dựa trên ba số này, vì QD-070 chưa cắt gì (`KE_HOACH_DON_DEP_20261126.md:151`) |
| N10 | khối V20.3.37.94 trong CHANGELOG | "spillover CONFIRMED +13,70pp" · "Cross-region next-day MN→MT 60d/90d +24.29/+21.61pp — edge mạnh nhất hệ thống" | kiểm nguồn xổ 7 năm: miền trước ⇒ miền sau gộp −0,28% — **đã loại trừ** (V11212); câu "+24,29/+21,61pp" chưa đối chiếu riêng | chưa ghi rõ trong nguồn |
| N11 | FU-473 (số HYBRID cũ "57,1%") · `phuong_phap_phan_chinh.md:36` ("chỗ gần tín hiệu nhất cả lịch sử") | "57,1%" · "chỗ gần tín hiệu nhất cả lịch sử" | replay/backfill trong cửa sổ chọn; khối 07/05 → 30/06 z +0,33; 7 tuần ngoài mẫu z −0,01 (V11214 `MAY_RUI`) | đề xuất "đăng ký riêng cho HYBRID" — phải bỏ (QD-085 G1) |
| N12 | các chỗ công bố "P&L theo khuyến nghị `/choi`" từ 28/06 (FU-466 `MEASURED_BUT_NOT_FIXED` — danh sách chỗ gốc chưa lập xong; vd "Bảng chơi theo khuyến nghị +79,4M") | "+79,4M" theo khuyến nghị | khuyến nghị CHƠI/NGHỈ trước 28/11 ghi **sau** giờ xổ (465/465 dòng) ⇒ "theo khuyến nghị" không tính lại được; "+123,5 tr (z +2,66)" cũng ảo; số sạch "luôn đánh đủ" 01/07 → 28/11 = +27,4 tr (V11212) — `mau_thuan_so.md` P23 · FU-466 | chưa ghi rõ — FU-466 còn phải liệt kê từng chỗ đã công bố |
| N13 | lane cũ chưa có mục rút lại (Phụ lục m08 §8.h): DEHERD · V10990 · CONSENSUS · V10753 · V10787 · PERPOS | vd "THẮNG OFFICIAL +7.9pp TRÊN 267 NGÀY" (DEHERD) · "MT song-thủ là cỗ máy lời (+102M)" (V10753, `main.py:10697-10716`) | DEHERD_V1 đo tiến 368 ngày-miền 37,5% vs nền 34,1%, z +1,42 (KHÔNG ĐẠT), MB đảo dấu z −0,81; V10753 nằm trong chuỗi backtest đã rữa | khung "NÊN CHƠI / NÊN BỎ" trên `/du-doan` vẫn dựa hằng số V10753 (F06 ẩn) |
| N14 | `model.md:14, :18` (tệp kiểm kê) · `CHANGELOG.md:1442@d87baf6` (= dòng 1553 ở HEAD; § V11184) · `DUC_KET:30` | "không khác nhau" · "không mất gì đo được" · "chất lượng không đổi" (LLM so với ML) | "**không phân biệt được**": +0,86 ± 1,47 điểm ⇒ khoảng tin cậy 95% ≈ −2,0…+3,7 điểm, z +0,59 — không loại trừ được chênh dưới ~3,7 điểm (RM-04 · RL-043) | căn cứ G3b — kết luận giữ, chữ phải đúng |
| N15 | quy luật (Phụ lục m04): B1 · B3 · B8 · C6 | vd "GĐB MB D-1 → MN/MT thứ Bảy +12,1" · 28 luật "+13,0" · "rank1 +22pp" | nền đúng +2,7 (z +1,06) · đo tiến −0,4 (z −0,22) · đo tiến −0,9 (z −0,90); B8 chấm 11 ô thay vì đúng 9 ô đã đăng ký | các sổ luật cũ |
| N16 | `docs/KE_HOACH_DON_DEP_20261126.md:19-20` | "TOTAL-v2 MT 38,6% vs official 29,8% (n 114)" | so với official chứ không với nền (nền MT ≈ 35,4% ⇒ +3,2 điểm, z ≈ +0,7 ⇒ chưa được phép kết luận); Đợt 2b TOTAL-V2 gộp −0,26 điểm `KHONG_DAT` | kế hoạch dọn 26/11 |
| N17 | `OWNER_DECISION_LEDGER.json` OD-20260726-A (ghi chú) | "trúng 1 đài = 50 × 98.000" | lô trả **mỗi nháy** (RL-053) ⇒ "mỗi nháy = 50 × 98.000" | ghi chú cách tính tiền trong sổ — cùng kiểu đếm theo đài như lỗi N1 |

> ⚠ **RÚT LẠI — RL-097 (05/12/2026, V11273 · FU-482 N5):** câu của chính bản tổng kết này «MB freq_hot “p 0,0034” không tái lập» / «không tái lập từ tệp lưu» là **SAI** — p 0,0034 có thật trong tệp dàn `V10638R8_PROTOTYPE_DAN_20260529.json` (MB freq_hot dàn 10, z 2,93) và p 0,0044 có thật trong bản 29/05 20:20 của `V10638R8_MB_FREQ_PROTOTYPE_20260529.json` (cấu hình 30 ngày · 10 số), cả hai công bố ở kho công khai từ 29/05; số p 0,0138 · tốt nhất 0,012 · 3/20 là của bản CHẠY LẠI 30/05 08:04 — tệp CÙNG TÊN, chưa từng commit (nay chép nguyên vào `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/`); dòng IV.b trích tên tệp đã công bố nhưng số của bản chạy lại. Kết luận chính KHÔNG đổi: 0/20 cấu hình qua ngưỡng hiệu chỉnh ở cả hai bản, gộp 28 phép cùng tối 0/28 (RL-096). Đo lại: `V11273_FU482_DOT_H_RUT_LAI_N5_MB_FREQ_20261205/evidence/n5_mb_freq_out.txt`. Quyết định đã dựa vào: không có (câu chỉ dẫn tới đề nghị rút lại N5). Chi tiết: sổ rút lại (kho riêng) RL-097.

**Cần kiểm lại trước khi rút (chưa đủ bốn phần):** V10819 "MB 30,2% vs 22,7%" (`quy_luat.md:305`) · V10777 "+7,6M BỀN bỏ T7" · `DECISION_LOG` "P&L +71,2M" ·
"echo THẬT" / "intuition CONFIRMED" (n 33–50) và 9 câu "CONFIRMED / THẬT / GẤP ĐÔI" ở `bu\bang_gia_thuyet_owner_ket_qua.md` §7.2 — đều là số trong mẫu hoặc
n nhỏ; cần chép đúng chỗ gốc và tính số đúng theo thước chuẩn rồi mới ghi sổ.

**Câu luật / tài liệu nói khác mã — cần anh duyệt sửa (không phải số đo):** `CLAUDE.md` §55 ghi `_v10900` "24 phép" — mã có **26** (C1–C26) · `CLAUDE.md` §0 ghi
"Hook `sessionStart` tự chạy" — chỉ Cursor có, Claude Code chưa có hook đầu phiên (F08 b) · `CLAUDE.md` §57.1 ghi Notion "đứng đông từ 01/08/2026 16:43" — TanPhatAI
vẫn ghi tới 04/10 · CHANGELOG § V10800 "chết ngầm 4/6 tuần" — đúng nhưng chỉ cho 6 Chủ nhật V10800 nhìn; đủ là **7/9 Chủ nhật liền** 17/05 → 12/07 · QD-049
ACTIVE ngược mã V11136 · QD-015…018 vẫn ACTIVE sau QD-085 · OD-20260801-B ghi `V10679`/`V10680` đã nghỉ trong khi vẫn chạy trong tệp `.sh`.

**Sổ ghi khác lời anh — đề xuất sửa sổ, ghi đúng nguyên văn (§62: `OWNER_SAID ≠ DOC_SAID` thì sửa sổ):**
- `OD-20260731-A.nguyen_van` ghi "Mốc chốt cuối total … 15h45 cho miền nam. Chốt cuối total output MN 15h45 / MT 16h53 / MB 17h53" — **bỏ hai câu giữa mà
  không đánh "…"** và **tự thêm chữ "MB"**. Nguyên văn 31/07 13:11 (bản chép phiên Cursor `eeb49d3c-…jsonl` dòng 5271 · `owner_messages_all.json` mục 2219):
  «Mốc chốt cuối total phải có kết quả output đầy đủ dành cho các luồng là 15h45 cho miền nam . anh chốt cuối đó. Xử lý tổng lực toàn lực , cập nhật nhất
  quán đầy đủ hết đi. Chốt cuối total output MN 15h45 / MT 16h53 / 17h53.» — CHANGELOG § V10893 chép **khớp** (chỉ khác khoảng trắng trước dấu câu).
- `QD-018.nguyen_van` ("Tắt bộ tối ưu trọng số (đang làm tệ đi) · … Làm từng cái một để biết cái nào ăn thua.") là **chữ phương án trắc nghiệm do agent
  soạn**, nhãn "(Khuyến nghị)", anh bấm chọn trong khoảng 17:37–17:49 ngày 02/08 (`eeb49d3c-…jsonl` dòng 6489–6493) — nên ghi chú "chữ phương án, owner
  chọn" tại `QD-018.nguyen_van` và `CONVERSATION_CONTEXT_V10967:9`. Quyết định QD-018 vẫn đúng là của anh.
- `docs/SO_TUONG_TAC_OWNER.md` dòng 739 và 745 ghi ước ~12:35 / ~19:15 — giờ máy lúc anh gửi là 12:39:17 / 19:18:11 ⇒ ĐÃ thêm một dòng đính chính (30/11 ~04:00), kèm sửa giờ 19:31:49
  (sổ chỉ thêm, không sửa dòng cũ).

*Chữ RL-053 (đã rút 27/11) còn nằm tại chỗ ở `monitoring.html:2063-2065, :2082-2083` và docstring `_v10945_edge_gate.py:33-34` (mã local) — rút lại thiếu chỗ
gốc là chưa rút; gỡ ở G4 (F06) qua ảnh anh duyệt và F12.*

### IV.c Chỗ chưa kiểm được — vì sao · cần gì

**(1) Chỗ sót mà ba người soát nêu nhưng không có tệp bù riêng (26/40 — `tk_03_out.txt`)**, nay đã xử tới đâu:

| chỗ sót | trạng thái sau bài này | còn thiếu · cần gì |
|---|---|---|
| tiêu chí chấm/đo qua thời gian | một phần: 8 lần đổi thước + 7 ngưỡng hành động (Phần 0 dòng 7 · Phần II.2) | danh mục đầy đủ chưa có — cần một bước kiểm kê lấy "thước chấm" làm đối tượng |
| chia giai đoạn thống nhất + Notion sớm | một phần: bảng ánh xạ GĐ01–GĐ10 ↔ TK0–TK9 ở `mau_thuan_so.md` §2; chương 1 dùng GĐ làm trục | cột kết quả trúng/tiền theo giai đoạn và ghép Notion PHẦN B vào GĐ01 — chưa làm |
| mục OWNER YÊU CẦU 29/11 | **đã làm** (bảng 11 lời ở phần mở đầu) | trạng thái từng lời trong sổ tương tác vẫn ĐANG_LÀM — phiên chính cập nhật |
| G3b đi ngược lời anh 02/09 | **đã xử**: F11 lấy lý do độ bền, không lấy giá; câu 14 ghi ĐỔI QĐ | ghi `thay_the` vào sổ khi anh ký |
| phần đầu tư chỉ anh có số | một phần: câu 18 + chương 9 | bảng USD theo khoá mà CHANGELOG tự khai (`DOC_SAID`) chưa ghép |
| tách việc anh yêu cầu khỏi việc agent tự hẹn | **chưa** — chỉ báo thô 179/315 dòng mang dấu lời anh | đọc tay cột nguồn từng dòng trong 329 việc bỏ dở |
| nói thẳng phạm vi Notion đã đọc | **đã ghi** (chương 11 · Phần 0 dòng 13) | ≈ 292 trang biết tên: đã đọc ≥ 76 · ≈ 218 mới thấy tiêu đề (≈ 119 trong đó trùng CHANGELOG) · ~46 trang đáng mở chưa mở (một bản đếm khác ghi ≈ 81 — chưa khử trùng theo mã trang); 2 cơ sở dữ liệu cần anh chia sẻ cho tích hợp đọc |
| gọi thước là "tiền thật" | **đã sửa trong bài** (mọi số thước ghi "thước") | chỗ gốc trong 3 tệp tổng kết nội bộ chưa sửa |
| "27 model AI" | đề xuất rút lại N3 | ghi sổ (F12) |
| trích lại RL-054 ở học tập | **đã xử** ở chương 6 | nửa câu ở `KE_HOACH_DON_DEP_20261126.md:19-20` — đề xuất N16 |
| chữ "LLM không khác ML" | đề xuất N14; bài này dùng "không phân biệt được" | sửa chỗ gốc |
| HYBRID là "điểm sáng" + đề xuất F7 | **đã xử** (chương 2: chưa được phép kết luận; Phần III không có F7) | N11 |
| số đài/ngày và n hoà vốn | **đã chốt** một chuẩn (`mau_thuan_so.md` A6: MN ≈ 90 · MT ≈ 117 · MB ≈ 189 năm); III.8 đã thay số cũ | `tien.md` F5/F6 chưa sửa |
| "tín hiệu" top-3 thiếu K | **đã xử** (chương 5–7: chưa được phép kết luận, không phải điểm sáng) | p "may nhất trong K" cho cả họ cách chọn vẫn chưa tính |
| học lại thất bại 7/9 | **đã xử** (`mau_thuan_so.md` C5 · chương 6) | — |
| RL-002 / RL-031 trong phần Notion | **đã xử** (chương 11 mục 11.10) | — |
| chốt định nghĩa số tổng | **đã xử** (Phụ lục A) | — |
| lịch sử trọng số học | một phần: MN 16 · MT 16 · MB 11 lần đổi (số của bước soát, chưa tự đếm lại) | không có ảnh chụp 03/09 → 25/11 |
| hệ song song DDXS_Full | **chưa tổng kết**; số do dự án đó tự ghi (`DOC_SAID`), mẫu 36–83 ngày-miền ⇒ chưa được phép kết luận | chỉ để khép sổ, không mở đo |
| cơ cấu cược "đầu đuôi" anh tả ~02/05 | **chưa** — thước tiền không gồm "đầu đuôi" | anh xác nhận đã đánh thật như vậy từ ngày nào |
| `Phương Pháp Mới.txt` (109 tiêu đề) | **chưa** đối chiếu với ≈ 386 | chỉ ghi để khép sổ (QD-085 G1) |
| 33 commit 05–09/04 ở hai nhánh phụ | **chưa đọc**; nhánh `master` trên máy dev đứng từ 15/09 (chậm 47 commit) — đừng đếm theo nó | đọc khi cần; mã đang chạy lấy từ nhánh `fu438/admin-only-p0a` |
| cơ chế loại số ELIMINATION | **chưa** — 462 khoá, ghi tới 28/11 | kiểm ai đọc (RM-20), có đổi số công bố không, G4 có đụng tới không |
| model chỉ thử ngày đầu | **đã xử** (chương 5: 9 mã chỉ gọi thử, ≥ 72 mã) | `claude-4-opus-20250514` có trùng `claude-opus-4-20250514` không — chưa kiểm |
| nguồn ngoài phạm vi cần anh cho phép | **chưa** | anh cho phép đọc hoặc xác nhận không cần: dự án tiền thân `E:\CODE\Lottery_AI` (có thể còn mã phương pháp 107 vị trí) · 2 thư mục Google Drive + kho GitHub tài khoản cũ · 2 CSDL Notion chưa chia sẻ (nơi giữ số trúng anh tự ghi tháng 2) · bản gốc DDXS |

**(2) Chỗ còn mở trong 13 phụ lục (`con_mo`) — ngoài các dòng trên:**

| chỗ | vì sao chưa kiểm | cần gì |
|---|---|---|
| G2a "đã dừng hẳn" | lượt cài mới đạt `DEPLOYED`; 12/15 script có lượt 19:05–22:45 nên phải chờ qua trọn một ngày | F01 sau 22:46 ngày 30/11: 15 log không có dòng mới · `_v10647` 13/13 · `_v10900` không lệch mới · sổ 0 TRÔI ⇒ FU-469 `CLOSED_PASS` |
| BT SWAP có làm đổi bộ số chính thức và top-3 combo-super không | phải phát lại bundle từng ngày 24/04 → 07/09 đúng phiên bản mã từng ngày | phát lại trên bản sao thư mục (chỉ đọc) — hoặc bỏ qua vì gỡ hẳn ở câu 14c |
| ảnh hưởng 4 chỗ luật cộng điểm (CHỐT GẤP +0,40) lên bạch thủ official | chưa ai đo | chạy khô trên bản sao — gộp vào chạy khô F11 |
| 4 phép đo luật quá ngày đọc (H3b V10804 · rule-adoption V10805 · V10806 · V10808) · 9 ô "luật vàng" V10690 · G18 champion-selector V10725 | không có bản đọc đo tiến; phiên chỉ đọc không chạy lại | đóng theo QD-085 (không mở đo mới) hoặc đọc một lượt nếu anh muốn khép sổ |
| n cần của các số cũ (D-30 897 · V11161 · FU-394 · chase-bias · RL-059 · FU-264 · QD-013 1.579 · …) | mỗi số cần đọc script riêng để biết α / sức mạnh | đối chiếu chuẩn chung (α 0,05 hai phía · 80%) khi gặp lại, không dùng số cũ làm căn cứ |
| lượt gọi AI 02 → 02/04 · token trước 06/05 23:13 | trace chỉ có từ 03/04 18:33 (bản duy nhất 03/04 → 31/05 còn đủ 2.880 lượt: tháng 4 684 · tháng 5 2.196); token chỉ có bản ghi từ 06/05 23:13 (tháng 5 ≈ 49,0 triệu, cận dưới); trước các mốc đó không có bản ghi; bảng dự đoán mất 53% số id từng cấp; ước ~32,2 triệu token tháng 4 chỉ để hình dung, **cấm cộng** | không kiểm được nữa — ghi "cận dưới" (`bu\trace_cu_04_05_va_token_thang_5.md` ý 1, 5 · A1, A8, A9) |
| USD Anthropic / Google / OpenAI · tiền nạp 25/11 · giá máy chủ · gói công cụ lập trình | kho không có hoá đơn | chỉ anh có (câu 18) |
| tiền đặt thật 21/05 → 01/08 · mức 50 hay 100 điểm/đài · có đánh MB không | không có sổ | anh nhớ được thì cho số; không thì ghi "không đo được" |
| chữ prompt tháng 4–5 | trace chỉ lưu nhãn + số ký tự; 17/04 → 06/05 không có bản mã trong git | không dựng lại được nữa; giữ bản trace duy nhất (F15) |
| bản gom Cursor (2.414 tin nhắn phía người dùng, ít nhất 251 không phải lời anh): 1.299 lời khác nhau chưa từng được trích, bước bù đã đọc tay 449 lời có từ khoá ⇒ còn ≈ 850 lời chưa đọc (không có từ khoá luật) · 43/85 tệp anh tự chép phiên chat chưa tệp nào nhắc | ngoài sức một đợt; bản gom không có giờ | đọc dần nếu anh muốn; không ảnh hưởng kết luận số |
| mã giao diện trên máy chủ (`choi.html`, `du-doan.html`, `monitoring.html`) | mới đọc bản local (RM-13) | so sha với máy chủ trước G4 |
| C25 hỏng thật hay model bỏ trường · đỏ giả 05:05 của `_v10647` (giờ chờ MN = 5 vẫn còn ở HEAD) | chưa đọc 5 lượt gần nhất | F07 (04/12) |
| có `kiem_code` nào trong sổ đếm cứng số phép `_v10647` / `_v10900` | chưa quét | chạy sổ trên bản thử trước F06/F07/F10 |
| người đọc hai khối `FRESHNESS_CHAIN`, `WAVE1_CONTROL` · lịch sử `/choi` có cần lượt `_v10861` 20:45 · danh sách tối thiểu cho nhánh câu 1 = B | chưa soát | bước chuẩn bị G4 (02–06/12) |
| FU-456: lần đào luật thật 30/11 00:30 | đã tới giờ, chưa ai kiểm | đọc `rule_mining_runs` khi kiểm F01 |
| 113 mã FU đời đầu nằm trong khối thụt lề bộ đọc không thấy (76 còn nhãn mở) | bộ đọc `_v10958` chưa vá | F14 |
| gan đúng ngưỡng anh nêu (G8 + ĐB về trong 3–5 ngày; MB ĐB từ 11 ngày) | phép gần nhất dùng ngưỡng khác | không mở phép đo mới (QD-084/085); kết luận chung vẫn là không có lợi thế |
| phương pháp gốc 107 vị trí — 5 chỗ đặc tả chưa rõ | kiểm bây giờ là thử nghiệm mới, cần mã QD của anh | anh quyết có kiểm hay không (em khuyến nghị không) |

**(3) Mâu thuẫn số còn để ngỏ** (đã ghi cả hai, chưa chốt — không đổi kết luận nào): xem danh sách ở Phụ lục A, mục "Còn để ngỏ".

## Phụ lục A — Bảng số chính đối chiếu (một giá trị chuẩn + nguồn)

*Số ở bảng này là số **bài dùng**. Hai nơi khác nhau ⇒ theo `bu\mau_thuan_so.md` (cột "MTS" = mã dòng trong tệp đó). Quy ước chung (MTS §4): ngày cuối "toàn kỳ"
là **29/11**; lọc bản cuối tạo ≤ hạn §55 (MN 15:45 · MT 16:58 · MB 17:58), bỏ dòng shadow/chạy lại, đọc giờ không ghi múi 14–18/02 là UTC; chấm **số gốc**
model đưa ra; n cần ở α 0,05 hai phía · sức mạnh 80%; "thước" ≠ "tiền thật"; % là của **vòng quay**.*

| # | đại lượng | giá trị chuẩn | không dùng / ghi chú | nguồn |
|---|---|---|---|---|
| 1 | kỳ vận hành · giai đoạn | 18/01 → 29/11/2026 · 10 giai đoạn GĐ01 → GĐ10 | cách chia TK0–TK9 khác biên, không cộng/so trực tiếp | MTS §2 |
| 2 | phiên bản có ghi sổ | **975** tiêu đề `## V` (CHANGELOG tại `d87baf6`; 969 nhãn khác nhau; 981 tiêu đề `## `) | "~1.100" / 1.118 còn cộng bản phụ và 64 mục `PHASE1_CHANGELOG` | MTS P3 |
| 3 | commit kho riêng | dòng chính **1.191** tại `d87baf6` → 1.193 tại `a385d79`; mọi nhánh 1.225 → 1.227 | **không dùng** "master 1.146" (nhánh cũ trên máy dev, đứng từ 15/09) | MTS F1 |
| 4 | commit kho công khai | nhánh chính **725** tại `fd53279` → 728 tại `057a5d3`; mọi ref 727 → 730 | — | MTS P4 |
| 5 | official bạch thủ 30/03 → 29/11 | **247/729 = 33,9%** · nền 34,0% · z −0,10 | bảng nào dừng 28/11 thì ghi 247/726 "đến 28/11" | MTS A3 |
| 6 | official lô 2 số 30/03 → 29/11 | 410/729 = 56,2% · nền 55,9% · z +0,19 | — | chương 1 |
| 7 | thước tiền official 30/03 → 29/11 | bạch thủ **−123,0 tr** (vòng quay 1.548,9 tr; z −1,07) · lô 2 số **−94,1 tr** (vòng quay 3.097,8 tr; z −0,27) | là thước, không phải tiền đã mất | MTS A3 · chương 9 |
| 8 | thước tiền số khoá `/choi` | **+24,35 tr** · 388 ngày-miền · z +0,64 (04/07 → 29/11, khoá ≤ hạn §55; ngẫu nhiên −24,1 ± 75,5 tr) | biến thể: +21,55 (lọc trước giờ xổ) · +27,45 (01/07 → 28/11, V11212) — cả ba là thước | MTS A4 |
| 9 | tiền anh đặt thật có sổ | 14 ngày 07–20/05 (MN + MT): đặt 68,4 tr · thu 83,3 tr · **lãi +14,9 tr** · z +0,90 — chưa được phép kết luận | 21/05 → 01/08 không có sổ; từ 01/08 dừng | chương 9 · MTS Q6 |
| 10 | V10945 — thước 90 ngày 03/05 → 01/08 | **−98,95 ≈ −99,0 tr** trên vòng quay 579,15 tr (−17,1% vòng quay) · ngẫu nhiên −11,6 ± 52,5 tr · z −1,67 | **không dùng** "−133,3 tr (−23% vốn)"; QD-013 vẫn đứng | MTS A2 |
| 11 | thiệt cài sẵn của lô | **2,00%** mỗi lượt, cả 3 miền (797 lượt-đài 01/08 → 29/11) | thước "1/1" cho −9,90% (MN/MT), −13,74% (MB) — không dùng làm tiền | RL-053 · chương 9 |
| 12 | n cần thấy +5 điểm bạch thủ | gộp 3 miền **718 miền-ngày ≈ 240 ngày**; mỗi miền **MN 774–775 · MT 728–729 · MB 590–592** | **không dùng** "115 ngày (3,8 tháng)" — đó là sức mạnh 50% | MTS E1, P18 |
| 13 | thời gian chứng minh "vừa hoà vốn" | MN ≈ 90 năm · MT ≈ 117 năm · MB ≈ 189 năm (thước nháy, hai phía, 80%, số đài thật) | không dùng 81.645 / 54.430 lượt (một phía, 3 đài/ngày) hay 45.078–79.742 ngày (thước 0/1) | MTS A6 |
| 14 | số đài mỗi ngày | MN 3,14 · MT 2,43 · MB 1 | không dùng "3 đài/ngày" chung | MTS A6 |
| 15 | lượt gọi model AI | cận dưới **≥ 11.998** (02 → 11/2026, hợp trace ∪ bảng dự đoán); 01/06–31/07 ≥ 74,4/ngày · 01/08–13/09 ≥ 60,4 · 14/09–10/11 ≥ 14,7 · 11–24/11 ≥ 9,9 · 25–29/11 ≥ 14,4 | 10.565 / 56,2 / 12,0 là "dòng còn lưu", không phải lượt gọi; cộng trace cũ 03/04 → 31/05 thì ≥ 12.555 (vẫn cận dưới) | MTS A1 · `bu\trace_cu_04_05_va_token_thang_5.md` A9 |
| 16 | token model | ≥ **364,8 triệu** có bản ghi 01/06 → 29/11; 58,9% (214,9 triệu) vào model chưa từng bỏ phiếu | tính từ 06/05 23:13: 413,8 triệu / 9.915 lượt (58,3%); trước 06/05 không có bản ghi — ước lượng cấm cộng | chương 3, 9, 10 |
| 17 | USD đo được | OpenRouter **≈ 503,71 USD** luỹ kế tới 24/11 (nạp 510, còn 6,29) · DeepSeek 19,94 USD nằm yên | Anthropic · OpenAI · Google: không có hoá đơn trong kho | MTS P23 · chương 9 |
| 18 | công agent tối 29/11 — **riêng 4 workflow Đợt 2b** (20 + 5 + 3 + 3 agent) | **10.674.433 token** (cận dưới) ≈ token mọi model dự đoán tháng 11 (10.777.273) | 81 agent G2 và 9 workflow tổng kết (92 lượt) không ghi token; giá token agent, giá máy chủ: không có trong dữ liệu | chương 12 · `tien.md` E25 |
| 19 | số model | **63** tên trong DB/registry (57 có số · 46 LLM: 20 từng bỏ phiếu · 26 chỉ chạy bóng) · ≥ 72 mã từng gọi · nay 11 phiếu/miền (4 LLM, QD-080) | — | chương 5 · `bang_da_thu` dòng 5 |
| 20 | đội hình 01/08 → 13/09 | 27 model mọi nhóm = **19 AI** (9 bỏ phiếu + 10 chỉ chạy bóng) + 4 ML gốc + 3 ML gộp + 1 lai | **không dùng** "27 model AI" (chỉ đúng cho tháng 7) | MTS B1 |
| 21 | model dẫn đầu cả đời (số gốc) | `claude-opus-4-6` 169/455 = 37,1% / nền 34,1%, **z +1,41** (p một phía 0,088); `gemini-2.5-pro` +1,38; p "may nhất trong 19" **0,716** | không dùng `gemini-2.5-pro` +1,74 (chấm cả 124 số hệ tự đổi); cửa sổ roster 14/09 → 26/11: Opus +2,33 (cần \|z\| ≈ 2,9 cho 13 model) | MTS B2 |
| 22 | ô cao nhất model × miền | `combo-no-token` MT đến 29/11: 279 ngày · 117 trúng (41,9% vs 35,2%) · **z +2,37** · "may nhất trong 54" (mô phỏng giữ tương quan, 10.000 lượt) p 0,376 · cận trên Bonferroni ×54 = 0,609 — cả hai > 0,05 ⇒ chưa được phép kết luận | đến 28/11: z +2,42; **không dùng** +2,45 / +2,50 (dính một dòng tạo sau giờ xổ 17/02) | MTS B3 |
| 23 | model trả tiền − ML miễn phí | **+0,86 ± 1,47 điểm, z +0,59**, 817 ngày-miền — "không phân biệt được" | không viết "không khác nhau" / "chất lượng như nhau" | chương 5 · Phần IV N14 |
| 24 | FU-285 đóng băng vs học lại | MN cửa sổ hẹn trước 09/08 → 06/11 (n 180): 47,8% vs 45,0%, **+2,8 điểm, z +0,52 ⇒ không phát hiện khác biệt — chưa được phép kết luận** (khoảng tin cậy 95% ≈ −7,8 … +13,4 điểm) | cấm viết "đóng băng nhỉnh hơn"; cũng không viết "ngang nhau" / "học lại không làm trúng hơn" (RM-04 · RL-043 — số theo MTS C1, chữ phán quyết theo RM-04) | MTS C1 · `pb_hoc_tap\p14b_out.txt` |
| 25 | chọn model theo phong độ (top-3) | +1,96 điểm/lượt, z +2,57 — chưa được phép kết luận, **không phải điểm sáng**; combo-super thật +0,61 (z +0,39) | — | MTS C2 |
| 26 | học lại Chủ nhật | 36 Chủ nhật có sổ: 29 OK · 7 FAILED — **7/9 Chủ nhật liền** 17/05 → 12/07 | "4/6 tuần" chỉ đúng cho 6 Chủ nhật V10800 nhìn | MTS C5 |
| 27 | số lần học lại | 36 lượt Chủ nhật · 432 dòng · 78 đợt Chủ nhật × miền · 294 cặp AUC (149 tăng = 50,7%) | bốn đơn vị khác nhau — trích phải ghi đơn vị | MTS C6 |
| 28 | kỹ năng model bền không | 0/41 cặp (pool official, ≥ 60 lượt) lệch nền \|z\| ≥ 2,5; r tháng → tháng **+0,044** | không dùng "1/96", r +0,064 (giữ dòng shadow trái luật lọc) | MTS C4 |
| 29 | "may nhất trong K" | mọi cách chọn số (180 chuỗi, 01/07 → 28/11): **p ≈ 0,13–0,18** · riêng lane (88 chuỗi, giữ tương quan): tiền 0,10–0,13 · trúng 0,40–0,43 · 280 chuỗi toàn đời 0,47 · 0,49 | 0,056 của "45 họ gộp 3 miền" không dùng làm bằng chứng (phép gộp đặt ra sau khi thấy số) | MTS D1 |
| 30 | bộ chọn tuần `/choi` | TRONG cửa sổ chọn +0,67…+0,81 tr/ngày · NGOÀI 250 ngày **+0,013 tr/ngày** (z +0,32) | không dùng tỉ số "gấp 50–63 lần" (mẫu số không khác 0) | MTS D2 |
| 31 | lane lời nhất | `MT_ADAPTIVE_EXPLOIT_V1` bạch thủ +110,3 tr, z +2,81 (07/05 → 28/11, ≤ hạn §55) · `MT_HYBRID_V1` +112,5 tr, z +3,01 (01/07 → 28/11) — trong cửa sổ chọn; phần chưa ai nhìn: khối 07/05 → 30/06 +5,5 tr (z +0,33); 7 tuần 11/05 → 30/06 **z −0,01 ⇒ `MAY_RUI`** | khi trích phải ghi cửa sổ | MTS D3 |
| 32 | EV-gate, đo tiến ngoài cửa sổ 19/06 → 28/11 | bản sạch **−146,9 tr** · ROI −12,4% · z −1,65; bản module −136,2 tr, z −1,51 | không dùng "+30M … sạch" (RL-060) | MTS A5 |
| 33 | phép đo / thử nghiệm | **135** có tên · 0 đạt về trúng/tiền · 22 phán quyết cuối theo đợt (Đợt 2b: 10) | 689 / ≈ 463 / 380 là cách đếm rộng hơn, không dùng cho kết luận | MTS E2 |
| 34 | sổ theo dõi FU | tại `d87baf6`: 514 khối · 352 mã (346 mã số + 6 hậu tố); 705 mã / 1.005 khối kể cả archive; nay 521 khối, mã lớn nhất FU-480 | — | MTS F2 |
| 35 | số đã rút lại | **65** (RL-001 → RL-065) | "53" là số trước 19:49 ngày 29/11 | MTS F3 |
| 36 | nhãn phiên bản prompt | **39** (7 nhãn có lượt chạy thật trong trace còn giữ) | không dùng 32 | MTS P1 |
| 37 | bảng trong DB | **260 bảng + 56 view**; bảng đo lường ~180–200 tuỳ cách phân loại (183 theo nội dung) | 261 / 317 là cộng thêm `sqlite_sequence` và view | MTS P2, P9 |
| 38 | bộ tự kiểm `_v10900` | **26 phép** (C1–C26) | `CLAUDE.md` §55 ghi 24 — chưa sửa (cần anh duyệt) | MTS P6 |
| 39 | crontab | 170 dòng (lệnh đếm in 169 vì dòng cuối không có ký tự xuống dòng) · **73 dòng chạy** trước G2a → **52** sau G2a (`DEPLOYED` 22:49:04 · md5 `261cbbdb`) | — | MTS P8 · `g2a_cai_20261129.json` |
| 40 | nền lô k số | công thức siêu bội 1 − C(100−t,k)/C(100,k); với k = 2 chênh 0,18–0,25 điểm so với 1 − (1 − b)^k | không đổi kết luận | MTS P10 |
| 41 | MN lô 2 số từ 01/08 | z +2,01 (V11206, tới 26/11) / +1,88 (thước `_v11212`) — chưa được phép kết luận; không lặp ở MT (+0,02) / MB (+0,35) | không được gọi là "điểm sáng" | MTS P11 |
| 42 | ngày-model chấm được | official **11.850** · shadow **4.743** · tổng 16.593 | không dùng 11.882 / 4.732 | MTS P13, P14 |
| 43 | phép đo "chưa từng đọc" · phép đo luật đọc xong | **≈ 7** (sau đọc bù 29/11) · **8/10** | không dùng 13 · 10/10 | MTS P20, P22 |
| 44 | cổng commit | **293 lượt, chặn 28** (đếm 19:49 ngày 29/11) | 291 là lần đếm sớm hơn của cùng sổ — sổ ghi thêm giữa hai lần đếm, không phải mâu thuẫn | `tai_lieu.md:28` · `soat\yeu_cau_owner.md:83` |

### Còn để ngỏ — đã ghi cả hai, chưa chốt (không đổi kết luận nào)

1. **K = 280 hay 283** chuỗi trong phép "may nhất" toàn đời — tiêu chí loại 3 chuỗi chưa rõ (Phụ lục m02 2-H #22).
2. **Kỳ vọng `/choi` −4,8 hay −4,9 tr/tháng** (36 tháng còn lời 20% hay 19%) — khác cách làm tròn vòng quay (`tien.md` vs G5).
3. **Cửa sổ 388 ngày-miền `/choi`: 04/07 hay 05/07** — bài dùng 04/07 theo MTS A4; chương 8 gốc và khung Câu 1 ghi 05/07; cùng 388 ngày-miền.
4. **Lượt gọi AI ≥ 11.998 hay ≥ 12.555** — bài dùng số của MTS; số sau cộng thêm trace cũ 03/04 → 31/05.
5. **Trang Notion đã mở 74 hay ≥ 76; chưa mở ~46 hay ≈ 81** — khác phạm vi, chưa khử trùng theo mã trang. Bài dùng một câu chung: ≈ 292 trang biết tên —
   đã đọc ≥ 76 · ≈ 218 mới thấy tiêu đề (≈ 119 trùng CHANGELOG) · ~46 trang đáng mở chưa mở (`bu\bang_da_thu_bao_nhieu.md` dòng 13).
6. **Trung vị gan 12 · 15 · 68** (CHANGELOG § V11055, 163 ngày) **hay 11 / 14 / 59** (Notion, không ghi cửa sổ).
7. **Lớp ghi đè MN còn bật: 6 tốt / 4 xấu hay 7 cứu / 5 phá** — chưa đối chiếu định nghĩa (Phụ lục m07 vs `phuong_phap` §2.4).

> ⚠ **RÚT LẠI — RL-071 · RL-072 (02/12/2026, V11234) — đính chính câu trên:** hai cặp số là HAI CỬA SỔ, cùng một định nghĩa (đếm cũ, tối đa 1 nháy mỗi đài): «6 tốt / 4 xấu» = 60 ngày 02/06–31/07 (V10917) · «7 cứu / 5 phá» = 01/08 → 25/11 (QD-081 6c). Theo nháy: 7 / 4 (+24,5tr) và 7 / 6 (+4,9tr).

8. ~~Hai bản chép lời anh 31/07 13:11 (OD-20260731-A) lệch nhau~~ — **đã giải** bằng bản chép phiên gốc (`eeb49d3c-…jsonl` dòng 5271): CHANGELOG § V10893
   khớp nguyên văn; `OD-20260731-A.nguyen_van` bỏ hai câu giữa và tự thêm "MB" ⇒ đề xuất sửa sổ ở cuối Phần IV (b).
9. **Họ quy luật 75 hay 104** — khác phạm vi (104 = 75 + 21 họ tìm thêm khi soát + 8 họ anh tự nêu).
10. **Cơ chế 97 · 117 · 147 · ≥ 152 · "≥ 21 ngoài 147"** — khác định nghĩa; 18 mục nhóm H của chương 7 chưa khử trùng đủ với 67 cơ chế học.
11. **Khối đo nhúng 17 / 19 / 20 / 23** — tuỳ có tính phần so sánh shadow cuối job chấm và máy shadow-model hay không.
12. **PERPOS 177 ngày 23,2% (z −0,18) hay 178 ngày 23,6% (z −0,05)** — hai tệp lọc dòng khác nhau; cả hai không khác ngẫu nhiên.
13. **Tiêu chí FU-285 "ngang nhau thì học lại vô ích"** — MTS C1 quy cho anh; `DOC.txt` / QD-038 cho thấy đó là chữ agent; anh chưa ký riêng câu này.
14. **`gemini-3.5-flash` lúc đề cử** — bản chuẩn n 65 mới có z +1,13; tỉ lệ trúng / tiền vẫn là của bản n 64.
15. **Gan đúng ngưỡng anh nêu** (G8 + ĐB về trong 3–5 ngày; MB ĐB từ 11 ngày) — gd03 dẫn "không có edge", tệp bù ghi không thấy phép đo đúng ngưỡng.
16. **"Lượt gọi AI đếm thiếu ≥ 19%"** (Phụ lục m08 §8.k) chưa đối chiếu với MTS A1 (11.998 so với 10.565 ⇒ thiếu ~12% so với số dòng).
17. **Dấu "± 0,19" ở "thật +0,07 ± 0,19 tr/miền-ngày"** — chưa rõ là sai số chuẩn hay độ lệch chuẩn.
18. **121 băng-rôn CRITICAL trong log** — đếm được; việc chúng rơi vào lượt 05:05 mỗi sáng là suy từ mã, chưa tái hiện.
19. **MB luật đào tuần đo tiến z −2,36 hay −2,38** — bài ghi một số ≈ −2,37.
20. **Khuyến nghị CHƠI/NGHỈ ghi sau giờ xổ: 465/465 dòng** (chương 8) **hay 388/388** (chương 9, 10) — khác phạm vi đếm (mọi dòng khuyến nghị trước 28/11 so với
    388 ngày-miền khoá số); cả hai đều 100% ⇒ cùng kết luận "số theo khuyến nghị là ảo".

## Phụ lục B — Danh mục tệp phụ lục

*Mọi đường dẫn dưới đây tính từ thư mục `scratchpad\tong_ket\bao_cao_cuoi\` (bản đầy đủ:
`<đường dẫn máy dev>`). Thư mục này nằm ở **vùng tạm của
phiên** (có thể bị dọn khi khởi động lại máy) — vì bài giao phần "không bỏ sót" cho 13 phụ lục ở đây, phiên chính **phải chép** `muc2\` + `bu\` + `thiet_ke\`
sang kho riêng và đẩy bản đã lọc (không đường dẫn máy, không điểm yếu bảo mật) lên kho công khai cùng bài — việc ở III.4 ngày 30/11 và dòng
`TanPhatAI cần làm` ý (4).*

### B.1 Mười ba phụ lục đầy đủ — `muc2\`

| tệp | cỡ | nội dung |
|---|---|---|
| `muc2\m02.md` | 160 KB | Mọi phương pháp chọn số / gộp phiếu / bundle (A00, A–K): ≈ 386 tên, 280 chuỗi đo lại, phương pháp gốc 107 vị trí |
| `muc2\m03.md` | 139 KB | Prompt — 131 mục rà, 63 thay đổi nội dung, 39 nhãn, 10 phép đo có đối chứng, dump 29/11, trace cũ 03/04 → 31/05 |
| `muc2\m04.md` | 244 KB | Quy luật soi cầu, luật đào, thống kê — 104 họ, 52 giả thuyết anh tự nêu, 57 lần anh bắt lỗi cách đo |
| `muc2\m05.md` | 283 KB | Model — 63 tên, bảng từng model × miền, "may nhất trong K", BT SWAP, 5 ngày sau nạp tiền |
| `muc2\m06.md` | 122 KB | Học tập / retrain / tối ưu — HT-01 … HT-67 và 25 mục S ngoài danh mục |
| `muc2\m07.md` | 139 KB | Tiêu chí, cơ chế, cổng, guard — 97 cơ chế nhóm A–G + 18 nhóm H + BT SWAP |
| `muc2\m08.md` | 300 KB | Lane thử nghiệm và `/choi` — 90 dòng lane, 115 dòng bảng lane phụ, 32 phiên bản `/choi`, Câu 1 (khung + ảnh) |
| `muc2\m09.md` | 137 KB | Tiền thật và chi phí — 133 mục: sổ ví, V10945, thước, lời trên giấy, chi phí AI, kiểm soát chi phí, kỳ vọng lô |
| `muc2\m10.md` | 428 KB | Bộ máy đo lường — 135 phép đo A01 … G36, phán quyết, sổ rút lại, cron G2, bảng n cần |
| `muc2\m11.md` | 144 KB | Notion — 60 mục kiểm kê, D-01 … D-30, OI-01 … OI-40, CI-01 … CI-18, H-01 … H-27 |
| `muc2\m12.md` | 143 KB | Độ phức tạp — mã nguồn, job, crontab, DB, giao diện, tài liệu, luật quản trị, chín nguyên nhân hệ cũ kỹ |
| `muc2\m13.md` | 784 KB | Tranh luận owner–agent (201 + 17 dòng), 65 mục rút lại nhóm G1–G6, đính chính ngoài sổ, RM tái phạm, 329 việc bỏ dở, 384 kế hoạch, bài học |

### B.2 Mười ba chương rút gọn — `chuong\`

`chuong\c01.md` … `chuong\c13.md` (~15 KB mỗi tệp) — bản rút gọn của `muc2\m01` … `m13`; đã ghép nguyên vào Phần I của bài này (chỉ sửa cho khớp số
`mau_thuan_so.md` và sửa tầng G2a — danh sách chỗ sửa ở `bien_tap\bt_ghep_out.txt`).

### B.3 Thiết kế hệ final — `thiet_ke\`

| tệp | nội dung |
|---|---|
| `thiet_ke\THIET_KE_FINAL.md` | **bản tổng hợp cuối** (nguồn của Phần III): hệ hằng ngày/tuần/tháng/năm · giữ/dừng/gỡ · F01–F20 · chi phí · cách biết hệ chạy đúng · điều không làm · lịch 2 tuần · 18 câu hỏi · khi nào mở lại · truy vết giám khảo |
| `thiet_ke\tk_toi_gian_van_hanh.md` | bản thiết kế góc nhìn "ít bộ phận chuyển động nhất" — khung được chọn |
| `thiet_ke\tk_trung_thuc_va_quyet_dinh_owner.md` | bản thiết kế góc nhìn "trung thực và phục vụ quyết định của anh" (phần tiền theo nháy, trang nói thật) |
| `thiet_ke\giam_khao_1.md` | giám khảo độc lập 1 — soi độ đúng bằng chứng và tính khả thi (54 phép kiểm `gk1_kiem_chung.py`) |
| `thiet_ke\giam_khao_2.md` | giám khảo độc lập 2 — soi vi phạm luật và quyết định đang hiệu lực (23 phép `giam_khao_2\gk2_02_kiem_bang_chung.py`) |
| `thiet_ke\tkf_01_kiem_final.py` → `tkf_01_out.txt` | 38/38 sự thật nền của bản tổng hợp kiểm lại từ tệp nguồn; [A] đếm bộ phận; [C] toán tiền cược |

### B.4 Tệp bù chỗ sót — `bu\`

| tệp | nội dung |
|---|---|
| `bu\bang_da_thu_bao_nhieu.md` | bảng 15 dòng "đã thử bao nhiêu" (nguồn của Phần 0.1), khử trùng cơ chế × cơ chế học, bậc thang định nghĩa |
| `bu\mau_thuan_so.md` | **24 mâu thuẫn chính + 23 phụ đã giải** — giá trị đúng, vì sao, cách tái lập; bộ quy ước chung; đề xuất rút lại R1–R4 |
| `bu\cau_1_choi_tra_loi.md` | khung trả lời Câu 1 (10 dòng) + 4 ảnh demo `bu\cau_1_anh_*.png` |
| `bu\co_che_bt_swap_v105.md` | cơ chế BT SWAP V10.5 — 124 lần hệ tự đổi số #1 của model (24/04 → 07/09), chấm theo số gốc |
| `bu\bt_swap_03_phu_luc.md` · `bu\bt_swap_04_bang.md` | danh sách 124 lần đổi số · bảng từng model chấm số thay so với số gốc |
| `bu\sau_nap_tien_du_5_ngay.md` | 5 ngày sau khi anh nạp tiền (25 → 29/11): từng miền, từng model, thước tiền |
| `bu\phuong_phap_goc_owner_107_vi_tri.md` | phương pháp gốc MB 27 giải / 107 vị trí — đặc tả, 12 phép gần, mô phỏng ngẫu nhiên, 5 chỗ đặc tả chưa rõ |
| `bu\bang_gia_thuyet_owner_ket_qua.md` | 52 giả thuyết anh tự nêu → đã kiểm ở đâu → kết quả số → ai đúng |
| `bu\n_can_suc_manh_50.md` | bảng n cần 10/08 tính ở sức mạnh 50% — chỗ gốc, số đúng, đề xuất sửa câu RM-21 |
| `bu\v10945_133tr_trich_nhu_that.md` | 13 chỗ trích "−133,3 tr" như thật + đề xuất rút lại đủ bốn phần |
| `bu\trace_cu_04_05_va_token_thang_5.md` | sổ trace cũ 03/04 → 31/05 (bản duy nhất) + token tháng 5 + lỗi câm ≈ 104 ngày |
| `bu\ban_chep_chat_thang_4.md` | 305 lời anh tháng 4 (288 chưa từng trích), 12W/16W, DEC-001 → 020 |
| `bu\loi_owner_transcript_cursor_v10986.md` | 449 lời anh trong bản gom Cursor V10986 (luật / phương pháp / học máy), 79 chủ đề |
| `bu\lotc_09_bang.md` · `bu\lotc_09_chu_de.md` | bảng từng lời và bảng chủ đề của tệp trên |
| `bu\de_xuat_he_final_hop_nhat.md` | bản đề xuất hệ final đầu tiên (trước ba bản thiết kế) — đã được `THIET_KE_FINAL.md` thay |

### B.5 Ba người soát độ đủ — `soat\`

| tệp | nội dung |
|---|---|
| `soat\yeu_cau_owner.md` | đối chiếu 20 ý anh hỏi 29/11 với nguồn đã có — 18/20 đủ hoặc đủ phần lớn; 14 chỗ sót |
| `soat\mau_thuan_va_luat.md` | soát mâu thuẫn số và sai luật đo giữa các tệp — 12 chỗ sót |

### B.6 Tệp của bước biên tập — `bien_tap\` và gốc thư mục

| tệp | nội dung |
|---|---|
| `TONG_KET_TOAN_BO_HE_THONG_20261130.md` | bài này |
| `TOM_TAT_CHO_OWNER_20261130.md` | tóm tắt ~4 trang cho anh (từ cần biết · đã thử bao nhiêu · 14 câu trả lời · hệ final · quyết định · lịch) |
| `bien_tap\bt_00 … bt_07*.md` | các phần mới viết của bài (mở đầu · Phần 0 · II · III · IV · Phụ lục A · B) |
| `bien_tap\bt_ghep.py` → `bien_tap\bt_ghep_out.txt` | script ghép bài: nối 13 chương, áp từng chỗ sửa (mỗi chỗ phải khớp đúng 1 lần), sinh mục lục, kiểm hình thức |
| `tk_01_trich_journal.py` → `tk_01_out.txt` · `tk_03_cho_sot_khong_bu.py` → `tk_03_out.txt` | trích `con_mo` của 13 phụ lục và 26 chỗ sót không có tệp bù từ journal workflow (chỉ đọc) |

*Các thư mục kiểm kê gốc (`scratchpad\tong_ket\` — `lich_su` · `phuong_phap` · `prompt` · `quy_luat` · `model` · `lane_choi` · `tien` · `do_luong` · `hoc_tap` · `tieu_chi` ·
`notion` · `ma_nguon` · `tai_lieu` · `dong_thoi_gian` · `gd01` … `gd10` · phản biện `pb_model` · `pb_lane_tien` · `pb_hoc_tap` · `soat_sot`) là nguồn của 13 phụ lục; phần lớn
số đo trong đó có script tái lập kèm theo (`REPORT_PROVEN`); số chỉ trích lại từ CHANGELOG, báo cáo cũ hay Notion thì **không** có script — tầng `DOC_SAID`.*

---

*Ba lớp nguồn (§62), gọn:* **OWNER_SAID** — 11 lời anh ngày 29/11 ở bảng phần mở đầu (nguyên văn + giờ, `docs/SO_TUONG_TAC_OWNER.md:737-748`) và các lời cũ
trích kèm giờ trong từng chương. **CODE_DID** — bằng chứng lượt cài G2a (đọc lại crontab từ máy chủ, `docs/g2_20261129/g2a_cai_20261129.json`) và các câu về
mã local trong chương (chưa đối chiếu máy chủ, RM-13). **DOC_SAID** — CHANGELOG, sổ quyết định, sổ theo dõi, tài liệu kiểm kê. **Lệch đã thấy:**
`DOC_SAID ≠ CODE_DID` — `CLAUDE.md` §55 "24 phép" vs mã 26 · `CLAUDE.md` §0 "hook sessionStart tự chạy" vs Claude Code chưa có hook · CHANGELOG V10.4
"Does NOT swap numbers" vs BT SWAP 124 lần · CHANGELOG § V11184 "ĐÃ NỐI cổng thăng hạng" vs mã chỉ chụp checkpoint · OD-20260801-B "lane đã nghỉ" vs
`V10679`/`V10680` vẫn chạy trong `.sh`; `OWNER_SAID ≠ CODE_DID` — lời anh 06/08 dùng ít model chỉ thành mã từ 14/09 (trễ 38 ngày) · lời anh 31/05 13:38 «… Cần 1 cơ chế theo dõi cảnh báo ngay chứ
để hệ thống chạy âm thầm , không một cảnh báo nào thì quá nguy hiểm …» — tới nay 0 kênh đẩy cảnh báo; `OWNER_SAID ≠ DOC_SAID` — câu "Cần cơ chế theo dõi
cảnh báo NGAY." ở CHANGELOG § V10647 là chữ agent chép lại · `OD-20260731-A` bỏ câu, thêm chữ · `QD-018` là chữ phương án agent (đề xuất sửa sổ ở cuối Phần IV b). Bước biên tập không đổi mã, DB, crontab hay máy chủ nào; không có code đi trước tài liệu.

TanPhatAI cần làm: (1) khi có phiên được ghi kho — thêm các đề xuất rút lại N1–N17 (Phần IV b) vào `docs/SO_RUT_LAI.json` và gắn ghi chú tại đúng chỗ gốc,
kể cả kho công khai (5 ghi chú FU-480 chờ anh chọn a/b/c); câu chữ RM-21 ở 6 tệp luật và `CLAUDE.md` §0 · §55 · §57.1 chờ anh ký; (2) theo dõi F01 — kiểm sống G2a
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
`CONVERSATION_CONTEXT` theo §57.2, **và chép 13 phụ lục `muc2\` + `bu\` + `thiet_ke\` khỏi vùng tạm** sang kho riêng, đẩy bản đã lọc (không đường dẫn máy,
không điểm yếu bảo mật) lên kho công khai cùng bài (lời anh 29/11 ~13:26 «… Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»);
(5) đề xuất sửa sổ cuối Phần IV (b): `OD-20260731-A.nguyen_van`, ghi chú "chữ phương án" ở `QD-018.nguyen_van`, dòng đính chính giờ 12:39 / 19:18 vào
`SO_TUONG_TAC_OWNER.md`; cấp số hiệu thật qua `_v11044` trước khi công bố.
