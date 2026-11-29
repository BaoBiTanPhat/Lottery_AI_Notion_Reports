# V11216 — Tổng hợp 29/11 cho anh: kết quả đầy đủ + đề xuất cuối · G2 soát xong 38 script cron (81 agent) — 15 dừng tối nay, 12 dừng cùng G4, 11 giữ; crontab CHƯA đổi

> **Phiên bản:** V11216 · **Ngày:** 29/11/2026 ~14:05 → ~15:40 ICT · **Repo riêng:** `026355b` · **governance_seq:** 530 · **Quyết định:** thi hành
> QD-085 (G2: «soát từng dòng cron trước rồi mới dừng») · **Tầng (RM-12):** soát và đề xuất `REPORT_PROVEN` (đọc mã VPS — sha khớp local — và DB
> `mode=ro`); runtime, roster, crontab VPS **không đổi** trong bản này (crontab md5 `2c6d55d7` trước và sau).

## 1. Tóm tắt

**Câu trả lời cho câu anh hỏi sáng nay** (*«hệ thống quá lâu để đo mà không tìm được một phương pháp…»*):

- Không tìm ra phương pháp **không phải vì hệ làm kém**: kiểm thẳng **7 năm kết quả xổ** (305.667 giải, 90 phép đăng ký trước — V11212) ⇒
  **không có quy luật nào khai thác được**. Tính lại **180 cách chọn số** của chính hệ (V11214) ⇒ **không cách nào lời thật**; cách lời nhất
  chỉ ở mức «may nhất khi so 180 cách» (p = 0,18) và không lặp lại ở 7 tuần chưa ai nhìn.
- «Lỗ nặng, lỗ nhẹ, lời rất ít» là **đúng hình dạng của một trò thiệt 2%** có dao động lớn: bạch thủ `/du-doan` −65,0tr · lô 2 số −110,3tr · số
  khoá `/choi` +27,4tr (01/07 → 28/11), cả ba trong ±1 độ lệch chuẩn quanh mức ngẫu nhiên.
- Vì vậy thêm model, thêm tiền API, thêm thử nghiệm **không thể** đổi kết quả — chỉ thêm chi phí.

**Đề xuất cuối — «hệ tối giản, trung thực»** (mục 4): giữ ra số mỗi ngày · `/choi` dùng số official · dừng toàn bộ bộ máy thử nghiệm · chỉ model
miễn phí · tiền đặt anh tự quyết theo ngân sách cố định · mỗi tháng một bản tổng kết tự động.

**G2 soát xong** (38 script cron · 81 agent chỉ đọc · mỗi phán quyết «dừng» qua 2 phản biện độc lập · đối chiếu chéo guard / scheduler / critic):
**15 script (23 dòng cron) dừng tối nay sau 18:15** — kèm vá 1 guard · **12 dừng cùng G4** (dính `/choi`, sổ quyết định hoặc guard — phải sửa cùng lượt) ·
**11 giữ**. Phát hiện thêm **17 job thử nghiệm chạy TRONG service** mà crontab không thấy ⇒ dừng cùng lần restart G4.

**Anh cần quyết (sau 15h):** 4 câu ở mục 4.3 — mỗi câu có khuyến nghị và lý do. Không câu nào gấp: chưa quyết thì hệ chạy như hôm nay, tối nay chỉ dừng
nhóm không dính `/choi`.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn |
|---|---|
| 29/11 ~11:28 | *«kiểm tra phân tích đánh giá tiếp các ngày qua sau khi add tiền vào bô sung model. Và phân tích tổng quan , toàn lực hơn nữa đề xuất xử lý mạnh mẻ tinh gọn chuẩn xác hơn nữa . hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh»* |
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* |
| 29/11 ~12:35 | *«Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?»* |
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* |
| 29/11 ~13:46 | *«trang demo anh khong xem được toàn code không ah em không có giao diện ⏎ mật khẩu root là gi phải làm sao em? ⏎ Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã»* |

## 3. Đào bới / phát hiện

### 3.1 Năm bản đã đóng hôm nay — mỗi bản một báo cáo riêng trong kho này

