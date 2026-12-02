# V11259 — Cài tối 02/12: /monitoring báo đúng — ô cổng lợi thế theo QD-086 C9 (FU-513) · hợp đồng đầu ra hết đỏ giả (FU-474 (3)) · C25 (FU-401) · FU-250 (02/12/2026)

> Phiên: 02/12/2026 ~19:58 → ~22:00 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** 2026-12-02 21:40

## 1. Tóm tắt

Theo lời owner 19:58:03, em xử ba tín hiệu sai trên /monitoring. (a) Ô cổng lợi thế in «ĐỦ ĐIỀU KIỆN đặt tiền ở: MB» trong ô xanh, ngay dưới nhãn anh đã duyệt
«cổng mở do may — không dùng để đặt tiền» (QD-086 C9) — G4 sửa chữ tĩnh nhưng sót chữ động; nay hai ô thành «CHỈ ĐỂ THEO DÕI». (b) Bảng hợp đồng đầu ra tô đỏ MT/MB
mỗi ngày vì đòi pool K của một lane đã dừng từ 01/08; nay bỏ phép đó khi máy thử dừng — live hôm nay MN PASS · MT PASS · MB PASS. (c) Chú thích C25 ghi tiền đề đã cũ. Kèm FU-250. Mọi
số liệu, phép cổng, ngưỡng không đổi — chạy khô và kiểm sau cài so mã cũ / mã mới qua đúng route thật.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 19:58:03 | *"kiểm tra xử lý cho xong đi chứ có gì phát hiện góp phần tăng hiệu quả thì xử lý nha em"* | YÊU_CẦU |
| 02/12 21:30:34 | *"sao rồi tới đâu rồi ? sao toàn tiếng anh không vậy sao đọc hiểu"* | HỎI + YÊU_CẦU |
| 02/12 21:34:14 | *"/pnl-tracker tiền thật của anh đúng rồi nhưng ngắn hạn thôi ah, anh ko chơi chỉ theo dõi và nhập liệu còn khó khăn lâu quá nên ko nhập nữa ⏎ Dự kiến khi nào em sẽ hoàn chỉnh xong final đây ? có phát hiện cải tiến hành thêm không đã đưa vào vận hành không ?"* | XÁC_NHẬN + HỎI |

Đọc lời 19:58:03: (1) làm nốt việc tối nay; (2) ảnh FU-513 gửi 19:13 kèm «anh duyệt thì em cài 21:40» — đọc là đồng ý; (3) «tăng hiệu quả» không mở thử nghiệm nâng
tỉ lệ trúng (đóng theo QD-085 G1) — chỉ làm hệ báo đúng. Lời 21:30:34: owner đúng — nhiều dòng cập nhật giữa các bước tối nay agent viết tiếng Anh; từ đó mọi chữ gửi
owner viết tiếng Việt. Lời 21:34:14: vế đầu là owner XÁC NHẬN bản rút lại RL-091 (V11253 — sổ /pnl-tracker là cược thật nhập tay, ngắn hạn, rồi ngừng nhập vì nhập
khó); vế sau được trả lời trong phiên: lõi hệ final chạy từ 02/12, mốc hoàn chỉnh 13/12 (F11 ngày 14/12 nếu owner ký Câu 14), kèm danh sách việc đã chạy thật / cài tối nay.

## 3. Đào bới / phát hiện

1. Log cổng lợi thế 19:00 in «MB: ĐỦ ĐIỀU KIỆN đặt tiền» (MB cửa sổ 90 ngày mở: +9,14 điểm · z 2,05; mở 10 ngày từ 22/10, chập chờn). `compute_view().ket_luan` đưa
   đúng chữ đó lên ô XANH; ô đóng ĐỎ ghi «KHÔNG ĐẶT TIỀN THẬT» — cả hai trái C9 («mở» không còn là điều kiện đặt tiền; mức cược do owner tự quyết). Ảnh 4/4 owner duyệt ở G4
   chỉ có phần chữ tĩnh.
