# V11336 — Chiều 10/12: prompt AI MT CÓ khối kết quả MN cùng ngày (dump từ hàm đang phục vụ, khớp băm 3/3); đo 97–131 ngày: lượt ML chạy lại + lượt AI chỉ chạy SAU khi miền nguồn đủ đài (cổng B-STRICT) — 0 ngày vắng đài; ô sai lọt vào prompt AI: đúng 2 ô ĐB MT đã biết (11/10 · 19/11); khối «nhãn đã tiêu» gỡ từ 03/12 ⇒ bỏ việc dựng prompt MB 19/11; FU-541 đo xong ⇒ trình anh (a) / (b) / (c); C28 chạy thật lượt 18:05 (28 phép, C28 OK) ⇒ FU-292 ĐÓNG; FU-496 K8 (b) đạt; bản vá 539c · 542 (i) chuẩn bị sẵn (CHƯA CÀI) (10/12/2026)

> Phiên: 10/12/2026 16:46 → 18:09 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **FU-292 / C28 = RUNTIME_PROVEN** (lượt bộ tự kiểm 18:05 tự nhiên 10/12: 28 phép, C28 OK) · mọi kết luận khác = **REPORT_PROVEN** (dump prompt bằng chính hàm đang phục vụ trên thư mục tạm máy chủ, băm khớp trace · DB máy chủ chỉ đọc · đọc mã). Không sửa mã đang chạy (hai bản vá chỉ áp trên bản chép tạm), không đổi số / chấm / quyền / giao diện, không gọi AI.

## 1. Tóm tắt

- **Prompt AI MT có khối MN(D):** dump lúc 16:46 bằng chính hàm đang phục vụ, khớp băm trace **3/3** (`07475e644403a372…`, 15.223 ký tự, CONTEXT_ONLY_V2, PB-22.0). Ba model nhận **cùng một prompt**. Prompt ghi «NGUỒN 4 MN(D) 2026-12-10 (3 đài)»: An Giang · Bình Thuận · Tây Ninh, mỗi đài 6 giải (ĐB · G1 · G2 · G5 · G7 · G8). Đây là thiết kế: mục 8 trong chính prompt ghi «MT ngày D = MN D + MT D-1 + MB D-1 + MN D-1».
- **Dữ liệu nguồn cùng ngày có kịp vào lượt dự đoán không — CÓ, đủ.**
  - Đo 98 ngày MT, 97 ngày MB và 131 ngày ML MB: **0 ngày** có đài nguồn lưu sau lượt gọi.
  - Lượt gọi đầu bắt đầu 5–6 giây (nhỏ nhất) đến 23–24 giây (trung vị) sau đài cuối được lưu.
  - Phép tự thử (dời giờ gọi sớm 10 phút) bắt được 98/98 · 97/97 · 131/131.
  - Mã khớp số đo: dây chuyền sau cào (ML chạy lại + AI) chỉ chạy khi miền nguồn **đủ đài + thẻ giải hợp lệ** (`scheduler.py:1611-1616` · `:1649`; cổng `:1727` MN · `:1795` MT; «B-STRICT» `:1757-1765` · `:1822-1830`; chưa đủ ⇒ «DOWNSTREAM_BLOCKED»).
- **Ô sai lọt vào prompt AI:** đúng **2** ô — ĐB MT 11/10 Khánh Hòa (vào 5/5 lượt AI MB) và 19/11 Bình Định (3/3), đều đã biết. Ba ô MN sai (giải ba / tư) và ô MT 02/09 (giải tư) **không nằm trong 6 giải của khối nguồn**. Riêng trước 03/12 còn khối chống bẫy tính nhãn từ mọi giải (chưa đo, khối đã gỡ).
- **Khối «nhãn đã tiêu» (FULL/PARTIAL_SPENT) đã gỡ khỏi prompt từ 03/12** (QD-091 câu 14b · QD-092). Bản dump MT hôm nay có 0 chữ «SPENT»; bản dump MB lúc 17:45 cũng 0. Vì vậy câu lệch nhãn 19/11 không thể lặp lại, và em **bỏ** việc dựng prompt MB 19/11 khớp băm: không quyết định nào phụ thuộc vào nó.
- **Prompt AI MB 10/12** (dump 17:45, khớp băm trace **3/3** `232980bdad9992d8…`, 15.345 ký tự): đủ «NGUỒN 4 MN(D) (3 đài)» + «NGUỒN 5 MT(D) (3 đài)» — Bình Định · Quảng Bình · Quảng Trị, mỗi đài 6 giải. Băm lúc gọi (17:30) = băm lúc dump (17:45) ⇒ lúc gọi dữ liệu MT đã đủ 3 đài, khớp phép đo nhiều ngày.
- **FU-541 đã đo xong mọi câu** ⇒ trình anh **(a) giữ · (b) tắt phép cộng ở LSTM · (c) gắn nhãn /du-doan** (mục 9). Khuyến nghị: **(a)**, và chặn giá trị sai ngay ở gốc bằng 539c (+ 539b).
- **FU-292 ĐÓNG (CLOSED_PASS):** lượt bộ tự kiểm 18:05 tự nhiên hôm nay ghi đủ **28 hàng, C28 OK** (18:05:04, `ten_la 0 · lich_lech 0`). Sha 3 tệp trên máy chủ = bản cài 10:14; PID 3141846 không đổi; `--canh-gac` trên máy chủ thoát 0 (`TEN_LA=0 LICH_LECH=0`, 27/11 → 10/12, 91 dòng).
- **FU-496 (hạn hôm nay):** phép K8 vế (b) treo từ 02/12 nay ĐẠT 3/3 miền; phần giao diện còn lại cần ảnh duyệt ⇒ hạn đề xuất 14/12.
- **Chuẩn bị sẵn, CHƯA CÀI:** bản vá 539c (soát ngày trang xskt — thử chặn 11/11) và FU-542 vế (i) (cách ly còn hiệu lực — 7/7).

