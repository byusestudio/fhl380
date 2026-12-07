# Comic prompt tools

All page prompts, `STYLE.md`, and the layout wireframes are generated from these files. Edit the source here, then re-run both commands from the repo root:

```
python3 comic/tools/render.py comic          # rewrites comic/01-NN-*.prompt.md and comic/STYLE.md
python3 comic/tools/wire.py comic/layouts    # rewrites comic/layouts/01-NN-layout.png (needs Pillow)
```

- `common.py`: aspect ratio, art style, cast, settings, ongoing story, text rules (shared by every page).
- `pages_a.py` (pages 00–04) and `pages_b.py` (05–17): each page's panels, captions, scenes, and balloons.
- `rows.py`: row-based panel layouts (row heights and panel widths, in %). Used for every page except 01.
- `boxes.py`: exact panel boxes; page 01 keeps its own column layout here. Rows from `rows.py` override the rest.
- `layouts.py`: older prose layouts, kept only for the cover's layout text.
- `render.py` / `wire.py`: write the prompts and the wireframe PNGs.
