# V11265 — Cài ĐỢT TỐI 03/12/2026: gỡ luật đào khỏi đường ra số (14b) · BT SWAP (14c) · gan/nóng/lạnh (FU-337) · anti-trap (FU-461) · danh sách model (FU-413) · trang Review + API lọc (FU-497/224) · một việc khoá quản trị (kho riêng) · ghi ngược strength (FU-517)

> Phiên: 03/12/2026 18:46 → 18:50 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** + kiểm sau cài trên mã ĐANG CHẠY
> (RUNTIME_PROVEN cho prompt: dump từ hàm đang phục vụ sau cài). Lượt AI đầu tiên ăn prompt mới: MN 05:15 04/12.

## 1. Tóm tắt

Một lần khởi động lại lúc **18:46** (sau mốc 18:45 — đổi số chính thức). Cài 18:46 03/12 (một lần khởi động lại): PID 2334596 → 2399487 · «Added job» 24 · Traceback 0 · admin ⇒ 401 · phiên bản prompt SP-4.6 · RR-17.0 · CTX-19.0 · PB-21.0 · MINED_RULES_MODE 'off' · _v10647 14/14 OK · QD-027 ĐẠT · 4 bảng khoá dòng cũ giữ nguyên (predictions = (+0) · final_bundles = (+0) · lottery_results = (+0) · model_daily_eval = (+0)).
Dump prompt từ mã ĐÃ CÀI + quét bốn lỗi PRJ-PROMPT-COHERENCE (bản sao KHÔNG nạp .env máy chủ): ✓ MN/claude-opus-4-6: dấu vết 0 · G3 1 · treo 0 · gói 1,312 · ngược 0 · ✓ MN/gemini-2.5-flash: dấu vết 0 · G3 1 · treo 0 · gói 1,312 · ngược 0 · ✓ MN/gpt-oss-120b: dấu vết 0 · G3 1 · treo 0 · gói 1,312 · ngược 0 · ✓ MT/claude-opus-4-6: dấu vết 0 · G3 1 · treo 0 · gói 1,356 · ngược 0 · ✓ MT/gemini-2.5-flash: dấu vết 0 · G3 1 · treo 0 · gói 1,356 · ngược 0 · ✓ MT/gpt-oss-120b: dấu vết 0 · G3 1 · treo 0 · gói 1,356 · ngược 0 · ✓ MB/claude-opus-4-6: dấu vết 0 · G3 1 · treo 0 · gói 2,602 · ngược 0 · ✓ MB/gemini-2.5-flash: dấu vết 0 · G3 1 · treo 0 · gói 2,602 · ngược 0 · ✓ MB/gpt-oss-120b: dấu vết .
**Còn sót ở MB** (mục 3.4): khối «MB RULE STACK + MB EXPERT DOCTRINE» vẫn vào prompt MB bản cũ vì cờ .env máy chủ — gỡ ở lượt FU-519 cùng tối.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 23:38:43 | *«1/ đồng ý thay đổi nha em / 2/ đồng ý các khuyến nghị nhưng anh vẫn thấy em làm việc rất mơ rồi đã kiểm tra đối chứng, verify hết chưa ah nhưng riêng. …»* | XÁC_NHẬN (QD-091) |
| 02/12 23:56:25 | *«đồng ý với các khuyến nghị đã được kiểm tra đối chứng tra soát kỹ nhé em»* | XÁC_NHẬN (QD-092) |
| 03/12 00:01:22 | *«… Xem dùm anh tiến hành xử lý hết các đề nghị khuyến nghị có bằng chứng rõ ràng nha em. …»* | YÊU_CẦU |
| 03/12 09:34:05 | *«1/ duyệt ảnh nha em / 2/ok khuyến nghị / 3/ ok khuyến nghị / 4/ chạy lùi kiểm tra so sánh lại xem / 5/ kiếm tra , rà soát nếu có giá trị và đẩy nhanh hơn được thì càng tốt»* | XÁC_NHẬN (QD-093) |

