# REPORT V11380 — chiều 16/12: FU-539 (QD-105 chỉ thị 3) — ghi đồng thời nhiều tiến trình · ghi tay · dừng giữa lúc ghi · DB bị khoá · route API sau khi dò; so K1 (khoá trong bộ nhớ) với K1-DB (khoá giao dịch DB) trên bản chép (không cài)

**Ngày:** 16/12/2026 (12:1x–13:3x) · **Căn cứ:** anh «xem và xử lý tiếp dùm anh» (16/12 11:29:46) kèm bài TanPhatAI, ghi thành **QD-105**; bản này làm
chỉ thị (3). **Không cài gì, không sửa tệp nào trong `web/backend`, không mở kết nối máy chủ, không đổi số, không gọi AI.** Chạy trên bản chép ở máy dev:
thư mục tạm, DB rỗng theo lược đồ production, nguồn giả từ trang kết quả thật đã lưu ngày 12/12.

**Tầng (RM-12):** `REPORT_PROVEN` trên bản chép. Chưa `CODE_PUSHED`, chưa `DEPLOYED`, chưa `RUNTIME_PROVEN`. Mọi «em khuyên» ở đây **không phải quyết
định của anh**; đổi cơ chế ghi đang chạy cần mã QD.

## 1. Tóm tắt

- **313 lượt** trên bản chép. Gồm 35 ca mới (QD-105) và 35 ca cũ (V11371), mỗi bộ chạy với 4 bản mã: mã hiện nay · K1 · K1-DB · K1 + K1-DB. Thêm 3 ca
  K1-DB thiếu một dòng sửa, và 15 ca hồi quy × 2. Chạy trọn bộ hai lần, bảng tóm tắt hai lần giống hệt nhau. Mã kho trước = sau.
- **K1-DB** là cách mới: khoá ở mức giao dịch DB ngay tại chỗ ghi duy nhất `database.save_lottery_result`. Trong cùng giao dịch, nó đọc lại hàng và cờ
  «miền đã dò»; đã có hàng hoặc miền đã dò thì không ghi. Cách này cần kèm một dòng sửa ở `scheduler.py:1604`.
- **Tên gọi:** «K1» trong bảng dưới = bản vá thử **K1 + K2** của V11371 (khoá miền trong bộ nhớ + bật cờ cập nhật; trong tệp
  V11371 gọi là E1 + E2). Không liên quan E2 = cảnh báo giả ngày Tết MB.

| bản mã | 35 ca cũ: an toàn / rủi ro (nặng) | 35 ca mới: an toàn / rủi ro (nặng) |
|---|---|---|
| mã hiện nay | 17 / 18 (6) — đúng như V11371 | 10 / 25 (**18**) |
| K1 + K2 của V11371 (khoá trong bộ nhớ) | 35 / 0 | 14 / 21 (**18**) |
| K1-DB | 17 / 18 (**0**) | 20 / 15 (**0**) |
| K1 + K2 + K1-DB | 35 / 0 | 27 / 8 (0) |
| K1-DB thiếu dòng `scheduler.py:1604` | 1 ca: 1 nặng | 2 ca: 2 nặng |

- **K1 không chặn được tiến trình khác.** Khoá trong bộ nhớ chỉ sống trong một tiến trình. Cả hai ca nhiều tiến trình trượt nặng ở 6/6 lượt K1.
- **Trên mã đang chạy, ghi tay và hai route API chạy sau khi miền đã dò làm đổi dữ liệu đã chốt** (12/12 lượt), khiến kết quả chấm đang lưu không còn
  khớp dữ liệu. Nguyên nhân: route so tên đài nguyên văn, nên bí danh `HCM` / `DNO` / `NĐ` lọt qua. Hàm ghi quy về tên chuẩn rồi ghi đè hàng đã có.
  K1-DB từ chối các lần ghi này.
- **Tiến trình bị giết giữa lúc ghi:** cả 4 bản an toàn (32/32 lượt). **DB bị khoá quá 5 giây:** 4 bản như nhau — văng lỗi sau 5,5–5,6 giây, job cào chính
  bỏ dở các đài còn lại, lượt bổ sung 19:40 điền nốt và chấm đúng một lần.
- **K1-DB đổi luật ghi** từ «ghi sau thắng» sang «ghi trước thắng». Nạp bù hay sửa tay không còn ghi đè được; muốn sửa có chủ ý phải qua `ghi_de=True`.
  Hiện chưa có nơi nào gọi tham số này.
