#!/usr/bin/env python3
"""Rebuild photos.js from the curated list + archive.js (selected-all extras).

Section order follows the pitch: Sound & yoga, Food, Drinks, Interiors & spaces,
Chefs & craft, People & table, Events & stage, DJ & sound, Details & products.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PJ = ROOT / "photos.js"
AJ = ROOT / "archive.js"

SECTORS = [
    {"id": "yoga", "name": "Breath, framed", "desc": "Yoga sessions I photographed — the practice was theirs, the framing mine."},
    {"id": "eat", "sub": "food", "name": "Food", "desc": "Plates, menus and signature dishes, shot in natural light."},
    {"id": "eat", "sub": "drink", "name": "In the glass", "desc": "Drinks and the small details around them — poured, garnished, shot close."},
    {"id": "space", "name": "Spaces, lived in", "desc": "Rooms with life in them — space, vibe and people in one frame."},
    {"id": "craft", "name": "At work", "desc": "Chefs, servers and the floor team — the work behind the room."},
    {"id": "people", "name": "At the table", "desc": "Guests and everyday moments, shot without posing."},
    {"id": "live", "name": "The room, live", "desc": "Stages, crowds and rooms at full energy — covered live."},
    {"id": "dj", "name": "Behind the decks", "desc": "Booth moments from sets I played, shot and covered."},
]

# Hand-arranged by vibe, 29 Dec (Chirag: sense it yourself, arrange by vibe).
SECTOR_OVERRIDES = {
    "sel-040.jpg": ("eat", "food"), "people-05.jpg": ("people", ""), "sel-087.jpg": ("people", ""),
    "sel-132.jpg": ("people", ""), "sel-005.jpg": ("live", ""), "sel-118.jpg": ("people", ""),
    "detail-01.jpg": ("eat", "food"), "detail-02.jpg": ("people", ""), "sel-046.jpg": ("eat", "drink"),
    "sel-098.jpg": ("space", ""), "sel-109.jpg": ("space", ""), "sel-122.jpg": ("space", ""), "sel-143.jpg": ("space", ""),
}
DROP_FILES = {"space-04.jpg"}  # same frame as sel-147 (people)

EAT_SUB = {
    "eat-01.jpg": "food", "eat-02.jpg": "drink", "eat-03.jpg": "drink", "eat-04.jpg": "drink",
    "eat-05.jpg": "food", "eat-06.jpg": "food", "eat-07.jpg": "food", "eat-08.jpg": "drink",
    "eat-09.jpg": "food", "eat-10.jpg": "food", "eat-11.jpg": "drink", "eat-12.jpg": "food",
    "eat-13.jpg": "food", "eat-14.jpg": "food", "eat-15.jpg": "food", "eat-16.jpg": "food",
    "eat-17.jpg": "food", "eat-18.jpg": "food", "eat-19.jpg": "food", "eat-20.jpg": "food",
}

PICK_ASSETS = {
    "wellness-02.jpg", "wellness-03.jpg", "wellness-05.jpg", "wellness-08.jpg", "wellness-11.jpg", "wellness-13.jpg",
    "eat-01.jpg", "eat-05.jpg", "eat-09.jpg", "eat-13.jpg", "eat-18.jpg", "eat-20.jpg",
    "eat-02.jpg", "eat-04.jpg", "eat-11.jpg",
    "space-02.jpg", "space-05.jpg", "space-07.jpg", "space-09.jpg", "space-10.jpg",
    "craft-01.jpg", "craft-02.jpg", "craft-03.jpg", "craft-04.jpg", "people-04.jpg",
    "people-01.jpg", "people-07.jpg", "people-08.jpg", "people-09.jpg", "people-10.jpg",
    "live-01.jpg", "live-02.jpg", "live-05.jpg", "live-06.jpg", "live-07.jpg", "live-08.jpg",
    "dj-01.jpg", "dj-02.jpg", "dj-03.jpg", "dj-04.jpg", "dj-05.jpg", "dj-06.jpg", "dj-07.jpg", "dj-08.jpg",
    "detail-01.jpg", "detail-02.jpg",
}

# (folder hint, original lowercase name)
PICK_ARCHIVE = {
    ("phones", "dsc03378.jpg"), ("phones", "dsc03758.jpg"), ("phones", "dsc03966.jpg"),
    ("phones", "dsc04808.jpg"), ("phones", "dsc05157.jpg"),
    ("phones", "23.jpg"), ("phones", "img_2442.jpg"), ("phones", "dsc07322.jpg"),
    ("phones", "blue pea prawn dumplings-2.jpg"),
    ("phones", "dsc00450.jpg"), ("phones", "dsc00451.jpg"), ("phones", "dsc05782.jpg"),
    ("phones", "grdr 2026-06-07 1619216a17572a738b.jpg"),
    ("phones", "202a5400.jpg"), ("phones", "dsc07507.jpg"), ("phones", "dsc08385.jpg"),
    ("phones", "fxn 2025-07-12 195155.447.jpg"),
    ("phones", "dsc07603.jpg"), ("phones", "dsc07594.jpg"), ("phones", "fxn 2026-11-29 143457667a8a8dc01a.jpg"),
    ("phones", "dsc07325.jpg"), ("phones", "fxn 2026-05-30 140710d3c11ef35b2a.jpg"),
    ("phones", "fxn 2026-09-29 16464297d95d785217.jpg"), ("phones", "img_1982.jpg"),
    ("phones", "dsc02860.jpg"), ("phones", "fxn 2026-04-13 164427c4142a11067f.jpg"),
    ("phones", "dsc08374.jpg"), ("phones", "dsc05719.jpg"),
    ("lento", "lento - cake post - 7.png"), ("lento", "dsc05782.jpg"), ("lento", "dsc08919.jpg"),
    ("lento", "dsc08978.jpg"), ("lento", "dsc09207.jpg"), ("lento", "dsc09224.jpg"),
    ("lento", "round up selects-6.jpg"),
    ("maushi", "dsc01168.jpg"), ("maushi", "dsc02544.jpg"), ("maushi", "dsc02009.jpg"),
    ("maushi", "dsc02580.jpg"), ("maushi", "dsc04866.jpg"), ("maushi", "dsc01964.jpg"),
    ("sage", "dsc00467.jpg"), ("sage", "dsc00639.jpg"), ("sage", "dsc00838.jpg"),
    ("tsuki", "dsc05653.jpg"), ("tsuki", "round up selects-2.jpg"), ("tsuki", "dsc02987.jpg"),
}

TITLES = {
    ("eat", "food"): "Food", ("eat", "drink"): "Drink", ("space", ""): "Interior",
    ("craft", ""): "In the kitchen", ("people", ""): "At the table", ("live", ""): "Live",
    ("dj", ""): "DJ set", ("detail", ""): "Detail", ("yoga", ""): "Yoga practice",
}
ALTS = {
    ("eat", "food"): "Food photograph", ("eat", "drink"): "Drinks photograph", ("space", ""): "Interior photograph",
    ("craft", ""): "Kitchen and craft photograph", ("people", ""): "People at the table photograph",
    ("live", ""): "Event photograph", ("dj", ""): "DJ set photograph", ("detail", ""): "Product detail photograph",
    ("yoga", ""): "Yoga and breathwork photograph",
}


def folder_tag(folder):
    f = folder.lower()
    if "phones" in f:
        return "phones"
    if "lento" in f:
        return "lento"
    if "maushi" in f:
        return "maushi"
    if "sage" in f:
        return "sage"
    if "tsuki" in f:
        return "tsuki"
    return "event"


def main():
    text = PJ.read_text()
    old_sectors = re.search(r"sectors:\s*\[(.*?)\],\s*photos", text, re.S).group(1)
    photos_txt = re.search(r"photos:\s*\[(.*?)\],\s*/\* group", text, re.S).group(1)
    links_txt = re.search(r"links:\s*\[(.*?)\]\s*\};", text, re.S).group(1)

    curated = []
    for line in photos_txt.strip().splitlines():
        line = line.strip().rstrip(",")
        if not line.startswith("{"):
            continue
        d = dict(re.findall(r'(\w+):\s*"([^"]*)"', line))
        r = re.search(r"ratio:\s*([\d.]+)", line)
        d["ratio"] = float(r.group(1))
        curated.append(d)

    # map sectors + subs + picks
    out = []
    for p in curated:
        sec = "yoga" if p["sector"] == "wellness" else p["sector"]
        if p["file"] in DROP_FILES:
            continue
        if p["file"] in SECTOR_OVERRIDES:
            sec, ov_sub = SECTOR_OVERRIDES[p["file"]]
        else:
            ov_sub = None
        o = {"file": p["file"], "ratio": p["ratio"], "sector": sec,
             "title": p["title"], "alt": p["alt"]}
        if sec == "eat":
            o["sub"] = ov_sub or EAT_SUB.get(p["file"], "food")
        if p["file"] in PICK_ASSETS:
            o["pick"] = True
        out.append(o)
    n_cur = len(out)

    # archive extras
    ajs = AJ.read_text()
    archive = json.loads(re.search(r"window\.ARCHIVE = (\[.*\]);", ajs, re.S).group(1))
    n_new = 0
    for a in archive:
        if not a["inMain"]:
            continue
        sec = "yoga" if a["sector"] == "wellness" else a["sector"]
        sub = a.get("sub", "") or ""
        if a["file"] in SECTOR_OVERRIDES:
            sec, ov_sub = SECTOR_OVERRIDES[a["file"]]
        else:
            ov_sub = None
        o = {"file": a["file"], "dir": "archive", "ratio": a["ratio"], "sector": sec,
             "title": TITLES.get((sec, sub), "Frame"),
             "alt": ALTS.get((sec, sub), "Photograph")}
        if sec == "eat":
            o["sub"] = ov_sub or sub or "food"
        if (folder_tag(a["folder"]), a["original"].lower()) in PICK_ARCHIVE:
            o["pick"] = True
        out.append(o)
        n_new += 1

    from collections import Counter
    cnt = Counter((p["sector"], p.get("sub", "")) for p in out)
    picks = Counter((p["sector"], p.get("sub", "")) for p in out if p.get("pick"))

    lines = []
    lines.append("/* ============================================================")
    lines.append("   CHIRAG ANAND — PORTFOLIO DATA")
    lines.append("   Built by src/build_site_data.py from the curated list + archive.js.")
    lines.append("   Section order: Sound & yoga, Food, Drinks & bar, Interiors & spaces,")
    lines.append("   Chefs & craft, People & table, Events & stage, DJ & sound, Details.")
    lines.append("   ============================================================ */")
    lines.append("")
    lines.append("window.PORTFOLIO = {")
    lines.append("")
    lines.append("  sectors: [")
    for i, s in enumerate(SECTORS):
        lines.append("    " + json.dumps(s, ensure_ascii=False) + ("," if i < len(SECTORS) - 1 else ""))
    lines.append("  ],")
    lines.append("")
    lines.append("  photos: [")
    for i, p in enumerate(out):
        parts = []
        for k in ("file", "dir", "ratio", "sector", "sub", "title", "alt"):
            if k in p:
                v = p[k]
                parts.append('%s: %s' % (k, v if isinstance(v, (int, float)) else '"%s"' % v.replace('"', '\\"')))
        if p.get("pick"):
            parts.append("pick: true")
        lines.append("    { " + ", ".join(parts) + " }" + ("," if i < len(out) - 1 else ""))
    lines.append("  ],")
    lines.append("")
    lines.append("  /* group: \"live\" | \"food\" | \"music\" */")
    lines.append("  links: [" + links_txt.rstrip() + "]")
    lines.append("};")
    PJ.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("photos.js written: curated", n_cur, "+ archive", n_new, "=", len(out))
    for s in SECTORS:
        k = (s["id"], s.get("sub", ""))
        print("  %-24s %3d  (picks %d)" % (s["name"], cnt.get(k, 0), picks.get(k, 0)))


if __name__ == "__main__":
    main()
