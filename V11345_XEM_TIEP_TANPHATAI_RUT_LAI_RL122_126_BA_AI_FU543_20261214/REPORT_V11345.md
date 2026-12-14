# V11345 — Tối 14/12: xem tiếp bài TanPhatAI về V11342 → V11344 — rút lại 5 câu sai trong V11344 (RL-122 → RL-126) · vì sao cổng để lọt · bảng 3 AI theo giai đoạn · FU-543 đóng (nguyên nhân: ghi đè V10640 MN) và so lại R0 → R5 đủ ngày · FU-539 danh sách lỗ hổng + đề xuất 539c v3 · bảng bàn giao ngắn

> Phiên: 14/12/2026 17:13 → 17:45 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (đọc mã · đọc DB máy chủ chế độ chỉ đọc · đọc chuỗi tiền đã lưu). **Không cài gì, không đổi số, không đổi DB, máy chủ không đổi.** Lượt rơi vào giờ cấm cài 15:00 – 18:45 ⇒ chỉ đọc.

## 1. Tóm tắt

- **TanPhatAI đúng ở cả ba chỗ ①②③, và đúng ở ý ④.** Em kiểm lại từng chỗ trên DB / mã / báo cáo cũ và **rút lại 5 câu** trong V11344, ghi chú đặt ngay dưới câu sai ở **cả bản kho riêng và bản công khai**, sổ `docs/SO_RUT_LAI.json` có RL-122 → RL-126 đủ bốn phần (chỗ gốc · nguyên văn · điều đúng + phép tái lập · quyết định đã dựa vào):

  | RL (RÚT LẠI) | V11344 nói | điều đúng |
  |---|---|---|
  | RL-122 | Q7: ba lớp không đổi FINAL ở cả 15 miền-ngày | tắt nóng/lạnh đổi combo 9/15 và **ít nhất một thẻ FINAL 3/15** (MT 06/12 lô 2 + xiên 2 · MN 07/12 xiên 3 · MB 08/12 lô 2 + xiên 2); chỉ bạch thủ không đổi 15/15 |
  | RL-123 | đổi cách tổng hợp không làm trúng hơn (phép 0/21) | so cặp cùng ngày: 1/21 phép \|z\| > 1,96, 0/21 qua hiệu chỉnh ⇒ **chưa phân biệt được**, không phải «không hơn»; tiền là tiền **giả định** theo thước G6, không phải tiền đã chơi |
  | RL-124 | sau 08/12 18:52 không có lần cài nào | 08/12 18:52 là lần **khởi động lại** cuối; **10/12 10:14 có cài** 3 tệp bộ tự kiểm C28 (FU-292, V11335) không cần khởi động lại; từ 10/12 10:14 tới 14/12 17:22 không tệp mã nào đổi |
  | RL-125 | gpt-oss 33,9% vs nền 34,1% là «bằng chọn bừa» | **chưa phân biệt được** với nền: KTC95 29,1–39,0%, mẫu chỉ phân biệt được chênh cỡ ±5 điểm |
  | RL-126 | gpt-oss chậm và rơi nhiều nhất ở MT | cả cửa sổ: claude vắng nhiều nhất ở MT (120/135, đợt hết tiền API 11 → 25/11); tách giai đoạn mới thấy thứ tự thật (mục 3.4) |

