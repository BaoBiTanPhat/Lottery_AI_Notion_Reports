# Rà prompt AI chính thức theo từng nhóm: nguồn quyết định · câu cũ → mới · chỗ máy đọc · gỡ về (16/12/2026)

> **Soạn:** agent Claude Code, 16/12/2026 ~12:30 giờ VN, theo QD-105 mục (4). Owner chuyển chỉ thị TanPhatAI: *«Rà bảng prompt theo từng mục, giữ yêu
> cầu thuần ngữ cảnh và điều kiện có giá trị; làm rõ G5, không quy cho Owner khi thiếu nguồn. Phần có thể đổi hành vi trình riêng.»*
> **Tài liệu chỉ đọc.** Không sửa prompt, không sửa mã, không cài, không gọi AI. Mọi chữ «SAU» là đề xuất đã có ở bảng V11371. Sửa mục nào cũng cần
> **mã QD mới** (QD-101 đang giữ hiện trạng: *«Giữ như QD-094; đổi cách tính nhãn = đổi số + PRJ-PROMPT-COHERENCE ⇒ mã QD mới»*).
> **Đọc kèm:** `chi_thi_1512/prompt/BANG_TUNG_CAU_TRUOC_SAU_20261215.md` (V11371, 67 dòng; mã dòng A1-xx · A2-xx · B-xx · C-xx ở đây trỏ về bảng đó) và
> `chi_thi_1612/G5_TRUY_NGUYEN_20261216.md`. Nguồn câu trích: ba bản dump prompt thật 14/12 (`chi_thi_1512/prompt/prompt_day_du_M?_20261214.txt`). Phép
> soát chữ trích: `chi_thi_1612/kiem_ra_soat_prompt_1612.py`.
> Không mục nào nhằm nâng tỉ lệ trúng. Mục tiêu đó đã đóng (QD-085 G1). Sửa chỉ để prompt **không tự bảo ngược nhau** (PRJ-PROMPT-COHERENCE-001).

## 1. Nguồn yêu cầu còn hiệu lực

Chỉ những dòng có mã QD là quyết định của anh. Dòng «chỉ thị anh chuyển» là chữ trong bài TanPhatAI mà anh dán; anh không tự gõ chữ đó.

| mã | ngày | lời anh (nguyên văn) | chạm prompt chỗ nào |
|---|---|---|---|
| **QD-067** | 16/08 · nhắc lại 21/08 | *«tom lai nen xem CHUYEN HOA THUAN NGU CANH CHO MODEL de model AI TU PHAN TICH THEO NANG LUC thay vi NHOI NHET vao nha em»* · 21/08: *«anh da yeu cau em len ke hoach chuyen doi cac thong so dang tiem vao prompt thanh ngu canh kem cac dieu kien phu hop tuong thich mien thu biet bao nhieu lan khong ha?»* | hướng chung: dữ kiện là ngữ cảnh kèm điều kiện miền + thứ, không nhồi số đã lọc |
| **NOTION-D-28** | 27/08 | *«Signal trước, ranking sau; ML thuần số học, LLM thuần ngữ cảnh, hai nguồn tự sinh độc lập rồi mới so sánh/kết hợp»* (chép từ Notion vào sổ kho, QD-092) | như trên |
| **QD-037** | 06/08 | *«cái anh không thích nhất là gan , cold , hot nó chả tích sự gì»* | đã gỡ gan / nóng / lạnh; giữ một câu «GAN cao KHÔNG có nghĩa sắp ra» |
| **QD-094** | 03/12 14:52 | *«ok em làm đi em»* (cho bảng BỎ / GIỮ / THÊM) | **GIỮ:** dữ liệu nguồn D-1 + D · kết quả ngày trước · lịch sử đài hôm nay · ràng buộc miền · kỷ luật hình thức · hợp đồng đầu ra. **THÊM:** khối ĐIỀU KIỆN trung lập (miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b · «chưa có quy luật nào được kiểm chứng ngoài cửa sổ chọn») |
| **QD-101** | 14/12 18:40 | *«không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ»* | FU-531 đóng theo hiện trạng: giữ cách tính nhãn như nay; đổi ⇒ mã QD mới |
| **QD-085 G1** | 29/11 | (gói GỌN) | lượt AI thật để đối chứng cần mã QD; không chấm trúng / trượt |
| chỉ thị anh chuyển 15/12 | 15/12 | *«lập bảng TỪNG CÂU trước/sau và tác động; … TÁCH sửa mâu thuẫn khỏi thay đổi dữ kiện hoặc cách tính; chưa tự cài»* | cách trình, không phải nội dung prompt |
| chỉ thị anh chuyển 16/12 (QD-105 mục 4) | 16/12 11:29:46 | như đầu tệp | cách rà, không phải nội dung prompt |

