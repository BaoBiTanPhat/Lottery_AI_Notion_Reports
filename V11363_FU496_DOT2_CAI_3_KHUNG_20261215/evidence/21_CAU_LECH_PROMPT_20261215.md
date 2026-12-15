# 21 chỗ lệch trong prompt AI chính thức — vấn đề · nội dung đầy đủ · đề xuất xử lý (15/12/2026)

> Owner 15/12/2026 10:53:58: *«21 câu mâu thuẫn trong prompt gồm những vấn đề gi? và nội dung full là gì? đề xuất xử lý là gì làm 1 file .md riêng chỗ
> này để anh xem lại nha em.»*
> Tài liệu chỉ đọc — **không sửa prompt nào**. Mọi câu trích dưới đây lấy từ **prompt thật gửi 3 model ngày 14/12/2026** (dựng lại từ hàm đang phục vụ,
> băm khớp vết lượt chạy thật — mục 6). Phép kiểm chạy lại được: `python docs/phien_20261206/chi_thi_1512/prompt/kiem_21_cau_1412.py` →
> `kiem_21_cau_1412_out.txt` (`KIEM_21_CAU_1412=DAT`).
>
> **Cập nhật 15/12/2026 chiều — đã có bản phản biện `PHAN_BIEN_21_CAU_THEO_NHOM_20261215.md` (đọc bản đó trước khi chọn):** đề xuất mục 1 (M1 — đổi chữ «CHỐT HẠ» thành «CHỌN», giữ nhãn máy) và đề xuất số phụ 27 ở mục 3 (M3) **đã rút** — thử mã thật cho thấy nhãn model tự đặt đi qua guard không bị soát và tính ×1,0, còn «hai đài khác nguồn» vẫn là đếm nguồn. Cột «vào máy?» dưới đây chỉ có nghĩa «bộ đọc không đọc thẳng trường đó» — không phải «không ảnh hưởng AI». Bảng phương án mục 4 được thay bằng mục 5 của bản phản biện.

## 1. 21 chỗ này là gì

- **Prompt** là chữ hệ thống gửi cho 3 model AI (claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b) mỗi lượt dự đoán. Mỗi miền một bản; ba model cùng
  miền-ngày nhận **đúng một chuỗi**. Prompt có hai phần: phần **system** (vai trò · phương pháp · ví dụ · mẫu JSON — giống hệt nhau ở mọi miền, mọi ngày)
  và phần **user** (điều kiện ô · dữ liệu nguồn · yêu cầu · bộ luật 14 mục).
- **Tìm ra khi nào:** ngày 06/12 em đối chiếu prompt với yêu cầu «prompt thuần ngữ cảnh» của anh (A-10, 04/09/2026) — ma trận A-10
  (`fu525/MA_TRAN_A10.md`), có phản biện độc lập (V11297). Ngày 15/12 (V11360) kiểm lại trên **60 prompt thật 05 → 14/12**: các lệch **vẫn còn nguyên**,
  thêm 1 chỗ mới.
- **Cách đếm 21** (đếm lại cho tái lập được): bảng K13 của V11360 (`bao_cao/REPORT_V11360.md` §3.3) có **18 chỗ lệch chữ** + **1 chỗ mới** (hai mục
  cùng số «6»); cộng **2 lệch theo dữ liệu** V11360 nêu ở phần tóm tắt (lịch sử «theo thứ» có kỳ khác thứ · «KẾT QUẢ NGÀY TRƯỚC» cắt đài) = **21**.
  V11360 ghi «20 mục lệch A-10 vẫn còn» + 1 mới — con số 20 không đếm thẳng ra được từ bảng K13 (bảng có 18 dòng chữ); em đếm lại như trên, tổng vẫn 21.
- **Trạng thái quyết định — nói thẳng:** gói sửa prompt này (FU-531, nhóm A/D của Q12) **chưa từng được anh chọn từng mục**. Hàng 5 · 6 ở
  REPORT_V11341 là **đề xuất của em**, không phải câu anh trả lời. Ngày 14/12 ~18:40 anh duyệt **dọn sổ theo dõi** (QD-101, nguyên văn: *«không đề xuất để
  clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ»*); trong lượt dọn đó FU-531 được đóng **theo hiện trạng**
  với ghi chú *«Giữ như QD-094; đổi cách tính nhãn = đổi số + PRJ-PROMPT-COHERENCE ⇒ mã QD mới. Bảng từng mục A/D không lập.»* Ngày 15/12 ~10:28 anh
  nói các mã D1…D7 anh không nắm được — tài liệu này là **bảng từng mục bằng lời thường** lần đầu. Hiện trạng (không sửa gì) giữ tới khi anh quyết; sửa mục
  nào cũng cần **mã QD mới**.
- **Mục đích sửa (nếu sửa):** để prompt **không tự bảo ngược nhau** (luật dự án PRJ-PROMPT-COHERENCE-001: hai câu bảo ngược nhau thì model làm theo câu nào
  là ngẫu nhiên). **Không nhằm nâng tỉ lệ trúng** — kiểm nguồn 7 năm (QD-085 G1) cho thấy không phương pháp chọn số nào đổi được kỳ vọng.

**Cách đọc dòng trích:** `S51` = dòng 51 phần system (giống hệt ở cả ba miền) · `U110/131/142` = dòng phần user của MN/MT/MB. Prompt đầy đủ: mục 6.

## 2. Bảng tóm tắt

