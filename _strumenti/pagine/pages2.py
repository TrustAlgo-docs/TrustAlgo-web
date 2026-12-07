import os
setup=open('/home/claude/trustalgo-web/setup/index.html',encoding='utf-8').read()
CSS=setup[setup.index('<style>')+7:setup.index('</style>')]
st=open('/home/claude/trustalgo-web/start/index.html',encoding='utf-8').read()
CSS2=st[st.index('<style>')+7:st.index('</style>')]
CSS=CSS2+"""
table.cmd{width:100%;border-collapse:collapse;margin:6px 0 16px;font-size:15px}
table.cmd td{padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left;color:var(--text)}
table.cmd td:first-child{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:13px;color:var(--badgetx);white-space:nowrap;width:120px}
code{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:13px;color:var(--white);word-break:break-all}
ol.plain{padding-left:20px}ol.plain li{margin:0 0 10px}
.toc{display:flex;flex-wrap:wrap;gap:8px 18px;margin:0 0 8px;font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:12px;letter-spacing:.06em}
"""
def page(path,title,desc,badge,meta,h1a,h1b,body,ogt):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | TrustAlgo</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://trustalgo.co{path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TrustAlgo">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://trustalgo.co{path}">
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
<div class="meta"><span class="badge">{badge}</span><span class="date">{meta}</span></div>
<h1>{h1a}<span>{h1b}</span></h1>
</div></section>
<div class="wrap">
<article>
{body}
<div class="cta">
  <p>Questions about your account? Ask inside the Telegram terminal with /help.</p>
  <div class="btns">
    <a class="btn primary" href="https://t.me/TrustAlgo_Terminal_Bot">Open the Telegram terminal</a>
    <a class="btn ghost" href="/#faq">FAQ</a>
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

guide_body = """<p class="lead">Everything you need once your account is active: how fees are paid, the few rules that keep the model working, the Telegram commands, and how to stop.</p>
<div class="toc"><a href="#fees">FEES</a><a href="#rules">RULES</a><a href="#key">API KEY</a><a href="#commands">COMMANDS</a><a href="#stop">HOW TO STOP</a><a href="#taxes">TAXES</a></div>

<h2 id="fees">How the fee is paid</h2>
<p>At the end of each quarter (1 January, 1 April, 1 July, 1 October) TrustAlgo checks your account. A fee is due only if your balance ended <strong>above your high-water mark</strong>: 20% of the new profit, net of your deposits, withdrawals and transfers. If there is no new profit, there is nothing to pay.</p>
<p>The fee is paid in <strong>USDC on Arbitrum One, from your wallet</strong>, not from your Hyperliquid balance. You choose one of two methods after approval, and you can switch at any time with /billing.</p>
<div class="steps">
  <article class="step"><div class="n">A</div><div>
    <h3>Automatic (smart contract)</h3>
    <p>You sign an approval for the TrustAlgo billing contract on Arbitrum One. Signing moves no funds; at the end of a profitable quarter the contract collects the fee due.</p>
    <p><strong>Keep enough USDC in your wallet on Arbitrum</strong> at quarter end, plus a little ETH. If your USDC is all on Hyperliquid, withdraw the amount to your wallet first.</p>
  </div></article>
  <article class="step"><div class="n">B</div><div>
    <h3>Manual</h3>
    <p>You receive the invoice in the Telegram terminal. Within <strong>72 hours</strong>, send the exact amount of USDC on Arbitrum One to the address shown in the invoice, then confirm with <code>/settle &lt;transaction hash&gt;</code>.</p>
  </div></article>
</div>
<div class="warn">
  <p><strong>Not enough funds for the smart contract?</strong> You can still pay manually within 72 hours, as in method B.</p>
  <p><strong>Until the fee is paid</strong>, no new positions are opened; positions already open keep being managed.</p>
  <p style="margin:0"><strong>If it is not paid within 72 hours, the account is deactivated</strong> and TrustAlgo stops trading it. Any position still open stays on your Hyperliquid account, for you to manage.</p>
</div>

<h2 id="rules">Rules while the model is running</h2>
<ul class="check">
  <li><strong>Use a wallet dedicated to TrustAlgo.</strong> It keeps results, fees and positions clean.</li>
  <li><strong>Do not trade BTC, ETH or SOL by hand on the same account.</strong> The model would treat your positions as its own.</li>
  <li><strong>Do not change leverage or margin mode</strong> on BTC, ETH or SOL. The model sets them before each trade.</li>
  <li><strong>Deposits and withdrawals are fine</strong> and never count as profit. Avoid withdrawing most of the balance while positions are open: they need margin.</li>
  <li><strong>Keep at least 1,000 USDC</strong> on the account, or orders can fall below Hyperliquid&rsquo;s minimum sizes.</li>
  <li><strong>To change the split between coins</strong>, use /reallocate. Do not create a new API wallet for it.</li>
</ul>

<h2 id="key">Renewing the API key</h2>
<p>Hyperliquid API wallets last at most 180 days. The terminal reminds you <strong>7 days and 24 hours</strong> before expiry. To renew:</p>
<ol class="plain">
  <li>On app.hyperliquid.xyz/API create a new API wallet, copy its private key and authorize it with Days Valid set to <strong>MAX</strong>.</li>
  <li>In the Telegram terminal send <code>/renew</code>: it asks for your main wallet address and the new key, and deletes your messages after reading them.</li>
</ol>
<p>Nothing else changes: balance, high-water mark and allocation stay as they are.</p>

<h2 id="commands">Telegram commands</h2>
<table class="cmd">
  <tr><td>/status</td><td>Account state (active, paused, fee due), high-water mark, pending fee and allocation</td></tr>
  <tr><td>/balance</td><td>Current balance of your Hyperliquid account</td></tr>
  <tr><td>/positions</td><td>Positions opened by the model, with entry price</td></tr>
  <tr><td>/history</td><td>Last closed trades</td></tr>
  <tr><td>/reallocate</td><td>Change the split between BTC, ETH and SOL, e.g. <code>50 25 25</code></td></tr>
  <tr><td>/renew</td><td>Replace the API key before it expires</td></tr>
  <tr><td>/billing</td><td>Choose or change how fees are paid</td></tr>
  <tr><td>/settle</td><td>Confirm a manual payment with its Arbitrum transaction hash</td></tr>
  <tr><td>/lang</td><td>English, Italiano, Español, Fran&ccedil;ais</td></tr>
  <tr><td>/guide</td><td>Every command explained, in your language</td></tr>
  <tr><td>/help</td><td>Write to support; the answer arrives in the same chat</td></tr>
</table>
<p>Automatic messages: weekly report, API key expiry reminders, quarterly invoice.</p>

<h2 id="stop">How to stop</h2>
<ol class="plain">
  <li><strong>Ask to pause</strong> with /help in the Telegram terminal. No new positions are opened from then on.</li>
  <li><strong>Let open positions close</strong> on their own, or close them yourself on Hyperliquid.</li>
  <li><strong>Revoke the API wallet</strong> on app.hyperliquid.xyz/API.</li>
  <li><strong>Withdraw</strong> whenever you like: only your main wallet can, and Hyperliquid charges 1 USDC per withdrawal.</li>
</ol>
<p>Invoices already issued must still be paid.</p>

<h2 id="taxes">Taxes</h2>
<p>You are responsible for declaring and paying any taxes on your trading results according to the rules of your country. TrustAlgo does not provide tax advice.</p>
"""

