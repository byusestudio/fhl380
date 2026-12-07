# SE Studio comic: handoff prompt for Claude Code

You are taking over the production of a comic-book version of the SE Studio course in this repo (`fhl380`, a Masteryls.com course). Your job is to generate the comic page images by driving the image generator in my Chrome browser, then check each page and save it into `comic/`. Work through the pages without waiting for me, and stop only for the reasons listed under "When to stop and ask".

## What already exists

- `course.json` lists the course topics in order. Lessons are in `instruction/<topic>/<topic>.md`; Home is `README.md`.
- `comic/STYLE.md` is the style guide: format, art style, recurring cast, world, ongoing story, and text rules. Read it first.
- `comic/01-NN-<topic>.prompt.md` is one finished image prompt per page, 00 (cover) through 17 (Data collection). Each prompt names the reference images to attach and the output file name.
- `comic/layouts/01-NN-layout.png` is a wireframe of each page's panel layout: numbered gray boxes at the exact panel sizes.
- `comic/tools/` has the scripts that generate the prompts, `STYLE.md`, and the wireframes. See `comic/tools/README.md`. **Do not hand-edit the prompt files.** Change the source in `comic/tools/`, then re-run `render.py` and `wire.py`.
- `comic/01-Maya.png` is the hero's character reference.
- `comic/01-01-home.png` is the approved 16:9 page. It is the style and cast reference for every other page. Don't overwrite it unless I ask.

## Decisions already made (keep them)

- Aspect ratio is 16:9 landscape (1920×1080). I confirmed this; my earlier "19:6" was a typo.
- Each page has 2–7 panels based on how much the lesson covers. The cover is a single splash.
- Panel sizes must vary like a real comic book, with one dominant hero panel and small beat panels. Never an even grid.
- One consistent cast: Maya (always with a messy top bun), Ben (mentor), Rosa (community partner, short gray hair, glasses), Jay, Lina, and Nurse Grace. The descriptions are in `STYLE.md`.
- One world (campus, relief camp, rural clinic, village) and one running story: the cohort builds the "Clinic Supply Network". When a lesson uses a different example, it is drawn as a muted, sepia "CASE STUDY" panel.
- No real company logos or brand names. For example, the lesson's Uber example is drawn as a generic ride-share car.
- Fixes already built into the prompts: the data collection math (two deliveries from two NGOs, so 10 + 10 = 20 kg), Maya's hair on the cover and Home, the Brainstorming page picking the clinic project, and page 03's icons matching its prompt.

## Known problem: layouts

The generator tends to fall back to even grids. With the wireframe attached, Home followed its layout, but Brainstorming came out as 3+3 equal panels twice. Because of that, the layouts are now row-based: each row has a very different height and the panel widths in each row differ sharply. If a page still comes out as an even grid after a retry, try these in order:

1. Retry once and add this at the very top of the prompt: "The most important requirement is the panel layout. Match the attached wireframe's rows and widths exactly."
2. Make that page's rows simpler in `comic/tools/rows.py`, for example one tall hero row and one short row. Then re-render and retry.
3. If it still fails, keep the best attempt and list the page in your report.

## The loop, for each page

Pages still to make: 00, 02 (re-run), and 03–17. 01 is done.

1. Read `comic/01-NN-<topic>.prompt.md`.
2. In the generator tab, start a new image request. Upload the three references named in the prompt (`01-Maya.png`, `01-01-home.png`, `layouts/01-NN-layout.png`), then paste the whole prompt text below the `---` line.
3. Download the result and save it as `comic/01-NN-<topic>.png`, replacing the old portrait image. Confirm the new file is actually there and is a different file from before (check its size, hash, and dimensions). On this project the wrong image was saved under the wrong name once.
4. Look at the image yourself and check:
   - It is 16:9 landscape.
   - The panel count and layout match the wireframe: row heights, panel widths, no even grid.
   - Every caption and balloon is spelled exactly as written in the prompt, with no extra words.
   - Maya has her top bun and blue shirt, and the other cast members match `STYLE.md`.
   - There are no real logos or brand names, and the wireframe's gray boxes and numbers don't show in the art.
5. If something fails, regenerate up to 2 more times, adding a one-sentence correction that names the specific problem. Keep the best attempt.
6. Write a line about the page in `comic/PROGRESS.md`: page, attempts, pass or fail on each check, and any notes.

## When to stop and ask

- The generator asks you to sign in, pay, accept new terms, or pass a CAPTCHA.
- A page fails its checks after 3 attempts, and the problem is the content rather than the layout.
- You want to change anything in the "Decisions already made" list.

## Don'ts

- Don't commit or push to git. I'll review and commit myself.
- Don't delete files. Old images are replaced in place.
- Don't change the lesson markdown in `instruction/`.

When all pages are done, give me a short summary: which pages passed, which pages need another look, and any prompt or style changes you made in `comic/tools/`.