| bản | kết quả | thư mục |
|---|---|---|
| V11211 | mã V11210 chạy sống trọn ngày 28/11: 8 điểm kiểm (18 phép) đạt · MN · MT `COMPLETE 11/11` lần đầu từ 14/09 · combo-super được chấm lại | `V11211_KIEM_TRONG_NGAY_SAU_RESTART_V11210_20261128` |
| V11212 | tổng kết 5 tháng + kiểm nguồn xổ 2020–2026 ⇒ `KHONG_CO_QUY_LUAT_KHAI_THAC` · `/choi` hiển thị số TRONG cửa sổ chọn (+0,55 vs thật +0,07tr/miền-ngày) | `V11212_TONG_KET_5_THANG_KIEM_NGUON_XO_20261129` |
| V11213 | anh duyệt gói GỌN (QD-085) · G1 đóng hẳn mục tiêu nâng tỉ lệ trúng + cổng K4 · G3a ngưng nạp API · demo `/choi` v2 | `V11213_GOI_GON_G1_DONG_HAN_CONG_K4_20261129` |
| V11214 | tính lại 180 cách chọn số ⇒ không cách nào lời thật · `MT_HYBRID_V1` = `MAY_RUI` · trả lời Câu 1 | `V11214_TINH_LAI_180_CACH_MT_HYBRID_MAY_RUI_20261129` |
| V11215 | G3b «chỉ model miễn phí» thiết kế + 2 phản biện · vá bẫy chi phí phép kiểm QD-061[3] | `V11215_G3B_THIET_KE_CHI_MIEN_PHI_VA_BAY_CHI_PHI_20261129` |

### 3.2 G2 — soát 38 script cron: ba nhóm

Cách soát: mỗi script một agent đọc mã bản VPS (sha khớp local), liệt kê **mọi đầu ra** (bảng / tệp / log) và **mọi người đọc sống** (route · panel ·
guard · bộ chọn `/choi` · sổ quyết định), rồi phán quyết. Mỗi phán quyết «dừng ngay» được **2 phản biện độc lập** cố bác (góc A: người đọc sống; góc B:
tác dụng phụ ẩn và thứ tự). Cuối cùng 3 agent đối chiếu chéo: guard, job trong service, và critic tìm mâu thuẫn giữa các phán quyết. Tổng 81 agent, 0 lỗi.

| nhóm | script | dòng cron | khi nào |
|---|---|---|---|
| **A — dừng tối nay (G2a)** | 15 — `_v10642_slice_health` · `_v10642_model_progress` · `_v10658_slice_recommendation` · `_v10730_pnl_forward_track` · `_v10733_consensus_freeshadow_shadow` · `_v10737_output_final_lab_shadow` · `_v10744_rescue_candidate_monitor` · `_v10789_selector_shadow` · `_v10801_ml_mark_ab_shadow` · `_v10803_chase_bias_shadow` · `_v10821_total_v2_shadow` · `_v10844_mb_whatif` · `_v10871_model_quality_ledger` · `_materialize_anti_trap_shadow` · `_materialize_do_tre_shadow` | 23 | sau 18:15 hôm nay, kèm vá `_v10647` |
| **B — dừng cùng G4** | 12 — 7 job nuôi `/choi` (`_mb_advanced_lane_daily.sh` · `_mt_advanced_lane_daily.sh` · `_v10703_output_total_screen` · `_v10822_total_v2_lane` · `_v10832_total_v3_cond_lane` · `_v10872_deherd_selector` · `_v10879_nghiemthu_lane`) + 5 job dính sổ/guard (`_v10725_champion_selector` · `_v10829_rule_cond_shadow` · `_mb_perpos_daily.sh` · `_v10644_shadow_scoreboard` · `_v10677_postdraw_settle`) | 33 | sau khi anh chọn Câu 1 — cùng lần restart |
| **C — giữ** | 11 — 9 guard/chốt (`_v10646` · `_v10647` · `_v10648` · `_v10660` · `_v10800` · `_v10834` · `_v10891` · `_v10900` · `_v10979`) + `_v10945_edge_gate` (cổng FU-208 anh ký 09/08) + `_v10861_runtime_contract_audit` (chấm phần hiển thị `/choi`) | 16 | — |

Sau G2a: dòng cron đang chạy **73 → 52** (gồm 2 dòng G6 mới). Sau G4: còn khoảng 19. Bảng đầy đủ từng script (phán quyết · ảnh hưởng · lý do · hai phản
biện): `evidence/g2_bang_V11216.md`.

