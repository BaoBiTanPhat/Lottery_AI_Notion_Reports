# V11391 · Bằng chứng của 15 lần ghi kết quả

[Đề xuất cho WebApp](REPORT_V11391.md) · [Bảng từng lượt](DOI_CHIEU_15_KY.csv) · [Các tình huống cần nghiệm thu](NGHIEM_THU.md)

## 1. Mẫu và cách đọc

Khoảng kiểm là năm ngày hoàn chỉnh 15–19/12/2026, sau khi có bộ chọn v3 và lịch bổ sung đài. Cả ba miền đều được đưa vào. Mỗi dòng là một ngày và miền có kết quả lưu. Loại các lượt thử lại trước thời điểm ghi, giữ riêng số lần lấy dữ liệu và số lần đã ghi kết quả.

Nguồn gồm ảnh đồng bộ WebApp hoàn tất lúc 10:12:24 ngày 20/12, nhật ký dịch vụ đọc lúc 12:23:50, lịch cảnh báo kiểm lúc 12:26:23. Tất cả giờ quy về Việt Nam. Nhánh ứng dụng đang kiểm ở mốc 7ea8315. Đã so nội dung tệp trên máy phục vụ với kho sau khi đưa xuống dòng về LF. Các tệp lấy kết quả, lập lịch, cơ sở dữ liệu, đường API, chuẩn hóa đài, lịch đài, bộ tạo bảng học, cảnh báo và công cụ học được dẫn dưới đây đều khớp. Đây là kiểm tệp tại thời điểm đọc. Không suy ra mã trong bộ nhớ tại mọi lần chạy trước.

**Định nghĩa cột trong CSV.** Mỗi ứng viên ghi tên ngắn và hai số. Số trước dấu gạch chéo là số đài ứng viên mang về, số sau là số ứng viên khác được hàm so trả về KHOP. Ví dụ “xskt 3/0” có ba đài, không ứng viên nào khác xác nhận ở lần chọn đó. Một ứng viên có thể qua vòng xét dù không ai xác nhận nếu không gặp điều kiện loại. Số đài bằng nhau chưa bảo đảm cùng đài, đủ từng giải hoặc độc lập về nguồn gốc.

| Nhóm | MN | MT | MB | Tổng | Đọc đúng mức chứng cứ |
|---|---:|---:|---:|---:|---|
| A | 4 | 2 | 3 | 9 | Chỉ một ứng viên trong danh sách xét chọn |
| B | 0 | 1 | 0 | 1 | Hai ứng viên, số đài khác nhau |
| C | 1 | 2 | 2 | 5 | Hai ứng viên cùng số đài, chưa có chứng cứ từng ô đối chiếu với bản phát hành |
| Tổng | 5 | 5 | 5 | 15 | Mỗi miền một lượt ghi cho mỗi ngày |

Cả 15 lượt có 33 dòng đài. Nhóm A có 22 dòng đài. Cả ba lượt bổ sung của mỗi kỳ đều có vết bỏ qua vì đủ và đã dò. Tỷ lệ ứng viên đơn chỉ mô tả các lượt quan sát. Không dùng làm tỷ lệ sai hay xác suất sai.

## 2. Dấu vết quyết định

| Vị trí | Điều đã kiểm | Giới hạn |
|---|---|---|
| scraper.py 290–312, 972–1010 | Kiểm ngày nguồn, tên đài, số chữ số của ô có dữ liệu, kiểm trùng đài. Lịch được đọc theo miền và thứ. | Sai một chữ số, đúng độ dài vẫn có thể hợp lệ. Nếu không đọc được lịch, nhánh lịch bị bỏ qua có cảnh báo. |
| scraper.py 1012–1046 | Lập tập bội cho từng nhóm giải chung của cùng đài. Nếu hai bên đủ, so cả tập bội. Nếu chỉ một bên đủ, kiểm phần thiếu có nằm trong phần đủ. Hai bên cùng thiếu thì bỏ qua nhóm ấy. | KHOP có thể chỉ dựa trên phần giao. Cách so này không chứng minh thứ tự các vị trí trong một giải. |
| scraper.py 1049–1113, 1173–1257 | Cạnh tranh giữa Minh Ngọc, XSKT và Đại Phát. Khi một nguồn trả dữ liệu, nhánh đồng thời gom thêm trong khoảng chờ 12 giây. So mức ủng hộ nếu xung đột. Ưu tiên ứng viên còn lại có nhiều đài, bằng nhau thì giữ nguồn về trước. | Không bắt buộc hai bên độc lập xác nhận từng con số. Nhánh dự phòng có thể xét lần lượt từng nguồn. Nếu nội bộ bộ chọn lỗi, có nhánh lấy bản nhiều đài nhất và ghi lỗi. |
| scraper.py 160–219 và scheduler.py 1508–1685 | Loại thẻ giải thiếu trước khi ghi, xét số đài và nhóm giải. | Hàm kiểm thẻ so thiếu và rỗng. Không dùng một dòng báo đủ để kết luận mọi giá trị khớp bản phát hành. |
| database.py 2352–2377 | Chuẩn hóa tên đài rồi lưu bằng INSERT OR REPLACE, ghi lại giờ tạo. | Dòng lưu hiện tại không có mã bản phát hành, mã ứng viên, giá trị trước và sau theo từng lần lưu. Cùng giây là liên kết gián tiếp. Không chứng minh đã xảy ra ghi đè. |
| scheduler.py 1820–1856, 6407–6430 | Sau khi MT đủ, chấm, ghi cờ và khởi động các lượt liên quan MB. Một nhánh đọc đuôi đặc biệt. | Cờ đã dò dùng cho nghiệp vụ chấm. Cờ này không đo độ chính xác ngoài hệ thống. |
| scheduler.py 2734–2862, 8597–8618 | Khi đủ thẻ, đủ đài và cờ đã dò bật, nhánh bổ sung dừng. Khi thiếu, chủ yếu tìm đài còn thiếu. | Không phát hiện ô đủ chữ số nhưng khác công bố nếu chỉ đi qua nhánh này. |
| _v20261215_canh_bao_cao.py 57–58, 120–178, 217–243 | Công cụ cảnh báo kiểm chưa có kết quả, lệch lịch, thiếu và đã điền. Lịch máy có các mốc 17:10, 18:10, 19:10, 19:45, 04:45. | Không thấy phép lấy bảng công bố rồi so từng giá trị trong công cụ này. Không suy ra không có kiểm thủ công ở nơi khác. |
| scheduler.py 9392–9402, _v10646_retrain_guard.py, _retrain_all.py, meta_data_collector.py | Lịch học có thể chạy lúc 02:00. Ngày 20/12 sổ ghi 12 dòng OK từ 02:00:40 đến 02:03:32. [V11389](../V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/REPORT_V11389.md) xác nhận hai nhãn MT khớp kho nhưng lệch khi đối công bố. | Hoàn tất tác vụ học chưa xác nhận nguồn đúng. Cần kiểm đầu vào trước khi lập bảng. Không xác định hai nhãn đã làm thay đổi trọng số. |

