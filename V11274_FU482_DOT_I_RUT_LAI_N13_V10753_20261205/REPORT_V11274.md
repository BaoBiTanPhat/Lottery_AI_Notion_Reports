# V11274 — FU-482 đợt I: rút lại tại chỗ gốc RL-098 — V10753 «MB prior_region +7,5pp» · «cỗ máy song-thủ +102M» (05/12/2026)

> Phiên: 05/12/2026 ~07:38 → ~07:55 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Ngày 26/06 hệ đổi bộ chọn bạch thủ OFFICIAL theo «cách tốt nhất từng miền» (V10753: MB prior_region 31,2% so với 23,7%) rồi gắn khung «khuyến nghị
chơi» với các con số tiền 119 ngày (MN +45,6M · MT song thủ +102,1M — «cỗ máy lời» · MB +30,4M). Tất cả là số trong mẫu — cách được chọn vì đẹp nhất
trên chính cửa sổ đo. Đo tiến theo nhãn ghi đè: MB prior_region **13,9% so với nền 23,8%** (36 ngày, −24,1 triệu); MT nt_consensus −45,0 triệu;
song thủ official MT 158 ngày **−59,1 triệu**. Rút lại tại 11 chỗ gốc (RL-098). MB / MT đã tắt từ 01/08; MN specialist còn bật (không có
lợi thế đo được, FU-183 theo dõi). Câu «cỗ máy lời +102M» không còn hiện trên trang nào (V11221 G4).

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
| RL-098 | N13-V10753 | «MB prior_region 31.2% vs 23.7% (+7.5pp) · bền 30/60/90/full» · «MN specialist 52.7% vs 44.9%» · «Net 119d: MN +45.6M · MT nt_consensus song-thủ **+102.1M** · MB +30.4M» · «**bảo vệ cỗ máy song-thủ +105.7M**» · «tối ưu gần hết phần ăn được (proven +45M/+102M/+30M/119d)» · «BT chooser deploy V10753 hôm nay là ĐÚNG — tiền xác nhận» (V10753 → V10753.4, 26/06/2026) | số TRONG MẪU. Đo tiến theo nhãn ghi đè official: **MB prior_region 36 ngày 13,9% vs nền 23,8%, z −1,40, −24,1tr** · MN specialist 175 ngày 45,1% vs nền 43,0%, z +0,58, −14,8tr · MT nt_consensus 61 ngày 29,5% vs nền 35,1%, z −0,93, −45,0tr — `docs/tong_ket_20261129/phuong_phap/pp04_tinh.py` (+ `out_pp04.txt`); song thủ official MT 158 ngày **−59,1tr, ROI −8,6%** (RL-059 · `docs/g2_20261129/dot2b/scripts/pq_v10737.py`) | V10753 đổi bộ chọn bạch thủ OFFICIAL: MB prior_region (tắt 01/08) · **MN specialist CÒN BẬT** (không có lợi thế đo được — FU-183 đọc lại 26/02/2027) · MT nt_consensus (tắt 01/08); V10753.2 `PLAY_RECOMMENDATION` + khung «KHUYẾN NGHỊ CHƠI» /du-doan — thôi gọi từ V11221 G4 (QD-089) |

1. Rà IV.b ghi V10753 «chưa có số đúng dẫn được» — số đúng THẬT RA đã có trong kết quả đúc kết 29/11 đã commit: `out_pp04.txt` (do `pp04_tinh.py` tính
   theo nhãn ghi đè official, nền từng ngày, lọc giờ §55): MB prior_region 06/06 → 11/07 n 36 · 13,9% vs 23,8% · z −1,40 · −24,1tr (z −1,52); MN specialist
   12/05 → 25/11 n 175 · 45,1% vs 43,0% · z +0,58 · −14,8tr; MT nt_consensus 12/05 → 11/07 n 61 · 29,5% vs 35,1% · z −0,93 · −45,0tr.
2. Song thủ official MT: `out_pq_v10737_chot.txt` dòng «MT OFF_LO2 158 … −59,1tr … ROI −8,6» — cùng họ số «+102,1M / +105,7M» (RL-059 đã rút bản +109,8M V10737).
3. Trạng thái bộ ghi đè hiện tại: `_v10640_official_perslice_override.py` MN specialist BẬT · MT / MB TẮT — băm tệp khớp máy chủ (RM-13).
4. `PLAY_RECOMMENDATION` (main.py) chỉ được đọc ở endpoint `/api/admin/play-recommendation`; nơi gọi duy nhất `loadPlayReco` trên /du-doan đã chú thích từ
   V11221 G4 (QD-089, 01/12) ⇒ chuỗi «cỗ máy lời +102M» là mã ngủ — không sửa lúc này (QD-086 C12: chỉ sửa mã ở cửa sổ bảo trì / khi có sự cố).
