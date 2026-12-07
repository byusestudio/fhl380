# Solution Brainstorming (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/solution-brainstorming.png` (panel layout wireframe).
Output name: `solution-brainstorming.jpg` (save it with `python3 comic/tools/save.py <download> solution-brainstorming`)
Source: `instruction/solution-brainstorming/solution-brainstorming.md`
Panels: 6

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/solution-brainstorming.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 60% of the height (60% tall), containing panel 1 (18% wide), panel 2 (52% wide), panel 3 (30% wide), left to right.
- Row 2: top 60% to 100% of the height (40% tall), containing panel 4 (40% wide), panel 5 (35% wide), panel 6 (25% wide), left to right.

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

**Panel 1 — Ideas**
Caption: "1. WHICH HUMANITARIAN PROJECT IS WORTH BUILDING TOGETHER?"
Scene: The team in front of a whiteboard titled "PROJECT IDEAS" with sticky notes: "DISASTER ALERTS", "MOBILE CLINIC", "FOOD PANTRY NETWORK", "CLINIC SUPPLY NETWORK", "VOLUNTEER COORDINATION". Maya thinks, chin on hand.
Maya's balloon: "WHICH IDEA WILL LAST?"

**Panel 2 — Four pillars**
Caption: "2. FILTER EVERY IDEA THROUGH FOUR PILLARS."
Scene: Four tall cards side by side: "REAL SOCIAL NEED" (target icon), "A GAP IN EXISTING TOOLS" (magnifying glass), "COMMUNITY FIT, NOT PROFIT" (people), "RIGHT-SIZED: 12–50 PEOPLE, ~10 HRS/WEEK" (team icon). Arrows lead down to a green banner "IDEAS THAT FIT MOVE FORWARD".

**Panel 3 — Pick**
Caption: "3. THE CLINIC SUPPLY NETWORK PASSES."
Scene: Maya and Ben in front of the clinic. A small card with four green checks.
Maya's balloon: "RURAL CLINICS NEED AN AFFORDABLE, SHARED INVENTORY TOOL."

**Panel 4 — Modules**
Caption: "4. SPLIT IT INTO MODULES SO MANY PEOPLE CAN BUILD IN PARALLEL."
Scene: Two linked columns. Left "MODULES": "INVENTORY", "DELIVERY SCHEDULING", "REPORTING", "ONBOARDING & DOCS". Right "TEAMS": "TEAM A", "TEAM B", "TEAM C", "TEAM D", with arrows between. A cost card breaks the border: "HOSTING $0 • DATABASE $0 • DOMAIN ~$1–5 • TOTAL ~$0–5/MONTH" with a crossed-out server farm.

**Panel 5 — AI helps**
Caption: "5. AI HELPS EXPLORE. PEOPLE VERIFY."
Scene: Maya at her laptop with a friendly robot icon on screen. Cards: "COMPARE EXISTING TOOLS", "SKETCH THE ARCHITECTURE", "ESTIMATE COST", then "VERIFY SOURCES" with a green check.
Jay's balloon: "TRUST, BUT CHECK."

**Panel 6 — MVP**
Caption: "6. START SMALL AND MAKE SETUP ONE SCRIPT."
Scene: Nurse Grace at the clinic with a tablet; a big green button "DEPLOY (ONE-SCRIPT SETUP)" and a small arrow card "RUN ONE SCRIPT → APP READY".
Nurse Grace's balloon: "EASY TO SET UP, AND IT TRACKS OUR SUPPLIES!"
