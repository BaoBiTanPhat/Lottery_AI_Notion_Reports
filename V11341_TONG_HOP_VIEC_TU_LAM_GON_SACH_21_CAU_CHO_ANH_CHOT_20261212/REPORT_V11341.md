# V11341 — Rạng sáng 12/12: TỔNG HỢP cho owner — việc em tự làm tới đâu · hệ thống gọn sạch tới đâu · TOÀN BỘ việc chờ anh chốt kèm đề xuất để quyết nhanh (12/12/2026)

> Phiên: 12/12/2026 01:30 → 01:42 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (bộ đọc mục theo dõi chính thức `_v10958_fu_reader` · máy chủ CHỈ ĐỌC · đọc mã). Sửa trong phiên này: một dòng ghi chú sổ tay F05 + công cụ đo `fu525/dump_khop_bam.py` (máy dev) — **không** đổi mã đang chạy, số, chấm, quyền, giao diện.

## 1. Tóm tắt

- **Kiểm kê:** 36 mục theo dõi còn treo (bộ đọc chính thức, 0 mục mồ côi) — **13 mục chờ anh quyết** · 2 mục anh đã chủ động hoãn (FU-183 xem lại 26/02 · 1 mục hạ tầng anh hoãn tới 02/03) · **21 mục của em**.
- **Em tự làm — đêm nay:**
  - **FU-494 ĐÓNG** (đã gộp và đo xong trong FU-541);
  - **FU-516**: ghi hiểm hoạ «cửa khẩn cấp» vào sổ tay F05; phần còn lại là một câu anh quyết (mục 9, câu 14);
  - **FU-434**: đọc mã xong — giả thuyết «thêm dòng chẩn đoán cho nhánh hết giờ sẽ sinh dòng trùng» **SAI** (lượt chính thức hết giờ không bao giờ được ghi muộn vào bảng dự đoán; chỉ còn một dòng vết trong trace); còn soát bộ đếm «model có dòng» trước khi sửa;
  - **FU-263**: phần «tệp thừa lẫn trong cấu hình web đang bật» **đã sạch** (0 tệp); còn đồng bộ bản cấu hình lưu với bản đang bật — để cửa sổ bảo trì;
  - **công cụ dump prompt** (`fu525/dump_khop_bam.py`): sửa lỗi đè `ket_qua.json` (đã đè 2 lần 07/12 · 10/12) bằng chế độ GỘP — thử chặn 5/5.
- **Em tự làm — còn lại 19 mục, đều có kế hoạch:** 7 mục gộp vào **cửa sổ bảo trì tháng 12** (chờ anh chọn ngày) · 5 mục em làm trước 16/12 · 1 mục chờ lượt máy 14/12 08:10 · 1 mục trước 01/01 · 1 mục ảnh giao diện 14/12 · 4 mục đề xuất BỎ/ĐÓNG chờ anh gật (mục 9).
- **Gọn sạch:**
  - máy chủ **sạch về vận hành**: 0 dịch vụ hỏng · 0 lỗi · 0 Traceback 24 giờ · bộ tự kiểm 11/12 **28/28 OK** · ổ dùng 52% · bản chép DB hằng đêm chỉ giữ 3 bản gần nhất · lịch chạy 19 dòng (18 của dự án + 1 tác vụ gia hạn chứng chỉ của máy chủ — đã xác minh hợp lệ);
  - **chưa tinh gọn hết**: 2 ảnh chụp DB cũ 331 MB (FU-462 chờ anh) · cấu hình web hai bản lệch nhau · đường dẫn sâu không tự chuyển sang https (FU-267) · lối ghi tệp kiểu cũ (FU-324) · cấu hình chết (FU-488) · 2 tab trống (FU-154/155) · kho mã máy dev có **1.721 script một-lần** trong `web/backend` (máy chủ chỉ có 571 tệp) — không xoá bừa được vì là bằng chứng tái lập số đã công bố (RM-11); đề xuất dọn có cổng kiểm (mục 9, câu 20).
