# Hai bài TanPhatAI owner chuyển 07/12/2026 ~11:13 — NGUYÊN VĂN (chép đúng chữ, không sửa)

> **Lớp nguồn (§62):** lời OWNER trong tin này chỉ có một câu: *«Xem và tiến hành xử lý dùm anh»* (07/12/2026 ~11:13, ngay trước lệnh đầu tiên của agent lúc
> 11:14:00). Hai khối dưới đây do **TanPhatAI** viết (agent Notion của owner) — owner dán vào tin. Câu «Owner đồng ý…» trong khối 2 là **TanPhatAI thuật lại**,
> không phải nguyên văn owner; agent coi khối 2 là chỉ thị owner chuyển vì owner kèm lời «tiến hành xử lý». Các liên kết giữ nguyên như owner dán.

---

## Khối 1 — bài phản biện V11300–V11304

Anh, em đã xem [chỉ mục GitHub](http<đường dẫn máy dev>), các báo cáo **V11300–V11304** và hồ sơ quyết định liên quan. Khi em kiểm, chỉ mục mới nhất là **V11304, sinh lúc 08:39 ngày 07/12**; chưa có kết quả hẹn kiểm 18:55 trong chỉ mục đó.

**Đề xuất chốt của em:** anh không cần quyết tất cả theo một gói. Có thể **ưu tiên sửa lỗi số không ổn định Q3**, cho phép **kiểm Q2 trên bản sao**, còn các thay đổi prompt, sản phẩm và model thì tách theo phạm vi bên dưới. Đây là khuyến nghị của em, **chưa phải quyết định thay anh**.

## 1. Các việc anh đang chờ quyết

### Q2 — Có cho học lại 3 model miền Bắc trên bản sao?

**Hiểu đơn giản:** model đang được báo là lúc học dùng dữ liệu miền Trung đến hôm trước, nhưng lúc dự đoán lại dùng thêm miền Trung cùng ngày. Agent muốn kiểm xem sự khác nhau đó ảnh hưởng thế nào.

**Em khuyến nghị: Cho phép kiểm trên bản sao, nhưng chỉ để kiểm phương pháp.**

Điều kiện phải ghi rõ:

- Không ghi đè model, DB hay số chính thức; không tự đem model thử lên hệ đang chạy.
- Chỉ dùng dữ liệu có thật trước thời điểm chốt; đối chiếu đúng thời gian, nguồn, đặc trưng lúc học và lúc dự đoán.
- So hai cách học trên cùng điều kiện và giữ dữ liệu kiểm tra tương lai riêng; báo cả kết quả bất lợi.
- **Muốn áp dụng model mới phải trình anh quyết riêng.**

Theo bản đính chính, model cây MB chỉ lấy **một đặc trưng từ miền Trung ngày D**, không phải toàn bộ MN và MT như báo cáo cũ viết. Dữ liệu nguồn hiện cũng chưa được đối chiếu giá trị với nguồn thứ hai. [Kế hoạch Q2](http<đường dẫn máy dev>)

### Q3 — Cùng dữ liệu nhưng số có thể thay đổi sau khởi động lại

Đây là **lỗi nên ưu tiên sửa**, vì cùng đầu vào và cùng quy tắc thì kết quả cần ổn định. Theo phép thử agent báo cáo, mã cũ đổi phiếu theo thứ tự băm ở **99/180 lượt thử**; bản sửa không đổi trong phép thử đó.

**Em nghiêng về K1b**: khi hai model cùng chọn một số, xét thứ hạng của cả hai; nếu còn hòa thì dùng một quy tắc cố định. Cách này có lý hơn chọn số nhỏ chỉ vì nhỏ, nhưng em nói rõ: **K1b là quy ước xếp hạng, không phải bằng chứng dự đoán trúng hơn**. Nó có thể làm số FINAL của lượt mới khác so với cách cũ.

Nếu anh đồng ý hướng này, chỉ thị nên là:

> Duyệt **nguyên tắc sửa Q3 theo K1b**, không hồi tố số đã chốt; agent đối chiếu lại đúng phiên bản đang chạy, kiểm các ca biên, lập phiếu cài và rollback theo cửa sổ được phép. Báo riêng “đã cài” và “đã chạy tự nhiên đủ ba miền”.
> 

**Chưa nên để agent tự cài trước khi anh xác nhận lựa chọn.** [Hồ sơ K1/K1b](http<đường dẫn máy dev>)

### Q10 — Hai lựa chọn cho cược phụ

Hiện trạng theo hồ sơ:

- **3 càng:** một số, gắn với bạch thủ.
- **Xiên 2:** một cặp.
- **Xiên 3:** một bộ ba nếu qua điều kiện.

