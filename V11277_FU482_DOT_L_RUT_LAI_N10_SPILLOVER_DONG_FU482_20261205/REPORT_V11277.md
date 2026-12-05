# V11277 — FU-482 đợt L: rút lại tại chỗ gốc RL-101 — spillover V94 «edge mạnh nhất hệ thống»; FU-482 ĐÓNG (05/12/2026)

> Phiên: 05/12/2026 ~08:08 → ~08:25 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Tháng 5 hệ ghi «rò rỉ chéo miền» (spillover): số dự đoán trượt ở miền Nam ra ở miền Trung cùng ngày +13,70 điểm, hôm sau +24,29 điểm — «edge mạnh nhất hệ
thống». Đo lại đúng định nghĩa trên DB dịch vụ: trong chính cửa sổ đã nhìn (≤ 08/05, chỉ 21 lượt) «lợi thế» hiện ra (+18,3 điểm); NGOÀI cửa sổ (09/05 → 04/12,
119 lượt) **−2,4 điểm, z −0,54**, hôm sau −0,2 điểm — không khác ngẫu nhiên. Đúng mẫu PRJ-SELECTION-WINDOW-001. Rút lại tại 19 chỗ gốc (RL-101).
Số này chưa từng vào đường chính thức (chỉ bảng bóng — đã dừng). Với RL-101, **FU-482 ĐÓNG**: đủ 17 đề xuất rút lại của tổng kết V11218. Mở **FU-522**: trang
/monitoring vẫn hiện dòng «CROSS_REGION_LEAKAGE · P0 · +13,70pp» — đổi chữ cần anh duyệt ảnh (gộp với FU-521).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02:06 | *"8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết"* (QD-086; C8 duyệt miễn trừ hẹp cho ghi chú rút lại) | XÁC_NHẬN |
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới từ 04/12 19:48:32 (QD-095) tới lúc ghi bản này. Việc theo FU-482 (hạn 06/12).

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-101 | N10 | «Cross-region spillover CONFIRMED … 30d aggregate MN→MT +13.70pp, MN→MB +12.78pp, MT→MB +6.32pp» · «Cross-region next-day MN→MT 60d/90d +24.29/+21.61pp — edge mạnh nhất hệ thống» · «Strongest single edge in entire system» · «MN→MT next-day là edge mạnh nhất» · «CONFIRMED SHADOW_ONLY + HIGH_IMPACT_ON_ACCURACY» (V94 / V94.1 / V98, 05/2026) | đo trong chính cửa sổ đã nhìn, nhóm ~19–21 lượt, nền trung bình. Đo lại đúng định nghĩa trên DB dịch vụ (bạch thủ official trượt ở nguồn, tạo trước hạn §55, nền từng ngày; tách trong / ngoài cửa sổ chọn theo PRJ-SELECTION-WINDOW-001): TRONG cửa sổ V94 MN→MT n 21 · +18,3 điểm (z +1,79); **NGOÀI cửa sổ MN→MT n 119 · 32,8% vs nền 35,1% (−2,4, z −0,54) · MN(D)→MT(D+1) n 118 · −0,2 (z −0,04) · MN→MB n 119 · +1,3 (z +0,34)**; V11212 T8 (số đã xổ MN ⇒ MT, 2.392 ngày) −0,41% — `docs/phien_20261205/fu482/n10_spillover.py` | V94.1 3 bảng bóng spillover-aware + bộ theo dõi rò rỉ + tài liệu doctrine (chỉ bóng; job `v94_safe_batch` không đăng ký từ V11221 G4); FU-164 (huỷ) · FU-165 · FU-167 (đề xuất đổi doctrine Anti-Trap — đóng, chưa thi hành); V98 C6. Không vào đường chính thức |

1. Định nghĩa V94 (`docs/CROSS_REGION_LEAKAGE_DOCTRINE.md` §1): «When predictions LOSE in a "src" region …, the same tail has elevated probability of appearing in
   actual prizes of "dst" regions later in the same day or the next day»; bảng 30 ngày MN→MT 47,37% vs 33,67% (≈ 9/19 lượt); §1.3 «MN(D) BT-LOSE → MT(D+1)» 60d
   +24,29 · 90d +21,61 — «Strongest single edge in entire system».
2. `n10_spillover.py` (DB dịch vụ, chỉ đọc; tách trong / ngoài cửa sổ V94 theo PRJ-SELECTION-WINDOW-001): bạch thủ official 745 miền-ngày (2026-03-30 → 2026-12-05) · bỏ: tạo/sửa sau hạn §55 96 · rỗng 0.
   Kết quả đủ bốn hướng × trong / ngoài cửa sổ × đối chứng ở `evidence/n10_spillover_out.txt`. Ngoài cửa sổ: MN→MT −2,4 (z −0,54) · MN→MB +1,3 (z +0,34) ·
   MT→MB +2,9 (z +0,81) · MN(D)→MT(D+1) −0,2 (z −0,04); đối chứng «trúng ở nguồn» cũng không khác nền.
3. Lượt đo đầu lọc theo `updated_at` ⇒ loại 840 / 841 dòng — `updated_at` của `final_bundles` đổi sau giờ xổ (chấm trạng thái), không phải lúc đổi số; sửa theo
   luật pp04 «bản cuối TẠO ≤ hạn §55» (loại 96 dòng tạo muộn).
4. V11212 T8 (số đã XỔ ở MN ⇒ MT cùng ngày, 2.392 ngày, đăng ký trước): −0,41% [−1,81%; +0,99%] — một thước khác (số xổ, không phải số dự đoán trượt), cùng
   hướng kết luận.
