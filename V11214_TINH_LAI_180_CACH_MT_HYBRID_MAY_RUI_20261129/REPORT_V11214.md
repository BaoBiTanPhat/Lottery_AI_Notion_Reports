# V11214 — Tính lại 180 cách chọn số: không cách nào lời thật · lane lời nhất MT_HYBRID_V1 kiểm độc lập ⇒ «may rủi» · trả lời Câu 1 · đính chính số báo qua chat

> **Phiên bản:** V11214 · **Ngày:** 29/11/2026 12:35 → ~13:45 ICT · **Repo riêng:** `020c978` · **governance_seq:** 528 · **Quyết định:** không có quyết
> định mới (thi hành QD-085) · **Tầng (RM-12):** `REPORT_PROVEN` — không đổi runtime, crontab, trang sống; mọi số chạy TRÊN VPS, DB chỉ đọc, script commit kèm.

## 1. Tóm tắt

- **Câu trả lời cho «không còn phương pháp nào lời hơn sao?»: không có cách nào lời thật.** Tính lại **180 cách chọn số** — mọi lane thử nghiệm (39),
  từng model (16), số official, số khoá `/choi`, cả bạch thủ lẫn song thủ, 3 miền, 01/07 → 28/11 — cách lời nhất cũng chỉ ở mức «may nhất khi không ai
  biết gì»: mô phỏng 4.000 lần cho p = 0,18. «Chọn cách vừa lời nhất rồi đánh tuần sau» (đúng cách `/choi` đang làm) đo ngoài mẫu không khác ngẫu nhiên.
- **Lane lời nhất `MT_HYBRID_V1` (+112,5tr, z +3,01) được kiểm độc lập bằng 5 agent** ⇒ phán quyết **`MAY_RUI`**: không gian lận (số chọn xong 17,5 giờ
  trước giờ xổ), nhưng 7 tuần trước đó chưa ai nhìn cùng mã chỉ ra đúng mức ngẫu nhiên (z −0,01), và đầu vào của lane thuộc đúng các kiểu đã bị loại trừ
  khi kiểm nguồn kết quả xổ (V11212).
- **Câu 1 — vì sao khuyến nghị A dù số quá khứ âm:** không phải vì A lời hơn; mọi cách cùng kỳ vọng mất 2%. A gọn nhất (số giống `/du-doan`, không cần lane
  nào ⇒ dừng được toàn bộ bộ máy thử nghiệm). B «đang lời» là may của các tuần đã qua, không mang sang tuần sau.
- **Đính chính:** số em báo qua chat lúc ~12:50 (132 ngày, +109,8tr, «khoảng 4%») có lỗi đọc số — xem mục 3.6.
- **Vá lỗi đọc số 00–09** trong script đo; **số V11212 đã công bố không đổi** (chạy lại, 164 dòng y hệt).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn |
|---|---|
| 29/11 ~12:35 | *«Câu 1: khuyến nghị tiền toàn âm không mà sao khuyến nghị với phương pháp này em, lý do là gì anh chưa hiểu ⏎ Câu 2 : thêm dòng nha em ⏎ Câu 3 không cần thiết ⏎ xem kỹ dùm anh tính toán lại dùm anh không còn phương pháp nào lời hơn sao em?»* |
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* |

Câu 2 · Câu 3 đã áp vào demo ở V11213. Báo cáo này trả lời Câu 1 và câu cuối.

## 3. Đào bới / phát hiện

1. **[A] Xếp hạng 180 chuỗi** (`_v11214_so_sanh_phuong_phap.py`, thước 50 điểm/số/đài): lời nhất MT `MT_ADAPTIVE_EXPLOIT_V1` song thủ +130,2tr (117 ngày,
   z +3,24) · MT `MT_HYBRID_V1` +112,5tr (150 ngày, z +3,01) · MT `MT_ADAPTIVE_EXPLOIT_V1` bạch thủ +99,9tr · MT `glm-5.1` song thủ +92,2tr … lỗ nhất MT
   `meta-learning` song thủ −160,8tr. 80/180 chuỗi lời; 5 chuỗi z > +1,96 (nếu ngẫu nhiên kỳ vọng ~4,5), 3 chuỗi z < −1,96.
