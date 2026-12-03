# V11262 — Sáng 03/12: hai đợt cài · Câu D kiểm sống ĐẠT · QD-091 · QD-092 · đợt tối (14b · 14c · FU-337 · FU-461) chạy khô ĐẠT (03/12/2026)

> Phiên: 02/12/2026 23:09 → 03/12/2026 sáng ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): đợt 1 + đợt 2 **DEPLOYED** (kiểm sau qua route thật);
> Câu D **RUNTIME_PROVEN** (lượt thật); đợt tối **CODE_READY + DRY_RUN** (cài sau 18:45 hôm nay)

## 1. Tóm tắt

Owner duyệt ảnh FU-507 và đồng ý gần hết bảng 33 câu (QD-091), rồi đồng ý bốn câu còn lại sau khi agent trình lại kèm số đo (QD-092), và giao «xử lý hết
các đề nghị khuyến nghị có bằng chứng rõ ràng». Sáng nay cài hai đợt: đợt 1 — chuỗi trượt bạch thủ trên /monitoring thành dòng thông tin (QD-090), /api/health
hết khai cứng, bộ kiểm hợp đồng hết trượt giả; đợt 2 — hai model đã rời đội AI về trạng thái đăng ký (số ra-số toàn hệ 12 → 10, mỗi miền vẫn 10). Kiểm
sống gói Câu D trên lượt thật sáng 03/12 đạt ⇒ đóng 6 mục; LSTM hết «đứng yên» ở ngày đầu, chờ ngưỡng 3 ngày đã đăng ký. Sổ quyết định: QD-091 · QD-092
(kèm phép máy) · rà 26 quyết định quá hạn (còn 0) · chép 17 quyết định Notion vào sổ kho. Đợt tối (đổi số chính thức) đã chạy khô: prompt AI gỡ dây chuyền
luật đào + gan/nóng/lạnh + anti-trap (−50,4% độ dài, quét bốn lỗi sạch), tắt luật cộng điểm cho ML/bộ gộp, gỡ nhánh sửa ngược số bạch thủ.

> ⚠ **RÚT LẠI — RL-094 (03/12/2026, V11266):** câu «luật đào + gan/nóng/lạnh + anti-trap (−50,4% độ dài, quét bốn lỗi sạch)» ở dòng trên đo trên bản dump KHÔNG nạp tệp cấu hình môi trường (.env) của máy chủ ⇒ thiếu cờ MB_PROMPT_DOCTRINE_ENABLE=1 (bật từ 05/06) ⇒ không thấy khối «MB RULE STACK + MB EXPERT DOCTRINE» (luật đào MB) trong prompt MB official thật. Đo lại CÓ .env (03/12 tối, cùng đầu vào ngày 02/12): SAU đợt tối khối này CÒN ở 3/3 prompt MB — 14b chưa trọn cho MB; độ dài 9 prompt 402,438 → 203,361 ký tự (-49.5%). Gỡ hẳn ở FU-519 cùng tối (19:18, QD-094 — QD-091 14b thay quyết định bật 05/06). Phép đo tái lập: `docs/phien_20261203/fu519/dump_vps_fu519.py` + `ket_luan_dump_vps.py`. Quyết định dựa trên câu sai: cài 14b 18:46 — hướng đúng, phần sót đã vá trước lượt AI chính thức kế tiếp (MN 05:15 04/12; dòng predictions máy chủ tạo từ 18:40 tới 19:22:42 = 0 — `docs/phien_20261203/fu519/dem_luot_ai_tu_1840.py`). Sổ rút lại (kho riêng) RL-094.

## 2. Owner yêu cầu gì (nguyên văn + giờ — prompt chính VÀ mọi yêu cầu trong phiên)

