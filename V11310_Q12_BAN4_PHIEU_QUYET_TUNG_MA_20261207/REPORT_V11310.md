# V11310 — Q12 (FU-531) bản 4: bảng từng mục đã sửa theo 14 điểm phản biện độc lập lần 2 (tự kiểm 14/14) + phiếu quyết từng mã — chưa sửa prompt (07/12/2026)

> Phiên: 07/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc payload thật (băm khớp trace ở bản 3), mã đang phục vụ, sổ quyết định, tài liệu.
> Không gọi AI, không chấm trúng/trượt (QD-085 G1). **CHƯA SỬA PROMPT NÀO, không cài gì.** Căn cứ: QD-099 (h) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

- Bản 3 (V11307) kết luận: không mục A/D nào được cài khi chưa duyệt từng mục; trước khi trình, bảng bản 2 phải sửa theo 14 điểm của phản biện độc lập lần 2.
- Agent **tự kiểm 10 điểm còn để ngỏ** bằng script chỉ đọc chạy lại được (`fu525/q12_ban4_tu_kiem.py`): **14/14 phép khớp** — cả 14 điểm phản biện nêu đều đúng.
- **`fu525/Q12_BAN4.md` thay bảng bản 2** (bản 2 giữ làm lịch sử): mỗi mục ghi trước → sau · dữ kiện thêm/bớt · tác động AI / máy · khoản GIỮ kèm lớp nguồn · phụ thuộc
  và phép kiểm; bảng đổi mã cũ → mới; đường máy của câu trả lời AI viết lại đúng (bộ đọc chính thức ≠ bộ đo vết).
- **Bốn chỗ đổi khuyến nghị so bản 2:** A13 GIỮ NGUYÊN (không mâu thuẫn thật) · D3 khuyến nghị (b) sửa câu cho đúng thay vì (a) đưa đủ giải — vì đủ giải làm tiêu chí
  strength «độ dày ≥ 3 lần» phồng (xác suất một số đạt 1,62% → 19,81% ở MN 06/12) ⇒ (a) chỉ đi cùng D4 · D5 thêm (c): giữ nguyên câu chung anh duyệt + thêm nhãn
  `NO_VERIFIED_WINDOW` của từng ô (đạt A-10 câu 3 mà không bỏ chữ anh duyệt) · tách **A15** (liệt kê nhãn SKIP — lệnh mới) khỏi A1, khuyến nghị KHÔNG làm.
- **Phiếu quyết 22 mã A/D** (mục 7 của bản 4) + nhóm C; đề xuất 3 đợt cài sau khi anh duyệt (chữ → đầu vào máy → thang strength).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q12 (nguyên văn, trích — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 178–183):

- «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.»
- «Mỗi mục ghi trước → sau, dữ kiện thêm/bớt, tác động đến AI/bộ đọc/phiếu, quyết định liên quan và phép kiểm.»
- «Giữ các nội dung Owner đã quyết giữ; nơi A-10 và QD-094 hoặc quyết định khác có thể xung đột thì trình rõ.»
- «Phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng. Mục có thể đổi hành vi dự đoán hoặc vượt phạm vi duyệt phải trình trước khi cài.»
- «Không gán chú thích G5 là lời Owner khi chưa truy được nguồn.»

Không có lời mới của owner trong phiên tối.

## 3. Đào bới / phát hiện

- **Tự kiểm** (`q12_ban4_tu_kiem_out.txt`, chỉ đọc tệp trong kho):
  - điểm 2 — «SKIP» 0 lần ở 4 prompt thật, 0/232 câu trả lời ⇒ liệt kê nhãn SKIP là lệnh mới; QD-094 phạm vi «KHÔNG đổi bộ gộp phiếu» ⇒ Q5 ngoài phạm vi;
  - điểm 3 — MN 06/12: 53 đuôi đang đưa (1 đài MB × 11 · 3 đài MT × 6 · 4 đài MN × 6) → 153 nếu đưa đủ giải ⇒ xác suất một số cho trước đạt «≥ 3 lần» 1,62% → 19,81%
    (giả định đuôi đều như chính prompt ghi);
  - điểm 6 — P345 «Khối này chỉ ràng buộc cách nói …» là câu kết §14 KHÔNG NÓI QUÁ (P338-345, không tiêu đề chen) — bản 2 đọc sai phạm vi; nhãn cả gói là P245;
  - điểm 7 — QD-037 G5 chỉ gỡ khối dữ liệu «SỐ SẮP ĐẾN CHU KỲ VỀ»; G3 là dòng kế hoạch do agent soạn, lời anh nguyên văn QD-037 không nhắc G3/G5;
  - điểm 8 — A-10 câu 3: ô thiếu bằng chứng vẫn phải ghi `NO_VERIFIED_WINDOW`;
  - điểm 9 — cổng QD-094 dựng khối ĐIỀU KIỆN với nguồn rỗng (không soi «giải nguồn»); phép K4 đòi đúng dòng băm cũ;
  - điểm 10 — 16 dòng cùng họ bị sót (P21 · P53 · P67 · P73 · P79 · P98 · P104-110 · P135 · P239 · P298 · P340) — nay mỗi dòng có mục xử;
  - điểm 11 — mã cũ ở `MA_TRAN_A10.md` §5 khác nghĩa (cũ A6 = D1 (b) · cũ A9 = A5 …) ⇒ bảng đổi mã;
  - điểm 12 — bộ đọc số chính thức không đọc danh sách cấp đỉnh; «ưu tiên danh sách» chỉ ở bộ đo vết `selected_source_prizes`;
  - điểm 13 — «hợp đồng đầu ra» còn bị chạm ở A6 · A8 · A10 · A13 · D4; «ràng buộc miền» là câu P232, A9 · D7 không đụng.
  Soát lại thêm các điểm đã kiểm ở bản 3: A1 (chỗ mã dựng ngưỡng) · D6 (V10818 đủ ba miền, MT ngược chiều) · điểm 5 (bảng duyệt `:68`) · điểm 14 (nguồn P2-H1).