2. **[B] Nền «lệch ngày»** (số ngày t chấm với kết quả ngày t+s, s = 1…60, chỉ về tương lai — lệch về quá khứ cho lane dùng số vừa về tự «trúng», em đã
   bỏ): lời nhất khi không ai biết gì có z trung vị +2,60, 90% trong [+1,82; +3,32] ⇒ z thật +3,24 ở phân vị 85%.
3. **[G] Mô phỏng 4.000 lần** (mỗi chuỗi thay bằng số ngẫu nhiên, giữ ngày và số lượng số, chấm với kết quả thật — p chính xác, không tra bảng chuẩn vì đuôi
   phân phối nháy dày gấp ~1,9 lần): (a) z lớn nhất +3,24 ⇒ **p = 0,179**; (b) «lời đều hai nửa» +2,15 ⇒ **p = 0,062** — phép (b) đặt ra sau khi nhìn số và là
   phép thứ hai ⇒ phải dưới 0,025: **không đạt**.
4. **[C] Chọn cách đang lời nhất rồi đánh tuần sau** (đổi mỗi thứ Hai, ngày đánh ngoài cửa sổ chọn), gộp 3 miền × 2 kiểu: cửa sổ 30 ngày +71,5tr z +1,14 ·
   60 ngày −17,9tr z +0,15 · 90 ngày +31,9tr z +0,76 — không khác ngẫu nhiên.
5. **[D] Hai nửa:** 10 chuỗi lời nhất nửa đầu (+622,7tr) ⇒ nửa sau +116,5tr (z +1,55); tương quan thứ hạng 156 chuỗi giữa hai nửa −0,013 ⇒ cách lời trước
   không lời tiếp.
6. **[E] Các phương pháp `/choi` đang khoá (B):** MT `MT_HYBRID_V1` +112,5tr · MT `MT_ADAPTIVE_BUDGET_SELECTOR_V1` +0,9tr · MB `MB_SCREEN_ADAPTIVE_V1` song
   thủ +23,2tr (nửa đầu −49,4 / nửa sau +72,5 — đảo chiều) · số khoá `/choi` MT +61,4tr (z +1,43), MB −24,2tr. Official: MT lô −48,1tr · MB lô −30,4tr · MN
   bạch thủ −25,7tr — tất cả trong dao động ngẫu nhiên.
7. **[F] Khối chưa ai nhìn 07/05 → 30/06** (cùng mã lane): `MT_HYBRID_V1` 53 ngày +5,5tr (z +0,33) · `MT_ADAPTIVE_EXPLOIT_V1` song thủ −18,4tr (z −0,41).
8. **Kiểm độc lập 5 agent** (`evidence/kiem_doc_lap_MT_HYBRID_V11214.md`, nguyên văn):
   - *Tính lại bằng mã riêng:* khớp; chỉ ra lỗi đọc số (mục 3.10). p chính xác riêng HYBRID 0,0024 (z tương đương +2,82) × 180 chuỗi = 0,44. Bỏ 5 ngày
     lời nhất: z +1,45. Theo tháng: T7 +27,4 · T8 +0,2 · T9 +38,1 · T10 +29,6 · T11 +17,2 (triệu).
   - *Rò dữ liệu:* không có — 602/602 dòng tạo 16:40–17:00 (MT xổ 17:15, kết quả vào DB 17:30–17:35); số HYBRID = số bộ chọn V67 tính 23:40 đêm D-1 (150/150
     ngày); không có lệnh UPDATE/REPLACE nào trên bảng lane; số khoá `/choi` khớp 134/134.
   - *Nền mô phỏng 2 × 5.000 lần:* p z lớn nhất 0,18 (độc lập) · 0,135 (giữ tương quan); hai nửa 0,06 / 0,047. 4 chuỗi đầu bảng thực chất ~2 lượt cược
     (HYBRID bạch thủ ≡ song thủ vì lô luôn 1 số; HYBRID trùng ADAPTIVE 63%).
   - *Lịch sử:* dựng 07/05; chỉnh bằng dữ liệu lần cuối 10/05; ADAPTIVE đổi luật 22/07 (từ một ca MB). Ngoài mẫu thật đã có: 11/05 → 30/06 — HYBRID bạch thủ
     48 ngày −2,4tr, z −0,01; nếu lợi thế thật thì phải +42 ± 22tr (lệch −1,9 SD). 01–20/07 góp 40% tiền lời trong 15% số ngày.
   - *Phán quyết:* **`MAY_RUI`** — «chưa được phép kết luận có phương pháp lời» (RM-04), không phải «đã chứng minh bằng 0»; ước lượng thận trọng ~1,055 × nền
     ± 0,106 (ROI ~+3%, khoảng tin cậy chứa 0) — nhỏ tới mức cần 13–16 năm mới đo được.
