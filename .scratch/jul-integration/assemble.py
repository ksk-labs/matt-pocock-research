# -*- coding: utf-8 -*-
"""統合（X 遡行2026年7月分）の組み立て。
items.json + annotations-part{1,2,3}.json から台帳行と情報源エントリを生成し、
検証用の中間ファイル（rows.json / new_sources.json / excluded.json）へ出す。"""
import json, re, sys
from pathlib import Path
from datetime import datetime, timezone, timedelta

BASE = Path.home() / "workspace/matt_pocock_research"
SCR = BASE / ".scratch/jul-integration"
BATCH = "X 遡行 2026 年 7 月分の最終確定分"
VERIFIED_ON = "2026-11-07"
MEDIA_NOTE = f"リンク／メディア付きだが、完全な URL は未確認（個別ページで確認、2026-11-06〜07。{BATCH}）"
TIME_OVERRIDE = {"2077278327962755147": "15:25"}  # snowflake 照合で証拠の転記誤りと判断し snowflake の時刻を採用（詳細は網羅表）
POLL_NOTES = {
    "2077081524474630227": "投票投稿（選択肢は /wayfinder／/grill-me／/grill-with-docs／🍿、3,212票、最終結果は /wayfinder 25.9%／/grill-me 23%／/grill-with-docs 32.9%／🍿 18.2%）",
}
JST = timezone(timedelta(hours=9))
EPOCH = 1288834974657

def snow_hhmm(sid):
    ms = (int(sid) >> 22) + EPOCH
    return datetime.fromtimestamp(ms / 1000, tz=JST).strftime("%H:%M")

data = json.loads((SCR / "items.json").read_text(encoding="utf-8"))
items = {i["id"]: i for i in data["items"]}

ann, oos_j = {}, {}
for p in (1, 2, 3):
    a = json.loads((SCR / f"annotations-part{p}.json").read_text(encoding="utf-8"))
    ann.update(a["annotations"])
    oos_j.update(a["oos_judgments"])

# 第1便は対象外が項目行に混在するため、振り分けは注釈ファイル側の所属で決める
assert not (set(ann) & set(oos_j)), "annotations と oos_judgments の重複"
pool = {sid: items[sid] for sid in ann}
oos_items = {sid: items[sid] for sid in oos_j}

missing = [i for i in pool if i not in ann]
missing_oos = [i for i in oos_items if i not in oos_j]
if missing or missing_oos:
    print("注釈欠落:", missing, missing_oos); sys.exit(1)

ov_path = SCR / "overrides.json"
if ov_path.exists():
    overrides = json.loads(ov_path.read_text(encoding="utf-8"))
    for sid, ov in overrides.items():
        if sid in ann:
            ann[sid]["decision"] = ov["decision"]
            if "slug" in ov: ann[sid]["slug"] = ov["slug"]
            if "reason" in ov: ann[sid]["reason"] = ov["reason"]
            ann[sid]["_override_why"] = ov["why"]
        elif sid in oos_j:
            oos_j[sid]["decision"] = ov["decision"]
            if "reason" in ov: oos_j[sid]["reason"] = ov["reason"]
            oos_j[sid]["_override_why"] = ov["why"]

existing_sources = json.loads((BASE / "data/sources.json").read_text(encoding="utf-8"))["sources"]
existing_ids = {s["id"] for s in existing_sources}

KIND_JP = {"post": "投稿", "reply": "返信", "quote": "引用"}
TYPE_JP = {"post": "本人のX（投稿）", "reply": "本人のX（返信）", "quote": "本人のX（引用）"}

def cleanup_gist(g):
    """証拠要旨の作業注記（語数・境界）を台帳要旨の形へ整える。文脈・留保の注記は保持する。"""
    def repl(m):
        inner = m.group(1)
        if re.fullmatch(r"約?\d+語・境界", inner) or re.fullmatch(r"約?\d+語", inner) or inner == "境界":
            return ""
        mm = re.match(r"^約?\d+語・境界。(.*)$", inner)
        if mm: return f"（{mm.group(1)}）"
        mm = re.match(r"^境界。(.*)$", inner)
        if mm: return f"（{mm.group(1)}）"
        return m.group(0)
    g = re.sub(r"（([^（）]*)）", repl, g)
    g = re.sub(r"\s+", " ", g).strip()
    return g

def headline(gist_body):
    first = gist_body.split("。")[0]
    h = first if len(first) >= 8 else gist_body.rstrip("。")
    if len(h) > 36:
        h = h[:36] + "…"
    return h

