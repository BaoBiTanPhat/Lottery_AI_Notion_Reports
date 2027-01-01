# Phiếu chuẩn bị chạy tiến `ONE-SHOT` `3` miền (`MN · MT · MB`) — Hermes v3.1

> **Trạng thái:** **CHỜ OWNER DUYỆT (`0` lịch đã đặt · `0` lịch lặp · `$0,00` API đã gọi khi lập phiếu)**
> **Ngày lập (VN):** `2027-01-01` · **Mũi:** Mũi E (`V11415`)
> **Điều kiện nền đã đạt:** `18/18` kịch bản E2E sandbox 3 miền PASS (`mui_e_kiem_van_hanh_3_mien_20270101.json`) + `MN` Thứ Ba loại Bến Tre PASS + `pre_live == post_live` 100% + `0` timer lặp trên VPS `srv2277540`.
> **Lưu ý hạ tầng:** VPS `srv2277540` (Hermes) hết hạn **`15/01/2027`** — anh Tân xử lý gia hạn riêng.

---

## 1. Phạm vi chạy tiến `ONE-SHOT` (chỉ chạy đúng `1` kỳ mỗi miền khi Owner duyệt)

Đề xuất chạy **`2027-01-03` (Chủ Nhật)** — đủ `3` miền trong `1` ngày, `0` đụng luật loại đài Bến Tre (chỉ áp MN Thứ Ba) và có dòng khóa chuẩn hơn MN Thứ Bảy (`V10781 E5`):

| Miền | Ngày mục tiêu | Đài chơi (`play` — `ma_tran_mien_thu_dai_v1.json`) | Đài loại | Chế độ |
|---|---|---|---|---|
| **`MN`** | `2027-01-03` (Chủ Nhật) | Tiền Giang · Kiên Giang · Đà Lạt (`3` đài) | — | `ONE-SHOT` (`MaxIterations=1`) |
| **`MT`** | `2027-01-03` (Chủ Nhật) | Kon Tum · Khánh Hòa · Thừa Thiên Huế (`3` đài) | — | `ONE-SHOT` (`MaxIterations=1`) |
| **`MB`** | `2027-01-03` (Chủ Nhật) | Thái Bình (`1` đài · `27` giải) | — | `ONE-SHOT` (`MaxIterations=1`) |

*(Nếu Owner duyệt chạy `MT`/`MB` ngay hôm `02/01` hoặc ngày khác, chỉ thay tham số `--date YYYY-MM-DD`; **tuyệt đối KHÔNG bật lịch lặp** và **KHÔNG đụng `B-WAVE1`/`Pilot v2.1b`** đang chạy.)*

---

## 2. Khung giờ `seal / freeze / score` (`Asia/Ho_Chi_Minh`, tránh phút `:04–:06`)

| Miền | `cutoff` (VN) | `draw` (VN) | `score_from` (VN) | `seal` (`MaxIter=1`) | `freeze` (`MaxIter=1`) | `score` (`MaxIter=1`) | Khoảng cách với `B-WAVE1` / `Pilot` |
|---|---|---|---|---|---|---|---|
| **`MN`** | `15:45:00` | `16:15:00` | `16:45:00` | **`15:36`** (`36 15 3 1 *`) | **`15:50`** (`50 15 3 1 *`) | **`16:48`** (`48 16 3 1 *`) | Pilot `15:18` · B-WAVE1 seal `15:44` / score `16:46` |
| **`MT`** | `16:58:00` | `17:15:00` | `17:45:00` | **`16:49`** (`49 16 3 1 *`) | **`17:02`** (`2 17 3 1 *`) | **`17:48`** (`48 17 3 1 *`) | Pilot `16:38` · B-WAVE1 seal `16:57` / score `17:46` |
| **`MB`** | `17:58:00` | `18:15:00` | `18:45:00` | **`17:49`** (`49 17 3 1 *`) | **`18:02`** (`2 18 3 1 *`) | **`18:54`** (`54 18 3 1 *`) | Pilot `17:38` · B-WAVE1 seal `17:57` / score `18:52` |

