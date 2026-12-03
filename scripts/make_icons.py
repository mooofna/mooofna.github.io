"""Draw the site icon: "M" in Newsreader, adaptive to light and dark browser chrome.

The letter is a glyph outline extracted from the site's self-hosted Newsreader
variable font, so the icon never depends on local system fonts. Writes
public/favicon.svg (transparent, switching colour via prefers-color-scheme).
PNG and ICO fallbacks follow from scripts/render_icons.ts and
scripts/make_ico.py (npm run icons).
Usage: uv run --with fonttools --with brotli python scripts/make_icons.py
"""

from __future__ import annotations

from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT = Path("node_modules/@fontsource-variable/newsreader/files/newsreader-latin-opsz-normal.woff2")
OUT = Path("public/favicon.svg")
SIZE = 64
TEXT = "M"
MARGIN = 6  # generous breathing room while staying crisp at 16 px

font = instantiateVariableFont(TTFont(FONT), {"wght": 550, "opsz": 18})
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()

glyph = glyphs[cmap[ord(TEXT)]]
bounds = BoundsPen(glyphs)
glyph.draw(bounds)
xmin, ymin, xmax, ymax = bounds.bounds

scale = min((SIZE - 2 * MARGIN) / (xmax - xmin), (SIZE - 2 * MARGIN) / (ymax - ymin))
width = (xmax - xmin) * scale
height = (ymax - ymin) * scale
tx = (SIZE - width) / 2 - xmin * scale
ty = (SIZE + height) / 2 + ymin * scale

pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, tx, ty)))

OUT.write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}">'
    "<style>path{fill:#222222}@media(prefers-color-scheme:dark){path{fill:#f2f2ee}}</style>"
    f'<path d="{pen.getCommands()}"/></svg>\n'
)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
