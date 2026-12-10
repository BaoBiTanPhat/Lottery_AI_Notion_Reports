# V11335 — Sáng 10/12: sáp nhập tỉnh — lịch đài · tên đài · thứ · tỉnh KHÔNG đổi tới 09/12 (tra mạng + DB 4.602 dòng); FU-292 cảnh gác tên + lịch đài sửa định nghĩa và CÀI (phép C28, 28 phép); đối chiếu kết quả xổ 131 ngày — MB sạch 131/131, MN/MT 6 ô (5 đã có FU-539 + 1 mới), trang xskt «21/09» là kết quả 20/07 và bộ phân tích xskt không soát ngày; MB: soát rò trạng thái giữa miền ⇒ 2 lỗi tiềm ẩn phía AI (FU-542), chuỗi trắng 9 ngày trong dải may rủi (10/12/2026)

> Phiên: 10/12/2026 09:45 → 10:26 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **FU-292 / C28 = DEPLOYED** (cài 10:14, kiểm ngay trên máy chủ đạt; **RUNTIME_PROVEN chờ lượt 18:05 tự nhiên hôm nay**) · mọi kết luận khác = **REPORT_PROVEN** (DB máy chủ chỉ đọc · trang công khai tải bằng đúng hàm của bộ cào · đọc mã). Không sửa DB kết quả, không đổi số / chấm / quyền / giao diện, không gọi AI.

## 1. Tóm tắt

- **Sáp nhập tỉnh — tới 09/12/2026 lịch xổ KHÔNG đổi.** Tra mạng: tin kết quả 26/10 · 26/11 · 01/12 · 02/12 · 09/12/2026 vẫn đúng lịch cũ (T3 Bến Tre · Vũng Tàu · Bạc Liêu; T4 Đồng Nai · Cần Thơ · Sóc Trăng; T5 Tây Ninh · An Giang · Bình Thuận …). Bộ Tài chính có **dự thảo** lịch MN mới «từ 01/01/2026» (công văn 15825/BTC-DCTC ngày 10/10/2025, lấy ý kiến tới 17/10/2025: còn 14 công ty, TP.HCM 4 lần/tuần, Vĩnh Long · Cần Thơ · Lâm Đồng 3 lần/tuần) — **chưa áp dụng** tới 09/12/2026. DB máy chủ 01/01/2025 → 09/12/2026 (4.602 dòng): **41/41 đài giữ nguyên tên, thứ, miền** trước/sau mốc gộp 01/07/2025, trừ một thay đổi đã biết từ V11008 — **Huế thêm ngày xổ Chủ Nhật từ 26/10/2025**; 0 tên ngoài 41 đài chuẩn; 0 dòng trùng; MB 8 ngày không có dòng = Tết.
- **Cảnh gác tên đài cũ MÙ — đã sửa và CÀI (FU-292).** `_v11006_ten_dai.py --canh-gac` không thể báo (coi mọi tên trong 400 ngày là «đài sống» rồi soát tên 30 ngày) và chưa từng có lịch chạy. Nay phép **C28** trong bộ tự kiểm 18:05: so 14 ngày gần nhất với **41 đài chuẩn cố định + lịch đài theo thứ**. Thử chặn 8/8 (bản cũ mù 2/2); cài 10:14, máy chủ chạy thật: 0 tên lạ · 0 ngày lệch lịch · đủ 28 phép · dịch vụ không khởi động lại · 4 bảng khoá giữ nguyên. Lịch xổ đổi (gộp công ty) hay nguồn đổi tên đài ⇒ **báo ngay trong ngày**.
- **Đối chiếu kết quả xổ 131 ngày (01/08 → 09/12) với từng nguồn riêng — MB SẠCH 131/131.** MN 3 · MT 3 ô DB khác cả hai nguồn: 5 ô đã có trong FU-539 (kèm công bố gốc công ty XSKT) + **1 ô mới**: MT 02/09 Đà Nẵng giải tư 28849 (đúng 29949 — hai số cuối vẫn 49, không đổi trúng/trượt lô). Ba ô sai của MT đều lưu đúng 17:30:00–01 (231/318 dòng MT lưu trong phút 17:30). **Trang xskt «21-09-2026» đang trả kết quả ngày 20/07** (trùng 90/90 giá trị) và **bộ phân tích xskt không soát ngày in trên trang** (minhngoc có) ⇒ ngày nào xskt trả lời trước bộ cào sẽ lưu nhầm cả ngày — đề xuất **539c**.
- **MB «thua liên tục» — đã soát lỗi đầu–cuối:** dữ liệu kết quả MB đúng 131/131 ngày; thẻ giải MB đủ 27 giải 699/700 dòng (1 dòng 01/01/2026 trống ĐB, nạp bù 17/01). Lỗi đã biết ở đường MB: phép cộng liên miền LSTM (FU-494/541) — đuôi ĐB MT sai lọt vào 2/131 ngày, vào thẻ 1 ngày (19/11); FU-506 (đã sửa 02/12). **Mới hôm nay — soát trạng thái dùng chung giữa các miền** (MB chạy CUỐI nên hứng trước): **2 lỗi tiềm ẩn phía AI**, agent đã tự đọc mã xác nhận: (i) model bị **cách ly vì lỗi tạm thời (429/5xx) không bao giờ hết hạn** — hàm đọc cách ly của roster lấy mọi mục, chỗ xoá mục hết hạn nằm sau bước từ chối nên không chạy tới; sổ tay F05 ghi ngược («tự hết theo thời gian»); (ii) cờ «tắt JSON / tắt nhiệt độ 0» của gpt-oss-120b **sống suốt đời tiến trình**, bật cả khi lỗi lạ. **Chưa gây hại**: từ 02/12 đủ 3 phiếu AI 24/24 miền-ngày; nhật ký từ 03/12: 0 lần mở cách ly, 0 lần bật cờ. ⇒ **FU-542** chờ anh quyết.
- **Tiền MB tới 09/12 (thước G6):** bạch thủ trắng **9 ngày liền** (nếu chọn ngẫu nhiên xác suất gặp ngay lúc này 8,7%); 131 ngày bạch thủ MB **+19,1tr — tốt nhất ba miền**; /choi MB −31,6tr (z −0,68), trong dải. MB chỉ **27 giải/ngày** (MN 54–72) ⇒ chọn ngẫu nhiên vẫn trắng **76%** số ngày (MN 57%). **MN/MT «khởi sắc»** 7 ngày: /choi MN +18,1tr (z +2,10) · MT +13,5tr (z +1,18) — 7 ngày, **chưa được phép kết luận** (RM-04); có 3 miền × nhiều cửa sổ để chọn.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 10/12 ~09:45 | *"Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu"* | YÊU_CẦU |
| 09/12 ~12:00 | *"Xem dùm anh"* (bài TanPhatAI thứ ba — audit MB) | YÊU_CẦU (đang làm tiếp — FU-541) |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU (căn cứ cài FU-292 — chỉ thêm phép kiểm đọc) |