**Vì sao nhóm A an toàn — kiểm bằng máy, không chỉ tin agent:** quét tên 15 script và **16 bảng** chúng ghi trên toàn bộ sổ quyết định (87 mục), 38 script
kiểm mà sổ gọi, và 13 guard cron/scheduler gọi. Chỉ **một** chỗ kiểm độ tươi: `_v10647_system_health.py:152` (slice_health · model_progress) ⇒ vá cùng
lượt. Các chỗ khác (QD-058 · QD-063 · QD-083 · cổng `_v11055_kiem_p4`) chỉ đòi **tệp · bảng · route · panel còn tồn tại** — dừng cron mà giữ tệp và bảng
thì vẫn qua. Không job nào trong nhóm A ghi `du_doan_test_bundles` ⇒ khoá tuần `/choi` thứ Hai 30/11 không đổi.

### 3.3 Phản biện tìm ra gì — vì sao «chỉ chú thích dòng cron» là CHƯA ĐỦ

| # | phát hiện | hệ quả nếu dừng thô | xử lý |
|---|---|---|---|
| 1 | `_v10647_system_health` (guard mỗi giờ) kiểm độ tươi slice_health · model_progress · shadow_scoreboard | sau 2 ngày: băng-rôn `/monitoring` 🟢 ⇒ 🟡 «cron lỗi?» — **báo động giả** công khai | vá `:152` bỏ 2 phần tử ngay tối nay (theo tiền lệ V11204); shadow_scoreboard giữ tới G4 |
| 2 | phép C22 của `_v10900` (18:05): số hàm `load*` trên `/monitoring` (75) · `/choi` (3) · `/du-doan-test` (11) **chỉ được tăng** | gỡ panel của job đã dừng ⇒ C22 lệch **mỗi ngày**, kéo QD-026 trôi | **không gỡ hàm nào**; G4 chỉ gắn nhãn «đã dừng» (có demo) |
| 3 | `_v10644_shadow_scoreboard` là người đọc duy nhất của bảng điểm shadow và nuôi panel «Luồng» trên `/choi` | dừng sớm ⇒ panel đóng băng, lane đã dừng hiện xanh mãi | dừng cùng G4. Trong lúc chờ: sau 7 ngày nó gắn nhãn «REVIEW chậm cập nhật» cho bảng của nhóm A, sau 20 ngày «DEAD → dọn» — **có chủ ý, cấm DROP bảng** |
| 4 | `_mb_perpos_daily.sh` nuôi cổng bỏ qua MB của lưới đỡ `du_doan_test_safety_net_backfill` (19:25, trong service) | ngày official MB trễ, lưới đỡ **tự chạy lại** cả runner lane MB sau giờ xổ — ngược hướng G2, crontab không thấy (tình huống «dòng perpos là dòng MB duy nhất» đã có 5 ngày: 03/08 · 06/08 · 03/09 · 09/10 · 10/10; từ 10/10 chưa lặp lại) | dừng cùng G4, cùng lúc xử nhánh MB của lưới đỡ |
| 5 | `_v10725_champion_selector`: bảng khuyến cáo hôm nay là điều kiện phép kiểm QD-027 (`_v10990_kiem_song.py:134`) — sổ chạy kiểm cả mục SUPERSEDED | sáng hôm sau sổ báo **TRÔI** ⇒ theo §56 phải dừng mọi việc | dừng cùng G4, cùng lúc sửa phép QD-027 (ghi `thay_boi`) |
| 6 | `_v10829_rule_cond_shadow`: phép đo này chưa có phán quyết cuối trong sổ; luật QD-082 cấm dừng phép đo khi chưa ghi phán quyết | vi phạm QD-082; đóng mục theo dõi của nó lại chạm trần cứng 97 của phép C26 | tính phán quyết bằng script commit kèm ⇒ ghi sổ ⇒ chỉnh trần ⇒ rồi mới dừng (G4) |
| 7 | `_v10945_edge_gate` là cơ chế «tự chấm mỗi ngày» của FU-208 (luật đứng anh ký 09/08) | dừng là mở lại đúng lỗi FU-244 đã đóng | **giữ** (chi phí ~0). Muốn thay bằng G6 thì cần một QD ghi thay thế FU-208/FU-244 |
| 8 | chuỗi `_v10733 → _v10737 → _v10744` đọc dữ liệu của nhau | dừng lẻ ⇒ nhánh sau chết lặng | dừng **cả ba cùng lượt** (đã xếp chung nhóm A) |
| 9 | `_v10677_postdraw_settle` chấm kết quả cho lane | dừng trước lane ⇒ lane chạy mà không được chấm; phép 9 của `_v10647` đỏ sau 3 ngày | dừng cùng lane (G4), cùng lúc gỡ phép 9 |

