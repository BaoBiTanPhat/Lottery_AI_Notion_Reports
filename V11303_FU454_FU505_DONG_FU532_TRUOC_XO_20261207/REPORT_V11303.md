# V11303 — FU-454 ĐÓNG: lượt tự kiểm `_v10800` thật thứ Hai 07/12 08:10 ALL PASS 11/11 (lượt đầu sau G4) · MB_WATCHDOG không báo giả · FU-532 kiểm sống trước xổ ĐẠT · FU-505 đóng muộn (07/12/2026)

> Phiên: 07/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): FU-454 **RUNTIME_PROVEN** — đọc thẳng sổ `v10800_selfcheck_log` trên DB máy chủ (chỉ
> đọc, mode=ro + query_only) + nhật ký tự kiểm + nhật ký dịch vụ · FU-532 trước xổ: tệp đang phục vụ + payload thật phát lại (REPORT_PROVEN cho phần hiển thị) —
> còn lượt sau xổ 18:55. Không đổi mã, không cài, không gọi API.

## 1. Tóm tắt

- **FU-454 · KS0712-1 đến hạn hôm nay.** Việc còn lại duy nhất (V11259, 02/12): đọc lượt tự kiểm `_v10800` **thật** thứ Hai 07/12 08:10 — lượt đầu tiên sau G4
  (02/12). Lượt này bốn phép 2 · 4 · 5 · 8 chạy nhánh «đã dừng» (2 · 5 theo QD-086 C6 · C1 — V11221; 4 theo QD-095 A ngày 04/12; 8 «lane đã dừng, 0 dòng sau
  mốc dừng 04/12 21:44»).
- **Kết quả:** sổ `v10800_selfcheck_log` có dòng **id 48 · 2026-12-07T08:10:01 · n_fail 0**; đủ **11/11 PASS**; khối nhật ký của lượt có «ALL PASS», không có Traceback; lịch
  cron `10 8 * * 1` (đọc 07/12/2026 08:13:08).
- **Vế thứ hai — MB_WATCHDOG 17:55:** mọi lượt đọc được trong nhật ký dịch vụ (6 lượt, 01–06/12) đều «prediction already complete (ai_chain=4 hoặc 5, bundle=1)» —
  không báo giả.
- Chuỗi đỏ 16 tuần (03/08 → 23/11) đã dứt từ 30/11 (id 47, n_fail 0) và **lượt đầu sau G4 vẫn sạch** ⇒ **FU-454 CLOSED_PASS**.
- Phép kiểm `docs/phien_20261206/fu454/kiem_fu454_0712.py` viết và chạy **trước** 08:10: báo **CAN_XEM** (chưa có dòng 07/12) ⇒ phép không xanh sẵn; thử chặn 10/10
  (RM-15). Tiêu chí ĐẠT ghi trong docstring trước lượt thật.
- Thấy thêm (ghi, không sửa mã): playbook §1 và docstring `_v10800` còn ghi «10 bất biến» — mã có **11 phép** (phép 11 `no_shortcode_station_14d`). Đã sửa dòng
  playbook; docstring trong mã giữ nguyên (sửa phải cài lên máy chủ — không đáng một lượt cài).
- **FU-532 (bảng lịch sử /choi) — kiểm sống TRƯỚC xổ ĐẠT** (chạy 08:01 trên ảnh chụp đồng bộ 07:35 — dòng 07/12 đã có, chưa xổ, nên không cần đợi 15:30):
  tệp đang phục vụ sha `1f5d8252a3187fe3` (= bản đã duyệt) · payload = hàm của 3 route gọi ở 07:35 trên bản chép, đối chiếu DB máy chủ ĐẠT · bảng 90 dòng (chưa xổ 3 ·
  đã xổ 87, dấu khớp API) · dòng 07/12: **MN «10 ⏳» · KQ «⏳ CHỜ KẾT QUẢ» · Nháy «—» · Đài «—»**; MT · MB chưa có số, KQ «⏳ CHỜ KẾT QUẢ». Thử chặn 6/6. Còn lượt
  SAU xổ 18:55 (✓/✗ đúng API và đúng bộ dò độc lập từ prizes_json máy chủ) rồi mới đóng.
