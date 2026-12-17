# H0126-HERMES — KIỂM TỔNG HỢP SANDBOX: «KHÔNG NẠP MIỀN NAM» · same_day · THIẾU 1 NGÀY

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0126-HERMES

---

# SANDBOX — KIỂM TỔNG HỢP 17/12: «KHÔNG NẠP MIỀN NAM» · `same_day` · THIẾU 1 NGÀY DỮ LIỆU

> **Owner (17/12 ~16:50):** «Vậy là các test thử nghiệm hôm qua giờ có thiếu sót như anh nói và em phát hiện ra
> không? Kết hợp tất cả các điều kiện, phát hiện ra tiến hành đo kiểm, test lại trong sandbox đi em. Khoan hãy
> áp dụng … hôm nay vô tình không nạp miền nam mà lại trúng đậm là 1 phép thử, còn webbapp te tua luôn em ơi,
> rồi vấn đề mt dự đoán sau khi có kết quả miền nam và trước khi có miền nam ko thay đổi như thế là gì? Khác
> nhau như nào xem kỹ lại hết đưa vào thực nghiệm trong sandbox hết em».
> **CHỈ ĐỌC · sandbox · KHÔNG áp dụng gì.** Script: `HERMES_PLATFORM/sandbox/sandbox_kiem_tong_hop_20261217.py`,
> `sandbox_same_day_ab_20261217.py`; kết quả: `/root/sandbox_hermes/runs/kiem_tong_hop_20261217/`.

## 1. Hôm nay đã xảy ra chuyện gì (dòng thời gian tra DB)

- **10:09:27** — bundle MN 17/12 `HERMES-PLATFORM-1.0` được tạo (BT 57 · phụ 12 · … · 3 càng 039).
- **10:11:08** — `hermes_results` mới có **6 dòng của 16/12** (nạp sau dự đoán).
- ⇒ Dự đoán MN 17/12 chạy với cửa sổ 30 ngày **kết thúc 15/12** — thiếu ngày 16/12 — **không có cảnh báo** (lỗ mới).

## 2. Các thiếu sót của test/bộ cổng (đã kiểm lại)

| # | lỗ | nguồn |
|---|---|---|
| 1 | MN 07:05 **không kiểm tra** kết quả hôm qua đủ đài (`_du_ket_qua_mien_truoc('MN')` luôn True) | H0125 · test T4 |
| 2 | `hermes_platform_update_results.py` exit 0 khi total>0 → vòng lặp 5×20s của mt.sh/mb.sh **dừng khi cào được 1 phần** → cổng chặn → mất dự đoán MT/MB cả ngày | H0125 |
| 3 | **MỚI** — không có cổng «dữ liệu hôm qua phải đủ» cho MN sáng: 10:09 dự đoán khi 16/12 chưa nạp (10:11 mới có) | mục 1 |

## 3. Đo ảnh hưởng «thiếu 1 ngày dữ liệu» (tất định, baseline 30 ngày)

**A. Riêng 17/12 MN — có 16/12 vs bỏ 16/12:**
- Dữ liệu đủ: dates[0]=16/12 → baseline **12-25-039** · thiếu: dates[0]=15/12 → baseline **12-57-039**
- Chỉ **số phụ** đổi (25→57); BT 12 giữ; 3 càng 039 giữ. Chênh tần suất: 57 từ 26→27 nhịp (lọt top-4).

**B. 30 ngày × 3 miền — bỏ ngày gần nhất khỏi cửa sổ 30 ngày, baseline đổi bao nhiêu?**

| miền | n ngày | BT đổi | phụ đổi | 3 càng đổi |
|---|---:|---:|---:|---:|
| MN | 30 | **10 (33 %)** | 19 (63 %) | 8 (27 %) |
| MT | 29 | 4 (14 %) | 19 (66 %) | 8 (28 %) |
| MB | 29 | 3 (10 %) | 15 (52 %) | 6 (21 %) |

