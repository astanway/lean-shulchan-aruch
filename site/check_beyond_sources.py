"""Audit the new Beyond the Example citations and optionally retrieve each Hebrew text."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
from html import unescape
import re
import sys
import time
import subprocess
import tempfile
from urllib.error import URLError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from book_review import clean, fetch, require, sha, table

FIELDS = "id position ref category lookup edition license sha256"


def normalize(text):
    return " ".join(re.sub("[\u0591-\u05c7]", "", clean(text)).split())


SCAN = "https://baishavaad.org/wp-content/uploads/2021/10/MM-Loans-Bankruptcy-final-PART3.pdf"


HB_PAGE = re.compile(r"https://beta\.hebrewbooks\.org/pagefeed/hebrewbooks_org_[0-9]+_[0-9]+\.pdf")


# Digital transcription of Beit Ephraim EH I §14, distinct from the printed witness.
BEIT_EPHRAIM = "https://or-breslev.co.il/wp-content/uploads/%D7%A9%D7%95%D7%AA-%D7%91%D7%99%D7%AA-%D7%90%D7%A4%D7%A8%D7%99%D7%9D-%D7%90%D7%91%D7%9F-%D7%94%D7%A2%D7%96%D7%A8-%D7%97%D7%9C%D7%A7-%D7%90-%D7%A8%D7%91%D7%99-%D7%90%D7%A4%D7%A8%D7%99%D7%9D-%D7%96%D7%9C%D7%9E%D7%9F-%D7%9E%D7%A8%D7%92%D7%9C%D7%99%D7%95%D7%AA.pdf"

# Specific public issues and pages of Ohalei Zeraim. Digests cover each full PDF.
OHALEI_PAGES = {
    "https://drive.google.com/uc?id=1UIeVP9-_YbwN2cF5k9d3foE8q68F1Amc&export=download#page=17",
    "https://drive.google.com/uc?id=1YHJJh53N25am8lzdkSr3ommUkkLjPuBM&export=download#page=30",
    "https://drive.google.com/uc?id=1YLIYUNAxuvNIqPfq90RvzNr1dkY7kvVT&export=download#page=14",
}

BOOK_PAGES = re.compile(r"https://books\.google\.com/books\?id=([A-Za-z0-9_-]+)&pg=(P[APT]\d+)")
PRINTS = {"mqusNKmryn0C": {"PT31", "PT98", "PT120", "PT134"},
          "IKr9QJmD__wC": {"PA69", "PA70"}, "fKXKWdZdwisC": {"PA3"}, "EDZnAAAAcAAJ": {"PP149", "PP171", "PP172"}}


def book_page(url):
    match = BOOK_PAGES.fullmatch(url)
    return match and match[2] in PRINTS.get(match[1], ())


def book_page_digest(url):
    """The public-domain book page includes a temporary URL for its scanned image."""
    book, number = BOOK_PAGES.fullmatch(url).groups()
    with urlopen(url, timeout=60) as source:
        text = unescape(source.read().decode("utf-8")).replace(r"\u0026", "&")
    key = f'"pid":"{number}","src":"'
    image = text.partition(key)[2].partition('"')[0]
    prefix = f"https://books.google.com/books/content?id={book}&pg={number}&img=1&"
    require(image.startswith(prefix), f"Review the book scan link on {url}")
    with urlopen(image, timeout=60) as source:
        return hashlib.sha256(source.read()).hexdigest()


def page_images(folder, prefix):
    # A JBIG2 page with an empty globals stream can produce a second, empty file.
    return sorted(p for p in Path(folder).glob(prefix + "-*")
                  if not (p.suffix == ".jb2g" and p.stat().st_size == 0))


def page_image_digest(page):
    """HebrewBooks rebuilds single-page PDF metadata. Pin the embedded page image."""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'page.pdf'
        path.write_bytes(page)
        subprocess.run(['pdfimages', '-all', path, Path(folder) / 'scan'], check=True)
        images = page_images(folder, "scan")
        require(len(images) == 1, "Review the embedded images on this HebrewBooks page")
        return hashlib.sha256(images[0].read_bytes()).hexdigest()


def check_scans(scans, online=False, hebrewbooks_dir=None):
    """A file digest checks identity only. Read the indicated page to check the quote."""
    files = {}
    for scan in scans:
        url = scan['url']
        require(set(scan) == {'en', 'he', 'quote', 'url', 'sha256'}
                and re.search('[A-Za-z]', scan['en']) and re.search('[א-ת]', scan['he'])
                and re.search('[א-ת]', scan['quote']) and re.fullmatch('[0-9a-f]{64}', scan['sha256'])
                and (HB_PAGE.fullmatch(url) or book_page(url) or url in OHALEI_PAGES
                     or url in (BEIT_EPHRAIM + "#page=206", BEIT_EPHRAIM + "#page=209")
                     or url == "https://www.ybt.org/Sources_Misc/Shas/16-Baba_Metziah-SHAS-small.pdf#page=308"
                     or re.fullmatch(r'https://iiif\.nli\.org\.il/IIIFv21/FL[0-9]+/full/max/0/default\.jpg', url)
                     or re.fullmatch(r'https://upload\.wikimedia\.org/wikipedia/commons/[a-f0-9]/[a-f0-9]{2}/[A-Za-z0-9_%-]+\.pdf#page=[1-9][0-9]*', url)),
                f"Invalid printed witness {url}")
        path = url.split('#')[0]
        require(files.setdefault(path, scan['sha256']) == scan['sha256'], f"Digest mismatch at {url}")
    if online:
        for path, expected in files.items():
            if hebrewbooks_dir and HB_PAGE.fullmatch(path):
                book, page = re.findall(r"[0-9]+", path)
                cached = hebrewbooks_dir / f"{book}-{page}.pdf"
                if cached.is_file():
                    require(page_image_digest(cached.read_bytes()) == expected,
                            f"Recheck cached scan at {cached}")
                    print("Verified cached HebrewBooks page", cached.name)
                    continue
            if book_page(path):
                require(book_page_digest(path) == expected, f"Recheck scan at {path}")
                continue
            digest = hashlib.sha256()
            request = Request(path, headers={
                'User-Agent': 'LeanShulchanAruchResearch/1.0 (https://github.com/matanpaul/lean-shulchan-aruch)'})
            with urlopen(request, timeout=90) as response:
                if HB_PAGE.fullmatch(path):
                    require(page_image_digest(response.read()) == expected, f"Recheck scan at {path}")
                    continue
                for block in iter(lambda: response.read(1024 * 1024), b''):
                    digest.update(block)
            require(digest.hexdigest() == expected, f"Recheck the printed reference at {path}")


def matches_paragraph(row, hebrew):
    text = clean(hebrew)
    if sha(text) == row["sha256"]:
        return True
    # The linked and direct Sefaria texts now spell the name in the
    # Yerushalmi citation אליא. Keep the reviewed fingerprint and require
    # an exact match to the rest of the paragraph, including our excerpt.
    return (row["id"] == "yd-300-4"
            and row["ref"] == "Turei Zahav on Shulchan Arukh, Yoreh De'ah 300:10"
            and sha(text.replace("מודה רבי אליא דילבש", "מודה רבי חליא דילבש", 1)) == row["sha256"])


def verify(reviews, voices, online=False, ledger_name="beyond-sources.tsv", print_types=None, subset=False):
    ledger = {}
    for row in table(HERE / ledger_name, FIELDS):
        if subset and row["id"] not in reviews:
            continue
        key = row["id"], int(row["position"])
        require(key not in ledger and re.fullmatch("[0-9a-f]{64}", row["sha256"]),
                f"Duplicate or invalid evidence at {key}")
        ledger[key] = row
    assigned = defaultdict(list)
    for key, item in reviews.items():
        types = set((print_types or {}).get(key, []))
        for i, source in enumerate(item["sources"]):
            row = ledger.pop((key, i))
            require(row["ref"] == source["ref"], f"Reference changed at {key} source {i}")
            quotes = [source["quote"]] + [v["quote"] for v in voices.get(key, []) if v["source"] == i]
            if row["lookup"] == "scan/mishpetei-hatorah":
                require(source["url"] == SCAN + "#page=11", "Check the printed Mishpetei HaTorah citation")
            types.add(row["category"])
            source.update(category=row["category"], edition=row["edition"], license=row["license"])
            assigned[row["lookup"]].append((row, quotes))
        # The v3 category for Rashash and Shita Mekubetzet is Talmud.
        commentary = {"Commentary", "Quoting Commentary"}
        if print_types is not None:
            commentary.add("Talmud")
        require("Responsa" in types and types.intersection(commentary),
                f"Missing commentary or responsum at {key}")
    require(not ledger, f"Unassigned sources {list(ledger)}")

    def check_one(lookup):
        for attempt in range(3):
            try:
                if lookup == "scan/mishpetei-hatorah":
                    # Image-only pages. The quote was transcribed manually from pp. 178–179.
                    with urlopen(SCAN, timeout=60) as response:
                        digest = hashlib.sha256(response.read()).hexdigest()
                    require(all(row["sha256"] == digest for row, _ in assigned[lookup]),
                            "Mishpetei HaTorah scan changed, recheck the printed pages")
                    return
                texts = fetch(lookup)
                break
            except (URLError, TimeoutError) as error:
                if attempt == 2:
                    raise RuntimeError(f"Unable to retrieve {lookup}") from error
                time.sleep(2 ** attempt)
        for row, quotes in assigned[lookup]:
            require(any(t.get("ref") == row["ref"] and t.get("category") == row["category"]
                        and (t.get("heVersionTitle") or "").strip() == row["edition"]
                        and (t.get("heLicense") or "-") == row["license"] and t.get("he")
                        and matches_paragraph(row, t["he"])
                        and all(normalize(q) in normalize(t["he"]) for q in quotes)
                        for t in texts), f"Verify {row['id']} {row['ref']} at {lookup}")

    if online:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(check_one, assigned))
    return len(assigned)


def verify_focus(entries, online=False, scans=False, pool_pdf=None):
    """The short print extracts supplement, but never replace, the digital ledger."""
    types = {}
    for key, entry in entries.items():
        types[key] = set()
        for witness in entry["prints"]:
            url = witness["url"]
            require(re.fullmatch(r"https://(?:drive\.google\.com|beinenu\.com|din\.org\.il|firebasestorage\.googleapis\.com)/.+", url)
                    and re.fullmatch("[0-9a-f]{64}", witness["sha256"])
                    and witness["category"] in ("Commentary", "Responsa")
                    and re.search("[א-ת]", witness["quote"]), f"Check print source at {key}")
            types[key].add(witness["category"])
            if scans:
                drive = re.fullmatch(r"https://drive\.google\.com/file/d/([A-Za-z0-9_-]+)/view", url)
                if drive:
                    url = "https://drive.google.com/uc?id=" + drive[1] + "&export=download"
                if url.startswith("https://beinenu.com/") and pool_pdf:
                    contents = pool_pdf.read_bytes()
                else:
                    request = Request(url.split("#")[0], headers={
                        "User-Agent": "LeanShulchanAruchResearch/1.0 (https://github.com/matanpaul/lean-shulchan-aruch)"})
                    with urlopen(request, timeout=60) as stream:
                        contents = stream.read()
                require(hashlib.sha256(contents).hexdigest() == witness["sha256"],
                        f"Check printed source at {url}")
    return verify(entries, {}, online, "beyond-focus-sources.tsv", types)


# Each reading copy preserves the source images in the stated reading order.
FACSIMILES = {
    "threshold": ("eh-119-7", "eh-119-evidence.pdf",
                  [(25011, 244), (1680, 87), (43206, 24), (43206, 208), (19553, 180)],
                  "001ee26e8fc8a59c1dbafd8d1e2aa5051a4d6a9956b5de31c83eafd39f3ca274"),
    "residence": ("eh-119-7", "eh-119-witnesses.pdf",
                  [(11792, 179), (11615, 136), (11615, 137), (25011, 244), (1693, 1), (1693, 45)],
                  "49643895f9c768cc066ccc28e9bbac518e017de352d2ba37bbf7eac74313fca7"),
    "fifth": ("eh-17-26", "beit-ephraim-1818.pdf", [(15099, n) for n in (1, 85, 86)],
              "b0643edf17aaff80d3a58a1edb699a16cec4b7ec453f75c0e45db7fb126db652"),
    "seventh": ("eh-119-7", "terumat-hadeshen-venice.pdf", [(11932, n) for n in (107, 272, 273, 1, 69)],
                "69932f6ebd9fad04f90ed5a086933b92afd3f80fbba158abc8c51f90044e5f38"),
}


def check_facsimile(name, answers, scans):
    key, filename, pages, expected = FACSIMILES[name]
    entry = answers[key]
    copy = HERE / "src" / filename
    require(hashlib.sha256(copy.read_bytes()).hexdigest() == expected, f"Review {filename}")
    labels = [n["facsimile"] for n in entry["notes"] if "facsimile" in n]
    require(len(labels) == 1 and len(labels[0]) == 2, f"Missing bilingual link for {filename}")
    if scans:
        digests = {x["url"]: x["sha256"] for x in entry["scans"]}
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(["pdfimages", "-all", copy, Path(folder) / "page"], check=True)
            images = page_images(folder, "page")
            require(len(images) == len(pages), f"Check the page count in {filename}")
            for image, (book, page) in zip(images, pages):
                url = f"https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_{book}_{page}.pdf"
                require(hashlib.sha256(image.read_bytes()).hexdigest() == digests[url],
                        f"Check the local copy against {url}")


def load_answers(online=False, scans=False, hebrewbooks_dir=None, name="open"):
    answers = json.loads((HERE / f"machloket/{name}.json").read_text())
    check_scans([s for item in answers.values() for s in item["scans"]], scans, hebrewbooks_dir)
    verify(answers, {}, online, f"machloket/{name}.tsv", print_types={})
    if name in FACSIMILES:
        check_facsimile(name, answers, scans)
    if name == "seventh":
        reading = answers["eh-119-7"]["supplement"]
        require(set(reading) == {"en", "he", "quote", "url"}
                and reading["url"] == "https://www.yeshiva.org.il/ask/106029"
                and re.search("[א-ת]", reading["quote"]), "Check R. Ariel’s closing argument")
        if online:
            print("R. Ariel is a manual comparison:", reading["url"])
    if name == "fifth" and "cm-67-20" in answers:
        reading = answers["cm-67-20"]["supplement"]
        require(set(reading) == {"en", "he", "quote", "url"}
                and reading["url"] == "https://www.yeshiva.org.il/Psakim/File/13815"
                and re.search("[א-ת]", reading["he"]) and re.search("[A-Za-z]", reading["en"])
                and re.search("[א-ת]", reading["quote"]), "Check the prozbul reading")
        # The publisher blocks automated retrieval. We checked §4 visually.
        # The evidence digest pins the reviewed wording and its attribution.
        if online:
            print("Paz §4 is a manual comparison:", reading["url"])
    if name in ("fourth", "fifth", "sixth", "seventh"):
        for key, item in answers.items():
            for note in item["notes"]:
                require(any(not item["scans"][i]["url"].startswith(BEIT_EPHRAIM)
                            for i in note["pages"]), f"Missing printed witness at {key} {note['cells']}")
                kinds = {item["sources"][i]["category"] for i in note["texts"]}
                require("Responsa" in kinds and "Commentary" in kinds,
                        f"Missing commentary or responsum at {key} {note['cells']}")
    return answers


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true")
    parser.add_argument("--rechecks-only", action="store_true",
                        help="only the three Machloket follow-ups (pdfimages for online scans)")
    review = parser.add_mutually_exclusive_group()
    review.add_argument("--answers-only", dest="layer", action="store_const", const="open",
                        help="only the first Machloket answer review")
    review.add_argument("--deeper-only", dest="layer", action="store_const", const="deeper",
                        help="only the second Machloket answer review")
    review.add_argument("--third-only", dest="layer", action="store_const", const="third",
                        help="only the third Machloket answer review")
    review.add_argument("--threshold-only", dest="layer", action="store_const", const="threshold",
                        help="only the EH 119:7 evidentiary threshold comparisons")
    review.add_argument("--residence-only", dest="layer", action="store_const", const="residence",
                        help="only the EH 119:7 study of supported suspicion")
    review.add_argument("--seventh-only", dest="layer", action="store_const", const="seventh",
                        help="only the seventh Machloket answer review")
    review.add_argument("--sixth-only", dest="layer", action="store_const", const="sixth",
                        help="only the sixth Machloket answer review")
    review.add_argument("--fifth-only", dest="layer", action="store_const", const="fifth",
                        help="only the fifth Machloket answer review")
    review.add_argument("--fourth-only", dest="layer", action="store_const", const="fourth",
                        help="only the fourth Machloket answer review")
    parser.add_argument("--hebrewbooks-dir", type=Path,
                        help="optional cached BOOK-PAGE.pdf files for the open-answer scan checks")
    parser.add_argument("--teacher-only", action="store_true", help="only the CM 334:4 review")
    parser.add_argument("--scans", action="store_true",
                        help="download and hash the additional print files (over 1.9 GB)")
    parser.add_argument("--pool-pdf", type=Path, help="Downloaded Beinenu 68396 for --scans")
    parser.add_argument("--heatid-pdf", type=Path, help="Complete 160-page HebrewBooks 38169 scan")
    args = parser.parse_args()

    def load(name):
        return json.loads((HERE / f"beyond-{name}.json").read_text(encoding="utf8"))

    if args.layer or not (args.rechecks_only or args.teacher_only):
        for name in ([args.layer] if args.layer else ("open", "deeper", "third", "fourth", "fifth", "sixth", "seventh", "residence", "threshold")):
            answers = load_answers(args.online, args.scans, args.hebrewbooks_dir, name)
            pages = [s for a in answers.values() for s in a["scans"]]
            transcripts = sum(s["url"].startswith(BEIT_EPHRAIM) for s in pages)
            print(name, len(answers), "Machloket cases,",
                  sum(len(x["sources"]) for x in answers.values()), "digital citations,",
                  len(pages) - transcripts, "print references" +
                  (f", {transcripts} transcript excerpts" if transcripts else ""))
        if args.layer:
            sys.exit(0)

    rechecks = load("rechecks")
    if args.teacher_only:
        rechecks = {"cm-334-4": rechecks["cm-334-4"]}
    pages = [s for r in rechecks.values() for s in r["scans"]]
    check_scans(pages, args.scans)
    verify(rechecks, {k: r["views"] for k, r in rechecks.items()}, args.online, "beyond-rechecks.tsv", subset=args.teacher_only)
    print(len(rechecks), "Machloket follow-ups,", len(pages), "print references,",
          sum(len(r["sources"]) for r in rechecks.values()), "digital citations")
    if args.rechecks_only or args.teacher_only:
        sys.exit(0)

    followup = load("followup")
    printed = load("print-review")
    revisited = load("oc-yd-review")
    scans = [s for group in (printed, revisited) for entry in group.values() for s in entry["scans"]]
    check_scans(scans, args.scans)
    print(len(scans), "print references,", "files checked" if args.scans else "metadata checked")
    for entries, voices, ledger in (
        (load("commentary-additions"), {**load("views-eh"), **load("views-cm")}, "beyond-sources.tsv"),
        (followup, {k: v.get("views", []) for k, v in followup.items()}, "beyond-followup-sources.tsv"),
        (printed, {k: v.get("views", []) for k, v in printed.items()}, "beyond-print-sources.tsv"),
        (revisited, {k: v.get("views", []) for k, v in revisited.items()}, "beyond-oc-yd-sources.tsv"),
    ):
        count = verify(entries, voices, args.online, ledger)
        print(len(entries), "questions,", sum(len(r["sources"]) for r in entries.values()),
              "citations,", count, "lookups,", "sources checked" if args.online else "ledger checked")

    import beyond_ahs
    ahs = load("ahs")
    chapters = beyond_ahs.check(ahs, load("ahs-volumes"), args.online, args.scans)
    print(len(ahs), "Arukh HaShulchan reviews,", chapters, "chapters")
    ladder = load("ladder")
    beyond_ahs.check_ladder(ladder, args.scans)
    if args.heatid_pdf:
        require(hashlib.sha256(args.heatid_pdf.read_bytes()).hexdigest() == ladder["heatid"]["volumeSha256"],
                "Recheck the full Zeraim III scan")
        print("HeAtid Zeraim III, complete scan verified")
    focused = load("focus")
    count = verify_focus(focused, args.online, args.scans, args.pool_pdf)
    print(len(focused), "focused readings,", count, "lookups")
