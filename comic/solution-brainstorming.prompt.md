# Solution Brainstorming (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/solution-brainstorming.png` (panel layout wireframe).
Output name: `solution-brainstorming.jpg` (save it with `python3 comic/tools/save.py <download> solution-brainstorming`)
Source: `instruction/solution-brainstorming/solution-brainstorming.md`
Panels: 4

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/solution-brainstorming.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 40% of the height (40% tall), containing panel 1 (30% wide), panel 2 (70% wide), left to right.
- Row 2: top 40% to 100% of the height (60% tall), containing panel 3 (70% wide), panel 4 (30% wide), left to right.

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

**Panel 1 — Worth solving**
Caption: "1. FIND A PROBLEM WORTH SOLVING THAT A BIG, PART-TIME TEAM CAN BUILD."
Scene: The cohort at a wooden worktable in the relief camp. Jay holds up a flashy sketch of a game app with a red X over it. Two small cards on the table: "12–50 ENGINEERS" (group icon) and "~10 HOURS/WEEK EACH" (clock icon).
Maya's balloon: "NOT JUST COOL. IT HAS TO SERVE."

**Panel 2 — Four pillars**
Caption: "2. FILTER EVERY IDEA THROUGH FOUR PILLARS."
Scene: Four stone pillars in a row, each with a plaque: "SOCIETAL NEED" (heart icon), "A GAP IN EXISTING SOLUTIONS" (magnifying glass), "COMMUNITY FIT, NOT PROFIT" (people icon), "SCOPE FOR THE COHORT" (puzzle-pieces icon). Idea cards float toward them: a blank card with a game-controller icon bounces off with a red X; a card with a clinic-and-supply-crate icon passes through with a green check. Ben stands beside the pillars.
Ben's balloon: "MISS ONE PILLAR AND THE PROJECT STRUGGLES."

**Panel 3 — Examples**
Caption: "3. EACH EXAMPLE MEETS A REAL NEED AT LOW COST."
Scene: HERO panel, wide, outside the clinic. The cohort, Rosa, and Nurse Grace gather around a big comparison board with four column headings: "IDEA", "INFRASTRUCTURE", "DEPLOYMENT", "COMMUNITY FIT". Rows: "LOCAL FOOD PANTRY NETWORK" | "FREE TIER + PWA" | "LOW" (green) | "HIGH"; "OFFLINE MEDICAL REFERENCE" | "LOCAL-FIRST + P2P" | "MEDIUM" (yellow) | "HIGH"; "NEIGHBORHOOD EMERGENCY MESH" | "P2P OVER BLUETOOTH" | "HIGH" (red) | "HIGH"; and a highlighted last row "CLINIC SUPPLY NETWORK" | "LOCAL-FIRST + FREE TIER" | "LOW" (green) | "HIGH", which Maya circles with a marker. No board title and no other words.
Nurse Grace's balloon: "OUR CLINIC NEEDS THAT ONE!"

**Panel 4 — AI multiplier**
Caption: "4. USE AI TO FIND RIVALS, DRAFT MODULES, AND ESTIMATE COST."
Scene: Jay at his laptop; the screen shows a friendly robot icon. Three small cards beside it: "EXISTING SOLUTIONS?", "MODULES FOR 40+ DEVELOPERS", "COST AT 1,000 USERS".
Jay's balloon: "NOW MAKE IT CHEAPER AND MORE DECENTRALIZED."
