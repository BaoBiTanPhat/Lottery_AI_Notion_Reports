# REPORT V11362 — FU-539: job cào kết quả ĐẦU–CUỐI trên bản chép — 14 nhánh lỗi: hệ ghi gì, không ghi gì, cảnh báo ai, lượt sau ra sao

**Ngày:** 15/12/2026 (04:37 → 05:50) · **Tầng:** `REPORT_PROVEN` trên **bản chép** mã đang phục vụ (sha đối chiếu máy chủ: khớp) — **không** cài gì, **không**
đổi mã / số / prompt / roster / lịch; lượt cào tự nhiên 15/12 (MN 16:30 · MT 17:30 · MB 18:30) **chưa chạy** — đọc 18:50, báo ở bản sau · **Căn cứ:**
QD-102 phạm vi «ĐƯỢC LÀM NGAY: … FU-539: đọc lượt tự nhiên + thử các nhánh lỗi trên bản chép».

## 1. Tóm tắt

- **Cách thử:** chép nguyên thư mục mã đang phục vụ ra thư mục tạm; dựng DB rỗng theo **lược đồ production** (không lấy dòng nào); chạy THẬT job cào
  `scheduler._sync_auto_update` + bộ chọn nguồn v3 `scraper.scrape_region`; nguồn giả là kết quả bộ đọc thật trên **trang thật 12/12/2026** (thứ Bảy:
  MN 4 đài · MT 3 · MB 1), sửa có chủ ý theo từng ca; đồng hồ giả (30 phút chờ chạy trong vài giây); khoá mạng. Lượt sau chạy THẬT: cổng thượng nguồn,
  cron dự phòng (chỉ khi cổng đóng — lúc đó hàm dừng trước mọi lượt gọi AI), bộ báo động D7. Verify / chuỗi AI / Excel được thay bằng **sổ gọi** — biết
  chúng **có được gọi không**, không chạy chúng. Kết quả `THU_DAU_CUOI_539=DAT` · 14/14 ca.
- **Đối chiếu máy chủ (chỉ đọc):** 10 tệp bộ thử dùng — 8 trùng sha, 2 chỉ khác ký tự CR xuống dòng; lược đồ 7 bảng khớp ⇒ `DOI_CHIEU_539=KHOP`.
- **Ba điều quan trọng nhất đọc ra:**
  1. **Cào hỏng hẳn thì không có cảnh báo nào trực tiếp.** Dòng nhật ký `NO_RESULT_AFTER_RETRY` / `STATION_INCOMPLETE` / `DOWNSTREAM_BLOCKED` và bảng
     `draw_availability_daily` **không có chỗ đọc** (main.py · trang web · D7 · hook đầu phiên: 0). Với MN / MT, D7 (cài 04:27 hôm nay) báo **gián tiếp**:
     miền sau không có lượt AI ⇒ `AI_RUN_NOT_STARTED` CRITICAL trên /monitoring. Với **MB thì không ai được báo** (không có miền sau). Chỉ nhánh **sập job**
     (lỗi ném ra) ghi `SCHEDULER_CRASH` vào `system_alerts`.
  2. **MN thiếu đài mà MT cào đủ ⇒ chuỗi AI MB VẪN chạy.** Cổng thượng nguồn (MB cần MN + MT đủ) chỉ áp cho cron dự phòng (`run_source='fallback'`,
     `scheduler.py:5506`); chuỗi chính sau khi MT cào xong (`:1857`, `ai_chain`) không soát MN. Ca A2: cổng MB **ĐÓNG** (MN 3/4) lúc chuỗi MB được gọi.
  3. **Đài thiếu không tự bổ sung.** Mỗi miền một lượt cào mỗi ngày (`:8380–8402`); H2 đã nghỉ (V17.11); lượt bù khi khởi động lại chỉ chạy cho miền
     **chưa có dòng nào** (`:8258`) ⇒ miền đã có vài đài nằm thiếu tới khi chạy tay.
- **Hai lỗi nhỏ có sẵn (không do 539c):** sổ cào hỏng dạng JSON `scrape_failures.log` **chưa bao giờ được ghi** (hàm gọi `database.get_db_path` — không
  tồn tại; dòng `SCRAPE_FAIL` vẫn vào `scraper.log`: 6.411 dòng trên máy chủ); nhãn `draw_availability_daily.result_status` của ngày cào hỏng là
  `AWAITING_SCRAPE` thay vì `NO_RESULT_SUSPECTED` (bộ đếm lượt cào lọc theo miền + ngày, còn dòng nhật ký nó đếm ghi không kèm miền + ngày). Cả hai
  không có chỗ đọc ⇒ chưa gây hại; ghi để sửa cùng lần cài sau.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Phần bài liên quan bản này (chữ TanPhatAI, dòng 44 và chỉ thị FU-539):

