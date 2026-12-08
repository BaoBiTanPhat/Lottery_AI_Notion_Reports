# V11327 — tối 08/12: Q7 phát lại lượt combo 08/12 cả 3 miền (FU-524) · Q12 phép biên A1 + D4 — nhãn / strength phiếu AI ⇒ 5 thẻ FINAL (FU-531) (08/12/2026)

> Phiên: 08/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — phát lại trên BẢN CHÉP ảnh chụp DB đồng bộ 18:48 (tuổi 0,03 giờ — RM-01);
> không gọi AI, không gọi mạng, không chấm trúng/trượt (QD-085 G1). **Không cài, không ghi máy chủ** trong bản này (đợt cài tối 18:52 là bản riêng, kế tiếp).

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này không đo hiệu quả của bạch thủ, của lớp ẩn hay của sửa prompt nào — chỉ đo FINAL ĐỔI bao nhiêu khi đổi một lớp / một hệ số;
> cửa sổ Q12 = mọi ngày có dữ liệu 06/11 → 07/12 (không chọn ngày) + tách riêng đội 3 AI hiện tại 02/12 → 07/12.

- **Q7 (FU-524) — lượt 08/12 cả 3 miền:** bước 0 tái tạo combo + FINAL đủ 5 thẻ **3/3**; mã phát lại = bản đang phục vụ 18/18 mô-đun. Tắt Knowledge Weights · tắt PHASE 6 ⇒
  combo + FINAL **không đổi** ở cả 3 miền. Tắt lọc nóng/lạnh ⇒ combo đổi MN (FINAL không đổi) · MB ['75', '55'] → ['55', '27'] (strength 3,3 → 4,7) ⇒
  FINAL MB đổi lô 2 + xiên 2. KW đã dùng: MN LỆCH — chỉ-ML ×0,75 · có AI ×1,35 · MT ĐỒNG DẠNG ×1,35 (không đổi thứ hạng) · MB KHÔNG áp. **Bộ đếm lượt KW lệch: 0/3** (MN 06/12 · 07/12 · 08/12) —
  chưa được phép kết luận (RM-04).
- **Q12 (FU-531) — phép biên A1 + D4** (trả lời câu TanPhatAI «A1 và D4 có thể tác động tới nhãn, strength và phiếu»): BƯỚC 0 khớp **96/96** miền-ngày (và 18/18 riêng
  đội 3 AI). Nếu nhãn hoặc strength của MỌI phiếu AI đổi đồng loạt theo 8 kịch bản, ≥ 1 thẻ FINAL đổi ở **20–43/96** miền-ngày (đội hiện tại **4–8/18**).
  Phiếu AI mang trung vị ~27–31% điểm FINAL. ⇒ A1 · D4 **không phải sửa chữ vô hại** — đúng như bản 4 xếp «đầu vào máy», quyết riêng, cài đợt riêng; mức đổi THẬT
  chỉ đo được tiến sau cài.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~14:05 | *"Xem dùm a"* — kèm bài TanPhatAI chiều; câu Q12 dùng ở bản này: «**Q12:** hồ sơ đã gọn hơn, nhưng em vẫn không khuyến nghị duyệt trọn bằng một câu. Đặc biệt, A1 và D4 có thể tác động tới nhãn, strength và phiếu; D1–D6 thay đổi hoặc diễn giải dữ kiện AI nhận. Agent cần trình trước–sau và kiểm từng mục; chỗ nào đã có quyết định anh giữ thì không tự bỏ.» | YÊU_CẦU (xem) |
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — QD-099; chỉ thị Q7: «**Q7:** tắt KW không đổi FINAL ở 2 lượt MN đã đo; tắt nóng/lạnh làm đổi FINAL 2/4 lượt. Các số nhỏ này cho biết **mức thay đổi**, chưa nói lớp nào có ích hay vô ích. Không tự gỡ chỉ vì kết quả ít thay đổi.» | YÊU_CẦU · XÁC_NHẬN |

Owner chỉ nói «xem dùm» ở bài chiều ⇒ phép biên Q12 là phần CHUẨN BỊ để anh quyết từng mục (không đổi prompt, không mở QD mới).

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: mục này đếm số thẻ / số miền-ngày đổi — không tuyên bố cách nào trúng hơn.

