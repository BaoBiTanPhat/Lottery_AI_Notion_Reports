# REPORT V11361 — FU-493 D7: báo động lượt AI chính thức chết giữa chừng / chưa xong / không chạy — dựng, thử trên bản chép, cài 04:27 (1 tệp mới + 3 dòng cron, không khởi động lại) + bảng việc mở

**Ngày:** 15/12/2026 (04:10 → 05:3x) · **Tầng:** `DEPLOYED` — đã cài + đã kiểm sau cài trên thứ đang phục vụ; `RUNTIME_PROVEN` chỉ cho lượt tự
nhiên đã đọc (mục 6); các lượt 16:53 · 17:53 · 18:10 hôm nay **chưa chạy** · **Căn cứ:** QD-102 phạm vi «ĐƯỢC LÀM NGAY: … báo động lượt kẹt/thiếu AI
(dựng + thử trên bản chép, cài theo phiếu)» · đề xuất D7 của biên bản F05 (`chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md` §7, kho riêng) · QD-097
(phiếu cài 6 mục) · QD-086 C7 (giờ cấm). **Không** đổi số / prompt / roster / quyền / lịch dự đoán; **không** đụng D6 (lưới đỡ MB) hay D8 (gọi bù).

## 1. Tóm tắt

- **Chỗ hổng (từ thử F05 trên bản chép):** tiến trình chết giữa lượt AI để lại dấu `state=RUNNING` không có `state=SUCCESS`; lượt chạy lại bị phép
  chặn trong ngày dừng (đã có dòng AI ⇒ mất 2/3 phiếu AI + combo-super cả ngày) hoặc lưới đỡ MB 17:55 bỏ qua — **không có cảnh báo nào**, chỉ một
  dòng nhật ký. Cảnh báo thiếu model sẵn có (`OFFICIAL_MODEL_MISSING`) chỉ chạy lúc kiểm kết quả — **sau giờ xổ** — và không nói nguyên nhân.
- **Đã dựng** `web/backend/_v20261215_canh_bao_luot_ai.py`: script đứng riêng chạy bằng cron (không đặt trong `scheduler.py` — ca cần báo chính là
  lúc tiến trình dịch vụ chết). Mỗi miền, sau giờ phán (MN 05:30 · MT 16:53 · MB 17:53), phán XONG / CHẾT / CHƯA XONG / KHÔNG CHẠY / THẤT BẠI từ dấu
  `[AI_ONCE_DAILY_ATTEMPT]`, ghi `system_alerts` (AI_RUN_DIED · AI_RUN_NOT_STARTED · AI_RUN_FAILED CRITICAL · AI_RUN_SLOW WARNING · AI_RUN_RECOVERED
  INFO) kèm bối cảnh: số dòng AI đã lưu / thiếu model nào · combo-super · bundle · dấu chặn gần nhất · hạn. **Chỉ báo** — không gọi model, không chạy
  lại, không gỡ chặn.
- **Thử:** bản chép tổng hợp 16/16 ca (đủ năm ca F3 của F05 + ca biên) + đột biến 4/4 bị bắt · bản chép **dữ liệu thật 14/12** trên máy chủ 4/4 (lần
  đầu lộ lỗi ghi trùng hai cảnh báo cho cùng một sự cố ⇒ đã sửa chống trùng theo run_id) · phát lại DB máy chủ chỉ đọc **29/08 → 14/12: 324/324
  miền-ngày XONG**, 90/90 ở giờ phán 15 ngày gần nhất ⇒ **0 báo giả**; cũng có nghĩa từ 29/08 (ngày đầu có dấu `state=`) **chưa lượt AI nào chết
  giữa chừng**.
- **Đã cài 15/12 04:27:38** theo phiếu 6 mục: tệp mới + 3 dòng cron (05:30 · 16:53 + 17:53 · 18:10); **không** khởi động lại (PID `lottery` giữ
  nguyên), crontab 175 → 178 dòng, chạy chính tệp trên máy chủ phát lại 14/12 ra XONG ×3, `system_alerts` không đổi, nội dung 4 bảng khoá không lệch.
