# V11290 — Bản đồ đầu-cuối đường ra số official: 134 lớp, đã phản biện · 3 rút lại (RL-105/106/107) · lỗi nặng mới: smart-* chọn số theo thứ tự băm — bạch thủ đổi theo lần khởi động lại · MB: phiếu LSTM là luật tay, 3 ML học/chốt lệch (06/12/2026)

> Phiên: 06/12/2026 rạng sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đọc mã đang chạy (sha khớp máy chủ) + phép đo chỉ đọc
> DB máy chủ + phát lại trên bản chép; 7 tác nhân (5 chặng · tổng hợp · phản biện). Không đổi mã, không cài. Không chấm trúng/trượt để khen chê lớp nào (QD-085 G1).

## 1. Tóm tắt

- **Bản đồ xong (hạn 12:00, xong 02:5x):** `docs/phien_20261206/ban_do/BAN_DO_DAU_CUOI.md` — đường ra số official có **134 lớp**, mỗi lớp một dòng (đang chạy hay
  chỉ trong mã · sửa gì · căn cứ owner · bằng chứng lượt thật · giá trị có thể mất nếu bỏ · lỗi/rủi ro · gỡ về · 4 loại). Chạy thật **110** · chỉ trong mã **4** · không
  chạy **20**. Loại: lỗi rõ **27** · chưa đủ bằng chứng **49** · chưa rõ có chạy **6** · đã có QD **52**. Đề xuất: giữ **93** · sửa **24** · tắt riêng phần lỗi **3** · giữ
  chờ kiểm **14** — làm đủ thì **13 lớp đổi số official** (cần mã QD), **25 lớp chỉ sửa, không đổi số**.
- **Lớp làm đổi số FINAL nhiều nhất (đã đo):**
  1. **smart-ml / smart-ensemble chọn 2 số trong vùng giao theo THỨ TỰ BĂM** của Python ⇒ **bạch thủ công bố phụ thuộc lần khởi động lại dịch vụ** ở **5/12**
     miền-ngày (02–05/12 khởi động lại **16** lần). Đây là lỗi «cùng dữ liệu, khác số» — mở FU-530.
  2. **Đếm lặp:** 10 phiếu = 7 phiếu gốc + 3 phiếu gộp (smart-ensemble chép nguồn **92%** · smart-ml **71%** · combo **59%**; **34%** lựa chọn được cộng ≥ 2 lần); bỏ 3
     phiếu gộp thì bạch thủ đổi **3/12**. Khuyến nghị: GIỮ QD-087 và ghi rõ trong mô tả FINAL — không hỏi lại anh.
  3. **Nóng/lạnh + PHASE 6 + KW trong combo:** tắt cả ba thì bạch thủ official đổi **7/90**, lô **16/90** (phát lại V11281).
- **Lỗi rõ ở MB:** phiếu «LSTM MB» thực chất là luật tay «chép đuôi giải ĐB MT hôm nay» (**13/14** ngày); 3 ML MB học với MT hôm trước nhưng chốt với MT hôm nay
  (đổi 2 số ở **9–10/14** ngày); hệ số hiệu chỉnh ×1,3 ở MB không dựa dữ liệu (nhóm strength ≥ 7 luôn trống vì trần 6,0).
- **9 định nghĩa «WR» đang lái phiếu** (W1–W9) + W10 (nhãn /choi) + 3 thống kê tần suất — **4 cách đếm «trúng»** khác nhau (bản đồ mục 4).
- **RÚT LẠI 3 con số em đã công bố** (mục RÚT LẠI cuối báo cáo; ghi chú đã gắn tại chỗ): «31/36» → **≥ 34/36** · «lạnh ×0,3» → **×0,6** · «chỉ-AI ×0,45» → **×1,65 cho
  mọi số** (⇒ Knowledge Weights hiện gần như không có tác dụng).
