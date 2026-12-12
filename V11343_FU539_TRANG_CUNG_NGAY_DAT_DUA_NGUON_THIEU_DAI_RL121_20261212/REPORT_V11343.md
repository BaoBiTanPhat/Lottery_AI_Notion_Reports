# V11343 — Tối 12/12 (không có lời owner mới sau 02:35): phép trang cùng ngày FU-539 ĐẠT — xosodaiphat có tiêu đề ngày, 539c v2 cho kết quả y bản cũ ở 9/9 lượt chụp, DB 12/12 khớp trang 24/24 ô ĐB · phát hiện cuộc đua ba nguồn lấy kết quả THIẾU ĐÀI của xosodaiphat làm chậm ghi DB (MN 12/12: 6 lượt, ghi 16:41:49) ⇒ phần sửa «chọn kết quả nhiều đài nhất» thử 8/8, chưa cài · RL-121 rút «xosodaiphat ghi DB 5/21» (đúng 3/21)

> Phiên: 12/12/2026 18:40 → 18:56 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (chụp trang · đọc nhật ký / DB máy chủ chỉ đọc · thử trên bản chép). **Không cài gì, không đổi số, không đổi DB, máy chủ không đổi.**

## 1. Tóm tắt

- **Phép còn lại của FU-539c đã ĐẠT** (`CHUP_CUNG_NGAY=DAT`). Máy chụp ba nguồn lúc xổ tối 12/12 (MN 16:40 · MT 17:40 · MB 18:40). Trang xosodaiphat **cùng ngày có tiêu đề mang ngày** («XSMN » XSMN Thứ 7 » XSMN 12/12/2026», MT · MB cũng vậy) ⇒ 539c v2 **không** bỏ oan nguồn này. Ở cả 9 lượt chụp, v2 cho kết quả **y hệt** bộ phân tích đang chạy.
- **DB 12/12 đúng:** MN 4 đài · MT 3 · MB 1, cả 24 phép so ô ĐB giữa DB và trang của từng nguồn đều **khớp** (`SOAT_CAO_1212=DAT`).
- **Phát hiện mới — cuộc đua lấy kết quả THIẾU ĐÀI:** bộ cào nhận kết quả **đầu tiên không rỗng**. Lúc đang xổ, xosodaiphat về nhanh nhất nhưng mới có **một phần** số đài.
  - 12/12 MN: xosodaiphat thắng **6 lượt liền** (1/4 rồi 3/4 đài ×5). Cổng đếm đài chặn đúng, nên số **không sai**, nhưng ghi DB chậm tới **16:41:49** (khung 16:30–16:42). Trang xskt em chụp lúc 16:40:08 **đã đủ 4 đài**.
  - 06 → 12/12 (nhật ký máy chủ còn giữ): **3/21** miền-ngày có lượt thiếu đài, **10/10** lượt thiếu do xosodaiphat thắng, **0** lần ghi DB ngoài khung; kẹt lâu nhất **≤ 426 giây** (cận trên — nhật ký không cho biết lúc đó nguồn khác đã đủ chưa).
  - ⇒ Dựng phần sửa **«chọn kết quả nhiều đài nhất»** (`fu539c2/va_dua_du_dai.py`): chờ các nguồn còn lại, lấy kết quả nhiều đài nhất; bằng nhau ⇒ giữ nguồn về trước (y như nay). **Thử 8/8 trên bản chép**; thời gian thực **không đổi** (2,00 giây cũ · 2,00 giây mới) vì khối `with ThreadPoolExecutor` vốn đã chờ cả ba yêu cầu xong mới trả. **CHƯA CÀI** — đề xuất cài cùng 539c v2 trong **một** lần.
- **RL-121 — rút con số của em ở V11342:** «xosodaiphat là nguồn ghi DB đầu tiên ở 5/21 miền-ngày» **sai số**. Phép V11342 coi lượt cào **đầu tiên** là lượt ghi, nhưng lượt đầu thiếu đài bị chặn. Đếm lại theo lượt **đủ đài** đầu tiên: xskt **15** · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc **3**. Kết luận chính giữ: xosodaiphat không soát ngày mà vẫn ghi DB thật ⇒ v2 vẫn phải phủ nó. Chèn ghi chú **18 chỗ** ở hai kho (V11336 · V11341 · V11342 · CONTEXT V11342), thử chặn **10/10**.

