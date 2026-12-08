# V11328 — ĐỢT CÀI TỐI 08/12 ĐÃ CÀI 18:52: Q11 đợt 2 (mục 9 · 15) + Q12 C2 (phép C27) · C3a — chỉ vết / nhật ký / chú thích / phép tự kiểm (08/12/2026)

> Phiên: 08/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** — đã cài, kiểm sau cài trên thứ ĐANG PHỤC VỤ (sha máy chủ · PID · route · 4 bảng
> khoá); **chưa chạy tự nhiên** (smart-ensemble 05:00 09/12 · bộ tự kiểm 18:05 09/12). Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI Q11 · Q12).
> Không đổi số / chấm / quyền: phép tĩnh + phát lại chứng minh số · strength · nhãn · FINAL giống hệt (mục 6).

## 1. Tóm tắt

- **Đã cài 18:52 08/12** (`dot_toi_0812/cai_dot_toi.py --cai`, phiếu cài 6 mục `dot_toi_0812/phieu_cai_toi.md`): 4 tệp — sha máy chủ = bản sửa 4/4 · PID 2990981 → 3141846 ·
  19 job · 0 Traceback trong 3 phút · health 200 · khách chưa đăng nhập `/choi` 401 · bảng vốn 401 · 0 dòng predictions / final_bundles mới cho 08/12 · nội dung dòng cũ 4 bảng
  khoá GIỮ NGUYÊN. Kiểm lại `--sau-cai` 18:56: ĐẠT.
- **Nội dung:** Q11-9 vết smart-ensemble ghi tên cặp ML THẬT (+ khoá `cap_ml`; khoá cũ giữ cho bộ đọc) · Q11-15 nhật ký VERIFY_DEFERRED / DOWNSTREAM_BLOCKED nói đúng «H2 đã
  nghỉ» ở cả 3 miền · Q12 C2: phép tự kiểm **C27** (4 bản chép hạn output trong tệp lớn đọc bằng AST, so mốc FINAL) + chú thích early_block trỏ đúng phép · C3a chú thích
  vân tay nói đúng độ phủ băm (RL-111).
- **Kèm:** QD-099 kiem_code **K6** (mã mới ĐẠT · thử chặn 55/55 · mã trước cài trượt 14 dấu hiệu) · số phép bộ tự kiểm **26 → 27** ở CLAUDE.md · .cursorrules ·
  .Antigravityrules.md · .AGENT.md · playbook (+ sinh lại AGENTS.md · GEMINI.md — sáu mặt đồng bộ) · hai bộ kiểm Q11 (1a · 1b) nhận sha `gpt_analyzer.py` sau cài.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — QD-099; chỉ thị Q11: «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.» · Q12: «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.» | YÊU_CẦU · XÁC_NHẬN |
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — QD-100 (đợt cài theo kế hoạch đã báo, sau Q3 đủ 3 miền) | YÊU_CẦU |

## 3. Đào bới / phát hiện

- **Kiểm trước** (18:16 + lúc cài 18:51:58): sha máy chủ = kho = bản đang phục vụ 4/4; dịch vụ active · health 200 · khách 401; bản sửa = bản đã thử (DUNG_TOI_0812=DAT ·
  THU_C27=DAT · THU_TOI_SCH=DAT); điều kiện riêng Q3 MB chạy tự nhiên ĐẠT (17:46 — V11326); lượt chấm 18:45 đã ghi xong 3 miền (KQ_MDE_1845=XONG 18:48) ⇒ băm 4 bảng
  khoá không báo lệch giả.
- **Phép kiểm sau cài** chạy trên thứ đang phục vụ (PRJ-INSTALL-CHECKLIST-001 mục 6): sha máy chủ · PID · số job · Traceback · route khách · dòng mới · băm nội dung 4 bảng khoá.

## 4. Hướng xử lý và vì sao chọn

- Một lần khởi động lại cho cả 4 tệp; cài sau 18:45 và sau lượt chấm 18:45, trước 19:58 (tránh job chấm 20:00 · 20:20), ngoài phút :04–:06 (QD-086 C7 · QD-097).
- Đo trước, cài sau: phát lại Q7 + phép biên Q12 (V11327) chạy trên ảnh chụp 18:48 khi máy chủ còn bản cũ — mã phát lại trùng mã đã sinh lượt 08/12.
- Số «27 phép» chỉ ghi SAU khi cài (công cụ từ chối nếu chưa có CAI_DOT_TOI=DAT); K6 thêm sau cài (trước cài sổ quyết định sẽ báo QD-099 TRÔI).

## 5. Đã làm gì

