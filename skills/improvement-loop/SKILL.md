---
name: improvement-loop
description: Use this skill whenever the user asks to implement, do, close or work on the next improvement, a backlog item (B01, B02...) or 'il prossimo intervento' for this library. It takes exactly one item from audit/backlog.jsonl (WIP 1), specifies a binary done criterion, researches only within budget, implements, gets an independent PASS/FAIL review, records evidence in usage.jsonl and CHANGELOG.md and stops. Do not use it for audits or for building a SaaS product itself.
---

# Improvement loop (WIP 1)

## Procedura
1. **Scelta.** Prendi la voce con priorità più alta e `stato: "da_fare"` le cui dipendenze sono chiuse. Se un'altra voce è `in_corso`, finisci quella prima.
2. **Specifica.** Riscrivi problema e criterio di fatto in modo binario. Elenca gli L4 toccati e gli asset di partenza (`wbs.py context`). Metti la voce `in_corso`.
3. **Ricerca (solo se serve).**
   - Al massimo 3 agenti in parallelo e un budget dichiarato.
   - Salvataggio dei risultati man mano.
   - Fonti primarie per ciò che cambia una scelta.
   - Ogni affermazione con il suo tag di evidenza.
4. **Esecuzione.** Fai il lavoro più piccolo che soddisfa il criterio di fatto. Niente modifiche fuori perimetro: se le noti, diventano nuove voci di backlog.
5. **Verifica indipendente.**
   - Esegui `python3 scripts/wbs.py validate`.
   - Fai controllare l'esito da un revisore in contesto nuovo (subagente in sola lettura o altro modello), con il criterio di fatto come unica istruzione.
6. **Evidenza.**
   - Una riga in `data/usage.jsonl` per ogni asset usato.
   - Una riga in `CHANGELOG.md` con data, voce, cosa è cambiato nei dati.
   - Aggiorna il radar solo secondo la regola di KR4.
7. **Chiusura.** Metti la voce `fatto`, con un link all'evidenza. Proponi la voce successiva con una riga di motivo e fermati.

## Stop
- Budget del ciclo esaurito, oppure criterio di fatto non raggiungibile così com'è: metti la voce `bloccato` con il motivo e proponi di dividerla.
- Decisioni irreversibili o legali: prepara le opzioni e attendi la persona.
