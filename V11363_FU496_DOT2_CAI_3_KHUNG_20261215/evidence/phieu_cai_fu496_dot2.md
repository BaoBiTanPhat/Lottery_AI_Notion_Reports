# Phiếu cài — FU-496 đợt 2 (QD-103 · 15/12/2026)

**Căn cứ:** owner 15/12/2026 10:53:58, nguyên văn: «Phần 2: 1/B nhà em 2/A nha em 3/A là được». Câu này trả lời ba câu hỏi Phần 2 trong
`../CAU_HOI_OWNER_GIAI_NGHIA_20261215.md`: (1) khung «Hiệu quả» trang Cài đặt → **B** · (2) khung F (/monitoring, bảng V87) → **A** ·
(3) khung v2-5 (/monitoring, bảng V98) → **A**. Ảnh đã trình cho ba khung (QD-086 C4): `chi_thi_1412/fu496/anh_cai_dat.png` · `anh_f.png` ·
`anh_v2_5.png`. Ghi sổ: QD-103 (`docs/OWNER_DECISION_LEDGER.json`).

| tệp | khung | đổi gì |
|---|---|---|
| `web/frontend/settings.html` | «Hiệu quả» B + phiên bản | chữ số 4 thẻ % (a3) · chú giải (v2-2) · nhãn «Xác suất ML cao» · thẻ 5 đọc công tắc (v2-1) · nhãn giờ 05:15 (G2) · `settings.js?v=20261215-fu496d2` |
| `web/frontend/settings.js` | «Hiệu quả» B | 4 thẻ % hiện «—» kèm «chưa đủ cơ sở hiển thị» (v2-8 phương án B) · thẻ 5 đọc công tắc thật · ô trọng số không còn hiện 70/0/30 giả khi không có lý giải (v2-9) |
| `web/frontend/monitoring.html` | F (A) + v2-5 (A) | F: gỡ 3 tab chết (phase checkpoints · findings · một tab vận hành) + nhánh vẽ; nhãn đếm lấy từ dữ liệu · v2-5: bảng «Nguồn từng bảng» ba trạng thái lên đầu, 10 bảng cũ vào mục gập, ghi «ảnh chụp 09/05/2026 — không cập nhật» |
| `web/backend/_v87_master_board.py` | F (A) | bỏ 3 khối dựng payload đã chết (payload 36 → 33 khoá); 4 số đếm nhãn giữ nguyên |
| `web/backend/_v98_command_center.py` | v2-5 (A) | thêm khoá `anh_chup_ngay` · `khung_ghi_cung` · `trang_thai_nguon` (14 bảng, ngày ghi cuối) · `ghi_chu_fu`; P3 ghi «⏸ ĐÃ DỪNG (G4)» / «⏸ ĐÃ GỠ (V11210 · QD-083)» thay «❌ NOT FIRED» khi công tắc G4 tắt; P4 dòng «đã rút» (QD-096 K5) giữ nguyên |
| `web/backend/_v20261205_kiem_qd096.py` | cổng QD-096 | dò chuỗi phiên bản settings.js mới (dòng dò + ca thử chặn) — độ chặt giữ nguyên |

**Không đổi:** số dự đoán · cách chấm · quyền · luật · roster · prompt · giờ chạy · bảng DB. Hai mô-đun backend chỉ đọc DB (route admin dựng bảng hiển thị).

## 1. Quyền

Không thêm route, không đổi cổng đăng nhập. `/monitoring` · `/api/admin/master-board` · `/api/admin/v98-command-center` vẫn đòi admin — khách đo 15/12
11:11: cả ba **401**; `/choi` 401 · `/api/admin/money-board` 401. `/settings` và `/` vốn trả HTML tĩnh cho khách (200) từ trước — đợt 2 chỉ đổi
chữ/hiển thị trong HTML/JS, không đưa dữ liệu admin vào trang (số liệu thẻ vẫn lấy qua API admin như cũ). Không thêm lệnh ghi nào: `_v98` mới chỉ đọc
thêm `MAX(cột ngày)` + `COUNT(*)` của 14 bảng nguồn.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Cài **11:1x–11:4x ngày 15/12** — ngoài 05:00–06:30 và 15:00–18:45; tránh phút :04–:06; bộ cài tự từ chối thêm 19:58–20:30 · 03:15–03:25 ·
03:45–03:55. Không phải việc đổi số. Hook `chan_cai.py` soát lệnh `cai_*.py --cai` theo cùng khung (`_v10997_khung_gio`). Khởi động lại một lần
(~1 phút) — job lỡ giờ trong lúc khởi động do bộ lập lịch xử như mọi lần khởi động trước; bộ cài so «Added job» = 19 sau khởi động.

## 3. Phép kiểm riêng từng thay đổi (RM-15: đạt trên bản mới, trượt trên bản cũ)

`va_fu496_dot2.py` ⇒ `thu_fu496_dot2_out.txt` **THU_FU496_DOT2=DAT**:

| phép | thay đổi | bản cũ trượt ở đâu |
|---|---|---|
| T1 | mọi chỗ sửa khớp đúng 1 lần, áp ngược thứ tự ra y hệt, kiểu xuống dòng từng tệp giữ nguyên (6/6 tệp) | — (phép cấu trúc) |
| T2 | biên dịch 3 tệp .py; `node --check` settings.js + khối `<script>` nội tuyến | — |
| T3 | «Hiệu quả» B: chạy nguyên văn `loadEffectiveness` + `loadSourceWeightsFromDB` trong Node với dữ liệu máy chủ 14/12 — mới: 4/4 thẻ «—» + «chưa đủ cơ sở hiển thị», thẻ 5 «TẮT», trọng số 37%/40%/TẮT; ngày không có lý giải: «—» ×3 + câu gợi ý | cũ hiện 4 số % (49.8% · 46.0% · 42.9% · 46.6%) và 70/0/30 giả |
| T4 | F: `de_xuat_f.kiem()` trên nền đã có v2-5 — K1–K6 đạt, payload 36 → 33 khoá | — |
| T5 | v2-5: `de_xuat_v2_5.main()` trên nền đã có F — K1–K7 đạt | K3 bắt câu cũ «không phải lỗi đang mở» (thử chặn 8/9) |
| T6 | C22: hàm load* 76 → 76 · setInterval 2 → 2 · kích thước +0,26% | — |
| T7 | quét ngược 3 khoá payload F gỡ trong `web/` — 5 tệp còn chữ, cả 5 phân loại: không đọc payload `/api/admin/master-board` | — |
| T8 | chuỗi phiên bản `?v=20261215-fu496d2` 1 lần, cũ 0 lần | — |
| T9 | cổng QD-096 trên cây tạm: KIEM_QD096=DAT · thử chặn 10/10 | — |

Hàm dựng payload thật trên máy chủ (`kiem_may_chu_dot2.py`, DB `mode=ro`, chặn mạng, không ghi `__pycache__`):
- `--cu` (mô-đun đang phục vụ) ⇒ **TRUOT đúng kỳ vọng**: F1 còn 3 khoá · V1 thiếu khoá ảnh chụp + `trang_thai_nguon` · V2 P3 còn 10 «❌ NOT FIRED»
  dù G4 = False, không có dòng V81 «⏸ ĐÃ GỠ».
- `--chay-kho` (bơm nguyên văn bản đợt 2, `__file__` = đường thật) ⇒ **DAT**: V87 33 khoá, 4 số đếm 530 · 267 · 15 · 573; V98 ảnh chụp 2026-05-09,
  14 bảng nguồn đều «DA_DUNG», P3 11/11 «⏸», P4 «đã rút» 1.

## 4. Điểm dừng (bộ cài tự dừng, báo «chạy --go-ve»)

Sha tải lên ≠ bản đã thử · tệp máy chủ lạ (không phải bản cũ cũng không phải bản mới) · dịch vụ không active / health ≠ 200 sau 3 phút · PID không đổi ·
«Added job» ≠ 19 (lần khởi động hiện tại) · Traceback > 0 · khách không còn 401 · `/settings.js?v=20261215-fu496d2` hoặc `/settings` không trả đúng
sha bản mới · mã HTTP 5 đường (`/` · `/settings` · `/monitoring` · 2 route admin) khác trước cài · nội dung dòng cũ 4 bảng khoá đổi ·
`kiem_may_chu_dot2 --sau-cai` không ĐẠT hoặc hai mô-đun đang phục vụ không phải bản đợt 2.

## 5. Gỡ về

Bản cũ từng tệp giữ trên máy chủ cạnh thư mục dự án, đuôi `pre_fu496d2_1512_<giờ>` (bộ cài so sha bản giữ = bản cũ trước khi thay).
Lệnh: `python docs/phien_20261206/chi_thi_1512/fu496_dot2/cai_fu496_dot2.py --go-ve` (trả 6 tệp + khởi động lại + so sha/PID, ~1–2 phút); kho:
`git checkout -- <6 tệp>` nếu kho đã ghi bản mới. Không có thay đổi dữ liệu nào phải trả.
Lệnh gỡ về **không nạp bộ ghép** (bảng sha 6 tệp ghi cứng) và có chốt `chan_go_ve`: tệp nào đã bị một đợt cài sau đổi ⇒ từ chối gỡ. Thử không gỡ thật:
`thu_go_ve_hai_dot.py` ⇒ `THU_GO_VE_HAI_DOT=DAT` (G1 nạp được ở nhánh gỡ về · G2 máy chủ thật: đợt 2 chặn 0 tệp · G3 ca giả). Bản giữ trên máy chủ đo
sau cài: 6 tệp đuôi `pre_fu496d2_1512_20261215_1113`, sha từng tệp = sha bản cũ.
*(Ghi 15/12 ~11:25: bản đầu của bộ cài nạp bộ ghép ở mọi chế độ ⇒ sau khi kho ghi bản đợt 2, `--sau-cai` vỡ — và `--go-ve` cũng sẽ vỡ y hệt; sửa
ngay sau cài, trước khi rời việc.)*

## 6. Kiểm sau cài (thứ ĐANG PHỤC VỤ, không phải bản trong kho)

Sha 6 tệp trên máy chủ = bản đợt 2 · PID đổi · «Added job» = 19 · Traceback 0 · health 200 · khách 401 · `/settings.js?v=20261215-fu496d2` và
`/settings` trả **đúng sha bản mới** · mã HTTP 5 đường không đổi · `kiem_may_chu_dot2 --sau-cai` gọi thẳng `build_payload` của **hai mô-đun đang
phục vụ trên đĩa máy chủ** (route thật đòi admin nên không gọi được từ ngoài; PID đổi ⇒ tiến trình mới nạp bản trên đĩa) · nội dung dòng cũ 4 bảng
khoá giữ nguyên.
Phép kiểm sau-cài đã chạy trên mã cũ **trước khi cài**: TRƯỢT 11 lỗi (6 sha · 2 sha phục vụ · 3 phép hàm) —
`cai_fu496_dot2_sau_cai_tren_ma_cu_out.txt` · `kiem_may_chu_dot2_sau_cai_tren_ma_cu_out.txt`.
**Chưa kiểm được bằng máy:** hiển thị trên trình duyệt owner (trang đòi đăng nhập admin) — ghi «chưa có người xem» cho tới khi owner mở.
