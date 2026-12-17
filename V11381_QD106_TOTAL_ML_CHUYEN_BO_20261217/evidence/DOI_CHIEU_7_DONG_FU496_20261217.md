# FU-496 — đối chiếu 7 dòng của danh sách xem với ảnh owner đã duyệt (17/12/2026 tối)

> **Đọc trước — đây là gì và KHÔNG phải gì.**
> Ảnh chụp trong thư mục này là **mã đang phục vụ + dữ liệu bản chép** chạy trên máy dev, không phải trang thật owner nhìn.
> - **Mã:** 14 tệp FU-496 có sha khớp với tệp trên máy chủ (mục 2).
> - **Dữ liệu:** bản chép DB, kết quả tới **12/12/2026**, không phải dữ liệu 17/12.
> - **Phiên đăng nhập:** admin giả, khoá ký giả, chỉ có trên bản chạy cục bộ.
>
> Không cài gì, không khởi động lại, không ghi gì có nghĩa lên máy chủ (mục 7). Không sửa mã trong `web/`.
>
> Danh sách 7 dòng lấy từ `docs/phien_20261206/chi_thi_1512/fu496_go_ve/THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` mục 4. Ảnh đã duyệt nằm ở `docs/phien_20261206/chi_thi_1412/fu496/`. Mọi ảnh đã duyệt đều được mở xem trước khi so.

## 1. Kết quả gọn

**7/7 dòng khớp nội dung với ảnh đã duyệt.** Không có điểm lệch nào do mã FU-496 gây ra. Những chỗ trông khác đều do dữ liệu bản chép, khung ảnh hoặc môi trường máy dev, giải thích ở cột cuối.

| # | trang · khung | kết quả | ảnh chụp (thư mục này) | ảnh đã duyệt | chỗ trông khác — do đâu |
|---|---|---|---|---|---|
| 1 | `/settings` «Hiệu quả» (B) | **KHỚP** | `chup_d1_hieu_qua_toi.png` · `chup_d1_hieu_qua_1212.png` · `chup_d1_o_gio_ai_mn.png` | `anh_cai_dat.png` | 5 thẻ xếp 4 + 1 hàng vì khung trang thật rộng khoảng 800px, còn ảnh duyệt vẽ 5 thẻ một hàng trong khung rộng hơn ⇒ **khung ảnh**. Trọng số nguồn 34% (ảnh duyệt 37%) ⇒ **dữ liệu**, khác ngày |
| 2 | `/settings` a3b | **KHỚP** | `chup_d2_cau_hinh_luat_toi/sang.png` · `chup_d2_luat_tay_toi/sang.png` · `chup_d2_bo_loc_phan_trang_toi.png` · `chup_bs_bo_loc_phan_trang_sang.png` · `chup_bs_dai_dich_dark/light.png` | `anh_a3b.png` | Giao diện sáng: chữ tên đài và chữ danh sách luật tối trên nền thẻ tối. Đây là phần **a3c** (ngoài 6 chỗ a3b, chưa duyệt sửa) ⇒ **không phải lệch a3b** |
| 3 | `/settings` · `/search` · `/accuracy` · `/pnl-tracker` — ngày VN (v2-11 + v2-6) | **KHỚP** | `chup_d3_search.png` · `chup_d3_trong_so_nguon_0300.png` | `anh_ngay_vn.png` | Không có |
| 4 | `/` «Chất lượng dự đoán» G3 | **KHỚP** | `chup_d4_chat_luong.png` · `chup_bs_d4_chat_luong_sang.png` | `anh_g3.png` · `anh_g3_mb.png` · `anh_g3_sang.png` | Số WR, điểm và mã luật khác ⇒ **dữ liệu** (bản chép tới 12/12, ảnh duyệt chụp 14/12) |
| 5 | `/du-doan-test` v2-3 | **KHỚP** (MN · MT · MB) | `chup_d5_do_song_song_1.png` (MN) · `chup_bs_d5_do_song_song_MT.png` · `chup_bs_d5_do_song_song_MB.png` | `anh_v2_3.png` | MB ghi «MB chưa chốt official hôm nay.» thay vì «BT=… trượt» ⇒ **dữ liệu** (bản chép không có bundle 17/12) |
| 6 | `/monitoring` V87 F (A) | **KHỚP** | `chup_d6_v87.png` | `anh_f.png` | Số trong ngoặc của 3 tab khác ⇒ **môi trường** (mục 4.6) |
| 7 | `/monitoring` V98 v2-5 (A) | **KHỚP** | `chup_d7_v98.png` · `chup_d7_v98_mo_gap.png` | `anh_v2_5.png` | Không có |

