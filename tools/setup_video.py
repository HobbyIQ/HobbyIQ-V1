# Walkthrough video of HobbyIQ setup, using the real step names and wording from connector/sellers_app.py.
import os, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, rv2, demo2 as DM
from playwright.sync_api import sync_playwright
BC = R.BC; OUT = os.path.join(R.D, "setupvid"); E = html.escape

STEPS = ["Connect eBay", "Connect Shippo (labels)", "Sign in to Card Ladder", "Sign in to PSA", "Connect Whatnot", "Start your books"]

def top(kicker, title):
    return (f'<div style="display:flex;align-items:center;gap:16px"><img src="{R.LOGO}" style="height:60px">'
            f'<span style="flex:1;height:3px;background:#1a2d52"></span><span style="{BC};font-weight:700;font-size:38px;letter-spacing:5px;color:#86e04e;text-transform:uppercase">{E(kicker)}</span></div>'
            f'<h1 style="margin:22px 0 30px;{BC};font-weight:800;font-size:104px;line-height:.95;text-transform:uppercase;color:#eaf2ff">{title}</h1>')

def checklist(done, now, skipped=()):
    rows = ""
    for i, s in enumerate(STEPS):
        if i in skipped: mark, col, st = "–", "#93a6c6", "skipped"
        elif i < done: mark, col, st = "✓", "#86e04e", "done"
        elif i == now: mark, col, st = "●", "#3b8bf2", "now"
        else: mark, col, st = "○", "#4f6489", "to do"
        rows += (f'<div style="display:flex;align-items:center;gap:18px;padding:12px 0;border-top:2px solid #1a2d52">'
                 f'<span style="width:44px;text-align:center;font-size:36px;font-weight:800;color:{col}">{mark}</span>'
                 f'<span style="flex:1;font-size:33px;color:{"#eaf2ff" if st!="to do" else "#93a6c6"};font-weight:{600 if st=="now" else 500}">{i+1}. {E(s)}</span>'
                 f'<span style="font-size:26px;color:{col}">{st}</span></div>')
    return (f'<div style="align-self:stretch;background:#0d1d3d;border:2px solid #1a2d52;border-radius:30px;padding:20px 28px">'
            f'<span style="{BC};font-weight:700;font-size:44px;color:#86e04e;text-transform:uppercase">Your setup</span>{rows}</div>')

def bubble(t): return f'<div style="align-self:flex-end;background:#3b8bf2;color:#030a1a;font-size:36px;font-weight:600;padding:20px 30px;border-radius:30px 30px 8px 30px">{E(t)}</div>'
def say(t): return f'<div style="align-self:stretch;font-size:31px;line-height:1.35;color:#eaf2ff">{t}</div>'
def btns(*b):
    return '<div style="display:flex;gap:14px;flex-wrap:wrap">' + "".join(
        f'<span style="background:{"#86e04e" if i==0 else "#1a2d52"};color:{"#030a1a" if i==0 else "#eaf2ff"};font-weight:700;font-size:30px;padding:16px 28px;border-radius:36px">{E(x)}</span>' for i, x in enumerate(b)) + '</div>'
def done(t): return f'<div style="align-self:stretch;background:#86e04e;color:#030a1a;font-size:31px;font-weight:700;line-height:1.3;padding:20px 26px;border-radius:26px">{t}</div>'

def phone_scene(kicker, title, inner):
    return (top(kicker, title) + f'<div style="flex:1;display:flex;justify-content:center;align-items:flex-start;min-height:0"><div style="zoom:.86">{DM.phone(inner, 960, None)}</div></div>'
            + f'<p style="margin:16px 0 0;text-align:center;font-size:28px;color:#93a6c6">Example · works the same in Claude and ChatGPT</p>')

def card(lines):
    return f'<div style="background:#f4f6fb;border-radius:36px;padding:44px 48px;color:#0b1730;font-size:36px;line-height:1.4;box-shadow:0 30px 90px rgba(0,0,0,.5)">{lines}</div>'

def plain_scene(kicker, title, body):
    return top(kicker, title) + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px">{body}</div>'

