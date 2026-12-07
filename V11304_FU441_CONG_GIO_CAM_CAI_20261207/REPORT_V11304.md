# V11304 — FU-441 ĐÓNG: cổng giờ cấm CÀI cho Claude Code + MỘT nguồn khung giờ cho ba công cụ (QD-086 C7 · QD-097 mục 2) (07/12/2026)

> Phiên: 07/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** — chỉ máy dev (hook + công cụ), không cài lên máy chủ;
> đã chứng minh chạy THẬT trong harness Claude Code (sổ điểm danh + lượt chặn thật). Không đổi số, không gọi API, không đụng đường ra số.

## 1. Tóm tắt

- **FU-441 · KS0912-2 (hạn 09/12)** — việc của agent: cổng MÁY cho mục 2 «Giờ cấm» của phiếu cài (QD-097, PRJ-INSTALL-CHECKLIST-001 «cổng giờ
  cấm tự động ở FU-441») + đưa ba công cụ về đúng QD-086 C7.
- **Trước (đo V11287 + đo lại hôm nay):** ba công cụ ba khung — `_v10997_khung_gio` 15:00–18:45 (bỏ khung sáng theo tiền đề «MN dời sang 15:00»
  — QD-036, mà QD-086 C7 ghi KHÔNG thi hành; chính docstring tệp này đã cảnh báo «khung 15:00–18:45 để hở đúng lúc MN đang gọi model») · hook
  Cursor 05:00–06:30 + **15:30–18:15** (hở 15:00–15:30 và 18:15–18:45) · **Claude Code không có cổng**. Thêm: ô `matcher` của `.cursor/hooks.json`
  **không có** mẫu bộ cài `_v…_cai….py` / `cai_*.py` ⇒ hook Cursor không bao giờ chạy với lệnh bộ cài (regex chỉ nằm trong tệp hook).
- **Sau — MỘT nguồn `web/backend/_v10997_khung_gio.py`:** `KHUNG_CAM` = 05:00–06:30 + 15:00–18:45 · `PHUT_TRANH` = :04–:06 (cron mỗi giờ phút :05)
  · `la_lenh_cai()` (chỉ tính khi tệp .py được CHẠY bằng python — lệnh đọc tệp như grep/sed không tính; `cai_*.py` theo việc chỉ ở `--cai` /
  `--go-ve`; `systemctl restart|stop|start|reload lottery`) · `gio_duoc_gan_nhat()`.
  - **Hook Claude Code mới `.claude/hooks/chan_cai.py`** nối PreToolUse `Bash|PowerShell` trong `.claude/settings.json`: lệnh cài trong khung cấm ⇒
    **thoát 2 = chặn**, lời chặn nêu khung + giờ được cài gần nhất; khẩn: `DEPLOY_KHAN=1` trong lệnh ⇒ cho qua + ghi `artifacts/deploy_khan_overrides.jsonl`
    (chung sổ với Cursor, có trong git); cổng hỏng + lệnh trông như cài ⇒ chặn (fail-closed); lệnh thường không bao giờ bị chặn vì cổng hỏng;
    giờ giả trong lệnh (`GIA_GIO_VN=`) chỉ làm chặt hơn; điểm danh nhãn `CHAN_CAI`.
  - **Hook Cursor** `governance_guard.py` đọc chung nguồn (dự phòng viết đúng C7 nếu nạp hỏng); matcher `.cursor/hooks.json` thêm
    `_v\d+\w*_cai\w*\.py` · `cai_\w+\.py` · `systemctl (restart|stop|start|reload) lottery`. Matcher hook GHI SỔ deploy (afterShellExecution) giữ
    nguyên — nó ghi AUTOMATION_STATE/HISTORY, mở rộng sẽ đụng luồng bốn mặt §63.
- **Thử chặn `web/backend/_v20261207_thu_chan_gio_cam.py`: 101/101 ca** — lưới giờ 19 ca + ngày code/fix owner khai · 20 lệnh cài/không cài · hook
  Claude Code chạy thật 23 ca (Bash + PowerShell, khẩn, giờ giả, stdin hỏng, cổng hỏng) · hook Cursor 8 ca giờ + 20 lệnh · nối hook · **mã cũ (commit
  d49420c) trượt 7/19 ca lưới giờ (`_v10997`) và 3/8 ca (hook Cursor)** · không để dấu (sổ khẩn thật giữ nguyên sha).
- **Thử sống trong harness (08:29):** lệnh chỉ in chữ «systemctl restart lottery» ⇒ cho qua (giờ được phép); cùng lệnh kèm `GIA_GIO_VN=15:30` (Bash) và
  `GIA_GIO_VN=16:20` (PowerShell) ⇒ **harness CHẶN**, hiện lời chặn. Ngưỡng đóng V11249 («sổ điểm danh có dòng của cả bốn hook trong một phiên Claude
  Code») **đạt**: phiên c6dde3d1 có đầu phiên · cổng commit 15/15 (gồm chống cắt cụt `_v11015`) · chặn cài (`DIEM_DANH_4_HOOK=DAT`) ⇒ **FU-441 CLOSED_PASS**.
