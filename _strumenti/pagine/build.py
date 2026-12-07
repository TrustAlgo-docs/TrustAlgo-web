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

pages = {
 "by-design": dict(
   title="Why 3 out of 4 of our trades lose",
   desc="TrustAlgo is a trend-following system. Most trades close at a small, fixed loss; a few trends carry the year. Here is what that looks like, and why the strategy is frozen.",
   alt="3 out of 4 trades lose. That's the strategy, not a bug.",
   h1a="3 out of 4 trades lose.", h1b="That's the strategy, not a bug.",
   body="""
<p class="lead">TrustAlgo is a trend-following system. Most of its trades close at a loss, on purpose. This note explains why, what that looks like in numbers, and why we froze the strategy instead of tuning it.</p>

<h2>How the edge works</h2>
<p>The system enters when a move starts on BTC, ETH or SOL. Most moves fail quickly. When that happens, a stop closes the position at a loss that was fixed before entry.</p>
<p>When a move turns into a trend, the position stays open and the gain is many times the loss. A handful of trends each year pay for all the stops.</p>

<h2>What to expect, in numbers</h2>
<table>
  <tr><th></th><th>BTC</th><th>ETH</th><th>SOL</th></tr>
  <tr><td>Winning trades</td><td>24%</td><td>25%</td><td>22%</td></tr>
  <tr><td>Longest losing streak</td><td>20</td><td>12</td><td>20</td></tr>
  <tr><td>Negative months</td><td>48%</td><td>49%</td><td>47%</td></tr>
  <tr><td>Worst month</td><td>&minus;16%</td><td>&minus;23%</td><td>&minus;27%</td></tr>
</table>
<p class="note">Backtest 2020&ndash;2026 (SOL from 2021), Hyperliquid fees, 0.05% slippage. Simulated, not live results.</p>
<p>About half the months are negative. A run of 15&ndash;20 stops in a row is normal behaviour, not a malfunction.</p>

<h2>Why we froze it</h2>
<p>A strategy like this is easiest to break by hand. After ten stops in a row the instinct is to change something, and the change usually removes the very trades that would have paid for the losses. So version 1.0.9 is frozen:</p>
<ul>
  <li><strong>No parameter changes</strong> until the annual review in November 2027.</li>
  <li><strong>Any change must hold</strong> on a year of data it was never fitted to.</li>
  <li><strong>Drawdown limits are set in advance:</strong> review, then halve exposure, then stop new entries.</li>
</ul>

<h2>What this means for you</h2>
<p>If you run TrustAlgo, you will see long stretches of small losses between larger wins. That is the system working as designed.</p>
"""),
 "live-audit": dict(
   title="Live vs backtest: the 3–5% gap",
   desc="Our first live-vs-backtest audit found the engine was skipping 3–5% of trades. Here is the cause, the fix, and the differences that remain.",
   alt="Live was missing 3–5% of trades. We found why. Now: zero.",
   h1a="Live was missing 3&ndash;5% of trades.", h1b="We found why. Now: zero.",
   body="""
<p class="lead">Every month we compare each live trade with what the backtest would have done over the same hours. In the first audit the two didn&rsquo;t fully match. This note explains the gap and how we closed it.</p>

<h2>What we found</h2>
<p>The live engine was skipping trades the backtest took: about <strong>3% on BTC</strong>, <strong>5% on ETH</strong> and <strong>under 1% on SOL</strong>.</p>

<h2>Why</h2>
<p>When a stop-loss or take-profit filled on Hyperliquid, our database only learned about it at the next hourly reconciliation. Until then the engine still saw the position as open, and skipped any new signal for that strategy.</p>
<p>The same reconciliation logged take-profits as stops and could leave the opposite order on the book.</p>

<h2>The fix</h2>
<p>Before every entry and every exit, the engine now re-syncs with Hyperliquid: fills are recorded immediately and any leftover order is cancelled. Replayed on the same history, missed trades went from 3&ndash;5% to <strong>zero</strong>.</p>

<h2>Since then</h2>
<ul>
  <li>Signals go out about <strong>2 seconds</strong> after the hourly candle closes (it was about 17).</li>
  <li>An exit and an opposite entry in the same hour now execute in the same order as in the backtest.</li>
  <li>The latest release was replayed on 600 hours of history before going live: identical signals.</li>
</ul>

<h2>What still differs</h2>
<p>Two gaps can&rsquo;t be removed by code, and we&rsquo;d rather say so:</p>
<ul>
  <li>The backtest uses Binance price, volume and funding data; live uses Hyperliquid&rsquo;s. Volume filters can occasionally disagree.</li>
  <li>Live orders fill a few seconds after the candle opens; the backtest assumes the open price plus 0.05% slippage.</li>
</ul>
<p>Our rule: each month, at least 80% of live entries must match the backtest within one hour. If a coin stays below that for two months in a row, it is paused until the cause is found.</p>
"""),
 "live-results": dict(
   badge="LIVE RESULTS", date="1 OCT &ndash; 15 NOV 2026",
   title="Live results: 1 Oct – 15 Nov 2026",
   desc="15 closed trades on Hyperliquid, 11 of them losses, 8 in a row. The 4 winners covered every loss. Every trade listed.",
   alt="15 trades. 11 losses. The 4 winners paid for all of them.",
   h1a="15 trades. 11 losses.", h1b="The 4 winners paid for all of them.",
   body="""
<p class="lead">Live results on Hyperliquid from 1 October to 15 November 2026. Every closed trade is listed below, including the losing streak.</p>

<h2>Summary</h2>
<table>
  <tr><td>Closed trades</td><td>15</td></tr>
  <tr><td>Winners / losers</td><td>4 / 11</td></tr>
  <tr><td>Longest losing streak</td><td>8</td></tr>
  <tr><td>Average win vs average loss</td><td>3.5&times;</td></tr>
  <tr><td>Profit factor</td><td>1.26</td></tr>
  <tr><td>Net result after fees</td><td>Positive</td></tr>
</table>

<h2>How the period went</h2>
<p><strong>2 October &ndash; 11 November:</strong> eight losing trades in a row on BTC, ETH and SOL. Each one was closed by the system&rsquo;s rules, either at its stop or on an exit signal, and every loss stayed small.</p>
<p><strong>12 &ndash; 15 November:</strong> BTC, ETH and SOL fell sharply. Short positions on all three caught the move, and three of them closed with gains larger than every loss of the period combined.</p>

<h2>Compared with the backtest</h2>
<ul>
  <li>Winning trades: <strong>27% live</strong>, 22&ndash;25% expected.</li>
  <li>Longest losing streak: <strong>8 live</strong>, up to 12&ndash;20 seen in the backtest.</li>
</ul>
<p>Fifteen trades is a small sample. It proves nothing on its own; it shows the system behaving the way it was designed to. We will publish these results every month.</p>

<h2>Every closed trade</h2>
<table class="log">
  <tr><th>Closed</th><th>Coin</th><th>Side</th><th>Result</th></tr>
  <tr><td>02/10</td><td>BTC</td><td>Long</td><td class="l">Loss</td></tr>
  <tr><td>21/10</td><td>SOL</td><td>Long</td><td class="l">Loss</td></tr>
  <tr><td>22/10</td><td>BTC</td><td>Long</td><td class="l">Loss</td></tr>
  <tr><td>28/10</td><td>BTC</td><td>Long</td><td class="l">Loss</td></tr>
  <tr><td>06/11</td><td>SOL</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>09/11</td><td>ETH</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>11/11</td><td>BTC</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>11/11</td><td>SOL</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>13/11</td><td>BTC</td><td>Short</td><td class="w">Win</td></tr>
  <tr><td>13/11</td><td>ETH</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>13/11</td><td>BTC</td><td>Short</td><td class="l">Loss</td></tr>
  <tr><td>14/11</td><td>SOL</td><td>Short</td><td class="w">Win</td></tr>
  <tr><td>15/11</td><td>ETH</td><td>Short</td><td class="w">Win</td></tr>
  <tr><td>15/11</td><td>BTC</td><td>Short</td><td class="w">Win</td></tr>
  <tr><td>15/11</td><td>BTC</td><td>Short</td><td class="l">Loss</td></tr>
</table>
<p class="note">Trade = one position on one coin, from open to flat; simultaneous entries of the same signal are counted once. Results include trading fees, exclude funding payments. Test fills excluded. These trades ran on the production version before the v1.0.8 freeze of 18 November 2026.</p>
"""),
}

out = pathlib.Path('trustalgo-notes')
if out.exists(): shutil.rmtree(out)
(out/'notes'/'og').mkdir(parents=True)
for slug, d in pages.items():
    url = f"https://trustalgo.co/notes/{slug}/"
    img = f"https://trustalgo.co/notes/og/{slug}-v2.jpg"
    page = HEAD.format(title=html.escape(d['title']), desc=html.escape(d['desc']), url=url, img=img,
                       alt=html.escape(d['alt']), css=CSS, badge=d.get('badge','NOTE'), date=d.get('date','18 NOVEMBER 2026'), h1a=d['h1a'], h1b=d['h1b']) + d['body'] + TAIL
    (out/'notes'/slug).mkdir(parents=True)
    (out/'notes'/slug/'index.html').write_text(page, encoding='utf-8')
    shutil.copy(f'/home/claude/cards/og3_{slug}.jpg', out/'notes'/'og'/f'{slug}-v2.jpg')

print('built')
