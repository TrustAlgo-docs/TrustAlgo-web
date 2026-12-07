import urllib.parse, pathlib
from playwright.sync_api import sync_playwright
base=pathlib.Path('card_og.html').resolve().as_uri()
cards=[("live-results","LIVE","18 NOVEMBER 2026","15 trades. 11 losses.","The 4 winners paid for all of them."),
 ("by-design","NOTE","18 NOVEMBER 2026","3 out of 4 trades lose.","That's the strategy, not a bug."),
 ("live-audit","NOTE","18 NOVEMBER 2026","Live was missing 3–5% of trades.","We found why. Now: zero.")]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1200,'height':630},device_scale_factor=2)
    for n,bd,d,l1,l2 in cards:
        pg.goto(base+'?'+urllib.parse.urlencode(dict(badge=bd,date=d,l1=l1,l2=l2))); pg.wait_for_timeout(300)
        pg.locator('#c').screenshot(path=f'og3_{n}.jpg',type='jpeg',quality=90)
    b.close()
