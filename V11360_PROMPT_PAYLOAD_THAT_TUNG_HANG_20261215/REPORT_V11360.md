# REPORT V11360 — Prompt AI chính thức: kiểm nội dung THẬT gửi từng hãng (60 payload 05→14/12, chỉ đọc) — điều kiện và nguồn đúng; các lệch A-10 còn nguyên

**Ngày:** 15/12/2026 (03:45 → 04:2x) · **Tầng:** REPORT_PROVEN — đọc payload dựng lại từ hàm đang phục vụ (khớp băm trace production) + đọc mã + đọc DB
máy chủ chỉ đọc; **không cài, không đổi mã / số / prompt / roster / cấu hình** · **Căn cứ:** QD-102 (mục «kiểm nội dung prompt thật gửi từng hãng» —
được làm ngay, chỉ đọc) · QD-094 (prompt thuần ngữ cảnh: GIỮ / THÊM / BỎ) · QD-101 (FU-531 đóng: «giữ như QD-094») · ma trận A-10 ngày 06/12
(`docs/phien_20261206/fu525/MA_TRAN_A10.md`).

## 1. Tóm tắt

- **Payload thật, không phải nhãn:** dựng lại prompt của **60 lượt gọi chính thức** (20 ngày × miền × 3 model AI, 8 ngày 05 · 06 · 07 · 10 · 11 · 12 ·
  13 · 14/12) từ hàm đang phục vụ trên bản sao ở máy chủ; tính lại băm trên máy dev ⇒ **60/60 khớp** `runtime_prompt_sha256` + số ký tự trong trace
  production. Ba model cùng ngày × miền nhận **đúng một chuỗi** (20/20).
- **Phần nối thêm khi gửi (ngoài băm):** mỗi hãng chỉ nhận thêm **một câu đuôi cố định đòi trả JSON** — claude-opus-4-6 và gemini-2.5-flash 86 ký tự
  cuối phần system (`gpt_analyzer.py:3443` · `:3549`), gpt-oss-120b 72 ký tự cuối phần user (`:4025`); câu đuôi không chứa số, dữ kiện hay dấu xếp
  hạng. Nhánh sửa prompt theo hợp đồng pha **tắt** (`PHASE_FIRST_CONTRACT_MODELS = set()`, `:1236`); gemini-2.5-flash **không có** đường thay qua
  OpenRouter. ⇒ Nội dung gửi từng hãng xác định trọn: chuỗi đã băm (khớp trace) + câu đuôi (đọc từ mã); băm riêng «payload gửi thật» gồm cả câu đuôi
  ghi ở tệp kết quả.
- **Điều kiện đúng 20/20 ngày × miền:** miền · thứ · bộ đài (đối chiếu lịch chuẩn) · số đuôi lô + nền b (tính lại 1 − 0,99ⁿ) · nguồn + độ trễ (MN 3
  nguồn D-1 · MT + MN(D) · MB + MN(D) + MT(D)) · hạn chốt + giờ gọi trước hạn · không rò ngày đích.
- **Từng con số nguồn khớp DB:** **1.306 số** in trong khối dữ liệu nguồn khớp DB máy chủ đúng ngày · miền · đài · giải, **0 lệch**; đuôi in đúng 2 số
  cuối. Thời điểm: **62/62** dòng nguồn cùng ngày có trong DB **trước** giờ gọi (sát nhất 9 giây — 05/12 MB ← MT(D) Quảng Ngãi).
