# Bảng đo thống nhất & Đủ 4 điều kiện bàn giao — `V11415` (`2027-01-01`)

> **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
> **Chi phí API mới:** `$0,00` · **Sửa live / `web/` / DB / biên nhận cũ:** `0` · **Tách cứng partition** (`HIST_435`, `LIVE_HERMES_V31`, `LIVE_B_WAVE1`, `LIVE_PILOT_V21B`, `ARCHIVE_SV2_WAVE1`; `HIST_437` chỉ dùng giải trình `7/3` vs `6/3`).

## 1. Đối chiếu đủ `4` điều kiện bàn giao (§4)

| Điều kiện | Trạng thái | Bằng chứng chính |
|---|---|---|
| **1. Bản vá & test hồi quy** | **ĐẠT** | 2 diff `git apply --check rc=0`; Mũi A `8/8` RM-15 (`435/435`, `437/437`); Mũi E `18/18` E2E `/var/tmp` |
| **2. Bảng đo đủ MN/MT/MB** | **ĐẠT (riêng các phép đo đòi API mới ghi rõ CHƯA_ĐO_ĐƯỢC_0_API)** | `bang_do_thong_nhat_v11415.csv` (`6186` dòng tách partition); 5 mũi `A..E` đầy đủ |
| **3. Truy nguyên thắng/thua (cứu & mất)** | **ĐẠT** | 5 chặng Hermes MN `01/01`, 11 ô `B-WAVE1`, giải trình đúng `2026-08-09 MN` (`7/3` vs `6/3`), `18` MT `29/12`, `16` MN `01/01` |
| **4. Phán quyết từng nhánh & điểm chặn** | **ĐẠT** | Đủ `16` nhánh ở bảng §3 dưới đây + `7` mục chặn ghi rõ người xử lý |

## 2. Phân bố `bang_do_thong_nhat_v11415.csv` (tách cứng partition)

| Partition | Số dòng | Ghi chú |
|---|---:|---|
| `HIST_435` | `6090` | Không gộp chéo với partition khác |
| `LIVE_HERMES_V31` | `1` | Không gộp chéo với partition khác |
| `LIVE_B_WAVE1` | `72` | Không gộp chéo với partition khác |
| `LIVE_PILOT_V21B` | `14` | Không gộp chéo với partition khác |
| `ARCHIVE_SV2_WAVE1` | `9` | Không gộp chéo với partition khác |

## 3. Bảng phán quyết từng nhánh (tập `HIST_435` tách `W_SELECT=276` vs `W_HOLDOUT=159` · tầng `REPORT_PROVEN`)

