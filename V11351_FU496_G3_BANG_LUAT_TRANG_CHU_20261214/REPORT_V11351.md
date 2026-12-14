# V11351 — Tối 14/12: FU-496 khung G3 — bảng «📊 Chất lượng dự đoán» trang chủ (admin) vẫn khuyên «nên tin tưởng khuyến nghị» theo luật đã TẮT, TRƯỚC | SAU chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11350) → 22:23 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **REPORT_PROVEN** (hàm route đang phục vụ chạy trên bản chép thư mục + DB máy chủ, chỉ đọc); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **G3**. Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_g3.png` (cả 3 miền) + `anh_g3_mb.png` (Miền Bắc phóng to, TRƯỚC | SAU cạnh nhau). Bản công khai trong `evidence/`.
- **Lỗi:** luật đã **TẮT** trong mọi đường dự đoán từ 03/12 (`main.MINED_RULES_MODE = 'off'`, QD-091 14b; luật tay cùng cổng, QD-095). Bảng chất lượng ở trang chủ (chỉ admin thấy, FU-438) vẫn trình bày luật như công cụ ra quyết định:
  - tiêu đề «📐 Rules hôm nay — **hỗ trợ quyết định**»;
  - câu chốt «📐 Rules ủng hộ mạnh — **nên tin tưởng khuyến nghị**» (khi tỉ lệ trúng của luật ≥ 60);
  - «🔗 Rules-Model ✅ Phù hợp», thẻ «📐 CÓ RULES», dòng 💡 «Có 5 rules hỗ trợ (strong)», dấu ✅/🟡 cạnh tên model ở bảng WR.
- **Dữ liệu thật 14/12 22:12** (hàm route chạy trên bản chép): cả 3 miền có 5/35 luật hôm nay, tỉ lệ trúng trung bình (số trong cửa sổ khai mỏ, mục 3.2) MN 94,2 · MT 83,5 · MB 64,7 ⇒ **cả 3 miền đang in «nên tin tưởng khuyến nghị»**.
- **Đề xuất (chỉ đổi chữ / nhãn, không đổi số):**
  - máy chủ `main.py` 2 chỗ: thêm trường `che_do_luat` (= công tắc luật, cùng nguồn combo-super đọc) · công tắc `off` thì lý do khuyến nghị không ghi «Có N rules hỗ trợ»;
  - giao diện `app.js` 8 chỗ: đọc trường đó ⇒ «⏸ đã dừng», bỏ mọi lời khuyên dựa trên luật; số luật vẫn hiện để tra cứu. Máy chủ cũ chưa có trường ⇒ hiện y như trước.
- **Phép thử chạy nguyên văn hàm vẽ của trang** với dữ liệu thật (K1–K4) đạt; phép chặn được (mã cũ còn 4/8 câu khuyên dùng luật + 18 dấu ✅/🟡).
- **Nhóm 2 (cần mã QD, không làm):** «⭐ Điểm tổng hợp» / «Tin cậy» vẫn cộng 25% điểm luật, thẻ «✅ AN TOÀN» có vế «luật mạnh/TB». Hôm nay Miền Bắc «Tin cậy: CAO» **chỉ nhờ phần luật** (bỏ ⇒ TB) — mục 3.4.
- **Giao diện sáng của bảng này hỏng từ trước** (không do G3) — ghi thành khung **a3d**, cùng họ a3c (mục 3.5).
- **Nay đủ 4 bộ ảnh chờ anh duyệt:** `anh_cai_dat.png` (V11348) · `anh_a3b.png` (V11349) · `anh_ngay_vn.png` (V11350) · `anh_g3.png` + `anh_g3_mb.png` (bản này).

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của em dán lại.
- **Em hiểu:** làm tiếp các mục mẹ em tự làm được, theo hạn: FU-539 (16/12, đã cài ở V11347) → **FU-496 (17/12 — V11348 · V11349 · V11350 · bản này)** → FU-493 (19/12) → FU-501 (30/12).
- **Phạm vi QD-101** (owner 14/12 ~18:40), nguyên văn:
  - «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục · dựng bộ ảnh · …)»
  - «CHƯA ĐƯỢC: đổi số / prompt / roster / cấu hình máy chủ nào nhân danh QD-101 … cài giao diện khi chưa có ảnh duyệt.»