- Thời gian ghi gần như không đổi: ~22 ms một lần ghi ở cả hai bản. Hai tiến trình tranh nhau thì lần chờ lâu nhất 0,48 giây (máy dev, một lần đo).
- **Em khuyên:** K1-DB + dòng sửa `scheduler.py:1604` làm lớp chính; muốn bỏ cả mức nhẹ thì thêm K1 + K2. Có một biến thể hẹp hơn nhưng **chưa thử**. Hai câu cũ «FU-539 K1 + K2 thử thêm rồi trình cài» / «K để nguyên» nay có thêm lựa chọn K1-DB. Cài
  cần mã QD. Không sửa ngược số FINAL đã khoá; bản này không hứa tỉ lệ trúng tăng.
- Em tự chạy lại hai ca (`TAY-b_MN`, `MP-C2b_MB`): ra đúng kết luận như bảng.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 16/12 11:29:46 | «xem và xử lý tiếp dùm anh» *(kèm bài TanPhatAI dán nguyên khối — chép nguyên văn ở `chi_thi_1612/BAI_TANPHATAI_1612_NGUYEN_VAN.md`)* | YÊU_CẦU | chỉ thị (3) FU-539 — toàn bộ bản này; chỉ thị (1) (2) (4) (5) đã làm ở V11379 |

Nguyên văn chỉ thị (3) và phần thân bài liên quan (chữ của TanPhatAI, anh chuyển kèm lời «xem và xử lý tiếp»):

- (3) «Tiếp tục kiểm FU-539 khi các tác vụ ghi đồng thời, kể cả nhiều tiến trình và lỗi giữa chừng; trình phương án, bằng chứng và rollback. Không sửa
  ngược FINAL.»
- thân bài: «tác vụ chạy chậm, chạy tay, nhiều tiến trình, lỗi giữa lúc ghi và thời điểm chốt. So sánh khóa dùng chung ở mức DB/giao dịch với cách đang
  đề xuất, rồi trình phiếu cài và gỡ về. Không tự sửa ngược số FINAL đã khóa.»
- thân bài: «không hứa rằng những sửa lỗi kỹ thuật này tự làm tỷ lệ dự đoán tăng».

Từ 11:29:46 tới lúc ghi báo cáo, anh không nói thêm gì.

## 3. Đào bới / phát hiện

Hồ sơ đầy đủ: `chi_thi_1512/fu539/nhieu_tien_trinh/NHIEU_TIEN_TRINH_539_20261216.md`. Dòng thời gian từng ca (ms thật, pid): `thu_nhieu_tien_trinh_539_out.txt`.

1. **Cách dựng.** Chép `web/backend` vào 9 thư mục tạm và gọi đúng hàm thật: `_sync_auto_update` (job cào chính) · `_run_bo_sung_dai_job` (lượt bổ sung
   đài thiếu) · `save_lottery_result` · `verify_prediction` / `verify_final_bundle`.
   - Nhiều tiến trình là **tiến trình thật**, không phải luồng.
   - Giết thật bằng `os._exit(137)` giữa INSERT và COMMIT, và giữa hai đài.
   - Khoá DB thật: tiến trình khác giữ `BEGIN EXCLUSIVE` 8 giây.
   - Khoá mạng ở mọi tiến trình. Hàm dự đoán / AI thay bằng hàm ghi sổ, gọi tới là lộ.
2. **Phép so mới F1 «không sửa ngược FINAL»:** trạng thái chấm chụp ngay lúc cờ «miền đã dò» bật lần đầu phải bằng trạng thái chấm cuối. Đọc cùng G4a
   (dữ liệu bất biến sau dò) và G5 / G7 (kết quả chấm khớp dữ liệu cuối).
3. **Tái lập V11371:** 35 ca cũ trên mã hiện nay ra 17 an toàn · 18 rủi ro, 6 nặng — đúng như V11371, dù DB nay chạy chế độ WAL.
4. **Nhiều tiến trình (`MP-C2b`, `MP-C2c`):**
   - Mã hiện nay và K1 trượt nặng 6/6. Ở 6 lượt MP của K1, nhật ký không có dòng `[FU539_KHOA_MIEN]` nào, tức job cào chính không hề phải chờ khoá.
   - Ở `MP-C2c`, K1 còn sinh một kiểu sai khác: lượt bổ sung soát cờ rồi bỏ chấm lại, nhưng vẫn ghi đè. Lý do là khe giữa `scheduler.py:2823` (đọc lại DB)
     và `:2828` (ghi) nằm sau chỗ K1 soát cờ.
   - K1-DB: 0 nặng.
