import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import pages_b
from pages_a import P
from layouts import L as LAY
from boxes import B, describe
from rows import R, describe_rows
for p in P:
    if p['num'] in LAY:
        lay,sz=LAY[p['num']]; assert len(sz)==len(p['panels']),p['num']; p['layout']=lay; [pan.__setitem__('size',s) for pan,s in zip(p['panels'],sz)]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def cast_block(): return CAST
for p in P:
    n = len(p["panels"])
    L = [f"# Page {p['num']} — {p['title']} (image-generation prompt)", "",
         "Attach as references: `01-Maya.png` (Maya's face, hair, and outfit), `01-01-home.png` (art style, coloring, and cast)" + (f", and `layouts/01-{p['num']}-layout.png` (panel layout wireframe)." if p['num'] in B else "."),
         f"Output name: `01-{p['num']}-{p['slug']}.png`",
         f"Source: `{p['source']}`", f"Panels: {n if p['num']!='00' else 'splash (1)'}", ""]
    if p["fixes"]:
        L += ["Changes from the current image:"] + [f"- {f}" for f in p["fixes"]] + [""]
    L += ["---", "",
      f"Create a single instructional comic book page, {RATIO}.", "",
      (f"LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-{p['num']}-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. " + ("The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:\n" + describe_rows(R[p['num']]) if p['num'] in R else "Panel positions:\n" + describe(B[p['num']]))) if p['num'] in B else f"Layout: {p['layout']}", "",
      STYLE, "",
      "Setting: " + "; and ".join(SETTINGS[s] for s in p["settings"]) + ".", "",
      STORY, "", CAST, "", TEXT, ""]
    for i, pan in enumerate(p["panels"]):
        L.append((f"**Panel {i+1} — {pan['name']}**" + "") if p['num']!='00' else "**Splash**")
        if pan["cap"]: L.append(f"Caption: \"{pan['cap']}\"")
        L.append(f"Scene: {pan['scene']}")
        L += pan["lines"]; L.append("")
    open(os.path.join(out, f"01-{p['num']}-{p['slug']}.prompt.md"), "w").write("\n".join(L).rstrip()+"\n")
    print(p['num'], n, p['slug'])

# style guide
S = ["# SE Studio comic — style guide", "",
 "Every page prompt in this folder repeats these rules word for word, so they stay consistent. Change them here first, then update the prompts.", "",
 f"## Format\n\n- Aspect ratio: {RATIO}.\n- Pages have 2–7 panels depending on how much the lesson covers; the cover is a single splash.\n- Layouts vary page to page (wide banners, tall columns, insets, slanted gutters) so the comic doesn't feel like a grid.\n- File names: `01-NN-<topic>.png`, where NN is the topic's position in `course.json` plus one (00 is the cover). Each image has a matching `.prompt.md`.",
 "", "## Art style\n\n" + STYLE, "", "## Cast\n\n" + CAST.split("\n",1)[1], "",
 "## World\n\n" + "\n".join(f"- **{k}**: {v}" for k,v in SETTINGS.items()), "",
 "## Story\n\n" + STORY, "", "## Text\n\n" + TEXT, "",
 "## References\n\n- `01-Maya.png`: Maya's face, hair, and outfit. Attach to every page.\n- `01-01-home.png`: the approved 16:9 page; use it as the art-style and cast reference for every page.\n- `layouts/01-NN-layout.png`: a wireframe of each page's exact panel boxes. Attach it so the generator copies the uneven panel sizes instead of falling back to an even grid. Panel boxes live in one table, so wireframes and prompts always agree."]
open(os.path.join(out, "STYLE.md"), "w").write("\n".join(S)+"\n")
