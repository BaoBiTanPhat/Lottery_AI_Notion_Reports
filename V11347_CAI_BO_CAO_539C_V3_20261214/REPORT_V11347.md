# V11347 — Tối 14/12: cài bộ cào kết quả xổ 539c v3 (đồng thuận chéo ba nguồn) + lượt gộp FU-434 · FU-488 · FU-542 (i) · chữ prediction_guard — FU-539

> Phiên: 14/12/2026 19:43 → 20:38 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): 4 tệp mã = **DEPLOYED** (đã cài, kiểm sau cài đạt); hành vi bộ cào trên dữ liệu thật = **chưa RUNTIME_PROVEN** — nghiệm thu bằng lượt cào tự nhiên 15/12. **Không đổi luật chọn số, roster, prompt. Không ghi DB.**

## 1. Tóm tắt

- **Đã cài lúc 20:31 tối 14/12, một lần khởi động lại dịch vụ, gồm 4 tệp:**
  - `scraper.py` — bộ cào kết quả xổ 539c v3.
  - `scheduler.py` — vòng cào lần đầu có trần thời gian; thẻ thiếu giải không ghi; FU-434; FU-488.
  - `_v11185_roster_goi_token.py` — FU-542 (i).
  - `prediction_guard.py` — sửa chữ docstring.
- **Kiểm sau cài đạt hết:**
  - PID 3141846 → 3898037; «Added job» 19, bằng lần khởi động trước; 0 Traceback trong 3 phút đầu.
  - health 200; khách chưa đăng nhập vẫn 401 ở `/choi` và bảng vốn.
  - 0 dòng mới ở predictions / final_bundles / lottery_results; nội dung dòng cũ của 4 bảng khoá giữ nguyên.
  - Nạp bộ chọn v3 ngay trên máy chủ: đọc được lịch đài ba miền và **nhận** kết quả DB hôm nay của từng miền.
- **539c v3 làm gì:**
  - **Trước:** ba nguồn chạy đua, **nguồn nào về trước thì thắng**.
  - **Nay:** gom đủ ba nguồn rồi chọn bằng đồng thuận chéo:
    - ô hai nguồn ghi khác nhau ⇒ bên có nhiều nguồn ủng hộ hơn thắng; hoà thì không ghi, ghi lỗi cào và chờ cào lại;
    - ô không đúng số chữ số ⇒ bỏ đài đó;
    - đài ngoài lịch theo thứ ⇒ không nhận, trừ khi nguồn khác cũng có và khớp số;
    - nguồn có đài trùng ⇒ bỏ nguồn đó;
    - còn lại lấy nguồn nhiều đài nhất.
- **Vòng cào lần đầu:**
  - có trần 30 phút tính theo giờ;
  - hết vòng mà đài vẫn thiếu giải ⇒ **không ghi** đài đó (trước đây ghi cả đài thiếu ô, và không lượt nào sửa lại được);
  - lượt bổ sung V5.3 chỉ thêm đài đủ thẻ giải.
- **Bằng chứng trước cài:**
  - Thử trên bản chép đạt **32/32**. Mỗi ca bắt lỗi cho ra lỗi trên mã đang phục vụ và bị chặn trên mã mới.
  - Phát lại 60 ngày DB (16/10 → 14/12): **180/180** miền-ngày được nhận; **180/180** ô xung đột cài vào bị bắt.
  - Bộ tự kiểm roster vẫn **35/35** (QD-087).
- **Một chỗ khác với sổ (FU-434):** khối V11346 ghi «thêm dòng predictions rỗng». Soát bộ đếm thấy dòng rỗng sẽ làm bộ đếm phiếu coi model hết giờ là **đã có phiếu**, nên em ghi vào bảng chẩn đoán thay thế (chi tiết ở mục 3.3).
- **Còn lại của FU-539:**
  - Nghiệm thu lượt cào tự nhiên ngày 15/12 (16:30 · 17:30 · 18:30). Sau 18:45 chạy `kiem_tu_nhien_539c3.py`, phải in `TU_NHIEN_539C3=DAT`.
  - Sau đó mới làm 539a (5 ô cũ) và 539b (đối soát cảnh báo).
