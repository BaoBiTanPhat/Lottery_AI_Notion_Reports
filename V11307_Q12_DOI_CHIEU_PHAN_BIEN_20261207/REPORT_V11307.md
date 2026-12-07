# V11307 — Q12 bản 3: ĐỐI CHIẾU phản biện độc lập lần 2 — phân loại khớp; 14 điểm sai/thiếu của bản 2 (A1 sửa sai cách sẽ làm ngưỡng quay về 7/4) (07/12/2026)

> Phiên: 07/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): REPORT_PROVEN — chỉ đọc mã + prompt thật; **không sửa prompt, không cài**.
> Căn cứ: QD-099 (h) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI: «Phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng»).

## 1. Tóm tắt

- Một tác tử con **chỉ đọc**, KHÔNG được xem phân loại của agent (`Q12_BAN3.md` mục 2), tự phân loại 28 mục (A1–A14 · D1–D7 · C1–C7) trên 4 prompt THẬT (MN 06/12 ·
  MN 07/12 · MT 06/12 · MB 06/12, băm lại khớp tiền tố trace) — `evidence/PHAN_BIEN_DOC_LAP_BAN3.md`.
- **Phân loại KHỚP** với agent: mọi mục A (trừ A5 nếu giữ như khuyến nghị) + mọi mục D **có thể đổi hành vi AI** ⇒ trình trước khi cài; A1 · D4 · D7 vào thẳng đầu vào
  máy (nhãn decision / strength ⇒ guard + hệ số phiếu FINAL); C1–C7 không đổi hành vi AI KÈM điều kiện. Trích «trước»: > 70 đoạn, 0 lệch số dòng.
- **14 điểm sai/thiếu của bảng bản 2** (agent tự kiểm lại 7): nặng nhất **A1** — 3 dòng «Strength ≥ … CHỐT HẠ …» do hàm `_ap_nguong_strength` DỰNG
  (`gpt_analyzer.py:2006-2032`), hàm chỉ thay ngưỡng khi thấy đúng 3 dòng gốc ⇒ sửa chữ tĩnh thì prompt **quay về ngưỡng 7/4** thay 6/8 của Cài đặt; **D3** — tập giải
  thuần ở `_GIAI_THUAN`, thêm đủ giải làm prompt dài thêm **1.171–2.305 ký tự** (bản 2 ghi «~2–3 nghìn»); **D6** — trích V10818 chọn lọc (MT ngược chiều);
  **QD-094** — «hợp đồng đầu ra» còn bị chạm ở A6 · A8 · A10 · A13 · D4, «ràng buộc miền» không bị A9 · D7 chạm; **G5** — gốc là trang Notion agent viết ~15/03
  (V11299), không có nguyên văn anh; **§60** — 9 nhóm dòng cùng họ bị sót. Bảng đủ 14 điểm: `evidence/Q12_BAN3.md` mục 3.
- Kết luận: **không mục A/D nào được cài khi chưa có duyệt từng mục**; trước khi trình anh duyệt từng mục, bảng bản 2 phải sửa theo 14 điểm.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị cho việc này: Q12 «Mỗi mục ghi trước → sau … Giữ các nội dung Owner đã quyết giữ … Phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng.
Mục có thể đổi hành vi dự đoán hoặc vượt phạm vi duyệt phải trình trước khi cài. Không gán chú thích G5 là lời Owner khi chưa truy được nguồn.»

## 3. Đào bới / phát hiện

- Agent tự kiểm lại: `gpt_analyzer.py:2006-2032` (`_NGUONG_STRENGTH_GOC` + `_ap_nguong_strength` — «không thấy đủ 3 dòng ngưỡng gốc — giữ prompt gốc») · `:912-916`
  (`_GIAI_THUAN`) · `:3196` (câu «RÀNG BUỘC MIỀN») · CHANGELOG V10818 (MB 33,6/40,3 · MN 41,8/44,0 · MT 38,1/35,3) · bảng duyệt QD-094
  (`docs/phien_20261203/notion_ai/danh_gia_0312_1100.md` dòng 68) · `ml_giai_doan/DONG_THOI_GIAN_PROMPT.md:33-36`.
- Hai script của tác tử (chỉ đọc) đưa vào kho và chạy lại (RM-11): `phan_bien_ban3/uoc_do_dai_d3.py` (độ dài D3) · `kiem_trich_q12.py` (D1 cắt đài MN 06/12 · D2 lịch sử
  đài không lọc thứ: MN 07/12 có kỳ TP. HCM thứ Bảy, MT 06/12 có Khánh Hòa thứ Tư · Thừa Thiên Huế thứ Hai · khối ĐIỀU KIỆN 3 miền không có chữ «giải nguồn» — A11).

## 4. Hướng xử lý và vì sao chọn

Phản biện đặt KHÔNG cho xem phân loại của agent để kết luận không bị neo; điểm nào agent chưa tự kiểm ghi «◯» thay vì nhận luôn (kết quả tác tử con có thể sai).

## 5. Đã làm gì

`docs/phien_20261206/fu525/Q12_BAN3.md` mục 3 (đối chiếu + bảng 14 điểm) · `PHAN_BIEN_DOC_LAP_BAN3.md` (tác tử con) · `phan_bien_ban3/` (2 script + kết quả).

## 6. Cổng kiểm

Kiểm lại 7/14 điểm bằng đọc mã / tài liệu (mục 3) · 2 script chạy lại khớp số tác tử báo · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10921_report_gate` ① ② —
kết quả trong thông điệp commit.

## 7. Vướng vấp

Script `kiem_trich_q12.py` của tác tử nhận thư mục dump làm tham số — lần chạy lại đầu truyền nhầm gốc kho (FileNotFoundError), chạy lại đúng tham số.

## 8. Gỡ về

Không cài gì. Tài liệu: `git revert`.

## 9. Theo dõi tiếp

- **FU-531 (Q12):** sửa bảng bản 2 theo 14 điểm (thêm 9 nhóm dòng §60 sót · A1 kèm sửa hằng + khuôn dựng · D3/D6/QD-094) ⇒ trình anh duyệt TỪNG mục; A11 (đã có QD-094)
  xin xác nhận lại cùng C5.
- Tối 07/12: kiểm sống FU-532 (b) + FU-528 · Q7 tối · cài Q3 (FU-530) — bản sau.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị (QD-099 (h)) | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | `_ap_nguong_strength` chỉ thay ngưỡng khi thấy đủ 3 dòng gốc «CHỐT HẠ» · tập giải thuần `_GIAI_THUAN` · lịch sử đài không lọc thứ trong prompt thật | `gpt_analyzer.py:2006-2032 · 912-916` · `evidence/kiem_trich_q12_out.txt` |
| `DOC_SAID` | Q12 bản 2 ghi «D3 thêm ~2–3 nghìn ký tự», «tìm trong tài liệu: 0» (G5), «0/42 · 60,0/60,4 là chữ anh THÊM nguyên văn» ⇒ **lệch DOC↔CODE / DOC↔DOC, đã ghi đính chính ở Q12 bản 3 mục 3** | `evidence/Q12_BAN3.md` |

TanPhatAI cần làm: ghi Q12 (FU-531) — phản biện độc lập lần 2 xong, phân loại khớp; bảng bản 2 có 14 điểm sai/thiếu (A1: sửa chữ «CHỐT HẠ» mà không sửa hằng dựng ngưỡng sẽ làm
prompt quay về ngưỡng 7/4) — trước khi anh duyệt từng mục, agent sửa bảng theo 14 điểm; chưa cài mục prompt nào.
