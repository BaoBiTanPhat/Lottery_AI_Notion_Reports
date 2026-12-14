# -*- coding: utf-8 -*-
"""QD-102 (mục D · prompt) — KIỂM NỘI DUNG THẬT GỬI TỪNG HÃNG so với yêu cầu thuần ngữ cảnh. CHỈ ĐỌC, chạy trên máy dev.

Chỉ thị (TanPhatAI, owner chuyển 15/12/2026 02:10:51): «kiểm nội dung thực gửi từng hãng so với yêu cầu thuần ngữ cảnh, không lấy nhãn hoặc
hash một phần làm bằng chứng toàn bộ prompt đạt. Giữ lại các điều kiện có căn cứ; chỗ chưa rõ báo riêng.»

Đầu vào (đều là tệp trong kho, không kết nối gì):
  • payload dump từ HÀM ĐANG PHỤC VỤ: docs/phien_20261206/fu525/dump/<ngày>/ (kho riêng) + ket_qua.json của từng ngày (băm trace production);
  • kết quả xổ đọc từ DB máy chủ: nguon_db_1512.json (do doc_nguon_db_1512.py ghi, chỉ đọc);
  • mã gọi hãng: web/backend/gpt_analyzer.py (bản trong kho — K11 so sha với bản dump đã dùng);
  • lịch đài chuẩn: web/backend/_v20261210_soat_ten_lich_dai.lich_chuan_quy_chuan();
  • 18 dấu khối QD-094 BỎ: docs/phien_20261203/ghi_so/kiem_qd094.py (đọc bằng ast, không chạy).

Phép kiểm (mỗi payload = một ngày × miền × model):
  K0  tính lại băm sha256(system + "\\n<<<USER>>>\\n" + user) trên máy dev ⇒ phải bằng băm trace production của đúng ngày × miền × model
  K1  ba model cùng ngày × miền nhận đúng MỘT chuỗi
  K2  phần system giống hệt mọi payload; gói ngữ cảnh + bộ luật (từ «## 📊 CONTEXT PACK») so với 06/12 theo miền (chuẩn hoá tên thứ)
  K3  miền · thứ · bộ đài hôm nay đúng lịch chuẩn
  K4  số đuôi lô = số đài × (18 | 27) · nền b = 1 − 0,99^n (một chữ số thập phân)
  K5  nguồn + độ trễ đúng công thức (MN: 3 nguồn D-1 · MT: + MN(D) · MB: + MN(D) + MT(D)); ngày + số đài + tên đài từng khối nguồn đúng lịch
  K6  hạn chốt in trong prompt đúng (MN 15:45 · MT 16:58 · MB 17:58) và giờ gọi (trace) trước hạn
  K7  lịch sử đài hôm nay: mọi kỳ trước ngày đích; số kỳ khác thứ (A-10: truy vấn không lọc thứ); ĐB/G8 khớp DB
  K8  «KẾT QUẢ NGÀY TRƯỚC»: đúng ngày D-1, đủ đài không, khớp DB
  KN  TỪNG CON SỐ nguồn khớp DB (đúng ngày · miền · đài · giải) + đuôi = 2 số cuối; tập giải đưa vào; DB có đủ giải không
  KT  thời điểm: dòng nguồn CÙNG NGÀY (MN(D) · MT(D)) có trong DB trước giờ gọi (created_at < giờ trace)
  K10 không rò ngày đích: không ngày nào > D; ngày = D chỉ ở dòng tiêu đề / điều kiện / yêu cầu và khối nguồn cùng ngày được phép
  K11 phần NỐI THÊM lúc gọi hãng (ngoài băm) đọc từ mã: câu đuôi từng hãng (chữ + độ dài + dòng) · điều hướng · tham số · nhánh sửa
      prompt tắt · gemini-2.5-flash không có đường thay qua OpenRouter ⇒ dựng «payload gửi thật» = chuỗi đã băm + câu đuôi, băm riêng
  K12 18 dấu khối QD-094 BỎ vắng ở mọi payload và cả câu đuôi
  K13 các lệch A-10 (MA_TRAN_A10.md 06/12) còn hay hết — dò cụm chữ cụ thể, ghi dòng
  K14 điều kiện CÓ CĂN CỨ (QD-094 GIỮ / THÊM) còn đủ — để không ai bỏ chúng chỉ cho prompt ngắn
Dòng cuối: KIEM_PAYLOAD_1512=DAT khi K0–K12 + K14 đạt (K13 là phát hiện, không phải điều kiện đạt).
    python docs/phien_20261206/chi_thi_1512/prompt/kiem_payload_1512.py      → kiem_payload_1512_out.txt
"""
from __future__ import annotations

import ast
import datetime as dt
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
DUMP = os.environ.get("KIEM_PAYLOAD_DUMP") or os.path.join(REPO, "docs", "phien_20261206", "fu525", "dump")  # biến môi trường: chỉ cho bộ thử chặn
DB_JSON = os.path.join(HERE, "nguon_db_1512.json")
OUT = os.environ.get("KIEM_PAYLOAD_OUT") or os.path.join(HERE, "kiem_payload_1512_out.txt")
GPT = os.path.join(BE, "gpt_analyzer.py")
sys.path.insert(0, BE)

MODELS = ("claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b")
TEN_MIEN = {"MN": "MIỀN NAM", "MT": "MIỀN TRUNG", "MB": "MIỀN BẮC"}
THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"]
HAN = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}
GIAI_MIEN = {"MN": 18, "MT": 18, "MB": 27}
NGUON_DUNG = {"MN": {("MN", "D-1"), ("MT", "D-1"), ("MB", "D-1")},
              "MT": {("MN", "D-1"), ("MT", "D-1"), ("MB", "D-1"), ("MN", "D")},
              "MB": {("MN", "D-1"), ("MT", "D-1"), ("MB", "D-1"), ("MN", "D"), ("MT", "D")}}
GIAI_DB = {"Giải Đặc Biệt": "ĐB", "Giải nhất": "G1", "Giải nhì": "G2", "Giải ba": "G3", "Giải tư": "G4", "Giải năm": "G5",
           "Giải sáu": "G6", "Giải bảy": "G7", "Giải tám": "G8"}
