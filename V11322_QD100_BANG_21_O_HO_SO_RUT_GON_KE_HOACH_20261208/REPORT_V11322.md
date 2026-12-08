# V11322 — QD-100 điểm 3 · 5 · 2 · 7: bảng 21 ô `NO_VERIFIED_WINDOW` · hồ sơ rút gọn Q12 / FU-537 / FU-462 · FU-537 e chế độ cảnh báo · kế hoạch trên bản sao · đối chiếu sản phẩm ↔ quyết định (08/12/2026)

> Phiên: 08/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc máy chủ + tài liệu / công cụ máy dev; không cài, không đổi
> cổng thật, không đổi prompt. Căn cứ: QD-100 (owner 08/12 ~11:32 «Xem xử lý tiếp đi em» + chỉ thị TanPhatAI).

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này KHÔNG tuyên bố hiệu quả bạch thủ nào — số ở đây là đếm ô / lượt / phiếu, không phải tỉ lệ trúng.

| điểm | việc | kết quả |
|---|---|---|
| 3 | bảng 21 ô miền × thứ (A-10 câu 3–4) | `fu525/MA_TRAN_21_O.md`: **21/21 ô `NO_VERIFIED_WINDOW`** (`REQUIREMENT_LOCKED · VALUE_PENDING_EVIDENCE`); bộ đài 8 tuần (DB máy chủ) khớp số đài trong mã 21/21; mỗi ô ~52 lượt/năm; «n cần» theo ô KHÔNG tính (chưa có phép thử đăng ký — RM-21 cấm mượn n) |
| 3 | hồ sơ Q12 rút gọn | `chi_thi_0812/HO_SO_RUT_GON_Q12_FU537_FU462.md` §1: 22 mã thành 5 nhóm (giữ · đầu vào máy A1 · dữ kiện D1–D6 · sửa chữ · trình riêng), MỖI mục có tác động + phép kiểm + khuyến nghị; cách trả lời gọn theo nhóm có ngoại lệ |
| 5 | FU-537 | phương án e chạy **CHẾ ĐỘ CẢNH BÁO** trong `day_cong_khai.py` từ bản này (chỉ in + ghi `fu537/canh_bao_e.jsonl`, không chặn, cổng thật `_v11085` giữ nguyên); thử trên V11287: bắt đúng 2 chỗ đã biết |
| 6 | FU-462 | hồ sơ §3: phạm vi cũ / mới + các phép phải chạy trước khi xin duyệt (sáng 09/12) — rủi ro: nguồn và đích cùng một ổ trên máy dev (dời cho gọn, không thêm bản dự phòng) |
| 2 | kế hoạch Q2 tiếp | `KE_HOACH_Q2_TIEP.md`: A đối chiếu MT nguồn thứ hai (60 ngày, 2/3 trang công khai, so từng giải — chỉ đọc) · B seed / cutoff trên bản chép (B1–B5, đăng ký trước) · C ca kiểm FU-538 |
| 7 | F05 / FU-493 | kế hoạch 4 ca trên bản chép (model hỏng · model chạy được nhưng sai · mất lượt · biên bản) — ở kho riêng cùng F05 (vận hành máy chủ không công khai); CHƯA chạy |
| mục 1 | sản phẩm ↔ quyết định | `DOI_CHIEU_SAN_PHAM_QD.md`: bạch thủ · ghi đè MN · Lô 3 Càng · Xiên 3 (thẻ) KHỚP; thẻ «Lô 2 Số» khớp một phần (tên trái D-18 — đổi tên «Số phụ» vào ảnh phần 2); **xiên 2 ngày ghi đè: CHƯA CÓ QUYẾT ĐỊNH** — khuyến nghị giữ tới khi FU-183 đo xong (26/02/2027) |
| — | FU-538 | mở mục: ca kiểm /choi khi kết quả bị sửa sau xác minh · cờ xác minh cũ (bài TanPhatAI mục 1) |

> ⚠ **ĐÍNH CHÍNH — RL-114 (08/12/2026 · bài TanPhatAI owner chuyển 08/12 chiều · REPORT_V11322 mục 1):** phép đo FU-183 (`_v10918_override_watch.compute_view`) chỉ đọc số bạch thủ của bundle MN và số hạng 1 khi không ghi đè — **không đọc xiên 2** ⇒ đổi xiên 2 ngày ghi đè không làm thay đổi phép đo đó. Câu «đổi xiên 2 bây giờ sẽ trộn thêm một biến vào phép đo đó» là SAI và khuyến nghị «giữ tới khi FU-183 đo xong (26/02/2027)» không có căn cứ phải chờ: đây là câu hỏi sản phẩm, anh quyết lúc nào cũng được. Ví dụ trước/sau: 19 ngày ghi đè từ 01/08 · 8 ngày xiên 2 sẽ đổi cặp · 0 ngày đổi trạng thái dò (`XIEN2_NGAY_GHI_DE.md`, V11325). Quyết định đã dựa vào câu sai: chưa có (anh chưa quyết). Chi tiết: sổ rút lại (kho riêng) RL-114.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — kèm bài TanPhatAI (`chi_thi_0812/BAI_TANPHATAI_0812_NGUYEN_VAN.md`; 7 điểm = QD-100) | YÊU_CẦU |

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: mục này không tuyên bố hiệu quả — đếm ô / đài / lượt.

