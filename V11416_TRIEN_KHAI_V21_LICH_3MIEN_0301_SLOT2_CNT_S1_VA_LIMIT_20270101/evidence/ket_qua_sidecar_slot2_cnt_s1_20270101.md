# Sidecar đo tiến `SLOT2_CNT_S1` — `TN_20270102_SLOT2_CNT_S1_MT_MB`

- **Owner duyệt:** `QD-112`
- **Mốc đo tiến chính thức:** `date >= 2027-01-02` (`FORWARD_REGISTERED`)
- **Nguồn:** Chỉ đọc (`RO`) `live_b/`; `0` ghi `web/`, `0` ghi `live_b/`, `0` trộn `Hermes v3.1` (`H0`).
- **Tạo lúc (VN):** `2027-01-01T20:21:46+07:00`
- **Quy tắc:** Giữ cứng #1 = Final A (bt); thay #2 bằng số 2 chữ số hợp lệ đầu tiên != bt của B3_CNT_S1 (combo-no-token); thiếu phiếu hợp lệ thì giữ nguyên #2 của A.

## 1. FORWARD_REGISTERED (date >= 2027-01-02 — mẫu đo tiến chính thức)

- Tổng số ô trong phân vùng: **0**

| Nhánh | Tổng ô | Đủ khóa `ST` chính thức | `ST` chính thức (A → SLOT2) | Cứu / Mất / Ròng (`ST` chính thức) | `ST_all` (A → SLOT2) | Cứu / Mất / Ròng (`ST_all`) | `BT` giữ == A |
|---|---:|---:|---|---|---|---:|---|
| (a) Chính `MT + MB` | 0 | 0 | 0 → 0 | +0 / -0 / +0 | 0 → 0 | +0 / -0 / +0 | 0/0 (N/A) |
| (b) Chẩn đoán `MN` riêng | 0 | 0 | 0 → 0 | +0 / -0 / +0 | 0 → 0 | +0 / -0 / +0 | 0/0 (N/A) |

- **(c) Cột đối chiếu `COMBINED` riêng:** có trong seal = `0`, thiếu = `0`, đã chấm = `0`, trúng `ST>=1` = `0`, ghi chú = `NO_CELLS_IN_PARTITION`.

## 2. RETRO_PRE_REGISTRATION (date < 2027-01-02 — tham khảo lịch sử, KHÔNG cộng vào đo tiến)

- Tổng số ô trong phân vùng: **12**

| Nhánh | Tổng ô | Đủ khóa `ST` chính thức | `ST` chính thức (A → SLOT2) | Cứu / Mất / Ròng (`ST` chính thức) | `ST_all` (A → SLOT2) | Cứu / Mất / Ròng (`ST_all`) | `BT` giữ == A |
|---|---:|---:|---|---|---|---:|---|
| (a) Chính `MT + MB` | 8 | 8 | 5 → 5 | +1 / -1 / +0 | 5 → 5 | +1 / -1 / +0 | 8/8 (100.0%) |
| (b) Chẩn đoán `MN` riêng | 4 | 0 | 0 → 0 | +0 / -0 / +0 | 2 → 2 | +0 / -0 / +0 | 4/4 (100.0%) |

- **(c) Cột đối chiếu `COMBINED` riêng:** có trong seal = `0`, thiếu = `12`, đã chấm = `0`, trúng `ST>=1` = `0`, ghi chú = `NOT_IN_LIVE_B_SEAL`.

| Ngày | Miền | Khóa ST | Cách ly | `A_LIVE` | `B3_CNT_S1` | `SLOT2_CNT_S1` | Nguồn `#2` | `A ST` | `SLOT2 ST` | Cứu/Mất | `COMBINED` |
|---|---|---|---|---|---|---|---|---:|---:|---|---|
| 2026-12-29 | MB | True | False | ['83', '10'] | ['33', '83'] | ['83', '33'] | B3_CNT_S1_FIRST_NE_BT | 0 | 0 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-29 | MN | False | False | ['81', '10'] | ['10', '81'] | ['81', '10'] | B3_CNT_S1_FIRST_NE_BT | 0 | 0 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-29 | MT | True | False | ['24', '18'] | ['24', '82'] | ['24', '82'] | B3_CNT_S1_FIRST_NE_BT | 1 | 0 | MẤT | NOT_IN_LIVE_B_SEAL |
| 2026-12-30 | MB | True | False | ['44', '91'] | ['44', '31'] | ['44', '31'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-30 | MN | False | False | ['75', '45'] | ['75', '45'] | ['75', '45'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-30 | MT | True | False | ['76', '38'] | ['76', '82'] | ['76', '82'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-31 | MB | True | False | ['80', '82'] | ['80', '86'] | ['80', '86'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-31 | MN | False | False | ['13', '23'] | ['13', '96'] | ['13', '96'] | B3_CNT_S1_FIRST_NE_BT | 0 | 0 | = | NOT_IN_LIVE_B_SEAL |
| 2026-12-31 | MT | True | False | ['45', '07'] | ['45', '07'] | ['45', '07'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2027-01-01 | MB | True | False | ['19', '34'] | ['19', '79'] | ['19', '79'] | B3_CNT_S1_FIRST_NE_BT | 0 | 1 | CỨU | NOT_IN_LIVE_B_SEAL |
| 2027-01-01 | MN | False | True | ['16', '13'] | ['13', '16'] | ['16', '13'] | B3_CNT_S1_FIRST_NE_BT | 1 | 1 | = | NOT_IN_LIVE_B_SEAL |
| 2027-01-01 | MT | True | False | ['78', '44'] | ['78', '01'] | ['78', '01'] | B3_CNT_S1_FIRST_NE_BT | 0 | 0 | = | NOT_IN_LIVE_B_SEAL |

## Lưu ý diễn giải
- Chưa được phép kết luận thắng/thua trên mẫu đo tiến khi `n` còn nhỏ (`RM-04`).
- Nhánh chính thức theo đăng ký QD-112 là `MT + MB` đủ khóa `ST`; `MN` và `COMBINED` chỉ theo dõi chẩn đoán/đối chiếu riêng.
