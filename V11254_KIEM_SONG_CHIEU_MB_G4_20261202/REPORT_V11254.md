# V11254 — Kiểm sống chiều 02/12 sau G4 + Câu D: MB đạt · G4 «hôm sau» 8/8 — FU-475 · FU-484 · FU-270 · FU-349 đóng (02/12/2026)

> Phiên: 02/12/2026 ~18:10 → ~18:40 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): số đo **RUNTIME_PROVEN** (chỉ đọc máy chủ) · tài liệu + công cụ local ·
> không đổi gì trên máy chủ

## 1. Tóm tắt

Lượt thật đầu tiên của MB sau G4 (07:22) và Câu D (09:31) đạt mọi phép: đội AI 3/3 · bundle 10 phiếu không loại ai · Câu D 6/6 (ML chính thức hết lệch đặc
trưng, combo chỉ gộp câu trả lời đã lưu, LSTM không lặp số hôm qua) · K8. G4 «kiểm hôm sau» đạt 8/8 trên số thật của cả ngày. Đóng FU-475 · FU-484 · FU-270 ·
FU-349. FU-401: C25 hết canh nhầm lane nhưng tiền đề chú thích đã cũ — sửa ở lượt cài chỉ-chú-thích tối nay. PLAYBOOK §1 sửa giờ AI MT/MB cho đúng máy.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này. Mọi phép của bản này chỉ ĐỌC — không đổi số.

## 3. Đào bới / phát hiện

1. Kiểm sống MB 18:10: đội AI 3/3 dòng hợp lệ trước 17:58 · combo-super 17:32:07 · bundle BT 39 · lô 39, 74 · 10 phiếu, loại `[]` · K8 đúng · «MINED→P1 BRIDGE» 0 ·
   «CHỐT GẤP» 0 · «Combo Super [soft] boost» 1 (PHASE 4 — còn, thuộc Câu 14b chờ owner).
2. Câu D ở MB 6/6: ML chính thức meta / xgb / rf tạo 17:31 (sau mốc 09:31) `lech_max 0,0` · combo `GOP_TRA_LOI_CHINH_THUC` từ gpt-oss-120b · gemini-2.5-flash · lstm,
   không nguồn sai · prompt `PB-20.2 · SP-4.5 · RR-16.6` · bundle đủ 10 · LSTM #1 hôm nay 24 ≠ hôm qua 52 (dòng sau mốc) — điểm dữ liệu đầu tiên của Câu D-3 LSTM.
3. Bộ kiểm đội AI báo `TRUOT K4` ở lượt đầu: khung nhật ký MB bắt đầu 17:35 nhưng dòng `[COMBO_ROSTER_GATE] MB … loai_ngoai_roster=[]` ghi 17:32:07 (sau Câu D-1
   combo xong cùng giây với đội AI). Đọc thẳng nhật ký 17:25–18:15: dòng có, 0 «No API key for», 0 TIMEOUT ⇒ báo trượt GIẢ do khung giờ. Sửa khung (MT 16:25– ·
   MB 17:20–) rồi chạy lại ⇒ đạt. Khung MT cũ (16:35–) cũng chỉ vừa kịp dòng 16:35:40.
4. G4 «kiểm hôm sau» 18:11 (`fu475_g4_hom_sau.py`, chỉ đọc) — 8/8: K1–K4 G4 · 32/32 nhãn ngày `/monitoring` · 14 log của script nhóm B, mới nhất 02/12 06:25 —
   im từ trước giờ cài 07:22:30 · `du_doan_test_bundles` / `experimental_preview_shadow` 0 dòng sau giờ cài · bundle MN 05:16:22 · MT 16:35:40 · MB 17:32:07 trước
   hạn, mỗi miền 10 phiếu · khoá `/choi` = số official cả 3 miền (MN 94 · MT 70, 15 · MB 39, 74) · `_v10900` 18:05 26/26 OK (hôm qua 0 lệch) · sổ quyết định 0 TRÔI.
5. Sổ quyết định có 1 phép «không kết luận được»: QD-056 — bộ đo D-2 từ chối chạy vì dữ liệu local cũ hơn 6 giờ (cổng RM-01, đúng thiết kế); sổ ghi rõ «cấm đọc
   thành TRÔI». Không liên quan G4.
6. Hook đầu phiên Claude Code: 3 lượt phiên thật (nén ngữ cảnh) 12:35:40 · 14:03:56 · 17:05:01, mỗi lượt ghi briefing + XONG — đạt ngưỡng FU-349.
7. C25 (FU-401): 28 dòng có trace ngày 01–02/12 đều official, 0 shadow ⇒ hết canh nhầm lane; lượt 18:05 OK · 0. Tiền đề chú thích «gpt_analyzer bắt buộc 3 trường»
   đã cũ: ba trường thuộc `PHASE_FIRST_JSON_CONTRACT`, áp cho tập rỗng; chỉ gpt-oss-120b trả đủ 3 trường; lối gọi OpenRouter chỉ gửi `json_object` (không lược đồ)
   — giả thuyết «lược đồ JSON» của chính agent bị bác khi đọc mã; nguyên do thật chưa tra (không cần cho kết luận).
