# CONVERSATION CONTEXT — V11213 · Gói GỌN được duyệt · 29/11 12:06 → ~12:55 ICT

## 1. Owner nói gì — nguyên văn

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* | XÁC_NHẬN + YÊU_CẦU |
| 29/11 ~12:35 | *«Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?»* | HỎI + XÁC_NHẬN + YÊU_CẦU |

## 2. Thứ tự thật

1. 12:07 — lấy crontab VPS (73 dòng, 38 script) ⇒ khởi chạy đợt soát G2 song song (mỗi script một agent, phản biện hai chiều, soát chéo guard).
2. Ghi sổ tương tác; tra QD-084 + bộ kiểm sổ (`chay_lenh` nhận tham số).
3. Cổng K4 + 3 ca thử ⇒ 11/11; thử trên git thật (tệp shadow giả + mục đăng ký giả) ⇒ chặn đúng ⇒ khôi phục, so byte sổ đăng ký.
4. Luật khoản 5 ở 4 mặt sửa tay ⇒ sinh lại AGENTS/GEMINI ⇒ hai cổng sáu mặt đạt.
5. QD-085 (chạy khô ⇒ ghi an toàn) ⇒ bộ kiểm sổ 0 TRÔI.
6. Demo `/choi`: script dữ liệu chỉ đọc trên VPS ⇒ HTML ⇒ chạy JS với DOM giả ⇒ chụp bằng trình duyệt không giao diện ⇒ sửa làm tròn.
7. Khởi chạy đợt tìm hiểu G3b song song; công cụ crontab chạy khô trên VPS.
8. 12:35 owner trả lời Câu 2/3 ⇒ áp vào demo; Câu 1 ⇒ V11214.
9. Bốn mặt (seq 527) ⇒ commit `acf6816` ⇒ đẩy ⇒ báo cáo này.

## 3. Điều quan trọng nhất cho người đọc sau

- «Đóng hẳn» có cổng máy: thử nghiệm mới nào cũng cần owner duyệt mã QD (K4).
- Chưa có gì đổi trên VPS: crontab, roster, `/choi` sống vẫn như cũ cho tới khi soát/chạy khô/owner xem demo xong.
- Không nạp thêm tiền API.

## 4. Cổng báo cáo

`_v11088_cong_cua_so_chon.py --tep` · `_v11085_cong_rut_lai.py --tep` · `_v11083_sinh_dieu_huong.py` · `_v10921_report_gate.py` ① toàn dải và
② `V11213` — chạy sau khi viết hai tệp này (kết quả trong phản hồi của agent).

## 5. Vấp ở đâu

- Một lệnh thay chuỗi không khớp ⇒ sửa bằng công cụ sửa trực tiếp.
- Demo v1 làm tròn mất số nhỏ ⇒ hiển thị 2 chữ số.

## 6. Điều CỐ Ý không làm

- Không dừng job cron nào trước khi soát xong người đọc và guard phụ thuộc.
- Không đổi roster QD-080 / sàn §59 (G3b) — chạy khô trước.
- Không đổi trang `/choi` sống — Câu 1 chưa chốt.

## 7. Câu phải nhớ

Duyệt một gói không có nghĩa là làm mọi mục cùng lúc: mỗi mục mang điều kiện của chính nó (soát trước, chạy khô trước, demo trước) — điều kiện đó
là một phần của thứ owner đã duyệt.
