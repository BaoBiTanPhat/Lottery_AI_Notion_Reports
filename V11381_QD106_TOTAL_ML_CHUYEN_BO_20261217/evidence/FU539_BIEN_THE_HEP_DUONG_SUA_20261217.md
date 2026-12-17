# FU-539 · 17/12/2026 — biến thể hẹp · hai đường ghi thẳng SQL · route API thật · sửa có chủ ý · gỡ về bản vá

> **Tầng bằng chứng: `REPORT_PROVEN` — bằng chứng BẢN CHÉP trên máy dev**, KHÔNG phải lượt chạy thật trên máy chủ (`RUNTIME_PROVEN`).
> Mỗi lượt thử chạy trong một cây mã tạm (chép `web/backend`), DB rỗng dựng theo lược đồ production ở chế độ WAL, khoá mạng, tiến trình thật,
> giết tiến trình thật, khoá DB thật. **Không cài, không khởi động lại, không ghi gì lên máy chủ.** `web/backend` của kho không đổi: sha trước = sau,
> in ở đầu mỗi tệp `_out`. Máy chủ chỉ được đọc một lần (mục 2).

## 0. Việc và nguyên văn

Owner chuyển lúc **17/12/2026 19:16:44**: «xEM TIẾP DÙM ANH», kèm hai bài TanPhatAI. Nguyên văn nằm ở [../BAI_TANPHATAI_1712_NGUYEN_VAN.md](../BAI_TANPHATAI_1712_NGUYEN_VAN.md).
Tệp này chỉ làm **bài dán thứ nhất, mục 2** và **chỉ thị đề xuất số 2**:

> 2. FU-539: thử tiếp khóa giao dịch và biến thể hẹp, bao gồm ghi thẳng SQL, API, DB khóa, sửa có chủ ý và rollback. Không sửa ngược FINAL; trình so sánh trước khi cài.

> Đặc biệt, “ghi trước thắng” không được biến kết quả cào sai đầu tiên thành dữ liệu không thể đính chính.

Việc này nối tiếp V11380. Hồ sơ V11380 ở [../../chi_thi_1512/fu539/nhieu_tien_trinh/](../../chi_thi_1512/fu539/nhieu_tien_trinh/).
Bộ thử mới **dùng lại nguyên** bộ thử V11380 gồm ca, tiến trình con, phép kiểm và cách kết luận, rồi chỉ thêm bản mã và ca mới.
Lượt này đã chạy lại bốn bản cũ (gốc · K1 + K2 · K1-DB · K1 + K2 + K1-DB) và ra **đúng từng số** của V11380:

- 35 ca cũ: 17/18 (NẶNG 6) · 35/0 · 17/18 (0) · 35/0
- 35 ca mới: 10/25 (18) · 14/21 (18) · 20/15 (0) · 27/8 (0)

## 1. Tóm tắt

1. **Có hai đường ghi thẳng SQL** đi ngoài chốt ghi `save_lottery_result`: `excel_importer.py:158` và `_v10810_repair_stations.py:109`.
   - Trên bản chép, cả hai đổi được dữ liệu của miền đã dò mà **không để lại nhật ký**, trên mọi bản mã.
   - Chỉ bản có **chốt chặn mức DB** (3 trigger) chặn được cả hai.
   - Trên máy chủ lúc 19:34 ngày 17/12, **không dòng cron nào gọi hai đường này**. Đường thứ nhất chỉ nhận ngày ≤ 09/02/2026. Đường thứ hai chạy lại thì đổi 0 dòng.
   - ⇒ Nếu xảy ra thì hại thật, nhưng chỉ xảy ra khi có người chạy tay.
2. **Route API thật (qua TestClient) có hai chỗ hỏng, đã có từ trước, không phụ thuộc bản vá:**
   - `/api/update/{miền}`, nhánh đã có dữ liệu, **trả 500 trên MỌI bản mã**. Lý do: tên `logger` không được định nghĩa ở đâu trong `main.py` (`:6976`, `:6984`).
     Với mã gốc, route **ghi đè xong rồi mới gãy**, nên bước chấm lại `:6980` không chạy.
   - `/api/sync/push` đếm `inserted` theo số lần **gọi** hàm ghi, không theo số lần **ghi được** (`:6929`). Bản khoá DB từ chối ghi, nhưng route vẫn trả
     «Đẩy 1 kết quả mới».
3. **Biến thể hẹp `hep_e2`** = K1-DB + dòng 1604 + E2 + soát cờ, **bỏ khoá trong bộ nhớ**.
   - Ra **trùng từng ca** với K1 + K2 + K1-DB trên 70/70 ca: 35 ca cũ đều an toàn; 35 ca mới có 27 an toàn · 8 rủi ro nhẹ · 0 nặng.
   - ⇒ Khi đã có khoá giao dịch DB, khoá trong bộ nhớ **không thêm gì** trên 70 ca này.
   - **`hep_dd`** (chỉ từ chối ghi sau khi miền đã dò) mất 3 ca so với K1-DB. Cả ba là ca bản ghi tay trước giờ dò bị job cào chính ghi đè lặng lẽ.