2. Ai còn trỏ tới chữ này (§60): route `/api/admin/edge-gate` → ô trên /monitoring; dòng log cron; bảng ghép lane `_v10984` dùng chữ «ĐỦ NGƯỠNG đề xuất» (lane đã dừng — không
   phải tín hiệu tiền, để nguyên); tiêu đề khung «ĐÃ XỨNG ĐÁNG ĐỂ ĐẶT TIỀN CHƯA?» nằm trong ảnh owner duyệt — để nguyên.
3. Hợp đồng đầu ra `_v10861`: sau V11224 hết nhãn hàng bóng, nhưng tính lại 02/12 bằng mã đang chạy: MN PASS · MT / MB `TOPK_STALE_POOL_HOLE` ⇒ hàng tô đỏ. Phép này đo
   pool K (MT 10 · MB 8) của lane V10692 — bốn dòng cron của lane đã comment, log đứng từ 31/07–01/08 ⇒ lane dừng từ 01/08 (OD-20260801-B; G4 dừng mọi lane thử). Nhãn
   `OFFICIAL_INPUT_NOT_EXACT15` / `…LT15_POLICY` của 25/11–01/12 là ngày đổi roster (so với `len(canon)`, không phải 15 cứng) — 02/12 không còn.
4. Chạy khô TOPK lần đầu TRƯỢT do chính bộ chạy khô nạp mã mới từ một thư mục tạm nên `_co_thu_nghiem()` không thấy `scheduler.py` (trả None ⇒ giữ phép cũ) và K7 so sai vế — sửa (trỏ
   HERE về thư mục thật · ép CÙNG cờ cho cả hai mã) rồi chạy lại: ĐẠT. Nhãn cờ in sau khi đã ép — sửa để in giá trị thật (False).
5. Bài học lượt 19:30 áp dụng: bước 0 bộ cài gọi ĐÚNG hai route thật trên mã cũ, chụp «trước» — lượt kiểm trước 20:05: edge-gate «ĐỦ ĐIỀU KIỆN đặt tiền ở: MB» · output-contract
   MN PASS · MT TOPK_STALE_POOL_HOLE · MB TOPK_STALE_POOL_HOLE.
6. Kiểm 20:45 (cron `_v10861` mã cũ, đã có sửa V11224): KQ_FU474_3: dong_hom_nay=3 shadow_incomplete=[] luot_20h45=CO traceback=0.
7. FU-454 (cổng tự kiểm `_v10800` đỏ 16 tuần): sổ cho thấy lượt 30/11 08:10 đã `n_fail = 0` (23/11 còn 4); chạy thử mã đang chạy sau G4 lúc 20:07 (`--khong-ghi`): 11/11 PASS.
   `MB_WATCHDOG` 17:55 không báo giả. Giữ mở tới lượt thật 07/12.
8. FU-131 (chặn bởi sửa bộ chấm lane test): owner đã chốt không sửa (FU-270 đóng V11254); /du-doan-test là trang lưu trữ G4, khối có nhãn ngày cuối ⇒ đóng «đã bị thay».
9. FU-504 (gpt-oss-120b trả rỗng): ngày 1/3 của đợt theo dõi — 02/12 trả số hợp lệ cả 3 miền (K1 đội AI) ⇒ còn theo dõi 03–04/12.
10. Đối chiếu bản thiết kế final (`docs/THIET_KE_HE_FINAL_20261130.md` §3.1) khi trả lời owner 21:34: **F15** (giữ riêng bản trace duy nhất 03/04 → 31/05, 11.734.186 byte,
    hiện chỉ còn trong một thư mục thuộc danh sách dọn) chưa làm và không cần owner quyết ⇒ làm ngay sau lượt cài này, ghi ở bản sau. **F17 · F18 · F19** (xoay log ·
    dọn tệp chết máy chủ · dọn ảnh chụp DB máy owner) gắn **câu 15**, đang treo trong FU-481 (hạn 06/12; không trả lời = giữ nguyên) ⇒ chưa làm vì chờ owner. Dòng sổ
    tương tác 21:34:14 ghi «chưa có mục theo dõi» cho cả bốn — đúng với F15, chưa đúng với F17–F19 (câu gác chúng đã nằm trong FU-481); ghi đính chính bằng dòng cập nhật
    cuối phiên, không sửa dòng cũ.

