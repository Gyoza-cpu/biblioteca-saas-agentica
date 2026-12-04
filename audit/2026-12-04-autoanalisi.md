# Autoanalisi del 4 dicembre 2026: il processo che ha costruito la biblioteca, giudicato dalla biblioteca

## Sintesi
- Il cosa regge: la WBS è completa, ogni L4 ha un asset e i dati passano la validazione [verified, `wbs.py validate`].
- Il come no. Su 42 confronti tra i passi del processo e i pick di rank 1, solo 1 è allineato; 7 usano uno strumento diverso ma equivalente; **31 sono pratiche mancanti** [verified, `audit_classificato.json`].
- Il problema è strategico prima che tecnico. 19 delle 31 pratiche mancanti stanno nella lente strategica: nessun goal né criterio di stop, ampiezza prima della validazione, budget assente, decisioni non registrate, fonte di verità effimera.
- La biblioteca ha due limiti visibili da questo audit. Il rank 1 presuppone uno stack SaaS in TypeScript: 8 confronti su 42 hanno un rank 1 fuori contesto. E la WBS non copre il meta-processo: governance del radar, log d'uso, retrospettive.
- Prossimo intervento proposto: B01, repo git remoto. Dopo: B02, eval di KR1.

## Metodo e limiti
- **Traccia.** È in `process_trace.jsonl`, 19 passi ricostruiti dalla sessione di lavoro. Mappatura sugli L4 con la CLI, confronto meccanico con `wbs.py audit`, classificazione a mano in `audit_classificato.json`.
- **Bias di autovalutazione.** Questa analisi l'ha scritta lo stesso agente che ha condotto il processo. La revisione indipendente (B03, con revisore in contesto nuovo) vale anche per questo documento [inferred].
- **Peso dei passi.** La traccia pesa i passi in modo uniforme, e un passo con 4 L4 conta più di uno con 1. I conteggi indicano la direzione, non sono una misura.

## Lente strategica
| Passo | Cosa è stato fatto | Opzione migliore in biblioteca | Classe | Effetto osservato |
|---|---|---|---|---|
| P01 Avvio | Obiettivo emerso per tappe: ambiti, poi L4, poi biblioteca, poi ricerca | OKR (L025), kill criteria (L302), Definition of Done (L303) | pratica mancante | Ogni tappa ha allargato il perimetro; nessun punto in cui dire "basta" [verified, cronologia] |
| P02 Appetito | Nessun limite di sessioni o quota | Shape Up appetite (L012), pre-mortem (L026) | pratica mancante | Un pre-mortem avrebbe previsto la quota esaurita e la perdita del workspace [inferred] |
| P03 Scomposizione | WBS al 100%, MECE, stop a L4 | to-tickets (L158), scope hammering (L012) | strumento diverso equivalente | Buona: lo stop a L4 è stato un taglio di perimetro corretto |
| P04 Sequenza | 686 L4 e 600 asset prima di qualsiasi uso | Walking skeleton (L158), Lean Startup (L009) | pratica mancante | Copertura 686/686 senza alcuna prova d'uso: rischio Goodhart [inferred] |
| P05 Selezione | Radar e provenienza alla Wardley, tier di evidenza | Technology Radar (L020) | pick fuori contesto (2.3.1.1 rimanda allo stack Next.js) | Metodo solido, ma il radar resta un'opinione finché il log d'uso è vuoto |
| P06 Decisioni | Strati, radar, deduplica, archivio decisi in chat | MADR (L064) | pratica mancante → chiusa con 8 ADR | Decisioni ricostruite a posteriori, con perdita di alternative |
| P07 Archivio | Sheet unica copia durevole, script nel workspace effimero | Repository unico (L151), git (L142, L164), backup off-site | pratica mancante | Rischio di perdita totale della pipeline; mitigato solo dallo Sheet |
| P08 Budget | 9 sottoagenti Opus in parallelo | /usage e /cost (L085), ccusage (L146), modelli per tipo di task (L402) | pratica mancante | Quota di 5 ore esaurita due volte in circa un'ora; 2 riprese [verified] |
| P18 Delega | Gate umani sulla direzione, perimetro non scritto | AGENTS.md (L151) | pratica mancante → chiusa | Ora la delega sta in AGENTS.md e nelle skill |
| P19 Apprendimento | Nessuna retrospettiva tra le tappe | Cool-down di Shape Up (L012) | pratica mancante | La correzione di rotta è arrivata solo da Matteo |

**Bias nominati:**
- Completezza e perfezionismo: mappare tutto prima di usare.
- Scope creep: ogni tappa ha generato la successiva.
- Ottimismo sul parallelismo: più agenti, più veloce.
- Costo affondato (rischio): continuare la ricerca perché era già avviata.

