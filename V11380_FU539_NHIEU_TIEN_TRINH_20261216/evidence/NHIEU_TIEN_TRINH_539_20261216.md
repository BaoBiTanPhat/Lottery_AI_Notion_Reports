# NHIEU_TIEN_TRINH_539 — Ghi đồng thời NHIỀU TIẾN TRÌNH · ghi tay · dừng giữa lúc ghi · DB bị khoá · đường API · thời điểm chốt; so K1 (khoá trong bộ nhớ) với K1-DB (khoá giao dịch DB) — cả ba miền (FU-539 · QD-105 mục 3)

**Ngày:** 16/12/2026 · **Nơi chạy:** máy dev, BẢN CHÉP (thư mục tạm) · **Tầng kết luận (RM-12):** `REPORT_PROVEN` trên bản chép —
**không** phải `RUNTIME_PROVEN`; **không cài gì**, không sửa tệp nào trong `web/backend` (soát sha trước/sau), không mở kết nối máy chủ, không gọi API AI,
không commit. Biên bản này **không hứa** tỉ lệ trúng tăng: các sửa lỗi ở đây chỉ giữ cho dữ liệu kết quả xổ và trạng thái chấm không bị ghi đè sai.

**Owner yêu cầu (QD-105 mục 3 — owner chuyển 16/12/2026 11:29:46, «xem và xử lý tiep dùm anh»):** «Tiếp tục kiểm FU-539 khi các tác vụ ghi đồng thời,
kể cả nhiều tiến trình và lỗi giữa chừng; trình phương án, bằng chứng và rollback. Không sửa ngược FINAL.» — kèm: «tác vụ chạy chậm, chạy tay, nhiều
tiến trình, lỗi giữa lúc ghi và thời điểm chốt. So sánh khóa dùng chung ở mức DB/giao dịch với cách đang đề xuất, rồi trình phiếu cài và gỡ về.» và
«không hứa rằng những sửa lỗi kỹ thuật này tự làm tỷ lệ dự đoán tăng».

**Tệp (cùng thư mục):** bộ thử `thu_nhieu_tien_trinh_539.py` · kết quả `thu_nhieu_tien_trinh_539_out.txt` (dòng thời gian từng ca mới, có pid) ·
`thu_nhieu_tien_trinh_539_out.json` (sự kiện + ảnh chụp ca mới; ca cũ chỉ giữ kết luận) · phép đo thời gian ghi `do_thoi_gian_ghi_539.py` →
`do_thoi_gian_ghi_539_out.json` · bộ đếm lại số của biên bản này `tong_hop_539.py` (chỉ đọc `_out.json`). Lệnh tái lập (RM-11):

```
python -B thu_nhieu_tien_trinh_539.py                 # toàn bộ (313 lượt) ⇒ ghi _out.txt + _out.json
python -B thu_nhieu_tien_trinh_539.py --chi MP-C2b_MB  # một hay vài ca, chỉ in màn hình (mọi bản mã)
python -B do_thoi_gian_ghi_539.py                     # đo thời gian một lần ghi, mã gốc vs K1-DB
python -B tong_hop_539.py                             # in lại mọi bảng số của biên bản này từ _out.json
```

> **Tên gọi.** **K1** = bản vá E1+E2 của `DONG_THOI_539_20261215.md` (V11371) — sổ theo dõi và báo cáo V11371 → V11378 gọi bản này là **«K1 + K2»** (đổi tên để khỏi trùng E2 = cảnh báo ngày Tết MB; ghi chú agent chính 16/12): khoá miền **trong bộ nhớ** (`threading.Lock`) dùng chung giữa job cào
> chính và lượt bổ sung đài thiếu + lượt bổ sung soát lại cờ `{miền}_verified` trước ghi / trước dò + bật `{miền}_updated` khi dò. **K1-DB** = phương án
> MỚI của biên bản này: khoá ở mức **giao dịch DB** đặt ngay tại chốt ghi duy nhất `database.save_lottery_result`. **k1db_t** = K1-DB **thiếu** một dòng
> sửa ở `scheduler.py:1604` (chỉ chạy 3 ca, để chứng minh dòng đó cần).

---

## 1. Cách dựng — để biết phép thử đo được gì

| thành phần | dựng thế nào |
|---|---|
| dùng lại | `../thu_dong_thoi_539.py` (V11371: 35 ca, phép G1–G13 + phép riêng, bản vá K1) và `../thu_bo_sung_dai.py` (V11364: dựng cây mã, ghi an toàn, 15 ca hồi quy). Thân tiến trình con `con()` **chép** từ V11371 rồi sửa đúng 17 chỗ, mỗi chỗ mang dấu `[ĐỔI]` trong mã |
| mã chạy | chép `web/backend` vào thư mục tạm, 9 cây (2 cây mỗi bản mã chính + 1 cây `k1db_t`); **gọi đúng hàm thật**: `_sync_auto_update(miền)` (job cào chính) · `_run_bo_sung_dai_job(phạm vi, lượt)` (lượt bổ sung đài thiếu) · `database.save_lottery_result` (ghi tay từ tiến trình khác) |
| nhiều tiến trình | **tiến trình thật** (`subprocess`), không phải luồng: tiến trình chính dựng DB + dòng mồi + chạy các bước + phép kiểm; tiến trình 2 chạy **đúng một** hàm thật được đánh dấu (lượt bổ sung hoặc job cào chính). Hai tiến trình chờ nhau qua **tệp hiệu** trong thư mục tạm của lượt (trần chờ 25 s); tiến trình 2 ghi sự kiện ra tệp **từng dòng** nên vẫn còn khi bị giết |
| đồng hồ | sự kiện đóng dấu **đồng hồ thật** (lưu trước khi giả giờ VN) + pid + tên luồng ⇒ gộp sự kiện hai tiến trình đúng thứ tự |
| ghi tay | tiến trình «tay» gọi `save_lottery_result` thật của cây thử (như `_rescrape_mn_now.py` / `scraper.py` chạy dòng lệnh), hoặc **giữ khoá DB** (`BEGIN EXCLUSIVE` 8 giây — dài hơn 5 giây chờ mặc định của `sqlite3.connect`), hoặc chạy **đoạn ghi tương đương** của `POST /api/update/{miền}` (`main.py:6960-6983` nhánh có sẵn · `main.py:7077` nhánh DB trống) và `POST /api/sync/push` (`main.py:6917-6928`) — **chép logic, không dựng máy phục vụ** |
| dừng giữa lúc ghi | lớp bọc kết nối sqlite3 gọi `os._exit(137)` **giữa INSERT và COMMIT** (lệnh COMMIT của lần ghi thứ k) hoặc **giữa hai đài** (sau COMMIT đài 1, trước INSERT đài 2). Sau đó tiến trình chính chạy `PRAGMA integrity_check` và chụp DB |
| dữ liệu | DB rỗng theo **lược đồ production** (đọc lược đồ từ `data/lottery_ai.db`, chỉ đọc) ở chế độ **WAL** (như bản DB local đồng bộ từ máy chủ; bộ thử V11371 chạy chế độ nhật ký mặc định); nguồn giả = bộ đọc thật trên trang thật đã lưu ngày 2026-12-12 (thứ Bảy: MN 4 đài · MT 3 · MB 1); bản «khác nội dung» = sửa **một ô** |
| chấm | `verify_prediction` / `verify_final_bundle` **thật**, bọc ghi sổ. Gieo mỗi miền 4 dòng `predictions` + 1 `final_bundles`; `thu_A_duoi_ban_P` trúng chỉ khi DB mang bản P, `thu_B_duoi_ban_XB` trúng chỉ khi DB mang bản XB ⇒ chấm theo bản sai là lộ |
| cô lập | khoá mạng (vá `socket`, mọi tiến trình) · hàm dự đoán / chuỗi AI thay bằng hàm ghi sổ (gọi tới là lộ) |
| dọn | thư mục tạm `thu539mp_*` xoá sau khi chạy — đã xoá **9/9** cây (dòng «thư mục tạm đã xoá: 9/9» trong `_out.txt`) + 2/2 cây của phép đo thời gian; soát thư mục tạm của máy sau khi chạy: không còn thư mục `thu539*` |

