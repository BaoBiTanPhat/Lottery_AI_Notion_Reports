# V11356 — Đêm 14→15/12: FU-501 chuẩn bị G6 cho lượt 01/01 — cổng nguồn rỗng vào hai script G6, /choi tách trước/sau 02/12, soát bundle, dòng cổng lợi thế; đã cài 01:39, số đã công bố không đổi

> Phiên: 15/12/2026 01:10 → 02:10 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** — sha ba tệp trên máy chủ = bản đã thử; kiểm sau cài 01:45 chạy đúng như cron ra `TONG_KET_V11212=XONG`. **Chưa RUNTIME_PROVEN:** lượt cron tự nhiên đầu tiên là 20:30 (tổng kết tháng) và 20:40 (kiểm nguồn năm) ngày 01/01/2027.

## 1. Tóm tắt

- **Việc:** FU-501 (mã đọc TK0201) — chuẩn bị bản tin G6 cho lượt 01/01, gồm bốn phần:
  - (a) tách /choi trước / từ 02/12, vì gói G4 (cài 02/12 07:22) đổi /choi sang khoá số chính thức cố định;
  - (b) dòng cổng lợi thế (ảnh 4 · F16);
  - (c) gộp FU-327 — cổng nguồn rỗng chạy **trước mọi số** ở cả hai script G6;
  - (d) gộp FU-478 — soát xem bundle G6 dùng có bị ghi lại sau lúc chốt không.
- **Kết quả:** đã cài 15/12 01:39 (ngoài khung cấm, phiếu 6 mục), kiểm sau cài 01:45 đạt. Dịch vụ không nạp hai script ⇒ không khởi động lại (PID giữ nguyên). Crontab không đổi. 4 bảng khoá: nội dung dòng cũ giữ nguyên.
- **Số đã công bố không đổi:**
  - mục [1]–[5] và [7] in **y hệt bản cũ từng chữ** (thử trên máy dev và trên dữ liệu thật ở máy chủ);
  - [6] chạy tới 01/12 ra đúng số lượt 01/12 (CHOI +8,4tr / kỳ vọng −24,7tr / z +0,43).
- **Bốn dòng «◆» mới** (DB máy chủ, chỉ đọc, dữ liệu tới 14/12). Tiền theo thước G6: giả định luôn đánh đủ 50 điểm/số/đài, **không phải sổ tiền thật**.

  | dòng | kết quả |
  |---|---|
  | cổng nguồn rỗng | ĐẠT — 15/15 nguồn sống (12/12 → 14/12) |
  | /choi tách 02/12 | trước 02/12: 399 miền-ngày, THẬT +8,4tr / kỳ vọng −24,7tr (z +0,43) · từ 02/12: 37 miền-ngày, THẬT +19,7tr / kỳ vọng −2,4tr (z +0,92) ⇒ n nhỏ, **chưa được phép kết luận** (RM-04) |
  | soát bundle | KHỚP 485 · LỆCH 0 · không có ảnh chụp 16 |
  | cổng lợi thế (14/12, cửa sổ 90 ngày) | ĐÓNG cả 3 miền |

