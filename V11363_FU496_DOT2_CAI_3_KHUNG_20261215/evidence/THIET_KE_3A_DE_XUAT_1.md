# FU-539 — thiết kế đề xuất 3 (a) «thiếu đài phải cào cho đủ» + đề xuất 1 «cảnh báo cào hỏng» (15/12/2026, CHƯA CÀI)

> Owner 15/12/2026 10:53:58 (QD-103), nguyên văn: «3/a, thiếu phải cào cho đủ cái này đã nhắc nhiều lần rồi thiếu khả năng là đài sổ muộn vượt
> mốc nên mới thiếu anh nghĩ lý do là đây. Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu
> mới liên tục.» · «Phần 3 — 1/ làm».
>
> Tài liệu này chỉ đo + thiết kế. **Không cài, không ghi máy chủ, không đổi mã đang phục vụ.** Mọi số dưới đây tái lập bằng
> `do_thieu_dai_lich_su.py` (DB máy chủ, mở chỉ đọc; kết quả `do_thieu_dai_lich_su_out.txt`, chạy 15/12 11:03). Mã trích theo `web/backend/scheduler.py`
> trong kho (= bản máy chủ, đối chiếu sha ở V11362 `doi_chieu_may_chu_539_out.txt`).

## 1. Kết luận ngắn

1. **Cơ chế anh nêu là đúng:** đài về **không cùng lúc**. Lượt cào đầu (16:30 · 17:30 · 18:30) rất hay chỉ thấy **một phần** số đài:
   - Từ 14/04/2026 có **109 ngày-miền** lần cào đầu thiếu đài rồi phải vào vòng chờ (`_out` mục 2).
   - MN: **34 ngày, toàn thứ Bảy** (ngày 4 đài). Mọi lượt MN có chờ (gồm cả chờ «chưa có dữ liệu», 244 lượt): tới khi đủ p50 458 giây · p90 585 · tối đa 1.125.
   - MT: **75 ngày**. Theo thứ: T3 10 · T4 15 · T5 2 · T6 18 · T7 30. Mọi lượt MT có chờ (102 lượt): tới khi đủ p50 62 giây · p90 275 · tối đa 336.
   - MB: không có ngày thiếu đài (MB chỉ có 1 đài). Vẫn có 243 lượt chờ «chưa có dữ liệu»: tới khi đủ p50 93 giây · tối đa 283.
   - Không lượt nào thiếu ô thẻ giải (D2): 0.
2. **Nhưng từ 14/04/2026 vòng chờ 30 phút của lượt cào chính đã đỡ được hết.**
   - 0/735 ngày-miền kết thúc thiếu đài: 0 dòng `STATION_INCOMPLETE`, `NO_RESULT_AFTER_RETRY`, `INCOMPLETE_NOT_WRITTEN`, `DOWNSTREAM_BLOCKED`, `VERIFY_DEFERRED`, `SCRAPE_TIME_BUDGET` trong nhật ký 27/03 → 15/12.
   - Cờ `[STATION_COVERAGE]` cuối lượt cào: COMPLETE 763 / DEGRADED 1 (ngày 11/04).
   - `lottery_results` từ 01/03: **0** ngày-miền thiếu đài so với lịch, **0** ngày-miền vắng hẳn.
   - Chờ lâu nhất 1.125 giây (MN 07/11, đủ lúc 16:48:44), còn dư 675 giây so với trần 1.800 giây.