### Bản mã

| bản | nội dung (chỉ áp trong thư mục tạm) |
|---|---|
| `goc` | = kho (`scheduler.py` sha `42624287ff805250` · `database.py` sha `2279b9a538d4c51f`; bản K1 `scheduler.py` `f4fd886d249ce5b6` = bản vá V11371; bản K1-DB `database.py` `c0e862ba75d023e3`) |
| `k1` | 7 chỗ vá `CHO_VA` của V11371 vào `scheduler.py` |
| `k1db` | thay thân `database.save_lottery_result`: `BEGIN IMMEDIATE` (giữ quyền ghi cả tệp DB — mọi luồng, mọi tiến trình) ⇒ đọc lại hàng (ngày, miền, đài sau quy chuẩn tên) **và** cờ `{miền}_verified` **trong cùng giao dịch** ⇒ đã có hàng hoặc miền đã dò thì **không ghi**, `ROLLBACK`, trả `False` (trừ khi gọi với `ghi_de=True`); ghi được thì `COMMIT`, trả `True`. Thêm một dòng ở `scheduler.py:1604`: `existing = results` → `existing = get_lottery_results(today, region) or results` (nhánh cào lần đầu chấm theo nội dung **đang nằm trong DB**, không theo bản vừa cào) |
| `k1k1db` | cả hai |
| `k1db_t` | `k1db` **bỏ** dòng sửa `scheduler.py:1604` — chỉ chạy `C2b_MB`, `MP-C2b_MB`, `TAY-a_MB` |

### 35 ca mới (QD-105) — mỗi miền một bộ, MB không có ca cần hai đài thiếu

| nhóm | ca | dựng gì | ứng với yêu cầu |
|---|---|---|---|
| MP | `MP-C2b_*` | như `C2b` V11371 nhưng lượt bổ sung chạy ở **tiến trình 2**: lượt bổ sung ghi + dò TRƯỚC; job cào chính (tiến trình 1) đã đọc DB lúc thiếu, ghi SAU | nhiều tiến trình · tác vụ chạy chậm |
| MP | `MP-C2c_*` | như `C2c`: khe «đọc lại DB → ghi» của lượt bổ sung (tiến trình 2); job cào chính ghi + dò đúng trong khe | nhiều tiến trình |
| TAYa | `TAY-a_*` | job cào chính đang cào; tiến trình khác gọi `save_lottery_result` thật ghi đài thiếu bản khác một ô **trước khi dò**; job cào chính ghi sau | chạy tay · trước dò |
| TAYb | `TAY-b_*` | lượt bổ sung điền + dò; 19:20 tiến trình khác ghi đài đó bản khác một ô **sau khi dò** | chạy tay · thời điểm chốt |
| KILL | `KILL-a_*` | lượt bổ sung ở tiến trình 2 bị giết **giữa INSERT và COMMIT** (MN/MT lần ghi 2, MB lần ghi 1); 19:40 (tiến trình 1) điền nốt + dò | lỗi giữa lúc ghi |
| KILL | `KILL-b_MN/MT` | lượt bổ sung ở tiến trình 2 bị giết **giữa hai đài** | lỗi giữa lúc ghi |
| KILL | `KILL-A_*` | job cào chính ở tiến trình 2, DB trống, bị giết giữa INSERT và COMMIT (MN/MT lần ghi 3, MB lần ghi 1); 19:40 điền nốt + dò, không còn cờ «job cào chính đang chạy» kẹt | lỗi giữa lúc ghi |
| LOCK | `LOCK-B_*` · `LOCK-A_*` | đúng lúc lượt bổ sung / job cào chính định ghi, tiến trình khác giữ `BEGIN EXCLUSIVE` 8 giây; 19:40 điền nốt + dò | DB bị khoá |
| APIsau | `API-u_*` · `API-p_*` | sau khi dò, chạy tay `POST /api/update/{miền}` / `POST /api/sync/push` với đài thiếu dưới **bí danh** (`HCM` · `DNO` · `NĐ` — `station_identity` quy về `TP. HCM` · `Đắk Nông` · `Nam Định`) bản khác một ô | chạy tay · thời điểm chốt |
| APIdt | `API-u0_*` | `POST /api/update/{miền}` đọc DB lúc thiếu, lượt bổ sung điền + dò, đường API ghi theo lần đọc cũ (MB: DB trống ⇒ nhánh ghi mọi đài `main.py:7077`) | chạy tay · đồng thời |

