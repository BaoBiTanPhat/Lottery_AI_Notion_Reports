# Gói cập nhật «00 · CURRENT CONTROL» cho TanPhatAI — từ V11331 (09/12/2026) lên V11365 (15/12/2026)

> **Soạn:** agent Claude Code, 15/12/2026 ~14:10 giờ VN, **chỉ đọc** — không ghi Notion, không đụng máy chủ, không commit.
> **Cho ai:** TanPhatAI, để tự cập nhật trang Notion «00 · CURRENT CONTROL».
> **Tệp này là tài liệu agent soạn, không phải quyết định owner.** Lời owner chép nguyên văn từ sổ; tầng lấy đúng chữ báo cáo ghi, không nâng tầng.
> **Mốc dữ liệu:** kho tới V11365 (commit `67a3c5e`, bổ sung `b38a709`). Lượt chạy tự nhiên sau 14:06 ngày 15/12 **chưa có** trong tệp này —
> TanPhatAI đọc báo cáo sau V11365 (nếu có) trước khi ghi các ô «chưa chạy tự nhiên».

## 0. Cách đọc

| viết tắt | tệp nguồn |
|---|---|
| `SỔ:n` | `docs/SO_TUONG_TAC_OWNER.md` dòng n (sổ chỉ thêm dòng ở cuối — số dòng cũ không đổi) |
| `CL Vxxxxx` | `CHANGELOG.md`, khối `## Vxxxxx` |
| `RP Vxxxxx` | `docs/phien_20261206/bao_cao/REPORT_Vxxxxx.md` (dòng 3 = phần «Tầng») |
| `FU khối Vxxxxx` | `docs/FOLLOW_UP_TRACKER.md`, khối có «cập nhật bởi Vxxxxx» (sổ này chèn mới lên đầu nên không dẫn số dòng) |
| `QD-xxx` | `docs/OWNER_DECISION_LEDGER.json`, mảng `quyet_dinh`, mục `id` = QD-xxx |
| `BVM` | `docs/phien_20261206/chi_thi_1512/BANG_VIEC_MO_20261215.md` (bảng việc mở, tách ba tầng) |
| `CH` | `docs/phien_20261206/chi_thi_1512/CAU_HOI_OWNER_GIAI_NGHIA_20261215.md` (câu hỏi viết bằng lời thường) |
| `P21` | `docs/phien_20261206/chi_thi_1512/prompt/21_CAU_LECH_PROMPT_20261215.md` (21 chỗ lệch prompt) |
| `RL` | `docs/SO_RUT_LAI.json` (sổ rút lại) |

- **Bốn tầng (RM-12):** `REPORT_PROVEN` = báo cáo / đo chỉ đọc · `CODE_PUSHED` = mã đã vào kho, chưa lên máy chủ · `DEPLOYED` = đã cài lên máy chủ ·
  `RUNTIME_PROVEN` = đã thấy lượt chạy thật theo lịch. Một chủ đề có nhiều phần thì ghi tầng từng phần.
- **Giờ:** giờ VN. «~» là giờ ước. Các dòng sổ từ 15/12 ~12:10 trở đi ghi «giờ ước — tin IDE không mang giờ».
- «⏎» trong lời owner = xuống dòng. «…» = đoạn lược, chữ đủ nằm ở dòng sổ đã dẫn.
- **«Hạn»** trong tệp là hạn xem lại, không phải hạn xong (BVM dòng 8). Không mục nào trong tệp được gọi là «FINAL».
- **Trang Notion đã đọc** (công cụ `notion-fetch`, chỉ đọc) lúc ~14:05 ngày 15/12: tiêu đề khối đầu vẫn là «đối chiếu bổ sung đến V11331,
  09/12/2026»; Notion ghi lần sửa cuối 15/12/2026 14:03:41 giờ VN (07:03:41Z).

## 1. Tóm tắt

1. Current Control đang dừng ở **V11331 (09/12/2026)**; kho đã tới **V11365 (15/12/2026)** — lệch **34 bản** (V11332 → V11365). Chỉ mục kho công
   khai `LATEST_REPORT.json` (bản chép trên máy dev, khớp `origin/main` lần lấy cuối) trỏ **V11365**, sinh 15/12/2026 13:20:13.
2. Owner có **hai mã quyết định trả lời trực tiếp**: **QD-101** (14/12 ~18:40 — dọn sổ theo dõi 34 → 6 mục) và **QD-103** (15/12 10:53:58 — chọn
   phương án ba khung giao diện và ba đề xuất cào kết quả). **QD-102** (15/12 02:10:51) là chỉ thị do TanPhatAI viết, owner dán kèm câu
   «xem và xử lý tiếp nha em».
3. **Đã cài lên máy chủ, đã kiểm sau cài, chưa chạy tự nhiên đủ:** bộ cào 539c v3 (14/12 20:31) · bản tin G6 (15/12 01:39 + 03:07:40) · giao diện
   FU-496 đợt 1 (02:32) + đợt 2 (11:13:39) · báo động lượt AI D7 (04:27:38) · lượt bổ sung đài thiếu + cảnh báo cào (12:28:44).
4. **Lượt chạy tự nhiên đã đọc:** chỉ có phép C27 (18:05 ngày 09/12), C28 (18:05 ngày 10/12) và D7 lượt 05:30 MN ngày 15/12 («XONG», 0 báo giả).
   Giao diện hai đợt: **owner chưa xem trên trình duyệt**.
