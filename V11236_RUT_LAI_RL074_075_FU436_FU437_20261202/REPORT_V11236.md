# V11236 — RÚT LẠI tại chỗ gốc RL-074 (FU-436) · RL-075 (FU-437) — chỉ tài liệu (02/12/2026)

> Phiên: 02/12/2026 ~13:20 → ~13:40 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS**

## 1. Tóm tắt

Hai câu sai đã được rút trong sổ từ 24/08 nhưng bản công bố gốc vẫn chưa có ghi chú. Bản này gắn ghi chú tại đúng chỗ gốc, đủ bốn phần:

- **RL-074:** «`glm-5.1` có p90 = 339s, cao hơn trần 300s» (V11109) — sai. `glm-5.1` có trần riêng 840s, và 60 ngày không có sự kiện timeout nào của nó.
- **RL-075:** «Không ai ký điều đó» (V11110) — sai. Owner đã ký QD-049 (09/08) và QD-054 mục (2).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. FU-436: lời rút lại công khai đã có ở V11111 (24/08), nhưng REPORT_V11109 gốc không trỏ tới nó.
2. FU-437: lời rút lại chỉ nằm trong sổ FOLLOW_UP; không báo cáo công khai nào rút câu «không ai ký».
3. Điều đúng tra lại tại chỗ, máy kiểm (bộ ghi `assert`): mã `_v10785_late_fill.py:31-38` vẫn ghi `"glm-5.1": 840`; QD-049 / QD-054 trong sổ còn
   nguyên văn đã trích; REPORT_V11111 còn câu đo timeout.

## 4. Hướng xử lý và vì sao chọn

Chỉ chèn ghi chú cạnh câu gốc (không sửa chữ cũ), cùng bộ chèn của V11217 / V11234 (neo đúng 1 dòng).

## 5. Đã làm gì (CODE_DID)

| | chỗ gắn ghi chú |
|---|---|
| RL-074 | FOLLOW_UP khối FU-436 gốc · REPORT_V11109 §3 · CONVERSATION_CONTEXT_V11109 |
| RL-075 | CHANGELOG § V11110 · FOLLOW_UP khối FU-437 gốc · REPORT_V11110 §3.2 · CONVERSATION_CONTEXT_V11110 |

Sổ rút lại +RL-074 · RL-075; FU-436 · FU-437 `CLOSED_PASS`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| điều đúng còn nguyên tại nguồn (`assert`) | ĐẠT |
| neo đúng 1 dòng · chỉ chèn | ĐẠT |
| `_v11085` (sổ mới) + `_v11088` trên tệp công khai đã chèn | xem `evidence/` (chạy trước commit) |

## 7. Vướng vấp

Lần chạy khô đầu, phép `assert` của bộ ghi dừng trước khi chèn: em tìm câu «(2) FU-381 (B1): phương án A» ở trường `quyet_dinh` của QD-054,
nhưng câu đó nằm ở trường `nguyen_van` — sửa lời trích cho đúng trường rồi chạy lại. Neo «**Không ai ký điều đó.**» có 2 dòng trong FOLLOW_UP
(câu gốc + câu trích trong khối rút lại) — chọn neo câu liền trước ngay từ đầu.

## 8. Gỡ về

`git revert` commit V11236 ở hai kho.

## 9. Theo dõi tiếp

FU-304 · FU-377 (chèn rút lại còn lại, hạn 03/12) · FU-473 (hạn 05/12) · FU-482 (hạn 06/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-049 (00:33 09/08) · QD-054 (2) — owner đã ký giữ cổng chặn số | `docs/OWNER_DECISION_LEDGER.json` |
| `CODE_DID` | `_v10785_late_fill.py:31-38` trần riêng 840s cho glm-5.1 | mã kho riêng |
| `DOC_SAID` | V11109 · V11110 ghi ngược hai điều trên | kho công khai (đã gắn ghi chú) |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `OWNER_SAID` (RL-075) và `DOC_SAID` ≠ `CODE_DID` (RL-074) — đã rút lại tại chỗ.

TanPhatAI cần làm: đồng bộ RL-074 · RL-075 vào sổ của TanPhatAI; FU-436 · FU-437 đóng.
