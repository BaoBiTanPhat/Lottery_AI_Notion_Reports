# V11260 — F15 thiết kế final: giữ riêng bản trace duy nhất 03/04 → 31/05 (FU-514) · bộ lọc công khai (02/12/2026)

> Phiên: 02/12/2026 ~21:46 → ~22:15 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** — không đụng máy chủ, không đổi số liệu nào

## 1. Tóm tắt

Bản thiết kế final ghi việc F15: bản trace 03/04 → 31/05 (2.880 lượt AI · 27 model) chỉ còn MỘT bản, nằm trong thư mục ảnh chụp sắp dọn (F19). Em đã chép
sang một thư mục lưu trữ cố định trên máy anh — ngoài vùng dọn, ngoài Git — đo lại từng byte (sha256 khớp bản gốc và khớp số thiết kế), đặt chỉ-đọc, ghi vào
danh sách «cấm dời / cấm xoá» của kế hoạch dọn dẹp. Bản gốc để nguyên. F17 · F18 · F19 chờ owner trả lời câu 15 (FU-481).

Kèm một vá công cụ: bộ lọc bản công khai `_v11218` bắt thêm một mẫu tên khoá vận hành không dấu (chi tiết ở kho riêng).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 19:58:03 | *"kiểm tra xử lý cho xong đi chứ có gì phát hiện góp phần tăng hiệu quả thì xử lý nha em"* | YÊU_CẦU |
| 02/12 21:30:34 | *"sao rồi tới đâu rồi ? sao toàn tiếng anh không vậy sao đọc hiểu"* | HỎI + YÊU_CẦU |
| 02/12 21:34:14 | *"/pnl-tracker tiền thật của anh đúng rồi nhưng ngắn hạn thôi ah, anh ko chơi chỉ theo dõi và nhập liệu còn khó khăn lâu quá nên ko nhập nữa ⏎ Dự kiến khi nào em sẽ hoàn chỉnh xong final đây ? có phát hiện cải tiến hành thêm không đã đưa vào vận hành không ?"* | XÁC_NHẬN + HỎI |

F15 là phát hiện thuộc lời 19:58:03 («có gì phát hiện … thì xử lý»), em nêu trong câu trả lời lời 21:34:14 («F15 làm ngay sau lượt cài 21:40»). Bản thiết kế
ghi F15 «Anh quyết: không». Lời 21:30:34: mọi chữ gửi owner viết tiếng Việt (đã làm từ đó).

## 3. Đào bới / phát hiện

1. Đối chiếu `docs/THIET_KE_HE_FINAL_20261130.md` §3.1 khi trả lời 21:34: F15 (P1 · 15 phút · không cần owner) chưa làm và chưa có mục theo dõi; F17 · F18 · F19
   gác **câu 15**, câu này đã nằm trong FU-481 (hạn 06/12). Dòng sổ tương tác 21:34:14 ghi «chưa có mục theo dõi» cho cả bốn — đúng với F15, chưa đúng với
   F17–F19; đính chính bằng dòng cập nhật cuối phiên (sổ chỉ ghi nối thêm).
2. Đo lại bản gốc trước khi chép (RM-11) — `kiem_trace_goc.py`: 11.734.186 byte · sha256 `eb2292cc396ca589fdbf9f24efe90944ee98e988b00d1a6cac6a52cf83257b3e` · 2.880 dòng JSON · 0 dòng hỏng · 27 model · 45 ngày
   03/04 → 31/05 — khớp đủ bốn số bản thiết kế.
3. Bản thiết kế an toàn (`docs/tong_ket_20261129/bao_cao_cuoi/thiet_ke/tk_an_toan_va_rui_ro.md`) ghi cùng việc dưới tên **F17** («Giữ riêng bản trace … ghi sha vào
   SSOT, đưa thư mục này vào danh sách "cấm dời/cấm xoá" của kế hoạch dọn dẹp»), còn bản final đánh số **F15** (F17 của bản final là xoay vòng log). Bản final là
   bản chuẩn; ghi lệch số ở đây để người đọc bản an toàn không nhầm. Danh sách «cấm dời» chưa có tệp riêng — nó là một dòng việc trong
   `docs/KE_HOACH_DON_DEP_20261126.md` ⇒ thêm vào chính dòng đó.