- **Đang đo (workflow nền):** tác động THẬT lên số FINAL khi tắt/sửa từng lớp của Q1–Q7, phát lại trên bản chép, có bước tái tạo số đã lưu.
- **Câu cần anh:** trả lời trước **Q10** (= 3 câu «hai lựa chọn / 3 càng» đã gửi ở V11289) và **Q11** (gói 15 việc sửa KHÔNG đổi số — em khuyến nghị duyệt; mục nào
  đổi giao diện thì chờ ảnh). **Q1–Q7** (đổi số) quyết sau khi có số đo phát lại. Q8 · Q9 em tự trả lời (giữ như nay).

> ⚠ **RÚT LẠI — RL-108 (06/12/2026, V11291)** — «bạch thủ / BT official đổi 7/90 · lô 16/90» KHÔNG phải số FINAL đã công bố bị đổi — đó là số PHẢN THỰC TẾ (combo chạy mã hiện tại trên câu trả lời đã lưu cho cả 30 ngày rồi bỏ phiếu lại); chữ «official» làm đọc nhầm. Trên FINAL đã công bố tái tạo đúng (02/12 MT → 05/12 MB, 11 miền-ngày): tắt cả ba lớp ⇒ **BT 0/11** (tắt riêng nóng/lạnh 1/11). Phản thực tế đo lại 06/12 (bước 0 tái tạo FINAL 90/90, đội bỏ phiếu đúng từng ngày): BT 6/90 · lô 13/90 · ≥ 1 thẻ 25/90 (dựng theo cách V11281 vẫn ra 7/90, khác 2/7 ngày) — docs/phien_20261206/phat_lai/TAC_DONG_FINAL.md. «2 số combo đổi 60/90» cũng là phản thực tế.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097 khoản (4): bản đồ đầu-cuối + đo tác động thật lên số FINAL, không mặc định gỡ, không mở thử nghiệm | XÁC_NHẬN (căn cứ **bản này**) |
| 06/12 00:27:41 | *"Xem tiếp dùm anh"* + bài phân tích dán: bảng đầu-cuối mỗi lớp một dòng, cột «giá trị/chức năng có thể mất nếu bỏ» | HỎI (căn cứ **bản này**) |

Không có lời owner mới sau 01:05:58 — bản này là việc agent tự làm theo QD-097.

## 3. Đào bới / phát hiện

### 3.1 Cách dựng bản đồ

5 tác nhân, mỗi tác nhân một chặng (1 ML + smart-* · 2 ba AI · 2B lớp chỉnh phiếu dùng chung · 3 combo · 4 bundle → FINAL → /choi → chấm · 5 phiếu phụ thuộc), đọc mã
đang chạy (sha khớp máy chủ) + đo DB máy chủ chỉ đọc (script `c1_…` · `c2_…` · `c3_…` · `c5_…` trong `docs/phien_20261206/ban_do/`) → tác nhân tổng hợp gộp 138 dòng
thành bảng → tác nhân phản biện lần lại từ lịch chạy, thêm **8 lớp bị sót** (cào kết quả 3 nguồn · cổng đủ đài · chạy bù sau khởi động lại · tối ưu trọng số đã tắt ·
chấm phiếu từng model · đồng bộ model_daily_eval · pattern tracker · đường tay admin) và sửa 9 dòng.

### 3.2 Câu hỏi trong bản đồ (mục 5)

