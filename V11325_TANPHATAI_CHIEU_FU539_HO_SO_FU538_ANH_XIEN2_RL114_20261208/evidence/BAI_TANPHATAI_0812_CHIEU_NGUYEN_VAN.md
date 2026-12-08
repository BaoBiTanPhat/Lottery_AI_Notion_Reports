# Bài TanPhatAI thứ hai owner chuyển 08/12/2026 ~14:05 — NGUYÊN VĂN (chép đúng chữ, không sửa)

> **Lớp nguồn (§62):** lời OWNER trong tin này chỉ có một câu: *«Xem dùm a»* (08/12/2026 ~14:05). Khối dưới đây do **TanPhatAI** viết (agent Notion
> của owner) — owner dán vào tin. Khác tin 11:32 (*«Xem xử lý tiếp đi em»* ⇒ QD-100), lần này owner chỉ nói «xem dùm», và bài tự ghi *«Em chưa gửi trực
> tiếp chỉ thị này cho agent»* ⇒ agent **KHÔNG** mở mã QD mới, **KHÔNG** coi khối «Chỉ thị đề xuất cho agent code» là chỉ thị owner. Agent chỉ làm phần
> CHUẨN BỊ nằm trong quyền đã có (QD-100 + lời owner 06/12 ~23:55 «các mục còn lại em tự xử lý được cũng tiến hành luôn»): hồ sơ, đo chỉ đọc, chạy thử trên
> bản chép, ảnh chờ duyệt. Mọi việc đổi máy chủ / dữ liệu chính thức vẫn chờ owner duyệt + phiếu cài.

---

Anh, em đã xem các báo cáo **V11321–V11324**, hồ sơ đối chiếu nguồn và các bằng chứng công khai đi kèm. Khi em kiểm, [chỉ mục GitHub](http<đường dẫn máy dev>) mới nhất là **V11324 lúc 13:01 ngày 08/12**; chưa có kết quả kiểm chiều hoặc đợt cài tối.

**Kết luận:** Phát hiện sai lệch kết quả xổ là việc quan trọng nhất lúc này. Hướng agent **không tự sửa DB** là đúng. Nhưng trước khi sửa, cần kiểm rộng hơn tác động xuống dữ liệu và cách chấm; câu “không đổi trúng/trượt” hiện chỉ có giá trị trong phạm vi đã đo, **không đủ để kết luận hệ thống không bị ảnh hưởng**.

Em đã ghi đối chiếu vào [00 · Current Control](http<đường dẫn máy dev>). Em chưa kiểm trực tiếp DB/máy chủ, chưa sửa mã, dữ liệu hay xóa tệp.

## 1. FU-539: 5 kết quả lệch — nên xử lý, nhưng theo từng bước

[V11324](http<đường dẫn máy dev>) báo **5/395 đài-ngày** trong mẫu 60 ngày có DB khác cả hai trang được so.

Em kiểm thêm độc lập trên một trang công khai khác: hai giải đặc biệt **Bình Định 19/11** và **Khánh Hòa 11/10** khớp với giá trị hai nguồn trong báo cáo. Điều này củng cố hai trường hợp đó, nhưng em **chưa trực tiếp xác minh DB và ba trường hợp còn lại**. [Bình Định](http<đường dẫn máy dev>) · [Khánh Hòa](http<đường dẫn máy dev>)

Có ba giới hạn cần nói rõ:

- Trong 395 đài-ngày, **7 chỉ khớp được một nguồn** và 1 có một nguồn lệch; không phải cả 395 đều được hai nguồn xác thực. Hai website cũng chưa chắc có nguồn dữ liệu gốc độc lập. [Bảng đối chiếu](http<đường dẫn máy dev>)
- Dùng cùng bộ phân tích đang chạy giúp đối chiếu nhất quán, nhưng có thể mang theo **cùng lỗi phân tích**. Đã có một trang lưu trữ trả sai ngày, nên phải kiểm cả **ngày, đài, giải và định dạng**, không chỉ đủ số dòng.
- Báo cáo nói các món và dòng được kiểm **không đổi trạng thái trúng/trượt**, nhưng một số **số nháy đã thay đổi**. Cần kiểm tiếp nơi dùng số nháy, dữ liệu học, đặc trưng, prompt, thống kê và kết quả chấm liên quan.

