# V11305 — Chỉ thị 07/12 đợt 1: FU-532b ĐÃ CÀI (chỉ chấm ✓/✗ khi hệ dò xong) · FU-454 làm rõ «15:43» + sửa chữ phép 10 ĐÃ CÀI · FU-441 phạm vi thật + vá · QD-099 (07/12/2026)

> Phiên: 07/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): FU-532b **DEPLOYED** (chờ RUNTIME_PROVEN ở lượt xổ 07/12 — kiểm 18:55) ·
> phép 10 **DEPLOYED** (chạy thật trên máy chủ ở chế độ không ghi; lượt cron tự nhiên 14/12 08:10 — `FU-534`) · FU-441 vá **CODE_PUSHED** (máy dev, đã chặn thật
> trong harness). Không đổi số chính thức, không đổi giao diện, không gọi API.

## 1. Tóm tắt

**Căn cứ:** owner 07/12 ~11:13 *«Xem và tiến hành xử lý dùm anh»* kèm hai bài TanPhatAI (phản biện V11300–V11304 + «CHỈ THỊ — XỬ LÝ TỪNG BƯỚC ĐẾN FINAL») — chép nguyên văn
`docs/phien_20261206/chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md`; ghi thành **QD-099** (phần được làm ngay · phần phải trình riêng). Bản này là **đợt 1**
(ba việc «xử lý ngay» mục 2 của chỉ thị); Q3 cài tối nay sau 18:45; Q10 · Q11 · Q12 · Q2 · B/C ở các bản sau (mục 9).

**FU-532b — dấu ✓/✗ trước khi hệ dò xong.**
- *Lỗi (đọc mã):* `_v10877_choi_history.compute_view` coi «đã xổ» = có ÍT NHẤT MỘT đài (`drawn = bool(stations)`) ⇒ kết quả về từng phần, hoặc đủ đài
  mà hệ chưa dò, vẫn bị chấm ✓/✗ và tính tiền trên tập đài thiếu. TanPhatAI nghi đúng.
- *Đo thực tế (DB máy chủ, chỉ đọc, 90 ngày = 270 miền-ngày):* 0 miền-ngày thiếu đài ở trạng thái cuối · 0 miền-ngày các đài ghi cách nhau > 60 giây
  (bộ cào chờ đủ đài + đủ giải rồi ghi một lượt) · bundle được dò chậm nhất **4 giây** sau đài đầu · cờ «đã dò» = 1 ở cả 270 ⇒ 90 ngày qua lỗi **chưa
  từng lộ quá vài giây**, nhưng mã không chặn: ngày bộ cào hết lượt chờ khi thiếu đài (VERIFY_DEFERRED) thì trang chấm sai tới khi cào bù xong.
- *Sửa (không mở rộng API, không đổi giao diện — đúng giới hạn chỉ thị):* «đã xổ» = có kết quả **VÀ** cờ hệ đã dò xong `daily_stats.<miền>_verified = 1`
  (cờ chỉ đặt khi đủ đài + đủ giải — mọi đường đặt cờ đã soát); chưa dò / không đọc được cờ ⇒ không chấm số nào ⇒ trang hiện trạng thái «⏳ CHỜ KẾT QUẢ» đã duyệt.
- *Thử (RM-15):* (A) hàm thật 10 trạng thái × 3 miền — chưa xổ · về một phần · đủ mà chưa dò · dò xong trúng · dò xong trượt · thiếu dòng cờ · thiếu cột · thiếu
  bảng · không có số · chuyển ngày: **mã mới 30/30, mã đang chạy 15/30** (trượt đúng các ca chờ); (B) dữ liệu thật 90 ngày: JSON mới **giống hệt** cũ;
  (C) dựng chính `choi.html` đang phục vụ trong Edge: ca về một phần mã cũ hiện «10✓ · TRÚNG · +4,00tr · 1 đài», mã mới «10⏳ · ⏳ CHỜ KẾT QUẢ»; lỗi API ⇒ «?» +
  «Chưa tải được». Kiểm trước trên **DB máy chủ** (bản chép ở thư mục tạm): 90/90 dòng 30 ngày giống hệt.
