# V11228 — FU-496 chữ cũ trên giao diện: giờ 05:00 / 05:15 · tooltip combo-super không còn «rules» / «71% đúng» · Lane-test ghi đã dừng · dòng «Nhịp hệ thống» /monitoring — 5 tệp tĩnh, không restart (02/12/2026)

> Phiên: 02/12/2026 ~11:45 → ~12:05 ICT · Agent: Claude Code (Opus 5.5) · Không đổi số · Tầng (RM-12): **DEPLOYED** 11:51 (tệp tĩnh, không restart)

## 1. Tóm tắt

FU-496 còn một nhóm chữ cũ trên giao diện, mô tả sai hệ thống hiện tại:

- **Giờ chạy:** ghi «04:00» / «04:15», trong khi lịch máy chủ là 05:00 / 05:15 từ 31/07.
- **Mô tả combo-super:** còn «+ rules» và «Khi CHOT → 71% đúng». Từ Câu D, combo không chèn số luật, và «71%» không có phép đo nào.
- **Lựa chọn «Lane-test» ở /pnl-tracker:** lane đã dừng từ G4.
- **Dòng «Nhịp hệ thống» ở /monitoring:** lịch cũ, còn lane sớm, còn «gồm shadow».

Bản này sửa đủ năm tệp tĩnh, không restart. Chữ mới đã được đọc lại từ nội dung đang phục vụ.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Giờ thật đọc từ máy chủ:**
   - `app_settings.free_predict_time = 05:00` và `ai_predict_mn_time = 05:15`, cả hai đặt ngày 31/07.
   - Nhật ký đăng ký job lúc 11:15 hôm nay ghi «Auto LSTM+Meta Predict (05:00)» và «AI Auto-Predict: MT=16:42, MB=17:42, MN=05:15».
2. **combo-super sau Câu D:** verdict CHOT / CHOT_HA / SKIP tính theo số model đồng thuận trong 3 model được chọn (`combo_super.py`). Không có phép đo nào cho «71% đúng».
3. **Các chữ «04:00» còn lại ở /monitoring** là tên biến thể đo lịch sử («mốc 04:00», `rf_0400`) nên giữ nguyên. Đổi chúng sẽ làm sai lịch sử phép đo.
4. **Giờ lịch đường official sửa được qua trang Cài đặt:** `free_predict_time` và `ai_predict_mn_time` nằm trong danh sách sửa được. Chỉ cần Cài đặt rồi Reload (ngoài khung cấm) là giờ sinh số official bị dời. Điểm này đã ghi vào FU-500 và chờ owner, chưa sửa.
5. **Giá trị dự phòng trong `scheduler.py`:** vẫn còn `or '04:00'` / `or '04:15'`, chỉ dùng khi thiếu dòng cài đặt nên không đổi hành vi hiện tại. Để lại cho lần sửa scheduler kế tiếp.

## 4. Hướng xử lý và vì sao chọn

- Chỉ sửa chữ, và mỗi chữ mới đều có căn cứ đọc được: nhật ký job, bảng cài đặt, mã combo, §55.
- Câu nào không kiểm được thì bỏ, không thay bằng phỏng đoán. Ví dụ «về sau :54 chỉ vào strength ngày mai» đổi thành câu chắc chắn đúng.
- Dùng lại bộ cài tĩnh đã chạy thật ở V11224b, không restart.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `web/frontend/index.html` | tooltip «DĐ Ban Đầu» 04:00 → 05:00 |
| `web/frontend/accuracy.js` | tooltip + ghi chú nhóm combo-super; tooltip nhóm không token (05:00, ai bỏ phiếu chính thức) |
| `web/frontend/settings.js` | mặc định 05:15 / 05:00 |
| `web/frontend/pnl-tracker.html` | «Lane-test (đã dừng từ 02/12/2026 — chỉ xem lịch sử)» |
| `web/frontend/monitoring.html` | dòng «Nhịp hệ thống» theo lịch thật |
| `web/backend/_v11228_tinh.py` | bộ cài tĩnh (sinh từ bộ V11224b, 13 phép thay đếm đúng) |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `node --check` accuracy.js · settings.js | đạt |
| thẻ script / select / div cân (2 tệp HTML) | đạt |
| sha 5 tệp trên máy chủ trước cài = bản trong git | đạt |
| sha sau cài = bản mới | đạt |
| mã HTTP 7 đường dẫn trước = sau | đạt |
| đọc lại nội dung đang phục vụ `/accuracy.js` · `/settings.js` · `/` · `/app` | có chữ mới |

## 7. Vướng vấp

Không có. PLAYBOOK §1 cũng còn ghi lane theo lịch cũ, chưa sửa trong bản này, đã ghi vào mục 9.

## 8. Gỡ về

Chép bản trước-cài `.pre_v11228` trên máy chủ về `web/frontend/<tệp>` (không cần restart), rồi hoàn lại commit.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-500: khoá giờ lịch đường official trên trang Cài đặt (đề xuất) | chờ owner gật |
| PLAYBOOK §1 còn ghi lane MN/MT/MB theo lịch cũ (đã dừng ở G4) | agent, cùng lượt rà tài liệu |
| FU-496 phần cần định nghĩa (so nền huy hiệu · 4 định nghĩa «WR» · /pnl · Coverage/Lift/EV) | agent + owner, hạn 10/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 5 tệp tĩnh, cài 11:51, không restart | `evidence/cai_v11228_tinh_dau_ra.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11228 (FU-496 · FU-500) | kho riêng |

**Lệch giữa các lớp:** có hai chỗ `DOC_SAID` ≠ `CODE_DID`, cả hai ghi lại để xử sau.

- PLAYBOOK §1 vẫn ghi lane theo lịch cũ.
- Giá trị dự phòng trong `scheduler.py` là 04:00 / 04:15, trong khi giờ thật là 05:00 / 05:15.

TanPhatAI cần làm: đồng bộ V11228 (FU-496 · FU-500) vào sổ của TanPhatAI; theo dõi đề xuất khoá giờ lịch official (FU-500, chờ owner).
