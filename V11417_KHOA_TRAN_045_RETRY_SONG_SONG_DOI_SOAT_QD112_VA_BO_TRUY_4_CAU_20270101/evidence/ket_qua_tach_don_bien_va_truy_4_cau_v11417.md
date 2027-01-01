# Tổng hợp `V11417` — Trước/Sau 3 lỗi, tách đơn biến Phúc vs Hermes & báo cáo 4 câu (`2027-01-01`)

- **Thời điểm tạo (VN):** `2027-01-01T21:28:28+07:00` · **Chi phí API mới:** **`$0,00`** · **Sửa runner giữa đợt:** **`0`**

## 1. Phần A — Trước → Sau 3 lỗi bản sao (Mục 4 Chỉ thị)

| # | Lỗi | Trước | Sau (bản sao) | Đã áp live giữa đợt? |
|---:|---|---|---|---|
| 1 | `B0` sai kiểu `nv_v` | `MN 01/01`: `['13', '94']` vs A `['16', '13']`, `11/12` khớp | `['16','13']` khớp `100%` A khi truyền `list[str]` | Không (chờ sau `12/01`) |
| 2 | `LIMIT 70` chéo miền | `V0` lệch Bến Tre T3 `7/7` (`max=0.153`), lệch `ADD/DROP MN` `7/7/7/7` | `V2` (`58bc14655db3091b`): **`0/7` (`0.0`)** mọi phép thử, `git apply --check rc=0` | Không (chờ duyệt sau `03/01`) |
| 3 | Log `Pilot` thiếu `exit_code` | `21/21` dòng thiếu `exit_code` | `patch_pilot_v2_1c`: **`4/4 PASS`**, `0` bịa số `0` | Không (chờ sau `11/01`) |

## 2. Phần B — Tách đóng góp đơn biến `Phúc` vs `Hermes` trên `HIST_435` (so với `Final A`)

> n live nho (11 o B-WAVE1 hop le + 1 cach ly, 1 o Hermes MN 01/01) => CHUA_DUOC_PHEP_KET_LUAN thang/thua live.

