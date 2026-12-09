# V11334 — Tối 09/12: FU-541 ca MB 19/11 đủ ba lớp — ML (meta / xgb / rf) phát lại bước 0 trùng 3/3, đuôi đúng KHÔNG đổi phiếu; AI: prompt có ĐB Bình Định sai (lời model khớp 12/12), phiếu AI không quyết định thẻ thật; FINAL K3 = 87 (09/12/2026)

> Phiên: 09/12/2026 19:10 → 20:44 · (tiếp sau V11333; không có lời owner mới sau 12:00) · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (phát lại trên máy chủ chỉ đọc trong thư mục tạm + bản chép DB đồng bộ 18:50 + đọc câu trả lời AI đã lưu). Không cài, không ghi máy chủ, không gọi AI, không đổi cách chọn số.

## 1. Tóm tắt

- **Lớp ML MB 19/11 (meta-learning · xgboost · random-forest) — đã đo, KHÔNG đổi phiếu.** Lượt 17:30:19 có đọc đuôi MT cùng ngày (vết `include_same_day_cross=True`, `fresh_cross_tails_sample ['83', '87', '08']` ở cả 3 dòng) và cũng dính **FU-506** (điểm thống kê tính bằng trọng số MN — giải ngược: chỉ giả thuyết «rò MN» khớp đủ cả 3 model). Phát lại trên máy chủ (mã 3770ef7 · model bản chụp trước học lại 22/11 · ép trọng số MN): **bước 0 trùng 3/3** (số + xác suất 4 chữ số). Sửa Bình Định đúng 93 ⇒ **không model nào đổi**, xác suất trùng — vì 83 và 93 đều **không nằm trong 20 ứng viên** của ba model.
- **Lớp AI MB 19/11 — prompt có ĐB Bình Định SAI** (bằng chứng gián tiếp nhưng chặt: glm-5.1 chép lại khối dữ liệu Bình Định / Quảng Bình / Bình Thuận, **khớp giải đã lưu 12/12 giá trị**). gemini-2.5-flash giữ 83 làm số thứ hai và nêu «MT(D) Bình Định» trong lý do; glm-5.1 loại 83 (glm bị loại theo chất lượng, không bỏ phiếu); gpt-oss-120b không nhắc MT(D). Không gọi lại AI ⇒ không biết AI chọn gì với dữ liệu đúng. **Độ nhạy:** bỏ số 83 khỏi phiếu gemini ⇒ thẻ FINAL thật và thẻ K3 **đều không đổi**.
- **FINAL K3 (LSTM + ML theo đuôi đúng; AI · combo-super · luật giữ như lưu):** bước 0 khớp; phiếu ML không đổi ⇒ **K3 = K1**: bạch thủ **87** · lô 2 87 · 45 · xiên 3 87 · 45 · 32 · 3 càng 687 (thật: 83 · 83 · 45 · 83 · 45 · 32 · 583). **Thẻ thật đổi khi CHỈ đổi phiếu LSTM + smart-ensemble** ⇒ trên ca 19/11, đường **đã chứng minh** đưa dữ liệu MT sai vào thẻ FINAL MB là phép cộng liên miền của LSTM; lớp ML không đổi; lớp AI: phiếu 83 của gemini không quyết định thẻ, còn AI chọn gì với dữ liệu đúng thì **không đo được**. 83 · 87 đều không về (một ngày — dữ kiện).
- **Chưa giải thích (ghi để không ai tưởng là đã rõ):** theo mã dựng prompt 3770ef7, 83 với dữ liệu đã lưu = **FULL_SPENT** (có ở MN(D) lẫn MT(D)), với dữ liệu đúng = PARTIAL_SPENT — hai AI lại viết «PARTIAL_SPENT». Cần dựng lại prompt khớp băm.

## 2. Owner yêu cầu gì (nguyên văn)

