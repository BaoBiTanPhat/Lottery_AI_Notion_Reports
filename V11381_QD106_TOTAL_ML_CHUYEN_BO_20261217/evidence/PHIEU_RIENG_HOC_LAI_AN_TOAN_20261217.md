# PHIẾU RIÊNG — HỌC LẠI AN TOÀN · WATCHDOG MB · MODEL THIẾU (trình owner, 17/12/2026)

> **Chưa cài gì.** Phiếu này gom các chỗ cần anh chọn từ hồ sơ `CHUYEN_BO_VA_WATCHDOG_20261217.md` (cùng thư mục). Mỗi câu ghi: **là gì ·
> hiện nay · nếu đổi · rủi ro · em khuyên**. Cài bất kỳ phương án nào cũng cần **mã QD** của anh và phiếu cài 6 mục (dự thảo ở cuối).
> Hai câu cũ của hồ sơ V11379 **vẫn mở, không hỏi lại ở đây**: VR-b (thay cả bộ hay theo miền — em vẫn khuyên cả bộ) · VR-c (chặn thay khi AUC
> tụt — em vẫn khuyên chưa). Câu **Q1 dưới đây thay cho VR-d** (khe đổi tên) và thay bước «đổi tên lần lượt» trong VR-a.

---

## Q1 · Cách thay bộ model sau khi học lại

- **Là gì:** sau khi học xong, bộ model mới thay bộ đang phục vụ bằng cách nào.
- **Hiện nay:** bộ học lại ghi thẳng từng tệp vào thư mục đang phục vụ (`ml_models.py:360-371`), model → scaler → metrics rời nhau. Bản
  V11379 (chưa cài) đổi tên lần lượt 28 tệp; chết giữa chừng thì thư mục trộn cũ/mới cho tới lần học sau (khe VR-d).
- **Ba lựa chọn:**

  | mã | làm gì | bộ thử (2 lần, máy chủ, tệp giả) |
  |---|---|---|
  | **Q1-B** | mỗi lần học dựng **đủ bộ trong một thư mục phiên bản riêng** → kiểm → đổi **một** con trỏ (liên kết `data/models` trỏ vào thư mục phiên bản). Lượt ML sáng, MB chạy lại và API **ghim** thư mục một lần đầu lượt. Giữ 3 phiên bản gần nhất | trộn **0** khi thay trùng lượt đọc; giết 20 lần ⇒ trộn **0/20**, **không cần phục hồi**; bộ thiếu tệp ⇒ từ chối |
  | Q1-A | giữ V11379 (đổi tên lần lượt) + bịt VR-d bằng phục hồi trước lượt 05:00 | trộn 66–70 / ~3000 lượt ép trùng; giết ⇒ trộn 5/20 · 8/20 tới khi phục hồi |
  | Q1-C | V11379 + khoá đọc/ghi (lượt đọc giữ khoá chung, đổi tên giữ khoá riêng) | trộn 0, nhưng bộ ghi chỉ chen được 1–2 lần trong 6 s (bị bỏ đói); chết ⇒ vẫn cần phục hồi |

- **Nếu đổi sang Q1-B:** sửa 3 chỗ đọc thư mục (`ml_models.py:27` · `lstm_model.py:29` · `meta_learner.py:48`) thành hàm đọc thư mục đã ghim;
  bộ học lại ghi vào thư mục phiên bản mới; một lần chuyển `data/models` từ thư mục thật sang liên kết (lúc không có lượt đọc); khởi động lại
  dịch vụ `lottery`.
- **Rủi ro:** sửa nhiều mã hơn Q1-A; một lần đổi cấu trúc thư mục (gỡ về được trong vài phút); đĩa thêm ~2 × 53 MB. Liên kết mà **không ghim**
  thì vẫn trộn (bộ thử cách S: 157 lượt trộn) ⇒ phần ghim là bắt buộc, không phải tuỳ chọn.
- **Em khuyên: Q1-B.** Đây là cách duy nhất trong bộ thử vừa 0 trộn vừa không cần bước phục hồi.

## Q2 · Đường `/api/ml-models/train`

- **Là gì:** API admin học lại xgboost/random-forest **một miền** (`main.py:6324-6375`).
- **Hiện nay:** ghi thẳng vào thư mục đang phục vụ, **không** bị khung giờ cấm (nút học lại `main.py:4597` thì bị, `main.py:4536-4545`),
  **không** chụp checkpoint. Không trang nào gọi (trang cài đặt chỉ gọi nút học lại, `settings.js:756`).
