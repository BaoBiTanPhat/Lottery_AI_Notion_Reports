# V11311 — Q11 đợt 1a (FU-535): bốn sửa chỉ vết / nhật ký / nhãn ĐÃ CÀI 21:18 (chưa chạy tự nhiên) · QD-099 K4 · rút lại RL-109 (07/12/2026)

> Phiên: 07/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** (sha máy chủ · PID · nhật ký 3 phút · 4 bảng khoá) — **chưa chạy tự nhiên**
> (lượt đầu: AI MN 05:15 ngày 08/12; lượt MB có cắt trần ~17:42). Phép thử = **REPORT_PROVEN** trên bản chép (không gọi AI, không ghi DB thật).
> Căn cứ: QD-099 (g) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

- **Đã cài lúc 21:18:48–21:18:49** `gpt_analyzer.py` + `combo_super.py` (phiếu cài `q10_q11/q11_dot1/phieu_cai.md`): PID 2962472 → 2982610 · 19 job · 0 Traceback · khách 401 ·
  0 dòng dự đoán mới · dòng cũ 4 bảng khoá giữ nguyên. Bốn mục, **không đổi số · strength · nhãn · hệ số**:
  - **mục 1** — trần strength MB 6,0 GIỮ; nay lưu THÊM giá trị trước trần (`score_truoc_tran_mb` trong câu trả lời đã lưu + `strength_truoc_tran_mb` trong dòng vết) —
    trước đây bản lưu «gốc» ở MB đã bị sửa thành 6,0, giá trị thật chỉ còn trong nhật ký ~1 tuần;
  - **mục 7** — hai nhánh sửa JSON (cắt cụt · nới lỏng) trước trả về sớm, KHÔNG có dòng vết ⇒ nay ghi vết như đường thường; kết quả trả về giữ nguyên;
  - **mục 8** — chữ nhật ký đúng sự thật: «lane=shadow» → lane thật · «[SHADOW-GATE ON]» → «[OFFICIAL]» · «AI_wt=» (hệ số bảng không dùng) → ghi rõ «KHÔNG dùng» +
    in hệ số AI thật;
  - **mục 14** — lý do verdict combo ghi thêm «SKIP CỐ ĐỊNH DO NGƯỠNG (cần ≥N phiếu, combo chỉ có M nguồn)» **chỉ khi** ngưỡng phiếu > số nguồn của combo hôm đó.
- **Phép chạy** (`thu_dot1.py`, hai bản chép cùng ảnh chụp DB, hàm gọi hãng trả câu dựng sẵn): **THU_Q11_DOT1=DAT · 0 phép lệch** — 17 phép; thử chặn: bản cấy
  lỗi đổi logic bị bắt 3 phép.
- **QD-099 thêm kiem_code K4** (`_v20261207_kiem_qd099.py`): mã mới ĐẠT · thử chặn 31/31 · mã trước cài TRƯỢT 16 dấu hiệu.
- **Rút lại RL-109** (PRJ-RETRACTION-001): nguyên nhân của «verdict combo luôn SKIP» đã ghi ở bản đồ đầu-cuối (V11290) và gói Q10/Q11 (V11297 · V11306) — «ngưỡng
  thiết kế cho 7–8 model … ⇒ verdict là hằng SKIP» — **sai một nửa**: CHỐT (≥ 4–5 phiếu) đúng là không đạt được với ≤ 3 nguồn, nhưng CHOT_HA (≥ 2–3 phiếu +
  strength ≥ 5,5–6,0) đạt được. Đo 204 lượt 01/10–07/12: 204/204 SKIP · **136 đạt được về nguyên tắc** · 68 không thể đạt (ngưỡng phiếu > số nguồn hôm đó).
  Ghi chú rút lại chèn tại 18 chỗ (12 kho riêng · 6 kho công khai); sổ rút lại 109 mục; thử chặn DAT. Mục 14 vì thế làm **có điều kiện**, không ghi «cố định» cho mọi ngày.