### 3.4 Đối chiếu chéo — những thứ crontab không nhìn thấy

1. **17 job thử nghiệm chạy TRONG service `lottery`** (APScheduler, `scheduler.py:8287-9523`): `du_doan_test_pre_result_trigger` (mỗi 5 phút) · lưới đỡ
   19:25 · chuỗi đêm V66→V67→V70→V71 (23:35–23:48) · drift 23:50 · V77–V96 (19:05–19:22) · `auto_cau_weekly_rerank`. Trong đó **5 job là nguồn số
   thật của khoá `/choi` MT** (28/11: `MT_HYBRID_V1` BT 98 và `MT_ADAPTIVE_BUDGET_SELECTOR_V1` do job 5 phút ghi lúc 16:45:08 — sớm nhất trong ngày).
   Dừng job trong service cần sửa mã + restart ⇒ làm **cùng lần restart G4**.
2. **Bộ đo nhúng trong job lõi:** hàm chốt sau cào kết quả có 17 khối đo thử nghiệm nằm **chung hàm** với 2 khối phải giữ (snapshot money-board và
   `draw_availability_daily`); cuối job chấm điểm còn 3 bộ đo chạy 4 lượt/ngày. Gỡ phải từng khối, không gỡ cả hàm.
3. **Máy shadow-model** gắn vào chuỗi official: hiện **0 lượt gọi** (roster QD-080 chặn), nhưng vẫn được kích mỗi chuỗi — nới roster là gọi API lại ngay.
4. **Giới hạn của công cụ crontab** (`_v11213_crontab_g2.py`): chỉ chú thích dòng khớp tên; không chạm được script **bên trong** tệp `.sh`, script gọi
   qua subprocess (`_v10979` gọi `_v10879` mỗi ngày — chỉ chú thích cron `_v10879` thì lane **vẫn chạy**), hay job trong service. Danh sách GIỮ của công cụ
   còn thiếu 3 guard (`_v10646` · `_v10648` · `_v10660`) ⇒ **vá tối nay** trước khi cài, kèm thử chặn.
5. **Lệch sổ ↔ mã (§62):** OD-20260801-B ghi cho nghỉ lane `V10679`/`V10680`, nhưng hai lane này **vẫn chạy** bên trong `_mb_advanced_lane_daily.sh` (đủ
   60/60 ngày tới 28/11) và nằm trong pool ứng viên khoá `/choi` MB. Phép kiểm sổ chỉ soi crontab nên báo 🟢. ⇒ xử ở G4 (dừng `.sh` + đưa vào
   `_retired_methods`), và sửa phép kiểm để soi cả nội dung `.sh`.
6. **`_v10800_timetable_selfcheck` giữ nhưng không ai đọc kết quả** (mã thoát bị cron nuốt) — đúng bẫy RM-20 «cảnh báo không ai nghe». Lượt kế: thứ Hai
   30/11 08:10 (FU-454) — em đọc kết quả tay.
7. **Bộ chọn tuần `/choi` không lọc lane còn sống** (`_v10759:585-617`): lane dừng trước G4 vẫn có thể được chọn tới ~30–36 ngày ⇒ thêm lý do các lane
   nuôi `/choi` phải dừng **cùng lúc** với việc đổi `/choi` sang số official.

### 3.5 Vì sao em khuyên KHÔNG theo dõi trên giấy `MT_HYBRID_V1` — kiểm trong mã

V11214 nêu tuỳ chọn theo dõi trên giấy 143 ngày. Soát G3b và G2 cho thấy **không thể theo dõi đúng phương pháp đó**:

- `MT_HYBRID_V1` lấy đầu vào từ CONSENSUS_V1 · ADAPTIVE_EXPLOIT · ADAPTIVE_BUDGET và dùng AI_CHAIN_PRESERVATION làm số thứ hai
  (`_materialize_hybrid_v1.py:5-6`, `:214-215`).
- AI_CHAIN_PRESERVATION chỉ ra số khi **≥ 3 phiếu từ model AI** (`_materialize_experimental_preview_shadow.py:377-382`).
- G3a (ngưng nạp API) nghĩa là khi hết tiền, model AI tự rơi; G3b là bỏ hẳn. Cả hai đường đều đưa phiếu AI về 0 ⇒ đầu vào của lane đổi ⇒ thứ được
  theo dõi 143 ngày **không còn là** phương pháp đã «lời» +112,5tr.
