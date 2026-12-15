# REPORT V11375 — tối 15/12: FU-539 K1 — chạy tới hai nhánh chưa thử của bản vá khoá miền trên bản chép (không cài)

**Ngày:** 15/12/2026 (21:1x–21:3x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 2 của bài TanPhatAI anh chuyển (QD-104 b) · việc
V11371 → V11374 ghi lại là của agent («chạy tới hai nhánh chưa thử của bản vá K1 trước khi trình cài») · **Không cài gì, không khởi động lại, không đổi
số, không gọi AI, không đụng máy chủ.**

**Tầng (RM-12):** `REPORT_PROVEN` **trên bản chép ở máy dev**. Bản vá K1 chưa cài, chưa chạy thật. K1–K3 vẫn chờ anh (cần mã QD).

## 1. Tóm tắt

- K1 là bản vá **thử** khoá miền dùng chung cho job cào chính và lượt bổ sung đài thiếu (V11371), kèm hai lưới «soát lại cờ» ở lượt bổ sung. Hai
  nhánh chưa ai chạy tới: (1) **lượt bổ sung giữ khoá quá trần chờ** ⇒ job cào chính chạy tiếp **không khoá**; (2) **hai lưới soát lại** ngay trước
  khi lượt bổ sung ghi và ngay trước khi nó dò.
- Em dựng hai ca mới cho cả ba miền. **C7a:** job chính hết trần chờ đúng lúc lượt bổ sung sắp ghi. **C7b:** job chính hết trần chờ và dò đúng lúc
  lượt bổ sung sắp dò. Hai nguồn khác nhau một ô ở đài thiếu.
- **Bản vá đủ hai lưới: 6/6 an toàn.** Lượt bổ sung bỏ đúng chỗ, chỉ một luồng dò miền, nội dung và trạng thái chấm khớp dữ liệu cuối.
- **Cùng bản vá bỏ hai lưới: 6/6 rủi ro nặng** (RM-15 — thiếu lưới thì trượt). Miền bị dò hai lần. Ở C7a, job chính ghi lại đài **sau khi miền đã
  dò**. Riêng C7a miền Bắc, **trạng thái chấm dự đoán lệch với dữ liệu cuối**.
- Trần chờ hạ từ 120 xuống 1,5 giây chỉ trong bản chép, logic nhánh giữ nguyên. Bộ thử tự soát: bản thử đặt trần lại 120 trùng từng byte bản vá thử
  của V11371.
- **Chưa thử, nêu thẳng:** khe vài phần nghìn giây giữa lúc soát lại và lúc ghi / dò (lưới thu hẹp chỗ hở, không đóng hẳn) · trần thật 120 giây ·
  cài và chạy thật.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | việc «chạy tới hai nhánh chưa thử của bản vá K1» mà V11371 → V11374 ghi là của agent |

Nguyên văn chỉ thị 2 (bài TanPhatAI, `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`, QD-104 b) yêu cầu tái hiện chạy đồng thời trên bản sao, so
nội dung dữ liệu và trạng thái chấm. Không có lời owner nào khác trong khoảng này.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | đọc bản vá thử `CHO_VA` (7 chỗ thay) trong `fu539/thu_dong_thoi_539.py` | nhánh hết trần ở `_sync_auto_update` (dòng cảnh báo «quá …s — job cào chính chạy tiếp KHÔNG khoá») · lưới trước ghi chèn trước câu «Đọc lại DB NGAY trước khi ghi» · lưới trước dò chèn trước câu «Đủ D1 + D2 ⇒ dò» |
| 2 | thứ tự đọc DB trong `_bo_sung_dai_thieu` (`web/backend/scheduler.py`, không sửa) | đọc lần 1 → cào → (lưới trước ghi) → đọc lại lần 2 → ghi → đọc lần 3 → (lưới trước dò) → dò ⇒ C7b đứng chờ sau lần đọc thứ 3 |
| 3 | 35 ca V11371 có đi vào hai nhánh không | không — khoá luôn nhả trước 120 giây, nên hai nhánh chưa từng chạy |
| 4 | C7a · C7b, bản đủ lưới | 6/6 `AN_TOAN` · mọi lượt `DUNG` đạt (có cảnh báo hết trần, các mốc chờ tới đúng) |
| 5 | C7a · C7b, bản bỏ lưới | 6/6 `RUI_RO` nặng: C7a — G4a · G4b · G8 (MB thêm G5a) · C7b — G8 |
| 6 | C7a miền Bắc bỏ lưới | lượt bổ sung ghi + dò theo bản nguồn thứ nhất; job chính ghi đè Nam Định bằng bản khác một ô rồi dò; `predictions` giữ kết quả chấm theo bản thứ nhất ⇒ lệch dữ liệu cuối |
| 7 | C7b, bản đủ lưới | đài thiếu mang bản của lượt bổ sung (ghi trước); job chính không ghi lại đài đã có, dò trên đúng dữ liệu đó; lượt bổ sung `SKIP «soát lại trước khi dò»` |
| 8 | phép S3 bản đầu | đặt sai (đòi cả miền đúng một `verify_prediction`; job chính tự gọi hai lần khi số đài tăng) ⇒ sửa thành đếm theo luồng trước lần chạy đủ |

## 4. Hướng xử lý và vì sao chọn

Dùng lại nguyên khung bộ thử V11371: cùng nguồn giả, cùng hàm chấm thật, cùng phép kiểm G1–G13. Hai ca mới vì thế so được với 35 ca cũ. Em viết
**tệp mới** `thu_k1_hai_nhanh_539.py` (nhập khung cũ, thay bộ ca trong tiến trình con) thay vì sửa tệp V11371. Như vậy tệp `_out` đã commit của V11371
không bị đè, và bản vá thử K1 không đổi chữ nào.

Mỗi ca chạy hai bản: đủ lưới, và bỏ lưới. Một ca chỉ đạt ở bản đủ lưới thì chưa nói được lưới có tác dụng. Phải thấy bản bỏ lưới trượt (RM-15).

Trần chờ hạ xuống 1,5 giây thay vì đợi 120 giây thật. Lý do: đợi thật thì mỗi lượt chạy thêm 2 phút chờ (12 lượt cộng dồn 24 phút). Đổi lại, phải chứng minh chỉ hằng số này
khác; bộ thử tự soát điều đó và dừng nếu không trùng.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | bộ thử hai nhánh (C7a · C7b × ba miền × hai bản) | `chi_thi_1512/fu539/thu_k1_hai_nhanh_539.py` |
| 2 | chạy đủ 6 ca × 2 bản (15/12 21:24, 84 giây) | `chi_thi_1512/fu539/thu_k1_hai_nhanh_539_out.txt` · `_out.json` |
| 3 | biên bản (việc là gì · cách thử · kết quả · phép đặt sai · TRƯỚC/SAU · phạm vi) | `chi_thi_1512/fu539/K1_HAI_NHANH_FU539_20261215.md` |
| 4 | bốn mặt + sổ theo dõi (khối FU-539) + bảng việc mở + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11375.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| soát «chỉ hằng số trần khác» | bản thử đặt trần lại 120 = đúng từng byte bản vá thử V11371: `ĐÚNG` · bản bỏ lưới không còn câu nào của hai lưới: `ĐÚNG` |
| bài thử | `THU_K1_HAI_NHANH_539: bản vá đủ lưới 6/6 AN_TOAN · bản bỏ lưới 6/6 RUI_RO · 0 lượt KHONG_DUNG_DUOC · HAI_NHANH_DAT=CO` · thư mục tạm xoá 4/4 |
| mã đang phục vụ / kho | `web/backend/scheduler.py` sha `42624287ff805250` (không đổi; trùng bản cài FU-539d trên máy chủ theo V11374) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11375_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Phép S3 bản đầu đặt sai.** Chạy thử riêng `C7a_MN` (`--chi`, không ghi tệp), bản đủ lưới trượt S3. Lý do: job cào chính tự gọi chấm dự đoán hai
  lần khi số đài tăng (một lần buộc chấm lại, một lần thường). Đó là hành vi có sẵn, không phải dò lặp. Em sửa S3 thành đếm theo luồng **trước** lần
  chạy đủ; tệp `_out` là lần chạy sau khi sửa. Lần chạy `--chi` không ghi tệp nên không còn bản ghi nào ngoài mục này.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ. Bản này chỉ thêm tệp mới ở máy dev và thêm khối / dòng vào tài liệu ⇒ `git revert` commit bản này.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1: khe vài phần nghìn giây sau lúc soát lại (chưa dựng) · trần thật 120 giây (chưa chạy) · soát lại một tiến trình ngay trước lúc cài | agent — trước khi trình cài | — |
| FU-539 K1–K3 «thử thêm rồi trình cài» / «để nguyên» · E2 | **anh** — cần mã QD | E2 trước 04/02/2027 |
| gỡ về: mất điện / đĩa đầy thật chưa thử · chưa có `sync` trước pha 3 (bốn bộ cài ba pha) | agent — khi có lần cài chạm cùng tệp | — |
| họ lỗi RM-07: khoảng 35 bộ cài cũ hơn chưa rà | agent — khi có lần cài mới chạm cùng tệp | — |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| FU-493: thử học lại hỏng + hồi phục trên bản chép · 12 mục chưa xác minh · «D3 có · D4 bản chỉ báo có · D2 b» | agent · **anh** | trước 20/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) · chỉ thị 2: tái hiện chạy đồng thời trên bản sao, so nội dung và trạng thái chấm | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · QD-104 (b) |
| `CODE_DID` | bản vá thử đủ lưới 6/6 an toàn · bỏ lưới 6/6 rủi ro nặng, trên bản chép | `chi_thi_1512/fu539/thu_k1_hai_nhanh_539_out.txt` |
| `DOC_SAID` | V11373 / V11374: «còn hai nhánh chưa chạy tới của bản vá K1» | `chi_thi_1512/BANG_VIEC_MO_20261215.md` dòng FU-539 · `REPORT_V11373.md` mục 9 |

**Lệch phải báo:** không có lệch mới. Dòng «còn hai nhánh chưa chạy tới» ở bảng việc mở được cập nhật trong bản này.

TanPhatAI cần làm: (1) ghi V11375 vào «00 · Current Control»: FU-539 K1 — hai nhánh chưa thử của bản vá (hết trần chờ khoá · hai lưới soát lại) đã chạy tới trên bản chép, đủ lưới 6/6 an toàn, bỏ lưới 6/6 rủi ro; **không** ghi K1 là đã duyệt, đã cài hay «an toàn tuyệt đối» — còn khe vài phần nghìn giây sau lúc soát lại và trần thật 120 giây chưa thử; (2) K1–K3 vẫn chờ anh (cần mã QD); (3) lượt 04:40 / 04:45 sáng 16/12. Không có code đi trước tài liệu trong bản này.
