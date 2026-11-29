# V11213 — Owner duyệt gói GỌN: G1 đóng hẳn mục tiêu «nâng tỉ lệ trúng» (QD-085 · cổng K4 · luật đủ sáu mặt) · G3a ngưng nạp API · demo `/choi` trung thực · công cụ crontab G2/G6

> **Phiên bản:** V11213 · **Ngày:** 29/11/2026 12:06 → ~12:55 ICT · **Repo riêng:** `acf6816` · **governance_seq:** 527 · **Quyết định:** QD-085
> · **Tầng (RM-12):** `CODE_PUSHED` cho cổng K4 (cổng commit chạy ở máy dev, đã thử chặn) · luật và sổ `REPORT_PROVEN` · **runtime và crontab VPS
> không đổi** · trang `/choi` sống không đổi (chỉ demo).

## 1. Tóm tắt

- Owner duyệt gói GỌN G1–G6 (V11212) ⇒ **QD-085**. Thi hành đúng điều kiện từng mục: G1 làm ngay; G2 soát trước rồi mới dừng; G3b chạy khô rồi
  trình; G4 demo trước; G5 owner tự quyết; G6 cài cùng lúc sửa crontab.
- **G1 xong và có cổng máy:** luật `PRJ-EXPERIMENT-GATE-001` thêm khoản 5 «ĐÓNG HẲN mục tiêu nâng tỉ lệ trúng» ở đủ sáu mặt; cổng thử nghiệm thêm
  **K4** — mọi thử nghiệm bắt đầu từ 29/11 phải có owner duyệt mã QD, kể cả thử nghiệm nhỏ dưới 120 ngày. Thử chặn 11/11 ca + thử trên git thật.
- **G3a:** ngưng nạp thêm tiền API — khi hãng hết tiền, cách ly tự xử; 11–24/11 không có Opus vẫn ra bundle đủ 14/14 ngày cả 3 miền.
- **G4:** demo `/choi` trung thực, dữ liệu thật; owner đã trả lời Câu 2 (giữ nhãn + thêm dòng) và Câu 3 (bỏ bảng mức đánh) — đã áp; Câu 1 owner hỏi lại
  lý do ⇒ trả lời ở V11214.
- **G2/G6:** công cụ sửa crontab đã chạy khô trên VPS; crontab chưa đổi — đang soát 38 script.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn |
|---|---|
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* |
| 29/11 ~12:35 | *«Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?»* |

Câu 1 và câu cuối thuộc báo cáo V11214 (tính lại toàn bộ phương pháp); báo cáo này ghi Câu 2 · Câu 3 (đã áp vào demo).

## 3. Đào bới / phát hiện

1. Luật `PRJ-EXPERIMENT-GATE-001` có mặt ở 6/6 mặt với cùng một đoạn văn bản — sửa một đoạn giống hệt ở 4 mặt sửa tay, sinh lại 2 mặt.
2. Cổng V11208 chỉ đòi owner duyệt khi n cần > 120 ngày ⇒ một thử nghiệm nhỏ (vd. 15 ngày) vẫn lọt — không khớp «đóng hẳn». Thêm K4.
3. Bộ kiểm sổ quyết định chạy `[python, *chay_lenh]` ⇒ phép máy của QD-085 dùng được tham số `--thu-chan`.
4. Trang `/choi` hiện «P&L 60 ngày (cơ sở chọn — quá khứ)», «Ổn định 2 nửa», «Method khác» — đều là số trong cửa sổ chọn; demo đặt TRƯỚC/SAU.
5. Crontab VPS 73 dòng chạy; công cụ chỉ chú thích hoá dòng (khôi phục được), từ chối guard/chốt/official và khung 15:30–18:15.

## 4. Hướng xử lý và vì sao chọn

