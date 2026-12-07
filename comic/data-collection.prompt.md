# Page 16 — Data Collection (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-16-layout.png` (panel layout wireframe).
Output name: `01-16-data-collection.jpg` (save it with `python3 comic/tools/save.py <download> 16`)
Source: `instruction/data-collection/data-collection.md`
Panels: 7

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-16-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 30% of the height (30% tall), containing panel 1 (22% wide), panel 2 (50% wide), panel 3 (28% wide), left to right.
- Row 2: top 30% to 72% of the height (42% tall), containing panel 4 (45% wide), panel 5 (25% wide), panel 6 (30% wide), left to right.
- Row 3: top 72% to 100% of the height (28% tall), containing panel 7 (100% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables; and a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates).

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

**Panel 1 — Storm**
Caption: "1. AFTER A STORM, THE TEAM RACES TO SUPPLY THE CLINICS."
Scene: Ben and Lina hand Maya a paper delivery log, a supply spreadsheet printout, and a warehouse sensor readout.
Maya's balloon: "WHERE DOES EACH FACT BEGIN?"

**Panel 2 — Two NGOs**
Caption: "2. TWO PARTNER NGOS REPORT DELIVERIES IN DIFFERENT FORMATS."
Scene: Two record cards from different partners: "NGO A • Date_Delivered: 2025-01-14 • 10 kg" and "NGO B • timestamp: 01/14/2025 10:30 • 22 lb". Jay frowns at them.

**Panel 3 — Velocity**
Caption: "3. HOW MUCH DATA, HOW FAST?"
Scene: A wave of incoming update cards labeled "SURGE!" hits a buffer box "QUEUE" feeding "SCALABLE SERVER".
Jay's balloon: "BUFFER THE SURGE."

**Panel 4 — Source to sink**
Caption: "4. MAP THE JOURNEY FROM SOURCE TO SINK."
Scene: Large map. Left "SOURCES": "PAPER LOG", "SPREADSHEET", "SENSOR". Center: a laptop "CLINIC SUPPLY APP: COLLECT • STANDARDIZE • COMBINE". Right "SINK": "SECURE STORAGE" and "REPORTS". A bottom arrow strip: "SOURCE → FLOW → SINK".

**Panel 5 — Standardize**
Caption: "5. STANDARDIZE: ONE DATE FORMAT, ONE UNIT."
Scene: Cards: "DATE → 2025-01-14 (ISO 8601)", "22 lb × 0.4536 ≈ 10.0 kg", then "COMBINED TOTAL (2 DELIVERIES): 10.0 kg + 10.0 kg = 20.0 kg" with a check.
Maya's balloon: "ONE FORMAT. A TOTAL WE CAN TRUST."

**Panel 6 — Validate**
Caption: "6. CLEAN, VALIDATE, AND PROTECT."
Scene: A gate labeled "VALIDATION". Records go in: one duplicate (red), one missing date (red), good ones (green). Out come clean records with masked IDs "C-104", "C-207". Tags: "REMOVE DUPLICATES", "FLAG MISSING DATA", "MASK NAMES".

**Panel 7 — Payoff**
Caption: "7. GOOD DATA GETS HELP WHERE IT'S NEEDED."
Scene: Wide panel. A dashboard "CLINIC SUPPLY NETWORK" shows "18 CLINICS SUPPLIED" and a map route to a rural clinic marked delivered. Nurse Grace receives a box from Ben.
Maya's balloon: "CLEAN DATA, REAL DELIVERIES."
