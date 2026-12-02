# V11240 — Rà 26 quyết định tới hạn rà soát: đề xuất A đóng 16 · B giữ 6 · C hỏi owner 4 — chưa sửa sổ (02/12/2026)

> Phiên: 02/12/2026 ~13:52 → ~14:05 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS** — chỉ đề xuất

## 1. Tóm tắt

Briefing đầu phiên báo 26 quyết định tới hạn rà soát. Bản này rà từng quyết định và lập bảng đề xuất (`evidence/DE_XUAT_RA_SOAT_26_QD_20261202.md`):
16 quyết định đề xuất đóng (đã thi hành hoặc đã bị quyết định sau thay), 6 quyết định giữ với hạn rà mới hoặc ghi «luật đứng», 4 quyết định cần
owner quyết. Sổ quyết định chưa đổi — chờ owner xác nhận.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. QD-015 · QD-016 · QD-017 · QD-018 vẫn `ACTIVE` dù QD-085 G1 đã đóng hẳn mục tiêu nâng tỉ lệ trúng — hai quyết định ngược nhau cùng `ACTIVE` (RM-19).
2. QD-035 / QD-036 (khung cấm deploy, dời lịch MN) đã bị QD-086 C7 thay nhưng chưa ghi `thay_boi`.
3. Nhiều quyết định là việc một lần đã làm xong (QD-024 · 026 · 032 · 034 · 039) — kiểm thi hành: `main.py:1707` đọc `v_final_bundles_that` (QD-034).
4. `_v11004_chong_quen.py` (QD-040) không còn trong lịch chạy (PLAYBOOK §1).

## 4. Hướng xử lý và vì sao chọn

Chỉ đề xuất, không sửa sổ: §56 — quyết định cũ hơn 30 ngày phải xin xác nhận; QD-066 (2) — việc dọn sổ «để lâu cho rõ, cấm clear vội».

## 5. Đã làm gì (CODE_DID)

Bảng đề xuất 26 dòng (mỗi dòng có căn cứ) · FU-509 (owner xác nhận, hạn 09/12).

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| đếm nhóm A / B / C trong bảng = 16 / 6 / 4 (`assert`) | ĐẠT |
| sổ quyết định không đổi | ĐẠT (bản này không ghi sổ) |

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

Không áp dụng — chỉ thêm tài liệu đề xuất; `git revert` nếu cần.

## 9. Theo dõi tiếp

FU-509 — owner xác nhận nhóm A / B / C (hạn 09/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | các quyết định QD-015 → QD-089 | `docs/OWNER_DECISION_LEDGER.json` (kho riêng) |
| `CODE_DID` | `main.py:1707` · lịch chạy PLAYBOOK §1 | mã + tài liệu kho riêng |
| `DOC_SAID` | 26 quyết định còn `ACTIVE` với hạn rà đã qua | sổ quyết định |

**Lệch giữa các lớp:** QD-015 → QD-018 `ACTIVE` ≠ QD-085 G1 — đề xuất ghi `thay_boi_mot_phan` khi owner xác nhận.

TanPhatAI cần làm: theo dõi FU-509 (owner xác nhận bảng rà 26 quyết định, hạn 09/12); chưa có gì phải đồng bộ vào sổ quyết định.
