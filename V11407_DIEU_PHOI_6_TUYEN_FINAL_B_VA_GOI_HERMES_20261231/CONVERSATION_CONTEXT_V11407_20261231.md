# CONVERSATION_CONTEXT — V11407 (`2026-12-31`)

## Nguyên văn yêu cầu Owner (`2026-12-31T21:20:01+07:00`)
> Xxem phân tích đánh giá , tiến hành xử lý tiếp dùm anh tổng lực , toàn lực điều phối multi agente thực hiện nhiều nhiệm vụ công đoạn 1 lượt đẩy nhanh tiến độ , tìm cho ra điểm mạnh đưa vào app dụng final showdow và kế hoặc hoàn thiện final  B sau khi hết hạn vps hermes

*(Kèm toàn văn chỉ thị 6 tuyến song song của TanPhatAI yêu cầu: Gốc ML/F-BT tách ML-T1 · Gốc AI/Prompt & TOTAL · Ngọn TOTAL bậc thang & Sidecar `FINAL-SC-V1` · Kế thừa `22` mục & đóng gói/khôi phục chạy lại gói Hermes ngoài VPS · `Final B` sandbox bật/tắt mô-đun & đối soát `13/13` task + lộ trình hậu `15/01/2027` · Phản biện độc lập 2 lượt.)*

## Agent đã làm gì
- Điều phối song song **5 đội thực thi** + **1 đội phản biện độc lập mù 2 lượt** (Đội 6).
- Giữ nguyên ranh giới: `\$0,00` API, `0` sửa `web/`, `0` ghi/cài/restart `vietnix` (chưa áp Phương án B hoãn `Retrain 03/01`, `paused=false`), `0` ghi/cron `srv2277540`, `4/4` SHA-16 LF khóa `B-WAVE1` bất biến, `0` push kho mã nguồn nội bộ.
- Chốt sớm ngay `31/12/2026`: gói Hermes + `SV2-WAVE1` ngoài VPS (`3/3` DB `ok`, chạy lại thật `9/9` ô `rc=0`, `63/63` nhánh khớp `100%`) và `Final B` sandbox (`18/18 PASS`, `437/437` khớp) + sidecar `SC-V1` (`selftest 12/12`, `rehearsal 9/9`, `live_sc_v1=0`).

## Vấp ở đâu
- `manage_task list` chỉ hiện `3/13` task do bộ đệm trượt UI — kiểm trực tiếp `manage_task status` từng ID (`21:25 VN`) xác nhận `7/7` daemon `RUNNING` và `task-4825 RUNNING`.
- `F-BT v1.0` (`f0f2529c…`) xung đột `ML-T1` (`L252–282`) và làm co `total_draws` `MT` — đã tách `v2-A` (no-op sạch) và cặp tuần tự `v2-B` → `ML-T1 trên nền v2-B`.
- `task-4690..4692` JSONL còn thiếu `exit_code`/`runner_version`.
