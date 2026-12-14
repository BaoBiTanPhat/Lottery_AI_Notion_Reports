# REPORT V11358 — G6: đổi nhãn tiền «THẬT» ⇒ «mô phỏng» + chú giải soát bundle đúng phạm vi; rút lại RL-127 ở báo cáo V11356

**Ngày:** 15/12/2026 (03:00 → 03:3x) · **Tầng:** ĐÃ CÀI (DEPLOYED) 03:07:40 · ĐÃ KIỂM SAU CÀI 03:08 bằng máy (chạy đúng như cron trên máy chủ) ·
**chưa chạy tự nhiên** — lượt cron đầu tiên 20:30 ngày 01/01/2027 (FU-501) · **Căn cứ:** QD-102 (f) và phạm vi «rút lại câu G6 vượt phạm vi + đổi nhãn
«THẬT» (đụng máy chủ thì theo phiếu cài)» · QD-097 (phiếu cài) · PRJ-RETRACTION-001.

## 1. Tóm tắt

- Script tổng kết tháng G6 (`web/backend/_v11212_tong_ket.py`) in cột tiền là «THẬT» dù tiền tính bằng thước giả định 50 điểm/số/đài trên kết
  quả đã ghi. Nay in «mô phỏng», thêm một dòng ghi chú ở mục [3] («không phải tiền chơi thật, không dùng làm cổng; /pnl-tracker là sổ anh tự nhập,
  không phải thước đo»). Số không đổi: chạy bản cũ và bản mới trên cùng DB thật của máy chủ (chỉ đọc) ⇒ chỉ khác đúng 20 dòng chữ + 1 dòng ghi chú.
- Chú giải mục [8] «soát bundle» nói quá: phép đo chỉ so hai trường (bạch thủ + phiên bản) mà câu cũ kết luận về mọi lần ghi. Đã sửa chú giải
  trong script và **rút lại RL-127** ở báo cáo V11356 §3.3 (kho riêng + kho công khai), kèm một **ghi chú nhãn** ở bảng /choi của V11356.
