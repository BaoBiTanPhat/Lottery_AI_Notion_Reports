# V11225 — FU-496 phía máy chủ: «Model tốt nhất» /accuracy · huy hiệu «xx% 30d» · cảnh báo «hôm nay» · tư vấn model chỉ theo đội ĐANG CHẠY (không đổi số official) — cài 11:07 + bản vá V11225b 11:15 (02/12/2026)

> Phiên: 02/12/2026 ~10:59 → ~11:40 ICT · Agent: Claude Code (Opus 5.5) · Kho riêng: commit `fe2437e` (nhánh `fu438/admin-only-p0a`)
> Tầng (RM-12): **DEPLOYED** 11:07 / 11:15. Không chạm `/du-doan`, writer `final_bundles`, bộ chọn model.

## 1. Tóm tắt

Bốn chỗ HIỂN THỊ phía máy chủ còn dùng tập model cũ (có model đã rút, thiếu `gpt-oss-120b`) — phần còn lại của FU-496 sau khi giao diện đã sửa ở V11224b:

| chỗ | trước | sau |
|---|---|---|
| «Model tốt nhất» trang /accuracy | WR cao nhất của MỌI model — 30 ngày ra `claude-sonnet-4-6` (đã rút, ngoài đội) | chỉ model trong đội bỏ phiếu, ≥ 30 lượt đã chấm ⇒ `combo-super` (vẫn chỉ là «cao nhất trong cửa sổ», KHÔNG phải lợi thế — QD-085) |
| huy hiệu «xx% 30d» trang /app | còn gắn cho `glm-5.1` · `claude-sonnet-4-6` (không còn chạy) | chỉ model CÒN CHẠY ở miền (đội bỏ phiếu ∪ model không token ACTIVE — giữ `combo-no-token`) |
| cảnh báo «hôm nay» /accuracy | đếm AI bằng tập 7 model cũ (thiếu `gpt-oss-120b`) + ngưỡng «≥ 5 AI» ⇒ với đội 3 AI không bao giờ chạy | đếm đủ 3 AI đội + ngưỡng co theo cỡ đội (TẠM) |
| tư vấn model | tập ~20 model viết cứng, có model đã rút | chỉ đội AI chính thức của miền |

Owner dặn 10:59:44 «… có các yếu tố đổi số thì dừng đợi hết chu kỳ xổ …» ⇒ bản này thuộc nhóm KHÔNG đổi số nên cài trước giờ chốt. Một vấp quan trọng: phép
thử K3 của lượt chạy khô đầu MÙ (mục 7) — agent tự bắt sau khi cài, vá ở V11225b cùng phiên, có thử hai chiều thật.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Cả hai dòng đã vào `docs/SO_TUONG_TAC_OWNER.md` (append-only, nguyên văn đối chiếu bản chép phiên).

## 3. Đào bới / phát hiện

1. **Phân loại việc còn lại theo lời dặn 10:59:44** — KHÔNG đổi số (làm trong ngày): V11225 (bản này) · gói công cụ C8 · rút lại FU-480/482 · FU-478 · FU-498 ·
   rà mục quá hạn. CÓ THỂ đổi số (đợi sau 18:45): FU-493 (an toàn học lại) · FU-494 (7 lỗi nhỏ miền/thứ/đài) · FU-488 (metadata writer bundle).
2. **Bốn chỗ hiển thị** dùng tập model cũ — tra mã thật (RM-10): `database.get_accuracy_dashboard` · `main.model_warnings_api` · `main.accuracy_today_warnings`
   · `main.get_model_selection` + `main.get_smart_default_model`. Tập cũ viết cứng đọc từ bản mã trước sửa (commit trước `fe2437e`).
3. **Sổ đăng ký model vẫn ghi `glm-5.1` · `claude-sonnet-4-6` là ACTIVE, `output_eligible` True** — đội chỉ thu về 3 AI nhờ lớp roster trong
   `get_output_eligible_ids(region)`. Vì vậy mọi chỗ lọc theo `ALL_RUNTIME_MODELS` đều còn hai model đã rút.
4. **Khoá thật của `/api/model-warnings` là chữ thường** `mn/mt/mb` (`database.get_model_warnings`, app.js cũng đọc chữ thường) — đây là gốc của vấp ở mục 7.
5. **`combo-no-token` vẫn chạy mỗi ngày** (dòng `predictions` 29/11 → 02/12 cả 3 miền), vẫn có trong ô chọn /app, chỉ không bỏ phiếu ⇒ phải GIỮ huy hiệu.
   `glm-5.1` · `claude-sonnet-4-6` dòng cuối 01/12 (rút ở V11220 tối 01/12).
