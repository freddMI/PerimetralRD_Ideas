#!/usr/bin/env python3
"""Guarda una captura de pantalla completa de una URL en PNG.

Uso: python3 captura.py <url> [salida.png]
Si no se indica salida, se guarda junto al script como captura_<dominio>.png
"""
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: python3 captura.py <url> [salida.png]")

    url = sys.argv[1]
    if not re.match(r"^https?://", url):
        url = "https://" + url

    if len(sys.argv) > 2:
        salida = Path(sys.argv[2])
    else:
        dominio = urlparse(url).netloc.replace("www.", "")
        salida = Path(__file__).parent / f"captura_{dominio}.png"
    salida.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.screenshot(path=str(salida), full_page=True)
        browser.close()

    print(salida.resolve())


if __name__ == "__main__":
    main()
