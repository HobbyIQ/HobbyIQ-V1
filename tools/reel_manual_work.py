# Reel "Stop the manual work" (12/11/26). Drew's message: stop doing the manual work, AI executes on your
# direction, hours of boring work saved for $4.99 a month.
# Order: pain in motion (chores land) -> chores struck off -> live chat demo -> offer. No logo or title card first.
# Run from tools/:  python3 reel_manual_work.py [outdir] [frames]
import os, sys, html, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, demo2 as DM, cover7 as CV, rv2
from says import SAYS
from playwright.sync_api import sync_playwright
BC = R.BC
SLUG = "stop-the-manual-work"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/manual"
ONLY_FRAMES = len(sys.argv) > 2
os.makedirs(OUT, exist_ok=True)

DM.C[SLUG] = ("Book last night's sales, buy the labels and answer my offers.", "Ready for your yes",
              [("Sales to book", "6 · $412.50"), ("Labels to buy", "6 · $14.22"), ("Offers to answer", "4 · by your rule")],
              "Nothing happens until you say yes.", "Yes, do it", "6 sales booked, 6 labels bought, 4 offers answered ✓")
SAYS[SLUG] = ("Your direction", "Stop doing the", "manual work")

CHORES = ["Typing sales into the spreadsheet", "Comping cards one at a time", "Buying labels one by one",
          "Answering every offer", "Matching payouts to fees"]
PAD = "170px 80px 220px"
T_A, T_B = 2.4, 2.0          # pain, then struck off

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def kick(left, right=""):
    return f'''<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:40px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">{left}</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:600;font-size:34px;letter-spacing:3px;color:#93a6c6;text-transform:uppercase">{right}</span></div>'''

def chores(t):
    """t = seconds from the start of the Reel. Rows land 0.15-1.1s; strike-through sweeps from T_A."""
    rows = ""
    for i, c in enumerate(CHORES):
        p = ease((t - (0.12 + 0.17 * i)) / 0.28)
        s = ease((t - (T_A + 0.15 + 0.2 * i)) / 0.3)          # 0..1 struck
        col = f"rgba(234,242,255,{1 - 0.55 * s:.3f})"
        tag = ('<span style="%s;font-weight:700;font-size:40px;letter-spacing:2px;color:#86e04e;opacity:%.3f;white-space:nowrap">DONE ✓</span>' % (BC, s)
               if s > 0 else f'<span style="{BC};font-weight:600;font-size:36px;letter-spacing:2px;color:#93a6c6;white-space:nowrap">BY HAND</span>')
        rows += f'''<div style="display:flex;justify-content:space-between;align-items:center;gap:24px;padding:30px 40px;background:#0d1d3d;
border:2px solid #1a2d52;border-radius:26px;opacity:{p:.3f};transform:translateY({(1 - p) * 70:.1f}px)">
<span style="position:relative;font-size:44px;font-weight:600;color:{col};white-space:nowrap">{html.escape(c)}
<span style="position:absolute;left:0;top:54%;height:5px;border-radius:3px;background:#86e04e;width:{s * 100:.1f}%"></span></span>{tag}</div>'''
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:22px">{rows}</div>'

def frame_ab(t):
    if t < T_A:
        z = 1.06 - 0.06 * ease(t / 0.3)                       # small punch-in on the hook
        head = kick("Sunday night") + f'''<h1 style="margin:0;{BC};font-weight:700;font-size:150px;line-height:.93;color:#eaf2ff;text-transform:uppercase;
transform:scale({z:.4f});transform-origin:0 50%">Still doing the <span style="color:#86e04e">manual work?</span></h1>'''
        tail = '<p style="margin:0;font-size:44px;color:#93a6c6;font-weight:500;text-align:center;opacity:%.3f">Every sale. Every card. Every week.</p>' % ease((t - 1.2) / 0.3)
    else:
        p = ease((t - T_A) / 0.25)
        head = kick("HobbyIQ") + f'''<h1 style="margin:0;{BC};font-weight:700;font-size:150px;line-height:.93;color:#eaf2ff;text-transform:uppercase;
opacity:{p:.3f};transform:translateY({(1 - p) * 40:.1f}px)">You give the direction. <span style="color:#86e04e">AI does the work.</span></h1>'''
        tail = '<p style="margin:0;font-size:44px;color:#93a6c6;font-weight:500;text-align:center;opacity:%.3f">HobbyIQ works inside your AI.</p>' % ease((t - T_A - 0.9) / 0.3)
    return head + chores(t) + tail

