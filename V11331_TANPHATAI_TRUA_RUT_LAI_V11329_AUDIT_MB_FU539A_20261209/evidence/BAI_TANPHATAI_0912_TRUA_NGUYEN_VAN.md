# Bài TanPhatAI owner chuyển 09/12/2026 ~12:00 — NGUYÊN VĂN (chép đúng chữ, không sửa; một dòng «[ghi chú của agent]» chèn trước mục 2 cho cổng cửa sổ chọn)

> **Lớp nguồn (§62):** lời OWNER trong tin này chỉ có một câu: *«Xem dùm anh»* (09/12/2026 ~12:00). Khối dưới đây do **TanPhatAI** viết (agent Notion
> của owner) — owner dán vào tin. Giống tin 08/12 ~14:05 (*«Xem dùm a»*): owner chỉ nói «xem dùm», và bài tự ghi *«Em chưa gửi chỉ thị cho agent code,
> chưa sửa code hay DB, và chưa ghi thay anh bất kỳ quyết định duyệt nào»* ⇒ agent **KHÔNG** mở mã QD mới, **KHÔNG** coi khối «Chỉ thị đề xuất cho agent
> code» là chỉ thị owner. Agent làm phần nằm trong quyền đã có (QD-100 + lời owner 06/12 ~23:55 «các mục còn lại em tự xử lý được cũng tiến hành luôn»):
> rút lại câu sai của chính agent (PRJ-RETRACTION-001), hồ sơ, đo chỉ đọc, chạy thử trên bản chép. Mọi việc đổi máy chủ / dữ liệu chính thức vẫn chờ owner
> duyệt + phiếu cài.

---

Anh, em đã đối chiếu [V11325–V11329](http<đường dẫn máy dev>) và đọc thêm hồ sơ chi tiết của FU-539, FU-540. Chỉ mục khi em kiểm tra đang dừng ở **V11329, 19:25 ngày 08/12**.

**Kết luận của em:** có tiến triển thật về kiểm soát kỹ thuật, nhưng **chưa nên chốt FINAL**. Đặc biệt, em chưa đồng ý với hai câu trong V11329: “đường MB không có lỗi riêng” và “không cách chọn số nào đổi được kỳ vọng −2%”. Cả hai nói rộng hơn phạm vi kiểm.

Em chưa trực tiếp kiểm VPS/DB, nên các trạng thái chạy và cài dưới đây là **theo report**, không phải em tự xác minh production.

## 1. Những việc đã tiến triển

- **Q3/FU-530:** [V11326](http<đường dẫn máy dev>) báo bản sửa thứ tự hòa đã chạy tự nhiên đạt ở ba miền. Đóng mục này **trong phạm vi kiểm đó** là hợp lý; không có nghĩa bản sửa làm tăng tỷ lệ trúng.
- **Q11 đợt 1:** report báo đã kiểm đủ ba miền. Riêng nhánh ghi đè **FU-429 chưa gặp lượt thật**, phải tiếp tục theo dõi.
- **Đợt cài 18:52:** [V11328](http<đường dẫn máy dev>) báo kiểm sau cài đạt. Nhưng đợt 2 và phép C27 **còn chờ lượt tự nhiên ngày 09/12**. Chưa nên gộp “đã cài” thành “đã nghiệm thu chạy thật”.

## 2. Miền Bắc: chưa thấy bằng chứng bất thường không có nghĩa đã hết lỗi

> *[ghi chú của agent, chèn khi lưu — KHÔNG phải chữ TanPhatAI] PRJ-SELECTION-WINDOW: các số trong mục này trích từ V11329; đủ bộ cửa sổ (7 ngày · từ 25/11 · từng
> tháng · 130 ngày) ở `REPORT_V11329.md` mục 3; «11,4%» là xác suất của một chuỗi tại một thời điểm.*

Chuỗi bạch thủ MB trượt 8 ngày là điều đáng kiểm. Xác suất **11,4%** trong report là kết quả dưới giả định chọn ngẫu nhiên, cho chuỗi kết thúc tại thời điểm đang xét. Nó giúp thấy chuỗi này *có thể xảy ra do dao động*; nó **không chứng minh nguyên nhân thực tế là may rủi**.

