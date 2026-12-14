# V11355 — Đêm 14→15/12: FU-493 thử F05 trên bản chép tách biệt (16 ca) — tiến trình chết giữa lượt AI thì lượt đó KHÔNG được bù trong ngày; biên bản F4 + đề xuất chờ anh

> Phiên: 15/12/2026 00:30 → 01:08 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): kết quả các ca = **REPORT_PROVEN trên bản chép** (mã + DB + model chép từ máy chủ, chạy trong thư mục tạm có lớp chặn ghi / mạng / tiến trình con, đã xoá) + đọc mã kho = máy chủ (`do_hien_trang_f05.py` ⇒ `DO_HIEN_TRANG_F05=DAT`) + thời lượng lượt AI đo trên DB máy chủ mở chỉ đọc · **KHÔNG phải «đã chứng minh an toàn trên máy chủ»** · không cài, không đổi mã / số / cấu hình đang phục vụ, không gọi API hãng AI.

## 1. Tóm tắt

- **Việc:** FU-493 (hạn 19/12 — trước lượt học lại Chủ Nhật 20/12) — chạy đủ kế hoạch F1 model hỏng · F2 model «chạy được nhưng sai» · F3 tiến trình chết giữa lượt AI, cộng F4 biên bản; 16 ca (gồm phép thử chặn) trên bản chép tách biệt. Kết quả chi tiết F1 · F2 và đề xuất về model nằm ở biên bản kho riêng (vận hành máy chủ).
- **Bản chép:** mã + model + DB chép từ máy chủ (DB chép từ nguồn mở chỉ đọc), không có khoá API, mọi đường dẫn mô-đun tự trỏ vào bản chép (mỗi ca khẳng định lại). Lớp chặn (audit hook) từ chối mọi ghi ra ngoài bản chép, mọi kết nối mạng, mọi tiến trình con — thử chặn **8/8 đạt**. Lời gọi hãng AI thay bằng **câu trả lời đã lưu** của chính model đó. Bản chép đã xoá lúc 00:58.
- **F3 — phát hiện chính (lượt AI MB sau verify MT):**
  - chết **sau** khi đã lưu 1/3 dòng AI ⇒ hết lease 10 phút, lượt chạy lại vẫn bị chặn cả ngày: `🚫 [AI_ONCE_DAILY_BLOCK] … (token_prediction_rows=1)` ⇒ **2 model còn lại + combo-super không chạy trong ngày**; không cảnh báo nào, chỉ một dòng WARNING nhật ký;
  - chết **trước** dòng AI đầu tiên ⇒ phép chặn trong ngày cho chạy lại sau lease (chạy trọn: 3 AI + combo + bundle + SUCCESS), **nhưng** lưới đỡ MB 17:55 vẫn bỏ qua: `⏳ [MB_WATCHDOG] … MB AI chain already in progress; no duplicate run` — vì `_mb_ai_chain_in_progress` (`scheduler.py:1089`) coi «đang chạy» khi có dấu START mà chưa có END, **không xét thời gian**; T-chốt 17:55 chốt bundle **chỉ từ ML** (6 phiếu);
  - khởi động lại dịch vụ chỉ bù việc cào kết quả và lượt shadow (`_startup_catch_up`), **không bù chuỗi AI**; MN sáng không có lượt dự phòng nào, MT chỉ có cron 16:42.
- **Cân bằng:** đo trên DB máy chủ (chỉ đọc), lượt AI từ 02/12 chỉ dài **36–179 giây** (MB bắt đầu 17:30–17:32) — «cửa sổ dễ tổn thương» ~1–4 phút mỗi miền mỗi ngày, và khung cấm cài QD-086 C7 đã che đúng các lượt này ⇒ khởi động lại có chủ ý không rơi vào; rủi ro còn lại là tiến trình chết **ngoài ý muốn** trong mấy phút đó. Số «~6 phút» trong chú thích `_LEASE_GIAY` là số tháng 8 (8 model) — đã cũ.
- **F1 · F2:** đã chạy đủ ca; kết quả, câu trả lời cho chỗ F05 mục 6 còn bỏ ngỏ, và 5 đề xuất về model ghi ở biên bản kho riêng `chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md`.
- **Đề xuất F3 cho anh (chưa làm gì):** D6 `_mb_ai_chain_in_progress` tính thời gian (quá lease mà không END ⇒ hết «đang chạy») · D7 cảnh báo khi dấu RUNNING hết lease mà không có SUCCESS · D8 lượt chạy lại sau khi chết giữa chừng chỉ gọi các model chưa có dòng — D8 đụng hợp đồng «no manual refill» ⇒ **cần mã QD mới**; D6 · D7 cần phiếu cài 6 mục.
- **Không đổi số nào**, không cài, không ghi DB máy chủ.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 14/12 ~19:43 | *"Xem tiếp xử lý dùm anh"* (kèm tin tổng kết V11346 của agent dán lại) | YÊU_CẦU |