- **Cửa sổ đo (PRJ-SELECTION-WINDOW):**
  - Bản này không đo tỉ lệ trúng nào.
  - Hai cửa sổ dưới đây đo bộ cào, không phải cách model chọn số, và cố định theo lịch — không chọn theo kết quả:
    - 60 ngày phát lại (16/10 → 14/12);
    - 30 ngày đo giờ DB đủ (15/11 → 14/12).

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của em dán lại.
- **Em hiểu:** làm tiếp các mục mẹ em tự làm được, theo hạn. Phạm vi là QD-101 (owner 14/12 ~18:40), nguyên văn:
  - «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục · dựng bộ ảnh · … · chuẩn bị G6)»
  - «CHƯA ĐƯỢC: đổi số / prompt / roster / cấu hình máy chủ nào nhân danh QD-101».
- Mục đầu theo hạn là FU-539 (hạn 16/12), nên làm trước.

## 3. Đào bới / phát hiện

### 3.1 Ba nguồn kết quả ngày 12/12 — đo trước khi viết

- Trang thật của cả ba nguồn, ba miền: số khớp nhau hoàn toàn; tên đài sau quy chuẩn trùng lịch theo thứ; 0 ô lệch; 0 ô sai số chữ số.
- Một nguồn có MN 3/4 đài. Bản cũ mà gặp nguồn này về trước thì nhận 3 đài rồi phải chờ vòng thử lại. Ca T1 tái dựng đúng tình huống đó.

### 3.2 Bộ chọn v3 — thử trên bản chép, chạy cả mã cũ lẫn mã mới

| ca | mã đang phục vụ | v3 |
|---|---|---|
| T1 cuộc đua (nguồn về trước thiếu đài) | 3 đài | 4 đài |
| T2 xung đột 2 chọi 1 | ghi số sai 99999 | ghi 91766 |
| T3 xung đột 1 chọi 1 | ghi số sai | không ghi, ghi lỗi cào một lần |
| T4 sai số chữ số | ghi «123» cho G8 | «07» |
| T5 đài ngoài lịch | ghi 2 đài sai | không nhận |
| T6 hai nguồn cùng thấy đài ngoài lịch | nhận | nhận (giữ hành vi khi lịch đổi thật) |
| T7 nguồn có đài trùng | 4 | 3 |
| T8 ngày thường ba miền | — | y hệt bản cũ |
| T9 bộ chọn lỗi | — | không sập, lấy nguồn nhiều đài nhất |
| T10 không đọc được lịch | — | cào như cũ, bỏ phép lịch |
| T11 nhánh tuần tự | đài sai | chọn nguồn đúng |
| T12 thời gian khi một nguồn chậm 2 giây | 2,00 s | 2,25 s |

T12 gần như không đổi vì khối `with` của bản cũ vốn đã chờ đủ ba nguồn trước khi thoát. v3 chỉ dùng kết quả mà bản cũ đã chờ rồi bỏ đi.

### 3.3 Vòng cào lần đầu và FU-434 — trích đúng đoạn mã, chạy đồng hồ giả

| ca | mã đang phục vụ | mã mới |
|---|---|---|
| E1 đủ ở lần 3 | như nhau | như nhau |
| E2 mỗi lần cào mất 90 giây | chờ 4.440 s | 1.890 s, ghi `[SCRAPE_TIME_BUDGET]` |
| E3 một đài thiếu giải | ghi 4 đài | ghi 3, không ghi đài thiếu |
| E4 mọi đài thiếu giải | ghi 4 đài | ghi 0, ghi `incomplete_after_retry` |
| E5 không có dữ liệu | như nhau | như nhau |
| E6 lượt bổ sung V5.3 | thêm đài thiếu giải | không thêm |
| E7 model AI hết giờ | 0 dòng chẩn đoán | 1 dòng TIMEOUT; dòng predictions rỗng 0 ở cả hai |

**FU-434 — chỗ khác với sổ:**
- Khối V11346 ghi «thêm lời gọi `_persist_official_diagnostic_empty_row`».
- Chính khối đó đặt điều kiện «trước khi cài soát các bộ đếm coi "có dòng" là "có phiếu"». Soát thì thấy `_record_draw_availability` (qua `_v11210_co`) đếm **mọi** dòng ai_chain. Một dòng predictions rỗng sẽ làm model hết giờ hiện ra như đã có phiếu.
- Vì vậy em ghi dòng TIMEOUT vào bảng chẩn đoán `runtime_reliability_model_daily`, không đụng predictions.

### 3.4 Giờ DB đủ đài — (f) không cần sửa mã

- `lottery_results.created_at` đã ghi giờ từng đài. Đo 30 ngày 15/11 → 14/12 trên DB máy chủ, chỉ đọc.

