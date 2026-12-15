# REPORT V11365 — Khoá ghi kho `_v11120` TỰ TRẢ sau mỗi `git commit` + phiên bàn giao Hermes dùng dãy số hiệu riêng HM-xx

**Ngày:** 15/12/2026 (12:58 → 13:4x) · **Tầng:** `CODE_PUSHED` + đã chạy thật trên máy dev (một phiên Claude Code thật commit lúc 13:04:25 ⇒ khoá tự trả
13:04:26) · **không đụng máy chủ** (không cài, không khởi động lại, 4 bảng khoá không liên quan) · **Căn cứ:** owner ~12:58 «em xem linh động xử lý đi …».

## 1. Tóm tắt

- **Chuyện xảy ra:** owner mở hai phiên Claude Code cùng lúc trên cùng kho — phiên «Đo kiểm tổng lực» (phiên này) và phiên «Hostinger KVM 2 cho Hermes».
  Cổng commit `.claude/hooks/cong_git_commit.py` giành khoá ghi kho (`.git/lottery_writer.lease`) trước mỗi `git commit` **nhưng không bước nào trả**. Hết
  nhịp tim 15 phút mà tiến trình Claude Code còn sống thì khoá bị coi là «phiên treo» và **chặn mọi commit của phiên kia** (ca D2 — cố ý không tự nhả).
  Ngày 15/12 vấp **hai lần liền**: khoá từ commit 23:31 tối 14/12 của phiên này chặn phiên Hermes lúc 12:4x; khoá từ commit 12:51 của phiên Hermes lặp lại y
  như vậy. Cả hai lần phải nhắn nhau rồi trả tay.
- **Sửa gốc (không tách khoá):** cổng commit nay lấy khoá với cờ **«tự trả»** (`--tu-tra`); hook mới `.claude/hooks/tra_khoa_sau_commit.py` (PostToolUse +
  PostToolUseFailure, cùng matcher với cổng) trả khoá **ngay khi lệnh `git commit` xong — kể cả commit lỗi**; cổng chặn commit thì trả luôn trong cổng.
  Khoá agent tự giữ có chủ ý (`--lay` không `--tu-tra`, cho một lượt ghi bốn mặt + commit + đẩy công khai) **không bị trả tự động** — vẫn phải `--tra`.
- **Đã chạy thật:** phiên Hermes commit `41a6b40` lúc 13:04:25 (cổng 15/15) ⇒ `LEASE_TU_TRA` + `TRA_KHOA_SAU_COMMIT DA_TRA` lúc 13:04:26 trong
  `docs/_HOOK_DIEM_DANH.log` ⇒ khoá trống ngay.
- **Số hiệu riêng:** việc bàn giao Hermes mang dãy **HM-01, HM-02…** (HM-01 = `3d8689b` · HM-02 = `41a6b40`), ghi đầu tiêu đề commit, chỉ mục ở
  `docs/ban_giao_hermes/SO_HIEU_HM.md`; **không cấp số V, không ghi bốn mặt**; lượt cài thật lên máy chủ thì xin một số V kèm HM-xx. Phiên Hermes đã nhận và
  dùng từ HM-03 (dòng sổ tương tác ~13:08).
- **Thử chặn:** `_v11120_thu_chan_lease.py` 8 → **16 phép** (thêm A1–A5 tự trả) ⇒ 16/16 · phép mới gọi `main()` thật của cổng commit (cổng chặn / cổng sạch /
  khoá giữ có chủ ý) ⇒ 3/3 · chốt mới «phiên khác đang giữ khoá thì bộ thử không chạy» ⇒ thoát 3, khoá y nguyên · bộ thử giờ cấm 146/146 (không vỡ).
- **Vá kèm (cùng họ — RM-07):** bộ thử khoá dùng **số byte** của sổ điểm danh làm **chỉ số ký tự** ⇒ sổ có chữ Việt thì ca D3 đọc lệch chỗ (trượt giả, thấy
  lúc 12:57) và dòng thử **không bao giờ được cắt** ⇒ nay đo theo byte, ghi lại sổ bằng `.tmp → fsync → replace`.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~12:58 (giờ ước — tin IDE không mang giờ) | «em xem linh động xử lý đi chứ anh không nắm rõ hệ thống chỗ này rồi hoặc em trao đổi với phiên kia bằng 1 tin riêng hoặc phiên hermest tạo 1 khóa , 1 số hiệu riêng cho dễ hiểu và độc lập luôn vậy?» | YÊU_CẦU |