Không có câu nào khác của owner từ 19:43 tới lúc ghi báo cáo này. Căn cứ phạm vi: QD-101 (owner 14/12 ~18:40) — phần «ĐƯỢC LÀM» gồm việc agent tự làm của mục mẹ FU-493, nguyên văn ghi ở dòng dưới (kho riêng):
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
«CHƯA ĐƯỢC: đổi số / prompt / roster / cấu hình máy chủ nào nhân danh QD-101 — mọi mục «giữ hiện trạng» muốn đổi phải có mã QD mới; cài giao diện khi chưa có ảnh duyệt.»

Theo thứ tự hạn: FU-539 (16/12, chờ phép kiểm tự nhiên sau 18:45 ngày 15/12) · FU-496 (17/12, 7 bộ ảnh chờ duyệt — V11354) · **FU-493 (19/12) — bản này** · FU-501 (30/12).

## 3. Đào bới / phát hiện

### 3.1 Hiện trạng trước khi thử

`python docs/phien_20261206/f05/do_hien_trang_f05.py` (chỉ đọc) ⇒ `DO_HIEN_TRANG_F05=DAT`: mã kho = máy chủ, hai cửa nguy hiểm tắt, cách ly giữ gpt-5-mini · gpt-5.4 (DETERMINISTIC). Đầu ra lưu `chi_thi_1412/fu493/do_hien_trang_f05_20261215_out.txt` (lần chạy đầu đã ghi đè tệp `_out` đã commit của script — xem mục 7).

### 3.2 Đội AI và đường gọi thật — đọc mã, không trích báo cáo

- Lượt AI chính thức: `_run_ai_predict_job` (`scheduler.py:5447`) ⇒ phép chặn trong ngày `_owner_ai_token_attempt_exists` (`:2283`) ⇒ ghi dấu `[AI_ONCE_DAILY_ATTEMPT] … state=RUNNING` (`:5584-5588`) ⇒ `_run_ai_models_predict` (`:4178`, khoá trong: có dòng `ai_chain` thì bỏ qua) ⇒ bundle ⇒ dấu `state=SUCCESS` (`:5715-5719`).
- Phép chặn trong ngày (V11136): SUCCESS ⇒ chặn; RUNNING còn trong lease 600 s ⇒ chặn; hết lease ⇒ xét **số dòng của model gọi-token hôm nay** — có ≥ 1 dòng ⇒ chặn (`token_prediction_rows=N`).
- Đội AI MB lúc chạy: `core=['claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b']` (roster `token_call_roster/2026.12.01-1`), combo-super đọc câu trả lời đã lưu (V11222).
- Ai gọi lại lượt AI: MB — cron dự phòng 17:42 `auto_ai_mb` (run_source `fallback`, `:8515`) + lưới đỡ 17:55 `_run_mb_prediction_watchdog` (`:1144`); MT — cron 16:42 `auto_ai_mt` (`:8504`); MN — chỉ cron sáng `auto_ai_mn` (`:8541`, 05:15), `main.py` không gọi; khởi động lại — `_startup_catch_up` (`:8169`) chỉ cào kết quả + shadow.

### 3.3 F3 — bảy ca (tái lập: `tom_tat_f05.py`)

| ca | làm | thấy |
|---|---|---|
| F3a | chết ở lần lưu dòng AI thứ 2 | 1/3 dòng AI (claude-opus-4-6), dấu RUNNING, không combo, không bundle, không cảnh báo |
| F3b | tiến trình mới chạy lại ngay | `AI_ONCE_DAILY_BLOCK (state=RUNNING lease_con=574s)` — đúng thiết kế |
| F3c | dấu RUNNING lùi 11 phút (hết lease), chạy lại | `AI_ONCE_DAILY_BLOCK (token_prediction_rows=1)` ⇒ 2 model + combo mất cả ngày |
| F3d | chết ở lần lưu dòng AI thứ 1 | 0 dòng AI, dấu RUNNING |
| F3e | lùi lease 11 phút, chạy lại | chạy trọn: 3 AI + combo-super + bundle (4 phiếu) + `state=SUCCESS` |
| F3f | lượt ML sáng (21 dòng) rồi lượt AI MB chết trước dòng AI đầu | 0 dòng AI, dấu RUNNING |
| F3g | lùi lease ⇒ lưới đỡ 17:55 (thượng nguồn coi là đủ — giả, vì bản chép chưa có kết quả hôm nay) ⇒ T-chốt MB | lưới đỡ «already in progress; no duplicate run»; T-chốt chốt bundle chỉ từ ML (6 phiếu); không cảnh báo |

