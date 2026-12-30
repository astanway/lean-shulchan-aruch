# Machloket models · מודלים למחלוקות

[Playground](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket) · [Compiler](../machloket.py) · [Lean checker](Engine.lean)

These are optional research interpretations, prepared with AI assistance and subject to scholarly review. They have no effect on the edition import, the baseline consistency scan or practical halakhah.

## Selection and evidence

Of 213 Beyond the Example questions, 90 have differing positions. Seven of these already had a paired Lean experiment, five had a Discoveries study, and two had both. The compiler selects the remaining 80 from the actual survey. Those earlier experiments ask their own questions and may cover only part of a disagreement.

[Orach Chayim](oc.json), [Yoreh De’ah](yd.json) and [Even HaEzer and Choshen Mishpat](civil.json) contain the bilingual models. Each position corresponds in order to the review’s named source, verbatim excerpt, direct or reported attribution and bilingual explanation. A reporter may appear alongside the authority being reported. The 176 positions count attributions. An author may appear more than once.

For 62 cases the earlier review already indexes at least one responsum. For the other 18, [ten OC](oc-resp.json) and [eight YD](yd-resp.json) supplements supply a short excerpt, edition, license as recorded, lookup, text digest and a scope note. They include analogies. [YD 98:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-98-4) illustrates another distinction. Two measures can yield different numbers while a single commentator recommends them in different circumstances.

## Encoding a question

- `ask` fixes the proposition and `limit` supplies assumptions and scope. Facts must be independently switchable within the model. The first fact is the least significant bit. A clear checkbox takes the stated alternative or negates the assertion.
- Each `rules` entry holds an English label, a Hebrew label and one character per assignment in increasing mask order. With two facts the order is neither, first only, second only, both. `y` affirms the proposition, `n` denies it, and `?` leaves it open. These characters encode the researchers’ application of the cited texts.
- In OC 12:1, `ynnn` and `yyyy` start together. Breaking either additional marked end separates them. From mask 0 both 1 and 2 are equally close. The engine selects 1.
- The preferred target has both a yes and a no, even if a third answer is open. Where no such row exists, target a row with one definite answer and one open position. All 80 current models have at least one opposing pair. The fallback remains available for future cases. Two open answers provide no agreement. All distances count toggles within the chosen finite model. The current state qualifies at distance zero.

## Three cases revisited

The [bilingual review](../beyond-rechecks.json) and [source ledger](../beyond-rechecks.tsv) add 30 digital citations and 26 print references. Page links include later editions of earlier works. The printed witnesses cover the disputed passages. The Prague-text Maharam responsum was checked digitally and through its quotation in the printed Ketzot. The restrictive reading attributed to Etzei Arazim was checked through the printed Teshuvot LaShoel. The original Beyond the Example classifications remain intact.

