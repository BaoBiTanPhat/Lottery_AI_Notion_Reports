# V11348 — Tối 14/12: FU-496 đợt ảnh 1 — trang Cài đặt › tab «Hiệu quả» (5 thẻ · trọng số nguồn · nhãn giờ AI MN), TRƯỚC | SAU chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11347) → 21:18 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (đo trên mã đang phục vụ + DB máy chủ, chỉ đọc); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — đợt 1 là tab «Hiệu quả» trên trang Cài đặt. Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_cai_dat.png` (bản công khai trong `evidence/`).
- **Cách dựng ảnh:** không vẽ tay.
  - TRƯỚC = HTML / CSS / hàm JS trích nguyên văn từ mã đang phục vụ. sha `settings.html` và `settings.js` trong kho khớp máy chủ.
  - SAU = cùng đoạn đó sau khi áp bản đề xuất `de_xuat_cai_dat.py`.
  - Cả hai chạy trong Edge không giao diện; chỉ thay `fetch` bằng dữ liệu đọc từ DB máy chủ lúc 21:02, và thay đồng hồ để dựng đúng mốc giờ.
- **Bảy phát hiện trên một tab:**

  | # | thấy gì | hậu quả |
  |---|---|---|
  | a3 | chữ số 5 thẻ là chữ gradient trong suốt, cùng tông với nền thẻ | gần như không đọc được; 15 thẻ trên trang dùng chung lớp này |
  | v2-2 | «WR» = lượt đúng ÷ lượt dùng của bảng `pattern_effectiveness`, bảng ghi **trộn hai cách đếm** | không phải tỉ lệ trúng, không có nền để so — nhưng đang tô xanh/tím/đỏ theo ngưỡng 30/15 |
  | ③ | «Hot/Cold WR» đọc khoá `hot_cold` | khoá này thật ra là «xác suất ML > 0,6», không phải lọc nóng/lạnh |
  | v2-1 | «Manual Rules WR» đọc khoá `manual_rules` | bảng không có khoá đó (chỉ có `manual_rule`, 5 dòng đứng từ 20/02) ⇒ thẻ luôn «-» |
  | v2-6 | «hôm nay» lấy theo ngày UTC | 00:00–07:00 giờ VN trang hiện trọng số của ngày hôm trước như hôm nay |
  | v2-9 | ngày không có lý giải combo | trang hiện cứng 70% / 0% / 30% «Manual Rules», số không đến từ đâu, trong khi luật đã TẮT từ 03/12 |
  | G2 | nhãn «🤖 AI MN (04:15)» | lịch thật 05:15; trang không ghi ngược 04:15 được (soát lại ở mục 3.4) |

- **Họ lỗi (RM-07):** ô «Luật» tô `var(--accent)`, mà khối `v2-polish-v3` đã đổi `--accent` thành **màu nền**. Cả trang còn **7 chỗ chữ khác** cùng kiểu ở tab khác ⇒ khung a3b, chưa dựng.
- **Cần anh chọn:** phương án **A** (chỉ chữ / màu / chú giải / ngày — không đổi số) hay **B** (= A + 4 thẻ % thành «—» «chưa đủ cơ sở hiển thị» — đổi số hiển thị ⇒ cần mã QD mới). **Em khuyến nghị B**: sửa a3 xong thì số trộn lần đầu tiên hiện rõ trên trang.

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của em dán lại.
- **Em hiểu:** làm tiếp các mục mẹ em tự làm được, theo hạn: FU-539 (16/12, đã cài ở V11347) → **FU-496 (17/12, bản này)** → FU-493 (19/12) → FU-501 (30/12).
- **Phạm vi QD-101** (owner 14/12 ~18:40), nguyên văn:
  - «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục · dựng bộ ảnh · …)»
  - «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt.»
- Trong phiên không có câu owner nào khác sau 19:43.

## 3. Đào bới / phát hiện

