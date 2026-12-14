# REPORT V11357 — FU-496 đợt 1: cài 4 khung giao diện chỉ có MỘT phương án (a3b · ngày VN · G3 chữ · v2-3) + ghi chỉ thị 15/12 (QD-102) + rà soát QD-038 (giữ học lại hằng tuần)

**Ngày:** 15/12/2026 (02:10 → 03:0x) · **Tầng:** ĐÃ CÀI (DEPLOYED) 02:32 · ĐÃ KIỂM SAU CÀI 02:35 bằng máy · hiển thị trên trình duyệt owner (trang đòi
đăng nhập admin): **chưa có người xem** · **Căn cứ:** QD-102 (owner 15/12 02:10:51) · QD-086 C4 · QD-097.

## 1. Tóm tắt

- Owner chuyển chỉ thị TanPhatAI kèm lời «xem và xử lý tiếp nha em». Agent ghi **QD-102**, chép nguyên văn bài vào kho, và bắt đầu từ việc
  «phần xác định rõ thì lập phiếu, kiểm tra và cài theo đúng cổng».
- Đối chiếu 7 bộ ảnh FU-496 đã trình (V11348–V11354): **4 khung chỉ có một phương án** ⇒ cài; **3 khung có A/B** («Hiệu quả» trang Cài đặt · F ·
  v2-5) ⇒ hỏi lại anh từng khung (mục 9). Không gộp đổi cách tính, quyền, quy tắc hay xoá chức năng vào lần cài này.
- Cài 15/12 **02:32** (11 tệp, một lần khởi động lại dịch vụ), phiếu 6 mục; kiểm sau cài **ĐẠT**: tệp và trang đang phục vụ đúng bản mới, số khuyến
  nghị / số lane **không đổi** (route chạy trên bản chép máy chủ), nội dung dòng cũ 4 bảng khoá giữ nguyên.
- **QD-038 tới hạn rà soát 15/12:** GIỮ nhịp học lại hằng tuần. Lịch thật đối chiếu: 7 Chủ Nhật liền 01/11 → 13/12 đều chạy, lượt kế tiếp 20/12 02:00.
  Không nói học hằng tuần làm tăng tỉ lệ trúng.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (chép nguyên văn: `docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`); IDE báo anh đang mở `fu496/anh_f.png` | YÊU_CẦU · XÁC_NHẬN |

Khối «Chỉ thị đề xuất» trong bài (chữ của TanPhatAI, anh chuyển để làm — cùng tiền lệ QD-099):

> **Anh đã duyệt các ảnh anh xem.** Đối chiếu lời duyệt với từng ảnh và phương án cụ thể; phần xác định rõ thì lập phiếu, kiểm tra và cài theo đúng
> cổng. Chỉ hỏi lại khung A/B nào không xác định được, không hỏi lại cả bộ. Không gộp đổi tính toán, quyền hay quy tắc vào duyệt ảnh.
>
> **Giữ chủ trương học lại hằng tuần.** Đối chiếu QD-038 và lịch đang chạy; trước lượt tiếp theo trình ngắn kết quả F1/F2 và D1–D5 …
>
> **FU-539** · **FU-493/F05** · **Prompt** · **G6 và tài liệu** — (nguyên văn đủ trong tệp chép bài; thi hành ở các bản sau — mục 9).

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này.

## 3. Đào bới / phát hiện

1. **Ánh xạ «các ảnh anh xem» ⇒ từng khung.** Chuỗi V11347–V11356 trình 7 bộ ảnh FU-496. Một phương án: a3b (V11349) · v2-11 ngày VN (+ v2-6) ·
   G3 bảng luật trang chủ · v2-3 thẻ «🧭 Luật → Prompt» (V11353). Hai phương án: «Hiệu quả» trang Cài đặt (V11348: B = A + che 4 số % — đổi số hiển
   thị) · F tab V87 (V11352: A gỡ 3 tab — gỡ chức năng) · v2-5 khung V98 (V11354: B gỡ hẳn — hạ mốc C22). Bộ ảnh cũ hơn (phần 1 ngày 08–09/12 ·
   ảnh lịch sử /choi) không nằm trong chuỗi này ⇒ không coi là đã duyệt.
