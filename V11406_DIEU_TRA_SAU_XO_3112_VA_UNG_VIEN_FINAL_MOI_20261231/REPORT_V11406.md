# V11406 — Điều tra tổng lực sau xổ `31/12` (Gốc → Ngọn → Phúc/Hermes), Bậc thang `5` nhánh `FINAL_SHADOW_CANDIDATE`, Khép sổ `13/13` task & Siết cổng Retrain `03/01`

> **Phạm vi bản công khai đã lọc (`2026-12-31 21:10 VN`):** `\$0,00` API trả phí · `0` sửa `web/` · `0` ghi/cài/restart `vietnix` (**chưa áp Phương án B hoãn retrain `03/01`**) · `0` cài cron/dịch vụ cố định `srv2277540` (thử nghiệm `/tmp` đã xóa sạch, `shadow_v2_untouched=true`) · `0` chấm lại `B-WAVE1`/`Pilot` · `0` đẩy kho mã nguồn · `0` `.py`, IPv4, đường dẫn quản trị gốc, email, khóa bí mật.

---

## 1. Tóm tắt & Việc duy nhất cần Owner chốt trước **`22:48–23:27 VN`**

- **Cấp bách nhất (Chờ duyệt):** `live_job_currently_paused_on_vps = false` (kiểm tươi `21:01:19 VN`). Phiếu **`PHIEU_CHUAN_BI_HOAN_RIENG_RETRAIN_0301_PHUONG_AN_B.md` (`v1.2`)** đã siết đủ điều kiện **trước khi áp (`P1` người gỡ đêm `09/01`, `P2` người kiểm lại trước `10/01 02:00`)**, lúc áp, hậu kiểm `03/01 02:20` + `04/01 06:40`, và lúc gỡ `09/01 22:48–23:27`. **Thiếu `P1/P2` thì chưa đủ điều kiện áp.**
- **Kết luận chính từ `5` đội song song (Phản biện độc lập 2 lượt `PASS_WITH_NOTES`, `hard_data_contradictions=[]`):**
  1. **Mổ `MN 31/12` cùng trượt (`39` đuôi trúng):** **`28` đuôi bị `TOP_N_LUC_HOC=30` chặn trước khi ML chấm** (`0` đuôi lọt Top-2 kể cả Full-100), **`7` đuôi `MODEL_KHONG_SINH`**, **`4` đuôi `DA_SINH_NHUNG_TANG_SAU_LAM_ROI`** (`25` `#4`, `91` `#6` Opus `#1`, `38` `#8` Gemini `#1`, `44` `#10` combo-super `#2`). Thử đơn biến **`SCORE_ALL_100` vs `SCORE_TOP30`** trên model `27/12` cho **`BT` âm mọi lát** (`15–31/12`: `-5,88pp`; `OOS 27–31/12`: **`BT -6,67pp, ST -13,33pp`**) ⇒ **giữ `TOP_N_LUC_HOC=30`, bỏ ngoại suy `Full-100` trên model đang phục vụ**.
  2. **Mổ `MB 31/12` (`B1` `80–44` `2/2` vs `A` `80–82` `1/2`):** phép cô lập **`2×2×2`** chứng minh **`100%` do `CAP40` alone** (`4/4` `OFF→80–82`, `4/4` `ON→80–44`, `PP-1=0`, `V10640=False`). `MT 31/12` ổn định (`07−74 = +0,0179`). `MN 31/12 pp1["25"]` chỉ là sai số làm tròn `+0,0001` (`RUNNER_LOG_01`).
  3. **Mổ `8/8` cặp Opus `REGIME_1` (`100%` `Claude Platform on AWS`):** cả `4/4` ca `C1` đổi `#1` (`29/12 MT`, `30/12 MT`, `31/12 MT`, `31/12 MB`) đều lấy từ `near_miss_shortlist` của `GOC`; riêng `31/12 MB`, `C1` **tự giáng `39` (thắng BT của `GOC`) xuống `#2`**. Đề xuất `P_C2_ANCHOR_LOCK_TOP1` (`\$0,00`, không trộn `Pilot`). Bản vá động `denominator_note` qua `RM-15` (`5/84→8/84→12/84`, `NOT_DEPLOYED`).
  4. **Bậc thang Sandbox `5` nhánh (`126` / `129` / `9` live / `428` ô, `0/437` lệch gốc):** **`PHUC_CONSENSUS_2FAM`** thắng `126` (`+3 ST_off/+3 ST_all`) nhưng **đảo chiều `−7 ST_all` (`230 vs 237`) trên `428`** (`RM-18`). **`SLOT2_CAP40`** là giả thuyết hậu nghiệm (phản ví dụ `29/12 MT`, lệch `135 vs A_FIX` / `136 vs A` trên `428`). Đã khóa **`spec_ung_vien_final_moi_khoa_20270101.json`** (`a6c79970…`, **`CHUA_CHUNG_MINH_HON_A_TREN_OUT_OF_SAMPLE`**).
  5. **Vận hành & Điểm mù:** tách rõ **`MB exit 1`** (`auto-score rc=0`, `OP-GAP-01 rc=0`, chỉ Bước 3 Python `<stdin>` `SyntaxError` `rc=1`, **`0` chấm lại**); khép **`13/13` task `31/12`** (`4/4 RM-15 PASS`, `task-4692` chạy `1/1`, `task-4825` tự nổ dù `CLEARED`); **thử thật cảnh báo ngoài Windows trên `/tmp` Linux `srv2277540`**: Ca A `rc=0`, Ca B **`rc=3 ALERT_MAT_DAU_HIEU_MAY_WINDOWS`**, dọn sạch `shadow_v2_untouched=true`, `crontab=0` (`NOT_DEPLOYED`).

