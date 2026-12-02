import os, sys, base64, subprocess, html
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
from content import REELS, CAROUSELS

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out"); os.makedirs(OUT, exist_ok=True)
FR = os.path.join(D, "frames"); os.makedirs(FR, exist_ok=True)

def b64(p): return base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
LOGO = "data:image/png;base64," + b64("logo.png")
FONTS = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}"
    for fam, w, f in [("Barlow Condensed", 600, "barlow-condensed-latin-600-normal.woff2"),
                      ("Barlow Condensed", 700, "barlow-condensed-latin-700-normal.woff2"),
                      ("Figtree", 400, "figtree-latin-400-normal.woff2"), ("Figtree", 500, "figtree-latin-500-normal.woff2"),
                      ("Figtree", 600, "figtree-latin-600-normal.woff2"), ("Figtree", 700, "figtree-latin-700-normal.woff2")])

BC = "font-family:'Barlow Condensed',sans-serif"

def page(inner, w, h, pad):
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{FONTS}
body{{margin:0}} .f{{width:{w}px;height:{h}px;box-sizing:border-box;padding:{pad};
background:radial-gradient(ellipse 120% 60% at 50% 0%,#0d2250 0%,#030a1a 62%);font-family:Figtree,sans-serif;
display:flex;flex-direction:column;gap:40px;overflow:hidden}}</style></head><body><div class=f id=f>{inner}</div></body></html>"""

def kicker(left, right):
    return f"""<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:40px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">{left}</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:600;font-size:40px;letter-spacing:3px;color:#93a6c6;text-transform:uppercase">{right or ''}</span></div>"""

def h1(t, size=112):
    return f'<h1 style="margin:0;{BC};font-weight:700;font-size:{size}px;line-height:.98;color:#eaf2ff;text-transform:uppercase">{t}</h1>'

def body(t, size=46):
    return f'<p style="margin:0;font-size:{size}px;line-height:1.3;color:#93a6c6;font-weight:500">{html.escape(t)}</p>'

def say(t):
    return f"""<div style="display:flex;flex-direction:column;gap:14px"><span style="font-size:32px;font-weight:600;color:#93a6c6;letter-spacing:2px;text-transform:uppercase">You say</span>
<p style="margin:0;align-self:flex-start;max-width:860px;background:#3b8bf2;color:#030a1a;font-size:44px;font-weight:600;line-height:1.2;padding:26px 36px;border-radius:40px 40px 40px 8px">“{html.escape(t)}”</p></div>"""

def steps(items, shown):
    rows = ""
    for i, s in enumerate(items):
        vis = "1" if i < shown else "0"
        rows += f"""<div style="display:flex;gap:28px;align-items:flex-start;padding:20px 0;border-top:2px solid #1a2d52;opacity:{vis}">
<div style="flex:0 0 64px;height:64px;border-radius:32px;background:#081530;border:3px solid #3b8bf2;color:#eaf2ff;{BC};font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center">{i+1}</div>
<p style="margin:0;font-size:40px;line-height:1.25;color:#eaf2ff;font-weight:500">{html.escape(s)}</p></div>"""
    return f'<div style="display:flex;flex-direction:column">{rows}</div>'

def footer(sub="First month free"):
    return f"""<div style="margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:32px">
<img src="{LOGO}" style="width:400px;height:auto"><div style="text-align:right">
<p style="margin:0;{BC};font-weight:700;font-size:52px;color:#86e04e">hobby-iq.com</p>
<p style="margin:0;font-size:34px;color:#eaf2ff">{sub}</p></div></div>"""

def cta_story(line="Comps are history."):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:56px;text-align:center">
<img src="{LOGO}" style="width:820px;height:auto">
{h1(line, 120)}
<p style="margin:0;font-size:50px;color:#eaf2ff;font-weight:600">Your AI command center for the hobby.</p>
<p style="margin:0;{BC};font-weight:700;font-size:80px;color:#86e04e">hobby-iq.com</p>
<p style="margin:0;font-size:42px;color:#93a6c6">First week free · Link in bio</p></div>"""

def beat_states(b):
    """cumulative reveal states for a beat"""
    if b.get("cta"): return [cta_story()]
    base = kicker(b["kicker"], b.get("tag"))
    st = []
    if b.get("say"):
        st.append(base + say(b["say"]))
        st.append(base + say(b["say"]) + h1(b["h1"]))
    elif b.get("steps"):
        n = len(b["steps"])
        for k in range(0, n + 1):
            st.append(base + h1(b["h1"]) + steps(b["steps"], k))
    else:
        st.append(base + h1(b["h1"]))
        if b.get("body"): st.append(base + h1(b["h1"]) + body(b["body"]))
    if b.get("body") and (b.get("steps") or b.get("say")):
        st[-1] += body(b["body"])
    return [s + footer() for s in st]

def shoot(pg, inner, w, h, pad, path):
    pg.set_content(page(inner, w, h, pad)); pg.wait_for_timeout(60)
    # overflow guard
    ov = pg.evaluate("""()=>{const f=document.getElementById('f');return f.scrollHeight>f.clientHeight+1||f.scrollWidth>f.clientWidth+1}""")
    if ov: raise SystemExit(f"OVERFLOW {path}")
    pg.screenshot(path=path, type="png")

def enc(cmd, out):
    tmp = out.replace(".mp4", ".tmp.mp4")
    subprocess.run(cmd + [tmp], check=True, capture_output=True); os.replace(tmp, out)

V = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30"]

def render_reel(pg, r, only_frames=False):
    d = os.path.join(FR, r["slug"]); os.makedirs(d, exist_ok=True)
    states = []
    for bi, b in enumerate(r["beats"]):
        ss = beat_states(b)
        for si, s in enumerate(ss):
            p = os.path.join(d, f"b{bi}_{si}.png"); shoot(pg, s, 1080, 1920, "210px 88px 190px", p)
            last = si == len(ss) - 1
            # hold: reveal steps short, final state of a beat long enough to read
            if b.get("cta"): dur = 3.2
            elif last: dur = 2.6 if not b.get("steps") else 3.0
            else: dur = 0.9 if b.get("steps") else 1.4
            states.append((p, dur, last))
    if only_frames: return states
    # one clip per state; fade-in at start of each new beat
    clips = []
    for i, (p, dur, last) in enumerate(states):
        newbeat = i == 0 or states[i-1][2]
        vf = f"format=yuv420p,loop=-1:1,trim=duration={dur}" + (",fade=t=in:st=0:d=0.25" if newbeat and i > 0 else "")
        c = os.path.join(d, f"c{i:02d}.mp4")
        enc(["ffmpeg", "-y", "-framerate", "30", "-i", p, "-vf", vf] + V, c); clips.append(c)
    lst = os.path.join(d, "list.txt"); open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    out = os.path.join(OUT, r["slug"] + ".mp4")
    # silent AAC track so IG treats it as normal video
    enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
         "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], out)
    # cover = first readable frame
    os.replace(states[0][0], os.path.join(OUT, r["slug"] + "-cover.png")) if False else None
    return out

def carousel_slide(s, i, total):
    if s.get("cover"):
        inner = kicker(s["kicker"], f"Swipe →") + h1(s["h1"], 150) + body(s["body"], 48)
    elif s.get("cta"):
        inner = kicker("HobbyIQ", "") + h1(s["h1"], 130) + body(s["body"], 46)
    else:
        inner = (kicker(s["kicker"], f"{s['n']}") + h1(s["h1"], 120) + body(s["body"], 46))
    return inner + footer("First month free · link in bio")

def render_carousel(pg, c):
    paths = []
    for i, s in enumerate(c["slides"]):
        p = os.path.join(OUT, f"{c['slug']}-{i+1}.png")
        shoot(pg, carousel_slide(s, i, len(c["slides"])), 1080, 1350, "120px 80px 100px", p); paths.append(p)
    return paths

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        if which in ("frames",):
            for r in REELS: render_reel(pg, r, only_frames=True)
        if which in ("all", "reels"):
            for r in REELS: print(render_reel(pg, r))
        if which in ("all", "carousels"):
            pg.set_viewport_size({"width": 1080, "height": 1350})
            for c in CAROUSELS: print(render_carousel(pg, c))
        br.close()