3. **Các lần «thiếu» thật (8 ngày-miền) đều nằm trước 14/04/2026**, khi lượt cào **chỉ cào một lần** rồi đi tiếp — nhật ký 28/03 và 11/04 cho thấy «Đã cào MN: 1 đài» rồi chạy ngay dự đoán lại, không chờ:
   - MN thứ Bảy 14/03 · 21/03 · 28/03 · 11/04: chỉ có Hậu Giang; 3 đài kia ghi sau 37,3–62,8 phút tính từ 16:30.
   - MT 28/03: Quảng Ngãi ghi lúc 17:28; 2 đài kia ghi lúc 17:38.
   - MN 27/03: 3 đài cùng ghi ở +29,6 phút (16:59:36). Không có dòng nhật ký khớp quanh giờ ghi.
   - MN 12/04: cả miền ghi lúc 17:32:47 qua lượt bù khi khởi động. Phép thăm dò thấy nguyên nhân là lỗi mã («validate_prize_card is not defined») chứ không phải đài xổ muộn — **dòng lỗi này chưa in vào `_out`, chưa tái lập bằng script**.
   - MB 26/03: ghi ở +217,9 phút.

   Đường điền được (mục 3): **bấm tay** «Chạy ngay» (28/03 MN) · một lượt cào lại 8 giây sau khi dịch vụ khởi động lại, chưa rõ nguồn (28/03 MT) · lượt bù khi khởi động sau khi sửa lỗi mã (12/04) · chưa rõ (5 ca). **Không ca nào do một lượt tự động định sẵn để bổ sung đài.**
4. **Chỗ hở còn lại không phải «xổ muộn trong 30 phút» mà là ba ca vòng chờ không cứu được:**
   - nguồn hỏng quá 30 phút;
   - một đài thiếu ở **mọi** nguồn (V11362 ca A2 / D1);
   - dịch vụ khởi động lại giữa vòng chờ — lượt bù khi khởi động bỏ qua nếu miền **đã có một phần** dữ liệu (`scheduler.py:8247–8258` `continue  # Already have data`).

   Khi đó **không có gì tự điền lại**: H2 (lượt cào lại sau 20 phút) đã nghỉ từ V17.11 (`:1724–1733`), và nhật ký cảnh báo không ai đọc. Đây đúng là chỗ đề xuất 3 (a) và đề xuất 1 phải vá.

## 2. Mã đang chạy — vòng chờ và chỗ dừng

| việc | mã | ghi chú |
|---|---|---|
| giờ cào | `scheduler.py:8365–8367` (+ `:9641–9643`) | MN 16:30 · MT 17:30 · MB 18:30 (khoá owner V17.11) |
| vòng chờ lần cào đầu | `:1500–1548` | tối đa 30 lượt, nghỉ 30 giây ở 5 lượt đầu rồi 60 giây; **trần theo giờ 1.800 giây** gồm cả thời gian cào (`:1503`, 539c v3 (e)) ⇒ hết chờ muộn nhất MN 17:00 · MT 18:00 · MB 19:00 |
| điều kiện «đủ» | `:1513–1525` | D1 số đài ≥ `EXPECTED_STATION_COUNT` (`:116–126`) **và** D2 mọi đài đủ thẻ giải (`validate_prize_card`) |
| không có dòng nào sau 30 phút | `:1550–1563` | `NO_RESULT_AFTER_RETRY`, ghi `draw_availability_daily` rồi **return** |
| đài thiếu ô | `:1565–1580` | không ghi đài thiếu ô (`INCOMPLETE_NOT_WRITTEN`), ghi các đài đủ |
| thiếu đài (D1) sau 30 phút | `:1583–1593` · `:1686–1733` | **vẫn ghi các đài đủ** ⇒ `STATION_INCOMPLETE` + `H2_RETIRED` (chỉ nhật ký) |
| cổng dò + chuỗi sau | MN `:1754` · MT `:1822` · MB `:1893` | chỉ khi COMPLETE; nếu không ⇒ `VERIFY_DEFERRED` + `DOWNSTREAM_BLOCKED` (MN `:1801/1806` · MT `:1866/1871` · MB `:1920`) |
| lượt bổ sung khi chạy lại cùng ngày | `:1451–1498` (V5.3) | chỉ chạy khi **job cào được gọi lại** trong ngày mà miền đã có một phần dữ liệu — tức bấm «Chạy ngay» hoặc gọi API (lượt bù khi khởi động không vào nhánh này, vì nó chỉ chạy khi miền chưa có dòng nào). Bị cấm nếu miền đã dò (`:1456–1466`). Thêm đài CHƯA có và đủ thẻ giải; không ghi đè. **Dò lại ngay khi có đài mới, kể cả khi vẫn chưa đủ** (`:1485–1491`; chưa rõ `verify_prediction` có tự chặn theo `current_station_count` không). **Không có lịch nào gọi lại job này trong ngày** |
| lượt bù khi khởi động | `:8169` · `:8243–8258` | chỉ chạy khi miền **chưa có dòng nào**; có một phần ⇒ bỏ qua |
| H2 cào lại sau 20 phút | `_delayed_rescrape_job` `:1211` | còn hàm, **không còn lịch** (`:1724–1733`). Hàm chèn đài mới **không** lọc thẻ giải đủ (khác luật 539c v3 (e)), không gọi `classify_day_status` / `_v11210_bao_thieu_model` ⇒ **không bật lại nguyên trạng** |
| hằng `VERIFY_DEADLINE_MINUTES = 15` | `:128–132` | chú thích cũ («10 lượt × 90 s», «H2 sau 20 phút») — không còn đúng với vòng 30 phút; chỉ là chữ |

