# Story-arc Reels: Problem -> Old way -> HobbyIQ (app in motion) -> Result -> "Try it free for 7 days"
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, rv2, demo as DM
from playwright.sync_api import sync_playwright

# slug: (problem kicker, problem hook, old-way h1, old-way body, result h1, result body, closing line)
S = {
 'r01-comps-are-history': ("Pricing","Last sold is a<br>rear-view mirror.","One sale.<br>Wrong parallel.","So you guess, and leave money on the table.","Priced on<br>the whole picture.","Every sale, the sister parallels, and a straight answer.","The hard work, simplified."),
 'r02-no-comps-numbered': ("Market pulse","Your /5 hasn't<br>sold in months.","No comps.<br>No clue.","So it sits, or you sell it short.","A real number<br>for a rare card.","Read from the parallels that do sell. Labeled as an estimate.","Price the rare ones."),
 'r03-receipts': ("Receipts","\"Trust me,<br>it's worth it.\"","Buyers don't<br>trust it either.","So they lowball, and you argue.","Price it.<br>Show the receipts.","Last sale, range, count and the live competition.","Show your cards."),
 'r04-comp-mistakes': ("Education","3 comp mistakes<br>costing you money.","Wrong parallel.<br>Mixed grades.<br>One outlier.","Every one of them moves your number.","A clean comp,<br>every time.","Exact card, right grade, outliers out.","The hard work, simplified."),
 'r05-exact-card': ("Behind the engine","Wrong card.<br>Wrong price.","Close isn't<br>the same card.","A Refractor comped as a Gold is a costly mistake.","The exact card,<br>then the price.","Set, number, parallel, serial and grade first.","Right card. Right price."),
 'r06-thin-comp': ("Straight answers","Two sales<br>in 90 days?","Most tools still<br>give you a number.","Like it's gospel.","Told straight<br>when it's thin.","Widened to the family, labeled an estimate.","No fake confidence."),
 'r07-sunday-movers': ("Sunday pulse","What moved<br>this week?","Checking every<br>card by hand?","Nobody has time for that on a Sunday.","Your movers,<br>in one list.","Up, down, biggest swings first.","Know what moved."),
 'r08-consignment': ("Consignment","Selling cards<br>for friends?","Whose card sold?<br>Who's owed what?","The notes app can't keep up.","Everyone paid right.<br>Statements sent.","Every card tagged, every split worked out.","Sell for friends.<br>Keep it straight."),
 'r09-whatnot-show-load': ("Whatnot","Going live<br>tonight?","An hour of setup<br>before the show.","Typing products in one by one.","Show loaded<br>in one line.","Straight from your inventory, on your yes.","Go live. Skip the setup."),
 'r10-show-price-sheet': ("Card show","Table this<br>weekend?","Pricing 40 cards<br>the night before.","Stale comps and a sharpie.","Walk in<br>priced.","Fresh comps, your floor, a printed sheet.","Walk in priced."),
 'r11-shipping-day': ("Holiday rush","Twelve orders.<br>One night.","Label by label.<br>Tab by tab.","There goes your evening.","Every order<br>labeled.","Cheapest rates, tracking up, pick list ready.","Shipping day, done."),
 'r12-trade-math': ("Trade night","Is this trade<br>actually fair?","Guessing at<br>the table.","Somebody always walks away behind.","Trade with<br>receipts.","Both sides valued, cash to even it out.","Trade with receipts."),
 'r13-dead-money': ("Sunday pulse","Where is your<br>money stuck?","Cards sitting<br>since summer.","Money that could be buying your next card.","Dead money,<br>found.","What to drop, hold or bundle.","Free up your money."),
 'r14-delivery-watch': ("Holiday rush","\"Where's<br>my card?\"","Finding out when<br>the buyer asks.","Too late to look good.","Know before<br>they ask.","Stuck packages flagged, buyer notes drafted.","Know before they ask."),
 'r15-buy-list': ("Gift money","Gift money<br>is coming.","Refreshing eBay<br>at midnight.","And overpaying when you find it.","Buy at<br>your number.","Your targets, checked against live listings.","Buy at your number."),
 'r16-break-check': ("Breaks","Is that break<br>spot worth it?","Buying on<br>the hype.","And chasing it all night.","Rip with<br>your eyes open.","The spot priced against buying singles.","Rip with your eyes open."),
 'r17-insurance': ("Christmas Eve","What's it<br>all worth?","Nobody knows<br>until it's gone.","No list, no certs, no values.","Your collection,<br>on paper.","Dated list with certs, values and where it's kept.","Your collection, on paper."),
 'r18-christmas-pulls': ("Merry Christmas","Ripped packs<br>this morning?","A pile of cards<br>on the table.","And no idea what's worth keeping.","Every card,<br>booked.","From one photo. Then back to the family.","Merry Christmas."),
 'r19-auction-plan': ("After Christmas","Chasing an<br>auction?","Bidding at :59<br>on emotion.","Then wincing at the total.","One max bid.<br>No tilt.","Comped, capped and timed.","One max bid. No tilt."),
 'r20-profit-by-card': ("Your year","What actually<br>made money?","Sales look good.<br>Profit? No idea.","Fees and shipping eat it quietly.","Profit,<br>card by card.","Which plays and channels actually won.","Know what made money."),
 'r21-tax-pack': ("Year end","Your accountant<br>wants numbers.","A shoebox<br>of receipts.","And a weekend gone.","The year,<br>in one pack.","Sales, cost of cards, fees, expenses.","Hand it over. Done."),
 'r22-1099k': ("Year end","Will eBay's number<br>match yours?","Finding out<br>in February.","When it's too late to fix.","Matched before<br>January.","Gaps flagged while there's still time.","Match it before January."),
 'r23-exit-plans': ("2027 plan","Holding cards<br>with no exit?","Holding out<br>of habit.","Watching good prices come and go.","Every hold<br>gets an exit.","A trigger, a price and a date.","Hold on purpose."),
 'r24-year-closed': ("New Year's Eve","Close out<br>2026.","Books that<br>don't match.","Payouts here, sales there.","2026,<br>closed.","Every payout tied out, exceptions listed.","Start 2027 clean."),
}

