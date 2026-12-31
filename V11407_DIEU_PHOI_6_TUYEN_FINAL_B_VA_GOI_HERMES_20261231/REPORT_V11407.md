# V11407 — Điều phối 6 tuyến song song: Gốc–Ngọn (`F-BT` tách `ML-T1`, `PB-22.0`, `TOTAL` 3 cửa sổ), Đóng gói & chạy lại Gói Hermes ngoài VPS, Dựng `Final B` Sandbox bật/tắt mô-đun & Kế hoạch hậu `15/01/2027`

> **Phạm vi bản công khai đã lọc (`2026-12-31 21:40 VN`):** `\$0,00` API trả phí · `0` sửa `web/` · `0` ghi/cài/restart `vietnix` (**chưa áp Phương án B hoãn Retrain `03/01`**, `paused=false` lúc `21:01:19 VN`) · `0` ghi/cài cron `srv2277540` · `0` chạm `4/4` tệp khóa `B-WAVE1`, `live_b/*`, `sandbox_pilot_c_prompt/runs/*` · `0` push kho mã nguồn · `0` `.py`, `.diff`, IPv4, email, khóa bí mật, đường dẫn quản trị gốc.
> **Liên kết chéo:** nối tiếp [V11406](../V11406_DIEU_TRA_SAU_XO_3112_VA_UNG_VIEN_FINAL_MOI_20261231/REPORT_V11406.md) (`c558dc2`) và [REPORT_V11400.md §43](../V11400_KIEM_TOAN_SHADOW_LUAT7NGAY_SDASH_20261227/REPORT_V11400.md).

---

## 1. Tóm tắt — 4 đầu ra bắt buộc ngay vòng đầu & Việc vận hành riêng cần Owner chốt

**Hai việc chốt sớm đã hoàn thành ngay trong `31/12/2026` (không chờ `12/01` hay hết hạn VPS `15/01`):**
1. **Gói Hermes + `SV2-WAVE1` ngoài VPS (`E:/Lottery_AI_Test_Backups/goi_hermes_ngoai_vps_20261231/`, `71` tệp tự chứa, `298.204.927 B` trước manifest):** đối chiếu SSH `RO` `srv2277540` xác nhận `0` ngày mới sau `2026-12-28`, `0` dòng `crontab` đang bật; kiểm `3/3` DB SQLite `PRAGMA integrity_check = ok` (`state.db` `39` bảng `89.170` dòng, `kanban.db` `7` bảng `0` dòng, `projects.db` `7` bảng `2` dòng); **chạy lại thật tiến trình `shadow_v2_scorer.py` ngoài VPS đạt `9/9` ô `rc=0`, `63/63` nhánh khớp `100%`** (`2,331s`, `export-dashboard rc=0`, đã xóa sạch thư mục giải nén tạm).
2. **`Final B` Sandbox bật/tắt mô-đun & Sidecar đối chứng tiến `FINAL-SC-V1`:** bộ chạy `bo_chay_final_b_ban_sao.py` tách rõ `3` lớp độc lập đạt **`18/18 PASS` (`rc=0`)**, khớp **`437/437` ô (`428` lịch sử sạch + `9` ô live)** cho cả `5` cấu hình (`FINAL_A_BASELINE`, `FINAL_B_CLEAN_BASE`, `FINAL_B_SC_V1`, `FINAL_B_SLOT2_CAP40`, `FINAL_B_FULL_CAP40`). Sidecar `chay_doi_chung_ung_vien_sc_v1.py` đạt `selftest 12/12` (`RM-15`), `rehearsal 9/9` (`REHEARSAL_NOT_FORWARD_LIVE`), **`live_sc_v1/` = `0` ô live** (mở khóa kỳ đầu `2027-01-01 MN` lúc `15:43:15 VN` ngày mai).

**Bốn đầu ra vòng đầu:**
- **Baseline `FINAL A` đã khóa:** `B0_A_TRACE` khớp `0/437` lệch (`W_302` `2026-08-01..11-14`, `W_126` `2026-11-15..12-28`, `W_9` live `2026-12-29..31`; mẫu số `ST≥1` chính thức có khóa đủ `2` số: `65/302`, `56/126`, `121/428`, `6/9`). Chưa có nhánh nào được chứng minh hơn `A` trên mẫu tiến mới.
- **Tình trạng sao lưu Hermes:** đã xuất gói chuẩn tự chứa ngoài VPS & khôi phục chạy lại đạt `9/9` ô / `63/63` nhánh, chốt sớm `31/12/2026` (trước mốc `12/01` và hạn VPS `15/01/2027`).
- **Bảng `13/13` task Windows (`21:25 VN`, kiểm trực tiếp từng ID):** `7/7` daemon `RUNNING`, `task-4825` `RUNNING` (đã tự nổ `19:20:52 VN`, `rc=0`), `5` lịch cũ `30/12` (`task-5899..5901` `RUNNING`, `task-5768..5769` `CLEARED`, `0` trigger hôm nay). **Lưu ý:** `manage_task list` chỉ hiện `3` task do bộ đệm UI trượt — cấm suy `list` thiếu/`CLEARED` là đã xóa/chết.
- **Các điểm nghẽn gốc đã tái hiện & kiểm thử:** (1) `F-BT v1.0` (`f0f2529c…`) `0.0` tác động lên `MN`, lại co `total_draws` trên `MT` (`67–68/70`, `25/25` ngày `< 70`) và đụng `ML-T1` — đã tạo `v2-A` (no-op sạch) và cặp tuần tự `v2-B` → `ML-T1 trên nền v2-B` (`rc=0`, rollback exact SHA); (2) `pick_count==1` gốc do prompt `PB-22.0` (`Opus 15,4% → 73,3% → 77,8%`, `gpt-oss 5,3% → 24,0% → 55,6%`), không do cắt token; (3) trên `9` ô live `ML_TREE_META` chiếm TB `61,94%`, bỏ cả `3` AI đổi `0/9 BT` nhưng đổi `3/9` cặp số (`ST≥1 6→5`, `−1`); (4) `279` đuôi trúng của `9` ô live: `61,3%` ngoài Top-30 thống kê, `28,0%` trong Top-30 nhưng `0` model chọn, chỉ `8,2%` (`23/279`) rơi ở `TOTAL`.

> **Việc vận hành RIÊNG (KHÔNG phải `Final B`):** **Phương án B hoãn `Retrain 03/01`** vẫn **`live_job_currently_paused_on_vps = false`** (kiểm RO `21:01:19 VN`). Nếu anh muốn áp trong đêm `31/12` (hoặc dự phòng `01/01 22:48–23:27 VN`), cần gửi tên **`P1`** (gỡ cờ đêm `09/01`) và **`P2`** (kiểm lại trước `10/01 02:00`). **Em không tự áp khi thiếu `P1`/`P2`.**

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2026-12-31T21:20:01+07:00` (mở đầu lời Owner):**
  > *«Xxem phân tích đánh giá , tiến hành xử lý tiếp dùm anh tổng lực , toàn lực điều phối multi agente thực hiện nhiều nhiệm vụ công đoạn 1 lượt đẩy nhanh tiến độ , tìm cho ra điểm mạnh đưa vào app dụng final showdow và kế hoặc hoàn thiện final  B sau khi hết hạn vps hermes»*
- **Kèm chỉ thị 6 tuyến song song của TanPhatAI (`2026-12-31 21:20 VN`):**
  1. Gốc dữ liệu/ML: truy ca thua `dữ liệu → ứng viên → model → TOTAL`, tách `F-BT` khỏi `ML-T1`, kiểm cả `MN` và `MT`.
  2. Gốc AI/prompt: đào vì sao trả `1` số, bị cắt hoặc rơi `#1`; đo tách biệt AI đơn và ảnh hưởng biên trong `TOTAL`.
  3. Ngọn `TOTAL`: bậc thang `A → A_FIX → A_FIX + từng thay đổi`, tách tăng số trúng khỏi tăng kỳ thắng, chỉ mặt ca đổi số làm mất `BT`.
  4. Kế thừa `Final A` / Phúc / Hermes: đủ `22` mục; ưu tiên xuất gói Hermes và khôi phục chạy lại ngoài VPS ngay (chậm nhất `12/01`, hạn VPS `15/01`).
  5. `Final B` sandbox bật/tắt mô-đun & đối soát `13/13` task Windows + lộ trình sau hạn VPS Hermes `15/01/2027`.
  6. Phản biện độc lập: tự chạy lại từ hiện vật gốc, bác trộn replay/live, sai mẫu số, hậu nghiệm đội lốt kiểm tiến.