| tệp | sha trước (bỏ CR) | sha sau | thay lúc |
|---|---|---|---|
| `scheduler.py` | `520352c9c1fc068f` | `d22966be1484e0ba` | 18:52:12 |
| `gpt_analyzer.py` | `cd6cd51e9d393f52` | `86abf4e39358e95b` | 18:52:12 |
| `_v10979_early_block.py` | `b6ca1f44f0c2b4dd` | `5ec0f3834c79fa3e` | 18:52:13 |
| `_v10900_consistency_guard.py` | `cd53663d6b4802c5` | `e4b3949c666fc349` | 18:52:13 |

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| 4 tệp máy chủ | bản đang phục vụ 07/12 | bản sửa đợt tối (khởi động lại 18:52:13) | V11328 | `cai_dot_toi_cai_out.txt` CAI_DOT_TOI=DAT · `cai_dot_toi_sau_cai_out.txt` |
| QD-099 kiem_code | K1–K5 | + K6 | V11328 | `kiem_qd099_k6_out.txt` |
| số phép bộ tự kiểm | «26 phép» | «27 phép» (+ ghi chú C27) | V11328 | `rule_sync_check_2026-12-08_out.txt` SÁU MẶT ĐỒNG BỘ |
| bộ kiểm Q11 1a · 1b | chỉ nhận gpt_analyzer `cd6cd51e…` | nhận thêm `86abf4e3…` (C3a chỉ đổi chú thích) | V11328 | đọc mã |

## 6. Cổng kiểm

- Phiếu cài (PRJ-INSTALL-CHECKLIST-001 — trích `dot_toi_0812/phieu_cai_toi.md`): **quyền** đổi đúng 4 tệp mã, không route / quyền / lệnh ghi DB mới, khách 401 trước/sau ·
  **giờ** 18:52 (ngoài khung cấm, sau lượt chấm 18:45, trước 19:58) · **phép kiểm riêng** C3a · C2a · Q11-15 phép tĩnh cây cú pháp giống hệt (DUNG_TOI_0812) — C2b
  `thu_c27.py` bản sạch 4/4 · cấy 4 kiểu lỗi bị bắt 4/4 (THU_C27) — Q11-9 `thu_toi_sch.py` phát lại smart-ensemble / smart-ml: số · strength · nhãn giống hệt, bản cấy lỗi
  bị bắt (THU_TOI_SCH) · **điểm dừng** sha lạ / tải lên lỗi / dịch vụ không lên / Traceback / PID không đổi / job ≠ 19 / khách không 401 / dòng mới / 4 bảng khoá lệch ·
  **gỡ về** `cai_dot_toi.py --go-ve` (~1 phút, so sha + PID) · **kiểm sau cài** trên thứ đang phục vụ (mục 1).
- QD-099 K6: mã mới ĐẠT · thử chặn 55/55 · mã trước cài trượt 14 dấu hiệu (RM-15).
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10925` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép kiểm lượt chấm (`phien_20261204/du_phong_off/kiem_mde_truoc_cai.py`) ghi đè tệp kết quả cũ ngày 04/12 đã commit ⇒ chuyển bản 08/12 sang `dot_toi_0812/` (tên có
  ngày), trả tệp 04/12 từ git.

## 8. Gỡ về

- `python docs/phien_20261206/dot_toi_0812/cai_dot_toi.py --go-ve` — trả 4 tệp cũ (giữ trên máy chủ, đuôi `pre_dot_toi_0812`) + khởi động lại + so sha / PID (~1 phút).
- Tài liệu: revert commit (K6 · số phép 27 · ghi chú QD-099).

## 9. Theo dõi tiếp

- **09/12 05:00** smart-ensemble lượt đầu trên mã mới: mọi dòng có `cap_ml` = `models_used` (tên DB) ⇒ `dot_toi_0812/kiem_tu_nhien_toi.py 2026-12-09` (báo riêng «đã chạy
  thật»). Traceback / thiếu dòng ⇒ gỡ về.
- **09/12 18:05** bộ tự kiểm: có dòng C27 trạng thái OK, tổng 27 phép.
- **FU-535 (hạn 09/12):** đợt 1a + 1b đủ 3 miền (V11326) · mục 6 (V11317) · đợt 2 (bản này) ⇒ đóng khi lượt 09/12 đạt.
- **FU-531 (Q12, hạn 13/12):** C2 · C3a đã cài; C1 còn làm được theo nguyên tắc; A/D chờ anh quyết từng mục (phép biên A1 + D4 — V11327).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q11 «chỉ là vết, nhật ký hoặc nhãn … thực hiện theo gate hiện hành» + Q12 «đồng ý nguyên tắc …» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | máy chủ 4 tệp = bản sửa (sha ở mục 5), PID 2990981 → 3141846, 19 job, 0 Traceback, khách 401, 0 dòng mới, 4 bảng khoá giữ nguyên | `evidence/cai_dot_toi_cai_out.txt` · `_sau_cai_out.txt` |
| `DOC_SAID` | CLAUDE.md §55 + 4 mặt sửa tay «26 phép» ⇒ «27 phép» (đúng từ lượt 18:05 09/12); AGENTS.md · GEMINI.md sinh lại | `rule_sync_check_2026-12-08_out.txt` |

TanPhatAI cần làm: ghi đợt cài tối 08/12 ĐÃ CÀI 18:52 (DEPLOYED, chưa chạy tự nhiên): Q11 đợt 2 mục 9 · 15 (FU-535) + Q12 C2 (phép C27) · C3a (FU-531) — chỉ vết / nhật ký /
chú thích / phép tự kiểm; QD-099 thêm K6; bộ tự kiểm nay 27 phép (lượt đầu 18:05 09/12); theo dõi 05:00 09/12 (cap_ml) + 18:05 09/12 (C27); không có mã đi trước tài liệu.
