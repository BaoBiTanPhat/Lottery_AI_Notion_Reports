# Thiết kế bằng chứng trước cutoff cho đợt kế tiếp (sau `12/01/2027`)

> **Trạng thái:** **`THIẾT_KẾ_CHƯA_CHẠY_LIVE`** — không sửa runner `v1.2.4` (`3fc5ff5c…`), không sửa biên nhận `live_b/2026-12-29/`, không đặt lịch. Chỉ áp dụng cho đợt kế tiếp sau `12/01/2027` khi Owner duyệt riêng.
>
> **Nhãn bắt buộc cho các kỳ `30/12/2026–12/01/2027`:** **`«replay sau xổ theo quy tắc đã khóa»`** — **không** gọi ma trận `2×2` là bốn nhánh đã niêm phong trước xổ (vì `__seal.json v1.2.4` chưa băm `source_predictions_json` và `predictions` thô).

## 1. Các trường bắt buộc niêm phong trước cutoff (`write-once`, `O_CREAT | O_EXCL`)

Mỗi miền-ngày tạo `1` biên nhận bất biến tại thư mục riêng (`live_input_seal_v2/<date>/<region>/`):

| Trường | Định nghĩa chuẩn hóa | Mục đích |
|---|---|---|
| `source_predictions_canonical_sha256` | `sha256(json.dumps(spj, sort_keys=True, separators=(",", ":"), ensure_ascii=False))` | Chứng minh toàn bộ `score_breakdown`, `pp1_convergence_dampener`, mọi điểm thành phần và mọi trường ngoài top-2 không đổi sau cutoff |
| `predictions_canonical_sha256` | Sắp xếp danh sách theo `(ai_model, created_at, _canon_sha256(r))` (tất định khi trùng khóa), chuẩn hóa cột `ai_model / main_numbers (chuẩn list 2 chữ số) / verdict / verdict_reason / status / created_at`, kèm ràng buộc khớp `date/target_region` với biên nhận, băm JSON `sort_keys=True` | Chứng minh không sửa `verdict_reason`, `main_numbers` hay thêm/bớt/trộn ngày-miền sau cutoff; bất biến với thứ tự trả về từ DB |
| `serving_models_manifest_sha256` | `sha256` bảng băm `28` tệp model/scaler trong `data/models/` | Khóa phiên bản ML serving lúc niêm phong |
| `code_lf_sha256` | `{runner, matrix_2x2, main_py}` chuẩn hóa LF trước khi băm | Khóa mã nguồn tạo ra đầu ra |
| `matrix_2x2_outputs_pre_cutoff` | Đầu ra `{A, A_CAP40, A_FPC, A_CAP40_FPC}` tính trước cutoff | Chấm tiến cứu thực thụ, không còn dựa vào replay sau xổ |
| `sealed_at_vn` / `cutoff_vn` / `results_table_empty` | Đọc đồng hồ thực **sau** khi tính xong 4 biến thể; từ chối ghi nếu `>= cutoff` hoặc có dòng kết quả | Chống niêm phong trễ/hậu xổ |

## 2. Nguyên tắc bất biến & phạm vi áp dụng
- **Không sửa biên nhận cũ** (`live_b/2026-12-29..2027-01-12/` giữ nguyên).
- **Không đổi runner `v1.2.4` giữa đợt** đang đo.
- Bản mẫu dry-run đi kèm: `niem_phong_dau_vao_truoc_cutoff_mau_20261229.py` (`4/4 RM-15 PASS`, `0` SSH, `0` cron).
- **Khoảng cách giữa prototype dry-run và bản live đợt kế (bắt buộc hoàn tất sau `12/01/2027` trước khi bật live):** (1) triển khai & kiểm `serving_models_manifest_sha256` + `code_lf_sha256.main_py`; (2) thêm ràng buộc khớp `date/target_region` và chuẩn hóa `main_numbers` (list vs chuỗi JSON) trong `hash_predictions_canonical()`; (3) triển khai & tự kiểm `RM-15` chặn `results_table_empty=False`; (4) bổ sung test đổi `1` ký tự `source_predictions_json`, test biên `now == cutoff`, và test từ chối `datetime` naive (không `tzinfo`).