- **Chờ anh chốt:** 21 câu (gồm 13 mục chờ anh + các câu mới từ FU-516 · FU-496 · cửa sổ bảo trì · dọn kho · đề xuất đóng), mỗi câu có đề xuất của em + câu trả lời mẫu (mục 9). Câu **gấp nhất: FU-539 (hạn hôm nay)** — lỗi trang xskt đã có 2 ca thật, bản vá đã sẵn.

## 2. Owner yêu cầu gì (nguyên văn)

- 12/12/2026 ~01:30: *"Em em tự làm được tiến hành tới đâu đã xong hết chưa hệ thống đã tinh gọn , sạch sẻ , tươm tất hết chưa? việc chờ anh chốt gồm nữa gì tổng hợp chi tiết đầy đủ bao gồm cả đề xuất để anh quyết nhanh và đẩy báo cáo lên githubs dùm anh luôn nha em"*

## 3. Đào bới / phát hiện

1. **Kiểm kê mục treo** (`_v10958_fu_reader.treo_items`, ngày 12/12): 36 mục · quá hạn 2 (FU-462 · FU-500, hạn 09/12) · mồ côi 0. Phân loại theo khối mới nhất từng mục (bảng đầy đủ: mục 9).
2. **Soát gọn sạch** (`chi_thi_1212/soat_gon_sach_1212.py`, chỉ đọc): ổ 20G/39G (52%) · DB chính 1.125,8 MB · ảnh chụp DB cũ 2 tệp 331 MB · bản chép DB hằng đêm giữ 3 bản gần nhất · cấu hình web đang bật 1 tệp, 0 tệp thừa lẫn vào (FU-263 nửa đầu đã sạch); bản lưu và bản đang bật khác nhau (nửa sau FU-263) · lịch chạy 19 dòng; dòng 00:16 tên dạng mã băm = tác vụ gia hạn chứng chỉ của máy chủ (đọc nội dung + nhật ký «Successful»), không phải mã lạ · 0 dịch vụ hỏng · 0 dòng lỗi, 0 Traceback 24 giờ · bộ tự kiểm 11/12 28/28 OK.
3. **Kho mã (máy dev):** `web/backend` 2.066 tệp .py, trong đó 1.721 script một-lần dạng `_v1xxxx_*` (đo · cài · thử của từng version); 653 bản giữ trước khi sửa (thư mục riêng ở máy dev, cố ý không commit); `artifacts/v11056/d2_mn.json` bị bộ kiểm sổ quyết định sinh lại mỗi lần chạy (`_v11056_do_d2_mn.py`, không commit theo quy ước) · `artifacts_v11177_ui_patch.py` (bản vá 10/09, không commit theo quy ước).
4. **FU-434** (đọc `scheduler.py`): lượt chính thức hết giờ đi qua `_await_timed_model_call` (`:308-334`) ⇒ `future.cancel()` không dừng được luồng đang chạy, nhưng kết quả trả về sau đó **không ai đọc**: nhánh chính thức (`:4924-4941`) chỉ gọi `_process_ai_model_result`, ghi «TIMEOUT … skip model» rồi trả False — **không đăng ký ghi muộn**; cơ chế ghi muộn `_v10785_late_fill.register_timeout_call` chỉ dùng ở lane đo (`:7905-7918`, ghi `shadow_auto_eval` late=1 — lane đo đã dừng 02/12). `gpt_analyzer` không tự ghi bảng `predictions` (chỉ ghi dòng vết trace sau khi hãng trả lời). ⇒ thêm dòng chẩn đoán cho nhánh hết giờ **không** sinh dòng trùng; còn phải soát các bộ đếm coi «có dòng» là «có phiếu» (K8 · cảnh báo thiếu model) trước khi sửa — gộp cửa sổ bảo trì.
5. **FU-516:** sổ tay F05 đã cấm bật cửa khẩn cấp; thêm đúng điều mục yêu cầu: nếu bật sẽ gọi deepseek-reasoner + gemini-2.5-pro (gpt-5.4 bị chặn ở cách ly) mà không thêm phiếu.
6. **Công cụ dump:** `gop_ket_qua()` — giữ mục của miền khác cùng ngày, thay mục miền vừa dump, lượt trước ghi ở `luot_truoc`, ghi .tmp → fsync → replace; giữ tên tệp vì `ghep_payload.py` + script cũ đọc đúng tên. `chi_thi_1212/thu_gop_ket_qua_dump.py`: G1 MT rồi MB còn đủ 2 miền · G2 dump lại chỉ thay miền đó · G3 khác ngày ghi mới · G4 tệp hỏng không ngã · G5 bản cũ ghi đè (mù) ⇒ **5/5**.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ làm ngay việc không đổi gì đang chạy** (ghi chú sổ tay, công cụ máy dev, đóng mục đã gộp, cập nhật hiện trạng). Việc chạm máy chủ — dù không đổi số — gom vào **một** cửa sổ bảo trì có phiếu cài 6 mục, một lần khởi động lại (QD-086 C12 · PRJ-INSTALL-CHECKLIST-001); ngày do anh chốt.
- **Không xoá script một-lần hàng loạt:** nhiều script là bằng chứng tái lập số đã công bố và được cổng / tài liệu trỏ tới — xoá là gãy RM-11. Dọn phải có cổng «không ai trỏ tới» và chuyển vào thư mục lưu trữ, không xoá — trình anh.
- **Đề xuất từng câu ở mục 9** theo nguyên tắc: đúng / sạch / không thêm thử nghiệm nâng trúng (QD-085 G1); câu nào đổi số thì ghi rõ «đổi số ⇒ QD + phiếu cài».

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| kiểm kê + soát gọn sạch | — | `chi_thi_1212/soat_gon_sach_1212.py` (mới, chỉ đọc) | V11341 | `SOAT_GON_SACH=XONG` |
| sổ tay F05 | cấm cửa khẩn cấp chung chung | + ghi chú FU-516: bật cửa sẽ gọi 2 model ngoài đội, không thêm phiếu | V11341 | đọc lại dòng 32 |
| `fu525/dump_khop_bam.py` | ghi đè `ket_qua.json` | gộp theo miền, ghi an toàn | V11341 | `THU_GOP_KET_QUA=DAT` 5/5 |
| FU-494 | `MEASURED_BUT_NOT_FIXED` | `CLOSED_REPORT` — gộp FU-541 | V11341 | sổ theo dõi |
| FU-516 · FU-434 · FU-263 | như mục 3 | cập nhật hiện trạng + bước kế | V11341 | sổ theo dõi |
| mã đang chạy · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Bộ đọc chính thức: 36 mục treo, 0 mồ côi; mọi tiêu đề khối mới đúng một cụm «hạn».
- Thử chặn công cụ dump 5/5 (bản cũ mù ở G5).
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép soát gọn sạch đếm «1 dòng lỗi nhật ký 24 giờ» — thật ra là dòng chữ «No entries» bị đếm; đọc lại ⇒ 0 lỗi.
- Dòng lịch chạy tên dạng mã băm lúc đầu trông như mã lạ — đọc nội dung + nhật ký mới biết là tác vụ gia hạn chứng chỉ, hợp lệ (không kết luận từ tên — RM-10).

