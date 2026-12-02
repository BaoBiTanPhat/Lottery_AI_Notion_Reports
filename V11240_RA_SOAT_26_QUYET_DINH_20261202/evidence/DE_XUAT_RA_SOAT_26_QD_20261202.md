# Đề xuất rà 26 quyết định tới hạn rà soát — V11240 · 02/12/2026 (CHƯA sửa sổ — chờ owner xác nhận)

> Briefing đầu phiên báo «70 quyết định đang có hiệu lực · 26 tới hạn rà soát». Sổ quyết định là của owner: §56 — quyết định cũ hơn 30 ngày phải xin
> xác nhận; QD-066 (2) — việc dọn sổ «để lâu cho rõ, cấm clear vội». Bảng dưới chỉ ĐỀ XUẤT, mỗi dòng kèm căn cứ; owner xác nhận dòng nào thì agent
> ghi dòng đó vào `docs/OWNER_DECISION_LEDGER.json` (trường `thay_boi` / `thay_boi_mot_phan` / `ngay_ra_soat`, RM-19).
> Nguồn: `docs/OWNER_DECISION_LEDGER.json` (đọc 02/12 ~13:55) · `_v10920_session_start.py` mục tới hạn · mã + PLAYBOOK §1 «Nhịp ngày HIỆN HÀNH».

## A. Đề xuất ĐÓNG — đã thi hành xong hoặc đã bị quyết định sau thay (owner chỉ cần «đồng ý nhóm A»)

| QD | nội dung (rút gọn) | hạn rà | tình trạng thật · căn cứ | đề xuất |
|---|---|---|---|---|
| QD-022 | giãn 9 mục đáo hạn 10/08 sang 05→09/08 | 10/08 | lịch một lần, đã qua; chế độ quá hạn nay do QD-066 / QD-071 nắm | đóng — thay bởi QD-071 |
| QD-024 | việc một lần 04/08 (chấm ngày · ghép lane Nghiệm Thu · kế hoạch) | 11/08 | đã làm; lane Nghiệm Thu dừng ở G4 (QD-089) | đóng — thay bởi QD-089 |
| QD-026 | kiểm đầu ngày + deploy C22 ngày 05/08 | 12/08 | đã làm (C22 vào `_v10900`) | đóng — đã thi hành |
| QD-028 | gộp bốn chỗ chọn số trên /du-doan-test, hiệu chỉnh so sánh bội | 19/08 | /du-doan-test thành trang lưu trữ ở G4 (QD-089) | đóng — thay bởi QD-089 |
| QD-032 | đo A2/A3 trên bảng A/B, canh bundle làm bù | 06/09 | phép đo một lần; máy đo đã dừng (QD-085 G2) | đóng — đã thi hành / thay bởi QD-085 |
| QD-034 | `main.py` đọc `v_final_bundles_that` thay `final_bundles` | 06/09 | đã thi hành — `main.py:1707` | đóng — đã thi hành |
| QD-035 | khung cấm deploy 03:45–06:00 + 15:30–18:15 | 06/09 | thay bởi QD-036 rồi QD-086 C7 (05:00–06:30 + 15:00–18:45) | đóng — thay bởi QD-086 C7 |
| QD-036 | dời lịch sinh số MN sang 15:00; khung cấm 15:00–18:45 | 06/09 | QD-086 C7: «việc dời lịch sinh số MN sang 15:00 (QD-036) ghi là KHÔNG thi hành»; khung cấm giữ ở C7 | đóng — thay bởi QD-086 C7 |
| QD-039 | M4: tách bảng đánh giá luật CHAM_NGUOC / DO_TIEN / MO_COI + bảng luật giả | 06/09 | đã thi hành; luật lưu trữ (QD-085 G1); `DO_TIEN` gắn lại ở V11195 | đóng — đã thi hành |
| OD-20260801-B | cho 6 lane hết hạn đo nghỉ | 08/08 | mọi lane dừng ở G4 (QD-089) | đóng — thay bởi QD-089 |
| OD-20260803-B | báo «LỠ HẠN» khi lane Nghiệm Thu chưa có output qua mốc FINAL | 10/08 | lane Nghiệm Thu dừng ở G4 | đóng — thay bởi QD-089 |
| QD-015 | MT bạch thủ bằng riêng random-forest trên luồng bóng | 08/08 | thử nghiệm nâng trúng — QD-085 G1 đóng hẳn mục tiêu | đóng — thay bởi QD-085 G1 (RM-19) |
| QD-016 | luồng bóng bỏ lệnh bắt buộc chọn từ RULES-FIRST | 08/08 | V11014 đã bỏ ép chọn ngay trên official (`gpt_analyzer.py:4452`) | đóng — đã thi hành rộng hơn (V11014) |
| QD-017 | A/B hai prompt trên CÙNG model ≥ 14 ngày | 08/08 | thử nghiệm — QD-085 G1 (A/B mới cần mã QD, cổng K4) | đóng — thay bởi QD-085 G1 (RM-19) |
| QD-018 | ba bước tuần tự, mỗi bước đo 7–14 ngày | 09/08 | bước tắt tối ưu trọng số đã làm (QD-086 C6); phần đo còn lại là thử nghiệm — QD-085 G1 | đóng — thay một phần bởi QD-085 G1 · QD-086 C6 (RM-19) |