- **Sửa luôn bốn câu trong tin nhắn chiều nay gửi anh:** (1) «không cài gì từ 08/12» → có một lần cài 10/12 10:14 (C28, không đổi số); (2) «so 8 cách, không cách nào hơn ngẫu nhiên» → chưa phân biệt được cách nào với FINAL; (3) «gpt-oss bằng chọn bừa» → chưa phân biệt được với nền; (4) «gpt-oss chậm và hay rơi nhất ở MT» → chỉ đúng từ 26/11; cả cửa sổ thì claude vắng nhiều nhất.
- **Vì sao các cổng để lọt (mục 3.2):** cổng báo cáo chỉ soát cấu trúc; cổng an toàn công khai chỉ soát chữ cấm; cổng rút lại `_v11085` chỉ bắt **đúng chuỗi chữ đã đăng ký** — câu V11344 viết **chữ khác** nên không trùng dấu hiệu cũ (RL-118 · RL-120). Khi đã đăng ký dấu hiệu mới, cổng như nay **vẫn tha 7/7** chỗ ở bản gốc V11344: 4 chỗ vì chữ «không phải» thường trong câu bình thường, 3 chỗ vì hàng bảng bên cạnh có chữ «rút lại». Đây đúng là điểm mù FU-537 — phương án e bắt 4/7, b2 bắt 7/7. Không sửa cổng — anh quyết (FU-537).
- **Bảng 3 AI theo giai đoạn (mục 3.4)** — có mặt · lý do thiếu · thời gian · nhãn · tỉ lệ có KTC95, tách 01/08 → 10/11 · 11 → 25/11 · 26/11 → 13/12. Không AI nào khác nền có ý nghĩa sau hiệu chỉnh ở bất kỳ giai đoạn / miền nào; claude hơn gemini cùng ngày 82/57 (p 0,04) chỉ ở giai đoạn 1 và **không lặp lại** từ 26/11 (8/8) ⇒ chưa đủ để kết luận. Giữ đội hiện tại.
- **FU-543 ĐÓNG (`CLOSED_REPORT`) — đã tìm ra nguyên nhân:** 16/19 miền-ngày là **ghi đè V10640 ở MN** (FINAL thay bạch thủ hạng 1 bằng số của model chuyên trách); 1 ngày MN là **hoà điểm** (phép dựng lại chọn số kia — lỗi phép đo); 2 ngày MB là **PP-1 giảm ×0,85** (phép dựng lại cộng điểm trước khi giảm). FINAL chạy đúng mã ở cả 19 ngày. **Hệ quả:** phép so 8 cách V11342 ở MN chỉ giữ **2/14** ngày ghi đè ⇒ ở MN nó gần như so với «FINAL không ghi đè». So lại R0 → R5 **giữ đủ ngày ghi đè** (MN 119 · MT 117 · MB 120 ngày): **1/15** phép \|z\| > 1,96 (vẫn MT «10 phiếu ngang nhau» z +2,09), **0/15** qua hiệu chỉnh ⇒ **kết luận V11342 không đổi**.
- **FU-539 (dữ liệu kết quả xổ) — 7 lỗ hổng bộ cào hiện tại không bắt** (mục 3.6), nặng nhất: hai nguồn ra **số khác nhau cùng một ô** thì nguồn về trước thắng rồi bị khoá vĩnh viễn; không soát **số chữ số** từng giải; không so **tập đài với lịch theo thứ**; sau 30 lần thử vẫn ghi dữ liệu thiếu. Em đề xuất **539c v3** = v2 + 6 phép (mục 3.6). **Chưa cài** — cần anh duyệt + phiếu cài 6 mục.
- **/pnl-tracker:** sổ có lời anh 02/12 21:34 khớp lời anh nói với TanPhatAI — đó là công cụ anh nhập tiền thật để **nhìn lời lỗ**, ngắn hạn, đã ngừng nhập, **không phải phép đo**. Khác hẳn **tổng kết tháng G6** (QD-085, tiền **giả định** theo thước, không phải tiền anh chơi). V11342 nói «không tìm thấy câu đó trong sổ» — sổ có (`docs/SO_TUONG_TAC_OWNER.md` 02/12 21:34:14); em ghi rõ ở mục 3.7.
- **Cửa sổ đo (PRJ-SELECTION-WINDOW):** mọi tỉ lệ bạch thủ trong bản này đo trên cửa sổ **cố định** 01/08 → 13/12 và ba giai đoạn chia theo sự kiện vận hành (đợt hết tiền API 11 → 25/11), không chọn theo kết quả; phép so cách tổng hợp dùng toàn bộ chuỗi đã lưu 11/08 → 11/12. Không trích riêng cửa sổ trượt nào (14 · 30 · 90 · 180 ngày) — câu hỏi ở đây không phải lợi thế theo cửa sổ.

## 2. Owner yêu cầu gì (nguyên văn)

- **14/12/2026 17:13** (giờ nhận lượt): *"Xem tiếp phân tích này và kiểm tra xử lý tiếp dùm anh"* — kèm bài TanPhatAI xem V11342 → V11344 (nguyên văn: `docs/phien_20261206/chi_thi_1412/BAI_TANPHATAI_1412_NGUYEN_VAN.md`, kho riêng).
- Bài dán là của **TanPhatAI**, đề xuất trong đó **không phải chỉ thị owner** (QD-100). Em làm những việc trong thẩm quyền: kiểm, rút lại, đo chỉ đọc, chuẩn bị; việc đổi số / đổi dữ liệu / cài đều để anh quyết.
- Câu duy nhất trong bài là **lời anh nói với TanPhatAI** (không nói với agent, không có giờ): *«cái này là tool để anh thấy trực quan lời lỗ thôi chứ ko không mang ý nghĩa đo lường»* (về /pnl-tracker).
- Không có lời owner nào khác từ 14/12 16:40 (V11344) tới lượt này.

## 3. Đào bới / phát hiện

### 3.1 Kiểm từng ý TanPhatAI

