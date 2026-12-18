# Real-card Reels (12/18/26). Built from the 30-day Metricool read: 80-94% of viewers left in the first 2s of the
# feature-pitch Reels; the ones that held were money and opinion hooks on a real card.
# Order: the answer on a real card in frame one (no logo, no title card) -> the sold prices that prove it -> Comment COMP.
# Comps are real Card Hedge sales for Konnor Griffin 2024 Bowman Draft Chrome autos (read 12/18/26).
# Run from tools/:  python3 reel_real_card.py <slug|all> [outdir] [--look]
import os, sys, html, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, rv2
from playwright.sync_api import sync_playwright
BC = R.BC
GREEN, RED, TXT, MUTED, LINE, PANEL = "#86e04e", "#ff6b5e", "#eaf2ff", "#93a6c6", "#1a2d52", "#0d1d3d"
CARD = "Konnor Griffin · 2024 Bowman Draft Chrome Auto"

REELS = {
 "griffin-trade": dict(
   kick="Trade at the table", tag="Example offer",
   hook="2 Griffin autos for my <span style='color:%s'>Blue /150?</span>" % GREEN,
   verdict="You're $480 behind", vcol=RED,
   blocks=[("You give", "Blue Refractor /150", "$1,400", [("Dec 5", "$1,400"), ("Nov 13", "$2,100")]),
           ("You get", "2 × base auto", "$920", [("Dec 15", "$425"), ("Dec 13", "$500"), ("Dec 7", "$450"), ("Nov 24", "$500")])],
   result="To even it, he adds <span style='color:%s'>$480 cash.</span>" % GREEN),
 "griffin-buy": dict(
   kick="Spending gift money?", tag="Example listing",
   hook="$575 for a Griffin <span style='color:%s'>1st auto?</span>" % GREEN,
   verdict="$120 over", vcol=RED,
   blocks=[("Last 4 sold", "Base auto · raw", "≈ $460", [("Dec 15", "$425"), ("Dec 13", "$500"), ("Dec 7", "$450"), ("Nov 24", "$500")]),
           ("This copy", "$575 + $5 ship", "$580", [("Of value", "126%")])],
   result="Offer under <span style='color:%s'>$460</span> or keep scrolling." % GREEN),
 "griffin-orange": dict(
   kick="Pricing off an old sale?", tag="Real sales",
   hook="Griffin Orange /25 sold for <span style='color:%s'>$5,900</span>" % GREEN,
   verdict="Last sale: $3,550", vcol=RED,
   blocks=[("Orange Wave /25", "every sale, raw", "−40%", [("May 12", "$5,900"), ("May 30", "$4,750"), ("Jul 30", "$3,550")])],
   result="Last sold is a rear-view mirror. <span style='color:%s'>Read the trend.</span>" % GREEN),
 "griffin-outlier": dict(
   kick="Before you spend it", tag="Real sales",
   hook="One Griffin Refractor sold for <span style='color:%s'>$3,000</span>" % GREEN,
   verdict="Real value ≈ $1,150", vcol=RED,
   blocks=[("Refractor /499", "raw · 2026 sales", "≈ $1,150", [("Jun 23", "$1,150"), ("May 18", "$1,175"), ("Apr 9", "$1,330"), ("Mar 28", "$1,035"),
            ("Mar 18", "$1,225"), ("Mar 9", "$885"), ("Feb 26", "$3,000 ✗"), ("+5 more, Jan–Mar", "$1,050–$1,320")])],
   result="One sale isn't a price. <span style='color:%s'>Eleven are.</span>" % GREEN),
}

T_HOOK, T_PROOF, T_CTA = 2.5, 5.2, 3.0
FPS = 30
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def kick(left, right):
    return f'''<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:42px;letter-spacing:6px;color:{GREEN};text-transform:uppercase;white-space:nowrap">{left}</span>
<span style="flex:1;height:3px;background:{LINE}"></span>
<span style="{BC};font-weight:600;font-size:32px;letter-spacing:3px;color:{MUTED};text-transform:uppercase;white-space:nowrap">{right}</span></div>'''