Đã ghi sổ `docs/SO_TUONG_TAC_OWNER.md` dòng 10/12 ~09:45 (nguyên văn, chỉ nối thêm).

## 3. Đào bới / phát hiện

**(1) Tra mạng — sáp nhập tỉnh và lịch xổ** (agent tự tìm + một tác tử con đọc 6 trang; trang 6 thuvienphapluat trả 403):

| nguồn (ngày đăng) | nói gì |
|---|---|
| [Thanh Niên 11/10/2025](http<đường dẫn máy dev>) | **dự thảo** lịch MN «từ 1.1.2026»: T2 TP.HCM · Đồng Tháp · Cà Mau · T3 TP.HCM · Cà Mau · Vĩnh Long · T4 Đồng Nai · Cần Thơ · Vĩnh Long · Lâm Đồng · T5 An Giang · Tây Ninh · Lâm Đồng · T6 TP.HCM · Vĩnh Long · Cần Thơ · T7 TP.HCM · Đồng Nai · Tây Ninh · Cần Thơ · CN Lâm Đồng · An Giang · Đồng Tháp; công văn 15825/BTC-DCTC lấy ý kiến tới 17/10/2025 — CHƯA quyết |
| [Tuổi Trẻ 21/10/2025](http<đường dẫn máy dev>) | Cần Thơ kiến nghị dời thời điểm áp dụng; cùng dự thảo |
| [Thể thao & Văn hoá 22/12/2025](http<đường dẫn máy dev>) | tiêu đề «chính thức áp dụng từ 1/1/2026», thân bài vẫn gọi là dự thảo; lịch là ảnh |
| [VTC 26/11/2026](http<đường dẫn máy dev>) · [CafeF 26/10/2026](http<đường dẫn máy dev>) | ngày 26/11 (T5): «Tây Ninh, An Giang và Bình Thuận»; 26/10 (T2): «TP.HCM, Đồng Tháp và Cà Mau» — lịch cũ |
| [Techz 01/12/2026](http<đường dẫn máy dev>) · [Techz 09/12/2026](http<đường dẫn máy dev>) | 01/12 (T3) Bến Tre · Vũng Tàu · Bạc Liêu; 09/12 (T4) Đồng Nai · Cần Thơ · Sóc Trăng — lịch cũ |
| [CafeF 10/10/2026](http<đường dẫn máy dev>) | MB thứ Bảy 10/10/2026 do «Công ty XSKT Nam Định (XSND)» quay — tên cũ |
| [Tuổi Trẻ 14/11/2025](http<đường dẫn máy dev>) · [Nhân Dân](http<đường dẫn máy dev>) · [PLO](http<đường dẫn máy dev>) | phương án gộp công ty (Cần Thơ gộp 3, giữ 3 ngày phát hành; Cà Mau đề xuất giữ 2 công ty) — đề xuất, chưa thấy quyết định cuối |