## 2. Owner yêu cầu gì (nguyên văn)

- **Không có lời owner mới** sau 12/12/2026 02:35 (*"Xem tiếp dùm anh"* — V11342).
- Việc trong bản này là **phép theo dõi đã hẹn** ở V11342: mục 9 câu 1 (FU-539 «1 c» trình **sau khi** phép trang cùng ngày tối 12/12 đạt) và dòng cuối V11342 «TanPhatAI cần làm (4): theo dõi FU-539 tối 12/12». Máy chụp chạy nền từ 02:47, xong 18:40; em đọc kết quả và làm tiếp trong quyền đã có: đo chỉ đọc, dựng và thử trên bản chép, rút lại số sai của chính em (QD-100 — không duyệt hộ).

## 3. Đào bới / phát hiện

### 3.1 Trang cùng ngày — ba nguồn × ba miền (`fu539c2/chup_trang_cung_ngay_2026-12-12_out.txt`)

| miền | nguồn | giờ chụp | bộ phân tích đang chạy | 539c v2 | tiêu đề xosodaiphat |
|---|---|---|---|---|---|
| MN | xosodaiphat | 16:40:06 | 3 đài (Bình Phước 028403 · Hậu Giang 619687 · Long An 061555) | y hệt | «XSMN » XSMN Thứ 7 » XSMN 12/12/2026» |
| MN | xskt | 16:40:08 | 4 đài (+ TP. HCM 991111) | y hệt | — |
| MN | minhngoc | 16:43:10 | 4 đài | y hệt | — |
| MT | minhngoc · xosodaiphat · xskt | 17:40:12 → 17:40:16 | 3 đài (Quảng Ngãi 241147 · Đà Nẵng 113525 · Đắk Nông 446971) | y hệt | «XSMT » XSMT Thứ 7 » XSMT 12/12/2026» |
| MB | minhngoc · xosodaiphat · xskt | 18:40:19 → 18:40:23 | Nam Định 86211 | y hệt | «XSMB » XSMB Thứ 7 » XSMB 12/12/2026» |

- Trang xosodaiphat MN lúc 16:40:06 **chưa có giải ĐB của TP. HCM** (hàng ĐB chỉ có 3 số của Long An · Bình Phước · Hậu Giang) — trang chưa cập nhật xong, không phải bộ phân tích đọc sai.

### 3.2 DB máy chủ 12/12 so với trang (`fu539c2/soat_cao_1212_out.txt`, chỉ đọc)

- `lottery_results` 12/12: MN 4 đài ghi 16:41:49 · MT 3 đài ghi 17:32:03 · MB 1 đài ghi 18:32:03.
- 24 phép so ô ĐB (mỗi đài × mỗi nguồn có đài đó): **24/24 khớp**, 0 lệch.

### 3.3 Cuộc đua lấy kết quả thiếu đài (`fu539c2/soat_cao_1212_out.txt` · `fu539c2/soat_dua_nguon_thieu_dai_out.txt`)