### Phép so mỗi ca (không đếm dòng suông)

Giữ nguyên G1–G13 của V11371 (bảng ở `DONG_THOI_539_20261215.md` mục 1) và thêm:

| mã | so gì | mức |
|---|---|---|
| **F1** | **KHÔNG SỬA NGƯỢC FINAL**: trạng thái chấm (`predictions` + `final_bundles`) chụp **ngay lúc cờ `_verified` bật lần đầu** = trạng thái chấm cuối | NẶNG |
| DUNG | điều kiện định dựng có xảy ra thật (hai pid khác nhau · tiến trình bị giết mã 137 · khoá thật làm lần ghi văng `database is locked` · thứ tự chồng đúng). Trượt ⇒ ca ghi `KHONG_DUNG_DUOC`, **không** tính an toàn | — |
| S1–S5 (KILL · LOCK) | `integrity_check = ok` · đúng số lần ghi đã COMMIT nằm trong DB, không hàng dở, không chấm · 19:40 điền đủ và chấm **đúng một lần** · đài đã COMMIT không bị ghi lại · (KILL-A) 19:40 không bị cờ chết chặn · (LOCK) lỗi khoá được ghi nhật ký | NẶNG (S5 LOCK nhẹ) |
| S1 (TAYa) | bản ghi tay đã nằm trong DB trước khi dò không bị job cào chính ghi đè lặng lẽ | nhẹ |

Kết luận ca: trượt phép NẶNG ⇒ `RUI_RO — mức NẶNG`; chỉ trượt phép nhẹ ⇒ `RUI_RO — mức NHẸ`; đạt hết ⇒ `AN_TOAN`.

---

## 2. Kết quả — 70 ca × 4 bản mã + 3 ca `k1db_t` + 15 ca hồi quy × 2

**Chạy:** 313 lượt, mỗi lượt một tiến trình con trên cây mã riêng (thêm tiến trình 2 ở ca nhiều tiến trình), 787 giây, thoát 0; kho `web/backend` không đổi (sha `scheduler.py` · `database.py` · `scraper.py` · `main.py` trước = sau). Chạy toàn bộ **hai lần** (lần 1 vấp ở bước ghi `_out.json` sau khi đã chạy xong; sửa rồi chạy lại) — bảng tóm tắt hai lần **giống hệt nhau**. Mọi số dưới đây in lại được bằng `python -B tong_hop_539.py` (chỉ đọc `_out.json`). Lý do trượt đầy đủ từng
phép + dòng thời gian (ms thật, pid) từng ca mới: `thu_nhieu_tien_trinh_539_out.txt`.

### 2.1 Đếm theo nhóm × bản mã

| nhóm | bản mã | AN_TOAN | RUI_RO (trong đó NẶNG) | KHONG_DUNG_DUOC | tổng |
|---|---|---|---|---|---|
| 35 ca cũ V11371 | `goc` | 17 | 18 (6) | 0 | 35 |
| | `k1` | 35 | 0 | 0 | 35 |
| | `k1db` | 17 | 18 (**0**) | 0 | 35 |
| | `k1k1db` | **35** | 0 | 0 | 35 |
| | `k1db_t` | 0 | 1 (1) | 0 | 1 |
| 35 ca mới QD-105 | `goc` | 10 | 25 (18) | 0 | 35 |
| | `k1` | 14 | 21 (**18**) | 0 | 35 |
| | `k1db` | 20 | 15 (**0**) | 0 | 35 |
| | `k1k1db` | **27** | 8 (0) | 0 | 35 |
| | `k1db_t` | 0 | 2 (2) | 0 | 2 |

Hồi quy 15 ca `thu_bo_sung_dai.py`: **`k1db` 15/15 · `k1k1db` 15/15**. Không ca nào `KHONG_DUNG_DUOC` — mọi thứ tự chồng / tiến trình bị giết /
khoá thật định dựng đều xảy ra (phép `DUNG` đạt cả 280 lượt chính + 3 lượt `k1db_t`).

**Tái lập V11371:** 35 ca cũ trên mã gốc ra **17 AN_TOAN · 18 RUI_RO, 6 NẶNG** — đúng như `DONG_THOI_539_20261215.md` mục 2 (R1 `C2b_MN/MT` · R2
`C2b_MB` · R3 `C2c_*`), dù DB nay chạy chế độ WAL. K1 vẫn 35/35.

### 2.2 Ca mới — mã phép trượt theo bản mã (giống nhau ở cả ba miền trừ chỗ ghi riêng)

| ca | miền | `goc` | `k1` | `k1db` | `k1k1db` |
|---|---|---|---|---|---|
| `MP-C2b` | MN · MT | NẶNG G4a G4b G8 **F1** | NẶNG G4a G4b G8 **F1** | nhẹ G8 | nhẹ G8 |
| `MP-C2b` | MB | NẶNG G4a G4b G5a G8 **F1** | NẶNG G4a G4b G5a G8 **F1** | nhẹ G8 | nhẹ G8 |
| `MP-C2c` | cả ba | NẶNG G4a G4b G5a G8 **F1** | NẶNG G4a G4b G5a G5b G7 G9 | nhẹ G8 | **AN_TOAN** |
| `TAY-a` | cả ba | nhẹ S1 | nhẹ S1 | AN_TOAN | AN_TOAN |
| `TAY-b` | cả ba | NẶNG G4a G4b G5a G5b G7 G9 | NẶNG G4a G4b G5a G5b G7 G9 | **AN_TOAN** | **AN_TOAN** |
| `KILL-a` | cả ba | AN_TOAN | AN_TOAN | AN_TOAN | AN_TOAN |
| `KILL-b` | MN · MT | AN_TOAN | AN_TOAN | AN_TOAN | AN_TOAN |
| `KILL-A` | MN · MT | nhẹ G13 | AN_TOAN | nhẹ G13 | AN_TOAN |
| `KILL-A` | MB | AN_TOAN | AN_TOAN | AN_TOAN | AN_TOAN |
| `LOCK-B` | cả ba | AN_TOAN | AN_TOAN | AN_TOAN | AN_TOAN |
| `LOCK-A` | MN · MT | nhẹ G13 | AN_TOAN | nhẹ G13 | AN_TOAN |
| `LOCK-A` | MB | AN_TOAN | AN_TOAN | AN_TOAN | AN_TOAN |
| `API-u` | cả ba | NẶNG G4a G4b G5a G5b G7 G8 G9 | NẶNG G4a G4b G5a G5b G7 G8 G9 | nhẹ G8 | nhẹ G8 |
| `API-p` | cả ba | NẶNG G4a G4b G5a G5b G7 G9 | NẶNG G4a G4b G5a G5b G7 G9 | **AN_TOAN** | **AN_TOAN** |
| `API-u0` | MN · MT | NẶNG G4a G4b G5a G5b G7 G8 G9 | NẶNG G4a G4b G5a G5b G7 G8 G9 | nhẹ G8 | nhẹ G8 |
| `API-u0` | MB | NẶNG G4a G4b G5a G5b G7 G9 | NẶNG G4a G4b G5a G5b G7 G9 | AN_TOAN | AN_TOAN |

