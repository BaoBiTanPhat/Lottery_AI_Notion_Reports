# V11408 — Chỉnh đúng trọng tâm `2` VPS song song (`Vietnix Final A` ↔ `Hermes Final Shadow v3.0`), Kiểm toán `9` model & key trên `srv2277540`, Bản đồ `3` nguồn, Mổ Prompt thật/`Nguồn Phúc` `5` năm & Walk-forward ML/Liên miền

> **Phạm vi bản công khai đã lọc (`2026-12-31 22:55 VN`):** `\$0,00` API trả phí · `0` sửa `web/` · `0` ghi/cài/restart `vietnix` hay `srv2277540` (**chưa bật live `Hermes v3.0`**, **chưa áp Phương án B hoãn `Retrain 03/01`**, `paused=false`) · `0` lộ ký tự khóa API · `4/4` SHA-16 LF khóa `B-WAVE1` bất biến · `0` push kho mã nguồn · `0` `.py`/`.diff`, IPv4, email, khóa bí mật, đường dẫn quản trị gốc.
> **Liên kết chéo:** nối tiếp [V11407](../V11407_DIEU_PHOI_6_TUYEN_FINAL_B_VA_GOI_HERMES_20261231/REPORT_V11407.md) (`381ca4b`) và [REPORT_V11400.md §44](../V11400_KIEM_TOAN_SHADOW_LUAT7NGAY_SDASH_20261227/REPORT_V11400.md).

---

## 1. Tóm tắt — Sửa thẳng chỗ lệch trọng tâm & `1` hộp quyết định duy nhất

**Nhận lỗi & chỉnh đúng trọng tâm ngay đầu báo cáo:** ở `V11406–V11407`, em đã để phần *sao lưu gói Hermes phòng hết hạn* và *các luồng Windows re-sum đầu vào `A` (`B-WAVE1`, `SC-V1`)* lấn át mục tiêu chính. **Sự thật hiện tại (không vòng vo):**
- **`SV2-WAVE1` (`v2.2`) ĐÃ chạy live thật trên VPS Hermes (`26–28/12`, `9/45` ô, `P0 72/81 + Opus P1 9/9 = 81/90` lượt đúng hạn)** và bị **dừng có chủ đích lúc `2026-12-29 00:36 VN`** (`DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN`, `V11400 §23`).
- **Từ sau `28/12` đến nay: `0` biên nhận live mới trên VPS Hermes**, `0` dòng `crontab` đang bật, `0` `systemd` timer đang bật. **`B-WAVE1` (`9` ô) và `Pilot v2.1b` chạy trên `windows_dev`, KHÔNG thay thế Final Shadow trên Hermes.** **`Hermes v3.0`** vừa dựng xong ở lượt này mới qua kiểm thử offline (`16/16 PASS`, `\$0,00`), **chưa chạy live trên Hermes**.
- **Gói sao lưu ngoài VPS + bản kiểm chứng lần `2` (`209.771 B` `.zip`, `testzip OK`)** chỉ là **dự phòng lịch sử trước hạn VPS `15/01/2027`**, KHÔNG chứng minh Final Shadow đang chạy live.
- **Khóa OpenRouter trên VPS Hermes (`/etc/shadow-v2/openrouter.env`):** kiểm trực tiếp `RO` dưới đúng quyền **`shadowv2-gen` (`uid=997, gid=987, 0o400, 146 B`)**: **`readable=true`, `endpoint_matches_openrouter=true`, `key_non_empty=true`, `key_starts_with_sk_or_v1=true`, `key_char_length=73`, `parse_error=null`** (**`0` ký tự khóa bị lộ, `0` lý do xin cấp lại key mới!**).

### Ba quyết định tách bạch duy nhất chờ Owner (không bắt anh đọc dài)

| # | Quyết định | Đổi gì · Máy · Kỳ đầu | Trần chi USD | Dừng / Quay lui | Dòng trả lời gọn |
|---|---|---|---|---|---|
| **1** | **Bật live `Hermes v3.0`** *(tự sinh `Stat Top-30 + 4 ML + 3 dẫn xuất + 9 AI Hermes + F-PROMPT-B/C + F-BT` đối chứng `Vietnix Final A`)* | Tạo `/opt/final-shadow-v3/venv` (trống `81 GB`), đặt dưới `shadowv2-gen`/`shadowv2-scorer` trên `srv2277540`, giữ nguyên `v2.2` cũ · Kỳ đầu **`2027-01-01 MN`** (`15:43:15 VN`) | Dùng lại **đúng key hiện có** · **`\$1,50/ngày`**, **`\$15,00/đợt`** (`14` ngày) | `systemctl disable --now final-shadow-v3.timer final-shadow-v3-score.timer` | `DUYET HERMES V3 LIVE 20270101 · TRAN \$1.50/NGAY · \$15/DOT` |
| **2** | **Lô AI sandbox kiểm `B0/B2/B4`** *(chỉ kiểm định dạng/kỷ luật giữ `#1`, **tách hẳn Pilot & `FINAL A`**)* | `3` ngày × `3` miền × `3` bậc (`27` lượt/model) | **`\$3,00` cứng** *(hoặc bản rẻ **`\$0,60`** bỏ Opus)* | Tự dừng cứng khi `spent + worst_case > trần` | `Duyệt trần cứng \$3,00 sandbox riêng kiểm B0/B2/B4` |
| **3** | **Việc vận hành RIÊNG: Phương án `B` hoãn `Retrain 03/01`** *(không liên quan `Final B`/`Hermes`)* | Hiện vẫn **`paused=false`** trên `vietnix` | `\$0,00` | Bắt buộc tên `P1` (gỡ đêm `09/01`) & `P2` (kiểm trước `10/01 02:00`) | `Duyệt áp B hoãn 03/01; P1=<tên>, P2=<tên>` |

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2026-12-31T22:25:44+07:00` (mở đầu lời Owner):**
  > *«Có nhiều vấn đề em đang đi lệch lạc , lan man chưa chuẩn em cần xem kỹ lại các phân tích đánh giá bên dưới và xử lý ngay cho anh»*
- **Kèm toàn văn chỉ thị tổng lực duy nhất `2` VPS (`Vietnix Final A` ↔ `Hermes Final Shadow` tự sinh số) & Phụ lục gốc Prompt/ML:**
  1. Kiểm trực tiếp `RO` VPS Hermes: dàn **`9` model cũ**, key hiện có, dịch vụ/lịch, lý do dừng sau `28/12`, dựng runner mới + `1` phiếu bật live; kiểm `13/13` task theo máy thực thi & biên nhận (không dựa chữ `RUNNING`).
  2. Dựng **Bản đồ `3` nguồn** (`code thực chạy × changelog/báo cáo × biên nhận ca thật`) trên `Vietnix`.
  3. Mổ **Prompt thực gửi (`RM-14`)**, bảng từng đoạn **Nguồn Phúc** (`GIỮ/TÁCH/BỎ/CẦN_THỬ`), kiểm ngoài mẫu `90 kỳ cùng thứ` + `lift`/Bonferroni, `5` bậc prompt `B0..B4` & phiếu trần chi sandbox riêng.
  4. Chạy **ML đối chứng cặp `ARM_0/ARM_1/ARM_2`**, **Walk-forward `Frozen/7d/30d`**, và **liên miền theo giờ dữ liệu thực nhận `lottery_results.created_at`**.
  5. Mổ ca **`TOTAL`** làm rơi AI trúng `#1` + quét đơn biến `3` cơ chế kèm cả **ca cứu được lẫn ca đang thắng bị mất**.
  6. Sổ kiểm **`tầng × biến × model × miền × mốc thời gian`** (`CHƯA_KIỂM` khóa máy `RM-15`), `22/22` mục kế thừa chuẩn `2` VPS, rerun `Final B` sandbox (`437/437` khớp tham chiếu ≠ thắng `A`), và **Phản biện mù độc lập 2 lượt**.

