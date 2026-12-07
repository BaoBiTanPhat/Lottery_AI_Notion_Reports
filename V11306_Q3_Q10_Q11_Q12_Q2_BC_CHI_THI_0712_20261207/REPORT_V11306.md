# V11306 — Chỉ thị 07/12 đợt 2: Q3 sẵn sàng cài tối · Q10 ảnh · Q11 tách nhóm · Q12 bản 3 · Q2 đăng ký + kiểm chuẩn · B/C audit đợt 1 (07/12/2026)

> Phiên: 07/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): toàn bộ **REPORT_PROVEN / chuẩn bị** — KHÔNG cài gì ở bản này (Q3 cài tối sau 18:45,
> báo ở bản sau); không đổi số, không đổi prompt, không gọi API AI. Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

| việc | đã làm | bằng chứng · phạm vi | tác động · gỡ về | anh cần quyết |
|---|---|---|---|---|
| **Q3 · FU-530** | thử lại 2 phép trên mã 07/12 (GIỐNG HỆT 06/12: K1b 0/180 đổi theo khoá băm, mã đang chạy 99/180; biên ĐẠT) · bộ cài `q3/cai_fu530.py` (tự từ chối ngoài 18:45–23:59, khi ngày D chưa đủ smart-* 3 miền / bundle / lượt đánh giá 18:45, hoặc diff khác đúng 2 dòng K1b) · kiểm trước 12:17 ĐẠT (máy chủ `9dbf20941b62bb94` = gốc bản sửa) · phép chạy tự nhiên `q3/kiem_tu_nhien_fu530.py` (thử chặn: dòng thật mã cũ lệch K1b 71/98 dòng có vùng giao ≥ 2) | `q3/thu_xac_dinh_k1b_out.txt` · `cai_fu530_kiem_truoc_out.txt` · phiếu `q3/phieu_cai.md` | **cài TỐI 07/12 sau 18:45** — đổi phiếu smart-ml/smart-ensemble (2/10 phiếu FINAL) từ lượt 05:00 08/12; không chạm FINAL đã khoá; gỡ về `cai_fu530.py --go-ve` | — (đã duyệt QD-099) |
| **Q10 · FU-529** | ảnh một trang 4 lựa chọn bằng ví dụ thật 05/12: số thêm · cách dò · chi phí nếu chơi cả hai (A: tiền 3 càng ×2 · B: tiền xiên 2 ×2 + xiên 3 bộ 2 ngày qua cổng · C: không thêm vé) · đổi bundle · cần gì | `evidence/q10_anh.png` — hệ không có bảng giá 3 càng/xiên ⇒ chi phí ghi theo số vé | **giữ hiện trạng** (QD-099 (f)) | chọn A / B / C / giữ |
| **Q11 · FU-535** | tách 15 mục: **nhóm A 8 mục** chỉ vết/nhật ký/nhãn (1 · 5 · 6 · 7 · 8 · 9 · 14 · 15) — làm theo gate, đợt 1 08/12 (gpt_analyzer · combo_super · main), đợt 2 SAU khi Q3 chạy tự nhiên (mục 9 · 15 sửa cùng tệp scheduler.py), mục 6 09/12 · nhóm B (2 · 4 có thể đổi tính toán) · C (3 quyền) · D (10 · 12 · 13 giao diện) TRÌNH RIÊNG | `evidence/Q11_TACH_NHOM_0712.md` | mỗi đợt: phiếu cài 6 mục · phép trước–sau «giống từng byte» · gỡ về chép tệp cũ | mục 2 · 3 · 4 · 10 · 12 · 13 |
| **Q12 · FU-531** | bản 3: prompt THẬT 3 miền (dump khớp băm trace 9/9) — dòng «trước» của cả 21 mục còn nguyên văn ở cả 3 miền · câu nối theo hãng (claude/gemini +86 ký tự cuối system · gpt-oss +72 cuối user, ngoài điểm băm) · phân loại: A1–A14 + D1–D7 **TRÌNH TRƯỚC KHI CÀI** (đổi chữ AI đọc) · C1 · C2 · C5 · C7 làm được · phản biện độc lập lần 2 (tác tử con — đang chạy, kết quả ở bản tối) | `evidence/Q12_BAN3.md` · `evidence/q12_ban3_kiem_out.txt` | chưa sửa prompt | từng mục A/D; xung đột D5 · D1 · A5 · D6; xác nhận lại A11 (đã có QD-094) |
| **Q2 · FU-536** | kế hoạch bản 2: chạy trên **máy dev**, môi trường uv tách biệt đúng phiên bản máy chủ (tài nguyên máy chủ hẹp — số đo ở kho riêng) · **đăng ký trước** `TN-20261208-Q2-MB-MT-CUNG-NGAY` (owner_duyet QD-099; n cần 590 ngày — chỉ để cổng tính, không chấm trúng) · script `q2/q2_hoc_lai_ban_sao.py` · **ca kiểm chuẩn** (model đang phục vụ phát lại MB 06/12 rerun_post_mt): **DAT** | `q2/KE_HOACH_Q2_BAN2.md` (kho riêng) · `evidence/q2_kiem_chuan_out.txt` | không ghi production, không cutover | — (chạy G/S ngày 08/12 theo sổ) |
| **B/C · FU-533** | audit ML đợt 1 (tác tử con chỉ đọc + agent tự kiểm lại): **2 số LSTM MB ≈ đuôi ĐB MT cùng ngày** (từ 04/2026: ≥1 số 99,2% · cả 2 số 92,0% ngày; ngẫu nhiên 4,8% · 0,04%) do phép cộng +0,05 trên xác suất gần phẳng (`lstm_predict.py:188-197`, từ 19/03/2026; MT đã bỏ ở V10766, MB chưa) · kiểm định LSTM không sạch (cùng 20% chọn epoch + báo AUC) · mã ML máy chủ = kho 8/8 | `evidence/TOM_TAT_BC_CHO_OWNER.md` · `evidence/AUDIT_LSTM_ML.md` | chưa sửa | C1 (bỏ +0,05 ở MB) · C2 · C3 · B — tách riêng |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm hai bài TanPhatAI (nguyên văn: báo cáo V11305 `evidence/BAI_TANPHATAI_0712_NGUYEN_VAN.md`) | YÊU_CẦU · XÁC_NHẬN |

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
rollback … chỉ áp dụng cho lượt mới … kiểm tự nhiên từng miền» · Q10 «trình ảnh ngắn và ví dụ từng phương án: số được thêm, cách dò, thay đổi bundle và chi phí nếu
chơi cả hai» · Q11 «tách từng loại» · Q12 «mỗi mục ghi trước → sau … phản biện độc lập; kiểm prompt thực tế, cả phần nối thêm theo hãng» · Q2 «bản sao cách ly …
cùng điều kiện và seed … chống rò … báo cả kết quả bất lợi, giới hạn và tài nguyên» · B/C «tiếp tục audit LSTM, phần dữ liệu học/kiểm định, lineage, tác động từng lớp».

