# V11350 — Tối 14/12: FU-496 khung v2-11 (+ v2-6) — «hôm nay» tính theo giờ UTC ở 5 chỗ (search · accuracy · pnl-tracker · settings ×2), TRƯỚC | SAU chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11349) → 21:54 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (chạy nguyên văn mã đang phục vụ + DB máy chủ, chỉ đọc); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **v2-11** (và chỗ còn lại của **v2-6**). Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_ngay_vn.png` (bản công khai trong `evidence/`).
- **Lỗi:** các trang lấy «hôm nay» bằng `toISOString()` — hàm này luôn trả ngày **UTC**.
  - Từ 00:00 tới 07:00 giờ VN, ngày UTC vẫn là **hôm trước** ⇒ ô ngày mặc định hiện hôm trước.
  - 03:00 sáng 01/01/2027 sẽ hiện 31/12/2026 (lùi cả năm).
  - Sau 07:00 hai bản như nhau.
- **Năm chỗ** (mã đang phục vụ = mã trong kho, sha khớp máy chủ):

  | chỗ | mã | ngày sai có đứng nguyên không |
  |---|---|---|
  | `/search` ô «Ngày xổ» + 4 nút nhanh «Hôm nay / Hôm qua / 2 ngày / 1 tuần» | `search.html:1231` · `1236-1238` | **đứng nguyên** |
  | `/accuracy` «Từ ngày / Đến ngày» (backtest 30 ngày) | `accuracy.js:519-524` | **đứng nguyên** |
  | `/pnl-tracker` ô «Ngày» (`todayVN()`) | `pnl-tracker.html:1104-1108` · `1791` | **nhẹ** — nạp xong máy chủ ghi đè đúng ngày (mục 3.3) |
  | `/settings` ô ngày tab «Lý giải» | `settings.js:926` | **đứng nguyên** |
  | `/settings` «hôm nay» của trọng số nguồn | `settings.js:1705` | **đứng nguyên** (đã có trong ảnh V11348 S2) |

- **Đề xuất:** `new Date(Date.now() + 7 giờ)` rồi đọc bằng trường UTC (`toISOString` · `setUTCDate`) — đúng với **mọi** múi giờ máy (VN không đổi giờ mùa hè). `review-dashboard.html` đã sửa đúng họ lỗi này từ V10964; năm chỗ trên thì chưa.
- **Phép thử chạy nguyên văn mã trang** (Node, đồng hồ giả, 3 múi giờ máy × 8 mốc giờ): **TRƯỚC sai 4/8 mốc** ở máy đặt giờ VN, ở cả 5 chỗ; **SAU đúng 8/8** ở cả 3 múi giờ.
- **Sửa đề xuất V11348 / V11349:** `de_xuat_cai_dat.py` ghi «v2-6 hôm nay theo giờ VN» nhưng chỉ sửa `settings.js:1705`, **sót `settings.js:926`**. Đã bù (mục 3.4).
- **Trang Cài đặt và ba trang kia nay đủ 3 ảnh chờ anh duyệt:** `anh_cai_dat.png` (V11348) · `anh_a3b.png` (V11349) · `anh_ngay_vn.png` (bản này).

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của em dán lại.
- **Em hiểu:** làm tiếp các mục mẹ em tự làm được, theo hạn: FU-539 (16/12, đã cài ở V11347) → **FU-496 (17/12 — V11348, V11349 và bản này)** → FU-493 (19/12) → FU-501 (30/12).
- **Phạm vi QD-101** (owner 14/12 ~18:40), nguyên văn:
  - «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục · dựng bộ ảnh · …)»
  - «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt.»
- Trong phiên không có câu owner nào khác sau 19:43.

## 3. Đào bới / phát hiện

### 3.1 Quét cả họ lỗi (RM-07)

- Quét mọi chỗ gọi `toISOString` trong `web/frontend` (kể cả thư mục con) ⇒ **9 chỗ**. Phân loại (RM-09):
  - **7 chỗ lấy «hôm nay» sai:** `search.html` 1231 · 1238 · `accuracy.js` 523 · 524 · `pnl-tracker.html` 1107 · `settings.js` 926 · 1705.
  - **2 chỗ đã đúng:** `review-dashboard.html` 927 (chú thích tả lối sai cũ) · 931 (hàm `getVNDateISO` dùng `Intl.DateTimeFormat` múi `Asia/Ho_Chi_Minh` — V10964).
