# Components

**Motion that's automatic:** timelines draw their line, bars wipe in, funnel levels open out, dot grids pop in, photos slowly zoom, highlighted title words on light slides get a marker sweep, and dark slides have a drifting glow. You don't need to add anything for these.

The CSS for every component below is already in `deck-template.html`, so you only write markup. Put components inside `<div class="body">`. Spacing between cards is 22px through `.grid` and `.row`.

## Contents
- Layout helpers
- Cards (white and glass)
- Stat card (with count-up)
- Chat and question bubbles
- Comparison grid
- Timeline
- Agenda (opening slide)
- Persona cards
- Dot grid
- Before/after bars
- Funnel
- Logo wall
- Image with caption
- Tags, numbered circles, icon badges
- Placeholders

## Layout helpers

```html
<div class="grid g3">…three equal columns…</div>   <!-- g2, g3, g4 -->
<div class="row center">…flex row, vertically centred…</div>
```

Use at most four columns. For a visual next to text, use a `.row` with a fixed-width card (420–520px) and a `flex:1` side.

## Cards

White card (light slides):
```html
<div class="card rise" style="--d:.16s">
  <span class="tag teal">Label</span>
  <h3 style="margin-top:14px">Card heading in a few words</h3>
  <p>One or two short sentences.</p>
</div>
```

Glass card (dark and violet slides): the same markup with `class="glass"`.

## Stat card

```html
<div class="card stat rise" style="--d:.16s">
  <div class="num"><span class="count">42</span><small>%</small></div>
  <div class="lbl">What the number means, in one line</div>
  <div class="src">Source: Report name, 2026</div>
</div>
```

The `count` span makes the number count up from zero when the slide opens (or when its build step appears). Write the final value as the text. Commas and decimals are kept, e.g. `<span class="count">1,250</span>` or `<span class="count">3.5</span>`. Use `data-delay="600"` (milliseconds) to start it later.

Use `glass stat` on dark slides. Show three or four side by side in `.grid g3` or `g4`, or one huge stat next to a short explanation. For a number you don't have, use `<div class="num"><span class="ph">[N]</span></div>`.

## Chat and question bubbles

```html
<div class="bubble"><span class="lbl">Customer</span>Where do I find the travel policy?</div>
<div class="bubble me"><span class="lbl">Assistant</span>Here it is, and here's how to book.</div>
```

Stack them in a column with `gap:18px`. These work well for "the question people ask" and for before/after conversations.

## Comparison grid

Three columns: the row label, the weaker option and the stronger option. Add `data-step` so each row builds on a click.

```html
<div class="compare rise" style="--d:.16s">
  <div class="h"></div><div class="h">Option A</div><div class="h good">Option B</div>
  <div class="k" data-step="1">Speed</div><div class="bad" data-step="1">Weeks</div><div class="good" data-step="1">Same day</div>
  <div class="k" data-step="2">Cost</div><div class="bad" data-step="2">…</div><div class="good" data-step="2">…</div>
</div>
```

Keep it to three to five rows.

## Timeline

```html
<div class="timeline g4">
  <div class="t rise" style="--d:.16s"><div class="num-c">1</div><h3>Step name</h3><p>One short sentence.</p><span class="chip">+5 min</span></div>
  <div class="t rise" style="--d:.24s"><div class="num-c s2">2</div><h3>…</h3><p>…</p></div>
</div>
```

Use `g3`, `g4` or `style="grid-template-columns:repeat(5,1fr)"`. Chips are optional. Only show times the user gave you.

## Agenda (opening slide)

```html
<div class="body" style="justify-content:flex-end">
  <div class="agenda">
    <div class="item rise" style="--d:.24s"><span class="sec">1</span><b>Section name</b><span>One-line description</span></div>
    <div class="item rise" style="--d:.30s"><span class="sec s2">2</span><b>…</b><span>…</span></div>
    <div class="item rise" style="--d:.36s"><span class="sec s3">3</span><b>…</b><span>…</span></div>
    <div class="item rise" style="--d:.42s"><span class="sec s4">4</span><b>…</b><span>…</span></div>
  </div>
</div>
```

The section numbers and colours here must match the kickers on the later slides.

## Persona cards

```html
<div class="persona rise" style="--d:.16s">
  <div class="band"><div class="avatar">IT</div><div class="role">IT director<small>Owns the stack</small></div></div>
  <div class="blocks">
    <div class="blk challenge"><span class="tag coral">Challenge</span><br>Their problem in one line.</div>
    <div class="join">&darr;</div>
    <div class="blk after"><span class="tag teal">After</span><br>What changes for them.</div>
  </div>
</div>
```

Band colours: no extra class for purple, `teal` or `coral`. With a photo, use `<div class="avatar"><img src="data:image/jpeg;base64,…" alt="Name"></div>`.

## Dot grid (one dot = one unit)

```html
<div class="dots" aria-label="12 out of 100">
  <i class="on"></i>…(12 times)…<i></i>…(88 times)…
</div>
```

There are 20 dots per row. Write out every `<i>`. Say what one dot stands for in a caption next to the grid.

## Before/after bars

```html
<div class="bars">
  <div class="bar"><span>Before</span><div class="track"><div class="fill" style="width:80%">8 hrs</div></div></div>
  <div class="bar after"><span>After</span><div class="track"><div class="fill" style="width:20%">2 hrs</div></div></div>
</div>
```

Widths must be proportional to the real values.

## Funnel

```html
<div class="funnel">
  <div class="lvl" style="width:100%">Stage one · 1,000</div>
  <div class="lvl" style="width:78%">Stage two · 420</div>
  <div class="lvl" style="width:56%">Stage three · 160</div>
  <div class="lvl" style="width:36%">Won · 40</div>
</div>
```

## Logo wall

```html
<div class="logos">
  <div class="tile"><img src="data:image/svg+xml;base64,…" alt="Company"></div>
  <div class="tile">Company name</div>
</div>
```

Only use logos and names the user supplied. Text tiles are fine when no logo file was given.

## Image with caption

```html
<div class="media" style="height:420px">
  <img src="data:image/jpeg;base64,…" alt="What it shows">
  <div class="cap"><b>Caption title</b><br>Short caption</div>
</div>
```

Images are never stretched (they use `object-fit:cover`). Text on an image always sits on the gradient caption or on a card.

## Tags, numbered circles, icon badges

```html
<span class="tag">Purple</span> <span class="tag teal">Teal</span> <span class="tag coral">Coral</span>
<div class="num-c s3">3</div>
<div class="badge teal"><svg viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"/></svg></div>
```

## Placeholders

```html
<span class="ph">[STAT: what's needed]</span>
<span class="ph">[QUOTE: customer, role]</span>
<span class="ph">[LOGO: company]</span>
```
