# Customer Identification (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/customer-identification.png` (panel layout wireframe).
Output name: `customer-identification.jpg` (save it with `python3 comic/tools/save.py <download> customer-identification`)
Source: `instruction/customer-identification/customer-identification.md`
Panels: 5

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/customer-identification.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 40% of the height (40% tall), containing panel 1 (60% wide), panel 2 (40% wide), left to right.
- Row 2: top 40% to 100% of the height (60% tall), containing panel 3 (25% wide), panel 4 (50% wide), panel 5 (25% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables; and a village near the relief camp with a small market, simple homes, a hand-pump water well, and a cell tower.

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

**Panel 1 — Narrow it**
Caption: "1. "HUNGRY PEOPLE" IS NOT A CUSTOMER."
Scene: A funnel: "EVERYONE" → "HUNGRY PEOPLE" → one highlighted person "PRIMARY CUSTOMER". Banner: "SOLVE 100% FOR A FEW, NOT 10% FOR EVERYONE."
Maya's balloon: "WHO FEELS THE PROBLEM MOST?"

**Panel 2 — Four layers**
Caption: "2. PROFILE IN FOUR LAYERS."
Scene: A 2×2 card grid: "ENVIRONMENT" (signal bars), "MOTIVATIONS" (heart), "BEHAVIORS" (footprints), "PAIN POINTS" (lightning).

**Panel 3 — Ecosystem**
Caption: "3. MAP EVERY STAKEHOLDER."
Scene: Three linked circles: "DECISION-MAKERS", "DIRECT USERS", "BENEFICIARIES". A doctor with a tablet; a smiling patient.
Lina's balloon: "IF IT'S HARD FOR THE DOCTOR, THE PATIENT LOSES."

**Panel 4 — Persona**
Caption: "4. BUILD A PERSONA FROM REAL RESEARCH."
Scene: CASE STUDY. Large panel. SAMUEL, a 50-year-old farmer, stands by a broken hand-pump well holding a basic phone. A pinned persona card: "SAMUEL, 50 • VILLAGE WATER COMMITTEE", "BASIC ANDROID • < 500 MB/MONTH", "GOAL: WELL FIXED IN 48 HOURS", "FRUSTRATION: NGO LINE BUSY, NO UPDATES".

**Panel 5 — Design for him**
Caption: "5. THE PERSONA SHAPES THE DESIGN."
Scene: The team at a board: "OFFLINE-FIRST" (check), "SMS UPDATES" (check), "HEAVY WEB APP" (red X). Small inset: Samuel smiling at an SMS: "REPAIR CREW ARRIVES TOMORROW".
Maya's balloon: "WOULD SAMUEL UNDERSTAND THIS BUTTON?"
