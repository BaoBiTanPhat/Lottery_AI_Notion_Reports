# REPORT_V11401 — Mổ xẻ GỐC sinh số vs NGỌN `TOTAL`, sửa `MN cutoff_vn 15:45` (`v1.1`), kiểm bản sao `RUNNER-LOG-01 v2`, phiếu cài riêng `F-PROMPT-C` & nêu rõ `FU-551`

> **Ngày:** `2026-12-30` (giờ VN) · **Tầng:** `REPORT_PROVEN` (bản sao/chỉ đọc, `0` deploy, `0` sửa `web/`, `$0,00` API trả phí mới, `0` ghi `vietnix`/`srv2277540`, `0` sửa `4` tệp khóa `B-WAVE1`, `0` push kho mã) · **Phản biện độc lập (`cb27f809`):** **`PASS_WITH_NOTES` (`contradictions=[]`)**.

---

## 1. Tóm tắt

Lượt `V11401` chuyển trọng tâm từ giải thích ca lệch điểm ở `TOTAL` sang **mổ tận GỐC sinh số** và tách bạch **Gốc (`dữ liệu · ngữ cảnh · model · prompt · đặc trưng`)** khỏi **Ngọn (`TOTAL` chọn trong tập số đã sinh)**:

1. **Sửa lỗi kiểm soát `MN cutoff_vn` (`16:15 → 15:45`):** chuẩn hóa cả `66/66` dòng `bang_66_dong` (`schema 1.1`) tách rõ `created_at_vn` / `cutoff_vn` / `draw_vn`; tự kiểm `RM-15` giả lập `MN 15:50:00` bị chặn đúng (`created_before_cutoff=False`, `margin=-300,0s`).
2. **Kiểm bản sao `RUNNER-LOG-01 v2` (`804` gói lịch sử + `6` gói live):** `0/386` dương tính giả `1`-ULP, `0/2` trên `29–30/12`, bắt đủ **`156/156` gói `PP-1` thật (`189/189` số)**, `max_score_diff=0.0`, `lo2_changed=0`.
3. **Nghiệm chứng `A_FIX` (`F-PROMPT-C`, `ae80790558da1fb8`) & lập phiếu cài riêng `6` mục:** quét toàn bộ `804` gói (`16.291` predictions) tìm **`16` gói trùng cặp trực tiếp** (`13` trước `01/08` + `3` sau `01/08` đã biết; `2` đổi `B0→A_FIX`: `2026-07-22 MB`, `2026-09-06 MT`), **`788/788` gói sạch `A_FIX == B0`**, **`6/6` ô live sạch `A_FIX == A_LIVE`** (chỉ là bằng chứng không hồi quy, KHÔNG phải bằng chứng nhánh lỗi kích hoạt ngoài live).
4. **Mổ tận GỐC `29/12 MT '18'` (trúng *Quảng Nam G1 `41618`*) & `2` ca NGỌN:**
   - `29/12 MT '18'` bị **`2` cổng chồng nhau** loại khỏi `3` ML cây/meta: **`TOP_N_LUC_HOC=30`** (`meta_predict.py:40`, `'18'` **`stat_rank=90/100`** nên không được chấm dù `full100` `meta=#4`, `xgb=#13`, `rf=#34`, `lstm=#84`) và **`V10766` tắt `MT rerun_post_mn`** (`scheduler.py:6337,6356-6364`).
   - `29/12 MB '76'` (thực tế DB `bundle=1524`: ***Quảng Ninh Giải bảy `76`***, `score=0,0466`, `#8/8`, `1` phiếu `gemini top1`).
   - `29/12 MN` chồng `2` tầng lỗi: rò nhãn `27/12` trước `F-BT` (`'81'`, `'13'` chỉ về *Bến Tre*) + rơi `3` số trúng đài hợp lệ (`'59' #5 0,0772`, `'28' #8 0,0293`, `'89' #9 0,0232`).
5. **Hai phép đo tách biệt (`428` ô lịch sử bỏ `22` MN T7 `V10781 E5`, `cửa sổ chọn` — KHÔNG phải ngoài mẫu độc lập):**
   - **Đo Gốc (`RM-18` khớp đúng kích thước tập ứng viên):** đủ `output-eligible` đạt `422/428` vs nền siêu bội `420,92` (`+0,25pp`, `z=+0,47`).
   - **Đo Ngọn (`TOTAL` có điều kiện `winner ∈ U`):** `FINAL A` đạt **`BT 142/422 (33,65%)`** vs **bốc mù đều từ `U`** **`141,88/422 (33,62%, +0,03pp, z=+0,01)`** (`MN −0,94pp`, `MT −2,67pp`, `MB +3,68pp`).
