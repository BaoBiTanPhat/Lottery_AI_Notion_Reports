# V11294 — FU-525 xong: ma trận A-10 ba miền trên payload THẬT (khớp băm trace 12/12) · prompt còn 9 chỗ trái A-10 + 16 chỗ mâu thuẫn/treo · Q12 chờ anh (06/12/2026)

> Phiên: 06/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc payload thật (dựng lại từ hàm đang phục vụ, băm khớp trace) + mã
> đang chạy. Không đổi mã chạy, không gọi AI, không chấm trúng/trượt (QD-085 G1). Ma trận đầy đủ: `evidence/MA_TRAN_A10.md`.

## 1. Tóm tắt

- **Payload thật — lần đầu chứng minh được (RM-14):** dựng lại prompt từ hàm đang phục vụ trên bản sao máy chủ ⇒ **khớp `runtime_prompt_sha256` của trace ở 12/12
  lượt** (MN 06/12 · MN · MT · MB 05/12, mỗi miền 3 model nhận đúng một chuỗi). Prompt **dựng lại được về sau** (đầu vào chỉ phụ thuộc ngày dự đoán).
- **Phần gửi đi thật** = chuỗi đã băm **+ một câu đuôi cố định theo hãng** (claude · gemini: +86 ký tự cuối system; gpt-oss-120b: +72 ký tự cuối user —
  `gpt_analyzer.py:3440/3450 · 3545 · 4021`). Băm trace **không** phủ câu đuôi ⇒ chú thích «vân tay phủ trọn payload gửi đi» (`:6138-6140`) nói quá — đúng
  điều TanPhatAI cảnh báo «băm khớp chưa chứng minh payload thực gửi». Câu đuôi là hằng số nên nội dung gửi đi vẫn xác định trọn. Giờ gửi: 12/12 trước hạn chốt.
- **A-10 (27 vế, ba miền):** đạt 9 (miền · thứ · bộ đài · độ trễ · giờ chốt · tự lập luận · không bộ số chọn sẵn · nền b · không còn mốc 1W–16W) · thiếu 7 ·
  **trái 10** (9 vấn đề riêng) · chưa kiểm được 1. Mạch lạc prompt: **16 chỗ** mâu thuẫn / treo / nhãn sai, 4 mức cao.
- **Những điểm nặng nhất (agent đã tự chạy lệnh kiểm lại từng điểm):**
  1. Prompt ghi «Giải khác không đưa vào — **giới hạn của dữ liệu**» — **sai**: DB có đủ 18/18 giải mỗi đài; prompt chỉ đưa 6 giải MN/MT theo hằng `_GIAI_THUAN`,
     đúng tập ⭐ của học thuyết V6.1 «**G3-G6 KHÔNG soi — không có pattern đặc biệt**» — một quy luật chưa kiểm chứng đội lốt giới hạn dữ liệu (A-10 câu 2). **[RÚT LẠI V11297 — phản biện độc lập · chỗ gốc: báo cáo + ma trận V11294 (06/12) · câu sai: «đúng tập ⭐ của học thuyết V6.1 "G3-G6 KHÔNG soi" (b43ebc9)» · điều đúng: tập ⭐ V6.1 của MN/MT là ĐB·G8·G7·G1·G2 — KHÔNG có G5 (`gpt_analyzer.py:379-381`) mà `_GIAI_THUAN` MN/MT có G5; gốc thật = `PRIORITY_PRIZES` V2.5b (`gpt_analyzer.py:2546-2561`) + G5 theo chú thích «P2-H1: Owner SSOT includes G5 for MN/MT» (`:2558`; tìm trong tài liệu: 0 — chưa tra được nguồn owner); MB khớp tập ⭐. Kiểm: `sed -n '377,386p;2544,2562p' web/backend/gpt_analyzer.py` · quyết định đã dựa trên câu sai: không có (Q12 D3 chờ anh; khuyến nghị (a) không phụ thuộc gốc). Kết luận «câu 47 "giới hạn của dữ liệu" sai sự thật — tập con do mã chọn, chưa kiểm chứng» GIỮ.]**
  2. Lịch sử đài gắn nhãn «theo thứ» + YÊU CẦU «FOCUS VÀO THỨ» nhưng lấy 3 kỳ gần nhất **không lọc thứ** (MN 05/12: TP. HCM 2/3 kỳ là Thứ Hai).
  3. «KẾT QUẢ NGÀY TRƯỚC» cắt cứng 3 đài (MN Chủ Nhật mất TP. HCM) và lặp lại dữ kiện đã có ⇒ cùng gốc tính hai lần.
  4. Thang Strength **cộng điểm** cho độ dày / nhiều đài cùng báo — ngược chính câu «độ dày bằng chứng — KHÔNG có điểm thưởng» (boost trá hình, A-10 câu 2).
  5. «CHỐT HẠ» vừa bị ra lệnh (§8, ví dụ, JSON, YÊU CẦU 6) vừa bị cấm (NGUYÊN TẮC, §14); confidence có ba thang ngược nhau.
  6. Ví dụ 1 + JSON mẫu dạy **số phụ là đảo vị trí số chính** — đúng điều luật KỶ LUẬT HÌNH THỨC cấm.
  7. Không có nhãn `NO_VERIFIED_WINDOW` theo ô, không có ma trận 21 ô (A-10 câu 3–4); mọi cửa sổ là mặc định toàn hệ.
  8. Trần MB «52% / 60%» gốc là «ceiling 52% cho best AI, 60% cho best no-token» (CP-7.9) = trần thành tích nhóm model đội lốt trần confidence.
