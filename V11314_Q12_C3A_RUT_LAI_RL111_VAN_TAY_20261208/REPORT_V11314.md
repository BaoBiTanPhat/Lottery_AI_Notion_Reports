# V11314 — Q12 C3 (a) phần tài liệu: rút lại RL-111 «vân tay phủ trọn payload» tại chỗ gốc · FU-537 điểm mù cổng rút lại (08/12/2026)

> Phiên: 08/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (tài liệu + sổ + chữ mô tả của bộ kiểm trên máy dev) — **không cài gì
> lên máy chủ**. Chú thích trong mã `gpt_analyzer.py` (chỗ gốc thứ 6) sửa ở đợt cài tối 08/12 cùng Q11 đợt 2, phiếu cài riêng.
> Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI, Q12).

## 1. Tóm tắt

- **RL-111 (PRJ-RETRACTION-001):** câu «vân tay phủ trọn payload gửi đi» (FU-519 · QD-094, 03–04/12) **nói quá**. Đúng (mã `gpt_analyzer.py` cd6cd51e9d393f52 = máy chủ): băm
  trace `runtime_prompt_sha256` = sha256(system + «<<<USER>>>» + thân prompt) — phủ gói ngữ cảnh + bộ luật nối sau (đúng phần FU-519 sửa) nhưng **không phủ câu
  đuôi «chỉ JSON» do tầng gọi hãng nối thêm** (Anthropic · Gemini nối vào system; OpenRouter nối vào user) và **không phủ tham số gọi hãng**.
- **Quyết định đã dựa vào câu này — GIỮ:** QD-094 / đóng FU-519 dựa trên «0 dấu ô nhiễm cho cả payload»; câu đuôi không mang dấu ô nhiễm nào ⇒ kết luận nội dung
  vẫn đúng. Phần nói quá chỉ là ĐỘ PHỦ của băm (băm trace không chứng minh được từng byte gửi đi).
- **Rút lại tại 5 chỗ gốc** (ghi chú «RÚT LẠI — RL-111» ngay dưới câu/bảng gốc): khối FU-519 trong sổ theo dõi · RUNBOOK_FU519_TOI (bảng tệp + đoạn sau cài) ·
  REPORT_V11266 bảng mục 5 (kho riêng + **kho công khai**) · trường `dinh_chinh_20261208_rl111` của QD-094 (theo tiền lệ RL-095) · chữ mô tả K4 của bộ kiểm
  `kiem_qd094.py` (phép kiểm giữ nguyên — QD094_DAT · thử chặn DAT sau sửa). Sổ rút lại 111 mục.
- **Phát hiện mới — FU-537:** cổng `_v11085` THA dòng gốc trong REPORT_V11266 công khai vì cụm «không phải» (trong ngoặc trích, dòng 57) nằm trong ±6 dòng: từ khoá
  rút lại so không phân biệt hoa thường và không loại phần trong ngoặc. Ghi nhận, **không tự sửa cổng** — trình anh.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q12 (nguyên văn — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 178): «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.»

Không có lời mới của owner trong phiên sáng 08/12.

## 3. Đào bới / phát hiện

- **Phép đo tĩnh** (`fu525/rut_lai_rl111.py`, AST trên mã đang phục vụ): công thức băm trace đúng 2 dòng (băm lần đầu + băm lại sau gói/bộ luật) ·
  `_invoke_model_api` 5 lời gọi `_call_*`, cả 5 đưa NGUYÊN system + user (không nối gì giữa điểm băm và lời gọi) · câu đuôi: `_call_anthropic` 3 chỗ + `_call_gemini`
  1 chỗ nối vào system «QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.»; `_call_openrouter` 1 chỗ nối vào user «QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.».
- **Phép đo dữ liệu:** 21 dump payload (05–07/12, đã khớp băm trace): băm lại = trace · câu đuôi xuất hiện 0 lần trong chuỗi đã băm ⇒ chuỗi đã băm ≠ chuỗi gửi đi.
- **5 dấu ô nhiễm** của cổng V2 trong câu đuôi: 0 ⇒ «contam_hits = 0» vẫn đúng cho payload gửi đi.
- **Chỗ gốc:** 6 chỗ đang lưu hành (chú thích mã · kiem_code QD-094 · khối FU-519 · RUNBOOK ×2 · REPORT_V11266 ×2 kho) + 4 bản sinh giữ làm lịch sử (`sua_fu519.py` ·
  `ghi_qd094_sau_cai.py` · `ghi_tai_lieu_fu519.py` · `khoi/phep_thay.txt`). Các bản phân tích V11294 → V11313 nhắc câu này đều trong ngoặc trích (đang nói về lỗi).
- **Điểm mù cổng `_v11085`** (thử chặn RM-15): bản HEAD REPORT_V11266 công khai KHÔNG bị chặn dù câu gốc nằm ngoài ngoặc — dòng 57 «số GIẢ ĐỊNH, không phải gợi ý»
  (cách 6 dòng) chứa cụm khớp từ khoá «KHÔNG PHẢI» khi so không phân biệt hoa thường. Bỏ dòng đó ⇒ cổng bắt đúng 1 chỗ. Câu thử khẳng định 3/3 bị bắt.

