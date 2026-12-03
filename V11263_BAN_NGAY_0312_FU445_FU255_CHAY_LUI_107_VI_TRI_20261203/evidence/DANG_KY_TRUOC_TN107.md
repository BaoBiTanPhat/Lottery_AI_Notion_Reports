# ĐĂNG KÝ TRƯỚC — TN-20261203-107VT-MB · chạy lùi MỘT lần phương pháp 107 vị trí MB của owner

> **Đăng ký 03/12/2026 ~10:20 (giờ VN), commit TRƯỚC khi rút và chạy dữ liệu thật.** Cấp phép: **QD-093** — owner 03/12/2026 09:34:05:
> *«4/ chạy lùi kiểm tra so sánh lại xem»* (trả lời câu agent hỏi ~06:56: «Nếu anh muốn câu trả lời dứt điểm cho phương pháp của chính anh,
> anh nói «chạy 107». Em sẽ chạy lùi 2.473 ngày MB một lần, đăng ký trước, không tốn tiền model.»).
> Luật áp: `PRJ-EXPERIMENT-GATE-001` khoản 2 + 5 (QD-085 G1 — ngoại lệ có mã QD) · RM-03 (ngưỡng đăng ký trước) · RM-18 / RM-21 (nền đúng
> từng ngày, VIF đo cho đúng thước) · `PRJ-SELECTION-WINDOW-001` (báo cả TRONG lẫn NGOÀI cửa sổ chọn). Sổ máy: `docs/DANG_KY_THU_NGHIEM.json`.
> Mã: `web/backend/_v11263_thu_nghiem_107_vi_tri.py` — **sửa bất kỳ dòng đặc tả nào sau commit đăng ký = phá đăng ký** (phải ghi lý do, chạy lại toàn bộ).

## 1. Câu hỏi

Phương pháp gốc của anh (đặc tả `archive/docs/Walk-Forward Testing.txt`, trước 18/01/2026 — tách bước B1–B6 ở
`docs/tong_ket_20261129/bao_cao_cuoi/bu/phuong_phap_goc_owner_107_vi_tri.md` §1) có chọn được **1 con lô MB mỗi ngày trúng nhiều hơn
bốc ngẫu nhiên** không — chạy như thật trên toàn bộ dữ liệu MB đã có, mỗi ngày chỉ dùng thông tin có trước giờ chơi.

## 2. Cách chạy (đúng đặc tả, không nhìn trước)

| bước | làm gì | thông tin được dùng cho ngày chơi τ |
|---|---|---|
| B1 | 107 chữ số MB: vị trí 1 = chữ số đầu Giải Đặc Biệt → … → 107 = chữ số cuối Giải bảy thứ 4 (thứ tự ĐB · nhất · nhì · ba · tư · năm · sáu · bảy, trong giải theo thứ tự lưu). Cặp (i, j) ghép chữ số vị trí i rồi j của bảng ngày hôm trước thành con «ij»; cặp TRÚNG ngày t nếu con đó là 2 số cuối của ít nhất một trong 27 giải ngày t | bảng MB các ngày < τ |
| B2 | xếp mọi cặp theo cửa sổ L ngày MB gần nhất **kết thúc ở ngày τ−1** | lô MB các ngày < τ |
| B4 | dãy lọc = đuôi Giải Đặc Biệt + Giải tám của MỌI đài MN và MT ngày τ (xổ trước MB) | MN + MT ngày τ |
| B5 | lấy con của cặp hạng 1 trên bảng ngày τ−1; không lọt dãy thì hạng 2, 3… | — |
| B6 | mỗi ngày tối đa 1 con | — |

«Ngày hôm trước» = ngày MB có kết quả liền trước trong dữ liệu (qua Tết thì nối ngày xổ trước đó). Ngày chơi đầu = ngày MB thứ 91 (để cả 4 cửa
sổ đều đủ dữ liệu) → ngày MB cuối có trong DB lúc rút. Ngày thiếu MN hoặc MT ⇒ không có dãy lọc ⇒ nghỉ (đếm riêng).

## 3. Năm chỗ đặc tả chưa rõ — chạy ĐỦ, một biến thể CHÍNH đăng ký trước

| chỗ chưa rõ | các cách chạy | CHÍNH (lý do) |
|---|---|---|
| (a) cặp có thứ tự? | `tt` i≠j (11.342 cặp) · `nho` chỉ i<j (5.671 cặp) | `tt` — ví dụ của anh «vị trí 1-5 → con 37» là cặp có thứ tự |
| (b) xếp theo gì? | `dem` số ngày trúng trong cửa sổ · `chuoi` chuỗi trúng liên tiếp dài nhất trong cửa sổ | `dem` — dòng 6 «xuất hiện nhiều nhất … sort từ cao đến thấp» và dòng 13 «số ngày Trúng» |
| (c) Top 1–5 không lọt dãy? | `xuong` đi xuống tới con đầu tiên lọt dãy (ngày nào cũng chơi) · `top5` chỉ xét Top 1–5, không lọt thì nghỉ | `xuong` — dòng 38 «lần lượt chọn Top 2,3… cứ các Top này xuất hiện con nào trên xuống dưới» + dòng 39 «Mỗi ngày gõ 1 con» |
| (d) lookback 15-30-60-90 | L15 · L30 · L60 · L90 | L30 — dòng 31 «cứ tạm tính lấy lookback 30 ngày trước» |
| (e) «giá vốn 6,400,000, Trúng 19,950,000» | chỉ để BÁO tiền theo hai cách hiểu: (A) trúng ngày nào trả 19,95 tr ngày đó · (B) mỗi nháy trả 19,95 tr | thước tiền chính = thước dự án (mục 5) |