`k1db_t` (thiếu dòng `scheduler.py:1604`): `C2b_MB` NẶNG G5b G7 G8 **F1** · `MP-C2b_MB` NẶNG G5b G7 G8 **F1** · `TAY-a_MB` NẶNG G5a G5b G7 — cả 3/3
trượt NẶNG, trong khi `k1db` (có dòng) không trượt phép NẶNG nào ở ba ca đó.

G9 (nhẹ) = lần chốt sổ cuối (bảng vốn chấm nháy đọc lại DB) chạy **trước** lần ghi cuối — trượt khi có lần ghi đến sau chốt sổ.

**Đọc F1 cùng G4a / G5 / G7.** F1 chỉ so **kết quả chấm** trước–sau; G4a so **dữ liệu** trước–sau; G5 / G7 so kết quả chấm với dữ liệu cuối. Ở `TAY-b`,
`API-u`, `API-p`, `API-u0` trên mã gốc, F1 **đạt** vì không ai chấm lại — nhưng hàng kết quả xổ đã bị thay **sau khi miền đã dò** (G4a trượt) nên kết
quả chấm đang lưu **không còn khớp** dữ liệu trong DB (G5 / G7 trượt). Đó vẫn là sửa ngược FINAL, ở tầng dữ liệu.

### 2.3 35 ca cũ — mã phép trượt

| bản mã | kết quả |
|---|---|
| `goc` | 17 AN_TOAN · NẶNG 6 (`C2b_MN/MT`: G4a G4b G8 F1 · `C2b_MB` + `C2c_*`: G4a G4b G5a G8 F1) · nhẹ 12 (G8: 6 · G4b+G8: 3 · G13: 3) |
| `k1` | 35 AN_TOAN |
| `k1db` | 17 AN_TOAN · **0 NẶNG** · nhẹ 18 (G8: 15 ca `C1a/C1b/C2a/C2b/C2c` × 3 miền · G13: 3 ca `C4_*`) |
| `k1k1db` | 35 AN_TOAN |

### 2.4 Thời gian một lần ghi (`do_thoi_gian_ghi_539_out.json` — máy dev, một lần đo, DB WAL)

| phép | `goc` trung vị · p95 · lớn nhất (ms) | `k1db` trung vị · p95 · lớn nhất (ms) |
|---|---|---|
| 200 lần ghi hàng mới, tuần tự | 22,8 · 27,2 · 102,3 (ghi, trả `None`) | 22,2 · 26,2 · 36,0 (ghi, trả `True`) |
| 200 lần ghi lại hàng đã có | 22,0 · 30,3 · 41,7 (ghi đè) | 11,5 · 29,4 · 42,0 (từ chối, trả `False`, không ghi) |
| 2 tiến trình cùng ghi, mỗi bên 100 hàng mới | 15,0 · 42,3 · 75,5 | 15,3 · 62,3 · **475,1** |

Không lần nào lỗi; cả hai bản kết thúc với đúng 200 hàng ở phép tuần tự.

### 2.5 DB bị khoá (nhóm LOCK)

Ở cả 12 lượt LOCK × 4 bản, lần ghi bị khoá văng `database is locked` sau **5,5–5,6 giây** (chờ mặc định 5 giây của `sqlite3.connect`), như nhau
giữa các bản: lượt bổ sung ghi nhật ký `[BO_SUNG_DAI_LOI]`, job cào chính văng ra ngoài (cảnh báo `SCHEDULER_CRASH`) và **bỏ dở các đài còn lại**; không
hàng dở; lượt 19:40 điền đủ và chấm đúng một lần. Không bản nào **thử lại** sau lỗi khoá.

---

## 3. Phát hiện chính

1. **K1 không phủ ghi từ tiến trình khác — K1-DB phủ.** Hai ca nhiều tiến trình (`MP-C2b`, `MP-C2c`) trượt NẶNG ở **6/6** lượt `k1`, `MP-C2b` trượt y
   hệt mã gốc (khoá `threading.Lock` của tiến trình 1 không thấy tiến trình 2). Ở `MP-C2c`, K1 còn tạo một dạng sai khác: lượt bổ sung (tiến trình 2)
   soát cờ rồi **bỏ chấm lại** nhưng **vẫn ghi đè** — vì khe nằm giữa lần đọc lại DB (`scheduler.py:2823`) và lần ghi (`:2828`), **sau** chỗ K1 soát cờ —
   nên kết quả chấm cuối không khớp dữ liệu (G5a G5b G7) và lần chốt sổ chạy trước lần ghi cuối (G9). Nhật ký K1 không có dòng `[FU539_KHOA_MIEN]` nào ở 6 lượt MP của `k1`: job cào chính không hề phải chờ khoá. `k1db` và `k1k1db`: **0 NẶNG** ở cả hai ca.
2. **Ghi tay và đường API sau khi miền đã dò (thời điểm chốt) đổi dữ liệu FINAL trên mã gốc và K1** — 12/12 lượt `TAY-b` · `API-u` · `API-p` · `API-u0`
   mỗi bản trượt G4a (dữ liệu sau dò bị thay) + G5 / G7 (chấm đang lưu không còn khớp dữ liệu). Cơ chế: `save_lottery_result` là `INSERT OR REPLACE`
   không soát L1; hai route so **tên thô** nên bí danh `HCM` / `DNO` / `NĐ` lọt qua rồi bị quy chuẩn tên và **ghi đè** hàng đã có. K1-DB từ chối
   (`da_co_hang` / `mien_da_do`) ⇒ `TAY-b` và `API-p` AN_TOAN; `API-u` / `API-u0` còn G8 nhẹ vì route **vẫn tự chấm lại** sau khi lần ghi bị từ chối.
