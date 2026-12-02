# V11243 — FU-393 · FU-397b · FU-273 kiểm sống (chỉ đọc) ⇒ đóng 3 · bản đồ dây chuyền luật đào cho Câu 14b (02/12/2026)

> Phiên: 02/12/2026 ~14:08 → ~14:40 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): kiểm sống chỉ đọc + công cụ local (CODE_PUSHED) — không cài gì lên máy chủ

## 1. Tóm tắt

Ba mục treo hạn 06–09/12 có thể kết luận bằng phép đọc thẳng trên máy chủ, không cần chờ giờ: **FU-393** (roster «drift» — đã lên máy chủ từ 01/09,
31/31 tệp khớp git, toàn mã chung 565 tệp lệch 0) · **FU-397b** (vá chặn nhìn trước chạy từ 21/08; phép đo hết đối tượng theo QD-085 G1) · **FU-273**
(G4 đã xử nơi 2–3; `_v10800` chạy sống ALL PASS). Kèm theo: bản đồ **27 chỗ gọi** dây chuyền luật đào sau Câu D — dây chuyền còn chạy ở chế độ soft
trên đường chính thức (Câu 14b, owner); khối CHỐT GẤP đang ngủ. Sửa câu K3 in cứng sai của bộ đo drift. Mở FU-510 cho 2 tệp chép thử chỉ có trên máy chủ.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. **Drift `web/backend/*.py`** (`_v11050_kiem_drift.py`, bỏ `\r` trước khi băm): git HEAD 2014 tệp · máy chủ 567 · chung 565 · **LỆCH 0**; (a) 0 · (b) 0 · (c) 0; (d) chỉ-máy-chủ **2**.
2. **31 tệp commit `217a6ed`** (gốc «25 tệp drift» 09/08 — danh sách 25 tệp không được liệt kê ở báo cáo 09/08, dựng lại từ lịch sử git): **KHOP 31 · LECH 0 · THIEU 0**; 25 tệp giờ sửa 01/09 10:06 (lượt V11142).
3. **`rule_engine.py`**: giờ sửa trên máy chủ 21/08 20:31 = commit cuối `4b2347c` (V11098); dòng 283 có bộ lọc `date(mined_at) <= date(?)`.
4. **Bản đồ gọi** (ast, `ban_do_luat_dao.py`): 27 chỗ gọi vào `rule_engine` — xem bảng mục 5.
5. **Nhật ký service 01–02/12**: «Convergent tails» 05:00 · 16:38 · 17:30 (scheduler); combo-super PHASE 4 `46(+0.0242)` 01/12 16:42 · `46(+0.1000)` 02/12 05:16; «MINED→P1 BRIDGE» 3 lượt — 01/12 05:17 · 17:34 · 02/12 05:16, cả ba TRƯỚC lúc cài Câu D-1 (09:31); **0 dòng CHỐT GẤP**.
6. **`pattern_rules` loại giải**: 157 dòng, **0 đang bật** ⇒ khối CHỐT GẤP (`combo_super.py`, nằm trong `if active_prize_rules:`) không chạy.
7. **`get_p1_rules_numbers`**: sau Câu D-1 chỉ còn khối `if __name__ == '__main__'` của `knowledge_weights.py` và `test_knowledge.py` gọi ⇒ lượt combo-super MT/MB hôm nay không được còn dòng «MINED→P1 BRIDGE» (kiểm ở lượt kiểm 17:05 · 18:10).
8. **`_v10800 --khong-ghi`** trên máy chủ 14:16: ALL PASS (11 phép); phép 2 «tối ưu trọng số ĐÃ DỪNG» · phép 5 «máy đo thử nghiệm ĐÃ DỪNG» · phép 8 nhánh lane đã dừng.
9. **`_v10725`**: crontab 0 dòng; `champion_selector_shadow` dòng cuối 15/06/2026, 108 dòng.
10. **Câu K3 của `_v11050_kiem_drift.py`** in cứng «Con số hiện tại KHÁC 0 ⇒ K3 CHƯA ĐẠT» — ra cả khi LỆCH 0.
11. **Hai tệp chỉ-máy-chủ** `_v11158_ga_thu.py` · `_v11158_mat_thu.py`: bản chép thử 03/09 (V11158), không ai nhắc tên, không cron.
12. **Hai tài liệu nói khác nhau** về `strength_calibrator` (FU-393 09/08 vs V11142 01/09) — không kiểm lại ở bản này (xem mục 7).