## 2. Mã đang phục vụ — sha 14 tệp (chỉ đọc, 17/12/2026 tối)

Cách tính sha giống bộ cài: sha256 của nội dung tệp sau khi bỏ ký tự CR, lấy 16 ký tự đầu. Kết quả đầy đủ ở `do_sha_dang_phuc_vu_out.txt`.

| tệp | sha (máy chủ = kho = phiếu cài) | đợt cài |
|---|---|---|
| `web/frontend/settings.html` | `af614917371dc7d3` | đợt 2 |
| `web/frontend/settings.js` | `22389285505888f3` | đợt 2 |
| `web/backend/_v20261205_kiem_qd096.py` | `7a875ce6eff0ad64` | đợt 2 |
| `web/frontend/monitoring.html` | `bcb0dd625f64bb5d` | đợt 2 |
| `web/backend/_v87_master_board.py` | `709863242a1ac593` | đợt 2 |
| `web/backend/_v98_command_center.py` | `5f51b3f56de68b3c` | đợt 2 |
| `web/frontend/search.html` | `4668bab57f02194e` | đợt 1 |
| `web/frontend/accuracy.js` | `da3b1cfa4c2662da` | đợt 1 |
| `web/frontend/pnl-tracker.html` | `87fb0442a983dd55` | đợt 1 |
| `web/backend/main.py` | `5e0b7050eb0fbd58` | đợt 1 |
| `web/frontend/app.js` | `782454265cdca0a1` | đợt 1 |
| `web/frontend/du-doan-test.html` | `46e63e8a748bbfe0` | đợt 1 |
| `web/frontend/index.html` | `9f84b2f8ba32b384` | đợt 1 |
| `web/frontend/accuracy.html` | `32583b490e3fc0b3` | đợt 1 |

**`SHA_FU496=KHOP · lệch 0`** — cả 14 tệp đều khớp giữa ba nơi: đĩa máy chủ, kho, và sha trong phiếu cài đợt 1 / đợt 2.

- **Thân trang phục vụ cho khách:** gọi vòng lặp nội bộ trên máy chủ, không đăng nhập. Thân trả về khớp tệp kho ở 7 đường: `/` · `/settings` · `/accuracy` · `/search` · `app.js?v=20261215-fu496d1` · `settings.js?v=20261215-fu496d2` · `accuracy.js?v=20261215-fu496d1`.
- **Trang đòi đăng nhập:** `/pnl-tracker` trả 303, `/du-doan-test` và `/monitoring` trả 401. Ba trang này chỉ so được sha tệp trên đĩa.
- **Tiến trình dịch vụ đã nạp đúng các tệp này:** dịch vụ khởi động **15/12/2026 12:28:44**, sau lần đổi tệp FU-496 cuối cùng (đợt 2, 15/12 11:13:39).

## 3. Bản chạy cục bộ — dựng thế nào, và vì sao chắc chắn không có scheduler, không gọi AI

**Dựng bản chép**
- Thư mục `web/` của kho được chép sang thư mục tạm của phiên. 14 tệp FU-496 trong bản chép đều khớp sha mục 2: **14/14**.
- `database.py` tự trỏ DB vào bản chép, nên webapp không đụng DB của kho.
- DB là bản chép đọc-chỉ, tạo bằng `VACUUM INTO` từ `data/lottery_ai.db`: kết quả xổ tới `2026-12-12`, dòng dự đoán mới nhất `2026-12-12T17:33:33+07:00`.
- Tệp `.env` của bản chép chỉ có một dòng: khoá ký phiên giả.