| # | mã | mức | vấn đề (một câu) | vào máy? | đề xuất (một câu) |
|---|---|---|---|---|---|
| 1 | M1 | CAO | «CHỐT HẠ» vừa bị **ra lệnh** (thang quyết định, ví dụ, yêu cầu 6) vừa bị **cấm** (nguyên tắc, mục 14) | **CÓ** — nhãn `decision` vào phiếu FINAL: CHOT_HA ×1,5 · SKIP ×0,7/×0,4 · nhãn khác ×1,0 | đổi chữ ra lệnh thành «CHỌN», giữ nhãn máy `CHOT_HA`, giữ câu cấm |
| 2 | M2 | CAO | thang Strength **cộng điểm** cho «nhiều đài» · «độ dày đuôi» · «nhịp liên tiếp» — ngược câu «KHÔNG có điểm thưởng» và «mỗi lượt xổ độc lập» | **CÓ** — strength đi vào FINAL (×strength/10) qua hiệu chỉnh + guard | thay bằng tự chấm chất lượng bằng chứng; đợt cài riêng, sau cùng |
| 3 | M3 | CAO | ví dụ mẫu lấy **46 (đảo của 64)** làm số phụ — đúng điều luật «số phụ không được là biến thể» cấm | gián tiếp (số phụ vào FINAL) | đổi số ví dụ phụ thành số không phải biến thể |
| 4 | M4 | TB | ba thang tin cậy khác nhau, và «evidence mạnh cho 1 số ⇒ CAO» ngược «CAO chỉ khi ≥ 2 loại bằng chứng» | không | một thang CAO / TRUNG BÌNH / THẤP |
| 5 | M5 | THẤP–TB | «xác suất trúng lô CAO NHẤT» trong khi prompt nói chưa có quy luật nào kiểm chứng (mọi số cùng nền) | không | «lập luận mạnh nhất từ dữ kiện» |
| 6 | M6 | THẤP | «phân tích pattern riêng của từng đài» không kèm câu rào «chỉ là giả thuyết» | không | thêm câu rào |
| 7 | M7 | TB | thứ tự «Width > Diversity > Recency > Caution» — Diversity, Recency không được định nghĩa ở đâu | không | «Độ rộng > Thận trọng» |
| 8 | M8 | THẤP | trỏ `numbers[0]` / `numbers[1]` / `main_numbers[1]` — mẫu JSON không có các trường này | không (bộ đọc lấy `main_number`) | trỏ đúng `prediction.main_number` / `secondary_number` |
| 9 | M9 | THẤP | «OUTPUT BẮT BUỘC … parser bỏ qua nếu thiếu» — tự mâu thuẫn | không | «OUTPUT NÊN CÓ» |
| 10 | M11 | THẤP | «BẮT BUỘC ghi reasoning TRƯỚC khi format output» ↔ câu cuối gửi từng hãng «chỉ trả về JSON» | không | ghi lý do vào trường sẵn có `main_reason` |
| 11 | M12 | THẤP | câu GAN «chỉ là thông tin tham khảo» — prompt không còn dữ liệu gan | không | **giữ nguyên** (câu anh giữ ở QD-037) |
| 12 | M13 | THẤP | «không chứa tỉ lệ thắng» trong khi có «trúng 60,0% so với nền 60,4%» và trần «52% / 60%» | không | sửa câu tự mô tả cho đúng, không bỏ câu anh đã duyệt |
| 13 | M16 | THẤP | «G8 từ TẤT CẢ đài nguồn» — miền Bắc không có G8 | không | «G8 của các đài MN/MT» |
| 14 | C1-47 | **SAI SỰ THẬT** | «Giải khác không đưa vào — giới hạn của dữ liệu» — DB có đủ giải; tập giải do mã chọn | không | sửa câu cho đúng sự thật, giữ tập giải |
| 15 | C1-ĐK | THIẾU | prompt nói khối ĐIỀU KIỆN có «giải nguồn» — khối thật không có | không | thêm dòng «Giải nguồn» — **việc anh đã duyệt ở QD-094 mà mã chưa làm** |
| 16 | C1-MB | nhiễu | luật riêng MB + công thức nguồn cả ba miền in cả trong prompt MN/MT | không | mỗi prompt chỉ in phần của miền mình |
| 17 | C2-331 | THẤP | «không được copy số mạnh phổ biến» — bộ số đó đã gỡ khỏi prompt | không | bỏ câu treo |
| 18 | C2-MB | **SAI SỐ** | (chỉ prompt MB) «dữ kiện mỏng hơn MN/MT 3-4 lần» — thật 1,3–2,7 lần | không | sửa số cho đúng |
| 19 | lịch sử | DỮ LIỆU | tiêu đề «lịch sử đài … Thứ Hai» + «FOCUS VÀO THỨ» nhưng lấy 3 kỳ gần nhất **không lọc thứ** (14/12: 6 kỳ khác thứ) | không | lọc đúng thứ |
| 20 | KQ ngày trước | DỮ LIỆU | khối «KẾT QUẢ NGÀY TRƯỚC» cắt còn 3 đài (Chủ Nhật MN mất TP. HCM) và lặp ĐB/G8 đã có ở nguồn | không | in đủ đài + ghi «cùng gốc với NGUỒN n» |
| 21 | MỚI-1 | THẤP | yêu cầu 6 trỏ «(mục 6)» trong khi prompt có **hai** mục số 6 | không | «(mục 6 phần phương pháp)» |

## 3. Từng mục — nguyên văn đầy đủ · vì sao · đề xuất

### 1 · M1 — «CHỐT HẠ» vừa bị ra lệnh vừa bị cấm (CAO)

**Nguyên văn — chỗ RA LỆNH:**
```
S51  - Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng
S52  - Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm
S68  → CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH
S74  → CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)
S113         "decision": "CHOT_HA",
U110/131/142  6. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6)
```
**Nguyên văn — chỗ CẤM:**
```
U118/139/150  • KHÔNG "chắc chắn"/"chốt hạ" — DỰ ĐOÁN chưa verify
U209/230/242  - KHÔNG dùng "chắc chắn", "chốt hạ", "tin cậy cao", "nên theo" cho dự đoán **chưa có kết quả**.
```
- **Vì sao ngược:** cùng một prompt bảo model «đưa ra CHỐT HẠ» và «không dùng chốt hạ». Mẫu JSON chỉ có **một** giá trị mẫu cho `decision` là `CHOT_HA`.
- **Ảnh hưởng — vào máy:** nhãn `decision` model trả về được đọc vào phiếu FINAL: `CHOT` / `CHOT_HA` ×1,5 · `SKIP` ×0,7 hoặc ×0,4 · nhãn khác ×1,0
  (`web/backend/main.py:10149-10158`); guard chỉ soát và có thể hạ xuống SKIP các nhãn CHOT_HA / CHOT (`prediction_guard.py:204` · `:297` · `:330`). Đổi chữ ra lệnh có thể đổi tỉ lệ nhãn ⇒ đổi trọng số phiếu AI; hướng
  đổi không đoán trước được, chỉ đo tiến.