3. **Dừng giữa lúc ghi: cả bốn bản an toàn.** 8 ca KILL × 4 bản: `integrity_check = ok`, đúng số lần ghi đã COMMIT nằm trong DB, **không hàng dở**,
   không chấm khi thiếu, lượt 19:40 điền đủ và chấm đúng một lần, đài đã COMMIT không bị ghi lại (S1–S4 đạt 32/32). Lỗi duy nhất là nhẹ: job cào chính
   chết trước khi bật cờ ⇒ `{miền}_updated` đứng 0 (`KILL-A_MN/MT`, G13) — E2 của K1 sửa, K1-DB không sửa.
4. **Dòng sửa `scheduler.py:1604` là bắt buộc nếu cài K1-DB.** Thiếu nó (`k1db_t`), K1-DB từ chối ghi nhưng nhánh cào lần đầu vẫn **chấm theo bản vừa cào**
   (`existing = results`) ⇒ chấm sai dữ liệu đang nằm trong DB: 3/3 ca trượt NẶNG, có F1.
5. **K1-DB đổi luật ghi từ «người ghi sau thắng» sang «người ghi trước thắng».** `TAY-a`: mã gốc / K1 để job cào chính ghi đè lặng lẽ bản ghi tay
   (S1 nhẹ); K1-DB giữ bản ghi trước. Không bản nào biết bản nào đúng — điều K1-DB bảo đảm là **dữ liệu không đổi sau khi dò và chấm luôn khớp dữ
   liệu**. Hệ quả: hàng ghi trước mà sai thì nằm lại cho tới khi có lần sửa có chủ ý (`ghi_de=True`).
6. **Chi phí thời gian không đáng kể.** Một lần ghi hàng mới ~22 ms ở cả hai bản; từ chối hàng đã có nhanh hơn ghi đè (không ghi); hai tiến trình tranh
   nhau làm lần chờ lâu nhất của K1-DB lên 0,48 giây (một lần đo, máy dev) — xa trần 5 giây. K1 thì ngược lại: job cào chính có thể **đợi cả một lượt bổ sung** (trần 120 giây).

---

## 4. Kiểm kê đường ghi `lottery_results` (RM-10 — quét `save_lottery_result(` và `INTO/UPDATE lottery_results` trên kho, 16/12)

| # | chỗ | đường | chạy ở đâu | ghi kiểu gì (mã gốc) | K1 phủ? | K1-DB phủ? |
|---|---|---|---|---|---|---|
| 1 | `scheduler.py:1478` | `_run_auto_update` nhánh V5.3 (DB đã có đài, miền chưa dò) | trong dịch vụ: job theo lịch · `run_now` (`scheduler.py:10018`) · lượt đuổi kịp lúc khởi động (`scheduler.py:8448`) | chỉ đài **tên thô** chưa có + đủ thẻ giải; rồi chấm lại `force_reverify=True` | có — cùng tiến trình | có |
| 2 | `scheduler.py:1585` | `_run_auto_update` nhánh cào lần đầu (DB trống lúc đọc) | trong dịch vụ (như trên) | mọi đài đủ thẻ giải, `INSERT OR REPLACE`; `existing = results` (`:1604`) rồi chấm theo **bản vừa cào** | có — cùng tiến trình, và chỉ khi phải chờ khoá mới soát lại cờ | có — **cần** dòng sửa `:1604` |
| 3 | `scheduler.py:2828` | `_bo_sung_dai_thieu` (35 phút sau giờ cào · 19:40 · 04:40) | trong dịch vụ | chỉ đài chưa có sau khi đọc lại DB (`:2823`) — còn khe đọc→ghi | có — khoá + soát lại cờ trước ghi / trước dò | có — khe đóng trong giao dịch |
| 4 | `scheduler.py:1296` | `_delayed_rescrape_job` (H2 đã nghỉ, không có lịch — chỉ gọi tay) | trong dịch vụ nếu gọi | chỉ đài tên thô chưa có; chấm lại `force_reverify=True` | không | có |
| 5 | `main.py:6925` | `POST /api/sync/push` | trong dịch vụ (route, cần đăng nhập) | đài **tên thô** chưa có — **không soát L1**, không chấm | không | có |
| 6 | `main.py:6972` | `POST /api/update/{miền}` nhánh DB đã có | trong dịch vụ | đài tên thô chưa có — **không soát L1**; rồi chấm lại (không `force`) | không | có (phần ghi); lần chấm lại vẫn chạy |
| 7 | `main.py:7077` | `POST /api/update/{miền}` nhánh DB trống | trong dịch vụ | mọi đài `INSERT OR REPLACE`, bật `_updated`, chấm theo **bản cào** nếu còn `PENDING` | không | có (phần ghi) |
| 8 | `scraper.py:1309` | `scrape_date_range` (nạp bù ngày cũ, dòng lệnh) | **tiến trình riêng** | `INSERT OR REPLACE` mọi đài cào được | không | có — **đổi hành vi**: nạp bù thành «chỉ thêm», không còn sửa hàng đã có |
| 9 | `_rescrape_mn_now.py:67` | cào lại MN (dòng lệnh) | **tiến trình riêng** | đài tên thô chưa có | không | có |
| 10 | `_sync_today_vps.py:52` · `_sync_db_to_vps.py:58` | script đồng bộ | **tiến trình riêng** | đài tên thô chưa có (đọc mã) | không | có |
| 11 | `_test_learning.py:132` | thử | tiến trình riêng | — | — | — |
| — | **ghi thẳng SQL, không qua chốt** | `excel_importer.py:158` `INSERT OR IGNORE` (không thấy nơi gọi trong kho) · `_v10810_repair_stations.py:109` `UPDATE … SET station` (công cụ sửa tên một lần) · các tệp thử ghi DB tạm / bộ nhớ (`_v11037_thu_cong` · `_v11089_cham_lane_tb` · `_v11178_thu_v12` · `_v11180_thu_w` · `_v20261215_lam_sach_db` · `sandbox_replay_lab`) | tiến trình riêng | `INSERT OR IGNORE` không ghi đè; `UPDATE` đổi tên đài | không | **không** |