**Bốn lớp chặn.** Cả bốn được kiểm **trước** khi mở webapp (`dung_ban_chep_cuc_bo_out.txt` → `DUNG_BAN_CHEP=DAT`):

| lớp | chặn gì | bằng chứng |
|---|---|---|
| **L1** | scheduler | `app_settings` `system/auto_scheduler = '0'` trong bản chép. Công tắc thật trong mã: `scheduler.py:8550` `is_enabled = get_setting('system', 'auto_scheduler') == '1'`. Cả 26 lời gọi `add_job` và `_scheduler.start()` (`scheduler.py:9818`) đều nằm trong khối `if is_enabled:` bắt đầu ở `scheduler.py:8560`. Nhánh `else` (`scheduler.py:9831-9832`) chỉ ghi một dòng «⏸️ Scheduler TẮT» |
| **L2** | gọi AI · gửi Telegram | 6 dòng khoá AI (`app_settings` loại `ai_keys`) đã làm trắng, còn giá trị **0**. Telegram: token và chat_id làm trắng (2 dòng), `telegram_enabled='0'` |
| **L3** | khoá lấy từ môi trường | tiến trình webapp chạy với môi trường đã lọc: biến có tên chứa KEY / TOKEN / SECRET / PASS còn **0** |
| **L4** | mọi kết nối ra ngoài | tệp `sitecustomize.py` nạp trước mọi mã: chặn `socket.connect`, `create_connection` và `getaddrinfo` tới mọi địa chỉ ngoài vòng lặp nội bộ. Thử chặn trước khi chạy cho kết quả `CHAN CHAN CHAN CHAN CHAN NOI_BO_MO`: 2 IP ngoài + 3 tên miền hãng AI bị chặn, vòng lặp nội bộ mở |

**Kiểm sau khi mở webapp** (`chay_ban_chep_cuc_bo.py --kiem` → `KIEM_BAN_CHEP=DAT`, ở cả hai lần mở):
- **Log tiến trình:** có dòng «⏸️ Scheduler TẮT (auto_scheduler=0 trong Settings)». Đếm được: `Added job` **0**, chuỗi khởi động thật «Scheduler đã khởi động: MN=» (`scheduler.py:9819`) **0**, chặn mạng **0** lần, Traceback **0**. Log cũng ghi «Anthropic API Key configured: False» và «Gemini … False».
- **Bảng `scheduler_logs` của bản chép:** có dòng «Scheduler TẮT», dòng khởi động thật **0**.
- **Lưu ý khi đọc log:** `main.py:3077` in «[SCHEDULER] Scheduler đã khởi động thành công!» **vô điều kiện** sau `init_scheduler()`. Dòng đó không chứng minh scheduler chạy. Lần kiểm đầu đã đếm nhầm nó, sau đó sửa phép kiểm để chỉ đếm chuỗi `scheduler.py:9819`.
- **Phiên admin:** cookie ký giống `SessionMiddleware` (`itsdangerous.TimestampSigner`), dùng khoá ký giả của bản chép. Các khoá phiên lấy theo `main.py:3205-3209`. Cookie chỉ gửi tới `<máy chủ>:8765`.
- **Dừng webapp:** sau khi chụp xong, dừng theo đúng PID do phiên này mở (taskkill cây tiến trình). Gọi lại `/api/health` trên cổng 8765 trả `000`, tức đã tắt.

Trình duyệt chụp ảnh là Playwright 1.66, Chromium headless, chạy trên máy dev.

## 4. Từng dòng