> Cần thử rõ các nhánh lỗi, nguồn thiếu đài, nguồn bất đồng, sai ngày và nguồn chậm; báo **hệ ghi gì, không ghi gì, cảnh báo ai và ảnh hưởng tới lượt
> sau ra sao**.
>
> báo riêng kết quả cào tự nhiên từng miền; thử các nhánh lỗi bộ chọn, thiếu lịch, nguồn bất đồng/chậm/sai ngày và báo hành vi ghi dữ liệu. Không vì
> muốn hệ chạy mà tự hạ kiểm tra chất lượng.

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này. Phần «kết quả cào tự nhiên từng miền» chờ lượt 15/12 (đọc 18:50).

## 3. Đào bới / phát hiện

### 3.1 Bảng nhánh lỗi — chạy thật trên bản chép (`fu539/thu_dau_cuoi_539_out.txt`)

Ngày thử 12/12/2026 (thứ Bảy). «Lượt sau» = hàm được gọi sau khi job cào kết thúc (sổ gọi) + cổng / cron dự phòng / D7 chạy thật.

| ca | nhánh | hệ GHI gì | KHÔNG ghi gì | cảnh báo ai | ảnh hưởng lượt sau |
|---|---|---|---|---|---|
| N0 · A1 · B1 · F1 · G1 | bình thường · nguồn về trước **thiếu đài** · **hai chọi một** (một nguồn sai một ô) · **bộ chọn ném lỗi** · nguồn **chậm 8 giây** | MN 4/4 đài (bộ thử này đếm đài, không so giá trị ô — B1 chọn đúng bên hai nguồn đã thử riêng ở 539c3, V11347) · `mn_updated` + `mn_verified` · `STATION_COVERAGE 4/4 COMPLETE` | — | không cần | verify + verify bundle + phân loại ngày + báo thiếu model + đo chốt ngày · chạy lại model miền D · **chuỗi AI MT** · cổng MT mở. G1 chờ nguồn chậm (9,4 giây thật) |
| A2 | **mọi nguồn thiếu một đài** suốt 30 phút | MN **3/4** · `mn_updated` (không `mn_verified`) · WARNING `STATION_INCOMPLETE` · `VERIFY_DEFERRED` · `DOWNSTREAM_BLOCKED` | không verify MN · không chuỗi · không `draw_availability_daily` | nhật ký (0 chỗ đọc) · **D7 16:53: `AI_RUN_NOT_STARTED` CRITICAL cho MT** (→ /monitoring) | cổng MT ĐÓNG ⇒ dự phòng 16:42 `FALLBACK_BLOCKED` ⇒ **MT không có AI cả ngày** · MT cào đủ 17:30 ⇒ verify MT + **chuỗi AI MB được gọi dù cổng MB ĐÓNG** (MN 3/4) · đài thứ 4 không tự bổ sung |
| D1 | **một đài thiếu ô** (G4 16/18) ở mọi nguồn | 3 đài đủ · WARNING `INCOMPLETE_NOT_WRITTEN` (+ ba dòng như A2) | **không ghi đài thiếu ô** · không verify · không chuỗi | như A2 (D7 MT) | như A2 |
| D2 | **cả bốn đài thiếu ô** | `draw_availability_daily` MN `incomplete_after_retry` · WARNING `INCOMPLETE_NOT_WRITTEN` | **không ghi đài nào** · không `mn_updated` | như A2 (D7 MT) | cổng MT đóng ⇒ MT không có AI |
| B2 | MT **một chọi một** (hai nguồn khác ĐB, nguồn thứ ba không có) | 30 lượt chờ (1.650 giây đồng hồ) ⇒ WARNING `NO_RESULT_AFTER_RETRY` · `draw_availability_daily` MT `no_result_after_retry` | **không ghi đài nào** · không verify MT · không chuỗi MB | nhật ký · **D7 17:53: `AI_RUN_NOT_STARTED` CRITICAL cho MB** | dự phòng MB 17:42 bị chặn ⇒ **MB không có AI cả ngày** |
| C1 | MT **sai ngày** (một nguồn trả bảng đài thứ Sáu cho thứ Bảy) | như B2 (bộ chọn loại nguồn «ngoài lịch») | như B2 | như B2 | như B2 |
| C2 | MT **lịch đổi thật** (hai nguồn khớp, cùng 2 đài khác lịch) | MT **2 đài** · `mt_updated` (không `mt_verified`) · `STATION_INCOMPLETE` · `VERIFY_DEFERRED` · `DOWNSTREAM_BLOCKED` | không verify MT · không chuỗi MB | nhật ký · D7 17:53 MB | bộ chọn nhận (đúng thiết kế) nhưng **bảng số đài trong mã vẫn 3** ⇒ ngày đổi lịch thật hệ chặn MT verify + MB AI tới khi sửa bảng |
| F2 | MT **không đọc được lịch** + một nguồn trả bảng đài thứ Sáu | **ghi 2 đài của ngày khác vào `lottery_results`** (Gia Lai · Ninh Thuận cho thứ Bảy) · dòng `[SCRAPE_V3_LICH]` chỉ vào `scraper.log` | không verify (2 ≠ 3) · không chuỗi MB | nhật ký `STATION_INCOMPLETE` (0 chỗ đọc) | chỉ dừng nhờ **số đài** lệch; xem 3.3 |
| E1 | MB **không nguồn nào** có dữ liệu | WARNING `NO_RESULT_AFTER_RETRY` · `draw_availability_daily` MB `no_result_after_retry` | không ghi · không verify MB · không chạy đánh giá ngày ngay sau cào (nhánh không kết quả trả về sớm, `scheduler.py:1552`; job đánh giá dự phòng 20:00 vẫn chạy theo lịch, `:9188–9208` — không thử ở đây) | **KHÔNG AI** — `system_alerts` 0 · D7 không đọc lượt cào | MB ngày đó trống trong dữ liệu tới khi chạy tay |
| H1 | **lỗi trong job** (ghi DB ném lỗi) | `SCHEDULER_CRASH` CRITICAL vào `system_alerts` · dòng ERROR `CYCLE_FAIL` | không ghi đài · không verify · không chuỗi | **/monitoring** (khối «Cảnh báo hệ thống») | cổng MT đóng ⇒ như D2 |