- **Còn lại:** đọc lượt cron tự nhiên 01/01/2027 ⇒ FU-501 `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 02/01/2027.
- Không đổi số / prompt / roster / crontab.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 14/12 ~19:43 | *"Xem tiếp xử lý dùm anh"* (kèm tin tổng kết V11346 của agent dán lại) | YÊU_CẦU |

Không có câu nào khác của owner từ 19:43 tới lúc ghi báo cáo này.

**Căn cứ phạm vi:** QD-101 (owner 14/12 ~18:40), nguyên văn:
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- «CHƯA ĐƯỢC: đổi số / prompt / roster / cấu hình máy chủ nào nhân danh QD-101 — mọi mục «giữ hiện trạng» muốn đổi phải có mã QD mới; cài giao diện khi chưa có ảnh duyệt.»

**Vì sao bản này làm FU-501:** xếp theo hạn, ba mục trước đều đang chờ:
- FU-539 (16/12) — chờ phép kiểm tự nhiên sau 18:45 ngày 15/12;
- FU-496 (17/12) — 7 bộ ảnh chờ duyệt (V11354);
- FU-493 (19/12) — V11355, chờ anh chọn D1–D8.

Mục kế tiếp là **FU-501 (30/12) — bản này**. Hai script G6 là công cụ đo chạy bằng cron, không phải cấu hình máy chủ, nên nằm trong «chuẩn bị G6».

## 3. Đào bới / phát hiện

### 3.1 Hiện trạng trước khi sửa (15/12 01:25, chỉ đọc — `fu501/do_hien_trang_g6.py`)

- **Hai script G6** trên máy chủ trùng bản trong kho (so sha).
- **Tệp cổng nguồn rỗng `_v11033_cong_nguon_rong.py` không có trên máy chủ.** FU-327 nằm `READY_NOT_DEPLOYED` từ 08/08, rồi đóng «GỘP vào FU-501» ngày 13/12 — tức cổng chưa từng chạy ở đúng chỗ cần nó.
- **Nguồn dữ liệu:** kết quả xổ mới nhất là 14/12. Trong 35 ngày gần nhất mọi nguồn đều có, trừ khoá /choi MN các ngày thứ Bảy (14/11 · 21/11 · 28/11 · 05/12 · 12/12).
  - Đây là luật owner (V10781 E5: MN thứ Bảy không khoá /choi), không phải nguồn chết.
  - Vì vậy cổng đếm trên **3 ngày lịch**. Nếu chỉ đếm 1 ngày, cổng sẽ chặn giả mỗi khi ngày dữ liệu mới nhất là thứ Bảy.
- **Ảnh chụp lúc chốt so với bundle, theo tháng:** không tháng nào LỆCH.
- **Cổng lợi thế:** bảng `edge_gate_daily` có dòng ở cả 31 ngày gần nhất.

### 3.2 Vì sao phải tách ở 02/12

- **[6] cũ** so «số HIỂN THỊ (trong cửa sổ chọn)» với «THẬT (ngoài cửa sổ)». Phép so này đúng khi /choi còn chọn phương pháp theo tuần.
- **Từ G4** (02/12 07:22), /choi khoá số chính thức cố định: MN bạch thủ, MT/MB song thủ = lô 2 số của bundle; tiền tính theo nháy. Từ đó `net_long_m` không còn là số «trong cửa sổ chọn».
- Để [6] chạy qua 02/12 tức là gộp hai thứ khác nhau dưới một nhãn sai (PRJ-SELECTION-WINDOW-001 mục 3).
- **Cách sửa:** [6] dừng ở 01/12; [6b] in phần từ 02/12 với nhãn đúng; [3b] tách cùng thước của [3] theo ngày.

| miền | đoạn | ngày | vòng quay | THẬT | ngẫu nhiên kỳ vọng | ±1 độ lệch chuẩn | z |
|---|---|---|---|---|---|---|---|
| MN | trước 02/12 | 129 | 351tr | −17,8tr | −7,0tr | 40,8tr | −0,26 |
| MN | từ 02/12 | 11 | 30tr | +14,4tr | −0,6tr | 11,9tr | +1,26 |
| MT | trước 02/12 | 137 | 549tr | +53,7tr | −11,0tr | 50,9tr | +1,27 |
| MT | từ 02/12 | 13 | 58tr | +11,0tr | −1,2tr | 16,5tr | +0,74 |
| MB | trước 02/12 | 133 | 336tr | −27,4tr | −6,7tr | 39,8tr | −0,52 |
| MB | từ 02/12 | 13 | 35tr | −5,7tr | −0,7tr | 12,9tr | −0,39 |
| 3 miền | trước 02/12 | 399 | 1.236tr | +8,4tr | −24,7tr | 76,4tr | +0,43 |
| 3 miền | từ 02/12 | 37 | 122tr | +19,7tr | −2,4tr | 24,0tr | +0,92 |

> ⚠ **GHI CHÚ NHÃN (V11358, 15/12/2026 · QD-102 (f)):** cột «THẬT» trong bảng trên (và ở mục 1) là tiền **mô phỏng** theo kết quả đã ghi, tính bằng thước giả định 50 điểm/số/đài — không phải tiền chơi thật, không dùng làm cổng; `/pnl-tracker` là sổ anh tự nhập, không phải thước đo. Số không đổi; script G6 nay in nhãn «mô phỏng» (cài lại 15/12 03:07).

- **Cách đọc:** mọi hàng đều có |z| < 2, tức trong vùng may rủi. Đoạn từ 02/12 chỉ có 11–13 ngày mỗi miền ⇒ **chưa được phép kết luận** (RM-04).
- **Tự kiểm:** khoá /choi từ 02/12 trùng số chính thức của bundle — MN 11/11 · MT 13/13 · MB 13/13.

### 3.3 Soát bundle (FU-478) — cách đo và kết quả

**Cách đo:**
- `save_final_bundle` tăng `bundle_version` ở **mỗi lần ghi**; nhánh ghi đè giữ nguyên `created_at`.
- Ảnh chụp lúc chốt là job `t10_chot`: nó ghi «BT=xx (vN)» vào `scheduler_logs`. Cột giờ của bảng này lưu UTC ⇒ +7 giờ (§55).
- Cùng bạch thủ + cùng phiên bản với ảnh chụp ⇒ sau lúc chốt không có lần ghi nào.

> ⚠ **ĐÍNH CHÍNH RL-127 — «sau lúc chốt không có lần ghi nào» nói quá (V11358, 15/12/2026):** phép [8] chỉ so **hai trường** (bạch thủ · `bundle_version`) của dòng `final_bundles` G6 dùng với ảnh chụp `t10_chot` ⇒ KHỚP 485 · LỆCH 0 nghĩa là hai trường này lúc G6 đọc trùng lúc chốt; sau giờ xổ bước chấm (`database.py:4942`) vẫn ghi 5 cột trạng thái + `verified_at` + `updated_at` mà không tăng phiên bản, các trường số khác (lô 2 số, xiên …) chưa so, 16 lượt không có ảnh chụp (07–08/2026) không soát được ⇒ không nói được «bundle chưa từng đổi». Con số KHỚP 485 · LỆCH 0 · không ảnh chụp 16 giữ nguyên; chú giải [8] trong `_v11212_tong_ket.py` đã sửa và cài lại 15/12 03:07. Không quyết định nào của anh dựa trên câu này. kết quả cài G6 đổi nhãn 15/12 03:07 (báo cáo V11358) · sổ rút lại (kho riêng) RL-127.

| tháng | KHỚP | LỆCH | không có ảnh chụp |
|---|---|---|---|
| 07/2026 | 80 | 0 | 13 |
| 08/2026 | 90 | 0 | 3 |
| 09/2026 | 90 | 0 | 0 |
| 10/2026 | 93 | 0 | 0 |
| 11/2026 | 90 | 0 | 0 |
| 12/2026 (tới 14/12) | 42 | 0 | 0 |

16 miền-ngày không có ảnh chụp đều thuộc tháng 7–8: job bắt đầu ghi từ 05/07.

### 3.4 Cổng lợi thế (QD-013: hơn bừa ≥ 3 điểm **và** z ≥ 2)

| miền (cửa sổ 90 ngày tới 14/12) | hệ | bừa | z | trạng thái |
|---|---|---|---|---|
| MB | 29,67% | 23,81% | +1,31 | ĐÓNG |
| MN | 17,83% | 16,47% | +0,62 | ĐÓNG |
| MT | 16,74% | 16,61% | +0,05 | ĐÓNG |

- **Cố ý trích một cửa sổ (PRJ-SELECTION-WINDOW-001):** «hệ» ở bảng này là tỉ lệ bạch thủ (thước TW-001), và 90 ngày là cửa sổ **cố định** trong định nghĩa cổng QD-013 — không chọn để khớp kết quả. Bảng này **không phải tuyên bố hiệu quả**. Đủ bộ cửa sổ của thước bạch thủ (14 ngày · 30 ngày · 90 ngày · 180 ngày) ở V11084 / V11086 (`docs/SO_CUA_SO_CHON.json` TW-001) đổi dấu theo cửa sổ.
- G6 chỉ **đọc** bảng mà cron 19:00 ghi. Dòng mới nhất cũ hơn 1 ngày ⇒ script cảnh báo.
- Dòng «◆» luôn nhắc: «mở» do may là chuyện bình thường, không dùng để đặt tiền (QD-086 C9).

### 3.5 Quét ngược §60 (`fu501/quet_nguoc_g6.py`)

Tìm mọi tệp nhắc tới dấu đầu ra, tên log hay tên bản chép của G6, rồi phân loại **từng tệp** (không đếm chuỗi thô — RM-09). Kết quả: 31 tệp.

| loại | số tệp | xử lý |
|---|---|---|
| CODE_DA_SUA | 3 | hai script G6 + mục [7] đầu phiên |
| CODE_KHONG_DOI | 1 | `_v11213_crontab_g2.py` — chỉ chứa dòng cron, cron không đổi |
| CODE_LICH_SU | 6 | công cụ một lần, gắn đường dẫn hoặc số của lượt cũ |
| THU_CHAN_CHAY_LAI | 1 | bộ thử đầu phiên V11226 — chạy lại đạt 4/4 |
| TAI_LIEU_DA_BO_SUNG | 2 | PLAYBOOK (dòng 20:30 ghi người đọc kết quả là FU-477, mục đã đóng 07/12) · THIET_KE_HE_FINAL (tiêu chí «mỗi tháng») |
| TAI_LIEU_LICH_SU | 17 | báo cáo / sổ / bằng chứng của lượt cũ — giữ |
| SINH_TU_DONG | 1 | bản tin đầu phiên |

**Một chỗ suýt sót:** `_v11220_g6_doc.py` là công cụ chép log G6 của lượt 01/12, với đường dẫn tệp 20261201 viết cứng. Nó **không dùng lại được** cho 01/01 ⇒ bước đọc lượt 01/01 đã ghi vào mục FU-501.

### 3.6 Đo kèm, không ra kết luận

[6b] — /choi từ 02/12, lời/lỗ trung bình mỗi ngày:

| miền | ngày | dài hạn (`net_long_m` / n) | thật | thật ±1 SE |
|---|---|---|---|---|
| MN | 11 | −0,27tr | +1,31tr | ±1,08tr |
| MT | 13 | −0,06tr | +0,85tr | ±1,27tr |
| MB | 13 | −0,30tr | −0,44tr | ±0,99tr |

11–13 ngày mỗi miền ⇒ chưa được phép kết luận (RM-04). Bảng chỉ để lượt 01/01 có chỗ đối chiếu.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ thêm hàm mới, không sửa hàm cũ.** `_v11212_tong_ket` là thư viện của hơn 10 script khác (`T.cuoc` · `T.bundle` · `T.tai_ket_qua` · `T.khoa_choi`…). Sửa hàm cũ sẽ đổi số của những script đó.
- **Cổng chặn đứng trước, nguồn chết thì không in số tiền.** Số tính trên nguồn rỗng trông hoàn toàn bình thường (RM-13 · FU-327). Ca TK4 chứng minh điều này: xoá bundle MB trên bản chép, bản cũ vẫn in `XONG`, bản mới chặn.
- **Hai mức chặn tách riêng:**
  - `CHAN_NGUON_RONG` (thoát 1) — có nguồn 0 ngày;
  - `KHONG_DO_DUOC` (thoát 2) — kết quả xổ cũ hơn 2 ngày hoặc thiếu tệp cổng.

  Như vậy người đọc biết lỗi nằm ở nguồn hay ở máy đo.
- **Cửa sổ 3 ngày lịch:** vì MN thứ Bảy không khoá /choi (mục 3.1).
- **Không khởi động lại, không đổi crontab:** dịch vụ không import ba tệp (đã grep `main.py` · `scheduler.py` · `database.py` · `gpt_analyzer.py`). Log vẫn ghi nối `>>`, chỉ dòng cuối có thêm hai dấu mới.
- **Cài ngay trong đêm:** đã chạy khô sạch và không đổi số ⇒ không cần chờ sau 18:45. Cài ở khung gần nhất ngoài giờ cấm để lượt 01/01 chắc chắn chạy bản mới.

## 5. Đã làm gì

1. Đo hiện trạng (chỉ đọc) — mục 3.1.
2. Sửa `web/backend/_v11212_tong_ket.py`: thêm `dem_nguon` · `cong_g6` · `phan_3b_choi_cat` · `phan_6b_sau_cat` · `phan_8_soat_bundle` · `phan_9_cong_loi_the`; `main()` gọi cổng trước; [6] dừng 01/12; thêm cờ `--db` · `--thu-nguon-chet`.
3. Sửa `web/backend/_v11212_kiem_nguon_xo.py`: thêm `cong_nguon_xo` (3 miền); thêm cờ `--db` · `--den` · `--thu-nguon-chet` · `--chi-cong`. Phép thử / ngưỡng / họ K / phân loại không đổi.
4. Sửa `web/backend/_v10920_session_start.py` mục [7]: chỉ đọc lượt cuối của bản chép; in dòng «◆»; cảnh báo khi có dấu chặn hoặc thiếu `=XONG`.
5. Thử trên máy dev — `fu501/thu_chan_g6.py`, 17/17: DB mini dựng từ DB local; bản cũ lấy từ git.
6. Thử trên máy chủ — `fu501/chay_tren_may_chu_g6.py`, 6/6: chạy trong thư mục tạm, DB chỉ đọc; thư mục đã xoá.
7. Viết phiếu cài 6 mục `fu501/phieu_cai_g6_fu501.md` và bộ cài `fu501/cai_g6_fu501.py`. Kiểm trước cài 01:38 ⇒ cài 01:39 ⇒ kiểm sau cài 01:45.
8. Quét ngược §60 (mục 3.5) + thử chặn; bổ sung ghi chú vào `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` (dòng 20:30 / 20:40) và `docs/THIET_KE_HE_FINAL_20261130.md` (tiêu chí tháng).
9. Chạy lại bộ thử đầu phiên V11226 — 4/4.
10. Cập nhật sổ: FU-501 ⇒ `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 02/01/2027.