def build_row(sid, it, decision, slug, links_a, links_desc=""):
    day = it["day"]
    date = f"2026-07-{day:02d}"
    kind = it["kind"]
    time_s = TIME_OVERRIDE.get(sid, it["time"]) or snow_hhmm(sid)
    edited = bool(it.get("edited"))
    self_reply = bool(it.get("self"))
    body = cleanup_gist(it["gist"])
    if kind == "reply" and self_reply:
        gist = "自分宛ての返信。" + body
    elif kind == "reply":
        gist = f"{it['addr']} への返信。" + body
    else:
        gist = body
    row = {"id": sid, "date": date, "kind": kind}
    source = None
    if decision == "substantive":
        source_id = f"x-{slug}-2026-07-{day:02d}"
        assert source_id not in existing_ids, f"slug 重複（既存）: {source_id}"
        row["substantive"] = True
        row["source_id"] = source_id
    else:
        row["substantive"] = False
        row["source_id"] = None
    row["gist"] = gist
    if sid in POLL_NOTES:
        row["links"] = []
        row["link_note"] = POLL_NOTES[sid]
        link_tail = "リンクなし"
    elif links_a == "media":
        row["links"] = []
        row["link_note"] = MEDIA_NOTE
        link_tail = "リンク／メディアの完全な URL は未確認（台帳の link_note に記録）"
    elif isinstance(links_a, list):
        row["links"] = links_a
        row["link_note"] = f"カードのリンク先（{links_desc}）を記録した"
        link_tail = "リンク先は台帳の links に記録した"
    else:
        row["links"] = []
        link_tail = "リンクなし"
    row["_time"] = time_s; row["_edited"] = edited; row["_self"] = self_reply; row["_body"] = body
    if decision == "substantive":
        if edited:
            seg1 = f"2026-07-{day:02d} X 画面の表示時刻{time_s}（編集済み。表示時刻は snowflake 由来の生成時刻と分単位で一致し、最終更新時刻であるかは未確認。元の時刻は表示されず）の{KIND_JP[kind]}"
        else:
            seg1 = f"2026-07-{day:02d} {time_s} の{KIND_JP[kind]}"
        note_body = ("自分の投稿への返信。" + body) if (kind == "reply" and self_reply) else gist
        note = f"{seg1}。{note_body}{'。' if not note_body.endswith(('。','…','!','?','！','？')) else ''}個別ページで ID・時刻・全文を確認（2026-11-06〜07、{BATCH}）。{link_tail}"
        source = {"grade": 1, "id": row["source_id"], "note": note,
                  "title": f"X {KIND_JP[kind]}：{headline(body)}", "type": TYPE_JP[kind],
                  "url": f"https://x.com/mattpocockuk/status/{sid}", "verified_on": VERIFIED_ON,
                  "_day": day, "_time": time_s}
    return row, source

rows, sources, excluded = [], [], []
for sid, it in pool.items():
    a = ann[sid]
    if a["decision"] == "exclude":
        excluded.append({"id": sid, "day": it["day"], "reason": a.get("reason", ""), "gist": it["gist"], "origin": "pool"})
        continue
    row, source = build_row(sid, it, a["decision"], a.get("slug"), a.get("links", "none"), a.get("links_desc", ""))
    rows.append(row)
    if source: sources.append(source)

for sid, j in oos_j.items():
    if j["decision"] == "include-minor":
        it = oos_items[sid]
        row, _ = build_row(sid, it, "minor", None, j.get("links", "none"))
        rows.append(row)
    else:
        excluded.append({"id": sid, "day": oos_items[sid]["day"], "reason": j.get("reason", ""), "gist": oos_items[sid]["gist"], "origin": "browser-oos"})

rows.sort(key=lambda r: (r["date"], r["_time"], r["id"]))
sources.sort(key=lambda s: (s["_day"], s["_time"], s["id"]))
new_source_ids = [s["id"] for s in sources]
assert len(new_source_ids) == len(set(new_source_ids)), "slug 重複（バッチ内）"

(SCR / "rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(SCR / "new_sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=1), encoding="utf-8")
(SCR / "excluded.json").write_text(json.dumps(excluded, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"台帳行: {len(rows)}（実質的 {sum(r['substantive'] for r in rows)}） / 情報源: {len(sources)} / 除外: {len(excluded)}（うちブラウザ対象外 {sum(1 for e in excluded if e['origin']=='browser-oos')}）")
from collections import Counter
print("日別台帳行:", dict(sorted(Counter(r['date'] for r in rows).items())))
print("除外一覧:")
for e in excluded: print("  ", e["id"], "7/" + str(e["day"]), e["origin"], e["reason"][:60])
