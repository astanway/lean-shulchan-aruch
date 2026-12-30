"""Compile opt-in interventions, reviewed citations and an index of local premises."""
from collections import defaultdict
import json
from pathlib import Path
import subprocess
import tempfile

import cross_book as cb
import details
import profiles

DATA = Path(__file__).resolve().parent / "dependencies"
FOUR = "words-and-intent"
CALENDAR = "tziduk-hadin"


def read(name):
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf8"))


def premise_index(books):
    occurrences = defaultdict(list)
    for p, chapters in books.items():
        for s, chapter in enumerate(chapters, 1):
            for k, page in enumerate(chapter, 1):
                for i, row in enumerate(page["rows"]):
                    if row["when"] and row["role"] not in details.NOTES:
                        for atom in dict.fromkeys(profiles.atoms(row["when"])):
                            occurrences[atom].append((f"{p}-{s}-{k}", i))
    return [[key, numeric, refs] for (key, numeric), refs in
            sorted(occurrences.items(), key=lambda item: (-len(item[1]), item[0]))]


def review_links(cross, groups):
    exact = {(r["ref"], r["target"]): r for r in cross["refs"] if not r["target"].endswith("-0")}
    links = []
    for group in groups:
        for link in group["links"]:
            key = link["ref"], link["target"]
            cb.require(link["kind"] in ("application", "parallel", "contrast", "uncertain"), key)
            cb.pair(link["note"], key)
            links.append({**exact.pop(key), **link})
    cb.require(not exact and len(links) == len([r for r in cross["refs"] if not r["target"].endswith("-0")]), exact)
    return links


def routes(p, tests):
    """A route is (study, column, replacement, mapping of masks, Lean projection).
    Only explicit mappings compose. No propagation by shared spelling or reference.
    """
    key = p["id"]
    if key == CALENDAR:
        for col in range(3):
            yield key, col, "n", [0], "fun _ => 0"
        return
    if key == "private-intent":
        # Perturb the same legal effects as the four-way study, not other rules
        # in those seifim. A prior cancellation of a vow is a distinct question.
        changes = [("silent-commitment", 1, "yy"), ("spoken-reservation", 1, "yy"),
                   ("proof-of-intent", 0, "yy")]
    else:
        changes = [(key, p["side"], p["answers"])]
    projections = [tuple(x) for x in cb.read("four")["projections"]]
    for study, col, answers in changes:
        d = tests[study]
        cb.require(len(answers) == len(d["rows"]) and set(answers) <= set("yn"), study)
        cb.require(answers != d["sides"][col]["answers"], study)
        yield study, col, answers, list(range(len(answers))), "id"
        if (study, col) in projections:
            yield FOUR, projections.index((study, col)), answers, [0, 1, 0, 1], "fun m => m % 2"
        if (study, col) == ("proof-of-intent", 0):
            # This model addresses a silent seller. A declaration is sufficient
            # independent of the evidentiary rule, even under the alternative.
            yield FOUR, 3, answers + "y", [0, 2, 1, 2], "fun m => if m.testBit 0 then 2 else m / 2"


def lean_row(row):
    return "[" + ", ".join(cb.ANSWER[v] for v in row) + "]"


def intervention(p, tests):
    effects, proof = [], ["namespace DependencyGraph." + p["id"].replace("-", "_"), "open CrossBook"]
    for field in ("title", "base", "alternative", "why"):
        cb.pair(p[field], p["id"])
        proof.extend("-- " + s for s in p[field])
    proof.append(f'-- {p["kind"]} · {p["ref"]} · {p["quote"]}')
    affected = defaultdict(dict)
    for key, j, answers, masks, project in routes(p, tests):
        cb.require(j not in affected[key], key)
        affected[key][j] = (answers, masks, project)
    for key in sorted(affected, key=lambda k: k != FOUR):
        d = tests[key]
        before = d["rows"]
        rows = [list(r) for r in before]
        wires = []
        for j, (answers, masks, project) in affected[key].items():
            for i, mask in enumerate(masks):
                rows[i][j] = answers[mask]
            wires.append(f"⟨{j}, {project}, fun i => ({lean_row(answers)} : List Answer)[i]?.getD .unknown⟩")
        rows = ["".join(row) for row in rows]
        changes = [[j for j, x in enumerate(r) if x != before[i][j]] for i, r in enumerate(rows)]
        flips = [i for i, r in enumerate(rows) if (len(set(r)) == 1) != (len(set(before[i])) == 1)]
        cb.require(any(changes), key)
        effects.append(dict(id=key, rows=rows, changes=changes, flips=flips, columns=list(affected[key])))
        name = key.replace("-", "_")
        evaluate = "CrossBook." + name + ".evaluate"
        if key == CALENDAR:
            proof.extend("-- " + s["ref"] + " · " + s["quote"] for s in d["sides"])
            evaluate = "(fun _ => " + lean_row(before[0]) + ")"
        proof += [f'theorem impact_{name} : verified {len(d["facts"])} {evaluate}',
                  "    [" + ", ".join(wires) + "]",
                  "    [" + ", ".join(map(lean_row, rows)) + "]",
                  f"    {changes} {flips} = true := by decide"]
    proof += ["end DependencyGraph." + p["id"].replace("-", "_"), ""]
    return dict(p, effects=effects), "\n".join(proof)


def export(books, cross, out):
    groups = [read(k) for k in ("experience", "evidence", "intent")]
    links = review_links(cross, groups)
    calendar = read("calendar")
    study = calendar.pop("study")
    for field in ("title", "question", "limit"):
        cb.pair(study[field], CALENDAR)
    for s in study["sides"]:
        cb.check_quote(books, s)
        for field in ("reason", "caption"):
            cb.pair(s[field], s["ref"])
    cb.require([s["ref"] for s in study["sides"][:3]] ==
               [r["ref"] for r in links if r["target"] == calendar["ref"]], CALENDAR)
    study.update(cb.decisions(study))
    tests = {**cross["tests"], CALENDAR: study}
    switches = [p for g in groups for p in g["switches"]]
    cb.require(sorted(p["id"] for p in switches) == sorted(set(cross["tests"]) - {FOUR}), "coverage")
    proofs = [(cb.DATA / "Check.lean").read_text(), *(cb.lean(d) for d in cross["tests"].values()),
              (DATA / "Impact.lean").read_text()]
    principles = {}
    for p in [read("intent-wide"), calendar, *switches]:
        cb.require(p["kind"] in ("reported", "hypothesis"), p["id"])
        cb.check_quote(books, p)
        principles[p["id"]], proof = intervention(p, tests)
        proofs.append(proof)
    with tempfile.TemporaryDirectory() as temp:
        src = Path(temp) / "Dependencies.lean"
        src.write_text("\n".join(proofs))
        subprocess.run(["lake", "env", "lean", str(src)], cwd=cb.SITE.parent, check=True)
        (out / src.name).write_bytes(src.read_bytes())
    print("Dependencies:", len(principles), "interventions,", len(links), "reviewed citations")
    return dict(principles=principles, calendar=study, links=links)
