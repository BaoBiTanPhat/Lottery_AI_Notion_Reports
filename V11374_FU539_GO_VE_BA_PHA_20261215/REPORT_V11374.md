# REPORT V11374 — tối 15/12: FU-539 lệnh gỡ về hai bộ cài sang ba pha + thử lỗi giữa chừng trên bản chép (không cài)

**Ngày:** 15/12/2026 (20:4x–21:1x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 2 và 5 của bài TanPhatAI anh chuyển (QD-104 b · e)
· việc V11372 ghi lại (RM-07) · **Không cài gì, không khởi động lại, không chạy gỡ về thật, không đổi số, không gọi AI.**

**Tầng (RM-12):** `REPORT_PROVEN` **trên bản chép** (thư mục tạm trên máy chủ). Hai bộ cài chỉ sửa trên máy dev; mã đang phục vụ không đổi.

## 1. Tóm tắt

- **Nguy cơ thật, đo trên thứ đang phục vụ:** bộ cài 539c3 (cài 14/12) không soát tệp đã bị đợt sau đổi. FU-539d (cài 15/12 12:28) đã đổi tiếp
  `scheduler.py`. Trước bản vá, chạy `cai_539c3.py --go-ve` sẽ trả `scheduler.py` về bản 13/12, xoá 5 job bổ sung của FU-539d mà để lại 3 dòng cron và tệp
  cảnh báo của FU-539d. Thử trên bản chép đúng như vậy.
- **Bộ cài FU-539d** bỏ cron ngay đầu rồi mới trả tệp, và chép crontab không soát. Thử trên bản chép:
  - Bản giữ sai băm, lỗi ghi khi chép, hoặc bị dừng khi chép: **cron đã mất trong khi mã vẫn là bản cài**.
  - Bản chép crontab bị cụt mà lệnh vẫn trả mã 0 (giả lập hậu quả xấu nhất của đĩa đầy): **cài crontab 3/181 dòng, mất 178 dòng cron không liên quan**, vẫn
    khởi động lại. Chạy lại không cứu được.
- **Đã vá cả hai sang ba pha:** (1) soát bản giữ; (2) chép hết ra bản tạm và soát băm, kể cả chép và soát crontab; (3) rồi mới thay cron và đổi tên. 539c3 thêm
  chốt chặn tệp đã bị đợt sau đổi.
- **Thử 20 phép trên bản chép:** mã vá **20/20 ĐẠT**, mã cũ (commit `227ce9f`) **11/20 TRƯỢT** (RM-15).
- **Thứ tự gỡ từ nay:** FU-539d trước, 539c3 sau. 539c3 tự chặn nếu FU-539d còn cài.
- **Đúng phạm vi:** đã thử 7 kiểu lỗi giữa chừng trên bản chép. **Chưa thử mất điện, chưa thử đĩa đầy thật, chưa chạy gỡ về thật.**

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | việc «đưa lệnh gỡ hai bộ cài FU-539 sang ba pha + thử bản chép» mà V11372 ghi là việc của agent |

Nguyên văn chỉ thị 5 (bài TanPhatAI, `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`) gồm: *«bổ sung thử gỡ về với lỗi giữa chừng. Phân biệt rõ đã thử bản
sao, đã cài và đã chạy thật»*. Đoạn D: *«Chỉ báo “gỡ về đã kiểm đầy đủ” theo đúng phạm vi thực sự đã thử»*. Không có lời owner nào khác trong khoảng này.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | sha 6 tệp của hai bộ cài trên máy chủ (chỉ đọc, `fu539_go_ve/soat_go_ve_539_1512_out.txt`) | 539c3: 3 tệp là bản cài 539c3, **`scheduler.py` đã bị FU-539d đổi** · FU-539d: 2 tệp là bản cài, `kiem_qd099` không có (kiểu «chỉ cài nếu có») |
| 2 | bản giữ trên máy chủ | 5 bản, mỗi tệp 1 bản, đều đúng băm bản cũ |
| 3 | cron mang dấu FU-539d | 3 dòng (crontab 181 dòng) |
| 4 | chuỗi gỡ 539c3 cũ | trả từng tệp, không soát băm, không chốt chặn đợt sau ⇒ C0 trên bản chép: xoá thay đổi của FU-539d |
| 5 | chuỗi gỡ FU-539d cũ | bỏ cron TRƯỚC, trả từng tệp, chép crontab không soát ⇒ L1–L3: cron mất mà mã vẫn bản cài · L6: cài crontab cụt |
| 6 | bản crontab giữ lúc CÀI FU-539d | còn trên máy chủ (đọc ~21:05): 178 dòng, 0 dòng dấu, khớp «crontab 178 → 181» trong `fu539/cai_fu539d_cai_out.txt` |
| 7 | chỗ còn mô tả gỡ về hai bộ cài | 2 phiếu cài mục 5 · chú thích đầu hai bộ cài · `REPORT_V11347` · `REPORT_V11364` · khối FU-539 cũ trong sổ theo dõi |
| 8 | lần soát đầu (20:47) | xếp nhầm `kiem_qd099` vào «đợt sau đã đổi» vì bỏ qua trường kiểu tệp ⇒ sửa phép soát, chạy lại trước khi dùng kết quả |

## 4. Hướng xử lý và vì sao chọn

Làm theo đúng kiểu đã vá ở hai bộ cài FU-496 (V11372). Một kiểu cho mọi bộ cài thì dễ đọc và dễ thử. FU-539d có thêm cron, nên phần cron chia làm hai:

- **Pha 2** (chưa đụng gì đang chạy): chép crontab, soát bản chép khớp crontab đang chạy, dựng bản mới và soát số dòng.
- **Pha 3**: thay cron trước tiên, rồi mới đổi tên và chuyển tệp cảnh báo, để cron không gọi tới tệp đã chuyển đi.

Bài thử chạy **đúng chuỗi lệnh mà bộ cài gửi đi**. Em bắt chuỗi ngay ở lời gọi gửi lệnh, không dựng lại bằng tay, nên mã cũ và mã vá được thử cùng một cách.
Crontab thật chỉ được đọc. Em đặt thêm một bẫy để mọi lời gọi crontab lọt ra ngoài đều bị chặn.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | soát chỉ đọc sha · bản giữ · cron | `chi_thi_1512/fu539_go_ve/soat_go_ve_539_1512.py` (chỉ kho riêng: gọi máy chủ) · `_out.txt` |
| 2 | vá 539c3: `chan_go_ve()` + `lenh_tra_tep()` ba pha + `y_nghia_ma_go_ve()` | `chi_thi_1412/fu539c3/cai_539c3.py` (kho riêng) |
| 3 | vá FU-539d: `lenh_tra_tep()` ba pha (cron ở pha 2 / đầu pha 3) + `y_nghia_ma_go_ve()` | `chi_thi_1512/fu539/cai_fu539d.py` (kho riêng) |
| 4 | bài thử 20 phép trên bản chép, chạy được trên mã cũ và mã vá | `chi_thi_1512/fu539_go_ve/thu_go_ve_loi_giua_chung_539.py` (kho riêng) · `_out.txt` · `_ma_cu_out.txt` |
| 5 | biên bản (ba trạng thái · soát · cách thử · kết quả · TRƯỚC/SAU · quét ngược · phạm vi) | `chi_thi_1512/fu539_go_ve/GO_VE_BA_PHA_FU539_20261215.md` |
| 6 | ghi chú có ngày vào mục 5 hai phiếu cài (giữ chữ cũ) | `phieu_cai_539c3.md` · `phieu_cai_fu539d.md` |
| 7 | bốn mặt + sổ theo dõi (khối FU-539) + bảng việc mở + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11374.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| bài thử mã vá | `THU_LOI_GIUA_CHUNG_539=DAT` 20/20 · 13 thư mục tạm xoá hết · 6 tệp đang phục vụ không đổi · crontab thật băm `292b311a362cff2e` trước = sau |
| bài thử mã cũ (RM-15) | `THU_LOI_GIUA_CHUNG_539=TRUOT` 11/20 — trượt 539d L1 · L2 · L3 · L6 · L6 chạy lại · 539c3 C0 · L1 · L2 · L3 |
| biên dịch · `bash -n` | hai bộ cài biên dịch được · ba chuỗi lệnh mới qua `bash -n` |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11374_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Lần chạy mã cũ đầu (20:54):** em cắt hẳn vế khởi động lại ở cuối chuỗi. Vì vậy lệnh `mv` chuyển tệp cảnh báo thành lệnh cuối cùng, bash chạy thẳng nó mà
  không tách tiến trình, và `mv` giả không giết được ⇒ ca L4 cho kết quả sai do cách thử. Em sửa bằng cách **thay** vế khởi động lại bằng `echo` cho giữ nguyên
  cấu trúc lệnh thật. Đầu ra lần đầu đã bị ghi đè (cùng tên tệp), các con số lần đầu chỉ còn ở mục này: 10/18, có «mv giả không giết được».
- **Phép soát đầu** xếp nhầm một tệp (mục 3 dòng 8).
- **Chữ báo lỗi pha 2** từng có chữ «crontab lỗi», khiến phép thay lời gọi crontab khớp nhầm vào câu báo ⇒ đổi thành «bản chép cron lỗi».
- Ca L6 chỉ giả lập **hậu quả**: lần đọc crontab đầu ra 3 dòng mà vẫn mã 0. Em chưa biết crontab trên máy chủ có trả mã lỗi khi ghi thiếu không. Nếu có, mã cũ
  đã tự dừng ở ca này.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ. Hai bộ cài: bản trước khi sửa giữ ở máy dev
(`cai_539c3.py.pre_go_ve_ba_pha_1512` · `cai_fu539d.py.pre_go_ve_ba_pha_1512`), trùng commit `227ce9f` ⇒ `git revert` commit bản này. Tài liệu: bốn mặt, sổ theo
dõi, bảng việc mở chỉ thêm khối / dòng.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1: chạy tới hai nhánh chưa thử của bản vá (hết trần chờ 120 giây · lưới soát lại trước ghi / dò); soát lại một tiến trình ngay trước lúc cài | agent — trước khi trình cài | — |
| FU-539 K1–K3 «thử thêm rồi trình cài» / «để nguyên» · E2 | **anh** — cần mã QD | E2 trước 04/02/2027 |
| gỡ về: mất điện / đĩa đầy thật chưa thử · chưa có `sync` trước pha 3 (cả bốn bộ cài ba pha) | agent — nêu khi có lần cài chạm cùng tệp | — |
| họ lỗi RM-07: khoảng 35 bộ cài cũ hơn chưa rà | agent — khi có lần cài mới chạm cùng tệp | — |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| FU-493: thử học lại hỏng + hồi phục trên bản chép · 12 mục chưa xác minh · «D3 có · D4 bản chỉ báo có · D2 b» | agent · **anh** | trước 20/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) · chỉ thị 5 «bổ sung thử gỡ về với lỗi giữa chừng… chỉ báo “gỡ về đã kiểm đầy đủ” theo đúng phạm vi thực sự đã thử» | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · QD-104 (e) |
| `CODE_DID` | mã cũ 11/20 · mã vá 20/20 trên bản chép · máy chủ `scheduler.py` = bản cài FU-539d | `fu539_go_ve/thu_go_ve_loi_giua_chung_539_ma_cu_out.txt` · `…_539_out.txt` · `soat_go_ve_539_1512_out.txt` |
| `DOC_SAID` | phiếu 539c3 mục 5: «Lệnh trả lại 4 tệp + khởi động lại + so sha/PID» | `chi_thi_1412/fu539c3/phieu_cai_539c3.md:57` |

**Lệch phải báo:** `DOC_SAID` ≠ `CODE_DID` từ 15/12 12:28. Phiếu 539c3 ghi «trả lại 4 tệp», nhưng sau khi FU-539d cài, làm theo đúng câu đó sẽ xoá thay
đổi của FU-539d. Đã thêm ghi chú có ngày vào phiếu (giữ chữ cũ), và bộ cài nay tự chặn.

TanPhatAI cần làm: (1) ghi V11374 vào «00 · Current Control»: FU-539 — lệnh gỡ về hai bộ cài FU-539 đã sang ba pha, thử trên bản chép 20/20 (mã cũ 11/20); **không** ghi là «gỡ về đã kiểm đầy đủ» — chưa thử mất điện / đĩa đầy thật, chưa chạy gỡ về thật; (2) thứ tự gỡ: FU-539d trước, 539c3 sau; (3) lượt 04:40 / 04:45 sáng 16/12 · K1–K3 chờ anh. Không có code đi trước tài liệu trong bản này.
