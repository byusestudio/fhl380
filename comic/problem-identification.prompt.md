# Problem Identification (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/problem-identification.png` (panel layout wireframe).
Output name: `problem-identification.jpg` (save it with `python3 comic/tools/save.py <download> problem-identification`)
Source: `instruction/problem-identification/problem-identification.md`
Panels: 5

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/problem-identification.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 55% of the height (55% tall), containing panel 1 (25% wide), panel 2 (75% wide), left to right.
- Row 2: top 55% to 100% of the height (45% tall), containing panel 3 (30% wide), panel 4 (40% wide), panel 5 (30% wide), left to right.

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

**Panel 1 — Five whys**
Caption: "1. ASK "WHY?" FIVE TIMES TO FIND THE ROOT."
Scene: Tall panel. A staircase descending into the ground. Top: "CLINIC IS LOSING PATIENT RECORDS". Steps, each starting with "WHY?": "FILES MISFILED OR DAMAGED", "NO STANDARD FILING", "STAFF OVERWHELMED", "SAME DATA ON 3 GOVERNMENT FORMS". Bottom, glowing: "ROOT CAUSE: REPORTING IGNORES RURAL REALITIES". Maya walks down with a lantern.

**Panel 2 — Wrong problem**
Caption: "2. SOLVING THE WRONG PROBLEM WASTES SCARCE RESOURCES."
Scene: Jay proudly shows a flashy app to puzzled clinic staff. Banner: "A SOLUTION IN SEARCH OF A PROBLEM".
Maya's balloon: "LET'S LINGER ON THE PROBLEM FIRST."

**Panel 3 — Context**
Caption: "3. LEARN THE CONTEXT."
Scene: Nurse Grace shows Maya a cabinet covered in taped notes. Cards: "WHO IS AFFECTED?", "WHAT LIMITS THEM?", "HOW DO THEY COPE TODAY?"
Nurse Grace's balloon: "WE TAPE NOTES SO NOTHING GETS LOST."

**Panel 4 — Statement**
Caption: "4. WRITE A PROBLEM STATEMENT THAT NEVER MENTIONS SOFTWARE."
Scene: Template card: "[WHO] IS EXPERIENCING [PAIN] BECAUSE OF [ROOT CAUSE], RESULTING IN [IMPACT]." Lina fills one in on a clipboard.

**Panel 5 — Right problem**
Caption: "5. THE RIGHT PROBLEM CHANGES THE SOLUTION."
Scene: CASE STUDY. Crossed-out card "KIDS' LITERACY APP" (red X) beside a glowing card "TEACHER SUPPORT & SYNC TOOL" (check). A village teacher smiles at a phone linked to a "CENTRAL OFFICE".
Teacher's balloon: "FINALLY, SOMEONE TO TELL ME I'M ON TRACK!"
