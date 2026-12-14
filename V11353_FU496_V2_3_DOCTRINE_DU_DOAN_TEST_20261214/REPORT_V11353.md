# V11353 — Tối 14/12: FU-496 khung v2-3 — /du-doan-test thẻ «🧭 Luật → Prompt»: MB vẫn ghi «ĐANG CHẠY OFFICIAL THẬT» dù luật đã ra khỏi prompt từ lượt 04/12, thẻ MN/MT tự nói ngược nhãn ⏸ — TRƯỚC | SAU chờ anh duyệt

> Phiên: 14/12/2026 (tiếp sau V11352) → 23:25 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): phát hiện = **RUNTIME_PROVEN** (trace production 14/12: 3/3 lượt AI chính thức MB `CONTEXT_ONLY_V2`) + **REPORT_PROVEN** (payload route chạy trên bản chép máy chủ, mã cũ | mã đã vá); bản sửa = **chưa cài**. **Không cài, không đổi mã đang phục vụ, không ghi DB thật, không đổi số / roster / prompt.**

## 1. Tóm tắt

- **Việc:** FU-496 (bộ ảnh giao diện, hạn 17/12) — khung **v2-3**, cũng là **bản 2 của FU-523 (b)** (đề xuất 05/12 cho đúng thẻ này; 05/12 23:01:17 anh dán bài phân tích chỉ ra lỗi của bản 1, V11285 ghi nhận — bản 1 chưa từng cài). Ảnh: `docs/phien_20261206/chi_thi_1412/fu496/anh_v2_3.png` (MB · MN · MT, mỗi miền TRƯỚC | SAU).
- **Thẻ MB nói sai ba điều** — chữ ghi cứng trong mã (`main.py` đặt `live_official: True` cố định):

  | thẻ đang ghi | thật (đo 14/12) |
  |---|---|
  | «🧭 PHƯƠNG PHÁP MỚI MB: Rules → Prompt **(ĐANG CHẠY OFFICIAL THẬT)**» | prompt AI chính thức MB **không còn khối luật** từ lượt 04/12 — trace 14/12: 3/3 lượt MB `CONTEXT_ONLY_V2` · gói 692 ký tự |
  | «Official MB hôm nay **(đã áp doctrine)**: BT=79» | BT 79 đúng là số chính thức, nhưng **không** có doctrine |
  | «MB là nguồn … doctrine áp thẳng vào số official MB … MN/MT đang mượn về thử ngầm» + bảng «Rules đã XẾP HẠNG … cho lượt T6 2026-12-04» | luật **không cộng điểm** (công tắc `off`); lịch xếp hạng luật MB **đã dừng** (QD-095 A) — bảng là bảng đóng băng 04/12; thử ngầm MN/MT dừng từ 30/07–01/08 |

- **Thẻ MN/MT tự nói ngược:** nhãn «⏸ đã dừng theo QD-085 · không còn dữ liệu trong cửa sổ đang xem» nằm trên dòng «Lịch tự động: xếp hạng rules 20:35 … lượt đo MN 05:00 · MT 16:50». Thật: bộ xếp hạng MN/MT dừng 27/11 (QD-083 C mục 1B · V11204), lượt đo A/B dừng 01/08 (OD-20260801-B — không phải QD-085), crontab 0 dòng chạy. Ghi chú MT «official MT chốt số bằng override nt_consensus» sai từ 01/08 (lớp V10640 MT đã tắt — OD-20260801-A); ghi chú MN «d_w06» cũ (V10640 MN nay «specialist»); «Quyết ~24/06 (GO nếu ≥ +5pp bền)» là mốc đã qua.
- **Đề xuất** `fu496/de_xuat_v2_3.py`: hàm mới `_trang_thai_doctrine` đọc **công tắc trong mã** (prompt · cộng điểm · lịch xếp hạng MB) hoặc **sổ quyết định có mã** (lịch crontab MN/MT — tiến trình web không đọc được crontab). Mỗi thẻ hiện từng tầng một dòng: ⏸ đã dừng · ▶ đang bật · — không có · ⚠ dữ liệu cũ (công tắc bật mà dữ liệu cũ — chưa rõ vì sao) · ? không xác định (đọc lỗi). Bỏ 10 câu cũ; bảng luật ghi «xếp hạng lần cuối … chỉ để tra lịch sử».
- **Sửa đúng lỗi anh đã bắt ở bản 1:** bản 1 suy «đã dừng» từ «ảnh chụp cũ hơn hôm qua» — bản này không suy từ tuổi dữ liệu.
- **Kiểm bằng máy:** K1–K6 đạt — ma trận 19 ca trạng thái backend · 16 ca hiển thị · quét ngược 10 câu cũ (mã cũ 11 chỗ → mới 0) · payload thật: TRƯỚC còn MB 5 · MN 3 · MT 3 câu cũ, SAU 0.
- **Không đổi số nào:** số chính thức, bảng luật, số «Tích lũy» A/B giữ nguyên — chỉ đổi chữ mô tả trạng thái.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 14/12 ~19:43 | *"Xem tiếp xử lý dùm anh"* (kèm tin tổng kết V11346 của agent dán lại) | YÊU_CẦU |