**Ai đọc các dấu này** (đếm chuỗi trong mã đang phục vụ, bỏ chính scheduler / database / scraper): `NO_RESULT_AFTER_RETRY` · `INCOMPLETE_NOT_WRITTEN` ·
`DOWNSTREAM_BLOCKED` · `VERIFY_DEFERRED` · `STATION_INCOMPLETE` · `FALLBACK_BLOCKED` · `draw_availability_daily` · `scrape_failures` — **0** ở main.py ·
web/frontend · D7 · `.claude/hooks/dau_phien.py` · `_v10920_session_start.py`. `system_alerts`: main.py 5 (API `/api/system-alerts`) · web/frontend 2
(+ 4 chỗ gọi API) · D7 9 ⇒ chỉ đường `system_alerts` tới được mắt người.

### 3.2 Chuỗi AI MB không soát MN (ca A2)

`_run_ai_predict_job` chỉ chặn theo thượng nguồn khi `run_source == 'fallback'` (`scheduler.py:5506`); với `ai_chain` (gọi từ job cào MT, `:1857`) chỉ
còn phép «quá mốc khoá FINAL» (`:5566`). Ca A2: lúc 17:30 chuỗi MB được gọi, cổng `_upstream_results_complete(…, 'MB')` trả **ĐÓNG** (`MN:3/4`). Trên
máy chủ, lượt đó chạy AI MB với kết quả MN thiếu một đài trong dữ liệu cùng ngày — trong khi chính dòng nhật ký của cổng dự phòng ghi «B-STRICT policy:
no predict on unverified upstream context» (`scheduler.py:5515`). Hai đường cùng gọi một hàm mà áp hai luật khác nhau. **Đổi** (thêm phép soát MN vào nhánh `ai_chain` MB, hay
bỏ phép đó ở nhánh dự phòng) là đổi hành vi dự đoán ⇒ QD-102 xếp «phải trình riêng» — **chưa đụng**.

### 3.3 Ca F2 — hai lỗi chồng nhau thì dữ liệu ngày khác lọt vào DB

