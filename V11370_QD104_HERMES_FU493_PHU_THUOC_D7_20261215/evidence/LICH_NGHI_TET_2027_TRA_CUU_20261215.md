# Lịch nghỉ Tết 2027 của xổ số ba miền — tra cứu web, đối chiếu DB máy chủ và mã (15/12/2026)

> Việc: tra cứu cho mục 4 «Lịch nghỉ» của `SOAT_FU539_BON_MUC_20261215.md` (đề xuất E2, hạn trước 04/02/2027). **Chỉ đọc**: không sửa mã, không
> sửa dữ liệu, không chạy phép đo DB mới. Số DB lấy nguyên từ `do_ngay_nghi_lich_su_out.txt` (đo trên DB máy chủ chế độ `mode=ro`, 15/12/2026 14:14).
> Tra web 15/12/2026 buổi tối.
>
> **Ba lớp nguồn, không trộn:**
> **[CHÍNH THỨC]** có văn bản/thông báo của cơ quan (Hội đồng XSKT, công ty XSKT, Bộ Tài chính) mà em đọc được hoặc báo chí dẫn số hiệu ·
> **[BÁO CHÍ]** báo/trang kết quả đưa tin, không dẫn số văn bản ·
> **[SUY ĐOÁN]** suy theo lệ các năm trước hoặc tự tính, chưa ai công bố.
> Thêm hai ký hiệu của dự án: **[máy chủ]** số đo DB máy chủ · **[mã]** đọc mã trong kho.

## Kết luận ngắn

| câu hỏi | trả lời | lớp |
|---|---|---|
| Mùng 1 Tết Đinh Mùi 2027 | **thứ Bảy 06/02/2027**. Tháng Chạp năm Bính Ngọ chỉ có 29 ngày ⇒ **không có 30 Tết**; 05/02/2027 là 29 Chạp (đêm giao thừa) | BÁO CHÍ (VTC News 26/11/2026), khớp phép tính lịch âm |
| Lịch nghỉ Tết 2027 của **MB** đã công bố chưa | **Chưa thấy** công bố nào, cả chính thức lẫn tin «dự kiến», tính tới 15/12/2026 | — |
| Lịch quay Tết 2027 của **MN** | **Chưa thấy** văn bản nào về lịch quay hay lịch nghỉ. Có văn bản về **vé Xuân** (Bộ Tài chính công văn 19626/BTC-ĐCTC ngày 04/12/2026, qua báo Thanh Niên): 88 kỳ trong 4 tuần 30/01 → 26/02/2027. Số 88 chỉ khớp nếu **mọi** ngày trong 4 tuần đó đều quay, kể cả 05–08/02 | CHÍNH THỨC (vé Xuân, đọc qua báo) + SUY ĐOÁN (suy ra lịch quay) |
| Lịch Tết 2027 của **MT** | **Chưa thấy** gì riêng cho 2027 | — |
| Thường công bố khi nào | Cả 2025 lẫn 2026, tin «**dự kiến** lịch nghỉ Tết XSMB» (dẫn «Hội đồng XSKT miền Bắc», **không có số văn bản**) đăng khoảng **30/11–01/12 năm trước**; báo lớn đưa tin vào **chính ngày nghỉ**. Năm nay đến 15/12 vẫn chưa thấy ⇒ **chậm hơn hai năm trước ít nhất hai tuần** | BÁO CHÍ |
| Lịch nghỉ thật 2025 · 2026 | **MB**: nghỉ đúng 4 ngày, từ **ngày cuối tháng Chạp đến hết mùng 3** (2025: 28–31/01 · 2026: 16–19/02), quay lại mùng 4 lúc 18h15. **MN, MT: không nghỉ**, quay cả mùng 1–3 | BÁO CHÍ + [máy chủ] (khớp từng ngày) |
| MB 2027 dự kiến | nghỉ **05/02 (thứ Sáu, 29 Chạp) → 08/02 (thứ Hai, mùng 3)**, quay lại **09/02/2027 (thứ Ba, mùng 4)**. MN/MT quay đủ | **SUY ĐOÁN** theo lệ 7/7 năm — **không phải lịch chính thức** |
| Lịch trong mã `MB_LOTTERY_HOLIDAYS` | 2025–2026: **10 ngày ghi nghỉ mà MB vẫn xổ** (khớp số đo). 2027: lệch lệ ở **5 ngày** (09/02 · 10/02 · 30/04 · 01/05 · 02/09) | [mã] + [máy chủ] + SUY ĐOÁN |