5. Quyết định đã dựa vào: V94.1 (08/05) 3 bảng bóng + job `v94_safe_batch` 19:18 — nằm trong «17 job thử nghiệm KHÔNG đăng ký» từ V11221 G4 (journal khởi động
   04/12 21:44); FU-164 `CANCELLED` · FU-165 / FU-167 `CLOSED` (đề xuất đổi doctrine Anti-Trap chưa thi hành); V98 C6 nhãn «CONFIRMED SHADOW_ONLY +
   HIGH_IMPACT_ON_ACCURACY».
6. Mã còn chép số đã rút: `_v98_command_center.py:176–179` (dòng CROSS_REGION_LEAKAGE P0) — `monitoring.html` vẽ cột `ref` của `/api/admin/v98-command-center`
   ⇒ ĐANG HIỂN THỊ cho admin; `main.py` `PLAY_RECOMMENDATION` «cỗ máy lời (+102M)» (RL-098) — không trang nào gọi. ⇒ FU-522.
7. Chỗ gốc RL-101 (`git grep` hai kho): xem bảng mục 5 CHANGELOG — 10 chỗ kho riêng · 9 chỗ kho công khai; `docs/AUTOMATION_STATE.json` (JSON) không gắn được.

**FU-482 — năm đợt ngày 05/12:**

| đợt | V | N | RL | ghi chú (riêng + công khai) |
|---|---|---|---|---|
| H | V11273 | N5 MB «số nóng» «edge thật duy nhất» + câu «không tái lập» của tổng kết | RL-096 · RL-097 | 12 + 12 |
| I | V11274 | N13-V10753 «MB prior_region +7,5pp» · «cỗ máy song-thủ +102M» | RL-098 | 6 + 5 |
| J | V11275 | N15-B8 V10687 «Tín hiệu CÓ thật … STRONG» | RL-099 | 1 + 3 |
| K | V11276 | N9 kiểm kê 21/08 «424 job · 16 bảng · 6,5 MB» + bộ số 26/11 | RL-100 | 7 + 6 |
| L | V11277 | N10 spillover V94 «edge mạnh nhất hệ thống» | RL-101 | 10 + 9 |

## 4. Hướng xử lý và vì sao chọn

Đo lại bằng bạch thủ official vì đó là thước sạch nhất và đúng thứ câu «next-day» nói tới; số V94 gộp số bầy AI / no-token không có kết quả đã commit để dựng
lại. Tách trong / ngoài cửa sổ vì chính câu hỏi là «lợi thế có phải do cách chọn cửa sổ không» — kết quả trả lời thẳng. Không đổi giao diện /monitoring dù
nó hiện số đã rút: đổi chữ giao diện phải có ảnh duyệt (QD-086 C4) ⇒ FU-522, gộp ảnh FU-521.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu482/n10_spillover.py` (+ `n10_spillover_out.txt` · `n10_spillover.json`) — đo lại trên DB dịch vụ, chỉ đọc.
- `docs/phien_20261205/fu482/rut_lai_n10.py` — RL-101: 10 ghi chú kho riêng + 9 kho công khai, sổ rút lại 100 → 101.
- `docs/phien_20261205/fu482/thu_chan_n10.py` (+ `thu_chan_n10_out.txt`) — thử hai chiều cổng `_v11085`.
- FU-482 → `CLOSED_PASS`; FU-522 mới. Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    n10_spillover.py        KQ_N10: NGOÀI cửa sổ V94 — MN→MT cùng ngày (BT trượt) n 119 · 32.8% vs nền 35.1% · -2.4 điểm · z -0.54 | MN(D)→MT(D+1) n 118 · 34.7% vs nền 34.9% · -0.2 điểm · z -0.04
    thu_chan_n10.py         THU_CHAN_N10=DAT · bản HEAD chưa chèn bị chặn 4 chỗ (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 8 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11277_*.txt`.

## 7. Vướng vấp

- Lọc theo `updated_at` loại gần hết dữ liệu — sửa theo luật pp04 (giờ TẠO), ghi vào docstring phép đo.
- Thử hai chiều chạy sau khi ghi (bài học đợt K).

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-522** (mới, hạn 10/12): đổi dòng CROSS_REGION_LEAKAGE P0 trên /monitoring + chuỗi PLAY_RECOMMENDATION — chờ owner duyệt ảnh (gộp FU-521).
- **FU-521** (hạn 10/12): chờ owner duyệt ảnh giao diện QD-095.
- **FU-486** 17:45 hôm nay · **FU-520** lượt tối 20:35 hôm nay.
- Cổng `_v11085`: chữ khoá «KHÔNG PHẢI» quá rộng (V11275) — ghi nhận.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | ngoài cửa sổ V94: MN→MT −2,4 (z −0,54) · hôm sau −0,2 (z −0,04); /monitoring còn hiện dòng P0 +13,70pp | `evidence/n10_spillover_out.txt` · `_v98_command_center.py:176–179` |
| `DOC_SAID` | «Cross-region spillover CONFIRMED» · «edge mạnh nhất hệ thống» · «Strongest single edge» | CHANGELOG § V94 · CROSS_REGION_LEAKAGE_DOCTRINE · kho công khai V98 / V66 / V67 / V74 / V11041 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-101); giao diện /monitoring còn hiện số đã rút — FU-522.

TanPhatAI cần làm: thêm RL-101 vào sổ rút lại của TanPhatAI (101 mục); đánh dấu FU-482 ĐÓNG; thêm FU-522 (hạn 10/12, chờ owner duyệt ảnh cùng FU-521).