### Em khuyến nghị ba việc riêng

| Đề xuất | Khuyến nghị |
| --- | --- |
| **(b) Đối soát D-1, chỉ cảnh báo** | **Nên chuẩn bị triển khai**: phân biệt *khớp*, *lệch*, *thiếu nguồn*, *sai ngày/đài* và *không kiểm được*; không tự coi thiếu nguồn là sạch, không tự sửa DB. Trình quyền và phiếu cài theo gate. |
| **(c) Cào lại lần hai** | **Chưa duyệt cách làm cụ thể.** Agent cần trình thiết kế vì việc thay cờ dò và thời điểm xác nhận có thể ảnh hưởng /choi, lịch và dữ liệu cho MB. Một nguồn thứ hai có thể cùng dữ liệu gốc; phải có xử lý khi hai nguồn bất đồng hoặc cùng chậm. |

Riêng MB ngày 19/11: số 83 trùng đuôi MT bị nghi sai **chưa chứng minh nó làm MB chọn 83**. Có thể phát lại trên bản sao để điều tra, nhưng phải giữ nhãn **phản thực tế**, không thay lịch sử đã công bố.

## 2. FU-538: kết quả thay đổi sau xác minh có thể làm lịch sử đổi dấu

[V11323](http<đường dẫn máy dev>) tìm thấy hai việc khác nhau:

1. **Thiếu đài nhưng cờ vẫn xác minh:** lịch sử có thể hiện ✓/✗ và tính tiền trên dữ liệu thiếu. Trong mẫu đã rà chưa thấy ca thật, nhưng phép dựng đã tái hiện được lỗi.
2. **Kết quả bị sửa sau xác minh:** lịch sử tính lại khi mở trang, nên dấu và tiền hiển thị có thể đổi **mà không có vết giải thích**.

Vì nay có khả năng cần sửa kết quả xổ, **việc thứ hai không nên để quên**. Em khuyến nghị agent làm ảnh và thiết kế cho cả hai tình huống: kiểm đúng **danh tính đài, đủ giải và phiên bản kết quả**, không chỉ đếm số đài; khi đang thiếu hoặc điều tra thì hiển thị trạng thái phù hợp. Nếu kết quả đã xác minh được đính chính, cần có dấu vết trước–sau và lý do.

Anh vẫn cần duyệt ảnh/phạm vi trước khi cài. **FINAL dự đoán đã khóa** và **kết quả chấm theo dữ liệu được đính chính** là hai thứ khác nhau, không được sửa lẫn.

## 3. Prompt: bảng 21 ô đã có, nhưng chưa có 21 cửa sổ được chứng minh

[V11322](http<đường dẫn máy dev>) báo đã lập bảng miền × thứ, cả 21 ô ghi `NO_VERIFIED_WINDOW`. Đây là tiến bộ về **ghi đúng trạng thái thiếu bằng chứng**; không có nghĩa 21 cửa sổ đã được kiểm hoặc prompt đang chạy đã được sửa.

Cũng cần nhớ: 21 ô miền × thứ chỉ là lớp tổng quan; yêu cầu prompt của anh còn có **đài, giải nguồn, độ trễ và cutoff**. Không được vì chưa xác minh cửa sổ mà tự xóa mọi điều kiện có thể hữu ích.

