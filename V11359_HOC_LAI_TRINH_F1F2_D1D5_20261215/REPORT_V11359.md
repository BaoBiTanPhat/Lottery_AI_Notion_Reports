# REPORT V11359 — Học lại hằng tuần: bản trình F1/F2 + D1–D5 cho anh trước lượt 20/12 02:00 + đo hiện trạng học lại trên máy chủ (chỉ đọc)

**Ngày:** 15/12/2026 (03:25 → 03:5x) · **Tầng:** REPORT_PROVEN — chỉ tài liệu + phép đo chỉ đọc; **không cài, không đổi mã / số / cấu hình / lịch** ·
**Căn cứ:** QD-102 («giữ học tuần + trình F1/F2 và D1–D5 trước 20/12») · QD-038 (học lại hằng tuần, rà soát 15/12: giữ) · FU-493.

## 1. Tóm tắt

- Bản trình cho anh: `docs/phien_20261206/chi_thi_1512/hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` — model hỏng (F1), model sai nhưng vẫn chạy (F2),
  dữ liệu / mốc cắt, bản tốt gần nhất, cách thay và trả về, rồi D1–D5 mỗi mục đổi gì · nguy cơ · cách trả về · cần anh gì. Khuyến nghị: **D3 + D4 trước**.
- Đo mới trên DB máy chủ (chỉ đọc, 15/12 03:28): 8 Chủ Nhật gần nhất học xong 12/12 model, checkpoint chụp đủ; ghi chú «AUC tụt» 12 lần mà **không ai
  đọc**; model đang phục vụ (ghi 13/12 02:00–02:03) có **0/28 tệp trùng mã băm với checkpoint nào** ⇒ **không có bản thứ hai**; checkpoint mới nhất
  chứa model học ngày 06/12; mỗi checkpoint 48,7–50,2 MB; dữ liệu 300 ngày không thiếu ngày nào (trừ MB nghỉ Tết 4 ngày) và không có dòng kết quả nào
  của ngày ≤ 12/12 ghi sau giờ học 13/12.
- Không đề xuất nào đổi số, prompt, roster hay nhằm nâng tỉ lệ trúng. Học hằng tuần **chưa từng được chứng minh** làm tăng tỉ lệ trúng.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Phần bài liên quan bản này (chữ TanPhatAI, mục C + khối chỉ thị):

> Cần agent trình ngắn cho anh: hiện model hỏng thì hệ làm gì, có giữ bản tốt trước đó không, từng D1–D5 đổi gì, nguy cơ và cách trả về. Đặc biệt, bảo
> vệ model cũ và kiểm dữ liệu trước khi thay model là quan trọng; nhưng **chỉ coi là đã có khi có bằng chứng kiểm thực tế**, không suy từ kế hoạch.
>
> **Giữ chủ trương học lại hằng tuần.** Đối chiếu QD-038 và lịch đang chạy; trước lượt tiếp theo trình ngắn kết quả F1/F2 và D1–D5 … Không nói học
> hàng tuần đã chứng minh tăng tỷ lệ trúng.

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này.

## 3. Đào bới / phát hiện

1. **Đường học lại thật (đọc mã):** job Chủ Nhật 02:00 (`scheduler.py` `_run_auto_retrain`) chạy tiến trình riêng `_v10646_retrain_guard.py --force`;
   `_retrain()` chụp checkpoint (`_v11184_retrain_an_toan.chup_checkpoint`, kiểm mã băm từng tệp, chụp hỏng ⇒ huỷ học lại) → `_retrain_all.py`
   (meta · xgboost · random-forest, 300 ngày) → LSTM ba miền (500 ngày) → ghi đè `data/models`; giữ 6 checkpoint (`don_checkpoint_cu(giu=6)`).
2. **Không có cổng so model mới / cũ, không tự trả về:** `cong_thang_hang` chỉ được gọi trong bộ thử `_v11184_thu_z.py`; `go_ve` chỉ gọi bằng tay
   (grep toàn `web/backend`). Đã rút ở RL-080 (V11244, 02/12) — bản này dẫn lại, không rút mới. Chú thích trong `_v11184_retrain_an_toan.py`
   (dòng 22–23 và 262) vẫn còn câu cũ «… tự động gỡ về».
3. **Ghi chú «AUC tụt» không đến tay ai:** `_v10952_training_journal.canh_bao_tut` ghi chữ «AUC TUT … KHONG tu go ve ban cu, cho owner quyet» vào cột
   `ghi_chu` của `training_history`; ngoài các bộ ghi, không tệp `.py` / `.js` / `.html` nào đọc chuỗi này (grep) ⇒ «cho owner quyết» nhưng owner chưa
   bao giờ được báo.