| # | TanPhatAI nói | em kiểm bằng | kết luận |
|---|---|---|---|
| ① | V11344 §3.1 «FINAL không đổi» sai phạm vi; V11337 có 3/15 | đếm lại máy từ `q7/q7_tom_tat_2026-12-06 … 10.txt` (đầu tệp `rut_lai_rl122_126.py`, assert) | **đúng** — RL-122 |
| ② | «đổi cách tổng hợp không làm trúng hơn» nói quá; V11342 so cặp 1/21, 0/21 sau hiệu chỉnh; 19 ngày FU-543 | đọc V11342 §3 + `so_cap_cach_total_1212_out.txt` | **đúng, còn nặng hơn**: V11344 chép lại kết luận RL-118 · RL-120 đã rút ngày 12/12 bằng chữ khác — RL-123 |
| ③ | «không cài từ 08/12» mâu thuẫn V11335 (C28 10/12 10:14) | `soat_thay_doi_1012_1412.py` (máy chủ chỉ đọc: tiến trình dịch vụ, giờ sửa tệp, giờ sửa lịch chạy) | **đúng** — RL-124 |
| ④ | «bằng chọn bừa» nói quá; «hay rơi nhất» bỏ qua claude 120/135; phải tách giai đoạn + nguyên nhân | `ba_ai_theo_giai_doan_1412.py` | **đúng** — RL-125 · RL-126 + bảng mục 3.4 |
| ⑤ | /pnl-tracker không phải thước đo (lời anh với TanPhatAI) | `docs/SO_TUONG_TAC_OWNER.md` 02/12 21:34:14 | **khớp** — mục 3.7 |
| ⑥ | phép 24/24 V11343 chỉ là ô ĐB 12/12 | đọc REPORT_V11343 dòng 37 · 92 | V11343 đã ghi đúng «24/24 ô ĐB»; không phải xác nhận mọi giải — đồng ý, đưa vào 539c v3 (mục 3.6) |
| ⑦ | Notion «00 Current Control» còn ở V11331 | không kiểm lại (agent không ghi Notion — §57.1) | việc của TanPhatAI — dòng cuối |

### 3.2 Vì sao cổng để lọt (`diem_mu_cong_v11344_out.txt`, chỉ đọc)

| cổng | soát gì | vì sao không bắt |
|---|---|---|
| report gate `_v10921` | đủ 9 mục · ba lớp · dòng TanPhatAI | không đọc nội dung số |
| an toàn công khai `_v11088` | chữ cấm (máy chủ · bí mật) | không đọc nội dung số |
| rút lại `_v11085` | chuỗi chữ đã đăng ký trong `SO_RUT_LAI.json`, tha nếu có từ khoá rút lại trong ±6 dòng | (1) câu V11344 viết chữ khác với dấu hiệu RL-118 · RL-120; (2) đã đăng ký dấu hiệu mới thì bản gốc V11344 vẫn bị tha **7/7**: 4 chỗ vì «không phải» chữ thường (dòng 7 có «…, không phải để tăng trúng»), 3 chỗ vì hàng bảng V11342 bên cạnh có «rút lại» |

Thử chặn RL-122 → RL-126 **trước khi chèn ghi chú**: `THU_CHAN_RL122_126=HONG · 8/10` — giữ nguyên làm bằng chứng (cổng không thấy câu sai ở V11344). Sau khi chèn: `DAT · 10/10`. Bảng phương án FU-537 trên chính 7 chỗ này: a (như nay) 0/7 · b1 0/7 · **b2 7/7** · b 7/7 · c 4/7 · d 4/7 · **e 4/7**. Phương án nào cũng chỉ bắt được câu sai **đã biết**; câu sai viết chữ mới chỉ bắt được bằng đọc lại — nên mỗi bản em soát chéo câu kết luận với các RL cũ trước khi đẩy (thêm vào mục 9).

### 3.3 Máy chủ 10 → 14/12 (`soat_thay_doi_1012_1412.py`, chỉ đọc, kho riêng — không đẩy công khai vì có đường dẫn máy chủ)

- Dịch vụ cùng một tiến trình từ **08/12 18:52** (lần khởi động lại cuối).
- Tệp mã sửa sau 10/12 10:00: **đúng 3 tệp, cùng lúc 10/12 10:14** — bộ tự kiểm C28 (FU-292). Ngoài ra chỉ tệp dữ liệu tự sinh hằng ngày và báo cáo đánh giá tự sinh.
- Lịch chạy sửa lần cuối **04/12 21:44** (19 dòng).
- Cảnh báo hệ thống: 1 — thiếu model chính thức MT 13/12 (gpt-oss, hãng trả rỗng).

### 3.4 Bảng 3 AI theo giai đoạn (`ba_ai_theo_giai_doan_1412_out.txt`, chỉ đọc máy chủ)

Giai đoạn: **G1** 01/08 → 10/11 (102 ngày) · **G2** 11 → 25/11 (15 ngày, đợt hết tiền API) · **G3** 26/11 → 13/12 (18 ngày).

**Có mặt (câu trả lời hợp lệ / miền-ngày có kết quả, gộp 3 miền) và lý do thiếu**

| | G1 (306) | G2 (45) | G3 (54) |
|---|---|---|---|
| claude-opus | 305 — thiếu MT 28/08 (không có lượt gọi) | **3** — 41 không có lượt gọi + 1 lỗi (hết tiền API) | 54 |
| gemini-flash | 304 — MT 28/08 (không có lượt gọi) · MT 02/10 lỗi | 45 | 54 |
| gpt-oss | 299 — 5 rỗng / lỗi · MN 01/08 + MT 28/08 không có lượt gọi | 41 — 4 rỗng / lỗi | **52** — MT 01/12 · 13/12 hãng trả rỗng |

MT 28/08 cả ba AI cùng không có lượt gọi — sự cố cả miền, không phải lỗi riêng model.

**Thời gian phản hồi** (`prediction_trace.jsonl`, mỗi ngày–miền–model lấy lượt cuối trước giờ chốt, bỏ lượt shadow; giây: trung vị · p90 · lớn nhất · số lượt > 150 giây)