4. **«Ghi trước thắng» là một đổi chác, không có quy tắc tự động nào đúng cả hai chiều.**
   - Trước giờ dò, K1-DB **giữ bản đến trước**: chặn cả bản ĐÚNG đến sau.
   - `hep_dd` **giữ bản đến sau**: để cả bản SAI đến sau ghi đè.
   - ⇒ Cần một **đường sửa có chủ ý**, tách khỏi mọi đường tự động.
5. **Đường sửa có chủ ý đề xuất** ([ban_va_sua_539.py](ban_va_sua_539.py)) có năm phần: (1) `ghi_de=True` bắt buộc kèm nhật ký người + lý do; (2) nhật ký cũ → mới
   nằm cùng giao dịch với lần ghi; (3) `sua_lottery_result` xoá đài ghi nhầm và ghi bản đúng trong **một** giao dịch; (4) công cụ `_fu539_sua_ket_qua.py` soát đủ
   thẻ giải, chấm lại cả miền, rồi ghi trạng thái chấm trước → sau; (5) chốt chặn mức DB là tuỳ chọn.
   - Kết quả: **5/5 ca dùng công cụ đều sửa đủ**, trên cả ba bản có đường sửa. Năm ca gồm: sai số · thiếu giải · sai đài · DB khoá (thoát 3, không đổi gì, thử lại
     xong) · bị giết ngay trước COMMIT (không đổi gì, chạy lại xong). Ca gọi hàm tay để sửa sai đài cũng đủ, nhưng ghi và xoá thành hai giao dịch.
   - Ô số FINAL không đổi ở **111/111** lượt có phép kiểm này.
   - `model_daily_eval` **không theo kịp**: công cụ chỉ báo `CAN_DANH_GIA_LAI`.
6. **Gỡ về chính bản vá đạt 10/10 lượt.**
   - Mọi tệp trong cây mã về đúng sha cũ, không còn tệp lạ. Chữ ký hàm ghi về bản gốc, hành vi gốc trở lại.
   - Lược đồ DB về như cũ, **trừ** lượt đã có lần sửa: lượt đó giữ lại hai bảng nhật ký. Đây là cố ý, để làm bằng chứng.
   - Lượt gỡ không đụng dữ liệu kết quả, không đụng ô số FINAL.
7. **Hai ứng viên ghép trên 70 ca + 15 ca hồi quy** (`k1db_sua_e2` = hep_e2 + đường sửa · `k1db_tg_sua_e2` = thêm trigger) **trùng hep_e2 từng ca**:
   35 ca cũ 35/0 · 35 ca mới 27/8 (nặng 0) · hồi quy 15/15. Đường sửa và chốt chặn **không làm hỏng ca nào** trong bộ cũ. Trigger không chặn lần nào, vì chốt ghi đã
   từ chối trước (mục 5.1).

## 2. Mã đang phục vụ = mã đem thử (đọc máy chủ, chỉ đọc, 17/12/2026 19:34:04 giờ máy chủ)

Lệnh đọc nằm ở `doc_may_chu_539_1712.py` (**chỉ kho riêng**, vì có mở kết nối tới máy chủ).

| soát | kết quả |
|---|---|
| sha `database.py` · `scheduler.py` · `main.py` · `scraper.py` · `station_identity.py` · `_v10810_repair_stations.py` · `backfill_model_daily_eval.py` | **khớp** kho (`2279b9a5…` · `42624287…` · `5e0b7050…` · `a0547073…` · `1ee0d237…` · `3399538b…` · `e54050a0…`) |
| sha `excel_importer.py` | máy chủ `a5dcebf0…` = blob đã commit (`10a0bb5`) = tệp làm việc máy dev **sau khi bỏ ký tự CR**. Lệch chỉ do xuống dòng CRLF ở máy dev; nội dung trùng |
| cron đang bật | 25 dòng · **0** dòng gọi `excel_importer` · `_v10810_repair` · `_rescrape_mn_now` · `scrape_date_range` · `scraper.py` · hai script đồng bộ chạy tiến trình riêng · `backfill_model_daily_eval` |
| tên đài viết tắt trong `lottery_results` | **0** (cả bảng; 30 ngày gần nhất cũng 0) |
| trigger trên `lottery_results` | không có |
| bảng sửa / nhật ký | chỉ có một bảng giữ bản cũ của lần sửa tên đài V10810; **chưa có** bảng nhật ký sửa nào |
| số hàng · ngày mới nhất | 16.100 · 2026-12-17 |

## 3. Hai đường ghi thẳng SQL ngoài chốt ghi

Quét kho tìm mọi `INSERT` / `REPLACE` / `UPDATE` / `DELETE` vào `lottery_results`.

- **Chốt ghi:** `database.py:2370` (`save_lottery_result`).
- **Hai đường thật đi ngoài chốt ghi:** liệt kê ở bảng dưới.
- **Các chỗ còn lại không tính:** đều là công cụ thử hoặc hộp cát ghi vào DB tạm hay DB trong bộ nhớ (`_v11089_cham_lane_tb.py:302` · `_v20261215_lam_sach_db.py:108` ·
  `sandbox_replay_lab.py` · `_v11037_thu_cong.py` · `_v11178_thu_v12.py` · `_v11180_thu_w.py`).
- **Cờ `{miền}_verified`:** chỉ được ghi qua `update_daily_stat` (`database.py:3833`), gọi từ `scheduler.py:1349 · 1773 · 1841 · 1912 · 2859 · 5719`. Không có lệnh SQL thẳng nào ghi cờ này.

