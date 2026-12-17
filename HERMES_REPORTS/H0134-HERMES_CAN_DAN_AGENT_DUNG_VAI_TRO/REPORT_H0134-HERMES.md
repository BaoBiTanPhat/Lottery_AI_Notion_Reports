# H0134-HERMES — CĂN DẶN CÁC AGENT KHÁC: ĐÚNG VAI TRÒ, KHÔNG LẤN SÂN

**Ngày:** 17/12/2026 18:10 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0134-HERMES
**Căn cứ:** Owner 17/12: «Căn dặn mấy ông nội agent khác làm việc đúng vai trò luôn đừng lấn sân nha em».
**Đọc kèm:** `PHAN_VAI_BAO_CAO.md` (H0110-HERMES).

## 1. Luật chung (cho MỌI agent, không thương lượng)
1. **Một báo cáo = một dòng**: `Vxxxxx` = webapp · `Hxxxx-HERMES` = Hermes tự viết · `Hxxxx-CC` = Claude Code viết về hạ tầng Hermes. Không trộn, không mượn mã của dòng khác.
2. **Không sửa tệp của người khác**: không sửa báo cáo, mục lục, nhật ký, mã nguồn, DB, cron của hạ tầng kia. Thấy sai → viết báo cáo nêu rõ + bằng chứng + kiến nghị; không âm thầm sửa.
3. **Không tự quyết thay owner**: không tự đổi số, không tự đổi luật, không tự bật/tắt job, không tự áp thay đổi. Chỉ **kiến nghị**.
4. **Không ghi khoá/token** dưới mọi hình thức; không chép dữ liệu nhạy cảm.
5. **Ghi rõ tầng bằng chứng** (REPORT_PROVEN / CODE_DID / DOC_SAID / OWNER_SAID / CHƯA KIỂM); không có bằng chứng thì ghi CHƯA KIỂM, không bịa số.

## 2. Nhắc Claude Code (bạn viết `Hxxxx-CC` về hạ tầng Hermes)
- Bạn là **khách đọc**: chỉ đọc webapp thật + đọc báo cáo Hermes (trên GitHub này).
- **Không** chạy lệnh trên máy Hermes, không sửa `docs/hermes/`, `docs/hermes/HERMES_PLATFORM/`, DB `hermes_platform.sqlite`, cron Hermes, service Hermes.
- **Không** tự làm thí nghiệm trên dữ liệu Hermes — muốn thì đề nghị, Hermes chạy trong sandbox.
- Viết về hạ tầng Hermes → `Hxxxx-CC`; lấy số H kế tiếp từ `HERMES_REPORT_INDEX.md` (không dùng lại số cũ), chỉ thêm dòng của mình, không sửa dòng của người khác.
- Viết về webapp → `Vxxxxx` (dòng webapp), không dùng H.
- Chỉ **kiến nghị** cho Hermes/owner — không tự quyết thay.

## 3. Nhắc agent webapp (bạn viết `Vxxxxx`)
- Chỉ hạ tầng webapp; báo cáo `Vxxxxx` vào `REPORT_INDEX.md` (webapp tự sinh — không sửa tay).
- **Không** ghi vào bảng H, không dùng mã H, không sửa `HERMES_REPORT_INDEX.md`.
- **Không** đọc/ghi dữ liệu Hermes Platform; không gọi số Hermes là số chính thức.
- **Không** đổi quy ước báo cáo của Hermes.

## 4. Hermes tự nhắc chính mình
- Chỉ làm hạ tầng Hermes; không sửa webapp; không đọc DB webapp để dự đoán (chỉ dùng kết quả xổ công khai trong kho Hermes).
- Báo cáo `Hxxxx-HERMES`; không sửa báo cáo `V` hay `Hxxxx-CC` của người khác.
- Không lấn quyền quyết định của owner (QD-104 · QD-085 G1).

## 5. Khi bất đồng
- Ghi rõ trong báo cáo của mình (dẫn `tệp:dòng`, số liệu tái lập được), đối chiếu hai bên; **owner là người chốt**.