| Nhánh | Nguồn | Mô tả | `HIST_435` BT (`A→C`, cứu/mất/ròng) | `HIST_435` `MT+MB` đủ khóa ST (`n`, `A→C`, cứu/mất/ròng) | `MN` BT (`n`, `A→C`, ròng) |
|---|---|---|---|---|---|
| `A+H1_EQ_VOTE` | `HERMES_DON_BIEN` | Trọng số đều các nguồn đủ chuẩn | 153→160 (+27/-20/+7) | n=111, 60→62 (+5/-3/+2) | n=145, 62→65 (+3) |
| `A+H2_CAP40_PURE` | `HERMES_DON_BIEN` | Trần họ cây 40% thuần trên nền A | 153→159 (+18/-12/+6) | n=111, 60→61 (+4/-3/+1) | n=145, 62→66 (+4) |
| `A+P1_FPC_2SO` | `NGUON_PHUC_DON_BIEN` | Sửa cộng đúp cặp trùng (F-PROMPT-C) | 153→153 (+0/-0/+0) | n=111, 60→60 (+0/-0/+0) | n=145, 62→62 (+0) |
| `A+P2_W120_DOW_TOP2` | `NGUON_PHUC_DON_BIEN` | W120 theo thứ Top-2 | 153→153 (+2/-2/+0) | n=111, 60→60 (+1/-1/+0) | n=145, 62→63 (+1) |
| `A+P3_ANTI_REPEAT_2LOSS` | `NGUON_PHUC_DON_BIEN` | Chống lặp sau 2 thua | 153→152 (+0/-1/-1) | n=111, 60→60 (+0/-0/+0) | n=145, 62→61 (-1) |
| `A+P4_CUNG_DAI_90_SLOT2` | `NGUON_PHUC_DON_BIEN` | Cùng đài 90d thay #2 | 153→153 (+0/-0/+0) | n=111, 60→59 (+12/-13/-1) | n=145, 62→62 (+0) |
| `A+P4b_CUNG_DAI_90_TB5` | `NGUON_PHUC_DON_BIEN` | Cùng đài 90d TB5 | 153→153 (+0/-0/+0) | n=111, 60→62 (+12/-10/+2) | n=145, 62→62 (+0) |
| `A_PRE_V10640` | `DOI_CHUNG_PHU` | Bỏ ghi đè V10640 | 153→150 (+4/-7/-3) | n=111, 60→60 (+0/-0/+0) | n=145, 62→59 (-3) |
| `COMBINED` | `BAN_GHEP` | Bản ghép nhiều thành phần (xét sau khi đo từng phần) | 153→159 (+18/-12/+6) | n=111, 60→66 (+12/-6/+6) | n=145, 62→66 (+4) |
| `REF_B3_CNT_S1_PAIR` | `NGUON_PHUC_DON_BIEN` | Cặp B3_CNT_S1 đầy đủ (không khóa #1=A) | 153→164 (+60/-49/+11) | n=111, 60→65 (+19/-14/+5) | n=145, 62→64 (+2) |
| `SLOT2_CAP50` | `HERMES_DON_BIEN` | Khóa #1=A, thay #2 bằng CAP50 | 153→153 (+0/-0/+0) | n=111, 60→62 (+2/-0/+2) | n=145, 62→62 (+0) |
| `SLOT2_CNT_S1` | `NGUON_PHUC_DON_BIEN` | Khóa #1=A, thay #2 bằng CNT_S1 (B3) | 153→153 (+0/-0/+0) | n=111, 60→69 (+15/-6/+9) | n=145, 62→62 (+0) |
| `SLOT2_EXP3_MULTI_ML` | `THAM_KHAO_CAP` | Khóa #1=A, thay #2 bằng EXP3 đa ML | 153→153 (+0/-0/+0) | n=111, 60→59 (+0/-1/-1) | n=145, 62→62 (+0) |
| `SLOT2_PHUC_2FAM` | `NGUON_PHUC_DON_BIEN` | Khóa #1=A, thay #2 bằng Phúc 2 họ | 153→153 (+0/-0/+0) | n=111, 60→63 (+6/-3/+3) | n=145, 62→62 (+0) |

## 3. Phần C — Báo cáo 4 câu (`2027-01-01`)

### Câu 1 — Ba miền đã chạy gì?
- MN: Hermes v3.1 ĐỦ 3/3 biên nhận (cost=$0.084745); B-WAVE1=CÓ
- MT: Hermes v3.1 CHƯA_CHẠY_LIVE (đã đặt lịch 03/01); B-WAVE1=CÓ
- MB: Hermes v3.1 CHƯA_CHẠY_LIVE (đã đặt lịch 03/01); B-WAVE1=CÓ

### Câu 2 — Ai thắng, ai thua?

| Miền | Nguồn | `Final A` | `Hermes H0` | `BT` | `ST` đủ khóa | Ghi chú |
|---|---|---|---|---|---|---|
| `MN` | `HERMES_V31_LIVE` | `['16', '13']` | `['52', '13']` | FINAL_A_THẮNG (A=1 vs H=0) | `False` | KHONG_TINH_DO_THIEU_KHOA_2_SO_TRUOC_CUTOFF |
| `MT` | `B_WAVE1_ONLY_NO_HERMES_LIVE` | `['78', '44']` | `None` | CHƯA_CHẠY_HERMES (không tính thua) | `True` | B-WAVE1 B3_CNT_S1 vs A: ST 0->0 (+0/-0) |
| `MB` | `B_WAVE1_ONLY_NO_HERMES_LIVE` | `['19', '34']` | `None` | CHƯA_CHẠY_HERMES (không tính thua) | `True` | B-WAVE1 B3_CNT_S1 vs A: ST 0->1 (+1/-0) |

### Câu 3 — Vì sao? (truy gốc cả ca cứu và ca mất)

- **`MN` (`HERMES_VS_FINAL_A_BT_DIFF`):** `Final A=['16', '13'] vs Hermes H0=['52', '13']` — Số trúng '16' bị đẩy xuống điểm 1.75 (ngoài top 2 Hermes H0: 52=5.25, 13=2.75); B-WAVE1 MN bị cách ly do lỗi kiểu nv_v bỏ qua V10640.
- **`MT` (`PAIR_DIFF_NO_SCORE_DELTA`):** `Final A=['78', '44'] vs B3_CNT_S1=['78', '01']` — {'B0': 'KHOP_100_A_LIVE', 'A_FIX': 'TRUNG_A_LIVE', 'B1': 'TRUNG_A_LIVE', 'B2': 'TRUNG_A_LIVE', 'B2_FIX': 'TRUNG_A_LIVE', 'B3': 'ST: 44->01 [lstm(top1:0.0593)]'}
- **`MB` (`B_WAVE1_B3_SAVED_ST`):** `Final A=['19', '34'] vs B3_CNT_S1=['19', '79']` — {'B0': 'KHOP_100_A_LIVE', 'A_FIX': 'TRUNG_A_LIVE', 'B1': 'TRUNG_A_LIVE', 'B2': 'TRUNG_A_LIVE', 'B2_FIX': 'TRUNG_A_LIVE', 'B3': 'ST: 34->79 [gpt-oss-120b(top1:0.0483), lstm(top1:0.0538)]'}

### Câu 4 — Đã sửa gì và chạy lại tốt hơn chưa?

Đã chuẩn bị sẵn 3 bản vá trên bản sao (B0 nv_v, V2 LIMIT 0/7 lệch, Pilot exit_code 4/4 RM-15) và khóa cứng trần $0,45 nguyên tử trên [vps-shadow-hermes] (8/8 RM-15 PASS); chưa đổi công thức Final A hay runner giữa đợt nên CHƯA kết luận cải thiện độ chính xác live (RM-04).
