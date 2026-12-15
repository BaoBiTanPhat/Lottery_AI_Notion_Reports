# Bảng từng câu TRƯỚC / SAU · loại · tác động · phép kiểm — prompt AI chính thức (15/12/2026)

> **Lưu ý anh chuyển** (chữ của bài phân tích anh dán, anh không tự gõ): *«lập bảng TỪNG CÂU trước/sau và tác động; xử lý nhãn không hợp lệ ở cả
> prompt lẫn bộ kiểm; TÁCH sửa mâu thuẫn khỏi thay đổi dữ kiện hoặc cách tính; chưa tự cài»* · *«sửa prompt dù gọi là sửa chữ vẫn có thể làm AI trả số
> khác»* · ví dụ đề xuất không có chữ kiểu «tín hiệu mạnh» · «ba kỳ gần nhất» và «cùng thứ» là hai thông tin khác nhau, giữ cả hai khi có dữ liệu, ghi nguồn và
> thời điểm, không gọi ba kỳ là cửa sổ đã chứng minh · tách điểm AI tự chấm với điểm sau điều chỉnh · không coi điểm cao là bằng chứng xác suất trúng cao ·
> không tự biến nhãn lạ thành nhãn hợp lệ.
>
> **Tài liệu chỉ đọc.** Không sửa prompt, không sửa mã, không cài, không gọi AI, không mở kết nối máy chủ. Mọi chữ «SAU» dưới đây là **đề xuất**; sửa mục
> nào cũng cần **mã QD mới** (FU-531 đã đóng theo hiện trạng ở lượt dọn QD-101 — xem `21_CAU_LECH_PROMPT_20261215.md` mục 1). Đọc kèm
> `PHAN_BIEN_21_CAU_THEO_NHOM_20261215.md` — bảng này chi tiết hoá các phương án P1 · P2 · P3 · T · N2 của bản đó tới từng câu.

## Tóm tắt