**Bẫy bí danh (đường 1 khi miền chưa dò · 4 · 5 · 6 · 9 · 10):** các đường này so **tên thô** với tên trong DB; `database.save_lottery_result` lại **quy chuẩn tên** trước khi
`INSERT OR REPLACE` (`database.py:2352-2377`). Nguồn trả `HCM` / `DNO` / `NĐ` ⇒ đường gọi tưởng «đài mới» ⇒ hàm ghi quy về `TP. HCM` / `Đắk Nông` /
`Nam Định` và **ghi đè hàng đã có — kể cả sau khi miền đã dò**. Docstring `database.py` ghi nhận các bộ cào từng trả mã ngắn 25/06–07/07/2026.

---

## 5. So K1 với K1-DB

| tiêu chí | K1 — khoá miền trong bộ nhớ (+ E2) | K1-DB — khoá giao dịch DB ở chốt ghi |
|---|---|---|
| khoá ở đâu | `threading.Lock` theo miền trong `scheduler.py` — chỉ sống trong **một** tiến trình | `BEGIN IMMEDIATE` trên tệp DB — SQLite giữ quyền ghi cho **mọi** kết nối: mọi luồng, mọi tiến trình |
| phủ đường ghi nào (mục 4) | đường 1–3, khi chạy **cùng tiến trình** dịch vụ. Lượt bổ sung soát lại cờ `_verified` trong DB trước ghi / trước dò — phần này có tác dụng qua tiến trình nhưng còn khe giữa lúc soát và lúc ghi. Job cào chính **chỉ soát lại cờ khi phải chờ khoá** | đường 1–10 (mọi nơi gọi `save_lottery_result`, trong dịch vụ hay tiến trình riêng). **Không** phủ ghi thẳng SQL (`excel_importer.py:158`, `_v10810_repair_stations.py:109`) |
| tiến trình chết giữa chừng | khoá chết theo tiến trình, không kẹt — nhưng tiến trình khác vốn không thấy khoá | SQLite tự bỏ giao dịch dở: không hàng dở, không khoá kẹt. Nhóm KILL: S1–S4 đạt ở 32/32 lượt (8 ca × 4 bản) — `integrity_check = ok`, không hàng dở, 19:40 điền và chấm đúng một lần. Mã gốc vốn đã an toàn ở điểm này nhờ mỗi đài là một giao dịch riêng |
| DB bị khoá quá 5 giây | như mã gốc: lần ghi văng `database is locked` sau ~5 giây | như mã gốc (chờ ở `BEGIN IMMEDIATE` thay vì ở `INSERT`), cùng trần 5 giây. Nhóm LOCK: chờ 5,5–5,6 giây rồi văng ở cả 4 bản; không hàng dở; 19:40 điền + chấm một lần |
| thời gian chờ | job cào chính chờ **cả lượt bổ sung** (cào mạng + ghi + dò), trần `_FU539_CHO_KHOA_GIAY = 120` giây; lượt bổ sung gặp khoá thì bỏ lượt ngay | khoá chỉ giữ trong 2 câu đọc + 1 câu ghi + COMMIT của **một đài**. Đo (máy dev): ghi hàng mới trung vị 22,2 ms (gốc 22,8); từ chối hàng đã có 11,5 ms; hai tiến trình tranh nhau p95 62,3 ms, lâu nhất 475 ms (gốc 42,3 / 75,5 ms), 0 lỗi |
| độ rộng thay đổi | 7 chỗ vá trong `scheduler.py` | thay thân 1 hàm trong `database.py` + 1 dòng `scheduler.py:1604` |
| đổi hành vi | job cào chính có thể đợi tới 120 giây; lượt bổ sung có thể bỏ lượt (`[BO_SUNG_DAI_SKIP]`) | **mọi** nơi gọi `save_lottery_result` thành «chỉ thêm»: hàng đã có hoặc miền đã dò ⇒ không ghi. Nạp bù / sửa tay bằng `scrape_date_range` hay script đồng bộ **không còn ghi đè được**; muốn sửa có chủ ý phải gọi `ghi_de=True` (hiện không nơi nào gọi). Mã hiện tại **không** có đường tự động nào dựa vào ghi đè để nâng hàng thiếu thẻ giải (`scheduler.py:1565-1566` ghi rõ «ghi rồi thì … không bao giờ sửa được»), nên phép từ chối «đã có hàng» không làm mất đường tự sửa nào |
| rủi ro riêng | (a) chỉ đúng khi dịch vụ chạy **đúng một** tiến trình (V11373 đo hôm nay là một) — thêm worker hoặc chạy job từ dòng lệnh là mất tác dụng; (b) không phủ đường API, dòng lệnh, script đồng bộ; (c) khe «đọc lại DB → ghi» của lượt bổ sung (`scheduler.py:2823` → `:2828`) vẫn mở với tiến trình khác — `MP-C2c` trượt NẶNG dưới K1 | (a) nơi gọi **bỏ qua** giá trị trả về: lượt bổ sung vẫn ghi «đã thêm» (`scheduler.py:2830-2831`), `/api/update` vẫn báo thành công dù bị từ chối; (b) dòng báo từ chối dùng `print` — dịch vụ từng gặp stdout đóng (chú thích `scheduler.py:1596`), bản cài nên ghi qua nhật ký có bọc lỗi; (c) nhánh cào lần đầu vẫn gửi Excel **bản vừa cào** (`scheduler.py:1598`), không phải bản trong DB, khi có đài bị từ chối; (d) **chấm lại sau khi dò** (G8, nhẹ) không bị K1-DB chặn — nội dung không đổi nên kết quả chấm không đổi, nhưng vẫn là một lần chấm thừa |

---

## 6. Em khuyên (KHÔNG phải quyết định owner — cài cần mã QD)