**Không có lời anh** cho: chữ «CHỐT HẠ» trong câu quyết định · thang Strength 5 tiêu chí · ví dụ mẫu 64 / 46 · nhãn «theo thứ» của khối lịch sử · tập giải
nguồn (có G5). Các chữ này do mã các đời trước viết. Tệp này không quy chúng cho anh.

## 2. Rà theo nhóm (đợt 0 → 4)

| nhóm (bảng V11371) | nguồn yêu cầu | câu cũ → câu mới | đổi dữ liệu hay cách xử lý? | chỗ máy đọc bị chạm | gỡ về | thử trên bản chép | đổi hành vi? |
|---|---|---|---|---|---|---|---|
| **Đợt 0** · C-01 · C-12 bộ kiểm nhãn | không có lời anh riêng; lý do là lệch giữa các chặng đọc nhãn (bảng V11371 mục 2.2) | không đổi chữ prompt; thêm một hàm phân loại nhãn dùng chung + cờ `nhan_khong_hop_le` | **cách xử lý ở mã**: chỉ ca sai hoa thường / sai kiểu (chưa từng xảy ra 01/08 → 14/12: 0 / 2.007 dòng) | scheduler.py:4874 · prediction_guard.py:204 · :297 · :329-330 · :133-144 · main.py:10060 · :10148-10158 · gpt_analyzer.py:6777 · :6785 · main.py:4670 · :6206 · :9359 | trả các tệp mã đã giữ trước cài, khởi động lại, so PID | 24 ca thử + phát lại FINAL, 0 lượt AI | **có** ở ca hiếm (W1 / W2). Trình riêng |
| **Đợt 0** · C-02 ghi vết strength | không có lời anh riêng; chỉ thị chuyển 15/12 «tách điểm AI tự chấm với điểm sau điều chỉnh» | không đổi chữ prompt; thêm khoá `_strength_chuoi` vào `analysis_text` | **không đổi số**, chỉ ghi thêm | `analysis_text` là JSON; chỗ đọc như main.py:7544 dùng `json.loads` rồi lấy khoá. Thêm khoá mới không làm hỏng khoá cũ | như trên | phát lại một lượt: strength lưu mới = cũ | không đổi phiếu; vẫn là sửa mã ⇒ mã QD |
| **Đợt 1** · A-1 (33 dòng chữ) | PRJ-PROMPT-COHERENCE-001 (luật dự án) · QD-094 GIỮ «kỷ luật hình thức» · QD-067 / D-28 thuần ngữ cảnh | ví dụ A1-01: `- HIGH: chỉ khi có ≥2 loại evidence độc lập trong dữ kiện (ví dụ hai miền nguồn khác nhau cùng một cấu trúc)` → `- CAO: chỉ khi lập luận có ≥ 2 dấu hiệu KHÔNG cùng gốc …` (đủ 33 dòng ở bảng V11371 mục 1A) | **chỉ chữ**, không đổi dữ kiện, không đổi trường máy đọc | `confidence` · `action` · `main_reason` · `analysis.*`: chỉ soát không rỗng (gpt_analyzer.py:1426), ghi vết (:1652 · :1816), hiển thị (:6781). Không vào phiếu FINAL (main.py:9814) | trả `gpt_analyzer.py` đã giữ trước cài; dump lại khớp băm bản cũ | dump mới ba miền (0 lượt AI) rồi đối chứng cũ / mới 180 hoặc 360 lượt AI | **gián tiếp**: model đọc cả prompt nên vẫn có thể đổi số chọn. Trình riêng |
| **Đợt 1** · A1-07 trần confidence MB (T1 / T2 / T3) | QD-094 GIỮ «ràng buộc miền» | câu % (không model nào ghi %) → «tối đa TRUNG BÌNH» (T2) | chỉ chữ | như dòng trên | như trên | như trên | gián tiếp. Chạm điều anh GIỮ ⇒ anh chọn T1 / T2 / T3 |
| **Đợt 2** · A-2 nhãn `decision` · số phụ · ví dụ (16 dòng) | QD-094 GIỮ «hợp đồng đầu ra» (mẫu JSON có `"decision": "CHOT_HA"`) và «kỷ luật hình thức» (số phụ không là biến thể) · **QD-101: FU-531 giữ cách tính nhãn** | xem mục 3.1 và 3.3 | chữ, nhưng chạm **trường máy đọc**: nhãn và số phụ | nhãn: scheduler.py:4874 → guard → main.py:10060 (×1,5 / ×1,0); số phụ: một phiếu trong FINAL; cắt 3 → 2 số database.py:2463 | như đợt 1 | như đợt 1 + đếm nhãn ngoài từ vựng, số phụ biến thể, số trùng ví dụ; phát lại FINAL | **trực tiếp**: đổi phiếu FINAL. Dòng khoá nhãn N-i đổi phân bố nhãn claude (22/30 câu đang tự đặt nhãn) ⇒ **đụng hiện trạng QD-101 đã giữ** ⇒ cần mã QD nói rõ thay phần FU-531 |
| **Đợt 3** · B-01 giải nguồn trong khối ĐIỀU KIỆN | **QD-094 THÊM** «giải nguồn»: anh đã duyệt nhưng mã chưa in (`_khoi_dieu_kien_thuan` :951-979) | không có dòng → `- Giải nguồn trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 · G6 · G7 (tập do hệ thống chọn)` | **thêm một dòng dữ kiện** (nội dung đã có ở chỗ khác trong prompt) | không trường máy đọc nào | như đợt 1 | dump mới (0 lượt AI) + đối chứng | gián tiếp yếu. Là phần còn thiếu của QD-094, nhưng vẫn đổi prompt ⇒ mã QD cho lần cài |
| **Đợt 3** · B-03 · B-04 lịch sử đài hôm nay | QD-094 GIỮ «lịch sử đài hôm nay» · QD-067 «ngữ cảnh kèm điều kiện miền thứ» | xem mục 3.2 | L1: chỉ sửa nhãn · L3: **thêm khối dữ kiện** «cùng thứ» | không trường máy đọc nào | như đợt 1 | dump + đối chứng; đếm lời giải thích gọi khối «cùng thứ» là quy luật | L1 gián tiếp yếu · L3 đổi dữ kiện ⇒ trình riêng |
| **Đợt 3** · B-05 · B-06 kết quả ngày trước + trùng kỳ | QD-094 GIỮ «kết quả ngày trước». Mã hiện chỉ in 3 đài đầu (`last_results[:3]`), tức đang giữ **thiếu** điều anh GIỮ | in đủ đài + nhãn «cùng gốc với NGUỒN n, không phải bằng chứng thứ hai» | **đổi dữ kiện** (thêm đài bị cắt) | không trường máy đọc; nhưng tiêu chí Strength «Có mặt ở ĐB/G8 nguồn» có thể đổi điểm | như đợt 1 | đối chứng + strength AI tự chấm từng miền | gián tiếp mạnh ⇒ trình riêng |
| **Đợt 3** · B-02 đưa đủ giải | không có lời anh | — | — | — | — | — | em **không** khuyên (tiêu chí «độ dày đuôi» phồng 1,62% → 19,81%) |
| **Đợt 4** · C-03 … C-06 thang Strength | không có lời anh cho thang 5 tiêu chí (mã các đời trước) | chưa trình bản nháp | **đổi cách AI tính** strength; strength nhân thẳng vào phiếu (main.py:10146) | strength → hệ số động strength_calibrator.py → FINAL | như đợt 1 | bản nháp + thử hợp đồng trên mã thật trước | **trực tiếp** ⇒ trình riêng, sau cùng |

