#!/usr/bin/env python3
"""CLI della biblioteca: interroga WBS, asset, pick e collegamenti. Solo libreria standard.

Uso: python3 scripts/wbs.py <comando> [argomenti] [--json]
Comandi:
  stats                         conteggi e copertura
  validate                      controlli di integrità (exit 1 se fallisce)
  element <ID>                  un L4, oppure tutti gli L4 sotto un prefisso L1, L2 o L3
  context <ID_L4>               pacchetto di contesto per un agente: elemento, criterio, pick, asset collegati
  asset <ID|testo>              scheda di un asset e L4 collegati
  search <testo> [--in wbs|library|all]
  profile --app b2b,ai [--max N] piano filtrato per applicabilità, ordinato per irreversibilità
  gaps [--rank1]                L4 con un GAP a qualsiasi rank (tra parentesi il rank); --rank1 solo dove il GAP è la prima scelta
  revisions [--stato S]         revisioni proposte e non ancora applicate
  audit <trace.jsonl>           confronta i passi di un processo con i pick di rango 1
Applicabilità: sempre b2b b2c ai regolato enterprise post_pmf team multi_paese ugc ("sempre" è sempre inclusa).
"""
import json, os, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
IRR = {"alta": 0, "media": 1, "bassa": 2}
APP = {"sempre", "b2b", "b2c", "ai", "regolato", "enterprise", "post_pmf", "team", "multi_paese", "ugc"}
RADAR = {"Adopt", "Trial", "Assess", "Hold"}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def key(i):
    return [int(p) for p in i.split(".")]


class Lib:
    def __init__(self):
        self.wbs = load("wbs.jsonl")
        self.lib = load("library.jsonl")
        self.links = load("links.jsonl")
        self.picks = load("picks.jsonl")
        self.rev = load("revisions.jsonl")
        self.W = {e["id"]: e for e in self.wbs}
        self.A = {a["id"]: a for a in self.lib}
        self.P = collections.defaultdict(list)
        for p in self.picks:
            self.P[p["l4"]].append(p)
        for v in self.P.values():
            v.sort(key=lambda p: p["rank"])
        self.by_l4 = collections.defaultdict(list)
        self.by_asset = collections.defaultdict(list)
        for l in self.links:
            self.by_l4[l["l4"]].append(l["asset"])
            self.by_asset[l["asset"]].append(l["l4"])


def out(obj, as_json):
    if as_json:
        print(json.dumps(obj, ensure_ascii=False, indent=1))
    elif isinstance(obj, str):
        print(obj)
    else:
        print(json.dumps(obj, ensure_ascii=False, indent=1))


def pick_line(p):
    if p["asset"] == "GAP":
        return f"  {p['rank']}. GAP: {p['perche']}"
    return f"  {p['rank']}. {p['asset']} {p['nome']} [{p['radar']}, strato {p['strato']}] {p['perche']} ({p['evidenza']})"


def cmd_stats(L, a):
    by_f = collections.Counter(e["fase"] for e in L.wbs)
    r1 = [p for p in L.picks if p["rank"] == 1]
    s = {
        "l4": len(L.wbs), "l3": len({e["l3"] for e in L.wbs}), "l2": len({e["ambito"] for e in L.wbs}),
        "asset": len(L.lib), "collegamenti": len(L.links), "pick": len(L.picks),
        "l4_con_pick": len(L.P), "gap_rank1": sum(p["asset"] == "GAP" for p in r1),
        "rank1_agentici": sum(p["strato"] == 5 for p in r1),
        "asset_per_radar": dict(collections.Counter(x["radar"] for x in L.lib)),
        "asset_per_strato": dict(sorted(collections.Counter(x["strato"] for x in L.lib).items())),
        "asset_mai_scelti": sum(1 for x in L.lib if x["id"] not in {p["asset"] for p in L.picks}),
        "l4_per_fase": dict(by_f), "revisioni_aperte": sum(r["stato"] != "Applicata" for r in L.rev),
    }
    out(s, True)


