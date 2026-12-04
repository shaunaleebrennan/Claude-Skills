# Bringing in a company's brand

Every brand source ends up in the same place: a filled-in brand profile (the format in `brand/brand.md`) that you then apply to the `:root` variables of the deck. Work out the profile first, apply it second.

## Contents
- Which brand to use
- From uploaded files
- From connected systems
- Applying the profile
- Preview before building
- Contrast check
- Saving the profile for next time

## Which brand to use

Go down this list and stop at the first match:
1. Brand details or files the user gives in this conversation.
2. `brand/brand.md` in this skill, if its `status` is `custom`.
3. A design system the user points you to in a connected tool.
4. The default palette in the template. Say at the end that you used it.

If 1 and 2 conflict, the conversation wins. Mention the difference.

## From uploaded files

**PowerPoint template (.pptx or .potx): the best source.** The theme holds the exact colours and fonts. Run:

```bash
python scripts/extract_brand.py path/to/template.potx
```

It prints the theme colours, heading and body fonts, any embedded fonts, the larger images (logo candidates), and a suggested mapping onto the brand profile. Theme accent order is a guess at brand priority, so check the suggestion against what the template's slides actually use before you accept it.

**Brand guidelines PDF.** Read it and take the hex values, font names, logo rules and tone of voice as written. If it only gives RGB or CMYK, convert to hex and say so. Pantone values aren't exact, so flag those.

**Website URL.** Fetch the page and look for CSS custom properties, button and link colours, and `font-family` declarations. A website shows how the brand is used but may not be the official palette, so say where the values came from.

**Screenshot or image.** Colours sampled from an image are approximate (compression, lighting, anti-aliasing). Use them, label them "approximate", and ask for the hex codes.

**Logo files.** Use only logo files the user provides. Never download a logo from the web. SVG is best. Embed it inline or as base64. If only one version is given, check that it's visible on both light and dark slides, and put it on a white tile or a light slide if it isn't.

**Font files.** Embed a font only if the user provides the file and confirms the licence allows embedding in shared files. Otherwise use the font name with a close system fallback: a neo-grotesque sans falls back to "Helvetica Neue", Arial; a geometric sans to "Avenir Next", "Century Gothic"; a serif to Georgia. Tell the user the deck will only show the real font on machines that have it installed.

## From connected systems

Use these only when the user points to them or when nothing else is available.

- **Figma** (if connected): read the file's variables and styles (colour and text styles). Map variables named like primary, brand, accent, surface, text and background onto the profile.
- **Design tokens file** (JSON, e.g. the W3C `$value` format or Style Dictionary): map tokens by name in the same way.
- **A design system kept in Claude** (if the account has one): read its colours, type and components and map them the same way.

The names in these systems vary. When a mapping is a guess, list it in your assumptions.

## Applying the profile

1. Set the `:root` variables using the mapping table in `brand/brand.md`. Keep a default for any field the brand doesn't define.
2. Recolour the atmosphere in the same `:root` block: `--glow` (the primary colour at about 35% opacity), `--glow-warm` (a secondary colour at about 20%), `--violet-a` and `--violet-b` (two deep shades for the gradient background), and `--hl-dark` (a gradient of two light shades of the primary colour, used for highlighted title words on dark slides). Set `--grid-line: transparent` if the brand is minimal and the grid feels busy.
3. If the brand has a display or serif font for headings, set `--display` to it. Set `--font` and `--display` together, because `--display` doesn't follow later changes to `--font`.
4. Fonts: if embedding is allowed, add `@font-face` rules with base64 `woff2` below `END ENGINE CSS` and put the brand font first in `--font`. Embed only the weights you use (500 and 600 cover titles and labels). Otherwise set `--font` to the font name plus the fallback.
5. Logo: place it where the profile says, sized about 32–40px tall, in the top-right corner or the bottom of the opening slide. On every slide, keep it small enough not to compete with the title.
6. Tone: follow the voice, spelling and word lists when writing copy.

## Preview before building

When the brand came from files or a connected system (not a ready-made brand profile) and the user is around to answer, build a single preview slide first and ask them to confirm before you build the rest:

```html
<section class="scene light" data-label="Brand preview">
  <div class="kicker"><span class="sec">1</span>Brand preview</div>
  <h2 class="title">This is a title. <span class="hl">This is a highlight.</span></h2>
  <p class="lead">Lead text at 24px. Check the font, the colours and the logo.</p>
  <div class="body">
    <div class="row">
      <!-- one swatch per brand colour -->
      <div class="card" style="flex:1;padding:18px"><div style="height:70px;border-radius:12px;background:var(--purple)"></div><p style="margin-top:10px">Primary · #…</p></div>
    </div>
  </div>
</section>
```

Add one dark slide with a glass card, so they can see the brand on both backgrounds. If nobody is around to answer, skip the preview, build the deck, and list the brand values you used.

## Contrast check

Pale brand colours often fail as text. After applying the brand, run:

```bash
python scripts/contrast_check.py path/to/deck.html
```

It checks each text and background pair the deck uses against WCAG AA (4.5:1 for body text, 3:1 for large titles) and suggests the nearest shade that passes. Use the suggested shade in the deck and tell the user which colours you adjusted and why. Don't change their brand file without asking.

Some brands won't accept a darker primary colour. In that case, keep the brand colour and switch the white text on it to the dark text colour instead, with an override below `END ENGINE CSS` (for example `.sec,.num-c,.bubble.me,.bar .fill{color:var(--ink)}`), then run the check again.

If you can't run code, check the risky pairs by eye: highlighted title text (`--deep`) on the light backgrounds, white text on `--purple`, `--teal` and `--coral`, and `--muted` on the light backgrounds.

## Saving the profile for next time

When the brand came from files or a connected system, give the user the filled-in profile in the `brand/brand.md` format at the end, and say they can save it into their own copy of the skill so they don't have to upload the files again. Installed skills are usually read-only, so don't try to edit the skill's own copy.