⇒ Tới 09/12/2026 **tên đài · thứ · miền trên thực tế chưa đổi**. Rủi ro thật là **lịch MN mới có thể áp dụng bất cứ lúc nào** (gộp công ty, đổi ô thứ, tên tỉnh mới) ⇒ cần cảnh gác chạy hằng ngày — mục (3).

**(2) DB máy chủ — lịch đài theo thứ** (`chi_thi_1012/soat_dai_thu_giai.py`, chỉ đọc, 01/01/2025 → 09/12/2026, 4.602 dòng; tên quy chuẩn theo (miền, thứ) bằng `station_identity`):

| miền | ngày có dữ liệu | ngày tập đài lệch lịch chuẩn | ngày không có dòng nào |
|---|---|---|---|
| MN | 708 | **0** | 0 |
| MT | 708 | 42 — **toàn bộ là Chủ Nhật trước 26/10/2025** (Huế chưa xổ CN) | 0 |
| MB | 700 | **0** | 8 — Tết (28–31/01/2025 · 16–19/02/2026) |

Trước / sau 01/07/2025: 41/41 đài cùng thứ, cùng miền; Thừa Thiên Huế: trước T2 × 26 · sau T2 × 75 + **CN × 59**. 0 tên ngoài 41 đài chuẩn, 0 tên thô khác tên chuẩn, 0 dòng trùng (ngày, miền, đài).
Thẻ giải (số giải từng nhóm + số chữ số + chỉ chữ số + đuôi ĐB/G8 đã lưu): MN 2.225 dòng 0 lỗi · MT 1.677 dòng 0 lỗi · **MB 700 dòng 1 lỗi**: 01/01/2026 Hà Nội (id 31) giải ĐB **trống** — dòng nạp bù 17/01/2026, `tail_db` rỗng (ngoài cửa sổ 131 ngày; xếp cùng hồ sơ FU-539, không tự sửa).
Ghi muộn ≥ 1 ngày: MN 1.261 · MT 932 · MB 399 dòng — đợt nạp bù cuối là 09/02/2026 21:09 và 01/03/2026; **từ tháng 3/2026 mọi dòng đều lưu cùng ngày**.

**(3) Cảnh gác tên đài — FU-292** (mở 06/08 V11006; đo 25/11 V11205: «chưa nối cron; cổng không thể nổ»): crontab máy chủ 10/12: **0 dòng** `_v11006`. Định nghĩa cũ: `dai_dang_song()` = mọi tên trong 400 ngày; `canh_gac()` bỏ qua tên đã nằm trong tập đó, soát 30 ngày ⇒ 30 ngày ⊂ 400 ngày ⇒ `TEN_LA` luôn 0. Đã sửa (mục 5) và thử: bản cũ trên DB tạm có «Lâm Đồng» T4 MN và «Xổ số ABC» MB ⇒ `TEN_LA 0` cả hai (**mù 2/2**).

**(4) Đối chiếu kết quả xổ với TỪNG nguồn** (`chi_thi_1012/doi_chieu_nguon_ket_qua.py`: DB máy chủ chỉ đọc 861 dòng; minhngoc · xskt · xosodaiphat tải trên máy dev bằng đúng hàm của `scraper.py`, ≥ 1 giây/trang; so từng nhóm giải bỏ thứ tự):

| miền | đài-ngày 2 nguồn | 1 nguồn | ô DB khác CẢ HAI nguồn | ô hai nguồn khác nhau |
|---|---|---|---|---|
| MN | 408 | 4 | **3** | 27 (21/09) |
| MT | 315 | 3 | **3** | 18 (21/09) |
| MB | **131** | 0 | **0** | 0 |

