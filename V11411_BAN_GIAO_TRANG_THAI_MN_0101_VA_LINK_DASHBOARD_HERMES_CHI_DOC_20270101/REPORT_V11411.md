# V11411 (`QD-111`) — Bàn giao trạng thái `3` biên nhận kỳ `MN 01/01` & Link Dashboard chỉ đọc `HTTPS` trên VPS Hermes (`https://srv2277540.hstgr.cloud/`)

> **Thời điểm:** `2027-01-01 00:32 VN` · **Chi phí API trả phí:** `\$0,00` · **Biên giới:** `Vietnix Final A` bất biến (`0` sửa `web/`, `0` ghi đĩa, `0` restart) · `srv2277540` giữ nguyên **`gen_out=0`, `crontab=0`, `0` lịch lặp**, `/opt/shadow-v2/` nguyên vẹn (`2.614` tệp / `82` JSON / `9` biên nhận `SV2-WAVE1`) · `4/4` khóa `B-WAVE1` nguyên vẹn · `0` `git push` kho mã nội bộ.
> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**

---

## 1. Tóm tắt — Hai thứ bàn giao riêng theo chỉ thị

### 1.1. Trạng thái kỳ `MN` ngày `01/01/2027` (`export-3-receipts` đọc trực tiếp `RO` từ `srv2277540` lúc `00:30:14 VN`)
- **`gen_out_total_files = 0`** · `all_3_steps_present = false` · `backfill_performed = false`.
- **Chưa có kỳ live đã chạy** — lịch `ONE-SHOT` đặt trên `windows_dev` (`task-7251` / `task-7352` / `task-7471`), không dùng tiền kiểm hay `B-WAVE1`/`Pilot` trên Windows thay thế:

| Bước | Mốc VN | Trạng thái thật trên VPS Hermes | Đường dẫn biên nhận trên `srv2277540` |
|---|---|---|---|
| **1. Hermes đã khóa** | `15:36` (cutoff `15:45`) | **`Chưa chạy`** (`exists=false`) | `/var/lib/final-shadow-v3/gen_out/2027-01-01__MN__hermes_v31_receipt.json` |
| **2. Final A đã lưu** | `15:50` (trước xổ `16:15`) | **`Chưa chạy`** (`exists=false`) | `/var/lib/final-shadow-v3/scorer_only/benchmarks/2027-01-01__MN__final_v31.json` |
| **3. Đã chấm (`A ↔ Shadow`)** | `16:48` (sau xổ `16:45`) | **`Chưa chạy`** (`exists=false`) | `/var/lib/final-shadow-v3/score_out/2027-01-01__MN__score_v31.json` |

### 1.2. Link Dashboard chỉ đọc `HTTPS` trên VPS Hermes (đã mở thử thật từ ngoài VPS)
- **URL:** **`https://srv2277540.hstgr.cloud/`** *(đường dẫn phụ: **`https://srv2277540.hstgr.cloud/shadow`**)*
- **Trạng thái khi mở thử từ ngoài VPS lúc `00:31:03 VN` (`TLS verify=True`):** **«mở được trang, chưa có kỳ live đã chấm»**.
- **Quyền đăng nhập:** dùng đúng tên đăng nhập và mật khẩu sẵn có trong tệp `DANG_NHAP_HERMES.txt` trên Desktop của anh (máy chủ chỉ lưu `username_sha256` + băm `scrypt`, **`0` in/lưu mật khẩu thô**).
- **Tính năng đúng yêu cầu:** chọn ngày & kỳ (`MN/MT/MB`), `3` thẻ trạng thái (**`Hermes đã khóa` / `Final A đã lưu` / `Đã chấm`**), bảng **`Chỉ số | Final A | Final Shadow | Chênh lệch`** (`BT` và `ST≥1` kèm mẫu số hợp lệ; không hiện `0` giả hay `Thua` khi chưa có dữ liệu), giờ cập nhật (VN), nút **`Xem biên nhận`**, ẩn `100%` số dự đoán trước giờ chấm (`16:45/17:45/18:45 VN`), không lộ API key/log nội bộ. *(Patch `S-DASH v1.3` gắn vào WebApp `vietnix` vẫn giữ nguyên `NOT_DEPLOYED`.)*

