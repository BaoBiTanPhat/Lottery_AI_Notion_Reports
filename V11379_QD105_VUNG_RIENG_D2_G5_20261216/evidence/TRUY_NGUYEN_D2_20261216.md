# Truy nguyên câu D2 — «một model ML hỏng thì huỷ cả lượt hay bỏ riêng model đó» (16/12/2026)

> **Soạn:** agent Claude Code, 16/12/2026 ~12:20 giờ VN, theo QD-105 mục (2) — owner chuyển chỉ thị TanPhatAI: *«Với D2, truy nguyên quyết định về
> chạy thiếu nguồn và đối chiếu phạm vi hiện hành trước khi đề xuất; không tự đổi chính sách.»*
> **Tệp này là hồ sơ agent soạn, không phải quyết định của anh.** Không đổi mã, không đổi chính sách, không cài gì.

## 1. Câu D2 là câu gì (nhắc lại bằng lời thường)

Lượt ML buổi sáng (chạy thật **05:00**; tên trong mã còn ghi «04:00» — V11377) trước khi chạy có một bước kiểm tệp model. Hiện nay:

| tình huống | mã đang làm gì | hậu quả |
|---|---|---|
| một tệp model / scaler **thiếu hoặc 0 byte** (một trong 18 tệp, của bất kỳ miền nào) | bước kiểm báo hỏng ⇒ **huỷ cả lượt ML của cả 3 miền** | mất mọi phiếu ML của cả 3 miền trong ngày đó (V11366 đếm 21 phiếu), kể cả các model của hai miền kia vẫn lành |
| một tệp **rác nhưng khác 0 byte** | bước kiểm cho qua (chỉ xem «có và khác rỗng») | đúng model đó lỗi khi nạp ⇒ mất một phiếu; chỉ có cảnh báo OFFICIAL_MODEL_MISSING, **sau giờ xổ** |

Câu D2 hỏi anh: giữ như trên **(a)**, hay **(b)** chỉ bỏ riêng model hỏng của miền đó, các model còn lại vẫn chạy.

## 2. Ba lớp nguồn

### OWNER_SAID — quyết định của anh còn hiệu lực

| mã | ngày | nguyên văn / nội dung trong sổ | phạm vi |
|---|---|---|---|
| **QD-086 C10** | 01/12/2026 10:02 | lời anh: *«8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết»*; nội dung câu C10 trong sổ: *«QD-049 ⇐ luôn ra số, thiếu model thì nhãn DEGRADED (khớp mã V11136 từ 29/08)»*; kiem_code: *«/du-doan vẫn ra số khi có ≥ 1 model official, kèm nhãn DEGRADED»* | **tầng kết quả /du-doan** (ra số hay không, gắn nhãn gì) |
| **QD-093 (1)** | 03/12/2026 09:34 | lời anh: *«1/ duyệt ảnh nha em»* — trong đó ảnh FU-445 *«/du-doan ghi "DEGRADED" ở ngày thiếu model»* | tầng hiển thị |
| NOTION-D-14 *(đã bị QD-086 thay — chỉ để tra)* | 24/08/2026 | *«Thiếu official dùng OFFICIAL reserve đã đăng ký; cấm SHADOW bù; N≥1 output DEGRADED, N=0 mới không output»* | tầng kết quả; vế **«cấm SHADOW bù»** vẫn là tinh thần chung (C10 không nói ngược lại) |
| QD-049 *(đã bị QD-086 thay)* | 08/08/2026 | phê chuẩn cổng chặn số khi bundle chưa đủ điều kiện — **đã đảo** bởi C10 | — |

Trang Notion «00 · CURRENT CONTROL» (đọc chỉ đọc 16/12) mục «Quyết định đã khóa tại mốc 10/09» có câu *«Roster fallback: chỉ dùng OFFICIAL reserve đã
đăng ký trước; SHADOW cấm bù; còn ≥1 nguồn official hợp lệ thì output DEGRADED có cảnh báo, N=0 mới không output.»* — đúng nội dung D-14, nay đã
thành QD-086 C10. Đây là «nguyên tắc chạy suy giảm khi còn nguồn hợp lệ» TanPhatAI nhắc.

**Tra toàn sổ quyết định (124 mục, 16/12 12:1x):** không mục nào nhắc bước kiểm tệp model trước lượt ML (`PREFLIGHT`) hay chọn «huỷ cả lượt ML».

### CODE_DID — mã đang làm gì

