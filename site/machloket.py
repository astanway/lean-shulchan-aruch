"""Compile the optional bilingual Machloket cases and check every state in Lean."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MODELS = HERE / "machloket"
ANSWERS = {"y": ".yes", "n": ".no", "?": ".unknown"}


def read(*names):
    items = {}
    for name in names:
        part = json.loads((MODELS / (name + ".json")).read_text())
        if items.keys() & part.keys():
            raise ValueError("Duplicate model or source in " + name)
        items.update(part)
    return items


def bilingual(pair):
    return (isinstance(pair, list) and len(pair) == 2 and
            all(isinstance(x, str) and x.strip() and "\n" not in x for x in pair)
            and re.search("[a-zA-Z]", pair[0]) and re.search("[א-ת]", pair[1]))


def analyze(key, case, review):
    n = len(case["facts"])
    rules = case["rules"]
    if not (2 <= n <= 4 and len(review["views"]) == len(rules) >= 2
            and all(bilingual(p) for p in (case["ask"], case["limit"], *case["facts"]))
            and all(len(rule) == 3 and bilingual(rule[:2]) and len(rule[2]) == 2**n
                    and set(rule[2]) <= ANSWERS.keys() for rule in rules)):
        raise ValueError("Malformed question, positions or facts for " + key)
    rows = list(zip(*(r[2] for r in rules)))
    states = range(len(rows))
    opposite = [i for i in states if {"y", "n"} <= set(rows[i])]
    targets = opposite or [i for i in states if len(set(rows[i])) > 1]
    if not targets:
        raise ValueError("No difference in " + key)
    nearest = [min(targets, key=lambda j: (bin(i ^ j).count("1"), j)) for i in states]
    return dict(case, nearest=nearest, split=bool(opposite))


def formula(table, first=0):
    """Compile the author table to a decision tree, eliminating invariant branches."""
    if len(set(table)) == 1:
        return ANSWERS[table[0]]
    if table[1::2] == table[::2]:
        return formula(table[::2], first + 1)
    return f"(if f{first} then {formula(table[1::2], first+1)} else {formula(table[::2], first+1)})"


def lean_case(key, case, review):
    ns = "Machloket." + key.replace("-", "_")
    width = len(case["facts"])
    lines = [f"namespace {ns}", "", "-- " + " / ".join(case["ask"]),
             "-- " + " / ".join(case["limit"])]
    lines.extend(f"-- f{i} = " + " / ".join(f) for i, f in enumerate(case["facts"]))
    args = " ".join(f"(mask.testBit {i})" for i in range(width))
    calls = []
    for i, ((name, he, table), view) in enumerate(zip(case["rules"], review["views"])):
        ref = review["sources"][view["source"]]["ref"]
        expr = formula(table)
        params = " ".join(f"f{j}" if f"f{j}" in expr else f"_f{j}" for j in range(width))
        lines += ["", f"-- {name} / {he} ({view['kind']}) · {ref}", "-- " + view["quote"],
                  f"def position{i} ({params} : Bool) : Answer :=", "  " + expr]
        calls.append(f"position{i} {args}")
    rows = ["[" + ", ".join(ANSWERS[a] for a in row) + "]"
            for row in zip(*(r[2] for r in case["rules"]))]
    lines += ["", "def run (mask : Nat) : List Answer :=", "  [" + ",\n   ".join(calls) + "]",
              "", f"theorem checked : certificate {width} run", "    [" + ",\n     ".join(rows) + "]",
              f"    {str(case['split']).lower()} {case['nearest']} = true := by decide",
              "", f"end {ns}", ""]
    if key == "cm-334-4":
        # Keep the hypothetical answers outside the attributed position table.
        lines.append((MODELS / "Teacher.lean.inc").read_text())
    return "\n".join(lines)


def check_lean(core, cases):
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "Machloket.lean"
        source.write_text(core + "\n" + "\n".join(cases))
        subprocess.run(["lake", "env", "lean", str(source)], cwd=ROOT, check=True)


def evidence_hash(case, review, extra):
    evidence = [case, review["views"], review["sources"], review["ahs"], extra]
    if "recheck" in review:
        evidence.append(review["recheck"])
    return hashlib.sha256(json.dumps(evidence, sort_keys=True).encode()).hexdigest()


def export(survey, traces, out):
    selected = {d["id"]: d["review"] for d in survey if d.get("review", {}).get("views")
                and not d.get("test") and d["id"] not in traces}
    models = read("oc", "yd", "civil")
    extras = read("oc-resp", "yd-resp")
    missing = {k for k, r in selected.items() if not any(
        s.get("category") == "Responsa" for s in r["sources"])}
    if selected.keys() != models.keys() or extras.keys() != missing:
        raise ValueError(f"Check models {selected.keys() ^ models.keys()} or responsa {missing ^ extras.keys()}")
    pins = read("evidence")
    core = (MODELS / "Engine.lean").read_text()
    payload, proofs = {}, {}
    for key, review in selected.items():
        case = analyze(key, models[key], review)
        extra = extras.get(key)
        if pins.get(key) != evidence_hash(models[key], review, extra):
            raise ValueError(f"Recheck model and ordered attributions for {key}")
        if extra:
            if not (bilingual([extra["ref"], extra["he"]]) and bilingual(extra["note"]) and 3 <= len(extra["quote"].split()) <= 12
                    and re.fullmatch("[a-f0-9]{64}", extra["sha256"])):
                raise ValueError("Bad supplemental source for " + key)
            slug = re.sub(r" (?=\d+[ab]?(?::\d+)*$)", ".", extra["ref"])
            extra["url"] = "https://www.sefaria.org/" + quote(slug.replace(" ", "_").replace(":", "."))
        proofs[key] = lean_case(key, case, review)
        payload[key] = dict(case, extra=extra)
    check_lean(core, proofs.values())
    folder = out / "machloket"
    folder.mkdir(exist_ok=True)
    for key, body in proofs.items():
        (folder / (key + ".lean")).write_text(core + "\n" + body)
    print("Machloket:", len(payload), "cases,", sum(len(p["nearest"]) for p in payload.values()), "states checked")
    return payload


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "tools"))
    from book_review import verify_sources
    from book_review import fetch

    def responsa(lookup):
        return [v for v in fetch(lookup) if v.get("category") == "Responsa"]

    verify_sources(read("oc-resp", "yd-resp"), retrieve=responsa)
    print("Verified supplemental responsa against Sefaria")
