# Checkpoints (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/checkpoints.png` (panel layout wireframe).
Output name: `checkpoints.jpg` (save it with `python3 comic/tools/save.py <download> checkpoints`)
Source: `instruction/checkpoints/checkpoints.md`
Panels: 3

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/checkpoints.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 40% of the height (40% tall), containing panel 1 (60% wide), panel 2 (40% wide), left to right.
- Row 2: top 40% to 100% of the height (60% tall), containing panel 3 (100% wide), left to right.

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

**Panel 1 — Sequence checkpoints**
Caption: "1. THREE SEQUENCE CHECKPOINTS TAKE A PROJECT FROM IDEA TO PRODUCTION."
Scene: A road winds up a hillside past the relief camp through three wooden gates, each with a sign: "1. SOLUTION DEFINITION" (blueprint icon), "2. MVP DEPLOYMENT" (laptop icon), "3. ENTERPRISE DEPLOYMENT" (server icon). Beside each gate is a small evidence card: "ARCHITECTURE + SIGN-OFF", "PROTOTYPE + USER TESTING", "SECURITY + MONITORING". Maya walks up to the first gate holding a folder of evidence (folder has no title).
Maya's balloon: "EACH GATE NEEDS EVIDENCE BEFORE WE MOVE ON."

**Panel 2 — Working checkpoints**
Caption: "2. WORKING CHECKPOINTS SPLIT EACH STAGE INTO TIMED BLOCKS WITH FEEDBACK."
Scene: Lina holds up a large wall calendar titled "FRAMING: 3 WEEKS" with three columns: "WEEK 1: MENTOR", "WEEK 2: PEER TEAM", "WEEK 3: COHORT", each with a small icon (one person, a small group, a crowd). Ben points at week 1.
Ben's balloon: "THREE WEEKS, THREE FEEDBACK POINTS."

**Panel 3 — Working cycle**
Caption: "3. EVERY WORKING CHECKPOINT FOLLOWS THE SAME CYCLE."
Scene: HERO panel, wide, in the relief camp. Five stations left to right joined by big blue arrows, each with a numbered sign: "1. SUBMIT" (Jay pushes the deliverables from his laptop to a team repository, shown as an upload arrow into a folder icon), "2. REVIEW" (a peer team of students in orange vests holds three cards "STRENGTH", "QUESTION", "NEXT STEP"; Ben coaches; a faculty member marks a rubric; the faculty member is a tall older man with a white beard, a navy cardigan, and a lanyard), "3. RESPOND AND REVISE" (Lina assigns task cards on a blank board while Maya edits the proposal), "4. PITCH" (Maya presents to the seated cohort; the screen shows only a simple clinic-and-supply-crate icon), "5. SELECT" (the same faculty member narrows a row of untitled proposal folders using a checklist card "PUBLISHED CRITERIA"; a ballot box with a red X sits aside).
Faculty member's balloon: "WE CHOOSE ON CRITERIA AND EVIDENCE, NOT POPULARITY."
