# V11272 — QD-095: dừng job luật + bộ canh _v10648 (A) · combo PHASE 3c luật tay sau cổng 14b (C1) — đã cài 04/12

> Phiên: 04/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** (mã + crontab đang chạy trên máy chủ, đọc lại) · hành vi lịch
> job **RUNTIME_PROVEN** ở lượt khởi động (journal: 19 job, 0 job luật) · kiểm sống ngày đầu 05/12 (FU-520). Không đổi số chính thức.

## 1. Tóm tắt

QD-095 (A) + (C1) đã cài — 5 lịch job luật + crontab `_v10648` dừng, bảng luật đóng băng; combo PHASE 3c luật tay sau cổng 14b; cài 21:44 04/12 (một lần khởi động lại): PID 2522555 → 2536965 · «Added job» 19 (24 − 5; job luật 0) · dòng «DỪNG — QD-095 (A)» 3 · Traceback 0 · admin ⇒ 401.

- Giao diện (nhãn «Manual Rules» · bảng luật «đóng băng») chưa đổi — chờ owner duyệt ảnh (QD-086 C4) — FU-521.
- Owner xác nhận giữ hai phép kiểm đã đổi theo giai đoạn: QD-044 · QD-046 (`owner_xac_nhan` trong sổ quyết định).

## 2. Owner yêu cầu gì (nguyên văn)

04/12/2026 19:48:32 — *«Câu cần anh quyết (chưa có trả lời từ hôm qua): ==> đồng ý các khuyên nghị nha em»* — trả lời bảng 4 câu cuối tin tổng kết tối
04/12 (~19:29): 1 FU-520 dừng 4 job luật (A, khuyến nghị) / giữ (B) · 2 luật tay combo theo công tắc tắt luật (C1, khuyến nghị) / để nguyên (C2) · 3
nhãn «Manual Rules» — làm ảnh đề xuất trước · 4 giữ hai phép QD-044 · QD-046 đã đổi. Ghi `docs/SO_TUONG_TAC_OWNER.md` · QD-095.

## 3. Đào bới / phát hiện

1. Soát người đọc (RM-20, 03/12 — `docs/phien_20261203/rm20/SOAT_NGUOI_DOC_JOB_LUAT_20261203.md`): sau 14b + FU-519 không đường ra số nào đọc dữ
   liệu luật đào; lưới đỡ làm việc dừng lẻ vô hiệu ⇒ dừng cả cụm cùng lượt.
2. «4 job» là 4 hàm nhưng **5 lịch APScheduler**: auto_weekly_mining (T2 00:30, cờ `MINED_RULES_WEEKLY_REFRESH_ENABLE` trong main.py) ·
   auto_mined_rule_eval 20:15 · auto_mb_rule_rerank 20:30 · auto_mb_rule_rerank_morning 04:45 · auto_mb_rule_guard 17:00 ⇒ 24 − 5 = 19 job.
   Đối chứng mẫu tên trên lần khởi động 18:51:34 (mã cũ): đúng 5 dòng «Added job» của job luật (`thu_truoc_phep_sau_cai_out.txt`).
3. Bộ lưu job của scheduler là bộ nhớ (`BackgroundScheduler(timezone=VN_TZ)`, không jobstore bền) ⇒ bỏ đăng ký + khởi động lại là dừng thật.
4. `_v10648_weekly_guard` có hai nhánh: đào lại luật · chạy bù tối ưu trọng số — nhánh tối ưu đã tắt từ G4 (QD-089, `weight_optimizer_enabled='0'`)
   ⇒ gỡ dòng cron không mất việc đang sống. Crontab: không còn dòng nào khác gọi bộ đào / xếp luật.
5. Sổ quyết định (§60.2): không phép nào nhắc thẳng job / bảng luật; trong 46 script `chay_lenh` có 4 chỗ — QD-093 (tên route) · QD-039 · QD-081
   (phân loại dòng cũ / bảng thử riêng — không cần dòng mới) · **QD-089 `_v11221_kiem_g4.py` để `_v10648_weekly_guard` trong danh sách GIỮ ⇒ sẽ
   TRÔI** — sửa cùng bản (K5 · RM-19).
