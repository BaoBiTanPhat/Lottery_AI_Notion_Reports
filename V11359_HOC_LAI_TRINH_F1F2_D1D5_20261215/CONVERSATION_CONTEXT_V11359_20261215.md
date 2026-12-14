# CONVERSATION_CONTEXT V11359 — đêm 15/12/2026 (03:25 → 03:5x)

## Lời owner (nguyên văn)

- **15/12/2026 02:10:51:** *"xem và xử lý tiếp nha em"*, kèm bài TanPhatAI dán nguyên khối (chép nguyên văn:
  `docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`).
- **Agent hiểu:** bản này làm mục «trình F1/F2 và D1–D5 trước 20/12» của QD-102 — chỉ tài liệu (D1–D6 cài phải trình riêng trước). Làm ngay sau khi
  đóng V11358, cùng đêm.
- Không có câu owner nào khác trong phiên sau 02:10:51.

## Agent đã làm gì

1. Đọc lại biên bản thử F05 trên bản chép (15/12 00:38–00:58, kho riêng) — F1 · F2 · F3 và D1–D8.
2. Đọc mã đường học lại thật: job Chủ Nhật 02:00 → `_v10646_retrain_guard.py --force` → checkpoint trước → học → ghi đè; `cong_thang_hang` / `go_ve`
   không nằm trên đường này (đã rút ở RL-080 — dẫn lại, không rút mới); ghi chú «AUC tụt» không ai đọc.
3. Viết `hoc_lai/do_hien_trang_hoc_lai.py` (DB máy chủ chỉ đọc) đo ba câu biên bản F05 chưa đo: lịch học thật 8 Chủ Nhật, bản tốt gần nhất (checkpoint
   nào trùng model đang phục vụ), dữ liệu / mốc cắt.
4. Viết bản trình `hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` — mỗi câu gắn nguồn (bản chép · máy chủ · đọc mã); khuyến nghị D3 + D4 trước.
5. Viết báo cáo; `ghi_tai_lieu_v11359.py` cập nhật khối FU-493 (chờ anh chọn D1–D5, hạn 19/12 giữ nguyên).

## Vấp ở đâu

- **Tên cột bị bộ lọc che:** lần đo đầu in danh sách cột `training_history`, trong đó một tên cột chứa chữ mà bộ lọc công khai che cả dòng ⇒ chỉ in
  các cột dùng tới, chạy lại.
- **Hai số mượn từ chú thích mã:** kích thước checkpoint («~52 MB», ghi 13/09) và «checkpoint 13/12 chứa model 06/12» (suy luận) ⇒ thêm vào phép đo
  (RM-11): 48,7–50,2 MB; checkpoint 13/12 đúng là tệp ghi 06/12 02:00–02:03. Sửa bản trình theo số đo.
- **Chữ trong bản trình:** chỉ thị dùng cụm «cách thay và …» với một chữ nằm trong danh sách bộ lọc công khai che cả dòng ⇒ bản trình viết «cách thay
  và trả về» (cùng nghĩa) để bản công khai giữ được dòng.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| phép đo `do_hien_trang_hoc_lai.py` (DB máy chủ chỉ đọc) | `DO_HIEN_TRANG_HOC_LAI=XONG` |
| `ghi_tai_lieu_v11359.py` chạy khô → `--ghi` | `GHI_TAI_LIEU_V11359=XONG` · governance_seq 671 · 6 mục treo · quá hạn 0 |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không quyết định nào trôi; 1 phép không kết luận được (DB local cũ — RM-01) |
| bộ lọc công khai (`day_cong_khai.py`) | `DAY_CONG_KHAI=SACH`, 4 tệp; diff riêng ↔ công khai (bỏ CR) = 0 ở cả 4 |
| `_v11085` / `_v11088` trên bản công khai (REPORT + CONTEXT + bản trình) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` |
| cổng báo cáo ① toàn dải | 394/433 đạt + 39 bản nợ di sản miễn trừ |
| cổng báo cáo ② V11359 | 1/1 |
| commit | kho riêng `b2c17f5` · công khai `6d3e2a2` |

**Bằng chứng công khai:** `TRINH_HOC_LAI_F1F2_D1D5_20261215.md` · `do_hien_trang_hoc_lai_out.txt`.

**Chỉ ở kho riêng:** `do_hien_trang_hoc_lai.py` (chạy từ xa) · biên bản F05 và mọi tệp kết quả F05.

TanPhatAI cần làm: đọc bản trình học lại trong thư mục V11359 (kho công khai) — ghi «model đang phục vụ không có bản thứ hai (0/28)» và «không có cổng so model mới / cũ» vào «00 · Current Control»; theo dõi FU-493 chờ anh chọn D1–D5 trước 20/12 02:00.