*(Nguyên văn chép từ `docs/SO_TUONG_TAC_OWNER.md`; tin 23:38:43 bỏ thẻ IDE tự gắn «tệp đang mở» ở đầu — không phải lời owner. Tin 00:01:22 kèm bản
phân tích của Notion AI dán vào — lưu nguyên ở kho riêng, không chép vào đây.)*

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 23:09:34 | *"FU-507 (hạ báo đỏ chuỗi trượt): em đã ghi quyết định của anh vào sổ thành QD-090, sửa mã xong, chạy thử trên dữ liệu thật đạt. Ảnh trước/sau em gửi lúc 22:25 — chờ anh duyệt ảnh.==> ảnh đâu ? sao tổng kết ở cuối phiên làm việc , nằm rải rác đâu sao kiếm tìm , mất mạch , tốn thời gian ⏎ Các câu chờ anh chốt: bản giải thích 33 câu em gửi lúc 22:34, mỗi câu có nguyên nhân, hệ quả và khuyến nghị. Anh chỉ cần nhắn «đồng ý theo khuyến nghị», câu nào muốn khác thì ghi số câu.==> 33 câu đât ? sao tổng kết ở cuối phiên làm việc , nằm rải rác đâu sao kiếm tìm , mất mạch , tốn thời gian ⏎ Registry vẫn đánh dấu 2 model claude-sonnet-4-6 và glm-5.1 là «được ra số», dù không miền nào dùng. Vì vậy số «mong đợi» toàn hệ ghi 12, trong khi mỗi miền chỉ có 10. ==> xử lý như nào ? ko thấy nói ⏎ Tiến độ đạt bao nhiu % rồi sao ỳ ạch quá cào cho hết token quota của anh đó hả"* | HỎI + YÊU_CẦU |
| 02/12 23:38:43 | *"1/ đồng ý thay đổi nha em ⏎ 2/ đồng ý các khuyến nghị nhưng anh vẫn thấy em làm việc rất mơ rồi đã kiểm tra đối chứng, verify hết chưa ah nhưng riêng. ⏎ FU299 cần xem kỹ trước đây có đo đạt kiểm tra thì MT cần samday MN Day và MB thì cần samday MT D và có so sánh nếu thêm samday MN day thì có lợi thế gì đó hoặc không lợi thế chỗ này em cần xem lại, chỗ này đụng câu hỏi trước đó anh có hỏi tại sao MT cột dự đoán sau lại trống ah em. Xem kỹ lại dùm anh, thử kiểm tra đối chiếu tính toán thật kỹ đưa ra khuyến nghị đúng đăng hơn thi vì chung chung. ⏎ F461 tại sao lại đóng nguyên nhân gì đóng, chắc cũng đã đo 1 thời gian và anh không trả lời quá hạn nên đóUng , sao em không kiểm tra trước đó ⏎ FU462 đồng ý nhưng anh ko có ổ cứng ngoài rồi ah em, ổ trên máy anh còn trống nhiều đó em ⏎ Phần Notion cần xem kỹ dùm anh , Notion có nhiều tài liệu em chỉ xem tài liệu liên quan đến dự án thôi nha đừng lạc đề dùm anh"* | XÁC_NHẬN + YÊU_CẦU |
| 02/12 23:56:25 | *"đồng ý với các khuyến nghị đã được kiểm tra đối chứng tra soát kỹ nhé em"* | XÁC_NHẬN |
| 03/12 00:01:22 | *"Đồng thời em xem thêm phân tích của AI Notion bên dưới dùm anh nó còn nhắc đến 107 vị trị gì có hướng nghiên cứ khả quan đó em. Xem dùm anh tiến hành xử lý hết các đề nghị khuyến nghị có bằng chứng rõ ràng nha em. ANh di ngủ sớm đây muộn rồi"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Prompt THẬT (dump từ hàm đang phục vụ) vẫn còn họ gan/nóng/lạnh sau V11001: TOP 5 GỢI Ý (điểm Score 40% từ gan) · GAN CAO · HOT · ĐỘ TIN CẬY WEIGHTS ·
   SỐ NÊN TRÁNH (COLD/HOT) · OVERDUE «sắp về» (nói ngược câu G3) · HOT BY GAP — vì chúng sinh ở ba tệp khác, mà phép kiểm của QD-037 chỉ quét gpt_analyzer
   ⇒ báo «đạt» giả từ 06/08 (RM-14).
2. Dây chuyền luật đào phủ gần nửa prompt (12/27 mục luật làm việc + 9 khối dữ liệu); khối cổng pha PB-18.0 (gpt-oss-120b) dựa hẳn vào luật ⇒ gỡ cùng; bộ
   tự kiểm C25 canh ba trường của khối đó ⇒ sửa để khỏi báo đỏ giả.
