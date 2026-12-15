# FU-493 — thử D3 + D4 (+ D1 thử nạp) trên bản chép · câu hỏi «model hỏng thì làm gì» viết lại bằng lời thường

> Theo chỉ thị anh chuyển 15/12 (bài phân tích kèm lời *«Xem xử lý tiếp nha em»*), mục 4: *chuẩn bị lưu model sau khi học, kiểm dấu vân tay, thử nạp và
> trả về trên bản chép; trình phương án khi model hỏng bằng lời thường (hợp đồng roster, số phiếu tối thiểu, cảnh báo); không tự đổi nguyên tắc.*
> **Chưa cài gì lên máy chủ.** Bản chép dựng trong thư mục tạm máy chủ 15/12 14:23, chạy 14:23–14:24, đã xoá 14:2x. Cây đang chạy chỉ bị đọc.

## 1. Đã dựng gì (bản thử, chưa cài)

| tệp | đổi gì | cần khởi động lại? |
|---|---|---|
| `staging/_v10646_retrain_guard.py` (bộ học lại Chủ Nhật) | **D3**: sau khi học xong, chụp thêm một checkpoint `post_retrain` (có lỗi một phần thì nhãn `post_retrain_partial`); chụp hỏng **không** làm hỏng lượt học, chỉ ghi `CHECKPOINT_SAU_THAT_BAI` vào nhật ký. Số checkpoint giữ: 6 ⇒ **12** (mỗi tuần nay có 2 thư mục; 12 = vẫn lùi được 6 tuần) | **không** (bộ học lại chạy tiến trình riêng) |
| `staging/_v20261215_van_tay_model.py` (tệp mới) | **D4 + D1, CHỈ BÁO**: mỗi sáng so mã băm 18 tệp model + scaler mà lượt sáng nạp với checkpoint `post_retrain` mới nhất, và **thử nạp** từng tệp đúng đường lượt sáng (joblib · pickle · torch + dựng LSTM). Lệch ⇒ cảnh báo WARNING `MODEL_FINGERPRINT_MISMATCH`; nạp lỗi ⇒ CRITICAL `MODEL_LOAD_FAIL` (chống trùng theo sự cố). Lượt sáng **vẫn chạy y như nay** | **không** (chạy bằng cron trước lượt ML sáng; giờ cụ thể chốt trong phiếu cài) |

Vì tệp mới chỉ báo, nó **không đổi nguyên tắc** «model hỏng thì làm gì» (câu D2 vẫn là của anh). Thay tay model rồi muốn có mốc mới: chụp một checkpoint
`post_manual`; trả về checkpoint cũ thì cảnh báo **tự nói** đang khớp checkpoint nào — không cần nhớ cập nhật bảng (bớt rủi ro D4 trong bản trình cũ).

## 2. Thử trên bản chép — 12 ca (11 ca mã mới + ca đối chứng C1c chạy mã cũ), kết quả máy (`ket_qua_d3d4.json` · `dien_tap_d3d4_out.txt`)

«Học» trong bản chép là **học giả**: chép model của checkpoint cũ nhất (06/12) đè lên — khác mã băm, vẫn nạp được. Đủ để thử đường chụp / so / trả về;
**không** thử chất lượng học. Lớp chặn: 0 lần chặn (không ghi ra ngoài bản chép, không mạng, không tiến trình con).

| ca | làm gì | thấy gì |
|---|---|---|
| C0 | bản chép nguyên trạng, chưa có D3 | `CHUA_CO_MOC`; thử nạp 18/18 đạt; **model đang phục vụ không khớp trọn checkpoint nào** (đúng số đo 15/12: model học 13/12 không có bản thứ hai); lượt kiểm đầu **9,7 giây** (nạp thư viện lần đầu), các lượt sau 1,2–1,4 giây |
| C1c | **mã cũ** học giả | chỉ có `pre_retrain`, **không** có checkpoint sau học ⇒ kiểm sáng vẫn `CHUA_CO_MOC` ⇒ ca F2 không bắt được (đúng lỗ hở cũ) |
| C1 | **mã mới** học giả | có `pre_retrain` + `post_retrain`; manifest sau học khớp **18/18** tệp hiện tại; manifest trước học khớp 18/18 model gốc; 0 model lỗi |
| C2 | kiểm sáng | `KHOP` 18/18 |
| C3 | như F2: 6 tệp MN thay bằng model trước khi học | `LECH` đúng 6 tệp MN, nạp vẫn đạt ⇒ câu cảnh báo: «model đang dùng KHÔNG phải model vừa học» |
| C4 | trả 6 tệp từ `post_retrain` | `KHOP`; mã băm = **model vừa học** (không phải model tuần trước như cách trả về hiện nay) |
| C5 | như F1a: 4096 byte rác đè `xgboost_MN.joblib`, chạy ghi hai lần | `NAP_LOI` (KeyError khi nạp); lần 1 ghi **1** dòng `MODEL_LOAD_FAIL` CRITICAL, lần 2 «đã có cho sự cố này (bỏ qua)» |
| C6 | như F1b: `lstm_MT.pt` về 0 byte | `NAP_LOI` 2 tệp («tệp rỗng» + tệp rác còn lại) |
| C7 | trả 2 tệp từ `post_retrain` | `KHOP`; = model vừa học |
| C8 | lùi tay cả bộ về checkpoint trước học | `LECH` 18/18 và câu báo nói «khớp trọn checkpoint …__pre_retrain» ⇒ người đọc biết ngay là có người lùi về |
| C9 | giả lỗi khi chụp sau học | nhật ký có `CHECKPOINT_SAU_THAT_BAI`; số model lỗi vẫn 0 (lượt học không bị đảo) |
| C10 | kho giả 16 thư mục (8 tuần × 2) | giữ đúng **12** mới nhất, xoá 4 cũ nhất |