- **Đề xuất (TRƯỚC → SAU):**
  - S51 → `- Strength ≥ 8: CHỌN 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng`
  - S52 → `- Strength 6-7.9: CHỌN 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm`
  - S68 → `→ CHỌN: 64 (chính), …` (số phụ xem mục 3) · S74 → `→ CHỌN: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)`
  - U110 → `6. Đưa ra lựa chọn rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6 phần phương pháp)`
  - **Giữ** nhãn máy `"decision": "CHOT_HA"` trong mẫu JSON và **giữ** hai câu cấm.
  - Dòng S51–S53 do mã **dựng từ ngưỡng trang Cài đặt** (6/8) — phải sửa đồng bộ các hằng chữ trong `gpt_analyzer.py` (`:738-739` · `:2010-2011` · hàm
    `_ap_nguong_strength` `:2016`); sửa lệch thì prompt tự quay về ngưỡng tĩnh 7/4.
- **Rủi ro:** đổi phân bố nhãn ⇒ đổi trọng số phiếu AI trong FINAL. Phải đo tỉ lệ nhãn trước/sau.
- **Ghi chép cũ về nhãn (FU-531, V11346 — em chưa đo lại trong phiên này):** claude 82 câu trả lời gồm `CHOT_HA` 27 · `SKIP` 21 · `CHOT_1_SO` 18 ·
  `DE_XUAT` 14 · `DU_DOAN` 2 — tức model đã tự đặt ra nhãn ngoài mẫu (mẫu JSON chỉ có một giá trị `CHOT_HA`); các nhãn ngoài mẫu đều tính ×1,0.
- **Quyết định cũ liên quan:** QD-094 GIỮ «không nói quá» (vế cấm — giữ) và «hợp đồng đầu ra» (nhãn `CHOT_HA` — giữ). FU-531 đóng 14/12 theo hiện trạng:
  giữ cách tính nhãn như nay — đề xuất ở đây **không** đổi cách tính nhãn.

### 2 · M2 — thang Strength cộng điểm thứ mà prompt nói «không cộng điểm» (CAO)

**Nguyên văn:**
```
S21  - BIÊN MẠNH = số lặp nhiều nhất
S28  ### 4. Thang STRENGTH (0-10) — tự chấm độ chắc của CHÍNH lập luận:
S29  - Trùng pha (nhiều đài báo cùng trục/biên): 0-2đ
S30  - Độ dày đuôi giải phụ (≥3 lần:2, 2 lần:1, ≤1:0): 0-2đ
S31  - Có mặt ở ĐB/G8 nguồn: 0-2đ
S32  - Nhịp chu kỳ (liên tiếp): 0-2đ
S33  - Ảnh đối XY/YX đều có dấu: 0-2đ
S36  - Kết quả ngày trước và lịch sử đài hôm nay là DỮ KIỆN bối cảnh. Mỗi lượt xổ độc lập — chưa có kiểm chứng ngoài cửa sổ chọn cho kiểu «tiếp tục» hay «đảo chiều»; dùng thì ghi rõ đó là giả thuyết.
S40  - Đếm "nguồn evidence" cho mỗi ứng viên chỉ để BẠN thấy độ dày bằng chứng — KHÔNG có điểm thưởng.
S42  - ⇒ Đừng cộng điểm cho số chỉ vì nó xuất hiện ở nhiều nguồn. Cân CHẤT LƯỢNG từng bằng chứng, không đếm SỐ LƯỢNG bằng chứng.
S110         "convergence_count": 4
U109/130/141  5. Tính điểm Strength chi tiết
U168/189/201  - Giải nhiều số (MB G7 4 số · G6 3 số · G2 2 số) cho nhiều đuôi hơn trong cùng một giải — tính điều này khi đếm độ dày.
```
(cùng họ: lý giải strength trong 3 ví dụ S67 · S73 · S79 và mẫu JSON `strength.breakdown` S104-108)
- **Vì sao ngược:** S29–S30 cộng tới 4 điểm cho «nhiều đài cùng báo» và «đuôi lặp dày» — đúng thứ S40–S42 nói «KHÔNG có điểm thưởng / đừng cộng điểm».
  S32 cộng điểm cho «nhịp liên tiếp» — ngược S36 «mỗi lượt xổ độc lập».
- **Ảnh hưởng — vào máy (lớn nhất trong 21 mục):** điểm strength model tự chấm đi qua hiệu chỉnh → guard → phiếu FINAL nhân strength/10. Hệ số hiệu chỉnh
  và ngưỡng guard 6/8 · trần MB 6 đang chỉnh trên **thang cũ** — đổi nghĩa thang thì các hệ số này lệch theo.
- **Đề xuất:** (a) thay 5 tiêu chí bằng tự chấm **chất lượng bằng chứng** — bản phác (phải trình riêng kèm đo trước khi cài):
  ```
  ### 4. Thang STRENGTH (0-10) — tự chấm CHẤT LƯỢNG bằng chứng của chính lập luận (không cộng điểm theo tần suất, theo số đài hay theo nhịp):
  - Độc lập: các dấu hiệu đến từ đài / giải / ngày khác nhau, không cùng gốc: 0-4đ
  - Đúng ô: dấu hiệu nằm trong dữ kiện của chính miền · thứ · đài hôm nay: 0-3đ
  - Đủ dữ kiện: không thiếu đài / giải nguồn cần cho lập luận: 0-3đ
  ```
  sửa đồng bộ S21 · ví dụ · mẫu JSON · U109 · U168. (b) giữ thang, ghi «quy ước tự chấm — chưa kiểm chứng» — **không gỡ được** hai câu bảo ngược nhau.
- **Rủi ro:** cao nhất — đổi phân bố strength ⇒ đổi trọng số mọi phiếu AI. Chỉ nên làm **đợt riêng, sau cùng**, sau khi các mục nhỏ đã chạy tự nhiên đủ ba
  miền; đo phân bố strength + nhãn trước/sau.
- **Quyết định cũ liên quan:** mẫu JSON `strength.breakdown` + `convergence_count` thuộc «hợp đồng đầu ra» QD-094 GIỮ — sửa là chạm khoản anh giữ.
  Ngưỡng 6/8 lấy từ trang Cài đặt (hàm `_ap_nguong_strength` chép vào prompt).

### 3 · M3 — ví dụ dạy số phụ là đảo của số chính (CAO)