8. Giờ AI thật (`scheduler_logs` +7, §55): MT 16:34:46 → 16:35:40 do chuỗi V10.3 «Chaining AI predict MT sau MN scrape»; job `auto_ai_mt` 16:42:00 gặp
   `AI_ONCE_DAILY_BLOCK`. MB 17:31:07 → 17:32:07; 17:42:00 `AI_ONCE_DAILY_BLOCK`. PLAYBOOK §1 ghi «16:42 / 17:42 AI» ⇒ sửa.
9. `MB_WATCHDOG` 17:55: «prediction already complete (ai_chain=4, bundle=1)» — không báo giả (phần watchdog của FU-454 đã đạt từ 28/11).
10. Sáu mặt quy tắc + PLAYBOOK ghi bộ tự kiểm «24 phép»; máy chạy 26 `check_id` (C1–C26) ⇒ mở FU-512.

## 4. Hướng xử lý và vì sao chọn

Mỗi FU đóng theo đúng ngưỡng đã ghi trong sổ, đọc trên số thật của cả ngày (RM-16). Báo trượt K4 không được nhận cũng không bỏ qua: đọc thẳng nhật ký, thấy dòng
có thật, rồi mới sửa khung của bộ kiểm. Chữ «24 phép» ở sáu mặt quy tắc là việc riêng (sửa CLAUDE.md trước, sinh lại hai mặt sinh) — mở FU-512, không gộp vào bản
kiểm sống.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261202/kiem_chieu/fu475_g4_hom_sau.py` · `fu401_c25.py` — công cụ chỉ đọc (mới).
- `web/backend/_v11221_kiem_song_doi_ai.py` — khung nhật ký K4: MT 16:25– · MB 17:20– (công cụ local).
- `docs/PLAYBOOK_PERIODIC_FULL_SYSTEM_CHECK.md` §1 — hai dòng giờ AI MT / MB.
- Sổ: FU-475 · FU-484 · FU-349 → `CLOSED_PASS` · FU-270 → `CLOSED` · FU-401 → `READY_NOT_DEPLOYED` (hạn 03/12) · FU-506 cập nhật · FU-512 mở.

## 6. Cổng kiểm

    KIEM_SONG_MB_V11221=DAT · KIEM_SONG_CAU_D_V11222=DAT (6/6 phép đạt) · K8 true · MINED→P1 BRIDGE = 0 · CHỐT GẤP = 0
    KQ_FU475: k1=DAT k2=DAT k3=DAT k4=DAT k5=DAT k6=DAT k7=DAT k8=DAT
    KQ_FU401: hq_du=2 hn_du=2 hn_da_chay=11 mat=0 · C25 18:05 OK · 0
    KQ_FU349: VAO_HOOK phiên thật = 3 · XONG = 3

Bằng chứng: `evidence/kiem_mb_20261202_out.txt` · `evidence/kiem_mn_20261202_out.txt` (MN 05:16 — trước giờ cài, đối chứng) · `evidence/fu475_g4_hom_sau_20261202_out.txt` ·
`evidence/fu401_c25_20261202_out.txt` · `evidence/fu349_hook_out.txt` · `evidence/ledger_18h_out.txt`.

## 7. Vướng vấp

Lượt kiểm MB đầu tiên báo `TRUOT K4` — sai do khung giờ của bộ kiểm, không phải do hệ (mục 3.3). Một giả thuyết của chính agent («gpt-oss-120b trả 3 trường vì
lược đồ JSON») bị bác khi đọc lối gọi OpenRouter — ghi lại để không ai dùng tiếp.

## 8. Gỡ về

`git revert` commit của bản này (tài liệu + công cụ local); khung cũ của bộ kiểm đội AI giữ ở kho riêng. Không có gì trên máy chủ cần gỡ.

## 9. Theo dõi tiếp

- ~18:50: FU-468 — tiền `/choi` theo nháy sau kết quả MB (đối chiếu hàm của trang với tính lại độc lập).
- 19:02: FU-498 — lượt 19:00 cổng lợi thế ghi 3 dòng theo nháy.
- 19:30–19:55: cài bảng override-watch tính theo nháy (FU-494).
- 21:40: lượt cài chỉ-chú-thích — FU-250 (`_v10861`) + FU-401 (chú thích C25).
- Tối 02/12: FU-512 — sửa «24 phép» → 26 ở sáu mặt + PLAYBOOK.
- Sáng 03/12 sau 05:15: phần còn lại của Câu D (FU-485/486/489/490/491/492/506) ở MN.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | MB đạt · G4 8/8 · hook chạy · AI MT/MB chạy theo chuỗi sau kết quả | các tệp `evidence/` · `scheduler_logs` |
| `DOC_SAID` | PLAYBOOK §1 «16:42 / 17:42 AI» · sáu mặt «24 phép» · chú thích C25 «bắt buộc 3 trường» | PLAYBOOK · CLAUDE.md §55 · `_v10900_consistency_guard.py` |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở ba chỗ — giờ AI (đã sửa PLAYBOOK) · «24 phép» (FU-512) · chú thích C25 (FU-401, sửa 21:40).

TanPhatAI cần làm: cập nhật FU-475 · FU-484 · FU-349 → `CLOSED_PASS`, FU-270 → `CLOSED`, FU-401 → `READY_NOT_DEPLOYED` hạn 03/12; theo dõi FU-512 (sáu mặt «24 phép» → 26) và Câu D sáng 03/12.