> **Lưu ý tránh va chạm `nonblocking_lock` & phút cấm:**
> - Tất cả 9 mốc đều **tránh phút `:04–:06`** và **không trùng phút** với `B-WAVE1` (`15:44 / 16:46 / 16:57 / 17:46 / 17:57 / 18:52`) hay `Pilot v2.1b` (`15:18 / 16:38 / 17:38 / 18:57`).
> - `MT` `seal` (`16:49`) chạy sau `MN` `score` (`16:48`, thực chạy ~`3s`); `MB` `seal` (`17:49`) chạy sau `MT` `score` (`17:48`, thực chạy ~`3s`). Nếu khóa `relay_v31.lock` đang giữ, relay thoát sạch `rc=2 OVERLAP_LOCK_HELD` (`0` chạy đúp).
> - **Nhắc kỳ đặc biệt sau `03/01`:** `MN` Thứ Bảy thường gặp `LOCK_ROW_MISSING` (`V10781 E5` — hạ `THAM_DO_TRUOC_XO`, `n=0`); `MN` Thứ Ba (`05/01`) tự động loại **Bến Tre** (`excluded_bentre_tue_rows=1`).

---

## 3. Cổng phần mềm bắt buộc — `relay_hermes_v31/1.3.1`

- **Tệp điều phối:** `docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_hermes_v3_va_mo_goc_20261231/van_hanh_hermes_v31_mot_o_live.py`
- **Phiên bản khóa:** `relay_hermes_v31/1.3.1` · **`sha16_lf=d913d215168101e3`**
- **Ba cổng cứng đã kiểm chứng `18/18` PASS:**
  1. `score` **cấm chụp bù** `final_v31.json` sau xổ (`MISSING_PRE_DRAW_FINAL_A_FREEZE`, `rc=20`).
  2. `score` **chặn chấm non** khi thiếu đài chơi hoặc thiếu giải ĐB (`CHO_KET_QUA`, `rc=30`, không ghi `score_v31.json`, dashboard hiện `Chờ chấm` / `Thiếu bằng chứng`).
  3. `score` **fail-closed** khi tiến trình `shadowv2-scorer` lỗi (`rc != 0`), và **idempotent** khi chấm lại (`reused_existing_score=True`, SHA bất biến).
- **Lệnh thực thi mẫu (chỉ chạy khi Owner duyệt):**
  ```powershell
  # Ví dụ cho mỗi miền R ∈ {MN, MT, MB} ngày 2027-01-03:
  python -I -X utf8 docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_hermes_v3_va_mo_goc_20261231/van_hanh_hermes_v31_mot_o_live.py seal --date 2027-01-03 --region <R>
  python -I -X utf8 docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_hermes_v3_va_mo_goc_20261231/van_hanh_hermes_v31_mot_o_live.py freeze --date 2027-01-03 --region <R>
  python -I -X utf8 docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_hermes_v3_va_mo_goc_20261231/van_hanh_hermes_v31_mot_o_live.py score --date 2027-01-03 --region <R>
  python -I -X utf8 docs/phien_20261223/thi_nghiem_ung_vien_b_20261229/trien_khai_hermes_v3_va_mo_goc_20261231/van_hanh_hermes_v31_mot_o_live.py export-3-receipts --date 2027-01-03 --region <R>
  ```

---

## 4. Dự toán & trần chi phí API (`budget_ledger.json` trên `srv2277540`)

- **Số đo thực tế đã đối soát:**
  - `preflight 2026-12-31 MN` (`10` lượt gọi AI): **`$0,082472`**
  - `live 2027-01-01 MN` (`10` lượt gọi AI: `core_4` `$0,051113` + `benchmark_5` `$0,021475` + `opus_pc2` `$0,012157`): **`$0,084745`**
  - **Tổng đã chi đợt hiện tại:** **`$0,167217`** / `wave_cap_usd = $15,00` (còn dư **`$14,832783`**) · `daily_cap_usd = $1,50` · `inflight = 0` · `denied = 0`.
- **Dự toán cho `1` ngày `ONE-SHOT` đủ `3` miền (`MN + MT + MB`):**
  - **Ước tính kỳ vọng:** `3 × $0,085 ≈ $0,255` (`$0,24 – $0,30`).
  - **Trần phê duyệt đề xuất cho phiếu này:** **`$0,45` / ngày 3 miền** (dự phòng biên biến động token/retry; vẫn chỉ bằng `30%` `daily_cap_usd = $1,50` và `3%` `wave_cap_usd = $15,00`).

---

## 5. Phiếu kiểm an toàn 6 mục (`PRJ-INSTALL-CHECKLIST-001`)