**Q7 — lượt combo 08/12** (`q7/trich_lw.py` 18:15 · `q7/p2_q7.py` sau đồng bộ 18:48):
- KW đã dùng (nhật ký): MN W42 25/45 · MT W2 45/25 · MB W42
  35/35 (PROMPT/AI %). Áp theo đúng phép `combo_super.py:2236-2252` (qua khung p2): MN LỆCH — chỉ-ML ×0,75 · có AI ×1,35 · MT ĐỒNG DẠNG ×1,35 (không đổi thứ hạng) · MB KHÔNG áp.
- KW = tham số ĐÃ LƯU rồi tắt: combo đổi bộ 2 số 0/3 · số #1 0/3.
- Tắt nóng/lạnh: MN ['62', '85'] → ['62', '10'] (FINAL không đổi) · MT không đổi · MB ['75', '55'] → ['55', '27'] ⇒ FINAL ĐỔI lo2, xien2 — {"lo2": ["55", "25"], "xien2": ["55", "25"]}.
- KW trạng thái lúc chạy (sau lượt chấm tối — lượt sáng 09/12 tính lại theo giờ thật): MN 0.2/0.5 ⇒ ÁP LỆCH — số chỉ-ML ×0.60 · số có AI ×1.50 (đổi được thứ hạng) · MT 0.6/0.1 ⇒ áp ĐỒNG DẠNG ×1.80 cho mọi số — không đổi thứ hạng ·
  MB 0.35/0.35 ⇒ KHÔNG áp (hệ số 1.0500 — |hệ số − 1| không lớn hơn 0,05).

**Q12 — phép biên** (`fu525/q12_bien_a1_d4.py`, bộ dựng p3_chung — bản sao main.py:10038-10295 + 10407-10475):
- Đường máy (đọc mã): nhãn `decision` → guard → `predictions.verdict` → hệ số phiếu FINAL CHOT/CHOT_HA ×1,5 · SKIP ×0,7/×0,4 · nhãn khác ×1,0; strength → calibrate →
  lọc nóng/lạnh → guard → FINAL ×strength/10. Hai cổng loại phiếu theo strength / nhãn đều TẮT (`main.py:9945-9946`).
- TRƯỚC (96 miền-ngày, nhãn SAU guard): MN {'SKIP (×0,7/×0,4)': 19, 'CHOT/CHOT_HA (×1,5)': 68, 'nhãn khác / trống (×1,0)': 6} · MT {'nhãn khác / trống (×1,0)': 12, 'SKIP (×0,7/×0,4)': 50, 'CHOT/CHOT_HA (×1,5)': 39} · MB {'nhãn khác / trống (×1,0)': 20, 'SKIP (×0,7/×0,4)': 43, 'CHOT/CHOT_HA (×1,5)': 28}.
- AI tự ghi → nhãn lưu: MN CHOT_HA→CHOT_HA 68 · CHOT_HA→SKIP 19 · CHOT_1_SO→CHOT_1_SO 4 · CHON_CAN_THAN→CHON_CAN_THAN 2 · MT CHOT_HA→SKIP 50 · CHOT_HA→CHOT_HA 39 · CHON_CAN_THAN→CHON_CAN_THAN 6 · CHOT_1_SO→CHOT_1_SO 3 · DE_XUAT→DE_XUAT 2 · DU_DOAN→DU_DOAN 1 · MB CHOT_HA→SKIP 43 · CHOT_HA→CHOT_HA 28 · CHON_CAN_THAN→CHON_CAN_THAN 10 · DE_XUAT→DE_XUAT 7 · CHOT_1_SO→CHOT_1_SO 2 · —→UNKNOWN 1 ⇒ guard đã hạ phần lớn CHOT_HA thành SKIP ở MT · MB.
- Nhãn ngoài từ vựng `CHON_CAN_THAN` đến từ model ĐÃ RỜI đội AI từ 01/12 (QD-087): glm-5.1 22 (MB, 06/11–01/12) · claude-sonnet-4-6 2 (MN); đội 3 AI hiện tại chỉ dùng CHOT_HA · CHOT_1_SO · DE_XUAT (khớp `do_bo_doc.py`).
- Phần điểm FINAL đến từ phiếu AI (trước hệ số bầy đàn): MN trung vị 27,3% · thấp nhất 17,3% · cao nhất 51,7% · MT trung vị 26,9% · thấp nhất 11,0% · cao nhất 37,5% · MB trung vị 30,8% · thấp nhất 13,0% · cao nhất 68,7%; đội hiện tại: MN trung vị 18,0% · MT trung vị 26,9% · MB trung vị 34,3%.

