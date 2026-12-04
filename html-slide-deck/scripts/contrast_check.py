#!/usr/bin/env python3
"""Check the colour pairs a deck uses against WCAG AA.

Usage:
    python contrast_check.py path/to/deck.html [--theme editorial]

If the deck's <body> has a theme-NAME class, that style preset is checked
automatically. Use --theme to check a preset in any file that contains it
(e.g. assets/style-presets.css).

White-on-colour pairs use the 3:1 large-text threshold: the numbers in
section dots are bold and repeat a section name that is written out in
full, and bar labels and bubbles are 19px bold or larger.

Reads every :root block in the deck (later blocks override earlier ones),
checks each text/background pair the template uses, and suggests the
nearest shade that passes for anything that fails. Exit code 1 on failure.
Uses only the Python standard library.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from brandkit import contrast, shade_to_pass  # noqa: E402

# (foreground, background, minimum ratio, where it appears, what to adjust)
PAIRS = [
    ("--ink", "--cream", 4.5, "body text on light slides", "fg"),
    ("--ink", "--warm", 4.5, "body text on warm slides", "fg"),
    ("--muted", "--cream", 4.5, "secondary text on light slides", "fg"),
    ("--muted", "#ffffff", 4.5, "secondary text on white cards", "fg"),
    ("--deep", "--cream", 3.0, "highlighted title words (large text)", "fg"),
    ("--deep", "#ffffff", 3.0, "highlighted title words on white slides", "fg"),
    ("--p-ink", "--p-bg", 4.5, "purple tags", "fg"),
    ("--t-ink", "--t-bg", 4.5, "teal tags", "fg"),
    ("--c-ink", "--c-bg", 4.5, "coral tags", "fg"),
    ("#ffffff", "--night", 4.5, "text on dark slides", "bg"),
    ("--lav", "--night", 4.5, "accent text on dark slides", "fg"),
    ("#ffffff", "--purple", 3.0, "white bold numbers in section dots, purple chat bubble", "bg"),
    ("#ffffff", "--teal", 3.0, "white bold numbers and bar labels on teal", "bg"),
    ("#ffffff", "--coral", 3.0, "white bold numbers and bar labels on coral", "bg"),
    ("#ffffff", "--blue", 3.0, "white bold numbers on blue", "bg"),
]


def read_vars(html, theme=None):
    vars_ = {}
    blocks = re.findall(r":root\s*\{([^}]*)\}", html)
    if theme is None:
        m = re.search(r'<body[^>]*class="[^"]*\btheme-(\w+)', html)
        theme = m.group(1) if m else None
    if theme:
        blocks += re.findall(r"(?<![\w-])\.theme-%s\s*\{([^}]*)\}" % re.escape(theme), html)
    for block in blocks:
        for name, val in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);?", block):
            vars_[name] = val.strip()

    def resolve(v, depth=0):
        m = re.fullmatch(r"var\((--[\w-]+)\)", v)
        if m and depth < 10:
            return resolve(vars_.get(m.group(1), ""), depth + 1)
        return v
    return {k: resolve(v) for k, v in vars_.items()}


def colour(token, vars_):
    v = vars_.get(token, token) if token.startswith("--") else token
    return v if re.fullmatch(r"#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?", v or "") else None


def main():
    args = sys.argv[1:]
    theme = None
    if "--theme" in args:
        i = args.index("--theme"); theme = args[i + 1]; del args[i:i + 2]
    if len(args) != 1:
        sys.exit(__doc__)
    vars_ = read_vars(pathlib.Path(args[0]).read_text(encoding="utf-8"), theme)
    if theme:
        print(f"Checking style preset: {theme}")
    fails = 0
    for fg, bg, target, where, adjust in PAIRS:
        f, b = colour(fg, vars_), colour(bg, vars_)
        if not f or not b:
            print(f"  skip  {fg} on {bg}: not a plain hex value")
            continue
        r = contrast(f, b)
        ok = r >= target
        line = f"  {'pass' if ok else 'FAIL'}  {r:4.1f}:1 (needs {target}:1)  {fg} {f} on {bg} {b}  ({where})"
        if not ok:
            fails += 1
            if adjust == "fg":
                fix = shade_to_pass(f, b, target)
                line += f"\n        try {fg}: {fix}" if fix else "\n        no shade of this colour passes; use the text colour instead"
            else:
                fix = shade_to_pass(b, f, target, "darker")
                line += f"\n        try {bg}: {fix}" if fix else "\n        no shade of this colour passes"
        print(line)
    print(f"\n{fails} pair(s) fail." if fails else "\nAll pairs pass.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
