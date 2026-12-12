P = []
def page(slug, title, source, settings, panels, layout=None, fixes=None):
    # slug: the lesson's folder name ("cover" and "home" for the README pages); it names every file for the page.
    # Order comes from course.json (see catalog.py), never from the file. layout: prose layout, only for pages with
    # no wireframe (the cover). fixes: notes on what a revision changes.
    P.append(dict(slug=slug, title=title, source=source, settings=settings, layout=layout, panels=panels, fixes=fixes or []))
def pn(name, cap, scene, *lines): return dict(name=name, cap=cap, scene=scene, lines=list(lines))

page("cover","Cover","README.md",["campus"],
 [pn("Splash", None,
   "Title lettering \"SE STUDIO\" in big bold navy-and-yellow comic letters, with a cream ribbon banner beneath it reading \"ENGINEERING IN SERVICE\". A small yellow corner box: \"ISSUE #1\". In the sky, a glowing loop of six rounded bubbles connected by blue arrows: \"FRAME\" (stakeholder-map icon), \"RESEARCH\" (magnifying glass), \"DESIGN\" (blueprint), \"BUILD\" (</> code window), \"TEST\" (checklist), \"EVALUATE\" (bar chart with people), with \"THE ENGINEERING CYCLE\" in the center. Maya looks up at it, hopeful, hugging her laptop. Around her on the campus lawn: Ben, Rosa, Jay, Lina, and other students working together at tables. The clock tower stands on the left.",
   "Bottom ribbon banner: \"BUILD WITH COMPETENCE. SERVE WITH COMPASSION.\"")],
 layout="A single full-bleed splash image (no panel grid). Title block across the upper-left, Maya as the large focal figure on the right third, the cycle diagram glowing in the sky behind her.")

page("home","Home: A Journey of Engineering and Service","README.md",["campus","camp"],
 [pn("Welcome","1. WELCOME TO SE STUDIO: A MULTI-SEMESTER PROGRAM WHERE YOU BUILD SOFTWARE THAT SERVES PEOPLE.",
   "Wide shot. A winding path leaves the campus with signposts \"SEMESTER 1\", \"SEMESTER 2\", \"SEMESTER 3\", \"SEMESTER 4+\", ending at a sign \"COMMUNITY PARTNER\" where Rosa waves. Maya, Jay, Lina and Ben start down the path.",
   "Ben's balloon: \"LEARN BY DESIGNING, BUILDING, DEPLOYING, AND MANAGING REAL SOFTWARE.\""),
  pn("The cycle","2. ONE PATTERN, REPEATED AT EVERY SCALE.",
   "Tall panel. A vertical loop of six colored cards with arrows: \"FRAME\", \"RESEARCH\", \"DESIGN\", \"BUILD\", \"VERIFY / TEST\", \"EVALUATE\". Beside it, three small stacked tags: \"PROJECT\", \"FEATURE\", \"RELEASE\". Maya points at the loop."),
  pn("Frame","3. FRAME THE NEED.",
   "Close-up of Rosa talking with Maya and Lina at a camp table, laptop open.",
   "Rosa's balloon: \"HERE'S WHO IS AFFECTED, AND WHY IT MATTERS.\""),
  pn("Build and verify","4. RESEARCH, DESIGN, BUILD, AND TEST, TOGETHER.",
   "Medium shot of the team around one laptop. A checklist card: \"DESIGN\", \"CODE\", \"REVIEW\", \"TEST\", \"COMMUNICATE\", \"MENTOR\", each with a green check. Jay and Lina high-five.",
   "Card in the corner: \"THE PRODUCT MATTERS, AND SO DOES THE PROCESS.\""),
  pn("Aims","5. GROW IN THE FOUR AIMS OF A BYU EDUCATION.",
   "Four soft-colored bubbles around a small group scene: \"SPIRITUALLY STRENGTHENING\", \"INTELLECTUALLY ENLARGING\", \"CHARACTER BUILDING\", \"LIFELONG LEARNING & SERVICE\"."),
  pn("Deploy","6. DEPLOY, MANAGE, AND KEEP IMPROVING.",
   "Wide panel. At the clinic, Nurse Grace uses a tablet showing \"DEPLOYED & MANAGED\" with a green check. Maya writes on a clipboard titled \"NEXT ITERATION\".",
   "Nurse Grace's balloon: \"IT'S WORKING. IT'S MAKING A DIFFERENCE!\""),
  pn("Mission","7. LOOK BEYOND YOURSELF.",
   "Maya looks out at the camp at sunset, laptop under her arm, with a gentle smile.",
   "Bottom banner: \"BUILD WITH COMPETENCE. SERVE WITH COMPASSION.\"")])