Không có câu nào khác của owner từ 19:43 tới lúc ghi báo cáo này. Căn cứ phạm vi:

- **QD-101** (owner 14/12 ~18:40 *"không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ"*): «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (… · dựng bộ ảnh · …)» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt».
- **QD-086 C4:** thay đổi giao diện phải có ảnh owner duyệt trước.
- **05/12 23:01:17** owner *"Xem thêm dùm anh nhé em"* kèm hai bài phân tích dán vào tin — chỉ ra ba lỗi của FU-523 bản 1 (trong đó: nhãn «đã dừng» suy từ tuổi dữ liệu). Sổ tương tác dòng 800–801 (V11285).

## 3. Đào bới / phát hiện

### 3.1 Mã đang phục vụ = mã trong kho

`fu496/so_sha_trang.py` (băm bỏ CR): `du-doan-test.html` fded69562f38 · `main.py` 245d0219cacf · `gpt_analyzer.py` 86abf4e39358 · `scheduler.py` 6f7097a987b8 · `_v10640_official_perslice_override.py` 390de693c3e7 — **KHỚP** cả năm; lúc đọc dữ liệu 23:17 băm đọc lại cũng khớp.

### 3.2 Tra trước khi làm (A54): thẻ này đã có đề xuất 05/12

Kế hoạch bộ ảnh ghi v2-3 «tách ba dòng: prompt chính thức · xếp hạng luật · lớp khác — soát doctrine MB còn chạy thật không». Soát người đọc các trường thì gặp `docs/phien_20261205/de_xuat_gop/de_xuat_sua.py` mục **(b)** — đề xuất cho đúng thẻ này ngày 05/12, chưa cài (mã đang phục vụ không có `da_dung`), FU-523 đã gộp vào FU-496 ở V11346. Bản 1 có những sự thật em dùng lại sau khi kiểm lại (A/B MT cuối 30/07 · V10640 MT tắt · MN «specialist»); phần nhãn thì em viết lại vì đúng chỗ anh đã chặn: bản 1 gắn «⏸ đã dừng» cho bảng luật khi «ảnh chụp cũ hơn hôm qua».

### 3.3 Doctrine MB còn chạy thật không — bốn lớp bằng chứng

