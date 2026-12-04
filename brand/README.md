<p align="center"><img src="png/ledino-orizzontale-scuro.png" width="420" alt="Logo di Ledino"></p>

# Brand di Ledino

Tutto quello che serve per usare il marchio: nome, mascotte, colori, font e
tutte le versioni del logo. I file in `logo/` e `png/` si rigenerano con

```
python tool/make_logo.py        # serve fonttools: pip install fonttools
```

che aggiorna anche favicon, cover e `icona.ico` del progetto. La griglia del
logo esiste in un solo posto, `GRID` in `tool/make_logo.py`: per cambiare il
logo si cambia quella e si rilancia lo script.

## Nome

**Ledino**, sempre con l'iniziale maiuscola nel testo. Nel logotipo è tutto
minuscolo: `ledino`. Il vecchio nome "Ledino Claw'd Monitor" non si usa più.
Quando serve spiegare cos'è: *Ledino, il monitor a LED per le sessioni di
Claude Code*.

## La mascotte

È Clawd, la mascotte di Claude Code, a pixel pieni, con due tratti suoi:
un'antenna con un LED in cima e una bocca sorridente.

```
.......***.......   palla dell'antenna, 5 px: è il LED
......*+***......   + = riflesso
......*****......
......*****......
.......***.......
........#........   stelo, 1 px
........#........
........#........
..#############..   testa larga 13
..#############..
..###.#####.###..   occhi 1×2
#####.#####.#####   chele, 2 px per lato
#################
..####ooooo####..   bocca: 5 sopra, 3 sotto
..#####ooo#####..
..#############..
...#.#.....#.#...   zampe
...#.#.....#.#...
```

Regole della griglia:

- è larga 17 pixel e alta 18;
- tutto è centrato sulla colonna 8 (palla, stelo, bocca), e ogni riga è
  simmetrica (lo script si ferma se non lo è);
- l'unico pixel fuori asse è il riflesso sulla palla.

## Colori

| Ruolo | Hex | Uso |
|---|---|---|
| Corpo | `#d97757` | corpo, chele, zampe, stelo |
| LED antenna | `#ff8a4c` | palla dell'antenna, un tono più acceso del corpo |
| Riflesso | `#ffd2b8` | un pixel sulla palla |
| Bocca | `#f5ece1` | bocca |
| Occhi | `#18161a` | occhi, anche sulle versioni trasparenti |
| Fondo | `#17121a` | tessera dell'icona, cover, fondo scuro |
| Testo su scuro | `#f1ece4` | logotipo su fondo scuro |
| Testo su chiaro | `#17121a` | logotipo su fondo chiaro |
| Carta | `#f5f1ea` | fondo chiaro delle versioni PNG |

Il pannello usa in più i colori di stato: giallo (lavora), arancio (aspetta),
verde (finito). Sono colori dell'interfaccia, non del marchio.

## Font

**Space Grotesk**, nella cartella `font/`, con licenza SIL Open Font
License (`font/OFL.txt`).

- Logotipo: Bold (700), con spaziatura tra le lettere -0.03em. Nei file SVG è
  già convertito in tracciati, quindi non serve avere il font installato.
- Testi: Regular (400) e Medium (500). Il file variabile
  `SpaceGrotesk-Variable.ttf` copre i pesi da 300 a 700.

## Versioni del logo

| File | Cosa | Quando |
|---|---|---|
| `logo/ledino-icona.svg` | mascotte su tessera scura arrotondata | favicon, icona dell'app, avatar |
| `logo/ledino-mascotte.svg` | solo mascotte, fondo trasparente | su sfondi propri, adesivi, pagine |
| `logo/ledino-led.svg` | mascotte a LED tondi con bagliore | cover, illustrazioni grandi |
| `logo/ledino-orizzontale-su-scuro.svg` | mascotte e logotipo chiaro | header e banner scuri |
| `logo/ledino-orizzontale-su-chiaro.svg` | mascotte e logotipo scuro | documenti e pagine chiare |
| `logo/ledino-scritta-su-scuro.svg` | solo logotipo chiaro | quando la mascotte è già vicina |
| `logo/ledino-scritta-su-chiaro.svg` | solo logotipo scuro | come sopra, su fondo chiaro |

Le versioni PNG sono in `png/`:

- l'icona a 16, 32, 64, 256, 512 e 1024 px;
- la mascotte a 510 px, ingrandita senza sfumature;
- il logo orizzontale su fondo scuro, su fondo chiaro e trasparente nelle due
  varianti di colore.

L'icona dell'app (`icona.ico`) sta nella cartella principale del progetto.

## Come usarlo

- **Composizione orizzontale**: nel logo orizzontale la "l" va dalla cima
  della testa alla base dei piedi. Se ricomponi a mano, tieni la stessa
  proporzione.
- **Spazio libero**: attorno al logo lascia almeno la larghezza della palla
  dell'antenna (5 pixel della griglia).
- **Misure minime**:
  - icona da 16 px; sotto i 32 l'antenna si legge poco, quindi meglio 32 o più;
  - logo orizzontale largo almeno 120 px.
- **Ingrandimenti**: la mascotte si ingrandisce solo per multipli interi, a
  pixel netti, senza sfocature né angoli arrotondati sui pixel.
- **Cosa non fare**: non cambiare i colori della mascotte, non ruotarla e non
  aggiungere ombre o contorni. Il colore di stato (giallo, arancio, verde)
  appartiene al pannello, non al logo.

## Archivio ed esplorazioni

- `v1/`: logo, cover e icona della prima versione, con il loro generatore
  (`python brand/v1/make_icon.py` scrive solo in quella cartella).
- Le 6 direzioni esplorate per il logo v2 (la scelta è la 06) sono sulla
  canvas
  [Ledino — direzioni logo](https://claude.ai/artifact/VJicq2YtKBd8xUwqszfznj) (privata).

## Crediti

Clawd è la mascotte di Claude Code (Anthropic); questa versione con antenna e
bocca è disegnata da zero. Space Grotesk è di Florian Karsten e degli autori
del progetto Space Grotesk (SIL OFL 1.1).