- **Q12 — đề xuất sửa (chưa làm, cần anh quyết):** nhóm A 11 sửa chữ gỡ mâu thuẫn/treo/sai sự thật (khuyến nghị làm trọn một gói) **[ĐÍNH CHÍNH V11296: «11 sửa chữ» sai một phần — bỏ khối «KẾT QUẢ NGÀY TRƯỚC» và lọc lịch sử đài theo thứ ĐỔI DỮ KIỆN AI nhận ⇒ chuyển nhóm D; bảng từng thay đổi: A 11 sửa chữ · D 6 đổi dữ kiện · C 4 cổng]** · nhóm B 4 sửa đụng
  cách chấm/dữ kiện (quyết riêng) · nhóm C 4 cổng/vận hành. Sửa prompt là đổi đầu vào AI ⇒ có thể đổi số AI và FINAL; **tác động chỉ đo được tiến**, không phải
  thử nghiệm nâng tỉ lệ trúng. Mở **FU-531** · QD1312-6; FU-525 (việc đo) đóng.
- **Chỉ mục công khai:** V11293 quên bước sinh điều hướng ⇒ `LATEST_REPORT.json` đứng ở V11292 (TanPhatAI phát hiện) — đã sinh lại ở bản này và **gắn bước
  sinh điều hướng vào công cụ đẩy công khai** (`docs/phien_20261206/day_cong_khai.py`) để không lặp lại.
- **Bài phân tích anh chuyển lúc ~13:35:** em đồng ý cả 7 chỉ thị đề xuất, bổ sung một điểm cho Q2 (mục 3).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~13:35 (giờ agent nhận) | *"Có vẻ gián đoạn do hết quota em xem tiếp phân tích bên dưới và tiến hành xử lý tiếp dùm anh nhé"* — kèm bài phân tích DÁN (TanPhatAI: đối chiếu V11287–V11293, 6 ưu tiên, ý Q2, 7 chỉ thị đề xuất; tự ghi chưa kiểm VPS/DB) | YÊU_CẦU · CHIA_SẺ |
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097 (khoản 4: bản đồ đầu-cuối + đo tác động thật) | XÁC_NHẬN (căn cứ) |
| 05/12 23:22:12 | *"Đồng thời em xem thêm phân tích bên dưới dùm anh"* — bài dán đề xuất dựng payload từng miền + đối chiếu băm (gốc FU-525) | CHIA_SẺ (căn cứ) |
| 05/12 14:32:04 | *"Xem dùm anh bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em"* — điểm 2 + mục 4 (gốc FU-525) | HỎI (căn cứ) |

## 3. Đào bới / phát hiện

**Đánh giá bài phân tích anh chuyển (~13:35) — từng điểm:**