1. **Mã:** khối «MB RULE STACK + MB EXPERT DOCTRINE» chỉ bơm khi `target_region == 'MB'` **và** cờ `.env` `MB_PROMPT_DOCTRINE_ENABLE == '1'` **và** `not _GO_MB_RULE_STACK_14B` (`gpt_analyzer.py:5134-5135`); `_GO_MB_RULE_STACK_14B = True` (`:903`, FU-519 · QD-091 14b). Gói thuần ngữ cảnh không đi qua đoạn này.
2. **Công tắc đọc trên bản chép máy chủ 23:17:** `context_only_cho_lane(False) = True` · `LLM_CONTEXT_ONLY_V2_LANE = 'all'` · `_GO_MB_RULE_STACK_14B = True` · `MINED_RULES_MODE = 'off'` · `QD095_DUNG_JOB_LUAT = True`. Môi trường khởi động của tiến trình dịch vụ: `LLM_CONTEXT_ONLY_V2_LANE=all`.
3. **Trace production 14/12** (`docs/phien_20261203/fu519/kiem_trace_sang_0412.py 2026-12-14` — script của V11269, chỉ đọc): MN · MT · MB mỗi miền **3/3 lượt AI chính thức `CONTEXT_ONLY_V2` · PB-22.0 · nhiễm 0 · lane all**; prompt MB 15.352 ký tự, gói ngữ cảnh 692 ký tự (V11269 đo: gói có giáo điều MB là 1.095) ⇒ `KQ_TRACE_20261214=DAT`. Đầu ra: `fu496/trace_v2_3_20261214_out.txt`.
4. **Mốc tắt:** dump máy chủ 03/12 sau cài V11266 «khối luật MB: không» 9/9 (`KET_LUAN_FU519=DAT`); V11266 cài 19:18 03/12, không có dòng `predictions` nào tạo từ 18:40 tới lúc khởi động lại ⇒ lượt MB cuối cùng còn khối luật trong prompt là **03/12**; từ lượt **04/12** thuần ngữ cảnh (V11269 trace 04/12).

⇒ **Không** — doctrine MB không còn chạy trong số chính thức. Chữ «ĐANG CHẠY OFFICIAL THẬT» trên thẻ sai từ lượt 04/12.

### 3.4 Dữ liệu nền (đọc 23:17, chỉ đọc)

| thứ | giá trị |
|---|---|
| bảng luật cuối | `mined_rules_mb_daily` 04/12 · `mb_rule_context` 04/12 · `mined_rules_mn_daily` 27/11 · `mined_rules_mt_daily` 27/11 |
| lượt A/B doctrine (`*_DOCTRINE_AB_V1`, nhãn `MNMT_DOCTRINE_AB`) | MN 11/06 → **01/08** (52 lượt) · MT 11/06 → **30/07** (50 lượt); chạy thử: MN 10–11/06 · MT 11/06 |
| crontab | `_v10707_mnmt_doctrine_shadow` 2 dòng · `_v10708_mnmt_rule_ranker` 2 dòng · `_v10648_weekly_guard` 1 dòng — **0 dòng đang chạy** (đều chú thích) |
| công tắc cộng điểm / lịch MB | `MINED_RULES_MODE = 'off'` (QD-091 14b) · `QD095_DUNG_JOB_LUAT = True` (QD-095 A, 04/12) |

Mã quyết định của từng mốc dừng, đối chiếu sổ `OWNER_DECISION_LEDGER.json`: lượt A/B — **OD-20260801-B** «Cho 6 lane hết hạn đo nghỉ: V10707, …» (nay `SUPERSEDED_BY_QD089` — lane test đã dừng) · bộ xếp hạng MN/MT — **QD-083** khoản C «duyệt Đợt 1 dọn dẹp theo khuyến nghị (1B–1J)», 1B = `_v10708` (CHANGELOG V11204) · lịch MB — **QD-095** (1) = (A).

### 3.5 Số «Tích lũy» A/B trên thẻ MN/MT — giữ, không kết luận

Thẻ đang hiện MN «CÓ RULES 34,6% vs KHÔNG rules 42,3% (Δ −7,7pp) · 52 ngày», MT «32% vs 34% (Δ −2pp) · 50 ngày». Đây là số của **một** cửa sổ đo tiến đã dừng (MN 11/06→01/08, 52 ngày · MT 11/06→30/07, 50 ngày) — không có vế ngoài mẫu, và đây không phải phép so luật trong/ngoài cửa sổ chọn; em cố ý trích một cửa sổ chỉ để nói vì sao không kết luận, bộ đủ trong/ngoài cửa sổ chọn của luật khai mỏ ở RM-18 · V11073 (PRJ-SELECTION-WINDOW). Em giữ số trên thẻ (§54: số luôn hiện) và dòng trạng thái ghi «số cũ, không cập nhật»; em **không** đọc chúng thành «luật làm tệ đi» — n 50–52 ngày, không nền, không tính sức mạnh: **chưa được phép kết luận** (RM-03 · RM-04).

