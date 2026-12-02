# V11258 — FU-482 đợt G: rút lại tại chỗ gốc RL-092 — «28 BH-pass rules» / lift «+13,0x pp ✅» (02/12/2026)

> Phiên: 02/12/2026 ~19:40 → ~20:00 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu)

## 1. Tóm tắt

Đầu tháng 6 hệ «tìm ra» 28 luật chéo miền «BH-pass», mỗi luật hơn nền khoảng +13 điểm với p < 0,0001, và gọi đó là «baseline thực sự». Con số +13 là số TRONG
MẪU tính với nền sai (trung bình mỗi ngày, không hiệu chỉnh cụm); nền đúng trong mẫu chỉ +4 điểm, và đo tiến từ 03/06 tới 29/11 gộp 28 luật: 60,0% so với nền
60,4% — không khác ngẫu nhiên, không luật nào đạt z ≥ +1,96. Rút lại tại 8 chỗ gốc (3 kho riêng · 5 kho công khai). Không quyết định nào trong sổ dựa vào.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-092 | N15-B3 | «28 BH-pass rules (temporal-clean, 7 invalid removed)» · «Vẫn còn 232 BH-pass cells + 28 forward audit rules hợp lệ làm baseline thực sự» · lift từng luật «+13,0x pp · p<0,0001 · ✅» (V10636 → V10669, 01–02/06/2026) | lift +13,0 điểm là số TRONG MẪU với nền kiểu cũ (TB mỗi ngày, nhị thức, không hiệu chỉnh cụm: 64,0% vs 51,0%); nền đúng trong mẫu +4,0 điểm; **đo tiến 03/06 → 29/11 gộp 28 luật 60,0% vs nền 60,4% (−0,4 điểm, z cụm −0,22), 0/28 luật z ≥ +1,96** — `docs/tong_ket_20261129/quy_luat/q05_luat_tu_ket_qua.py` (+ `q05_out.txt`) | không quyết định nào trong sổ (sổ đo tiến V10636 «NOT live») |

1. `q05_out.txt` (đúc kết 29/11, đã commit): lịch sử nền kiểu cũ 64,0% vs 51,0% (+13,0 · z +26,02, không hiệu chỉnh cụm) · lịch sử nền từng ngày 64,0% vs 59,9%
   (+4,0 · z cụm +8,06 — vẫn trong mẫu) · đo tiến 03/06 → nay 60,0% vs 60,4% (−0,4 · z cụm −0,22) · số luật đo tiến z > 0: 14/28, z ≥ +1,96: 0, z ≤ −1,96: 2.
2. Rà IV.b ghi câu «28 luật +13,0» không phải nguyên văn ⇒ rút đúng các câu đã công bố, tìm bằng `git grep` ở hai kho.
3. Sổ quyết định: không mục nào nhắc V10636 / BH-pass / forward audit ⇒ phần «quyết định đã dựa vào» ghi «không có».
4. `_v11088 --tep` và `_v11085 --tep` chạy trước trên 4 tệp công khai sẽ chèn — sạch; chạy khô lại sau khi ghi sổ (dấu hiệu mới) — sạch.
5. B8 (cùng nhóm N15) CHƯA rút: chưa có kết quả đúng 9 ô đã đăng ký (mới có gộp 11 ô) — phải đo riêng.

## 4. Hướng xử lý và vì sao chọn

Rút nguyên văn tại chỗ gốc, không rút con số do người soát tự gộp. Dấu hiệu chọn hẹp (ba cụm câu) để không đụng tệp bằng chứng của đợt soát 29/11. Bảng lift từng
luật (V10668 · V10667) gắn một ghi chú đầu bảng thay vì từng dòng.

## 5. Đã làm gì (CODE_DID)

`web/backend/_v11258_rut_lai.py` — RL-092: 8 ghi chú + sổ rút lại 91 → 92. Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    _v11085 trên bản đã chèn (4 tệp công khai): PRJ_RETRACTION=SACH
    _v11088 --tep (trước khi chèn): PRJ_WINDOW=SACH

Bằng chứng: `evidence/rl_092.json` · `evidence/q05_out.txt`.

## 7. Vướng vấp

Không áp dụng.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N13-V10753 (chưa có số đúng dẫn được) · N15-B8 (chưa có kết quả đúng 9 ô đã đăng ký — phải đo riêng) · N5 (bản JSON 30/05 chưa commit; câu «không tái lập» của IV.b phải sửa) · N9 (một phần số chưa có kết quả đã commit) · NOT_READY N10 · câu RM-21 ở 6 tệp luật (owner ký — FU-481 câu 22).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | đo tiến 28 luật: −0,4 điểm, z −0,22 | `evidence/q05_out.txt` |
| `DOC_SAID` | «28 BH-pass rules … baseline thực sự» · lift +13,xx pp ✅ | báo cáo công khai V10667 / V10668 / V10669 · CHANGELOG § V10636 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-092).

TanPhatAI cần làm: thêm RL-092 vào sổ rút lại của TanPhatAI (92 mục); theo dõi FU-482 phần còn lại (hạn 06/12).
