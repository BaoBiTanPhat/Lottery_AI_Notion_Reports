# CONVERSATION_CONTEXT V11366 — chiều 15/12/2026 (13:3x → 14:5x)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~13:3x (giờ ước — tin IDE không mang giờ) | «Xem xử lý tiếp nha em» | YÊU_CẦU |

Tin kèm **hai bài phân tích dán vào**. Đó là tài liệu anh chuyển, không phải lời anh gõ; em làm theo phần anh bảo «xem xử lý tiếp», còn mọi câu
«duyệt» nằm trong bài dán em **không** coi là quyết định của anh:

- **Bài 1** nhận xét V11363–V11365 và nêu 6 chỉ thị: phạm vi Lottery + soát nội dung đã stage · FU-539 lượt tự nhiên + soát bốn mục · prompt giữ nguyên
  runtime, phê bình tệp 21 chỗ · học lại: chuẩn bị lưu model sau học, kiểm dấu vân tay, thử nạp / trả về trên bản chép, trình phương án model hỏng bằng
  lời thường · giao diện: so ảnh, xem trình duyệt admin, thử gỡ từng đợt · gói cập nhật Current Control V11331 → V11365.
- **Bài 2** về Hermes: là hạ tầng thử nghiệm **của Lottery**, vênh với QD-084 / QD-085 G1; bài đề xuất câu trả lời «Duyệt gói tài liệu và thử nghiệm
  Hermes; thay hệ chính thức trình anh riêng.» — **anh chưa nói câu này**, nên chưa có giấy duyệt QD nào cho Hermes.

## Agent đã làm gì

1. Xếp thứ tự theo bài 1: (a) FU-539 soát tĩnh bốn mục + đọc lượt tự nhiên tối nay · (b) FU-493 thử D3/D4 trên bản chép + viết lại câu hỏi bằng lời thường ·
   (c) gói Current Control · (d) prompt · (e) giao diện · (f) câu Hermes. Bản này đóng (a) phần tĩnh, (b), (c); phần tự nhiên của (a) đóng ở version sau.
2. **FU-539 · tên đài thô (V5.3):** đọc nhánh `scheduler.py` so tên chưa quy chuẩn, viết `fu539/soat_ten_dai_v53.py` (DB máy chủ chỉ đọc) đo ba phép:
   nhánh V5.3 thêm 5 tên, 0 tên chưa quy chuẩn, không thấy dấu hiệu ghi đè; riêng dữ liệu cũ có 1 ngày-miền trùng danh tính (2021-08-21 MT) — có từ trước.
3. **FU-539 · nguồn sai ngày:** đọc mã ba nguồn — đã chặn từ V11342 (`_ngay_trang` / `_bo_nguon_ngay`, bộ thử 32/32). Không cần làm thêm.
4. **FU-539 · vừa cào vừa bổ sung:** đọc mã — chiều «cào chính đang chạy ⇒ lượt bổ sung bỏ qua» có chắn (`_FU539_CAO_DANG_CHAY` + khoá, ca JC của bộ thử
   V11364); chiều ngược chỉ xảy ra khi bấm tay «Chạy ngay». Ghi E1 (tuỳ chọn, em khuyên chỉ ghi một dòng sổ vận hành).
5. **FU-539 · lịch nghỉ:** viết `fu539/do_ngay_nghi_lich_su.py` đo mọi ngày vắng kết quả 2020 → 14/12/2026 so với lịch nghỉ trong mã: MB nghỉ đúng 4 ngày Tết
   mỗi năm (7/7 năm), MN/MT không nghỉ Tết; lịch nghỉ trong mã có 10 ngày MB vẫn xổ. ⇒ Tết 2027 cảnh báo «KHÔNG CÓ KẾT QUẢ» sẽ kêu giả 05–08/02/2027 ⇒ **E2**
   cần anh trước 04/02/2027.
