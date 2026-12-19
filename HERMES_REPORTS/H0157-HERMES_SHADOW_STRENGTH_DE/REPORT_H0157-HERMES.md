# H0157-HERMES — THÊM 2 LUỒNG SHADOW STRENGTH (D/E) + GHI NHẬN AGENT CODE = CODEX

**Ngày:** 19/12/2026 20:40 · **Người viết:** Hermes · **Mã:** H0157-HERMES

## Đã làm

1. **Thêm 2 luồng shadow tổng hợp** vào HERMES_PLATFORM (không đổi FINAL MAJ3_BASE):
   - **D STRENGTH_WEIGHTED:** chọn số theo tổng strength của 5 phiếu AI (main ×1,0 · phụ ×0,82).
   - **E STRENGTH_CALIB:** như D nhưng strength mỗi model × hệ số hiệu chuẩn (trúng+1)/(thử+2) tính từ quá khứ 60 ngày (không nhìn tương lai).
   - Mã: `_xep_strength` + `_calib_lich_su` trong `hermes_platform_models.py`; METHODS/LABEL thêm 2 luồng trong `hermes_platform_cham.py`. Backup đầy đủ. Dry-test 19/12 MN: (57, 12).
2. **Căn cứ backtest 60 ngày 180 ô (in-sample):** D 75/180 (+110,6M) · E 76/180 (+96,35M) vs MAJ3_BASE 74/180 (+71,9M) — **chỉ shadow; chọn trên 12 biến thể cùng mẫu nên chưa kết luận (RM-18)**; đo ngoài mẫu từ 20/12.
3. **Đăng ký trước:** `TN-HERMES-2026-12-19-SHADOW-STRENGTH-D-E` (bắt đầu 20/12, đọc 31/12; owner_duyet: QD-104 + lời owner 19/12).
4. **Ghi nhận:** agent code của dự án hiện là **Codex** — H0156 (30 câu hỏi) gửi Codex đọc.