**Nguyên văn:**
```
S64  ### Ví dụ 1 (lập luận rõ — Strength 8+):
S65  Dữ kiện: 3 đài MN đều có đuôi 46 và 64 (cụm 4-6); ĐB đuôi 46; G8 là 91 ⇒ cụm 4-6-9
S66  Pha: ĐẢO GƯƠNG (46↔64), trục=6, biên=4
S67  Strength: 8.5/10 (pha rõ + đuôi dày + ĐB hỗ trợ + ảnh đối)
S68  → CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH
S96          "main_number": "64",
S97          "secondary_number": "46",
U124/145/157  - SỐ PHỤ không được là BIẾN THỂ của số chính — đảo vị trí (34→43) hoặc ±1 một chữ số (34→35/33/44/24). Hai số biến thể của nhau thì cùng sai một lượt, không tạo thêm cửa. Không có evidence độc lập → chỉ chốt 1 số chính.
```
- **Vì sao ngược:** luật U124 cấm số phụ là «đảo vị trí» của số chính; ví dụ mẫu và JSON mẫu lại lấy 46 (đảo của 64) làm số phụ và gọi «ảnh đối» là
  «evidence độc lập». Ví dụ dạy bằng mẫu — mạnh hơn mệnh lệnh.
- **Ảnh hưởng:** có thể đổi cách model chọn số phụ; số phụ vào FINAL.
- **Đề xuất:** giữ cấu trúc ví dụ, chỉ đổi số phụ thành số **không** phải biến thể và có nguồn riêng:
  - S65 → `Dữ kiện: 3 đài MN đều có đuôi 46 và 64 (cụm 4-6); ĐB đuôi 64; G8 là 91 ⇒ cụm 4-6-9; riêng hai đài MT khác nhau cùng có đuôi 27`
  - S68 → `→ CHỌN: 64 (chính), 27 (phụ — evidence độc lập: hai đài MT khác nguồn) — TÍN HIỆU MẠNH`
  - S97 → `"secondary_number": "27",`
- **Rủi ro:** thấp. **Quyết định cũ:** «hợp đồng đầu ra» QD-094 GIỮ (giá trị mẫu — không đổi trường) · «kỷ luật hình thức» QD-094 GIỮ (sửa này cùng chiều).

### 4 · M4 — ba thang tin cậy khác nhau (TB)

**Nguyên văn:**
```
S116         "confidence": "CAO / TRUNG BÌNH / THẤP",
U141/162/174  ### 4. KỶ LUẬT CONFIDENCE
U142/163/175  - HIGH: chỉ khi có ≥2 loại evidence độc lập trong dữ kiện (ví dụ hai miền nguồn khác nhau cùng một cấu trúc)
U143          - MEDIUM: có evidence nhưng chưa đủ structural support
U144          - LOW: khi dữ kiện phân tán, không cụm rõ
U145/166/178  - MB: KHÔNG BAO GIỜ bắt đầu từ HIGH. Max khởi điểm = MEDIUM.
U182/203/215  - Nếu evidence mạnh chỉ cho 1 số → confidence = CAO. KHÔNG bịa thêm số 2
U212/233/245  - Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.
```
- **Vì sao ngược:** ba thang (CAO/TB/THẤP · HIGH/MEDIUM/LOW · phần trăm). U182 «evidence mạnh cho 1 số ⇒ CAO» ngược U142 «CAO chỉ khi ≥ 2 loại bằng chứng
  độc lập», và ngược câu cấm «tin cậy cao» (U209).
- **Ảnh hưởng:** `confidence` **không** vào bộ gộp FINAL hay guard — chỉ hiển thị / vết.
- **Đề xuất:** viết U142–U145 theo một thang: `- CAO: chỉ khi …` · `- TRUNG BÌNH: …` · `- THẤP: …` · `- MB: KHÔNG BAO GIỜ bắt đầu từ CAO. Tối đa khởi điểm =
  TRUNG BÌNH.`; U182 → `- Nếu evidence mạnh chỉ cho 1 số → chỉ ghi 1 số. KHÔNG bịa thêm số 2`; U212 → `- Trần confidence cho MB: tối đa TRUNG BÌNH. Không vượt.`
- **Rủi ro:** thấp. **Quyết định cũ:** QD-094 GIỮ «trần confidence» MB — đề xuất **giữ trần**, chỉ đổi cách ghi từ % sang nhãn (con số 52% / 60% gốc là
  trần thành tích nhóm model `CP-7.9` — loại dữ liệu QD-094 BỎ). Đổi cách ghi trần cần anh nói rõ.

### 5 · M5 — «xác suất trúng CAO NHẤT» (THẤP–TB)

**Nguyên văn:**
```
U179/200/212  MỤC TIÊU SỐ 1 = chọn 1 SỐ DUY NHẤT cho BẠCH THỦ có xác suất trúng lô CAO NHẤT.
S53           - Strength < 6: TÍN HIỆU YẾU — vẫn phải chốt 1 số (chọn có xác suất cao nhất) + ghi rõ rủi ro
U9            - Nền b của ô này ≈ 41,9% — xác suất một số 2 chữ số cho trước có mặt trong các đuôi lô hôm nay nếu mỗi đuôi ngẫu nhiên đều …   ← MT 30,4% · MB 23,8%
U10           - Trạng thái bằng chứng: CHƯA có quy luật nào được kiểm chứng ngoài cửa sổ chọn.
```
- **Vì sao ngược:** prompt nói mọi số có cùng nền b và chưa có quy luật nào kiểm chứng — vậy không có số nào «xác suất cao nhất».
- **Đề xuất:** U179 → `MỤC TIÊU SỐ 1 = chọn 1 SỐ DUY NHẤT cho BẠCH THỦ có lập luận mạnh nhất từ dữ kiện.` · S53 → `- Strength < 6: TÍN HIỆU YẾU — vẫn
  phải chọn 1 số (số có lập luận mạnh nhất) + ghi rõ rủi ro` (S53 do mã dựng cùng khuôn với mục 1 ⇒ sửa cùng đợt mục 1).
- **Rủi ro:** thấp; đổi mục tiêu nêu cho model có thể đổi cách chọn. **Quyết định cũ:** không chạm khoản GIỮ rõ ràng (nếu coi mục 12 bộ luật là «hợp đồng
  đầu ra» thì U179 chạm).