## 6. Cổng kiểm

**Phép thử và kiểm:**

| phép | kết quả |
|---|---|
| `thu_chan_g6.py` (máy dev) | `THU_CHAN_G6=DAT 17/17` — xem chi tiết dưới bảng |
| `chay_tren_may_chu_g6.py` | `MAY_CHU_G6=DAT 6/6` — M1–M2 bản cũ = bản mới trên dữ liệu thật (mục mới [0] · [3b] · [6b] · [8] · [9]) · M3 / M5 chặn · M4 cổng năm đạt · M6 thư mục tạm đã xoá |
| `cai_g6_fu501.py` kiểm trước cài (01:38) | `KIEM_TRUOC_G6_FU501=DAT` — sha bản đang phục vụ = bản cũ đã biết · giờ được cài |
| `cai_g6_fu501.py --cai` (01:39) | `CAI_G6_FU501=DAT` — 3 tệp đặt xong; chạy như cron ra `XONG` + 4 dòng «◆»; kiểm nguồn năm `--chi-cong` đạt 3/3; PID không đổi · health 200 · khách 401 · crontab không đổi · 4 bảng khoá: dòng cũ giữ nguyên |
| `cai_g6_fu501.py --sau-cai` (01:45) | `SAU_CAI_G6_FU501=DAT` — sha 3 tệp trên máy chủ = bản mới; chạy như cron ra `XONG` + 4 dòng «◆»; cổng năm đạt 3/3 |
| `quet_nguoc_g6.py` | `QUET_NGUOC_G6=DAT · 31 tệp, 0 chưa phân loại`; thử chặn: tệp lạ ⇒ thoát 1, xoá ⇒ thoát 0 |
| `thu_chan_dau_phien.py` (V11226) | `THU_CHAN_DAU_PHIEN_V11226=DAT` 4/4 |
| bốn mặt version · sổ · cổng báo cáo | ở `CONVERSATION_CONTEXT_V11356_20261215.md` |

