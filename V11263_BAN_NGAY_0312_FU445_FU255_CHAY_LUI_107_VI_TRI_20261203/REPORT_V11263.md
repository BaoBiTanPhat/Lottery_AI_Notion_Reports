# V11263 — Ban ngày 03/12: cài FU-445 · FU-255 · chạy lùi phương pháp 107 vị trí MB (đăng ký trước) ⇒ KHÔNG KHÁC NỀN · rà lại đợt tối (03/12/2026)

> Tầng (RM-12): FU-445 · FU-255 **DEPLOYED + RUNTIME_PROVEN** (route thật phục vụ bản mới; khối cảnh báo dựng từ dữ liệu route thật) · TN-107
> **REPORT_PROVEN** (script commit kèm, dữ liệu sha256) · đợt tối **CODE_READY + DRY_RUN** (cài 18:46 — bản sau).

## 1. Tóm tắt

- Owner trả lời 5 câu lúc **09:34:05** ⇒ QD-093: duyệt 3 ảnh · chọn phương án khoá API (kho riêng) · gỡ Diversity Pass ghi ngược · **chạy lùi
  phương pháp 107 vị trí** · đợt tối «kiểm tra, rà soát … đẩy nhanh hơn được thì càng tốt».
- **FU-445** (/du-doan ghi DEGRADED ngày thiếu model) và **FU-255** (khối «Cảnh báo hệ thống» đầu /monitoring) cài 09:54 — tệp tĩnh, **không khởi
  động lại**, 4 bảng khoá không đổi. Quét ngược thấy thêm một mặc định «15» cũ ⇒ vá 10:07.
- **107 vị trí:** biến thể CHÍNH `L30·dem·xuong·tt` (đúng đặc tả B1–B6): 2.379 ngày (27/04/2020 → 02/12/2026), trúng 547 = 22,99% vs nền 23,79% ⇒ chênh -0,80 điểm · z -0,92 · p 0,360 · nửa đầu -1,01 / nửa sau -0,59 điểm ⇒ `KHONG_KHAC_NEN`. Không biến thể nào trong 32 qua sửa nhiều phép thử; số tốt nhất đúng mức may (mục 3). Tiền -168,8 triệu trên
  2.379 ngày — nằm GIỮA dải 2.000 cách bốc ngẫu nhiên.
- **Đợt tối:** rà lại — 9/9 tệp sinh lại đúng sha của bản chạy khô; **không cài sớm hơn 18:46 được** mà không làm hôm nay lẫn hai bản (AI MT 16:42 ·
  MB 17:42 · chốt bundle 15:40 / 16:55 / 17:55 còn chạy). Nối thêm FU-497/224 · một việc khoá quản trị (kho riêng) · FU-517 vào CÙNG lượt khởi động lại.

![Chạy lùi 107 vị trí](evidence/bieu_do_tn107.png)

## 2. Owner yêu cầu gì (nguyên văn + giờ — prompt chính VÀ mọi yêu cầu trong phiên)

| giờ (VN) | nguyên văn |
|---|---|
| 03/12 09:34:05 | *"Cần anh trả lời (ghi số câu cho nhanh) ⏎ 1/ duyệt ảnh nha em ⏎ 2/ok khuyến nghị ⏎ 3/ ok khuyến nghị ⏎ 4/ chạy lùi kiểm tra so sánh lại xem  ⏎ 5/ kiếm tra , rà soát nếu có giá trị và đẩy nhanh hơn được thì càng tốt"* |

(Dòng đầu là tiêu đề mục agent viết ~06:56; owner chép lại rồi trả lời theo số câu.) Không có lời owner nào khác trong phiên tới lúc ghi bản này.

## 3. Đào bới / phát hiện

1. **TN-107 kết quả** — biến thể CHÍNH `L30·dem·xuong·tt` (đúng đặc tả B1–B6): 2.379 ngày (27/04/2020 → 02/12/2026), trúng 547 = 22,99% vs nền 23,79% ⇒ chênh -0,80 điểm · z -0,92 · p 0,360 · nửa đầu -1,01 / nửa sau -0,59 điểm ⇒ `KHONG_KHAC_NEN`. Dữ liệu: MB 2478 ngày (1 bảng hỏng bỏ ra) · MN+MT 13523 dòng đài · dãy lọc trung bình
   10,12 con · 8 ngày thiếu dãy lọc (nghỉ) · sha256 `c31feba1c10b0f74…` · rút 10:11:01, chạy 10:11:21.
