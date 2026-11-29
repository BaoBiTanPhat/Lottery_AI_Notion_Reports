# V11218 — Tổng kết TOÀN BỘ hệ thống dự đoán 18/01 → 29/11/2026 + thiết kế hệ thống final (đề xuất) · chỉ đọc

> **Phiên bản:** V11218 (kho riêng `53af714`) · **Ngày:** 29/11/2026 19:18 → 30/11/2026 ~04:30 ICT · **governance_seq:** 532 ·
> **Tầng (RM-12):** số đếm `REPORT_PROVEN` (đo lại trên DB production chỉ đọc, có script) + phần chép tài liệu `DOC_SAID` · hệ final = **ĐỀ XUẤT**, chưa
> thi hành · runtime **không đổi**. **Bài đầy đủ:** `evidence/TONG_KET_TOAN_BO_HE_THONG_20261130.md` (bản đã lọc — bỏ các dòng về vận hành / an toàn máy
> chủ) · tóm tắt 1,5 trang `evidence/TOM_TAT_CHO_OWNER_20261130.md` · thiết kế `evidence/THIET_KE_HE_FINAL_20261130.md`.

## 1. Tóm tắt

- **Đã thử rất nhiều, không thứ gì hơn ngẫu nhiên đo được:** ≈ 386 cách chọn số · ≥ 63 lần đổi prompt · 75 họ luật soi cầu · 63 model · 67 cơ chế học /
  học lại · 97 cơ chế cổng/canh · 85 lane × miền · 135 phép đo có tên. Số chính thức `/du-doan` cả kỳ trúng bạch thủ 33,9% so với nền 34,0% (z −0,10).
- **Model nào chuẩn nhất:** không phát hiện model nào chuẩn hơn chọn ngẫu nhiên — đứng đầu `claude-opus-4-6` 37,1% so với nền 34,1% (z +1,41); so 19
  model thì đẹp cỡ đó chỉ do may với xác suất 0,716. Model trả tiền không phân biệt được với model miễn phí (+0,86 ± 1,47 điểm).
- **Vì sao đo lâu mà không ra:** nguồn kết quả xổ không có quy luật khai thác được (kiểm 7 năm, V11212) và mọi phép đo thiếu sức (thử nghiệm 14–60 ngày cho
  câu hỏi cần ~590–775 ngày mỗi miền). Thêm: 65 số đã phải rút lại vì công bố trước khi kiểm.
- **Tiền:** tiền đặt thật có sổ chỉ 14 ngày (lãi +14,9 tr, chưa được phép kết luận); mọi số khác là **thước giả định**, không phải tiền đã mất. Số «lỗ
  133,3 tr» báo ngày 01/08 đếm sai — đúng −98,95 tr theo thước (đề xuất rút lại N1).
- **Hệ final (đề xuất):** một đường ra số gọn, trang chỉ nói điều đo được, bản tin tháng + kiểm nguồn năm (đã cài 29/11), dừng nốt máy thử nghiệm (G4,
  07/12 — chờ Câu 1), chỉ model miễn phí nếu owner ký (14/12), rồi đóng băng mã. 18 câu owner quyết, 17 đề xuất rút lại mới.
- **Kiểm:** 4 người kiểm đối kháng soát 887 điểm ⇒ 83 lỗi, sửa cả 83; kiểm lại còn 6 lỗi nhẹ ⇒ sửa; máy đối chiếu câu trích 59/59.

## 2. Owner yêu cầu gì (nguyên văn)