### 3.6 Ai còn đọc các trường sẽ đổi (§60.2)

`doctrine_ab_watch` · `live_official` · `doctrine_since` · hai hàm `_build_*doctrine*`: trong `web/` chỉ `main.py` (2 nơi gọi `:12843` · `:16058`) và `du-doan-test.html` (`:3161` · `:3190` · `:3199`). Các bản chép cũ trong `docs/` / `artifacts/` không phục vụ. ⇒ đổi nghĩa `live_official` (từ «bố cục MB» thành «prompt đang có khối luật») chỉ cần sửa đúng chỗ rẽ nhánh `:3190` sang `dab.region === 'MB'`.

### 3.7 Nhãn G4 MN/MT ghi sai mã quyết định và không có ngày

Nhãn V11221 G4 dùng chung chữ «⏸ đã dừng theo QD-085» cho mọi khối — với A/B doctrine thì sai mã (dừng 01/08 theo OD-20260801-B, trước QD-085 gần bốn tháng). Ngày lấy từ lịch sử 30 ngày của payload, nên luôn ra «không còn dữ liệu trong cửa sổ đang xem». Bản sửa: backend ghi `ab_cuoi` = ngày lượt đo cuối (MN 01/08 · MT 30/07).

### 3.8 Một biến không dùng làm căn cứ

`MB_PROMPT_DOCTRINE_ENABLE` **không có** trong môi trường khởi động của tiến trình dịch vụ (`/proc/<PID>/environ`). Biến có thể được nạp từ `.env` trong lúc chạy (môi trường khởi động không phản ánh điều đó) ⇒ em không dùng nó làm căn cứ; kết luận 3.3 đứng trên công tắc thuần ngữ cảnh + `_GO_MB_RULE_STACK_14B` + trace.

## 4. Hướng xử lý và vì sao chọn

- **Nhãn buộc vào bằng chứng, không vào tuổi dữ liệu.** Mỗi dòng trạng thái ghi rõ nguồn: «theo công tắc trong mã» hay «theo sổ quyết định — trang không tự đọc được lịch crontab». Công tắc bật mà bảng cũ ⇒ «⚠ dữ liệu cũ — chưa rõ vì sao» (job lỗi khác với job dừng có chủ ý); đọc công tắc lỗi ⇒ «? không xác định». Đúng ba trạng thái v2-4 của kế hoạch, thêm «— không có» cho prompt MN/MT (khối luật chỉ từng vào prompt MB).
- **Một hàm cho cả ba thẻ** (`_trang_thai_doctrine`) — MB 3 dòng (prompt · xếp hạng · cộng điểm), MN/MT 4 dòng (thêm lượt đo A/B). Bật lại công tắc nào thì dòng đó tự đổi, không phải sửa chữ.
- **`live_official` tính từ trạng thái prompt** thay vì `True` cố định; bố cục MB rẽ theo miền. Trang mới chạy với backend cũ vẫn giữ bố cục MB (nhãn hiện «KHÔNG XÁC ĐỊNH»), thẻ MN/MT giữ nhãn G4 — nhưng **cài cùng lượt hai tệp**.
- **Không gỡ số:** bảng luật và số «Tích lũy» là dữ liệu lịch sử, giữ để tra; chỉ đổi chữ mô tả. Không đổi số dự đoán, không đổi cấu hình — đúng phạm vi QD-101.

## 5. Đã làm gì

