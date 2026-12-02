# v7 Reels: say what it does (cover, 1.6s) -> show it (live chat demo, header keeps the statement) -> offer (2s).
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, rv2, demo2 as DM
from what import W, WC
from playwright.sync_api import sync_playwright
OUT = os.path.join(R.D, "out_v7"); os.makedirs(OUT, exist_ok=True)

def cover_html(kick, stmt, chat_slug, h, top):
    inner = DM.chat(chat_slug, done=True, tap=2 if DM.C[chat_slug][5] else 0)
    return f"""<div style="height:{top}px"></div>
<div style="display:flex;align-items:center;gap:18px"><span style="{R.BC};font-weight:700;font-size:40px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">HobbyIQ · {kick}</span><span style="flex:1;height:3px;background:#1a2d52"></span></div>
<h1 style="margin:14px 0 0;{R.BC};font-weight:700;font-size:{h}px;line-height:.94;color:#eaf2ff;text-transform:uppercase">{stmt}</h1>
<div style="flex:1;display:flex;justify-content:center;align-items:flex-start;margin-top:26px;overflow:hidden"><div id="z" style="zoom:__Z__">{DM.phone(inner, 900, None)}</div></div>"""

def shoot_fit(pg, body, w, hgt, pad, path, bottom_limit):
    for z in (0.80, 0.76, 0.72, 0.68, 0.64, 0.60, 0.56, 0.52):
        pg.set_content(R.page(body.replace("__Z__", str(z)), w, hgt, pad)); pg.wait_for_timeout(30)
        b = pg.evaluate("()=>{const r=document.querySelector('#z').getBoundingClientRect();return r.bottom}")
        if b <= bottom_limit: break
    else: raise SystemExit("COVER DOES NOT FIT " + path)
    DM.check(pg, path); pg.screenshot(path=path)

def reel_cover(pg, slug, path):
    kick, stmt = W[slug]
    pill = f"""<div style="position:absolute;left:0;right:0;bottom:90px;display:flex;justify-content:center;gap:26px;align-items:center"><span style="background:#86e04e;color:#030a1a;{R.BC};font-weight:700;font-size:46px;text-transform:uppercase;padding:14px 30px;border-radius:20px">First month free</span><span style="{R.BC};font-weight:700;font-size:46px;color:#eaf2ff">hobby-iq.com</span></div>"""
    shoot_fit(pg, cover_html(kick, stmt, slug, 128, 250) + pill, 1080, 1920, "0 80px 0", path, 1660)

def post_cover(pg, key, path):
    kick, stmt, chat_slug = WC[key]
    foot = f"""<div style="position:absolute;left:0;right:0;bottom:34px;display:flex;justify-content:center;gap:22px;align-items:center"><span style="background:#86e04e;color:#030a1a;{R.BC};font-weight:700;font-size:36px;text-transform:uppercase;padding:10px 24px;border-radius:16px">First month free</span><span style="{R.BC};font-weight:700;font-size:36px;color:#eaf2ff">Swipe →</span></div>"""
    shoot_fit(pg, cover_html(kick, stmt, chat_slug, 104, 30) + foot, 1080, 1350, "40px 70px 0", path, 1250)

def cta():
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:52px;text-align:center">
<img src="{R.LOGO}" style="width:760px;height:auto">
{R.h1("The hard work,<br>simplified.", 116)}
<div style="background:#86e04e;color:#030a1a;{R.BC};font-weight:700;font-size:76px;letter-spacing:2px;text-transform:uppercase;padding:30px 54px;border-radius:28px">First month free</div>
<p style="margin:0;{R.BC};font-weight:700;font-size:72px;color:#eaf2ff">hobby-iq.com</p>
<p style="margin:0;font-size:42px;color:#93a6c6">Link in bio</p></div>"""

def build(pg, slug):
    d = os.path.join(R.D, "frames_v7", slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    clips = []
    pc = os.path.join(d, "cover.png"); reel_cover(pg, slug, pc)
    c = os.path.join(d, "c0.mp4"); rv2.still(pc, 1.6, c); clips.append(c)
    clips.append(DM.render_demo(pg, slug, d, head=W[slug]))
    p4 = os.path.join(d, "cta.png"); R.shoot(pg, cta(), 1080, 1920, "210px 88px 190px", p4)
    c = os.path.join(d, "c4.mp4"); rv2.still(p4, 2.0, c, fade=True); clips.append(c)
    lst = os.path.join(d, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in clips))
    out = os.path.join(OUT, slug + ".mp4")
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], out)
    shutil.copy(pc, os.path.join(OUT, slug + "-cover.png"))
    return out

if __name__ == "__main__":
    args = sys.argv[1:]
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        if args == ["covers"]:
            os.makedirs("prev7", exist_ok=True)
            for k in W: reel_cover(pg, k, f"prev7/{k}.png")
            pg.set_viewport_size({"width": 1080, "height": 1350})
            for k in WC: post_cover(pg, k, f"prev7/post-{k}.png")
        else:
            for slug in (args or list(W)): print(build(pg, slug))
        br.close()