### 3.1 Bảng `pattern_effectiveness` — đọc DB máy chủ 14/12 21:02 (chỉ đọc)

Cộng dồn đúng như hàm `loadEffectiveness()` của trang (mọi miền, mọi thứ trong tuần):

| khoá | dòng | lượt dùng | lượt đúng | đúng ÷ dùng | thẻ trên trang | cập nhật lần cuối |
|---|---|---|---|---|---|---|
| `ml_consensus` | 21 | 2066 | 1029 | 49,8% | ML Consensus WR | 14/12 18:31 |
| `ai_confirm` | 21 | 1921 | 884 | 46,0% | AI Confirm WR | 14/12 18:31 |
| `cross_region` | 21 | 1751 | 752 | 42,9% | Cross Region WR | 14/12 18:31 |
| `hot_cold` | 21 | 1045 | 487 | 46,6% | Hot/Cold WR | 14/12 18:31 |
| `hot_streak` | 3 | 3 | 1 | — | không thẻ nào | 20/02 |
| `manual_rule` | 5 | 5 | 4 | — | không thẻ nào | 20/02 (chỉ MN) |
| `manual_rules` | 0 | — | — | — | Manual Rules WR ⇒ luôn «-» | — |

- **Đơn vị đếm (nguồn V11285 §3.2):**
  - Bộ chấm hằng ngày cộng tối đa 1 lượt «dùng» mỗi miền-ngày. Từ 04/02 (ngày có lý giải đầu tiên) tới 14/12 là 314 ngày × 3 miền ⇒ tối đa **942**.
  - `ml_consensus` có **2066** ⇒ ít nhất **1124** lượt đến từ bộ ghi đếm **theo từng số** (`run_backfill_training.update_effectiveness`).
  - Vậy «đúng ÷ dùng» trộn hai định nghĩa. Số tái lập bằng `fu496/anh_cai_dat.py` → `anh_cai_dat_so_lieu.txt`.
- **Bảng không có cột ngày bắt đầu** ⇒ chú giải đề xuất không ghi «từ ngày …»; chỉ ghi «cập nhật lần cuối» lấy từ khoá đang hiện. Bản nháp đầu của em đã lấy `last_updated` nhỏ nhất làm «từ ngày» — sai, vì đó là dòng **cũ nhất chưa cập nhật**; em đã sửa trước khi dựng ảnh.

### 3.2 Lý giải combo-super 14/12 (`predictions.reasoning_json`, chỉ đọc)

| miền | giờ | `source_weights` (prompt / ai_learned / manual_rules) | `trang_thai_luat` |
|---|---|---|---|
| MN | 05:15:39 | 0,37 / 0,40 / 0,23 | TAT |
| MT | 16:42:59 | 0,36 / 0,40 / 0,24 | TAT |
| MB | 17:31:29 | 0,36 / 0,20 / 0,44 | TAT |

Trường `trang_thai_luat` do `combo_super.py:2567` ghi (QD-096). Đề xuất đọc đúng trường này cho thẻ thứ 5: TẮT / BẬT theo trường; lý giải không có trường hoặc không có lý giải ⇒ «không xác định» — không suy trạng thái từ thiếu dữ liệu.

### 3.3 Chữ chìm — đo trên CSS đang phục vụ