---

## 2. Owner yêu cầu gì (nguyên văn)

- **2026-12-31 20:56:16 VN:** *«xem các phân tích và xử lý dùm anh nha em»* *(kèm các khối chỉ thị: siết B hoãn riêng `03/01` kèm người gỡ đêm `09/01`; không để `rc=0` bước con che `exit 1` lệnh tổng MB; khép `13/13` task + thử cảnh báo thật ngoài Windows; mổ `MN 31/12`, `MB 31/12`, `MT 31/12`, `8/8` cặp Opus; chạy bậc thang `5` nhánh `A → A_FIX → A_FIX+PHÚC → A_FIX+HERMES → FINAL_SHADOW_CANDIDATE` và khóa cấu hình cho kỳ kế tiếp; phản biện độc lập 2 lượt).*

---

## 3. Đào bới / phát hiện

### 3.1. Ba lớp `§62` (`A60`)

| Lớp | Nội dung |
|---|---|
| **`OWNER_SAID`** | Giao điều tra tổng lực sau xổ `31/12` theo chuỗi quyết định, bậc thang `5` nhánh, khép `13/13` task, thử cảnh báo ngoài Windows và siết phiếu `B`. |
| **`CODE_DID`** | Huy động `5` đội song song (RO `vietnix`, lab `/tmp` `srv2277540` đã xóa sạch, bản sao RAM/`tempfile`, `\$0,00` API, `0` sửa `web/`, `0` ghi `vietnix`, `0` chấm lại `B-WAVE1`/`Pilot`). |
| **`DOC_SAID`** | Cập nhật `Mục 7.A` (`26/26`, `0` đóng), nâng `DE_XUAT_CANH_NGOAI_MAY_WINDOWS v1.1` & `PHIEU_..._PHUONG_AN_B v1.2` (`NOT_DEPLOYED`), khóa `spec_ung_vien_final_moi_khoa_20270101.json`. |

### 3.2. Chuỗi quyết định từng phát hiện chính

