# Altri wallet (WalletConnect)

`assets/wc/` si genera da `wc.js`:

    npm i @walletconnect/ethereum-provider@2.26.2 esbuild
    npx esbuild wc.js --bundle --minify --format=esm --splitting --outdir=<sito>/assets/wc --chunk-names=c-[hash] --define:global=globalThis --legal-comments=linked

Il Project ID e' in `connect/index.html` (`WC_ID`): e' pubblico, vale solo per i domini consentiti su dashboard.walletconnect.com.
`WC_ON = true` dal 30/12/2026: pulsante per tutti. `false` lo toglie e rimette "copia il link".