5. **Còn chờ owner:** FU-493 Phần 1 (D1–D8, học lại hằng tuần) — gấp nếu muốn D3 + D4 kịp lượt học **02:00 Chủ Nhật 20/12**; prompt 21 chỗ lệch —
   giữ hay sửa (sửa cần mã QD mới).
6. Khoá ghi kho nay **tự trả sau mỗi `git commit`** (V11365, `CODE_PUSHED`, chỉ máy dev). Phiên bàn giao Hermes dùng dãy **HM-xx**, không mang số V.
7. **11 lần rút lại mới (RL-117 → RL-127)** — đừng chép lại tiêu đề CHANGELOG cũ (ví dụ tiêu đề `CL V11344` còn câu «dao động trong vùng chọn bừa»,
   đã sửa thành «chưa phân biệt được với nền» ở RL-125).

## 2. Bảng chính — mỗi chủ đề một hàng

| # | chủ đề | ① owner nói gì (nguyên văn + giờ) | ② báo cáo / agent khẳng định gì | ③ tầng thật (theo báo cáo) | ④ bằng chứng còn thiếu | ⑤ việc chờ ai |
|---|---|---|---|---|---|---|
| 1 | **FU-539** — kết quả xổ trong DB: cào thiếu đài · bộ cào 539c v3 · lượt bổ sung · cảnh báo cào | 14/12 ~19:43 «Xem tiếp xử lý dùm anh» (SỔ:890)<br>15/12 02:10:51 «xem và xử lý tiếp nha em» (SỔ:901) — bài TanPhatAI kèm theo là chữ TanPhatAI<br>15/12 10:53:58 «Phàn 3 ⏎ 1/ làm  ⏎ 2/a ⏎ 3/a, thiếu phải cào cho đủ cái này đã nhắc nhiều lần rồi thiếu khả năng là đài sổ muộn vượt mốc nên mới thiếu anh nghĩ lý do là đây. Nên em cần nhắc nới thời gian verify là được hoặc kiểm tra hàng ngày ở mốc sau giờ sổ để có dữ liệu mới liên tục .» (SỔ:909 · QD-103) | **V11347:** cài 539c v3 14/12 20:31 (4 tệp, gộp FU-434 · FU-488 · FU-542 (i)); thử 32/32, phát lại 60 ngày 180/180.<br>**V11362:** thử đầu–cuối 14/14 nhánh lỗi trên bản chép — MB cào hỏng không ai được báo; MN thiếu đài thì AI MB vẫn chạy; đài thiếu không tự bổ sung.<br>**V11363:** đo từ 14/04: 109 lần cào đầu thiếu đài, cả 109 được vòng chờ 30 phút bắt đủ; 0/735 ngày-miền kết thúc thiếu; chờ lâu nhất 1.125 giây.<br>**V11364:** cài 15/12 12:28:44 lượt bổ sung đài thiếu (17:05 MN · 18:05 MT · 19:05 MB · 19:40 · 04:40 hôm sau) + cảnh báo cào (17:10 · 18:10 · 19:10 · 19:45 · 04:45, phủ cả MB); job 19 → 24; không nới vòng chờ 30 phút. (CL V11347 · V11362 · V11363 · V11364) | 539c v3: **DEPLOYED** (RP V11347) · nhánh lỗi: **REPORT_PROVEN** trên bản chép (RP V11362) · đo 8 tháng: **REPORT_PROVEN** (RP V11363) · lượt bổ sung + cảnh báo: **DEPLOYED** (RP V11364) | **Chưa chạy tự nhiên:** lượt cào 15/12 (MN 16:30 · MT 17:30 · MB 18:30) đọc 18:50; lượt bổ sung / cảnh báo đầu tiên 17:05 / 17:10 hôm nay · 539a (sửa 5 ô kết quả cũ) và 539b chưa làm · nhánh `scheduler.py:1474` so tên đài thô chưa đo · ngày Tết có thể báo giả (FU khối V11364) | agent: đọc lượt 17:16 · 18:16 · 18:50 · 19:16 · 19:51 · 04:51 ngày 16/12 (BVM) · owner: không còn câu chờ (BVM) · `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 16/12 |
| 2 | **FU-496** — giao diện (bộ ảnh gộp, duyệt từng khung) · đợt 1 + đợt 2 | **Đợt 1:** 15/12 02:10:51 «xem và xử lý tiếp nha em» (SỔ:901); câu «Anh đã duyệt các ảnh anh xem» là **chữ TanPhatAI** trong bài kèm (`chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` dòng 21 · 80)<br>**Đợt 2:** 15/12 10:53:58 «Phần 2: ⏎ 1/B nhà em ⏎ 2/A nha em ⏎ 3/A là được» (SỔ:909 · QD-103) | **V11348 → V11354:** dựng 7 bộ ảnh TRƯỚC \| SAU, chưa cài.<br>**V11357 (đợt 1):** cài 15/12 02:32 bốn khung chỉ có một phương án — a3b (chữ chìm trang Cài đặt) · v2-11 («hôm nay» theo giờ VN) · G3 (chữ «luật đã dừng») · v2-3 (thẻ «Luật → Prompt» /du-doan-test); 11 tệp; số khuyến nghị không đổi.<br>**V11363 (đợt 2):** cài 15/12 11:13:39 ba khung owner chọn — «Hiệu quả» B (4 thẻ % hiện «—» kèm «chưa đủ cơ sở hiển thị») · F A (gỡ 3 tab chết khung V87) · v2-5 A (thu gọn khung V98, P3 ghi «⏸»); 6 tệp; vá lệnh gỡ về của hai đợt (lệnh gỡ về đợt 1 trước đó không chạy được). | đợt 1: **DEPLOYED** (RP V11357) · đợt 2: **DEPLOYED** (RP V11363) — cả hai «đã kiểm sau cài bằng máy» | **Owner chưa xem trên trình duyệt** (cả hai đợt — RP V11357 · RP V11363 · FU khối V11363) · a3c / a3d · G3-số · bộ ảnh phần 1 · ảnh lịch sử /choi chưa trình lại (cần mã QD riêng) | owner: mở trang (đăng nhập admin) xem · agent: sửa nếu lệch ảnh đã duyệt · `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 17/12 |
| 3 | **Prompt AI chính thức** — 21 chỗ lệch (QD-101 · FU-531 = nhãn CHOT_1_SO) | 14/12 ~18:40 «không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ» (SỔ:888 · QD-101) — lời chung về dọn sổ, không nhắc prompt<br>15/12 10:53:58 «21 câu mâu thuẫn trong prompt gồm những vấn đề gi? và nội dung full là gì? đề xuất xử lý là gì làm 1 file .md riêng chỗ này để anh xem lại nha em.» (SỔ:909) | **V11346:** FU-531 đóng «giữ như QD-094» trong lượt dọn sổ.<br>**V11360:** 60 payload thật 05 → 14/12, băm khớp vết 60/60; 1.306 số nguồn khớp DB, 0 lệch; lệch A-10 còn nguyên (20 + 1 mới); điều kiện có căn cứ còn đủ 14/14; không sửa prompt.<br>**V11363:** tệp P21 — 21 mục (2 mục đi vào phiếu: nhãn «CHỐT HẠ» · thang Strength), ba phương án (a) giữ · (b) sửa mức cao · (c) sửa cả 21 theo 3 đợt; agent khuyến nghị (c). | **REPORT_PROVEN** (RP V11360 · RP V11363); prompt không đổi | Owner chưa trả lời giữ hay sửa · sửa mục nào cũng cần mã QD mới (P21 §1 · §4) · U5 · U6 (RP V11360 §3.5) chưa ai chọn | owner: xem P21, trả lời gọn «prompt a» / «prompt b» / «prompt c theo 3 đợt» / số mục (P21 §4) |
| 4 | **FU-493** — học lại model ML mỗi Chủ Nhật có an toàn không (D1–D8) + D7 báo động lượt AI | 14/12 ~19:43 «Xem tiếp xử lý dùm anh» (SỔ:890)<br>15/12 02:10:51 «xem và xử lý tiếp nha em» (SỔ:901) — bài TanPhatAI kèm có câu «Giữ chủ trương học lại hằng tuần» (chữ TanPhatAI)<br>15/12 ~10:28 «toàn mã số hiệu D1,2,3,4,5,6,7 là gì có nắm đâu mà chốt em? chi tiết ở tổng kết chứ» (SỔ:908)<br>Phần 1 (D1–D8): **chưa trả lời** (QD-103 `chua_tra_loi`) | **V11355:** thử F05 (sổ tay xử lý sự cố model) 16 ca trên bản chép — tiến trình chết giữa lượt AI thì lượt đó không được bù trong ngày; lượt AI thật 36–179 giây.<br>**V11357:** QD-038 rà lại — giữ nhịp tuần (7 Chủ Nhật liền 01/11 → 13/12), hạn rà mới 15/03/2027.<br>**V11359:** bản trình F1/F2 + D1–D5; model đang phục vụ 0/28 tệp trùng mã băm với checkpoint nào (không có bản thứ hai); ghi chú «AUC tụt» 12 lần, không đường nào báo owner; không có cổng so model mới / cũ.<br>**V11361:** D7 cài 15/12 04:27:38 (1 tệp + 3 dòng cron, không khởi động lại) — chỉ ghi `system_alerts`, không gọi bù; phát lại 29/08 → 14/12 324/324 «XONG», 0 báo giả.<br>**V11363:** viết lại câu hỏi bằng lời thường (CH). | F05: **REPORT_PROVEN** trên bản chép (RP V11355) · bản trình + đo: **REPORT_PROVEN** (RP V11359) · D7: **DEPLOYED** (RP V11361); báo cáo chỉ nhận **RUNTIME_PROVEN** cho một lượt đã đọc — 05:30 MN «XONG», 0 báo giả (RP V11361 mục 6) · D1–D6 · D8: chưa cài gì | Owner chưa trả lời D1–D8 · D7 lượt 16:53 · 17:53 · 18:10 hôm nay chưa chạy; Tết chưa thử · chú thích `web/backend/_v11184_retrain_an_toan.py` dòng 22–23 · 262 còn câu cũ (sửa cùng lần cài D3 / D4) | owner: chọn D1–D8 (agent khuyến nghị D3 + D4 cài trước 02:00 Chủ Nhật 20/12) · agent: đọc D7 chiều nay · `OWNER_DECISION_NEEDED`, hạn 19/12 |
| 5 | **QD-102 · QD-103** — hai mã quyết định mới ngày 15/12 | QD-102: 15/12 02:10:51 «xem và xử lý tiếp nha em» (QD-102 `nguyen_van`) — nội dung chỉ thị là bài TanPhatAI owner dán<br>QD-103: 15/12 10:53:58 «Phần 2: ⏎ 1/B nhà em ⏎ 2/A nha em ⏎ 3/A là được  ⏎ Phàn 3 ⏎ 1/ làm  ⏎ 2/a ⏎ 3/a, thiếu phải cào cho đủ … ⏎ 21 câu mâu thuẫn trong prompt … để anh xem lại nha em.» (QD-103 `nguyen_van`; đủ chữ ở SỔ:909) | **QD-102** (`QD1512-1`, trạng thái `OWNER_APPROVED_20261215_0210_ICT`): agent ghi khối «Chỉ thị đề xuất» của TanPhatAI thành sáu việc — (a) cài khung ảnh một phương án, hỏi lại khung A/B · (b) giữ học tuần, trình F1/F2 + D1–D5 · (c) FU-539 đọc lượt tự nhiên + thử nhánh lỗi · (d) báo động lượt AI, chưa bật gọi bù · (e) kiểm prompt thật từng hãng · (f) G6 ghi tiền mô phỏng + bảng việc mở. Phép máy `chi_thi_1512/kiem_qd102.py`, thử chặn 8/8.<br>**QD-103** (`QD1512-2`, `OWNER_APPROVED_20261215_1053_ICT`): «Hiệu quả» B · F A · v2-5 A · FU-539 đề xuất 1 làm · 2 (a) · 3 (a) · tệp 21 câu prompt. Phép máy `chi_thi_1512/kiem_qd103.py`, thử chặn 17/17. **Chưa được:** đổi prompt · D1–D8 · hạ soát chất lượng cào · sửa ô lịch sử kết quả. | sổ quyết định: **REPORT_PROVEN** (cùng cách RP V11346 xếp sổ); phần thi hành: xem hàng 1 · 2 · 4 (**DEPLOYED**) | QD-102 dựa trên chữ TanPhatAI — owner không nói từng mục (QD-102 `nguyen_van_ghi_chu`) · QD-103 Phần 1 chưa trả lời | owner: D1–D8 · prompt |
| 6 | **Khoá ghi kho + dãy số hiệu HM-xx** của phiên bàn giao Hermes (V11365) | 15/12 ~12:58 (giờ ước) «em xem linh động xử lý đi chứ anh không nắm rõ hệ thống chỗ này rồi hoặc em trao đổi với phiên kia bằng 1 tin riêng hoặc phiên hermest tạo 1 khóa , 1 số hiệu riêng cho dễ hiểu và độc lập luôn vậy?» (SỔ:922)<br>15/12 ~13:25 (giờ ước) «em đang dùng số hiệu khác với phiên kia đâu có đụng nhau đâu em? c» (SỔ:925) | **V11365:** khoá ghi kho `_v11120` (cổng commit giành trước mỗi `git commit`) nay **tự trả** ngay sau commit, kể cả commit lỗi (hook `.claude/hooks/tra_khoa_sau_commit.py`); chạy thật 13:04:26 ở commit `41a6b40`; **không tách khoá** (hai phiên chung git index + chung sổ); thử chặn 16/16 + 3/3.<br>Phiên bàn giao Hermes dùng dãy **HM-xx** (HM-01 `3d8689b` · HM-02 `41a6b40` · …) — không số V, không ghi bốn mặt; lượt cài thật lên máy mới thì xin một số V. Chỉ mục `docs/ban_giao_hermes/SO_HIEU_HM.md`. (CL V11365) | **CODE_PUSHED** + đã chạy thật trên máy dev (RP V11365); không đụng máy chủ | Mới thấy một lần chạy thật (13:04:26) · chỉ là cổng trên máy dev · việc cài Hermes trên máy mới (HM-06 «ĐANG LÀM» trong `SO_HIEU_HM.md`) chưa có báo cáo V — gói này không xếp tầng cho việc đó | không câu chờ owner cho V11365 |
| 7 | **QD-101** — dọn sổ theo dõi 34 → 6 mục (V11346) | 14/12 ~18:36 «báo cáo này có bao gồm các thông tin tổng kết và đề xuất không em? trên giuhubs ah em» (SỔ:887)<br>14/12 ~18:40 «không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ» (SỔ:888) | **V11346:** còn mở 6 (FU-539 · FU-496 · FU-493 · FU-501 · FU-183 · mục hạ tầng máy chủ); đóng 10 câu chờ owner theo hiện trạng · huỷ 5 mục lỗi thời · gộp 13 mục vào 4 mục mẹ; vá một công cụ để QD-100 / QD-101 không bị hiểu nhầm là giấy duyệt. Phép máy `web/backend/_v20261214_kiem_qd101.py`, thử chặn 3/3. | sổ: **REPORT_PROVEN** · vá công cụ + phép kiểm: **CODE_PUSHED** (máy dev) (RP V11346) | «owner chưa xem từng mục» (QD-101 `nguyen_van_ghi_chu`) | owner: muốn mở lại mục nào chỉ cần một câu (agent ghi mã QD mới) |
| 8 | **FU-501** — bản tin G6 tháng (lượt 01/01/2027) + nhãn tiền «mô phỏng» | 14/12 ~19:43 «Xem tiếp xử lý dùm anh» (SỔ:890) · 15/12 02:10:51 «xem và xử lý tiếp nha em» (SỔ:901)<br>Lời owner nói với TanPhatAI (không có giờ, chép ở SỔ:886): «cái này là tool để anh thấy trực quan lời lỗ thôi chứ ko không mang ý nghĩa đo lường» (về /pnl-tracker) | **V11356:** cài 15/12 01:39 — cổng nguồn rỗng · /choi tách trước / sau 02/12 · soát bundle · dòng cổng lợi thế; số G6 01/12 tái lập đúng.<br>**V11358:** cài 15/12 03:07:40 — nhãn tiền «thật» ⇒ «mô phỏng»; RL-127 rút câu soát bundle vượt phạm vi ở RP V11356 §3.3 (KHỚP 485 · LỆCH 0 chỉ so hai trường: bạch thủ + phiên bản). | **DEPLOYED** (RP V11356 · RP V11358) | **Chưa chạy tự nhiên** — cron 20:30 / 20:40 ngày 01/01/2027 | agent: đọc lượt 01/01 · `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 02/01/2027 |
| 9 | **Bộ tự kiểm C27 · C28** — FU-535 · FU-292 · sáp nhập tỉnh | 09/12 tối: không có lời owner mới sau 12:00 (RP V11332)<br>10/12 ~09:45 «Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu» (SỔ:870) | **V11332:** C27 chạy thật 18:05 ngày 09/12 ĐẠT ⇒ FU-535 đóng (4 nhánh hiếm chưa gặp lượt thật).<br>**V11335:** lịch đài / tên đài / thứ không đổi tới 09/12 (41/41 đài); cài C28 10/12 10:14.<br>**V11336:** C28 chạy thật 18:05 ngày 10/12 (28 phép) ⇒ FU-292 đóng. | C27 · C28: **RUNTIME_PROVEN** (RP V11332 · RP V11336) · 4 nhánh hiếm FU-535: **DEPLOYED** (RP V11332) · sáp nhập tỉnh: **REPORT_PROVEN** (RP V11335) | 4 nhánh hiếm (Q11 mục 7 · 14 · 5a · 15) chưa gặp lượt thật | không |
| 10 | **MB · FU-541 · Q7 (FU-524)** — đo lớp ML / AI, đã đóng giữ hiện trạng | 10/12 ~09:45 «… Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu» (SỔ:870) · 14/12 ~18:40 (QD-101, như hàng 7) | **V11333 · V11334:** ca MB 19/11 — LSTM lệch do trọng số MN rò (FU-506, đã sửa 02/12); phản thực tế ra 87.<br>**V11336:** prompt AI MT có MN(D), MB có MT(D) (băm khớp 3/3 + 3/3); lượt ML / AI chạy sau khi nguồn đủ đài (0 ngày vắng); FU-541 trình (a) / (b) / (c).<br>**V11337:** Q7 phát lại 06 → 10/12 — tắt nóng/lạnh đổi ≥ 1 thẻ 3/15, bạch thủ 0/15 (chữ đúng theo RL-122).<br>**V11346:** FU-541 đóng «giữ (a)» · FU-524 đóng «giữ ba lớp». | **REPORT_PROVEN** (RP V11333 → RP V11337) | «Giữ» không phải vì đã chứng minh có ích (RP V11346, bảng dòng FU-541 · FU-524) · căn cứ «chặn ở gốc» của khuyến nghị (a) đã rút (RL-117) | không (đổi lại cần mã QD mới) |
| 11 | **Câu hỏi owner về kết quả** — MN/MT trượt · cách tổng hợp · combo-super · gpt-oss | 12/12 ~00:19 «… tự nhiên MN và MT dự đoán tệ vậy em? nguyên nhân lý do là gì ? có thay đổi nào ảnh hưởng không em?» (SỔ:874)<br>12/12 ~00:54 «May rủi ah? Sao các model AI dự đoán chuẩn nhiều hit ko lấy , total cách gì ? …» (SỔ:876)<br>12/12 ~01:10 «Vậy combo super thì sao? …» (SỔ:878)<br>14/12 ~16:40 «… kiểm dùm anh tỷ lệ model gpt oss ổn nhất không em? …» (SỔ:885)<br>14/12 17:13 «Xem tiếp phân tích này và kiểm tra xử lý tiếp dùm anh» (SỔ:886) | **V11338:** không có thay đổi nào trên máy chủ từ 10/12 19:00 tới lúc soát; MN/MT trượt 10–11/12 sau tuần trúng dày — agent gọi là may rủi.<br>**V11339:** bộ số chính thức bỏ phiếu có trọng số; 11/12 MN cả 3 AI trúng nhưng thua phiếu phía ML.<br>**V11340:** combo-super xếp hạng mỗi ngày (2 × BT 7 ngày + BT 30 ngày)/3.<br>**V11344:** 3 AI trên ngày chung 01/08 → 13/12 — claude 37,6% · gemini 30,5% · gpt-oss 33,9%, nền 34,1%.<br>**V11345** rút 5 câu của V11344 (RL-122 → RL-126): gpt-oss «chưa phân biệt được với nền» (KTC95 29,1–39,0%) · 8 cách tổng hợp «chưa phân biệt được» (1/21 phép có trị tuyệt đối z > 1,96; 0/21 qua Bonferroni) · có một lần cài 10/12 10:14. | **REPORT_PROVEN** (RP V11338 → RP V11345) | Mẫu nhỏ — «chưa được phép kết luận» (RM-04) · tiêu đề `CL V11344` còn chữ cũ đã rút | không câu chờ · đổi cách tổng hợp cần mã QD mới (QD-085 G1 đóng mục tiêu nâng tỉ lệ trúng) |

**Hai mục treo khác — không đổi trong V11332 → V11365:**

- FU-183 — lớp ghi đè V10640 ở MN: owner đã GIỮ; hạn xem lại 26/02/2027; phiên này không kiểm (BVM).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

### 2b. Rút lại mới — đừng chép lại câu cũ (RL)

| mã | chỗ gốc | điều đúng (rút gọn) |
|---|---|---|
| RL-117 | RP V11336 · RP V11341 | căn cứ «chặn ở gốc bằng 539c» nói quá — 539c bản đầu chỉ soát ngày một nguồn (xskt) |
| RL-118 | RP V11340 | tiền là tiền giả định theo thước G6; danh sách 8 cách không phải đăng ký trước |
| RL-119 | RP V11339 · RP V11341 | «CHOT_1_SO phải tính ×1,5» không có căn cứ |
| RL-120 | RP V11339 · RP V11341 | tỉ lệ 133 ngày là tỉ lệ từng nhóm, không ghép cặp; so cặp cùng tập ngày chưa phân biệt được |
| RL-121 | RP V11342 | «xosodaiphat thắng lượt ghi DB 5/21» sai số — đúng 3/21 |
| RL-122 | RP V11344 | Q7: tắt nóng/lạnh đổi ≥ 1 thẻ 3/15, bạch thủ 0/15; là phát lại, không chứng minh lớp nào có lợi / hại |
| RL-123 | RP V11344 | «không cách tổng hợp nào hơn ngẫu nhiên» ⇒ «chưa phân biệt được» |
| RL-124 | RP V11344 | «không cài gì từ 08/12» sai — có cài 10/12 10:14 (FU-292); PID không đổi không chứng minh không cài |
| RL-125 | RP V11344 | gpt-oss «bằng chọn bừa» ⇒ «chưa phân biệt được với nền» |
| RL-126 | RP V11344 | «gpt-oss chậm và hay rơi nhất ở MT» phải tách giai đoạn; cả cửa sổ thì claude vắng nhiều nhất (11 → 25/11 hết tiền API) |
| RL-127 | RP V11356 §3.3 | soát bundle KHỚP 485 · LỆCH 0 chỉ trong hai trường (bạch thủ + phiên bản) |

Bảng trên chỉ liệt kê ghi chú rút lại đã gắn ở chỗ gốc (`docs/SO_RUT_LAI.json`) — không phải tuyên bố hiệu quả; cửa sổ đo của từng con số ghi ở chỗ gốc, theo PRJ-SELECTION-WINDOW-001.

## 3. Câu owner CHƯA trả lời

1. **FU-493 Phần 1 — học lại model ML mỗi Chủ Nhật (D1–D8).** Tệp chứa câu hỏi: **CH Phần 1**; bản trình đầy đủ
   `docs/phien_20261206/chi_thi_1512/hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md`. Nguồn «chưa trả lời»: QD-103 `chua_tra_loi` = «FU-493 D1–D8»;
   SỔ:910 · SỔ:916.
   - D1 thử nạp từng model trước lượt sáng · D2 khi một tệp model hỏng: (a) huỷ cả lượt sáng ba miền như nay hay (b) chỉ bỏ model hỏng ·
     D3 chụp thêm một bản model **sau** mỗi lượt học · D4 ghi mã băm từng tệp model sau khi học, mỗi sáng so lại · D5 duyệt lệnh chuẩn gọi riêng
     model ML bị thiếu · D6 lưới đỡ MB 17:55 biết xem giờ · D8 chạy lại model AI chưa có dòng (cần mã QD mới). D7 đã cài, không cần quyết.
   - **Hạn:** FU-493 hạn xem lại 19/12. **Khuyến nghị của agent** (không phải lời owner): D3 + D4 cài trước **02:00 Chủ Nhật 20/12** (lượt học kế).
2. **Prompt AI chính thức — 21 chỗ lệch: giữ hay sửa.** Tệp: **P21 §4** — (a) giữ · (b) chỉ sửa mức cao + câu sai sự thật · (c) sửa cả 21 theo 3 đợt
   (giữ mục 11) · hoặc nêu số mục. Nguồn: QD-103 `cho_owner`. Sửa mục nào cũng cần mã QD mới; không có hạn.
3. **Ba chỗ chưa rõ trong prompt (V11360):** U1 — owner có từng chốt giải G5 trong tập giải MN/MT không · U5 — lịch sử đài nên lấy «theo thứ» hay
   «3 kỳ gần nhất» · U6 — có cần đếm lại nhãn quyết định theo từng đời prompt. Tệp: `docs/phien_20261206/bao_cao/REPORT_V11360.md` §3.5 (báo cáo ghi
   «U5 · U6 cần anh chọn nếu muốn làm tiếp»); U1 cũng ở P21 §5. Không có hạn.
4. **Không phải câu hỏi nhưng chờ owner:** xem giao diện FU-496 đợt 1 + đợt 2 trên trình duyệt (BVM dòng FU-496; hạn xem lại 17/12).
5. **Câu mở tuỳ ý, không chặn việc gì:** mở lại mục «giữ hiện trạng» nào của QD-101 · thư mục tạm 8 KB trên máy dev (bộ thử FU-462), owner xoá tay
   nếu muốn — QD-101 `cho_owner`; SỔ:889.
6. Phiên bàn giao Hermes có câu hỏi riêng trong tài liệu bàn giao ở kho riêng — **ngoài gói này**.

## 4. Trang Current Control: dòng nào SỬA, dòng nào GIỮ

Nguyên tắc: **giữ lịch sử, không xoá**; trang chính chỉ thêm một khối ngắn; không chép chuỗi số dài. TanPhatAI tự nêu ý này trong bài 15/12:
«tránh tiếp tục tích thêm các khối dài» (`chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` dòng 95).

**SỬA**

| # | dòng hiện trên trang | sửa thành |
|---|---|---|
| S1 | tiêu đề khối đầu «PROJECT CURRENT CONTROL — đối chiếu bổ sung đến V11331, 09/12/2026» | «… đối chiếu bổ sung đến V11365, 15/12/2026» |
| S2 | «Chỉ mục: LATEST_REPORT.json khi đọc trỏ V11331, sinh 09/12/2026 12:49 ICT» | trỏ V11365, sinh 15/12/2026 13:20:13 (TanPhatAI kiểm lại trên GitHub mỗi phiên) |
| S3 | «Quyết định mới theo report» (đang dừng ở QD-085 / 086 / 087) | thêm một câu: QD-101 (14/12, dọn sổ 34 → 6; danh sách từng mục do agent lập) · QD-102 (15/12 02:10:51, chỉ thị TanPhatAI owner dán kèm «xem và xử lý tiếp nha em») · QD-103 (15/12 10:53:58, owner chọn trực tiếp). Giữ phần V11218 / V11219 |
| S4 | «NEXT ACTION» | thay bằng: (1) đọc lượt tự nhiên 15/12 — cào 18:50, bổ sung / cảnh báo 17:05 → 04:45 (16/12), D7 16:53 · 17:53 · 18:10; (2) owner trả lời FU-493 D1–D8 (D3 + D4 muốn kịp lượt học 02:00 ngày 20/12); (3) owner xem giao diện FU-496 hai đợt; (4) owner xem tệp 21 câu prompt; (5) đọc G6 ngày 01/01/2027 |
| S5 | (chưa có) | thêm khối «Đối chiếu bổ sung — report đến V11365, 15/12/2026», tối đa 10 gạch, mỗi gạch một chủ đề của bảng mục 2: tầng + còn thiếu gì. Dẫn số bản V, không chép bảng số |
| S6 | khối «Owner duyệt hướng Hermes — cập nhật theo chat mới» | thêm một câu: trong kho, việc bàn giao Hermes dùng dãy HM-xx, không có số V; chỉ mục `docs/ban_giao_hermes/SO_HIEU_HM.md`; chưa có báo cáo V cho lượt cài trên máy mới. Giữ câu «chưa được TanPhatAI kiểm trực tiếp» |
| S7 | «4. Nhật ký quy hoạch tài liệu» | thêm một dòng revision mới (ngày, phạm vi V11332 → V11365, chỉ sửa tài liệu) |

**GIỮ (làm lịch sử, không sửa nội dung)**

| # | khối trên trang | cách giữ |
|---|---|---|
| G1 | «Đối chiếu bổ sung — report đến V11331, 09/12/2026» | đổi tiêu đề thành «Snapshot đối chiếu trước — report đến V11331, 09/12/2026» (giống mẫu các snapshot cũ); nội dung giữ. Có thể thêm một dòng «đã được khối V11365 thay» — các gạch đã cũ: FU-535 (V11332 C27 chạy thật, FU-535 đóng tách tầng) · FU-462 (đóng giữ hiện trạng, QD-101) · RL-115 / FU-541 (FU-541 đóng giữ (a), QD-101) · FU-539 (539c v3 đã cài 14/12; 539a chưa làm) |
| G2 | các snapshot V11329 · V11324 · V11320 · V11307 | giữ; nên dời sang trang «05 · Version History» (tiền lệ revision 3 ngày 05/12) để trang chính ngắn lại |
| G3 | gạch «Thứ tự quản trị» · «SC-12» · «Đo lường» · «Giới hạn hiệu quả» | giữ — vẫn đúng. Có thể nối một câu: V11344 / V11345 — 3 AI và 8 cách tổng hợp «chưa phân biệt được với nền» (RL-123 · RL-125) |
| G4 | gạch «V11261 — mốc 02/12» | giữ — tự ghi «không phải xác nhận trạng thái mới nhất» |
| G5 | «Bản đồ nghiệp vụ…» · «1. Nguồn chính theo lớp» · các khối mốc 10/09 · «3. Điều hướng hiện hữu» | giữ nguyên |

**Lưu ý khi chép:** dùng chữ trong báo cáo và sổ rút lại, **không** chép tiêu đề CHANGELOG cũ đã bị rút (mục 2b).

## 5. Không phải quyết định owner — đừng ghi thành quyết định

1. **«Bốn khung chỉ có một phương án coi là đã duyệt» (FU-496 đợt 1).** Câu «Anh đã duyệt các ảnh anh xem» là chữ TanPhatAI; lời owner trực tiếp chỉ
   là «xem và xử lý tiếp nha em». Agent hiểu là owner chuyển chỉ thị (tiền lệ QD-099) — QD-102 `nguyen_van_ghi_chu`.
2. **Từng mục «giữ hiện trạng» của QD-101** (FU-541 giữ (a) · FU-524 giữ ba lớp · FU-531 giữ nhãn CHOT_1_SO · FU-462 · FU-537 · FU-540 · FU-529 ·
   FU-516 · FU-542 (ii) · huỷ FU-533 …): danh sách do agent lập; «owner chưa xem từng mục» — QD-101 `nguyen_van_ghi_chu`. «Giữ» = chưa đổi gì, không
   phải owner chọn phương án đó.
3. **«Prompt giữ như QD-094».** CH Phần 4 và SỔ:908 viết «anh đã chốt «giữ như QD-094» ngày 14/12 (QD-101)». P21 §1 nói ngược lại: gói sửa prompt
   **chưa từng được owner chọn từng mục**; FU-531 chỉ được đóng theo hiện trạng trong lượt dọn sổ. Ghi đúng: prompt **đang giữ hiện trạng**, owner
   chưa quyết 21 mục.
4. **QD-038 «giữ học lại hằng tuần, hạn rà mới 15/03/2027»** (V11357): chữ «giữ» đến từ bài TanPhatAI; hạn 15/03/2027 do agent đặt.
5. **Mọi khuyến nghị trong CH** (D1 có · D2 b · D3 + D4 trước 20/12 · D5 duyệt · D6 làm · D8 chưa làm · prompt (c) …) là của agent. Riêng FU-539 đề
   xuất 3: agent khuyên (b) giữ chạy tay, **owner chọn (a)** — đó mới là lời owner (CH Phần 3; SỔ:909).
6. **«Không nới vòng chờ 30 phút»** (V11363 · V11364): owner nêu hai cách «nới thời gian verify» hoặc «kiểm tra hàng ngày ở mốc sau giờ sổ»; agent chọn
   cách thứ hai. Đừng ghi «owner chọn không nới».
7. **Nguyên nhân thiếu đài:** owner nêu giả thuyết «đài sổ muộn vượt mốc» (SỔ:909). Phép đo của agent (V11363): 0/735 ngày-miền kết thúc thiếu từ 14/04;
   chỗ hở là nguồn hỏng lâu hơn 30 phút / khởi động lại giữa vòng chờ. Đây là **đo lường**, không phải quyết định — và lệch với giả thuyết của owner.
8. **«Không tách khoá ghi kho»** và luật dãy HM-xx (không số V, không bốn mặt, cài thật thì xin số V) do agent đặt (V11365; `SO_HIEU_HM.md`). Owner gợi
   ý «1 khóa , 1 số hiệu riêng»; agent làm số hiệu riêng, còn khoá thì sửa cho tự trả thay vì tách.
9. **Kết luận đo lường** — «may rủi» (V11338), «chưa phân biệt được với nền» (RL-123 · RL-125), «giữ không phải vì đã chứng minh có ích» (V11346) — là
   khẳng định của agent ở tầng `REPORT_PROVEN`, không phải quyết định.
10. **Nhãn trạng thái và hạn** (`DEPLOYED_PENDING_LIVE_VERIFY`, `OWNER_DECISION_NEEDED`, hạn 16/12 · 17/12 · 19/12 · 02/01) do agent đặt; hạn là hạn xem
    lại (BVM).
11. **Cách đọc QD-103:** «Phần 2» / «Phàn 3» và số 1 / 2 / 3 ứng với thứ tự mục trong CH; «nhà em» = «nha em» (gõ nhầm) — đều là cách agent đọc
    (QD-103 `nguyen_van_ghi_chu`). FU-539 đề xuất 2 (a): việc sửa câu nhật ký cho khớp hành vi là phần agent thêm, không đổi hành vi.
12. **Cách xếp 539a** (sửa 5 ô kết quả cũ theo công bố gốc): RP V11346 · RP V11347 xếp là việc agent làm sau nghiệm thu; owner chưa nói về 539a trong
    V11332 → V11365 (xem mục 6).

## 6. Chỗ không chắc / nguồn lệch nhau

1. **Giờ ước:** các lời owner từ 15/12 ~12:10 (gồm ~12:58 và ~13:25 ở hàng 6) chỉ có giờ ước theo nhật ký lệnh — sổ ghi rõ «tin IDE không mang giờ».
   Dòng ~10:28 ở SỔ:908 ghi «~10:28», dòng kết quả SỔ:910 ghi «10:28:28».
2. **Số lệch prompt:** RP V11360 ghi «20 mục lệch A-10 còn + 1 mới»; P21 §1 đếm 18 dòng chữ (bảng K13) + 1 mới + 2 lệch theo dữ liệu = 21, và tự ghi
   «con số 20 không đếm thẳng ra được từ bảng K13».
3. **Prompt «đã chốt giữ» hay chưa:** CH Phần 4 + SỔ:908 nói owner đã chốt; P21 §1 + QD-101 `nguyen_van_ghi_chu` cho thấy owner chưa xem từng mục
   (mục 5 ý 3). Gói này theo P21.
4. **Phạm vi 539a:** QD-101 `pham_vi` không nhắc chữ «539a»; QD-103 `pham_vi` ghi «CHƯA ĐƯỢC: … sửa ô lịch sử lottery_results ngoài phạm vi QD-101
   (539a)». Không rõ 539a có nằm trong QD-101 hay không — TanPhatAI **không** ghi 539a là đã duyệt; hiện chưa làm.
5. **Cách coi bài TanPhatAI không nhất quán:** RP V11345 (14/12) ghi bài TanPhatAI «không phải chỉ thị owner (QD-100)»; QD-102 (15/12) coi khối
   «Chỉ thị đề xuất» là nội dung owner chuyển vì có lời «xem và xử lý tiếp». Hai lần xử lý khác nhau trên cùng loại tin.
6. **Tiêu đề CHANGELOG còn chữ đã rút:** `CL V11344` vẫn ghi «dao động trong vùng chọn bừa» (sổ chỉ thêm, không sửa dòng cũ); chữ đúng ở RL-125.
7. **Chỉ mục công khai:** `LATEST_REPORT.json` đọc từ bản chép kho công khai trên máy dev (nhánh `main` khớp `origin/main` ở lần lấy cuối), không đọc
   thẳng GitHub.
8. **Trang Notion:** đọc được (không lỗi). Notion ghi lần sửa cuối 14:03:41 giờ VN ngày 15/12 nhưng khối đầu vẫn ghi V11331 — có thể lần sửa đó chỉ ở
   khối Hermes; gói này không biết ai sửa.
9. **Ngoài phạm vi:** việc cài Hermes trên máy mới (dãy HM-xx) chỉ ghi ở sổ và `SO_HIEU_HM.md`, chưa có báo cáo V — gói này không xếp tầng và không
   chép chi tiết máy.
