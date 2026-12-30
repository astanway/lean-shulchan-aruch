"""Build cross-book experiments and discovery indexes from the same edition as Explorer."""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess
import tempfile

SITE = Path(__file__).resolve().parent
DATA = SITE / "cross"
BOOKS = ("oc", "yd", "eh", "cm")
TOPICS = ("experience", "evidence", "intent", "loss")
ANSWER = {"y": ".yes", "n": ".no", "?": ".unknown"}


def volume(p):
    return "eh" if p in ("get", "halitzah") else p


def read(name):
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf8"))


def require(test, where):
    if not test:
        raise ValueError(f"Check cross-book data at {where}")


def pair(text, where):
    require(isinstance(text, list) and len(text) == 2 and
            all(isinstance(t, str) and t.strip() and "\n" not in t for t in text)
            and re.search("[A-Za-z]", text[0]) and re.search("[א-ת]", text[1]), where)


def check_quote(books, source):
    ref = source["ref"]
    require(re.fullmatch(r"(oc|yd|eh|cm)-[1-9][0-9]*-[1-9][0-9]*", ref), ref)
    p, s, k = ref.split("-")
    text = books[p][int(s)-1][int(k)-1]["text"]
    q = source["quote"]
    require(len(q.split()) >= 6 and text.count(q) == 1, ref + " " + q)
    return p


def decisions(d):
    """Compute the nearest counterexample or match, breaking ties by lower mask."""
    rows = ["".join(a) for a in zip(*(s["answers"] for s in d["sides"]))]
    same = [i for i, r in enumerate(rows) if len(set(r)) == 1 and "?" not in r]
    split = [i for i, r in enumerate(rows) if "y" in r and "n" in r]
    require(same or split, d["id"])
    status = "split" if split else "same" if len(rows) == len(same) else "open"
    nearest = []
    for i in range(len(rows)):
        targets = same if i in split else split if i in same else (split or same)
        nearest.append(min(targets, key=lambda j: (bin(j ^ i).count("1"), j), default=None))
    return dict(rows=rows, nearest=nearest, status=status)


def expression(answers, i=0):
    if len(set(answers)) == 1:
        return ANSWER[answers[0]]
    return f"(if f{i} then {expression(answers[1::2], i+1)} else {expression(answers[::2], i+1)})"


def lean(d):
    name = d["id"].replace("-", "_")
    width = len(d["facts"])
    args = " ".join(f"f{i}" for i in range(width))
    bits = " ".join(f"(mask.testBit {i})" for i in range(width))
    lines = [f"namespace CrossBook.{name}"]
    for key in ("title", "question", "principle", "limit"):
        lines.extend("-- "+s for s in d[key])
    for i, fact in enumerate(d["facts"]):
        lines.append(f"-- f{i} · " + " / ".join(fact))
    names = [s["ref"].split("-")[0] for s in d["sides"]]
    for side, s in zip(names, d["sides"]):
        for q in [s, *s.get("also", [])]:
            lines.append("-- " + q["ref"] + " · " + q["quote"])
        for key in ("voice", "setting", "reason"):
            lines.extend("-- "+t for t in s[key])
        expr = expression(s["answers"])
        params = " ".join(f if f in expr else "_"+f for f in args.split())
        lines.append(f"def {side} ({params} : Bool) : Answer := {expr}")
    rows = ", ".join("["+", ".join(ANSWER[a] for a in r)+"]" for r in d["rows"])
    calls = ", ".join(name+" "+bits for name in names)
    targets = ", ".join("none" if i is None else f"some {i}" for i in d["nearest"])
    lines += [f"def evaluate (mask : Nat) := [{calls}]",
              f"theorem published : check {width} evaluate [{rows}] [{targets}] = true := by decide"]
    if d["status"] == "same":
        proof = " <;> ".join([f"cases f{i}" for i in range(width)] + ["decide"])
        equal = " ∧ ".join(f"{names[0]} {args} = {name} {args}" for name in names[1:])
        lines += [f"theorem restrictedAgreement ({args} : Bool) : {equal} := by",
                  "  " + proof]
    elif d["status"] == "split":
        i = next(i for i, r in enumerate(d["rows"]) if "y" in r and "n" in r)
        lines.append(f"theorem counterexample : compareAnswers (evaluate {i}) = .split := by decide")
    return "\n".join([*lines, f"end CrossBook.{name}", ""])


