# CONVERSATION_CONTEXT V11353 — 14/12/2026 tối

## Lời owner (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của agent dán lại.
- **Agent hiểu:** làm tiếp các mục mẹ agent tự làm được, theo hạn. FU-496: V11348 tab «Hiệu quả» · V11349 a3b · V11350 v2-11 · V11351 G3 · V11352 F · bản này khung v2-3.
- **Phạm vi QD-101:** dựng bộ ảnh nằm trong «ĐƯỢC LÀM». Đổi số và cài giao diện khi chưa có ảnh duyệt nằm trong «CHƯA ĐƯỢC».
- **Bài học cũ áp vào bản này:** 05/12 23:01:17 owner *"Xem thêm dùm anh nhé em"* kèm bài phân tích chỉ ra lỗi FU-523 bản 1 (nhãn «đã dừng» suy từ tuổi dữ liệu) — V11285 ghi nhận.
- Không có câu owner nào khác trong phiên sau 19:43.

## Agent đã làm gì

1. Đóng V11352 trước (kho công khai 2 lượt đẩy · kho riêng 1 commit, cổng báo cáo ① 387/426 + 39 miễn trừ · ② 1/1), rồi vào khung v2-3 theo kế hoạch bộ ảnh.
2. Đọc chuỗi chặn khối luật MB trong prompt: `gpt_analyzer.py:903` (`_GO_MB_RULE_STACK_14B = True`) · `:5124-5140` (Section 7.9 chỉ bơm khi MB + cờ `.env` + không chặn). Đọc lịch job luật `scheduler.py:361-367` · `:9230-9310` (`QD095_DUNG_JOB_LUAT = True`).
3. Đọc thẻ trang (`du-doan-test.html:3158-3229`) và hai hàm backend (`main.py:14983` MN/MT · `:15162` MB) — MB ghi cứng `live_official: True`; MN/MT có nhãn G4 «⏸ đã dừng theo QD-085» nằm trên dòng lịch «xếp hạng rules 20:35 … lượt đo MN 05:00 · MT 16:50».
4. Tra mốc dừng: crontab đã lưu 02/12 (`_v10707` chú thích từ V10919 01/08 · `_v10708` chú thích «V11204 DỪNG 27/11 (1B, QD-083)») · sổ: OD-20260801-B · QD-083 khoản C (1B–1J) · QD-094 · QD-095.
5. Soát người đọc trường (§60.2) — gặp đề xuất cũ FU-523 (b) ngày 05/12 cho đúng thẻ này (`de_xuat_gop/de_xuat_sua.py`, chưa cài). Dùng lại phần sự thật (kiểm lại), viết lại phần nhãn theo ba trạng thái.
6. `so_sha_trang.py`: 5 tệp kho = máy chủ.
7. `de_xuat_v2_3.py` — hàm `_trang_thai_doctrine` + sửa 2 hàm thẻ (main.py 5 chỗ) · du-doan-test.html 9 chỗ. K1–K5 đạt trước khi có dữ liệu thật (sau hai lần sửa phép kiểm — mục dưới).
8. `doc_du_lieu_v2_3.py` (kho riêng) — chạy nguyên hai hàm route trên bản chép máy chủ (mã cũ | mã đã vá) 23:17 + đọc chỉ-đọc ngày cuối bảng luật / lượt A/B / crontab / môi trường tiến trình. Kết quả khớp mọi mốc.
9. Chạy lại script trace của V11269 cho ngày 14/12: 9/9 lượt AI chính thức `CONTEXT_ONLY_V2` (MB 3/3, gói 692 ký tự) — bằng chứng tầng chạy thật cho câu «doctrine MB không còn trong số chính thức».
10. K6 với payload thật đạt. `anh_v2_3.py` (kho riêng) — ảnh TRƯỚC | SAU ba miền; ảnh đầu cắt đáy ⇒ tăng chiều cao, xem lại.
11. Cập nhật `KE_HOACH_BO_ANH.md`; `ghi_tai_lieu_v11353.py` chạy khô, rồi `--ghi`.

## Vấp ở đâu

- **Gặp đề xuất cũ FU-523 (b) giữa chừng** — đúng ra phải tra kế hoạch + sổ theo dõi theo từ khoá thẻ trước khi đào (A54). Không mất kết quả: sự thật đo lại khớp bản 1.
- **K2 lần đầu 18/19** — phép kiểm đòi chữ «ImportError», máy báo `ModuleNotFoundError` (lớp con) ⇒ sửa điều kiện của phép, hàm không đổi.
- **K3 lần đầu 15/16** — payload đối chứng «backend cũ» dựng sai `live_official: False` (backend cũ luôn `True`) ⇒ sửa payload.
- **Ảnh đầu cắt đáy thẻ MT** — tăng chiều cao chụp.
- **`MB_PROMPT_DOCTRINE_ENABLE` không có trong môi trường khởi động của tiến trình** — có thể nạp từ `.env` lúc chạy, nên không dùng làm căn cứ.

