"""Plan a page from a lesson's starred headings (README workflow D).

Every heading in the lesson that contains a star emoji (⭐) becomes one panel, in the lesson's order.
This prints each starred section's text, a significance score, and a suggested rows.py layout that
gives the most significant section the hero panel. Run from the repo root:

    python3 comic/tools/stars.py <topic title or slug>

The score is a starting point, not a rule: you choose the final layout in rows.py.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog import REPO, topics, load
from rows import R

STAR = re.compile(r"[⭐🌟★]")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
LEVEL_WEIGHT = {1: 1.0, 2: 1.0, 3: 0.75}   # deeper headings weigh 0.5

def find_topic(name):
    """Exact title or slug first; otherwise a unique partial match ("brainstorming" finds "Solution Brainstorming")."""
    key = name.strip().lower()
    ts = [(t, os.path.basename(os.path.dirname(t["path"]))) for t in topics()]
    for t, slug in ts:
        if key in (t["title"].lower(), slug):
            return t, slug
    hits = [(t, slug) for t, slug in ts if key in t["title"].lower() or key.replace(" ", "-") in slug]
    if len(hits) == 1: return hits[0]
    if hits: sys.exit(f"{name!r} matches several topics: " + ", ".join(t["title"] for t, _ in hits))
    sys.exit(f"No topic titled or slugged {name!r} in course.json")

def sections(md):
    """Yield (level, heading, body) for every starred heading. A section runs to the next heading of the same or
    higher level, or to the next starred heading, so a starred title (# ... ⭐) covers only its intro."""
    lines = md.splitlines()
    heads = [(i, len(m[1]), m[2]) for i, l in enumerate(lines) if (m := HEADING.match(l))]
    for k, (i, lvl, text) in enumerate(heads):
        if not STAR.search(text): continue
        end = next((j for j, l2, t2 in heads[k + 1:] if l2 <= lvl or STAR.search(t2)), len(lines))
        yield lvl, STAR.sub("", text).strip(), "\n".join(lines[i + 1:end])

def score(lvl, body):
    body = re.sub(r"```.*?```", "", body, flags=re.S)            # quizzes and code
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)              # images
    items = len(re.findall(r"^\s*(?:[-*]|\d+\.)\s+", body, re.M))
    rows = max(0, len([l for l in body.splitlines() if l.strip().startswith("|")]) - 2)
    words = len(re.findall(r"[A-Za-z0-9']+", body))
    return round(words * LEVEL_WEIGHT.get(lvl, 0.5) + 10 * (items + rows)), words, items, rows

def widths(scores):
    """Panel widths in one row, proportional to score, at least 20%, summing to 100."""
    tot = sum(scores)
    w = [max(20, round(100 * s / tot / 5) * 5) for s in scores]
    w[w.index(max(w))] += 100 - sum(w)
    return w

def chunk(xs, n=3):
    return [xs[i:i + n] for i in range(0, len(xs), n)]

def suggest(scores):
    """Rows in lesson order. The hero gets the tallest row. Panels before and after it share rows above and below,
    except that a single panel on one side (when the other side has panels too) joins the hero's row at 30%,
    so no row is a thin full-width strip."""
    if len(scores) == 1: return [(100, [100])]
    h = scores.index(max(scores))
    pre, post = scores[:h], scores[h + 1:]
    hero_row = [100]
    if pre and len(post) == 1: hero_row, post = [70, 30], []
    elif post and len(pre) == 1: hero_row, pre = [30, 70], []
    before, after = chunk(pre), chunk(post)
    others = before + after
    if not others: return [(100, hero_row)]
    hero_h = 60 if len(others) == 1 else 50
    rest = sum(sum(r) for r in others)
    hs = [max(20, round((100 - hero_h) * sum(r) / rest / 5) * 5) for r in others]
    hero_h = 100 - sum(hs)
    out = [(hs[i], widths(r)) for i, r in enumerate(before)]
    out.append((hero_h, hero_row))
    out += [(hs[len(before) + i], widths(r)) for i, r in enumerate(after)]
    return out

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    t, slug = find_topic(sys.argv[1])
    md = open(os.path.join(REPO, t["path"]), encoding="utf-8").read()
    secs = list(sections(md))
    if not secs: sys.exit(f"{t['path']} has no starred (⭐) headings.")
    print(f"# {t['title']}  (slug: {slug}, lesson: {t['path']})\n")
    scores = []
    for n, (lvl, head, body) in enumerate(secs, 1):
        s, w, i, r = score(lvl, body); scores.append(s)
        print(f"## Panel {n}: {head}  (h{lvl}; score {s} = {w} words, {i} list items, {r} table rows)\n")
        print(body.strip() + "\n")
    hero = scores.index(max(scores)) + 1
    print(f"Panels: {len(secs)}. Most significant: panel {hero} ({secs[hero - 1][1]}).")
    if len(secs) > 7: print("WARNING: more than 7 starred headings; pages hold 2-7 panels.")
    print(f'Suggested rows.py entry:\n"{slug}":' + str(suggest(scores)).replace(" ", "") + ",")
    pages = {p["slug"]: p for p in load()[0]}
    if slug in pages:
        n = len(pages[slug]["panels"])
        if n != len(secs): print(f"NOTE: the current page entry has {n} panels; the starred headings call for {len(secs)}.")
        if slug in R: print(f"Current rows.py entry: {R[slug]}")

if __name__ == "__main__":
    main()
