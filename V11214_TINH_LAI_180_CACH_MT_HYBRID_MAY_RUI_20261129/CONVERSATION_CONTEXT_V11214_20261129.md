# CONVERSATION CONTEXT — V11214 · Tính lại 180 cách chọn số · 29/11 12:35 → ~13:45 ICT

## 1. Owner nói gì — nguyên văn

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 29/11 ~12:35 | *«Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?»* | HỎI + XÁC_NHẬN + YÊU_CẦU |
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* | YÊU_CẦU |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* | YÊU_CẦU |

## 2. Thứ tự thật

1. 12:40 — kiểm kê nguồn số: 83 tên lane, ~70 đủ ngày; viết `_v11214_so_sanh_phuong_phap.py` (A–E), chạy 12:42.
2. 12:43 — thấy MT_HYBRID_V1 lời cả hai nửa ⇒ kiểm rò: số khoá `/choi` nằm trong số lane trước xổ 85/85; không chèn bù.
3. 12:45 — sửa nền lệch ngày (chỉ tương lai), thêm thống kê hai nửa; ~12:50 báo owner qua chat số «132 ngày, +109,8tr, khoảng 4%» (sau này phát hiện có lỗi đọc số).
4. 12:47 — khởi chạy kiểm độc lập 5 agent (tính lại · rò dữ liệu · mô phỏng · lịch sử · phán quyết).
5. Phiên bị ngắt; 13:22 chạy tiếp ba đợt kiểm từ bộ nhớ đệm.
6. ~13:28 — agent bắt lỗi đọc số «05»; vá `so()`; chạy lại V11212 ⇒ 164 dòng y hệt; thêm [F] khối chưa nhìn + [G] mô phỏng vào script, chạy lại 13:28:58.
7. Phán quyết `MAY_RUI`; cập nhật demo mục 3; bốn mặt (seq 528) ⇒ commit `020c978` ⇒ báo cáo này.

## 3. Điều quan trọng nhất cho người đọc sau

- Không cách chọn số nào trong hệ lời thật; cách lời nhất là mức may thường gặp khi so 180 cách.
- `MT_HYBRID_V1` không gian lận nhưng không lặp lại ở 7 tuần chưa nhìn ⇒ không đánh tiền theo nó. Muốn chắc: theo dõi trên giấy 143 ngày (cần owner duyệt QD).
- Số «132 ngày / khoảng 4%» báo qua chat ~12:50 là SAI do lỗi đọc số — số đúng ở báo cáo này.

## 4. Cổng báo cáo

`_v11088_cong_cua_so_chon.py --tep` · `_v11085_cong_rut_lai.py --tep` · `_v11083_sinh_dieu_huong.py` · `_v10921_report_gate.py` ① toàn dải và ② `V11214` —
chạy sau khi viết hai tệp này (kết quả trong phản hồi cuối của agent).

## 5. Vấp ở đâu

- Lỗi đọc số chuỗi trần «05» trong hàm dùng chung — chỉ lộ ra khi đọc bạch thủ của lane (official đọc bằng đường khác).
- Hai nền thống kê bản đầu có lỗi phương pháp (lệch về quá khứ; lần lệch không hợp lệ) — đã sửa trước khi công bố.
- Lệnh thay chuỗi không khớp một lần — dùng công cụ sửa trực tiếp.

## 6. Điều CỐ Ý không làm

- Không khuyên đánh tiền theo lane lời nhất.
- Không tự dựng phép theo dõi tiến cho MT_HYBRID_V1 — cần owner duyệt mã QD (cổng K4).
- Không đổi trang `/choi`, crontab, roster — chờ owner chọn Câu 1 và kết quả soát G2/G3b.

## 7. Câu phải nhớ

So 180 cách thì luôn có một cách «lời đẹp». Câu hỏi đúng không phải «cách nào lời nhất» mà «cách lời nhất có lời hơn mức may thường gặp khi so 180 cách
không» — và «nó có lời lại ở chỗ chưa ai nhìn không».