- Trong phiên không có câu owner nào khác sau 19:43.

## 3. Đào bới / phát hiện

### 3.1 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (chỉ đọc máy chủ, băm bỏ CR): `main.py` 245d0219cacf · `app.js` cf0d5a484609 · `index.html` 10cb552d3a06 · `combo_super.py` 6d609660a47a · `model_registry.py` 4d421b4dedbf · `model-names.js` 413305444e25 · `styles.css` 8422537fb00d — **khớp cả bảy**. Ảnh TRƯỚC là đúng bảng anh đang thấy.

### 3.2 Dữ liệu thật — hàm route chạy trên bản chép thư mục máy chủ

- `fu496/doc_du_lieu_g3.py`: chép thư mục mã (bỏ DB, nhật ký, tệp `.env*`) và chép DB (mở nguồn ở chế độ chỉ đọc) vào một thư mục tạm trên máy chủ; chặn mạng; `SESSION_SECRET` giả; cổng admin thay bằng hàm rỗng **chỉ trong tiến trình thử**.
  - Trình chạy **từ chối** nếu đường DB hoặc `main.py` nằm ngoài bản chép.
  - Chạy `get_prediction_quality` hai lần: mã đang phục vụ (sha khớp kho) rồi mã đã vá. Xoá bản chép trong `finally` — kết quả báo đã xoá.
- **Kết quả lúc 22:12** (công tắc luật `off`, `MINED_RULES_APPLY_TO = 'all'` ở cả hai lần chạy):

  | miền | luật hôm nay | tỉ lệ trúng TB của luật | sức mạnh | trang cũ in |
  |---|---|---|---|---|
  | MN | 5/35 | 94,2% | moderate | «nên tin tưởng khuyến nghị» · «✅ Phù hợp» · 💡 «Có 5 rules hỗ trợ (moderate)» |
  | MT | 5/35 | 83,5% | strong | như trên + thẻ «📐 CÓ RULES» |
  | MB | 5/35 | 64,7% | strong | như trên + thẻ «📐 CÓ RULES» |

- Tỉ lệ trúng này là số **trong cửa sổ** khai mỏ lưu ở bảng `mined_rules` (12W/16W); route xếp chọn 5 luật theo chính các số đó (`cumulative_rank_score` · `hr_12w` · `hr_16w`), nên đây là số trong mẫu. **Ngoài cửa sổ:** em chưa đo cho đúng 35 luật này; họ luật gần nhất đã đo ngoài mẫu là 28 luật «đạt» BH-pass V10636 — trong mẫu hơn nền +4,0 điểm (nền đúng), đo tiến 03/06 → 29/11 trúng 60,0% so với nền 60,4% (RL-092). Câu «nên tin tưởng khuyến nghị» vì thế không có căn cứ cả khi luật bật; G3 chỉ xử phần «luật đã tắt», còn sửa định nghĩa là nhóm 2.

### 3.3 Quét cả họ trong bảng (§60) và quét ngược toàn kho

- Đọc trọn `renderQualityPanel` (`app.js:2076-2345`) và khối chấm khuyến nghị (`main.py:4999-5094`). Mọi chỗ của bảng có dính tới luật:

  | chỗ | dính luật thế nào | xử ở |
  |---|---|---|
  | ô «📐 Rules» · «🎯 Rule HR» | số luật · tỉ lệ trúng | G3 (nhãn ⏸, giữ số) |
  | «🔗 Rules-Model» | nhãn ALIGNED cần luật mạnh/TB | G3 |
  | thẻ «📐 CÓ RULES» / «📐 RULES YẾU» | theo số luật mạnh | G3 |
  | tiêu đề khối luật · câu chốt | lời khuyên | G3 |
  | dòng 💡 lý do khuyến nghị | máy chủ ghi «Có N rules hỗ trợ» (`main.py:5079-5080`) | G3 (sửa ở máy chủ) |
  | dấu ✅/🟡 bảng WR 14 ngày | nhãn Rules-Model | G3 |
  | «⭐ Điểm tổng hợp» · «Tin cậy» | công thức cộng 0,25 × điểm luật (`main.py:5015`) | **nhóm 2** |
  | thẻ «✅ AN TOÀN» | điều kiện có vế «luật mạnh/TB» (`main.py:5064`) | **nhóm 2** |

