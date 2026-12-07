# Page 05 — SE Studio Repositories (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-05-layout.png` (panel layout wireframe).
Output name: `01-05-cohort-repository.jpg` (save it with `python3 comic/tools/save.py <download> 05`)
Source: `instruction/cohort-repository/cohort-repository.md`
Panels: 3

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-05-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 62% of the height (62% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 62% to 100% of the height (38% tall), containing panel 2 (35% wide), panel 3 (65% wide), left to right.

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

**Panel 1 — Two repositories**
Caption: "1. SE STUDIO RUNS ON TWO REPOSITORIES."
Scene: Tall panel. Maya stands between two large glowing folders. Top folder "COHORT REPOSITORY" with a folder tree: "README.md", "teams/" → "blue/" → "frame", "research", "design", "validate", "final", plus "members/" and "resources/". Bottom folder "SOLUTION REPOSITORY" with drawers: "SOURCE CODE", "CI/CD WORKFLOWS", "INSTALL & DEPLOY SCRIPTS", "DOCS & MARKETING".
Maya's balloon: "ONE TRACKS HOW WE GET THERE. ONE IS WHAT WE SHIP."

**Panel 2 — Same layout**
Caption: "2. EVERY TEAM USES THE SAME FOLDERS, SO PEOPLE MOVE EASILY BETWEEN TEAMS."
Scene: Two team tables with identical five-drawer cabinets (FRAME, RESEARCH, DESIGN, VALIDATE, FINAL), one under a "BLUE TEAM" banner and one under "GREEN TEAM". Lina walks from one to the other carrying her laptop.
Lina's balloon: "SAME LAYOUT. I KNOW RIGHT WHERE TO LOOK!"

**Panel 3 — Works everywhere**
Caption: "3. AUTOMATION LIVES WITH THE CODE, SO "IT WORKS ON MY MACHINE" GOES AWAY."
Scene: A tiny faded inset: Jay shrugging at a laptop, "WORKS ON MY MACHINE?", red X. Main: Maya presses a green "DEPLOY" button and the Clinic Supply App appears on three screens: "DEV", "STAGING", "PRODUCTION", each with a check.
Maya's balloon: "SAME CODE. SAME SCRIPTS. EVERY ENVIRONMENT."