5. **Ghi tay sau khi dò (`TAY-b`) · route API sau khi dò (`API-u`, `API-p`, `API-u0`):** mã hiện nay và K1 trượt G4a + G5 / G7 ở 12/12 lượt mỗi bản.
   - `save_lottery_result` là `INSERT OR REPLACE` (`database.py:2370`), không soát trạng thái đã dò.
   - Route `/api/sync/push` (`main.py:6925`) và `/api/update/{miền}` (`main.py:6972` · `:7077`) so tên đài thô.
   - K1-DB từ chối ⇒ `TAY-b`, `API-p` an toàn. `API-u` / `API-u0` còn mức nhẹ G8 vì route vẫn tự chấm lại cùng nội dung.
6. **Ghi tay trước khi dò (`TAY-a`):** mã hiện nay và K1 để job cào chính ghi đè lặng lẽ bản ghi tay (nhẹ). K1-DB giữ bản ghi trước.
7. **Dừng giữa lúc ghi (8 ca KILL):** cả 4 bản: `integrity_check = ok`, không hàng dở, lượt 19:40 điền đủ và chấm đúng một lần (32/32). Lỗi nhẹ duy nhất:
   job cào chính chết trước khi bật cờ ⇒ `{miền}_updated` đứng 0 (`KILL-A_MN/MT`). E2 của K1 sửa được, K1-DB không.
8. **DB bị khoá (nhóm LOCK):** 12 lượt × 4 bản văng `database is locked` sau 5,5–5,6 giây, giống nhau giữa các bản. Job cào chính văng ra và bỏ dở các đài
   còn lại; không bản nào thử lại.
9. **Dòng `scheduler.py:1604` (`existing = results`):** nhánh cào lần đầu chấm theo bản vừa cào chứ không theo DB. Thiếu dòng sửa
   (`existing = get_lottery_results(today, region) or results`) thì K1-DB từ chối ghi mà vẫn chấm theo bản cào ⇒ 3/3 ca trượt nặng, có F1.
10. **Kiểm kê đường ghi `lottery_results`** (quét mã, RM-10): 10 đường gọi `save_lottery_result`.
    - Trong dịch vụ: job cào chính hai nhánh · lượt bổ sung · `_delayed_rescrape_job` · hai route API.
    - Tiến trình riêng: `scrape_date_range` · `_rescrape_mn_now.py` · hai script đồng bộ.
    - K1 phủ 3 đường; K1-DB phủ cả 10.
    - Hai chỗ ghi thẳng SQL không qua chốt ghi (`excel_importer.py:158`, `_v10810_repair_stations.py:109`): K1-DB **không** phủ.
11. **Thời gian ghi** (`do_thoi_gian_ghi_539_out.json`, máy dev, một lần đo):
    - ghi hàng mới: trung vị 22,8 ms (mã hiện nay) / 22,2 ms (K1-DB);
    - từ chối hàng đã có: 11,5 ms;
    - hai tiến trình tranh nhau: lâu nhất 75,5 ms (mã hiện nay) / 475,1 ms (K1-DB); 0 lỗi.
12. **Em tự chạy lại** `--chi MP-C2b_MB,TAY-b_MN` (lệnh này chỉ in ra màn hình, không đè `_out`):
    - `TAY-b_MN`: mã hiện nay / K1 NẶNG · K1-DB / K1 + K1-DB AN TOÀN;
    - `MP-C2b_MB`: mã hiện nay / K1 NẶNG · K1-DB / K1 + K1-DB NHẸ (G8) · thiếu dòng 1604 NẶNG.
    - Khớp bảng. Bộ tổng hợp `tong_hop_539.py` in lại đúng các số ở mục 1 từ `_out.json`.

## 4. Hướng xử lý và vì sao chọn

- **Thử bằng tiến trình thật, không dùng luồng.** Câu hỏi của chỉ thị là «nhiều tiến trình». K1 (V11371) chỉ được thử bằng luồng trong một tiến trình,
  nên chưa trả lời được câu này. Bản này cho thấy K1 không phủ tiến trình khác.
- **Đặt khoá ở chỗ ghi duy nhất (K1-DB)** thay vì vá từng nơi gọi. Mọi đường ghi kết quả xổ đều đi qua `save_lottery_result`. Khoá giao dịch của SQLite
  giữ quyền ghi cho mọi kết nối, mọi tiến trình. Đọc lại hàng và cờ trong cùng giao dịch thì đóng được khe «đọc → ghi».
