#!/usr/bin/env python3
"""調査の台帳（JSONL）の検証。取得の共通規約（docs/capture-conventions.md）の
スキーマを全チャンネルの台帳に適用する共通エンジン。

使い方: python3 scripts/check_x_ledger.py [台帳パス] [情報源パス] [--id-any] [--no-year-check]
省略時のパスはこのリポジトリの data/x-ledger.jsonl と data/sources.json。
id の形式はチャンネルごとに異なる：既定では数字の文字列（X の status ID）を
要求し、--id-any を付けると任意の文字列（URL やスラッグ）を許す。一意性は常に要求する。
日付の範囲チェックは X 遡行の範囲（2026 年のみ、当面の決定）に合わせたもので、
既定で有効。他チャンネルの台帳へ流用する場合は --no-year-check で無効にする。

検査する性質（docs/capture-conventions.md のスキーマが正）:
- 全行が JSON オブジェクトで、必須項目（id, date, kind, substantive,
  source_id, gist, links）を持つ。links の項目自体の欠落も FAIL とする
- id は数字の文字列で重複しない。date は実在する YYYY-MM-DD で、
  範囲チェックが有効な場合は 2026-01-01〜2026-12-31 の範囲内
- links は null（未確認）か、http(s) URL のリスト
- 実質的な投稿（substantive=true）は links が null であってはならず、
  source_id が情報源台帳に実在しなければならない
- 参照される source_id はすべて情報源台帳に実在する

故障ケース（自己テスト）: python3 scripts/check_x_ledger.py --self-test
検証器自体が壊れていないかを、検出すべき不正行（必須項目の欠落、id の重複、
2026 年の範囲外の日付、実質的な投稿の links=null、実在しない source_id 等）と
合格すべき正常行のケースで確認する。期待と異なる結果があれば終了コード 1。

終了コード: FAIL があれば 1、無ければ 0。実質的でない投稿の links=null は
未確認件数として数えて表示するが、FAIL にはしない。
"""
import json
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

REQUIRED = ["id", "date", "kind", "substantive", "source_id", "gist", "links"]
RANGE_START = date(2026, 1, 1)
RANGE_END = date(2026, 12, 31)


