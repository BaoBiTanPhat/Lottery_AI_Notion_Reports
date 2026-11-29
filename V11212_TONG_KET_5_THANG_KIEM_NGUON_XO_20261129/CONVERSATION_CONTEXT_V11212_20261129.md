# CONVERSATION CONTEXT — V11212 · Tổng kết 5 tháng + kiểm thẳng nguồn kết quả xổ · 29/11 11:28 → ~12:15 ICT

## 1. Owner nói gì — nguyên văn

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 29/11 ~11:28 | *«kiểm tra phân tích đánh giá tiếp các ngày qua sau khi add tiền vào bô sung model. Và phân tích tổng quan , toàn lực hơn nữa đề xuất xử lý mạnh mẻ tinh gọn chuẩn xác hơn nữa . hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh»* | YÊU_CẦU + CHIA_SẺ |

## 2. Thứ tự thật

1. 11:28 — chạy kiểm đầu phiên (1 mục đến hạn: FU-463 mật khẩu root). Ghi lời owner vào sổ tương tác.
2. Đọc lại đúc kết 27/11, QD-084, FU-464, ghi nhớ «chi phí không phải tiêu chí chọn», «luôn ra số». Tra sổ: owner nạp tiền 25/11 ~13:12.
3. Soát dữ liệu: `lottery_results` 2020–2026; tìm nhãn miền sai 2020–2021; bảng tiền `/choi`; không có sổ chi phí API.
4. 11:36 — `_v11212_tong_ket.py` lượt đầu: sau nạp · tiền theo tháng · tái lập đúc kết 27/11 (6/6 khớp).
5. Số lượt gọi AI lệch số 27/11 ⇒ tìm định nghĩa gốc: 56,3 = dòng thô; cùng thước thì khớp. Không rút lại.
6. Viết `_v11212_kiem_nguon_xo.py`; thử trên số GIẢ LẬP (sạch ×2, cài «lô rơi» ×1) — bắt đúng; thêm phép gộp 3 miền, thử lại.
7. 11:44:18 — commit + đẩy `f819ed0` (đăng ký trước) ⇒ 11:44:40 chạy số thật: `KHONG_CO_QUY_LUAT_KHAI_THAC`.
8. Thêm mục [6] (`/choi` hiển thị vs thật) và [7] (đánh tiếp như cũ thì sao) vào script tổng kết; đếm crontab (73 · 54 theo tên).
9. Ghi bốn mặt (seq 526) + FU-464/468/466/467 + đúc kết §6 ⇒ commit ⇒ báo cáo này.

## 3. Điều quan trọng nhất cho người đọc sau

- Không còn câu hỏi «phương pháp nào sẽ nâng tỉ lệ trúng»: nguồn kết quả xổ 7 năm không có quy luật khai thác được — kể cả các kiểu hệ đã dùng.
- Lời/lỗ của hệ là thiệt 2% cộng may rủi. Tháng lời là may (P ≈ 44%), không phải tín hiệu.
- Con số lời trên trang `/choi` cao hơn số thật vì là số trong cửa sổ chọn (FU-468).
- Mọi đề xuất trong gói GỌN **chưa làm** — chờ owner từng mục.

## 4. Cổng báo cáo

`_v11088_cong_cua_so_chon.py --tep` · `_v11085_cong_rut_lai.py --tep` · `_v11083_sinh_dieu_huong.py` · `_v10920_decision_ledger.py` ·
`_v10921_report_gate.py` ① toàn dải và ② `V11212` — chạy sau khi viết hai tệp này (kết quả trong phản hồi cuối phiên của agent).

## 5. Vấp ở đâu

- Lệch số lượt gọi AI (23,2 vs 56,3) — hai thước khác nhau, không phải số sai.
- Khoảng tin cậy mức họ quá rộng cho từng miền ⇒ thêm phép gộp — sửa trước khi đăng ký, chỉ thấy số giả lập.

## 6. Điều CỐ Ý không làm

- Không đổi runtime, không đụng `/du-doan` · `/choi` · roster · giao diện — đường dự đoán đóng băng (QD-084); mọi thay đổi chờ owner.
- Không suy đoán số tiền API đã tiêu — hệ không ghi; không hỏi owner đơn giá (luật owner 02/09).
- Không đào lỗi bộ đài lane MN (lẫn đài miền Trung) — lane thử nghiệm, đề xuất để nghỉ.
- Không gộp «luôn đánh đủ» với «theo khuyến nghị» — khuyến nghị trước 28/11 ghi sau giờ xổ, không tính lại sạch được.

## 7. Câu phải nhớ

Trước khi đo xem một phương pháp có đoán được không, hỏi xem **đối tượng** có đoán được không. Câu thứ hai rẻ hơn câu thứ nhất hàng trăm lần,
và nếu nó trả lời «không» thì câu thứ nhất không cần hỏi.
