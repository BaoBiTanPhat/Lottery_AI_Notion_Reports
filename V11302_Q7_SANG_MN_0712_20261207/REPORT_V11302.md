# V11302 — Q7 sáng 07/12: lượt MN 07/12 (Knowledge Weights còn LỆCH) — tắt KW ⇒ combo + FINAL không đổi · tắt nóng/lạnh ⇒ FINAL đổi xiên 3 (07/12/2026)

> Phiên: 07/12/2026 sáng (hẹn giờ 07:35) · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** cho tác động FINAL (phát lại trên bản chép, mã khớp bản
> đang phục vụ 18/18) · **RUNTIME_PROVEN** cho trạng thái KW lượt 05:15:43 (nhật ký dịch vụ + dòng combo đã lưu). Không đổi mã, không cài, không gọi API, không chấm
> trúng/trượt (QD-085 G1).

## 1. Tóm tắt

- **Đo theo kế hoạch FU-524** (mỗi sáng 07–10/12 vì KW MN còn lệch tới hết lượt 10/12 — V11293). Ảnh chụp DB đồng bộ **07:35:54** (sha khớp manifest) · hệ số
  PHASE 6 đúng lượt trích từ nhật ký (lượt combo MN **05:15:43**, dow=0: hot_cold 2,0 · ml_consensus 2,0 · ai_confirm 2,0 · cross_region 1,714) · KW đã lưu
  «PROMPT=25% · AI=45% · RULE=30% [ai_slightly_penalized]» (tuần 42) ⇒ **lệch**: số chỉ có ML ×0,75 · số có AI ×1,35.
- **Bước 0** tái tạo **combo đã lưu `62, 51` (5,5 · SKIP)** và **FINAL bản 1** (BT 10 · lô 2 [10, 62] · 3 càng 210 · xiên 2 [10, 62] · xiên 3 [10, 62, 51]) đủ 5 thẻ.
- **Tắt KW ⇒ combo vẫn `62, 51`; FINAL không đổi thẻ nào.** Tắt PHASE 6 ⇒ không đổi.
- **Cộng dồn các lượt thật có KW LỆCH** (tầng S, mã V11222): MN 06/12 · MN 07/12 ⇒ tắt KW đổi combo **0/2**, đổi FINAL **0/2**. n = 2 ⇒ **chưa được phép
  kết luận** (RM-04); số mẫu lớn hơn vẫn là bộ «k» V11291 (phản thực tế: FINAL BT 0/62 · lô 2 1/62 · xiên 3 3/62).
- **Thấy thêm ở Q6 (lọc nóng/lạnh trong combo, lớp (2)):** tắt ⇒ combo `62, 10` (5,6) ⇒ **FINAL đổi xiên 3**: [10, 62, 51] → không ra xiên 3 (BT · lô 2 · 3 càng ·
  xiên 2 giữ nguyên). Trên 4 lượt thật đo từ 06/12 (khung p2, bước 0 khớp): tắt lớp (2) đổi FINAL **2/4** — MT 06/12 lô 2 + xiên 2 (65 → 09) · MN 07/12 xiên 3;
  MN · MB 06/12 không đổi; **BT 0/4**. Đây chỉ là mức xê dịch số công bố — không nói lớp nào có ích hay vô ích (QD-085 G1).
- MT · MB 07/12 chưa chạy lượt combo (chiều) ⇒ đo cùng lượt kiểm 18:55. Theo trạng thái lúc chạy (07:37), KW MT áp đồng dạng ×1,65 (không đổi thứ hạng) · MB
  không áp (1,05) — sẽ đọc lại dòng KW đã lưu sau lượt chiều.
