# Page 04 — Checkpoints (image-generation prompt)

Attach as references: `01-Maya.jpg` (Maya's face, hair, and outfit), `01-cast.jpg` (every cast member's face, hair, and outfit), `01-01-home.jpg` (art style, coloring, and cast), and `layouts/01-04-layout.png` (panel layout wireframe).
Output name: `01-04-checkpoints.jpg` (save it with `python3 comic/tools/save.py <download> 04`)
Source: `instruction/checkpoints/checkpoints.md`
Panels: 6

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/01-04-layout.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 30% of the height (30% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 30% to 65% of the height (35% tall), containing panel 2 (45% wide), panel 3 (25% wide), panel 4 (30% wide), left to right.
- Row 3: top 65% to 100% of the height (35% tall), containing panel 5 (30% wide), panel 6 (70% wide), left to right.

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

**Panel 1 — Three checkpoints**
Caption: "1. THREE MAJOR CHECKPOINTS TAKE A PROJECT FROM IDEA TO PRODUCTION."
Scene: Wide timeline across a hillside: "1 SOLUTION DEFINITION" (proposal with lightbulb), "2 MVP DEPLOYMENT" (laptop with </>), "3 ENTERPRISE DEPLOYMENT" (server with check). Maya strides along it.
Maya's balloon: "WE PROVE IT'S READY AT EVERY STAGE."

**Panel 2 — Solution definition**
Caption: "2. AGREE ON THE PROBLEM, SCOPE, ARCHITECTURE, AND GOALS."
Scene: A proposal board: "PROBLEM", "STAKEHOLDERS", "REQUIREMENTS", "ARCHITECTURE". Arrow chips: "SUBMIT → REVIEW → PITCH → REVISE". Peers, Ben, and a faculty member give feedback.
Ben's balloon: "FEEDBACK IS FOR GROWTH, NOT A POPULARITY VOTE."

**Panel 3 — Skeleton**
Caption: "3. BUILD THE PLUMBING AND DEPLOY A WALKING SKELETON."
Scene: Jay and Lina at laptops. Icon cards: "REPOSITORY", "CLOUD", "CI/CD", "TESTS", "MONITORING". A pipeline: "CODE → BUILD → TEST → DEPLOY". Screen: "CLINIC SUPPLY APP (SKELETON)".
Jay's balloon: "THE PIPELINE WORKS!"

**Panel 4 — Beta**
Caption: "4. RELEASE TO REAL USERS AND LEARN."
Scene: Nurse Grace tries the beta on a tablet while Maya takes notes. Small cards: "LOW BANDWIDTH", "SPOTTY SIGNAL", "OFFLINE SYNC".
Nurse Grace's balloon: "THIS PART IS CLEAR. THIS SCREEN NEEDS WORK."

**Panel 5 — Harden**
Caption: "5. HARDEN IT."
Scene: Four small badge cards with checks: "SECURITY", "ACCESSIBILITY", "PERFORMANCE", "RECOVERY". Lina runs an outage drill.
Lina's balloon: "READY MEANS SAFE, USABLE, AND RELIABLE."

**Panel 6 — Go live**
Caption: "6. PASS THE GATE, GO LIVE, AND KEEP IMPROVING."
Scene: Wide panel. A gate card "ALL CHECKS PASS" splits to "GO" (green) and "FIX FIRST" (red). The team celebrates as a "LIVE MONITORING" screen shows healthy green bars. Clinic staff use the app in the background.
Maya's balloon: "WE'RE LIVE, AND STILL RESPONSIBLE FOR HOW IT WORKS."
