# V11342 — Rạng sáng 12/12: owner «Xem tiếp dùm anh» (bài TanPhatAI thứ năm) — soát từng ý: bản vá 539c phải phủ ĐỦ BA nguồn cào (xosodaiphat không soát ngày, ghi DB đầu tiên 5/21 miền-ngày) ⇒ bản v2 thử 32/32, chưa cài; 11 dòng = 10 phiếu + combo-no-token; nhãn CHOT_1_SO không có căn cứ để tính ×1,5; so cặp 8 cách trên cùng tập ngày ⇒ chưa phân biệt được; rút lại 4 nhóm câu (RL-117 → RL-120); đề xuất 21 câu sửa lại

> ⚠ **ĐÍNH CHÍNH RL-121 (tiêu đề) — «ghi DB đầu tiên 5/21 miền-ngày» sai số (V11343, 12/12/2026):** 5/21 là lượt ĐẦU, không phải lượt ghi; lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi. Kết luận xosodaiphat không soát ngày mà vẫn ghi DB thật giữ nguyên ⇒ 539c v2 vẫn phải phủ nguồn này. `dem_luot_ghi_db_out.txt` (evidence V11343) · sổ rút lại (kho riêng) RL-121.

> Phiên: 12/12/2026 02:35 → 03:17 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (đọc mã · đo chỉ đọc · thử trên bản chép). **Không cài gì, không đổi số, không đổi DB, máy chủ không đổi.**

## 1. Tóm tắt

- **Bài dán là của TanPhatAI, không phải chỉ thị của anh.** Lời anh chỉ có «Xem tiếp dùm anh»; bài tự ghi *«Lượt này em chưa sửa Notion, chưa gửi chỉ thị và chưa thay đổi hệ thống.»* ⇒ em không mở mã QD, chỉ soát từng ý và làm phần trong quyền đã có (QD-100).
- **Kết quả soát 14 ý:** **10 ý em đồng ý** (có ý còn rộng hơn bài nói) · **3 ý là câu hỏi, đã trả lời** (10 phiếu hay 11 dòng · nền · C28) · **1 ý không tìm thấy nguồn** (câu «theo chỉ thị của anh, P&L chỉ để xem trực quan…» — mục 3.8).
- **FU-539c — TanPhatAI đúng, và khe hở còn rộng hơn bài nói.** Bộ cào chạy song song **ba** nguồn (minhngoc · xskt · xosodaiphat), nguồn trả kết quả trước thì thắng. Bản vá 539c cũ chỉ soát ngày trang **xskt**.
  - **xosodaiphat không soát ngày ở đâu cả**, và là nguồn ghi DB đầu tiên ở **5/21 miền-ngày** từ 05 → 11/12 (nhật ký máy chủ, chỉ đọc).

> ⚠ **ĐÍNH CHÍNH RL-121 (tóm tắt) — «là nguồn ghi DB đầu tiên ở 5/21 miền-ngày» sai số (V11343, 12/12/2026):** lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi. Kết luận xosodaiphat không soát ngày mà vẫn ghi DB thật giữ nguyên ⇒ 539c v2 vẫn phải phủ nguồn này. `dem_luot_ghi_db_out.txt` (evidence V11343) · sổ rút lại (kho riêng) RL-121.

  - **minhngoc** soát ô ngày nhưng **giữ** bảng không có ô ngày — thử trên trang thật bỏ ô ngày: bản đang chạy **trộn 22 đài của 7 ngày** dưới nhãn 11/12.
  - ⇒ Dựng **539c v2**: soát ngày đủ ba nguồn; nguồn **sai ngày hoặc không đọc được ngày** ⇒ bỏ nguồn đó cho lượt ấy, nguồn khác thắng; không nguồn nào qua ⇒ không ghi gì, vòng thử lại 30 lượt (~27,5 phút) rồi báo `[NO_RESULT_AFTER_RETRY]`. **Thử 32/32 trên bản chép** (sha `scraper.py` khớp máy chủ). **CHƯA CÀI.**
  - Còn **một phép trước khi trình cài:** trang xosodaiphat **cùng ngày** có tiêu đề mang ngày không. Máy đang chờ chụp lúc xổ tối nay (12/12). Nếu không có, v2 sẽ luôn bỏ nguồn đó.
  - Giới hạn: v2 **không** bắt trang đúng ngày mà số sai — việc đó chỉ đối soát hai nguồn (539b) thấy được, và 539b chỉ cảnh báo.
