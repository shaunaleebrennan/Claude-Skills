#!/usr/bin/env python3
"""Pull brand colours, fonts and logo candidates out of a PowerPoint template.

Usage:
    python extract_brand.py template.potx [--logos-out folder]

Works with .pptx and .potx. Uses only the Python standard library.
Prints what the theme defines, then a suggested brand profile in the
brand/brand.md format. Treat the suggestion as a starting point: the
theme's accent order is not always the brand's priority order.
"""
import argparse
import pathlib
import posixpath
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from brandkit import contrast, luminance, mix, shade_to_pass  # noqa: E402

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/package/2006/relationships",
}
SLOTS = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "hlink", "folHlink"]


def rels(z, part):
    d, f = posixpath.split(part)
    rp = posixpath.join(d, "_rels", f + ".rels")
    if rp not in z.namelist():
        return []
    root = ET.fromstring(z.read(rp))
    out = []
    for r in root.findall("r:Relationship", NS):
        tgt = r.get("Target")
        if r.get("TargetMode") == "External":
            continue
        out.append((r.get("Type").rsplit("/", 1)[-1], posixpath.normpath(posixpath.join(d, tgt))))
    return out


def find_theme(z):
    masters = sorted(n for n in z.namelist() if re.match(r"ppt/slideMasters/slideMaster\d+\.xml$", n))
    for m in masters:
        for typ, tgt in rels(z, m):
            if typ == "theme" and tgt in z.namelist():
                return tgt
    themes = sorted(n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml$", n))
    return themes[0] if themes else None


def read_colours(theme_xml):
    root = ET.fromstring(theme_xml)
    scheme = root.find(".//a:clrScheme", NS)
    out = {}
    if scheme is None:
        return out
    for slot in SLOTS:
        el = scheme.find(f"a:{slot}", NS)
        if el is None:
            continue
        srgb = el.find("a:srgbClr", NS)
        sysc = el.find("a:sysClr", NS)
        val = srgb.get("val") if srgb is not None else (sysc.get("lastClr") if sysc is not None else None)
        if val:
            out[slot] = "#" + val.lower()
    return out


def read_fonts(theme_xml):
    root = ET.fromstring(theme_xml)
    def get(tag):
        el = root.find(f".//a:fontScheme/a:{tag}/a:latin", NS)
        return el.get("typeface") if el is not None else None
    return {"heading": get("majorFont"), "body": get("minorFont")}


def embedded_fonts(z):
    if "ppt/presentation.xml" not in z.namelist():
        return []
    root = ET.fromstring(z.read("ppt/presentation.xml"))
    return sorted({f.get("typeface") for f in root.findall(".//p:embeddedFont/p:font", NS) if f.get("typeface")})


def logo_candidates(z):
    """Images placed on slide masters and layouts are usually logos."""
    found = {}
    parts = [n for n in z.namelist() if re.match(r"ppt/(slideMasters|slideLayouts)/[^/]+\.xml$", n)]
    for p in parts:
        for typ, tgt in rels(z, p):
            if typ == "image" and tgt in z.namelist():
                found.setdefault(tgt, set()).add(posixpath.basename(p))
    return found


def suggest(c):
    text = c.get("dk1", "#111111")
    light = c.get("lt1", "#ffffff")
    dk2 = c.get("dk2")
    dark_bg = dk2 if dk2 and luminance(dk2) < 0.08 else (text if luminance(text) < 0.08 else "#0b0a1a")
    primary = c.get("accent1", "#9966f5")
    primary_dark = shade_to_pass(primary, light, 4.5, "darker") or text
    primary_light = mix(primary, "#ffffff", 0.55)
    if contrast(primary_light, dark_bg) < 4.5:
        primary_light = shade_to_pass(primary_light, dark_bg, 4.5, "lighter") or "#ffffff"
    accents = [c[k] for k in ("accent2", "accent3", "accent4", "accent5", "accent6") if k in c]
    return {
        "primary": primary,
        "primary_dark": primary_dark,
        "primary_light": primary_light,
        "primary_tint": mix(primary, "#ffffff", 0.88),
        "dark_background": dark_bg,
        "text": text,
        "muted_text": shade_to_pass(mix(text, light, 0.45), light, 4.5, "darker") or text,
        "light_background": light,
        "warm_background": c.get("lt2", ""),
        "positive": accents[0] if len(accents) > 0 else "",
        "negative": accents[1] if len(accents) > 1 else "",
        "extra": accents[2] if len(accents) > 2 else "",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--logos-out", help="copy logo candidates into this folder")
    a = ap.parse_args()

    with zipfile.ZipFile(a.file) as z:
        theme = find_theme(z)
        if not theme:
            sys.exit("No theme found. Is this a PowerPoint file?")
        txml = z.read(theme)
        colours, fonts = read_colours(txml), read_fonts(txml)
        emb, logos = embedded_fonts(z), logo_candidates(z)

        print(f"Theme: {theme}\n\nTheme colours:")
        for k, v in colours.items():
            print(f"  {k:9} {v}")
        print(f"\nFonts: heading = {fonts['heading']}, body = {fonts['body']}")
        print("Embedded fonts: " + (", ".join(emb) if emb else "none (the font files are not in the template)"))
        print("\nLogo candidates (images on masters and layouts):")
        if not logos:
            print("  none found")
        for path, where in sorted(logos.items()):
            print(f"  {path}  ({z.getinfo(path).file_size / 1024:.1f} KB, on {', '.join(sorted(where))})")
            if a.logos_out:
                out = pathlib.Path(a.logos_out)
                out.mkdir(parents=True, exist_ok=True)
                (out / posixpath.basename(path)).write_bytes(z.read(path))

    s = suggest(colours)
    print("\nSuggested brand profile (check before using):\n")
    print("status: custom\ncolours:")
    for k, v in s.items():
        print(f'  {k}: "{v}"' if v else f"  {k}:")
    print("fonts:")
    print(f"  heading: {fonts['heading'] or ''}\n  body: {fonts['body'] or ''}")
    print("\nNotes: primary_dark, primary_light, primary_tint and muted_text are calculated from the theme,"
          " not defined by it. The accent order may not match the brand's priorities.")


if __name__ == "__main__":
    main()