- Kế hoạch bộ ảnh đã liệt kê đúng 7 chỗ này (`KE_HOACH_BO_ANH.md`, dòng v2-6 · v2-11); không có chỗ mới ngoài kế hoạch.
- Không cổng / phép kiểm nào trong `web/backend` dò các chuỗi sẽ đổi (`todayVN` · `setQuickDate` · `accuracy.js?v=` …) ⇒ đổi không làm vỡ cổng nào. Biến `todayVN` trong `review-dashboard.html` là biến riêng của trang đó, không liên quan.

### 3.2 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (chỉ đọc máy chủ, băm bỏ CR): `search.html` 4345c91ff1f5 · `accuracy.js` 49f9b64a9eeb · `accuracy.html` 2a5447b02152 · `pnl-tracker.html` bdee74d4bf64 · `settings.js` 610552bfd117 — **khớp cả năm**. Ảnh TRƯỚC vì thế là đúng trang anh đang thấy.

### 3.3 pnl-tracker — lỗi có, nhưng nhẹ; và sổ cược thật

- `todayVN()` cộng độ lệch múi giờ của máy rồi lại gọi `toISOString()` (luôn UTC). Ở máy đặt giờ VN hai bước **triệt tiêu nhau** ⇒ vẫn ra ngày UTC. Phép thử cho thấy hàm này chỉ đúng 8/8 khi máy đặt giờ UTC.
- Nhưng ngay sau đó trang gọi `reloadAll()`; nạp `/api/admin/pnl/state` xong thì ghi đè ô «Ngày» bằng `snap.today`. Máy chủ tính `snap.today` bằng `vn_now()` (`pnl_settlement._today_iso`), tức đúng giờ VN.
  - ⇒ Ngày sai chỉ hiện **lúc đang nạp** hoặc **khi nạp lỗi**.
  - Bước ghi đè có ngay từ khi tạo trang (commit 16c313c, 10/05/2026).
  - Lần dựng ảnh đầu, khung pnl hiện «14/12» đứng yên — **phóng đại**. Em đã sửa ảnh: khung pnl ghi cả hai trạng thái.
- **Sổ cược thật** (RL-091: `pnl_daily_bets` là sổ nhập tay), đọc DB máy chủ 14/12 21:51, chỉ đọc (`doc_du_lieu_ngay_vn.py` → `du_lieu_ngay_vn.json`):
  - 28 lệnh, 07/05 → 20/05/2026, cả 28 đã khoá.
  - **3 lệnh khoá trong 00:00–07:00 giờ VN**, cả ba mang ngày cược là hôm trước:
    - 11/05 MN và 11/05 MT — khoá 12/05 00:44 và 00:45;
    - 14/05 MN — khoá 15/05 00:30.
  - 17/28 lệnh có ngày cược khác ngày khoá (nhập bù sau 1–3 ngày) ⇒ anh vẫn hay nhập bù cược của hôm trước.
  - **Không quy 3 lệnh này cho lỗi:** nếu lúc đó trang nạp thành công, ô «Ngày» đã là ngày khoá; ngày hôm trước nghĩa là anh chọn tay (nhập bù cược tối hôm trước) hoặc lúc đó nạp lỗi. Dữ liệu không phân biệt được hai khả năng. Em **không sửa sổ**.

### 3.4 Sót trong đề xuất trang Cài đặt — `settings.js:926`

| phần | nội dung |
|---|---|
| chỗ gốc | `docs/phien_20261206/chi_thi_1412/fu496/de_xuat_cai_dat.py` (kho riêng; bản công khai trong `evidence/` của `V11348_…` và `V11349_…`) — docstring dòng v2-6 · kèm `REPORT_V11348.md` mục 5 hàng «v2-6 ngày» |
| nguyên văn | docstring: «v2-6 «hôm nay» theo giờ VN (trước: `toISOString()` = UTC ⇒ 00:00–07:00 giờ VN hỏi lý giải NGÀY HÔM TRƯỚC và hiện như hôm nay)»; báo cáo V11348: «\| v2-6 ngày \| `new Date().toISOString()` (UTC) \| `new Date(Date.now() + 7 giờ)` (VN) \| chưa cài \| ảnh S2 (15/12 03:00) \|» |
| điều đúng | v2-6 có **hai** chỗ: `settings.js:1705` (đã sửa) và `settings.js:926` — ô ngày mặc định tab «Lý giải» (sót). Nay đề xuất có cả hai: 15 chỗ HTML + **9** chỗ JS. Phép tái lập: `fu496/de_xuat_ngay_vn.py` (chỗ `set926`: TRƯỚC 4/8, SAU 8/8) |
| quyết định đã dựa vào | không có — chưa cài, anh chưa duyệt |