| câu | lớp | việc | đổi số? | em khuyến nghị |
|---|---|---|---|---|
| Q1 | 1.06 | phiếu LSTM MB cộng tay +0,05 đuôi ĐB MT hôm nay | có | chờ số đo phát lại |
| Q2 | 1.04 | 3 ML MB học với MT hôm trước, chốt với MT hôm nay | có | chờ số đo (một phần chỉ đo được sau một lượt học) |
| Q3 | 1.26 | smart-* chọn số theo thứ tự băm | có | **sửa cho cố định** (lỗi «cùng dữ liệu, khác số») — chờ số đo |
| Q4 | 2B.01 · 2B.06 · 1.20 (+2B.07 · 2B.09) | gói chỉnh strength (hiệu chỉnh · CONV · LSTM gần hằng) | có | chờ số đo |
| Q5 | 2B.08 | nhãn verdict ngoài từ vựng nhận hệ số 1,0 | có | chờ số đo |
| Q6 | 2B.02 · 3.13 · 3.18 | nóng/lạnh sau trả lời (phiếu AI + combo) | có | chờ số đo (= FU-524) |
| Q7 | 3.16 · 3.17 · 4.47 | PHASE 6 + KW trong combo + bộ ghi ô | có | chờ số đo (= FU-524) |
| Q8 · Q9 | 3.21 · 3.04 | verdict combo luôn SKIP · combo dùng danh sách mở rộng của ML | không | **em tự trả lời: giữ như nay** |
| **Q10** | 4.25 · 4.43 · 4.37 · 4.26 | 3 càng: cách chọn ≠ cách chấm (48/90 ngày) ≠ chữ trên trang · xiên theo phiếu bầu | có | **trả lời trước** — = 3 câu V11289 (FU-529) |
| **Q11** | 15 lớp | gói sửa KHÔNG đổi số (vết · nhãn · khoá Cài đặt · watchdog …) | không | **duyệt gói**; mục có ảnh chờ ảnh |

### 3.3 Số đo nổi bật khác

- 3 càng: tiền tố chọn theo «chuỗi con ở mọi vị trí», chấm theo «3 số cuối mọi giải» ⇒ hai định nghĩa khác nhau ở **48/90** ngày.
- 8 lớp phản biện thêm không đổi số FINAL trong cửa sổ đo; 4.45–4.47 là **vòng phản hồi** nuôi mọi WR của ngày sau.
- Mục 6 bản đồ: **15 việc «chưa kiểm được»** (ghi thẳng, không đoán) — gồm tác động FINAL từng lớp (đang phát lại) · đối chiếu payload thật (FU-525) · lưới đỡ dự phòng ·
  thời kỳ KW còn lệch …

## 4. Hướng xử lý và vì sao chọn

- Không mặc định gỡ (QD-097): lớp lỗi rõ ⇒ đề xuất sửa/tắt riêng phần lỗi kèm số đo; lớp chưa đủ bằng chứng ⇒ giữ, ghi chưa xác minh; lớp đã có QD ⇒ giữ đúng phạm vi.
- Câu đổi số chờ số đo phát lại (Q1–Q7) — đúng bài dán 00:27 «số đổi khi tắt KHÔNG tự nói tốt hay xấu» ⇒ số đo chỉ để anh biết quy mô thay đổi.
- Lỗi «thứ tự băm» (Q3) là lỗi tất định: cùng dữ liệu phải ra cùng số — mở FU-530 riêng để không lẫn với câu hỏi chọn lớp.

## 5. Đã làm gì

- Workflow bản đồ (7 tác nhân) ⇒ `BAN_DO_DAU_CUOI.md` + `ban_do.json` + script đo `c1_…c5_…`.
- Kiểm lại 3 con số trên mã đang chạy ⇒ RL-105 · RL-106 · RL-107: thêm vào `docs/SO_RUT_LAI.json`, gắn ghi chú tại chỗ (V11281 · V11285 · V11286 · V11287 riêng + công
  khai · CHANGELOG · SSOT · sổ theo dõi) — `docs/phien_20261206/rut_lai/rl105_107.py`, cổng rút lại chạy trên bản đã chèn.
- Bản công khai của bản đồ lược **5** dòng về lối ghi cấu hình (chỉ kho riêng).
- Mở FU-530; cập nhật FU-524.

## 6. Cổng kiểm

