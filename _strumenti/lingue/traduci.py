#!/usr/bin/env python3
"""Crea le versioni IT / ES / FR delle pagine del sito a partire da quelle inglesi (che restano gli originali).

    python3 _strumenti/lingue/traduci.py            rigenera /it /es /fr e il selettore di lingua
    python3 _strumenti/lingue/traduci.py --testi    elenca i testi inglesi senza traduzione

Testi in it.json, es.json, fr.json: {testo inglese: traduzione}. I tag dentro un testo diventano <1>...</1>, <2/>.
Se un testo inglese cambia e la traduzione manca, lo script si ferma e lo elenca: niente pagine tradotte a meta'.
Non modificare a mano i file in /it /es /fr: verrebbero riscritti."""
import json, os, re, sys
QUI = os.path.dirname(os.path.abspath(__file__)); SITO = os.path.dirname(os.path.dirname(QUI))
PAGINE = {'index.html': '/', 'connect/index.html': '/connect/', 'start/index.html': '/start/', 'setup/index.html': '/setup/',
          'guide/index.html': '/guide/', 'official/index.html': '/official/', 'billing.html': '/billing.html',
          'privacy/index.html': '/privacy/', 'about/index.html': '/about/', 'notes/index.html': '/notes/', 'notes/november-2026/index.html': '/notes/november-2026/',
          'notes/live-results/index.html': '/notes/live-results/', 'notes/live-audit/index.html': '/notes/live-audit/',
          'notes/by-design/index.html': '/notes/by-design/', 'notes/range-models/index.html': '/notes/range-models/',
          'notes/api-wallet.html': '/notes/api-wallet.html', 'notes/performance-q3.html': '/notes/performance-q3.html'}
LINGUE = {'en': ('EN', 'English'), 'it': ('IT', 'Italiano'), 'es': ('ES', 'Español'), 'fr': ('FR', 'Français')}
LOC = {'en': 'en_US', 'it': 'it_IT', 'es': 'es_ES', 'fr': 'fr_FR'}
ETICHETTA = {'en': 'Language', 'it': 'Lingua', 'es': 'Idioma', 'fr': 'Langue'}
INLINE = {'a', 'strong', 'em', 'b', 'code', 'br', 'small', 'span'}
UGUALI = re.compile(r'^(?:[^A-Za-z]*|TRUSTALGO|TrustAlgo|WALLET|HYPERLIQUID|USDC|ARBITRUM|GAS|FAQ|X|TELEGRAM|/\w+|v1\.1 TREND \+ RANGE|\[RISK PROTOCOL\].*)$', re.S)
NUMERO = re.compile(r'^[^A-Za-z]*\d\.\d+[^A-Za-z]*$')   # +0.6% diventa +0,6%
CSS = ('header,.top{position:relative;z-index:20!important}.top .hdr-r{margin-left:auto}'
       '.lang{position:relative;font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.08em}'
       '.lang summary{cursor:pointer;list-style:none;padding:8px 10px;border:1px solid rgba(121,184,184,.28);color:#c8e6e4;white-space:nowrap}'
       '.lang summary::-webkit-details-marker{display:none}.lang summary:after{content:" \\25BE"}'
       '.lang div{position:absolute;right:0;top:calc(100% + 6px);z-index:50;background:#0c1114;border:1px solid rgba(121,184,184,.28);min-width:140px}'
       '.lang div a{display:block;padding:12px 14px;color:#c3cbcf!important;text-decoration:none;font-size:13px;letter-spacing:.02em}'
       '.lang div a:hover,.lang div a[aria-current]{background:#1b3335;color:#e8ecef!important}'
       '.hdr-r{display:flex;align-items:center;gap:14px}@media(max-width:640px){.hdr-r .back,.hdr-r .nav a[href$="/"]:only-child{display:none}header nav{gap:10px!important}header .brand{gap:8px!important}.brand-name{letter-spacing:.1em!important;font-size:12px!important}.brand .mark{width:44px!important;height:44px!important}.nav-cta{text-align:center}table.cmd td:first-child{white-space:normal!important;width:34%!important;overflow-wrap:anywhere}}')