1. **Em khuyên lấy K1-DB làm lớp chính** — thân hàm chốt ghi `database.save_lottery_result` (khoá giao dịch DB, đọc lại hàng + cờ `_verified`
   trong cùng giao dịch) **cùng** dòng sửa `scheduler.py:1604`. Lý do bằng số: K1-DB đưa mức NẶNG từ **6 → 0** ở 35 ca cũ và **18 → 0** ở 35 ca mới,
   gồm cả các đường K1 không với tới (tiến trình khác, ghi tay, hai route API); dừng giữa lúc ghi và DB bị khoá không tệ hơn mã gốc; thời gian ghi
   không đổi đáng kể.
2. **Đi kèm phần K1 đã thử cùng (K1 + K1-DB)** nếu owner muốn bỏ cả mức nhẹ: `k1k1db` đạt **35/35** ca cũ và **27/35** ca mới, 8 ca còn lại chỉ G8 nhẹ
   (job cào chính hoặc route `/api/update` chấm lại **cùng nội dung** sau khi miền đã dò — kết quả chấm không đổi). Phần K1 thêm E2 (bật `_updated`, bỏ
   G13) và soát cờ trước dò (bỏ G8 của lượt bổ sung). Cái giá: khoá bộ nhớ có thể bắt job cào chính đợi tới 120 giây.
3. **Biến thể hẹp hơn — CHƯA thử:** K1-DB + E2 + soát cờ trước dò, **bỏ** khoá bộ nhớ. Ở ca mới, `k1k1db` hơn `k1db` ở 7 ca: 3 ca `MP-C2c_*` nhờ
   soát cờ trước dò (khoá không thấy tiến trình 2 nên không phải nhờ khoá) và 4 ca `KILL-A_MN/MT` · `LOCK-A_MN/MT` nhờ E2. Ở 35 ca cũ (18 ca nhẹ của
   `k1db` → 0 ở `k1k1db`) chưa tách được phần nào do khoá, phần nào do soát cờ / E2. Nếu owner muốn thay đổi hẹp nhất, nên thử biến thể này trước khi cài.
4. **Ba sửa nhỏ nên đi cùng K1-DB khi cài** (chưa thử): (a) dòng báo từ chối ghi qua nhật ký có bọc lỗi, không dùng `print` trần; (b) nơi gọi đọc giá trị
   trả về — lượt bổ sung không ghi «đã thêm» khi bị từ chối (`scheduler.py:2830-2831`), `/api/update` và `/api/sync/push` trả «đã có, không ghi»;
   (c) sửa dữ liệu có chủ ý (`ghi_de=True`) chỉ qua một công cụ riêng, có ghi nhật ký và có mã QD — hiện không nơi nào gọi.
5. **G8 còn lại** (chấm lại sau khi dò ở job cào chính và route `/api/update`): muốn bỏ thì soát cờ `_verified` trước bước chấm của hai chỗ đó — việc
   riêng, chưa thử.
6. **Không hứa tỉ lệ trúng.** Các sửa này chỉ giữ dữ liệu kết quả xổ và trạng thái chấm không bị ghi đè sai sau khi đã chốt; chúng không đổi số dự đoán
   hay cách chọn số.

---

## 7. PHIẾU CÀI NHÁP — **NHÁP, chưa cài** (PRJ-INSTALL-CHECKLIST-001 · QD-097)

> Chỉ để owner xem trước. **Không cài** khi chưa có mã QD của owner cho phương án được chọn (đổi cơ chế ghi đang chạy). Khi cài thật, phiếu chính thức
> lưu ở `docs/phien_YYYYMMDD/<việc>/phieu_cai.md` của phiên cài và trích vào mục 6 «Cổng kiểm» của báo cáo công khai.

| # | mục | nội dung nháp |
|---|---|---|
| 1 | **Quyền** | Chỉ đổi mã phía máy chủ: thân `database.save_lottery_result` + 1 dòng `scheduler.py:1604` (+ phần K1 nếu owner chọn). Không thêm route, không đổi xác thực, không mở dữ liệu admin cho khách. Thay đổi **bớt** ghi (từ chối ghi đè), **không thêm lệnh ghi mới**; tham số `ghi_de` mặc định `False` và **không nơi gọi nào** truyền `True` trong bản cài |
| 2 | **Giờ cấm (QD-086 C7)** | Không cài 05:00–06:30 và 15:00–18:45 giờ VN; tránh phút :04–:06. Đây là đường ghi kết quả xổ nên còn tránh các lượt theo lịch: lượt bổ sung 17:05 · 18:05 · 19:05 · **19:40** · **04:40**. Khung nháp: **sau khi lượt 19:40 xong** (soát nhật ký `BO_SUNG_DAI`) và **trước 20:20** (để `docs/phien_20261204/du_phong_off/kiem_mde_truoc_cai.py` còn đúng — lượt đánh giá 18:45 ghi `model_daily_eval` kiểu REPLACE, băm 4 bảng báo lệch giả nếu không soát) |
| 3 | **Phép kiểm riêng từng thay đổi (RM-15)** | (a) thân hàm K1-DB: `python -B thu_nhieu_tien_trinh_539.py --chi TAY-b_MN,TAY-b_MT,TAY-b_MB,API-p_MN,API-p_MT,API-p_MB` — mã cũ phải ra `RUI_RO NẶNG`, mã mới `AN_TOAN`; nhóm `KILL-*` S1–S4 đạt; (b) dòng `scheduler.py:1604`: `--chi C2b_MB,MP-C2b_MB,TAY-a_MB` — `k1db_t` (thiếu dòng) phải trượt, `k1db` (có dòng) không trượt phép NẶNG; (c) 15 ca hồi quy `thu_bo_sung_dai.py` đạt trên mã mới; (d) `do_thoi_gian_ghi_539.py`: hàng đã có trả `False`, hàng mới trả `True` |
| 4 | **Điểm dừng** | Traceback trong nhật ký dịch vụ · PID không đổi sau khởi động lại · `/api/health` ≠ 200 hoặc route bất kỳ trả 500 · băm `lottery_results` đổi ngoài khung cào · dòng báo từ chối xuất hiện ở lượt mà miền **chưa** dò và đài **chưa** có (từ chối sai) · `database is locked` nhiều hơn trước cài · cờ `{miền}_verified` không bật sau lượt bổ sung đủ đài ⇒ **dừng và gỡ về ngay** |
| 5 | **Gỡ về** | Trước khi chép mã mới: giữ `database.py` + `scheduler.py` đang chạy làm **bản giữ trước cài** (kèm sha) trong thư mục phiên trên máy chủ. Trả lại = chép hai tệp đó về chỗ cũ + khởi động lại dịch vụ **`lottery`** + so PID trước/sau + `/api/health`. **Không đổi lược đồ DB** ⇒ gỡ về không đụng DB. Ước dưới 3 phút. Bộ cài đặt tên `cai_*.py` chạy `--cai` / `--go-ve` (khớp cổng giờ cấm `la_lenh_cai`) |
| 6 | **Kiểm sau cài (bản đang phục vụ)** | sha `database.py` / `scheduler.py` **trên máy chủ** = sha bản đã thử · PID mới · `/api/health` 200 · chép `web/backend` đang chạy + DB vào thư mục tạm trên máy chủ rồi gọi `save_lottery_result` **của chính mã đang chạy** lên bản chép: hàng đã có ⇒ `False`, hàng mới ⇒ `True`, băm DB thật không đổi · lượt tự nhiên kế tiếp (04:40, rồi 17:05 hôm sau): không Traceback, cờ `_verified` bật đúng một lần mỗi miền, không từ chối bất thường |

