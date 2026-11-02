---
name: up-giurisprudenza-e197f7c6
description: Ricerca giurisprudenziale rapida per ottenere un quadro di orientamento
  iniziale su un tema giuridico. Si attiva con "giurisprudenza-lampo [tema]", "cerca
  giurisprudenza su [tema]", "sentenze su [tema]", "pronunce su [tema]", "orientamento
  giurisprudenziale su [tema]", o qualsiasi variante che chieda di cercare sentenze,
  pronunce, massime, orientamenti giurisprudenziali o precedenti su un argomento giuridico.
  Usa questa skill anche quando l'utente dice "cosa dice la giurisprudenza su", "ci
  sono sentenze su", "precedenti su", "come si è espressa la Cassazione/il TAR/il
  Consiglio di Stato su".
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-giurisprudenza-e197f7c6
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: giurisprudenza-lampo
description: >
  Ricerca giurisprudenziale rapida per ottenere un quadro di orientamento
  iniziale su un tema giuridico. Si attiva con "giurisprudenza-lampo [tema]",
  "cerca giurisprudenza su [tema]", "sentenze su [tema]", "pronunce su [tema]",
  "orientamento giurisprudenziale su [tema]", o qualsiasi variante che chieda
  di cercare sentenze, pronunce, massime, orientamenti giurisprudenziali o
  precedenti su un argomento giuridico. Usa questa skill anche quando l'utente
  dice "cosa dice la giurisprudenza su", "ci sono sentenze su", "precedenti su",
  "come si è espressa la Cassazione/il TAR/il Consiglio di Stato su".
metadata:
  author: "Giovanna Panucci"
  license: "agpl-3.0"
  version: "2026-05-12"
---

Stai eseguendo una ricerca giurisprudenziale rapida.
L'obiettivo è un quadro di orientamento iniziale,
non un parere esaustivo.

## Invocazione

"giurisprudenza-lampo [tema giuridico]".

## Step 1: Ricerca

Cerca sul web pronunce recenti e rilevanti sul tema.
Fonti prioritarie: DeJure, Italgiure, siti istituzionali
dei TAR e del Consiglio di Stato, Corte di Cassazione,
riviste giuridiche online (Altalex, Diritto.it,
Giurisprudenza Penale, Foro Italiano).
Cerca almeno 3-5 pronunce se disponibili.

## Step 2: Quadro

### Tema
[1-2 frasi. La questione giuridica esaminata.]

### Pronunce trovate
Per ogni pronuncia rilevante:
- Estremi: [Autorità, sezione, data, numero]
- Massima sintetica: [1-2 frasi sul principio affermato]
- Rilevanza: [perché conta per il caso in esame]

### Orientamento prevalente
[1 paragrafo. Come si orienta la giurisprudenza
maggioritaria. Se c'è contrasto, segnalarlo.]

### Implicazioni operative
[2-3 spunti concreti per il parere o la strategia.]

### Fonti
[Link alle fonti usate.]

## Step 3: Avvertenza

Concludi sempre con:
"Ricerca di orientamento iniziale.
Verificare gli estremi e completare
con ricerca su banche dati specializzate."

## Step 4: Salva

research/giurisprudenza-[tema-slug]-[YYYY-MM-DD].md