## 1. Tết 2027 rơi vào ngày nào

- **[BÁO CHÍ]** VTC News, đăng 08:00 26/11/2026: *«Ngày mùng 1 tháng Giêng năm Đinh Mùi rơi vào thứ Bảy, ngày 6/2/2027 dương lịch»*. Bài cũng ghi tháng Chạp năm
  Bính Ngọ chỉ có 29 ngày, nên đêm giao thừa là tối 05/02/2027.
- **[SUY ĐOÁN — em tự tính, khớp báo]** Ngày Sóc (giờ Việt Nam) rơi vào 08/01/2027 và 06/02/2027 ⇒ tháng Chạp kéo dài từ 08/01 đến 05/02, đúng 29 ngày.
- **Lịch nghỉ hành chính, KHÔNG phải lịch xổ số:** xaydungchinhsach.chinhphu.vn đăng 08:01 15/12/2026, cán bộ công chức nghỉ *«từ ngày thứ Năm, ngày
  4/2/2027 đến hết thứ Tư, ngày 10/2/2027»*, tức từ 28 tháng Chạp tới mùng 5. Bài không nhắc tới xổ số. Lịch 2027 trong mã (`05/02 → 10/02`) có đuôi
  trùng đuôi lịch hành chính, và đó là đúng chỗ nó lệch lệ xổ số (xem mục 4).

## 2. Lịch nghỉ Tết 2027 đã công bố chưa — từng miền

### MB — chưa thấy

- Đã tìm bằng nhiều câu: «lịch nghỉ Tết xổ số 2027» · «xổ số miền Bắc nghỉ Tết Đinh Mùi 2027» · «Hội đồng xổ số kiến thiết miền Bắc Tết 2027 tạm ngừng quay
  số» · «XSMB nghỉ Tết 2027 từ 5/2 đến 8/2» · «"Đinh Mùi 2027" XSMB dự kiến lịch nghỉ tết» · «Xổ số kiến thiết Thủ đô thông báo tạm dừng mở thưởng Tết». Mọi
  kết quả 2027 đều là **lịch nghỉ hành chính/học sinh**; không có kết quả nào về lịch quay XSMB 2027.
- Trang `xskt.com.vn` đã đăng tin «dự kiến lịch nghỉ Tết» cho cả 2025 lẫn 2026 (mục 3). Mục tin XSMB của trang này, đọc ngày 15/12/2026: bài mới nhất là
  tin trúng thưởng kỳ 17/11, **không có bài nào về Tết 2027**. Thử địa chỉ đặt theo mẫu năm trước (`…/xsmb-du-kien-lich-nghi-tet-nguyen-dan-dinh-mui-2027`)
  thì trang chỉ trả về danh sách tin, không có bài nào như vậy.
- Không tìm được trang chính thức của Hội đồng XSKT miền Bắc hay Công ty XSKT Thủ đô có thông báo Tết, của **bất kỳ năm nào**. Tìm `xosothudo.com.vn` cũng
  không ra trang nào.

### MN — chưa thấy lịch quay Tết; có văn bản vé Xuân

- **[CHÍNH THỨC, đọc qua báo]** Thanh Niên, đăng 16:52 04/12/2026: Bộ Tài chính, *«Công văn số 19626/BTC-ĐCTC»* ngày 04/12, cho các công ty xổ số miền Nam phát
  hành thêm vé Tết. Đợt phát hành *«bắt đầu từ ngày 30.1.2027 (23 tháng chạp) đến ngày 26.2.2027 (21 tháng giêng âm lịch)»*, gồm 4 kỳ: 1 kỳ trước Tết và
  3 kỳ sau Tết. Bài **không** nói gì về việc quay hay nghỉ vào 29 Tết hoặc mùng 1–3.