# Scelta della lingua: vale quella scelta dal visitatore, altrimenti quella del browser. Solo dalle pagine inglesi.
VAI = ("<script>/*lingua*/(function(){var d=document.documentElement.lang,q=/[?&]lang=en(&|$)/.test(location.search),s=null;"
       "try{if(q)localStorage.setItem('ta_lang','en');s=localStorage.getItem('ta_lang')}catch(e){}"
       "if(d!=='en'||q||/[?&]renew=1/.test(location.search))return;var l=(s||(navigator.language||'en')).slice(0,2).toLowerCase();"
       "if(l==='it'||l==='es'||l==='fr')location.replace('/'+l+location.pathname.replace(/index\\.html$/,'')+location.search+location.hash)})()</script>")


def url(p, l):
    return PAGINE[p] if l == 'en' else '/' + l + PAGINE[p]


def pulisci(s):
    s = re.sub(r'<!--L-->.*?<!--/L-->', '', s, flags=re.S)
    return s


def selettore(p, l):
    v = ''.join(f'<a href="{url(p, k)}{"?lang=en" if k == "en" else ""}" hreflang="{k}" lang="{k}"'
                + (' aria-current="true"' if k == l else '')
                + f''' onclick="try{{localStorage.setItem('ta_lang','{k}')}}catch(e){{}};this.search=(location.search.replace(/[?&]lang=[a-z]+/,'').replace(/^&/,'?')+{"'&lang=en'" if k == "en" else "''"}).replace(/^&/,'?');this.hash=location.hash">{n[1]}</a>'''
                for k, n in LINGUE.items())
    return f'<!--L--><details class="lang"><summary aria-label="{ETICHETTA[l]}">{LINGUE[l][0]}</summary><div>{v}</div></details><!--/L-->'


def decora(s, p, l):
    """Selettore, collegamenti tra le lingue e scelta automatica (uguale per originali e traduzioni)."""
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="https://trustalgo.co{url(p, k)}">' for k in LINGUE)
    alt += f'<link rel="alternate" hreflang="x-default" href="https://trustalgo.co{url(p, "en")}">'
    if 'rel="canonical"' not in s:
        alt = f'<link rel="canonical" href="https://trustalgo.co{url(p, l)}">' + alt
    testa = f'<!--L-->{VAI if l == "en" else ""}{alt}<style>{CSS}</style>\n<!--/L-->'
    s = s.replace('</head>', testa + '</head>', 1)
    sel = selettore(p, l)
    if p == 'index.html':
        s = s.replace('<a class="nav-cta"', sel + '<a class="nav-cta"', 1)
    elif p == 'billing.html':
        s = s.replace('id="mainContainer">', 'id="mainContainer"><!--L--><div style="position:absolute;top:14px;right:14px"><!--/L-->' + sel + '<!--L--></div><!--/L-->', 1)
    elif '<nav class="nav">' in s:
        s = re.sub(r'(<nav class="nav">.*?</nav>)', lambda m: '<!--L--><span class="hdr-r"><!--/L-->' + m.group(1) + sel + '<!--L--></span><!--/L-->', s, count=1, flags=re.S)
    else:
        s = re.sub(r'(<a class="back".*?</a>)', lambda m: '<!--L--><span class="hdr-r"><!--/L-->' + m.group(1) + sel + '<!--L--></span><!--/L-->', s, count=1)
    assert sel in s, p
    return s


def pezzi(s):
    """Divide l'HTML in [fuori, testo, fuori, testo...]: testo = sequenza di parole e tag in linea."""
    out, i = [], 0
    toks = re.split(r'(<script.*?</script>|<style.*?</style>|<!--.*?-->|<[^>]+>)', s, flags=re.S)
    corr = []
    def chiudi():
        nonlocal corr
        # tag aperti e chiusi fuori posto ai bordi tornano fuori dal testo
        if any(re.search(r'\w', t) for t in corr if not t.startswith('<')):
            out.append(('T', corr))
        else:
            out.append(('X', corr))
        corr = []
    for t in toks:
        m = re.match(r'</?([a-zA-Z0-9]+)', t)
        inl = not t.startswith('<') or (m and m.group(1).lower() in INLINE)
        if inl:
            corr.append(t)
        else:
            chiudi(); out.append(('X', [t]))
    chiudi()
    return out


