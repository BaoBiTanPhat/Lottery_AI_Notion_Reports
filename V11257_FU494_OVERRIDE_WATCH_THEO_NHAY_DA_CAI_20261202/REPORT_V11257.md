# V11257 — FU-494 (3) phần mã: override-watch /monitoring tính theo NHÁY — ĐỔI SỐ HIỂN THỊ, cài sau chu kỳ xổ (02/12/2026)

> Phiên: 02/12/2026 · cài 2026-12-02 19:30 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED**

## 1. Tóm tắt

Bảng override-watch trên /monitoring tính tiền và phán «cứu / phá» theo số ĐÀI trúng, trong khi lô trả theo NHÁY (RL-053). Bản này đổi phép đếm sang nháy —
đổi SỐ HIỂN THỊ (không đổi số official) nên cài sau chu kỳ xổ đúng lời owner 10:59. Cộng dồn từ 01/08 nay [4.9, 7, 6]; con số cũ «+14,7 tr · 7/5» đã rút lại ở
RL-071. Kết luận ngưỡng «ĐANG ĐO» không đổi.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Chạy khô (mã cũ vs mã mới trên DB máy chủ `mode=ro`): K1 sha máy chủ ['1baa499dfbe6e774', '86db127bc932cf44'] = HEAD ['1baa499dfbe6e774', '86db127bc932cf44']: True
   K2 so_ngay=30: 45 dòng · thêm ['nhay_cong_bo', 'nhay_phieu'] · trường khác đổi [] · ket_cuc đổi [] ⇒ True
   K2 so_ngay=60: 45 dòng · thêm ['nhay_cong_bo', 'nhay_phieu'] · trường khác đổi [] · ket_cuc đổi [] ⇒ True
   K2 so_ngay=400: 45 dòng · thêm ['nhay_cong_bo', 'nhay_phieu'] · trường khác đổi [] · ket_cuc đổi [] ⇒ True
   K3 cộng dồn từ 01/08: cũ 14.7 · 7/5 → mới 4.9 · 7/6 · kết luận ngưỡng ['ĐANG ĐO', 'ĐANG ĐO'] ⇒ True
   K4 monitoring.html: +3 −2 dòng (mong +3 −2: 1 ghi chú + 2 ô) ⇒ True
2. Nhãn «V11235» đã chuẩn bị trong mã được thay bằng mốc ngày + FU / RL trước khi cài (số bản thật cấp lúc ghi — K4).
3. Chạy khô lại 18:51 (sau khi MN có kết quả 02/12) — vẫn đạt, cộng dồn MN không đổi; chạy trước 19:07 các điều kiện phụ thuộc dữ liệu của bước 3 trên mã đang
   chạy — 17/17 đạt (`docs/phien_20261202/v11235/kiem_truoc_probe_sau.py`; phép override-watch không nằm trong lượt trước này vì mã mới chưa cài).
4. Lượt cài 19:30: Bộ cài DỪNG ở bước 3: phép kiểm override-watch trong PROBE_SAU gọi `compute_view(ro, …)` với kết nối THƯỜNG, trong khi hàm đọc dòng theo TÊN cột ⇒ mọi dòng ném TypeError, bị `try/except → continue` nuốt ⇒ bảng rỗng giả (`ow_nhay` False · cộng dồn None). Route thật `/api/admin/override-watch` dùng `get_connection()` (`row_factory = sqlite3.Row`) ⇒ trang KHÔNG bị ảnh hưởng. KHÔNG chạy lại bộ cài (bước 2 restart đã đạt — chạy lại là restart lần hai vô cớ); làm nốt bước 3–4 bằng `docs/phien_20261202/v11235/hoan_tat_buoc_3_4.py` (chỉ đọc): ROUTE THẬT 45 dòng đủ trường nháy · cộng dồn [4.9, 7, 6] · «ĐANG ĐO» · `_v10647` 14 phép đều OK · QD-027 ĐẠT · 4 bảng khoá dòng cũ giữ nguyên. Bộ cài sửa sau lượt chạy: thêm `ro.row_factory = sqlite3.Row` trước phép override-watch.

## 4. Hướng xử lý và vì sao chọn

Đổi số hiển thị ⇒ cài sau giờ xổ (khung 19:30–19:55), một restart (endpoint nạp mô-đun lười), so PID, kiểm sau trên máy thật, băm 4 bảng khoá.

## 5. Đã làm gì (CODE_DID)

2 tệp: sha `web/backend/_v10918_override_watch.py` `1baa499dfbe6e774` → `3cc4a67e47480c31` · `web/frontend/monitoring.html` `86db127bc932cf44` → `0bcd1e3db580de3d`. Restart 2026-12-02 19:30:36 · PID 2221289 → 2275463.

## 6. Cổng kiểm

Added job 24 · Traceback 0 · admin ⇒ 401 · `ow_nhay` True · cộng dồn [4.9, 7, 6] · kết
luận ĐANG ĐO · `_v10647` 14 phép · QD-027 ĐẠT · 4 bảng khoá: `predictions` 17751→17751, sha dòng cũ `ebacf6995b07aa2d` = `ebacf6995b07aa2d` · `final_bundles` 834→834, sha dòng cũ `86d524e859c3eb02` = `86d524e859c3eb02` · `lottery_results` 16001→16001, sha dòng cũ `b101fc793b2ef821` = `b101fc793b2ef821` · `model_daily_eval` 17615→17615, sha dòng cũ `24def525f6da848a` = `24def525f6da848a`.

## 7. Vướng vấp

- Bộ cài dừng ở bước 3 vì chính phép kiểm của nó gọi sai cách (thiếu `row_factory`) — chi tiết mục 3.4. Bài học: phép kiểm sau cài phải gọi hàm ĐÚNG như route thật
  gọi, và nên chạy thử phép kiểm đó trên mã CŨ trước giờ cài (mã cũ cũng có dòng đó ⇒ sẽ lộ ngay).
- Số V11235 không dùng được (K4 so số V lớn nhất) ⇒ bỏ nhãn số khỏi mã, sửa phép kiểm K4 của bộ chạy khô (so chuỗi ghi chú mới), chạy khô lại — đạt.

## 8. Gỡ về

Đưa 2 tệp về bản trước khi cài (cách làm ghi ở kho riêng) + restart.

## 9. Theo dõi tiếp

- **FU-494** (hạn 13/12): (4) cầu luật combo khi phát lại · (6) MB học / dự đoán lệch đặc trưng — cửa sổ bảo trì.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | override-watch theo nháy, đã cài, kiểm sau đạt | `evidence/cai_v11235_dau_ra.txt` · `evidence/chay_kho_v11235_out.txt` |
| `DOC_SAID` | QD-081 6c «+14,7 tr» (đã rút RL-071) | `docs/SO_RUT_LAI.json` RL-071 |

**Lệch giữa các lớp:** không có lệch mới — số hiển thị nay khớp bản rút lại RL-071.

TanPhatAI cần làm: ghi nhận bảng override-watch /monitoring nay theo nháy (cộng dồn [4.9, 7, 6]); theo dõi FU-494 (4) (6) (hạn 13/12).
