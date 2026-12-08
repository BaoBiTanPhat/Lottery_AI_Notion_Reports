# V11315 — Q2 (FU-536 · TN-20261208-Q2-MB-MT-CUNG-NGAY): học lại 3 cây MB trên BẢN CHÉP — kết quả đọc 08/12: lệch học/chạy KHÔNG xác nhận; đổi cách học đổi phiếu 59–89% ngày; chống rò ĐẠT (08/12/2026)

> Phiên: 08/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chạy lùi một lần trên bản chép máy dev (ảnh chụp DB đồng bộ
> 08/12 06:35:21, môi trường uv = phiên bản thư viện máy chủ). **Không ghi DB / model / output production · không phát số · không cutover.**
> Căn cứ: QD-099 (e) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI). Đăng ký TRƯỚC: `docs/DANG_KY_THU_NGHIEM.json` TN-20261208-Q2-MB-MT-CUNG-NGAY (07/12, owner_duyet QD-099).

## 1. Tóm tắt

Câu hỏi: lúc HỌC, đặc trưng `cross_region_momentum` của 3 cây MB tính trên MT ngày < d (nhánh **G**, như mã); lúc CHẠY lượt `rerun_post_mt` lại đọc MT ngày D.
Học lại trên bản chép với MT ≤ d (nhánh **S**) — cùng hạt giống, cùng mốc T0 2026-10-31, tập so 37 ngày (01/11 → 07/12) chưa dùng để chọn gì.

| phép (ngưỡng khai trước) | kết quả | đọc |
|---|---|---|
| (0) tất định — G học + dự đoán lần 2 | 0/37 ngày khác ở cả 3 cây | khác biệt G/S quy được cho cách học, không do ngẫu nhiên |
| (1) KS(G-học, chạy) − KS(S-học, chạy) ≥ 0,05 ⇒ xác nhận lệch học/chạy | KS G 0.0715 · S 0.0738 · hiệu -0.0023 | **KHÔNG XÁC NHẬN** — phân bố đặc trưng lúc học ở S không gần lúc chạy hơn G |
| (2) ≥ 20% ngày đổi 2 số ở ít nhất một cây ⇒ tác động lên phiếu | meta 33/37 (89%) · xgboost 30/37 (81%) · RF 22/37 (59%) | **CÓ** — đổi cách học đổi 2 số ở đa số ngày |
| chống rò (khai trong sổ, `chong_ro`) | G 0/22 · S 0/22 ngày đặc trưng đổi khi xoá dữ liệu ngoài mốc; thử chặn 22/22 | **ĐẠT** |
| G tái tạo phiếu production đã lưu? | 3/111 (ngày × cây) | **CHƯA KIỂM ĐƯỢC** — production học lại hằng tuần + không đặt hạt giống |

> ⚠ **ĐÍNH CHÍNH phạm vi — RL-113 (08/12/2026 · QD-100 điểm 2 · REPORT_V11315 mục 1 (bảng phép đăng ký)):** «chống rò ĐẠT» = phép kiểm HÀM DỰNG ĐẶC TRƯNG trên 22 ngày mẫu, chạy SAU lượt G/S — không chứng minh toàn chuỗi không rò dữ liệu tương lai; «AUC ≈ 0,51 cả hai» không đủ nói hai cách tương đương hay cách nào tốt hơn; G tái tạo 3/111 phiếu production ⇒ không phải phát lại trung thực lịch sử production. Đã RÚT LẠI các câu nói rộng hơn trong tin trả lời owner 08/12 («không có rò dữ liệu tương lai» · «không cách nào tốt hơn cách nào» · «số ra phụ thuộc cách học nhiều hơn phụ thuộc dữ liệu»). Quyết định đã dựa vào: không cutover (GIỮ) · đóng FU-536 ở phạm vi «đã thực hiện và báo cáo thí nghiệm» (GIỮ). Chi tiết: sổ rút lại (kho riêng) RL-113.

**Đọc chung (không vượt dữ kiện):** AUC lúc học G {'meta-learning': 0.5125, 'xgboost': 0.5252, 'random-forest': 0.5249} · S {'meta-learning': 0.5102, 'xgboost': 0.5145, 'random-forest': 0.5177} — cả hai sát 0,5 (gần ngẫu nhiên). Một thay đổi nhỏ trong cách học đã đổi 2 số ở
59–89% ngày, trong khi phân bố đặc trưng gần như không đổi ⇒ phiếu ML MB **rất nhạy với chi tiết học**, không phải dấu hiệu cách nào tốt hơn. **Không chấm
trúng/trượt** (QD-085 G1; n cần 590 ngày cho +5 điểm — sổ đăng ký) ⇒ không có căn cứ đổi model; **không cutover** (chỉ thị).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q2 (nguyên văn — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 158–163):