- **Lượt tự nhiên đầu:** **05:30:01 ĐẠT** (`d7/doc_tu_nhien_d7.py --luot 0530`, đọc 05:32 chỉ đọc) — nhật ký cron trên máy chủ: `MN: XONG` · MT / MB «chưa tới giờ phán» · dòng cuối `CANH_BAO_LUOT_AI=XONG MN=XONG` · 0 Traceback; 3 dòng cron D7 đang bật; `system_alerts` (12 dòng, id lớn nhất 20) như trước khi cài ⇒ 0 báo giả. Lượt AI sáng MN hôm nay: RUNNING 05:15:00 → SUCCESS 05:15:44 (cùng run_id). Lượt 16:53 · 17:53 · 18:10 agent đọc cùng lượt 18:50.
- **Bảng việc mở** (QD-102 mục G6 + tài liệu): `chi_thi_1512/BANG_VIEC_MO_20261215.md` — tách «đã cài» / «đã kiểm sau cài» / «đã chạy tự nhiên»,
  ai xử lý, cần anh quyết gì. Chép lại ở mục 9.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Phần bài liên quan bản này (chữ TanPhatAI, dòng 54 · 87 · 93):

> - Ưu tiên **cảnh báo rõ lượt bị kẹt hoặc thiếu nguồn**.
>
> **FU-493/F05:** ưu tiên báo động lượt kẹt/thiếu AI; trình phương án nhận biết tiến trình chết và kiểm chạy trùng. Việc gọi bù model còn thiếu trình
> riêng tác động và quyền, chưa tự bật.
>
> **G6 và tài liệu:** … Tách “đã cài”, “đã kiểm sau cài” và “đã chạy tự nhiên”. Cập nhật một bảng ngắn: việc còn mở, bằng chứng, ai xử lý, cần anh
> quyết gì; không tuyên bố FINAL theo hạn dự kiến.

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này.

## 3. Đào bới / phát hiện

### 3.1 Đã có gì canh việc này — để không dựng trùng (§60)

| bộ canh | canh gì | có bắt được lượt AI chết không |
|---|---|---|
| `scheduler._v11210_bao_thieu_model` (`scheduler.py:6967`) → `OFFICIAL_MODEL_MISSING` | model official không có số hợp lệ trước hạn | có, nhưng chạy ở 3 điểm **kiểm kết quả** (sau giờ xổ) và chỉ nói «thiếu model X» — đọc như model rơi vì hãng (F05 §1) |
| `_v10891_deadline_guard.py` (cron 18:02) | bundle / khoá /choi ghi sau hạn | không đọc dấu lượt AI |
| `_v10647_system_health.py` (cron :05 mỗi giờ) | 14 phép sức khoẻ | không đọc dấu lượt AI |
| bản tin đầu phiên (`_v10920_session_start.py`) | — | không đọc `system_alerts` |

⇒ D7 là phép mới, không chồng lên phép nào. Nơi hiện cảnh báo: khối «Cảnh báo hệ thống» trang /monitoring (FU-255) — hiện mọi loại cảnh báo trong một
bảng, cột miền lấy theo 2 chữ đầu câu ⇒ câu D7 bắt đầu bằng mã miền; không cần sửa giao diện.

### 3.2 Giữa dấu RUNNING và SUCCESS có đường thoát hợp lệ nào không (đọc mã)