- **10 phiếu hay 11 dòng?** 11 dòng = **10 phiếu** + `combo-no-token` (rời bảng tổng từ 01/08, V10937, vẫn chạy để đo). 05 → 11/12: **21/21** miền-ngày đủ 10 phiếu, 0 phiếu bị cổng loại. Trong 10 phiếu chỉ **7 nguồn độc lập** (4 ML + 3 AI).
- **Nhãn CHOT_1_SO — rút đề xuất «tính như CHỐT» (RL-119).** Trong prompt, «chốt 1 số» dùng cho **cả bậc tín hiệu YẾU** (strength < 4); claude dùng nhãn này ở strength 3,4–6,4, không lần nào ≥ 7; tính nó ×1,5 **không đổi bạch thủ ngày nào**. Việc thật: trường `decision` **không có danh sách giá trị cho phép** — 34/82 câu trả lời của claude dùng nhãn ngoài bộ FINAL nhận.
- **8 cách total — so cặp trên CÙNG tập ngày** (MN 106 · MT 117 · MB 118): **1/21** phép |z| > 1,96 (MT «10 phiếu ngang nhau» +58,8tr, z +2,09), **0/21** qua ngưỡng Bonferroni ⇒ **chưa phân biệt được**, không phải «không cách nào hơn» (RL-118 · RL-120). 19 miền-ngày không dựng lại được: công bố đủ, nguyên nhân chưa xác minh (FU-543 mới).
- **Nền:** V11339 / V11340 dùng 1 − 0,99^n (n đếm lặp); cách m/100 lệch **dưới 0,4 điểm** ở cả ba miền ⇒ không đổi kết luận.
- **Rút lại 4 nhóm câu nói quá (RL-117 → RL-120)** ở V11336 · V11339 · V11340 · V11341, chèn ngay cạnh câu sai ở cả hai kho. Thử chặn **13/13 + 5/5**. Lộ thêm một **điểm mù của cổng rút lại** trên bảng dày chữ (FU-537 — phương án e chỉ bắt 1/3).
- **Đề xuất 21 câu sửa lại** (mục 9): đổi câu 1 · 2 · 3 · 5–6 · 7 · 11 · 13 · 14 · 18 · 20 · 21; câu 4 · 8 giữ đề xuất nhưng viết lại căn cứ.

## 2. Owner yêu cầu gì (nguyên văn)

- **12/12/2026 02:35:** *"Xem tiếp dùm anh"* — kèm bài TanPhatAI dán vào (nguyên văn lưu kho riêng `chi_thi_1212/BAI_TANPHATAI_1212_NGUYEN_VAN.md`).
- Không có yêu cầu trực tiếp nào khác trong phiên (02:35 → 03:17).
- **Lớp nguồn:** bài là của TanPhatAI (agent Notion của anh). Khối «Phản hồi đề xuất để anh gửi agent» trong bài **chưa được anh gửi** ⇒ em không coi là chỉ thị. Em chỉ làm việc không cần anh duyệt: soát, đo chỉ đọc, dựng và thử trên bản chép, rút lại câu sai của chính em.

## 3. Đào bới / phát hiện — đối chiếu từng ý trong bài TanPhatAI

| # | ý của TanPhatAI | em soát gì | kết quả | em |
|---|---|---|---|---|
| 1 | 539c giữ dữ liệu khi không đọc được ngày | đọc `scraper.py` ba nguồn + nhật ký máy chủ 05 → 11/12 | đúng với bản cũ — và còn hở ở hai nguồn kia (3.1) | **đồng ý, rộng hơn** |
| 2 | «539c + 539b không bảo đảm bắt số sai mà vẫn đúng ngày — đừng nói chặn hết sai ở gốc» | V11336 · V11341 | em đã viết «chặn sai ở gốc» 4 chỗ ⇒ **RL-117** | **đồng ý** |
| 3 | báo cáo nói 10 phiếu, trace có 11 dòng | bảng phiếu 05 → 11/12 (3.2) | 10 phiếu + `combo-no-token` | **đã làm rõ** |
| 4 | không kết luận ×1,5 từ tên nhãn CHOT_1_SO | hợp đồng prompt + nhãn × strength 01/11 → 11/12 (3.3) | đề xuất cũ không có căn cứ ⇒ **RL-119** | **đồng ý** |
| 5 | V11340: «khai trước» ≠ đăng ký trước | đầu tệp viết 01:25, sau khi đã xem dữ liệu nhiều phiên | đúng ⇒ **RL-118 (ii)** | **đồng ý** |
| 6 | V11340: các cách khác số ngày, cần so trên cùng ngày–miền + công bố 19 ca | so cặp cùng tập (3.4) | xong; 19 ca công bố đủ | **đồng ý, đã làm** |
| 7 | V11340: chưa có so cặp / khoảng tin cậy; không vượt ngưỡng ≠ bằng nhau | so cặp + KTC95 (3.4) | «chưa phân biệt được» ⇒ **RL-118 (iii)** + **RL-120** | **đồng ý** |
| 8 | V11340 gọi «tiền thật» là sai chữ | thước G6 trên phiếu đã lưu | đúng: tiền GIẢ ĐỊNH ⇒ **RL-118 (i)** | **đồng ý** |
| 9 | làm rõ nền m/100 hay 1 − 0,99^n | tính cả hai trên 133 ngày (3.5) | dùng 1 − 0,99^n; lệch < 0,4 điểm | **đã làm rõ** |
| 10 | FU-524: chưa nên khuyên gỡ cả ba lớp | bảng 15 miền-ngày V11337 | đúng — rút khuyến nghị A (mục 9 câu 3) | **đồng ý** |
| 11 | LSTM MB +0,05: tạm giữ trong lúc kiểm; prompt cho dùng dữ liệu liên miền không tự chứng minh +0,05 đúng ý anh | V11336 §4 | đúng — «đúng bộ nguồn» chỉ có nghĩa nguồn khớp mục 8 của prompt, không chứng minh giá trị +0,05 | **đồng ý** |
| 12 | C28: bao giờ thấy thay đổi MB; tên mới có bị quy về tên cũ | đọc `_v20261210_soat_ten_lich_dai.py` + bảng bí danh (3.6) | trả lời ở 3.6 | **đã trả lời** |
| 13 | băm prompt chỉ phủ phần được băm; đừng nói MB 19/11 «đã giải thích xong» | V11336 §1 | đúng về băm (câu đuôi theo hãng nằm ngoài băm). V11336 **không** viết «đã giải thích xong» — viết «bỏ dựng lại vì không quyết định nào phụ thuộc». Nguyên nhân lệch nhãn 19/11 vẫn là **chưa xác minh**, hạ ưu tiên | **đồng ý** |
| 14 | «Theo chỉ thị của anh, P&L chỉ để anh xem trực quan… không là thước hay gate» | sổ tương tác + sổ quyết định | **không tìm thấy chỉ thị này** (3.8) | **chưa dùng — nhờ dẫn nguồn** |