---

## 2. Owner yêu cầu gì (nguyên văn)

- **`2027-01-01T00:22:07+07:00` (`QD-111` · `QD0101`, ghi đầy đủ tại `docs/SO_TUONG_TAC_OWNER.md`):**
  > *«Bàn giao hai thứ riêng: biên nhận live thật và một link dashboard chỉ đọc trên Hermes. 1. Trả trạng thái kỳ MN trước: đưa đủ ba biên nhận hoặc ghi rõ bước nào thiếu. Không dùng lịch hẹn, tiền kiểm hay kết quả `B-WAVE1`/`Pilot` trên Windows thay cho live Hermes. 2. Dùng lại `S-DASH v1.3` nếu phù hợp, làm một trang đơn giản: chọn ngày/kỳ, hiển thị ba trạng thái Hermes đã khóa / Final A đã lưu / Đã chấm; bên dưới là bảng Chỉ số | Final A | Final Shadow | Chênh lệch, gồm BT và ST≥1 kèm mẫu số. Có giờ cập nhật và nút Xem biên nhận. Chưa có dữ liệu thì ghi Chưa chạy, Chờ chấm hoặc Thiếu bằng chứng, không hiển thị thành 0 hay Thua. Chỉ hiển thị kết quả sau giờ xổ; không lộ số trước giờ xổ, API key hay log nội bộ. 3. Chỉ báo “đã có link” khi đã mở thử URL từ ngoài VPS bằng đúng quyền xem của anh. Nếu dashboard lên trước dữ liệu, báo rõ “mở được trang, chưa có kỳ live đã chấm”. Không cần chờ lô prompt \$3 để dựng trang; không sửa Final A trên Vietnix và không tự bật lịch lặp.»*

---

## 3. Đào bới / phát hiện & Ba lớp nguồn `§62` (`A60`)