| miền | đủ / 30 | giờ DB đủ (sớm nhất / trung vị / muộn nhất) | biên tới lượt kế |
|---|---|---|---|
| MN | 30 | 16:33,6 / 16:39,1 / 16:42,7 | tới lượt AI MT 16:42: nhỏ nhất −0,7 phút, trung vị +2,9; **1/30 ngày đủ sau mốc**, 7/30 ngày biên < 2 phút · tới chốt MT 16:55: ≥ +12,3 phút |
| MT | 30 | 17:30 → 17:32 | tới lượt AI MB 17:42: ≥ +10 phút |
| MB | 30 | 18:30,5 → 18:33,6 | — |

- Đọc bảng: biên MN tới lượt AI MT mỏng — có ngày lượt AI MT đọc dữ liệu MN khi DB chưa đủ đài.
- Đây là số đo, em không sửa: dời mốc AI hoặc mốc chốt là luật anh đã khoá.
- v3 không làm DB đủ trễ hơn (T12). Ngày nguồn về trước thiếu đài, v3 còn khỏi phải chờ vòng thử lại 30 giây.

### 3.5 Phạm vi lượt gộp — soát trước khi cài

- **FU-542 (i):** tệp cách ly trên máy chủ chỉ có 2 mục (gpt-5-mini · gpt-5.4). Cả hai thuộc loại DETERMINISTIC, không có hạn. Vậy bản vá **không đổi model nào được gọi hôm nay**.
- **Phép kiểm trong sổ quyết định có đọc 4 tệp này:**
  - QD-087 (bộ tự kiểm roster 35/35);
  - QD-088 / QD-089 (roster);
  - QD-089 D-3 · QD-095 · QD-099 (scheduler.py);
  - QD-047 (trôi tệp giữa kho và máy chủ).
  - Em chạy hoặc soát trên bản sửa trước khi cài; sau cài chạy lại cả bộ (mục 6).

## 4. Hướng xử lý và vì sao chọn

- **Một lượt cài gộp, đúng như QD-101 ghi:** 4 tệp, một lần khởi động lại, theo phiếu 6 mục. Gộp thì dịch vụ khởi động lại một lần thay vì bốn.
- **Đồng thuận chéo thay cho «nguồn về trước thắng»:** bản cũ không có cách nào biết nguồn về trước có sai hay không. Ba nguồn đều có sẵn trong khối chờ, chỉ chưa được dùng.
- **Hoà thì không ghi:** ghi sai một ô kết quả xổ thì dò số sai cả ngày. Không ghi thì job cào lại, hoặc chạy tay.
- **Không ghi thẻ thiếu giải:** trước đây đài thiếu ô một khi đã ghi thì không lượt nào sửa lại được.
- **Cài sau 20:30:** tránh khung cấm 15:00–18:45, phút :04–:06 và hai job chấm lúc 20:00 · 20:20; lượt đánh giá model 18:45 đã xong (`kiem_mde_truoc_cai.py` XONG lúc 20:02).

## 5. Đã làm gì