## 3. Đường đi của đài thiếu (các ca có thật, từ 01/03/2026)

| ngày-miền | lần cào đầu | điền đủ lúc | đường điền (nhật ký) |
|---|---|---|---|
| 14/03 MN T7 | Hậu Giang 16:36 | 17:32:48 (+62,8 phút) | chưa rõ — trước khi có nhật ký (27/03) |
| 21/03 MN T7 | Hậu Giang 16:36 | 17:22:12 (+52,2) | chưa rõ — trước nhật ký |
| 26/03 MB | — | 22:07:54 (+217,9) | chưa rõ — trước nhật ký |
| 27/03 MN | phép thăm dò thấy 16:37 «cả 3 nguồn đều thất bại» (chưa in vào `_out`) | 16:59:36 (+29,6) | chưa rõ — không có dòng nhật ký khớp quanh giờ ghi |
| 28/03 MN T7 | 1 đài 16:38:01 | 17:07:16 (+37,3) | **bấm tay** «▶️ Chạy ngay: MN» 17:07:15 ⇒ lượt bổ sung V5.3 «Bổ sung 3 đài mới» |
| 28/03 MT T7 | 1 đài 17:28:25 | 17:38:00 (+8,0) | một lượt auto-update MT lúc 17:38:00, **8 giây** sau khi dịch vụ khởi động lại (17:37:52). Không phải lượt bù khi khởi động (lượt bù chờ 30 giây); nguồn gọi chưa rõ. Lượt này vào nhánh V5.3 ⇒ «Bổ sung 2 đài mới» |
| 11/04 MN T7 | 1/4 DEGRADED 16:35:01 | 17:31:48 (+61,8) | chưa rõ — không có dòng nhật ký scheduler. Có thể gọi tay qua API `/api/update/{region}` (`main.py:6940`); chưa kiểm |
| 12/04 MN | phép thăm dò thấy lỗi mã từ 16:30 («validate_prize_card is not defined», chưa in vào `_out`) | 17:32:47 (+62,8) | lượt bù khi khởi động «CATCH-UP: Chưa có data» 17:32:47 (có trong `_out`) |

Từ 14/04 không còn ca nào: đài về muộn đều được vòng chờ bắt trong cùng lượt.

**Hệ quả:** khi có ca thiếu thật, **không có lượt tự động nào định sẵn để điền**. Các ca có nguồn rõ là người bấm tay hoặc một lần chạy lại tình cờ — đúng câu anh nói «đã nhắc nhiều lần».

## 4. Hệ quả dây chuyền khi một miền còn thiếu sau vòng chờ (mã + bộ thử V11362)

- **MN thiếu:**
  - Không dò MN. Không chạy lại ML cho MB (`rerun_post_mn`). Không chuỗi AI MT (`:1801–1812`).
  - Dự phòng MT 16:42 bị cổng miền trước chặn (`:5506–5528`, `_upstream_results_complete` `:1114`) ⇒ **MT không có AI**.
  - D7 16:53 báo `AI_RUN_NOT_STARTED` CRITICAL cho MT (V11362 ca A2). Đây là cảnh báo duy nhất, và gián tiếp.
- **MT thiếu:**
  - Không dò MT. Không chạy lại ML MB. Không chuỗi AI MB (`:1866–1877`).
  - Dự phòng MB 17:42 bị chặn ⇒ MB không có AI. D7 17:53 báo cho MB (V11362 ca B2 / C2).
