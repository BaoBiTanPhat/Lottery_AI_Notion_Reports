# REPORT V11379 — trưa 16/12: QD-105 — học vào vùng riêng thử trên bản chép (72/72) · truy nguyên D2 · G5 · rà prompt theo nhóm · bảng trạng thái ngắn (không cài)

**Ngày:** 16/12/2026 (11:29–13:xx) · **Căn cứ:** anh «xem và xử lý tiếp dùm anh» (16/12 11:29:46) kèm bài TanPhatAI dán nguyên khối, ghi thành
**QD-105**. Bản này làm bốn trong sáu chỉ thị của bài: (1) học lại · (2) D2 · (4) prompt + G5 · (5) bảng trạng thái. Chỉ thị (3) FU-539 nhiều tiến
trình làm ở **V11380** (đang chạy trên máy dev). Chỉ thị (6) trả lời ở mục 4. **Không cài gì, không đổi cơ chế đang chạy, không khởi động lại, không
đổi số, không gọi AI, không sửa prompt.**

**Tầng (RM-12):** học vào vùng riêng là `REPORT_PROVEN` **trên bản chép** (thư mục tạm cô lập trên máy chủ, đã xoá). **BẢN THỬ, CHƯA CÀI.** D2 · G5 ·
rà prompt · bảng trạng thái là hồ sơ đọc mã, tài liệu và sổ, **không phải quyết định của anh**.

## 1. Tóm tắt

- **(1) Học vào vùng riêng — thử trên bản chép máy chủ, 72/72 phép đạt.**
  - Cách làm mới: học trong một thư mục riêng, kiểm từng model trong 12 model, đủ 12/12 mới thay cả bộ. Thay bộ có nhật ký; chết giữa lúc thay thì
    `--phuc-hoi` trả lại đúng những tệp đã đổi.
  - 9 ca: học bình thường · chết khi đang ghi một model · chết như mất điện khi đang lưu LSTM · chết giữa lúc thay bộ · xung đột · tệp hỏng sau kiểm ·
    thiếu torch · gỡ về tay.
  - So với mã đang chạy (V11376): ở các kiểu hỏng đã thử, thư mục model đang phục vụ **không đổi**. Đếm đúng 5/12 (mã cũ ghi «1/12»). LSTM trả rỗng
    ghi FAILED (mã cũ ghi OK).
  - Bộ đang phục vụ trên máy chủ không đổi: băm 18 tệp model · băm danh sách mốc · 6 mốc · PID dịch vụ, cả bốn như trước.
  - Còn **khe đổi tên**: nếu chết đúng lúc đổi tên, lượt ML 05:00 có thể chạy trên bộ lẫn trước khi lượt kiểm 06:30 trả lại. Có cách bịt (VR-d),
    chưa làm. Hồ sơ mục 6 ghi đủ 7 chỗ chưa thử hay còn rủi ro.
- **(2) D2 — chưa có quyết định của anh.** QD-086 C10 chỉ quyết **tầng kết quả** /du-doan: còn ≥ 1 model thì ra số, gắn nhãn DEGRADED. Bước «một tệp
  model thiếu hay 0 byte ⇒ huỷ cả lượt ML ba miền» là mã commit `08a69be` ngày 14/04/2026, không gắn mã quyết định nào. Sổ 124 mục không mục nào chọn
  «huỷ cả lượt». Bản trình V11359 viết «cố ý an toàn»; chữ «cố ý» đó là của người viết mã, đã đính chính trong hồ sơ.
- **(4a) G5 — hệ ĐANG gửi G5** của đài miền Nam và miền Trung (bản dump: MN 6 · MT 9 · MB 11 dòng; các dòng ở prompt MB là đài nguồn MN / MT).
  - Ba tài liệu tự nhận là ý anh nhưng ghi ngược nhau: chú thích mã 16/03 · luật 30/03 · khoá kiến thức Notion 07/08.
  - Không tài liệu nào có nguyên văn lời anh ⇒ **không quy cho anh**. Không đổi gì.
