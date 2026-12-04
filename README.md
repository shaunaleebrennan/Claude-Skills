# Claude Skills

Skills and prompts I use for product marketing work with Claude. Free to use and adapt.

## HTML slide deck

**AI has learned from millions of web pages, so HTML and CSS come naturally to it, and the browser takes care of the layout. Slides make it place every box by hand without seeing the result, which is why things end up slightly off.**

So I build decks in HTML first. You get one self-contained file with click-by-click builds, speaker notes, a nav bar, deep links and clean PDF export, and you can present it straight from the browser.

**See what it can do:**
- [`examples.html`](html-slide-deck/assets/examples.html): seven example slides with lorem ipsum, one visual type each. They cover a giant number, product screens with callouts, a process flow, hub and spoke, a line chart with rings, a 2x2 matrix, and a split panel with stacked cards.
- [`deck-template.html`](html-slide-deck/assets/deck-template.html): the starting deck the skill builds from.

Download either one and open it in a browser. Use → to step through, A to show everything and N for notes. Where you'd show your product and don't have a screenshot yet, the deck uses a realistic placeholder screen tagged "Your screenshot here".

### Pick what fits

| You want to… | Use |
|---|---|
| Build HTML decks in Claude whenever you ask | **The skill:** [`html-slide-deck/`](html-slide-deck/) |
| Do it once, or in another AI tool | **The prompt:** [`prompts/html-deck.md`](prompts/html-deck.md) |
| Turn a finished HTML deck into PowerPoint or Google Slides, with layered images for visuals and editable text | **The conversion prompt:** [`prompts/convert-html-deck-to-slides.md`](prompts/convert-html-deck-to-slides.md) |

### Why a skill and not just the prompt?

- **It starts from a tested engine.** The navigation, builds, notes and print mode are already written and working, so Claude spends its effort on your story and slides instead of rebuilding the JavaScript every time.
- **It checks its own work.** Where Claude can run code, a bundled script screenshots every slide at 1600 x 900 and flags overflow, clipped text and tiny type.
- **No pasting.** Once it's installed, Claude uses it whenever you ask for an HTML deck.

The prompt is still here for anyone who can't install skills.

### Install the skill

- **Claude (web and desktop):** download [`dist/html-slide-deck.zip`](dist/html-slide-deck.zip) and upload it as a skill in Claude's settings. Your plan and organisation settings need to allow custom skills.
- **Claude Code:** copy the `html-slide-deck` folder into `~/.claude/skills/`.

Then ask for something like: *"Build an HTML deck for our Q1 launch for the sales team, 10 slides, here are my notes…"*

### Best results

- **Model:** the most capable one you have. In Claude, that's Opus 5.5, or Fable 5.2 if you have access, on the highest effort or extended-thinking setting. Use Sonnet for small edits afterwards. Haiku isn't a good fit for whole decks.
- **Code execution on**, so Claude can render the slides, look at them and run its checks.

### No brand? Pick a style

If you don't supply a brand, Claude shows your opening slides in three styles and recommends one:
- **Midnight**: dark tech, with a glowing grid and purple accents
- **Editorial**: warm paper, serif titles and a terracotta accent
- **Daylight**: bright white and blue, with bold titles and soft cards

### It moves

Slides settle in, numbers count up, bars wipe in, timelines draw, and highlighted words get a marker sweep. Builds reveal points one click at a time. All of it switches off for people who prefer reduced motion, and PDFs always show the finished slide.

### Use your company's brand

Three ways, and the deck uses the first one that applies:

1. **Attach it when you ask.** A PowerPoint template is the best source (Claude reads the exact theme colours, fonts and logo), but a brand-guidelines PDF, your website, a logo or a list of hex codes all work. Claude shows you one preview slide to confirm before building the rest.
2. **Set it once for your team.** Fill in [`html-slide-deck/brand/brand.md`](html-slide-deck/brand/brand.md) with your colours, fonts, logo and tone in your own copy of the skill, and every deck comes out on-brand. If your brand details are confidential, keep that copy in a private fork, not a public repo.
3. **Point to a connected design system**, for example Figma variables or a design-tokens file.

Whichever you use, the skill checks colour contrast and adjusts any shade that would be hard to read, and tells you what it changed.

### What's in the skill

```
html-slide-deck/
├── SKILL.md                    workflow: brief → titles → build → check → deliver
├── assets/deck-template.html   deck engine, design system and sample slides
├── assets/style-presets.css    Midnight, Editorial and Daylight styles
├── assets/examples.html        gallery of example slides, one visual type each
├── references/components.md    stat cards, timelines, comparison grids, personas…
├── references/design-system.md default palette and type
├── references/brand-import.md  using brand files and connected design systems
├── brand/brand.md              your company's brand profile (fill in once)
└── scripts/
    ├── check_deck.py           screenshots every slide and flags layout problems
    ├── contrast_check.py       checks colour contrast and suggests passing shades
    ├── extract_brand.py        reads colours, fonts and logo from a PowerPoint template
    └── style_preview.py        shows your first slides in all three styles
```

### Rules the deck follows

- One message per slide, and the title is the message.
- Only facts you supply. Missing numbers become highlighted placeholders, never invented statistics.
- Every slide gets a real visual device, not just bullets.
- On-brand: your colours, fonts, logo and tone, from a brand file or files you attach.
- Accessible: reduced-motion support, slide labels for screen readers, contrast-checked colours.
