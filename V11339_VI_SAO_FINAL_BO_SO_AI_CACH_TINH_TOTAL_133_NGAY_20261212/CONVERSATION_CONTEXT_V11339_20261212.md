# CONVERSATION_CONTEXT V11339 — 12/12/2026 rạng sáng

## Nguyên văn owner

- 12/12/2026 ~00:54: *"May rủi ah? Sao các model AI dự đoán chuẩn nhiều hit ko lấy , total cách gì ? các model ML dự đoán sai lại chọn. Kiểm tra kỹ dùm anh nha em"*

## Agent đã làm gì

1. Ghi lời owner vào `docs/SO_TUONG_TAC_OWNER.md` (nguyên văn, nối thêm).
2. Đọc mã chấm FINAL `main.py` `generate_final_bundle` (cổng BT/WR 30 ngày · trọng số BT 30 ngày chuẩn hoá · strength/10 · nhãn · lane · vị trí) và `database.get_model_bt_rates`.
3. `chi_thi_1212/ai_ml_final_1212.py` (chỉ đọc máy chủ): phiếu từng model + điểm đã lưu 05 → 11/12; tỉ lệ bạch thủ AI / ML / FINAL 133 · 30 · 14 ngày so nền; ngày ≥ 2 AI đồng thuận.
4. `chi_thi_1212/giai_thich_diem_1112.py`: nhân lại từng thừa số của phiếu cho 48 / 78 (MN 11/12) và 87 / 78 (MT 10/12) — khớp điểm lưu, 0 lệch.
5. `chi_thi_1212/cong_loai_phieu_0511.py`: đọc đúng khoá loại phiếu — 0 model bị loại 05 → 11/12.

## Vấp ở đâu

- `score_breakdown` là danh sách, không phải từ điển — sửa phép đọc.
- Mục A đọc sai tên khoá loại phiếu — viết phép đọc đúng khoá trước khi ghi câu «không model nào bị loại».
