@AGENTS.md

## Solo per Claude Code
- Subagenti in `agents/` (collegati in `.claude/agents`): `library-steward` esegue self-audit e improvement-loop; `independent-reviewer` verifica in sola lettura.
- Hook in `.claude/settings.json`: dopo ogni modifica a `data/*.jsonl` esegue `validate` e blocca se fallisce.
- Il repository è anche un plugin (`.claude-plugin/plugin.json`): installandolo altrove si ottengono skill e subagenti.
