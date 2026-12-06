# V11297 — Xử lý bài phân tích lần 3: /choi v2 chuẩn bị cài (ảnh đã duyệt) · Q12 bản 2 + phản biện độc lập · Q3 K1b · Q2 tên đài + kế hoạch · Q10/Q11 (06/12/2026)

> Phiên: 06/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (đo trên bản chép / đọc mã / DB chỉ đọc). **Chưa cài gì trong bản
> này** — /choi v2 cài sau 18:45 theo phiếu cài (báo ở bản sau, tách «đã cài» và «đã kiểm trên trang thật»). Không chấm trúng/trượt (QD-085 G1).

## 1. Tóm tắt

- **/choi v2:** bài TanPhatAI anh chuyển ghi anh **đã duyệt ảnh** (phạm vi: chỉ phần hiển thị trong ảnh — không gồm Q3 · Q10 · Q12). Kiểm trước cài chạy lại
  06/12 15:55: **ĐẠT** — bản đang phục vụ = bản trong kho `71814e72…` (đề xuất dựng đúng trên bản phục vụ) · bộ kiểm hiển thị ĐẠT · khách bị chặn 401 ở /choi,
  bảng vốn, lịch sử bundle · đã ghi số dòng 4 bảng khoá. Chỉ đổi một tệp tĩnh `web/frontend/choi.html` (không đổi số, cách tạo bundle hay cách chấm). **Phép kiểm sau cài trên trang
  thật** (`choi/kiem_trang_that_choi.py`) đã dựng và **chạy thử trước cài 16:22 ĐẠT**: đọc tệp ĐANG PHỤC VỤ (sha) · mã phát lại = mã máy chủ 15/15 mô-đun · dữ liệu
  thật phát lại khớp DB máy chủ · bản mới vs bản cũ cùng dữ liệu: số chính, nhãn, tiền, % trúng/nền giống hệt (chỉ thêm dấu; cược phụ trước đây «⏳» nay hiện bundle
  gần nhất kèm nhãn ngày — đúng ý (c) trong ảnh) · dấu khớp bộ dò độc lập trên kết quả xổ máy chủ · chỉ thêm 4 lệnh GET admin · thử chặn 5/5 lỗi cấy. **Cài
  sau 18:45** (QD-086 C7) — nếu anh chưa duyệt, nhắn em dừng. FU-528 (nhãn khuyến cáo đổi sau chốt) vẫn mở, kiểm riêng.
- **Q12 bản 2 — đã sửa theo phản biện độc lập** (`evidence/Q12_TUNG_THAY_DOI.md`): **A1 duyệt như nhóm D** (nhãn `decision` AI là đầu vào máy: `scheduler.py:4647` → guard → hệ số phiếu FINAL ×1,5 / ×1,0 / ×0,7–0,4) · **A5 khuyến nghị GIỮ câu GAN** (cả dòng thuộc QD-037 G3) · D3 sửa gốc tập giải · **D6 bỏ 133/134** (chữ anh THÊM nguyên văn ở QD-094) · thêm A12–A14 · **D7** (mã cắt Strength MB ≤ 6,0 mà prompt MB vẫn nói «≥ 8: CHỐT HẠ») · C5 cổng QD-094 không soi vế «giải nguồn» · C6 Gemini chú thích tắt suy nghĩ nhưng cấu hình không tắt · C7. Bỏ khuyến nghị «duyệt trọn nhóm A» — duyệt từng mục; mỗi mục có cột **hành vi AI / bộ đọc** và **QD liên quan**.
  Đo bộ đọc (232 câu trả lời AI 30 ngày): **0/232** câu dùng danh sách số cấp đỉnh ⇒ đổi chữ `numbers[0]` không làm bộ đọc chuyển nhánh; nhãn `decision` ngoài từ
  vựng/trống **21/232**; `confidence` chỉ vào vết. **Đối chiếu QD-094** (bảng duyệt `danh_gia_0312_1100.md:65-67`): anh GIỮ «kết quả ngày trước», «lịch sử đài hôm
  nay», «kỷ luật hình thức», «trần confidence · không nói quá» và BỎ «phần thành tích» ⇒ đính chính bản 1: D1 không tự bỏ khối (khuyến nghị lấy đủ đài) · trần MB
  giữ trần, chỉ thay con số 52% / 60% (gốc thành tích nhóm model — phần anh đã BỎ) bằng trần theo nhãn.