- **Soát tay thêm** trên payload MT 06/12 · MB 06/12 · MB 05/12: cả ba prompt in đủ ba công thức nguồn (bản 2 chỉ nêu prompt MN); nguồn của prompt MB nhiều đài nhất
  (MB05 13 · MB06 14) ⇒ câu «dữ kiện mỏng hơn MN/MT 3-4 lần» sai cả về tỉ lệ đuôi lô (ô MN 2,0–2,7 lần · ô MT 1,3–2,0 lần) lẫn về dữ liệu nguồn.

## 4. Hướng xử lý và vì sao chọn

- Viết **bảng mới** `Q12_BAN4.md` thay vì sửa đè bảng bản 2: các báo cáo V11296 · V11297 · V11307 trỏ tới bản 2 — giữ nguyên để người đọc đối chiếu được; `Q12_BAN3.md`
  thêm một dòng trỏ bảng hiện hành.
- Khuyến nghị đổi ở D3 · D5 · A13 · A15 vì dữ kiện mới (mục 1) — ghi rõ «đổi so bản 2» ở từng chỗ để anh thấy.
- Phiếu quyết theo mã để anh trả lời ngắn; đợt cài tách theo mức chạm đầu vào máy (nhãn `decision` · `strength`) để mỗi đợt đo được riêng.
- Không cài, không sửa prompt (QD-099 (h): mục có thể đổi hành vi dự đoán phải trình trước khi cài).

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| tự kiểm điểm phản biện | 10 điểm để ngỏ (bản 3) | 14/14 khớp | V11310 | `fu525/q12_ban4_tu_kiem_out.txt` Q12_BAN4_TU_KIEM=DAT |
| bảng từng mục Q12 | `Q12_TUNG_THAY_DOI.md` bản 2 | `Q12_BAN4.md` (bản 2 giữ làm lịch sử) | V11310 | cổng `_v11085` · `_v11088` trên tệp |
| `Q12_BAN3.md` | «bảng bản 2 vẫn là bảng hiện hành» | thêm dòng: bảng hiện hành là `Q12_BAN4.md` | V11310 | — |
| FU-531 | OWNER_DECISION_NEEDED (bản 3) | OWNER_DECISION_NEEDED — phiếu quyết từng mã | V11310 | khối FU-531 |

## 6. Cổng kiểm

- `fu525/q12_ban4_tu_kiem.py` — 14 phép, mỗi phép đọc thẳng dòng payload / mã / sổ; đủ khớp ⇒ DAT.
- `_v11085` · `_v11088` chạy trên `Q12_BAN4.md` + tệp tự kiểm trước khi ghi; `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông
  điệp commit.

## 7. Vướng vấp

- Cổng `_v11085` chặn chuỗi «P67/73/79» (ba số dòng prompt viết gộp) vì trùng một con số đã rút (RL-024) — đây là chặn nhầm theo nghĩa, nhưng không nới sổ cổng:
  viết lại thành «P67 · P73 · P79» ở bảng và script tự kiểm, chạy lại cổng sạch.

## 8. Gỡ về

- Không áp dụng cho máy chủ vì không đổi gì trên máy chủ. Tài liệu: `git revert` commit này (bảng bản 2 vẫn nguyên).

## 9. Theo dõi tiếp

- **FU-531 (Q12):** chờ anh trả lời phiếu quyết (mục 7 `Q12_BAN4.md`); mục anh duyệt ⇒ phiếu cài từng đợt. Nhóm C làm được theo nguyên tắc (C1 · C2 · C7 · C3 (a) · C6 (a))
  — em làm tiếp, C3 (a) · C6 (a) gộp đợt cài `gpt_analyzer.py` của Q11.
- **FU-530 (Q3):** chạy tự nhiên MN · MT 08/12 ~05:05 (hẹn giờ nền), MB ~17:35. **FU-535 (Q11 đợt 1) · FU-536 (Q2) · FU-524 (Q7):** 08/12.
- **FU-534:** lượt cron phép 10 thứ Hai 14/12 08:10.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q12 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | prompt thật đang phục vụ vẫn chứa nguyên 21 mục «TRƯỚC» (bản 3); chưa đổi | `evidence/q12_ban4_tu_kiem_out.txt` |
| `DOC_SAID` | bảng bản 2 ghi vài căn cứ sai (G5 làm căn cứ D4 · «ràng buộc miền» ở A9 · D7 · «chữ anh THÊM nguyên văn» · bộ đọc) ⇒ bản 4 sửa | `evidence/Q12_BAN4.md` |

TanPhatAI cần làm: ghi FU-531 (Q12) — bảng hiện hành nay là `Q12_BAN4.md` (thay bản 2), agent tự kiểm 14/14 điểm phản biện; chờ anh trả lời phiếu quyết 22 mã
(khuyến nghị đổi so bản 2 ở D3 · D5 · A13 · A15); CHƯA sửa prompt, chưa cài; không có mã đi trước tài liệu.