- **[CHÍNH THỨC, đọc qua báo]** Thanh Niên, đăng 17:00 07/12/2026: cơ cấu giải theo *«Công văn số 46/CV-KVMN ngày 7.12»* của Ban Thường trực Hội đồng XSKT
  khu vực miền Nam. TP.HCM mở thưởng hai kỳ mỗi tuần nên có 8 kỳ vé Xuân, 20 công ty còn lại mỗi công ty 4 kỳ, **tổng 88 kỳ** trong 4 tuần. Bài cũng không
  nói ngày nghỉ.
- **[SUY ĐOÁN — phép tính trên số báo đưa]** MN có 22 kỳ mỗi tuần (thứ Hai–thứ Sáu và Chủ Nhật 3 đài, thứ Bảy 4 đài; khớp `EXPECTED_STATION_COUNT` ở
  `scheduler.py:116-126`). 22 × 4 tuần = **88**. Khoảng 30/01 → 26/02/2027 dài đúng 28 ngày và có chứa 05–08/02 ⇒ kế hoạch vé Xuân tính **đủ mọi kỳ**, kể cả các
  ngày Tết. Điều này khớp lệ «MN không nghỉ Tết», nhưng nó là phép suy từ kế hoạch phát hành, **không phải** một lịch quay đã công bố.
- Em không đọc được bản gốc hai công văn, chỉ biết qua bài báo.

### MT — chưa thấy

- Không tìm thấy tin nào riêng về MT cho 2027. Theo lệ (mục 3), MT không nghỉ Tết.

## 3. Thường công bố khi nào — Tết 2025 và Tết 2026

| | Tết Ất Tỵ 2025 | Tết Bính Ngọ 2026 |
|---|---|---|
| mùng 1 | thứ Tư 29/01/2025 | thứ Ba 17/02/2026 |
| tin «dự kiến» sớm nhất em thấy | `xskt.com.vn`, đăng **15:58 01/12/2024**: *«tạm ngừng quay số mở thưởng 4 ngày từ 29 tháng Chạp (ngày 28/01/2025) đến ngày mùng 3 Tết (ngày 31/01/2025)»*, *«quay thưởng trở lại lúc 18h15p ngày mùng 4 Tết (ngày 01/02/2025)»*. Áp dụng cho XSMB, Điện toán 123, Thần tài 4, Điện toán 6x36. Dẫn «Hội đồng XSKT Miền Bắc», **không có số thông báo**, tiêu đề ghi «Dự kiến» | `xskt.com.vn`, đăng **09:12 30/11/2025**: nghỉ 4 ngày *«từ 28 tháng Chạp (16/02/2026) đến hết mùng 3 Tết (19/02/2026)»*, quay lại mùng 4 (thứ Sáu 20/02/2026) lúc 18h15. Dẫn «Theo dự kiến của Hội đồng», **không có số thông báo** |
| tin ngay trong dịp Tết | Báo Quốc tế, đăng 01:12 28/01/2025: nghỉ 28/01 → 31/01/2025, kỳ đầu năm mới 18h15 thứ Bảy 01/02/2025; *«theo thông lệ hàng năm»*, không dẫn văn bản; XSMN và XSMT không nghỉ | quantrimang (14/02/2026): quay cuối 15/02 (28 Tết), nghỉ 16/02 (29 Tết) → 19/02 (mùng 3), MN/MT *«KHÔNG NGHỈ TẾT»*. Báo Quốc tế (01:12 17/02/2026): nghỉ 16/02 → 19/02, quay lại 18h15 20/02/2026; không dẫn văn bản. Gia đình & Xã hội (13:23 19/02/2026): MB *«Tạm ngưng quay thưởng (nghỉ tết) từ 29 âm lịch đến hết mùng 3 Tết»*, cùng ngày có kết quả 3 đài MT (Bình Định, Quảng Bình, Quảng Trị) và 3 đài MN (An Giang, Bình Thuận, Tây Ninh) |
| trang kết quả, đọc 15/12/2026 | minhngoc, trang MB ngày 29/01/2025: **không có bảng ngày 29/01**, bảng đầu tiên là 27/01/2025 (đúng kiểu «trang trả sai ngày» mà FU-539c đã chặn). Trang MN 29/01/2025 có bảng thật: Đồng Nai 903805 · Cần Thơ 703996 · Sóc Trăng 525395 (ký hiệu vé 1K5 / K5T1). Trang MT 29/01/2025 có bảng: Đà Nẵng 687352 · Khánh Hòa 499562 | minhngoc, trang MN 17/02/2026 (mùng 1) có bảng: Bến Tre 078896 · Vũng Tàu 144726 · Bạc Liêu 749597. Trang MT 17/02/2026 có bảng: Đắk Lắk 294566 · Quảng Nam 770902 |
| MB nghỉ thật [máy chủ] | 28/01 → 31/01/2025 (4 ngày) | 16/02 → 19/02/2026 (4 ngày) |
| MN · MT [máy chủ] | không vắng ngày nào | không vắng ngày nào |