Phiên này không có lời owner mới. Việc làm theo các lời trước:

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 09/12 ~12:00 | *"Xem dùm anh"* (kèm bài TanPhatAI thứ ba — audit MB, phản thực tế 19/11) | YÊU_CẦU |
| 08/12 ~19:16 | *"Tới tời điểm hieenh tại có phát hiện , chốt được gì không em? xử lý cho xong đi em, mấy ngày nay MT và MN thì còn được được MB vẫn tệ quá tệ"* | YÊU_CẦU |
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* (⇒ QD-100) | YÊU_CẦU |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU |

## 3. Đào bới / phát hiện

PRJ-SELECTION-WINDOW: mọi phép dưới đây là **một ngày** (MB 19/11) — phản thực tế có nhãn, không chấm trúng / trượt, không phải phép đo cách chọn (QD-085 G1).

**(1) Ba lượt ML 17:30:19 dùng trọng số điểm thống kê nào** (`chi_thi_0912/doi_chieu_thong_ke_ml_1911.py` — máy dev, mã 3770ef7 `statistical_analyzer` thật, bản giả `weight_optimizer` đọc đúng `app_settings` của ảnh chụp; so điểm `stat_score` 5 số đã lưu + `stat_only_top`):

| giả thuyết | meta-learning | xgboost | random-forest |
|---|---|---|---|
| học được của MB (đường thường) | lệch 5/6 | 5/6 | 5/6 |
| **bị thay — trọng số MN [0,2 · 0,5 · 0,1 · 0,2]** | **0/6** | **0/6** | **0/6** |
| bị thay — trọng số MT | 6/6 | 6/6 | 6/6 |
| mặc định (không nạp) | 6/6 | 6/6 | 6/6 |

⇒ cùng cơ chế **FU-506** như lượt LSTM 17:30:16 (V11333): lượt MB 17:30 ngày 19/11 dính trọng số MN ở **cả bốn model** (LSTM + 3 ML). 20 ứng viên (top-20 thống kê, giả thuyết khớp): 27 · 54 · 32 · 29 · 36 · 67 · 15 · 42 · 03 · 45 · 69 · 80 · 85 · 91 · 09 · 17 · 76 · 92 · 50 · 79 — **không có 83, không có 93**.

**(2) Phát lại ba model ML trên máy chủ** (`chi_thi_0912/phat_lai_ml_mb_1911.py` — chỉ đọc, thư mục tạm đã xoá, «còn sót: False»): mã = toàn bộ `web/backend` tại 3770ef7 (commit có hiệu lực lúc 19/11 17:30); model = 3 model MB trong bản chụp `20261122_020000__pre_retrain` (bản đang phục vụ 19/11); ép trọng số MN; bản chép DB bỏ 132 dòng (sau 19/11 + MB 19/11), 0 dòng MN / MT 05 → 19/11 ghi lại sau 17:30:19; bản «đúng» sửa đúng 1 dòng (Bình Định 690583 → 690593); «hôm nay» cố định 19/11 17:30:19; chặn mạng.

| model | đã lưu (top-5 · xác suất) | bước 0 (đuôi sai 83) | đuôi đúng 93 — PHẢN THỰC TẾ |
|---|---|---|---|
| meta-learning | 32 0,6088 · 76 0,5563 · 29 0,4845 · 79 0,4429 · 42 0,4402 | **TRÙNG** | không đổi (số + xác suất) |
| xgboost | 50 0,532 · 85 0,4517 · 76 0,451 · 79 0,429 · 36 0,4279 | **TRÙNG** | không đổi |
| random-forest | 50 0,4766 · 85 0,4683 · 79 0,4631 · 32 0,4574 · 09 0,4539 | **TRÙNG** | không đổi |