**Giữ yêu cầu thuần ngữ cảnh và điều kiện có giá trị.** Soát từng đề xuất xoá / thay với vế GIỮ và THÊM của QD-094:

- Không đề xuất nào xoá một khối dữ kiện anh GIỮ. L2 (chỉ giữ kỳ cùng thứ) bỏ mất kỳ gần khác thứ nên em không khuyên; L3 giữ cả hai.
- B-05 **trả lại** phần «kết quả ngày trước» mã đang cắt. B-01 làm nốt vế THÊM «giải nguồn».
- Câu cấm «chắc chắn / chốt hạ» (kỷ luật hình thức) **giữ nguyên** ở mọi phương án. Câu «GAN cao KHÔNG có nghĩa sắp ra» (QD-037) không đụng.
- A2-03 bỏ chữ «chọn có xác suất cao nhất». Lý do: khối ĐIỀU KIỆN anh duyệt ghi nền b như nhau cho mọi số, và «chưa có quy luật nào được kiểm chứng».
  Bỏ chữ này là làm prompt khớp vế THÊM, không xoá điều kiện nào.

## 3. Ba điểm bài TanPhatAI nêu: trước / sau từng câu

### 3.1 Câu «chốt hạ» vừa bị đòi vừa bị cấm

| | nguyên văn (dump MN 14/12, dòng) |
|---|---|
| câu đòi | MN51 `- Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng` · MN52 `- Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm` · MN68 `→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH` |
| câu cấm | MN240 `  • KHÔNG "chắc chắn"/"chốt hạ" — DỰ ĐOÁN chưa verify` |
| nguồn | câu cấm nằm trong «kỷ luật hình thức» QD-094 GIỮ. Chữ «CHỐT HẠ» trong câu đòi **không có lời anh**; nó đi cùng nhãn máy `CHOT_HA` của mẫu JSON («hợp đồng đầu ra», QD-094 GIỮ) |
| đề xuất (A2-01 · A2-02 · A2-04 · A2-06 · A2-07) | đổi «CHỐT HẠ» trong lời văn thành «CHỌN»; **giữ** câu cấm; giữ nhãn máy `CHOT_HA` trong mẫu JSON; thêm một dòng nói nhãn máy chỉ là mã «đã chọn số» (N-i) |
| chỗ máy đọc | nhãn: scheduler.py:4874 → prediction_guard.py → main.py:10060 (×1,5 khi `CHOT_HA`, ×1,0 nhãn khác) |
| đổi hành vi | **có, trực tiếp**. Bỏ chữ «CHỐT HẠ 1 SỐ» có thể làm model thôi tự đặt nhãn `CHOT_1_SO` ⇒ phiếu claude đổi hệ số. Đổi chữ mà không có dòng N-i còn có thể đẻ nhãn mới kiểu `CHON_1_SO`. Đụng hiện trạng QD-101 đã giữ (FU-531) |
| gỡ về | trả `gpt_analyzer.py` đã giữ trước cài; dump lại khớp băm bản cũ |