def cta(line):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:52px;text-align:center">
<img src="{R.LOGO}" style="width:760px;height:auto">
{R.h1(line, 116)}
<div style="background:#86e04e;color:#030a1a;{R.BC};font-weight:700;font-size:76px;letter-spacing:2px;text-transform:uppercase;padding:30px 54px;border-radius:28px">First month free</div>
<p style="margin:0;{R.BC};font-weight:700;font-size:72px;color:#eaf2ff">hobby-iq.com</p>
<p style="margin:0;font-size:42px;color:#93a6c6">Link in bio</p></div>"""

def label(kicker, tag):
    return R.kicker(kicker, tag)

OUT = os.path.join(R.D, "out_v5"); os.makedirs(OUT, exist_ok=True)

def build(pg, slug):
    pk, hook, old_h, old_b, res_h, res_b, close = S[slug]
    d = os.path.join(R.D, "frames_v5", slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    clips = []
    # 1 PROBLEM: punch-in hook
    for i in range(9):
        s = 1.10 - 0.10 * (i / 8); p = os.path.join(d, f"h{i:02d}.png")
        pg.set_content(R.page(rv2.hook_html(hook, pk, round(s, 4)), 1080, 1920, "210px 88px 190px")); pg.wait_for_timeout(25); pg.screenshot(path=p)
    c = os.path.join(d, "c0a.mp4"); rv2.enc_seq(os.path.join(d, "h%02d.png"), c); clips.append(c)
    c = os.path.join(d, "c0b.mp4"); rv2.still(os.path.join(d, "h08.png"), 1.4, c); clips.append(c)
    # 2 OLD WAY
    p1 = os.path.join(d, "old0.png"); R.shoot(pg, label("The old way", "✕") + R.h1(old_h, 124) + R.footer(), 1080, 1920, "210px 88px 190px", p1)
    p2 = os.path.join(d, "old1.png"); R.shoot(pg, label("The old way", "✕") + R.h1(old_h, 124) + R.body(old_b, 50) + R.footer(), 1080, 1920, "210px 88px 190px", p2)
    c = os.path.join(d, "c1.mp4"); rv2.still(p1, 0.8, c, fade=True); clips.append(c)
    c = os.path.join(d, "c2.mp4"); rv2.still(p2, 1.6, c); clips.append(c)
    # 3 HOBBYIQ, in motion
    clips.append(DM.render_demo(pg, slug, d))
    # 4 RESULT
    p3 = os.path.join(d, "res.png"); R.shoot(pg, label("With HobbyIQ", "✓") + R.h1(res_h, 124) + R.body(res_b, 50) + R.footer(), 1080, 1920, "210px 88px 190px", p3)
    c = os.path.join(d, "c3.mp4"); rv2.still(p3, 1.8, c, fade=True); clips.append(c)
    # 5 OFFER
    p4 = os.path.join(d, "cta.png"); R.shoot(pg, cta(close), 1080, 1920, "210px 88px 190px", p4)
    c = os.path.join(d, "c4.mp4"); rv2.still(p4, 2.0, c, fade=True); clips.append(c)
    lst = os.path.join(d, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in clips))
    out = os.path.join(OUT, slug + ".mp4")
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], out)
    shutil.copy(os.path.join(d, "h08.png"), os.path.join(OUT, slug + "-cover.png"))
    return out

if __name__ == "__main__":
    only = sys.argv[1:] or list(S)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for slug in only: print(build(pg, slug))
        br.close()
