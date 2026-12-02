# Chat demo v2: the answer is the star. Fast question, short dots, rows land, button tap, done receipt, long hold.
import os, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from chats import C
BC = R.BC

def chat(slug, typed=None, dots=False, n=None, tap=0, done=False):
    q, title, rows, note, btn, dn = C[slug]
    if typed is None: typed = len(q)
    if n is None: n = len(rows)
    t = html.escape(q[:typed])
    bubble = f'<div style="align-self:flex-end;max-width:660px;background:#3b8bf2;color:#030a1a;font-size:38px;font-weight:600;line-height:1.25;padding:22px 30px;border-radius:34px 34px 8px 34px">{t}</div>' if typed else ""
    ans = ""
    if dots:
        ans = '<div style="align-self:flex-start;background:#0d1d3d;border-radius:30px;padding:22px 34px;font-size:34px;color:#93a6c6;letter-spacing:6px">● ● ●</div>'
    elif n > 0:
        rh = "".join(
            f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:18px 0;border-top:2px solid #1a2d52;opacity:{1 if i < n else 0}">'
            f'<span style="font-size:33px;color:#93a6c6;font-weight:500;line-height:1.2">{html.escape(k)}</span>'
            f'<span style="font-size:35px;color:#eaf2ff;font-weight:700;text-align:right;line-height:1.2;white-space:nowrap">{html.escape(v)}</span></div>'
            for i, (k, v) in enumerate(rows))
        nt = f'<p style="margin:14px 0 0;font-size:29px;line-height:1.3;color:#93a6c6">{html.escape(note)}</p>' if (note and n >= len(rows)) else ""
        bt = ""
        if btn and n >= len(rows):
            on = "background:#86e04e;color:#030a1a" if tap == 0 else ("background:#5fa636;color:#030a1a;transform:scale(.94)" if tap == 1 else "background:#1a2d52;color:#93a6c6")
            bt = f'<div style="margin-top:22px;align-self:flex-start;{on};font-weight:700;font-size:33px;padding:18px 34px;border-radius:40px">{html.escape(btn)}</div>'
        ans = (f'<div style="align-self:stretch;background:#0d1d3d;border:2px solid #1a2d52;border-radius:34px;padding:26px 30px;display:flex;flex-direction:column">'
               f'<span style="{BC};font-weight:700;font-size:50px;line-height:1.05;color:#86e04e;text-transform:uppercase;padding-bottom:10px">{html.escape(title)}</span>{rh}{nt}{bt}</div>')
    dn_html = ""
    if done and dn:
        dn_html = f'<div style="align-self:stretch;background:#86e04e;color:#030a1a;font-size:34px;font-weight:700;line-height:1.3;padding:24px 30px;border-radius:30px">{html.escape(dn)}</div>'
    return bubble + ans + dn_html

def phone(inner, w=880, h=1250):
    hh = f"height:{h}px;" if h else "max-height:1500px;"
    return f"""<div style="width:{w}px;{hh}box-sizing:border-box;background:#06102a;border:4px solid #1f3566;border-radius:72px;padding:30px 32px;display:flex;flex-direction:column;gap:22px;box-shadow:0 30px 90px rgba(59,139,242,.25);overflow:hidden">
<div style="display:flex;align-items:center;justify-content:space-between;padding-bottom:16px;border-bottom:2px solid #1a2d52">
<img src="{R.LOGO}" style="width:220px;height:auto"><span style="font-size:24px;color:#86e04e;font-weight:600">● connected</span></div>
<div id="feed" style="flex:1 1 auto;display:flex;flex-direction:column;justify-content:flex-end;gap:22px;overflow:hidden">{inner}</div>
<div style="background:#0d1d3d;border-radius:40px;padding:18px 30px;font-size:26px;color:#4f6489">Ask HobbyIQ…</div></div>"""

def reel_frame(inner, slide=0, head=None):
    if head:
        kick, stmt = head
        return f"""<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:38px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">HobbyIQ · {kick}</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:600;font-size:30px;letter-spacing:3px;color:#93a6c6;text-transform:uppercase">Example</span></div>
<h1 style="margin:16px 0 0;{BC};font-weight:700;font-size:72px;line-height:.98;color:#eaf2ff;text-transform:uppercase">{stmt.replace('<br>',' ')}</h1>
<div style="flex:1;display:flex;justify-content:center;align-items:center;transform:translateY({slide}px)">{phone(inner, 880, 1130)}</div>
<p style="margin:0;text-align:center;{BC};font-weight:700;font-size:48px;color:#86e04e">hobby-iq.com · First month free</p>"""
    return f"""<div style="display:flex;align-items:center;gap:20px">
<span style="{BC};font-weight:700;font-size:42px;letter-spacing:6px;color:#86e04e;text-transform:uppercase">Just ask</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:600;font-size:32px;letter-spacing:3px;color:#93a6c6;text-transform:uppercase">Example</span></div>
<div style="flex:1;display:flex;justify-content:center;align-items:center;transform:translateY({slide}px)">{phone(inner)}</div>
<p style="margin:0;text-align:center;{BC};font-weight:700;font-size:50px;color:#86e04e">hobby-iq.com · First month free</p>"""