def cmd_validate(L, a):
    err = []
    ids = [e["id"] for e in L.wbs]
    if len(ids) != len(set(ids)): err.append("ID L4 duplicati")
    if len(L.A) != len(L.lib): err.append("ID asset duplicati")
    for e in L.wbs:
        if e["applicabilita"] not in APP: err.append(f"{e['id']}: applicabilità {e['applicabilita']}")
        if e["irreversibilita"] not in IRR: err.append(f"{e['id']}: irreversibilità {e['irreversibilita']}")
        if e["id"] not in L.P: err.append(f"{e['id']}: nessun pick")
        elif not any(p["rank"] == 1 for p in L.P[e["id"]]): err.append(f"{e['id']}: manca il rank 1")
    for x in L.lib:
        if x["radar"] not in RADAR: err.append(f"{x['id']}: radar {x['radar']}")
        if x["strato"] not in range(1, 7): err.append(f"{x['id']}: strato {x['strato']}")
    for l in L.links:
        if l["asset"] not in L.A: err.append(f"collegamento: asset {l['asset']} inesistente")
        if l["l4"] not in L.W: err.append(f"collegamento: L4 {l['l4']} inesistente")
    for p in L.picks:
        if p["asset"] != "GAP" and p["asset"] not in L.A: err.append(f"pick {p['l4']}: asset {p['asset']} inesistente")
    print("OK" if not err else "\n".join(err[:200]))
    print(f"controlli: {len(L.wbs)} L4, {len(L.lib)} asset, {len(L.links)} collegamenti, {len(L.picks)} pick; errori: {len(err)}")
    sys.exit(1 if err else 0)


def cmd_element(L, a):
    pref = a.args[0]
    if pref in L.W:
        return cmd_context(L, a)
    rows = [e for e in L.wbs if e["id"].startswith(pref + ".")]
    if a.json: return out(rows, True)
    for e in rows:
        r1 = L.P.get(e["id"], [{}])[0]
        print(f"{e['id']} {e['elemento']} | {e['tipo']}, irr {e['irreversibilita']}, {e['applicabilita']}, {e['esecutore']} | rank1: {r1.get('asset')} {r1.get('nome')}")
    print(f"{len(rows)} elementi")


def cmd_context(L, a):
    i = a.args[0]
    e = L.W.get(i)
    if not e: sys.exit(f"L4 {i} inesistente")
    linked = [L.A[x] for x in L.by_l4.get(i, []) if x in L.A]
    pk = L.P.get(i, [])
    obj = {"elemento": e, "pick": pk,
           "asset_collegati": [{k: x[k] for k in ("id", "nome", "strato", "radar", "accesso", "link")} for x in linked]}
    if a.json: return out(obj, True)
    print(f"# {e['id']} {e['elemento']}")
    print(f"{e['fase']} > {e['ambito']} > {e['l3']}")
    print(f"Tipo: {e['tipo']} | Irreversibilità: {e['irreversibilita']} | Applicabilità: {e['applicabilita']} | Esecutore: {e['esecutore']}")
    print(f"Fatto quando: {e['criterio']}")
    if e["riferimento"]: print(f"Riferimento: {e['riferimento']}")
    print("Pick:")
    for p in pk:
        print(pick_line(p))
        if p["asset"] in L.A and L.A[p["asset"]].get("accesso"):
            print(f"     accesso: {L.A[p['asset']]['accesso']}")
    others = [x for x in linked if x["id"] not in {p["asset"] for p in pk}]
    if others:
        print("Altri asset collegati: " + "; ".join(f"{x['id']} {x['nome']} [{x['radar']}]" for x in others))


def cmd_asset(L, a):
    q = " ".join(a.args)
    hits = [L.A[q]] if q in L.A else [x for x in L.lib if q.lower() in (x["nome"] or "").lower()]
    if a.json: return out([dict(x, l4=L.by_asset.get(x["id"], [])) for x in hits], True)
    for x in hits[:20]:
        print(f"# {x['id']} {x['nome']} [{x['radar']}, strato {x['strato']}, {x['tipo']}]")
        for k in ("uso", "accesso", "fonte", "evidenza", "link", "pacchetto"):
            if x.get(k): print(f"{k}: {x[k]}")
        l4 = sorted(L.by_asset.get(x["id"], []), key=key)
        print(f"L4 collegati ({len(l4)}): " + ", ".join(f"{i} {L.W[i]['elemento']}" for i in l4[:30]))
    if not hits: print("nessun asset")


