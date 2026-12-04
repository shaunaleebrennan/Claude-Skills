# Claude Skills

Skills and prompts I use for product marketing work with Claude. Free to use and adapt.

## HTML slide deck

**AI has learned from millions of web pages, so HTML and CSS come naturally to it, and the browser takes care of the layout. Slides make it place every box by hand without seeing the result, which is why things end up slightly off.**

So I build decks in HTML first. You get one self-contained file with click-by-click builds, speaker notes, a nav bar, deep links and clean PDF export, and you can present it straight from the browser.

**Demo:** [`html-slide-deck/assets/deck-template.html`](html-slide-deck/assets/deck-template.html). Download it and open it in a browser. Use → to step through, A to show everything, N for notes.

### Pick what fits

| You want to… | Use |
|---|---|
| Build HTML decks in Claude whenever you ask | **The skill:** [`html-slide-deck/`](html-slide-deck/) |
| Do it once, or in another AI tool | **The prompt:** [`prompts/html-deck.md`](prompts/html-deck.md) |
| Turn a finished HTML deck into PowerPoint, Google Slides or Claude Slides | **The conversion prompt:** [`prompts/convert-html-deck-to-slides.md`](prompts/convert-html-deck-to-slides.md) |

### Why a skill and not just the prompt?

- **It starts from a tested engine.** The navigation, builds, notes and print mode are already written and working, so Claude spends its effort on your story and slides instead of rebuilding the JavaScript every time.
- **It checks its own work.** Where Claude can run code, a bundled script screenshots every slide at 1600 x 900 and flags overflow, clipped text and tiny type.
- **No pasting.** Once it's installed, Claude uses it whenever you ask for an HTML deck.

The prompt is still here for anyone who can't install skills.

### Install the skill

- **Claude (web and desktop):** download [`dist/html-slide-deck.zip`](dist/html-slide-deck.zip) and upload it as a skill in Claude's settings. Your plan and organisation settings need to allow custom skills.
- **Claude Code:** copy the `html-slide-deck` folder into `~/.claude/skills/`.

Then ask for something like: *"Build an HTML deck for our Q1 launch for the sales team, 10 slides, here are my notes…"*

For best results, use Claude Opus with effort set to medium or higher.

### What's in the skill

```
html-slide-deck/
├── SKILL.md                    workflow: brief → titles → build → check → deliver
├── assets/deck-template.html   deck engine, design system and sample slides
├── references/components.md    stat cards, timelines, comparison grids, personas…
├── references/design-system.md palette, type, and how to rebrand
└── scripts/check_deck.py       screenshots every slide and flags layout problems
```

### Rules the deck follows

- One message per slide, and the title is the message.
- Only facts you supply. Missing numbers become highlighted placeholders, never invented statistics.
- Every slide gets a real visual device, not just bullets.
- Accessible: reduced-motion support, slide labels for screen readers, contrast-checked colours.
