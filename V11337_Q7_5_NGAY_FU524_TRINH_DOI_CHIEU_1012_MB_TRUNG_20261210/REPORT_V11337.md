# V11337 — Tối 10/12: Q7 lượt 10/12 + cộng dồn 5 ngày 06 → 10/12 (15 miền-ngày) ⇒ trình anh FU-524; đối chiếu kết quả 19/11 → 10/12 với từng nguồn — kết quả lưu hôm nay của cả ba miền khớp hai nguồn, chỉ còn 2 ô sai đã biết; bạch thủ MB 10/12 trúng, chuỗi trắng 9 ngày dừng (10/12/2026)

> Phiên: 10/12/2026 18:38 → 18:59 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (DB máy chủ chỉ đọc · bản chép đồng bộ 18:48 · trang công khai tải bằng đúng hàm của bộ cào · phát lại trên bản chép, không gọi AI, không gọi mạng). Không sửa mã, không đổi số / chấm / quyền / giao diện.

## 1. Tóm tắt

- **Q7 (FU-524) đủ 5 ngày 06 → 10/12 — 15/15 miền-ngày qua bước 0** (combo phát lại = combo đã lưu · bundle phát lại = FINAL đã lưu):
  - tắt **PHASE 6**: đổi combo **0/15** · FINAL 0/15;
  - tắt **Knowledge Weights**: combo **1/15** (MN 10/12 — ngày KW áp lệch «ai_boosted», ['95', '63'] → ['95', '14']) · FINAL **0/15**;
  - tắt **nóng/lạnh**: combo **9/15** (MN 5/5 · MT 2/5 · MB 2/5) · ≥ 1 thẻ FINAL **3/15** (mỗi miền 1) · bạch thủ **0/15**; tắt cả ba = tắt nóng/lạnh 15/15.
  - ⇒ trình anh **FU-524**: (A) gỡ cả ba lớp — em khuyến nghị · (B) giữ · (C) gỡ một phần.
- **Đối chiếu kết quả 19/11 → 10/12 với từng nguồn** (145 dòng, gồm hôm nay cả ba miền): chỉ còn **2 ô sai đã biết** (19/11 MT Bình Định ĐB · 21/11 MN Bình Phước G3); **0 ô** hai nguồn lệch nhau; phép thử ca 19/11 bắt được. Kết quả lưu hôm nay của MN · MT · MB khớp hai nguồn — kể cả 3 số ĐB MT (796660 · 175909 · 326244) mà prompt AI MB 17:30 đã dùng.
- **Tiền tới 10/12 (thước G6):** bạch thủ MB hôm nay **78 TRÚNG** (+3,5tr), lô 2 78-49 trúng, /choi trúng ⇒ chuỗi bạch thủ MB trắng **dừng ở 9 ngày**. Bạch thủ MB 132 ngày **+22,7tr** (z +0,90). MN · MT hôm nay trượt bạch thủ. Mọi khung vẫn trong dải may rủi — một ngày trúng cũng không nói gì về lâu dài, như chín ngày trượt trước đó.

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới sau 10/12 ~09:45. Làm tiếp:

- 10/12/2026 ~09:45: *"Còn gì nữa xử lý tiếp đi, MN và MT thấy mấy ngày qua có vẻ khởi sắc tý nhưng vẫn kiểm soát kiểm tra đặt biệt có sự xác nhập tỉnh thông tin này em tự tra cứu trên mang  nên việc đài , thứ, tên đài , tỉnh  có sự thay đổi  em cần xem kỹ nha em. Còn MB thì quá tệ lose liên tục cần xem thật kỹ lại đang sai sót ở đâu"*
- Q7 (FU-524) là phần đo đã hẹn từ 06/12 (bảng quyết định FU-524, V11281 · V11291).

## 3. Đào bới / phát hiện

