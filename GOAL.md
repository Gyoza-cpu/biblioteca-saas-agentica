# Goal (proposta del 4 dicembre 2026, da confermare con Matteo)

**Entro il 31 marzo 2027 la biblioteca guida, attraverso un agente, un progetto reale dall'idea al primo rilascio, e ogni asset in Adopt poggia su un uso documentato.**
Il progetto pilota è il "commercialista digitale" per la partita IVA forfettaria.

## Key result
| ID | Key result | Misura | Scadenza |
|---|---|---|---|
| KR1 | Un agente esterno usa la biblioteca senza aiuto | Almeno 18 domande su 20 in `evals/` risolte correttamente, sia da Claude Code sia da Codex, con solo AGENTS.md più la CLI. Contesto iniziale (AGENTS.md più GOAL.md) sotto le 2.000 parole | 15/1/2027 (cancello: prima di KR2) |
| KR2 | Il pilota segue la WBS | Piano istanziato con `profile`. Almeno l'80% degli L4 applicabili chiusi come Fatto, oppure Non applicabile con motivo | 31/3/2027 |
| KR3 | La biblioteca migliora un passo alla volta | Almeno 6 cicli di `improvement-loop` chiusi, con evidenza e riga nel CHANGELOG | 31/3/2027 |
| KR4 | Il radar diventa evidenza | Nessun asset promosso ad Adopt senza almeno una riga in `data/usage.jsonl`. Ogni Adopt usato nel pilota ha la sua riga | continuo |

## Non-obiettivi
- Scomporre la WBS fino al livello L5.
- Rifare la ricerca sull'intera mappa prima che KR1 sia raggiunto.
- Costruire un server MCP prima che la CLI si dimostri insufficiente.
- Automatizzare gli elementi irreversibili o legali: lì l'agente prepara e decide una persona.

## Guardrail e criterio di stop
- Budget: un ciclo agentico non consuma più di un terzo della quota di 5 ore. Parallelismo massimo: 3 agenti.
- Stop: se al 28/2/2027 il pilota ha usato meno del 30% dei pick di rango 1 applicabili, la biblioteca si riduce al profilo del pilota e il resto passa in archivio.
- Ogni ciclo si chiude con una riga in `audit/backlog.jsonl` (stato) e in `CHANGELOG.md`.

## Alternative scartate
- **Goal solo sulla biblioteca** (copertura, numero di asset): misura quantità, non utilità. È il rischio di Goodhart che la copertura 686/686 rende già visibile.
- **Goal solo sul pilota:** senza KR1 l'agente non userebbe la biblioteca, e la biblioteca non imparerebbe.