- **Không cài.** K1-DB đổi luật ghi ở mọi nơi gọi: nạp bù và sửa tay không còn ghi đè được. Đó là đổi hành vi ⇒ cần mã QD (QD-105 chỉ thị 6).
- **Chỉ thị (6):** không có phần nào vừa sửa lỗi đã xác minh vừa không đổi hành vi để cài ngay. Rủi ro «ghi tay / route API sau khi dò đổi dữ liệu đã
  chốt» là rủi ro **có sẵn trên mã đang chạy**. Nó chỉ xảy ra khi có người gọi các đường đó; lượt theo lịch không gọi. Em trình, không tự vá.
- **Không sửa ngược FINAL:** bản này không chạm DB máy chủ. K1-DB chính là cách giữ dữ liệu đã dò không bị đổi về sau.

## 5. Đã làm gì

1. Giao việc cho một tác tử con chạy nền trên máy dev, với phạm vi: không commit · không lấy khoá ghi kho · không sửa `web/backend` · không ghi bốn mặt ·
   không kết nối máy chủ. Tác tử con:
   - dựng bộ thử `thu_nhieu_tien_trinh_539.py` (dùng lại `thu_dong_thoi_539.py` của V11371 + `thu_bo_sung_dai.py` của V11364, sửa 17 chỗ có dấu `[ĐỔI]`);
   - dựng phép đo `do_thoi_gian_ghi_539.py` và bộ tổng hợp `tong_hop_539.py`;
   - chạy 313 lượt (787 giây, thoát 0) và viết hồ sơ `NHIEU_TIEN_TRINH_539_20261216.md`.
2. Em kiểm lại:
   - chạy `tong_hop_539.py` ra đúng bảng;
   - băm mã kho trước = sau;
   - số dòng mã hồ sơ dẫn (`scheduler.py:1604 · 2823 · 2828` · `main.py:6925 · 6972 · 7077` · `database.py:2370`) đúng;
   - chạy lại hai ca;
   - soát đầu ra: 0 đường dẫn máy dev, 0 địa chỉ, 0 chữ `@`.
3. Bộ thử có một dòng gọi hàm chép DB của sqlite3 mà bộ lọc công khai sẽ cắt ⇒ tệp `.py` đó chỉ ở kho riêng. Hồ sơ và các tệp đầu ra được đăng.
4. Ghi tài liệu bằng `chi_thi_1612/ghi_tai_lieu_v11380.py`:
   - CHANGELOG · SSOT · STATE · HISTORY;
   - khối FU-539 (vẫn `OWNER_DECISION_NEEDED`, hạn 04/02/2027);
   - dòng FU-539 trong bảng việc mở + một dòng cập nhật;
   - một dòng kết quả sổ tương tác.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| bộ thử 313 lượt | thoát 0 · `KHONG_DUNG_DUOC` 0 (mọi thứ tự chồng / tiến trình bị giết / khoá định dựng đều xảy ra thật) · hồi quy 15/15 trên K1-DB và K1 + K1-DB |