- **Mục 5** (vết bundle `main.py`) tách thành đợt 1b; mục 9 · 15 (`scheduler.py`) vẫn chờ Q3 chạy tự nhiên đủ 3 miền; mục 6 ngày 09/12.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q11 (nguyên văn, trích — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md`):

- «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.»

Không có lời mới của owner trong phiên tối.

## 3. Đào bới / phát hiện

- **Đối chiếu lại dòng mã lúc sửa (RM-10):** chỗ cắt trần MB (`gpt_analyzer.py` khối V14 MB-HARD) · hàm ghi vết (`_emit_trace_row` → `log_prediction_trace`, chỉ một chỗ
  gọi, gọi bằng tên tham số ⇒ chèn tham số mới an toàn) · hai nhánh sửa JSON trong khối except ngoài (trả về trước khi ghi vết) · mọi chỗ đọc `strength` của câu trả
  lời (`.get('score')` — thêm khoá anh em không đổi phép đọc) · ngưỡng combo `_get_adaptive_thresholds` (LOW 5/8,0 · 3/5,5 · NORMAL 4/7,0 · 2/6,0 · HIGH 4/7,0 · 2/5,5).
- **Tiền đề mục 14 sai một nửa ⇒ RL-109:** lý do verdict đã lưu ghi «need ≥3votes» (có ngày ≥2) với 3 nguồn ⇒ CHOT_HA đạt được. Đo `do_nguyen_nhan_skip_combo.py`
  (ảnh chụp DB 07/12 18:55, chỉ đọc): 204 lượt · nguồn 1/2/3 = 13/103/88 · ngưỡng CHOT_HA ≥2+5,5: 44 · ≥2+6,0: 45 · ≥3+5,5: 115 · không thể đạt 68 · đạt được 136 ·
  vấp: thiếu cả phiếu lẫn strength 166 · đủ phiếu thiếu strength 37 · thiếu phiếu đủ strength 1. Câu quan sát «luôn SKIP (198/198)» vẫn đúng — chỉ NGUYÊN NHÂN sai.
- **Bộ thử tự lộ ba chỗ cần sửa trước khi tin kết quả:** (1) máy dev không cài thư viện hãng ⇒ lượt gọi dừng trước hàm dựng sẵn — bật cờ ở cả hai bản chép như nhau;
  (2) nhánh chạy khô combo (`khong_luu`) trả về sớm, KHÔNG có lý do verdict ⇒ lần đầu T4 «đạt» cho có — đổi sang chạy đủ đường, thay `save_prediction` bằng hàm chụp;
  (3) T2a cùng model · miền · ngày với T1c ⇒ trúng bộ nhớ đệm câu trả lời — đổi miền.
- **Đối chiếu chéo:** băm prompt MN 07/12 dựng trong bản chép = `f025d0854f0052b3` = băm vết production MN 07/12 (bản 3 Q12).
- **Phép chạy tự nhiên** `kiem_tu_nhien_q11_dot1.py` thử trên ngày 07/12 (mã cũ): TRƯỢT đúng chỗ (máy chủ chưa phải bản sửa · nhật ký còn «lane=shadow» 9 · «[SHADOW-GATE
  ON]» 3) ⇒ phép bắt được mã cũ.

## 4. Hướng xử lý và vì sao chọn

- Tách «chỗ in» (phép tĩnh: bỏ print ⇒ cây cú pháp giống hệt) khỏi «chỗ logic» (bắt buộc phép chạy so từng trường, chỉ trường dự kiến được khác) — đúng chỉ thị «kiểm
  trước–sau».
- Mục 14: không viết «SKIP cố định» cho mọi ngày (sẽ là câu sai mới) — chỉ ghi khi ngưỡng phiếu > số nguồn (ca có thật: 68/204).
- Cài ngay tối 07/12 (khung được phép, sau lượt chấm 20:20): không đổi số ⇒ không ràng «chỉ sau 18:45», mốc «08/12 ngày» trước đây là em tự đặt; lượt AI MN 05:15
  08/12 là lượt tự nhiên đầu tiên. Q3 (K1b, `scheduler.py`) và đợt 1a ở hai tệp khác, hai đường khác ⇒ kiểm tự nhiên tách riêng được (phép Q3 chỉ đọc dòng smart-*).
- Mục 5 (`main.py`, vết bundle) cần công cụ phát lại bundle (`_v11210`) — làm đợt 1b, không gộp để mỗi đợt một phiếu cài, một phép.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| `gpt_analyzer.py` (máy chủ + kho) | `ff0db2020a70cb0c` | `f2ed698daee89e21` (mục 1 · 7 · 8a · 8b) | V11311 · cài 21:18:48 | `thu_dot1_out.txt` · `cai_q11_dot1_cai_out.txt` |
| `combo_super.py` (máy chủ + kho) | `b1145f6a9bd05f7c` | `6d609660a47ac218` (mục 8c · 14) | V11311 · cài 21:18:48 | như trên |
| QD-099 kiem_code | K1 · K2 · K3 | + K4 (Q11 đợt 1a) | V11311 | `kiem_qd099_k4_out.txt` |
| RL-109 | — | 18 ghi chú tại chỗ gốc + sổ rút lại | V11311 | `thu_chan_rl109_out.txt` THU_CHAN_RL109=DAT |
| FU-535 | READY_NOT_DEPLOYED | DEPLOYED_PENDING_LIVE_VERIFY (đợt 1a) | V11311 | khối FU-535 |
| công cụ phiên | — | `dung_ban_sua_dot1.py` (thêm mục 1 · 7 · 14) · `thu_dot1.py` + tệp lái · `cai_q11_dot1.py` · `kiem_tu_nhien_q11_dot1.py` · `do_nguyen_nhan_skip_combo.py` · `rut_lai_rl109.py` | V11311 | — |

## 6. Cổng kiểm

- Phiếu cài (PRJ-INSTALL-CHECKLIST-001 — trích): **quyền** đổi đúng 2 tệp mã, khách 401 trước/sau · **giờ** 21:18 (ngoài 05:00–06:30 · 15:00–18:45 · :04–:06 ·
  19:58–20:30) · **phép kiểm riêng** phép tĩnh mục 8 + phép chạy mục 1 · 7 · 14 (DAT, thử chặn DAT) · **điểm dừng** sha lạ / Traceback / PID không đổi / job ≠ 19 / dòng
  dự đoán mới / 4 bảng khoá lệch · **gỡ về** `cai_q11_dot1.py --go-ve` (bản cũ giữ trên máy chủ, so sha + PID) · **kiểm sau cài** trên thứ đang phục vụ (sha máy chủ · PID ·
  nhật ký 3 phút · route khách · DB máy chủ).
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Tiền đề «verdict combo SKIP cố định do ngưỡng cho 7–8 model» của chính bản đồ em viết (V11290) sai một nửa — phát hiện khi phép chạy cho mục 14 không ăn ở ngày nào;
  rút lại RL-109 tại chỗ gốc, sửa mục 14 thành có điều kiện.
- Ba lỗi của bộ thử (mục 3) — mỗi lỗi làm một phép «đạt» hoặc «trượt» không đúng nghĩa; sửa từng lỗi rồi mới đọc kết quả; thêm phép kiểm nội dung dòng vết nhánh sửa.

## 8. Gỡ về

- Đợt 1a: `python docs/phien_20261206/q10_q11/q11_dot1/cai_q11_dot1.py --go-ve` (trả 2 tệp cũ + khởi động lại + so sha/PID). RL-109 / tài liệu: `git revert`.

## 9. Theo dõi tiếp

- **FU-535 đợt 1a — chạy tự nhiên:** `kiem_tu_nhien_q11_dot1.py 2026-12-08 MN` sau lượt AI MN 05:15 (+ combo); `… 2026-12-08 MT MB` sau lượt MB ~17:42 — lượt MB có cắt
  trần phải có giá trị trước trần trong câu trả lời đã lưu và dòng vết. Báo riêng «đã cài» / «đã chạy tự nhiên».
- **FU-535 còn lại:** đợt 1b mục 5 (vết bundle `main.py`, phát lại bundle) · đợt 2 mục 9 · 15 (`scheduler.py`, sau Q3 chạy tự nhiên đủ 3 miền) · mục 6 ngày 09/12.
- **FU-530 (Q3):** MN · MT 08/12 ~05:05 (hẹn giờ nền) · MB ~17:35. **FU-531 (Q12):** chờ anh trả lời phiếu quyết. **FU-524 (Q7) · FU-536 (Q2):** 08/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q11 «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 (g) |
| `CODE_DID` | máy chủ `gpt_analyzer.py` f2ed698daee89e21 · `combo_super.py` 6d609660a47ac218 (PID 2982610); phép chạy: chỉ trường dự kiến khác | `evidence/thu_dot1_out.txt` · `cai_q11_dot1_cai_out.txt` |
| `DOC_SAID` | bản đồ 3.21 «hằng SKIP do ngưỡng cho 7–8 model» ≠ mã (CHOT_HA đạt được) ⇒ RL-109; FU-535 «READY_NOT_DEPLOYED» ⇒ DEPLOYED_PENDING_LIVE_VERIFY | `docs/SO_RUT_LAI.json` RL-109 · `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi FU-535 (Q11) — đợt 1a (mục 1 · 7 · 8 · 14) ĐÃ CÀI 07/12 21:18, chưa chạy tự nhiên (kiểm MN sáng 08/12, MB chiều 08/12); RL-109 rút lại
nguyên nhân «verdict combo luôn SKIP» ở bản đồ V11290 + gói V11297 · V11306 (CHOT_HA đạt được, 136/204); QD-099 thêm K4; không có mã đi trước tài liệu.
