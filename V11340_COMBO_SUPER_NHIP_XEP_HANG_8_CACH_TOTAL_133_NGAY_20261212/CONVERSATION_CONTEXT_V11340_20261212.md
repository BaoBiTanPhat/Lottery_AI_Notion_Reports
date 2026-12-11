# CONVERSATION_CONTEXT V11340 — 12/12/2026 rạng sáng

## Nguyên văn owner

- 12/12/2026 ~01:10: *"Vậy combo super thì sao? nó trộn giữa AI và ML bị sếp hạng như thế nào mà total  lại vẫn chọn ML, total được xếp hạng hàng tuần hay hàng ngày hàng tháng như thế nào em xem kỹ lại còn phương pháp total nào tăng final lên không em?"*

## Agent đã làm gì

1. Ghi lời owner vào `docs/SO_TUONG_TAC_OWNER.md` (nguyên văn, nối thêm).
2. Đọc mã `combo_super.py` (`_cham_diem_du_tuyen` · `run_combo_super`) và chỗ FINAL lấy trọng số (`main.py:9919-9920`, 30 ngày).
3. Khai 8 cách tính total trong đầu tệp `chi_thi_1212/so_cach_total_1212.py` TRƯỚC khi chạy; chạy (chỉ đọc máy chủ): tiền thước G6 bạch thủ, dải ngẫu nhiên, hai nửa, combo-super chọn model nào 05 → 11/12 (nhật ký).
4. Vẽ biểu đồ tiền cộng dồn + giải phẫu (bỏ 1 · 2 ngày lời đậm nhất) bằng `uv run --with matplotlib`; xem ảnh trước khi gửi.

## Vấp ở đâu

- Dải ngẫu nhiên trên biểu đồ bản đầu giả định cố định 54 đuôi/ngày — sửa theo số đuôi thật, vẽ lại.
- Câu liệt kê model combo-super chọn bản nháp sai 2 chỗ (xgboost MN 6/7 → 5/7; MB claude không đứng đầu 10/12) — soát lại với nhật ký trước khi ghi.
