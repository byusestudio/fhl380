import sys, os, glob, importlib
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from story import CANON, BEATS
# Load every pages_*.py (pages_a: 00–04, pages_b: 05–17, add pages_c.py etc. for new topics).
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "pages_*.py"))):
    importlib.import_module(os.path.basename(f)[:-3])
from pages_a import P
from boxes import B, describe
from rows import R, describe_rows
P.sort(key=lambda p: p["num"])
nums = [p["num"] for p in P]
assert len(nums) == len(set(nums)), f"duplicate page numbers: {nums}"
for p in P:
    if p['num'] not in B: assert p['layout'], f"page {p['num']} has no wireframe, so it needs layout=\"...\""
    if p['num'] in R:
        assert sum(len(ws) for _, ws in R[p['num']]) == len(p['panels']), f"page {p['num']}: rows.py has a different panel count than the page"
    elif p['num'] not in ('00', '01'):
        print(f"WARNING: page {p['num']} has no row layout in rows.py")
    if p['num'] not in BEATS:
        print(f"WARNING: page {p['num']} has no story beat in story.py")
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
has_sheet = os.path.exists(os.path.join(out, CAST_SHEET))
SHEET_REF = f", `{CAST_SHEET}` (every cast member's face, hair, and outfit)" if has_sheet else ""
SHEET_LINE = f"\nMatch every named cast member to the attached cast sheet `{CAST_SHEET}`." if has_sheet else ""

for p in P:
    n = len(p["panels"])
    L = [f"# Page {p['num']} — {p['title']} (image-generation prompt)", "",
         f"Attach as references: `{MAYA_REF}` (Maya's face, hair, and outfit){SHEET_REF}, `{STYLE_REF}` (art style, coloring, and cast)" + (f", and `layouts/01-{p['num']}-layout.png` (panel layout wireframe)." if p['num'] in B else "."),
         f"Output name: `01-{p['num']}-{p['slug']}{IMG_EXT}` (save it with `python3 comic/tools/save.py <download> {p['num']}`)",
         f"Source: `{p['source']}`", f"Panels: {n if p['num']!='00' else 'splash (1)'}", ""]
    if p["fixes"]:
        L += ["Changes in this revision:"] + [f"- {f}" for f in p["fixes"]] + [""]
    L += ["---", "",
      f"Create a single instructional comic book page, {RATIO}.", "",
      (f"LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-{p['num']}-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. " + ("The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:\n" + describe_rows(R[p['num']]) if p['num'] in R else "Panel positions:\n" + describe(B[p['num']]))) if p['num'] in B else f"Layout: {p['layout']}", "",
      STYLE, "",
      "Setting: " + "; and ".join(SETTINGS[s] for s in p["settings"]) + ".", "",
      STORY, "", CAST + SHEET_LINE, "", TEXT, ""]
    for i, pan in enumerate(p["panels"]):
        L.append((f"**Panel {i+1} — {pan['name']}**" + "") if p['num']!='00' else "**Splash**")
        if pan["cap"]: L.append(f"Caption: \"{pan['cap']}\"")
        L.append(f"Scene: {pan['scene']}")
        L += pan["lines"]; L.append("")
    open(os.path.join(out, f"01-{p['num']}-{p['slug']}.prompt.md"), "w").write("\n".join(L).rstrip()+"\n")
    print(p['num'], n, p['slug'])

# cast sheet (character model sheet) prompt
names = ["MAYA", "BEN", "ROSA", "JAY", "LINA", "NURSE GRACE"]
C = ["# Cast sheet (image-generation prompt)", "",
 f"Attach as references: `{MAYA_REF}` (Maya's face, hair, and outfit) and `{STYLE_REF}` (art style, coloring, and how the cast already looks).",
 f"Output name: `{CAST_SHEET}` (save it with `python3 comic/tools/save.py <download> cast`)",
 "Purpose: a character model sheet attached to every page so the whole cast stays consistent, not just Maya.", "",
 "---", "",
 f"Create a single character model sheet for an instructional comic book, {RATIO}. This is a reference sheet, not a story page: no panels, no captions, no speech balloons.", "",
 "Layout: two rows on a plain warm off-white background, no scenery. Top row (about 70% of the height): the six recurring cast members standing side by side, full body, facing the viewer in a relaxed neutral pose, evenly spaced, all at the same scale. Under each figure is a small yellow name box in bold uppercase comic lettering. Bottom row (about 30%): a head-and-shoulders close-up of each character in the same order, three-quarter view, so faces, hair, and glasses are easy to copy.", "",
 "Art style: match the attached approved page exactly: hand-inked line art with soft watercolor/digital coloring and warm daylight.", "",
 CAST.replace("Recurring cast (draw each one the same way every time they appear):", "Cast, left to right (draw each exactly as described; match Maya to the attached reference and match everyone to how they look in the attached approved page):").split("\nOther students")[0], "",
 "Text: the only words on the sheet are the six name boxes, spelled exactly: " + ", ".join(f"\"{n}\"" for n in names) + ". Do not add a title or any other words. Do not use real company logos or brand names."]
open(os.path.join(out, "cast.prompt.md"), "w").write("\n".join(C)+"\n")
print("cast sheet prompt")

