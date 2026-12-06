# V11301 — owner duyệt (QD-098): FU-532 + FU-528 ĐÃ CÀI · FU-526 nghiệm thu, đóng (07/12/2026)

> Phiên: 06–07/12/2026 khuya · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): FU-532 **DEPLOYED** (tệp tĩnh) + đã kiểm trên tệp đang phục vụ · FU-528 **DEPLOYED**
> (một lần khởi động lại) + đã kiểm bằng mô-đun đang phục vụ · kiểm sống sau lượt xổ 07/12 (**chưa RUNTIME_PROVEN**) · không đổi số official, không gọi AI.

## 1. Tóm tắt

- **Owner duyệt ba mục «Cần anh» của tin V11300 ⇒ QD-098** (nguyên văn mục 2). Không hiểu là duyệt Q2 · Q3 · Q10 · Q11 · Q12 · B/C (không nằm trong «Cần anh»).
- **FU-532 — ĐÃ CÀI 07/12 00:02:16** (`fu532/cai_fu532.py --cai`, phiếu `fu532/phieu_cai_fu532.md`): tệp phục vụ `9788240a…` → **`1f5d8252a3187fe3`** · khách chưa
  đăng nhập 401 ở /choi · bảng vốn · lịch sử /choi · **nội dung** dòng cũ 4 bảng khoá giữ nguyên (băm từng bảng trước = sau) · không khởi động lại.
  **Kiểm trên tệp đang phục vụ** (`kiem_sau_cai_fu532.py`): sha = bản duyệt · payload thật 16:45 (MT/MB chưa xổ) 0 lỗi · 18:40 (đã xổ) 0 lỗi · lỗi mạng vẫn
  «Chưa tải được (offline?)» · ảnh `fu532/anh_fu532_sau_cai_dang_phuc_vu_1645.png` (MT 06/12 «64 ⏳ · 65 ⏳ — ⏳ CHỜ KẾT QUẢ»).
- **FU-528 — ĐÃ CÀI 07/12 00:07:33** (`fu528/cai_fu528.py --cai`, phiếu `fu528/phieu_cai_fu528.md` viết TRƯỚC khi cài): mô-đun `_v10759_money_board.py`
  `d2d6b52b…` → **`6b7d94ec5429ad07`** (py_compile trên máy chủ trước khi thay) · một lần khởi động lại `lottery`: **PID 2670665 → 2848636** · 19 «Added job» ·
  0 Traceback · health 200 · khách 401 · nội dung dòng cũ 4 bảng khoá giữ nguyên. **Kiểm bằng mô-đun đang phục vụ** (tải từ máy chủ, phát lại 21:00 từng ngày
  28/11 → 06/12 trên bản chép cắt dữ liệu sau D): nhãn = dòng khoá **27/27** (trước cài 13/27 khác); MT 05/12 hiện CÂN NHẮC = khoá.
- **FU-526 /choi v2 — nghiệm thu (owner) ⇒ CLOSED_PASS.**
- **Kiểm sống còn lại (07/12):** trước giờ xổ — dòng 07/12 ở bảng lịch sử hiện «⏳ CHỜ KẾT QUẢ», sau giờ dò hiện ✓/✗ (FU-532); sau mốc chốt MN 16:00 · MT 17:00 ·
  MB 18:00 — nhãn trang = dòng khoá (FU-528). Q7 đo lại sáng 07/12 (hẹn giờ nền 07:35).

## 2. Owner yêu cầu gì (nguyên văn + giờ)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* | XÁC_NHẬN · YÊU_CẦU |

## 3. Đào bới / phát hiện

| việc | kết quả |
|---|---|
| job nội bộ + cron máy chủ quanh 00:00 (để chọn giờ khởi động lại) | job gần nhất 05:00; cron mỗi giờ phút :05 + máy 00:16 ⇒ bộ cài FU-528 chặn thêm 00:15–00:17; khởi động lại 00:07:33 |
| số «Added job» kỳ vọng | 19 (đếm journal lần khởi động 05/12 21:41:55) |
| phép kiểm sau cài FU-532 / FU-528 | mục 1 |

## 4. Hướng xử lý và vì sao chọn

