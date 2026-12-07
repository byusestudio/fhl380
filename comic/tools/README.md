# Comic prompt tools

All page prompts, `STYLE.md`, `cast.prompt.md`, and the layout wireframes are generated from these files. Edit the source here, then run these from the repo root:

```
python3 comic/tools/render.py comic              # rewrites comic/01-NN-*.prompt.md, cast.prompt.md, STYLE.md, index.html (viewer)
python3 comic/tools/wire.py comic/layouts NN ... # rewrites those pages' wireframes (needs Pillow); no page numbers = all pages
python3 comic/tools/save.py <download> NN         # save a generated image as comic/01-NN-<topic>.jpg (or 'cast')
python3 comic/tools/check.py                     # missing pages, changed lessons, unrecorded images
python3 comic/tools/check.py --record NN ...     # after approving an image ("all" for every page)
```

- `common.py`: aspect ratio, art style, cast, settings, ongoing story, text rules, and reference file names (shared by every page).
- `story.py`: `CANON` (facts every page must agree with) and `BEATS` (one line per page of what happens). Rendered into `STYLE.md`.
- `pages_a.py` (pages 00–04), `pages_b.py` (05–16): each page's panels, captions, scenes, and balloons. Put new topics in `pages_c.py` and later files; `render.py` and `check.py` load every `pages_*.py`.
- `rows.py`: row-based panel layouts (row heights and panel widths, in %). Every page except 00 and 01 needs an entry.
- `boxes.py`: exact panel boxes (pages without one, i.e. the cover, use the `layout="..."` text in their `page(...)` call). Page 01 keeps its own column layout here; rows from `rows.py` override the rest.
- `render.py` / `wire.py`: write the prompts and the wireframe PNGs.
- `save.py`: saves a downloaded image into `comic/` as JPEG (quality 90) under the page's file name.
- `check.py`: compares `course.json`, the lessons, the page entries, and the images against `comic/sources.json`.