| # | tệp:dòng | lệnh | ai gọi | vì sao K1-DB không phủ |
|---|---|---|---|---|
| 1 | `web/backend/excel_importer.py:157–158` | `executemany` · `INSERT OR IGNORE INTO lottery_results`. **Không** chuẩn hoá tên đài (`:112`) · chỉ nhận ngày 2020-01-19 … 2026-02-09 (`:109`) · DB theo đường dẫn tương đối `data/lottery_ai.db` (`:11`) | không ai trong kho (chỉ `main()` khi chạy tay) · máy chủ: 0 cron | mở `sqlite3.connect(DB_PATH)` thẳng (`:94`) |
| 2 | `web/backend/_v10810_repair_stations.py:109` | `UPDATE lottery_results SET station=? WHERE rowid=? AND station=?`. Danh sách rowid viết cứng (`REPAIRS`, `:33`); chạy lại thì đổi 0 dòng | không ai · máy chủ: 0 cron | mở `sqlite3.connect(DB)` thẳng (`:62`) |

**Thử trên bản chép.** Hai ca `SQL-xl` và `SQL-ten` thuộc [thu_sua_co_chu_y_539.py](thu_sua_co_chu_y_539.py).

- **SQL-xl** chạy **bộ nhập thật** `import_sheet` trên một tệp xlsx tạm, ngày 07/02/2026 (miền đã dò). Tệp có `HCM` (bí danh) và `TP. HCM` (tên chuẩn), cả hai mang bản khác.
  - Bảy bản không có trigger: dòng `TP. HCM` bị bỏ qua đúng như `OR IGNORE`, nhưng **dòng `HCM` được thêm**. Kết quả: ngày đó có 5 đài, đài TP. HCM bị tách làm hai tên,
    và trạng thái chấm lệch với dữ liệu. Mức **NẶNG**.
  - Bản có trigger: cả lô bị chặn (`Batch insert failed for MN: FU539_CHOT_CHAN …`), dữ liệu giữ nguyên.
- **SQL-ten** chạy **đúng câu UPDATE** đọc từ tệp, đổi hàng `Đồng Nai` → `TP. HCM` sau khi dò.
  - Bảy bản: đổi được, không nhật ký. Mức **NHẸ**, vì ở ca này dữ liệu cuối đúng và chấm vẫn khớp.
  - Bản có trigger: `IntegrityError: FU539_CHOT_CHAN …`, không đổi.

## 4. Route API thật (FastAPI TestClient trên bản chép)

**Cách gọi:**

- Quyền admin giả, **chỉ trong bản chép**: `require_admin` không soát gì; `get_current_user` thay qua `dependency_overrides`.
- Thay bằng bản giả: hàm cào, hàm dự đoán (không gọi AI) và `append_to_excel`. Giờ VN giả là 12/12 19:20. Khoá mạng.
- Ngoại lệ ASGI chỉ được ghi lại rồi ném tiếp nguyên trạng, nên không đổi hành vi của route.

| ca | gốc | các bản khoá DB (k1db · k1k1db · hep_dd · *_sua · tg) |
|---|---|---|
| `API-p-bidanh`: push `HCM` mang bản SAI, sau khi dò | 200 «Đẩy 1 kết quả mới» · **ghi đè TP. HCM, không nhật ký, không chấm lại** · NẶNG | 200 «Đẩy 1 kết quả mới» nhưng **không ghi** (bị từ chối) · dữ liệu an toàn · phản hồi sai (NHẸ) |
| `API-p-chuan`: push `TP. HCM` mang bản ĐÚNG, sau khi dò | 200 «Đẩy 0», bỏ qua vì tên đã có (`:6924`) · **không sửa được** | như gốc |
| `API-u-bidanh`: update MN, nguồn trả `HCM` mang bản SAI | **500 NameError `logger`** sau khi đã ghi đè · không chấm lại · NẶNG | **500 NameError `logger`** · không ghi · dữ liệu an toàn |
| `API-u0`: update MB khi DB chưa có MB (`:7077` + cờ `_updated` `:7095`) | 200 · ghi đủ · chấm khớp | như gốc — **không hồi quy** |
| `API-khoa`: tiến trình khác giữ `BEGIN EXCLUSIVE` 16 giây | push 500 `database is locked` · update 500 `NameError` · không đổi gì | như gốc |

**Chưa sửa hai chỗ hỏng của route.** Mã `web/` không được đụng trong việc này. Sửa thì cần mã QD riêng, xem mục 9.

## 5. Biến thể hẹp — 70 ca V11371 + V11380, cả ba miền

Bộ thử [thu_bien_the_hep_539.py](thu_bien_the_hep_539.py) đã chạy 535 lượt (7 bản × 70 ca + 3 bản mới × 15 ca hồi quy) trong 1.407 giây, kho không đổi.