2. **Ảo giác chọn (PRJ-SELECTION-WINDOW):** cặp được chọn trúng 51,2% TRONG cửa sổ 30 ngày nó được chọn — ngày chơi thật
   22,99%. Bỏ bước lọc, cặp Top 1: 56,7% → 24,90% (mô phỏng ngẫu nhiên 29/11: 57% → ~24%).
3. **«May nhất trong K» (RM-18), phân tích THÊM sau khi xem số (không phải phép đã đăng ký):** «may nhất trong 40» (100 lượt xổ GIẢ LẬP, cùng 40 biến thể): biến thể tốt nhất trung bình đã tới z 2,02; tốt nhất trong 32 biến thể đúng phương pháp của anh z 2,12 (`L90·chuoi·top5·nho`) bị vượt ở 23% số lượt ⇒ ĐÚNG MỨC MAY; số thật tốt nhất cả 40 z 2,95 (`L30·chuoi·khong_loc·nho` — CHẨN ĐOÁN bỏ bước lọc, KHÔNG phải phương pháp của anh, không nằm trong phép đăng ký) bị vượt ở 5% ⇒ ở RANH GIỚI — không gọi là điểm sáng vì không lặp lại ở biến thể sát bên (chuỗi · không lọc: L15·nho 1,03 · L15·tt 1,36 · L30·tt 0,98 · L60·nho 0,93 · L60·tt -0,37 · L90·nho 1,41 · L90·tt 0,55) (PRJ-EXPERIMENT-GATE-001 khoản 4).
4. **Tiền (thước dự án):** -168,8 triệu vs kỳ vọng -64,2 triệu · z tiền -0,85 · dải 5–95% -271,6 …
   +130,2 triệu · bỏ 5 / 10 ngày lời nhất -235,5 / -287,6 triệu ·
   theo năm: 2020 -37,2 · 2021 +7,2 · 2022 -2,2 · 2023 -70,8 · 2024 -37,9 · 2025 -21,9 · 2026 -5,8 triệu.
5. **So với hệ:** bạch thủ chính thức MB 278 ngày (28/02 → 02/12/2026) 25,18% vs nền 23,78%
   (z 0,55, tiền +2,0 tr); cùng ngày 107 25,90% (tiền +6,9 tr);
   chỉ hệ trúng 46 ngày · chỉ 107 trúng 48 ngày ⇒ **chưa được phép kết luận** bên nào hơn (RM-04).
6. **Số của anh (e):** cách hiểu (A) «trúng ngày nào trả 19,95 tr ngày đó» ⇒ -4312,9 triệu (hoà vốn cần
   32,1% ngày trúng); (B) «mỗi nháy 19,95 tr» ⇒ -2836,7 triệu
   (hoà vốn cần 0,321 nháy/ngày; ngẫu nhiên 0,27).
7. **FU-255:** chú thích ảnh duyệt «8 cảnh báo cũ … về shadow» — thật 5 SHADOW_EVAL_FAIL + 1 PREFLIGHT_FAIL + 2 ROW_DEFICIT; cả 3 cái không phải shadow
   đã hết hiệu lực (meta-learning ra số đủ 3 miền 30/11 → 03/12; 0 cảnh báo cùng loại từ 05/2026). Mức cảnh báo theo mã thật: CRITICAL ≥ một nửa
   roster · WARNING ít hơn · INFO «thiếu đã biết».
8. **FU-445:** quét ngược sau cài (RM-07) — `buildGateBlockedHtml` còn mặc định «15» ⇒ vá (b).
9. **FU-517:** bộ gộp chính thức nhân trọng số phiếu với strength/10 ⇒ 775 lần hạ strength (24/04 → 29/10) đã giảm phiếu của model bầy đàn — tin 06:56
   «không đổi số» chỉ đúng cho số của model. Roster AI hiện 3/miền (đọc hàm thật trên VPS) mà nhánh cần ≥ 4 ⇒ mã chết; gỡ không đổi gì hôm nay.
