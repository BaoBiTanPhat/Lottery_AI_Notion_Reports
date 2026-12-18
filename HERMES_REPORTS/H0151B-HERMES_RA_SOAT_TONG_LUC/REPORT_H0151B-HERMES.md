# H0151-HERMES · Kiểm tra vận hành, đo lường và nghiên cứu
> **BẢN CÔNG BỐ H0151B** (19/12/2026): đã lược các mô tả liên quan dữ liệu xác thực tài khoản theo quy tắc công bố H0159; nội dung kỹ thuật giữ nguyên. Bản đầy đủ nội bộ: `docs/hermes/H0151_HERMES_RA_SOAT_TONG_LUC.md`.

**Nội bộ cho anh Tân · 18/12/2026 · giờ Việt Nam.** Đối chiếu từ 13:08; chốt số liệu đợt đo lúc **13:30:18**. Thử thêm lỗi chấm lại trên bản cách ly lúc 13:33. Chưa đến các lượt miền Trung, miền Bắc và chấm tối ngày 18/12. Đây là báo cáo kiểm tra, không phải phê duyệt thay đổi hay khuyến nghị dùng tiền.

**Kết luận: đã tạo được dự đoán miền Nam trước hạn, nhưng chưa đủ tin cậy để nghiệm thu vận hành tự động.** Em đã để lẫn ba việc: máy chạy xong, tin nhắn được gửi và kết quả đủ điều kiện để tính tiền. Chúng cần ba bằng chứng khác nhau. Dữ liệu sáng nay vượt kiểm tra cấu trúc; các thử lỗi cho thấy hệ thống chưa biết từ chối an toàn khi đầu vào xấu.

| Mức | Việc phải lưu ý | Kết quả và căn cứ |
|---|---|---|
| 🔴 Không đạt | Khâu giao tin và giám sát | Lần đầu trả thất bại nhưng lịch báo hoàn tất. Giám sát chiều đọc kho cũ. Có nguy cơ gửi trùng hoặc bỏ lọt lỗi. §1–2 |
| 🔴 Không đạt | Kiểm dữ liệu và sổ tiền | Tái hiện cả ba lỗi trong tài liệu. Khi chấm lại sau khi bổ sung kết quả, bảng chấm có thể đổi mà sổ tiền vẫn giữ số cũ. §2 |
| 🔴 Xác minh rủi ro | Bản lưu đã gửi trước đây | Các phần khớp nhật ký. Phạm vi dữ liệu liên quan tài khoản đã được lược khi công bố; không suy ra tài khoản bị xâm nhập. §6 |
| 🟠 Một phần | Đăng ký và khóa | Có bằng chứng đăng ký trước ngày đầu; kiểm trường số ngày không đạt. Có bản ghi trước hạn, chưa có bằng chứng khóa bất biến. §1, §3 |
| 🟠 Một phần | Nghiên cứu và học | Có đối chiếu thật, nhưng các nhánh dùng chung nhiều đầu ra. Chưa chứng minh thay đổi câu lệnh, học máy riêng hay tự học qua phiên. §4–5 |

**Phạm vi:** đọc toàn bộ tệp anh chuyển [1]. Dòng 1–455: mục tiêu, quyền, an toàn, tiêu chí nghiệm thu; 456–556: kiến nghị v2; 557–772: phản biện H0141 có đoạn lặp giống nhau, không tính là hai nguồn độc lập; 773–891: danh sách kiểm tra khi chưa có quyền xem máy; 892–988: các bản đọc H0149–H0150; 989–1.053: phản biện cuối về số nóng, chọn mẫu, quyền và bảo mật. Kiến nghị của các bên không phải quyết định mới của anh. Tầng bằng chứng dưới đây: **thực tế** = máy, sổ, dữ liệu; **cách ly** = chạy lỗi chủ đích, không phải sự cố đã xảy ra; **mã** = đường đi có thể xảy ra; **kế hoạch** = chưa nghiệm thu.

## 1. 🕒 Máy đang chạy gì và sáng nay đã xảy ra gì?

**Máy Hermes, quan sát lúc 13:30:23.** `systemctl show` cho thấy `hermes-gateway`, `cron`, `caddy` đang chạy và bật khi khởi động, bộ đếm tự khởi động lại đều bằng 0; không thấy đơn vị lỗi. `lottery` và `lottery-giam-sat.timer` cũ đã tắt. `df -h .` dùng 14%, `free -m` còn 6.594 MiB khả dụng. Đây là ảnh chụp tức thời, không phải kiểm thử tải hay xác nhận truy cập từ bên ngoài.

**Lịch thật:** `cron/jobs.json` có 27 mục, 10 bật, 17 tạm dừng; tách khỏi 24 dòng lệnh trong crontab Linux cũ. `cron/executions.db` toàn vẹn, có hai lượt ngày 18 được đánh dấu hoàn tất, không thấy lượt treo hay thất bại ở cấp lịch ngày 18; lần ghi lỗi gần nhất ngày 16. Không mặc định các lệnh cũ không phát sinh phí hay gửi tin. Lịch chạy gộp cũ và chuyển sao lưu qua Telegram đều tạm dừng.

| Lượt ngày 18/12 | Giờ đặt → hạn xuất | Bằng chứng |
|---|---|---|
| MN · `91367e80688d` | 07:05 → trước 15:45 | Bắt đầu 07:06:01, chậm 61,75 giây so với lịch; ghi phiếu 07:06:18, bộ 07:06:21; tác vụ xong 07:06:52. Trước hạn xuất, không phải khởi chạy đúng 07:05. |
| MT · `793683fc6237` | 16:36 → trước 16:58 | Chưa đến giờ. Cần kiểm kết quả MN cùng ngày trước khi dùng. |
| MB · `57a1020945fc` | 17:36 → trước 17:58 | Chưa đến giờ. Cần kiểm cả MN và MT. |
| Chấm · `bd21bc4c28bf` | 19:42 | Chưa đến giờ. Chưa có kết quả ngày 18 trong kho, không tính trúng, trượt hay lãi/lỗ. |