5. `git grep` hai kho: chỗ gốc RL-098 — CHANGELOG § V10753 / V10753.2 / V10753.4 · SSOT § V10753 + V10753.2 · sổ lưu trữ FU-V10753 · kho công khai
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
6. Dấu hiệu sổ chọn hẹp: «cỗ máy song-thủ +105.7M» · «cỗ máy song-thủ đang lời (+105.7M)» · «proven +45M/+102M/+30M» · «tối ưu gần hết phần ăn được
   (+45M/+102M/+30M» · «prior_region 31.2%». KHÔNG dùng «cỗ máy lời (+102M)» — chuỗi có trong bản tổng kết và thiết kế đã công bố.

## 4. Hướng xử lý và vì sao chọn

Rút nguyên văn tại chỗ gốc, số đúng lấy từ kết quả đo tiến ĐÃ commit (không dựng phép mới — QD-085 G1). Không sửa mã `main.py`: chuỗi không còn hiển
thị, sửa mã phải đi cửa sổ bảo trì (QD-086 C12). Ghi rõ MN specialist còn bật để người đọc không tưởng mọi lớp V10753 đã tắt.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu482/rut_lai_n13.py` — RL-098: 6 ghi chú kho riêng + 5 kho công khai, sổ rút lại 97 → 98; kiểm nguyên văn dòng kết quả
  `out_pp04.txt` · `out_pq_v10737_chot.txt` · cấu hình `_v10640` · hai dòng chú thích `loadPlayReco` trước khi ghi.
- `docs/phien_20261205/fu482/thu_chan_n13.py` (+ `thu_chan_n13_out.txt`) — thử hai chiều cổng `_v11085`.
- Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    thu_chan_n13.py         THU_CHAN_N13=DAT · bản HEAD chưa chèn bị chặn (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH · 4 tệp
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 4 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11274_*.txt`.

## 7. Vướng vấp

- Số dòng CHANGELOG trong bản rà 02/12 (:22153 …) đã trôi vì các bản mới chèn lên đầu — tìm lại theo tiêu đề § V10753, không theo số dòng.
- Bản rà ghi V10753 «chưa có số đúng» — thật ra số đã có trong `out_pp04.txt` (đúc kết 29/11), chỉ chưa được nối vào N13.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N15-B8 (chưa có kết quả đúng 9 ô đã đăng ký — phải đo riêng) · N9 (số «27 bảng · 131,1 MB · 13 bảng sót · 8,17 MB» của bản 26/11 chưa có kết quả đã commit; thước «ngừng ghi >90 ngày» của bản 21/08 chưa có phép đo tái lập) · NOT_READY N10 («next-day MN→MT +24,29 / +21,61pp» chưa đo lại đúng định nghĩa V94).
- **FU-183**: MN specialist còn bật — đọc lại 26/02/2027.
- **Cửa sổ bảo trì (QD-086 C12)**: gỡ chuỗi `PLAY_RECOMMENDATION` «cỗ máy lời +102M» trong `main.py` (mã ngủ).
- **FU-486** 17:45 hôm nay · **FU-520** lượt tối 20:35 hôm nay · **FU-521** chờ owner duyệt ảnh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | MB prior_region 13,9% vs 23,8% (36 ngày) · song thủ official MT −59,1tr · `_v10640` MN bật / MT, MB tắt | `out_pp04.txt` · `out_pq_v10737_chot.txt` · `_v10640` |
| `DOC_SAID` | «prior_region 31.2% (+7.5pp) bền» · «cỗ máy song-thủ +105.7M» · «+45M/+102M/+30M» | CHANGELOG § V10753… · kho công khai V10753_* |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-098).

TanPhatAI cần làm: thêm RL-098 vào sổ rút lại của TanPhatAI (98 mục); ghi việc gỡ chuỗi `PLAY_RECOMMENDATION` vào danh sách cửa sổ bảo trì; theo dõi FU-482 phần còn lại N15-B8 · N9 · N10 (hạn 06/12).