def slab(t0, t):
    p = ease((t - t0) / 0.3)
    return f'''<div style="display:flex;align-items:center;gap:26px;background:{PANEL};border:3px solid #2a4a86;border-radius:26px;padding:22px 30px;
opacity:{p:.3f};transform:translateY({(1 - p) * 30:.1f}px)">
<div style="flex:0 0 84px;height:116px;border-radius:10px;background:linear-gradient(160deg,#3b8bf2,#0b2a63 60%,#86e04e);box-shadow:0 0 0 4px #eaf2ff inset"></div>
<div style="display:flex;flex-direction:column;gap:6px"><span style="{BC};font-weight:700;font-size:44px;color:{TXT};text-transform:uppercase;line-height:1">Konnor Griffin</span>
<span style="font-size:30px;color:{MUTED};font-weight:500">2024 Bowman Draft Chrome Auto · 1st Bowman</span></div></div>'''

def hook_frame(r, t):
    z = 1.07 - 0.07 * ease(t / 0.35)
    vp = ease((t - 0.55) / 0.22)
    vs = 1.35 - 0.35 * vp
    return (kick(r["kick"], r["tag"]) +
            f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:56px;overflow:hidden;min-height:0;padding:20px 10px">
<h1 style="margin:0;{BC};font-weight:700;font-size:142px;line-height:.93;color:{TXT};text-transform:uppercase;transform:scale({z:.4f});transform-origin:0 50%">{r["hook"]}</h1>
<div style="align-self:flex-start;opacity:{vp:.3f};transform:scale({vs:.4f}) rotate(-2deg);transform-origin:0 50%;border:7px solid {r["vcol"]};border-radius:22px;padding:18px 34px">
<span style="{BC};font-weight:700;font-size:96px;line-height:1;color:{r["vcol"]};text-transform:uppercase;white-space:nowrap">{r["verdict"]}</span></div></div>''' +
            slab(0.0, 99))

def block(b, t0, t):
    who, what, val, rows = b
    p = ease((t - t0) / 0.28)
    rh = ""
    for i, (k, v) in enumerate(rows):
        q = ease((t - t0 - 0.25 - 0.16 * i) / 0.22)
        bad = v.endswith("✗")
        rh += (f'<div style="display:flex;justify-content:space-between;padding:12px 0;border-top:2px solid {LINE};opacity:{q:.3f}">'
               f'<span style="font-size:36px;color:{MUTED};font-weight:500">{html.escape(k)}</span>'
               f'<span style="font-size:38px;font-weight:700;color:{RED if bad else TXT};{"text-decoration:line-through;" if bad else ""}">{html.escape(v)}</span></div>')
    return f'''<div style="background:{PANEL};border:2px solid {LINE};border-radius:30px;padding:24px 34px;opacity:{p:.3f};transform:translateY({(1 - p) * 50:.1f}px)">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding-bottom:10px">
<div style="display:flex;flex-direction:column"><span style="{BC};font-weight:700;font-size:36px;letter-spacing:4px;color:{GREEN};text-transform:uppercase">{html.escape(who)}</span>
<span style="font-size:38px;color:{TXT};font-weight:600">{html.escape(what)}</span></div>
<span style="{BC};font-weight:700;font-size:84px;color:{TXT};white-space:nowrap">{html.escape(val)}</span></div>{rh}</div>'''

def proof_frame(r, t):
    blocks, t0 = "", 0.15
    for b in r["blocks"]:
        blocks += block(b, t0, t); t0 += 0.45 + 0.16 * len(b[3])
    rp = ease((t - t0 - 0.1) / 0.3)
    return (kick("Sold prices", "Card Hedge") + slab(-1, 99) +
            f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px">{blocks}</div>' +
            f'''<p style="margin:0;{BC};font-weight:700;font-size:72px;line-height:1;color:{TXT};text-transform:uppercase;opacity:{rp:.3f}">{r["result"]}</p>''')

def cta():
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:44px;text-align:center">
<span style="{BC};font-weight:700;font-size:46px;letter-spacing:6px;color:{MUTED};text-transform:uppercase">Want yours priced?</span>
<h1 style="margin:0;{BC};font-weight:700;font-size:190px;line-height:.9;color:{TXT};text-transform:uppercase">Comment<br><span style="color:{GREEN}">“COMP”</span></h1>
<p style="margin:0;font-size:52px;color:{TXT};font-weight:600;line-height:1.25">Tell us the card.<br>We'll price one for you, free.</p>
<img src="{R.LOGO}" style="width:560px;height:auto;margin-top:20px">
<div style="display:flex;gap:26px;align-items:center"><span style="background:{GREEN};color:#030a1a;{BC};font-weight:700;font-size:56px;text-transform:uppercase;padding:18px 36px;border-radius:22px">First month free</span>
<span style="{BC};font-weight:700;font-size:56px;color:{TXT}">hobby-iq.com</span></div></div>'''

PAD = "170px 80px 230px"

def overflow(pg, what):
    if pg.evaluate("()=>{const f=document.getElementById('f');return f.scrollHeight>f.clientHeight+1||f.scrollWidth>f.clientWidth+1}"):
        raise SystemExit("OVERFLOW " + what)

def shoot(pg, inner, path, what):
    pg.set_content(R.page(inner, 1080, 1920, PAD)); pg.wait_for_timeout(12); overflow(pg, what)
    pg.screenshot(path=path, type="jpeg", quality=92)

def build(pg, slug, out, look=False):
    r = REELS[slug]
    if look:
        for t in (0.0, 0.6, 2.4): shoot(pg, hook_frame(r, t), f"{out}/{slug}_hook_{t}.jpg", f"{slug} hook {t}")
        for t in (0.6, 5.1): shoot(pg, proof_frame(r, t), f"{out}/{slug}_proof_{t}.jpg", f"{slug} proof {t}")
        shoot(pg, cta(), f"{out}/{slug}_cta.jpg", "cta"); return None
    d = os.path.join(out, "fr_" + slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    n = 0; last = None
    for seg, dur, fn in (("h", T_HOOK, hook_frame), ("p", T_PROOF, proof_frame)):
        for k in range(int(dur * FPS)):
            t = k / FPS; p = os.path.join(d, f"{n:04d}.jpg"); n += 1
            inner = fn(r, t)
            if inner == last: shutil.copy(prev, p); continue
            shoot(pg, inner, p, f"{slug} {seg} {t:.2f}"); last, prev = inner, p
    c0 = os.path.join(out, slug + "_a.mp4")
    R.enc(["ffmpeg", "-y", "-framerate", str(FPS), "-i", f"{d}/%04d.jpg", "-vf", "format=yuv420p"] + R.V, c0)
    pc = os.path.join(out, slug + "_cta.png")
    pg.set_content(R.page(cta(), 1080, 1920, PAD)); pg.wait_for_timeout(30); overflow(pg, "cta"); pg.screenshot(path=pc)
    c1 = os.path.join(out, slug + "_b.mp4"); rv2.still(pc, T_CTA, c1, fade=True)
    cov = os.path.join(out, slug + "-cover.jpg")
    pg.set_content(R.page(hook_frame(r, 2.4), 1080, 1920, PAD)); pg.wait_for_timeout(30); pg.screenshot(path=cov, type="jpeg", quality=92)
    lst = os.path.join(out, slug + "_list.txt"); open(lst, "w").write(f"file '{c0}'\nfile '{c1}'\n")
    final = os.path.join(out, slug + ".mp4")
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], final)
    shutil.rmtree(d, ignore_errors=True)
    return final

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "/home/claude/out/real"
    look = "--look" in sys.argv
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for s in (REELS if which == "all" else [which]):
            print(build(pg, s, out, look))
        br.close()
