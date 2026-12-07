RATIO = "landscape 16:9 (1920×1080)"

STYLE = ("Art style: hand-inked line art with soft watercolor/digital coloring, warm daylight, thick black panel borders with white gutters, "
 "yellow numbered caption boxes in bold uppercase comic lettering at the top-left of each panel, white rounded speech balloons with black outlines, "
 "and clean infographic cards (rounded rectangles, simple flat icons, green check marks, red X marks) blended into the scenes. "
 "Lay the page out like a real comic book: panel sizes vary dramatically, with one dominant HERO panel for the key moment, small beat panels for reactions and details, and occasional insets, borderless panels, or elements breaking a panel border. Never use an even grid of equal panels. Vary camera distance between panels (close-up, medium, wide).")

CAST = """Recurring cast (draw each one the same way every time they appear):
- MAYA (hero, match the attached character reference `maya.jpg`): young software engineer, warm brown skin, dark curly hair always in a messy top bun, small gold hoop earrings, blue button-up work shirt with rolled sleeves, often carrying a silver laptop.
- BEN (mentor): friendly man in his 40s with a short brown beard, tan baseball cap, gray t-shirt, orange safety vest.
- ROSA (community partner): woman in her 50s with short wavy gray hair, round glasses, gold earrings, mauve blazer over a white top.
- JAY (teammate): young man with short dark curly hair, round black glasses, orange safety vest.
- LINA (teammate): young woman with long straight dark hair in a ponytail, orange safety vest.
- NURSE GRACE (clinic partner): woman in light blue scrubs with a stethoscope and short natural hair.
Other students wear orange safety vests. Show diverse ages and backgrounds.
Unnamed characters (directors, elders, farmers, clinic staff) must look clearly different from every named cast member: different hair, face, clothing, and build."""

SETTINGS = {
 "campus": "a sunny university campus with a white clock tower, leafy trees with yellow blossoms, and mountains in the distance",
 "camp": "a humanitarian relief camp: off-white canvas tents, green trees, stacked supply crates, and wooden worktables",
 "clinic": "a small rural clinic with a red-cross sign beside the humanitarian relief camp (canvas tents, trees, supply crates)",
 "village": "a village near the relief camp with a small market, simple homes, a hand-pump water well, and a cell tower",
 "office": "the lobby and elevator of a city NGO office, bright and modern",
}

STORY = ("Ongoing story: the cohort's project is the \"CLINIC SUPPLY NETWORK\", an affordable shared inventory app that helps rural clinics near the relief camp get food and medical supplies before they run out. "
 "When the lesson uses a different example, show it as a CASE STUDY panel: clearly sepia-toned (browns and creams, unlike the full-color story panels) with a small \"CASE STUDY\" tag on the caption box. Case-study people are not the cast.")

TEXT = "All text must be spelled exactly as written below, in uppercase comic lettering unless shown otherwise. Keep text short and legible. Do not add other words. Do not use real company logos or brand names."

# Page images and references are JPEG (quality 90; save them with tools/save.py). Wireframes stay PNG.
IMG_EXT = ".jpg"
def image_name(slug): return slug + IMG_EXT
def prompt_name(slug): return slug + ".prompt.md"
def layout_name(slug): return slug + ".png"   # in comic/layouts/
# Reference images. CAST_SHEET is attached to a page only once the file exists in comic/ (render.py checks).
MAYA_REF = "maya.jpg"
CAST_SHEET = "cast.jpg"
STYLE_REF = "home.jpg"
