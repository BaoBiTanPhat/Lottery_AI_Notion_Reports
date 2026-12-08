# V11326 — chiều 08/12: Q3 K1b chạy tự nhiên MB ĐẠT ⇒ đủ 3 miền, ĐÓNG FU-530 · Q11 đợt 1a + 1b chạy tự nhiên MT · MB ĐẠT ⇒ đợt 1 đủ 3 miền (08/12/2026)

> Phiên: 08/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): Q3 K1b và Q11 đợt 1a + 1b — **RUNTIME_PROVEN** trên lượt thật 08/12 ở cả ba miền (mã đang
> phục vụ = kho 4/4 lúc 17:47, PID 2990981 — không khởi động lại từ 07/12 21:50:23). Q11 đợt 2 (mục 9 · 15) — **chưa cài** (đợt tối, bản sau).
> Căn cứ: QD-100 điểm 1 (báo riêng từng miền) + QD-099 (chỉ thị Q3). **Không cài gì, không ghi gì lên máy chủ** trong bản này.

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này không đo hiệu quả của bạch thủ hay của bản sửa nào — chỉ kiểm lượt thật có đi đúng đường mã đã cài, không chấm trúng/trượt.

- **Q3 K1b (FU-530) — MB ĐẠT ⇒ đủ 3 miền ⇒ ĐÓNG (`CLOSED_PASS`).** Lượt `rerun_post_mt` 17:30 có đủ 2 dòng smart-ensemble / smart-ml MB; `overlap` đã lưu = vùng giao
  tính lại theo khoá K1b ở cả 2 dòng (1 dòng vùng giao ≥ 2 số). Sáng: MN · MT 4/4 dòng (V11313).
- **Q11 đợt 1a (FU-535) — MT · MB ĐẠT.** Nhật ký từ 00:00 (cộng dồn qua các miền): «lane=official» 6 → 9 · «lane=shadow» 0 · «[OFFICIAL] Injected» 6 → 9 · hệ số AI thật
  2 → 3 · 0 Traceback · 0 lỗi vết. **MB: nhánh cắt trần strength chạy thật lần đầu sau cài** — nhật ký cắt trần 1 lần · analysis_text có trường trước trần 1 · vết có trường trước trần 1 (gpt-oss-120b 7,0 → 6,0).
- **Q11 đợt 1b (FU-535) — MT · MB ĐẠT.** Bundle MT 1396 MT 2026-12-08 16:37:35 (ACTIVE): BT 76 · hạng 1 76 · hệ số làn {'0.95': 4, '1.0': 6} · nguồn giải «AGGREGATED_7_PRIZES_FROM_4_MODELS»; bundle MB 1398 MB 2026-12-08 17:32:03 (ACTIVE): BT 55 · hạng 1 55 · hệ số làn {'1.0': 10} · nguồn giải «AGGREGATED_7_PRIZES_FROM_4_MODELS». Tổng số phiếu theo hệ số làn = model_count 10 ở cả hai; ngày thường (bạch thủ =
  hạng 1) ⇒ vết KHÔNG mang «GHI ĐÈ» (đúng). Nhánh ghi đè (FU-429) vẫn chưa gặp ngày thật.
- **Sửa nhỏ — tệp kết quả phép 1b:** lượt có `--tu` từng ghi đè tệp kết quả lượt sáng (MN) đã commit ⇒ nay lượt có `--tu` ghi tên riêng theo miền của bundle tìm được
  (`…_MT_out.txt` · `…_MB_out.txt`); tệp lượt sáng trả về đúng bản đã commit (không đổi nội dung).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — QD-100; điểm 1 (chỉ thị TanPhatAI owner chuyển): «**1.** Báo kết quả thật riêng từng miền cho Q3/FU-530 và Q11/FU-535; chưa đủ MB thì không đóng toàn bộ. Không hồi tố FINAL đã khóa.» | YÊU_CẦU |
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — QD-099; chỉ thị Q3: «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.» | YÊU_CẦU · XÁC_NHẬN |

