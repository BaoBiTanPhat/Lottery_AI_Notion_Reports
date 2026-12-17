# Bài owner chuyển 17/12/2026 19:16:44 (giờ VN) — NGUYÊN VĂN

> Giờ lấy từ bản chép phiên Claude Code (2026-12-17T12:16:44Z = 19:16:44 giờ VN); lệnh đầu tiên sau tin in giờ máy `Thu Dec 17 19:18:19`. Dòng đầu «xEM TIẾP DÙM ANH» là lời owner gõ
> (giữ nguyên chữ hoa/thường); phần còn lại là HAI bài dán nguyên khối (chữ của TanPhatAI, owner chuyển kèm). Cả hai bài đều ghi TanPhatAI chưa gửi chỉ thị trực
> tiếp, chưa sửa Notion/mã/dữ liệu, và số máy chủ trong bài là «theo báo cáo», TanPhatAI không tự kiểm runtime.

---

xEM TIẾP DÙM ANH

---

## Bài dán thứ nhất

Dạ có anh. Em đã kiểm tra chỉ mục và các báo cáo webapp **V11376–V11380**. Chỉ mục công khai em đọc được cập nhật đến **13:16 ngày 16/12, bản V11380**; có thể có việc phát sinh sau mốc này chưa nằm trong đó.

**Nhận xét chung:** hệ thống có tiến bộ trong việc phát hiện và thử lỗi, nhưng còn **hai rủi ro kỹ thuật đáng ưu tiên trước khi chốt FINAL**: an toàn khi học lại model và dữ liệu xổ bị ghi đè khi nhiều tác vụ chạy cùng lúc. Các bản sửa đang được thử, chưa nên hiểu là đã cài.

## 1. Ưu tiên cao: học lại hàng tuần phải an toàn

Em đồng ý giữ định hướng **học lại hàng tuần** của anh. Nhưng cần phân biệt:

- *Học lại an toàn:* model mới hỏng thì không làm hỏng bộ đang phục vụ.
- *Học đúng và đánh giá đúng:* tập học, tập kiểm định và dữ liệu đầu vào không bị lẫn.

Theo [V11376](http<đường dẫn máy dev>), khi giả lập học hỏng trên bản sao, bộ model có thể bị trộn cũ–mới; bộ đếm báo sai số model lỗi. [V11379](http<đường dẫn máy dev>) đã thử học trong vùng riêng, kiểm đủ model rồi mới thay; **72/72 phép thử được báo đạt**, nhưng vẫn còn khe thay từng tệp: nếu dừng giữa chừng, có lúc bộ phục vụ bị trộn.

**Em đề xuất:** tiếp tục hoàn thiện phương án vùng riêng, đặc biệt kiểm cách bảo đảm lúc chuyển bộ không có lượt dự đoán đọc phải bộ trộn; thử phục hồi, thiếu tệp, khóa đồng thời và thông báo lỗi. Sau đó trình anh **một phiếu riêng**, chưa cài ngay.

Song song, cần rà nghi vấn Hermes H0018 về **tập test LSTM vừa dùng chọn checkpoint vừa báo AUC, chuẩn hóa có thể bao gồm test**. Audit cũ V11306 cũng từng nêu vấn đề này, nhưng chưa xác minh đủ toàn bộ phiên bản và runtime hiện tại. **Chống hỏng model không đồng nghĩa đã sửa được cách kiểm định.**

## 2. Ưu tiên cao: dữ liệu xổ có thể bị ghi đè sau khi đã dò

[V11380](http<đường dẫn máy dev>) thử trên bản sao cho thấy:

- Khóa trong bộ nhớ **không bảo vệ được giữa nhiều tiến trình**.
- Trong các ca giả lập ghi tay hoặc gọi API sau khi dò, dữ liệu kết quả có thể bị đổi, khiến dữ liệu và trạng thái chấm không còn khớp.
- Phương án **K1-DB** giảm các ca nặng về 0 trong bộ thử, nhưng **chưa cài**; nó đổi quy tắc ghi, có hai đường SQL trực tiếp chưa được phủ, và vẫn còn các ca nhẹ.

**Em không khuyến nghị duyệt cài ngay chỉ dựa vào 0 ca nặng.** Cho agent thử thêm phương án phạm vi hẹp, kiểm cả hai đường ghi thẳng SQL, API thật, DB bị khóa, quy trình sửa kết quả có chủ ý, nhật ký trước–sau và rollback. Đặc biệt, “ghi trước thắng” không được biến kết quả cào sai đầu tiên thành dữ liệu không thể đính chính.

Điểm tích cực: [V11378](http<đường dẫn máy dev>) báo một ngày chạy tự nhiên không đổi số đã chốt. Tuy nhiên hôm đó **không thiếu đài**, nên nhánh bổ sung đài thiếu thật vẫn chưa được chứng minh trên lượt tự nhiên.