TAP_GIAI = {"MN": {"ĐB", "G1", "G2", "G5", "G7", "G8"}, "MT": {"ĐB", "G1", "G2", "G5", "G7", "G8"}, "MB": {"ĐB", "G1", "G2", "G6", "G7"}}
NEO_CONTEXT = "## 📊 CONTEXT PACK"

L: list[str] = []
LOI: list[str] = []


def p(s: str = "") -> None:
    L.append(s)


def hong(ma: str, s: str) -> None:
    LOI.append(f"{ma}: {s}")
    p(f"   ✗ {ma}: {s}")


def doc(pth: str) -> str:
    with open(pth, encoding="utf-8", newline="") as fh:
        return fh.read()


def bam(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8", "replace")).hexdigest()


def ghi_an_toan(pth: str, noi_dung: str) -> None:
    with open(pth + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(noi_dung)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(pth + ".tmp", pth)


def ngay_obj(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def nen_b(n: int) -> str:
    return f"{100 * (1 - 0.99 ** n):.1f}".replace(".", ",")


# ───────────────────────── nạp đầu vào ─────────────────────────
def nap_payload() -> list[dict]:
    ds = []
    for ngay in sorted(os.listdir(DUMP)):
        kq_p = os.path.join(DUMP, ngay, "ket_qua.json")
        if not os.path.isfile(kq_p):
            continue
        with open(kq_p, encoding="utf-8") as fh:
            kq = json.load(fh)
        trace = {(t.get("target_region"), t.get("model")): t for t in (kq.get("trace") or [])}
        sha_gpt = (kq.get("sha_gpt_analyzer") or {}).get("ban_sao")
        for khoa, mau in sorted((kq.get("dump") or {}).items()):
            mien, model = khoa.split("_", 1)
            ps = os.path.join(DUMP, ngay, f"{khoa}_system.txt")
            pu = os.path.join(DUMP, ngay, f"{khoa}_user.txt")
            if not (os.path.isfile(ps) and os.path.isfile(pu)):
                continue
            ds.append({"ngay": ngay, "mien": mien, "model": model, "system": doc(ps), "user": doc(pu),
                       "sha_may_chu": mau.get("sha_may_chu"), "trace": trace.get((mien, model)) or {}, "sha_gpt": sha_gpt})
    return ds


def nap_db() -> dict:
    if not os.path.isfile(DB_JSON):
        return {}
    with open(DB_JSON, encoding="utf-8") as fh:
        rows = json.load(fh)
    db = {}
    for r in rows:
        giai = {}
        for k, v in (r.get("prizes") or {}).items():
            ma = GIAI_DB.get(k)
            if ma:
                giai[ma] = [str(x) for x in (v if isinstance(v, list) else [v])]
        db[(r["date"], r["region"], r["station"])] = {"giai": giai, "created_at": r.get("created_at")}
    return db


def nap_nhan_bo() -> tuple:
    src = doc(os.path.join(REPO, "docs", "phien_20261203", "ghi_so", "kiem_qd094.py"))
    for nut in ast.walk(ast.parse(src)):
        if isinstance(nut, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "NHAN_BO" for t in nut.targets):
            return tuple(ast.literal_eval(nut.value))
    raise SystemExit("không đọc được NHAN_BO")


# ───────────────────────── tách prompt ─────────────────────────
RE_NGUON = re.compile(r"NGUỒN (\d+) (MN|MT|MB)\((D-1|D)\) (\d{4}-\d{2}-\d{2}) \((\d+) đài\)")
RE_KHOI = re.compile(r"^### .*— NGUỒN (\d+) \((MN|MT|MB)\((D-1|D)\) (\d{4}-\d{2}-\d{2}), (\d+) đài\):$")
RE_DAI = re.compile(r"^\*\*(.+)\*\*:$")
RE_GIAI = re.compile(r"^- (ĐB|G\d): ([\d, ]+) → đuôi ([\d, ]+)$")


def tach_khoi_nguon(user: str) -> list[dict]:
    """Mỗi khối «### … — NGUỒN i (R(L) ngày, k đài):» ⇒ {so, mien, lag, ngay, k, dai: {tên: {giải: [số]}} , duoi: {...}}."""
    khoi, hien, dai = [], None, None
    for dong in user.split("\n"):
        m = RE_KHOI.match(dong)
        if m:
            hien = {"so": int(m.group(1)), "mien": m.group(2), "lag": m.group(3), "ngay": m.group(4), "k": int(m.group(5)),
                    "dai": {}, "duoi": {}}
            khoi.append(hien)
            dai = None
            continue
        if hien is None:
            continue
        if dong.startswith("📅") or dong.startswith("## ") or dong.startswith("🏛️"):
            hien, dai = None, None
            continue
        m = RE_DAI.match(dong)
        if m:
            dai = m.group(1)
            hien["dai"][dai] = {}
            hien["duoi"][dai] = {}
            continue
        m = RE_GIAI.match(dong)
        if m and dai:
            hien["dai"][dai][m.group(1)] = [x.strip() for x in m.group(2).split(",")]
            hien["duoi"][dai][m.group(1)] = [x.strip() for x in m.group(3).split(",")]
    return khoi


def doan(user: str, dau: str, cuoi_tien_to: tuple) -> list[str]:
    ra, trong = [], False
    for dong in user.split("\n"):
        if dong.startswith(dau):
            trong = True
            ra.append(dong)
            continue
        if trong:
            if any(dong.startswith(x) for x in cuoi_tien_to):
                break
            ra.append(dong)
    return ra


def so_dong(text: str, cum: str) -> list[int]:
    return [i + 1 for i, d in enumerate(text.split("\n")) if cum in d]


# ───────────────────────── K11: phần nối thêm lúc gọi hãng ─────────────────────────
def k11_ma() -> dict:
    src = doc(GPT)
    dong = src.split("\n")
    ra = {"sha_kho": hashlib.sha256(src.replace("\r\n", "\n").encode("utf-8")).hexdigest()[:16]}

    def tim(mau: str) -> tuple[int, str]:
        for i, d in enumerate(dong):
            m = re.search(mau, d)
            if m:
                return i + 1, m.group(1)
        return 0, ""

    ra["duoi_anthropic"] = tim(r'system_with_json = system_prompt \+ "(.*)"\s*$')
    ra["duoi_gemini"] = tim(r'system_instruction=system_prompt \+ "(.*)"\s*$')
    # câu đuôi user của _call_openrouter: chỉ tìm trong thân hàm đó
    bat = next(i for i, d in enumerate(dong) if d.startswith("def _call_openrouter("))
    het = next(i for i in range(bat + 1, len(dong)) if dong[i].startswith("def "))
    ra["duoi_openrouter"] = (0, "")
    for i in range(bat, het):
        m = re.search(r'\{"role": "user", "content": user_prompt \+ "(.*)"\}', dong[i])
        if m:
            ra["duoi_openrouter"] = (i + 1, m.group(1))
            break
    for k in ("duoi_anthropic", "duoi_gemini", "duoi_openrouter"):
        so, chu = ra[k]
        ra[k] = (so, ast.literal_eval('"' + chu + '"') if chu else "")
    cay = ast.parse(src)
    gia_tri = {}
    for nut in cay.body:
        if isinstance(nut, ast.Assign) and len(nut.targets) == 1 and isinstance(nut.targets[0], ast.Name):
            ten = nut.targets[0].id
            if ten in ("OPENROUTER_MODELS_SET", "GOOGLE_OPENROUTER_FALLBACK", "PHASE_FIRST_CONTRACT_MODELS", "MODEL_DISTRIBUTION_POLICY"):
                try:
                    gia_tri[ten] = ast.literal_eval(nut.value)
                except Exception:
                    if isinstance(nut.value, ast.Call) and getattr(nut.value.func, "id", "") == "set" and not nut.value.args:
                        gia_tri[ten] = set()
                    else:
                        gia_tri[ten] = None
        if isinstance(nut, ast.AnnAssign) and isinstance(nut.target, ast.Name) and nut.target.id in ("_MODEL_NO_JSON_MODE", "_MODEL_NO_TEMP_ZERO"):
            gia_tri[nut.target.id] = set()
    ra["gia_tri"] = gia_tri
    ra["dong_phase_first"] = so_dong(src, "PHASE_FIRST_CONTRACT_MODELS = set()")
    ra["dong_policy"] = [i for i in so_dong(src, "MODEL_DISTRIBUTION_POLICY") if not dong[i - 1].startswith("MODEL_DISTRIBUTION_POLICY")]
    ra["dong_reasoning"] = [(i + 1, d.strip()) for i, d in enumerate(dong) if d.strip().startswith(("_MODELS_REASONING_HIGH =", "_MODELS_REASONING_EXCLUDE ="))]
    ra["dong_max_tok_oss"] = [(i + 1, d.strip()) for i, d in enumerate(dong) if d.strip().startswith("'gpt-oss-120b': 24576")]
    return ra


# ───────────────────────── chạy ─────────────────────────
def main() -> int:
    from _v20261210_soat_ten_lich_dai import lich_chuan_quy_chuan
    from station_identity import canonical_station_by_context

    lich = lich_chuan_quy_chuan()
    ds = nap_payload()
    db = nap_db()
    nhan_bo = nap_nhan_bo()
    ma = k11_ma()

    def dai_lich(mien: str, ngay: str) -> set:
        return lich.get((mien, ngay_obj(ngay).weekday()), set())

    def chuan(ten: str, mien: str, ngay: str) -> str:
        return canonical_station_by_context(ten, mien, ngay_obj(ngay).weekday())

    p("QD-102 · KIỂM NỘI DUNG THẬT GỬI TỪNG HÃNG (prompt AI chính thức) — chỉ đọc, máy dev")
    ngay_ds = sorted({x["ngay"] for x in ds})
    p(f"payload: {len(ds)} (ngày × miền × model) · ngày: {', '.join(ngay_ds)} · DB nguồn: {len(db)} dòng · 18 dấu QD-094 BỎ: {len(nhan_bo)}")
    p(f"gpt_analyzer.py trong kho (bỏ CR): {ma['sha_kho']} · bản dùng khi dump: {sorted({x['sha_gpt'] for x in ds})}")
    p("")

    # K0
    p("== K0 · băm tính lại trên máy dev = băm trace production (đúng ngày × miền × model)")
    for x in ds:
        b = bam(x["system"] + "\n<<<USER>>>\n" + x["user"])
        tr = x["trace"].get("runtime_prompt_sha256")
        n = len(x["system"] + "\n<<<USER>>>\n" + x["user"])
        x["bam"] = b
        ok = (b == x["sha_may_chu"] == tr) and n == x["trace"].get("runtime_prompt_chars")
        if not ok:
            hong("K0", f"{x['ngay']} {x['mien']} {x['model']} băm {b[:12]} · máy chủ {str(x['sha_may_chu'])[:12]} · trace {str(tr)[:12]}")
    p(f"   {sum(1 for x in ds if x['bam'] == x['trace'].get('runtime_prompt_sha256'))}/{len(ds)} khớp (băm + số ký tự)")

    # K1
    p("== K1 · ba model cùng ngày × miền nhận đúng một chuỗi")
    nhom = {}
    for x in ds:
        nhom.setdefault((x["ngay"], x["mien"]), []).append(x)
    for (ngay, mien), g in sorted(nhom.items()):
        bs = {y["bam"] for y in g}
        dong = f"   {ngay} {mien}: {len(g)} model · {len(bs)} chuỗi · {len(g[0]['system'] + g[0]['user'])} ký tự"
        p(dong)
        if len(bs) != 1 or len(g) != 3:
            hong("K1", f"{ngay} {mien}: {len(g)} model, {len(bs)} chuỗi")

    # K2
    p("== K2 · phần system + gói ngữ cảnh/bộ luật so với 06/12")
    systems = {x["system"] for x in ds}
    p(f"   phần system: {len(systems)} bản khác nhau trên {len(ds)} payload · {len(next(iter(systems)).splitlines())} dòng")
    if len(systems) != 1:
        hong("K2", f"phần system có {len(systems)} bản")

    def ctx(u: str) -> str:
        t = u[u.index(NEO_CONTEXT):] if NEO_CONTEXT in u else ""
        for th in THU:
            t = t.replace(th, "<THỨ>")
        return t
    for mien in ("MN", "MT", "MB"):
        goc = [x for x in ds if x["mien"] == mien and x["ngay"] == "2026-12-06"]
        if not goc:
            continue
        c0 = ctx(goc[0]["user"])
        khac = sorted({x["ngay"] for x in ds if x["mien"] == mien and ctx(x["user"]) != c0})
        p(f"   {mien}: gói ngữ cảnh + bộ luật {len(c0.splitlines())} dòng · ngày khác 06/12: {khac or 'không'}")
        if khac:
            hong("K2", f"{mien} gói ngữ cảnh khác 06/12 ở {khac}")
    mn = next(x for x in ds if x["mien"] == "MN")
    mb = next(x for x in ds if x["mien"] == "MB")
    them_mb = [d for d in ctx(mb["user"]).splitlines() if d not in ctx(mn["user"]).splitlines()]
    p(f"   dòng chỉ có ở gói MB (so MN): {len(them_mb)} — {' | '.join(d.strip()[:90] for d in them_mb)}")

    # K3–K10 theo từng ngày × miền (một model đại diện — K1 đã chứng minh ba model một chuỗi)
    dai_dien = {k: g[0] for k, g in nhom.items()}
    dem_khac_thu, dem_so, dem_so_lech, dem_thoi_diem, o_khac_thu = 0, 0, 0, [], []
    thieu_ngay_truoc, giai_db_du = [], []
    p("== K3–K10 · điều kiện · nguồn · thời điểm · từng con số (mỗi ngày × miền)")
    for (ngay, mien), x in sorted(dai_dien.items()):
        u = x["user"]
        thu = THU[ngay_obj(ngay).weekday()]
        dong = u.split("\n")
        p(f" ── {ngay} ({thu}) {mien}")
        # K3
        dai_hn = [s.strip() for s in dong[2].split(":", 1)[1].split(",")] if dong[2].startswith(f"## ĐÀI XỔ HÔM NAY ({mien}):") else []
        ok3 = (dong[0] == f"## NGÀY: {ngay} ({thu})" and dong[1] == f"## DỰ ĐOÁN CHO: {TEN_MIEN[mien]}"
               and {chuan(s, mien, ngay) for s in dai_hn} == dai_lich(mien, ngay))
        p(f"   K3 miền · thứ · đài: {'ĐẠT' if ok3 else 'LỆCH'} — {', '.join(dai_hn)} (lịch: {', '.join(sorted(dai_lich(mien, ngay)))})")
        if not ok3:
            hong("K3", f"{ngay} {mien}")
        # K4
        m = re.search(r"Số đuôi lô của ô này: (\d+) \((\d+) giải mỗi đài\)", u)
        mb_ = re.search(r"Nền b của ô này ≈ ([\d,]+)%", u)
        n_dung = len(dai_lich(mien, ngay)) * GIAI_MIEN[mien]
        ok4 = bool(m and mb_ and int(m.group(1)) == n_dung and int(m.group(2)) == GIAI_MIEN[mien] and mb_.group(1) == nen_b(n_dung))
        p(f"   K4 số đuôi · nền b: {'ĐẠT' if ok4 else 'LỆCH'} — {m.group(1) if m else '?'} đuôi · b {mb_.group(1) if mb_ else '?'}% "
          f"(tính lại {n_dung} · {nen_b(n_dung)}%)")
        if not ok4:
            hong("K4", f"{ngay} {mien}")
        # K5
        dk = next((d for d in dong if d.startswith("- Nguồn trong dữ liệu")), "")
        nguon = [(int(a), r, lg, d, int(k)) for a, r, lg, d, k in RE_NGUON.findall(dk)]
        d1 = (ngay_obj(ngay) - dt.timedelta(days=1)).isoformat()
        ok5 = {(r, lg) for _, r, lg, _, _ in nguon} == NGUON_DUNG[mien] and len(nguon) == len(NGUON_DUNG[mien])
        for _, r, lg, d, k in nguon:
            if d != (d1 if lg == "D-1" else ngay) or k != len(dai_lich(r, d)):
                ok5 = False
        khoi = tach_khoi_nguon(u)
        for kh in khoi:
            ten = {chuan(s, kh["mien"], kh["ngay"]) for s in kh["dai"]}
            if ten != dai_lich(kh["mien"], kh["ngay"]) or kh["k"] != len(kh["dai"]):
                ok5 = False
                hong("K5", f"{ngay} {mien} khối NGUỒN {kh['so']} đài {sorted(kh['dai'])} ≠ lịch {sorted(dai_lich(kh['mien'], kh['ngay']))}")
        if [(kh["so"], kh["mien"], kh["lag"], kh["ngay"], kh["k"]) for kh in khoi] != nguon:
            ok5 = False
        p(f"   K5 nguồn + độ trễ: {'ĐẠT' if ok5 else 'LỆCH'} — " + " · ".join(f"N{a} {r}({lg}) {d[5:]} {k} đài" for a, r, lg, d, k in nguon))
        if not ok5:
            hong("K5", f"{ngay} {mien} nguồn {nguon}")
        # K6
        han_in = re.search(r"hạn chốt dự đoán (\d\d:\d\d)", u)
        gio = sorted(str(y["trace"].get("timestamp", ""))[11:19] for y in nhom[(ngay, mien)])
        ok6 = bool(han_in and han_in.group(1) == HAN[mien] and gio and all(g < HAN[mien] + ":00" for g in gio if g))
        p(f"   K6 hạn chốt: {'ĐẠT' if ok6 else 'LỆCH'} — in {han_in.group(1) if han_in else '?'} · giờ gọi (trace) {gio[0] if gio else '?'}–{gio[-1] if gio else '?'}")
        if not ok6:
            hong("K6", f"{ngay} {mien}")
        # KN + KT
        so_o, lech_o, giai_dua = 0, [], set()
        for kh in khoi:
            for ten, giai in kh["dai"].items():
                g_db = db.get((kh["ngay"], kh["mien"], ten))
                if g_db is None:
                    lech_o.append(f"không có DB {kh['ngay']} {kh['mien']} {ten}")
                    continue
                n_db = sum(len(v) for v in g_db["giai"].values())
                giai_db_du.append(n_db == GIAI_MIEN[kh["mien"]])
                for gi, so in giai.items():
                    giai_dua.add((kh["mien"], gi))
                    so_o += len(so)
                    if so != g_db["giai"].get(gi):
                        lech_o.append(f"{kh['ngay']} {kh['mien']} {ten} {gi}: prompt {so} · DB {g_db['giai'].get(gi)}")
                    if kh["duoi"][ten].get(gi) != [s[-2:] for s in so]:
                        lech_o.append(f"{kh['ngay']} {ten} {gi}: đuôi in sai")
                if set(giai) != TAP_GIAI[kh["mien"]]:
                    lech_o.append(f"{kh['ngay']} {kh['mien']} {ten}: tập giải {sorted(giai)}")
                if kh["lag"] == "D":
                    ca = str(g_db.get("created_at") or "")
                    gio_goi = min(str(y["trace"].get("timestamp", "")) for y in nhom[(ngay, mien)])
                    ca_vn = ca[:19].replace("T", " ")
                    dem_thoi_diem.append((ngay, mien, kh["mien"], ten, ca_vn, gio_goi, ca_vn < gio_goi))
        dem_so += so_o
        dem_so_lech += len(lech_o)
        p(f"   KN từng con số nguồn: {'ĐẠT' if not lech_o else 'LỆCH'} — {so_o} số khớp DB đúng ngày · miền · đài · giải"
          + (f" · lệch {len(lech_o)}: {lech_o[:3]}" if lech_o else ""))
        if lech_o:
            hong("KN", f"{ngay} {mien} {lech_o[:3]}")
        # K7
        ls = doan(u, "🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY", ("## ",))
        ky, khac_thu, lech7, dai_ls = 0, [], [], None
        for d in ls:
            m = re.match(r"^  📋 (.+) \(\d+ kỳ gần nhất\):$", d)
            if m:
                dai_ls = m.group(1)
                continue
            m = re.match(r"^    (\d{4}-\d{2}-\d{2}): ĐB (\d+) → đuôi (\d+)(?: · G8 (\d+))?$", d)
            if m and dai_ls:
                ky += 1
                dd = m.group(1)
                if dd >= ngay:
                    hong("K7", f"{ngay} {mien} {dai_ls} kỳ {dd} không trước ngày đích")
                if ngay_obj(dd).weekday() != ngay_obj(ngay).weekday():
                    khac_thu.append(f"{dai_ls} {dd[5:]} ({THU[ngay_obj(dd).weekday()]})")
                g_db = db.get((dd, mien, dai_ls))
                if g_db is None or g_db["giai"].get("ĐB") != [m.group(2)] or (m.group(4) and g_db["giai"].get("G8") != [m.group(4)]):
                    lech7.append(f"{dai_ls} {dd}")
        dem_khac_thu += len(khac_thu)
        if khac_thu:
            o_khac_thu.append(f"{ngay[5:]} {mien}")
        p(f"   K7 lịch sử đài hôm nay: {ky} kỳ · trước ngày đích: ĐẠT · khớp DB: {'ĐẠT' if not lech7 else 'LỆCH ' + str(lech7)}"
          f" · kỳ KHÁC thứ: {len(khac_thu)}{' — ' + ', '.join(khac_thu) if khac_thu else ''}")
        if lech7:
            hong("K7", f"{ngay} {mien} {lech7}")
        # K8
        kq = doan(u, "📅 KẾT QUẢ NGÀY TRƯỚC", ("🏛️", "## "))
        m = re.match(r"📅 KẾT QUẢ NGÀY TRƯỚC \((\d{4}-\d{2}-\d{2})\):", kq[0]) if kq else None
        dai8, lech8 = [], []
        for d in kq[1:]:
            mm = re.match(r"^  (.+?): ĐB=(\d\d)(?:, G8=(\d\d))?$", d)
            if mm:
                dai8.append(mm.group(1))
                g_db = db.get((d1, mien, mm.group(1)))
                if g_db is None or g_db["giai"].get("ĐB", [""])[0][-2:] != mm.group(2) or (mm.group(3) and g_db["giai"].get("G8", [""])[0][-2:] != mm.group(3)):
                    lech8.append(mm.group(1))
        can = dai_lich(mien, d1)
        thieu = sorted(can - {chuan(s, mien, d1) for s in dai8})
        if thieu:
            thieu_ngay_truoc.append((ngay, mien, thieu, len(can)))
        ok8 = bool(m and m.group(1) == d1 and not lech8)
        p(f"   K8 kết quả ngày trước: ngày {'ĐẠT' if m and m.group(1) == d1 else 'LỆCH'} · khớp DB {'ĐẠT' if not lech8 else 'LỆCH'} · "
          f"{len(dai8)}/{len(can)} đài{' — THIẾU ' + ', '.join(thieu) if thieu else ''}")
        if not ok8:
            hong("K8", f"{ngay} {mien}")
        # K10
        cho_phep_d = ("## NGÀY:", "- Miền đích:", "- Nguồn trong dữ liệu", "⚠️ RÀNG BUỘC MIỀN")
        ro = []
        for i, d in enumerate(dong):
            for dd in re.findall(r"\d{4}-\d{2}-\d{2}", d):
                if dd > ngay:
                    ro.append(f"dòng {i + 1}: {dd}")
                elif dd == ngay and not d.startswith(cho_phep_d):
                    mk = RE_KHOI.match(d)
                    if not (mk and mk.group(3) == "D" and (mk.group(2), "D") in NGUON_DUNG[mien]):
                        ro.append(f"dòng {i + 1}: {d[:70]}")
        p(f"   K10 không rò ngày đích: {'ĐẠT' if not ro else 'LỆCH ' + str(ro[:3])}")
        if ro:
            hong("K10", f"{ngay} {mien} {ro[:3]}")

    p("")
    p(f"== KN tổng: {dem_so} số nguồn khớp DB · lệch {dem_so_lech} · tập giải đưa vào: MN/MT {sorted(TAP_GIAI['MN'])} · MB {sorted(TAP_GIAI['MB'])}")
    p(f"   DB có đủ giải (18 MN/MT · 27 MB) ở {sum(giai_db_du)}/{len(giai_db_du)} lượt đài-ngày nguồn ⇒ câu «Giải khác không đưa vào — "
      "giới hạn của dữ liệu» KHÔNG đúng sự thật: tập con do mã chọn (A-10 câu 1; gói sửa Q12 đã đóng ở FU-531 theo QD-101 «giữ như QD-094»)")
    p("== KT · thời điểm nguồn CÙNG NGÀY (dòng DB có trước giờ gọi):")
    for ngay, mien, rn, ten, ca, gg, ok in dem_thoi_diem:
        p(f"   {ngay} {mien} ← {rn}(D) {ten}: DB ghi {ca[11:19]} · gọi {gg[11:19]} · {'TRƯỚC' if ok else 'SAU — xem ghi chú'}")
        if not ok:
            hong("KT", f"{ngay} {mien} {rn} {ten} DB {ca} ≥ gọi {gg}")
    if dem_thoi_diem:
        cach = sorted(((dt.datetime.fromisoformat(gg[:19]) - dt.datetime.fromisoformat(ca[:19])).total_seconds(), n, m, rn, ten)
                      for n, m, rn, ten, ca, gg, _ in dem_thoi_diem)
        p(f"   {sum(1 for x in dem_thoi_diem if x[6])}/{len(dem_thoi_diem)} dòng nguồn cùng ngày có trước giờ gọi · sát nhất {cach[0][0]:.0f} giây "
          f"({cach[0][1]} {cach[0][2]} ← {cach[0][3]}(D) {cach[0][4]})")
    p("   (băm dump về sau = băm trace lúc gọi ⇒ dữ liệu cùng ngày lúc gọi ĐÃ đủ và giống hệt bản đọc về sau)")
    p(f"== K7 tổng: {dem_khac_thu} kỳ lịch sử KHÁC thứ ngày đích ở {len(o_khac_thu)}/{len(dai_dien)} ngày × miền ({', '.join(o_khac_thu)}) — "
      "tiêu đề ghi «theo thứ», YÊU CẦU mục 4 «FOCUS VÀO THỨ»; xảy ra khi một đài xổ HAI thứ trong tuần")
    p(f"== K8 tổng: {len(thieu_ngay_truoc)} ngày × miền thiếu đài ở «KẾT QUẢ NGÀY TRƯỚC»: "
      + "; ".join(f"{n} {m} thiếu {', '.join(t)} (in {c - len(t)}/{c} đài)" for n, m, t, c in thieu_ngay_truoc))

    # K11
    p("")
    p("== K11 · phần NỐI THÊM lúc gọi hãng (ngoài băm trace) — đọc từ mã trong kho")
    g = ma["gia_tri"]
    duoi = {"claude-opus-4-6": ("anthropic · cuối system", ma["duoi_anthropic"]),
            "gemini-2.5-flash": ("google · cuối system_instruction", ma["duoi_gemini"]),
            "gpt-oss-120b": ("openrouter · cuối user", ma["duoi_openrouter"])}
    for model, (noi, (so, chu)) in duoi.items():
        p(f"   {model:17s} {noi}: dòng {so} · {len(chu)} ký tự · «{chu.strip()}»")
        if not so or not chu:
            hong("K11", f"không tìm thấy câu đuôi {model}")
    ok_route = ("gpt-oss-120b" in (g.get("OPENROUTER_MODELS_SET") or set())
                and "claude-opus-4-6" not in (g.get("OPENROUTER_MODELS_SET") or set())
                and "gemini-2.5-flash" not in (g.get("OPENROUTER_MODELS_SET") or set()))
    p(f"   điều hướng: gpt-oss-120b ∈ OPENROUTER_MODELS_SET · claude-opus-4-6 / gemini-2.5-flash ∉ ⇒ gọi thẳng Anthropic / Google: "
      f"{'ĐẠT' if ok_route else 'LỆCH'}")
    ok_fb = "gemini-2.5-flash" not in (g.get("GOOGLE_OPENROUTER_FALLBACK") or {})
    p(f"   gemini-2.5-flash không có đường thay qua OpenRouter (GOOGLE_OPENROUTER_FALLBACK = {sorted(g.get('GOOGLE_OPENROUTER_FALLBACK') or {})}): "
      f"{'ĐẠT' if ok_fb else 'LỆCH'}")
    ok_pf = g.get("PHASE_FIRST_CONTRACT_MODELS") == set()
    p(f"   PHASE_FIRST_CONTRACT_MODELS = set() (dòng {ma['dong_phase_first']}) ⇒ nhánh sửa/bổ sung prompt theo hợp đồng pha KHÔNG chạy: "
      f"{'ĐẠT' if ok_pf else 'LỆCH'}")
    cm = g.get("MODEL_DISTRIBUTION_POLICY") or {}
    p(f"   nhãn MODEL_DISTRIBUTION_POLICY: " + " · ".join(f"{m}={cm.get(m)}" for m in MODELS)
      + f" — chỉ là NHÃN ghi vào vết (dùng ở dòng {', '.join(map(str, ma['dong_policy']))}), không điều khiển nội dung; nội dung kiểm bằng payload ở K0–K10")
    p(f"   gpt-oss-120b: không thuộc nhóm reasoning riêng ({'; '.join(f'dòng {a}: {b[:60]}' for a, b in ma['dong_reasoning'])}) · "
      f"max_tokens {'; '.join(f'dòng {a}' for a, _ in ma['dong_max_tok_oss'])} = 24576 · lượt 1: json_object + temperature 0 (lượt sau chỉ bỏ tham số, không đổi chữ)")
    p("   claude-opus-4-6: stream · temperature 0 (lỗi temperature ⇒ thử lại temperature 1, cùng chữ) · max_tokens 16384")
    p("   gemini-2.5-flash: temperature 0 · top_p 0,95 · top_k 40 · max_output_tokens 65536 · response_mime_type application/json")
    if not (ok_route and ok_fb and ok_pf):
        hong("K11", "điều hướng / đường thay / nhánh sửa prompt")
    p("   payload GỬI THẬT = chuỗi đã băm + câu đuôi (băm riêng, gồm cả câu đuôi):")
    for (ngay, mien), x in sorted(dai_dien.items()):
        cs = []
        for model, (_, (_, chu)) in duoi.items():
            if model == "gpt-oss-120b":
                gui = x["system"] + "\n<<<USER>>>\n" + x["user"] + chu
            else:
                gui = x["system"] + chu + "\n<<<USER>>>\n" + x["user"]
            cs.append(f"{model.split('-')[0]} {bam(gui)[:12]} ({len(gui)})")
        p(f"   {ngay} {mien}: băm trace {x['bam'][:12]} ({len(x['system'] + x['user']) + 12}) ⇒ " + " · ".join(cs))
    dau_o_nhiem = [c for c in ("win_rate", "hit_rate", "top", "boost", "avoid", "ưu tiên", "tỉ lệ") if any(c in chu.lower() for _, (_, chu) in duoi.values())]
    p(f"   câu đuôi chỉ là lệnh định dạng — không số, không dữ kiện, không dấu xếp hạng/ưu tiên: {'ĐẠT' if not dau_o_nhiem else 'LỆCH ' + str(dau_o_nhiem)}")
    if dau_o_nhiem:
        hong("K11", f"câu đuôi có {dau_o_nhiem}")

    # K12
    p("== K12 · 18 dấu khối QD-094 BỎ")
    gap = []
    for x in ds:
        toan = x["system"] + x["user"] + "".join(chu for _, (_, chu) in duoi.values())
        gap += [(x["ngay"], x["mien"], x["model"], n) for n in nhan_bo if n in toan]
    p(f"   {'ĐẠT — 0 dấu ở ' + str(len(ds)) + ' payload + câu đuôi' if not gap else 'LỆCH ' + str(gap[:5])}")
    if gap:
        hong("K12", str(gap[:5]))

    # K13 — lệch A-10 còn hay hết (dò cụm chữ; dòng theo payload đại diện mới nhất của từng miền)
    p("")
    p("== K13 · các lệch A-10 (MA_TRAN_A10.md 06/12) — CÒN / HẾT trên mọi payload (dòng = payload mới nhất, ưu tiên MN · system S / user U)")
    LECH = [
        ("M1", "CAO", "«CHỐT HẠ» bị ra lệnh", ["Đưa ra CHỐT HẠ rõ ràng", "Strength ≥ 8: CHỐT HẠ 1 SỐ", '"decision": "CHOT_HA"']),
        ("M1", "CAO", "… và bị cấm", ['KHÔNG "chắc chắn"/"chốt hạ"', 'KHÔNG dùng "chắc chắn", "chốt hạ"']),
        ("M2", "CAO", "thang Strength cộng điểm độ dày / nhiều đài", ["Trùng pha (nhiều đài báo cùng trục/biên): 0-2đ", "Độ dày đuôi giải phụ (≥3 lần:2"]),
        ("M2", "CAO", "… ngược «không có điểm thưởng»", ["KHÔNG có điểm thưởng"]),
        ("M3", "CAO", "ví dụ số phụ là đảo vị trí số chính", ["→ CHỐT HẠ: 64 (chính), 46 (phụ", '"secondary_number": "46"']),
        ("M3", "CAO", "… luật cấm biến thể", ["SỐ PHỤ không được là BIẾN THỂ"]),
        ("M4", "TB", "ba thang confidence ngược nhau", ["Nếu evidence mạnh chỉ cho 1 số → confidence = CAO", "HIGH: chỉ khi có ≥2 loại evidence độc lập"]),
        ("M5", "THẤP–TB", "«xác suất trúng CAO NHẤT»", ["có xác suất trúng lô CAO NHẤT"]),
        ("M6", "THẤP", "«pattern riêng» không câu rào", ["Phân tích pattern riêng của từng đài"]),
        ("M7", "TB", "Diversity / Recency không định nghĩa", ["Width > Diversity > Recency > Caution"]),
        ("M8", "THẤP", "trỏ numbers[0] không có trong JSON mẫu", ["numbers[0]"]),
        ("M9", "THẤP", "«BẮT BUỘC … parser bỏ qua nếu thiếu»", ["được parser bỏ qua nếu thiếu"]),
        ("M11", "THẤP", "ghi reasoning TRƯỚC JSON ↔ câu đuôi «chỉ JSON»", ["BẮT BUỘC ghi reasoning"]),
        ("M12", "THẤP", "GAN «chỉ là thông tin tham khảo» (câu QD-037 GIỮ)", ["GAN cao KHÔNG có nghĩa"]),
        ("M13", "THẤP", "«không chứa tỉ lệ thắng» ↔ trần %", ["không chứa tỉ lệ thắng", "Trần confidence cho MB: **52%**"]),
        ("M16", "THẤP", "«G8 từ TẤT CẢ đài» — MB không có G8", ["Đuôi Giải ĐB và G8 từ TẤT CẢ đài nguồn"]),
        ("C1-47", "VI_PHAM", "câu «giới hạn của dữ liệu» sai sự thật", ["Giải khác không đưa vào — giới hạn của dữ liệu"]),
        ("C1-DK", "THIEU", "nói ĐIỀU KIỆN có «giải nguồn» (system dòng 8 · YÊU CẦU mục 2)", ["giờ chốt · nền b)", "Đọc khối ĐIỀU KIỆN: miền · thứ · đài · giải nguồn"]),
        ("C1-MB", "nhiễu", "luật riêng MB in cả prompt MN/MT", ["MB: 1 đài/ngày (27 giải)", "nhóm no-token"], {"MN", "MT"}),
        ("C2-331", "THẤP", "«số mạnh phổ biến» (bộ số đã gỡ)", ["copy số mạnh phổ biến"]),
        ("C2-MB", "THIEU", "«MB mỏng hơn MN/MT 3-4 lần» — theo số đuôi lô chỉ 2–2,7 lần (MN) · 1,3–2 lần (MT)", ["mỏng hơn MN/MT 3-4 lần"], {"MB"}),
    ]
    for muc_l in LECH:
        ma_l, muc, mo_ta, cums = muc_l[:4]
        pham_vi = muc_l[4] if len(muc_l) > 4 else {"MN", "MT", "MB"}
        ap = [x for x in ds if x["mien"] in pham_vi]
        so_pl = sum(1 for x in ap if all(c in x["system"] + x["user"] for c in cums))
        moi = next((x for x in sorted(ap, key=lambda y: (y["ngay"], y["mien"] == "MN"), reverse=True)), ap[0])
        vt = []
        for c in cums:
            s = so_dong(moi["system"], c)
            u_ = so_dong(moi["user"], c)
            vt.append(("S" + ",".join(map(str, s)) if s else "") + ("U" + ",".join(map(str, u_)) if u_ else "") or "—")
        p(f"   {ma_l:6s} {muc:7s} {'CÒN' if so_pl == len(ap) else ('HẾT' if so_pl == 0 else 'MỘT PHẦN')} ({so_pl}/{len(ap)} payload "
          f"{'/'.join(sorted(pham_vi))}) · {mo_ta} · dòng ({moi['ngay'][5:]} {moi['mien']}): {' / '.join(vt)}")
    # khối ĐIỀU KIỆN thật có «giải nguồn» không — kiểm thẳng nội dung khối, không dò chữ
    def khoi_dk(u: str) -> str:
        return u.split("## ĐIỀU KIỆN", 1)[1].split("## DỮ LIỆU NGUỒN", 1)[0] if "## ĐIỀU KIỆN" in u else ""
    thieu_giai = sum(1 for x in ds if not re.search(r"\bG[1-8]\b|ĐB", khoi_dk(x["user"])))
    p(f"   C1-DK  THIEU   {'CÒN' if thieu_giai == len(ds) else 'HẾT/MỘT PHẦN'} ({thieu_giai}/{len(ds)} payload) · khối ĐIỀU KIỆN thật KHÔNG có danh sách giải nguồn "
      "(tập giải chỉ nằm ở system mục 7 dòng 47 + bộ luật §9)")
    # mục mới (không có trong A-10)
    hai_muc6 = sum(1 for x in ds if len(re.findall(r"^### 6\. ", x["system"] + "\n" + x["user"], re.M)) >= 2 and "(mục 6)" in x["user"])
    p(f"   MỚI-1  THẤP    {'CÒN' if hai_muc6 else 'HẾT'} ({hai_muc6}/{len(ds)} payload) · YÊU CẦU mục 6 trỏ «(mục 6)» trong khi có HAI mục «### 6.» "
      "(system: HỘI TỤ · bộ luật: XỬ LÝ BIẾN ĐỘNG) — chỉ khối ĐIỀU KIỆN ghi rõ «mục 6 phần phương pháp»")

    # K14 — điều kiện có căn cứ còn đủ
    p("")
    p("== K14 · điều kiện CÓ CĂN CỨ còn đủ (QD-094 GIỮ / THÊM — không bỏ cho prompt ngắn)")
    GIU = [
        ("dữ liệu nguồn (QD-094 GIỮ)", "## DỮ LIỆU NGUỒN:"),
        ("kết quả ngày trước (QD-094 GIỮ)", "📅 KẾT QUẢ NGÀY TRƯỚC"),
        ("lịch sử đài hôm nay (QD-094 GIỮ)", "🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY"),
        ("ràng buộc miền (QD-094 GIỮ)", "⚠️ RÀNG BUỘC MIỀN"),
        ("kỷ luật hình thức (QD-094 GIỮ)", "KỶ LUẬT HÌNH THỨC"),
        ("hợp đồng đầu ra (QD-094 GIỮ)", "MAIN-NUMBER OUTPUT CONTRACT"),
        ("trần confidence + không nói quá (QD-094 GIỮ)", "### 14. KHÔNG NÓI QUÁ"),
        ("khối ĐIỀU KIỆN (QD-094 THÊM)", "## ĐIỀU KIỆN (dữ kiện trung lập"),
        ("nền b có công thức (QD-094 THÊM)", "b = 1 − 0,99 mũ số đuôi lô"),
        ("độ trễ từng nguồn (QD-094 THÊM)", "D-1 = hôm qua · D = cùng ngày"),
        ("trạng thái bằng chứng 0/42 (QD-094 THÊM)", "0/42 chiến thuật khai thác được"),
        ("trạng thái bằng chứng 60,0% vs 60,4% (QD-094 THÊM)", "trúng 60,0% so với nền 60,4%"),
        ("hội tụ đã đo — không cộng điểm (V11030)", "26,5% so với nền 33,4%"),
        ("prompt không chứa số chọn sẵn", "không chứa số do hệ thống hay model khác chọn sẵn"),
    ]
    for ten, cum in GIU:
        co = sum(1 for x in ds if cum in x["system"] + x["user"])
        p(f"   {'CÒN' if co == len(ds) else 'THIẾU'} {co}/{len(ds)} · {ten}")
        if co != len(ds):
            hong("K14", f"{ten} chỉ có ở {co}/{len(ds)}")

    p("")
    if LOI:
        p(f"LỖI ({len(LOI)}):")
        for x in LOI:
            p("   " + x)
    p(f"KIEM_PAYLOAD_1512={'DAT' if not LOI else 'KHONG_DAT'}")
    ghi_an_toan(OUT, "\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if not LOI else 1


if __name__ == "__main__":
    sys.exit(main())