## 4. Hướng xử lý và vì sao chọn

Chữ động lấy đúng nhãn owner đã duyệt (C9), không thêm ý mới; bỏ màu xanh / đỏ «đi / dừng». Phép TOPK làm đúng như V11224 đã làm với hàng bóng: chỉ bỏ khi cờ thử nghiệm
tắt, cờ bật lại thì phép cũ tự quay lại. Gộp ba tệp cần restart vào MỘT restart; tệp chỉ đổi chú thích cài riêng, không restart.

## 5. Đã làm gì (CODE_DID)

Có restart: `_v10945_edge_gate.py` `fa6cec62e66751db` → `68b1af54a650ed88` · `monitoring.html` `0bcd1e3db580de3d` → `f80109087fd91f92` · `_v10861_runtime_contract_audit.py` `b01c7f9ab8537f28` → `e14d6f75ae34a4b3`. Không restart: `_v10900_consistency_guard.py` (chú thích C25). Local: `_v10921_rule_a55.py` (docstring FU-250). Công cụ: `_v20261202_cai_khoi_dong_lai.py` ·
`_v20261202_cai_chu_thich.py` · chạy khô `docs/phien_20261202/fu513/chay_kho_fu513.py` · `docs/phien_20261202/fu474/chay_kho_topk.py`.

## 6. Cổng kiểm

Restart 2026-12-02 21:40:52 · PID 2275463 → 2285171 · Added job 24 · Traceback 0 · admin ⇒ 401 · edge-gate: số giống
«trước» True, chữ mới True · output-contract: rows giống True, live chỉ bỏ TOPK True · `_v10647` OK · QD-027 ĐẠT ·
4 bảng khoá: `predictions` +0 (dòng cũ giữ nguyên) · `final_bundles` +0 (dòng cũ giữ nguyên) · `lottery_results` +0 (dòng cũ giữ nguyên) · `model_daily_eval` +0 (dòng cũ giữ nguyên).

## 7. Vướng vấp

Chạy khô TOPK trượt lần đầu vì lỗi của chính bộ chạy khô (mục 3.4) — sửa, chạy lại đạt.

## 8. Gỡ về

Đưa các tệp về bản trước khi cài (kho riêng ghi cách làm) + restart.

## 9. Theo dõi tiếp

- **FU-474** (hạn 15/12): (1) ngày luật kích hoạt có lý giải `manual_rules` · (2) khung đầu sáng 03/12 · cron 20:45 ngày 03/12 ghi MT/MB `PASS`.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **F15** (bản thiết kế final): giữ riêng bản trace duy nhất 03/04 → 31/05 — làm ngay sau lượt cài này, ghi ở bản sau.
- **F17 · F18 · F19**: chờ owner trả lời câu 15 (FU-481, hạn 06/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 19:58:03 · 21:30:34 · 21:34:14 (mục 2) · QD-086 C9 «mở do may — không dùng để đặt tiền» | `docs/SO_TUONG_TAC_OWNER.md` · sổ quyết định |
| `CODE_DID` | ô cổng nay «chỉ để theo dõi»; hợp đồng đầu ra live MN PASS · MT PASS · MB PASS | `evidence/cai_khoi_dong_lai_dau_ra.txt` |
| `DOC_SAID` | nhãn C9 trên /monitoring (G4) ≠ chữ động cũ | `web/frontend/monitoring.html` |

**Lệch giữa các lớp:** `OWNER_SAID` (C9) ≠ `CODE_DID` cũ — đã sửa.

TanPhatAI cần làm: cập nhật FU-513 · FU-401 · FU-250 → `CLOSED_PASS`, FU-474 còn (1) (2) hạn 15/12; ghi nhận /monitoring: ô cổng lợi thế «chỉ để theo dõi», hợp đồng đầu ra hết đỏ giả; ghi nhận owner 21:34:14 xác nhận RL-091 (sổ /pnl-tracker là cược thật, ngắn hạn).