- Bối cảnh: tin này đến ngay sau khi em báo khoá ghi kho của phiên này chặn commit của phiên Hermes. Owner giao em tự chọn cách — ba hướng owner nêu: nhắn
  riêng phiên kia · phiên Hermes tạo khoá riêng · phiên Hermes dùng số hiệu riêng.
- Không có lời owner nào khác **trong phiên này** từ 12:58 tới lúc viết. Các lời owner ~13:08 về chọn hệ điều hành máy chủ Hermes thuộc phiên song song —
  phiên đó tự ghi sổ tương tác, bản này không commit các dòng đó.

## 3. Đào bới / phát hiện

### 3.1 Vì sao khoá nằm lại sau commit

`cong_git_commit.py` chạy `_v11120_session_lease.py --lay --viec "git commit"` làm cổng con đầu tiên (giành khoá để nối tiếp hai writer — đúng ý V11120).
Không có lệnh `--tra` nào sau đó: hook PreToolUse chạy **trước** lệnh, không biết lệnh xong lúc nào. Cùng phiên commit lại thì được (nhánh «cùng phiên»),
nên phiên giữ khoá **không bao giờ thấy lỗi** — chỉ phiên kia thấy. Đó là lý do lỗi đứng từ V11120 (25/08) tới nay: trước 15/12 hiếm khi hai phiên commit
xen nhau.

### 3.2 Vì sao không tách khoá riêng cho phiên Hermes

Hai phiên ghi chung **một git index** (stage của phiên này lẫn vào commit phiên kia nếu chạy đồng thời) và chung vài sổ: `docs/SO_TUONG_TAC_OWNER.md`,
bốn mặt nâng version, `docs/_HOOK_DIEM_DANH.log`. Hai khoá ⇒ hai bên commit chồng nhau đúng lúc — đúng lỗi khoá V11120 sinh ra để chặn (vụ `_doc_prepend`
nuốt khối 25/08). Cái owner thật sự cần là «độc lập, khỏi chặn nhau»: khoá chỉ giữ **trong lúc commit chạy** (vài chục giây) là đủ, không cần tách.

### 3.3 Vì sao vẫn cần số hiệu riêng

Phiên Hermes làm việc bàn giao trên máy dev (chưa cài gì lên máy chủ). Nếu nó cấp số V qua `_v11044`, hai phiên giành số và chạm cổng K4
(`STATE.last_version` = số V lớn nhất của CHANGELOG). Cổng báo cáo `_v10921_report_gate.py` chỉ nhận mẫu `\b(V\d{4,6})([A-Za-z]?)\b` trong tiêu đề commit
(`:195` · `:283`) ⇒ dãy **HM-xx không bị đòi báo cáo V**, không giành số với phiên này. Điều kiện: tiêu đề commit HM không được viết «V113xx».

### 3.4 Bộ thử khoá có lỗi đo từ trước (không do bản này)

`_v11120_thu_chan_lease.py` lấy `SO.stat().st_size` (byte) rồi dùng làm chỉ số trên chuỗi **ký tự** đã giải mã: sổ 218.862 byte nhưng 198.718 ký tự ⇒
`read()[so_truoc:]` cắt sai chỗ. Hai hệ quả: ca D3 «có dòng `LEASE_THU_HOI`» trượt giả (thấy lần chạy 12:57) và phần dọn `noi_dung[:so_truoc]` **không cắt
được dòng thử nào** (6 dòng thử 12:57–12:58 của phiên này còn trong sổ — để nguyên, sổ là append-only). Không mất dữ liệu.

### 3.5 Bộ thử khoá tạm gỡ khoá thật trong lúc chạy

