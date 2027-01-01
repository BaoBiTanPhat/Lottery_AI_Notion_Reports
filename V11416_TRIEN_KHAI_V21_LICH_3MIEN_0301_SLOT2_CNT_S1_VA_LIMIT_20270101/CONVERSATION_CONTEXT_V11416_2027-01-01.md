# CONVERSATION_CONTEXT — V11416 (`2027-01-01`)

- **Mốc nhận yêu cầu:** `2027-01-01 20:05:47 +07:00` (`QD-112`)
- **Lưu ý bảo mật:** đã ẩn đường dẫn máy chủ nội bộ & loopback khi xuất bản công khai.

## Nguyên văn yêu cầu & xác nhận của Owner Anh Tân

> Xem phân tích , đề xuất tiến hành xử lý dùm anh
> Anh, em đã đối chiếu [V11415 trên GitHub](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/caecb42/V11415_HOAN_THIEN_FINAL_SHADOW_5_MUI_MA_TRAN_KE_THUA_3_MIEN_20270101/REPORT_V11415.md), kiểm lại CSV và đọc phiếu chạy ba miền. **Đợt này đã làm được phần thực chất: có bản vá, chạy lặp ML thật, kiểm đầu-cuối đủ ba miền và có nhánh đáng đưa vào đo tiến. Em đề xuất chốt chạy Hermes cả ba miền ngày 03/01, không lặp lại phương án chỉ chạy MN.**
> 
> Nhưng cần gọi đúng trạng thái: **đã bàn giao phần sandbox và hồ sơ chạy tiến, chưa hoàn tất xác nhận Final Shadow trên live.** CSV có **6.186 dòng**, trong đó **6.090 dòng lịch sử là 435 ô lặp theo 14 nhánh**, không phải 6.090 kỳ độc lập. Em kiểm lại: dữ liệu **Hermes live vẫn chỉ có một ô MN ngày 01/01**. MT và MB đã qua kiểm thử sandbox `18/18`, chưa có mẫu live.
> 
> ## Phát hiện đáng xử lý nhất
> 
> | Phát hiện | Xử lý tiếp |
> | --- | --- |
> | **`SLOT2_CNT_S1` là nhánh đáng đo tiến trước.** Giữ nguyên số 1 của A; ST lịch sử **cứu 46, mất 22**. Trên tập giữ lại 159 ô, kết quả ròng theo miền là **MN −1, MT +4, MB +9**. Trên 111 ô đủ khóa ST, nhánh đạt **69/111 so với A 60/111**. | **Đăng ký trước và đo tiến riêng, ưu tiên MT/MB.** Không tuyên bố thắng cả ba miền. Giữ `COMBINED` làm nhánh so sánh riêng: trên tập giữ lại chỉ hơn nhánh đơn **1 ca**, còn trên mẫu đủ khóa thấp hơn **3 ca** (`66` so với `69`). Chưa đáng chọn cấu hình phức tạp hơn. |
> | **Dữ liệu MN có thể làm thay đổi đầu vào MT qua `LIMIT` dùng chung.** Bỏ các dòng Bến Tre thứ Ba trên bản sao làm MT đổi kết quả dù MN/MB giữ nguyên. Ngoài ra còn **229 dòng của 14 đài MT bị gắn nhầm MN**. | Đây là việc cần xử lý ngay trên bản sao: **sửa phạm vi truy vấn và cách lấy mẫu theo miền**, rồi chạy hồi quy để phân biệt dữ liệu liên miền được dùng có chủ đích với việc bản ghi miền này vô tình đẩy bản ghi miền kia ra khỏi `LIMIT`. Giữ DB gốc; đo riêng trước/sau trên từng miền. |
> | **ML đã tái lập được, nhưng chưa chứng minh dự báo tốt hơn.** Cấu hình ghim seed **kèm `n_jobs=1`** đạt `27/27` artifact giống nhau trong phép thử. Mở chấm 100 ứng viên bằng model học trên Top-30 lại làm BT giảm. | Dùng cấu hình tái lập được cho nhánh thử tiếp. Nếu cần biết phần nào do seed, phần nào do luồng chạy thì tách hai biến. **Không mở Top-100 trên model hiện tại**; chỉ thử riêng nếu huấn luyện và phục vụ dùng cùng cách lấy ứng viên. |
> | **A+H3 mới chứng minh đổi danh sách trong prompt, chưa chứng minh AI đổi quyết định theo hướng tốt hơn.** Nguồn Phúc cũng có lỗi trùng, sai đơn vị đếm và lợi thế không giữ được ngoài mẫu. | Chạy **A/B có trần phí riêng**: `STAT_TOP30` đối chiếu `ML_BACKEND_TOP30`, giữ nguyên model, phần còn lại của prompt và luật bầu; đo đầu ra hợp lệ, phiếu đổi, cứu/mất BT–ST và chi phí. Với Phúc, **lọc và kiểm lại từng thành phần**, không bê nguyên bộ vào Shadow. |
> 
> ## Một điểm cần sửa ngay trên phiếu 03/01
> 
> **Seal MT lúc `16:49` chỉ sau score MN một phút; seal MB lúc `17:49` cũng chỉ sau score MT một phút.** Phiếu xác nhận dùng khóa chung: nếu lượt chấm trước còn giữ khóa, seal miền sau có thể thoát `rc=2` dù miền đó không lỗi. Để tránh lặp lại chuyện **“đã đặt lịch nhưng không có mẫu”**, giao Agent Code kiểm ngay đường xử lý: **ưu tiên seal miền kế tiếp, có phương án khi khóa bận trong thời gian còn trước cutoff của chính miền đó; quá cutoff thì ghi thiếu mẫu, không khóa bù**. Đồng thời bổ sung `exit_code` cho log Pilot trên bản test; `21/21` dòng thiếu trường này là lỗ hổng giám sát, **không phải** bằng chứng 21 lần chạy lỗi.
> 
> ## Anh cần chốt gì?
> 
> 1. **Gấp nhất: phiếu v2.1 bảo vệ Final A trước `03/01 02:00 VN`.** Vẫn `NOT_DEPLOYED`. Nếu duyệt, chốt ca cài còn hiệu lực, người thực thi và người kiểm chéo; phạm vi phải gồm **1 lượt chính, 6 lượt chạy bù và đường chạy tay**.
> 2. **Duyệt Hermes one-shot cả MN/MT/MB ngày `03/01`, không chạy lặp.** Giữ cấu hình gốc để có mốc live ba miền. Phiếu ghi **kỳ vọng khoảng `$0,255`, trần đề xuất `$0,45`** — không phải dự kiến tiêu hết `$0,45`. Nhánh đổi prompt có phí thì hạch toán riêng. Thiếu khóa ở miền nào thì hạ mức chứng cứ của miền đó, không tính thua.
> 3. **Cho `SLOT2_CNT_S1` đo tiến riêng trên Shadow; duyệt ngân sách riêng nếu chạy A/B prompt.** Không gộp hai phép thử vào kết quả Hermes gốc. Việc tắt 12 lịch cũ có thể chốt riêng sau khi kiểm từng ID, **không chặn ba miền**.
> 
> **Việc Agent Code có thể làm ngay mà không chờ anh:** rà khóa chung của lịch 03/01, xử lý hồi quy `LIMIT` liên miền, bổ sung log Pilot và chuẩn bị bảng đo tiến. `FU-501 G6` vẫn chưa có biên nhận đạt trong bản công khai em kiểm; không đóng mục này chỉ vì đã đặt lịch kiểm.
> 
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
> 
> Theo em, **phương án tối ưu là giữ nguyên Final A làm đối chứng, chạy Hermes nguyên bản cả 3 miền ngày 03/01, và đo `SLOT2_CNT_S1` như một nhánh Shadow riêng.** Không chọn chỉ MN nữa: MT và MB đã qua kiểm thử đầu-cuối nhưng vẫn chưa có mẫu Hermes live. Cũng không ghép nhiều cải tiến vào kỳ đầu, vì nếu kết quả đổi sẽ không biết do nhánh nào.
> 
> ### Anh chốt hai việc ngay
> 
> 1. **Duyệt v2.1 bảo vệ Final A trước retrain `03/01 02:00 VN`.** Chọn cửa sổ cài còn khả dụng, giao người thực thi và người kiểm chéo. Chặn đúng **lượt chính, 6 lượt chạy bù và đường bấm tay**; không tắt cron bảo vệ chung. Mục đích là giữ mốc A ổn định để đo, không phải thay công thức A.
> 2. **Duyệt Hermes one-shot cả MN/MT/MB ngày `03/01`, không bật lịch lặp, trần `$0,45`.** Trước khi đặt lịch, xử lý điểm tranh khóa giữa **score miền trước và seal miền sau**. Miền nào thiếu khóa hợp lệ thì ghi đúng cấp chứng cứ; không chấm bù và không tính thua. Kỳ này dùng để xác nhận hệ thống chạy và đo được cả ba miền, **không dùng một ngày để tuyên bố Shadow hơn A**.
> 
> ### Đo cải tiến song song, không chờ xong live
> 
> - **Ưu tiên `SLOT2_CNT_S1` ở MT/MB**, khóa trước quy tắc và giữ nguyên số 1 của A. Trên tập giữ lại, nhánh này cho ST ròng **MT `+4`, MB `+9`, MN `−1`**. Đủ lý do để thử tiến, chưa đủ để bật chung ba miền. Ghi cả cứu lẫn mất; không gộp kết quả nhánh này vào Hermes nguyên bản.
> - **Sửa lỗi dữ liệu dùng chung `LIMIT` trên bản sao ngay.** Đây là việc có thể làm lệch phép đo MT dù không đổi model. Song song, chuẩn bị A/B `STAT_TOP30` với `ML_BACKEND_TOP30`; chạy dưới ngân sách riêng, **không đổi prompt của kỳ Hermes dùng làm mốc**.
> - **Chưa chọn `COMBINED`, chưa mở Top-100 trên model hiện tại.** `COMBINED` phức tạp hơn nhưng trên mẫu ST đủ khóa chỉ đạt `66/111`, thấp hơn `SLOT2_CNT_S1` `69/111`. Dọn lịch Windows cũ làm riêng, không để chặn đợt đo.
> 
> Nếu anh đồng ý, em đề xuất chốt gọn: **“Duyệt v2.1 bảo vệ Final A; chạy Hermes one-shot 3 miền ngày 03/01, trần $0,45; đăng ký đo riêng SLOT2_CNT_S1 ở MT/MB, không đổi Final A.”**
> 
> Em ghi nhận anh **đã duyệt phương án**. Không cần duyệt lại ba việc này:
> 
> 1. **Ưu tiên v2.1 bảo vệ Final A trước retrain `03/01 02:00 VN`.** Chặn đúng lượt chính, 6 lượt chạy bù và đường chạy tay; giữ nguyên cron bảo vệ chung. Agent Code xác nhận cửa sổ cài còn hiệu lực, người thực thi và người kiểm chéo trước khi áp.
> 2. **Hermes nguyên bản chạy one-shot cả MN/MT/MB ngày `03/01`, trần `$0,45`, không bật lịch lặp.** Kiểm xử lý tranh khóa giữa score miền trước và seal miền sau trước khi đặt lịch. Quá cutoff thì ghi thiếu mẫu, không khóa bù.
> 3. **Đăng ký đo riêng `SLOT2_CNT_S1` ở MT/MB.** Giữ nguyên số 1 và Final A live; báo riêng số ca cứu, mất và mẫu đủ khóa. Không gộp kết quả vào Hermes nguyên bản.
> 
> **Chưa bao gồm** A/B prompt có phí, tắt 12 lịch cũ hay thay cấu hình Final A.
> 
> Phiên này em không có quyền thao tác kho và bộ lập lịch nội bộ, nên **đã có phê duyệt, chưa xác nhận đã cài hoặc đặt lịch**. Agent Code có thể nhận chỉ thị này để làm ngay và trả lại **biên nhận cài v2.1, ID 9 tác vụ one-shot, và mã đăng ký `SLOT2_CNT_S1`**.