- **Script ghi tài liệu: điều kiện tự kiểm quá chặt** — bước ghép khối FU-496 mới vào `ghi_tai_lieu_v11353.py` đòi tệp không còn chữ «V11352», nhưng khối mới nhắc đúng V11352 (lịch sử khung F) ⇒ bỏ điều kiện đó, soát bằng mắt các dòng còn «V11352» (3 dòng, đều là lịch sử khung F), rồi chạy khô.
- **Cổng cửa sổ chọn (luật PRJ-SELECTION-WINDOW, `_v11088`) bắt báo cáo** — `MINED_RULES_MODE` (dòng 47, mục 3.3) khớp dấu hiệu «mined_rules», và trong 45 dòng sau có số A/B cũ «Δ −7,7pp)» ở mục 3.5. Câu vốn ghi «chưa được phép kết luận», nhưng soát lại thấy hai lỗi thật: ghi ngày sai «lượt đo đã dừng 30/07–01/08» (lượt đo chạy MN 11/06→01/08 · MT 11/06→30/07; 30/07 và 01/08 là ngày dừng), và chưa nói rõ đây là **một** cửa sổ đo tiến, không có vế ngoài mẫu. Đã sửa câu theo đúng hai điểm đó và dẫn chỗ có đủ bộ (RM-18 · V11073). Không sửa cổng, không sửa sổ cổng.

## Kết quả cổng (chạy 14/12 sau khi ghi tài liệu)

| phép | kết quả |
|---|---|
| so băm trang đang phục vụ | 5 tệp KHỚP |
| đọc dữ liệu trên bản chép máy chủ | `DOC_DU_LIEU_V2_3=XONG` lúc 23:17 · bản chép đã xoá |
| trace production 14/12 | `KQ_TRACE_20261214=DAT` |
| `de_xuat_v2_3.py` | `DE_XUAT_V2_3=AP_DUOC` (K1–K6) |
| `anh_v2_3.py` | ảnh TRƯỚC \| SAU ba miền đã dựng và đã xem |
| `ghi_tai_lieu_v11353.py --ghi` | XONG 23:25 — `governance_seq` 665 · 6 mục treo · 0 quá hạn · K1 QD-101 đạt |
| `_v11062_nang_version.py --kiem` | ĐẠT |
| `_v11027_so_muc_quan_tri.py` | không mất mục |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không mục nào trôi; 1 phép chưa kết luận được vì bản DB ở máy dev cũ (RM-01, như các phiên trước) |
| `_v11085` · `_v11088` (`--tep`) | bản ngữ cảnh + `de_xuat_v2_3.py`: SẠCH ngay. Báo cáo: `_v11088` bắt dòng 47 (mục 3.3, kéo theo số A/B cũ ở mục 3.5) ⇒ sửa câu 3.5 ⇒ SẠCH |
| bản công khai — so riêng ↔ công khai | lượt đầu bộ lọc che bước 5 mục 5 (tên hàm chép của sqlite3 trùng một chữ trong danh sách chỉ-kho-riêng) ⇒ viết lại thành «hàm chép trực tuyến của sqlite3»; còn đúng 1 dòng che có chủ ý (một hàng theo dõi về an toàn máy chủ ở mục 9). Hai cổng `--tep` chạy lại trên bản công khai: SẠCH |
| `_v10921_report_gate.py` ① sau khi đẩy | 388/427 bản đạt + 39 bản nợ di sản miễn trừ (QD-075 k7 · QD-086 C8) |
| `_v10921_report_gate.py V11353` ② sau khi đẩy | 1/1 đạt — đủ 9 phần, đã commit, evidence 3 tệp |

Bằng chứng công khai: `anh_v2_3.png` · `de_xuat_v2_3.py` · `trace_v2_3_20261214_out.txt`. Chỉ ở kho riêng: script đọc bản chép máy chủ (`doc_du_lieu_v2_3.py`), dữ liệu đọc được (`du_lieu_v2_3.json`), script dựng ảnh và trang HTML dựng ảnh (đường dẫn ổ đĩa máy dev), script ghi tài liệu.