Cũng vậy, khi chưa thấy chênh lệch có ý nghĩa, kết luận đúng là **chưa có bằng chứng đủ mạnh về lợi thế**, không phải đã chứng minh mọi phương pháp đều như nhau. Mức −2% phụ thuộc các giả định về xác suất, giá và cách trả thưởng; không nên nói như một định luật đã được kiểm chứng tuyệt đối.

Quan trọng hơn, vẫn có những điểm riêng của đường MB cần kiểm:

- LSTM MB bị báo là thường bám đuôi ĐB miền Trung do hệ số cộng cố định.
- Ngày 19/11, kết quả MT trong DB bị nghi sai xuất hiện trước lượt MB; **chưa chứng minh** nó có làm MB chọn 83 hay không.
- Phiếu AI MB còn đi qua các lớp điều chỉnh strength và guard. Q7 cũng cho thấy tắt nóng/lạnh có thể làm đổi một số thẻ FINAL MB.

**Khuyến nghị:** chưa đổi model hoặc gỡ lớp chỉ vì MB đang trượt; nhưng cũng không đóng audit MB bằng câu “không có lỗi”. Yêu cầu agent dựng lại đường MB, truy nguồn và kiểm từng điểm trên bản sao. Nếu dữ liệu đủ, phát lại 19/11 với hai đầu vào cũ/đúng và ghi rõ đó là **phản thực tế**, không sửa lịch sử.

### Về tiền trong V11329

Em lưu ý đúng ý anh đã dặn: **`/pnl-tracker` là sổ anh nhập các lượt chơi thật để xem trực quan, không phải thước đo hay gate đánh giá hệ thống.**

Bảng V11329 dùng giả định **50 điểm/số/đài** để tính từ số và kết quả trong DB. Vì vậy các con số trong bảng đó **không được gọi là lời/lỗ thực tế của anh** nếu chưa đối chiếu được các lượt anh thực sự chơi. Ngoài ra, khoảng 130 ngày không có đủ 130 lượt `/choi`: mẫu MN/MT/MB lần lượt là **111/117/118 ngày**. Nên kiểm lý do thiếu trước khi so sánh. [Nguồn phép tính](http<đường dẫn máy dev>)

## 3. FU-539: nên sửa dữ liệu sai, nhưng chưa duyệt phiếu hiện tại

Em nghiêng về **sửa đúng năm kết quả và có đối soát cảnh báo D-1**, vì dữ liệu đầu vào sai có thể ảnh hưởng những lần đọc sau. Tuy nhiên có hai điều cần agent xử lý trước khi anh duyệt sửa DB:

1. **Ba nguồn hiện là trang tổng hợp**, có thể cùng lấy từ một nguồn gốc; chưa phải ba xác nhận độc lập từ đơn vị xổ số. Cần lưu chứng cứ từng ngày–đài–giải và đối chiếu công bố gốc nếu tiếp cận được; nếu không thì ghi rõ giới hạn.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

Hồ sơ cũng ghi **27 ô bản sao kết quả** trong sáu bảng và **11 dòng shadow có thể bị ảnh hưởng**. Do đó “FINAL và `/choi` không đổi trong năm ngày đã rà” không đồng nghĩa “toàn hệ thống không bị ảnh hưởng”. [Hồ sơ FU-539](http<đường dẫn máy dev>)

**Đề xuất chia quyết định:**

- **539a:** cho agent hoàn thiện hồ sơ, thử sửa/gỡ trên bản sao, trình phiếu riêng; **chưa ghi DB thật**.
- **539b:** chuẩn bị đối soát D-1 **chỉ cảnh báo**, thiếu nguồn hoặc nguồn bất đồng thì ghi “chưa xác minh”, không tự sửa.
- **539c:** cào lần hai là việc riêng, chưa gộp vào hai mục trên.

## 4. Các lựa chọn khác: em đề xuất như sau

