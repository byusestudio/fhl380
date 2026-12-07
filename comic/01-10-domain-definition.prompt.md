# Page 10 — Domain Definition (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-10-layout.png` (panel layout wireframe).
Output name: `01-10-domain-definition.jpg` (save it with `python3 comic/tools/save.py <download> 10`)
Source: `instruction/domain-definition/domain-definition.md`
Panels: 4

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-10-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 55% of the height (55% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 55% to 100% of the height (45% tall), containing panel 2 (30% wide), panel 3 (40% wide), panel 4 (30% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables.

Ongoing story: the cohort's project is the "CLINIC SUPPLY NETWORK", an affordable shared inventory app that helps rural clinics near the relief camp get food and medical supplies before they run out. When the lesson uses a different example, show it as a CASE STUDY panel: clearly sepia-toned (browns and creams, unlike the full-color story panels) with a small "CASE STUDY" tag on the caption box. Case-study people are not the cast.

Recurring cast (draw each one the same way every time they appear):
- MAYA (hero, match the attached character reference `01-Maya.jpg`): young software engineer, warm brown skin, dark curly hair always in a messy top bun, small gold hoop earrings, blue button-up work shirt with rolled sleeves, often carrying a silver laptop.
- BEN (mentor): friendly man in his 40s with a short brown beard, tan baseball cap, gray t-shirt, orange safety vest.
- ROSA (community partner): woman in her 50s with short wavy gray hair, round glasses, gold earrings, mauve blazer over a white top.
- JAY (teammate): young man with short dark curly hair, round black glasses, orange safety vest.
- LINA (teammate): young woman with long straight dark hair in a ponytail, orange safety vest.
- NURSE GRACE (clinic partner): woman in light blue scrubs with a stethoscope and short natural hair.
Other students wear orange safety vests. Show diverse ages and backgrounds.
Unnamed characters (directors, elders, farmers, clinic staff) must look clearly different from every named cast member: different hair, face, clothing, and build.
Match every named cast member to the attached cast sheet `01-cast.jpg`.

All text must be spelled exactly as written below, in uppercase comic lettering unless shown otherwise. Keep text short and legible. Do not add other words. Do not use real company logos or brand names.

**Panel 1 — Map the world**
Caption: "1. BEFORE CODE, MAP THE WORLD YOUR SOFTWARE LIVES IN."
Scene: Maya unrolls a big hand-drawn map labeled "OUR DOMAIN" across a camp table. Rosa and a supply manager lean in. A "PROJECT GLOSSARY" card is pinned beside it: "CLINIC", "BATCH", "DISTRIBUTION".
Maya's balloon: "LET'S AGREE ON WHAT EVERY WORD MEANS."

**Panel 2 — Nouns**
Caption: "2. NOUNS BECOME ENTITIES, LINKED BY RELATIONSHIPS."
Scene: Highlighted words float off an interview transcript into boxes: "CLINIC", "MEDICAL ORDER", "VACCINE", "BATCH". Lines connect them: "CLINIC —1:N— MEDICAL ORDER", "VOLUNTEER —N:M— TRAINING SESSION".

**Panel 3 — Verbs**
Caption: "3. VERBS BECOME WORKFLOWS."
Scene: Circle inset. A donation box rides a conveyor: "RECEIVED → SORTED → ALLOCATED → DELIVERED".

**Panel 4 — Keep it lean**
Caption: "4. MODEL THE CORE. LEAVE ROOM TO GROW."
Scene: A fence labeled "BOUNDED CONTEXT" around core boxes; an "HR MODULE" box outside with a red X. A "NOTIFICATION" box plugs into "SMS", "EMAIL", "PUSH". Sign: "AS-IS → TO-BE".
Jay's balloon: "ADD THE REST LATER."