## 4. Hướng xử lý và vì sao chọn

- **Một cách sửa cho cả năm chỗ:** `new Date(Date.now() + 7 giờ)` rồi chỉ đọc trường UTC.
  - Đúng ở mọi múi giờ máy, kể cả khi anh mở trang ở máy đặt giờ khác.
  - Khác cách của `todayVN()` cũ: cách cũ cộng độ lệch của máy rồi lại đọc UTC, nên chỉ đúng khi máy đặt giờ UTC.
  - Cùng một dòng cho mọi trang ⇒ dễ soát. `review-dashboard.html` dùng `Intl.DateTimeFormat` cũng đúng; em không đổi trang đó.
- **Lùi ngày bằng `setUTCDate`:** nút «Hôm qua / 2 ngày / 1 tuần» và «30 ngày trước» trộn giờ máy (`setDate`) với ngày UTC (`toISOString`). Đọc và lùi cùng trên trường UTC thì hết trộn; phép thử có mốc qua tháng / qua năm (31/12 23:59 · 01/01 03:00).
- **Phép thử chạy nguyên văn mã trang, không chép tay:** đoạn mã cắt thẳng từ tệp (bản đang phục vụ và bản sau đề xuất). Phép phải **chặn được**: TRƯỚC phải sai ít nhất một ca ở múi giờ VN, không thì phép không có nghĩa (RM-15).
- **Ảnh chỉ khẳng định điều mã thật làm:** khung pnl ghi cả trạng thái sau khi máy chủ ghi đè (mục 3.3), không để ảnh làm lỗi nặng hơn thực tế.
- **Chỗ `settings.js:926` vào `de_xuat_cai_dat.py`, không vào tệp mới:** cùng tệp `settings.js` với các sửa khác của trang Cài đặt, cùng một lượt cài; hai tệp đề xuất cùng sửa một tệp trang sẽ đụng nhau.

## 5. Đã làm gì

Theo §60.4, mỗi chỗ ghi trạng thái trước / sau / phiên bản / phép kiểm. **Tất cả là đề xuất, chưa cài.**

| chỗ | TRƯỚC (đang phục vụ) | SAU (đề xuất) | phiên bản | kiểm |
|---|---|---|---|---|
| `search.html:1231` | `const today = new Date().toISOString().split('T')[0];` | `const today = new Date(Date.now() + 7 * 3600 * 1000).toISOString().split('T')[0];` | chưa cài | `thu_ngay_vn.txt` · ảnh |
| `search.html:1236-1237` | `const date = new Date();` + `date.setDate(date.getDate() - daysAgo);` | `const date = new Date(Date.now() + 7 * 3600 * 1000);` + `date.setUTCDate(date.getUTCDate() - daysAgo);` | chưa cài | như trên |
| `accuracy.js:519-521` | `const today = new Date();` … `thirtyDaysAgo.setDate(today.getDate() - 30);` | `const today = new Date(Date.now() + 7 * 3600 * 1000);` … `thirtyDaysAgo.setUTCDate(today.getUTCDate() - 30);` | chưa cài | như trên |
| `pnl-tracker.html:1105-1107` | `d.setHours(d.getHours() + (d.getTimezoneOffset() / 60) + 7);` `return d.toISOString().slice(0, 10);` | `return new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10);` | chưa cài | như trên |
| `settings.js:925` | `const today = new Date();` | `const today = new Date(Date.now() + 7 * 3600 * 1000);` | chưa cài (bù chỗ sót) | như trên |
| `settings.js:1705` | (V11348) | (V11348, không đổi) | chưa cài | như trên |

Mỗi chỗ sửa kèm một dòng chú thích `// FU-496 v2-11: …` (hoặc `v2-6`) nói lối sai cũ.

**Tệp mới / sửa** (thư mục `docs/phien_20261206/chi_thi_1412/fu496/`):

