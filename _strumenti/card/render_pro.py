import urllib.parse, pathlib, sys
from playwright.sync_api import sync_playwright
base=pathlib.Path('card_pro.html').resolve().as_uri()
C={
 "november-2026":dict(badge="LIVE RESULTS",date="NOVEMBER 2026",l1="November: +0.6%.",l2="A flat month, explained.",
   m1l="ACCOUNT",m1v="+0.6%",m2l="CLOSED TRADES",m2v="22",m3l="WON / LOST",m3v="6 / 16",m4l="RANGE TRADES",m4v="2 / 2 won"),
 "range-models":dict(badge="RELEASE v1.1",date="25 NOVEMBER 2026",l1="Trends pay. Ranges wait.",l2="v1.1 trades the ranges too.",
   m1l="NEW MODELS",m1v="BTC · ETH",m2l="ACTIVE WHEN",m2v="Trend flat",m3l="ORDERS",m3v="Maker limit",m4l="TREND RULES",m4v="Unchanged"),
 "live-results":dict(badge="LIVE RESULTS",date="1 OCT – 15 NOV 2026",l1="15 trades. 11 losses.",l2="The 4 winners paid for all of them.",
   m1l="NET RESULT",m1v="Positive",m2l="WON / LOST",m2v="4 / 11",m3l="AVG WIN / LOSS",m3v="3.5×",m4l="PROFIT FACTOR",m4v="1.26"),
 "by-design":dict(badge="NOTE",date="18 NOVEMBER 2026",l1="3 out of 4 trades lose.",l2="That's the strategy, not a bug.",
   m1l="WINNING TRADES",m1v="22–25%",m2l="NEGATIVE MONTHS",m2v="~48%",m3l="LOSS SIZE",m3v="Fixed",m4l="RULES",m4v="Frozen"),
 "live-audit":dict(badge="AUDIT",date="18 NOVEMBER 2026",l1="Live was missing 3–5% of trades.",l2="We found why. Now: zero.",
   m1l="MISSED TRADES",m1v="0%",m2l="SIGNAL LATENCY",m2v="~2 s",m3l="REPLAYED",m3v="600 h",m4l="AUDIT",m4v="Monthly"),
 "q3":dict(badge="LIVE RESULTS",date="Q3 2026",l1="Q3 2026: +22.37% net.",l2="25 trades. 10 winners, 15 losers.",
   m1l="NET RETURN",m1v="+22.37%",m2l="CLOSED TRADES",m2v="25",m3l="WON / LOST",m3v="10 / 15",m4l="MAX DRAWDOWN",m4v="−2.91%"),
 "api-wallet":dict(badge="SECURITY",date="NON-CUSTODIAL",l1="The API wallet can trade.",l2="It cannot withdraw.",
   m1l="CUSTODY",m1v="Your wallet",m2l="WITHDRAWALS",m2v="Impossible",m3l="KEY VALIDITY",m3v="≤ 180 days",m4l="REVOKE",m4v="Any time"),
 "home":dict(badge="LIVE ON HYPERLIQUID",date="SINCE JUNE 2026",l1="Systematic trading on Hyperliquid.",l2="Your funds stay in your wallet.",
   m1l="MODELS",m1v="Trend + Range",m2l="MARKETS",m2v="BTC · ETH · SOL",m3l="FEE",m3v="20% of profit",m4l="RESULTS",m4v="Published"),
}
only=sys.argv[1:] or list(C)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1200,'height':630},device_scale_factor=2)
    for k in only:
        pg.goto(base+'?'+urllib.parse.urlencode(C[k])); pg.wait_for_timeout(500)
        pg.locator('#c').screenshot(path=f'pro_{k}.jpg',type='jpeg',quality=90)
    b.close()
