import re
p='/home/claude/trustalgo-web/index.html'
s=open(p,encoding='utf-8').read()
head=s[:s.index('</head>')]
tail=s[s.index('<section id="onboarding"'):]

# ---------- meta ----------
head=re.sub(r'<title>.*?</title>','<title>TrustAlgo | Systematic trading on Hyperliquid</title>',head)
DESC="Systematic trading models on your own Hyperliquid account. Non-custodial: the API wallet can trade, it cannot withdraw. Every live trade is published."
for prop in ['og:title','twitter:title']:
    head=re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*'%prop, r'\g<1>TrustAlgo | Systematic trading on Hyperliquid', head)
for prop in ['og:description','twitter:description','description']:
    head=re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*'%prop, r'\g<1>'+DESC, head)

EXTRA_CSS = """
    .track { margin-top: 6px; }
    .track .node span strong { color: var(--accent-2); font-weight: 500; }
    .panel-foot { margin-top: 14px; font-family: "JetBrains Mono", monospace; font-size: 11px; letter-spacing: 0.06em; }
    .panel-foot a { color: var(--accent); text-decoration: none; }
    .card a, .lede a, .fine a, .faq a, .results-links a { color: var(--accent); text-decoration: none; }
    .card a:hover, .lede a:hover, .faq a:hover, .results-links a:hover { text-decoration: underline; }
    .tr-wrap { overflow-x: auto; border: 1px solid var(--line-soft); background: rgba(12,14,18,0.65); }
    table.tr { width: 100%; border-collapse: collapse; font-size: 14px; min-width: 620px; }
    table.tr th { font-family: "JetBrains Mono", monospace; font-size: 11px; letter-spacing: 0.08em; color: var(--muted); font-weight: 500; text-align: left; padding: 14px 18px; border-bottom: 1px solid var(--line-soft); }
    table.tr td { padding: 16px 18px; border-bottom: 1px solid var(--line-soft); color: var(--text); font-weight: 300; vertical-align: top; }
    table.tr tr:last-child td { border-bottom: 0; }
    table.tr td.num { font-variant-numeric: tabular-nums; white-space: nowrap; }
    table.tr td.pos { color: var(--accent-2); font-weight: 500; }
    table.tr td small { display: block; color: var(--muted); font-size: 12px; margin-top: 2px; }
    .results-links { display: flex; flex-wrap: wrap; gap: 10px 24px; margin-top: 16px; font-family: "JetBrains Mono", monospace; font-size: 12px; letter-spacing: 0.04em; }
    .story p { color: var(--muted); font-weight: 300; font-size: 16px; margin-bottom: 16px; max-width: 620px; }
    .story p strong { color: var(--text); font-weight: 500; }
    .story .sign { font-family: "JetBrains Mono", monospace; font-size: 12px; letter-spacing: 0.08em; color: var(--accent); }
    .faq { border-top: 1px solid var(--line-soft); }
    .faq details { border-bottom: 1px solid var(--line-soft); }
    .faq summary { list-style: none; cursor: pointer; padding: 18px 36px 18px 0; font-size: 16px; font-weight: 500; position: relative; }
    .faq summary::-webkit-details-marker { display: none; }
    .faq summary:after { content: "+"; position: absolute; right: 4px; top: 16px; color: var(--accent); font-family: "JetBrains Mono", monospace; font-size: 18px; }
    .faq details[open] summary:after { content: "\\2013"; }
    .faq details p { color: var(--muted); font-weight: 300; font-size: 15px; padding: 0 0 18px; max-width: 760px; }
    .section-gap { padding-top: 56px; }
    .scope { margin-top: 22px; }
"""
head=head.replace('  </style>', EXTRA_CSS+'  </style>',1) if head.count('  </style>')==1 else head
assert EXTRA_CSS in head

