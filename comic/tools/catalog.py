"""Load every page entry and put the pages in course order.

Files are named by topic slug (the lesson's folder name), never by position, so adding, removing or
reordering topics in course.json never renames anything. Order comes from course.json each time.
"""
import os, glob, importlib, json
HERE = os.path.dirname(os.path.abspath(__file__))
COMIC = os.path.dirname(HERE)
REPO = os.path.dirname(COMIC)

def topics():
    course = json.load(open(os.path.join(REPO, "course.json")))
    return [t for m in course["modules"] for t in m["topics"]]

def load():
    """Return (pages, topics). Pages are sorted: cover, then course order, then pages no longer in the course.
    Each page gets p["pos"]: 0 for the cover, 1.. for its course position, None if it is not in course.json."""
    for f in sorted(glob.glob(os.path.join(HERE, "pages_*.py"))):
        importlib.import_module(os.path.basename(f)[:-3])
    from pages_a import P
    ts = topics()
    pos = {t["path"]: i for i, t in enumerate(ts, 1)}
    slugs = [p["slug"] for p in P]
    assert len(slugs) == len(set(slugs)), f"duplicate page slugs: {slugs}"
    for p in P:
        p["pos"] = 0 if p["slug"] == "cover" else pos.get(p["source"])
    P.sort(key=lambda p: (p["pos"] is None, p["pos"] or 0, p["slug"]))
    return P, ts