- *Cài 07/12 11:29* (phiếu cài 6 mục viết trước): sha `d5e9f44110af5dfd → 0c66d6a036c0876e` · PID 2848636 → 2915193 · 19 job · 0 Traceback · health 200 ·
  khách 401 ×3 · tệp ĐANG PHỤC VỤ chạy trên DB máy chủ = bản giữ lại ở 90/90 dòng · nội dung dòng cũ 4 bảng khoá = ảnh chụp 07:35 (`BANG_KHOA_FU532B=DAT`).

**FU-454 — «dữ kiện tuần tạo 15:43 cùng ngày» trong lượt 08:10.**
- *Gốc:* «(tạo 15:43 thứ Hai)» là **chữ viết cứng** trong thông điệp phép 10 (`_v10800_timetable_selfcheck.py:291`), không phải giờ đọc từ dữ liệu.
- *Giờ thật (DB máy chủ):* khoá tuần 30/11 trở về trước ghi đúng 15:43:01 thứ Hai (lượt freeze); khoá tuần **07/12 ghi 00:07:09 thứ Hai** — nhật ký truy cập
  cho thấy một phiên admin mở /choi đúng giây đó (từ G4, mã ghi khoá ở **lần đầu** bảng vốn được tính trong tuần). Không phải lỗi múi giờ, không phải dữ liệu
  sai; phán quyết phép 10 (tuần TRƯỚC đủ 3 miền) và kết luận 11/11 ĐẠT **không đổi**.
- *Sửa:* phép 10 in giờ ghi THẬT; sửa chú thích + câu đầu tệp «10 bất biến» → 11 phép. Cài 11:35 (không khởi động lại — tệp chỉ chạy bằng cron); chạy chính tệp
  trên máy chủ ở chế độ không ghi ⇒ «(ghi 07/12 00:07:09)». Lượt cron tự nhiên 14/12 08:10 theo dõi ở **FU-534**.

**FU-441 — phạm vi bảo vệ thật** (chi tiết `evidence/PHAM_VI_FU441.md`).
- *Thử thật trong phiên* (lệnh `echo` vô hại, giờ giả 15:30): Bash phiên chính **chặn** · Bash tác tử con **chặn** · công cụ chạy lệnh Desktop Commander
  **LỌT** · tải tệp lên máy chủ trực tiếp **LỌT** ⇒ vá: matcher hook thêm hai công cụ Desktop Commander (đọc cả `input`) · `la_lenh_cai` nhận `scp`/`pscp`/`rsync`
  có đích ngoài `/tmp` + `sftp put` (tải về không tính) · matcher Cursor thêm · **cổng commit** (trước chỉ Bash) soát thêm PowerShell + Desktop Commander. Thử
  lại sau vá: cả hai đường **bị chặn**.
- *Quyền khẩn:* `DEPLOY_KHAN=1` — mọi tác tử dùng được, không xác thực; sổ khẩn 2 dòng (02/08) nhưng **không ai đọc** ⇒ bản tin đầu phiên thêm mục [8]
  liệt kê lần khẩn 14 ngày qua + ngày code/fix ±14 ngày và đưa vào «CẦN NÊU VỚI OWNER». Ngày code/fix (`docs/NGAY_CODE_FIX.json`, 1 ngày 06/08 có nguyên văn
  owner) — luật chữ «chỉ owner», không cổng máy. Đề xuất (owner quyết): khẩn phải kèm mã FU/QD + lý do.
- *Phạm vi:* **cổng máy dev** cho lệnh tác tử gõ — **không phải cổng máy chủ**; tác tử không có hook, thao tác tay, mã nhúng tự mở kết nối, lệnh từ xa sửa
  tệp trực tiếp chỉ có luật chữ + phiếu cài + phép drift K3.