Hoà điểm khi xếp: điểm chính giảm dần → điểm phụ (cái còn lại của `dem` / `chuoi`) giảm dần → cặp (i, j) nhỏ hơn đứng trước.
**Biến thể CHÍNH: `L30·dem·xuong·tt`.** Tổng **32 biến thể** (4 × 2 × 2 × 2) — không thêm, không bớt sau khi thấy số.

## 4. Đo gì — nền, z, ngưỡng (đăng ký trước, RM-03)

- **Nền từng ngày** = số đuôi khác nhau đã về trong 27 giải MB ngày đó / 100 (~23,7%) — xác suất một con bốc ngẫu nhiên trúng, cùng ngày (RM-21).
- **z** = (số ngày trúng − Σ nền) / √Σ nền(1−nền). Mỗi miền-ngày đúng một con, một miền ⇒ các ngày độc lập dưới giả thuyết không — **VIF = 1
  cho thước này** (không mượn 2,92 hay 0,889 của thước khác — RM-21).
- **Sức mạnh:** nền 0,237 · 1 miền · α 0,05 hai phía · sức mạnh 80% ⇒ chênh nhỏ nhất thấy được **+2,5 điểm** cần **2.318 ngày**
  (đúng công thức cổng `_v11208`); dữ liệu có ~2.387 ngày chơi. **Không trả lời được** câu «có hoà vốn không» (cần +0,42 điểm ⇒ ~221 năm).
- **Phán quyết biến thể CHÍNH** (một phép, không sửa nhiều phép thử):
  - `HON_NEN_CO_DAU_HIEU` khi **z ≥ +1,96 VÀ chênh dương ở CẢ HAI nửa thời gian** (mốc chia = ngày chơi giữa) — vẫn chỉ là *dấu hiệu*, muốn dùng
    phải đo tiến tiếp (owner quyết, mã QD mới);
  - `KEM_NEN` khi z ≤ −1,96;
  - `KHONG_KHAC_NEN` các trường hợp còn lại.
- **31 biến thể phụ:** sửa nhiều phép thử Holm trên cả 32 p hai phía; chỉ nêu biến thể có **p Holm < 0,05 + chênh dương + cả hai nửa dương**.
- **Chẩn đoán (không tính vào phán quyết):** 8 biến thể `khong_loc` (Top 1 không qua dãy lọc — tách riêng tác dụng của bước xếp hạng) và tỉ lệ
  **TRONG cửa sổ chọn** của cặp được chọn so với **NGOÀI cửa sổ** (ngày hôm sau thật) — `PRJ-SELECTION-WINDOW-001`.

## 5. Tiền — chạy như thật, giải phẫu, dải ngẫu nhiên

Thước dự án (`_v11212_tong_ket.py:38–39`): mỗi con MB 50 điểm × 27.000đ = 1.350.000đ/ngày; mỗi nháy trả 50 × 98.000đ ⇒ kỳ vọng −27.000đ/ngày
(−2%). Báo: tiền cộng dồn · theo năm · bỏ 5 / 10 ngày lời nhất · **dải tiền của 2.000 cách bốc ngẫu nhiên 1 con/ngày** trên đúng các ngày
biến thể chính chơi (hạt giống 20261203) — vị trí của phương pháp trong dải đó · biểu đồ tiền cộng dồn. Số của anh (e) báo theo hai cách hiểu.

## 6. So với hệ (mô tả, không phán quyết)

Bạch thủ chính thức MB (`final_bundles`, ~278 ngày từ 28/02/2026): tỉ lệ · nền · z · tiền; và **cùng những ngày đó** phương pháp 107 chính
được bao nhiêu, ngày nào chỉ một bên trúng. n ~278 ⇒ chênh giữa hai bên **chưa được phép kết luận** nếu |z| < 2 (RM-04).

## 7. Kiểm mã trước khi chạy dữ liệu thật (RM-15) — ĐÃ CHẠY

`python web/backend/_v11263_thu_nghiem_107_vi_tri.py --mo-phong` trên kết quả xổ GIẢ LẬP 2.478 ngày (`tn107/mo_phong_out.txt`):
(a) không tín hiệu ⇒ `KHONG_KHAC_NEN` (z −0,98), 0 biến thể qua Holm, cặp Top 1 không lọc L30 trong cửa sổ 56,8% → hôm sau 24,0% (khớp mô phỏng
29/11: 57% → ~24%) · (b) cài tín hiệu cặp 1-5 về lại 50% ⇒ `HON_NEN_CO_DAU_HIEU` (z +5,27, hai nửa +5,45 / +3,73). ⇒ `MO_PHONG_TN107=DAT`.

## 8. Kỳ vọng theo bằng chứng có trước (ghi trước để không đổi giọng sau)

Như bốc ngẫu nhiên: V11212 (0/42 phép khai thác được, T8 «MN ∪ MT ⇒ MB cùng ngày» −0,19% đã loại trừ) · 12 phép gần đều về nền (bản bù 29/11 §3).
Chạy để có câu trả lời DỨT ĐIỂM cho phương pháp của chính anh — kết quả nào cũng báo nguyên văn, kể cả khi trái kỳ vọng.

## 9. Không làm

Không gọi model trả tiền · không ghi DB · không lane · không cron · không đụng đường dự đoán / `final_bundles` · không chạy lại với biến thể
mới sau khi thấy số. Dữ liệu rút một lần từ DB production trên VPS (mở chỉ đọc), lưu kèm sha256 (`tn107/du_lieu_vps.json.gz`).
