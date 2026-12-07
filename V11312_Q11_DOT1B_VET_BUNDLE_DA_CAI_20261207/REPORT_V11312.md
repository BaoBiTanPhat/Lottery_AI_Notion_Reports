# V11312 — Q11 đợt 1b (FU-535 mục 5 · Q12 C6 (a)): vết bundle ngày ghi đè tả đúng bạch thủ (FU-429) + nguồn giải theo dòng đã dùng + số phiếu theo hệ số làn — ĐÃ CÀI 21:50 (07/12/2026)

> Phiên: 07/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** (sha máy chủ · PID · nhật ký 3 phút · 4 bảng khoá) — **chưa chạy tự nhiên**
> (bundle thật đầu tiên sau cài: MN sáng 08/12). Phép thử = **REPORT_PROVEN** trên bản chép (phát lại bundle, không gọi AI, không ghi DB thật).
> Căn cứ: QD-099 (g) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

- **Đã cài 21:50:22–21:50:22** `main.py` + `gpt_analyzer.py` (phiếu cài `q10_q11/q11_dot1/phieu_cai_1b.md`): PID 2982610 → 2990981 · 19 job · 0 Traceback · khách 401 ·
  0 dòng predictions / final_bundles mới · dòng cũ 4 bảng khoá giữ nguyên. **Không đổi 5 thẻ FINAL** — chỉ vết bundle + một docstring:
  - **5a (FU-429):** ngày GHI ĐÈ bạch thủ (V10640 MN), vết `top1_reason` · `top2_reason` · danh sách rơi · near_miss trước tả HẠNG 1 THEO ĐIỂM (số không phải bạch
    thủ) ⇒ nay tả bạch thủ THẬT + «GHI ĐÈ: hạng 1 theo điểm là … — <căn cứ>»; ngày thường không đổi một byte;
  - **5b:** nguồn giải trong vết chỉ gộp từ các dòng bundle đã dùng (trước gộp cả dòng ngoài đội: ví dụ 5 → 4 model ở mọi ngày đo);
  - **5c:** `lane_fusion_policy` thêm số phiếu THẬT được áp từng hệ số làn — MT: ×0,95 áp 4 phiếu, **×1,15 áp 0** (nhãn ×1,15 giữ vì nhánh mã còn);
  - **C6a (Q12):** docstring Gemini «thinking_budget=0 disables thinking» (cấu hình gọi không đặt) ⇒ chú thích đúng mã.
- **Phép chạy** (`thu_dot1b.py`, phát lại `generate_final_bundle` trên hai bản chép cùng ảnh chụp DB): **THU_Q11_DOT1B=DAT · 0 ca lệch** — 14 ca, **5 thẻ giống từng byte ở
  cả 14**; 3 ngày MN từng ghi đè (07/11 · 11/11 · 14/11) tái hiện đúng ghi đè V10640 và vết bản sửa tả bạch thủ thật; thử chặn: bản cấy lỗi đổi logic bị bắt 3 ca.
- **QD-099 thêm kiem_code K5:** mã mới ĐẠT · thử chặn 41/41 · mã trước cài 1b TRƯỢT 10 dấu hiệu.
- Q12 **C3 (a)** (chú thích «vân tay phủ trọn payload») CHƯA làm — phải đi kèm bản rút lại tại chỗ gốc (kiem_code QD-094 · bảng `REPORT_V11266`), làm đợt sau.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q11 (nguyên văn, trích — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 172):

- «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.»

Không có lời mới của owner trong phiên tối.

## 3. Đào bới / phát hiện

- **Đối chiếu lại dòng mã (RM-10):** bốn chỗ ghi đè bạch thủ trong `generate_final_bundle` — V10640 (MN, theo cấu hình) · V10767 / V10789 / V10790 (MB/MT, cờ đang TẮT) ·
  khối vết Step 7 lấy `ranked[0]` làm «hạng 1» ⇒ ngày ghi đè tả sai số; câu đọc nguồn giải không lọc dòng; nhánh ×1,15 (`run_source=rerun_post_mn`) vẫn còn
  trong mã, không còn lượt MT nào mang run_source này; không chỗ nào khác đọc `lane_fusion_policy`.
- **Phát lại tái hiện đúng lỗi FU-429:** 07/11 bạch thủ 52 / hạng 1 điểm 24 · 11/11 04 / 90 · 14/11 19 / 85 — ba ngày bản đồ 4.29 ghi «top1_reason nói số KHÁC bạch
  thủ». Bản sửa: «selected 52 … GHI ĐÈ: hạng 1 theo điểm là 24 … bạch thủ ở hạng 2 — V10640 …».
- **Độ nhạy của bundle:** đổi hệ số làn MT 0,95 → 0,96 (bản cấy lỗi) đổi cả 5 thẻ ở 2/3 ngày MT đo — ghi nhận, không kết luận gì thêm (QD-085 G1).
- **Phép chạy tự nhiên** `kiem_tu_nhien_q11_dot1b.py` thử trên bundle 07/12 (mã cũ): TRƯỢT đúng chỗ (3 bundle thiếu `so_phieu_theo_he_so_lan`; máy chủ chưa phải bản sửa).

## 4. Hướng xử lý và vì sao chọn