### 3.2 Nhãn lịch sử ghi «theo thứ» nhưng cách lấy không lọc thứ

| | nguyên văn |
|---|---|
| câu nhãn | MN205 `🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Thứ Hai):` · MN230 `4. **FOCUS VÀO THỨ**: Thứ Hai — xem lịch sử các đài xổ hôm nay` |
| dữ kiện thật | MN212 `  📋 TP. HCM (3 kỳ gần nhất):` rồi ba kỳ 12/12 (Thứ Bảy) · 07/12 (Thứ Hai) · 05/12 (Thứ Bảy). Truy vấn :3110-3115 `ORDER BY date DESC LIMIT 3`, **không** lọc thứ |
| nguồn | QD-094 GIỮ «lịch sử đài hôm nay» (giữ khối, không nói cách lấy) · QD-067 «ngữ cảnh kèm điều kiện miền thứ». Chữ «theo thứ» / «FOCUS VÀO THỨ» **không có lời anh** |
| phương án | **L1** chỉ sửa nhãn cho đúng «3 kỳ gần nhất, mọi thứ» (chữ thuần) · **L2** chỉ lấy kỳ cùng thứ (bỏ mất kỳ gần khác thứ) · **L3** (em nghiêng) hai khối «mọi thứ» + «cùng thứ», ghi thứ từng dòng, ghi rõ chưa kiểm chứng |
| chỗ máy đọc | không trường máy đọc nào; chỉ chữ model đọc |
| đổi hành vi | L1 gián tiếp yếu · L3 thêm dữ kiện ⇒ gián tiếp mạnh ⇒ trình riêng |
| gỡ về | như 3.1 |

