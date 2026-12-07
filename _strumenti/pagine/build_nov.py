import pathlib, shutil, html

CSS = """
:root{--bg:#0c1114;--panel:#11181b;--line:#1d2a2d;--text:#c3cbcf;--white:#e8ecef;--teal:#9fc2c2;--badge:#1b3335;--badgetx:#8fb3b1;--muted:#5f686f}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--text);font-family:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased}
body{background:var(--bg)}
.band{position:relative;overflow:hidden;background:radial-gradient(900px 420px at 88% -10%,rgba(121,184,184,.16),transparent 60%),#0c1014;border-bottom:1px solid rgba(121,184,184,.16);padding:30px 0 52px}
.rays{position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(115deg,transparent 0 14px,rgba(121,184,184,.14) 14px 15px),repeating-linear-gradient(102deg,transparent 0 22px,rgba(121,184,184,.08) 22px 23px);-webkit-mask-image:radial-gradient(520px 320px at 86% 0%,#000 0%,transparent 72%);mask-image:radial-gradient(520px 320px at 86% 0%,#000 0%,transparent 72%)}
.band-inner{position:relative;max-width:720px;margin:0 auto;padding:0 24px}
.band h1{margin-bottom:0;font-weight:500;font-size:clamp(34px,6vw,54px);line-height:1.06;letter-spacing:-.03em}
.band h1 span{color:#79b8b8}
a{color:var(--teal);text-decoration:none}
.wrap{max-width:720px;margin:0 auto;padding:44px 24px 64px}
header{display:flex;align-items:center;justify-content:space-between;margin-bottom:56px}
.brand{display:flex;align-items:center;gap:12px;color:#d9dce0;font-weight:600;letter-spacing:.06em;font-size:15px}
.brand img{height:34px;width:auto}
.back{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:12px;letter-spacing:.08em;color:var(--muted)}
.meta{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:12px;letter-spacing:.08em;margin-bottom:22px}
.badge{background:var(--badge);color:var(--badgetx);padding:5px 10px;border-radius:3px}
.date{color:var(--muted)}
h1{font-weight:400;font-size:clamp(30px,6vw,44px);line-height:1.2;margin:0 0 28px;color:var(--white);letter-spacing:-.01em}
h1 span{display:block;color:var(--teal)}
.lead{font-size:19px;color:#d3d9dc;margin:0 0 40px}
h2{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-weight:500;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--badgetx);margin:44px 0 12px}
p{margin:0 0 16px}
ul{margin:0 0 16px;padding-left:20px}li{margin:0 0 8px}
strong{color:var(--white);font-weight:600}
.note{font-size:14px;color:var(--muted)}
.w{color:#9fc2c2}.l{color:#6f7a80}
.log td{font-size:14px}
table{width:100%;border-collapse:collapse;margin:8px 0 14px;font-size:15px}
th,td{padding:10px 8px;border-bottom:1px solid var(--line);text-align:right}
th:first-child,td:first-child{text-align:left;color:var(--text)}
th{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:12px;letter-spacing:.08em;color:var(--muted);font-weight:500}
td{color:var(--white);font-variant-numeric:tabular-nums}
.cta{margin:52px 0 0;padding:24px;border:1px solid var(--line);background:var(--panel);border-radius:6px}
.cta p{margin:0 0 16px;color:#d3d9dc}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-block;padding:11px 18px;border-radius:4px;font-size:15px;font-weight:500}
.btn.primary{background:var(--teal);color:#0c1114}
.btn.ghost{border:1px solid #2c3d40;color:var(--teal)}
footer{margin-top:48px;padding-top:20px;border-top:1px solid var(--line);font-size:13px;color:var(--muted);line-height:1.6}
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | TrustAlgo</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TrustAlgo">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@TrustAlgo_DEX">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<section class="band"><div class="rays"></div><div class="band-inner">
<header>
  <a class="brand" href="/"><img src="/logo.png" alt="TrustAlgo logo">TRUSTALGO</a>
  <a class="back" href="/notes/">ALL NOTES &rarr;</a>
</header>
<div class="meta"><span class="badge">{badge}</span><span class="date">{date}</span></div>
<h1>{h1a}<span>{h1b}</span></h1>
</div></section>
<div class="wrap">
<article>
"""

TAIL = """
<div class="cta">
  <p>Your funds stay on your Hyperliquid account. The API wallet can trade, it cannot withdraw, and you can revoke it at any time.</p>
  <div class="btns">
    <a class="btn primary" href="/#onboarding">Start onboarding</a>
    <a class="btn ghost" href="/#architecture">How TrustAlgo works</a>
  </div>
</div>
</article>
<footer>
Backtest figures are simulations and cannot capture every live condition. Past performance, simulated or live, does not guarantee future results. Trading perpetual futures involves a substantial risk of loss, including the loss of your entire deposit. Nothing on this page is financial advice.
</footer>
</div>
</body>
</html>
"""


