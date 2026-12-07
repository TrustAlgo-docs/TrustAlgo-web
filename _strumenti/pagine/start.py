import os, re
setup=open('/home/claude/trustalgo-web/setup/index.html',encoding='utf-8').read()
CSS=setup[setup.index('<style>')+7:setup.index('</style>')]
CSS+="""
.gloss{display:grid;gap:0;margin:8px 0 18px;border:1px solid var(--line);border-radius:6px;overflow:hidden}
.gloss div{display:grid;grid-template-columns:130px 1fr;gap:12px;padding:12px 16px;border-top:1px solid var(--line);background:var(--panel)}
.gloss div:first-child{border-top:0}
.gloss b{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:12px;letter-spacing:.06em;color:var(--badgetx);font-weight:500;padding-top:2px}
.gloss span{font-size:15px}
.step p+p{margin-top:9px}
.time{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:11px;letter-spacing:.08em;color:var(--muted);margin-left:8px;font-weight:400}
.warn{border:1px solid #4a3a2a;background:rgba(201,138,74,.06);border-radius:6px;padding:16px 18px;font-size:15px;margin:10px 0 0}
.warn strong{color:#e0b88a}
ul.check{list-style:none;padding:0}ul.check li{padding-left:24px;position:relative}ul.check li:before{content:"\\2713";position:absolute;left:0;color:var(--teal)}
@media (max-width:520px){.gloss div{grid-template-columns:1fr;gap:2px}}
"""
def step(n,title,t,body):
    return f'''  <article class="step">
    <div class="n">{n}</div>
    <div>
      <h3>{title}<span class="time">{t}</span></h3>
      {body}
    </div>
  </article>'''
steps="\n".join([
 step("01","Create your wallet","10 MIN",'''<p>Install <strong>Rabby</strong> (rabby.io) or <strong>MetaMask</strong> (metamask.io) in your browser, only from its official website. Choose <strong>Create new wallet</strong> and set a password.</p>
      <p>The app shows your <strong>recovery phrase</strong>: write the words on paper, in order, and keep the paper somewhere safe. Never photograph it, never type it into a website.</p>
      <p>Your wallet now has an <strong>address</strong> starting with <code>0x</code>, 42 characters long. This is your main wallet address: it is safe to share, and you will paste it in the TrustAlgo form.</p>'''),
 step("02","Get USDC on Arbitrum","15&ndash;30 MIN",'''<p>On an exchange you can use in your country (for example Coinbase, Kraken or Binance), buy the USDC you want to use, at least <strong>1,000 USDC</strong>, plus <strong>a few euros of ETH</strong> (5&ndash;10 &euro; is plenty). The ETH is needed: it pays the network fee (&ldquo;gas&rdquo;) of the deposit to Hyperliquid, usually a few cents. Without ETH on Arbitrum the deposit cannot be sent.</p>
      <p>Withdraw <strong>both</strong> to your wallet address. For both, when the exchange asks for the network, choose <strong>Arbitrum One</strong>. If you see both USDC and USDC.e, choose <strong>USDC</strong>.</p>
      <p>Send a small test amount first, check that it arrives in your wallet, then send the rest.</p>'''),
 step("03","Deposit on Hyperliquid","5 MIN",'''<p>Type <strong>app.hyperliquid.xyz</strong> in your browser and bookmark it. Click <strong>Connect</strong>, choose your wallet and approve. Connecting is free and moves no money.</p>
      <p>Click <strong>Deposit</strong>, choose USDC from Arbitrum, enter the amount and confirm in your wallet; it may ask you to confirm twice, and each confirmation spends a few cents of ETH. The balance appears on Hyperliquid in about a minute. From then on, trading on Hyperliquid needs no ETH.</p>
      <p><strong>Never deposit less than 5 USDC</strong>: smaller deposits are not credited and are lost.</p>'''),
 step("04","Create the API wallet","5 MIN",'''<p>On Hyperliquid open <strong>More &rarr; API</strong> (app.hyperliquid.xyz/API). Type a name, for example <em>trustalgo</em>, and click <strong>Generate</strong>.</p>
      <p>A <strong>private key</strong> appears: 64 characters, usually starting with <code>0x</code>. Copy it now, it is shown only once. Then click <strong>Authorize API Wallet</strong>, set <strong>Days Valid</strong> to <strong>MAX</strong> (180 days), click Authorize and confirm in your wallet.</p>
      <p>This key can trade on your account but can never withdraw. It is the only key you give TrustAlgo. <a href="/setup/">More detail in the setup guide &rarr;</a></p>'''),
 step("05","Install Telegram","5 MIN",'''<p>TrustAlgo&rsquo;s client terminal runs on Telegram. Install it from the App Store, Google Play or telegram.org and create an account with your phone number. The terminal is available in English, Italian, Spanish and French.</p>'''),
 step("06","Submit and activate","5 MIN",'''<p>Open the <a href="/#onboarding">Get started</a> form on trustalgo.co and fill in your name, your <strong>main wallet address</strong> (step 01) and the <strong>API wallet private key</strong> (step 04). Leave the allocation at 50 / 25 / 25 unless you have a reason to change it.</p>
      <p>Submit: Telegram opens, press <strong>Start</strong>. Your account is approved <strong>within 24 hours</strong>, and you receive a message with your starting balance and how fees are paid. The first trade arrives when the model signals; it can take days.</p>'''),
])
html=f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Beginner guide: from zero to TrustAlgo | TrustAlgo</title>
<meta name="description" content="Never used crypto? Create a wallet, get USDC, deposit on Hyperliquid and connect TrustAlgo, step by step, in plain language.">
<link rel="canonical" href="https://trustalgo.co/start/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TrustAlgo">
<meta property="og:title" content="New to crypto? Start here.">
<meta property="og:description" content="Create a wallet, get USDC, deposit on Hyperliquid and connect TrustAlgo, step by step, in plain language.">
<meta property="og:url" content="https://trustalgo.co/start/">
<meta property="og:image" content="https://trustalgo.co/og-home-v3.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@TrustAlgo_DEX">
<meta name="twitter:image" content="https://trustalgo.co/og-home-v3.jpg">
<link rel="icon" href="/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<section class="band"><div class="rays"></div><div class="band-inner">
<header>
  <a class="brand" href="/"><img src="/logo.png" alt="TrustAlgo logo">TRUSTALGO</a>
  <a class="back" href="/">&larr; TRUSTALGO.CO</a>
