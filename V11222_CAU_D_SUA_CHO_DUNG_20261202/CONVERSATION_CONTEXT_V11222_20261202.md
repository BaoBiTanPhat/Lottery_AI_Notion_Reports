# CONVERSATION CONTEXT — V11222 · Câu D «sửa cho đúng» đã cài (QD-089) · 02/12/2026 09:13 → ~10:00 ICT

## 1. Owner nói gì — nguyên văn (giờ máy lúc gửi)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 09:13:33 | *"em tiến hành tới đâu rồi ?"* | HỎI |

Quyết định đang thi hành: **QD-089** (01/12 23:46:12 *"ok em làm theo khuyến nghị nha em , duyệt nhé em"*) khoản (3) Câu D = LÀM gói «sửa cho đúng» SAU G4,
mỗi phần chạy khô trước. Căn cứ cài ở khung gần nhất: **QD-088** (01/12 18:42:34 *"… tiến hành xử lý luôn nếu đã quyết , kéo dài làm gì cho mất thời gian
và mệt mỏi …"*).

## 2. Thứ tự thật

1. 09:13:33 — owner hỏi tiến độ. Agent đọc đồng hồ + kiểm máy chủ (chỉ đọc, 09:14): G4 sạch. Nói thật: sau khi báo G4 (~07:45) agent đã DỪNG, chưa bắt đầu
   chạy khô Câu D ⇒ bắt đầu ngay.
2. 09:15 — áp vá smart-ensemble lên `scheduler.py` bản G4 (bản G4 giữ lại để gỡ về) · dựng bản sao tách rời dịch vụ · chạy 10 phép tích hợp K0 → K9: **10/10
   ĐẠT** lúc 09:19:56 · xoá bản sao · kiểm trước bộ cài ĐẠT (09:20).
3. 09:20 → 09:28 — trong lúc chờ: soạn phép máy QD-089 (7 phép, thử hai chiều — một phép trượt sai lý do ở lần đầu, sửa) · soát §60 thấy 3 câu ở §59 sáu mặt
   luật sẽ sai sau D-1 · soạn kịch bản tài liệu · thấy AUC LSTM tụt là đúng (rò đáp án) và ghi kèm giải thích vào nhật ký học.
4. 09:28 — đọc lại nếp owner «đã quyết thì cài ở khung gần nhất» ⇒ bỏ mốc 19:30 tự hẹn, báo owner một dòng, soát bước dự đoán thử của bộ cài không ghi DB.
5. 09:29 → 09:34 — cài: 9 tệp · học lại chỉ LSTM · restart 09:31:03 · kiểm sau · 4 bảng khoá ⇒ `CAI_CAU_D_V11222=XONG`.
6. 09:34 → ~10:00 — sổ quyết định (QD-089 10/10, không mục nào trôi) · sáu mặt luật · bốn mặt version (seq 536) · sổ theo dõi (FU-506 kiểm sống cả gói;
   đóng FU-487, FU-483 bằng dữ liệu sáng 02/12) · sổ tương tác · phép kiểm sống mới (thử trên dòng mã cũ: trượt đúng) · commit `d9df0ee` · bài này.

## 3. Điều quan trọng nhất cho người đọc sau

- **Câu D đã chạy thật từ 09:31:03 ngày 02/12.** Lượt thật đầu tiên chạy mã mới: miền Trung 16:42 (prompt mới + combo mới), miền Bắc ~17:30 (ML mới) và
  17:42. Miền Nam / Trung ML mới từ 05:00 ngày 03/12.
- **Combo-super không còn gọi hãng**, không còn chạy lại ML: số AI trong combo = đúng câu trả lời chính thức của model đó. Nhật ký prompt mỗi miền-ngày phải
  còn đúng 3 lượt AI (trước đây 4–5).
- **AUC LSTM thấp hơn là đúng** — số cũ phồng vì rò đáp án; không model nào hơn ngẫu nhiên.
- **Không kỳ vọng trúng hơn** (QD-085). Đây là sửa cho hệ làm đúng điều mã viết và phép đo tái lập được.

## 4. Vướng vấp (ghi thật)

1. Báo G4 xong rồi dừng, không bắt đầu Câu D ⇒ owner phải hỏi tiến độ.
2. Phép máy mới trượt sai lý do ở lần thử đầu (thiếu khoá phiên ở thư mục thử) — sửa để trượt đúng lý do.
3. Tiến trình con Windows in theo bảng mã console — ép UTF-8.
4. Phép kiểm FU-506 ở báo cáo V11221 mục 9 không còn đúng sau D-3 — thay bằng phép «khớp hàm dựng chung», ghi lại ở FU-506.

## 5. TanPhatAI cần đọc

`docs/OWNER_DECISION_LEDGER.json` QD-089 (`kiem_code` 10 phép · `thi_hanh_cau_d`) · `docs/FOLLOW_UP_TRACKER.md` FU-506 · FU-483 · FU-487 · FU-484 · FU-485 →
FU-492 · FU-217 · FU-265 · FU-495 · `docs/SO_TUONG_TAC_OWNER.md` dòng 02/12 09:13:33 + 2 dòng CẬP_NHẬT.

TanPhatAI cần làm: đồng bộ V11222 vào sổ của TanPhatAI; theo dõi kiểm sống Câu D (FU-506: miền Trung 16:42 · miền Bắc ~17:30 / 17:42 ngày 02/12 · 05:00 ngày
03/12) và FU-484 sau 17:58 tối 02/12.
