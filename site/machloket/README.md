# Machloket models · מודלים למחלוקות

[Playground](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket) · [Compiler](../machloket.py) · [Lean checker](Engine.lean)

These are optional research interpretations, prepared with AI assistance and subject to scholarly review. They have no effect on the edition import, the baseline consistency scan or practical halakhah.

## Selection and evidence

Of 213 Beyond the Example questions, 90 have differing positions. Seven of these already had a paired Lean experiment, five had a Discoveries study, and two had both. The compiler selects the remaining 80 from the actual survey. Those earlier experiments ask their own questions and may cover only part of a disagreement.

[Orach Chayim](oc.json), [Yoreh De’ah](yd.json) and [Even HaEzer and Choshen Mishpat](civil.json) contain the bilingual models. Each position corresponds in order to the earlier review’s named source, verbatim excerpt, direct or reported attribution and bilingual explanation. A reporter may appear alongside the authority being reported. The 170 positions need not represent 170 distinct authors.

For 62 cases the earlier review already indexes at least one responsum. For the other 18, [ten OC](oc-resp.json) and [eight YD](yd-resp.json) supplements supply a short excerpt, edition, license as recorded, lookup, text digest and a scope note. They include analogies. [YD 98:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-98-4) illustrates another distinction. Two measures can yield different numbers while a single commentator recommends them in different circumstances.

## Encoding a question

- `ask` fixes the proposition and `limit` supplies assumptions and scope. Facts must be independently switchable within the model. The first fact is the least significant bit. A clear checkbox takes the stated alternative or negates the assertion.
- Each `rules` entry holds an English label, a Hebrew label and one character per assignment in increasing mask order. With two facts the order is neither, first only, second only, both. `y` affirms the proposition, `n` denies it, and `?` leaves it open. These characters encode the researchers’ application of the cited texts.
- In OC 12:1, `ynnn` and `yyyy` start together. Breaking either additional marked end separates them. From mask 0 both 1 and 2 are equally close. The engine selects 1.
- The preferred target has both a yes and a no, even if a third answer is open. Where no such row exists, target a row with one definite answer and one open position. This occurs in EH 17:26, CM 312:7 and CM 334:4. Two open answers provide no agreement. All distances count toggles within the chosen finite model. The current state qualifies at distance zero.

## Verification

Run from the repository root with the pinned Lean toolchain and the usual site build inputs.

```sh
python3 site/build.py
node site/check-machloket.cjs
lake env lean site/dist/machloket/oc-12-1.lean
```

The compiler translates each table into Boolean decision trees. It calculates nearest witnesses separately in Python. It generates one Lean theorem per case and checks all of them together with `by decide`. Each standalone download includes the shared checker, the bilingual assumptions, attributed quotations, functions and theorem. The certificate checks the entire result table, whether any opposition exists, the target property, minimum distance and tie-break from every starting assignment. The independent Node test reconstructs the results and checks the files served by the site.

The [evidence digests](evidence.json) bind each model to its ordered views, sources, Arukh HaShulchan review and supplement. A change requires rechecking the quotations, speaker, scope, order and combinations. After review, update only the affected key using `evidence_hash(model, review, extra)` from the compiler, before the URL is added to the supplement. Keep the previous version in Git.

Additional checks use Sefaria and a local Playwright installation respectively.

```sh
python3 site/machloket.py
node site/check-machloket-browser.cjs
```

The first command compares the 18 supplemental passages against the digital texts, including category, edition, license, cleaned text hash and exact excerpt. The browser check exercises the controls and both languages. Set `MACHLOKET_BASE` to a deployed site URL ending in `#` to check that deployment.