- **Mã:** `scraper.py:980-1004` gọi đồng thời ba nguồn và trả **ngay** kết quả không rỗng đầu tiên. Job cào (`scheduler.py:1508-1525`) chặn khi số đài < số đài kỳ vọng theo thứ (D1) hoặc thiếu ô giải (D2), chờ 30–60 giây rồi đua lại.
- **12/12 MN:** 16:30:03 → 16:33:38 cả ba nguồn rỗng (chưa xổ) · 16:34:39 xosodaiphat 1/4 · 16:36:44 · 16:37:46 · 16:38:47 · 16:39:47 · 16:40:48 xosodaiphat 3/4 (mỗi lượt bị chặn, chờ 60 giây) · **16:41:49 xskt 4/4 ⇒ ghi DB** (14 lượt thử, 710 giây).
- **12/12 MT:** 17:30:00 cả ba rỗng · 17:30:31 · 17:31:02 xosodaiphat 2/3 · 17:31:33 cả ba rỗng · 17:32:03 xskt 3/3 ⇒ ghi DB. **MB:** xskt 1/1 lúc 18:32:03, không có lượt thiếu.
- **06 → 12/12** (nhật ký máy chủ còn giữ từ 06/12 05:30): 21 miền-ngày có lượt ghi DB · 3 có lượt thiếu đài (11/12 MT · 12/12 MN · 12/12 MT) · lượt thiếu theo nguồn thắng: **xosodaiphat 10**, nguồn khác 0 · theo miền MN 1/7 · MT 2/7 · MB 0/7 · **0** lần ghi DB ngoài khung · kẹt (giờ ghi DB − lượt thiếu đầu tiên) trung vị 92 giây, lớn nhất 426 giây. Đây là **cận trên**: cuộc đua huỷ các nguồn còn lại nên nhật ký không cho biết lúc đó nguồn khác đã đủ chưa. Riêng 12/12 MN, trang xskt chụp 16:40:08 đã đủ 4 đài trong khi lượt 16:40:48 vẫn nhận 3/4 của xosodaiphat.
- **05/12** (từ tệp đã commit, nhật ký máy chủ đã xoay vòng): MN 5 lượt xosodaiphat 1/4 (16:34:36 → 16:38:39) rồi xosodaiphat 4/4 ghi lúc 16:39:40; MT xosodaiphat 2/3 · 2/3 · 1/3 rồi xskt 3/3 lúc 17:31:32.
- **Thời gian thực:** khối `with ThreadPoolExecutor(max_workers=3)` khi `return` gọi `shutdown(wait=True)` ⇒ hàm vốn **đã chờ cả ba yêu cầu xong** mới trả. Nhật ký khớp: `[SCRAPE_OK]` 16:34:39,447 nhưng bộ lập lịch nhận kết quả 16:34:43.

### 3.4 RL-121 — «xosodaiphat ghi DB 5/21» sai số (`fu539c2/dem_luot_ghi_db_out.txt`)

- Phép V11342 (`soat_nguon_cao_may_chu.py`) lấy dòng `[SCRAPE_OK]` **đầu tiên** của mỗi miền-ngày làm «lượt ghi DB». Thấy ở 3.3: lượt đầu có thể là kết quả thiếu đài bị chặn.
- Đếm lại từ tệp đã commit (lượt **đủ đài** đầu tiên; số đài kỳ vọng đọc từ `scheduler.py` bằng AST):

| nguồn | lượt ĐẦU (V11342 gọi nhầm là lượt ghi) | lượt GHI DB thật |
|---|---|---|
| xskt | 13 | **15** |
| xosodaiphat | 5 | **3** (05/12 MN · 05/12 MB · 09/12 MB) |
| minhngoc | 3 | 3 |

- Hai ca đổi: 05/12 MT (xosodaiphat 2/3 đài ⇒ xskt ghi) · 11/12 MT (xosodaiphat 1/2 ⇒ xskt ghi).
- Chèn ghi chú tại **mọi chỗ** câu sai đã công bố, cả hai kho: REPORT_V11342 tiêu đề · §1 · §3.1 · bảng §5 · bảng ba lớp; CONTEXT_V11342 bước 1; hai ghi chú RL-117 trong REPORT_V11336; hàng 4′ REPORT_V11341. Khối CHANGELOG V11342 và khối FU-539 V11342 (hai sổ chỉ thêm) sửa ở khối của bản này.
- **Điểm mù cổng (thêm bằng chứng FU-537):** trước khi chèn, cổng `_v11085` như nay chỉ bắt **1/8** chỗ (dòng §3.1 của V11342) — 7 chỗ kia được tha vì có từ khoá rút lại nằm gần (ghi chú RL-117 chứa «ĐÍNH CHÍNH»).

### 3.5 Phần sửa «chọn kết quả nhiều đài nhất» (`fu539c2/va_dua_du_dai.py --thu` ⇒ `va_dua_du_dai_thu_out.txt`)