**Chi tiết 17 ca của `thu_chan_g6.py`:**
- TK1–TK2: bản cũ = bản mới từng dòng ở mọi mục chung.
- TK3: cờ `--thu-nguon-chet` ⇒ thoát 1.
- TK4: xoá bundle MB trên bản chép ⇒ bản cũ in `XONG`, bản mới chặn `bundle:MB`.
- TK5: xoá kết quả xổ MT ⇒ bản cũ in `XONG`, bản mới chặn.
- TK6: dữ liệu cũ ⇒ bản cũ in `XONG`, bản mới thoát 2.
- TK7: thiếu tệp cổng ⇒ thoát 2.
- TK8: in đủ 4 dòng «◆».
- XO1: kiểm nguồn năm 65 dòng, 0 dòng khác.
- XO2–XO5: cổng kiểm nguồn năm.
- SS1–SS4: bản tin đầu phiên.

**Phiếu cài 6 mục** (PRJ-INSTALL-CHECKLIST-001; bản đầy đủ `fu501/phieu_cai_g6_fu501.md`):

| # | mục | nội dung |
|---|---|---|
| 1 | Quyền | ba tệp là công cụ đo chạy bằng cron dưới tài khoản hiện có; đọc DB chế độ chỉ đọc; không ghi bảng, không mở route, không đổi ai xem / sửa được gì |
| 2 | Giờ cấm (QD-086 C7) | cài 01:39 — ngoài 05:00–06:30 và 15:00–18:45, không rơi phút :04–:06; bộ cài tự từ chối trong khung cấm |
| 3 | Phép kiểm riêng | máy dev 17/17 · máy chủ 6/6 (bảng trên) — mỗi thay đổi một phép; cổng mới đạt trên mã mới và **không** chặn trên mã cũ (TK4–TK6) |
| 4 | Điểm dừng | sha tải lên ≠ bản đã thử · sha bản đang phục vụ ≠ bản cũ đã biết · lỗi biên dịch · PID đổi · health ≠ 200 · crontab đổi · băm 4 bảng khoá lệch · chạy thật không ra `XONG` + cổng ĐẠT |
| 5 | Gỡ về | `cai_g6_fu501.py --go-ve` — trả hai tệp cũ (so sha), gỡ tệp cổng mới; không khởi động lại; dưới 1 phút |
| 6 | Kiểm sau cài | kiểm thứ **đang phục vụ**: sha trên máy chủ · chạy như cron · PID · health · crontab · 4 bảng khoá (01:39 và lại lúc 01:45) |