**Đọc bảng:**

- **Lớp CHÍNH THỨC trống ở cả hai năm.** Em không tìm được văn bản gốc (có số hiệu) nào về lịch nghỉ Tết của MB. Thứ gần nhất là tin «dự kiến» trên trang kết quả,
  dẫn tên Hội đồng XSKT miền Bắc mà không có số văn bản, cùng báo lớn đưa tin vào chính ngày nghỉ, ghi là theo «thông lệ».
- **Mốc thời gian:** tin dự kiến ra **khoảng 9–10 tuần trước Tết** (01/12/2024 cho Tết 29/01/2025 · 30/11/2025 cho Tết 17/02/2026). Tết 2027 sớm hơn Tết 2026
  11 ngày, nên theo mốc này tin đã phải có từ khoảng cuối tháng 11/2026. Đến 15/12/2026 vẫn chưa thấy.
- **Chỗ nguồn tự lệch:** bài `xskt.com.vn` năm 2026 gọi 16/02/2026 là «28 tháng Chạp». Nhưng tháng Chạp năm đó thiếu nên 16/02 là **29 Chạp** (quantrimang,
  Báo Quốc tế và Gia đình & Xã hội đều ghi 29 Tết). Ngày dương lịch thì mọi nguồn khớp nhau. Bài Báo Quốc tế 2026 cũng có lỗi gõ «19/2/2025».

## 4. Đối chiếu ba nguồn: báo chí × DB máy chủ × mã

### 4.1. Lịch nghỉ trong mã nằm ở đâu [mã]

| tệp:dòng | là gì | có quyết định gì không |
|---|---|---|
| `web/backend/scheduler.py:56-71` | chú thích đầu bảng: *«Xổ số VN có thể nghỉ … Giỗ Tổ … 30/4 + 1/5 … 2/9»* · *«⚠️ MN và MT chạy quanh năm, KHÔNG nghỉ Tết»* | vế MN/MT đúng; vế lễ 30/4 · 1/5 · 2/9 · Giỗ Tổ **sai theo DB** (MB vẫn xổ) |
| `web/backend/scheduler.py:72-105` | `MB_LOTTERY_HOLIDAYS` — 2025 (dòng 73–83), 2026 (84–95), 2027 (96–104) | chỉ để tham khảo |
| `web/backend/scheduler.py:134-149` | `is_lottery_holiday_advisory()` — chỉ MB, tra bảng trên | trả cờ; không chặn |
| `web/backend/scheduler.py:152-164` | `is_lottery_day()` — ghi nhật ký `[HOLIDAY_ADVISORY]`, **luôn trả True** (V20.3.25 «dự đoán luôn») | không chặn |
| `web/backend/scheduler.py:1029` | ghi `draw_availability_daily.holiday_advisory` | chỉ đo đạc — các ngày ghi sai trong bảng mã cũng thành cờ sai ở đây |
| `web/backend/_v20261215_canh_bao_cao.py:165` | câu `KHÔNG CÓ KẾT QUẢ — 0/{can} đài…` | **không** đọc lịch nghỉ: tìm `holiday` / `MB_LOTTERY` trong tệp ra 0 dòng (khớp mục 4 của bản soát) |
| `web/backend/verification_script.py:70-77` | chú thích liệt kê Tết 2020–2025 (*«2020: Jan 25-28 · 2021: Feb 10-16 · 2022: Jan 29-Feb 6 · 2023: Jan 20-26 · 2024: Feb 8-14 · 2025: Jan 28-31»*) | không phải logic (*«For now just log it»*). So với DB thì **5/6 năm sai**, chỉ 2025 đúng |
| `web/backend/_v10781_context_pack_v2.py:44-50`, dùng ở `:238-241` | `_VN_HOLIDAYS_2026`, chỉ có năm 2026. Ngày trong danh sách sẽ bị gắn nhãn *«Hôm nay là ngày nghỉ lễ VN (xổ số vẫn quay bình thường)»* vào context pack | với MB các ngày 16–19/02/2026 câu «xổ số vẫn quay bình thường» là **sai**; năm 2027 không có danh sách nên không gắn nhãn nào. **Em chưa kiểm** hàm này còn đang được serve hay không (RM-14) — chỉ ghi nhận, không kết luận |