def unita(corr):
    """(prima, chiave, tag, dopo): spazi e tag che avvolgono tutto restano fuori; dentro, i tag diventano <n>."""
    a, b = 0, len(corr)
    vuoto = lambda t: not t.strip()
    while True:
        while a < b and vuoto(corr[a]): a += 1
        while b > a and vuoto(corr[b - 1]): b -= 1
        if a < b and corr[a].startswith('<'):
            if corr[a].startswith('</') or corr[a].startswith('<br'): a += 1; continue
            liv = 0
            for k in range(a, b):
                t = corr[k]
                if t.startswith('</'): liv -= 1
                elif t.startswith('<') and not t.startswith('<br'): liv += 1
                if liv == 0: break
            if liv != 0: a += 1; continue            # si apre qui e si chiude fuori
            if k == b - 1: a += 1; b -= 1; continue  # avvolge tutto
        if b > a and corr[b - 1].startswith('<br'): b -= 1; continue
        if b > a and corr[b - 1].startswith('</'):
            liv = 0
            for k in range(b - 1, a - 1, -1):
                t = corr[k]
                if t.startswith('</'): liv += 1
                elif t.startswith('<') and not t.startswith('<br'): liv -= 1
                if liv == 0: break
            if liv != 0: b -= 1; continue
        break
    tag, pila, k, n = {}, [], [], 0
    pezzo = corr[a:b]; coppia = {}
    for i, t in enumerate(pezzo):                    # coppie apertura/chiusura; quelli spaiati diventano <n/>
        if t.startswith('</'):
            if pila: coppia[pila.pop()] = i
        elif t.startswith('<') and not t.startswith('<br'): pila.append(i)
    chiusura = {v: u for u, v in coppia.items()}; num = {}
    for i, t in enumerate(pezzo):
        if not t.startswith('<'): k.append(t)
        elif i in chiusura: x = f'</{num[chiusura[i]]}>'; tag[x] = t; k.append(x)
        else:
            n += 1; num[i] = n; x = f'<{n}>' if i in coppia else f'<{n}/>'; tag[x] = t; k.append(x)
    k = ''.join(k); pre = re.match(r'\s*', k).group(0); post = re.search(r'\s*$', k).group(0)
    return ''.join(corr[:a]) + pre, re.sub(r'\s+', ' ', k.strip()), tag, post + ''.join(corr[b:])


ATTR = re.compile(r'(<meta (?:name="(?:description|twitter:title|twitter:description)"|property="og:(?:title|description)") content="|aria-label="|placeholder="|alt="(?=Equity))([^"]*)(")')


def js_testi(s):
    out = []
    for blocco in re.findall(r'<script>(.*?)</script>', s, flags=re.S):
        if 'L10N' in blocco:
            out += re.findall(r"\bt\('([^']+)'", blocco) + re.findall(r'\bt\("([^"]+)"', blocco)
            out += re.findall(r"new Error\('([^']+)'\)", blocco)
            for riga in re.findall(r"say\('[^']+', (.*)", blocco):
                out += [x for x in re.findall(r"'([^']{6,})'", riga) if ' ' in x or x.endswith('.')]
    return [x for x in dict.fromkeys(out) if x != 'invalid key' and ' + ' not in x]


SERVER = ["Invalid client name format.", "Invalid Ethereum/Hyperliquid wallet address.", "Invalid Agent Private Key format (must be 64 hex chars).",
          "Cryptographically invalid private key.", "Too many attempts. Please wait 60 seconds before retrying.",
          "This is the key of a main wallet, not of an API wallet. Never share it. Create an API wallet on app.hyperliquid.xyz/API and use that key.",
          "This API wallet is not authorized on that account. Authorize it on app.hyperliquid.xyz/API, then retry.",
          "Hyperliquid is not reachable right now. Nothing was saved. Try again in a few minutes.",
          "Many requests at this moment. Nothing was saved. Try again in one minute.",
          "Invalid Hyperliquid API credentials or wallet not connected.", "This wallet is not registered. Connect the main wallet you registered with.",
          "Internal server error during node registration."]