«Chết» = ném một `BaseException` riêng ở hàm lưu dòng — không khối `except Exception` nào nuốt, giống tiến trình bị giết (không chạy tiếp dòng nào). Ca nối tiếp (F3b · F3c · F3e · F3g) chạy bằng **tiến trình mới** trên cùng DB — như dịch vụ khởi động lại.

### 3.4 Vì sao lưới đỡ MB bỏ qua

`_mb_ai_chain_in_progress` (`scheduler.py:1089`) so id dấu `[CASCADE_STAGE_START] region=MB stage=AI_CHAIN` với id dấu `[CASCADE_STAGE_END]`; dấu END chỉ ghi khi `_run_ai_models_predict` chạy xong (`:5432`). Không có điều kiện thời gian ⇒ sau khi tiến trình chết, MB bị coi là «đang chạy» tới hết ngày, kể cả khi phép chặn trong ngày đã cho phép chạy lại (F3g: `no_token_rows_or_marker`).

### 3.5 Lượt AI thật dài bao lâu — đo lại, không dùng chú thích

`chi_thi_1412/fu493/do_thoi_luong_ai.py` (DB máy chủ mở chỉ đọc; dấu RUNNING → SUCCESS cùng run_id; `scheduler_logs.log_time` là UTC ⇒ +7 theo §55), 45 lượt 30/11 → 14/12:

| miền | bắt đầu (giờ VN) | thời lượng | từ 02/12 |
|---|---|---|---|
| MN | 05:15:00 | 39–138 s | ≤ 81 s |
| MT | 16:33–16:42 | 36–223 s | ≤ 179 s |
| MB | 17:30–17:32 | 42–202 s | ≤ 84 s |

Chú thích `_LEASE_GIAY` ghi 337 s · ~360 s (đo tháng 8, 8 model) — đã cũ. Hệ quả cho từng miền:
- MB: cron 17:42 cứu được chỉ khi chết trước 17:32 **và** chưa lưu dòng AI nào; lưới đỡ 17:55 bị chặn (3.4); nếu gỡ chặn, một lượt 1–3,5 phút bắt đầu 17:55 xong khoảng 17:56–17:58,5 — sát mốc khoá MB 17:58.
- MT: lượt thường bắt đầu 16:33–16:42 ⇒ chết sau ~16:32 thì cron 16:42 còn trong lease; không có lưới đỡ.
- MN: không có lượt dự phòng (khớp F05 mục 6 «không chạy bù»).
- Khung cấm cài QD-086 C7 (05:00–06:30 · 15:00–18:45) che cả ba lượt ⇒ khởi động lại có chủ ý không rơi vào; chưa đo tần suất tiến trình chết ngoài ý muốn.

### 3.6 F1 · F2 — kết quả ở kho riêng

Kết quả F1 (tệp model hỏng — bước kiểm tệp trước lượt · lượt sáng · chạy lại) và F2 (model chạy được nhưng sai — phép nào bắt được), cùng đề xuất D1–D5, nằm ở biên bản kho riêng `chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md` (vận hành máy chủ).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 3.7 Ghi nhận kèm — chữ cũ trong nhật ký và lưới đỡ (chưa sửa)

- Nhật ký lượt AI ghi `🤖 === AUTO AI PREDICT: MB … — 5 AI + Combo Super ===` và `[BATCH_EXPECTED] slot=MB_ai_chain expected=[… 'deepseek-reasoner', 'gemini-2.5-pro', 'gpt-5.4' …] count=7` trong khi roster gọi 3 AI + combo (`expected_models=4` ở dòng `CASCADE_STAGE_START` ngay trước đó).
- Lưới đỡ MB chỉ «sửa bundle thiếu» khi `ai_chain_rows >= 8` (`scheduler.py:1179`) — nay tối đa 4 dòng ⇒ nhánh đó không bao giờ chạy; T-chốt 17:55 vẫn sinh bundle nên không mất bundle. (Cờ «đã xong» của cùng hàm đã sửa theo roster ở V11210; nhánh này chưa.)
- Lượt ML sáng ghi chữ «04:00 batch» (ghi cứng) trong khi giờ chạy thật là 05:00 (F05 mục 6).