### 4.1 `/settings` «Hiệu quả» (B) — KHỚP
- **4 thẻ %** đều hiện «—» + «chưa đủ cơ sở hiển thị». Nhãn khớp ảnh duyệt: ML Consensus WR · AI Confirm WR · Cross Region WR · «Xác suất ML cao (khoá hot_cold)».
- **Thẻ 5 đọc công tắc thật.** Chụp hai lần:
  - đồng hồ trình duyệt ngày 17/12: «không xác định — Luật tay trong combo», kèm «Chưa có lý giải combo-super ngày 2026-12-17 (lượt đầu: MN 05:15) — chưa có trọng số để hiện». Khớp trạng thái tương ứng trong ảnh duyệt.
  - đồng hồ trình duyệt ghim **12/12/2026 12:00**, ngày bản chép có lý giải (`chup_d1_hieu_qua_1212.png`): «TẮT», trọng số nguồn **34%** Prompt / **40%** AI Learned / **TẮT** Luật (combo). Ảnh duyệt ghi 37% / 40% / TẮT. Phần % khác là **dữ liệu**, khác ngày; nhãn TẮT và cách hiện khớp.
- **Nhãn giờ:** «🤖 AI MN (05:15)» có giá trị 05:15, «Free-Model Time (05:00)» có giá trị 05:00 — khớp.
- **Bố cục:** 5 thẻ xếp 4 + 1 trong khung trang thật (khoảng 800px); ảnh duyệt vẽ 5 thẻ một hàng trong khung rộng hơn. Chữ, số và màu giống nhau. Đây là khác do **khung ảnh**, không do mã.
- **Riêng bản chép:** công tắc Auto-Scheduler hiện TẮT vì L1 (mục 3), không phải trạng thái máy chủ.

### 4.2 `/settings` a3b — KHỚP
- **Giao diện tối, đo màu tính toán (computed style):** 3 tiêu đề nhóm phương pháp, «Trang 1/8», ô đếm «160», «🎯 Đài Đích:» và «Prompt Chuẩn (Handcoded…)» trong ô gợi ý đều là `rgb(167, 139, 250)` = `--chu-nhan` `#a78bfa`, giống ảnh duyệt SAU tối. Nút «Import Prompt Chuẩn» có chữ `#f1fdef` trên nền `#1c4d2e` — đọc rõ.
- **Giao diện sáng:** bật bằng thuộc tính `data-theme="light"` trên thẻ `<html>`, giống nút đổi giao diện của trang. Lần chụp trước chỉ đặt localStorage nên trang vẫn tối; ảnh đó đã bỏ và chụp lại.
  - tiêu đề nhóm, «Trang 1/8», ô đếm và «Đài Đích:» vẫn tím `#a78bfa`;
  - nút Import có chữ `rgb(6, 40, 15)` trên nền `rgb(201, 237, 214)`;
  - ô gợi ý giữ nền tối.

  Tất cả khớp ảnh duyệt SAU sáng.
- **Ghi nhận, không phải lệch a3b:** ở giao diện sáng, chữ tên đài («Hà Nội»…), chữ danh sách luật và nhãn mục trong thẻ hiện màu tối trên nền thẻ tối hoặc chìm. Ảnh duyệt ⑤ dựng ô lịch đài trong khung `.section-card` riêng nên chữ tên đài sáng; trang thật đặt ô đó trong form thêm luật nên nhận màu chữ khác. Đây đúng là phần **a3c** mà ảnh duyệt đã ghi «ghi nhận, chưa xử» — nằm ngoài 6 chỗ a3b và chưa có ảnh duyệt sửa.

### 4.3 Ngày VN (v2-11 + v2-6) — KHỚP
Đồng hồ trình duyệt ghim **2026-12-17 03:00 giờ VN**. Trong trang, `new Date()` cho «Thu Dec 17 2026 03:00:00 GMT+0700». Ở giờ này `toISOString()` sẽ ra **16/12**, nên phép thử phân biệt được mã đúng và mã sai.

| trang | thấy |
|---|---|
| `/search` | ô ngày `2026-12-17`. Nút nhanh: Hôm nay 12-17 · Hôm qua 12-16 · 2 ngày trước 12-15 · 1 tuần trước 12-10 |
| `/accuracy` | khoảng 30 ngày `2026-11-17 → 2026-12-17` |
| `/pnl-tracker` | ô ngày `2026-12-17` · `todayVN()` = `2026-12-17` |
| `/settings` | ô ngày lý giải `2026-12-17`. Ghi chú trọng số nguồn hỏi ngày `2026-12-17` (`chup_d3_trong_so_nguon_0300.png`) |