---

## 3. Đào bới / phát hiện

### 3.1. Ba lớp nguồn `§62` (`A60`)
- **`OWNER_SAID`:** chỉ thị `2026-12-31T22:25:44+07:00` (mục 2), yêu cầu chỉnh đúng trọng tâm `2` VPS song song, kiểm `9` model + key trên Hermes, không xin lại key, không lấy replay/Windows giả làm Hermes live.
- **`CODE_DID`:** toàn bộ `5` đội chạy `\$0,00` API, `0` sửa `web/`, `0` ghi `vietnix`/`srv2277540`, `4/4` SHA-16 khóa `B-WAVE1` nguyên vẹn; kiểm trực tiếp `RO` cả `srv2277540` lẫn `vietnix` (`mode=ro`, `PRAGMA query_only=ON`).
- **`DOC_SAID`:** phát hiện **`7/12` tệp `web/backend/` live trên `vietnix` chưa đồng bộ về kho local** (`F-539a`: `main.py`, `scheduler.py`, `database.py`; `F-BT`: `gpt_analyzer.py`, `meta_data_collector.py`, `station_identity.py`, `statistical_analyzer.py`), và **`7` điểm lệch `DOC_SAID ≠ CODE_DID`**.

### 3.2. Bảng đối soát trực tiếp `9` model & key trên VPS Hermes (`srv2277540`, `RO 22:34 VN`)

- **Môi trường Python:** hệ thống `3.12.3` (`0/8` gói ML/HTTP); **`/opt/shadow-v2/venv/bin/python3`** có `numpy=True, httpx=True` (thiếu `scipy, sklearn, lightgbm, xgboost, torch, pandas`); `python3 -m venv` khả dụng; đĩa trống **`81G`**; `/opt/final-shadow-v3` chưa tồn tại.
- **Lịch chạy hiện tại:** `crontab` (`root`/`shadowv2-gen`/`shadowv2-scorer`) = **`0` dòng active**; `systemd` timer khớp `shadow|hermes|lottery|final|sv2` = **`0` active**; `hermes-gateway.service`, `lottery.service`, `lottery-giam-sat.timer` đều `disabled`.
- **Tổng kết `SV2-WAVE1` (`26–28/12`, `9` biên nhận gốc):** `P0` **`72/81`** + nhánh phụ **`Opus P1` (`SH_P1_PHUC_DISCIPLINE`, lượt prompt thứ `2` trên cùng Opus 4.6, KHÔNG phải model thứ `10`, không góp `TOTAL` gốc) `9/9`** = **`81/90`**.