3. Bốn tập «model AI» viết cứng trong gói ngữ cảnh còn đội cũ ⇒ prompt MB ghi SAI «Best No-token: glm-5.1» (glm-5.1 là AI) — sửa cùng đợt tối (FU-413).
4. Chặn trên số đổi khi tắt luật (30 ngày, không phát lại): ≥ 56/90 miền-ngày chắc chắn không đổi phần ML/gộp; BT SWAP 0 lần từ 08/09.
5. Nhánh «hạ strength» của Diversity Pass vẫn sửa ngược dòng đã lưu (775 lần, cuối 29/10) — mở FU-517 cho owner.
6. Ba model token còn ACTIVE trong registry nhưng không ai gọi — FU-516.
7. /du-doan ghi «✅ Đủ 6/10 model» ở ngày thiếu 4/10 (MT 28/08, route trả PUBLISHED_DEGRADED) — FU-445, ảnh chờ duyệt.
8. Hai panel /monitoring (anti-trap · gan hội tụ) vẫn làm mới 60 giây trên dữ liệu đã đứng (job dừng 29/11 · 27/11).
9. Phương pháp 107 vị trí: owner đã chốt câu 24 = KHÔNG (QD-091); phân tích Notion AI không thêm bằng chứng (chính nó ghi «chưa có căn cứ nói nó hiệu quả») ⇒ giữ.
10. Câu D trên lượt thật 03/12: MN 6/6 phép (ML lệch 0,0 · combo gộp đúng 3 câu trả lời chính thức, 0 lượt gọi thêm · prompt đúng phiên bản · bundle đủ 10
    phiếu trước hạn) · MT ML 3/3 · bộ tự kiểm 18:05 02/12 26/26 · nhật ký 0 «MINED→P1 BRIDGE».
11. LSTM: «trùng top-10 với ngày liền trước» (0–10) trung bình 10 ngày trước sửa MN 7,2 · MT 7,4 · MB 5,8; sau sửa MN 03/12 2 · MT 03/12 1 · MB 02/12 0 · 03/12 4 (MB 03/12 là dòng TẠM 05:00 — dòng chốt 17:31 đọc sau). MT số #1 vẫn 93. Một
    ngày chưa được phép kết luận (RM-04) ⇒ đăng ký ngưỡng ≤ 5/10 cho 03–05/12 TRƯỚC khi có số.
12. `docs/CO_CHE_HOC_VA_XEP_HANG.md` D1b ghi MB «dùng MN(D) + MT(D)» không tách tầng — tầng ML thật chỉ đọc MT(D) (`_ADJACENT_REGIONS['MB'] = ['MT']`) ⇒ sửa câu
    (QD-092, owner chốt không thêm MN(D)).
13. Báo cáo V11261 ghi hai giờ gửi ước sai (~22:50 · ~23:05; thật 22:25:09 · 22:34:56) ⇒ rút lại tại chỗ gốc.
14. FU-511: khi chạy khô gắn rút lại, cổng `_v11085` bắt thêm một kết luận đã rút CHƯA gắn ở V10882 :45 — «Khác đúng một chỗ — cách đếm phiếu» (RL-068,
    trước chỉ ghi chỗ gốc trên trang /nghiem-thu) ⇒ gắn luôn. Phép thử đầu của agent cho miễn trừ hẹp đặt dòng cũ quá gần chỗ chèn nên «đạt» mà không
    chứng minh gì (từ khoá miễn trừ cũ trong vùng đã tha) ⇒ dựng lại dòng cũ cách > 45 dòng + thêm T10b (quét cả tệp phải CHẶN).

## 4. Hướng xử lý và vì sao chọn