> Cho phép kiểm ba model MB trên **bản sao cách ly**, không thay model, DB hoặc output production.
> - So phương án đang học với phương án dùng dữ liệu MT đúng thời điểm, cùng điều kiện và seed; kiểm provenance, cutoff và chống rò dữ liệu.
> - Giữ dữ liệu kiểm tra tương lai riêng; báo cả kết quả bất lợi, giới hạn và tài nguyên sử dụng.
> - Đối chiếu dữ liệu MT với nguồn khác nếu có quyền và phương án phù hợp; không tự khẳng định dữ liệu đã đúng chỉ vì đủ dòng.
> - **Không tự cutover model mới**; muốn dùng chính thức phải trình riêng.

Không có lời mới của owner trong phiên sáng 08/12.

## 3. Đào bới / phát hiện

- **Học:** G · S · G2 mỗi nhánh 12.000 mẫu (01/01 → 31/10/2026) — không mẫu nào sau T0 (DB chép cắt ở T0). Thống kê `cross_region_momentum`: học G n 12000
  · trung bình 0.4967 · độ lệch 0.1926; học S n 12000 · 0.4975 · 0.1927; lúc chạy (tập so) n 1110 ·
  0.4685 · 0.1794 ⇒ lúc chạy thấp hơn cả hai bản học ~0,03 — KS ~0,07 ở CẢ hai nhánh (trôi theo thời gian, không do MT cùng ngày).
- **Phép (2) cao mà (1) không xác nhận:** S đổi GIÁ TRỊ đặc trưng từng mẫu (MT cùng ngày) nhưng không đổi phân bố chung; model sát ngẫu nhiên nên đổi giá trị từng
  mẫu là đủ đổi 2 số đứng đầu.
- **Đối chiếu số đã lưu (kế hoạch §4.2):** máy chủ học lại MB 18 dòng sau T0, ngày ['2026-11-01', '2026-11-08', '2026-11-15', '2026-11-22', '2026-11-29', '2026-12-06']; G (học một lần ở T0) trùng tập 2 số đã lưu 3/111 —
  kể cả ngày 01/11 ngay sau lần học lại đầu tiên cũng trượt ⇒ mã đang chạy không đặt hạt giống LightGBM / lấy mẫu âm (audit B/C mục 2) nên lượt học thật KHÔNG
  tái lập được ⇒ «chưa kiểm được» G có tái tạo production; kết luận (2) chỉ nói về G ↔ S trên bản chép.
- **Chỗ hở tự phát hiện:** sổ đăng ký khai «phép máy chống rò trước khi học» nhưng bản chạy 06:42 chưa có — bổ sung `q2_chong_ro.py` (phép đối chứng dữ liệu tương lai,
  22 ngày mẫu): ĐẠT (mục 6). Thứ tự: phép chống rò chạy SAU lượt G/S (cùng ảnh chụp, cùng mã) — ghi rõ ở mục 7.
- **Tài nguyên (máy dev):** thời gian máy dev: học G G 46.2 s · S 26.7 s · G2 25.6 s · dự đoán tập so G 41.3 s · S 38.5 s · G2 35.9 s · RAM đỉnh G 277.1 MB · S 276.7 MB · G2 276.6 MB.

## 4. Hướng xử lý và vì sao chọn

- Chạy ĐÚNG kế hoạch bản 2 đã đăng ký (máy dev, môi trường uv = thư viện máy chủ, hạt giống cố định cho cả hai nhánh, tập so tách riêng); ca kiểm chuẩn (model đang
  phục vụ phát lại MB 06/12) đã ĐẠT trước đó (07/12) ⇒ bộ phát lại trung thực.
- Báo cả kết quả bất lợi: (1) không xác nhận giả thuyết lệch học/chạy; G không tái tạo được production.
- Không đề xuất đổi model: không có thước chất lượng nào được phép dùng (QD-085 G1) và AUC hai nhánh như nhau.

