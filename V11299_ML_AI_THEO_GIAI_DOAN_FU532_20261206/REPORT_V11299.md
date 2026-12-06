# V11299 — ML/AI theo giai đoạn: giai đoạn «mạnh» có thật không, phương pháp khác gì · đổi model AI có hay hơn không · FU-532 đề xuất · đính chính (06/12/2026)

> Phiên: 06/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (đo trên DB máy chủ chỉ đọc, script commit kèm) · FU-532 **đề xuất chờ ảnh
> duyệt, CHƯA CÀI** · không đổi mã chạy, không gọi AI, không học lại model. Đo là đo — không chọn model để trúng hơn (QD-085 G1).

## 1. Tóm tắt

Bản đầy đủ: `evidence/PHAN_TICH_ML_AI_GIAI_DOAN.md` (+ 4 hình). Trích DB máy chủ 06/12 21:50:22 (ML, kết quả) · 22:01:09 (AI).

- **MB — không có giai đoạn ML «mạnh thật».** 30 ngày tốt nhất 25/09 → 24/10: số #1 của 4 ML trúng **35,0% vs nền 23,8%** (+11,2 điểm); chọn số ngẫu nhiên vẫn
  gặp cửa sổ đẹp bằng/hơn **27%** số lần; 30 ngày ngay sau, **cùng phương pháp**, còn **14,2%** (−9,5). Phương pháp lúc mạnh và bây giờ gần như y hệt (chạy ~17:30
  sau MT · MT(D) ở 1/28 đặc trưng · học lại tuần 300 ngày · LSTM chép đuôi giải ĐB MT). 30 ngày gần nhất **15,0% vs 23,9%** (−8,9, z −2,03).
- **«MB ML yếu» nhìn rõ hơn vì nền MB thấp:** 1 đài 27 giải ⇒ một số trúng ~24%; MN 3–4 đài ~43%; MT ~35%. Theo kỳ: MB ML −2,3 (bộ học cũ) · −1,1 (bộ học mới).
- **MT — giai đoạn mạnh nhất trùng một phương pháp khác:** 06/03 → 03/06 (90 ngày) **45,1% vs 34,9%** (+10,1); kỳ 01/03 → 01/07 ML chạy **~16:40 SAU kết quả MN**
  (+6,6, z +2,54, tiền +172,2 tr); từ 02/07 chạy 5:00 sáng (−8,5 rồi −0,3). Không chứng minh được do phương pháp: nguồn 7 năm MN ⇒ MT cùng ngày −0,41% (đã loại
  trừ, V11212 T8); MB dùng đúng kiểu này 9 tháng không mạnh; tháng 6 vẫn sau-MN mà −1,3; phần mạnh là 3 model cây (chỉ 1/28 đặc trưng cùng ngày); **p gộp 3 miền ×
  3 cửa sổ = 0,092**.
- **MN:** không giai đoạn mạnh vượt may rủi; tháng 5 kém bất thường (−16,6; p toàn chuỗi 0,036) trùng 3 tuần học lại hỏng.
- **AI — model mạnh hơn KHÔNG trúng hơn:** 42 model từng chạy, 30 model ≥ 60 miền-ngày (gồm claude-opus-5-fast · gpt-5.6-sol-pro · gemini-3.6-flash · gemini-3.1-pro …):
  1/30 lệch (qwen3-coder, phía kém) — đúng cỡ may rủi. Cặp cùng ngày: claude-opus-5-fast − claude-opus-4-6 **−5,3** (133, z −1,04) · gpt-5.6-sol-pro − gpt-oss-120b
  +7,7 (117, z +1,35) · gemini-3.6-flash − gemini-2.5-flash −0,9 (112). claude-opus-4-6 cả đời **+1,9** — tốt nhất đội hiện tại; 11–12 tụt (12: 18 lượt) — chưa được
  phép kết luận. Sonnet 5.5 · Haiku 5.5 · Opus 5.5 chưa từng chạy trong hệ ⇒ không có số.