⇒ Thiếu 1 ngày dữ liệu **không vô hại**: baseline đổi BT ~1/3 số ngày ở MN.

## 4. `same_day` (kết quả miền trước cùng ngày) — đi vào đâu, ảnh hưởng gì?

- `same_day` **chỉ có trong prompt AI** (`prompt_ai`: mục «Kết quả hôm nay đã có (miền trước)» — MT ← MN, MB ← MN+MT).
  **Baseline và prompt tổng hợp KHÔNG dùng** (kiểm mã: C_same_day_duong_di).
- **10:09 vs 16:37 MT (tự nhiên, không tách được nguyên nhân):** BT 87-76 giữ nguyên; xiên3 87-76-80 giữ; 3 càng 780 giữ;
  chỉ xiên2 đổi 76-80 → 87-76. (Nhưng lần 16:37 còn có thêm 16/12 vừa nạp + model gọi lại.)
- **A/B sandbox (cùng dữ liệu đủ, chỉ bật/tắt same_day, 5 model):**
  - MT: đổi BT/phụ ở **3/5 model** (claude 87-76↔49-87 · gpt-5-mini 49-76↔87-76 · kimi 87-57↔87-14) — 2 model giữ.
  - MB: đổi ở **1/5** (gemini 49-04↔04-49) — 4 model giữ.
  - **Đối chứng:** gọi lại **y hệt** prompt same_day lần 2 → **3/5 model đổi số** (gpt-oss, gpt-5-mini, kimi).
  ⇒ **Hiệu ứng same_day ≤ nhiễu gọi lại** (temperature 0 vẫn không tất định) ⇒ **CHƯA kết luận được**;
  muốn biết thật phải lặp nhiều lần mỗi nhánh (n≥20/ngày) hoặc chạy nhiều ngày.
- Lưu ý nền: H0052 (16/12) đo cross-region same-day **không có tín hiệu** (MN→MT +0,5 pp nhiễu; MT→MB +0,3 pp; 1.001–16/12).

## 5. Hôm nay — «không nạp MN mà trúng đậm» và webapp

- **Hermes Platform 17/12 MN (57-12):** BT 57 **✅ (về cả 3 đài: 14157 · 157 · 465157 → 3 nháy)** · Lô2 57-12 **✅** · Xiên2 57-12 **✅** (Bình Thuận có cả 57 và 12) · Xiên3 57-12-25 ❌ · 3 càng 039 ❌.
- **P/L Song thủ 2 số MN 17/12:** cược **6,00M** → thắng **24,35M** → **+18,35M** (57: 3 nháy lô 14,7M + đề TN 4,75M; 12: 1 nháy 4,90M).
- **Webapp bản sao 17/12 MN (final_bundles):** BT 66 ❌ · lô2 66-30 1/2 (30 về TN) · 3 càng 766 ❌ · xiên2 30-74 ❌ · xiên3 30-74-21 ❌.
- **Cảnh báo:** trúng khi **thiếu 16/12** là may — không có cơ sở nói «thiếu dữ liệu thì tốt hơn». Số liệu 30 ngày cho thấy bỏ ngày làm baseline đổi tới 33 % (MN) — có thể xấu đi hoặc tốt lên ngẫu nhiên.

## 6. Đề xuất (chờ owner quyết — CHƯA áp dụng)

1. Vá 3 lỗ cổng: (a) MN sáng kiểm đủ đài **hôm qua**; (b) `update_results` exit 0 chỉ khi **đủ đài**; (c) cảnh báo khi `thong_ke` thấy ngày gần nhất < hôm qua.
2. `same_day`: hoặc bỏ khỏi prompt (vì H0052 nói không tín hiệu), hoặc đăng ký thí nghiệm lặp đủ lớn — chưa đổi gì.
3. 3 càng: giữ nguyên (chỉ tham khảo), chưa áp luật ghép.
