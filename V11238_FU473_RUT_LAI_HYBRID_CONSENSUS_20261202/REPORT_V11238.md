# V11238 — FU-473: rút lại tại chỗ gốc RL-077 · RL-078 (HYBRID / CONSENSUS tháng 5 · V10804 «29/68») + gắn nốt RL-069 — chỉ tài liệu (02/12/2026)

> Phiên: 02/12/2026 ~13:35 → ~14:05 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS**

## 1. Tóm tắt

Các tuyên bố hiệu quả của tầng CONSENSUS / HYBRID tháng 5/2026 («57,1%», «V70 hit MT 4/4», bảng tổng hợp V74 → V98) và câu «29/68 = 43%» (V10804) đều đo trên
bản chạy lại sau giờ xổ, bản tính bù, hoặc bảng bị ghi lại sau giờ xổ — không chơi được. Bản này gắn ghi chú rút lại tại chỗ gốc: 48 ghi chú ở 35 tệp
công khai (0 dòng xoá) và các mục tương ứng ở kho riêng. Đo sạch về sau (V11214): ngoài mẫu −2,4tr, z −0,01 — không có lợi thế. Họ lợi thế lane tháng 6–11
tách sang FU-508 vì cần đối chiếu từng cửa sổ.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Agent dò chỗ công bố đếm ~84 chỗ trích nguyên văn ba câu chính, ~320 chỗ cùng họ (phần lớn bảng evidence tháng 5), ~68 chỗ lợi thế lane tháng 6–11.
2. Căn cứ đã có sẵn ở kiểm độc lập V11214 (góc 2 + góc 4); bộ chèn `assert` các câu trích còn nguyên trước khi ghi.
3. RL-069 (nhãn V82, V11221) chỉ gắn ở SSOT kho riêng — bản công khai V82 · V84 · V91 · V92 chưa có; cổng `_v11085` bắt được khi tệp V82 bị sửa.
4. Ba tệp evidence bảng dài (V82 safety_gate_matrix · V91 / V92 method_accuracy_action_map) không gắn được ghi chú trong tầm 6 dòng của cổng.

## 4. Hướng xử lý và vì sao chọn

- Rút theo họ: ghi chú ĐẦU TỆP ở từng báo cáo của họ (người mở tệp thấy ngay) + ghi chú TẠI CHỖ ở câu tiêu đề mang dấu hiệu — thay vì ~400 ghi chú từng dòng
  bảng (dễ sai, làm rối bảng).
- Họ lane tháng 6–11 KHÔNG rút vội — mỗi số thuộc một cửa sổ khác, phải đo đối chiếu trước (bài học V11217: rút vội sai 22 → 37 → 21 chỗ).

## 5. Đã làm gì (CODE_DID)

| | |
|---|---|
| kho công khai | 35 tệp · 48 ghi chú · 0 dòng xoá |
| kho riêng | CHANGELOG ×11 · SSOT ×2 · FOLLOW_UP ×7 · roadmap lưu trữ ×2 |
| sổ rút lại | +RL-077 · RL-078 |
| FOLLOW_UP | FU-473 `CLOSED_PASS` · FU-508 mở (hạn 09/12) |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| câu trích căn cứ còn nguyên tại nguồn (`assert`) | ĐẠT |
| neo đúng 1 dòng · chỉ chèn | ĐẠT |
| `_v11085` (sổ mới) trên từng tệp công khai sau chèn | SẠCH (3 lần chặn khi dựng — đã xử bằng vị trí / ghi chú, không sửa cổng) |
| `_v11088` cửa sổ chọn trên 35 tệp | SẠCH (PRJ-SELECTION-WINDOW — sau khi thêm 4 ghi chú) |

## 7. Vướng vấp

Cổng chặn ba lần trong lúc dựng: (1) V82 READ_THIS_FIRST mang nhãn RL-069 chưa gắn ở bản công khai ⇒ gắn nốt RL-069; (2) bảng V82 safety_gate_matrix dài —
ghi chú trên bảng vẫn cách 7 dòng ⇒ không sửa tệp đó; (3) bảng V91 / V92 method_accuracy_action_map dài ⇒ ghi chú ở V91_REPORT / V92_REPORT thay vì evidence. Thêm: cổng `_v11088` (PRJ-SELECTION-WINDOW) bắt 5 câu cũ chỉ trích một cửa sổ ở V69_V70_REPORT · V75_PROPOSAL (tệp bị sửa thì cổng quét lại cả tệp) ⇒ 4 ghi chú RÚT LẠI — RL-077 trong vùng −6/+45 dòng; lượt chạy thứ hai chèn TRÙNG một ghi chú ở SSOT (bộ chèn chỉ dò ±40 dòng quanh neo, ghi chú nằm cách 50 dòng) — đã gỡ bản thừa và soát cả hai kho.

## 8. Gỡ về

`git revert` commit V11238 ở hai kho.

## 9. Theo dõi tiếp

FU-508 (lợi thế lane tháng 6–11, hạn 09/12) · FU-482 (17 đề xuất, hạn 06/12).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | scheduler: CONSENSUS 23:45 / HYBRID 23:48 cho cả hôm nay, V77 chạy lại 19:00; 0 dòng lane trước xổ | V11214 evidence (kho này) |
| `DOC_SAID` | báo cáo tháng 5 ghi «57,1%» / «4/4» như hiệu quả chơi được | kho công khai (đã gắn ghi chú) |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ.

TanPhatAI cần làm: đồng bộ RL-077 · RL-078 (và RL-069 bản công khai) vào sổ của TanPhatAI; FU-473 đóng; theo dõi FU-508 hạn 09/12.