- `de_xuat_ngay_vn.py` (mới): bản sửa ba trang (search 2 chỗ · accuracy 1 · pnl-tracker 1). Tự kiểm: mỗi chuỗi cũ khớp đúng 1 lần · `node --check` cho `accuracy.js` và mọi khối `<script>` nội tuyến của hai trang HTML (bản cũ và bản mới) · phép thử 3 múi giờ × 8 mốc → `thu_ngay_vn.txt`.
- `de_xuat_cai_dat.py` (sửa): thêm chỗ `settings.js:926` ⇒ 15 HTML + 9 JS; docstring ghi hai chỗ của v2-6.
- `anh_ngay_vn.py` → `anh_ngay_vn.png` / `.html`: 5 khung TRƯỚC | SAU lúc 03:00 sáng 15/12 + bảng phép thử.
- `doc_du_lieu_ngay_vn.py` (đọc DB máy chủ, chỉ đọc) → `du_lieu_ngay_vn.json`.
- `ghi_tai_lieu_v11350.py`.
- `KE_HOACH_BO_ANH.md` (sửa): ảnh mới, chỗ :926, việc khi cài, ghi chú pnl.

**Tài liệu:** khối FU-496 mới (vẫn `MEASURED_BUT_NOT_FIXED`, hạn 17/12) · bốn mặt version · một dòng kết quả trong sổ tương tác (`CHỜ_OWNER`).

## 6. Cổng kiểm

- `de_xuat_ngay_vn.py` ⇒ `DE_XUAT_NGAY_VN=AP_DUOC`: 3 trang áp 2/2 · 1/1 · 1/1 chỗ, `node --check` đạt; phép thử: **TRƯỚC sai 20 ca ở máy giờ VN** (5 chỗ × 4 mốc: 00:00 · 03:00 · 06:59 ngày 15/12 và 03:00 ngày 01/01), **SAU sai 0 ca trên cả 3 múi giờ**.
- `de_xuat_cai_dat.py` ⇒ `DE_XUAT_CAI_DAT=AP_DUOC` (A và B: 15/15 + 9/9 chỗ, `node --check` đạt, chuỗi cổng QD-096 K3 còn đủ, không còn chữ `--accent`).
- `so_sha_trang.py` ⇒ `SO_SHA_TRANG=KHOP` (5 tệp).
- `anh_ngay_vn.py` ⇒ `ANH_NGAY_VN=XONG`. Em đã xem ảnh trước khi gửi: 5 khung đủ, không chồng chữ; khung pnl ghi đúng trạng thái sau khi nạp.
- `ghi_tai_lieu_v11350.py` chạy khô ⇒ FU-496 giữ nhãn và hạn 17/12, 3 ảnh có, 2 đề xuất áp được, 6 mục treo, 0 quá hạn, 0 mồ côi, K1 QD-101 đạt. Sau đó `--ghi`.
- `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v10920_decision_ledger.py` · `_v20261214_kiem_qd101.py` · `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` · `_v10921_report_gate.py` ① và ② — kết quả ghi trong `CONVERSATION_CONTEXT_V11350_20261214.md`.
- Phiếu cài 6 mục: không áp dụng vì bản này không cài gì. Phiếu sẽ lập khi anh duyệt ảnh.

## 7. Vướng vấp

- **Ảnh lần đầu phóng đại lỗi pnl-tracker:** em chỉ chạy `todayVN()`, chưa đọc phần sau của trang (`reloadAll()` ghi đè bằng ngày máy chủ). Thấy khi tra RL-091 về sổ cược thật rồi đọc tiếp luồng nạp. Đã sửa ảnh và hạ mức lỗi xuống «nhẹ» trước khi công bố.
- **Đề xuất trang Cài đặt sót `settings.js:926`** từ V11348: kế hoạch đã ghi đủ hai chỗ (`settings.js:926/1705`) nhưng bản đề xuất chỉ làm một. Bắt được khi quét cả họ lỗi cho v2-11 (mục 3.1). Đã bù (mục 3.4).
- **3 lệnh cược khoá sau nửa đêm mang ngày hôm trước:** dễ đọc thành «lỗi đã làm lệch sổ cược thật». Không đủ căn cứ (mục 3.3) — em ghi đúng mức «không phân biệt được», không kết luận.

## 8. Gỡ về

Không áp dụng vì bản này không cài, không đổi mã đang phục vụ, không ghi DB. Gỡ tài liệu = `git revert` commit V11350.

## 9. Theo dõi tiếp