Lần chạy 13:04 rơi đúng lúc phiên Hermes vừa giành khoá cho commit của nó (13:03:58). Bộ thử cất khoá thật, chạy, rồi trả lại nguyên văn — commit của phiên
kia không bị ảnh hưởng (cổng đã qua), nhưng bộ thử không được phép gỡ khoá của phiên khác, dù chỉ vài chục giây ⇒ thêm chốt: khoá thuộc phiên khác ⇒ không
chạy, thoát 3.

### 3.6 Bằng chứng hook chạy trong phiên thật

`khoa_ghi_kho/so_diem_danh_tu_tra_that_1304.txt` (trích sổ điểm danh):

```
13:03:57  CONG_GIT_COMMIT     CHAY · phiên=1bb2f5bd · 15 cổng con
13:03:58  LEASE_LAY           1bb2f5bd… viec=git commit
13:04:25  CONG_GIT_COMMIT     DAT · 15/15 cổng con qua
13:04:26  LEASE_TU_TRA        1bb2f5bd… viec=git commit
13:04:26  TRA_KHOA_SAU_COMMIT DA_TRA · thoát 0
```

Phiên Hermes nạp cấu hình mới mà không cần mở lại (cấu hình dự án đã có từ đầu phiên nên bộ theo dõi tệp thấy thay đổi).

## 4. Hướng xử lý và vì sao chọn

| hướng owner nêu | chọn? | vì sao |
|---|---|---|
| nhắn riêng phiên kia | có, kèm | để thống nhất số hiệu + báo cơ chế mới; nhưng nhắn tay mỗi lần bị chặn là chữa ngọn |
| phiên Hermes tạo khoá riêng | **không** | chung git index + chung sổ ⇒ hai khoá là bỏ chính phép chắn (3.2) |
| phiên Hermes dùng số hiệu riêng | **có** — HM-xx | không giành số V, không chạm K4, cổng báo cáo không đòi báo cáo V (3.3) |
| (thêm) sửa gốc: khoá cổng tự trả | **có** | hết hẳn ca «khoá nằm lại»; một khoá chung chỉ giữ trong lúc commit chạy |

Giữ nguyên các ca đã có: phiên khác giữ + PID sống ⇒ **chặn** (D1) · hết nhịp tim + PID sống ⇒ **vẫn chặn** (D2) · PID chết ⇒ thu hồi (D3). Hook sau-commit
chỉ trả khoá **mang cờ tự trả của chính phiên mình** — không đụng khoá phiên khác, không đụng khoá giữ có chủ ý, luôn thoát 0 (không làm hỏng kết quả lệnh).

## 5. Đã làm gì

| tệp | TRƯỚC | SAU |
|---|---|---|
| `web/backend/_v11120_session_lease.py` | `lay(viec, tep_giu)`; lease 11 trường; không có cách trả có điều kiện | `lay(…, tu_tra=False)` — lease mới thêm trường `tu_tra`; cùng phiên gọi `--tu-tra` khi đang giữ có chủ ý ⇒ **giữ nguyên** cờ + `viec`; gọi `--lay` có chủ ý ⇒ cờ thành False. Hàm mới `tra_neu_cong()` + cờ `--tu-tra` · `--tra-neu-cong`; dòng sổ điểm danh `LEASE_TU_TRA`. Sổ điểm danh mang dấu `THU_CHAN_DAU` khi bộ thử đặt |
| `.claude/hooks/cong_git_commit.py` | `--lay --viec "git commit"`; chặn ⇒ khoá nằm lại | `--lay --viec "git commit" --tu-tra`; chặn ⇒ `_tra_khoa_neu_cong()` trả ngay |
| `.claude/hooks/tra_khoa_sau_commit.py` | (không có) | hook mới: đọc lệnh bằng `_doc_lenh` của cổng (một nguồn); có `git commit` ⇒ `--tra-neu-cong`; ghi `TRA_KHOA_SAU_COMMIT DA_TRA / KHONG_CO_GI_DE_TRA`; luôn thoát 0 |
| `.claude/settings.json` | SessionStart + PreToolUse | thêm **PostToolUse** + **PostToolUseFailure**, matcher `Bash|PowerShell|…start_process|…interact_with_process`, timeout 60; ghi chú V11365 |
| `web/backend/_v11120_thu_chan_lease.py` | 8 phép · đo sổ theo ký tự (lỗi 3.4) · gỡ khoá phiên khác (3.5) | 16 phép (A1–A5) · đo theo byte · ghi sổ an toàn · khoá phiên khác ⇒ thoát 3 |
| `docs/phien_20261206/chi_thi_1512/khoa_ghi_kho/thu_cong_chan_tra_khoa.py` | (không có) | phép thử gọi `main()` thật của cổng: C1 chặn ⇒ trả · C2 sạch ⇒ giữ cờ tự trả, hook trả · C3 khoá giữ có chủ ý ⇒ không trả |