| | G1 | G2 | G3 |
|---|---|---|---|
| claude-opus | 53,7 · 59,0 · 116,0 · 0 | 55,0 (3 lượt) | 52,7 · 71,8 · 134,8 · 0 |
| gemini-flash | 37,7 · 46,3 · 252,9 · 4 | 36,7 · 46,5 · 54,8 · 0 | **3,2** · 38,9 · 57,2 · 0 |
| gpt-oss | **78,1 · 193,9 · 710,4 · 55** | 25,5 · 64,2 · 420,0 · 1 | 24,5 · 45,5 · 227,8 · 2 |

Hai lượt gpt-oss rơi ở G3 chạy 167 và 177,5 giây rồi hãng trả rỗng (bảng độ tin cậy vận hành — bảng này **chỉ ghi lượt lỗi**: 14 dòng cho 3 AI cả cửa sổ). ⇒ gpt-oss **chậm nhất và rơi nhiều nhất ở G1**; ở G3 lượt thành công nhanh (trung vị 25 giây) nhưng là AI **duy nhất** còn rơi.

**Chất lượng đầu ra — nhãn verdict** (FINAL chỉ nhận CHOT · CHOT_HA · SKIP · BO_QUA; nhãn khác tính ×1,0)

| | G1 | G3 |
|---|---|---|
| claude-opus | 57/305 nhãn lạ (19%) | **29/54 (54%)** — CHOT_1_SO 23 |
| gemini-flash | 4/304 (1%) | 0/54 |
| gpt-oss | 4/299 (1%) — UNKNOWN | 1/52 (2%) |

Nhãn lạ của claude nối với Q12 (FU-531): em lập bảng từng mục hạn 16/12.

**Tỉ lệ bạch thủ trên ngày cả 3 AI cùng có câu trả lời** (KTC95 Wilson; «±» = chênh nhỏ nhất mẫu này phân biệt được)

| | G1 · 298 miền-ngày, nền 34,0% | G3 · 52 miền-ngày, nền 34,4% | gộp · 351, nền 34,1% |
|---|---|---|---|
| claude-opus | 38,6% (33,2–44,2) z +1,69 | 30,8% (19,9–44,3) z −0,56 | 37,6% (32,7–42,8) z +1,41 |
| gemini-flash | 30,5% (25,6–36,0) z −1,30 | 30,8% (19,9–44,3) z −0,56 | 30,5% (25,9–35,5) z −1,46 |
| gpt-oss | 33,9% (28,8–39,4) z −0,05 | 34,6% (23,2–48,2) z +0,03 | 33,9% (29,1–39,0) z −0,08 |
| ± | ~5 điểm | ~12 điểm | ~5 điểm |
| so cặp claude / gemini | 73 / 49 · p 0,04 | 8 / 8 · p 1,00 | 82 / 57 · p 0,04 |

G2 chỉ có **1** ngày cả ba cùng có ⇒ không so được. Theo miền × giai đoạn (18 phép, mỗi AI 3 miền × G1 / G3): \|z\| lớn nhất 2,59 (gemini MN G1 thấp) và 2,29 (claude MN G1 cao), **không lặp lại** ở MT / MB (claude MT G1 z −0,79) và dưới ngưỡng hiệu chỉnh 18 phép (2,77). p 0,04 của cặp claude / gemini cũng dưới ngưỡng 3 cặp (0,017). ⇒ **Chưa có AI nào tách khỏi nền hay khỏi nhau**; bảng này không đủ để đổi model hay trọng số. Đề xuất: **giữ đội hiện tại**.

### 3.5 FU-543 — nguyên nhân 19 miền-ngày dựng lại FINAL trượt (`fu543_giai_thich_1412_out.txt`, chỉ đọc máy chủ)

| nhóm | ngày | cơ chế (mã) | lỗi của ai |
|---|---|---|---|
| ghi đè V10640 (16) | MN 06 · 07 · 09 · 14 · 16 · 17 · 19 · 24/08 · 09 · 12/09 · 10 · 17 · 26/10 · 07 · 11 · 14/11 | `main.py:10409` lấy hạng 1 theo điểm; `:10413-10427` V10640 thay bằng số model chuyên trách (chỉ MN — `_v10640_official_perslice_override.py:67`) | không lỗi — FINAL chạy đúng mã; phép dựng lại không mô phỏng ghi đè |
| hoà điểm (1) | MN 15/09 — 00 và 20 bằng điểm | FINAL giữ 00; phép dựng lại phá hoà theo số lớn hơn ⇒ 20 | lỗi **phép đo** |
| PP-1 giảm ×0,85 (2) | MB 30/08 (34) · 31/08 (46) | `main.py:10230-10244` giảm số «nóng» ở MN / MB; phép dựng lại cộng điểm thành phần **trước** khi giảm | lỗi **phép đo** |

Thêm 3 ngày MN (23/08 · 02/09 · 06/09) cũng là ghi đè nhưng bước 0 vẫn đạt vì PP-1 giảm đúng số bạch thủ — trùng ngẫu nhiên ⇒ cả cửa sổ có **19** ngày ghi đè MN. Từ 15/11 không còn ngày ghi đè: không phải do mã (V10640 vẫn bật tới 26/02/2027 theo QD-081 mục 6c) mà vì model chuyên trách trùng hạng 1 mỗi ngày (phát lại 15/11 → 05/12). Từ V11312 (07/12) lý do chọn ghi rõ «GHI ĐÈ». Bản ghi FINAL ngày ghi đè vẫn mô tả số **trước** ghi đè — đó là FU-429, giữ nguyên.