| mã kho trước / sau | `scheduler.py` `42624287ff805250` · `database.py` `2279b9a538d4c51f` · `scraper.py` `a054707384a43678` · `main.py` `5e0b7050eb0fbd58` — không đổi |
| chạy lại hai ca + `tong_hop_539.py` | khớp bảng mục 1 |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11380_20261216.md` sau khi chạy |

## 7. Vướng vấp

- **Lần chạy trọn bộ đầu vấp ở bước ghi `_out.json`**, sau khi đã chạy xong 313 lượt. Tác tử con sửa bộ thử rồi chạy lại cả bộ. Hai tệp `_out` hiện có là
  của lần thứ hai; bảng tóm tắt hai lần giống nhau.
- **Route API chưa chạy bằng máy phục vụ thật.** Bộ thử chạy đoạn chép logic của route (`main.py:6917-6928`, `6960-6983`, `7077-7180`), chưa đi qua xác
  thực, vòng sự kiện, thân yêu cầu.
- **Script đồng bộ và `_rescrape_mn_now.py` không chạy thật**, vì chúng tự mở kết nối máy chủ. Hành vi ghi của chúng được thử gián tiếp bằng lời gọi
  `save_lottery_result` thật từ tiến trình khác.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ. Ở máy dev, bản này thêm thư mục `chi_thi_1512/fu539/nhieu_tien_trinh/` và ghi khối / dòng vào tài liệu ⇒ `git revert`
commit bản này. Ở kho công khai: `git revert` commit công khai tương ứng. Thư mục tạm của bộ thử đã xoá 9/9 (+ 2/2 của phép đo).

Gỡ về **khi cài** (phiếu nháp hồ sơ mục 7): trả `database.py` + `scheduler.py` đã giữ trước cài, khởi động lại dịch vụ `lottery`, so PID, kiểm `/api/health`.
Không đổi lược đồ DB nên gỡ về không đụng DB; ước dưới 3 phút.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539: «FU-539 K1-DB» (K1-DB + dòng `scheduler.py:1604`, em khuyên) / «FU-539 K1-DB + K1 K2» / «FU-539 thử biến thể hẹp trước» / «FU-539 K để nguyên» | **anh** — cài cần mã QD | không hạn cứng |
| FU-539 E2: cảnh báo giả ngày Tết MB 05–08/02/2027 | **anh** | trước 04/02/2027 |
| nếu anh chọn K1-DB: ba sửa nhỏ đi kèm (nhật ký từ chối · nơi gọi đọc giá trị trả về · công cụ sửa có chủ ý `ghi_de=True`) + thử biến thể hẹp + soát cờ trước bước chấm của job cào chính và `/api/update` | agent — sau khi có mã QD | — |
| chưa thử: trên máy chủ · tần suất chồng thật · route bằng máy phục vụ thật · ghi thẳng SQL · mất điện · hơn hai tiến trình · thử lại khi khoá | agent — khi anh chọn hướng cài | — |
| FU-539: ngày đầu tiên có đài thiếu thật — đọc lượt bổ sung + cảnh báo của ngày đó | agent | khi xảy ra |
| FU-493 D3 / D4 · VR-a … VR-d · D2 · G5 · prompt (V11379) | **anh** | D3 / D4 trước Chủ Nhật 20/12 02:00 |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp dùm anh» (16/12 11:29:46) + chỉ thị (3) của bài TanPhatAI anh chuyển (QD-105) | `chi_thi_1612/BAI_TANPHATAI_1612_NGUYEN_VAN.md` · `docs/OWNER_DECISION_LEDGER.json` QD-105 |
| `CODE_DID` | `database.py:2370` `INSERT OR REPLACE` không soát cờ đã dò · `scheduler.py:1604` `existing = results` · khe `scheduler.py:2823` → `:2828` · route `main.py:6925 · 6972 · 7077` so tên thô · bộ thử 313 lượt: bảng mục 1 | `nhieu_tien_trinh/thu_nhieu_tien_trinh_539_out.txt` · `_out.json` · `do_thoi_gian_ghi_539_out.json` |
| `DOC_SAID` | `fu539/DONG_THOI_539_20261215.md` (V11371) đề xuất K1 + K2 «35/35 an toàn» — thử bằng luồng trong một tiến trình | `chi_thi_1512/fu539/DONG_THOI_539_20261215.md` |

**Lệch phải báo:** `DOC_SAID` (V11371: K1 + K2 35/35 an toàn) ≠ `CODE_DID` ở phạm vi rộng hơn. Con số 35/35 vẫn đúng cho 35 ca cũ (chạy lại hôm nay vẫn
35/35), nên không có gì phải rút lại. Nhưng 35 ca đó chỉ là luồng trong một tiến trình: K1 **không** phủ tiến trình khác, ghi tay hay route API (14/35 ca
mới an toàn, 18 nặng). Đọc «K1 35/35» là «K1 đủ» là đọc quá phạm vi; khuyến nghị nay chuyển sang K1-DB.

TanPhatAI cần làm: (1) ghi V11380 vào «00 · CURRENT CONTROL», dòng FU-539: «nhiều tiến trình / ghi tay / dừng giữa lúc ghi / DB khoá / route API sau
dò — chỉ thử trên bản chép; K1-DB đưa mức nặng về 0 (6 → 0 ca cũ, 18 → 0 ca mới); K1 không phủ tiến trình khác; CHƯA CÀI»; không ghi K1-DB là quyết
định hay đã cài; (2) ghi rủi ro có sẵn trên mã đang chạy: ghi tay hoặc route `/api/update` · `/api/sync/push` gọi sau khi miền đã dò có thể đổi dữ liệu
đã chốt (bí danh tên đài) — lượt theo lịch không gọi các đường này; (3) theo dõi câu trả lời FU-539 (K1-DB / K1-DB + K1 K2 / biến thể hẹp / để nguyên) và
E2 trước 04/02/2027. Không có code đi trước tài liệu trong bản này.