- Tin nhắn riêng gửi phiên Hermes 13:0x: cơ chế tự trả, danh sách tệp đừng stage, đề xuất HM-xx. Phiên Hermes nhận, ghi chỉ mục `SO_HIEU_HM.md`, dùng HM-03
  cho việc kế tiếp.
- Bốn mặt nâng version (`ghi_tai_lieu_v11365.py`) + một dòng sổ tương tác owner. Không đổi mục theo dõi, không đổi sổ quyết định: việc này là công cụ máy dev
  owner giao em tự quyết, không đổi số / hành vi hệ dự đoán.

## 6. Cổng kiểm

Không có phiếu cài 6 mục: bản này **không cài gì lên máy chủ** (PRJ-INSTALL-CHECKLIST-001 chỉ áp dụng cho lần cài lên máy chủ). Hook có hiệu lực trên máy dev
ngay khi lưu `.claude/settings.json`.

| phép | kết quả |
|---|---|
| `_v11120_thu_chan_lease.py` (khoá trống) | `LEASE_GATE=DAT` · 16/16 — S1 · D4 · D1 ×2 · D2 · D3 ×2 · S2 · A1 · A2 · A4 · A3 · A5 ×4; sổ điểm danh trước = sau 219.433 byte |
| chốt «phiên khác đang giữ khoá» (khoá giả của phiên khác) | thoát 3 · `LEASE_GATE=CHUA_CHAY` · tệp khoá y nguyên từng byte ⇒ `CHOT_V11365=DAT` |
| `khoa_ghi_kho/thu_cong_chan_tra_khoa.py` | `THU_CONG_TRA_KHOA=DAT` · 3/3 |
| `_v20261207_thu_chan_gio_cam.py` (cùng đọc `cong_git_commit`) | `THU_CHAN_GIO_CAM=DAT` · 146/146 |
| hook trong phiên thật (phiên Hermes, commit `41a6b40`) | `LEASE_TU_TRA` + `TRA_KHOA_SAU_COMMIT DA_TRA` 13:04:26; `--xem` ⇒ TRỐNG |
| `py_compile` 4 tệp + `json.load` cấu hình | đạt · cấu hình có 4 nhóm hook (SessionStart · PreToolUse · PostToolUse · PostToolUseFailure) |

Cổng tài liệu + bộ lọc công khai + cổng báo cáo + commit của chính bản này: `CONVERSATION_CONTEXT_V11365`.

## 7. Vướng vấp

- Lần chạy bộ thử 12:57 trượt ca D3 — tưởng do sửa mới, đo ra là lỗi byte/ký tự có từ trước (3.4).
- Lần chạy 13:04 trùng lúc phiên Hermes commit ⇒ bộ thử tạm gỡ khoá của họ rồi trả lại (3.5). Không hại, nhưng sai nguyên tắc ⇒ thêm chốt.
- Tệp hook + cấu hình nằm trong **cây làm việc chung**: phiên Hermes chạy bản sửa của em (chưa commit) ngay khi em lưu. Đó là lý do tin nhắn liệt kê các tệp
  phiên kia không được stage.
- Phiên Hermes tự ghi lại hai tệp ghi nhớ dùng chung (`tra-lease-ghi-kho-sau-commit` · `so-hieu-hm-ban-giao-hermes`) ngay sau tin nhắn — em đọc lại, nội dung
  đúng, không sửa.

## 8. Gỡ về

