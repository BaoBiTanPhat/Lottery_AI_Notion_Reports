# Phiếu cài — Q11 nhóm A đợt 1a (FU-535 · QD-099 (g)) — `gpt_analyzer.py` + `combo_super.py` (chỉ vết / nhật ký / nhãn)

> PRJ-INSTALL-CHECKLIST-001 (QD-097): đủ 6 mục TRƯỚC khi cài. Bộ cài: `cai_q11_dot1.py` (kiểm trước · `--cai` · `--sau-cai` · `--go-ve`).
> Căn cứ: chỉ thị owner chuyển 07/12 ~11:13 (QD-099 (g)): «Những sửa thật sự chỉ là vết, nhật ký hoặc nhãn, không đổi số/chấm/quyền: kiểm trước–sau,
> thực hiện theo gate hiện hành.»

## Thay đổi (4 mục — bản đồ đầu-cuối)

| mục | tệp | trước → sau | đổi số / strength / nhãn / hệ số? |
|---|---|---|---|
| 1 (2.11) | gpt_analyzer.py | trần strength MB 6,0 GIỮ; thêm `<khoá>_truoc_tran_mb` vào kết quả (⇒ analysis_text) + trường vết `strength_truoc_tran_mb` khi trần đã cắt | không (strength lưu vẫn 6,0) |
| 7 (2.10) | gpt_analyzer.py | hai nhánh sửa JSON (V5.9.5 · V10769) nay ghi dòng vết như đường thường; kết quả trả về giữ nguyên | không |
| 8 (2.06 · 3.08) | gpt_analyzer.py · combo_super.py | chữ nhật ký: `lane=shadow` → lane thật · `[SHADOW-GATE ON]` → `[OFFICIAL]` · `AI_wt=` → `AI_wt_bang=… KHÔNG dùng` + in hệ số AI thật | không (chỉ print) |
| 14 (3.21) | combo_super.py | lý do verdict thêm « · SKIP CỐ ĐỊNH DO NGƯỠNG (cần ≥N phiếu, combo chỉ có M nguồn)» CHỈ khi ngưỡng phiếu > số nguồn của combo hôm đó | không (nhãn SKIP + hệ số giữ) |

sha (bỏ CR): gpt_analyzer.py `ff0db2020a70cb0c` → `f2ed698daee89e21` · combo_super.py `b1145f6a9bd05f7c` → `6d609660a47ac218`.

## 1. Quyền

Đổi đúng 2 tệp mã; không đổi route, không đổi quyền xem/sửa; không thêm lệnh ghi DB mới (trường mới nằm trong JSON đã lưu sẵn + dòng vết tệp). Khách chưa đăng nhập
vẫn 401 ở `/choi` và bảng vốn — bộ cài kiểm trước và sau.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Không cài 05:00–06:30 · 15:00–18:45 · phút :04–:06 (nguồn chung `_v10997_khung_gio`) + tránh 19:58–20:30 (job chấm 20:00 · 20:20 ghi lại model_daily_eval).
Không đổi số ⇒ không bị ràng «chỉ sau 18:45». Bộ cài tự từ chối trong khung cấm.

## 3. Phép kiểm riêng từng thay đổi (RM-15)

- Mục 8 (chỉ print): phép tĩnh «bỏ mọi print khỏi cây cú pháp ⇒ logic giống hệt» — `dung_ban_sua_dot1.py` DUNG_Q11_DOT1=DAT; thử chặn phép tĩnh 4/4.
- Mục 1 · 7 · 14: phép chạy `thu_dot1.py` trên hai bản chép cùng ảnh chụp DB (mã đang phục vụ vs bản sửa; chặn mạng; hàm gọi hãng trả câu dựng sẵn):
  THU_Q11_DOT1=DAT · 0 phép lệch — T1 (4 lượt: MB 7,5 · MB 5,0 · MN 7,5 · MB 8,0; băm prompt giống; chỉ thêm trường trước trần ở 2 lượt MB bị cắt) ·
  T2 (2 nhánh sửa JSON: goc 0 dòng vết → sua 1, kết quả giống) · T4 (9 lượt combo 05–07/12 × 3 miền: giống từng trường trừ giờ dựng) · T4x (ép ngưỡng > số
  nguồn: chỉ lý do thêm ghi chú). Thử chặn: bản cấy lỗi (trần 6,5 · verdict SKIP_THU) bị bắt 3 phép — THU_CHAN_THU_Q11_DOT1=DAT.

## 4. Điểm dừng

Bộ cài DỪNG và gỡ về nếu: sha tệp máy chủ lạ trước cài · tải lên / py_compile lỗi · dịch vụ không lên trong 3 phút · Traceback trong 3 phút đầu · PID không đổi ·
«Added job» ≠ 19 · khách không còn 401 · có dòng predictions mới cho ngày cài sau khởi động lại · nội dung dòng cũ của 4 bảng khoá lệch.
Sau cài, lượt thật đầu tiên có Traceback từ `gpt_analyzer` / `combo_super` hoặc thiếu phiếu AI / combo ⇒ gỡ về ngay.

## 5. Gỡ về

Bộ cài giữ bản cũ của từng tệp trên máy chủ (đuôi `.pre_q11_dot1_<giờ>`, thư mục giữ bản cũ của dự án). Lệnh trả lại + khởi động lại + so sha/PID — dòng dưới
(kho riêng). Thời gian gỡ ~1 phút.

`python docs/phien_20261206/q10_q11/q11_dot1/cai_q11_dot1.py --go-ve`

## 6. Kiểm sau cài (trên thứ đang phục vụ)

Ngay sau cài (bộ cài): sha 2 tệp máy chủ = bản sửa · PID đổi · 19 job · 0 Traceback · health 200 · khách 401 · 0 dòng predictions mới cho ngày cài · dòng cũ 4 bảng
khoá giữ nguyên. Chạy tự nhiên (`kiem_tu_nhien_q11_dot1.py <ngày>` sau lượt AI): nhật ký dịch vụ có `lane=official` / `[OFFICIAL]` / `AI_wt_bang` /
`PHASE 3d AI weight THẬT` · 0 Traceback · lượt AI MB bị cắt trần có `score_truoc_tran_mb` trong analysis_text và `strength_truoc_tran_mb` trong dòng vết ·
strength lưu MB ≤ 6,0 · đủ phiếu AI + combo như ngày trước. Báo riêng «đã cài» và «đã chạy tự nhiên».