Giờ là **giờ máy lúc gửi** (bản chép phiên Claude Code). Sổ tương tác ghi ước ~19:15 / ~19:30 / ~19:40 rồi đính chính nhầm ~19:28 — đã thêm dòng đính chính mới
30/11 (mục 7).

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 29/11 19:18:11 | *«Trong suốt quá trình vận hành hệ thống từ lúc cài đặt đến nay, đã thử bao nhiu phương pháp, prompt, cơ chế, quy luật soi cầu  v.v... tất tần tật , tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v... em cần kiểm tra phân tích cặn kẻ cụ thể chi tiết và viết bài bảng lại thật chi tiết đầu đủ  không bỏ sót điểm này. ⏎ Sau đó phân tích đánh giá và đề xuất điều chỉnh , fix như thế nào phương án gì để ra một hệ thống final cuối cùng đây . Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .»* | YÊU_CẦU | ĐÃ_LÀM — bài đầy đủ + thiết kế |
| 29/11 19:22:46 | *«Một số tiêu chí, cơ chế, học tập retrain mà anh không thể nhớ nổi nữa em cần tìm hiểu thêm , đọc thêm tài liệu notion liên quan , làm sao để rà soát lại toàn bộ từng ngóc nghách , không bỏ sót điểm nào để tổng kết toàn bộ , toàn lực hơn , cấm làm bừa làm cẩu thả nha em . hệ thống đã quá cũ kỹ rất rất nhiều thông tin cần xem xét đó em .»* | YÊU_CẦU | ĐÃ_LÀM — chương 6, 7, 11, 12 (Notion chỉ đọc) |
| 29/11 19:31:49 | *«Còn nữa em sao em lại cứ thụ động vậy em? các luận điệm , các yêu cầu điều chỉnh code fix , test , thử nghiệm, các kế hoạch, lịch mà trước đây anh và em cùng nhau nghiên cứu và xử lý ở từng giai đoạn thực nghiện , chạy thử landtesst cấc thứ nữa em sao em lại bỏ qua chỗ này?»* | YÊU_CẦU + CHIA_SẺ | ĐÃ_LÀM — chương 1 (10 giai đoạn), 8, 10, 13 |

Bối cảnh cùng ngày (đã ghi ở V11212–V11217): 11:28 *«… hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự
đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh»* — trả lời ở chương 9 và Phần 0 câu 11.
Không có lời owner nào khác sau 19:31:49 tới lúc viết bài này.

## 3. Đào bới / phát hiện

Mười ba chương (mỗi chương có bảng «đã thử những gì» đủ mọi nhóm; phụ lục đầy đủ ở kho riêng):

| # | chương | kết luận chính |
|---|---|---|
| 1 | Dòng thời gian 10 giai đoạn | 975 phiên bản có ghi sổ; 384 kế hoạch chỉ 82 đúng hẹn (21%); 329 việc giao/hẹn còn 296 chưa xong; quãng 71 ngày hệ chạy không ai đụng |
| 2 | Phương pháp chọn số | ≈ 386 cách; 280 chuỗi sạch — cách đứng đầu p «may nhất» 0,47–0,49; 10 lớp ghi đè official đều âm/về nền khi đo tiến; phương pháp gốc 107 vị trí của owner chưa từng được kiểm đúng đặc tả |
| 3 | Prompt | ≥ 63 lần đổi, 10 phép có đối chứng, 0 đạt về trúng; ba «thắng lớn» cũ đều do cách đo; prompt hôm nay 50–55 nghìn ký tự, 9–10 cặp câu tự mâu thuẫn |
| 4 | Luật soi cầu | 0/75 họ giữ lợi thế khi đo tiến; bộ luật tuần đang chạy ở MB còn kém nền; 52 giả thuyết owner tự nêu — bảng đối chiếu từng cái |
| 5 | Model | 63 tên; không phát hiện model nào hơn ngẫu nhiên; 58,9% token vào model chưa từng bỏ phiếu; nhánh mã từng tự đổi số #1 của model 124 lần mà tài liệu ghi «không đổi» |
| 6 | Học lại / retrain | 67 cơ chế; chưa đo được học lại làm trúng hơn; AUC là thước sai cho việc chọn số; bộ tối ưu trọng số bị cổng chặn 33/33 mà vẫn chạy; cổng thăng hạng tài liệu ghi «đã nối» nhưng mã chưa nối |
| 7 | Tiêu chí, cơ chế, cổng | 97 cơ chế; 0 cổng làm trúng hơn; 19/97 đã chặn / tự chữa lỗi thật; 0 kênh đẩy cảnh báo tới owner |
| 8 | Lane test và `/choi` | 85 lane × miền, 0 lane có lợi thế đo được; `/choi` +24,35 tr theo thước (z +0,64) — may rủi; bộ chọn tuần chỉ đẹp trong cửa sổ đã dùng để chọn |
| 9 | Tiền và chi phí | sổ cược thật 14 ngày; thước bạch thủ −123,0 tr · lô −94,1 tr; chi phí đo được OpenRouter ≈ 503,71 USD; công agent là khoản tốn lớn nhất còn lại (tính theo token) |
| 10 | Bộ máy đo lường | 135 phép đo có tên, đạt về trúng/tiền 0; 65 mục rút lại; bảng n-cần chuẩn từng chỉ ở sức mạnh 50% |
| 11 | Notion | ≥ 76 trang đã đọc (chỉ đọc); lạc hậu từ 10/09; 16 quyết định chỉ có trên Notion; 4 tiêu chí học tập owner khoá chưa thành máy |
| 12 | Độ phức tạp của hệ | 674 tệp mã trên máy chủ, 510 không ai nạp/gọi; 260 bảng, ~180–200 là đo lường; 14 trang (người chơi cần 2) |
| 13 | Tranh luận, yêu cầu, bài học | 783 câu owner đã trích; owner đúng 91/135 lần có phán; điểm hỏng ở quy trình của agent (thử nghiệm dựng trước khi tính cỡ mẫu cần) |