**Đầu vào MN.** `doi_soat.py:27–44,77–104` kiểm số đài riêng biệt, ngày, miền, tên nhóm giải, số lượng, độ dài, chữ số và đuôi đặc biệt/giải tám. Ngày 17 đủ **7/7 đài, 135/135 số giải**. MN: An Giang, Bình Thuận, Tây Ninh; MT: Bình Định, Quảng Bình, Quảng Trị, mỗi đài 18; MB: Hà Nội 27. Không phát hiện ngày hụt theo lịch số lượng trong hai cửa sổ nhìn lại 30 và 60 ngày kết thúc 17/12. Đây là kiểm cấu trúc và nhất quán, không phải kiểm từng số với nguồn xổ độc lập thứ hai hay xác nhận mọi tên đài trong lịch chính thức.

Bản sao trước giờ chạy đã có kết quả ngày 17, ghi lúc 19:43:02–03 hôm trước. Dữ liệu được nạp lại lúc 07:06:03–04, trước khi lưu phiếu. So 197 bản ghi đài–ngày trong cửa sổ 30 ngày, có 3 chuỗi khác cách ghi ở MT ngày 17 nhưng nội dung giải và đuôi khớp sau chuẩn hóa (`phuc_hoi.py:51–72`). `hermes_platform_update_results.py:32` ghi thay thế: giờ nạp lại không phải giờ biết kết quả lần đầu.

**Đầu ra MN.** Tính lại từ năm phiếu AI và một phiếu nền khớp cả `MAJ3_BASE` và `GPTOSS_BASE_MAJ`: bạch thủ **57**, song thủ **57–12**, xiên hai **57–12**, xiên ba **57–12–25**, ba càng **039** tham khảo. Đây là bản lưu để đối soát, không phải phát lại. Có 13 bộ lưu, trong đó `MAJ3_BASE` là tên phụ của `HERMES-PLATFORM-1.0`; chỉ có **12 phương pháp tính cả luồng chính**. Đã đến giờ 1/42 ô dự kiến; có 1/1 bộ chính trước hạn, 12/12 dòng đúng hình thức, 0 ô đủ kết quả để chấm. Không tính những ô chưa đến giờ là thiếu (`kiem_chuan.py:70–97`).

**Giao tin.** `cron/output/91367e80688d/2026-12-18_07-06-52.md:9–20` ghi `sent=False`. Theo H0149, anh phát hiện lúc 08:45. `data/tele_sent_2026-12-18.jsonl` có đúng một dòng khớp SHA-256 của gói lưu lúc 07:06:21; ghi lúc **08:51:48**, sau **1 giờ 45 phút 27 giây**. Đây là xác nhận phía gửi trên cùng gói, không chứng minh tin ban đầu không tới, người nhận đã đọc hay chỉ nhận đúng một lần. Rút quy nguyên nhân “mạng nhất thời” vì không có mã lỗi đủ phân biệt. Tin dự đoán hiện chỉ có luồng chính; mã tin chấm tối lọc luồng chính và đối chứng, không phát bảng toàn bộ (`hermes_platform_models.py:516–544`, `hermes_platform_cham.py:235–252`).

**Giám sát nhầm hệ.** Tác vụ `dc8894a3014e`, phút 40 và 50 của 16–18 giờ, dùng `kiem_cao_kq_chieu.py:36–67`: đọc `lottery_results`, `final_bundles` của bản sao cũ, còn có nhánh gọi chương trình chấm cũ kèm gửi tin. Ngày 17, nhật ký MT `16-37-36.md:9–12` ghi thử đầu thất bại rồi thu đủ 3 đài MN; nhật ký giám sát `16-40-29.md:9` lại báo 0/3. Không được dùng cảnh báo này để chạy bù Hermes. Chưa có chứng cứ nhánh cũ thực sự gửi trùng. Không chạy thử trực tiếp tác vụ đó.

## 2. 🔴 Những lỗi đã tái hiện, không chỉ suy từ mã

`thu_loi.py:13–81` sao SQLite vào thư mục tạm, chặn mạng, dùng giả lập cho đầu thu và giao tin. **5/20 ca đạt; 15 không đạt** trên mã hiện hành. Đây là tập chủ đích tìm lỗi, **không phải** tỷ lệ hỏng ngoài thực tế. Các đối chứng đạt: MT có đủ MN; MT thiếu cả MN bị chặn; không nhận được đài nào trả lỗi; gửi thành công ngay; gửi thất bại rõ rồi thử lại thành công.

| Nhóm | Đã thấy trong bản thử | Hậu quả và điều kiện cần đạt |
|---|---|---|
| A1 · MN | Bỏ cả ngày trước mà hàm kiểm vẫn cho qua. | Chặn trước khi gọi AI nếu ngày bắt buộc không đầy đủ. |
| A2 · cập nhật | Chỉ trả 1/7 đài, chương trình cập nhật tất cả vẫn thoát 0, tức báo thành công. | Phân biệt thiếu một phần với hoàn tất; kiểm trạng thái sau ghi theo đúng phạm vi ngày–miền. |
| A3 · lịch | Bỏ 12/12; thống kê vẫn lấy 30 ngày có dữ liệu, lùi tới 17/11, không cảnh báo. | Kiểm từng ngày lịch; không thay ngầm ngày thiếu bằng ngày cũ. |
| A4 · đủ đài, thiếu giải | Vẫn cho chạy MT khi xóa giải của một đài MN nhưng giữ tên đài. | Chặn cả sai đài, sai nhóm, số chữ số, trùng và thiếu giải. |
| B3–B5 · Telegram | Hết 3 lượt không trả thất bại cho bên gọi. Gọi lại cùng gói ghi hai biên nhận. Mô phỏng mất phản hồi dẫn đến yêu cầu thứ hai. | Tách đã lưu / đã gửi / chưa rõ / thất bại. Khóa theo ngày–miền–loại tin và mã gói. Mất xác nhận phải đối soát; không gửi lại mù. Cảnh báo độc lập. |
| C · sản phẩm, hạn và tiền | Trống BT/phụ thành `00`, trống ba càng thành `000`; xiên không phải số vẫn qua kiểm hình thức; phụ trùng vẫn tính tiền. Phiếu MN lúc 16:30 vẫn được chấm. Chỉ một đài MN vẫn tính 2.000.000 đ. | Kiểm dữ liệu gốc trước khi thêm số 0. Loại riêng sản phẩm sai, giữ sản phẩm đúng. Thiếu kết quả hoặc quá hạn không được tính tiền. |

