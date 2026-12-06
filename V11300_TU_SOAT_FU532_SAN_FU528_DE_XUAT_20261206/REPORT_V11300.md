# V11300 — tự soát V11299 + đính chính tại chỗ · FU-532 bộ cài sẵn · FU-528 đo + bản sửa (06/12/2026)

> Phiên: 06/12/2026 khuya · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): đính chính **DOC** · FU-532 + FU-528 **chuẩn bị, CHƯA CÀI** (chờ owner) ·
> không đổi mã chạy, không cài, không gọi AI.

## 1. Tóm tắt

- **Tự soát tin V11299 — 2 câu nói quá, đã đính chính tại chỗ (kho riêng + công khai):**
  1. *«trang học thuyết gốc của anh ghi bộ giải nguồn 5 góc G8/G7/G2/G1/ĐB, không có G5»* — trang Notion «🎯 Hệ Thống Quy Luật Cross-Region» (soạn 12/02/2026,
     «TanPhatERP Team», không phải nguyên văn anh) dùng 5 góc cho phép **đối chiếu liên miền cùng ngày**, không phải tập giải nguồn dự đoán; cùng trang có luật
     MN-02 dùng **G5 đài Đắk Lắk** → MN D+1. Kết luận giữ nguyên: chưa có nguyên văn anh yêu cầu G5 trong tập giải nguồn chung ⇒ **chưa xác minh nguồn**.
  2. *«kết quả về dở dang: 0 lần trong 128 ngày»* — dẫn chứng sai chỗ: đường bổ sung đài (RESCRAPE) không ghi dòng nhật ký nào từ 01/08 (kể cả «đủ đài, bỏ qua»)
     và bị đóng băng mỗi ngày sau khi dò (`REGION_FROZEN_H2_ONLY` 384 dòng) ⇒ «0 lần RESCRAPE» không chứng minh gì. Dẫn chứng đúng: lượt cào chính chỉ ghi khi đủ
     n/n đài (`[SCRAPE_COMPLETE] … stations OK` **307** dòng từ 01/08, không dòng nào thiếu) + mọi đài cùng ngày ghi trong cùng một giây; nhật ký giữ từ 27/03.
     Đúng chữ: **chưa thấy dấu vết** kết quả dở dang.
- **Hai dòng tài liệu cũ lệch mã (§62) — đính chính tại chỗ:** `CHANGELOG` V11150 «`include_same_day_cross` … production không truyền» (mã truyền `True`) ·
  `docs/CURRENT_TRUTH_SSOT.md` «làm lại 17:30 `rerun_post_mt` với MN+MT cùng ngày» (MB chỉ có MT ngày D).
- **FU-532 — bộ cài sẵn, CHƯA CÀI:** `fu532/cai_fu532.py` (kiểm trước `KIEM_TRUOC_FU532=DAT`: máy chủ đang là v2 `9788240a…`, khách 401 ×3) · 4 bảng khoá kiểm bằng
  **nội dung** (băm mọi dòng rowid ≤ mốc trước cài + nội dung model_daily_eval các ngày trước hôm nay) · thử chặn `THU_CHAN_CAI_FU532=DAT` (bản sạch 0 lệch · 4/4 bảng
  giả lập đổi bị bắt · 8 mốc giờ cấm đúng) · phiếu 6 mục `fu532/phieu_cai_fu532.md`. Anh duyệt ảnh là cài được ngay ở khung hợp lệ (không khởi động lại).
- **FU-528 — /choi sau giờ xổ hiện nhãn TÍNH LẠI ≠ nhãn ĐÃ KHOÁ:** phát lại hàm thật `compute_board` lúc 21:00 từng ngày trên bản chép đã cắt dữ liệu sau ngày đó
  (kiểm chuẩn MT 05/12 tái hiện): **13/27** miền-ngày từ 28/11 khác (MT 9 · MB 4 · MN 0; vd khoá CHƠI «Full 50 điểm» → tối hiện NGHỈ); hôm nay MT khoá NGHỈ 16:59 →
  21:00 hiện CÂN NHẮC. Bản sửa (`fu528/staging/_v10759_money_board.py`, +18 dòng): qua mốc thì trả nhãn + mức vốn đã khoá ⇒ phát lại **0/27** khác; trước mốc y hệt.
  **Chờ anh duyệt** — đổi mã máy chủ ⇒ cài cần khởi động lại dịch vụ, ngoài giờ cấm.

## 2. Owner yêu cầu gì (nguyên văn + giờ)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:10 | *"Xem và xử lý tiếp nha em"* — kèm bài dán = nguyên tin tổng kết V11299 của agent (mục «Cần anh» chưa trả lời) | YÊU_CẦU |

## 3. Đào bới / phát hiện