4. Chỗ chép: phải ngoài `artifacts/live_sync` (F19 chuyển đi) và ngoài kho Git (luật: không đưa tệp `.jsonl` chạy thật vào Git) ⇒ thư mục cạnh kho trên cùng
   ổ, tên `Lottery_AI_LUU_TRU_CO_DINH\trace_20260403_20260531\`.
5. Khi đẩy V11259 lên kho công khai: bộ lọc `_v11218` trượt một tên khoá JSON không dấu trong dòng tóm tắt của đầu ra bộ cài.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 4. Hướng xử lý và vì sao chọn

Chép, không dời: bản gốc vẫn ở đúng chỗ mọi tài liệu cũ trỏ tới. Đo lại bằng sha256 + đếm lại số lượt / model, không chỉ so dung lượng. Chỉ-đọc vì đây là thứ
không tạo lại được. Bộ lọc: thêm một mẫu, bỏ cả dòng như các mẫu cũ — không sửa tệp bằng chứng đã công bố (chỉ mang «OK»; sửa bằng chứng đã công bố là đổi bằng chứng).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| bản trace 03/04 → 31/05 | một bản, trong thư mục sắp dọn | thêm bản chép chỉ-đọc + `SHA256SUMS.txt` + `DOC_TRUOC.md`; bản gốc để nguyên | V11260 · 02/12 21:51 | `kiem_trace_goc.py` bản gốc + bản chép ⇒ `KIEM_TRACE=KHOP` ×2 |
| dòng «cấm dời» kế hoạch dọn dẹp | không nhắc bản trace | thêm bản gốc + bản chép (FU-514) | V11260 | `grep FU-514 docs/KE_HOACH_DON_DEP_20261126.md` |
| bộ lọc công khai `_v11218` | trượt tên khoá vận hành không dấu | thêm một mẫu (bỏ cả dòng) | V11260 | `thu_bo_loc_cong_khai.py` 5 ca ⇒ `DAT` |

Công cụ: `docs/phien_20261202/f15/kiem_trace_goc.py` · `docs/phien_20261202/f15/thu_bo_loc_cong_khai.py` · `web/backend/_v11260_ghi_tai_lieu.py`.

## 6. Cổng kiểm

`KIEM_TRACE=KHOP` (bản gốc) · `KIEM_TRACE=KHOP` (bản chép) · thử chỉ-đọc trên tệp nháp: lệnh xoá bị chặn (`THU_CHI_DOC=DAT`) · thử bộ lọc 5 ca `DAT` ·
`_v11085` / `_v11088` trên bản công khai · 4 bảng khoá: không áp dụng (không đụng máy chủ / DB).

## 7. Vướng vấp

Ghi tệp bằng chứng bằng `printf` trong Git Bash: chuỗi `\t` trong đường dẫn Windows thành ký tự tab — ghi lại bằng công cụ Write (cùng họ bài học
«không dùng chuỗi thoát trong heredoc»).

## 8. Gỡ về

Bản chép: bỏ chỉ-đọc rồi xoá thư mục chép — bản gốc vẫn còn. Bộ lọc: `git revert` dòng thêm mẫu. Dòng «cấm dời»: `git revert`.

## 9. Theo dõi tiếp

- **F17 · F18 · F19**: chờ owner trả lời câu 15 (FU-481, hạn 06/12; không trả lời = giữ nguyên); làm sớm nhất ~09/12, khung bảo trì 13/12.
- Sáng 03/12: kiểm Câu D phần MN · FU-495.
- Các câu còn chờ owner: FU-507 · FU-481 (14b · 14c · câu 15–27).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 19:58:03 · 21:30:34 · 21:34:14 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bản chép khớp từng byte · chỉ-đọc · dòng «cấm dời» | `evidence/kiem_trace_goc_out.txt` · `evidence/kiem_ban_chep_out.txt` |
| `DOC_SAID` | bản final §3.1 F15 «chép + sha256 + cấm xoá»; bản an toàn gọi cùng việc là F17 | `docs/THIET_KE_HE_FINAL_20261130.md` §3.1 · `tk_an_toan_va_rui_ro.md` |

**Lệch giữa các lớp:** `DOC_SAID` (F15 việc P1 15 phút) ≠ `CODE_DID` (chưa làm tới 02/12) — đã làm. `DOC_SAID` ≠ `DOC_SAID`: hai bản thiết kế đánh số khác nhau
(F15 / F17) — bản final là chuẩn.

TanPhatAI cần làm: ghi FU-514 `CLOSED_PASS` (bản trace 03/04 → 31/05 có bản chép chỉ-đọc, sha256 `eb2292cc396ca589…`, cấm xoá · cấm dời); ghi FU-481: câu 15 gác F17 · F18 · F19.