`scheduler.py:5585` ghi `RUNNING` → `:5716` ghi `SUCCESS`. Giữa hai dòng chỉ có **một** lệnh `return` (`:5693`, chặn trùng
`DUPLICATE_PREDICT_PREVENTED`) — chỉ xảy ra khi đã có dòng dự đoán cùng `run_source` hôm đó mà **chưa** có SUCCESS (có SUCCESS thì phép chặn trong ngày
dừng trước cả RUNNING), tức đúng là ngày thiếu lượt AI ⇒ D7 báo là đúng. Lỗi ném ra từ `_run_ai_models_predict` cũng không có SUCCESS — cũng đúng là
lượt hỏng. `FAILED_RETRYABLE` có bộ đọc (`:2337`) nhưng **không có chỗ ghi** trong `scheduler.py` (chỉ chú thích + bộ đọc); D7 vẫn xử (AI_RUN_FAILED)
để khỏi mù nếu sau này có chỗ ghi.

### 3.3 Giờ phán — từ thời lượng đo, không từ chú thích

Đo 45 lượt 30/11 → 14/12 (`chi_thi_1412/fu493/do_thoi_luong_ai.py`, V11355): MN bắt đầu 05:15, dài 39–138 s · MT bắt đầu 16:33–16:42, dài 36–223 s ·
MB bắt đầu 17:30–17:32, dài 42–202 s. Cron dự phòng MT 16:42 · MB 17:42 ⇒ lease 10 phút của lượt dự phòng hết 16:52 · 17:52. Giờ phán MN 05:30 · MT
16:53 · MB 17:53 (trước hạn 16:58 · 17:58 năm phút); lượt 18:10 xét lại MB sau lưới đỡ 17:55 và MT nếu 16:53 còn «chưa xong».

### 3.4 Phát lại trên dữ liệu thật — đo báo giả (DB máy chủ, chỉ đọc)

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
(kết nối `mode=ro`) cho từng ngày, rồi xoá thư mục tạm. Mỗi lần phán chỉ tính dòng có mặt **trước** thời điểm phán.

| giờ phán | miền-ngày | XONG | khác |
|---|---|---|---|
| 18:10, 29/08 → 14/12 (108 ngày) | 324 | 324 | 0 |
| 05:30 · 16:53 · 17:53, 30/11 → 14/12 (15 ngày) | 15 · 30 · 45 | 90 | 0 |

Hai điều đọc ra: (1) **0 báo giả**; (2) trong 108 ngày có dấu `state=`, **không miền-ngày nào thiếu SUCCESS lúc 18:10** — nhóm sự cố 11/11 (hết tiền
Anthropic) và 25/11 vẫn có SUCCESS vì lượt chạy trọn, chỉ model rơi (việc của cảnh báo thiếu model, không phải D7). Trước 29/08 dấu không có `state=`
nên không đo được (vụ MT 28/08 nằm ngoài dải). «0 lần chết trong 108 ngày» là số đo được — **chưa** nói được tần suất chết thật thấp tới đâu (n = 0
sự kiện); D7 ghi thêm INFO `AI_RUN_RECOVERED` để từ nay đếm được cả lượt chết rồi chạy lại trọn.

### 3.5 Bản chép dữ liệu thật 14/12 — lộ một lỗi trước khi cài

`d7/thu_d7_du_lieu_that.py` (kho riêng) chép `scheduler_logs` · `predictions` · `final_bundles` ngày 14/12 (75 · 33 · 3 dòng, lược đồ lấy nguyên từ
DB thật) vào DB tạm trên máy chủ. Lần chạy đầu: ca B (xoá SUCCESS MB + 2 dòng AI + combo + bundle, giữ dòng claude lưu đầu tiên) ghi đúng
AI_RUN_DIED lúc 17:53 (`run_id` thật `MB_2026-12-14_dad106e5`, «AI đã lưu 1/3», «bundle chưa có») — nhưng lượt 18:10 ghi **thêm một dòng nữa** vì câu
«dấu gần nhất» đổi (nhật ký lưới đỡ 17:55 xuất hiện) ⇒ owner sẽ thấy **hai CRITICAL cho một sự cố**. Ràng buộc UNIQUE(date, alert_type, message) của
bảng không đủ. **Sửa:** chống trùng theo sự cố — mỗi `run_id` một cảnh báo mỗi loại; «không chạy» một cảnh báo mỗi miền-ngày. Thêm ca C3 vào bộ thử
bản chép đúng tình huống này + đột biến «bỏ chống trùng theo sự cố» (bị bắt). Chạy lại: 4/4.

