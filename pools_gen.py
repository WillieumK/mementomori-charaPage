# -*- coding: utf-8 -*-
"""从官方 MasterData 生成 data/current_pools.json（首页“卡池最新总览”用）。

规则与桌面工具 MementoPPT.py 保持一致：
- 新角色：CharacterMB.StartTimeFixJST，排除 2099 占位年份，按开始时间倒序
- 复刻：GachaCaseMB + GachaCaseUiMB.PickUpCharacterId，按角色历史第几次进 PU 池计数
- 星辰：GachaSelectListMB 中 GachaSelectListType=3，取 NewCharacterIdList
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MASTER_DIR = ROOT.parent.parent / "MasterData"
OUT = ROOT / "data" / "current_pools.json"
JST = timezone(timedelta(hours=9))
PLACEHOLDER_YEAR = 2099


def load(name):
    """本地有 MasterData 时优先本地（与 MementoPPT 桌面工具一致），否则走官方 CDN。"""
    fp = MASTER_DIR / name
    if fp.exists():
        with fp.open("r", encoding="utf-8") as f:
            return json.load(f)
    from skill_gen import load_official
    return load_official(name)


def parse_jst(value):
    if not value:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(value).strip(), fmt).replace(tzinfo=JST)
        except ValueError:
            pass
    return None


def iso(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S") if dt else ""


def main():
    now = datetime.now(JST)
    text = {r.get("StringKey"): r.get("Text") for r in load("TextResourceZhCnMB") if r.get("StringKey") is not None}
    chars = {}
    for row in load("CharacterMB"):
        cid = int(row["Id"])
        chars[cid] = {
            "id": cid,
            "name": text.get(row.get("NameKey") or "", "角色%d" % cid),
            "start": parse_jst(row.get("StartTimeFixJST")),
        }

    # 新角色（未来真实排期不纳入当前卡池）
    new_items = [c for c in chars.values()
                 if c["start"] is not None and c["start"].year < PLACEHOLDER_YEAR and c["start"] <= now]
    new_items.sort(key=lambda c: (c["start"], c["id"]), reverse=True)
    latest_new = new_items[0]["start"] if new_items else None
    new_latest = [c for c in new_items if c["start"] == latest_new]

    # PU / 复刻
    ui_map = {int(r["Id"]): r for r in load("GachaCaseUiMB") if r.get("Id") is not None}
    pu = []
    for row in load("GachaCaseMB"):
        ui = ui_map.get(row.get("GachaCaseUiId"))
        cid = int(ui.get("PickUpCharacterId") or 0) if ui else 0
        start = parse_jst(row.get("StartTimeFixJST"))
        if cid <= 0 or start is None or start.year <= 2020:
            continue
        pu.append({"case_id": int(row["Id"]), "cid": cid, "start": start})
    pu.sort(key=lambda e: (e["start"], e["case_id"]))
    counts = {}
    for e in pu:
        counts[e["cid"]] = counts.get(e["cid"], 0) + 1
        e["occurrence"] = counts[e["cid"]]
    reruns = [e for e in pu if e["start"] <= now and e["occurrence"] - 1 >= 1]
    reruns.sort(key=lambda e: (e["start"], e["case_id"]), reverse=True)
    latest_rerun = reruns[0]["start"] if reruns else None
    rerun_latest = [e for e in reruns if e["start"] == latest_rerun]
    rerun_top = reruns[:3]
    rerun_ids = [e["cid"] for e in rerun_top]
    rerun_names = []
    for e in rerun_latest:
        name = (chars.get(e["cid"]) or {}).get("name", "角色%d" % e["cid"])
        if name not in rerun_names:
            rerun_names.append(name)
    rerun_prev = (chars.get(reruns[1]["cid"]) or {}).get("name", "") if len(reruns) > 1 else ""
    rerun_upcoming = (chars.get(reruns[2]["cid"]) or {}).get("name", "") if len(reruns) > 2 else ""

    # 星辰池
    stars = []
    for row in load("GachaSelectListMB"):
        if int(row.get("GachaSelectListType") or 0) != 3:
            continue
        start = parse_jst(row.get("StartTimeFixJST"))
        ids = [int(v) for v in (row.get("NewCharacterIdList") or [])]
        if start is None or not ids:
            continue
        stars.append({"list_id": int(row["Id"]), "start": start, "ids": ids})
    stars.sort(key=lambda e: (e["start"], e["list_id"]), reverse=True)
    stars = [e for e in stars if e["start"] <= now]
    star_latest = stars[0] if stars else None
    star_names = []
    for cid in (star_latest["ids"] if star_latest else []):
        name = (chars.get(cid) or {}).get("name", "角色%d" % cid)
        star_names.append(name)

    out = {
        "generated_at": now.isoformat(timespec="seconds"),
        "new": {
            "start": iso(latest_new),
            "ids": [c["id"] for c in new_latest],
            "names": [c["name"] for c in new_latest],
        },
        "rerun": {
            "start": iso(latest_rerun),
            "ids": rerun_ids,
            "names": rerun_names,
            "prev": rerun_prev,
            "upcoming": rerun_upcoming,
        },
        "star": {
            "start": iso(star_latest["start"]) if star_latest else "",
            "ids": list(star_latest["ids"]) if star_latest else [],
            "names": star_names,
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("current_pools.json:", out["new"]["names"], "|", out["rerun"]["names"], "|", out["star"]["names"])


if __name__ == "__main__":
    main()