## 3. Đào bới / phát hiện

- **Q3:** chạy lại `thu_xac_dinh.py K1b` + `thu_bien.py` trên `web/backend` 07/12 (đã đổi FU-528/FU-532b…, scheduler.py không đổi) — so từng dòng với kết quả 06/12: GIỐNG.
  Đọc DB máy chủ: phiếu smart-* lưu ở lượt sáng (MN · MT · MB 05:00) và lượt `rerun_post_mt` (MB) — điều kiện «ngày D đủ» đặt theo đó. Chạy bù lúc khởi động chỉ
  xét job lấy kết quả ⇒ khởi động lại tối không chạy smart-* cho ngày đã chốt (kiểm thêm bằng «0 dòng predictions mới cho ngày D» sau cài).
  Đo thêm (ảnh chụp 05–06/12): bảng đánh giá model ngày D mang created_at **20:20:00** ở cả 3 miền — job chấm lúc 20:20 GHI LẠI sau lượt 18:45 ⇒ bộ cài
  thêm khung tự từ chối 19:58–20:30 (không khởi động lại giữa lượt chấm 20:00 / 20:20).
- **Q10:** hồ sơ V11289 (`choi/hai_lua_chon.md`, đã kiểm đối nghịch) — thiếu đúng «chi phí nếu chơi cả hai»; hệ không có bảng giá 3 càng / xiên (chỉ giá lô 2 số).
- **Q11:** vị trí mã 8 mục nhóm A đọc từ bản đồ đầu-cuối (`ban_do/ban_do.json`) — phải đối chiếu lại dòng khi sửa (RM-10).
- **Q12:** dump 3 lượt (MT · MB 06/12 · MN 07/12) khớp băm trace; lượt dump MT/MB GHI ĐÈ `ket_qua.json` của lượt MN 06/12 ⇒ gộp lại (`fu525/gop_ket_qua_0612.py`),
  ghép lại payload 3 miền 06/12 vẫn khớp băm. Tìm 9 chỗ nối «QUAN TRỌNG: Trả về … JSON» trong mã; 3 model chính thức đi `_call_anthropic` · `_call_gemini` ·
  `_call_openrouter`.