- **Prompt theo đời:** 12 đời (02 → 12) — không đời nào khác ngẫu nhiên (|z| lớn nhất 1,60, ngưỡng 2,87); PB-22.0 thuần ngữ cảnh (từ 04/12) mới 9 miền-ngày.
- **«Tư duy / ngữ cảnh / tính toán» mạnh hơn** giúp việc có đáp án (đọc đúng, tính đúng, đúng định dạng); số xổ không có quy luật để suy luận (V11212) ⇒ không thành
  trúng — khớp số đo. Strength model tự chấm không báo trước ngày trúng ở model nào.
- **Phát hiện phương pháp:** LSTM MB = **chép đuôi giải ĐB MT cùng ngày** (cả 2 số, 26–30/30 ngày mỗi tháng từ 04/2026); model không bao giờ học 20% dữ liệu mới nhất;
  trước 02/12 đặc trưng lúc dự đoán lệch lúc học (V11222 đã sửa).
- **FU-532 (/choi ✗ trước khi có kết quả):** gốc ở panel «Lịch sử /choi» — dấu vẽ `hit ? ✓ : ✗` không xét đã xổ chưa. Đề xuất đổi **3 dòng hiển thị**: ngày chưa xổ ⇒
  «⏳ CHỜ KẾT QUẢ», số «⏳», Nháy/Đài «—». Kiểm hai chiều trên dữ liệu thật đã lưu: bản đang chạy tái hiện lỗi 2 chỗ · bản đề xuất 0 lỗi · lỗi API vẫn báo đúng.
  Kết quả về dở dang (thiếu đài) có thể làm ✗ sớm — 128 ngày gần nhất **0 lần** xảy ra. **[ĐÍNH CHÍNH V11300: đúng chữ là «chưa thấy dấu vết» — bằng chứng là lượt cào chính chỉ ghi khi đủ đài (307 lần) + các đài ghi cùng giây; «RESCRAPE 0» không chứng minh gì vì đường đó đóng băng]** **Chờ anh duyệt ảnh, chưa cài.**
- **4 bảng khoá — đính chính phạm vi (TanPhatAI chỉ ra):** bộ cài /choi v2 chỉ so số dòng + id lớn nhất. Bổ sung so **NỘI DUNG** từng dòng có trước cài (ảnh chụp
  18:40:21 ↔ máy chủ): predictions 17.883 · final_bundles 846 · lottery_results 16.029 · model_daily_eval 17.736 khoá — **mất 0 · đổi 0**; thử chặn 2 sửa giả ⇒ báo.
- **P2-H1 («Owner SSOT có G5»):** chú thích vào git ở `b43ebc9` (16/03); gốc là trang Notion «18_CODE_VS_OWNER_ALIGNMENT» do agent viết ~15/03 (*«owner wants
  [ĐB,G8,G7,G5,G1,G2]»*) — không có nguyên văn lời anh; trang học thuyết «Hệ Thống Quy Luật Cross-Region» ghi MT-set 5 góc **G8/G7/G2/G1/ĐB** (không G5) **[ĐÍNH CHÍNH V11300 — câu này NÓI QUÁ: trong trang đó tập 5 góc G8/G7/G2/G1/ĐB là tập dùng cho phép ĐỐI CHIẾU liên miền cùng ngày (match_check), không phải tập giải nguồn dự đoán; cùng trang có luật dự đoán MN-02 dùng **G5 đài Đắk Lắk** → MN D+1; trang do «TanPhatERP Team» soạn 12/02/2026, không phải nguyên văn owner. Kết luận giữ nguyên: chưa có nguyên văn owner yêu cầu G5 trong tập giải nguồn chung MN/MT ⇒ chưa xác minh nguồn]** ⇒ **chưa xác
  minh nguồn**, không quy cho anh.
- **Đính chính của em:** V11296 «model MB đọc toàn bộ giải MN+MT ngày D» — **sai**, MB chỉ đọc **MT** (`meta_data_collector.py:133-137`); chèn tại chỗ (kho riêng +
  công khai); Q2 thu lại còn MT(D).

