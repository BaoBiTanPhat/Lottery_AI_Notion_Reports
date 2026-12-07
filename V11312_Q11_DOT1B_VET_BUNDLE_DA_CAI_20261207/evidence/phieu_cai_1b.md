# Phiếu cài — Q11 nhóm A đợt 1b (FU-535 mục 5 · Q12 C6 (a) · QD-099 (g)) — `main.py` + `gpt_analyzer.py` (chỉ vết bundle / chú thích)

> PRJ-INSTALL-CHECKLIST-001 (QD-097): đủ 6 mục TRƯỚC khi cài. Bộ cài: `cai_q11_dot1b.py` (kiểm trước · `--cai` · `--sau-cai` · `--go-ve`).
> Căn cứ: chỉ thị owner chuyển 07/12 ~11:13 (QD-099 (g)): «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau,
> thực hiện theo gate hiện hành.»

## Thay đổi

| mục | tệp | trước → sau | đổi 5 thẻ FINAL? |
|---|---|---|---|
| 5a (4.29 · FU-429) | main.py | ngày GHI ĐÈ bạch thủ (V10640 MN; V10767 / V10789 / V10790 đang tắt): vết `top1_reason` · `top2_reason` · danh sách rơi · `near_miss_anti_trap` tả hạng 1 theo điểm ⇒ nay tả bạch thủ THẬT + «GHI ĐÈ: hạng 1 theo điểm là … — <căn cứ>»; ngày thường không đổi | không |
| 5b (4.29) | main.py | nguồn giải trong vết gộp từ MỌI dòng có reasoning_json của miền-ngày ⇒ chỉ từ các dòng bundle đã dùng (official + đủ điều kiện ra số) | không |
| 5c (4.12) | main.py | `lane_fusion_policy` thêm `so_phieu_theo_he_so_lan` (số phiếu thật được áp từng hệ số làn); nhãn ×1,15 GIỮ (nhánh mã còn) | không |
| C6a (Q12) | gpt_analyzer.py | docstring `_call_gemini` «thinking_budget=0 disables thinking» (không khớp mã) ⇒ chú thích đúng mã | không (chỉ chú thích) |

sha (bỏ CR): main.py `849ae5250dea308a` → `245d0219cacf240e` · gpt_analyzer.py `f2ed698daee89e21` → `cd6cd51e9d393f52` (gốc = bản đợt 1a đang phục vụ).

## 1. Quyền

Đổi đúng 2 tệp mã; không đổi route, không đổi quyền; không thêm lệnh ghi DB (câu đọc nguồn giải thêm điều kiện `id IN (…)` — vẫn chỉ đọc). Khách chưa đăng
nhập vẫn 401 ở `/choi` và bảng vốn — bộ cài kiểm trước và sau.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Không cài 05:00–06:30 · 15:00–18:45 · phút :04–:06 + tránh 19:58–20:30. Không đổi 5 thẻ ⇒ không ràng «chỉ sau 18:45». Bộ cài tự từ chối trong khung cấm.

## 3. Phép kiểm riêng từng thay đổi (RM-15)

- C6a (chỉ chú thích): phép tĩnh «bỏ docstring + print ⇒ cây cú pháp giống hệt» — `dung_ban_sua_dot1b.py` DUNG_Q11_DOT1B=DAT.
- 5a · 5b · 5c: phép chạy `thu_dot1b.py` — phát lại `generate_final_bundle` trên hai bản chép cùng ảnh chụp DB: 14 ca (9 lượt thường 05–07/12 × 3 miền ·
  3 ngày MN từng ghi đè 07/11 · 11/11 · 14/11 · 1 ca ép ghi đè) ⇒ **5 thẻ giống từng byte ở cả 14 ca**; vết chỉ khác ở trường dự kiến; ca ghi đè: top1 tả
  bạch thủ thật; ca thường: 4 trường vết top1/top2/rơi/near_miss giống hệt. THU_Q11_DOT1B=DAT · 0 ca lệch. Thử chặn: bản cấy lỗi (hệ số làn MT 0,95 →
  0,96) bị bắt 3 ca (2 ca đổi cả 5 thẻ) — THU_CHAN_THU_Q11_DOT1B=DAT.

## 4. Điểm dừng

Bộ cài DỪNG và gỡ về nếu: sha tệp máy chủ lạ trước cài · tải lên / py_compile lỗi · dịch vụ không lên trong 3 phút · Traceback trong 3 phút đầu · PID không đổi ·
«Added job» ≠ 19 · khách không còn 401 · có dòng predictions / final_bundles mới cho ngày cài sau khởi động lại · nội dung dòng cũ 4 bảng khoá lệch.
Sau cài, bundle thật đầu tiên có Traceback từ `generate_final_bundle` hoặc 5 thẻ bất thường ⇒ gỡ về ngay.

## 5. Gỡ về

Bộ cài giữ bản cũ của từng tệp trên máy chủ (đuôi `.pre_q11_dot1b_<giờ>`). Lệnh trả lại + khởi động lại + so sha/PID — dòng dưới (kho riêng). ~1 phút.

`python docs/phien_20261206/q10_q11/q11_dot1/cai_q11_dot1b.py --go-ve`

## 6. Kiểm sau cài (trên thứ đang phục vụ)

Ngay sau cài (bộ cài): sha 2 tệp máy chủ = bản sửa · PID đổi · 19 job · 0 Traceback · health 200 · khách 401 · 0 dòng predictions / final_bundles mới ·
dòng cũ 4 bảng khoá giữ nguyên. Chạy tự nhiên (`kiem_tu_nhien_q11_dot1b.py <ngày>` sau bundle thật đầu tiên): vết bundle mới có `so_phieu_theo_he_so_lan`
(tổng = số model chấm) · nguồn giải gộp từ ≤ số dòng đội · ngày ghi đè: `top1_reason` tả bạch thủ thật + «GHI ĐÈ» · 0 Traceback. Báo riêng «đã cài» /
«đã chạy tự nhiên».