2. **Chỗ chồng khung:** dòng định nghĩa biến chữ `--chu-nhan` thuộc khung «Hiệu quả» (a3) nhưng a3b cần nó; cả A lẫn B của «Hiệu quả» đều có a3 ⇒
   cài dòng định nghĩa cùng a3b không vượt phạm vi. Hai chỗ «hôm nay» của settings.js (v2-6) có ở ảnh ngày VN (một phương án) và ở cả A lẫn B của
   «Hiệu quả» ⇒ cài được. Ô «Luật» (`weight-manual-rules`) vẫn tô `var(--accent)` — nó đổi số «30%» ⇒ «—», thuộc khung «Hiệu quả», để nguyên.
3. **Kho trộn hai kiểu xuống dòng** (main.py · app.js · settings.js … LF; settings.html · search.html · index.html … CRLF), còn **máy chủ lưu cả 11
   tệp dạng LF**. Bộ ghép giữ kiểu của kho; bộ cài tải lên dạng LF; so sánh mọi sha theo kiểu bỏ CR. Diff kho gọn (206 dòng thêm / 60 bớt).
4. **Cổng QD-096 dò đúng chuỗi phiên bản `settings.js?v=20261205-qd096`** (dòng dò + ca thử chặn) ⇒ đổi phiên bản phải sửa cổng theo; sau sửa cổng vẫn
   chặt như cũ (KIEM_QD096=DAT · thử chặn 10/10 trên cây tạm và trên kho).
5. **Cổng QD-100 K3** chặn cài khung ảnh phần 1 khi chưa có QD nêu đúng khung — v2-3 không thuộc phần 1; chạy lại sau cài: KIEM_QD100=DAT. QD-102 viết
   tránh các mã mà công cụ khác coi là giấy duyệt khi đi cùng trạng thái OWNER_APPROVED (soát `doi_anh_chup_f19` · `kiem_qd100`).
6. **Sổ quyết định đang ở dạng thụt lề 2** (khuôn ghi sổ QD-099 kiểm dạng thụt lề 1 ⇒ chạy khô báo lệch); bộ ghi QD-102 theo dạng thật, không đổi dạng.
7. **Lịch học lại thật (DB máy chủ, chỉ đọc):** `training_history` từ 01/11 — 01/11 · 08/11 · 15/11 · 22/11 · 29/11 · 06/12 · 13/12, mỗi Chủ Nhật 12 dòng
   (`_retrain_all` 9 + `guard` 3) + lượt riêng LSTM 02/12 (3 dòng); job «🧠 Auto Retrain (sun 02:00)» nạp lại sau khởi động 02:32 ⇒ khớp QD-038.
8. **Route thật trên bản chép máy chủ** (main.py đã ghép, chặn mạng, DB chép, xoá bản chép): G3 thêm `che_do_luat = off` cả 3 miền, bỏ 3 đoạn «rules hỗ
   trợ» khỏi lý do khuyến nghị, **số khuyến nghị cũ = mới**; v2-3 MB `live_official` True → False, trạng thái đủ 3 miền, **số lane cũ = mới**.
9. **Quét ngược §60** năm họ dấu vết (mục 6) — mọi chỗ đều có nhãn; `user-view.html` còn nhãn phiên bản cũ nhưng trỏ `user-view.js` (tệp khác, không đổi).

## 4. Hướng xử lý và vì sao chọn

- Cài **chỉ** 4 khung một phương án, đúng chữ chỉ thị «phần xác định rõ». Ba khung A/B mỗi khung có một vế đổi số / gỡ chức năng / hạ mốc C22 — đúng
  loại thay đổi chỉ thị bảo «không tự nhiên được duyệt chỉ vì nằm cạnh ảnh» ⇒ hỏi lại từng khung, không chọn thay anh.
- Chuỗi cũ/mới lấy **nguyên** từ các tệp đề xuất đã dựng ảnh (`chi_thi_1412/fu496/de_xuat_*.py`), không chép tay ⇒ thứ cài đúng là thứ trong ảnh; phép
  thử của từng đề xuất chạy lại trên bản ghép.