## 2. Owner yêu cầu gì (nguyên văn + giờ)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~21:40 | *"Xem tiếp các phân tích đánh giá và đề xuất đi em, đồng thời hôm nay và hôm qua , sau 1 loạt final dọn dẹp, chắc lọc , tổ hợp cơ bản  anh thấy các model ML của MN và MT ổn , còn mode AI thì tệ cả 3 miền, riêng MB thì ML yếu thế không biệt, em thử kiểm thử giai đoạn nào ML của MB mạnh , và so sánh gia đoạn đó với giai đoạn hiện tại có khác gì về phương pháp không em? đồng thời cũng thử so sánh cho cả MN và MT luôn nha em."* | YÊU_CẦU · CHIA_SẺ |
| 06/12 ~21:40 | kèm HAI bài dán của TanPhatAI (đọc V11297 · V11298): 5 chỉ thị — /choi đã cài chờ nghiệm thu, đính chính phạm vi kiểm 4 bảng · ảnh riêng FU-532 + ma trận trạng thái · Q12 từng mục + truy P2-H1 · Q7 đo tiếp · Q3/Q2/Q10/Q11 trình lựa chọn, không tự cài; bài 2 ghi «anh đã xem và duyệt phần còn lại của ảnh và /choi, ngoại trừ lỗi dấu ✗ trước verify» (lời TanPhatAI ghi, không phải nguyên văn anh) và «anh chưa cần quyết các Q ngay» | căn cứ |
| 06/12 ~22:05 | *"model Ai cũng thế , trước giai đoạn nào dùng prompt gì kết quả dự đoán ra sao, giai đoạn hiện tại sử dụng prompt gì kết quả ra sao so sánh thử xem, model Ai nên đổi thì hay hơn hiện tại nó đang tuột dốc claude 4.6 tệ nhỉ chắc đổi lên sonet 5 / sonet 5.5 hoặc haiku 5.5 thì hay hơn gpt cũng thế , hoặc gemini cũng thế . xem sức mạnh tư duy ngữ cảnh tổng hợp số liệu tính toán có khá hơn không em? kết hợp vào kiểm tra báo cáo xử lý chung 1 lần này luôn đi em."* | YÊU_CẦU · HỎI |

## 3. Đào bới / phát hiện

| việc | kết quả |
|---|---|
| lược đồ + kiểu lượt theo tháng (`do_luoc_do.py` · `do_kieu_luot.py`) | MB ML từ 04 chạy `rerun_post_mt`; MT `rerun_post_mn` 04 → 01/07; dự đoán từ 29/01 |
| giờ tạo dòng ML theo tháng (`trich_du_lieu.py`) | MT 16h tới 01/07 → 04–05h từ 02/07; MB luôn 17h; MN 04–05h |
| quy ước giờ dòng tháng 2 không offset (`do_gio_thang2.py`) | là giờ VN (kết quả MN 16:40 · MT 17:39 · MB 18:40); nhiều dòng chạy bù sau giờ xổ — lọc hạn chốt loại hết |
| ML theo tháng · cửa sổ mạnh/yếu nhất · 4.000 lần mô phỏng (`phan_tich_giai_doan.py`) | mục 1 · `phan_tich_giai_doan_out.txt` |
| theo kỳ phương pháp · p gộp 9 ô · chạy như thật · giải phẫu tiền (`do_theo_ky_phuong_phap.py`) | mục 1 · `do_theo_ky_phuong_phap_out.txt` |
| lịch sử học lại 447 dòng + tuổi tệp model (`trich_hoc_lai.py`) | học lại hỏng 17/05 · 24/05 · 31/05 · 14/06 · 21/06 · 28/06 · 12/07; AUC cây MB 0,47–0,51 · MT 0,53–0,56 mọi tháng |
| LSTM chép đuôi ĐB miền trước (`do_lstm_vong_db.py`) | MB ↔ ĐB MT 26–30/30 ngày mỗi tháng từ 04; MT ↔ ĐB MN 04–06 |
| 42 model AI (chính thức + bóng) · so cặp · độ tin · hợp đồng (`trich_du_lieu_ai.py` · `phan_tich_ai.py`) | mục 1 · `phan_tich_ai_out.txt` |
| AI theo 12 đời prompt (`do_ai_theo_doi_prompt.py`) | mục 1 · `do_ai_theo_doi_prompt_out.txt` |
| dòng thời gian phương pháp ML · prompt (2 lượt đọc mã/CHANGELOG/trace, tác nhân phụ chỉ đọc; em kiểm lại tận mã các điểm dùng kết luận) | `DONG_THOI_GIAN_PHUONG_PHAP_ML.md` · `DONG_THOI_GIAN_PROMPT.md` |
| FU-532: mọi chỗ /choi vẽ ✓/✗ + kết quả về dở dang (`do_ket_qua_do_dang.py` · `de_xuat_fu532.py`) | chỉ panel lịch sử sai; dở dang 0 lần / 128 ngày **[ĐÍNH CHÍNH V11300: đúng chữ là «chưa thấy dấu vết» — bằng chứng là lượt cào chính chỉ ghi khi đủ đài (307 lần) + các đài ghi cùng giây; «RESCRAPE 0» không chứng minh gì vì đường đó đóng băng]** |
| 4 bảng nội dung (`choi/kiem_noi_dung_4_bang.py` + `--thu-chan`) | mất 0 · đổi 0; thử chặn bắt cả 2 sửa giả |
| P2-H1 (`git log -S` · Notion chỉ đọc) | mục 1 |
| tài liệu lệch mã (§62) | `CHANGELOG` V11150 dòng 5423-5424 «production không truyền include_same_day_cross» ≠ mã `scheduler.py:6320-6333` (truyền `True`); `docs/CURRENT_TRUTH_SSOT.md:6185` «với MN+MT cùng ngày» ≠ mã (MB chỉ MT) |