d={'badge': 'LIVE RESULTS', 'date': 'NOVEMBER 2026', 'title': 'Live results: November 2026', 'desc': '+0.6% on the account. 22 closed trades, 129 hours of downtime, first range trades live. What happened, what we fixed, every trade listed.', 'alt': 'November: +0.6%. A flat month, explained.', 'h1a': 'November: +0.6%.', 'h1b': 'A flat month, explained.', 'body': '\n<p class="lead">November was a flat month: <strong>+0.6%</strong> on the account after fees and funding. Below is why, what changed during the month, and every closed trade.</p>\n\n<h2>Summary</h2>\n<table>\n  <tr><td>Account result (Hyperliquid)</td><td>+0.6%</td></tr>\n  <tr><td>Largest drawdown during the month</td><td>13.5%</td></tr>\n  <tr><td>Closed trades</td><td>22</td></tr>\n  <tr><td>Trend following: won / lost</td><td>4 / 16</td></tr>\n  <tr><td>Range models: won / lost</td><td>2 / 0</td></tr>\n  <tr><td>Average win vs average loss</td><td>2.3&times;</td></tr>\n  <tr><td>Longest losing streak</td><td>8</td></tr>\n</table>\n\n<h2>Why the month was flat</h2>\n<p><strong>The engine was down for 129 hours.</strong> From 1 to 5 November, and again on 15&ndash;16 November, the in-memory service that carries signals between our processes crashed. Stops already placed on Hyperliquid stayed active, but no new trades were opened in those hours. A watchdog now checks the service every 5 minutes and restarts it.</p>\n<p><strong>The second half of the month had no trend.</strong> After the sharp fall of 12&ndash;15 November, BTC, ETH and SOL moved sideways. The trend model took eight small stops in a row, which is normal behaviour for this kind of market.</p>\n<p>For comparison, the backtest on Hyperliquid data for the same month returns +5.1% (trend +2.8%, range +2.2%). Most of the gap comes from the hours the engine was down.</p>\n\n<h2>First range trades live</h2>\n<p>The range models of version 1.1 went live on 24 November. The first two trades, on BTC and ETH, closed in profit (+0.64% and +0.81% on price) when the trend model took over the coin on 29 November, exactly as the rules require. Two new range positions were open at month end. One week is far too short to judge them: we will keep reporting them every month.</p>\n\n<h2>Live vs backtest</h2>\n<p>Since the trend rules were frozen on 19 November, every live entry has been matched against a backtest run on Hyperliquid candles: <strong>8 out of 8</strong> entries match. This check now runs automatically at the start of every month.</p>\n\n<h2>What else changed in November</h2>\n<ul>\n  <li><strong>Frozen trend rules (v1.0.9):</strong> no parameter changes until the annual review in November 2027.</li>\n  <li><strong>Range models (v1.1):</strong> trade BTC and ETH only while the trend model is flat. <a href="/notes/range-models/">How they work &rarr;</a></li>\n  <li><strong>Simpler fees:</strong> pay in one tap from your Hyperliquid account, detected automatically, with a reminder before the deadline. <a href="/guide/">Details &rarr;</a></li>\n  <li><strong>Telegram terminal:</strong> a button menu with balance, positions, closed trades and fees.</li>\n  <li><strong>Reliability:</strong> service watchdog every 5 minutes and monthly backups of all trading data.</li>\n</ul>\n\n<h2>Every closed trade</h2>\n<table class="log">\n  <tr><th>Closed</th><th>Coin</th><th>Model</th><th>Side</th><th>Result</th></tr>\n  <tr><td>06/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>08/11</td><td>ETH</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>11/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>11/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>13/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="w">Win</td></tr>\n  <tr><td>13/11</td><td>ETH</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>13/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>14/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="w">Win</td></tr>\n  <tr><td>15/11</td><td>ETH</td><td>Trend</td><td>Short</td><td class="w">Win</td></tr>\n  <tr><td>15/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="w">Win</td></tr>\n  <tr><td>15/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>17/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>20/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>21/11</td><td>ETH</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>21/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>21/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>23/11</td><td>SOL</td><td>Trend</td><td>Long</td><td class="l">Loss</td></tr>\n  <tr><td>25/11</td><td>SOL</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>29/11</td><td>BTC</td><td>Range</td><td>Long</td><td class="w">Win</td></tr>\n  <tr><td>29/11</td><td>ETH</td><td>Range</td><td>Long</td><td class="w">Win</td></tr>\n  <tr><td>29/11</td><td>BTC</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n  <tr><td>29/11</td><td>ETH</td><td>Trend</td><td>Short</td><td class="l">Loss</td></tr>\n</table>\n<p class="note">Same account as previous reports. Trades closed between 6 and 15 November also appear in the 1 Oct &ndash; 15 Nov report. Account result from Hyperliquid, after trading fees and including funding. Dates in UTC.</p>\n'}
url="https://trustalgo.co/notes/november-2026/"; img="https://trustalgo.co/notes/og/november-2026-v1.jpg"
page = HEAD.format(title=html.escape(d['title']), desc=html.escape(d['desc']), url=url, img=img, alt=html.escape(d['alt']), css=CSS, badge=d['badge'], date=d['date'], h1a=d['h1a'], h1b=d['h1b']) + d['body'] + TAIL
out=pathlib.Path('/home/claude/trustalgo-web/notes/november-2026'); out.mkdir(exist_ok=True)
(out/'index.html').write_text(page, encoding='utf-8'); print('ok')