1. So băm 5 tệp với máy chủ — khớp (3.1).
2. Đọc mã thẻ (`du-doan-test.html:3158-3229`), hai hàm backend (`main.py:14983` · `:15162`), chuỗi chặn khối luật (`gpt_analyzer.py:903` · `:5124-5140`), lịch job luật (`scheduler.py:361-367` · `:9230-9310`), crontab cũ đã lưu (`docs/phien_20261202/v11221/…/crontab_vps_20261202_0005.txt`), sổ quyết định (OD-20260801-B · QD-083 · QD-094 · QD-095).
3. Tra đề xuất cũ FU-523 (b) (3.2) và ghi nhớ bài học bản 1.
4. `fu496/de_xuat_v2_3.py` — main.py 5 chỗ (hàm mới + 2 hàm thẻ) · du-doan-test.html 9 chỗ. Phép K1–K6:
   - K1 áp được (chuỗi cũ khớp đúng 1 lần, bản LF) · main.py biên dịch · 2/2 khối `<script>` qua `node --check` (cũ · mới);
   - K2 ma trận trạng thái — chạy NGUYÊN VĂN hàm trích bằng `ast` từ main.py đã vá, mô-đun giả: **19/19 ca** (thuần bật · chặn 14b · `.env`=1 ⇒ ▶ · `.env` tắt · lỗi nạp ⇒ ? · MN không đọc `gpt_analyzer` · luật off / hybrid / thiếu biến · lịch MB dừng / bật + ảnh hôm nay / **hôm qua (biên ⇒ đang bật)** / hôm kia ⇒ ⚠ / chưa có ảnh ⇒ ⚠ / thiếu cờ ⇒ ? / lỗi nạp ⇒ ? · MN/MT theo sổ · A/B có / không có ngày cuối);
   - K3 ma trận hiển thị — chạy NGUYÊN VĂN đoạn `safeList … renderLaneCanonicalOutput` trong Node: **16/16** (đã dừng · đang bật ⇒ tiêu đề xanh + «đã áp doctrine» · không xác định · lịch bật ⇒ tiêu đề bảng như cũ · dữ liệu cũ · backend cũ · MN 4 dòng · chân thẻ không mở bằng `<br>` · chưa có ngày chấm · đối chứng mã cũ · không có thẻ ⇒ cũ = mới);
   - K4 quét ngược §60.3 (bỏ dòng chú thích): 10 câu cũ — mã cũ 11 chỗ → mới **0**, trang mới vẽ ra **0**;
   - K5 vùng đổi: html 11 khối, tất cả trong (chỗ chèn hàm phụ · khối thẻ doctrine) · main.py 8 khối, tất cả trong `_build_doctrine_ab_watch … _build_mb_doctrine_live`;
   - K6 payload thật: TRƯỚC còn MB 5 · MN 3 · MT 3 câu cũ ⇒ SAU 0; trạng thái thật MB ⏸⏸⏸ · MN/MT — ⏸⏸⏸.
5. `fu496/doc_du_lieu_v2_3.py` (kho riêng) — chạy nguyên hai hàm route `api_du_doan_test_mb` · `api_du_doan_test_region` (mn · mt) ngày 14/12 trên **bản chép** ở thư mục tạm máy chủ: lần 1 mã đang phục vụ, lần 2 main.py đã vá; DB chép bằng hàm chép trực tuyến của sqlite3 từ nguồn mở chỉ đọc, chặn mạng, cổng admin thay hàm rỗng chỉ trong tiến trình thử, bản chép xoá xong (`đã xoá: True`). Kèm đọc chỉ-đọc ở cây thật: ngày cuối bảng luật, lượt A/B, crontab (chỉ đếm dòng chạy), hai biến môi trường của tiến trình dịch vụ.
6. Trace production 14/12 (3.3 mục 3).
7. `fu496/anh_v2_3.py` (kho riêng) — ảnh TRƯỚC | SAU ba miền trong Edge không giao diện: `styles.css` + mọi khối `<style>` + đoạn hàm vẽ nguyên văn, payload route thật; khối «Đo song song» chỉ vẽ thẻ doctrine (3 thẻ đo khác không đổi). Đã xem ảnh.
8. `fu496/KE_HOACH_BO_ANH.md` — dòng v2-3 «đã dựng» + mục ảnh + ghi chú cài.
9. `fu496/ghi_tai_lieu_v11353.py` — chạy khô đạt, rồi `--ghi`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `so_sha_trang.py` (5 tệp) | KHỚP |
| `doc_du_lieu_v2_3.py` | `DOC_DU_LIEU_V2_3=XONG` 23:17 · băm đọc lại khớp kho · bản chép đã xoá |
| trace production 14/12 | `KQ_TRACE_20261214=DAT` — 9/9 lượt AI chính thức `CONTEXT_ONLY_V2` |
| `de_xuat_v2_3.py` | `DE_XUAT_V2_3=AP_DUOC` (K1–K6) |
| `anh_v2_3.py` | `ANH_V2_3=XONG`, đã xem ảnh |
| `ghi_tai_lieu_v11353.py` chạy khô | FU-496 giữ `MEASURED_BUT_NOT_FIXED` hạn 17/12 · 6 mục treo · 0 quá hạn · K1 QD-101 đạt |
| sau `--ghi` | xem bản ngữ cảnh mục «Kết quả cổng» (`_v11062` · `_v11027` · QD-101 · `_v10920` · `_v11085` / `_v11088` · `_v10921` ① ②) |