## 4. Hướng xử lý và vì sao chọn

- Đo trên DB máy chủ (không bản chép); nền đúng từng ngày; gộp model tính số trùng; cửa sổ chọn sau khi thấy dữ liệu luôn kèm phân bố «đẹp nhất khi không biết gì»
  + phần ngoài cửa sổ (PRJ-SELECTION-WINDOW-001 · RM-18 · RM-21); bác «may» kèm tiền, chạy như thật, ngoài mẫu, biểu đồ.
- So model AI bằng chính các model hệ đã chạy (chính thức + bóng) và **so cặp cùng ngày** — không gọi model mới (không có quyền, không cần để trả lời).
- FU-532: chỉ đổi hiển thị, dựng ảnh trước/sau bằng dữ liệu thật; không cài khi chưa có ảnh duyệt (QD-086 C4).
- Đính chính tại chỗ hai kho (PRJ-RETRACTION-001), không im lặng sửa ở bản mới.

## 5. Đã làm gì

Thư mục `docs/phien_20261206/ml_giai_doan/` (12 script đo + đầu ra + 4 hình + 3 tài liệu), `docs/phien_20261206/fu532/` (đề xuất + ảnh + phép kiểm),
`choi/kiem_noi_dung_4_bang.py`, `v11299/dinh_chinh_v11299.py --ghi` (11 chỗ: REPORT_V11296 ×3 · KE_HOACH_Q2 · REPORT_V11298 · CHANGELOG V11298 — kho riêng + công khai).
Không đổi mã chạy, không cài, không học lại.

## 6. Cổng kiểm

`PHAN_TICH_GIAI_DOAN=XONG` · `DO_THEO_KY=XONG` · `PHAN_TICH_AI=XONG` · `DO_AI_THEO_DOI_PROMPT=XONG` · `FU532_DE_XUAT=DAT` (hai chiều) · `NOI_DUNG_4_BANG=DAT` + thử chặn
`CAN_XEM` · `DINH_CHINH_V11299=DA_GHI` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Ảnh FU-532 lần 1–2 cắt theo toạ độ đo ở cửa sổ khác cỡ ⇒ lệch panel; sửa: trang tự đưa panel lên đầu rồi chụp.
- Sửa tệp Python bằng heredoc làm hỏng `\n` (đúng bẫy đã ghi nhớ) — làm lại bằng công cụ sửa tệp.
- Câu «MB đọc MN+MT» của chính em ở V11296 — sai, đã đính chính.