# style guide
S = ["# SE Studio comic — style guide", "",
 "Generated by `comic/tools/render.py`; do not edit by hand. Every page prompt repeats these rules word for word, so they stay consistent. Change them in `comic/tools/` first, then re-render.", "",
 f"## Format\n\n- Aspect ratio: {RATIO}.\n- Pages have 2–7 panels depending on how much the lesson covers; the cover is a single splash.\n- Layouts are horizontal rows of different heights with sharply different panel widths (`tools/rows.py`), so the comic doesn't feel like a grid.\n- File names: `01-NN-<topic>.jpg`, where NN is the topic's position in `course.json` (Home is 01; 00 is the cover). Each image has a matching `.prompt.md`.",
 "", "## Art style\n\n" + STYLE, "", "## Cast\n\n" + CAST.split("\n",1)[1], "",
 "## World\n\n" + "\n".join(f"- **{k}**: {v}" for k,v in SETTINGS.items()), "",
 "## Story\n\n" + STORY, "",
 "## Canon (every page must agree)\n\n" + "\n".join(f"- {c}" for c in CANON), "",
 "## Story so far\n\n" + "\n".join(f"- **{p['num']} {p['title']}**: {BEATS.get(p['num'], '(no beat yet: add one to tools/story.py)')}" for p in P), "",
 "## Text\n\n" + TEXT, "",
 f"## References\n\n- `{MAYA_REF}`: Maya's face, hair, and outfit. Attach to every page.\n- `{CAST_SHEET}`: the cast model sheet (all six named characters). Attach to every page once it exists; its prompt is `cast.prompt.md`.{'' if has_sheet else ' (Not made yet.)'}\n- `{STYLE_REF}`: the approved 16:9 page; use it as the art-style and cast reference for every page.\n- `layouts/01-NN-layout.png`: a wireframe of each page's exact panel boxes. Attach it so the generator copies the uneven panel sizes instead of falling back to an even grid. Panel boxes live in one table, so wireframes and prompts always agree."]
open(os.path.join(out, "STYLE.md"), "w").write("\n".join(S)+"\n")

# flip-through viewer
import json as _json
pages_js = _json.dumps([{"num": p["num"], "title": p["title"].split(":")[0] if p["num"] == "01" else p["title"], "src": f"01-{p['num']}-{p['slug']}{IMG_EXT}"} for p in P], ensure_ascii=False, indent=1)
HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SE Studio comic</title>
<!-- Generated by comic/tools/render.py; do not edit by hand. -->
<style>
  * { box-sizing: border-box; }
  html, body { margin: 0; height: 100%; background: #1d1f24; color: #eee; font: 15px/1.4 system-ui, sans-serif; }
  body { display: flex; flex-direction: column; }
  header { display: flex; align-items: center; gap: 12px; padding: 8px 14px; background: #121317; }
  header h1 { font-size: 16px; margin: 0; flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  select, button { font: inherit; color: #eee; background: #2c2f36; border: 1px solid #444; border-radius: 6px; padding: 5px 10px; cursor: pointer; }
  button:hover:not(:disabled) { background: #3a3e47; }
  button:disabled { opacity: .35; cursor: default; }
  main { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; padding: 12px; position: relative; }
  main img { max-width: 100%; max-height: 100%; object-fit: contain; box-shadow: 0 4px 24px rgba(0,0,0,.5); background: #fff; }
  .zone { position: absolute; top: 0; bottom: 0; width: 20%; cursor: pointer; }
  .zone.prev { left: 0; } .zone.next { right: 0; }
  .count { color: #aaa; white-space: nowrap; }
</style>
</head>
<body>
<header>
  <button id="prev" title="Previous (←)">&larr; Prev</button>
  <h1 id="title"></h1>
  <span class="count" id="count"></span>
  <select id="jump" aria-label="Go to page"></select>
  <button id="next" title="Next (→)">Next &rarr;</button>
</header>
<main>
  <div class="zone prev" id="zprev" title="Previous"></div>
  <img id="img" alt="">
  <div class="zone next" id="znext" title="Next"></div>
</main>
<script>
const PAGES = __PAGES__;
const $ = id => document.getElementById(id);
let i = 0;
PAGES.forEach((p, k) => $("jump").add(new Option(p.num + "  " + p.title, k)));
function show(k) {
  i = Math.max(0, Math.min(PAGES.length - 1, k));
  const p = PAGES[i];
  $("img").src = p.src; $("img").alt = p.title + " comic page";
  $("title").textContent = p.title;
  $("count").textContent = (i + 1) + " / " + PAGES.length;
  $("jump").value = i;
  $("prev").disabled = i === 0; $("next").disabled = i === PAGES.length - 1;
  history.replaceState(null, "", "#" + p.num);
  if (PAGES[i + 1]) new Image().src = PAGES[i + 1].src;  // preload the next page
}
$("prev").onclick = $("zprev").onclick = () => show(i - 1);
$("next").onclick = $("znext").onclick = () => show(i + 1);
$("jump").onchange = e => show(+e.target.value);
document.addEventListener("keydown", e => {
  if (e.target.tagName === "SELECT") return;
  if (e.key === "ArrowLeft" || e.key === "PageUp") show(i - 1);
  if (e.key === "ArrowRight" || e.key === "PageDown" || e.key === " ") { e.preventDefault(); show(i + 1); }
  if (e.key === "Home") show(0);
  if (e.key === "End") show(PAGES.length - 1);
});
let x0 = null;
$("img").addEventListener("touchstart", e => x0 = e.touches[0].clientX, { passive: true });
$("img").addEventListener("touchend", e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
const start = PAGES.findIndex(p => p.num === location.hash.slice(1));
show(start < 0 ? 0 : start);
</script>
</body>
</html>
"""
open(os.path.join(out, "index.html"), "w").write(HTML.replace("__PAGES__", pages_js))
print("viewer")
