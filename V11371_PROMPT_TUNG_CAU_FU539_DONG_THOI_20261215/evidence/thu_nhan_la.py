# -*- coding: utf-8 -*-
"""Thử nhãn lạ / thiếu / sai hoa thường / khoảng trắng trên MÃ THẬT trong kho (không nối máy chủ, không DB, không AI).
Đi đúng ba chặng: scheduler._to_str (cắt văn bản từ scheduler.py) -> prediction_guard.apply_prediction_guard (hàm đọc DB thay giá trị đặt sẵn)
-> khối «Verdict weight» của main.generate_final_bundle (cắt văn bản, có .upper() ở main.py:10060). Chỉ in ra màn hình."""
import sys
import textwrap
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BE = Path(__file__).resolve().parents[4] / "web" / "backend"
sys.path.insert(0, str(BE))


def lay_to_str():
    s = (BE / "scheduler.py").read_text(encoding="utf-8")
    i = s.index("            def _to_str(val, default=''):\n")
    j = s.index("            strength_score = float(", i)
    ns = {}
    exec(compile(textwrap.dedent(s[i:j]), "scheduler.py:_to_str", "exec"), ns)
    dong = s[:i].count("\n") + 1
    return ns["_to_str"], dong


def lay_trong_so():
    src = (BE / "main.py").read_text(encoding="utf-8")
    a = src.index("def generate_final_bundle(")
    i = src.index("        # Verdict weight\n", a)
    j = src.index("        # Lane-aware fusion weights.", i)
    khoi = textwrap.dedent(src[i:j])
    ham = "def _tw(verdict, bt_info, wr_pct):\n" + textwrap.indent(khoi, "    ") + "    return verdict_weight\n"
    ns = {}
    exec(compile(ham, "main.py[Verdict weight]", "exec"), ns)
    k = src.index("verdict = (pred.get('verdict') or '').upper()", a)
    return ns["_tw"], src[:k].count("\n") + 1


def main():
    import prediction_guard as G
    to_str, d_ts = lay_to_str()
    tw, d_up = lay_trong_so()
    print(f"_to_str cắt từ scheduler.py:{d_ts} · dòng .upper() main.py:{d_up}")
    G.get_model_rolling_wr = lambda ai_model, target_region=None, days=14: 45.0
    G.get_region_backtest_coverage = lambda target_region: 50.0
    G.get_region_ev_score = lambda target_region: None
    G._get_min_strength_for_chot = lambda target_region=None: 6.0
    trung = {"v": []}
    G.get_existing_predictions_numbers = lambda date_str, target_region: trung["v"]

    CA = [
        ("hợp lệ CHOT_HA", {"decision": "CHOT_HA"}),
        ("hợp lệ CHOT", {"decision": "CHOT"}),
        ("hợp lệ SKIP", {"decision": "SKIP"}),
        ("hợp lệ BO_QUA", {"decision": "BO_QUA"}),
        ("viết thường chot_ha", {"decision": "chot_ha"}),
        ("hoa thường lẫn Chot_Ha", {"decision": "Chot_Ha"}),
        ("viết thường skip", {"decision": "skip"}),
        ("khoảng trắng đầu ' CHOT_HA'", {"decision": " CHOT_HA"}),
        ("khoảng trắng cuối 'CHOT_HA '", {"decision": "CHOT_HA "}),
        ("xuống dòng cuối 'CHOT_HA\\n'", {"decision": "CHOT_HA\n"}),
        ("có dấu CHỐT_HẠ", {"decision": "CHỐT_HẠ"}),
        ("dấu cách 'CHOT HA'", {"decision": "CHOT HA"}),
        ("gạch ngang CHOT-HA", {"decision": "CHOT-HA"}),
        ("lạ CHOT_1_SO", {"decision": "CHOT_1_SO"}),
        ("lạ DE_XUAT", {"decision": "DE_XUAT"}),
        ("lạ GỢI Ý", {"decision": "GỢI Ý"}),
        ("lạ CHON_CAN_THAN", {"decision": "CHON_CAN_THAN"}),
        ("rỗng ''", {"decision": ""}),
        ("None", {"decision": None}),
        ("thiếu khoá decision", {}),
        ("danh sách ['CHOT_HA']", {"decision": ["CHOT_HA"]}),
        ("danh sách ['CHOT_HA','SKIP']", {"decision": ["CHOT_HA", "SKIP"]}),
        ("số 1", {"decision": 1}),
        ("verdict là chuỗi 'CHOT_HA' (không phải object)", "CHOT_HA"),
    ]
    print("| ca | giá trị lưu (sau _to_str + guard) | guard soát Fix1/7? | CONV áp? | hệ số FINAL (WR 45%, strength 5,0) |")
    print("|---|---|---|---|---|")
    for ten, verdict in CA:
        try:
            gv = to_str(verdict.get("decision", "UNKNOWN"))
        except AttributeError as e:
            print(f"| {ten} | LỖI AttributeError: {e} | — | — | — |")
            continue
        trung["v"] = []
        v, _, canh, adj = G.apply_prediction_guard("claude-opus-4-6", "MN", "2026-12-14", ["64"], gv, "thu", strength_score=5.0)
        soat = "CÓ" if (v != gv or any("Guard" in c or "SKIP" in c for c in canh)) else "không"
        trung["v"] = ["64"] * 10
        _, _, _, adj2 = G.apply_prediction_guard("claude-opus-4-6", "MN", "2026-12-14", ["64"], gv, "thu", strength_score=7.0)
        hs = tw((v or "").upper(), {"bt_rate": 20}, 45.0)
        print(f"| {ten} | {v!r} | {soat} | {'CÓ ' + str(adj2) if adj2 else 'không'} | ×{hs} |")


if __name__ == "__main__":
    main()