- **(4b) Rà prompt theo nhóm.** Mỗi đợt 0 → 4 ghi: nguồn yêu cầu · câu cũ → câu mới · đổi dữ liệu hay cách xử lý · chỗ máy đọc · gỡ về · thử trên bản
  chép · có đổi hành vi không.
  - Ba điểm bài TanPhatAI nêu (chốt hạ vừa đòi vừa cấm · nhãn «theo thứ» mà không lọc thứ · ví dụ 64 / 46 trái luật biến thể) có trước / sau nguyên văn
    từng câu.
  - Phép soát chữ trích: `KIEM_RA_SOAT_PROMPT=DAT · sai 0`.
  - Không đề xuất nào xoá khối dữ kiện anh GIỮ ở QD-094. Mọi đợt cần mã QD mới (QD-101 còn hiệu lực).
- **(5) Bảng trạng thái webapp ngắn** cho trang Notion «00 · CURRENT CONTROL»: 14 dòng, bốn cột tầng tách riêng (đã cài · kiểm sau cài · chạy tự nhiên ·
  chỉ bản chép), dẫn báo cáo gốc mới nhất. Agent không ghi Notion (§57.1); TanPhatAI chép.
- **(6)** không có sửa lỗi nào vừa đã xác minh, vừa không đổi số, vừa nằm trong quyền anh đã cho mà còn chưa cài. Mọi mục còn lại đều đổi hành vi ⇒
  trình riêng (mục 4).

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 16/12 11:29:46 | «xem và xử lý tiếp dùm anh» *(kèm bài TanPhatAI dán nguyên khối — chép nguyên văn ở `chi_thi_1612/BAI_TANPHATAI_1612_NGUYEN_VAN.md`)* | YÊU_CẦU | ghi QD-105 · làm chỉ thị (1) (2) (4) (5) ở bản này · (3) ở V11380 · (6) trả lời ở mục 4 |

Sáu chỉ thị cuối bài là chữ của TanPhatAI. Bài ghi «Em chưa gửi trực tiếp chỉ thị này cho Claude Code». Agent làm theo vì anh kèm lời «xem và xử lý
tiếp» (tiền lệ QD-099 · QD-102 · QD-104). Nguyên văn bốn chỉ thị bản này làm:

- (1) «Giữ lịch học lại hằng tuần theo quyết định của anh. Ưu tiên hoàn thiện và thử trên bản sao phương án bảo vệ trước/sau học, kiểm từng model,
  cảnh báo và
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  Phân biệt rõ bản thử với bản đã cài.»
- (2) «Với D2, truy nguyên quyết định về chạy thiếu nguồn và đối chiếu phạm vi hiện hành trước khi đề xuất; không tự đổi chính sách.»
- (4) «Rà bảng prompt theo từng mục, giữ yêu cầu thuần ngữ cảnh và điều kiện có giá trị; làm rõ G5, không quy cho Owner khi thiếu nguồn. Phần có thể
  đổi hành vi trình riêng.»
- (5) «Đồng bộ bảng trạng thái webapp ngắn gọn lên tài liệu điều khiển, dẫn báo cáo mới nhất; không biến báo cáo hay đề xuất thành quyết định của anh.»
- (6) «Các sửa lỗi đã xác minh, không đổi số và nằm trong quyền/gate anh đã cho thì xử lý theo quy trình; phần đổi hành vi, dữ liệu chính thức hoặc chưa
  rõ quyền thì dừng và trình riêng.»

Từ 11:29:46 tới lúc ghi báo cáo, anh không nói thêm gì. Em chưa nhận câu trả lời nào cho các câu đang chờ (D3 / D4 · D2 · FU-539 K1–K3 · E2 · FU-496).

## 3. Đào bới / phát hiện

**Học vào vùng riêng (hồ sơ `chi_thi_1512/hoc_lai/vung_rieng/HOC_VUNG_RIENG_BAN_CHEP_20261216.md`):**

1. Bản chép dựng 11:58 trên máy chủ, chạy 11:59 → 12:19, xoá 12:21 (giờ VN). DB chép 12,3 giây, đếm bốn bảng bằng nhau (`training_history` 459 ·
   `ml_retrain_guard_log` 225 · `lottery_results` 16.087 · `predictions` 18.205).
2. Lớp chặn nạp vào **26** tiến trình python: **0** lần định ghi ra ngoài bản chép, mở DB ngoài hay gọi mạng. Ngoài ra có 2 lần giết giả và 6 lần chặn
   torch, cả hai có chủ ý. Bộ nhớ lớn nhất **403 MB** (trần 1.500 MB, 1 CPU).
3. **VR1** học bình thường: **367,5 giây** (H1 của V11376: 316,4 giây). Vùng riêng 1.195 MB, dựng 6,8 giây. Kiểm 12/12 · thay bộ XONG 28 tệp · mốc sau
   học khớp 18/18 · nạp 18/18 · `training_history` 12 dòng OK · tệp kết quả mới `so_loi` 0. **11/11.**
