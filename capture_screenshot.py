"""Capture a screenshot of output/email_preview.html using Playwright.

Usage:
  pip install playwright
  playwright install chromium
  python capture_screenshot.py

If Playwright isn't available, this script prints the install steps.
"""
import os

HTML_PATH = os.path.join('output', 'email_preview.html')
OUT_IMAGE = os.path.join('assets', 'output.png')

def ensure_preview_exists():
    if not os.path.exists(HTML_PATH):
        print(f"Missing {HTML_PATH}. Run preview.py first.")
        return False
    return True

def main():
    if not ensure_preview_exists():
        return

    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        print('Playwright not installed. Install with: pip install playwright && playwright install chromium')
        return

    os.makedirs('assets', exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width':900, 'height':800})
        page.goto('file://' + os.path.abspath(HTML_PATH))
        page.screenshot(path=OUT_IMAGE, full_page=True)
        browser.close()
    print(f'Wrote screenshot to {OUT_IMAGE}')

if __name__ == '__main__':
    main()