- **EH 17:26.** [Mas’at Binyamin §104](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_19553_163.pdf) explains the effect of intense cold. [Rashba on Yevamot 121a](https://www.sefaria.org/Rashba_on_Yevamot.121a.1) states a general land limit. [Marot HaTzovot §102](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_8519_178.pdf) extends it to cold and [reserves practical judgment](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_8519_181.pdf). The model adds the restrictive reading reported through [Teshuvot LaShoel §9](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_474_37.pdf) in [Mishpetei Uziel](https://www.sefaria.org/Mishpetei_Uziel%2C_Volume_I%2C_Yoreh_De%27ah.6.20). Uziel questions that reading in the next paragraph. Pitchei Teshuva’s proposed reconciliation concerns a different timeline after removal from water.
- **CM 312:7.** [Ketzot 316:2](https://www.sefaria.org/Ketzot_HaChoshen_on_Shulchan_Arukh%2C_Choshen_Mishpat.316.2.2) adopts permission even after prepayment. He applies the [case of a deceased tenant’s heirs](https://www.sefaria.org/Teshuvot_Maharam%2C_Prague_Edition.1002.1) to the tenant. The separate Cremona §259 answer leaves prepayment open. Compare the Jerusalem print of Pitchei Teshuva and Ketzot on PDF pages 401 and 408 in the playground. The model assumes separate premises and an equally suitable household and makes no claim about a refund.
- **CM 334:4.** The [Wilhermsdorf printing](https://iiif.nli.org.il/IIIFv21/FL84113759/full/max/0/default.jpg) puts the Rema’s general rule and the qualification in CM 335:1 on one page. [Chatam Sofer §176](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg) uses an analogy to a mohel. His treatment of a teacher known to prefer rest remains open. The new third switch distinguishes a continued group lesson from actual rest. [Arukh HaShulchan 335:5](https://www.sefaria.org/Arukh_HaShulchan%2C_Choshen_Mishpat.335.5) explicitly addresses the group.

### The teacher’s pay in CM 334:4

[Start with the ordinary case](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/0). Lessons have begun. The parent knew the illness recurs and could have warned the teacher. The teacher was unfamiliar with the risk. There is no special payment clause and the teacher has no continuing class.

- [Rosh, Bava Metzia 6:3](https://www.sefaria.org/Rosh_on_Bava_Metzia.6.3.1) reports R. Yoel awarding full pay because idleness harms Torah scholars. In Maharam, Berlin I §521, [p. 69](https://books.google.com/books?id=IKr9QJmD__wC&pg=PA69) gives R. Yechiel’s answer. [Page 70](https://books.google.com/books?id=IKr9QJmD__wC&pg=PA70) introduces a separate answer by Riva. Compare [Lemberg §470](https://www.sefaria.org/Teshuvot_Maharam%2C_Lemberg_Edition.470.1). We apply Riva’s warning clause to this recurring illness. He calls for assessing the wage as a פועל בטל. The two methods can yield the same sum.
- [Change only the teacher’s preference](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/1). Rema makes the individual preference relevant. The Taz quotes Rashba I §1190. We checked that attribution in the printed Taz. The [Warsaw 1883 parallel, 2a](https://books.google.com/books?id=fKXKWdZdwisC&pg=PA3), printed among responsa attributed to Ramban, concerns a group and a payment stipulation. It cannot serve as the printed witness for I §1190.
- In [Chatam Sofer CM §176, Vienna 5622, 66a](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg), the shochet knew the mohel’s particular eagerness. The teacher supplies an analogy. The later discussion of judicial valuation under CM 382 concerns the lost mitzvah. In [§161, 61b](https://iiif.nli.org.il/IIIFv21/FL83595893/full/max/0/default.jpg), the interruption of an annual teaching contract raises the separate question of income forgone.
- [Chatam Sofer on Bava Metzia 77b:3](https://www.sefaria.org/Chidushei_Chatam_Sofer_on_Bava_Metzia.77b.3) discusses the workers of Mehoza on 77a. Compare [Rosh and the adjacent Hagahot Ashri, PDF 308](https://www.ybt.org/Sources_Misc/Shas/16-Baba_Metziah-SHAS-small.pdf#page=308). After challenging the gloss he distinguishes compensation for other work forgone (שכר ביטול) from the premise of the analogy. CM 333:1 asks how much a worker would give up to avoid exertion. We checked the Chiddushim digitally only. None of the Chatam Sofer passages reviewed specifies the rate for a teacher known to prefer rest.

The [additional Lean checks](Teacher.lean.inc) isolate these claims. `ordinaryRate` checks the two reported positions on the ordinary facts. `preferenceUnderdetermined` shows that assigning either answer to the single open entry in Chatam Sofer’s column at setting 1 preserves every definite entry in that column. This is a property of the table. The model attributes neither hypothetical answer to him.

The second CM 334:4 review added 13 digital citations and 11 print references. The seven bilingual sections pair all 19 follow-up citations with 17 print references. Several excerpts can come from the same page. Run `python3 site/check_beyond_sources.py --teacher-only --online --scans` for this case.

Run `python3 site/check_beyond_sources.py --rechecks-only --online --scans` to retrieve these digital texts and printed witnesses. The optional scan check requires Poppler’s `pdfimages`. For HebrewBooks single-page PDFs the digest covers the embedded scan image because the service regenerates PDF metadata. For Maharam’s Berlin volume the digest covers the scan image linked by the Google Books page. Other digests cover the whole file. A digest verifies identity. Reading and attributing the passage requires visual review.

## Verification

Run from the repository root with the pinned Lean toolchain and the usual site build inputs.

```sh
python3 site/build.py
node site/check-machloket.cjs
lake env lean site/dist/machloket/oc-12-1.lean
```

The compiler translates each table into Boolean decision trees. It calculates nearest witnesses separately in Python. It generates a certificate theorem for each case and checks all of them together with `by decide`. Each standalone download includes the shared checker, the bilingual assumptions, attributed quotations, functions and theorem. The certificate checks the entire result table, whether any opposition exists, the target property, minimum distance and tie-break from every starting assignment. The independent Node test reconstructs the results and checks the files served by the site.

The [evidence digests](evidence.json) bind each model to its ordered views, sources, Arukh HaShulchan review and supplement. A change requires rechecking the quotations, speaker, scope, order and combinations. After review, update only the affected key using `evidence_hash(model, review, extra)` from the compiler, before the URL is added to the supplement. Keep the previous version in Git.

Additional checks use Sefaria and a local Playwright installation respectively.

```sh
python3 site/machloket.py
node site/check-machloket-browser.cjs
```

The first command compares the 18 supplemental passages against the digital texts, including category, edition, license, cleaned text hash and exact excerpt. The browser check exercises the controls and both languages. Set `MACHLOKET_BASE` to a deployed site URL ending in `#` to check that deployment.