> ⚠ **ĐÍNH CHÍNH RL-117 — câu «chặn giá trị sai ngay ở gốc bằng 539c (+ 539b)» ở mục này nói quá (V11342, 12/12/2026):** bộ cào chạy song song BA nguồn (minhngoc · xskt · xosodaiphat), nguồn trả kết quả trước thì thắng. 539c chỉ soát ngày trang xskt. Nguồn xosodaiphat KHÔNG soát ngày và là nguồn ghi DB đầu tiên ở 5/21 miền-ngày 05 → 11/12 (nhật ký máy chủ, chỉ đọc); minhngoc giữ bảng không đọc được ô ngày (thử: trang bỏ ô ngày ⇒ bản đang chạy trộn 22 đài của 7 ngày dưới nhãn 11/12). 539b đối soát D-1 chỉ cảnh báo SAU khi đã ghi, không chặn. ⇒ 539c + 539b chặn MỘT trong ba đường, chưa phải «ở gốc». Bản 539c v2 (đủ ba nguồn + bỏ nguồn không đọc được ngày) đã dựng, thử 32/32, CHƯA CÀI. Chưa quyết định nào của anh dựa trên câu này (FU-539 · FU-541 chờ anh). Chi tiết: `va_539c2_thu_out.txt` · REPORT_V11342 mục 3 · sổ rút lại (kho riêng) RL-117.

> ⚠ **ĐÍNH CHÍNH RL-121 — con số «5/21 miền-ngày» trong ghi chú RL-117 trên sai số (V11343, 12/12/2026):** lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi. Phần còn lại của ghi chú RL-117 giữ nguyên. `dem_luot_ghi_db_out.txt` (evidence V11343) · sổ rút lại (kho riêng) RL-121.

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới sau 10/12 ~09:45. Phiên chiều làm tiếp đúng các lời đang mở:

- 10/12/2026 ~09:45: *"Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu"*
- 09/12/2026 ~12:00: *"Xem dùm anh"* (audit MB — FU-541).

## 3. Đào bới / phát hiện

1. **Dump prompt AI MT 10/12 từ hàm đang phục vụ** (`fu525/dump_khop_bam.py 2026-12-10 MT`, chạy 16:45:59 → 16:46:23; dịch vụ PID 3141846, `gpt_analyzer.py` đang phục vụ `86abf4e39358e95b` = bản trong kho):
   - Trace production có 3 lượt chính thức: 16:37:56 gemini-2.5-flash · 16:38:19 gpt-oss-120b · 16:39:05 claude-opus-4-6. Cả ba cùng băm `07475e644403a372…`, 15.223 ký tự, dấu ô nhiễm 0.
   - Bản dump cho 3/3 **KHỚP** ⇒ payload thật.
   - Thân prompt ghi:
     - dòng ĐIỀU KIỆN: «NGUỒN 1 MN(D-1) · NGUỒN 2 MT(D-1) · NGUỒN 3 MB(D-1) · NGUỒN 4 MN(D) 2026-12-10 (3 đài)»;
     - khối «MIỀN NAM — NGUỒN 4 (MN(D) 2026-12-10, 3 đài)» với đủ số đã xổ → đuôi của ĐB · G1 · G2 · G5 · G7 · G8;
     - mục 8 «CROSS-REGION LINKAGE»: «MT ngày D = MN D + MT D-1 + MB D-1 + MN D-1 · MB ngày D = MN D + MT D + MT D-1 + MB D-1 + MN D-1».
   - Có 0 chữ «SPENT» / «anti-trap».