**Ảnh hưởng tới phép so cách tổng hợp (`so_cap_r0_r5_du_ngay_1412_out.txt`):** tập chung 8 cách của V11342 ở MN có 106 ngày, chỉ chứa **2/14** ngày ghi đè có trong tập R0 → R5 (23/08 · 02/09) ⇒ ở MN phép V11342 gần như so với «FINAL không ghi đè». So lại R1 → R5 với R0 trên tập chung R0 → R5 (giữ ngày ghi đè; R6 · R7 không tính được vì cần bước 0):

| miền · ngày | R1 10 phiếu ngang nhau | R2 đa số AI | R3 đa số ML | R4 combo-super | R5 model tốt nhất 30 ngày |
|---|---|---|---|---|---|
| MN · 119 (thêm 13) | −14,7tr · z −0,51 | +9,8tr · z +0,18 | −34,3tr · z −0,91 | +24,5tr · z +0,55 | −34,3tr · z −0,78 |
| MT · 117 (thêm 0) | **+58,8tr · z +2,09** | +34,3tr · z +0,79 | −9,8tr · z −0,32 | +0,0tr · z +0,00 | +24,5tr · z +0,59 |
| MB · 120 (thêm 2) | −24,5tr · z −0,84 | −14,7tr · z −0,45 | −34,3tr · z −1,02 | −14,7tr · z −0,42 | +19,6tr · z +0,60 |

Tiền là **tiền giả định** theo thước G6 bạch thủ (chênh so với FINAL), không phải tiền đã chơi. 14 ngày ghi đè MN riêng: R4 +4 nháy (+19,6tr), các cách khác ±1 nháy. **1/15** phép \|z\| > 1,96, **0/15** qua hiệu chỉnh 15 phép (\|z\| > 2,94) ⇒ giữ ngày ghi đè **không đổi kết luận** V11342: chưa phân biệt được cách nào với FINAL. MT R1 z +2,09 là cùng một phép như V11342 (MT không có ngày bị bỏ), một phép lẻ trong 15, không lặp lại ở MN / MB (R1 MN z −0,51 · MB z −0,84).

Cửa sổ (PRJ-SELECTION-WINDOW): toàn bộ chuỗi đã lưu 11/08 → 11/12, không cắt theo kết quả; R5 chọn model theo 30 ngày **trước** mỗi ngày (không nhìn trước); ngày bị bỏ chỉ vì một cách không có số ngày đó (MN: R4 có 128, R5 có 123 trên 133 ngày — V11342).

### 3.6 FU-539 — bộ cào kết quả: lỗ hổng chưa phủ và đề xuất 539c v3

Đọc mã (`scraper.py:980-1008` cuộc đua ba nguồn · `scraper.py:186-221` soát thẻ giải · `scheduler.py:1500-1565` vòng chờ của job cào · `scheduler.py:8462-8471` + `:4222-4246` lượt AI MT 16:42). Hiện nay: ba nguồn chạy đua, nguồn đầu tiên trả kết quả không rỗng thắng; job chặn khi **thiếu đài** (D1) hoặc **thẻ giải thiếu nhóm / rỗng** (D2), chờ 30 / 60 giây, tối đa 30 lần (~27,5 phút). 539c v2 (đã thử, chưa cài) thêm soát ngày đủ ba nguồn + chọn kết quả nhiều đài nhất.

