# V11237 — FU-304: rút lại tại chỗ gốc RL-076 (DO_TIEN) · FU-377 đóng — chỉ tài liệu (02/12/2026)

> Phiên: 02/12/2026 ~13:25 → ~13:40 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS**

## 1. Tóm tắt

- **RL-076 (FU-304):** V11003 (06/08) ghi nhóm `DO_TIEN` có 15 dòng và hai phép đối chứng trên đó. Số này đếm trên bản DB local cũ. Thật ra là 45 dòng
  / 3 ngày / 45 luật, và đo lại trên dữ liệu tươi thì z đổi dấu (−0,33 · +0,26). Đính chính đã có ở V11010 · V11011 từ 07/08; bản này gắn ghi chú tại chỗ gốc.
- **FU-377:** khung «MB lỗi PHỦ / MN-MT lỗi CHỌN» (03/07) không có chỗ gốc trong hai kho, nên đóng.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Đính chính DO_TIEN đã công bố ở REPORT_V11010 (hàng 7 + đoạn (b)) và REPORT_V11011 (bảng đo lại) — nhưng REPORT_V11003 gốc không có ghi chú.
2. `git log -S «lỗi PHỦ» --all` ở cả hai kho: lần đầu là V11039 (08/08), chính bản bác bỏ ⇒ báo cáo 03/07 không có trong git.
3. «Trang V6» (FU-304) không có trong hai kho.

## 4. Hướng xử lý và vì sao chọn

Chỉ chèn ghi chú tại chỗ gốc còn trong kho; không lập RL cho FU-377 vì thiếu phép đo tái lập (RM-11) — ghi thẳng là thiếu.

## 5. Đã làm gì (CODE_DID)

Hai ghi chú RL-076 (dưới bảng nhãn + dưới bảng đối chứng) tại REPORT_V11003_V11005 (kho công khai) + CHANGELOG § V11003; sổ rút lại +RL-076; FU-304 `CLOSED_PASS` · FU-377 `CLOSED`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| điều đúng còn nguyên tại REPORT_V11010 / V11011 (`assert`) | ĐẠT |
| `git log -S` hai kho lần đầu = V11039 (`assert`) | ĐẠT |
| neo đúng 1 dòng · chỉ chèn · `_v11085` (sổ mới) + `_v11088` | xem `evidence/` |

## 7. Vướng vấp

Ghi RL-076 vào sổ rút lại xong, cổng `_v11085` CHẶN bản đã chèn: dấu hiệu «`DO_TIEN` | 15 | chấm» ở bảng nhãn cách ghi chú 11 dòng (cổng soi 6 dòng) — đúng thiết kế. Thêm một ghi chú ngắn ngay dưới bảng nhãn rồi chạy lại; ghi chú đã chèn ở CHANGELOG được bộ chèn nhận ra và bỏ qua.

## 8. Gỡ về

`git revert` commit V11237 ở hai kho.

## 9. Theo dõi tiếp

FU-473 (hạn 05/12) · FU-482 (hạn 06/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | DB máy chủ 07/08: 45 dòng DO_TIEN | REPORT_V11010 · V11011 |
| `DOC_SAID` | V11003: 15 dòng | kho công khai (đã gắn ghi chú) |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ.

TanPhatAI cần làm: đồng bộ RL-076 vào sổ của TanPhatAI; FU-304 · FU-377 đóng.