BODY = """</head>
<body>
  <div class="grid"></div>
  <div class="glow"></div>
  <div class="wrap">
    <header>
      <a class="brand" href="#top">
        <img class="mark" src="logo.png" alt="TrustAlgo Logo" />
        <span class="brand-name">TRUSTALGO</span>
      </a>
      <nav>
        <a class="hide" href="#how">How it works</a>
        <a class="hide" href="#results">Results</a>
        <a class="hide" href="#model">Model</a>
        <a class="hide" href="#security">Security</a>
        <a class="hide" href="#faq">FAQ</a>
        <a class="nav-cta" href="#onboarding">Get started</a>
      </nav>
    </header>

    <main id="top">
      <section class="hero">
        <div>
          <p class="kicker">Hyperliquid · systematic trading</p>
          <h1>Automated trading<br />on <span>Hyperliquid.</span></h1>
          <p class="lede">TrustAlgo runs systematic trading models on your own Hyperliquid account. Our API wallet can open and close trades. It cannot withdraw. Your funds stay with you, you can stop at any time, and every live trade is published.</p>
          <div class="actions">
            <a class="btn btn-primary" href="#results">See live results</a>
            <a class="btn btn-ghost" href="#onboarding">Get started</a>
          </div>
          <div class="status">
            <span class="dot"></span>
            <span>STATUS: <span class="hi">ENGINE ACTIVE</span></span>
            <span>|</span>
            <span>CAPACITY: LIMITED</span>
            <span>|</span>
            <span>MODEL: <span class="hi">TREND v1.0.8</span></span>
          </div>
        </div>
        <aside class="panel" aria-label="Live track record">
          <div class="panel-top">
            <span>LIVE TRACK RECORD</span>
            <span>SINCE JUN 2026</span>
          </div>
          <div class="flow track">
            <div class="node"><b>Q3 2026</b><span><strong>+22.37%</strong> net · 25 trades · max drawdown &minus;2.91%</span></div>
            <div class="rail"></div>
            <div class="node"><b>1 OCT &ndash; 15 NOV</b><span>15 trades · 4 won, 11 lost · <strong>net positive</strong></span></div>
            <div class="rail"></div>
            <div class="node"><b>PUBLISHED</b><span>Every closed trade, losses included</span></div>
          </div>
          <p class="panel-foot"><a href="/notes/live-results/">Read the latest report &rarr;</a></p>
        </aside>

        <div class="spec" aria-label="Key terms">
          <div><span>VENUE</span><strong>Hyperliquid only</strong></div>
          <div><span>CUSTODY</span><strong>Your own wallet</strong></div>
          <div><span>FEE</span><strong>20% of new profits</strong></div>
          <div><span>MINIMUM</span><strong>1,000 USDC</strong></div>
        </div>
      </section>

      <section id="how" class="section-gap">
        <p class="sec-label">01 — HOW IT WORKS</p>
        <h2>Three steps. Your account, your keys.</h2>
        <div class="grid-3">
          <article class="card">
            <div class="idx">STEP 01</div>
            <h3>Fund your Hyperliquid account</h3>
            <p>Deposit at least 1,000 USDC to your own Hyperliquid account. The funds never move to TrustAlgo.</p>
          </article>
          <article class="card">
            <div class="idx">STEP 02</div>
            <h3>Authorize an API wallet</h3>
            <p>Create an API wallet on Hyperliquid and submit its key below. It can place and close orders, it cannot withdraw, and you can revoke it at any time. <a href="/setup/">Step-by-step guide &rarr;</a></p>
          </article>
          <article class="card">
            <div class="idx">STEP 03</div>
            <h3>Follow everything on Telegram</h3>
            <p>The model trades automatically. Your Telegram terminal shows balance, open positions, trade history and a weekly report.</p>
          </article>
        </div>
      </section>

      <section id="results" class="section-gap">
        <p class="sec-label">02 — LIVE TRACK RECORD</p>
        <h2>Live results, published as they happen.</h2>
        <p class="lede">Every number below comes from live trading, not from a backtest. Losing trades are included.</p>
        <div class="tr-wrap">
          <table class="tr">
            <tr><th>PERIOD</th><th>VENUE</th><th>TRADES</th><th>WON / LOST</th><th>NET RESULT</th></tr>
            <tr>
              <td>23 Jun &ndash; 29 Sep 2026<small>Q3 2026</small></td>
              <td>Centralized exchange, then Hyperliquid from 18 Sep</td>
              <td class="num">25</td><td class="num">10 / 15</td>
              <td class="num pos">+22.37%<small>max drawdown &minus;2.91%</small></td>
            </tr>
            <tr>
              <td>1 Oct &ndash; 15 Nov 2026</td>
              <td>Hyperliquid</td>
              <td class="num">15</td><td class="num">4 / 11</td>
              <td class="num pos">Positive<small>longest losing streak: 8</small></td>
            </tr>
          </table>
        </div>
        <p class="fine" style="margin-top:14px;color:var(--muted);font-size:13px;font-weight:300;">Net results include trading fees and exclude funding payments. Q3 drawdown measured on closed trades. Since launch: 40 closed trades, 14 won, 26 lost. That is how the model is designed to work: small losses, fewer but larger wins.</p>
        <div class="results-links">
          <a href="/notes/live-results/">Oct &ndash; Nov report &rarr;</a>
          <a href="/notes/performance-q3.html">Q3 2026 report &rarr;</a>
          <a href="/notes/by-design/">Why most trades lose &rarr;</a>
        </div>
      </section>

      <section class="split section-gap" id="model">
        <div>
          <p class="sec-label">03 — MODELS</p>
          <h2>Systematic models. Frozen and audited.</h2>
          <p class="lede">Every model goes live only after the same process: backtested on years of data, frozen at a version, then audited live against its backtest every month. New models are added only when they pass it.</p>
        </div>
        <div class="principles">
          <div>
            <strong>CURRENT MODEL</strong>
            <p>Trend v1.0.8: trend-following on BTC, ETH and SOL perpetuals, long and short, on hourly signals. Every position is protected by a stop placed on Hyperliquid. <a href="/notes/by-design/">How it works &rarr;</a></p>
          </div>
          <div>
            <strong>RISK</strong>
            <p>Drawdown is checked every hour, per account, against limits set in advance: review, then halve exposure, then stop new entries.</p>
          </div>
          <div>
            <strong>FEES</strong>
            <p>20% performance fee above the high-water mark, settled quarterly. No new profit, no fee. No setup or management fees.</p>
          </div>
          <div>
            <strong>TRANSPARENCY</strong>
            <p>Live results are published monthly, every closed trade included. Live is audited against the backtest each month. <a href="/notes/live-audit/">Latest audit &rarr;</a></p>
          </div>
        </div>
      </section>

      <section class="split section-gap" id="story">
        <div>
          <p class="sec-label">04 — WHY TRUSTALGO</p>
          <h2>Built by a trader, to replace the night alarms.</h2>
        </div>
        <div class="story">
          <p>TrustAlgo did not start as a product. It started in <strong>2020</strong>, with manual trading on centralized exchanges.</p>
          <p>Studying and testing strategies turned into a passion. Executing them by hand did not scale: positions had to be watched around the clock, with <strong>alarms set in the middle of the night</strong> just to close a trade.</p>
          <p>For the past <strong>year and a half</strong>, that work has gone into one goal: turning tested strategies into a system that executes them exactly as designed, day and night, without anyone having to be awake.</p>
          <p>TrustAlgo is that system, now open to a limited number of accounts.</p>
          <p class="sign">&mdash; THE FOUNDER</p>
        </div>
      </section>

      <section class="split section-gap" id="security">
        <div>
          <p class="sec-label">05 — SECURITY</p>
          <h2>What you authorize, and what happens to the key.</h2>
          <p class="lede">You authorize an API wallet, not your main wallet. Its key is never stored in plaintext. Here is what happens to it, step by step, from the moment you submit it.</p>
        </div>
        <div class="principles">
          <div>
            <strong>1. TRANSMISSION</strong>
            <p>The key travels over an encrypted HTTPS/TLS connection directly to the isolated onboarding service.</p>
          </div>
          <div>
            <strong>2. ENCRYPTION</strong>
            <p>As soon as it is validated, the key is encrypted in memory with authenticated symmetric encryption. It is never written to logs.</p>
          </div>
          <div>
            <strong>3. STORAGE</strong>
            <p>The database stores only the encrypted key. The master key needed to decrypt it is kept separately, outside the database.</p>
          </div>
          <div>
            <strong>4. EXECUTION</strong>
            <p>The key is decrypted in memory only by the process that sends orders to Hyperliquid, a moment before signing, and discarded right after.</p>
          </div>
        </div>
      </section>
      <section>
        <div class="scope">
          <article>
            <div class="idx" style="color:var(--accent-2)">YOU KEEP</div>
            <h3>Custody and control</h3>
            <ul>
              <li>Your main wallet and withdrawal rights</li>
              <li>Your USDC, on your Hyperliquid account</li>
              <li>The right to revoke the API wallet, at any time</li>
            </ul>
          </article>
          <article>
            <div class="idx" style="color:var(--accent)">TRUSTALGO DOES</div>
            <h3>Execution only</h3>
            <ul>
              <li>Opens and closes trades on BTC, ETH and SOL</li>
              <li>Places a stop on every position</li>
              <li>Reports every trade on Telegram</li>
            </ul>
          </article>
          <article class="never">
            <div class="idx" style="color:var(--accent)">TRUSTALGO CANNOT</div>
            <h3>Touch your funds</h3>
            <ul>
              <li>Withdraw or move your funds</li>
              <li>Trade on any venue other than Hyperliquid</li>
              <li>See or use your main wallet&rsquo;s key</li>
            </ul>
          </article>
        </div>
      </section>

      <section id="faq" class="section-gap">
        <p class="sec-label">06 — FAQ</p>
        <h2>Questions before you start.</h2>
        <div class="faq">
          <details>
            <summary>How much do I need to start?</summary>
            <p>At least 1,000 USDC on your Hyperliquid account. Smaller balances run into Hyperliquid&rsquo;s minimum order sizes on BTC, ETH and SOL.</p>
          </details>
          <details>
            <summary>What does it cost?</summary>
            <p>20% of new profits, calculated each quarter above your high-water mark: if your account is not above its previous peak, you pay nothing. Deposits and withdrawals are excluded from the calculation. There are no setup or management fees. Fees are paid in USDC, either through a smart-contract approval on Arbitrum or manually from the Telegram terminal.</p>
          </details>
          <details>
            <summary>Can I withdraw or stop at any time?</summary>
            <p>Yes. Your funds stay on your Hyperliquid account and only your main wallet can withdraw them. To stop, ask on Telegram to pause new trades, or revoke the API wallet on <a href="https://app.hyperliquid.xyz/API" target="_blank" rel="noopener">app.hyperliquid.xyz/API</a>. If you revoke it, any open position stays on your account and is yours to manage.</p>
          </details>
          <details>
            <summary>What losses should I expect?</summary>
            <p>Losses are part of the design. Most trades close at a small, predefined loss, and long losing streaks are normal. In backtests since 2021 the deepest drawdown of the full portfolio was about 27%, and stress tests show it can be much deeper. Only allocate capital you can afford to see fall. <a href="/notes/by-design/">What to expect, in numbers &rarr;</a></p>
          </details>
          <details>
            <summary>How much does each trade risk?</summary>
            <p>Position size is set by risk, not by conviction: each position risks roughly 1.5&ndash;2% of the capital allocated to that coin, defined by its stop. The default split is 50% BTC, 25% ETH, 25% SOL, the allocation the model was tested with. You can change it.</p>
          </details>
          <details>
            <summary>What will I see after joining?</summary>
            <p>A private Telegram terminal with your balance, open positions, trade history, a weekly report and your quarterly statement. It is available in English, Italian, Spanish and French.</p>
          </details>
          <details>
            <summary>Will other models be added?</summary>
            <p>Yes, but only models that pass the same process: years of backtests, a frozen version and monthly live audits. Each model&rsquo;s live results will be published separately.</p>
          </details>
          <details>
            <summary>Is my API key safe?</summary>
            <p>The API wallet can trade but cannot withdraw, and its key is encrypted on arrival and never stored in plaintext. <a href="#security">How the key is handled &rarr;</a></p>
          </details>
        </div>
      </section>

"""
tail=tail.replace('<p class="sec-label">06 — ONBOARDING</p>','<p class="sec-label">07 — GET STARTED</p>')
tail=tail.replace('<h2>Secure Node Provisioning.</h2>','<h2>Get started.</h2>')
old_lede='<p class="lede">Enter your entity or personal name and connect your Hyperliquid Agent credentials. Upon submission, a single-use cryptographic token will redirect you to Telegram to link your account and activate your client terminal.</p>'
assert old_lede in tail
tail=tail.replace(old_lede,'<p class="lede">Submit your main wallet address and your API wallet key. The key is encrypted on arrival, then you are redirected to Telegram to activate your account. First time? Follow the <a href="/setup/">setup guide</a>, or ask a question on <a href="https://t.me/TrustAlgo_Terminal_Bot">Telegram</a> before you start.</p>')
tail=tail.replace('placeholder="e.g. Mario Rossi / Alpha Quant S.r.l."','placeholder="e.g. Jane Smith / Alpha Capital Ltd"')
old_footer=tail[tail.index('<footer class="site">'):tail.index('</footer>')+len('</footer>')]
new_footer='''<footer class="site">
      <div>
        <strong>TrustAlgo</strong>
        <p>Systematic trading models on Hyperliquid. Non-custodial: your funds never leave your account.</p>
      </div>
      <div>
        <strong>Explore</strong>
        <p><a href="/notes/live-results/">Live results</a><br /><a href="/notes/">Notes</a><br /><a href="/setup/">Setup guide</a></p>
      </div>
      <div>
        <strong>Revoke</strong>
        <p>The API wallet can trade. It cannot withdraw. Remove it at any time on <a href="https://app.hyperliquid.xyz/API" target="_blank" rel="noopener">app.hyperliquid.xyz/API</a>.</p>
      </div>
      <div>
        <strong>Contact</strong>
        <p>Support runs on Telegram: <a href="https://t.me/TrustAlgo_Terminal_Bot">TrustAlgo Terminal</a>.</p>
      </div>
      <p class="risk">Trading perpetual futures can lose capital, including your entire deposit. Past performance, live or simulated, does not guarantee future results. This site is not investment advice, not a solicitation and not an offer of a managed account. You authorize the API wallet and you can revoke it.</p>
    </footer>'''
tail=tail.replace(old_footer,new_footer)
open(p,'w',encoding='utf-8').write(head+BODY+'      '+tail)
print('home ok')