**Phát hiện mới trong đợt này:** 17 đề xuất rút lại (N1–N17, mục 9) · nhiều chỗ tài liệu nói khác mã (vd cổng thăng hạng V11184, nhánh đổi số 124 lần,
cấu hình thống kê bị bỏ quên vẫn lái prompt) · một việc an toàn vận hành P0 (chi tiết chỉ ở kho riêng) · giờ lời owner trong sổ là giờ ước (mục 7).

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đọc, nhiều tầng, có phản biện:** chín workflow nối tiếp, 99 agent — kiểm kê theo lĩnh vực và theo thời gian (hai cách cắt độc lập), phản biện tính
  lại độc lập, ba người soát độ đủ theo ba góc (câu owner hỏi · mâu thuẫn số và luật đo · nguồn chưa đọc), bù từng chỗ sót, rồi mới viết.
- **Thiết kế bằng ba phương án độc lập + hai giám khảo:** tối giản vận hành · trung thực và phục vụ quyết định của owner · an toàn kỹ thuật. Cả hai giám khảo
  chọn «tối giản vận hành» (57/70 · 58/70); bản final ghép thêm phần trung thực về tiền và các vá an toàn của hai bản kia.
- **Hai tầng đọc:** 13 phụ lục đầy đủ cộng lại ~3,7 MB — quá dài cho người đọc ⇒ bài chính rút mỗi phụ lục thành một chương ~15 KB, phụ lục giữ đủ ở kho riêng.
- **Không ghi sổ rút lại vội:** 17 đề xuất rút lại mới để lại cho FU-482 (hạn 06/12) — đợt V11217 cho thấy lời rút lại viết vội sai 22 → 37 → 21 chỗ.

## 5. Đã làm gì