Các phương án A/B là **thêm số hoặc thêm bộ xiên**, không chỉ là sửa giao diện; C là thêm một cách hiển thị/chấm 3 càng khác. [Hồ sơ Q10](http<đường dẫn máy dev>)

**Em khuyến nghị tạm giữ như hiện tại**, chưa tự thêm số hay thêm cách chấm. Yêu cầu agent trình một ảnh ngắn có ví dụ cụ thể cho từng phương án: số nào xuất hiện, cách dò ra sao, chi phí nếu chơi cả hai và khác hiện tại thế nào. Sau đó anh chọn theo nhu cầu sử dụng; không lấy số trúng của vài ngày làm lý do chọn.

### Q11 — Gói 15 việc “không đổi số”

**Không nên duyệt cả gói bằng một câu.** Trong hồ sơ có:

- **2 mục có thể đổi tính toán ở ca đặc biệt**: guard và watchdog tạo bù.
- **1 mục liên quan quyền sửa cấu hình**.
- Các mục hiển thị, dữ liệu/vết và nhật ký; phần `/choi` anh đã duyệt rồi.

**Em khuyến nghị:** cho agent xử lý những mục **thật sự chỉ sửa vết, nhãn, nhật ký** sau khi chứng minh không ảnh hưởng số, chấm hoặc quyền. Hai mục có thể đổi tính toán và mục khóa quyền phải trình riêng kèm ca lỗi, tác động và rollback. Mục thay giao diện chưa duyệt thì gửi ảnh trước.

### Q12 — Sửa prompt AI thuần ngữ cảnh

**Đây là việc cần làm để hệ thống đúng yêu cầu của anh**, nhưng không nên duyệt nguyên nhóm chỉ vì được gọi là “sửa chữ”: đổi câu lệnh vẫn có thể đổi cách AI trả lời và phiếu đi vào FINAL.

**Em đề xuất duyệt nguyên tắc:** sửa prompt theo A-10, đối chiếu từng mục với quyết định đã có; giữ dữ kiện/quy luật có nguồn, đúng miền–thứ–đài–độ trễ–cutoff, không nhồi bộ số hay xếp hạng trá hình. Agent phải trình:

1. Câu **trước → sau** và dữ kiện thêm/bớt;
2. Có ảnh hưởng đầu ra AI, bộ đọc hay trọng số không;
3. Căn cứ quyết định của anh và điểm nào còn mâu thuẫn;
4. Kiểm prompt thật sau thay đổi, kể cả phần gửi thêm theo từng hãng.

Đặc biệt **không tự bỏ** các khối anh đã giữ theo QD-094; chỗ A-10 và QD-094 có thể khác nhau thì trình anh quyết. Không quy chú thích “Owner có G5” là lời anh khi chưa tìm được nguồn. [Q12 bản 2](http<đường dẫn máy dev>)

### B/C — Đổi AI hay sửa phương pháp ML?

- **B — đổi model AI:** em khuyến nghị **chưa đổi đội chính thức** chỉ vì model mới mạnh hơn. Nếu muốn khảo sát chất lượng đọc dữ liệu, tính toán và tuân thủ yêu cầu thì agent trình kế hoạch so sánh chạy bóng riêng, có phép đo và giới hạn rõ; chưa tự đổi model.
- **C — sửa ML:** em khuyến nghị **kiểm nguyên nhân trước, chưa duyệt gộp cả hai sửa**. Việc LSTM thường trùng đuôi ĐB miền Trung đáng điều tra; còn dành 20% dữ liệu mới để kiểm định không tự nó là lỗi. Q2 ở trên là bước kiểm an toàn để có thêm căn cứ.

## 2. Kiểm soát các báo cáo sáng nay

**Có tiến triển, nhưng cần đọc đúng phạm vi:**

- [V11301](http<đường dẫn máy dev>) báo **FU-532 và FU-528 đã cài**, FU-526 đã nghiệm thu. Em đính chính thông tin trước của em: khi em xem V11299 thì FU-532 chưa cài; **nay báo cáo mới ghi đã cài**.
- [V11303](http<đường dẫn máy dev>) báo FU-532 trước xổ hiện chờ, bằng tệp đang phục vụ và dữ liệu thật phát lại. **Chưa đủ chứng minh trường hợp có một phần kết quả nhưng chưa verify.** Em vẫn yêu cầu kiểm ca thiếu đài, đủ kết quả nhưng chưa verify và lỗi API; trước verify không hiện ✓/✗.
- **FU-454:** báo 11/11 đạt lúc 08:10. Tuy nhiên trong chính chi tiết report có dòng nói dữ kiện tuần hiện tại tạo lúc **15:43 cùng ngày**. Em chưa kết luận lỗi, nhưng cần agent đối chiếu nhật ký gốc, ngày giờ và múi giờ: không nên bỏ qua một dấu thời gian có vẻ nằm sau lượt kiểm.
- **FU-441:** 101/101 là kết quả tốt trong phạm vi hook và ca thử được báo cáo, **không chứng minh mọi đường cài lên máy chủ đều bị chặn**. Cần kiểm thêm đường ngoài hook, quyền dùng chế độ khẩn và nhật ký override.
- **Q7:** tắt KW không đổi FINAL ở 2 lượt MN đã đo; tắt nóng/lạnh làm đổi FINAL 2/4 lượt. Các số nhỏ này cho biết **mức thay đổi**, chưa nói lớp nào có ích hay vô ích. Không tự gỡ chỉ vì kết quả ít thay đổi. [V11302](http<đường dẫn máy dev>)

