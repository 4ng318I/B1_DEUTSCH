"""Erzeugt die App-Icons (PNG) aus icons/icon.svg.

Motiv: „B1“ in Weiß auf Grün mit einem Streifen in den deutschen Farben. Alles Wichtige liegt in der
sicheren Zone der maskierbaren Icons (Kreis mit 80 % Durchmesser), damit runde Icons nichts abschneiden.
  icon-192.png, icon-512.png   purpose "any" (abgerundete Ecken)
  icon-maskable-512.png        purpose "maskable" (vollflächig, Android schneidet selbst zu)
  apple-touch-icon.png (180)   vollflächig, iOS rundet selbst
  favicon-32.png               Browser-Tab
Gerendert mit Chromium über Playwright (wie tools/e2e.py). Aufruf: python tools/make_icons.py
"""
import pathlib
import re

from playwright.sync_api import sync_playwright

ICONS = pathlib.Path(__file__).resolve().parent.parent / "icons"
SVG = (ICONS / "icon.svg").read_text(encoding="utf-8")
# Abgerundete Variante: Hintergrund mit Eckenradius (22 % wie Android/iOS-Kacheln)
RUND = re.sub(r'<rect width="512" height="512"', '<rect width="512" height="512" rx="112"', SVG, count=1)

DATEIEN = [
    ("icon-192.png", 192, RUND),
    ("icon-512.png", 512, RUND),
    ("icon-maskable-512.png", 512, SVG),
    ("apple-touch-icon.png", 180, SVG),
    ("favicon-32.png", 32, RUND),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    for name, size, svg in DATEIEN:
        page.set_viewport_size({"width": size, "height": size})
        page.set_content(f'<html><body style="margin:0;background:transparent">'
                         f'<div style="width:{size}px;height:{size}px">{svg.replace("<svg ", f"<svg width={size} height={size} ", 1)}</div></body></html>')
        page.screenshot(path=str(ICONS / name), omit_background=True, clip={"x": 0, "y": 0, "width": size, "height": size})
        print(name, size)
    browser.close()
