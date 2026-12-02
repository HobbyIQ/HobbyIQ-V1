# v7 covers: say what it does (big, readable on the grid), then show it (the finished answer in the app).
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, demo2 as DM
from says import SAYS
BC = R.BC

def head(key, size):
    lab, l1, l2 = SAYS[key]
    return (f'<div style="display:flex;align-items:center;gap:16px"><img src="{R.LOGO}" style="height:64px;width:auto">'
            f'<span style="flex:1;height:3px;background:#1a2d52"></span><span style="{BC};font-weight:700;font-size:38px;letter-spacing:5px;color:#93a6c6;text-transform:uppercase">{html.escape(lab)}</span></div>'
            f'<h1 style="margin:18px 0 0;{BC};font-weight:800;font-size:{size}px;line-height:.92;text-transform:uppercase;color:#eaf2ff">{html.escape(l1)}<br><span style="color:#86e04e">{html.escape(l2)}</span></h1>')

def fit_phone(pg, body_tpl, w, h, pad):
    for z in (0.80, 0.76, 0.72, 0.68, 0.64, 0.60, 0.56, 0.52):
        pg.set_content(R.page(body_tpl.replace("__Z__", str(z)), w, h, pad)); pg.wait_for_timeout(30)
        b = pg.evaluate("()=>{const p=document.getElementById('z').getBoundingClientRect();const f=document.getElementById('ft').getBoundingClientRect();const h1=document.querySelector('h1').getBoundingClientRect();return [p.bottom,f.top,f.bottom,h1.bottom]}")
        if b[0] <= b[1] - 10 and b[2] <= h: return b
    raise SystemExit("cover overflow")

def reel_cover(pg, slug, chat_key, path):
    inner = DM.chat(chat_key, done=True, tap=2 if DM.C[chat_key][5] else 0)
    # 9:16. Grid shows y 240-1680: headline starts at 250, phone sits inside, offer below 1680.
    body = (f'<div style="height:250px"></div>{head(slug, 150)}'
            f'<div style="flex:1;display:flex;justify-content:center;align-items:flex-start;margin-top:26px;min-height:0"><div id="z" style="zoom:__Z__">{DM.phone(inner, 960, None)}</div></div>'
            f'<div id="ft" style="display:flex;justify-content:center;align-items:center;gap:26px;height:190px"><span style="background:#86e04e;color:#030a1a;{BC};font-weight:700;font-size:46px;text-transform:uppercase;padding:14px 30px;border-radius:20px">First month free</span><span style="{BC};font-weight:700;font-size:46px;color:#eaf2ff">hobby-iq.com</span></div>')
    b = fit_phone(pg, body, 1080, 1920, "0 70px 40px")
    pg.screenshot(path=path); return b

def post_cover(pg, key, chat_key, path):
    inner = DM.chat(chat_key, done=True, tap=2 if DM.C[chat_key][5] else 0)
    body = (f'{head(key, 132)}'
            f'<div style="flex:1;display:flex;justify-content:center;align-items:flex-start;margin-top:24px;min-height:0"><div id="z" style="zoom:__Z__">{DM.phone(inner, 960, None)}</div></div>'
            f'<div id="ft" style="display:flex;justify-content:space-between;align-items:center;height:70px"><span style="{BC};font-weight:700;font-size:38px;color:#86e04e;text-transform:uppercase">Swipe →</span><span style="font-size:28px;color:#93a6c6">Example · hobby-iq.com · First month free</span></div>')
    b = fit_phone(pg, body, 1080, 1350, "60px 64px 40px")
    pg.screenshot(path=path); return b
