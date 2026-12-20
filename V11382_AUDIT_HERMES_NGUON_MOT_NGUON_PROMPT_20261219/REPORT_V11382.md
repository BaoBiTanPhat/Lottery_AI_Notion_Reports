# V11382 — AUDIT ĐỌC TOÀN BỘ BÁO CÁO HERMES · TRẢ LỜI H0157 + Q1–Q19 · PHÁT HIỆN LỖ HỔNG «MỘT NGUỒN» CỦA `lottery_results`

## Bổ sung đính chính 20/12/2026 · H0160-CC và V11389

Rút lại phần khẳng định về nội dung yêu cầu gửi AI và đầu ra giả định trong phần đối chiếu Bình Định 17/12 của bản ngày 19/12/2026. Giữ nguyên các dòng gốc bên dưới.

> **Tác động, tách hai kịch bản:** trên ngày 17/12 **không một ô chấm nào đổi** (số `44` mà các model MT trúng đến từ **giải bảy `444`**, độc lập với ĐB; không model nào của hai bên chọn `27` hay `72`). Thứ **có** đổi: (a) số LSTM MB 17/12 được chấm (`27 · 37`) **chính là** hai đuôi ĐB MT cùng ngày ⇒ kịch bản B sẽ cho `72 · 37`; (b) mọi cửa sổ tần suất 30/180 ngày chứa 17/12. FINAL MB 17/12 (`61`) **không đổi** dù bỏ hẳn phần điểm LSTM.