### 6 · M6 — «pattern riêng của từng đài» không có câu rào (THẤP)

**Nguyên văn:**
```
U107/128/139  3. **FOCUS SÂU VÀO ĐÀI**: Phân tích pattern riêng của từng đài xổ hôm nay (Cà Mau, TP. HCM, Đồng Tháp)
S10           - Chưa có quy luật nào được kiểm chứng ngoài cửa sổ chọn. Phương pháp dưới đây là công cụ lập luận có cấu trúc, không phải quy luật đã chứng minh — ghi đúng mức chắc chắn thật của mình.
```
- **Vì sao lệch:** yêu cầu 3 bảo tìm «pattern riêng» như thể có, trong khi S10 nói chưa có quy luật nào kiểm chứng. S36 cho phép giả thuyết miễn ghi rõ —
  yêu cầu 3 thiếu câu rào đó.
- **Đề xuất:** U107 → `3. **FOCUS SÂU VÀO ĐÀI**: Xem dữ kiện riêng của từng đài xổ hôm nay (Cà Mau, TP. HCM, Đồng Tháp) — mọi «pattern» ghi rõ là giả
  thuyết, chưa kiểm chứng`. **Rủi ro:** rất thấp. **Quyết định cũ:** không.

### 7 · M7 — «Diversity», «Recency» không được định nghĩa (TB)

**Nguyên văn:**
```
U156/177/189  ### 7. GIẢI QUYẾT MÂU THUẪN (Conflict Resolution)
U157/178/190  - Thứ tự áp dụng khi các kỷ luật xung nhau (cao→thấp): Width > Diversity > Recency > Caution
```
- **Vì sao lệch:** «Diversity» và «Recency» không có ở đâu trong prompt (mệnh lệnh treo). Theo đối chiếu Q12, hai chữ này từng trỏ «đa dạng model» và «chuỗi
  thua» — dữ liệu thành tích đã gỡ theo QD-094.
- **Đề xuất:** U157 → `- Thứ tự áp dụng khi các kỷ luật xung nhau (cao→thấp): Độ rộng (mục 2) > Thận trọng (mục 6)`. **Rủi ro:** thấp.

### 8 · M8 — trỏ các trường JSON không có (THẤP)

**Nguyên văn:**
```
U180/201/213  - numbers[0] = BẠCH THỦ — ĐÂY LÀ KPI BẮT BUỘC, primary output
U183/204/216  - Nếu xung đột giữa BT (numbers[0]) và secondary (numbers[1]) → BT THẮNG
U197/218/230  - `analysis.secondary_pick_rationale` (nếu main_numbers[1] tồn tại): giải thích vì sao số này
S96           "main_number": "64",
```
- **Vì sao lệch:** mẫu JSON dùng `prediction.main_number` / `secondary_number`; không có `numbers` hay `main_numbers`.
- **Ảnh hưởng:** không đổi số — bộ đọc chính thức lấy `prediction.main_number` / `secondary_number`.
- **Đề xuất:** thay `numbers[0]` → `prediction.main_number` · `numbers[1]` và `main_numbers[1]` → `prediction.secondary_number`.
- **Quyết định cũ:** thuộc «hợp đồng đầu ra» QD-094 GIỮ — chỉ sửa tên trường cho đúng mã, không đổi hợp đồng.

### 9 · M9 — «BẮT BUỘC» nhưng «parser bỏ qua nếu thiếu» (THẤP)

**Nguyên văn:**
```
U192/213/225  OUTPUT BẮT BUỘC (thêm vào JSON response — được parser bỏ qua nếu thiếu, nhưng nên có):
```
(kèm 3 trường `main_number_justification` · `near_miss_shortlist` · `secondary_pick_rationale` không có trong mẫu JSON)
- **Vì sao lệch:** tự mâu thuẫn trong một câu. Không model nào bị kiểm 3 trường này (`PHASE_FIRST_CONTRACT_MODELS = set()`, `gpt_analyzer.py:1236`).
- **Đề xuất:** U192 → `OUTPUT NÊN CÓ (thêm vào JSON response — parser bỏ qua nếu thiếu):`. **Rủi ro:** rất thấp.

### 10 · M11 — «ghi reasoning trước JSON» ↔ «chỉ trả về JSON» (THẤP)

**Nguyên văn:**
```
U185/206/218  - BẮT BUỘC ghi reasoning: "🎯 BT pick: XX — lý do: ..." TRƯỚC khi format output
```
Câu hệ thống nối thêm khi gửi từng hãng (ngoài phần băm):
```
claude-opus-4-6 · gemini-2.5-flash (cuối system):  QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.
gpt-oss-120b (cuối user):                          QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.
```
(`gpt_analyzer.py:3443` · `:3549` · `:4025`; gemini còn bật chế độ ép JSON)
- **Vì sao ngược:** một câu đòi viết chữ trước JSON, câu kia đòi chỉ JSON.
- **Đề xuất:** U185 → `- Ghi lý do chọn bạch thủ vào trường prediction.main_reason (dạng "🎯 BT pick: XX — lý do: ...")` — dùng trường sẵn có, không
  thêm trường mới (câu này chỉ nói chỗ ghi lý do, không tuyên bố bạch thủ có hiệu quả — PRJ-SELECTION-WINDOW). **Rủi ro:** thấp (trường sẵn có, bộ đọc không đổi). **Chưa rõ:** hiện model có viết «BT pick» trước JSON không — DB chỉ lưu JSON
  đã tách, không đo được.

### 11 · M12 — câu GAN (THẤP) — đề xuất GIỮ

**Nguyên văn:**
```
S37  - GAN cao KHÔNG có nghĩa "sắp ra" — chỉ là thông tin tham khảo
```
- **Vì sao lệch:** vế «chỉ là thông tin tham khảo» ngầm nói prompt có dữ liệu gan — nhưng khối gan đã gỡ (QD-037, 06/08).
- **Đề xuất: GIỮ NGUYÊN.** Câu này là dòng G3 được giữ khi thi hành QD-037. Nếu anh muốn sửa: `- GAN cao KHÔNG có nghĩa "sắp ra" (prompt không đưa dữ liệu
  gan)`.
