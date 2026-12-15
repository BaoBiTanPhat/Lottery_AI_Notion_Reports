# -*- coding: utf-8 -*-
"""V11365 — khoá ghi kho `_v11120` TỰ TRẢ sau mỗi `git commit` + phiên bàn giao Hermes dùng dãy số hiệu riêng HM-xx (owner ~12:58 15/12).

Chạy khô (mặc định): các tệp đầu ra thử chặn mang dấu ĐẠT · báo cáo + ngữ cảnh có mặt, hết chỗ trống «<<» · cấu hình có hook PostToolUse +
PostToolUseFailure trỏ `tra_khoa_sau_commit.py` · cổng commit truyền `--tu-tra` · 6 mục treo, 0 quá hạn, 0 mồ côi · K1 QD-101 đạt.
`--ghi` mới ghi thật: bốn mặt (không đổi sổ theo dõi, không đổi sổ quyết định) + NỐI một dòng kết quả vào cuối sổ tương tác owner.
    python docs/phien_20261206/chi_thi_1512/ghi_tai_lieu_v11365.py [--ghi]
Sổ tương tác: dòng của phiên song song «Hostinger KVM 2 cho Hermes» chưa commit (nếu có) để nguyên — chỉ nối dòng của bản này.
"""
import datetime as dt
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
KK = os.path.join(HERE, "khoa_ghi_kho")
P6 = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(P6, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "web", "backend"))
from _v11044_cong_so_hieu import so_trong_tiep  # noqa: E402
import _v10958_fu_reader as R  # noqa: E402
import _v20261214_kiem_qd101 as K  # noqa: E402

GHI = "--ghi" in sys.argv
NGAY = "2026-12-15"
V = "V11365"
TEN_CONG = f"{V}_KHOA_GHI_KHO_TU_TRA_SO_HIEU_HM_20261215"
HOM_NAY = dt.date(2026, 12, 15)
NV = ("em xem linh động xử lý đi chứ anh không nắm rõ hệ thống chỗ này rồi hoặc em trao đổi với phiên kia bằng 1 tin riêng hoặc phiên hermest tạo "
      "1 khóa , 1 số hiệu riêng cho dễ hiểu và độc lập luôn vậy?")
THEO_DOI = os.path.join(REPO, "docs", "FOLLOW_UP_TRACKER.md")
SO_TT = os.path.join(REPO, "docs", "SO_TUONG_TAC_OWNER.md")
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*


def kiem_so_theo_doi():
    ds = {r["id"]: r for r in R.load_fu_latest(THEO_DOI, today=HOM_NAY)}
    treo = {r["id"]: r for r in R.treo_items(THEO_DOI, today=HOM_NAY)}
    assert set(treo) == set(CON_MO), sorted(treo)
    for f, d in CON_MO.items():
        assert ds[f]["due_date"].isoformat() == d, (f, ds[f]["due_date"])
    assert R.trang_thai_mo_coi(THEO_DOI, today=HOM_NAY) == []
    loi, _ = K.kiem(THEO_DOI)
    assert not loi, loi
    return len(treo), sorted(f for f, r in treo.items() if r["due_date"] < HOM_NAY)


