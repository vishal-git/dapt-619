# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright", "pypdf"]
# ///
"""Export an HTML deck to PDF: one page per slide, all click-builds revealed.

Usage:  uv run slides/html/export_pdf.py slides/html/part-2
Writes <deck>/<deck-name>.pdf (e.g. part-2/part-2.pdf).
"""
import io
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

W, H = 1280, 720

deck_dir = Path(sys.argv[1]).resolve()
out = deck_dir / f"{deck_dir.name}.pdf"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": W, "height": H + 6})
    page.goto((deck_dir / "index.html").as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.emulate_media(media="screen")
    # No animations; hide the presenter-only HUD and progress bar.
    page.add_style_tag(content="""
        #hud, #progress, #help, #helpbox { display: none !important; }
        *, *::before, *::after { animation: none !important; transition: none !important; }
    """)
    page.evaluate("document.body.classList.add('no-anim')")
    n = page.evaluate("Deck.count")
    writer = PdfWriter()
    for i in range(n):
        page.evaluate(f"Deck.goto({i}, Deck.steps[{i}].length)")
        page.wait_for_timeout(150)
        pdf = page.pdf(width=f"{W}px", height=f"{H + 6}px", print_background=True,
                       margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                       page_ranges="1")
        writer.add_page(PdfReader(io.BytesIO(pdf)).pages[0])
        print(f"\rslide {i + 1}/{n}", end="", flush=True)
    browser.close()

with open(out, "wb") as f:
    writer.write(f)
print(f"\nwrote {out}")