- **Quyết định cũ:** QD-037 (06/08/2026, lời anh: *«… Và cái anh không thích nhất là gan , cold , hot nó chả tích sự gì? …»*); dòng «GIỮ G3» là kế
  hoạch em soạn khi thi hành, lời anh không nhắc câu này — **anh quyết**.

### 12 · M13 — «không chứa tỉ lệ thắng» nhưng có tỉ lệ (THẤP)

**Nguyên văn:**
```
S9            - Prompt không chứa thành tích của model nào, không chứa tỉ lệ thắng, không chứa số do hệ thống hay model khác chọn sẵn. Bạn tự phân tích, độc lập.
U12           · Luật đào đo tiến 3/6 → 29/11/2026: trúng 60,0% so với nền 60,4% — không hơn nền.
U115/136/147  Gói này chỉ còn nguyên tắc trình bày — không chứa thành tích model, tỉ lệ thắng hay số chọn sẵn.
U210/231/243  - KHÔNG tự khai tỉ lệ thắng — prompt không cung cấp số đó và bạn không có số đó.
U212/233/245  - Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.
```
- **Vì sao lệch:** U12 là một tỉ lệ trúng (của luật đào); U212 là trần gốc từ thành tích nhóm model. U115 còn nói gói «chỉ còn nguyên tắc trình bày» trong
  khi gói có luật chọn số (độ rộng · thu hẹp · bạch thủ).
- **Đề xuất (không bỏ câu anh đã duyệt):**
  - S9 → `- Prompt không chứa thành tích của model nào và không chứa số do hệ thống hay model khác chọn sẵn. Bạn tự phân tích, độc lập.`
  - U115 → `Gói này gồm nguyên tắc trình bày và luật chọn số (độ rộng · thu hẹp · bạch thủ) — không chứa thành tích model hay số chọn sẵn.`
  - U210 → `- KHÔNG tự khai tỉ lệ thắng của dự đoán này — bạn không có số đó.`
  - U212 → theo mục 4. **Giữ** U12.
- **Quyết định cũ:** U12 là câu trạng thái anh duyệt THÊM ở QD-094 — giữ.

### 13 · M16 — «G8 từ TẤT CẢ đài» (THẤP)

**Nguyên văn:**
```
S15  - Đuôi Giải ĐB và G8 từ TẤT CẢ đài nguồn
S47  … MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số). …
```
- **Vì sao lệch:** đài miền Bắc không có G8 — mà mọi prompt đều có nguồn MB.
- **Đề xuất:** S15 → `- Đuôi Giải ĐB của TẤT CẢ đài nguồn và G8 của các đài MN/MT (MB không có G8)`. **Rủi ro:** rất thấp.

### 14 · C1-47 — câu sai sự thật về tập giải (SAI SỰ THẬT)

**Nguyên văn:**
```
S47  - Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số). Giải khác không đưa vào — giới hạn của dữ liệu, không phải nhận định.
```
- **Vì sao sai:** DB có **đủ giải** (V11360: 201/201 lượt đài-ngày đủ giải). Tập 6 giải là do mã chọn (hằng `_GIAI_THUAN`, `gpt_analyzer.py:912`), không
  phải giới hạn dữ liệu — câu đang nói một lựa chọn chưa kiểm chứng là «giới hạn».
- **Đề xuất (b — khuyến nghị):** giữ tập giải, sửa câu cho đúng: `… Tập giải này do hệ thống chọn — chưa kiểm chứng là tốt hơn tập khác; các giải còn lại có
  kết quả nhưng không đưa vào.` · (a) đưa đủ giải: prompt dài thêm 1.171–2.305 ký tự và làm tiêu chí «độ dày đuôi» của Strength phồng (MN 06/12: 53 → 153 đuôi;
  khả năng một số cho trước đạt «≥ 3 lần» từ 1,62% lên 19,81%, giả định đuôi đều — số của `fu525/Q12_BAN4.md` D3) ⇒ chỉ nên đi cùng mục 2.
- **Quyết định cũ:** QD-094 GIỮ «dữ liệu nguồn» (không nói tập giải). G5 trong tập MN/MT có chú thích mã «Owner SSOT includes G5» — **chưa truy được lời
  anh** (gốc là trang Notion agent viết ~15/03, V11299).

### 15 · C1-ĐK — nói khối ĐIỀU KIỆN có «giải nguồn» nhưng không có (THIẾU)

**Nguyên văn:**
```
S8            - Prompt chỉ gồm DỮ KIỆN (kết quả xổ thật của các nguồn, kết quả ngày trước, lịch sử đài hôm nay) và ĐIỀU KIỆN (miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b).
U106/127/138  2. Đọc khối ĐIỀU KIỆN: miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b
```
Khối ĐIỀU KIỆN thật (MN 14/12, U5–U13) có miền · thứ · đài · số đuôi lô · hạn chốt · nguồn + độ trễ · nền b · trạng thái bằng chứng — **không có dòng giải
nguồn**.
- **Đề xuất:** thêm vào khối ĐIỀU KIỆN một dòng: `- Giải nguồn trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 · G6 · G7 (tập do hệ
  thống chọn — xem mục 7 phần phương pháp)`. Cài cùng việc cho cổng QD-094 soi đủ vế «giải nguồn» (bật cổng trước thì sổ báo QD-094 trôi).
- **Quyết định cũ:** **QD-094 THÊM** đã ghi rõ khối ĐIỀU KIỆN có «giải nguồn» — anh đã duyệt, mã chưa làm (lời anh ≠ mã). QD-101 hiện giữ nguyên trạng ⇒ cần
  anh xác nhận lại.

### 16 · C1-MB — luật riêng MB in cả trong prompt MN/MT (nhiễu)

**Nguyên văn (có trong cả ba prompt):**
```
U130/151/163  - MB: 1 đài/ngày (27 giải) — dữ kiện mỏng hơn MN/MT; LUÔN thận trọng, không bao giờ tự tin cao ở MB.
U145/166/178  - MB: KHÔNG BAO GIỜ bắt đầu từ HIGH. Max khởi điểm = MEDIUM.
U153/174/186  - MB mặc định mode thận trọng
U161-163 (MT 182-184 · MB 194-196)
              - MN ngày D = MT D-1 + MB D-1 + MN D-1
              - MT ngày D = MN D + MT D-1 + MB D-1 + MN D-1
              - MB ngày D = MN D + MT D + MT D-1 + MB D-1 + MN D-1
U212/233/245  - Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.
```
- **Vì sao lệch:** dòng có tiền tố «MB» nên không làm sai luật MN/MT — nhưng là chữ thừa; «nhóm no-token» không liên quan model AI.
- **Đề xuất:** mỗi prompt chỉ in công thức nguồn của chính miền; luật MB chỉ in ở prompt MB; bỏ vế «nhóm no-token».
- **Quyết định cũ:** «trần confidence» QD-094 GIỮ — vẫn giữ cho MB.