6. **Chống rơi việc:** gắn nhãn `[TẦNG: ...]` cho đủ **`26/26` mã (`0` đóng)**, ghi tường minh **`FU-551`** (`QUÁ_HẠN 2026-12-26`), và lập phiếu đề xuất ghi nhận `5` trường truy nguồn gốc (`DX-TRUY-NGUON-20261231`).

---

## 2. Owner yêu cầu (nguyên văn)

- **`OWNER_SAID` (`2026-12-30 23:39:15 VN`):** *«Xem tiêp dùm anh anh vẫn chưa hài lòng cần làm tiếp đi»*
- Kèm yêu cầu phản biện trên `V11400 §36`: không được để rơi `FU-551`; sửa lỗi nhãn `MN cutoff_vn 16:15 → 15:45`; kiểm bản sao `RUNNER-LOG-01` & `A_FIX` (`F-PROMPT-C`); mổ sâu vì sao `0/4` ML không sinh `'18'` ở `29/12 MT` trong khi `3/3` AI xếp `#1`, và vì sao `'76'` (`29/12 MB`) xếp `#8` / `29/12 MN` xếp `#5, #8, #9`; chạy `2` phép đo tách biệt (*Đổi Gốc giữ `TOTAL`* vs *Giữ Gốc đổi `TOTAL`*); gắn nhãn `GỐC/NGỌN` trên toàn bộ `26` mã theo dõi.

---

## 3. Đào bới / phát hiện

### 3.1. `CODE_DID` — Mổ sâu `29/12 MT '18'` (thiếu ở GỐC) & `2` ca NGỌN (`29/12 MB`, `29/12 MN`)

- **Xác minh chỉ đọc trên `vietnix` (`mode=ro`, `PRAGMA query_only=ON`, `0` ghi đĩa):** `18/18` artifact ML `2026-12-27 02:00..02:03` khớp size/mtime; `train_max_date = 2026-12-26` (cả `3` CSV meta & `3` NPZ LSTM); tái lập suy luận khớp **`16/16`** `scheduler_logs` (`MT 05:00`, `MN 05:00`, `MB 05:00`, `MB 17:31 rerun_post_mt`).
- **Ca GỐC `29/12 MT '18'` (*Quảng Nam G1 `41618`*):**
  - **Gate 1 (`TOP_N_LUC_HOC=30`, `meta_predict.py:40`):** `'18'` có **`stat_rank=90/100`** (`total_score=26,3`, so với `'24'` `stat_rank=2` `78,6`, `'90'` `stat_rank=18` `59,2`) ⇒ XGB/RF/Meta **không chấm điểm `'18'`** trong production. Khi ép chấm đủ `100` số:
    - `xgboost`: prod `OUTSIDE_STAT_TOP30`, `full100=#13` (`0,587941`)
    - `random-forest`: prod `OUTSIDE_STAT_TOP30`, `full100=#34` (`0,466892`)
    - `meta-learning`: prod `OUTSIDE_STAT_TOP30`, `full100=#4` (`0,703479`)
    - `lstm`: prod `out_of_top10`, `full100=#84` (`0,485810`)
  - **Gate 2 (`V10766`, `scheduler.py:6337,6356-6364`):** `MT` **không có `rerun_post_mn`** (`_V10766_SKIP_MT_REPREDICT=True`), nên *Vũng Tàu ĐB `18`* (`MN 29/12`) không đi vào `MT` base ML. Phản thực in-memory (`+0,05` `CROSS_BOOST`): `lstm` nhảy `#84 → #2` (`0,535810`), `meta` `#4 → #2` (`0,777801`), `xgb` `#13 → #4` (`0,660989`) — nhưng tree/meta vẫn nằm ngoài `STAT_TOP30`.
  - **Phía `3/3` AI (cùng đọc `1` prompt SHA `8adf9ed331a33b12`, `14.997` ký tự — `3` bộ giải mã tương quan, KHÔNG phải `3` mẫu độc lập, `RM-18`):** `'18'` xuất hiện `3` lần có cấu trúc trong `user_body` (`MT(D-1)` *Huế* `G8=18`, `MN(D)` *Vũng Tàu* `ĐB=152318→18`, lịch sử *Quảng Nam* `08/12 G8=18`). Trong `Pilot v2.1b`, khi đổi sang `P_C1`, **`claude-opus-4-6` bỏ `'18'`** xuống danh sách cận biên (`main='58'`, `secondary='92'`).
