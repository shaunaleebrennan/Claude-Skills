# Brand profile

Fill this in once, and every deck the skill builds will use your brand. Leave `status: default` and the skill will use its built-in purple palette.

If your brand details are confidential, keep the filled-in copy in a private fork or in your own installed copy of the skill, not in a public repo.

Put any files this profile points to (logo, font files) in this `brand/` folder.

```yaml
status: default          # change to "custom" once you've filled this in

brand_name:              # e.g. Acme

colours:                 # hex values, e.g. "#1f6feb"
  primary:               # main brand colour: accents, section 1, numbered circles
  primary_dark:          # darker shade of primary: highlighted words in titles on light slides
  primary_light:         # light tint: accents on dark slides
  primary_tint:          # very pale tint: tag and band backgrounds
  dark_background:       # background of dark slides
  text:                  # main text colour on light slides
  muted_text:            # secondary text and labels
  light_background:      # main light slide background
  warm_background:       # optional second light background
  positive:              # "after", good outcomes (default teal)
  negative:              # "challenge", problems (default coral)
  extra:                 # fourth section colour (default blue)

fonts:
  heading:               # e.g. Inter
  body:                  # e.g. Inter
  fallback: '"Helvetica Neue", Helvetica, Arial, system-ui, sans-serif'
  files: []              # e.g. [brand/Inter-Medium.woff2, brand/Inter-SemiBold.woff2]
  embedding_allowed: no  # only "yes" if the font licence allows embedding in files you share

logo:
  on_light:              # e.g. brand/logo-dark.svg (the version that sits on light backgrounds)
  on_dark:               # e.g. brand/logo-white.svg
  placement: opening     # opening | opening-and-closing | every-slide

tone:
  voice:                 # one sentence, e.g. "Confident and plain. Short sentences. No hype."
  spelling: UK           # UK or US
  words_to_use: []
  words_to_avoid: []

imagery:                 # optional, e.g. "Real customer photos only. No stock imagery."
```

## How these map onto the deck

| Brand field | Deck variable |
|---|---|
| primary | `--purple`, `--s1` |
| primary_dark | `--deep` |
| primary_light | `--lav` |
| primary_tint | `--lavbg`, `--p-bg` (with `--p-ink` set to primary_dark) |
| dark_background | `--night` |
| text | `--ink` |
| muted_text | `--muted` |
| light_background | `--cream` |
| warm_background | `--warm` |
| positive | `--teal`, `--s2` |
| negative | `--coral`, `--s3`, `--backup` |
| extra | `--blue`, `--s4` |
| fonts: body | `--font` |
| fonts: heading | `--display` |
| (derived from primary) | `--glow`, `--hl-dark`; dark gradient `--violet-a`, `--violet-b` |

Leave a field empty to keep the default for that variable.