Nguồn mã: `hermes_platform_models.py:111–149,290–309,411–438,516–544`, `hermes_platform_update_results.py:51`, `hermes_platform_cham.py:115–151,188–215`. H0149 chỉ sửa thử lại ở hàm gửi; bản lưu Git nội bộ `ad40387` ngày 17 lúc 19:51:48 khác tệp mô hình hiện tại ở hàm này (thêm 7, bỏ 1 dòng, thời gian sửa 08:51:54). Chưa thấy thay thuật toán chọn số trong phần khác biệt đó. Hết lượt gửi không làm tác vụ báo lỗi. Chạy lại khi đã có bộ thì hàm tạo số trả về sớm, không phải cơ chế cứu tin.

### Sai lệch sổ tiền khi có cập nhật muộn

**Phép thử riêng `thu_so_cham.py`, không cộng vào 20 ca trên.** Dùng đúng bộ ngày thử 17/12; chỉ giữ lại một đài MN trên bản sao rồi trả đủ dữ liệu thật. Không phát tin. Khi còn thiếu, cả hai sổ báo đủ ba miền và 🔴 **−5.900.000 đ** trên 10.800.000 đ. Khi trả đủ và chấm lại, bảng chấm chuyển thành 🟢 **+9.550.000 đ** trên 14.800.000 đ nhưng sổ lãi/lỗ **vẫn −5.900.000 đ**, chấm lặp vẫn lệch. Đây là lỗi tái hiện có điều kiện, không phải hai kết quả thật của ngày 17.

Nguyên nhân: `hermes_platform_cham.py:201–228` chỉ thêm dòng tiền nếu chưa có ngày–phương pháp, trong khi bảng chấm ghi thay. Phần lũy kế lấy tất cả ngày cùng phương pháp, **không tự tách 17/12**. Dòng tiền lưu số miền nhưng không lưu đủ mẫu hợp lệ từng sản phẩm. Không dùng lũy kế sẵn có để kết luận đợt 18–31. Cần khóa đợt theo ngày, tách lần chấm và lần đính chính có liên kết, đối chiếu hai sổ, giữ nguyên chứng cứ cũ.

**Bộ đối soát độc lập** `kiem_chuan.py` đạt **22/22** ca chuẩn về dữ liệu, sản phẩm, giới hạn giờ và quy ước xử lý tin. Đây là bộ khác, không phải 20 ca cũ đã chuyển xanh. Chưa ghép vào đường đang chạy, không phải bằng chứng đã khắc phục. `INSERT OR REPLACE` cùng kiểm giờ ở đầu tác vụ không bảo đảm khóa bất biến hay kiểm ngay trước ghi; chưa có bằng chứng phát muộn hôm nay.

## 3. 📅 Đợt 18–31/12: có đăng ký, chưa qua đủ điều kiện

**Đã thấy:** mục `TN-HERMES-2026-12-14NGAY-CHINHTHUC-18-31` trong `docs/DANG_KY_THU_NGHIEM.json` ghi ngày 17/12. Thời gian sửa tệp 20:19:01; H0141 ở `5d67420` lúc 20:19:36, đều trước lượt sáng. Sổ tự ghi 20:30: **không xác nhận được chính xác phút đó**, không ghi lùi. Giữ mốc 17/12 là chạy thử, không tự chọn lại luồng chính theo tuần. Chưa có chuỗi mã băm gắn từng đầu vào, phiên bản, giờ nhận dữ liệu, hạn số cụ thể và trần chi phí trong cùng hồ sơ.

**Không đạt kiểm tra trường số ngày.** `kiem_chuan.py:62–68` gọi phần kiểm sổ của `_v11208_cong_thu_nghiem.py:41–75`, không giả lập xét duyệt thay đổi mã. Có **8/13 mục** sai trường `n_can_ngay`: năm mục cũ, hai mục chạy ngày 17 và mục đo hiện tại. Mục hiện tại điền **42 ô** vào trường **số ngày**. Với tỷ lệ nền 0,343, chênh muốn phát hiện 0,044 và 3 miền/ngày, công thức của cổng cho 928 ô, quy đổi 310 ngày. Đây là ước lượng cho tỷ lệ theo giả định, không phải số ngày phải vận hành, không phải ngưỡng lãi/lỗ, cũng không xác nhận 2.200 ô là bắt buộc. Thử thay đúng đơn vị trong bộ nhớ cho 0 lỗi loại này; **không sửa sổ gốc, không biến lỗi thành phê duyệt**. Phải ghi riêng thời gian vận hành, số ô dự kiến, cỡ mẫu suy luận và phụ lục đính chính có ngày thực.

**Quyền:** `docs/OWNER_DECISION_LEDGER.json:6222–6231`, `.hermes.md §4` và `SOUL.md:30–31` cho phép rà soát, tái lập và kiểm cách ly. Ba mục liên quan dẫn `QD-104`; mã này không tự chứng minh anh duyệt đích danh mọi lần gọi tính phí, gửi hằng ngày hay chuyển thành đường số chính thức. Chỉ đạo đo thực tế không phải chỉ đạo dùng tiền. Em rút cách hiểu rộng ở H0142 và cách gọi dễ nhầm “chính thức” ở H0144: **FINAL ở đây là lựa chọn tạm của phép đo Hermes**, không phải kết quả chính thức WebApp. Thử đối chứng câu lệnh bằng API thật cần phê duyệt số lượt và hạn mức. Mở mục tiêu nâng tỷ lệ trúng cần mã quyết định mới đúng phạm vi theo QD-085 G1. Không trì hoãn việc kiểm an toàn vì giữ phương pháp cố định.