| Ca / Phát hiện | Tầng | Bằng chứng | Đã thử gì | Kết quả | Giữ / Bỏ / Thử tiếp | Ai · Mốc |
|---|---|---|---|---|---|---|
| `MN 31/12` cùng trượt (`39` đuôi) | Gốc ML (`Top-30`) | `28` chặn `Top-30` · `7` không sinh · `4` tầng sau rơi (`25/91/38/44`) | `SCORE_ALL_100` vs `SCORE_TOP30` (model `27/12`) | `15–31/12`: `BT -5,88pp`; `OOS 27–31/12`: **`BT -6,67pp, ST -13,33pp`** | **GIỮ `Top-30`**, **BỎ** ngoại suy `Full-100` trên model cũ | ML Team · chỉ mở nếu train lại `Full-100` |
| `F-BT` (`f0f2529c…`) | Gốc ML/nhãn | `3` rủi ro: (1) lan `MT` (`25/25` T3 `2026-07-14..12-29` & `25/25` thường `2026-12-01..12-30`); (2) xung đột `ML-T1` (`L252–282`) + **lọc sau `LIMIT 70` co `total_draws`** (thiếu `ORDER BY date DESC, region ASC, station ASC`); (3) `train–serve skew` chuyển tiếp `MT` theo `03/01` | Đối chứng RO & xung đột patch `2` chiều | `rc=1` cả hai thứ tự `F-BT ↔ ML-T1` | **KHÔNG** trình dưới nhãn `"chỉ MN"`; phải rebase + đồng bộ retrain | Owner + Agent Code · sau `03/01` |
| `MB 31/12` (`B1` `80–44` `2/2` vs `A` `80–82` `1/2`) | Ngọn `TOTAL` | `2×2×2` (`PP-1=0`, `V10640=False`) | `4/4` `OFF` vs `4/4` `ON` | **`100%` do `CAP40`** (`alpha=3,0089`); phản ví dụ mất BT ở `30/12 MT/MB` | Chưa nâng `B1`; tiếp tục `B-WAVE1` tới `12/01` | Agent Code · `12–14/01/2027` |
| `MT 31/12` (`7/7` cùng `45–07`) | Đối chứng | `5/5` tree cùng chọn `45/07`, biên `07−74=+0,0179` | Kiểm `CAP40` | Cặp không đổi dù `b1_cap_triggered=true` | Giữ làm ca đối chứng ổn định | — |
| `MN 31/12` `pp1["25"]` | Log runner | `2` phiếu `< 3`, `0.0760 vs 0.0761` (`+0,0001`) | Kiểm raw vs stored | `0` tác động `lo2` (`RUNNER_LOG_01`) | Sửa sau `12/01/2027` | Agent Code · sau `12/01` |
| `8/8` cặp Opus `REGIME_1` | Gốc AI/Prompt | `4/4` đổi `#1` từ `near_miss_shortlist` (`BT 5/8 → 3/8`) | Thiết kế `P_C2_ANCHOR_LOCK_TOP1` + diff `denominator_note` | `diff` qua `RM-15` (`5/84→8/84→12/84`, `NOT_DEPLOYED`) | Giữ `P_FINAL_GOC` chưa đổi; chờ duyệt áp diff note | Owner · khi thuận |
| `MB exit 1` (`18:52 VN`) | Vận hành | `steps/6800`: B1 `rc=0`, B2 `rc=0`, B3 `<stdin> SyntaxError rc=1` | Kiểm SHA `score_v1` `547d5e7d…` | `0` chấm lại, biên nhận nguyên vẹn | Cấm gộp lệnh vận hành với script in nháp | Agent Code · ngay |
| `13/13` task & canh ngoài Windows | Vận hành | `8` đến hạn (`task-4692 1/1`, `task-4825` tự nổ), `5` cũ `0` trigger | Thử thật `/tmp` `srv2277540` | **Ca A `rc=0`**, **Ca B `rc=3`**, đã dọn sạch `shadow_v2_untouched=true` | Chờ duyệt dọn `5` lịch cũ & bật canh ngoài Win | Owner · khi thuận |

### 3.3. Bậc thang Sandbox `5` nhánh (`0/437` lệch gốc `A`)