## 3. Prompt và vận hành: còn việc cần làm rõ

- **Prompt:** [V11379](http<đường dẫn máy dev>) báo còn khối kết quả ngày trước chỉ in tối đa 3 đài và phần điều kiện nguồn giải còn thiếu. G5 đang có trong prompt, nhưng **chưa tìm được nguyên văn anh quyết**. Nên giữ nguyên hiện trạng trong lúc truy nguyên, trình từng thay đổi và tác động; không tự xóa điều kiện có giá trị.
- **Model hỏng và MB watchdog:** V11376 báo watchdog có nhánh không sửa được bundle MB thiếu, và một model hỏng có thể ảnh hưởng đường chọn số. Cần thử riêng trên bản sao và trình cách xử lý; không tự bỏ model khỏi đội.
- **FU-496:** ảnh anh **đã duyệt**, không cần hỏi duyệt lại. Chỉ còn đối chiếu 7 dòng trên trang thật với ảnh anh duyệt và báo điểm nào chưa khớp.
- **Tài liệu Notion:** trang [Current Control](http<đường dẫn máy dev>) hiện vẫn ghi đối chiếu webapp đến V11331. Nên bổ sung một bảng ngắn dẫn báo cáo mới, phân biệt **đã cài / đã kiểm thật / mới thử bản sao / chờ quyết**, tránh để tài liệu cũ dẫn sai hướng.

## Chỉ thị đề xuất cho agent code

> 
> 
> 1. Giữ lịch học lại hằng tuần; tiếp tục thử vùng riêng và chuyển bộ model an toàn, kèm phục hồi và cảnh báo. Rà riêng phương pháp LSTM train/validation/test theo H0018; chưa đổi model production.
> 2. FU-539: thử tiếp khóa giao dịch và biến thể hẹp, bao gồm ghi thẳng SQL, API, DB khóa, sửa có chủ ý và rollback. Không sửa ngược FINAL; trình so sánh trước khi cài.
> 3. Kiểm MB watchdog và chính sách khi thiếu model; báo rõ hành vi hiện tại, tác động và phương án, chưa tự thay chính sách.
> 4. Rà prompt từng mục theo yêu cầu anh đã giữ; không quy quyết định G5 cho anh khi chưa có nguồn, không tự sửa prompt.
> 5. Đối chiếu FU-496 với ảnh đã duyệt. Tất cả bàn giao tách rõ bằng chứng từ bản sao và lượt chạy thật; không tuyên bố FINAL khi còn các điểm chưa được kiểm.

**Anh chưa cần quyết K1-DB hay bộ model ngay lúc này**; theo em nên yêu cầu agent hoàn tất các kiểm tra trên và trình phiếu ngắn, dễ chọn trước. Em chưa gửi chỉ thị trực tiếp, chưa sửa Notion, code hay dữ liệu; các kết quả máy chủ ở trên là **theo báo cáo**, không phải em kiểm runtime độc lập.

---

## Bài dán thứ hai

Dạ có anh. Em đã đọc thêm các báo cáo Hermes công khai [H0132](http<đường dẫn máy dev>), [H0135](http<đường dẫn máy dev>), [H0136](http<đường dẫn máy dev>), [H0138](http<đường dẫn máy dev>) và đối chiếu với [kiểm toán LSTM của webapp V11306](http<đường dẫn máy dev>).

**Kết luận ngắn:** Có những điểm đáng kiểm tra sâu ở webapp, quan trọng nhất là **cách kiểm định khi học LSTM, đường hình thành TOTAL và dữ liệu dùng để chạy lại quá khứ**. Một số điểm đã được báo cáo webapp cũ ghi nhận; nhưng em **chưa được trực tiếp kiểm tra mã đang chạy, DB hay tiến trình production hiện tại**, nên chưa thể nói tất cả còn tồn tại hoặc đã được sửa.

## 1. Model con có số trúng nhưng TOTAL trượt: cần soi đường đi của phiếu

Theo **ảnh anh cung cấp và Hermes chép lại** trong H0135–H0136:

| Ngày 17/12 | Quan sát trong báo cáo Hermes |
| --- | --- |
| MN | 5/10 dòng trên màn hình có số chính trúng; TOTAL trượt theo thông tin anh cung cấp. |
| MT | 3 AI cùng có số chính **44** trúng; TOTAL trượt theo thông tin anh cung cấp. |
| MB | GPT-OSS có số chính **06** trúng; TOTAL trượt theo thông tin anh cung cấp. |

Đây là **đúng chỗ cần kiểm**, nhất là ca MT: ba AI cùng hiện 44 mà TOTAL lại chọn số khác. Nhưng **chưa thể kết luận TOTAL bị lỗi** chỉ từ ảnh. Các dòng có thể được tính trọng số khác nhau; có phiếu tổng hợp lại từ phiếu khác; số hiển thị có thể thuộc lượt khác hoặc không đủ điều kiện vào FINAL.

