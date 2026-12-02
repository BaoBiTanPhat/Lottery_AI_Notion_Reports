# V11231 — FU-494 (1) · (5) · (7): nhãn đài MN trong log cảnh báo · `/choi` xét «ghi trước mốc» theo cả ngày lẫn giờ · bộ cào dự phòng BTN → Bình Thuận — không đổi số (02/12/2026)

> Phiên: 02/12/2026 ~12:05 → ~12:30 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** (một restart) · chạy khô: `/choi` mã cũ = mã mới

## 1. Tóm tắt

FU-494 ghi 7 lỗi nhỏ về miền / thứ / đài. Bản này sửa ba lỗi không đổi số đang hiện:

- **(1) Bảng đài dự kiến trong log cảnh báo thiếu đài:** thứ 2/3/4 của MN bị đảo.
- **(5) Phép «ghi trước mốc» của `/choi`:** chỉ so giờ, bỏ ngày. Bundle ghi bù hôm sau cho ngày cũ có thể lọt vào chuỗi «chạy như thật».
- **(7) Bộ cào dự phòng:** gán mã đài BTN (Bình Thuận) thành Bạc Liêu.

Chạy khô cho thấy trang `/choi` tính bằng mã cũ và mã mới ra **y hệt**. Trong cửa sổ 60 ngày không có bundle nào tạo khác ngày, nên (5) chỉ chặn trước. Lỗi (7) đang tiềm ẩn và chưa làm hỏng dòng dữ liệu nào.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Lịch đài thật 10 tuần gần nhất** (đọc `lottery_results`):
   - MN thứ 2: TP.HCM · Đồng Tháp · Cà Mau.
   - MN thứ 3: Bến Tre · Vũng Tàu · Bạc Liêu.
   - MN thứ 4: Đồng Nai · Cần Thơ · Sóc Trăng.
   - MN thứ 5 đến Chủ nhật và toàn bộ MT khớp bảng cũ.
2. **Mã BTN:** chỉ có ở bộ cào dự phòng. Bình Thuận có 342 dòng, khớp lịch thứ 5. Có một dòng «Bạc Liêu» vào thứ 5 (09/04/2020), nhưng dòng đó là bộ đài thứ 3 bị nạp bù sai ngày trong thời kỳ tạm dừng xổ số, không do mã BTN.
3. **Bundle tạo khác ngày đích:**
   - `final_bundles`: 90 dòng tạo sau ngày đích, toàn bộ 28/02–29/03.
   - `du_doan_test_bundles`: 1.724 dòng, 04/04–06/06.
   - Từ 30/03, mọi bundle chính thức đều tạo cùng ngày.
4. **Hai mục FU-494 đã có tiến triển hoặc để lại:**
   - Mục (2), vốn MT theo số đài cùng thứ, đã sửa ở G4 (V11221).
   - Mục (3), override-watch đếm 1 nháy / đài, nếu sửa sẽ đổi con số owner đã dùng để giữ lớp ghi đè MN (QD-081 6c). Phải đo trước/sau và báo owner trước, nên không làm trong bản này.

## 4. Hướng xử lý và vì sao chọn

- (5) dùng một hàm `_truoc_moc` chung cho 7 chỗ, so ngày + giờ. Chuỗi có offset được đổi về giờ VN; chuỗi không đọc được thì loại, giống hành vi cũ.
- Chạy khô trên hai ảnh chụp dữ liệu tách riêng (mã cũ một ảnh, mã mới một ảnh), vì `/choi` có thể ghi khoá. Dùng chung một ảnh thì bên chạy sau đọc lại khoá bên trước vừa ghi.
- Cài ngay vì cả ba sửa đều không đổi số đang hiện, đã đo xong trước khi cài.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `web/backend/scheduler.py` | bảng đài MN thứ 2/3/4 trong log cảnh báo |
| `web/backend/_v10759_money_board.py` | `_truoc_moc` + thay 7 phép so chỉ-giờ |
| `web/backend/scraper.py` | `BTN` → Bình Thuận |
| `web/backend/_v11231_cai.py` | bộ cài (sinh từ bộ V11229, 13 phép thay đếm đúng) |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| K1 sha · biên dịch + 24 job cũ = mới | ĐẠT |
| K2 bộ cào: chỉ mã BTN khác, cũ Bạc Liêu → mới Bình Thuận | ĐẠT |
| K3 bảng đài mới khớp lịch thật 10 tuần; dòng khác không đổi | ĐẠT (lần đầu trượt do phép thử cắt cố định 1.600 ký tự — sửa phép thử) |
| K4 `/choi` `compute_board()` 3 miền: cũ = mới | ĐẠT |
| K5 `_truoc_moc` 9 ca | ĐẠT |
| cài: một restart · PID đổi · 24 job · 0 Traceback · admin 401 · BTN = Bình Thuận · `/choi` có `_truoc_moc` · `_v10647` 14 phép OK · QD-027 ĐẠT · 4 bảng khoá nguyên | xem `evidence/cai_v11231_dau_ra.txt` |

## 7. Vướng vấp

Phép thử K3 lần đầu cắt cố định 1.600 ký tự mã nguồn. Bản mới thêm hai dòng chú thích nên đoạn cắt bị lệch, sinh 5 «dòng khác» giả. Em sửa phép thử, không sửa mã.

## 8. Gỡ về

Chép bản trước-cài `.pre_v11231` của 3 tệp trên máy chủ về chỗ cũ rồi restart.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-494 (3): **đã đo chỉ đọc trưa 02/12** (`docs/phien_20261202/fu494_3/do_override_nhay.py` + `_out.txt`, kho riêng). Lớp ghi đè MN cửa sổ 01/08–25/11: số «+14,7 tr» của QD-081 6c đếm theo nháy chỉ còn **+4,9 tr**. Cửa sổ 60 ngày trước 01/08 (V10917): «+14,7 tr» đếm theo nháy là **+24,5 tr**. Dấu không đổi ở cả hai cửa sổ, nên quyết định giữ lớp MN không bị đảo. Lời rút lại RL-071 / RL-072 ghi ở đợt rút lại chiều 02/12 (chỉ tài liệu). Mã đếm theo nháy cài sau chu kỳ xổ tối 02/12 (số hiệu cấp lúc cài) | agent; owner được báo 12:24 |
| FU-494 (4): cầu luật combo «hôm nay» khi phát lại | cửa sổ bảo trì |
| FU-494 (6): lệch đặc trưng MB học / dự đoán | cửa sổ bảo trì (C12), cần chạy khô học lại |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 3 tệp, một restart | `evidence/chay_kho_v11231_out.txt` · `evidence/cai_v11231_dau_ra.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11231 (FU-494) | kho riêng |

**Lệch giữa các lớp:** không có chỗ lệch mới.

TanPhatAI cần làm: đồng bộ V11231 (FU-494 còn (3)(4)(6)) vào sổ của TanPhatAI; theo dõi FU-494 (3): đợt rút lại RL-071 / RL-072 chiều 02/12 và bản cài override-watch theo nháy tối 02/12.