- Lane còn được nuôi bởi chuỗi job trong service (job 5 phút + chuỗi đêm V66→V71, mục 3.4) và `_mt_advanced_lane_daily.sh` — theo dõi nghĩa là giữ cả
  chuỗi đó suốt 5 tháng.

Cộng với phán quyết `MAY_RUI` (V11214) và kết quả kiểm nguồn (V11212), theo dõi không trả lời được câu nào.

### 3.6 Thứ tự G2 → G4 → G3b làm G3b gọn hơn nhiều

Kế hoạch chạy khô G3b (V11215) có 12 phép, phần nặng nhất là **người đọc**: lane `/nghiem-thu` · DEHERD · ~15 đường shadow · chuỗi lane nuôi `/choi`.
Phần lớn những người đọc đó **chính là bộ máy G2/G4 sẽ dừng**. Dừng chúng trước thì chạy khô G3b chỉ còn kiểm: chuỗi official · combo-super chỉ-ML ·
`/choi` số official · guard. Ít phép hơn, ít rủi ro hơn (VPS 3,9 GB RAM, không swap), không phải dựng phép thử cho thứ sắp bỏ.

## 4. Hướng xử lý và vì sao chọn

### 4.1 Đề xuất cuối — «hệ tối giản, trung thực»

| phần | giữ / đổi | vì sao |
|---|---|---|
| ra số mỗi ngày (`/du-doan` official) | **GIỮ** | luật sản phẩm «luôn ra số»; số vẫn có ích để anh tự chọn, kèm trạng thái trung thực |
| `/choi` | số official (Câu 1 = A) · nhãn giữ + dòng «không phải tín hiệu lợi thế» · bỏ bảng mức đánh | mọi cách cùng kỳ vọng −2%; A gọn nhất, không cần lane nào |
| bộ máy thử nghiệm (lane · shadow · bộ chọn · 17 job trong service) | **DỪNG** — G2a tối nay, phần còn lại cùng G4 | không còn câu hỏi nào để đo (G1 đóng hẳn mục tiêu) |
| model trả phí | **DỪNG** sau chạy khô (G3b); từ nay không nạp thêm (G3a) | không model nào tạo lợi thế đo được |
| tiền đặt | **anh tự quyết** (G5) — gợi ý: ngân sách cố định nhỏ, coi là giải trí | kỳ vọng mất ~2% tiền đặt; nhãn «CHƠI» không phải tín hiệu lời |
| theo dõi | tổng kết tự động 20:30 ngày 1 hằng tháng · kiểm nguồn xổ 20:40 ngày 01/01 hằng năm (G6) | nếu nguồn xổ đổi tính chất (`CO_DAU_HIEU`) thì mới mở lại |

### 4.2 Lịch thi hành — không đụng khung 05:00–06:30 · 15:30–18:15

| khi nào | việc | điều kiện |
|---|---|---|
| tối nay 29/11, sau 18:15 | **G2a** — vá `_v10647` + danh sách GIỮ của công cụ (thử chặn RM-15) ⇒ dừng 15 script / 23 dòng ⇒ cài G6 ⇒ chạy lại guard + sổ quyết định ⇒ đóng bản V11217 | QD-085 đã duyệt; nhóm A không dính `/choi` |
| sau khi anh chọn Câu 1 | **G4** — áp `/choi` mới · gắn nhãn «đã dừng» cho panel (không gỡ hàm) · dừng nhóm B (12 script) + 17 job trong service · `_v10979 --no-lane` · sửa sổ (OD-20260801-B · QD-027) và guard (`_v10900` C5/C17/C18 · `_v10800` phép 8 · `_v10647` phép 6/9) · **một** lần restart, so PID | demo đã duyệt phần nhãn; ngoài khung giờ dự đoán |
| sau G4 | **G3b** — chạy khô trên bề mặt đã gọn ⇒ trình anh 5 điểm (mục 4.3 câu 5) | 0 lượt gọi API; trần RAM |

### 4.3 Anh cần quyết — khuyến nghị kèm lý do