- **Ca NGỌN `29/12 MB '76'` (`final_bundle id=1524` — số gốc DB đã đối soát độc lập):**
  - `'76'` trúng ***Quảng Ninh: Giải bảy (`76`)***, điểm **`0,0466`** (bằng `'18'=0,0466`), do **`1` phiếu `gemini-2.5-flash top1`** (`0,111 × 0,60 × 0,70 × 1,0 × 1,0 = 0,04662`), xếp **`#8/8`** sau **`['83'(0,2198), '10'(0,2043), '33'(0,2038), '58'(0,1186), '52'(0,1089), '45'(0,0561), '18'(0,0466)]`**. ML gốc `MB` `05:00/17:31`: `xgb #40/#29`, `rf #45/#39`, `meta #30/#35`, `lstm #71/#71`.
- **Ca NGỌN `29/12 MN` (`final_bundle id=1520`):**
  - Tầng 1 (`F-BT` lag): model `27/12` học trước ngày cài `F-BT` (`28/12`) đẩy `'81'` (`#1`, `0,2254`) và `'13'` (`#4`, `0,1361`) — chỉ trúng *Bến Tre*.
  - Tầng 2 (chọn hạng `TOTAL`): `3` số trúng đúng đài chơi hợp lệ đã có trong `U_10` nhưng đều chỉ `1` phiếu (`'59' #5 0,0772 gemini`, `'28' #8 0,0293 rf`, `'89' #9 0,0232 gpt-oss`), thua cụm ML đồng thuận sai (`'81'`, `'10'`, `'45'`, `'13'`).
- **Trường chưa lưu (`CHUA_TRUY_DUOC_DO_KHONG_LUU`, cấm đoán bù):** `openrouter_provider` live, `google_model_version` live, `full_prompt` lịch sử trong `prediction_trace.jsonl`.

### 3.2. `DOC_SAID` — Hai phép đo tách biệt: *Đổi Gốc giữ `TOTAL`* vs *Giữ Gốc đổi `TOTAL`*

**Phép đo 1 — ĐO GỐC (so với nền siêu bội khớp đúng $k_{i,t}$, `RM-18`):**

| Lát cắt | Tập sinh số | Kết quả / Kỳ vọng ngẫu nhiên | Chênh (`lift_pp`) · `z` |
|---|---|---|---|
| **`6` ô live (`29–30/12`, `RM-04`)** | `Chỉ 4 ML gốc` | `5/6` vs `5,1417` | `−2,36pp` · `z=−0,17` |
| **`6` ô live (`29–30/12`, `RM-04`)** | `Chỉ 3 AI` | `5/6` vs `4,4269` | `+9,55pp` · `z=+0,54` |
| **`6` ô live (`29–30/12`, `RM-04`)** | `Đủ output-eligible` (`8..11`) | `6/6` vs `5,7733` | `+3,78pp` · `z=+0,49` |
| **`428` ô lịch sử *(cửa sổ chọn)*** | `Chỉ 4 ML gốc` (`mean k=6,18`) | `393/428` vs `382,73` | `+2,40pp` · `z_cl=+1,80` (`VIF=0,85`) |
| **`428` ô lịch sử *(cửa sổ chọn)*** | `Chỉ 3 AI` (`mean k=4,61`) | `343/427` vs `345,82` | `−0,66pp` · `z_cl=−0,36` (`MT −3,49pp`) |
| **`428` ô lịch sử *(cửa sổ chọn)*** | `Đủ output-eligible` (`mean k=12,80`) | `422/428` vs `420,92` | `+0,25pp` · `z_cl=+0,47` (`VIF=0,81`) |

- **G1 (`P_FINAL_GOC → P_C1` trên `Opus`, `5` ô `REGIME_1`):** `BT 3/5`, `ST≥1 4/5`, **`0` đổi `lo2`** ở `top2w=0,75` (ghi chú nhạy `top2w=0,87` ở `30/12 MT`: `ST 38→82`).
- **G3 (`ML-T1..T4` bản sao):** `ML-T1` (`rowid` `147→0/180`), `ML-T2` (`MB feature` `15→0/15`), `ML-T3` (`shadow leak` `5→0/150d`), `ML-T4` (`LSTM scaler diff` `3,258→0,0`).

**Phép đo 2 — ĐO NGỌN (`TOTAL` có điều kiện `winner ∈ U`, so với bốc mù đều từ chính `U`):**