## B. Đề xuất GIỮ — luật đứng hoặc còn hiệu lực, đặt hạn rà mới

| QD | nội dung (rút gọn) | hạn rà cũ | đề xuất hạn rà mới · lý do |
|---|---|---|---|
| OD-20260801-A | tắt 5 lớp ghi đè, giữ V10640 MN | 31/08 | **26/02/2027** — đúng mốc QD-081 6c tự đặt («xem lại 2027-02-26»); số căn cứ đã rút lại theo nháy (RL-072, cùng chiều) |
| QD-025 | luật cắt model an toàn §59 ở các mặt quy tắc | 12/08 | luật đứng — đề xuất ghi «luật đứng, không hạn» (như QD-054 làm với 5 mục FU) |
| QD-030 | agent là người ghi duy nhất của dự án | 04/09 | luật đứng — «không hạn» |
| QD-031 | bộ chống nhìn trước phủ `final_bundles` + `predictions`, nhãn LATE_FREEZE | 06/09 | đã thi hành, chạy 14:45 mỗi ngày (`no_lookahead_audit`); luật đứng — «không hạn» |
| QD-033 | view `v_final_bundles_that` / `v_final_bundles_lam_bu` thay vì ghi cột | 06/09 | đã thi hành (QD-034 dùng); thiết kế đứng — «không hạn» |
| QD-038 | giữ học lại hằng tuần + một bản đóng băng đối chứng | 06/11 | học lại vẫn chạy CN 02:00; phép so đóng băng / học lại là FU-285 (BLOCKED, hạn 15/12) ⇒ hạn rà mới **15/12** cùng FU-285 |

## C. Cần owner quyết (không đủ căn cứ để đề xuất đóng)

| QD | nội dung (rút gọn) | vì sao phải hỏi |
|---|---|---|
| QD-041 | gia hạn đóng băng tới 21/08, thêm `gpt_analyzer.py` vào phạm vi | hạn đã qua; đóng băng đường dự đoán nay do QD-084 k4 nắm (rộng hơn) — đóng QD-041 và ghi «thay bởi QD-084 k4»? |
| QD-020 | khởi động dự đoán khi đầu vào đủ + verify; AI chạy cuốn chiếu 5 con, model tốt chạy trước | đội AI nay chỉ 3 model (QD-087) — vế «cuốn chiếu 5 con» hết đối tượng; vế «chờ đầu vào đủ» còn đúng? giữ phần nào? |
| QD-037 | gỡ TẠM gan / nóng / lạnh khỏi prompt | đã gỡ phần lớn (V11001 · V11033), nhưng prompt còn khối «TOP 5 GỢI Ý … Gan» (FU-337, câu hỏi 1 trong 13) — quyết cùng FU-337 |
| QD-023 | (hạ tầng máy chủ — chi tiết ở kho riêng) | gắn với FU-267 (cửa sổ bảo trì) và QD-086 C13 «chưa làm lúc này» — giữ hạn rà tới khi owner mở C13? |

## Sau khi owner xác nhận

Agent ghi từng dòng vào sổ (nhóm A: `trang_thai` → `SUPERSEDED_BY_…` hoặc ghi chú «đã thi hành» + `thay_boi`; nhóm B: `ngay_ra_soat` mới / «luật đứng»),
chạy `_v10920_decision_ledger.py` (mong: 0 TRÔI, số «tới hạn rà soát» giảm đúng số dòng đã xử), commit + báo cáo công khai.