| # | ca chưa bắt (cả bản đang chạy lẫn v2) | rủi ro |
|---|---|---|
| 1 | hai nguồn ra **số khác nhau trong cùng một ô** — nguồn về trước thắng rồi khoá ghi L1 giữ vĩnh viễn | số sai vào DB, mọi phép chấm sau đó sai theo |
| 2 | không soát **số chữ số** từng giải (ĐB 6 · G1 5 … G8 2 chữ số); bộ đọc lấy dãy số rồi đệm 0 | một số bị cắt / dính vẫn qua |
| 3 | không so **tập đài với lịch theo thứ**; tên đài MB tự gán | «nhãn đúng ngày, số của ngày khác» (ca xskt 08/12 hiện bảng MB 01/09) không bị bắt nếu đủ số đài |
| 4 | «nhiều đài nhất» không có trần: nguồn trả thừa đài (vd trang gộp 7 ngày) sẽ luôn thắng | chỉ an toàn khi cài **cùng** soát ngày v2 + soát tập đài (#3) |
| 5 | hết 30 lần thử vẫn ghi dữ liệu thiếu | thiếu đài vào DB im lặng |
| 6 | vòng chờ đếm **số lần**, không đếm **giờ**; một nguồn treo giữ cả lượt (mỗi yêu cầu 15–20 giây × 3 lần thử) | có thể vượt giờ chốt |
| 7 | chưa đo thời gian từ lúc xổ tới lúc DB đủ: MN đủ ~16:40 – 16:42, lượt AI MT 16:42 chạy **dù MN chưa đủ**, chốt MT 16:55 | biên 0 – 2 phút trước lượt AI MT, 13 – 15 phút trước chốt — ngắn hơn vòng chờ 27,5 phút |

**Đề xuất 539c v3 = v2 + sáu phép**: (a) **đồng thuận chéo** — khi hai nguồn cùng có một ô mà khác số thì không ghi, chờ nguồn thứ ba / cảnh báo; (b) soát **số chữ số** từng giải; (c) so **tập đài với lịch theo thứ** (nguồn chuẩn 41 đài, C28 đã có); (d) «nhiều đài nhất» có trần = số đài theo lịch, chỉ cài cùng v2; (e) vòng chờ theo **giờ** (dừng trước mốc chốt, ghi cảnh báo thay vì ghi dữ liệu thiếu); (f) ghi **giờ DB đủ** từng miền-ngày để đo biên thật. Tách theo đề nghị TanPhatAI: **539a** sửa dữ liệu cũ có công bố gốc (giữ giá trị cũ + giờ sửa + nguồn, không viết lại FINAL đã chốt) · **539b** đối soát cảnh báo · **539c** bảo vệ bộ cào. Cả ba đổi dữ liệu / đường ghi ⇒ **chờ anh duyệt + phiếu cài 6 mục**, cài sau 18:45.

### 3.7 /pnl-tracker và tiền giả định

- Sổ tương tác có lời anh **02/12/2026 21:34:14**: *«/pnl-tracker tiền thật của anh đúng rồi nhưng ngắn hạn thôi ah, anh ko chơi chỉ theo dõi và nhập liệu còn khó khăn lâu quá nên ko nhập nữa…»* — khớp lời anh nói với TanPhatAI. V11342 mục 9 nói không tìm thấy câu đó: **câu với TanPhatAI** đúng là không có trong sổ, nhưng **ý đó** có ở dòng 02/12.
- Phân biệt: **/pnl-tracker** (`main.py:16950`) = anh tự nhập tiền thật, chỉ để nhìn, không dùng làm thước · **tổng kết tháng G6** (QD-085, bản tin đầu phiên mục [7]) = tiền **giả định** theo thước cố định, dùng để thấy ngắn hạn là may rủi, không phải tiền anh chơi · **tiền trong các phép so cách tổng hợp** (V11340 · V11342 · bản này) = tiền giả định, đã ghi rõ trong bảng.

## 4. Hướng xử lý và vì sao chọn

- **Rút lại tại chỗ, không sửa câu cũ** (PRJ-RETRACTION-001): người đọc bản công khai V11344 phải thấy ghi chú ngay dưới câu sai. Dấu hiệu RL đăng ký đủ biến thể chữ đã dùng, để bản sau chép lại thì cổng bắt.
- **Không sửa cổng `_v11085`** dù đã thấy rõ điểm mù: đổi luật cổng là quyết định của anh (FU-537) — em chỉ thêm số đo trên ca V11344.
- **Đo lại thay vì lập luận**: ý ④ và FU-543 đều trả lời bằng phép chỉ đọc mới, có tệp đầu ra tái lập được (RM-11).
- **So lại R0 → R5 trên chuỗi đã lưu** (không gọi máy chủ, không tính lại phiếu) — chỉ đổi tập ngày để trả lời đúng câu TanPhatAI hỏi (ngày bị bỏ có làm lệch phép so không). Không thử cách mới (QD-085 G1).
- **FU-539 dừng ở đề xuất**: cài thay đổi đường ghi kết quả cần anh duyệt + phiếu cài; lượt này lại trong giờ cấm.
- **Không lặp lại bảng 21 câu**: mục 9 thay bằng bảng bàn giao ngắn theo khung TanPhatAI đề nghị.

## 5. Đã làm gì

Tất cả trong `docs/phien_20261206/chi_thi_1412/` (kho riêng; bản công khai chỉ có các tệp không chứa đường dẫn / kết nối máy chủ):

- `BAI_TANPHATAI_1412_NGUYEN_VAN.md` — nguyên văn bài anh dán.
- `soat_thay_doi_1012_1412.py` → `_out.txt/.json` — soát máy chủ 10 → 14/12 (chỉ đọc, chỉ kho riêng).
- `ba_ai_theo_giai_doan_1412.py` → `_out.txt/.json` — bảng 3 AI theo giai đoạn (chỉ đọc).
- `fu543_giai_thich_1412.py` → `_out.txt/.json` — phân loại từng ca FU-543 (chỉ đọc).
- `so_cap_r0_r5_du_ngay_1412.py` → `_out.txt` — so lại R0 → R5 giữ ngày ghi đè (cục bộ, đọc chuỗi đã lưu V11340).
- `diem_mu_cong_v11344.py` → `_out.txt` — 7 chỗ trùng dấu hiệu ở bản gốc V11344 × phương án cổng FU-537.
- `rut_lai_rl122_126.py` — kiểm tiền đề bằng assert (đếm lại Q7 · soát máy chủ · V11335 · bảng 3 AI) rồi thêm RL-122 → RL-126 vào `docs/SO_RUT_LAI.json` và chèn 10 ghi chú (5 bản riêng + 5 bản công khai V11344); `thu_chan_rl122_126_truoc_chen_out.txt` (HONG 8/10 — bằng chứng điểm mù) · `thu_chan_rl122_126_out.txt` (DAT 10/10).
- `ghi_tai_lieu_v11345.py` — kiểm số trong báo cáo khớp đầu ra (RM-11) rồi ghi bốn mặt + khối FU (FU-543 đóng · FU-537 · FU-539 · FU-524 · FU-542 · FU-462) + dòng sổ tương tác.

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| `_v10920_decision_ledger` (17:17 · 17:49) | **0 TRÔI** · 23 đã thay thế · 1 chưa kết luận (DB cục bộ cũ, RM-01 — số trong báo cáo đo thẳng trên DB máy chủ, chỉ đọc) |
| thử chặn RL-122 → RL-126 trước chèn | HONG 8/10 (cổng không thấy câu sai V11344 — điểm mù FU-537) |
| thử chặn RL-122 → RL-126 sau chèn | DAT 10/10 |
| `_v11085` rút lại — REPORT / CONTEXT V11345 + 5 tệp mới kho công khai (cả V11344 đã chèn) | **SACH** |
| `_v11088` cửa sổ chọn | lần đầu **chặn 5 chỗ** (nói tỉ lệ bạch thủ mà chưa khai cửa sổ) ⇒ thêm hai dòng khai cửa sổ cố định (mục 1 · mục 3.5) ⇒ **SACH**; không sửa cổng / sổ cổng |
| `_v11062_nang_version.py --kiem` | **ĐẠT** (bốn mặt đi cùng nhau, governance_seq 657) |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất |
| `ghi_tai_lieu_v11345.py` (RM-11) | mọi số trong báo cáo khớp tệp đầu ra; mục treo 35 → 34, 0 mồ côi |
| công cụ đẩy công khai | `DAY_CONG_KHAI=SACH` · bản công khai giống hệt bản riêng · cảnh báo phương án e 0 chỗ · điều hướng khớp thư mục thật |
| report gate ① toàn dải + ② `V11345` | chạy SAU khi đẩy công khai — kết quả ghi ở thông điệp commit kho riêng |

Phiếu cài: **không áp dụng** — không cài gì; băm 4 bảng khoá không áp dụng (không ghi DB).

## 7. Vướng vấp

- Bảng đếm lại Q7 lỗi mã hoá console (cp1252) — chạy lại với `PYTHONIOENCODING=utf-8`.
- Assert tiền đề trong `rut_lai_rl122_126.py` hỏng vì khoảng trắng (7 dấu cách, em viết 6) — sửa chuỗi.
- Báo cáo trợ lý con về FU-543 nói «phép so 8 cách bỏ 13/16 ngày ghi đè»; đếm lại bằng máy: cả cửa sổ có **19** ngày ghi đè MN, **14** nằm trong tập R0 → R5, tập 8 cách V11342 giữ **2** ⇒ dùng số đếm máy (in trong `so_cap_r0_r5_du_ngay_1412_out.txt`), không dùng số của trợ lý con.
- Cổng `_v11088` chặn 5 chỗ ở bản nháp (tỉ lệ bạch thủ chưa khai cửa sổ) — thêm hai dòng khai cửa sổ, không đụng cổng.
- Câu sai V11344 tái phạm RL-118 · RL-120 vì em viết lại kết luận cũ bằng chữ mới mà không soát với sổ rút lại — đã thêm thói quen soát chéo vào mục 9.

## 8. Gỡ về

- Không cài, không đổi DB, máy chủ không đổi ⇒ không có gì để gỡ trên máy chủ.
- Tài liệu: `git revert` commit V11345 ở hai kho. Ghi chú rút lại **không gỡ** (gỡ là xoá dấu vết đã sai).

## 9. Theo dõi tiếp

**Bảng bàn giao ngắn** (thay bảng 21 câu; «đổi?» = có đổi số / dữ liệu / quyền không):

| việc | lỗi / tác động | đã xác minh tới đâu | đề xuất | đổi? | cần anh quyết |
|---|---|---|---|---|---|
| FU-539 · bộ cào kết quả | 7 ca chưa bắt (mục 3.6); nặng nhất: hai nguồn khác số cùng ô | đọc mã + 539c v2 thử 32/32 · 8/8 trên bản chép; v3 chưa viết | em viết + thử 539c v3 trên bản chép (việc agent, hạn 16/12), rồi trình phiếu cài; tách 539a / b / c | đổi **đường ghi dữ liệu** | duyệt cài (sau khi v3 thử xong) |
| FU-537 · cổng rút lại | tha 7/7 câu sai V11344 | đo trên 7 chỗ: e 4/7 · b2 7/7 | chọn phương án: b2 bắt đủ 7/7 ở đây nhưng **chưa đo** báo động giả trên kho; b (gần b2) đã đo +26 chỗ, 19 báo động giả; c +11 (V11318 · V11319) | không đổi số | chọn phương án |
| FU-524 · Q7 ba lớp | nóng/lạnh đổi ≥ 1 thẻ FINAL 3/15 (RL-122) | phát lại 15 miền-ngày | giữ nguyên; bảng từng lớp hạn 16/12 | gỡ lớp = đổi số | sau khi có bảng |
| FU-531 · Q12 nhãn / prompt | claude 54% nhãn lạ từ 26/11 | đếm nhãn 3 giai đoạn (mục 3.4) | bảng từng mục A / D hạn 16/12 | đổi = đổi số + prompt | sau khi có bảng |
| FU-540 · xiên 2 ngày ghi đè MN | xiên 2 theo hạng 1 + 2, không chứa bạch thủ đã ghi đè | 19 ngày ghi đè đã liệt kê (mục 3.5) | câu hỏi sản phẩm | đổi số MN | chọn cách |
| FU-542 · hai lỗi phía AI | (i) roster tính cả cách ly hết hạn · (ii) cờ JSON / nhiệt độ | (i) bản vá thử 7/7 trên bản chép | tách (i) và (ii) như TanPhatAI đề nghị; (i) trình phiếu cài riêng | (i) đổi đếm roster · (ii) đổi đầu ra AI | duyệt (i); (ii) cần QD |
| FU-462 · ảnh chụp DB cũ | chiếm chỗ, cùng ổ | điều kiện 7/7 đêm đạt | **không dời / không xoá** (khuyến nghị cũ giữ nguyên) | không | xác nhận giữ |
| 3 AI | không AI nào tách khỏi nền / nhau | bảng mục 3.4 | giữ đội; không đổi trọng số | không | không |
| FU-543 | — | **ĐÓNG** — nguyên nhân mục 3.5 | — | không | không |

**Còn treo khác:** bản tin đầu phiên báo 19 mục quá hạn; sau bản này còn 18 (FU-462 · FU-500 hạn 09/12; FU-488 · FU-541 · FU-516 · FU-434 · FU-263 · FU-542 · FU-540 · FU-538 · FU-493 · FU-523 · FU-529 · FU-429 · FU-387 · FU-267 · FU-324 · FU-327 hạn 13/12) — phần lớn chờ anh; danh sách đầy đủ ở `REPORT_V11341` mục 9 và bảng trên. FU-539 (hạn 13/12) dời 16/12 ở bản này vì việc kế tiếp là của agent (viết + thử v3); FU-543 đóng ⇒ còn treo 34 mục.

**Thói quen mới (từ RL-123):** trước khi đẩy báo cáo, soát chéo mọi câu kết luận về «cách tổng hợp» · «model» · «cài» với `docs/SO_RUT_LAI.json` — cổng chỉ bắt chữ đã đăng ký.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14/12/2026 17:13: *"Xem tiếp phân tích này và kiểm tra xử lý tiếp dùm anh"*; lời anh với TanPhatAI (trong bài dán, không giờ): *«cái này là tool để anh thấy trực quan lời lỗ thôi chứ ko không mang ý nghĩa đo lường»* | `chi_thi_1412/BAI_TANPHATAI_1412_NGUYEN_VAN.md` · `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | FINAL ghi đè bạch thủ MN bằng V10640 ở 19 ngày; PP-1 ×0,85 ở MN / MB; cài C28 10/12 10:14; lượt AI MT 16:42 chạy dù MN chưa đủ; cuộc đua ba nguồn lấy nguồn về trước | `main.py:10409-10427` · `:10230-10244` · `soat_thay_doi_1012_1412_out.txt` · `scheduler.py:8462-8471` · `scraper.py:980-1008` |
| `DOC_SAID` | V11344 §1 · §3.1 năm câu sai (RL-122 → RL-126) | `REPORT_V11344.md` (đã chèn ghi chú) |
| lệch | `DOC_SAID` ≠ `CODE_DID`: V11344 nói không cài từ 08/12, mã máy chủ có cài 10/12 · `DOC_SAID` ≠ `DOC_SAID`: V11344 ngược V11337 (Q7) và V11342 (so cặp) | RL-122 · RL-123 · RL-124 |

Code đi trước tài liệu: không (lượt này không đổi mã chạy).

TanPhatAI cần làm: (1) cập nhật «00 Current Control» từ V11331 lên V11345, mang theo năm đính chính RL-122 → RL-126 (Q7 nóng/lạnh đổi ≥ 1 thẻ FINAL 3/15 · các cách tổng hợp chưa phân biệt được với FINAL, không phải «không hơn» · có cài 10/12 10:14 · gpt-oss chưa phân biệt được với nền · thứ tự rơi phải tách giai đoạn); (2) ghi phạm vi /pnl-tracker = công cụ anh nhập để nhìn lời lỗ, không phải thước đo — khác tiền giả định G6 (QD-085); (3) theo dõi FU-543 đã ĐÓNG (nguyên nhân: ghi đè V10640 MN + hai lỗi phép đo) và kết quả so lại R0 → R5 đủ ngày (1/15 chưa hiệu chỉnh, 0/15 sau hiệu chỉnh); (4) bảng bàn giao mục 9 thay bảng 21 câu — đề xuất 539c v3 · FU-537 · FU-542 tách (i)/(ii) chờ anh.