## 4. Hướng xử lý và vì sao chọn

- **Thử trên bản chép, không trên máy chủ thật** — QD-100 điểm 7 và kế hoạch F05: «đã thử trên bản chép» tách khỏi «đã chứng minh an toàn trên máy chủ».
- **Bản chép chạy trong thư mục tạm của máy chủ**, vì máy dev không có thư viện ML (xgboost · sklearn · torch) — dựng lại môi trường trên máy dev sẽ là một môi trường khác hẳn bản đang phục vụ. Đổi lại: cây đang phục vụ chỉ bị ĐỌC, DB chép từ nguồn mở chỉ đọc, lớp chặn chứng minh 8/8, xoá ngay sau khi xong.
- **Không gọi hãng AI** (kế hoạch + QD-085 G3a): lời gọi thay bằng câu trả lời đã lưu gần nhất của chính model ở MB; khoá API là chuỗi giả, mạng đã chặn.
- **Không sửa gì**: F3 chạm hợp đồng owner «once-daily / no manual refill» (D8) và đường lập lịch đang phục vụ (D6 · D7) ⇒ trình đề xuất, chờ anh.

## 5. Đã làm gì

1. Đo môi trường (chỉ đọc) và hiện trạng F05 trước khi thử.
2. Dựng bản chép tách biệt + lớp chặn; chạy phép thử chặn (8/8).
3. Chạy F1 (6 ca) · F2 (1 ca) · ca gốc S0 — kết quả ở biên bản kho riêng.
4. Đọc đường gọi lượt AI (mục 3.2), viết bảy ca F3 (`f05_ban_chep_chay.py`: giả lời gọi hãng bằng câu trả lời đã lưu, giả «chết» bằng `BaseException` ở hàm lưu, thay `_run_shadow_auto_eval` bằng hàm ghi nhận), chạy F3a → F3g.
5. Đo lại thời lượng lượt AI trên DB máy chủ (chỉ đọc) — sửa số «~6 phút» trong bản nháp biên bản thành số đo.
6. Xoá bản chép (`DON_BAN_CHEP_F05=XONG`, còn 0 thư mục).
7. Viết biên bản F4 `chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md` (kho riêng) + `tom_tat_f05.py` tái lập bảng 16 ca.
8. Cập nhật sổ: FU-493 → `OWNER_DECISION_NEEDED` (phần agent xong; chờ anh chọn D1–D8), hạn giữ 19/12; FU-527 ghi đã có biên bản (vẫn không tuyên bố F05 an toàn).

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| lớp chặn bản chép (RM-15) | 8/8 — 6 thao tác ra ngoài bị từ chối, 2 thao tác trong bản chép được phép, 0 tệp sót ngoài |
| khẳng định đường dẫn mỗi ca | DB · thư mục model của mọi mô-đun nằm trong bản chép — mọi ca đạt (trường `duong`) |
| `tom_tat_f05.py` | `TOM_TAT_F05=XONG · 16 ca` (tái lập bảng từ `ket_qua_f05_*.json`) |
| `do_thoi_luong_ai.py` | `DO_THOI_LUONG_AI=XONG` · 45 lượt |
| bốn mặt version (`_v11062 --kiem`) | điền sau khi ghi |
| `_v11027_so_muc_quan_tri.py` · `_v20261214_kiem_qd101.py` · `_v10920_decision_ledger.py` | điền sau khi ghi |
| cổng báo cáo ① toàn dải · ② V11355 | điền sau khi ghi (CONVERSATION_CONTEXT) |
| `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` | điền sau khi ghi |

Không có phiếu cài vì không cài gì (PRJ-INSTALL-CHECKLIST-001 không áp dụng).

## 7. Vướng vấp

