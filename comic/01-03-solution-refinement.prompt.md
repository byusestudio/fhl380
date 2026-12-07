# Page 03 — Refinement Process (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-03-layout.png` (panel layout wireframe).
Output name: `01-03-solution-refinement.jpg` (save it with `python3 comic/tools/save.py <download> 03`)
Source: `instruction/solution-refinement/solution-refinement.md`
Panels: 5

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-03-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 30% of the height (30% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 30% to 70% of the height (40% tall), containing panel 2 (60% wide), panel 3 (40% wide), left to right.
- Row 3: top 70% to 100% of the height (30% tall), containing panel 4 (35% wide), panel 5 (65% wide), left to right.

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

**Panel 1 — Working blocks**
Caption: "1. EACH TEAM FRAMES A PROBLEM, THEN REFINES IT THROUGH FIVE 2–3 WEEK WORKING BLOCKS."
Scene: Wide banner. Small teams of 2–3 hold posters: "CLINIC SUPPLY NETWORK", "FOOD PANTRY NETWORK", "CONNECTING FAMILIES", "DIGITAL LITERACY". A path of five stepping-stone cards climbs to the right: "1 FRAME" (target), "2 RESEARCH" (magnifying glass), "3 DESIGN" (blueprint), "4 VALIDATE" (shield check), "5 FINALIZE" (flag). Maya walks the path carrying a document that grows from a thin sheet into a thick binder. A sign: "BROAD → DETAILED".

**Panel 2 — Merge**
Caption: "2. TEAMS WITH RELATED IDEAS MERGE INSTEAD OF COMPETING."
Scene: Large panel. A funnel of colored idea cards combining into fewer, thicker cards, ending at one glowing card "ONE UNIFIED PROPOSAL" with a check. A green loop arrow: "COMBINE & ITERATE". In front, Jay and Lina shake hands while joining two posters.
Jay's balloon: "YOUR PANTRY DATA + OUR CLINIC DELIVERY ROUTES?"

**Panel 3 — Just in time**
Caption: "3. LESSONS ARRIVE JUST IN TIME FOR EACH BLOCK."
Scene: Ben hands Maya a yellow toolbox labeled "THIS BLOCK'S TOOLS". Her laptop shows: "ARCHITECTURE", "SECURITY", "UX MOCKUPS", "COST ESTIMATE", each checked.
Maya's balloon: "EXACTLY WHAT I NEED, RIGHT WHEN I NEED IT!"

**Panel 4 — Pivot**
Caption: "4. ONE PROJECT IS CHOSEN. THE WHOLE COHORT REORGANIZES TO BUILD IT."
Scene: A board with two columns. Navy "FEATURE TEAMS": "COMMUNICATION", "DATA MANAGEMENT", "SCHEDULING". Teal "STRUCTURAL TEAMS": "HCI", "SECURITY", "DEVOPS", "QUALITY". Maya points at it.
Maya's balloon: "FEATURES SERVE USERS. STRUCTURE KEEPS IT SOLID."

**Panel 5 — Payoff**
Caption: "5. NO "TOO MANY COOKS": FOCUSED TEAMS PLUS SHARED GUARDRAILS."
Scene: A tiny faded inset of chefs bumping around one pot with a red X. Main: the cohort working smoothly; a laptop shows a board "TO DO / DOING / DONE".
Maya's balloon: "FROM MANY IDEAS TO ONE MISSION!"
