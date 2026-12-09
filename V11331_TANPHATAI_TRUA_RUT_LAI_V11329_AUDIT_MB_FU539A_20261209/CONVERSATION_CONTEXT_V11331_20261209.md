# CONVERSATION_CONTEXT V11331 — 09/12/2026 trưa (owner chuyển bài TanPhatAI thứ ba)

## Nguyên văn owner

- 09/12/2026 ~12:00: *"Xem dùm anh"* — kèm bài TanPhatAI dán vào tin (đối chiếu V11325–V11329). Nguyên văn bài: `evidence/BAI_TANPHATAI_0912_TRUA_NGUYEN_VAN.md`.

Lời owner chỉ có một câu. Bài TanPhatAI có khối «Chỉ thị đề xuất cho agent code» nhưng tự ghi «Em chưa gửi chỉ thị cho agent code» ⇒ agent không coi đó là chỉ thị
owner, không mở mã QD mới; làm phần trong quyền đã có (QD-100 + lời owner 06/12 ~23:55).

## Agent đã làm gì

1. Đọc lại V11329: đúng là bốn chỗ nói rộng hơn phép đo ⇒ RL-115 (sổ rút lại + ghi chú đúng chỗ ở bản riêng + công khai, thử chặn 5/5).
2. Tra /choi thiếu ngày trên DB máy chủ (chỉ đọc): MN 19 thứ Bảy (luật nghỉ T7); MT 13 · MB 12 ngày trong 01/08 → 10/10.
3. FU-539a: tác tử con tìm công bố gốc của công ty XSKT 5 tỉnh — em tự kiểm lại (xem 4 ảnh có dấu, tìm chuỗi trang Kiên Giang, băm tệp): 5/5 khớp giá trị đúng; tải lại
   15 trang tổng hợp, lưu nguyên + băm; tra lược đồ + điểm đọc nhạy với id / giờ ghi; thử UPDATE tại chỗ trên bản chép 16/16; viết hồ sơ bổ sung + phiếu sửa bản 2.
4. Audit MB phần 1: đọc mã đường MB; đồng bộ DB (12:27); đo phép cộng liên miền 130 ngày (đổi hạng 1 LSTM MB 127/130); chạy lại suy luận LSTM 19/11 trên máy chủ (thư mục
   tạm, chỉ đọc) — không khớp tuyệt đối ⇒ dừng ở bước 0; dựng phản thực tế FINAL 19/11 từ số đã lưu (bước 0 khớp): đuôi đúng ⇒ 87 ⇒ RL-116.

## Vấp ở đâu

- Lỗi của chính em ở V11329 (kết luận «không có lỗi riêng ở đường MB» khi FU-494 đang mở) — rút lại.
- Chạy lại LSTM 19/11: lệch ≤ 0,0046 dù đã cố định «hôm nay», thử 8 hạt giống hash, kiểm mã / model / dữ liệu — nguyên nhân chưa rõ, ghi vào FU-541.
- Lần đầu bước 0 smart-ensemble báo «không khớp» — phép so của em đem 15 số so với 10 số đã lưu; sửa phép so (10 số đầu khớp).
- Thử chặn RL-116 lần đầu «LỌT» vì câu thử tự chứa từ khoá «sai —» — sửa câu thử.
- Giao việc cho tác tử con ghi nhầm thứ của 11/10 và 18/10 — đã đính chính kịp.
- Heredoc làm hỏng dấu gạch chéo khi thay chữ trong tệp Python — dùng công cụ sửa tệp.