page("solution-brainstorming","Solution Brainstorming","instruction/solution-brainstorming/solution-brainstorming.md",["camp","clinic"],
 # Panels come from the lesson's starred (⭐) headings: README workflow D.
 [pn("Worth solving","1. FIND A PROBLEM WORTH SOLVING THAT A BIG, PART-TIME TEAM CAN BUILD.",
   "The cohort at a wooden worktable in the relief camp. Jay holds up a flashy sketch of a game app with a red X over it. Two small cards on the table: \"12–50 ENGINEERS\" (group icon) and \"~10 HOURS/WEEK EACH\" (clock icon).",
   "Maya's balloon: \"NOT JUST COOL. IT HAS TO SERVE.\""),
  pn("Four pillars","2. FILTER EVERY IDEA THROUGH FOUR PILLARS.",
   "Four stone pillars in a row, each with a plaque: \"SOCIETAL NEED\" (heart icon), \"A GAP IN EXISTING SOLUTIONS\" (magnifying glass), \"COMMUNITY FIT, NOT PROFIT\" (people icon), \"SCOPE FOR THE COHORT\" (puzzle-pieces icon). Idea cards float toward them: a blank card with a game-controller icon bounces off with a red X; a card with a clinic-and-supply-crate icon passes through with a green check. Ben stands beside the pillars.",
   "Ben's balloon: \"MISS ONE PILLAR AND THE PROJECT STRUGGLES.\""),
  pn("Examples","3. EACH EXAMPLE MEETS A REAL NEED AT LOW COST.",
   "HERO panel, wide, outside the clinic. The cohort, Rosa, and Nurse Grace gather around a big comparison board with four column headings: \"IDEA\", \"INFRASTRUCTURE\", \"DEPLOYMENT\", \"COMMUNITY FIT\". Rows: \"LOCAL FOOD PANTRY NETWORK\" | \"FREE TIER + PWA\" | \"LOW\" (green) | \"HIGH\"; \"OFFLINE MEDICAL REFERENCE\" | \"LOCAL-FIRST + P2P\" | \"MEDIUM\" (yellow) | \"HIGH\"; \"NEIGHBORHOOD EMERGENCY MESH\" | \"P2P OVER BLUETOOTH\" | \"HIGH\" (red) | \"HIGH\"; and a highlighted last row \"CLINIC SUPPLY NETWORK\" | \"LOCAL-FIRST + FREE TIER\" | \"LOW\" (green) | \"HIGH\", which Maya circles with a marker. No board title and no other words.",
   "Nurse Grace's balloon: \"OUR CLINIC NEEDS THAT ONE!\""),
  pn("AI multiplier","4. USE AI TO FIND RIVALS, DRAFT MODULES, AND ESTIMATE COST.",
   "Jay at his laptop; the screen shows a friendly robot icon. Three small cards beside it: \"EXISTING SOLUTIONS?\", \"MODULES FOR 40+ DEVELOPERS\", \"COST AT 1,000 USERS\".",
   "Jay's balloon: \"NOW MAKE IT CHEAPER AND MORE DECENTRALIZED.\"")])