- **Yêu cầu giữ nguyên:** `\$0,00` API, `0` sửa `web/`, `0` tự deploy / đổi lịch retrain / push kho mã, giữ đủ `26/26` mã `Mục 7.A` (`0` đóng).

---

## 3. Đào bới / phát hiện

### 3.1. Ba lớp nguồn `§62` (`A60`)

- **`OWNER_SAID`:** chỉ thị `2026-12-31T21:20:01+07:00` (mục 2), yêu cầu điều phối đa tác nhân 6 tuyến, chốt sớm gói Hermes ngoài VPS và dựng `Final B` sandbox mà không đụng live `FINAL A` hay `Retrain 03/01`.
- **`CODE_DID`:** toàn bộ `5` đội chạy offline/`RO` (`\$0,00` API), `web/` sạch `100%`, `4/4` SHA-16 LF khóa `B-WAVE1` bất biến (`3fc5ff5cc3fd8237`, `890a1267fe48dd5d`, `5661167d059cb6e3`, `55ec63d518a9ad8b`); `live_sc_v1/` = `0` ô; SSH `RO` `srv2277540` `0` ngày mới sau `28/12`; `vietnix` `RO` `paused=false` (`21:01:19 VN`).
- **`DOC_SAID`:** `SPEC FINAL-SC-V1` khóa hiệu lực `2027-01-01` (`a6c79970…` canonical JSON), `00_CHI_MUC_CHINH_S1_REF_CNT.md` `Mục 7.A` (`26/26` mã, `0` đóng), `V11406` (`c558dc2`). Không phát hiện lệch giả tạo tầng `RM-12`.

### 3.2. Khung tổng hợp `phát hiện → nguyên nhân → đã sửa/test gì → hơn hay kém A → ai làm tiếp, hạn nào`

| Tuyến | Phát hiện | Nguyên nhân gốc | Đã sửa / test gì (`rc=0`) | Hơn hay kém `FINAL A` | Ai làm tiếp · Hạn |
|---|---|---|---|---|---|
| **1. Gốc ML (`F-BT` / `ML-T1` / Truy thua)** | `MN` có `0` dòng Bến Tre trong `_get_cross_region_momentum` (`adjacent=['MT']`); `v1.0` (`f0f2529c…`) co `total_draws` `MT` về `67–68/70` (`prev_only` T3 `68/70`, `same_day` T3 `67/70`, thường `67–68/70`, `25/25` ngày `< 70`) và đụng `ML-T1` (`L252–282`). Trên `9` ô live (`279` đuôi trúng): `171` (`61,3%`) ngoài Top-30, `78` (`28,0%`) `0` model chọn, `23` (`8,2%`) rơi ở `TOTAL`, `7` (`2,5%`) trúng `lo2`. | Độ lệch học–chạy `MN` do `4` model & `CSV/NPZ` học `27/12 02:00` (trước cài `F-BT` `28/12 22:50`), không do cross-momentum. `v1.0` lọc **sau** `LIMIT 70`. | Dựng `v2-A` (no-op sạch, `ML-T1` gốc áp `rc=0`) & cặp tuần tự `v2-B` (lọc trước `LIMIT` + `ORDER BY` tất định, `td=70/70` `MT`) → `ML-T1 trên nền v2-B` (`td=28/28` `MT`, `17/17` `MN`). Thử rollback `2` bước khớp SHA. | `v2-A`: `0.0` drift. `v2-B` & `v2-B+ML-T1`: hồi quy `25` T3 + `25` thường đều `p ≥ 0,0625` (`n=25` nhỏ, `RM-04` chưa kết luận). Lưu ý `v2-B` đổi phá hòa ngày biên `MN` (`f_max=0,144..0,164`). | Owner duyệt chọn `v2-A` hay cặp `v2-B` sau `03/01`; đồng bộ retrain `MN` sau quyết định `B`. |
| **2. Gốc AI/Prompt** | `pick_count==1` vọt lên sau `PB-22.0` (`Opus 15,4%→73,3%→77,8%`, `gpt-oss 5,3%→24,0%→55,6%`, `Gemini 0,0%→18,7%→11,1%`). Chỉ `2` ca cắt token DB `15/11–31/12` (đều `gpt-oss`). `8/8` Opus `REGIME_1`: `C1` đổi `#1` ở `4/8` (`BT 5/8 → 3/8`). | Prompt `PB-22.0` (`SP-5.0`, `RR-18.0`, `NO_SECONDARY`) cho phép để trống `#2`, không do cắt token. Parser thiếu khử trùng `main != secondary` (`19` ca lịch sử `06/04–31/12`, `0` ca `15/11–31/12`). | Dựng & kiểm đơn vị `RM-15` cho hợp đồng `P_C2_ANCHOR_LOCK_TOP1`: **`16/16 PASS`**. Đo tách biệt AI đơn (`RM-18`) vs ảnh hưởng biên `TOTAL` trên `126` & `9` ô (không gộp). | `126` ô: AI đơn đều trong vùng nhiễu nền (`z=-0,29..+0,58`); **`37/126` ô** AI trúng `#1` vẫn bị `ML_TREE_META` (`53,22%`) đè. `9` ô live: `ML_TREE_META` **`61,94%`**, bỏ cả `3` AI đổi **`0/9 BT`** nhưng đổi `3/9` cặp số (**`ST≥1 6→5`, `−1`**; ở `W_126` đổi `52/126` cặp, `BT 39→38 [−1]`, `ST≥1 66→68 [+2]`; `4/9` ô AI trúng `#1` bị đè, gồm `29/12 MT` `3/3` AI trúng `18`). | Agent Code tiếp tục `Pilot v2.1b` (`01/01 15:18`); trình `P_C2` riêng, không trộn `Pilot`. |
| **3. Ngọn `TOTAL` & `SC-V1`** | Bậc thang `3` cửa sổ rời nhau (`302 + 126 = 428`, `9` live): `PHUC_2FAM` tăng `+3 ST_off` ở `W_126` nhưng **đảo chiều `−1 ST_off / −10 ST_all / −11 RAW`** ở `W_302`! `FULL_CAP40` mất **`14` ca `BT`** (`7` ở `W_302`, `5` ở `W_126`, `2` ở `W_9` ngày `30/12`). | Đảo chiều cửa sổ chọn (`RM-18`) với `PHUC_2FAM`; `CAP40` đầy đủ đảo `#1↔#2` ở các kỳ `ML` đúng. `MB 31/12` `80–82 → 80–44` chỉ tăng số trúng thô (`1/2→2/2`), không tăng `ST≥1`. | Dựng sidecar `chay_doi_chung_ung_vien_sc_v1.py` khóa spec `a6c79970…` (canonical JSON): **`selftest 12/12 PASS` (`RM-15`)**, **`rehearsal 9/9`**, `live_sc_v1/`=`0` ô. | Chưa nhánh nào hơn `A` bền vững ngoài cửa sổ chọn (`W_302` + `W_9`). | Agent Code mở đo tiến `SC-V1` từ **`01/01/2027 15:43:15 VN`** (tách `B-WAVE1` tới `12/01`). |
| **4. Kế thừa `22` mục & Hermes** | Đủ `22/22` mục (`FINAL 14 · PHUC 3 · HERMES 5`). SSH `RO` `srv2277540`: `0` ngày mới sau `28/12`, `0` crontab. | Hạn VPS Hermes `15/01/2027` — cần chốt sớm gói ngoài VPS để không mất dữ liệu hay phụ thuộc máy sắp hết hạn. | Tạo gói `goi_hermes_ngoai_vps_20261231/` (`71` tệp, đã khử bí mật); kiểm `3/3` DB `ok`; **chạy lại thật `shadow_v2_scorer.py` đạt `9/9` ô `rc=0`, `63/63` nhánh khớp `100%`** (`2,331s`); xóa sạch tạm. | Không trộn `SV2-WAVE1` (`9` ô, `26–28/12`) với `B-WAVE1` (`9` ô, `29–31/12`). `HERMES_ASOF14D` (`−3 BT` trên `126`) bị bác bỏ. | Agent Code giữ gói ngoài VPS + khóa kiểm đôi `<= 12/01/2027`; Owner quyết hPanel trước `15/01`. |
| **5. `Final B` Sandbox & `13/13` task** | `manage_task list` chỉ hiện `3` task (`5899..5901`) do bộ đệm UI trượt; kiểm trực tiếp từng ID lúc `21:25 VN` thấy **`7/7` daemon `RUNNING` + `task-4825 RUNNING`**. | Chênh hiển thị UI list vs trạng thái từng task (`CLEARED` không phải đã xóa). `task-4690..4692` còn thiếu `exit_code`/`runner_version` trong JSONL. | Dựng `bo_chay_final_b_ban_sao.py` (`3` lớp bật/tắt mô-đun) + `kiem_thu_hoi_quy_final_b_ban_sao.py`: **`18/18 PASS` (`rc=0`)**, khớp **`437/437` ô** cho cả `5` profile. Viết kế hoạch hậu `15/01/2027`. | `FINAL_B_CLEAN_BASE` = `A_FIX` (`0` hồi quy trên `437` ô; kích hoạt đúng `3` ca lịch sử `F-PROMPT-C` trong `W_302`). Chưa chứng minh hơn `A` về dự đoán. | Agent Code trực `01/01 15:18..18:57 VN`; Owner quyết dọn `5` lịch cũ `30/12` & Phương án `B` `Retrain 03/01`. |
| **6. Phản biện độc lập** | **`PASS_WITH_NOTES`**, `hard_data_contradictions=[]`; nêu `6` ghi chú nhỏ (số tệp `.py` `6→7`, `ST≥1` bỏ 3 AI, `total_draws` `67–68/70`, nhãn `RAW`/`LF`/`canonical JSON`, ngày ISO, `evidence/` `5→6`). | Chỉnh sửa câu chữ & chuẩn hóa đồng bộ trước khi publish. | Đã sửa đủ `6/6` ghi chú, bổ sung `ket_qua_tuyen6_phan_bien_doc_lap_v11407_20261231.json` (`evidence/` đủ `6` JSON), chạy lại phản biện Lượt 2. | Không phát hiện mâu thuẫn số liệu hay nâng tầng `RM-12`. | Đã đóng vòng phản biện `V11407`. |