Em đề nghị Claude Code dựng lại **từng chặng của 3 ca 17/12**, đặc biệt MT:

1. Phiếu nào được tạo trước giờ chốt, thuộc lượt nào, có thực sự được đưa vào FINAL?
2. Điểm, trọng số, nhãn `CHỐT/SKIP`, vị trí số chính/phụ của từng phiếu là bao nhiêu?
3. Số 44 đi tới bước nào, bị xếp sau số nào, do quy tắc nào?
4. Có lớp lọc, ghi đè, xử lý hòa hoặc nguồn trùng lặp nào làm thay thứ tự không?
5. Kết quả dựng lại có **khớp chính xác bundle đã công bố** không? Nếu thiếu trace thì ghi thiếu, không tự suy diễn.

**Lưu ý quan trọng:** H0138 đã nhận xét đúng rằng so “ít nhất một trong nhiều model trúng” với “một số FINAL trúng” là không công bằng. Con số *oracle gap* hữu ích để phát hiện cơ hội bị bỏ sót, **không phải tỷ lệ có thể cải thiện ngay**: trước giờ xổ ta chưa biết model nào sẽ trúng. Muốn so phương án chọn khác phải định sẵn quy tắc, cùng số lựa chọn và cùng thời điểm.

## 2. Kiểm định LSTM: có căn cứ lịch sử đáng quan tâm

Đây không chỉ là nghi vấn mới của Hermes. Báo cáo [V11306](http<đường dẫn máy dev>) của webapp ngày **07/12**, dựa trên mã kho và ảnh DB, đã ghi:

- LSTM dùng **cùng 20% dữ liệu mới nhất** vừa để chọn checkpoint/dừng học, vừa báo AUC.
- Thống kê chuẩn hóa được tính trên cả phần kiểm định.
- Chưa đặt đủ seed để tái lập; dữ liệu mẫu âm của các model cây cũng có thành phần ngẫu nhiên.

Điều này có thể làm **điểm kiểm định lạc quan hoặc không còn độc lập**. Nó **không tự chứng minh** số dự đoán đang sai hay một cách sửa sẽ trúng hơn.

**Nên làm:** đối chiếu lại phiên bản mã, model và tiến trình đang phục vụ; sau đó thiết kế trên bản sao quy trình tách theo thời gian **học → chọn checkpoint → kiểm tra cuối độc lập**, chuẩn hóa chỉ từ tập học và ghi seed/hash. Cũng kiểm tra chia theo **ngày**, tránh các dòng cùng ngày rơi vào hai tập.

Ý anh muốn **học lại hàng tuần** vẫn có thể giữ làm định hướng. Điểm cần sửa là *cách kiểm tra và an toàn khi thay model*, không phải cứ học thường xuyên hơn là chắc tốt hơn. Chưa tự retrain hoặc thay model thật.

## 3. Miền Bắc: LSTM có thể đang bị lớp cộng điểm lấn át

V11306 ghi nhận tại thời điểm kiểm toán: lượt LSTM MB sau xổ MT cộng **+0,05** cho đuôi ĐB miền Trung. Mức này lớn so với khoảng cách điểm của model; báo cáo đo được **92% ngày trong mẫu lịch sử** cả hai số lưu trùng đuôi được cộng.

Vấn đề không đơn thuần là “có dùng kết quả MT”, mà là:

- Số hiển thị dưới tên **LSTM** có thể chủ yếu do **quy tắc cộng điểm**, không còn phản ánh lựa chọn gốc của mạng.
- Nếu kết quả MT sai, sai lệch có thể truyền sang MB; ca 19/11 đã được các báo cáo trước truy vết theo hướng này.
- Trọng số học từ kết quả sau cộng có thể bị hiểu nhầm là hiệu quả riêng của LSTM.

**Nên kiểm:** đối chiếu code/runtime hiện tại và trình anh bảng **số LSTM gốc → số sau cộng → ảnh hưởng smart/combo → FINAL**, kèm phạm vi mẫu và trường hợp không tái lập được. Sau đó mới so các lựa chọn giữ, cách ly hay thay đổi trên sandbox; **không tự tắt** vì có thể đổi số chính thức.

## 4. Backtest có nguy cơ nhìn sai thời điểm

Hermes báo các hàm `get_model_bt/win_rates` dùng `vn_now()` thay vì nhận ngày lịch sử. Nếu đúng trên đường backtest, phép chạy lại ngày cũ **có thể** đọc nhầm cửa sổ tính theo ngày hiện tại.