Lệnh tìm em đã chạy (Grep trên `web/backend/*.py`, không phân biệt hoa thường): `MB_LOTTERY_HOLIDAYS|LOTTERY_HOLIDAYS|ngay_nghi|nghỉ Tết|nghi_tet|NGHI_TET|lunar|TET_20|HOLIDAY`
và `Tết|holiday|nghỉ xổ|nghi_xo|ngay_le|NGAY_LE`. Kết quả ra 6 tệp: `scheduler.py`, `scraper.py` (khớp nhầm: `ngay_le` nằm trong nhãn `NGAY_LECH` của
FU-539c, không phải lịch nghỉ — RM-09), `_v20261210_soat_ten_lich_dai.py` (chú thích dòng 17), `database.py:2165-2172` (lược đồ cột
`holiday_advisory`), `_v10781_context_pack_v2.py`, `verification_script.py`. **Không có** thư viện lịch âm nào trong `web/backend`: mọi ngày Tết đều gõ tay.

### 4.2. Từng năm: ngày cuối tháng Chạp · MB vắng trong DB · báo chí · mã

| năm | mùng 1 | ngày cuối tháng Chạp | MB vắng trong DB [máy chủ] | báo chí | `MB_LOTTERY_HOLIDAYS` [mã] | lệch mã ↔ thật |
|---|---|---|---|---|---|---|
| 2020 | 25/01 | 24/01 (30 Chạp) | 24/01 → 27/01 (4) | không tra | không có năm này | — |
| 2021 | 12/02 | 11/02 (30 Chạp) | 11/02 → 14/02 (4) | không tra | không có | — |
| 2022 | 01/02 | 31/01 (29 Chạp) | 31/01 → 03/02 (4) | không tra | không có | — |
| 2023 | 22/01 | 21/01 (30 Chạp) | 21/01 → 24/01 (4) | không tra | không có | — |
| 2024 | 10/02 | 09/02 (30 Chạp) | 09/02 → 12/02 (4) | chỉ thấy tiêu đề bài Báo Quốc tế «XSMB 10/2 — nghỉ Tết 2024», chưa mở bài | không có | — |
| 2025 | 29/01 | 28/01 (29 Chạp) | 28/01 → 31/01 (4) | 28/01 → 31/01, quay lại 01/02 | 28/01–02/02 (6) + 07/04 + 30/04 + 01/05 + 02/09 = **10** | **6 ngày sai**: 01/02 · 02/02 (mùng 4–5) · 07/04 (Giỗ Tổ) · 30/04 · 01/05 · 02/09 — DB có kết quả MB cả 6 ngày |
| 2026 | 17/02 | 16/02 (29 Chạp) | 16/02 → 19/02 (4) | 16/02 → 19/02, quay lại 20/02 | 16/02–19/02 (4) + 26/04 + 30/04 + 01/05 + 02/09 = **8** | **4 ngày sai**: 26/04 (Giỗ Tổ) · 30/04 · 01/05 · 02/09 — DB có kết quả MB cả 4 ngày |
| 2027 | 06/02 | 05/02 (29 Chạp) | (chưa tới) | **chưa có** | 05/02–10/02 (6) + 30/04 + 01/05 + 02/09 = **9** | **[SUY ĐOÁN]** 5 ngày lệch lệ: 09/02 · 10/02 (mùng 4–5) · 30/04 · 01/05 · 02/09 |