10. **Đợt tối:** 9/9 tệp sinh lại đúng sha; VPS chạy đúng bản gốc 8/8 (tệp kiểm prompt chỉ có ở máy dev); lịch job hôm nay: AI MN 05:15 (đã chạy) ·
    MT 16:42 · MB 17:42 · chốt 15:40 / 16:55 / 17:55 · kết quả MB 18:30 (xong 18:31) · chấm 18:45 (0,085 giây hôm qua) ⇒ 18:46 là mốc sạch sớm nhất.
11. **Bộ cài tối có lỗi chặn:** hai tệp đã vào git sau lúc chạy khô nhưng chưa có trên máy chủ ⇒ bước 0 sẽ báo «trôi chưa biết» và dừng; trang
    .html sẽ trượt `py_compile` ⇒ đã vá trước giờ cài.
12. Một việc khoá quản trị (kho riêng): bằng chứng không ai dùng + đính chính một bảng liệt kê nội bộ đếm sai 1 mục.

## 4. Hướng xử lý và vì sao chọn

- 107: chạy ĐỦ 32 biến thể cho 5 chỗ đặc tả chưa rõ thay vì hỏi lại owner (owner muốn nhanh) — nhưng chốt TRƯỚC một biến thể CHÍNH + ngưỡng + Holm,
  kiểm mã trên dữ liệu giả lập (cả hai chiều) và commit TRƯỚC khi rút dữ liệu thật ⇒ không thể chọn biến thể đẹp sau khi thấy số.
- FU-445 · FU-255 cài ngay ban ngày vì là tệp tĩnh (route đọc đĩa mỗi lượt) — không khởi động lại, không đổi số.
- Đợt tối KHÔNG cài sớm: cài trước 16:42 thì MN hôm nay chạy prompt cũ, MT/MB prompt mới; bundle chốt chiều nay tắt luật trong khi phiếu AI sáng nay
  dùng luật ⇒ một ngày lẫn hai bản (RM-16). Thay vào đó: làm sẵn mọi bước để 18:46 chạy liền, gộp ba việc mới vào CÙNG một lượt khởi động lại.
- FU-517 gộp vào lượt tối (đã hứa để riêng) vì đo được là mã chết với đội hiện tại — thêm một lượt khởi động lại chỉ thêm rủi ro.

## 5. Đã làm gì (CODE_DID)

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| FU-445 | «✅ Đủ 6/10» ngày thiếu model; mặc định 15 ×3 | «DEGRADED — …»; hết mặc định 15 | 09:54:03 · 10:07:01 | mô phỏng 3/3 · 2/2; route `/du-doan` phục vụ bản mới |
| FU-255 | — | khối «Cảnh báo hệ thống» | 09:54:03 | route thật 2 cảnh báo · khách 401 · ảnh sau cài |
| system_alerts | 8 dòng cũ chưa xử lý | đã xử lý (đúng câu lệnh API) | 09:54:09 | giữ bản dòng cũ (kho riêng) · còn mở đúng 18 · 19 |
| TN-107 | chưa kiểm đúng đặc tả | `KHONG_KHAC_NEN` | đăng ký 83611c7 → chạy 10:11 | mô phỏng 2 chiều · Holm · may nhất trong K |
| đợt tối | 10 tệp | 22 tệp (thêm FU-497/224 · khoá quản trị · FU-517) | chạy khô lại 10:13–10:24 | sha tái lập · probe sau cài chạy thử 4/4 · 11/11 |
| sổ | — | QD-093 · mục đăng ký TN-107 · dòng sổ tương tác 09:34:05 | 10:0x | `kiem_qd093.py` thử chặn 4/4 · sổ 0 TRÔI |

PID **2334596** giữ nguyên cả ngày tới lúc ghi bản này · 4 bảng khoá trước = sau (cùng mốc id).

## 6. Cổng kiểm