- Quét ngược toàn kho (bỏ các bản cũ lưu trữ) các chuỗi sẽ đổi (`hỗ trợ quyết định` · `nên tin tưởng khuyến nghị` · `rules hỗ trợ` · `RULE_SUPPORTED` · `why_recommended` · `prediction-quality` · `renderQualityPanel`), phân loại (RM-09):
  - `_v11120_thu_chan_fu438.py` · `_v11126_thu_chan_fu438_p0a.py` — phép thử cổng admin FU-438, chỉ soi route có gọi `_cong_bundle_admin`; bản vá không đụng dòng đó ⇒ **không ảnh hưởng**.
  - `main.py:5061/5067` — máy chủ vẫn phát thẻ `RULE_SUPPORTED` / `LOW_RULE_SUPPORT`; giao diện gộp thành «⏸ LUẬT ĐÃ DỪNG» khi luật dừng ⇒ **chủ ý giữ**.
  - `prediction_trace.jsonl` · DB — dữ liệu, không phải mã.
  - Chuỗi `app.js?v=` (sẽ đổi khi cài) chỉ có trong `_bump_cache.py` — công cụ một lần từ 02/2026, không phải cổng.

### 3.4 Nhóm 2 — phần luật trong «Điểm tổng hợp» / «Tin cậy» / «AN TOÀN» (`fu496/nhom2_g3.py` → `nhom2_g3.txt`)

- Dựng lại công thức `main.py:5015` (0,60 × WR + 0,25 × điểm luật ÷ 100 + 0,15 × thưởng đa dạng) và **kiểm khớp số máy chủ trả: 33/33 model**, 3 miền.
- Điểm luật trung bình hôm nay > 100 (MN 119,3 · MT 108,3 · MB 102,1) ⇒ phần luật cộng **+29,8 / +27,1 / +25,5 điểm**, vượt trần danh nghĩa 25.

  | miền | khuyến nghị | «⭐ Điểm tổng hợp» | bỏ phần luật | «Tin cậy» | bỏ phần luật |
  |---|---|---|---|---|---|
  | MN | xgboost WR 93,3% | 96/100 | 66/75 | CAO | CAO |
  | MT | combo-no-token WR 86,7% | 94/100 | 67/75 | CAO | CAO |
  | MB | lstm WR 66,7% | 76/100 | 50/75 | **CAO** | **TB** |

- Thẻ «✅ AN TOÀN» có ở cả 3 miền; điều kiện của nó gồm «luật mạnh/TB».
- **Thứ tự khuyến nghị nếu bỏ phần luật** (kiểm bằng cách sắp như `main.py:5051`, đối chiếu khuyến nghị + 2 thay thế máy chủ trả): khuyến nghị chính + 2 thay thế (thứ trang hiện) **giữ nguyên 3/3 miền**; thứ tự đầy đủ **đổi ở MN và MT** — model không có dòng `alignment` (MN `claude-sonnet-4-6`, MT `glm-5.1`) được chấm bằng WR trần (`main.py:5048`), không cộng luật, nên dịch từ hạng 12 lên hạng 8 / 9.
- Đổi định nghĩa điểm / tin cậy / thẻ là đổi số hiển thị ⇒ cần mã QD (QD-101 «CHƯA ĐƯỢC đổi số»). Em không đề xuất con số thay.

### 3.5 Giao diện sáng của bảng — hỏng từ trước (khung a3d)

