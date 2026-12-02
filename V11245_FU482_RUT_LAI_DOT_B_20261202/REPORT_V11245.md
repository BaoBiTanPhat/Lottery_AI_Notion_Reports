# V11245 — FU-482 đợt B: rút lại tại chỗ gốc RL-083 · RL-084 (02/12/2026)

> Phiên: 02/12/2026 ~14:48 → ~15:00 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu; không chạm mã / máy chủ)

## 1. Tóm tắt

Tiếp đợt A (V11244), đợt B rút lại hai đề xuất READY của bảng IV.b: **RL-083** — con số «z = 2,81» của V10947 (combo-no-token MT) dùng nền của MỘT
đài; đo lại bằng thước chuẩn trong chính cửa sổ chọn: z +1,78, dưới ngưỡng Bonferroni ⇒ chưa phải lợi thế; kèm số «+3,01pp z +0,57» của bản rút lại
V11101 (không tái lập). **RL-084** — «lỗi câm 67 ngày» thật ra ≈ 104 ngày (26/04 → 08/08). Không quyết định nào bị đảo chiều.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-083 | N4 | «combo-no-token · MT · 21,56% so với bừa 16,49% · +5,07pp · z = 2,81» (V10947, 01/08) + «+3,01pp, z = +0,57» (bản rút lại V11101) | 16,49% là nền MỘT đài; thước chuẩn cùng cửa sổ 08/02 → 31/07: 158 ngày · 41,8% vs nền 35,1% · +6,70 điểm · z +1,78 (p một phía 0,046) — đo trong chính cửa sổ chọn, Bonferroni ⇒ ngưỡng z ≈ 3,25 ⇒ chưa phải lợi thế đã chứng minh; số V11101 không tái lập — `docs/tong_ket_20261129/bao_cao_cuoi/bu/mts_02_combo_no_token_mt.py` | không quyết định nào bị đảo chiều (V10952 đã chặn bật lại) |
| RL-084 | N6 | «LỖI CÂM 67 NGÀY» · «Từ 02/06/2026 tới 08/08/2026 05:41» (V11031 / V11032, 08/08) | «02/06» là đầu tệp trace máy chủ; trace cũ có 481 lượt gói 64 ký tự từ 26/04 16:49 ⇒ ≈ 104 ngày, ≥ 1.389 lượt — `bu/trace_cu_04_05_va_token_thang_5.md` · `tc45_03_out.json` | các phép so model bóng 26/04 → 08/08 chưa được phép kết luận; QD-042 không đổi |

1. Điều đúng kiểm tại nguồn trước khi ghi (assert trong `web/backend/_v11245_rut_lai.py`): dòng «gio TRON» của `mts_02_out.txt`; ba câu của
   `trace_cu_04_05_va_token_thang_5.md`; khoá `ctx_64` của `tc45_03_out.json` (n 481 · 2026-04-26 16:49:22 → 2026-05-31 17:52:28); câu Bonferroni
   của chính báo cáo công khai V10947.
2. Dòng V11165 `PROMPT_KNOWLEDGE_COVERAGE_MATRIX.md` ghi «🟢 đã rút đúng chỗ» cho ca V10947 — SAI: chỗ gốc chưa từng có ghi chú (nay mới gắn).
3. V11096 REPORT chép đôi cả đoạn (bản gọn ở «1. Tóm tắt» + bản giãn) — mọi dòng xuất hiện 2 lần.
4. «67 ngày» trần khớp nhầm «267 ngày» (DEHERD) và «867 ngày» (V11129) — dấu hiệu phải mang chữ «câm / vỡ / ẩn / sống».
5. «nửa đầu +9,57pp z 3,74» và «Hệ TỪNG có lợi thế thật ở MT» tính trên cùng nền 16,49% — rút theo, không có số chia đôi đúng để thay (chưa đo).

## 4. Hướng xử lý và vì sao chọn

Thử `_v11088 --tep` trên cả 10 tệp công khai TRƯỚC khi viết (bài học đợt A) — cả 10 sạch nên đợt B không phải bỏ tệp nào. Ghi sổ rút lại trước rồi
chạy khô để cổng `_v11085` thử chính dấu hiệu mới; chỗ nào ghi chú cách câu gốc quá 6 dòng thì đổi cách chèn (trên bảng / ngay dưới dòng).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 82 mục | 84 mục (RL-083 · RL-084) |
| kho riêng | — | 17 ghi chú / 4 tệp |
| kho công khai | — | 24 ghi chú / 10 tệp |
| sổ quyết định | — | `ghi_chu` QD-042 nối câu rút lại; `.md` sinh lại |
| FOLLOW_UP | FU-482 đợt A xong | FU-482 đợt A + B xong (giữ mở, hạn 06/12) |

## 6. Cổng kiểm

- `_v11088 --tep` trên 10 tệp công khai trước khi sửa: sạch cả 10.
- `_v11085` trên từng bản đã chèn: thoát 0 (lần chạy khô đầu chặn đúng V11101:123 — ghi chú cách 7 dòng; đổi sang chèn trên bảng).
- Sau khi ghi: `_v11085` `PRJ_RETRACTION=SACH` · `_v11088` `PRJ_WINDOW=SACH` (10 tệp sửa).

## 7. Vướng vấp

1. **V11096 chép đôi đoạn** ⇒ bộ chèn chung (đòi neo duy nhất) từ chối; viết `chen_lan` chèn theo lần xuất hiện.
2. **Bộ chèn báo khoảng cách tới dòng trống**, ghi chú thật nằm thêm 1 dòng ⇒ V11101:123 thành 7 dòng, cổng chặn đúng; đổi sang chèn trên bảng (4 dòng).
3. **Sửa bộ ghi bằng heredoc làm lọt ký tự xuống dòng thật vào chuỗi** (`"\r\n"`) ⇒ tệp `.py` hỏng cú pháp; sửa theo byte bằng tệp viết riêng
   rồi `ast.parse` lại — đúng bài học đã ghi trong sổ nhớ («viết Python bằng công cụ Write, không bằng heredoc»).

## 8. Gỡ về

`git revert` commit V11245 ở kho riêng và kho công khai (mọi thay đổi chỉ là dòng chèn thêm + 2 mục sổ + 1 câu `ghi_chu`).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): còn N2 (phần tài liệu sẵn; câu chữ RM-21 ở 6 tệp luật owner ký) và nhóm PARTIAL / NOT_READY theo danh sách.
- **FU-511** (owner, hạn 09/12): ba tệp công khai cũ bị cổng chặn dòng cũ (từ đợt A).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | thước chuẩn `mts_02` z +1,78; trace cũ 481 lượt gói 64 ký tự từ 26/04 16:49 | `web/backend/_v11245_rut_lai.py` (assert) |
| `DOC_SAID` | V10947 «z = 2,81» · V11101 «+3,01 z +0,57» · V11031 / V11032 «67 ngày, từ 02/06» · V11165 «đã rút đúng chỗ» | `CHANGELOG.md` · kho công khai |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở cả hai mục — nay mỗi chỗ gốc có ghi chú rút lại đủ bốn phần.

TanPhatAI cần làm: thêm RL-083 · RL-084 vào sổ rút lại của TanPhatAI (84 mục); mọi trang Notion còn trích «z = 2,81» / «lỗi câm 67 ngày» đọc kèm ghi chú; theo dõi FU-482 phần còn lại (hạn 06/12) và FU-511 (owner, hạn 09/12).