## 8. Gỡ về

- F05 và công cụ dump: bản giữ trước khi sửa nằm ở kho riêng (máy dev); tài liệu: `git revert` commit V11341. Máy chủ không đổi gì.

## 9. Theo dõi tiếp — TOÀN BỘ VIỆC CHỜ ANH CHỐT (đề xuất + câu trả lời mẫu)

Anh trả lời theo số câu, ví dụ: «1 duyệt · 2 duyệt · 3 A · 4 a · …». Câu nào đổi số / đổi giao diện em làm phiếu cài + ảnh trước khi cài.

| # | mục | việc | em đề xuất | anh trả lời mẫu |
|---|---|---|---|---|
| 1 | **FU-539 (hạn hôm nay)** | kết quả xổ: (a) sửa 6 ô DB sai — sửa tại chỗ giữ id + giờ ghi, công bố gốc 5/5 khớp · (b) đối soát D-1 tự động, chỉ cảnh báo · (c) soát ngày trang xskt — **2 ca thật** (21/09 MN/MT · 08/12 MB), thử chặn 11/11 + ca mới | **duyệt cả a · b · c**; c cài trước (rủi ro có ở mọi lượt cào) | «1 duyệt a b c» |
| 2 | FU-542 | 2 lỗi tiềm ẩn phía AI (cách ly tạm thời không hết hạn · cờ JSON / nhiệt độ 0 suốt tiến trình) — vế (i) sẵn, thử 7/7 | **duyệt sửa** (gộp chung lần khởi động lại với 539c) | «2 duyệt» |
| 3 | FU-524 | 3 lớp chỉnh điểm trong combo-super: PHASE 6 (đổi 0/15) · Knowledge Weights (combo 1/15, FINAL 0/15, lỗi «tuần học») · lọc nóng/lạnh (combo 9/15, FINAL 3/15) | **(A) gỡ cả ba** — không bằng chứng, nóng/lạnh đã gỡ khỏi prompt từ tháng 8; đổi số ⇒ QD + phiếu cài | «3 A» / «3 B giữ» / «3 C …» |
| 4 | FU-541 | phép cộng đuôi ĐB MT cùng ngày vào LSTM MB | **(a) giữ** — đúng bộ nguồn; chặn sai ở gốc bằng câu 1 | «4 a» |
| 4′ | ⚠ **ĐÍNH CHÍNH RL-117** (V11342) | «chặn sai ở gốc bằng câu 1» nói quá: 539c chỉ phủ nguồn xskt; xosodaiphat (không soát ngày, ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12) và minhngoc (giữ bảng không có ô ngày) vẫn hở; 539b chỉ cảnh báo sau khi ghi | (a) giữ như đang chạy trong lúc kiểm (không đổi số); câu 1 nay là 539c v2 đủ ba nguồn — REPORT_V11342 | — |
| 4″ | ⚠ **ĐÍNH CHÍNH RL-121** (V11343) | «ghi DB đầu tiên 5/21 miền-ngày» ở hàng 4′ sai số: lượt GHI DB thật xosodaiphat 3/21 (05/12 MN · 05/12 MB · 09/12 MB), xskt 15, minhngoc 3 — lượt đầu thiếu đài bị cổng đếm đài chặn | không đổi đề xuất (539c v2 vẫn phải phủ xosodaiphat) | — |
| 5 | FU-531 (Q12 nhóm A) | chữ prompt: A1 bỏ chữ «CHỐT HẠ» giữ nhãn máy · A2 một thang confidence · A3 số ví dụ phụ · A4 trỏ trường · A6 bỏ «số mạnh phổ biến» · A7 «lập luận mạnh nhất» · A8 ghi thước nền · A9 luật MB chỉ ở prompt MB · A10 lý do vào `main_reason` · A11 «giải nguồn» vào ĐIỀU KIỆN · A12 «loại bằng chứng» · A14 nhãn gói | **làm** A1 · A2 · A3 · A4 · A6 · A7 · A8 · A9 · A10 (b) · A11 · A12 · A14; **giữ** A5 · A13; **không** A15 | «5 theo đề xuất» hoặc nêu mã khác |
| 6 | FU-531 (Q12 nhóm D) | dữ kiện AI nhận: D1 đủ đài · D2 lịch sử đài đúng thứ · D3 câu giải nguồn · D4 thang strength → chất lượng bằng chứng (lớn nhất) · D5 nhãn từng ô · D6 bốn câu «đã đo» · D7 trần strength MB | **D1 a · D2 a · D3 b · D4 a (đợt riêng, sau cùng) · D5 c · D6 như phiếu · D7 giữ b** | «6 theo đề xuất» |
| 7 | FU-531 (mới, V11339) | nhãn «CHOT_1_SO» của claude (18/33 câu trả lời) bị tính ×1,0 thay vì ×1,5 | **tính như CHỐT** (đi cùng A1) — cho đúng, không phải để trúng hơn | «7 duyệt» |
| 7′ | ⚠ **ĐÍNH CHÍNH RL-119** (V11342) | «thay vì ×1,5» và đề xuất «tính như CHỐT» không có căn cứ: CHOT_1_SO không có trong hợp đồng prompt; «chốt 1 số» dùng cả cho bậc YẾU < 4; claude dùng nhãn này ở strength 3,4–6,4; tính ×1,5 đổi bạch thủ 0 ngày (R7) | rút đề xuất «tính như CHỐT»; thay: anh chọn cách chốt hợp đồng nhãn (liệt kê nhãn · suy từ strength · bỏ nhãn) — đổi số ⇒ QD — REPORT_V11342 | — |
| 8 | V11339 | cân lại phiếu AI / ML trong FINAL (6 phiếu phía ML gồm 2 bộ gộp lại 4 ML) | **giữ như QD-087** — đo 133 ngày không cách cân nào hơn ngẫu nhiên | «8 giữ» / «8 gộp smart-ml + smart-ensemble» |
| 8′ | ⚠ **ĐÍNH CHÍNH RL-120** (V11342) | «đo 133 ngày không cách cân nào hơn ngẫu nhiên» gán nhầm căn cứ: so cặp cùng tập ngày chỉ cho «chưa phân biệt được» (MT 10 phiếu ngang nhau z +2,09, không qua Bonferroni); căn cứ kỳ vọng là kiểm nguồn 7 năm QD-085 G1 | vẫn **giữ như QD-087** (không đổi số khi chưa có bằng chứng + QD) | — |
| 9 | FU-540 | xiên 2 ngày ghi đè bạch thủ MN | **giữ như nay** (0 ngày ghi đè từ 15/11; đổi = đổi số) | «9 giữ» |
| 10 | FU-529 (Q10) | hai lựa chọn chơi thêm: A 3 càng ×2 · B xiên ×2 · C không thêm vé | **C1 — không thêm vé, chỉ hiện** (thêm vé = thêm tiền cược ở kỳ vọng −2%) | «10 C1» |
| 11 | FU-538 | ảnh lịch sử /choi (thiếu đài · đính chính sau dò), phép máy 6/6 | **duyệt ảnh**, sổ đính chính dạng **tệp** | «11 duyệt, tệp» |
| 12 | FU-523 | ảnh v2 phần 1 — 4 khung, điều kiện ①–④ đã kiểm | **duyệt cả 4 khung** | «12 khung 1 2 3 4» |
| 13 | FU-500 | trang Cài đặt: khoá theo QD | **khoá các khoá đổi số / chữ prompt; để mở khoá giờ giấc vận hành** | «13 theo đề xuất» |
| 14 | FU-516 | 3 model token còn `ACTIVE` ngoài đội | **chuyển `REGISTERED`** cho khớp QD-087 (không đổi số, chặn gọi nhầm tốn tiền) | «14 duyệt» |
| 15 | FU-496 | /user-view mặc định hiện số của MỘT model | **hiện số CHÍNH THỨC (bộ FINAL)**, số từng model để bảng phụ — em làm ảnh trước | «15 có» / «15 không» |
| 16 | FU-462 | 2 ảnh chụp DB cũ (331 MB) + thư mục tạm 8 KB | **không dời** (dời gãy tái lập tổng kết 29/11) · **xoá** thư mục tạm 8 KB | «16 không dời, xoá tạm» |
| 17 | FU-537 | cổng rút lại phương án e đang chạy chế độ cảnh báo | **giữ cảnh báo thêm 2 tuần** rồi trình bật | «17 giữ» |
| 18 | FU-533 · FU-285 · FU-318 | kế hoạch B học lại (seed/cutoff) · so đóng băng vs học lại ML · công cụ canh trôi đặc trưng chưa từng lên máy chủ | **đóng cả ba** — thuộc mục tiêu nâng trúng đã đóng (QD-085 G1) / không đổi quyết định nào | «18 đóng» |
| 19 | FU-154 · FU-155 | 2 tab trống trên trang giám sát (dữ liệu chỉ ở máy dev, chưa từng lên máy chủ) | **gỡ 2 tab** — em gửi ảnh trước / sau | «19 gỡ» |
| 20 | cửa sổ bảo trì tháng 12 (QD-086 C12) | 7 việc của em, không đổi số: FU-263 đồng bộ cấu hình web · FU-267 chuyển https mọi đường dẫn · FU-324 lối ghi tệp an toàn dùng chung · FU-327 cổng nguồn rỗng cho G6 · FU-387 gỡ / ghi chú API deploy chết · FU-488 cấu hình chết · FU-434 dòng chẩn đoán nhánh hết giờ | **tối Chủ Nhật 13/12, 21:40–23:20**, phiếu cài từng việc, một lần khởi động lại | «20 13/12» hoặc ngày khác |
| 21 | kho mã máy dev | 1.721 script một-lần trong `web/backend` | **dọn sau khi xong các câu trên**: chỉ chuyển script không còn ai trỏ tới vào thư mục lưu trữ (có cổng kiểm), không xoá | «21 đồng ý» / «21 để sau» |