- **Phản biện độc lập ma trận A-10** (2 tác nhân, chỉ đọc): đồng ý phần lớn (payload khớp băm 12/12 · câu 1 miền/thứ/bộ đài/độ trễ · lịch sử đài không lọc thứ · thiếu `NO_VERIFIED_WINDOW` · M1 · M3 · M7–M9 · M11 · M16); **sửa 4 kết luận**: (1) nhãn `decision` của AI là ĐẦU VÀO MÁY (guard + hệ số phiếu FINAL ×1,5 / ×1,0 / ×0,7–0,4) ⇒ mục A1 của Q12 phải duyệt như nhóm D · (2) gốc tập 6 giải KHÔNG phải tập ⭐ V6.1 (MN/MT có G5) mà là `PRIORITY_PRIZES` V2.5b + G5 theo chú thích «P2-H1: Owner SSOT» (không tra được nguồn owner) · (3) ma trận không trích QD-094 — quyết định owner thi hành A-10 cho prompt (GIỮ kết quả ngày trước · lịch sử đài · trần confidence · kỷ luật hình thức · hợp đồng đầu ra; THÊM câu trạng thái chung) ⇒ chỗ A-10 ngược QD-094 phải trình thành xung đột hai quyết định (RM-19), và P133/P134 là chữ owner duyệt nguyên văn, không phải «tuyên bố thiếu trường» · (4) câu 4 «ngưỡng chưa duyệt» VI_PHAM → KHÔNG ÁP DỤNG (đếm hai lần với câu 2); thêm 9 phát hiện (cổng QD-094 không soi vế «giải nguồn» · mã cắt Strength MB ≤ 6,0 nên «≥ 8 CHỐT HẠ» không bao giờ áp ở MB · Gemini chú thích tắt suy nghĩ nhưng cấu hình không tắt · «nguồn» hai nghĩa · near_miss 1–3 số trái «không bao giờ 3 số» · nhãn gói ngữ cảnh sai · …) và hạ mức 6 chỗ mạch lạc.
- **Rút lại tại chỗ (PRJ-RETRACTION-001):** câu V11294 «tập 6 giải = tập ⭐ học thuyết V6.1 "G3-G6 KHÔNG soi" (b43ebc9)» SAI cho MN/MT (tập ⭐ không có
  G5) — gốc thật `PRIORITY_PRIZES` V2.5b + G5 theo chú thích «P2-H1: Owner SSOT» (chưa tra được nguồn owner); đã chèn rút lại đủ 4 phần ở ma trận + báo cáo V11294
  (riêng + công khai) và Q12 bản 1 công khai; 29 ghi chú phản biện tại chỗ trong ma trận. Kết luận «câu 47 sai sự thật» giữ.
- **Q3:** bản sửa K1b thử 5 khoá băm × 90 miền-ngày trên hai hàm thật — BẢN SỬA (K1b): 180 lượt (smart-ensemble + smart-ml) · phiếu đổi theo khoá băm 0 · BT (số đầu) đổi 0 · tập 2 số đổi 0 · thiếu 0 · mã đang chạy: 180 lượt (smart-ensemble + smart-ml) · phiếu đổi theo khoá băm 99 · BT (số đầu) đổi 98 · tập 2 số đổi 65 · thiếu 0. K1b nay đủ hồ sơ như K1
  (kiểm biên 16/16, đúng bản phục vụ, FINAL phản thực tế BT 15/90). **Chưa cài — anh chưa duyệt Q3.**