## 4. Hướng xử lý và vì sao chọn

Cả ba mục chỉ cần **phép đọc** trên máy chủ ⇒ làm ngay trước giờ chốt (không đổi số — đúng lời owner 10:59). Không «đóng theo nhãn» (QD-071): mỗi mục
đóng kèm phép đo chạy lại được. FU-397b không gộp việc gỡ dây chuyền luật vào — đó là đổi số chính thức, thuộc Câu 14b chờ owner (FU-300); bản này chỉ
đưa sự thật vào FU-300 để owner quyết. Sửa câu K3: công cụ báo sai trên ca sạch thì người đọc mất niềm tin vào cả cổng (bài học V11085).

## 5. Đã làm gì (CODE_DID)

| mục | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| FU-393 | `OWNER_DECISION_NEEDED` (09/08) | `CLOSED_PASS` | V11243 | `kiem_31_tep_217a6ed.py` ⇒ KHOP 31 |
| FU-397b | `CODE_PUSHED` (21/08) | `CLOSED_PASS` | V11243 | `kiem_song_v11243.py` [2]–[4] · `ban_do_luat_dao.py` |
| FU-273 | `MEASURED_ROOT_CAUSE` | `CLOSED_PASS` | V11243 | `v10800_khong_ghi_out.txt` ALL PASS |
| FU-300 | câu hỏi Câu 14b | + bản đồ dây chuyền (giữ `OWNER_DECISION_NEEDED`, hạn 09/12) | V11243 | — |
| FU-510 | — | mở, `OWNER_DECISION_NEEDED`, hạn 13/12 | V11243 | — |
| `_v11050_kiem_drift.py` | câu K3 in cứng | `loi_k3()` theo số đo + `--thu-k3` | V11243 | `THU_K3_V11243=DAT` |

**Chỗ gọi dây chuyền luật trên đường chính thức:** `main._make_prediction` ×3 (`MINED_RULES_MODE`) · `scheduler._run_smart_ensemble_inner` · `_run_smart_ml_ensemble_inner` · `_run_combo_no_token_inner` · `combo_super.run_combo_super` (PHASE 4 + khối CHỐT GẤP) · `gpt_analyzer.build_context_pack` · `_build_shadow_context_blocks` · `_build_owner_antitrap_block` (ba chỗ `runtime_mode='soft'` chữ cứng) · `cross_region.get_rule_based_candidates` · `filter_2_so_cuoi.get_mined_review_filter_data` (/review) · `knowledge_weights.get_p1_rules_numbers` (chỉ còn khối `__main__` + `test_knowledge.py` gọi — combo-super gỡ lời gọi ở Câu D-1).

## 6. Cổng kiểm

    ✓ LỆCH 3 · chỉ-VPS 0 ⇒ ⓘ K3 của QD-047 là «drift = 0». Hiện LỆCH 3 ⇒ K3 **CHƯA ĐẠT**;       cổng này chỉ chặn nó XẤU ĐI, không tuyên 
      ✓ LỆCH 0 · chỉ-VPS 2 ⇒ ⓘ K3 của QD-047 («drift = 0»): mã chung KHÔNG lệch (0), nhưng còn 2 tệp CHỈ CÓ TRÊN VPS (không trong git) ⇒ K3
      ✓ LỆCH 0 · chỉ-VPS 0 ⇒ ⓘ K3 của QD-047 («drift = 0»): **ĐẠT** — 0 tệp lệch, 0 tệp chỉ có trên VPS.
    THU_K3_V11243=DAT