### Đối chiếu thực tế ngày thử 17/12 và trạng thái sáng 18/12

Nguồn: `doi_soat.py:46–127`, `doi_soat_17_18.csv` gồm 48 khóa ngày–miền–phương pháp khác nhau. Từ 47 bộ lưu ngày thử, chọn đúng 36 dòng cần chấm, không lấy tên phụ hoặc bản MT/MB sớm. MN lưu 10:09:27; 9 nhánh bổ sung từ 15:22:14 đến 15:22:23, không coi đã khóa từ sáng. MT lưu 16:37:35, MB 17:36:57. **36/36** khớp phép tính độc lập trên 9 trường; **12/12** dòng tiền khớp tổng đối chiếu. Không suy từ đây rằng cơ chế xử lý lỗi là an toàn.

Biên nhận dự đoán ngày 17: có 5 dòng, khớp gói đối soát hiện tại của MT và MB; chưa ghép được các dòng sớm theo cùng cách băm, gồm MN. Không tự suy có sửa số. Sổ gửi tóm tắt ghi 18:50:23; tác vụ tối lưu điểm 19:43:03 và báo đã gửi trước đó. Không tính là hai lần giao thành công (`summary_sent_2026-12-17.jsonl`, nhật ký `bd21bc4c28bf`).

**Đọc bảng:** các cột kết quả chỉ thuộc **17/12**. Song thủ theo thứ tự MN / MT / MB: **T** = trúng cả hai số, **P** = một số, **–** = không số nào. Xiên hai / xiên ba / ba càng ghi số miền trúng từng sản phẩm trên 3 miền. Cột cuối là cặp đã lưu ở MN **18/12, chưa chấm**.

| Phương pháp | Bạch thủ | Song thủ | Xiên 2 / 3 / ba càng | Lãi/lỗ mô phỏng | Tỷ suất | MN 18/12 |
|---|---:|---|---|---:|---:|---|
| `MAJ3_BASE` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `GPTOSS_BASE_MAJ` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `AI_MAJORITY` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `AI_WEIGHTED` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `GPTOSS_ONLY` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `CLAUDE_ONLY` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `GEMINI_ONLY` | 1/3 | T / – / – | 1 / 0 / 0 | 🟢 +9.550.000 đ | +64,53% | 57–12 |
| `GPT5_ONLY` | 1/3 | T / – / P | 1 / 0 / 0 | 🟢 +14.500.000 đ | +97,97% | 57–12 |
| `KIMI_ONLY` | 1/3 | T / P / – | 1 / 0 / 0 | 🟢 +14.450.000 đ | +97,64% | 34–12 |
| `GOC_FREQ7` | 0/3 | P / P / – | 1 / 0 / 0 | 🔴 −5.000.000 đ | −33,78% | 79–78 |
| `GOC_FREQ14` | 0/3 | P / P / P | 1 / 0 / 0 | 🔴 −50.000 đ | −0,34% | 12–78 |
| `BASELINE` | 1/3 | P / P / – | 1 / 0 / 0 | 🔴 −5.000.000 đ | −33,78% | 57–12 |

**Quy ước tiền:** chỉ song thủ. `hermes_platform_cham.py:81–95`, đối chiếu `doi_soat.py:56–72`: mỗi số mỗi đài 50.000 đ × 18 lượt lô MN/MT hoặc 27 MB, cộng 50.000 đ cho từng cửa đề (đặc biệt và giải tám ở MN/MT, chỉ đặc biệt ở MB). Hệ số lô 98/99, đề 95. Tính đủ số lần về; xiên và ba càng không cộng tiền. Mỗi phương pháp mô phỏng riêng trên 14.800.000 đ, không cộng vốn của các nhánh. Luồng chính: MN 🟢 +18.350.000 đ; MT 🔴 −6.000.000 đ; MB 🔴 −2.800.000 đ. Tổng ngày thử 🟢 **+9.550.000 đ**, không mang sang ngày 18. Chênh lệch các nhánh có thể do số phụ, không phải bạch thủ tốt hơn.

**Mức độ độc lập của các nhánh.** `hermes_platform_models.py:441–509`: bộ tổng hợp sinh xiên và ba càng, sau đó đổi BT/phụ theo quy tắc. Các nhánh sao chép gói rồi đổi cặp. MN sáng nay chỉ có **4 cặp khác nhau**, **9/12** trùng cặp chính, **12/12** dùng chung xiên hai, xiên ba và ba càng. Vì vậy các kết quả giống nhau ở ba cột này không phải 12 phương pháp riêng. Xiên phải trúng cùng đài, không bắt buộc là song thủ. Mã còn có thể tự điền xiên/ba càng khi đầu vào sai, dùng nền nếu một phiếu đơn lỗi, hoặc giữ phiếu mang nhãn bỏ qua khi chỉ lọc lỗi và BT. Không thấy nhãn bỏ qua trong các phiếu hiện lưu ngày 17–18. Cần ghi nguồn thực của từng sản phẩm và lý do dự phòng.

## 4. 🔬 Tái lập độc lập các nhận định về AI và số nóng

**Số MN lặp:** nhật ký thực có bốn AI chọn 57, Kimi chọn 34, nền chọn 57. Có ghi sử dụng ở cả năm phiếu. Dựng lại nội dung đầu vào từ dữ liệu đang lưu cho ra mã khác giữa hai ngày; không có bản ghi AI chuẩn hóa nào giống hệt giữa hai lượt MN. Tuy nhiên năm AI dùng cùng nội dung đầu vào dựng lại trong một lượt, tham số nhiệt độ bằng 0; không có mã băm đầu vào ngay lúc gửi và đầy đủ mã yêu cầu bên cung cấp. **Rút câu “độc lập” và “đã loại trừ lỗi” của H0150** [2]. Chưa thấy bằng chứng dùng lại nguyên phiếu, cũng chưa đủ để khẳng định tuyệt đối. Không đổi số vì thấy lặp. Nguồn: `doi_soat.py:92–116`, `hermes_platform_models.py:58–86,193–208`.

