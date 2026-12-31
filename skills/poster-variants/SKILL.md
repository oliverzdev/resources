---
name: poster-variants
description: Lay out approved multilingual campaign text as separate editable SVG posters in square, portrait and landscape sizes. Use for short text-led posters without external fonts or images.
---

# Poster Variants

Collect the original headline and call to action. List the approved text for each locale alongside the source. Ask which names, dates and prices must be preserved. Flag missing or ambiguous translations before use. The script does not translate, import artwork or edit an existing image.

Use sample.json as the format. The brand line is shared across all posters. Each locale has one to three short, manually broken headline lines and a call to action. Use short language codes like en or es-MX. Choose one or more of square, portrait and landscape. Layout assumes horizontal left-to-right text.

Run `python3 scripts/run.py sample.json -o layout.json` for the size and text manifest. Run `python3 scripts/run.py sample.json --export posters` for a new directory of SVG files. Use Python 3.9+ from the extracted folder. Substitute the approved input and new output names for real work.

Review every version in the intended browser or vector editor. Text remains editable. Font availability and glyph widths can differ, especially across scripts. Compare dates, prices and brand spelling against approved originals, check margins and platform controls, and shorten long lines rather than shrinking text indefinitely. Do not upload or publish.