| kịch bản | 06/11 → 07/12 (96) | đội 3 AI 02/12 → 07/12 (18) | theo miền (96) — BT · lô 2 · 3 càng · xiên 2 · xiên 3 |
|---|---|---|---|
| A1-1 nhãn AI → ngoài từ vựng (×1,0) — vd model viết «CHON» thay «CHOT_HA» | 41/96 | 7/18 | MN 13/32 (BT 2 · lô2 8 · 3c 2 · x2 8 · x3 8) ; MT 7/32 (BT 1 · lô2 3 · 3c 1 · x2 3 · x3 6) ; MB 21/32 (BT 8 · lô2 10 · 3c 8 · x2 10 · x3 15) |
| A1-2 nhãn AI → SKIP (×0,7/×0,4) — model né, tự hạ nhãn | 41/96 | 8/18 | MN 14/32 (BT 2 · lô2 9 · 3c 2 · x2 9 · x3 11) ; MT 9/32 (BT 1 · lô2 4 · 3c 1 · x2 4 · x3 9) ; MB 18/32 (BT 8 · lô2 11 · 3c 8 · x2 11 · x3 15) |
| A1-3 nhãn AI → CHOT_HA (×1,5) — mọi phiếu AI qua guard | 36/96 | 5/18 | MN 7/32 (BT 0 · lô2 0 · 3c 0 · x2 1 · x3 6) ; MT 8/32 (BT 0 · lô2 4 · 3c 0 · x2 4 · x3 4) ; MB 21/32 (BT 11 · lô2 8 · 3c 11 · x2 8 · x3 18) |
| D4-1 strength AI −1 (nhãn giữ như lưu) | 27/96 | 4/18 | MN 10/32 (BT 2 · lô2 4 · 3c 2 · x2 4 · x3 7) ; MT 4/32 (BT 0 · lô2 0 · 3c 0 · x2 0 · x3 4) ; MB 13/32 (BT 4 · lô2 5 · 3c 4 · x2 5 · x3 8) |
| D4-2 strength AI −2 (nhãn giữ như lưu) | 37/96 | 7/18 | MN 11/32 (BT 2 · lô2 7 · 3c 2 · x2 7 · x3 8) ; MT 8/32 (BT 1 · lô2 2 · 3c 1 · x2 2 · x3 7) ; MB 18/32 (BT 4 · lô2 10 · 3c 4 · x2 10 · x3 13) |
| D4-3 strength AI +1 (nhãn giữ như lưu) | 20/96 | 4/18 | MN 4/32 (BT 0 · lô2 1 · 3c 0 · x2 2 · x3 2) ; MT 4/32 (BT 0 · lô2 4 · 3c 0 · x2 4 · x3 0) ; MB 12/32 (BT 4 · lô2 6 · 3c 4 · x2 6 · x3 6) |
| D4-4 strength AI = 5,0 mọi phiếu (thang trung lập không phân biệt) | 31/96 | 5/18 | MN 13/32 (BT 2 · lô2 8 · 3c 2 · x2 7 · x3 9) ; MT 7/32 (BT 1 · lô2 4 · 3c 1 · x2 4 · x3 4) ; MB 11/32 (BT 3 · lô2 5 · 3c 3 · x2 5 · x3 7) |
| D4-5 strength AI −2 + áp lại Fix 7 (CHOT_HA dưới ngưỡng miền ⇒ SKIP) | 43/96 | 8/18 | MN 13/32 (BT 2 · lô2 8 · 3c 2 · x2 8 · x3 10) ; MT 10/32 (BT 1 · lô2 5 · 3c 1 · x2 5 · x3 10) ; MB 20/32 (BT 7 · lô2 13 · 3c 7 · x2 13 · x3 17) |

## 4. Hướng xử lý và vì sao chọn