**Hồi cứu, không phải đo trước giờ xổ.** `tai_lap.py:11–62` dùng `sandbox/run_60ngay_2026-12-16/cells` và giải Hermes; bạch thủ trúng nếu xuất hiện trong các đuôi hai số toàn miền ngày đó. Tập hiện hành 18/10–16/12, đủ 180 ô khác nhau. Nền tính tần suất mọi giải cộng nửa tần suất đặc biệt, hòa lấy số nhỏ; dựng lại đúng 180/180 BT nền. Mã chọn ngày nhỏ hơn ngày đích, thêm kết quả miền trước cùng ngày cho MT/MB (`hermes_platform_models.py:111–149,164–170`). Không chứng minh dữ liệu cũ đã sẵn có tại thời điểm lịch sử hay AI không biết trước kết quả. RL-131 lưu việc chọn sau khi xem nhiều phương án.

| Bạch thủ trúng | Phương pháp và lý do khác nhau |
|---:|---|
| 69/180 | Nền tần suất 30 ngày. |
| 71/180 | Đối chứng chính `GPTOSS_BASE_MAJ`: dưới ngưỡng dùng GPT-OSS. |
| 72/180 | `AI_MAJORITY` theo mã hiện tại: khi đồng phiếu chọn số nhỏ, trúng 13/38 ô không đủ 3 phiếu. |
| 73/180 | Đầu ra tổng hợp AI cũ, đối chiếu lại khớp bản chấm H0093/H0118. |
| **74/180** | `MAJ3_BASE`: có ít nhất 3 phiếu ở 142/180 ô (78,89%), trúng 59/142; 38/180 còn lại, nền trúng 15/38. GPT-OSS đơn cũng 74 nhưng không phải cùng số ở mọi ô. |
| 75/180 | Tái tạo được khi gỡ hòa theo số gặp trước trong thứ tự phiếu: 59 cộng 16/38. Không mặc nhiên là quy tắc của mọi báo cáo cũ. |
| 76/180 | `T1_OSS` tại `DU_DOAN_HERMES/bao_cao/total_giai_doan1_60ngay_20261216.json`, 60 ngày được lấy trong khoảng 26/09–14/12, chỉ 123 ô trùng tập trên. Không xếp hạng trực tiếp. |

**Điểm bị bỏ sót:** 32/38 ô thiếu đồng thuận có đồng hạng cao nhất. Gỡ hòa theo thứ tự phiếu hay số nhỏ làm đổi 24 lựa chọn. Do đó 15/38 là dự phòng thật, 16/38 là cách tính khác, **không phải kết quả nhánh đa số đang chạy**. Không so riêng 59/142 với 15/38 để kết luận tác dụng đồng thuận. Cùng 142 ô có đồng thuận, nền trúng 54 và GPT-OSS trúng 62.

| Miền, mỗi miền 60 ô | Trúng: chính / nền / GPT-OSS đơn / đối chứng chính | Chính trùng BT nền | Chính lặp BT hôm trước | Tổng hợp AI cũ lặp |
|---|---|---:|---:|---:|
| MN | 32 / 28 / 33 / 32 | 20/60 | 42/59 · 71,2% | 44/59 · 74,6% |
| MT | 22 / 18 / 21 / 21 | 13/60 | 36/59 · 61,0% | 38/59 · 64,4% |
| MB | 20 / 23 / 20 / 18 | 53/60 | 49/59 · 83,1% | 47/59 · 79,7% |

Nguồn: `doi_chieu_180.csv`, nhóm theo `mien`, cộng các cột `_hit` và so `maj3` với `nen`; `tai_lap.py:40–57`. **H0150 gắn nhầm chuỗi** [2]: ba tỷ lệ cũ khớp cột tổng hợp AI. Chính trùng nền **86/180 = 47,78%**; riêng MB **88,33%**. Phản biện “gần như chỉ chép số nóng” có cơ sở mạnh ở MB, không thể áp cho cả ba miền; trùng số không chứng minh sao chép. Ngoại suy số lần đổi cho xấp xỉ 14 đoạn liên tiếp giữ nguyên BT trong 42 ô dự kiến; đó không phải số giá trị phân biệt, càng không phải cỡ mẫu hiệu dụng. Kỳ quay khác ngày vẫn là kỳ khác.

- **So cùng ô:** chính trúng 41,11%, nền 38,33%. Chỉ chính trúng 27, chỉ nền trúng 22; so với GPT-OSS đơn là 11 và 11; so với đối chứng chính là 7 và 4. Chỉ có 5 trúng ròng hơn nền trong mẫu đã xem, chưa chứng minh lợi ích bù chi phí. Không coi mỗi nhánh như một lần quay mới.
- **Theo AI** (trúng riêng / trùng nền / chính trúng nếu bỏ AI đó, mỗi cột trên 180): Claude 68/55/73; Gemini 67/121/78; GPT-5 mini 67/43/74; GPT-OSS 74/40/69; Kimi 75/54/76. Có 792/1.800 cặp trùng BT (44%). Không có căn cứ kết luận năm phiếu độc lập, không tự bỏ hay thêm mô hình. Bỏ một phiếu còn làm đổi tần suất dự phòng.
- **Đính chính nền:** có 116/180 ô ít nhất một AI trúng. Với `m` đuôi khác nhau và `k` BT khác nhau, H0140 dùng `1−(1−m/100)^k`: kỳ vọng 108,7204, z mô tả +1,1679. Nếu chọn đều k số **không hoàn lại**, `1−C(100−m,k)/C(100,k)` cho 109,2644, z +1,0831. Cả hai phép chuẩn hóa đều chưa điều chỉnh phụ thuộc giữa các ô. `docs/SO_RUT_LAI.json:2025–2030` còn một câu cũ ngay trong trường “điều đúng”; **không dùng** nền 5 lựa chọn độc lập, z −7,9 hay chênh 23,9% để quy lỗi cho bộ tổng hợp.
- **Không trộn dự án:** RL-132 báo GPT-OSS so nền ngày–miền (z +0,61), không so với trung bình các mô hình; đây là dẫn lại H0139, không phải kiểm mới WebApp. RL-134: “DĐ Sau KQ 🔄” là phân cột theo nguồn, không chứng minh chạy lại. Không dùng các tỷ lệ sai từ H0135–H0137 để xếp hạng hoặc đổi luồng.

