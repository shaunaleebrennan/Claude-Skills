#!/usr/bin/env python3
"""Check an HTML deck built from deck-template.html.

Opens the deck at 1600x900, shows every build on every slide, saves a
screenshot per slide and reports elements that spill outside the slide's
padded area or clip their own text.

Usage:
    python check_deck.py path/to/deck.html [--out screenshots_dir]

Needs Playwright with Chromium (pip install playwright && playwright install chromium).
Exit code 1 means problems were found.
"""
import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

CHECK_JS = r"""
() => {
  const scene = document.querySelector('.scene.active');
  const sr = scene.getBoundingClientRect();
  const cs = getComputedStyle(scene);
  const pad = {
    t: parseFloat(cs.paddingTop), r: parseFloat(cs.paddingRight),
    b: parseFloat(cs.paddingBottom), l: parseFloat(cs.paddingLeft)
  };
  const box = { l: sr.left + pad.l, t: sr.top + pad.t, r: sr.right - pad.r, b: sr.bottom - pad.b };
  const issues = [];
  const name = el => {
    let s = el.tagName.toLowerCase();
    if (el.className && typeof el.className === 'string') s += '.' + el.className.trim().split(/\s+/).join('.');
    const txt = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 50);
    return txt ? `${s} "${txt}"` : s;
  };
  for (const el of scene.querySelectorAll('*')) {
    if (el.closest('.notes') || el.closest('.panel, .bleed')) continue;
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const tol = 2;
    if (r.right > box.r + tol || r.bottom > box.b + tol || r.left < box.l - tol || r.top < box.t - tol) {
      // Only report the outermost offender
      const p = el.parentElement;
      const pr = p ? p.getBoundingClientRect() : null;
      const parentOut = pr && (pr.right > box.r + tol || pr.bottom > box.b + tol || pr.left < box.l - tol || pr.top < box.t - tol);
      if (!parentOut || p === scene) {
        issues.push(`outside safe area: ${name(el)} (right ${Math.round(r.right - sr.left)}, bottom ${Math.round(r.bottom - sr.top)})`);
      }
    }
    if ((st.overflow === 'hidden' || st.overflowY === 'hidden' || st.overflowX === 'hidden') &&
        (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) &&
        !el.classList.contains('scene') && el.textContent.trim()) {
      issues.push(`clipped content: ${name(el)}`);
    }
    const fs = parseFloat(st.fontSize);
    if (fs < 13 && el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) {
      issues.push(`text below 13px (${fs}px): ${name(el)}`);
    }
  }
  return { title: scene.getAttribute('aria-label'), issues };
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--out", default="deck-check")
    args = ap.parse_args()

    deck = pathlib.Path(args.deck).resolve()
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    problems = 0

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": 900})
        page.emulate_media(reduced_motion="reduce")
        page.goto(deck.as_uri())
        page.wait_for_timeout(300)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.add_style_tag(content=".navbar{display:none!important}")
        page.evaluate("document.body.classList.add('all')")
        count = page.evaluate("document.querySelectorAll('.scene').length")

        for i in range(1, count + 1):
            page.evaluate(f"location.hash = '#{i}'")
            page.wait_for_timeout(250)
            res = page.evaluate(CHECK_JS)
            shot = out / f"slide-{i:02d}.png"
            page.screenshot(path=str(shot))
            status = "ok" if not res["issues"] else f"{len(res['issues'])} issue(s)"
            print(f"[{i:02d}] {res['title']} -> {status}")
            for msg in res["issues"]:
                print(f"     - {msg}")
            problems += len(res["issues"])

        if errors:
            print("JavaScript errors:")
            for e in errors:
                print("  -", e)
            problems += len(errors)
        browser.close()

    print(f"\nScreenshots saved to {out}/. {problems} problem(s) found.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
