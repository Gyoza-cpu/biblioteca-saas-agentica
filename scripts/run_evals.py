#!/usr/bin/env python3
"""Eval della biblioteca (KR1).

  python3 scripts/run_evals.py --cli              verifica che la CLI dia le risposte attese (verità di riferimento)
  python3 scripts/run_evals.py --answers FILE     punteggio delle risposte di un agente: JSONL {"id": "Q01", "risposta": "..."}

Ogni domanda in evals/questions.jsonl ha: id, domanda, comando (argomenti di wbs.py) e verifiche.
Ogni verifica ha:
- percorso: punti e indici sul JSON della CLI; "len" conta gli elementi; "testo" è l'output testuale;
- modo: uguale, contiene_tutti;
- attesa: il valore atteso.
Con --answers una domanda è corretta se ogni valore atteso (o ogni elemento, se è una lista) compare nel testo della risposta.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = [json.loads(l) for l in open(os.path.join(ROOT, "evals", "questions.jsonl"), encoding="utf-8") if l.strip()]


def run(cmd):
    r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "wbs.py")] + cmd,
                       capture_output=True, text=True)
    return r.stdout


def resolve(obj, path):
    for part in path.split("."):
        if part == "len":
            obj = len(obj)
        elif isinstance(obj, list):
            obj = obj[int(part)]
        else:
            obj = obj[part]
    return obj


def check_cli():
    ok = 0
    for q in Q:
        out = run(q["comando"])
        good = True
        for v in q["verifiche"]:
            if v["percorso"] == "testo":
                got = out
            else:
                try:
                    got = resolve(json.loads(out), v["percorso"])
                except Exception as e:
                    got = f"ERRORE {e}"
            if v["modo"] == "uguale":
                good &= got == v["attesa"]
            else:
                hay = got if isinstance(got, str) else json.dumps(got, ensure_ascii=False)
                good &= all(str(x) in hay for x in v["attesa"])
        ok += good
        print(("PASS " if good else "FAIL ") + q["id"] + " " + q["domanda"])
    print(f"CLI: {ok}/{len(Q)}")
    return ok == len(Q)


def flat(x):
    return [str(i) for i in x] if isinstance(x, list) else [str(x)]


def score(path):
    ans = {}
    for l in open(path, encoding="utf-8"):
        if l.strip():
            a = json.loads(l)
            ans[a["id"]] = a.get("risposta", "").lower()
    ok = 0
    for q in Q:
        text = ans.get(q["id"], "")
        need = [t.lower() for v in q["verifiche"] for t in flat(v["attesa"])]
        good = bool(text) and all(t in text for t in need)
        ok += good
        print(("OK   " if good else "KO   ") + q["id"])
    print(f"Agente: {ok}/{len(Q)} (KR1 richiede almeno 18)")
    return ok


if __name__ == "__main__":
    if "--cli" in sys.argv:
        sys.exit(0 if check_cli() else 1)
    if "--answers" in sys.argv:
        score(sys.argv[sys.argv.index("--answers") + 1]); sys.exit(0)
    print(__doc__); sys.exit(2)