- Tổng số sai 2025–2026 = 6 + 4 = **10 ngày**, đúng con số `do_ngay_nghi_lich_su_out.txt` ghi (`2025-02-01 … 2026-09-02`).
- Phần Tết của mã: năm 2026 **đúng** (chú thích `scheduler.py:86` ghi «confirmed by user»). Năm 2025 **thừa đuôi mùng 4–5**. Năm 2027 **lặp lại đúng lỗi thừa đuôi
  của 2025** (chú thích `:97` ghi «29 Chạp → Mùng 4» nhưng 10/02/2027 thật ra là mùng 5).
- Cột «ngày cuối tháng Chạp» của 2020–2024: em **tự tính** theo ngày Sóc giờ Việt Nam [SUY ĐOÁN]; nó khớp ngày đầu đợt vắng trong DB ở cả 5 năm. Năm 2025, 2026 và
  2027 có báo chí xác nhận.
- **Lệ đo được, 7/7 năm** [máy chủ + báo chí 2025–2026]: MB nghỉ **4 ngày**, từ **ngày cuối tháng Chạp** (29 hoặc 30, tuỳ năm thiếu hay đủ) đến **hết mùng 3**,
  quay lại mùng 4. **MN, MT không vắng ngày Tết nào trong 7 năm.** Ngoài Tết, chỉ có đợt dịch (04/2020 cả ba miền; 07–08/2021 MN và MT).

## 5. MB 2027 — lịch dự kiến (SUY ĐOÁN, chưa phải lịch chính thức)

| ngày | thứ | âm lịch | MB (dự kiến) | MN · MT (dự kiến) |
|---|---|---|---|---|
| 04/02/2027 | Năm | 28 Chạp | **quay** (kỳ cuối năm Bính Ngọ) | quay |
| 05/02/2027 | Sáu | 29 Chạp (giao thừa) | **nghỉ** | quay |
| 06/02/2027 | Bảy | mùng 1 | **nghỉ** | quay |
| 07/02/2027 | Chủ Nhật | mùng 2 | **nghỉ** | quay |
| 08/02/2027 | Hai | mùng 3 | **nghỉ** | quay |
| 09/02/2027 | Ba | mùng 4 | **quay lại** (18h15, theo mốc 2025–2026) | quay |
| 10/02/2027 | Tư | mùng 5 | quay | quay |

- Căn cứ: chỉ có lệ 7/7 năm và tin «dự kiến» của hai năm 2025–2026. **Chưa có** nguồn nào công bố lịch 2027. Hội đồng hoàn toàn có thể đổi lệ (ví dụ nghỉ dài
  hơn vì lịch hành chính năm nay dài 7 ngày, 04–10/02) ⇒ **cấm ghi bảng này như lịch chính thức** ở bất kỳ tài liệu hay cảnh báo nào.
- **Hệ quả cho E2:** thiết kế đề xuất trong bản soát (đọc «danh sách nghỉ đã đo», ghi «NGHỈ TẾT **DỰ KIẾN**», nếu ngày đó lại có kết quả thì đọc như ngày
  thường) **không phụ thuộc** vào việc có công bố hay không. Nó vẫn đúng khi lệ giữ nguyên, và không giấu kết quả nếu MB vẫn xổ. Nếu Hội đồng công bố
  lịch **dài hơn** lệ (ví dụ thêm mùng 4), ngày đó sẽ bị báo «KHÔNG CÓ KẾT QUẢ» giả thêm một lần. Rủi ro đó nhỏ hơn rủi ro dùng thẳng bảng mã, vốn sẽ
  **giấu** cảnh báo thật vào 30/04 · 01/05 · 02/09.
- **Nên soát lại** tin Tết 2027 hai lần: đầu tháng 01/2027 (trước khi cài E2) và trong tuần 28/01 → 04/02/2027 (báo lớn thường đưa tin sát ngày). Nếu có tin
  khác lệ thì sửa danh sách cùng phiên, ghi nguồn và ngày đăng.

## 6. Cách tra và giới hạn

