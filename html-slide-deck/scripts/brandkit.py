"""Shared colour helpers for extract_brand.py and contrast_check.py."""
import colorsys


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def luminance(h):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def set_lightness(h, l):
    r, g, b = (c / 255 for c in hex_to_rgb(h))
    hh, _, s = colorsys.rgb_to_hls(r, g, b)
    return rgb_to_hex(tuple(c * 255 for c in colorsys.hls_to_rgb(hh, l, s)))


def lightness(h):
    r, g, b = (c / 255 for c in hex_to_rgb(h))
    return colorsys.rgb_to_hls(r, g, b)[1]


def shade_to_pass(colour, against, target, move="auto"):
    """Nearest shade of `colour` (same hue and saturation) with contrast >= target
    against `against`. move: 'darker', 'lighter' or 'auto'."""
    if contrast(colour, against) >= target:
        return colour
    if move == "auto":
        move = "darker" if luminance(against) > 0.4 else "lighter"
    l = lightness(colour)
    step = -0.01 if move == "darker" else 0.01
    while 0 <= l <= 1:
        l += step
        c = set_lightness(colour, max(0, min(1, l)))
        if contrast(c, against) >= target:
            return c
    return None


def mix(a, b, t):
    """Blend colour a towards b by t (0..1)."""
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))
