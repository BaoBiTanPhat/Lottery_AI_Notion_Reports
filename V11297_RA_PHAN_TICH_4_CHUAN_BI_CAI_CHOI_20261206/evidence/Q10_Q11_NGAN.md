# Q10 và Q11 — trình ngắn để anh quyết riêng (06/12/2026)

> Theo chỉ thị 6 của bài TanPhatAI (owner chuyển 06/12 ~15:55): «trình ngắn, rõ phạm vi và hệ quả để Owner quyết riêng». **Ảnh /choi v2 anh vừa duyệt chỉ là
> phần HIỂN THỊ** — không bao gồm Q10 (thêm số) hay bất kỳ mục Q11 nào khác. Không cách nào dưới đây được chọn theo kết quả trúng/trượt (QD-085 G1).

## Q10 — «2 số thì có 2 option của xiên 2, 3, 3 càng» (anh viết 06/12 00:33:09)

**Hiện tại:** 3 càng = MỘT số (2 chữ cuối là bạch thủ) · xiên 2 = hạng 1 + hạng 2 · xiên 3 = hạng 1-2-3 khi hạng 3 qua cổng 0,40. Chấm 3 càng: 3 số cuối của
**bất kỳ giải nào, mọi đài** (`database.py:4892-4895`); xiên: đủ số trong **cùng một đài**.

| hướng | làm gì | đổi số chính thức? | hệ quả |
|---|---|---|---|
| **A** | thêm 3 càng cho số thứ hai (MT/MB: vd 15 → 115, 60 → 360; MN chơi 1 số nên không áp) | **CÓ** — thêm số vào bundle, thêm cột `final_bundles` | nếu chơi cả hai: tiền 3 càng gấp đôi; cần mã QD + phiếu cài + ảnh |
| **B** | thêm bộ xiên thứ hai (xiên 2 bộ 2; xiên 3 bộ 2 khi qua cổng 0,40 — 05/11–05/12 qua ở MN 16/31 · MT 19/31 · MB 28/31 ngày) | **CÓ** — như A | thêm lượt chơi xiên; cần mã QD + phiếu cài + ảnh |
| **C** | KHÔNG thêm số — 3 càng hiện thêm một dòng chấm kiểu «giải ĐB» bên cạnh kiểu «mọi giải» đang chấm | **KHÔNG** (C1 chỉ hiển thị) | 30 ngày: 7/93 miền-ngày ✓ kiểu «mọi giải», 0/93 kiểu «giải ĐB» — hai kiểu là hai loại cược khác nhau, không so «tốt hơn» được |
| **giữ** | như hiện nay | — | — |

**Câu hỏi:** anh chọn **A**, **B**, **C** hay **giữ**? (có thể chọn C cùng A hoặc B). Chi tiết + ảnh mẫu số thật 05/12: `docs/phien_20261206/choi/hai_lua_chon.md` · `.png` (V11289).

## Q11 — gói 15 sửa «không đổi số» (bản đồ đầu-cuối mục Q11) — PHÂN LOẠI TỪNG MỤC