| Nhánh | Nhóm | `ALL_435` BT (cứu/mất) | `ALL_435` ST (cứu/mất, `p`) | `W_HOLDOUT` ST (cứu/mất, `p`) | `LOCK_ST 111` | Phán quyết |
|---|---|---|---|---|---|---|
| **`A0 (Final A tái lập sạch)`** | Mốc đối chứng | 153/435 (+0/−0) | 248/435 (+0/−0, p=1.0) | 86/159 (+0/−0, p=1.0) | 60/111 | **`GIỮ_LÀM_MỐC`** |
| **`H0 (Hermes v3.1 nguyên bản)`** | Shadow độc lập | — | — | — | — | **`ĐO_TIẾP`** |
| **`A+P1_FPC_2SO (F-PROMPT-C khử cặp trùng)`** | A+P (Phúc) | 153/435 (+0/−0) | 248/435 (+0/−0, p=1.0) | 86/159 (+0/−0, p=1.0) | 60/111 | **`ĐO_TIẾP`** |
| **`A+P2_W120_DOW_TOP2 (W120 cùng thứ)`** | A+P (Phúc) | 153/435 (+2/−2) | 247/435 (+1/−2, p=1.0) | 86/159 (+0/−0, p=1.0) | 60/111 | **`BỎ`** |
| **`A+P3_ANTI_REPEAT_2LOSS (Phúc)`** | A+P (Phúc) | 152/435 (+0/−1) | 248/435 (+0/−0, p=1.0) | 86/159 (+0/−0, p=1.0) | 60/111 | **`BỎ`** |
| **`A+P4_CUNG_DAI_90_SLOT2 (và P4b)`** | A+P (Phúc) | 153/435 (+0/−0) | 250/435 (+57/−55, p=0.9248) | 90/159 (+19/−15, p=0.6076) | 59/111 | **`BỎ`** |
| **`A+H1_EQ_VOTE (bầu đơn vị 1.0/0.75)`** | A+H (Hermes) | 160/435 (+27/−20) | 252/435 (+28/−24, p=0.6778) | 95/159 (+15/−6, p=0.0784) | 62/111 | **`ĐO_TIẾP`** |
| **`A+H2_CAP40_PURE (trần ML_TREE_META 40%)`** | A+H (Hermes) | 159/435 (+18/−12) | 251/435 (+20/−17, p=0.7428) | 87/159 (+10/−9, p=1.0) | 61/111 | **`ĐO_TIẾP`** |
| **`A+H3_PROMPT_CAND_LIST_SWAP (thay Top-30 prompt)`** | A+H (Hermes) | — | — | — | — | **`ĐỀ_XUẤT_ĐƯA_VÀO_CHẠY_TIẾN`** |
| **`SLOT2_EXP3_MULTI_ML (giữ #1, #2 đồng thuận ML)`** | Cứu số thứ hai | 153/435 (+0/−0) | 251/435 (+6/−3, p=0.5078) | 87/159 (+1/−0, p=1.0) | 59/111 | **`ĐO_TIẾP`** |
| **`SLOT2_CNT_S1 (giữ #1 A0, #2 từ combo-no-token)`** | Cứu số thứ hai | 153/435 (+0/−0) | 272/435 (+46/−22, p=0.0049) | 98/159 (+18/−6, p=0.0227) | 69/111 | **`ĐỀ_XUẤT_ĐƯA_VÀO_CHẠY_TIẾN`** |
| **`REF_B3_CNT_S1_PAIR (đổi cả cặp theo CNT)`** | Đối chiếu B3 | 164/435 (+60/−49) | 262/435 (+60/−46, p=0.2065) | 92/159 (+21/−15, p=0.405) | 65/111 | **`ĐO_TIẾP`** |
| **`SLOT2_PHUC_2FAM (#2 >= 2 họ độc lập)`** | Cứu số thứ hai | 153/435 (+0/−0) | 242/435 (+20/−26, p=0.4614) | 89/159 (+9/−6, p=0.6072) | 63/111 | **`BỎ`** |
| **`SLOT2_CAP50 (trần ML_TREE_META 50% cho #2)`** | Cứu số thứ hai | 153/435 (+0/−0) | 254/435 (+12/−6, p=0.2379) | 88/159 (+6/−4, p=0.7539) | 62/111 | **`ĐO_TIẾP`** |
| **`COMBINED (A+H2_CAP40_PURE + SLOT2_CNT_S1)`** | Nhánh kết hợp | 159/435 (+18/−12) | 271/435 (+45/−22, p=0.0067) | 99/159 (+19/−6, p=0.0146) | 66/111 | **`ĐỀ_XUẤT_ĐƯA_VÀO_CHẠY_TIẾN`** |
| **`EXP_1 & EXP_2 (từ V11414 — không đưa lại)`** | Đã loại ở V11414 | — | — | — | — | **`BỎ`** |

### Chi tiết `SLOT2_CNT_S1` theo miền × cửa sổ (`HIST_435`, giữ cứng `#1` của `A0`)

| Miền | `ALL_435` ST (`cứu/mất/ròng`) | `W_SELECT` ST (`cứu/mất/ròng`) | `W_HOLDOUT` ST (`cứu/mất/ròng`) |
|---|---|---|---|
| **MN** | `+10/−8` (**+2**) | `+8/−5` (+3) | `+2/−3` (**-1**) |
| **MT** | `+15/−5` (**+10**) | `+8/−2` (+6) | `+7/−3` (**+4**) |
| **MB** | `+21/−9` (**+12**) | `+12/−9` (+3) | `+9/−0` (**+9**) |

