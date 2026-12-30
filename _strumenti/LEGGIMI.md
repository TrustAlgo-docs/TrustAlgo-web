# Strumenti del sito (non pubblicati)

GitHub Pages non pubblica le cartelle che iniziano con "_": questi file restano solo nel repository e nei backup.

- `card/card_pro.html` + `render_pro.py`: card dei link (2400x1260) per X e Telegram. In `render_pro.py` ogni pagina ha titolo e 4 dati; si renderizza con Playwright + Chrome. Le immagini vanno in `/og/<nome>-vN.jpg` (nome nuovo a ogni modifica, X tiene in cache le vecchie).
- `card/card_og.html` + `render_og3.py`: versione precedente delle card (senza barra dati).
- `pagine/build*.py`: generatori delle note (`notes/...`), `home.py`, `setup.py`, `start.py`, `pages2.py`: generatori di home e guide.
  I percorsi dentro gli script puntano alla cartella di lavoro usata per crearli: vanno adattati prima di rilanciarli.

## Lingue (IT / ES / FR)

Le pagine inglesi sono gli originali. Quelle in `/it`, `/es`, `/fr` si creano da sole: non modificarle a mano.

1. Modifica la pagina inglese (home, connect, start, setup, guide, official, billing, privacy, note e report; elenco in `PAGINE` di traduci.py). Una nota nuova va aggiunta li'.
2. Aggiorna le frasi cambiate in `_strumenti/lingue/it.json`, `es.json`, `fr.json` (`python3 _strumenti/lingue/traduci.py --testi` elenca quelle mancanti).
3. Lancia `python3 _strumenti/lingue/traduci.py`: riscrive tutte le lingue. Se manca una traduzione si ferma e la elenca.

Il visitatore vede la lingua del browser finche' non ne sceglie una dal menu. Tutte le pagine sono in quattro lingue. I caratteri stanno in `assets/fonts`: non rimettere Google Fonts (vedrebbe l'IP dei visitatori).
