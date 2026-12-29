#!/usr/bin/env python3
"""Build src/print.html (A4 landscape PDF source) from ../photos.js.
Run: python3 src/build_print.py  then Chrome --print-to-pdf.
One font family, beige, neat uniform grids, whole photo shown (no crop), no text on photos.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
js = (ROOT / "photos.js").read_text()
raw = re.search(r"window\.PORTFOLIO\s*=\s*(\{.*\})\s*;", js, re.S).group(1)
raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)                       # strip JS comments
raw = re.sub(r"([{,]\s*)([A-Za-z_]+)(\s*):", r'\1"\2":', raw)          # quote bare keys
raw = re.sub(r",\s*([}\]])", r"\1", raw)                               # drop trailing commas
data = json.loads(raw)

SECTIONS = data["sectors"]
# only the short-cut picks go in the print copy; full set stays on the website
def picks():
    return [p for p in data["photos"] if p.get("pick")]

def path_of(p):
    return (p["dir"] + "/" if p.get("dir") else "") + p["file"]

def src_of(p):
    return "../assets/" + path_of(p)

def photos(s):
    return [p for p in picks() if p["sector"] == s["id"] and (not s.get("sub") or p.get("sub") == s["sub"])]

# photo credits: no captions under photos, only the cover figure gets a number
def fig(p):
    return f'<figure><div class="matte"><img src="{src_of(p)}" alt="{p["alt"]}"></div></figure>'

all_photos = data["photos"]
num = {path_of(p): i + 1 for i, p in enumerate(all_photos)}

def grid_page(sec_id, title, lede, items_html, cls, pageno, total, kicker_extra=""):
    s = sectors[sec_id]
    idx = [x["id"] for x in data["sectors"]].index(sec_id) + 1
    return f"""
<div class="page">
  <div class="inner-head"><span><b>Chirag Anand</b> — Portfolio</span><span>{title}</span></div>
  <div class="sector-head"><div><p class="kicker">{kicker_extra or title}</p><h1>{s['name']}</h1></div>
  <p class="sector-lede">{lede}</p></div>
  <div class="body-area"><div class="grid {cls}">{items_html}</div></div>
  <div class="page-foot"><span>Photography · Film · Content</span><span>{pageno:02d} / {total}</span></div>
</div>"""

pages = []

# P1 cover
idx_html = "\n".join(
    f'<div><span class="n">{i+1:02d}</span><span>{s["name"]}</span><span class="c">{len(photos(s)):02d}</span></div>'
    for i, s in enumerate(data["sectors"]))
pages.append(f"""
<div class="page cover">
  <div class="cover-left">
    <div class="cover-brand"><span class="nm">Chirag Anand</span><span class="sub">Pune · Can relocate</span></div>
    <div class="cover-mid">
      <p class="kicker">Photography · Film · Sound</p>
      <h1 class="cover-title">Chirag<br>Anand</h1>
      <p class="cover-roles">Cinematographer · Photographer · Editor · DJ (RASAAYAN)</p>
      <p class="cover-lede">Sound &amp; yoga, food, drinks, interiors, chefs and nights out — photographed and edited for venues, brands and listings. <span>I managed content for venues. Portable setup for quick shoots; full setup for long shoots.</span></p>
      <p class="cover-tools">Short cut of {len(picks())} frames · full set of {len(all_photos)} frames on the website.</p>
      <p class="cover-tools"><b>Tools:</b> Sony A7 V · DaVinci Resolve · Adobe suite · Ableton Suite</p>
      <div class="cover-index">{idx_html}</div>
    </div>
    <div class="cover-contact">
      <div class="cc-row"><a href="mailto:rasaayanmusic@gmail.com">rasaayanmusic@gmail.com</a><span class="cc-sep">·</span><a href="https://www.instagram.com/rasaayanmusic/">@rasaayanmusic</a><span class="cc-sep">·</span><a href="https://youtube.com/@rasaayanmusic">youtube.com/@rasaayanmusic</a></div>
      <div class="cc-row"><a href="https://rasaayanmusic.github.io/portfolio/">rasaayanmusic.github.io/portfolio</a><span class="cc-sep">·</span><span style="color:var(--muted)">Press kit: rasaayanmusic.github.io/presskit</span></div>
    </div>
  </div>
  <div class="cover-right"><figure class="cover-fig"><div class="matte"><img src="../assets/wellness-10.jpg" alt="Yoga practice — legs raised straight above the mat"></div>
  <figcaption><span class="ttl">Yoga practice</span><span class="num">{num['wellness-10.jpg']:02d}</span></figcaption></figure></div>