## 5. 🧪 Nghiên cứu đang ở bước nào?

**Phân biệt kế hoạch với hoạt động.** H0143 tổng hợp; H0144–H0148 ghi định hướng, câu hỏi và lịch mong muốn. Có lịch tạo phiếu, chấm và sao lưu, nhưng trong các tác vụ bật ở §1 **không thấy lịch riêng 20:05 đọc kết quả, tự nghiên cứu cuối tuần hay kiểm học qua phiên** như H0146:19–26. Không kết luận có tác tử nghiên cứu thường trực chỉ vì bộ lập lịch chạy. Các luồng đối chứng đo cách chọn lại phiếu có thật, nhưng không thay thế được một thử nghiệm sinh phiếu từ đầu.

| Mục | Đã ghi nhận | Còn thiếu hoặc chưa chứng minh |
|---|---|---|
| T1 · dùng kết quả chọn ở miền khác | Kế hoạch cũ ghi so hồi cứu, chưa có lợi thế rõ. | Không nối nguồn đó vào Hermes. Không tái chạy bằng dữ liệu WebApp. |
| T2 · thêm kết quả cùng ngày vào câu lệnh | Có so một lượt theo hồ sơ. Đổi khi gọi lại cùng câu lệnh cũng lớn như đổi nhánh. | Chưa có lặp đủ để tách nhiễu. Dự toán 100 lượt, 1–2 USD ở dòng 22 là đề xuất, không phải ngân sách đã cấp hay tiền đã chi. |
| T3 · mất ngày | Có đo sơ bộ. Thử cách ly lần này xác nhận có thể lùi cửa sổ mà không báo. | Chưa bao phủ mọi kiểu mất liên tiếp; kiểm lịch thực khác với bỏ dòng mô phỏng. |
| T4 · ba càng | Có thử ghép lại trên lịch sử; ba càng đang hiển thị tham khảo. | Chưa có luật mới khóa trước và đo trên kỳ chưa biết kết quả. Không dùng số trúng giữa các bộ sinh khác nhau như cùng phương pháp. |
| T5 · cổng dữ liệu | Đã tái hiện lỗi và thử bộ kiểm độc lập ở §2. | Chưa ghép vào ứng dụng; chưa nghiệm thu xử lý từ đầu đến cuối, chưa thay đường đang đo. |
| T6 · độ tin cậy phiếu | Có danh sách tồn đọng từ hệ cũ. | Chưa chứng minh hiệu chuẩn độ tự tin, loại nhìn trước hay kiểm huấn luyện lại trên nền mới. |
| T7 · miền Trung trượt ngày thử | Có thể tái lập phiếu và chấm từ số thật, §3. | Một kỳ trượt không xác định nguyên nhân hoặc giá trị của một AI. |
| T8 · chất lượng nguồn | Đã kiểm lịch, đài, giải, khác biệt bản lưu, lỗi nạp và chấm lại. | Chưa có lịch sử bất biến của từng lần nhận, sửa và thay thế dữ liệu; chưa có đối chứng nguồn thứ hai. |
| T9 · ngưỡng đồng thuận | Có phân nhóm, đo chồng lặp và kiểm bỏ từng AI trên tập cũ, §4. | Chưa xác nhận so đủ các ngưỡng trên 896 ô theo đề cương. Không tìm ngưỡng thắng rồi áp ngược. |
| T10 · giá trị chọn số | Đã tính lại nền và ghép các phương pháp trên cùng ô. | Chưa có kiểm độc lập trên kỳ mới với cùng số cơ hội. |
| T11 · đối chứng câu lệnh | Đã truy nguyên đầu vào dùng chung, chưa phải thử hai phiên bản. | Không có kết quả thử mới cùng mô hình, cùng ảnh chụp đầu vào và thời hạn. |
| T12 · học máy | H0146:44–45 và H0147 đề xuất dựng bốn mô hình. | Chưa có bằng chứng huấn luyện, tạo phiếu, dự đoán ngoài mẫu hay tự huấn luyện lại trên Hermes Platform. |

Nguồn tình trạng kế hoạch: `KE_HOACH_TEST_SANDBOX_SAU_LIVE_20261217.md:16–57,69–72`; ngày đo cũ trong tài liệu không thắng đăng ký §3. H0145–H0148 và `cron/jobs.json` chỉ chứng minh điều đã viết hoặc đã đặt. **Gốc** hiện có phiếu AI và nguồn tần suất; **ngọn** có tổng hợp và quy tắc chọn trên phiếu đó. Chưa thấy phép thử mới tách riêng tác động của Combo-Super, bộ tổng hợp truyền thống và bộ tổng hợp AI trên cùng phiếu với mọi sản phẩm. Chưa chứng minh thêm mô hình sẽ cải thiện kết quả. Các kinh nghiệm âm của dự án cũ là lý do kiểm nghiêm hơn, không phải kết luận thay cho số liệu Hermes.

**Ba điểm phải sửa trong cách làm nghiên cứu:**