**(3) Vì sao không đổi — đọc mã 3770ef7 + vết** (`chi_thi_0912/vet_ml_ai_mb_1911.py` mục B): ba dòng có khối `_v68_traceability` (`include_same_day_cross=True`, `trigger_region='MT,MN'`) — `scheduler.py:2049-2056` chỉ ghi khối này khi cờ bật. Đặc trưng liên miền `meta_data_collector._get_cross_region_momentum` (dòng 205–292) đếm đuôi **mọi giải** MT trong tối đa 35 dòng gần nhất (MT(D) được tính vì MT xổ trước MB), chuẩn hoá theo số đếm lớn nhất; nó là đặc trưng nặng nhất của meta-learning (15,2) và random-forest (11,9) — nhưng chỉ được tính **cho từng ứng viên**. 83 · 93 không phải ứng viên ⇒ đổi 83 → 93 không chạm đặc trưng của số nào được xét; xác suất top-5 trùng tới 4 chữ số ⇒ số đếm lớn nhất cũng không đổi. **Ngày khác:** nếu đuôi sai nằm trong 20 ứng viên hoặc đổi số đếm lớn nhất thì lớp ML có thể đổi — phép này không nói gì về ngày khác.

**(4) Lớp AI — câu trả lời đã lưu** (`chi_thi_0912/trich_ai_mb_1911.py`, chỉ đọc; chưa dựng lại prompt):

| model (giờ) | phiếu | điều model viết (nguyên văn) | bỏ phiếu FINAL |
|---|---|---|---|
| glm-5.1 (17:31:19) | 27 · 75 | chép lại «Bình Định: DB=83, G8=66, G7=38, G5=00, G1=54, G2=76» · «Quảng Bình: DB=87, G8=02, G7=72, G5=93» · «Bình Thuận: DB=63, G8=83»; loại 83: «PARTIAL_SPENT ở MT(D) hôm nay, dù là Python #1 (score 19)» | không (loại theo chất lượng) |
| gemini-2.5-flash (17:31:03) | 27 · **83** | lý do giữ 83: «Là đề xuất hàng đầu từ Python (score=19)» · «Xuất hiện ở Giải ĐB của MN(D) Bình Thuận và MT(D) Bình Định (khiến nó trở thành 'PARTIAL_SPENT' cho MB)» · đảo gương 83↔38 | có |
| gpt-oss-120b (17:31:04) | 45 · 86 | 83 trong danh sách suýt chọn: «High‑score tail in MB statistics, but no direct source/prize evidence» — không nhắc MT(D) | có |

- Khối glm-5.1 chép lại **khớp giải đã lưu 12/12 giá trị** (Bình Định ĐB 690583 · G8 66 · G7 638 · G5 2200 · G1 08554 · G2 64876; Quảng Bình ĐB 903587 · G8 02 · G7 072 · G5 1093; Bình Thuận ĐB 005163 · G8 83) ⇒ prompt MB 17:31 chứa ĐB Bình Định **sai**. Đây là lời model (bằng chứng gián tiếp), không phải bản prompt.
- gemini nói nhầm giải: ở Bình Thuận 83 là **giải 8**, không phải ĐB. Với dữ liệu đúng, 83 vẫn có ở MN(D) (Bình Thuận giải 8).
- **Mức «đã tiêu» theo mã** (`vet_ml_ai_mb_1911.py` mục C — chạy đúng ba hàm của `gpt_analyzer.py` bản 3770ef7, tách bằng AST): 83 với dữ liệu đã lưu **FULL_SPENT** (MN + MT), với dữ liệu đúng PARTIAL_SPENT (MN); 93 FULL_SPENT cả hai (Quảng Bình G5 1093 + MN); 87 FULL_SPENT cả hai; 08 PARTIAL_SPENT cả hai. Hai AI viết 83 «PARTIAL_SPENT» — **lệch với mức mã tính cho dữ liệu đã lưu, chưa giải thích được**: khối chống bẫy chỉ liệt kê top-10 ứng viên luật (83 có trong đó không — chưa biết), hoặc AI tự suy, hoặc mã đang phục vụ khác bản kho — chỉ dựng lại prompt khớp băm mới phân biệt được.