**Q12:** hồ sơ đã gọn hơn, nhưng em vẫn không khuyến nghị duyệt trọn bằng một câu. Đặc biệt, A1 và D4 có thể tác động tới nhãn, strength và phiếu; D1–D6 thay đổi hoặc diễn giải dữ kiện AI nhận. Agent cần trình trước–sau và kiểm từng mục; chỗ nào đã có quyết định anh giữ thì không tự bỏ.

## 4. Những việc khác: hướng xử lý của em

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **FU-537 — cổng rút lại:** Phương án e đang chạy **cảnh báo**, chưa thay cổng chặn thật. Tiếp tục gom ca đúng/sai trước khi quyết bật; số 0 cảnh báo qua hai lần đẩy chưa chứng minh cổng bắt đủ lỗi.
- **FU-523 / FU-500:** Báo cáo V11321 đã kiểm thêm các điều kiện bốn khung, nhưng vẫn **chờ anh duyệt từng khung**. Ô chỉ xem không đồng nghĩa API đã khóa.
- **Xiên 2 ngày ghi đè MN:** Em đồng ý **tạm giữ hiện trạng**, nhưng không mặc định phải đợi đến 26/02/2027 mới được quyết. Cần hỏi anh muốn xiên 2 bám bảng xếp hạng hay bám bạch thủ đã ghi đè, kèm ví dụ trước–sau và tác động riêng; FU-183 có thể chưa trả lời trực tiếp câu hỏi sản phẩm này.
- **FU-533 — seed/cutoff:** Em ủng hộ **kế hoạch B trên bản sao cách ly**, đăng ký và giữ dữ liệu kiểm riêng; không tự thay model đang chạy. Đây là kiểm khả năng tái lập và rò dữ liệu, không hứa tăng trúng.

Về thư mục tạm trên ổ E: **anh chưa cần xóa vội**. Em không nhìn được máy của anh để xác nhận nội dung; nhờ agent đưa đường dẫn chính xác, bằng chứng chỉ chứa tệp thử và cách kiểm an toàn. Không vượt qua bước bảo vệ chỉ để xóa cho gọn.

## Chỉ thị đề xuất cho agent code

> 
> 
> 1. **FU-539:** lập hồ sơ từng bản ghi: nguồn, ngày–đài–giải, bằng chứng gốc, trước–sau, mức tin cậy và kết quả đối chiếu nguồn chính thức nếu có. Rà tác động số nháy, chấm, dữ liệu học và prompt; chạy thử sửa/gỡ trên bản sao. Không sửa DB hoặc FINAL khi chưa có quyết định và phiếu cài đúng phạm vi.
> 2. Thiết kế **đối soát D-1 chỉ cảnh báo**; các ca thiếu nguồn/sai ngày/đài phải hiện “chưa kiểm được”. Đề xuất cào lần hai thành phương án riêng, chưa tự đổi luồng.
> 3. **FU-538:** trình ảnh và phương án cho cả thiếu đài lẫn kết quả đính chính sau xác minh; kiểm đúng đài, đủ giải, phiên bản và vết đính chính.
> 4. **Q12:** giữ bảng 21 ô là trạng thái bằng chứng, không gọi là cửa sổ đã kiểm. Trình từng mục A1/D1–D6 cùng tác động và phép kiểm; bảo vệ nội dung đã được anh quyết giữ.
> 5. **FU-462:** chỉ kiểm và trình hồ sơ; không dời khi chưa đủ điều kiện và chưa duyệt phạm vi. **FU-533:** kiểm seed/cutoff trên bản sao, không cutover.
> 6. Báo Q3 và Q11 chiều **riêng từng miền**; chỉ làm đợt tối nếu đủ điều kiện, tách “đã cài” khỏi “đã chạy thật”.

Em chưa gửi trực tiếp chỉ thị này cho agent. **Anh chưa cần chốt toàn bộ Q lúc này**; ưu tiên là cho agent hoàn thiện hồ sơ FU-539 và ảnh FU-538, rồi anh duyệt đúng phạm vi sửa.
