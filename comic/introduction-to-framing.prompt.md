# Introduction to Framing (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/introduction-to-framing.png` (panel layout wireframe).
Output name: `introduction-to-framing.jpg` (save it with `python3 comic/tools/save.py <download> introduction-to-framing`)
Source: `instruction/introduction-to-framing/introduction-to-framing.md`
Panels: 4

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/introduction-to-framing.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 65% of the height (65% tall), containing panel 1 (70% wide), panel 2 (30% wide), left to right.
- Row 2: top 65% to 100% of the height (35% tall), containing panel 3 (40% wide), panel 4 (60% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables; and a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates).

Ongoing story: the cohort's project is the "CLINIC SUPPLY NETWORK", an affordable shared inventory app that helps rural clinics near the relief camp get food and medical supplies before they run out. When the lesson uses a different example, show it as a CASE STUDY panel: clearly sepia-toned (browns and creams, unlike the full-color story panels) with a small "CASE STUDY" tag on the caption box. Case-study people are not the cast.

Recurring cast (draw each one the same way every time they appear):
- MAYA (hero, match the attached character reference `maya.jpg`): young software engineer, warm brown skin, dark curly hair always in a messy top bun, small gold hoop earrings, blue button-up work shirt with rolled sleeves, often carrying a silver laptop.
- BEN (mentor): friendly man in his 40s with a short brown beard, tan baseball cap, gray t-shirt, orange safety vest.
- ROSA (community partner): woman in her 50s with short wavy gray hair, round glasses, gold earrings, mauve blazer over a white top.
- JAY (teammate): young man with short dark curly hair, round black glasses, orange safety vest.
- LINA (teammate): young woman with long straight dark hair in a ponytail, orange safety vest.
- NURSE GRACE (clinic partner): woman in light blue scrubs with a stethoscope and short natural hair.
Other students wear orange safety vests. Show diverse ages and backgrounds.
Unnamed characters (directors, elders, farmers, clinic staff) must look clearly different from every named cast member: different hair, face, clothing, and build.
Match every named cast member to the attached cast sheet `cast.jpg`.

All text must be spelled exactly as written below, in uppercase comic lettering unless shown otherwise. Keep text short and legible. Do not add other words. Do not use real company logos or brand names.

**Panel 1 — Frame first**
Caption: "1. BEFORE ANY CODE, WE FRAME THE PROBLEM."
Scene: Wide shot. Jay and Lina crowd a whiteboard scribbled with "NoSQL?", "REACT?", "CLOUD?". Maya holds up an empty wooden picture frame so Nurse Grace, working at the clinic, appears inside it. A small two-part card in the corner: "TODAY" (stressed, stacks of paper) → bridge "THE GAP WE FRAME" → "BETTER TOMORROW" (calm, organized).
Maya's balloon: "WAIT. WHAT PROBLEM ARE WE SOLVING?"

**Panel 2 — User view**
Caption: "2. FRAME IT FROM THE USER'S VIEW."
Scene: Two cards. Red header "TECH FRAME": "BUILD A NoSQL DATABASE WITH OFFLINE SYNC." with a red X. Green header "USER FRAME": "A NURSE MUST RECORD PATIENT DATA DURING POWER OUTAGES." with a check. Nurse Grace writes by lantern light.

**Panel 3 — Solutioneering**
Caption: "3. AVOID "SOLUTIONEERING": LOVING A TOOL, THEN HUNTING FOR A PROBLEM."
Scene: Humorous beat. Jay hugs a giant shiny hammer labeled "COOL TECH" and eyes everything like a nail. Maya gently lowers it.
Maya's balloon: "LET THE PROBLEM PICK THE TECHNOLOGY."

**Panel 4 — Five whys**
Caption: "4. DIG PAST THE SYMPTOM."
Scene: CASE STUDY. A farmer holds a phone with a loading spinner. A short ladder of "WHY?" signs leads down to "REAL PROBLEM: CAN'T CHECK CROP PRICES BEFORE MARKET CLOSES".
Farmer's balloon: "THE WEBSITE IS SLOW."