| bản | 35 ca cũ (AN_TOAN / RUI_RO, NẶNG) | 35 ca mới | hồi quy 15 ca V11364 |
|---|---|---|---|
| gốc | 17 / 18 (6) | 10 / 25 (18) | — |
| K1 + K2 (khoá bộ nhớ) | 35 / 0 | 14 / 21 (18) | — |
| K1-DB | 17 / 18 (0) | 20 / 15 (0) | — |
| K1 + K2 + K1-DB | 35 / 0 | 27 / 8 (0) | — |
| **hep_e2** = K1-DB + 1604 + E2 + soát cờ, **không khoá bộ nhớ** | **35 / 0** | **27 / 8 (0)** | 15/15 |
| hep_dd = chỉ từ chối sau khi dò + 1604 | 17 / 18 (0) | 17 / 18 (0) | 15/15 |
| hep_dd_e2 = hep_dd + E2 + soát cờ | 35 / 0 | 24 / 11 (0) | 15/15 |

- **hep_e2 trùng K1 + K2 + K1-DB ở 70/70 ca**, đã đối chiếu từng ca trong `_out.json`.
- 8 ca rủi ro nhẹ còn lại giống nhau ở cả hai bản: `MP-C2b` ×3 · `API-u` ×3 · `API-u0` MN, MT. Lý do chung là «G8 không chấm lại sau khi miền đã dò». Đây là thiết kế của
  lượt bổ sung (đã dò thì không dò lại), không phải lỗi ghi. Đường sửa có chủ ý ở mục 7 lo phần chấm lại này.
- **hep_dd khác K1-DB đúng 3 ca**: `TAY-a` MN · MT · MB. Bản ghi tay trước giờ dò bị job cào chính ghi đè lặng lẽ (S1, mức nhẹ).
- **Chạy lại:** hai ca `TAY-a_MN` và `MP-C2c_MT` × (hep_dd · hep_e2 · k1db), mỗi ca hai lần. Hai lần giống nhau và giống lượt đầy đủ. Sau mỗi lần, `git status` không
  có tệp đã commit nào đổi.

### 5.1 Hai ứng viên ghép (đường sửa và trigger có làm đổi 70 ca không)

[thu_ung_vien_539.py](thu_ung_vien_539.py): `k1db_sua_e2` = hep_e2 + đường sửa có chủ ý · `k1db_tg_sua_e2` = `k1db_sua_e2` + 3 trigger, cài ngay sau `init_db` của mỗi tiến
trình thử (móc này chỉ dùng trong bộ thử).

Lượt chạy: 255 lượt (3 bản × 70 ca + 3 bản × 15 ca hồi quy), 646 giây, kho `web/backend` không đổi, thư mục tạm đã xoá 6/6. hep_e2 được chạy lại trong cùng lượt để
làm mốc so.

| bản | 35 ca cũ | 35 ca mới | hồi quy 15 ca |
|---|---|---|---|
| hep_e2 (chạy lại làm mốc) | 35 / 0 | 27 / 8 (0) | 15/15 |
| **k1db_sua_e2** | 35 / 0 | 27 / 8 (0) | 15/15 |
| **k1db_tg_sua_e2** | 35 / 0 | 27 / 8 (0) | 15/15 |

- **Ba bản ra cùng kết luận ở cả 70/70 ca.** 8 ca rủi ro nhẹ là cùng một bộ: `MP-C2b` MN · MT · MB, `API-u` MN · MT · MB, `API-u0` MN · MT. Bộ này cũng trùng hep_e2 và
  K1 + K2 + K1-DB của lượt ở mục 5.
- **Trigger không chặn lần nào:** 0 dòng `FU539_CHOT_CHAN` trong cả tệp kết quả lẫn nhật ký. Ở 70 ca, chốt ghi K1-DB đã từ chối trước khi tới lệnh INSERT, nên trigger
  chỉ là lớp thứ hai. Ngược lại, trigger cũng **không chặn nhầm** lệnh ghi hợp lệ nào: ghi trước giờ dò, lượt bổ sung, cờ `_updated`.
- **Trigger có thật trong mỗi tiến trình:** cài qua móc `init_db` ([thu_ung_vien_539.py:23–39](thu_ung_vien_539.py)). Một lượt thử móc riêng đã xác nhận 3 trigger có mặt
  sau `init_db`. Sha `database.py` trong cây tạm của bản này (`8c41f1ba…`) khác bản không móc (`eb6217bd…`) đúng phần móc.
- Lệnh chạy: `python -B thu_ung_vien_539.py`. Kết quả nằm ở [thu_ung_vien_539_out.txt](thu_ung_vien_539_out.txt).

## 6. «Ghi trước thắng» và sửa có chủ ý — 17 ca × 8 bản

Bộ thử [thu_sua_co_chu_y_539.py](thu_sua_co_chu_y_539.py), 136 lượt, 340 giây, kho không đổi.

**Dữ liệu thử:**

- Ngày 12/12/2026, MN 4 đài, đọc từ **trang thật đã lưu** bằng bộ đọc thật. Đài thử là TP. HCM.
- Bản SAI đổi một ô Giải tư, nên đuôi `94` (duy nhất trong miền) thành `01` (không có trong miền).
- Mồi 4 dự đoán và một bundle FINAL có số phụ thuộc đúng ô này.
- Thước của D2 (trạng thái chấm đúng) là **chấm lại trên bản chép DB** (VACUUM INTO, tiến trình riêng, force).

**Tám phép kiểm:**

