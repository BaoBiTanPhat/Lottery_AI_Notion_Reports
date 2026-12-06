# A-10 — «Prompt thuần ngữ cảnh» (Owner 04/09/2026 23:27) — NGUYÊN VĂN CHÉP TỪ NOTION (chỉ đọc)

- **Nguồn:** Notion `00 · CURRENT CONTROL` (trang `9e7a51e2b42d4570beef336a75a98d56`, cha `Lottery_AI_Test`), mục
  «Yêu cầu và quyết định Owner theo chủ đề — mốc 10/09, giữ nguyên để đối chiếu phạm vi» › «### Prompt thuần ngữ cảnh — Owner 04/09/2026 23:27».
- **Đọc lúc:** 06/12/2026 ~08:00 ICT bằng công cụ đọc Notion (§57.1 — chỉ đọc); trang sửa lần cuối 2026-12-05T17:57:33Z (= 06/12 00:57 ICT).
- **Lớp nguồn (§62):** đây là `DOC_SAID` — bản ghi hợp đồng của owner do TanPhatAI chép trên Notion; lời gốc owner lúc 04/09 23:27 không nằm trong kho.
  Ghi chú «A-10» là nhãn mục trong ghi chép tổng kết `docs/tong_ket_20261129/notion/notes_01_current_control.md` (§ A-10).

## Bốn câu (chép đúng, giữ nguyên chữ)

1. Prompt LLM phải thuần ngữ cảnh nhưng vẫn chứa điều kiện/quy tắc/quy luật đúng miền × thứ × station-set/source-prize × lag × cutoff để model tự lập luận và tự chọn số.
2. Bộ số tổng hợp/top-k/ranking/boost/avoid không trở thành thuần ngữ cảnh chỉ bằng cách viết lại thành văn. Phải chuyển thành điều kiện trung lập có provenance, baseline, sample, uncertainty và evidence status; nếu không chuyển sạch được thì drop/block.
3. Các mốc 1W–8W, 12W execution, 16W stability từ lịch sử chỉ là `HISTORICAL_CANDIDATES_TO_REVALIDATE`. Exact window từng ô là `REQUIREMENT_LOCKED · VALUE_PENDING_EVIDENCE`; thiếu bằng chứng phải ghi `NO_VERIFIED_WINDOW`, không lấp bằng mặc định toàn hệ.
4. Agent IDE xác minh ma trận miền×thứ×window bằng current code, backtest gốc và out-of-time evidence; quy hoạch tài liệu không tự duyệt một threshold.

## Ghi chú TanPhatAI trên cùng trang (đối chiếu đến V11287, 06/12/2026) — mục «Prompt thuần ngữ cảnh / FU-525»

> yêu cầu Owner là tự lập luận từ điều kiện, quy luật đúng miền × thứ × đài/nguồn × lag × cutoff, không nhồi ranking hay bộ số. V11286 đề xuất dựng payload
> từng miền và đối chiếu hash với trace lượt chạy; thiếu hoặc lệch hash thì `NOT_CHECKED`. Hash khớp hỗ trợ nhận dạng nội dung nhưng không thay đối chiếu
> A-10, provenance/cutoff và chứng minh payload thực gửi; cần audit trước khi tuyên bố đạt.