- **Cổng máy thay cho lời hứa** (§61): «đóng hẳn» viết thành K4 trong cổng commit, có thử chặn (RM-15).
- **Không dừng gì trước khi soát người đọc** (RM-20): G2 cần soát đủ 38 script + phản biện hai chiều; công cụ dựng trước, cài sau.
- **G3b không đổi roster/§59 hôm nay**: đường official — chạy khô trước, owner xem rồi mới chuyển (ghi trong QD-085).
- **Demo trước, trang sống sau** (luật giao diện owner).

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| sổ quyết định | QD-084 «đóng băng» | QD-085 «đóng hẳn» + liên kết hai chiều với QD-084 (RM-19) | V11213 | QD-085 🟢 khớp 1/1 · 0 TRÔI |
| luật | khoản 1–4 | khoản 5 + `PRJ_EXPERIMENT_AFTER_CLOSURE` — 6/6 mặt | V11213 | «SÁU MẶT ĐỒNG BỘ» · «không mục nào biến mất» |
| cổng thử nghiệm | > 120 ngày mới cần owner | K4: mọi thử nghiệm từ 29/11 cần owner mã QD | V11213 | 11/11 ca · git thật: SACH / K1 CHẶN / K4 CHẶN / SACH |
| sổ đăng ký | `moc_dong_bang` | + `moc_dong_han`, `_luat_dong_han` | V11213 | JSON hợp lệ |
| demo `/choi` | — | `web/frontend/_v11213_demo_choi_trung_thuc.html` v2 | V11213 | đủ 6 thẻ, mọi khối vẽ được; trang sống không đổi |
| crontab | — | `_v11213_crontab_g2.py` (chạy khô) | V11213 | 73 → 72 khi thử 2 script + G6; chặn guard; crontab md5 không đổi |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| `_v11208_cong_thu_nghiem.py --thu-chan` | `THU_CHAN_V11208=DAT (11 ca)` |
| `_v10925_rule_sync_check.py` · `_v11027_so_muc_quan_tri.py` | đồng bộ · không mất mục |
| `_v10920_decision_ledger.py` | «KHÔNG CÓ QUYẾT ĐỊNH NÀO BỊ TRÔI» |
| `_v11062_nang_version.py --kiem` | ĐẠT · seq 527 |
| `_v10921_report_gate.py` ① ② | xem `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- Lần đầu sửa script bằng lệnh thay chuỗi không khớp (khác một ký tự xuống dòng) — dùng công cụ sửa trực tiếp; không ảnh hưởng số liệu.
- Demo v1 hiện «+0tr/ngày» cho MN do làm tròn 1 chữ số — sửa hiển thị 2 chữ số (+0,04tr/ngày).

## 8. Gỡ về

`git revert acf6816` (cổng K4 · luật 6 mặt · sổ quyết định · sổ đăng ký); sao lưu `backups/*_pre_v11213` ở kho riêng. Runtime và crontab chưa đổi
nên không có gì để gỡ trên VPS.

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu |
|---|---|---|
| FU-469 — G2 dừng job thử nghiệm (sau soát 38 script) + G6 lệnh tháng/năm | đang soát | kho riêng `docs/FOLLOW_UP_TRACKER.md` · hạn 01/12 |
| FU-470 — G3b chạy khô «chỉ model miễn phí» | đang thiết kế | như trên · hạn 03/12 |
| FU-468 — demo `/choi`: Câu 1 (phương pháp cố định) | **owner** (sau V11214) | như trên · hạn 03/12 |
| FU-466 — rút lại số P&L theo khuyến nghị | agent | như trên · hạn 05/12 |
| FU-463 — mật khẩu root (đến hạn hôm nay) | **owner** | kho riêng |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 12:06 duyệt gói theo khuyến nghị; 12:35 chọn nhãn 2, bỏ bảng mức đánh, hỏi lại lý do Câu 1 | kho riêng `docs/SO_TUONG_TAC_OWNER.md` 29/11 |
| `CODE_DID` | cổng K4 chặn thật · luật 6 mặt · demo · công cụ crontab chạy khô | `evidence/KIEM_V11213.txt` · `evidence/demo_choi_v1_V11213.png` |
| `DOC_SAID` | QD-084 «đóng băng» · FU-464 «owner chưa chọn» | kho riêng `docs/OWNER_DECISION_LEDGER.json` · `docs/FOLLOW_UP_TRACKER.md` |

**Lệch:** `DOC_SAID` (QD-084 đóng băng, FU-464 chờ) ≠ `OWNER_SAID` (duyệt gói) ⇒ sửa trong phiên: QD-085, FU-464 `CLOSED`, liên kết thay thế.

**TanPhatAI cần làm:** ghi QD-085 (gói GỌN đã duyệt; mục tiêu «nâng tỉ lệ trúng» đóng hẳn; cổng K4) và chính sách G3a (không nạp thêm API); đóng
FU-464; theo dõi FU-469 (G2/G6, hạn 01/12) · FU-470 (G3b chạy khô, hạn 03/12) · FU-468 (Câu 1 demo `/choi`). Code đi trước tài liệu: không —
cổng, luật, sổ, demo cùng commit `acf6816`.