- Phép thử (RM-15): ca đã biết MT 19/11 Bình Định ĐB **bắt được** (DB 690583, hai nguồn 690593) ⇒ phép so dùng được.
- 6 ô DB khác cả hai nguồn: 11/10 MT Khánh Hòa ĐB 718519 (đúng 158572) · 19/11 MT Bình Định ĐB 690583 (690593) · 18/10 MN Kiên Giang G3 33429 (33439) · 23/10 MN Vĩnh Long G4 87992 (87962) · 21/11 MN Bình Phước G3 09268 (09269) — **5 ô này đã có trong FU-539** (công bố gốc công ty XSKT 5/5, V11331) — và **ô mới** 02/09 MT Đà Nẵng G4 **28849 (đúng 29949)**, ngoài cửa sổ 60 ngày của lần đối chiếu 08/12; hai số cuối vẫn 49 ⇒ không đổi trúng/trượt lô, chỉ đổi 3 càng.
- 45 ô «hai nguồn khác nhau» đều ngày **21/09**: DB = minhngoc, xskt khác ở mọi giải ⇒ `chi_thi_1012/xskt_2109_la_2007.py`: trang xskt «21-09-2026» **trùng DB ngày 20/07 90/90 giá trị, trùng DB 21/09 0/90**; đưa trang đó cho `parse_xskt_mn_mt(target=21/09)` ⇒ bộ phân tích **gán nhãn 2026-09-21** (không soát ngày); đối chứng: đưa trang minhngoc 20/07 cho `parse_mn_mt_results(target=21/09)` ⇒ **0 đài** (minhngoc soát ngày in trên trang, `scraper.py:803-809` · `:875-881`; hai hàm xskt `:290` · `:386` không có phép này).
- Nguồn thứ ba xosodaiphat: trang lưu trữ ra 0 đài 131/131 ngày × 3 miền (đã biết từ 08/12 — trang cùng ngày production vẫn có lúc thắng).

**(5) Giờ lưu kết quả** (`chi_thi_1012/gio_luu_va_o_sai.py`, đọc tệp đầu ra (2) + (4)): MT 318 dòng lưu cùng ngày, **231 trong phút 17:30**, sớm nhất 17:30:00; **cả 3 ô sai MT lưu 17:30:00 · 17:30:00 · 17:30:01**. MN 412 dòng 16:33–16:48; 3 ô sai MN lưu 16:35:36 · 16:39:39 · 16:40:40 (giải 3 / giải 4, quay trước ĐB). MB 131 dòng 18:30–18:34, 0 ô sai. Bộ cào lưu **thẻ đủ ô đầu tiên nó thấy** (nguồn nào trả lời trước thắng, không so nguồn thứ hai) và **không ai soát lại sau** — đúng chỗ FU-539b (đối soát D-1 chỉ cảnh báo) nhắm tới. Lượt MB 17:30 (cộng liên miền) đọc dữ liệu MT lưu trước đó vài giây.

**(6) Lỗi trên đường MB — tổng hợp** (đo lại / đọc lại; không chấm cách chọn, QD-085 G1):

| lỗi | phạm vi | gây sai số MB? | trạng thái |
|---|---|---|---|
| kết quả xổ MB lưu sai | 0/131 ngày (2 nguồn) · thẻ đủ 699/700 | không | — |
| đuôi ĐB MT sai lọt vào phép cộng liên miền LSTM MB 17:30 | 2/131 ngày: 11/10 (đuôi sai 19 — hạng 1 LSTM là 41, bạch thủ 81: không vào thẻ) · 19/11 (đuôi sai 83 ⇒ bạch thủ 83, dữ liệu đúng ⇒ 87) | 1 ngày | FU-539 (sửa dữ liệu chờ anh) · FU-541 |
| phép cộng liên miền LSTM (+0,05 đuôi ĐB MT cùng ngày) | đổi hạng 1 LSTM MB 127/130 ngày; bạch thủ FINAL do phép cộng 16/130 | đổi số, không chứng minh hơn / kém | FU-494 / FU-541 — trình (a) giữ · (b) tắt · (c) gắn nhãn |
| FU-506 trọng số MN rò sang lượt MB 17:30 | cả 4 model ML/LSTM (19/11 đã chứng minh) | đã sửa 02/12 (V11222) | đóng V11262 |
| **cách ly lỗi tạm thời không bao giờ hết** (mới) | tiềm ẩn — 0 lần từ 03/12 (nhật ký) · 24/24 miền-ngày đủ 3 phiếu AI từ 02/12 | nếu xảy ra: mất 1/3 phiếu AI mọi ngày sau | **FU-542** |
| **cờ tắt JSON / nhiệt độ 0 sống suốt tiến trình** (mới) | tiềm ẩn — 0 lần từ 03/12 | nếu xảy ra: phiếu gpt-oss-120b thành ngẫu nhiên (không nhiệt độ 0) | **FU-542** |
| `CURRENT_RUN_ID` dùng chung tiến trình | dòng ML MB do lượt MN/MT chạy lại có thể mang run_id của MN/MT | không (chỉ vết; không truy vấn nào trên `predictions` chọn theo run_id) | ghi nhận |