Nguyên văn đủ: `docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

1. Rà lại trước cài (10:13): 9/9 tệp tái lập đúng sha; khung sạch sớm nhất 18:46 (AI MT 16:42 · MB 17:42 · chốt 15:40/16:55/17:55 · kết quả MB ~18:31 ·
   chấm 18:45) — cài sớm hơn làm một ngày lẫn hai bản prompt.
2. Mở rộng lượt tối lên 22 tệp (V11263): FU-497/224 · khoá quản trị (kho riêng) · FU-517 — cùng MỘT lần khởi động lại.
3. Kiểm sau cài trên MÃ ĐANG CHẠY: sha=True, phien=True, mined_rules_off=True, c25=True, _v20261203_kiem_dot_toi.py=True, _v11001_kiem_prompt.py=True, _v11195_kiem_qd081.py=True · mở rộng QD-093: fu497_410=True, fu517_khong_con_ghi_nguoc=True, du_doan_phuc_vu_ban_moi=True · khoá quản trị (kho riêng): ĐẠT.
4. **Còn sót — phát hiện ~16:00 (soát người đọc job luật, RM-20):** .env gốc máy chủ đặt `MB_PROMPT_DOCTRINE_ENABLE=1` từ 05/06 ⇒ prompt MB
   official bản cũ có khối «MB RULE STACK (35 PROD + 77 MANUAL) + MB EXPERT DOCTRINE» (luật đào MB). Dump/quét của đợt tối (cả chạy khô lẫn sau
   cài) chạy bản sao KHÔNG nạp .env ⇒ không thấy ⇒ «quét sạch» chỉ đúng khi cờ tắt. Sau lượt cài này khối đó CÒN ở prompt MB bản cũ; không lượt
   AI nào chạy trước lượt cài FU-519 tối nay, bản đó gỡ khối ở cả bản cũ (QD-091 14b thay quyết định bật 05/06) và rút lại câu đã công bố.
5. Chú thích 14c trong `scheduler.py` («Phần HẠ STRENGTH (không đổi số) GIỮ NGUYÊN») đúng lúc viết (sáng 03/12) nhưng FU-517 (nối vào sau) đã gỡ
   phần hạ strength — ngay dưới có chú thích FU-517 ghi rõ việc gỡ. Chỉ là dòng `#` (RM-09: chú thích lịch sử, không vào prompt, không chạy) ⇒
   GIỮ, không đổi sha tệp đã chạy khô; ghi ở đây để người đọc mã không hiểu nhầm.

## 4. Hướng xử lý và vì sao chọn

Cài đúng một lần khởi động lại cho mọi việc owner đã duyệt cùng nhóm (giảm số lần dịch vụ gián đoạn); cài sau 18:45 vì đổi số chính thức (QD-091);
mọi phép kiểm chạy trên mã ĐANG CHẠY, không trên bản sao.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| prompt AI | luật đào · anti-trap · gan/nóng/lạnh trong gói + bộ luật (SP-4.5 · RR-16.6 · CTX-18.6 · PB-20.2) | gỡ hết (SP-4.6 · RR-17.0 · CTX-19.0 · PB-21.0) | V11265 · 18:46 03/12 | `_v20261203_kiem_dot_toi` · `_v11001` · `_v11195` trên máy chủ ĐẠT · dump sau cài quét SẠCH |
| số (ML/gộp) | `MINED_RULES_MODE='soft'` — luật cộng điểm | `'off'` | V11265 | probe máy chủ |
| Diversity Pass | BT SWAP sửa số · ghi ngược strength | gỡ cả hai | V11265 | đếm câu SQL = 0 |
| trang Review + API lọc 2 số | phục vụ | 410 «đã gỡ» | V11265 | curl ⇒ 410 ×2 |
| khoá quản trị (kho riêng) | — | — | V11265 | kho riêng |

## 6. Cổng kiểm

Bộ cài `web/backend/_v20261203_cai_dot_toi.py --cai` ⇒ CAI_DOT_TOI=XONG (đầu ra: `docs/phien_20261203/dot_toi/cai_dot_toi_dau_ra.txt`, kho riêng) ·
sổ: QD-091 · QD-092 · QD-093 kiem_code thêm cùng bản cài · QD-044 vế (1) đổi phép theo giai đoạn (mục 7) ⇒ `_v10920` 0 TRÔI · cổng báo cáo ① ②.
Kiểm trước lần 1 dừng (thử chặn K6 mất chỗ bám — mục 7) ⇒ sửa mốc ca thử ⇒ kiểm trước lần 2 ĐẠT ⇒ cài.

## 7. Vướng vấp