Thêm hai ý trong bài, em đồng ý và đưa vào bảng 21 câu: **FU-462** «331 MB là kiểm kê máy chủ, không thay kiểm kê máy dev» (đúng — V11341 chỉ kiểm máy chủ) · **Notion «00 Current Control» đứng ở V11331** (việc của TanPhatAI — agent không ghi Notion, §57.1).

### 3.1 FU-539c — ba nguồn cào, bản vá v2

- **Đường thật** (`scraper.py`, sha `dd6b3c448b420d32` — máy chủ khớp bản trong kho): `scrape_region` gọi đồng thời minhngoc · xskt · xosodaiphat, lấy nguồn **đầu tiên** trả kết quả.
  - xskt: không soát ngày (bản 539c cũ chỉ vá nguồn này).
  - xosodaiphat: hai hàm phân tích MN/MT và MB **không soát ngày**.
  - minhngoc: soát ô `td.ngay`, nhưng bảng **không có** ô ngày thì **vẫn giữ**.
- **Nhật ký máy chủ 05 → 11/12** (chỉ đọc): 21 miền-ngày có lượt cào thành công; nguồn thắng lượt ghi DB: **xskt 13 · xosodaiphat 5 · minhngoc 3**. Năm lượt xosodaiphat thắng: 05/12 MN · MT · MB, 09/12 MB, 11/12 MT.

> ⚠ **ĐÍNH CHÍNH RL-121 (mục 3.1) — «nguồn thắng lượt ghi DB: xskt 13 · xosodaiphat 5 · minhngoc 3» và «năm lượt xosodaiphat thắng» là lượt ĐẦU, không phải lượt ghi (V11343, 12/12/2026):** lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi. Kết luận xosodaiphat không soát ngày mà vẫn ghi DB thật giữ nguyên ⇒ 539c v2 vẫn phải phủ nguồn này. `dem_luot_ghi_db_out.txt` (evidence V11343) · sổ rút lại (kho riêng) RL-121.

- **Bản v2** (`chi_thi_1212/fu539c2/va_539c2.py` — chỉ là bản đề xuất, sửa trên bản chép tạm):
  - thêm `_ngay_trang` (đọc ngày dạng ISO trước, rồi dạng DD/MM[/YYYY]) và `_bo_nguon_ngay` (ghi nhật ký `[NGAY_LECH]` / `[NGAY_CHUA_XAC_MINH]`, bỏ nguồn trừ khi ngày khớp);
  - xskt MN/MT: soát ô đầu hàng tiêu đề; xskt MB: tiêu đề «XSMB ngày DD/MM» trước bảng;
  - minhngoc: bảng không khớp ngày — kể cả bảng không có ô ngày — bị bỏ;
  - xosodaiphat: tiêu đề h1–h4 trước bảng phải khớp ngày.
- **Thử 32/32** (`va_539c2_thu_out.txt`):
  - A1–A10 xskt, gồm trang bị xoá ngày ở hàng tiêu đề và tiêu đề;
  - B1–B6 minhngoc — **B4**: trang MN bỏ ô ngày, bản đang chạy trộn **22 đài của 7 ngày** dưới nhãn 11/12, v2 trả rỗng;
  - C xosodaiphat ba miền: tiêu đề thật + trang dựng có mã đài;
  - D1: 12 ca biên đọc ngày;
  - E1–E3: chạy trọn `scrape_region` với bộ lấy trang giả có độ trễ —
    - **E1** MB 11/12: bản cũ lấy trang xskt sai ngày (ĐB 05521 = MB 01/09), v2 lấy minhngoc (ĐB 15871, đúng);
    - **E2**: mọi nguồn chưa xác minh ⇒ v2 trả rỗng + báo lỗi;
    - **E3** MN: bản cũ lấy số 20/07 từ trang xskt «21/09», v2 lấy minhngoc;
  - F: đọc mã vòng thử lại (`scheduler.py:1507-1553`) — hết 30 lượt ⇒ không ghi `lottery_results`, dự đoán còn nguyên, chưa dò. Đường cào lại tay (`main.py:6963` · `scheduler.py:1280`) cũng qua `scrape_region` ⇒ cùng cổng ngày.
- **Chưa biết:** trang xosodaiphat **cùng ngày** có tiêu đề mang ngày không — trang lưu trữ có (vd «XSMB 11/12/2026»), nhưng trang lưu trữ không có mã đài nên không phân tích được. `chi_thi_1212/fu539c2/chup_trang_cung_ngay.py` đang chạy nền, chụp ba nguồn lúc xổ tối 12/12 (MN 16:40–17:10 · MT 17:40–18:05 · MB 18:40–19:05). Kết quả vào FU-539.

### 3.2 Phiếu thật vào FINAL — 05 → 11/12 (`dong_phieu_0511_out.txt`)