- **FU-505 (DO1012, hạn 10/12) — ĐÓNG MUỘN (sót):** khối V11222 ghi điều kiện «Đóng cùng FU-506 sau kiểm sống 03/12»; FU-506 đã `CLOSED_PASS` ở V11262 (03/12)
  nhưng FU-505 không được cập nhật. Bằng chứng gốc (2) đã sửa: kiểm sống 03/12 (`docs/phien_20261203/kiem_sang_0312_out.txt`) — điểm thống kê đã lưu của
  meta-learning · xgboost · random-forest = tính lại as-of, lệch tối đa 0,0 (MN 6/6 phép · MT 3/3; MB 6/6 ở V11254). Gốc (1) là luật làm phép đo (as-of), gốc (3)
  là thay đổi có chủ đích ⇒ không còn việc mở ⇒ `CLOSED_PASS`.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* | XÁC_NHẬN · YÊU_CẦU — căn cứ «các mục còn lại em tự xử lý được cũng tiến hành luôn» (FU-454 là việc em tự làm, đến hạn 07/12) |

Không có lời owner mới sau ~23:55 06/12 (anh đi ngủ). FU-454 do agent mở (V11189, 24/11) khi soát cổng tự kiểm đỏ 16 tuần.

## 3. Đào bới / phát hiện

Sổ `v10800_selfcheck_log` (4 lượt gần nhất: id · run_at · n_fail):

```
48|2026-12-07T08:10:01|0
47|2026-11-30T08:10:01|0
46|2026-11-23T08:10:01|4
45|2026-11-16T08:10:01|4
```

Chi tiết lượt id 48 (detail_json):

```
PASS  1.ml_model_age<=8d           age=1.3d
PASS  2.optimizer_marker<=9d       ĐÃ DỪNG (QD-086 C6 · V11221) — system.weight_optimizer_enabled='0'; không chấm tuổi marker
PASS  3.retrain_OK_in_8d           OK rows 8d=27
PASS  4.rules_fresh                ĐÃ DỪNG (QD-095 A · 04/12) — 5 lịch job luật + crontab _v10648 dừng, bảng luật đóng băng; không chấm tuổi · mined_rules=2026-11-30 mb=2026-12-04
PASS  5.cau_pattern_fresh          ĐÃ DỪNG theo G4 (EXPERIMENT_JOBS_ENABLED=False · QD-086 C1 · V11221) — máy đo thử nghiệm trong service không chạy; không chấm tuổi cau_registry / v10763
PASS  6.MDE_yday_du_model          models=11 thiếu=không
PASS  7.tchot_yday_3regions        regions logged=3/3
PASS  8.lane_da_dung_khong_ghi     lane đã dừng (cờ service False · 0 dòng cron lane) — dòng tạo sau mốc dừng 2026-12-04 21:44: 0
PASS  9.bundles_yday_3regions      regions=3
PASS  10.weekly_lock_tuan_truoc    tuần 2026-11-30 regions=3 · tuần này 2026-12-07 regions=3 (tạo 15:43 thứ Hai)
PASS  11.no_shortcode_station_14d  rows=0 []
```

Khối nhật ký tự kiểm của lượt 07/12:

```
[2026-12-07T08:10:01] V10800 TIMETABLE SELF-CHECK — ALL PASS
PASS  1.ml_model_age<=8d           age=1.3d
PASS  2.optimizer_marker<=9d       ĐÃ DỪNG (QD-086 C6 · V11221) — system.weight_optimizer_enabled='0'; không chấm tuổi marker
PASS  3.retrain_OK_in_8d           OK rows 8d=27
PASS  4.rules_fresh                ĐÃ DỪNG (QD-095 A · 04/12) — 5 lịch job luật + crontab _v10648 dừng, bảng luật đóng băng; không chấm tuổi · mined_rules=2026-11-30 mb=2026-12-04
PASS  5.cau_pattern_fresh          ĐÃ DỪNG theo G4 (EXPERIMENT_JOBS_ENABLED=False · QD-086 C1 · V11221) — máy đo thử nghiệm trong service không chạy; không chấm tuổi cau_registry / v10763
PASS  6.MDE_yday_du_model          models=11 thiếu=không
PASS  7.tchot_yday_3regions        regions logged=3/3
PASS  8.lane_da_dung_khong_ghi     lane đã dừng (cờ service False · 0 dòng cron lane) — dòng tạo sau mốc dừng 2026-12-04 21:44: 0
PASS  9.bundles_yday_3regions      regions=3
PASS  10.weekly_lock_tuan_truoc    tuần 2026-11-30 regions=3 · tuần này 2026-12-07 regions=3 (tạo 15:43 thứ Hai)
PASS  11.no_shortcode_station_14d  rows=0 []
```