def cmd_search(L, a):
    q = " ".join(a.args).lower()
    where = a.opt.get("in", "all")
    if where in ("wbs", "all"):
        for e in L.wbs:
            if q in " ".join(str(e[k]) for k in ("elemento", "l3", "ambito", "criterio", "riferimento")).lower():
                print(f"L4 {e['id']} {e['elemento']} ({e['l3']})")
    if where in ("library", "all"):
        for x in L.lib:
            if q in " ".join(str(x[k]) for k in ("nome", "uso", "tipo", "fonte")).lower():
                print(f"ASSET {x['id']} {x['nome']} [{x['radar']}]")


def cmd_profile(L, a):
    want = {"sempre"} | {s.strip() for s in a.opt.get("app", "").split(",") if s.strip()}
    bad = want - APP
    if bad: sys.exit(f"applicabilità sconosciute: {bad}")
    rows = [e for e in L.wbs if e["applicabilita"] in want]
    rows.sort(key=lambda e: (IRR[e["irreversibilita"]], key(e["id"])))
    n = int(a.opt.get("max", len(rows)))
    res = []
    for e in rows[:n]:
        r1 = L.P.get(e["id"], [{}])[0]
        res.append({"id": e["id"], "elemento": e["elemento"], "irreversibilita": e["irreversibilita"],
                    "esecutore": e["esecutore"], "criterio": e["criterio"], "rank1": r1.get("asset"), "rank1_nome": r1.get("nome")})
    if a.json: return out(res, True)
    for r in res:
        print(f"{r['id']} [{r['irreversibilita']}] {r['elemento']} → {r['rank1']} {r['rank1_nome']}")
    print(f"{len(rows)} L4 applicabili per {sorted(want)} (mostrati {len(res)})")


def cmd_gaps(L, a):
    only1 = "rank1" in a.flags
    for i in sorted(L.P, key=key):
        g = [p for p in L.P[i] if p["asset"] == "GAP" and (not only1 or p["rank"] == 1)]
        if g:
            print(f"{i} {L.W[i]['elemento']} (rank {g[0]['rank']}): {g[0]['perche']}")


def cmd_revisions(L, a):
    st = a.opt.get("stato")
    for r in L.rev:
        if st and r["stato"] != st: continue
        print(f"[{r['stato']}] {r['tipo']}: {r['asset'] or ''} {r['nome']} → {r['modifica']} ({r['motivo']})")


def cmd_audit(L, a):
    trace = [json.loads(l) for l in open(a.args[0], encoding="utf-8") if l.strip()]
    rows = []
    for s in trace:
        used = set(s.get("asset_usati", []))
        for i in s.get("l4", []):
            pk = L.P.get(i, [])
            r1 = pk[0] if pk else {}
            ranked = {p["asset"] for p in pk}
            if used & {r1.get("asset")}: esito = "allineato_rank1"
            elif used & ranked: esito = "allineato_rank2_3"
            elif r1.get("asset") == "GAP": esito = "gap_libreria"
            else: esito = "divergente"
            rows.append({"passo": s["id"], "l4": i, "elemento": L.W[i]["elemento"] if i in L.W else "?",
                         "usato": sorted(used), "come": s.get("come"), "rank1": r1.get("asset"),
                         "rank1_nome": r1.get("nome"), "esito": esito})
    if a.json: return out(rows, True)
    for r in rows:
        print(f"{r['passo']} | {r['l4']} {r['elemento']} | usato {','.join(r['usato']) or '-'} | rank1 {r['rank1']} {r['rank1_nome']} | {r['esito']}")
    print(dict(collections.Counter(r["esito"] for r in rows)))


class Args:
    def __init__(self, argv):
        self.json = "--json" in argv
        self.flags = {x[2:] for x in argv if x in ("--rank1",)}
        argv = [x for x in argv if x not in ("--json", "--rank1")]
        self.opt, self.args, i = {}, [], 0
        while i < len(argv):
            if argv[i].startswith("--") and i + 1 < len(argv):
                self.opt[argv[i][2:]] = argv[i + 1]; i += 2
            else:
                self.args.append(argv[i]); i += 1


CMDS = {"stats": cmd_stats, "validate": cmd_validate, "element": cmd_element, "context": cmd_context,
        "asset": cmd_asset, "search": cmd_search, "profile": cmd_profile, "gaps": cmd_gaps,
        "revisions": cmd_revisions, "audit": cmd_audit}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS or "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__); sys.exit(2)
    CMDS[sys.argv[1]](Lib(), Args(sys.argv[2:]))