1. Ghi lời 19:43 vào `docs/SO_TUONG_TAC_OWNER.md` ngay khi nhận.
2. `chi_thi_1412/fu539c3/va_539c3.py`: dựng bản sửa từ bản đang phục vụ, gồm 539c v2 (đã thử ở V11341) + v3 + FU-434 + FU-488 + FU-542 (i) + docstring. `--thu` cho 32/32; `--dung staging` sinh 4 tệp.
3. `phat_lai_60_ngay_v3.py`: phát lại bộ chọn trên 60 ngày DB, 180/180.
4. `do_gio_db_du.py`: đo giờ DB đủ, 30 ngày (mục 3.4).
5. `kiem_tu_nhien_539c3.py`: phép nghiệm thu lượt cào thật. Đã thử chặn trên mã cũ ngày 14/12: in `TRUOT` như phải thế.
6. Phiếu cài 6 mục `fu539c3/phieu_cai_539c3.md`; bộ cài `cai_539c3.py` (kiểm trước · cài · kiểm sau · gỡ về).
7. Kiểm trước cài lúc 20:05: sha máy chủ = kho cho cả 4 tệp và 2 tệp phụ thuộc; «Added job» 19. Bộ cài tự từ chối phút :05 — đúng luật.
8. Cài lúc 20:31, kiểm sau cài đạt (mục 6).
9. Ghi bốn mặt version, khối FU-539 (`DEPLOYED_PENDING_LIVE_VERIFY`) và dòng kết quả vào sổ tương tác.

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| `va_539c3.py --thu` | **THU_539C3=DAT 32/32** (biên dịch ×4 · bản v2 còn nguyên · T1–T12 · E1–E9 · FU-542 7/7) |
| `phat_lai_60_ngay_v3.py` | **PHAT_LAI_60_V3=DAT** — 180/180 nhận · 180/180 xung đột bị bắt |
| bộ tự kiểm roster trên bản sửa (QD-087) | **35/35** (bản cũ cũng 35/35) |
| `kiem_mde_truoc_cai.py` | KQ_MDE_1845=XONG lúc 20:02 (11 dòng mỗi miền) |
| `cai_539c3.py` kiểm trước | **KIEM_TRUOC_539C3=DAT** lúc 20:05 |
| `cai_539c3.py --cai` | **CAI_539C3=DAT** lúc 20:31 — sha 4 tệp trên máy chủ = bản sửa · PID 3141846 → 3898037 · «Added job» 19 = 19 · Traceback 0 · health 200 · khách 401 · 0 dòng mới · dòng cũ 4 bảng khoá giữ nguyên · nạp bộ chọn v3 trên máy chủ: đọc được lịch, nhận MN 3/3 · MT 2/2 · MB 1/1. `--sau-cai` lúc 20:34: **SAU_CAI_539C3=DAT** |
| `kiem_tu_nhien_539c3.py --ngay 2026-12-14` (mã cũ — thử chặn) | `TU_NHIEN_539C3=TRUOT`, đúng như phải thế: không có dòng v3, còn dòng «first-success» |
| `_v10920_decision_ledger` sau cài | **0 TRÔI** · QD-101 🟢 · các QD đọc 4 tệp vừa cài (QD-087 · QD-088 · QD-089 · QD-095 · QD-099) 🟢 · 23 đã thay thế · 1 chưa kết luận (DB cục bộ cũ, RM-01 — như trước bản này) |
| `_v11085` rút lại · `_v11088` cửa sổ chọn | REPORT · CONTEXT V11347: **SACH** · **SACH** (không chặn chỗ nào, không sửa cổng) |
| `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` | **ĐẠT** (governance_seq 659) · không mục nào biến mất · `_v20261214_kiem_qd101.py` **KIEM_QD101=DAT** (28 mục QD-101 còn đóng) |
| report gate ① toàn dải + ② `V11347` | chạy SAU khi đẩy công khai — ghi ở thông điệp commit kho riêng |

**Phiếu cài 6 mục** (`fu539c3/phieu_cai_539c3.md`):

1. **Quyền:**
   - Đổi đúng 4 tệp mã; không đổi route hay quyền, không thêm bảng.
   - Lệnh ghi mới duy nhất là một dòng TIMEOUT vào bảng chẩn đoán có sẵn.
   - Khách vẫn 401.
2. **Giờ cấm:** cài lúc 20:31 — ngoài 05:00–06:30 · 15:00–18:45, ngoài phút :04–:06, sau hai job chấm 20:00 · 20:20.
3. **Phép kiểm riêng từng thay đổi:** 32/32, mỗi ca chạy cả mã cũ lẫn mã mới.
4. **Điểm dừng — bộ cài dừng và gỡ khi gặp một trong các điều sau:**
   - sha lạ;
   - py_compile lỗi;
   - dịch vụ không lên trong 3 phút;
   - Traceback;
   - PID không đổi;
   - «Added job» khác lần khởi động trước;
   - khách hết 401;
   - có dòng mới;
   - bộ chọn v3 không nhận kết quả DB hôm nay;
   - dòng cũ 4 bảng khoá lệch.
5. **Gỡ về:** `cai_539c3.py --go-ve` — trả 4 tệp cũ, khởi động lại, so sha / PID; khoảng 1 phút.
6. **Kiểm sau cài trên thứ đang phục vụ:**
   - sha 4 tệp trên máy chủ, PID, route thật;
   - nạp bộ chọn trên máy chủ chạy với DB hôm nay;
   - lượt cào tự nhiên 15/12.

## 7. Vướng vấp

- **Bộ kiểm trước cài đè tệp đã commit.** `kiem_mde_truoc_cai.py` ghi đè tệp kết quả cũ đã commit của nó. Em chép kết quả ra `fu539c3/kiem_mde_truoc_cai_1412_out.txt` rồi trả tệp cũ về bằng git.
- **Khác biệt xuống dòng.** `prediction_guard.py` dùng CRLF ở bản làm việc nên mốc sửa không khớp. `va_539c3.py` nay tự đổi mốc sang CRLF và kiểm số CR giữ nguyên.
- **Phép nghiệm thu lỗi lần đầu.** `kiem_tu_nhien_539c3.py` sập vì `_v11212_tong_ket` gọi `sys.stdout.reconfigure` dưới `redirect_stdout`. Đã sửa: nạp mô-đun ngoài khối chuyển hướng.
- **Phút cấm.** Lần kiểm trước cài rơi đúng phút :05 nên bộ cài từ chối; em hẹn giờ cài sau 20:30.