- H0142 nói không đọc bản sao để dự đoán, còn H0147:21–43 và H0148 viện dẫn bảng `final_bundles` theo tháng của bản sao. Đây là phân tích ngoài phạm vi hẹp đã nêu, không phải bằng chứng truy cập máy thật hay dùng cho FINAL. Không xác minh được kiểm giờ chốt, bản chạy lại và cách chọn kỳ của bảng đó. Loại khỏi bằng chứng hiệu quả Hermes. Không diễn giải 27 phép so sau khi xem kết quả thành hiệu ứng tháng; giữ nguyên rút lại RL-083. Không cần đợi trả lời các câu Q1–Q19 để sửa giám sát và kiểm sổ Hermes; chưa thấy hồi đáp trong tập báo cáo đã kiểm.
- H0145: ba ô mỗi ngày trên mỗi mô hình và ảnh chụp bảng xếp hạng không đủ giải thích vì sao một mô hình trượt. H0146: bộ 30 ô chọn vì đã trượt chỉ dùng chẩn đoán lỗi, không dùng kết quả 0/26 của bộ đã chọn làm nền công bằng. Chưa xác nhận toàn bộ câu lệnh cũ đều được dựng tại đúng mốc dữ liệu. Không suy ra kết quả ngoài mẫu từ đó.
- Nếu được phép mở thử nghiệm, **đo gốc** phải cố định đầu vào, mô hình, thời điểm, cách tổng hợp và chỉ thay một yếu tố sinh phiếu; **đo ngọn** phải cố định phiếu, thay đúng một cách phối. Ghi giả thuyết, số lần, chi phí, tập ngày chưa chọn theo thắng/thua, giới hạn giờ, tiêu chí và cách đọc trước khi chạy; giữ cả ca lỗi và kết quả âm. Không tự hoãn mọi nghiên cứu đến cuối tháng, cũng không coi đề xuất là quyền mở thử nghiệm nâng tỷ lệ trúng.

**Chi phí đo được, không phải hóa đơn.** `doi_soat.py:93–95`, trường chi phí còn lưu: 15 phiếu AI ngày thử cộng **0,0624548925 USD**; 5 phiếu AI MN ngày 18, **9.728 đơn vị văn bản**, cộng **0,0237244590 USD**. Không nhân với số luồng tái dùng phiếu. Chưa cộng đủ bước tổng hợp, các lượt sớm bị thay, gọi lại và chi phí vận hành khác. Không có căn cứ xác nhận số dư, tổng phí hay đã nằm trong trần ngày. Lần rà soát này không gọi mô hình dự đoán, không gửi thử Telegram thật.

**Tự học: đã sửa tri thức, chưa chứng minh giảm lỗi qua phiên.** Đã đối chiếu sổ rút lại, sửa hướng dẫn `hermes-platform-da-luong.md`, `du-doan-total-va-prompt.md` và loại mô tả lịch cũ khỏi bộ nhớ vận hành. So với bản lưu trước H0151, đã có chỉ dẫn về RL-132, xử lý trạng thái giao chưa rõ, nhận diện các luồng dùng chung xiên. Không ghi đè các báo cáo lịch sử. Bằng chứng đã đổi văn bản không đủ để công nhận học. Điều kiện nghiệm thu: bên khác giữ đáp án một tình huống mới có số và cách diễn đạt khác; so hai phiên cách ly cùng cấu hình trước/sau, ghi nguồn được tìm lại, kiểm cả ca không có lỗi để tránh cảnh báo bừa; giữ câu sai và kiểm hồi quy. **Chưa có kết quả đó.**

## 6. 🔐 Phạm vi bảo mật và khả năng khôi phục

**Bản sao đã chuyển trước đây — xác minh phạm vi, không suy diễn có xâm nhập.** `phuc_hoi.py` đối chiếu bản nén gốc và từng phần chia lại theo độ dài trong nhật ký gửi. Mã băm toàn tệp và cả ba phần khớp; tổng số mục khớp nhật ký **6/6** gồm cả dữ liệu nền tảng, trạng thái và dấu vết. Không thấy các phần rời ở thư mục kiểm. Khác H0142 chỉ xem cấu trúc bản hiện có, lần này trên bản nén lịch sử đã khớp (chi tiết dữ liệu tài khoản bên trong **đã lược khi công bố**). Không đọc giá trị, không trích tài khoản, không chuyển bản sao; đã dọn nơi giải nén cách ly. Không có bằng chứng ai tải, ai còn giữ hay ai đã sử dụng. Việc xóa tin không chứng minh các bản tải đã hết. Không tự đăng nhập WebApp.

**Sao lưu cục bộ — khôi phục được dữ liệu nền tảng, chưa phải toàn bộ tác tử.** Theo `phuc_hoi.py`, nhật ký sao lưu và lịch `fc69901b010e`, bản sáng 18 lúc 03:26:03 khớp mã tệp nén và qua kiểm toàn vẹn SQLite. Ngày 17 khớp 18 phiếu, 47 bộ và 36 dòng chấm; khác cách lưu kết quả đã giải thích ở §1. Không có phiếu ngày 18 ở bản trước giờ dự đoán. Không dùng mã của tệp nén để kiểm tệp đã giải nén.

Bản trạng thái lúc 14:26 ngày 17 có 4 mục bộ nhớ, 420 mục kỹ năng, 1 mục phiên, danh sách 22 tác vụ và 11 đăng ký; hiện tại là 27 và 13 tương ứng. Có cấu hình, không thấy tệp biến môi trường, cơ sở dữ liệu phiên chính và lịch thực thi trong gói. Đếm thành phần không chứng minh có thể phục hồi hội thoại, lịch hiện hành hay khởi chạy lại an toàn. Chưa xác minh sạch nội dung mọi dấu vết trong gói. Thư mục riêng có giới hạn truy cập nhưng một số tệp có quyền đọc rộng ở cấp tệp; cần giới hạn từng tệp và thử phục hồi không mạng, không kích hoạt lịch thật. Chỉ sao lưu trên máy, tác vụ chuyển qua Telegram tạm dừng. Chưa chuyển ra ngoài; nhắc chọn nơi lưu ngày 10/01/2027, không phải lịch tự chuyển.

