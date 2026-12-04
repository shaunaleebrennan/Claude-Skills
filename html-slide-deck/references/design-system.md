# Design system

These are the defaults in `deck-template.html`. Everything is driven by the CSS variables in `:root`, so rebranding means editing that one block.

## Palette

| Variable | Default | Role |
|---|---|---|
| `--night` | #0b0a1a | Dark slide background |
| `--ink` | #100f22 | Main text on light slides |
| `--muted` | #5f5a6c | Secondary text, labels |
| `--line` | #e5def0 | Hairlines, empty dots |
| `--purple` | #9966f5 | Primary accent, section 1 |
| `--deep` | #6c3fc4 | Highlighted title phrase on light slides |
| `--lav` | #c9b3ff | Accent on dark slides |
| `--lavbg` | #efe7fd | Tinted bands and chips |
| `--cream` | #fbf9f5 | Light slide background |
| `--warm` | #fff6f0 | Warm light slide background |
| `--coral` | #e9784f | Section 3, backup slides, "challenge" |
| `--teal` | #2fa58c | Section 2, "after", positive |
| `--blue` | #3f6df2 | Section 4 |

Semantic pairs for tags and cards: purple `#f1eafe`/`#5b32b4`, teal `#e2f5ee`/`#1d6a56`, coral `#fdece4`/`#a8461f`.

Section colours: `--s1` to `--s4`, plus `--backup`.

## Type

| Element | Size | Notes |
|---|---|---|
| Title (`.title`) | 64px, weight 500 | letter-spacing -0.045em, line-height 1.02, balanced wrapping |
| Opening title (`.title.xl`) | 96px | First slide only |
| Lead (`.lead`) | 24px | Muted, about 66 characters wide at most |
| Kicker (`.kicker`) | 16px, weight 600 | Uppercase, letter-spacing .16em |
| Card heading | 26px, weight 600 | |
| Body | 16–24px | Never below 13px, except footnotes at 13px |
| Stat number | 104px | Tight tracking |

Font stack: "Helvetica Neue", Helvetica, Arial, system-ui. Leave it alone unless the user supplies a brand font.

## Backgrounds

- `dark`: night with a faint 64px grid and a purple glow in the top right.
- `violet`: a deep violet gradient with a warm glow in the bottom left. Good for takeaways and the turn.
- `light` (cream), `white`, `warm`: light slides.

Alternate dark and light so the audience can feel the sections change.

## Rebranding

1. Map the brand's colours onto the variables. The main brand colour goes on `--purple`, a darker shade of it on `--deep`, and a light tint on `--lav` and `--lavbg`. Keep teal and coral for positive and negative unless the brand has its own.
2. Update the matching semantic pairs (`--p-bg`/`--p-ink` and so on) so tags stay legible.
3. Check contrast. Body text needs at least 4.5:1 against its background, and large titles at least 3:1. Pale brand colours usually fail as text on cream, so use the darker shade for `.hl`.
4. Brand font: only if the user provides the font file and allows embedding. Embed it as a base64 `@font-face` below `END ENGINE CSS` and put it first in `--font`. Fonts add file size, so embed one or two weights at most.
5. Logo: embed it as an inline SVG or base64 image, usually on the opening slide only.