- Công cụ: tìm web (chế độ thường và mở rộng) + đọc trang. Đã mở trực tiếp: VTC News (26/11/2026) · xaydungchinhsach.chinhphu.vn (15/12/2026) · Thanh Niên
  (04/12 và 07/12/2026) · `xskt.com.vn` (bài 2025, bài 2026, mục tin XSMB, địa chỉ đoán cho 2027) · quantrimang (2026) · Báo Quốc tế (28/01/2025, 17/02/2026) ·
  Gia đình & Xã hội (19/02/2026) · minhngoc (MB/MN/MT 29/01/2025, MN/MT 17/02/2026) · xskthcm.com (thông báo tạm dừng — đó là đợt dịch 07/2021, không liên
  quan Tết) · VTC «XSMN 1/2/2025» (không có số liệu, bỏ).
- Không mở được: `thuvienphapluat.vn` (403, ba bài hỏi đáp về lịch nghỉ Tết xổ số 2025/2026) · `xosothantai.mobi` bài 2025 (404).
- Bộ tóm tắt kết quả tìm kiếm **một lần** tự đoán *«các đài xổ số thường không quay thưởng vào ngày Tết»* cho MN. Câu đó trái với cả DB máy chủ lẫn bảng kết
  quả minhngoc ngày mùng 1 Tết 2025 và 2026 ⇒ em **bỏ**, không dùng.
- Không chạy phép đo DB mới. Mọi số «[máy chủ]» lấy từ `do_ngay_nghi_lich_su_out.txt` (15/12/2026 14:14, `mode=ro`). Phép tra web chỉ dùng để đối chiếu,
  không thay số đo.
- Vietlott có lịch Tết riêng (dời kỳ, không chỉ nghỉ). Dự án không cào Vietlott nên em không đưa vào đây.

## Nguồn (URL, ngày đăng)

- VTC News — Tết Nguyên đán 2027 là ngày nào dương lịch (08:00 26/11/2026): http<đường dẫn máy dev>
- Xây dựng chính sách (Chính phủ) — Lịch nghỉ Tết dương lịch, Tết Nguyên đán, nghỉ lễ 2027 (08:01 15/12/2026): http<đường dẫn máy dev>
- Thanh Niên — Xổ số miền Nam phát hành thêm 1.760 tỉ đồng vé số Tết Đinh Mùi 2027 (16:52 04/12/2026): http<đường dẫn máy dev>
- Thanh Niên — Vé số Tết 2027 xổ số miền Nam, cứ 100 tờ có 1 tờ trúng giải tám (17:00 07/12/2026): http<đường dẫn máy dev>
- xskt.com.vn — XSMB: Dự kiến lịch nghỉ tết nguyên đán Ất Tỵ 2025 (15:58 01/12/2024): http<đường dẫn máy dev>
- xskt.com.vn — XSMB: Dự kiến lịch nghỉ tết nguyên đán Bính Ngọ 2026 (09:12 30/11/2025): http<đường dẫn máy dev>
- xskt.com.vn — mục tin XSMB (đọc 15/12/2026, không có bài Tết 2027): http<đường dẫn máy dev>
- Báo Quốc tế — XSMB 28/1: xổ số miền Bắc hôm nay nghỉ Tết 2025 (01:12 28/01/2025): http<đường dẫn máy dev>
- Báo Quốc tế — XSMB 17/2: xổ số miền Bắc hôm nay nghỉ Tết 2026 (01:12 17/02/2026): http<đường dẫn máy dev>
- Quản Trị Mạng — Lịch nghỉ Tết Xổ số miền Bắc, miền Trung, miền Nam và Vietlott năm 2026 (14/02/2026): http<đường dẫn máy dev>
- Gia đình & Xã hội — Kết quả xổ số thứ Năm 19/2/2026 (mùng 3 Tết) (13:23 19/02/2026): http<đường dẫn máy dev>
- minhngoc — MB 29/01/2025 (chỉ có bảng 27/01): http<đường dẫn máy dev>
- minhngoc — MN 29/01/2025: http<đường dẫn máy dev>
- minhngoc — MT 29/01/2025: http<đường dẫn máy dev>
- minhngoc — MN 17/02/2026: http<đường dẫn máy dev>
- minhngoc — MT 17/02/2026: http<đường dẫn máy dev>
- Báo Quốc tế — XSMB 10/2: nghỉ Tết 2024 (chỉ thấy tiêu đề trong kết quả tìm, chưa mở): http<đường dẫn máy dev>
