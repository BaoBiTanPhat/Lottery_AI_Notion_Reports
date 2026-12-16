# Bài owner chuyển 16/12/2026 11:29:46 (giờ VN) — NGUYÊN VĂN

> Dấu giờ bản chép phiên Claude Code: 2026-12-16T04:29:46.510Z. Dòng đầu «xem và xử lý tiếp dùm anh» là lời owner gõ; phần còn lại là bài dán nguyên khối (chữ của TanPhatAI, owner chuyển kèm — bài ghi «Em chưa gửi trực tiếp chỉ thị này cho Claude Code»). Chép nguyên văn, không sửa chữ; chỉ bỏ thẻ bao bài dán của công cụ.

---

xem và xử lý tiếp dùm anh


Dạ anh, em quay lại rà các báo cáo **webapp của Claude Code**, tạm không bàn sâu Hermes.

**Kết luận ngắn:** Webapp đã được kiểm thêm khá kỹ, nhưng em thấy còn **3 việc nên ưu tiên**: bảo vệ model khi học lại hằng tuần, kiểm nguy cơ hai tác vụ cùng ghi dữ liệu xổ, và xử lý các mâu thuẫn prompt theo từng nhóm. Ngoài ra, trang điều khiển tài liệu đang cũ, dễ làm agent hiểu sai trạng thái.

Em kiểm lại [chỉ mục GitHub](http<đường dẫn máy dev>): hiện vẫn trỏ **V11378, sinh lúc 05:05 ngày 16/12**. Chưa thấy bản mới hơn trong chỉ mục công khai; điều này không loại trừ agent có việc chưa công bố.

## 1. Ưu tiên cao nhất: học lại hằng tuần nhưng phải an toàn

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

Theo [V11359](http<đường dẫn máy dev>) và [V11376](http<đường dẫn máy dev>):

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Khi thử học thật trên bản sao, agent tái hiện được trường hợp có model lỗi nhưng báo cáo lỗi không phản ánh đủ; cũng có trường hợp bị ngắt lúc ghi làm tệp hỏng.
- Có phép kiểm nạp model giúp phát hiện tệp hỏng, nhưng **không đủ để chứng minh model học đúng hoặc dự đoán tốt hơn**.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

Riêng câu “một model hỏng thì dừng cả lượt hay cho chạy thiếu” chưa nên quyết vội. Trang quản trị cũ có nguyên tắc chạy suy giảm khi còn nguồn hợp lệ, còn hồ sơ D2 lại mô tả lựa chọn dừng/chạy thiếu. Cần agent **truy quyết định mới nhất, đúng phạm vi ML và từng miền**, rồi trình anh một phương án rõ ràng; không tự coi tài liệu cũ hay báo cáo mới là lệnh thay thế nhau.

## 2. FU-539: chống hai việc cùng ghi kết quả xổ

Theo [V11371](http<đường dẫn máy dev>), phép thử dựng tình huống hai tác vụ ghi cùng lúc cho thấy có đường dẫn có thể gây dữ liệu không nhất quán. Bản đề xuất K1/K2 vượt các ca thử đã dựng, nhưng **chưa có nghĩa đã kiểm hết mọi tình huống chạy thật**.

Em đề xuất agent kiểm tiếp trên bản sao: tác vụ chạy chậm, chạy tay, nhiều tiến trình, lỗi giữa lúc ghi và thời điểm chốt. So sánh khóa dùng chung ở mức DB/giao dịch với cách đang đề xuất, rồi trình phiếu cài và gỡ về. Không tự sửa ngược số FINAL đã khóa.

[V11378](http<đường dẫn máy dev>) có thêm bằng chứng các lượt kiểm sáng chạy, nhưng nhánh **thiếu đài thật** chưa xuất hiện tự nhiên. Vì vậy chưa gọi là đã chứng minh hết mọi nhánh.

## 3. Prompt: tiếp tục sửa đúng yêu cầu, không duyệt cả gói một lần

[Bảng từng câu V11371](http<đường dẫn máy dev>) đã có bản trước–sau. Các điểm đáng xử lý gồm: câu “chốt hạ” vừa yêu cầu vừa cấm, nhãn lịch sử “theo thứ” nhưng cách lấy chưa đúng, và ví dụ có thể dạy số đảo trái điều cấm.

Tuy nhiên, **sửa chữ trong prompt vẫn có thể làm AI đổi câu trả lời**. Em đề xuất chia từng mục:

- Đối chiếu nguyên văn yêu cầu anh và quyết định còn hiệu lực.
- Chỉ rõ câu cũ → câu mới, dữ liệu/cách xử lý có đổi không, ảnh hưởng parser và cách gỡ về.
- Thử trên bản sao; phần thay hành vi chính thức trình anh duyệt theo từng nhóm.

Riêng **G5**, chưa tìm được nguyên lời anh chọn G5. Không quy lời đó cho anh, cũng không tự xóa G5; cần chỉ rõ hiện tại hệ có gửi G5 không và nguồn quyết định nào cho phép.

## 4. Tài liệu điều khiển đang chậm hơn báo cáo

Em vừa mở lại [00 · CURRENT CONTROL](http<đường dẫn máy dev>): phần đối chiếu webapp đầu trang vẫn ghi đến **V11331**, trong khi GitHub đã đến V11378. Trang có đánh dấu mốc ngày nên không phải mọi nội dung đều sai, nhưng nếu agent đọc lướt rất dễ tưởng việc cũ còn đang chờ.

Nên cập nhật **một bảng hiện hành ngắn**: việc nào đã cài, đã chạy thật, còn thử trên bản sao, cần anh quyết; dẫn về báo cáo gốc. Các snapshot cũ đưa về phần lịch sử, không tiếp tục chồng thêm nhiều đoạn dài.

## Chỉ thị đề xuất gửi Claude Code

> 
> 
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
> 2. Với D2, truy nguyên quyết định về chạy thiếu nguồn và đối chiếu phạm vi hiện hành trước khi đề xuất; không tự đổi chính sách.
> 3. Tiếp tục kiểm FU-539 khi các tác vụ ghi đồng thời, kể cả nhiều tiến trình và lỗi giữa chừng; trình phương án, bằng chứng và rollback. Không sửa ngược FINAL.
> 4. Rà bảng prompt theo từng mục, giữ yêu cầu thuần ngữ cảnh và điều kiện có giá trị; làm rõ G5, không quy cho Owner khi thiếu nguồn. Phần có thể đổi hành vi trình riêng.
> 5. Đồng bộ bảng trạng thái webapp ngắn gọn lên tài liệu điều khiển, dẫn báo cáo mới nhất; không biến báo cáo hay đề xuất thành quyết định của anh.
> 6. Các sửa lỗi đã xác minh, không đổi số và nằm trong quyền/gate anh đã cho thì xử lý theo quy trình; phần đổi hành vi, dữ liệu chính thức hoặc chưa rõ quyền thì dừng và trình riêng.

**Em chưa gửi trực tiếp chỉ thị này cho Claude Code và chưa sửa webapp hay tài liệu.** Hướng em ưu tiên là bảo vệ lượt học tuần trước, đồng thời làm rõ FU-539 và prompt; không hứa rằng những sửa lỗi kỹ thuật này tự làm tỷ lệ dự đoán tăng.