> **Lưu ý `RM-03 / RM-12 / RM-21`:** Mọi chỉ số trên `HIST_435` đang ở tầng **`REPORT_PROVEN` (thăm dò lịch sử)**, chưa hiệu chỉnh đa phép thử trên `16` nhánh hay VIF cụm ngày. Trên `W_HOLDOUT` (`n=159`), `SLOT2_CNT_S1` **âm nhẹ ở `MN` (`+2/−3`, ròng `−1`)** và dương ở `MT` (`+7/−3`, ròng `+4`) & `MB` (`+9/−0`, ròng `+9`); `OFFICIAL_LOCK_ST=111` gồm `MT=35, MB=76, MN=0`. `SLOT2_CNT_S1` & `COMBINED` chỉ được đề xuất **đăng ký trước để đo tiến Shadow**, tuyệt đối không tự đổi `Final A` live.
> **4 đơn vị đếm tách biệt (`tuyen3 V11414`):** (1) số kỳ miền trúng · (2) số lượt đài trúng · (3) số đuôi trúng trong cặp (`0..2`) · (4) số vết giải (`36/41` đài chuẩn chỉ xổ `1` thứ/tuần ⇒ chưa tách được hiệu ứng đài khỏi hiệu ứng thứ).
> **Giải trình chênh lệch `7/3` vs `6/3`:** trên `HIST_437` (`V10640 OFF` `+6/−3` vs `ON` `+7/−3`) lệch đúng `1` ô **`2026-08-09 MN`**; chênh `HIST_437 ON +7/−3` vs `HIST_435 ON +6/−3` là ô **`2026-12-24 MB`** (sau mốc `23/12`).
> **Đính chính tên khóa Mũi B:** khóa JSON `f539c_mb_2020_01_01_id31` thật ra chứa bản ghi **`date='2026-01-01', id=31` MB Hà Nội** (`prize_count=26`, thiếu `DB`); ngày `2020-01-01` Bắc Ninh (`id=13461`) bình thường.

## 4. Điểm chặn còn lại & Ai xử lý

| Mục | Thiếu dữ liệu / quyền gì | Ai xử lý | Việc đã chạy ngay |
|---|---|---|---|
| **Phiếu v2.1 hoãn retrain Vietnix 03/01 02:00** | Quyền duyệt trực tiếp của Owner (đêm cài + 3 vai trò) | Owner Anh Tân | Mọi test sandbox A..E đã chạy xong |
| **Mở ONE-SHOT Hermes v3.1 (MN/MT/MB 03/01)** | Quyền Owner duyệt mở rộng phạm vi QD-111 | Owner Anh Tân | E2E 18/18 + phiếu 6 mục đã sẵn |
| **A/B prompt A+H3 (STAT_TOP30 vs ML_BACKEND_TOP30) & đăng ký SLOT2_CNT_S1** | Ngân sách API nhỏ cho A+H3 & mã QD đăng ký trước (QD-084/QD-085) | Owner Anh Tân | Công cụ thay danh sách N=30 & đo lịch sử 435 ô đã xong |
| **H0 đủ 9 AI & LLM đơn lẻ của Phúc trên 435 ô** | Dữ liệu phản hồi lịch sử của 9 AI/Phúc (đòi chi phí API lớn) | Không đề xuất chạy hồi cứu | Đã đo trọn phần xác định 0 API |
| **Tắt 12 lịch Windows cũ & sửa 21/21 log thiếu exit_code Pilot** | Quyền tắt 12 task cũ & chờ kết thúc wave 11/01–12/01 để vá runner | Owner Anh Tân / Agent Code | 0 chạy kép ngày 01/01; diff v1.2.5 & Pilot đã kiểm khô |
| **Kiểm chứng FU-501 G6 (cron tự nhiên 20:30/20:40 VN)** | Chưa đến giờ (hẹn task-8188 lúc 20:45 VN) | Agent Code (tự động thức dậy) | Giữ trạng thái CHƯA_ĐẾN_GIỜ |
| **Đo dao động tiến ML_CAND_0301 (6 kỳ 01–02/01)** | 3/6 kỳ ngày 02/01 (sau 18:45 VN) | Agent Code | Đã chạy K=3 thật trên mốc 12/25 & 12/28 ở srv2277540 |