Ghi chú đọc ca B: «dấu gần nhất» ca B là dòng chặn 17:42 thật («already attempted today (state=SUCCESS)») — lúc thật SUCCESS có thật, bản chép xoá
SUCCESS nhưng giữ dòng chặn; đó là vết của cách làm hỏng, không phải lỗi script.

### 3.6 Giới hạn đã biết (chưa xử, ghi thẳng)

- **Ngày không xổ (Tết):** chưa có dữ liệu để thử (dấu `state=` bắt đầu 29/08) — miền nghỉ có thể bị báo AI_RUN_NOT_STARTED; anh bấm «đã xử lý».
- **Chú thích dưới khối «Cảnh báo hệ thống» /monitoring** chỉ mô tả cảnh báo thiếu model («CRITICAL: thiếu từ một nửa roster…») — cảnh báo D7 có
  mức CRITICAL theo nguyên nhân (tiến trình chết), không theo tỉ lệ thiếu. Câu D7 tự nói rõ loại; sửa chú thích là đổi chữ giao diện ⇒ cần ảnh anh
  duyệt (QD-086 C4), **chưa làm**.
- **Bản tin đầu phiên không đọc `system_alerts`** ⇒ agent phiên sau chỉ thấy cảnh báo D7 nếu tự tra. Đề xuất (chưa làm): thêm một dòng đếm cảnh báo
  mở 3 ngày vào bản tin — chỉ máy dev.
- Phần đếm dòng AI dùng **roster hiện tại** (3 AI token + combo-super mỗi miền); phát lại ngày trước 01/12 thì phần đếm chỉ tham khảo — phán CHẾT /
  XONG chỉ dựa dấu.

## 4. Hướng xử lý và vì sao chọn

- **Script đứng riêng + cron** thay vì thêm vào `scheduler.py` hay bộ tự kiểm 18:05: (1) tiến trình dịch vụ chết thì bộ báo nằm trong nó chết theo;
  (2) 18:05 là sau cả ba hạn — báo được nguyên nhân nhưng muộn; (3) không phải khởi động lại `lottery`, không chạm mã đang chạy ⇒ rủi ro cài thấp nhất.
- **Chỉ báo.** D6 (lưới đỡ MB tính thời gian) đổi hành vi dò tiến trình ⇒ QD-102 xếp «phải trình riêng trước»; D8 (gọi riêng model chưa có dòng) đụng
  hợp đồng «no manual refill» ⇒ cần mã QD mới. D7 không làm việc nào trong hai việc đó.
- **Mức CRITICAL cho chết / không chạy:** đó là lỗi hệ thống mất cả chuỗi phiếu AI trong ngày, không phải một model rơi. WARNING chỉ cho «còn trong
  lease» (có thể chỉ chạy chậm) và tự đóng khi về SUCCESS.