## 4. Hướng xử lý và vì sao chọn

- Rút lại **đúng chỗ đã công bố** (không sửa câu gốc — giữ lịch sử, thêm ghi chú ngay dưới) + trường đính chính trong sổ quyết định (tiền lệ RL-095), sửa CHỮ mô
  tả của bộ kiểm vì nó in câu sai ở mọi lần chạy (phép kiểm không đổi).
- Chú thích trong mã là chỗ gốc thứ 6 nhưng nằm trên máy chủ ⇒ sửa ở đợt cài có phiếu (tối 08/12, gộp với Q11 đợt 2 — một lần khởi động lại), không cài riêng.
- Điểm mù cổng: siết cổng có thể làm báo cáo cũ đang đạt bị chặn khi chạm tới ⇒ trình anh (FU-537), kèm phương án và phép đếm trước khi bật.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| `docs/SO_RUT_LAI.json` | 110 mục | 111 mục (RL-111, đủ 4 phần) | V11314 | `thu_chan_rl111_out.txt` THU_CHAN_RL111=DAT |
| khối FU-519 · RUNBOOK ×2 · REPORT_V11266 (riêng + công khai) | câu «phủ trọn» không nhãn | + ghi chú RÚT LẠI — RL-111 ngay dưới | V11314 | `_v11085` trên bản đã chèn SẠCH |
| QD-094 (sổ quyết định) | kiem_code «vân tay phủ trọn payload» | giữ nguyên văn + `dinh_chinh_20261208_rl111` | V11314 | `_v10920` |
| `kiem_qd094.py` chữ mô tả K4 | «vân tay phủ trọn payload» · «vân tay trọn gói» | «vân tay system + thân (RL-111 …)» | V11314 | `kiem_qd094_sau_rl111_out.txt` QD094_DAT · THU_CHAN_QD094=DAT |
| FU-537 | — | mở: điểm mù cổng rút lại, chờ anh | V11314 | khối FU-537 |
| chú thích `gpt_analyzer.py` | «VÂN TAY PHỦ TRỌN PAYLOAD gửi đi» | **chưa sửa** — đợt cài tối 08/12 | — | phiếu cài đợt tối |

## 6. Cổng kiểm

- Thử chặn RL-111 (RM-15): câu khẳng định 3 biến thể bị chặn 3/3 · câu trích / kèm nhãn / câu đúng sạch 3/3 · REPORT_V11266 HEAD bỏ dòng từ khoá ⇒ bị chặn 1 · bản đã
  chèn sạch · 10/10 tệp kho công khai nhắc cụm này sạch.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.
- Phiếu cài: **không áp dụng** — bản này không cài gì.

## 7. Vướng vấp

- Thử chặn bản đầu đặt tiêu chí «bản HEAD REPORT_V11266 phải bị chặn» ⇒ TRƯỢT vì điểm mù cổng (mục 3) — đổi tiêu chí thành «HEAD bỏ dòng mang từ khoá phải bị
  chặn» và ghi điểm mù thành FU-537, không nới sổ cổng.

## 8. Gỡ về

- Không cài gì trên máy chủ. RL-111: bỏ mục RL-111 khỏi `docs/SO_RUT_LAI.json` + xoá 5 ghi chú «RÚT LẠI — RL-111» + trường `dinh_chinh_20261208_rl111` của QD-094 +
  trả 2 câu chữ mô tả trong `kiem_qd094.py` (git revert commit này; kho công khai revert riêng).

## 9. Theo dõi tiếp

- **FU-531 (Q12):** C3 (a) chú thích mã — đợt cài tối 08/12 (cùng Q11 đợt 2, sau khi Q3 chạy tự nhiên MB ~17:35); C1 · C2 còn làm; A/D chờ phiếu quyết.
- **FU-537:** anh chọn (a) giữ cổng như nay · (b) siết: từ khoá rút lại chỉ tính NGOÀI ngoặc trích, từ khoá viết hoa so đúng hoa — chạy đếm trên toàn kho công khai trước
  khi bật + thử chặn RM-15.
- **FU-536 (Q2, hạn hôm nay)** · **FU-530 / FU-535** chạy tự nhiên MT · MB chiều 08/12 · **FU-524 (Q7)** sau đồng bộ DB.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q12 «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | băm trace = system + thân; câu đuôi nối ở tầng gọi hãng (5 chỗ); 21 dump khớp băm, 0 câu đuôi trong chuỗi đã băm | `evidence/rut_lai_rl111_do_out.txt` |
| `DOC_SAID` | «vân tay phủ trọn payload» (QD-094 · FU-519 · RUNBOOK · REPORT_V11266) ≠ `CODE_DID` ⇒ RL-111 tại chỗ gốc | `docs/SO_RUT_LAI.json` RL-111 |

TanPhatAI cần làm: ghi RL-111 — «vân tay phủ trọn payload» (FU-519 · QD-094) nói quá: băm trace không phủ câu đuôi «chỉ JSON» theo hãng và tham số gọi; QD-094 /
FU-519 giữ (0 dấu ô nhiễm vẫn đúng); chú thích mã sửa ở đợt cài tối 08/12; mở FU-537 (điểm mù cổng `_v11085` — chờ anh chọn); không có mã đi trước tài liệu.
