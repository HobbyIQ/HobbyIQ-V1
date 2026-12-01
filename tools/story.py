import sys,os
sys.path.insert(0,'.')
import render as R
from playwright.sync_api import sync_playwright
def story_html(s):
    inner = R.kicker(s['kicker'], s.get('tag'))
    if s.get('say'): inner += R.say(s['say'])
    inner += R.h1(s['h1'], s.get('size',120))
    if s.get('steps'): inner += R.steps(s['steps'], len(s['steps']))
    if s.get('body'): inner += R.body(s['body'], 48)
    return inner + R.footer(s.get('sub','First week free'))
def render_stories(stories, outdir):
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width":1080,"height":1920})
        for s in stories:
            path=os.path.join(outdir, s['slug']+'.png')
            R.shoot(pg, story_html(s), 1080, 1920, "210px 88px 190px", path); print(path)
        br.close()
if __name__=='__main__':
    render_stories([dict(slug='s00-tonight', kicker='Comps are history', tag='New series', h1='Every morning<br>at 10.', body='Short Reels on pricing cards right: comps, parallels, grades, and when a number is just a guess. Turn on notifications so you catch them.', sub='First week free')], 'out_tonight')