- QD-086: thêm phép máy C7 (kiem_code 8 → 9; `_v10920` khớp 9/9) — đúng ghi chú của chính QD-086 «C7 · C8 khi sửa công cụ». CLAUDE.md §56 thêm đoạn hook
  Claude Code + nguồn chung (AGENTS.md · GEMINI.md sinh lại, sáu mặt đồng bộ).
- **Đính chính (PRJ-RETRACTION-001):** khối FU-441 V11249 (02/12) ghi «Matcher Cursor đã nhận bộ cài `_v…_cai….py` (§56)» — chỉ đúng với regex trong tệp hook; ô matcher của
  `.cursor/hooks.json` (thứ quyết định hook có chạy) chưa từng có mẫu `_cai` (đo `git show d49420c:.cursor/hooks.json`) ⇒ hook Cursor không chặn bộ cài
  nào. Không quyết định owner nào dựa vào câu này (FU-441 vẫn để mở). Đính chính đặt ở khối FU-441 mới (trên khối V11249).
- Chỉ máy dev: không tiến trình nào trên máy chủ nạp `_v10997_khung_gio.py` (cron 0 · service 0, đo 07/12); bản máy chủ (khung cũ) chỉ công cụ cũ
  `_v11213_crontab_g2.py` nhập — không chép lên.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* | XÁC_NHẬN · YÊU_CẦU — căn cứ «các mục còn lại em tự xử lý được cũng tiến hành luôn» |
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097 (phiếu cài 6 mục; mục 2 giờ cấm; cổng tự động ở FU-441) | XÁC_NHẬN (căn cứ) |
| 01/12 10:02 | QD-086 C7 — khung cấm deploy 05:00–06:30 + 15:00–18:45; dời MN sang 15:00 (QD-036) KHÔNG thi hành | XÁC_NHẬN (căn cứ) |

Không có lời owner mới sau ~23:55 06/12.

## 3. Đào bới / phát hiện

- Ba khung khác nhau (mục 1) — đo bằng mã cũ commit d49420c chạy trong phép thử (F): `_v10997` cũ cho phép 05:00–06:30 và mọi phút :04–:06; hook Cursor cũ
  cho phép 15:10 · 18:30 · 10:05.
- `.cursor/hooks.json` (d49420c): matcher governance_guard không có `_cai` ⇒ bộ cài không kích hook Cursor (đính chính câu V11249 — mục 1).
- `_v10997_khung_gio.py` có trên máy chủ (sha 0c2745c5c8f71787 = máy dev trước khi sửa, chép theo lô 29/11); cron 0 dòng gọi; trong web/backend máy chủ chỉ
  `_v11213_crontab_g2.py` nhập ⇒ tệp chỉ dùng ở máy dev.
- Khi thử nhanh: `py -3 …` không được nhận (tùy chọn bắt đầu bằng chữ số) ⇒ sửa regex; heredoc làm hỏng `\f` trong chuỗi thử (lỗi của cách thử, đã ghi nhớ)
  ⇒ phép thử viết bằng tệp, chuỗi raw.
- Cổng commit `cong_git_commit.py` bắt chuỗi «git commit» trong lệnh thử nhanh (câu mẫu trong heredoc) ⇒ chạy 15 cổng con thừa lúc 08:24:58 (đạt, vô hại)
  — ghi lại, không sửa (chặn nhầm việc thật tốn hơn bỏ sót — chú thích sẵn trong tệp).

## 4. Hướng xử lý và vì sao chọn

- **Một nguồn, không ba bản chép**: hai hook đọc thẳng `_v10997_khung_gio` — đổi khung một chỗ là đổi hết; phép thử E kiểm cả matcher tĩnh của Cursor.
- **Chỉ tính lệnh CHẠY bằng python**: khung chiều trùng giờ em đọc/đo nhiều nhất — chặn cả lệnh `grep` tên bộ cài sẽ chặn nhầm việc chỉ đọc.
- **Fail-closed có giới hạn**: chỉ khi lệnh trông như lệnh cài; lệnh thường không bao giờ bị chặn vì cổng hỏng (bài học V11120 «chặn mù»).
- **Giữ đường khẩn `DEPLOY_KHAN=1`** như hook Cursor, có sổ trong git — phiếu cài mục 4–5 đòi gỡ về ngay khi thấy lỗi, kể cả trong khung cấm.
- Không đổi hook ghi sổ deploy (afterShellExecution) — nó ghi AUTOMATION_STATE/HISTORY.