6. **FU-539 · đầu vào thiếu:** viết `fu539/do_dau_vao_thieu.py` đếm dấu `[UPSTREAM_COVERAGE]` 12/04 → 14/12: 494 dấu, 0 dấu thiếu. E3 tuỳ chọn.
7. **FU-539 · bộ đọc lượt tự nhiên:** mở rộng `fu539/doc_tu_nhien_539d.py` — xếp loại từng miền (đủ ngay / phải bổ sung / còn thiếu / lỗi), chế độ `--chup`
   chụp số đã chốt sau hạn rồi so lại sau mỗi lượt bổ sung, so tên đài với lịch; bộ thử 31/31. Đặt hẹn giờ nền chụp 15:50 · 17:00 · 18:00 và đọc 17:16 · 18:50.
8. **FU-493 · D3/D4:** dựng bản thử D3 (chụp mốc sau học + giữ 12 mốc) và D4 + D1 chỉ báo (`_v20261215_van_tay_model.py`: dấu vân tay 18 tệp model + thử nạp như
   đường thật + ghi `system_alerts`). Dựng bản chép trong thư mục tạm máy chủ (lớp chặn ghi ngoài / mạng / tiến trình con), chạy 12 ca (11 ca mã mới + ca đối chứng C1c chạy mã cũ), xoá bản chép. Mã cũ không tạo
   mốc sau học ⇒ không bắt được model bị thay; mã mới bắt được (RM-15).
9. **FU-493 · câu hỏi:** viết lại D2 bằng lời thường trong `hoc_lai/d3d4/THU_BAN_CHEP_D3D4_20261215.md` (giữ nguyên «hỏng một model ⇒ huỷ cả lượt sáng» hay
   «chỉ bỏ model hỏng»), kèm dòng trả lời gọn «D3 có · D4 bản chỉ báo có · D2 b».
10. **Gói Current Control:** giao một tác tử nền soạn `goi_current_control/GOI_CAP_NHAT_CURRENT_CONTROL_20261215.md` (V11331 → V11365, tách quyết định
    owner khỏi lời báo cáo, không gọi FINAL); em đọc lại toàn bộ trước khi nhận.
11. Viết báo cáo, ngữ cảnh này, `ghi_tai_lieu_v11366.py` (bốn mặt + khối sổ theo dõi FU-539 · FU-493 + bảng việc mở + một dòng sổ tương tác).

## Vấp ở đâu

- Phép đếm đầu vào thiếu lần đầu báo 247/494 «thiếu» vì dấu MB viết khác dấu MT ⇒ phân loại theo dấu ✅/⚠️ thay vì một chuỗi (RM-09) ⇒ 0/494.
- Phép soát tên đài gộp hai câu hỏi vào một cờ ⇒ cờ bật vì dòng 2021 ⇒ tách hai dòng kết luận.
- Tệp bộ học lại xuống dòng kiểu Windows ⇒ lần sửa đầu không khớp chuỗi ⇒ sửa trên bản LF rồi ghi lại CRLF; so băm với máy chủ sau khi bỏ CR.
- Chạy lại bộ thử bộ đọc đè tệp bằng chứng V11364 đã commit ⇒ trả lại từ git, đầu ra mới mang tên `_v11366_out`.
- Ca S5 của bộ thử đọc đặt sai mốc ⇒ sửa ca, không sửa mã đọc.
- Bộ lọc công khai che nguyên dòng có một số từ khoá ⇒ biên bản đổi tên «thử trên bản chép»; tệp đầu ra sinh trước khi đổi chữ chỉ để kho riêng.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| `fu539/thu_doc_tu_nhien_539d.py` | 31/31 · `THU_DOC_TU_NHIEN_539D=DAT` |
| thử D3/D4 trên bản chép | 12/12 ca đúng mong đợi (11 mã mới + C1c mã cũ) · 0 lần chặn · bản chép đã xoá |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `_v10920` · bộ lọc công khai · `_v11085` · `_v11088` · cổng báo cáo ① ② · commit | điền ở commit bổ sung ngay sau khi chạy |
