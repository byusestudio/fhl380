# Elevator Pitch (image-generation prompt)

Attach as references: `maya.jpg` (Maya's face, hair, and outfit), `cast.jpg` (every cast member's face, hair, and outfit), `home.jpg` (art style, coloring, and cast), and `layouts/elevator-pitch.png` (panel layout wireframe).
Output name: `elevator-pitch.jpg` (save it with `python3 comic/tools/save.py <download> elevator-pitch`)
Source: `instruction/elevator-pitch/elevator-pitch.md`
Panels: 3

---

Create a single instructional comic book page, landscape 16:9 (1920×1080).

LAYOUT (follow exactly): copy the panel boxes in the attached wireframe `layouts/elevator-pitch.png`. Panel sizes are deliberately unequal; do not even them out into a regular grid. The wireframe's gray fill and numbers are only a guide and must not appear in the art. The page is built from horizontal rows of very different heights, and panel widths in each row differ sharply:
- Row 1: top 0% to 60% of the height (60% tall), containing panel 1 (100% wide), left to right.
- Row 2: top 60% to 100% of the height (40% tall), containing panel 2 (20% wide), panel 3 (80% wide), left to right.

Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).

Setting: the lobby and elevator of a city NGO office, bright and modern; and a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates).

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

**Panel 1 — Structure**
Caption: "1. IN 30–60 SECONDS: THE PROBLEM, THE SOLUTION, AND WHY IT'S BETTER."
Scene: HERO panel, wide. Maya pitches to an NGO director (an older man with silver hair, a short white beard, glasses, a gray suit and a red tie; clearly not Ben or Rosa) inside a glass elevator. Three floor buttons glow as large cards, left to right: "PROBLEM (THE HOOK)", "SOLUTION (THE MEAT)", "VALUE (THE DIFFERENTIATION)". A small timer card: "30–60 SEC". Through the glass, a memory bubble shows Nurse Grace at the clinic beside an empty medicine shelf. Place each of Maya's three balloons near its matching button card.
Maya's balloon 1: "RURAL CLINICS RUN OUT OF MEDICINE WITHOUT WARNING."
Maya's balloon 2: "OUR OFFLINE-FIRST APP WARNS THEM BEFORE SHELVES GO EMPTY."
Maya's balloon 3: "UNLIKE COSTLY SYSTEMS, IT'S NEARLY FREE AND CLINIC-OWNED."

**Panel 2 — The ask**
Caption: "2. ALWAYS END WITH AN ASK."
Scene: Close-up. The elevator doors open; the same director smiles and checks a pocket calendar with no writing.
Maya's balloon: "CAN WE MEET NEXT TUESDAY?"
Director's balloon: "LET'S MEET."

**Panel 3 — Traps**
Caption: "3. AVOID THREE TRAPS: FEATURE DUMP, JARGON, AND MONOTONE."
Scene: Three beats left to right, each with a red-X trap card and a green-check fix card. Beat 1: Jay is buried under a long unrolled scroll covered in tiny bullet icons (no words); cards "FEATURE DUMP" (red X) and "ONE HERO FEATURE" (green check). Beat 2: a kind grandmother with short white curls and a lavender cardigan squints at Jay, who recites jargon; cards "JARGON" (red X) and "THE GRANDMA TEST" (green check). Beat 3: Lina rehearses her pitch with energy while Ben gives a thumbs-up; cards "MONOTONE" (red X) and "PRACTICE YOUR DELIVERY" (green check).
Jay's balloon: "API! CI/CD! KUBERNETES!"
Grandmother's balloon: "A KUBER-WHAT?"