## 7. Vướng vấp

- **Gặp đề xuất cũ khi đã soát được nửa đường.** Em đọc mã và đo trước, tới bước soát người đọc trường (§60.2) mới thấy FU-523 (b) ngày 05/12 cho đúng thẻ này. Không mất kết quả (sự thật đo lại khớp bản 1), nhưng đúng ra phải tra `KE_HOACH_BO_ANH.md` + `FOLLOW_UP_TRACKER.md` theo từ khoá thẻ **trước** khi đào (A54).
- **K2 lần đầu 18/19:** ca «lỗi nạp `gpt_analyzer`» đòi chữ «ImportError», máy báo `ModuleNotFoundError` (lớp con) — phép kiểm đặt sai, không phải hàm sai ⇒ đổi điều kiện sang câu «không đọc được công tắc prompt».
- **K3 lần đầu 15/16:** ca đối chứng «mã cũ + backend cũ» em dựng payload `live_official: False`, trong khi backend cũ luôn trả `True` ⇒ mã cũ rẽ sang bố cục MN/MT và không hiện câu cần dò. Sửa payload đối chứng theo đúng backend cũ.
- **Ảnh đầu cắt đáy thẻ MT** — tăng chiều cao chụp, xem lại phần đáy.
- **`MB_PROMPT_DOCTRINE_ENABLE` không có trong môi trường khởi động** — không dùng làm căn cứ (3.8).
- **Script ghi tài liệu: điều kiện tự kiểm quá chặt** — bước ghép khối FU-496 mới đòi tệp không còn chữ «V11352», nhưng khối mới nhắc đúng V11352 (lịch sử khung F) ⇒ bỏ điều kiện, soát bằng mắt 3 dòng còn «V11352» rồi chạy khô.
- **Cổng cửa sổ chọn (`_v11088`) bắt mục 3.5** — câu số A/B cũ vốn ghi «chưa được phép kết luận», nhưng soát lại có hai lỗi thật: ngày sai («lượt đo đã dừng 30/07–01/08», trong khi lượt đo chạy MN 11/06→01/08 · MT 11/06→30/07) và chưa nói rõ đây là **một** cửa sổ đo tiến, không có vế ngoài mẫu. Đã sửa câu, dẫn chỗ có đủ bộ (RM-18 · V11073). Không sửa cổng, không sửa sổ cổng.

## 8. Gỡ về

Không áp dụng cho máy chủ vì lượt này không cài, không đổi mã đang phục vụ, không ghi DB thật (bản chép ở thư mục tạm đã xoá). Tệp mới chỉ nằm trong `docs/phien_20261206/chi_thi_1412/fu496/` + bốn mặt tài liệu ⇒ gỡ = `git revert` commit V11353. Khi cài sau này: phiếu cài 6 mục (`PRJ-INSTALL-CHECKLIST-001`) ghi lệnh trả lại; main.py đổi ⇒ khởi động lại `lottery` + so PID + băm 4 bảng khoá, ngoài khung cấm; cài cùng lượt du-doan-test.html.

## 9. Theo dõi tiếp

