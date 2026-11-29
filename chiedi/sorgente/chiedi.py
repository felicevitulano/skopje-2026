#!/usr/bin/env python3
"""Genera "Chiedi alla guida": una pagina che risponde a domande sul viaggio.

Uso: python3 guida/strumenti/chiedi.py

Prende il testo dei capitoli e lo incorpora nella pagina. Sono ~80.000 caratteri,
circa 20.000 token: entrano tutti in una richiesta, quindi ogni domanda vede la guida
intera e non serve nessuna ricerca per pezzi, che sbaglierebbe proprio sulle domande
trasversali ("cosa è aperto lunedì?").

La pagina si pubblica come artefatto Claude con capabilities {sample:{}}: è l'unico modo
per interrogare Claude senza mettere una chiave API dentro un sito pubblico.
"""
import html as H
import json
import pathlib
import re

GUIDA = pathlib.Path(__file__).resolve().parents[1]
DEST = GUIDA.parent / "chiedi-alla-guida.html"

def testo(cid):
    f = GUIDA / "capitoli" / cid / "capitolo.html"
    s = re.sub(r"<!--.*?-->", "", f.read_text(), flags=re.S)
    # i rimandi "a p. {p:...}" vanno tolti INTERI: lasciando solo il segnaposto resterebbe
    # un monco tipo "la storia completa è a p. ." che l'assistente ripeterebbe nelle risposte
    s = re.sub(r"\s*(?:→\s*)?(?:a |vedi )?p\.\s*\{(?:\+\d+|p:[\w-]+\+\d+)\}", "", s)
    s = re.sub(r"\{\{[a-z]+\}\}|\{\+\d+\}|\{p:[\w-]+\+\d+\}", "", s)
    s = re.sub(r"<section[^>]*>", "\n\n", s)
    s = re.sub(r"</(h2|h3|h4|p|li|dt|dd)>", "\n", s)
    s = re.sub(r"<dt>", "\n• ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n\s*\n+", "\n\n", s)
    return s.strip()

libro = json.loads((GUIDA / "libro.json").read_text())["capitoli"]
capitoli = []
for c in libro:
    if not (GUIDA / "capitoli" / c["id"] / "capitolo.html").exists():
        continue
    t = testo(c["id"])
    if len(t) < 200:
        continue
    capitoli.append({"titolo": c["titolo"], "parte": c["parte"], "testo": t})

dati = json.dumps(capitoli, ensure_ascii=False).replace("<", "\\u003c")
modello = (GUIDA / "strumenti" / "chiedi-modello.html").read_text()
DEST.write_text(modello.replace("__GUIDA__", dati))
n = sum(len(c["testo"]) for c in capitoli)
print(f"{DEST}  ·  {len(capitoli)} capitoli  ·  {n:,} caratteri (~{n//4:,} token per domanda)")