4. **VR2** giết `_retrain_all.py` khi đang mở `xgboost_MT.joblib` để ghi trong vùng: kiểm **7/12**, 5 model không đạt đúng tên. **Không thay bộ.** Bộ
   đang phục vụ giữ bản VR1, có cảnh báo WARNING. **11/11.**
5. **VR3** giết cả bộ học lại lẫn tiến trình con khi đang lưu LSTM MB: mã −9. Bộ đang phục vụ giữ bản VR1, không tệp tạm. `--phuc-hoi` đánh dấu vùng
   BO_DO và không trả model nào, vì chưa có gì bị thay. **13/13.**
6. **VR4** chết sau 6/18 lần đổi tên:
   - Bộ đang phục vụ lẫn 6 tệp mới, còn 12 tệp tạm. Kiểm vân tay báo `LECH 6` + **thay bộ dở dang**.
   - `--phuc-hoi` trả đúng 6 tệp, xoá tệp tạm, chụp mốc `post_phuc_hoi`, cảnh báo CRITICAL. **12/12.**
7. **VR5** có một tệp đang phục vụ bị thay tay lúc học: `XUNG_DOT`, không thay. **8/8.**
8. **VR6** có một tệp trong vùng hỏng sau khi kiểm: pha chép bắt băm lệch ⇒ `HUY_CHEP`, không thay. **6/6.**
9. **VRL** thiếu torch: LSTM ba miền **FAILED**, kiểm 9/12, không thay. **7/7.**
10. **VR7** gỡ về tay sau một lần thay thành công: 28 tệp, 0 lệch băm, về đúng nguyên trạng. **4/4.**
11. Trạng thái đang phục vụ trên máy chủ, đo trước và sau: băm 18 tệp model `aa56fe90d3a22b64` · băm danh sách mốc `3641050f867d8d88` · 6 mốc · PID
    `4045961`. **Cả bốn không đổi.**
12. Bảy chỗ chưa thử hay còn rủi ro (hồ sơ mục 6):
    - khe đổi tên trước lượt 05:00;
    - mất điện thật, đĩa đầy thật;
    - chưa thử gọi qua lịch;
    - đĩa ~1,2 GB mỗi vùng;
    - thêm ~51 giây mỗi lượt;
    - nhãn vùng chậm dọn một lượt;
    - phép kiểm không xét AUC.

**D2 (hồ sơ `chi_thi_1612/TRUY_NGUYEN_D2_20261216.md`):**

13. `scheduler.py:6804-6812`: bước kiểm báo hỏng ⇒ ghi «ABORTING 04:00 batch» rồi `return`, tức huỷ cả lượt ML của cả 3 miền.
    `_preflight_check_model_artifacts` (`:6972`) chỉ xem 18 tệp «có và khác rỗng». Cùng bước kiểm lúc khởi động (`:8387`) chỉ ghi log.
14. Nguồn gốc: commit `08a69be` ngày 14/04/2026 («V17.18.2»), không gắn mã quyết định nào.
15. Sổ quyết định 124 mục: không mục nào nhắc bước kiểm trước lượt ML hay chọn «huỷ cả lượt». QD-086 C10 (thay QD-049, thay NOTION-D-14) quyết /du-doan
    ra số DEGRADED khi còn ≥ 1 model. Vế «cấm SHADOW bù» của D-14 vẫn là tinh thần chung.
16. Đối chiếu: hai tầng khác nhau, không mâu thuẫn về chữ (lượt ML bị huỷ thì /du-doan vẫn ra số DEGRADED từ phiếu AI). Nhưng có **lệch về tinh thần**:
    huỷ cả ba miền vì một tệp của một miền là bỏ cả những model còn lành.

**G5 (hồ sơ `chi_thi_1612/G5_TRUY_NGUYEN_20261216.md`):**

17. Có hai câu nằm trong bản dump prompt thật 14/12 (V11360 khớp băm trace production 60/60):
    - Dòng 47 cả ba miền: «Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8».
    - `gpt_analyzer.py:912-916`: `_GIAI_THUAN['KHAC']` có G5.
