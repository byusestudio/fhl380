# Page 12 — Elevator Pitch (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-12-layout.png` (panel layout wireframe).
Output name: `01-12-elevator-pitch.jpg` (save it with `python3 comic/tools/save.py <download> 12`)
Source: `instruction/elevator-pitch/elevator-pitch.md`
Panels: 3

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-12-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 70% of the height (70% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 70% to 100% of the height (30% tall), containing panel 2 (40% wide), panel 3 (60% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: the lobby and elevator of a city NGO office, bright and modern; and a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates).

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

**Panel 1 — The elevator**
Caption: "1. YOU HAVE 30–60 SECONDS TO WIN SUPPORT."
Scene: Maya and an NGO director (an older man with silver hair, a short white beard, glasses, a gray suit and a red tie; clearly not Ben or Rosa) in a glass elevator. The floor buttons are four glowing cards: "1 PROBLEM", "2 SOLUTION", "3 VALUE", "4 ASK". A timer card: "0:60". Through the glass, a memory bubble of the clinic's empty medicine shelf.
Maya's balloon: "RURAL CLINICS RUN OUT OF MEDICINE. WE BUILT A SIMPLE APP THAT WARNS THEM BEFORE IT HAPPENS."

**Panel 2 — Traps**
Caption: "2. SKIP THE JARGON."
Scene: Humorous beat. A kind grandmother squints at Jay reciting "API! CI/CD! KUBERNETES!". Small cards with red Xs: "FEATURE DUMP", "JARGON", "MONOTONE".
Grandmother's balloon: "A KUBER-WHAT?"

**Panel 3 — The ask**
Caption: "3. ALWAYS END WITH AN ASK."
Scene: The elevator doors open. The director smiles and checks his calendar.
Maya's balloon: "DO YOU HAVE FIFTEEN MINUTES NEXT TUESDAY?"
Director's balloon: "LET'S MEET."