def cta():
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:46px;text-align:center">
<img src="{R.LOGO}" style="width:640px;height:auto">
<h1 style="margin:0;{BC};font-weight:700;font-size:104px;line-height:.97;text-transform:uppercase;color:#eaf2ff;white-space:nowrap">Hours of boring work.<br><span style="color:#86e04e">$4.99 a month.</span></h1>
<p style="margin:0;font-size:52px;color:#eaf2ff;font-weight:600">That's a no-brainer.</p>
<div style="background:#86e04e;color:#030a1a;{BC};font-weight:700;font-size:76px;letter-spacing:2px;text-transform:uppercase;padding:30px 54px;border-radius:28px">First month free</div>
<p style="margin:0;{BC};font-weight:700;font-size:72px;color:#eaf2ff">hobby-iq.com · link in bio</p></div>'''

def overflow(pg, what):
    if pg.evaluate("()=>{const f=document.getElementById('f');return f.scrollHeight>f.clientHeight+1||f.scrollWidth>f.clientWidth+1}"):
        raise SystemExit("OVERFLOW " + what)

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    if ONLY_FRAMES:
        for t in (0.0, 1.0, 2.3, 3.2, 4.3):
            pg.set_content(R.page(frame_ab(t), 1080, 1920, PAD)); pg.wait_for_timeout(40); overflow(pg, f"ab {t}")
            pg.screenshot(path=f"{OUT}/look_ab_{t}.jpg", type="jpeg", quality=92)
        pg.set_content(R.page(DM.reel_frame(DM.chat(SLUG, tap=2, done=True), 0, ("Just say it", "One message. Three jobs done.")), 1080, 1920, "150px 80px 130px"))
        pg.wait_for_timeout(40); DM.check(pg, "demo"); pg.screenshot(path=f"{OUT}/look_demo.jpg", type="jpeg", quality=92)
        R.shoot(pg, cta(), 1080, 1920, "210px 88px 190px", f"{OUT}/look_cta.png")
        CV.reel_cover(pg, SLUG, SLUG, f"{OUT}/look_cover.png")
        br.close(); sys.exit(0)
    d = os.path.join(OUT, "fr"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    n_ab = int(30 * (T_A + T_B))
    for n in range(n_ab):
        pg.set_content(R.page(frame_ab(n / 30), 1080, 1920, PAD)); pg.wait_for_timeout(15); overflow(pg, f"ab frame {n}")
        pg.screenshot(path=f"{d}/{n:04d}.jpg", type="jpeg", quality=92)
    c0 = os.path.join(OUT, "c0.mp4")
    R.enc(["ffmpeg", "-y", "-framerate", "30", "-i", f"{d}/%04d.jpg", "-vf", "format=yuv420p"] + R.V, c0)
    c1 = DM.render_demo(pg, SLUG, OUT, head=("Just say it", "One message. Three jobs done."))
    pc = os.path.join(OUT, "cta.png"); R.shoot(pg, cta(), 1080, 1920, "210px 88px 190px", pc)
    c2 = os.path.join(OUT, "c2.mp4"); rv2.still(pc, 3.0, c2, fade=True)
    cov = os.path.join(OUT, "cover.png"); CV.reel_cover(pg, SLUG, SLUG, cov)
    br.close()

lst = os.path.join(OUT, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in (c0, c1, c2)))
final = os.path.join(OUT, SLUG + ".mp4")
R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
       "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], final)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", cov, "-q:v", "2", os.path.join(OUT, SLUG + "-cover.jpg")], check=True)
print(final)