| mã | kiểm gì |
|---|---|
| D1 | dữ liệu đã dò chỉ đổi khi có nhật ký cho đúng đài đổi |
| D2 | trạng thái chấm đang lưu khớp chấm lại trên dữ liệu cuối |
| D3 | ô số FINAL không đổi |
| D4 | dữ liệu cuối là bản đúng |
| D5 | nhật ký đủ trường |
| D6 | nguyên tử, integrity, không kẹt khoá |
| D7 | phản hồi của route khớp DB |
| D8 | `model_daily_eval` khớp chấm lại |

| ca | gốc | K1+K2 | K1-DB | K1+K2+K1-DB | hep_dd | k1db_sua | hep_dd_sua | k1db_tg_sua |
|---|---|---|---|---|---|---|---|---|
| SQL-xl (excel, sau dò) | NẶNG | NẶNG | NẶNG | NẶNG | NẶNG | NẶNG | NẶNG | **an toàn** |
| SQL-ten (UPDATE V10810, sau dò) | nhẹ | nhẹ | nhẹ | nhẹ | nhẹ | nhẹ | nhẹ | **an toàn** |
| API-p-bidanh | NẶNG | NẶNG | nhẹ | nhẹ | nhẹ | nhẹ | nhẹ | nhẹ |
| API-p-chuan (route sửa được không) | không | không | không | không | không | không | không | không |
| API-u-bidanh | NẶNG | NẶNG | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn |
| API-u0 (hồi quy MB) | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn |
| API-khoa | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn |
| BAO-ham (ghi muộn bản SAI sau dò) | NẶNG | NẶNG | an toàn | an toàn | an toàn | an toàn | an toàn | an toàn |
| TRUOC-dung (bản ĐÚNG đến sau, trước dò) | an toàn | an toàn | nhẹ | nhẹ | an toàn | nhẹ | an toàn | nhẹ |
| TRUOC-sai (bản SAI đến sau, trước dò) | nhẹ | nhẹ | an toàn | an toàn | nhẹ | an toàn | nhẹ | an toàn |
| SUA-so-tay (gọi hàm tay) | thiếu: nhật ký · chấm | thiếu: nhật ký · chấm | thiếu: nhật ký · chấm | thiếu: nhật ký · chấm | thiếu: nhật ký · chấm | thiếu: chấm | thiếu: chấm | thiếu: chấm |
| SUA-so-cc (công cụ, sai số) | — | — | — | — | — | **đủ** | **đủ** | **đủ** |
| SUA-giai-cc (công cụ, thiếu giải) | — | — | — | — | — | **đủ** | **đủ** | **đủ** |
| SUA-dai-tay (hàm tay, sai đài) | thiếu: nhật ký | thiếu: nhật ký | thiếu: nhật ký | thiếu: nhật ký | thiếu: nhật ký | đủ ¹ | đủ ¹ | đủ ¹ |
| SUA-dai-cc (công cụ, sai đài) | — | — | — | — | — | **đủ** | **đủ** | **đủ** |
| SUA-khoa-cc (DB khoá 8 giây) | — | — | — | — | — | **đủ** | **đủ** | **đủ** |
| SUA-giet-cc (giết trước COMMIT) | — | — | — | — | — | **đủ** | **đủ** | **đủ** |

«—» = bản không có công cụ sửa. ¹ ghi và xoá là hai giao dịch riêng nếu gọi hàm tay; công cụ gộp làm một.

**Đọc bảng:**

- Trên **bản gốc**, sửa sau giờ dò rất dễ: gọi `save_lottery_result` là ghi đè được (trả `None`). Nhưng sửa kiểu đó **không có nhật ký** và **không chấm lại**.
  Cũng chính đường đó để bản SAI ghi đè bản đúng (BAO-ham NẶNG).
- **K1-DB / hep_dd** chặn ghi đè thường sau giờ dò. Nhưng chúng nhận `ghi_de=True` **không cần nhật ký** (SUA-so-tay: lần ghi đè trả `True`), tức vẫn có một đường đổi
  im lặng, chỉ là phải cố ý gọi.
- **Các bản `*_sua`** từ chối `ghi_de=True` khi thiếu người hoặc lý do: `ValueError`, không ghi. Hàm xoá cũng vậy. Gọi tay đúng cách thì có nhật ký nhưng **chưa chấm
  lại**. Công cụ thì làm đủ.
- Công cụ **tự từ chối** khi thiếu `--nguoi` (thoát 2) và khi thẻ giải còn thiếu ô (`short_groups: ["Giải tư(6/7)"]`, thoát 2). Cả hai trường hợp không đổi gì.
- Ví dụ chấm trước → sau trong ca SUA-so-cc: dự đoán `thu_dung` LOSE → **WIN**, `thu_sai` WIN → **LOSE**. Bundle `bach_thu` LOSE → **WIN**, `lo2` WIN → **PARTIAL**.
  Ô số FINAL (`94` · `["01","55"]` · `111` · `["94","55"]` · `["94","55","71"]` · created_at) **giữ nguyên**. `model_daily_eval` vẫn là số cũ (D8 ✗).
- **Chạy lại:** ba ca SUA-so-cc · API-u-bidanh · TRUOC-dung × (gốc · hep_dd · k1db_sua), mỗi ca hai lần. Hai lần giống nhau và giống lượt đầy đủ.

## 7. Đường sửa có chủ ý đề xuất (chưa cài)