6. Bộ canh: `_v10647` phép mined_rules (WARN > 14 ngày ⇒ băng-rôn /monitoring vàng giả từ ~14/12) · `_v10800` phép 4.rules_fresh (thứ Hai 07/12
   08:10 đỏ vì `mb_rule_context` < hôm qua — FU-454 đang chờ lượt đó 0 FAIL); `_v10900` không đụng.
7. PHASE 3c: luật tay đọc ở ĐÚNG một câu (`all_rules = get_pattern_rules(...) + get_pattern_rules(...)`) ⇒ cổng một chỗ; nhánh dự phòng dùng
   `_rm, _ra = 'off', 'all'` ⇒ phép 14b K2 (ast) soát luôn (combo: 3 nhánh 'off').
8. Kiểu xuống dòng: scheduler · _v10647 · _v10800 lưu CRLF ở bản làm việc (git i/lf w/crlf), combo · _v11221 LF ⇒ sửa trên bản LF rồi trả đúng
   kiểu cũ; bộ cài bỏ \r khi tải + tính sha.
9. Khung 21:40–23:20 không có job nào (crontab trống giờ 21–23; scheduler từ 23:35) ⇒ băm 4 bảng không bị lượt chấm chen như chiều nay. Đo lại
   21:43 trước khi cài (`qd095/kiem_mde_truoc_cai_out.txt`): lượt chấm model cuối ngày 20:20 đã ghi xong 3 miền × 11 dòng (id 26125–26157 liền nhau);
   lượt kế tiếp 16:50 ngày 05/12.
10. Quét ngược (§60.3, `quet_nguoc_qd095_out.txt`): phải xử 0 · giao diện 6 (chờ ảnh — FU-521) · tài liệu hiện hành 10
    (PLAYBOOK cập nhật cùng bản) · mã 138 (định nghĩa hàm, đường quản trị chạy tay, bộ canh đã gác cờ, công cụ G2 cũ chỉ dùng danh sách GIỮ
    để TỪ CHỐI dừng) · chú thích 7. Phép quét không dò nhóm «trong prompt» / crontab — crontab đo ở G4 K5; prompt: lọc tay các dòng
    thuộc tệp dựng prompt (mục 11).
11. Quét ngược bắt `gpt_analyzer.py` ~2770–2777: Phase 20 «QUY LUẬT SOI CẦU [LEGACY REFERENCE]» trong `create_analysis_prompt` cũng đọc luật tay
    (`get_pattern_rules`) — nằm SAU `if _ctx_only: raise _ThuanNguCanhBoQua()` ⇒ prompt thuần (lane all, mọi lượt AI chính thức từ 04/12) BỎ QUA;
    chỉ chạy nếu gỡ về lane cũ, và 0/160 luật tay đang bật ⇒ ngủ. Ngoài phạm vi C1 (owner duyệt «luật tay trong combo») ⇒ KHÔNG tự sửa, hỏi owner.
    Các dòng mã khác: scheduler · combo (định nghĩa job, dòng log, `source_weights` trong lý giải — phạm vi FU-521) · `_v10648` (đã dừng ở
    crontab) — không dòng nào trên đường ra số / prompt đang chạy; bốn chỗ còn gọi `get_pattern_rules` soát riêng ở mục 12.
12. Bốn chỗ còn gọi `get_pattern_rules` ngoài combo (§60.2 câu 1 — đọc từng chỗ sau cài, tra nơi gọi trên toàn `web/backend`):
    `main.py` ~3559 thuộc route `GET /api/rules` và ~4310 thuộc `GET /api/effectiveness` — đường quản trị / hiển thị, không ra số ·
    `main.py` ~7964 `_extract_prize_tails_from_rules` (hàm con trong `_make_prediction`) — **không nơi nào gọi** ⇒ mã chết ·
    `knowledge_weights.py` ~245 `get_p1_rules_numbers` («P1 chèn thẳng vào output») — sau Câu D-1 chỉ còn khối `__main__` của chính tệp và
    `test_knowledge.py` gọi (`combo_super.py` ~2303 ghi khối gọi cũ đã gỡ) ⇒ không nằm trên đường dịch vụ. Không chỗ nào cần sửa trong QD-095.

