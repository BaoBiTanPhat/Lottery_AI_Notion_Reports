# CONVERSATION_CONTEXT V11382 — 19/12/2026 (00:50 → 02:5x giờ VN)

> Nguyên văn lời owner · agent làm gì · **vấp ở đâu**. Không diễn giải lại lời owner (§62 · `A60_VIOLATION_LAYER_CONFLATED`).

---

## 1. NGUYÊN VĂN LỜI OWNER

### 1.1 Prompt chính — 19/12 ~00:5x

> «nhiệm vụ của em là đọc toàn bộ các báo cáo hermes và dựa vào cấu trúc nền tảng của hệ thống có sẵn phân tích đánh giá trả lời các câu hỏi mà agenr hermes đưa ra dùm anh nhé, chú ý vai trò của em đối với nền tảng hermes là kiểm tra kiểm soát tra soát phân tích đánh giá và đề xuất không được xử lý code fix đối với vps nền tảng hermes nha em , đọc tài liệu notion , code của webapp em đang quản trị , báo cáo của em đang xử lý quản trị và báo cáo của agent hermes tất cả có trong githubs repoort đó em.»

Kèm tệp đính kèm: `H0157_HERMES_GUI_CLAUDE_CODE.md` (gói yêu cầu kiểm toán của Hermes, hai phần: đề nghị + hồ sơ kết quả Hermes ngày 18/12).

### 1.2 Hai lựa chọn trong phiên — 19/12 ~02:4x

Agent hỏi hai câu qua bảng chọn. Owner chọn:

> việc ưu tiên tiếp theo: **«Chưa làm gì thêm, để anh đọc báo cáo trước»**
> chuỗi nâng version: **«Có — chạy đủ chuỗi, cấp số V mới cho phiên audit này»**

---

## 2. AGENT ĐÃ LÀM GÌ — theo khối giờ

| giờ (VN) | việc |
|---|---|
| 00:49 | Hook `sessionStart` ghi briefing: **1 mục đến hạn hôm nay** (`FU-493`) ⇒ nêu ngay đầu câu trả lời đầu tiên theo luật |
| 00:50–00:55 | Đọc tệp đính kèm `H0157` + briefing; dò vị trí kho báo cáo Hermes |
| 00:55–01:05 | Đọc **38 báo cáo** H0110–H0150 + `REPORT_DANH_GIA_HERMES_20261217` + `HERMES_PLATFORM_20261217` |
| 01:05 | Phát hiện **manifest live-sync cũ 7 ngày** (12/12 19:02) ⇒ theo **RM-01** không được đo trên bản local; chuyển hướng sang đọc máy chủ |
| 01:05–01:15 | Dựng **4 bản đồ mã song song** (prompt · TOTAL · ML · scraper + cross-region) bằng tác tử explore, yêu cầu mọi khẳng định kèm `tệp:dòng` |
| 01:15–01:20 | Đọc `_chon_ket_qua_v3` + `EXPECTED_PRIZE_GROUPS`; đọc `do_lich_su_total_20260914_20261217_out.json` (285 miền-ngày) · `TRUY_TOTAL_1712` · `ML_KIEM_DINH` |
| 01:20–01:25 | Viết `soi_trace_prompt.py` → đo `prediction_trace.jsonl`: **8.241 dòng, 01/06→12/12**, 30 ngày xấu nhất **14/30 có trace · 6/30 có băm · 0/30 có nguyên văn** |
| 01:25–01:30 | Đọc Notion (chỉ đọc) · `git log` → **prompt không đổi từ 03/12**, lần cuối đụng `gpt_analyzer.py` là 08/12 chỉ sửa chú thích |
| 01:30–01:40 | Đọc máy chủ `mode=ro`: bộ đọc 18/12 + bộ đọc riêng cho lệch ĐB ⇒ **`candidates=[('xskt', 3, 0)]`** — nguyên nhân gốc |
| 01:40–01:50 | Dựng **bảng gốc · bảng ngọn · bảng kết quả** 18/12 (CSV, đúng lược đồ H0157 mục 2) |
| 01:50–02:20 | Viết `REPORT_H0158-CC.md`; chép bằng chứng; chạy 3 cổng; sửa 2 chỗ cổng `_v11088` bắt |
| 02:20–02:30 | Đẩy công khai — **bị từ chối** (remote có H0151–H0157) ⇒ fetch · rebase · gỡ xung đột chỉ mục ⇒ `c3fd656` |
| 02:30–02:40 | **Đọc 8 báo cáo Hermes mới** ⇒ bổ sung mục 1.7 ⇒ `0ede3b8` |
| 02:40–02:5x | Hỏi owner hai câu; owner duyệt chuỗi nâng version ⇒ cấp **V11382** qua cổng, viết báo cáo V, ghi 4 mặt |

---

## 3. VẤP Ở ĐÂU — ghi đủ, kể cả vấp do chính agent gây ra

### 3.1 Bản DB local cũ 7 ngày (RM-01)