- **Sửa 1 chỗ** (khối trả kết quả trong cuộc đua): có kết quả không rỗng đầu tiên ⇒ gom tiếp các nguồn còn lại **theo thứ tự về** (tối đa 12 giây, như `future.result(timeout=12)` sẵn có), chọn **nhiều đài nhất**; bằng nhau ⇒ nguồn về trước thắng. Dòng nhật ký giữ đầu `[SCRAPE_OK] {miền} {ngày}: source=… stations=…`, thêm `candidates=[(nguồn, số đài), …]`. Áp được trên bản đang chạy và trên 539c v2 (không đụng chỗ v2 sửa).
- **Thử trên bản chép** (sha `scraper.py` khớp máy chủ; ba nguồn giả có độ trễ, không gọi mạng): **8/8**.

| ca | nguồn giả | bản đang chạy | bản mới |
|---|---|---|---|
| K1 · K2 | — | — | bản mới trừ khối đua = đúng v2 / đúng bản đang chạy |
| T1 (ca 12/12) | xosodaiphat 0,05 giây 3 đài · xskt 0,3 giây 4 · minhngoc 0,6 giây 4 | 3 đài xosodaiphat | **4 đài xskt** |
| T2 | cả ba đủ 4 đài | xosodaiphat | xosodaiphat (y như nay) |
| T3 | chỉ xosodaiphat có 3 đài | 3 đài | 3 đài (cổng D1 xử như nay) |
| T4 | xskt lỗi, minhngoc 4 đài | 3 đài xosodaiphat | **4 đài minhngoc** |
| T5 | minhngoc chậm 2 giây có 4 đài | 3 đài · **2,00 giây** | 4 đài · **2,00 giây** (chênh +0,00) |
| T6 | cả ba rỗng | ([], «cả 3 nguồn đều thất bại») | y như nay |

- **Giới hạn:** phần sửa không làm nguồn nào nhanh hơn; ngày cả ba nguồn đều chưa đủ đài, job vẫn chờ và đua lại như nay.

## 4. Hướng xử lý và vì sao chọn

- **Không cài.** Cài bộ cào cần anh trả lời câu 1 («1 c») và phiếu cài 6 mục (PRJ-INSTALL-CHECKLIST-001). Em chuẩn bị sẵn phiếu cài nháp (mục 9.1).
- **Gộp hai phần sửa vào một lần cài:** cùng một tệp, cùng một lần khởi động lại dịch vụ. Hai phép thử độc lập (32/32 · 8/8); mỗi phép trượt trên bản đang chạy ở đúng ca nó sửa (RM-15).
- **Rút lại ngay** (PRJ-RETRACTION-001), dù kết luận chính không đổi: số 5/21 đã đi vào ba báo cáo và một ghi chú rút lại.
- **Không đọc lại nhật ký máy chủ cho 05/12** (đã xoay vòng): đếm lại từ tệp kết quả đã commit — chép nguyên các dòng `[SCRAPE_OK]` của mỗi miền-ngày.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| phép trang cùng ngày FU-539c | đang chạy nền | xosodaiphat có tiêu đề ngày; v2 y hệt bản cũ 9/9 | V11343 | `fu539c2/chup_trang_cung_ngay.py` ⇒ `CHUP_CUNG_NGAY=DAT` |
| DB 12/12 so với trang | — | 4 · 3 · 1 đài, 24/24 ô ĐB khớp | V11343 | `fu539c2/soat_cao_1212.py` (chỉ đọc, kho riêng) ⇒ `SOAT_CAO_1212=DAT` |
| cuộc đua lấy kết quả thiếu đài | chưa biết | 3/21 miền-ngày, 10/10 lượt thiếu do xosodaiphat, 0 ngoài khung | V11343 | `fu539c2/soat_dua_nguon_thieu_dai.py` (chỉ đọc, kho riêng) |
| phần sửa «nhiều đài nhất» (đề xuất, chưa cài) | trả kết quả về trước | chọn nhiều đài nhất, bằng nhau giữ về trước | V11343 | `fu539c2/va_dua_du_dai.py --thu` ⇒ `THU_DUA_DU_DAI=DAT · 8/8` |
| nguồn ghi DB 05 → 11/12 | xosodaiphat 5/21 (V11342 — sai) | xosodaiphat 3/21 · xskt 15 · minhngoc 3 | V11343 | `fu539c2/dem_luot_ghi_db.py` ⇒ `DEM_LUOT_GHI_DB=DAT` |
| RL-121 | sổ 120 mục | sổ 121 mục; 18 chỗ chèn ở hai kho | V11343 | `chi_thi_1212/rut_lai_rl121.py --thu-chan` ⇒ `THU_CHAN_RL121=DAT · 10/10` (trước khi chèn 6/6) |
| FU-539 | chờ phép trang cùng ngày | phép đạt; câu 1 «1 c» = cài v2 + nhiều đài nhất một lần | V11343 | khối FU-539 mới trong `docs/FOLLOW_UP_TRACKER.md` |