def validate(ledger_path: Path, sources_path: Path, id_any: bool = False,
             year_check: bool = True) -> tuple[list[str], int, int, int]:
    fails: list[str] = []
    source_ids: set[str] = set()
    try:
        raw_sources = json.loads(sources_path.read_text(encoding="utf-8"))["sources"]
        source_ids = {s["id"] for s in raw_sources if isinstance(s, dict) and s.get("id")}
        if not source_ids:
            fails.append("情報源台帳が空です（source_id の照合ができない）")
    except Exception as e:
        fails.append(f"情報源台帳が読めません: {e}")

    seen_ids: set[str] = set()
    total = 0
    substantive = 0
    pending_minor = 0

    for lineno, line in enumerate(ledger_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        total += 1
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            fails.append(f"L{lineno}: JSON として読めない ({e})")
            continue
        if not isinstance(r, dict):
            fails.append(f"L{lineno}: オブジェクトでない")
            continue
        missing = [k for k in REQUIRED if k not in r]
        if missing:
            fails.append(f"L{lineno}: 必須項目が無い: {', '.join(missing)}")
            continue
        rid = r["id"]
        if not (isinstance(rid, str) and rid) or (not id_any and not (isinstance(rid, str) and rid.isdigit())):
            fails.append(f"L{lineno}: id が数字の文字列でない: {rid!r}" if not id_any else f"L{lineno}: id が空でない文字列でない: {rid!r}")
        elif rid in seen_ids:
            fails.append(f"L{lineno}: id が重複している: {rid}")
        else:
            seen_ids.add(rid)
        parsed_date = None
        date_ok = isinstance(r["date"], str) and len(r["date"]) == 10 \
            and r["date"][4] == "-" and r["date"][7] == "-"
        if date_ok:
            try:
                parsed_date = datetime.strptime(r["date"], "%Y-%m-%d").date()
            except ValueError:
                date_ok = False
        if not date_ok:
            fails.append(f"L{lineno}: date が YYYY-MM-DD 形式の実在する日付でない: {r['date']!r}")
        elif year_check and parsed_date is not None and not (RANGE_START <= parsed_date <= RANGE_END):
            fails.append(f"L{lineno} (id={rid}): date が 2026 年の範囲外: {r['date']!r}")
        links = r["links"]
        if links is not None:
            if not isinstance(links, list) or not all(
                isinstance(u, str) and u.startswith(("http://", "https://")) for u in links
            ):
                fails.append(f"L{lineno} (id={rid}): links が URL のリストでない: {links!r}")
        if not isinstance(r["substantive"], bool):
            fails.append(f"L{lineno} (id={rid}): substantive が真偽値でない: {r['substantive']!r}")
        sid = r["source_id"]
        if sid is not None and source_ids and sid not in source_ids:
            fails.append(f"L{lineno} (id={rid}): source_id が情報源台帳に無い: {sid}")
        if r["substantive"] is True:
            substantive += 1
            if links is None:
                fails.append(f"L{lineno} (id={rid}): 実質的な投稿のリンク先が未確認 (links=null)")
            if sid is None:
                fails.append(f"L{lineno} (id={rid}): 実質的な投稿に source_id が無い")
        elif links is None:
            pending_minor += 1

    return fails, total, substantive, pending_minor


def run_self_test() -> int:
    base = {
        "id": "2000000000000000001",
        "date": "2026-01-15",
        "kind": "post",
        "substantive": True,
        "source_id": "src-1",
        "gist": "自己テスト用の正常な行",
        "links": [],
    }

    def row(**overrides):
        r = dict(base)
        r.update(overrides)
        return json.dumps(r, ensure_ascii=False)

    missing_links = dict(base)
    del missing_links["links"]

    cases: list[tuple[str, list[str], bool]] = [
        ("正常な実質的投稿（links=[]、source_id 実在）", [row()], False),
        ("正常な非実質的投稿（links=null）", [row(id="2000000000000000002", substantive=False, source_id=None, links=None)], False),
        ("リンク先 URL を持つ正常な行", [row(links=["https://example.com/a"])], False),
        ("必須項目 links の欠落", [json.dumps(missing_links, ensure_ascii=False)], True),
        ("id の重複", [row(), row()], True),
        ("id が数字でない", [row(id="abc")], True),
        ("2026 年より前の日付", [row(date="2025-12-31")], True),
        ("2026 年より後の日付", [row(date="2027-01-01")], True),
        ("実在しない日付", [row(date="2026-02-30")], True),
        ("実質的な投稿の links=null", [row(links=None)], True),
        ("実質的な投稿の source_id=null", [row(source_id=None)], True),
        ("source_id が情報源台帳に無い", [row(source_id="no-such-source")], True),
        ("links が URL のリストでない（文字列）", [row(links="https://example.com/a")], True),
        ("links の要素が URL でない", [row(links=["example.com/a"])], True),
        ("JSON として読めない行", ["{invalid json"], True),
        ("substantive が真偽値でない", [row(substantive="yes")], True),
    ]

    mismatches = 0
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sources_path = tmp / "sources.json"
        sources_path.write_text(json.dumps({"sources": [{"id": "src-1"}]}), encoding="utf-8")
        ledger_path = tmp / "ledger.jsonl"
        for name, lines, expect_fail in cases:
            ledger_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            fails, _, _, _ = validate(ledger_path, sources_path)
            got_fail = len(fails) > 0
            if got_fail == expect_fail:
                print(f"self-test OK: {name}（期待どおり{'検出' if expect_fail else '合格'}）")
            else:
                mismatches += 1
                print(f"self-test MISMATCH: {name}（期待={'検出' if expect_fail else '合格'}、実際={'検出' if got_fail else '合格'}）: {fails}")
    if mismatches:
        print(f"self-test FAIL: {mismatches} 件のケースで期待と異なる結果")
        return 1
    print(f"self-test OK: 全 {len(cases)} ケースが期待どおり")
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return run_self_test()
    root = Path(__file__).resolve().parent.parent
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    id_any = "--id-any" in sys.argv
    year_check = "--no-year-check" not in sys.argv
    ledger_path = Path(args[0]) if len(args) > 0 else root / "data" / "x-ledger.jsonl"
    sources_path = Path(args[1]) if len(args) > 1 else root / "data" / "sources.json"

    fails, total, substantive, pending_minor = validate(ledger_path, sources_path, id_any, year_check)

    print(f"台帳 {total} 件（実質的 {substantive} 件）")
    print(f"実質的でない投稿のリンク未確認: {pending_minor} 件")
    if fails:
        print(f"FAIL {len(fails)} 件:")
        for f in fails:
            print(" -", f)
        return 1
    print("OK: 検証を通った")
    return 0


if __name__ == "__main__":
    sys.exit(main())