| Model ID (cấu hình gốc `v2.2`) | Vai trò / Góp `TOTAL` | Bật live hôm nay | User thực thi | Đúng hạn (`/9`) | Lần gọi thành công cuối (VN · Miền · Provider · Latency) | Sau `28/12` | Lý do dừng |
|---|---|---|---|---:|---|---|---|
| `anthropic/claude-opus-4.6` | `core_4_contributes_TOTAL` / góp=Có | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:20+07:00 · MB · Claude Platform on AWS · 6354.8 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `google/gemini-3.5-flash` | `core_4_contributes_TOTAL` / góp=Có | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:20+07:00 · MB · Google · 5794.4 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `openai/gpt-5-mini` | `core_4_contributes_TOTAL` / góp=Có | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:20+07:00 · MB · Azure · 7618.8 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `moonshotai/kimi-k2.5` | `core_4_contributes_TOTAL` / góp=Có | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:20+07:00 · MB · Amazon Bedrock · 3318.4 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `openai/gpt-oss-120b` | `benchmark_5_non_blocking_no_TOTAL` / góp=Không | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:35+07:00 · MB · Crusoe · 2930.3 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `deepseek/deepseek-v4-pro` | `benchmark_5_non_blocking_no_TOTAL` / góp=Không | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `1/9` | 2026-12-26T17:47:22+07:00 · MB · Alibaba · 10472.0 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `anthropic/claude-sonnet-5` | `benchmark_5_non_blocking_no_TOTAL` / góp=Không | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:35+07:00 · MB · Claude Platform on AWS · 3233.7 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `deepseek/deepseek-v4.1-flash` | `benchmark_5_non_blocking_no_TOTAL` / góp=Không | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `8/9` | 2026-12-28T17:47:35+07:00 · MB · CoreWeave · 17571.8 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |
| `google/gemini-3-flash-preview` | `benchmark_5_non_blocking_no_TOTAL` / góp=Không | Không (tắt) | `shadowv2-gen (uid=997) / systemd+cron hien TAT (0 lich active)` | `9/9` | 2026-12-28T17:47:35+07:00 · MB · Google · 2849.5 ms | Không | DUNG_SOM_KHONG_CHON_LAM_UNG_VIEN (lệnh Owner 2026-12-29T00:33:31+07:00, dừng 2026-12-29T00:36:00+07:00, hoàn thành 3/... |


### 3.3. Sổ ngoại lệ `13/13` task Windows theo Máy thực thi & Biên nhận (`0` task sinh số trên Hermes)

| Task ID | Máy thực thi thật | Nhóm nhiệm vụ | Lần kích hoạt cuối | Bước lỗi | Biên nhận hoàn thành (`SHA-16 LF`) | Phụ trách |
|---|---|---|---|---|---|---|
| `task-4690` | windows_dev (`0` trên Hermes) | Pilot AI | `2026-12-31T15:20:12.157333+07:00` | LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION | MN:`e0d0c27af3117ddf` (OK) | Phiên điều phối chính (Pilot C-PROMPT) |
| `task-4496` | windows_dev (`0` trên Hermes) | B-WAVE1 | `2026-12-31T15:44:06+07:00` | — | MN:`549311df9fdc08f6` (OK) | Phiên điều phối chính (B-WAVE1) |
| `task-4691` | windows_dev (`0` trên Hermes) | Pilot AI | `2026-12-31T17:40:11.259642+07:00` | LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION | MT:`e2120d418ecc35c8` (OK); MB:`4cfece7f9e1882fb` (OK) | Phiên điều phối chính (Pilot C-PROMPT) |
| `task-4498` | windows_dev (`0` trên Hermes) | B-WAVE1 | `2026-12-31T17:46:47+07:00` | — | MN:`5300c51dbcfa6718` (OK); MT:`b67ee60ac126ce1f` (OK) | Phiên điều phối chính (B-WAVE1) |
| `task-4497` | windows_dev (`0` trên Hermes) | B-WAVE1 | `2026-12-31T17:57:07+07:00` | — | MT:`8d3185dfd405d20a` (OK); MB:`23fdebc609311d95` (OK) | Phiên điều phối chính (B-WAVE1) |
| `task-4499` | windows_dev (`0` trên Hermes) | B-WAVE1 | `2026-12-31T18:52:17+07:00` | Lệnh gộp shell bước 3 (DAILY SUMMARY Python f-string) từng exit 1; bước 1 auto-score & bước 2 OP-GAP-01 exit 0; biên nhận MB hợp lệ | MB:`547d5e7d83d83b52` (OK) | Phiên điều phối chính (B-WAVE1) |
| `task-4692` | windows_dev (`0` trên Hermes) | Pilot AI | `2026-12-31T18:57:37+07:00` | LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION | ALL:`e261942b933d348c` (OK) | Phiên điều phối chính (Pilot C-PROMPT) |
| `task-5768` | windows_dev (`0` trên Hermes) | Lịch cũ 30/12 | `—` | EXPIRED_ONE_SHOT_STILL_LISTED | — | Phiên điều phối chính (giám sát) |
| `task-5769` | windows_dev (`0` trên Hermes) | Lịch cũ 30/12 | `—` | EXPIRED_ONE_SHOT_STILL_LISTED | — | Phiên điều phối chính (giám sát) |
| `task-5899` | windows_dev (`0` trên Hermes) | Lịch cũ 30/12 | `—` | EXPIRED_ONE_SHOT_STILL_LISTED | — | Phiên điều phối chính (giám sát) |
| `task-5900` | windows_dev (`0` trên Hermes) | Lịch cũ 30/12 | `—` | EXPIRED_ONE_SHOT_STILL_LISTED | — | Phiên điều phối chính (giám sát) |
| `task-5901` | windows_dev (`0` trên Hermes) | Lịch cũ 30/12 | `—` | EXPIRED_ONE_SHOT_STILL_LISTED | — | Phiên điều phối chính (báo cáo) |
| `task-4825` | windows_dev (`0` trên Hermes) | Cổng Retrain | `2026-12-31T21:01:19+07:00` | — | ALL:`c53fbd0a02fa4ba1` (OK) | Phiên điều phối chính (F-ML) & Owner |


### 3.4. Bản đồ `3` nguồn & `3` Thí nghiệm ML trên `vietnix` RO (`\$0,00`, pure-RAM, parity `3,05e-06`)

- **`7` lệch `DOC_SAID ≠ CODE_DID`:** `7/12` tệp live chưa sync local (`F-539a`/`F-BT`; `FU-545` đã sync); train–serve skew `MN` (`27/12` vs `F-BT 28/12`, `211/740` dòng `hit=1` T3 chỉ nhờ Bến Tre); `_get_cross_region_momentum()` chưa lọc Bến Tre & thiếu tie-break (biên `MN 0,077–0,084`); docstring «20 features» vs `28` thật; `optuna_tune.get_tuned_params()` trả `{}` `9/9` cặp; `ai_chain 0,95` hạ `'18'` ở `MT 29/12 id=1522`; `pp1` (`factor=0,85`) `events=[]` khi `5` voter ML/tree tụ `'13'` ở `MN 31/12 id=1532`. **`cross_region_momentum` là đặc trưng `#1` của LightGBM sống cả `3` miền (`MN 14,5%`, `MT 15,7%`, `MB 15,2%`).**
- **ML #1 — Đối chứng cặp (`2026-11-01..12-30`, `n=60`, `train=300d`):**
  - **`ARM_0 → ARM_1` (chỉ làm sạch nhãn & retrain `MN`, giữ `MT EXACT 0,0`):** tăng `AUC` cả **`3/3` thư viện `MN`**: `LGBM 0,4890→0,5103 (+0,0213)`, `XGB 0,4991→0,5110 (+0,0119)`, `RF 0,5031→0,5226 (+0,0195)`. Lắp vào `TOTAL` `MN`: **`BT 22→27 (+5, cứu 13/mất 8), ST 39→40 (+1), RAW 50→53 (+3)`** (trong khi `ARM_0` tụt `ST 39→35, RAW 50→45`).
  - **`ARM_2` (`v2-B`, đổi `MT` `360/360` ngày `max_Δ=0,201`):** pha trộn (`MN TOTAL BT 22→23`; `MT TOTAL BT 23→24, ST 35→38`). ⇒ **`ARM_1` (`v2-A` + retrain `MN` sạch) thắng sạch & an toàn nhất.**
- **ML #2 — Walk-Forward (`2026-08-01..12-31`, `n=153`, `train < eval` nghiêm ngặt):**
  - **Hiệu ứng dương lớn nhất toàn thí nghiệm = sửa nhãn `F-BT` (`MN` `Monthly_30d 300d`):** **`LGBM 0,4990→0,5301 (+0,0311 AUC, BT 60→66, P@10 0,3915→0,4301)`**, `XGB 0,5065→0,5264 (+0,0199)`.
  - **Tần suất học lại (`Frozen / Monthly_30d / Weekly_7d`, `300d` sạch):** **`MB` quanh ngẫu nhiên (`0,491–0,504`)** mọi tần suất; `MT` mạnh nhất (`0,5534→0,5580→0,5586`); `MN` giảm nhẹ khi học quá dày (`0,5383→0,5301→0,5274`). **`300d > 180d`** (`MN/MT`). `ML-T1` trung tính.
- **ML #3 — Ma trận giờ thực nhận `lottery_results.created_at` (`1.006/1.006` dòng theo `BAN_DO_3_NGUON_DANG_CHAY_TUNG_SUA_CON_NGHEN_20261231.md`, `RM-15 4/4`):**
  - `MN` đủ `100%` đài `≤16:50`: **`153/153`** (`p50=16:38:38, max=16:48:45`, T3 `22/22`); `MT` đủ `100%` đài `≤17:50`: **`153/153`** (`p50=17:30:01, max=17:35:36`). Cảnh báo biên sát: `final_bundles` live `MT p90=16:47:41` (`max=16:57:32`), `MB p90=17:39:58`.
  - `5` nhánh (`Monthly_30d 300d`): `MN(D)→MT(D)` trung tính (giữ tắt `V10766`); **`MT(D)→MB(D)` tụt `3/3` (`−0,0048..−0,0069 AUC`)**; `MN(D)→MB(D)` tăng `AUC 3/3` (`+0,0036..+0,0082`) nhưng đảo chiều `BT/ST` giữa `LGBM (+8 BT)` và `XGB (−9)` / `RF (−3)` ⇒ chưa đủ bằng chứng bật live (`RM-04`).
- **Ca lỗi ML gốc tái hiện đầu-cuối (`2026-12-31 MN`, `bundle id=1532`):** `39` đuôi sạch → **`9`** lọt `TOP_N=30` (`30` rơi ngoài: `TN ĐB '42' #61`, `AG ĐB '87' #51`, `BT ĐB '38' #43`) → **`4`** model trúng (`'25'`, `'91'`, `'38'`, `'44'`) → **`4`** lọt `ranked[:10]` → **`0`** lọt `lo2=['13','23']` (`5` voter ML/tree tụ `'13'`, `pp1 events=[]`).

### 3.5. Mổ Prompt thật (`RM-14`), Bảng `8` nhóm Nguồn Phúc & Kiểm ngoài mẫu `5` năm (`5.197` ô)

- **Parity byte-level prompt `PB-22.0` (`2026-12-29 MN`):** bản local `14.496 ch` vs trace `vietnix` `14.540 ch` — lệch **đúng `44` ch** (` (không tính: Bến Tre)` + ` · không tính: Bến Tre`); cộng `2` nhãn này ⇒ **`sha256` khớp tuyệt đối `100%`** (`809552d11b2e7b96…`). `SH_P0=1.185 ch`, `SH_P1=1.329 ch`, `Pilot P_FINAL_GOC=14.968 ch`, `P_C1=15.292 ch`. `PHASE_FIRST_JSON_CONTRACT` đang tắt (`set()`).
- **Phân loại `4` nguyên nhân lỗi AI thật:** `Trả 1 số` (`64/75` `sec=null`, `10/75` `sec=""`, `1/75` thiếu khóa) = chính **`PROMPT`**, phụ `PROVIDER` (`PARSER=0/75`, `CAT_TOKEN=0/75`); `Đổi #1` (`4/8` Opus `REGIME_1`) = chính **`PROMPT`**; `Cặp trùng` (`6` dòng `3` AI lõi / `19` mọi model, `100%` `PRE_PB22`) = chính **`PARSER`**; `Trễ/rỗng` (`16` dòng `0` số) = chính **`CAT_TOKEN`**.
- **Kiểm định ngoài mẫu `90 kỳ cùng thứ` & `lift/Bonferroni` (`RM-18` · lưu ý `RM-21`):** `W_126` tình cờ vọt `43,65%` (`+11,09pp`), nhưng trên **`4.760` ô tiền-`W_302` (`2022–2026`)**: `W90_ky` BT **`31,81%` vs `32,24%` (`−0,44pp`, `z=−0,65`)**, `W90_nhay` **`−1,63pp` (`z=−2,45`)**, Xiên 2 `cung_dai_90` **`−0,25pp` (`z=−0,71`)**. Toàn bộ **`5.197` ô `2022–2026`**: `W90_ky` **`+0,09pp` (`z=+0,14`)**, Xiên 2 **`−0,12pp` (`z=−0,35`)**. `p_bonf < 0,05`: chỉ `7/437` (`1,60%`), trúng `1/7`. *(Lưu ý `RM-21`: các `z` trên chưa nhân VIF riêng theo cụm ngày do chưa đo VIF cho chính thước này — không mượn `VIF=2,92` của thước khác.)*
- **`5` bậc prompt sạch (`PRJ-PROMPT-COHERENCE-001`):** `B0_FINAL_PB22` mắc **`6 / 6 / 7` lỗi mâu thuẫn** (`MN/MT/MB`); **`B1..B4` = `0 / 0 / 0` lỗi**, `B4` giảm **`77,5%` token** (`1.020` vs `4.532` tok `B0` task4 MN). Ca E2E `2026-12-29 MN`: `B0` trả lặng lẽ `["81", None]`, `B2` trả `["81", "10"]` (`5.0 > 3.5`).

| Nhóm | Đoạn Nguồn Phúc | Loại | Thông tin thêm | Trùng `FINAL A`? | Bằng chứng ngoài mẫu / Phản ví dụ | Phán quyết |
|---|---|---|---|---|---|---|
| `PHUC-01` | Loại đài Bến Tre thứ Ba MN | `KỶ_LUẬT_PHIẾU` | Đảm bảo tập đài dự đoán và chấm điểm khớp đúng thị trường thực tế (không tính đài không nhận cược). | Đã tích hợp ở F-BT (chấm/header) & B-WAVE1; vẫn cần bảo toàn ở mọi prompt mới. | Trước F-BT, lịch sử MN thứ Ba dính đuôi Bến Tre làm phồng tập mẫu nền và chèn đài thừa vào prompt. | **`GIỮ`** |
| `PHUC-02` | Khuôn JSON phẳng 2 số khác nhau, cấm bịa ngoài dữ kiện | `KỶ_LUẬT_PHIẾU` | Hợp đồng trả phiếu máy đọc gọn, tách reason riêng từng số, cấm bịa số ngoài bảng dữ kiện. | Khác PB-22.0 hiện hành (PB-22.0 dùng JSON lồng 4 tầng + câu ép 1 số + ví dụ đảo 64↔46). | Giúp tránh lỗi cặp trùng/thiếu khóa; riêng yêu cầu 'ép đủ 2 số' cần kết hợp cấm bịa (nếu không có căn cứ độc lập thì để null, không bịa). Bản gốc Phúc dòng 592 ép chọn từ bảng max-100 nên AI vẫn có thể bịa lý do nếu dữ kiện phẳng. | **`TÁCH`** |
| `PHUC-03` | Confidence thang 0–10 với bắt buộc c1 > c2 (cấm bằng điểm) | `KỶ_LUẬT_PHIẾU` | Buộc AI phân biệt rõ thứ bậc niềm tin giữa #1 (bạch thủ) và #2 (phụ), chấm trung thực 0.5–3 khi yếu. | Một phần (PB-22.0 có strength 0–10 chung cả lượt, KHÔNG có điểm riêng từng số c1/c2). | Khắc phục mơ hồ giữa số chính và phụ; tuy nhiên c1 > c2 là thang thứ tự nội bộ, KHÔNG phải xác suất trúng hiệu chuẩn (calibration). Không dùng c1 làm trọng số tiền thật nếu chưa kiểm chứng ngoài mẫu. | **`TÁCH`** |
| `PHUC-04` | Cảnh báo 'max 100 số in-sample' & chống lặp kỳ cùng thứ trước | `TRỘN_HỖN_HỢP (Cảnh báo thống kê = KỶ_LUẬT_PHIẾU; Chống lặp/win-stay-lose-shift = SOI_CẦU)` | Nhắc AI rằng chọn max trong 100 số sẽ hồi quy về nền; chặn máy móc nếu 2 kỳ cùng thứ trước cùng số đều trượt. | FINAL A có cảnh báo chưa kiểm chứng ở khối ĐIỀU KIỆN nhưng không có luật chống lặp số trượt 2 kỳ. | B1 §3 đo 0/84 lượt kích hoạt chống lặp vì AI tự làm 'thắng giữ, thua đổi' (0/42 chọn lại sau thua, 17/21 sau thắng). V11212 đã bác giả thuyết lô rơi/bạc nhớ ⇒ thắng-giữ-thua-đổi không có lợi thế ngoài mẫu. Phần cảnh báo hồi quy nên GIỮ; luật chống lặp/đổi số theo kết quả cũ nên BỎ. | **`TÁCH`** |
| `PHUC-05` | Yêu cầu 2 tổ hợp tín hiệu độc lập cho 2 số | `KỶ_LUẬT_PHIẾU` | Ngăn việc cả 2 số cùng bám 1 chỉ báo duy nhất (tránh cùng sai một lượt). | Trùng tinh thần _KY_LUAT_HINH_THUC của FINAL A (cấm biến thể đảo/±1, đòi evidence độc lập). | Thực tế Pilot Opus REGIME_1 (n=8): khi cho phép #2 có điều kiện mà thiếu khóa vật lý #1, AI đổi #1 ở 4/8 cặp. Chỉ GIỮ khi gắn kèm bước khóa cứng #1 trước khi xét #2. | **`GIỮ`** |
| `PHUC-06` | Cô lập không đưa dữ liệu miền nguồn (chỉ tự học miền đích) | `SOI_CẦU` | Loại bỏ hoàn toàn dữ liệu miền nguồn (D/D-1 của miền khác) để không bị neo vào số vừa xổ nơi khác. | NGƯỢC hẳn FINAL A (FINAL A bơm MN D cho MT, MN/MT D cho MB, và D-1 cả 3 miền). | Đo trên W_120 (B1 §6.1): trong cửa sổ 53,2/41,9/32,0% (+8,6đ trên nền) nhưng ngoài mẫu 84 kỳ tụt còn 27/84 = 32,1% (−1,7đ so nền 33,8%). Kiểm nguồn xổ 2020–2026 không thấy lợi thế liên miền nhưng cô lập miền đích thuần túy cũng không thắng nền ⇒ nếu muốn so cô lập miền nguồn với cross-region phải thử trong sandbox riêng. | **`CẦN_THỬ`** |
| `PHUC-07` | Bảng 90 kỳ cùng thứ + lift / Bonferroni Xiên 2 (ghép số #2 theo #1) | `SOI_CẦU` | Cung cấp tỷ lệ cùng về cùng 1 đài, tỷ lệ nền, lift và p-value Bonferroni cho các ứng viên số #2 ghép với #1. | KHÔNG có trong prompt FINAL A (FINAL A dùng Pair Correlation cũ đã gỡ ở PB-22.0; xiên trong web tính riêng). | B1 §4.2 lộ lỗi DOC≠CODE 81/84 (bản 11/10 không dùng số #2 của AI mà ghi đè bằng cung_dai_90). Kiểm định ngoài mẫu mới của Đội 3 trên W_302 / W_126 / W_9 (mục 3 bên dưới) đo trực tiếp cả BT, ST≥1 và Xiên 2 cùng đài so với nền hypergeometric (RM-18). | **`BỎ (ghi nhận kết quả thực nghiệm tại Nhiệm vụ 3)`** |
| `PHUC-08` | Top-8 XS70 / P120 / P2 / P3 + Lô 3 số + tom_tat ≤ 25 từ + cầu cược ee88 | `NGOÀI_MIỀN / SOI_CẦU / UX_TRÌNH_BÀY` | Gộp nhiều mảnh khác nguồn gốc: XS70 + ee88/1xbet, bảng P120/P2/P3, luật Lô 3 số 90 kỳ, tóm tắt ≤25 từ lời thường. | XS70/ee88 hoàn toàn NGOÀI MIỀN xổ số; Lô 3 số không thuộc phạm vi BT/ST; tom_tat ≤25 từ là lớp UX hiển thị. | PHÁT HIỆN RM-10: GIAI_THICH_XS70.md và XS70_code_trich.py là bot cá cược bóng đá 'Xỉu Muộn 70' phút 68–70 O/U + đặt lệnh EE88/1xBet — tuyệt đối KHÔNG đưa vào hệ xổ số (BỎ). P120 bị lỗi đếm nháy thành kỳ (B1 §6.2: 141 chỗ/78 hồ sơ AI đọc nhầm) + đếm đôi 25 dòng đài trùng (20/84 bảng) (BỎ). Lô 3 số khác sản phẩm (TÁCH riêng nếu sau này cần). tom_tat ≤25 từ không thuật ngữ chỉ là lớp giao diện người đọc (TÁCH sang frontend, cấm bắt AI cắt chữ làm mất căn cứ kỹ thuật). | **`BỎ (riêng tom_tat ≤25 từ & Lô 3 số: TÁCH khỏi lõi BT/ST)`** |

### 3.6. Ngọn `TOTAL`: Quét đơn biến `3` cơ chế (`W_126` → kiểm mù `W_302` → `W_9`)

- **Mổ ca AI trúng `#1` bị `TOTAL` đè:** `W_9` live **`12/12` (`100%` bị `ML_TREE_META` đè)**; `W_126` **`90/98` rơi** (`ML_TREE_META=75`, `AI_TOKEN=9`, `ML_SEQ_COMBO=6`; `2` ca `3/3` AI cùng trúng). **Phát hiện `RM-13`:** `main.py:10692–10702` cắt `[:10]` trước khi lưu DB — khôi phục **`1.211` dòng thành phần** ngoài Top-10 trên **`354` ô**.
- **Biến thể duy nhất có `dBT > 0` trên cả `W_126` lẫn `W_302` và `≥ 0` mọi thước trên cả `3` cửa sổ: `A2_CAP50_FULL` (`ML_TREE_META ≤ 50%`):** `W_126` (`dBT +1 [1/0, p=1,0], dST_off +4 [p=0,125], dST_all +3, dRAW +4`), `W_302` (`dBT +4 [6/2, p=0,289], dST_off 0, dST_all +5, dRAW +8`), `W_9` (`0/0/0/0`) — **chưa có ý nghĩa thống kê, chỉ đáng đưa vào theo dõi tiến** (`RM-21`: chưa đo VIF riêng cho thước `TOTAL` nên không mượn `VIF=2,92`). *(`A2_CAP50_SLOT2` cũng `≥ 0` mọi thước trên cả `3` cửa sổ nhưng giữ `dBT=0`.)*
- **Các biến thể đảo chiều hoặc âm ngoài mẫu (không chọn):** `A3_CAP40_FULL`, `A4_CAP35_FULL`, `A5_DERIVED_X05`, `A6_DERIVED_X00` (lặp âm `BT`), hệ số `#2 = 0,50 / 0,75`, và cả `2` tie-break (`Δ ≤ 0,02 / 0,03`).
- **Tái hiện `2` ca `TOTAL`:** `2026-09-30 MB` (`["64","64"]` cộng đúp `+0,0230`; `CAP40+FPC` đảo `['89','91']` mất BT `'91'`) và `2026-12-29 MT` (`3/3` AI chốt `#1='18'` trúng thật bị `4` phiếu `ML_TREE_META` đẩy `'24'` lên `#1`).
- **Lưu ý `PRJ-MONTHLY-WIN-LOSE-001`:** `+1 RAW` trên `W_9` (`7/18→8/18`) của `PHUC_2FAM`, `SLOT2_CAP40`, `FULL_CAP40` đều chỉ từ `2026-12-31 MB` (`1/2→2/2`), **không tăng kỳ thắng `ST≥1`**.

### 3.7. Sổ kiểm `8` tầng × `12` cột (`39` dòng, `15` khóa **`CHƯA_KIỂM`**, `RM-15 6/6 DENY + ALLOW`) & `22/22` mục kế thừa chuẩn `2` VPS

- **`Final B` Sandbox rerun (`kiem_thu_hoi_quy_final_b_ban_sao.py`):** **`18/18 PASS` (`rc=0`, `2,811s`)**, **`437/437` khớp kết quả tham chiếu tái lập — KHÔNG phải `437` ô thắng `A`**.
- **Hạn VPS Hermes `15/01/2027`:** là hạn chốt nơi chạy live `Final Shadow` tiếp theo (gia hạn Hermes hoặc chuyển sang VPS Linux đối chứng khác chậm nhất `12/01`), **KHÔNG phải hạn bắt buộc đưa `Final B` lên thay `Final A` trên `Vietnix`**.

| Mã mục | Nguồn gốc | Đích trong kiến trúc `2` VPS | Ghi chú chống tính trùng |
|---|---|---|---|
| `PHUC-01__F_BT` | `NGUON_PHUC` | **`Live Vietnix Final A`** | Đã live tầng chấm & ngữ cảnh trên Final A từ 28/12 (QD-108) — KHÔNG tính là cải tiến mới của Shadow; riêng đồng bộ ML MN v2-A/v2-B nằm ở Final B Sandbox. |
| `PHUC-02__P_C1_F_PROMPT_A_B` | `NGUON_PHUC` | **`Chỉ đo riêng`** | Pilot v2.1b (P_C1) đang đo riêng (8/82 cặp, RM-04); F-PROMPT-B chỉ ở sandbox; chưa đưa vào Live A. |
| `PHUC-03__TOP8_P120_P2_P3_AUTO_BET` | `NGUON_PHUC` | **`Đã bác bỏ`** | Bác bỏ P120/P2/P3/auto-bet; riêng PHUC_CONSENSUS_2FAM (SC-V1) tách đo tiến cứu từ 01/01 (live_sc_v1=0, W_302 đảo chiều -10 ST_all). |
| `HERMES-01__539C_V3` | `HERMES` | **`Live Vietnix Final A`** | Đối chiếu đa nguồn 539c v3 đã nằm trong scraper.py Live A — không tính là nâng cấp mới của Shadow. |
| `HERMES-02__F_539A` | `HERMES` | **`Live Vietnix Final A`** | F-539a đã live trên vietnix từ 27/12 22:50 (QD-109, đạt D+3=31/12) — không tính là cải tiến mới của Shadow. |
| `HERMES-03__WRITE_ONCE_CUTOFF_OP_GAP_01` | `HERMES` | **`Ứng viên Hermes v3.0`** | Vỏ vận hành niêm phong write-once O_EXCL, cutoff & OP-GAP-01; KHÔNG tính là tăng WIN hay bằng chứng đã học phương pháp dự đoán Hermes. |
| `HERMES-04__TOTAL_DE_F14_E3_RULEH_JEV` | `HERMES` | **`Đã bác bỏ`** | Bác bỏ toàn bộ công thức dự đoán Hermes (TOTAL D/E, F14, E3, Rule H, JEV, HERMES_ASOF14D) vì tụt BT/ST. |
| `HERMES-05__DIEN_TAP_KHOI_PHUC_TAM` | `HERMES` | **`Chỉ đo riêng`** | Gói khôi phục offline goi_hermes_ngoai_vps_20261231 (3/3 DB ok, replay 9/9 ô). Chạy trên máy Hermes hay gói backup ≠ đã học phương pháp Hermes. |
| `FINAL-01__PB22_CONTEXT_ONLY` | `FINAL_GOC` | **`Live Vietnix Final A`** | Prompt thuần ngữ cảnh PB-22.0 (QD-094) đang live; Đội 2 V11407 chứng minh là nguyên nhân gốc 1-số. |
| `FINAL-02__ROSTER_3AI_4ML_DERIV` | `FINAL_GOC` | **`Live Vietnix Final A`** | Đội hình 10 phiếu hợp lệ (3 AI + 4 ML + 3 dẫn xuất) đang live. |
| `FINAL-03__MINED_RULES_OFF_AND_WR_GATE` | `FINAL_GOC` | **`Live Vietnix Final A`** | MINED_RULES_MODE='off' & cổng BT/WR (MB 0/0 từ V11220) đang live. |
| `FINAL-04__PP1_CONVERGENCE_DAMPENER` | `FINAL_GOC` | **`Live Vietnix Final A`** | PP-1 giảm hội tụ (×0.85 MN/MB, 1.0 MT) đang live. |
| `FINAL-05__V10640_MN_OVERRIDE` | `FINAL_GOC` | **`Live Vietnix Final A`** | V10640 ghi đè BT chỉ bật MN (MT/MB tắt) đang live. |
| `FINAL-06__MT_LANE_FUSION_095_115` | `FINAL_GOC` | **`Live Vietnix Final A`** | Hệ số làn MT (0.95 ai_chain, 1.15 rerun_post_mn) đang live. |
| `FINAL-07__F_LOCK_MN_SAT_V10781_E5` | `FINAL_GOC` | **`Live Vietnix Final A`** | Chính sách nghỉ khóa tiền MN Thứ Bảy (chủ đích V10781 E5) đang live. |
| `FINAL-08__F_PROMPT_C_A_FIX_B2_FIX` | `FINAL_GOC` | **`Final B Sandbox`** | Vá vệ sinh cộng đúp ['XX','XX'] (A_FIX/B2_FIX) ở Final B Sandbox; chưa cài Live A. |
| `FINAL-09__B1_D6_CAP40` | `FINAL_GOC` | **`Final B Sandbox`** | FULL_CAP40 OFF mặc định trong Final B (mất 14 ca BT tổng hợp); SLOT2_CAP40 chỉ đo riêng. |
| `FINAL-10__B2_EQ_ELIG` | `FINAL_GOC` | **`Final B Sandbox`** | Trọng số đều output-eligible chỉ giữ đo song song bản sao (chưa ưu thế rõ). |
| `FINAL-11__B3_CNT_S1_COMBO_NO_TOKEN` | `FINAL_GOC` | **`Chỉ đo riêng`** | Mốc đối chiếu chi phí 0-AI (eval-only, lọc khỏi Live A). |
| `FINAL-12__PP5_FAMILY_BONUS` | `FINAL_GOC` | **`Đã bác bỏ`** | Đã tắt cứng ENABLE_FAMILY_BONUS=False. |
| `FINAL-13__LEGACY_G8_DH1_RIDGE_DROP_SMART` | `FINAL_GOC` | **`Đã bác bỏ`** | Bác bỏ các thử nghiệm thua cũ (DH-1.0/G8 MB, D2 bỏ smart-ensemble, Ridge 8-feat); FU-493 giữ diff riêng. |
| `FINAL-14__ML_T1_T4_PATCHES` | `FINAL_GOC` | **`Final B Sandbox`** | ML-T1/T3 kiểm cô lập trong Final B Sandbox (T10/T11); ML-T2/T4 giữ dạng diff riêng chờ sau 03/01. |

---

## 4. Hướng xử lý và vì sao chọn

1. **Ưu tiên số `1`:** trình gọn phiếu bật live **`Hermes v3.0`** trên đúng `srv2277540` dùng lại key hiện có (`\$1,50/ngày`, `\$15,00/đợt`) để khép khoảng trống live sau `28/12`.
2. **Ưu tiên số `2`:** ưu tiên kỹ thuật **`ARM_1` (`v2-A` + làm sạch nhãn & retrain `MN`, giữ `MT` `EXACT 0,0`)** sau khi Owner xử lý phiếu vận hành `Retrain 03/01` — vì là đòn bẩy ML lớn nhất toàn thí nghiệm (`+0,0311 AUC` walk-forward `MN`, `+5 BT` `TOTAL` `MN`).
3. **Loại sớm hướng yếu:** bác bỏ `90 kỳ cùng thứ` & `XS70` (bóng đá) của Phúc, `MT(D)→MB(D)`, `DERIVED×0.5/×0.0`, tie-break `Δ≤0.02/0.03`, `HERMES_ASOF14D`. Chỉ giữ **`A2_CAP50_FULL`** và **`B2/B4` (sau khi kiểm trần `\$3,00`)** làm giả thuyết đo tiến.

---

## 5. Đã làm gì

- Thư mục phiên `tong_luc_vietnix_hermes_final_b_20261231/` (`18` tệp: `7` script `.py` tên sạch `_v11208`, `5` MD báo cáo/phiếu, `6` JSON bằng chứng `ket_qua_doi1..6_*.json`).
- Bản sao kiểm chứng Hermes lần `2` tách biệt: `E:/ban_giao_hermes/goi_kiem_chung_lan2_20261231/` (`71` tệp, `0` sai lệch SHA-256) + `goi_kiem_chung_lan2_compact_20261231.zip` (`209.771 B`, `testzip OK`).
- Cập nhật `docs/SO_TUONG_TAC_OWNER.md`, `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, `26/26` mã, `0` đóng), `REPORT_V11400.md` (`## 44`), `evidence/` (`6` JSON sạch sau phản biện).

---

## 6. Cổng kiểm

- `git diff web/` = **trống**; `4/4` SHA-16 LF khóa `B-WAVE1` **khớp tuyệt đối** (`3fc5ff5cc3fd8237`, `890a1267fe48dd5d`, `5661167d059cb6e3`, `55ec63d518a9ad8b`).
- Đội 1: key `shadowv2-gen` `OK` (`0` lộ ký tự), **`Hermes v3.0` `16/16 PASS`**, `.zip` `testzip OK`.
- Đội 2: parity RAM vs hàm sống `3,05e-06`, cổng nhân quả `created_at` **`4/4 PASS RM-15`**.
- Đội 3: parity byte-level `PB-22.0` **`100%`**, `PRJ-PROMPT-COHERENCE-001` `B1..B4 = 0/0/0`.
- Đội 4: **`437/437` khớp `FINAL_A`**, `0` vi phạm bảo mật.
- Đội 5: **`39` dòng `8/8` tầng `12/12` cột (`15` `CHƯA_KIỂM`)**, **`RM-15 6/6 DENY + ALLOW`**, rerun `Final B` **`18/18 PASS`**.
- Đội 6 (Phản biện mù độc lập `2` lượt): **Pass 1 `PASS_WITH_NOTES`** (`hard_data_contradictions=[]`, đã chỉnh đủ `5` ghi chú biên tập/truy vết + `1` tiểu tiết `F-TOTAL`) → **Pass 2 `PASS` (`7/7` tiêu chí `C1..C7` `PASS`, `hard_data_contradictions=[]`)** ([ket_qua_doi6_phan_bien_doc_lap_v11408_20261231.json](evidence/ket_qua_doi6_phan_bien_doc_lap_v11408_20261231.json)).

---

## 7. Vướng vấp

- `srv2277540` `/opt/shadow-v2/venv` thiếu `scipy/sklearn/lightgbm/xgboost/torch/pandas` → cần tạo `/opt/final-shadow-v3/venv` khi bật `Hermes v3.0`.
- `7/12` tệp `web/backend/` trên `vietnix` chưa đồng bộ về kho local (`F-539a`/`F-BT`).
- `main.py:10692–10702` cắt `[:10]` trước khi lưu DB (`1.211` dòng thành phần đã khôi phục ở `Đội 4`).
- `task-4690..4692` JSONL thiếu `exit_code`/`runner_version`.
- Manifest local cũ (`RM-01`, `195,64h` theo `doi2`); `12` báo cáo công khai cũ thiếu `V11399..V11386` (thuộc `FU-551`).

---

## 8. Gỡ về

- Phiên này **`0` sửa `web/`, `0` ghi `vietnix`, `0` ghi `srv2277540`, `0` chạm `B-WAVE1`/`Pilot`**. Không cần quay lui production.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

### A. `FINAL` (`vietnix` — `15` mã)
- **`F-KEY`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=26/12..31/12` ĐẠT; chờ `D+7=02/01/2027`).
- **`F-493`** (`FU-493`) — **`QUÁ_HẠN 2026-12-19`** · `LINUX_LAB_PROVEN_ISOLATED_VM`, `NOT_DEPLOYED`.
- **`F-539a`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=28/12..D+3=31/12` ĐẠT; chờ `D+7=04/01/2027`).
- **`F-539b`** — `ĐÃ_PHÁT_HIỆN` (giữ DB gốc, sau `04/01/2027`).
- **`F-539c`** — `ĐÃ_PHÁT_HIỆN` (`id=31`, `KG 18/10`, `ĐN 02/09`, `235` dòng cũ, `E2 < 04/02/2027`).
- **`F-BT`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=29/12`, `D+1=30/12` ĐẠT; chờ `D+3=01/01`, `D+7=05/01/2027`). **`V11408`:** `ARM_1` (`v2-A` + clean `MN` retrain) thắng sạch (`+0,0311 AUC`, `+5 BT` `MN`).
- **`F-LOCK-MN`** — `CO_CHU_DICH_V10781_E5` (`31/12` ĐẠT; `02/01` & `09/01` nghỉ theo chính sách).
- **`F-PROMPT`** — `ĐANG_CHẠY_V2_1B_OPUS` (`8/82`) · **`V11408`:** parity byte-level `PB-22.0`, `B0` `6/6/7` lỗi vs `B1..B4 = 0/0/0`, phiếu trần `\$3,00` riêng.
- **`F-ML`** — `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (`paused=false`, chờ `P1`/`P2`) · `Walk-forward 153d`: `300d > 180d`, `MB` ngẫu nhiên, `MT→MB` âm `3/3`.
- **`F-TOTAL`** — `ĐANG_ĐO_LIVE` (`9/45` `B-WAVE1`) · `A2_CAP50_FULL` duy nhất `dBT>0` trên `W_126`/`W_302` & `≥0` trên `3` cửa sổ (chưa ý nghĩa TK; `A2_CAP50_SLOT2` cũng `≥0`, `dBT=0`) · `Final B` rerun `18/18 PASS` (`437/437` khớp tham chiếu).
- **`F-545`** (`FU-545`) — **`QUÁ_HẠN 2026-12-24`** · `DEPLOYED_PENDING_LIVE_VERIFY` (`CHƯA_KIỂM` hết phiên thật).
- **`F-546/547`** (`FU-546` **`QUÁ_HẠN 2026-12-26`** · `FU-547` đến hạn **`2026-12-31`**) — `NOT_DEPLOYED`.
- **`F-496`** (`FU-496`) — **`QUÁ_HẠN 2026-12-24 & 2026-12-28`** (`CHƯA_KIỂM` mắt xem `7` trang).
- **`F-GON`** — `ĐÃ_PHÁT_HIỆN` (`0` xóa, kiểm kê `RM-20`, sau `08/01/2027`).
- **`F-QT`** — `ĐÃ_ĐỒNG_BỘ V11408` · **`FU-551`** **`QUÁ_HẠN 2026-12-26`** (còn push kho mã riêng + `12` báo cáo cũ `V11386–V11399`) · **`FU-550`** đến hạn **`2026-12-31`** · `QD-056 D2/H0018..21`: **`2026-12-29`**.

### B. `SHADOW` (`srv2277540.hstgr.cloud` — `11` mã)
- **`S-HT`** — Dự phòng ngoài VPS + **bản kiểm chứng lần `2`** (`.zip` `209.771 B`, `testzip OK`); hạn VPS `15/01/2027` là hạn chốt nơi chạy live `Final Shadow`.
- **`S-KEY`** — **`V11408`:** kiểm nạp `RO` dưới `shadowv2-gen` đạt (`0o400`, `endpoint=OK`, `sk-or-v1=true`, `len=73`, `0` lộ ký tự).
- **`S-PROMPT`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2` (`Opus P1` `9/9`, không phải model thứ `10`).
- **`S-ML`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2` (cần tạo `/opt/final-shadow-v3/venv` khi bật `v3.0`).
- **`S-LIVE`** — **`SV2-WAVE1` đã dừng `29/12 00:36 VN` (`9/45`, `0` biên nhận sau `28/12`)**; **`Hermes v3.0`** `16/16 PASS` offline, **chờ Owner duyệt phiếu bật live (`\$1,50/ngày`, `\$15,00/đợt`)**.
- **`S-DEV`** — `13/13` task `windows_dev` (`0` chạy trên Hermes); `live_sc_v1=0`.
- **`S-TOTALVAR`** — `ĐÃ_SỬA_BẢN_SAO` (theo dõi riêng `A2_CAP50_FULL`).
- **`S-DASH`** — `ĐÃ_SỬA_BẢN_SAO` (`v1.3`, `21/21 PASS`, `NOT_DEPLOYED`).
- **`S-HIST`** — `TÁCH_2_GÓI` (`v2.2` đã sao lưu `2` bản độc lập; `B-WAVE1` sau `12/01/2027`).
- **`S-EVAL1`** — `ĐANG_THU_THẬP` (`B-WAVE1 9/45`, `Pilot v2.1b 8/82`, `SC-V1 0`, `Hermes v3.0` chờ bật).
- **`S1-REF`** — `BLOCKED` (quyền thư mục trên `vietnix`, giữ nguyên).

TanPhatAI cần làm: kiểm độc lập `6` hiện vật JSON trong `evidence/` (ưu tiên: trạng thái thật `srv2277540` `0` biên nhận sau `28/12` + key `shadowv2-gen` `OK` + phiếu bật `Hermes v3.0`, `ARM_1` `MN` `+0,0311 AUC` walk-forward, `5`-năm `5.197` ô bác bỏ `PHUC_W90_KY` & `XS70` bóng đá, `B0 6/6/7` vs `B1..B4 0/0/0`, `A2_CAP50_FULL`, sổ `39` dòng `15` `CHƯA_KIỂM`), nhắc Owner `3` quyết định tách bạch (bật `Hermes v3.0`, trần `\$3,00` sandbox prompt, `P1/P2` Phương án `B` `Retrain 03/01`), và giữ đủ `26/26` mã (`0` đóng) gồm `FU-551`, `FU-550`, `FU-547`.