def check(pg, label):
    of = pg.evaluate("()=>{const f=document.getElementById('feed');return f?f.scrollHeight-f.clientHeight:0}")
    if of > 2: raise SystemExit(f"OVERFLOW {label}: {of}px")

def render_demo(pg, slug, outdir, head=None):
    q, title, rows, note, btn, dn = C[slug]
    d = os.path.join(outdir, "demo2_" + slug); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    st = []
    st += [dict(typed=0, n=0, slide=s) for s in (90, 30, 0)]
    for i in range(1, 6): st.append(dict(typed=round(len(q) * i / 5), n=0))
    st += [dict(n=0)] * 2 + [dict(dots=True)] * 5
    for k in range(1, len(rows) + 1): st += [dict(n=k)] * 2
    if btn and dn:
        st += [dict()] * 16 + [dict(tap=1)] * 2 + [dict(tap=2, done=True)] * 36
    else:
        st += [dict()] * 45
    cache, i = {}, 0
    for s in st:
        a = dict(typed=None, dots=False, n=None, tap=0, done=False, slide=0); a.update(s)
        if a["dots"]: a["n"] = 0
        key = tuple(sorted(a.items())); p = os.path.join(d, f"{i:04d}.png"); i += 1
        if key in cache: shutil.copy(cache[key], p); continue
        slide = a.pop("slide")
        pg.set_content(R.page(reel_frame(chat(slug, **a), slide, head), 1080, 1920, "150px 80px 130px")); pg.wait_for_timeout(30)
        check(pg, f"{slug} {s}"); pg.screenshot(path=p); cache[key] = p
    out = os.path.join(d, "demo.mp4")
    R.enc(["ffmpeg", "-y", "-framerate", "15", "-i", os.path.join(d, "%04d.png"), "-vf", "fps=30,format=yuv420p"] + R.V, out)
    return out

def chat_slide(pg, slug, kicker, n, path, say=None):
    """Static 1080x1350 carousel slide: 'Say:' line + finished chat."""
    q = C[slug][0]
    head = f"""<div style="display:flex;align-items:center;gap:18px">
<span style="{BC};font-weight:700;font-size:38px;letter-spacing:5px;color:#86e04e;text-transform:uppercase">{html.escape(kicker)}</span>
<span style="flex:1;height:3px;background:#1a2d52"></span>
<span style="{BC};font-weight:700;font-size:38px;color:#93a6c6">{html.escape(n)}</span></div>"""
    inner = chat(slug, done=True, tap=2 if C[slug][5] else 0)
    import re
    qq = re.sub(r"^\[[^\]]*\]\s*", "", q)
    body = f"""{head}<h2 style="margin:22px 0 0;{BC};font-weight:700;font-size:74px;line-height:1;color:#eaf2ff;text-transform:uppercase">&ldquo;{html.escape(qq)}&rdquo;</h2>
<div style="flex:1;display:flex;justify-content:center;align-items:center;margin-top:20px">
<div id="z" style="zoom:__ZOOM__">{phone(inner, 960, None)}</div></div>
<p style="margin:10px 0 0;text-align:center;font-size:26px;color:#93a6c6">Example shown · hobby-iq.com · First month free</p>"""
    for z in (0.98, 0.94, 0.90, 0.86, 0.82, 0.78, 0.74, 0.70):
        pg.set_content(R.page(body.replace("__ZOOM__", str(z)), 1080, 1350, "70px 70px 50px")); pg.wait_for_timeout(30)
        b = pg.evaluate("()=>{const p=document.querySelector('#z').getBoundingClientRect();const f=document.querySelector('#z').parentElement.nextElementSibling.getBoundingClientRect();return [p.bottom,f.top,f.bottom]}")
        if b[0] <= b[1] and b[2] <= 1350: break
    check(pg, slug)
    if not (b[0] <= b[1] and b[2] <= 1350): raise SystemExit("SLIDE OVERFLOW " + slug)
    pg.screenshot(path=path)
