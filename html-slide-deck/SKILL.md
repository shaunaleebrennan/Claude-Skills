---
name: html-slide-deck
description: Build an animated, presentation-ready slide deck as one self-contained HTML file, with click-by-click builds, speaker notes, a navigation bar, deep links and clean PDF export. Use whenever someone asks for an HTML deck or HTML presentation, animated or web-based slides, a keynote-style deck to present from the browser, or says they want to "start the deck in HTML", even if they don't use the word "skill". Not for editing an existing PowerPoint or Google Slides file.
---

# HTML slide deck

AI has learned from millions of web pages, so HTML and CSS come naturally to it, and the browser takes care of the layout. Native slide formats make it place every box by hand without seeing the result, which is why AI-built slides often end up slightly off. This skill builds the deck in HTML, where the result can be checked and fixed properly.

## Best results

- **Model.** Build the deck with the most capable model you have: Claude Opus 5.5, or Claude Fable 5.2 if you have access to it. For the first build, use the highest effort or extended-thinking setting your app offers. Claude Sonnet 5.5 is fine for edits to a finished deck. Claude Haiku is built for speed, not layout judgement, so it's not a good fit for a whole deck. When newer models come out, use the newest Opus-class model or higher.
- **Code execution on.** With it, Claude can render the slides, look at them and run the checks. Without it, the checks are done by reading the code.

If you're running on a small, fast model, tell the user once that a larger model will give a noticeably better deck, then do your best.

## What's in this skill

| File | Use it for |
|---|---|
| `assets/deck-template.html` | The starting file. It holds the deck engine (scaling, transitions, builds, nav bar, notes, deep links, print mode) and the design system, plus seven sample slides. Copy it and replace the sample slides. |
| `references/components.md` | Markup for every visual device, from stat cards and timelines to product frames, flows, diagrams, charts and matrices. Read it before writing slides. |
| `assets/examples.html` | A gallery of seven working example slides, one hero visual each, with lorem ipsum content. Copy a scene from it as the starting point for a slide. |
| `references/design-system.md` | The default palette, type scale and backgrounds. |
| `assets/style-presets.css` | Three ready-made styles (Midnight, Editorial, Daylight) for when there's no brand. |
| `brand/brand.md` | The company's brand profile (colours, fonts, logo, tone). Used on every deck once its `status` is `custom`. |
| `references/brand-import.md` | How to turn uploaded brand files (PowerPoint template, guidelines PDF, website, screenshot) or a connected design system into a brand profile, and how to apply it. |
| `scripts/check_deck.py` | Screenshots every slide at 1600x900 and reports overflow, clipped text and text under 13px. |
| `scripts/contrast_check.py` | Checks every text and background colour pair in the deck and suggests shades that pass. |
| `scripts/extract_brand.py` | Reads the theme colours, fonts and logo of a .pptx or .potx template. |
| `scripts/style_preview.py` | Shows the first slides of a deck in all three styles, so the user can choose. |

The engine is already written and tested. Rewriting it from scratch each time is where bugs creep in, so leave it alone and spend the effort on the story and the slides.

## Workflow

### 1. Get the brief

You need five things:
- topic and audience
- what the audience should do afterwards
- length (number of slides or minutes)
- the brand (see below)
- the content: facts, data, sources, quotes, customer names

If the audience, the goal or the content is missing, ask up to five short questions in one message. Otherwise build straight away.

**Choosing the brand.** Use the first of these that applies:
1. Brand details or files the user gives in the conversation (a PowerPoint template, brand guidelines, a website, a logo, hex codes). Read `references/brand-import.md`.
2. `brand/brand.md`, if its `status` is `custom`.
3. A design system the user points to in a connected tool (`references/brand-import.md` again).
4. No brand at all: offer three styles (below).

When the brand comes from files or a connected tool and the user is around to answer, show them one brand preview slide and get a yes before building the whole deck. A wrong colour is cheap to fix on one slide and tedious to fix on fifteen.