2. **Nguồn cùng ngày có kịp vào lượt dự đoán không** (`chi_thi_1012/nguon_luu_truoc_luot_ai.py`, chỉ đọc):
   - **Lượt AI:** giờ bắt đầu gọi = timestamp trace − `latency_seconds` (trace ghi sau khi hãng trả lời). Trace có băm từ 04/09.
     - MT: 98 miền-ngày (nguồn MN). Có **0** ngày có đài MN lưu sau lượt gọi đầu. Khe nhỏ nhất 6 giây (04/12), trung vị 24 giây.
     - MB: 97 miền-ngày (nguồn MN + MT). Có **0** ngày. Khe nhỏ nhất 5 giây (05/12), trung vị 23 giây.
   - **Lượt ML MB** (dòng official cuối trước 17:58 của 4 model ML; 131 ngày × 4 model đều lưu khung 17:3x — 4 dòng hôm nay 16:3x vì lúc đo MT chưa xổ): **0/131** ngày có đài MT lưu sau dòng ML, khe nhỏ nhất 5 giây.
     - Giờ dòng ML là giờ LƯU (sau lúc đọc), nên khe 5 giây tự nó chưa đủ chứng minh. Phần chứng minh là mã: lượt chạy lại đọc `tail_db` mọi đài miền nguồn lúc bắt đầu (`scheduler.py:6180-6203`) và chỉ được gọi bên trong cổng `_cov_flag == "COMPLETE"`.
     - `_cov_flag` chỉ là `COMPLETE` khi số đài ≥ số kỳ vọng **và** thẻ giải từng đài hợp lệ (`:1611-1616` · `:1649`). Dây chuyền «B-STRICT» nằm trong cổng này (`:1727` · `:1795`): MN → chạy lại MB + AI MT (`:1757-1765`); MT → chạy lại MB + AI MB (`:1822-1830`); chưa đủ ⇒ «DOWNSTREAM_BLOCKED», không chạy.
   - **Phép tự thử (RM-15):** dời giờ gọi sớm 10 phút thì phép đếm được 98/98 · 97/97 · 131/131 ngày «vắng» ⇒ phép so không mù.
3. **Ô kết quả sai đã biết có vào prompt không** (6 ô `DB_LECH_DA_SO`, V11335):
   - **ĐB MT 11/10 Khánh Hòa ⇒ vào prompt AI MB 5/5 lượt.**
   - **ĐB MT 19/11 Bình Định ⇒ vào 3/3** (khớp V11334: glm-5.1 chép lại khối MT(D) có 690583).
   - MN 18/10 Kiên Giang G3 · 23/10 Vĩnh Long G4 · 21/11 Bình Phước G3 · MT 02/09 Đà Nẵng G4 ⇒ **không nằm trong 6 giải của khối nguồn**. Điều này đúng cho cả mã hiện tại (thuần, FU-519) lẫn mã `3770ef7` chạy tới 02/12 (`PRIORITY_PRIZES` MN/MT = ĐB · G8 · G7 · G5 · G1 · G2, `3770ef7:gpt_analyzer.py:2344-2351`).
   - **Giới hạn — CHƯA ĐO:** trước 03/12 còn khối chống bẫy (`3770ef7:gpt_analyzer.py:5822` → `_build_owner_antitrap_block` `:6168`), chèn không điều kiện cho MT/MB.
     - Khối này tính nhãn FULL/PARTIAL_SPENT và điểm hỗ trợ cho top-10 đuôi ứng viên từ **mọi giải** (`_get_region_full_tails` `:6049-6069`, kể cả G3/G4) của miền chạy trước cùng ngày và D-1.
     - Vì vậy ô G3/G4 sai có thể đã đổi **nhãn** một đuôi ứng viên ở ngày D và D+1. Khối đã gỡ ngày 03/12.