- **Q2:** tên đài MN · MT ngày D so lịch đài chuẩn có phiên bản (`_v11180_lich_dai.py`): **MN 90/90 · MT 90/90** (sau chuẩn hoá tên như production; 13 ngày Thứ Ba
  lịch ghi «Bà Rịa - Vũng Tàu» = tên DB «Vũng Tàu»). Còn hở: nội dung giải chỉ từ MỘT nguồn (bộ cào lấy nguồn về trước, không so giá trị — bản đồ 1.29). **Kế hoạch
  học lại trên bản chép** (`evidence/KE_HOACH_Q2.md`) — **chờ anh cho phép**; không chạm model/số đang chạy.
- **Bảng Q1–Q7 bổ sung tại chỗ:** Q1 thêm phương án (c) tách tín hiệu đuôi ĐB MT(D) ra riêng để còn đo được · Q4 chứng minh bằng mã (`strength_calibrator.py:152-155`
  nhóm rỗng ⇒ 0,5; MB ⇒ ×1,3 không dựa dữ liệu) · Q5 chuẩn hoá CHOT_1_SO đưa 4/4 phiếu qua guard bị hạ SKIP ⇒ hệ số ×1,0 → ×0,7/×0,4 (`main.py:10143-10153`) —
  sửa nhãn làm phiếu **nhẹ đi** · Q6 số đo không nói có ích/vô ích; tương tác (2)+(3) trên FINAL công bố: BT 1 · 3 càng 1 · xiên 3 1.
- **Q10 · Q11 trình ngắn** (`evidence/Q10_Q11_NGAN.md`): Q10 = A thêm 3 càng số 2 · B thêm bộ xiên 2 · C chỉ thêm cách chấm 3 càng (không thêm số) · giữ. Q11 = 15
  mục phân loại: 2 có thể đổi tính toán ở ca đặc biệt · 1 quyền truy cập · 4 chỉ hiển thị (cần ảnh; /choi đã duyệt) · 8 dữ liệu/vết/nhật ký.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~15:55 | *"Xem và xử lý tiếp nha em."* — kèm bài phân tích DÁN của TanPhatAI (ghi nhận anh đã duyệt ảnh /choi v2; 7 chỉ thị: /choi · Q3 K1b · Q2 kế hoạch chờ quyền · Q12 phản biện + từng mục · Q1/Q4–Q7 · Q10/Q11 · FU-521/Q7 chỉ báo đạt khi có kết quả thật) | YÊU_CẦU · CHIA_SẺ |
| 06/12 ~15:15 | *"Xem tiếp phân tích bên dưới , em còn thiếu sót gì chưa xem, chưa xử lý , có gì sai sót, mâu thuẫn kiểm tra và tiến hành xử lý tiếp nha em . vấn đề về ảnh /choi v2 anh chưa thấy nha em."* | YÊU_CẦU (căn cứ) |

**Về duyệt ảnh /choi v2:** lời duyệt nằm trong bài TanPhatAI («Em ghi nhận anh đã duyệt ảnh `/choi` v2 … duyệt ảnh và phần hiển thị được trình»); lời anh gửi em kèm
bài là «Xem và xử lý tiếp nha em.». Em ghi đúng nguồn ấy (`DOC_SAID` qua TanPhatAI, owner chuyển) và chỉ cài đúng phạm vi hiển thị.

## 3. Đào bới / phát hiện

