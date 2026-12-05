# Changelog

## 2026-12-05, sistema agentico v0.2
- Skill: descrizioni orientate all'attivazione (quando usarle e quando no) e 6 casi di trigger per skill in `evals/skills/`.
- Subagenti `library-steward` e `independent-reviewer`; hook che esegue validate dopo ogni modifica a `data/*.jsonl` (testato: blocca su dati errati).
- Eval KR1: 20 domande con risposta calcolata dalla CLI e `scripts/run_evals.py`. CLI 20/20. Agente Sonnet in contesto nuovo: 19/20, poi 20/20 dopo aver tolto dalla chiave di Q14 un ID già presente nella domanda.
- CLI: `-h` per l'aiuto, `gaps --rank1`. Plugin `.claude-plugin/plugin.json`; collegamenti `.claude/` e `.agents/skills` per Claude Code e Codex.
- Revisione indipendente: PASS su 7 controlli su 7.
- Nota di processo: B01 e B02 sono stati lavorati insieme, in deroga a WIP 1, perché il prompt di costruzione li univa.
- Repo: https://github.com/Gyoza-cpu/biblioteca-saas-agentica

## 2026-12-04, pacchetto per agenti v1
- Dati esportati in JSONL: 686 L4, 600 asset (da L301 in poi dalla ricerca di dicembre 2026), 2.232 collegamenti, 1.802 pick, 54 revisioni.
- Radar aggiornato a maggioranza su 18 asset esistenti (ADR-0006).
- CLI `scripts/wbs.py` con validate, context, profile, element, asset, search, gaps, revisions, audit.
- Skill: wbs-navigator, self-audit, improvement-loop, ingest-library.
- GOAL.md (proposta), 8 ADR, prima autoanalisi e backlog.
- `validate`: OK.