### 3.3. Bảng bậc thang `3` cửa sổ RỜI NHAU (`PRJ-SELECTION-WINDOW-001` · `0/437` lệch gốc `A`)

| Cửa sổ (rời nhau `100%`) | Nhánh | `BT` | `ST≥1` chính thức (`có khóa đủ 2 số`) | `ST≥1` toàn bộ | `RAW` (`/2N`) | `2/2` | `W-T-L` vs `A` (`BT` / `ST_off`) |
|---|---|---:|---:|---:|---:|---:|---|
| **`W_302`** (`01/08–14/11`, bỏ T7 MN, ngoài cửa sổ chọn `126`) | `A_FINAL` / `A_FIX` | `103/302` (`34,11%`) | `35/65` (`53,85%`) | `171` | `204/604` | `33` | — |
| `W_302` | `A_FIX + PHUC_2FAM` (`FINAL-SC-V1`) | `103/302` | **`34/65`** (`−1`) | **`161`** (`−10`) | **`193/604`** (`−11`) | `32` | `0-302-0` / `1-62-2` (`p=1,0000`) |
| `W_302` | `A_FIX + SLOT2_CAP40` *(thử riêng)* | `103/302` | `36/65` (`+1`) | `177` (`+6`) | `215/604` (`+11`) | `38` | `0-302-0` / `1-64-0` (`p=1,0000`) |
| `W_302` | `A_FIX + FULL_CAP40` *(đối chứng)* | `110/302` (`+7`) | `36/65` (`+1`) | `177` (`+6`) | `215/604` (`+11`) | `38` | `14-281-7` (`p=0,1892`) / `1-64-0` |
| **`W_126`** (`15/11–28/12`, bỏ T7 MN, đã dùng sàng lọc) | `A_FINAL` / `A_FIX` | `39/126` (`30,95%`) | `30/56` (`53,57%`) | `66` | `78/252` | `12` | — |
| `W_126` | `A_FIX + PHUC_2FAM` (`FINAL-SC-V1`) | `39/126` | `33/56` (`+3`) | `69` (`+3`) | `82/252` (`+4`) | `13` | `0-126-0` / `5-49-2` (`p=0,4531`) |
| `W_126` | `A_FIX + SLOT2_CAP40` *(thử riêng)* | `39/126` | `31/56` (`+1`) | `65` (`−1`) | `77/252` (`−1`) | `12` | `0-126-0` / `4-49-3` (`p=1,0000`) |
| `W_126` | `A_FIX + FULL_CAP40` *(đối chứng)* | `38/126` (`−1`) | `31/56` (`+1`) | `65` (`−1`) | `77/252` (`−1`) | `12` | `4-117-5` (`p=1,0000`) / `4-49-3` |
| **`W_9` live `B-WAVE1`** (`29–31/12`, `RM-04`: chưa đủ kết luận) | `A_FINAL` / `A_FIX` | `5/9` (`55,56%`) | `5/6` (`83,33%`) | `6` | `7/18` | `1` | — |
| `W_9` live | `A_FIX + PHUC_2FAM` (`FINAL-SC-V1`) | `5/9` | `5/6` | `6` | `8/18` (`+1` thô) | `2` | `0-9-0` / `0-6-0` |
| `W_9` live | `A_FIX + SLOT2_CAP40` *(thử riêng)* | `5/9` | `5/6` | `6` | `8/18` (`+1` thô) | `2` | `0-9-0` / `0-6-0` |
| `W_9` live | `A_FIX + FULL_CAP40` *(đối chứng)* | **`4/9`** (`−1`) | `5/6` | `6` | `8/18` (`+1` thô) | `2` | `1-6-2` (`p=1,0000`) / `0-6-0` |

**Phân rã `14/14` ca `A_FIX + FULL_CAP40` đổi số làm mất `BT` của `A_FINAL` (`PHUC_2FAM` & `SLOT2_CAP40` đều giữ `#1`, `BT +0/−0`):**
- `W_302` (`7`): `2026-08-25 MB` (`94–10→10–71`), `2026-09-30 MB` (`91–89→89–91`, `F_PROMPT_C`), `2026-10-04 MB` (`80–26→41–38`), `2026-10-07 MB` (`14–47→05–14`), `2026-10-10 MB` (`43–45→74–63`), `2026-10-22 MB` (`74–63→63–74`), `2026-10-28 MB` (`31–57→11–31`).
- `W_126` (`5`): `2026-11-17 MT` (`33–20→95–46`), `2026-11-25 MT` (`27–93→93–27`), `2026-11-26 MT` (`80–16→16–80`), `2026-12-12 MT` (`12–75→75–26`), `2026-12-23 MT` (`97–69→56–97`).
- `W_9` (`2`): `2026-12-30 MB` (`44–91→91–44`), `2026-12-30 MT` (`76–38→38–76`).
- Riêng `MB 31/12` (`80–82 → 80–44`): **chỉ tăng số trúng thô (`1/2 → 2/2`), KHÔNG tăng kỳ thắng `ST≥1`**.

### 3.4. Bảng đối soát `13/13` task Windows lúc `21:25 VN` (`manage_task status` trực tiếp từng ID)