page("solution-refinement","Refinement Process","instruction/solution-refinement/solution-refinement.md",["camp"],
 [pn("Working blocks","1. EACH TEAM FRAMES A PROBLEM, THEN REFINES IT THROUGH FIVE 2–3 WEEK WORKING BLOCKS.",
   "Wide banner. Small teams of 2–3 hold posters: \"CLINIC SUPPLY NETWORK\", \"FOOD PANTRY NETWORK\", \"CONNECTING FAMILIES\", \"DIGITAL LITERACY\". A path of five stepping-stone cards climbs to the right: \"1 FRAME\" (target), \"2 RESEARCH\" (magnifying glass), \"3 DESIGN\" (blueprint), \"4 VALIDATE\" (shield check), \"5 FINALIZE\" (flag). Maya walks the path carrying a document that grows from a thin sheet into a thick binder. A sign: \"BROAD → DETAILED\"."),
  pn("Merge","2. TEAMS WITH RELATED IDEAS MERGE INSTEAD OF COMPETING.",
   "Large panel. A funnel of colored idea cards combining into fewer, thicker cards, ending at one glowing card \"ONE UNIFIED PROPOSAL\" with a check. A green loop arrow: \"COMBINE & ITERATE\". In front, Jay and Lina shake hands while joining two posters.",
   "Jay's balloon: \"YOUR PANTRY DATA + OUR CLINIC DELIVERY ROUTES?\""),
  pn("Just in time","3. LESSONS ARRIVE JUST IN TIME FOR EACH BLOCK.",
   "Ben hands Maya a yellow toolbox labeled \"THIS BLOCK'S TOOLS\". Her laptop shows: \"ARCHITECTURE\", \"SECURITY\", \"UX MOCKUPS\", \"COST ESTIMATE\", each checked.",
   "Maya's balloon: \"EXACTLY WHAT I NEED, RIGHT WHEN I NEED IT!\""),
  pn("Pivot","4. ONE PROJECT IS CHOSEN. THE WHOLE COHORT REORGANIZES TO BUILD IT.",
   "A board with two columns. Navy \"FEATURE TEAMS\": \"COMMUNICATION\", \"DATA MANAGEMENT\", \"SCHEDULING\". Teal \"STRUCTURAL TEAMS\": \"HCI\", \"SECURITY\", \"DEVOPS\", \"QUALITY\". Maya points at it.",
   "Maya's balloon: \"FEATURES SERVE USERS. STRUCTURE KEEPS IT SOLID.\""),
  pn("Payoff","5. NO \"TOO MANY COOKS\": FOCUSED TEAMS PLUS SHARED GUARDRAILS.",
   "A tiny faded inset of chefs bumping around one pot with a red X. Main: the cohort working smoothly; a laptop shows a board \"TO DO / DOING / DONE\".",
   "Maya's balloon: \"FROM MANY IDEAS TO ONE MISSION!\"")])

page("checkpoints","Checkpoints","instruction/checkpoints/checkpoints.md",["camp","clinic"],
 # Panels come from the lesson's starred (⭐) headings: README workflow D, planned with tools/stars.py.
 [pn("Sequence checkpoints","1. THREE SEQUENCE CHECKPOINTS TAKE A PROJECT FROM IDEA TO PRODUCTION.",
   "A road winds up a hillside past the relief camp through three wooden gates, each with a sign: \"1. SOLUTION DEFINITION\" (blueprint icon), \"2. MVP DEPLOYMENT\" (laptop icon), \"3. ENTERPRISE DEPLOYMENT\" (server icon). Beside each gate is a small evidence card: \"ARCHITECTURE + SIGN-OFF\", \"PROTOTYPE + USER TESTING\", \"SECURITY + MONITORING\". Maya walks up to the first gate holding a folder of evidence (folder has no title).",
   "Maya's balloon: \"EACH GATE NEEDS EVIDENCE BEFORE WE MOVE ON.\""),
  pn("Working checkpoints","2. WORKING CHECKPOINTS SPLIT EACH STAGE INTO TIMED BLOCKS WITH FEEDBACK.",
   "Lina holds up a large wall calendar titled \"FRAMING: 3 WEEKS\" with three columns: \"WEEK 1: MENTOR\", \"WEEK 2: PEER TEAM\", \"WEEK 3: COHORT\", each with a small icon (one person, a small group, a crowd). Ben points at week 1.",
   "Ben's balloon: \"THREE WEEKS, THREE FEEDBACK POINTS.\""),
  pn("Working cycle","3. EVERY WORKING CHECKPOINT FOLLOWS THE SAME CYCLE.",
   "HERO panel, wide, in the relief camp. Five stations left to right joined by big blue arrows, each with a numbered sign: \"1. SUBMIT\" (Jay pushes the deliverables from his laptop to a team repository, shown as an upload arrow into a folder icon), \"2. REVIEW\" (a peer team of students in orange vests holds three cards \"STRENGTH\", \"QUESTION\", \"NEXT STEP\"; Ben coaches; a faculty member marks a rubric; the faculty member is a tall older man with a white beard, a navy cardigan, and a lanyard), \"3. RESPOND AND REVISE\" (Lina assigns task cards on a blank board while Maya edits the proposal), \"4. PITCH\" (Maya presents to the seated cohort; the screen shows only a simple clinic-and-supply-crate icon), \"5. SELECT\" (the same faculty member narrows a row of untitled proposal folders using a checklist card \"PUBLISHED CRITERIA\"; a ballot box with a red X sits aside).",
   "Faculty member's balloon: \"WE CHOOSE ON CRITERIA AND EVIDENCE, NOT POPULARITY.\"")])
