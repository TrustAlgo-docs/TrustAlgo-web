import re, subprocess, html
src=subprocess.run(['git','show','77d19af:index.html'],capture_output=True,text=True,cwd='/home/claude/trustalgo-web').stdout
steps=src[src.index('<div class="steps">'):src.index('<div class="note"><strong>Scope.</strong>')]
steps=steps.replace(' style="color: var(--accent-2); font-weight: 500;"','')
steps=steps.replace('Proceed to the secure Onboarding section below to provision your node.','Then submit both on the <a href="/#onboarding">Get started</a> form.')
steps=steps.replace('<h3>Provision your node</h3>','<h3>Submit and activate</h3>')
b='Wait until the balance shows on Hyperliquid before creating the API wallet.'
assert b in steps
steps=steps.replace(b,'You also need <strong>a few euros of ETH on Arbitrum</strong> in the same wallet: it pays the network fee (gas) of the deposit, usually a few cents. Trading on Hyperliquid afterwards needs no ETH. '+b)
a='After copying, click "Authorize API Wallet" to sign with your master wallet.'
assert a in steps
steps=steps.replace(a,'After copying, click "Authorize API Wallet". In the window that opens, set <strong>Days Valid</strong> to <strong>MAX</strong> (180 days), click Authorize and sign with your main wallet. The key stops working after that period; the Telegram terminal reminds you to renew it.')
ns={}
b=open('/home/claude/site/build.py').read()
exec(b[:b.index('HEAD = ')],ns)
CSS=ns['CSS']+"""
.steps{display:grid;gap:12px;margin:8px 0 20px}
.step{display:grid;grid-template-columns:44px 1fr;gap:10px;border:1px solid var(--line);background:var(--panel);padding:18px 18px 16px;border-radius:6px}
.step .n{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;color:var(--badgetx);font-size:13px;padding-top:2px}
.step h3{font-size:17px;font-weight:500;color:var(--white);margin:0 0 6px}
.step p{margin:0;font-size:15px;color:var(--text)}
.step strong{color:var(--white)}
.box{border:1px solid #2c3d40;border-radius:6px;padding:16px 18px;font-size:15px;margin:8px 0 0}
"""
page=f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Setup guide | TrustAlgo</title>
<meta name="description" content="How to fund your Hyperliquid account and create an API wallet for TrustAlgo, step by step.">
<link rel="canonical" href="https://trustalgo.co/setup/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TrustAlgo">
<meta property="og:title" content="Setup guide: connect Hyperliquid to TrustAlgo">
<meta property="og:description" content="Fund your account, create an API wallet that can trade but cannot withdraw, and activate TrustAlgo.">
<meta property="og:url" content="https://trustalgo.co/setup/">
<meta property="og:image" content="https://trustalgo.co/og-home-v2.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@TrustAlgo_DEX">
<meta name="twitter:image" content="https://trustalgo.co/og-home-v2.jpg">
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
<div class="meta"><span class="badge">SETUP GUIDE</span><span class="date">ABOUT 10 MINUTES</span></div>
<h1>Connect Hyperliquid.<span>Keep your keys.</span></h1>
</div></section>
<div class="wrap">
<article>
<div class="box" style="margin:0 0 22px">Never used a crypto wallet, or do not have USDC yet? Start with the <a href="/start/">beginner guide</a>: it covers everything from zero.</div>
<p class="lead">Hyperliquid does not issue a classic exchange API key. You connect your main wallet, deposit USDC into your Hyperliquid account, then authorize an API wallet. The API wallet can trade. It cannot withdraw.</p>
{steps}
<div class="box"><strong>Scope.</strong> The API wallet can place and manage orders. It cannot withdraw: withdrawals stay with your main wallet. If you lose the key, generate a new API wallet. Do not reuse a deregistered agent address.</div>
<h2>After you submit</h2>
<ol>
  <li><strong>Telegram opens.</strong> Press Start: the bot links your Telegram account to your submission.</li>
  <li><strong>Approval within 24 hours.</strong> You receive a message with your starting balance (your high-water mark) and the two ways to pay future fees.</li>
  <li><strong>First trade when the model signals.</strong> It can take days. Use /status and /positions at any time; a weekly report arrives on its own.</li>
  <li><strong>Every 180 days, renew the key.</strong> Create a new API wallet on Hyperliquid and send it with /renew. You are reminded 7 days and 24 hours before.</li>
</ol>
<p>Once you are active, the <a href="/guide/">client guide</a> explains how fees are paid, the rules while the model runs, every Telegram command and how to stop.</p>
<div class="cta">
  <p>Ready? Submit your main wallet address and API wallet key. Questions first? Ask on Telegram.</p>
  <div class="btns">
    <a class="btn primary" href="/#onboarding">Get started</a>
    <a class="btn ghost" href="https://t.me/TrustAlgo_Terminal_Bot">Ask on Telegram</a>
  </div>
</div>
</article>
<footer>
Trading perpetual futures can lose capital, including your entire deposit. Past performance, live or simulated, does not guarantee future results. Nothing on this page is financial advice.
</footer>
</div>
</body>
</html>
"""
import os
os.makedirs('/home/claude/trustalgo-web/setup',exist_ok=True)
open('/home/claude/trustalgo-web/setup/index.html','w',encoding='utf-8').write(page)
print('setup ok', steps.count('class="step"'))