`_v11050_kiem_drift.py` chạy thật sau sửa: «mã chung KHÔNG lệch (0), nhưng còn 2 tệp CHỈ CÓ TRÊN VPS … CHƯA SẠCH HẲN» · mã thoát 0 (không đổi).
Bằng chứng đủ: `evidence/` (kiem_31 · ban_do · v10800 · thu_k3).

## 7. Vướng vấp

1. **Lệnh dọn 2 tệp chỉ-máy-chủ bị lớp quyền của phiên từ chối** — không làm vòng; mở FU-510 kèm lệnh soạn sẵn, chờ owner.
2. **Danh sách «25 tệp» của 09/08 không được liệt kê ở báo cáo gốc** — dựng lại từ commit `217a6ed` (31 tệp) và kiểm cả 31; độ phủ không phụ thuộc
   danh sách vì phép drift toàn mã chung cũng ra LỆCH 0.
3. **Hai tài liệu mâu thuẫn về `strength_calibrator`** (đổi số hay không) — không kiểm lại (đóng FU-393 không cần, tệp đã chạy từ 01/09); ghi lại để
   không ai lấy một trong hai làm căn cứ khi chưa kiểm.

## 8. Gỡ về

`git revert` commit V11243 — đưa `_v11050_kiem_drift.py` về bản trước (bản `.pre_v11243` giữ ở kho riêng); khối FOLLOW_UP chỉ thêm ở đầu sổ.

## 9. Theo dõi tiếp

- **FU-300** (owner, hạn 09/12): Câu 14b — gỡ hay giữ dây chuyền luật đào (đổi số ⇒ chỉ cài sau 18:45).
- **FU-510** (owner, hạn 13/12): cho phép dọn 2 tệp chỉ-máy-chủ ⇒ K3 sạch hẳn.
- **Lượt combo-super MT ~16:42 · MB ~17:34 hôm nay** (đầu tiên sau Câu D-1): không còn dòng «MINED→P1 BRIDGE» — kiểm ở lượt 17:05 / 18:10.
- **FU-233** (hạn 07/12): cờ tối ưu = '0' đã thấy (phép 2 `_v10800`); bằng chứng sống là Chủ nhật 06/12 03:00 không chạy.
- **FU-402** (hạn 09/12): khung 16:30–16:58 còn 2 dòng lịch sau G4; giờ tạo bundle MT 20/11–01/12 là 16:37–16:48 — chốt mục sau khi có số MT hôm nay.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2); 01/09 «Chú ý đồng bộ nhất quán từ local đến vps từ code đến DB» (căn cứ V11142) | `docs/SO_TUONG_TAC_OWNER.md` · `CHANGELOG.md § V11142` |
| `CODE_DID` | máy chủ = git (565 · lệch 0); vá 21/08 chạy; dây chuyền luật soft còn chạy; `_v10800` ALL PASS | `evidence/*` |
| `DOC_SAID` | FU-393 «chưa đẩy, chờ chọn a/b/c» · FU-397b «chưa deploy» · FU-273 «chờ G4» | `docs/FOLLOW_UP_TRACKER.md` |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở cả ba mục — sổ nói «chưa» trong khi máy chủ đã chạy từ 01/09 / 21/08 / 02/12; bản này sửa sổ.
`DOC_SAID` ≠ `DOC_SAID`: FU-393 (09/08) và V11142 (01/09) nói ngược nhau về việc `strength_calibrator` có đổi số không — chưa kiểm.

TanPhatAI cần làm: cập nhật sổ của TanPhatAI — FU-393 · FU-397b · FU-273 ĐÓNG; FU-300 có bản đồ dây chuyền luật cho Câu 14b (owner, hạn 09/12); theo dõi FU-510 (owner, hạn 13/12).