9. **Phát hiện phụ:** `experimental_preview_shadow` bị ghi lại SAU giờ xổ (137/150 ngày khác số) — 4 bộ theo dõi đang đo trên số đã nhìn trước (`FU-472`).
   Các tuyên bố hiệu quả HYBRID cũ («57,1%» V71/V73 · «MT 4/4» V77 · «29/68 = 43%») đo trên bản chạy lại sau giờ xổ hoặc trong mẫu (`FU-473`).
10. **Lỗi đọc số trong script đo:** `_v11212_tong_ket.so()` gặp chuỗi trần «05» thì `json.loads` báo lỗi (JSON không nhận số 0 đứng đầu) ⇒ trả rỗng ⇒ bạch
    thủ lane 00–09 bị bỏ (966/10.332 dòng lane). Đã vá; chạy lại `_v11212_tong_ket.py`: **164 dòng y hệt bản V11212** (bạch thủ official đọc bằng `str()`, danh
    sách bằng JSON — không đi qua chỗ lỗi).

## 4. Hướng xử lý và vì sao chọn

- **Hỏi đúng câu trước:** «có cách nào lời không» phải tính tới việc đã soi bao nhiêu cách (180) — dùng mô phỏng cho p chính xác, kèm nền giữ tương quan.
- **Không tin một nguồn:** kết quả của em được 5 agent kiểm lại bằng mã riêng, mỗi agent một góc; khi họ tìm ra lỗi của em, em vá và chứng minh số cũ đã
  công bố không bị ảnh hưởng.
- **Đề xuất Câu 1:** **A — số official cố định** (gọn nhất, cùng kỳ vọng, dừng được toàn bộ lane). **Tuỳ chọn** theo dõi TRÊN GIẤY `MT_HYBRID_V1` 143 ngày
  MT (không đặt tiền, đăng ký trước, đọc một lần ~25/04/2027: ≥ 79 nháy ⇒ lặp lại · ≤ 62 ⇒ bác hẳn · ở giữa ⇒ đóng hẳn) — cần owner duyệt mã QD (K4).
