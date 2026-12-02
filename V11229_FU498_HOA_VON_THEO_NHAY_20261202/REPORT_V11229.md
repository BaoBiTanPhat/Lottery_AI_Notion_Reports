# V11229 — FU-498: cổng lợi thế + bảng ghép lane so hoà vốn THEO NHÁY (sửa phép RL-053 còn sót trong mã) — chỉ bảng chẩn đoán, không đổi số official (02/12/2026)

> Phiên: 02/12/2026 ~11:55 → ~12:15 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** 12:01 (một restart) · kiểm sống: lượt 19:00 tối nay

## 1. Tóm tắt

Ngày 27/11 đã rút lại (RL-053) phép so «hoà vốn 18,37% với tỉ lệ đài có ≥ 1 nháy». Đó là sai phép, vì lô trả **theo nháy**. Hoà vốn đúng là 18/98 = 0,1837 nháy (MN/MT) và 27/98 = 0,2755 nháy (MB) mỗi điểm·đài. Đánh bừa cho đúng 0,18 và 0,27 nháy, nên thiệt cài sẵn là 2,0%.

Chữ trên trang đã sửa ở G4, nhưng **phép tính trong mã vẫn sai ở hai chỗ**:

- **Cổng lợi thế:** cột «còn thiếu» trên /monitoring.
- **Bảng ghép lane:** tính tiền thu theo số đài trúng, bỏ nháy thứ hai trở đi.

Bản này đếm nháy và sửa đúng hai phép so đó. Phép cổng thì giữ nguyên, vì nó so tỉ lệ «≥ 1 nháy» với «≥ 1 nháy» nên vốn đúng: hệ hơn đánh bừa ≥ 3pp và z ≥ 2.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Cách đếm bị mất nháy:** `_duoi_hai_so()` trả về **tập** đuôi hai số, nên một số về hai giải chỉ được đếm một lần.
2. **Cổng lợi thế:** «còn thiếu» = hoà vốn − tỉ lệ ≥ 1 nháy, tức đúng phép đã rút ở RL-053. Docstring của mô-đun còn chép nguyên kết luận đã rút.
3. **Bảng ghép lane:** tiền thu = số ĐÀI trúng × 98k, nên ngày về nhiều nháy bị tính thiếu tiền.
4. **Mô-đun nạp lười:** /monitoring nạp mô-đun cổng lợi thế lười trong endpoint, nên sau khi tải tệp phải restart một lần.
5. **Phép cổng đúng sẵn:** phép «hơn đánh bừa / z / cổng mở» đều so tỉ lệ ≥ 1 nháy với ≥ 1 nháy, nên giữ nguyên. Hiện cổng MB cửa sổ 90 ngày đang MỞ, trước và sau bản này như nhau. QD-086 C9 ghi rõ: «mở do may là bình thường — không dùng để đặt tiền».

## 4. Hướng xử lý và vì sao chọn

- **Đếm nháy bằng một hàm chung** (`_dem_duoi`). Hàm cũ dựng lại từ hàm mới, nên cùng một cách đọc giải và các script cũ dùng hàm tập không bị ảnh hưởng.
- **Không đổi nghĩa cột cũ một cách lặng lẽ.** Bảng `edge_gate_daily` thêm 3 cột và nhãn `cach_tinh`. Dòng trước V11229 để NULL, tức là cách tính cũ.
- **Chạy khô trước khi cài:** chạy mã cũ và mã mới trên cùng một ảnh chụp dữ liệu, đòi phép cổng giống hệt và nền theo nháy đúng 18 / 27.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `web/backend/_v10945_edge_gate.py` | `_dem_duoi` · đếm nháy hệ + bừa · «còn thiếu» theo nháy · 3 cột mới (có kiểm) · docstring theo RL-053 |
| `web/backend/_v10984_ghep_lane_official.py` | tiền thu theo nháy · `nhay_pct` · «còn thiếu» theo nháy · docstring |
| `web/frontend/monitoring.html` | cột «Hệ: nháy/100» · «Hoà vốn: nháy/100» · «Còn thiếu (nháy)» + chú thích; bảng ghép lane thêm «Nháy/100 suất» |
| `docs/OWNER_DECISION_LEDGER.json` | QD-013 += 1 phép máy (nhãn `NHAY_V11229` trong mã cổng) |
| `web/backend/_v11229_cai.py` | bộ cài (sinh từ bộ V11225b, 15 phép thay đếm đúng) |