18. `gpt_analyzer.py:2561` có chú thích «P2-H1: Owner SSOT includes G5 for MN/MT», trong khi chú thích đầu khối ngay trên (`:2537-2539`) không có G5.
19. `.Antigravityrules.md:1242` (30/03) ghi MN/MT gồm G5, «Source: Owner directive». Khoá kiến thức Notion 07/08 lại ghi «G3–G6 không soi làm đích».
    Không chỗ nào có nguyên văn lời anh. V11297 / V11299 đã ghi «P2-H1 (G5): chưa xác minh nguồn».

**Rà prompt (hồ sơ `chi_thi_1612/RA_SOAT_PROMPT_THEO_MUC_20261216.md`):**

20. Nguồn còn hiệu lực: QD-067 · NOTION-D-28 · QD-037 · QD-094 (BỎ / GIỮ / THÊM) · QD-101 · QD-085 G1. **Không có lời anh** cho:
    - chữ «CHỐT HẠ» trong câu quyết định;
    - thang Strength 5 tiêu chí;
    - ví dụ 64 / 46;
    - nhãn «theo thứ»;
    - tập giải nguồn.
21. Mã đang giữ **thiếu** một điều anh GIỮ: `last_results[:3]` chỉ in 3 đài của «kết quả ngày trước» (B-05). Mã cũng chưa in vế THÊM «giải nguồn»
    (B-01) của khối ĐIỀU KIỆN.
22. Chỗ máy đọc:
    - `confidence` chỉ đọc ở `gpt_analyzer.py:1426/1652/1816/6781`;
    - nhãn `decision`: `scheduler.py:4874` → `prediction_guard.py` → `main.py:10060` (×1,5 khi `CHOT_HA`);
    - thêm khoá vào `analysis_text` không làm hỏng chỗ đọc JSON nào (ví dụ `main.py:7544`).
23. Phép soát chữ trích (`kiem_ra_soat_prompt_1612.py`): mọi câu trích khớp bản dump, `sai 0`.

**Bảng trạng thái (`chi_thi_1612/BANG_TRANG_THAI_WEBAPP_NGAN_20261216.md`):**

24. Trang Notion «00 · CURRENT CONTROL» (đọc chỉ đọc) còn dừng đối chiếu webapp ở V11331. Bảng mới 14 dòng: FU-539 · FU-496 · FU-501 · FU-493 D7 ·
    D3+D4 · vùng riêng · hai lỗi bộ học lại · D2 · MB_WATCHDOG · prompt · G5 · FU-183 · HM-08 · hạ tầng.

## 4. Hướng xử lý và vì sao chọn

- **Thử trên bản chép trên máy chủ, không thử trên máy dev.** Bộ học lại đọc DB, thư viện và đường dẫn của máy chủ. Thử ở máy dev không nói được gì về
  thời gian hay bộ nhớ thật. Bản chép có lớp chặn ghi ra ngoài và trần tài nguyên. Đo trạng thái đang phục vụ trước và sau để chứng minh không đụng.
- **Học vào vùng riêng thay vì chỉ D3 / D4.** D3 / D4 chỉ chụp mốc và báo; học hỏng thì thư mục đang phục vụ vẫn thành bộ trộn (V11376 H2 / H3b). Chỉ
  thị (1) đòi «kiểm xong mới thay nguyên bộ». Vùng riêng làm đúng điều đó, nên là bản duy nhất giữ thư mục đang phục vụ không đổi ở các kiểu hỏng đã
  thử.
- **Sửa thêm hai lỗi ngay trong bản thử** (đếm lỗi sai, LSTM rỗng vẫn OK): cả hai đều nằm trên đường kiểm từng model, để nguyên thì phép kiểm sai. Cả
  hai đổi hành vi bộ học lại ⇒ đi cùng gói, cần mã QD khi cài.
- **D2, G5, prompt: chỉ truy nguyên và trình.** Chỉ thị nói rõ «không tự đổi chính sách» · «không quy cho Owner» · «phần đổi hành vi trình riêng». Bỏ
  G5, đổi chữ «CHỐT HẠ», sửa ví dụ hay thêm dữ kiện đều có thể đổi câu trả lời của model ⇒ cần mã QD (QD-101).
- **Chỉ thị (6): không có gì để cài.** Soát từng mục còn treo:
  - hai lỗi bộ học lại và MB_WATCHDOG: đổi hành vi;
  - sửa chú thích G5 trong `gpt_analyzer.py` không đổi số, nhưng tệp đó đang phục vụ. Sửa trong kho mà không cài thì băm kho lệch băm máy chủ; cài thì
    phải có phiếu và khởi động lại chỉ vì một chú thích. Em ghi vào phương án «G5-giữ» để làm cùng lần anh quyết.