- **Ba lựa chọn:** **Q2-a** khoá đường này (trả lỗi rõ «dùng nút học lại») · Q2-b cho đi qua cùng bộ dựng-kiểm-đổi của Q1 · Q2-c giữ nguyên.
- **Nếu đổi:** Q2-a sửa vài dòng trong route; Q2-b phải viết lại route.
- **Rủi ro:** Q2-c — dù chọn Q1 nào, đường này vẫn làm trộn hoặc **mất im lặng** bản học (bộ thử T4: A trộn/mất tuỳ thời điểm, B mất cả ba
  mốc). Q2-a — mất một nút admin chưa ai dùng.
- **Em khuyên: Q2-a.** Cần học một miền thì làm Q2-b sau.

## Q3 · Khoá chung giữa các tiến trình học lại

- **Là gì:** một khoá tệp mà **mọi** đường học lại phải giữ: học Chủ Nhật 02:00, cron hệ điều hành 06:30, nút học lại, bộ thay bộ của Q1.
- **Hiện nay:** `training_lock.py:34` là khoá **trong một tiến trình**. Cron 06:30 (`30 6 * * *`, đọc thật 17/12) chạy tiến trình riêng ⇒ có thể
  chạy **cùng lúc** với nút học lại bấm sau 06:30; cả hai ghi cùng thư mục.
- **Nếu đổi:** thêm khoá tệp ở đầu bộ học lại (V11379 đã có khoá cho riêng lượt guard, `staging/_v10646_retrain_guard.py:165-188`) và ở nút.
- **Rủi ro:** thấp; lượt đến sau bị từ chối kèm cảnh báo, không học chồng.
- **Em khuyên: có**, cài cùng Q1.

## Q4 · Watchdog MB 17:55

- **Là gì:** job `_run_mb_prediction_watchdog` (`scheduler.py:1144-1209`) canh MB thiếu dự đoán / thiếu bundle lúc 17:55.
- **Hiện nay:** nhánh sửa bundle cần ≥ 8 dòng `ai_chain` mà MB chỉ có 4 ⇒ **không bao giờ chạy**; nhánh chạy chuỗi AI bị chặn bởi «một lượt AI/ngày»
  trước khi dựng bundle. Dựng lại trên bản chép: thiếu bundle mà AI đã xong ⇒ watchdog **không sửa**, log ghi «Running AI chain now» dù không chạy,
  không cảnh báo. Bundle vẫn có nhờ **T10_CHOT** cùng phút (bản chép: BT 71, trùng thật). Thật 22 ngày: 20 ngày «đủ», 2 ngày (26–27/11) đi đúng
  đường bị chặn đó, 0 lần sửa.
- **Ba lựa chọn:**
  - **W-a** giữ job; sửa chữ log cho đúng việc thật làm; thêm cảnh báo `system_alerts` khi 17:56 MB vẫn thiếu bundle (hiện lên `/monitoring`).
  - W-b sửa nhánh sửa bundle theo roster (giống bản sửa V11210 cho cờ «đủ») ⇒ watchdog tự dựng bundle khi thiếu.
  - W-c bỏ watchdog; T10 lo bundle, cron 17:42 lo ca chưa có lượt AI.
- **Rủi ro:** W-a gần như không; W-b làm hai job cùng gọi dựng bundle trong một phút (T10 đã làm việc này); W-c mất một lớp ghi
  `draw_availability_daily` lúc 17:55 (cần giữ phần ghi này nếu bỏ).
- **Em khuyên: W-a** — không đổi số nào, chỉ cho anh biết khi lưới đỡ T10 hỏng.

## Q5 · D2 — một tệp model thiếu thì huỷ cả lượt ML sáng 3 miền?

- **Là gì:** phép kiểm trước lượt ML sáng (`scheduler.py:6804-6812`, `:6972`).
- **Hiện nay:** thiếu / 0 byte **một** trong 18 tệp ⇒ huỷ lượt **cả 3 miền, cả 7 model không token**; MN/MT cả ngày không có dòng ML. Hành vi
  này do mã ngày 14/04/2026 (`08a69be`), **không có quyết định của anh** (truy nguyên `chi_thi_1612/TRUY_NGUYEN_D2_20261216.md`). Đã xảy ra **1 lần**
  (16/04/2026).
- **Hai lựa chọn:** **D2(a)** giữ · D2(b) chỉ bỏ model/miền thiếu tệp, chạy phần còn lại, gắn nhãn + cảnh báo.
- **Nếu đổi sang D2(b):** phải đủ các điều kiện tối thiểu ở `SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` §4 (không tính phiếu thoái hoá là phiếu đủ).
- **Rủi ro:** D2(b) — một model ML hỏng chạm tới 3–4/10 phiếu (phiếu riêng + smart-ml + smart-ensemble + combo-super), dễ ra bundle thiếu mà
  vẫn báo đủ.