- **MB không có dòng nào:** `NO_RESULT_AFTER_RETRY` rồi return (`:1550–1563`) ⇒ không dò MB, không đánh giá ngày ngay sau cào (`:1925–1935`). Job đánh giá dự phòng 20:00 vẫn chạy (`:9188–9210`). **Không ai được báo** (V11362 ca E1).
- **Giới hạn giờ khoá — quan trọng cho thiết kế:**
  - Lượt AI của miền sau bị chặn sau mốc khoá FINAL: MT 16:58, MB 17:58 (`_v10782_freeze.FREEZE_MARKS`; kiểm ở `:5566–5581`, `FINAL_LOCK_PASSED`).
  - Vì vậy **một lượt bổ sung chạy sau 17:00 (MN) / 18:00 (MT) không cứu được lượt AI của miền sau nữa.** Nó chỉ cứu được dữ liệu kết quả, phép dò, đánh giá ngày, và dữ liệu cho lượt sáng hôm sau.
  - Muốn cứu lượt AI miền sau thì đài phải về **trong** vòng chờ hiện có — điều đó đã đúng 735/735 ngày-miền từ 14/04.

## 5. Phương án

### A. «Nới thời gian verify» — kéo dài vòng chờ 30 phút (ví dụ lên 60 phút)

- Ưu: đổi một hằng số (`:1502–1503`).
- Nhược:
  - 8 tháng chưa ngày nào cần quá 18,75 phút ⇒ phần nới thêm **không cứu ca nào đã thấy**.
  - Qua 16:58 / 17:58 thì chuỗi AI miền sau vẫn bị khoá.
  - Vòng MN 60 phút kéo tới 17:30 — **chồng giờ** với job cào MT (17:30). Hai job ghi cùng biến môi trường `CURRENT_RUN_ID` (`:1419–1431` đã cảnh báo `RUN_ID_OVERLAP_RISK`). MT kéo tới 18:30 thì chồng MB.
  - Không cứu: dịch vụ khởi động lại giữa chừng, một đài thiếu ở mọi nguồn lâu hơn trần, nguồn hỏng cả buổi.
- **Không khuyến nghị.**

### B. «Kiểm tra hằng ngày ở mốc sau giờ xổ» — lượt bổ sung đài thiếu theo lịch (khuyến nghị)

Một hàm mới trong `scheduler.py`, tạm gọi `_bo_sung_dai_thieu(region, ngay)`, dựng từ khung H2 + luật V5.3 / 539c v3, **không bật lại H2 nguyên trạng**:

1. **Rẻ khi đủ:**
   - Một `SELECT` số đài + thẻ giải. Nếu số đài đủ theo lịch, mọi đài đủ thẻ giải, và cờ `{miền}_verified` = 1 ⇒ ghi nhật ký `[BO_SUNG_DAI_SKIP]`, thoát, **không cào**.
   - Thực tế 735/735 ngày-miền từ 14/04 sẽ thoát ở bước này.
2. **Cào** bằng đúng `scraper.scrape_region(ngay, miền)`. Như vậy đi qua đủ bộ chọn nguồn, phép soát lịch và soát ngày hiện có — **không thêm đường tắt, không hạ phép kiểm nào** (QD-102).
3. **Chỉ thêm:**
   - Chỉ thêm đài **chưa có** trong DB **và** đủ thẻ giải (`validate_prize_card`) **và** có tên trong lịch của thứ đó (`_v11180_lich_dai.cho_ngay`).
   - Cấm ghi đè ô đã có. Cấm sửa đài đã ghi. Không đụng `final_bundles` số / FINAL.
4. **Dò khi đủ** (cùng cổng B-STRICT D1+D2 như lượt chính):
   - `verify_prediction(force_reverify=True, current_station_count=…)`, `verify_final_bundle` (ghi cột trúng/trượt **lần đầu** — lượt chính đã hoãn dò, nên không phải viết lại), `classify_day_status`, `_v11210_bao_thieu_model`, `_materialize_closeout_measurements`.
   - Đặt `{miền}_verified = 1`.
