import os, sys, json, shutil
sys.path.insert(0, '.')
import story_v7 as V
from playwright.sync_api import sync_playwright
OUT = "out_v7c"; os.makedirs(OUT, exist_ok=True)
car = json.load(open("v6_carousels.json"))
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1080, "height": 1350})
    for key, paths in car.items():
        new = []
        for i, src in enumerate(paths):
            dst = os.path.join(OUT, os.path.basename(src))
            if i == 0 and key in V.WC:
                dst = os.path.join(OUT, f"{key}-cover.png"); V.post_cover(pg, key, dst)
            else:
                shutil.copy(src, dst)
            new.append(dst)
        res[key] = new
    br.close()
json.dump(res, open("v7_carousels.json", "w"), indent=1); print({k: len(v) for k, v in res.items()})