- *Thử chặn* `_v20261207_thu_chan_gio_cam.py` **146/146** (V11304: 101) — mã V11304 trượt 7/15 dạng tải lên, 3/7 sự kiện hook.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm hai bài TanPhatAI dán nguyên khối (nguyên văn: `evidence/BAI_TANPHATAI_0712_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Khối «CHỈ THỊ» do TanPhatAI viết; câu «Owner đồng ý với các khuyến nghị đã trình sau V11304» là TanPhatAI thuật lại — không phải nguyên văn owner (QD-099 ghi rõ).
Yêu cầu trong chỉ thị cho đợt này: FU-532 «thử ba miền: chưa xổ; kết quả mới về một phần; đủ kết quả nhưng chưa verify; verify xong trúng/trượt; dữ liệu thiếu,
API lỗi; chuyển ngày … Nếu cần mở rộng API hoặc thay thiết kế ngoài phạm vi đã duyệt, trình rõ trước khi thực hiện» · FU-454 «Kiểm timestamp, múi giờ, nguồn và
phép kiểm; sửa nếu xác minh được lỗi, không suy đoán» · FU-441 «đường cài không qua hook/matcher, quyền dùng override khẩn và nhật ký override».

## 3. Đào bới / phát hiện

- FU-532: đọc `_v10877_choi_history.py:129` (`drawn = bool(stations)`) · `choi.html` (thẻ + bảng lịch sử chỉ xét `drawn`) · đường ghi `lottery_results`
  (`scheduler.py` vòng chờ đủ đài D1 + đủ giải D2 tối đa 30 lượt rồi mới ghi) · mọi chỗ đặt cờ `<miền>_verified` (verify lần đầu · cào bù H2 · đối soát
  fallback — đều sau khi đủ). Đo 90 ngày trên DB máy chủ (`chi_thi_0712/do_trang_thai_ket_qua.py`): số ở mục 1.
- FU-454: chữ cứng ở `_v10800:291`; `money_board_lock.locked_at` 13 tuần (bảng (3) của tệp đo); nhật ký truy cập 07/12 00:07:09 (/choi + bảng vốn + lịch sử, tự
  làm mới mỗi 60 giây — phiên đã đăng nhập); mã G4 `_v10759_money_board._board_official` ghi khoá khi `lock is None`.
- FU-441: thử thật 4 đường (mục 1); đọc `chan_cai.py` (lọc thô `_THO`, lấy lệnh `_lenh`) · `.claude/settings.json` · `cong_git_commit.py` (matcher chỉ Bash) ·
  sổ khẩn (2 dòng 02/08) · `NGAY_CODE_FIX.json` (1 ngày) · bản tin đầu phiên (không đọc sổ khẩn).
- So sha 7 tệp kho ↔ máy chủ trước khi sửa (`chi_thi_0712/so_sha_may_chu.py`): khớp cả 7 (scheduler · choi_history · _v10800 · money_board · choi.html · main · database).
- Khởi động lại giữa trưa an toàn: 08:10 → 15:43 không có job dịch vụ; chạy bù lúc khởi động chỉ xét job lấy kết quả đã qua giờ (sớm nhất MN 16:30).
- Bộ kiểm sổ quyết định trước commit báo QD-047 K3 «TRÔI» — phép drift: `_v10997_khung_gio.py` ba bản ba đường (máy chủ giữ bản cũ 29/11 không ai nạp · git
  V11304 · bản làm việc) — trạng thái chờ commit, không phải sửa thẳng máy chủ; sau commit về nhóm «git đi trước» (trong trần).

## 4. Hướng xử lý và vì sao chọn

- FU-532b dùng **cờ dò xong của chính hệ** (một nguồn sự thật, đặt sau phép đủ đài + đủ giải) thay vì tự đếm đài ở trang; giữ dạng API + giao diện đã duyệt
  (chỉ thị cấm mở rộng khi chưa trình). Ngày cũ không bao giờ dò xong (90 ngày: 0) sẽ hiện «⏳ CHỜ KẾT QUẢ» — đổi chữ riêng cho ca đó là đổi giao diện ⇒ cần
  ảnh duyệt, chưa làm.
- FU-454 chỉ sửa **chữ** (phán quyết không đổi) — lỗi đã xác minh, đúng «sửa nếu xác minh được lỗi».
- FU-441: vá hai đường lọt đã chứng minh + làm **minh bạch** đường khẩn; KHÔNG tự thêm xác thực cho khẩn (đổi thủ tục khẩn là việc owner quyết — đề xuất ở mục 1).

## 5. Đã làm gì

- `web/backend/_v10877_choi_history.py` (FU-532b, +19 −3) — bộ dựng `fu532/b/dung_ban_sua_b.py`, thử `thu_trang_thai_fu532b.py`, phiếu `phieu_cai_fu532b.md`, cài
  `cai_fu532b.py`, bảng khoá `bang_khoa_sau_cai.py`; ảnh `anh_fu532b_cu_ve_mot_phan.png` · `anh_fu532b_moi_ve_mot_phan.png`.
- `web/backend/_v10800_timetable_selfcheck.py` (phép 10) — `chi_thi_0712/cai_fu454_phep10.py` + phiếu `phieu_cai_fu454_phep10.md`.
- `web/backend/_v10997_khung_gio.py` (nhận tải lên) · `.claude/hooks/chan_cai.py` · `.claude/hooks/cong_git_commit.py` · `.claude/settings.json` · `.cursor/hooks.json` ·
  `web/backend/_v10920_session_start.py` (mục [8] + hàm `kiem_cai_khan`) · `web/backend/_v20261207_thu_chan_gio_cam.py` (mục H).
- `docs/OWNER_DECISION_LEDGER.json` QD-099 (`chi_thi_0712/so_qd099.py`) + `web/backend/_v20261207_kiem_qd099.py` (thử chặn 11/11; mã cũ trượt 11/11).
- CLAUDE.md §56 cập nhật đoạn FU-441 ⇒ AGENTS.md · GEMINI.md sinh lại (`_v10925` SÁU MẶT ĐỒNG BỘ). Sổ tương tác: dòng 11:13 + dòng cập nhật.

## 6. Cổng kiểm

THU_FU532B=DAT · KIEM_TRUOC_FU532B=DAT · CAI (máy chủ lên, PID đổi, 0 Traceback) · SAU_CAI_FU532B=DAT · BANG_KHOA_FU532B=DAT · THU_PHEP10=DAT · CAI_PHEP10=DAT ·
THU_CHAN_GIO_CAM=DAT 146/146 · KIEM_QD099=DAT (+ thử chặn 11/11) · chặn thật trong harness (Desktop Commander + tải lên) · `_v10925` · `_v11027` · `_v11062 --kiem` ·
`_v11085` · `_v11088` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bộ cài FU-532b dừng ở phép so SAU cài: bản giữ lại không có đuôi `.py` ⇒ `spec_from_file_location` trả None (lỗi của phép kiểm, không của bản cài — dịch vụ đã
  lên đủ). Không cài lại: sửa phép (chỉ rõ bộ nạp mã nguồn), chạy `--sau-cai` ⇒ ĐẠT; phép bảng khoá của lượt đó chưa in ⇒ đo lại bằng mốc ảnh chụp 07:35
  (`bang_khoa_sau_cai.py`). Bài học cũ lặp lại: phép kiểm sau cài phải chạy thử trên ĐÚNG đường tệp sẽ dùng.
- Bản vá FU-441 đầu viết qua heredoc ⇒ `\b` thành ký tự backspace (0x08) trong bộ lọc thô ⇒ lệnh tải lên vẫn lọt ở lần thử thật đầu; sổ điểm danh không có dòng
  ⇒ dò ra, sửa bằng script viết tệp; phép thử nay soi byte 0x08.
- Suýt chạy bộ cài tên `fu454_phep10.py --cai` — tên không khớp mẫu lệnh cài ⇒ cổng giờ cấm sẽ bỏ qua; đổi tên `cai_fu454_phep10.py` trước khi cài (§56 nay ghi luật đặt tên).

## 8. Gỡ về

FU-532b: `python docs/phien_20261206/fu532/b/cai_fu532b.py --go-ve` (chép lại bản cũ + khởi động lại + so PID, ~2 phút) · phép 10:
`python docs/phien_20261206/chi_thi_0712/cai_fu454_phep10.py --go-ve` (~10 giây) · hook / bản tin / thử chặn (máy dev): `git revert` · QD-099: xoá mục + `_v20261207_kiem_qd099.py`.

## 9. Theo dõi tiếp

- **FU-532 + FU-528** — kiểm sống sau lượt xổ 07/12 lúc 18:55 (hẹn giờ nền): dòng 07/12 chỉ có ✓/✗ khi cờ dò xong = 1, dấu khớp bộ dò độc lập; nhãn /choi
  = nhãn đã khoá ⇒ đóng nếu đạt.
- **Q3 · FU-530** — cài K1b tối nay sau 18:45 (sau lượt đánh giá model + kiểm sống), một lần khởi động lại, theo phiếu `q3/phieu_cai.md` (đối chiếu sha bản đang
  chạy `9dbf20941b62bb94` = gốc bản sửa — đã khớp 11:2x); báo riêng «đã cài» và «đã chạy tự nhiên» từng miền (lượt 05:00 08/12 MN·MT, `rerun_post_mt` MB).
- **FU-534** — lượt cron tự nhiên phép 10 thứ Hai 14/12 08:10.
- **Q7 · FU-524** — lượt tối 07/12 (MT · MB) + sáng 08–10/12.
- **Q10** (ảnh ví dụ A/B/C) · **Q11** (tách 15 mục theo tác động, làm mục vết/nhật ký/nhãn) · **Q12 · FU-531** (từng mục trước→sau + dump prompt thật kể cả câu
  nối theo hãng + phản biện độc lập) · **Q2** (kế hoạch bản sao cách ly + đăng ký thử nghiệm với QD-099) · **B/C · FU-533** (audit LSTM đang chạy) — các bản sau.
- FU-462 (dời ảnh chụp DB, 09/12) · FU-500 (owner) · FU-496 (phần cần nền).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chuyển chỉ thị TanPhatAI | `docs/SO_TUONG_TAC_OWNER.md` · `evidence/BAI_TANPHATAI_0712_NGUYEN_VAN.md` · QD-099 |
| `CODE_DID` | `_v10877_choi_history.py` sha 0c66d6a036c0876e đang phục vụ (PID 2915193) · `_v10800` sha d70bdcdda8bbe506 · hook chặn thật (sổ điểm danh 11:36–11:4x) | `evidence/*_out.txt` |
| `DOC_SAID` | phép 10 ghi «(tạo 15:43 thứ Hai)» (chữ cứng) ≠ dữ liệu (00:07:09) ⇒ **lệch DOC↔CODE, đã sửa**; báo cáo V11304 «101/101» đúng trong phạm vi ca đã thử, không phải mọi đường cài ⇒ nay ghi phạm vi | `evidence/do_trang_thai_ket_qua_out.txt` · `evidence/PHAM_VI_FU441.md` |

TanPhatAI cần làm: ghi QD-099 (chỉ thị 07/12 — phần được làm ngay / phần phải trình riêng); FU-532b ĐÃ CÀI 11:29 (chỉ chấm ✓/✗ khi hệ dò xong, chờ kiểm sống
18:55 cùng FU-528); FU-454 giữ ĐÓNG — «15:43» là chữ cứng phép 10, đã sửa in giờ thật, theo dõi lượt cron 14/12 ở FU-534; FU-441 ghi phạm vi = cổng máy dev
(không phải cổng máy chủ), đã vá Desktop Commander + tải lên + cổng commit PowerShell, khẩn hiện ở bản tin mục [8]; đề xuất «khẩn phải kèm mã FU/QD + lý do» chờ owner.