## 8. Gỡ về

Chỉ tài liệu + script đo ⇒ `git revert`. Đính chính tại chỗ là chèn thêm (tệp chỉ dài ra), gỡ bằng `git revert`.

## 9. Theo dõi tiếp

- FU-533 · ML/AI theo giai đoạn — lựa chọn B (đổi model AI vì chất lượng câu trả lời, chạy bóng có đo, cần QD) · C (bỏ luật chép đuôi ĐB của LSTM = Q1 · học thêm
  20% dữ liệu mới nhất, cần QD) — chờ anh; đọc lại AI dưới PB-22.0 khi đủ ~60 miền-ngày (hạn 24/12).
- FU-532 · /choi lịch sử ✗ trước khi có kết quả — đề xuất + ảnh **chờ anh duyệt**; cài theo phiếu 6 mục, kiểm 4 bảng bằng nội dung.
- FU-526 · /choi v2 — TanPhatAI ghi anh đã duyệt phần còn lại trừ lỗi ✗ trước verify (FU-532) ⇒ chờ anh xác nhận một câu để đóng; kiểm sống sau lượt xổ 07/12.
- FU-528 (nhãn khuyến nghị đổi sau giờ xổ) — kiểm riêng, chưa động tới đêm nay.
- FU-524 · Q7 — đo lại sáng 07–10/12 (mô phỏng khác lượt thật; vài ngày không kết luận).
- Q3 · Q2 (thu lại MT(D)) · Q10 · Q11 · Q12 (gồm G5 «chưa xác minh nguồn») — anh chưa cần quyết ngay (lời TanPhatAI ghi); lựa chọn + ảnh hưởng + gỡ về ở hồ sơ V11295–V11297.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~21:40 hỏi giai đoạn ML MB mạnh + so phương pháp 3 miền · ~22:05 AI theo prompt, đổi model | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | MB chỉ đọc MT(D) (`meta_data_collector.py:133-137` · `scheduler.py:6320-6333`); LSTM +0,05 đuôi ĐB miền trước (`lstm_predict.py:188-203`); học 80% cũ nhất (`ml_models.py:164-166`); panel lịch sử /choi vẽ ✗ không xét `drawn` | mã + `do_lstm_vong_db_out.txt` + `de_xuat_fu532_out.txt` |
| `DOC_SAID` | V11296 «MB đọc MN+MT ngày D» · CHANGELOG V11150 «production không truyền include_same_day_cross» · SSOT:6185 «MN+MT cùng ngày» · Notion «owner wants … G5» | các tệp đó |

**Lệch:** `DOC_SAID` ≠ `CODE_DID` ở ba chỗ trên — V11296 (của em) đã đính chính tại chỗ; CHANGELOG V11150 và SSOT:6185 ghi lại ở đây để TanPhatAI cập nhật sổ; G5
`DOC_SAID` (Notion, agent viết) ≠ học thuyết owner (5 góc) — chưa xác minh nguồn.

TanPhatAI cần làm: ghi đo ML/AI theo giai đoạn V11299 (không có giai đoạn ML mạnh thật; đổi model AI mạnh hơn không trúng hơn theo 42 model + 12 đời prompt — số ở mục 1) ; ghi FU-532 đề xuất + ảnh CHỜ anh duyệt (chưa cài) ; ghi đính chính: MB chỉ đọc MT ngày D (V11296 sai, Q2 thu lại MT(D)) và phạm vi «4 bảng» V11298 + kết quả so nội dung 0 đổi ; ghi P2-H1 = chưa xác minh nguồn (Notion 18_CODE_VS_OWNER_ALIGNMENT, agent viết) ; cập nhật hai dòng tài liệu cũ lệch mã (CHANGELOG V11150 · SSOT:6185) ; FU-526 chờ anh xác nhận nghiệm thu một câu ; không có mã đi trước tài liệu.
