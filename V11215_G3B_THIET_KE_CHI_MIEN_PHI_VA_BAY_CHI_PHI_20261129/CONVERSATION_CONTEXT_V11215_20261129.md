# CONVERSATION CONTEXT — V11215 · G3b thiết kế + bẫy chi phí QD-061[3] · 29/11 12:25 → ~14:05 ICT

## 1. Owner nói gì — nguyên văn

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* | XÁC_NHẬN + YÊU_CẦU |
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* | YÊU_CẦU |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* | YÊU_CẦU |
| 29/11 ~13:4x | *«trang demo anh khong xem được toàn code không ah em không có giao diện ⏎ mật khẩu root là gi phải làm sao em? ⏎ Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã»* | CHIA_SẺ + HỎI + ĐỔI_ƯU_TIÊN |

## 2. Thứ tự thật

1. ~12:25 — khởi chạy đợt G3b (4 góc tìm hiểu → thiết kế → 2 phản biện), chỉ đọc.
2. Phiên bị ngắt; 13:22 chạy tiếp từ bộ nhớ đệm; ~13:55 xong.
3. Phản biện nêu script lane A/B gọi API thẳng ⇒ đọc mã: phép kiểm QD-061[3] chạy không tham số = gọi API thật.
4. Chạy khô ⇒ `DRY_OK`; chạy nhánh thật trong lớp vỏ chặn mạng ⇒ 0 lần ra mạng (thiếu thư viện gọi model ở máy dev).
5. Đổi phép kiểm sang `--report` (giữ lệnh cũ) ⇒ bộ kiểm sổ QD-061 4/4, 0 TRÔI.
6. Bốn mặt (seq 529) ⇒ commit `00e315f`; lưu bản thiết kế đầy đủ ở kho riêng `1d46bb8` ⇒ báo cáo này (bản tóm tắt, lược chi tiết bảo mật).

## 3. Điều quan trọng nhất cho người đọc sau

- G3b là thay đổi lớn trên đường official: chạy khô trước, owner quyết sau — chưa có gì đổi trên VPS.
- Không có lượt gọi API trả phí nào từ máy dev qua phép kiểm QD-061[3] (đo được); từ nay phép đó chỉ đọc.

## 4. Cổng báo cáo

`_v11088_cong_cua_so_chon.py --tep` · `_v11085_cong_rut_lai.py --tep` · `_v11083_sinh_dieu_huong.py` · `_v10921_report_gate.py` ① toàn dải và ② `V11215` —
chạy sau khi viết hai tệp này (kết quả trong phản hồi cuối của agent).

## 5. Vấp ở đâu

- Phiên bị ngắt — chạy tiếp bằng bộ nhớ đệm, không mất kết quả.

## 6. Điều CỐ Ý không làm

- Không chạy khô G3b khi kế hoạch còn lỗi CHẶN.
- Không chạy lane A/B ở chế độ thật để «xem có gọi không» — chỉ chạy trong lớp vỏ chặn mạng.
- Không đưa chi tiết hạ tầng/bảo mật lên kho công khai.

## 7. Câu phải nhớ

Một phép KIỂM không được phép có tác dụng phụ. Phép kiểm nào chạy script ở chế độ thật thì mỗi lần kiểm là một lần làm thật — kể cả tốn tiền.