Nhưng phép Hermes thử chưa có snapshot lịch sử, nên chênh lệch đang bao gồm cả **dịch cửa sổ** lẫn khả năng nhìn trước dữ liệu. **Chưa đủ để khẳng định đã rò dữ liệu tương lai.**

Cần Claude Code xác minh:

- Hàm nào thực sự được gọi khi backtest, dữ liệu và ngày nào được đọc?
- Dựng từng mốc **“những gì hệ thực sự biết lúc đó”** từ log/snapshot có sẵn.
- Tách các bundle tạo lại hoặc cập nhật sau xổ khỏi bundle chứng minh được đã chốt trước xổ. Không chỉ dựa vào một cột giờ tạo để kết luận.

Hermes báo **0/720 phiếu sau cutoff**, nhưng giờ tạo phiếu đúng **chưa chứng minh toàn bộ dữ liệu đầu vào** cũng có trước cutoff.

## 5. Một số kết luận cần giữ thận trọng

- **GPT-OSS:** H0136 báo ngày 17/12 trúng 2/3 miền, nhưng mẫu chỉ một ngày. Bảng lịch sử của Hermes dùng bản sao và cách lọc riêng; cần làm rõ mẫu, miền, số chính, lượt hợp lệ và cùng ngày trước khi so với các số báo cáo cũ. **Chưa nên tăng trọng số chỉ vì kết quả hôm đó.**
- **Lấy số MN áp cho MT:** [H0129](http<đường dẫn máy dev>) báo 242 ngày: MT tự chọn 33,9%, lấy MN áp MT 33,5%. Kết quả này **chưa cho thấy phương án lấy MN tốt hơn**, nhưng cũng không chứng minh hai cách giống hệt. Giữ làm giả thuyết đối chứng, không đổi đường chính thức.
- **LSTM fallback top-10, độ tin và seed:** Hermes báo các điểm bất thường này, cần xem lại **định nghĩa, mẫu và bản mã** trước khi kết luận ảnh hưởng hiện tại.
- **Đính chính H0020:** `pre_result_numbers` đã được Hermes đối chiếu là lượt **sau MN** trong mẫu 5 ngày, không phải mặc định lượt 05:00. Việc số đổi giữa các lượt **chưa tự chứng minh ghi đè sai**.

## Chỉ thị em đề xuất cho Claude Code

Anh có thể chuyển nguyên văn phần này:

> **Rà soát webapp chỉ đọc, đối chiếu báo cáo Hermes H0018/H0020/H0021 và H0132/H0135/H0136.**
> 
> 1. Kiểm phiên bản mã, model, cấu hình và tiến trình đang phục vụ; phân biệt bằng chứng lịch sử với runtime hiện tại.
> 2. Truy nguyên ba ca MN/MT/MB ngày 17/12 từ phiếu hợp lệ → điểm từng số → lọc/ghi đè → FINAL; ưu tiên giải thích số **44 MT**. Nêu rõ nguồn trùng, thời điểm và phần không đủ trace.
> 3. Kiểm quy trình học LSTM: chia theo ngày, scaler, checkpoint, tập đánh giá độc lập, seed/hash, đường retrain và rollback. Đối chiếu lại V11306; chưa tự thay model.
> 4. Kiểm `vn_now()` trong backtest bằng dữ liệu **as-of** và snapshot/log nếu có; tách dịch cửa sổ khỏi rò tương lai. Kiểm thời điểm có thật của từng đầu vào, không chỉ giờ tạo phiếu.
> 5. Kiểm đường LSTM MB trước/sau cộng đuôi MT và phần ảnh hưởng tới smart/combo/FINAL. Không tự bỏ lớp cộng.
> 6. Kết quả phân loại: **đã xác minh / có căn cứ lịch sử cần kiểm hiện tại / nghi vấn / chưa đủ dữ liệu**; mỗi mục kèm mã phiên bản, tệp-dòng, mốc thời gian, phép tái lập và tác động.
> 7. Đề xuất phép thử công bằng trên bản sao: cùng ngày–miền, cùng số lựa chọn, cùng cutoff, quy tắc chốt trước; tách BT, lô 2 và từng sản phẩm. Không dùng “model nào trúng sau xổ” làm phương án chọn thực tế.
> 
> **Không sửa production, DB, lịch, quyền; không retrain, deploy hoặc đổi số.** Phương án có ảnh hưởng số trình anh duyệt riêng trước khi thực hiện.
> 

**Em chưa gửi chỉ thị hay thay đổi hệ thống.** Bản công khai gần nhất em thấy trong chỉ mục webapp là V11380; các báo cáo Hermes đến H0138 có chỉ mục riêng. Em cũng chưa đọc được artifacts riêng của H0018/H0020/H0021, nên các kết quả đó hiện vẫn ghi là **Hermes báo**, không nhận là em đã kiểm độc lập.