| bảng | là gì | số dòng | đợt đề xuất |
|---|---|---|---|
| **A-1** | chỉ sửa mâu thuẫn chữ, **không** chạm trường máy đọc (nhãn · số · strength) | 33 (31 sửa · 1 giữ nguyên M12 · 1 dự phòng #15-A) | đợt 1 |
| **A-2** | sửa chữ **chạm trường máy đọc**: nhãn `decision`, tiêu chí số phụ, ví dụ mẫu | 16 | đợt 2 |
| **B** | đổi dữ kiện đưa vào prompt | 6 (1 dòng em không khuyên) | đợt 3 |
| **C** | đổi cách tính / cách kiểm ở mã | 12 (3 dòng ở đợt 0 · 4 dòng thang Strength ở đợt 4 · 5 dòng chỉ nêu hoặc em không khuyên) | đợt 0 · đợt 4 |

Ba điều phải biết trước khi đọc bảng:
1. **Loại A vẫn có thể đổi số AI trả.** Model đọc toàn bộ prompt; đổi câu mục tiêu, câu tiêu chí số phụ hay ví dụ là đổi thứ model dựa vào để chọn số.
   Vì vậy loại A được tách đôi: **A-1** (mâu thuẫn chữ thuần) và **A-2** (chữ chạm nhãn / số phụ / ví dụ — đổi phiếu FINAL trực tiếp). Cột «tác động» ghi
   ba mức: **trực tiếp** (trường máy đọc đổi) · **gián tiếp mạnh** (câu mục tiêu, dữ kiện, ví dụ — có thể đổi số model chọn) · **gián tiếp yếu** (câu phụ,
   câu nhắc lại). Không dòng nào ghi «không ảnh hưởng».
2. **Chỗ hở lớn nhất về nhãn nằm ở mã, không ở prompt:** nhãn `chot_ha` viết thường **thoát guard** mà vẫn được **×1,5** — đã chạy thử trên mã thật (mục 2.2).
   Đây là lý do em đặt **đợt 0 (bộ kiểm nhãn)** trước mọi đợt sửa prompt.
   *Đo thêm 15/12 ~19:44 trên DB máy chủ (chỉ đọc, `do_nhan_hoa_thuong_1512_out.txt` — kho riêng): đếm NGUYÊN CHỮ, không viết hoa, 01/08 → 14/12, dòng chính thức. Nhãn thô AI trả: 0 ca viết thường / khoảng trắng / `verdict` không phải object trên 2.007 dòng đọc được (mọi model AI, kể cả model đã rời roster). Nhãn đã lưu: 0 ca lạ trên 5.313 dòng. ⇒ chỗ hở `chot_ha` ×1,5 và ca `verdict` dạng chuỗi **chưa từng xảy ra**; đợt 0 là chặn trước, không phải sửa một lỗi đã làm lệch phiếu. Ca `verdict` dạng chuỗi: mã bắt lỗi theo từng model (`scheduler.py` khối `except Exception` quanh `_process_ai_model_result`) ⇒ chỉ lượt của model đó mất số (dòng chẩn đoán `SYSTEM_EXCEPTION`), model khác không ảnh hưởng.*
3. Mọi phép đối chứng gọi AI thật cần **anh duyệt mã QD** (QD-085 G1). Ước tổng: **720 lượt** (mức tối thiểu) đến **1.440 lượt** (mức em khuyên) cho cả
   bốn đợt sửa prompt; đợt 0 không gọi AI (mục 3).

## 0. Nguồn và cách đọc

**Nguồn câu trích (RM-14 — chỉ từ ba bản dump này):** prompt thật gửi 3 model ngày 14/12/2026, dựng lại từ hàm đang phục vụ, băm khớp vết lượt chạy thật:

| tệp | số dòng | sha256 (16 ký tự đầu) |
|---|---|---|
| `prompt_day_du_MN_20261214.txt` | 337 | `2d69623c27e703c0` |
| `prompt_day_du_MT_20261214.txt` | 358 | `4ece39e983ff0c80` |
| `prompt_day_du_MB_20261214.txt` | 370 | `186958df884ab75b` |

- Phần **system** (dòng 1–121) **giống hệt** ở ba tệp (đã so bằng `diff`). Dòng 122 là `<<<USER>>>`, sau đó là phần user riêng từng miền.
- **Cách ghi vị trí:** `S51` = dòng 51 ở cả ba tệp. `MN232 · MT253 · MB264` = dòng của từng tệp. Trong ngoặc là số `U` của tệp 21 câu / tệp phản biện
  (`U` = dòng − 122), ví dụ `MN232 (U110)`.
- **Đã kiểm câu trích:** 73 câu TRƯỚC đối chiếu đúng dòng ở cả ba tệp, lệch 0 (script nháp `kiem_trich.py`, chạy 15/12).
- **«Dump mới»** trong cột phép kiểm = dựng prompt từ **mã mới** trên bản chép thư mục ứng dụng (biến thể của `fu525/dump_khop_bam.py`: chặn mạng, thay hàm
  gọi hãng), **cùng đầu vào 14/12** cho ba miền — **0 lượt AI**. Bản `dump_khop_bam.py` hiện tại luôn dựng từ mã **đang chạy**, nên cần một biến thể trỏ vào
  mã mới.
- **Ký hiệu phép kiểm:** `K0 'x'` = `grep -cF 'x'` trên dump mới ra **0** ở các miền ghi trong cột «miền» · `K1 'x'` = ra đúng **1** · `K=n 'x'` = ra đúng n ·
  **KD** = `diff` dump cũ ↔ dump mới cùng đầu vào chỉ khác **đúng** các dòng của đợt (không dòng nào khác đổi) · sau mỗi đợt chạy lại
  `kiem_payload_1512.py` (phép K13) và cổng `web/backend/_v11107_cong_prompt_mo_coi.py`.
- **Chỗ chữ nằm trong mã** (`web/backend/gpt_analyzer.py`): phần system `SYSTEM_PROMPT_THUAN` :688-808 (ba dòng ngưỡng S51–S53 còn được dựng lại từ trang
  Cài đặt qua `_ap_nguong_strength` :2014-2033) · bộ luật 14 mục `REASONING_RULEBOOK_THUAN` :810-899 (**một chuỗi tĩnh chung cho cả ba miền**) · kỷ luật hình
  thức `_KY_LUAT_HINH_THUC` :640 · gói ngữ cảnh `_goi_ngu_canh_thuan` :982-996 · khối ĐIỀU KIỆN `_khoi_dieu_kien_thuan` :951-979 · kết quả ngày trước
  :2941-2956 · lịch sử đài :3098-3152 · yêu cầu 1–6 :3186-3193.

---

## 1A. Bảng A-1 — chỉ sửa mâu thuẫn chữ, không chạm trường máy đọc

Các trường `confidence` · `action` · `main_reason` · `analysis.*` không đi vào phiếu FINAL và guard (đọc mã: `generate_final_bundle` main.py:9814 không đọc
confidence; `action` chỉ hiển thị — main.py:9069, gpt_analyzer.py:6778). Nhưng cả bảng này vẫn là chữ model đọc ⇒ vẫn có thể đổi số model chọn (cột tác động).

| # | miền | TRƯỚC — nguyên văn · dòng | SAU — nguyên văn hoặc «xoá hẳn» | LOẠI | TÁC ĐỘNG | PHÉP KIỂM |
|---|---|---|---|---|---|---|
| **4** · A1-01 | MN·MT·MB | MN264 · MT285 · MB297 (U142/163/175): `- HIGH: chỉ khi có ≥2 loại evidence độc lập trong dữ kiện (ví dụ hai miền nguồn khác nhau cùng một cấu trúc)` | `- CAO: chỉ khi lập luận có ≥ 2 dấu hiệu KHÔNG cùng gốc (mục 3. SUY LUẬN HỘI TỤ); nhiều nguồn cùng chỉ một số không tự đủ cho CAO (mục 6 phần phương pháp) — vẫn là giả thuyết` | A | gián tiếp yếu — một thang chữ CAO / TRUNG BÌNH / THẤP như mẫu JSON S116; bỏ ví dụ «hai miền nguồn» (đó vẫn là đếm nguồn, trái S40–S42). Có thể bớt chữ CAO model khai | `K0 '- HIGH:'` · `K1 '- CAO: chỉ khi lập luận'` |
| **4** · A1-02 | MN·MT·MB | MN265 · MT286 · MB298: `- MEDIUM: có evidence nhưng chưa đủ structural support` | `- TRUNG BÌNH: có dấu hiệu truy được về dữ kiện nhưng chưa đủ điều kiện CAO` | A | gián tiếp yếu | `K0 'MEDIUM'` (cùng A1-04) |
| **4** · A1-03 | MN·MT·MB | MN266 · MT287 · MB299: `- LOW: khi dữ kiện phân tán, không cụm rõ` | `- THẤP: khi dữ kiện phân tán, không cụm rõ` | A | gián tiếp yếu | `K0 'LOW:'` |
| **4 · 16** · A1-04 | MB | MB300 (U178): `- MB: KHÔNG BAO GIỜ bắt đầu từ HIGH. Max khởi điểm = MEDIUM.` | `- MB: KHÔNG BAO GIỜ bắt đầu từ CAO. Khởi điểm tối đa = TRUNG BÌNH.` | A | gián tiếp yếu | `K0 'HIGH'` cả ba miền · `K1 'bắt đầu từ CAO'` ở MB |
| **16** · A1-05 | MN·MT | MN267 · MT288 (U145/166): cùng câu `- MB: KHÔNG BAO GIỜ bắt đầu từ HIGH. Max khởi điểm = MEDIUM.` | **xoá hẳn** ở prompt MN và MT (luật riêng MB chỉ in ở prompt MB) | A | gián tiếp yếu — chữ thừa | `K0 '- MB: KHÔNG BAO GIỜ'` ở MN, MT |
| **4** · A1-06 | MN·MT·MB | MN304 · MT325 · MB337 (U182/203/215): `- Nếu evidence mạnh chỉ cho 1 số → confidence = CAO. KHÔNG bịa thêm số 2` | `- Nếu lập luận chỉ đủ cho 1 số → chỉ ghi 1 số, KHÔNG bịa thêm số 2; mức confidence theo mục 4` | A | gián tiếp yếu — bỏ câu ép CAO (ngược A1-01: CAO cần ≥ 2 dấu hiệu) | `K0 'confidence = CAO'` |
| **16 · T** · A1-07 | MB | MB367 (U245): `- Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.` | **T2 (em khuyên):** `- Trần confidence cho MB: tối đa TRUNG BÌNH. Không vượt.` · T1: giữ nguyên · T3: như T2 + `(mốc cũ 52% / 60% là số thành tích đã bỏ ở QD-094)` | A — **chạm điều anh GIỮ ở QD-094** («trần confidence») ⇒ anh chọn T1/T2/T3 | gián tiếp yếu — MB có 2/30 câu CAO (05→14/12); không câu nào ghi % ⇒ câu % không so được với đầu ra | T2: `K0 '52%'` · `K0 'no-token'` · `K1 'tối đa TRUNG BÌNH'` ở MB |
| **16** · A1-08 | MN·MT | MN334 · MT355 (U212/233): cùng câu trần MB như A1-07 | **xoá hẳn** ở prompt MN và MT | A | gián tiếp yếu | `K0 'Trần confidence cho MB'` ở MN, MT |
| thêm (+3) · A1-09 | MN·MT·MB | MN335 · MT356 · MB368: `  MB là vùng khó nhất — ra **ÍT mà CHẮC** hơn là rải nhiều.` | **xoá hẳn** — lời nhắc thận trọng MB đã có ở MB285 và MB308; chữ «CHẮC» ngược MN331 «KHÔNG dùng "chắc chắn"»; «khó nhất» là nhận định rút từ tỉ lệ thắng cũ (chú thích database.py:2468 «avg WR ~47%») | A | gián tiếp yếu | `K0 'ÍT mà CHẮC'` |
| **5** · A1-10 | MN·MT·MB | MN301 · MT322 · MB334 (U179/200/212): `MỤC TIÊU SỐ 1 = chọn 1 SỐ DUY NHẤT cho BẠCH THỦ có xác suất trúng lô CAO NHẤT.` | `MỤC TIÊU SỐ 1 = chọn 1 SỐ DUY NHẤT cho BẠCH THỦ — số mà lập luận của bạn truy được rõ nhất về dữ kiện (đài · giải · ngày). Mọi số có cùng nền b (khối ĐIỀU KIỆN); không số nào được coi là có xác suất trúng cao hơn.` | A | **gián tiếp mạnh** — câu mục tiêu, có thể đổi cách model chọn số chính (phản biện nhóm 6) | `K0 'xác suất trúng lô CAO NHẤT'` · `K1 'truy được rõ nhất về dữ kiện (đài'` |
| **6** · A1-11 | MN·MT·MB | MN229 · MT250 · MB261 (U107/128/139): `3. **FOCUS SÂU VÀO ĐÀI**: Phân tích pattern riêng của từng đài xổ hôm nay (Cà Mau, TP. HCM, Đồng Tháp)` (MT/MB: danh sách đài của miền) | `3. Xem dữ kiện riêng của từng đài xổ hôm nay (Cà Mau, TP. HCM, Đồng Tháp) — mọi «pattern» theo đài là giả thuyết, chưa kiểm chứng` (danh sách đài vẫn do mã điền) | A | gián tiếp yếu | `K0 'FOCUS SÂU'` · `K1 'theo đài là giả thuyết'` |
| **7** · A1-12 | MN·MT·MB | MN279 · MT300 · MB312: `- Thứ tự áp dụng khi các kỷ luật xung nhau (cao→thấp): Width > Diversity > Recency > Caution` | `- Thứ tự áp dụng khi các kỷ luật xung nhau (cao→thấp): Độ rộng (mục 2. KỶ LUẬT ĐỘ RỘNG) > Thận trọng (mục 6. XỬ LÝ BIẾN ĐỘNG / THẬN TRỌNG)` | A | gián tiếp yếu — hai kỷ luật không có định nghĩa ở đâu bị bỏ | `K0 'Diversity'` · `K0 'Recency'` |
| **8** · A1-13 | MN·MT·MB | MN302 · MT323 · MB335: `- numbers[0] = BẠCH THỦ — ĐÂY LÀ KPI BẮT BUỘC, primary output` | `- prediction.main_number = BẠCH THỦ — trường bắt buộc` | A | gián tiếp yếu — bộ đọc lấy `main_number`, mẫu JSON không có `numbers` | `K0 'numbers['` (cùng A1-14, A1-15) |
| **8** · A1-14 | MN·MT·MB | MN305 · MT326 · MB338: `- Nếu xung đột giữa BT (numbers[0]) và secondary (numbers[1]) → BT THẮNG` | `- Nếu xung đột giữa số chính (prediction.main_number) và số phụ (prediction.secondary_number) → số chính THẮNG` | A | gián tiếp yếu | như A1-13 |
| **8** · A1-15 | MN·MT·MB | MN319 · MT340 · MB352: ``- `analysis.secondary_pick_rationale` (nếu main_numbers[1] tồn tại): giải thích vì sao số này`` | ``- `analysis.secondary_pick_rationale` (nếu có `prediction.secondary_number`): giải thích vì sao số này`` | A | gián tiếp yếu | `K0 'main_numbers['` |
| **9** · A1-16 | MN·MT·MB | MN314 · MT335 · MB347: `OUTPUT BẮT BUỘC (thêm vào JSON response — được parser bỏ qua nếu thiếu, nhưng nên có):` | ``OUTPUT (thêm vào JSON response — `prediction.main_number` bắt buộc; ba trường `analysis.*` dưới đây nên có, parser bỏ qua nếu thiếu):`` — tiêu đề MN310 `### 13. MAIN-NUMBER OUTPUT CONTRACT (V20.3.1 — BẮT BUỘC)` **giữ** (QD-094 GIỮ «hợp đồng đầu ra») | A | gián tiếp yếu — tách «bắt buộc» (số chính) khỏi «nên có» (ba trường giải thích). Câu «OUTPUT NÊN CÓ» của tệp 21 câu sẽ ngược dòng A1-13 nên em không dùng | `K0 'OUTPUT BẮT BUỘC'` · `K=1 'BẮT BUỘC'` (chỉ còn tiêu đề MN310) |
| **10** · A1-17 | MN·MT·MB | MN307 · MT328 · MB340: `- BẮT BUỘC ghi reasoning: "🎯 BT pick: XX — lý do: ..." TRƯỚC khi format output` | `- Ghi lý do chọn bạch thủ vào trường prediction.main_reason (dạng "🎯 BT pick: XX — lý do: ...")` | A | gián tiếp yếu — bỏ yêu cầu viết chữ ngoài JSON (ngược câu đuôi «chỉ JSON» tầng gọi hãng nối thêm); `main_reason` không được mã máy đọc | `K0 'TRƯỚC khi format output'` |
| **11** · A1-18 | MN·MT·MB | S37: `- GAN cao KHÔNG có nghĩa "sắp ra" — chỉ là thông tin tham khảo` | **giữ nguyên** (QD-037) | — | — | `K1 'GAN cao KHÔNG'` (không đổi) |
| **12** · A1-19 | MN·MT·MB | S9: `- Prompt không chứa thành tích của model nào, không chứa tỉ lệ thắng, không chứa số do hệ thống hay model khác chọn sẵn. Bạn tự phân tích, độc lập.` | `- Prompt không chứa thành tích của model nào, không chứa số do hệ thống hay model khác chọn sẵn. Bạn tự phân tích, độc lập.` | A | gián tiếp yếu — câu tự mô tả sai: khối ĐIỀU KIỆN có «trúng 60,0% so với nền 60,4%» (MN134) | `K0 'không chứa tỉ lệ thắng'` |
| **12** · A1-20 | MN·MT·MB | MN237 · MT258 · MB269 (U115/136/147): `Gói này chỉ còn nguyên tắc trình bày — không chứa thành tích model, tỉ lệ thắng hay số chọn sẵn.` | `Gói này gồm nguyên tắc trình bày và luật chọn số (độ rộng · thu hẹp · bạch thủ) — không chứa thành tích model hay số chọn sẵn.` (mã :987) | A | gián tiếp yếu — gói có luật chọn số (mục 2 · 5 · 12), không «chỉ còn trình bày» | `K0 'Gói này chỉ còn'` |
| **12** · A1-21 | MN·MT·MB | MN332 · MT353 · MB365: `- KHÔNG tự khai tỉ lệ thắng — prompt không cung cấp số đó và bạn không có số đó.` | `- KHÔNG tự khai tỉ lệ thắng của dự đoán này — prompt không cung cấp số đó và bạn không có số đó.` | A | gián tiếp yếu | `K=1 'tỉ lệ thắng'` (từ 3 xuống 1) |
| **13** · A1-22 | MN·MT·MB | S15: `- Đuôi Giải ĐB và G8 từ TẤT CẢ đài nguồn` | `- Đuôi Giải ĐB của TẤT CẢ đài nguồn và G8 của các đài MN/MT (MB không có G8)` | A | gián tiếp yếu | `K0 'G8 từ TẤT CẢ'` |
| **14** · A1-23 | MN·MT·MB | S47: `- Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số). Giải khác không đưa vào — giới hạn của dữ liệu, không phải nhận định.` | `- Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số). Tập giải này do hệ thống chọn — chưa kiểm chứng là tốt hơn tập khác; các giải còn lại có kết quả nhưng không đưa vào.` | A — **giữ tập giải**, dữ kiện không đổi (phương án «đưa đủ giải» là B-02) | gián tiếp yếu — sửa câu sai sự thật (DB có đủ giải) | `K0 'giới hạn của dữ liệu'` |
| **15** · A1-24 *(dự phòng — em không khuyên)* | MN·MT·MB | S8: `- Prompt chỉ gồm DỮ KIỆN (kết quả xổ thật của các nguồn, kết quả ngày trước, lịch sử đài hôm nay) và ĐIỀU KIỆN (miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b).` · MN228 · MT249 · MB260 (U106/127/138): `2. Đọc khối ĐIỀU KIỆN: miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b` | bỏ «giải nguồn» khỏi hai câu, thêm `(tập giải: mục 7 phần phương pháp)` | A | gián tiếp yếu | `K0 'đài · giải nguồn · độ trễ'` — **chỉ dùng nếu anh bỏ vế THÊM của QD-094**; đường em khuyên là B-01 (thêm dòng vào khối ĐIỀU KIỆN, giữ nguyên S8 và MN228). **Không làm cả hai** — làm cả hai là sửa cùng câu hai lần |
| **16** · A1-25 | MN·MT | MN252 · MT273 (U130/151): `- MB: 1 đài/ngày (27 giải) — dữ kiện mỏng hơn MN/MT; LUÔN thận trọng, không bao giờ tự tin cao ở MB.` | **xoá hẳn** ở MN, MT (giữ ở MB285) | A | gián tiếp yếu | `K0 'MB: 1 đài/ngày (27 giải)'` ở MN, MT · `K1` ở MB |
| **16** · A1-26 | MN·MT | MN275 · MT296 (U153/174): `- MB mặc định mode thận trọng` | **xoá hẳn** ở MN, MT (giữ ở MB308) | A | gián tiếp yếu | `K0 'MB mặc định mode thận trọng'` ở MN, MT |
| **16** · A1-27 | MN·MT·MB | MN283-285 · MT304-306 · MB316-318 (U161-163): `- MN ngày D = MT D-1 + MB D-1 + MN D-1` · `- MT ngày D = MN D + MT D-1 + MB D-1 + MN D-1` · `- MB ngày D = MN D + MT D + MT D-1 + MB D-1 + MN D-1` | mỗi prompt chỉ in **dòng của chính miền** (MN giữ dòng MN · MT giữ dòng MT · MB giữ dòng MB). **Giữ** MN289-290 (giải nguồn MB): nguồn của MN và MT **có** MB D-1 | A — nhưng là sửa **cách dựng**: bộ luật đang là một chuỗi tĩnh chung ⇒ phải tách theo miền, sửa cùng `be_mat_menh_lenh_tinh` (:927), cổng `_v11107` (đọc bề mặt tĩnh qua hàm này) và route admin trả prompt đang phục vụ main.py:9712 | gián tiếp yếu | MN: `K0 '- MT ngày D ='` · `K0 '- MB ngày D ='` · `K1 '- MN ngày D ='` (tương tự MT, MB) · cổng `_v11107` vẫn đạt |
| **17** · A1-28 | MN·MT·MB | MN323 · MT344 · MB356 (U201/222/234): `- Không được copy số mạnh phổ biến vào main mà không ghi justification.` | **xoá hẳn** — trỏ vào bộ «số mạnh / đồng thuận» đã gỡ (QD-094 BỎ) | A | gián tiếp yếu | `K0 'copy số mạnh'` |
| **18** · A1-29 | MB | MB276 (U154, chỉ MB): `  • MB = 1 đài/ngày → dữ kiện mỏng hơn MN/MT 3-4 lần; KHÔNG overclaim 'strong evidence' từ dữ liệu một đài` | `  • MB = 1 đài/ngày, 27 đuôi lô (ô MN 54–72 · ô MT 36–54); KHÔNG overclaim 'strong evidence' từ dữ liệu một đài` (mã :994) | A | gián tiếp yếu — sửa số sai (thật 2,0–2,7 lần so với MN · 1,3–2,0 lần so với MT), giữ lời nhắc thận trọng | `K0 '3-4 lần'` ở MB |
| **21** · A1-30 | MN·MT·MB | MN232 · MT253 · MB264 (U110/131/142): `6. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6)` | đợt 1 chỉ đổi đuôi `(mục 6)` → `(mục 6 phần phương pháp)`; chữ «CHỐT HẠ» của câu này đổi ở A2-04 | A | gián tiếp yếu — «(mục 6)» trỏ được hai chỗ (S39 và MN274) | `K0 '(mục 6)'` · `K=4 'mục 6 phần phương pháp'` (2 cũ + câu này + A1-01) |
| thêm (+1) · A1-31 | MN·MT·MB | MN326 · MT347 · MB359: `Tiêu chí WIN đạt chuẩn:` | `Tiêu chí trình bày đạt chuẩn:` | A | gián tiếp yếu — tiêu chí về định dạng, chữ «WIN» đọc thành tiêu chí trúng | `K0 'WIN'` |
| thêm (+2) · A1-32 | MN·MT·MB | MN245 · MT266 · MB278: `KỶ LUẬT HÌNH THỨC (đã đo riêng):` | `KỶ LUẬT HÌNH THỨC:` (luật giữ nguyên — QD-094 GIỮ «kỷ luật hình thức») | A | gián tiếp yếu — bỏ lời khẳng định «đã đo» không kèm số đo | `K0 'đã đo riêng'` |
| thêm (+4) · A1-33 | MN·MT·MB | MN337 · MT358 · MB370: `Khối này chỉ ràng buộc **cách nói** và **mức confidence khai ra**, KHÔNG đụng cách chọn số.` | `Mục 14 này chỉ ràng buộc **cách nói** và **mức confidence khai ra**, KHÔNG đụng cách chọn số.` | A | gián tiếp yếu — «Khối này» đọc được thành cả gói 14 mục, mà mục 12 · 13 có luật chọn số | `K0 'Khối này chỉ ràng buộc'` |

**Phép kiểm chung cho cả đợt A-1:** KD (dump mới chỉ khác đúng 33 dòng trên, theo miền) · phần system dòng 1–121 của ba miền **vẫn giống hệt nhau** ·
`K=5 'CHỐT HẠ'` và `K=2 'chốt hạ'` (đợt 1 **chưa** đổi nhãn) · `K=1 'CHOT_HA'` · không in `[RULES][V11222]` khi nạp mô-đun · cổng `_v11107` đạt.

---

## 1B. Bảng A-2 — sửa chữ chạm trường máy đọc (nhãn `decision` · tiêu chí số phụ · ví dụ)

Đây vẫn là sửa chữ, nhưng chữ này dạy model ghi **nhãn** (đi vào hệ số phiếu ×1,5 / ×1,0 / SKIP) và **số phụ** (một phiếu trong FINAL) ⇒ đổi phiếu
FINAL **trực tiếp**. Cài riêng một đợt, sau đợt 0 và đợt 1.

**Nền đo được (05 → 14/12, 90 câu chính thức — `do_nen_nhan_strength_1512_out.txt`, chỉ mô tả):** nhãn AI trả — claude `CHOT_1_SO` 21 · `CHOT_HA` 8 ·
`DU_DOAN` 1; gemini `CHOT_HA` 30; gpt-oss `CHOT_HA` 29 · trống 1. Hệ số phiếu claude ×1,0 ở 22/30 câu (nhãn tự đặt, không qua guard). Có số phụ: gemini 23/30
(7 biến thể) · gpt-oss 23/30 (2 biến thể) · claude 3/30 (0).

| # | miền | TRƯỚC — nguyên văn · dòng | SAU — nguyên văn hoặc «xoá hẳn» | LOẠI | TÁC ĐỘNG | PHÉP KIỂM |
|---|---|---|---|---|---|---|
| **1** · A2-01 | MN·MT·MB | S51: `- Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng` | `- Strength ≥ 8: CHỌN 1 SỐ — chỉ thêm số 2 nếu có lý do riêng, không cùng gốc với số chính` | A | **trực tiếp** — chữ «CHỐT …» đang đẻ nhãn tự đặt (`CHOT_1_SO`); đổi chữ mà không có dòng khoá A2-05 có thể đẻ `CHON_1_SO` (×1,0, không qua guard) | xem «bẫy ngưỡng» dưới bảng · `K=1 'Strength ≥ 8: CHỌN 1 SỐ'` |
| **1** · A2-02 | MN·MT·MB | S52: `- Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm` | `- Strength 6-7.9: CHỌN 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm` | A | trực tiếp | `K=1 'Strength 6-7.9: CHỌN 1-2 SỐ'` |
| **1 · 5** · A2-03 | MN·MT·MB | S53: `- Strength < 6: TÍN HIỆU YẾU — vẫn phải chốt 1 số (chọn có xác suất cao nhất) + ghi rõ rủi ro` | `- Strength < 6: TÍN HIỆU YẾU — vẫn phải chọn 1 số (số truy được rõ nhất về dữ kiện) + ghi rõ rủi ro` | A | trực tiếp (nhãn) + gián tiếp mạnh (bỏ «xác suất cao nhất» — mọi số cùng nền b) | `K0 'xác suất cao nhất'` · `K=2 'xác suất'` (còn câu nền b MN131 và câu mục tiêu mới của A1-10 «không số nào được coi là có xác suất trúng cao hơn») |
| **1 · 21** · A2-04 | MN·MT·MB | MN232 · MT253 · MB264 (U110/131/142) — sau đợt 1: `6. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6 phần phương pháp)` | `6. Đưa ra lựa chọn rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, KHÔNG cộng điểm vì số xuất hiện ở nhiều nguồn (mục 6 phần phương pháp)` (mã :3192) | A | trực tiếp (cùng nhóm nhãn) | `K0 'Đưa ra CHỐT HẠ'` |
| **1** · A2-05 *(khoá nhãn)* | MN·MT·MB | S113: `"decision": "CHOT_HA",` — prompt không có câu nào nói `decision` được nhận giá trị nào | **giữ S113**, thêm **một dòng ngay sau khối JSON** (sau S120). **N-i (em nghiêng):** ``- `verdict.decision` luôn ghi đúng `CHOT_HA` — mã máy nghĩa là «đã chọn số»; hệ thống tự soát và có thể hạ. Không dùng giá trị khác, không viết thường, không thêm dấu cách. Câu cấm «chốt hạ» ở mục 14 chỉ áp cho lời văn, không áp cho mã này.`` · **N-ii (= N1b của bản phản biện):** cùng câu nhưng `decision` nhận đúng một trong hai giá trị `CHOT_HA` (có chọn số) hoặc `SKIP` (bỏ lượt) | A | **trực tiếp** — 22/30 câu claude đang ×1,0 không qua guard sẽ thành `CHOT_HA` ⇒ bị guard soát ⇒ ×1,5 hoặc SKIP ×0,4/×0,7. Phép đếm hội tụ (prediction_guard.py:143 chỉ đếm dòng `CHOT_HA`) đếm thêm câu claude ⇒ **đổi luôn mức phạt CONV −1,5 của model khác** | `K=2 'CHOT_HA'` (S113 + dòng khoá) · đối chứng: tỉ lệ nhãn ngoài 4 nhãn mã biết phải về 0 |
| **1 · 3** · A2-06 | MN·MT·MB | S68: `→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH` | `→ CHỌN: 64 (chính), 29 (phụ — lý do riêng: ĐB một đài ở NGUỒN khác; không cùng gốc với 64, không phải biến thể của 64; vẫn là giả thuyết) — LẬP LUẬN RÕ (46 bỏ: là đảo của 64 — biến thể)` | A | **trực tiếp** — ví dụ dạy số phụ; bản cũ dạy đúng điều MN246 cấm (số phụ là đảo của số chính). Khác N3 phản biện ở hai chỗ: bỏ «TÍN HIỆU MẠNH» (lưu ý anh chuyển) và thêm câu nói vì sao 46 bị bỏ | `K0 'TÍN HIỆU MẠNH'` (cùng A2-16) · `K0 'ảnh đối) —'` |
| **1** · A2-07 | MN·MT·MB | S74: `→ CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)` | `→ CHỌN: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: là đảo của 47 — biến thể, không có lý do riêng)` | A | trực tiếp — câu cũ ngụ ý «có evidence độc lập thì giữ được số đảo», trái MN246 | `K=0 'CHỐT HẠ'` sau cả đợt |
| **1** · A2-08 | MN·MT·MB | S80: `→ CHỐT 1 SỐ: 12 (chính) — rủi ro: tín hiệu yếu, chỉ 1 số, KHÔNG bịa thêm số phụ khi không có evidence` | `→ CHỌN 1 SỐ: 12 (chính) — rủi ro: tín hiệu yếu, chỉ 1 số, KHÔNG bịa thêm số phụ khi không có lý do riêng` | A | trực tiếp — «CHỐT 1 SỐ» là gốc của nhãn `CHOT_1_SO` claude tự đặt | `K0 'CHỐT 1 SỐ'` |
| **3** · A2-09 | MN·MT·MB | S65: `Dữ kiện: 3 đài MN đều có đuôi 46 và 64 (cụm 4-6); ĐB đuôi 46; G8 là 91 ⇒ cụm 4-6-9` | `Dữ kiện: ba đài trong cùng một NGUỒN đều có đuôi 46 và 64 (cụm 4-6); ĐB một đài trong NGUỒN đó đuôi 64; G8 là 91 ⇒ cụm 4-6-9; ĐB một đài ở NGUỒN khác đuôi 29` | A | **gián tiếp mạnh** — viết theo NGUỒN thay vì tên miền (phần system giống hệt ba miền mà «MN» là hôm qua với prompt MN/MT nhưng là hôm nay với prompt MB). Khác N3 phản biện: N3 ghi «NGUỒN 1 có 3 đài» — sai ở prompt MN, vì NGUỒN 1 của MN là MB 1 đài (MN130) | `K0 '3 đài MN đều có'` · `K1 'ĐB một đài ở NGUỒN khác đuôi 29'` |
| **3** · A2-10 | MN·MT·MB | S97: `"secondary_number": "46",` | `"secondary_number": "29",` | A | trực tiếp — mẫu JSON khớp ví dụ 1 mới | `K0 '"secondary_number": "46"'` |
| thêm (+7) · A2-11 | MN·MT·MB | S99: `"secondary_reason": "Lý do giữ số phụ + evidence ĐỘC LẬP"` | `"secondary_reason": "Lý do riêng của số phụ: truy về đài · giải · ngày; không cùng gốc, không phải biến thể của số chính"` | A | trực tiếp (tiêu chí số phụ) | `K0 'evidence ĐỘC LẬP'` |
| thêm (+6) · A2-12 | MN·MT·MB | S58: `- Số secondary chỉ được giữ khi có evidence ĐỘC LẬP (khác source, khác family).` | `- Số secondary chỉ được giữ khi có lý do RIÊNG: không cùng gốc với số chính, không phải biến thể — vẫn ghi là giả thuyết.` (N3 phản biện) | A | trực tiếp — «khác source» = đếm nguồn, trái S40–S42 | `K0 'khác source'` |
| thêm (+5) · A2-13 | MN·MT·MB | S3: `Nguyên tắc: LUÔN đưa ra TỐI ĐA 2 số dự đoán (1 BT chính bắt buộc + 1 phụ chỉ giữ khi có evidence ĐỘC LẬP) kèm mức tin cậy. Không bao giờ bỏ trống số chính. KHÔNG BAO GIỜ đưa 3 số.` | `Nguyên tắc: LUÔN đưa ra TỐI ĐA 2 số dự đoán (1 BT chính bắt buộc + 1 phụ chỉ giữ khi có lý do riêng, không cùng gốc với số chính) kèm mức tin cậy. Không bao giờ bỏ trống số chính. KHÔNG BAO GIỜ đưa 3 số.` | A | trực tiếp | `K0 'ĐỘC LẬP'` (cả đợt: 5 → 0) |
| thêm (+8) · A2-14 | MN·MT·MB | MN246 · MT267 · MB279 (U124), vế cuối: `Không có evidence độc lập → chỉ chốt 1 số chính.` | vế cuối → `Không có lý do riêng → chỉ ghi 1 số chính.` (phần trước của câu giữ nguyên — QD-094 GIỮ kỷ luật hình thức) | A | trực tiếp | `K=2 'độc lập'` (cả đợt: 6 → 2, còn S9 «Bạn tự phân tích, độc lập» và S36 «Mỗi lượt xổ độc lập») |
| thêm (+9) · A2-15 | MN·MT·MB | MN308 · MT329 · MB341: `- KHÔNG RẢI RỘNG: 1 số mạnh >>> 2 số trung bình. Số phụ chỉ giữ khi evidence ĐỘC LẬP cực mạnh` | `- KHÔNG RẢI RỘNG: 1 số mạnh >>> 2 số trung bình. Số phụ chỉ giữ khi có lý do riêng rất rõ (không cùng gốc, không phải biến thể của số chính)` | A | trực tiếp — giữ ngưỡng cao («rất rõ») để không hạ ngưỡng giữ số phụ so với «cực mạnh» | `K1 'lý do riêng rất rõ'` |
| thêm (+10) · A2-16 | MN·MT·MB | S114: `"action": "TÍN HIỆU MẠNH / CHỌN CẨN THẬN / TÍN HIỆU YẾU",` | `"action": "LẬP LUẬN RÕ / CHỌN CẨN THẬN / TÍN HIỆU YẾU",` | A | gián tiếp yếu — `action` chỉ hiển thị, nhưng là nhãn mẫu cho ví dụ 1 | `K0 'TÍN HIỆU MẠNH'` (cả đợt: 2 → 0) |

**Giữ nguyên có chủ ý trong đợt này** (nói thẳng để không ai tưởng đã sạch):
- Hai câu cấm «chốt hạ» **giữ**: MN240 · MT261 · MB272 `  • KHÔNG "chắc chắn"/"chốt hạ" — DỰ ĐOÁN chưa verify` và MN331 · MT352 · MB364 — dòng khoá A2-05 nói rõ câu cấm chỉ áp cho lời văn.
  Sau đợt: `K0 'CHỐT HẠ'` · `K=2 'chốt hạ'`.
- Chữ «chốt» thường (S50 `- MỤC TIÊU: Chốt 1 SỐ DUY NHẤT (TOP1) khi evidence đủ mạnh` · MN270 `→ chốt top 1-2` · MN303 `chốt số`) **giữ** — câu cấm chỉ cấm
  «chốt hạ»; sửa thêm là thêm biến.
- **Ví dụ vẫn tự chấm điểm cao** — S64 `### Ví dụ 1 (lập luận rõ — Strength 8+):` · S67 `Strength: 8.5/10 (pha rõ + đuôi dày + ĐB hỗ trợ + ảnh đối)` · S73 ·
  S79. Đây đúng là điều bài anh chuyển cấm («không tự cho điểm cao»). Em **không** sửa ở đợt này vì đổi con số đó là đổi cách model chấm strength — thuộc
  thang Strength (C-04, đợt 4). Nếu anh muốn sạch ngay: bỏ hẳn ba dòng «Strength: …» khỏi ví dụ — nhưng phải đo như đợt 4.
- Số trong ví dụ (64 · 46 · 47 · 74 · 12 · 29) có thể **neo** số model chọn. Đối chứng của đợt 2 đếm tỉ lệ số chính / số phụ trùng các số này, cũ và mới.

**Bẫy ngưỡng của A2-01…A2-03 (bắt buộc kiểm):** ba dòng S51–S53 do mã **dựng lại** từ trang Cài đặt (`rule_skip_threshold` 6 · `rule_confirm_threshold` 8)
qua `_ap_nguong_strength` (gpt_analyzer.py:2014-2033). Hàm này **tất cả hoặc không**: nếu không thấy đủ ba chuỗi gốc `_NGUONG_STRENGTH_GOC` (:2009-2013) thì
in `[RULES][V11222] không thấy đủ 3 dòng ngưỡng gốc — giữ prompt gốc` và **giữ ngưỡng 4/7** — prompt lệch trang Cài đặt mà không báo lỗi. Đổi chữ phải đổi đồng
bộ **bốn chỗ**: chữ tĩnh bản thuần :738-740 · bản cũ `SYSTEM_PROMPT` :395-397 (bản gỡ về và chế độ Dũng Cảm `OPUS_SYSTEM_PROMPT` :2039 dùng) ·
`_NGUONG_STRENGTH_GOC` :2009-2013 · `_moi` :2028-2030. Phép kiểm: nạp mô-đun **không** in `[RULES][V11222]`; dump mới ra đúng `Strength ≥ 8: CHỌN 1 SỐ` ·
`Strength 6-7.9: CHỌN 1-2 SỐ` · `Strength < 6: TÍN HIỆU YẾU`; thử chặn: cố ý để lệch một chỗ ⇒ phép kiểm phải trượt (RM-15).

**QD-018 (nêu một lần):** đợt A-2 đổi **hai** biến cùng lúc — nhãn (A2-01…A2-08) và tiêu chí số phụ (A2-06 · A2-09…A2-15; A2-01 chạm cả hai). Muốn tách thì
A-2a (nhãn, giữ phần «evidence ĐỘC LẬP» của S51) rồi A-2b (số phụ), thêm một lượt đối chứng.

---

## 1C. Bảng B — đổi dữ kiện đưa vào prompt

| # | miền | TRƯỚC — nguyên văn · dòng | SAU | LOẠI | TÁC ĐỘNG | PHÉP KIỂM |
|---|---|---|---|---|---|---|
| **15** · B-01 *(em khuyên — đúng vế THÊM của QD-094)* | MN·MT·MB | khối ĐIỀU KIỆN MN127-135 · MT127-135 · MB127-135 **không có** dòng giải nguồn; S8 và MN228 · MT249 · MB260 nói có (xem A1-24) | thêm ngay sau dòng `- Nguồn trong dữ liệu (…)` (dòng 130 ở cả ba miền): `- Giải nguồn trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 · G6 · G7 (tập do hệ thống chọn)` — S8 và MN228 giữ nguyên | B (mã `_khoi_dieu_kien_thuan` :951-979; docstring đã nhắc «giải nguồn» mà mã không in) | gián tiếp yếu — nội dung đã có ở S47 và mục 9 (MN287-290), chỉ thêm đúng chỗ S8/MN228 trỏ tới | `K1 '- Giải nguồn trong dữ liệu:'` cả ba miền, nằm giữa `## ĐIỀU KIỆN` và `## DỮ LIỆU NGUỒN` |
| **14** · B-02 *(em không khuyên)* | MN·MT·MB | S47 (tập giải cố định) | «đưa đủ giải» vào dữ liệu nguồn | B | gián tiếp mạnh — tiêu chí «độ dày đuôi» S30 phồng (khả năng một số đạt «≥ 3 lần» 1,62% → 19,81%, `fu525/Q12_BAN4.md` D3) ⇒ chỉ xét cùng thang Strength (đợt 4) | — |
| **19** · B-03 | MN·MT·MB | MN205 · MT231 · MB247: `🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Thứ Hai):` + khối từng đài, ví dụ MN212-215: `  📋 TP. HCM (3 kỳ gần nhất):` · `    2026-12-12: ĐB 991111 → đuôi 11 · G8 07` · `    2026-12-07: ĐB 685104 → đuôi 04 · G8 03` · `    2026-12-05: ĐB 067871 → đuôi 71 · G8 14` (12/12 và 05/12 là Thứ Bảy; truy vấn :3110-3115 `ORDER BY date DESC LIMIT 3` không lọc thứ) | **L3 (em nghiêng):** tiêu đề `🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN) — kết quả đã lưu, chỉ các kỳ trước 2026-12-14; không phải cửa sổ đã kiểm chứng:` · mỗi đài khối `  📋 TP. HCM — 3 kỳ gần nhất, mọi thứ:` với thứ ghi ở từng dòng `    2026-12-12 (Thứ Bảy): ĐB 991111 → đuôi 11 · G8 07` · **chỉ với đài xổ hơn một buổi/tuần** thêm khối `  📋 TP. HCM — 3 kỳ gần nhất cùng Thứ Hai:` (ba kỳ Thứ Hai trước ngày đích, số lấy từ DB lúc dựng). L1: giữ dữ kiện, chỉ sửa nhãn · L2: chỉ lọc cùng thứ | B | **gián tiếp mạnh** — đổi dữ kiện model đọc ở 5 đài (TP. HCM · Đà Nẵng · Khánh Hòa · Thừa Thiên Huế · Hà Nội); +133 → 168 ký tự mỗi miền-ngày có đài như vậy. Hai khối là hai thông tin khác nhau, **không khối nào được gọi là tốt hơn** | dump mới: mọi dòng lịch sử có `(Thứ`; đài xổ một buổi/tuần chỉ một khối; khối «cùng Thứ Hai» chỉ có kỳ `< 2026-12-14` và đúng thứ; MN212-215 cũ vẫn còn nguyên trong khối «mọi thứ» |
| **19** · B-04 | MN·MT·MB | MN230 · MT251 · MB262 (U108/129/140): `4. **FOCUS VÀO THỨ**: Thứ Hai — xem lịch sử các đài xổ hôm nay` | `4. Xem lịch sử các đài xổ hôm nay — khối «mọi thứ» và (nếu có) khối «cùng Thứ Hai» là hai thông tin khác nhau, cả hai chưa kiểm chứng` (mã :3190) | B — câu chữ, nhưng **mô tả khối dữ kiện của B-03** ⇒ phải đi cùng B-03; sửa riêng ở đợt 1 thì câu mô tả khối chưa có | gián tiếp yếu | `K0 'FOCUS VÀO THỨ'` |
| **20** · B-05 | MN·MT·MB | MN200 · MT226 · MB244: `📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-13):` + các dòng `  Kiên Giang: ĐB=12, G8=79` … (mã :2949 `last_results[:3]` — chỉ 3 đài đầu). Ca cắt đài **không có** trong ba bản dump 14/12 (hôm trước là Chủ Nhật, MN 3 đài); ca thật lấy từ tệp 21 câu mục 20 (prompt MN 13/12 thiếu TP. HCM) | in **đủ đài** + tiêu đề `📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-13) — cùng gốc với NGUỒN 3, không phải bằng chứng thứ hai:` (số NGUỒN theo miền: prompt MN → NGUỒN 3 · MT → NGUỒN 2 · MB → NGUỒN 3, đúng khối «HÔM QUA» của miền đích) | B | **gián tiếp mạnh** — tiêu chí S31 `- Có mặt ở ĐB/G8 nguồn: 0-2đ` có thể đang đếm cùng một gốc hai lần; nhãn mới có thể đổi điểm model chấm ⇒ đối chứng và đọc tiến **strength AI tự chấm** | dump mới 14/12: `K1 'cùng gốc với NGUỒN'`; dump mới 13/12 (MN, Chủ Nhật): khối có đủ 4 đài |
| thêm (+11) · B-06 | MT | MT238-239: `  📋 Thừa Thiên Huế (3 kỳ gần nhất):` · `    2026-12-13: ĐB 330749 → đuôi 49 · G8 90` — cùng kỳ này đã có ở NGUỒN 2 (MT183-184) và KẾT QUẢ NGÀY TRƯỚC (MT229): **ba lần** trong một prompt | dòng lịch sử nào trùng kỳ đã in ở khối NGUỒN ghi thêm `(= NGUỒN 2, đã có ở trên)` | B | gián tiếp mạnh (cùng lý do B-05) | dump mới MT 14/12: `K1 '(= NGUỒN 2'` |

---

## 1D. Bảng C — đổi cách tính / cách kiểm ở mã

| # | miền | TRƯỚC — nguyên văn hoặc chỗ mã | SAU | LOẠI | TÁC ĐỘNG | PHÉP KIỂM |
|---|---|---|---|---|---|---|
| C-01 *(đợt 0)* | cả ba | bộ kiểm nhãn: scheduler.py:4874 · prediction_guard.py:204/297/329-330 · main.py:10060 · gpt_analyzer.py:6777 — mỗi chỗ so khớp một kiểu (mục 2.2) | một hàm `phan_loai_nhan` dùng chung, cờ `nhan_khong_hop_le`, **không** tự đổi nhãn lạ thành nhãn hợp lệ (mục 2.3) | C | trực tiếp **chỉ** ở ca sai hoa thường / sai kiểu (mục 2.4); nhãn hợp lệ và nhãn lạ giữ hệ số như nay (phương án W1) | 24 ca thử mục 2.4 · phát lại FINAL · câu đếm chỉ đọc (mục 2.5) |
| C-02 *(đợt 0)* | cả ba | strength lưu là điểm **sau** nhiều bước: AI tự chấm → trần MB 6,0 lúc tách câu trả lời (gpt_analyzer.py:6516-6532, có lưu `score_truoc_tran_mb`) → hệ số động 0,3–1,5 (strength_calibrator.py:81-179; scheduler.py:4877-4885) → hậu lọc (:4887-4900) → guard CONV −1,5 (:4906-4927) → trần MB 6,0 lúc lưu (database.py:2467-2473). Chỉ còn điểm cuối | ghi thêm khoá `_strength_chuoi` vào `analysis_text` (đang là `json.dumps(result)`, scheduler.py:4937): `{ai_tu_cham, truoc_tran_mb, he_so_hieu_chinh, sau_hieu_chinh, dieu_chinh_hau_loc, dieu_chinh_conv, luu}` — **tách điểm AI tự chấm khỏi điểm sau điều chỉnh** | C | **không đổi số** — chỉ ghi thêm | phát lại một lượt trên bản chép: strength lưu mới = cũ; khoá có đủ 7 trường; `ai_tu_cham` = điểm trong câu trả lời thô |
| **2** · C-03 *(đợt 4)* | cả ba | S28: `### 4. Thang STRENGTH (0-10) — tự chấm độ chắc của CHÍNH lập luận:` · S29 `- Trùng pha (nhiều đài báo cùng trục/biên): 0-2đ` · S30 `- Độ dày đuôi giải phụ (≥3 lần:2, 2 lần:1, ≤1:0): 0-2đ` · S31 `- Có mặt ở ĐB/G8 nguồn: 0-2đ` · S32 `- Nhịp chu kỳ (liên tiếp): 0-2đ` · S33 `- Ảnh đối XY/YX đều có dấu: 0-2đ` | **chưa trình phương án cài** — N2a / N2b / N2c của bản phản biện. Chữ nằm trong prompt nhưng xếp C vì đổi **cách AI tính** strength, mà strength nhân thẳng vào phiếu FINAL (main.py:10146 `strength / 10.0`) | C | trực tiếp — đổi phân bố strength ⇒ đổi mọi phiếu AI; hệ số động học lại 14 ngày trên dữ liệu trộn | trước khi trình: bản nháp thang + thử hợp đồng trên mã thật (đưa phân bố strength đo được qua hệ số động, guard, trần MB) |
| **2** · C-04 *(đợt 4)* | cả ba | ví dụ tự chấm: S64 `### Ví dụ 1 (lập luận rõ — Strength 8+):` · S67 `Strength: 8.5/10 (pha rõ + đuôi dày + ĐB hỗ trợ + ảnh đối)` · S73 `Strength: 6.5/10 (pha rõ nhưng đuôi chưa dày + G8 không hỗ trợ trực tiếp)` · S79 `Strength: 3/10 (pha lộn + đuôi thưa + không có hỗ trợ)` | theo thang mới của C-03 (hoặc bỏ hẳn dòng Strength trong ví dụ) | C | trực tiếp (như C-03) | cùng C-03 |
| **2** · C-05 *(đợt 4)* | cả ba | mẫu JSON: S88 `"frequency": {"46": 3, "64": 2},` · S101-S110 khối `"strength"` với `"breakdown"` 5 tiêu chí và S110 `"convergence_count": 4` | theo thang mới của C-03 | C | trực tiếp (như C-03) | cùng C-03 |
| **2** · C-06 *(đợt 4)* | cả ba | MN231 · MT252 · MB263: `5. Tính điểm Strength chi tiết` · MN290 · MT311 · MB323: `- Giải nhiều số (MB G7 4 số · G6 3 số · G2 2 số) cho nhiều đuôi hơn trong cùng một giải — tính điều này khi đếm độ dày.` · S21: `- BIÊN MẠNH = số lặp nhiều nhất` | theo thang mới của C-03 | C | trực tiếp (như C-03) | cùng C-03 |
| thêm (+12) · C-07 *(em không khuyên)* | cả ba | — | **N-iii:** ở mã, gán nghĩa nhãn theo bậc strength / quy mọi nhãn «đã chọn số» về `CHOT_HA` | C | trực tiếp | — **trái lưu ý «không tự biến nhãn lạ thành nhãn hợp lệ»**; nêu để anh biết có đường này |
| thêm (+13) · C-08 *(chỉ nêu)* | MB | prompt MB S51: `- Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng` nhưng mã cắt strength MB về 6,0 ở hai chỗ (gpt_analyzer.py:6516-6532 · database.py:2467-2473) | chưa đề xuất. Hệ quả: ở MB, bậc «≥ 8» và «6-7.9» trong prompt **không phân biệt được** sau khi lưu | C | — | — |
| thêm (+14) · C-09 *(chỉ nêu)* | cả ba | ngưỡng trong prompt (`rule_skip_threshold` / `rule_confirm_threshold`, điểm AI tự chấm) ≠ ngưỡng guard Fix 7 (`rule_min_strength_for_chot_*`, mặc định 2,5 — prediction_guard.py:62-87, so trên điểm **đã hiệu chỉnh**) | chưa đề xuất — hai ngưỡng khác thang, khác điểm | C | — | — |
| thêm (+15) · C-10 *(chỉ nêu)* | cả ba | hệ số động strength_calibrator.py:96-179 (14 ngày, ≥ 5 mẫu, hệ số 0,3–1,5) | **không** đề xuất ở gói này. Nêu vì sau mỗi đợt đổi prompt, hệ số này học lại trên dữ liệu trộn cũ/mới trong 14 ngày ⇒ đọc tiến phải dùng điểm `ai_tu_cham` của C-02 | C | — | — |
| N2c · C-11 *(chỉ nêu)* | cả ba | main.py:10146 `strength_weight = strength / 10.0` | tách strength khỏi trọng số FINAL — ngoài phạm vi prompt, mã QD + việc riêng | C | trực tiếp | — |
| thêm · C-12 *(đi cùng C-01)* | cả ba | các chỗ đọc nhãn **đúng chữ** `CHOT_HA`: hiển thị gpt_analyzer.py:6777 (mọi nhãn khác — kể cả `CHOT` — hiện «⏭️ SKIP - BỎ QUA HÔM NAY» :6785) · đếm hội tụ prediction_guard.py:143 · ba báo cáo main.py:4670 · :6206 · :9359 lọc `verdict = 'CHOT_HA'` | dùng chung `phan_loai_nhan`: hiển thị ghi đúng nhãn đã lưu + cờ; báo cáo ghi thêm dòng «nhãn không hợp lệ: n» | C | hiển thị/báo cáo — không đổi phiếu; riêng phép đếm hội tụ nếu đổi sẽ đổi mức phạt CONV ⇒ **giữ** cách đếm, chỉ thêm bộ đếm cờ | ca thử: `CHOT` hiển thị «CHOT» chứ không «SKIP» |

---

## 2. Nhãn không hợp lệ

### 2.1 Nhãn AI thật đã trả — từ ba tệp _out

| nguồn | cửa sổ · cách đếm | claude-opus-4-6 | gemini-2.5-flash | gpt-oss-120b |
|---|---|---|---|---|
| `do_nen_nhan_strength_1512_out.txt` | 05 → 14/12 · 90 câu chính thức · nhãn **thô** trong `analysis_text`, **đã viết hoa trước khi đếm** (`do_nen_nhan_strength_1512.py:78`) ⇒ không thấy được ca viết thường | `CHOT_1_SO` 21 · `CHOT_HA` 8 · `DU_DOAN` 1 | `CHOT_HA` 30 | `CHOT_HA` 29 · (trống) 1 |
| cùng tệp | nhãn **lưu** (sau guard) | `CHOT_1_SO` 21 · SKIP 5 · `CHOT_HA` 3 · `DU_DOAN` 1 | `CHOT_HA` 28 · SKIP 2 | `CHOT_HA` 16 · SKIP 14 |
| `docs/phien_20261206/ban_do/c2_ba_ai_chinh_thuc_out.txt` mục [G] | 01/08 → 05/12 · so khớp **đúng chữ** (không viết hoa) · nhãn gốc → nhãn lưu | ngoài từ vựng: `DE_XUAT` 45 · `DU_DOAN` 12 · `CHOT_1_SO` 5 · `GỢI Ý` 4 · `CHON_CAN_THAN` 1 · None→SKIP 1; trong từ vựng (`CHOT_HA`/`CHOT`) 271 | `CHON_CAN_THAN` 3 · `CHỌN_CẨN_THẬN` 1 · None→SKIP 1; trong từ vựng 375 | None→SKIP 10 · None→`UNKNOWN` 5; trong từ vựng 364 |
| `docs/phien_20261206/chi_thi_1212/nhan_claude_strength_1212_out.txt` | 01/11 → 11/12 · cột `verdict` = nhãn **đã lưu** (không phải nhãn thô) | `CHOT_HA` 27 · SKIP 21 · `CHOT_1_SO` 18 · `DE_XUAT` 14 · `DU_DOAN` 2 | SKIP 57 · `CHOT_HA` 66 | `CHOT_HA` 64 · SKIP 57 · `UNKNOWN` 2 |

Đọc từ bảng (chỉ mô tả):
- Cả ba model **đều** từng trả nhãn ngoài 4 nhãn mã biết; claude nhiều nhất và đổi kiểu theo thời gian (`DE_XUAT` tới 02/12, `CHOT_1_SO` từ khi có prompt
  thuần — ví dụ S80 «CHỐT 1 SỐ»).
- Có nhãn **có dấu tiếng Việt** (`GỢI Ý`, `CHỌN_CẨN_THẬN`). Trong 01/08 → 05/12 **không thấy** biến thể viết thường hay có khoảng trắng của `CHOT_HA`
  (so đúng chữ). Cửa sổ 06 → 14/12 **chưa biết**, vì phép đếm viết hoa trước.
- `UNKNOWN` = câu trả lời **thiếu khoá** `decision` (mã tự đặt — mục 2.2). None→SKIP nhiều khả năng là **dòng chẩn đoán rỗng** khi lượt lỗi
  (scheduler.py:4657, `verdict="SKIP"` :4725 — không có số); đây là suy luận từ mã, chưa đối chiếu từng dòng.
- Bảng bundle 20/11 → 05/12 (cùng tệp c2): gốc None → lưu `UNKNOWN` → ×1,0: **1 lần** vào phiếu FINAL.

### 2.2 Hành vi hiện tại của mã — từng chặng

Đã **chạy thử trên mã thật trong kho** (không mạng, không DB, không AI — script ở Phụ lục): `_to_str` cắt nguyên văn từ scheduler.py:4868 · gọi thẳng
`prediction_guard.apply_prediction_guard` (hàm đọc DB thay bằng giá trị đặt sẵn: WR 45% · ngưỡng strength 6,0) · khối «Verdict weight» cắt từ main.py (dòng
`.upper()` :10060). Băm main.py / prediction_guard.py khớp bản đang phục vụ theo `thu_hop_dong_nhan_1512_out.txt` (đo 15/12).

| # | chặng | tệp:dòng | hành vi với nhãn lạ / thiếu / sai định dạng |
|---|---|---|---|
| 1 | đọc nhãn | scheduler.py:4842 `verdict = result.get('verdict', {})` · :4868-4871 `_to_str` · :4874 `guarded_verdict = _to_str(verdict.get('decision', 'UNKNOWN'))` | thiếu khoá ⇒ `'UNKNOWN'` · `None` ⇒ `''` · danh sách ⇒ **nối bằng dấu phẩy** (`["CHOT_HA"]` thành `'CHOT_HA'` hợp lệ, im lặng) · số ⇒ chuỗi · **không cắt khoảng trắng, không đổi hoa thường** · `verdict` không phải object ⇒ `AttributeError` (thử mã) ⇒ bắt ở :5129 ⇒ ghi dòng chẩn đoán rỗng (:4657, SKIP, không số) — **lượt mất** |
| 2 | cắt 3 → 2 số | scheduler.py:4903 (chỉ khi `CHOT_HA`/`CHOT`) · database.py:2463 (mọi nhãn) | không lệch kết quả cuối — bộ lưu cắt mọi nhãn |
| 3 | guard | prediction_guard.py:204 Fix 1 `in ('CHOT_HA', 'CHOT')` · :208-211 trả sớm khi thiếu dữ liệu WR · :297 Fix 5 `== 'CHOT_HA'` · :329-330 Fix 7 `in ('CHOT_HA', 'CHOT')` · :272 CONV | so khớp **phân biệt hoa thường, không cắt khoảng trắng** ⇒ mọi nhãn khác 2 nhãn trên **không bị soát** WR / ngưỡng strength / độ phủ. CONV −1,5 áp cho **mọi** nhãn có số (thử mã) |
| 4 | lưu | database.py:2448 `save_prediction` · cột `verdict TEXT NOT NULL` (:91, chú thích «'CHOT_HA' or 'SKIP'») | lưu chuỗi y nguyên |
| 5 | phiếu FINAL | main.py:10060 `verdict = (pred.get('verdict') or '').upper()` · :10148-10158 hệ số · công tắc `ENABLE_VERDICT_HARD_EXCLUDE = False` (:9949) | **viết hoa nhưng không cắt khoảng trắng** ⇒ `chot_ha` thành `CHOT_HA` ⇒ **×1,5 dù chưa qua guard**; `' CHOT_HA'` ⇒ ×1,0; nhãn khác ⇒ ×1,0; SKIP vẫn bỏ phiếu ×0,4/×0,7 |
| 6 | đếm hội tụ | prediction_guard.py:133-144 `AND verdict = 'CHOT_HA'` | đúng chữ trên dòng đã lưu ⇒ câu `CHOT_1_SO` / `chot_ha` không được đếm |
| 7 | hiển thị | gpt_analyzer.py:6777 `if decision == 'CHOT_HA':` · :6785 `⏭️ SKIP - BỎ QUA HÔM NAY` | mọi nhãn khác `CHOT_HA` — **kể cả `CHOT` hợp lệ** — hiện là SKIP |
| 8 | báo cáo / vết | main.py:4670 · :6206 · :9359 lọc `verdict = 'CHOT_HA'` · vết gpt_analyzer.py:1814 ghi `decision` thô | câu nhãn khác không vào báo cáo «theo CHOT_HA»; vết giữ nhãn thô |

**Chỗ lệch giữa các chặng** (đều có trong bảng thử mục 2.4):
1. **Guard phân biệt hoa thường, FINAL không** ⇒ `chot_ha` / `Chot_Ha` thoát guard mà vẫn ×1,5. Ca thử: strength 5,0 < ngưỡng 6,0 — `CHOT_HA` đúng chữ bị hạ
   SKIP ×0,7, còn `chot_ha` giữ ×1,5. **Chưa thấy xảy ra** trong 01/08 → 05/12; 06 → 14/12 chưa biết.
2. `skip` viết thường: không qua guard (không cần), FINAL viết hoa ⇒ ×0,7/×0,4 — **đúng ý** nhưng do may (viết hoa), không do kiểm.
3. Danh sách một phần tử `["CHOT_HA"]` được nối thành nhãn hợp lệ — **tự biến sai kiểu thành hợp lệ**, im lặng.
4. `verdict` dạng chuỗi làm **mất cả lượt** (số không được lưu) — trong khi nhãn lạ khác vẫn giữ số ×1,0.
5. Hiển thị coi `CHOT` là SKIP, trong khi guard và FINAL coi `CHOT` ngang `CHOT_HA`.

### 2.3 Đề xuất xử lý ở BỘ KIỂM — chỉ đề xuất, không sửa mã

**Nguyên tắc:** bộ kiểm **phân loại và báo**, không sửa nhãn. Nhãn lạ vẫn được lưu **y nguyên** để còn đếm; không nhãn nào được tự đổi thành nhãn hợp lệ.

1. **Một hàm dùng chung** `phan_loai_nhan(gia_tri_tho)` đặt trong `prediction_guard.py`, trả `(gia_tri_luu, ly_do)`:
   - tập hợp lệ = đúng 4 chuỗi `CHOT_HA` · `CHOT` · `SKIP` · `BO_QUA`, **so khớp đúng chữ** (phân biệt hoa thường, không cắt khoảng trắng);
   - `ly_do` ∈ `HOP_LE` · `THIEU` (không có khoá) · `RONG` (`None` hoặc `''`) · `SAI_KIEU` (danh sách, số, object) · `SAI_HOA_THUONG` (`.strip().upper()` thuộc
     tập nhưng bản thân không thuộc) · `KHOANG_TRANG` (`.strip()` thuộc tập) · `LA` (còn lại) · `VERDICT_SAI_KIEU` (`verdict` không phải object);
   - giá trị lưu: chuỗi thô y nguyên; kiểu không phải chuỗi lưu dạng JSON (`["CHOT_HA"]`, `1`); thiếu khoá vẫn lưu `UNKNOWN` như nay.
2. **Phân loại trên giá trị thô, TRƯỚC `_to_str`** (scheduler.py:4874) — sau `_to_str` thì danh sách đã bị nối, không còn phân biệt được.
3. **Ghi vết:** khoá `_kiem_nhan = {"tho": …, "ly_do": …}` trong `analysis_text` (cùng chỗ khoá `_strength_chuoi` của C-02) + một dòng log
   `[NHAN] <model> <miền> nhãn không hợp lệ: <ly_do> <giá trị thô>`.
4. **Guard giữ nguyên logic** (vẫn chỉ soát `CHOT_HA`/`CHOT` đúng chữ) và thêm một cảnh báo khi `ly_do ≠ HOP_LE`.
5. **Phiếu FINAL dùng cùng hàm, bỏ `.upper()`** (main.py:10060): nhãn hợp lệ ⇒ hệ số như nay; nhãn không hợp lệ ⇒ cờ `nhan_khong_hop_le` trong breakdown phiếu +
   bộ đếm trong phần meta của bundle. Hệ số cho nhãn không hợp lệ — **anh chọn:**
   - **W1 (em khuyên):** ×1,0 — đúng như nhãn lạ đang được tính; chỉ đổi số ở ca sai hoa thường (`chot_ha` ×1,5 → ×1,0 · `skip` ×0,7/×0,4 → ×1,0) và ca danh
     sách một phần tử. Lưu ý: `skip` viết thường sẽ **nặng hơn** `SKIP` đúng chữ — vì không tự đoán nghĩa nhãn lạ.
   - **W2:** loại khỏi phiếu (không bỏ phiếu) — đổi số ở **mọi** nhãn lạ (claude 22/30 câu 05 → 14/12) ⇒ thực chất là một việc đổi số lớn, cần đo riêng.
6. **`verdict` không phải object:** không để lỗi văng mất lượt — ghi `VERDICT_SAI_KIEU`, lưu số của câu trả lời, nhãn `UNKNOWN`, ×1,0 (W1). Đây là **đổi số**
   ở ca hiếm (lượt đang mất sẽ có phiếu) ⇒ đếm trước trên DB bao nhiêu dòng chẩn đoán có lỗi `'str' object has no attribute 'get'` (mục 2.5 câu đếm).
7. **Hiển thị và báo cáo** (C-12) dùng cùng hàm: hiển thị đúng nhãn đã lưu + cờ; báo cáo thêm dòng «nhãn không hợp lệ: n». **Phép đếm hội tụ giữ nguyên**
   (đổi nó là đổi mức phạt CONV của model khác).
8. **Prompt** (đợt 2, A2-05) nói rõ giá trị hợp lệ; bộ kiểm (đợt 0) bắt mọi thứ prompt chưa ngăn được. Hai lớp, không lớp nào thay lớp kia.

### 2.4 Danh sách ca thử — kết quả hiện nay (đã chạy mã) và kết quả mong đợi sau đề xuất (W1)

Điều kiện chung: model `claude-opus-4-6` · miền MN · số `["64"]` · WR 45% · ngưỡng strength 6,0 · strength 5,0 (dưới ngưỡng, để thấy guard có soát không).
Cột «CONV»: thử thêm với 10 model khác đã chọn `64` ở strength 7,0.

| # | ca | giá trị thô | HIỆN NAY: lưu · guard soát? · CONV · hệ số FINAL (chạy mã) | SAU (W1): lưu · `ly_do` · guard · hệ số · cờ |
|---|---|---|---|---|
| 1 | hợp lệ | `"CHOT_HA"` | `SKIP` · CÓ · −1,5 · ×0,7 | như nay · `HOP_LE` · không cờ |
| 2 | hợp lệ | `"CHOT"` | `SKIP` · CÓ · −1,5 · ×0,7 | như nay · `HOP_LE` |
| 3 | hợp lệ | `"SKIP"` | `SKIP` · không · −1,5 · ×0,7 | như nay · `HOP_LE` |
| 4 | hợp lệ | `"BO_QUA"` | `BO_QUA` · không · −1,5 · ×0,7 | như nay · `HOP_LE` |
| 5 | sai hoa thường | `"chot_ha"` | `chot_ha` · **không** · −1,5 · **×1,5** | `chot_ha` · `SAI_HOA_THUONG` · không soát · **×1,0** · cờ |
| 6 | sai hoa thường | `"Chot_Ha"` | `Chot_Ha` · không · −1,5 · **×1,5** | `Chot_Ha` · `SAI_HOA_THUONG` · ×1,0 · cờ |
| 7 | sai hoa thường | `"skip"` | `skip` · không · −1,5 · ×0,7 | `skip` · `SAI_HOA_THUONG` · ×1,0 · cờ (W2: loại khỏi phiếu) |
| 8 | khoảng trắng | `" CHOT_HA"` | `' CHOT_HA'` · không · −1,5 · ×1,0 | y nguyên · `KHOANG_TRANG` · ×1,0 · cờ |
| 9 | khoảng trắng | `"CHOT_HA "` | `'CHOT_HA '` · không · −1,5 · ×1,0 | y nguyên · `KHOANG_TRANG` · ×1,0 · cờ |
| 10 | khoảng trắng | `"CHOT_HA\n"` | `'CHOT_HA\n'` · không · −1,5 · ×1,0 | y nguyên · `KHOANG_TRANG` · ×1,0 · cờ |
| 11 | lạ (có dấu) | `"CHỐT_HẠ"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 12 | lạ (dấu cách) | `"CHOT HA"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 13 | lạ (gạch ngang) | `"CHOT-HA"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 14 | lạ (đã gặp) | `"CHOT_1_SO"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 15 | lạ (đã gặp) | `"DE_XUAT"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 16 | lạ (đã gặp) | `"GỢI Ý"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 17 | lạ (đã gặp) | `"CHON_CAN_THAN"` | y nguyên · không · −1,5 · ×1,0 | y nguyên · `LA` · ×1,0 · cờ |
| 18 | rỗng | `""` | `''` · không · −1,5 · ×1,0 | `''` · `RONG` · ×1,0 · cờ |
| 19 | rỗng | `null` | `''` · không · −1,5 · ×1,0 | `''` · `RONG` · ×1,0 · cờ |
| 20 | thiếu | không có khoá `decision` | `UNKNOWN` · không · −1,5 · ×1,0 | `UNKNOWN` · `THIEU` · ×1,0 · cờ |
| 21 | sai kiểu | `["CHOT_HA"]` | `CHOT_HA` (nối, **im lặng**) · CÓ · −1,5 · bị hạ SKIP ×0,7 | `["CHOT_HA"]` · `SAI_KIEU` · không soát · ×1,0 · cờ |
| 22 | sai kiểu | `["CHOT_HA", "SKIP"]` | `CHOT_HA,SKIP` · không · −1,5 · ×1,0 | `["CHOT_HA", "SKIP"]` · `SAI_KIEU` · ×1,0 · cờ |
| 23 | sai kiểu | `1` | `'1'` · không · −1,5 · ×1,0 | `1` · `SAI_KIEU` · ×1,0 · cờ |
| 24 | `verdict` không phải object | `"verdict": "CHOT_HA"` | **`AttributeError: 'str' object has no attribute 'get'`** ⇒ lượt mất (dòng chẩn đoán rỗng) | số được lưu · nhãn `UNKNOWN` · `VERDICT_SAI_KIEU` · ×1,0 · cờ |

### 2.5 Phép kiểm cho đợt 0 — không gọi AI

1. **Ca thử đơn vị** 24 ca trên **mã mới** ra đúng cột SAU; trên **mã cũ** phải **trượt** ít nhất ca 5 · 6 · 7 · 21 · 24 (RM-15: cổng phải chứng minh chặn
   được). Chạy lại `thu_hop_dong_nhan_1512.py`: 4 nhãn hợp lệ ra đúng như cũ.
2. **Dump prompt** trước = sau (băm khớp) — đợt 0 không đổi chữ prompt.
3. **Phát lại FINAL 05 → 14/12** trên bản chép thư mục (dùng dòng `predictions` đã lưu): phiếu chỉ đổi ở dòng có cờ; không dòng cờ ⇒ bundle **giống hệt** (băm).
4. **Câu đếm chỉ đọc trên DB máy chủ trước khi cài** (đo trên nguồn production thật — RM-13): số dòng `verdict` ngoài 4 nhãn theo model × tháng; số dòng
   `verdict <> UPPER(TRIM(verdict))` có `UPPER(TRIM(verdict))` thuộc 4 nhãn (ca 5–10 đã xảy ra bao nhiêu lần); số dòng `analysis_text` có `verdict.decision`
   là danh sách hoặc số (`json_type`); số dòng chẩn đoán có lỗi `has no attribute 'get'`. Con số này cho biết W1 đổi bao nhiêu phiếu **trước** khi cài.

---

## 3. Đề xuất chia đợt

**Thứ tự:** đợt 0 → 1 → 2 → 3 → 4. Đợt sau chỉ bắt đầu khi đợt trước đã chạy tự nhiên **đủ ba miền** sau cài. Mỗi đợt một mã QD, một phiếu cài.

| đợt | gồm | loại | vì sao ở vị trí này |
|---|---|---|---|
| **0** | C-01 · C-12 bộ kiểm nhãn + C-02 ghi vết strength | C | đặt bộ kiểm **trước** khi đổi nhãn (đợt 2) để mọi biến thể mới đều bị bắt; ghi vết strength trước để có số «AI tự chấm» **trước** mọi đợt đổi |
| **1** | toàn bảng A-1 (+ T1/T2/T3 anh chọn cho A1-07) | A | mâu thuẫn chữ thuần — sửa trước để đợt 2 chỉ còn đúng biến nhãn / số phụ (phương án P1 của bản phản biện) |
| **2** | toàn bảng A-2 (tách A-2a / A-2b nếu anh muốn) | A | chạm phiếu FINAL trực tiếp (P2) |
| **3** | bảng B (B-01 · B-03 · B-04 · B-05 · B-06; B-02 không) | B | đổi dữ kiện (P3). B-01 là việc QD-094 đã duyệt mà mã chưa làm — vẫn tách khỏi đợt 1 vì là đổi khối dữ kiện |
| **4** | C-03 … C-06 thang Strength (+ B-02 nếu xét) | C | chưa trình — cần bản nháp thang trước (N2a / N2b) |

### Phép đối chứng trước khi cài — mỗi đợt

**Cách chạy chung (đợt 1–4):** môi trường cô lập = bản chép thư mục ứng dụng (như `fu525/dump_khop_bam.py`) — **không** ghi DB / vết production; dữ liệu ngày D
**cắt mọi dòng sau D** ở mọi bảng có cột ngày; kiểm bộ đệm câu trả lời không trả bản cũ (khoá model × miền × ngày); gọi hãng thật với **cùng model, cùng tham
số** như lượt chính thức. Đầu vào: 10 ngày 05 → 14/12 × 3 miền = 30 miền-ngày, mỗi miền-ngày 3 model ⇒ **90 lượt cho một lần chạy một bản prompt**.

- **Mức tối thiểu — 180 lượt / đợt:** prompt cũ 1 lần + prompt mới 1 lần.
- **Mức em khuyên — 360 lượt / đợt:** prompt cũ 2 lần + prompt mới 2 lần. Lý do: AI trả khác nhau giữa hai lần chạy **cùng** prompt; phải có nền dao động
  «cũ ↔ cũ» thì mới đọc được «cũ ↔ mới». Không có nền này thì mọi khác biệt đều có thể chỉ là dao động.
- **Phép này GỌI AI THẬT ⇒ cần anh duyệt mã QD** (QD-085 G1: mọi thử nghiệm mới cần mã QD; nếu anh coi đây là thử nghiệm thì khai thêm trong
  `docs/DANG_KY_THU_NGHIEM.json` có `owner_duyet` — cổng K4). Không phải thử nghiệm nâng tỉ lệ trúng; **không chấm trúng / trượt**.

| đợt | đối chứng trước khi cài | lượt AI | điểm dừng ghi trước khi chạy (thấy là không cài) |
|---|---|---|---|
| **0** | 24 ca thử + chạy lại `thu_hop_dong_nhan_1512.py` + phát lại FINAL + câu đếm DB (mục 2.5) | **0** | ca thử trên mã mới không đạt · bundle phát lại đổi ở dòng không có cờ |
| **1** | dump mới cả ba miền (K0/K1 + KD bảng A-1, 0 lượt AI) **rồi** chạy cũ/mới cùng đầu vào: so phân bố nhãn, strength AI tự chấm, tỉ lệ có số phụ, chữ confidence, tỉ lệ JSON hỏng / thiếu `main_number` | **180** (tối thiểu) · **360** (khuyên) | JSON hỏng hoặc thiếu `main_number` tăng · nhãn ngoài từ vựng tăng (đợt này **không** nhắm nhãn) · câu trả lời còn trích chữ đã xoá (`Diversity`, `numbers[0]`) |
| **2** | như đợt 1 + đếm tỉ lệ nhãn ngoài 4 nhãn (mục tiêu của đợt: về 0) · tỉ lệ số phụ biến thể · tỉ lệ số chính / phụ trùng số ví dụ (64 · 46 · 47 · 74 · 12 · 29) · phát lại FINAL bằng câu trả lời mới (0 lượt thêm) để đếm phiếu đổi hệ số · chạy lại `thu_hop_dong_nhan_1512.py` trên mã mới | **180** · **360** (+180 / +360 nếu tách A-2a / A-2b) | nhãn ngoài từ vựng **không** giảm · xuất hiện nhãn mới chưa có trong từ vựng · số phụ biến thể tăng · tỉ lệ trùng số ví dụ tăng · bẫy ngưỡng (`[RULES][V11222]`) |
| **3** | như đợt 1 + strength AI tự chấm theo từng miền (B-05 có thể đổi điểm) · đếm lời giải thích gọi khối «cùng thứ» là quy luật đã chứng minh. Mọi miền-ngày đều có prompt đổi (nhãn «cùng gốc» của B-05 in mỗi ngày) ⇒ chạy đủ 30 miền-ngày | **180** · **360** | lời giải thích dùng khối «cùng thứ» như quy luật · strength AI tự chấm lệch một chiều so với nền dao động |
| **4** | chưa trình — trước hết bản nháp thang + thử hợp đồng trên mã thật (0 lượt AI), sau đó đối chứng như đợt 1 | **180** · **360** | đặt khi trình bản nháp |
| **tổng** | | **720** (tối thiểu) · **1.440** (khuyên) | |

Về cỡ mẫu (RM-04): 90 câu mỗi bên ⇒ đối chứng dùng để **bắt hỏng lớn** (JSON hỏng, nhãn lạ mới, số trùng ví dụ, bẫy ngưỡng), **không** để kết luận bản
mới «tốt hơn». Khác biệt nhỏ ghi đúng chữ «chưa được phép kết luận».

### Mỗi đợt khi cài (đi cùng mã QD)

- **Phiếu cài 6 mục** (`PRJ-INSTALL-CHECKLIST-001`): quyền · giờ cấm · phép kiểm riêng từng thay đổi · điểm dừng · gỡ về · kiểm sau cài trên bản **đang phục vụ**.
- **Giờ cài** (QD-086 C7): ngoài 05:00–06:30 và 15:00–18:45 giờ VN, tránh phút :04–:06; đổi chữ prompt AI ⇒ cài sau 18:45, một lần khởi động lại, so PID.
- **Sau cài:** dump lại prompt **từ hàm đang phục vụ**, khớp băm với vết lượt thật đầu tiên; chạy lại `kiem_payload_1512.py` (K13) và cổng `_v11107`; băm 4 bảng
  khoá.
- **Đọc tiến 14 ngày, chỉ mô tả:** phân bố nhãn · strength AI tự chấm (khoá `_strength_chuoi.ai_tu_cham` từ đợt 0) và strength lưu · tỉ lệ số phụ / số phụ
  biến thể · chữ confidence — mỗi model, ~9 câu trả lời AI mỗi ngày; mấy ngày đầu ghi «chưa được phép kết luận». **Không** chấm trúng / trượt (QD-085 G1).

---

## 4. Anh cần chọn — mỗi mã một dòng

| mã | là gì | hiện nay | đổi gì | rủi ro | em khuyên |
|---|---|---|---|---|---|
| **W1 / W2** (đợt 0) | hệ số cho nhãn không hợp lệ | nhãn lạ ×1,0; `chot_ha` ×1,5 không qua guard | W1: ×1,0 + cờ · W2: loại khỏi phiếu | W1 đổi số ở ca hiếm (chưa thấy 01/08 → 05/12); W2 đổi ~70% phiếu claude | **W1** |
| **T1 / T2 / T3** (đợt 1) | cách ghi trần confidence MB | câu %, không model nào ghi % | T2: «tối đa TRUNG BÌNH» · T3: T2 + ghi gốc số cũ · T1: giữ | chạm điều anh GIỮ ở QD-094 | **T2** |
| **#15 B / A** | lỗi «khối ĐIỀU KIỆN có giải nguồn» | khối không có dòng đó | B: thêm dòng (QD-094 THÊM) ở đợt 3 · A: sửa con trỏ ở đợt 1 | A trái vế THÊM của QD-094 | **B** |
| **N-i / N-ii** (đợt 2) | dòng khoá nhãn `decision` | không có; claude tự đặt nhãn 22/30 câu | N-i: luôn `CHOT_HA`, guard tự hạ · N-ii: `CHOT_HA` hoặc `SKIP` do AI chọn | N-ii trao cho AI thêm một kênh tự hạ phiếu theo điểm tự chấm (chưa kiểm chứng), và là hành vi mới cho cả ba model (05 → 14/12 không model nào tự trả SKIP) | **N-i** (đổi ít hơn) |
| **A-2 gộp / tách** | một hay hai lượt cài cho nhãn và số phụ | — | tách: thêm 180 / 360 lượt AI | gộp: không thấy riêng tác động từng biến | anh quyết |
| **L1 / L2 / L3** (đợt 3) | lịch sử đài hôm nay | 3 kỳ gần nhất mọi thứ, nhãn «theo thứ» | L1: sửa nhãn · L2: chỉ cùng thứ · L3: hai khối | L2 bỏ mất kỳ gần khác thứ; L3 dài thêm 133 → 168 ký tự | **L3** |
| **180 / 360** | số lượt AI mỗi lần đối chứng | — | 360 có nền dao động cũ ↔ cũ | 180 không tách được dao động khỏi tác động | **360** |

**Trả lời gọn mẫu:** «đợt 0 W1 · đợt 1 T2 · #15 B · N-i · A-2 gộp · L3 · đối chứng 360» — hoặc «giữ nguyên» — hoặc nêu mã từng phần.

---

## Phụ lục — script thử nhãn lạ (đã chạy 15/12 trên máy dev; không mạng, không DB, không AI)

Kết quả ở mục 2.4 (cột HIỆN NAY). Chỉ in ra màn hình, không ghi tệp. Chạy: `python thu_nhan_la.py` (đặt ở thư mục bất kỳ; đường dẫn kho ghi cứng).

```python
# -*- coding: utf-8 -*-
import sys, textwrap
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
BE = Path(r"web\backend")
sys.path.insert(0, str(BE))

def lay_to_str():  # cắt nguyên văn _to_str từ scheduler.py
    s = (BE / "scheduler.py").read_text(encoding="utf-8")
    i = s.index("            def _to_str(val, default=''):\n")
    j = s.index("            strength_score = float(", i)
    ns = {}; exec(compile(textwrap.dedent(s[i:j]), "scheduler.py:_to_str", "exec"), ns)
    return ns["_to_str"]

def lay_trong_so():  # cắt khối «# Verdict weight» của generate_final_bundle
    src = (BE / "main.py").read_text(encoding="utf-8")
    a = src.index("def generate_final_bundle(")
    i = src.index("        # Verdict weight\n", a); j = src.index("        # Lane-aware fusion weights.", i)
    ham = "def _tw(verdict, bt_info, wr_pct):\n" + textwrap.indent(textwrap.dedent(src[i:j]), "    ") + "    return verdict_weight\n"
    ns = {}; exec(compile(ham, "main.py[Verdict weight]", "exec"), ns)
    return ns["_tw"]

import prediction_guard as G
to_str, tw = lay_to_str(), lay_trong_so()
G.get_model_rolling_wr = lambda ai_model, target_region=None, days=14: 45.0
G.get_region_backtest_coverage = lambda target_region: 50.0
G.get_region_ev_score = lambda target_region: None
G._get_min_strength_for_chot = lambda target_region=None: 6.0
trung = {"v": []}
G.get_existing_predictions_numbers = lambda date_str, target_region: trung["v"]
CA = [{"decision": x} for x in ("CHOT_HA", "CHOT", "SKIP", "BO_QUA", "chot_ha", "Chot_Ha", "skip", " CHOT_HA", "CHOT_HA ", "CHOT_HA\n",
      "CHỐT_HẠ", "CHOT HA", "CHOT-HA", "CHOT_1_SO", "DE_XUAT", "GỢI Ý", "CHON_CAN_THAN", "", None)] + \
     [{}, {"decision": ["CHOT_HA"]}, {"decision": ["CHOT_HA", "SKIP"]}, {"decision": 1}, "CHOT_HA"]
for verdict in CA:
    try:
        gv = to_str(verdict.get("decision", "UNKNOWN"))
    except AttributeError as e:
        print(repr(verdict), "LỖI", e); continue
    trung["v"] = []
    v, _, canh, _ = G.apply_prediction_guard("claude-opus-4-6", "MN", "2026-12-14", ["64"], gv, "thu", strength_score=5.0)
    trung["v"] = ["64"] * 10
    _, _, _, adj = G.apply_prediction_guard("claude-opus-4-6", "MN", "2026-12-14", ["64"], gv, "thu", strength_score=7.0)
    print(repr(verdict), "| lưu", repr(v), "| soát", v != gv or any("Guard" in c or "SKIP" in c for c in canh),
          "| CONV", adj, "| hệ số ×", tw((v or "").upper(), {"bt_rate": 20}, 45.0))
```