- Một lượt cài, một lần khởi động lại (main.py cần nạp lại; trang và JS phục vụ thẳng từ đĩa). Khung giờ 02:3x: ngoài giờ cấm, tránh hai job
  ban đêm 03:20 và 03:50.

## 5. Đã làm gì

| khung | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| a3b | 6 chỗ chữ tô `var(--accent)` (màu NỀN sau v2-polish-v3 ⇒ chữ chìm) ở trang Cài đặt + 2 chỗ trong settings.js; nút «Import Prompt Chuẩn» chữ trắng trên nền sáng | 4 + 2 chỗ dùng biến chữ `--chu-nhan` (#a78bfa) · ô đếm luật #a78bfa cố định · nút dùng `--accent-foreground`; còn 1 chỗ `--accent` thuộc khung «Hiệu quả» | V11357 · 15/12 02:32 | T3: html 6 → 1 · js 2 → 0 · bản cũ 0 `var(--chu-nhan)` |
| v2-11 (+ v2-6) | «hôm nay» = `new Date().toISOString()` (ngày UTC) ⇒ mở trang 00:00–07:00 giờ VN hiện hôm trước: search.html (ô ngày + 4 nút) · accuracy.js (30 ngày) · pnl-tracker.html `todayVN()` · settings.js 2 chỗ | `new Date(Date.now() + 7 giờ)` rồi đọc trường UTC — đúng ở mọi múi giờ máy | V11357 | T5: cũ sai 20 ca ở máy giờ VN · mới đúng 120/120 ca, 3 múi giờ × 8 mốc |
| G3 chữ | luật TẮT mà trang chủ vẫn in «Rules ủng hộ mạnh — nên tin tưởng khuyến nghị» · «📐 CÓ RULES» · «✅ Phù hợp» · lý do khuyến nghị có «Có N rules hỗ trợ» | máy chủ trả `rule_support[miền].che_do_luat`; luật `off` ⇒ nhãn «⏸ luật đã dừng», bỏ đoạn «rules hỗ trợ», bỏ dấu Rules-Model ở bảng WR; luật bật ⇒ vẽ y hệt cũ | V11357 | T6 K1–K4 · route: số khuyến nghị cũ = mới |
| v2-3 | thẻ «🧭 Luật → Prompt» /du-doan-test ghi cứng MB «ĐANG CHẠY OFFICIAL THẬT» (prompt chính thức thuần ngữ cảnh từ lượt 04/12) + lịch / ghi chú đã hết đúng | trạng thái đọc từ công tắc / sổ quyết định (ĐÃ DỪNG / ĐANG CHẠY / KHÔNG XÁC ĐỊNH / không có), từng tầng một dòng; bỏ 10 câu cũ | V11357 | T7 K1–K6 · route: MB `live_official` False, số lane cũ = mới |
| phiên bản | `app.js?v=20261202-v11224-fu496` · `accuracy.js?v=20261202-v11224-fu496` · `settings.js?v=20261205-qd096` | cả ba `?v=20261215-fu496d1` (trình duyệt không giữ JS cũ) | V11357 | T8 · trang đang phục vụ trả sha mới |
| cổng QD-096 | dò `settings.js?v=20261205-qd096` | dò `settings.js?v=20261215-fu496d1`; ca thử chặn đổi về chuỗi cũ | V11357 | KIEM_QD096=DAT · thử chặn 10/10 |

Ghi sổ: **QD-102** (`docs/OWNER_DECISION_LEDGER.json`, kèm phép máy `docs/phien_20261206/chi_thi_1512/kiem_qd102.py` — KIEM_QD102=DAT, thử chặn 5/5) ·
**QD-038** thêm dòng rà soát 15/12 (giữ; hạn rà mới 15/03/2027) · `docs/SO_TUONG_TAC_OWNER.md` một dòng 15/12 02:10:51.
Tệp: `docs/phien_20261206/chi_thi_1512/fu496_dot1/` — `va_fu496_dot1.py` (bộ ghép + T1–T9) · `phieu_cai_fu496_dot1.md` · `quet_nguoc_dot1.py`.

## 6. Cổng kiểm

**Phiếu cài 6 mục** (`fu496_dot1/phieu_cai_fu496_dot1.md`, trích):

| # | mục | nội dung |
|---|---|---|
| 1 | Quyền | không thêm route, không đổi đăng nhập; API có trường mới vẫn đòi admin; khách: `/choi` 401 · bảng vốn 401 · `/du-doan-test` 401 · `/pnl-tracker` chuyển về đăng nhập — trước = sau |
| 2 | Giờ cấm | cài 02:32 — ngoài 05:00–06:30 / 15:00–18:45, không rơi phút :04–:06, tránh 03:15–03:25 và 03:45–03:55 |
| 3 | Phép kiểm riêng | T1–T9 `THU_FU496_DOT1=DAT` (bảng mục 5); route bản chép máy chủ `DOC_DU_LIEU_DOT1=DAT` |
| 4 | Điểm dừng | sha lạ · dịch vụ không lên · PID không đổi · số job nạp lại ≠ 19 · Traceback · khách hết 401 · trang/JS không ra sha mới · bảng khoá đổi · route bản chép sai ⇒ tự dừng |
| 5 | Gỡ về | mục 8 |
| 6 | Kiểm sau cài | thứ ĐANG PHỤC VỤ — mục dưới |

**Kiểm sau cài (02:35, bằng máy):** sha 11 tệp trên máy chủ = bản đợt 1 · PID đổi · 19/19 job nạp lại · Traceback 0 · health 200 · khách vẫn bị chặn ·
`/app.js` `/settings.js` `/accuracy.js` (chuỗi `?v=` mới) và `/` `/settings` `/accuracy` `/search` trả **đúng sha bản mới** (trước cài trả sha bản cũ) ·
route trên bản chép của cây đang phục vụ: `che_do_luat = off` ×3, không còn «rules hỗ trợ», MB `live_official = False` · nội dung dòng cũ 4 bảng khoá
giữ nguyên. **Phép kiểm sau cài đã chạy thử trên mã CŨ trước khi cài:** bắt 3/3 (route) + 7/7 (trang/JS) — `thu_phep_sau_cai_dot1_out.txt`.

**Quét ngược §60** (`quet_nguoc_dot1_out.txt`, `QUET_NGUOC_DOT1=DAT`, thử chặn 4/4):

| họ | nhãn |
|---|---|
| H1 `toISOString()` giao diện | ĐÃ SỬA 8 · CHÚ THÍCH 7 (review-dashboard sửa từ V10964) |
| H2 chữ tô `--accent` | 1 — ô «Luật» thuộc khung «Hiệu quả» chờ chọn |
| H3 chuỗi phiên bản cũ | LỊCH SỬ 28 (tài liệu / bộ cài cũ) · BỘ GHÉP 12 · CA THỬ CHẶN 1 · CHÚ THÍCH 1 · TỆP KHÁC 1 (`user-view.js`, không đổi) |
| H4 chữ khuyến nghị rules cũ | 8 — đều trong nhánh «luật BẬT» của app.js (vẽ y hệt cũ khi luật bật) |
| H5 chữ cũ thẻ doctrine | CHÚ THÍCH 1 · LỊCH SỬ 1 (bộ ghi sổ V10990) |

Cổng quyết định: `kiem_qd102.py` DAT (thử chặn 5/5) · `_v20261205_kiem_qd096.py` DAT (10/10) · `kiem_qd100.py` DAT.

## 7. Vướng vấp

- Bộ ghép lần đầu dừng ở bước «tệp gốc thuần CRLF» — kho trộn hai kiểu xuống dòng (phép đếm `\r` qua Git Bash trước đó đếm sai). Sửa: giữ kiểu từng tệp.
- Quét ngược lần đầu còn 1 chỗ chưa phân loại (`accuracy.js:525`): dòng dùng biến dựng từ «hôm nay +7 giờ» cách 5 dòng, vượt cửa sổ nhìn lại 4 dòng
  của luật phân loại. Đã soát tay đúng là đã sửa; nới cửa sổ lên 8 dòng (không đổi luật, thử chặn vẫn 4/4).
- Bộ ghi sổ theo khuôn QD-099 kiểm dạng thụt lề 1 — sổ đã ở thụt lề 2; đổi bộ ghi theo dạng thật.

## 8. Gỡ về

`python docs/phien_20261206/chi_thi_1512/fu496_dot1/cai_fu496_dot1.py --go-ve` — trả 11 tệp bản trước, khởi động lại, so sha / PID (~1–2 phút); kho:
`git revert` commit V11357. Không có dữ liệu nào phải trả (lần cài không ghi DB). Sổ: xoá QD-102 + dòng rà soát QD-038 (dòng sổ tương tác giữ — chỉ nối).

## 9. Theo dõi tiếp

| việc | trạng thái | ai | chặn ở đâu |
|---|---|---|---|
| FU-496 «Hiệu quả» · F · v2-5 | chờ anh chọn A/B từng khung | owner | câu hỏi cuối tin |
| FU-496 a3c/a3d · G3-số · bộ ảnh phần 1 · ảnh lịch sử /choi | ngoài lần duyệt này | owner | a3c/a3d chung câu «giữ giao diện sáng hay khoá tối»; G3-số đổi điểm hiển thị ⇒ mã QD |
| FU-496 hiển thị đợt 1 trên trình duyệt | đã cài + kiểm máy; chưa có người xem | owner mở trang | trang đòi admin |
| G6: rút lại câu soát bundle vượt phạm vi (V11356 §3.3 + chú giải [8]) · đổi nhãn «THẬT» ⇒ «mô phỏng theo kết quả đã ghi» | bản kế tiếp | agent | cần phiếu cài (script G6 trên máy chủ) |
| FU-493: bản trình ngắn F1/F2 + D1–D5 (trước 20/12 02:00) · báo động lượt kẹt/thiếu AI · D6 · D8 | bản sau | agent → owner | D1–D6 cài phải trình trước; D8 cần mã QD mới |
| FU-539: lượt cào tự nhiên 15/12 từng miền (sau 18:50) + thử nhánh lỗi | hẹn giờ nền đặt sẵn | agent | giờ xổ |
| Prompt: đối chiếu nội dung thật gửi từng hãng | bản sau | agent | chỉ đọc |
| Bảng việc mở (đã cài / đã kiểm sau cài / đã chạy tự nhiên) | bản sau | agent | — |
| FU-501 G6 lượt 01/01/2027 · FU-183 · một mục hoãn | như cũ | — | hạn 02/01 · 26/02 · 02/03 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «Anh đã duyệt các ảnh anh xem… Chỉ hỏi lại khung A/B nào không xác định được» · «Giữ chủ trương học lại hằng tuần» | cùng tệp — chữ của TanPhatAI, không phải nguyên văn owner |
| `CODE_DID` | 11 tệp cài 02:32; PID 3898037 → 3965434; 19/19 job; trang/JS trả sha mới; route bản chép: `che_do_luat = off`, MB `live_official = False`, số không đổi | `fu496_dot1/thu_fu496_dot1_out.txt` · `doc_du_lieu_dot1_out.txt` · kết quả bộ cài (kho riêng) |
| `DOC_SAID` | QD-038 «GIU NGUYEN nhip huan luyen lai hang tuan» · `ngay_ra_soat` 2026-12-15 | `docs/OWNER_DECISION_LEDGER.json` QD-038 |

**Lệch đã thấy:** `DOC_SAID` (thẻ /du-doan-test «MB ĐANG CHẠY OFFICIAL THẬT») ≠ `CODE_DID` (prompt MB thuần ngữ cảnh từ 04/12) — đã sửa ở v2-3.
`DOC_SAID` (QD-038) = `CODE_DID` (lịch tuần chạy đủ) — không lệch.

TanPhatAI cần làm: cập nhật «00 · Current Control» từ V11331 lên V11357 (QD-102 · FU-496 đợt 1 đã cài 15/12 02:32 · QD-038 giữ nhịp tuần, hạn rà 15/03/2027); theo dõi câu trả lời A/B của owner cho ba khung «Hiệu quả» · F · v2-5; không ghi «FINAL» cho FU-496 khi owner chưa mở trang.