**(5) Thẻ FINAL — kịch bản K3** (`chi_thi_0912/phan_thuc_te_final_mb_1911_k3.py`; bộ dựng `p3_chung` = bản sao `main.py`):

Bước 0: bộ dựng ra đúng thẻ đã lưu; smart-ensemble dựng lại khớp 10/10 thứ hạng đã lưu; smart-ml khớp 7/7; phiếu meta / xgb / rf đã lưu (cột `main_numbers` 2 số + `analysis_text` 5 số) = phần «cũ» của phép phát lại.

| phiếu | K0 thật | K3 — LSTM + ML theo đuôi đúng |
|---|---|---|
| lstm | 83 · 87 | 87 · 08 |
| meta-learning | 32 · 76 | 32 · 76 |
| random-forest | 50 · 85 | 50 · 85 |
| smart-ensemble | 83 · 32 | 87 · 32 |
| smart-ml | 85 · 79 | 85 · 79 |
| AI · combo-super | như lưu | như lưu |

| thẻ | K0 thật | K3 |
|---|---|---|
| bạch thủ | 83 | **87** |
| lô 2 | 83 · 45 | 87 · 45 |
| xiên 2 | 83 · 45 | 87 · 45 |
| xiên 3 | 83 · 45 · 32 | 87 · 45 · 32 |
| 3 càng | 583 | 687 |

Danh sách bỏ phiếu MB 19/11 (`vet_ml_ai_mb_1911.py` mục A): 83 được bầu bởi lstm (số đầu) · smart-ensemble (số đầu) · gemini-2.5-flash (số thứ hai); loại theo chất lượng: glm-5.1 · xgboost. **Độ nhạy:** bỏ số 83 khỏi phiếu gemini ⇒ thẻ K3 không đổi **và thẻ thật K0 cũng không đổi** ⇒ phiếu AI (đã thấy ĐB sai) không quyết định thẻ thật ngày đó; thẻ thật chỉ đổi khi đổi phiếu LSTM + smart-ensemble.

**(6) Gộp ca 19/11 — dữ liệu MT sai đi vào MB qua ba lớp:**

| lớp | có thấy ĐB sai | đổi phiếu / thẻ ngày đó | căn cứ |
|---|---|---|---|
| LSTM (+0,05 liên miền) | có | **có** — LSTM 83 · 87 (đúng: 87 · 08) ⇒ smart-ensemble ⇒ bạch thủ FINAL 83 (đúng: 87) | V11331 · V11333 (bước 0 10/10) |
| ML meta / xgb / rf | có (`include_same_day_cross`) | **không** — 83 · 93 ngoài 20 ứng viên | (1) (2) (3) |
| AI 3 model | có (prompt chứa giá trị sai) | phiếu gemini có 83 nhưng **không quyết định thẻ**; AI chọn gì với dữ liệu đúng: không đo được | (4) (5) |
| combo-super | phần ML không đọc MT(D) (`combo_super.py:983-994` bản 3770ef7 không truyền cờ); phần AI không gọi lại | không xét | đọc mã |

## 4. Hướng xử lý và vì sao chọn