### 17 · C2-331 — mệnh lệnh trỏ bộ số đã gỡ (THẤP)

**Nguyên văn:**
```
U201/222/234  - Không được copy số mạnh phổ biến vào main mà không ghi justification.
```
- **Vì sao lệch:** khối «số mạnh / đồng thuận» đã gỡ khỏi prompt (QD-094 BỎ); câu còn lại có thể khiến model tự suy ra «số phổ biến».
- **Đề xuất:** bỏ câu. **Quyết định cũ:** nằm trong mục 13 bộ luật («hợp đồng đầu ra» QD-094 GIỮ) — chỉ bỏ câu treo.

### 18 · C2-MB — «mỏng hơn 3-4 lần» sai số (chỉ prompt MB)

**Nguyên văn:**
```
U154 (chỉ MB)  • MB = 1 đài/ngày → dữ kiện mỏng hơn MN/MT 3-4 lần; KHÔNG overclaim 'strong evidence' từ dữ liệu một đài
```
- **Vì sao sai:** theo số đuôi lô, ô MN 54–72 · ô MT 36–54 so với MB 27 ⇒ **2,0–2,7 lần** (MN) · **1,3–2,0 lần** (MT); ngày 14/12: MN 54 · MT 36 · MB 27.
  Còn dữ liệu NGUỒN của prompt MB lại **nhiều đài nhất** (14/12: MB 12 đài · MT 10 · MN 7).
- **Đề xuất:** U154 → `• MB = 1 đài/ngày, 27 đuôi lô (ô MN 54–72 · ô MT 36–54); KHÔNG overclaim 'strong evidence' từ dữ liệu một đài` (hoặc bỏ câu).
- **Rủi ro:** rất thấp — vẫn giữ lời nhắc thận trọng.

### 19 · Lịch sử «theo thứ» nhưng không lọc thứ (DỮ LIỆU)

**Nguyên văn:**
```
U83           🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Thứ Hai):
U90-93          📋 TP. HCM (3 kỳ gần nhất):
                  2026-12-12: ĐB 991111 → đuôi 11 · G8 07      ← Thứ Bảy
                  2026-12-07: ĐB 685104 → đuôi 04 · G8 03      ← Thứ Hai
                  2026-12-05: ĐB 067871 → đuôi 71 · G8 14      ← Thứ Bảy
U108/129/140  4. **FOCUS VÀO THỨ**: Thứ Hai — xem lịch sử các đài xổ hôm nay
```
- **Vì sao lệch:** tiêu đề và yêu cầu 4 nói «theo thứ», nhưng truy vấn lấy 3 kỳ gần nhất **không lọc thứ** (`gpt_analyzer.py:3114`, `LIMIT 3`). Ngày 14/12
  có **6 kỳ khác thứ**: MN TP. HCM 12/12 · 05/12 (Thứ Bảy) · MT Thừa Thiên Huế 13/12 · 06/12 (Chủ Nhật) · MB Hà Nội 10/12 · 03/12 (Thứ Năm). Cả đợt 05 →
  14/12: 26 kỳ khác thứ ở 11/20 ngày × miền (V11360). Chỉ xảy ra ở đài xổ hai buổi/tuần (TP. HCM · Đà Nẵng · Khánh Hòa · Thừa Thiên Huế · Hà Nội).
- **Đề xuất (a — khuyến nghị):** lọc đúng thứ; tiêu đề ghi `📋 TP. HCM (3 kỳ gần nhất cùng Thứ Hai — cửa sổ chưa kiểm chứng):` · (c) giữ thêm một khối riêng
  «kỳ gần nhất mọi thứ» có nhãn · (b) giữ dữ kiện, đổi tiêu đề, bỏ «FOCUS VÀO THỨ».
- **Ảnh hưởng:** đổi dữ kiện AI nhận ở 5 đài trên. **Quyết định cũ:** QD-094 GIỮ «lịch sử đài hôm nay» — (a) và (c) nằm trong phạm vi giữ.

### 20 · «KẾT QUẢ NGÀY TRƯỚC» cắt đài và lặp lại nguồn (DỮ LIỆU)

**Nguyên văn — prompt MN 13/12 (Chủ Nhật):**
```
U8    - Nguồn trong dữ liệu …: NGUỒN 1 MB(D-1) 2026-12-12 (1 đài) · NGUỒN 2 MT(D-1) 2026-12-12 (3 đài) · NGUỒN 3 MN(D-1) 2026-12-12 (4 đài)
      (khối NGUỒN 3 in đủ 4 đài: Bình Phước · Hậu Giang · Long An · TP. HCM)
      📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-12):
        Bình Phước: ĐB=03, G8=08
        Hậu Giang: ĐB=87, G8=58
        Long An: ĐB=55, G8=84                                  ← thiếu TP. HCM
```
và ở mọi prompt:
```
U139/160/172  - Hai dấu hiệu cùng gốc (cùng đài, cùng giải) là MỘT bằng chứng, không phải hai.
S31           - Có mặt ở ĐB/G8 nguồn: 0-2đ
```
- **Vì sao lệch:** mã chỉ lấy 3 đài đầu (`last_results[:3]`, `gpt_analyzer.py:2949`) ⇒ hôm trước có 4 đài (Thứ Bảy MN) thì mất một đài (2/2 Chủ Nhật MN
  06/12 · 13/12). Khối này còn **lặp lại** ĐB/G8 đã có trong khối NGUỒN — cùng một gốc xuất hiện hai lần, trái U139, trong khi Strength cộng điểm «có mặt ở
  ĐB/G8» (S31).