Không có lời mới của owner sau 08/12 ~14:05 («Xem dùm a» — V11325).

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: mục này không tuyên bố hiệu quả — chỉ đọc dòng thật của lượt 08/12.

- **Q3 — hai dòng thật MB** (`kiem_tu_nhien_fu530.py 2026-12-08 MB`, 17:46):
  - `MB smart-ensemble  rerun_post_mt  17:30:34 main ["55", "75"] · overlap ['55']`
  - `MB smart-ml        rerun_post_mt  17:30:35 main ["55", "27"] · overlap ['55', '27']`
- **Q11 đợt 1a — combo:** MT SKIP (ai_chain): ghi chú mục 14 không · ngưỡng > nguồn: không · lý do: ⚡ SUPER: Chỉ 2/3 models đồng thuận, strength=5.0 — không đủ tín hiệu [need ≥3votes+≥5.5str]. MB SKIP (ai_chain): ghi chú mục 14 không · ngưỡng > nguồn: không · lý do: ⚡ SUPER: Chỉ 1/3 models đồng thuận, strength=3.3 — không đủ tín hiệu [need ≥3votes+≥5.5str].
- **Q11 đợt 1a — vết MB:** 3 dòng vết, 1 dòng mang `strength_truoc_tran_mb` — gemini-2.5-flash 5.0 · gpt-oss-120b 6.0(trước trần 7.0) · claude-opus-4-6 3.5.
- **Neo mã đang phục vụ** (`kiem_song/sha_dang_phuc_vu.py`, 17:47): scheduler.py `520352c9c1fc068f` · gpt_analyzer.py `cd6cd51e9d393f52` · combo_super.py
  `6d609660a47ac218` · main.py `245d0219cacf240e` — máy chủ = kho 4/4 · PID 2990981 (lên 07/12 21:50:23) — cùng tiến trình với lượt sáng.
- **Tệp kết quả bị đè:** lượt 16:50 của phép 1b (có `--tu`) ghi cùng tên với lượt 05:19 ⇒ tệp MN đã commit bị thay bằng kết quả MT trên máy dev (chưa commit). Phát
  hiện bằng `git status` trước khi ghi tài liệu; tách bản MT ra tên riêng, trả bản MN từ git. Phép 1a · Q3 vốn đặt tên theo miền — không dính.

## 4. Hướng xử lý và vì sao chọn

- Báo **từng miền, ngay sau lượt thật** (QD-100 điểm 1): MT báo lúc ~16:52, MB trong bản này; đóng FU-530 chỉ khi MB đạt («chưa đủ MB thì không đóng toàn bộ»).
- FU-535 **không đóng**: đợt 1 đủ 3 miền nhưng đợt 2 (mục 9 · 15) chưa cài — cài tối nay nếu đủ điều kiện, chạy tự nhiên 05:00 09/12 + bộ tự kiểm 18:05 09/12.
- Neo sha lại ở 17:47 thay vì dựa lần neo 05:21: lượt chiều cần bằng chứng riêng rằng tiến trình đang chạy vẫn là bản đã cài.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| FU-530 (Q3 K1b) | MN · MT ĐẠT, MB chờ | **MB ĐẠT ⇒ đủ 3 miền ⇒ `CLOSED_PASS`** | V11326 | `q3/kiem_tu_nhien_fu530_2026-12-08_MB_out.txt` |
| FU-535 (Q11 đợt 1a + 1b) | MN ĐẠT, MT · MB chờ | **MT · MB ĐẠT ⇒ đợt 1 đủ 3 miền**; đợt 2 chờ cài tối | V11326 | `kiem_tu_nhien_q11_dot1_2026-12-08_{MT,MB}_out.txt` · `kiem_tu_nhien_q11_dot1b_2026-12-08_{MT,MB}_out.txt` |
| neo mã đang phục vụ | 05:21 4/4 | 17:47 4/4, cùng PID | V11326 | `kiem_song/sha_dang_phuc_vu_2026-12-08_1747_out.txt` |
| `kiem_tu_nhien_q11_dot1b.py` | lượt có `--tu` ghi `…_<ngày>_out.txt` (đè lượt sáng) | lượt có `--tu` ghi `…_<ngày>_<miền>_out.txt`; lượt không `--tu` giữ tên cũ | V11326 | lượt MB 17:46 ghi `…_MB_out.txt`, tệp MN không đổi |
| đầu ra cổng V11325 | chưa commit | commit kèm bản này | V11326 | `cong_bao_cao_v11325_1_toan_dai.txt` · `_2_ban.txt` |