- `.stat-value` (`settings.html:985-992`): `background: var(--gradient)` (#0D1F17 → #1B4D35) + `-webkit-text-fill-color: transparent`. Nền thẻ #142E22 → #1B4D35 ⇒ chữ cùng tông nền. Màu JS tô theo ngưỡng bị `text-fill-color: transparent` đè, nên cũng không hiện.
- `--accent`: khối đầu trang đặt `#7E57C2` (tím). Khối `v2-polish-v3` cuối trang đặt lại `#1c4d2e` (tối) / `#c9edd6` (sáng) — đây là màu **nền** theo bảng màu v2.
  - Chữ tô `var(--accent)` chìm ở cả hai giao diện.
  - Trong tab này: ô «Luật» (`settings.html:2842`).
  - Ở tab khác: `settings.html` 2266 · 2297 · 2328 · 2446 · 2672 và `settings.js` 1186 · 1375 ⇒ khung a3b.

### 3.4 Ô giờ «AI MN» — soát lại câu trong kế hoạch

- Kế hoạch ghi câu hỏi «lưu trang có ghi ngược 04:00 không». Đọc `settings.js` thì **không**:
  - `loadSystemSettings()` gọi `applyRuntimeDefaults()` trước — đặt 05:15 / 05:00 (V11228).
  - `saveSystemSettings()` chặn Lưu khi `_systemSettingsLoaded` chưa bật (V11221 G4).
- Vậy `value="04:15"` / `"04:00"` trong HTML là chữ chết, **chỉ nhãn «(04:15)» sai**.
- Bản nháp đề xuất của em từng ghi «nạp hỏng mà bấm Lưu thì ghi ngược 04:15» — sai; đã sửa trước khi dựng ảnh. Câu này chưa công bố ở đâu.

### 3.5 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (chỉ đọc máy chủ, băm bỏ CR):

- `settings.html` ae95b543884d… — khớp.
- `settings.js` 610552bfd117… — khớp.

Ảnh TRƯỚC vì thế là đúng trang anh đang thấy.

## 4. Hướng xử lý và vì sao chọn

- **Ảnh chạy mã thật, không vẽ tay.** Ảnh dựng lại bằng tay dễ lệch chữ thật. Ảnh chạy đúng hàm của trang thì cái anh duyệt là cái sẽ cài.
- **Tách hai phương án:**
  - A chỉ đổi chữ / màu / ngày ⇒ nằm trong QD-101 sau khi anh duyệt ảnh.
  - B ẩn 4 số ⇒ đổi số hiển thị ⇒ QD-101 không cho, cần mã QD mới.
  - Em không tự chọn B dù khuyến nghị B.
- **Thẻ 5 đọc công tắc, không đọc bảng:** khoá `manual_rules` không có dữ liệu. Khoá gần nhất `manual_rule` là 5 dòng của tháng 2, nên ghép vào cũng chỉ ra số vô nghĩa. Công tắc luật trong lý giải combo là thứ đọc được và có nghĩa.
- **Họ lỗi `--accent` tách khung a3b:** 7 chỗ nằm ở 4 tab khác. Gộp lẳng lặng vào khung này thì anh không thấy TRƯỚC | SAU của từng chỗ.
- **Giữ nguyên chuỗi cổng QD-096 K3:** bản đề xuất giữ đủ 5 chuỗi JS + 4 chuỗi HTML mà `_v20261205_kiem_qd096.py` K3 dò. Riêng số phiên bản `settings.js?v=…` phải đổi khi cài ⇒ sửa chuỗi đó trong K3 cùng lượt cài (ghi ở mục 9).

## 5. Đã làm gì

Theo §60.4, mỗi chỗ ghi trạng thái trước / sau / phiên bản / phép kiểm. **Tất cả là đề xuất, chưa cài.**

| chỗ | TRƯỚC (đang phục vụ) | SAU (đề xuất A) | phiên bản | kiểm |
|---|---|---|---|---|
| a3 `.stat-value` | chữ gradient trong suốt | `color: var(--text)` | chưa cài | ảnh S1 |
| a3 ô «Luật» | `color: var(--accent)` | `#a78bfa` + dòng CSS giao diện sáng `#6d28d9` | chưa cài | ảnh S2 |
| v2-2 tô màu | xanh/tím/đỏ theo ngưỡng 30/15 | một màu chữ | chưa cài | ảnh S1 |
| v2-2 chú giải | không có | nguồn · cộng dồn · cập nhật lần cuối · «không phải tỉ lệ trúng» | chưa cài | ảnh S1 |
| ③ nhãn | «Hot/Cold WR» | «Xác suất ML cao (khoá hot_cold)» | chưa cài | ảnh S1 |
| v2-1 thẻ 5 | «Manual Rules WR» luôn «-» | «Luật tay trong combo» = TẮT / BẬT / không xác định | chưa cài | ảnh S1 · S2 |
| v2-6 ngày | `new Date().toISOString()` (UTC) | `new Date(Date.now() + 7 giờ)` (VN) | chưa cài | ảnh S2 (15/12 03:00) |
| v2-9 dự phòng | 70% / 0% / 30% «Manual Rules» | «—» + câu «chưa có lý giải combo-super ngày …» + nhãn «Luật (combo)» | chưa cài | ảnh S2 (giả lập) |
| G2 nhãn | «AI MN (04:15)», value 04:15 / 04:00 | «AI MN (05:15)», value 05:15 / 05:00 | chưa cài | ảnh S3 |
| B (thêm) | 4 số % | «—» «chưa đủ cơ sở hiển thị» | chưa cài — cần QD | ảnh S1 dòng B |

**Tệp mới** (thư mục `docs/phien_20261206/chi_thi_1412/fu496/`):

- `doc_du_lieu_cai_dat.py` (đọc DB máy chủ) → `du_lieu_cai_dat.json`.
- `so_sha_trang.py` (so sha trang kho ↔ máy chủ).
- `de_xuat_cai_dat.py` (bản sửa: 9 chỗ HTML + 6 chỗ JS; tự kiểm áp được + `node --check` + chuỗi cổng K3).
- `anh_cai_dat.py` → `anh_cai_dat.png` / `.html` / `anh_cai_dat_so_lieu.txt`.
- `ghi_tai_lieu_v11348.py`.
- `KE_HOACH_BO_ANH.md` (đã ghi kết quả soát G2).

**Tài liệu:** khối FU-496 mới (vẫn `MEASURED_BUT_NOT_FIXED`, hạn 17/12) · bốn mặt version · một dòng kết quả trong sổ tương tác (`CHỜ_OWNER`).

## 6. Cổng kiểm

- `de_xuat_cai_dat.py` ⇒ `DE_XUAT_CAI_DAT=AP_DUOC`. Cả A và B áp 9/9 + 6/6 chỗ trên mã đang phục vụ, `node --check` đạt, chuỗi cổng QD-096 K3 còn đúng 1 lần.
- `so_sha_trang.py` ⇒ `SO_SHA_TRANG=KHOP`.
- `anh_cai_dat.py` ⇒ `ANH_CAI_DAT=XONG`. Em đã xem ảnh trước khi gửi: ba khung đủ, chữ đọc được, không chồng chữ.
- `ghi_tai_lieu_v11348.py` chạy khô ⇒ FU-496 giữ nhãn và hạn, 6 mục treo, 0 quá hạn, 0 mồ côi, K1 QD-101 đạt. Sau đó `--ghi` ⇒ `GHI_TAI_LIEU_V11348=XONG`.
- `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v10920_decision_ledger.py` · `_v20261214_kiem_qd101.py` · `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` · `_v10921_report_gate.py` ① và ② — kết quả ghi trong `CONVERSATION_CONTEXT_V11348_20261214.md`.
- Phiếu cài 6 mục: không áp dụng vì bản này không cài gì. Phiếu sẽ lập khi anh duyệt ảnh.

## 7. Vướng vấp

- **Hai câu sai trong bản nháp của chính em, bắt được trước khi công bố:**
  - (a) «từ ngày» lấy bằng `last_updated` nhỏ nhất.
  - (b) «nạp hỏng thì ghi ngược 04:15».
  - Cả hai đã sửa trong đề xuất và trong kế hoạch, chưa từng vào báo cáo hay trang nào.
- **Thẻ 5 bản nháp suy «BẬT» khi lý giải không có trường công tắc** — đúng kiểu suy trạng thái từ thiếu dữ liệu. Đã tách ba trạng thái.
- **Trang chạy hai bảng màu chồng nhau** (khối đầu trang + `v2-polish-v3` cuối trang). Không đọc tới khối cuối thì không thấy `--accent` đã thành màu nền.

## 8. Gỡ về

Không áp dụng vì bản này không cài, không đổi mã đang phục vụ, không ghi DB. Gỡ tài liệu = `git revert` commit V11348.

## 9. Theo dõi tiếp

| mục | việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|---|
| FU-496 | anh chọn A hay B cho tab «Hiệu quả» (B cần mã QD); duyệt rồi em lập phiếu cài 6 mục, cài tệp tĩnh (không khởi động lại), sửa chuỗi «phiên bản settings.js» trong `_v20261205_kiem_qd096.py` K3 cùng lượt | **chờ anh duyệt ảnh** | 17/12 |
| FU-496 | dựng tiếp nhóm 1: a3b (7 chỗ chữ `--accent`) · F tab Phase /monitoring · G3 «⏸» bảng luật /app · v2-3 khung học thuyết /du-doan-test · v2-5 huy hiệu V98 · v2-11 «hôm nay» UTC ở search / accuracy / pnl-tracker | em | 17/12 |
| FU-496 | nhóm 2 (đổi số / định nghĩa — cần QD): huy hiệu «xx% 30d» so nền · các định nghĩa «WR» · /pnl · Coverage/Lift/EV · /user-view · /v82 NT | anh quyết từng khung | 17/12 |
| FU-539 | nghiệm thu lượt cào tự nhiên 15/12 sau 18:45 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) rồi 539a · 539b | lịch xổ 15/12 | 16/12 |
| FU-493 | F05 thử trên bản chép máy chủ (F1–F3) + ghi F4, trước lượt học lại Chủ Nhật 20/12 | em | 19/12 |
| FU-501 | 4 sửa G6 + thử chặn + phiếu cài, tải trước 01/01 20:30 | em | 30/12 |
| FU-183 | ghi đè V10640 MN — xét lại theo mốc | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** chọn **A** hay **B** cho tab «Hiệu quả» (ảnh `evidence/anh_cai_dat.png`). B cần anh cấp mã QD.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · QD-101 (14/12 ~18:40) «agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | trang đang phục vụ: «WR» = đúng ÷ dùng của bảng trộn hai cách đếm, tô màu theo ngưỡng; thẻ «Manual Rules WR» đọc khoá không tồn tại; «hôm nay» theo UTC; dự phòng 70/0/30 cứng; chữ số trong suốt | `settings.js:1641-1741` · `settings.html:985-992` · `du_lieu_cai_dat.json` · `so_sha_trang.py` KHOP |
| `DOC_SAID` | chú thích trong mã `'manual_rules': 'eff-manual-rules'   // DB uses manual_rules` · tiêu đề tab «tự động cập nhật sau mỗi lần verify» | `settings.js:1662` · `settings.html` tab Hiệu quả |
| lệch | `DOC_SAID` ≠ `CODE_DID`: chú thích nói «DB uses manual_rules» nhưng DB chỉ có `manual_rule` (5 dòng, 20/02) ⇒ thẻ luôn «-». Nhãn «AI MN (04:15)» ≠ lịch chạy 05:15. Ghi ở khối FU-496, xử khi anh duyệt ảnh | mục 3.1 · 3.4 |

Code đi trước tài liệu: không — bản này không đổi mã đang phục vụ; tệp mới vào kho cùng commit với tài liệu V11348.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11348 — FU-496 đợt ảnh 1 (trang Cài đặt › tab «Hiệu quả») xong, chưa cài, chờ owner chọn A hay B (B cần mã QD), FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận thẻ «WR» trên trang Cài đặt không phải tỉ lệ trúng (bảng trộn hai cách đếm, V11285 §3.2) — đừng trích số này làm chất lượng model; (3) theo dõi nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539) và các khung ảnh nhóm 1 còn lại.