- Ép trọng số MN khi phát lại ML: đối chiếu trên máy dev cho thấy chỉ giả thuyết đó khớp đủ — không ép thì bước 0 chắc chắn lệch và phép phản thực tế vô nghĩa (RM-11).
- Phát lại trên máy chủ, không trên máy dev: máy dev thiếu xgboost / sklearn đúng phiên bản; thư mục tạm, chỉ đọc DB gốc qua bản chép, xoá khi xong (kiểm «còn sót: False»), sau khung chấm 20:00 · 20:20.
- Giữ phiếu AI như lưu (cấm gọi AI) và đo **độ nhạy** thay cho phản thực tế ở lớp AI — trả lời được câu «phiếu AI có quyết định thẻ không» mà không đoán AI sẽ chọn gì.
- Thứ tự phần giao smart-ml: bản thật lặp theo thứ tự set; tập giao K3 trùng tập đã lưu ⇒ dùng đúng thứ tự đã lưu (cùng tiến trình, cùng hạt băm), không giả định.
- Không mở FU mới: mọi việc nằm trong FU-541 (đang mở) và FU-506 (đã sửa 02/12 — chỉ thêm ca 19/11 ở cả 4 model).

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| trọng số ML lượt 17:30:19 ngày 19/11 | chưa biết | trọng số MN (FU-506) — 0/6 chỗ lệch cả 3 model | V11334 | `doi_chieu_thong_ke_ml_1911_out.txt` |
| phát lại meta / xgb / rf MB 19/11 | chưa phát lại (V11331 giữ như lưu) | bước 0 trùng 3/3; đuôi đúng ⇒ không đổi | V11334 | `phat_lai_ml_mb_1911_out.txt` (+ `.json`) |
| vết ML · danh sách bỏ phiếu · mức đã tiêu theo mã | đọc tay rời rạc | gom vào script tái lập | V11334 | `vet_ml_ai_mb_1911_out.txt` |
| lời AI về MT(D) / 83 | «chưa biết do khối MT(D) hay không» | 6/6 mẩu trích + khối chép lại khớp 12/12 giá trị | V11334 | `trich_ai_mb_1911_out.txt` |
| FINAL phản thực tế 19/11 | K1 (chỉ lớp LSTM) | K3 (LSTM + ML) = K1; độ nhạy phiếu gemini: K0 · K3 không đổi | V11334 | `phan_thuc_te_final_mb_1911_k3_out.txt` |
| hồ sơ audit MB | mục 5 (V11332 · V11333) | thêm mục 6 «Cập nhật tối 09/12 (V11334)» (trước / sau / phiên bản) | V11334 | `chi_thi_0912/AUDIT_MB_0912.md` |

## 6. Cổng kiểm

- Không cài (không áp dụng phiếu cài). Máy chủ: chỉ đọc + thư mục tạm của lần phát lại (đã xoá, kiểm «còn sót: False»); chạy 20:31 (ngoài khung cấm, sau lượt chấm 20:00 · 20:20).
- Bước 0 bốn phép: ML 3/3 (số + xác suất) · bộ dựng FINAL (thẻ đã lưu) · smart-ensemble 10/10 · smart-ml 7/7.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bộ dựng K3 lần đầu báo bước 0 «KHÁC» ở phiếu ML — không phải lệch thật: em so danh sách 5 số (`analysis_text.main_numbers`) với cột `predictions.main_numbers` chỉ giữ **2 số** (phiếu bầu). Sửa phép so: so cả hai nơi, đúng độ dài từng nơi.
- Lần chạy thứ hai, phiếu smart-ml K3 ra 50 · 85 dù đầu vào xgboost / random-forest không đổi — do em xếp phần giao theo thứ tự xgboost, trong khi bản thật lặp theo thứ tự set (lưu 85 · 79 · 50). Sửa: tập giao trùng tập đã lưu ⇒ dùng đúng thứ tự đã lưu. Thẻ FINAL K3 giữa hai lần chạy không đổi, nhưng phiếu smart-ml lần đó sai.
- Câu «83 · 93 không nằm trong ứng viên ML» ban đầu em kiểm trên trường `predictions` của `analysis_text` — trường đó chỉ là 5 số đầu ra, không phải 20 ứng viên. Sửa: ghi 20 ứng viên từ phép đối chiếu (giả thuyết khớp) rồi mới kết luận.
- Lệnh đọc cột `province` của `lottery_results` sai tên (bảng dùng `station`) — đọc `PRAGMA table_info` rồi làm lại.
- `cd` trong Bash lại đổi thư mục làm việc một lần — trả về gốc kho trước các lệnh sau.

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (script đo + tệp kết quả + tài liệu, chỉ ở máy dev). Thư mục tạm trên máy chủ đã xoá trong chính lần chạy.