| điểm | đánh giá | việc em làm |
|---|---|---|
| 1 · Q3 ổn định thứ tự (51/90 là phản thực tế, không phải 51 lượt đã sai) | **Đúng** — đọc đúng số đo V11291 | Làm tiếp: dựng sửa thứ tự xác định trên bản chép, phát lại nhiều hạt băm, đo khác biệt so FINAL đã công bố, phiếu cài 6 mục; không cài khi chưa có QD |
| 2 · FU-525: băm khớp chưa phải đạt A-10, chưa phải payload thực gửi | **Đúng** — xác nhận thêm: băm chỉ phủ tới cửa gọi hãng (câu đuôi ngoài băm) | Bản này: ma trận A-10 ba miền + đường gửi thật + nguồn/cutoff từng khối |
| 3 · Q7: một lượt MN chưa kết luận được; kiểm đường gọi ngoài combo | **Đúng** (V11293 đã ghi n = 1) — KW chỉ được gọi trong combo (`combo_super.py:2223-2224`; ngoài ra chỉ tệp thử) | Bảng giữ / sửa thước / cách ly đưa vào bảng Q1–Q7; đo tiếp mỗi sáng tới 10/12 |
| 4 · thước chấm + nguồn phiếu không độc lập | **Đúng** — giữ cách bỏ phiếu theo QD-087, không tự đổi | Định nghĩa thước + mẫu số vào bảng Q1–Q7 |
| 5 · 3 càng + /choi tách khỏi đổi số; FU-528 | **Đúng** — FU-526 (chỉ hiển thị) đã tách khỏi FU-529 (đổi output); FU-528 còn mở | giữ tách; chờ anh duyệt ảnh /choi v2 và Q10 |
| 6 · quyền trang Cài đặt · FU-441 · FU-493 | **Đúng** — ma trận A-10 thêm bằng chứng: ngưỡng Strength trong prompt chính thức đổi được từ trang Cài đặt không qua QD (C4 → FU-500) | rà quyền + thử chặn thật trước gói cài lớn |
| Q2 · học MB với MT cùng ngày: phải chứng minh giờ MT về hệ thống trước giờ chốt MB, cùng định nghĩa học/dự đoán, không rò, so theo thời gian | **Đúng** — bổ sung: giờ MT về hệ thống đo được thẳng từ DB (giờ ghi kết quả MT so với lượt MB); học lại trên **bản chép** là việc «đo tác động» trong phạm vi QD-097 khoản 4, không đụng model/output production; n nhỏ ⇒ chưa được phép kết luận | làm sau Q3 |
| 7 · chỉ mục còn trỏ V11292 | **Đúng** — lỗi của em ở V11293 | sửa ở bản này + gắn vào công cụ |

**Audit A-10 (chi tiết ở ma trận):**
- 5 tác nhân audit độc lập (không được gợi ý kết luận) đọc payload + mã; **4 tác nhân phản biện bị ngắt vì hết hạn mức** (~08:50). Thay phản biện, agent đọc lại trọn
  payload MN 06/12 và chạy lệnh kiểm cho mọi khẳng định tầng mã: câu đuôi gửi hãng · `last_results[:3]` · `LIMIT 3` không lọc thứ (đối chiếu payload MN · MT 05/12)
  · DB đủ 18 giải (ảnh chụp 06/12) · gốc ⭐ V6.1 (commit `b43ebc9`) · **[RÚT LẠI V11297: gốc ⭐ V6.1 sai cho MN/MT — xem điểm nặng 1 phía trên]** · gốc trần MB (`docs/CP_7_9_LUU_TRU.md:67`) · KW chỉ trong combo · giờ gửi (trace = giờ VN =
  `predictions.created_at`) · dòng riêng MB «3-4 lần» (MB05:284). Hai mục chưa soát độc lập ⇒ để CHUA_KIEM_DUOC / ghi «theo tác nhân».
- Phần system (dòng 1–121) giống hệt từng byte ở 4 payload; bộ luật 14 mục giống hệt; chỉ MB thêm 1 dòng ⇒ «quy luật riêng của ô» THIẾU (A-10 câu 1).
- Giờ chốt `_HAN_CHOT_THUAN` là bản chép thứ 5 viết cứng ngoài 4 mô-đun §55 và ngoài bộ tự kiểm 18:05 — rủi ro trôi (đề xuất C2).

## 4. Hướng xử lý và vì sao chọn

- Dùng **payload thật đã khớp băm** làm nguồn duy nhất (không đọc tài liệu mô tả prompt — RM-14), cả ba miền.
- Không tự sửa prompt: prompt đang đóng băng (QD-084 · QD-094) và mọi sửa đều có thể đổi số AI ⇒ trình anh **Q12** theo ba nhóm, kèm cách kiểm sau cài (dump lại khớp băm).
- Tách FU-525 (việc đo — xong) khỏi FU-531 (quyết định sửa — chờ anh) để trạng thái không lẫn: **đo xong, prompt chưa đạt A-10**.
- Không cần đổi mã để lưu nguyên văn payload lúc chạy (ý cũ của FU-525): prompt dựng lại được và kiểm được bằng băm trace.

## 5. Đã làm gì

