import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, story as S
from content_dec2 import REELS, CAROUSELS, STORIES
from playwright.sync_api import sync_playwright
R.OUT = os.path.join(R.D, "out2"); os.makedirs(R.OUT, exist_ok=True)
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    for r in REELS: R.render_reel(pg, r, only_frames=(mode == "frames"))
    if mode != "frames":
        for s in STORIES: R.shoot(pg, S.story_html(s), 1080, 1920, "210px 88px 190px", os.path.join(R.OUT, s["slug"] + ".png"))
    pg.set_viewport_size({"width": 1080, "height": 1350})
    for c in CAROUSELS: R.render_carousel(pg, c)
    br.close()
print("done")