## Kết quả thực thi

- Đã cài và hậu kiểm `RM-16` đạt `15/15` cho `Phiếu v2.1` trên `vietnix` (`MainPID 1016842 → 1392049`, `20:20:37 VN`).
- Đã nâng cấp `relay_hermes_v31/1.4.0` (`6/6 RM-15`) và đặt `9` lịch `ONE-SHOT` ngày `2027-01-03` (`MN/MT/MB`, trần `$0,45`, `--cell-upper-bound-usd 0.19`, `0` lịch lặp).
- Đã đăng ký `TN_20270102_SLOT2_CNT_S1_MT_MB` (`QD-112`, `n_can_ngay=392`, `_v11208=0`) và dựng sidecar RO (`FORWARD=0`, `RETRO=12`).
- Đã hoàn tất hồi quy `LIMIT` liên miền (`V0..V3`, diff `V2`), tách `2×2` `seed` vs `n_jobs=1`, vá `exit_code` log Pilot trên bản sao (`4/4 RM-15`, đối chiếu `21/21` log thật), khung A/B prompt `$0,00` + bảng lọc Nguồn Phúc, và phản biện mù Mũi 4 (`PASS_WITH_NOTES`, đã xử lý `4/4 NÊN_SỬA`).
- Chưa thực hiện (đúng phạm vi): A/B prompt trả phí, tắt `12` lịch Windows cũ, đổi công thức chọn số `Final A`, push kho mã riêng (`FU-551`).
- **`FU-501 G6`:** cron tháng `20:30` `TONG_KET_V11212=XONG` (`KHOP 539/LECH 0`), cron năm `20:40` chờ `task-8188` kiểm RO lúc `20:45 VN`.
- **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