6. **Cảnh báo «hôm nay»:** 02/12 MN có dòng của `claude-opus-4-6` · `gemini-2.5-flash` · `gpt-oss-120b` ⇒ tập cũ đếm được 2 (< 3) ⇒ cả khối cảnh báo không chạy.
7. **Model mặc định tư vấn** cũ và mới ra CÙNG kết quả (gemini · gemini · gpt-oss) — tập cũ tình cờ chứa các model này ⇒ vế đó KHÔNG phân biệt được (ghi thẳng).
8. Chữ cũ còn trên giao diện (chưa sửa — ghi vào FU-496): tooltip «Dự đoán ban đầu lúc 04:00» (thật 05:00) · tooltip combo-super «… rules … Khi CHOT →
   71% đúng» (từ Câu D combo không còn luật; «71%» không có số đo) · tooltip «Chạy sớm 04:00» · giá trị mặc định 04:15/04:00 ở trang Cài đặt · lựa chọn
   «Lane-test» ẩn ở /pnl (lane đã dừng).

## 4. Hướng xử lý và vì sao chọn

- **Lấy tập từ sổ đăng ký, không viết cứng lại:** `_v11225_doi_ai(region)` = đội bỏ phiếu (`get_output_eligible_ids`) trừ nhóm không token — đổi đội sau
  này các trang tự theo, không phải sửa lại bốn chỗ.
- **Huy hiệu theo «còn chạy», không theo «bỏ phiếu»:** bản vá đầu lấy đội bỏ phiếu ⇒ gỡ nhầm huy hiệu `combo-no-token` (chạy khô lần 1 cho thấy). Đổi thành
  đội bỏ phiếu ∪ model không token ACTIVE, rồi đối chiếu với dòng `predictions` thật (K8).
- **«Model tốt nhất» thêm sàn 30 lượt** — model đã rút đứng đầu với 17 lượt trong cửa sổ (đo lại trên mã đang chạy sau cài: `claude-sonnet-4-6` WR 35,3 %
  trên 17 lượt · `combo-super` 17,8 % trên 90 lượt — `database.get_accuracy_dashboard(days=30)`); nhãn vẫn nói rõ đây không phải lợi thế (QD-085).
- **Ngưỡng cảnh báo co theo cỡ đội** — giữ ý đồ «bầy đàn» của bản gốc; ghi rõ là ngưỡng TẠM vì chưa đo tần suất bật trên đội 3 AI.
- Không đổi số ⇒ cài ngay trong khung 09:00–14:30, tránh phút :04–:06.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `web/backend/main.py` | `_v11225_doi_ai()` · tư vấn + model mặc định theo đội · cảnh báo «hôm nay» theo đội + ngưỡng co · huy hiệu lọc theo tập «còn chạy» (V11225b: `.upper()` + tập còn chạy) |
| `web/backend/database.py` | «Model tốt nhất» chỉ trong đội, ≥ 30 lượt đã chấm |
| `web/backend/_v11225_cai.py` · `_v11225b_cai.py` | bộ cài (bước 0 so sha với manifest chạy khô · tải tệp, giữ bản trước-cài để gỡ về · MỘT restart · kiểm sau chỉ đọc · băm 4 bảng khoá) |
| `docs/phien_20261202/v11225/` | chạy khô V11225 (K0–K5) · chạy khô V11225b (K0 · K1 · K3 · K6 · K7 · K8) · manifest · đầu ra hai lượt cài |

Lượt cài (chi tiết `evidence/`): V11225 restart 11:07:10 · PID 2196682 → 2202771 · V11225b restart 11:15:40 · PID 2202771 → 2205732 — mỗi lượt 24 job,
0 Traceback, admin không đăng nhập ⇒ 401, 14/14 phép sức khỏe OK, cổng sống QD-027 ĐẠT, 4 bảng khoá (`predictions` · `final_bundles` · `lottery_results` ·
`model_daily_eval`) sha dòng cũ giữ nguyên, tổng dòng +0.

## 6. Cổng kiểm

- Chạy khô V11225: K0–K5 ĐẠT (`evidence/chay_kho_v11225_out.txt`) — **trong đó K3 MÙ**, xem mục 7.
- Chạy khô V11225b: K0 · K1 · K3 · K6 · K7 · K8 ĐẠT (`evidence/chay_kho_v11225b_out.txt`). K3 hai chiều thật: mã đang chạy lộ `claude-sonnet-4-6` (MN) ·
  `glm-5.1` (MT/MB), mã mới 0; tập còn chạy giữ nguyên 11 model/miền. K8: MN 02/12 tập còn chạy BẰNG tập model có dòng; MT/MB ⊆ (nhóm AI chưa chạy lúc đo).