Gỡ ở cấp LỚP (RM-05): một cờ `MINED_RULES_MODE='off'` cho mọi nơi cộng điểm; prompt gỡ cả khối dữ liệu lẫn mọi câu trỏ vào chúng (§60 · PRJ-PROMPT-COHERENCE),
chỉ BỎ phần trỏ luật, không viết thêm luật mới. Job đo luật giữ nguyên (không thuộc đường ra số). Cài đợt đổi số sau 18:45 (QD-091); giao diện chỉ đổi sau khi
owner duyệt ảnh (QD-086 C4). Mục nào một ngày chưa đủ kết luận (LSTM) thì đăng ký ngưỡng trước rồi đọc sau, không đóng vội.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| /monitoring khung đầu · /api/health · `_v10841` | đèn đỏ chuỗi trượt · khai cứng · trượt giả | thông tin · số thật · hết trượt giả | V11262 | cài 2026-12-03 06:31:21 (PID 2285171 → 2332912 · Added job 24 · Traceback 0) |
| registry · money_board | 12 ra-số toàn hệ · canon đội cũ | 10 · canon 10 phiếu | V11262 | cài 2026-12-03 06:35:26 (PID 2332912 → 2334596 · Added job 24 · Traceback 0) |
| phép QD-084 khoản 7 | hằng 12 · K3/K4 hết phân biệt sau đợt 2 | hằng 10 · model giả trong bộ nhớ cho K3/K4 | V11262 | thử chặn 3/3 · sổ 0 TRÔI |
| gói Câu D | chờ kiểm sống | 6 mục đóng; LSTM chờ ngưỡng | V11262 | kiểm sống chỉ đọc |
| sổ quyết định | 92 mục · 26 tới hạn | + QD-091 · QD-092 · 17 NOTION-D · FU-509 ⇒ 0 tới hạn | V11262 | 0 TRÔI · QD092_DAT |
| tài liệu cơ chế D1b | MB «MN(D) + MT(D)» chung | tách prompt AI / tầng ML | V11262 | QD092_DAT |
| `_doc_prepend` | không khoá | khoá tiến trình + fsync | V11262 | thử chặn 4/4 |
| cổng `_v11088` · 4 tệp công khai cũ | 4 chỗ gốc chưa gắn rút lại | miễn trừ hẹp · gắn RL-089 · RL-068 · RL-079 ×3 · RL-053 · RL-081 ×2 | V11262 | thử chặn 15/15 · hai cổng SACH |
| đợt tối (chưa cài) | prompt 395.199 ký tự | 196.125 ký tự | V11262 → cài tối | quét SACH · thử chặn 19/19 |

## 6. Cổng kiểm

Đợt 1 · đợt 2: một restart mỗi đợt, so PID, 24 job, 0 Traceback, admin 401, `_v10647`, QD-027, 4 bảng khoá. Câu D: `_v11222_kiem_song_cau_d` 6/6 (MN) ·
3/3 (MT) · `_v11221_kiem_song_doi_ai` DAT · K8 DAT. Đợt tối: `thu_chan_dot_toi` 19/19 · `quet_prompt` SACH · `_v11107` ĐẠT · `_v20261203_kiem_dot_toi` K1–K6
(+ thử chặn 9/9). Sổ: `_v10920_decision_ledger.py` 0 TRÔI · `kiem_qd092.py` QD092_DAT + thử chặn 4/4.

## 7. Vướng vấp

Công cụ ghi tệp đổi chuỗi chữ «gạch chéo ngược + u2500» trong script thành ký tự thật ⇒ mốc không khớp — dựng bằng chr(92). Hai lần tự đếm chuỗi thô trong phép
thử của chính agent (docstring · «FEW-SHOT» chứa «HOT») — sửa sang ast / ranh giới từ (RM-09). Phép LSTM lần đầu lọc theo `run_source='auto_daily'` nên với MB
chỉ thấy dòng 05:00 (bị lượt 17:31 ghi đè mỗi ngày — cơ chế có sẵn) ⇒ đo lại theo dòng chính thức CUỐI mỗi ngày. Sau đợt 2, bộ kiểm sổ báo QD-084 TRÔI
(5/9): chuẩn bị đợt 2 sửa đủ 13 biểu thức «== 12» nhưng SÓT script `_v11210_kiem_fu465a.py` (hằng 12 nằm trong script; bài thử K3/K4 dựa vào hai số khác nhau «toàn
cục 12 / mỗi miền 10» — hai số bằng nhau thì phép mất khả năng phân biệt). Sửa script + thử chặn 3/3 trong ~9 phút ⇒ 0 TRÔI. Bài học: chạy thử CẢ bộ
kiểm sổ trên bản dự kiến trước khi đổi số model, không chỉ grep biểu thức.