- **Khuyến nghị Q7 giữ nguyên: cách ly KW (hệ số 1,0), cùng gói FU-524** — chờ anh quyết.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* | XÁC_NHẬN · YÊU_CẦU — căn cứ «các mục còn lại em tự xử lý được cũng tiến hành luôn» (Q7 sáng là việc em tự làm theo kế hoạch FU-524) |
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097; khoản (4): đo tác động THẬT lên FINAL, không mặc định gỡ | XÁC_NHẬN (căn cứ phép đo) |

Không có lời owner mới sau ~23:55 06/12 (anh đi ngủ).

## 3. Đào bới / phát hiện

- Ảnh chụp 07:35:54 (manifest `20261207_073554`) có lượt combo MN 05:15:43; MT · MB chưa có lượt (nhật ký khung 15:55–17:10 · 16:55–18:10: 0 dòng).
- Nhật ký lượt combo MN: 125 dòng sau mốc · dòng «Learned Weights (MN/dow=0)» 05:15:43 · dòng KW 05:15:43 khớp trạng thái đã lưu.
- KW tính lại theo giờ thật lúc chạy (07:37): MN 28,6 (2/7 — WIN 03/12 và 05/12 trong cửa sổ) ⇒ lệch · MT 14,3 ⇒ đồng dạng ×1,65 · MB 0,0 ⇒ không áp (|1,05 − 1|
  không lớn hơn 0,05). `calculate_knowledge_weights` bỏ qua tham số ngày (đã ghi ở V11291) — số này là trạng thái lúc chạy, không phải của lượt cũ.
- Tầng S lượt MN 07/12 (n = 1 miền-ngày): tắt PHASE 6 0/1 · tắt KW 0/1 · tắt nóng/lạnh: combo đổi bộ 2 số 1/1, FINAL xiên 3 1/1 · tắt cả ba: như tắt nóng/lạnh.
  Tập nghiêm (khớp 5 thẻ VÀ số phiếu) cho cùng kết quả.
- Lặp V11281 trên cửa sổ mới (chỉ để so, không qua bước 0 combo): combo tắt nóng/lạnh 1/1 · bundle BT 0/1.
- Cộng dồn Q6 lớp (2) — 4 lượt thật từ 06/12 (tối 06/12 đã đo MN · MT · MB — V11298; sáng nay MN 07/12): FINAL đổi 2/4, BT 0/4 (mục 1).

## 4. Hướng xử lý và vì sao chọn

- Dùng **đúng** khung p2 đã qua kiểm đối nghịch ở V11291 (bước 0 tái tạo FINAL 90/90) qua hai tệp bọc của V11293 (`trich_lw.py` chỉ đọc nhật ký · `p2_q7.py`
  chỉ đổi tên đầu ra + tệp c3 bổ sung) — không viết lại logic, nên số sáng nay so thẳng được với 06/12 và với V11291.
- Ghi số cộng dồn vào bảng Q1–Q7 tại chỗ (đánh dấu «[CẬP NHẬT V11302]», giữ chữ cũ) để bảng anh đọc khi quyết không đứng ở số 06/12.
- Không đổi khuyến nghị khi chưa có số ngược chiều; nêu rõ n = 2.

## 5. Đã làm gì

- `python web/_sync_live_forensic_inputs.py` (07:35:53 → 07:37:18).
- `docs/phien_20261206/q7/trich_lw.py 2026-12-07` ⇒ `c3_bo_sung_2026-12-07.json` · `trich_lw_2026-12-07_out.txt` (TRICH_LW=DAT — MN; MT · MB chưa có lượt).
- `docs/phien_20261206/q7/p2_q7.py 2026-12-07` ⇒ `p2_q7_2026-12-07_out.json` · `_out.txt` · `q7_tom_tat_2026-12-07.txt` (P2_Q7=DAT; gọi AI 0 · gọi mạng 0; chạy
  07:37:31 → 07:38:11).
- Bảng `docs/phien_20261206/q1q7/BANG_Q1_Q7.md` (riêng + bản công khai `V11295_Q3_XAC_DINH_Q2_BANG_Q1Q7_20261206/evidence/`): ô Q7 (0/1 → 0/2) · ô Q6 (4 lượt thật).
- Bản đồ (riêng + 2 bản công khai): dòng cập nhật Q7 dưới dòng V11293. Khối FU-524.