Không có lỗi JS trên cả bốn trang.

### 4.4 `/` «Chất lượng dự đoán» G3 — KHỚP (tối và sáng)
- **Ở cả ba miền:**
  - «Rules-Model ⏸ luật đã dừng»;
  - «Rules ⏸ đã dừng · 5/35»;
  - «Rule HR ⏸ …»;
  - huy hiệu «LUẬT ĐÃ DỪNG»;
  - dòng «Luật hôm nay — ⏸ đã dừng trong dự đoán (QD-091 14b), chỉ để tra cứu»;
  - chú thích «Luật đang TẮT trong mọi đường dự đoán (QD-091 14b) — số trên chỉ để tra cứu, không dùng để đánh giá khuyến nghị».
- **Lý do khuyến nghị** không còn «Có N rules hỗ trợ».
- **Bảng WR 14 ngày** không còn dấu Rules-Model bên phải.
- **Giao diện sáng** (`chup_bs_d4_chat_luong_sang.png`) khớp `anh_g3_sang.png` phần SAU.
- **Dữ liệu:** `target_date=2026-12-12` của bản chép, nên mô hình được khuyến nghị, điểm và mã luật khác ảnh duyệt.
- Danh sách xem ghi nhãn là «⏸ luật đang TẮT». Ảnh duyệt và trang đều ghi «⏸ luật đã dừng» — trang khớp **ảnh duyệt**; chỉ câu tả trong danh sách là diễn đạt khác.

### 4.5 `/du-doan-test` v2-3 — KHỚP cả ba miền
- **MB:** thẻ «🧭 Luật → Prompt MB (ĐÃ DỪNG)». Ba lớp ⏸ có ghi nguồn: «theo công tắc trong mã» / «sổ quyết định».
- **MN, MT:** «— so sánh cặp, shadow (ĐÃ DỪNG)». Có dòng «Prompt AI chính thức …: không có» và ba lớp ⏸.
- **Khác ảnh duyệt ở một dòng:** MB ghi «MB chưa chốt official hôm nay.» thay vì «BT=79 ✗ trượt», vì bản chép không có bundle 17/12. Đây là khác do **dữ liệu**.

### 4.6 `/monitoring` V87 F (A) — KHỚP
- **Nhãn và tab:** khung ghi «(26 tab)», 26 nút giống hệt danh sách trong `anh_f.png` phần SAU.
- **Ba tab chết đã bỏ:** không còn tab Phase Checkpoints, Phase Findings và tab vận hành thứ ba. Tab Notion có tên «Notion Docs — lịch sử (15)».
- **Ba số trong ngoặc khác ảnh duyệt, đều do môi trường:**
  - Settings (528), ảnh duyệt 530: DB bản chép;
  - FU History (0), ảnh duyệt 267: bản chép không có `docs/`;
  - Backend Modules (2073), ảnh duyệt 571: đếm tệp trên máy dev.
- **Cách mở khung:** V87 thuộc nhóm «🗄️ CŨ / đã kết luận (40)». Bộ lọc mặc định «⭐ Trọng tâm» ẩn khung này, nên phải bấm nhóm đó mới thấy.

### 4.7 `/monitoring` V98 v2-5 (A) — KHỚP
- **Trên đầu khung:** bảng «Nguồn Từng Bảng — Khung Dựng 09/05/2026, Không Phải Trạng Thái Hiện Tại», 14 dòng giống ảnh duyệt, huy hiệu «ảnh chụp 09/05/2026». Chú thích có câu «Khung dựng 09/05/2026 (V98) — ảnh chụp, không cập nhật».
- **Mục gập:** «Mở ảnh chụp 10 bảng cũ (09/05/2026) — chỉ để tra lịch sử». Mở ra (`chup_d7_v98_mo_gap.png`), bảng P3 có:
  - 10 dòng «⏸ ĐÃ DỪNG (G4)»;
  - 1 dòng «⏸ ĐÃ GỠ (V11210 · QD-083)»;
  - **0** dòng «NOT FIRED».