- Mỗi miền-ngày: 11 dòng chính thức · tập bỏ phiếu 10 · FINAL tính 10/10 · 0 phiếu bị cổng loại (21/21).
- `combo-no-token`: `output_eligible=False` từ V10937 (01/08, owner duyệt) ⇒ ngoài tập bỏ phiếu 21/21 ngày. Vẫn `ACTIVE` để đo so sánh (`model_registry.py:855-878`); bộ lọc `get_output_eligible_ids` ở `main.py:9880-9888`.
- «Có tên trong danh sách bỏ phiếu đã lưu»: claude 18/21 · gpt-oss 20 · combo-super 20 · còn lại 21. Thiếu tên nghĩa là không số nào của model đó lọt vào `ranked_numbers` đã lưu — phiếu vẫn được tính.
- **Nguồn độc lập:** 4 ML + 3 AI = 7. smart-ml · smart-ensemble dựng từ chính 4 ML; combo-super gộp câu trả lời đã lưu của 3 model và tự gắn SKIP (phiếu ~0,03).

### 3.3 Nhãn CHOT_1_SO — hợp đồng prompt (`nhan_claude_strength_1212_out.txt`)

- Prompt (`gpt_analyzer.py:395-397` · `:738-740`):
  - strength ≥ 7: «CHỐT HẠ 1 SỐ»; 4–6,9: «CHỐT HẠ 1-2 SỐ»; < 4: «TÍN HIỆU YẾU — vẫn phải chốt 1 số»;
  - ví dụ 3 (strength 3/10, `:767`) ghi «→ CHỐT 1 SỐ: 12»;
  - câu «Nếu evidence mạnh chỉ cho 1 số → confidence = CAO» (`:595`) nói về confidence, không định nghĩa nhãn;
  - trường `decision` chỉ có một giá trị mẫu «CHOT_HA» — **không có danh sách giá trị cho phép**.
- Câu trả lời chính thức 01/11 → 11/12:
  - claude 82 câu: CHOT_HA 27 · SKIP 21 · **CHOT_1_SO 18** · DE_XUAT 14 · DU_DOAN 2 ⇒ **34/82** nhãn ngoài bộ FINAL nhận (CHOT/CHOT_HA/SKIP).
  - CHOT_1_SO: strength 3,4–6,4 (14 ở bậc 4–6,9 · 4 dưới 4 · 0 từ 7 trở lên).
  - gemini 123 câu: chỉ CHOT_HA / SKIP. gpt-oss 123 câu: CHOT_HA / SKIP, 2 UNKNOWN.
- So cặp (3.4): R7 (tính CHOT_1_SO ×1,5) đổi bạch thủ **0 ngày** cả ba miền.
- ⇒ Việc thật là **hợp đồng nhãn thiếu danh sách giá trị**, không phải «hệ số sai». Mọi cách sửa đều đổi số ⇒ anh quyết (QD) + quét PRJ-PROMPT-COHERENCE.

### 3.4 8 cách total — so cặp trên cùng tập ngày (`so_cap_cach_total_1212_out.txt`)

- **Thước:** G6 bạch thủ trên phiếu ĐÃ LƯU (cược 50 điểm × số đài × giá · trả 98.000/nháy) — tiền **giả định** theo thước, không phải tiền đã chơi.
- **Tập chung** (cách nào cũng tính được): MN 106 · MT 117 · MB 118 ngày (11/08 → 11/12). FINAL đang dùng (R0) trên tập chung: MN −17,7tr · MT −15,5tr · MB +17,1tr.
- **So cặp với R0** (chênh trung bình nháy/ngày, KTC95, z cặp):

| | MN | MT | MB |
|---|---|---|---|
| R1 10 phiếu ngang nhau | −4,9tr · z −0,18 | **+58,8tr · KTC95 [+0,009; +0,197] · z +2,09** | −29,4tr · z −1,03 |
| R2 đa số AI | +14,7tr · z +0,29 | +34,3tr · z +0,79 | −19,6tr · z −0,60 |
| R3 đa số ML | −19,6tr · z −0,55 | −9,8tr · z −0,32 | −39,2tr · z −1,18 |
| R4 combo-super | +14,7tr · z +0,37 | 0 · z 0,00 | −19,6tr · z −0,56 |
| R5 model tốt nhất 30 ngày trước | −19,6tr · z −0,48 | +24,5tr · z +0,59 | +14,7tr · z +0,46 |
| R6 FINAL bỏ đếm lặp | +34,3tr · z +0,96 | +9,8tr · z +0,41 | −19,6tr · z −0,89 |
| R7 FINAL sửa nhãn CHOT_1_SO | 0 (0 ngày khác) | 0 (0 ngày khác) | 0 (0 ngày khác) |

- **Đọc:**
  - 1/21 phép |z| > 1,96 (chưa hiệu chỉnh); 0/21 qua Bonferroni |z| > 3,04.
  - Khoảng tin cậy rộng, cỡ ±0,1 nháy/ngày ≈ ±0,49tr/ngày ⇒ **chưa phân biệt được với FINAL**. Không vượt ngưỡng **không** có nghĩa là bằng nhau.
  - MT R1 là ứng viên duy nhất đáng đo **tiến** — chỉ khi anh mở mục mới có mã QD (QD-085 G1 / cổng K4).