5. **Chuỗi sau chỉ khi còn trước mốc khoá của miền sau** (MT 16:58 · MB 17:58); qua mốc thì ghi `[BO_SUNG_DAI_QUA_MOC]`, không gọi dự đoán.
   - Chưa rõ, phải soát trước khi dựng: `_rerun_free_models_after_scrape` (`:6133`) có tự chặn / gắn `late` khi chạy sau mốc khoá không. Đọc 60 dòng đầu không thấy kiểm giờ.
   - Thiết kế an toàn: lượt bổ sung **không** gọi hàm này khi đã qua mốc.
6. **Giờ chạy** (job APScheduler trong dịch vụ, như job cào; ngoài giờ cấm cài không liên quan vì đây là giờ CHẠY):
   - **MN 17:05 · MT 18:05 · MB 19:05** — ngay sau trần vòng chờ (17:00 / 18:00 / 19:00). Bắt ca nguồn chậm / thiếu đài quá 30 phút và ca khởi động lại giữa vòng chờ.
   - **19:40 — quét cả ba miền hôm nay**, trước job đánh giá dự phòng 20:00. Ngày được điền muộn vẫn kịp vào đánh giá ngày.
   - **04:40 sáng hôm sau — quét cả ba miền ngày D-1**, trước lượt sáng (ML 05:00 · AI MN 05:15). Lượt sáng có «dữ liệu mới liên tục» như anh dặn.
   - Lượt bổ sung **không** gọi lại phép đánh giá model (`model_daily_eval` là bảng khoá; lượt tính bằng REPLACE đổi id mọi miền). Ngày-miền điền sau lượt đánh giá trong ngày có được tính lại không — chưa rõ (mục 8), để đề xuất riêng nếu cần.
7. Ghi nhật ký `[BO_SUNG_DAI_INSERTED] / _SKIP / _VAN_THIEU / _QUA_MOC` (job_name `bo_sung_dai`). Cảnh báo ở đề xuất 1 đọc các dòng này.

Đánh giá:

- **Ưu:** đúng ý «kiểm tra hằng ngày ở mốc sau giờ xổ».
  - Cứu được mọi ca hở của mục 1.4: nguồn hỏng lâu, khởi động lại giữa chừng, đài về sau 30 phút. Ca A2 (đài thiếu ở mọi nguồn suốt cả buổi) chỉ cứu được nếu nguồn có lại trước 19:40 / 04:40.
  - Không chồng giờ job cào; không đổi vòng chờ đang chạy tốt.
- **Nhược:**
  - Thêm mã vào `scheduler.py` ⇒ phải khởi động lại dịch vụ khi cài.
  - Không cứu lượt AI miền sau (giới hạn giờ khoá, mục 4).
  - Ghi thêm dòng `lottery_results` + cột dò ⇒ băm 4 bảng khoá đổi ở ngày có điền (đúng nghĩa, phải ghi rõ trong phiếu cài).

### B′. Biến thể rẻ hơn — gọi lại nguyên job cào `_run_auto_update(miền)` theo lịch

- Ưu: không viết logic mới. Nhánh V5.3 (`:1451–1498`) đã điền thật ca 28/03 MN và MT.
- Nhược — vì vậy **không khuyến nghị**:
  - Nhánh V5.3 **dò lại ngay khi có đài mới, kể cả khi vẫn chưa đủ** (`:1485–1491`) — ngược luật chỉ dò khi đủ D1+D2.
  - Miền chưa có dòng nào thì job vào lại vòng chờ 30 phút (giữ luồng tới 19:35 nếu gọi 19:05).
  - Chạy lại cả đuôi job: ghi Excel, chạy lại ML miền sau, MB còn chạy lại đánh giá ngày ngay trong job — sau mốc khoá thì phần ML chưa rõ có bị chặn.
  - Không ghi nhật ký riêng để cảnh báo đọc.

### C. Cả A và B

Không cần. A không thêm gì mà B không làm được, và A có rủi ro chồng giờ.

**Khuyến nghị: B.** Kèm sửa hai câu chữ cũ:
- `VERIFY_DEADLINE_MINUTES` / chú thích «H2 sau 20 phút» (`:128–132`, `:1747–1753`);
- dòng nhật ký `FALLBACK_BLOCKED` «Will execute via H2 cascade» (`:5513–5516`, đã ghi ở V11362).