## 3. Cách tái lập trong phạm vi được phép đọc

1. Kiểm latest_manifest.json hợp lệ, đồng bộ không quá 6 giờ, so SHA-256 của ảnh DB với bản đã kéo về. Ở lượt này đã khớp. Mở SQLite chỉ đọc. Khi so với lượt khác phải ghi lại mốc và tình trạng nhật ký còn lưu.
2. Từ lottery_results nhóm theo date, region. Đếm đài và kiểm không trùng. So giờ tạo sớm nhất và muộn nhất đến giây. Trong 15 nhóm này tất cả đài từng nhóm cùng giây. Nếu khác giây phải ghép riêng từng đài.
3. Đọc nhật ký dịch vụ mỗi ngày từ 16:25 đến 19:25. Lấy sự kiện SCRAPE_OK, miền, giờ đến giây, tên nguồn chọn, số đài và danh sách candidates. Có 23 sự kiện thành công gồm cả lượt trung gian. Chỉ ghép khi đúng miền, cùng giây, số đài bằng số lưu và có đúng một sự kiện khớp. Không ghép theo thời gian gần nhất. Có đúng 15 lần ghép, 8 lượt trung gian bỏ ra. Không suy nội dung những nguồn không về.
4. Đếm ứng viên ở từng lượt đã ghép. Một ứng viên vào A. Hai ứng viên có số đài khác nhau vào B, cùng số đài vào C. Với nhật ký khác, để riêng mọi trường hợp thiếu dấu, nhiều lần khớp hoặc trên hai ứng viên. Giữ riêng các trường hợp có xung đột. 15 lượt này không có dấu loại vì xung đột trong bản ghi ghép.
5. Từ scheduler_logs lấy job_name bằng bo_sung_dai, khóa date_str và region của kỳ. Quy log_time từ UTC sang giờ VN. Kiểm riêng ba mốc sau giờ xổ, 19:40 cùng ngày, 04:40 hôm sau. Chỉ tính lý do bỏ qua khi có BO_SUNG_DAI_SKIP và đủ thẻ giải, đã dò, không cào. Kết quả 45 lượt, không gộp cảnh báo hoặc công việc khác.
6. Để đối lại phép đếm từ [CSV công khai](DOI_CHIEU_15_KY.csv), có thể chạy đoạn sau trên bản đã tải. Đoạn này chỉ đọc bảng công khai. Không thực hiện truy vấn lên máy chủ.

```python
import csv
from collections import Counter
with open("DOI_CHIEU_15_KY.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({(r["ngay_ky"], r["mien"]) for r in rows}) == 15
def group(r):
    count = [int(x.split()[1].split("/")[0])
             for x in r["ung_vien_so_dai_va_so_nguon_khop"].split(", ")]
    assert len(count) == int(r["so_ung_vien"]) in (1, 2)
    return "A" if len(count) == 1 else "B" if len(set(count)) > 1 else "C"
assert all(group(r) == r["nhom"] for r in rows)
print(Counter((r["mien"], group(r)) for r in rows))
print(Counter(group(r) for r in rows))
print(sum(int(r["dai_da_luu"]) for r in rows))
print(sum(int(r["dai_da_luu"]) for r in rows if group(r) == "A"))
print(sum(int(r["bo_qua_vi_du_da_do"]) for r in rows))
```

## 4. Những gì chưa chứng minh

- Kỳ MT 17/12 có dữ liệu ghép rất sát thời điểm ghi. Thiếu bản trang hoặc phản hồi nguyên gốc tại đúng giây nhận. Chưa phân biệt được trang đăng sai, đọc sai, xử lý sai hay đường ghi khác.
- Không thu được sự kiện tương ứng trong hai cửa sổ tháng 11 đã kiểm. Hai ngày này còn trước đợt cài bộ chọn v3 ngày 14/12. Không áp kết luận về lần lấy dữ liệu tháng 12 cho tháng 11.
- Chưa rà công bố gốc của mọi đài trong năm ngày. Chỉ ba bảng công bố trong V11389 đã được đối trực tiếp. Không đưa ra tỷ lệ đúng của toàn kho.