4. **Đo 8 Chủ Nhật 18/10 → 13/12 (máy chủ, chỉ đọc):** mỗi lượt 9 dòng `_retrain_all` + 3 dòng `guard`, tất cả OK, không dòng nào AUC rỗng; thêm lượt
   riêng LSTM 02/12 (3 dòng). Ghi chú «AUC tụt»: 25/10 ×4 · 15/11 ×3 · 29/11 ×3 · 02/12 ×1 · 13/12 ×1 = 12. Ở các dòng đó AUC mới 0,4735–0,5132, cũ
   0,4966–0,5474. Theo chú thích mã `_v11184` (đo 13/09) hai số đo trên hai cửa sổ lệch nhau ⇒ không đọc được chiều.
5. **Nhật ký bộ học lại:** 06/12 và 13/12 02:03 `RETRAINED`, `so_model_loi=0/12`, checkpoint chụp 28 tệp, dọn bản cũ, còn 6; các sáng khác 06:30
   `FRESH_SKIP`.
6. **Bản tốt gần nhất:** 6 checkpoint 15/11 · 22/11 · 29/11 · 02/12 (`pre_v11222_lstm`) · 06/12 · 13/12; mỗi cái chứa model của tuần trước nó (ví dụ
   checkpoint 13/12 chứa tệp ghi 06/12 02:00–02:03). Model đang phục vụ: 0/28 tệp trùng mã băm với bất kỳ checkpoint nào.
7. **Dữ liệu / mốc cắt:** `meta_data_collector.get_available_dates` lấy mọi ngày đang có trong `lottery_results`, không có phép kiểm dữ liệu trước khi
   học (đọc mã). Đo: 300 ngày cuối MN, MT 0 khoảng trống; MB 1 khoảng trống 15 → 20/02 (4 ngày, Tết); 0 dòng có ngày ≤ 12/12 mà `created_at` sau
   13/12 02:00. **Chưa kiểm được:** sửa tại chỗ (bảng không có cột giờ sửa) và rò dữ liệu tương lai vào đặc trưng lúc học.
8. **Đối chiếu F05 (biên bản 15/12, kho riêng):** F1 rỗng ⇒ huỷ cả lượt sáng ba miền; F1 rác ⇒ lọt, mất 1 phiếu im lặng; chạy lại không bù; `go_ve`
   không cần khởi động lại nhưng ra model tuần trước; gọi riêng model thiếu bù được (ứng viên lệnh). F2 ⇒ không phép nào bắt. Số đo hôm nay giải thích
   vì sao `go_ve` ra model tuần trước: checkpoint chỉ chụp TRƯỚC lượt học.

## 4. Hướng xử lý và vì sao chọn

- QD-102 cho phép **trình** (chỉ tài liệu) nhưng bắt **trình riêng trước khi cài** D1–D6 ⇒ bản này không cài gì, chỉ trình + đo.
- TanPhatAI nhấn «chỉ coi là đã có khi có bằng chứng kiểm thực tế» ⇒ mỗi câu trong bản trình gắn một nguồn: bản chép · máy chủ chỉ đọc · đọc mã; câu
  nào chưa kiểm ghi thẳng «chưa kiểm».
- Ba câu chỉ thị mà biên bản F05 chưa đo (lịch học thật, bản tốt gần nhất, dữ liệu / mốc cắt) ⇒ đo thêm trên DB máy chủ chỉ đọc thay vì suy từ mã.
- Hai số dựa vào chú thích cũ («~52 MB», «checkpoint 13/12 = model 06/12») ⇒ đo lại (RM-11) trước khi đưa vào bản trình.
- Khuyến nghị D3 + D4 trước vì đó là hai chỗ thiếu **đo được**: model tuần này không có bản thứ hai; model sai không phép nào bắt.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| bản trình học lại cho anh | không có (TanPhatAI chưa đọc được biên bản kho riêng) | `hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` — 8 mục, có kho công khai | V11359 | đọc lại từng số với tệp đo |
| phép đo hiện trạng học lại | chưa đo lịch học thật · bản thứ hai · dữ liệu | `hoc_lai/do_hien_trang_hoc_lai.py` (chỉ đọc, chạy từ xa — kho riêng) + `do_hien_trang_hoc_lai_out.txt` | V11359 | `DO_HIEN_TRANG_HOC_LAI=XONG` |
| FU-493 | chờ anh chọn D1–D8 | bản trình đã nộp; chờ anh chọn D1–D5 (khuyến nghị D3 + D4 trước 20/12 02:00) · D6 trình riêng · D7 dựng trên bản chép · D8 cần mã QD mới | V11359 | bộ đọc sổ theo dõi: OWNER_DECISION_NEEDED hạn 19/12 |

