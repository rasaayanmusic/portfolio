#!/usr/bin/env python3
"""Process every non-modeling image in Selected All into assets/archive/ and
write archive.js (used by review.html). Curated duplicates already in assets/
are skipped; everything else is resized and catalogued with a sector guess.

Run:  python3 src/build_archive.py
"""
import json, pathlib, re, sys, hashlib
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path("/Users/rasaayan/Pictures/SHOOTS/EXPORTS/Selected All")
ASSETS = ROOT / "assets"
OUT = ASSETS / "archive"
OUT.mkdir(parents=True, exist_ok=True)

MAX_EDGE = 1800
QUALITY = 80

# ---------------------------------------------------------------- sectors
# phone-gallery classification, from the numbered contact sheets
PHONE = {
    "202a5400.jpg": ("space", ""), "202a5459.jpg": ("space", ""),
    "202a5547-edit.jpg": ("space", ""), "202a5626.jpg": ("space", ""),
    "23.jpg": ("eat", "food"), "dsc00141.jpg": ("eat", "food"),
    "dsc00450.jpg": ("eat", "drink"), "dsc00451.jpg": ("eat", "drink"),
    "dsc00453.jpg": ("eat", "drink"), "dsc00680.jpg": ("people", ""),
    "dsc00682.jpg": ("people", ""), "dsc00698.jpg": ("people", ""),
    "dsc01174.jpg": ("live", ""), "dsc02604.jpg": ("eat", "food"),
    "dsc02706.jpg": ("live", ""), "dsc02860.jpg": ("live", ""),
    "dsc03220.jpg": ("live", ""), "dsc03302.jpg": ("live", ""),
    "dsc03348.jpg": ("live", ""), "dsc03378.jpg": ("wellness", ""),
    "dsc03531.jpg": ("wellness", ""), "dsc03758.jpg": ("wellness", ""),
    "dsc03848.jpg": ("wellness", ""), "dsc03966.jpg": ("wellness", ""),
    "dsc04536.jpg": ("wellness", ""), "dsc04552.jpg": ("wellness", ""),
    "dsc04737.jpg": ("wellness", ""), "dsc04755.jpg": ("wellness", ""),
    "dsc04789.jpg": ("wellness", ""), "dsc04808.jpg": ("wellness", ""),
    "dsc04891.jpg": ("wellness", ""), "dsc04892.jpg": ("wellness", ""),
    "dsc04902.jpg": ("wellness", ""), "dsc04906.jpg": ("wellness", ""),
    "dsc04966.jpg": ("wellness", ""), "dsc04989.jpg": ("wellness", ""),
    "dsc05008.jpg": ("wellness", ""), "dsc05016.jpg": ("wellness", ""),
    "dsc05020.jpg": ("wellness", ""), "dsc05034.jpg": ("wellness", ""),
    "dsc05120.jpg": ("wellness", ""), "dsc05142.jpg": ("wellness", ""),
    "dsc05157.jpg": ("wellness", ""), "dsc05175.jpg": ("wellness", ""),
    "dsc06606.jpg": ("dj", ""), "dsc06611.jpg": ("dj", ""),
    "dsc07322.jpg": ("eat", "food"), "dsc07324.jpg": ("eat", "food"),
    "dsc07325.jpg": ("people", ""), "dsc07328.jpg": ("people", ""),
    "dsc07507.jpg": ("space", ""), "dsc07509.jpg": ("space", ""),
    "dsc07594.jpg": ("craft", ""), "dsc07603.jpg": ("craft", ""),
    "dsc07613.jpg": ("craft", ""), "dsc07631.jpg": ("craft", ""),
    "dsc08050.jpg": ("people", ""), "dsc08057.jpg": ("craft", ""),
    "dsc08374.jpg": ("detail", ""), "dsc08385.jpg": ("space", ""),
    "dsc08410.jpg": ("eat", "drink"), "dsc08762.jpg": ("eat", "food"),
    "dsc08764.jpg": ("eat", "food"), "file – 2026-01-15t16:07:01.jpeg": ("people", ""),
    "img_1841.jpg": ("eat", "food"), "img_1982.jpg": ("people", ""),
    "img_2439.jpg": ("eat", "food"), "img_2441.jpg": ("eat", "food"),
    "img_2442.jpg": ("eat", "food"), "img_2443.jpg": ("eat", "food"),
    "img_3130.jpg": ("eat", "food"), "img_3133.jpg": ("eat", "drink"),
    "img_3148.jpg": ("eat", "food"), "img_3156.jpg": ("eat", "food"),
    "img_3166.jpg": ("eat", "food"), "img_3196.jpg": ("eat", "food"),
    "img_4441.jpg": ("people", ""), "lento - cake post - 7.png": ("eat", "food"),
    "lento - cake post - 8.png": ("eat", "food"), "lento_july2026_sos-1724.jpeg": ("eat", "food"),
    "npp03538.jpeg": ("live", ""),
    "tsuki - japanese selection carousel - 2.png": ("eat", "food"),
    "tsuki - japanese selection carousel - 34.png": ("eat", "food"),
    "tsuki - japanese selection carousel 2.png": ("eat", "food"),
    "tsuki - japanese selection carousel 3.png": ("eat", "food"),
    "tsuki assorted nv dimsums-01.png": ("eat", "food"),
    "tsuki assorted veg dimsums-01.png": ("eat", "food"),
    "tsuki new mocktails july 2026 - 5.png": ("eat", "drink"),
    "tsuki sake collection-03.png": ("eat", "drink"),
    "tsuki sake collection-05.png": ("eat", "drink"),
    "blue pea prawn dumplings-2.jpg": ("eat", "food"),
    "fxn 2025-06-28 214201.101.jpg": ("space", ""),
    "fxn 2025-07-12 195155.447.jpg": ("space", ""),
    "fxn 2025-07-12 201457.682.jpg": ("space", ""),
    "fxn 2025-07-13 200531.412.jpg": ("space", ""),
    "fxn 2025-07-19 221237.202.jpg": ("craft", ""),
    "fxn 2025-07-19 225827.460.jpg": ("space", ""),
    "fxn 2025-08-01 230136.252.jpg": ("space", ""),
    "fxn 2026-01-16 134400.360.jpg": ("eat", "food"),
    "fxn 2026-01-30 221843.573.jpg": ("craft", ""),
    "fxn 2026-02-01 144555.644.jpg": ("people", ""),
    "fxn 2026-02-01 144629.463.jpg": ("people", ""),
    "fxn 2026-02-01 145715.741.jpg": ("people", ""),
    "fxn 2026-02-01 150844.879.jpg": ("people", ""),
    "fxn 2026-02-01 154312.382.jpg": ("craft", ""),
    "fxn 2026-03-28 143245b5ade756bea2.jpg": ("craft", ""),
    "fxn 2026-04-01 22575744db4a686317.jpg": ("craft", ""),
    "fxn 2026-04-13 151305dad93c7d157b.jpg": ("people", ""),
    "fxn 2026-04-13 1531072a842e6b865c.jpg": ("people", ""),
    "fxn 2026-04-13 153247b64bcac111e9.jpg": ("people", ""),
    "fxn 2026-04-13 160616332461a27f05.jpg": ("live", ""),
    "fxn 2026-04-13 161656fd1717390a02.jpg": ("live", ""),
    "fxn 2026-04-13 164427c4142a11067f.jpg": ("live", ""),
    "fxn 2026-04-13 164501dffb7b392fbd.jpg": ("live", ""),
    "fxn 2026-04-13 164511eab33e6168a8.jpg": ("live", ""),
    "fxn 2026-04-18 15384604ecc91a36ca.jpg": ("detail", ""),
    "fxn 2026-05-10 224147e8b278be92e0.jpg": ("space", ""),
    "fxn 2026-05-10 23380568e122799c5f.jpg": ("people", ""),
    "fxn 2026-05-26 125713a1be61532468.jpg": ("people", ""),
    "fxn 2026-05-26 1334214d48db113dae.jpg": ("people", ""),
    "fxn 2026-05-26 162904f1f27c6df989.jpg": ("eat", "food"),
    "fxn 2026-05-26 1630112964a7c46440.jpg": ("space", ""),
    "fxn 2026-05-28 15241891714e6d21cf.jpg": ("people", ""),
    "fxn 2026-05-30 140710d3c11ef35b2a.jpg": ("people", ""),
    "fxn 2026-05-30 141956f4b15a805d3e.jpg": ("people", ""),
    "fxn 2026-05-31 1459105723b6129a92.jpg": ("people", ""),
    "fxn 2026-05-31 1501138ff5d90c82cf.jpg": ("detail", ""),
    "fxn 2026-05-31 1508552e3782f4c49e.jpg": ("people", ""),
    "fxn 2026-06-01 1445379b271fab1658.jpg": ("people", ""),
    "fxn 2026-06-03 16410301642ae2c130.jpg": ("people", ""),
    "fxn 2026-06-04 1647019920090d46e5.jpg": ("people", ""),
    "fxn 2026-06-13 214500784e705ef04b.jpg": ("space", ""),
    "fxn 2026-06-27 2157311a8324463feb.jpg": ("space", ""),
    "fxn 2026-09-29 16464297d95d785217.jpg": ("people", ""),
    "fxn 2026-09-29 173354700b4ff4c9aa.jpg": ("people", ""),
    "fxn 2026-10-02 153700ed45ab5af137.jpg": ("live", ""),
    "fxn 2026-10-03 141547abd26920d57f.jpg": ("craft", ""),
    "fxn 2026-10-03 15263610dff98b4bda.jpg": ("people", ""),
    "fxn 2026-10-04 161444c2c9f69dba01.jpg": ("people", ""),
    "fxn 2026-10-04 1641323224a21348a2.jpg": ("detail", ""),
    "fxn 2026-10-04 16500062582e404af5.jpg": ("people", ""),
    "fxn 2026-10-25 1507238938ab835831.jpg": ("people", ""),
    "fxn 2026-11-20 145740270e63e17c04.jpg": ("people", ""),
    "fxn 2026-11-27 230613f2e4c4b89e22.jpg": ("live", ""),
    "fxn 2026-11-29 142719055377d8c6dc.jpg": ("people", ""),
    "fxn 2026-11-29 143457667a8a8dc01a.jpg": ("craft", ""),
    "fxn 2026-11-29 143503200f571e9321.jpg": ("craft", ""),
    "fxn 2026-11-29 14351448d771c7ef58.jpg": ("eat", "drink"),
    "fxn 2026-11-29 153602d80131ebae2c.jpg": ("people", ""),
    "grdr 2026-06-07 1556440ec142067ff6.jpg": ("craft", ""),
    "grdr 2026-06-07 161905ff534deb86f5.jpg": ("eat", "drink"),
    "grdr 2026-06-07 1619216a17572a738b.jpg": ("eat", "drink"),
    "grdr 2026-06-07 162929842a839f1cdf.jpg": ("craft", ""),
    "grdr 2026-06-08 144920d5bceec7880d.jpg": ("people", ""),
    "grdr 2026-06-12 231433f4273c7a5347.jpg": ("people", ""),
    "grdr 2026-10-02 1656545b9abd2abce6.jpg": ("people", ""),
    "yana-3.jpg": ("live", ""),
}

