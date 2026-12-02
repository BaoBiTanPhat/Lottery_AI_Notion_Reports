# V11233 — Rà 118 mục FOLLOW-UP quá hạn theo QD-071: 84 đóng có căn cứ · 34 giữ với hạn mới · quá hạn 118 → 0 (02/12/2026)

> Phiên: 02/12/2026 ~12:35 → ~13:00 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS** — chỉ sổ, không đổi mã đang phục vụ

## 1. Tóm tắt

Briefing đầu phiên báo 118 mục theo dõi quá hạn. Bản này rà từng mục một lượt, đúng điều kiện của QD-071 (rà lại, mỗi mục một kết cục, hạn mới
cho mục giữ, cấm đóng hàng loạt mù). Kết quả: **84 mục đóng** (mỗi mục một khối mới kèm căn cứ), **34 mục giữ** với hạn mới theo mức ưu tiên
thật. Quá hạn còn **0**, treo còn **99**. 13 mục cần owner trả lời, gom ở mục 9.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Agent rà 118 mục** (đọc thân bản mới nhất, đối chiếu QD-084 → QD-089, CHANGELOG, mã): đề xuất 49 «đã bị thay» · 26 «đã làm» · 7 gộp ·
   21 agent làm · 13 cần owner · 2 theo dõi.
2. **Kiểm máy 82 dòng đóng/gộp:** trạng thái khớp sổ 82/82; câu trích có trong nguồn 67/82; 15 dòng gắn cờ —
   tra tay đều có thật (khác định dạng hoặc diễn đạt).
3. **Ba đề xuất đổi sau khi đọc thân:** FU-213 (phép so AUC cũ/mới lệch cửa sổ) và FU-288 (phép thử học lại chỉ nạp mô-đun) là lỗi của chính
   cổng học lại, vẫn còn đối tượng ⇒ gộp FU-493; FU-324 (dọn lối ghi không đóng) mới có cổng chặn lối mới, lối cũ còn ⇒ giữ.
4. **Ba mục đóng thêm sau phép đo chỉ đọc:** FU-456 (lần đào luật 30/11 ghi đúng nhật ký, 105 khoá) · FU-278 (30 ngày không có bản ghi trễ
   hạn chốt ở đường official; bản ghi sau giờ xổ chỉ nằm ở một bảng shadow đã dừng) · FU-307 (con số «57/90» của V10978 tái lập được theo
   định nghĩa gốc — FU-243 đo lại 57/91).
5. **Bẫy bộ đọc:** cụm «quá hạn DD/MM» trong tiêu đề khối bị đọc thành hạn (xem mục 7).
6. **Phát hiện phụ:** QD-015 → QD-018 còn `ACTIVE` dù đã bị QD-084/085 thay một phần (RM-19) · mã đọc trùng cũ · «hạn LX» ở tiêu đề không
   xoá hạn cũ.

## 4. Hướng xử lý và vì sao chọn

- Không đóng theo bảng đề xuất nguyên xi: QD-071 cấm đóng mù, nên mỗi dòng đóng phải qua kiểm máy, và dòng nào lý do là suy luận thì đọc thân.
- Mỗi mục một khối mới ở đầu sổ (sổ chỉ thêm, không sửa khối cũ); khối đóng ghi trạng thái trước + căn cứ; khối giữ ghi hạn mới + mã đọc mới
  khớp hạn (§58), cấp qua `_v11044` để không trùng.
- Hạn mới theo mức ưu tiên (RM-06): việc tài liệu 03–05/12 · công cụ local 09–16/12 · việc đụng mã đang phục vụ = cửa sổ bảo trì tháng 12
  (đề xuất 13/12) · câu hỏi owner 09/12.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `docs/FOLLOW_UP_TRACKER.md` | +122 khối (84 đóng · 34 giữ · 4 đích gộp) |
| `docs/phien_20261202/ra_soat_qua_han/` | bảng đề xuất · bảng kết quả · kiểm máy · phép chỉ đọc + đầu ra |
| `web/backend/_v11233_ra_soat_qua_han.py` · `_v11233_ghi_tai_lieu.py` | bộ ghi sổ · bộ ghi bốn mặt |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| trạng thái sổ = trạng thái bảng (bộ ghi `assert` từng dòng) | 118/118 |
| bộ đọc sau ghi: quá hạn · mồ côi · thiếu mã đọc | 0 · 0 · 0 |
| `_v11044` số hiệu + mã đọc | xem `evidence/` |
| cổng báo cáo ① + ② | chạy sau commit |

## 7. Vướng vấp

