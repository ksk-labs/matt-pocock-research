# -*- coding: utf-8 -*-
"""7月証拠ファイル3便をパースして items.json を作る。統合（2026年7月分）の作業用。
part1: 項目行は「- <ID> <HH:MM> <記述子>：<要旨>」、対象外は行内に混在（1語・絵文字のみ等）。
part2: 項目行は「- <HH:MM> <ID> <記述子>。<要旨>」、対象外は節末の「- 対象外:」行に ID 列挙。
part3: 項目行は part2 と同形式。対象外は要旨末尾の（対象外）標識（21〜30日）または節末行（31日）。
"""
import json, re
from pathlib import Path
from collections import Counter

BASE = Path.home() / "workspace/matt_pocock_research/.scratch"
OUT = BASE / "jul-integration"

items = []        # 全項目（browser_class: verified / oos / additional）
repost_notes = [] # リポスト記録行

def norm_part1_kind(desc):
    """part1 の記述子から (kind, self, addr) を返す。kind: post/quote/reply"""
    desc = desc.strip()
    if desc.startswith("自分宛て・引用付き返信"):
        return "quote", True, ""
    if desc.startswith("自分宛て・"):
        m = re.match(r"^自分宛て・(@.+?) 宛て返信", desc)
        if m:
            return "reply", False, m.group(1)
    if desc.startswith("自分宛て返信"):
        return "reply", True, ""
    if desc.startswith("引用付きオリジナル"):
        return "quote", False, ""
    if desc.startswith("引用付き返信"):
        m = re.search(r"（(@[^）]+?) 宛て", desc)
        return "reply", False, (m.group(1) if m else "")
    if desc.startswith("オリジナル"):
        return "post", False, ""
    m = re.match(r"^(@.+?) 宛て返信", desc)
    if m:
        return "reply", False, m.group(1)
    return "?", False, desc

# ---------- part1 ----------
text = (BASE / "jul-browser-evidence-part1.md").read_text(encoding="utf-8")
day = None
item_re1 = re.compile(r"^- (\d{19}) (\d{2}:\d{2})(（最終更新）)? ?(.+)$")
day_hdr1 = re.compile(r"^#{2,3} 7月(\d+)日（")
for line in text.splitlines():
    m = day_hdr1.match(line)
    if m:
        day = int(m.group(1)); continue
    if line.startswith("## ") or line.startswith("### "):
        day = None; continue
    if day is None:
        continue
    mi = item_re1.match(line)
    if mi:
        sid, time_s, ed_mark, rest = mi.groups()
        edited1 = bool(ed_mark)
        if "：" in rest:
            desc, gist = rest.split("：", 1)
        else:
            desc, gist = rest, ""
        kind, selfr, addr = norm_part1_kind(desc)
        items.append({"part": 1, "day": day, "id": sid, "time": time_s, "kind": kind,
                      "self": selfr, "addr": addr, "desc": desc.strip(), "gist": gist.strip(),
                      "browser_class": "verified", "edited": edited1})
        continue
    if line.startswith("- リポスト"):
        repost_notes.append({"part": 1, "day": day, "raw": line.strip()})