| Lát | Nhánh | `BT` | `ST_off` | `ST_all` | `RAW` | `2/2` | `W–T–L BT` | `W–T–L ST_off` | `CHG` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`126` tách rời** | `A` / `A_FIX` | `39/126` | `30/56` | `66/126` | `78/252` | `12` | `0–126–0` | `0–56–0` | `0` |
| **`126` tách rời** | `A_FIX+PHUC_2FAM` | `39/126` | `33/56` | `69/126` | `82/252` | `13` | `0–126–0` | `5–49–2` | `48` |
| **`126` tách rời** | `A_FIX+FULL_CAP40` | `38/126` | `31/56` | `65/126` | `77/252` | `12` | `4–117–5` | `4–49–3` | `65` |
| **`126` tách rời** | `A_FIX+SLOT2_CAP40`* | `39/126` | `31/56` | `65/126` | `77/252` | `12` | `0–126–0` | `4–49–3` | `51` |
| **`126` tách rời** | `A_FIX+HERMES_ASOF14D` | `36/126` | `29/56` | `64/126` | `74/252` | `10` | `1–121–4` | `0–55–1` | `37` |
| **`9` live (`29–31/12`)** | `A` / `A_FIX` | `5/9` | `5/6` | `6/9` | `7/18` | `1` | `0–9–0` | `0–6–0` | `0` |
| **`9` live** | `A_FIX+PHUC_2FAM` | `5/9` | `5/6` | `6/9` | `8/18` | `2` | `0–9–0` | `0–6–0` | `6` |
| **`9` live** | `A_FIX+FULL_CAP40` | `4/9` | `5/6` | `6/9` | `8/18` | `2` | `1–6–2` | `0–6–0` | `7` |
| **`9` live** | `A_FIX+SLOT2_CAP40`* | `5/9` | `5/6` | `6/9` | `8/18` | `2` | `0–9–0` | `0–6–0` | `3` |
| **`9` live** | `A_FIX+HERMES_ASOF14D` | `5/9` | `5/6` | `6/9` | `7/18` | `1` | `1–7–1` | `0–6–0` | `5` |
| **`428` ref** | `A` / `A_FIX` | `142/428` | `65/121` | `237/428` | `282/856` | `45` | `0–428–0` | `0–121–0` | `0 / 1` |
| **`428` ref** | `A_FIX+PHUC_2FAM` | `142/428` | `67/121` | **`230/428`** | **`275/856`** | `45` | `0–428–0` | `6–111–4` | `166` |
| **`428` ref** | `A_FIX+FULL_CAP40` | `148/428` | `67/121` | `242/428` | `292/856` | `50` | `18–398–12` | `5–113–3` | `176` |
| **`428` ref** | `A_FIX+SLOT2_CAP40`* | `142/428` | `67/121` | `242/428` | `292/856` | `50` | `0–428–0` | `5–113–3` | `135 vs A_FIX` / `136 vs A` |
| **`428` ref** | `A_FIX+HERMES_ASOF14D` | `139/428` | `66/121` | `241/428` | `284/856` | `43` | `10–405–13` | `4–114–3` | `160` |

*\* `SLOT2_CAP40` là giả thuyết hậu nghiệm ngoài `B-WAVE1-LOCKED-v1.1` (phản ví dụ `29/12 MT` mất BT `24→18`). `PHUC_2FAM` đảo chiều **`−7 ST_all` (`230 vs 237`)** trên `428` ô (`RM-18`). Cấu hình khóa **`FINAL-SC-V1-LOCKED-20270101`** (`a6c79970…`) mang nhãn **`CHUA_CHUNG_MINH_HON_A_TREN_OUT_OF_SAMPLE`**.*

---

## 4. Hướng xử lý và vì sao chọn

Không đổi live từ `n=9/45` hay đảo chiều cửa sổ chọn (`RM-04`, `RM-18`); ưu tiên bảo vệ an toàn kỳ retrain `03/01` (Phương án B `v1.2` chờ `P1/P2` + duyệt rõ) và giữ nguyên `B-WAVE1` + khóa cấu hình `FINAL-SC-V1-LOCKED-20270101` chạy đối chứng RO tách biệt.

---

## 5. Đã làm gì