## 5. Điều chỉ owner nhìn trang thật mới chứng minh được

1. **Trang thật, phiên đăng nhập thật, dữ liệu máy chủ ngày 17/12.** Ở đây mã giống hệt (sha khớp) nhưng dữ liệu là bản chép tới 12/12.
2. **Trình duyệt và bề rộng màn hình thật của owner,** đặc biệt cách 5 thẻ ở dòng 1 xếp hàng.
3. **Giao diện sáng của dòng 5, 6, 7** — chưa chụp. Dòng 2 và dòng 4 đã chụp sáng.
4. **Dòng 3 phía máy chủ:** chỉ ghim được đồng hồ trình duyệt. Ngày mà máy chủ tự ghi đè (ví dụ ô ngày của `/pnl-tracker`) theo giờ thật của máy dev. Phép thử ngày VN thật trên máy chủ chỉ có khi owner mở trang trong khoảng 00:00–07:00.
5. **Các số phụ thuộc dữ liệu hoặc hệ tệp máy chủ:**
   - % trọng số nguồn ở dòng 1;
   - WR, điểm và mã luật ở dòng 4;
   - «BT=… trúng/trượt» ở dòng 5;
   - số trong ngoặc của các tab ở dòng 6.

## 6. Tệp đã tạo (thư mục này)

| tệp | là gì | công khai được? |
|---|---|---|
| `DOI_CHIEU_7_DONG_FU496_20261217.md` | tài liệu này | được |
| `do_sha_dang_phuc_vu.py` · `do_sha_dang_phuc_vu_out.txt` | đo sha 14 tệp trên máy chủ (chỉ đọc) + kết quả | **script chỉ để kho riêng** vì có mở kết nối tới máy chủ; tệp kết quả không chứa địa chỉ hay đường dẫn máy chủ |
| `dung_ban_chep_cuc_bo.py` · `dung_ban_chep_cuc_bo_out.txt` | dựng bản chép + kiểm L1–L4 | được |
| `chay_ban_chep_cuc_bo.py` | `--mo` mở / `--kiem` kiểm / `--dung` dừng webapp cục bộ ở `<máy chủ>:8765` | được |
| `chup_7_dong.py` · `chup_van_ban.json` | chụp 7 dòng + văn bản và màu trích từ trang | được |
| `chup_bo_sung.py` · `chup_bo_sung_van_ban.json` | chụp bổ sung (Đài Đích, giao diện sáng, MT/MB dòng 5) | được |
| `chup_the5_1212.py` | chụp thẻ 5 với đồng hồ trình duyệt ghim 12/12 | được |
| 21 ảnh `chup_*.png` | ảnh chụp liệt kê ở mục 1 | được |

**Chạy lại** từ thư mục này (`<làm việc>` là thư mục tạm của phiên):
1. `python dung_ban_chep_cuc_bo.py <làm việc>`
2. `python chay_ban_chep_cuc_bo.py <làm việc> --mo`, rồi `--kiem`
3. `uv run --no-project --with playwright --with itsdangerous python chup_7_dong.py <làm việc>`, rồi tương tự với `chup_bo_sung.py`
4. `python chay_ban_chep_cuc_bo.py <làm việc> --dung`

## 7. Tác động lên máy chủ

- **Chỉ đọc:** sha256 của 14 tệp, giờ khởi động và PID dịch vụ, và 10 lượt GET khách qua vòng lặp nội bộ.
- **Một ghi nhỏ:** lượt GET khách ghi thân trang vào **một tệp tạm** trong thư mục tạm của máy chủ để tính sha. Tệp đó **xoá ngay** trong cùng lệnh.
- **Không có:** cài, khởi động lại, ghi DB hay sửa tệp của dịch vụ.
- **Bản chạy cục bộ không chạm máy chủ:** chặn mạng L4, chỉ chạy trên `<máy chủ>`.