| # | lớp | sửa gì (rút gọn) | loại | đổi số FINAL? | ảnh? | phép kiểm trước–sau |
|---|---|---|---|---|---|---|
| 1 | 2.11 | lưu thêm strength trước trần MB vào kết quả + vết | DỮ LIỆU (ghi thêm trường) | không | không | phát lại 1 lượt MB: strength / verdict / bundle giống từng byte |
| 2 | 2B.04 | guard thiếu mẫu Fix1 không bỏ qua Fix7 / CONV | **CÓ THỂ ĐỔI TÍNH TOÁN** (chỉ khi model mới vào miền; roster hiện tại 0 phiếu đổi) | hiện không | không | thử chặn: ca < 3 mẫu + strength < ngưỡng ⇒ SKIP; ca đủ mẫu giữ nguyên |
| 3 | 4.19 · 2.08 · 2.09 | trang Cài đặt / API không ghi được nhóm official_connector và khoá quy tắc prompt khi không có mã QD (FU-500) | **QUYỀN TRUY CẬP** | không | không | thử chặn: lệnh ghi bị từ chối, đọc vẫn được |
| 4 | 4.03 | watchdog MB xét đủ theo roster thay ngưỡng cũ | **CÓ THỂ ĐỔI TÍNH TOÁN** (ca lỗi: khi nào tạo bundle bù) | không ở ngày bình thường | không | thử 2 ca: thiếu bundle ⇒ tạo; đủ ⇒ không làm gì |
| 5 | 4.29 · 4.12 | vết bundle: FU-429 + lọc nguồn giải theo đội + nhãn ×1,15 đã chết | DỮ LIỆU VẾT (admin) | không | không | phát lại mã cũ vs mới: 5 thẻ giống từng byte |
| 6 | 4.18 | bảng prediction_policies ghi đúng cách chạy | DỮ LIỆU | không | không | 5 thẻ giống từng byte |
| 7 | 2.10 | lượt sửa JSON cũng ghi vết như đường thường | DỮ LIỆU VẾT | không | không | thử riêng 1 câu trả lời bị cắt |
| 8 | 2.06 · 3.08 | chữ nhật ký sai («lane=shadow» ở lượt official; «AI_wt») | CHỈ NHẬT KÝ | không | không | so dòng nhật ký trước–sau |
| 9 | 1.21 | nhãn vết smart-ensemble ghi đúng cặp ML thật | DỮ LIỆU VẾT | không | không | so vết trước–sau |
| 10 | 4.28 | nhãn độ tin cậy thẻ bạch thủ đếm nguồn độc lập | **CHỈ HIỂN THỊ** | không | **có** | số FINAL giống từng byte + ảnh |
| 11 | 4.37 · 4.38 | /choi (FU-526): trạng thái cược phụ + dấu trúng/trượt | **CHỈ HIỂN THỊ** — ảnh v2 **đã duyệt** | không | đã duyệt | phiếu cài V11289 · kiểm trước 06/12 15:55 ĐẠT |
| 12 | 1.27 | nhãn /app «DĐ Ban Đầu — lúc 05:00» với MB | **CHỈ HIỂN THỊ** | không | **có** | ảnh trước–sau |
| 13 | 3.23 | nhãn lý giải combo ('hot_cold' → «xác suất ML cao»…) | CHỈ HIỂN THỊ / VẾT | không | **có** | ảnh + vết trước–sau |
| 14 | 3.21 | vết bundle ghi «verdict combo SKIP cố định do ngưỡng» | DỮ LIỆU VẾT | không | không | phát lại: 5 thẻ giống từng byte |
| 15 | 1.30 | chữ nhật ký VERIFY_DEFERRED sửa đúng + F05 ghi cách dò tay | CHỈ NHẬT KÝ | không | không | thử 1 ca cổng không đạt trên bản sao |

> ⚠ **RÚT LẠI — RL-109 (07/12/2026, V11311 · FU-535 · Q11 mục 14):** nguyên nhân của «verdict combo luôn SKIP» — «ngưỡng thiết kế cho 7–8 model (CHỐT cần ≥ 4–5 phiếu, combo chỉ có 3 nguồn) ⇒ verdict là hằng SKIP, không mang thông tin» · «SKIP cố định do ngưỡng cho 7–8 model» · «verdict SKIP cố định hạ trọng số phiếu» — **sai một nửa**. Đúng (mã `combo_super._get_adaptive_thresholds` + lý do verdict đã lưu): CHỐT cần ≥ 4–5 phiếu nên không đạt được với ≤ 3 nguồn — đúng; nhưng CHOT_HA cần ≥ 2–3 phiếu + strength ≥ 5,5–6,0 — **đạt được**. Đo 204 lượt combo 01/10–07/12 (ảnh chụp DB 07/12, chỉ đọc): 204/204 SKIP (quan sát «luôn SKIP» vẫn đúng); **136/204 lượt CHOT_HA đạt được về nguyên tắc**; 68/204 lượt không thể đạt vì ngưỡng phiếu > số nguồn của combo hôm đó; chỗ vấp: thiếu cả phiếu lẫn strength 166 · đủ phiếu nhưng thiếu strength 37 · thiếu phiếu nhưng đủ strength 1. Đo lại: `docs/phien_20261206/q10_q11/q11_dot1/do_nguyen_nhan_skip_combo.py`. Quyết định đã dựa vào: Q8 «giữ như nay, không đổi ngưỡng» — **giữ** (đổi ngưỡng là luật mới trên đường đóng băng QD-084, không vì «hằng SKIP»); Q11 mục 14 «vết ghi SKIP cố định» ⇒ đã đổi thành ghi chú **có điều kiện** trong lý do verdict combo (chỉ khi ngưỡng phiếu > số nguồn), cài 07/12 21:18. Chi tiết: sổ rút lại (kho riêng) RL-109.

**Đọc nhanh:** 2 mục **có thể đổi tính toán** (2 · 4 — chỉ ở ca đặc biệt, hôm nay 0 phiếu đổi) · 1 mục **quyền truy cập** (3) · 4 mục chỉ hiển thị (10 · 11 · 12 ·
13 — cần ảnh; 11 đã duyệt) · 8 mục dữ liệu/vết/nhật ký. **Câu hỏi:** anh duyệt cả gói, duyệt từng nhóm (vd trước: dữ liệu/vết/nhật ký + quyền), hay để sau?
Mục 2 và 4 em đề nghị anh xem riêng vì có thể đổi tính toán ở ca đặc biệt.