## 7. Vướng vấp

- **Gắn DB chỉ đọc trên Windows:** `ATTACH 'file:<đường dẫn máy dev>'` lỗi. Sửa: mở bằng `Path.as_uri()` + `uri=True`.
- **Ký tự xuống dòng:** ca SS3 trượt chỉ vì tiến trình con in `\r\n`. Sửa: bỏ `\r` trước khi so.
- **Thiết kế phép so cũ ↔ mới:** dòng `XONG` cuối nằm ở mục [7] (bản cũ) nhưng ở mục [9] (bản mới); thêm nữa có một dòng trống trước khối [0]. Phép so tách riêng dòng kết và dòng trống đó — không nới phép so ở mục nào khác.
- **Suýt đặt cổng 1 ngày:** khoá /choi MN thứ Bảy vắng theo luật — cửa sổ 1 ngày sẽ chặn giả (mục 3.1).
- **Giới hạn biết trước:** nếu ngày chạy rơi vào kỳ nghỉ xổ dài hơn 2 ngày, bản tin sẽ ra `KHONG_DO_DUOC`. Đó là đúng nghĩa (không có số mới để đo), không phải lỗi.

## 8. Gỡ về

- **Máy chủ:** `python docs/phien_20261206/chi_thi_1412/fu501/cai_g6_fu501.py --go-ve` — trả hai script G6 về bản cũ (so sha bản cũ), gỡ tệp cổng nguồn rỗng; không khởi động lại; dưới 1 phút.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Tài liệu và mã trong kho:** `git revert <commit V11356>`.