| # | Mục | Nội dung khóa |
|---|---|---|
| 1 | **Quyền** | `vietnix` chỉ đọc RO (`mode=ro`, `PRAGMA query_only=ON`); `shadowv2-gen` chỉ ghi `gen_out/` + `budget_ledger.json`; `shadowv2-scorer` chỉ ghi `scorer_only/` + `score_out/`; dashboard chỉ đọc, ẩn số trước giờ chấm, yêu cầu đăng nhập `scrypt`. **`0` thay đổi `FINAL A`.** |
| 2 | **Giờ cấm (QD-086 C7)** | Không cài/sửa mã hoặc restart dịch vụ trong `05:00–06:30`, `15:00–18:45` VN và phút `:04–:06`. Các lệnh `seal/freeze/score` là **chạy dữ liệu read-only sang VPS cô lập**, không sửa/restart `vietnix`. Mọi vá code (nếu có) chỉ làm **sau `18:45`**. |
| 3 | **Phép kiểm riêng** | Trước giờ `seal` `MN` `15:36`: chạy `status --date 2027-01-03` (`rc=0`), xác nhận `sha16_lf` relay == `d913d215168101e3`, `inflight=0`, `ml_artifacts=28` (`d1881cb3bd2da431`), và `18/18` E2E sandbox PASS. |
| 4 | **Điểm dừng** | Dừng ngay các bước kế tiếp (không chạy bù, không tăng trần) nếu: (a) `seal` `rc != 0` hoặc `sealed_before_cutoff != True` hoặc `ml_overall_status != OK_ALL_4_REAL_ARTIFACTS`; (b) `budget_ledger.json` phát sinh `inflight > 0` kẹt hoặc chi ngày > **`$0,45`**; (c) `freeze` sau `draw_start_vn`; (d) `score` `rc == 1` (lỗi scorer — giữ nguyên biên nhận, điều tra sau xổ); (e) `score` `rc == 30` (`CHO_KET_QUA` — chờ đủ đài, **tối đa chạy lại 1 lần** sau `10–20` phút, **không chấm non**); (f) nghi lộ bí mật/IP. |
| 5 | **Quay lui / Gỡ về** | **`0` sửa code hay DB `vietnix`** nên không cần khôi phục `FINAL`. **`0` bật lịch lặp** ⇒ hủy lịch `ONE-SHOT` chưa nổ bằng `manage_task kill <task_id>` trong `< 5` giây. Các biên nhận `gen_out/` / `benchmarks/` / `score_out/` đã ghi là `write-once` — **KHÔNG xóa/sửa**; nếu kỳ lỗi thì giữ nguyên làm bằng chứng và gắn nhãn loại khỏi mẫu thống kê. |
| 6 | **Kiểm sau chạy** | Sau `18:55` VN: (a) chạy `export-3-receipts` cho từng miền `MN / MT / MB` (`all_3_steps_present=True`); (b) đối soát `SETTLE` trong `budget_ledger.json` khớp từng cent với `cell_actual_cost_usd` cả 3 ô; (c) kiểm `relay_v31_run_log.jsonl` đủ `exit_code`, `0` chạy đúp; (d) kiểm dashboard chỉ đọc khớp 1-1 (`BT` / `ST≥1` kèm đúng mẫu số `n`). |

---

## 6. Điều cần Owner duyệt (rõ ràng, gọn)

- **Là gì:** Chạy tiến **1 ngày `ONE-SHOT` đủ `3` miền (`MN · MT · MB`)** cho Hermes v3.1 ngày **`2027-01-03`** (`9` tác vụ `MaxIterations=1`).
- **Hiện nay:** Mới có `1` kỳ live `MN` (`01/01`), `MT` và `MB` mới diễn tập E2E sandbox (`18/18` PASS, `$0` API).
- **Đổi gì:** Thêm `3` ô dữ liệu live độc lập trên VPS `srv2277540` (có `ST≥1` đủ điều kiện ở `MT`/`MB` để đo cặp đầy đủ cả `BT` lẫn `ST`). **Không** bật lịch lặp, **không** đụng `FINAL`, **không** tắt `B-WAVE1`/`Pilot`.
- **Rủi ro:** Chi tối đa ~`$0,26–$0,30` (trần `$0,45`); `gpt-oss-120b` có thể ra `MALFORMED_NO_JSON` (đã cô lập khỏi `core_4`); `srv2277540` hết hạn `15/01/2027`.
- **Khuyên gì:** **DUYỆT** chạy `ONE-SHOT` `2027-01-03` cả `3` miền với trần `$0,45`, giữ nguyên `0` lịch lặp cho tới khi nghiệm thu xong cả 3 biên nhận `MN / MT / MB`.
- **Dòng trả lời gọn:** `Duyệt ONE-SHOT Hermes v3.1 3 miền 2027-01-03 trần $0.45` *(hoặc nêu ngày/miền khác nếu anh muốn)*.