| # | câu hỏi | khuyến nghị | vì sao |
|---|---|---|---|
| 1 | **Câu 1** — `/choi` MT/MB dùng **A** số official hay **B** giữ phương pháp đang khoá (thôi đổi theo tuần)? | **A** | không vì A lời hơn — mọi cách cùng kỳ vọng −2%. A gọn nhất: số giống `/du-doan`, dừng được toàn bộ lane và 17 job trong service. B «đang lời» MT là may của các tuần đã qua (đo ngoài mẫu z +0,15 … +1,14) và phải giữ cả chuỗi lane |
| 2 | Theo dõi trên giấy `MT_HYBRID_V1` 143 ngày? | **KHÔNG** | mục 3.5 — đầu vào của lane đổi khi không còn model AI, nên không đo được đúng phương pháp đó |
| 3 | `FU-453` — 75 ngày 14/09→27/11 bị loại khỏi chấm combo-super: chấm lại hay để nguyên? | **để nguyên, đóng mục** | từ 28/11 đã chấm đúng; chấm lại lịch sử không đổi quyết định nào khi mục tiêu nâng tỉ lệ trúng đã đóng |
| 4 | **G5** — tiền đặt | anh tự quyết | em chỉ nêu số (V11212 mục 6): đánh như 5 tháng qua (vòng quay `/choi` ~240tr/tháng) ⇒ kỳ vọng **−4,8tr/tháng**; xác suất còn lời sau 1 tháng 44% · 12 tháng 31% · 36 tháng 20%. Dao động 5 tháng (±75,5tr) gấp ~3 lần phần thiệt kỳ vọng (−24,1tr) ⇒ lời/lỗ từng tháng gần như hoàn toàn là may rủi. Giảm điểm thì lỗ kỳ vọng giảm đúng tỉ lệ; không tăng mức sau tháng lời |
| 5 | G3b (chưa cần quyết hôm nay) | trình sau chạy khô | 5 điểm sẽ trình: bỏ 5 hay 8 model · câu chữ sàn §59 «AI ≥ 3» · cờ combo-super · chấp nhận số `/du-doan` đổi ở một số ngày · 5 model rời bảng xếp hạng |

