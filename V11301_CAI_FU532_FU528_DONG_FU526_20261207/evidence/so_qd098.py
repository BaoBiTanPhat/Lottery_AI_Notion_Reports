# -*- coding: utf-8 -*-
"""V11301 — ghi QD-098 vào docs/OWNER_DECISION_LEDGER.json (định dạng chuẩn indent=1, ensure_ascii=False; chỉ THÊM một mục, không sửa mục cũ;
ghi an toàn .tmp → fsync → replace → đọc lại). Chạy lại không thêm lặp.
    python docs/phien_20261206/v11301/so_qd098.py [--ghi]
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SO = os.path.join(REPO, "docs", "OWNER_DECISION_LEDGER.json")
GHI = "--ghi" in sys.argv

QD = {
    "id": "QD-098",
    "ma_doc": "QD0712-1",
    "ngay": "2026-12-06",
    "trang_thai": "OWNER_APPROVED_20261206_2355_ICT",
    "tieu_de": "Duyệt ba mục «Cần anh» của tin V11300: (1) ảnh FU-532 — /choi bảng lịch sử, ngày chưa xổ hiện «⏳ CHỜ KẾT QUẢ» thay vì ✗ ⇒ cài · "
               "(2) FU-528 — sau giờ chốt /choi hiện nhãn + mức vốn ĐÃ KHOÁ trước giờ xổ ⇒ cài (khởi động lại) · (3) nghiệm thu /choi v2 (trừ FU-532) ⇒ đóng FU-526",
    "nguyen_van": "mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây",
    "nguyen_van_ghi_chu": ("Gửi ~23:55 06/12/2026 (trước 00:01 07/12 — giờ máy agent lúc đọc 00:01:09). Trả lời tin agent V11300 có đúng BA mục «Cần anh»: "
                           "1. Duyệt ảnh FU-532 (anh_fu532_lich_su_truoc_sau_1645.png) · 2. Duyệt FU-528 («sau giờ xổ hiện nhãn đã khoá», DE_XUAT_FU528.md) · "
                           "3. Một câu xác nhận nghiệm thu /choi v2 (trừ lỗi FU-532) để đóng FU-526. KHÔNG phải duyệt Q2 · Q3 · Q10 · Q11 · Q12 · lựa chọn B/C "
                           "(tin V11300 không đặt các mục đó vào «Cần anh»; bài TanPhatAI ghi «anh chưa cần quyết các Q ngay»)."),
    "quyet_dinh": ("(1) FU-532: cài web/frontend/choi.html bản sửa 3 dòng hiển thị (sha bỏ CR 1f5d8252a3187fe3) — ngày chưa xổ: số «⏳», ô KQ «⏳ CHỜ KẾT QUẢ», "
                   "Nháy/Đài «—»; không đổi số / cách chấm / API. (2) FU-528: cài web/backend/_v10759_money_board.py bản sửa (+18 dòng, sha 6b7d94ec5429ad07) — "
                   "qua CUTOFF của miền và có dòng money_board_verdict_lock thì compute_board trả nhãn + mức vốn ĐÃ KHOÁ (+ verdict_khoa_luc; nhãn tính lại giữ ở "
                   "verdict_tinh_lai_sau_xo); trước CUTOFF y hệt; một lần khởi động lại `lottery`. (3) FU-526 /choi v2 nghiệm thu ⇒ CLOSED_PASS."),
    "vi_sao": ("FU-532: bảng lịch sử vẽ ✗ cho ngày chưa xổ (tái hiện 2 chỗ trên dữ liệu thật). FU-528: phát lại hàm thật trên bản chép đã cắt dữ liệu sau ngày D "
               "(kiểm chuẩn MT 05/12 tái hiện) — nhãn /choi buổi tối khác nhãn đã khoá 13/27 miền-ngày từ 28/11 (MT 9 · MB 4); bản sửa 0/27."),
    "pham_vi": "Hai tệp chạy: web/frontend/choi.html (tĩnh) · web/backend/_v10759_money_board.py. KHÔNG đổi số official, bundle, khoá số, cách chấm, roster, prompt.",
    "kiem_code": [
        {
            "mo_ta": "choi.html có đủ 3 dòng sửa FU-532 và không còn dòng vẽ dấu cũ; _v10759_money_board.py có khối FU-528 (đọc money_board_verdict_lock, "
                     "qua CUTOFF gán verdict/stake đã khoá) — thử chặn RM-15 8/8.",
            "chay_lenh": ["web/backend/_v20261207_kiem_qd098.py"],
            "phai_co": "KIEM_QD098=DAT",
        }
    ],
    "ghi_chu": ("kiem_code soi tệp trong kho; kho = máy chủ (bộ cài cai_fu532.py · cai_fu528.py so sha máy chủ rồi mới chép vào kho). Cài: FU-532 07/12 00:02:16 "
                "(không khởi động lại) · FU-528 07/12 00:07:33 (PID 2670665 → 2848636 · 19 Added job · 0 Traceback · khách 401 · nội dung dòng cũ 4 bảng giữ nguyên)."),
    "cho_owner": [],
    "chua_tra_loi": [],
    "theo_doi": ["FU-532", "FU-528", "FU-526"],
    "tai_lieu": [
        "docs/SO_TUONG_TAC_OWNER.md (06/12 ~23:55)",
        "docs/phien_20261206/fu532/DE_XUAT_FU532.md · phieu_cai_fu532.md · cai_fu532_out.txt · kiem_sau_cai_fu532_out.txt",
        "docs/phien_20261206/fu528/DE_XUAT_FU528.md · phieu_cai_fu528.md · cai_fu528_out.txt",
    ],
    "bao_cao": "V11301 (cài FU-532 + FU-528, đóng FU-526)",
    "thay_the": [],
    "thay_boi": None,
    "bo_sung_cho": ["QD-097 — phiếu cài 6 mục cho cả hai lần cài; QD-086 C4 (ảnh duyệt) · C7 (giờ cấm)."],
    "go_ve": ("FU-532: python docs/phien_20261206/fu532/cai_fu532.py --go-ve (chép bản v2 9788240ac71f83f6, không khởi động lại) · FU-528: "
              "python docs/phien_20261206/fu528/cai_fu528.py --go-ve (chép bản d2d6b52b2f68ae5a + khởi động lại lottery + so PID); kho: git revert; xoá mục QD-098 "
              "+ web/backend/_v20261207_kiem_qd098.py."),
}


def main() -> int:
    with open(SO, encoding="utf-8", newline="") as fh:
        goc = fh.read()
    d = json.loads(goc)
    assert json.dumps(d, ensure_ascii=False, indent=1) == goc.rstrip("\n").replace("\r\n", "\n"), "sổ không ở dạng chuẩn indent=1"
    if any(x["id"] == "QD-098" for x in d["quyet_dinh"]):
        print("QD-098 đã có — không thêm lặp")
        return 0
    n0 = len(d["quyet_dinh"])
    d["quyet_dinh"].append(QD)
    moi = json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if goc.endswith("\n") else "")
    assert len(moi) > len(goc), "sổ phải dài ra"
    if GHI:
        with open(SO + ".tmp", "w", encoding="utf-8", newline="") as fh:
            fh.write(moi)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(SO + ".tmp", SO)
        with open(SO, encoding="utf-8", newline="") as fh:
            assert fh.read() == moi
    print(f"SO_QD098={'DA_GHI' if GHI else 'CHAY_KHO'} · {n0} → {n0 + 1} quyết định")
    return 0


if __name__ == "__main__":
    sys.exit(main())