**Việc của em, không cần anh — hạn:** FU-493 thử F05 trên bản chép (13/12) · FU-429 phát lại nghiệm thu ghi đè MN (13/12) · FU-478 kiểm `bundle_version` cho G6 (trước 20/12) · FU-294 · FU-296 công cụ quét (16/12) · FU-496 ảnh giao diện (14/12) · FU-534 lượt máy thứ Hai 14/12 08:10 · FU-501 bản tin G6 (trước 01/01) · đối chiếu kết quả xổ với hai nguồn mỗi tối cho tới khi câu 1 (b) chạy tự động. Anh đã hoãn: FU-183 (xem lại 26/02) · 1 mục hạ tầng (hoãn tới 02/03).

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 12/12 ~01:30 «… tự làm được tiến hành tới đâu … tinh gọn, sạch sẻ, tươm tất hết chưa? việc chờ anh chốt … tổng hợp chi tiết đầy đủ bao gồm cả đề xuất … đẩy báo cáo lên githubs» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | 36 mục treo (13 chờ anh · 21 của em · 2 anh hoãn) · máy chủ 0 lỗi / 0 Traceback 24 giờ · tự kiểm 28/28 · ổ 52% · 1.721 script một-lần ở máy dev · F05 + công cụ dump sửa (5/5) | `evidence/soat_gon_sach_1212_cong_khai.txt` · `evidence/thu_gop_ket_qua_dump_out.txt` |
| `DOC_SAID` | FU-434 «luồng hết giờ bỏ lại có thể tự ghi ⇒ dòng trùng» — đọc mã: KHÔNG ghi bảng dự đoán (chỉ trace) ⇒ ghi lại trong sổ · FU-263 «dọn bản thừa trong cấu hình web» — nửa đầu đã sạch | `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi V11341 — kiểm kê 36 mục treo: 13 chờ anh (bảng 21 câu có đề xuất + câu trả lời mẫu ở mục 9, gấp nhất FU-539 hạn 12/12), 21 của agent (FU-494 đóng gộp FU-541; FU-516 ghi F05 + chờ anh câu 14; FU-434 giả thuyết dòng trùng sai; FU-263 nửa đầu sạch; 7 việc chờ anh chọn ngày cửa sổ bảo trì — đề xuất 13/12 21:40); máy chủ sạch về vận hành, còn tồn ở mục 1; công cụ dump sửa gộp 5/5. Mã đi trước tài liệu: không.