Ngoài bảng: **mật khẩu root** (FU-463) là việc của anh — đổi xong nhắn em «đã đổi», em kiểm từ phía máy chủ mà không cần biết mật khẩu.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| G2 soát 38 script cron | chưa soát | 38 phán quyết · 40 phản biện · 3 đối chiếu chéo ⇒ nhóm A 15 / B 12 / C 11 | V11216 | `evidence/g2_bang_V11216.md` · kho riêng `docs/g2_20261129/g2_soat_day_du.json` |
| quét máy nhóm A | — | 16 bảng × (87 mục sổ + 38 script kiểm + 13 guard): 1 chỗ kiểm độ tươi (`_v10647:152`) | V11216 | lệnh quét trong `CONVERSATION_CONTEXT` mục 2 |
| chạy khô công cụ crontab (trên VPS, chỉ đọc) | — | 15 script ⇒ 23 dòng; 73 → 52 dòng chạy (gồm G6) | V11216 | `CHAY_KHO_V11213_CRONTAB` · md5 `2c6d55d7` không đổi |
| công cụ trích kết quả | — | `_v11216_g2_tong_hop.py` (đọc nhật ký đợt soát ⇒ bảng; tự quét lọc chi tiết hạ tầng trước khi ghi bản công khai) | V11216 | chạy lại cho cùng bảng (RM-11) |
| lý do theo dõi giấy | «tuỳ chọn» (V11214) | khuyến nghị KHÔNG, có bằng chứng mã | V11216 | mục 3.5 |
| crontab · runtime · roster | — | **không đổi** | — | md5 crontab `2c6d55d7` trước và sau |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| đợt soát G2 | 81/81 agent xong · 0 lỗi · 0 kết quả rỗng |
| quét máy sổ quyết định × nhóm A | chỉ `_v10647:152` kiểm độ tươi; QD-058/063/083 và `_v11055_kiem_p4` chỉ kiểm tồn tại |
| chạy khô `_v11213_crontab_g2.py` | 23 dòng · 73 → 52 · `CHAY_KHO` (không cài) |
| tệp G6 trên VPS | sha256 trùng local (`_v11212_tong_ket.py` bản đã vá V11214) |
| `_v11062_nang_version.py --kiem` · `_v10921_report_gate.py` ① ② | xem `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- Quy tắc gộp của đợt soát đẩy mọi «phản biện bác nhưng vẫn đề xuất dừng» lên «CẦN XÉT» (8 mục). Đọc nguyên văn từng lời bác thì phần lớn là «dừng
  được, nhưng phải vá guard / sửa sổ cùng lượt» — đã xếp lại theo bằng chứng (mục 3.3), không theo nhãn máy.
- Nhãn phản biện của một mục mang kèm mô tả lịch cron (`… --catchup 3 (cron 0 21 * * *, # V10829)`) ⇒ công cụ trích phải ghép theo cả hai khoá.
- Công cụ crontab chạy trên VPS (gọi `crontab -l` tại chỗ) — chạy thử ở máy dev báo lỗi, chuyển sang chạy qua ssh.

## 8. Gỡ về

Không áp dụng vì bản này không đổi runtime, crontab hay roster — chỉ ghi kết quả soát và đề xuất. Gỡ về của G2a (tối nay) sẽ ghi ở bản V11217: công cụ
`_v11213_crontab_g2.py --khoi-phuc <bản sao lưu crontab>` + chép lại `_v10647_system_health.py` bản trước.

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu |
|---|---|---|
| **G2a tối nay** — vá `_v10647` + GIỮ của công cụ ⇒ dừng 15 script ⇒ cài G6 ⇒ chạy lại guard/sổ (FU-469) | agent, sau 18:15 | kho riêng `docs/FOLLOW_UP_TRACKER.md` · hạn 01/12 |
| **G4 + G2b** — nhóm B 12 script + 17 job trong service + sửa sổ/guard + nhãn panel + một lần restart (FU-475) | **owner** (Câu 1) rồi agent | như trên · hạn 06/12 (trước khi nhãn REVIEW mềm xuất hiện) |
| Câu 1 · theo dõi giấy (FU-468 · FU-471) | **owner** | như trên · hạn 03/12 |
| FU-453 — đóng hay chấm lại 75 ngày | **owner** | như trên · hạn LX |
| G3b chạy khô sau G4 (FU-470) | agent | như trên · hạn 03/12 ⇒ dời theo G4 |
| FU-472 — `experimental_preview_shadow` ghi lại sau giờ xổ | tự hết khi G4 dừng lane | như trên |
| FU-466 · FU-473 — rút lại số cũ đúng chỗ đã công bố | agent | như trên · hạn 05/12 |
| FU-474 — lỗi có sẵn (combo-super NameError …) | agent | như trên · hạn 15/12 |
| FU-454 — đọc kết quả `_v10800` thứ Hai 30/11 08:10 (không ai đọc tự động) | agent | như trên |
| FU-463 — mật khẩu root | **owner** | kho riêng |
| FU-476 — việc vận hành phát hiện khi soát (chi tiết ở kho riêng) | agent | kho riêng |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | duyệt G2 «soát từng dòng cron trước rồi mới dừng» (QD-085); đòi báo cáo chi tiết đầy đủ trên GitHub; quyết sau 15h | kho riêng `docs/SO_TUONG_TAC_OWNER.md` 29/11 ~12:06 · ~13:26 · ~13:46 |
| `CODE_DID` | 38 script soát; nhóm A chỉ dính 1 guard; 17 job thử nghiệm trong service; lane V10679/V10680 vẫn chạy trong `.sh` | `evidence/g2_bang_V11216.md` · kho riêng `docs/g2_20261129/g2_soat_day_du.json` |
| `DOC_SAID` | OD-20260801-B: «cho 6 lane hết hạn đo nghỉ: … V10679, V10680» | kho riêng `docs/OWNER_DECISION_LEDGER.json` OD-20260801-B |

**Lệch:** `OWNER_SAID`/`DOC_SAID` (OD-20260801-B cho nghỉ V10679/V10680) ≠ `CODE_DID` (hai lane vẫn chạy bên trong `_mb_advanced_lane_daily.sh`, phép kiểm
sổ chỉ soi crontab) ⇒ xử ở G4, sửa phép kiểm để soi cả nội dung `.sh`.

**TanPhatAI cần làm:** ghi G2 «soát xong — nhóm A 15 dừng tối nay (V11217), nhóm B 12 + 17 job trong service chờ Câu 1 (FU-475), nhóm C 11 giữ»; ghi
lệch OD-20260801-B (V10679/V10680 vẫn chạy); theo dõi 4 câu owner quyết (mục 4.3). Code đi trước tài liệu: không — bản này chỉ ghi kết quả soát.