- **`OWNER_SAID`:** `QD-111` (`2027-01-01T00:22:07+07:00`, mục 2).
- **`CODE_DID`:** triển khai `may_chu_bang_chi_doc_hermes_v31.py` (`SHA-256: 5b836985427fc3e0ea3a7b51705efc61208bb3a408d8634986898e94c87dae7e`) dưới `shadowv2-scorer` (`127.0.0.1:9121`, `ReadOnlyPaths=/`, `ProtectSystem=strict`), kích hoạt `Caddy` HTTPS `443` (chứng chỉ Let's Encrypt có sẵn, hạn `2027-03-15`), `0` sửa `web/` trên `vietnix`, `0` lịch lặp trên `srv2277540`, `gen_out=0`, `0` `git push` kho mã nội bộ.
- **`DOC_SAID`:** lập Phiếu cài `6` mục (`PRJ-INSTALL-CHECKLIST-001`) trước khi cài; cập nhật `Mục 7.A` (`26/26`, `0` đóng) tách rõ `HERMES_DASH` (`NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY`, `D0=01/01`) khỏi `VIETNIX_V1_3` (`NOT_DEPLOYED`).
- **Phát hiện khi rà hạ tầng Hermes trước khi cài:** `caddy` `2.6.2` và chứng chỉ TLS Let's Encrypt cho `srv2277540.hstgr.cloud` (hạn `2027-03-15`) cùng tệp `DANG_NHAP_HERMES.txt` trên Desktop của anh **đã có sẵn từ `HM-07` (`15/12/2026`)**, cổng `80/443` đã mở UFW, dịch vụ `hermes-gateway`/`lottery` cũ đều đã tắt → chỉ cần dựng dịch vụ chỉ đọc riêng trên `127.0.0.1:9121` và trỏ `Caddyfile` vào đó.

---

## 4. Hướng xử lý và vì sao

- Dùng **Python `3.12` stdlib thuần** (không cài thêm gói nào vào venv ML đã khóa SHA của `Hermes v3.1`).
- **Cổng chặn lộ số ở tầng máy chủ (`Server-Side Anti-Leak Gate`):** khi `now_vn < D + score_from_vn` (`MN 16:45`, `MT 17:45`, `MB 18:45`), mọi trường số dự đoán bị cắt sạch ở server (`[ẨN TRƯỚC GIỜ XỔ]`), kể cả khi người dùng mở nút `Xem biên nhận`.
- **Loại trừ tuyệt đối tiền kiểm:** chỉ chấp nhận biên nhận có `cell_label == "LIVE_ELIGIBLE"` (tuyệt đối không đọc `preflight_out/`, không trộn `B-WAVE1`/`Pilot` hay `SV2-WAVE1` cũ).

---

## 5. Đã làm gì

1. Xuất trực tiếp `RO` trạng thái `3` biên nhận kỳ `MN 2027-01-01` ([trang_thai_3_bien_nhan_mn_20270101.json](evidence/trang_thai_3_bien_nhan_mn_20270101.json)).
2. Viết Phiếu cài `6` mục (`PRJ-INSTALL-CHECKLIST-001`) trước khi cài.
3. Dựng `may_chu_bang_chi_doc_hermes_v31.py` và chạy `5/5` bài kiểm đơn vị `RM-15` (`PASS`): chưa chạy (no `0`/no `Thua`), ẩn số trước giờ xổ (`0` lộ số/`prompt`), `MN` khóa `1` số (`ST≥1` ghi `không tính thua`), HTTP auth `401/401/200/200`, và loại trừ tiền kiểm `PREFLIGHT_NOT_LIVE_CELL`.
4. Sao lưu `/etc/caddy/Caddyfile` → `/etc/caddy/Caddyfile.bak_pre_v11411_20270101`, cài dịch vụ `final-shadow-v3-dash.service` (`active`) + `caddy.service` (`active`), giữ nguyên `hermes-gateway`/`lottery` cũ ở trạng thái tắt.
5. Chạy `6/6` phép kiểm `HTTPS` trực tiếp từ ngoài VPS (`windows_dev`) bằng đúng tài khoản của anh ([ket_qua_kiem_ngoai_vps_bang_hermes_v31_20270101.json](evidence/ket_qua_kiem_ngoai_vps_bang_hermes_v31_20270101.json)).

---

## 6. Cổng kiểm (`PRJ-INSTALL-CHECKLIST-001` & Kiểm ngoài VPS)

### 6.1. Phiếu cài `6` mục (đã lập trước khi cài)
1. **Quyền:** `shadowv2-scorer:shadowv2-scorer`, `ProtectSystem=strict`, `ProtectHome=true`, `PrivateTmp=true`, `NoNewPrivileges=true`, `ReadOnlyPaths=/`; chặn đọc `openrouter.env` (`BLOCKED`), `gen_out/`, `snapshots/`, `budget/`. Cookie `HttpOnly; Secure; SameSite=Strict`.
2. **Giờ cấm (`QD-086 C7`):** cài lúc `~00:30 VN` ngày `2027-01-01` (ngoài `05:00–06:30`, `15:00–18:45`, tránh phút `:04–:06`).
3. **Phép kiểm riêng (`RM-15`):** `5/5` đơn vị + `6/6` ngoài VPS bên dưới.
4. **Điểm dừng:** `caddy validate` lỗi, service không `active`, route trả `200` khi chưa đăng nhập, lộ số trước giờ chấm, hoặc đụng `gen_out/` / `/opt/shadow-v2/`.
5. **Gỡ về (`< 15 giây`):** `systemctl disable --now final-shadow-v3-dash.service caddy.service && cp /etc/caddy/Caddyfile.bak_pre_v11411_20270101 /etc/caddy/Caddyfile && rm -f /etc/systemd/system/final-shadow-v3-dash.service && systemctl daemon-reload`.
6. **Kiểm sau cài (từ ngoài VPS, `TLS verify=True`):**

| Phép kiểm ngoài VPS (`windows_dev → https://srv2277540.hstgr.cloud`) | Kết quả | Trạng thái |
|---|---|---|
| `1.` `GET /api/dashboard?date=2027-01-01&region=MN` không cookie | `HTTP 401` | **`PASS`** |
| `2.` `POST /api/login` sai mật khẩu | `HTTP 401` | **`PASS`** |
| `3.` `POST /api/login` đúng tài khoản Owner (đọc RAM `DANG_NHAP_HERMES.txt`) | `HTTP 200`, `HttpOnly; Secure; SameSite=Strict` | **`PASS`** |
| `4.` `GET /` và `GET /shadow` có cookie phiên | `HTTP 200`, đủ `10/10` nhãn yêu cầu | **`PASS`** |
| `5.` `GET /api/dashboard` & `/api/receipts` kỳ `2027-01-01 MN` | `HTTP 200`, `«Mở được trang, chưa có kỳ live đã chấm»`, `3/3` `Chưa chạy`, `0` số `0`/`Thua`, `sec_leaks=0` | **`PASS`** |
| `6.` Kết nối thẳng TCP ngoài VPS tới cổng `9121` | Bị chặn (`connect_ex_rc=10035`) | **`PASS`** |
| `7.` Trên `srv2277540` sau cài | `gen_out=0`, `crontab=0`, `repeating_timers=0`, `scorer_read_openrouter_env=BLOCKED`, `/opt/shadow-v2/` `2.614` tệp / `82` JSON / `9` biên nhận (`gen_out/receipts`) | **`PASS`** |

### 6.2. Phản biện mù độc lập (`2` lượt)
- **Pass 1 (`PASS_WITH_NOTES`):** `C1/C2/C4/C6 PASS`; nhắc hoàn tất ghi thật tệp phản biện trước Pass 2 và đồng bộ tên khóa `*_hex` trong phiếu cài (đã xử lý cả hai).
- **Pass 2:** **đã xác nhận `PASS` (`6/6`, `hard_data_contradictions=[]`)** — kết quả lưu tại [ket_qua_phan_bien_doc_lap_v11411_20270101.json](evidence/ket_qua_phan_bien_doc_lap_v11411_20270101.json).

---

## 7. Vướng vấp

- Ở lần chạy đầu của script kiểm sau cài, phép đếm phụ `shadow_v2_receipts_intact` quét nhầm `/var/lib/shadow-v2/gen_out/*.json` (trả `0`); kiểm `RO` trực tiếp xác nhận đủ `9/9` biên nhận nằm ở `/var/lib/shadow-v2/gen_out/receipts/` (`82` tệp JSON nguyên vẹn) — đã ghi rõ đường dẫn thật trong JSON bằng chứng.
- Kỳ `MN 01/01` vẫn chưa tới giờ chạy (`15:36 / 15:50 / 16:48 VN`), nên trang hiện báo trung thực *«Mở được trang, chưa có kỳ live đã chấm»*.
- Lô `\$3,00` `B0/B2/B4` vẫn `BLOCKED_PREFLIGHT` (`401/404`), `Retrain 03/01` vẫn `hold_flag=False`, `12` báo cáo cũ thiếu `V11386–V11399` (`FU-551`).

---

## 8. Gỡ về

- **`Vietnix Final A`:** `0` thay đổi.
- **`srv2277540`:** lệnh gỡ `1` dòng ở Mục `6.1 (5)` khôi phục nguyên trạng `Caddyfile.bak_pre_v11411_20270101` trong `< 15 giây`, không ảnh hưởng `Final Shadow v3.1` hay `/opt/shadow-v2/`.

---

## 9. Theo dõi tiếp — Bảng lũy kế `26/26` mã (`Mục 7.A` · `0` đóng)

- **`FINAL` (`15` mã):** `F-KEY` (`THEO_DÕI_7_NGÀY`, chờ `D+7=02/01`) · `F-493` (`QUÁ_HẠN 19/12`, `LINUX_LAB_PROVEN`, `NOT_DEPLOYED`) · `F-539a` (`THEO_DÕI_7_NGÀY`, `D+3=31/12` ĐẠT, chờ `D+7=04/01`) · `F-539b` (`ĐÃ_PHÁT_HIỆN`) · `F-539c` (`ĐÃ_PHÁT_HIỆN`) · `F-BT` (`THEO_DÕI_7_NGÀY`, chờ `D+3=01/01`, `D+7=05/01`) · `F-LOCK-MN` (`CO_CHU_DICH_V10781_E5`) · `F-PROMPT` (`V2_1B_OPUS 8/82`; lô `\$3,00` `BLOCKED_PREFLIGHT`, không chặn Hermes, nhãn `THỬ_PROMPT_TRÊN_MODEL_THAY_THẾ` nếu đổi Gemini) · `F-ML` (`HOLD_SWITCH_TO_B_PAUSE_ONLY_0301`, `hold_flag=False 4/4`, bản rebase `NOT_DEPLOYED`, `PRJ-RETRACTION-001 0/N_obs`, giữ tắt miền `D`) · `F-TOTAL` (`B-WAVE1 9/45`, `PP-1 V4 HOLD`, giữ tắt `MT`, `CAP50_FULL OFF`) · `F-545` (`QUÁ_HẠN 24/12`) · `F-546/547` (`FU-546 QUÁ_HẠN 26/12`, `FU-547` `QUÁ_HẠN 31/12`) · `F-496` (`QUÁ_HẠN 24/12 & 28/12`) · `F-GON` (`0` xóa) · `F-QT` (`V11411`, `QD-111` đồng bộ; **`FU-551` `QUÁ_HẠN 26/12`** — `12` báo cáo cũ `V11386–V11399` + push kho mã riêng; `FU-550` `QUÁ_HẠN 31/12`).
- **`SHADOW` (`11` mã):** `S-HT` (`ĐÃ_TRIỂN_KHAI_MÔI_TRƯỜNG_V3_1`, **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**) · `S-KEY` (`10/10 HTTP 200`, `\$0,082472`) · `S-PROMPT` (`LƯU_TRỮ_V2_2`) · `S-ML` (`12/12` ML parity `0,0`/`6,0e-8`) · `S-LIVE` (`ĐÃ_ĐẶT_LỊCH_1_Ô_2027-01-01_MN (CHƯA_CHẠY, gen_out=0)`, `relay_hermes_v31/1.2`, `0` lịch lặp) · `S-DEV` (`10/10` lịch sạch `windows_dev`: `task-7251/7352/7471` + `7` daemon) · `S-TOTALVAR` (`CAP50_FULL OFF`) · **`S-DASH` (`HERMES_DASH`: `NGHIỆM_THU_BAN_ĐẦU / THEO_DÕI_7_NGÀY`, `D0=01/01`, `https://srv2277540.hstgr.cloud/`, chờ `D+7=08/01`; `VIETNIX_V1_3`: `NOT_DEPLOYED`)** · `S-HIST` (`TÁCH_2_GÓI`) · `S-EVAL1` (`B-WAVE1 9/45`, `Pilot 8/82`, `Hermes v3.1` `gen_out=0` chờ `2027-01-01 MN`) · `S1-REF` (`BLOCKED`).

TanPhatAI cần làm: kiểm độc lập `3` hiện vật JSON trong `evidence/` (trạng thái `3` biên nhận kỳ `MN 01/01` = `Chưa chạy` / `gen_out=0`; kết quả kiểm ngoài VPS `https://srv2277540.hstgr.cloud/` `6/6 PASS` + cô lập `shadowv2-scorer` chặn đọc `openrouter.env` + `9/9` biên nhận `SV2-WAVE1` nguyên vẹn; kết quả phản biện mù `2` lượt), xác nhận `26/26` mã (`0` đóng), và kiểm đối soát `3` biên nhận thật sau `2027-01-01 16:48 VN`.