Lần ghi đầu, tiêu đề khối có cụm «(rà quá hạn 02/12)». Bộ đọc lấy hạn từ mẫu `hạn DD/MM` đầu tiên trong tiêu đề ⇒ FU-300 (không có hạn) bị
tính đến hạn hôm nay. Phát hiện ngay khi kiểm bằng bộ đọc; đổi cụm thành «(rà mục quá hạn ngày 02/12)» ở đúng 122 khối, trước khi commit.

## 8. Gỡ về

`git revert` commit V11233 — các khối chỉ được thêm ở đầu sổ, khối cũ không bị sửa.

## 9. Theo dõi tiếp

**13 câu hỏi owner** (hạn trả lời 09/12; FU-445 03/12):

- **FU-337** — Prompt AI còn bơm «TOP 5 GỢI Ý … Gan» + «GAN CAO» + «HOT» (gpt_analyzer.py:2426, trái V11001) — gỡ nốt không? Gỡ sẽ đổi số official một số ngày ⇒ nếu duyệt thì cài sau chu kỳ xổ.
- **FU-299** — MB thiếu MN(D) ở tầng ML (`_ADJACENT_REGIONS['MB'] = ['MT']`, lệch spec owner) — sửa + học lại trong cửa sổ bảo trì (đổi số), hay ghi «không làm» theo QD-085?
- **FU-261** — «Xong = bất động» (t10_chot bỏ lượt khi miền đã đủ output, đụng bộ ghi `final_bundles`) — làm trong cửa sổ bảo trì, hay đóng và giữ hai mốc giờ như nay?
- **FU-445** — Anh mở /du-doan → MT ngày 28/08: có thấy bạch thủ 11 kèm nhãn DEGRADED không? (agent không tự đăng nhập phiên admin)
- **FU-255** — Duyệt mục 4 của demo `_v11210_demo_nhan_preview.html` (khối «Cảnh báo hệ thống» trên /monitoring) để đưa lên trang thật không?
- **FU-224** — API lọc 2 số cuối (giao diện không dùng): bỏ hay giữ?
- **FU-449** — (vận hành máy chủ — chi tiết ở kho riêng)
- **FU-462** — Đợt 3 dọn dữ liệu (bảng shadow cũ · log · tệp DB rác · dời script): làm theo nhóm hay để nguyên?
- **FU-301** — Chuẩn hoá múi giờ toàn hệ (536 chỗ `now`/`localtime`): làm dần trong cửa sổ bảo trì, hay đóng và chỉ giữ bảng 5 quy ước §55?
- **FU-188** — Áp «không bù» như FU-444 (QD-086 C10) cho 4 báo cáo 31/07 (V10896 · V10901 · V10905 · V10906) không?
- **FU-375** — Áp «không bù» như FU-444 cho 8 commit 25/07 (V10846 · V10847 · V10850–V10854, trước A55) không?
- **FU-409** — 48 bản vá cũ (`artifacts/v11087_ban_va/`): đóng hẳn không áp (Câu D đã sửa đường dự đoán, lane đã dừng), hay rà từng bản?
- **FU-443** — Thêm khoá tiến trình cho `_doc_prepend.prepend()` để hai tiến trình ghi cùng lúc không nuốt nhau — duyệt không?

**Cửa sổ bảo trì tháng 12 (đề xuất 13/12, owner chốt ngày):** FU-257 · FU-263 · FU-267 · FU-324 · FU-327 · FU-429 · FU-434 · FU-493 (gộp FU-213 · FU-288 DT-03).

**Việc agent sắp tới:** FU-304 · FU-377 · FU-436 · FU-437 (chèn rút lại tại chỗ gốc — cùng đợt rút lại chiều 02/12, hạn 03/12) · FU-308 (05/12)
· FU-454 (lượt thứ Hai 07/12) · FU-250 · FU-266 · FU-289 · FU-302 · FU-441 (09/12) · FU-294 · FU-296 (16/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 122 khối sổ; không đổi mã đang phục vụ | `evidence/` · `docs/FOLLOW_UP_TRACKER.md` (kho riêng) |
| `DOC_SAID` | QD-071: «rà lại MỘT LƯỢT … kèm hạn mới từng mục … CẤM đóng hàng loạt mù» | `docs/OWNER_DECISION_LEDGER.json` QD-071 |

**Lệch giữa các lớp:** QD-015 → QD-018 (`DOC_SAID` = `ACTIVE`) lệch với QD-084/085 (owner đã đóng thử nghiệm) — ghi ở phát hiện phụ, cần `thay_boi_mot_phan`.

TanPhatAI cần làm: đồng bộ V11233 vào sổ của TanPhatAI — 84 mục đóng / 34 mục hạn mới (bảng `evidence/BANG_KET_QUA_V11233_CONG_KHAI.md`); theo dõi 13 câu hỏi owner hạn 09/12 và ngày cửa sổ bảo trì tháng 12.