## 6. Cổng kiểm

- `_v11085` (rút lại) · `_v11088` (cửa sổ chọn) · `_v11062 --kiem` · `_v11027` · `_v10920` · report gate ① toàn dải + ② `V11343` — kết quả ghi ở CONTEXT và thông điệp commit.
- Không cài ⇒ không có phiếu cài thật; phiếu nháp ở mục 9.1.

## 7. Vướng vấp

- Phép soát 12/12 lần đầu báo `XEM_LAI` với **23 ô lệch giả**: em đoán tên khoá giải ĐB là «DB», trong DB là «Giải Đặc Biệt». Sửa khoá rồi chạy lại: 24/24 khớp.
- Đoán sai cấu trúc tệp kết quả chụp trang (miền → nguồn → `cu`). Sửa bộ đọc, thêm phép đếm đủ 9 lượt.
- Phép thử «nhiều đài nhất» lần đầu **trượt T1**: gom ứng viên theo thứ tự khai báo (minhngoc trước xskt), không theo thứ tự về. Đổi sang `as_completed` ⇒ 8/8.
- Chạy khô RL-121 báo cổng chặn **giả**: bước chèn hàng bảng kiểm trên tệp chưa có ghi chú của bước trước (chạy khô không ghi). Ghi thật nối tiếp ⇒ cổng thoát 0 cả 5 tệp công khai.
- Phép soát nguồn của V11342 coi lượt đầu là lượt ghi ⇒ RL-121. Nhật ký máy chủ đã xoay vòng (mất 05/12) ⇒ đếm lại từ tệp đã commit.

## 8. Gỡ về

- Tài liệu + ghi chú rút lại + sổ: `git revert` commit V11343 ở hai kho.
- Máy chủ, DB, crontab: **không đổi gì**. Hai phần sửa bộ cào chỉ nằm ở kho riêng dưới dạng bản đề xuất.

## 9. Theo dõi tiếp

- **FU-539 (hạn 13/12) — câu 1 sửa lại:** (a) · (b) như V11342. **(c) nay sẵn sàng:** cài **539c v2 + «nhiều đài nhất»** trong **một** lần, theo phiếu cài nháp 9.1, ở cửa sổ bảo trì câu 20 (đề xuất 13/12 21:40–23:20) hoặc tối khác anh chọn. Trả lời mẫu: «1 a5 b c».
- Các câu khác trong bảng 21 câu của V11342 mục 9 **không đổi**.
- **Chờ anh từ trước:** FU-462 (quá hạn 09/12) · FU-500 (quá hạn 09/12) — câu 16 · 13.
- FU-537 thêm bằng chứng: cổng như nay bắt 1/8 chỗ của RL-121 trước khi chèn.

### 9.1 Phiếu cài nháp — 539c v2 + «nhiều đài nhất» (chỉ dùng khi anh trả lời «1 c»)