- **Kỳ vọng dài hạn** «không cách nào trúng hơn» có căn cứ ở kiểm nguồn xổ 7 năm (QD-085 G1, 90 phép), **không** phải ở phép so 133 ngày (RL-120).
- **19 miền-ngày** R6 · R7 không dựng lại được (bước 0 trượt): MN 06 · 07 · 09 · 14 · 16 · 17 · 19 · 24/08 · 09 · 12 · 15/09 · 10 · 17 · 26/10 · 07 · 11 · 14/11 · MB 30 · 31/08.
  - Cả 19 lưu lý do chọn `max_ranked_score_after_gate_and_lane_weight`.
  - 17 ca MN: số có điểm cộng cao nhất khi tính lại **khác** bạch thủ FINAL. Hai ca MB: trùng (62 · 42), điểm sát nhau.
  - Không ca nào từ 15/11. Nguyên nhân **chưa xác minh** ⇒ FU-543.

### 3.5 Nền bạch thủ — hai cách (`nen_hai_cach_1212_out.txt`, 133 ngày)

| miền | n vị trí đuôi (TB) | m đuôi khác nhau (TB) | 1 − 0,99^n | m/100 |
|---|---|---|---|---|
| MN | 56,6 | 42,9 | 43,26% | 42,94% |
| MT | 43,7 | 35,3 | 35,30% | 35,35% |
| MB | 27,0 | 23,8 | 23,77% | 23,79% |

- V11339 / V11340 dùng 1 − 0,99^n (n đếm cả vị trí lặp).
- m/100 là nền **có điều kiện** theo đuôi thật của ngày đó; 1 − 0,99^n giả định các vị trí độc lập.
- Hai cách lệch dưới 0,4 điểm ⇒ mọi câu «nằm trong dải quanh nền» không đổi.

### 3.6 C28 — hai câu hỏi của TanPhatAI

- **Khi nào thấy thay đổi MB:** C28 chạy 18:05 mỗi ngày, cửa sổ 14 ngày.
  - MN / MT của ngày D: soát ngay 18:05 ngày D.
  - MB ngày D (xổ ~18:15–18:30): **18:05 ngày D+1** ⇒ trễ ~24 giờ.
- **Tên mới có bị quy về tên cũ:**
  - Tên được chuẩn hoá qua `canonical_station_by_context` rồi so với 41 tên chuẩn. **Chỉ bí danh đã đăng ký** mới được quy về tên cũ (bảng `PHAN_GIAI_THEO_THU`: 42 mục cho 22 tên tỉnh mới).
  - Tên lạ **không** bị quy — hiện nguyên chữ và bị báo `LECH`.
  - Điểm mù còn lại: một bí danh đã đăng ký mà nghĩa thật đổi.
- **C28 không được thiết kế để thấy** trang đúng thứ, đúng bộ đài nhưng **sai ngày** (ca xskt «08/12» = MB 01/09). Đó là việc của 539c v2.

### 3.7 Cổng rút lại — điểm mù trên bảng dày chữ (`diem_mu_cong_v11341_out.txt`)

- **Trước khi chèn ghi chú**, cổng `_v11085` bắt **0/3** chỗ sai ở bảng 21 câu V11341 (câu 4 · 7 · 8). Lý do: từ khoá rút lại chữ thường nằm trong ±6 dòng, ở hàng không liên quan — «6 ô DB **sai —** sửa tại chỗ» (câu 1) · «cho đúng, **không phải** để trúng hơn» (câu 7) · «**đính chính** sau dò» (câu 11).
- Phương án e (FU-537, đang chạy chế độ cảnh báo) bắt **1/3** (câu 8). Câu 4 · 7 vẫn bị tha bởi «sai —» chữ thường, vì e chỉ đòi chữ HOA cho «KHÔNG PHẢI» · «ĐÍNH CHÍNH».
- Không ảnh hưởng tới lần rút lại này — ghi chú đã chèn ngay dưới từng hàng. Chọn hay sửa phương án cổng là việc anh quyết (FU-537).

### 3.8 «P&L chỉ để xem trực quan, không là thước» — không tìm thấy nguồn

- Tra `docs/SO_TUONG_TAC_OWNER.md` và `docs/OWNER_DECISION_LEDGER.json` (chữ «trực quan» · «P&L» · «pnl»): **không có** lời anh nói như vậy.
- Gần nhất: 02/12 21:34:14 anh nói *"/pnl-tracker tiền thật của anh đúng rồi nhưng ngắn hạn thôi ah, anh ko chơi chỉ theo dõi và nhập liệu còn khó khăn lâu quá nên ko nhập nữa"* — đó là **/pnl-tracker** (tiền anh tự nhập), không phải thước G6.
- QD-085 **G6** (owner duyệt 29/11) ghi *«theo dõi mỗi tháng một lần bằng _v11212_tong_ket.py»* — bản tổng kết đó tính bằng **thước tiền** (bạch thủ · lô 2 · /choi). Vậy thước tiền **đang là thước theo dõi theo quyết định của anh**, dù không phải cổng chặn.
- ⇒ Em **không áp** câu của TanPhatAI. Phần đúng của nó em đã sửa (gọi là «tiền giả định theo thước», không gọi «tiền thật» — RL-118). Nhờ TanPhatAI dẫn nguồn hoặc rút câu.

## 4. Hướng xử lý và vì sao chọn