## 3. Chỉ thị gọn em đề xuất cho agent

> Tiếp tục kiểm sống FU-532/FU-528 sau xổ; riêng FU-532 kiểm cả trạng thái kết quả từng phần và **chưa verify**, không chỉ kiểm trước/sau xổ thông thường. Làm rõ dấu giờ 15:43 trong kết quả FU-454 lúc 08:10 và phạm vi bảo vệ thực tế của FU-441.
> 
> 
> Chuẩn bị Q3 theo K1b để anh duyệt riêng; chuẩn bị Q2 chạy trên bản sao với điều kiện cách ly và chống rò dữ liệu. Q10 trình ảnh và ví dụ; Q11 tách từng nhóm theo tác động; Q12 trình từng mục theo A-10 và các quyết định Owner. B/C chỉ lập phương án kiểm, không tự đổi model.
> 
> Giữ nguyên quyết định và số đã chốt; không tự gỡ lớp có thể có giá trị khi chưa đủ bằng chứng. **P&L là công cụ trực quan cho anh, không phải thước đo hay gate quyết định.**
> 

Em đã cập nhật trạng thái báo cáo vào [Current Control](http<đường dẫn máy dev>). Em **chưa gửi chỉ thị trực tiếp cho agent, chưa quyết thay anh, chưa kiểm độc lập DB/máy chủ và không sửa mã hay triển khai**.

---

## Khối 2 — «CHỈ THỊ — XỬ LÝ TỪNG BƯỚC ĐẾN FINAL»

Dạ được anh. Em đã ghi nhận ý kiến anh vào [00 · Current Control](http<đường dẫn máy dev>), phân biệt việc được làm ngay với việc cần trình riêng.

Dưới đây là **chỉ thị để chuyển cho agent code**. Em chưa có kênh gửi trực tiếp cho agent, nên anh vui lòng chuyển nguyên văn phần trong khung:

---

# CHỈ THỊ — XỬ LÝ TỪNG BƯỚC ĐẾN FINAL

**Căn cứ:** Owner đồng ý với các khuyến nghị đã trình sau V11304: xử lý thận trọng, chính xác, từng việc; vấn đề phát hiện và xác minh được thì tiến hành trong phạm vi quyền và gate hiện hành.

## 1. Nguyên tắc chung

- Tài liệu và quyết định Owner là nguồn yêu cầu; code và runtime là đối tượng kiểm tra. Khi lệch phải báo rõ, không tự sửa yêu cầu cho khớp code.
- Không mặc định gỡ một lớp chỉ vì phức tạp hoặc chưa thấy lợi ích. Nêu chức năng, giá trị có thể mất, bằng chứng, tác động và rollback.
- Phân biệt **đã chuẩn bị → đã kiểm trên bản sao → đã cài → đã chạy tự nhiên → đã nghiệm thu**. Không dùng báo cáo thay bằng chứng runtime.
- Không tự mở rộng phạm vi được duyệt. Nếu một việc có thể đổi số, cách chấm, quyền, dữ liệu chính thức hoặc hành vi ngoài phương án đã trình mà chưa rõ quyền, dừng **phần đó** và báo Owner; các việc độc lập vẫn tiếp tục.
- Không đặt P&L làm thước đo hay gate. `/pnl-tracker` là công cụ trực quan lời/lỗ các lượt chơi thật của Owner; P&L mô phỏng phải gắn nhãn riêng.

## 2. Xử lý ngay các vấn đề đã phát hiện

### FU-532 — dấu trúng/trượt trước verify

Owner đã duyệt giao diện. V11301 báo đã cài; V11303 báo kiểm trước xổ đạt.