Chi tiết hai lỗi mới (`chi_thi_1012/kiem_cach_ly_va_co_api.py` + đọc mã):
- `_v11185_roster_goi_token._doc_cach_ly()` (dòng 222-229) trả `set(CL.danh_sach().keys())` — **mọi** mục, không xét `het_luc`; roster loại model «PROVIDER_QUARANTINED» (dòng 317-337), `uy_quyen_goi` trả DENY_QUARANTINED (dòng 465-471). Chỗ duy nhất xoá mục hết hạn là `_v11184_cach_ly_provider.kiem()` gọi ở `gpt_analyzer.py:6220` — **sau** bước uỷ quyền `:6189-6203` đã từ chối ⇒ không chạy tới. Lỗi 429 · 5xx · timeout ghi TRANSIENT (`ghi_nhan_loi`, `gpt_analyzer.py:6325-6328`) ⇒ model nằm ngoài roster **mọi miền, mọi ngày sau** tới khi nhả tay. MB chạy cuối ⇒ hứng ngay trong ngày. Tệp cách ly hiện tại: 2 mục DETERMINISTIC từ 13/09 (gpt-5-mini · gpt-5.4 — không còn trong đội), **0 mục TRANSIENT**.
- `gpt_analyzer._MODEL_NO_JSON_MODE` / `_MODEL_NO_TEMP_ZERO` (dòng 3881-3882) thêm model khi lần gọi OpenRouter hỏng — kể cả nhánh «Unknown 400 → try without json_mode» (dòng 4180-4183, mọi lỗi chưa phân loại) — **không chỗ nào xoá** ⇒ một lỗi thoáng qua tắt JSON của gpt-oss-120b tới lần khởi động lại; lỗi thêm lần nữa ⇒ gọi không nhiệt độ 0 (ra số ngẫu nhiên). Tiến trình hiện tại khởi động 08/12 18:52; nhật ký giữ từ 03/12 17:15: **0** dòng «Cached: … NO json_mode / NO temperature=0», **0** «Attempt 4/4».
- Nhật ký có ghi lời in của gpt_analyzer (09/12 16:30–17:45: 14 dòng «[API]»; «[KEY_MODE] gpt-oss-120b») ⇒ số 0 ở trên là «không xảy ra», không phải «không ghi được».

**(7) Tiền ba miền tới 09/12** (`chi_thi_1012/tien_ba_mien_1012.py` — bản chép V11329, cùng thước G6, chỉ đọc; ảnh `bieu_do_tien_ba_mien.png`):

| khung | bạch thủ /du-doan | lô 2 /du-doan | số khoá /choi |
|---|---|---|---|
| 7 ngày 03→09/12 | MN +19,4tr (z +2,04) · MT +9,2tr (+1,11) · **MB −9,4tr (−1,38)** | MN +19,2tr · MT +13,5tr · MB −9,1tr | MN +18,1tr (+2,10) · MT +13,5tr (+1,18) · MB −9,1tr (−0,92) |
| từ 25/11 | MN +1,8tr · MT +21,5tr (+1,78) · MB −10,4tr (−1,02) | MN −6,2tr · MT +18,5tr · MB −16,0tr (−1,10) | MN +4,1tr · MT +28,3tr (+1,69) · MB −8,4tr (−0,57) |
| 131 ngày 01/08→09/12 | MN −13,1tr (−0,14) · MT −21,6tr (−0,43) · **MB +19,1tr (+0,78)** | MN +3,2tr · MT −8,9tr · MB −15,6tr (−0,21) | MN −3,5tr (+0,07) · MT +51,4tr (+1,29) · MB −31,6tr (−0,68) |