- **Lệch A-10 còn nguyên:** phần system giống hệt từng byte ở cả 60 payload và gói ngữ cảnh + bộ luật giống hệt 06/12 ⇒ **20 mục lệch A-10 vẫn CÒN**
  (vd «CHỐT HẠ» vừa bị ra lệnh vừa bị cấm; thang Strength cộng điểm độ dày ngược «không có điểm thưởng»; ví dụ dạy số phụ là đảo của số chính; câu
  «Giải khác không đưa vào — giới hạn của dữ liệu» sai sự thật vì DB có đủ giải ở 201/201 lượt đài-ngày) + **1 chỗ mới** (hai mục «### 6.»). Lệch theo
  dữ liệu: lịch sử «theo thứ» chứa **26 kỳ khác thứ** ở 11/20 ngày × miền; «KẾT QUẢ NGÀY TRƯỚC» **cắt TP. HCM** ở 2/2 Chủ Nhật MN (06/12 · 13/12).
- **Điều kiện có căn cứ còn đủ 14/14** (QD-094 GIỮ / THÊM) — không đề xuất bỏ điều kiện nào để prompt ngắn hơn.
- Gói sửa A-10 (Q12) đã đóng theo QD-101 «giữ như QD-094» ⇒ **không có mục theo dõi mở**; mọi sửa prompt cần mã QD mới (prompt đóng băng QD-084 /
  QD-094). Bản này **không sửa gì**.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Phần bài liên quan bản này (chữ TanPhatAI, mục D dòng 66–68 + khối chỉ thị dòng 89):

> … **có nhãn không đồng nghĩa toàn bộ nội dung gửi tới từng hãng đã đúng yêu cầu của anh**.
>
> Agent cần đối chiếu payload thật, kể cả phần hệ thống nối thêm khi gửi; kiểm điều kiện đúng miền, đài, nguồn, thời điểm và những chỗ chưa đủ bằng
> chứng. Không tự bỏ các điều kiện có giá trị chỉ để prompt ngắn hơn.
>
> **Prompt:** kiểm nội dung thực gửi từng hãng so với yêu cầu thuần ngữ cảnh, không lấy nhãn hoặc hash một phần làm bằng chứng toàn bộ prompt đạt.
> Giữ lại các điều kiện có căn cứ; chỗ chưa rõ báo riêng.

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này.

## 3. Đào bới / phát hiện

Script: `chi_thi_1512/prompt/kiem_payload_1512.py` → `kiem_payload_1512_out.txt` (dòng cuối `KIEM_PAYLOAD_1512=DAT`). Mỗi mục dưới đây là một phép
máy trong script.

### 3.1 Payload thật và phần nối thêm (K0 · K1 · K2 · K11 · K12)

| phép | kết quả |
|---|---|
| K0 băm tính lại = băm trace production | **60/60** (băm + số ký tự); hai bản mã: `ff0db2020a70cb0c` (05–07/12, 21 payload) · `86abf4e39358e95b` (10–14/12, 39 payload — bằng bản trong kho) |
| K1 ba model một chuỗi | 20/20 ngày × miền |
| K2 phần system | **1 bản** trên 60 payload (120 dòng); gói ngữ cảnh + bộ luật MN 102 · MT 102 · MB 103 dòng, **giống hệt 06/12** sau khi chuẩn hoá tên thứ. Mã đổi giữa hai bản (07–08/12: vết · nhật ký · chú thích · lưu thêm strength trước trần MB) không đụng phần dựng prompt |
| K11 câu đuôi | claude-opus-4-6: cuối system, 86 ký tự «QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.» (`:3443`, nhánh stream của Opus) · gemini-2.5-flash: cuối `system_instruction`, cùng câu 86 ký tự (`:3549`) · gpt-oss-120b: cuối user, 72 ký tự «QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.» (`:4025`) |
| K11 điều hướng + tham số | gpt-oss-120b ∈ `OPENROUTER_MODELS_SET`; hai model kia gọi thẳng Anthropic / Google. claude: stream, temperature 0 (lỗi temperature ⇒ thử lại temperature 1, cùng chữ), max_tokens 16384 · gemini: temperature 0, top_p 0,95, top_k 40, max_output_tokens 65536, `response_mime_type=application/json` · gpt-oss: lượt 1 `json_object` + temperature 0, max_tokens 24576, không cấu hình reasoning riêng; lượt sau chỉ bỏ tham số, không đổi chữ |
| K11 nhánh đổi chữ prompt | `PHASE_FIRST_CONTRACT_MODELS = set()` ⇒ nhánh sửa/bổ sung prompt theo hợp đồng pha không chạy; `GOOGLE_OPENROUTER_FALLBACK` chỉ có gemini-3.5-flash · gemini-3.6-flash ⇒ gemini-2.5-flash không bị thay hãng |
| K11 nhãn | `MODEL_DISTRIBUTION_POLICY` ghi `FULL_CONTEXT` cho cả ba — **chỉ là nhãn ghi vào vết** (dùng ở `:1892` · `:1993`), không điều khiển nội dung; nội dung kiểm bằng payload ở K0–K10 (đúng ý «có nhãn không đồng nghĩa nội dung») |
| K12 18 dấu khối QD-094 BỎ | 0 dấu ở 60 payload + câu đuôi |

Chú thích mã cũ «vân tay phủ trọn payload» đã sửa ở Q12 C3 (a) (cài 08/12, RL-111): nay ghi đúng «băm KHÔNG phủ câu đuôi … cũng không phủ tham số gọi
hãng». Bản này bù đúng phần đó: câu đuôi + tham số đọc từ mã, băm «payload gửi thật» theo từng hãng in ở mục K11 của tệp kết quả.

### 3.2 Điều kiện · nguồn · thời điểm (K3–K8 · KN · KT · K10) — 20 ngày × miền

| phép | kết quả |
|---|---|
| K3 miền · thứ · bộ đài hôm nay = lịch chuẩn | 20/20 |
| K4 số đuôi lô · nền b | 20/20 (27 · 36 · 54 · 72 đuôi ⇒ 23,8 · 30,4 · 41,9 · 51,5%) |
| K5 nguồn + độ trễ + ngày + số đài + tên đài từng khối nguồn | 20/20 |
| K6 hạn chốt in đúng + giờ gọi trước hạn | 20/20 (MN gọi ~05:15 · MT ~16:38–16:43 · MB ~17:30–17:34) |
| KN từng con số nguồn = DB | **1.306 số khớp, 0 lệch**; tập giải đưa vào MN/MT ĐB · G1 · G2 · G5 · G7 · G8, MB ĐB · G1 · G2 · G6 · G7; DB có đủ 18 / 27 giải ở **201/201** lượt đài-ngày nguồn |
| KT dòng nguồn cùng ngày có trong DB trước giờ gọi | **62/62**; sát nhất 9 giây (05/12 MB ← MT(D) Quảng Ngãi: DB 17:31:33, gọi 17:31:42). Băm dump về sau = băm trace lúc gọi ⇒ dữ liệu cùng ngày lúc gọi đã đủ và giống hệt |
| K7 lịch sử đài hôm nay | mọi kỳ trước ngày đích; ĐB/G8 khớp DB; **26 kỳ khác thứ** ở 11/20 ngày × miền (5 đài xổ hai thứ / tuần: TP. HCM · Đà Nẵng · Khánh Hòa · Thừa Thiên Huế · Hà Nội) |
| K8 kết quả ngày trước | đúng ngày D-1, khớp DB; **thiếu TP. HCM** ở 06/12 MN và 13/12 MN (in 3/4 đài — sau Thứ Bảy 4 đài) |
| K10 không rò ngày đích | 20/20 — ngày đích chỉ ở dòng tiêu đề / điều kiện / yêu cầu và khối nguồn cùng ngày được phép |

Giờ trong trace không mang múi (A-10 PB V11297); KT so nó với `created_at` (+07:00) của DB và cho khoảng cách dương ở mọi dòng — MT ← MN(D) 9–11 giây,
MB ← MT(D) 9–13 giây (lượt gọi bắn ngay khi kết quả về), MB ← MN(D) 49–52 phút — nhất quán với giờ trace là giờ VN (nếu là UTC sẽ lệch 7 giờ).

### 3.3 Lệch A-10 còn hay hết (K13) — dò cụm chữ cụ thể trên 60 payload

| mã A-10 | mức | còn? | nội dung |
|---|---|---|---|
| M1 | CAO | CÒN 60/60 | «CHỐT HẠ» bị **ra lệnh** (YÊU CẦU mục 6 · system §8 «Strength ≥ 8: CHỐT HẠ 1 SỐ» · JSON mẫu `"decision": "CHOT_HA"`) và bị **cấm** (NGUYÊN TẮC · bộ luật §14). `decision` là đầu vào máy (phiếu FINAL `CHOT_HA` ×1,5 · `CHOT_1_SO` ×1,0 — FU-531 V11346, không đo lại) |
| M2 | CAO | CÒN | thang Strength cộng điểm «trùng pha (nhiều đài)» · «độ dày đuôi» ↔ «KHÔNG có điểm thưởng» (system §6) |
| M3 | CAO | CÒN | ví dụ 1 + JSON mẫu lấy 46 (đảo của 64) làm số phụ ↔ «SỐ PHỤ không được là BIẾN THỂ» |
| M4 | TB | CÒN | «evidence mạnh chỉ cho 1 số → confidence = CAO» ↔ «HIGH chỉ khi ≥2 loại evidence độc lập» ↔ cấm «tin cậy cao» |
| M5 | THẤP–TB | CÒN | «xác suất trúng lô CAO NHẤT» |
| M6 | THẤP | CÒN | YÊU CẦU mục 3 «pattern riêng của từng đài» không câu rào |
| M7 | TB | CÒN | «Width > Diversity > Recency > Caution» — Diversity / Recency không định nghĩa |
| M8 · M9 | THẤP | CÒN | trỏ `numbers[0]` (JSON mẫu không có) · «OUTPUT BẮT BUỘC … parser bỏ qua nếu thiếu» |
| M11 | THẤP | CÒN | «BẮT BUỘC ghi reasoning … TRƯỚC khi format output» ↔ câu đuôi «chỉ JSON» (gemini còn bật chế độ JSON) |
| M12 · M13 · M16 | THẤP | CÒN | câu GAN «chỉ là thông tin tham khảo» (QD-037 GIỮ) · «không chứa tỉ lệ thắng» ↔ trần % · «G8 từ TẤT CẢ đài» (MB không có G8) |
| câu 1 · dòng 47 | VI_PHAM | CÒN | «Giải khác không đưa vào — giới hạn của dữ liệu» — sai sự thật (DB đủ giải 201/201) |
| câu 1 · ĐIỀU KIỆN | THIEU | CÒN | system dòng 8 + YÊU CẦU mục 2 nói khối ĐIỀU KIỆN có «giải nguồn» — khối thật không có danh sách giải (60/60) |
| câu 1 · luật MB | nhiễu | CÒN 39/39 MN/MT | luật riêng MB + «nhóm no-token» in cả prompt MN/MT |
| câu 2 · dòng 331 | THẤP | CÒN | «copy số mạnh phổ biến» — bộ số đó đã gỡ |
| câu 2 · MB | THIEU | CÒN 21/21 MB | «MB mỏng hơn MN/MT 3-4 lần» — theo số đuôi lô 2–2,7 lần (MN) · 1,3–2 lần (MT) |
| **MỚI-1** | THẤP | CÒN | YÊU CẦU mục 6 trỏ «(mục 6)» trong khi có **hai** mục «### 6.» (system: HỘI TỤ · bộ luật: XỬ LÝ BIẾN ĐỘNG); chỉ khối ĐIỀU KIỆN ghi rõ «mục 6 phần phương pháp» |

### 3.4 Điều kiện có căn cứ còn đủ (K14)

14/14 có ở cả 60 payload: dữ liệu nguồn · kết quả ngày trước · lịch sử đài hôm nay · ràng buộc miền · kỷ luật hình thức · hợp đồng đầu ra · trần
confidence + không nói quá (7 mục QD-094 GIỮ) · khối ĐIỀU KIỆN · nền b có công thức · độ trễ từng nguồn · hai câu trạng thái bằng chứng (QD-094 THÊM) ·
câu hội tụ đã đo (V11030) · câu «không chứa số do hệ thống hay model khác chọn sẵn».

### 3.5 Chỗ chưa rõ — báo riêng (chưa đủ bằng chứng, không tự quyết)

| # | chỗ | vì sao chưa rõ | cần gì để rõ |
|---|---|---|---|
| U1 | gốc tập giải MN/MT có G5 | chú thích mã «P2-H1: Owner SSOT includes G5 for MN/MT» (`gpt_analyzer.py` gần `PRIORITY_PRIZES`); tra tài liệu: 0 nguồn owner (A-10 PB V11297) | anh xác nhận có từng chốt G5 hay không |
| U2 | «KỶ LUẬT HÌNH THỨC (đã đo riêng)» | số đo chỉ nằm ở chú thích mã (MB 33,6% vs 40,3%), prompt không ghi nền / n / cửa sổ | anh GIỮ khối này (QD-094); có ghi thêm trường đo hay để nguyên là việc của anh |
| U3 | trần MB 52% / 60% «nhóm no-token» | gốc là trần thành tích nhóm model (CP-7.9); «no-token» không áp cho model AI | anh GIỮ (QD-094); chỉ báo để biết |
| U4 | câu hội tụ «26,5% so với nền 33,4%; z = −2,54» | thiếu n (≈302) và thước «nguồn» cũ (A-10) | như U2 |
| U5 | lịch sử đài: «theo thứ» hay «3 kỳ gần nhất»? | tiêu đề ghi «(MN, Thứ Sáu)» + YÊU CẦU mục 4 «FOCUS VÀO THỨ», dòng con ghi «(3 kỳ gần nhất)» và truy vấn không lọc thứ | anh chọn ý định; sửa mã là đổi dữ kiện ⇒ cần mã QD |
| U6 | câu trả lời thật theo vế nào khi prompt bảo ngược nhau (M1 · M11) | chưa đếm lại nhãn `decision` / dòng «🎯 BT pick» trong câu trả lời theo từng đời prompt (FU-531 V11346 đếm 82 câu claude: CHOT_HA 27 · SKIP 21 · CHOT_1_SO 18 · DE_XUAT 14 · DU_DOAN 2 — bản này không đếm lại theo từng đời prompt) | một phép đọc DB chỉ đọc nếu anh cần |

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đọc, không sửa:** prompt đóng băng (QD-084 / QD-094); QD-101 giữ gói Q12 «như QD-094»; QD-102 xếp mọi thay đổi prompt vào nhóm «phải trình
  riêng trước». Việc của bản này là **chứng minh nội dung gửi đi**, không phải sửa.
- **Mở rộng từ 1 ngày lên 8 ngày:** chỉ thị đòi «không lấy hash một phần làm bằng chứng toàn bộ». Một ngày không phơi được lỗi theo dữ liệu (cắt đài
  chỉ xảy ra Chủ Nhật MN; lịch sử khác thứ chỉ khi đài xổ hai thứ) ⇒ dump thêm 12 · 13 · 14/12 trên mã hiện hành để thấy cả hai lỗi **trên mã đang chạy**,
  không chỉ trên mã 06/12.
- **Đối chiếu từng con số với DB máy chủ**, không dừng ở kiểm tên đài / ngày: «đúng nguồn» nghĩa là đúng số.
- **Thử chặn chính script kiểm** (RM-15 tinh thần): làm hỏng từng chỗ trên bản chép ⇒ script phải bắt đúng mã phép — để «1.306 số khớp» có nghĩa.

## 5. Đã làm gì

1. Đọc lại ma trận A-10 06/12 + chú thích phản biện V11297 làm nền.
2. `chi_thi_1512/prompt/doc_nguon_db_1512.py` (kho riêng — kết nối máy chủ): đọc `lottery_results` 01/11 → 14/12 chỉ đọc ⇒ `nguon_db_1512.json` (289
   dòng, 44 ngày), 15/12 03:49.
3. Dump prompt 12 · 13 · 14/12 bằng `fu525/dump_khop_bam.py` (bản sao mã đang chạy trên máy chủ, chặn mạng, không gọi hãng) — 15/12 03:54:17 → 03:55:23,
   ba lượt `DUMP_KHOP_BAM=DAT`; bản dump ở kho riêng `fu525/dump/2026-12-1{2,3,4}/`.
4. `chi_thi_1512/prompt/kiem_payload_1512.py` (chạy trên máy dev, không kết nối): K0–K14 trên 60 payload ⇒ `kiem_payload_1512_out.txt`,
   `KIEM_PAYLOAD_1512=DAT`.
5. `chi_thi_1512/prompt/thu_chan_kiem_payload_1512.py`: bản chép sạch 11/12 ⇒ DAT; 10 ca làm hỏng (một số nguồn · đài · nền b · nguồn D lẫn vào MN ·
   hạn chốt · lịch sử trùng ngày đích · ĐB ngày trước · rò ngày sau · chèn dấu đã bỏ · bỏ khối ngày trước) ⇒ cả 10 KHONG_DAT, bắt đúng mã phép ⇒
   `THU_CHAN_KIEM_PAYLOAD=DAT 11/11`.

Không cài gì, không khởi động lại gì, không gọi hãng AI.

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| kiểm payload | `KIEM_PAYLOAD_1512=DAT` (60 payload) |
| thử chặn script kiểm | `THU_CHAN_KIEM_PAYLOAD=DAT 11/11` |
| dump khớp băm | 12 · 13 · 14/12: `DUMP_KHOP_BAM=DAT` (9/9 mỗi ngày) |
| cổng quản trị (ghi tài liệu · `_v11062` · `_v11027` · QD-101 · sổ quyết định) | ghi ở `CONVERSATION_CONTEXT_V11360_20261215.md` |
| bộ lọc công khai · `_v11085` / `_v11088` trên bản công khai · cổng báo cáo ① / ② | ghi ở `CONVERSATION_CONTEXT_V11360_20261215.md` (chạy sau khi đẩy) |

Phiếu cài: **không áp dụng vì** bản này không cài gì lên máy chủ.

## 7. Vướng vấp

- Bản nháp script đoán tên bảng chế độ ngữ cảnh là `MODEL_CONTEXT_MODE` ⇒ in `None`. Đọc mã: tên thật `MODEL_DISTRIBUTION_POLICY`, và nó chỉ là nhãn ghi
  vào vết (RM-10: không kết luận theo tên đoán).
- Bản nháp K13 đếm «luật riêng MB» trên cả payload MB (nơi nó đúng chỗ) ⇒ giới hạn phép về payload MN/MT; thêm phép kiểm thẳng nội dung khối ĐIỀU KIỆN
  thay vì dò chữ.
- Lệnh dump bắt đầu 03:54:17 — sớm hơn mốc 03:55 em tự đặt cho việc chạy trên máy chủ khoảng 1 phút. Dump chỉ đọc + chép vào thư mục tạm (xoá khi
  xong), không ghi vào dữ liệu thật; ba lượt DAT.

## 8. Gỡ về

Không áp dụng vì bản này không đổi mã, số, prompt, cấu hình hay máy chủ. Kho: `git revert` commit V11360 bỏ script + kết quả + bản dump 12–14/12.

## 9. Theo dõi tiếp

| việc | trạng thái | ai | chặn ở đâu |
|---|---|---|---|
| 20 lệch A-10 + MỚI-1 (mục 3.3) | **không có mục theo dõi mở** — QD-101 giữ gói Q12 «như QD-094»; sửa prompt = đổi đầu vào AI ⇒ cần mã QD mới + phiếu cài + dump lại khớp băm | owner | — |
| U1–U6 (mục 3.5) | báo để anh biết; U5 · U6 cần anh chọn nếu muốn làm tiếp | owner | — |
| FU-539 kiểm lượt cào tự nhiên 15/12 | hẹn giờ nền 18:50 15/12 | agent | chờ giờ |
| FU-493 D7 báo động lượt AI kẹt / thiếu | dựng + thử trên bản chép rồi cài theo phiếu (QD-102) | agent | bản sau |
| FU-493 D1–D5 · FU-496 · FU-501 · bảng việc mở | như V11359 | — | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «kiểm nội dung thực gửi từng hãng … không lấy nhãn hoặc hash một phần làm bằng chứng … Giữ lại các điều kiện có căn cứ; chỗ chưa rõ báo riêng» | cùng tệp, dòng 66–68 · 89 |
| `CODE_DID` | nội dung gửi = chuỗi đã băm (60/60 khớp trace) + câu đuôi cố định từng hãng; điều kiện + 1.306 số nguồn đúng; 20 lệch A-10 còn nguyên | `prompt/kiem_payload_1512_out.txt` · `gpt_analyzer.py:3443 · :3549 · :4025 · :1236` |
| `DOC_SAID` | system dòng 47 «Giải khác không đưa vào — giới hạn của dữ liệu»; system dòng 8 + YÊU CẦU mục 2 «ĐIỀU KIỆN … giải nguồn»; tiêu đề lịch sử «theo thứ» | payload (chính prompt là tài liệu model đọc) |

**Lệch đã thấy:** `DOC_SAID` (dòng 47 «giới hạn của dữ liệu») ≠ `CODE_DID` (DB đủ giải 201/201; tập con do mã chọn) · `DOC_SAID` (ĐIỀU KIỆN có «giải
nguồn») ≠ `CODE_DID` (khối không có) · `DOC_SAID` (lịch sử «theo thứ») ≠ `CODE_DID` (26 kỳ khác thứ) · `DOC_SAID` («ĐIỀU KIỆN 4 đài») ≠ `CODE_DID`
(«KẾT QUẢ NGÀY TRƯỚC» in 3/4 ở Chủ Nhật MN). Cả bốn đã có ở A-10 06/12; QD-101 giữ hiện trạng ⇒ chỉ báo, không sửa.

TanPhatAI cần làm: ghi vào «00 · Current Control» rằng prompt AI chính thức đã được kiểm trên **payload thật** (60 lượt 05→14/12, 60/60 khớp băm trace,
thêm câu đuôi «chỉ JSON» từng hãng đọc từ mã; điều kiện + 1.306 số nguồn đúng DB) — nên **không dùng nhãn `FULL_CONTEXT` / dấu ô nhiễm 0 làm bằng chứng
nữa**, dùng `REPORT_V11360` mục 3; ghi rằng 20 lệch A-10 vẫn còn và đang được **giữ theo QD-101** (không phải bị bỏ sót); theo dõi U5 · U6 nếu anh mở.