- Chạy `5` đội song song (`Đội 1–4` thực thi bản sao/RO + `Đội 5` phản biện mù độc lập `2` lượt `PASS_WITH_NOTES`).
- Xuất `6` JSON sạch + `diff` động `denominator_note` + `spec_ung_vien_final_moi_khoa_20270101.json` + nâng `DE_XUAT_CANH_NGOAI_MAY_WINDOWS v1.1` & `PHIEU_..._PHUONG_AN_B v1.2`.
- Cập nhật `Mục 7.A` (`26/26`, `0` đóng), nâng `4` mặt `V11406` (`§63`), đăng công khai báo cáo này.

---

## 6. Cổng kiểm

- **`RM-15`:** bản vá `denominator_note` đạt `5/84→8/84→12/84`; bộ giám sát `13` task đạt **`4/4 PASS`**; lab Linux `srv2277540` đạt **Ca A `rc=0` / Ca B `rc=3`**, `cleanup_verified=true`, `shadow_v2_untouched=true`, `crontab=0`.
- **Cổng kho mã:** `SO_HIEU_V11044=KHOP` · `kiem_chong_roi_viec.py --kiem` (`26/26`, `0` đóng non) & `--doi-soat` (`0` bỏ sót) · `_v11062 --kiem` · `_v11027` · `_v10921 V11406/V11400` (`0` lỗi; toàn dải còn đúng `12` bản cũ của `FU-551`).
- **Bảo mật:** `0` `.py` trong kho công khai, `0` IPv4, `0` đường dẫn gốc máy chủ, `0` email, `0` khóa bí mật, `0` cụm từ bị cấm.

---

## 7. Vướng vấp

- Phát hiện & vá lỗi `IndexError: parents[4]` khi chạy độc lập bộ giám sát trên `/tmp` Linux `srv2277540`.
- `PHUC_CONSENSUS_2FAM` đảo chiều `−7 ST_all` trên `428` ô; `SCORE_ALL_100` tụt `BT` mọi lát; `CONTRADICTION-01` nhãn `135 vs A_FIX` / `136 vs A` trên `428` (đã ghi rõ cả hai).
- Trường `denominator_note` trong tệp `score_summary_2026-12-31.json` live vẫn là `"5/84 ... 5/82"` cho tới khi Owner duyệt áp diff vá.

---

## 8. Gỡ về

`0` sửa `web/`, `0` ghi `vietnix`, `0` cài cron `srv2277540`, `0` chạm `B-WAVE1`. Gỡ bằng `git revert` commit nội bộ `V11406`.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