Toàn bộ nằm trong [ban_va_sua_539.py](ban_va_sua_539.py), dưới dạng chuỗi mã. Bộ thử chép chuỗi này vào cây mã tạm.

1. **`save_lottery_result(…, ghi_de=False, nhat_ky=None)`** dựng trên khung K1-DB (`BEGIN IMMEDIATE`, đọc lại hàng và cờ trong cùng giao dịch).
   - `ghi_de=True` mà thiếu `nhat_ky={"nguoi", "ly_do"}` thì `ValueError`, không ghi.
   - Có nhật ký thì ghi **một dòng** vào `lottery_results_sua_log` **trong cùng giao dịch**, gồm: giá trị cũ → mới · giờ · người · lý do · PID và tên máy.
   - Điều kiện từ chối ghi thường có hai lựa chọn: `k1db` (đã có hàng HOẶC miền đã dò) hoặc `hep_dd` (chỉ khi miền đã dò).
2. **`sua_lottery_result(…, nhat_ky, xoa_dai=None)`**: xoá đài ghi nhầm (tuỳ chọn) rồi ghi bản đúng, tất cả trong **một** giao dịch.
   Hàm `xoa_lottery_result` riêng cũng bắt buộc nhật ký.
3. **Công cụ `_fu539_sua_ket_qua.py`**. Đây là **người chạy tay** (admin, trên máy chủ). Không route nào gọi nó, cũng không job nào gọi nó.
   - Cách gọi: `--ngay --mien --dai --tep-giai --nguoi --ly-do [--xoa-dai]`.
   - Các bước:
     1. soát người, lý do, đủ thẻ giải (`validate_prize_card`);
     2. chụp trạng thái chấm trước khi sửa;
     3. gọi `sua_lottery_result`;
     4. chấm lại miền: `verify_prediction(force_reverify=True)` + `verify_final_bundle`. Force là bắt buộc, vì khoá chấm theo số đài (`database.py:2902–2909`) không mở
        khi số đài không đổi;
     5. ghi trạng thái chấm trước → sau vào `lottery_results_sua_cham_log`.
   - **Không đụng ô số FINAL.**
   - Mã thoát: 0 xong · 2 đầu vào sai · 3 lỗi ghi (không có gì đổi).
   - Hai cờ phụ, **chưa có ca thử riêng**:
     - `--khong-cham-lai` bỏ bước 4–5. Khi đó lần sửa sẽ để trạng thái chấm cũ, giống SUA-so-tay.
     - `--giu-nhat-ky` dùng khi gỡ chốt chặn: giữ cả bảng nhật ký rỗng.
4. **Chốt chặn mức DB (tuỳ chọn):** `--cai-chot-chan` / `--go-ve-chot-chan`. Ba trigger BEFORE INSERT / UPDATE / DELETE trên `lottery_results`.
   - Miền-ngày đã dò thì chặn mọi lệnh ghi, kể cả ghi thẳng SQL.
   - Ngoại lệ 1: lệnh ghi có «giấy phép». Đường sửa tự đặt giấy phép trong cùng giao dịch rồi xoá ngay (`ban_va_sua_539.py:99/107 · 128/131 · 179/186`).
     **Giới hạn:** bảng giấy phép là bảng thường. Ai chạy SQL tay cũng tự đặt được giấy phép, nên chốt chặn chỉ chặn **ghi nhầm và các đường cũ**, không chặn người cố ý
     đi vòng.
   - Ngoại lệ 2: chèn lại đúng nội dung đang có.
   - Gỡ về: bỏ trigger cùng bảng giấy phép. Bảng nhật ký chỉ bị bỏ khi rỗng; còn dòng thì giữ lại làm bằng chứng.
5. **`model_daily_eval` chưa có đường chấm lại an toàn.** Công cụ chỉ in `CAN_DANH_GIA_LAI … N dòng`. Lý do:
   - Bộ ghi duy nhất là hàm lồng `_run_model_daily_eval` (`scheduler.py:9623`, ghi ở `:9712`). Hàm này luôn dùng ngày hôm nay theo `vn_now()`, chạy lúc 16:50 · 17:45 ·
     18:45 và lượt chính trong ngày.
   - `backfill_model_daily_eval.py` không dùng được để chạy lại: nó dùng cửa sổ `date('now', …)` của SQLite (`:58`) và không có nhánh `NO_ANSWER` mà bộ ghi chính có
     (V11036).
   - Muốn chấm lại cần tách hàm theo ngày. Việc này **chưa làm, chưa thử**.
6. Ngoài phạm vi bản vá, đã có sẵn `_force_reverify_mn.py:34`: nó chấm lại dự đoán (force) nhưng **không** chấm FINAL và **không** nhật ký.

## 8. Gỡ về chính bản vá (cài rồi gỡ trên cây mã GỐC)

Năm bản `k1db` · `hep_dd` · `k1db_sua` · `hep_dd_sua` · `k1db_tg_sua`, mỗi bản chạy hai lượt: có một lần sửa và không sửa.

**Trình tự mỗi lượt:**