| Task ID | Vai trò | Lịch VN | `UI list` | Trạng thái `21:25 VN` | Biên nhận `31/12` (`SHA-16 LF`) | `exit_code` · Cờ | Phụ trách · Mốc `01/01` |
|---|---|---|---|---|---|---|---|
| `task-4496` | `B_WAVE1_SEAL_MN` | `44 15 * * *` | `không` | **`RUNNING`** | `live_b/2026-12-31/MN/B-WAVE1__2026-12-31__MN__seal.json` (`549311df9fdc08f6`) | `rc=0` · `—` | Agent van hanh B-WAVE1 · `15:44` |
| `task-4497` | `B_WAVE1_SEAL_MT_MB` | `57 16,17 * * *` | `không` | **`RUNNING`** | `MT__seal.json + MB__seal.json` (`8d3185dfd405d20a/23fdebc609311d95`) | `rc=0` · `—` | Agent van hanh B-WAVE1 · `16:57, 17:57` |
| `task-4498` | `B_WAVE1_SCORE_MN_MT` | `46 16,17 * * *` | `không` | **`RUNNING`** | `MN__score_v1.json + MT__score_v1.json` (`5300c51dbcfa6718/b67ee60ac126ce1f`) | `rc=0` · `—` | Agent van hanh B-WAVE1 · `16:46, 17:46` |
| `task-4499` | `B_WAVE1_SCORE_MB` | `52 18 * * *` | `không` | **`RUNNING`** | `live_b/2026-12-31/MB/B-WAVE1__2026-12-31__MB__score_v1.json` (`547d5e7d83d83b52`) | `rc=0` · `—` | Agent van hanh B-WAVE1 · `18:52` |
| `task-4690` | `PILOT_EXTRACT_SEAL_MN` | `18 15 * * *` | `không` | **`RUNNING`** | `receipts_v2_1b_official/2026-12-31/MN/...receipt.json` (`e0d0c27af3117ddf`) | `rc=LOG_MISSING_EXIT_CODE` · `LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION` | Agent Pilot v2.1b · `15:18` |
| `task-4691` | `PILOT_EXTRACT_SEAL_MT_MB` | `38 16,17 * * *` | `không` | **`RUNNING`** | `MT + MB receipts_v2_1b_official` (`e2120d418ecc35c8/4cfece7f9e1882fb`) | `rc=LOG_MISSING_EXIT_CODE` · `LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION` | Agent Pilot v2.1b · `16:38, 17:38` |
| `task-4692` | `PILOT_SCORE_DAY` | `57 18 * * *` | `không` | **`RUNNING`** | `scores_v2_1b_official/score_summary_2026-12-31.json` (`e261942b933d348c`) | `rc=LOG_MISSING_EXIT_CODE` · `LOG_MISSING_EXIT_CODE, LOG_MISSING_RUNNER_VERSION` | Agent Pilot v2.1b · `18:57` |
| `task-4825` | `DEADLINE_RETRAIN_20270103_GATE` | `20 19 31 12 *` | `không` | **`RUNNING`** | `ket_qua_kiem_cong_a2_b_retrain_20261229.json` (`c53fbd0a02fa4ba1`) | `rc=TRANSCRIPT_ONLY_RC_0` · `—` | Agent + Owner · `Cho ten P1/P2 truoc 03/01 02:00 VN` |
| `task-5768` | `MOC_A_PRECHECK_MN_20261230` | `30 15 30 12 *` | `không` | **`CLEARED`** | `không có (lịch cũ)` (`—`) | `rc=—` · `EXPIRED_ONE_SHOT_20261230` | Lich cu 30/12 · `Khong chay` |
| `task-5769` | `MOC_B_WATCH_MN_POST_CUTOFF_20261230` | `46 15 30 12 *` | `không` | **`CLEARED`** | `không có (lịch cũ)` (`—`) | `rc=—` · `EXPIRED_ONE_SHOT_20261230` | Lich cu 30/12 · `Khong chay` |
| `task-5899` | `MOC_C_OPGAP_MN_PRE_MT_20261230` | `50 16 30 12 *` | `có` | **`RUNNING`** | `không có (lịch cũ)` (`—`) | `rc=—` · `EXPIRED_ONE_SHOT_20261230` | Lich cu 30/12 · `Khong chay` |
| `task-5900` | `MOC_D_OPGAP_MT_PRE_MB_20261230` | `50 17 30 12 *` | `có` | **`RUNNING`** | `không có (lịch cũ)` (`—`) | `rc=—` · `EXPIRED_ONE_SHOT_20261230` | Lich cu 30/12 · `Khong chay` |
| `task-5901` | `MOC_E_DAILY_REPORT_20261230` | `5 19 30 12 *` | `có` | **`RUNNING`** | `không có (lịch cũ)` (`—`) | `rc=—` · `EXPIRED_ONE_SHOT_20261230` | Lich cu 30/12 · `Khong chay` |

### 3.5. Bảng đối chiếu đủ `22/22` mục kế thừa (`FINAL-01..14` · `PHUC-01..03` · `HERMES-01..05`)

