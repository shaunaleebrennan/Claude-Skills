# Convert an HTML deck to slides

Use this after you have an HTML deck you're happy with and someone needs an editable PowerPoint or Google Slides version. Send it in the same conversation as the HTML deck, or attach the .html file.

It works best in Claude with code execution turned on, because Claude needs to open the deck in a browser to measure and export each layer.

**How it works:** every visual is exported as its own image, positioned exactly where it sits in the HTML, and every piece of text goes on top as a normal editable text box. You get the HTML's look (gradients, glows, shadows, glass cards) with text you can still edit, and you can nudge or delete each visual on its own.

---

Convert this HTML deck into an editable [PowerPoint (.pptx) / Google Slides] file, using layered images for the visuals and native text boxes for all text.

**Set-up**
- Open the deck in a browser at exactly 1600 x 900, with every click-by-click build visible (press "A", or add the `all` class to the body). Make the slide 16:9 and map 1600 x 900 pixels onto it exactly, so every position carries over.
- If you can't run a browser, stop and tell me. Don't guess positions.

**Build each slide from three layers, bottom to top**
1. **Background:** one full-slide image of the background only (colour, gradient, grid, glow), with all text and elements hidden.
2. **Visuals:** each visual element as its own image with a transparent background: every card, bubble, badge, icon, persona band, timeline line, dot grid, bar, funnel level, logo and photo. Hide all text inside the element before exporting it, and include its shadow. Place each image at the exact position and size it has in the HTML. Export at 2x for sharpness, as PNG (or SVG for PowerPoint, if the element is simple enough to export cleanly).
3. **Text:** every piece of text as a native, editable text box, including titles, kickers, numbers in stat cards, labels, tags and table cells. Position each one from the browser's measurements, and match the font, size, weight, colour, letter-spacing and line-height. Never bake text into an image. A highlighted title phrase becomes a coloured text run inside the same text box. A gradient-coloured phrase becomes its lighter solid colour.

**Make it easy to edit**
- Name every layer clearly in the selection pane (for example "Card 2", "Card 2 – title", "Background"), and group each card with its text.
- Leave spare room in text boxes, because cards are images and won't grow if someone writes longer text.
- If the deck uses a font that isn't on most machines, keep the font name and tell me which fonts need installing.

**Content**
- One slide per scene, in the same order, with the backup slides at the end labelled "Backup".
- Keep all copy word for word. Keep placeholders such as [STAT: …] as they are, so they're easy to find.
- Put each scene's speaker notes into that slide's notes.
- Drop the animations and show each slide fully built.

When you're done, list anything that didn't convert cleanly and any fonts I need to install.