| giờ (29–30/11) | việc |
|---|---|
| 19:2x → 21:20 | ba đợt kiểm kê chạy song song: 8 lĩnh vực + 3 phản biện · 5 lĩnh vực bổ sung + 1 phản biện · 10 giai đoạn + gộp dòng thời gian |
| 21:06 → 22:49 | viết 13 mục |
| 21:15 → 01:17 | 3 người soát độ đủ → 15 bù chỗ sót (gồm giải 24 mâu thuẫn số) → 3 thiết kế → 2 giám khảo → tổng hợp thiết kế final |
| 23:45 → 01:05 | ghép phần bù + số đã giải mâu thuẫn vào 13 mục |
| 01:00 → 01:31 | rút 13 phụ lục thành 13 chương |
| 01:32 → 03:24 | biên tập → 4 kiểm đối kháng → sửa 83 lỗi → kiểm lại (6 lỗi nhẹ) |
| 03:25 → 04:12 | sửa tay 6 lỗi nhẹ + 6 chỗ chữ theo cổng cửa sổ chọn; đối chiếu máy câu trích 59/59; đính chính giờ lời owner; ghi bốn mặt V11218 + FU-481/482; commit `53af714` |
| 04:1x | bài công khai này + bản lọc trong `evidence/` |

(Song song 22:47–23:20: cài G2a của V11217 — báo cáo riêng `V11217_G2A_PHAN_QUYET_CUOI_DUNG_LICH_20261129`.)

## 6. Cổng kiểm