| Bộ chọn trên cùng tập `U` (`422/428` ô lịch sử, `mean |U|=12,84`) | `BT` (giữ ở `#1`) | `ST≥1` (giữ ở `#1/#2`) | Ghi chú cửa sổ chọn |
|---|---|---|---|
| **Bốc ngẫu nhiên đều từ `U`** *(chuẩn đối chứng)* | **`141,88/422 (33,62%)`** | **`235,48/422 (55,80%)`** | Nền không hoàn lại từ `U` |
| **`FINAL A`** | `142/422 (33,65%, +0,03pp, z=+0,01)` | `237/422 (56,16%, +0,36pp, z=+0,16)` | `MN −0,94pp`, `MT −2,67pp`, `MB +3,68pp` |
| **`A_FIX` (`F-PROMPT-C`)** | `142/422 (33,65%)` | `237/422 (56,16%)` | Khớp `A` trên các ô sạch |
| **`A + cap40`** | `149/422 (35,31%, +1,69pp, z=+0,77)` | `242/422 (57,35%, +1,55pp, z=+0,69)` | *`W1` đã dùng chọn `cap40`* |
| **`B1_D6_CAP40`** | `155/422 (36,73%, +3,11pp, z=+1,42)` | `244/422 (57,82%, +2,02pp, z=+0,90)` | *Không phải ngoài mẫu độc lập* |
| **`B2_EQ_ELIG`** | `149/422 (35,31%, +1,69pp, z=+0,77)` | `240/422 (56,87%, +1,07pp, z=+0,48)` | *`W2` đã dùng chọn `B2`* |

---

## 4. Hướng xử lý và vì sao

1. **Lỗi tính đúng (`F-PROMPT-C` / `A_FIX`)** → sửa & thử trên bản sao + lập phiếu cài `6` mục độc lập (`không cần chờ tỷ lệ trúng tăng`), tách rời `F-PROMPT-A/B` và `cap40`.
2. **Lỗi ghi nhận (`MN cutoff_vn`, `RUNNER-LOG-01`)** → sửa đúng nơi phát sinh (`bang_66_dong v1.1`, hàm `detect_pp1_modified_numbers_v2`), **không** biến thành lý do đổi thuật toán `FINAL`.
3. **Cải tiến dự đoán (`GỐC` vs `NGỌN`)** → **không** đổi `FINAL` bằng cửa sổ chọn `W1+W2` hay `6` ô live; tách riêng câu hỏi `STAT_TOP30` / `V10766` và đề xuất `5` trường sidecar truy nguồn gốc (`DX-TRUY-NGUON-20261231`).

---

## 5. Đã làm gì

- Sửa `tuyen2_ml_forensic.py`, `tuyen3_ai_prompt_forensic.py`, `tong_hop_66_dong_6_o_20261230.py` → xuất `bang_66_dong_model_mien_ngay_6_o_20261230.json` (`schema 1.1`, `66/66` `timing_audit`).
- Dựng `kiem_ban_sao_runner_log_01_va_fpc_20261231.py` → `ket_qua_kiem_ban_sao_runner_log_01_va_fpc_20261231.json` + phiếu cài `6` mục `PHIEU_CAI_RIENG_F_PROMPT_C_KHONG_CONG_DUP_20261231.md`.
- Dựng `mo_xe_goc_2912_mt_mb_mn_ro_20261231.py` (SSH RO `vietnix`) → `ket_qua_mo_xe_goc_2912_mt_mb_mn_20261231.json`.
- Dựng `do_tach_goc_va_total_20261231.py` → `ket_qua_do_tach_goc_va_total_20261231.json` + phiếu đề xuất `PHIEU_DE_XUAT_GHI_NHAN_TRUY_NGUON_GOC_20261231.md`.
- Nâng `V11401` đủ `4` mặt (`§63`, `governance_seq → 713`), gắn nhãn `[TẦNG: ...]` đủ `26/26` mã và ghi tường minh `FU-551` trên `Mục 7.A`.

---

## 6. Cổng kiểm

- **Phản biện độc lập (`cb27f809`):** `PASS_WITH_NOTES` (`contradictions=[]`) — kiểm chéo khớp từng số `bundle 1524`, `bundle 1520`, `66/66` `timing_audit`, `4/4` tệp khóa nguyên SHA, `0` sửa `web/`.
- **`RM-15` `cutoff_vn`:** giả lập `MN 15:50:00` trả `created_before_cutoff=False` (`-300,0s`), `66/66` dòng thật `created_before_cutoff=True`.
- **`RM-15` `RUNNER-LOG-01 v2`:** `0/386` cờ giả `1`-ULP, `156/156` `PP-1` thật (`189/189` số), `0.0` lệch điểm/`lo2`.
- **`F-PROMPT-C`:** `git apply --check rc=0`, `16/804` gói trùng cặp, `788/788` gói sạch `A_FIX==B0`, `6/6` ô live sạch `A_FIX==A_LIVE`.
- **An toàn công khai:** `0` `.py`, `0` đường dẫn gốc máy chủ, `0` IPv4, `0` email, `0` bí mật.