- Cấu trúc vé: MB 27 giải/ngày ⇒ một số bạch thủ về ≥ 1 nháy **23,8%** số ngày (ngẫu nhiên), MN 43,3%, MT 35,3% ⇒ P(7 ngày liền trắng) MB **15,0%**, MN 1,9%. Chuỗi bạch thủ MB trắng tới 09/12: **9 ngày** — P(chuỗi ≥ 9 ngay lúc này | ngẫu nhiên) 8,7%.
- So chọn lọc: anh nhìn miền tệ nhất sau khi thấy số ⇒ P(ít nhất 1/3 miền tệ cỡ MB 7 ngày) 23% (bạch thủ) · 44% (lô 2 · /choi).
- Bảng MB từng ngày 20/11 → 09/12 (`gio_luu_va_o_sai_out.txt`): bạch thủ về 23/11 · 26/11 · 30/11, trắng 01→09/12; lô 2 về 02 · 03 · 04/12; /choi trắng 05→09/12 (từ 02/12 /choi = lô 2 /du-doan).
- Nguồn xổ không có quy luật khai thác được (V11212, 90 phép đăng ký trước) ⇒ sửa các lỗi trên là để hệ **chạy đúng thiết kế**, không phải hứa thắng nhiều hơn.

**(8) Lỗi tiềm ẩn ngoài production** (ghi để không ai dùng nhầm): `_v11180_lich_dai.doi_chieu()` và `_v11182_eod_official.ma_tran_official()` so tên lịch **thô** («Bà Rịa - Vũng Tàu») với tên DB («Vũng Tàu») ⇒ mọi thứ Ba MN sẽ «lệch». Không cron nào, không mô-đun production nào nạp hai công cụ này (grep 10/12) ⇒ không ảnh hưởng chạy thật. Phép C28 mới quy chuẩn tên trước khi so.

## 4. Hướng xử lý và vì sao chọn

- **Tên đài / lịch:** không đổi gì trong dữ liệu hay bảng ánh xạ (thực tế chưa đổi); thay vào đó **sửa và cài cảnh gác** — vì rủi ro nằm ở tương lai (dự thảo lịch MN mới có thể áp dụng), và bảng tên tỉnh mới (V11008) có thể **im lặng** quy tên tỉnh mới về đài cũ theo thứ (thử T2b: «Vĩnh Long» thứ Ba ⇒ Bến Tre). C28 vẫn bắt được khi **tập đài trong ngày** khác lịch (T1 · T2 · T3 · T6 đều LECH).
- **Đặt C28 trong bộ tự kiểm 18:05 thay vì thêm dòng cron mới:** bộ tự kiểm đã chạy mỗi ngày, ghi bảng, hiện ở `/monitoring`; thêm phép vào đó không cần khởi động lại dịch vụ, không thêm job mới để canh.
- **Không sửa 6 ô dữ liệu sai, không sửa bộ cào:** sửa kết quả xổ chính thức cần anh duyệt (FU-539a); sửa bộ cào đụng đường nạp kết quả của cả ba miền ⇒ trình anh (539c).
- **Hai lỗi tiềm ẩn phía AI:** chưa gây hại, sửa thì đổi cách gọi model (roster) ⇒ trình anh (FU-542), cài sau 18:45 nếu anh duyệt.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| `_v20261210_soat_ten_lich_dai.py` (mới) | — | hàm `soat()`: tên ngoài 41 đài + tập đài lệch lịch theo thứ (lịch đã quy chuẩn tên), 14 ngày | V11335 · sha 74e5d6529feb6d88 | `thu_c28.py` 8/8 |
| `_v10900_consistency_guard.py` | 27 phép (sha e4b3949c666fc349) | **28 phép** — thêm C28_ten_lich_dai ngay sau C27, đọc DB `mode=ro` | V11335 · sha c52e1ed4ece2b01d | `thu_c28.py` C28 8/8 · máy chủ: 28 phép, C28 OK |
| `_v11006_ten_dai.py --canh-gac` | so tên 30 ngày với tập «đài sống» 400 ngày (không thể nổ) | dùng `soat()` mới; in `TEN_LA` + `LICH_LECH`; thoát 1 khi lệch | V11335 · sha 3f4f9aca1c27e896 | máy chủ: `TEN_DAI=DAT … TEN_LA=0 LICH_LECH=0` |
| cài lên máy chủ | — | `cai_fu292.py --cai` 10:14 · không khởi động lại (PID 3141846 giữ nguyên) · 4 bảng khoá giữ nguyên | phiếu `phieu_cai_fu292.md` | `CAI_FU292=DAT` |
| số phép ở 6 mặt quản trị | «27 phép» (CLAUDE.md §55 · .cursorrules · .Antigravityrules.md · .AGENT.md · playbook) | «28 phép» + chú thích C28 · AGENTS.md / GEMINI.md sinh lại | V11335 | `cap_nhat_so_phep_28.py` 6 đoạn · `_v10925_rule_sync_check` «SÁU MẶT ĐỒNG BỘ» |
| sổ tay F05 dòng 11 | «Lỗi TRANSIENT … tự hết theo thời gian.» | thêm ghi chú: mã hiện KHÔNG tự hết (FU-542) — nhả bằng `giai_phong` | V11335 | đọc lại |
| phép đo (chỉ đọc) | — | `soat_dai_thu_giai.py` · `doi_chieu_nguon_ket_qua.py` · `xskt_2109_la_2007.py` · `gio_luu_va_o_sai.py` · `kiem_cach_ly_va_co_api.py` · `tien_ba_mien_1012.py` · `bieu_do_tien_1012.py` | V11335 | đầu ra `_out.txt` từng phép |