- **Không mở kết nối ghi** khi cả ba miền XONG và không còn AI_RUN_SLOW mở — ngày thường script không giành khoá ghi của dịch vụ.

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `web/backend/_v20261215_canh_bao_luot_ai.py` (mới) | script D7 — `--chi-doc` · `--luc` để phát lại · `--db` để chạy trên bản chép |
| `docs/phien_20261206/chi_thi_1512/d7/thu_d7_ban_chep.py` (+ `_out.txt`) | bộ thử bản chép 16 ca + 4 đột biến (máy dev, không kết nối) |
| máy chủ | đặt tệp D7 (quyền như `_v10891_deadline_guard.py`) · thêm 3 dòng crontab dấu «FU-493 D7» · nhật ký riêng `logs/canh_bao_luot_ai.log` |
| `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` §1 | thêm dòng giờ 05:30 · 16:53 · 17:53 · 18:10 (job mới phải vào bảng giờ cùng phiên) |
| `docs/phien_20261206/chi_thi_1512/kiem_qd102.py` | thêm **K3**: tệp D7 có trong kho · chỉ báo (không import scheduler, không gọi hàm chạy lượt AI) · ghi `system_alerts` · **lease D7 = `_LEASE_GIAY` của scheduler** (đổi lease bên scheduler mà quên D7 thì D7 phán sai giờ); thử chặn 5 → 8 ca |
| `docs/phien_20261206/chi_thi_1512/BANG_VIEC_MO_20261215.md` (mới) | bảng việc mở (mục 9) |
| sổ theo dõi FU-493 | khối cập nhật: D7 đã cài + đã kiểm sau cài, chờ chạy tự nhiên; vẫn chờ anh D1–D5 (giữ `OWNER_DECISION_NEEDED` hạn 19/12) |
| sổ quyết định QD-102 | mô tả phép máy thêm K3 + tài liệu `d7/` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `d7/thu_d7_ban_chep.py` (DB tạm máy dev) | `THU_D7=DAT` — bản sạch 16/16 · đột biến bắt 4/4 (bỏ lease ⇒ 7 ca trượt · bỏ lọc thời điểm ⇒ C11 · bỏ lọc shadow ⇒ C12 · bỏ chống trùng theo sự cố ⇒ C3) |
| `d7/thu_d7_du_lieu_that.py` (bản chép 14/12 trên máy chủ, ghi trên bản chép) | `THU_D7_DU_LIEU_THAT=DAT` 4/4 — nguyên trạng 0 cảnh báo · F3a thật 1 AI_RUN_DIED · chạy lại không trùng · MT không chạy 1 AI_RUN_NOT_STARTED |
| `d7/phat_lai_d7_may_chu.py` (DB máy chủ chỉ đọc) | `PHAT_LAI_D7=XONG` — 324/324 + 90/90 XONG, 0 bất thường |
| `cai_d7.py` kiểm trước | `KIEM_TRUOC_D7=SACH` (máy chủ chưa có tệp, 0 dòng cron D7, dịch vụ active, health 200) |
| phép kiểm sau cài chạy trên **trạng thái cũ** (trước khi cài) | `SAU_CAI_D7=TRUOT` 7/7 điểm (thiếu tệp · 0 dòng cron · chạy lỗi ×2 · 3 dòng cron vắng) ⇒ phép kiểm bắt được |
| `cai_d7.py --cai` 04:27:27 → 04:27:4x | `CAI_D7=DAT` — sha tệp máy chủ `52011859471f9696` = bản cài · cron D7 3 · crontab 175 → 178 · PID 3965434 → 3965434 · active · health 200 · `system_alerts` (12, 20) → (12, 20) · phát lại 14/12 18:10 trên máy chủ `XONG ×3` · «bây giờ» `chua_toi_gio_phan` · nội dung 4 bảng khoá không lệch |
| lượt tự nhiên 05:30 (đọc nhật ký riêng trên máy chủ) | `TU_NHIEN_D7_0530=DAT` — nhật ký 05:30:01 `MN: XONG` · MT/MB «chưa tới giờ phán» · `CANH_BAO_LUOT_AI=XONG MN=XONG` · 0 Traceback · cron D7 3 · `system_alerts` (12, 20) không đổi · dấu AI MN 15/12 RUNNING 05:15:00 → SUCCESS 05:15:44 |
| `kiem_qd102.py` · `--thu-chan` | `KIEM_QD102=DAT` (K1 · K2 · K3) · `THU_CHAN_QD102=DAT` 8/8 |

**Phiếu cài (trích `d7/phieu_cai_d7.md`, kho riêng):**

