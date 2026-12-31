# CONVERSATION_CONTEXT — `V11410` (`2026-12-31 23:57 VN`)

- **Yêu cầu gốc của Owner (`2026-12-31 23:45:00+07:00`, đã ghi nguyên văn vào `docs/SO_TUONG_TAC_OWNER.md`):**
  1. Giữ đúng `1` kỳ `MN 2027-01-01` đã lên lịch (`0` lịch lặp trên `srv2277540`), nộp đủ biên nhận `seal < 15:45`, `Final A` cùng kỳ, `BT/ST` theo mẫu số hợp lệ (không ép `ST` thiếu khóa vào mẫu) và chi phí thực tế.
  2. **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.** *(Rút mọi đề xuất chuyển máy khỏi danh sách ưu tiên.)*
  3. Rút lại câu *«0/153 lượt chiều chạy trước nguồn»* trong `V11409` (`5cb3e72`) theo `PRJ-RETRACTION-001` → báo `0 / N_obs` kèm nguyên nhân các ngày thiếu log.
  4. Thử nghiệm cơ chế đếm `PP-1` (`cứu vs mất` trên `437` ô).
  5. Lô prompt `\$3,00` không chặn kỳ Hermes (đổi Gemini gắn nhãn `THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ`).
  6. `Retrain 03/01` xử lý riêng (kiểm `RO` `git apply --check` bản vá `3` tệp trên mã `vietnix` hiện tại).
- **Ranh giới đã giữ:** `\$0,00` API trả phí · `0` sửa `web/` · `0` ghi `vietnix` · `0` lịch lặp / `gen_out=0` trên `srv2277540` · `0` `git push` kho mã nội bộ · `26/26` mã `Mục 7.A` (`0` đóng).
- **Tệp công khai:** `REPORT_V11410.md` + `evidence/` (`5` JSON sạch gồm kết quả phản biện mù Đội 4; `0` `.py`/`.diff`).