- Kiểm điều kiện thực tế để hiện ✓/✗. **Có kết quả của một đài không tự chứng minh đã verify đầy đủ.**
- Thử ba miền: chưa xổ; kết quả mới về một phần; đủ kết quả nhưng chưa verify; verify xong trúng/trượt; dữ liệu thiếu, API lỗi; chuyển ngày.
- Trước khi xác minh hoặc khi không xác định được trạng thái: hiện **chờ/không xác định**, không hiện trúng hay trượt.
- Kiểm sống sau xổ FU-532 và FU-528; báo bằng chứng thực tế. Nếu cần mở rộng API hoặc thay thiết kế ngoài phạm vi đã duyệt, trình rõ trước khi thực hiện.

### FU-454 và FU-441

- Đối chiếu nhật ký gốc FU-454: vì sao báo cáo lượt **08:10 ngày 07/12** có chi tiết dữ kiện tạo lúc **15:43 cùng ngày**. Kiểm timestamp, múi giờ, nguồn và phép kiểm; sửa nếu xác minh được lỗi, không suy đoán.
- Kiểm FU-441 ngoài các ca đã thử: đường cài không qua hook/matcher, quyền dùng override khẩn và nhật ký override. Báo rõ phạm vi bảo vệ; không gọi đó là cổng toàn máy chủ nếu chưa chứng minh.

## 3. Quyết định và phạm vi thực hiện các Q

### Q3 — đồng ý nguyên tắc K1b

Owner đồng ý khuyến nghị **sửa tính không ổn định bằng K1b**, theo đúng phạm vi đã trình:

- Đối chiếu lại bản/hash đang chạy, quyết định và quyền triển khai hiện hành.
- Kiểm hai hàm thật, ca hòa, số `00`, trùng/rỗng và các ca biên; chứng minh cùng đầu vào cho cùng kết quả.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.
- K1b là quy tắc xếp hạng ổn định, **không tuyên bố trúng hơn**. Nếu phát hiện thay đổi vượt phạm vi K1b đã trình, dừng và báo.

### Q2 — cho phép kiểm học lại trên bản sao

Cho phép kiểm ba model MB trên **bản sao cách ly**, không thay model, DB hoặc output production.

- So phương án đang học với phương án dùng dữ liệu MT đúng thời điểm, cùng điều kiện và seed; kiểm provenance, cutoff và chống rò dữ liệu.
- Giữ dữ liệu kiểm tra tương lai riêng; báo cả kết quả bất lợi, giới hạn và tài nguyên sử dụng.
- Đối chiếu dữ liệu MT với nguồn khác nếu có quyền và phương án phù hợp; không tự khẳng định dữ liệu đã đúng chỉ vì đủ dòng.
- **Không tự cutover model mới**; muốn dùng chính thức phải trình riêng.

### Q10 — tạm giữ hiện trạng

Chưa thêm 3 càng thứ hai, bộ xiên thứ hai hoặc cách chấm mới. Trình ảnh ngắn và ví dụ từng phương án: số được thêm, cách dò, thay đổi bundle và chi phí nếu chơi cả hai. Không suy việc duyệt `/choi` là duyệt Q10.

### Q11 — tách từng loại

- Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.
- Hai mục có thể đổi tính toán ở ca đặc biệt và mục thay quyền cấu hình: trình riêng ca ảnh hưởng, kiểm thử và rollback.
- Giao diện mới ngoài phần đã duyệt: trình ảnh trước. Không duyệt cả 15 mục chỉ bằng nhãn “không đổi số”.

### Q12 — sửa prompt đúng yêu cầu, duyệt theo tác động

Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.

- Mỗi mục ghi trước → sau, dữ kiện thêm/bớt, tác động đến AI/bộ đọc/phiếu, quyết định liên quan và phép kiểm.
- Giữ các nội dung Owner đã quyết giữ; nơi A-10 và QD-094 hoặc quyết định khác có thể xung đột thì trình rõ.
- Phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng. Mục có thể đổi hành vi dự đoán hoặc vượt phạm vi duyệt phải trình trước khi cài.
- Không gán chú thích G5 là lời Owner khi chưa truy được nguồn.

### B/C và Q1–Q7

Chưa đổi đội AI chính thức, chưa gộp duyệt hai thay đổi ML. Tiếp tục audit LSTM, phần dữ liệu dùng để học/kiểm định, lineage và tác động từng lớp. Q7/Q6 tiếp tục đo theo kế hoạch; **số lượt thay đổi không tự chứng minh có lợi hay vô ích**.

## 4. Bàn giao

Báo một bảng ngắn gồm: **việc → đã làm/chưa làm → bằng chứng và phạm vi → tác động/rollback → việc cần Owner quyết**. Gắn link report công khai đã qua public-safe; không công bố bí mật hoặc thông tin hạ tầng nhạy cảm. Chưa hứa ngày FINAL khi điều kiện và lịch bảo trì chưa được xác nhận.

---

Em sẽ tiếp tục phản biện các báo cáo tiếp theo theo đúng chỉ thị này, anh nhé.