| Mã mục | Giữ / Sửa / Bỏ | Áp dụng ở đâu | Số liệu chứng minh (`302 / 126 / 9` ô + `V11406/V11407`) | Hiện vật | Điều kiện nâng lên Live |
|---|---|---|---|---|---|
| `PHUC-01__F_BT` | GIỮ chấm & ngữ cảnh live MN T3 (QD-108); SỬA/CHỜ trước khi đồng bộ vào ML MN (f0f2529c24588cae) vì 3 rủi ro lan MT | Live A (vietnix, tầng chấm & ngữ cảnh); bản vá đồng bộ ML MN chỉ ở dạng diff ngoài web/ | 302 ô MT+MB: đồng nhất B0==A_LIVE 299/299 sạch. 126 ô: đã nền sẵn trong A (không cộng lặp). 9 ô live: 29/12 MN loại đúng #1='81' chỉ trúng Bến Tre. Rủi ro V11406 đồng bộ ML MN: nhãn dương sai Bến Tre-only 28.51% (CSV) / 27.02% (LSTM); 3 rủi ro lan MT — (1) đổi 25/25 ngày T3 (2026-07-14..2026-12-29, XGB +1/RF -1) & 25/25 ngày thường (2026-12-01..2026-12-30) do LIMIT 70; (2) xung đột 2 chiều với ML-T1 (L252–282); (3) lọc sau LIMIT 70 làm co total_draws không đối xứng & thiếu ORDER BY. | `docs/phien_20261223/ban_va_final_san_sang/patch_lo2_ben_tre_7_tang.diff; patch_f_bt_bo_sung_dong_bo_ml_mn_20261231.diff (sha16=f0f2529c24588cae); ket_qua_doi1_goc_ml_mo_xe_mn_3112_20261231.json` | Chấm & ngữ cảnh đã live (theo dõi D+1/D+3/D+7 QD-108). Riêng đồng bộ ML MN: bắt buộc giải quyết xung đột 2 chiều ML-T1, lọc trước LIMIT 70 kèm ORDER BY cố định, xác nhận train–serve MT trước khi Owner duyệt QD riêng. |
| `PHUC-02__P_C1_F_PROMPT_A_B` | GIỮ đo riêng tại Pilot v2.1b; CHƯA đưa vào FINAL A live (SỬA ghi chú mẫu số tĩnh denominator_note) | Chỉ đo riêng (sandbox_pilot_c_prompt, ngoài Live A & Final B Sandbox) | 302/126 ô: không tác động (0 có trong web/). 9 ô live FINAL A: 0 ô đổi (triệu chứng nền 8/18 lượt AI trong 6 ô đầu trả 1 số). Phản ví dụ V11406: 31/12 MB (Opus 39→51 mất BT, tự giáng 39 xuống #2) và 29/12 MT (18→58 mất BT). Ngoài ra score_summary_2026-12-31.json live còn chuỗi denominator_note tĩnh cũ (chưa áp diff). | `docs/phien_20261223/ban_va_final_san_sang/patch_f_prompt_a_hop_dong_chinh_phu.diff; patch_f_prompt_b_chuan_hoa_parser.diff; dieu_tra_sau_xo_va_ung_vien_moi_20261231/patch_pilot_v2_1b_dynamic_denominator_note.diff` | Chỉ xét khi Pilot v2.1b có đủ mẫu tiến cứu sạch (n lớn, không suy giảm BT/ST) và Owner duyệt QD riêng. |
| `PHUC-03__TOP8_P120_P2_P3_AUTO_BET` | BỎ P120/P2/P3/auto-bet; RIÊNG PHUC_CONSENSUS_2FAM giữ ở chế độ ĐO RIÊNG (chưa chứng minh ngoài mẫu) | Đã bác bỏ (P120/P2/P3/auto-bet) · Chỉ đo riêng (PHUC_CONSENSUS_2FAM từ V11406) | Hồi cứu cũ: Phúc top-8 108/300 BT < FINAL 110/300; P1 đổi 40 mất 12; P3 mất 4/23 ST; auto-bet dừng 20/12. V11406 — PHUC_CONSENSUS_2FAM ĐẢO CHIỀU CỬA SỔ: 126 ô BT 39/126 (0), ST_off 33/56 (+3), ST_all 69/126 (+3), RAW 82/252 (+4), đổi 48 ô; 428 ô ĐẢO CHIỀU: BT 142/428 (0), ST_off 67/121 (+2), ST_all 230/428 (−7 vs 237), RAW 275/856 (−7 vs 282), đổi 166 ô; 9 ô live: BT 5/9 (0), ST_all 6/9 (0), RAW 8/18 (+1 vs 7/18). | `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/dieu_tra_sau_xo_va_ung_vien_moi_20261231/ket_qua_doi3_ngon_total_va_bac_thang_ung_vien_20261231.json; spec_ung_vien_final_moi_khoa_20270101.json` | P120/P2/P3/auto-bet: không nâng. PHUC_CONSENSUS_2FAM: bắt buộc giải thích rõ vì sao -7 trên 428 ô và vượt kiểm tiến cứu ngoài mẫu (đăng ký trước ngưỡng 01/01) mới xét. |
| `HERMES-01__539C_V3` | GIỮ nguyên đối chiếu đa nguồn xổ số 539c v3 trong scraper | Live A (web/backend/scraper.py, tầng thu thập kết quả) | 302/126/9 ô: 0 đổi số BT/ST trực tiếp; bảo vệ toàn vẹn nguồn kết quả xổ số đầu vào cho toàn bộ các đợt chấm. | `web/backend/scraper.py (539c v3 tại L291/306/335/428/621/739/848/918)` | Đang live; duy trì giám sát lệch nguồn & log đối chiếu định kỳ. |
| `HERMES-02__F_539A` | GIỮ cổng chặn & cách ly ghi kết quả sai mới (QD-109); lưu ý đồng bộ diff về máy dev | Live A (vietnix, web/backend/database.py; chưa đồng bộ file cục bộ máy dev) | 302/126 ô: không tác động hồi cứu. 9 ô live (29–31/12): 0 dòng cách ly sai, toàn bộ dòng đài hợp lệ cấu trúc. | `docs/phien_20261223/ban_va_final_san_sang/patch_fu539a_chan_ghi_sai_moi.diff` | Đang live trên vietnix; hoàn tất chuỗi D0/D+1/D+3/D+7 và đồng bộ mã về kho dev khi Owner duyệt. |
| `HERMES-03__WRITE_ONCE_CUTOFF_OP_GAP_01` | GIỮ nguyên vỏ vận hành write-once O_EXCL, cutoff trước xổ & OP-GAP-01 (không tính là tăng WIN) | Final B Sandbox & Gói Hermes ngoài VPS (SV2 v2.2); chưa tích hợp vào DB write của Live A | 302/126 ô: 0 đổi số BT/ST. 9 ô live & 9/9 ô SV2-WAVE1: 100% biên nhận khớp SHA-256, 0 ghi đè hậu xổ; chạy lại offline từ gói ngoài VPS đạt 9/9 ô rc=0, 63/63 nhánh khớp 100%. | `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/chay_ung_vien_b_song_song.py; E:\Lottery_AI_Test_Backups\goi_hermes_ngoai_vps_20261231\runner_v2_2\` | Giữ làm chuẩn niêm phong cho mọi phép đo song song; nếu tích hợp vào Live A cần QD riêng + kiểm tương thích updated_at. |
| `HERMES-04__TOTAL_DE_F14_E3_RULEH_JEV` | BỎ toàn bộ công thức TOTAL D/E, F14, E3 Bayes 60d, Rule H, JEV và HERMES_ASOF14D | Đã bác bỏ (không áp dụng vào Live A hay Final B Sandbox) | Hồi cứu cũ: D/E 100/300 & 105/300 < FINAL 110/300; JEV 23.83% < 25.70%; H3 W2 -4 BT; H4 DEV -6/-7. V11406 — HERMES_ASOF14D: 126 ô BT 36/126 (−3 vs 39), ST_off 29/56 (−1 vs 30), ST_all 64/126 (−2 vs 66), RAW 74/252 (−4 vs 78), đổi 37 ô; 428 ô BT 139/428 (−3 vs 142), ST_all 241/428 (+4), RAW 284/856 (+2); 9 ô live: hòa BT 5/9, ST_all 6/9, RAW 7/18. | `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/dieu_tra_sau_xo_va_ung_vien_moi_20261231/ket_qua_doi3_ngon_total_va_bac_thang_ung_vien_20261231.json` | Không nâng lên live (suy giảm BT trên cả 126 lẫn 428 ô và trượt cả 4 chỉ số trên 126 ô). |
| `HERMES-05__DIEN_TAP_KHOI_PHUC_TAM` | SỬA & CHỐT SỚM 31/12 thành Gói Hermes + SV2 v2.2 ngoài VPS tự chứa (không chờ 12/01) | Gói chuẩn ngoài VPS (goi_hermes_ngoai_vps_20261231) — lưu trữ & khôi phục độc lập | 302/126 ô: không tác động BT/ST Live A. 9/9 ô SV2-WAVE1 (26–28/12): giải nén kiểm 3/3 DB SQLite integrity_check=ok (state.db 89170 dòng, kanban.db 0 dòng, projects.db 2 dòng); chạy thật subprocess shadow_v2_scorer.py từ gói ngoài VPS đạt 9/9 ô rc=0, 63/63 nhánh khớp 100%, export-dashboard rc=0. | `E:\Lottery_AI_Test_Backups\goi_hermes_ngoai_vps_20261231\MANIFEST_SHA256_GOI_HERMES_NGOAI_VPS.json; docs/phien_20261223/kiem_toan_chu_ky_live/HUONG_DAN_PHUC_HOI_VA_CHAY_LAI_GOI_HERMES_NGOAI_VPS_20261231.md` | Chỉ dùng cho khôi phục/lưu trữ/đối soát offline; KHÔNG bật lại cron Hermes cũ hay nạp lại SV2-WAVE1 (đã dừng 29/12) nếu không có QD riêng của Owner. |
| `FINAL-01__PB22_CONTEXT_ONLY` | GIỮ nguyên prompt thuần ngữ cảnh PB-22.0 (QD-094) | Live A (web/backend/gpt_analyzer.py, LLM_CONTEXT_ONLY_V2_LANE='all') | 302 ô MT+MB: đồng nhất tầng tổng hợp 299/299 sạch. 126 ô: nền A BT 39/126 (30.95%), ST_all 66/126 (52.38%). 9 ô live (29–31/12): BT 5/9 (55.56%), ST_off 5/6, ST_all 6/9, RAW 7/18. | `web/backend/gpt_analyzer.py (PB-22, L1062); web/backend/main.py (L9726)` | Đang live (QD-094); chỉ đổi qua thử nghiệm có QD riêng & kiểm ngoài mẫu. |
| `FINAL-02__ROSTER_3AI_4ML_DERIV` | GIỮ nguyên đội hình 10 phiếu output-eligible (3 AI + 4 ML + 3 dẫn xuất) | Live A (web/backend/main.py & model_registry.py) | 302 ô MT+MB: nền ổn định sau V10917. 126 ô: nền A 39/126 BT, 66/126 ST_all. 9 ô live: BT 5/9, ST_all 6/9 (mọi nhánh B1/B2 đều đọc từ 10 phiếu này). | `web/backend/model_registry.py; web/backend/main.py` | Đang live; mọi thay đổi roster phải kiểm mù độc lập & QD riêng. |
| `FINAL-03__MINED_RULES_OFF_AND_WR_GATE` | GIỮ MINED_RULES_MODE='off' & cổng BT/WR hiện hành (MB 0/0 từ V11220) | Live A (web/backend/main.py:9951-9955) | 302/126 ô: nền A. 9 ô live (6 ô 29–30/12 soi chi tiết): wr_gate_filtered=[], 0 loại model. | `web/backend/main.py (MINED_RULES_MODE, REGION_GATE_OVERRIDE)` | Đang live; giữ nguyên ngưỡng tới khi có bằng chứng ngoài mẫu mới. |
| `FINAL-04__PP1_CONVERGENCE_DAMPENER` | GIỮ PP-1 (×0.85 MN/MB, MT=1.0 từ V10749); chỉ ghi chú sai số log FP 1-ULP | Live A (web/backend/main.py:10251-10302) | 302/126 ô: thuộc nền A. 6/6 ô live 29–30/12: enabled=True, events=[], 0 đổi số (2 cờ hiển thị cũ ở MB là FP float64 1-ULP). | `web/backend/main.py (_PP1_DAMPENER_FACTOR)` | Đang live; không cần sửa hành vi điểm khi events=[]. |
| `FINAL-05__V10640_MN_OVERRIDE` | GIỮ nguyên trạng (chỉ MN bật specialist, MT/MB tắt từ V10917) | Live A (MN only, web/backend/_v10640_official_perslice_override.py) | 302 ô MT+MB: tắt hoàn toàn (299/299 sạch B0==A_LIVE). 428 ô: kích hoạt 14 ô MN (trong lịch sử 40/788 ô sạch MN 02/06..14/11). 9 ô live: 29–30/12 MN v10640_applied=False. | `web/backend/_v10640_official_perslice_override.py; ket_qua_doi_d_total_100_goi_58_61_ke_thua_20261231.json` | Đang live trên MN; không đổi khi chưa cô lập riêng biến V10640 và có QD của Owner. |
| `FINAL-06__MT_LANE_FUSION_095_115` | GIỮ hệ số làn MT (0.95 ai_chain, 1.15 rerun_post_mn) | Live A (MT only, web/backend/main.py:10193-10196) | 302 ô MT+MB: đồng nhất 299/299 sạch. 9 ô live: áp trên 4 phiếu ai_chain ở 29–30/12 MT; phản chứng nâng 0.95→1.0 không đổi top-2/BT. | `web/backend/main.py (mt_ai_chain_downweight, mt_rerun_post_mn_boost)` | Đang live trên MT; chỉ xét bỏ khi có chứng cứ dài hạn vượt mẫu tối thiểu. |
| `FINAL-07__F_LOCK_MN_SAT_V10781_E5` | GIỮ nghỉ khóa tiền Thứ Bảy MN (chủ đích V10781 E5) | Live A (_v10759_money_board.py, chính sách khóa tiền MN T7) | 302/126/9 ô: không đổi thuật toán chọn số; MN chỉ khóa BT1 (lock_covers_st=False); các ngày 29–31/12 không rơi vào T7. | `web/backend/_v10759_money_board.py (MN_BT1_SKIP_WEEKDAY)` | Đang live; giữ chính sách quản trị rủi ro vốn theo QD cũ. |
| `FINAL-08__F_PROMPT_C_A_FIX_B2_FIX` | GIỮ ở bản sao đo song song (A_FIX/B2_FIX); SỬA vệ sinh lỗi cộng đúp khi Owner duyệt QD riêng | Final B Sandbox (A_FIX, B2_FIX); chưa cài vào web/backend/main.py | 302 ô MT+MB: kích hoạt 3/302 ô cộng đúp (16/804 toàn lịch sử). 126 ô: 0/126 kích hoạt (A_FIX == A: BT 39/126, ST_all 66/126). 428 ô: đổi 1 ô (2026-09-30 MB), 0 đổi điểm. 9 ô live: 0/9 kích hoạt (A_FIX == A: BT 5/9, ST_all 6/9). | `docs/phien_20261223/ban_va_final_san_sang/patch_f_prompt_c_khong_cong_dup_total.diff (sha16=ae80790558da1fb8)` | Đủ điều kiện xem xét cài như bản vá vệ sinh dữ liệu (0 hồi quy trên 126 & 9 ô), cần QD riêng của Owner + phiếu cài 6 mục. |
| `FINAL-09__B1_D6_CAP40` | GIỮ đo song song bản sao (KHÔNG nâng lên live từ dữ liệu hiện tại) | Final B Sandbox (B1_D6_CAP40 / FULL_CAP40) & Chỉ đo riêng (SLOT2_CAP40 hậu nghiệm) | 428 ô (CỬA_SỔ_CHỌN): FULL_CAP40 BT 148/428 (+6), ST_all 242/428 (+5), RAW 292/856 (+10); SLOT2_CAP40 BT 142/428 (0), ST_all 242/428 (+5), RAW 292/856 (+10), đổi 135 vs A_FIX / 136 vs A. 126 ô: FULL_CAP40 BT 38/126 (−1), ST_all 65/126 (−1), RAW 77/252 (−1); SLOT2_CAP40 BT 39/126 (0), ST_off 31/56 (+1), ST_all 65/126 (−1), RAW 77/252 (−1). 9 ô live (V11406): FULL_CAP40 BT 4/9 (−1 vs 5/9 — mất 2 BT ngày 30/12 MT 76→38 & MB 44→91, +1 ngày 29/12 MT), RAW 8/18 (+1); SLOT2_CAP40 BT 5/9 (0), RAW 8/18 (+1) nhưng 29/12 MT khóa #1='24' trượt. | `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/chay_ung_vien_b_song_song.py; ket_qua_doi3_ngon_total_va_bac_thang_ung_vien_20261231.json` | Không nâng lên live; tiếp tục đo tiến cứu đủ sức mạnh thống kê (RM-21: ~240 ngày gộp 3 miền cho +5pp ở power 80%), có đăng ký ngưỡng trước & QD Owner. |
| `FINAL-10__B2_EQ_ELIG` | GIỮ đo song song bản sao (chưa ưu thế rõ) | Final B Sandbox (B2_EQ_ELIG) | DEV 276: đánh đổi +3 BT / −5 ST>=1. 6 ô live 29–30/12: đổi 2/6 ô vị trí #2 (29/12 MB, 30/12 MT), 0 lệch điểm BT (3/6) hay ST>=1 (4/6). | `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/chay_ung_vien_b_song_song.py` | Phải chứng minh hết đánh đổi −ST>=1 trên mẫu tiến cứu ngoài cửa sổ chọn và có QD riêng. |
| `FINAL-11__B3_CNT_S1_COMBO_NO_TOKEN` | GIỮ làm mốc đối chiếu 0-AI (eval-only, lọc khỏi FINAL A) | Final B Sandbox (B3_CNT_S1) & eval-only DB (lọc khỏi Live A) | 6 ô live 29–30/12: khác A_LIVE 5/6 ô; BT 3/6 bằng A, ST>=1 3/6 & 2/4 khóa (−1 ST tại 29/12 MT). Không đưa vào chốt FINAL A. | `web/backend/model_registry.py (L855); web/backend/main.py (lọc L125..2301); chay_ung_vien_b_song_song.py` | Không nâng làm bộ chốt chính; chỉ giữ làm mốc đối chiếu chi phí 0-AI. |
| `FINAL-12__PP5_FAMILY_BONUS` | BỎ (đã tắt cứng ENABLE_FAMILY_BONUS=False) | Đã bác bỏ (tắt cứng trong web/backend/main.py:10323) | 302/126/9 ô: enabled=False, events=[], 0 đổi số. | `web/backend/main.py (ENABLE_FAMILY_BONUS=False, L10323)` | Không nâng; chỉ mở lại nếu có giả thuyết ngoài mẫu & QD riêng. |
| `FINAL-13__LEGACY_G8_DH1_RIDGE_DROP_SMART` | BỎ các thử nghiệm cũ (DH-1.0/G8 MB, D2 bỏ smart-ensemble, Ridge 8-feat); FU-493 pause caller giữ dạng diff | Đã bác bỏ (không có nhánh hoạt động) | Hồi cứu cũ: D2 bỏ smart-ensemble W2 −2/−4; Ridge 8-feat DEV −15 BT; FU-493 chưa cài. 302/126/9 ô: 0 tác động. | `docs/phien_20261223/ban_va_final_san_sang/patch_fu493_pause_caller.diff; ket_qua_ma_tran_thi_nghiem_444_o_20261229.json` | Không lặp lại các biến thể đã thua; riêng FU-493 cần QD riêng nếu phát sinh nhu cầu tạm dừng caller. |
| `FINAL-14__ML_T1_T4_PATCHES` | GIỮ dạng bản vá chờ kiểm/duyệt riêng (lưu ý xung đột 2 chiều ML-T1 với F-BT) | Chỉ đo riêng (4 tệp diff ngoài web/backend/) | 302/126/9 ô: 0 tác động (chưa cài). V11406 phát hiện ML-T1 (L252–282) xung đột trực tiếp 2 chiều với patch F-BT ML MN (f0f2529c24588cae). | `docs/phien_20261223/ban_va_final_san_sang/patch_ml_t{1,2,3,4}_*.diff` | Tách giải quyết xung đột ML-T1 × F-BT, qua 5 cổng retrain, kiểm thử không hồi quy & Owner duyệt QD riêng cho từng bản vá. |

---

## 4. Hướng xử lý và vì sao chọn

1. **Chốt sớm 2 thứ kiểm soát được ngay (`31/12`):** gói Hermes tự chứa + chạy lại thật ngoài VPS (`9/9` ô, `63/63` nhánh) và `Final B` Sandbox bật/tắt 3 lớp mô-đun (`18/18 PASS`, `437/437` khớp). Không chờ hết `15` ngày mới dựng sandbox, nhưng cũng **không nâng live** trước khi có lợi thế ngoài mẫu.
2. **Tách tuyệt đối sửa lỗi kỹ thuật (Lớp 1) khỏi quy tắc dự đoán mới (Lớp 2):**
   - Lộ trình sửa lỗi kỹ thuật (từng phiếu cài riêng sau `03/01`, mỗi bản kiểm `RM-16` + theo dõi `7` ngày): `F-PROMPT-C → F-PROMPT-B → ML-T3 → ML-T1 → FU-493-CORE → F-BT đồng bộ học MN` (khuyên dùng `v2-A` no-op sạch nếu không muốn lệch thêm `MT`, hoặc cặp tuần tự `v2-B` → `ML-T1 trên nền v2-B` nếu chủ đích lọc Bến Tre cả khỏi cross-momentum `MT`).
   - Lộ trình đo tiến quy tắc dự đoán mới (`FINAL-SC-V1` và watchlist hậu nghiệm `SLOT2_CAP40` tách riêng qua sidecar `SC-V1`): **`90` ô / `30` ngày** là mốc kiểm an toàn ban đầu; **`~240` ngày gộp** (~`685` ô bỏ T7 MN) mới đủ sức mạnh phát hiện `+5pp BT` ở power `80%` (`RM-21`).
3. **Không đặt bộ canh dài hạn trên `srv2277540`:** hạn VPS `15/01/2027`, đã `0` phụ thuộc cho `B-WAVE1`, `Pilot v2.1b`, `SC-V1` và `Final B Sandbox`; khóa sổ kiểm đôi `<= 12/01/2027`. Đề xuất chuyển sang điểm canh nhẹ ngoài Windows bền vững sau `15/01` (tách khỏi `FINAL` trên `vietnix`).

---

## 5. Đã làm gì

- Thư mục phiên: `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/dieu_phoi_6_tuyen_final_b_hermes_20261231/` (`19` tệp sau phản biện: `7` script `.py` tên sạch `_v11208`, `3` `.diff`, `2` cấu hình/selftest JSON, `6` JSON bằng chứng `ket_qua_tuyen1..6_*.json`, `1` kế hoạch hậu `15/01`).
- Hướng dẫn phục hồi ngoài VPS: `docs/phien_20261223/kiem_toan_chu_ky_live/HUONG_DAN_PHUC_HOI_VA_CHAY_LAI_GOI_HERMES_NGOAI_VPS_20261231.md` (`a3bd272361025307`).
- Gói chuẩn ngoài VPS: `E:/Lottery_AI_Test_Backups/goi_hermes_ngoai_vps_20261231/` (`71` tệp, manifest `1c9490dafd6557b2` RAW / `2453d7daf2142630` LF).
- Đồng bộ `docs/SO_TUONG_TAC_OWNER.md` (append nguyên văn `2026-12-31T21:20:01+07:00`), `00_CHI_MUC_CHINH_S1_REF_CNT.md` (`Mục 7.A`, giữ `26/26` mã, `0` đóng), `REPORT_V11400.md` (`## 43`), `evidence/` (`6` JSON sạch sau phản biện).

---

## 6. Cổng kiểm

- `git diff web/` = **trống**; `4/4` SHA-16 LF khóa `B-WAVE1` **khớp tuyệt đối** (`3fc5ff5cc3fd8237`, `890a1267fe48dd5d`, `5661167d059cb6e3`, `55ec63d518a9ad8b`).
- `_v11208` quét tên tệp `.py`: `0/7` vi phạm; quét bảo mật JSON/MD: `0` IPv4, `0` email, `0` khóa, `0` đường dẫn quản trị gốc, `0` cụm từ cấm.
- Đội 1: `v2-A` + `ML-T1` `rc=0`, cặp `v2-B` → `ML-T1 trên nền v2-B` `rc=0` + `py_compile` + rollback exact SHA.
- Đội 2: `P_C2_ANCHOR_LOCK_TOP1` **`16/16 PASS`** (`RM-15`).
- Đội 3: `0/437` lệch, `SC-V1` **`selftest 12/12 PASS`**, `rehearsal 9/9`, `live_sc_v1/` = `0`.
- Đội 4: SSH `RO` `srv2277540` `0` ngày mới, `3/3` DB SQLite `ok`, chạy lại **`9/9` ô `rc=0`, `63/63` nhánh khớp `100%`**.
- Đội 5: `Final B` sandbox **`18/18 PASS` (`rc=0`)**, khớp **`437/437` ô** trên cả `5` cấu hình.
- Các cổng kho: `kiem_chong_roi_viec.py --kiem` / `--doi-soat`, `_v11062_nang_version.py --kiem`, `_v11027_so_muc_quan_tri.py`, `_v10921_report_gate.py V11407` & `V11400`, `git pre-commit 15/15` (chạy ở bước chốt sau phản biện Đội 6).

---

## 7. Vướng vấp

- **`F-BT v1.0` vs `ML-T1`:** xung đột hunk `L252–282` (`rc=1`) và co `total_draws` `MT` (`67–68/70`). Đã tách thành `v2-A` và cặp tuần tự `v2-B` → `ML-T1 trên nền v2-B`.
- **Hiển thị `manage_task list`:** chỉ hiện `3/13` task do bộ đệm trượt UI — đã khắc phục bằng kiểm trực tiếp `manage_task status` cho từng ID (`21:25 VN`).
- **Nhật ký `Pilot v2.1b`:** `task-4690..4692` còn thiếu `exit_code`/`runner_version` trong JSONL (`LOG_MISSING_EXIT_CODE`).
- **Manifest local cũ (`RM-01`):** `1` phép trong `_v10920_decision_ledger.py` trả `KHÔNG_KẾT_LUẬN_ĐƯỢC` do manifest dev cũ — toàn bộ phép đo `V11407` dùng `vietnix` `RO` và snapshot đã băm.
- **`12` báo cáo công khai cũ thiếu:** `V11399..V11386` (thuộc `FU-551`, `QUÁ_HẠN 2026-12-26`).

---

## 8. Gỡ về

- Phiên này **`0` sửa `web/`, `0` ghi `vietnix`, `0` ghi `srv2277540`, `0` chạm `B-WAVE1`/`Pilot`**. Không cần quay lui production.
- Nếu muốn gỡ bỏ thư mục làm việc mới hoặc gói sao lưu ngoài VPS: giữ nguyên `hermes_vps_backup_20261225/` và `shadow_wave1_checkpoint_20261228/` gốc; chỉ xóa thư mục `dieu_phoi_6_tuyen_final_b_hermes_20261231/` hoặc `goi_hermes_ngoai_vps_20261231/` khi Owner chỉ thị.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

### A. `FINAL` (`vietnix` — `15` mã)
- **`F-KEY`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=26/12`, `D+1=27/12`, `D+3=29/12`, `30/12`, `31/12` ĐẠT; chờ `D+7=02/01/2027`).
- **`F-493`** (`FU-493`) — `QUÁ_HẠN 2026-12-19` · `LINUX_LAB_PROVEN_ISOLATED_VM`, `NOT_DEPLOYED` (phiếu cài riêng sau `03/01`).
- **`F-539a`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=28/12`, `D+1=29/12`, `D+2=30/12`, `D+3=31/12` ĐẠT; chờ `D+7=04/01/2027`).
- **`F-539b`** — `ĐÃ_PHÁT_HIỆN` (giữ DB gốc, sau `04/01/2027`).
- **`F-539c`** — `ĐÃ_PHÁT_HIỆN` (`id=31`, `KG 18/10`, `ĐN 02/09`, `235` dòng cũ, lịch Tết `E2 < 04/02/2027`).
- **`F-BT`** — `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY` (`D0=29/12`, `D+1=30/12` ĐẠT; chờ `D+3=01/01`, `D+7=05/01/2027`). `V11407`: đã dựng `v2-A` (no-op sạch) và cặp `v2-B` → `ML-T1 trên nền v2-B` (`rc=0`, không co `total_draws` `MT`).
- **`F-LOCK-MN`** — `CO_CHU_DICH_V10781_E5` (`31/12` ĐẠT; `02/01` & `09/01` nghỉ theo chính sách).
- **`F-PROMPT`** — `ĐANG_CHẠY_V2_1B_OPUS` (`8/82`) · `F-PROMPT-C v1.2 NOT_DEPLOYED`. `V11407`: xác định `pick_count==1` do prompt `PB-22.0`; `P_C2_ANCHOR_LOCK_TOP1` `16/16 PASS RM-15`.
- **`F-ML`** — `HOLD_SWITCH_TO_B_PAUSE_ONLY_0301` (`paused=false` `21:01:19 VN`, cần `P1`/`P2` để áp đêm `31/12` hoặc `01/01 22:48–23:27 VN`); giữ `TOP_N_LUC_HOC=30`.
- **`F-TOTAL`** — `ĐANG_ĐO_LIVE` (`9/45` `B-WAVE1`) · `SC-V1` sidecar `selftest 12/12`, `rehearsal 9/9`, `live_sc_v1=0` (mở khóa `01/01 15:43:15 VN`) · `Final B` sandbox `18/18 PASS` (`437/437`).
- **`F-545`** (`FU-545`) — **`QUÁ_HẠN 2026-12-24`** · `ĐÃ_TRIỂN_KHAI` (`DEPLOYED_PENDING_LIVE_VERIFY`, chờ `1` phiên hết hạn → đăng nhập lại thật).
- **`F-546/547`** (`FU-546` **`QUÁ_HẠN 2026-12-26`** · `FU-547` đến hạn **`2026-12-31`**) — `FU-546` `ĐÃ_SỬA_BẢN_SAO` (`12/12`); `FU-547` phương án tách `4` mục (`NOT_DEPLOYED`).
- **`F-496`** (`FU-496`) — **`QUÁ_HẠN 2026-12-24 & 2026-12-28`** · chờ Owner duyệt `7` trang & ảnh `804 px`.
- **`F-GON`** — `ĐÃ_PHÁT_HIỆN` (`0` xóa, kiểm kê `RM-20`, sau `08/01/2027`).
- **`F-QT`** — `ĐÃ_ĐỒNG_BỘ V11407` · **`FU-551`** **`QUÁ_HẠN 2026-12-26`** (còn quyền `git push` kho mã riêng + `12` báo cáo cũ `V11386–V11399`) · **`FU-550`** đến hạn **`2026-12-31`** · `QD-056 D2`/`H0018..21` quá hạn `2026-12-29` · `DX-TRUY-NGUON v1.2` (`NOT_DEPLOYED`).