- **Đề xuất (a — khuyến nghị):** lấy đủ đài + ghi nhãn `📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-12) — cùng gốc với NGUỒN 3, không phải bằng chứng thứ hai:` (số NGUỒN
  lấy đúng theo miền) · (b) bỏ khối.
- **Quyết định cũ:** QD-094 GIỮ «kết quả ngày trước» ⇒ (b) cần anh đổi QD-094; (a) trong phạm vi giữ.

### 21 · MỚI-1 — hai mục cùng số «6» (THẤP)

**Nguyên văn:**
```
U110/131/142  6. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6)
S39           ### 6. HỘI TỤ NHIỀU NGUỒN (đã đo — không cộng điểm):
U152/173/185  ### 6. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG (Volatility Rules)
```
- **Vì sao lệch:** «(mục 6)» trỏ được hai chỗ; khối ĐIỀU KIỆN (U13) và bộ luật mục 3 đã ghi rõ «mục 6 phần phương pháp».
- **Đề xuất:** U110 → `… (mục 6 phần phương pháp)` (gộp với sửa mục 1). **Rủi ro:** không.

### Ngoài 21 mục (không đếm vì V11360 không dò riêng — nếu sửa thì nên xét cùng)

Nhãn «chưa có cửa sổ kiểm chứng» theo từng ô (A-10 câu 3) · câu hội tụ «26,5% so với nền 33,4%» thiếu cỡ mẫu và thước · «KỶ LUẬT HÌNH THỨC (đã đo riêng)»
không ghi số đo · mã cắt strength MB ≤ 6,0 trong khi prompt MB vẫn nói «Strength ≥ 8» · chữ «nguồn evidence» hai nghĩa · ba con số nền khác thước · chữ
«WIN» trong tiêu chí định dạng. Chi tiết: `fu525/MA_TRAN_A10.md` (M14 · M15) và `fu525/Q12_BAN4.md` (D5 · D6 · D7 · A12).

## 4. Phương án cho anh

| phương án | làm gì | cần gì |
|---|---|---|
| **(a) Giữ nguyên** (hiện trạng lúc đóng FU-531) | không sửa; 21 chỗ vẫn còn | không cần gì; prompt tiếp tục tự bảo ngược nhau |
| **(b) Chỉ sửa mức CAO + câu sai sự thật** | mục 1 · 3 · 14 · 18 (mục 2 cũng mức CAO nhưng ảnh hưởng lớn nhất ⇒ tách đợt riêng nếu chọn) | mã QD mới · phiếu cài 6 mục · cài sau 18:45, một lần khởi động lại · dump lại prompt từ hàm đang phục vụ, khớp băm lượt thật · đo tỉ lệ nhãn `decision` trước/sau |
| **(c) Sửa cả 21** (giữ mục 11) | 3 đợt: **đợt 1** chữ không vào máy — mục 3–10 · 12–21 (trừ 11) · **đợt 2** đầu vào máy — mục 1 (+ dòng S53 của mục 5) · **đợt 3** mục 2, sau khi đợt 1–2 chạy tự nhiên đủ ba miền | như (b), mỗi đợt một phiếu; đợt 2–3 đo nhãn + phân bố strength trước/sau; mấy ngày đầu ghi «chưa được phép kết luận» (~9 câu trả lời AI/ngày) |

Mọi phương án: **không** chấm trúng/trượt để đánh giá việc sửa (QD-085 G1); kỳ vọng tiền −2% không đổi. Sau mỗi đợt chạy lại phép K13
(`kiem_payload_1512.py`) để thấy mục nào chuyển «HẾT».

**Khuyến nghị của em: (c) theo 3 đợt, giữ mục 11.** Lý do:
- 17 mục của đợt 1 là câu treo, câu sai sự thật, chỗ trỏ sai — sửa không đổi dữ kiện và không vào máy trực tiếp; để nguyên thì vi phạm luật dự án
  PRJ-PROMPT-COHERENCE-001 mỗi ngày.
- Mục 15 là việc anh **đã duyệt** ở QD-094 mà mã chưa làm.
- Mục 1 và mục 2 đổi thứ đi vào phiếu FINAL — tách đợt để thấy riêng tác động từng thứ, không gộp.
- Mục 11 chạm QD-037 — giữ cho tới khi anh nói khác.

**Trả lời gọn mẫu:** «prompt c theo 3 đợt» · hoặc «prompt b» · hoặc «prompt a giữ» · hoặc nêu số mục muốn sửa (vd «sửa 1 3 14 15 18»).

## 5. Chỗ chưa rõ

- Model hiện có viết «🎯 BT pick» trước JSON không (mục 10) — DB chỉ lưu JSON đã tách; muốn biết phải lưu nguyên câu trả lời thô.
- Mục 2: bản phác thang mới chưa thử; tác động lên hệ số hiệu chỉnh và guard chỉ biết sau khi chạy thật — phải trình riêng kèm đo.
- Gốc chữ G5 trong tập giải MN/MT (mục 14): chưa truy được lời anh.

## 6. Nội dung đầy đủ — toàn văn prompt thật 14/12/2026

Mỗi tệp là **đúng chuỗi đã băm**: phần system + dòng `<<<USER>>>` + phần user. Băm sha256 của tệp = băm ghi trong vết lượt chạy thật
(`fu525/dump_khop_bam_2026-12-14_MN_MT_MB_out.txt` — 9/9 khớp; `gpt_analyzer.py` đang phục vụ = bản trong kho `86abf4e39358e95b`).

| miền | tệp | ký tự | băm (16 ký tự đầu) | vết lượt thật |
|---|---|---|---|---|
| MN | [prompt_day_du_MN_20261214.txt](prompt_day_du_MN_20261214.txt) | 14.849 | `2d69623c27e703c0` | 05:15 · khớp |
| MT | [prompt_day_du_MT_20261214.txt](prompt_day_du_MT_20261214.txt) | 15.203 | `4ece39e983ff0c80` | 16:41–16:42 · khớp |
| MB | [prompt_day_du_MB_20261214.txt](prompt_day_du_MB_20261214.txt) | 15.352 | `186958df884ab75b` | 17:30–17:31 · khớp |

Phần gửi thật = chuỗi trên + một câu cuối theo hãng (mục 10), không nằm trong băm. Phần system giống hệt nhau ở cả ba miền; phần bộ luật giống nhau, chỉ
prompt MB thêm một dòng (mục 18).