## 4. Hướng xử lý và vì sao chọn

- Một cờ duy nhất `QD095_DUNG_JOB_LUAT` trong scheduler.py (cạnh cờ G4) gác cả 5 lịch; `main.py` giữ nguyên ⇒ gỡ về đổi một chỗ, hai bộ canh đọc một cờ
  (khuôn G4: cờ dừng ⇒ ĐẠT kèm lý do, không chấm tuổi; gỡ về ⇒ phép cũ tự quay lại; KHÔNG đặt bẫy «dòng mới sau mốc dừng» — đường quản trị chạy tay
  vẫn có thể ghi).
- Crontab: thêm tiền tố chú thích theo quy ước G2/G4 (giữ nguyên văn dòng ⇒ gỡ về được), đọc lại so từng byte, lệch thì cài lại bản gốc.
- Bảng luật GIỮ (đóng băng, bằng chứng); không gỡ hàm panel (C22 chỉ tăng).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| `scheduler.py` | 5 lịch job luật đăng ký vô điều kiện (đào tuần theo cờ main) — 24 job | cờ `QD095_DUNG_JOB_LUAT = True`; 5 lịch chỉ đăng ký khi cờ False; in «⏸️ … DỪNG — QD-095 (A)» — 19 job | V11272 | K1 (ast) · journal |
| crontab máy chủ | `0 7 * * * … _v10648_weekly_guard.py …` | `# [QD-095 (A) DỪNG 04/12 — job luật đóng băng] 0 7 * * * …` | V11272 · 21:44 | G4 K5 |
| `combo_super.py` PHASE 3c | `all_rules = get_pattern_rules(...) + get_pattern_rules(...)` mọi lượt | chỉ khi `_rm != 'off' and _ra in ('all', 'combo_super')`; không thì `[]` + in «⏸️ PHASE 3c luật tay TẮT» | V11272 | K2 (ast) · 14b K2 |
| `_v10647_system_health.py` | mined_rules WARN > 14 ngày | cờ True ⇒ OK «đóng băng …; không chấm tuổi» | V11272 | K3 (chạy thật) |
| `_v10800_timetable_selfcheck.py` | 4.rules_fresh: luật ≤ 9 ngày + mb_rule_context ≥ hôm qua | cờ True ⇒ PASS «ĐÃ DỪNG (QD-095 …)» | V11272 | K3 (`--khong-ghi`) |
| `_v11221_kiem_g4.py` (QD-089) | `_v10648_weekly_guard` trong GIỮ | rời GIỮ · K5 đòi 0 dòng đang chạy | V11272 | crontab tạm: hiện hành TRƯỢT · đã chú thích ĐẠT |
| (mới) `_v20261204_kiem_qd095.py` | — | phép máy QD-095 K1–K3 · thử chặn 7/7 | V11272 | sổ QD-095 |
| sổ quyết định | QD-095 kiem_code rỗng · QD-089 không ghi chú | QD-095 kiem_code + thay_the_mot_phan + thi_hanh · QD-089 ghi_chu_doi_phep + thay_boi_mot_phan · QD-044/QD-046 owner_xac_nhan | V11272 | `_v10920` |
| máy chủ (sha) | scheduler.py 6dbc164a3e8821d4, combo_super.py ea03f4f208e6fa50, _v10647_system_health.py 5f12685c99762323, _v10800_timetable_selfcheck.py 705fd7643d319294, _v20261204_kiem_qd095.py MISSING | scheduler.py 9dbf20941b62bb94, combo_super.py 48340cb4120e346a, _v10647_system_health.py 4dce8911228bef78, _v10800_timetable_selfcheck.py 7a01a5cff2ad3707, _v20261204_kiem_qd095.py e41c3489bf62cd71 | V11272 · 21:44 | bộ cài bước 3 |
| FU-520 · FU-521 | OWNER_DECISION_NEEDED · — | DEPLOYED_PENDING_LIVE_VERIFY (05/12) · OWNER_DECISION_NEEDED (ảnh, 10/12) | V11272 | — |

