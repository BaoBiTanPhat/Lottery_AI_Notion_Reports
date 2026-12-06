# FU-532 — /choi: không hiện ✓/✗ trước khi có kết quả · đề xuất CHỜ ẢNH DUYỆT (chưa cài)

> 06/12/2026 tối · Lời anh qua TanPhatAI (bài dán ~21:40): *«Trước khi có kết quả và hệ thống dò xong thì không được hiện ✓ hay ✗; nên hiện "⏳ Chờ kết quả".
> Chỉ sau khi verify thành công mới hiện trúng hoặc trượt. Nếu thiếu dữ liệu hay dò lỗi thì phải báo đúng trạng thái, không được hiểu là trượt.»* (đây là câu của
> TanPhatAI ghi lại, không phải nguyên văn anh).

## Gốc lỗi (đọc mã + dựng lại)

- `web/frontend/choi.html` (bản đang chạy, sha `9788240ac71f83f6`) — panel «Lịch sử /choi»: dấu từng số vẽ bằng `x.hit ? ✓ : ✗` **không xét** ngày đó đã xổ chưa
  (dòng `return esc(x.number)+(x.hit? ' ✓'… : ' ✗')`). API `_v10877_choi_history.compute_view` trả `hit = false` cho số của ngày chưa có kết quả ⇒ trang vẽ ✗.
  Cột KQ đã đúng («CHƯA XỔ»), cột Nháy/Đài hiện «0». Tái hiện bằng dữ liệu thật đã lưu: 16:45 MT 06/12 «64 ✗ · 65 ✗»; 15:27 MN 06/12 «81 ✗».
- Các chỗ khác có dấu trên /choi v2 **đã đúng**: số chính (`dauSo`) và dòng kết quả (`dongKq`) xét `drawn` ⇒ «⏳»; cược phụ đọc trạng thái bộ dò ghi
  (WIN ✓ · LOSE ✗ · trống/PENDING ⏳ · N/A «—»); không đọc được ⇒ «?».
- **«Đã xổ» = có ít nhất MỘT dòng kết quả của miền-ngày** (`drawn = bool(stations)`). Nếu kết quả về dở dang (thiếu đài, phiếu giải chưa đủ) thì trang có thể
  vẽ ✗ sớm. Đo máy chủ (chỉ đọc, `do_ket_qua_do_dang_out.txt`): từ 01/08 **0 lần** bổ sung đài muộn (`RESCRAPE_INSERTED` 0), mọi đài cùng ngày ghi trong
  **cùng một giây** ⇒ chưa từng xảy ra trong 128 ngày gần nhất; đường mã thì vẫn có. **[ĐÍNH CHÍNH V11300 — bằng chứng «RESCRAPE_INSERTED 0» SAI CHỖ: đường bổ sung đài bị đóng băng sau khi dò xong mỗi ngày (`REGION_FROZEN_H2_ONLY` 384 dòng từ 01/08) nên không thể ghi. Bằng chứng đúng: lượt cào chính chỉ ghi khi đủ n/n đài (`[SCRAPE_COMPLETE] … stations OK` 307 dòng từ 01/08, không dòng nào thiếu đài) + mọi đài cùng ngày ghi trong cùng một giây; nhật ký giữ từ 27/03 (`docs/phien_20261206/ml_giai_doan/do_nhat_ky_rescrape_out.txt` · `do_nhat_ky_incomplete_out.txt`). Kết luận đúng chữ: chưa thấy dấu vết kết quả dở dang]**

## Đề xuất (CHỈ đổi hiển thị — không đổi số, không đổi cách chấm, không đụng API)

| trạng thái | panel lịch sử hiện nay | đề xuất |
|---|---|---|
| ngày chưa có kết quả | số «✗» · KQ «CHƯA XỔ» · Nháy 0 · Đài 0 | số «⏳» · KQ «⏳ CHỜ KẾT QUẢ» · Nháy/Đài «—» |
| đã có kết quả — trúng | ✓ (×nháy) | giữ nguyên |
| đã có kết quả — trượt | ✗ | giữ nguyên |
| lỗi API / mạng | «Chưa tải được (offline?)» | giữ nguyên (không vẽ dấu) |
| chưa đăng nhập | «Cần đăng nhập admin» | giữ nguyên |

Bản đề xuất: `choi_fu532_de_xuat.html` (sha `1f5d8252a3187fe3`, đổi đúng **3 dòng**). Ảnh trước/sau: `anh_fu532_lich_su_truoc_sau_1645.png`.
Phép kiểm (`de_xuat_fu532.py`, dữ liệu thật đã lưu 15:27 + 16:45): bản đang chạy **tái hiện lỗi 2 chỗ**; bản đề xuất **0 lỗi** (dòng chưa xổ không còn ✓/✗;
88 + 87 dòng đã xổ giữ đúng dấu theo API); lỗi API vẫn hiện «Chưa tải được (offline?)» ⇒ `FU532_DE_XUAT=DAT`.

**Phương án thêm (chưa làm, anh quyết):** API trả thêm «đủ đài theo lịch + phiếu giải đủ» để trang hiện «⏳ đang về x/y đài» thay vì ✗ khi kết quả dở dang —
đổi mã máy chủ (cần khởi động lại) cho một tình huống 128 ngày chưa gặp.

## Cài (khi anh duyệt ảnh)

Phiếu cài 6 mục theo `PRJ-INSTALL-CHECKLIST-001` dựng từ phiếu /choi v2 (một tệp tĩnh, không khởi động lại, ngoài giờ cấm, gỡ về < 1 phút) + **kiểm 4 bảng
bằng NỘI DUNG dòng cũ** (`choi/kiem_noi_dung_4_bang.py`), không chỉ số dòng + id. FU-528 (nhãn verdict tính lại sau xổ) theo dõi riêng, không gộp.