## 8. Gỡ về

- **Máy chủ:** `python docs/phien_20261206/chi_thi_1412/fu539c3/cai_539c3.py --go-ve`
  - Trả lại bản cũ của 4 tệp mà bộ cài giữ trên máy chủ, khởi động lại, so sha / PID; khoảng 1 phút.
  - Kho riêng: `git revert` commit V11347 rồi đẩy.
- **Gỡ ngay khi lượt cào 15/12 gặp một trong các điều sau:**
  - Traceback, `[SCRAPE_V3_ERR]` hoặc `[SCRAPE_V3_LICH]`;
  - `[SCRAPE_V3_REJECT]` trong khi trang các nguồn khớp nhau;
  - DB thiếu đài sau 18:45.
- **Tài liệu:** sổ theo dõi chỉ prepend — gỡ bằng một khối mới.

## 9. Theo dõi tiếp

| mục | việc | ai làm · chờ gì | hạn |
|---|---|---|---|
| FU-539 | nghiệm thu lượt cào thật 15/12, rồi 539a (5 ô cũ — đụng dữ liệu kết quả đã lưu: giữ giá trị cũ + giờ sửa + nguồn, không viết lại FINAL đã chốt) → 539b (đối soát cảnh báo) | em chạy `kiem_tu_nhien_539c3.py --ngay 2026-12-15` sau 18:45 ngày 15/12 | 16/12 |
| FU-496 | một bộ ảnh giao diện gộp (trang /app và các trang khác · FU-523 · FU-538 · FU-500 khung ④ · tab Phase · ngày ghi đè) | em dựng ảnh ⇒ **anh duyệt từng khung** | 17/12 |
| FU-493 | thử model hỏng / mất lượt F1–F4 trên bản chép | em làm, trước lượt học lại Chủ Nhật 20/12 | 19/12 |
| FU-501 | chuẩn bị G6 01/01 (tách trước/sau 02/12 · cổng nguồn rỗng · `bundle_version`) | em làm | 30/12 |
| FU-183 | ghi đè V10640 MN — xét lại theo mốc | chờ mốc | 26/02/2027 |
| mục vận hành máy chủ | hạ tầng | anh hoãn (QD-086 C13) | 02/03/2027 |

**Cần anh:** không có việc nào lúc này. Khi ảnh FU-496 xong, em gửi để anh duyệt từng khung.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · phạm vi QD-101 (14/12 ~18:40) «agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục …)» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-101 |
| `CODE_DID` | bản cũ: «nguồn về trước thắng» · ghi đài thiếu giải sau vòng chờ · nhánh hết giờ AI không ghi dòng chẩn đoán. Bản mới đã cài 20:31, sha 4 tệp trên máy chủ = bản sửa | `va_539c3_thu_out.txt` · `cai_539c3_cai_out.txt` |
| `DOC_SAID` | khối FU-434 (V11346) ghi «thêm lời gọi `_persist_official_diagnostic_empty_row`» | `docs/FOLLOW_UP_TRACKER.md` |
| lệch | `DOC_SAID` ≠ `CODE_DID` ở FU-434: mã ghi bảng chẩn đoán thay cho dòng predictions rỗng, vì dòng rỗng làm bộ đếm phiếu coi là có phiếu — đã ghi lại ở khối FU-539 | mục 3.3 |

Code đi trước tài liệu: không — 4 tệp vào kho cùng commit với tài liệu V11347.

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11347 — bộ cào kết quả xổ 539c v3 đã cài 14/12 20:31 (tầng DEPLOYED, chưa RUNTIME_PROVEN), FU-539 chuyển `DEPLOYED_PENDING_LIVE_VERIFY`, hạn 16/12; (2) ghi FU-434 dùng bảng chẩn đoán `runtime_reliability_model_daily`, không ghi dòng predictions rỗng; (3) theo dõi kết quả nghiệm thu lượt cào tự nhiên 15/12 (`TU_NHIEN_539C3`) và FU-496 (bộ ảnh, hạn 17/12).
