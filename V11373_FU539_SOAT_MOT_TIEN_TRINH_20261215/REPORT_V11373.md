# REPORT V11373 — tối 15/12: FU-539 soát chỉ đọc — dịch vụ chạy đúng một tiến trình (điều kiện trước khi trình cài K1)

**Ngày:** 15/12/2026 (20:3x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 2 của bài TanPhatAI anh chuyển (QD-104 b)
· **Không cài gì, không khởi động lại, không đổi số, không gọi AI.**

**Tầng (RM-12):** `RUNTIME_PROVEN` cho đúng một mệnh đề: *dịch vụ đang chạy một tiến trình*. Đo bằng cách đọc trạng thái đang chạy (chỉ đọc). Bản vá K1
vẫn chỉ ở tầng `REPORT_PROVEN` **trên bản chép** (V11371).

## 1. Tóm tắt

- V11371 ghi một điều kiện phải soát trước khi trình cài K1. K1 là khoá miền **trong bộ nhớ** để job cào chính và lượt bổ sung không ghi đè nhau khi
  chồng giờ, và khoá đó chỉ có tác dụng khi cả hai job chạy trong **cùng một tiến trình**. Tài liệu ghi dịch vụ chạy một tiến trình
  (`docs/GITHUB_KHO_VA_QUYEN.md:48`), nhưng chưa ai soát trên máy chủ.
- **Kết quả: `MOT_TIEN_TRINH=CO`.**
  - Lệnh khởi động không khai `--workers`, không dùng gunicorn.
  - Tiến trình chính (PID 4045961, khởi động 15/12 12:28:44) không có tiến trình con.
  - «Application startup complete» 1 lần; bộ lịch khởi động 1 lần.
  - Số tác vụ trong nhóm của dịch vụ (13) đúng bằng số luồng của tiến trình chính (13), tức trong dịch vụ không còn tiến trình nào khác.
  - «Added job» 24, đúng mức mong sau lần cài FU-539d (19 + 5 job bổ sung).
- **Điều này không có nghĩa K1 đã duyệt hay đã cài.** K1–K3 vẫn chờ anh (cần mã QD), và còn hai nhánh của bản vá K1 chưa chạy tới.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | một điều kiện của chỉ thị 2 (FU-539), do V11371 ghi là việc của agent |

Nguyên văn chỉ thị 2 (bài TanPhatAI, chép ở `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`): *«FU-539: tái hiện chạy đồng thời và các ca thiếu đài, lỗi
nguồn, ghi dở trên bản sao. So nội dung dữ liệu và trạng thái chấm; trình phương án sửa kèm kiểm và gỡ về.»* Không có lời owner nào khác trong khoảng này.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | lệnh khởi động của dịch vụ | không khai `--workers` · không có gunicorn · không gọi uvicorn qua dòng lệnh (dịch vụ chạy thẳng tệp ứng dụng) |
| 2 | tiến trình con của tiến trình chính | 0 (0 tiến trình python con) |
| 3 | số luồng tiến trình chính · số tác vụ trong nhóm dịch vụ | 13 · 13 ⇒ nhóm dịch vụ chỉ có tiến trình chính |
| 4 | nhật ký lần khởi động gần nhất (12:28:44) | «Application startup complete» 1 · «Scheduler started» 1 · «Added job» 24 trong 3 phút đầu |
| 5 | đối chiếu số job | 24 = «mong 24» trong `fu539/cai_fu539d_sau_cai_out.txt` (trước cài 19 + 5 job bổ sung) |
| 6 | đối chiếu tài liệu | khớp `docs/GITHUB_KHO_VA_QUYEN.md:48` (dịch vụ chạy một tiến trình) |
| 7 | đếm tiến trình theo chuỗi «main:app» | 2: phép đếm này khớp cả chính lệnh soát, nên chỉ để tham khảo, không dùng làm căn cứ |

## 4. Hướng xử lý và vì sao chọn

Chỉ đọc trạng thái đang chạy. Không tạo tải lên dịch vụ, không khởi động lại. Kết luận chỉ dựa vào các phép không bị lệnh soát làm nhiễu (1–5). Phép đếm theo
chuỗi lệnh (7) bị chính lệnh soát làm nhiễu nên không dùng. Lượt chạy đầu (20:34:29) kết luận bằng bốn điều kiện. Em thêm điều kiện thứ năm («tác vụ trong
nhóm dịch vụ = luồng tiến trình chính») cho chặt rồi chạy lại: kết quả giống.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | phép soát chỉ đọc, in số đếm và cờ (không in đường dẫn máy chủ) | `chi_thi_1512/fu539/soat_mot_tien_trinh_1512.py` (chỉ kho riêng: gọi máy chủ) |
| 2 | kết quả | `chi_thi_1512/fu539/soat_mot_tien_trinh_1512_out.txt` |
| 3 | bốn mặt + sổ theo dõi (khối FU-539) + bảng việc mở (dòng FU-539) + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11373.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `fu539/soat_mot_tien_trinh_1512.py` | `MOT_TIEN_TRINH=CO` (năm điều kiện) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11373_20261215.md` sau khi chạy |

## 7. Vướng vấp

- Phép đếm «main:app» ra 2 vì khớp cả chính lệnh soát. Em ghi rõ là chỉ để tham khảo, không đưa vào kết luận.
- Phép soát này không chống được mọi kiểu nhiều tiến trình. Nếu sau này dịch vụ đổi cách khởi động (thêm worker, chạy job ở tiến trình rời) thì kết quả hết
  hiệu lực ⇒ phải soát lại ngay trước lúc cài K1.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ. Tài liệu: bốn mặt, sổ theo dõi và bảng việc mở chỉ thêm khối / dòng mới ⇒ `git revert` commit bản này.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1: chạy tới hai nhánh chưa thử của bản vá (hết trần chờ 120 giây · lưới soát lại trước ghi / dò); soát lại một tiến trình ngay trước lúc cài | agent — trước khi trình cài | — |
| FU-539: đưa lệnh gỡ hai bộ cài FU-539 sang ba pha + thử bản chép (V11372, RM-07) | agent — trước lần cài FU-539 kế tiếp | — |
| FU-539 K1–K3 «thử thêm rồi trình cài» / «để nguyên» · E2 | **anh** — cần mã QD | E2 trước 04/02/2027 |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| FU-493: thử học lại hỏng + hồi phục trên bản chép · 12 mục chưa xác minh · «D3 có · D4 bản chỉ báo có · D2 b» | agent · **anh** | trước 20/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 2 của bài anh chuyển | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md:75` · QD-104 (b) |
| `CODE_DID` | dịch vụ một tiến trình: 0 tiến trình con · tác vụ nhóm 13 = luồng 13 · khởi động ứng dụng 1 lần · bộ lịch 1 lần · 24 job | `fu539/soat_mot_tien_trinh_1512_out.txt` |
| `DOC_SAID` | «dịch vụ chạy một tiến trình» | `docs/GITHUB_KHO_VA_QUYEN.md:48` |

**Lệch phải báo:** không có. `DOC_SAID` khớp `CODE_DID`; V11371 đã nêu «chưa soát trên máy chủ», nay đã soát.

TanPhatAI cần làm: (1) ghi V11373 vào «00 · Current Control»: FU-539 — dịch vụ chạy đúng một tiến trình (soát chỉ đọc 15/12 20:34), là điều kiện để khoá trong bộ nhớ của K1 có tác dụng; **không** ghi K1 là đã duyệt hay đã cài — K1–K3 vẫn chờ anh; (2) còn hai nhánh chưa thử của bản vá K1 và việc đưa lệnh gỡ hai bộ cài FU-539 sang ba pha; (3) lượt 04:40 / 04:45 sáng 16/12. Không có code đi trước tài liệu trong bản này.