- **Không đổi gì trên VPS** trong bản này.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| tính lại 180 cách | chỉ 3 nhóm (official · /choi) ở V11212 | 180 chuỗi + nền lệch ngày + mô phỏng + đuổi người thắng + hai nửa + khối chưa nhìn | V11214 | `SO_SANH_V11214=XONG` (37 s) |
| kiểm độc lập MT_HYBRID_V1 | — | 5 agent, phán quyết `MAY_RUI` | V11214 | `evidence/kiem_doc_lap_MT_HYBRID_V11214.md` |
| `so()` đọc số | «05» ⇒ rỗng | «05» ⇒ ['05'] | V11214 | thử 8 dạng đầu vào; V11212 chạy lại 164 dòng y hệt |
| demo `/choi` mục 3 | chọn A/B không giải thích | giải thích bằng số + tuỳ chọn theo dõi giấy | V11214 | trang mở 200 |
| sổ | — | FU-471 (theo dõi giấy) · FU-472 (bảng ghi lại sau xổ) · FU-473 (rút lại tuyên bố cũ) · FU-468 cập nhật | V11214 | `_v11062_nang_version.py --kiem` ĐẠT (seq 528) |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| `_v11214_so_sanh_phuong_phap.py` (VPS, sha256 `7f5fe342…`) | `SO_SANH_V11214=XONG` |
| `_v11212_tong_ket.py` sau vá (sha256 `6181f996…`) | 164 dòng y hệt bản V11212 |
| `_v11062_nang_version.py --kiem` | ĐẠT · seq 528 · last V11214 |
| `_v10920_decision_ledger.py` | «KHÔNG CÓ QUYẾT ĐỊNH NÀO BỊ TRÔI» |
| `_v10921_report_gate.py` ① ② | xem `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- **Lỗi đọc số của chính em** làm số bạch thủ lane sai (132 ngày thay vì 150) và làm thống kê «lời đều hai nửa» lệch — agent kiểm độc lập bắt được. Em đã báo
  owner con số sai qua chat (đính chính ở mục 1 và trong CHANGELOG theo PRJ-RETRACTION-001: chỗ gốc · nguyên văn · số đúng · quyết định đã dựa vào: không có).
- Nền «lệch ngày» bản đầu lệch cả về quá khứ ⇒ phân vị 95% bị thổi lên +7,38; bỏ lệch quá khứ còn +3,32.
- Nền «hai nửa» bản đầu tính cả lần lệch không hợp lệ (nửa sau hết ngày) ⇒ p trông nhỏ hơn thật; đã loại.
- Phiên làm việc bị ngắt giữa chừng; ba đợt kiểm chạy tiếp bằng bộ nhớ đệm (không mất kết quả đã có).

## 8. Gỡ về

Không áp dụng vì không đổi runtime, crontab hay trang sống. Vá `so()` chỉ ảnh hưởng script đo; bản trước vá lưu ở `backups/_v11212_tong_ket.py.pre_v11214`
(kho riêng).

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu |
|---|---|---|
| FU-468 — Câu 1: A (khuyến nghị) hay B | **owner** | kho riêng `docs/FOLLOW_UP_TRACKER.md` · demo `web/frontend/_v11213_demo_choi_trung_thuc.html` · hạn 03/12 |
| FU-471 — có theo dõi trên giấy `MT_HYBRID_V1` 143 ngày không (cần mã QD) | **owner** | như trên · hạn 03/12 |
| FU-469 — G2 dừng bộ máy thử nghiệm (đang phản biện từng lệnh) | agent | như trên · hạn 01/12 |
| FU-470 — G3b chạy khô «chỉ model miễn phí» (đang phản biện thiết kế) | agent | như trên · hạn 03/12 |
| FU-472 — 4 bộ theo dõi đọc bảng ghi lại sau giờ xổ | agent (cùng G2) | như trên · hạn 01/12 |
| FU-473 · FU-466 — rút lại các tuyên bố/số P&L cũ đúng chỗ đã công bố | agent | như trên · hạn 05/12 |
| FU-463 — mật khẩu root (đến hạn hôm nay) | **owner** | kho riêng |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 12:35 hỏi lý do khuyến nghị A khi «tiền toàn âm», «không còn phương pháp nào lời hơn sao»; 13:17 đòi kết quả chi tiết + đề xuất hoàn hảo; 13:26 đòi báo cáo đầy đủ lên GitHub | kho riêng `docs/SO_TUONG_TAC_OWNER.md` 29/11 |
| `CODE_DID` | 180 cách: lời nhất p 0,18; đuổi người thắng ≈ 0; MT_HYBRID_V1 `MAY_RUI` | `evidence/so_sanh_phuong_phap_V11214.txt` · `evidence/kiem_doc_lap_MT_HYBRID_V11214.md` |
| `DOC_SAID` | trang `/choi` hiện «P&L 60 ngày» của phương pháp đang khoá; tuyên bố cũ «HYBRID 57,1%», «MT 4/4» | `web/frontend/choi.html:758` · CHANGELOG V71/V73/V77 (kho riêng) |

**Lệch:** `DOC_SAID` (tuyên bố HYBRID cũ) ≠ `CODE_DID` (đo trên bản chạy lại sau xổ) ⇒ `FU-473`. `CODE_DID` (chat 12:50 của agent: 132 ngày, «khoảng 4%») ≠
số đúng (150 ngày, p 0,062) ⇒ đính chính trong bản này.

**TanPhatAI cần làm:** ghi kết luận «180 cách chọn số không cách nào lời thật; lane lời nhất `MT_HYBRID_V1` = `MAY_RUI` sau kiểm độc lập» vào trang tổng quan;
ghi đính chính số báo qua chat 29/11 ~12:50; mở theo dõi FU-471 (theo dõi giấy, chờ owner) · FU-472 · FU-473 (hạn 05/12, cùng FU-466); FU-468 chờ owner
chọn A/B. Code đi trước tài liệu: không — script, vá và tài liệu cùng commit `020c978`.