Không đọc được lịch ⇒ bộ chọn bỏ soát tập đài (đúng mô tả của TanPhatAI: «hệ có thể bỏ qua phép kiểm lịch»). Trên trang thật, phép soát **ngày** của bộ
đọc (539c v2, 7 chỗ, ba nguồn) chặn trang sai ngày trước khi tới bộ chọn — bộ thử này thay bộ đọc bằng nguồn giả nên **đi vòng** phép đó. Vì vậy F2 là
ca **hai lỗi cùng lúc** (lịch không đọc được + trang sai ngày lọt phép soát ngày). Khi đó dữ liệu ngày khác được ghi; ở đây chỉ dừng nhờ 2 ≠ 3 đài. Nếu
ngày sai có **cùng số đài** với ngày đúng (ví dụ MT thứ Hai 2 đài — thứ Sáu 2 đài), job sẽ thấy đủ và verify — **chưa thử ca đó** (bộ thử cố định ngày
12/12), ghi là suy luận từ mã.

### 3.4 Đài thiếu không tự bổ sung — đọc mã

- Lịch job: `auto_mn` · `auto_mt` · `auto_mb` mỗi miền một lần mỗi ngày (`scheduler.py:8380–8402`). Vòng chờ 30 lượt / 1.800 giây nằm **trong** lượt đó.
- H2 (cào lại sau 20 phút) đã nghỉ từ V17.11 (`:1729` ghi `[H2_RETIRED]`).
- Lượt bù khi dịch vụ khởi động lại: miền đã có dòng ⇒ `continue  # Already have data` (`:8258`) ⇒ **A2 · D1 · C2 · F2 không tự hồi phục**; B2 · C1 · D2 ·
  E1 (0 dòng) chỉ được cào lại nếu dịch vụ khởi động lại trong ngày.
- Đường hồi phục hiện có: chạy tay `_delayed_rescrape_job` (đã ghi trong chính dòng `DOWNSTREAM_BLOCKED`: «chạy tay sau khi đủ đài (F05 · FU-527)»).

### 3.5 Hai lỗi nhỏ có sẵn (không do 539c, không có chỗ đọc)

| lỗi | bằng chứng | hại |
|---|---|---|
| `scraper._log_scrape_fail` ghi `scrape_failures.log` qua `database.get_db_path` — hàm **không tồn tại** ⇒ nhánh `except` nuốt lỗi (`scraper.py:58–73`) | máy chủ: không có tệp `data/scrape_failures.log`; `database.py` máy chủ 0 lần `def get_db_path`; `scraper.log` có 6.411 dòng `SCRAPE_FAIL` (dòng cuối 14/12 18:31) | không — 0 chỗ đọc; dòng `SCRAPE_FAIL` vẫn có trong `scraper.log` |
| `draw_availability_daily.scrape_attempted` đếm dòng «Bắt đầu auto-update / Đã cào / DATA_REFRESH_GATE / PRIZE_CARD» **theo miền + ngày** (`scheduler.py:995–1007`), nhưng ba loại đầu ghi **không kèm** miền + ngày (`:1414` …) ⇒ ngày cào hỏng có `scrape_attempted=0`, nhãn `AWAITING_SCRAPE` thay vì `NO_RESULT_SUSPECTED` | bộ thử B2 · C1 · E1 · D2: `scrape_attempted 0 · AWAITING_SCRAPE` sau 30 lượt cào | không — 0 chỗ đọc `result_status`; cột `notes` mỗi miền-ngày còn bị lượt ghi sau đè (ON CONFLICT … `notes=excluded.notes`) |

Vì `notes` bị đè, máy chủ hiện **không còn** dòng nào mang `no_result_after_retry` / `incomplete_after_retry` — **không** dùng được làm bằng chứng
«chưa từng cào hỏng».

### 3.6 Đối chiếu máy chủ (`fu539/doi_chieu_may_chu_539.py`, kho riêng)

sha máy chủ = kho: `scraper.py a054707384a43678` · `scheduler.py 6f7097a987b891c8` · `database.py 2279b9a538d4c51f` · `_v11180_lich_dai.py` ·
`station_identity.py` · `_v20261215_canh_bao_luot_ai.py 52011859471f9696` · `_v10782_freeze.py` · `model_registry.py`; `vn_timezone.py` ·
`excel_updater.py` khớp nội dung, chỉ khác ký tự CR. Lược đồ `daily_stats` · `lottery_results` · `draw_availability_daily` · `scheduler_logs` ·
`system_alerts` · `predictions` · `final_bundles`: máy chủ = bản chụp máy dev mà bộ thử dựng DB.

## 4. Hướng xử lý và vì sao chọn

