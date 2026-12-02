# V11242 — FU-289: rà 34 mục treo không hạn — 12 đóng · 16 giữ có hạn · 6 chờ owner (02/12/2026)

> Phiên: 02/12/2026 ~14:05 → ~14:25 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS**

## 1. Tóm tắt

Mục theo dõi treo mà không có hạn thì không bao giờ bị báo quá hạn — «rơi rớt» vô hình (FU-289). Bản này rà 34 mục như vậy, mỗi mục một kết cục có căn cứ:
12 đóng (2 đã làm · 8 đã bị quyết định sau thay · 2 gộp), 16 giữ với hạn thật, 6 chờ owner trả lời (hạn 09/12). Sau đợt này không còn mục treo nào không hạn,
và không mục nào quá hạn.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. FU-458 đã sửa ở V11228; FU-416 đã vá trong mã từ 21/08 — chỉ nhãn trong sổ chưa cập nhật.
2. `main.py:9779` danh sách dự phòng `_CANONICAL_OUTPUT_MODELS` (chỉ dùng khi không nạp được registry) lại lệch đội hiện hành — gộp vào FU-413.
3. Hook commit của Claude Code còn thiếu ba cổng mà Cursor có — gộp vào FU-441.
4. Sáu mục Câu D (kiểm sống) đặt hạn 03/12 — đúng ngày kiểm sống FU-506.

## 4. Hướng xử lý và vì sao chọn

Không đóng mù (QD-071) và không clear vội (QD-066 (2)): mục nào lý do còn suy luận thì giữ với hạn, mục nào cần owner thì hỏi. Hạn theo mức ưu tiên thật (RM-06):
kiểm sống 03/12 · công cụ / đo chỉ đọc 09–16/12 · đụng mã đang phục vụ ⇒ cửa sổ bảo trì (đề xuất 13/12).

## 5. Đã làm gì (CODE_DID)

- ĐÓNG — đã làm: 2
- ĐÓNG — đã bị thay: 8
- ĐÓNG — gộp: 2
- GIỮ — agent làm, có hạn: 16
- GIỮ — chờ owner, hạn 09/12: 6

Bảng đủ: `evidence/BANG_KET_QUA_V11242.md`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| sự thật kiểm tại chỗ trước khi ghi (`assert` 5 phép) | ĐẠT |
| 34/34 mục mỗi mục đúng một kết cục | ĐẠT |
| bộ đọc sổ sau ghi: quá hạn · không hạn · mồ côi · thiếu mã đọc | 0 · 0 · 0 · 0 |

## 7. Vướng vấp

1. **Hook commit chặn một lần** (02/12 ~14:03): cổng `_v11088` thước TW-003 bắt dòng FU-300 của bảng kết quả — tên thước đứng cạnh dòng FU-164 có số pp / z nên cổng đọc thành tuyên bố hiệu quả thiếu cửa sổ. Sửa nguyên nhân, không bỏ qua cổng: câu FU-300 thêm mệnh đề «câu hỏi phạm vi, không phải tuyên bố hiệu quả» và dẫn chỗ đã đo đủ hai vế trong cửa sổ / ngoài cửa sổ chọn (RM-18 · V11073); sửa đủ 6 chỗ chứa câu (bộ ghi, hai bảng, hai báo cáo, khối FU-300 trong sổ theo dõi); chạy lại `_v11088` + `_v11085` sạch.
2. **Bảng bằng chứng công khai** lúc dựng còn chi tiết hạ tầng ở dòng FU-387 — thay bằng «(hạ tầng máy chủ — chi tiết ở kho riêng)» trước commit (luật kho công khai); bản đầy đủ ở kho riêng.
3. Đã tránh cụm «quá hạn DD/MM» trong tiêu đề khối — bài học V11233.

## 8. Gỡ về

`git revert` commit V11242 (khối mới chỉ thêm ở đầu sổ).

## 9. Theo dõi tiếp

**6 câu hỏi owner (hạn 09/12):**

- **FU-300** — Kiến trúc mined_rules 3 bước — gắn Câu 14b «gỡ dây chuyền luật» (QD-086 C14) owner chưa trả lời: làm hay đóng? (Câu hỏi phạm vi, không phải tuyên bố hiệu quả; số đo luật khai mỏ đủ hai vế trong cửa sổ / ngoài cửa sổ chọn đã có ở RM-18 · V11073.)
- **FU-383** — Mâu thuẫn «P2 ↔ QD-053» (PHASE-FIRST đã bỏ 25/06): còn cần không sau QD-085 / QD-087 — đóng được không?
- **FU-390** — Mục này là luật đứng «CẤM đóng hàng loạt, rà theo nhãn» (cổng C26) — chuyển sang `STANDING_RULE` (không hạn, như 5 mục QD-054) không?
- **FU-399** — Việc giao diện anh nêu 09/08 trên /filter (tab tổng quan) + khối «Số Gan — MN» — còn muốn làm không, sau khi gan đã gỡ khỏi prompt?
- **FU-461** — Sự kiện kích hoạt đã xảy ra (đổi prompt Câu D-2, 02/12): gỡ khối «10B. OWNER ANTI-TRAP DOCTRINE» không? (QD-085 G1 đã đóng phép đo đối chứng đi kèm)
- **FU-497** — Trang /review (/filter): «Tỷ lệ trúng 76,6%» · nhãn «Mạnh» không đặt cạnh nền · «rolling 90 ngày» sai — sửa chữ (không đổi số) hay gỡ trang (cùng Câu 14b)?

FU-289 phần còn lại: cổng chặn mục treo mới không hạn (hạn 09/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 5 sự thật kiểm tại chỗ (mục 3) | mã kho riêng |
| `DOC_SAID` | 34 mục treo không hạn | `docs/FOLLOW_UP_TRACKER.md` (kho riêng) |

**Lệch giữa các lớp:** FU-458 · FU-416 (`DOC_SAID` treo ≠ `CODE_DID` đã sửa) — đã đóng.

TanPhatAI cần làm: đồng bộ 34 kết cục (bảng `evidence/BANG_KET_QUA_V11242.md`) vào sổ của TanPhatAI; theo dõi 6 câu hỏi owner hạn 09/12.
