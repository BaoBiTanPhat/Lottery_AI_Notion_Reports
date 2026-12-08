# Phiếu cài — ĐỢT TỐI 08/12/2026: Q11 đợt 2 (mục 9 · 15) + Q12 C2 · C3 (a) — 4 tệp, một lần khởi động lại

> PRJ-INSTALL-CHECKLIST-001 (QD-097): đủ 6 mục TRƯỚC khi cài. Bộ cài: `cai_dot_toi.py` (kiểm trước · `--cai` · `--sau-cai` · `--go-ve`).
> Căn cứ: chỉ thị owner chuyển 07/12 ~11:13 (QD-099): Q11 «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau,
> thực hiện theo gate hiện hành.» · Q12 «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; …» — nhóm C
> «làm được theo nguyên tắc» (Q12_BAN4.md mục 5).

## Thay đổi

| mục | tệp | trước → sau | loại | đổi số / chấm / quyền? |
|---|---|---|---|---|
| Q11-9 (bản đồ 1.21) | scheduler.py | vết smart-ensemble ghi «Meta→ · LSTM→» + log «Meta= · LSTM=» cho MỌI cặp ML ⇒ ghi tên cặp THẬT; analysis_text THÊM `cap_ml` (khoá `meta_numbers` / `lstm_numbers` GIỮ — bộ đọc `_v11137_d30_lane`) | vết / nhãn | không |
| Q11-15 (bản đồ 1.30) | scheduler.py | nhật ký VERIFY_DEFERRED / DOWNSTREAM_BLOCKED nói «H2 sẽ cào lại + dò lúc T+20 phút» (H2 nghỉ từ V17.11) ⇒ nói đúng ở CẢ BA miền (RM-07) | nhật ký | không |
| C3a (RL-111) | gpt_analyzer.py | chú thích «VÂN TAY PHỦ TRỌN PAYLOAD gửi đi» ⇒ độ phủ thật của băm (không phủ câu đuôi theo hãng + tham số gọi) | chú thích | không |
| C2a | _v10979_early_block.py | chú thích «phép C10 canh việc này» (C10 so FREEZE_MARKS, không so HAN) ⇒ trỏ phép C27 | chú thích | không |
| C2b | _v10900_consistency_guard.py | thêm phép C27: 4 bản chép hạn output trong tệp lớn (GA `_HAN_CHOT_THUAN` · main `REGION_OFFICIAL_DUE_HHMM` · scheduler `_V11210_HAN_OUTPUT` · early_block `HAN`) đọc bằng AST, so mốc FINAL | phép tự kiểm (cron 18:05, chỉ đọc) | không |

sha (bỏ CR): scheduler.py `520352c9c1fc068f` → `d22966be1484e0ba` · gpt_analyzer.py `cd6cd51e9d393f52` → `86abf4e39358e95b` · _v10979_early_block.py
`b6ca1f44f0c2b4dd` → `5ec0f3834c79fa3e` · _v10900_consistency_guard.py `cd53663d6b4802c5` → `e4b3949c666fc349` (gốc = bản đang phục vụ, kho = máy chủ 4/4).

## 1. Quyền

Đổi đúng 4 tệp mã; không đổi route, không đổi quyền, không thêm lệnh ghi DB (C27 chỉ đọc mã nguồn; smart-ensemble ghi thêm MỘT khoá vào analysis_text của
dòng nó vốn ghi). Khách chưa đăng nhập vẫn 401 ở `/choi` và bảng vốn — bộ cài kiểm trước và sau.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Không cài 05:00–06:30 · 15:00–18:45 · phút :04–:06 + tránh 19:58–20:30. Điều kiện riêng: `scheduler.py` (cùng tệp Q3 K1b) chỉ cài SAU khi Q3 chạy tự nhiên ĐẠT
cả MB (lượt `rerun_post_mt` ~17:35) ⇒ thực tế sau 18:45. Bộ cài tự từ chối trong khung cấm / khi thiếu kết quả Q3 MB.

## 3. Phép kiểm riêng từng thay đổi (RM-15)

- C3a · C2a (chú thích) · Q11-15 (nhật ký): phép tĩnh «bỏ docstring + print + `_add_log` ⇒ cây cú pháp giống hệt» — `dung_ban_sua_toi.py` DUNG_TOI_0812=DAT.
- C2b: `thu_c27.py` — bản sạch 4/4 = mốc FINAL; cấy 4 kiểu lỗi (lệch giờ GA · gán hai lần main · đổi tên hằng scheduler · lệch giờ early_block) ⇒ C27 LỆCH 4/4;
  `run_checks()` bản gốc vs staging: mọi dòng khác GIỐNG HỆT, thêm đúng 1 dòng C27 OK — THU_C27=DAT.
- Q11-9: `thu_toi_sch.py` — phát lại `_run_smart_ensemble_inner` / `_run_smart_ml_ensemble_inner` trên bản chép (đầu vào = danh sách đã lưu từng ngày):
  bản gốc tất định (chạy 2 lần giống hệt) · bản sửa: số · strength · verdict giống hệt, analysis_text giống hệt ngoài `cap_ml`, lý do giống hệt ngoài tên cặp,
  `cap_ml` = cặp đã lưu · bản cấy lỗi (đảo nhãn) bị bắt — THU_TOI_SCH=DAT (chạy sau đồng bộ DB 08/12).

## 4. Điểm dừng

Bộ cài DỪNG và gỡ về nếu: sha tệp máy chủ lạ trước cài · tải lên / py_compile lỗi · dịch vụ không lên trong 3 phút · Traceback trong 3 phút đầu · PID không đổi ·
«Added job» ≠ 19 · khách không còn 401 · có dòng predictions / final_bundles mới cho ngày cài sau khởi động lại · nội dung dòng cũ 4 bảng khoá lệch.
Sau cài: lượt smart-ensemble thật đầu tiên (05:00 09/12) có Traceback / thiếu dòng, hoặc bộ tự kiểm 18:05 09/12 lỗi / C27 LOI ⇒ gỡ về ngay.

## 5. Gỡ về

Bộ cài giữ bản cũ của từng tệp trên máy chủ (đuôi `.pre_dot_toi_0812_<giờ>`). Lệnh trả lại 4 tệp + khởi động lại + so sha/PID — dòng dưới (kho riêng). ~1 phút.

`python docs/phien_20261206/dot_toi_0812/cai_dot_toi.py --go-ve`

## 6. Kiểm sau cài (trên thứ đang phục vụ)

Ngay sau cài (bộ cài): sha 4 tệp máy chủ = bản sửa · PID đổi · 19 job · 0 Traceback · health 200 · khách 401 · 0 dòng predictions / final_bundles mới · dòng cũ
4 bảng khoá giữ nguyên. Chạy tự nhiên: smart-ensemble 05:00 09/12 — mọi dòng có `cap_ml` = `models_used` (tên DB) · bộ tự kiểm 18:05 09/12 — có dòng C27 trạng
thái OK, tổng 27 phép · nhật ký VERIFY_DEFERRED chỉ hiện khi cổng đủ đài không đạt (hiếm) — phép tĩnh đã chứng minh nhánh không đổi. Báo riêng «đã cài» /
«đã chạy tự nhiên».