- **Chạy cả lượt thay vì thử từng mảnh.** 539c3 (V11347) đã thử riêng bộ chọn (T1–T12) và riêng vòng chờ (E1–E9). Câu hỏi của TanPhatAI là **hệ** làm
  gì — chỉ trả lời được khi job thật, cổng thật, cron dự phòng thật, D7 thật chạy nối nhau. Phần gọi ra ngoài (AI, verify) thay bằng sổ gọi để không đổi
  dữ liệu thật và không tốn lượt gọi.
- **DB dựng theo lược đồ production**, không theo `init_db()`: lần chạy đầu dùng `init_db()` ⇒ thiếu cột `daily_stats.mn_verified` (cột có trên máy chủ
  nhưng `init_db()` không tạo) ⇒ kết quả sai (chuỗi không được gọi). Đã đổi và đối chiếu lược đồ với máy chủ.
- **Không sửa gì trong bản này.** Ba chỗ hổng (cảnh báo cào hỏng · chuỗi MB không soát MN · đài thiếu không tự bổ sung) đều đổi hành vi hoặc thêm cảnh
  báo mới ⇒ trình anh (mục 9). Hai lỗi nhỏ 3.5 sửa cùng lần cài sau (không đáng một lần khởi động lại riêng).

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `docs/phien_20261206/chi_thi_1512/fu539/thu_dau_cuoi_539.py` (+ `_out.txt` · `_out.json`) | bộ thử đầu–cuối 14 ca trên bản chép (máy dev, khoá mạng, không đụng `web/backend`) — **script ở kho riêng** (danh sách thư mục bỏ qua khi chép có một chữ mà bộ lọc công khai cắt cả dòng ⇒ bản công khai sẽ hỏng); kho công khai có `_out.txt` |
| `chi_thi_1512/BANG_VIEC_MO_20261215.md` | dòng FU-539: thêm «đã thử nhánh lỗi đầu–cuối 14/14 (V11362)» |
| sổ theo dõi FU-539 | khối cập nhật (giữ `DEPLOYED_PENDING_LIVE_VERIFY` hạn 16/12 — còn lượt tự nhiên 15/12) |

Không cài gì; không đổi mã đang phục vụ.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `fu539/thu_dau_cuoi_539.py` | `THU_DAU_CUOI_539=DAT` · 14/14 ca chạy xong |
| `fu539/doi_chieu_may_chu_539.py` (kho riêng) | `DOI_CHIEU_539=KHOP` |

Bộ thử này là **phép đo hành vi**, không phải cổng chặn ⇒ không có ca «trạng thái cũ phải trượt»; độ phân biệt nằm ở chỗ các ca cho kết quả **khác nhau
đúng theo nhánh** (N0 gọi chuỗi MT · A2/D1/D2 không · B2/C1 dự phòng MB bị chặn · H1 ghi `system_alerts` …).

Cổng tài liệu (ghi tài liệu · `_v11062` · `_v11027` · QD-101 · sổ quyết định · bộ lọc công khai · cổng báo cáo) ghi ở `CONVERSATION_CONTEXT_V11362`.

## 7. Vướng vấp

- Lần chạy đầu khoá mạng cả cổng nội bộ ⇒ vòng lặp asyncio trên Windows (tự nối cặp socket <máy chủ>) không khởi được ⇒ 14/14 ca lỗi. Sửa: chỉ cho kết
  nối nội bộ.
- Lần chạy thứ hai dựng DB bằng `init_db()` ⇒ thiếu cột `mn_verified` ⇒ ca bình thường không gọi chuỗi, ca A2 khoá DB. Sửa: dựng lược đồ từ bản chụp
  production (chỉ cấu trúc) + đối chiếu máy chủ. **Bài học:** DB thử phải mang lược đồ production, không phải lược đồ `init_db()` — hai thứ đã trôi nhau.
- Bộ thử gọi `D7.ghi()` rồi đóng kết nối mà không commit (`ghi()` không tự commit — `D7.main` commit) ⇒ lần chạy đầu bước D7 báo đã ghi mà bảng
  `system_alerts` trống. Phát hiện khi soát chéo bảng 3.1; sửa bộ thử + chạy lại: 6 ca A2 · B2 · C1 · C2 · D1 · D2 có dòng `AI_RUN_NOT_STARTED`
  CRITICAL, mọi dòng khác không đổi. D7 trên máy chủ không liên quan.