## 6. Cổng kiểm

- Phiếu cài: **không áp dụng** — bản này không cài gì.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép 1b đè tệp kết quả lượt sáng (mục 3) — bắt được trước khi commit, đã tách tên.
- Hook giờ cấm (FU-441) chặn một lệnh `grep` CHỈ ĐỌC trong khung 15:00–18:45 (dương tính giả) — không lách cổng; đọc tệp bằng công cụ đọc.
- Hoãn đồng bộ DB máy dev tới sau 18:45: bộ đồng bộ đọc toàn bộ DB trên máy chủ — làm trong khung 15:00–18:45 có thể đè lên lượt MB đang chạy.

## 8. Gỡ về

- Không cài gì trên máy chủ ⇒ không có gỡ về máy chủ. FU-530 mở lại = thêm khối trạng thái mới (sổ chỉ thêm). Sửa tên tệp 1b: revert commit.

## 9. Theo dõi tiếp

- **FU-535 (Q11, hạn 09/12):** đợt 2 (mục 9 · 15) cài tối 08/12 sau 18:45 nếu đủ điều kiện (bộ cài `dot_toi_0812/cai_dot_toi.py` đòi Q3 MB ĐẠT — nay đã có);
  chạy tự nhiên: smart-ensemble 05:00 09/12 (`cap_ml`) · bộ tự kiểm 18:05 09/12 (C27). Nhánh ghi đè FU-429 chờ ngày ghi đè thật.
- **FU-524 (Q7):** 18:15 trích nhật ký lượt combo MT · MB; sau đồng bộ DB phát lại lượt 08/12.
- **FU-531 (Q12):** phép biên A1 + D4 (nhãn · strength phiếu AI ⇒ 5 thẻ FINAL) — bộ đo đã viết, chạy sau đồng bộ DB tối nay.
- **Chờ anh:** FU-539 (hạn 10/12) · FU-538 · FU-540 · Q12 từng mục (hạn 13/12) · FU-462 phạm vi (sáng 09/12 kiểm đêm thứ 7).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» + QD-100 điểm 1 «báo riêng từng miền … chưa đủ MB thì không đóng toàn bộ»; 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + Q3 «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-100 · QD-099 |
| `CODE_DID` | máy chủ = kho 4/4 (PID 2990981); lượt thật MB 17:30: overlap = K1b 2/2; AI MT · MB nhật ký đúng, MB cắt trần có vết; bundle MT 1396 · MB 1398 có số phiếu theo hệ số làn | `evidence/` (tệp kết quả) |
| `DOC_SAID` | V11313 ghi «MB chờ ~17:35» · «MT · MB chờ chiều» — khớp: nay đã chạy và ĐẠT | `REPORT_V11313` |

TanPhatAI cần làm: ghi FU-530 (Q3 K1b) ĐÓNG — chạy tự nhiên đủ 3 miền 08/12 ĐẠT; FU-535 (Q11) đợt 1a + 1b đủ 3 miền ĐẠT (MB cắt trần có vết), còn đợt 2 cài tối
08/12 + chạy tự nhiên 09/12; nhánh ghi đè FU-429 chưa gặp ngày thật; không có mã đi trước tài liệu.
