# Comic prompt tools

All page prompts, `STYLE.md`, `cast.prompt.md`, and the layout wireframes are generated from these files. Edit the source here, then run these from the repo root:

```
python3 comic/tools/render.py comic              # rewrites comic/<slug>.prompt.md, cast.prompt.md, STYLE.md, index.html (viewer)
python3 comic/tools/wire.py comic/layouts <slug> ... # rewrites those pages' wireframes (needs Pillow); none = all pages
python3 comic/tools/save.py <download> <slug>     # save a generated image as comic/<slug>.jpg (or 'cast')
python3 comic/tools/stars.py <topic>             # plan a page from the lesson's ⭐ headings (README workflow D)
python3 comic/tools/check.py                     # missing pages, changed lessons, unrecorded images
python3 comic/tools/check.py --record <slug> ... # after approving an image ("all" for every page)
```

- `common.py`: aspect ratio, art style, cast, settings, ongoing story, text rules, and reference file names (shared by every page).
- `story.py`: `CANON` (facts every page must agree with) and `BEATS` (one line per page of what happens, keyed by slug). Rendered into `STYLE.md` in course order.
- `pages_a.py`, `pages_b.py`: each page's panels, captions, scenes, and balloons, keyed by slug (the lesson's folder name). Put new topics in `pages_c.py` or later files; which file and where in it doesn't matter.
- `catalog.py`: loads every `pages_*.py` and sorts the pages into `course.json` order (cover first). Nothing stores a page's position.
- `rows.py`: row-based panel layouts (row heights and panel widths, in %), keyed by slug. Every page except `cover` and `home` needs an entry.
- `boxes.py`: exact panel boxes (pages without one, i.e. the cover, use the `layout="..."` text in their `page(...)` call). `home` keeps its own column layout here; rows from `rows.py` override the rest.
- `render.py` / `wire.py`: write the prompts and the wireframe PNGs.
- `save.py`: saves a downloaded image into `comic/` as JPEG (quality 90) under the page's file name.
- `stars.py`: lists a lesson's starred (⭐) sections, scores how significant each is, and suggests a `rows.py` layout with the most significant one as the hero.
- `check.py`: compares `course.json`, the lessons, the page entries, and the images against `comic/sources.json`.
