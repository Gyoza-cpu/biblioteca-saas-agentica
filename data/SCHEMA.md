# Schema dei dati

Ogni file è in formato JSONL (un oggetto JSON per riga) con codifica UTF-8. Gli ID sono stabili: non vanno rinumerati, ma si possono deprecare.

## wbs.jsonl (686 righe, una per elemento L4)
| Campo | Tipo | Valori |
|---|---|---|
| id | string | `fase.ambito.l3.l4`, es. `3.2.4.1` |
| fase, ambito, l3 | string | etichetta con il numero, es. `3 Build con AI` |
| elemento | string | nome dell'L4 |
| tipo | enum | decisione, azione, controllo, artefatto |
| criterio | string | criterio di completamento binario |
| irreversibilita | enum | alta, media, bassa |
| applicabilita | enum | sempre, b2b, b2c, ai, regolato, enterprise, post_pmf, team, multi_paese, ugc |
| esecutore | enum | umano, agente, umano_agente |
| riferimento | string o null | standard o norma |

## library.jsonl (600 righe)
| Campo | Tipo | Note |
|---|---|---|
| id | string | `Lnnn` per gli asset esterni, `Cnn` per quelli da creare; da `L301` in poi vengono dalla ricerca di dicembre 2026 |
| nome, tipo, uso, accesso, fonte, evidenza, link | string | `evidenza` porta il tag di tier |
| strato | int | 1 Pensiero, 2 Regole, 3 Struttura, 4 Strumenti, 5 Esecuzione agentica, 6 Superficie |
| radar | enum | Adopt, Trial, Assess, Hold (il Caution del Radar Thoughtworks è mappato su Hold) |
| provenienza | enum | Adottare, Adattare, Creare |
| fasi | int[] | fasi in cui l'asset serve |
| pacchetto | string o null | repository o plugin che lo contiene |
| origine | enum | biblioteca_v1, ricerca_2026_12 |
| l4_collegati | int | conteggio derivato da links.jsonl |

## links.jsonl (2.232 righe)
`{"asset": "L089", "l4": "2.3.3.2"}`: relazione molti-a-molti.

## picks.jsonl (1.802 righe)
`l4`, `rank` (da 1 a 3), `asset` (ID oppure `GAP`), `nome`, `strato`, `tipo`, `radar`, `perche` (massimo 20 parole), `evidenza`, `link`.

## revisions.jsonl
Revisioni proposte e non ancora applicate: `tipo`, `asset`, `nome`, `modifica`, `motivo`, `stato` (Applicata, Da decidere, Da confermare, Proposta).

## usage.jsonl (log d'uso, alimenta KR4)
`{"data": "2027-01-20", "progetto": "commercialista-digitale", "l4": "5.3.4.1", "asset": "L143", "esito": "ok|parziale|fallito", "nota": "...", "evidenza": "link o percorso"}`
Un asset passa ad Adopt solo se ha almeno una riga con esito `ok`.

## Invarianti (controllate da `wbs.py validate`)
- Gli ID L4 e gli ID degli asset sono unici.
- Ogni L4 ha un pick di rango 1.
- Ogni collegamento e ogni pick puntano a ID esistenti.
- Radar, strato, applicabilità e irreversibilità hanno solo valori ammessi.
