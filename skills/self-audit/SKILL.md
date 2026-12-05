---
name: self-audit
description: Use this skill whenever the user asks to review, audit, retro or critique how a piece of work, a project phase or this library itself was done, or asks whether there was a smarter strategy, tool, framework, workflow or theory than what was used ('autoanalisi', 'cosa potevamo fare meglio', 'confronta con quello che abbiamo fatto', 'retrospettiva'). It maps process steps to WBS elements, compares them with the ranked assets through strategic, technical and theoretical lenses, audits the library's own data quality and writes a prioritized backlog with exactly one proposed next item. Do not use it to execute improvements.
---

# Self-audit

L'audit ha due oggetti, da tenere separati nel report:
- **il processo:** cosa si è fatto e come;
- **la biblioteca:** se i dati sono adatti a giudicare quel processo.

## Input
- Una traccia di processo in `audit/process_trace.jsonl`. Campi: id, lente (strategica o tecnica), area, come, decisione, asset_usati (ID della biblioteca), strumenti_fuori_libreria, l4.
- Se manca, ricostruiscila dalla cronologia (commit, log, conversazione). Ogni passo è una scelta o un'azione osservabile, non un'intenzione.

## Procedura
1. **Mappa.** Per ogni passo trova gli L4 pertinenti con `wbs.py search` ed `element`. Un passo senza L4 adatto è un **gap della WBS**: annotalo.
2. **Confronto meccanico.** Esegui `python3 scripts/wbs.py audit audit/process_trace.jsonl --json > audit/audit_meccanico.json`.
3. **Classificazione.** Classifica a mano ogni esito `divergente` in uno di questi tipi:
   - `pratica_mancante`: la pratica non è stata fatta (per esempio nessun ADR).
   - `strumento_diverso_equivalente`: la pratica c'è, con un altro strumento.
   - `pick_fuori_contesto`: il rank 1 presuppone un altro contesto, per esempio uno stack TypeScript su un processo di ricerca. È un gap della biblioteca, non del processo.
   - `deviazione_accettabile`: va motivata.

   Confronta prima la **pratica**, poi lo **strumento**.
4. **Lente strategica.** Esamina goal e criteri di stop, appetito, sequenza (ampiezza o fetta verticale), budget, decisioni registrate, delega. Usa gli asset degli strati 1 e 2 (per esempio OKR, Shape Up, Lean Startup, pre-mortem, kill criteria, MADR).
5. **Lente tecnica.** Esamina strumenti, workflow agentici, verifica, test, contesto, sicurezza della supply chain, dati, pubblicazione. Usa gli asset degli strati 3–6.
6. **Lente teorica.** Indica quali teorie avrebbero cambiato il come, e se sono assenti dalla biblioteca: diventano asset candidati.
7. **Autoanalisi della biblioteca.** Esegui `validate` e `stats`. Poi verifica:
   - la copertura per strato;
   - gli asset mai scelti;
   - la quota di evidenze [verified] per fase;
   - i doppioni;
   - i gap della WBS;
   - i pick fuori contesto.
8. **Backlog.** Aggiungi voci ad `audit/backlog.jsonl` con: id, titolo, lente, problema, opzione_migliore (ID degli asset), criterio_fatto, valore (1–5), sforzo (1–5), dipende_da, stato.

   Priorità = valore / sforzo; a parità, prima ciò che riduce rischi irreversibili. Escludi ciò che non serve a un KR di `GOAL.md`.
9. **Report.** Scrivi `audit/AAAA-MM-GG-autoanalisi.md`:
   - sintesi in 5 righe;
   - lente strategica, tecnica e teorica;
   - autoanalisi della biblioteca;
   - backlog;
   - **una sola** proposta di prossimo intervento, con il motivo.

## Regole
- Tag di evidenza su ogni affermazione e bias cognitivi nominati: per esempio completezza, ottimismo, costo affondato.
- Nessun intervento parte dentro l'audit: l'audit propone, `improvement-loop` esegue.
