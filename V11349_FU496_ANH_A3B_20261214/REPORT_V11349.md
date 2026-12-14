# V11349 — Tối 14/12: FU-496 khung a3b — chữ tô `var(--accent)` chìm trên trang Cài đặt (7 chỗ + nút «Import Prompt Chuẩn»), TRƯỚC | SAU × giao diện tối / sáng, chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11348) → 21:35 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (chạy mã đang phục vụ + DB máy chủ, chỉ đọc); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **a3b**, họ lỗi em ghi lại ở V11348 khi dựng tab «Hiệu quả». Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_a3b.png` (bản công khai trong `evidence/`).
- **Nguyên nhân chung:** trang Cài đặt có hai bảng màu chồng nhau.
  - Khối đầu trang đặt `--accent: #7E57C2` (tím) — màu **chữ nhấn**.
  - Khối `v2-polish-v3` cuối trang đặt lại `--accent` thành `#1c4d2e` (tối) / `#c9edd6` (sáng) — màu **nền** theo bảng màu v2.
  - Chữ nào tô `var(--accent)` vì thế cùng tông nền, ở **cả hai** giao diện.
- **Bảy chỗ chữ + một nút** (ảnh có đủ TRƯỚC | SAU × tối / sáng cho từng chỗ):

  | # | chỗ trên trang | mã đang phục vụ | SAU (đề xuất) |
  |---|---|---|---|
  | ① | 3 tiêu đề nhóm phương pháp «🔬 Phương Pháp Pha» · «📊 Phương Pháp Thống Kê» · «📈 Thống Kê Nâng Cao» (mục cấu hình luật) | `settings.html:2266` · `2297` · `2328` | `var(--chu-nhan)` |
  | ② | ô gợi ý «Hệ thống đang sử dụng Prompt Chuẩn…» (tab «Luật tay») | `settings.html:2446` | `var(--chu-nhan)` |
  | ② | nút «⬇️ Import Prompt Chuẩn»: chữ trắng trên nền `--accent` (giao diện sáng thì nền gần trắng) | `settings.html:2464-2465` | chữ `var(--accent-foreground)` |
  | ③ | ô đếm ở cuối thanh bộ lọc luật | `settings.html:2672` | `#a78bfa` cố định (thanh lọc có nền tối cố định) |
  | ④ | «Trang x/y» của phân trang danh sách luật | `settings.js:1186` | `var(--chu-nhan)` |
  | ⑤ | nhãn «🎯 Đài Đích:» / «📥 Đài Nguồn:» trong lịch đài của form thêm luật | `settings.js:1375` | `var(--chu-nhan)` |

- **Biến mới:** `:root{--chu-nhan:#a78bfa;}` — **một màu cho cả hai giao diện** (lý do ở mục 3.2).
- **Sửa đề xuất V11348:** ô «Luật» trên tab «Hiệu quả» bỏ dòng CSS giao diện sáng `#6d28d9` mà V11348 đề xuất, dùng chung `--chu-nhan`. Ảnh `anh_cai_dat.png` của V11348 **không đổi** (dựng ở giao diện tối, màu như cũ). Chi tiết ở mục 3.3.
- **Phát hiện mới a3c:** giao diện sáng trang Cài đặt làm nửa chừng (mục 3.4) — chưa có khung, cần anh quyết.
- **Trang Cài đặt nay đủ ảnh chờ anh duyệt:** `anh_cai_dat.png` (tab «Hiệu quả», chọn A hay B) + `anh_a3b.png` (khung này). Một bản đề xuất chung `de_xuat_cai_dat.py` cho cả hai.

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của em dán lại.
- **Em hiểu:** làm tiếp các mục mẹ em tự làm được, theo hạn: FU-539 (16/12, đã cài ở V11347) → **FU-496 (17/12 — V11348 và bản này)** → FU-493 (19/12) → FU-501 (30/12).
- **Phạm vi QD-101** (owner 14/12 ~18:40), nguyên văn:
  - «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục · dựng bộ ảnh · …)»
  - «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt.»