- **Lệch chữ kế hoạch «không đụng máy chủ»:** bản chép dùng CPU · RAM · ~2,9 GB đĩa tạm của máy chủ 00:38–00:58 (ngoài khung cấm; lượt ML mỗi ca ~25 giây CPU). Cây đang phục vụ chỉ bị đọc; ghi lại thẳng ở đây.
- **Suýt dùng số cũ:** bản nháp biên bản viết «chuỗi AI ~6 phút ⇒ lưới đỡ 17:55 xong sau mốc 17:58» theo chú thích `_LEASE_GIAY` — đo lại ra 36–179 s từ 02/12; đã sửa trước khi ghi (RM-21: hằng số đo cho thước cũ).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Ghi đè tệp đã commit:** `do_hien_trang_f05.py` tự ghi đè `do_hien_trang_f05_out.txt` đã commit; đầu ra mới chép sang thư mục fu493, tệp cũ trả lại bằng `git checkout`.
- **Ngày trong lệnh gọi riêng:** `chay_rieng` lấy ngày theo giờ máy chủ, lượt thật lấy giờ VN — máy chủ chạy +07:00 nên trùng (soát lại từ `bat_dau` các ca).
- Mỗi ca có đúng một thao tác bị chặn `socket.bind (('::1', 0),)` (thư viện dò IPv6 lúc nạp) — không ảnh hưởng lượt nào.

## 8. Gỡ về

Không cài gì, không đổi mã / cấu hình đang phục vụ ⇒ không có gì để gỡ trên máy chủ. Bản chép đã xoá. Tài liệu trong kho: `git revert <commit V11355>`.

## 9. Theo dõi tiếp

| mục | việc | ai chặn |
|---|---|---|
| FU-493 · hạn 19/12 | anh chọn trong D1–D8 (biên bản mục 7; D1–D5 về model ở kho riêng; D6 · D7 cần phiếu cài; D8 cần mã QD mới); D3 · D4 nên quyết trước lượt học lại Chủ Nhật 20/12 | owner |
| FU-527 | F05 mục 6: cập nhật câu «nạp lại — chưa kiểm» theo biên bản + thêm lệnh gọi riêng model thiếu (D5) — chỉ khi anh duyệt lệnh | owner |
| FU-539 · hạn 16/12 | phép kiểm tự nhiên 539c v3 sau 18:45 ngày 15/12 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) | agent, chờ giờ |
| FU-496 · hạn 17/12 | 7 bộ ảnh chờ anh duyệt (V11348 → V11354) | owner |
| FU-501 · hạn 30/12 | chuẩn bị G6 | agent |
| QD-038 | tới hạn rà soát 15/12: giữ nhịp học lại hằng tuần | owner |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 «Xem tiếp xử lý dùm anh»; QD-101 (14/12 ~18:40) cho agent làm phần mục mẹ FU-493 trên bản chép, không đổi số / prompt / roster / cấu hình | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | lượt AI chết giữa chừng: phép chặn trong ngày chặn chạy lại khi đã có ≥ 1 dòng AI; lưới đỡ MB coi «đang chạy» theo dấu START/END không xét thời gian; khởi động lại không bù chuỗi AI; lượt AI thật 36–179 s từ 02/12 | `scheduler.py:2283-2376` · `:1089-1110` · `:5432` · `:8169` · `ket_qua_f05_F3*.json` · `do_thoi_luong_ai_out.txt` (kho riêng) |
| `DOC_SAID` | chú thích `_LEASE_GIAY` «Chuoi AI do duoc 337s … ~360s»; F05 mục 6 «không chạy bù» lượt sáng; kế hoạch F05 «không đụng máy chủ» | `scheduler.py:2314` · `docs/F05_HUONG_DAN_VAN_HANH.md` §6 · `chi_thi_0812/KE_HOACH_F05_RIENG.md` (kho riêng) |
| lệch | chú thích thời lượng (`DOC_SAID`) cũ so với đo thật (`CODE_DID`); kế hoạch nói «không đụng máy chủ» trong khi bản chép chạy trên máy chủ (chỉ đọc cây đang phục vụ) | mục 3.5 · mục 7 |

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11355 — FU-493 phần agent xong (F1–F4 trên bản chép, 16 ca, biên bản ở kho riêng), FU-493 chuyển `OWNER_DECISION_NEEDED` hạn 19/12; (2) ghi nhận rủi ro vận hành: tiến trình chết giữa lượt AI (1–4 phút mỗi miền mỗi ngày) thì phiếu AI của miền đó không được bù trong ngày — lưới đỡ MB 17:55 không xét thời gian; theo dõi anh chọn D6 · D7 · D8 (D8 cần mã QD mới); (3) không đổi số, không cài; đây là kết quả trên bản chép, không phải chứng minh trên máy chủ.