| mục | việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|---|
| FU-496 | anh duyệt 3 ảnh: `anh_cai_dat.png` (chọn A hay B — B cần mã QD) · `anh_a3b.png` · `anh_ngay_vn.png`; duyệt rồi em lập phiếu cài 6 mục, cài tệp tĩnh (không khởi động lại). Cùng lượt: đổi `settings.js?v=` + sửa chuỗi «phiên bản settings.js» trong `_v20261205_kiem_qd096.py` K3; đổi `accuracy.js?v=` trong `accuracy.html` | **chờ anh duyệt ảnh** | 17/12 |
| FU-496 | a3c — giao diện sáng trang Cài đặt: làm nốt, hay khoá trang quản trị ở giao diện tối | **anh chọn** | 17/12 |
| FU-496 | dựng tiếp nhóm 1: F tab Phase /monitoring · G3 «⏸» bảng luật trang chủ · v2-3 khung học thuyết /du-doan-test · v2-5 huy hiệu V98 | em | 17/12 |
| FU-496 | nhóm 2 (đổi số / định nghĩa — cần QD): huy hiệu «xx% 30d» so nền · các định nghĩa «WR» · /pnl · Coverage/Lift/EV · /user-view · /v82 NT | anh quyết từng khung | 17/12 |
| FU-539 | nghiệm thu lượt cào tự nhiên 15/12 sau 18:45 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) rồi 539a · 539b | lịch xổ 15/12 | 16/12 |
| FU-493 | F05 thử trên bản chép máy chủ (F1–F3) + ghi F4, trước lượt học lại Chủ Nhật 20/12 | em | 19/12 |
| FU-501 | 4 sửa G6 + thử chặn + phiếu cài, tải trước 01/01 20:30 | em | 30/12 |
| FU-183 | ghi đè V10640 MN — xét lại theo mốc | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** (1) chọn **A** hay **B** cho tab «Hiệu quả» (ảnh V11348); (2) duyệt khung a3b (ảnh V11349); (3) duyệt khung v2-11 (`evidence/anh_ngay_vn.png`); (4) chọn hướng cho a3c.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · QD-101 (14/12 ~18:40) «agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | 5 chỗ lấy «hôm nay» bằng `toISOString()` (ngày UTC) ⇒ 00:00–07:00 giờ VN ra hôm trước; pnl-tracker ghi đè bằng ngày máy chủ (`vn_now`) sau khi nạp; sổ cược thật 3/28 lệnh khoá 00:00–07:00 mang ngày hôm trước | `search.html:1231` · `1236-1238` · `accuracy.js:519-524` · `pnl-tracker.html:1104-1108` · `1768` · `settings.js:926` · `1705` · `pnl_settlement.py:157-158` · `thu_ngay_vn.txt` · `du_lieu_ngay_vn.json` · `so_sha_trang.py` KHOP |
| `DOC_SAID` | tên hàm `todayVN()` hứa «ngày VN» · docstring đề xuất V11348 «v2-6 «hôm nay» theo giờ VN» (một chỗ, sót chỗ thứ hai) · kế hoạch bộ ảnh ghi `settings.js:926/1705` | `pnl-tracker.html:1104` · `de_xuat_cai_dat.py` docstring · `KE_HOACH_BO_ANH.md` |
| lệch | `DOC_SAID` ≠ `CODE_DID`: hàm tên `todayVN()` trả ngày UTC ở máy giờ VN. Đề xuất V11348 nói đã sửa v2-6 nhưng chỉ sửa 1/2 chỗ — đã bù (mục 3.4) | mục 3.3 · 3.4 |

Code đi trước tài liệu: không — bản này không đổi mã đang phục vụ; tệp mới vào kho cùng commit với tài liệu V11350.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11350 — FU-496 khung v2-11 xong, 3 ảnh chờ owner duyệt (tab «Hiệu quả» A/B · a3b · v2-11), chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận đề xuất trang Cài đặt nay 15 HTML + 9 JS (bù `settings.js:926`) — nếu đã chép số «8 chỗ JS» ở đâu thì sửa; (3) ghi nhận 3/28 lệnh cược thật khoá sau nửa đêm mang ngày hôm trước **không** được quy cho lỗi ngày UTC (mục 3.3) — đừng trích thành «lỗi đã làm lệch sổ cược»; (4) theo dõi nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539).
