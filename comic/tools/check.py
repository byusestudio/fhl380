"""Find comic pages that are missing or out of date.

  python3 comic/tools/check.py                  # report (run from the repo root)
  python3 comic/tools/check.py --record 05 12   # after approving new images: record what they were drawn from
  python3 comic/tools/check.py --record all

comic/sources.json stores, for each page, hashes of the lesson it was drawn from, of its page entry in
tools/ (captions, scenes, layout rows), and of the approved image. The report compares them with today's files.
"""
import sys, os, re, json, hashlib, glob, importlib, datetime, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for f in sorted(glob.glob(os.path.join(HERE, "pages_*.py"))):
    importlib.import_module(os.path.basename(f)[:-3])
from pages_a import P
from rows import R
from common import IMG_EXT
COMIC = os.path.dirname(HERE)
REPO = os.path.dirname(COMIC)
MANIFEST = os.environ.get("COMIC_MANIFEST") or os.path.join(COMIC, "sources.json")

def sha(path):
    try: return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    except FileNotFoundError: return None
def page_sha(p):
    d = {k: p[k] for k in ("slug", "title", "source", "settings", "panels")}  # not num: renumbering is not an edit
    d["rows"] = R.get(p["num"])
    return hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
def last_commit(path):
    r = subprocess.run(["git", "log", "-1", "--format=%h", "--", path], cwd=REPO, capture_output=True, text=True)
    return r.stdout.strip() or None
def image(p): return os.path.join(COMIC, f"01-{p['num']}-{p['slug']}{IMG_EXT}")
def lesson_sha(p):
    # Ignore the lesson's own comic image line, so adding or moving it doesn't count as a content change.
    try: text = open(os.path.join(REPO, p["source"]), encoding="utf-8").read()
    except FileNotFoundError: return None
    text = "\n".join(l for l in text.split("\n") if not re.search(r"comic/01-\d\d-[\w-]+\.jpg", l))
    return hashlib.sha256(text.encode()).hexdigest()[:16]
def comic_link(p): return f"comic/{os.path.basename(image(p))})"
def current(p):
    return dict(lesson=lesson_sha(p), page=page_sha(p), image=sha(image(p)))

pages = {p["num"]: p for p in P}
man = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}

if len(sys.argv) > 1 and sys.argv[1] == "--record":
    which = sorted(pages) if sys.argv[2:] == ["all"] else sys.argv[2:]
    for n in which:
        p = pages[n]; cur = current(p)
        if not cur["image"]: sys.exit(f"page {n}: no image at {image(p)}")
        man[n] = dict(source=p["source"], lesson_commit=last_commit(p["source"]), **cur, recorded=datetime.date.today().isoformat())
        print("recorded", n, p["slug"])
    json.dump(dict(sorted(man.items())), open(MANIFEST, "w"), indent=1); open(MANIFEST, "a").write("\n")
    sys.exit()

problems = 0
def say(n, msg):
    global problems; problems += 1; print(f"  {n}: {msg}")

course = json.load(open(os.path.join(REPO, "course.json")))
topics = [t for m in course["modules"] for t in m["topics"]]
by_source = {p["source"]: p for p in P if p["num"] != "00"}
print("Course topics:")
for i, t in enumerate(topics, 1):
    n = f"{i:02d}"; p = by_source.get(t["path"])
    if not p: say(n, f"NO PAGE for \"{t['title']}\" ({t['path']}). Add one to tools/pages_*.py.")
    elif p["num"] != n: say(n, f"NUMBER MISMATCH: \"{t['title']}\" is topic {n} in course.json but page {p['num']} in tools/. Topics were inserted or moved; ask before renumbering files.")
for p in P:
    if p["num"] != "00" and p["source"] not in [t["path"] for t in topics]:
        say(p["num"], f"ORPHAN: source {p['source']} is no longer in course.json.")

print("Pages:")
for n, p in sorted(pages.items()):
    cur, rec = current(p), man.get(n)
    if not os.path.exists(os.path.join(COMIC, f"01-{n}-{p['slug']}.prompt.md")): say(n, "NO PROMPT: run render.py.")
    if not cur["image"]: say(n, "NO IMAGE: generate it."); continue
    if not os.path.exists(os.path.join(REPO, p["source"])):
        say(n, f"NO LESSON: {p['source']} doesn't exist."); continue
    if n != "00" and comic_link(p) not in open(os.path.join(REPO, p["source"]), encoding="utf-8").read():
        say(n, f"NO LINK: {p['source']} doesn't show its comic. Add `![{p['title']} comic](<relative path>/comic/{os.path.basename(image(p))})` under its # heading.")
    if not rec: say(n, "NOT RECORDED: check the image, then run check.py --record " + n); continue
    if cur["lesson"] != rec["lesson"]: say(n, f"LESSON CHANGED since {rec['recorded']}: run `git diff {rec.get('lesson_commit') or 'HEAD'} -- {p['source']}` and compare with the page's captions; update tools/ if needed.")
    if cur["page"] != rec["page"]: say(n, "PAGE EDITED in tools/ since the image was made: re-render and regenerate the image.")
    if cur["image"] != rec["image"]: say(n, "IMAGE REPLACED but not recorded: check it, then run check.py --record " + n)
print("All pages are current." if not problems else f"{problems} item(s) to look at.")