- **Không cài gì.** 539c v2 đổi đường nạp kết quả xổ ⇒ cần anh duyệt + phiếu cài 6 mục + cài sau 18:45. Thêm nữa, còn phép trang cùng ngày tối nay chưa có.
- **Rút lại tại chỗ, không sửa câu cũ** (PRJ-RETRACTION-001): ghi chú chèn ngay cạnh câu sai, ghi đủ bốn phần trong sổ `SO_RUT_LAI.json`.
- **RL-120 thêm theo RM-07.** Sau khi rút RL-118, em rà cả họ câu «133 ngày cho thấy không cách nào hơn» và thấy thêm 3 chỗ ở V11339 / V11341. Câu V11340 «8 cách đã đo không cách nào ra khỏi dải may rủi» mô tả **đúng** phép đo nên giữ nguyên.
- **Không đóng / không đổi gì theo đề xuất cũ.** Câu 3 · 7 · 18 rút đề xuất, câu 1 · 2 đổi phạm vi — chờ anh.
- **Không sửa cổng FU-537** (cấm tự nới / tự đổi cổng) — chỉ thêm bằng chứng.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| 539c v2 (đề xuất, chưa cài) | bản 1: chỉ xskt; giữ bảng không đọc được ngày | đủ ba nguồn; sai ngày hoặc không đọc được ngày ⇒ bỏ nguồn | V11342 | `fu539c2/va_539c2.py --thu` ⇒ `THU_539C2=DAT · 32/32` |
| nguồn thắng lượt cào trên máy chủ | chưa đo | xskt 13 · xosodaiphat 5 · minhngoc 3 (21 miền-ngày) | V11342 | `fu539c2/soat_nguon_cao_may_chu.py` (chỉ đọc, kho riêng) |
| ⚠ **ĐÍNH CHÍNH RL-121** — hàng trên | «xskt 13 · xosodaiphat 5 · minhngoc 3» là nguồn thắng lượt ĐẦU, không phải lượt ghi DB | lượt GHI DB (đủ đài): xskt 15 · xosodaiphat 3 · minhngoc 3 | V11343 | `fu539c2/dem_luot_ghi_db.py` ⇒ `DEM_LUOT_GHI_DB=DAT` |
| chụp trang cùng ngày | — | đang chạy nền tới 19:05 12/12 | V11342 | `fu539c2/chup_trang_cung_ngay.py` ⇒ `CHUP_CUNG_NGAY=DAT/XEM_LAI` |
| phiếu thật vào FINAL | «10 phiếu» chưa giải thích 11 dòng | 10 phiếu + combo-no-token; 21/21 đủ, 0 loại | V11342 | `dong_phieu_0511.py` |
| nền hai cách | chỉ một cách | hai cách, lệch < 0,4 điểm | V11342 | `nen_hai_cach_1212.py` |
| nhãn × strength | «CHOT_1_SO nên ×1,5» | không có căn cứ; hợp đồng thiếu danh sách nhãn | V11342 | `nhan_claude_strength_1212.py` |
| so cặp 8 cách | mỗi cách một số ngày, không so cặp | cùng tập ngày, so cặp + KTC95; 19 ca công bố | V11342 | `so_cap_cach_total_1212.py` |
| rút lại | V11336 · V11339 · V11340 · V11341 có 4 nhóm câu nói quá | ghi chú RL-117 → RL-120 chèn cạnh câu sai (24 chỗ, hai kho) | V11342 | `rut_lai_rl117_119.py --thu-chan` 13/13 · `rut_lai_rl120.py --thu-chan` 5/5 |
| sổ rút lại | 116 mục | 120 mục (RL-117 → RL-120, đủ bốn phần) | V11342 | `_v11085` quét 4 báo cáo công khai: SẠCH |
| điểm mù cổng | chưa đo | a 0/3 · d 0/3 · e 1/3 | V11342 | `diem_mu_cong_v11341.py` |
| sổ tương tác | — | dòng 12/12 02:35 + dòng CẬP_NHẬT | V11342 | `ghi_so_tuong_tac_1212e.py` |
| sổ theo dõi | FU-539 hạn 12/12 · FU-531 · FU-524 · FU-541 · FU-537 đề xuất cũ | khối mới từng mục + FU-543 mới | V11342 | bộ đọc chính thức: 0 mồ côi |

## 6. Cổng kiểm

- Thử chặn rút lại: trước khi chèn **12/12** + 1 điểm mù ghi nhận (`thu_chan_rl117_119_truoc_chen_out.txt`); sau khi chèn **13/13** (`thu_chan_rl117_119_out.txt`) · RL-120 **5/5** (`thu_chan_rl120_out.txt`); chạy lại không chèn đôi (0 chỗ).
- 539c v2: **32/32** trên bản chép, sha `scraper.py` khớp máy chủ.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- **Bảng 21 câu V11341 không chèn được ghi chú dạng khối «>»:** chèn giữa bảng thì cắt bảng; đặt trước bảng thì cách câu sai hơn 6 dòng, cổng không tính. ⇒ Viết hàm chèn **hàng bảng** cùng số cột (chỉ thêm dòng, kiểm không mất dòng cũ, chạy cổng trên bản đã chèn).
- **Thử chặn V11341 bắt 0 trước khi chèn** — đó là điểm mù cổng (3.7), không phải lỗi ghi chú. Em ghi riêng thành phép đo, không tính là đạt.
- **Chạy lại để kiểm không chèn đôi thì vấp:** neo của ghi chú 117B trùng với câu em trích trong chính ghi chú ⇒ gặp 2 dòng. Đã thu hẹp neo; chạy lại 0 chỗ.
- **Công cụ chụp trang** lần đầu xoá thư mục tạm khi vẫn đang đứng trong nó — thêm bước rời thư mục trước khi xoá.

## 8. Gỡ về

- Tài liệu + ghi chú rút lại + sổ: `git revert` commit V11342 ở hai kho.
- Máy chủ, DB, crontab: **không đổi gì**. 539c v2 chỉ nằm ở kho riêng dưới dạng bản đề xuất.

