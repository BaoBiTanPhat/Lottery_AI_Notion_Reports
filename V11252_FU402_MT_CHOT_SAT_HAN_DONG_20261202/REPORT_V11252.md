# V11252 — FU-402 đóng: đo lại sau G4 — MT không còn chốt sát hạn + kiểm sống MT chiều 02/12 sau Câu D (02/12/2026)

> Phiên: 02/12/2026 ~17:05 → ~17:25 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): số đo **RUNTIME_PROVEN** (chỉ đọc DB + lịch cron máy chủ) ·
> suy luận về cơ chế **REPORT_PROVEN** · không đổi gì trên máy chủ

## 1. Tóm tắt

FU-402 mở từ 13/08: MT chốt **16:57:32**, cách hạn 16:58 đúng **1 phút**, vì một khoảng lặng 11 phút trong combo-super mà không ai giải thích được.
Điều kiện đóng ghi ở V11242: đo lại sau G4 số dòng cron trong khung 16:30–16:58 và giờ chốt MT 7 ngày — chỉ xử nếu còn chốt sát hạn. Đo 02/12 17:07:
cron trong khung **13 → 2** (cả hai thuộc đường official) · `t10_chot` MT **31/31 ngày** đúng 16:55:00 · biên bundle 7 ngày nhỏ nhất **14,1 phút** ·
02/12 sau Câu D **22,3 phút** (sớm nhất 31 ngày). FU-402 **đóng** — nhưng cơ chế khoảng lặng **vẫn chưa chứng minh**: đóng vì triệu chứng không lặp lại
và chặng chứa nó (combo-super gọi lại AI/ML) đã gỡ ở Câu D-1, không vì tìm ra gốc. Kiểm sống MT 02/12 đạt mọi phép.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này. Việc của bản này chỉ ĐỌC — không đổi số, nên làm được trong khung chiều (lời 10:59:44).

## 3. Đào bới / phát hiện

1. Đọc đủ ba khối FU-402 trong sổ: khối gốc 13/08 (khoảng lặng 11 phút, giả thuyết `glm-5.1` treo đã bác vì vỏ timeout chỉ 5 phút) · khối V11196
   (26/11: bộ lấy mẫu khoá DB đủ 112.007 mẫu, 1% khoá; dừng vì chính nó giành khoá ghi mỗi 5 giây; «khung 16:30–16:58 có 13 dòng cron chạy dồn») ·
   khối V11242 (điều kiện đóng). Đóng theo đúng điều kiện đã ghi, không đặt điều kiện mới.
2. Giờ máy chủ: `Asia/Ho_Chi_Minh` (+0700), lịch cron không có `CRON_TZ` ⇒ giờ trong lịch là giờ VN — kiểm trước khi đếm.
3. Lịch cron: 175 dòng, 20 lệnh đang bật; **2** lệnh có giờ chạy rơi vào 16:30–16:58 — `_v10834_lock_freeze.py` 16:56 · `_v10979_early_block.py` mỗi
   phút 16:30–16:59.
4. Đọc mã hai lệnh đó: `early_block` (owner yêu cầu 04/08 09:47 — xong sớm thì báo đã xong) mỗi lượt ghi MỘT dòng vào bảng riêng `v10979_early_block`
   (`ON CONFLICT … DO UPDATE`) rồi `commit()` ngay — không giữ khoá lâu; `lock_freeze` (vá vụ 19/07: khoá MB 18:31 sau xổ) chỉ tính lại bảng khoá `/choi`
   đúng mốc 16:56. Cả hai là phần của đường official, không phải lane thử nghiệm.
5. MT 31 ngày (02/11 → 02/12): `t10_chot` 31/31 ngày đúng 16:55:00. Giờ tạo bundle 16:35:40 → 16:51:20; biên tới 16:58 nhỏ nhất **6,7 phút**
   (07/11) — ngày DUY NHẤT qua ngưỡng «tạo sau 16:50» (= dưới 8 phút) đặt trước khi đọc số; ngày đó trước G4 và trước Câu D-1. 7 ngày 26/11 → 02/12:
   nhỏ nhất **14,1 phút**. Không ngày nào ở mức sự cố (≤ 1 phút).
6. Combo-super MT 02/12 ghi 16:35:40, **cùng giây** với bundle — Câu D-1 đã bỏ chặng gọi lại AI/ML, chặng mà ngày 13/08 kéo dài 14 phút 44 giây.
7. Kiểm sống MT 02/12 (lượt thật đầu tiên sau Câu D ở MT): đội AI 3/3 dòng hợp lệ trước 16:58 (16:35:39–16:35:40) · combo-super `GOP_TRA_LOI_CHINH_THUC`
   từ random-forest · lstm · claude-opus-4-6, không nguồn sai · prompt `PB-20.2 · SP-4.5 · RR-16.6` · bundle 10 phiếu, loại `[]` · K8 đúng ·
   nhật ký 16:25–17:00: «MINED→P1 BRIDGE» 0 (phải 0 sau Câu D-1) · «CHỐT GẤP» 0 · «Combo Super [soft] boost» 1 (PHASE 4 — còn, thuộc Câu 14b chờ owner).