| Việc | Giải thích và khuyến nghị |
| --- | --- |
| **FU-540 — xiên 2 ngày ghi đè** | Đây là lựa chọn sản phẩm: giữ cặp theo hạng 1–2 như hiện tại, hay bắt cặp có bạch thủ mới. Ví dụ lịch sử 07/08: giữ **60–93** hoặc theo BT là **13–60**. Báo cáo phát lại 19 ngày, đổi cặp 8 ngày nhưng không đổi trạng thái; **mẫu này không chứng minh cách nào tốt hơn**. Tạm giữ hiện trạng, trình anh hai lựa chọn rõ ràng; không cần lấy FU-183 làm lý do phải chờ, vì RL-114 đã rút lý do đó. |
| **Q12 — prompt** | Không duyệt trọn gói. Sửa thiếu sót theo A-10 nhưng giữ các điều kiện ngữ cảnh có giá trị, đúng nguồn/cutoff. Với A1 và D4, con số **20–43/96** là kịch bản giả lập đổi đồng loạt nhãn/strength, **không phải số lượt chắc chắn sẽ đổi sau sửa prompt**. Yêu cầu trước–sau từng mục, kiểm parser/guard, thử trên bản sao hoặc chạy bóng theo đúng quyền trước khi cài. |
| **Q7/FU-524 — Knowledge Weights** | Ba lượt KW áp lệch mà tắt không đổi đều là **MN 06–08/12**, chưa đủ kết luận KW vô ích. Không tự gỡ vì mẫu nhỏ; tiếp tục kiểm nguồn dữ liệu, cơ chế và tác động từng lớp trước khi trình anh chọn. |
| **FU-523/FU-500** | Tiếp tục chờ anh duyệt các khung giao diện và phạm vi khóa. Ô chỉ xem trên UI **không tự chứng minh API đã bị khóa**. |

Q10, Q11 các mục có thể đổi tính toán/quyền/giao diện, B/C và FU-533 vẫn cần được trình riêng theo phạm vi đã nêu; em không suy anh đã duyệt chúng từ yêu cầu xem báo cáo này.

## 5. Chỉ thị đề xuất cho agent code

Anh có thể chuyển nguyên khối này cho agent:

> **Tiếp tục theo dõi V11328:** báo riêng kết quả chạy tự nhiên Q11 đợt 2 và C27; nhánh FU-429 vẫn mở cho tới khi có bằng chứng phù hợp. Không tuyên bố FINAL hay hẹn ngày FINAL từ trạng thái đã cài.
> 
> 
> **FU-539:** hoàn thiện chứng cứ năm dòng; đối chiếu nguồn gốc nếu có; kiểm tác động tới ID, giờ ghi, khóa liên quan, trigger, bảng sao chép/shadow và các nơi đọc. Thử sửa/gỡ trên bản sao, có ảnh trước đầy đủ và sổ đính chính. Trình riêng phiếu sửa DB và thiết kế D-1 chỉ cảnh báo; chưa tự ghi production hoặc hồi tố FINAL.
> 
> **MB:** audit đầu-cuối dữ liệu MT → model/prompt → guard/strength → combo → FINAL; kiểm riêng ca 19/11 nếu tái lập được. Báo điều đã chứng minh, chưa chứng minh và giới hạn. Không kết luận “MB không có lỗi” chỉ từ các phép đã chạy; không tự bỏ lớp có thể hữu ích.
> 
> **Q12/Q7:** giữ prompt thuần ngữ cảnh đúng A-10; trình từng thay đổi trước–sau, tác động và phép kiểm. Ghi rõ số Q12 là kịch bản giả lập; 0/3 KW là ba lượt MN. Không tự duyệt hoặc cài thay đổi làm đổi số.
> 
> **Đính chính cách báo cáo:** phân biệt số dự đoán/kết quả thật với tiền tính theo giả định. `/pnl-tracker` là công cụ trực quan cho các lượt anh nhập, không dùng P&L làm thước hoặc gate. Không kết luận phổ quát từ phép kiểm chưa đủ.
> 
> **FU-538/FU-540:** trình ảnh và phương án sổ đính chính riêng; trình hai cách ghép xiên 2 bằng ví dụ, ghi RL-114. Giữ hiện trạng cho đến khi có quyết định đúng phạm vi.
> 

Em đã cập nhật phần đối chiếu mới ở [00 · CURRENT CONTROL](http<đường dẫn máy dev>), giữ các mốc cũ làm lịch sử. **Em chưa gửi chỉ thị cho agent code, chưa sửa code hay DB, và chưa ghi thay anh bất kỳ quyết định duyệt nào.**