MB_WATCHDOG 17:55 (nhật ký dịch vụ — chỉ giờ + thông điệp):

```
2026-12-01T17:55:00+0700  2026-12-01: prediction already complete (ai_chain=5, bundle=1)
2026-12-02T17:55:00+0700  2026-12-02: prediction already complete (ai_chain=4, bundle=1)
2026-12-03T17:55:00+0700  2026-12-03: prediction already complete (ai_chain=4, bundle=1)
2026-12-04T17:55:00+0700  2026-12-04: prediction already complete (ai_chain=4, bundle=1)
2026-12-05T17:55:00+0700  2026-12-05: prediction already complete (ai_chain=4, bundle=1)
2026-12-06T17:55:00+0700  2026-12-06: prediction already complete (ai_chain=4, bundle=1)
```

- So với lượt 30/11 (id 47, trước G4): phép 2 · 4 · 5 · 8 khi đó còn chấm tuổi marker / tuổi bảng luật / bảng cầu / số lane; lượt 07/12 là lượt thật đầu tiên chạy
  nhánh «đã dừng» (02/12 chỉ chạy thử `--khong-ghi`; phép 4 «đã dừng» theo QD-095 A từ 04/12). Phép 6 đếm 11 model (lượt 30/11: 13) với «thiếu=không» — ngưỡng
  của phép đi theo dữ liệu (mọi model có dự đoán hôm qua phải có dòng đánh giá, V11210), không phải hằng số.
- Đường nhật ký thật: dòng cron chạy trong thư mục web/backend và chuyển hướng vào `web/backend/logs/timetable_selfcheck.log`; playbook §1 ghi `logs/timetable_selfcheck.log`
  (tương đối thư mục web/backend) — lần chạy đầu của script đọc nhầm thư mục logs ở gốc ⇒ sửa theo đích chuyển hướng của dòng cron.

## 4. Hướng xử lý và vì sao chọn

- Chỉ ĐỌC thứ đang chạy trên máy chủ (RM-13: đúng nguồn production — sổ do chính cron ghi, nhật ký do chính dịch vụ ghi), không chạy lại `_v10800`.
- Viết tiêu chí ĐẠT trước lượt thật (docstring) và chạy phép trước 08:10 để thấy nó báo CAN_XEM khi chưa có dòng — tránh phép «luôn xanh» (RM-15).
- Gộp vế MB_WATCHDOG vào cùng phép (đọc nhật ký 01–06/12) để mục đóng có đủ cả hai vế của tiêu đề FU-454.

## 5. Đã làm gì

- `docs/phien_20261206/fu454/kiem_fu454_0712.py` — `--thu-chan` THU_CHAN_FU454=DAT 10/10 · chạy 07:55 ⇒ `fu454_kiem_0712_truoc_0810_out.txt` (CAN_XEM — chưa có dòng
  07/12) · chạy 07/12/2026 08:13:08 ⇒ `fu454_kiem_0712_out.txt` (KIEM_FU454=DAT).
- Khối FU-454 → `CLOSED_PASS`. Playbook §1 dòng «08:10 T2»: 11 phép + đường nhật ký.
- `docs/phien_20261206/fu532/kiem_song_fu532.py` (dùng lại T3 của `choi/kiem_trang_that_choi.py` + hàm dựng/đọc bảng của `fu532/de_xuat_fu532.py`) — `--thu-chan`
  6/6 · `--truoc-xo` ⇒ `kiem_song_fu532_truoc_xo_out.txt` · ảnh `anh_fu532_kiem_song_truoc_xo_0712.png` · payload lưu
  `choi/kiem_trang_that_choi_payload_20261207_0735.json`. Khối FU-532 (vẫn `DEPLOYED_PENDING_LIVE_VERIFY`). Bỏ hẹn giờ 15:30 (trùng lượt 08:01).