## 6. Đề xuất 1 — cảnh báo cào hỏng / thiếu đài

Script đứng riêng chạy bằng cron, giống D7 (`web/backend/_v20261215_canh_bao_luot_ai.py`): nằm ngoài tiến trình dịch vụ nên dịch vụ chết vẫn báo được. **Chỉ đọc + ghi `system_alerts`**, không cào, không dò.

- **Cron:**
  - 17:10 (MN) · 18:10 (MT) · 19:10 (MB) — 5 phút sau lượt bổ sung B;
  - 19:45 cả ba miền, lần cuối trong ngày;
  - 04:45 cả ba miền ngày D-1.
  - Các giờ không rơi phút :04–:06.
- **Đọc:**
  - `lottery_results` của ngày-miền: số đài so với `EXPECTED_STATION_COUNT`; đọc bằng AST như `_v11180_lich_dai`, không chép tay.
  - Tên đài so lịch thứ (`_v11180_lich_dai.cho_ngay`).
  - Thẻ giải đủ (gọi lại `scraper.validate_prize_card` — chỉ đọc).
  - `draw_availability_daily.notes` (`no_result_after_retry` / `incomplete_after_retry`).
  - Các dấu `scheduler_logs`: `NO_RESULT_AFTER_RETRY` · `INCOMPLETE_NOT_WRITTEN` · `STATION_INCOMPLETE` · `SCRAPE_TIME_BUDGET` · `BO_SUNG_DAI_*`. Giờ `log_time` là UTC, phải +7.
- **Phán và ghi** (INSERT OR IGNORE, UNIQUE(date, alert_type, message) như D7; tự đóng khi về đủ):

| trạng thái | loại | mức |
|---|---|---|
| 0 dòng sau trần | `SCRAPE_NO_RESULT` | CRITICAL — phủ ca MB hiện không ai báo |
| thiếu đài so lịch | `SCRAPE_INCOMPLETE` (ghi tên đài thiếu) | WARNING; còn thiếu ở lượt 19:45 / 04:45 ⇒ CRITICAL |
| tên đài lệch lịch (ca F2 dữ liệu ngày khác · C2 lịch đổi thật) | `SCRAPE_SCHEDULE_MISMATCH` | CRITICAL — cần người xem, **không** tự sửa |
| lượt bổ sung đã điền đủ | `SCRAPE_FILLED` | INFO; tự đóng `SCRAPE_INCOMPLETE` cùng ngày-miền |
| đủ | — | không ghi |

- **Thứ tự với D7:** D7 báo «miền sau không có AI»; cảnh báo này báo **nguyên nhân** «miền trước thiếu đài». Hai dòng cùng ngày đọc được với nhau.
- Hiện trên /monitoring qua bảng `system_alerts` sẵn có. Ghi chú trang hay bản tin đầu phiên đọc `system_alerts` là việc riêng, cần ảnh duyệt nếu đổi giao diện (QD-086 C4).

## 7. Thử trước khi cài (RM-15) — trên bản chép như V11362

1. **Bộ thử đầu–cuối V11362** (`thu_dau_cuoi_539.py`), thêm các ca:
   - A2-muộn: một đài về sau 35 phút ⇒ lượt 17:05 điền, dò, `SCRAPE_FILLED`;
   - A2-mãi: không bao giờ về ⇒ `SCRAPE_INCOMPLETE` lên CRITICAL ở 19:45;
   - khởi động lại giữa vòng chờ;
   - F2 ngày khác ⇒ không thêm, `SCRAPE_SCHEDULE_MISMATCH`;
   - đài thiếu ô ⇒ không thêm;
   - đủ sẵn ⇒ `SKIP` không cào;
   - MB 0 dòng ⇒ `SCRAPE_NO_RESULT`;
   - qua mốc khoá ⇒ không gọi dự đoán.
