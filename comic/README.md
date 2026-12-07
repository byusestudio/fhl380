# SE Studio comic: how to make and maintain the pages

This folder holds a comic-book version of the SE Studio course (`fhtl380`, a Masteryls.com course): one 16:9 page per topic in `course.json`, plus a cover. This file is the standing instructions for Claude Code (or a person) to:

- **A.** add pages for new topics,
- **B.** revise pages when a lesson changes, and
- **C.** change something that affects every page (style, cast, world).

The two goals that matter most are that **each page teaches what its lesson actually says**, and that **every page looks and reads like the same comic** (same cast, world, running story, and style).

Work through the steps without waiting for me, and stop only for the reasons under "When to stop and ask".

## What is here

| Path | What it is |
|---|---|
| `STYLE.md` | Style guide: format, art style, cast, world, story, **canon**, **story so far**, text rules. Generated; read it first. |
| `01-NN-<topic>.jpg` | The page images. NN is the topic's position in `course.json` (Home is 01). 00 is the cover. |
| `01-NN-<topic>.prompt.md` | The finished image prompt for each page. Generated; **never hand-edit**. |
| `layouts/01-NN-layout.png` | The panel wireframe for each page. Generated. These stay PNG (flat line art is smaller and sharper as PNG). |
| `01-Maya.jpg` | Maya's character reference. |
| `01-cast.jpg` / `cast.prompt.md` | The cast model sheet (all six named characters) and its prompt. Once the sheet exists it is attached to every page. |
| `01-01-home.jpg` | The approved page and the style reference for every page. Don't overwrite it unless I ask. |
| `PROGRESS.md` | Log of every generation: attempts, check results, notes. |
| `sources.json` | What each approved image was drawn from (lesson, page entry, and image hashes). Written by `tools/check.py --record`. |
| `tools/` | The source for all of the above. See `tools/README.md`. |
| `example.prompt.md` | An old portrait-format prompt, kept for history only. Don't copy it. |

Lessons are in `instruction/<topic>/<topic>.md`; Home is the repo's `README.md`.

## Decisions already made (keep them)