**Đã đo thêm [máy chủ, chỉ đọc]:** tệp bộ học lại đang chạy khớp bản trong kho (bỏ ký tự xuống dòng Windows) · 6 checkpoint hiện có = 298 MB · đĩa
39 GB, còn trống 19 GB (53% đã dùng) ⇒ giữ 12 checkpoint (~600 MB) không đáng ngại.

**Chưa thử:** lượt học **thật** với mã mới (tốn ~3 phút CPU + LSTM; làm được tối nay sau 20:30 trên bản chép nếu anh muốn trước khi cài) · chạy cron
thật · thời gian kiểm sáng khi máy đang bận.

## 3. Câu hỏi cho anh — «model ML hỏng thì làm gì», bằng lời thường

**Hiện nay hệ ra sao (đã đọc mã + đo):**
- **Hợp đồng roster:** mỗi miền bỏ phiếu đủ **10 model** (4 ML · smart-ml · smart-ensemble · combo-super · 3 AI — QD-087).
- **Số phiếu tối thiểu để vẫn ra số chính thức:** **1 phiếu** — thiếu bao nhiêu model, trang vẫn ra bộ số chính thức, chỉ gắn nhãn «thiếu phiếu»
  (DEGRADED, quy tắc V11136). Không có sàn cao hơn.
- **Cảnh báo hiện có:** một tệp model **rỗng/thiếu** ⇒ bước kiểm đầu lượt ML sáng **huỷ cả lượt ba miền** + cảnh báo `PREFLIGHT_FAIL`; tệp **rác** ⇒ lọt,
  mất một phiếu, chỉ có cảnh báo «thiếu model» (`OFFICIAL_MODEL_MISSING`) **sau giờ xổ**; model **bị thay** ⇒ không ai biết.

**Câu nguyên tắc (D2) — khi MỘT tệp model ML hỏng:**
- **(a) giữ như nay:** huỷ cả lượt ML sáng ba miền ⇒ mất cả 7 phiếu của lượt sáng mỗi miền (21 phiếu — đo F05); còn 3 phiếu AI nên bộ số vẫn ra (sàn 1 phiếu) nhưng mỏng hẳn.
- **(b) chỉ bỏ model hỏng ở miền đó:** miền đó còn 9/10 phiếu, hai miền kia đủ 10/10; nhãn «thiếu phiếu» + cảnh báo nói rõ model nào.
- Em khuyên **(b)**. Đổi (b) phải sửa `scheduler.py` ⇒ khởi động lại dịch vụ, một phiếu cài 6 mục.

**Phần đã sẵn sàng cài ngay khi anh gật (không đổi nguyên tắc, không khởi động lại):**
- **D3** — chụp model sau khi học (giữ 12 checkpoint = 6 tuần). *Gấp:* cài trước **02:00 Chủ Nhật 20/12** thì model học 20/12 có bản thứ hai ngay.
- **D4 + D1 (bản chỉ báo)** — kiểm trước lượt ML sáng: dấu vân tay + thử nạp, chỉ ghi cảnh báo. Nếu anh chọn (b) ở D2 thì sau này có thể nâng lên «chặn đúng
  model hỏng» — việc đó mới cần khởi động lại.

**Các câu còn lại giữ như bản trình 15/12** (`CAU_HOI_OWNER_GIAI_NGHIA_20261215.md` Phần 1): D5 (duyệt lệnh gọi riêng model ML thiếu) · D6 (lưới đỡ MB
17:55 biết xem giờ) · D8 (chạy lại model AI chưa có dòng — em khuyên chưa làm).

**Dòng trả lời gọn, ví dụ:** «D3 có · D4 bản chỉ báo có · D2 b» — hoặc «theo khuyến nghị».

## 4. Phép kiểm

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- RM-15: mã cũ (C1c) **không** tạo được mốc sau học ⇒ ca model-bị-thay không bắt được; mã mới (C1–C8) bắt được và trả về đúng model vừa học.