- `scheduler_logs.log_time` do SQLite tự đóng dấu **giờ thật** ⇒ D7 trên bản chép được gọi với giờ thật + 1 phút (đủ mọi dòng của lượt); giờ phán ghi ở
  bảng là giờ cron tương ứng.

## 8. Gỡ về

Không áp dụng — bản này không cài, không đổi mã đang phục vụ. Kho: `git revert` commit V11362 (chỉ thêm tệp thử + tài liệu).

## 9. Theo dõi tiếp

| việc | ai | chặn ở đâu |
|---|---|---|
| FU-539 lượt cào tự nhiên 15/12 (MN 16:30 · MT 17:30 · MB 18:30) — `kiem_tu_nhien_539c3.py --ngay 2026-12-15` | agent, 18:50 | chờ giờ |
| (đề xuất 1) **Cảnh báo cào hỏng**: một phép đứng riêng (như D7) sau 19:05 đọc `lottery_results` từng miền so số đài theo lịch ⇒ `system_alerts` `SCRAPE_INCOMPLETE` — phủ MB (hiện không ai báo) | cần anh quyết | thêm cảnh báo mới — QD-102 chỉ duyệt D7 |
| (đề xuất 2) **Chuỗi AI MB khi MN thiếu đài**: (a) giữ như nay (MB chạy với MN thiếu) · (b) soát MN ở cả nhánh `ai_chain` (MB không chạy ⇒ D7 báo) | cần anh quyết | đổi hành vi dự đoán — «phải trình riêng» |
| (đề xuất 3) **Đài thiếu tự bổ sung** (F05 · FU-527): bật lại một lượt cào lại có điều kiện, hay giữ chạy tay | cần anh quyết | đổi lịch job |
| ngày **đổi lịch thật** (C2): bảng số đài `EXPECTED_STATION_COUNT` + tên đài trong `scheduler.py` phải sửa cùng ngày Bộ áp lịch mới — nay chỉ có nhật ký báo | ghi nhận | không chặn gì hôm nay |
| hai lỗi nhỏ 3.5 (`get_db_path` · bộ đếm `scrape_attempted`) | agent | sửa cùng lần cài sau, kèm phiếu |
| ca F2 cùng số đài (MT thứ Hai ↔ thứ Sáu) — thử trên bản chép | agent | lượt thử sau |
| 539a (5 ô lịch sử có công bố gốc) | theo QD-101 | đúng phạm vi đã duyệt, giữ giá trị cũ + nguồn + giờ đính chính |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «báo hệ ghi gì, không ghi gì, cảnh báo ai và ảnh hưởng tới lượt sau ra sao» · «Nếu không đọc được lịch đài, hệ có thể bỏ qua phép kiểm lịch» | cùng tệp, dòng 41 · 44 |
| `CODE_DID` | bảng 3.1 — job thật + bộ chọn thật trên bản chép; cổng dự phòng chỉ áp `run_source='fallback'`; đài thiếu không tự bổ sung | `fu539/thu_dau_cuoi_539_out.txt` · `scheduler.py:5506` · `:1857` · `:8258` |
| `DOC_SAID` (chữ trong mã — dòng nhật ký `FALLBACK_BLOCKED`) | «B-STRICT policy: no predict on unverified upstream context. Will execute via H2 cascade or next main-flow completion.» | `scheduler.py:5513–5516` |

**Lệch đã thấy:** `DOC_SAID` («no predict on unverified upstream context») ≠ `CODE_DID` (nhánh `ai_chain` MB chạy khi MN chưa đủ — ca A2). `DOC_SAID`
(«Will execute via H2 cascade») ≠ `CODE_DID` (H2 đã nghỉ từ V17.11 — không có lượt nào chạy lại). TanPhatAI viết «hệ có thể bỏ qua phép kiểm lịch» —
`CODE_DID` khớp (F2), và bổ sung: khi đó dữ liệu ngày khác **được ghi** vào DB nếu phép soát ngày của bộ đọc cũng lọt.

TanPhatAI cần làm: ghi vào «00 · Current Control» bảng 3.1 (14 nhánh: ghi gì / không ghi gì / cảnh báo ai / lượt sau) là **REPORT_PROVEN trên bản chép**,
chưa phải lượt thật; ghi ba chỗ hổng chờ anh quyết (cảnh báo cào hỏng — MB hiện không ai báo · chuỗi AI MB không soát MN · đài thiếu không tự bổ sung);
lượt cào tự nhiên 15/12 báo ở bản sau.