---

## 7. Vướng vấp

- Phát hiện **`5` trường lệch lớn `>0,001`** trong `PP-1` lịch sử (`4` pre-`PP-1` + `2026-06-11 MB #75`) thật ra do cắt mảng `score_breakdown.components` ở `8` phần tử khi `voter_count > 8` — không phải trôi `PP-1`.
- Đính chính số tham chiếu cũ chưa đối soát ở `29/12 MB '76'`: thực tế DB `bundle=1524` là **`0,0466`**, ***Quảng Ninh Giải bảy (`76`)*** (`1` phiếu `gemini top1`), không phải `0,0510` / `G5`.
- Manifest cục bộ `2026-12-23` cũ `>6h` (`RM-01`) — không dùng để đóng `QD-056` hay mục nào.

---

## 8. Gỡ về

- Phiên này `0` sửa `web/`, `0` deploy, `0` ghi `vietnix`/`srv2277540`, nên không cần rollback production.
- Trong phiếu `PHIEU_CAI_RIENG_F_PROMPT_C_KHONG_CONG_DUP_20261231.md` đã đính sẵn lệnh sao lưu & quay lui `1` bước nếu Owner duyệt cài đêm riêng.

---

## 9. Theo dõi tiếp (`26/26` mã `Mục 7.A`, `0` đóng + `FU-551` tường minh)

- **`[GỐC]`:** `F-KEY` (`D+7=02/01`), `F-493` (`LINUX_LAB_PROVEN_ISOLATED_VM — CHƯA_CÀI_WEBAPP`, `QUÁ_HẠN 2026-12-19`), `F-539a` (`D+3=31/12`, `D+7=04/01`), `F-539b`, `F-539c` (sau `04/01`), `F-BT` (`D+3=01/01`, `D+7=05/01`), `F-ML` (`task-4825` `31/12 19:20`), `S-KEY`, `S-PROMPT`, `S-ML`.
- **`[GỐC + NGỌN]`:** `F-PROMPT` (`Pilot v1.4` `5/82` + `F-PROMPT-C` có phiếu cài `6` mục), `S-LIVE` (`3/15`), `S1-REF` (`BLOCKED`).
- **`[NGỌN]`:** `F-TOTAL` (`B-WAVE1` `6/45`, `RUNNER-LOG-01 v2`, `428` ô tách `GỐC/NGỌN`), `S-TOTALVAR`.
- **`[GHI_NHẬN_KIỂM_SOÁT]`:** `F-LOCK-MN` (`V10781 E5`), `S-HIST` (`<=12/01`), `S-EVAL1` (`12–14/01`).
- **`[HẠ_TẦNG_QUẢN_TRỊ]`:** `F-545` (chờ `1` lượt `4` bước), `F-546/547` (`FU-547` hạn `2026-12-31`), `F-496` (`QUÁ_HẠN 24/12 & 28/12`), `F-GON` (sau `08/01`), `F-QT` (**`FU-551`** `QUÁ_HẠN 2026-12-26` — đã tắt `Watch`, cập nhật bản chép `20/12`, commit `4` tệp sạch, đăng `V11400/V11401`; **còn chờ Owner duyệt riêng quyền push kho mã & đăng `12` báo cáo cũ + `FU-550`**, **`QD-056 D2` & `H0018/H0020/H0021`** `QUÁ_HẠN 2026-12-29`, `DX-TRUY-NGUON-20261231`), `S-HT` (`<=12/01`), `S-DEV` (`31/12 15:18..19:20`), `S-DASH` (chờ dry-run `B-WAVE1`).

TanPhatAI cần làm: kiểm chéo `REPORT_V11401.md` cùng `4` JSON bằng chứng (`bang_66_dong v1.1`, `RUNNER-LOG-01 v2`, `29/12 MT/MB/MN`, `428` ô tách `GỐC/NGỌN`), xác nhận phiếu cài riêng `F-PROMPT-C` tách bạch ca lỗi lịch sử với `6/6` ca sạch, xác nhận không đoán bù `CHUA_TRUY_DUOC_DO_KHONG_LUU`, và giữ nguyên **`26/26` mã (`0` đóng)** cùng **`FU-551`**.
