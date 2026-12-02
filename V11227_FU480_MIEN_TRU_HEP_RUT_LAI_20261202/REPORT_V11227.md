# V11227 — FU-480 (a) · phần 6/6 của gói công cụ QD-086 C8: miễn trừ hẹp trong sổ cổng cửa sổ chọn + gắn nốt 5 ghi chú rút lại (RL-058 · RL-063) vào 3 báo cáo công khai cũ (02/12/2026)

> Phiên: 02/12/2026 ~11:45 → ~12:00 ICT · Agent: Claude Code (Opus 5.5) · Không đổi số, không đụng máy chủ · Tầng (RM-12): **CODE_PUSHED**

## 1. Tóm tắt

Ngày 29/11 (V11217) agent chèn 22 ghi chú rút lại vào báo cáo công khai cũ, nhưng 5 ghi chú / 3 tệp bị cổng «cửa sổ chọn» chặn: cổng quét CẢ tệp bị sửa
và bắt chính câu cũ đã bị rút (V10803 · RL-058) cùng các câu đếm chỗ mã nối dây (V11009). Hai luật đá nhau — luật rút lại bắt ghi chú tại chỗ gốc, cổng
lại chặn việc ghi đó. Owner duyệt phương án (a) trong QD-086 C8: thêm miễn trừ HẸP vào sổ cổng, kèm thử chặn RM-15. Bản này làm đúng như vậy: sổ cũ chặn
6 chỗ ở 3 tệp, sổ mới 0; câu vi phạm giả vẫn bị chặn; 5 ghi chú đã gắn (kho công khai `256275a`). Gói C8 xong đủ 6/6.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02 | QD-086 C8 — «… FU-480 (a) miễn trừ hẹp cho ghi chú rút lại, kèm thử chặn RM-15» (ghi trong sổ quyết định) | XÁC_NHẬN |
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Chạy khô `_v11217_rut_lai.py --cong-khai` dừng ngay: câu neo của RL-054 gặp 2 dòng ở tệp V11200 — ghi chú CÔNG KHAI đã chèn 29/11 trích lại đúng câu
   đó, mà phép loại dòng ghi chú chỉ nhận dấu của bản kho riêng. Sửa phép loại ⇒ chạy khô ra đúng 5 chỗ còn thiếu / 3 tệp, 22 chỗ đã có.
2. Cổng cửa sổ chọn trên 3 tệp (trước khi chèn) bắt 5 chỗ ở V11009 — đều là câu đếm chỗ mã nối dây («`mined_rules` vào ML = 0, vào prompt = 31»), không
   phải tuyên bố hiệu quả ⇒ báo động giả; và câu cũ RL-058 ở V10803 (vi phạm thật, đã bị rút ⇒ đúng luật khi đứng cạnh ghi chú rút lại).
3. Miễn trừ của cổng áp theo VÙNG quanh câu bị bắt (6 dòng lùi / 45 dòng tới) ⇒ từ khoá chỉ có tác dụng khi nằm gần câu bị bắt.

## 4. Hướng xử lý và vì sao chọn

Đúng phương án owner duyệt — miễn trừ hẹp bằng ba từ khoá, không đụng mã cổng, không bỏ qua cổng: «RÚT LẠI — RL-» (câu cũ đứng cạnh ghi chú rút lại của
nó) · «vào ML =» · «vào prompt =» (câu đếm chỗ mã nối dây). Lý do ghi ngay trong sổ (`_vi_sao_mien_tru_rut_lai`). Thử chặn phải chứng minh cả hai chiều VÀ
độ hẹp: từ khoá đặt xa ngoài vùng không mở cửa cho câu vi phạm.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `docs/SO_CUA_SO_CHON.json` (`_v11227_so_cua_so_chon.py`) | + 3 từ khoá miễn trừ + lý do (diff +7 / −3, giữ định dạng) |
| `web/backend/_v11217_rut_lai.py` | phép đếm câu neo khi chạy lại nhận cả ghi chú dạng công khai |
| kho công khai `256275a` | + RL-058 (NOTION_SYNC_PAYLOAD_V10803) · + RL-063 × 3 (REPORT_V11009_PL19b) · + RL-063 (CONVERSATION_CONTEXT_V11009) — chỉ CHÈN |
| `docs/OWNER_DECISION_LEDGER.json` | QD-086 += 1 phép máy (sổ cổng có «RÚT LẠI — RL-») |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `thu_chan_so_cua_so.py` N1 | 3 tệp thật đã chèn: sổ CŨ chặn 6 chỗ · sổ MỚI 0 |
| N2 | câu vi phạm giả, không ghi chú ⇒ sổ mới VẪN chặn |
| N3 | câu giả + ghi chú rút lại ngay dưới ⇒ sổ mới cho qua · sổ cũ chặn |
| N4 · N5 | ghi chú rút lại / «vào ML =» đặt xa 60 dòng ⇒ sổ mới VẪN chặn |
| N6 | bộ thử sẵn của cổng T1–T9 với sổ mới ĐẠT |
| cổng rút lại `_v11085` trên từng bản đã chèn | SẠCH |
| hook commit kho công khai | 11/11 cổng con qua |
| phép máy mới trong sổ quyết định | thử hai chiều: sổ mới có · sổ cũ không |

## 7. Vướng vấp

Công cụ chèn của V11217 không chạy lại được ở chế độ công khai (đếm câu neo 2 lần) — chỉ lộ ra khi chạy lại lần đầu sau 29/11; sửa phép loại dòng ghi chú.

## 8. Gỡ về

Chép bản trước-cài `.pre_v11227` của `SO_CUA_SO_CHON.json` · `_v11217_rut_lai.py` · `OWNER_DECISION_LEDGER.json` về chỗ cũ; kho công khai: hoàn lại commit
`256275a`.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-482: 17 đề xuất rút lại MỚI (N1–N17) — nay không còn bị cổng chặn khi chèn cạnh câu cũ; vẫn phải viết và kiểm chéo từng dòng | agent, hạn 06/12 |
| FU-466 · FU-473: rút lại P&L «theo khuyến nghị /choi» và tuyên bố hiệu quả HYBRID/ADAPTIVE | agent, hạn 05/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-086 C8 (01/12 10:02) · 02/12 10:04:05 · 10:59:44 | `docs/OWNER_DECISION_LEDGER.json` QD-086 · `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | sổ cổng + công cụ chèn + 5 ghi chú công khai | `evidence/thu_chan_so_cua_so_out.txt` · kho công khai `256275a` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11227 (FU-480 đóng) | kho riêng |

**Lệch giữa các lớp:** không có mới — việc này đóng một chỗ lệch cũ (`OWNER_SAID` PRJ-RETRACTION-001 «rút lại tại chỗ gốc» ≠ `CODE_DID` cổng chặn việc đó).

TanPhatAI cần làm: đồng bộ V11227 (FU-480 đóng · QD-086 C8 xong 6/6 · phép máy mới của QD-086) vào sổ của TanPhatAI; theo dõi FU-482 (17 đề xuất rút lại mới, hạn 06/12).
