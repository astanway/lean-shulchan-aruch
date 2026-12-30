"""Compile the optional bilingual Machloket cases and check every state in Lean."""
import check_beyond_sources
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


# Source file, published field, Lean theorem and title in chronological order.
REVIEWS = (
    ("open", "audit", "reviewedAnswers", "First review"),
    ("deeper", "deeper", "furtherReview", "Further review"),
    ("third", "third", "thirdReview", "Third review"),
    ("fourth", "fourth", "fourthReview", "Fourth review"),
    ("fifth", "fifth", "fifthReview", "Fifth review"),
    ("sixth", "sixth", "sixthReview", "Sixth review"),
    ("seventh", "seventh", "seventhReview", "Seventh review"),
)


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


def review_answers(key, model, audit, layer="audit"):
    """Apply only documented inferences to the previously open cells."""
    pending = {(j, i) for j, rule in enumerate(model["rules"]) for i, v in enumerate(rule[2]) if v == "?"}
    if not pending and audit is None:
        return model
    if not pending or not audit or not audit["scans"]:
        raise ValueError(f"Review coverage changed at {key}")
    rules = [r.copy() for r in model["rules"]]
    for field, group in [("texts", "sources"), ("pages", "scans")]:
        indices = [i for n in audit["notes"] for i in n[field]]
        if any(type(i) is not int for i in indices) or set(indices) != set(range(len(audit[group]))):
            raise ValueError(f"Unlinked {group} at {key}")
    for s in audit["sources"]:
        if not (bilingual([s["ref"], s["he"]]) and re.search("[א-ת]", s["quote"])
                and re.fullmatch(r"https://www\.sefaria\.org/[A-Za-z0-9_%.,()'-]+", s["url"])):
            raise ValueError(f"Malformed citation at {key}")
    for note in audit["notes"]:
        if layer in ("fourth", "fifth", "sixth", "seventh") and (len(note["cells"]) != 1 or not bilingual(note.get("test"))):
            raise ValueError(f"Expected an individual answer and bilingual test at {key}")
        answer = note.get("answer", "?")
        if not (note["cells"] and note["texts"] and note["pages"] and answer in ANSWERS
                and bilingual([note["en"], note["he"]])):
            raise ValueError(f"Malformed answer review at {key}")
        for j, i in note["cells"]:
            if type(j) is not int or type(i) is not int or (j, i) not in pending:
                raise ValueError(f"Duplicate or previously determined answer at {key} {j} {i}")
            pending.remove((j, i))
            table = rules[j][2]
            rules[j][2] = table[:i] + answer + table[i+1:]
    if pending:
        raise ValueError(f"Unreviewed answers at {key} {pending}")
    return dict(model, rules=rules, **{layer: audit})


def review_lean(audit, rules, theorem, title, field):
    """Keep the source of each inference and its exact checks in the download."""
    lines = ["", f"-- {title}. Checks use current answers. Inferences for study only."]
    if supplement := audit.get("supplement"):
        lines += ["-- " + supplement[field] for field in ("en", "he", "quote", "url")]
    checks = []
    for note in audit["notes"]:
        lines += ["-- " + note["en"], "-- " + note["he"]]
        if "facsimile" in note:
            lines += ["-- " + t for t in note["facsimile"]]
            filename = check_beyond_sources.FACSIMILES[field][1]
            lines.append("-- https://matanpaul.github.io/lean-shulchan-aruch/" + filename)
        if "test" in note:
            lines += ["-- " + t for t in note["test"]]
        for pair in note.get("comparison", []):
            if not bilingual(pair):
                raise ValueError("Missing bilingual scope comparison")
            lines += ["-- " + t for t in pair]
        for field, group, label in [("texts", "sources", "ref"), ("pages", "scans", "en")]:
            lines += ["-- " + audit[group][i][label] for i in note[field]]
        for j, i in note["cells"]:
            answer = ANSWERS[rules[j][2][i]]
            checks.append(f"(run {i})[{j}]? = some {answer}")
    lines += [f"theorem {theorem} :", "    " + " ∧\n    ".join(checks) + " := by decide"]
    return lines


def formula(table, first=0):
    """Compile the author table to a decision tree, eliminating invariant branches."""
    if len(set(table)) == 1:
        return ANSWERS[table[0]]
    if table[1::2] == table[::2]:
        return formula(table[::2], first + 1)
    return f"(if f{first} then {formula(table[1::2], first+1)} else {formula(table[::2], first+1)})"