## 6. Cổng kiểm

`TRICH_LW=DAT` · `P2_Q7=DAT (rc 0)` (bước 0 combo + bundle khớp; so mã 18/18) · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` ·
`_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

Không có vướng vấp mới. (Lưu ý đọc số: dòng «KW trạng thái hiện tại» trong tệp kết quả là tính lại theo giờ thật lúc chạy — với MN trùng trạng thái đã lưu của
lượt 05:15:43 vì cửa sổ 7 ngày chưa đổi.)

## 8. Gỡ về

Chỉ tài liệu + phép đo chỉ đọc ⇒ `git revert` (kho riêng + công khai).

## 9. Theo dõi tiếp

- FU-524 · QD1312-4 — Q7: đo tiếp sáng 08–10/12 (MN) bằng `trich_lw.py <ngày>` + `p2_q7.py <ngày>`; MT · MB 07/12 sau lượt combo chiều (cùng lượt kiểm 18:55).
  Bảng quyết định Q1–Q7 chờ anh (khuyến nghị Q7: cách ly KW; Q6: nghiêng «có phủ»).
- FU-454 · KS0712-1 — **đến hạn hôm nay**: đọc lượt `_v10800` thứ Hai 07/12 08:10 (lượt đầu sau G4) — bản riêng ngay sau 08:10.
- FU-532 · UI1312-1 — kiểm sống 15:30 (trước xổ: dòng 07/12 «⏳») và 18:55 (sau xổ: ✓/✗ khớp bộ dò).
- FU-528 · SC1312-6 — kiểm sống 18:55 (nhãn 3 miền = nhãn đã khoá 07/12).
- Chờ anh: Q2 · Q3 · Q10 · Q11 · Q12 (FU-531) · FU-533 lựa chọn B/C.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 06/12 ~23:55 *"…các mục còn lại em tự xử lý được cũng tiến hành luôn…"* · 06/12 01:05:58 *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* (QD-097 khoản (4)) | `docs/SO_TUONG_TAC_OWNER.md` · sổ quyết định QD-097 · QD-098 |
| `CODE_DID` | lượt combo MN 05:15:43 dùng KW lệch (0,25 / 0,45 / 0,30 · ai_slightly_penalized); phát lại: tắt KW không đổi combo/FINAL; tắt nóng/lạnh đổi số 2 combo 51 → 10 và FINAL xiên 3 | `q7/q7_tom_tat_2026-12-07.txt` · `q7/trich_lw_2026-12-07_out.txt` |
| `DOC_SAID` | bảng Q1–Q7: Q7 «lượt MN 06/12 (KW lệch) 0/1» · Q6 «lượt MN 06/12: tắt (2) … FINAL không đổi» | `docs/phien_20261206/q1q7/BANG_Q1_Q7.md` (trước V11302) |

**Lệch:** `DOC_SAID` (bảng chỉ có lượt MN 06/12 cho Q6 · Q7) ≠ số đo mới (MT 06/12 tối + MN 07/12) — đã ghi bổ sung tại ô (đánh dấu «[CẬP NHẬT V11302]»), không xoá chữ cũ.

TanPhatAI cần làm: ghi Q7 lượt MN 07/12 — KW còn lệch, tắt KW không đổi combo và FINAL (cộng dồn 0/2 lượt lệch; n = 2, chưa được phép kết luận); ghi Q6 — tắt lọc nóng/lạnh trong combo đổi FINAL 2/4 lượt thật từ 06/12 (MT 06/12 lô 2 + xiên 2 · MN 07/12 xiên 3; BT 0/4), chỉ là mức xê dịch, không chấm; FU-524 vẫn chờ anh quyết; không có mã đi trước tài liệu.