- Kiểm sau cài V11225b trên mã đang phục vụ: khoá trả về `mb/mn/mt` · ngoài tập còn chạy 0 · 11 huy hiệu/miền · `combo-no-token` còn huy hiệu ở cả 3 miền.
- Cổng commit kho riêng (khoá phiên · ghi an toàn · đoán tên · mất mục · bốn mặt §63 · rút lại · cửa sổ chọn · stdout · thử nghiệm) — qua.

## 7. Vướng vấp

1. **Phép thử K3 của chạy khô V11225 MÙ (RM-15).** Mã V11225 lọc `if rgn_key in ('MN','MT','MB')` trong khi khoá thật là chữ thường ⇒ phép lọc không bao giờ
   chạy; phép thử so khoá cùng kiểu ⇒ bỏ qua cả ba miền ⇒ «cũ rỗng · mới rỗng» rồi báo ĐẠT. Agent ghi nhận K3 «không phân biệt» nhưng đọc nhầm thành «cũ cũng
   sạch». Bắt được ~11:10 khi đọc `get_model_warnings` để viết tài liệu. Hậu quả: không có — mã cài 11:07 chạy y hệt mã cũ ở route này. Bài học: kết quả
   «cũ = mới = rỗng» là dấu hiệu phép thử MÙ, phải soát phép thử trước khi kết luận.
2. **Bản vá đầu gỡ nhầm huy hiệu `combo-no-token`** — lọc theo đội bỏ phiếu thay vì «còn chạy». Chạy khô lần 1 của V11225b cho thấy ⇒ sửa trước khi cài.
3. **K8 lần đầu trượt vì phép thử**, không vì mã: lấy «ngày gần nhất có dòng» = 02/12 cho MT/MB trong khi nhóm AI + combo-super của hai miền này 16:42/17:42
   mới chạy ⇒ sửa phép thử: miền đã chạy đủ ngày thì đòi BẰNG, miền chưa chạy nhóm sau thì chỉ đòi ⊆ và ghi rõ «kiểm tối nay».

## 8. Gỡ về

V11225b: chép bản trước-cài (`.pre_v11225b`) của `main.py` về chỗ cũ + restart `lottery` (so PID). V11225: bản trước-cài (`.pre_v11225`) của
`main.py` + `database.py` + restart. Lệnh đầy đủ ở kho riêng.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| K8 vế (b) cho MT/MB: tập còn chạy = model có dòng 02/12 | agent, sau 17:42 02/12 (cùng lượt kiểm MB) |
| FU-496 phần còn lại: huy hiệu so nền từng miền · 4 định nghĩa «WR» · /pnl «Mỗi nháy trúng» · Coverage/Lift/EV (cần định nghĩa) | agent + owner, hạn 10/12 |
| FU-496 chữ cũ: tooltip 04:00 · tooltip combo «71% đúng» · mặc định 04:15/04:00 · «Lane-test» ở /pnl | agent, trong ngày (không đổi số) |
| Hỏi owner (nhẹ): /user-view mặc định hiện số của MỘT model — có muốn hiện số CHÍNH THỨC (bundle) không | owner |
| Ngưỡng cảnh báo «hôm nay» là TẠM — đo tần suất bật trên đội 3 AI sau ~2 tuần | agent |
| Việc CÓ THỂ đổi số (FU-493 · FU-494 · FU-488) — chỉ làm sau chu kỳ xổ 02/12 | agent, sau 18:45 |
| Kiểm sống Câu D tối nay (MT 17:05 · MB 18:10) + sáng 03/12 | agent (đã đặt hẹn giờ) |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (nguyên văn mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | `main.py` · `database.py` + hai lượt cài, mỗi lượt một restart | `evidence/cai_v11225_dau_ra.txt` · `evidence/cai_v11225b_dau_ra.txt` · hai đầu ra chạy khô |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11225 (FU-496) | kho riêng |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — sổ đăng ký model ghi `glm-5.1` · `claude-sonnet-4-6` ACTIVE / `output_eligible` True trong khi đội thật
(QD-087) đã rút hai model này; các trang đọc thẳng sổ đăng ký nên hiện sai. Bản này sửa phía hiển thị; dọn trạng thái trong sổ đăng ký là việc riêng (đụng
`get_expected_models` của lịch chạy) — chưa làm.

TanPhatAI cần làm: đồng bộ V11225 (FU-496) vào sổ của TanPhatAI; code đi trước tài liệu trong phiên (cài 11:07 / 11:15, tài liệu ghi ~11:25) — căn cứ ở `docs/SO_TUONG_TAC_OWNER.md` dòng 02/12 10:59:44; theo dõi K8 MT/MB tối 02/12.