</div>""")

def rows_page(sec, title, rows, kicker_extra=""):
    """rows: list of lists of photo dicts. Each row is a neat aligned strip;
    column widths follow each photo's own shape, so the whole photo fills its cell."""
    inner = "".join('<div class="frow">' + "".join(
        f'<figure style="flex:{p["ratio"]} 1 0"><div class="matte"><img src="{src_of(p)}" alt="{p["alt"]}"></div></figure>'
        for p in r) + "</div>" for r in rows)
    return f"""
<div class="page">
  <div class="inner-head"><span><b>Chirag Anand</b> — Portfolio</span><span>{title}</span></div>
  <div class="sector-head"><div><p class="kicker">{kicker_extra or title}</p><h1>{sec['name']}</h1></div>
  <p class="sector-lede">{sec.get('desc', '')}</p></div>
  <div class="body-area ev-stack">{inner}</div>
  <div class="page-foot"><span>Photography · Film · Content</span><span>@@PN@@</span></div>
</div>"""

ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
PER_PAGE = 8

def section_pages(sec):
    """Every section gets as many pages as its picks need: max 8 photos a page, two rows."""
    ps = photos(sec)
    if not ps:
        return []
    n_pages = -(-len(ps) // PER_PAGE)
    per = -(-len(ps) // n_pages)
    out = []
    for k in range(n_pages):
        chunk = ps[k * per:(k + 1) * per]
        nrow = 2 if len(chunk) > 4 else 1
        rsize = -(-len(chunk) // nrow)
        rows = [chunk[i:i + rsize] for i in range(0, len(chunk), rsize)]
        label = sec["name"]
        kicker = label if n_pages == 1 else f"{label} · {ROMAN[k + 1]}"
        out.append(rows_page(sec, label, rows, kicker))
    return out

for s_ in SECTIONS:
    pages.extend(section_pages(s_))

# links page — generated from data, clickable
groups = [("live", "Events & stage"), ("food", "Food, drink & venues"), ("music", "Music & mixes")]
cols = [[], [], []]
counter = 0
items = {g: [l for l in data["links"] if l["group"] == g] for g, _ in groups}
def link_rows(lst, start):
    out = []
    for j, l in enumerate(lst):
        out.append(f'<a class="link-item" href="{l["url"]}"><span class="i">{start+j:02d}</span><span class="t">{l["title"]}</span><span class="m">{l.get("meta","")}</span><span class="a">↗</span></a>')
    return "".join(out)
live_food = link_rows(items["live"], 1)
music_rows = link_rows(items["music"], 1 + len(items["live"]) + len(items["food"]))
food1 = link_rows(items["food"][:12], 1 + len(items["live"]))
food2 = link_rows(items["food"][12:], 1 + len(items["live"]) + 12)
pages.append(f"""
<div class="page">
  <div class="inner-head"><span><b>Chirag Anand</b> — Portfolio</span><span>Watch &amp; listen</span></div>
  <div class="sector-head" style="margin-bottom:1mm"><div><p class="kicker">Playable links</p><h1>Watch &amp; listen</h1></div>
  <p class="sector-lede">Every title below is a live link. Tap or click to open the original post in a new tab.</p></div>
  <div class="links-cols">
    <div><div class="lg-head"><h2>Events &amp; stage</h2><span>{len(items['live']):02d} links</span></div>{live_food}
      <div class="lg-gap"></div><div class="lg-head"><h2>Music &amp; mixes</h2><span>{len(items['music']):02d} link</span></div>{music_rows}
      <p class="links-note">More on Instagram <b>@rasaayanmusic</b><br>Press kit: <b>rasaayanmusic.github.io/presskit</b></p></div>
    <div><div class="lg-head"><h2>Food, drink &amp; venues</h2><span>{len(items['food']):02d} links</span></div>{food1}</div>
    <div><div class="lg-head"><h2 style="visibility:hidden">Food</h2><span></span></div>{food2}</div>
  </div>
  <div class="links-bottom"><span class="lb-big">Full archive — <b>rasaayanmusic.github.io/portfolio</b></span><span>{len(data['links'])} links · Instagram &amp; YouTube · updated Dec 2026</span></div>
  <div class="page-foot" style="border-top:none;padding-top:4.5mm"><span>Photography · Film · Content</span><span>@@PN@@</span></div>
</div>""")

# back cover
strip_files = ["wellness-03.jpg", "eat-03.jpg", "live-02.jpg"]
by_file = {p["file"]: p for p in data["photos"]}
strip = "".join(
    f'<figure><div class="matte"><img src="../assets/{f}" alt="{by_file[f]["alt"]}"></div></figure>'
    for f in strip_files)
pages.append(f"""
<div class="page back">
  <div class="back-top"><span><b>Chirag Anand</b> — Portfolio</span><span>Photography · Film · Content</span></div>
  <div class="back-main">
    <p class="kicker">Contact</p><h1>Work with me</h1>
    <p class="back-lede">Cinematographer · Photographer · Editor · DJ (RASAAYAN)<br>Sony A7 V · DaVinci Resolve · Adobe suite · Ableton Suite<br>Portable setup for quick shoots; full setup for long shoots. Pune-based, can relocate.</p>
    <a class="back-email" href="mailto:rasaayanmusic@gmail.com">rasaayanmusic@gmail.com</a>
    <div class="back-grid">
      <a href="https://www.instagram.com/rasaayanmusic/"><dt>Instagram</dt><dd>@rasaayanmusic <span>↗</span></dd></a>
      <a href="https://youtube.com/@rasaayanmusic"><dt>YouTube</dt><dd>@rasaayanmusic <span>↗</span></dd></a>
      <a href="https://rasaayanmusic.github.io/portfolio/"><dt>Portfolio &amp; press kit</dt><dd>rasaayanmusic.github.io <span>↗</span></dd></a>
    </div>
  </div>
  <div class="back-strip">{strip}</div>
  <div class="page-foot" style="margin-top:5mm"><span>© 2026 Chirag Anand · RASAAYAN</span><span>@@PN@@</span></div>
</div>""")

CSS = """
  @page { size: 297mm 210mm; margin: 0; }
  :root{
    --paper:#F3EDE2; --paper2:#EDE5D6; --matte:#E8DFCE;
    --ink:#201C16; --muted:#6B6153; --accent:#96643A;
    --line:rgba(32,28,22,.18); --line2:rgba(32,28,22,.36);
    --sans:"Avenir Next","Avenir","Helvetica Neue",Helvetica,Arial,sans-serif;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{background:#DDD6C8;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:var(--sans);color:var(--ink)}
  .page{width:297mm;height:210mm;background:var(--paper);padding:10mm 11mm 7mm;display:flex;flex-direction:column;position:relative;overflow:hidden;page-break-after:always;break-after:page}
  .page:last-child{page-break-after:auto;break-after:auto}
  @media screen{body{padding:16px 0;display:flex;flex-direction:column;align-items:center;gap:16px}.page{box-shadow:0 12px 34px rgba(32,28,22,.18)}}
  .inner-head{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:2.4mm;border-bottom:.25mm solid var(--line);font-size:7pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
  .inner-head b{color:var(--ink)}
  .sector-head{display:flex;align-items:flex-end;justify-content:space-between;gap:10mm;margin-top:5mm;margin-bottom:4.5mm}
  .kicker{font-size:7.5pt;font-weight:700;letter-spacing:.19em;text-transform:uppercase;color:var(--accent);margin-bottom:1.6mm}
  h1{font-size:34pt;font-weight:700;line-height:1;letter-spacing:-.025em}
  .sector-lede{font-size:10.5pt;line-height:1.45;color:var(--muted);max-width:92mm;text-align:right;padding-bottom:1mm}
  .page-foot{margin-top:auto;padding-top:2.2mm;border-top:.25mm solid var(--line);display:flex;justify-content:space-between;font-size:6.8pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
  figure{display:flex;flex-direction:column;min-height:0;min-width:0}
  .matte{flex:1;min-height:0;background:var(--matte);padding:2.2mm;display:flex;align-items:center;justify-content:center;overflow:hidden}
  .matte img{display:block;max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain}
  figcaption{display:flex;align-items:baseline;justify-content:space-between;gap:2mm;padding-top:1.8mm;font-size:8.5pt;font-weight:700}
  figcaption .num{font-size:6.5pt;letter-spacing:.12em;color:var(--muted)}
  .body-area{flex:1;min-height:0;display:flex;flex-direction:column;padding-bottom:4mm}
  .grid{display:grid;gap:4mm 5mm;min-height:0;height:100%}
  .food-grid{grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)}
  .spaces-grid{grid-template-columns:repeat(4,1fr);grid-template-rows:1fr}
  .vibes-grid{grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr}
  .vibes-grid figure:last-child{grid-column:span 1}
  .detail-grid{grid-template-columns:repeat(2,1fr);max-width:190mm;margin:0 auto;width:100%}
  .well-grid{grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr}
  .ev-stack{display:flex;flex-direction:column;gap:4mm}
  .frow{display:flex;gap:4mm 5mm;flex:1;min-height:0}
  .food1-grid{display:grid;grid-template-columns:.9fr 1.6fr;gap:4mm 5mm;height:100%;min-height:0}
  .food1-right{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:4mm 5mm;min-height:0}
  .row{display:grid;gap:4mm 5mm;min-height:0;flex:1}
  .ev-r1{grid-template-columns:1.18fr 1fr}
  .ev-r2{grid-template-columns:repeat(3,1fr)}
  /* cover */
  .cover{padding:0;display:grid;grid-template-columns:57% 43%}
  .cover-left{padding:14mm 11mm 9mm 13mm;display:flex;flex-direction:column;height:210mm}
  .cover-brand{display:flex;align-items:baseline;gap:4mm;padding-bottom:3mm;border-bottom:.25mm solid var(--line)}
  .cover-brand .nm{font-size:16pt;font-weight:700}
  .cover-brand .sub{font-size:6.8pt;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--muted)}
  .cover-mid{margin-top:auto;margin-bottom:auto;padding-top:6mm}
  .cover-title{font-size:64pt;font-weight:700;line-height:.95;letter-spacing:-.035em}
  .cover-roles{font-size:13pt;font-weight:700;margin-top:6mm}
  .cover-lede{font-size:12.5pt;line-height:1.45;max-width:124mm;margin-top:5mm}
  .cover-lede span{color:var(--muted)}
  .cover-tools{font-size:10pt;color:var(--muted);margin-top:4mm}
  .cover-tools b{color:var(--ink)}
  .cover-index{margin-top:6mm;max-width:124mm;display:grid;grid-template-columns:1fr 1fr;column-gap:8mm}
  .cover-index div{display:flex;align-items:baseline;gap:2.4mm;padding:1.8mm 0;border-top:.25mm solid var(--line);font-size:9pt;font-weight:700}
  .cover-index div:nth-last-child(-n+2){border-bottom:.25mm solid var(--line)}
  .cover-index .n{font-size:6.5pt;color:var(--accent);letter-spacing:.1em;width:5mm}
  .cover-index .c{margin-left:auto;font-size:7pt;color:var(--muted)}
  .cover-contact{display:flex;flex-direction:column;gap:1.2mm;padding-top:3mm;border-top:.25mm solid var(--line);font-size:7.8pt;font-weight:700}
  .cover-contact .cc-row{display:flex;flex-wrap:wrap;gap:1mm 6mm;align-items:baseline}
  .cover-contact .cc-sep{color:var(--muted);font-weight:600}
  .cover-contact a{color:inherit;text-decoration:none}
  .cover-right{background:var(--paper2);border-left:.25mm solid var(--line);padding:10mm 10mm 8mm;display:flex;flex-direction:column;height:210mm}
  .cover-fig{flex:1;display:flex;flex-direction:column;min-height:0}
  .cover-fig .matte{padding:2.6mm}
  /* links */
  .links-cols{margin-top:7.5mm;display:grid;grid-template-columns:.95fr 1.03fr 1.02fr;gap:8mm;flex:1;min-height:0}
  .lg-head{display:flex;align-items:baseline;justify-content:space-between;border-bottom:.45mm solid var(--ink);padding-bottom:1.8mm;margin-bottom:1.4mm}
  .lg-head h2{font-size:17pt;font-weight:700;line-height:1}
  .lg-head span{font-size:6.2pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
  .link-item{display:grid;grid-template-columns:5.5mm 1fr auto 3.5mm;align-items:baseline;column-gap:1.4mm;padding:1.95mm 0;border-bottom:.2mm solid var(--line);text-decoration:none;color:var(--ink)}
  .link-item .i{font-size:6pt;font-weight:700;color:var(--muted)}
  .link-item .t{font-size:8.4pt;font-weight:700;line-height:1.2}
  .link-item .m{font-size:6.5pt;font-weight:600;color:var(--muted);white-space:nowrap}
  .link-item .a{font-size:7.4pt;color:var(--accent);text-align:right}
  .lg-gap{height:6.4mm}
  .links-note{margin-top:3.4mm;font-size:8pt;line-height:1.5;color:var(--muted)}
  .links-note b{color:var(--ink)}
  .links-bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline;gap:8mm;padding:3.2mm 0 0;border-top:.25mm solid var(--line2);font-size:8pt;font-weight:600;color:var(--muted)}
  .links-bottom b{color:var(--ink)}
  .links-bottom .lb-big{font-size:14pt;font-weight:700;color:var(--ink)}
  /* back */
  .back{background:var(--paper2);padding:12mm 12mm 8mm}
  .back-top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.25mm solid var(--line);padding-bottom:3mm;font-size:7pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
  .back-top b{color:var(--ink)}
  .back-main{padding-top:15mm}
  .back h1{font-size:56pt;margin-top:2mm}
  .back-lede{font-size:12pt;line-height:1.55;color:var(--muted);max-width:150mm;margin-top:6mm}
  .back-email{display:inline-block;font-size:32pt;font-weight:700;letter-spacing:-.02em;color:var(--ink);text-decoration:none;border-bottom:.45mm solid var(--accent);margin-top:7mm;line-height:1.12}
  .back-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:9mm}
  .back-grid a{border-top:.25mm solid var(--line2);padding-top:2.4mm;text-decoration:none;color:var(--ink);display:block}
  .back-grid dt{font-size:6.8pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
  .back-grid dd{font-size:11.5pt;font-weight:700;margin-top:1mm;display:flex;align-items:baseline;justify-content:space-between;gap:3mm}
  .back-grid dd span{color:var(--accent)}
  .back-strip{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:42mm;gap:5mm}
  .back-strip .matte{padding:2mm}
"""

for i, pg in enumerate(pages):
    pages[i] = pg.replace("@@PN@@", f"{i + 1:02d} / {len(pages):02d}")
TOTAL = len(pages)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Chirag Anand — Portfolio</title>
<style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
out = ROOT / "src" / "print.html"
out.write_text(html)
print(f"wrote {out} pages={len(pages)} photos={len(picks())} of {len(all_photos)} links={len(data['links'])}")
