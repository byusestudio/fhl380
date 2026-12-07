# Constraint Identification (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/constraint-identification.png` (panel layout wireframe).
Output name: `constraint-identification.jpg` (save it with `python3 comic/tools/save.py <download> constraint-identification`)
Source: `instruction/constraint-identification/constraint-identification.md`
Panels: 7

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/constraint-identification.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 34% of the height (34% tall), containing panel 1 (62% wide), panel 2 (38% wide), left to right.
- Row 2: top 34% to 62% of the height (28% tall), containing panel 3 (68% wide), panel 4 (32% wide), left to right.
- Row 3: top 62% to 100% of the height (38% tall), containing panel 5 (25% wide), panel 6 (33% wide), panel 7 (42% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates).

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

**Panel 1 — Real conditions**
Caption: "1. A SOLUTION MUST FIT THE WORLD IT ENTERS."
Scene: Maya sketches the Clinic Supply App in a notebook, then looks up at an old phone showing "NO SIGNAL" and "LOW MEMORY".
Maya's balloon: "WAIT. WE HAVE TO WORK WITH REAL CONDITIONS."

**Panel 2 — Listen**
Caption: "2. ASK THE PEOPLE ON THE GROUND."
Scene: Nurse Grace and a clinic elder talk with Maya.
Nurse Grace's balloon: "SIGNAL COMES AND GOES, AND WE PROTECT MOTHERS' DETAILS."

**Panel 3 — Five categories**
Caption: "3. NAME THE CONSTRAINTS UP FRONT."
Scene: A fenced field with a phone labeled "POSSIBLE APP" in the middle. Five signs on the fence: "TECHNICAL: OLD PHONES, WEAK SIGNAL", "LEGAL: KEEP DATA IN-COUNTRY", "ETHICAL: PROTECT VULNERABLE FAMILIES", "SOCIAL: LOCAL LANGUAGE, TRUST", "HISTORICAL: PAST EVENTS SHAPE TRUST".

**Panel 4 — History**
Caption: "4. HISTORY SHAPES CONSTRAINTS TOO."
Scene: The same clinic elder from panel 2 shares an oral history with Maya on a bench outside the clinic. Behind them, two small memory bubbles drawn in sepia: one of a village that never had landlines, one of officials taking down names. Each leads by an arrow to a green card: "MOBILE-FIRST" and "NO ID COLLECTION". Maya listens and takes notes.
Maya's balloon: "DOES THIS CHANGE WHAT WE BUILD?"

**Panel 5 — Research**
Caption: "5. UNCOVER THEM EARLY."
Scene: Cards: "INTERVIEW STAKEHOLDERS", "PESTLE CHECKLIST" (Political, Economic, Social, Technological, Legal, Environmental), "PRE-MORTEM: WHY DID IT FAIL?"

**Panel 6 — Pivot**
Caption: "6. DESIGN AROUND THEM."
Scene: Jay and Lina show an updated screen: "OFFLINE-FIRST", "LIGHTWEIGHT", "LOCAL LANGUAGE", "ANONYMOUS IDS", "MINIMAL DATA".
Lina's balloon: "DESIGN AROUND IT. BUDGET FOR IT."

**Panel 7 — Pilot**
Caption: "7. CHECK FEASIBILITY, THEN PILOT SMALL."
Scene: A sign "FEASIBLE?" splits to "YES: PILOT AT 1–2 CLINICS" and "NO: PIVOT EARLY". Nurse Grace records a delivery on her phone; a small card "SENDS WHEN SIGNAL RETURNS".
Maya's balloon: "FINDING A DEAL-BREAKER EARLY IS PROGRESS."