`_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- **Ba con số sai của em** (RL-105/106/107): «×0,3» em chép từ dòng chú thích cũ thay vì đọc dòng mã chạy — sổ theo dõi đã ghi đúng từ 21/08 (FU-394), em không tra (§56);
  «×0,45» em đọc sót mệnh đề :2244; «31/36» em coi analysis_text là câu trả lời gốc trong khi trần MB áp trước khi lưu.

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 9. Theo dõi tiếp

- Phát lại tác động FINAL (Q1–Q7) — đang chạy; xong thì gửi bảng.
- Q10 (= FU-529) · Q11 (gói 15 việc) — chờ anh.
- FU-526 /choi v2 — chờ anh duyệt ảnh (V11289).
- FU-530 · thứ tự băm smart-* — đề xuất sửa cố định + phép kiểm.
- 07:05 hôm nay: kiểm sống FU-521 (MN) + FU-233.

## RÚT LẠI — RL-105 · RL-106 · RL-107 (PRJ-RETRACTION-001)

| | chỗ gốc | nguyên văn câu sai | điều đúng + phép đo | quyết định đã dựa trên |
|---|---|---|---|---|
| RL-105 | REPORT V11287 (riêng + công khai) tiêu đề · § 1 · § 3.1 K3a · § 3.2 · Ba lớp; CHANGELOG · SSOT · khối FU-524 (V11287) | «31/36 phiếu AI chính thức lưu strength/verdict khác câu trả lời gốc» | **≥ 34/36**: trần MB 6,0 áp trên câu trả lời TRƯỚC khi lưu analysis_text (gpt_analyzer.py:6502–6515); nhật ký «[MB-HARD] Capped» 04/12 gpt-oss 8,0 · 05/12 gemini 6,5 · gpt-oss 7,0 · claude 7,0 → 6,0 (`ban_do/c2_ba_ai_chinh_thuc_out.txt` mục [F]) | không có |
| RL-106 | REPORT V11281 § 3.1 · V11285 bảng 3.3 · V11286 § 3.3 (riêng + công khai) | «lạnh ×0,3 / mát ×0,7 / ấm ×1,2 / nóng ×1,5» | lạnh **×0,6** (combo_super.py:669); ×0,3 chỉ còn trong chú thích :607 — đã ghi ở FU-394 từ 21/08 | không có |
| RL-107 | REPORT V11281 § 3.1 · V11286 § 3.3 (riêng + công khai) · CHANGELOG § V11281 | «MT ML ×1,65 / chỉ-AI ×0,45» | **×1,65 cho mọi số** (MAX theo loại nguồn, mệnh đề combo_super.py:2244); MN/MB 1,05 không áp (ngưỡng :2249) ⇒ KW gần như không tác dụng — khớp phát lại «tắt KW 0/90» | không có |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-097 (4) «bản đồ đầu-cuối + đo tác động thật lên số FINAL, không mặc định gỡ» | sổ quyết định · sổ tương tác 01:05:58 |
| `CODE_DID` | 134 lớp · thứ tự băm smart-* · LSTM MB luật tay · 3 ML MB học/chốt lệch · KW nhân đều | `ban_do/c1_…c5_…_out.txt` · `ban_do.json` |
| `DOC_SAID` | V11281/V11285/V11286/V11287 ba con số sai | các báo cáo đó (đã gắn RL-105/106/107) |

**Lệch:** `DOC_SAID` ≠ `CODE_DID` ở ba con số ⇒ RL-105/106/107. Phiếu «LSTM MB» được trình như một model học máy (`DOC_SAID` roster QD-087) nhưng 13/14 ngày hành xử như luật
tay (`CODE_DID`) ⇒ Q1.

TanPhatAI cần làm: ghi bản đồ đầu-cuối (134 lớp, câu hỏi Q1–Q11; Q8 · Q9 agent tự trả lời); ghi RL-105/106/107; mở FU-530 (thứ tự băm smart-* — bạch thủ đổi theo lần khởi động
lại); theo dõi bảng tác động phát lại (Q1–Q7) và câu trả lời owner Q10 · Q11; không có mã đi trước tài liệu.