def kiem_truoc():
    for ten, chuoi in (("thu_chan_lease_out.txt", "LEASE_GATE=DAT"), ("thu_chan_lease_out.txt", "16/16"),
                       ("thu_cong_chan_tra_khoa_out.txt", "THU_CONG_TRA_KHOA=DAT 3/3"),
                       ("so_diem_danh_tu_tra_that_1304.txt", "LEASE_TU_TRA"), ("so_diem_danh_tu_tra_that_1304.txt", "TRA_KHOA_SAU_COMMIT\tDA_TRA")):
        with open(os.path.join(KK, ten), encoding="utf-8") as fh:
            assert chuoi in fh.read(), f"{ten} thiếu «{chuoi}»"
    with open(os.path.join(REPO, ".claude", "settings.json"), encoding="utf-8") as fh:
        cfg = json.load(fh)
    for su_kien in ("PostToolUse", "PostToolUseFailure"):
        lenh = [h["command"] for nhom in cfg["hooks"].get(su_kien, []) for h in nhom["hooks"]]
        assert any("tra_khoa_sau_commit.py" in x for x in lenh), f"{su_kien} chưa trỏ hook trả khoá"
    with open(os.path.join(REPO, ".claude", "hooks", "cong_git_commit.py"), encoding="utf-8") as fh:
        assert '"--lay", "--viec", "git commit", "--tu-tra"' in fh.read(), "cổng commit chưa truyền --tu-tra"
    for ten in (f"REPORT_{V}.md", f"CONVERSATION_CONTEXT_{V}_20261215.md"):
        p = os.path.join(P6, "bao_cao", ten)
        assert os.path.exists(p), f"chưa có {ten}"
        with open(p, encoding="utf-8") as fh:
            t = fh.read()
        assert "<<" not in t, f"{ten} còn chỗ trống «<<…>>»"
        assert "TanPhatAI cần làm:" in t or ten.startswith("CONVERSATION"), f"{ten} thiếu dòng TanPhatAI"


def tai_lieu():
    cl = f"""## {V} — Trưa 15/12: khoá ghi kho `_v11120` TỰ TRẢ sau mỗi `git commit` + phiên bàn giao Hermes dùng dãy số hiệu riêng HM-xx (15/12/2026)

- **Lỗi:** cổng `.claude/hooks/cong_git_commit.py` giành khoá ghi kho trước mỗi `git commit` nhưng không bước nào trả ⇒ khoá nằm lại; hết nhịp tim 15 phút mà tiến trình còn sống thì chặn commit của phiên song song («phiên treo», ca D2 cố ý không tự nhả). 15/12 vấp hai lần liền giữa phiên «Đo kiểm tổng lực» và phiên «bàn giao Hermes».
- **Sửa gốc (owner ~12:58 «em xem linh động xử lý đi …»):** cổng lấy khoá với cờ tự trả (`--tu-tra`); hook mới `.claude/hooks/tra_khoa_sau_commit.py` (PostToolUse + PostToolUseFailure trong `.claude/settings.json`) trả ngay khi `git commit` xong, kể cả commit lỗi; cổng chặn thì trả trong cổng. Khoá agent tự `--lay` có chủ ý không bị trả tự động. Không tách khoá: hai phiên chung git index + chung sổ.
- **Đã chạy thật:** commit `41a6b40` của phiên Hermes 13:04:25 ⇒ `LEASE_TU_TRA` + `TRA_KHOA_SAU_COMMIT DA_TRA` 13:04:26 (`docs/_HOOK_DIEM_DANH.log`).
- **Số hiệu HM-xx:** việc bàn giao Hermes trên máy dev mang HM-01 (`3d8689b`) · HM-02 (`41a6b40`) · HM-03…, chỉ mục `docs/ban_giao_hermes/SO_HIEU_HM.md`; không cấp số V, không ghi bốn mặt; cài thật lên máy chủ thì xin một số V kèm HM-xx.
- **Thử chặn:** `_v11120_thu_chan_lease.py` 8 → 16 phép (A1–A5 tự trả) ⇒ 16/16 · `chi_thi_1512/khoa_ghi_kho/thu_cong_chan_tra_khoa.py` gọi `main()` thật của cổng ⇒ 3/3 · khoá phiên khác ⇒ bộ thử không chạy (thoát 3) · `_v20261207_thu_chan_gio_cam.py` 146/146.
- **Vá kèm (lỗi có từ V11120):** bộ thử khoá dùng số byte của sổ điểm danh làm chỉ số ký tự ⇒ D3 trượt giả + dòng thử không bao giờ được cắt ⇒ đo theo byte, ghi sổ `.tmp → fsync → replace`.
- Không đụng máy chủ · không đổi mục theo dõi · không đổi sổ quyết định.
"""
    ssot = f"""## {V} (15/12/2026) — khoá ghi kho tự trả sau commit · dãy số hiệu HM-xx

| mặt | trạng thái hiện tại | tầng |
|---|---|---|
| khoá ghi kho `_v11120` (`.git/lottery_writer.lease`) | 12 trường (thêm `tu_tra`); khoá cổng commit lấy được trả ngay sau `git commit` (hook `tra_khoa_sau_commit.py`), cổng chặn thì trả trong cổng; khoá `--lay` có chủ ý phải `--tra` tay; thử chặn 16/16 | chạy thật trên máy dev 13:04:26 (phiên Hermes) |
| hook Claude Code của dự án | SessionStart `dau_phien.py` · PreToolUse `cong_git_commit.py` + `chan_cai.py` · PostToolUse + PostToolUseFailure `tra_khoa_sau_commit.py` | máy dev |
| số hiệu việc bàn giao Hermes | dãy HM-xx (HM-01 `3d8689b` · HM-02 `41a6b40`), chỉ mục `docs/ban_giao_hermes/SO_HIEU_HM.md`; không số V, không bốn mặt | quy ước hai phiên, owner giao ~12:58 |
"""
    tt = (f"| 15/12 ~12:58 (giờ ước — tin IDE không mang giờ · kết quả · {V}) | {NV} | YÊU_CẦU | **{V}**: không tách khoá (hai phiên chung git index + chung sổ) — "
          f"sửa gốc: khoá cổng commit lấy nay TỰ TRẢ ngay sau `git commit` (hook `tra_khoa_sau_commit.py`, chạy thật 13:04:26 ở commit `41a6b40` của phiên "
          f"Hermes), khoá giữ có chủ ý vẫn trả tay; nhắn riêng phiên Hermes ⇒ phiên đó nhận dãy số hiệu **HM-xx** (HM-01 `3d8689b` · HM-02 `41a6b40`, chỉ mục "
          f"`docs/ban_giao_hermes/SO_HIEU_HM.md`), không số V, không bốn mặt. Thử chặn 16/16 + 3/3. Báo cáo `{TEN_CONG}/`. | ĐÃ_LÀM |\n")
    return cl, ssot, tt