### B. `SHADOW` (`srv2277540.hstgr.cloud` — `11` mã)
- **`S-HT`** — **Đã đóng gói tự chứa & khôi phục chạy lại `3/3` DB + `9/9` ô (`63/63` nhánh `rc=0`) ngoài VPS ngay `31/12`** (khóa kiểm đôi `<= 12/01`, hạn VPS `15/01/2027`).
- **`S-KEY`** — `CHƯA_ĐỦ_D3_D7_DO_V2_2_DỪNG_Ở_3_15` (chờ quyết đóng sổ `v2.2`).
- **`S-PROMPT`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2`.
- **`S-ML`** — `LƯU_TRỮ_LỊCH_SỬ_V2_2`.
- **`S-LIVE`** — `DỪNG_SỚM_KHÔNG_CHỌN_LAM_ỨNG_VIÊN` (`9/45`, `45/45` tệp đã vào gói ngoài VPS).
- **`S-DEV`** — `13/13` task kiểm trực tiếp `21:25 VN` (`7/7` daemon `RUNNING`, `task-4825 RUNNING`, `5` lịch cũ `30/12` `0` trigger); lộ trình hậu `15/01/2027` không đặt canh dài hạn trên `srv2277540`.
- **`S-TOTALVAR`** — `ĐÃ_SỬA_BẢN_SAO` (sau `12/01/2027`).
- **`S-DASH`** — `ĐÃ_SỬA_BẢN_SAO` (`v1.3` + `c8e0835d…`, `21/21 PASS`, `NOT_DEPLOYED`).
- **`S-HIST`** — `TÁCH_2_GÓI` (`v2.2` đã chốt gói ngoài VPS; `B-WAVE1` tổng kết sau `12/01/2027`).
- **`S-EVAL1`** — `ĐANG_THU_THẬP` (`B-WAVE1 9/45`, `Pilot v2.1b 8/82`, `SC-V1 0` chờ `01/01`; chốt đọc `12–14/01/2027`).
- **`S1-REF`** — `BLOCKED` (quyền thư mục trên `vietnix`, giữ nguyên không nới).

TanPhatAI cần làm: kiểm độc lập `6` hiện vật JSON trong `evidence/` (đặc biệt: gói Hermes ngoài VPS `9/9` ô `63/63` nhánh `rc=0`, `Final B` sandbox `18/18 PASS` `437/437`, `F-BT v2-A`/`v2-B` tách `ML-T1`, `PB-22.0` gốc `pick_count==1` & `ML_TREE_META` đè `37/126` / `4/9`, đảo chiều `PHUC_2FAM` `W_302` `−10 ST_all` vs `W_126` `+3 ST_all`), đối chiếu `22/22` mục kế thừa, nhắc Owner riêng `P1/P2` cho Phương án `B` `Retrain 03/01` (`paused=false`), và giữ đủ `26/26` mã (`0` đóng) gồm `FU-551`, `FU-550`, `FU-547`.