## 6. Cổng kiểm

- **Phiếu cài 6 mục** (`chi_thi_1012/phieu_cai_fu292.md` — PRJ-INSTALL-CHECKLIST-001): quyền (không route mới, kết quả chỉ ở API admin — khách 401) · giờ cấm (cài 10:14, ngoài 05:00–06:30 / 15:00–18:45 / phút :04–:06) · phép kiểm riêng (`thu_c28.py` THU_C28=DAT 8/8, bản cũ mù 2/2) · điểm dừng · gỡ về · kiểm sau cài trên **máy chủ** (sha 3 tệp · `--canh-gac` thật · `run_checks()` thật 28 phép).
- `cai_fu292.py` (kiểm trước): `KIEM_TRUOC_FU292=DAT` — bộ tự kiểm chạy thử bằng mã cũ 27 phép mọi phép OK. `--cai`: `CAI_FU292=DAT` — sau cài 28 phép, C28 OK, không phép cũ nào đổi trạng thái, PID không đổi, health 200, khách 401, 4 bảng khoá dòng cũ giữ nguyên.
- Phép thử đối chiếu nguồn (RM-15): ca 19/11 Bình Định bắt được.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10925` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép soát lịch lần đầu báo **101 thứ Ba MN «lệch»** — do em so tên lịch **thô** «Bà Rịa - Vũng Tàu» với tên DB «Vũng Tàu». Sửa: quy chuẩn tên trong lịch trước khi so; chạy lại ⇒ MN 0. Cùng chỗ đó em tìm ra lỗi tiềm ẩn ở `_v11180_lich_dai` (mục 3(8)).
- Bộ thử C28 lần đầu **trượt 3 ca** vì hàm tìm dòng lấy dòng SỚM nhất trong 30 ngày — rơi ngoài cửa sổ 14 ngày (lỗi bộ thử, không phải lỗi phép); ca «không báo nhầm» lúc đó cũng đạt vì cùng lý do ⇒ vô giá trị. Sửa: lấy dòng mới nhất. Lần hai ca «Vĩnh Long thay Bến Tre thứ Ba» trượt vì em đặt nhầm kỳ vọng — tên tỉnh mới đó được bảng V11008 giải về Bến Tre đúng thiết kế ⇒ giữ làm ca «không báo nhầm», thêm ca đổi thứ thật (An Giang sang thứ Ba).
- Nạp bản cũ `_v11006` từ tệp sao không đuôi `.py` phải dùng `SourceFileLoader`; bản cũ gọi `sys.stdout.reconfigure` khi nạp nên không bọc chuyển hướng in.
- Lỗi cú pháp f-string lồng nháy (Python máy dev < 3.12) ở script soát — sửa bằng chuỗi dựng trước.
- `cd` trong lệnh shell đổi thư mục làm việc giữa chừng — quay lại gốc kho.
- Kết quả đối chiếu nguồn 131 ngày **phần lớn trùng** hồ sơ FU-539 (đối chiếu 60 ngày ngày 08/12) — báo cáo này chỉ tính là MỚI: ô 02/09 Đà Nẵng · MB 131/131 · trang xskt 21/09 = 20/07 + bộ phân tích xskt không soát ngày.

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Tài liệu: `git revert` commit V11335 (số phép 28 → 27, ghi chú F05).
- Phép đo: chỉ đọc — không có gì để gỡ.

## 9. Theo dõi tiếp

- **FU-292** (`DEPLOYED_PENDING_LIVE_VERIFY`, hạn 11/12): lượt **18:05 tự nhiên 10/12** phải có hàng C28 OK, đủ 28 phép ⇒ `cai_fu292.py --sau-cai` (đã hẹn giờ 18:07) ⇒ đóng `CLOSED_PASS`.
- **FU-539** (`OWNER_DECISION_NEEDED`, hạn **hôm nay 10/12**) — anh chọn: «FU-539a duyệt sửa» (sửa tại chỗ 5 ô + ô mới 02/09 nếu anh đồng ý gộp; cài tối sau 18:45) · «FU-539b dựng» (đối soát D-1 chỉ cảnh báo) · **«FU-539c»** mới đề xuất: thêm phép soát ngày in trên trang cho hai bộ phân tích xskt (như minhngoc), sai ngày ⇒ bỏ nguồn đó ở lượt cào. Kèm dòng MB 01/01/2026 trống ĐB.
- **FU-542** (mới, `OWNER_DECISION_NEEDED`, hạn 13/12) — anh chọn: «FU-542 duyệt sửa» ⇒ (i) `_doc_cach_ly` chỉ tính mục còn hiệu lực (DETERMINISTIC hoặc TRANSIENT chưa quá `het_luc`) + thử chặn; (ii) cờ tắt JSON / nhiệt độ 0 chỉ bật khi lỗi đúng loại năng lực và có hạn; cài tối sau 18:45 với phiếu cài · hoặc «FU-542 để nguyên» (chấp nhận rủi ro, theo dõi bằng nhật ký).
- **FU-541** (hạn 13/12): 16:46 hôm nay dump prompt AI MT khớp băm (có khối MN(D) không — chỉ đọc, đã hẹn giờ) · dựng prompt MB 19/11 khớp băm · sau đó trình anh (a) giữ · (b) tắt phép cộng liên miền LSTM · (c) gắn nhãn /du-doan.
- **FU-524** (Q7): sau 18:45 hôm nay đo lượt 10/12 ⇒ đủ 5 ngày ⇒ trình anh.
- **Chờ anh từ trước:** FU-462 (dời ảnh chụp DB — em khuyến nghị «không dời») · FU-500 (ảnh trang Cài đặt) — quá hạn 09/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 10/12 ~09:45 «… đặt biệt có sự xác nhập tỉnh … việc đài , thứ, tên đài , tỉnh có sự thay đổi em cần xem kỹ … MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | DB: 41/41 đài cùng tên/thứ/miền; chỉ Huế thêm CN từ 26/10/2025 · MB kết quả khớp 2 nguồn 131/131 · cảnh gác cũ không thể nổ, nay C28 trên máy chủ (28 phép, OK) · bộ phân tích xskt không soát ngày (trang 21/09 = 20/07 90/90) · roster đọc cách ly không xét hạn ⇒ TRANSIENT không bao giờ hết · cờ năng lực gpt-oss sống suốt tiến trình | `evidence/soat_dai_thu_giai_out.txt` · `evidence/doi_chieu_nguon_ket_qua_out.txt` · `evidence/xskt_2109_la_2007_out.txt` · `evidence/thu_c28_out.txt` · `evidence/cai_fu292_cai_out.txt` · `evidence/kiem_cach_ly_va_co_api_out.txt` |
| `DOC_SAID` | sổ tay `docs/F05_HUONG_DAN_VAN_HANH.md` §1 bước 1: «Lỗi TRANSIENT (429 rate limit · 5xx · timeout) tự hết theo thời gian» — **LỆCH** `CODE_DID` (không tự hết) ⇒ đã ghi chú vào sổ tay, mã chờ FU-542 · FU-292 «chưa nối cron» (25/11) ⇒ nay C28 | `docs/F05_HUONG_DAN_VAN_HANH.md` · `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi V11335 — (1) sáp nhập tỉnh: lịch đài · tên đài · thứ · miền KHÔNG đổi tới 09/12/2026 (tin 26/10 · 26/11 · 01/12 · 09/12 + DB 4.602 dòng 41/41 đài; chỉ Huế thêm CN từ 26/10/2025); dự thảo lịch MN mới (15825/BTC-DCTC) chưa áp dụng; (2) FU-292 C28 đã CÀI 10/12 10:14 (DEPLOYED — chờ lượt 18:05 tự nhiên để RUNTIME_PROVEN), bộ tự kiểm nay 28 phép; (3) đối chiếu kết quả 131 ngày: MB 131/131 sạch; MN/MT 6 ô sai (5 FU-539 + ô mới 02/09 Đà Nẵng G4) — đề xuất 539c (bộ phân tích xskt không soát ngày; trang 21/09 = 20/07); (4) MB: hai lỗi tiềm ẩn phía AI (cách ly tạm thời không hết hạn · cờ JSON/nhiệt độ 0 suốt tiến trình) — chưa xảy ra từ 02/12, mở FU-542 chờ anh; chuỗi bạch thủ MB trắng 9 ngày trong dải may rủi (P 8,7%), 131 ngày bạch thủ MB +19,1tr. Sổ tay F05 đã ghi chú lệch mã. Mã đi trước tài liệu: không (tài liệu ghi cùng phiên).