## 9. Theo dõi tiếp

| mục | việc | ai chặn |
|---|---|---|
| FU-501 · hạn 02/01/2027 | Sau 20:30 ngày 01/01: chép lượt cuối của log tháng ⇒ `g6_tong_ket_thang_20270101.txt`. Sau 20:40: chép kiểm nguồn năm ⇒ `kiem_nguon_nam_20270101.txt`. Đạt = dòng cuối `XONG` + 4 dòng «◆» + kiểm nguồn năm có phán quyết. Nếu chặn ⇒ vẫn chép và báo nguồn nào chết. | agent, chờ giờ |
| FU-539 · hạn 16/12 | phép kiểm tự nhiên 539c v3 sau 18:45 ngày 15/12 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) | agent, chờ giờ |
| FU-496 · hạn 17/12 | 7 bộ ảnh chờ anh duyệt (V11348 → V11354) | owner |
| FU-493 · hạn 19/12 | anh chọn trong D1–D8 (V11355); D3 · D4 nên quyết trước lượt học lại Chủ Nhật 20/12; D8 cần mã QD mới | owner |
| QD-038 | tới hạn rà soát 15/12: giữ nhịp học lại hằng tuần | owner |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 «Xem tiếp xử lý dùm anh»; QD-101 cho agent tự làm phần mục mẹ «chuẩn bị G6», không đổi số / prompt / roster / cấu hình máy chủ | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | hai script G6 nay chạy cổng nguồn rỗng trước mọi số, tách /choi ở 02/12, soát bundle, in dòng cổng lợi thế; đã cài 01:39, sha máy chủ = kho; mục [1]–[5] · [7] in như cũ | `fu501/cai_g6_fu501_cai_out.txt` · `cai_g6_fu501_sau_cai_out.txt` · `thu_chan_g6_out.txt` · `chay_tren_may_chu_g6_out.txt` |
| `DOC_SAID` | PLAYBOOK ghi người đọc kết quả G6 là FU-477 (đã đóng 07/12); FU-327 đóng «GỘP vào FU-501» trong khi tệp cổng chưa từng có trên máy chủ; tiêu đề FU-501 «xong trước lượt 01/01 · hạn 30/12» | `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` dòng 20:30 · `docs/FOLLOW_UP_TRACKER.md` FU-327 · FU-501 |
| lệch | PLAYBOOK trỏ vào mục đã đóng ⇒ đã sửa; «cổng nguồn rỗng sẵn sàng» (tài liệu) ≠ chưa từng chạy trên máy chủ (mã) ⇒ nay đã cài | mục 3.1 · 3.5 |

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11356 — FU-501 đã cài 15/12 01:39 (tầng DEPLOYED), chuyển `DEPLOYED_PENDING_LIVE_VERIFY` hạn 02/01/2027; FU-327 và FU-478 nay đã có hiệu lực trên máy chủ; (2) theo dõi lượt cron G6 20:30 / 20:40 ngày 01/01/2027 — dòng cuối phải là `TONG_KET_V11212=XONG`; nếu ra `CHAN_NGUON_RONG` hoặc `KHONG_DO_DUOC` thì tháng đó không có số tiền để đọc; (3) không đổi số, không đổi crontab, không khởi động lại.