## 6. Cổng kiểm

Chạy khô (`sua_qd095_chay_kho_out.txt`): phép QD-095 trên mã CŨ TRƯỢT (đối chứng âm) · mã MỚI ĐẠT · thử chặn 7/7 · phép 14b ĐẠT + thử chặn 11/11 ·
G4 mới: crontab hiện hành TRƯỢT K5 · bản chú thích ĐẠT. Thử phép sau-cài trên mã cũ (`thu_truoc_phep_sau_cai_out.txt`): crontab «xem» · mẫu tên bắt
đủ 5 job luật · ảnh sức khoẻ đọc được. Bộ cài `web/backend/_v20261204_cai_qd095.py --cai`: bước 0 (khung giờ · manifest · 4 phép local · máy chủ ở
bản gốc · crontab 1 dòng) → bước 1 (tải 5 tệp lên máy chủ — `_v11221_kiem_g4.py` chỉ chạy ở máy dev, không chép · py_compile · crontab CR=DA_CAI) → bước 2 (cài 21:44 04/12 (một lần khởi động lại): PID 2522555 → 2536965 · «Added job» 19 (24 − 5; job luật 0) · dòng «DỪNG — QD-095 (A)» 3 · Traceback 0 · admin ⇒ 401) → bước 3 (sha ·
KIEM_QD095=DAT · DOT_TOI_20261203=DAT · G4 crontab thật ['K5 QD-095 (A) bộ canh dừng — còn chạy (kể cả trong .sh): không còn dòng nào'] · _v10647 14 phép OK, mined_rules «đóng băng (QD-095 A · job luật dừng 04/12) — mới nhất 2026-11-30; không chấm tuổi» · QD-027
ĐẠT) → 4 bảng khoá (predictions = (+0) · final_bundles = (+0) · lottery_results = (+0) · model_daily_eval = (+0)). `_v10920` sau cài: 0 TRÔI · 0 phép không kết luận. Cổng báo cáo ① ②.

## 7. Vướng vấp

- Lần chạy khô đầu dừng ở mốc sửa đầu tiên: scheduler.py lưu CRLF ở bản làm việc trong khi mốc viết LF — sửa trên bản LF rồi trả đúng kiểu xuống dòng.
- Tiền tố crontab có chữ Việt: truyền qua tham số dòng lệnh gửi sang máy chủ dễ hỏng theo locale ⇒ nhúng vào mã gửi qua stdin, đặt `encoding="utf-8"`.
- Lần kiểm trước đầu tiên (21:41) DỪNG đúng chỗ: máy chủ không có `_v11221_kiem_g4.py` (MISSING) — phép G4 vốn chạy ở máy dev, đọc máy thật từ xa;
  đợt V11221 chưa từng chép nó lên. Bộ cài tách tệp này ra (`CHI_MAY_DEV`): không chép, vẫn so manifest ở máy dev (bước 0) và chạy thật ở bước 3.
- Phép soát lượt chấm model (`du_phong_off/kiem_mde_truoc_cai.py`, viết cho lượt cài 18:51) báo «CHUA_XONG» lúc 21:43 vì nó tìm dấu 18:45 — lượt 20:20
  đã ghi lại cả ba miền nên dấu 18:45 không còn; đọc tay số dòng + id ⇒ an toàn, ghi chú vào đầu ra. Phép đó tự ghi tệp đầu ra cạnh nó ⇒ đè bằng chứng
  V11271 (`du_phong_off/kiem_mde_truoc_cai_out.txt`); phát hiện khi soát `git status` trước commit, trả lại bản V11271 từ git — bản đo 21:43 lưu riêng ở `qd095/`.