## 9. Theo dõi tiếp — 21 câu chờ anh, ĐỀ XUẤT SỬA LẠI (thay bảng V11341 mục 9)

Câu đánh dấu **(đổi)** là đề xuất khác V11341. Anh trả lời theo số câu như trước.

| # | mục | em đề xuất (sửa lại) | anh trả lời mẫu |
|---|---|---|---|
| 1 **(đổi)** | **FU-539 (hạn hôm nay ⇒ đề xuất 13/12)** | (a) sửa **5 ô** có công bố gốc khớp 5/5 — sửa tại chỗ giữ id + giờ ghi, có bản trước/sau và lệnh gỡ; **ô thứ 6** + dòng MB 01/01 thiếu ĐB **kiểm riêng** (công bố gốc · ảnh hưởng 3 càng) · (b) đối soát D-1 **chỉ cảnh báo** · (c) **539c v2** đủ ba nguồn — trình cài **sau khi** phép trang cùng ngày tối 12/12 đạt | «1 a5 b» · «1 c» sau 13/12 |
| 2 **(đổi)** | FU-542 | vế (i) cách ly tạm thời không hết hạn: **duyệt sửa** (đã chuẩn bị, thử 7/7) · vế (ii) cờ JSON / nhiệt độ 0: **chưa chuẩn bị** — cho em dựng + thử trên bản chép rồi trình riêng, không gộp | «2 i duyệt · ii chuẩn bị» |
| 3 **(đổi)** | FU-524 | **rút khuyến nghị gỡ cả ba.** Giữ nguyên trong lúc em lập bảng **từng lớp**: PHASE 6 (soát dữ liệu đếm trộn nó dùng) · Knowledge Weights (sửa lỗi bộ đếm «tuần học» trên bản chép, tách khỏi hai lớp kia) · nóng/lạnh (đổi combo 9/15, ≥ 1 thẻ FINAL 3/15 — tác động thật, chưa biết lợi hay hại; cột «khớp quyết định gỡ nóng/lạnh khỏi prompt tháng 8 không») | «3 giữ, lập bảng từng lớp» |
| 4 | FU-541 | **(a) tạm giữ như đang chạy trong lúc kiểm** — không phải vì đã chứng minh có ích; «đúng bộ nguồn» chỉ nghĩa nguồn khớp mục 8 của prompt, không chứng minh +0,05 đúng ý anh (RL-117) | «4 a tạm giữ» |
| 5–6 **(đổi)** | FU-531 Q12 nhóm A · D | **không duyệt trọn nhóm theo mã.** Em lập bảng từng mục: nguyên văn trước/sau · yêu cầu gốc của anh · dữ kiện AI nhận · bộ đọc · tác động (phép biên A1 + D4: ≥ 1 thẻ FINAL đổi 20–43/96 miền-ngày) · phép thử | «5–6 lập bảng từng mục» |
| 7 **(đổi)** | FU-531 nhãn CHOT_1_SO | **rút «tính như CHỐT» (RL-119).** Gộp vào bảng Q12 (cùng A1): chọn cách chốt hợp đồng nhãn — (i) liệt kê nhãn cho phép, bộ đọc báo nhãn lạ · (ii) suy bậc từ strength, bỏ nhãn chữ · (iii) giữ như nay. Sửa riêng CHOT_1_SO đổi bạch thủ 0 ngày ⇒ không gấp | «7 gộp Q12» |
| 8 | V11339 cân phiếu AI / ML | **giữ như QD-087** — căn cứ đúng chữ: **chưa phân biệt được** (so cặp 3.4), không phải «đã chứng minh không hơn» (RL-120); không gọi phiếu gộp là nguồn độc lập (3.2) | «8 giữ» |
| 9 | FU-540 xiên 2 ngày ghi đè bạch thủ MN | giữ như nay (0 ngày ghi đè từ 15/11); hồ sơ riêng trước khi đổi | «9 giữ» |
| 10 | FU-529 (Q10) | C1 — không thêm vé, chỉ hiện | «10 C1» |
| 11 **(đổi)** | FU-538 ảnh lịch sử /choi | **duyệt ảnh**; nơi lưu sổ đính chính: em so **tệp** với **bảng DB** (bền · dựng lại khi hỏng · đồng bộ máy dev ↔ máy chủ) rồi trình — chưa chọn «tệp» | «11 duyệt ảnh, nơi lưu chờ so» |
| 12 | FU-523 ảnh v2 phần 1 | duyệt từng khung — ảnh đúng phiên bản đang đề xuất | «12 khung 1 2 3 4» |
| 13 **(đổi)** | FU-500 | **tách hai việc** (khoá giao diện ≠ khoá API): 13a ảnh khung ④ (chỉ hiển thị) · 13b nhóm khoá **API** — máy chủ từ chối ghi khoá đổi số / chữ prompt khi không có mã QD; khoá giờ giấc vận hành để mở | «13a duyệt · 13b theo đề xuất» |
| 14 **(đổi)** | FU-516 3 model token `ACTIVE` ngoài đội | chuyển `REGISTERED` — **kèm** soát mọi đường gọi (roster · cửa khẩn cấp · combo · lịch chạy) và lệnh gỡ về **trước** khi đổi | «14 duyệt kèm soát đường gọi» |
| 15 | FU-496 /user-view | hiện số CHÍNH THỨC (bộ FINAL), số từng model để bảng phụ — ảnh trước | «15 có» / «15 không» |
| 16 | FU-462 2 ảnh chụp DB cũ | **không dời**. 331 MB là kiểm kê **máy chủ**; máy dev chưa kiểm kê (việc riêng). Bản giữ độc lập + thử dựng lại là việc riêng. Thư mục tạm 8 KB chỉ xoá khi anh cho | «16 không dời, xoá tạm» |
| 17 | FU-537 cổng rút lại | giữ chế độ cảnh báo; bằng chứng mới 3.7 (e bắt 1/3 — xét thêm «SAI —» chữ hoa) trình cùng | «17 giữ» |
| 18 **(đổi)** | FU-533 · FU-285 · FU-318 | **rút «đóng cả ba».** Seed / cutoff / trôi đặc trưng còn liên quan **tính đúng và tái lập**, không chỉ nâng trúng ⇒ em phân loại từng mục rồi trình | «18 phân loại trước» |
| 19 | FU-154 · FU-155 | gỡ 2 tab trống — ảnh trước / sau | «19 gỡ» |
| 20 **(đổi cách ghi)** | cửa sổ bảo trì tháng 12 | 13/12 21:40–23:20 **chỉ là đề xuất**; em trình phiếu cài từng việc + rủi ro chung khi gom một lần khởi động lại; anh chọn ngày | «20 13/12» / ngày khác |
| 21 **(đổi)** | 1.721 script một-lần ở máy dev | **không xoá, không chuyển hàng loạt** lúc này; khi làm: soát tham chiếu động + khả năng tái lập + danh mục trước/sau | «21 để sau» |