4. **Băm prompt khác nhau theo model ngày 02–03/12** (cả MT lẫn MB). Ba lượt gọi cách nhau ≤ 2 giây, và không đài nguồn nào lưu giữa các lượt ⇒ khác do **nội dung theo model** trong hai ngày đó, không phải do dữ liệu. Từ 04/12 ba model cùng một băm. Chưa soi là khối nào: không ảnh hưởng kết luận.
5. **Khối «nhãn đã tiêu» đã gỡ 03/12:** `gpt_analyzer.py:5324-5330` ghi «(2) «OWNER ANTI-TRAP CHECK» (_build_owner_antitrap_block …) — QD-092 gỡ cùng 14b … KHÔNG AI GỌI nữa».
   - Câu lệch V11334 (mã `3770ef7` tính 83 = FULL_SPENT, AI viết «PARTIAL_SPENT») thuộc khối đã gỡ ⇒ không lặp lại được.
   - Dựng lại prompt MB 19/11 khớp băm phải cần mã cũ + DB đúng lúc 17:31, và ngày đó mỗi model một băm. Không lựa chọn (a)/(b)/(c) nào phụ thuộc vào việc này ⇒ **KHÔNG LÀM** (RM-05: câu đang chặn quyết định là «giữ hay tắt phép cộng», không phải nhãn của khối đã gỡ).
6. **Dump prompt AI MB 10/12** (`fu525/dump_khop_bam.py 2026-12-10 MB`, hẹn giờ 17:45:00 → 17:45:22; PID 3141846, `gpt_analyzer.py` `86abf4e39358e95b` = bản trong kho):
   - Trace production: 17:30:12 gemini-2.5-flash · 17:30:52 gpt-oss-120b · 17:31:05 claude-opus-4-6 — cùng băm `232980bdad9992d8…`, 15.345 ký tự, CONTEXT_ONLY_V2, PB-22.0, dấu ô nhiễm 0. Dump 3/3 **KHỚP** ⇒ payload thật; ba model cùng một prompt.
   - Dòng ĐIỀU KIỆN: «… NGUỒN 4 MN(D) 2026-12-10 (3 đài) · NGUỒN 5 MT(D) 2026-12-10 (3 đài)»; nền b ≈ 23,8% (27 đuôi lô).
   - Khối «MIỀN TRUNG — NGUỒN 5 (MT(D) 2026-12-10, 3 đài)»: Bình Định ĐB 796660 · Quảng Bình ĐB 175909 · Quảng Trị ĐB 326244, mỗi đài ĐB · G1 · G2 · G5 · G7 · G8 đủ số → đuôi. Mục 8: «MB ngày D = MN D + MT D + MT D-1 + MB D-1 + MN D-1».
   - 0 chữ «SPENT» / «anti-trap» ⇒ khối nhãn đã tiêu thật sự không còn trên đường đang chạy.
   - Băm dump 17:45 = băm lúc gọi 17:30 ⇒ dữ liệu nguồn lúc gọi giống hệt lúc dump ⇒ hôm nay không đài MT nào lưu sau lượt AI MB (xác nhận thêm phép đo mục 2 cho chính ngày 10/12). Các số MT(D) này được soát với hai nguồn ở lượt đối chiếu 18:38.
7. **C28 chạy thật** (`chi_thi_1012/cai_fu292.py --sau-cai`, hẹn giờ 18:07:30, chỉ đọc máy chủ):
   - Sha trên máy chủ: `_v20261210_soat_ten_lich_dai.py` 74e5d6529feb6d88 · `_v10900_consistency_guard.py` c52e1ed4ece2b01d · `_v11006_ten_dai.py` 3f4f9aca1c27e896 = bản cài 10:14. PID 3141846 (active) · health 200 · khách 401 (bộ tự kiểm · /choi).
   - `--canh-gac` trên máy chủ: thoát 0 · `TEN_DAI=DAT DAI_SONG=41 BI_DANH=360 TEN_LA=0 LICH_LECH=0 CUA_SO=2026-11-27..2026-12-10 DONG=91`.
   - Bảng `v10900_consistency_guard` ngày 10/12: **28 hàng · C28: OK · 2026-12-10T18:05:04+07:00 · {"ten_la": 0, "lich_lech": 0}** ⇒ `SAU_CAI_FU292=DAT` ⇒ FU-292 RUNTIME_PROVEN ⇒ `CLOSED_PASS`.
8. **FU-496 (hạn hôm nay 10/12) — phần treo từ 02/12:** «K8 vế (b) MT/MB — kiểm lại tối nay» (V11225) chưa có bản ghi.
   - Chạy lại đúng phép K8 (`docs/phien_20261202/v11225/kiem_song_k8.py`) cho ngày 09/12 (`chi_thi_1012/k8_fu496_0912.py`, chỉ đọc): **ĐẠT 3/3 miền**. Sổ đăng ký 11 model = 11 model có dòng dự đoán, ngoài tập 0, thiếu dòng 0.
   - Còn lại của FU-496 đều là **giao diện cần nền / định nghĩa**: huy hiệu «xx% 30d» so nền từng miền · 4 định nghĩa «WR» · /pnl «Mỗi nháy trúng» · Coverage/Lift/EV. Cộng một câu hỏi chưa từng hỏi anh: /user-view mặc định hiện số của MỘT model — có muốn hiện số CHÍNH THỨC (bundle) không. Đổi giao diện cần ảnh duyệt trước (QD-086 C4) ⇒ em đề xuất **dời hạn sang 14/12**, sau nhóm quyết định dữ liệu hạn 13/12 (RM-06: hạn theo ưu tiên thật).