1. **Q7 lượt 10/12** (`q7/trich_lw.py 2026-12-10` 17:46 · đồng bộ DB 18:48 · `q7/p2_q7.py 2026-12-10` 18:49; mã khớp máy chủ 18/18; gọi AI 0 · gọi mạng 0):
   - Bước 0 (a) combo phát lại = combo đã lưu và (b) bundle phát lại = FINAL đã lưu: **3/3**.
   - KW lúc chạy: MN «ai_boosted» ⇒ ÁP LỆCH (số chỉ-ML ×0,43 · số có AI ×1,71) · MT «normal» ⇒ đồng dạng ×1,80 (không đổi thứ hạng) · MB «ai_penalized» ⇒ không áp (hệ số 1,05).
   - MN: tắt KW ⇒ combo ['95', '63'] → ['95', '14']; tắt nóng/lạnh ⇒ ['81', '66'] (3,2 → 3,5); FINAL (BT 66 · lô 2 66-81) không đổi ở mọi kịch bản.
   - MB: tắt nóng/lạnh ⇒ ['49', '78'] → ['78', '49'] — **chỉ đổi thứ tự** + strength 4,8 → 5,1; FINAL (BT 78) không đổi. MT: không kịch bản nào đổi gì. Tắt PHASE 6: không đổi 3/3.
2. **Cộng dồn 06 → 10/12** (tính lại bằng máy từ 5 tệp `q7/q7_tom_tat_2026-12-DD.txt`; 4 ngày đầu ra đúng số V11333 đã công bố — RM-11):
   - 15/15 qua bước 0 · PHASE 6: combo 0/15, FINAL 0/15 · KW: combo 1/15, FINAL 0/15 · nóng/lạnh: combo 9/15 (MN 5/5 · MT 2/5 · MB 2/5), ≥ 1 thẻ FINAL 3/15 (MN 1 · MT 1 · MB 1), bạch thủ 0/15 · tắt cả ba = tắt nóng/lạnh 15/15.
   - Ngày KW áp lệch thật (MN 06 → 10/12): tắt KW đổi combo 1/5, FINAL 0/5 — n = 5, **chưa được phép kết luận** (RM-04).
   - Đây là **mức thay đổi**, không phải đánh giá có lợi hay hại (QD-085 G1).
3. **Đối chiếu nguồn 19/11 → 10/12** (`chi_thi_1012/doi_chieu_nguon_1911_1012.py` — chạy NGUYÊN `doi_chieu_nguon_ket_qua.py` của V11335 trên cửa sổ mới, đổi tên tệp kết quả để không đè tệp 131 ngày):
   - DB máy chủ chỉ đọc 145 dòng · 66 (ngày, miền) · 198 trang tải bằng hàm production (minhngoc · xskt · xsdp; xsdp không phân tích được 64 trang như V11335).
   - Độ phủ: MN 65 đài-ngày 2 nguồn + 4 một nguồn · MT 3 ba nguồn + 48 hai nguồn + 3 một nguồn · MB 1 ba nguồn + 21 hai nguồn.
   - `DB_LECH_DA_SO` 2 (đúng 2 ô đã có trong FU-539) · `DB_LECH_1_NGUON` 0 · `NGUON_LECH_NHAU` 0 · phép thử (RM-15) 19/11 Bình Định: bắt được.
   - ⇒ **kết quả lưu ngày 10/12 cả ba miền khớp nguồn** — đầu vào cùng ngày mà prompt AI MT (MN(D)) và MB (MN(D) + MT(D)) dùng hôm nay là đúng.
