# V11246 — FU-482 đợt C: rút lại tại chỗ gốc RL-085 — bảng n-cần chuẩn chỉ đủ sức mạnh 50% (02/12/2026)

> Phiên: 02/12/2026 ~15:00 → ~15:10 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu; không chạm mã / máy chủ)

## 1. Tóm tắt

«BẢNG n-CẦN CHUẨN» đặt ngày 10/08 (V11057 / V11058) — căn cứ đặt hạn cho mọi phép đo sau đó — chỉ đủ sức mạnh 50%: hiệu ứng có thật vẫn bị bỏ lỡ một
nửa số lần. Chuẩn cổng `_v11208` (80%) đòi gấp ~2,1 lần: +5pp ≈ 240 ngày gộp 3 miền, 590–775 ngày mỗi miền. Bản này gắn rút lại ở mọi chỗ gốc trong
tài liệu; câu ví dụ RM-21 trong 6 tệp luật là câu chữ luật — chờ owner ký (FU-481 câu 22).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-085 | N2 | «+5pp → 115 ngày (3,8 tháng)» · cả «BẢNG n-CẦN CHUẨN» 86/29 · 135/45 · 345/115 · 958/319 (V11057 / V11058, 10/08) | chỉ đủ sức mạnh 50%; chuẩn cổng `_v11208` (α 0,05 hai phía · 80%), gộp 3 miền: +10pp 61 ngày · +8pp 95 · +5pp 240 ngày (718 miền-ngày) · +3pp 660; từng miền +5 điểm: MN 775 · MT 729 · MB ≈ 590 — `docs/tong_ket_20261129/bao_cao_cuoi/bu/n_can_suc_manh_50_tinh.py` | mọi hạn đo đặt theo bảng (vd FU-400 đóng 26/11 ở z −1,80, sức mạnh 52%); từ 27/11 cổng `_v11208` tự tính n chuẩn 80%; QD-057 không đổi |

1. Điều đúng kiểm tại nguồn trước khi ghi (assert trong `web/backend/_v11246_rut_lai.py`): bốn dòng bảng sức mạnh 50% · bốn dòng bảng chuẩn 80% · ba
   dòng từng miền · câu FU-400 «z −1,80» và «sức mạnh 52%» của `n_can_suc_manh_50_out.txt`.
2. «115 ngày» ở V11204 (giờ chốt 115 ngày của `_v10979`) là phép đo khác — không gắn.
3. Ba báo cáo trích lại câu RM-21 «3,8 tháng» như sự thật (V11057 CONTEXT · V11153 CONTEXT) — đã gắn.

## 4. Hướng xử lý và vì sao chọn

Chỉ phần tài liệu: câu chữ luật (RM-21) và tiêu đề bảng (QD-058 khoá chuỗi) không sửa. Ghi chú cuối của V11057 chèn TRÊN dòng «TanPhatAI cần làm:» để
báo cáo cũ vẫn kết thúc đúng dòng đó (cổng A60 dò theo dòng cuối).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 84 mục | 85 mục (RL-085) |
| kho riêng | — | 7 ghi chú / 4 tệp |
| kho công khai | — | 7 ghi chú / 4 tệp |
| sổ quyết định | — | `ghi_chu` QD-057; `.md` sinh lại |

## 6. Cổng kiểm

- `_v11088 --tep` trên 4 tệp công khai trước khi sửa: sạch.
- `_v11085` trên từng bản đã chèn: thoát 0; sau khi ghi `PRJ_RETRACTION=SACH` · `_v11088` `PRJ_WINDOW=SACH`.

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

`git revert` commit V11246 ở kho riêng và kho công khai.

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): nhóm PARTIAL (N3 · N5 · N9 · N13 · N14 · N15 · N16) và NOT_READY N10.
- **FU-481** câu 22 (owner, hạn 06/12): ký câu chữ mới cho ví dụ RM-21 ở 6 tệp luật («3,8 tháng» → ≈ 240 ngày gộp 3 miền / 590–775 ngày mỗi miền).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | `n_can_suc_manh_50_tinh.py` tính lại cả hai bảng; cổng `_v11208` dùng chuẩn 80% từ 27/11 | `web/backend/_v11246_rut_lai.py` (assert) |
| `DOC_SAID` | bảng n-cần 10/08 · câu RM-21 «thực tế là 3,8 tháng» | `docs/FOLLOW_UP_TRACKER.md` · `CLAUDE.md` RM-21 |

**Lệch giữa các lớp:** `DOC_SAID` (RM-21 trong 6 tệp luật) ≠ `CODE_DID` (cổng `_v11208` chuẩn 80%) — chờ owner ký câu chữ mới.

TanPhatAI cần làm: thêm RL-085 vào sổ rút lại của TanPhatAI (85 mục); theo dõi FU-481 câu 22 (owner ký câu RM-21) và FU-482 phần còn lại (hạn 06/12).