9. **Chuẩn bị sẵn bản vá FU-539c — CHƯA CÀI, chờ anh duyệt** (`chi_thi_1012/fu539c/va_539c.py --thu`, áp lên bản chép tạm `scraper.py` sha `dd6b3c448b420d32`):
   - Tải lại trang xskt công khai bằng chính `scraper.fetch_xskt_html`: trang «21/9/2026» có bảng MN0 / MT0 đề **«Thứ 2 20/07»** (nội dung 9 tuần trước), bảng MB0 đứng sau tiêu đề đúng «XSMB ngày 21/09».
   - **Phát hiện thêm:** 20/07 cũng là thứ Hai ⇒ trang cũ trả đúng **bộ đài thứ Hai** (TP. HCM · Đồng Tháp · Cà Mau). Lỗi kiểu này **qua mặt phép C28** (lịch đài theo thứ vẫn khớp); chỉ phép soát ngày hoặc so hai nguồn mới bắt được.
   - Bản vá 3 chỗ: hàm `_xskt_ngay_khop` · MN/MT soát ô đầu hàng tiêu đề «Thứ X DD/MM» · MB soát tiêu đề «XSMB ngày DD/MM» ngay trước bảng. Lệch rõ ⇒ bỏ nguồn xskt lượt đó; không đọc được ngày ⇒ giữ (như minhngoc).
   - Thử chặn **THU_539C=DAT 11/11**: bỏ trang lệch ngày (trang thật 21/09 MN · MT; giả lập MN · MB), giữ nguyên kết quả trang đúng (09/12 ba miền · 21/09 MB · trang 21/09 với ngày đích 20/07), ca biên hàm ngày, bản cũ mù (trả 3 đài cho ngày sai).
10. **Chuẩn bị sẵn bản vá FU-542 vế (i) — CHƯA CÀI** (`chi_thi_1012/fu542/va_542_i.py --thu`, bản chép tạm `_v11185_roster_goi_token.py` sha `dcd25647bb132d6f`):
   - `_doc_cach_ly` chỉ tính mục DETERMINISTIC hoặc còn cooldown — **cùng luật với `kiem()`**; vẫn chỉ đọc. Bốn chỗ dùng (roster · uỷ quyền · 2 chỗ báo cáo) đổi theo một hàm.
   - Thử chặn **THU_542_I=DAT 7/7**: TRANSIENT hết hạn — bản cũ vẫn chặn (lỗi), bản vá thả; còn hạn / DETERMINISTIC / giống tệp máy chủ hôm nay (2 mục DETERMINISTIC 13/09) — không đổi; bản vá trùng `kiem()` mọi ca.
   - **Vế (ii) (cờ JSON / nhiệt độ 0) chưa chuẩn bị:** cờ gắn ở nhiều nhánh, kể cả lỗi chưa phân loại (`gpt_analyzer.py:4179-4183`) và lỗi phân tích luồng (`:4172-4175`). Sửa phải đổi luồng thử lại trong một lượt gọi ⇒ làm sau khi anh quyết.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đo, không sửa:** chưa thấy lỗi mới. Dây chuyền chờ đủ đài đúng thiết kế. Chỗ hở đã biết (giá trị sai nhưng đủ chữ số vẫn qua cổng `validate_prize_card`, vì cổng chỉ đếm) thuộc FU-539, sửa cần anh duyệt.
- **FU-541 khuyến nghị (a) giữ phép cộng:**
  - Phép cộng làm đúng bộ nguồn ghi ở mục 8 của prompt (mã gọi là owner-doctrine).
  - Rủi ro duy nhất đo được nằm ở **giá trị lưu sai từ nguồn**: 2/131 ngày vào phép cộng, 1 ngày vào thẻ. Chặn ở gốc (539c soát ngày trang xskt · 539b đối soát D-1) có lợi cho cả ba miền và mọi model, không riêng LSTM MB.
  - (b) tắt phép cộng sẽ đổi hạng 1 LSTM MB 127/130 ngày và bạch thủ FINAL 16/130 ngày. Đây là đổi số ⇒ cần QD + phiếu cài, và không có bằng chứng lợi hay hại (QD-085 G1).
  - (c) gắn nhãn /du-doan là thay đổi giao diện ⇒ cần ảnh duyệt trước (QD-086 C4).