- Lời owner trả lời đúng ba mục «Cần anh» ⇒ thi hành đúng ba mục, ghi QD-098 (nguyên văn + `kiem_code` `_v20261207_kiem_qd098.py`, thử chặn 8/8).
- Cài ở khung hợp lệ gần nhất (00:0x, ngoài giờ cấm, tránh phút :04–:06) — FU-532 trước (không khởi động lại), FU-528 sau (một lần khởi động lại).
- 4 bảng khoá kiểm bằng NỘI DUNG dòng cũ (đính chính phạm vi V11298 — TanPhatAI).

## 5. Đã làm gì

`fu532/cai_fu532.py --cai` · `fu532/kiem_sau_cai_fu532.py` · `fu528/phieu_cai_fu528.md` · `fu528/cai_fu528.py --cai` · `fu528/do_fu528.py --tep-phuc-vu` ·
`v11301/so_qd098.py --ghi` · `web/backend/_v20261207_kiem_qd098.py` (+ `--thu-chan`) · kho: `web/frontend/choi.html` + `web/backend/_v10759_money_board.py` = máy chủ.

## 6. Cổng kiểm

`KIEM_TRUOC_FU532=DAT` · `CAI_FU532=DAT` · `KIEM_SAU_CAI_FU532=DAT` · `KIEM_TRUOC_FU528=DAT` · `THU_GIO_CAM_FU528=DAT` · `CAI_FU528=DAT` · `DO_FU528=DAT` (mô-đun phục vụ, 0/27) ·
`KIEM_QD098=DAT` · `THU_CHAN_QD098=DAT 8/8` · `_v11019` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông
điệp commit.

## 7. Vướng vấp

- Lúc chạy kiểm trước FU-528 đồng hồ ở phút :04 ⇒ đợi qua phút cấm rồi mới cài (00:07).
- Phát lại «mô-đun đang phục vụ» in dòng «bản sửa staging» trước dòng «mô-đun đang phục vụ … sha 6b7d94ec…» — mô-đun phục vụ ghi đè bản staging; hai bản cùng sha.

## 8. Gỡ về

FU-532: `python docs/phien_20261206/fu532/cai_fu532.py --go-ve` (chép bản v2 đã giữ, < 1 phút, không khởi động lại) · FU-528: `python docs/phien_20261206/fu528/cai_fu528.py --go-ve`
(chép mô-đun cũ đã giữ + khởi động lại `lottery` + so PID, < 2 phút) · kho: `git revert`.

## 9. Theo dõi tiếp

- FU-532 · `DEPLOYED_PENDING_LIVE_VERIFY` — kiểm sống 07/12 trước/sau giờ dò.
- FU-528 · `DEPLOYED_PENDING_LIVE_VERIFY` — kiểm sống 07/12 sau từng mốc chốt (nhãn trang = dòng khoá).
- FU-524 · Q7 — đo lại sáng 07/12 07:35 (hẹn giờ nền).
- FU-533 (B/C) · Q2 · Q3 · Q10 · Q11 · Q12 — vẫn chờ anh (không thuộc QD-098).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~23:55 «mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây» | `docs/SO_TUONG_TAC_OWNER.md` · QD-098 |
| `CODE_DID` | choi.html phục vụ `1f5d8252…` (00:02:16) · `_v10759_money_board.py` phục vụ `6b7d94ec…` (00:07:33, PID 2848636) | `cai_fu532_out.txt` · `cai_fu528_out.txt` |
| `DOC_SAID` | phiếu cài FU-532 · FU-528 (6 mục, viết trước khi cài) | `fu532/phieu_cai_fu532.md` · `fu528/phieu_cai_fu528.md` |

**Lệch:** không.

TanPhatAI cần làm: ghi QD-098 (owner duyệt 06/12 ~23:55 ba mục: FU-532 · FU-528 · nghiệm thu /choi v2) ; ghi FU-532 ĐÃ CÀI 07/12 00:02:16 (sha 1f5d8252a3187fe3) và FU-528 ĐÃ CÀI 07/12 00:07:33 (sha 6b7d94ec5429ad07, PID 2670665 → 2848636) — cả hai đã kiểm trên thứ đang phục vụ, chờ kiểm sống sau lượt xổ 07/12 ; ghi FU-526 đóng ; Q2 · Q3 · Q10 · Q11 · Q12 · B/C vẫn chờ anh ; không có mã đi trước tài liệu.