### 3.3 Ví dụ mẫu dạy số phụ là số đảo, trái luật «không biến thể»

| | nguyên văn (dump MN 14/12) |
|---|---|
| luật | MN246 `- SỐ PHỤ không được là BIẾN THỂ của số chính — đảo vị trí (34→43) hoặc ±1 một chữ số (34→35/33/44/24). …` |
| ví dụ trái luật | MN68 `→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH`: 46 là số đảo của 64; «ảnh đối» chính là quan hệ đảo, không phải lý do riêng · MN74 `→ CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)`: ngụ ý có «evidence độc lập» thì giữ được số đảo |
| nguồn | luật nằm trong «kỷ luật hình thức» QD-094 GIỮ. Ví dụ mẫu **không có lời anh** |
| đo được | 05 → 14/12, 90 câu: số phụ là biến thể của số chính gemini 7 / 23 · gpt-oss 2 / 23 · claude 0 / 3 (bảng V11371 mục 1B) |
| đề xuất (A2-06 · A2-07) | ví dụ 1 đổi số phụ thành 29 (lý do riêng ở nguồn khác), ghi «46 bỏ: là đảo của 64 — biến thể»; ví dụ 2 ghi «74 bỏ: là đảo của 47 — biến thể, không có lý do riêng» |
| chỗ máy đọc | số phụ là một phiếu trong FINAL |
| đổi hành vi | **có, trực tiếp** (số phụ) ⇒ trình riêng, cùng đợt 2 |
| gỡ về | như 3.1 |

## 4. G5

Hồ sơ riêng: `chi_thi_1612/G5_TRUY_NGUYEN_20261216.md`. Tóm lại:

- Hệ **hiện CÓ gửi** G5 của đài MN / MT. Bản dump 14/12: dòng «G5» MN 6 · MT 9 · MB 11; các dòng ở prompt MB là đài nguồn MN / MT.
- Ba tài liệu ghi ngược nhau, không tài liệu nào có nguyên văn anh. Không quy chuyện chọn G5 cho anh.
- B-01 ở trên ghi đúng tập giải đang gửi (có G5), **không** thêm hay bớt G5.
- Bỏ G5 là sửa dữ kiện prompt ⇒ cần mã QD. Giữ G5 thì chỉ cần sửa chú thích / tài liệu cho khớp mã.

## 5. Phần có thể đổi hành vi — trình riêng, mỗi đợt một mã QD

| đợt | đổi gì | vì sao phải trình riêng | em khuyên |
|---|---|---|---|
| 0 | bộ kiểm nhãn + ghi vết strength | đổi hệ số ở ca nhãn sai kiểu (W1 / W2); sửa mã | W1, làm trước mọi đợt chữ |
| 1 | 33 câu chữ | model đọc cả prompt nên vẫn có thể đổi số | làm sau đợt 0; T2 cho trần MB |
| 2 | nhãn + số phụ + ví dụ | đổi phiếu FINAL trực tiếp; đụng hiện trạng QD-101 (FU-531) | N-i; mã QD phải nói rõ thay phần FU-531 |
| 3 | dữ kiện: giải nguồn · lịch sử đài · kết quả ngày trước | đổi thứ model đọc | B-01 · L3 · B-05 · B-06; không B-02 |
| 4 | thang Strength | đổi cách AI tính điểm, nhân thẳng vào phiếu | chưa trình; bản nháp trước |

Mỗi lần đối chứng gọi AI thật cần mã QD (QD-085 G1): tối thiểu 180, em khuyên 360 lượt mỗi đợt. Đối chứng chỉ để bắt hỏng lớn (JSON hỏng, nhãn lạ mới, số
trùng ví dụ), không để kết luận bản mới «tốt hơn» (RM-04).

**Trả lời gọn (giữ mẫu V11371):** «đợt 0 W1 · đợt 1 T2 · #15 B · N-i · A-2 gộp · L3 · đối chứng 360», hoặc «giữ nguyên», hoặc nêu mã từng phần. Thêm
«G5 giữ» / «G5 bỏ».

TanPhatAI cần làm: ghi vào trang điều khiển rằng prompt **không đổi gì** từ QD-094 tới nay; bảng nguồn mục 1 thay cho mọi câu «anh đã chọn …» không có
nguyên văn; theo dõi câu trả lời của anh theo mẫu ở mục 5.