## 8. Gỡ về

Đợt 1 · 2: chép bản `.pre_dot_sang_20261203` / `.pre_dot2_20261203` về chỗ cũ + restart (so PID). Đợt tối: `.pre_dot_toi_20261203`, `MINED_RULES_MODE='soft'`.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 9. Theo dõi tiếp

- Đợt tối sau 18:45: 14b · 14c · FU-337 · FU-461 · FU-413 (+ FU-497/224 nếu duyệt ảnh) — dump lại prompt từ mã đã cài.
- FU-486: đọc ngưỡng LSTM sau lượt MB 17:31 05/12.
- FU-474: lượt cron 20:45 03/12 ghi MT/MB `PASS`.
- Ảnh chờ duyệt: FU-255 · FU-497/224 · FU-445.

> ⚠ **RÚT LẠI — RL-093 (03/12/2026, V11263):** ảnh `evidence/anh_fu255.png` (báo cáo này, công bố 03/12/2026 sáng) ghi «Khi cài: 8 cảnh báo cũ 04–05/2026 về shadow (shadow đã dừng từ G4) đánh dấu «đã xử lý»» — SAI MỘT PHẦN. Đọc lại bảng system_alerts lúc cài (03/12 09:54, trước khi sửa): 8 dòng = 5 SHADOW_EVAL_FAIL + 1 PREFLIGHT_FAIL (thiếu tệp meta_learner, 16/04) + 2 ROW_DEFICIT (lượt 04:00 — 18/04 · 26/04); 3 dòng không phải shadow cũng đã hết hiệu lực (meta-learning ra số đủ 3 miền 30/11 → 03/12; 0 cảnh báo cùng loại từ 05/2026). Đo lại: bộ cài ban ngày đọc 8 dòng trước khi sửa (kho riêng). Quyết định đã dựa vào: owner duyệt ảnh 03/12 09:34:05 (QD-093) — việc đánh dấu 8 dòng giữ nguyên, chỉ lý do của 3 dòng khác. Chi tiết: V11263 · sổ rút lại (kho riêng) RL-093.

- FU-462: ~09/12. FU-516 · FU-517 mới.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | mục 2 | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | hai đợt cài; Câu D đạt trên lượt thật; đợt tối chạy khô | `evidence/` (đầu ra bộ cài · kiểm sống · dump · quét) |
| `DOC_SAID` | QD-037 «đã gỡ gan/nóng/lạnh» (V11001) · D1b «MB dùng MN(D) + MT(D)» | `docs/OWNER_DECISION_LEDGER.json` QD-037 · `docs/CO_CHE_HOC_VA_XEP_HANG.md` D1b |

**Lệch giữa các lớp:** `DOC_SAID` (QD-037 đã thi hành từ 06/08) ≠ `CODE_DID` (prompt thật còn gan/nóng/lạnh) — phép kiểm cũ mù; sửa ở đợt tối.
`DOC_SAID` (D1b MB dùng MN(D) cho cả hệ) ≠ `CODE_DID` (tầng ML chỉ MT(D)) — sửa tài liệu (QD-092). `OWNER_SAID` (QD-049/QD-086 C10 «thiếu model thì nhãn
DEGRADED») ≠ giao diện /du-doan (ghi «Đủ») — FU-445.

TanPhatAI cần làm: ghi QD-091 · QD-092 (sổ kho là sổ quyết định chính); FU-507 · FU-257 · FU-515 · FU-506 · FU-485 · FU-489 · FU-490 · FU-491 · FU-492 · FU-495 · FU-510 · FU-443 · FU-509 · FU-511 CLOSED_PASS (sổ rút lại: 4 tệp công khai cũ đã gắn); FU-300 · FU-337 · FU-461 · FU-413 cài tối 03/12; theo dõi FU-486 (ngưỡng 05/12), ảnh FU-255 · FU-497 · FU-445 và FU-516 · FU-517 mới.