## 5. Đã làm gì

- `web/backend/_v10997_khung_gio.py` — khung C7 + phút :04–:06 + `la_lenh_cai` + `gio_duoc_gan_nhat` + `khung_cam_ngan` + `khung_cho_phep`; docstring ghi lý do.
- `.claude/hooks/chan_cai.py` (mới) · `.claude/settings.json` (thêm PreToolUse `Bash|PowerShell`, giữ nguyên hai hook cũ).
- `.cursor/hooks/governance_guard.py` (đọc chung nguồn; dự phòng đúng C7) · `.cursor/hooks.json` (matcher governance_guard).
- `web/backend/_v20261207_thu_chan_gio_cam.py` (mới) ⇒ `docs/phien_20261206/fu441/thu_chan_gio_cam_out.txt`.
- `docs/phien_20261206/fu441/so_qd086_c7.py --ghi` (QD-086 kiem_code C7) · `trich_diem_danh.py` ⇒ `diem_danh_c6dde3d1_2026-12-07.txt`.
- CLAUDE.md §56 (+7 dòng) ⇒ `_v10925_rule_sync_check.py` sinh lại AGENTS.md · GEMINI.md.

## 6. Cổng kiểm

`THU_CHAN_GIO_CAM=DAT` 101/101 · `DIEM_DANH_4_HOOK=DAT` · lượt chặn thật trong harness (Bash + PowerShell) · `_v10920` QD-086 khớp 9/9 · `_v10925` SÁU MẶT ĐỒNG BỘ ·
`_v11027` · `_v11019` · `_v11062 --kiem` · `_v11085` · `_v11088` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Regex `py -3` (sửa) · heredoc làm hỏng `\f` (thử bằng tệp) · cổng commit chạy thừa một lượt vì câu mẫu «git commit» trong lệnh thử (vô hại).

## 8. Gỡ về

`git revert` commit này (kho riêng): bỏ mục PreToolUse thứ hai trong `.claude/settings.json` (hook mới hết chạy ngay), `_v10997_khung_gio.py` ·
`governance_guard.py` · `.cursor/hooks.json` về bản d49420c, QD-086 bỏ kiem_code C7, CLAUDE.md §56 bỏ đoạn mới rồi sinh lại AGENTS.md · GEMINI.md.
Không có gì trên máy chủ phải gỡ.

## 9. Theo dõi tiếp

- FU-441 — đóng. Lượt cài kế tiếp từ Claude Code sẽ đi qua cổng mới (khung chiều 15:00–18:45 ⇒ cài sau 18:45).
- FU-532 · UI1312-1 và FU-528 · SC1312-6 — kiểm sống sau xổ 18:55 hôm nay. FU-524 · QD1312-4 — Q7 sáng 08–10/12.
- Chờ anh: Q2 · Q3 · Q10 · Q11 · Q12 (FU-531) · FU-533 lựa chọn B/C.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 23:55 06/12 «…các mục còn lại em tự xử lý được cũng tiến hành luôn…» · QD-097 01:05:58 · QD-086 C7 01/12 10:02 | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` |
| `CODE_DID` | trước: ba khung, Claude Code không cổng, matcher Cursor thiếu bộ cài; sau: một nguồn, hai hook, thử chặn 101/101, chặn thật trong harness | `fu441/thu_chan_gio_cam_out.txt` · `fu441/diem_danh_c6dde3d1_2026-12-07.txt` |
| `DOC_SAID` | `_v10997` docstring «một nguồn sự thật duy nhất» · PRJ-INSTALL-CHECKLIST-001 «cổng giờ cấm tự động ở FU-441» · khối FU-441 V11249 «Matcher Cursor đã nhận bộ cài `_v…_cai….py` (§56)» | `web/backend/_v10997_khung_gio.py:2` · `CLAUDE.md` · `docs/FOLLOW_UP_TRACKER.md` |

**Lệch:** `_v10997` tự nhận «một nguồn sự thật duy nhất» trong khi hook Cursor giữ khung riêng và Claude Code không có cổng ⇒ nay đúng một nguồn. Câu V11249
về matcher Cursor ≠ ô matcher thật ⇒ đính chính (mục 1).

TanPhatAI cần làm: ghi FU-441 ĐÓNG — Claude Code có cổng chặn lệnh cài trong khung QD-086 C7 (05:00–06:30 + 15:00–18:45) và phút :04–:06 (QD-097 mục 2), một nguồn `_v10997_khung_gio` chung với hook Cursor, thử chặn 101/101, đã chặn thật trong harness; ghi QD-086 thêm phép máy C7; ghi đính chính câu V11249 «Matcher Cursor đã nhận bộ cài» (matcher hooks.json chưa từng có mẫu đó); không có mã chạy máy chủ đổi.