| cổng / phép kiểm | kết quả |
|---|---|
| 4 kiểm đối kháng (số liệu · nguyên văn · luật đo và tầng · độ đủ) | 236 · 308 · 187 · 156 điểm ⇒ 22 · 13 · 17 · 31 lỗi (2 nặng) ⇒ sửa cả 83, bác 0 |
| kiểm lại sau sửa | 6 lỗi nhẹ còn lại (thiếu nhãn ĐỔI QĐ · tháng ít model · tiêu chí thành máy · «không đổi» thay «không phát hiện» · thiếu cửa sổ · thiếu «tính theo token») ⇒ sửa tay 11 chỗ |
| đối chiếu MÁY câu trích (`_v11217_kiem_trich.py --rong`) | 59/59 câu trong «» có nguyên văn trong cùng một tệp nguồn (4 câu nằm trong bản chép chat, 1 câu trong tệp đặc tả cũ — cần chuẩn hoá Unicode) |
| cổng rút lại `_v11085 --tep` | SẠCH trên bài chính · tóm tắt · bài này |
| cổng cửa sổ chọn `_v11088 --tep` | lần đầu bắt 6 chỗ ⇒ sửa CHỮ cho rõ loại số (cỡ mẫu cần · thước quá trình · cố ý một cửa sổ · dấu đổi theo cửa sổ · định nghĩa) — không đụng cổng ⇒ SẠCH |
| bốn mặt version `_v11062 --kiem` | ĐẠT (seq 532) |
| sổ quyết định `_v10920` | không mục nào TRÔI |
| quét lộ (địa chỉ máy chủ · đường dẫn máy · lệnh ssh · bảng quản trị · email · khoá · vận hành / an toàn máy chủ) | bản lọc `evidence/` bỏ 54 hàng bảng + 55 dòng chỉ-kho-riêng; quét lại: 0 |
| cổng báo cáo `_v10921` ① toàn dải · ② V11218 | chạy sau khi đẩy — kết quả ở `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- **Đợt kiểm kê 1 dừng trước bước tự đề xuất (cố ý):** để bước thiết kế dùng đủ dữ liệu của cả ba đợt, không ra một bản đề xuất thiếu.
- **Phụ lục quá dài (~3,7 MB)** ⇒ phải thêm bước rút chương — tốn thêm ~45 phút.
- **Giờ lời owner sai trong sổ:** dòng đính chính 29/11 ~19:32 của em ghi câu cuối «~19:28» — giờ máy thật 19:31:49 (em suy từ giờ lệnh, không đọc timestamp).
  Đã thêm dòng đính chính mới 30/11 (sổ chỉ thêm) và chèn ghi chú dưới bảng lời owner của báo cáo V11217.
- **Cổng cửa sổ chọn bắt 6 chỗ** trên bài chính — đều là cách viết chưa nói rõ loại số; sửa chữ, không sửa cổng.
- **Chính việc tổng kết tốn ≥ 48,9 triệu token** (chưa tính đợt 1) — gần gấp 5 lần token model dự đoán cả tháng 11. Ghi thẳng vì owner than «quá tốn kém».
- **5 ghi chú rút lại của V11217** vẫn chờ owner quyết FU-480; 17 đề xuất rút lại mới để FU-482.

## 8. Gỡ về

Không áp dụng cho runtime — bản này chỉ đọc, không deploy, không đổi crontab / `/du-doan` / `/choi` / prompt / roster. Tài liệu: hoàn lại commit kho riêng
`53af714` và commit kho công khai của bài này (chỉ thêm tệp mới + ghi chú chèn).

## 9. Theo dõi tiếp

| việc | ai chặn | hạn |
|---|---|---|
| **FU-469** — kiểm sống G2a: 15 log không có dòng mới sau 22:49 29/11 · guard 13/13 · `_v10900` lượt 18:05 không lệch mới | agent | 30/11 sau 22:46 |
| **FU-481** — 18 câu owner quyết (nhóm A câu 1–13; câu 1 · 3 · 7 · 9 · 10 là ĐỔI QĐ) + 9 câu phụ | **owner** | 03/12 |
| **FU-482** — 17 đề xuất rút lại mới N1–N17: ghi sổ + gắn ghi chú tại chỗ gốc, kiểm chéo trước khi ghi | agent (sau FU-480) | 06/12 |
| **FU-480** — 5 ghi chú rút lại V11217 chưa gắn được vào 3 báo cáo công khai cũ | **owner** (câu 8) | 06/12 |
| **FU-477** — bản tin tháng G6 có người đọc trước lượt đầu | agent | 01/12 20:30 |
| G4 (dừng phần còn lại của máy thử nghiệm) · G3b (chỉ model miễn phí) | owner (Câu 1 · câu 14) rồi agent | 07/12 · 14/12 |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | đòi tổng kết TOÀN BỘ từ lúc cài đặt (phương pháp · prompt · cơ chế · luật soi cầu · model · học lại · tiêu chí · Notion · tranh luận · fix · test · thử nghiệm · kế hoạch · lịch · lane test theo giai đoạn) + đề xuất hệ final (19:18:11 · 19:22:46 · 19:31:49) | kho riêng `docs/SO_TUONG_TAC_OWNER.md` (dòng 29/11 + dòng đính chính 30/11) |
| `CODE_DID` | số đo lại trên DB production chỉ đọc bằng script; không đổi runtime | kho riêng `docs/tong_ket_20261129/` (script + đầu ra) |
| `DOC_SAID` | phần chép lại từ CHANGELOG / báo cáo cũ / Notion — ghi rõ trong bài; 17 câu đã công bố bị bác (N1–N17) | `evidence/TONG_KET_TOAN_BO_HE_THONG_20261130.md` Phần IV.b |

**Lệch:** `DOC_SAID` ≠ `CODE_DID` ở nhiều chỗ (cổng thăng hạng V11184 «đã nối» — mã chưa nối · «không đổi số» — nhánh mã đổi 124 lần · `CLAUDE.md` §55 «24
phép» — mã 26 phép …) ⇒ ghi ở bài chính Phần IV, chờ owner duyệt sửa (FU-481). `OWNER_SAID` = việc đã làm (bài tổng kết + thiết kế); thiết kế CHƯA thi hành.

**TanPhatAI cần làm:** ghi nhận bài tổng kết toàn bộ hệ thống V11218 (không model / cách chọn số / prompt / luật / cơ chế học nào hơn ngẫu nhiên đo được; hệ
final là ĐỀ XUẤT, chưa thi hành) — mọi trang Notion còn nói «có lợi thế», «edge thật», «−133,3 tr» phải đọc kèm Phần IV.b (17 đề xuất rút lại mới, FU-482);
theo dõi FU-481 (owner trả lời nhóm A trước 03/12), FU-469 (kiểm sống G2a tối 30/11), FU-480. Code không đi trước tài liệu ở bản này (chỉ đọc); sổ tương tác
có thêm một dòng đính chính giờ (30/11 ~04:00).