- `dump_khop_bam.py <ngày> <MIỀN…>` (chỉ đọc máy chủ; bản sao trong thư mục tạm, xoá sau) ⇒ MN 06/12 3/3 · 05/12 9/9 KHỚP; `ghep_payload.py` ⇒ 4 tệp payload đúng chuỗi băm.
- `a10_nguyen_van.md` — nguyên văn A-10 chép từ Notion Current Control (chỉ đọc).
- Workflow audit 9 tác nhân (5 xong) ⇒ `audit_a10_tho.json` · `rut_gon_audit.py` ⇒ `audit_a10_rut_gon.txt`; agent soát lại ⇒ `MA_TRAN_A10.md`.
- Bản đồ đầu-cuối: dòng Q12 (riêng + công khai). Sổ theo dõi: FU-525 đóng · mở FU-531.
- `docs/phien_20261206/day_cong_khai.py`: thêm bước sinh điều hướng `_v11083` (chỉ mục công khai) sau mỗi lần dựng thư mục.

## 6. Cổng kiểm

`DUMP_KHOP_BAM=DAT` (12/12) · `GHEP_PAYLOAD=DAT` · `DIEU_HUONG=DA_SINH_LAI` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ②
— kết quả trong thông điệp commit.

## 7. Vướng vấp

- Workflow audit bị ngắt ở bước phản biện vì hết hạn mức tuần — agent tự soát lại bằng lệnh (mục 3), ghi rõ hai mục chưa soát độc lập.
- V11293 quên bước sinh điều hướng — sửa và gắn vào công cụ.

## 8. Gỡ về

Tài liệu + phép đo chỉ đọc + một bước thêm trong công cụ đẩy công khai ⇒ `git revert`.

## 9. Theo dõi tiếp

- FU-531 · QD1312-6 — **Q12** gói sửa prompt theo ma trận A-10 (A · B · C) — chờ anh quyết.
- FU-530 · Q3 — dựng sửa thứ tự xác định trên bản chép + phát lại nhiều hạt băm + phiếu cài (tiếp theo, không cài khi chưa có QD).
- FU-521 · MT · MB — kiểm sống ~17:45 hôm nay (hẹn giờ máy).
- FU-524 · Q7 — đo tiếp mỗi sáng tới 10/12; bảng giữ / sửa thước / cách ly vào bảng Q1–Q7.
- Q2 — đo trên bản chép (học lại 3 model MB) + giờ MT về hệ thống so với lượt MB — sau Q3.
- Chờ anh: ảnh /choi v2 (FU-526) · Q10 (FU-529) · Q11 · bảng Q1–Q7 · Q12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~13:35 *"Có vẻ gián đoạn do hết quota em xem tiếp phân tích bên dưới và tiến hành xử lý tiếp dùm anh nhé"* · A-10 (04/09/2026 23:27 — bản chép Notion) | `docs/SO_TUONG_TAC_OWNER.md` · `a10_nguyen_van.md` |
| `CODE_DID` | payload khớp băm 12/12; câu đuôi gửi hãng ngoài băm; `[:3]`; `LIMIT 3` không lọc thứ; `_GIAI_THUAN` 6 giải; DB đủ 18 giải | `gpt_analyzer.py:3440/3545/4021 · 2946 · 3107-3112 · 912-916`; ảnh chụp DB 06/12 |
| `DOC_SAID` | prompt dòng 47 «giới hạn của dữ liệu» · chú thích `:6138-6140` «phủ trọn payload gửi đi» · bản đồ 2.06–2.08 | payload · mã · `BAN_DO_DAU_CUOI.md` |

**Lệch:** `DOC_SAID` (prompt tự mô tả «giới hạn dữ liệu») ≠ `CODE_DID` (DB đủ 18 giải, mã chọn 6) · `DOC_SAID` (chú thích «phủ trọn payload») ≠ `CODE_DID` (câu đuôi
ngoài băm) · `OWNER_SAID` (A-10 câu 2 · câu 3) ≠ `CODE_DID` (boost văn xuôi, không `NO_VERIFIED_WINDOW`) ⇒ ghi vào ma trận + Q12, không tự sửa.

TanPhatAI cần làm: ghi FU-525 CLOSED_PASS (payload thật khớp băm 12/12, ma trận A-10 ba miền — tầng REPORT_PROVEN) và mở FU-531 · Q12 gói sửa prompt chờ owner (prompt hiện chưa đạt A-10: 10 vế trái · 7 thiếu · 16 chỗ mâu thuẫn/treo); ghi câu đuôi JSON ở tầng gọi hãng nằm ngoài băm trace; chỉ mục công khai đã sinh lại tới V11294; không có mã đi trước tài liệu.