**Mục theo dõi đổi trong phiên:**
- **FU-539** — hạn 12/12 ⇒ đề xuất 13/12: v2 cần phép trang cùng ngày tối nay trước khi trình cài.
- **FU-531** — đề xuất CHOT_1_SO rút, gộp vào bảng Q12.
- **FU-524** — rút khuyến nghị A.
- **FU-541** — căn cứ viết lại (RL-117).
- **FU-537** — thêm bằng chứng điểm mù.
- **FU-543 mới** (của em, hạn 16/12) — 19 miền-ngày bước 0 trượt.

**Chờ anh từ trước:** FU-462 (quá hạn 09/12) · FU-500 (quá hạn 09/12) — câu 16 · 13 ở bảng trên.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 12/12 02:35 «Xem tiếp dùm anh» (kèm bài TanPhatAI) | `docs/SO_TUONG_TAC_OWNER.md` · `chi_thi_1212/BAI_TANPHATAI_1212_NGUYEN_VAN.md` (kho riêng) |
| `CODE_DID` | bộ cào đua ba nguồn; xosodaiphat không soát ngày (thắng lượt ghi DB 5/21 miền-ngày); minhngoc giữ bảng không ngày; 10 phiếu + combo-no-token; trường decision không có danh sách nhãn; so cặp 1/21 \|z\| > 1,96, 0/21 Bonferroni | `scraper.py` · `main.py:9880-9888` · `gpt_analyzer.py:395-397 · :595 · :767` · `evidence/*_out.txt` |
| `DOC_SAID` | V11336 · V11341 «chặn sai ở gốc» · V11340 «tiền thật» / «khai trước» / «không cách nào» · V11339 «thay vì ×1,5» / «Không, trên 133 ngày» · bài TanPhatAI «theo chỉ thị của anh, P&L chỉ để xem trực quan» | REPORT_V11336 · V11339 · V11340 · V11341 (đã chèn ghi chú RL-117 → RL-120) · bài TanPhatAI mục 3 |
| ⚠ **ĐÍNH CHÍNH RL-121** (V11343) | «thắng lượt ghi DB 5/21 miền-ngày» ở hàng `CODE_DID` sai số — lượt GHI DB thật xosodaiphat 3/21 (lượt đầu 5/21 gồm 2 lượt thiếu đài bị cổng đếm đài chặn) | `fu539c2/dem_luot_ghi_db_out.txt` · RL-121 |
| **lệch** | `DOC_SAID` ≠ `CODE_DID` ở 4 nhóm câu của em ⇒ rút lại. `DOC_SAID` (bài TanPhatAI) ≠ `OWNER_SAID` ở câu P&L ⇒ chưa tìm thấy nguồn — nhờ TanPhatAI dẫn | — |

TanPhatAI cần làm: (1) ghi V11342 — RL-117 → RL-120 rút 4 nhóm câu ở V11336 · V11339 · V11340 · V11341 (ghi chú đã chèn cạnh câu sai, sổ rút lại 120 mục); 539c **v2** đủ ba nguồn thử 32/32, chưa cài, chờ phép trang xosodaiphat cùng ngày tối 12/12; FU-543 mới (19 miền-ngày không dựng lại được); bảng 21 câu mục 9 **thay** bảng V11341 · (2) đồng bộ «00 Current Control» trên Notion từ V11331 lên V11342 (việc của TanPhatAI — agent không ghi Notion, §57.1) · (3) câu «Theo chỉ thị của anh, P&L chỉ để anh xem trực quan… không là thước hay gate»: em không tìm thấy trong sổ tương tác / sổ quyết định, và QD-085 G6 đang dùng thước tiền để theo dõi tháng — nhờ dẫn nguồn (giờ + nguyên văn) hoặc rút câu · (4) theo dõi FU-539 tối 12/12: kết quả chụp trang cùng ngày (`CHUP_CUNG_NGAY`).