- Bảng 21 ô: cửa sổ trong payload hiện là mặc định toàn hệ ở MỌI ô (bảng A-10 §3); ứng viên 1W–8W · 12W · 16W chỉ là backtest trong mẫu; phép ngoài mẫu duy nhất là
  toàn hệ (V11212 — không có quy luật khai thác). Tìm thêm: `main._get_ai_policy_for_region_weekday` là một bảng 21 ô (AI_PRIMARY / SUPPORT / BLOCKED) không có chiều
  cửa sổ, chỉ được gọi trong hàm ghi bảng quan sát ngày đã đóng — không vào phiếu / số; cũng là luật theo ô chưa có bằng chứng (ghi nhận).
- Bộ cào lấy kết quả từ 3 trang công khai, trang về trước thắng, không so giá trị; bảng `lottery_results` không ghi nguồn ⇒ đối chiếu nguồn thứ hai phải đọc lại trang.
- Sản phẩm: thẻ «Lô 2 Số (tham khảo)» vẫn hiện trên /du-doan — chấm riêng (`lo2_status`) đúng ý D-18 «số phụ chấm riêng, không cộng BT» nhưng tên trái «không Lô 2»
  (đã ghi nhận 03/12 ở NOTION-D-18). Xiên 2 không có quyết định về ngày ghi đè.

## 4. Hướng xử lý và vì sao chọn

- Bảng 21 ô làm NGUỒN cho mục D5 (c) của Q12 (nhãn ô trong prompt) — không tự điền cửa sổ nào; không tính n theo ô vì chưa có phép thử (đúng A-10 câu 4 + RM-21).
- Hồ sơ rút gọn theo đúng góp ý TanPhatAI: gom nhóm nhưng quyết + kiểm TỪNG mục; A1 · D1–D6 lên đầu.
- FU-537: cảnh báo song song (không đổi cổng) — gom ca thật / giả từ các lần đẩy thật trước khi trình bật.
- Kế hoạch chỉ là kế hoạch: chạy khi đủ điều kiện (B đăng ký trước; C và kế hoạch điểm 7 chạy trên bản chép; không gọi API hãng).
- Kế hoạch điểm 7 để ở kho riêng cùng F05: nó mô tả cách hệ thống trên máy chủ chịu lỗi — loại vận hành bộ lọc công khai giữ ở kho riêng.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| bảng 21 ô | không có (RL-110: 0/21) | `MA_TRAN_21_O.md` · `ma_tran_21_o.json` · `ma_tran_21_o.py` (DB máy chủ chỉ đọc + mã) | V11322 | 21/21 `NO_VERIFIED_WINDOW` · bộ đài khớp mã 21/21 (đếm lại trong `ghi_tai_lieu_v11322.py`) |
| hồ sơ rút gọn | 22 mã rời (Q12 bản 4) | 5 nhóm, từng mục có phép kiểm | V11322 | — |
| `day_cong_khai.py` | chỉ cổng thật | + `canh_bao_e()` (chỉ in + ghi sổ) | V11322 | thử V11287: 2 chỗ (RL-104 · RL-105) · V11320: 0 · sổ thật không bị ghi khi thử |
| kế hoạch A–C · kế hoạch điểm 7 (kho riêng) · đối chiếu sản phẩm | — | 3 tài liệu | V11322 | — |
| theo dõi | — | FU-538 | V11322 | — |

## 6. Cổng kiểm

- Không cài. `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit. Bước cảnh báo e chạy lần đầu
  ở chính lần đẩy bản này (kết quả in trong thông điệp commit công khai).

## 7. Vướng vấp

- Không có vướng mới.

## 8. Gỡ về

- Không đổi gì đang chạy. `canh_bao_e()`: xoá một dòng gọi trong `day_cong_khai.py` (công cụ máy dev).

## 9. Theo dõi tiếp

- **Chờ anh:** Q12 theo hồ sơ rút gọn (quyết từng mục) · xiên 2 ngày ghi đè (khuyến nghị giữ) · FU-523 duyệt từng khung · FU-500 nhóm khoá · cửa sổ bảo trì tháng 12.
- **Agent:** chạy kế hoạch A (đối chiếu MT nguồn thứ hai) · B (đăng ký trước rồi chạy trên bản chép) · C (FU-538) · kế hoạch điểm 7 (kho riêng); FU-537 gom ca
  cảnh báo e.
- Chiều/tối 08/12: kiểm chạy thật MT (16:50) · MB (~17:46) — báo riêng từng miền · Q7 (~18:15) · cài đợt tối sau 18:45.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» + chỉ thị (QD-100) | `SO_TUONG_TAC_OWNER.md` · `chi_thi_0812/BAI_TANPHATAI_0812_NGUYEN_VAN.md` |
| `CODE_DID` | payload dùng cửa sổ mặc định toàn hệ ở 21/21 ô · thẻ «Lô 2 Số» còn hiện · xiên 2 theo hạng, không theo BT ghi đè | `evidence/MA_TRAN_21_O.md` · `evidence/DOI_CHIEU_SAN_PHAM_QD.md` |
| `DOC_SAID` | A-10 câu 3 đòi nhãn theo ô (`NO_VERIFIED_WINDOW`) · D-18 «không Lô 2» | `fu525/a10_nguyen_van.md` · NOTION-D-18 |

TanPhatAI cần làm: ghi bảng 21 ô (21/21 NO_VERIFIED_WINDOW) · hồ sơ rút gọn Q12 / FU-537 / FU-462 · FU-537 e chạy chế độ cảnh báo · kế hoạch A–C (điểm 7 ở kho riêng) ·
câu hỏi xiên 2 ngày ghi đè · mở FU-538; không có mã đi trước tài liệu.