- **Bỏ dựng prompt MB 19/11:** xem mục 3(5). Chi phí cao, không đổi quyết định nào.
- **Chuẩn bị sẵn bản vá 539c và 542 (i) trước khi anh quyết:** để nếu anh duyệt tối nay thì cài được ngay ở khung gần nhất (sau 18:45) với phiếu cài 6 mục. Chỉ chạy trên bản chép tạm, không đụng `web/backend` đang chạy. Anh không duyệt thì bỏ, không ảnh hưởng gì.

> ⚠ **ĐÍNH CHÍNH RL-117 — «Chặn ở gốc (539c soát ngày trang xskt · 539b đối soát D-1)» ở mục này nói quá (V11342, 12/12/2026):** 539c chỉ phủ nguồn xskt; nguồn xosodaiphat (không soát ngày, ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12) và minhngoc (giữ bảng không có ô ngày) vẫn hở; 539b chỉ cảnh báo sau khi ghi. Lý do khuyến nghị (a) của FU-541 vì thế yếu hơn đã viết — (a) vẫn là trạng thái đang chạy, không đổi số. Bản v2 ba nguồn: thử 32/32, chưa cài. Chi tiết: REPORT_V11342 mục 3 · sổ rút lại (kho riêng) RL-117.

> ⚠ **ĐÍNH CHÍNH RL-121 — con số «ghi DB đầu tiên 5/21 miền-ngày» trong ghi chú RL-117 trên sai số (V11343, 12/12/2026):** lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi. Phần còn lại của ghi chú RL-117 giữ nguyên. `dem_luot_ghi_db_out.txt` (evidence V11343) · sổ rút lại (kho riêng) RL-121.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| dump prompt AI MT 10/12 | FU-541: «prompt AI MT có khối MN(D) — CHƯA ĐO» (V11332) | có — NGUỒN 4 MN(D) 3 đài, 6 giải; payload thật | V11336 · `fu525/dump/2026-12-10/` (kho riêng) | `DUMP_KHOP_BAM=DAT` 3/3 |
| phép đo nguồn kịp lượt dự đoán | chưa có | `chi_thi_1012/nguon_luu_truoc_luot_ai.py` (mới, chỉ đọc) | V11336 | `NGUON_LUU_TRUOC_LUOT_AI=XONG` · tự thử 98 · 97 · 131 |
| dump prompt AI MB 10/12 | chưa từng dump MB sau khi gỡ khối nhãn đã tiêu | đủ MN(D) + MT(D) 3 đài; 0 «SPENT»; payload thật | V11336 · `fu525/dump/2026-12-10/` (kho riêng) | `DUMP_KHOP_BAM=DAT` 3/3 |
| FU-292 / C28 | `DEPLOYED_PENDING_LIVE_VERIFY` (cài 10:14, chờ lượt 18:05) | lượt 18:05 tự nhiên: 28 phép · C28 OK ⇒ `CLOSED_PASS` | V11336 | `SAU_CAI_FU292=DAT` |
| FU-496 K8 (b) | «kiểm lại tối nay» (02/12) — không có bản ghi | ĐẠT 3/3 miền ngày 09/12 | V11336 · `chi_thi_1012/k8_fu496_0912.py` | `K8_FU496_0912=DAT` |
| bản vá FU-539c (chuẩn bị) | chỉ đề xuất bằng chữ (V11335) | `fu539c/va_539c.py` + 6 trang thử (`fu539c/trang/`) — CHƯA CÀI | V11336 | `THU_539C=DAT` 11/11 |
| bản vá FU-542 (i) (chuẩn bị) | chỉ đề xuất bằng chữ (V11335) | `fu542/va_542_i.py` — CHƯA CÀI | V11336 | `THU_542_I=DAT` 7/7 |
| FU-541 | `MEASURED_BUT_NOT_FIXED` — còn prompt MT · prompt MB 19/11 | `OWNER_DECISION_NEEDED` — đo xong, trình (a)/(b)/(c) | V11336 | sổ theo dõi |
| mã · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Phép tự thử của phép đo mới (RM-15): dời giờ gọi sớm 10 phút ⇒ bắt được 98/98 (MT) · 97/97 (MB) · 131/131 (ML) ⇒ số «0 ngày vắng» không phải do phép mù.
- Dump khớp băm: điều kiện «payload thật» là băm dump = băm trace từng model (3/3 MT · 3/3 MB).
- **Kiểm sau cài FU-292 trên máy chủ** (`cai_fu292.py --sau-cai`, 18:07:30, chỉ đọc — mục 6 phiếu cài: kiểm thứ ĐANG PHỤC VỤ): sha 3 tệp = bản cài · PID 3141846 · health 200 · khách 401 · `--canh-gac` thoát 0 · bảng 18:05 ngày 10/12 đủ 28 hàng, C28 OK ⇒ `SAU_CAI_FU292=DAT`.
- Thử chặn hai bản vá chuẩn bị: `THU_539C=DAT` 11/11 · `THU_542_I=DAT` 7/7 (bản cũ mù ở ca lỗi thật: T11 · K1 · K5). Sha `scraper.py` / `_v11185_roster_goi_token.py` trong kho vẫn là bản gốc (dd6b3c448b420d32 · dcd25647bb132d6f) — bộ ghi tài liệu kiểm lại trước khi ghi.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bản đầu của phép đo **thiếu phép tự thử**: chạy lần một ra «0 ngày vắng» ở cả ba phép, mà số 0 không phân biệt được với phép so mù. Em thêm khe giờ + dời sớm 10 phút rồi chạy lại.
- Câu kết của mục (C) bản đầu ghi «giải KHÔNG có trong prompt» — **rộng hơn phép đo**: trước 03/12 khối chống bẫy dùng mọi giải. Sửa chữ thành «không có trong 6 giải của khối nguồn», thêm dòng giới hạn, chạy lại trước khi ghi báo cáo.
- Đọc nhầm tên khoá tệp đối chiếu V11335 (`o_lech`/`giai` thay vì `ket`/`nhom`) ⇒ bản đầu bỏ sót 6 ô; sửa trước lần chạy đầu có kết quả.
- Giờ dòng ML là giờ LƯU, không phải giờ đọc ⇒ khe 5 giây không tự chứng minh được ML đọc đủ đài; em bổ sung bằng chứng mã (cổng COMPLETE) thay vì kết luận từ khe giờ.
- `git show` ra tệp mã cũ lần đầu rơi vào thư mục tạm hệ thống ngoài thư mục nháp phiên — đã chuyển vào thư mục nháp.
- Bộ thử 542 (i) ca K7 lần đầu **trượt** vì em đếm cả dòng `def _doc_cach_ly():` như một chỗ gọi (cũ 5 · mới 4). Lỗi ở bộ thử, không ở bản vá; sửa phép đếm (trừ dòng def) ⇒ 7/7.
- Ca giả lập T7 của bộ thử 539c lần đầu viết theo HTML đoán («</span><br/>»). Em đọc HTML thật (`</a><br>09/12`) rồi viết lại trước khi chạy.
- `fu525/dump/2026-12-10/ket_qua.json` là tệp chung của cả ngày ⇒ lượt dump MB 17:45 ghi đè bản MT 16:46 (tệp chưa commit). Bằng chứng MT vẫn đủ ở `dump_khop_bam_2026-12-10_MT_out.txt` (tên theo miền) + 6 tệp prompt MT; lần sau dump nhiều miền trong ngày nên chạy một lệnh cho cả hai miền.

