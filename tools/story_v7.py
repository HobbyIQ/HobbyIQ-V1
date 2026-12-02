# v7 Reels: cover says what it does and shows it -> live chat demo -> offer. About 8.5s.
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, rv2, demo2 as DM, cover7 as CV
from says import SAYS
import story_v6 as V6
from playwright.sync_api import sync_playwright

OUT = os.path.join(R.D, "out_v7"); os.makedirs(OUT, exist_ok=True)

def cta(slug):
    lab, l1, l2 = SAYS[slug]
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:48px;text-align:center">
<img src="{R.LOGO}" style="width:720px;height:auto">
<h1 style="margin:0;{R.BC};font-weight:800;font-size:112px;line-height:.95;text-transform:uppercase;color:#eaf2ff">{l1}<br><span style="color:#86e04e">{l2}</span></h1>
<p style="margin:0;font-size:46px;color:#93a6c6">Just ask. HobbyIQ works inside your AI.</p>
<div style="background:#86e04e;color:#030a1a;{R.BC};font-weight:700;font-size:76px;letter-spacing:2px;text-transform:uppercase;padding:30px 54px;border-radius:28px">First month free</div>
<p style="margin:0;{R.BC};font-weight:700;font-size:72px;color:#eaf2ff">hobby-iq.com · link in bio</p></div>"""

def build(pg, slug):
    d = os.path.join(R.D, "frames_v7", slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    clips = []
    pc = os.path.join(d, "cover.png"); CV.reel_cover(pg, slug, slug, pc)
    c = os.path.join(d, "c0.mp4"); rv2.still(pc, 1.4, c); clips.append(c)
    clips.append(DM.render_demo(pg, slug, d))
    p4 = os.path.join(d, "cta.png"); R.shoot(pg, cta(slug), 1080, 1920, "210px 88px 190px", p4)
    c = os.path.join(d, "c4.mp4"); rv2.still(p4, 2.2, c, fade=True); clips.append(c)
    lst = os.path.join(d, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in clips))
    out = os.path.join(OUT, slug + ".mp4")
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], out)
    shutil.copy(pc, os.path.join(OUT, slug + "-cover.png"))
    return out

if __name__ == "__main__":
    only = sys.argv[1:] or list(V6.S)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for slug in only: print(build(pg, slug), flush=True)
        br.close()
