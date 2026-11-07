# -*- coding: utf-8 -*-
"""snowflake 由来の JST 日時と証拠記載（日・時刻）の照合（7月分）。"""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path.home() / "workspace/matt_pocock_research/.scratch"
data = json.loads((BASE / "jul-integration/items.json").read_text(encoding="utf-8"))
JST = timezone(timedelta(hours=9))
EPOCH = 1288834974657

def snow_dt(sid):
    ms = (int(sid) >> 22) + EPOCH
    return datetime.fromtimestamp(ms / 1000, tz=JST)

mismatch, date_mismatch, edited_items = [], [], []
for it in data["items"]:
    if not it["time"]:
        # 対象外の要約行由来（時刻なし）は日付のみ照合
        dt = snow_dt(it["id"])
        if dt.strftime("%Y-%m-%d") != f"2026-07-{it['day']:02d}":
            date_mismatch.append((it["id"], it["day"], dt.strftime("%Y-%m-%d %H:%M"), "oos-no-time"))
        continue
    dt = snow_dt(it["id"])
    ev_date = f"2026-07-{it['day']:02d}"
    if it.get("edited"):
        edited_items.append((it["id"], ev_date, it["time"], dt.strftime("%Y-%m-%d %H:%M")))
        if dt.strftime("%Y-%m-%d") != ev_date:
            date_mismatch.append((it["id"], ev_date, it["time"], dt.strftime("%Y-%m-%d %H:%M"), "edited"))
        continue
    hh, mm = map(int, it["time"].split(":"))
    if dt.strftime("%Y-%m-%d") != ev_date or dt.hour != hh or dt.minute != mm:
        mismatch.append((it["id"], ev_date, it["time"], dt.strftime("%Y-%m-%d %H:%M"), it["browser_class"]))

print("非編集の日時不一致:", len(mismatch))
for x in mismatch: print("  ", x)
print("編集済み等の日付不一致:", len(date_mismatch))
for x in date_mismatch: print("  ", x)
print("編集済み一覧（証拠の日付/最終更新時刻 vs snowflake生成時刻）:")
for x in edited_items: print("  ", x)

ledger_ids = set()
for line in open(BASE.parent / "data/x-ledger.jsonl"):
    ledger_ids.add(json.loads(line)["id"])
inter = ledger_ids & {i["id"] for i in data["items"]}
print("既存台帳との重複:", inter if inter else "なし")