| chỉ thị bài phân tích | đã làm |
|---|---|
| 1 · /choi v2 trong phạm vi ảnh, qua quyền + phiếu cài, chứng minh không đổi số/cách chấm, đã cài vs đã nghiệm thu; FU-528 riêng | kiểm trước cài ĐẠT 15:55; chỉ một tệp tĩnh; phép kiểm trang thật T1–T6 + thử chặn dựng xong, chạy thử trước cài ĐẠT 16:22; cài + kiểm sau 18:45 (bản sau); nghiệm thu = anh mở trang |
| 2 · Q3 chuẩn bị K1b, chưa cài | K1b thử 5 khoá × 90 ngày ĐẠT (thêm vào hồ sơ); chờ anh |
| 3 · Q2 kế hoạch, đúng tên đài/giải, thời điểm đọc, chống rò, chờ quyền | tên đài theo lịch chuẩn 90/90; kế hoạch 5 bước; nêu hở «một nguồn»; chờ anh |
| 4 · Q12 phản biện độc lập + từng mục + bộ đọc + QD owner | 2 tác nhân phản biện (chỉ đọc) + agent tự kiểm bằng lệnh mọi điểm đổi kết luận (`evidence/PHAN_BIEN_DOC_LAP.md`); Q12 bản 2 sửa theo phản biện; đo bộ đọc; đối chiếu QD-094 ⇒ 2 khuyến nghị bản 1 trái QD-094 — đính chính tại chỗ; rút lại gốc «⭐ V6.1» |
| 5 · Q1 · Q4–Q7 giữ/sửa/cách ly, không kết luận tốt hơn vì đổi ít | bổ sung tại chỗ Q1 (c) · Q4 (mã) · Q5 (guard) · Q6 (nghĩa, tương tác) |
| 6 · Q10/Q11 trình ngắn | `Q10_Q11_NGAN.md` |
| 7 · FU-521/Q7 chỉ báo đạt khi có kết quả thật | kiểm 17:45 — báo ở bản sau |

**Em tự soát:** hai khuyến nghị bản 1 (D1 bỏ khối · D6 bỏ trần MB) trái quyết định anh đã có (QD-094) — lỗi của em vì chưa đối chiếu sổ quyết định (§56); đã sửa tại
chỗ ở bản công khai V11296 và báo cáo V11296. Phản biện độc lập bắt thêm lỗi của em ở V11294: gốc tập giải «⭐ V6.1» (sai cho MN/MT) · ma trận không trích QD-094 ·
A1 xếp nhóm «chỉ sửa chữ» trong khi nhãn `decision` vào máy · P133/P134 (chữ anh duyệt) bị đếm là «thiếu trường» — đã rút lại / sửa tại chỗ.

## 4. Hướng xử lý và vì sao chọn

- Không cài/không học lại khi anh chưa duyệt riêng (Q3 · Q2 · Q12 · Q10 · Q11); chỉ /choi v2 (ảnh đã duyệt) đi cài tối nay theo phiếu.
- Mọi khuyến nghị đổi prompt đối chiếu QD-094 trước; mục chạm quyết định của anh ⇒ trình anh, không tự bỏ.

## 5. Đã làm gì

`docs/phien_20261206/choi/cai_choi.py` (kiểm trước) · `choi/kiem_trang_that_choi.py` + `choi/phat_lai_choi_driver_d.py` (kiểm trang thật, chạy thử) ·
`v11297/dinh_chinh_phan_bien.py` · `q3/thu_xac_dinh.py K1b` · `q2/ten_dai_theo_lich.py` · `q2/KE_HOACH_Q2.md` · `fu525/do_bo_doc.py` · `fu525/Q12_TUNG_THAY_DOI.md`
(bản 2) · `fu525/PHAN_BIEN_DOC_LAP.md` · `q10_q11/Q10_Q11_NGAN.md` · `v11297/dinh_chinh_v11297.py` (bổ sung + đính chính tại chỗ).

## 6. Cổng kiểm

`KIEM_TRUOC_CHOI=DAT` · `KIEM_TRANG_THAT_CHOI=DAT` (chạy thử trước cài: T1–T6 · thử chặn 5/5) · `Q3_XAC_DINH=DAT` (K1b) · `DINH_CHINH_PHAN_BIEN=XONG` (65 chỗ) · `TEN_DAI_THEO_LICH=DAT` · `DO_BO_DOC=DAT` · `DINH_CHINH_V11297=XONG` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` ·
`_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép so tên đài lần đầu thiếu bước chuẩn hoá tên như production ⇒ báo lệch 13 ngày giả; sửa trước khi kết luận.
- Bản 1 Q12 chưa đối chiếu QD-094 ⇒ hai khuyến nghị trái quyết định anh — đính chính.
- Phép kiểm trang thật chạy thử lần đầu TRƯỢT T4 vì luật em đặt sai: bản cũ hiện «⏳» ở cược phụ khi chưa có bundle hôm nay, bản mới hiện bundle gần nhất kèm
  nhãn ngày — chính ý (c) trong ảnh đã duyệt, không phải đổi số. Sửa luật: chỉ so số khi bản cũ có số (số còn lại T5 soát với bundle + nhãn ngày); thử chặn chỉ
  tính khi bản sạch ĐẠT (lần đầu «đổi tiền» được tính bắt nhờ lỗi T4 có sẵn). Chạy lại ĐẠT.