def cases(books):
    tests, coverage = {}, set()
    for group in TOPICS:
        for d in read(group):
            key = d["id"]
            require(re.fullmatch("[a-z]+(-[a-z]+)*", key) and key not in tests, key)
            for label in (d["title"], d["question"], d["principle"], d["limit"], *d["facts"]):
                pair(label, key)
            require(1 <= len(d["facts"]) <= 3 and len(d["sides"]) == 2, key)
            parts = set()
            for s in d["sides"]:
                part = check_quote(books, s)
                parts.add(part)
                for q in s.get("also", []):
                    require(check_quote(books, q) == part, key)
                for label in ("voice", "setting", "reason"):
                    pair(s[label], key)
                require(len(s["answers"]) == 2 ** len(d["facts"]) and set(s["answers"]) <= ANSWER.keys(), key)
            require(len(parts) == 2 and any(len(set(s["answers"])) > 1 for s in d["sides"]), key)
            coverage.add(frozenset(parts))
            tests[key] = dict(d, group=group, **decisions(d))
    require(coverage == set(map(frozenset, combinations(BOOKS, 2))), "missing book pair")
    require({"same","split"} <= {d["status"] for d in tests.values()}, "examples")
    # Reuse three reviewed positions, lifting their one fact across a sale-only switch.
    d = read("four")
    projected = [tests[key]["sides"][side] for key, side in d.pop("projections")]
    require(all(len(s["answers"]) == 2 for s in projected), d["id"])
    sale = d.pop("sale")
    for q in [sale, *sale["also"]]:
        require(check_quote(books, q) == "cm", d["id"])
    for field in [d["title"], d["question"], d["principle"], d["limit"], *d["facts"],
                  sale["setting"], sale["reason"], sale["voice"]]:
        pair(field, d["id"])
    require(len(d["facts"]) == 2 and len(sale["answers"]) == 4, d["id"])
    d["sides"] = [dict(s, answers=s["answers"]*2) for s in projected] + [sale]
    require([s["ref"][:2] for s in d["sides"]] == list(BOOKS), d["id"])
    require(d["id"] == "words-and-intent" and d["id"] not in tests, d["id"])
    return {d["id"]: dict(d, group="four", **decisions(d)), **tests}


def discover(books):
    """Join identical, complete guard strings. No stemming, synonym or polarity inference."""
    guards = defaultdict(list)
    refs, rows, matches = [], [], []
    reviews = read("reviews")
    for p in (*BOOKS, "get", "halitzah"):
        for i, chapter in enumerate(books[p], 1):
            for j, page in enumerate(chapter, 1):
                ref = f"{p}-{i}-{j}"
                for phrase, target, s, k, valid in page.get("refs", []):
                    if volume(p) == volume(target):
                        continue
                    pos = page["text"].find(phrase)
                    require(pos >= 0, ref)
                    refs.append(dict(ref=ref, target=f"{target}-{s}-{k}", valid=valid, phrase=phrase,
                                     before=page["text"][max(0, pos-47):pos],
                                     after=page["text"][pos+len(phrase):pos+len(phrase)+47]))
                for index, r in enumerate(page["rows"]):
                    if r["when"]:
                        guards[r["when"]].append((volume(p), ref, index, r))
    for guard, occurrences in guards.items():
        if len({o[0] for o in occurrences}) == 1:
            continue
        keys = []
        for book, ref, index, r in occurrences:
            verb = re.match(r"^ו?(מותר|אסור|חייב|פטור)(?: |$)", r["outcome"])
            keys.append((book, ref, len(rows), verb[1] if verb else ""))
            rows.append(dict(ref=ref, index=index, guard=guard, outcome=r["outcome"],
                             layer=r["layer"], role=r["role"]))
        for (p, a, left, x), (q, b, right, y) in combinations(keys, 2):
            if p == q:
                continue
            m = dict(left=left, right=right)
            if {x, y} in ({"מותר","אסור"}, {"חייב","פטור"}):
                # Surface wording is a lead for review, never a contradiction verdict.
                m["review"] = reviews.pop(a + "/" + b)
                pair(m["review"], a)
            matches.append(m)
    require(not reviews, reviews)
    matches.sort(key=lambda m: "review" not in m)
    return dict(rows=rows, matches=matches, refs=refs)


def export(books, out):
    tests = cases(books)
    corpus = discover(books)
    core = (DATA / "Check.lean").read_text()
    proofs = {key: lean(d) for key, d in tests.items()}
    proofs["words-and-intent"] += (DATA / "Intent.lean.inc").read_text()
    with tempfile.TemporaryDirectory() as temp:
        src = Path(temp) / "CrossBook.lean"
        src.write_text(core+"\n"+"\n".join(proofs.values()))
        subprocess.run(["lake", "env", "lean", str(src)], cwd=SITE.parent, check=True)
    folder = out / "cross"
    folder.mkdir(exist_ok=True)
    by_ref = defaultdict(list)
    for key, body in proofs.items():
        (folder / (key+".lean")).write_text(core+"\n"+body)
        for side in tests[key]["sides"]:
            for q in [side, *side.get("also", [])]:
                if key not in by_ref[q["ref"]]:
                    by_ref[q["ref"]].append(key)
    print("Cross-book:", len(tests), "models,", sum(len(d["rows"]) for d in tests.values()),
          "settings,", len(corpus["matches"]), "candidate pairs,", len(corpus["refs"]), "references")
    return dict(tests=tests, **corpus), by_ref