- Q7 đo trên lượt THẬT mỗi ngày (khung p2 đã qua kiểm đối nghịch); báo MỨC thay đổi, không đánh giá có ích (chỉ thị Q7). Khuyến nghị cách ly KW giữ nguyên, chờ anh.
- Q12: không thể đo trước AI sẽ trả khác thế nào (không gọi AI — chi phí + QD-085). Thay vào đó đo BIÊN: đặt thẳng nhãn / strength đã lưu của phiếu AI theo từng kịch bản,
  dựng lại FINAL bằng bộ dựng đã khớp 96/96 — biết được FINAL NHẠY tới đâu. Kịch bản «−2 + Fix 7» áp lại đúng một vế guard; các vế khác + calibrate giữ như đã lưu.
- Tách riêng đội 3 AI hiện tại vì cửa sổ đầy đủ gộp hai đội hình (4 AI trước 01/12) — số đội hiện tại n = 18 ⇒ chỉ dùng làm biên, không làm tỉ lệ (RM-04).

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| Q7 lượt 08/12 | trích MN sáng | trích MT · MB 18:15 + phát lại 3 miền | V11327 | `q7/q7_tom_tat_2026-12-08.txt` P2_Q7=DAT |
| bộ đo biên Q12 | «hướng đổi không đoán trước» (bản 4) | `fu525/q12_bien_a1_d4.py` — 8 kịch bản, BƯỚC 0 từng miền-ngày | V11327 | `q12_bien_a1_d4_out.txt` · `_20261202_20261207_out.txt` |
| đồng bộ DB máy dev | ảnh chụp 06:35 | ảnh chụp 18:48 (sau lượt chấm 18:45) | V11327 | manifest `artifacts/live_sync/20261208_184811` |

## 6. Cổng kiểm

- Không cài. RM-01: cả hai phép từ chối chạy khi ảnh chụp > 6 giờ (cổng của khung p2 / p3_chung) — đã đồng bộ trước.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Thấy nhãn `CHON_CAN_THAN` mà bộ đo cũ không có ⇒ tra DB: đến từ model đã rời đội (phép biên gộp mọi phiếu AI, bộ đo cũ chỉ 3 model) — không phải nhãn mới của đội hiện tại.
- Bộ đo biên ban đầu ghi một tên tệp cho mọi cửa sổ ⇒ sửa: cửa sổ khác mặc định ghi tên riêng (không đè kết quả cửa sổ đầy đủ).

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (tệp kết quả + bộ đo + tài liệu).

## 9. Theo dõi tiếp

- **FU-524 (Q7):** đo tiếp lượt 09/12 · 10/12 (trích sau lượt MB + phát lại sau đồng bộ); KW lúc chạy tối nay của MN lệch mạnh hơn (xem mục 3) — lượt sáng 09/12 sẽ cho
  biết có áp không. Chờ anh quyết cách ly KW (hạn 13/12).
- **FU-531 (Q12, hạn 13/12):** anh quyết từng mục theo `Q12_BAN4.md` mục 7 — nay A1 · D4 có thêm số biên; nếu duyệt, mỗi mục một đợt cài riêng + đo phân bố nhãn /
  strength trước–sau từ lượt thật (vài ngày đầu «chưa được phép kết luận»).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~14:05 «Xem dùm a» + câu Q12 bài TanPhatAI; 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q7 | `docs/SO_TUONG_TAC_OWNER.md` · `evidence/` |
| `CODE_DID` | KW áp theo `combo_super.py:2236-2252`; hệ số phiếu theo nhãn `main.py:10144-10153`; hai cổng loại phiếu tắt `main.py:9945-9946`; FINAL dựng lại khớp 96/96 | tệp kết quả trong `evidence/` |
| `DOC_SAID` | `Q12_BAN4.md` A1 · D4: «hướng đổi không đoán trước — chỉ đo tiến» — vẫn đúng; nay thêm MỨC biên đo được | `docs/phien_20261206/fu525/Q12_BAN4.md` |

TanPhatAI cần làm: ghi FU-524 (Q7) lượt 08/12 — tắt KW không đổi combo/FINAL 3/3, bộ đếm lượt KW lệch 0/3, tắt nóng/lạnh đổi FINAL MB (lô 2 + xiên 2); FU-531 (Q12)
— phép biên A1 + D4: nhãn/strength phiếu AI đổi đồng loạt ⇒ ≥1 thẻ FINAL đổi 20–43/96 miền-ngày (4–8/18 đội hiện tại), A1 · D4 vẫn chờ anh quyết
từng mục; không có mã đi trước tài liệu.