**No brand? Offer three styles.** `assets/style-presets.css` has three looks:
- **Midnight**: dark tech, with a night grid, a purple glow and a crisp sans. Suits AI, product launches and keynotes.
- **Editorial**: warm paper and charcoal, serif titles and a terracotta accent. Suits strategy, board updates and narrative.
- **Daylight**: bright white and blue, bold sans titles and soft rounded cards. Suits internal comms, enablement and customer-facing decks.

If the user is around, build the opening slide and one content slide first. Run `python scripts/style_preview.py deck.html style-preview.html` (or copy those two slides three times by hand, adding `theme-midnight`, `theme-editorial` and `theme-daylight` to each scene's class list, with the preset CSS pasted in). Show them the preview, say which style you'd pick for their audience and why, and let them choose. They can also describe a different look.

If nobody is around to answer, pick the best fit for the audience, say which you chose, and mention the other two.

To apply the chosen style, paste only that preset's block (between its `PRESET` and `END PRESET` markers) below `END ENGINE CSS`, and add its class to the body: `<body class="theme-editorial">`.

### 2. Write the titles before anything else

Draft the slide titles as a list first, because the titles are the story.

- **One message per slide, and the title is that message**: a short sentence with the finding ("Left alone, it compounds."), never a label like "Overview" or "Our solution".
- **The titles alone should tell the story.** Read them top to bottom. If the argument doesn't hold, fix the outline before building anything.
- **Two-part titles work well**: a plain first phrase and a highlighted second phrase in `<span class="hl">` ("Sell the gap. <span class="hl">Not the features.</span>").
- **Arc**: opening slide with a section agenda → problem and its cost → the turn → how it works → who it's for → proof → why us → takeaways → a few BACKUP slides for detail. Group the slides into four sections, which get the colours `s1` to `s4`.
- **Choose a visual device for every slide** from `references/components.md`. A slide that is only a title and bullets is a slide that hasn't been designed yet. Use the same pattern for the same kind of content across the deck.

### 3. Build

1. Copy `assets/deck-template.html` to the output location and give it a sensible file name.
2. Keep everything above `END ENGINE CSS` and the whole `<script>` exactly as they are. Apply the brand with a `:root { … }` block of overrides placed below the `END ENGINE CSS` line, along with any other deck-specific CSS. The mapping is in `brand/brand.md`.
3. Replace everything between `SCENES` and `END SCENES` with the new slides. Each slide follows this pattern:

```html
<section class="scene dark" data-label="The problem">
  <div class="kicker rise"><span class="sec">1</span>The problem · Why now</div>
  <h2 class="title rise" style="--d:.08s">Left alone, <span class="hl">it compounds.</span></h2>
  <p class="lead rise" style="--d:.16s">Optional one-line lead, 24px, muted.</p>
  <div class="body">
    <!-- the visual device -->
  </div>
  <div class="notes"><p>Speaker notes.</p></div>
</section>
```

- **Background classes**: `dark`, `violet`, `light`, `white`, `warm`. Alternate dark and light so the rhythm is clear.
- **`data-label`**: one to three words. It becomes the tooltip on that slide's dot in the nav bar.
- **Backup slides**: add `data-backup` and use `<span class="sec bk">B</span>` in the kicker. They get their own colour in the nav bar.
- **Rise-in**: add `rise` with `style="--d:.08s"`, increasing by about .06 to .08s per element.
- **Builds**: put `data-step="1"`, `"2"` and so on on elements that should appear one click at a time. Don't put `rise` and `data-step` on the same element.
- **The first slide** uses `<h1 class="title xl">`. All other slides use `<h2 class="title">`.

### Motion

The engine animates a lot by itself:
- slides cross-fade with a slight settle
- dark slides have a slow, drifting glow
- highlighted title phrases on light slides get a marker sweep
- timelines draw their line
- bars wipe in, funnel levels open out and dot grids pop in one by one
- photos slowly zoom
- numbers wrapped in `<span class="count">42</span>` count up when the slide opens

Your job is choosing the motion that serves each slide's message:
- **Give every slide one motion moment that carries the point**: the number counting up, the comparison building row by row, the before/after bars racing.
- **Use builds (`data-step`)** when the presenter should control the reveal: comparisons, a problem before its answer, steps in a process.
- **Use the rise stagger** on everything else, so the eye follows the reading order: kicker, title, lead, visual.
- **Don't animate for decoration.** Leave out spinning or bouncing elements and slide-specific animations the engine doesn't already provide. Calm motion reads as confident.

Every animation shows its final state under reduced motion and in print, so nothing is lost when it's off.

### Design bar

Aim for a deck that looks designed, not templated:
- **Every slide gets a hero visual covering roughly half of it**: a product frame, a flow, a diagram, a chart, a matrix, a giant number. Text cards support the hero; they aren't the hero. A slide made only of text boxes is unfinished. Start from the matching slide in `assets/examples.html`.
- **Show the product wherever the story is about the product.** If there's no screenshot, use a frame with the placeholder UI and keep its "Your screenshot here" tag, so the audience can picture the screen and the user knows what to replace.
- **Build depth**: tilt frames, overlap a phone on a browser, fan stacked cards, put a halo behind the focal object.
- **One focal point per slide**, with big contrasts in scale: a 250px number next to 24px text, a full-screen statement, or a 96px opening title.
- **Vary the layouts.** Don't use the same three-card grid more than twice in a row. Mix stat rows, a visual beside text, full-width comparisons, timelines and bubbles.
- **Leave generous space.** If a slide feels full, split it into two slides or move detail into the speaker notes.
- **Alternate dark and light backgrounds**, and use the violet background once or twice for turning points and takeaways.

### 4. Facts and placeholders

Use only facts the user supplied. Never invent statistics, quotes, customer names or logos, because a deck gets presented as true. If a slide needs a number you don't have, put in a visible placeholder:

```html
<span class="ph">[STAT: % of deals lost to "no decision"]</span>
```

Every stat card gets a source line. If the user gave no source, the source line is a placeholder too.

Use images only when they carry information (a person, a product, a place), and only ones the user provided, embedded as base64. When there is no photo, persona cards use initials. Icons are inline SVG in one consistent line style (24px viewBox, 1.8 stroke, no fill).

### 5. Copy

Write plain, direct copy. No filler, no AI-sounding phrases ("unlock", "seamless", "in today's fast-paced world", "elevate"), no em dashes in titles, no emoji. Body text is 16 to 24px, and nothing goes below 13px.

### 6. Check

Checking is where HTML beats native slides, so actually do it.

**If you can run Python with Playwright**, run:

```bash
python scripts/check_deck.py path/to/deck.html --out deck-check
```

Fix every reported issue and run it again until it's clean. If you applied a brand, also run `python scripts/contrast_check.py path/to/deck.html` and use the shades it suggests for any pair that fails. Tell the user which colours you adjusted. Then **look at the screenshots** yourself, because the script can't see everything: overlapping cards, awkward title line breaks, a slide that looks empty or crowded, weak contrast, inconsistent title positions.

**If you can't run code**, check by reading the file: titles no longer than about two lines at 64px, at most about four cards in a row, no fixed heights on text containers, and text inside cards kept short.

Tell the user which kind of check you did. Don't say you reviewed the slides visually unless you looked at rendered screenshots.

### 7. Deliver

In Claude.ai, publish the file as an artifact. Elsewhere, save the `.html` file and share it. Then give the user, briefly:
- assumptions you made
- placeholders they need to fill in, including every "Your screenshot here" product frame
- any claim you couldn't source
- if the brand came from files or a connected tool, the filled-in brand profile in the `brand/brand.md` format, so they can save it into their copy of the skill and skip the uploads next time
- one line on controls: click, → or Space to advance, ← to go back, 1–9 and 0 to jump, A shows every build, F goes full screen, N opens notes, and Print saves a PDF with one slide per page.
