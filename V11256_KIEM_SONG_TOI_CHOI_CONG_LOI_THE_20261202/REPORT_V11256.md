# V11256 — Kiểm sống tối 02/12: FU-468 (/choi theo nháy) · FU-498 (cổng lợi thế theo nháy) — cả hai đóng (02/12/2026)

> Phiên: 02/12/2026 ~18:50 → ~19:20 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** (chỉ đọc máy chủ) · không đổi gì trên máy chủ

## 1. Tóm tắt

Hai việc cài sáng nay (G4 · V11229) chờ lượt thật buổi tối đã qua: trang `/choi` hiện và khoá đúng số chính thức của cả 3 miền, tiền tính theo nháy khớp một phép
tính lại độc lập tới từng đồng; cổng lợi thế 19:00 ghi đủ 3 dòng theo cách tính nháy mới. Đóng FU-468 · FU-498. Đọc log cổng lộ một chỗ G4 làm nửa chừng:
ô cổng trên `/monitoring` vẫn in «ĐỦ ĐIỀU KIỆN đặt tiền ở: MB» trong ô xanh, trái quyết định của owner (QD-086 C9) — mở FU-513, sửa tối nay.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. `/choi` (FU-468), đọc 18:50 sau kết quả MB: bảng hiển thị `v10861_choi_display_output` = khoá `money_board_daily_lock` = số official cả 3 miền (MN 94 · MT 70, 15 ·
   MB 39, 74); khoá ghi 15:43:01 · 16:56:01 · 17:56:01, method `*_OFFICIAL_V1`, nguồn `CAPITAL_LOCK`.
2. Tiền theo nháy: gọi đúng hàm mà route `/api/admin/choi-history` gọi (`compute_view`) trên kết nối chỉ đọc (`mode=ro` + `query_only` — ghi là lỗi), so với tính
   lại độc lập theo công thức q08 (đọc thẳng `final_bundles` + `lottery_results`, bộ tách số giải riêng): MN 3 đài · 0 nháy · vốn 2.700.000 · lãi −2.700.000 · MT 2 đài ·
   2 nháy · vốn 3.600.000 · trả 9.800.000 · lãi +6.200.000 · MB 1 đài · 1 nháy · vốn 2.700.000 · trả 4.900.000 · lãi +2.200.000 — hai bên khớp tới đồng.
3. q08 gốc chia (n − 1) khi tính độ lệch ⇒ không chạy được cho MỘT ngày — bộ kiểm chép nguyên phần tính theo ngày của q08.
4. Cổng lợi thế (FU-498): trước 19:00 bảng `edge_gate_daily` chưa có 3 cột mới; mã V11229 tự `ALTER TABLE … ADD COLUMN` ở lượt đầu (đọc mã trước giờ chạy). Lượt
   19:00 ghi 3 dòng `NHAY_V11229`; log cron 0 Traceback.
5. Chạy khô lại bảng override-watch lúc 18:51 (chuẩn bị lượt cài 19:30): vẫn ĐẠT, cộng dồn MN từ 01/08 vẫn «+4,9 tr · 7 cứu / 6 phá», «ĐANG ĐO» — giá trị bộ cài
   chờ ở bước kiểm sau cài vẫn đúng.
6. **Phát hiện (FU-513):** log cổng 19:00 in «MB: ĐỦ ĐIỀU KIỆN đặt tiền» (cửa sổ 90 ngày MB mở: +9,14pp · z 2,05). Đọc mã: `compute_view().ket_luan` đưa đúng
   chữ đó lên `/monitoring` trong ô XANH «CỔNG MỞ», ngay dưới nhãn G4 đã duyệt «Cổng «mở» do may là chuyện bình thường — không dùng để đặt tiền» (QD-086 C9). Ảnh 4/4
   owner duyệt chỉ có phần chữ tĩnh, nên chạy khô G4 không lộ chỗ trái này. MB 90 ngày mở 10 ngày từ 22/10, chập chờn — đúng hiện tượng «mở do may». Đây là việc làm
   nửa chừng của chính agent ở G4 (A58) — sửa tối nay khung 21:40, sau lượt cài override-watch.

## 4. Hướng xử lý và vì sao chọn

Kiểm tiền bằng hai cài đặt độc lập (hàm của trang và công thức q08) thay vì đọc lại số trang tự tính — một phép tự soi mình không chứng minh được gì. Gọi hàm trang
trên kết nối chỉ đọc thay vì gọi route admin qua mạng: cùng mã, không cần khoá đăng nhập, và chắc chắn không ghi.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261202/kiem_chieu/fu468_choi_tien.py` · `fu498_edge_gate.py` — công cụ chỉ đọc (mới).
- Sổ: FU-468 · FU-498 → `CLOSED_PASS` · sổ tương tác thêm một dòng CẬP_NHẬT 18:31.

## 6. Cổng kiểm

    KQ_FU468: k1=DAT k2=DAT k3=DAT
    KQ_FU498: dong=3 nhay_v11229=3 mien=['MB', 'MN', 'MT'] traceback=0

Bằng chứng: `evidence/fu468_choi_tien_20261202_out.txt` · `evidence/fu498_edge_gate_20261202_out.txt`.

## 7. Vướng vấp

q08 không chạy được cho một ngày (chia n − 1) — xử bằng cách chép phần tính theo ngày (mục 3.3).

## 8. Gỡ về

`git revert` commit của bản này (tài liệu + công cụ đọc) — không có gì trên máy chủ cần gỡ.

## 9. Theo dõi tiếp

- 19:30–19:55: cài bảng override-watch tính theo nháy (FU-494 (3)) — bản riêng.
- 21:40: cài chỉ-chú-thích FU-250 (`_v10861`) + FU-401 (chú thích C25) — bản riêng.
- 21:40: FU-513 — đổi chữ động của cổng lợi thế sang đúng nhãn C9 (chạy khô + ảnh trước/sau trước khi cài; cần restart).
- Sáng 03/12: Câu D phần MN (FU-485/486/489/490/491/492/506).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) · QD-086 C9 (01/12): cổng «mở» do may — không dùng để đặt tiền | `docs/SO_TUONG_TAC_OWNER.md` · sổ quyết định |
| `CODE_DID` | `/choi` khoá + hiện số official; tiền theo nháy khớp tới đồng; cổng 19:00 ghi theo nháy; ô cổng vẫn in «ĐỦ ĐIỀU KIỆN đặt tiền ở: MB» | `evidence/` · `_v10945_edge_gate.py` |
| `DOC_SAID` | FU-468 «tiền theo nháy» · FU-498 «lượt 19:00 ghi 3 dòng NHAY_V11229» | `docs/FOLLOW_UP_TRACKER.md` |

**Lệch giữa các lớp:** `OWNER_SAID` (C9) ≠ `CODE_DID` (chữ động của ô cổng) — mở FU-513, sửa tối nay.

TanPhatAI cần làm: cập nhật FU-468 · FU-498 → `CLOSED_PASS`; theo dõi FU-513 (ô cổng lợi thế /monitoring trái QD-086 C9 — sửa khung 21:40 tối 02/12).
