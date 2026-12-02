# "App in motion" end clip: phone with a HobbyIQ chat, typed question, reading dots, answer rows filling in.
import os, sys, html, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
BC = R.BC

DEMOS = {
 'r01-comps-are-history': ("Comp my Bowman Chrome Gold /50 auto, PSA 10.", "Gold /50 Auto · PSA 10", [("Last sale","$410 · 9 days ago"),("Recent range","$360–$455"),("Sales in 90 days","6"),("Refractor /499","↓ 8% from high")], "Read from your Card Ladder.", "List at $425?"),
 'r02-no-comps-numbered': ("What's my Red /5 worth? No sales since June.", "Red /5 · PSA 9 · from its family", [("Orange /25","↓ 12% from high"),("Gold /50","↓ 10% from high"),("Green /99","↓ 15% from high"),("Estimate today","$2,100–$2,900")], "An estimate, not a sale. Never a prediction.", "Send me the PDF"),
 'r03-receipts': ("Comp it and give me the receipts.", "Receipts", [("Last sale","$185 · Nov 22"),("Recent range","$160–$210"),("Built on","11 sales"),("Live listings","4 · lowest $199")], None, "Copy for buyer"),
 'r04-comp-mistakes': ("Comp this Refractor, PSA 10.", "Locked: Refractor · PSA 10", [("Gold sales excluded","3"),("PSA 9 sales excluded","5"),("Outlier dropped","$1,050"),("Clean comp","$240–$275")], "8 sales left after cleanup.", None),
 'r05-exact-card': ("Here's my scan.", "Card identified", [("Set","2024 Bowman Chrome"),("Number","CPA-JW"),("Parallel","Gold Refractor /50"),("Grade","PSA 10")], None, "Comp it"),
 'r06-thin-comp': ("Comp my Orange /25 auto.", "Thin comp ⚠", [("Sales in 90 days","2"),("Widened to /50 and /99","21 sales"),("Estimate","$520–$640")], "Labeled as an estimate.", None),
 'r07-sunday-movers': ("What moved in my cards this week?", "This week", [("Gold /50 auto","↑ 18%"),("Base auto PSA 10","↑ 9%"),("Refractor /499","↓ 11%"),("Sapphire PSA 9","↓ 7%")], None, None),
 'r08-consignment': ("What do I owe my consigners from last night's show?", "Owed from last night", [("You owe Mike · 4 cards","$212.40"),("You owe Jordan · 2 cards","$96.00"),("You owe Chris · 1 card","$41.75"),("You keep","$150.15")], "After Whatnot fees and your split.", "Send statements"),
 'r09-whatnot-show-load': ("Load tonight's show with these 12 cards.", "Whatnot show · 8:00 PM", [("Products built","12"),("Consigned, tagged","3"),("Starting bids","by your rule")], "Nothing goes live until you say yes.", "Yes, load it"),
 'r10-show-price-sheet': ("Price my table for Saturday.", "Show sheet · 42 cards", [("Comps refreshed","42"),("Table price","set ✓"),("Least you'll take","set ✓"),("Printable sheet","ready")], None, "Print"),
 'r11-shipping-day': ("It's shipping day.", "12 orders to ship", [("Cheapest rates","found"),("Labels total","$58.20"),("Tracking to eBay","after your yes"),("Pick list","ready")], None, "Yes, buy labels"),
 'r12-trade-math': ("They want my Gold /50 for these two.", "Trade math", [("Your side","$410"),("Their side","$352"),("You're ahead by","$58"),("To even it","they add $58")], "From sold prices.", None),
 'r13-dead-money': ("Where's my dead money?", "Sitting 90+ days", [("Cards","14"),("Paid","$1,860"),("Would sell now","$1,420"),("Plan","drop 6 · hold 5 · bundle 3")], None, "Show the list"),
 'r14-delivery-watch': ("Anything stuck?", "In transit · 9", [("On time","7"),("Late","1"),("No scan in 3 days","1"),("Buyer notes drafted","2")], None, "Review notes"),
 'r15-buy-list': ("Check my buy list.", "Buy list · 6 targets", [("Under your number","2"),("Gold /50 auto","$365 · max $390"),("Sapphire PSA 10","$142 · max $150"),("Above your max","4")], None, "Open listings"),
 'r16-break-check': ("Is a $120 spot in this break worth it?", "Break check", [("Likely return","$85–$110"),("Singles you want","~$95"),("Verdict","pass, buy singles")], None, None),
 'r17-insurance': ("Build my insurance list.", "Insurance list · Dec 24", [("Cards listed","38"),("Cert numbers","✓"),("Total value","$14,250"),("Where kept","✓")], None, "Download PDF"),
 'r18-christmas-pulls': ("Here's what we pulled.", "From your photo · 9 cards", [("Hits","2"),("Valued at","$64 · $38"),("Base","7"),("Added to collection","✓")], None, None),
 'r19-auction-plan': ("Plan my auctions this week.", "Auction plan · 3", [("Gold /50 auto","max $380 · Thu 9:41 PM"),("Sapphire PSA 10","max $145 · Fri 8:12 PM"),("Orange /25","skip · comp too thin")], None, None),
 'r20-profit-by-card': ("What made money in 2026?", "2026 · profit by card", [("Top card","+$312"),("Best channel","eBay"),("Best play","raw → PSA 10"),("Worst","break spots −$140")], None, None),
 'r21-tax-pack': ("Build my tax pack for 2026.", "Tax pack · 2026", [("Sales","✓"),("Cost of cards sold","✓"),("Fees","✓"),("Expenses","✓")], None, "Download for accountant"),
 'r22-1099k': ("Does eBay's number match my books?", "Platforms vs your books", [("eBay","matches ✓"),("PayPal","off by $86"),("Sales not booked","2")], None, "Fix them"),
 'r23-exit-plans': ("Set exits on my holds.", "Exit plans · 11 holds", [("Sell trigger","set ✓"),("Exit price","set ✓"),("Exit date","set ✓"),("Checked","weekly")], None, None),
 'r24-year-closed': ("Close the year.", "2026 · closed", [("Payouts matched","✓"),("Profit","✓"),("Inventory","✓"),("Exceptions","3")], None, "Show exceptions"),
}