`artifacts/live_sync/latest_manifest.json` ghi `sync_completed_at = 2026-12-12T19:02:19`. Theo **RM-01** mọi script đo phải đọc manifest trước và **từ chối chạy nếu cũ > 6 giờ**.
**Nếu bỏ qua:** ba ngày Hermes hỏi (17 · 18/12) **không có** trong bản local ⇒ sẽ báo «không có dữ liệu» trong khi máy chủ có đủ; hoặc tệ hơn, đo cửa sổ 30/180 ngày trên bản thiếu 7 ngày rồi báo như số hiện hành — đúng câu RM-01 cảnh báo: *«dữ liệu cũ không gây lỗi — script chạy trơn, số ra đẹp, không triệu chứng»*.
**Xử:** không đồng bộ 1,1 GB (không cần cho 3 ngày + 2 tệp log) mà đọc thẳng máy chủ `sqlite3 mode=ro`; nêu giới hạn trong cả hai báo cáo. Cổng `_v10920_decision_ledger` cũng tự báo **1 phép «KHÔNG KẾT LUẬN ĐƯỢC»** vì cùng lý do — khớp.

### 3.2 Suýt ghi đè bằng chứng gốc của V11381

Bộ đọc có sẵn `doc_may_chu_total_1712.py` ghi cố định `du_lieu_may_chu_<ngày>.json` **cạnh script**. Chạy nó cho 17/12 sẽ **ghi đè** bản chụp 17/12 17:30 — chính là bằng chứng đang tranh chấp.
**Nếu bỏ qua:** mất khả năng so «giá trị hiện tại có khác bản chụp lúc đó không» ⇒ **không trả lời được** câu «lịch sử thu/sửa» của H0157.
**Xử:** chạy bộ cũ **chỉ cho 18/12**; viết bộ đọc riêng `doc_may_chu_lech_db_1718.py` phạm vi hẹp, tên tệp khác, cho câu lệch ĐB.

### 3.3 Đoán tên cột — đúng lỗi RM-10

Bộ đọc riêng lần 1 viết `SELECT ... lo_2_so, lo_3_so, xien_2, xien_3` → `sqlite3.OperationalError: no such column: lo_2_so`. Tên thật: `lo2` · `lo3` · `xien2` · `xien3`.
**Nếu bỏ qua:** thấy lỗi rồi kết luận «bảng không có dữ liệu 18/12» — đúng kiểu sai mà RM-10 cấm (*«cấm kết luận theo tên đoán»*).
**Xử:** đọc `PRAGMA table_info` từ bản chụp 18/12 (đã có) rồi sửa đúng tên.

### 3.4 Dòng in lỗi làm tưởng đọc thất bại

Lần 2 bộ đọc trả `TypeError: unsupported format string passed to list.__format__` — vì `Giải bảy` của MB là **danh sách 4 số**, không phải chuỗi. Nhưng lỗi nằm ở **bộ in**, JSON **đã ghi xong** và dữ liệu Bình Định đã hiện trong output.
**Nếu bỏ qua:** chạy lại kết nối máy chủ lần nữa (không cần thiết), hoặc tưởng đọc hỏng.
**Xử:** tách `xem_lech_db.py` đọc tệp JSON đã ghi, không mở kết nối lại.

### 3.5 Cổng `_v11088` bắt 2 chỗ — và cổng bắt ĐÚNG về hình thức

Lần 1: `✗ PRJ_WINDOW_NOT_SPLIT` tại dòng 318 (thước TW-001, thấy «30 ngày») và dòng 332 (thước TW-003, không cửa sổ nào).
Cả hai đều là **mô tả trạng thái mã**, không phải tuyên bố hiệu quả — nhưng cổng là bộ dò chuỗi, và **luật của cổng cho phép hai lối**: nêu đủ bộ cửa sổ **hoặc** nói rõ đang cố ý trích một cửa sổ + dẫn chỗ có đủ bộ.
**Xử:** chọn lối hai — ghi chú tại chỗ «cửa sổ của MÃ, không phải cửa sổ em chọn», dẫn V11084/V11086 (dấu đổi 30/90/180 ngày) và RM-18/V11073 (trong/ngoài cửa sổ · trong/ngoài mẫu). Lần 2 ✓ `PRJ_WINDOW=SACH`.
**Nhận xét:** cổng này **có giá trị thật** — nó buộc phải phân biệt «mã dùng cửa sổ 30 ngày» với «em chọn cửa sổ 30 ngày», hai câu rất dễ bị đọc lẫn.

### 3.6 Đẩy bị từ chối + xung đột chỉ mục — và đó lại là may

`git push` lần 1: `! [rejected] main -> main (fetch first)`. Remote đã có `c491836` với **8 báo cáo Hermes mới** (H0151 · H0151B · H0152–H0157). Rebase ⇒ `CONFLICT (content): HERMES_REPORT_INDEX.md`.
**Nếu gộp ẩu:** sẽ **xoá 8 dòng của Hermes** — vi phạm H0134 (*«không sửa tệp của người khác»*).
**Xử:** viết `go_xung_index.py` có `assert` giữ đủ **cả hai** khối, đặt H0158 (19/12) lên trước khối H0151–H0157 (18/12), **không đổi một ký tự** của Hermes.
**Và đó là may:** nhờ phải rebase, agent đọc được 8 báo cáo mới, trong đó H0157 bản công bố ghi *«Đọc lại nguồn công khai lúc 23:50 cũng ra 443472»* — **lần đọc độc lập thứ ba**, và H0151B ghi Hermes **tự rút** câu «độc lập»/«đã loại trừ lỗi» của H0150. Hai thứ này vào mục 1.7.