---

## 8. Phạm vi ĐÃ thử

- **313 lượt** trên bản chép: 35 ca mới + 35 ca V11371 × 4 bản mã (`goc` · `k1` · `k1db` · `k1k1db`) = 280 · 3 ca × `k1db_t` · 15 ca hồi quy
  `thu_bo_sung_dai.py` × (`k1db`, `k1k1db`) = 30. Cả ba miền, ngày 2026-12-12 (thứ Bảy).
- **Hai tiến trình thật** ở các nhóm MP · KILL · LOCK · TAY · API; tiến trình bị **giết thật** (`os._exit(137)`) giữa INSERT và COMMIT và giữa hai đài;
  khoá DB **thật** (`BEGIN EXCLUSIVE` ở tiến trình khác, 8 giây).
- **Thời điểm chốt:** ghi tay và hai đường API chạy **sau** khi cờ `_verified` đã bật (19:20), phép F1 chụp trạng thái chấm ngay lúc bật cờ.
- **Chạy chậm:** nguồn giả trễ thật (chờ mốc của luồng / tiến trình kia, trần 25 giây) để ép thứ tự chồng.
- **Đo thời gian ghi** mã gốc vs K1-DB (tuần tự + hai tiến trình tranh nhau).
- **Kiểm kê đường ghi** bằng quét mã (mục 4), không theo danh sách đoán (RM-10).
- **Không đổi kho:** sha `scheduler.py` · `database.py` · `scraper.py` · `main.py` trước = sau (dòng «sha mã kho» đầu `_out.txt`).

---

## 9. Phạm vi CHƯA thử (không được suy ra «an toàn» cho các ca này)

- **Không chạy trên máy chủ.** Đĩa, tải, số worker và giá trị chờ khoá thật chưa đo; thời gian ở mục 2 là **máy dev**.
- **Tần suất chồng thật** trên máy chủ chưa đo (cần đọc nhật ký `scheduler_logs` — nhớ cộng 7 giờ — tìm hai job ghi cùng miền trong vài giây).
- **Đường API** chạy bằng **đoạn chép logic** (`main.py:6917-6928`, `6960-6983`, `7077-7180`), không dựng máy phục vụ thật (xác thực, vòng sự kiện async,
  thân yêu cầu). Mã thật của route chưa được gọi.
- **Script đồng bộ, `_rescrape_mn_now.py`, `scrape_date_range`, `_delayed_rescrape_job`:** chỉ đọc mã; hành vi ghi của chúng được thử **gián tiếp** bằng
  lời gọi `save_lottery_result` thật từ tiến trình khác (nhóm TAY). Không chạy script thật (script đồng bộ tự mở kết nối máy chủ).
- **Ghi thẳng SQL không qua chốt** (`excel_importer.py:158`, `_v10810_repair_stations.py:109`): K1-DB **không phủ**; không thử.
- **Mất điện / hệ điều hành sập:** `os._exit` giữ được bộ đệm đĩa của hệ điều hành; mất điện thật phụ thuộc `PRAGMA synchronous` và đĩa máy chủ — chưa thử.
- **Hơn hai tiến trình ghi cùng lúc**, khoá giữ lâu hơn 5 giây lặp lại nhiều lần, và chính sách **thử lại** sau `database is locked` (cả mã gốc lẫn K1-DB
  đều không thử lại trong hàm ghi) — chưa thử.
- **`ghi_de=True`** — không nơi gọi nào dùng trong bản thử; đường sửa tay có chủ ý (nếu cần) chưa dựng.
- **Biến thể hẹp** K1-DB + E2 + soát cờ trước dò, **không** khoá bộ nhớ (mục 6.3) — chưa thử.
- **Ba sửa nhỏ đi kèm K1-DB** (nhật ký từ chối có bọc lỗi · nơi gọi đọc giá trị trả về · công cụ sửa có chủ ý) và **soát cờ trước bước chấm** của job cào
  chính và route `/api/update` (bỏ G8 còn lại) — chưa viết, chưa thử.
- **Job cào chính bỏ dở các đài còn lại khi gặp `database is locked`** (mục 2.5) — chỉ ghi nhận; chưa thử cách nào để nó ghi tiếp hay thử lại.
- **Lịch đặc biệt** (Tết MB, ngày nghỉ xổ, đổi số đài) — chưa thử trong bộ này.
- **K2 / K3 của V11371** ngoài phần K1-DB phủ — chưa thử riêng.
- **Tỉ lệ trúng:** không thuộc phạm vi; không có phép nào ở đây đo hay hứa tỉ lệ trúng.

---

## 10. Tầng kết luận

`REPORT_PROVEN` trên **bản chép** (máy dev, DB rỗng lược đồ production, nguồn giả từ trang thật đã lưu). Chưa `CODE_PUSHED` lên máy chủ, chưa `DEPLOYED`,
chưa `RUNTIME_PROVEN`. Mọi khuyến nghị ở mục 6 là **«em khuyên»** — **không phải quyết định owner**; đổi cơ chế ghi đang chạy cần **mã QD** của owner.
