# REPORT V11378 — sáng 16/12: FU-539 — đọc lượt bổ sung 04:40 + cảnh báo 04:45 (chạy tự nhiên đủ một ngày 15/12; không cài)

**Ngày:** 16/12/2026 (04:51–05:3x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 2 của bài TanPhatAI anh chuyển (QD-104 b), và
việc còn lại đã ghi ở FU-539 (V11371 → V11375): «đọc lượt 04:40 + cảnh báo 04:45 lúc 04:51 ngày 16/12». **Không cài gì, không đổi cơ chế đang chạy,
không khởi động lại, không đổi số, không gọi AI.** Máy chủ chỉ bị đọc: DB mở chế độ chỉ đọc, nhật ký tiến trình, tệp nhật ký cảnh báo.

**Tầng (RM-12):** đọc trực tiếp thứ đang phục vụ (`RUNTIME_READ`) cho đúng một ngày chạy tự nhiên (ngày xét 15/12). Không nâng tầng của K1–K3 (vẫn chỉ
`REPORT_PROVEN` trên bản chép, chưa duyệt, chưa cài).

## 1. Tóm tắt

- Hẹn giờ nền chạy bộ đọc lúc **04:54:25**. Kết quả: `TU_NHIEN_539D_0445=DAT`.
  - Lượt bổ sung **04:40** (lượt «sáng hôm sau» của ngày 15/12): ba miền đều **ĐỦ NGAY — không cào**.
  - Cảnh báo **04:45**: `CANH_BAO_CAO=XONG MN=DU MT=DU MB=DU` · 0 Traceback.
  - `system_alerts` loại SCRAPE_* của ngày 15/12: **0**.
  - Số đã chốt (bundle chốt + dự đoán, so bản chụp sau hạn 15:50 / 17:00 / 18:00): **đổi 0 · mất 0 · dòng mới 0** ở cả ba miền.
- Đường đọc riêng (`doi_chieu_tho_539_1512.py`, không dùng chung bộ đọc) lúc **04:55:02**:
  - 6/6 đài đủ con số (MN / MT 18, MB 27) · 2 số cuối giải đặc biệt khớp 6/6 · giải tám khớp 5/5 (MB không có giải tám).
  - Cột số của bundle và dự đoán **không đổi** so hai bản chụp 17:18 / 18:01. Chỉ cột chấm trúng / giờ chấm đổi — bình thường sau giờ xổ.
  - Nhật ký tiến trình: 9 dòng lượt bổ sung, **cùng một PID**, khởi động 15/12 12:28:44 ⇒ không khởi động lại giữa chừng.
- So với lần đọc tối 15/12 (19:51): chỉ thêm ba dòng 04:40 và một lần cảnh báo 04:45; mọi dòng khác trùng.
- ⇒ **Đủ một ngày chạy tự nhiên**, 15/12 17:05 → 16/12 04:45: **9/9 lượt bổ sung · 5/5 lần cảnh báo**, số chốt không đổi.
- **Giới hạn:** cả 9 lượt đều «đủ ngay». Nhánh **phải bổ sung** (đài thiếu thật) và cảnh báo **«thiếu»** chưa gặp lần nào khi chạy tự nhiên — mới chỉ
  thử trên bản chép (V11364, 15/15 ca). Một ngày «đủ» không chứng minh nhánh đó chạy đúng trên máy chủ.
- FU-539 chuyển `DEPLOYED_PENDING_LIVE_VERIFY` → `OWNER_DECISION_NEEDED`. Phần việc của agent đã xong; còn lại là câu của anh: K1–K3 (cần mã QD) và E2
  (cảnh báo giả ngày Tết MB). Hạn mới **04/02/2027** — đó là ngày duy nhất có thật (E2 phải quyết trước Tết); K1–K3 không có hạn cứng.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | chỉ thị 2 (QD-104 b): đọc nốt lượt chạy tự nhiên sáng 16/12 của bộ cào + lượt bổ sung đài thiếu đã cài 15/12 |

Chỉ thị 2, nguyên văn (bài TanPhatAI, `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`), phần FU-539: tái hiện các ca chạy đồng thời / thiếu đài / lỗi
nguồn / ghi dở trên bản sao; không tắt cảnh báo thiếu thật. Từ 18:52:23 tới giờ anh chưa nói thêm lời nào. Tin của phiên Hermes («ok V11378 — phiên
Hermes không giữ và không định dùng số này») chỉ là chốt số V, không phải lời duyệt.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | bộ đọc `fu539/doc_tu_nhien_539d.py --luot 0445 --ngay 2026-12-15` (hẹn giờ nền, chạy 04:54:25) | `TU_NHIEN_539D_0445=DAT` · nhật ký khởi động hiện tại 5/5 job bổ sung · 3 dòng cron cảnh báo đang bật |
| 2 | kết quả xổ ngày 15/12 trong bảng kết quả | MB 1 đài (tạo 18:33:36) · MN 3 đài (16:37:44) · MT 2 đài (17:30:01) · tên đài khớp lịch thứ Ba cả ba miền |
| 3 | xếp loại 9 lượt bổ sung (từ dòng nhật ký thật) | 17:05 MN · 18:05 MT · 19:05 MB · 19:40 ×3 · **04:40 ×3**: cả 9 **ĐỦ NGAY — không cào** |
| 4 | số đã chốt so bản chụp sau hạn của bộ đọc | MN bundle 1 / dự đoán 11 (chụp 15:50) · MT 1 / 11 (17:00) · MB 1 / 11 (18:00): đổi 0 · mất 0 · dòng mới 0 |
| 5 | `system_alerts` loại SCRAPE_* ngày 15/12 | 0 |
| 6 | tệp nhật ký cảnh báo | 22 dòng · sửa lần cuối 16/12 04:45:04 · Traceback 0 · 5 lần chạy (17:10 · 18:10 · 19:10 · 19:45 · **04:45**), lần nào cũng XONG, mọi miền ĐỦ |
| 7 | đường đọc riêng, phần A — nội dung từng dòng kết quả (bộ đọc không mở cột này) | 6/6 đài đủ con số · 2 số cuối giải đặc biệt khớp 6/6 · giải tám khớp 5/5 |
| 8 | đường đọc riêng, phần B — so từng cột với bản chụp 17:18:30 và 18:01:01 | cột số (`bach_thu` · `lo2` · `lo3` · `xien2` · `xien3` · `main_numbers`) **không đổi** ở cả hai bản chụp. Cột đổi: trạng thái chấm, `hit_*`, `verified_at`, `updated_at` |
| 9 | đường đọc riêng, phần B — 7 dòng «mất» ở bản chụp 17:18 | 7 dòng MB `rerun_post_mn`. Bản chụp này làm **trước** hạn chốt MB (17:58), khi dự đoán MB còn được chạy lại ⇒ không phải mốc số chốt của MB (bộ đối chiếu tự in cảnh báo này). Bản chụp 18:01 (sau hạn MB): mất 0 · dòng mới 0 |
| 10 | đường đọc riêng, phần C — nhật ký tiến trình | 9 dòng `BO_SUNG_DAI_SKIP`, cùng PID 4045961 |
| 11 | đường đọc riêng, phần D — tiến trình đang phục vụ | PID 4045961 · khởi động 15/12 12:28:44 — trùng PID ghi ở V11373 ⇒ không khởi động lại từ lần cài QD-103 |
| 12 | so lần đọc 19:51 tối 15/12 ↔ 04:55 sáng 16/12 (diff bỏ CR) | khác đúng ba chỗ: dòng giờ đọc · số dòng nhật ký tiến trình (6729 → 6854) · ba dòng 04:40 mới. Phần A và B trùng từng dòng |

**Giới hạn của phép đo:**

- **Một ngày, một nhánh.** Mọi lượt bổ sung đêm này đều thấy đủ đài và đi nhánh «không cào». Phép đo không nói gì về nhánh cào bổ sung khi thiếu đài, và
  không nói gì về cảnh báo khi thật sự thiếu. Hai nhánh đó mới chỉ có bằng chứng bản chép (V11364: 15/15 ca; mã cũ trượt mọi ca).
- **Bộ đọc và đường đọc riêng cùng đọc một máy chủ**, nhưng theo hai lối khác nhau: bộ đọc dùng bảng nhật ký lịch chạy và băm vài cột; đường đọc riêng mở
  nội dung giải, so từng cột và đọc nhật ký tiến trình. Hai lối cùng ra một kết luận.

## 4. Hướng xử lý và vì sao chọn

**Đọc đúng lúc đã hẹn, chỉ đọc.** Lượt 04:40 và cảnh báo 04:45 là hai mốc cuối của ngày xét 15/12. Hẹn giờ nền đặt từ tối 15/12 chạy bộ đọc lúc 04:51
(chạy thật 04:54:25); đường đọc riêng chạy tay ngay sau đó (04:55:02), trước lượt ML buổi sáng 05:00.

**Không lấy «ĐẠT» của bộ đọc làm bằng chứng duy nhất** (chỉ thị anh chuyển 15/12, mục 2). Đường đọc riêng là tệp khác, không dùng chung hàm, nên một lỗi
của bộ đọc không lặp sang nó.

**Đổi trạng thái FU-539, không đóng.** Phần agent phải làm (đọc đủ một ngày tự nhiên) đã xong. Đóng mục là sai: K1–K3 và E2 còn chờ anh, và nhánh bổ sung
thật chưa gặp tự nhiên. `OWNER_DECISION_NEEDED` nói đúng thứ đang chặn. Hạn đặt **04/02/2027** — hạn của E2 (cảnh báo giả ngày Tết MB 05–08/02/2027,
anh quyết trước 04/02/2027 — đã ghi từ V11366). K1–K3 không có hạn cứng: theo lịch, job cào chính và lượt bổ sung không chồng giờ; rủi ro chỉ có khi job
cào chính chạy trễ (V11371). Em không tự đặt một hạn sớm hơn cho có (RM-06).

**Không mở mục rút lại nào.** Không con số đã công bố nào sai.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | đầu ra bộ đọc lượt 04:45 (hẹn giờ nền) | `chi_thi_1512/fu539/doc_tu_nhien_539d_20261215_0445_out.txt` |
| 2 | đầu ra đường đọc riêng 04:55 | `chi_thi_1512/fu539/doi_chieu_tho_539_20261215_0455_out.txt` |
| 3 | bốn mặt + sổ theo dõi (khối FU-539) + bảng việc mở + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11378.py` |

Hai bộ đọc (`doc_tu_nhien_539d.py` · `doi_chieu_tho_539_1512.py`) đã có từ V11366 / V11371, bản này không sửa dòng nào. Chúng mở kết nối máy chủ nên chỉ ở
kho riêng; đầu ra không chứa địa chỉ, đường dẫn tuyệt đối hay bí mật nào (soát bằng tìm chuỗi trước khi đăng).

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| bộ đọc lượt 04:45 | `TU_NHIEN_539D_0445=DAT` · mã thoát 0 |
| đường đọc riêng | chạy xong, mã thoát 0 · cột số không đổi · 6/6 đài đủ |
| diff 19:51 ↔ 04:55 | chỉ ba chỗ khác như mục 3 dòng 12 |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11378_20261216.md` sau khi chạy |

## 7. Vướng vấp

- **Tệp đầu ra hẹn giờ chỉ giữ phần đuôi.** Lệnh hẹn giờ in đuôi kết quả ra màn hình; bản đầy đủ nằm ở tệp `_out` của bộ đọc. Đã đọc bản đầy đủ trước khi
  kết luận.
- **Bản chụp 17:18 làm trước hạn MB.** Đọc thô thấy «mất 7 dòng MB» dễ tưởng là số chốt bị xoá. Thật ra đó là dự đoán MB chạy lại trước hạn 17:58 — bộ
  đối chiếu đã tự in cảnh báo; mốc số chốt của MB là bản chụp 18:01 (mất 0).

## 8. Gỡ về

Không có gì trên máy chủ để gỡ: cả hai bộ đọc chỉ đọc. Ở máy dev, bản này thêm hai tệp đầu ra và ghi khối / dòng vào tài liệu ⇒ `git revert` commit bản
này. Ở kho công khai: `git revert` commit công khai tương ứng.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 K1–K3: «FU-539 K1 + K2 thử thêm rồi trình cài» / «FU-539 K để nguyên» | **anh** — cần mã QD | — |
| FU-539 E2: cảnh báo giả ngày Tết MB 05–08/02/2027 | **anh** | trước 04/02/2027 |
| FU-539: ngày đầu tiên có đài thiếu thật — đọc lượt bổ sung + cảnh báo của ngày đó (nhánh chưa gặp tự nhiên) | agent | khi xảy ra |
| FU-493: «D3 có · D4 bản chỉ báo có · D2 b» (hoặc khác) | **anh** | trước Chủ Nhật 20/12 02:00 |
| FU-493: sửa đếm lỗi của bộ học lại · MB_WATCHDOG | **anh** — cần mã QD | — |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| FU-544 (Hermes) | phiên Hermes | 18/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) · chỉ thị 2 phần FU-539 (QD-104 b) | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` |
| `CODE_DID` | lượt bổ sung 04:40 ĐỦ NGAY ba miền · cảnh báo 04:45 XONG, mọi miền ĐỦ · 0 Traceback · 0 cảnh báo SCRAPE_* · cột số không đổi · cùng PID từ 15/12 12:28:44 | `fu539/doc_tu_nhien_539d_20261215_0445_out.txt` · `fu539/doi_chieu_tho_539_20261215_0455_out.txt` |
| `DOC_SAID` | FU-539 khối V11375: «chờ lượt 04:40 / 04:45 · hạn 16/12» · bảng việc mở dòng FU-539: «⏳ lượt bổ sung 04:40 + cảnh báo 04:45 (16/12)» | `docs/FOLLOW_UP_TRACKER.md` · `chi_thi_1512/BANG_VIEC_MO_20261215.md` |

**Lệch phải báo:** không có. Tài liệu ghi «chờ đọc 04:40 / 04:45»; lượt đó đã chạy đúng giờ và đúng như mô tả. Bản này cập nhật hai chỗ tài liệu theo kết
quả.

TanPhatAI cần làm: (1) ghi V11378 vào «00 · Current Control»: FU-539 — đủ một ngày chạy tự nhiên 15/12 17:05 → 16/12 04:45 (9/9 lượt bổ sung đủ ngay, 5/5 lần cảnh báo XONG, số chốt không đổi, không khởi động lại); trạng thái mới `OWNER_DECISION_NEEDED`, hạn 04/02/2027 (E2); **không** ghi nhánh bổ sung đài thiếu là đã chứng minh trên máy chủ — nhánh đó chưa gặp tự nhiên; (2) vẫn theo dõi: K1–K3 cần mã QD · E2 trước 04/02/2027 · FU-493 D3 / D4 trước Chủ Nhật 20/12 02:00. Không có code đi trước tài liệu trong bản này.
