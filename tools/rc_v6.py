import os, sys
sys.path.insert(0,'.')
import render as R, demo2 as D, content, content_dec2
from playwright.sync_api import sync_playwright
OUT = os.path.join(R.D, "out_v6c"); os.makedirs(OUT, exist_ok=True); R.OUT = OUT
NEW = [
 ("p02-make-money","Your books","Do you actually<br>make money?",["profit","profit-cards","costs","cash","r20-profit-by-card"]),
 ("p03-what-to-grade","Grading","Stop guessing<br>what to grade.",["grade-sort","centering","d05-grade-math","d06-psa-form","grades-back"]),
 ("p04-whatnot-nights","Whatnot","Whatnot nights,<br>sorted.",["r09-whatnot-show-load","d14-whatnot-books","r08-consignment","whatnot-ship","r16-break-check"]),
 ("p05-store-tuned","eBay store","Your store,<br>tuned up.",["d02-offers","store-check","watchers","relist","store-cats"]),
 ("p06-investor","Collecting","Collect like<br>an investor.",["portfolio","r07-sunday-movers","players","r23-exit-plans","buy-check"]),
 ("p07-show-phone","Card show","Run the show<br>from your phone.",["r10-show-price-sheet","show-buy","show-sale","r12-trade-math","show-recap"]),
]
INSERT = {"c01-comps-are-history":"r01-comps-are-history","c02-read-a-comp":"r03-receipts","c03-behind-the-engine":"r05-exact-card",
 "c04-consignment":"r08-consignment","c05-card-show-checklist":"r10-show-price-sheet","c06-whatnot-week":"d14-whatnot-books",
 "c07-holiday-shipping":"r11-shipping-day","c08-insurance-list":"r17-insurance","c09-gift-money-rules":"buy-check","c10-year-end-checklist":"r24-year-closed"}
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = br.new_page(viewport={"width":1080,"height":1350})
    for slug, k, h, chats in NEW:
        paths = []
        f = os.path.join(OUT, f"{slug}-1.png"); R.shoot(pg, R.carousel_slide({"cover":True,"kicker":k,"h1":h,"body":"Five things you can hand to HobbyIQ, just by saying it. Swipe →"},0,7), 1080,1350,"120px 80px 100px", f); paths.append(f)
        for i, c in enumerate(chats):
            f = os.path.join(OUT, f"{slug}-{i+2}.png"); D.chat_slide(pg, c, "Just say it", f"0{i+1}", f); paths.append(f)
        f = os.path.join(OUT, f"{slug}-7.png"); R.shoot(pg, R.carousel_slide({"cta":True,"h1":"The hard work,<br>simplified.","body":"HobbyIQ works inside your AI. Nothing happens without your yes."},6,7), 1080,1350,"120px 80px 100px", f); paths.append(f)
        res[slug] = paths
    for c in content.CAROUSELS + content_dec2.CAROUSELS:
        paths = R.render_carousel(pg, c)
        if c["slug"] in INSERT:
            f = os.path.join(OUT, f"{c['slug']}-chat.png"); D.chat_slide(pg, INSERT[c["slug"]], "Just ask", "", f)
            paths = paths[:-1] + [f] + paths[-1:]
        res[c["slug"]] = paths
    br.close()
import json; json.dump(res, open("v6_carousels.json","w"), indent=1); print({k:len(v) for k,v in res.items()})