## 8. Gỡ về

- Không đổi mã / DB / cấu hình ⇒ không có gì để gỡ trên máy chủ. Hai bản vá 539c · 542 (i) chỉ là tệp trong `docs/phien_20261206/chi_thi_1012/` — chưa áp vào `web/backend`.
- Tài liệu: `git revert` commit V11336.

## 9. Theo dõi tiếp

- **FU-541** (`OWNER_DECISION_NEEDED`, hạn 13/12). Anh chọn:
  - **«FU-541 (a) giữ»** — em khuyến nghị; chặn sai ở gốc bằng FU-539c / 539b.

> ⚠ **ĐÍNH CHÍNH RL-117 (V11342, 12/12/2026):** «chặn sai ở gốc bằng FU-539c / 539b» nói quá — 539c chỉ phủ một trong ba nguồn cào, 539b chỉ cảnh báo sau khi ghi. Xem ghi chú RL-117 ở mục 1 · sổ rút lại (kho riêng) RL-117.

  - **«FU-541 (b) tắt phép cộng»** — đổi số MB ⇒ QD mới + phiếu cài, cài sau 18:45.
  - **«FU-541 (c) gắn nhãn»** — làm ảnh /du-doan cho anh duyệt trước.
- **FU-539** (`OWNER_DECISION_NEEDED`, hạn **hôm nay 10/12**): «FU-539a duyệt sửa» · «FU-539b dựng» · «FU-539c duyệt». Bản vá 539c đã sẵn (thử chặn 11/11). Anh duyệt thì em làm phiếu cài 6 mục và cài sau 18:45 (cần khởi động lại dịch vụ một lần — bộ cào nạp trong tiến trình dịch vụ).
- **FU-542** (`OWNER_DECISION_NEEDED`, hạn 13/12): «FU-542 duyệt sửa» / «FU-542 để nguyên». Vế (i) đã sẵn (thử chặn 7/7); vế (ii) làm sau khi anh duyệt. Nếu anh duyệt cùng 539c thì gộp chung một lần khởi động lại.
- **FU-496** (hạn 10/12 ⇒ đề xuất **14/12**): K8 (b) xong. Còn phần giao diện cần nền / định nghĩa ⇒ em làm ảnh để anh duyệt. Câu hỏi nhẹ: /user-view mặc định hiện số của một model — anh có muốn hiện số CHÍNH THỨC (bundle) không?
- **FU-292** — ĐÓNG `CLOSED_PASS`. Từ nay lịch / tên đài đổi ⇒ C28 báo LECH ngay trong lượt 18:05 cùng ngày (hiện ở /monitoring).
- **FU-524** (Q7): sau 18:45 hôm nay — đồng bộ DB, phát lại lượt 10/12 ⇒ đủ 5 ngày ⇒ trình anh.
- **Đối chiếu nguồn 19/11 → 10/12** (`chi_thi_1012/doi_chieu_nguon_1911_1012.py`, hẹn 18:38): soát kết quả lưu hôm nay của cả ba miền với từng nguồn.
- **Chờ anh từ trước:** FU-462 (dời ảnh chụp DB — em khuyến nghị «không dời») · FU-500 (ảnh trang Cài đặt) — quá hạn 09/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 10/12 ~09:45 «… MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu» · 09/12 ~12:00 «Xem dùm anh» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | prompt AI MT 10/12 có NGUỒN 4 MN(D) (băm khớp 3/3) · prompt AI MB 10/12 có MN(D) + MT(D) đủ 3 đài (băm khớp 3/3) · dây chuyền ML chạy lại + AI chỉ chạy khi miền nguồn COMPLETE (`scheduler.py:1611-1616` · `:1757-1765` · `:1822-1830`) — 0 ngày vắng đài · 2 ô ĐB MT sai vào prompt AI MB · khối chống bẫy gỡ 03/12 (`gpt_analyzer.py:5324-5330`) · bộ tự kiểm 18:05 ngày 10/12: 28 phép, C28 OK | `evidence/dump_khop_bam_2026-12-10_MT_out.txt` · `evidence/nguon_luu_truoc_luot_ai_out.txt` · `evidence/dump_khop_bam_2026-12-10_MB_out.txt` · `evidence/cai_fu292_sau_cai_out.txt` · `evidence/k8_fu496_0912_out.txt` · `evidence/va_539c_thu_out.txt` · `evidence/va_542_i_thu_out.txt` |
| `DOC_SAID` | FU-541 (V11332): «Prompt AI MT: mã có đoạn cho dùng MN(D) … CHƯA ĐO» ⇒ nay ĐÃ ĐO, khớp mã · FU-541 (V11334): «Lệch chưa giải thích: … AI viết PARTIAL_SPENT» ⇒ khối đó đã gỡ 03/12, không lặp lại · mục 8 của prompt «MT ngày D = MN D + …» = `CODE_DID` (khớp) | `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi V11336 — (1) FU-541 ĐO XONG, chuyển `OWNER_DECISION_NEEDED`: prompt AI MT 10/12 có MN(D), MB có MT(D) (dump khớp băm 3/3 + 3/3); lượt ML chạy lại + AI chỉ chạy khi nguồn đủ đài (0 ngày vắng / 97–131 ngày, cổng COMPLETE); ô sai vào prompt AI đúng 2 (ĐB MT 11/10 · 19/11); khối nhãn đã tiêu gỡ 03/12 nên bỏ dựng prompt MB 19/11 — chờ anh (a) giữ (khuyến nghị) · (b) tắt phép cộng · (c) gắn nhãn; (2) FU-292 ĐÓNG `CLOSED_PASS` — C28 chạy thật lượt 18:05 10/12 (28 phép); (3) FU-496 K8 (b) ĐẠT 3/3, hạn đề xuất 14/12, câu hỏi /user-view chờ anh; (4) bản vá 539c (11/11) và 542 (i) (7/7) CHUẨN BỊ, CHƯA CÀI — chờ anh duyệt; FU-539 vẫn chờ quyết (hạn hôm nay). Mã đi trước tài liệu: không.