LENTO = {
    "dsc05719.jpg": ("eat", "food"), "dsc05744.jpg": ("eat", "food"),
    "dsc05782.jpg": ("eat", "drink"), "dsc05800.jpg": ("eat", "food"),
    "dsc05815.jpg": ("eat", "food"), "dsc09207.jpg": ("craft", ""),
    "dsc09224.jpg": ("people", ""), "dsc09240.jpg": ("people", ""),
    "dsc09294.jpg": ("detail", ""), "dsc09305.jpg": ("people", ""),
    "dsc09308.jpg": ("people", ""), "dsc09319.jpg": ("people", ""),
    "dsc09321.jpg": ("people", ""), "jack fruit puffs-2.jpg": ("eat", "food"),
    "people::vibe:lento.jpg": ("people", ""), "dsc08839.jpg": ("eat", "food"),
    "dsc08863.jpg": ("eat", "food"), "dsc08872.jpg": ("eat", "food"),
    "dsc08907.jpg": ("eat", "food"), "dsc08916.jpg": ("eat", "food"),
    "dsc08919.jpg": ("detail", ""), "dsc08978.jpg": ("detail", ""),
    "dsc08981.jpg": ("detail", ""), "round up selects-6.jpg": ("space", ""),
}

MAUSHI = {
    "dsc01168.jpg": ("live", ""), "dsc01432.jpg": ("live", ""),
    "dsc01440.jpg": ("live", ""), "dsc01460.jpg": ("dj", ""),
    "dsc01964.jpg": ("dj", ""), "dsc02009.jpg": ("dj", ""),
    "dsc02011.jpg": ("dj", ""), "dsc02014.jpg": ("dj", ""),
    "dsc02544.jpg": ("live", ""), "dsc02564.jpg": ("dj", ""),
    "dsc02566.jpg": ("dj", ""), "dsc02580.jpg": ("dj", ""),
    "dsc02637.jpg": ("dj", ""), "dsc02654.jpg": ("dj", ""),
    "dsc02715.jpg": ("dj", ""), "dsc02748.jpg": ("dj", ""),
    "dsc04849.jpg": ("dj", ""), "dsc04866.jpg": ("dj", ""),
    "dsc04877.jpg": ("dj", ""), "maushi edits-6.jpg": ("live", ""),
    "maushi edits-7-2.jpg": ("live", ""),
}