- **Q2:** tài nguyên máy chủ (đo 07/12, số cụ thể ở kho riêng) không dư cho học lại song song dịch vụ ⇒ không học lại trên máy chủ; phiên bản thư viện máy chủ (Python 3.10.12 · numpy 2.2.6 · pandas 2.3.3 · sklearn 1.7.2
  · xgboost 3.2.0 · lightgbm 4.6.0, không có optuna ⇒ tham số mặc định) dựng lại được bằng uv trên máy dev (Python 3.10.20); `MODEL_DIR` và đường DB tính theo vị trí mã
  ⇒ chép cây mã = cách ly. Model đang phục vụ học lại 06/12 02:00 ⇒ ngày 06/12 là ca kiểm chuẩn.
- **B/C:** audit 9 script (`bc_lstm/a0…a8`); agent kiểm lại: đoạn mã · số tổng a1 · mốc V10766 · sha 8 tệp ML máy chủ = kho.

## 4. Hướng xử lý và vì sao chọn

- Q3 cài TỐI (đổi số ⇒ sau 18:45, cả ngày D chạy mã cũ, ngày D+1 chạy mã mới trọn vẹn); bộ cài tự từ chối khi vượt phạm vi K1b (QD-099 (d) «phát hiện thay đổi vượt
  phạm vi K1b đã trình, dừng và báo»).
- Q11 tách đợt để không trộn với Q3 cùng tệp (phép «diff đúng 2 dòng K1b» phải sạch; lượt tự nhiên 08/12 phải quy được cho đúng một thay đổi).
- Q12: mọi sửa chữ prompt đều có thể đổi câu trả lời AI ⇒ chỉ thị bắt trình trước khi cài; chỉ mục không chạm chữ prompt làm được ngay.
- Q2 chạy máy dev: không tranh tài nguyên với dịch vụ; ca kiểm chuẩn chứng minh bộ phát lại trung thực TRƯỚC khi tin số G/S.

## 5. Đã làm gì

- `docs/phien_20261206/q3/`: `cai_fu530.py` · `kiem_tu_nhien_fu530.py` · `phieu_cai.md` (cập nhật K1b/QD-099) · chạy lại `thu_xac_dinh_k1b_out.*` · `thu_bien_out.txt`.
- `docs/phien_20261206/q10_q11/`: `q10_anh.html` + `q10_anh.png` · `Q11_TACH_NHOM_0712.md`.
- `docs/phien_20261206/fu525/`: `q12_ban3_kiem.py` + out · `Q12_BAN3.md` · dump MT/MB 06/12 + MN 07/12 (payload ghép) · `gop_ket_qua_0612.py` · (phản biện độc lập lần 2: tác tử con đang chạy).
- `docs/phien_20261206/q2/`: `KE_HOACH_Q2_BAN2.md` · `dang_ky_q2.py` (sổ `docs/DANG_KY_THU_NGHIEM.json` +1 mục) · `q2_hoc_lai_ban_sao.py` · `q2_kiem_chuan_out.txt`.
- `docs/phien_20261206/bc_lstm/`: audit (tác tử con) + `so_sha_ma_ml_0712_out.txt` + `TOM_TAT_BC_CHO_OWNER.md`.