# ---------- part2 / part3 共通 ----------
def parse_timed(part, text, day_hdr_re, extra_section=None):
    day = None; section = None
    item_re = re.compile(r"^- (\d{2}:\d{2}) (\d{19}) (.+)$")
    for line in text.splitlines():
        m = day_hdr_re.match(line)
        if m:
            day = int(m.group(1)); section = "day"; continue
        if extra_section and extra_section.match(line):
            day = 29; section = "additional"; continue
        if line.startswith("## ") or line.startswith("### "):
            day = None; section = None; continue
        if day is None:
            continue
        mi = item_re.match(line)
        if mi:
            time_s, sid, rest = mi.groups()
            if "。" in rest:
                desc, gist = rest.split("。", 1)
            else:
                desc, gist = rest, ""
            desc = desc.strip(); gist = gist.strip()
            oos = gist.endswith("（対象外）") or desc.endswith("（対象外）")
            if gist.endswith("（対象外）"):
                gist = gist[: -len("（対象外）")].rstrip()
            # 種別の正規化
            if desc.startswith("返信（自分宛て"):
                kind, selfr = "reply", True
                am = re.search(r"自分宛て・(@[^）]+)", desc); addr = am.group(1) if am else ""
            elif desc.startswith("返信"):
                kind, selfr = "reply", False
                addr = desc[len("返信"):].strip()
            elif desc.startswith("自分宛て・引用"):
                kind, selfr = "quote", True
                addr = ""
            elif desc.startswith("自分宛て・"):
                kind, selfr = "reply", False
                am = re.search(r"(@\S+?) 宛て返信", desc); addr = am.group(1) if am else ""
            elif desc.startswith("自分宛て返信"):
                kind, selfr = "reply", True
                addr = desc[len("自分宛て返信"):].strip()
            elif desc.startswith("引用"):
                kind, selfr = "quote", False
                addr = desc[len("引用"):].strip()
            elif desc.startswith("オリジナル"):
                kind, selfr = "post", False; addr = ""
            else:
                kind, selfr, addr = "?", False, desc
            cls = "additional" if section == "additional" else ("oos" if oos else "verified")
            edited = ("編集済み" in desc) or ("最終更新" in desc)
            items.append({"part": part, "day": day, "id": sid, "time": time_s, "kind": kind,
                          "self": selfr, "addr": addr, "desc": desc, "gist": gist,
                          "browser_class": cls, "edited": edited})
            continue
        if line.startswith("- 対象外:") or line.startswith("- 対象外："):
            for sid in re.findall(r"\d{19}", line):
                items.append({"part": part, "day": day, "id": sid, "time": "", "kind": "reply",
                              "self": False, "addr": "", "desc": "対象外（ブラウザ分離）",
                              "gist": line.strip(), "browser_class": "oos", "edited": False})
            continue
        if line.startswith("- リポスト"):
            repost_notes.append({"part": part, "day": day, "raw": line.strip()})

text2 = (BASE / "jul-browser-evidence-part2.md").read_text(encoding="utf-8")
parse_timed(2, text2, re.compile(r"^## 7月(\d+)日（"))
# part2 のリポスト別掲節（項目行ではない）
for line in text2.splitlines():
    if re.match(r"^- 7月\d+日:", line) and "リポスト" not in line:
        pass
in_repost_sec = False
for line in text2.splitlines():
    if line.startswith("## リポスト別掲"):
        in_repost_sec = True; continue
    if line.startswith("## "):
        in_repost_sec = False
    if in_repost_sec and line.startswith("- "):
        repost_notes.append({"part": 2, "day": None, "raw": line.strip()})

text3 = (BASE / "jul-browser-evidence-part3.md").read_text(encoding="utf-8")
parse_timed(3, text3, re.compile(r"^#{2,3} 7月(\d+)日（"),
            extra_section=re.compile(r"^### 7月29日 追加項目14件"))

for it in items:
    if it["id"] == "2075106497176981692":  # 7月9日「コードは安い」。証拠ファイルの編集済み注記で明示
        it["edited"] = True

out = {"items": items, "repost_notes": repost_notes}
(OUT / "items.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

print("総項目:", len(items), "unique:", len({i['id'] for i in items}))
for part in (1, 2, 3):
    sub = [i for i in items if i["part"] == part]
    print(f"part{part}: total {len(sub)} / class:", dict(Counter(i['browser_class'] for i in sub)))
    print(f"  日別総数:", dict(sorted(Counter(i['day'] for i in sub).items())))
    print(f"  日別oos:", dict(sorted(Counter(i['day'] for i in sub if i['browser_class']=='oos').items())))
print("kind不明:", [(i['id'], i['desc']) for i in items if i['kind'] == '?'][:10])
print("リポスト記録行:", len(repost_notes))
for r in repost_notes: print("  ", r["part"], r["day"], r["raw"][:110])
