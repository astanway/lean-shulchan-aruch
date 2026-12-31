"""Tie the quoted sources of an opt-in research module to pinned Sefaria passages.

The Lean file states the work, place, words and kind of claim. The ledger adds
the Sefaria reference, edition, license, a digest of the whole passage and a
digest of the quoted letters, so an edited quotation fails offline until it is
read against its passage and pinned again.
A site study is covered the same way. Its quotations from the Shulchan Aruch
are left to the site build, which compares them with the pinned local edition.
--check compares the two offline. --online fetches every passage and confirms
that the digest still matches and that the quoted words occur in it.
--pin fills the ledger for new rows. A digest that changed needs a fresh
reading of the passage before it is pinned again.
"""
import argparse
import csv
import json
from pathlib import Path
import re
import sys

from book_review import clean, fetch, require, sha, table

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "name ref edition license sha256 lookup words"
MODULES = {
    "torah-blessing": ROOT / "ShulchanAruch/Research/TorahBlessing.lean",
    "oc-47-2": "oc-47-2",
}
RECORD = re.compile(r'def (\w+) : Source := ⟨"([^"]+)", "([^"]+)",\s*"((?:[^"\\]|\\.)+)", \.(\w+)⟩')


def letters(text):
    """Compare wording only. Vowels, punctuation and editorial brackets differ by edition."""
    return re.sub("[^א-ת]", "", re.sub("[\u0591-\u05c7]", "", text))


def ledger(key):
    return ROOT / "rules/research" / (key + ".tsv")


def study(key):
    """Quotations of a site study, named by file and position."""
    found = {}
    for folder, label in (("traces", "trace"), ("origins", "origin")):
        data = json.loads((ROOT / "site" / folder / (key + ".json")).read_text(encoding="utf-8"))
        for number, source in enumerate(data["sources"], 1):
            if source["kind"] != "code":
                require(letters(source["quote"]), f"Empty quotation {number} in {folder}/{key}.json")
                found[f"{label}{number}"] = dict(words=source["quote"])
    return found


def records(path):
    if isinstance(path, str):
        return study(path)
    code = path.read_text(encoding="utf-8")
    found = {name: dict(work=work, place=place, words=words.replace('\\"', '"'), claim=claim)
             for name, work, place, words, claim in RECORD.findall(code)}
    listed = re.search(r"def sources := \[(.*?)\]", code, re.S)
    require(listed and len(found) == code.count(": Source := "), f"Unparsed source in {path.name}")
    names = re.findall(r"Src\.(\w+)", listed[1])
    require(sorted(names) == sorted(found) and len(set(names)) == len(names),
            f"The sources list in {path.name} must name every record once")
    for name, record in found.items():
        require(record["claim"] in ("direct", "reported", "inference") and letters(record["words"]),
                f"Check {name} in {path.name}")
    return found


def passage(row, words, versions):
    """The pinned passage, read as its own reference in the recorded edition."""
    for v in versions:
        if (v.get("ref") == row["ref"] and v.get("he")
                and (v.get("heVersionTitle") or "").strip() == row["edition"]
                and v.get("heLicense") == row["license"]):
            text = clean(v["he"])
            require(sha(text) == row["sha256"], f"Changed passage {row['ref']} for {row['name']}")
            require(letters(words) in letters(text), f"{row['name']} is not in {row['ref']}")
            return
    raise ValueError(f"Recheck {row['ref']} at {row['lookup']} for {row['name']}")


def check(key, online=False):
    found = records(MODULES[key])
    rows = list(table(ledger(key), FIELDS))
    require([r["name"] for r in rows] == list(found), f"Ledger and Lean records differ in {key}")
    cache = {}
    for row in rows:
        require(re.fullmatch("[0-9a-f]{64}", row["sha256"]) and row["lookup"].startswith("v3/"),
                f"Malformed ledger row {row['name']}")
        require(sha(letters(found[row["name"]]["words"])) == row["words"],
                f"The quotation of {row['name']} in {key} changed. Read it against {row['ref']} and pin it again")
        if online:
            if row["lookup"] not in cache:
                cache[row["lookup"]] = fetch(row["lookup"])
            passage(row, found[row["name"]]["words"], cache[row["lookup"]])
    return len(rows)


def pin(key):
    """Choose the narrowest fetched passage that contains each quotation."""
    found = records(MODULES[key])
    with ledger(key).open(encoding="utf-8", newline="") as stream:
        lookups = {r["name"]: r["lookup"] for r in csv.DictReader(stream, delimiter="\t")}
    require(list(lookups) == list(found), f"List every record of {key} with its lookup first")
    cache, rows = {}, []
    for name, record in found.items():
        lookup = lookups[name]
        if lookup not in cache:
            cache[lookup] = fetch(lookup)
        fits = [v for v in cache[lookup] if v.get("he")
                and letters(record["words"]) in letters(clean(v["he"]))]
        require(fits, f"{name} is not in {lookup}")
        v = min(fits, key=lambda v: len(clean(v["he"])))
        rows.append(dict(name=name, ref=v["ref"], edition=(v["heVersionTitle"] or "").strip(),
                         license=v["heLicense"], sha256=sha(clean(v["he"])), lookup=lookup,
                         words=sha(letters(record["words"]))))
    with ledger(key).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, FIELDS.split(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--pin", action="store_true", help="fetch and record passages for the ledger")
    parser.add_argument("--online", action="store_true", help="verify passages against Sefaria")
    parser.add_argument("--module", choices=MODULES)
    args = parser.parse_args()
    for key in [args.module] if args.module else MODULES:
        count = pin(key) if args.pin else check(key, args.online)
        print(f"{key}: {count} quoted sources"
              + (" pinned" if args.pin else " verified online" if args.online else " match the ledger"))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        sys.exit(str(error))
