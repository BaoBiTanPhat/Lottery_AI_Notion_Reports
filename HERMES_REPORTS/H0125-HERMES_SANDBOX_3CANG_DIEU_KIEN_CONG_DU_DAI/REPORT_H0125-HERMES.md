# H0125-HERMES — SANDBOX: 3 CÀNG GHÉP KHI BT TRÚNG · CỔNG «ĐỦ KẾT QUẢ» — 2 LỖ

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0125-HERMES

---

# SANDBOX — 3 CÀNG GHÉP KHI BT TRÚNG · CỔNG «CÀO ĐỦ MIỀN MỚI DỰ ĐOÁN» (17/12/2026)

> **Owner (17/12 ~16:35):** «giả sử bạch thủ em dự đoán tiến bộ tiềm năng, ví dụ hôm nay
> miền nam 57 thì 3 càng xác xuất về cao nè, rồi em vấn đề nữa hôm nay miền nam kết thúc
> chứ kỳ quay muộn thì hệ thống hoạt sao có đúng là cào đủ miền trước mới dự đoán không đây
> em. Kiểm tra kiểm soát thực nghiệm trong sandbox trước khi áp dụng nha em.»
> CHỈ ĐỌC · sandbox · in-sample (đã xem kết quả trước khi viết) → không kết luận nhân quả.

## A. «BT trúng thì 3 càng ghép xác suất cao?» — đo 60 ngày (180 ô, T1-OSS)

Script: `sandbox_3cang_dieu_kien_bt.py` → `sandbox_3cang_dieu_kien_bt_20261217.json`

| chỉ số (180 ô) | số | % |
|---|---:|---:|
| BT trúng (đuôi 2 số, mọi giải, mọi đài) | 76/180 | 42,2 % |
| Khi BT trúng: có ≥1 «x + BT» (3 số cuối = xBT) | 66/76 | **86,8 %** |
| — nhưng chỉ có **1** chữ số đúng | 58/76 | |
| — 2 chữ số đúng | 7/76 | |
| — 3 chữ số đúng | 1/76 | |
| — 0 chữ số (chỉ giải 2 chữ số) | 10/76 | |
| Chọn 1 chữ số bất kỳ (TB 0,99/10) | | **≈ 9,9 %** |
| Chọn chữ số theo tần suất kiểu webapp | 7/76 | 9,2 % |
| Chọn theo tần suất đuôi | 8/76 | 10,5 % |
| Chọn cứng «0»+BT | 10/76 | 13,2 % |

- **Đánh cả 10 con (xBT, x=0…9) khi BT trúng → 86,8 % có 1 con trúng — nhưng chi phí ×10.**
- Chọn 1 con → ~10 % (không cao hơn mấy nền 3,85 %/ô) → «cao» chỉ đúng khi mua cả bộ 10.
- **Hôm nay 17/12 MN: BT 57 trúng cả 3 đài** (An Giang 14157 · Bình Thuận 157 · Tây Ninh ĐB 465157)
  → 3 số cuối **157** về cả 3 đài ⇒ ghép chữ số **1** mới trúng; 3 càng Hermes **039 trượt**;
  rule tần suất kiểu webapp cho BT 57 chọn «6» → 657 cũng trượt. Chữ số đúng (1) là 1/10, chỉ biết sau.

## B. «Cào đủ miền trước mới dự đoán không?» — cổng thật + sandbox

- Hôm nay: `hermes_results` MN 3/3 đài về lúc **16:36:51** → MT chốt **16:37:35** (sau khi đủ MN).
- Cổng: `hermes_platform_models._du_ket_qua_mien_truoc` (dòng ~290): MT cần MN cùng ngày
  ≥ EXPECTED (3 hôm nay), MB cần MN + MT; thiếu → in `LOI_CHUA_DU_KET_QUA_...` và return False
  (tao_output trả None → không gửi).
- Sandbox (bản sao DB: `/root/sandbox_hermes/runs/guard_ketqua_20261217/`,
  script `HERMES_PLATFORM/sandbox/sandbox_guard_ket_qua.py`):

| tình huống | kết quả cổng |
|---|---|
| T1 đủ kết quả (gốc 17/12) | MT True ✓ |
| T2 MN hôm nay 2/3 đài | MT **False** — chặn ✓ (MB False) |
| T3 MT hôm nay thiếu đài | MB **False** — chặn ✓ |
| T4 MN **hôm qua** (16/12) thiếu 1 đài | ('MN') **vẫn True** — KHÔNG có cổng ✗ · `thong_ke` vẫn chạy, latest[0] chỉ còn 2 đài |

- 47 ngày 01/11→16/12: **0 ngày** thiếu đài trong `hermes_results`.
- **Hai lỗ:**
  1. **MN sáng 07:05** không kiểm tra kết quả **hôm qua** đủ đài (hàm trả True luôn) → nếu thiếu, MN vẫn dự đoán với dữ liệu thiếu.
  2. `hermes_platform_update_results.py` **exit 0 khi total>0** (chỉ cần 1 đài) → vòng lặp 5×20s
     của `hermes_platform_mt.sh`/`_mb.sh` dừng ngay khi cào được 1 phần → cổng chặn → **mất dự đoán MT/MB cả ngày, không thử lại tới cutoff**.

## C. Đề xuất vá (chưa áp dụng — làm + thử sandbox trước, chờ owner)

1. `_du_ket_qua_mien_truoc('MN')`: kiểm tra kết quả **hôm qua** đủ đài theo EXPECTED_STATIONS → thiếu thì in lỗi, không chạy MN.
2. `hermes_platform_update_results.py`: **exit 0 chỉ khi đủ đài** (n == EXPECTED) → vòng lặp mt.sh/mb.sh tự thử lại tới khi đủ (hết lượt → chặn như cũ).
3. (tuỳ) cảnh báo Telegram khi thiếu kết quả / khi bị chặn.