## Lente tecnica
| Passo | Cosa è stato fatto | Opzione migliore | Classe | Effetto |
|---|---|---|---|---|
| P09 Inventario skill | Clone in sola lettura, Python con -I, nessuna esecuzione | skill-scanner (L171), skills-lock (L087), OWASP Agentic (L032) | allineato sui contenuti esterni come dati; mancano commit fissati | Nessun incidente; nessuna tracciabilità delle versioni lette |
| P10 Fan-out | Sottoagenti per filone; salvataggio man mano solo dopo il primo blocco | Worktree (L424), cloud sessions (L085) | strumento diverso equivalente | Tutto il lavoro della prima ondata era a rischio [verified] |
| P11 Schema di output | TSV a 12 colonne imposto, ma non validato da chi scriveva | to-spec (L158); Stop hook e /goal (L422) | autoverifica mancante | 98 errori trovati solo al merge [verified] |
| P12 Merge | Deduplica union-find, bug trovati a occhio | TDD (L162), test di proprietà (L113) | pratica mancante; rank 1 fuori contesto (TypeScript) | 3 bug corretti in corsa; doppioni residui come L401 e L086 |
| P13 Verifica | Nessun controllo indipendente dei pick; report da agente separato | Reviewer in sola lettura (L423), second-opinion (L172) | pratica mancante | Fase 5 con il 33% di rank 1 verificati, mai ricontrollata |
| P14 Dati | xlsx come formato intermedio | Domain modeling (L159) | pratica mancante → chiusa con JSONL e schema | Testo '1, formule, colonne fisse: fragile |
| P15 Contesto | Conversazione lunga con riassunti automatici | AGENTS.md (L151), prompt-audit (L417), un task per sessione (L420) | pratica mancante → chiusa | Dettagli persi a ogni riassunto [inferred] |
| P16 Valutazione | Nessuna eval dell'utilità per un agente | skill-creator (L163), promptfoo (L100) | pratica mancante | KR1 non misurabile finché non c'è B02 |
| P17 Pubblicazione | Import e copia nello Sheet, rilettura dopo ogni scrittura | Quality gate (L110) | strumento diverso equivalente | Nessun errore di pubblicazione [verified] |

## Lente teorica: cosa avrebbe cambiato il come
- **Cynefin** (assente in biblioteca). L'ecosistema delle skill è un dominio complesso: si sonda, si osserva, si risponde. Il processo l'ha trattato come complicato (analizzare tutto, poi scegliere). È il perché della ricerca ampia a rendimenti decrescenti [inferred].
- **Theory of Constraints** (assente). I colli di bottiglia erano la quota e la verifica, non l'ampiezza della ricerca. Si è ottimizzato un passaggio che non era il vincolo [inferred].
- **Lean Startup e walking skeleton** (presenti, L009 e L158, non applicati). Una fetta verticale sul pilota avrebbe prodotto evidenza d'uso prima della copertura.
- **Pre-mortem** (presente, L026, non applicato).
- **Legge di Goodhart** (assente). "686/686 coperti" è una metrica di vanità finché i pick non sono verificati e usati.

Asset candidati per la biblioteca (B13): metodo WBS del PMI, Cynefin, Theory of Constraints, JSON Schema, skill deep-research.

## Autoanalisi della biblioteca
1. **Pick legati al contesto** [verified]. Il rank 1 presuppone lo stack TypeScript, Next.js e Postgres. Su un processo di ricerca e dati, 8 confronti su 42 hanno un rank 1 fuori contesto (Vitest, CodeRabbit, pg_dump, convenzioni Supabase). Servono un campo `contesto` e un confronto prima per pratica (B08).
2. **La WBS non copre il meta-processo** [verified, `search radar` e `search retro` senza elementi dedicati]. Mancano governance del radar, log d'uso, retrospettive, aggiornamento delle evidenze (B04).
3. **Esecutore troppo grossolano** [verified]. 3 L4 sono del solo agente, 280 di umano più agente, 403 dell'umano: incompatibile con un'orchestrazione agentica fine (B06).
4. **Nessuna dipendenza tra L4**, quindi nessuna sequenza eseguibile da un orchestratore (B07).
5. **Evidenza debole dove l'errore costa di più.** Fase 5 al 33% di rank 1 verificati, contro l'80% della fase 6 (B03, campione doppio sulla fase 5).
6. **Radar senza uso.** `usage.jsonl` è vuoto: nessun Adopt è ancora provato (KR4).
7. **Doppioni residui e 36 revisioni aperte** (B12).

## Backlog e sequenza
Il file completo è `audit/backlog.jsonl`; la priorità è valore diviso sforzo. Chiuse in questo ciclo:
- B00a goal;
- B00b ADR;
- B00c AGENTS.md e skill;
- B00d schema e validatore;
- B00e log d'uso.

Sequenza proposta. Si scosta dalla sola formula perché KR1 fa da cancello:
1. **B01 Repo git remoto.** Valore 5, sforzo 1. Prerequisito di tutto il resto: senza, gli agenti non possono clonare e il lavoro resta nel workspace effimero.
2. **B02 Eval di 20 domande.** È il cancello di KR1, entro il 15/1/2027. Il seme di 5 domande è in `evals/questions.jsonl`.
3. **B10 e B05.** Validatore nei prompt di ricerca e consuntivo di quota: un'ora in tutto, evitano di ripetere i due errori più costosi.
4. **B03** verifica indipendente a campione, poi **B04** ambito WBS per la biblioteca.
5. **B06, B07, B08** solo dopo che B02 ha misurato dove l'agente sbaglia.

## Prossimo intervento proposto
**B01:** pubblicare questo pacchetto su un repo GitHub privato e fare dello Sheet una vista.
- Perché ora: rischio di perdita, prerequisito per KR1, sforzo minimo.
- Criterio di fatto: Claude Code e Codex clonano il repo ed eseguono `wbs.py validate` con esito OK.