- **Không gọi AI.** Không phép nào ở bản này cần một lượt AI thật (QD-085 G1).

## 5. Đã làm gì

1. Ghi **QD-105** vào sổ quyết định (`so_qd105.py`) và chép nguyên văn bài TanPhatAI (`BAI_TANPHATAI_1612_NGUYEN_VAN.md`). Thêm một dòng vào sổ tương
   tác owner.
2. Dựng bản thử bộ học lại + bộ kiểm vân tay trong `chi_thi_1512/hoc_lai/vung_rieng/staging/` cùng bộ chạy, lớp chặn `sitecustomize_vung_rieng.py` và
   bộ ca. Bộ ca tự mở kết nối tới máy chủ nên chỉ ở kho riêng.
3. Chạy bộ ca trên bản chép máy chủ → `dien_tap_vung_rieng_out.txt` · `ket_qua_vung_rieng.json`: **«KET_QUA: 72/72 phép ĐẠT · đang phục vụ không
   đổi=True»**. Xoá bản chép (`--don`, `DA_XOA`).
4. Viết hồ sơ học vào vùng riêng: các bước · cô lập · 9 ca · so với V11376 · 7 rủi ro · câu VR-a … VR-d · phiếu cài nháp 6 mục.
5. Viết hồ sơ D2 và G5, mỗi hồ sơ tách đủ ba lớp nguồn.
6. Viết hồ sơ rà prompt theo nhóm kèm phép soát chữ trích.
7. Viết bảng trạng thái webapp ngắn cho TanPhatAI; dòng học vào vùng riêng ghi 72/72.
8. Hỏi phiên Hermes xin số, nhận «ok V11379» rồi mới tạo tệp mang số.
9. Ghi tài liệu bằng `chi_thi_1612/ghi_tai_lieu_v11379.py`:
   - CHANGELOG · SSOT · STATE · HISTORY;
   - khối cập nhật FU-493 (vẫn `OWNER_DECISION_NEEDED`, hạn 19/12);
   - dòng cập nhật bảng việc mở;
   - một dòng sổ tương tác.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| bộ ca học vào vùng riêng | `KET_QUA: 72/72 phép ĐẠT` · `PHUC_VU_KHONG_DOI=True` · lớp chặn `CHAN` 0 |