- `web/backend/main.py:11160` `_v11136_degraded_meta` + gọi ở `:11265` · `:11360` — /du-doan vẫn ra số khi còn ≥ 1 model official, gắn nhãn DEGRADED
  (khớp C10).
- `web/backend/scheduler.py:6804-6812` — trong `_run_free_model_auto_predict`: `if not preflight['ok']:` ghi *«🛑 [PREFLIGHT] ABORTING 04:00 batch —
  model artifacts invalid!»* rồi **`return`** (huỷ cả lượt, cả 3 miền).
- `web/backend/scheduler.py:6972` `_preflight_check_model_artifacts` — 18 tệp CRITICAL (model + scaler × 3 miền), chỉ xem **có và khác rỗng**.
- `web/backend/scheduler.py:8387` — cùng bước kiểm lúc khởi động dịch vụ: chỉ ghi log, không huỷ gì.
- Nguồn gốc: commit `08a69be` ngày **14/04/2026** («V17.18.2») — một sửa kỹ thuật, không gắn mã quyết định nào.

### DOC_SAID — tài liệu ghi gì

- Bản trình V11359 (`hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md`) tả bước kiểm là *«hỏng thì dừng hẳn (cố ý an toàn)»*. Chữ «cố ý» ở đó là **ý của
  người viết mã V17.18**, không phải quyết định của anh — **đính chính tại đây**: không có lời anh nào chọn «huỷ cả lượt».
- Bản thử V11366 (`hoc_lai/d3d4/THU_BAN_CHEP_D3D4_20261215.md`) viết lại D2 bằng lời thường và khuyên (b).

## 3. Đối chiếu phạm vi

1. **Hai tầng khác nhau.** C10 quyết **tầng kết quả** (/du-doan ra số khi còn ≥ 1 model). Bước kiểm trước lượt ML là **tầng chạy model ML buổi
   sáng** — chưa có quyết định nào của anh.
2. **Không mâu thuẫn về chữ.** Lượt ML bị huỷ thì /du-doan vẫn ra số DEGRADED từ các phiếu AI ⇒ C10 vẫn được thoả. Không tài liệu nào là «lệnh thay
   thế» tài liệu kia.
3. **Lệch về tinh thần.** C10 / D-14 nghiêng về *«còn nguồn hợp lệ thì vẫn chạy, gắn nhãn»*. Huỷ cả 3 miền vì một tệp của một miền bỏ luôn những
   model còn lành — đi ngược tinh thần đó, dù không vi phạm chữ C10.
4. **Vế «cấm SHADOW bù» (D-14) áp cho phương án (b):** bỏ model hỏng thì **không** lấy model shadow chạy thay.
5. **Liên quan học vào vùng riêng (V11379, bản thử):** nếu cài, một lượt học hỏng **không thay** model đang phục vụ ⇒ D2 không còn bị lượt học lại
   kích hoạt; D2 chỉ còn cho hỏng do nguyên nhân khác (đĩa, thao tác tay). D2 bớt gấp nhưng vẫn là câu mở.

## 4. Phương án trình anh (không tự đổi)

| | (a) giữ như hiện nay | (b) bỏ riêng model hỏng của miền đó (em khuyên) |
|---|---|---|
| một tệp thiếu / 0 byte | huỷ cả lượt ML 3 miền | chỉ model đó của miền đó không chạy; model khác + hai miền kia chạy bình thường |
| tệp rác khác 0 byte | lọt bước kiểm, mất 1 phiếu, báo sau giờ xổ | thử nạp ngay ở bước kiểm (D4 `thu_nap`) ⇒ bỏ đúng model đó + cảnh báo **trước** lượt sáng |
| /du-doan | DEGRADED (chỉ còn phiếu AI) | DEGRADED (thiếu đúng 1 phiếu) — vẫn đúng C10 |
| shadow bù | không | không (D-14) |
| đổi mã | không | `scheduler.py` (bước kiểm + vòng chạy từng miền) + **khởi động lại dịch vụ**, phiếu cài 6 mục, mã QD mới |
| rủi ro | mất cả buổi sáng ML vì một tệp | một model chạy với tệp hỏng nếu phép thử nạp bỏ sót — giảm bằng thử nạp đúng đường lượt sáng |

**Trả lời gọn:** «D2 a» hoặc «D2 b». Chọn (b) thì em soạn bản sửa + thử trên bản chép + phiếu cài, trình anh duyệt cài riêng.

TanPhatAI cần làm: ghi vào tài liệu điều khiển rằng D2 **chưa có quyết định** (QD-086 C10 chỉ quyết tầng kết quả /du-doan); không coi hồ sơ này là
quyết định.
