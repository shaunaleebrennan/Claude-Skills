---
name: html-slide-deck
description: Build an animated, presentation-ready slide deck as one self-contained HTML file, with click-by-click builds, speaker notes, a navigation bar, deep links and clean PDF export. Use whenever someone asks for an HTML deck or HTML presentation, animated or web-based slides, a keynote-style deck to present from the browser, or says they want to "start the deck in HTML", even if they don't use the word "skill". Not for editing an existing PowerPoint or Google Slides file.
---

# HTML slide deck

AI has learned from millions of web pages, so HTML and CSS come naturally to it, and the browser takes care of the layout. Native slide formats make it place every box by hand without seeing the result, which is why AI-built slides often end up slightly off. This skill builds the deck in HTML, where the result can be checked and fixed properly.

## What's in this skill

| File | Use it for |
|---|---|
| `assets/deck-template.html` | The starting file. It holds the deck engine (scaling, transitions, builds, nav bar, notes, deep links, print mode) and the design system, plus seven sample slides. Copy it and replace the sample slides. |
| `references/components.md` | Markup for every visual device: stat cards, chat bubbles, comparison grids, timelines, persona cards, dot grids, bars, funnels, logo walls. Read it before writing slides. |
| `references/design-system.md` | The default palette, type scale and backgrounds. |
| `brand/brand.md` | The company's brand profile (colours, fonts, logo, tone). Used on every deck once its `status` is `custom`. |
| `references/brand-import.md` | How to turn uploaded brand files (PowerPoint template, guidelines PDF, website, screenshot) or a connected design system into a brand profile, and how to apply it. |
| `scripts/check_deck.py` | Screenshots every slide at 1600x900 and reports overflow, clipped text and text under 13px. |
| `scripts/contrast_check.py` | Checks every text and background colour pair in the deck and suggests shades that pass. |
| `scripts/extract_brand.py` | Reads the theme colours, fonts and logo of a .pptx or .potx template. |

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
4. The default palette. Say at the end that you used it.

When the brand comes from files or a connected tool and the user is around to answer, show them one brand preview slide and get a yes before building the whole deck. A wrong colour is cheap to fix on one slide and tedious to fix on fifteen.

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
- placeholders they need to fill in
- any claim you couldn't source
- if the brand came from files or a connected tool, the filled-in brand profile in the `brand/brand.md` format, so they can save it into their copy of the skill and skip the uploads next time
- one line on controls: click, → or Space to advance, ← to go back, 1–9 and 0 to jump, A shows every build, F goes full screen, N opens notes, and Print saves a PDF with one slide per page.