def main() -> int:
    kiem_truoc()
    n, qh = kiem_so_theo_doi()
    print(f"CHAY_KHO: mọi phép ĐẠT · báo cáo + ngữ cảnh có mặt, hết chỗ trống · hook PostToolUse + PostToolUseFailure trỏ tra_khoa_sau_commit.py · "
          f"cổng commit truyền --tu-tra · còn {n} mục treo · quá hạn {qh or 0} · K1 QD-101 đạt")
    if not GHI:
        return 0
    assert so_trong_tiep("V") == V, "số V kế tiếp đổi — dừng"
    cl, ssot, tt = tai_lieu()
    from _v11062_nang_version import ghi
    ghi(version=V, ngay=NGAY, chu_de="trưa 15/12: khoá ghi kho _v11120 tự trả sau mỗi git commit + phiên bàn giao Hermes dùng dãy số hiệu riêng HM-xx",
        khoi_changelog=cl, khoi_ssot=ssot, quyet_dinh=None, runtime_doi=False, theo_doi=None,
        them={"tang": "CODE_PUSHED · chạy thật máy dev", "hook_moi": ".claude/hooks/tra_khoa_sau_commit.py", "thu_chan": "16/16 + 3/3",
              "tu_tra_that": "2026-12-15 13:04:26 commit 41a6b40", "so_hieu_rieng": "HM-xx"})
    with open(SO_TT, "rb") as f:
        assert f.read().endswith(b"|\n")
    with open(SO_TT, "ab") as f:
        f.write(tt.encode("utf-8"))
        f.flush()
        os.fsync(f.fileno())
    n, qh = kiem_so_theo_doi()
    assert n == 6 and not qh
    print(f"GHI_TAI_LIEU_{V}=XONG · thư mục công khai: {TEN_CONG} · mục treo {n} · quá hạn 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