| # | mục | nội dung |
|---|---|---|
| 1 | Quyền | cron máy chủ, không route web; đọc 3 bảng `mode=ro`, ghi DUY NHẤT `system_alerts`; cảnh báo hiện ở /monitoring (API đã đòi admin) |
| 2 | Giờ cấm | bộ cài tự từ chối 05:00–06:30 · 15:00–18:45 · phút :04–:06 + 19:58–20:30 · 03:15–03:25 · 03:45–03:55 · 04:52–05:00; cài 04:27 |
| 3 | Phép kiểm riêng | script: ba bộ thử trên (bản chép · dữ liệu thật · phát lại); cron: đếm đúng 3 dòng, mỗi dòng đúng 1 lần, crontab +3; trạng thái cũ trượt 7/7 |
| 4 | Điểm dừng | phép thử chưa đạt · tệp có sẵn sha lạ · số dòng cron D7 khác 0/3 · sha tải lên lệch · bản crontab giữ lại rỗng · sau cài lệch bất kỳ phép nào ở mục 6 · lượt cron đầu ra Traceback |
| 5 | Gỡ về | `cai_d7.py --go-ve`: lọc bỏ 3 dòng dấu «FU-493 D7» khỏi crontab + cất tệp D7; không khởi động lại; dưới 1 phút |
| 6 | Kiểm sau cài | sha tệp TRÊN MÁY CHỦ · `crontab -l` máy chủ · chạy chính tệp trong môi trường máy chủ · PID · health · `system_alerts` · 4 bảng khoá · nhật ký lượt tự nhiên |

Cổng tài liệu (ghi tài liệu · `_v11062` · `_v11027` · QD-101 · sổ quyết định · bộ lọc công khai · cổng báo cáo) ghi ở `CONVERSATION_CONTEXT_V11361`.

## 7. Vướng vấp

- Bộ thử gọi `main()` với stdout đổi hướng sang `StringIO` ⇒ `sys.stdout.reconfigure` lỗi. Sửa script: chỉ gọi khi có (`hasattr`).
- Lỗi ghi trùng hai CRITICAL cho cùng một sự cố — **chỉ lộ ra trên dữ liệu thật** (bộ thử tổng hợp ban đầu không có dòng nhật ký lưới đỡ chen giữa hai
  lượt cron). Sửa trước khi cài (mục 3.5). Bài học: ca thử «chạy lại cùng trạng thái» phải có dữ liệu đổi giữa hai lượt, không chỉ chạy lại y nguyên.
- Không có vướng vấp khi cài.

## 8. Gỡ về

`python docs/phien_20261206/chi_thi_1512/d7/cai_d7.py --go-ve` (kho riêng): lọc bỏ 3 dòng dấu «FU-493 D7» khỏi crontab (giữ bản crontab trước khi gỡ
trên máy chủ), cất tệp D7 khỏi `web/backend/`, kiểm PID không đổi ⇒ `GO_VE_D7=DAT`. Không cần khởi động lại; dưới 1 phút. Cảnh báo D7 đã ghi (nếu
có) đóng bằng nút «đã xử lý» trên /monitoring. Kho: `git revert` commit V11361 (tệp D7 trong kho không phục vụ gì khi không có dòng cron).

## 9. Theo dõi tiếp

**Bảng việc mở 15/12** (bản đầy đủ: `chi_thi_1512/BANG_VIEC_MO_20261215.md`):