official_body = """<p class="lead">Scammers copy the names of trading services. These are the only official TrustAlgo channels. Anything else is not us.</p>

<h2>Official channels</h2>
<table class="cmd">
  <tr><td>WEBSITE</td><td><a href="https://trustalgo.co">trustalgo.co</a> &mdash; the only website. The onboarding form sends data to api.trustalgo.co.</td></tr>
  <tr><td>X</td><td><a href="https://x.com/TrustAlgo_DEX">@TrustAlgo_DEX</a></td></tr>
  <tr><td>TELEGRAM</td><td><a href="https://t.me/TrustAlgo_Terminal_Bot">@TrustAlgo_Terminal_Bot</a> &mdash; the client terminal and the only support channel</td></tr>
</table>

<h2>Official addresses on Arbitrum One</h2>
<table class="cmd">
  <tr><td>BILLING</td><td>Smart contract for automatic fees:<br><code>0x679a63184230209583DC08E8CE35411089679DbF</code></td></tr>
  <tr><td>USDC</td><td>Native USDC token used for deposits and fees (not USDC.e):<br><code>0xaf88d065e77c8cC2239327C5EDb3A432268e5831</code></td></tr>
</table>
<p>For manual fee payments, the address is shown only inside your invoice in the Telegram terminal.</p>

<h2>What TrustAlgo will never do</h2>
<div class="warn">
  <p><strong>Message you first</strong> on Telegram, X, email or any other app.</p>
  <p><strong>Ask for your recovery phrase</strong> or your main wallet&rsquo;s private key.</p>
  <p><strong>Ask you to send funds</strong> anywhere, except a quarterly fee shown in an invoice inside the Telegram terminal.</p>
  <p style="margin:0"><strong>Offer guaranteed returns</strong>, bonuses or &ldquo;double your deposit&rdquo; deals.</p>
</div>
<p>If something looks like TrustAlgo but breaks one of these rules, it is a scam. Report it through /help in the terminal.</p>
"""
for path,folder,args in [
  ('/guide/','guide',dict(title='Using TrustAlgo',desc='Fees, rules, API key renewal, Telegram commands and how to stop: everything for active TrustAlgo clients.',badge='CLIENT GUIDE',meta='FOR ACTIVE ACCOUNTS',h1a='Using TrustAlgo.',h1b='Fees, rules, commands.',body=guide_body,ogt='Using TrustAlgo: fees, rules and commands')),
  ('/official/','official',dict(title='Official channels',desc='The only official TrustAlgo website, accounts and addresses, and what TrustAlgo will never ask you.',badge='SECURITY',meta='OFFICIAL CHANNELS',h1a='Official channels.',h1b='Anything else is not us.',body=official_body,ogt='TrustAlgo official channels')),
]:
    os.makedirs(f'/home/claude/trustalgo-web/{folder}',exist_ok=True)
    open(f'/home/claude/trustalgo-web/{folder}/index.html','w',encoding='utf-8').write(page(path,**args))
print('ok')