def scenes():
    S = []
    S.append(("title", 2.4, f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:44px;text-align:center">
<img src="{R.LOGO}" style="width:700px"><h1 style="margin:0;{BC};font-weight:800;font-size:140px;line-height:.92;text-transform:uppercase;color:#eaf2ff">How setup<br><span style="color:#86e04e">works</span></h1>
<p style="margin:0;font-size:46px;color:#93a6c6">In Claude or ChatGPT. Six short steps,<br>about 10 minutes, on a computer.</p></div>"""))
    S.append(("sub", 2.6, plain_scene("Before setup", "Sign up at<br><span style='color:#86e04e'>hobby-iq.com</span>",
        card("<b style='font-size:30px;color:#5a6a88'>EMAIL FROM HOBBYIQ</b><br><b style='font-size:44px'>You're in: set up HobbyIQ in Claude or ChatGPT</b><br><br>"
             "Your sign-in code: <b style='font-size:56px;letter-spacing:6px'>482913</b><br><span style='font-size:30px;color:#5a6a88'>Good for 24 hours. First month free.</span>"))))
    def mini(t, steps):
        return ("<div style='flex:1;background:#f4f6fb;border-radius:30px;padding:30px 30px;color:#0b1730;font-size:28px;line-height:1.35'>"
                f"<b style='font-size:44px'>{t}</b><ol style='margin:14px 0 0;padding-left:34px'>" + "".join(f"<li style='margin-bottom:10px'>{x}</li>" for x in steps) + "</ol></div>")
    S.append(("add", 4.2, plain_scene("Before setup", "Add HobbyIQ to<br><span style='color:#86e04e'>Claude or ChatGPT</span>",
        "<div style='display:flex;gap:24px;align-items:stretch'>"
        + mini("In Claude", ["Plugins › Add › <b>Add custom connector</b>", "Name it HobbyIQ", "Paste the address", "Click Add"])
        + mini("In ChatGPT", ["Plugins › + › <b>Add custom MCP server</b>", "Name it HobbyIQ, paste the address", "Authentication: OAuth", "Create, then install the plugin"])
        + "</div><div style='background:#0d1d3d;border:2px solid #1a2d52;border-radius:24px;padding:22px;text-align:center;font-size:36px;color:#eaf2ff'>Address: <b style='color:#86e04e'>https://connect.hobby-iq.com/mcp</b></div>"
        + "<p style='margin:0;font-size:30px;color:#93a6c6;text-align:center'>Same account and same books in both. Full steps: hobby-iq.com/start · hobby-iq.com/chatgpt</p>")))
    S.append(("signin", 2.6, plain_scene("Before setup", "Sign in<br><span style='color:#86e04e'>with your code</span>",
        card("<b style='font-size:44px'>Sign in to HobbyIQ</b><br><br>Email<br><div style='border:3px solid #c9d2e3;border-radius:16px;padding:14px 20px;margin:8px 0 22px'>you@email.com</div>"
             "Code<br><div style='border:3px solid #c9d2e3;border-radius:16px;padding:14px 20px;margin:8px 0 26px;letter-spacing:8px'>482913</div>"
             "<span style='background:#0b1730;color:#fff;padding:14px 34px;border-radius:30px;font-weight:700'>Sign in</span>"))))
    S.append(("s0", 3.4, phone_scene("Setup", "Say:<br><span style='color:#86e04e'>set me up</span>",
        say("<span style='color:#93a6c6'>In ChatGPT, first type @ and pick HobbyIQ and Shippo.</span>") + bubble("set me up") + checklist(0, 0) + say("Welcome to HobbyIQ. Setup is six short steps, about 10 minutes. First: connect your eBay store. You sign in on eBay's own page and approve.") + btns("Open eBay sign-in"))))
    S.append(("s1", 2.8, phone_scene("Step 1 of 6", "Connect<br><span style='color:#86e04e'>eBay</span>",
        checklist(1, 1) + done("eBay connected ✓ store: your store name") + say("Next: Shippo, which HobbyIQ uses for shipping labels. Nothing is bought during setup; this only checks your account answers."))))
    S.append(("s2", 2.8, phone_scene("Step 2 of 6", "Connect<br><span style='color:#86e04e'>Shippo</span>",
        checklist(2, 2) + done("Shippo works ✓ live rate: USPS Ground Advantage $5.40") + say("Next: Card Ladder, where your sold prices come from. You sign in to your own account once. You type your own password; I never see it."))))
    S.append(("s3", 3.0, phone_scene("Step 3 of 6", "Card Ladder<br><span style='color:#86e04e'>in the browser</span>",
        checklist(3, 3) + done("Card Ladder signed in ✓ saw your collection page") + say("Next: PSA. You sign in once, so I can fill in submissions and track your orders and grades."))))
    S.append(("s4", 3.0, phone_scene("Step 4 of 6", "PSA<br><span style='color:#86e04e'>in the browser</span>",
        checklist(4, 4) + done("PSA signed in ✓ My Orders page, 2 open orders") + say("Next: Whatnot, so your show sales land in your books. You sign in on Whatnot's own page.") + btns("Yes, connect it", "I don't need it"))))
    S.append(("s5", 2.8, phone_scene("Step 5 of 6", "Connect<br><span style='color:#86e04e'>Whatnot</span>",
        checklist(5, 5) + done("Whatnot connected ✓ 50 orders found") + say("Last step: your books. I'll start them from your live eBay listings."))))
    S.append(("s6", 2.8, phone_scene("Step 6 of 6", "Start<br><span style='color:#86e04e'>your books</span>",
        checklist(6, -1) + done("Books started ✓ 184 listings came in. Add what you paid any time.") + say("Setup is finished. Ask: what do I need to do today?"))))
    S.append(("today", 3.2, phone_scene("Done", "Your first<br><span style='color:#86e04e'>daily list</span>",
        bubble("What do I need to do today?") + DM.chat("d03-morning", done=False)[len(DM.chat("d03-morning", typed=0, n=0)):] if False else
        bubble("What do I need to do today?") + DM.chat("d03-morning").split("</div>", 1)[1])))
    S.append(("end", 2.4, f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:46px;text-align:center">
<img src="{R.LOGO}" style="width:700px"><h1 style="margin:0;{BC};font-weight:800;font-size:112px;line-height:.95;text-transform:uppercase;color:#eaf2ff">The hard work,<br><span style="color:#86e04e">simplified.</span></h1>
<div style="background:#86e04e;color:#030a1a;{BC};font-weight:700;font-size:76px;text-transform:uppercase;padding:28px 52px;border-radius:28px">First month free</div>
<p style="margin:0;{BC};font-weight:700;font-size:68px;color:#eaf2ff">hobby-iq.com</p></div>"""))
    return S

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    clips = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for name, dur, inner in scenes():
            png = os.path.join(OUT, name + ".png")
            pg.set_content(R.page(inner, 1080, 1920, "150px 70px 120px")); pg.wait_for_timeout(40)
            h = pg.evaluate("()=>document.documentElement.scrollHeight")
            if h > 1922: raise SystemExit(f"overflow {name} {h}")
            pg.screenshot(path=png)
            c = os.path.join(OUT, name + ".mp4"); rv2.still(png, dur, c, fade=True); clips.append(c)
        br.close()
    lst = os.path.join(OUT, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in clips))
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], os.path.join(OUT, "hobbyiq-setup.mp4"))
    print("ok")
