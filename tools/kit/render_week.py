"""Render a weekly cal_<YYYYMMDD>.py with the posts.py templates.
Usage: python3 render_week.py cal_20261214   (module name, no .py)
Files are numbered from the module's START_INDEX so names stay unique across weeks."""
import importlib, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import posts
mod = importlib.import_module(sys.argv[1])
start = getattr(mod, "START_INDEX", 1)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": posts.W, "height": posts.Hh})
    for i, p in enumerate(mod.CAL):
        n = start + i
        html = posts.render_one(p, n)
        pg.set_content(f"<html><head><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:Poppins,sans-serif;-webkit-font-smoothing:antialiased}}</style></head><body>{html}</body></html>")
        pg.wait_for_timeout(120)
        name = f"{n:02d}_{p['d'][5:].replace('-','')}_{p['t']}.jpg"
        pg.screenshot(path=str(posts.OUT / name), type="jpeg", quality=90)
        p["file"] = name
        print(name)
    b.close()
