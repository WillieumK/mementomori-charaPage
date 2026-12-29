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
OUT_COLLECTIONS = ROOT / "data" / "current_collections.json"
JST = timezone(timedelta(hours=9))
PLACEHOLDER_YEAR = 2099

ELEMENT_NAME = {1: "忧蓝", 2: "业红", 3: "苍翠", 4: "流金", 5: "天光", 6: "幽冥"}
# 秘仪属性列顺序按用户要求排列；去掉“值”字，“物魔防御穿透”写作“物魔防穿”
ATTR_COLUMNS = [
    ("伤害反弹", ("battle", 17)), ("吸血", ("battle", 18)), ("生命", ("battle", 1)),
    ("暴击强化", ("battle", 9)), ("物暴降低", ("battle", 10)), ("魔暴降低", ("battle", 11)),
    ("力量", ("base", 1)), ("战技", ("base", 2)), ("魔力", ("base", 3)), ("耐力", ("base", 4)),
    ("攻击力", ("battle", 2)), ("防御力", ("battle", 13)), ("物防", ("battle", 3)), ("魔防", ("battle", 4)),
    ("命中", ("battle", 5)), ("闪避", ("battle", 6)), ("暴击", ("battle", 7)), ("暴击抗性", ("battle", 8)),
    ("弱化命中", ("battle", 15)), ("弱化抵抗", ("battle", 16)),
    ("防御穿透", ("battle", 12)), ("物魔防穿", ("battle", 14)),
]
ATTR_COL_INDEX = {key: i for i, (_, key) in enumerate(ATTR_COLUMNS)}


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
            "element": int(row.get("ElementType") or 0),
            "start_raw": str(row.get("StartTimeFixJST") or ""),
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
    select_rows = load("GachaSelectListMB")
    stars = []
    for row in select_rows:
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

    # 当前卡池秘仪：按“每个角色 × 每条秘仪”生成一行，不合并同一角色的多条秘仪属性。
    # 每条秘仪用 CollectionLevel=3 的属性；第一个头像固定为当前卡池角色，其余头像为解锁所需角色。
    permanent_ids = {
        cid for cid, c in chars.items()
        if str(c.get("start_raw", "")).startswith("2020-01-01")
    }
    for rec in select_rows:
        if rec.get("GachaSelectListType") == 1:
            permanent_ids.update(rec.get("CharacterIdList") or [])

    levels = {}
    for rec in load("CharacterCollectionLevelMB"):
        if rec.get("CollectionLevel") == 3:
            levels[rec.get("CollectionId")] = rec

    coll_list = []
    for coll in load("CharacterCollectionMB"):
        required = [cid for cid in (coll.get("RequiredCharacterIds") or []) if cid]
        if not required or all(cid in permanent_ids for cid in required):
            continue
        has_dark_light = any((chars.get(cid) or {}).get("element") in (5, 6) for cid in required)
        attrs = set()
        rec = levels.get(coll.get("Id"))
        if rec:
            for item in rec.get("BaseParameterChangeInfos") or []:
                col = ATTR_COL_INDEX.get(("base", item.get("BaseParameterType")))
                if col is not None:
                    attrs.add(col)
            for item in rec.get("BattleParameterChangeInfos") or []:
                col = ATTR_COL_INDEX.get(("battle", item.get("BattleParameterType")))
                if col is not None:
                    attrs.add(col)
        coll_list.append({
            "id": coll.get("Id"),
            "name": text.get(coll.get("NameKey") or "", coll.get("Memo") or ""),
            "required": required,
            "has_dark_light": has_dark_light,
            "attrs": attrs,
        })
    coll_list.sort(key=lambda c: c["id"])

    order = []
    for cid in out["new"]["ids"] + out["rerun"]["ids"] + out["star"]["ids"]:
        if cid in chars and cid not in order:
            order.append(cid)
    coll_rows = []
    for cid in order:
        elem = chars[cid]["element"]
        for coll in coll_list:
            if cid not in coll["required"]:
                continue
            # 四色角色不获得需要天光/幽冥解锁的秘仪属性
            if elem not in (5, 6) and coll["has_dark_light"]:
                continue
            others = list(coll["required"])
            try:
                others.remove(cid)
            except ValueError:
                pass
            avatars = [cid] + others
            coll_rows.append({
                "char": cid,
                "name": coll["name"],
                "avatars": avatars[:4],
                "attrs": sorted(coll["attrs"]),
            })
    OUT_COLLECTIONS.write_text(
        json.dumps({"columns": [label for label, _ in ATTR_COLUMNS], "rows": coll_rows},
                   ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print("current_collections.json:", len(coll_rows), "rows")


if __name__ == "__main__":
    main()