SAGE = {k: ("dj", "") for k in
        ["dsc00467.jpg", "dsc00639.jpg", "dsc00794.jpg", "dsc00838.jpg", "dsc00904.jpg"]}

TSUKI = {
    "dsc00141.jpg": ("eat", "food"), "dsc02987.jpg": ("people", ""),
    "dsc05653.jpg": ("space", ""), "dsc06670.jpg": ("craft", ""),
    "round up selects-2.jpg": ("craft", ""), "round up selects-3.jpg": ("craft", ""),
    "round up selects-4.jpg": ("people", ""), "round up selects-5.jpg": ("people", ""),
    "round up selects-7.jpg": ("people", ""), "round up selects-8.jpg": ("craft", ""),
    "round up selects.jpg": ("craft", ""),
}

EVENTMIX = {}  # default live

WEAK = {"dsc03302.jpg", "dsc03348.jpg", "dsc02564.jpg", "dsc02715.jpg", "dsc04248.jpg"}
# designed post tiles with text baked in (kept out of the main grid)
DESIGNED = {
    "tsuki - japanese selection carousel - 2.png", "tsuki - japanese selection carousel - 34.png",
    "tsuki - japanese selection carousel 2.png", "tsuki - japanese selection carousel 3.png",
    "tsuki assorted nv dimsums-01.png", "tsuki assorted veg dimsums-01.png",
    "tsuki new mocktails july 2026 - 5.png", "tsuki sake collection-03.png",
    "tsuki sake collection-05.png",
}

