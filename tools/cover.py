import os, sys
sys.path.insert(0,'.')
import render as R
from playwright.sync_api import sync_playwright
OUT="out_covers"; os.makedirs(OUT,exist_ok=True)
def cover(kicker, title):
    parts=title.rsplit("<br>",1)
    title=parts[0]+"<br><span style=\"color:#86e04e\">"+parts[1]+"</span>" if len(parts)==2 else title
    # grid shows ~the middle 1080x1440 (y 240-1680): keep everything inside it
    return f"""<div style="position:absolute;left:0;top:240px;width:1080px;height:1440px;box-sizing:border-box;padding:120px 90px;display:flex;flex-direction:column;justify-content:center;gap:56px">
<span style="{R.BC};font-weight:700;font-size:52px;letter-spacing:8px;color:#86e04e;text-transform:uppercase">{kicker}</span>
<h1 style="margin:0;{R.BC};font-weight:700;font-size:162px;line-height:.94;color:#eaf2ff;text-transform:uppercase">{title}</h1>
<div style="width:240px;height:14px;background:#86e04e;border-radius:7px"></div>
<img src="{R.LOGO}" style="width:420px;height:auto;margin-top:30px"></div>"""
COVERS = {
 'd02-offers': ("eBay offers","8 offers.<br>One yes."),
 'd03-morning': ("Every morning","Coffee.<br>One list."),
 'd04-label': ("Private sales","Screenshot in.<br>Label out."),
 'd05-grade-math': ("Grading","Do the math<br>first."),
 'd06-psa-form': ("PSA","Your sub,<br>filled in."),
 'd14-whatnot-books': ("Whatnot","Show's over.<br>Books done."),
 'r01-comps-are-history': ("Pricing","Last sold<br>is not<br>a price."),
 'r02-no-comps-numbered': ("No comps?","What's your<br>/5 worth?"),
 'r03-receipts': ("Pricing","Every price<br>gets a<br>receipt."),
 'r04-comp-mistakes': ("Pricing","3 comp<br>mistakes."),
 'r05-exact-card': ("Pricing","Wrong card.<br>Wrong price."),
 'r06-thin-comp': ("Pricing","2 sales in<br>90 days?"),
 'r07-sunday-movers': ("Sunday","What moved<br>this week?"),
 'r08-consignment': ("Consignment","Selling<br>for friends?"),
 'r09-whatnot-show-load': ("Whatnot","Load the<br>show in<br>one line."),
 'r10-show-price-sheet': ("Card show","Walk in<br>priced."),
 'r11-shipping-day': ("Shipping day","12 orders.<br>One yes."),
 'r12-trade-math': ("Trade night","Is this trade<br>fair?"),
 'r13-dead-money': ("Inventory","Where's your<br>money stuck?"),
 'r14-delivery-watch': ("Shipping","\"Where's<br>my card?\""),
 'r15-buy-list': ("Buying","Buy at your<br>number."),
 'r16-break-check': ("Breaks","Is that spot<br>worth it?"),
 'r17-insurance': ("Collection","What's it<br>all worth?"),
 'r18-christmas-pulls': ("Merry Christmas","What did<br>you pull?"),
 'r19-auction-plan': ("Auctions","One max bid.<br>No tilt."),
 'r20-profit-by-card': ("Your year","What made<br>money?"),
 'r21-tax-pack': ("Year end","The year,<br>in one pack."),
 'r22-1099k': ("Year end","Does eBay<br>match you?"),
 'r23-exit-plans': ("2027","Every hold<br>gets an exit."),
 'r24-year-closed': ("New Year's Eve","2026,<br>closed."),
}
if __name__=="__main__":
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=br.new_page(viewport={"width":1080,"height":1920})
        for k,(a,b) in COVERS.items():
            html=R.page("", 1080,1920,"0").replace('<div class=f id=f></div>', f'<div class=f id=f style="position:relative">{cover(a,b)}</div>')
            pg.set_content(html); pg.wait_for_timeout(40)
            ov=pg.evaluate("()=>{const h=document.querySelector('h1');return h.scrollWidth>h.clientWidth+1}")
            if ov: print("WIDE",k)
            pg.screenshot(path=f"{OUT}/{k}-cover.png")
        br.close()
    print("ok")