| Mã | Trạng thái (`31/12 21:10 VN`) | Ghi chú / Cổng đóng & Hạn |
|---|---|---|
| **F-KEY** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | Trọn `3/3` `31/12` ĐẠT; chờ `D+7=02/01/2027` |
| **F-493** | `LINUX_LAB_PROVEN_ISOLATED_VM` (`NOT_DEPLOYED`) | **`QUÁ_HẠN 2026-12-19`** · phiếu cài riêng sau `03/01` |
| **F-539a** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | `D+3=31/12 ĐẠT`; chờ `D+7=04/01/2027` |
| **F-539b** | `ĐÃ_PHÁT_HIỆN` | Giữ DB gốc, sau `04/01/2027` |
| **F-539c** | `ĐÃ_PHÁT_HIỆN` | Giữ DB gốc, chốt `E2` Tết MB trước `04/02/2027` |
| **F-BT** | `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` | `f0f2529c…` `NOT_DEPLOYED` (đủ `3` rủi ro); chờ `D+3=01/01`, `D+7=05/01/2027` |
| **F-LOCK-MN** | `CO_CHU_DICH_V10781_E5` | `31/12` ĐẠT (`498/499/500`); `02/01` & `09/01` nghỉ theo chính sách |
| **F-PROMPT** | `ĐANG_CHẠY_V2_1B_OPUS` (`8/82`) · `P_C2` · `diff note` `NOT_DEPLOYED` | `8/8` Opus đã mổ; `F-PROMPT-C v1.2` `NOT_DEPLOYED` |
| **F-ML** | `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (`paused=false`, phiếu `v1.2`) | **`TOP_N_LUC_HOC=30` GIỮ**; chờ Owner duyệt `B` kèm **`P1/P2`** trước `22:48–23:27` |
| **F-TOTAL** | `ĐANG_ĐO_LIVE` (`9/45` `B-WAVE1`) · `FINAL-SC-V1` khóa `2027-01-01` | `2×2×2 MB` = `100%` `CAP40`; `PHUC_2FAM` đảo chiều trên `428` |
| **F-545** | `ĐÃ_TRIỂN_KHAI` (`DEPLOYED_PENDING_LIVE_VERIFY`) | **`QUÁ_HẠN 2026-12-24`** · chờ `1` phiên thật `4` bước |
| **F-546/547** | `FU-546`: `ĐÃ_SỬA_BẢN_SAO` · `FU-547`: `ĐÃ_LẬP_PHƯƠNG_ÁN_TÁCH_4_MỤC` | **`FU-546 QUÁ_HẠN 2026-12-26`** · **`FU-547 ĐẾN_HẠN 2026-12-31`** |
| **F-496** | `QUÁ_HẠN / CHƯA_XÁC_MINH` | **`QUÁ_HẠN 24/12 & 28/12`** · chờ đối chiếu `7` trang thật |
| **F-GON** | `ĐÃ_PHÁT_HIỆN` (`RM-20`, `0` xóa) | Trình duyệt lô sau `08/01/2027` |
| **F-QT** | Chỉ mục `V11406` · Sidecar `v1.2` `NOT_DEPLOYED` | **`FU-551` (`QUÁ_HẠN 2026-12-26`)**: chờ quyền `push` kho mã & `12` báo cáo cũ · **`FU-550` (`ĐẾN_HẠN 2026-12-31`)** · **`QD-056 D2`/`H0018..21` (`QUÁ_HẠN 2026-12-29`)** |
| **S-HT** | Diễn tập DB + sao lưu RO | Xuất `v2.2` `<= 12/01/2027`; hạn VPS `15/01/2027` |
| **S-KEY** | `CHƯA_ĐỦ_D3_D7_DO_V2_2_DỪNG_Ở_3_15` | Chờ quyết đóng sổ `v2.2` |
| **S-PROMPT** | `LƯU_TRỮ_LỊCH_SỬ_V2_2` | Chuyển đo prompt mới sang `F-PROMPT` |
| **S-ML** | `LƯU_TRỮ_LỊCH_SỬ_V2_2` | Không trộn vào `B-WAVE1` |
| **S-LIVE** | `DỪNG_SỚM_KHÔNG_CHỌN_LAM_ỨNG_VIÊN` | Xuất gói `S-HIST` `<= 12/01/2027` |
| **S-DEV** | `KHÉP_13_13_NGÀY_31_12 + LAB_LINUX_OUT_OF_WIN_PASS` | Canh ngoài Win `NOT_DEPLOYED`; chờ duyệt dọn `5` lịch cũ `30/12` |
| **S-TOTALVAR** | `ĐÃ_SỬA_BẢN_SAO` | Giữ đo tách riêng sau `12/01/2027` |
| **S-DASH** | `ĐÃ_SỬA_BẢN_SAO` (`v1.3`, `21/21`) | `NOT_DEPLOYED`; chờ duyệt ảnh & khung đêm riêng |
| **S-HIST** | `TÁCH_2_GÓI` | `v2.2` (`3/15`) & `B-WAVE1` (`9/45`) |
| **S-EVAL1** | `ĐANG_THU_THẬP` (`V11406` `PASS_WITH_NOTES`) | Chốt đọc `B-WAVE1` `13–14/01/2027` |
| **S1-REF** | `BLOCKED` | Không nới quyền thư mục máy chủ |

TanPhatAI cần làm: kiểm độc lập `6` hiện vật JSON trong `evidence/` (đặc biệt `SCORE_ALL_100` OOS `−6,67pp`, `2×2×2 MB 31/12` `100% CAP40`, `PHUC_2FAM` đảo chiều `−7 ST_all` trên `428`, lab Linux `srv2277540` `Ca A=0 / Ca B=3`), xác nhận `PHIEU_..._PHUONG_AN_B v1.2` (`paused=false`, chờ `P1/P2`), và giữ đủ `26/26` mã (`0` đóng) gồm `FU-551`, `FU-550`, `FU-547`.