| việc | kết quả |
|---|---|
| soát «0 lần dở dang» (`do_nhat_ky_rescrape.py` · `do_nhat_ky_incomplete.py`) | mục 1 ý 2 |
| soát trang Notion học thuyết (chỉ đọc) | mục 1 ý 1 |
| mã `_v10759_money_board.py` máy chủ = kho (`d2d6b52b2f68ae5a`) | bản sửa FU-528 áp đúng mã đang chạy |
| FU-528 phát lại (`fu528/do_fu528.py` + `fu528_driver.py`) | lượt 1 KHÔNG cắt dữ liệu sau D ⇒ kiểm chuẩn MT 05/12 không tái hiện ⇒ bỏ; lượt 2 cắt 193 bảng × cột ngày ⇒ tái hiện; 13/27 |
| FU-528 bản sửa (`dung_ban_sua_fu528.py` · `do_fu528.py --ban-sua`) | 0/27 khác |
| FU-532 bộ cài (`cai_fu532.py` · `--thu-chan`) | mục 1 |

## 4. Hướng xử lý và vì sao chọn

- «Xem và xử lý tiếp» không phải lời duyệt ảnh ⇒ chỉ CHUẨN BỊ FU-532 + FU-528 tới mức một lệnh là cài, không cài (QD-086 C4).
- Tự soát trước khi làm tiếp: hai câu nói quá của chính em sửa tại chỗ (PRJ-RETRACTION-001 tinh thần).
- Phép phát lại phải có kiểm chuẩn bằng ca đã biết; lượt không đạt kiểm chuẩn thì không dùng số của nó.

## 5. Đã làm gì

`v11300/dinh_chinh_v11300.py --ghi` (12 chỗ: REPORT_V11299 ×3 · DONG_THOI_GIAN_PROMPT · DE_XUAT_FU532 — kho riêng + công khai · CHANGELOG V11150 · SSOT) ·
`fu532/cai_fu532.py` + `phieu_cai_fu532.md` · `fu528/` (đo + bản sửa staging + phát lại + `DE_XUAT_FU528.md`). Không đổi mã chạy.

## 6. Cổng kiểm

`DINH_CHINH_V11300=DA_GHI` · `KIEM_TRUOC_FU532=DAT` · `THU_CHAN_CAI_FU532=DAT` · `DO_FU528=DAT` (hiện trạng 13/27 + bản sửa 0/27) · `_v11019` · `_v11085` · `_v11088` ·
`_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phát lại FU-528 lượt 1 cho số sai (dữ liệu sau ngày D còn trong bản chép) — kiểm chuẩn bắt được, đã làm lại.
- Hai câu nói quá trong tin V11299 (mục 1) — em tự phát hiện khi soát.

## 8. Gỡ về

Tài liệu + script ⇒ `git revert`. Chưa cài gì.

## 9. Theo dõi tiếp

- FU-532 — chờ anh duyệt ảnh `anh_fu532_lich_su_truoc_sau_1645.png` ⇒ `cai_fu532.py --cai` (khung hợp lệ gần nhất).
- FU-528 — chờ anh duyệt «sau giờ xổ hiện nhãn đã khoá» ⇒ dựng bộ cài có khởi động lại + phiếu 6 mục.
- FU-526 — chờ anh xác nhận nghiệm thu /choi v2 (trừ FU-532); kiểm sống sau lượt xổ 07/12.
- FU-524 · Q7 — đo lại sáng 07/12 (hẹn giờ nền).
- FU-533 — lựa chọn B/C (đổi model AI vì chất lượng · sửa 2 lỗi phương pháp ML) — chờ anh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~23:10 «Xem và xử lý tiếp nha em» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | `compute_board` tính lại nhãn sau CUTOFF; lượt cào chính chỉ ghi khi đủ đài; `include_same_day_cross=True` ở lượt chạy lại | `_v10759_money_board.py:1137-1160` · nhật ký · `scheduler.py:6320-6333` |
| `DOC_SAID` | V11299 (2 câu nói quá) · CHANGELOG V11150 · SSOT dòng MB 17:30 · trang Notion học thuyết | các tệp đó |

**Lệch:** `DOC_SAID` ≠ `CODE_DID` / ≠ nguồn ở 4 chỗ trên — đã đính chính tại chỗ.

TanPhatAI cần làm: ghi V11300 — hai đính chính của chính agent (G5: trang học thuyết dùng 5 góc cho đối chiếu cùng ngày, có luật MN-02 G5 Đắk Lắk, không phải nguyên văn anh — vẫn chưa xác minh nguồn; «dở dang» đúng chữ là «chưa thấy dấu vết», dẫn chứng 307 lượt cào đủ đài) ; ghi đã đính chính CHANGELOG V11150 + SSOT dòng MB 17:30 ; ghi FU-532 bộ cài sẵn chờ ảnh duyệt ; ghi FU-528 13/27 miền-ngày nhãn tối khác nhãn khoá, bản sửa 0/27, chờ anh duyệt (cài cần khởi động lại) ; không có mã đi trước tài liệu.