## 8. Gỡ về

Máy chủ: chép bản `.pre_qd095_20261204` của `scheduler.py` · `combo_super.py` · `_v10647_system_health.py` · `_v10800_timetable_selfcheck.py` về chỗ cũ
· xoá `_v20261204_kiem_qd095.py` · cài lại crontab từ bản `crontab.pre_qd095_*` · `systemctl restart lottery` · so PID.
Máy dev và kho: `git revert` commit này (gồm `_v11221_kiem_g4.py`). Gỡ nhẹ hơn: chỉ đặt `QD095_DUNG_JOB_LUAT = False` + bỏ tiền tố dòng crontab (hai bộ
canh tự quay về phép cũ) — phép QD-095 K1 và G4 K5 sẽ TRƯỢT cho tới khi có quyết định mới ghi vào sổ (đúng ý: bật lại job luật phải có mã QD).

## 9. Theo dõi tiếp

- FU-520 (hạn 05/12): kiểm sống ngày đầu — 04:45 · 17:00 · 20:15 · 20:30 không chạy job luật · 07:00 `_v10648` không chạy · combo MN 05:15 in «⏸️ PHASE 3c
  luật tay TẮT».
- FU-521 (hạn 10/12, chờ owner): duyệt ảnh giao diện nhãn «Manual Rules» + bảng luật «đóng băng» rồi mới đổi.
- FU-454 (hạn 07/12): lượt `_v10800` thứ Hai 08:10 — phép 4 nay PASS «ĐÃ DỪNG (QD-095 …)».
- Prompt cũ Phase 20 (chỉ chạy khi gỡ về lane cũ) còn đọc luật tay — đang ngủ; hỏi owner có muốn cổng C1 phủ cả chỗ này (một điều kiện cùng
  cổng 14b) — hỏi kèm FU-521.
- FU-486 (06/12) · FU-462 (09/12) · FU-516 (13/12) — theo lịch của từng mục.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 04/12/2026 19:48:32 «Câu cần anh quyết (chưa có trả lời từ hôm qua): ==> đồng ý các khuyên nghị nha em» | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-095 |
| `CODE_DID` | mục 3 · 5 — 5 lịch dừng (19 job), crontab `_v10648` chú thích, PHASE 3c sau cổng, hai bộ canh gác cờ | `docs/phien_20261204/qd095/cai_qd095_dau_ra.txt` · `sua_qd095_chay_kho_out.txt` · `thu_truoc_phep_sau_cai_out.txt` |
| `DOC_SAID` | soát RM-20 «4 job (guard 17:00 · chấm 20:15 · xếp MB 20:30/04:45 · đào tuần)» · PLAYBOOK §1 «24 job» · G4 danh sách GIỮ có `_v10648` | `docs/phien_20261203/rm20/SOAT_NGUOI_DOC_JOB_LUAT_20261203.md` · `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` · `web/backend/_v11221_kiem_g4.py` |

Lệch: có — (1) `DOC_SAID` «4 job» ≠ `CODE_DID` 5 lịch APScheduler (xếp MB có hai lịch) ⇒ ghi rõ 5 lịch, 24 − 5 = 19; (2) `DOC_SAID` PLAYBOOK §1 (24 job, các dòng
00:30 · 04:45 · 07:00 · 17:00 · 20:15 · 20:30) ≠ `CODE_DID` sau cài ⇒ sửa PLAYBOOK cùng bản; (3) G4 GIỮ `_v10648` ≠ QD-095 ⇒ K5 + RM-19.

TanPhatAI cần làm: cập nhật sổ theo dõi — FU-520 `DEPLOYED_PENDING_LIVE_VERIFY` (hạn 05/12) · FU-521 mới `OWNER_DECISION_NEEDED` (ảnh giao diện,
hạn 10/12); sổ quyết định QD-095 mới (đã thi hành A + C1) · QD-089 thay một phần (`_v10648` rời GIỮ) · QD-044 / QD-046 owner xác nhận; không có code đi
trước tài liệu.