- Trong phiên không có câu owner nào khác sau 19:43.

## 3. Đào bới / phát hiện

### 3.1 Quét cả trang tìm chữ tô `var(--accent)`

- Phép quét `(?<![-\w])color: *var\(--accent\)` trên `settings.html` + `settings.js` đang phục vụ ⇒ **8 chỗ**: 1 chỗ ở tab «Hiệu quả» (ô «Luật», `settings.html:2842`, đã vào đề xuất V11348) + 7 chỗ ở bảng mục 1.
- Phân loại (RM-09, không đếm chuỗi thô): các chỗ `var(--accent)` còn lại trong trang (`settings.html` 214 · 226 · 246 · 337 · 2466 · 3406) đều là **màu nền** (`background:`) — đúng nghĩa bảng màu v2, **để yên**.
- Nút «Import Prompt Chuẩn» không khớp phép quét (nó tô nền `--accent`, chữ `white`) nhưng chìm theo cùng nguyên nhân ở giao diện sáng ⇒ gộp vào khung.
- Số liệu thật cho ảnh, đọc DB máy chủ 14/12 21:26 (chỉ đọc, `doc_du_lieu_a3b.py` → `du_lieu_a3b.json`): bảng `pattern_rules` có **160** dòng, **0** dòng đang bật. Ô đếm ③ và «Trang 1/8» ④ (20 luật / trang) dùng số này.
- Mã đang phục vụ = mã trong kho: `so_sha_trang.py` (V11348) — `settings.html` · `settings.js` khớp sha máy chủ; hai tệp này chưa đổi từ lúc đó (`git status` sạch cho cả hai).

### 3.2 Vì sao một màu `#a78bfa` cho cả hai giao diện

- Khung thẻ `.section-card` dùng `--card-bg` **#1B4D35 cố định** — không có bản giao diện sáng. Ở giao diện sáng, khung thẻ **vẫn tối**.
- Lần dựng ảnh đầu, em đặt `--chu-nhan` giao diện sáng = `#6d28d9` (tím đậm, hợp nền sáng). Ảnh cho thấy ở ② ④ ⑤ chữ tím đậm nằm trên khung thẻ tối ⇒ **còn khó đọc hơn TRƯỚC**.
- Đổi thành `#a78bfa` cho cả hai giao diện, bỏ dòng giao diện sáng ⇒ dựng lại, xem lại: SAU đọc được ở cả hai giao diện cho ② ③ ④ ⑤; ① tiêu đề hiện rõ.

### 3.3 Sửa một chi tiết đề xuất V11348

| phần | nội dung |
|---|---|
| chỗ gốc | `docs/phien_20261206/bao_cao/REPORT_V11348.md` (kho riêng + công khai `V11348_…`) mục 5, hàng «a3 ô «Luật»» — công bố 14/12/2026 tối |
| nguyên văn | «\| a3 ô «Luật» \| `color: var(--accent)` \| `#a78bfa` + dòng CSS giao diện sáng `#6d28d9` \| chưa cài \| ảnh S2 \|» |
| điều đúng | ô «Luật» dùng `var(--chu-nhan)` = `#a78bfa` ở cả hai giao diện; **không** có dòng giao diện sáng. Phép tái lập: `fu496/anh_a3b.py` (ảnh ② ④ ⑤ cùng khung thẻ tối) + `fu496/de_xuat_cai_dat.py` (áp phương án A hoặc B ⇒ `settings.html` / `settings.js` kết quả không còn `#6d28d9`, `--chu-nhan` định nghĩa đúng 1 lần; chữ này chỉ còn ở một dòng chú thích lịch sử trong tệp đề xuất) |
| quyết định đã dựa vào | không có — chưa cài, anh chưa duyệt; ảnh `anh_cai_dat.png` dựng ở giao diện tối nên màu hiện ra không đổi |