</header>
<div class="meta"><span class="badge">BEGINNER GUIDE</span><span class="date">ABOUT 45 MINUTES, ONCE</span></div>
<h1>New to crypto?<span>Start here.</span></h1>
</div></section>
<div class="wrap">
<article>
<p class="lead">No experience needed. This guide takes you from zero to a funded Hyperliquid account connected to TrustAlgo. You do it once; most of the time is spent waiting for transfers.</p>

<h2>What you need</h2>
<ul class="check">
  <li>A computer (easiest) or a smartphone</li>
  <li>About <strong>1,000 USDC</strong>, a digital dollar you can buy with euros or dollars</li>
  <li><strong>A few euros of ETH</strong> to pay the network fee of the deposit</li>
  <li>A <strong>Telegram</strong> account (step 05)</li>
  <li>Pen and paper</li>
</ul>

<h2>Six words to know</h2>
<div class="gloss">
  <div><b>WALLET</b><span>An app that holds your crypto. You own it, and nobody else can open it, TrustAlgo included.</span></div>
  <div><b>RECOVERY PHRASE</b><span>12 or 24 words that restore your wallet. Whoever has them owns your money. Paper only, never shared.</span></div>
  <div><b>USDC</b><span>A digital dollar: 1 USDC is worth about 1 US dollar. It is what you deposit on Hyperliquid.</span></div>
  <div><b>ARBITRUM</b><span>The network your USDC travels on to reach Hyperliquid. When an exchange asks for a network, choose Arbitrum One.</span></div>
  <div><b>GAS</b><span>The small network fee for moving funds, paid in ETH on Arbitrum: a few cents per transfer. Keep a few euros of ETH in your wallet. Trading on Hyperliquid itself has no gas.</span></div>
  <div><b>API WALLET</b><span>A second key that can trade on your Hyperliquid account but can never withdraw. The only key you give TrustAlgo.</span></div>
</div>

<h2>Step by step</h2>
<div class="steps">
{steps}
</div>

<h2>Safety rules</h2>
<div class="warn">
  <p><strong>Your recovery phrase never leaves the paper.</strong> TrustAlgo will never ask for it, and neither will Hyperliquid.</p>
  <p><strong>The only key you give TrustAlgo is the API wallet key.</strong> It can trade, it cannot withdraw, and you can revoke it at any time on app.hyperliquid.xyz/API.</p>
  <p><strong>TrustAlgo never messages you first</strong> to ask for funds or keys. Support answers only inside the Telegram terminal.</p>
  <p style="margin:0"><strong>Type trustalgo.co and app.hyperliquid.xyz yourself.</strong> Beware of look-alike sites and sponsored search results. <a href="/official/">Official channels &rarr;</a></p>
</div>

<h2>What it costs to set up</h2>
<p>Exchange fees to buy USDC (set by your exchange), a few euros of ETH for Arbitrum network fees (most of it stays in your wallet for next time), and nothing on Hyperliquid&rsquo;s side for depositing. Withdrawing from Hyperliquid later costs 1 USDC. TrustAlgo charges nothing to join; its only fee is 20% of new profits, settled quarterly.</p>

<div class="cta">
  <p>Done with the six steps? Submit the form. Stuck somewhere? Ask on Telegram.</p>
  <div class="btns">
    <a class="btn primary" href="/#onboarding">Get started</a>
    <a class="btn ghost" href="https://t.me/TrustAlgo_Terminal_Bot">Ask on Telegram</a>
  </div>
</div>
</article>
<footer>
Trading perpetual futures can lose capital, including your entire deposit. Past performance, live or simulated, does not guarantee future results. Exchanges and wallets named on this page are examples, not endorsements; TrustAlgo has no affiliation with them. Nothing on this page is financial advice.
</footer>
</div>
</body>
</html>
"""
os.makedirs('/home/claude/trustalgo-web/start',exist_ok=True)
open('/home/claude/trustalgo-web/start/index.html','w',encoding='utf-8').write(html)
print('start ok')