1. **Nền** (mã gốc): dựng DB, ghi bản SAI, dò.
2. Giữ `database.py` và `scheduler.py` vào **bản giữ trước cài**. Sha khớp bản gốc ở 10/10 lượt.
3. Cài bản vá (với `tg`: chạy thêm `--cai-chot-chan`).
4. **Sau cài** (mã mới): ghi thường bị từ chối (`False`). Lượt có sửa thì chạy công cụ hoặc `ghi_de=True`.
5. **Gỡ:**
   1. chạy `--go-ve-chot-chan` nếu có công cụ;
   2. trả từng tệp theo ba pha: chép bản giữ ra `.tmp` → fsync → `os.replace`;
   3. xoá công cụ.
6. **Sau gỡ** (mã gốc), soát:
   - sha mọi tệp;
   - lược đồ DB;
   - băm `lottery_results` / `final_bundles`;
   - chữ ký hàm ghi;
   - hành vi gốc, thử trên một bản chép DB.

| soát | kết quả 10/10 lượt |
|---|---|
| mọi tệp trong cây `web/backend` về đúng sha trước khi cài | ✓. Tệp lạ còn lại: không có. Riêng `scraper.log` là nhật ký chạy, do `import scraper` sinh ra; không phải tệp của bản vá |
| chữ ký `save_lottery_result` | gốc → (`ghi_de` / `ghi_de + nhat_ky`) → **gốc**. `xoa_lottery_result` / `sua_lottery_result` không còn |
| hành vi gốc trở lại | ✓. Ghi thường **ghi đè được** sau khi dò, trả `None` (thử trên bản chép DB) |
| dữ liệu | lượt gỡ **không** đổi `lottery_results`: băm sau gỡ = băm sau cài. `final_bundles` không đổi ở cả ba pha |
| lược đồ DB | không sửa: về **đúng như cũ**, kể cả 3 trigger và bảng giấy phép đã gỡ. Có sửa với bản `*_sua`: **giữ** `lottery_results_sua_log` + `lottery_results_sua_cham_log` (mỗi bảng 1 dòng), cố ý giữ làm bằng chứng. Muốn sạch hẳn thì cần thêm cờ xoá nhật ký (chưa làm) |

## 9. Bảng so sánh cho owner — KHÔNG cài; mọi phương án đổi hành vi ghi đều cần mã QD

Số liệu lấy từ mục 3–8: 17 ca × 8 bản và 70 ca × 7 bản.

| phương án | an toàn | rủi ro nhẹ | rủi ro nặng | sửa được sau giờ dò? | đổi hành vi gì | cần |
|---|---|---|---|---|---|---|
| **A. Giữ gốc** | 3/10 | 2 | **4** (ghi muộn · push bí danh · update bí danh · excel) | được nhưng **im lặng**: hàm thường, không nhật ký, không chấm lại | không | — |
| B. K1 + K2 (khoá bộ nhớ, V11371) | 3/10 (trùng gốc cả 17 ca) | 2 | **4** | như gốc | khoá trong tiến trình scheduler | QD |
| C. K1-DB (V11380) | 5/10 | 3 | 1 (excel) | được qua `ghi_de=True` **không nhật ký**, không chấm lại | bản đến trước thắng, kể cả trước giờ dò; push vẫn báo «Đẩy 1» | QD |
| **D. hep_e2** (K1-DB + 1604 + E2 + soát cờ, không khoá bộ nhớ) | 70 ca: = K1 + K2 + K1-DB ở 70/70 · 17 ca: chưa chạy riêng ² | 8/35 ca mới (G8 không chấm lại sau dò) | 0/70 | như C | như C + E2 bật cờ `_updated` + soát cờ trước dò | QD |
| E. hep_dd (chỉ khoá sau giờ dò) | 5/10 | 3 | 1 (excel) | như C | trước giờ dò: bản đến **sau** thắng (TAY-a ×3 nhẹ · TRUOC-sai nhẹ) | QD |
| **F. D + đường sửa có chủ ý** (`k1db_sua`) | 5/10 | 3 | 1 (excel) | **được, đủ**: công cụ có nhật ký, một giao dịch, chấm lại, FINAL nguyên | thêm `ghi_de` bắt buộc nhật ký; thêm công cụ chạy tay; thêm 2 bảng nhật ký (tạo khi sửa lần đầu) | QD |
| **G. F + chốt chặn mức DB** (`k1db_tg_sua`) | **7/10** | 2 (push báo sai · TRUOC-dung) | **0** | như F | thêm 3 trigger: mọi lệnh ghi sau dò không có giấy phép thì lỗi `FU539_CHOT_CHAN`; bộ nhập Excel gặp ngày đã dò khác nội dung thì **cả lô** bị bỏ | QD |
| Sửa riêng route (`logger` `main.py:6976/6984` · `inserted` `:6929` đếm theo lần ghi được) | — | — | — | — | route update hết 500; push báo đúng số ghi | QD riêng (đổi `main.py`) |

**Cách đếm ba cột an toàn / nhẹ / nặng:**

- Đếm trên **10 ca không phải ca sửa** ở mục 6: SQL-xl · SQL-ten · API-p-bidanh · API-p-chuan · API-u-bidanh · API-u0 · API-khoa · BAO-ham · TRUOC-dung · TRUOC-sai.
- Ca API-p-chuan ra «không sửa được» ở mọi bản, nên không vào cột nào. Vì vậy mỗi hàng cộng lại ra 9.
- Số đọc từ bảng tóm tắt của `thu_sua_co_chu_y_539_out.txt`.