| soát chữ trích prompt | `KIEM_RA_SOAT_PROMPT=DAT · sai 0` |
| soát đầu ra trước khi đăng | `dien_tap_vung_rieng_out.txt` · `ket_qua_vung_rieng.json`: 0 địa chỉ máy, 0 đường dẫn máy chủ, 0 tên người dùng máy chủ |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11379_20261216.md` sau khi chạy |

## 7. Vướng vấp

- **Bộ ca chỉ in khi xong.** Nhật ký rỗng suốt 20 phút chạy. Đây là thiết kế của bộ ca, không phải treo; kết quả đầy đủ có khi bộ ca trả về.
- **Lỗi ghi an toàn trên Windows.** `os.fsync` cần mở tệp ở chế độ đọc-ghi; đã sửa `_fsync_tep` trước khi chạy thật.
- **Phạm vi giết ở VR2.** Mẫu giết theo tên tệp `xgboost_MT.joblib` khớp cả lúc bộ học lại **chép** model vào vùng riêng, nên có thể giết nhầm bộ học
  lại thay vì tiến trình học. Đã giới hạn chỉ giết trong tiến trình `_retrain_all.py` (`sitecustomize_vung_rieng.py:29-30`). Kết quả 72/72 là của bản
  đã sửa.
- **`torch.save` không qua sự kiện mở tệp của Python.** Lớp chặn không thấy được chỗ LSTM ghi tệp. Chứng cứ cho LSTM là băm 18 tệp đang phục vụ không
  đổi.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ: bản chép đã xoá (`DA_XOA`), trạng thái đang phục vụ đo trước / sau không đổi. Ở máy dev, bản này thêm tệp hồ sơ, bản
thử, đầu ra và ghi khối / dòng vào tài liệu và sổ ⇒ `git revert` commit bản này. QD-105 là lời anh nên **không** gỡ khỏi sổ. Ở kho công khai: `git
revert` commit công khai tương ứng.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-493: «D3 có · D4 có» (hoặc «D3 không») | **anh** — cần mã QD | trước Chủ Nhật 20/12 02:00 |
| FU-493: «VR-a có · VR-b cả bộ · VR-c chưa · VR-d có» (hoặc «vùng riêng để sau») | **anh** — cần mã QD | không hạn cứng; nếu muốn chạy ở lượt 20/12 thì trước 20/12 02:00 |
| FU-493: sửa đếm lỗi bộ học lại · LSTM rỗng ghi FAILED (đi cùng gói vùng riêng) · MB_WATCHDOG | **anh** — cần mã QD | — |
| D2: «D2 a» / «D2 b» | **anh** | — |
| G5: «G5 giữ» / «G5 bỏ» | **anh** | — |
| prompt: «đợt 0 W1 · đợt 1 T2 · #15 B · N-i · A-2 gộp · L3 · đối chứng 360» hoặc «giữ nguyên» | **anh** — mỗi đợt một mã QD | — |
| FU-539 chỉ thị (3): nhiều tiến trình · chạy tay · lỗi giữa lúc ghi · so khoá mức DB | agent — **V11380**, đang chạy trên máy dev | 16/12 |
| FU-539 K1–K3 · E2 | **anh** | E2 trước 04/02/2027 |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| bảng trạng thái lên trang «00 · CURRENT CONTROL» | TanPhatAI | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp dùm anh» (16/12 11:29:46) + bài TanPhatAI dán nguyên khối, 6 chỉ thị (QD-105) | `chi_thi_1612/BAI_TANPHATAI_1612_NGUYEN_VAN.md` · `docs/OWNER_DECISION_LEDGER.json` QD-105 |
| `CODE_DID` | bộ ca vùng riêng 72/72, đang phục vụ không đổi · `scheduler.py:6804-6812` huỷ cả lượt ML khi một tệp thiếu / 0 byte · `gpt_analyzer.py:912-916` có G5 cho MN/MT · dump 14/12 dòng 47 có G5 | `vung_rieng/dien_tap_vung_rieng_out.txt` · `ket_qua_vung_rieng.json` · `chi_thi_1512/prompt/prompt_day_du_M?_20261214.txt` |
| `DOC_SAID` | bản trình V11359 «hỏng thì dừng hẳn (cố ý an toàn)» · `gpt_analyzer.py:2561` «Owner SSOT includes G5» · `.Antigravityrules.md:1242` «Owner directive» · Notion khoá kiến thức 07/08 «G3–G6 không soi làm đích» | `hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` · tệp mã / quy tắc nêu trên |

**Lệch phải báo:**

1. `DOC_SAID` ≠ `OWNER_SAID` (D2): chữ «cố ý» trong bản trình V11359 đọc như ý anh, nhưng không có lời anh nào chọn «huỷ cả lượt». Đã đính chính tại hồ
   sơ D2.
2. `DOC_SAID` ≠ `DOC_SAID` (G5): luật 30/03 có G5, khoá kiến thức 07/08 không có G5 làm đích. Cả hai tự nhận là ý anh, không cái nào có nguyên văn.
3. `DOC_SAID` ≠ `CODE_DID` trong cùng `gpt_analyzer.py`: chú thích đầu khối V2.5b không có G5, dòng P2-H1 có G5.

Lệch 2 và 3 để nguyên cho tới khi anh trả lời «G5 giữ / bỏ», vì sửa chú thích trong tệp đang phục vụ thì phải cài (mục 4).

TanPhatAI cần làm: (1) thay phần «đối chiếu webapp» đầu trang «00 · CURRENT CONTROL» bằng `chi_thi_1612/BANG_TRANG_THAI_WEBAPP_NGAN_20261216.md`,
chuyển bảng cũ (tới V11331) xuống phần lịch sử; (2) ghi «học vào vùng riêng — chỉ thử trên bản chép, 72/72 phép đạt, CHƯA CÀI»; không ghi là đã cài
hay đã tự phục hồi trên máy chủ; (3) ghi D2 **chưa có quyết định** (QD-086 C10 chỉ quyết tầng kết quả /du-doan); (4) ghi «G5 đang được gửi (MN/MT);
nguồn lời owner chưa truy được; chờ owner giữ / bỏ»; prompt không đổi gì từ QD-094 tới nay; (5) theo dõi các câu trả lời ở mục 9; FU-539 chỉ thị (3) ở
V11380. Không có code đi trước tài liệu trong bản này.