## 9. Theo dõi tiếp

- **FU-541** (hạn 13/12) còn: prompt AI MB 19/11 dựng lại khớp băm (kèm câu «PARTIAL_SPENT» / điểm «Python 19» của 83 — ở mục 3 (4)) · prompt AI MT có khối MN(D) không (dump 10/12 ~16:45, chỉ đọc) ⇒ rồi trình anh (a) giữ · (b) tắt phép cộng liên miền ở LSTM (đổi số ⇒ phiếu cài + mã QD, sau 18:45) · (c) gắn nhãn trên /du-doan (ảnh duyệt trước — QD-086 C4).
- **FU-524** (hạn 13/12): Q7 lượt 10/12 sau lượt chấm 18:45 ⇒ đủ 5 ngày ⇒ trình anh.
- **Chờ anh:** FU-539 (hạn 10/12) «FU-539a duyệt sửa» / «FU-539b dựng» · FU-462 (hạn 09/12) «FU-462 không dời» / A / B / C · FU-500 (hạn 09/12) duyệt ảnh khung ④ + nhóm khoá API · FU-531 A/D · FU-538 · FU-540 · FU-523 · FU-533 · FU-537.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 09/12 ~12:00 «Xem dùm anh» (audit MB, phản thực tế 19/11) · 08/12 ~19:16 «… xử lý cho xong đi em …» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | lượt MB 17:30 ngày 19/11: meta / xgb / rf đọc MT(D) (vết) nhưng không đổi phiếu khi sửa ĐB Bình Định (phát lại bước 0 3/3); cả 3 dùng trọng số MN (FU-506); prompt AI 17:31 chứa ĐB sai (lời glm-5.1 khớp 12/12); thẻ thật đổi khi chỉ đổi phiếu LSTM + smart-ensemble, bỏ phiếu 83 của gemini thì không đổi | `evidence/phat_lai_ml_mb_1911_out.txt` · `evidence/doi_chieu_thong_ke_ml_1911_out.txt` · `evidence/vet_ml_ai_mb_1911_out.txt` · `evidence/trich_ai_mb_1911_out.txt` · `evidence/phan_thuc_te_final_mb_1911_k3_out.txt` |
| `DOC_SAID` | hồ sơ audit MB (V11331) mục 1 dòng 3 «tác động lên số chọn chưa đo» · dòng 5 «chưa biết do khối MT(D) hay không» — nay đã đo / có bằng chứng, ghi ở mục 6 (trước / sau). LỆCH còn treo: mức «đã tiêu» của 83 theo mã (FULL_SPENT) ≠ lời AI («PARTIAL_SPENT») — chưa giải thích | `evidence/AUDIT_MB_0912.md` mục 6 |

TanPhatAI cần làm: ghi V11334 — FU-541 ca MB 19/11 đủ ba lớp: (1) meta / xgboost / random-forest lượt 17:30:19 đọc MT(D) và dùng trọng số MN (FU-506, cả 4 model của lượt MB 17:30 ngày đó dính FU-506); phát lại bước 0 trùng 3/3, sửa ĐB Bình Định đúng ⇒ không đổi phiếu (83 · 93 ngoài 20 ứng viên); (2) prompt AI MB 17:31 chứa ĐB Bình Định sai (glm-5.1 chép lại khớp 12/12 giá trị), gemini giữ 83 nêu MT(D); bỏ 83 khỏi phiếu gemini ⇒ thẻ thật không đổi; (3) FINAL K3 = K1 (bạch thủ 87) — thẻ thật đổi khi chỉ đổi phiếu LSTM + smart-ensemble (đường đã chứng minh; AI chọn gì với dữ liệu đúng: không đo được). Còn treo: prompt khớp băm (câu «PARTIAL_SPENT» lệch mức mã tính FULL_SPENT) · prompt MT khối MN(D) 10/12 ⇒ trình anh (a)/(b)/(c). Không có mã đi trước tài liệu.