## 6. Cổng kiểm

Q3_XAC_DINH=DAT · Q3_THU_BIEN=DAT · KIEM_TRUOC_FU530=DAT · THU_CHAN_TU_NHIEN_FU530=DAT · DUMP_KHOP_BAM=DAT ×2 · GHEP_PAYLOAD=DAT · Q12_BAN3_KIEM=DAT · Q2_KIEM_CHUAN=DAT ·
THU_CHAN_V11208=DAT (sổ thử nghiệm) · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Lượt dump MT/MB 06/12 ghi đè `ket_qua.json` của lượt MN cùng ngày (công cụ ghi một tệp mỗi ngày) ⇒ gộp lại từ git, ghép payload kiểm lại băm; lần sau dump theo miền
  phải gộp, không ghi đè.

## 8. Gỡ về

Không cài gì ở bản này. Sổ thử nghiệm: xoá mục `TN-20261208-Q2-MB-MT-CUNG-NGAY` (chưa chạy G/S). Các tệp mới: `git revert`.

## 9. Theo dõi tiếp

- **Tối 07/12:** 18:45 lượt đánh giá model ⇒ 18:55 kiểm sống FU-532 (b) + FU-528 ⇒ Q7 tối (MT · MB) ⇒ **cài Q3** (`cai_fu530.py --cai`) ⇒ bản sau.
- **08/12:** 05:05 Q3 chạy tự nhiên MN · MT (`kiem_tu_nhien_fu530.py 2026-12-08 MN MT`) · ~17:35 MB · Q7 sáng (FU-524) · Q2 G/S (FU-536) · Q11 đợt 1 (FU-535).
- Chờ anh: Q10 (FU-529) · Q11 nhóm B/C/D · Q12 từng mục (FU-531) · B/C (FU-533) · FU-500 · Q2 G/S chạy 08/12 sau khi đồng bộ DB mới.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị (QD-099) | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | prompt thật 3 miền (băm khớp trace) còn đủ 21 mục cần sửa · LSTM MB cộng +0,05 đuôi ĐB MT (mã máy chủ = kho) · smart-* theo thứ tự băm (mã đang chạy) | `evidence/q12_ban3_kiem_out.txt` · `evidence/AUDIT_LSTM_ML.md` · `q3/thu_xac_dinh_k1b_out.txt` |
| `DOC_SAID` | chú thích `lstm_predict.py:180` «T=1,5 làm nhọn» ≠ mã (làm phẳng) ⇒ **lệch DOC↔CODE** (ghi ở B/C, chưa sửa — C2) · chú thích `gpt_analyzer.py` «vân tay phủ trọn payload» ≠ mã (không phủ câu nối theo hãng — C3) | `evidence/AUDIT_LSTM_ML.md` · `evidence/Q12_BAN3.md` |

**Phản biện độc lập Q12 lần 2 (tóm tắt):** tác tử con chỉ đọc (không được xem phân loại ở `Q12_BAN3.md` mục 2) **đang chạy** lúc ghi bản này — kết quả `PHAN_BIEN_DOC_LAP_BAN3.md` + đối chiếu với phân loại của agent ghi ở bản tối (cùng kiểm sống 18:55 + cài Q3).

TanPhatAI cần làm: ghi Q3 (FU-530) sẵn sàng cài tối 07/12 sau 18:45 theo QD-099 (đã cài / chạy tự nhiên sẽ báo riêng ở bản sau) · Q10 (FU-529) ảnh 4 lựa chọn — chờ anh chọn,
đang giữ hiện trạng · Q11 tách nhóm (FU-535 nhóm A làm theo gate 08/12–09/12; nhóm B/C/D chờ anh) · Q12 bản 3 (FU-531) — mọi mục sửa chữ prompt chờ anh duyệt
từng mục · Q2 đăng ký TN-20261208 (QD-099) + ca kiểm chuẩn DAT, chạy G/S 08/12 (FU-536) · B/C (FU-533): LSTM MB ≈ chép đuôi ĐB MT — C1/C2/C3/B chờ anh.