| việc (mã) | đã cài | đã kiểm sau cài | đã chạy tự nhiên | ai xử lý tiếp | cần anh quyết |
|---|---|---|---|---|---|
| FU-539 bộ cào 539c v3 · hạn 16/12 | ✅ 14/12 20:31 | ✅ | ⏳ chưa — lượt cào 15/12; agent đọc 18:50 | agent: đọc từng miền + thử nhánh lỗi trên bản chép | không |
| FU-496 đợt 1 (4 khung) · hạn 17/12 | ✅ 15/12 02:32 | ✅ 02:35 | — đang phục vụ; anh chưa xem trên trình duyệt | anh xem; agent sửa nếu lệch | **A/B** «Hiệu quả» · F · v2-5 |
| FU-501 G6 01/01 · hạn 02/01/2027 | ✅ 15/12 01:39 + 03:07 | ✅ | ⏳ chưa — cron 20:30 · 20:40 ngày 01/01 | agent đọc 01/01 | không |
| FU-493 D7 báo động lượt AI · hạn 19/12 | ✅ 15/12 04:27 | ✅ | ✅ 05:30 MN XONG, 0 báo giả · ⏳ 16:53 · 17:53 · 18:10 | agent đọc 16:53 · 17:53 · 18:10 (cùng lượt 18:50 của FU-539) | **D1–D5** (khuyến nghị D3 + D4 trước CN 20/12 02:00) · D6 trình riêng · D8 cần QD mới |
| FU-183 lớp V10640 MN · hạn 26/02/2027 | — | — | — (phiên này không kiểm) | agent đọc tới hạn | không — anh đã GIỮ |
| prompt AI (V11360, không phải FU) | — | — | 60/60 payload khớp trace | — | sửa 21 lệch A-10 cần **mã QD mới** |

Tiền trong G6 là **tiền mô phỏng** (thước giả định trên kết quả đã ghi; không phải tiền chơi thật, không dùng làm cổng). Không mục nào gọi là FINAL.

Việc D7 còn treo (trong FU-493): đọc lượt tự nhiên 16:53 · 17:53 · 18:10 hôm nay · chú thích khối cảnh báo /monitoring (cần ảnh duyệt) · bản tin đầu
phiên đọc `system_alerts` (đề xuất, chưa làm) · Tết (chưa thử được). Chú thích `_v11184_retrain_an_toan.py` dòng 22–23 · 262 vẫn chờ lần cài D3 / D4.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «ưu tiên báo động lượt kẹt/thiếu AI … Việc gọi bù model còn thiếu trình riêng tác động và quyền, chưa tự bật» · «Tách “đã cài”, “đã kiểm sau cài” và “đã chạy tự nhiên”. Cập nhật một bảng ngắn» | cùng tệp, dòng 87 · 93 |
| `CODE_DID` | D7 đã cài (tệp + 3 dòng cron), chỉ ghi `system_alerts`; phát lại 324/324 XONG; không đổi hành vi lượt AI | mục 6 · `d7/cai_d7_cai_out.txt` (kho riêng) · `d7/phat_lai_d7_may_chu_out.txt` |
| `DOC_SAID` | biên bản F05 §6: «tiến trình chết giữa lượt AI — chưa có quy trình»; chú thích khối cảnh báo /monitoring: «Máy tự ghi khi một model chính thức không có số hợp lệ trước giờ chốt» | `chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md` §6 (kho riêng) · `web/frontend/monitoring.html:4657` |

**Lệch đã thấy:** `DOC_SAID` (chú thích khối cảnh báo chỉ nói «model không có số hợp lệ») ≠ `CODE_DID` (từ 04:27 khối còn nhận cảnh báo D7 về lượt AI
chết / không chạy) — câu D7 tự nói rõ loại; sửa chú thích chờ ảnh anh duyệt. `DOC_SAID` (F05 §6 «chưa có quy trình») — nay có **báo động**, vẫn
**chưa có quy trình xử** (D6 · D8 chờ anh) ⇒ F05 §6 giữ nguyên chữ «chưa có quy trình» cho phần xử.

TanPhatAI cần làm: ghi vào «00 · Current Control» rằng từ 15/12 04:27 có **báo động lượt AI chết / chưa xong / không chạy** (D7, cron 05:30 · 16:53 ·
17:53 · 18:10, chỉ ghi `system_alerts`, không chạy bù) — **đã cài + đã kiểm sau cài**, lượt tự nhiên đầu đọc ở mục 6; ghi rằng D6 · D8 và D1–D5 **chưa
cài**, vẫn chờ anh; dùng bảng việc mở `BANG_VIEC_MO_20261215.md` (tách ba tầng) thay cho mọi câu «FINAL» theo hạn dự kiến.