4. **Tiền ba miền 01/08 → 10/12** (`chi_thi_1012/tien_ba_mien_toi_1012.py` — chạy NGUYÊN `tien_ba_mien_1012.py` của V11335, tệp kết quả mới):
   - 10/12: MB bạch thủ 78 trúng +3,5tr · lô 2 78-49 trúng +2,2tr · /choi 78-49 trúng +2,2tr; MN bạch thủ 66 trượt −2,7tr · lô 2 66-81 trượt −5,4tr; MT bạch thủ 87 trượt −2,7tr · lô 2 87-19 về một số −0,5tr.
   - Cả cửa sổ: bạch thủ MN −15,8tr (z −0,20) · MT −24,3tr (z −0,50) · **MB +22,7tr (z +0,90)**; /choi MN −6,2tr (z −0,00) · MT +50,9tr (z +1,28) · MB −29,4tr (z −0,62).
   - 7 ngày gần nhất /choi: MN +8,3tr (z +0,98) · MT +18,4tr (z +1,58) · MB −9,1tr (z −0,92). Chuỗi bạch thủ trắng tính tới 10/12: MN 1 · MT 1 · **MB 0**.
   - Không chấm model, không thử cách chọn mới (QD-085 G1) — chỉ đặt số thật cạnh dải chọn số ngẫu nhiên.
5. **Sổ quyết định sau đồng bộ 18:48:** 0 mục trôi; phép «không kết luận được — DB local cũ» lúc 17:52 đã hết (DB mới).

## 4. Hướng xử lý và vì sao chọn

- **FU-524 — giữ khuyến nghị (A) gỡ cả ba lớp** sau 5 ngày đo:
  - PHASE 6 không đổi số nào trong 15 miền-ngày;
  - KW chỉ đổi combo 1/15 và có lỗi «tuần học» đã biết (MN / MB tuần 42 · MT tuần 1);
  - nóng/lạnh đổi combo 9/15 nhưng FINAL 3/15, bạch thủ 0/15 — và là cùng khái niệm «nóng/lạnh» đã gỡ khỏi prompt AI từ V11001 (05/08, §60.1);
  - cả ba đổi điểm theo quy tắc chưa có bằng chứng, trong khi nguồn xổ không có quy luật khai thác được (V11212 · QD-085 G1).
  - Gỡ = **đổi số** (ít nhất một thẻ FINAL ≈ 1/5 miền-ngày) ⇒ cần QD mới + phiếu cài 6 mục, cài sau 18:45, một lần khởi động lại.
- Đối chiếu nguồn chạy lại hằng ngày bằng tay cho tới khi anh quyết FU-539b (đối soát tự động D-1): rẻ (198 trang · ~1,5 phút), bắt đúng loại lỗi đã xảy ra.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| Q7 lượt 10/12 + cộng dồn | đo 06 → 09/12 (V11333, 12 miền-ngày) | thêm 10/12 ⇒ 15/15 miền-ngày, cộng dồn tính lại bằng máy | V11337 · `q7/p2_q7_2026-12-10_out.*` · `q7/q7_tom_tat_2026-12-10.txt` | `P2_Q7=DAT` · bước 0 3/3 |
| đối chiếu nguồn | 01/08 → 09/12 (V11335) | thêm cửa sổ 19/11 → 10/12 (gồm hôm nay) — tệp `doi_chieu_nguon_1911_1012_out.*` | V11337 | `DOI_CHIEU_NGUON_KET_QUA=XONG` · phép thử ĐẠT |
| tiền ba miền | tới 09/12 (V11335) | tới 10/12 — tệp `tien_ba_mien_toi_1012_out.*` | V11337 | `TIEN_BA_MIEN=XONG` |
| mã · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Phép thử của đối chiếu nguồn (RM-15): ca 19/11 Bình Định ĐB bắt được.
- Q7: bước 0 (a) combo phát lại = combo đã lưu · (b) bundle phát lại = FINAL đã lưu — 3/3 lượt 10/12 · 15/15 cộng dồn; số cộng dồn tính lại bằng máy từ 5 tệp tóm tắt; 4 ngày đầu ra đúng số V11333 đã công bố (RM-11).
- Hai tệp kết quả đã commit (131 ngày đối chiếu · tiền tới 09/12) không bị đè — bộ ghi tài liệu kiểm lại trước khi ghi.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Lớp bọc đối chiếu nguồn lần đầu (18:38) **dừng giữa chừng**: em bắt MỌI đường ghi phải là tệp kết quả, trong khi mô-đun gốc còn ghi bộ đệm trang ở thư mục nháp ⇒ phép chặn nổ ở lần ghi bộ đệm đầu tiên (chưa đè tệp nào). Sửa: chỉ đổi tên tệp kết quả, chặn nếu tên cũ còn sót; chạy lại 18:38:50 → 18:40:21.
- Lệnh hẹn giờ «đồng bộ DB + Q7» kết thúc với mã thoát 1 chỉ vì `grep` cuối không thấy tệp đã commit nào bị đổi (đúng ý); hai bước chính đều thoát 0.