2. **Thử chặn:** mã cũ trượt các ca «điền» (không lượt nào điền); mã mới đạt; một đài có sẵn bị đổi ô ⇒ phép «không ghi đè» trượt.
3. **Phát lại** trên bản chép DB máy chủ các ngày thật 11/04 · 28/03 (bỏ các đài điền muộn, cắt dữ liệu sau ngày D). Cào giả: lần đầu trả đúng tập đài của lần cào đầu hôm đó (1 đài), lượt 17:05 trả đủ — vì nguồn công khai hôm nay đã có đủ đài, cào thật không dựng lại được ca thiếu. Lượt bổ sung phải điền đúng đài như bản điền tay.
4. **Phiếu cài 6 mục** (PRJ-INSTALL-CHECKLIST-001). Cài ngoài giờ cấm. Một lần khởi động lại `lottery`, so PID. Kiểm sau cài: job có trong danh sách APScheduler + cron cảnh báo, lượt tự nhiên đầu đọc lại.

## 8. Chưa rõ

- Đường điền các ca 14/03 · 21/03 · 26/03 (trước khi có nhật ký) · 27/03 · 11/04 (không có dòng nhật ký khớp).
- `_rerun_free_models_after_scrape` sau mốc khoá có bị chặn / gắn `late` không (mục 5 B.5).
- MT Chủ Nhật trong DB chỉ có 2 đài tới 19/10/2025 (298 ngày), sau đó 3 đài. Có thể lịch đổi, chưa kiểm nguồn lịch.
  - Các năm 2020–2025 vì thế «thiếu» so với bảng số đài hôm nay ở MT Chủ Nhật.
  - MN 2021 thiếu 83 ngày, có thể là đợt dừng xổ 2021 — chưa kiểm.
  - Những con số này **không** phải lỗi cào đã chứng minh.
- `VERIFY_DEADLINE_MINUTES = 15`: có nơi nào đọc hằng này không — chưa quét.
- `verify_prediction(force_reverify=True, current_station_count=…)` có tự chặn khi số đài chưa đủ không (liên quan nhánh V5.3 `:1485–1491`) — chưa đọc.
- Lượt đánh giá model trong ngày (ghi `model_daily_eval`) có tính lại ngày-miền được điền muộn không — chưa đọc.
- Hai dòng nhật ký 27/03 («cả 3 nguồn đều thất bại») và 12/04 (lỗi `validate_prize_card is not defined`) mới thấy ở phép thăm dò, **chưa in vào `_out`**.

## 9. Các lần anh đã nhắc (tra `SO_TUONG_TAC_OWNER.md` · `OWNER_DECISION_LEDGER.json` · `FOLLOW_UP_TRACKER.md`)

Chưa tìm thấy câu nào **của anh trước 15/12** nói đúng «thiếu đài phải cào cho đủ» trong ba sổ trên. Có thể anh đã nói với TanPhatAI / Notion — chưa tra, vì Notion chỉ đọc và ngoài phạm vi phép này.

Dấu vết gần nhất trong sổ:

- **15/12 02:10:51** (sổ tương tác dòng 907): anh gửi kèm bài TanPhatAI «Cần thử rõ các nhánh lỗi, nguồn thiếu đài, nguồn bất đồng, sai ngày và nguồn chậm; báo hệ ghi gì, không ghi gì, cảnh báo ai và ảnh hưởng tới lượt sau ra sao» ⇒ V11362.
- **08/12 (V11324)**, FU-539 trong `FOLLOW_UP_TRACKER.md`: agent đã đề xuất «(3) cào lại lần hai (tuỳ chọn)». Đề xuất nằm treo, chưa làm.

Các câu gần nhất về «đủ dữ liệu sau giờ xổ rồi mới dò / dự đoán»:

- **QD-020 (04/08/2026):** «… anh đã nói sau khi vào đủ dữ liệu và verify tiến hành dự đoán cho đơn model , lần lượt cuốn chiếu với 5 model AI 1 lượt mà em. mốc MB chốt 17h58 , mốc miền T 16h58 …»
- **QD-038 (06/08/2026):** «… nạp dữ liệu samday sau mỗi chu kỳ xổ verify chỗ nào phải làm rõ chỗ này đã …»
- **Sổ tương tác 14/12 ~16:40:** «… riêng model ML ở MT thì không dự đoán lại sau khi verify nạp dữ liệu MN D thì combo super tính như thế nào em?»
- **QD-103 (15/12 10:53:58):** câu đầu tài liệu này.