def phone(say_txt, typed, dots, title, rows, nrows, note, btn, btn_on, slide):
    rows_html = "".join(
        f'<div style="display:flex;justify-content:space-between;gap:20px;padding:22px 0;border-top:2px solid #1a2d52;opacity:{1 if i < nrows else 0}">'
        f'<span style="font-size:36px;color:#93a6c6;font-weight:500">{html.escape(k)}</span>'
        f'<span style="font-size:36px;color:#eaf2ff;font-weight:700;text-align:right">{html.escape(v)}</span></div>'
        for i, (k, v) in enumerate(rows))
    shown = nrows > 0
    answer = ""
    if dots and not shown:
        answer = '<div style="align-self:flex-start;background:#0d1d3d;border-radius:30px;padding:24px 34px;font-size:34px;color:#93a6c6;letter-spacing:6px">● ● ●</div><p style="margin:0;font-size:26px;color:#93a6c6">HobbyIQ is working…</p>'
    if shown:
        nt = f'<p style="margin:12px 0 0;font-size:30px;color:#93a6c6">{html.escape(note)}</p>' if (note and nrows >= len(rows)) else ""
        bt = ""
        if btn and btn_on:
            bt = f'<div style="margin-top:22px;align-self:flex-start;background:#86e04e;color:#030a1a;font-weight:700;font-size:34px;padding:20px 36px;border-radius:40px">{html.escape(btn)}</div>'
        answer = (f'<div style="align-self:stretch;background:#0d1d3d;border:2px solid #1a2d52;border-radius:34px;padding:30px 32px;display:flex;flex-direction:column">'
                  f'<span style="{BC};font-weight:700;font-size:54px;color:#eaf2ff;text-transform:uppercase;padding-bottom:12px">{html.escape(title)}</span>{rows_html}{nt}{bt}</div>')
    bubble = ""
    if typed:
        t = html.escape(say_txt[:typed]) + ('<span style="opacity:.6">|</span>' if typed < len(say_txt) else "")
        bubble = f'<div style="align-self:flex-end;max-width:640px;background:#3b8bf2;color:#030a1a;font-size:38px;font-weight:600;line-height:1.25;padding:24px 32px;border-radius:34px 34px 8px 34px">{t}</div>'
    return f"""<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:40px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">See it work</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:600;font-size:34px;letter-spacing:3px;color:#93a6c6;text-transform:uppercase">Example</span></div>
<div style="flex:1;display:flex;justify-content:center;transform:translateY({slide}px)">
<div style="width:860px;height:1200px;box-sizing:border-box;background:#06102a;border:4px solid #1f3566;border-radius:72px;padding:34px 34px;display:flex;flex-direction:column;gap:26px;box-shadow:0 30px 90px rgba(59,139,242,.25)">
<div style="display:flex;align-items:center;justify-content:space-between;padding-bottom:18px;border-bottom:2px solid #1a2d52">
<img src="{R.LOGO}" style="width:230px;height:auto"><span style="font-size:24px;color:#86e04e;font-weight:600">● connected</span></div>
<div style="flex:1;display:flex;flex-direction:column;gap:26px">{bubble}{answer}</div>
<div style="background:#0d1d3d;border-radius:40px;padding:20px 30px;font-size:26px;color:#4f6489">Ask HobbyIQ…</div>
</div></div>
<p style="margin:0;text-align:center;{BC};font-weight:700;font-size:52px;color:#86e04e">hobby-iq.com · First month free</p>"""

def render_demo(pg, slug, outdir):
    say, title, rows, note, btn = DEMOS[slug]
    d = os.path.join(outdir, "demo_" + slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    states = []
    for s in (120, 60, 20, 0): states.append(dict(typed=0, dots=False, n=0, b=False, slide=s))
    steps = 10
    for i in range(1, steps + 1): states.append(dict(typed=round(len(say) * i / steps), dots=False, n=0, b=False, slide=0))
    states += [dict(typed=len(say), dots=False, n=0, b=False, slide=0)] * 3
    states += [dict(typed=len(say), dots=True, n=0, b=False, slide=0)] * 9
    for k in range(1, len(rows) + 1): states += [dict(typed=len(say), dots=False, n=k, b=False, slide=0)] * 4
    states += [dict(typed=len(say), dots=False, n=len(rows), b=True, slide=0)] * 22
    cache = {}
    for i, s in enumerate(states):
        key = tuple(sorted(s.items()))
        p = os.path.join(d, f"{i:04d}.png")
        if key in cache: shutil.copy(cache[key], p); continue
        inner = phone(say, s["typed"], s["dots"], title, rows, s["n"], note, btn, s["b"], s["slide"])
        pg.set_content(R.page(inner, 1080, 1920, "170px 88px 150px")); pg.wait_for_timeout(25); pg.screenshot(path=p)
        cache[key] = p
    out = os.path.join(d, "demo.mp4")
    R.enc(["ffmpeg", "-y", "-framerate", "15", "-i", os.path.join(d, "%04d.png"), "-vf", "fps=30,format=yuv420p"] + R.V, out)
    return out