- Cài 03:07:40 theo phiếu 6 mục, không khởi động lại (PID giữ nguyên), crontab không đổi, nội dung dòng cũ 4 bảng khoá giữ nguyên.
- Bản tin đầu phiên mục [7] (`_v10920_session_start.py`, chỉ chạy trên máy dev) in nhãn «mô phỏng»; đọc được cả bản chép cũ lẫn mới.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 02:10:51 | «xem và xử lý tiếp nha em» — kèm bài TanPhatAI dán nguyên khối (`docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

Phần bài liên quan bản này (chữ TanPhatAI, mục E + khối chỉ thị):

> Báo cáo dùng mức cược giả định nhưng vẫn có chữ **"THẬT"**, dễ gây hiểu nhầm. Em đề nghị đổi nhãn rõ là **"mô phỏng theo kết quả đã ghi"** …
> `/pnl-tracker` là sổ anh nhập để nhìn trực quan lời lỗ, **không phải thước đo hay điều kiện đánh giá dự đoán**.
> Thêm nữa, 485 trường hợp khớp bạch thủ và phiên bản là bằng chứng hữu ích **trong phạm vi hai trường đó**; còn 16 trường hợp thiếu ảnh chụp.

Không có yêu cầu trực tiếp nào khác trong phiên tới lúc viết báo cáo này.

## 3. Đào bới / phát hiện

1. **Chỗ in nhãn tiền trong script G6:** mục [2] (dòng tổng từng sản phẩm × miền, 9 dòng) · [3] (tiêu đề 3 bảng tháng) · [3b] (tiêu đề + dòng «◆») ·
   [6] (tiêu đề + đầu bảng + câu giải thích) · [6b] (câu dẫn + đầu bảng). Docstring dòng 10 đã nói «không phải số tiền owner thật sự đã đánh» —
   nhưng phần in ra không nhắc lại, người đọc log chỉ thấy chữ «THẬT».
2. **Câu chú giải [8] vượt phạm vi — xác nhận từ mã:** phép [8] chỉ `SELECT bach_thu, bundle_version` rồi so với ảnh chụp `t10_chot`. Sau giờ xổ,
   bước chấm `database.py:4942` vẫn ghi 5 cột trạng thái + `verified_at` + `updated_at` mà không tăng phiên bản ⇒ câu cũ sai thật, không chỉ là
   cách nói. Các trường số khác (lô 2 số, xiên …) chưa được so; 16 lượt 07–08/2026 không có ảnh chụp. Con số KHỚP 485 · LỆCH 0 không đổi.
3. **Ai đọc đầu ra G6:** bản tin đầu phiên [7] đọc bản chép log theo **vị trí cột** (không theo chữ «THẬT») ⇒ đổi nhãn không làm hỏng việc đọc bản
   chép cũ 01/12; chỉ chữ hiển thị đổi. 14 script khác import `_v11212_tong_ket` để dùng **hàm** (`cuoc` · `bundle` · `khoa_choi` …), không đọc chữ in
   ra — đã soát từng tệp.
4. **Nơi câu vượt phạm vi đã công bố:** REPORT_V11356 §3.3 (kho riêng + công khai) và chú giải / docstring của script. CHANGELOG · SSOT · mục FU-501
   của V11356 chỉ ghi con số, không có câu đó.
5. **Nhãn «THẬT» còn ở 137 dòng bằng chứng đo cũ** (đúc kết 29/11, G2, các phép đo 01–05/12, kết quả cài V11356) — đó là kết quả đã commit, cùng
   nghĩa «tính trên kết quả đã ghi»; viết lại bằng chứng cũ là sửa lịch sử (RM-17) ⇒ giữ, phân loại trong phép quét ngược (mục 6).

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đổi chữ in, không đổi phép tính:** chỉ thị là sửa nhãn và phạm vi lời kết; đổi cách tính phải trình riêng. Phép thử so đầu ra cũ ↔ mới
  sau khi thay đúng bảng nhãn — bảo đảm không có gì khác bị đổi theo.
- **Rút lại theo PRJ-RETRACTION-001** ở đúng chỗ đã công bố (V11356 §3.3, cả hai kho), qua công cụ chèn có cổng `_v11085`; nhãn «THẬT» không phải
  số sai ⇒ ghi chú nhãn, không lập RL riêng.
- **Cài ngay trong đêm:** đã duyệt trong phạm vi QD-102; kiểm trước trên máy chủ sạch; 03:07 ngoài mọi khung cấm (lần gõ đầu lúc 03:06 bị cổng giờ
  cấm chặn đúng phút :04–:06).

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| cột / dòng tiền G6 | «THẬT» · «thật» ([2] [3] [3b] [6] [6b], 20 dòng) | «mô phỏng»; [6] «MÔ PHỎNG theo kết quả đã ghi (ngoài cửa sổ)» | V11358 · cài 15/12 03:07 | `thu_g6_nhan.py` N1–N4 · máy chủ M1–M3 |
| ghi chú tiền ở [3] | không có | «tiền «mô phỏng» = tính theo thước giả định trên kết quả đã ghi — KHÔNG phải tiền chơi thật, KHÔNG dùng làm cổng; /pnl-tracker là sổ owner tự nhập, không phải thước đo» | V11358 | N3 |
| chú giải [8] | kết luận về mọi lần ghi sau lúc chốt (RL-127) | «KHOP = cùng bạch thủ + cùng phiên bản với ảnh chụp lúc chốt (CHỈ hai trường này — không chứng minh các trường khác của bundle chưa từng đổi; `updated_at` đổi sau giờ xổ là bình thường)» | V11358 | N3 · M2 |
| bản tin đầu phiên [7] | «· THẬT -73.6tr …» | «· mô phỏng -73.6tr …» (đọc theo vị trí cột như cũ) | V11358 (máy dev) | N5 · N6 |
| REPORT_V11356 §3.3 + bảng /choi | câu vượt phạm vi · cột «THẬT» không chú thích | ghi chú **ĐÍNH CHÍNH RL-127** ngay dưới câu gốc + **GHI CHÚ NHÃN** dưới bảng (kho riêng + công khai) | V11358 | `rut_lai_rl127.py --thu-chan` 3/3 trước và sau khi chèn |
| sổ rút lại | 126 mục | RL-127 (chỗ gốc · nguyên văn · điều đúng + phép đo · quyết định đã dựa vào: không có) | V11358 | `_v11085` |

Tệp: `docs/phien_20261206/chi_thi_1512/g6_nhan/` — `thu_g6_nhan.py` · `khoi7_ban_tin_cu_20261215_0247.txt` (khối [7] mã cũ in lúc 02:47, mốc so) ·
`phieu_cai_g6_nhan.md` · `quet_nguoc_g6_nhan.py`; `chi_thi_1512/rut_lai_rl127.py`.

## 6. Cổng kiểm

**Phiếu cài 6 mục** (`g6_nhan/phieu_cai_g6_nhan.md`, trích):

| # | mục | nội dung |
|---|---|---|
| 1 | Quyền | công cụ đo chạy bằng cron, đọc DB `mode=ro`, không ghi bảng, không mở route, không đổi ai xem / sửa |
| 2 | Giờ cấm | cài 03:07:40 — ngoài 05:00–06:30 / 15:00–18:45, ngoài phút :04–:06 (lần gõ 03:06 bị chặn), tránh 03:15–03:25 |
| 3 | Phép kiểm riêng | máy dev `thu_g6_nhan.py` 6/6 · máy chủ kiểm trước 03:05 M1–M4 |
| 4 | Điểm dừng | sha lạ · biên dịch lỗi · PID đổi · health ≠ 200 · khách hết bị chặn · crontab đổi · bảng khoá lệch · chạy thật không ra `XONG` + 4 dòng ◆ · còn nhãn cũ |
| 5 | Gỡ về | mục 8 |
| 6 | Kiểm sau cài | chạy đúng như cron trên máy chủ (thứ đang phục vụ) — mục dưới |

**Máy dev — `thu_g6_nhan.py` (bản cũ ghim `c1f47db`, DB mini chỉ để so cơ chế): `THU_G6_NHAN=DAT 6/6`**

| ca | kết quả |
|---|---|
| N1 `--den` mới nhất | đầu ra mới = đầu ra cũ sau khi thay bảng nhãn, từng dòng, mọi mục; 20 dòng đổi chữ ([2] 9 · [3] 3 · [3b] 2 · [6] 3 · [6b] 2 · [8] 1) + 1 dòng ghi chú |
| N2 `--den 2026-12-01` (số đã công bố lượt 01/12) | như N1 (18 dòng — chưa có [6b]) |
| N3 | đầu ra mới sạch nhãn cũ, có dòng ghi chú, chú giải [8] đúng phạm vi |
| N4 thử chặn | phép N3 chạy trên đầu ra CŨ bắt 22 lỗi |
| N5 | khối [7] bản tin đầu phiên (mã mới) = khối mã cũ in lúc 02:47 sau khi thay nhãn — đúng 3 dòng đổi |
| N6 thử chặn | khối [7] cũ chưa thay ≠ mã mới |

**Máy chủ — kiểm trước 03:05 (`cai_g6_nhan.py`, DB thật chỉ đọc, bản mới ở thư mục tạm đã xoá): `KIEM_TRUOC_G6_NHAN=DAT`**
M1 bản đang phục vụ và bản mới cùng thoát 0, không mục nào khác ngoài bảng nhãn · M2 phép kiểm sau cài sạch trên bản mới · M3 cùng phép chạy trên
mã cũ bắt 22 lỗi, **đều là nhãn** (phép kiểm sau cài đã chạy thử trên mã cũ) · M4 thư mục tạm đã xoá.

**Kiểm sau cài 03:08 (`CAI_G6_NHAN=DAT`):** sha tệp trên máy chủ = bản đã thử · PID 3965434 giữ nguyên · health 200 · khách vẫn bị chặn · crontab
không đổi · chạy đúng như cron ⇒ `TONG_KET_V11212=XONG` + 4 dòng ◆ + không còn nhãn cũ · nội dung dòng cũ 4 bảng khoá giữ nguyên. Bốn dòng ◆ của
lượt chạy kiểm:

```
◆ cổng nguồn rỗng: ĐẠT — 15/15 nguồn sống · 12/12 → 14/12
◆ /choi tách 02/12: trước 02/12 399 miền-ngày mô phỏng +8.4tr / kỳ vọng -24.7tr (z +0.43) · từ 02/12 37 miền-ngày mô phỏng +19.7tr / kỳ vọng -2.4tr (z +0.92) — |z| < 2 cả hai đoạn ⇒ trong vùng may rủi
◆ soát bundle (FU-478): KHOP 485 · LECH 0 · KHONG_LOG 16 · 2026-07-01 → 2026-12-14
◆ cổng lợi thế (14/12, cửa sổ 90 ngày): ĐÓNG cả 3 miền — «mở» do may là chuyện bình thường, không dùng để đặt tiền (QD-086 C9)
```

Đoạn từ 02/12 (37 miền-ngày) là **chưa được phép kết luận** (RM-04); tiền ở đây là mô phỏng theo thước giả định.

**Rút lại — `rut_lai_rl127.py --thu-chan`:** câu dựng sẵn không kèm ghi chú ⇒ cổng `_v11085` CHẶN, kèm ghi chú ⇒ QUA; V11356 hai kho trước khi chèn ⇒
cổng bắt 1 chỗ mỗi kho; sau khi chèn ⇒ 0 chỗ, có ghi chú nhãn — `THU_CHAN_RL127=DAT 3/3` cả hai lượt.

**Quét ngược §60 (`quet_nguoc_g6_nhan.py`, toàn kho trừ thư mục sao chép + .git): `QUET_NGUOC_G6_NHAN=DAT`, 0 chưa phân loại; thử chặn 4/4**

| họ | nhãn |
|---|---|
| H1 câu đã rút RL-127 | ĐÃ RÚT 3 · SỔ RÚT LẠI 2 · QUYẾT ĐỊNH TRÍCH TRONG NGOẶC 3 · BẰNG CHỨNG CŨ 2 · CÔNG CỤ VIỆC NÀY 11 |
| H2 nhãn tiền cũ trong mã đang chạy họ G6 | **0** |
| H3 nhãn tiền cũ ở tệp khác | BẰNG CHỨNG CŨ 137 · SỔ QUẢN TRỊ (mục cũ, sổ chỉ thêm đầu) 3 · TỰ SINH 3 · BÁO CÁO ĐÃ CÓ GHI CHÚ NHÃN 2 · CÔNG CỤ VIỆC NÀY 17 |

## 7. Vướng vấp

- Lần gõ lệnh cài đầu tiên lúc 03:06 bị cổng giờ cấm chặn (phút :04–:06) ba lần liền — chờ sang 03:07 rồi chạy lại, không đổi chữ lệnh.
- Bộ thử lần đầu báo mục [9] khác: bản cũ chép ra thư mục tạm không nạp được mô-đun ngưỡng cổng lợi thế (in câu dự phòng) — lỗi môi trường thử,
  không phải nhãn. Sửa: thêm `web/backend` vào đường tìm mô-đun (sau thư mục bản cũ), giống máy chủ.
- Phép đếm số dòng đổi lần đầu ra 110 — đếm theo cặp dòng bị lệch vì dòng ghi chú chèn thêm. Đếm lại từng dòng: 20.
- Mốc so khối [7]: bản tin đã commit ở `c1f47db` là bản 03/12 (khác nội dung) ⇒ chụp khối [7] mã cũ in lúc 02:47 hôm nay vào tệp mốc riêng.

## 8. Gỡ về

`python docs/phien_20261206/chi_thi_1512/g6_nhan/cai_g6_nhan.py --go-ve` — trả bản cũ (so sha trước khi chép), so sha sau; không khởi động lại, < 1
phút. Kho: `git revert` commit V11358 (script + bản tin đầu phiên). Ghi chú RL-127 / ghi chú nhãn ở V11356 là ghi chú thêm — giữ kể cả khi gỡ script.

## 9. Theo dõi tiếp

| việc | trạng thái | ai | chặn ở đâu |
|---|---|---|---|
| FU-501 lượt G6 01/01/2027 | đã cài (nay có nhãn mới) · đã kiểm sau cài · **chưa chạy tự nhiên** | agent | cron 20:30 ngày 01/01; đọc: `XONG` + 4 dòng ◆ + nhãn «mô phỏng» |
| FU-496 «Hiệu quả» · F · v2-5 | chờ anh chọn A/B từng khung | owner | câu hỏi cuối tin |
| FU-493: bản trình F1/F2 + D1–D5 (trước 20/12 02:00) · báo động lượt kẹt/thiếu AI · D6 · D8 | bản sau | agent → owner | D1–D6 cài phải trình trước; D8 cần mã QD mới |
| FU-539: lượt cào tự nhiên 15/12 từng miền + thử nhánh lỗi | hẹn giờ nền 18:50 | agent | giờ xổ |
| Prompt: nội dung thật gửi từng hãng | bản sau | agent | chỉ đọc |
| Bảng việc mở (đã cài / đã kiểm sau cài / đã chạy tự nhiên) | bản sau | agent | — |
| FU-183 · một mục hoãn | như cũ | — | hạn 26/02 · 02/03 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xem và xử lý tiếp nha em» — 15/12/2026 02:10:51 | dấu giờ bản ghi phiên; `chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md` |
| (TanPhatAI viết, owner chuyển) | «đổi nhãn rõ là "mô phỏng theo kết quả đã ghi"» · «485 … hữu ích trong phạm vi hai trường đó» | cùng tệp, mục E |
| `CODE_DID` | phép [8] chỉ so `bach_thu` + `bundle_version`; `database.py:4942` ghi trạng thái + `updated_at` sau giờ xổ; script mới cài 03:07:40, PID giữ nguyên, 4 dòng ◆ như trên | `_v11212_tong_ket.py` `phan_8_soat_bundle` · `g6_nhan/thu_g6_nhan_out.txt` · kết quả cài (kho riêng) |
| `DOC_SAID` | V11356 §3.3: câu kết luận về mọi lần ghi sau lúc chốt; bảng /choi cột «THẬT» | `docs/phien_20261206/bao_cao/REPORT_V11356.md` §3.2 · §3.3 |

**Lệch đã thấy:** `DOC_SAID` (V11356 §3.3) ≠ `CODE_DID` (`database.py:4942` có ghi sau giờ xổ) ⇒ RL-127. `DOC_SAID` (nhãn «THẬT») ≠ `CODE_DID` (thước
giả định) ⇒ đổi nhãn + ghi chú nhãn.

TanPhatAI cần làm: cập nhật «00 · Current Control» lên V11358 — G6 in tiền «mô phỏng» (không phải tiền chơi thật, không dùng làm cổng), chú giải soát bundle chỉ trong phạm vi hai trường; RL-127 đã chèn ở V11356 §3.3 (kho công khai); FU-501 vẫn chờ lượt cron tự nhiên 01/01/2027 (đã cài · đã kiểm sau cài · chưa chạy tự nhiên).