8. Phép E (ghi nhận «LSTM #1 trùng hôm qua»): hôm nay 93 = hôm qua 93, nhưng dòng LSTM hôm nay tạo 05:00 — TRƯỚC lúc cài Câu D (09:31) ⇒ chưa phải
   phép đo của Câu D-3; đọc ở lượt 05:00 ngày 03/12.
9. Bộ canh `_v10900_consistency_guard` (18:05 mỗi ngày) đã có C19 (biên < 8 phút ⇒ đỏ) và C20 (3 ngày liền < 12 phút ⇒ đỏ) — đúng thứ cần canh sau
   khi đóng; ngưỡng «sau 16:50» của bản này trùng C19.
10. PLAYBOOK §1 đã ghi lịch MT sau G4 (16:30 lấy KQ MN · 16:30–16:59 chặn sớm MT · 16:42 AI MT · 16:50 chấm MN · 16:55 chốt t10 MT · 16:56 khoá
    `/choi`); bảng «Nhịp ngày» cũ đã gắn nhãn lịch sử ở V11230 ⇒ không cần sửa tài liệu.

## 4. Hướng xử lý và vì sao chọn

Đóng theo đúng điều kiện đã ghi từ sáng (V11242), đo bằng công cụ chỉ đọc, ngưỡng «sát hạn» đặt trước khi đọc số. Không chờ thêm 7 ngày sau G4 vì:
(a) điều kiện ghi «giờ chốt t10 MT 7 ngày», và 7 ngày gần nhất đã sạch; (b) những ngày trước G4 còn nhiều dòng cron hơn trong khung (26/11 kiểm kê 13),
tức là phép thử nặng hơn; (c) đã có máy canh tiếp (C19/C20 18:05) — tái diễn thì bộ canh báo đỏ. Không đóng bằng câu «đã tìm ra gốc»: gốc khoảng lặng
chưa ai chứng minh, nên ghi thẳng như vậy.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261202/kiem_chieu/fu402_do_lai.py` — chỉ đọc: giờ máy chủ + đếm dòng cron đang bật trong khung (in tên script + lịch, không in nguyên
  dòng) + 31 ngày giờ tạo bundle / combo-super / `t10_chot` MT, biên tới 16:58.
- `docs/phien_20261202/kiem_chieu/kiem_mien.py` — gom các bộ kiểm sống đã có theo miền (đội AI · Câu D · K8 · nhật ký · FU-402).
- Sổ: FU-402 → `CLOSED_PASS`. Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    KQ_FU402: cron_trong_khung=2 sat_han=1 t10_tre=0 ngay=31   (ngày sát hạn duy nhất 07/11, ngoài 7 ngày của điều kiện)
    7 ngày (26/11→02/12) nhỏ nhất 14.1 phút · 02/12 22.3 phút
    KIEM_SONG_MT_V11221=DAT · KIEM_SONG_CAU_D_V11222=DAT (3/3 phép đạt) · K8 true · MINED→P1 BRIDGE = 0 · CHỐT GẤP = 0

Bằng chứng: `evidence/fu402_do_lai_out.txt` · `evidence/kiem_mt_20261202_out.txt`.

## 7. Vướng vấp

Bản chạy đầu in nhãn «biên nhỏ nhất 30 ngày» trong khi dữ liệu là 31 ngày — sửa nhãn thành số đếm thật rồi chạy lại trước khi ghi; số đo không đổi.
Dòng nhật ký trong bằng chứng công khai được che tên máy.

## 8. Gỡ về

`git revert` commit của bản này (chỉ tài liệu + công cụ đọc) — không có gì trên máy chủ cần gỡ.

## 9. Theo dõi tiếp

- C19/C20 của `_v10900_consistency_guard` (18:05 mỗi ngày) canh biên MT/MB — đỏ thì mở lại việc này.
- 18:10 hôm nay: kiểm sống MB (FU-484) + G4 (FU-475) — bản riêng.
- 19:02 hôm nay: FU-498 (lượt 19:00 ghi `edge_gate_daily` theo nháy).
- Sáng 03/12 sau lượt 05:00: Câu D phép A (3 ML có dòng sau mốc) · phép E (LSTM) · FU-485/486/489/490/491/492/506.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | cron khung 2 dòng · t10 31/31 đúng giờ · biên 7 ngày ≥ 14,1 phút · combo-super gộp câu trả lời đã lưu | `evidence/fu402_do_lai_out.txt` · `evidence/kiem_mt_20261202_out.txt` |
| `DOC_SAID` | FU-402 (V11242) «chỉ xử nếu còn chốt sát hạn» · V11196 «khung 16:30–16:58 có 13 dòng cron» | `docs/FOLLOW_UP_TRACKER.md` |

**Lệch giữa các lớp:** `DOC_SAID` (26/11) «13 dòng cron chạy dồn» ≠ `CODE_DID` (02/12) 2 dòng — do G2a (29/11) và G4 (02/12) dừng lịch, không phải
đếm sai; nay sổ ghi số mới.

TanPhatAI cần làm: cập nhật FU-402 → `CLOSED_PASS` (gốc khoảng lặng 13/08 vẫn ghi «chưa chứng minh»); theo dõi C19/C20 của bộ canh 18:05.