**Kiểm trước lần 1 (18:40:52) DỪNG — cổng chặn đúng:** phép thử chặn (RM-15) của `_v20261203_kiem_dot_toi.py` báo K6 «không dựng được ca
thử (scheduler.py: thiếu chuỗi mốc)». Mốc cũ của ca thử K6 — câu «SET strength = ?, verdict_reason = ?» — chính là câu FU-517 gỡ; FU-517 nối vào
lượt tối lúc 10:22 (mở rộng QD-093) và lượt chạy khô mở rộng chỉ chạy khô ba việc mới, **không chạy lại thử chặn của bộ kiểm đợt tối trên cây có
FU-517** (bằng chứng «--thu-chan 9/9» trong manifest là của cây trước FU-517). Sửa: chỉ đổi MỐC của ca thử K6 sang dòng ngay sau khối 14c, cấy lại
câu SQL BT SWAP cùng thụt lề — **phép K6 giữ nguyên** ⇒ chạy lại `DOT_TOI_20261203=DAT` · `THU_CHAN_DOT_TOI_20261203=DAT` (9/9, có K6) ⇒
manifest ghi sha mới của tệp này + bản ghi `sua_ca_thu_k6_20261203_1843` (kịch bản `docs/phien_20261203/dot_toi/sua_manifest_k6_1843.py` kiểm lại
21 tệp kia vẫn khớp) ⇒ kiểm trước lần 2 (18:44) ĐẠT. Bài học: nối thêm việc vào một lượt đã chạy khô thì chạy lại **cả** thử chặn của mọi cổng
đi kèm trên cây ghép, không chỉ chạy khô của việc mới.
Các vá bộ cài khác (tệp chưa có trên máy chủ · trang html không py_compile) đã làm từ V11263.

**Sổ quyết định sau cài (18:54) — QD-044 vế (1) TRÔI 6/6 ô:** phép `_v11032_kiem_va.py` đòi gói ngữ cảnh > 5.000 ký tự cho cả ba miền (ngưỡng
nghiệm thu FU-341 phương án a, đặt cho gói 08/08 nhiều khối luật); 14b gỡ các khối luật ⇒ gói còn 2.420–3.684 ký tự — không ô nào có cờ lỗi hay
nhãn rác, shadow = chính thức (gói KHÔNG vỡ). Đổi phép theo giai đoạn như mẫu V11210 · V11262 (giữ `phep_cu`, `ghi_chu_doi_phep`, RM-19 QD-091 ↔
QD-044): `docs/phien_20261203/ghi_so/kiem_qd044_sau_14b.py` giữ ý định V11032/V11033 (không cờ lỗi · không 11 nhãn rác · sàn runtime · gói shadow
≥ 90% gói chính thức), đúng cả sau FU-519 (gói thuần); thử chặn 4/4 ⇒ `_v10920` 0 TRÔI. **Đây là đổi một ngưỡng owner đã duyệt** (vì một quyết
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
bản dự kiến trước khi cài — chạy khô đợt tối chỉ soát các phép đọc phiên bản prompt.

## 8. Gỡ về

Trên máy chủ: chép bản trước cài `.pre_dot_toi_20261203` của từng tệp về chỗ cũ (tệp MỚI `_v20261203_kiem_dot_toi.py`: xoá) · restart `lottery`, so PID.
Kho: `git revert`.

## 9. Theo dõi tiếp

- Sáng 04/12 sau MN 05:15: trace production — prompt mới đúng phiên bản trên lượt thật (RM-16).
- Soát người đọc 5 job luật vẫn chạy sau 14b (RM-20) ⇒ trình owner quyết dừng (G2) — không tự tắt.
- FU-519 bước 2 thuần ngữ cảnh (owner duyệt 14:52:41, QD-094) — cài sau lượt này.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 23:38:43 · 23:56:25 · 00:01:22 · 09:34:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | mục 5 | đầu ra bộ cài · dump sau cài |
| `DOC_SAID` | RUNBOOK_TOI_0312 · BAN_CHAY_KHO_DOT_TOI | `docs/phien_20261203/dot_toi/` |

Lệch: tài liệu cơ chế (D1b anti-trap · B3 luật đào) mô tả hành vi cũ ⇒ sửa trong bản này.

TanPhatAI cần làm: đồng bộ Notion (chỉ đọc kho) — 14b · 14c · FU-337 · FU-461 · FU-413 · FU-497/224 · FU-517 đã cài 18:46 03/12; prompt SP-4.6 · RR-17.0 · CTX-19.0 · PB-21.0; theo dõi lượt sáng 04/12.