- Ảnh `fu496/anh_g3_sang.png` (giao diện sáng, cùng dữ liệu): ngay bản **TRƯỚC**, tên model khuyến nghị (chữ #FFFFFF), tên model bảng WR (#D4E4D4) và khối «Realtime status» (#dff7ff) nằm trên nền sáng ⇒ gần như không thấy.
- Màu xám #A8C8A8 bản SAU dùng là màu trang đã dùng sẵn (dòng «Thay thế», dòng làm mới) — mờ ngang các chữ đó; ô «Rule HR» còn dễ đọc hơn trước (trắng → xám).
- Cùng họ a3c (giao diện sáng trang Cài đặt làm nửa chừng) ⇒ ghi khung **a3d**, chờ anh một quyết định chung.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 4. Hướng xử lý và vì sao chọn

- **Đọc công tắc, không gõ cứng:** máy chủ trả `che_do_luat` = đúng biến `MINED_RULES_MODE` mà combo-super đọc ở PHASE 3c / 4. Mai này bật lại luật bằng QD mới thì bảng tự trở lại như cũ, không phải sửa giao diện lần nữa (K2).
- **Máy chủ cũ không có trường ⇒ hiện y như trước** (K1): không suy trạng thái «đã dừng» từ chỗ thiếu dữ liệu (bài học nhãn trạng thái phải buộc vào bằng chứng). Cài lệch nhịp (giao diện trước, máy chủ sau) cũng không hiện sai.
- **Sửa câu «Có N rules hỗ trợ» ở máy chủ, không cắt chữ ở giao diện:** câu được dựng ở `main.py:5080`; sửa tại nguồn thì không phải để giao diện dò chữ của máy chủ.
- **Giữ số, chỉ đổi nhãn:** ẩn số luật hay đổi điểm là nhóm 2. G3 chỉ làm phần QD-101 cho phép (chữ / nhãn), số vẫn hiện để tra cứu.
- **Dữ liệu ảnh = hàm route thật trên bản chép**, không viết tay JSON: cùng lúc chứng minh máy chủ vá chỉ đổi đúng hai thứ đã khai (K4).

## 5. Đã làm gì

Theo §60.4, mỗi chỗ ghi trạng thái trước / sau / phiên bản / phép kiểm. **Tất cả là đề xuất, chưa cài.** Khi luật bật (`che_do_luat` khác `off`) hoặc máy chủ cũ ⇒ mọi chỗ dưới đây hiện y như TRƯỚC.

| chỗ | TRƯỚC (đang phục vụ) | SAU khi công tắc `off` (đề xuất) | phiên bản | kiểm |
|---|---|---|---|---|
| `main.py:4880` khối `rule_support[miền]` | không có trường công tắc | thêm `"che_do_luat": MINED_RULES_MODE` | chưa cài | K4 |
| `main.py:5079-5080` lý do khuyến nghị | luôn ghi «Có N rules hỗ trợ (…)» khi luật mạnh/TB | thêm điều kiện `MINED_RULES_MODE != 'off'` | chưa cài | K4 (bỏ 3 đoạn, máy chủ cũ có 3) |
| `app.js:2130` | — | `const luatDung = rs.che_do_luat === 'off';` | chưa cài | K1 · K2 |
| `app.js:2159-2160` «🔗 Rules-Model» | «✅ Phù hợp» / «🟡 Tạm ổn» / «⚠️ Chưa rõ» | «⏸ luật đã dừng» (xám) | chưa cài | K3 |
| `app.js:2190-2191` «📐 Rules» | «5/35 💪» màu mạnh/yếu | «⏸ đã dừng · 5/35» (xám) | chưa cài | K3 |
| `app.js:2196` «🎯 Rule HR» | «64.7%» trắng | «⏸ 64.7%» (xám) | chưa cài | K3 |
| `app.js:2206-2214` thẻ | «📐 CÓ RULES» / «📐 RULES YẾU» | một thẻ xám «⏸ LUẬT ĐÃ DỪNG» | chưa cài | K3 |
| `app.js:2224` tiêu đề | «📐 Rules hôm nay — hỗ trợ quyết định:» | «📐 Luật hôm nay — ⏸ đã dừng trong dự đoán (QD-091 14b), chỉ để tra cứu:» | chưa cài | K3 |
| `app.js:2297-2300` câu chốt | «📐 Rules ủng hộ mạnh — nên tin tưởng khuyến nghị» (≥ 60) · «… trung bình — nên kiểm tra thêm» · «Rules yếu — cần thận trọng …» | «⏸ Luật đang TẮT trong mọi đường dự đoán (QD-091 14b) — số trên chỉ để tra cứu, không dùng để đánh giá khuyến nghị» | chưa cài | K3 |
| `app.js:2314` dấu bảng WR | ✅ (ALIGNED) / 🟡 (MODERATE) | không gắn | chưa cài | K3 (18 ⇒ 0) |

Mỗi chỗ sửa kèm chú thích `FU-496 G3: …` nói lối sai cũ.

**Tệp mới / sửa** (thư mục `docs/phien_20261206/chi_thi_1412/fu496/`):

- `de_xuat_g3.py` (mới): bản sửa `main.py` 2 chỗ + `app.js` 8 chỗ; tự kiểm (mỗi chuỗi cũ khớp đúng 1 lần · `main.py` biên dịch được · `node --check` `app.js`) + phép K1–K4 chạy nguyên văn `getModelShortName` + `renderQualityPanel` trong Node.
- `doc_du_lieu_g3.py` (mới, kho riêng) → `du_lieu_g3.json` (kho riêng — có danh sách model bỏ phiếu từng số, dữ liệu admin).
- `anh_g3.py` → `anh_g3.png` (cả 3 miền) · `anh_g3_mb.png` (Miền Bắc ×2) · `anh_g3_sang.png` (giao diện sáng, cho khung a3d).
- `nhom2_g3.py` → `nhom2_g3.txt` (mục 3.4).
- `ghi_tai_lieu_v11351.py`.
- `KE_HOACH_BO_ANH.md` (sửa): ảnh G3, dòng G3 nhóm 1 «đã dựng», dòng mới «G3-số» nhóm 2, khung mới a3d.

**Tài liệu:** khối FU-496 mới (vẫn `MEASURED_BUT_NOT_FIXED`, hạn 17/12) · bốn mặt version · một dòng kết quả trong sổ tương tác (`CHỜ_OWNER`).

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 6. Cổng kiểm

- `de_xuat_g3.py` ⇒ `DE_XUAT_G3=AP_DUOC`:
  - `main.py` áp 2/2 chỗ, biên dịch được; `app.js` áp 8/8 chỗ, `node --check` đạt.
  - **K1** mã vá + dữ liệu máy chủ cũ (không trường) ⇒ HTML **y hệt** mã cũ.
  - **K2** mã vá + `che_do_luat = 'soft'` ⇒ **y hệt** mã cũ.
  - **K3** mã vá + dữ liệu máy chủ vá (`off`) ⇒ «⏸» 17 chỗ, không còn chuỗi khuyên dùng luật nào, dấu bảng WR 18 ⇒ 0; mã cũ cùng dữ liệu còn 4/8 chuỗi («nên tin tưởng khuyến nghị» · «hỗ trợ quyết định» · «📐 CÓ RULES» · «✅ Phù hợp») ⇒ phép chặn được (RM-15).
  - **K4** dữ liệu máy chủ vá = máy chủ cũ + trường `che_do_luat` − 3 đoạn «Có 5 rules hỗ trợ» (máy chủ cũ có đủ 3 ⇒ phép chặn được); ngoài hai mốc giờ chạy (`computed_at` · `data_health.last_updated`) **không khác gì** ⇒ máy chủ không đổi số nào.
- `doc_du_lieu_g3.py` ⇒ `DOC_DU_LIEU_G3=XONG` (sha `main.py` bản chép 245d0219cacf = kho; bản chép đã xoá).
- `so_sha_trang.py` ⇒ `SO_SHA_TRANG=KHOP` (7 tệp, mục 3.1).
- `nhom2_g3.py` ⇒ `NHOM2_G3=XONG` (công thức dựng lại khớp 33/33).
- `anh_g3.py` ⇒ `ANH_G3=XONG` ×3. Em đã xem cả ba ảnh trước khi gửi.
- `ghi_tai_lieu_v11351.py` chạy khô rồi `--ghi` · `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v10920_decision_ledger.py` · `_v20261214_kiem_qd101.py` · `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` · `_v10921_report_gate.py` ① và ② — kết quả ghi trong `CONVERSATION_CONTEXT_V11351_20261214.md`.
- Phiếu cài 6 mục: không áp dụng vì bản này không cài gì. Khi anh duyệt ảnh, phiếu phải có thêm (khác các khung trước): đổi `main.py` ⇒ **khởi động lại dịch vụ `lottery`, so PID trước/sau, băm 4 bảng khoá**, cài sau 18:45 hoặc ngoài khung cấm; đổi `app.js?v=` trong `index.html:1107`.

## 7. Vướng vấp

- **Em nói sai một nửa trong lúc làm (chưa công bố ở đâu):** khi đọc công thức điểm, em nhắn anh «phần luật giống nhau cho mọi model cùng miền, nên không đổi thứ tự khuyến nghị». Phép máy (mục 3.4) cho thấy đúng ở tầng trang hiện (khuyến nghị + 2 thay thế, 3/3 miền) nhưng **sai ở thứ tự đầy đủ** (đổi ở MN, MT) — vì model không có dòng `alignment` không được cộng luật. Câu đúng là câu ở mục 3.4.
- **Phạm vi G3 nới hai chỗ sau lần chạy đầu:** bản đề xuất đầu chỉ có 1 chỗ máy chủ + 7 chỗ giao diện. Quét theo §60 trên dữ liệu thật mới thấy dòng 💡 «Có 5 rules hỗ trợ» (máy chủ dựng) và dấu ✅/🟡 bảng WR ⇒ thêm 2 chỗ, chạy lại bản chép máy chủ. Cũng thấy «Điểm tổng hợp / Tin cậy / AN TOÀN» dính luật nhưng là số ⇒ tách sang nhóm 2.
- **Bản nháp mục 3.2 dẫn RL-092 quá tay:** viết «khi luật còn chạy, luật «đạt» trúng 60,0% so với nền 60,4%» như thể nói về chính 35 luật trên bảng; RL-092 thật ra đo 28 luật BH-pass V10636. Cổng cửa sổ chọn (`_v11088`, thước TW-003) bắt dòng `CODE_DID` ⇒ em viết lại mục 3.2 đủ hai vế (trong cửa sổ khai mỏ · ngoài cửa sổ chưa đo cho 35 luật này, họ gần nhất RL-092) trước khi công bố.
- **Công cụ ghi tệp cắt dấu cách cuối dòng:** `app.js:2297` có một dấu cách sau `'…khuyến nghị'`; chuỗi cũ trong đề xuất mất dấu cách nên khớp 0 lần. Dựng lại bằng `chr(32)` trong mã.
- **Khung ảnh lần đầu lồng khối SAU vào trong khối TRƯỚC** (mẫu cắt thiếu một thẻ đóng) — sửa trước khi xem bản cuối.
- **K4 lần đầu báo lệch** vì `data_health.last_updated` là giờ chạy (hai lượt cách nhau 8 giây) — phép nay bỏ đúng hai mốc giờ chạy, không bỏ gì khác.

## 8. Gỡ về

Không áp dụng vì bản này không cài, không đổi mã đang phục vụ, không ghi DB. Gỡ tài liệu = `git revert` commit V11351.

## 9. Theo dõi tiếp

| mục | việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|---|
| FU-496 | anh duyệt 4 bộ ảnh: `anh_cai_dat.png` (chọn A hay B — B cần mã QD) · `anh_a3b.png` · `anh_ngay_vn.png` · **`anh_g3.png` + `anh_g3_mb.png`**; duyệt rồi em lập phiếu cài 6 mục. Ba bộ đầu chỉ tệp tĩnh; G3 đổi `main.py` ⇒ khởi động lại `lottery` + so PID + băm 4 bảng | **chờ anh duyệt ảnh** | 17/12 |
| FU-496 | a3c + a3d — giao diện sáng trang Cài đặt và bảng chất lượng trang chủ: làm nốt, hay khoá trang quản trị ở giao diện tối | **anh chọn** | 17/12 |
| FU-496 | G3-số (nhóm 2): bỏ phần luật khỏi «Điểm tổng hợp» / «Tin cậy» và vế luật khỏi «AN TOÀN» khi công tắc `off` — hay giữ nguyên | **anh quyết (cần mã QD)** | 17/12 |
| FU-496 | dựng tiếp nhóm 1: F tab Phase /monitoring · v2-3 khung học thuyết /du-doan-test · v2-5 huy hiệu V98 | em | 17/12 |
| FU-496 | nhóm 2 còn lại (cần QD): huy hiệu «xx% 30d» so nền · các định nghĩa «WR» · /pnl · Coverage/Lift/EV · /user-view · /v82 NT | anh quyết từng khung | 17/12 |
| FU-539 | nghiệm thu lượt cào tự nhiên 15/12 sau 18:45 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) rồi 539a · 539b | lịch xổ 15/12 | 16/12 |
| FU-493 | F05 thử trên bản chép máy chủ (F1–F3) + ghi F4, trước lượt học lại Chủ Nhật 20/12 | em | 19/12 |
| FU-501 | 4 sửa G6 + thử chặn + phiếu cài, tải trước 01/01 20:30 | em | 30/12 |
| FU-183 | ghi đè V10640 MN — xét lại theo mốc | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** (1) chọn **A** hay **B** cho tab «Hiệu quả» (ảnh V11348); (2) duyệt khung a3b (ảnh V11349); (3) duyệt khung v2-11 (ảnh V11350); (4) duyệt khung **G3** (`evidence/anh_g3.png` · `evidence/anh_g3_mb.png`); (5) chọn hướng cho a3c + a3d; (6) G3-số: giữ nguyên hay ra QD bỏ phần luật khỏi điểm / tin cậy.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · QD-101 (14/12 ~18:40) «agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: đổi số … cài giao diện khi chưa có ảnh duyệt» · QD-091 14b luật TẮT trong đường dự đoán | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 · QD-091 · QD-095 |
| `CODE_DID` | công tắc `MINED_RULES_MODE = 'off'`; route vẫn tính và trả số luật (số trúng trong cửa sổ khai mỏ; ngoài cửa sổ chưa đo cho 35 luật này — mục 3.2), câu «Có N rules hỗ trợ», điểm cộng 0,25 × điểm luật; giao diện in «hỗ trợ quyết định» · «nên tin tưởng khuyến nghị» ở cả 3 miền ngày 14/12 | `main.py:129` · `:4872-4882` · `:5015` · `:5064` · `:5079-5080` · `app.js:2130-2314` · `du_lieu_g3.json` · `nhom2_g3.txt` · `so_sha_trang.py` KHOP |
| `DOC_SAID` | QD-095: nhãn luật tay + bảng luật «đóng băng» · QD-096 ảnh «Luật: TẮT» (trang khác) · kế hoạch bộ ảnh dòng G3 | `docs/OWNER_DECISION_LEDGER.json` · `KE_HOACH_BO_ANH.md` |
| lệch | `OWNER_SAID` ≠ `CODE_DID`: owner đã tắt luật (QD-091 14b) nhưng bảng trang chủ vẫn khuyên tin khuyến nghị theo luật, và «Điểm tổng hợp / Tin cậy» vẫn cộng phần luật — G3 xử phần nhãn, phần số chờ QD | mục 3.2 · 3.4 |

Code đi trước tài liệu: không — bản này không đổi mã đang phục vụ; tệp mới vào kho cùng commit với tài liệu V11351.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11351 — FU-496 khung G3 xong, nay 4 bộ ảnh chờ owner duyệt (tab «Hiệu quả» A/B · a3b · v2-11 · G3), chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận G3 khác ba khung trước: có đổi `main.py` (chỉ chữ, không đổi số) nên lượt cài phải khởi động lại dịch vụ và so PID; (3) ghi nhận việc chờ owner quyết: G3-số (bỏ phần luật khỏi «Điểm tổng hợp» / «Tin cậy» — Miền Bắc 14/12 «Tin cậy: CAO» chỉ nhờ phần luật) và a3c + a3d giao diện sáng; (4) theo dõi nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539).