- Khối FU-505 → `CLOSED_PASS` (dẫn bằng chứng 03/12 đã commit — không chạy phép mới).

## 6. Cổng kiểm

`KIEM_FU454=DAT` · `THU_CHAN_FU454=DAT` (10/10) · trước 08:10 `KIEM_FU454=CAN_XEM` · `KIEM_SONG_FU532_TRUOC=DAT` · `THU_CHAN_KIEM_SONG_FU532=DAT` (6/6) ·
`_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Script đọc nhầm đường nhật ký (thư mục logs ở gốc) ⇒ sửa theo dòng cron trước 08:10; không ảnh hưởng kết quả.

## 8. Gỡ về

Chỉ tài liệu + phép đọc ⇒ `git revert` (kho riêng + công khai). Lượt sau (thứ Hai 14/12 08:10) đỏ lại ⇒ mở lại FU-454 bằng khối mới.

## 9. Theo dõi tiếp

- FU-454 — đóng. Lượt tự kiểm kế tiếp thứ Hai 14/12 08:10 tự ghi sổ `v10800_selfcheck_log`.
- FU-524 · QD1312-4 — Q7 đo tiếp sáng 08–10/12; MT · MB 07/12 sau lượt chiều (cùng lượt kiểm 18:55).
- FU-532 · UI1312-1 — trước xổ ĐẠT (08:01); còn lượt SAU xổ 18:55 (`kiem_song_fu532.py --sau-xo`). FU-528 · SC1312-6 — kiểm sống 18:55 (phát lại bằng mô-đun
  đang phục vụ, nhãn 3 miền = nhãn đã khoá 07/12).
- Chờ anh: Q2 · Q3 · Q10 · Q11 · Q12 (FU-531) · FU-533 lựa chọn B/C.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 06/12 ~23:55 *"…các mục còn lại em tự xử lý được cũng tiến hành luôn…"* | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | cron `10 8 * * 1` chạy `_v10800`; dòng id 48 2026-12-07T08:10:01 n_fail 0, 11/11 PASS; MB_WATCHDOG 6/6 «already complete» · /choi đang phục vụ (sha 1f5d8252a3187fe3) vẽ dòng 07/12 chưa xổ «⏳ CHỜ KẾT QUẢ», không ✓/✗ | `docs/phien_20261206/fu454/fu454_kiem_0712_out.txt` · `docs/phien_20261206/fu532/kiem_song_fu532_truoc_xo_out.txt` |
| `DOC_SAID` | FU-454 «chờ lượt 07/12» (V11259) · playbook §1 «10 bất biến, log `logs/timetable_selfcheck.log`» · docstring `_v10800` «Kiểm 10 bất biến» | `docs/FOLLOW_UP_TRACKER.md` · `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` §1 · `web/backend/_v10800_timetable_selfcheck.py:6` |

**Lệch:** `DOC_SAID` «10 bất biến» ≠ `CODE_DID` 11 phép — sửa dòng playbook trong phiên; docstring trong mã giữ nguyên (ghi tại đây, sửa khi có lượt cài tệp này).
`DOC_SAID` FU-505 «DEPLOYED_PENDING_LIVE_VERIFY — đóng cùng FU-506 sau kiểm sống 03/12» ≠ thực tế (kiểm sống 03/12 đã đạt, FU-506 đã đóng) — sửa bằng khối
`CLOSED_PASS` mới (sổ chỉ thêm khối, không sửa khối cũ).

TanPhatAI cần làm: ghi FU-454 ĐÓNG — lượt tự kiểm `_v10800` thật thứ Hai 07/12 08:10 (lượt đầu sau G4) n_fail 0, 11/11 PASS, MB_WATCHDOG 01–06/12 không báo giả; ghi playbook §1 nay đếm 11 phép (docstring mã còn chữ «10 bất biến»); ghi FU-532 kiểm sống trước xổ ĐẠT (dòng 07/12 «⏳ CHỜ KẾT QUẢ» trên tệp đang phục vụ), còn lượt sau xổ 18:55; ghi FU-505 ĐÓNG (muộn — điều kiện đã đạt cùng FU-506 ngày 03/12); không có mã đi trước tài liệu.