Đây là chi tiết **đề xuất thiết kế**, không phải số đo. Thứ anh duyệt là ảnh, và thứ sẽ cài là `de_xuat_cai_dat.py` bản mới nhất.

### 3.4 Phát hiện mới a3c — giao diện sáng trang Cài đặt làm nửa chừng

- Khung thẻ `.section-card` tối cố định (`--card-bg`), trong khi ô bên trong dùng `--bg-primary` = `var(--background)` **có** chuyển sáng.
- Kết quả: ở giao diện sáng, có ô nền sáng chữ trắng (`--text` #FFFFFF) — ví dụ ô «Cụm Dao Động (Cluster)» trong mục ① (thấy ở cột «sáng» của ảnh).
- Không thuộc khung a3b (không phải chữ `--accent`), em **chưa xử**. Hai hướng: làm nốt giao diện sáng cho trang quản trị, hoặc khoá trang Cài đặt ở giao diện tối. Đây là việc anh chọn.

## 4. Hướng xử lý và vì sao chọn

- **Biến riêng cho chữ nhấn thay vì sửa `--accent`.** `--accent` đang là màu nền ở ít nhất 6 chỗ khác (mục 3.1). Đổi `--accent` thì sửa chữ nhưng làm hỏng nền. Biến riêng `--chu-nhan` chỉ chạm đúng 7 chỗ chữ.
- **Ô đếm ③ dùng màu cố định:** thanh bộ lọc `#rulesFilterBar` có nền tối cố định (không theo giao diện) ⇒ màu cố định là đúng ở mọi giao diện.
- **Nút dùng `--accent-foreground`:** bảng màu v2 đã định nghĩa sẵn màu chữ đi cùng nền `--accent` cho từng giao diện. Dùng đúng cặp đó thay vì `white` cố định.
- **Gộp vào một bản đề xuất với tab «Hiệu quả»:** cùng hai tệp, cùng một lượt cài tệp tĩnh. Hai bản riêng sẽ đụng nhau ở dòng CSS `--chu-nhan`.
- **Ảnh chạy mã thật:** phân trang ④ và lịch đài ⑤ gọi đúng hàm `renderRulesPagination` / `showStationSchedule` của trang; ① ② ③ là HTML trích nguyên văn. Cái anh duyệt là cái sẽ cài.
- **a3c để anh quyết, không gộp lặng lẽ:** sửa nó là đổi cách cả trang hiện ở giao diện sáng, rộng hơn một khung chữ.

## 5. Đã làm gì

Theo §60.4, mỗi chỗ ghi trạng thái trước / sau / phiên bản / phép kiểm. **Tất cả là đề xuất, chưa cài.**

| chỗ | TRƯỚC (đang phục vụ) | SAU (đề xuất) | phiên bản | kiểm |
|---|---|---|---|---|
| ① 3 tiêu đề nhóm | `color: var(--accent);` | `color: var(--chu-nhan);` | chưa cài | ảnh ① |
| ② ô gợi ý | `color: var(--accent); background: rgba(102, 126, 234, 0.1);` | `color: var(--chu-nhan); …` | chưa cài | ảnh ② |
| ② nút Import | `background: var(--accent);` + `color: white;` | `background: var(--accent);` + `color: var(--accent-foreground);` | chưa cài | ảnh ② |
| ③ ô đếm | `color:var(--accent)` | `color:#a78bfa` | chưa cài | ảnh ③ |
| ④ «Trang x/y» | `color:var(--accent)` | `color:var(--chu-nhan)` | chưa cài | ảnh ④ |
| ⑤ nhãn lịch đài | `color:var(--accent)` | `color:var(--chu-nhan)` | chưa cài | ảnh ⑤ |
| ô «Luật» (tab Hiệu quả) | `color: var(--accent);` | V11348: `#a78bfa` + dòng sáng `#6d28d9` ⇒ **V11349: `color: var(--chu-nhan);`**, bỏ dòng sáng | chưa cài | ảnh S2 (V11348) · mục 3.3 |
| biến mới | không có | `:root{--chu-nhan:#a78bfa;}` (đặt sau dòng CSS QD-096) | chưa cài | `de_xuat_cai_dat.py` |

**Tệp mới / sửa** (thư mục `docs/phien_20261206/chi_thi_1412/fu496/`):

- `de_xuat_cai_dat.py` (sửa): nay **15 chỗ HTML + 8 chỗ JS** (V11348: 9 + 6). Tự kiểm: áp được trên mã đang phục vụ (mỗi chuỗi cũ khớp đúng 1 lần) · `node --check` · chuỗi cổng QD-096 K3 còn đủ · sau khi áp không còn chữ nào tô `var(--accent)`, còn trên bản cũ thì phép quét bắt được (RM-15).
- `doc_du_lieu_a3b.py` (đọc DB máy chủ, chỉ đọc) → `du_lieu_a3b.json`.
- `anh_a3b.py` → `anh_a3b.png` / `.html`: 5 khung, mỗi khung TRƯỚC | SAU × tối / sáng.
- `ghi_tai_lieu_v11349.py`.
- `KE_HOACH_BO_ANH.md` (sửa): thêm hai ảnh đã có, ghi việc bỏ `#6d28d9`, thêm mục «Phát hiện mới khi dựng ảnh» (a3c).

**Tài liệu:** khối FU-496 mới (vẫn `MEASURED_BUT_NOT_FIXED`, hạn 17/12) · bốn mặt version · một dòng kết quả trong sổ tương tác (`CHỜ_OWNER`).

## 6. Cổng kiểm

- `de_xuat_cai_dat.py` ⇒ `DE_XUAT_CAI_DAT=AP_DUOC` (A và B: 15/15 + 8/8 chỗ, `node --check` đạt, chuỗi cổng QD-096 K3 còn đúng 1 lần, không còn chữ `--accent`).
- `anh_a3b.py` ⇒ `ANH_A3B=XONG`. Em đã xem ảnh trước khi gửi: 5 khung đủ, SAU đọc được ở cả hai giao diện, không chồng chữ.
- `ghi_tai_lieu_v11349.py` chạy khô ⇒ FU-496 giữ nhãn và hạn 17/12, 2 ảnh có, đề xuất áp được, 6 mục treo, 0 quá hạn, 0 mồ côi, K1 QD-101 đạt. Sau đó `--ghi`.
- `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v10920_decision_ledger.py` · `_v20261214_kiem_qd101.py` · `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` · `_v10921_report_gate.py` ① và ② — kết quả ghi trong `CONVERSATION_CONTEXT_V11349_20261214.md`.
- Phiếu cài 6 mục: không áp dụng vì bản này không cài gì. Phiếu sẽ lập khi anh duyệt ảnh trang Cài đặt.

## 7. Vướng vấp

- **Màu giao diện sáng `#6d28d9` sai ngay trong đề xuất đã công bố ở V11348** — em chọn màu theo nền trang mà không kiểm nền thật của khung thẻ. Bắt được khi dựng ảnh a3b có cột giao diện sáng. Đã sửa (mục 3.3).
- **Bài học rút ra:** ảnh V11348 chỉ dựng giao diện tối nên không lộ lỗi này. Từ khung a3b, mọi ảnh đổi màu chữ em dựng **cả hai** giao diện.
- **Giao diện sáng nửa chừng (a3c)** chỉ lộ ra khi dựng cột sáng — ghi thành phát hiện riêng, không sửa lấn phạm vi.

## 8. Gỡ về

Không áp dụng vì bản này không cài, không đổi mã đang phục vụ, không ghi DB. Gỡ tài liệu = `git revert` commit V11349.

## 9. Theo dõi tiếp

| mục | việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|---|
| FU-496 | anh duyệt ảnh trang Cài đặt: `anh_cai_dat.png` (chọn A hay B — B cần mã QD) + `anh_a3b.png`; duyệt rồi em lập phiếu cài 6 mục, cài tệp tĩnh (không khởi động lại), đổi `settings.js?v=` và sửa cùng lượt chuỗi «phiên bản settings.js» trong `_v20261205_kiem_qd096.py` K3 | **chờ anh duyệt ảnh** | 17/12 |
| FU-496 | a3c — giao diện sáng trang Cài đặt: làm nốt, hay khoá trang quản trị ở giao diện tối | **anh chọn** | 17/12 |
| FU-496 | dựng tiếp nhóm 1: F tab Phase /monitoring · G3 «⏸» bảng luật trang chủ · v2-3 khung học thuyết /du-doan-test · v2-5 huy hiệu V98 · v2-11 «hôm nay» UTC ở search / accuracy / pnl-tracker | em | 17/12 |
| FU-496 | nhóm 2 (đổi số / định nghĩa — cần QD): huy hiệu «xx% 30d» so nền · các định nghĩa «WR» · /pnl · Coverage/Lift/EV · /user-view · /v82 NT | anh quyết từng khung | 17/12 |
| FU-539 | nghiệm thu lượt cào tự nhiên 15/12 sau 18:45 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) rồi 539a · 539b | lịch xổ 15/12 | 16/12 |
| FU-493 | F05 thử trên bản chép máy chủ (F1–F3) + ghi F4, trước lượt học lại Chủ Nhật 20/12 | em | 19/12 |
| FU-501 | 4 sửa G6 + thử chặn + phiếu cài, tải trước 01/01 20:30 | em | 30/12 |
| FU-183 | ghi đè V10640 MN — xét lại theo mốc | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** (1) chọn **A** hay **B** cho tab «Hiệu quả» (`evidence/anh_cai_dat.png` ở báo cáo V11348); (2) duyệt khung a3b (`evidence/anh_a3b.png`); (3) chọn hướng cho a3c.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · QD-101 (14/12 ~18:40) «agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | trang đang phục vụ: 7 chỗ chữ tô `var(--accent)` trong khi `v2-polish-v3` đặt `--accent` thành màu nền; nút Import chữ `white` trên nền `--accent`; khung thẻ `--card-bg` cố định không có bản giao diện sáng | `settings.html:2266` · `2297` · `2328` · `2446` · `2464-2465` · `2672` · khối `v2-polish-v3` (`3473` · `3487`) · `settings.js:1186` · `1375` · `du_lieu_a3b.json` |
| `DOC_SAID` | đề xuất V11348 ghi ô «Luật» thêm dòng CSS giao diện sáng `#6d28d9` | `REPORT_V11348.md` mục 5 |
| lệch | `DOC_SAID` (đề xuất V11348) ≠ hiển thị thật: khung thẻ vẫn tối ở giao diện sáng ⇒ `#6d28d9` chìm. Đã sửa đề xuất (mục 3.3). Đầu trang đặt `--accent` tím làm chữ nhấn ≠ `v2-polish-v3` dùng `--accent` làm nền — hai bảng màu mâu thuẫn trong cùng một tệp | mục 3.1 · 3.2 · 3.3 |

Code đi trước tài liệu: không — bản này không đổi mã đang phục vụ; tệp mới vào kho cùng commit với tài liệu V11349.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11349 — FU-496 khung a3b xong, trang Cài đặt đủ ảnh chờ owner duyệt (tab «Hiệu quả» A/B + a3b), chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận đề xuất V11348 đã bỏ màu giao diện sáng `#6d28d9` cho ô «Luật» (mục 3.3) — nếu đã chép đề xuất V11348 ở đâu thì sửa theo; (3) theo dõi a3c (giao diện sáng trang Cài đặt) chờ owner chọn hướng, và nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539).
