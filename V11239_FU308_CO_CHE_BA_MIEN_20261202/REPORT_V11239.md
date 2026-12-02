# V11239 — FU-308: bảng «Cơ chế ra số ba miền» đọc từ mã · V10770 đánh dấu ĐÃ BỊ THAY — chỉ tài liệu (02/12/2026)

> Phiên: 02/12/2026 ~13:50 → ~14:05 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS**

## 1. Tóm tắt

Cơ chế ra số của ba miền khác nhau, nhưng chưa có một chỗ nào ghi gọn và đúng với mã hiện hành; mô tả cũ V10770 («MB đầu tháng dùng sameday, còn lại D-1»)
đã không còn chạy từ 01/08. Bản này thêm một bảng ba miền vào PLAYBOOK §1 — mỗi ô trỏ dòng mã — và đánh dấu V10770 «ĐÃ BỊ THAY».

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. `scheduler.py:6133` `_rerun_free_models_after_scrape`: sau KQ MN chỉ chạy lại MB (MT bỏ, V10766); sau KQ MT chạy lại MB; chỉ 7 model không token, không gọi AI.
2. `save_prediction` ghi đè `main_numbers` và đẩy số cũ sang `pre_result_numbers` («Trước KQ»).
3. Prompt AI khai nguồn đúng từng miền: MN chỉ D-1 · MT thêm MN(D) · MB thêm MN(D), MT(D) (`gpt_analyzer.py:4201 · 4217 · 4068`).
4. Lớp ghi đè: chỉ còn V10640 MN bật; V10767 (nền của V10770) tắt.

## 4. Hướng xử lý và vì sao chọn

Đặt bảng ngay dưới bảng «Nhịp ngày HIỆN HÀNH» (V11230) để giờ chạy và cơ chế nằm một chỗ; ô nào cũng trỏ dòng mã để người đọc kiểm lại được.

## 5. Đã làm gì (CODE_DID)

PLAYBOOK §1 +1 bảng · SSOT § V10770 + CHANGELOG § V10770 +ghi chú «ĐÃ BỊ THAY» · FU-308 `CLOSED_PASS`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| 12 dòng mã căn cứ còn đúng nội dung (`assert`) | ĐẠT |
| chỉ chèn (dòng cũ giữ nguyên) | ĐẠT |

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

`git revert` commit V11239.

## 9. Theo dõi tiếp

FU-494 (6) — MB học bằng MT hôm trước nhưng dự đoán lượt chạy lại dùng MT cùng ngày (lệch đặc trưng học / dự đoán) — cửa sổ bảo trì (C12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 12 dòng mã nêu ở mục 3 | `web/backend/` (kho riêng) |
| `DOC_SAID` | V10770 mô tả cơ chế MB cũ | SSOT § V10770 (đã gắn «ĐÃ BỊ THAY») |

**Lệch giữa các lớp:** `DOC_SAID` (V10770) ≠ `CODE_DID` — đã đánh dấu.

TanPhatAI cần làm: đồng bộ bảng «Cơ chế ra số ba miền» (PLAYBOOK §1) vào sổ của TanPhatAI; FU-308 đóng.
