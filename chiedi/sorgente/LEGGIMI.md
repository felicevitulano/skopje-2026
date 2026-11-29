# Sorgente dell'assistente "Chiedi alla guida"

- `chiedi.py` — estrae il testo degli otto capitoli da `guida/capitoli/*/capitolo.html` e lo incorpora
  nel modello. Si lancia dalla cartella del progetto: `python3 guida/strumenti/chiedi.py`.
- `chiedi-modello.html` — la pagina: interfaccia, istruzioni per l'assistente, chiamata a Claude.
- `chiedi-alla-guida.html` — il risultato, cioè quello che viene pubblicato come artefatto Claude.

## Perché è un artefatto e non una pagina di questo sito

La pagina interroga Claude. Per farlo da un sito pubblico servirebbe una chiave API dentro il codice,
che chiunque potrebbe leggere e usare. Un artefatto Claude chiama Claude per conto di chi lo apre,
senza nessuna chiave: per questo vive su claude.ai e non qui.

La conseguenza è che funziona solo per chi ha un account Claude: è lo strumento personale di Felice,
non del gruppo. Per tutti e sei c'è la guida completa.

## Rigenerarlo dopo una modifica alla guida

1. `python3 guida/strumenti/chiedi.py`
2. ripubblicare `chiedi-alla-guida.html` come artefatto, **sullo stesso indirizzo** (altrimenti cambia il link)
3. `cp` dei tre file qui dentro e commit

Il testo incorporato è ~81.500 caratteri, circa 20.000 token: entra tutto in una sola domanda,
quindi ogni risposta vede la guida intera.