- Aspect ratio is 16:9 landscape (1920×1080). ChatGPT delivers 1672×941, which is fine.
- Each page has 2–7 panels, depending on how much the lesson covers. The cover is a single splash.
- Panel sizes vary like a real comic: one dominant hero panel, small beat panels, and never an even grid. Layouts are row-based (`tools/rows.py`).
- There is one cast: Maya (always with a messy top bun), Ben, Rosa, Jay, Lina, and Nurse Grace, drawn as described in `STYLE.md`.
- Unnamed extras must look clearly different from the named cast.
- There is one world (campus, relief camp, rural clinic, village, NGO office) and one running story: the cohort builds the **Clinic Supply Network**.
- When a lesson uses a different example, draw it as a sepia "CASE STUDY" panel. Case-study people are never the cast.
- No real company logos or brand names. For example, draw Uber as a generic ride-share car.
- All file names use the `01-` prefix (issue #1), and NN continues past 17 (18, 19, …) as topics are added.
- Images are JPEG at quality 90 (about 0.6 MB a page). Only the wireframes are PNG.
- The generator is ChatGPT (chatgpt.com), in my Chrome, one new chat per page.

## A. Add a page for a new topic

1. **Find what's missing.** From the repo root, run `python3 comic/tools/check.py`. It lists course topics that have no page ("NO PAGE"), with the number each should get.
2. **Read the lesson** (`instruction/<topic>/<topic>.md`) in full, and read `comic/STYLE.md`, especially **Canon** and **Story so far**.
3. **Plan the page** before writing anything:
   - Pick the 2–7 ideas a student must take away, in the lesson's own order. One panel per idea. A short lesson gets 2–4 panels; a dense one gets 6–7.
   - Use the lesson's own terms for captions: the names of its steps, frameworks, formulas and numbers. Don't invent terms, numbers, or claims the lesson doesn't make. If the lesson lists N things, show N things.
   - Tell the ideas through the cast and the Clinic Supply Network wherever the idea fits the clinic. Keep characters in their roles:
     - Maya leads.
     - Ben teaches and hands out tools.
     - Jay over-reaches and learns.
     - Lina is steady.
     - Rosa is the NGO partner.
     - Nurse Grace is the user.
   - Pick up where "Story so far" leaves off.
   - Use a sepia CASE STUDY panel only for the lesson's own worked examples that aren't about the clinic, and keep it to at most one or two per page.
   - Choose one **hero panel** for the most important idea; it gets the biggest box.
4. **Write the page entry.** Pages 05–17 are in `tools/pages_b.py`. Start a new file `tools/pages_c.py` for 18 and later (or for the next module); `render.py` loads every `pages_*.py` automatically. Copy the shape of an existing entry:
   - `page("NN", "<topic-slug>", "<Title>", "<lesson path>", [settings], [panels])`
   - The slug is the lesson's folder name.
   - Settings are keys in `tools/common.py` `SETTINGS`. Add a new setting there only if no existing one fits.
   - Each panel is `pn("<short name>", "<N>. <CAPTION>", "<scene>", "<Name>'s balloon: \"...\"", ...)`.
   - Name every on-image word in quotes, in UPPERCASE.
   - Describe unnamed people specifically, for example "a tall man with a white beard and a green jacket", so they don't come out looking like the cast.
5. **Writing rules for text in the art.** These come from failures in the first 17 pages:
   - Keep captions to one short sentence (under about 15 words) and balloons under about 12 words. Each card or label should be 1–5 words.
   - Write everything in UPPERCASE. The generator uppercases mixed case anyway ("PouchDB" came out "POUCHDB"), so avoid on-image text where case matters.
   - Every word on the page must appear in the prompt in quotes. Anything a scene describes but doesn't quote (a board, a folder, a dashboard) can get an invented label, so say "blank", "icon only", or "no title" when it should have no text.
   - Check any arithmetic and units yourself (SI units and ISO dates, matching the lessons). Numbers must add up.
6. **Add the layout** in `tools/rows.py`: `"NN": [(row_height_%, [panel_widths_%...]), ...]`.
   - Each row's widths sum to 100, and the heights sum to 100.
   - The panel count must equal the page's panel count. `render.py` checks this.
   - Make row heights clearly different, and make the widths in a row differ sharply, for example 25/45/30, never 33/33/33.
   - Put the hero panel in the tallest row at 60–100% width.
   - 2–3 rows work best.
7. **Add a story beat** for the page in `tools/story.py` `BEATS`. If the page establishes something later pages must respect (a new character, a decision, a number), add it to `CANON` too.
8. **Render:**
   ```
   python3 comic/tools/render.py comic
   python3 comic/tools/wire.py comic/layouts NN    # only the new page's wireframe
   ```
   Fix any WARNING it prints. Read the new `01-NN-<topic>.prompt.md` once end to end, as a student would.
9. **Generate and check** the image (see "The generation loop" below), then log it in `PROGRESS.md`.
10. **Show it in the lesson.** Add the image directly under the lesson's `# ` heading, above any other image, with a blank line on each side: `![<Title> comic](../../comic/01-NN-<topic>.jpg)`. Home has no `# ` heading, so its comic goes right under the logo in the repo's `README.md`, as `comic/01-01-home.jpg`. This one line is the only edit to lesson files the comic work makes. `check.py` reports "NO LINK" if it's missing, and ignores this line when it checks whether the lesson changed.
11. **Record it:** `python3 comic/tools/check.py --record NN`.

## B. Revise a page after a lesson changes

1. Run `python3 comic/tools/check.py`. "LESSON CHANGED" lists the pages whose lesson file differs from the one their image was drawn from.
2. For each, run the `git diff` command that `check.py` prints. It shows the lesson's changes since the commit the image was drawn from; uncommitted edits count too. Compare the diff with the page's captions, cards and balloons in `tools/pages_*.py`.
3. Decide:
   - **Still accurate?** Only wording changed, or the change is in material the page doesn't show. Run `check.py --record NN` to accept the page as is, and note "reviewed, no change" in `PROGRESS.md`.
   - **Out of date?** Edit the page entry. Change only what the lesson changed, and keep the rest of the panels the same so the page still looks familiar.
     - Add `fixes=["..."]` to the `page(...)` call saying what changed. It shows as "Changes in this revision" at the top of the prompt; remove it once the new image is approved.
     - Update the page's beat in `story.py` and `CANON` if the story moved.
     - If the panel count changes, update `rows.py`.
     - Re-render, regenerate the image, check it, log it, and record it.
4. **If topics were added, removed, or reordered** in `course.json`, `check.py` reports "NUMBER MISMATCH" or "ORPHAN". Renumbering means renaming image files, so **stop and ask** me before renaming or retiring pages.
5. When a revision changes something later pages depend on (a name, a number, a decision in `CANON`), search the other page entries for it and revise those pages too.

## C. Change something on every page (style, cast, world, story)

1. Edit `tools/common.py` (style, cast, settings, story, text rules) or `tools/story.py` (canon), then re-render. Every prompt changes, but the images don't.
2. Existing images are **not** regenerated automatically. Tell me which pages now disagree with the new rule and ask before regenerating more than a few. Changes to the "Decisions already made" need my OK first.
3. If a cast member's look changes, regenerate `01-cast.jpg` first (prompt: `cast.prompt.md`), get my approval, then regenerate the pages they appear in.

## Character references

- `01-Maya.jpg` is attached to every page.
- `01-cast.jpg` is the model sheet for all six named characters: full body plus face close-ups, with name boxes. Once it exists, `render.py` adds it to every prompt's reference list. This keeps Ben, Rosa, Jay, Lina, and Nurse Grace consistent too, not just Maya.
- To make or remake the sheet, run the generation loop with `cast.prompt.md`, attaching `01-Maya.jpg` and `01-01-home.jpg`. Check:
  - each character matches `STYLE.md` and how they look on Home,
  - the six are clearly distinct from each other,
  - the only text is the six names.
- I approve the sheet before it is used. Then re-render, so the prompts pick it up.
- If a page needs a recurring character who is not in the cast (for example a returning village elder), add them to `CAST` in `common.py` and to the sheet, rather than describing them differently on each page.

## The generation loop (one page)

1. Open a new chat on chatgpt.com.
2. Upload the references listed at the top of the page's prompt:
   - `01-Maya.jpg`
   - `01-cast.jpg` (once it exists)
   - `01-01-home.jpg`
   - `layouts/01-NN-layout.png` (the cover has no layout)
3. Paste everything below the `---` line of the prompt.
   - Before sending, make sure the composer holds only this prompt. ChatGPT sometimes keeps an old hidden draft.
4. Download the image (ChatGPT gives a PNG) and save it with `python3 comic/tools/save.py <download> NN`. This converts it to JPEG (quality 90) as `comic/01-NN-<topic>.jpg`, replacing the old one in place, and prints its size, hash, and dimensions. Use `cast` instead of NN for the cast sheet. Then delete the download.
   - Confirm the new file is the new image from the size, hash, and dimensions that `save.py` prints. A wrong image was once saved under the wrong name.
   - If ChatGPT returns two variants, check both and keep the better one.
5. Look at the image yourself and check:
   - **16:9** landscape.
   - **Layout** matches the wireframe: row heights, sharply different panel widths, no even grid, and the hero panel is biggest.
   - **Text** is spelled exactly as in the prompt, with no extra words, titles, or labels, and the numbers are right.
   - **Cast:**
     - Maya has her top bun and blue shirt.
     - Everyone matches `STYLE.md` and the cast sheet.
     - No extra looks like a cast member.
   - **Content:** each panel says what its caption claims, and it matches the lesson.
   - **Case study** panels are visibly sepia and tagged.
   - **No logos** or brand names, and no wireframe gray boxes or numbers in the art.
6. If something fails, regenerate up to 2 more times, in the same chat, with a one-sentence correction that names the specific problem.
   - Patterns that worked: "Regenerate the same page with \"AND\" spelled correctly in panel 6 and no words on the funnel cards in panel 2. Keep everything else exactly the same."
   - Keep the best attempt.
   - If the problem is layout, follow "Layout problems" below.
7. Add or replace the page's row in `PROGRESS.md`: page, attempts, pass/fail per check, notes.
8. Run `python3 comic/tools/check.py --record NN`.

### Common failures seen so far

| Failure | Fix that worked |
|---|---|
| Extra words: board titles, "TALLY", "INTERVIEW TRANSCRIPT", "OUTAGE DRILL" | A correction naming the word to remove; better, say "no title" or "blank" in the scene. |
| Misspellings ("ANR" for AND, "ONF" for ONE) | A correction naming the word and the panel. |
| A row comes out nearly even, or the wrong panel is widest | A correction giving the target widths, e.g. "row 3 panels should be about 25%, 45%, 30% wide". |
| An unnamed extra looks like Rosa | Describe extras specifically in the scene; the cast sheet helps too. |
| Mixed-case text uppercased | Accept it, or avoid mixed-case text. |
| Case study only lightly muted | A correction: "make panel N clearly sepia". |

### Layout problems

If a page still comes out as an even grid after a retry:

1. Retry once, adding this at the very top of the prompt: "The most important requirement is the panel layout. Match the attached wireframe's rows and widths exactly."
2. Simplify that page's rows in `tools/rows.py` (for example one tall hero row and one short row), re-render, and retry.
3. If it still fails, keep the best attempt and list the page in your report.

## When to stop and ask

- The generator asks you to sign in, pay, accept new terms, or pass a CAPTCHA.
- A page fails its checks after 3 attempts and the problem is content rather than layout.
- The lesson seems to contradict itself, or contradicts `CANON`, and you can't tell what the page should say.
- Topics were inserted, removed, or reordered, so pages would need renumbering or retiring.
- You want to change anything in "Decisions already made", or the cast sheet.

## Don'ts

- Don't commit or push to git. I'll review and commit myself.
- Don't delete files. Old images are replaced in place.
- Don't change the lesson markdown in `instruction/`, except to add the comic image line (step A.10).
- Don't hand-edit the prompt files, `STYLE.md`, or the wireframes. Change `comic/tools/` and re-render.
- Don't overwrite `01-01-home.jpg` or `01-Maya.jpg` unless I ask.

## When you're done

Give me a short summary:

- which pages passed,
- which need another look, and why,
- any changes made in `comic/tools/` (prompt, style, canon, or layout),
- and the `check.py` output.