FOLDER_SECTOR = {
    "selected all from phones gallarey": ("phone", None),
    "selected edits lento": ("lento", LENTO),
    "selected maushi event ": ("maushi", MAUSHI),
    "selected sage": ("sage", SAGE),
    "tsuki selected": ("tsuki", TSUKI),
    "Selected Best event mix ": ("event", EVENTMIX),
}


def dhash(im, size=8):
    im = im.convert("L").resize((size + 1, size), Image.LANCZOS)
    px = list(im.getdata())
    bits = 0
    for r in range(size):
        row = r * (size + 1)
        for c in range(size):
            bits = (bits << 1) | (1 if px[row + c] > px[row + c + 1] else 0)
    return bits


def ham(a, b):
    return bin(a ^ b).count("1")


def classify(folder, name):
    key = name.lower()
    for fkey, (tag, table) in FOLDER_SECTOR.items():
        if folder == fkey or folder.startswith(fkey.strip()):
            if fkey == "selected all from phones gallarey":
                return PHONE.get(key, ("people", ""))
            if table:
                return table.get(key, ("live" if tag == "event" else "people", ""))
            return ("live", "")
    return ("people", "")


def main():
    # existing curated assets
    curated = {}
    for f in sorted(ASSETS.glob("*.jpg")):
        if f.name.startswith("style-") or f.name == "film-poster.jpg":
            continue
        try:
            im = ImageOps.exif_transpose(Image.open(f))
            curated[f.name] = dhash(im)
        except Exception as e:
            print("curated ERR", f.name, e)

    items = []
    for folder in sorted(p.name for p in SRC.iterdir() if p.is_dir()):
        if "modeling" in folder.lower():
            continue
        for f in sorted((SRC / folder).iterdir()):
            if not f.is_file() or f.name.startswith("."):
                continue
            if f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp", ".heic"):
                continue
            try:
                im = ImageOps.exif_transpose(Image.open(f))
            except Exception as e:
                print("SKIP (unreadable):", folder, f.name, e)
                continue
            h = dhash(im)
            match = None
            for an, ah in curated.items():
                if ham(h, ah) <= 5:
                    match = an
                    break
            sector, sub = classify(folder, f.name)
            items.append({
                "src": f, "folder": folder.strip(), "name": f.name, "hash": h,
                "w": im.width, "h": im.height, "ratio": round(im.width / im.height, 3),
                "curated_dup": match, "sector": sector, "sub": sub,
                "weak": f.name.lower() in WEAK,
                "designed": f.name.lower() in DESIGNED,
                "im": im,
            })

    print("total selected images:", len(items))
    rem = [it for it in items if not it["curated_dup"]]
    print("already curated:", len(items) - len(rem), "| new:", len(rem))

    # duplicate clusters among new items
    parent = list(range(len(rem)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for i in range(len(rem)):
        for j in range(i + 1, len(rem)):
            if ham(rem[i]["hash"], rem[j]["hash"]) <= 5:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[rj] = ri

    clusters = {}
    for i in range(len(rem)):
        clusters.setdefault(find(i), []).append(i)

    out = []
    for gi, (root, idxs) in enumerate(sorted(clusters.items())):
        # representative = largest pixel count
        idxs_sorted = sorted(idxs, key=lambda i: rem[i]["w"] * rem[i]["h"], reverse=True)
        group = "g%02d" % (gi + 1) if len(idxs) > 1 else ""
        for rank, i in enumerate(idxs_sorted):
            it = rem[i]
            out.append((it, group, rank))

    # stable order: by folder then name
    out.sort(key=lambda t: (t[0]["folder"], t[0]["name"]))

    records = []
    for n, (it, group, rank) in enumerate(out, 1):
        dest = OUT / ("sel-%03d.jpg" % n)
        im = it["im"]
        if max(im.size) > MAX_EDGE:
            im = im.copy()
            im.thumbnail((MAX_EDGE, MAX_EDGE), Image.LANCZOS)
        if im.mode in ("RGBA", "P", "LA"):
            bg = Image.new("RGB", im.size, (243, 237, 226))
            bg.paste(im.convert("RGBA"), mask=im.convert("RGBA").split()[-1])
            im = bg
        im.convert("RGB").save(dest, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        records.append({
            "file": dest.name, "ratio": it["ratio"], "sector": it["sector"], "sub": it["sub"],
            "folder": it["folder"], "original": it["name"], "group": group,
            "dupRank": rank, "weak": it["weak"], "designed": it["designed"],
            "inMain": (not group or rank == 0) and not it["weak"] and not it["designed"],
        })

    js = "/* Selected All archive — generated by src/build_archive.py. %d new frames. */\n" % len(records)
    js += "window.ARCHIVE = " + json.dumps(records, ensure_ascii=False, indent=1) + ";\n"
    (ROOT / "archive.js").write_text(js, encoding="utf-8")

    main_n = sum(1 for r in records if r["inMain"])
    print("written archive.js:", len(records), "records |", main_n, "unused/new for main |",
          "dupes:", sum(1 for r in records if r["group"]),
          "| weak:", sum(1 for r in records if r["weak"]),
          "| designed:", sum(1 for r in records if r["designed"]))
    json.dump([{k: v for k, v in r.items()} for r in records],
              open(ROOT / "src" / "archive-index.json", "w"), indent=1)


if __name__ == "__main__":
    main()