- 5a chỉ chạy khi bạch thủ ≠ hạng 1 theo điểm ⇒ ngày thường vết giữ nguyên từng byte (phép chạy kiểm cả hai ca).
- 5c GIỮ nhãn ×1,15 (gỡ thì vết bỏ sót một nhánh mã còn tồn tại) và thêm số phiếu thật — vết nói đúng cả «quy tắc» lẫn «đã áp bao nhiêu».
- Cài ngay tối 07/12 (khung được phép): không đổi 5 thẻ; bundle MN sáng 08/12 là lượt tự nhiên đầu tiên. Đợt 1a (AI · combo) và 1b (bundle) ở đường khác nhau ⇒ hai phép
  kiểm tự nhiên tách riêng; phép kiểm đợt 1a nhận cả sha gpt_analyzer sau 1b (chỉ khác docstring).

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| `main.py` (máy chủ + kho) | `849ae5250dea308a` | `245d0219cacf240e` (5a · 5b · 5c) | V11312 · cài 21:50:22 | `thu_dot1b_out.txt` · `cai_q11_dot1b_cai_out.txt` |
| `gpt_analyzer.py` (máy chủ + kho) | `f2ed698daee89e21` | `cd6cd51e9d393f52` (C6a docstring) | V11312 · cài 21:50:22 | phép tĩnh `dung_ban_sua_dot1b_out.txt` |
| QD-099 kiem_code | K1–K4 | + K5 (đợt 1b) | V11312 | `kiem_qd099_k5_out.txt` |
| FU-535 | DEPLOYED_PENDING_LIVE_VERIFY (đợt 1a) | DEPLOYED_PENDING_LIVE_VERIFY (đợt 1a + 1b) | V11312 | khối FU-535 |
| công cụ phiên | — | `dung_ban_sua_dot1b.py` · `thu_dot1b.py` + tệp lái · `cai_q11_dot1b.py` · `kiem_tu_nhien_q11_dot1b.py` | V11312 | — |

## 6. Cổng kiểm

- Phiếu cài (PRJ-INSTALL-CHECKLIST-001 — trích): **quyền** đổi đúng 2 tệp mã, khách 401 trước/sau · **giờ** 21:50 (ngoài khung cấm) · **phép kiểm riêng**
  phép tĩnh C6a + phát lại bundle 14 ca (DAT, thử chặn DAT) · **điểm dừng** sha lạ / Traceback / PID không đổi / job ≠ 19 / dòng mới / 4 bảng khoá lệch · **gỡ về**
  `cai_q11_dot1b.py --go-ve` (bản cũ giữ trên máy chủ, so sha + PID) · **kiểm sau cài** trên thứ đang phục vụ.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Lần đầu dựng bộ cài 1b bằng phép thay chữ trong heredoc — ký tự thoát hỏng (bẫy đã ghi nhớ) ⇒ viết thẳng tệp; không ảnh hưởng máy chủ.
- V11310 ghi «C3 (a) · C6 (a) gộp đợt cài gpt_analyzer.py của Q11» nhưng đợt 1a (V11311) không mang hai mục này — nay C6 (a) đi cùng 1b; C3 (a) còn treo (mục 1).

## 8. Gỡ về

- Đợt 1b: `python docs/phien_20261206/q10_q11/q11_dot1/cai_q11_dot1b.py --go-ve` (trả main.py + gpt_analyzer.py bản đợt 1a, khởi động lại, so sha/PID). Đợt 1a gỡ riêng
  bằng `cai_q11_dot1.py --go-ve` (sau khi gỡ 1b).

## 9. Theo dõi tiếp

- **FU-535 chạy tự nhiên (08/12):** đợt 1b — `kiem_tu_nhien_q11_dot1b.py 2026-12-08 --tu "2026-12-08 00:00:00"` sau bundle MN sáng (và sau MT · MB); đợt 1a —
  `kiem_tu_nhien_q11_dot1.py 2026-12-08 MN` sau 05:15, `… MT MB` sau ~17:42. Báo riêng «đã cài» / «đã chạy tự nhiên».
- **FU-535 còn lại:** đợt 2 mục 9 · 15 (`scheduler.py`, sau Q3 chạy tự nhiên đủ 3 miền) · mục 6 ngày 09/12.
- **FU-531 (Q12):** C3 (a) + bản rút lại «vân tay phủ trọn payload»; C1 · C2 · C7; A/D chờ anh trả lời phiếu quyết.
- **FU-530 (Q3):** MN · MT 08/12 ~05:05 (hẹn giờ nền) · MB ~17:35.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q11 «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 (g) |
| `CODE_DID` | máy chủ `main.py` 245d0219cacf240e · `gpt_analyzer.py` cd6cd51e9d393f52 (PID 2990981); phát lại: 5 thẻ giống 14/14 | `evidence/thu_dot1b_out.txt` · `cai_q11_dot1b_cai_out.txt` |
| `DOC_SAID` | bản đồ 4.29 «ngày ghi đè vết tả hạng 1 cũ» = mã cũ (tái hiện 3/3 ngày) ⇒ đã sửa; V11310 «C3 (a) · C6 (a) gộp đợt cài Q11» ≠ đợt 1a ⇒ C6 (a) ở 1b, C3 (a) còn treo | `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi FU-535 (Q11) — đợt 1b (mục 5 vết bundle FU-429 · nguồn giải · hệ số làn + Q12 C6 (a)) ĐÃ CÀI 07/12 21:50, chưa chạy tự nhiên (bundle
MN sáng 08/12); FU-429 (vết ngày ghi đè) chờ chạy tự nhiên để đóng; Q12 C3 (a) còn treo; QD-099 thêm K5; không có mã đi trước tài liệu.
