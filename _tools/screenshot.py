#!/usr/bin/env python3
"""Screenshot a built preview for the outreach email.

Usage:
    python3 _tools/screenshot.py <slug> [out.jpg]

Renders <slug>/index.html locally with headless Chromium (Playwright) at
1280x900 and writes <slug>/preview.jpg (or the path given). The image is
published with the preview, so the outreach email can show it with a normal
<img src="https://huzaifali24.github.io/kodex-previews/<slug>/preview.jpg">
instead of a base64 attachment. Prints the output path and size.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python3 _tools/screenshot.py <slug> [out.jpg]")
    slug = sys.argv[1]
    page_path = ROOT / slug / "index.html"
    if not page_path.exists():
        sys.exit(f"screenshot.py: {page_path} not found; run build.py first")
    out = Path(sys.argv[2]) if len(sys.argv) == 3 else ROOT / slug / "preview.jpg"

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
        page.goto(page_path.as_uri(), wait_until="load", timeout=45000)
        page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
        page.wait_for_timeout(900)
        page.screenshot(path=str(out), type="jpeg", quality=74, full_page=False)
        browser.close()
    print(f"{out} {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