> ⚠ **ĐÍNH CHÍNH phạm vi — RL-113 (08/12/2026 · QD-100 điểm 2 · REPORT_V11315 mục 4):** «chống rò ĐẠT» = phép kiểm HÀM DỰNG ĐẶC TRƯNG trên 22 ngày mẫu, chạy SAU lượt G/S — không chứng minh toàn chuỗi không rò dữ liệu tương lai; «AUC ≈ 0,51 cả hai» không đủ nói hai cách tương đương hay cách nào tốt hơn; G tái tạo 3/111 phiếu production ⇒ không phải phát lại trung thực lịch sử production. Đã RÚT LẠI các câu nói rộng hơn trong tin trả lời owner 08/12 («không có rò dữ liệu tương lai» · «không cách nào tốt hơn cách nào» · «số ra phụ thuộc cách học nhiều hơn phụ thuộc dữ liệu»). Quyết định đã dựa vào: không cutover (GIỮ) · đóng FU-536 ở phạm vi «đã thực hiện và báo cáo thí nghiệm» (GIỮ). Chi tiết: sổ rút lại (kho riêng) RL-113.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| TN-20261208-Q2-MB-MT-CUNG-NGAY | đăng ký 07/12, ca kiểm chuẩn ĐẠT | chạy G · S · G2 (08/12 06:35–06:42) + đối chiếu + chống rò | V11315 | `q2_ket_qua_out.txt` · `q2_doi_chieu_out.txt` · `q2_chong_ro_out.txt` |
| `docs/DANG_KY_THU_NGHIEM.json` | mục TN-20261208-Q2-MB-MT-CUNG-NGAY chưa có kết quả | thêm `ket_qua_doc` (đọc 08/12) | V11315 | cổng `_v11208` |
| FU-536 | READY_NOT_DEPLOYED (hạn 08/12) | **CLOSED_REPORT** | V11315 | khối FU-536 |

## 6. Cổng kiểm

- Tất định: G chạy lại 0/37 ngày khác. Chống rò: G 0/22 · S 0/22; thử chặn (xoá cả MN/MT ngày d ở nhánh S) đổi 22/22 ⇒ phép nhạy. Ca kiểm chuẩn: Q2_KIEM_CHUAN=DAT.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.
- Phiếu cài: **không áp dụng** — không cài gì, máy chủ chỉ bị đọc (đồng bộ DB).

## 7. Vướng vấp

- Sổ đăng ký khai «phép máy chống rò TRƯỚC khi học» nhưng script lượt G/S không có phép đó ⇒ bổ sung và chạy SAU (cùng ảnh chụp, cùng mã, kết quả không phụ thuộc thứ tự —
  phép chỉ đọc hàm dựng đặc trưng). Ghi thẳng là chạy sau, không ghi là chạy trước.
- Đầu ra lượt G/S thiếu phép đối chiếu số đã lưu (kế hoạch §4.2) ⇒ bổ sung `q2_doi_chieu.py`.

## 8. Gỡ về

- Không cài gì. Bỏ kết quả: xoá `ket_qua_doc` khỏi mục TN-20261208-Q2-MB-MT-CUNG-NGAY + trả FU-536 về READY_NOT_DEPLOYED (git revert commit này).

## 9. Theo dõi tiếp

- **Đối chiếu MT với nguồn thứ hai** (kế hoạch §6): cần anh cho phép truy cập trang kết quả công khai của nguồn thứ hai (chỉ đọc) — vẫn chờ anh.
- **Nhóm C (sửa ML: đặt hạt giống LightGBM / lấy mẫu âm …)** — chờ anh (QD-099 (f)); Q2 cho thấy phiếu ML MB đổi mạnh theo chi tiết học ⇒ đặt hạt giống là điều kiện để
  mọi phép so sau này tái lập được.
- Không thử nghiệm «nâng tỉ lệ trúng» (QD-085 G1).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q2 (mục 2, nguyên văn 5 dòng — đầu dòng: «Cho phép kiểm ba model MB trên **bản sao cách ly**, không thay model, DB hoặc output production.») | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 (e) |
| `CODE_DID` | G/S/G2 trên bản chép: tất định 0/37 · KS hiệu -0.0023 · đổi phiếu 89/81/59% · chống rò 0/22 · G = đã lưu 3/111 | `evidence/` |
| `DOC_SAID` | sổ đăng ký khai phép chống rò TRƯỚC khi học ≠ bản chạy (thiếu) ⇒ bổ sung sau, ghi rõ ở mục 7 | `docs/DANG_KY_THU_NGHIEM.json` |

TanPhatAI cần làm: ghi FU-536 (Q2) ĐÓNG — kết quả TN-20261208-Q2-MB-MT-CUNG-NGAY: lệch học/chạy KHÔNG xác nhận (KS hiệu -0.0023); đổi cách học đổi 2 số MB 59–89% ngày (AUC ≈ 0,51 cả hai);
chống rò ĐẠT; G không tái tạo production (3/111 — chưa kiểm được); không cutover; chờ anh: nguồn thứ hai cho MT · nhóm C; không có mã đi trước tài liệu.