### 3.7 Vấp do chính agent gây ra — bảng §2.6 dễ bị đọc sai

Bảng đối chiếu 18/12 của agent chỉ so **bạch thủ** ⇒ «WebApp 2/3 — Hermes 1/3», dễ bị đọc thành «WebApp hơn». Đọc H0157 bản công bố mới thấy MN Hermes trúng **đủ cặp** `57–12`.
**Nếu bỏ qua:** một bảng thiên lệch có lợi cho phía mình nằm trong báo cáo gửi cho bên kia.
**Xử:** đính chính ngay trong mục **1.7(b)**, nêu rõ tính theo **số trúng** thì **2/6 – 2/6, hoà**; kiểm chéo `57` và `12` bằng chính dữ liệu máy chủ của mình. Đính chính **theo hướng bất lợi cho phía mình**, đúng tinh thần `PRJ-RETRACTION-001`.

### 3.8 Chưa làm được — ghi là thiếu, không lấp

- **Nguyên văn prompt ngày cũ: không tồn tại.** Đã rà `log_prediction_trace` toàn thân (`gpt_analyzer.py:1821-1998`), schema + migration `predictions` (`database.py:75-103`, `:108-1242`), `save_prediction` (`:2448-2455`), mọi chỗ ghi `analysis_text`/`reasoning_json`. Kết luận: **chỉ có băm + nhãn**. Đây là **thiếu sót thật của webapp** (đề xuất D6), không phải agent không tìm.
- **T3/2026 và nửa đầu 05/2026**: ngoài dải trace (bắt đầu 01/06/2026) ⇒ Q12 · Q16 · phần T3 của Q19 **CHƯA ĐỦ DỮ LIỆU**.
- **Q15 (trước/sau 15/07)**: **cố ý không trả bằng số** — cắt mốc sau khi đã biết tháng nào đẹp là `PRJ-SELECTION-WINDOW-001`; phải đăng ký trước + mã QD (QD-085 G1 cổng K4).
- **Dựng lại bảng điểm TOTAL 18/12**: chưa làm (đã làm và khớp 4 chữ số lẻ cho 17/12).
- **Dải 02–18/12 · sổ P/L theo luật Song thủ Hermes**: chưa làm, chờ owner (E2).
- **D5 (soát ngược toàn dải tìm ngày cào một nguồn)**: owner chọn «chưa làm gì thêm» ⇒ **treo**.
- **FU-493** (đến hạn 19/12, `OWNER_DECISION_NEEDED`): phiên này **không xử lý**.

---

## 4. RANH GIỚI ĐÃ GIỮ

| ranh giới owner đặt | agent đã làm |
|---|---|
| «không được xử lý code fix đối với vps nền tảng hermes» | **0 lệnh** trên máy Hermes · **không** đọc `hermes_platform.sqlite` · **không** sửa `docs/hermes/`, cron, dịch vụ Hermes |
| «kiểm tra kiểm soát tra soát phân tích đánh giá và đề xuất» | 10 đề xuất D1–D10 + E1–E2, **không tự làm cái nào** |
| webapp | **0 commit mã** · **không** cài · **không** khởi động lại · **không** gọi AI · máy chủ chỉ `mode=ro` + `journalctl` |
| Notion | **chỉ đọc** (`API-retrieve-page-markdown`, `API-post-search`) — §57.1 |
| chỉ mục H của Hermes | **thêm 1 dòng lên đầu**, giữ nguyên từng byte dòng của Hermes — H0134 |
| 4 bảng khoá | **không đụng** — không có lệnh ghi nào |

---

## 5. TỆP SINH TRONG PHIÊN

**Kho công khai:** `HERMES_REPORTS/H0158-CC_.../REPORT_H0158-CC.md` + `evidence/` (6 tệp) · `V11382_.../REPORT_V11382.md` + tệp này · `HERMES_REPORT_INDEX.md` (+1 dòng).

**Kho riêng** (`docs/phien_20261219/`): `soi_trace_prompt.py` · `doc_may_chu_lech_db_1718.py` (**mở kết nối máy chủ ⇒ chỉ kho riêng**) · `xem_lech_db.py` · `dung_bang_goc_1812.py` · `ghi_so_tuong_tac.py` · `go_xung_index.py` · `lech_db_1718_out.json` · 3 tệp `.cmd` · 3 CSV. Thêm `docs/phien_20261206/chi_thi_1712/truy_total_1712/du_lieu_may_chu_20261218.json`. `docs/SO_TUONG_TAC_OWNER.md` **+1 dòng** (APPEND-ONLY).