**Báo cáo công khai — bộ lọc cũ bỏ lọt.** Kho báo cáo đối chiếu qua Git và giao diện đọc GitHub: H0149 `77432a3` lúc 08:52:04, gần nhất khi kiểm là H0150 [2] `78c6101` lúc **08:54:06** ngày 18, khác giờ 09:00 ghi trên tiêu đề. Không coi thời gian tiêu đề là thời điểm chạy. `kiem_cong_khai.py:16–44` so bộ lọc cũ báo 0 với phạm vi mở rộng gồm cả gói hướng dẫn, phân vai và báo cáo đánh giá. Trong 50 tệp bản hiện tại còn một đường dẫn nội bộ tại `HERMES_PLATFORM_20261217/README_FOR_AGENTS.md:4`. Không thấy mã kênh và khóa theo các mẫu đã thử trong bản hiện tại. Trong 97 nội dung phân biệt của lịch sử nhánh đã kiểm: 13 bản khớp đường dẫn, 4 bản khớp mã kênh; kiểm riêng các mốc `4028049`, `cf2f8f8`, `37db8aa`, `46838d0` đều thấy dấu hiệu đó. Đây không phải giới hạn tổng số phiên bản hoặc bản sao trên mạng.

H0114–H0116 vẫn còn chi tiết sao lưu. Đếm từ khóa không phải đếm bí mật. Cần lược chi tiết không thiết yếu, kiểm cả tệp chuẩn bị công bố, dữ liệu định danh, khóa theo ngữ cảnh, tệp nén và lịch sử; không dùng kết quả quét một phần để chứng nhận toàn kho. Không sửa báo cáo V, kho công khai hoặc lịch sử. Không nêu giá trị bị lộ. **H0151 chỉ lưu nội bộ**.

## 7. 📋 Thứ tự xử lý và bằng chứng cần xem ở mốc sau

| Mốc, trách nhiệm | Điều kiện nghiệm thu — chưa coi là đã chạy |
|---|---|
| Hermes · trước khi công nhận lượt chiều | Kiểm đúng nguồn Hermes và danh sách đài, giải của miền trước, dữ liệu đã có lúc sinh phiếu, đầu ra trước hạn, biên nhận khớp và không trùng. Tách lịch chạy, giờ lưu, giờ giao. Không dùng cảnh báo kho cũ để phát lại. Thiếu căn cứ thì đánh dấu chưa đủ điều kiện, không tạo bù. |
| Hermes · sau lượt chấm 19:42 | So từng miền, đủ điều kiện mới kỳ vọng 36 khóa chấm. Đối chiếu từng sản phẩm, từng số phụ, lãi/lỗ và biên nhận bản tóm tắt. Báo riêng kỳ thiếu, lỗi, quá hạn, chưa rõ giao tin. Chỉ lấy từ 18/12; tuyệt đối không cộng ngày thử. Không có lịch kiểm bổ sung được bật trong lượt rà này. |
| Hermes · sửa an toàn theo thẩm quyền | Ưu tiên nguồn giám sát, cổng dữ liệu, hợp đồng sản phẩm, sổ chấm và giao tin. Chụp mã và dữ liệu trước sửa, thử lại chính các ca đỏ ở §2 và ca đủ dữ liệu, so không đổi phiếu đúng, có bản quay về, ghi mốc thay hành vi. Không dùng giữ nguyên FINAL làm lý do hợp thức hóa kết quả sai. |
| Hermes · 24/12 và 31/12, 20:10 | `ca5f6203ff52` chỉ rà giữa kỳ; `ce5ab03850bc` tổng kết. Độ phủ và đúng hạn trên số ô đã đến hạn, cuối đợt dự kiến 42 ô. Trúng, lãi/lỗ và tỷ suất trên mẫu hợp lệ từng sản phẩm; so ghép đúng cùng ô, tách theo phiên bản. Báo chi phí chưa thu đủ và đánh giá tự học riêng. Không tự đổi FINAL hoặc tuyên bố lợi thế. |

**Dấu vết kiểm tra.** Thư mục nội bộ `docs/hermes/_tools/h0151/`: `doi_soat.py`, `kiem_chuan.py`, `tai_lap.py`, `thu_loi.py`, `thu_so_cham.py`, `phuc_hoi.py`, `kiem_cong_khai.py`. Kết quả thô ở `bang_chung.txt`; bảng ghép `doi_chieu_180.csv` và `doi_soat_17_18.csv`. Trên máy Hermes có thể tái lập phần thống kê bằng `venv/bin/python3 -B docs/hermes/_tools/h0151/tai_lap.py` từ gốc dự án. Hai phép thử lỗi trả mã 1 khi tái hiện sai lệch; cần xem cả kết quả từng mục, vì mã 0 của bộ đối soát không xóa lỗi đăng ký. Không dùng bộ kiểm làm trình tạo hoặc chấm lại số thật.

- SHA-256 tệp anh chuyển [1]: `2412e1b6454feba710c3e0037865bc8a766468d133be4180a6e294b94dff8178`.
- SHA-256 tập phiếu theo thứ tự đọc của `tai_lap.py`: `d800f21bbf3055e0999b6ef80a19bb737a005c6aff63027e182cbd46beef0663`; mã chương trình `4d19e1271592fd48e883c937c267ae6b548bab88d40464ecc37275e026f2f368`.
- Mã tệp mô hình tại lúc kiểm, sau sửa giao tin H0149: `b138d4498964a08c2fb03d2e1db037e77c8489c12a6b3cbb927da1f3a00fd6a6`. Không thay tệp này, lịch, đăng ký gốc hay dự đoán. Bản trước khi đồng bộ tài liệu và tri thức lưu tại vùng sao lưu cục bộ `H0151_truoc`.

## Nguồn

[1] private:7a92ee355085 — Tệp phân tích do anh chuyển ngày 18/12/2026; các ý trùng được gom theo chủ đề.

[2] https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/78c61016f3d8a7273160abe9e11c26e2eb7c42fa/HERMES_REPORTS/H0150-HERMES_MN_18-12_TRUNG_17-12_BINH_THUONG/REPORT_H0150-HERMES.md — Báo cáo H0150 của Hermes, đối chiếu bằng kết quả thực tế tại §4.

**Việc cần anh xử lý ngay trong ngày 18/12:** chuyển cho quản trị WebApp yêu cầu thu hồi quyền đăng nhập các tài khoản liên quan bản sao đã gửi, thu hồi phiên cũ và kiểm tra bản tải còn lưu. Hermes không có quyền thực hiện thay. Chỉ chuyển thông báo, không chuyển tệp dữ liệu.