- **Em khuyên: D2(a) bây giờ.** Với Q1-B, bộ thiếu tệp bị từ chối từ lúc dựng nên ca này gần như hết; xét lại sau 4 tuần chạy Q1.

## Q6 · Phiếu thoái hoá im lặng (smart-ml · smart-ensemble · combo-super · MB chạy lại thiếu scaler)

- **Là gì:** khi một đầu vào hỏng, các phiếu gộp vẫn ghi như phiếu đủ.
- **Hiện nay:** smart-ml chép model còn lại thành một phiếu (`scheduler.py:3689`); smart-ensemble hỏng cả cặp đã chọn thì lỗi dù 2 ML kia chạy
  được (`:3104-3132`); combo-super thay ứng viên im lặng, kẹt cả ngày (`combo_super.py:1458-1479`, `:2897-2911`); MB chạy lại thiếu scaler thì
  dự đoán không chuẩn hoá và vẫn ghi (`ml_models.py:385`, `:339-340`). Vết chỉ nằm trong `analysis_text`.
- **Ba lựa chọn:** (a) giữ · **(b)** gắn nhãn + cảnh báo `system_alerts`, **không đổi số** · (c) không ghi phiếu thoái hoá.
- **Rủi ro:** (b) thấp — chỉ thêm nhãn và cảnh báo; (c) đổi số phiếu ⇒ đổi bundle, cần đo trước.
- **Em khuyên: (b).**

---

**Trả lời gọn mẫu:** «Q1-B · Q2-a · Q3 có · W-a · D2(a) · Q6(b)» — hoặc «để sau». Cài cần **mã QD**.

---

## Phiếu cài 6 mục — DỰ THẢO cho gói em khuyên (Q1-B + Q2-a + Q3) · KHÔNG CÀI

| # | mục | dự thảo |
|---|---|---|
| 1 | **Quyền** | chỉ đổi: bộ học lại (`_v10646_retrain_guard.py` · `_retrain_all.py` · tệp mới cho thư mục phiên bản), 3 chỗ đọc thư mục model, `training_lock.py` (thêm khoá tệp), route `/api/ml-models/train` (khoá). Không mở route mới, không đổi quyền khách / admin, không ghi bảng nào ngoài `training_history` · `ml_retrain_guard_log` · `system_alerts` như nay |
| 2 | **Giờ cấm** | ngoài 05:00–06:30 và 15:00–18:45, tránh phút :04–:06; tránh Chủ Nhật 01:30–02:30 (học lại) và 06:25–06:40 (cron guard). Khung đề xuất: tối thường, sau 18:45 và sau lượt đánh giá model 18:45 xong |
| 3 | **Phép kiểm riêng từng thay đổi** | (1) thư mục phiên bản đầu tiên: băm từng tệp = băm bộ đang phục vụ trước cài (băm tổng 32 tệp `1c371116d075317e`, đọc 17/12); (2) `readlink data/models` trỏ đúng thư mục phiên bản; (3) bộ thử T1–T4 chạy lại trên **mã thật** trong bản chép `/tmp`: trộn 0, giết 20 lần trộn 0, thiếu tệp từ chối — và **trượt trên mã cũ**; (4) gọi `/api/ml-models/train` ⇒ lỗi rõ, thư mục model không đổi; (5) chạy hai guard cùng lúc ⇒ một bị từ chối kèm cảnh báo |
| 4 | **Điểm dừng** | Traceback trong log dịch vụ · PID không đổi sau khởi động lại · route 500 · băm 4 bảng khoá lệch bất thường · `[PREFLIGHT]` báo thiếu tệp · băm bộ đang phục vụ khác trước cài ⇒ dừng và gỡ về ngay |
| 5 | **Gỡ về** | thư mục model cũ được **đổi tên giữ nguyên** (không xoá) làm bản giữ trước cài; tệp mã giữ trước cài cùng thư mục phiếu. Lệnh gỡ: xoá liên kết, đổi tên thư mục cũ về `data/models`, trả tệp mã, khởi động lại dịch vụ `lottery`, so PID. Ước < 5 phút |
| 6 | **Kiểm sau cài** | trên **máy chủ đang phục vụ**: sha tệp mã = kho; `readlink`; băm bộ model = trước cài; `/api/health` 200; sáng hôm sau lượt ML ghi đủ 14 dòng MN+MT lúc ~05:00 và `[PREFLIGHT] ✅`; Chủ Nhật kế tiếp: học lại tạo thư mục phiên bản mới, con trỏ đổi một lần, `training_history` ghi như thường |

Phiếu này **không thay** ảnh duyệt giao diện (không đổi giao diện nào). W-a và Q6(b) (nếu anh chọn) cài riêng, phiếu riêng.