Không đổi tệp nào trong `web/`; không chạm máy chủ ngoài một lượt đọc.

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| phép đo chỉ đọc | DB mở `mode=ro`; model chỉ băm; checkpoint chỉ đọc manifest; `DO_HIEN_TRANG_HOC_LAI=XONG` (03:28, chạy lại 03:3x sau khi thêm cột kích thước / giờ sửa — số các mục khác giữ nguyên) |
| cổng quản trị (ghi tài liệu · `_v11062` · `_v11027` · QD-101 · sổ quyết định) | ghi ở `CONVERSATION_CONTEXT_V11359_20261215.md` |
| bộ lọc công khai · `_v11085` / `_v11088` trên bản công khai · cổng báo cáo ① / ② | ghi ở `CONVERSATION_CONTEXT_V11359_20261215.md` (chạy sau khi đẩy) |

Phiếu cài: **không áp dụng vì** bản này không cài gì lên máy chủ.

## 7. Vướng vấp

- Lần đo đầu in danh sách cột `training_history` có một tên cột chứa chữ mà bộ lọc công khai che cả dòng ⇒ đổi phép đo chỉ in các cột dùng tới, chạy lại.
- Bản nháp bản trình dùng hai số lấy từ chú thích mã (kích thước checkpoint ~52 MB; checkpoint mới nhất là model 06/12) ⇒ thêm vào phép đo, đo ra
  48,7–50,2 MB và đúng tệp ghi 06/12, sửa bản trình theo số đo.

## 8. Gỡ về

Không áp dụng vì bản này không đổi mã, số, cấu hình hay máy chủ. Kho: `git revert` commit V11359 bỏ bản trình + phép đo + khối FU-493.

## 9. Theo dõi tiếp

| việc | trạng thái | ai | chặn ở đâu |
|---|---|---|---|
| FU-493 D1–D5 | chờ anh chọn; khuyến nghị D3 + D4 cài trước 02:00 Chủ Nhật 20/12 (phiếu 6 mục, thử bản chép trước) | owner → agent | câu hỏi cuối tin |
| FU-493 D2 | nguyên tắc «hỏng một tệp thì huỷ cả lượt sáng» hay «chỉ bỏ model hỏng» | owner | câu hỏi cuối tin |
| FU-493 D5 | duyệt lệnh gọi riêng model ML thiếu | owner | câu hỏi cuối tin |
| FU-493 D7 báo động lượt AI kẹt / chết | dựng + thử trên bản chép rồi cài theo phiếu (QD-102 cho phép) | agent | bản sau |
| FU-493 D6 · D8 | D6 trình riêng; D8 cần mã QD mới | owner | — |
| chú thích cũ trong `_v11184_retrain_an_toan.py` (dòng 22–23, 262) | sửa cùng lần cài D3 / D4 (cùng nhóm tệp) | agent | chờ D3 / D4 |
| FU-501 · FU-496 · FU-539 · prompt · bảng việc mở | như V11358 | — | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «trình ngắn kết quả F1/F2 và D1–D5 … chỉ coi là đã có khi có bằng chứng kiểm thực tế» | cùng tệp, mục C + khối chỉ thị |
| `CODE_DID` | học lại = checkpoint trước + học + ghi đè, không cổng, không tự trả về; ghi chú «AUC tụt» không ai đọc; model đang chạy không có bản thứ hai | `_v10646_retrain_guard.py:91-158` · `_v10952_training_journal.py:184-192` · `hoc_lai/do_hien_trang_hoc_lai_out.txt` |
| `DOC_SAID` | chú thích `_v11184_retrain_an_toan.py` dòng 22–23 · 262 «… cổng … tự động gỡ về»; `canh_bao_tut` «cho owner quyết» | mã nguồn; RL-080 (`docs/SO_RUT_LAI.json`) |

**Lệch đã thấy:** `DOC_SAID` (chú thích `_v11184` «tự động gỡ về») ≠ `CODE_DID` — đã rút ở RL-080 cho CHANGELOG / báo cáo; chú thích trong mã còn câu cũ
(theo dõi ở mục 9). `DOC_SAID` («cho owner quyết») ≠ `CODE_DID` (không đường nào báo owner) ⇒ ghi vào bản trình mục 1.

TanPhatAI cần làm: đọc bản trình `hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` (kho công khai, thư mục V11359) — từ nay đã có bằng chứng cho câu «model hỏng thì hệ làm gì / có giữ bản tốt không»; ghi «model đang phục vụ không có bản thứ hai (0/28)» và «không có cổng so model mới / cũ» vào «00 · Current Control»; theo dõi FU-493 chờ anh chọn D1–D5 trước 20/12 02:00.