Số chạy khô (mã mới, DB bản sao 02/12 trưa), cửa sổ 90 ngày:

| miền | hệ (≥ 1 nháy) | hệ (nháy/100) | bừa (nháy/100) | hoà vốn | còn thiếu cũ → mới | cổng |
|---|---|---|---|---|---|---|
| MN | 16,96% | 18,02 | 18,0 | 18,37 | 1,41 → 0,35 | đóng |
| MT | 15,07% | 15,53 | 18,0 | 18,37 | 3,30 → 2,84 | đóng |
| MB | 33,33% | 36,67 | 27,0 | 27,55 | −5,78 → −9,12 | mở (may) |

Bảng ghép lane: kết luận của cả 5 cách ghép giữ nguyên «không đạt ngưỡng». Tiền thu theo nháy cao hơn bản cũ, ví dụ cách OFFICIAL: thu 14,41 → 15,19 tr.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| chạy khô E1 · phép cổng (hơn bừa / z / cổng / hoà vốn) cũ = mới, 3 cửa sổ × 3 miền | ĐẠT |
| E2 · nền ngẫu nhiên theo nháy 18,0 / 18,0 / 27,0 | ĐẠT |
| E3 · hệ nháy ≥ hệ ≥ 1 nháy; còn thiếu = hoà vốn − hệ nháy | ĐẠT |
| E4 · ghép lane: kết luận / tỉ lệ / z cũ = mới; thu ≥ cũ | ĐẠT |
| E5 · ghi bảng trên bản sao: thêm cột, dòng cũ giữ nguyên, dòng mới mang nhãn | ĐẠT |
| E6 · biên dịch + 24 job | ĐẠT |
| cài: một restart 12:01:16 · PID đổi · 24 job · 0 Traceback · admin 401 · khoá nháy có mặt · nền theo nháy 27,0 / 18,0 / 18,0 · `_v10647` 14 phép OK · QD-027 ĐẠT · 4 bảng khoá nguyên | ĐẠT |
| phép máy mới trong sổ (QD-013) | thử hai chiều: mã mới có · bản trước không |

## 7. Vướng vấp

Phép thử E5 lần đầu trượt vì chính phép thử: em chuyển stdout sang bộ đệm, trong khi `main()` của cổng gọi `sys.stdout.reconfigure()`. Em sửa phép thử, không sửa mã.

## 8. Gỡ về

Chép bản trước-cài `.pre_v11229` của 3 tệp trên máy chủ về chỗ cũ rồi restart. 3 cột mới trong bảng chẩn đoán để nguyên, vô hại.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-498: lượt cron 19:00 hôm nay ghi 3 dòng `edge_gate_daily` mang `cach_tinh = NHAY_V11229` | agent, tối 02/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 3 tệp, một restart | `evidence/chay_kho_v11229_out.txt` · `evidence/cai_v11229_dau_ra.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11229 · RL-053 | kho riêng · `docs/SO_RUT_LAI.json` |

**Lệch giữa các lớp:** có một chỗ `DOC_SAID` ≠ `CODE_DID`, nay đã đóng. RL-053 rút lại phép so từ 27/11 và G4 sửa chữ trên trang, nhưng mã cổng vẫn tính theo phép cũ.

TanPhatAI cần làm: đồng bộ V11229 (FU-498 · phép máy mới QD-013) vào sổ của TanPhatAI; theo dõi lượt 19:00 tối nay (dòng `NHAY_V11229`).