| việc | hạn | ai chặn | chặn ở đâu |
|---|---|---|---|
| FU-496 — 6 bộ ảnh chờ anh duyệt: tab «Hiệu quả» A/B (`anh_cai_dat.png`) · a3b (`anh_a3b.png`) · v2-11 (`anh_ngay_vn.png`) · G3 (`anh_g3.png` + `anh_g3_mb.png`) · F A/B (`anh_f.png`) · **v2-3 (`anh_v2_3.png`)** | 17/12 | owner | chọn ảnh (QD-086 C4) |
| FU-496 — a3c + a3d giao diện sáng · G3-số (phần luật trong «Điểm tổng hợp / Tin cậy») | 17/12 | owner | cần quyết / mã QD |
| FU-496 — còn dựng nhóm 1: v2-5 huy hiệu V98 /monitoring | 17/12 | agent | làm tiếp ngay sau bản này |
| FU-539 — kiểm tự nhiên bộ cào 539c v3 | 16/12 | agent | sau 18:45 ngày 15/12 (`kiem_tu_nhien_539c3.py --ngay 2026-12-15`) |
| FU-493 — F05 trên bản chép | 19/12 | agent | — |
| FU-501 — chuẩn bị G6 | 30/12 | agent | — |
| FU-183 | 26/02/2027 | — | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 14/12 ~19:43 *"Xem tiếp xử lý dùm anh"* · 14/12 ~18:40 ⇒ QD-101 «… dựng bộ ảnh …» · «CHƯA ĐƯỢC: … cài giao diện khi chưa có ảnh duyệt» · 05/12 23:01:17 *"Xem thêm dùm anh nhé em"* + bài phân tích chỉ ra lỗi FU-523 bản 1 | `docs/SO_TUONG_TAC_OWNER.md` (dòng 800–801) · `OWNER_DECISION_LEDGER.json` QD-101 · QD-086 |
| `CODE_DID` | prompt MB 14/12 thuần ngữ cảnh 3/3 lượt; khối luật MB chặn ở cả gói cũ; luật off; lịch xếp hạng MB dừng; crontab MN/MT 0 dòng chạy; thẻ ghi cứng `live_official: True` + lịch / ghi chú cũ | trace 14/12 (`trace_v2_3_20261214_out.txt`) · `gpt_analyzer.py:903` · `:5134-5135` · `main.py:129` · `:15141-15150` · `:15168-15169` · `:15247-15251` · `scheduler.py:367` · `du-doan-test.html:3184` · `:3190-3199` · `:3209` · `:3219-3226` |
| `DOC_SAID` | thẻ /du-doan-test tự mô tả «ĐANG CHẠY OFFICIAL THẬT» · «Lịch tự động … lượt đo MN 05:00 · MT 16:50» · «official MT chốt bằng override nt_consensus»; kế hoạch bộ ảnh dòng v2-3; FU-523 (b) bản 1 | trang /du-doan-test (dữ liệu route) · `KE_HOACH_BO_ANH.md` · `docs/phien_20261205/de_xuat_gop/de_xuat_sua.py` |
| lệch | chính giao diện (`DOC_SAID`) nói ngược mã đang chạy (`CODE_DID`) ở 3 thẻ; nhãn G4 MN/MT ghi QD-085 trong khi sổ ghi OD-20260801-B (`DOC_SAID` ≠ sổ quyết định) | mục 1 · 3.3 · 3.7 |

TanPhatAI cần làm: (1) cập nhật «00 Current Control» lên V11353 — FU-496 khung v2-3 xong (= FU-523 (b) bản 2, thay bản 1 đã bị chặn 05/12), nay 6 bộ ảnh chờ owner duyệt, chưa cài, FU-496 vẫn `MEASURED_BUT_NOT_FIXED` hạn 17/12; (2) ghi nhận doctrine / luật MB KHÔNG còn trong số chính thức từ lượt 04/12 (trace 14/12 3/3 lượt MB `CONTEXT_ONLY_V2`) — mọi chỗ còn nói «doctrine MB chạy trong official» là cũ; (3) ghi nhận số «Tích lũy» A/B MN/MT (Δ −7,7 / −2 điểm) là số cũ 30/07–01/08, chưa được phép kết luận; (4) theo dõi nghiệm thu bộ cào 539c v3 ngày 15/12 (FU-539).