## 8. Gỡ về

- Chỉ đọc + phát lại trên bản chép ⇒ không có gì để gỡ trên máy chủ. Tài liệu: `git revert` commit V11337.

## 9. Theo dõi tiếp

- **FU-524** (`OWNER_DECISION_NEEDED`, hạn 13/12) — anh chọn: **«FU-524 (A) gỡ cả ba»** (khuyến nghị — PHASE 6 · KW · nóng/lạnh trong combo-super; QD mới + phiếu cài, cài sau 18:45) · «FU-524 (B) giữ» · «FU-524 (C) gỡ một phần» (anh nêu lớp nào).
- **FU-539** (hạn hôm nay, chờ anh) · **FU-541** (a/b/c) · **FU-542** · **FU-496** (hạn đề xuất 14/12, câu hỏi /user-view) · quá hạn FU-462 · FU-500 — như V11336.
- Đối chiếu nguồn: chạy lại mỗi tối sau khi MB xổ, tới khi anh quyết 539b.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 10/12 ~09:45 «… MN và MT … vẫn kiểm soát kiểm tra … MB thì quá tệ lose liên tục …» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | Q7 06 → 10/12: tắt PHASE 6 đổi 0/15 · KW combo 1/15, FINAL 0/15 · nóng/lạnh combo 9/15, FINAL 3/15, bạch thủ 0/15 · kết quả lưu 10/12 ba miền khớp hai nguồn (2 ô sai cũ còn trong DB, chờ 539a) · bạch thủ MB 10/12 trúng | `evidence/doi_chieu_nguon_1911_1012_out.txt` · `evidence/tien_ba_mien_toi_1012_out.txt` · `evidence/q7_tom_tat_2026-12-10.txt` · `evidence/trich_lw_2026-12-10_out.txt` |
| `DOC_SAID` | FU-524 (V11333): «Còn: lượt 10/12 tối ⇒ trình anh» ⇒ nay đủ 5 ngày, trình · V11335: «bạch thủ MB trắng 9 ngày (P 8,7%)» ⇒ chuỗi dừng 10/12 (đúng dải may rủi, không phải đã sửa được gì) | `docs/FOLLOW_UP_TRACKER.md` · `REPORT_V11335.md` |

TanPhatAI cần làm: ghi V11337 — (1) FU-524 Q7 đủ 5 ngày (15/15 qua bước 0): PHASE 6 đổi 0/15 · KW combo 1/15, FINAL 0/15 · nóng/lạnh combo 9/15, FINAL 3/15, bạch thủ 0/15 — chờ anh (A) gỡ cả ba (khuyến nghị) · (B) giữ · (C) gỡ một phần; (2) đối chiếu 19/11 → 10/12: kết quả lưu 10/12 ba miền khớp hai nguồn, chỉ còn 2 ô sai cũ (FU-539); (3) bạch thủ MB 10/12 trúng — chuỗi trắng dừng ở 9 ngày; MB 132 ngày +22,7tr (z +0,90), trong dải may rủi. Mã đi trước tài liệu: không.