² **hep_e2 chưa chạy riêng trên 17 ca của mục 6** (suy ra, không đo). hep_e2 chỉ khác K1-DB ở phần vá `scheduler.py`. Trong mục 6, K1 + K2 trùng gốc và K1 + K2 + K1-DB
trùng K1-DB ở cả 17 ca, tức phần vá scheduler không đổi ca nào trong đó. Riêng ứng viên ghép thì đã chạy trên 70 ca (mục 5.1).

**Em khuyên G, với lõi D** (bỏ khoá bộ nhớ, giữ E2 + soát cờ), kèm sửa riêng hai chỗ hỏng của route. Lý do:

- 0 ca nặng trên cả 17 + 70 ca.
- Hai đường SQL thẳng cũng bị chặn.
- Bản cào sai đầu tiên luôn **đính chính được**, có nhật ký và chấm lại.
- Gỡ về sạch.

Cái giá:

- Trước giờ dò, bản đến trước thắng. Bản đúng đến sau phải đi qua công cụ (TRUOC-dung).
- Bộ nhập Excel không chạy được trên ngày đã dò.
- `model_daily_eval` còn phải chấm lại tay khi sửa sau lượt đánh giá trong ngày.

Đây chỉ là khuyến nghị: **chưa cài**, chờ owner và mã QD.

## 10. Chưa kiểm được

- **Chạy thật trên máy chủ.** Mọi kết quả ở đây là bản chép. Chưa có lượt tự nhiên nào chạy qua đường sửa hay qua trigger.
- **70 ca của ứng viên G** có trigger thật chỉ chạy qua móc `init_db` trong bộ thử (mục 5.1). Chưa có phép nào chạy với trigger cài bằng công cụ trên DB đầy đủ 16.100 hàng.
- **Phạm vi của trigger với dữ liệu cũ:** trigger chỉ biết miền-ngày đã dò qua cờ `daily_stats`. Chưa đếm trên máy chủ bao nhiêu ngày cũ có cờ = 1. Ngày không có hàng
  `daily_stats` thì **không** được trigger bảo vệ.
- **Chấm lại `model_daily_eval`:** chưa có hàm theo ngày, chưa thử.
- **Tần suất gọi route thật trên máy chủ:** chưa đọc nhật ký nginx, nên chưa biết route `/api/update` nhánh đã có dữ liệu có bị gọi thật không. Hiện nó trả 500.
- **Ứng dụng cũng mở DB:** script đồng bộ chạy tiến trình riêng · `_rescrape_mn_now.py` · `scrape_date_range` gọi chốt ghi theo cách nào khi có trigger. Bộ thử chỉ phủ
  hàm, route và hai đường SQL.
- **Khoá DB lâu hơn 5 giây trên máy chủ thật** (tải thật, nhiều kết nối): mới thử khoá 8 và 16 giây trên bản chép.
- **Hiệu năng trigger trên bảng lớn:** chưa đo. Mỗi INSERT có thêm một truy vấn con vào `daily_stats`.

## 11. Tái lập · tệp · chỉ kho riêng

```bash
cd docs/phien_20261206/chi_thi_1712/fu539
python -B thu_bien_the_hep_539.py                              # 535 lượt ⇒ thu_bien_the_hep_539_out.txt/.json
python -B thu_bien_the_hep_539.py --chi TAY-a_MN,MP-C2c_MT --ban hep_dd,hep_e2,k1db     # chạy lại một phần, chỉ in màn hình
python -B thu_sua_co_chu_y_539.py                              # 136 lượt + 10 lượt gỡ về ⇒ thu_sua_co_chu_y_539_out.txt/.json
python -B thu_sua_co_chu_y_539.py --chi SUA-so-cc,API-u-bidanh,TRUOC-dung --ban goc,hep_dd,k1db_sua
python -B thu_ung_vien_539.py                                  # 2 ứng viên + mốc hep_e2 ⇒ thu_ung_vien_539_out.txt
```

| tệp | nội dung | công khai được? |
|---|---|---|
| `FU539_BIEN_THE_HEP_DUONG_SUA_20261217.md` | tệp này | có |
| `ban_va_sua_539.py` | chuỗi mã bản vá: hàm ghi có nhật ký · `sua_lottery_result` · `xoa_lottery_result` · công cụ · trigger | có |
| `thu_bien_the_hep_539.py` + `_out.txt` / `_out.json` | biến thể hẹp, 70 ca + hồi quy | có. Tệp này nhập bộ thử V11380, mà bộ thử đó vẫn chỉ ở kho riêng |
| `thu_sua_co_chu_y_539.py` + `_out.txt` / `_out.json` | SQL · API · ghi trước thắng · sửa · gỡ về | có |
| `thu_ung_vien_539.py` + `_out.txt` | hai ứng viên ghép trên 70 ca | có |
| `doc_may_chu_539_1712.py` | đọc máy chủ, chỉ đọc | **chỉ kho riêng** (mở kết nối tới máy chủ) |
| `doc_may_chu_539_1712_out.json` | kết quả đọc máy chủ | **chỉ kho riêng** (có tên một bảng giữ bản cũ, chứa chữ bị bộ lọc che) |