| # | mục | nội dung |
|---|---|---|
| 1 | Quyền | chỉ đổi `web/backend/scraper.py`; không đổi route, API, quyền xem/sửa; không thêm lệnh ghi DB (vẫn chỉ `save_lottery_result` có sẵn) |
| 2 | Giờ cấm (QD-086 C7) | ngoài 05:00–06:30 và 15:00–18:45; tránh phút :04–:06; đợi lượt đánh giá model 18:45 chạy xong; đề xuất cửa sổ bảo trì câu 20 |
| 3 | Phép kiểm riêng | v2: `va_539c2.py --thu` 32/32 (bản đang chạy nhận nhầm ở B4 · E1 · E3) · nhiều đài nhất: `va_dua_du_dai.py --thu` 8/8 (bản đang chạy lấy 3 đài ở T1 · T4 · T5); chạy lại cả hai trên đúng sha máy chủ ngay trước khi cài |
| 4 | Điểm dừng | Traceback trong nhật ký dịch vụ · PID không đổi sau khởi động lại · `/api/health` khác 200 · sha `scraper.py` trên máy chủ khác sha bản mới · băm 4 bảng khoá lệch bất thường |
| 5 | Gỡ về | chép lại `scraper.py` bản đang chạy (sha `dd6b3c448b420d32`, lưu riêng trước khi cài) rồi khởi động lại dịch vụ; khoảng 2 phút |
| 6 | Kiểm sau cài | sha `scraper.py` **trên máy chủ** = sha bản mới · PID đổi · `/api/health` 200 · lượt cào kế tiếp (MN 16:30 hôm sau): nhật ký có `concurrent most-stations` + `[DATA_REFRESH_GATE]` đủ đài · so DB với trang ba nguồn (`soat_cao_1212.py` đổi ngày) |

- Bộ cài `cai_539c2_du_dai.py` (`--cai` / `--go-ve`) dựng và chạy khô **sau khi** anh duyệt — chưa dựng.
- **Phải khởi động lại dịch vụ:** `scheduler.py` import `scraper` lười trong hàm, nhưng Python giữ mô-đun sau lần nạp đầu ⇒ tiến trình đang chạy không thấy mã mới nếu không khởi động lại.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | không có lời mới sau 12/12 02:35 («Xem tiếp dùm anh») | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | cuộc đua ba nguồn trả kết quả không rỗng đầu tiên; khối `with` chờ cả ba yêu cầu xong; job cào chặn khi thiếu đài, chờ 30–60 giây; 12/12 MN xosodaiphat thắng 6 lượt thiếu đài, xskt ghi 4/4 lúc 16:41:49; DB 12/12 khớp trang 24/24 | `scraper.py:980-1004` · `scheduler.py:1508-1525` · `fu539c2/*_out.txt` |
| `DOC_SAID` | V11342 «xosodaiphat là nguồn ghi DB đầu tiên ở 5/21 miền-ngày» | REPORT_V11342 · CONTEXT_V11342 · ghi chú RL-117 trong V11336 · V11341 (đã chèn RL-121) |
| **lệch** | `DOC_SAID` ≠ `CODE_DID` ở con số «ghi DB» ⇒ RL-121 (đúng 3/21) | — |

TanPhatAI cần làm: (1) ghi V11343 — FU-539c phép trang cùng ngày ĐẠT (xosodaiphat có tiêu đề ngày; DB 12/12 khớp trang 24/24); phát hiện cuộc đua lấy kết quả thiếu đài của xosodaiphat làm chậm ghi DB (3/21 miền-ngày 06 → 12/12, 0 lần ngoài khung) ⇒ phần sửa «nhiều đài nhất» thử 8/8, chưa cài; câu 1 nay đề xuất «1 a5 b c» = cài v2 + nhiều đài nhất một lần theo phiếu nháp mục 9.1 · (2) ghi RL-121: «xosodaiphat ghi DB 5/21» sai số, đúng 3/21 (xskt 15 · minhngoc 3) — ghi chú đã chèn ở V11336 · V11341 · V11342 · CONTEXT V11342; sổ rút lại 121 mục · (3) theo dõi câu trả lời câu 1 của anh; FU-462 · FU-500 vẫn quá hạn chờ anh.