**Bằng chứng mới.** Bản lưu ghi 443427. [Bản công bố Bình Định ngày 17/12](https://xosobinhdinh.com.vn/xo_so/ket-qua-xo-so-truyen-thong-ngay-17-12-2026/) ghi 443472. Sổ chạy lúc 17:30:01 có ba đuôi 27, 66, 37. LSTM miền Bắc từ 57–06 sang 27–37 lúc 17:30:06. Không có bằng chứng gốc xác nhận toàn nội dung yêu cầu AI, cũng chưa có kết quả phát lại để khẳng định sẽ ra 72–37. Khi giữ cố định phiếu MT, thay riêng giải đó trong bộ nhớ không đổi trạng thái năm sản phẩm FINAL của MT ngày ấy. Không suy kết quả này cho hệ thống nếu thay đầu vào từ đầu.

**Ảnh hưởng đến quyết định.** Không tìm thấy quyết định triển khai dựa trên các câu đã rút. Không dùng chúng để dự báo ảnh hưởng của việc sửa nguồn hoặc đếm nguồn độc lập. Đối chiếu [H0160-CC](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/main/HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/REPORT_H0160-CC.md) và [phép kiểm tái lập](https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/main/V11389_KIEM_NGUON_VA_BANG_HOC_WEBAPP_20261220/TAI_LAP.md).

## Đính chính ngày 20/12/2026 · H0159-CC và V11384

Rút lại các khẳng định dưới đây của báo cáo 19/12/2026 về tháng 10 MB. Giữ nguyên văn để truy vết.

> ⇒ **T10/2026 MB (z +3,17) chạy cùng `PB-20.1` và cùng roster 11/11 như T9 và T11** ⇒ **prompt và roster không giải thích được**. Với 27 phép so, ngưỡng hiệu chỉnh ≈ z 2,9–3,2 ⇒ đọc tiết kiệm nhất là **dao động**.

**Kết quả đối chiếu.** Cùng nhãn PB-20.1 không chứng minh cùng nội dung hay cùng thành phần. Bản ACTIVE ở MB ghi model_count trong tháng 9 từ 9 đến 15, tháng 10 từ 9 đến 11, tháng 11 từ 7 đến 11. Con số này đo số model trong bản lưu, khác danh sách được phép chạy. Không kết luận từ một khoảng ngưỡng xấp xỉ có chứa chính giá trị đang xét. Chưa đủ bằng chứng xác định nguyên nhân tháng 10.

[Truy vấn và cách kiểm](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/KIEM_TRA.md) · [Lịch theo ngày](../HERMES_REPORTS/H0159-CC_TRA_LOI_H0156_DOT2_20261220/evidence/A2.csv). **Quyết định liên quan** gồm cách giải thích kết quả tháng 10 và đề xuất theo dõi lịch sử. Không tìm thấy quyết định đổi model, lịch hay số dựa riêng vào các câu trên. Giữ nguyên trạng thái vận hành.


**Ngày:** 19/12/2026 (00:50 → 02:5x giờ VN) · **Loại:** AUDIT, **không đổi mã, không cài, không đổi số**
**Dòng báo cáo:** `V` = webapp. Phần trả lời Hermes nằm ở **`H0158-CC`** (dòng H, theo H0110 · H0157 dặn *«phần WebApp riêng theo quy ước V»*).
**Mã đang phục vụ:** HEAD `75a392c` (17/12 20:42) — **không có commit nào trong phiên này**.

---

## 1. TÓM TẮT MỘT ĐOẠN

Owner giao đọc **toàn bộ** báo cáo Hermes rồi dựa vào cấu trúc nền tảng sẵn có để phân tích · đánh giá · trả lời các câu hỏi Hermes đặt ra, với vai trò **kiểm soát / tra soát / đề xuất — cấm xử lý code fix trên VPS Hermes**. Em đọc **46 báo cáo Hermes** (H0110–H0150 + H0151–H0157 Hermes công bố trong lúc phiên đang chạy), trang Notion «Hermes — Nghiên cứu, học tập và đối chứng», mã webapp đang phục vụ và hồ sơ V11360/V11381, rồi trả lời gói **H0157** cùng **Q1–Q19** bằng báo cáo công khai **`H0158-CC`**. **Phát hiện nặng nhất thuộc về WEBAPP, không phải Hermes:** giá trị ĐB Bình Định 17/12 (`443427`) mà Hermes nghi lệch đến từ **một nguồn duy nhất, không có nguồn nào đối chiếu chéo** (`scraper.log`: `candidates=[('xskt', 3, 0)]`), **chưa từng bị sửa**, và **4/7 lượt cào ngày 17–18/12 đều chỉ một nguồn**; DB **không lưu cột nguồn** và **không có bảng lịch sử sửa** ⇒ ghi đè không để lại vết. Ba con số chính khác: prompt webapp **không đổi gì từ 03/12** (`PB-22.0`), **nguyên văn prompt không được lưu ở bất kỳ đâu** (chỉ băm + nhãn), và tháng 10/2026 MB (z +3,17) chạy **cùng prompt, cùng roster** như tháng 9 và 11 ⇒ prompt không giải thích được. Phiên **không đổi** một dòng mã, một con số hay một mốc lịch nào.

---

## 2. OWNER YÊU CẦU GÌ — nguyên văn + giờ

**Prompt chính (19/12 ~00:5x):**
> «nhiệm vụ của em là đọc toàn bộ các báo cáo hermes và dựa vào cấu trúc nền tảng của hệ thống có sẵn phân tích đánh giá trả lời các câu hỏi mà agenr hermes đưa ra dùm anh nhé, chú ý vai trò của em đối với nền tảng hermes là kiểm tra kiểm soát tra soát phân tích đánh giá và đề xuất không được xử lý code fix đối với vps nền tảng hermes nha em , đọc tài liệu notion , code của webapp em đang quản trị , báo cáo của em đang xử lý quản trị và báo cáo của agent hermes tất cả có trong githubs repoort đó em.»

**Yêu cầu trực tiếp trong phiên (19/12 ~02:4x, qua bảng chọn):**
> việc tiếp theo: **«Chưa làm gì thêm, để anh đọc báo cáo trước»** · chuỗi nâng version: **«Có — chạy đủ chuỗi, cấp số V mới cho phiên audit này»**

Đã ghi vào `docs/SO_TUONG_TAC_OWNER.md` **trong cùng phiên** (APPEND-ONLY, 209.611 → 211.420 ký tự) theo `PRJ-INTERACTION-LEDGER-001`.

**Gói Hermes gửi kèm:** `H0157_HERMES_GUI_CLAUDE_CODE.md` — yêu cầu kiểm toán **chỉ đọc**, 4 mục; cộng Q1–Q9 (H0146), Q10–Q15 (H0147), Q16–Q19 (H0148), và câu mở H0135/H0136.

---

## 3. ĐÀO BỚI / PHÁT HIỆN — liệt kê ĐỦ, kể cả phép đo ra kết quả âm

### 3.1 Đã đọc những gì

| nguồn | lượng | cách đọc |
|---|---|---|
| Báo cáo Hermes | **46** (H0110–H0150 bản 18/12 + H0151 · H0151B · H0152–H0157 công bố trong phiên) | đọc toàn văn |
| Notion | trang «Hermes — Nghiên cứu, học tập và đối chứng» (sửa cuối 17/12 15:30) | `API-retrieve-page-markdown` — **chỉ đọc**, §57.1 |
| Mã webapp | prompt · TOTAL · ML · scraper, 4 bản đồ mã song song | đọc tệp, HEAD `75a392c` |
| DB máy chủ webapp | `lottery_results` 16–18/12 · `predictions`/`final_bundles` 18/12 · `scraper.log` · `journalctl` 17–18/12 | `sqlite3 mode=ro`, **không ghi gì** |
| `prediction_trace.jsonl` | 8.241 dòng, dải 01/06 → 12/12/2026 | bản đồng bộ 12/12 |
| Hồ sơ V | V11360 · V11367 · V11371 · V11381 (gồm `do_lich_su_total_20260914_20261217_out.json`, `TRUY_TOTAL_1712`, `ML_KIEM_DINH`) | đọc lại |
| `git log` | toàn dải `gpt_analyzer.py` + commit từ 15/12 | — |

### 3.2 Phát hiện — nguồn dữ liệu (NẶNG NHẤT, thuộc webapp)

```
2026-12-17 17:30:01,286 - INFO - [SCRAPE_OK] MT 17/12/2026:
    source=xskt stations=3 elapsed=1.2s (concurrent v3) candidates=[('xskt', 3, 0)]
```

Bộ ba = `(nguồn, số đài, **số nguồn ủng hộ**)`. Bảy lượt đọc được:

| ngày · miền | candidates | nguồn | đối chiếu chéo |
|---|---|---|---|
| 17/12 MN 16:37:38 | `[('xskt', 3, 0)]` | 1 | ❌ |
| **17/12 MT 17:30:01** | `[('xskt', 3, 0)]` | 1 | ❌ ← dòng Bình Định |
| 17/12 MB 18:32:04 | `[('xskt', 1, 1), ('xsdp', 1, 1)]` | 2 | ✅ |
| 18/12 MN 16:40:40 | `[('xskt', 3, 0)]` | 1 | ❌ |
| 18/12 MT 17:30:01 | `[('xsdp', 1, 0)]` | 1 | ❌ (và chỉ 1/2 đài) |
| 18/12 MT 17:30:32 | `[('xsdp', 2, 1), ('xskt', 2, 1)]` | 2 | ✅ |
| 18/12 MB 18:33:35 | `[('xskt', 1, 0)]` | 1 | ❌ |

**4/7 lượt không có đối chiếu chéo.** Cổng `_chon_ket_qua_v3` (`web/backend/scraper.py:1049-1101`, cài 14/12 · FU-539c v3 · QD-101) **chạy đúng thiết kế**: một ứng viên thì `_v3_so` trả `KHONG_CHUNG` (`:1046`) và nguồn đó được nhận. **Cổng không hỏng — cổng không có đối tượng để so.** Phép soát chữ số `_v3_soat_dai` (`:998-1009`) **không thể bắt** vì `443427` và `443472` **đều 6 chữ số, đều hợp lệ**; phép `C28` (10/12) chỉ soát **tên đài + lịch theo thứ**.

**Truy vết — ba chỗ trống:**
- **Không có cột `source`** trong `lottery_results` (`database.py:60-70`) ⇒ từ DB **không biết** một giá trị đến từ web nào; nguồn thắng chỉ nằm ở `scraper.log` (`scraper.py:1210-1214`).
- **Không có bảng lịch sử sửa.** Bảng liên quan: `lottery_results` · `draw_availability_daily` · `shadow_results` · `du_doan_test_results` · `v99_exact_evaluator_results` · `ai_region_specialist_provider_shadow_results` — **không có** `lottery_results_history`. Hàm ghi duy nhất dùng `INSERT OR REPLACE` (`database.py:2369-2375`) ⇒ **ghi đè không để lại vết**.
- **Không lưu HTML thô**, không lưu giờ xổ (chỉ `created_at` = **giờ cào**, `vn_now().isoformat()`).

**Trạng thái dòng đang tranh chấp:** đọc lại 19/12 01:1x vẫn `443427`, `created_at = 2026-12-17T17:30:01.288815+07:00` — **y hệt** bản chụp 17/12 ⇒ **chưa từng bị ghi lại**.

**Tác động, tách hai kịch bản:** trên ngày 17/12 **không một ô chấm nào đổi** (số `44` mà các model MT trúng đến từ **giải bảy `444`**, độc lập với ĐB; không model nào của hai bên chọn `27` hay `72`). Thứ **có** đổi: (a) số LSTM MB 17/12 được chấm (`27 · 37`) **chính là** hai đuôi ĐB MT cùng ngày ⇒ kịch bản B sẽ cho `72 · 37`; (b) mọi cửa sổ tần suất 30/180 ngày chứa 17/12. FINAL MB 17/12 (`61`) **không đổi** dù bỏ hẳn phần điểm LSTM.

### 3.3 Phát hiện — prompt

| việc đào | kết quả |
|---|---|
| Prompt đổi gì từ 15/12 | **0 thay đổi.** `gpt_analyzer.py` lần cuối bị đụng `87c1bfb` **08/12** và **chỉ sửa chú thích**; đổi nội dung gần nhất `7093818` **03/12** (V11266) |
| Phiên bản đang phục vụ | `PB-22.0 / SP-5.0 / RR-18.0 / CTX-20.0` (`gpt_analyzer.py:1058-1063`) |
| Nguyên văn prompt có lưu không | **KHÔNG — ở bất kỳ đâu.** Chỉ `runtime_prompt_sha256` + số ký tự + nhãn phiên bản, và chỉ trong `prediction_trace.jsonl` (`:1988-1991`). Bảng `predictions` **không có cột phiên bản prompt** |
| 30 ngày xấu nhất H0056 | **14/30** có dòng trace · **6/30** có băm · **0/30** có nội dung · **16/30 không có gì** (toàn bộ 02–05/2026, trước dải trace) |
| Lịch sử phiên bản theo tháng (đo từ trace, không đọc tài liệu — RM-14) | 06: PB-18.0 · 07: PB-18.0→18.1 · 08: 18.1→18.4→20.0→20.1 · **09·10·11: PB-20.1** · 12: 20.1→20.2→**22.0** |
| Bẫy đã tránh | `main.py:21087` đóng cứng `"prompt_bundle": "PB-18.0"` trong một API giám sát — **hằng chết**, không phải phiên bản đang chạy |

⇒ **T10/2026 MB (z +3,17) chạy cùng `PB-20.1` và cùng roster 11/11 như T9 và T11** ⇒ **prompt và roster không giải thích được**. Với 27 phép so, ngưỡng hiệu chỉnh ≈ z 2,9–3,2 ⇒ đọc tiết kiệm nhất là **dao động**.

### 3.4 Phát hiện — TOTAL · ML (đọc lại, xác nhận hồ sơ V11381)

- **Oracle, nền đúng (RM-18):** 285 miền-ngày 14/09–17/12 — oracle **93,3 %** vs nền đúng cho `k ≈ 7` số khác nhau **92,2 %** ⇒ **z +0,73**; TOTAL **37,2 %** vs **34,1 %** ⇒ **z +1,14**; khoảng trống **56,1 %** là **số học**. Xác nhận việc Hermes tự rút RL-133 là đúng (z +1,17 của họ cùng hướng).
- **Nguồn trùng:** 10 phiếu ≠ 10 nguồn. Gốc thật = **4 ML + 3 AI = 7**; `smart-ml` · `smart-ensemble` · `combo-super` là **tái tổ hợp** của chính 7 nguồn đó. Ngày 18/12 cả ba miền TOTAL **đều do khối ML bầu**.
- **ML:** cây tách tập theo thời gian + scaler fit chỉ trên tập học (**đúng**); **LSTM sai hai chỗ** — chuẩn hoá fit trên cả 500 ngày và **tập kiểm = tập chọn checkpoint**; đo lại chênh chỉ **+0,0006** vì LSTM **gần như không học** (AUC độc lập 0,487–0,521 vs mốc không-học 0,496–0,503, dao động hạt giống tới **0,035**). LSTM MB: **29/31 ngày** số được chấm nằm gọn trong **đuôi ĐB MT cùng ngày** (lớp cộng `+0,05`) ⇒ «tỉ lệ LSTM ở MB» **không đo năng lực LSTM**. **84/84 lượt từ 20/11 ở chế độ fallback top-10** ⇒ nhãn «tự tin» vô nghĩa.
- **Gỡ hoà của TOTAL là NGẦM:** `sorted(key=-score)` (`main.py:10352`), hoà thì giữ **thứ tự chèn** — không phải luật.

### 3.5 Phép đo ra kết quả ÂM hoặc KHÔNG kết luận được (ghi đủ, không giấu)

| phép | kết quả |
|---|---|
| Đối chiếu 18/12 WebApp vs Hermes | bạch thủ 2/3 – 1/3; **tính theo số trúng thì 2/6 – 2/6, HOÀ**. **n = 3 ⇒ chưa được phép kết luận** |
| Tìm cách trả nguyên văn prompt ngày cũ | **thất bại** — không tồn tại. Đã rà `log_prediction_trace` toàn thân, schema + migration `predictions`, `save_prediction`, mọi chỗ ghi `analysis_text`/`reasoning_json` |
| Tìm bảng lịch sử sửa `lottery_results` | **không có** |
| Trả Q15 (trước/sau 15/07) bằng số | **CỐ Ý KHÔNG trả** — ① DB local cũ 7 ngày (RM-01) ② cắt mốc sau khi đã biết tháng nào đẹp là `PRJ-SELECTION-WINDOW-001` ③ cần đăng ký trước + mã QD (QD-085 G1 cổng K4) |
| Q16 (T3/2026 MT) | **CHƯA ĐỦ DỮ LIỆU** — trace bắt đầu 01/06/2026 |
| Q12 (01/05 · 15/05) | **KHÔNG CÓ DỮ LIỆU** — trước dải trace |
| Dựng lại bảng điểm TOTAL 18/12 | **chưa làm** (đã làm và khớp 4 chữ số lẻ cho 17/12) |
| Dải 02–18/12 theo phiên bản · sổ P/L theo luật Song thủ Hermes | **chưa làm** — chờ owner (E2) |
| Soát ngược toàn dải tìm ngày cào một nguồn | **chưa làm** — owner chọn «chưa làm gì thêm» (D5) |

---

## 4. HƯỚNG XỬ LÝ VÀ VÌ SAO CHỌN

| quyết định | phương án khác | vì sao loại |
|---|---|---|
| Đọc **DB máy chủ `mode=ro`** thay vì đo trên bản local | đo trên bản local 12/12 | **RM-01** — manifest cũ 7 ngày ⇒ cấm chạy phép đo. Và 17–18/12 **không có** trong bản local |
| **Không** chạy `_sync_live_forensic_inputs.py` | kéo cả 1,1 GB DB về | không cần: câu hỏi chỉ cần 3 ngày + 2 tệp log ⇒ đọc hẹp rẻ hơn và không đụng bản local đang là bằng chứng |
| **Không** ghi đè `du_lieu_may_chu_20261217.json` | chạy lại bộ đọc 17/12 | ghi đè sẽ **xoá bằng chứng gốc** của V11381 ⇒ viết bộ đọc riêng, phạm vi hẹp |
| Một báo cáo **`H0158-CC`** cho Hermes + một **`V11382`** cho webapp | gộp một báo cáo | H0110 + H0157 đòi tách dòng H / dòng V. `H0158-CC` trả lời Hermes; `V11382` ghi phát hiện thuộc webapp |
| **Chỉ đề xuất**, không sửa | sửa luôn nhãn `lô3`, `lô2/xiên2` | cả hai **đổi nhãn sản phẩm**; `D10` còn **đổi số** ⇒ cần owner (+ mã QD với D10) |
| Ghi rõ «cửa sổ của mã» tại chỗ khi cổng `_v11088` bắt | gỡ con số khỏi báo cáo | con số 30 ngày là **sự thật về mã**, phải giữ; cổng đòi nói rõ không phải cửa sổ chọn ⇒ ghi chú tại chỗ |

---

## 5. ĐÃ LÀM GÌ — bảng tệp × thay đổi

| tệp | thay đổi | ghi chú |
|---|---|---|
| `HERMES_REPORTS/H0158-CC_.../REPORT_H0158-CC.md` | **TẠO** (kho công khai) | báo cáo trả lời H0157 + Q1–Q19 + phụ lục 1.7 |
| `HERMES_REPORTS/H0158-CC_.../evidence/` | **TẠO** 6 tệp | `bang_goc_20261218.csv` (33 dòng) · `bang_ngon_20261218.csv` (26) · `bang_ketqua_20261218.csv` (6) · `soi_trace_prompt.py` + `_out.txt` · `dung_bang_goc_1812.py` |
| `HERMES_REPORT_INDEX.md` | **THÊM 1 dòng lên đầu** | H0158. Gỡ xung đột rebase **giữ nguyên từng byte** 8 dòng H0151–H0157 của Hermes (H0134: không sửa dòng người khác) |
| `docs/SO_TUONG_TAC_OWNER.md` | **APPEND 1 dòng** | 209.611 → 211.420 ký tự; bộ ghi từ chối nếu tệp ngắn đi |
| `docs/phien_20261219/` | **TẠO** 7 script | `soi_trace_prompt.py` · `doc_may_chu_lech_db_1718.py` (**mở kết nối ⇒ chỉ kho riêng**) · `xem_lech_db.py` · `dung_bang_goc_1812.py` · `ghi_so_tuong_tac.py` · `go_xung_index.py` · 3 tệp `.cmd` |
| `docs/phien_20261219/lech_db_1718_out.json` | **TẠO** | bằng chứng đọc máy chủ, đã che IP/đường dẫn — **chỉ kho riêng** |
| `docs/phien_20261206/.../du_lieu_may_chu_20261218.json` | **TẠO** | bộ đọc 18/12 (tệp 17/12 **không bị đụng**) |
| **Mã webapp** | **0 thay đổi** | `git log`: **không commit nào** trong phiên |
| **Máy chủ** | **0 thay đổi** | chỉ `mode=ro` + `journalctl`; không cài, không khởi động lại, không gọi AI |
| **Máy Hermes** | **0 thao tác** | không chạy lệnh, không đọc `hermes_platform.sqlite` |

**Backup:** không cần — phiên không sửa tệp mã nào. Bản 17/12 giữ nguyên nhờ bộ đọc riêng.
**Deploy:** **không có.**
**Hash 4 bảng khoá:** **không đụng** — phiên chỉ đọc (`mode=ro`); không có lệnh ghi nào tới `predictions` · `final_bundles` · `lottery_results` · `model_daily_eval`.
**Push công khai:** `c491836..c3fd656` (báo cáo + chỉ mục) · `c3fd656..0ede3b8` (phụ lục 1.7).

---

## 6. CỔNG KIỂM

| cổng | kết quả |
|---|---|
| `_v11110_cong_bao_cao_cong_khai.py --tep` (7 tệp) | ✓ **SẠCH** — 0 vi phạm · 0 cảnh báo |
| `_v11085_cong_rut_lai.py` | ✓ **PRJ_RETRACTION=SACH** |
| `_v11088_cong_cua_so_chon.py` | lần 1 **✗ bắt 2 chỗ** (TW-001 dòng 318 · TW-003 dòng 332) → ghi rõ «cửa sổ của mã, không phải cửa sổ chọn» + dẫn chỗ có đủ bộ (V11084/V11086 · RM-18/V11073) → lần 2 ✓ **PRJ_WINDOW=SACH** |
| `_v11044_cong_so_hieu.py` | ✓ **SO_HIEU_V11044=KHOP** — V cao nhất V11381, trống tiếp **V11382** |
| `_v10920_decision_ledger.py` | ✓ **0 TRÔI**; 23 quyết định đã bị thay (không tính trôi); **1 phép KHÔNG KẾT LUẬN ĐƯỢC** vì DB local cũ (RM-01) — đúng điều báo cáo này tự nêu |
| `_v11062_nang_version.py --kiem` | xem mục 9 |
| `_v10921_report_gate.py` | xem mục 9 |

**Phiếu cài (`PRJ-INSTALL-CHECKLIST-001`):** **không áp dụng vì phiên KHÔNG CÀI GÌ** — không mã, không tệp tĩnh, không cấu hình, không cron, không schema. Giờ chạy 00:50–02:5x nằm **ngoài** khung cấm QD-086 C7 (05:00–06:30 · 15:00–18:45) và ngoài phút :04–:06; nhưng điều đó **không được đọc thành «đã qua phiếu cài»** — đơn giản là chưa có lần cài nào để phiếu áp vào.

---

## 7. VƯỚNG VẤP — kèm hậu quả nếu bỏ qua

| vấp | hậu quả nếu bỏ qua | đã xử |
|---|---|---|
| **Bản DB local cũ 7 ngày** (manifest 12/12 19:02) | chạy phép đo trên nó sẽ ra số «đẹp mà sai thời điểm», đúng RM-01 — *«dữ liệu cũ không gây lỗi, script chạy trơn, số ra đẹp, không triệu chứng»* | đọc thẳng máy chủ `mode=ro`; nêu rõ giới hạn trong cả hai báo cáo |
| **Suýt ghi đè bằng chứng 17/12** — bộ đọc cũ ghi cố định `du_lieu_may_chu_<ngày>.json` | mất bản chụp gốc của V11381, không còn so được «đã sửa hay chưa» | viết bộ đọc riêng, phạm vi hẹp, tên tệp khác |
| **Bộ đọc lần 1 lỗi tên cột** (`lo_2_so` → thật là `lo2`) — RM-10, đoán tên | nếu không kiểm lại sẽ tưởng bảng không có dữ liệu | đọc `PRAGMA table_info` từ bản chụp rồi sửa |
| **Dòng in lỗi** (`G7` của MB là danh sách) | mất phần in, tưởng đọc thất bại — thật ra JSON **đã ghi xong** | tách bộ in riêng, không chạy lại kết nối |
| **Cổng `_v11088` bắt 2 chỗ** | báo cáo bị đọc là trích một cửa sổ cho tuyên bố hiệu quả | ghi rõ tại chỗ + dẫn nơi có đủ bộ cửa sổ |
| **Xung đột rebase ở chỉ mục H** — Hermes vừa thêm 8 dòng | gộp ẩu sẽ **xoá dòng của Hermes** (vi phạm H0134) | bộ gỡ xung đột có `assert` giữ đủ cả hai khối |
| **Đẩy lần 1 bị từ chối** (remote có H0151–H0157) | — | fetch → rebase → đẩy lại; **và đọc luôn 8 báo cáo mới** rồi bổ sung mục 1.7 |
| **Em đã suýt để bảng §2.6 bị đọc thành «WebApp hơn»** | bảng chỉ so bạch thủ, bỏ số phụ; thật ra MN Hermes trúng **đủ cặp** ⇒ tính theo số trúng là **hoà 2/6–2/6** | đính chính ngay trong mục 1.7(b), **theo hướng bất lợi cho phía mình** |

---

## 8. GỠ VỀ

**Không cần gỡ gì** — phiên không sửa mã, không cài, không ghi máy chủ, không đổi số. Nếu owner muốn thu hồi phần đã công bố:

```bash
# thu hồi báo cáo công khai (2 commit)
cd E:\Lottery_AI_Notion_Reports
git revert --no-edit 0ede3b8 c3fd656 && git push origin main     # ~1 phút

# bỏ dòng sổ tương tác (APPEND-ONLY ⇒ chỉ nên thêm dòng đính chính, KHÔNG xoá)
#   -> theo PRJ_INTERACTION_LEDGER_REWRITTEN: cấm sửa dòng cũ; nếu cần thì APPEND dòng đính chính

# bỏ script phiên (chưa commit kho riêng tại thời điểm viết)
Remove-Item -Recurse E:\Lottery_AI_Test\docs\phien_20261219        # ~5 giây
```

Bằng chứng đọc máy chủ: `docs/phien_20261219/lech_db_1718_out.json` · `docs/phien_20261206/chi_thi_1712/truy_total_1712/du_lieu_may_chu_20261218.json` (**kho riêng**).

---

## 9. THEO DÕI TIẾP — liệt kê ĐỦ, kèm ai chặn và ngưỡng bằng số

| mã | việc | ai chặn | hạn | ngưỡng hành động |
|---|---|---|---|---|
| **D1** | thêm cột `nguon` + `so_nguon_ung_ho` vào `lottery_results` | **owner** (đổi schema) | nêu trước **24/12** | — |
| **D2** | bảng `lottery_results_history` ghi mọi lần ghi đè khác giá trị | **owner** | 24/12 | — |
| **D3** | cổng «một nguồn»: `ung_ho = 0` ⇒ gắn cờ `CHUA_DOI_CHIEU` + cào lại ở lượt bổ sung | **owner** | 24/12 | kích khi **≥1 lượt/ngày** một nguồn |
| **D4** | **rà ĐB Bình Định 17/12 bằng biên bản phát hành gốc của đài** | **owner** (chỉ owner lấy được) | **ưu tiên, trước 24/12** | cán cân hiện tại **1 lần đọc 1 nguồn vs 3 lần đọc** |
| **D5** | soát ngược toàn dải đếm ngày cào một nguồn | **owner cho phép** (chỉ đọc, em làm được) | 24/12 | owner 19/12 chọn **«chưa làm gì thêm»** ⇒ **treo** |
| **D6** | lưu **nguyên văn** prompt (hoặc diff theo phiên bản) mỗi lượt official | owner | 31/12 | hiện **0/30** ngày xấu nhất có nội dung |
| **D7** | đổi tên thẻ `lô3` cho đúng việc nó làm (ghép chữ số vào bạch thủ) hoặc gỡ khỏi «sản phẩm» | owner | 31/12 | trái **trang Notion** |
| **D8** | nêu rõ trên trang: `lô2` và `xiên2` **là cùng hai số** | owner | 31/12 | 3/3 miền ngày 18/12 |
| **D9** | nhãn `smart-ensemble` hiển thị đúng cặp ML thật từng ngày | owner | 31/12 | **36/285** ngày nó là XGB+RF |
| **D10** | thống nhất từ vựng phán quyết (`CHOT_1_SO`…) prompt ↔ hàm chấm ↔ trang | **owner + mã QD** (đổi số) | sau 31/12 | **155/2966 phiếu = 5,2 %** |
| **E1** | đo «trước/sau 15/07» và «T3 MT · T10 MB» cho đúng — đăng ký trước đủ mốc/nền/MDE/n cần/ngưỡng/ngày đọc | **owner + mã QD** (QD-085 G1 cổng K4) | sau 31/12 | n cần **~240 ngày gộp** hoặc **~590–775 ngày/miền** |
| **E2** | sổ P/L theo luật Song thủ của Hermes để so tiền cùng thước | owner | trước 31/12 | — |
| — | dựng lại bảng điểm TOTAL **18/12** | em làm được, chỉ đọc | 24/12 | đã khớp 4 chữ số lẻ cho 17/12 |
| — | dải **02–18/12** theo phiên bản | owner cho phép đọc thêm | 31/12 | — |
| **FU-493** | học lại an toàn (F05 F1–F4) — **đến hạn 19/12**, `OWNER_DECISION_NEEDED` | **owner** | **19/12 — quá hạn** | phiên này **không xử lý** |

---

## NGUỒN BA LỚP (§62)

**`OWNER_SAID`** — nguyên văn + giờ ở **mục 2**. Hai yêu cầu: prompt chính 19/12 ~00:5x và hai lựa chọn 19/12 ~02:4x. Đã vào `docs/SO_TUONG_TAC_OWNER.md` cùng phiên.

**`CODE_DID`** — bằng chứng chạy thật:
- `scraper.log` máy chủ: 7 dòng `[SCRAPE_OK]` ngày 17–18/12, **4 dòng `candidates` một nguồn**
- DB `mode=ro` 19/12 01:1x: `lottery_results` 17/12 MT Bình Định `prizes_json."Giải Đặc Biệt" = "443427"`, `tail_db = "27"`, `created_at = 2026-12-17T17:30:01.288815+07:00`
- `final_bundles` 18/12: MN `81`/`81 94`/`781` · MT `80`/`80 86`/`780` · MB `22`/`22 47`/`322`; cả ba `bundle_version = 2`, `generation_method = weighted_voting_wr`, `model_count = 10`
- `git log -- web/backend/gpt_analyzer.py`: lần cuối `87c1bfb` 08/12 (chỉ chú thích); HEAD `75a392c`
- `prediction_trace.jsonl`: 8.241 dòng · `prompt_bundle` **8.241/8.241** · `runtime_prompt_sha256` **1.768/8.241** · dải 01/06→12/12
- `web/backend/scraper.py:1046` `_v3_so` trả `KHONG_CHUNG` khi một nguồn · `:998-1009` chỉ soát số chữ số
- `web/backend/main.py:10433-10434` *«identical to legacy top1+top2 when no override is applied»* · `:10512` xiên2 = hạng 1–2 · `:10802-10855` `_generate_lo3_frequency` ghép chữ số vào trước bạch thủ
- `web/backend/database.py:2369-2375` `INSERT OR REPLACE` · `:60-70` không có cột `source` · `:4942` lượt chấm ghi đè `updated_at`
- Cổng: `PUBLIC_REPORT_SAFETY=ĐẠT` · `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` · `SO_HIEU_V11044=KHOP` · `0 TRÔI`
- Push công khai: `c3fd656` · `0ede3b8`

**`DOC_SAID`** — Notion «Hermes — Nghiên cứu, học tập và đối chứng» mục *«Hermes tự chủ và nghiên cứu đủ sản phẩm dự đoán»*; `docs/CURRENT_TRUTH_SSOT.md`; `CHANGELOG.md:18536-18592` (retrain chết 17/05→15/07 · V10800 · V10952); `V11381/evidence/TRUY_TOTAL_1712_20261217.md` §5 · `ML_KIEM_DINH_20261217.md` · `do_lich_su_total_20260914_20261217_out.json`.

### BA LỚP LỆCH NHAU ⇒ FINDING (không im lặng chọn một lớp)

| # | lệch | nội dung | mức |
|---|---|---|---|
| **L1** | `DOC_SAID` ≠ `CODE_DID` | Notion: *«không tự thêm chữ số hàng trăm vào số hai chữ số để giả làm phương pháp 3-càng»* — mã `main.py:10802-10855` làm **đúng điều đó** (18/12: `781` · `780` · `322`) | **NẶNG** |
| **L2** | `DOC_SAID` ≠ `CODE_DID` | Notion: *«Không mặc định lô 2 là xiên 2»* — mã cho **hai thẻ cùng hai số** khi không ghi đè (3/3 miền 18/12) | **NẶNG** |
| **L3** | trang hiển thị ≠ mã | nhãn «Smart **Meta+LSTM**» nhưng **36/285** ngày thật ra là **XGB+RF**, trùng `smart-ml` (`scheduler.py:3104-3132`) | **VỪA** |
| **L4** | trang hiển thị ≠ hàm chấm | mọi nhãn ≠ `CHOT_HA` hiện «Bỏ Qua», hàm chấm cho **×1,0** ⇒ **155/2966 (5,2 %)**; `CHOT_1_SO` **đang diễn ra** từ 04/12 | **VỪA** |
| **L5** | giả định ≠ `CODE_DID` | H0157 giả định tra được «bản phát hành gốc của đài» — webapp **không lưu nguồn, không lưu HTML, không có lịch sử sửa** | **NẶNG** |
| **L6** | cách đọc thường dùng ≠ `CODE_DID` | `updated_at` hay bị đọc là «giờ sửa/chốt», thật ra **bị lượt chấm sau xổ ghi đè** | **VỪA** |

**Ba chỗ Hermes TỰ RÚT LẠI là ĐÚNG**, em xác nhận bằng nguồn độc lập: RL-133 (oracle gap 23,9 % → nền đúng theo k) · RL-132 (nền GPT-OSS) · RL-131 (`maj3_base` chọn trong cửa sổ). **RL-134 (cột «DĐ Sau KQ») đúng MỘT NỬA:** suy luận «đoán lại sau KQ miền trước» **sai với AI** (chạy 1 lần/ngày) nhưng **đúng với ML/no-token ở MB** (`_rerun_free_models_after_scrape` + cuốn chiếu `database.py:2621-2627`).

---

**TanPhatAI cần làm:** ghi vào sổ ba việc — (1) **sáu lệch ba lớp L1–L6**, đặc biệt **L1** và **L2** vì chúng mâu thuẫn **trực tiếp** với trang Notion «Hermes — Nghiên cứu, học tập và đối chứng» mục «Hermes tự chủ và nghiên cứu đủ sản phẩm dự đoán» — cần TanPhatAI đối chiếu và quyết chỗ nào sửa tài liệu, chỗ nào sửa nhãn sản phẩm; (2) **lỗ hổng «một nguồn» của `lottery_results`** (4/7 lượt 17–18/12 không có đối chiếu chéo · không lưu cột nguồn · không có bảng lịch sử sửa) — đây là việc của **WebApp**, không phải Hermes, và là phát hiện do **Hermes nêu nghi vấn mà 28 phép tự kiểm của WebApp không bắt được**; (3) theo dõi **D4** (rà ĐB Bình Định 17/12 bằng biên bản phát hành gốc của đài, hạn trước 24/12), **D5** (đang treo theo ý owner 19/12) và **E1** (đo trước/sau 15/07 phải đăng ký trước, cần mã QD theo QD-085 G1 cổng K4). Phiên này **không đổi** mã, dữ liệu, lịch hay con số nào trên máy chủ nào; **code KHÔNG đi trước tài liệu** — sổ tương tác owner đã ghi trong cùng phiên.
