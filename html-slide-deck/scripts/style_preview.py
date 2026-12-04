#!/usr/bin/env python3
"""Make a style preview: the first slides of a deck in all three presets.

Usage:
    python style_preview.py deck.html preview.html [--slides 2]

Takes the first N scenes of a deck you've started (default 2: the opening
slide and one content slide), repeats them once per preset in
assets/style-presets.css, and writes a preview deck the user can click
through. Each scene is labelled with its preset name in the nav bar.
Uses only the Python standard library.
"""
import argparse
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
PRESETS_CSS = (HERE.parent / "assets" / "style-presets.css").read_text(encoding="utf-8")
PRESETS = re.findall(r"PRESET: (\w+) ----------\n", PRESETS_CSS)
MARKER = "/* END ENGINE CSS. Put deck-specific CSS below this line. */"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("out")
    ap.add_argument("--slides", type=int, default=2)
    a = ap.parse_args()

    html = pathlib.Path(a.deck).read_text(encoding="utf-8")
    start, end = html.index("<main"), html.index("</main>")
    main_open = html[start:html.index(">", start) + 1]
    body = re.sub(r"<!--.*?-->", "", html[start:end], flags=re.S)  # ignore commented-out markup
    scenes = re.findall(r"<section\b[^>]*\bclass=\"scene\b.*?</section>", body, flags=re.S)
    if not scenes:
        raise SystemExit("No scenes found in the deck.")
    picked = scenes[: a.slides]

    # Drop any theme class or brand :root overrides so each preset shows cleanly
    body_html = re.sub(r'<body\s+class="[^"]*theme-[^"]*"', "<body", html)
    head, tail = body_html.split(MARKER, 1)
    tail = tail[tail.index("</style>"):]  # discard deck-specific CSS after the marker

    out_scenes = []
    for name in PRESETS:
        for i, sc in enumerate(picked, 1):
            sc = re.sub(r'class="scene\b', f'class="scene theme-{name}', sc, count=1)
            sc = re.sub(r'\sdata-label="[^"]*"', "", sc, count=1)
            sc = re.sub(r"\sdata-backup\b", "", sc, count=1)
            sc = sc.replace("<section", f'<section data-label="{name.title()} {i}"', 1)
            out_scenes.append(sc)

    banner = "<!-- STYLE PREVIEW: " + ", ".join(PRESETS) + " -->"
    page = (head + MARKER + "\n" + PRESETS_CSS + "\n" + tail)
    s, e = page.index("<main"), page.index("</main>")
    page = page[:s] + main_open + "\n" + banner + "\n" + "\n".join(out_scenes) + "\n" + page[e:]
    page = re.sub(r"<title>.*?</title>", "<title>Style preview</title>", page, count=1, flags=re.S)
    pathlib.Path(a.out).write_text(page, encoding="utf-8")
    print(f"Wrote {a.out}: {len(picked)} slide(s) x {len(PRESETS)} styles ({', '.join(PRESETS)}).")


if __name__ == "__main__":
    main()
