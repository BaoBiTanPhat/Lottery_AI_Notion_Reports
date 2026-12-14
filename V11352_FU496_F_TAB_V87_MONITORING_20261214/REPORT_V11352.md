# V11352 — Tối 14/12: FU-496 khung F — /monitoring «📚 V87 Master Index»: nhãn tab ghi cứng lệch số thật + 3 tab không đọc được gì thật từ máy chủ, TRƯỚC | A | B chờ anh chọn

> Phiên: 14/12/2026 (tiếp sau V11351) → 22:53 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (payload `/api/admin/master-board` đọc trên máy chủ bằng chính builder đang phục vụ, chỉ đọc); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **F**. Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_f.png` (TRƯỚC | phương án A | phương án B, xếp dọc). Bản công khai: ảnh trong `evidence/`; bản sửa `de_xuat_f.py` chỉ ở kho riêng (mục 7).
- **Lỗi 1 — nhãn tab ghi cứng số đếm, lệch xa số thật.** Thanh tab của mục «📚 V87 Master Index» trên /monitoring (chỉ admin) ghi số vào chữ nút từ V88/V90 (04–05/2026). Payload thật đọc trên máy chủ 14/12 22:37:

  | nhãn đang hiện | số thật |
  |---|---|
  | «⚙️ Settings (252)» | **530** |
  | «📋 FU History (151)» | **267** |
  | «🗓️ Phase Checkpoints (116)» | **0** |
  | «🐍 Backend Modules (293)» | **571** |
  | tiêu đề «(29 tab)» | 29 nút (đúng hôm nay, nhưng là số ghi cứng — đổi nút là lệch) |

- **Lỗi 2 — 3 tab không đọc được gì thật từ máy chủ.** «🗓️ Phase Checkpoints» và «🔬 Phase Findings» đọc thư mục `artifacts/phase_checkpoints` — **máy chủ không có thư mục này** (máy dev có 142 tệp, git không theo dõi) ⇒ hai tab luôn rỗng, trong khi nhãn hứa «(116)». Tab 💾 «(31)» là **danh sách ghi tay trong mã** (04–05/2026), không đọc gì từ máy chủ.
- **Đề xuất** `fu496/de_xuat_f.py`, anh chọn một:
  - **A (em khuyến nghị — gọn):** gỡ 3 tab + 3 nhánh vẽ của chúng + 3 khối ở builder (không để chỗ nào trỏ vào thứ đã gỡ — §60); 4 nhãn còn số đếm từ dữ liệu đã nạp; «📓 Notion Docs» ghi «lịch sử»; số tab trên tiêu đề / ghi chú đếm từ nút thật ⇒ 26 tab.
  - **B (giữ đủ 29 tab):** 6 nhãn số đếm từ dữ liệu; hai tab Phase khi rỗng nói thẳng «Máy chủ không có tệp nào … chỉ có ở máy dev»; tab 💾 ghi «danh sách ghi tay trong mã, không đọc từ máy chủ»; Notion ghi «lịch sử». Chỉ sửa monitoring.html.
- **Kiểm bằng máy:** K1–K6 đạt — mã cũ lệch 4 nhãn (phép trượt trên mã cũ — RM-15), A và B mọi số = số thật; quét ngược A sạch; mọi tab khác vẽ **y hệt** mã cũ.
- **Không đổi số nào.** Đây là khung nhóm 1 (chỉ chữ / bố cục), cài sau khi anh chọn ảnh (QD-086 C4).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 14/12 ~19:43 | *"Xem tiếp xử lý dùm anh"* (kèm tin tổng kết V11346 của agent dán lại) | YÊU_CẦU |

Không có câu nào khác của owner từ 19:43 tới lúc ghi báo cáo này. Căn cứ phạm vi:

- **QD-101** (owner 14/12 ~18:40 *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"*): «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt».
- **QD-086 C4:** thay đổi giao diện phải có ảnh owner duyệt trước.
- Thứ tự mục mẹ theo hạn: FU-539 (16/12, xong V11347, chờ kiểm tự nhiên 15/12) → **FU-496 (17/12)** → FU-493 (19/12) → FU-501 (30/12).

## 3. Đào bới / phát hiện

### 3.1 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (so băm bỏ CR): `web/frontend/monitoring.html` 0bb71d13d4ea · `web/backend/_v87_master_board.py` 4dee24160c66 · `web/backend/_v10958_fu_reader.py` ccf3bc4c6e7b — **KHỚP** cả ba. Ảnh TRƯỚC dựng từ đúng mã đang phục vụ.

### 3.2 Payload thật — đọc trên máy chủ, chỉ đọc

`fu496/doc_du_lieu_f.py` (kho riêng) gọi `_v87_master_board.build_payload()` — đúng hàm route `/api/admin/master-board` — trên cây đang phục vụ, 14/12 22:37:

- **Vì sao không dùng bản chép như G3:** builder đọc tệp dưới thư mục gốc (`artifacts/phase_checkpoints`, `docs/`, `web/backend/*.py`) — chính những thứ cần đo; G3 cần bản chép vì phải chạy **mã đã vá**, F thì không (chỉ đo mã cũ).
- **Giữ chỉ đọc:** DB mở `mode=ro` (thay `_conn` của mô-đun) · chặn mạng (`socket.connect` / `create_connection`) · `python3 -B` + `PYTHONDONTWRITEBYTECODE` (không ghi `__pycache__` vào thư mục đang phục vụ) · mô-đun `scheduler` thay bằng mô-đun rỗng (nạp `scheduler` thật trong một tiến trình riêng có thể kéo `database` + khởi tạo bảng) — khối «Live Cron» vì thế không đo, khối đó không thuộc khung F. Băm builder + monitoring.html đọc lại ngay lúc chạy: khớp kho.
- **Kết quả** (độ dài từng khối payload): settings 530 · fu_items_full 267 · phase_checkpoints 0 · phase_findings 0 · backend_modules 571 · notion_docs 15 · tab 💾 31 · thư mục `artifacts/phase_checkpoints` trên máy chủ: **không có**.

### 3.3 Soát cả họ (§60 · RM-07) — không chỉ hai tab Phase

Kế hoạch ghi khung F là «tab Phase Checkpoints (116) cứng / Phase Findings rỗng». Soát cả thanh tab thì họ lỗi rộng hơn: **6 nhãn có số ghi cứng** (Settings · FU History · Phase Checkpoints · tab 💾 · Notion Docs · Backend Modules) + tiêu đề «(29 tab)» + ghi chú meta «29 tab (V11044 sửa nhãn từ «12 tabs» — có 29 nút thật)». 4 nhãn lệch số; 2 nhãn khớp độ dài nhưng là danh sách ghi tay 04–05/2026 (tab 💾 · Notion — Notion chỉ còn là kho lịch sử, §57.1 V10962).

Bên trong các tab còn hai tiêu đề có số: «V78 region-specialist shadow prompts (3)» · «V81 provider pilot models (3, owner-approved)» — em đối chiếu với khối `_prompts_block()`: đúng 3 và 3 dòng ⇒ **khớp danh sách của chính nó, không thuộc lỗi này** (nội dung là danh sách lịch sử, ngoài khung F).

### 3.4 Ai còn đọc ba khối sẽ gỡ (§60.2 câu 1)

Tìm toàn kho ba khoá payload sẽ gỡ (hai khoá phase + khoá của tab 💾), ba hàm `_…_block` tương ứng và chuỗi `master-board` (trừ thư mục bản cũ, `artifacts/`, `docs/`):

- người đọc thật duy nhất: `web/frontend/monitoring.html` (3 nhánh vẽ);
- `web/backend/_v10823_js_check.js` — bản chép JS cũ để soát cú pháp, không phục vụ;
- `_v98_command_center.py` và `scripts/smoke_ui_dependency.py` — chỉ kiểm **mã trạng thái** route (401 / 200), không đọc khoá nào;
- ⇒ gỡ ba khoá khỏi payload không làm gãy chỗ nào khác.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 3.6 Không đề xuất chép thư mục phase_checkpoints lên máy chủ

FU-154 gốc ghi «gỡ tab (hoặc chép thư mục)». Em không đề xuất chép: 142 tệp là tài liệu giai đoạn 04–05/2026 nằm ở máy dev, git không theo dõi; chép lên chỉ để hai tab có chữ thì lại sinh một thư mục mới phải giữ đồng bộ, và không ai đọc. Nếu anh muốn giữ chỗ xem lại tài liệu cũ, phương án B giữ tab và nói thẳng là máy chủ không có.

## 4. Hướng xử lý và vì sao chọn

- **Đếm từ dữ liệu, không sửa số cứng:** sửa 252 thành 530 thì vài tháng sau lại lệch — chính 252 → 530 trong 7 tháng là bằng chứng. Hàm mới `v87GhiSoTab(d)` ghi số vào nhãn ngay khi payload về; số tab trên tiêu đề và ghi chú đếm từ nút thật (`v87SoTab()`). Bộ chọn bó trong `#sectionV87MasterIndex`.
- **Khuyến nghị A:** anh dặn 18:40 «quá lỗi thời … clear cho gọn». Ba tab không có gì thật để xem; gỡ **đủ chuỗi** — nút + nhánh vẽ + khối builder — để không còn chỗ nào trỏ vào thứ đã gỡ (§60). Notion giữ lại vì là danh mục trang tài liệu cũ còn mở được, chỉ ghi rõ «lịch sử».
- **B để anh chọn** nếu anh muốn giữ chỗ cho tài liệu cũ: chỉ sửa monitoring.html, không phải khởi động lại dịch vụ; câu rỗng có điều kiện (có tệp thì bảng hiện như cũ — phép K5).
- **Không đổi số dự đoán, không đổi cấu hình** — đúng phạm vi QD-101.

## 5. Đã làm gì

1. So băm 3 tệp với máy chủ — khớp (mục 3.1).
2. `fu496/doc_du_lieu_f.py` (kho riêng) — đọc payload thật, chỉ đọc (mục 3.2) ⇒ `du_lieu_f.json` (kho riêng).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
4. Soát cả họ nhãn có số + ai đọc ba khối (mục 3.3 · 3.4).
5. `fu496/de_xuat_f.py` — A: monitoring.html 13 chỗ + builder 5 chỗ; B: monitoring.html 14 chỗ. Phép K1–K6 chạy NGUYÊN VĂN `loadV87MasterIndex` · `switchV87Tab` · `renderV87Tab` (+ hàm mới) trong node:
   - K1 áp được (chuỗi cũ khớp đúng 1 lần, bản LF như máy chủ) · builder A biên dịch được · 2/2 khối `<script>` nội tuyến qua `node --check` (cũ · A · B);
   - K2 nhãn: mã cũ lệch 4 nhãn (settings 252≠530 · fuhistory 151≠267 · phasechk 116≠0 · backendmod 293≠571); A 26 nút, B 29 nút — mọi số = số thật, tiêu đề + ghi chú = số nút;
   - K3 quét ngược A: 0/6 dấu vết trong monitoring.html · 0/6 trong builder (mã cũ có đủ) · khoá payload 36 → 33 = bỏ đúng 3 (đọc bằng `ast`);
   - K4 số ghi cứng trên nhãn tab: mã cũ 6 + «(29 tab)» · A 0 · B 0;
   - K5 B: tab Phase rỗng ⇒ câu «Máy chủ không có tệp nào»; có dòng ⇒ bảng y hệt mã cũ;
   - K6 không đụng tab khác (payload máy dev, mọi khối thuần + DB rỗng): A 26/26 tab chung vẽ y hệt mã cũ · B 28/29, tab 💾 chỉ khác đúng dòng tiêu đề. Em soát thêm: cả 29/29 tab vẽ ra nội dung thật (ngắn nhất 263 ký tự) — phép không đạt nhờ so hai chuỗi rỗng.
6. `fu496/anh_f.py` (kho riêng) — ảnh TRƯỚC | A | B trong Edge chế độ không giao diện: khung mục + mọi khối `<style>` + hàm nguyên văn, payload mang số thật 22:37; tab Models ở A dùng `_models_block()` (thuần, `model_registry.py` khớp băm máy chủ ở V11351). Đã xem ảnh.
7. `fu496/KE_HOACH_BO_ANH.md` — dòng F «đã dựng» + mục ảnh.
8. `fu496/ghi_tai_lieu_v11352.py` — chạy khô đạt, rồi `--ghi` (bốn mặt + FU-496 + sổ tương tác).

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `so_sha_trang.py` (3 tệp) | KHỚP |
| `doc_du_lieu_f.py` | `DOC_DU_LIEU_F=XONG` 22:37 · băm đọc lại lúc chạy khớp kho |
| `de_xuat_f.py` | `DE_XUAT_F=AP_DUOC` (K1–K6) |
| `anh_f.py` | `ANH_F=XONG`, đã xem ảnh |
| `ghi_tai_lieu_v11352.py` chạy khô | FU-496 giữ `MEASURED_BUT_NOT_FIXED` hạn 17/12 · các mục treo khác giữ nguyên trạng thái · 6 mục treo · 0 quá hạn · K1 QD-101 đạt |
| sau `--ghi` | xem bản ngữ cảnh mục «Kết quả cổng» (`_v11062` · `_v11027` · QD-101 · `_v10920` · `_v11085` / `_v11088` · `_v10921` ① ②) |

## 7. Vướng vấp

- **Ảnh đầu: tiêu đề phương án A hiện «( 29  tab)».** Hai nguyên nhân: (1) bộ chọn `.v87-so-tab` bản đầu quét cả trang — ảnh ghép 3 khung nên lượt vẽ B ghi đè số của A; trang thật chỉ có một khung nhưng bộ chọn rộng là cẩu thả ⇒ bó vào `#sectionV87MasterIndex`; (2) `.section-title` là `display:flex; gap:10px` nên thẻ `span` trần thành ô flex, chữ hai bên giãn ⇒ bọc cả cụm «(N tab)» trong một `span` ngoài. Phép K2 trong node **không bắt được** lỗi này (DOM giả một khung, không CSS) — chỉ ảnh thật bắt được; em ghi lại để lần sau xem ảnh trước khi tin phép.
- **Ảnh đầu cắt đáy khung B** — tăng chiều cao cửa sổ chụp.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **`de_xuat_f.py` không đăng công khai được.** Lần dựng thư mục công khai đầu, bộ lọc bỏ nguyên 20 dòng mã của nó (dòng mang tên khoá / tên tab trùng mẫu lọc) và thay bằng dòng giữ chỗ ⇒ bản công khai gãy, không chạy lại được. Em không lách bộ lọc: `de_xuat_f.py` chỉ ở kho riêng (commit cùng V11352 — tái lập được ở đó, RM-11); kho công khai chỉ đăng ảnh.
- **K1–K6 đạt ngay lần đầu** ⇒ em soát xem K6 có nghĩa không (mục 5 bước 5): 29/29 tab có nội dung thật.
- **Builder nạp `scheduler` trong khối Live Cron** — chạy độc lập có thể kéo khởi tạo DB ⇒ thay bằng mô-đun rỗng khi đọc (mục 3.2).

## 8. Gỡ về

Không áp dụng cho máy chủ vì lượt này không cài, không đổi mã đang phục vụ, không ghi DB. Tệp mới chỉ nằm trong `docs/phien_20261206/chi_thi_1412/fu496/` + bốn mặt tài liệu ⇒ gỡ = `git revert` commit V11352. Khi cài A hoặc B sau này: phiếu cài 6 mục (`PRJ-INSTALL-CHECKLIST-001`) ghi lệnh trả lại; A đổi builder ⇒ khởi động lại `lottery` + so PID + băm 4 bảng khoá, ngoài khung cấm.

## 9. Theo dõi tiếp

| việc | hạn | ai chặn | chặn ở đâu |
|---|---|---|---|
| FU-496 — 5 bộ ảnh chờ anh duyệt: tab «Hiệu quả» A/B (`anh_cai_dat.png`) · a3b (`anh_a3b.png`) · v2-11 (`anh_ngay_vn.png`) · G3 (`anh_g3.png` + `anh_g3_mb.png`) · **F A/B (`anh_f.png`)** | 17/12 | owner | chọn ảnh (QD-086 C4) |
| FU-496 — a3c + a3d giao diện sáng (giữ giao diện sáng cho trang quản trị hay khoá tối) · G3-số (phần luật trong «Điểm tổng hợp / Tin cậy») | 17/12 | owner | cần quyết / mã QD |
| FU-496 — còn dựng nhóm 1: v2-3 khung học thuyết /du-doan-test · v2-5 huy hiệu V98 /monitoring | 17/12 | agent | làm tiếp ngay sau bản này |
| FU-539 — kiểm tự nhiên bộ cào 539c v3 | 16/12 | agent | sau 18:45 ngày 15/12 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) |
| FU-493 — F05 trên bản chép | 19/12 | agent | — |
| FU-501 — chuẩn bị G6 | 30/12 | agent | — |
| FU-183 | 26/02/2027 | — | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · 14/12 ~18:40 *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"* ⇒ QD-101 «… dựng bộ ảnh …» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 · QD-086 |
| `CODE_DID` | nhãn tab ghi cứng 252 · 151 · 116 · 293 + «(29 tab)»; builder đọc `artifacts/phase_checkpoints` mà máy chủ không có; payload thật 530 · 267 · 0 · 571; tab 💾 là danh sách ghi tay trong mã | `monitoring.html:2778` · `:2796-2808` · `:8197-8215` · `:8289-8296` · `:8384` · `_v87_master_board.py:532-598` · `:735-771` · `:934-980` · `du_lieu_f.json` (kho riêng) |
| `DOC_SAID` | FU-154/155 (V11346): «Gốc: builder đọc `artifacts/phase_checkpoints/` chỉ có ở máy dev. Gỡ tab (hoặc chép thư mục)» · kế hoạch bộ ảnh dòng F | `docs/FOLLOW_UP_TRACKER.md` FU-154 · FU-155 · `KE_HOACH_BO_ANH.md` |
| lệch | chính giao diện tự mô tả sai dữ liệu nó dẫn tới: nhãn «(116)» dẫn vào bảng «0 files», «Settings (252)» dẫn vào bảng 530 dòng — `DOC_SAID` (nhãn) ≠ `CODE_DID` (payload) | mục 1 · 3.2 |

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11352 — FU-496 khung F xong, nay 5 bộ ảnh chờ owner duyệt (tab «Hiệu quả» A/B · a3b · v2-11 · G3 · F A/B), chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận F có hai phương án: A gỡ 3 tab và 3 khối ở builder (lượt cài phải khởi động lại dịch vụ, so PID) · B chỉ sửa monitoring.html; (3) ghi nhận FU-154/155 (đã gộp vào FU-496 ở V11346) nay có ảnh trả lời; (4) theo dõi nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539).