- Phép thử K1b lần đầu in nhãn «(K1)» cho bản sửa K1b ⇒ sửa nhãn, chạy lại (kết quả không đổi: 0/180).

## 8. Gỡ về

Tài liệu + phép đo + đính chính chữ ⇒ `git revert`. Chưa cài gì.

## 9. Theo dõi tiếp

- FU-526 · /choi v2 — cài sau 18:45 theo phiếu (ảnh đã duyệt); kiểm sau cài: `cai_choi.py` (sha · khách 401 · 4 bảng) + `kiem_trang_that_choi.py --sau-cai`
  (tệp đang phục vụ + dữ liệu thật tối nay, ảnh máy tính + điện thoại); nghiệm thu = anh mở /choi.
- FU-528 — nhãn khuyến cáo đổi sau chốt — kiểm riêng.
- FU-530 · Q3 (K1b khuyến nghị) · FU-531 · Q12 (bản 2) · Q2 (quyền học bản chép) · Q10 · Q11 — chờ anh, quyết riêng.
- FU-521 MT · MB 17:45 · Q7 MN bản 2 — báo đạt chỉ khi có kết quả thật.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~15:55 *"Xem và xử lý tiếp nha em."* | `docs/SO_TUONG_TAC_OWNER.md` |
| `DOC_SAID` | bài TanPhatAI: «anh đã duyệt ảnh /choi v2» (phạm vi hiển thị) · QD-094 bảng duyệt GIỮ/BỎ | bài dán · `danh_gia_0312_1100.md:65-67` |
| `CODE_DID` | bộ đọc luôn nhánh `prediction.*` (0/232); nhãn `decision` → guard → trọng số verdict ×1,5/×0,7/×0,4/×1,0; mã cắt Strength MB ≤ 6,0; khối ĐIỀU KIỆN không in «giải nguồn» | `do_bo_doc_out.txt` · `scheduler.py:4647` · `main.py:10143-10153` · `gpt_analyzer.py:6502-6516 · 965-979` |

**Lệch:** `OWNER_SAID` (QD-094 GIỮ) ≠ `DOC_SAID` (Q12 bản 1 khuyến nghị bỏ) ⇒ đính chính tại chỗ · `OWNER_SAID` (QD-094 THÊM «giải nguồn» vào ĐIỀU KIỆN) ≠
`CODE_DID` (khối không in; cổng QD-094 không soi vế này — Q12 A11 · C5) · `DOC_SAID` (chú thích «P2-H1: Owner SSOT includes G5») — chưa tra được lời owner tương ứng.

TanPhatAI cần làm: ghi /choi v2 sẽ cài sau 18:45 theo phiếu (ảnh đã duyệt theo bài TanPhatAI owner chuyển — chỉ phần hiển thị; phép kiểm trang thật chạy thử ĐẠT); ghi Q12 bản 2 đã sửa theo phản biện độc lập (A1 như nhóm D · A5 giữ câu GAN · D6 bỏ 133/134 · D7 · C5–C7; D1 không bỏ khối, trần MB giữ trần); ghi rút lại gốc tập giải «⭐ V6.1» (V11294) — hỏi anh «P2-H1 Owner SSOT có G5» có phải lời anh; ghi Q3 K1b thử 5 khoá ĐẠT; ghi Q2 tên đài 90/90 + kế hoạch chờ quyền; ghi Q10/Q11 trình ngắn; không có mã đi trước tài liệu.
