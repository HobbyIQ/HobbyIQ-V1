# v2 Reels: hook-first. Frame 0 = big centered hook with a punch-in, fast reveals, ~10-12s.
import os, sys, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from playwright.sync_api import sync_playwright

OUT = os.path.join(R.D, "out_v3"); os.makedirs(OUT, exist_ok=True)
FR = os.path.join(R.D, "frames_v2"); os.makedirs(FR, exist_ok=True)
BC = R.BC

def hook_html(text, kicker, scale):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:48px;transform:scale({scale});transform-origin:50% 45%">
<span style="{BC};font-weight:700;font-size:44px;letter-spacing:7px;color:#86e04e;text-transform:uppercase">{kicker}</span>
<h1 style="margin:0;{BC};font-weight:700;font-size:168px;line-height:.94;color:#eaf2ff;text-transform:uppercase">{text}</h1>
<div style="width:220px;height:10px;background:#86e04e;border-radius:5px"></div></div>""" + R.footer()

def enc_seq(pattern, out, fps=30):
    tmp = out.replace(".mp4", ".tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(fps), "-i", pattern] + R.V + [tmp], check=True, capture_output=True); os.replace(tmp, out)

def still(p, dur, out, fade=False):
    vf = f"format=yuv420p,loop=-1:1,trim=duration={dur}" + (",fade=t=in:st=0:d=0.2" if fade else "")
    R.enc(["ffmpeg", "-y", "-framerate", "30", "-i", p, "-vf", vf] + R.V, out)

def render_reel_v2(pg, r):
    d = os.path.join(FR, r["slug"]); os.makedirs(d, exist_ok=True)
    clips = []
    beats = [b for b in r["beats"] if not b.get("cta")]
    hook = beats[0]
    # 1) hook punch-in: 9 frames 1.10 -> 1.0, then hold to 1.9s total
    for i in range(9):
        s = 1.10 - 0.10 * (i / 8)
        path = os.path.join(d, f"h{i:02d}.png")
        if i == 8: R.shoot(pg, hook_html(hook["h1"], hook["kicker"], 1.0), 1080, 1920, "210px 88px 190px", path)
        else:
            pg.set_content(R.page(hook_html(hook["h1"], hook["kicker"], round(s, 4)), 1080, 1920, "210px 88px 190px")); pg.wait_for_timeout(30); pg.screenshot(path=path)
    c = os.path.join(d, "c00a.mp4"); enc_seq(os.path.join(d, "h%02d.png"), c); clips.append(c)
    c = os.path.join(d, "c00b.mp4"); still(os.path.join(d, "h08.png"), 1.6, c); clips.append(c)
    k = 1
    for bi, b in enumerate(beats[1:], 1):
        states = R.beat_states(b)
        for si, s in enumerate(states):
            p = os.path.join(d, f"b{bi}_{si}.png"); R.shoot(pg, s, 1080, 1920, "210px 88px 190px", p)
            last = si == len(states) - 1
            dur = (2.0 if b.get("steps") else 1.6) if last else (0.45 if b.get("steps") else 0.8)
            c = os.path.join(d, f"c{k:02d}.mp4"); still(p, dur, c, fade=(si == 0)); clips.append(c); k += 1
    import demo as DM
    clips.append(DM.render_demo(pg, r["slug"], d))
    p = os.path.join(d, "cta.png"); R.shoot(pg, R.cta_story(), 1080, 1920, "210px 88px 190px", p)
    c = os.path.join(d, f"c{k:02d}.mp4"); still(p, 1.2, c, fade=True); clips.append(c)
    lst = os.path.join(d, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in clips))
    out = os.path.join(OUT, r["slug"] + ".mp4")
    R.enc(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart"], out)
    # cover image = settled hook frame
    os.replace(os.path.join(d, "h08.png"), os.path.join(OUT, r["slug"] + "-cover.png")) if False else None
    import shutil; shutil.copy(os.path.join(d, "h08.png"), os.path.join(OUT, r["slug"] + "-cover.png"))
    return out

if __name__ == "__main__":
    import content, content_dec2
    reels = content.REELS + content_dec2.REELS
    only = sys.argv[1:] or None
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for r in reels:
            if only and r["slug"] not in only: continue
            print(render_reel_v2(pg, r))
        br.close()