def testi(s, p):
    t = []
    for k, c in pezzi(s):
        if k == 'T':
            u = unita(c)[1]
            if not UGUALI.match(u): t.append(u)
        else:
            t += [v for _, v, _ in ATTR.findall(''.join(c))]
    return t + js_testi(s) + (SERVER if p.startswith('connect') else [])


def traduci(s, p, l, D):
    manca = []
    def tr(x):
        if x in D: return D[x]
        if NUMERO.match(x): return re.sub(r'(?<=\d)\.(?=\d)', ',', x)
        if not UGUALI.match(x): manca.append(x)
        return x
    out = []
    for k, c in pezzi(s):
        if k == 'X':
            out.append(ATTR.sub(lambda m: m.group(1) + tr(m.group(2)) + m.group(3), ''.join(c))); continue
        pre, u, tag, post = unita(c); v = tr(u)
        if v == u: out.append(''.join(c)); continue   # invariato: anche spazi e a capo
        segni = lambda z: sorted(re.findall(r'</?\d+/?>', z))
        assert segni(u) == segni(v), (l, u, v)
        for a, b in tag.items(): v = v.replace(a, b)
        out.append(pre + v + post)
    r = ''.join(out)
    js = {x: tr(x) for x in js_testi(s) + (SERVER if p.startswith('connect') else [])}
    r = re.sub(r'const L10N = \{\};[^\n]*', lambda m: 'const L10N = ' + json.dumps(js, ensure_ascii=False).replace('</', '<\\/') + ';', r)
    if manca:
        raise SystemExit(f'{l} {p}: mancano {len(manca)} traduzioni:\n' + '\n'.join(manca))
    r = r.replace('<html lang="en">', f'<html lang="{l}">', 1)
    # collegamenti interni verso le pagine tradotte
    for q in PAGINE.values():
        r = re.sub(r'href="(?:https://trustalgo\.co)?' + re.escape(q) + r'(?=["#?])', f'href="/{l}{q}', r)
    r = r.replace('href="https://trustalgo.co"', f'href="/{l}/"')
    r = r.replace('/dapp/trustalgo.co/', f'/dapp/trustalgo.co/{l}/').replace('trustalgo.co%2Fbilling.html', f'trustalgo.co%2F{l}%2Fbilling.html').replace('"https://trustalgo.co/billing.html"', f'"https://trustalgo.co/{l}/billing.html"')
    r = re.sub(r'(<link rel="canonical" href=")[^"]*', rf'\g<1>https://trustalgo.co{url(p, l)}', r)
    r = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>https://trustalgo.co{url(p, l)}', r)
    r = r.replace('<meta property="og:type"', f'<meta property="og:locale" content="{LOC[l]}"><meta property="og:type"', 1)
    return r


def main():
    leggi = lambda f: open(os.path.join(SITO, f), encoding='utf-8').read()
    puliti = {p: pulisci(leggi(p)) for p in PAGINE}
    D = {l: json.load(open(os.path.join(QUI, l + '.json'), encoding='utf-8')) if os.path.exists(os.path.join(QUI, l + '.json')) else {} for l in ('it', 'es', 'fr')}
    if '--testi' in sys.argv:
        tutti = list(dict.fromkeys(x for p, s in puliti.items() for x in testi(s, p)))
        for l in D: print(l, 'mancano', sum(x not in D[l] for x in tutti), 'su', len(tutti))
        for i, x in enumerate(tutti): 
            if any(x not in D[l] for l in D): print(f'{i}\t{x}')
        return
    nuovi = {}
    for p, s in puliti.items():
        nuovi[p] = decora(s, p, 'en')
        for l in D: nuovi[f'{l}/{p}'] = decora(traduci(s, p, l, D[l]), p, l)
    for f, s in nuovi.items():
        os.makedirs(os.path.dirname(os.path.join(SITO, f)) or '.', exist_ok=True)
        open(os.path.join(SITO, f), 'w', encoding='utf-8').write(s)
    usati = {x for p, s in puliti.items() for x in testi(s, p)}
    vecchi = set(D['it']) - usati
    print('Pagine scritte:', len(nuovi), '| traduzioni non piu\' usate:', len(vecchi))
    if '--pulisci' in sys.argv:
        for l in D: json.dump({k: v for k, v in D[l].items() if k in usati}, open(os.path.join(QUI, l + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


if __name__ == '__main__':
    main()