`kiem_qd093.py` QD093_DAT + thử chặn 4/4 · `_v10920_decision_ledger.py` 0 TRÔI (sau đồng bộ DB 09:43, không còn phép «không kết luận được») ·
`_v11208` sạch với mục đăng ký mới (n cần 2.318 ngày, có owner_duyet QD-093) · commit đăng ký `83611c7` qua cổng commit · `MO_PHONG_TN107=DAT` ·
`sua_fu255` mô phỏng 4/4 · `sua_fu445` 3/3 · `sua_fu445b` 2/2 · đợt tối sinh lại 9/9 sha · `sua_fu517` chạy khô · cổng báo cáo ① ② (chạy sau ghi).

## 7. Vướng vấp

- Cổng khung giờ của bộ cài chặn lúc 10:04 và 10:05 (phút :04–:06 cấm) — đúng thiết kế; cài lại 10:07:01.
- Phép kiểm của FU-517 tự đếm chữ trong chú thích mới (chú thích chứa nguyên câu SQL) ⇒ sửa câu chữ chú thích, không nới phép kiểm.
- Vá biểu đồ bằng heredoc làm hỏng chuỗi xuống dòng (đã có ghi nhớ) ⇒ viết tệp vá riêng; phông chữ thiếu ký tự ngôi sao ⇒ đổi «← CHÍNH».
- `os.path.relpath` lỗi khác ổ đĩa trong kịch bản sửa; biểu đồ lần đầu cắt tiêu đề, đè chú thích ⇒ sửa, xem lại ảnh.

## 8. Gỡ về

FU-445 · FU-255: chép bản sao trước khi đè (giữ trên máy chủ) về chỗ cũ — tệp tĩnh, không cần khởi động lại; system_alerts: đặt lại `resolved = 0`
cho 8 id (bản dòng cũ giữ ở kho riêng). TN-107: không có gì để gỡ (chỉ đọc). Sổ: `git revert`. Đợt tối: theo bản cài.

## 9. Theo dõi tiếp

- **18:46 hôm nay:** đợt tối mở rộng (FU-300/14b · 14c · FU-337 · FU-461 · FU-413 · FU-497/224 · khoá quản trị · FU-517) — bản kế.
- 20:45: lượt cron FU-474 ghi MT/MB PASS · 05/12 sau MB 17:31: đọc FU-486 (LSTM) · ~09/12: FU-462 · FU-516 (3 model còn ACTIVE không ai gọi) ·
  FU-454 (07/12) · FU-474 (1) · FU-482 · FU-508 · FU-504 · FU-434.
- Hai panel /monitoring dữ liệu đứng (anti-trap 29/11 · gan hội tụ 27/11) — gửi ảnh đề xuất gỡ sau đợt tối.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | mục 2 (09:34:05) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | FU-445 · FU-255 trên route thật · TN-107 trên dữ liệu VPS · đợt tối chạy khô lại | `evidence/` |
| `DOC_SAID` | chú thích ảnh FU-255 «8 cảnh báo … shadow» · tin 06:56 «FU-517 không đổi số» | V11262 `evidence/anh_fu255.png` · tin owner |

**Lệch giữa các lớp:** `DOC_SAID` (ảnh FU-255: 8 cảnh báo shadow) ≠ `CODE_DID` (5 shadow + 3 loại khác) — đính chính ở đây; `DOC_SAID` (FU-517 «không đổi
số») ≠ `CODE_DID` (bộ gộp dùng strength/10 làm trọng số) — đính chính. Không lệch `OWNER_SAID` ↔ `CODE_DID`.

TanPhatAI cần làm: ghi QD-093 (duyệt 3 ảnh · khoá quản trị phương án A · gỡ ghi ngược Diversity Pass · chạy lùi 107 một lần); FU-445 · FU-255 CLOSED_PASS; FU-518 (TN-107) CLOSED — phương pháp 107 vị trí: `KHONG_KHAC_NEN`, không mở tiếp (QD-085 G1); FU-497 · FU-224 · FU-517 cài tối 03/12; theo dõi bản cài tối và ba đính chính ở mục 3 (ảnh FU-255 · FU-517).