def residence_lean(study, *, threshold=False):
    """Check the separate housing study without completing a historical answer again."""
    notes = study["notes"]
    for index, group in [("texts", "sources"), ("pages", "scans")]:
        used = {i for note in notes for i in note[index]}
        if used != set(range(len(study[group]))):
            raise ValueError("Unlinked residence evidence")
    topics = ("pursuit", "neighbors", "reputation", "eyewitness", "stigma", "retelling", "entry", "lock",
              "bypass", "warning", "familiarity", "meals")
    title = "Evidence and precautions" if threshold else "Additional grounds for separation"
    lines = ["", f"-- EH 119:7 · {title}. Research inferences only."]
    for pair in [study["question"], *study.get("grounds", []), *study.get("areas", [])]:
        if not bilingual(pair):
            raise ValueError("Missing residence translation")
        lines.extend("-- " + t for t in pair)
    for note in notes:
        pairs = [note["title"], [note["en"], note["he"]], note["test"]]
        if threshold:
            pairs.extend([note["question"], note["label"]])
        for pair in pairs:
            if not bilingual(pair):
                raise ValueError("Missing residence note")
            lines.extend("-- " + t for t in pair)
        if reading := note.get("reading"):
            if not bilingual(reading["label"]) or reading["url"] not in {
                "https://asif.co.il/wp-content/uploads/2025/12/16.-125-129.pdf#page=4",
                "https://www.dintora.org/assets/files/28781480518077.pdf#page=7",
                "https://bereshitpress.com/sefer/dicta-sdeichemeddivreichachamimresponsa/49",
                "https://bereshitpress.com/sefer/dicta-sdeichemeddivreichachamimresponsa/62",
            }:
                raise ValueError("Check the linked residence reading")
            lines += ["-- " + item for item in [*reading["label"], reading["url"]]]
        for key, group, label in [("texts", "sources", "ref"), ("pages", "scans", "en")]:
            for i in note[key]:
                item = study[group][i]
                lines.append("-- " + item[label] + " · " + item["quote"])
    if threshold:
        if tuple(n["id"] for n in notes) != topics:
            raise ValueError("Review the EH 119:7 evidence cases")
        lines.append("namespace Machloket.eh_119_7.EvidenceCase")
        for n in notes:
            answers = ", ".join(ANSWERS[x] for x in n["results"])
            lines.append(f"theorem published_{n['id']} : outcomes .{n['id']} = [{answers}] := by decide")
        return "\n".join([*lines, "end Machloket.eh_119_7.EvidenceCase", ""])
    if (len(study["grounds"]), len(study["areas"]), len(study["results"])) != (3, 3, 9):
        raise ValueError("Review the EH 119:7 combinations")
    answers = ", ".join(ANSWERS[x] for x in study["results"])
    lines += ["namespace Machloket.eh_119_7", "theorem publishedDistance :",
              f"    distances = [{answers}] := by decide", "end Machloket.eh_119_7", ""]
    return "\n".join(lines)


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
    lines += ["", "def run (mask : Nat) : List Answer :=", "  [" + ",\n   ".join(calls) + "]"]
    for _, field, theorem, title in REVIEWS:
        if field in case:
            lines += review_lean(case[field], case["rules"], theorem, title, field)
    # Compare hypothetical completions without adding a view or changing the table.
    for j, (_, _, table) in enumerate(case["rules"]):
        for i, value in enumerate(table):
            if value != "?":
                continue
            other = {r[2][i] for k, r in enumerate(case["rules"]) if k != j}
            lines += ["", "-- Hypothetical completions only. Does this row contain opposing answers?",
                      f"theorem openEffect_{j}_{i} :",
                      f"    (run {i})[{j}]? = some .unknown ∧",
                      f"    opposition ((run {i}).set {j} .yes) = {str('n' in other).lower()} ∧",
                      f"    opposition ((run {i}).set {j} .no) = {str('y' in other).lower()} := by decide"]
    lines += ["", f"theorem checked : certificate {width} run", "    [" + ",\n     ".join(rows) + "]",
              f"    {str(case['split']).lower()} {case['nearest']} = true := by decide",
              "", f"end {ns}", ""]
    # Alternative readings stay outside the attributed position table.
    supplement = {"cm-334-4": "Teacher", "cm-67-20": "Prozbul", "yd-87-3": "Almonds", "oc-587-2": "Shofar",
                  "eh-119-7": "Residence"}.get(key)
    if supplement:
        lines.append((MODELS / (supplement + ".lean.inc")).read_text())
    if "residence" in case:
        lines.append(residence_lean(case["residence"]))
        lines.append(residence_lean(case["threshold"], threshold=True))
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
    layers = {field: check_beyond_sources.load_answers(name=name) for name, field, _, _ in REVIEWS}
    for field, layer in layers.items():
        if layer.keys() - models.keys():
            raise ValueError(f"Orphaned answer review in {field}")
    residence = check_beyond_sources.load_answers(name="residence")
    threshold = check_beyond_sources.load_answers(name="threshold")
    if set(residence) != {"eh-119-7"} or threshold.keys() != residence.keys():
        raise ValueError("Unexpected residence study")
    pins = read("evidence")
    core = (MODELS / "Engine.lean").read_text()
    payload, proofs = {}, {}
    for key, review in selected.items():
        model = models[key]
        for field, layer in layers.items():
            model = review_answers(key, model, layer.get(key), field)
        if key in residence:
            model = dict(model, residence=residence[key], threshold=threshold[key])
        case = analyze(key, model, review)
        extra = extras.get(key)
        if pins.get(key) != evidence_hash(model, review, extra):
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