Kho: `git revert` commit của bản này — trả `cong_git_commit.py` về `--lay` không cờ, bỏ hai nhóm hook PostToolUse / PostToolUseFailure, bỏ
`tra_khoa_sau_commit.py`. Khoá đang có cờ `tu_tra` sau khi gỡ: mã cũ bỏ qua trường lạ, hành vi trở lại như trước V11365 (khoá nằm lại, `--tra` tay). Máy chủ:
không có gì để gỡ.

## 9. Theo dõi tiếp

| việc | ai | chặn ở đâu |
|---|---|---|
| Lần commit kế tiếp của phiên này: `--xem` phải TRỐNG ngay sau commit (khoá cổng lấy) — bằng chứng hook chạy trong phiên này | agent | lượt commit V11365 |
| Phiên Hermes dùng HM-xx, chỉ mục `docs/ban_giao_hermes/SO_HIEU_HM.md`; lượt cài Hermes lên máy chủ ⇒ xin số V + phiếu cài | phiên Hermes | — |
| FU-539 lượt tự nhiên 17:05 → 04:45 (`doc_tu_nhien_539d.py`) · lượt cào 18:50 · FU-493 D7 | agent | chờ giờ |
| **FU-493 Phần 1 — D1–D8** (D3 + D4 phải cài trước Chủ Nhật 20/12 02:00) | anh | chưa trả lời |
| FU-496 xem trên trình duyệt · prompt chọn (a)/(b)/(c) | anh | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «em xem linh động xử lý đi … hoặc phiên hermest tạo 1 khóa , 1 số hiệu riêng cho dễ hiểu và độc lập luôn vậy?» — 15/12/2026 ~12:58 | `docs/SO_TUONG_TAC_OWNER.md` (dòng kết quả V11365) |
| `CODE_DID` (trước) | cổng commit giành khoá, không bước nào trả ⇒ khoá nằm lại; ca thật 23:31 tối 14/12 và 12:51 trưa 15/12 | `cong_git_commit.py` bản HEAD `THAM_SO` · sổ điểm danh |
| `CODE_DID` (sau) | khoá cổng mang `tu_tra`, hook sau-commit trả; phiên thật 13:04:26 | `khoa_ghi_kho/so_diem_danh_tu_tra_that_1304.txt` · `_v11120_session_lease.py` `tra_neu_cong` |
| `DOC_SAID` | docstring `_v11120_session_lease.py`: «Cùng phiên gọi lại ⇒ cho qua, nên commit nhiều lần trong một phiên không bị tự chặn» — đúng cho phiên giữ khoá, im lặng về phiên kia | `cong_git_commit.py` chú thích `THAM_SO` |

**Lệch đã thấy:** `DOC_SAID` (chỉ nói phiên giữ khoá không tự chặn mình) ≠ `CODE_DID` thật (phiên kia bị chặn tới khi trả tay) ⇒ sửa mã + thêm mục «V11365 —
lease của cổng commit TỰ TRẢ» vào docstring. `OWNER_SAID` (nêu «tạo 1 khóa» riêng) ↔ `CODE_DID`: không tách khoá, vì lý do 3.2; mục đích owner nêu
(«độc lập») đạt bằng khoá tự trả + số hiệu HM-xx.

TanPhatAI cần làm: ghi khoá ghi kho `_v11120` từ V11365 **tự trả sau mỗi `git commit`** (hook `tra_khoa_sau_commit.py`, đã chạy thật 13:04:26) — phiên song
song không còn chặn nhau sau commit; ghi việc bàn giao Hermes dùng dãy **HM-xx** (HM-01 `3d8689b` · HM-02 `41a6b40`, chỉ mục
`docs/ban_giao_hermes/SO_HIEU_HM.md`), **không** mang số V, không vào bốn mặt — đừng tìm bản V cho các commit HM; theo dõi FU-493 Phần 1 (D1–D8) vẫn chưa có
câu trả lời của anh, D3 + D4 trước 20/12 02:00. Code đi trước tài liệu: hook có hiệu lực từ ~13:03 trước khi ghi sổ — dòng sổ tương tác 15/12 ~12:58
(kết quả · V11365).
