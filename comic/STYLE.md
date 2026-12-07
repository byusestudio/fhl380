# SE Studio comic — style guide

Every page prompt in this folder repeats these rules word for word, so they stay consistent. Change them here first, then update the prompts.

## Format

- Aspect ratio: landscape 16:9 (1920×1080).
- Pages have 2–7 panels depending on how much the lesson covers; the cover is a single splash.
- Layouts vary page to page (wide banners, tall columns, insets, slanted gutters) so the comic doesn't feel like a grid.
- File names: `01-NN-<topic>.png`, where NN is the topic's position in `course.json` plus one (00 is the cover). Each image has a matching `.prompt.md`.

## Art style

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

## Cast

- MAYA (hero, match the attached character reference `01-Maya.png`): young software engineer, warm brown skin, dark curly hair always in a messy top bun, small gold hoop earrings, blue button-up work shirt with rolled sleeves, often carrying a silver laptop.
- BEN (mentor): friendly man in his 40s with a short brown beard, tan baseball cap, gray t-shirt, orange safety vest.
- ROSA (community partner): woman in her 50s with short wavy gray hair, round glasses, gold earrings, mauve blazer over a white top.
- JAY (teammate): young man with short dark curly hair, round black glasses, orange safety vest.
- LINA (teammate): young woman with long straight dark hair in a ponytail, orange safety vest.
- NURSE GRACE (clinic partner): woman in light blue scrubs with a stethoscope and short natural hair.
Other students wear orange safety vests. Show diverse ages and backgrounds.

## World

- **campus**: a sunny university campus with a white clock tower, leafy trees with yellow blossoms, and mountains in the distance
- **camp**: a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables
- **clinic**: a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates)
- **village**: a village near the relief camp with a small market, simple homes, a hand-pump water well, and a cell tower
- **office**: the lobby and elevator of a city NGO office, bright and modern

## Story

Ongoing story: the cohort's project is the "CLINIC SUPPLY NETWORK", an affordable shared inventory app that helps rural clinics near the relief camp get food and medical supplies before they run out. When the lesson uses a different example, show it as a CASE STUDY panel: slightly muted, sepia-tinted colors and a small "CASE STUDY" tag on the caption box.

## Text

All text must be spelled exactly as written below, in uppercase comic lettering unless shown otherwise. Keep text short and legible. Do not add other words. Do not use real company logos or brand names.

## References

- `01-Maya.png`: Maya's face, hair, and outfit. Attach to every page.
- `01-01-home.png`: the approved 16:9 page; use it as the art-style and cast reference for every page.
- `layouts/01-NN-layout.png`: a wireframe of each page's exact panel boxes. Attach it so the generator copies the uneven panel sizes instead of falling back to an even grid. Panel boxes live in one table, so wireframes and prompts always agree.
