# Page 11 — Evidence Gathering (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-11-layout.png` (panel layout wireframe).
Output name: `01-11-evidence-gathering.jpg` (save it with `python3 comic/tools/save.py <download> 11`)
Source: `instruction/evidence-gathering/evidence-gathering.md`
Panels: 5

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-11-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 55% of the height (55% tall), containing panel 1 (35% wide), panel 2 (65% wide), left to right.
- Row 2: top 55% to 100% of the height (45% tall), containing panel 3 (25% wide), panel 4 (45% wide), panel 5 (30% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates); and a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables.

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

**Panel 1 — Why and how many**
Caption: "1. TURN A HUNCH INTO EVIDENCE: QUALITATIVE TELLS US WHY, QUANTITATIVE TELLS US HOW MANY."
Scene: Tall panel. Top: Nurse Grace tells Maya a story. Bottom: a bar chart card "RECORDS LOST PER MONTH" and a survey card "n = 50".
Nurse Grace's balloon: "LAST WEEK WE LOST A PATIENT'S FILE AGAIN."

**Panel 2 — Methods**
Caption: "2. GATHER EVIDENCE FOUR WAYS."
Scene: Four icon cards: "INTERVIEWS", "SURVEYS", "OBSERVATION", "SECONDARY RESEARCH". Maya quietly shadows a clinic worker.
Maya's balloon: "TELL ME ABOUT A TIME THE SYSTEM GOT IN YOUR WAY."

**Panel 3 — Tagging**
Caption: "3. TAG QUOTES TO FIND PATTERNS."
Scene: Sticky-note quotes with colored tags "SECURITY", "PRIVACY", "SPEED"; a tally circles SECURITY as the most common.

**Panel 4 — Triangulate**
Caption: "4. WHEN SOURCES AGREE, THE EVIDENCE IS STRONG."
Scene: A triangle: "INTERVIEWS: FORM IS CONFUSING", "ANALYTICS: 45% QUIT HALFWAY", "OBSERVATION: USERS ASK FOR HELP", pointing to center "FIX THE FORM".

**Panel 5 — Example**
Caption: "5. EXAMPLE: LITERACY TRACKING IN REFUGEE CAMPS."
Scene: CASE STUDY. A field worker carries paper folders between tents. Cards: "3 INTERVIEWS: PROGRESS LOST BETWEEN CAMPS" + "SURVEY OF 25: 72% LOSE A REPORT MONTHLY" → "JUSTIFIED FRAME".
Maya's balloon: "STORIES PLUS NUMBERS MAKE A DEFENSIBLE CASE."
