# Machloket models · מודלים למחלוקות

[Playground](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket) · [Compiler](../machloket.py) · [Lean checker](Engine.lean)

These are optional research interpretations, prepared with AI assistance and subject to scholarly review. They have no effect on the edition import, the baseline consistency scan or practical halakhah.

[Evidence before a finding of seclusion](#evidence-before-a-finding-of-seclusion) · [Independently supported suspicion](#independently-supported-suspicion) · [Seventh review](#seventh-review) · [עיון שביעי](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/seventh) · [Five-case index](#sixth-review)

Each review records results at that stage. The links open the current playground with earlier findings below the latest reading.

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
- **CM 334:4.** The [Wilhermsdorf printing](https://iiif.nli.org.il/IIIFv21/FL84113759/full/max/0/default.jpg) puts the Rema’s general rule and the qualification in CM 335:1 on one page. [Chatam Sofer §176](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg) uses an analogy to a mohel. For our conditional reading through Sema see the [fourth review](#fourth-review). The new third switch distinguishes a continued group lesson from actual rest. [Arukh HaShulchan 335:5](https://www.sefaria.org/Arukh_HaShulchan%2C_Choshen_Mishpat.335.5) explicitly addresses the group.

### The teacher’s pay in CM 334:4

[Start with the ordinary case](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/0). Lessons have begun. The parent knew the illness recurs and could have warned the teacher. The teacher was unfamiliar with the risk. There is no special payment clause and the teacher has no continuing class.

- [Rosh, Bava Metzia 6:3](https://www.sefaria.org/Rosh_on_Bava_Metzia.6.3.1) reports R. Yoel awarding full pay because idleness harms Torah scholars. In Maharam, Berlin I §521, [p. 69](https://books.google.com/books?id=IKr9QJmD__wC&pg=PA69) gives R. Yechiel’s answer. [Page 70](https://books.google.com/books?id=IKr9QJmD__wC&pg=PA70) introduces a separate answer by Riva. Compare [Lemberg §470](https://www.sefaria.org/Teshuvot_Maharam%2C_Lemberg_Edition.470.1). We apply Riva’s warning clause to this recurring illness. He calls for assessing the wage as a פועל בטל. The two methods can yield the same sum.
- [Change only the teacher’s preference](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/1). Rema makes the individual preference relevant. The printed Taz cites Rashba I §1190. The [Vienna numbering](#further-review) differs. The [Warsaw 1883 parallel, 2a](https://books.google.com/books?id=fKXKWdZdwisC&pg=PA3), printed among responsa attributed to Ramban, concerns a group and a payment stipulation. It cannot serve as the printed witness for I §1190.
- In [Chatam Sofer CM §176, Vienna 5622, 66a](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg), the shochet knew the mohel’s particular eagerness. The teacher supplies an analogy. The later discussion of judicial valuation under CM 382 concerns the lost mitzvah. In [§161, 61b](https://iiif.nli.org.il/IIIFv21/FL83595893/full/max/0/default.jpg), the interruption of an annual teaching contract raises the separate question of income forgone.
- [Chatam Sofer on Bava Metzia 77b:3](https://www.sefaria.org/Chidushei_Chatam_Sofer_on_Bava_Metzia.77b.3) discusses the workers of Mehoza on 77a. Compare [Rosh and the adjacent Hagahot Ashri, PDF 308](https://www.ybt.org/Sources_Misc/Shas/16-Baba_Metziah-SHAS-small.pdf#page=308). After challenging the gloss he distinguishes compensation for other work forgone (שכר ביטול) from the premise of the analogy. CM 333:1 asks how much a worker would give up to avoid exertion. We checked the Chiddushim digitally only. None of the Chatam Sofer passages reviewed specifies the rate for a teacher known to prefer rest.

The [additional Lean checks](Teacher.lean.inc) isolate these claims. `ordinaryRate` checks the two reported positions on the ordinary facts. `preferenceUnderdetermined` checks that either answer at setting 1 fits the earlier table, before applying Sema’s cross-reference. The updated `continuingClass` tests R. Yoel, Riva and Chatam Sofer separately. `combinedPreference` and `preservesFourth` show that the fourth review allowed either completion at setting 5. The [fifth review](#fifth-review) tests the purchase of a place in the shared lesson in `preferenceMatters`.

The second CM 334:4 review added 13 digital citations and 11 print references. The seven bilingual sections pair all 19 follow-up citations with 17 print references. Several excerpts can come from the same page. Run `python3 site/check_beyond_sources.py --teacher-only --online --scans` for this case.

Run `python3 site/check_beyond_sources.py --rechecks-only --online --scans` to retrieve these digital texts and printed witnesses. The optional scan check requires Poppler’s `pdfimages`. For HebrewBooks single-page PDFs the digest covers the embedded scan image because the service regenerates PDF metadata. For Maharam’s Berlin volume the digest covers the scan image linked by the Google Books page. Other digests cover the whole file. A digest verifies identity. Reading and attributing the passage requires visual review.

## Open answers revisited

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/review) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/review) · [Review notes and scans](open.json) · [Digital source ledger](open.tsv)

An answer is one position at one combination of facts. We followed up all 56 previously open answers in 20 cases. The 21 new answers are conditional inferences. At that stage 35 answers remained open in 16 cases. The table preserves that result before the [further review](#further-review). A question can still have opposing answers on one combination and incomplete evidence on another.

| Case | Reviewed | Inferred | Still open | Scope of the reading |
| --- | ---: | ---: | ---: | --- |
| [OC 587:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-587-2/2) | 2 | 1 | 1 | Bach’s direction of sound supports the follower who never gets ahead. Mishnah Berurah’s precaution during an uncertain exit remains open. |
| [OC 607:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-607-2/3) | 1 | 1 | 0 | Torah Temimah’s objection to the formula argument extends to another fixed list by analogy. |
| [OC 658:9](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-658-9/2) | 1 | 1 | 0 | Rashba discusses co-owners buying for the mitzvah. The model applies that reasoning to two families. |
| [YD 84:12](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-84-12/2) | 4 | 3 | 1 | The detached-fragment distinction changes the honey cases. The broad opinion on water still needs evidence. |
| [YD 87:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/5) | 8 | 4 | 4 | The Fürth heading and body differ. R. Nissim’s conjunctive reading yields four poultry answers. |
| [YD 94:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | 1 | 0 | 1 | A riveted joint tests transmission of flavor. The whole-spoon view lacks a specific statement on this dip. |
| [YD 201:71](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/3) | 4 | 1 | 3 | For Mishneh LaMelekh’s light impurity, both ways of treating the majority lead to the same outcome. |
| [YD 297:26](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-297-26/0) | 1 | 1 | 0 | On the assumption of apparent mixture, the two single rows fail the field test. |
| [YD 331:89](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/3) | 4 | 1 | 3 | Under Sirilio a rung within high walls supplies no exemption. Other ladder combinations remain open. |
| [EH 2:11](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | 1 | 0 | 1 | Beit Meir discusses divorce without deciding the effect of childbearing age. |
| [EH 17:26](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/1) | 3 | 2 | 1 | The timing hypothesis on land and the reported water-only objection give two conditional answers. |
| [EH 22:8](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | 1 | 0 | 1 | The usual visit leaves deterrence at an undisclosed address unanswered for Tosafot. |
| [EH 64:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-64-3/3) | 1 | 0 | 1 | A finished meal and one prepared but still to be served are distinct scenarios. |
| [EH 119:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | 1 | 0 | 1 | The sources distinguish living nearby from occasional entry. Prior suspicion remains a separate issue. |
| [CM 67:20](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | 4 | 0 | 4 | Place, delivery and speaking are different requirements. The letter alone remains untested for both earlier views. |
| [CM 209:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-209-2/0) | 1 | 0 | 1 | Be’er Yitzchak expressly discusses the completed sale. Advance approval remains open. |
| [CM 312:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-312-7/3) | 3 | 2 | 1 | A binding substitution clause supports permission even after prepayment. Maharam’s silence case remains open. |
| [CM 321:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-321-1/0) | 1 | 0 | 1 | The necessity of a spring can justify including it. An alternative water source need not imply exclusion. |
| [CM 333:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-333-4/0) | 2 | 2 | 0 | Two ceilings exclude a four-dinar award for a uniform quarter without fixing the amount payable. |
| [CM 334:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/5) | 12 | 2 | 10 | The continuing lesson and the warning clause give separate inferences for Rema and Riva. Chatam Sofer’s preference question remains open. |
| **Total** | **56** | **21** | **35** | |

### Reading the witnesses

In [Yam Shel Shlomo, Chullin 8:52, Fürth, 73a](https://books.google.com/books?id=EDZnAAAAcAAJ&pg=PP149), the heading uses בתוכן או בצידן and the body uses בתוכן ובצידן. [Lean](Almonds.lean.inc) checks that the inclusive and conjunctive readings differ precisely when just one location is used. The heading’s authorship and the intended scope of Taz’s abbreviated report stay open.

In CM 333:4, the printed Shakh gives six dinars in the cited passage. The digital Tosefta and Yerushalmi give five and three respectively. [Penei Moshe](https://www.sefaria.org/Penei_Moshe_on_Jerusalem_Talmud_Bava_Metzia.6.1.3.7) explicitly corrects the figure to six. The model uses the agreed price of the work and the amount left after completion costs as upper bounds. It leaves the textual variants visible.

The 92 digital citations include 33 responsa citations. The 43 printed excerpts point to 31 distinct page links. Some pages are later printings or reproduce a quoted position. Only the passages listed with page references were inspected in facsimile. For Teshuvot LaShoel §9, 16b, we inspected the archived HebrewBooks scan and checked its embedded image digest. HebrewBooks rate-limited a fresh request.

### Reproducing the first review

The authored tables retain the original question marks. In each note, `cells` lists zero-based pairs of position index and fact mask. `texts` and `pages` index that case’s sources and scans. The compiler applies an optional `answer` only to these cells, rejects overlap or omissions, and preserves uncertainty otherwise. The evidence hashes include the review. The standalone `reviewedAnswers` theorems check every studied entry. The Node test independently compares all outputs against the previous tables and notes.

Run `python3 site/check_beyond_sources.py --answers-only --online --scans` for the additional texts and scans. Add `--hebrewbooks-dir PATH` to reuse a local `474-38.pdf` if needed. Google Books links pin the returned image. Multiple excerpts can share a digest. The checks verify file identity and text matches. The attribution and the inference still require human judgment.

## Further review

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/deeper) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/deeper) · [Bilingual findings and scan links](deeper.json) · [Source ledger](deeper.tsv)

We checked all 35 remaining answers against additional commentaries and responsa. Each row links to a reviewed setting. Switch facts to see the other positions and their evidence. Five answers followed conditionally, leaving 30 open in 15 cases before the [third review](#third-review). These inferences are for study.

| Case | Reviewed | Inferred | Open | What the additional sources establish |
| --- | ---: | ---: | ---: | --- |
| [OC 587:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-587-2/2) | 1 | 0 | 1 | Sha’ar HaTziyun §13 questions an instantaneous echo. Following the blower can allow a longer delay. |
| [YD 84:12](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-84-12/3) | 1 | 1 | 0 | Shakh and Rashba support retaining the whole-object condition when the liquid changes to water. This removes one ground for doubt about fragments. |
| [YD 87:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/4) | 4 | 1 | 3 | Visible almonds inside the milk qualify for beef under R. Uziel’s reading of Rema. The reports of Maharshal and Taz leave placement in doubt. |
| [YD 94:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | 1 | 0 | 1 | Shakh discusses a knife handle with unknown depth. The spoon here has a known immersion depth. |
| [YD 201:71](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/2) | 3 | 0 | 3 | Taz and Mishneh LaMelekh distinguish a recognizable source, the bather’s prior status and the status of objects touched afterward. |
| [YD 331:89](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | 3 | 0 | 3 | Yachin distinguishes a landing from its ladder. Whether a fixed rung at canopy height forms a separate domain remains open. |
| [EH 2:11](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | 1 | 0 | 1 | Meiri emphasizes children and Rosh also fears abandonment. Beit Meir’s position when the second wife cannot conceive remains unclear. |
| [EH 17:26](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/3) | 1 | 0 | 1 | Rivash and Chatam Sofer make the timing of exposure and freezing critical. Finding a body frozen in the morning leaves the initial interval uncertain. |
| [EH 22:8](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | 1 | 0 | 1 | Chokhmat Adam requires knowledge of her whereabouts. Radbaz discusses permission to work away. Which condition Tosafot requires is unclear. |
| [EH 64:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-64-3/3) | 1 | 0 | 1 | The students discuss a ready feast in Ketubot 3a. Their discussion of Saturday night on 5a leaves the exception unstated. |
| [EH 119:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | 1 | 0 | 1 | Terumat HaDeshen discusses a disregarded warning. A rumor alone leaves the case of residence unsettled. |
| [CM 67:20](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | 4 | 0 | 4 | Penei Moshe reads the Rome passage as allowing written transfer. That leaves the earlier positions on writing in person and at a distance distinct. |
| [CM 209:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-209-2/0) | 1 | 0 | 1 | B’Mareh HaBazak recommends three appraisers prospectively. Be’er Yitzchak deals with a completed sale. |
| [CM 312:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-312-7/1) | 1 | 0 | 1 | Arukh HaShulchan suggests that death may explain the rule for prepaid rent. Extending it to a living tenant remains disputed. |
| [CM 321:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-321-1/0) | 1 | 0 | 1 | Pitchei Teshuva prints both §38 and §58 for Ra’anach. The argument turns on need for water and leaves an alternative canal untested. |
| [CM 334:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/4) | 10 | 3 | 7 | Rashba’s continuing class supports two full-rate answers. Prisha’s exception supports an assessment for a teacher who prefers and receives rest. Seven settings by position remain open. |
| **Total** | **35** | **5** | **30** | |

### Checking the printed references

The [printed Taz on CM 334:4](https://upload.wikimedia.org/wikipedia/commons/7/79/%D7%A9%D7%95%D7%9C%D7%97%D7%9F_%D7%A2%D7%A8%D7%95%D7%9A_%D7%97%D7%95%D7%A9%D7%9F_%D7%9E%D7%A9%D7%A4%D7%98_%D7%97%D7%9C%D7%A7_%D7%A9%D7%9C%D7%99%D7%A9%D7%99.pdf#page=433) gives אלף ק״צ. In Rashba I, Vienna 1812, [§1190](https://books.google.com/books?id=mqusNKmryn0C&pg=PT134) concerns a different question. [§1157](https://books.google.com/books?id=mqusNKmryn0C&pg=PT120) matches the teacher passage. Compare [§643](https://books.google.com/books?id=mqusNKmryn0C&pg=PT31) on preference and [§1042](https://books.google.com/books?id=mqusNKmryn0C&pg=PT98) on a teacher still teaching. The last text distinguishes continuing work from actual idleness. We apply that distinction when the same class continues at full effort and no replacement payment offsets the fee.

At [setting 1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/1) we read R. Yoel’s reported rule through [Prisha on the Tur](https://www.sefaria.org/Prisha%2C_Choshen_Mishpat.334.6.1). Prisha explicitly excepts a teacher who prefers idleness. This is a later interpretation of the report. This review left Chatam Sofer’s answer at this setting open.

For CM 321:1 the two citations to Ra’anach occur in [Pitchei Teshuva on 18b](https://upload.wikimedia.org/wikipedia/commons/7/79/%D7%A9%D7%95%D7%9C%D7%97%D7%9F_%D7%A2%D7%A8%D7%95%D7%9A_%D7%97%D7%95%D7%A9%D7%9F_%D7%9E%D7%A9%D7%A4%D7%98_%D7%97%D7%9C%D7%A7_%D7%A9%D7%9C%D7%99%D7%A9%D7%99.pdf#page=416) and [the continuation on 19a](https://upload.wikimedia.org/wikipedia/commons/7/79/%D7%A9%D7%95%D7%9C%D7%97%D7%9F_%D7%A2%D7%A8%D7%95%D7%9A_%D7%97%D7%95%D7%A9%D7%9F_%D7%9E%D7%A9%D7%A4%D7%98_%D7%97%D7%9C%D7%A7_%D7%A9%D7%9C%D7%99%D7%A9%D7%99.pdf#page=417). The [third review](#third-review) confirms the relevant passage under §38 in the Constantinople print. Both numbers remain visible in the earlier evidence.

The ledger covers 80 digital citations, including 25 responsa citations. The 34 print excerpts link to 28 distinct pages. These are scans of the indicated printed witnesses, including later editions and reports of earlier texts. A print check applies only to the passage identified on that page.

### Reproducing the further review

Run `python3 site/check_beyond_sources.py --deeper-only --online --scans` for this round. The compiler applies `deeper.json` after `open.json` and requires exactly one review for each answer still open at that point. In the standalone downloads, `reviewedAnswers` checks the current results for the original 56 entries and `furtherReview` checks the 35 revisited here. Lean checks the encoded answers. Evaluating the readings requires source review.

## Third review

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/third) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/third) · [Individual findings and printed witnesses](third.json) · [Digital source ledger](third.tsv)

Each of the 30 answers has a separate bilingual note, with the text and printed passages used to evaluate that position on that combination of facts. The four new answers are conditional inferences. That left 26 answers open across 14 cases. The three rounds together support 30 of the original 56 open answers.

| Case | Reviewed | Inferred | Open | What changed or remains uncertain |
| --- | ---: | ---: | ---: | --- |
| [OC 587:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-587-2/2) | 1 | 0 | 1 | Mishnah Berurah §§10 and 16 distinguish hearing the whole blast from hearing an echo at the end. Following the blower does not establish the interval below the rim. |
| [YD 87:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/4) | 3 | 1 | 2 | Taz endorses Rema and says to put almonds “there”. We count visible almonds in the milk for beef on the recognition reading. Maharshal’s two answers remain open. |
| [YD 94:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | 1 | 0 | 1 | Arukh HaShulchan and Kereti differ on transfer above the dip line. The rivet at a known depth remains untested. |
| [YD 201:71](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/2) | 3 | 0 | 3 | Yachin and Maharsham help separate actual coverage, a prior state of impurity and the location of the deficient pool. |
| [YD 331:89](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | 3 | 0 | 3 | A permanent rung need not form a separate domain. The evidence distinguishes the picker’s position, the canopy and the height of the walls. |
| [EH 2:11](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | 1 | 0 | 1 | Beit Meir weighs the child-support concern in betrothal. Two ongoing marriages where the second wife cannot conceive pose a different question. |
| [EH 17:26](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/3) | 1 | 0 | 1 | The printed Mas’at Binyamin juxtaposes the risk of delay and the effect of freezing. A frozen body the next morning cannot by itself date the freezing. |
| [EH 22:8](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | 1 | 0 | 1 | Fear of discovery and knowledge of location are distinct. The later discussions leave Tosafot’s requirement unsettled. |
| [EH 64:3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-64-3/3) | 1 | 0 | 1 | Hafla’ah considers the slaughter risk even where bread was baked. The wedding feast and the subsequent meal need separate evidence. |
| [EH 119:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | 1 | 0 | 1 | Yam Shel Shlomo quotes permission for distant homes. The report omits the effect of prior suspicion. |
| [CM 67:20](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | 4 | 0 | 4 | Evidence that witnesses can record a transfer does not settle whether the lender can effect it in writing, in person or at a distance. |
| [CM 209:2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-209-2/0) | 1 | 0 | 1 | Be’er Yitzchak addresses a sale already made. His position on drafting a collective description in advance remains open. |
| [CM 312:7](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-312-7/1) | 1 | 1 | 0 | On the fuller Prague text, we infer that the acquired term remains transferable if full prepayment leaves it intact. No release or refund is assumed. |
| [CM 321:1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-321-1/0) | 1 | 0 | 1 | Ra’anach expressly addresses another water source when discussing the rent deduction. The scope of a silent lease remains open. |
| [CM 334:4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/4) | 7 | 2 | 5 | On Tashbetz’s equal-effort argument, the reading of R. Yoel gives full pay in both continuing-class settings. Three answers for Chatam Sofer and two for Riva remain open. |
| **Total** | **30** | **4** | **26** | |

### Printed passages that changed the reading

- **CM 321:1.** The page headed שאלה לח in [Ra’anach I, Constantinople, 68a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_44359_147.pdf) ties the river to the field’s need and use on the right. The left column discusses a smaller spring failing while irrigation from a larger river remains possible with effort. The denial of a rent deduction does not tell us whether the tenant acquired rights in that spring. We retain the open answer.
- **CM 312:7.** Maharam’s Prague collection in the Budapest printing gives the [widow’s case and the unstipulated lease](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_43090_193.pdf) and [acquisition of the term](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_43090_194.pdf). We distinguish payment as a means of acquisition from full prepayment. The latter is an inference for an acquired term in a separate home with a comparable replacement household.
- **CM 334:4.** [Tashbetz I §64, Lemberg](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1381_54.pdf) cites R. Yoel on idleness and then compares teaching nine pupils with teaching ten. We attribute the group argument to Tashbetz. We assume unchanged effort and no replacement income. [Chatam Sofer §164, Vienna, 62b](https://iiif.nli.org.il/IIIFv21/FL83595895/full/max/0/default.jpg) distinguishes lost earnings from lost study time. The [continuingClass theorem](Teacher.lean.inc) tests how our extension depends on knowledge of the illness and now incorporates the [fourth review](#fourth-review).
- **YD 87:3.** On the [same printed page](https://upload.wikimedia.org/wikipedia/commons/e/e5/%D7%A9%D7%95%D7%9C%D7%97%D7%9F_%D7%A2%D7%A8%D7%95%D7%9A_%D7%99%D7%95%D7%A8%D7%94_%D7%93%D7%A2%D7%94_%D7%97%D7%9C%D7%A7_%D7%A9%D7%A0%D7%99.pdf#page=112) Taz endorses Rema and uses the word שם. The inference assumes that a recognizable sign suffices. Peri Megadim’s placement on the rim and the [different formulations in Yam Shel Shlomo](https://books.google.com/books?id=EDZnAAAAcAAJ&pg=PP149) remain available for comparison.
- **CM 209:2.** Compare [Be’er Yitzchak OC §3, Königsberg, 8a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1024_21.pdf) with [§6, 13b](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1024_32.pdf). Both help date the question relative to the sale. This stage left the prospective drafting question unresolved.

The 76 digital citations include 28 responsa citations. The 37 printed excerpts link to 30 distinct pages. They include original printings, later editions and printed reports of earlier authors. A scan check applies to the cited passage only. Digital quotations and printed readings have separate source records.

### Reproducing the third review

Run `python3 site/check_beyond_sources.py --third-only --online --scans` to verify the text and file digests. The publisher applies `third.json` only to answers left open by the preceding two layers. The `thirdReview` theorem checks the current result for each of these 30 answers. The earlier notes preserve the history, and the Lean checks use the current table. The proofs check the formal model. The attribution and interpretation still require scholarly review.

## Fourth review

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/fourth) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/fourth) · [Individual findings and scans](fourth.json) · [Digital source ledger](fourth.tsv)

We rechecked all 26 open answers across 14 cases. Each link below selects the facts for a single position. The last column tests the proposed reading or identifies evidence still needed. Eight conditional inferences left 18 open answers across 12 cases. Across all four reviews, 38 of the original 56 open answers now have conditional results. The filters for earlier reviews preserve their original counts.

בכל אחת מ־26 התשובות בדקנו גם מה עשוי לשנות את המסקנה. נוספו שמונה הסקות מותנות. נשארו פתוחות שבע תשובות ביורה דעה, חמש באבן העזר ושש בחושן משפט. הקישורים מובילים לצירוף העובדות המדויק. בחרו בעברית כדי לקרוא את הנימוקים בעברית.

| Case and setting | Position | Conditional result | What could change the reading? |
|---|---|---|---|
| [OC 587:2 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/oc-587-2/2) | Mishnah Berurah · precaution | Yes | The same printed paragraph exempts a second-day doubt. A hairbreadth delay by itself does not establish the genuine doubt assumed here (Sha’ar HaTziyun 587:13). |
| [YD 87:3 · 4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/4) | Maharshal via Taz | Open | Arukh HaShulchan distinguishes serving from cooking. Be’er Sheva warns that a diner may mistake one for the other. Neither specifies Maharshal’s placement for beef. |
| [YD 87:3 · 5](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/5) | Maharshal via Taz | Open | Yad Ephraim reports distinctive serving dishes as an even stronger sign in another setting. That tests visibility without deciding whether Maharshal requires a second sign. |
| [YD 94:1 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | Strict view in Arukh HaShulchan | Open | Even the requirement to purge handles can follow from direct spills, as Taz explains, so it cannot establish release across a dry rivet. |
| [YD 201:71 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/2) | Taz | Yes | The bather went to the water in place. Rav Pealim’s objection about a mixture identified only later would require different facts. |
| [YD 201:71 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/3) | Taz | Yes | Arukh HaShulchan defends Taz by distinguishing impurity wholly of rabbinic origin. That narrower reading would exclude this case. |
| [YD 201:71 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/2) | Mishneh LaMelekh | Open | Noda BiYehudah tests fixed members of a household. A ruling by Mishneh LaMelekh extending fixed selection to bodily entry would bridge the gap. |
| [YD 331:89 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | Sirilio in Melekhet Shelomoh | Open | The Tosefta exempts a roof, but R. Yehosef in Melekhet Shelomoh asks how the figs reached it. Elevation alone cannot supply a ruling for a rung. |
| [YD 331:89 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | Derekh Emunah in Ohalei Zeraim | Open | R. Akiva Eiger tests a tree used as a ladder for an eruv. Functional equivalence for climbing does not establish a place for eating. |
| [YD 331:89 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/3) | Derekh Emunah in Ohalei Zeraim | Open | Schreiber asks about the chair and expressly extends the tree rule to high walls. He does not expressly give the chair or a fixed rung the tree’s status. |
| [CM 67:20 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | R. Yechiel | Open | Chatam Sofer’s form identifies the handwriting and adds the judges’ certification, so the letter alone remains untested. |
| [CM 67:20 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/3) | R. Yechiel | Open | Ran attributes legal force to the formal instrument. Equating the lender’s silent note with that instrument requires a separate premise. |
| [CM 67:20 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | Mordechai | Open | Removing the two signatures also removes the safeguard in that procedure. Chatam Sofer instead adds judicial certification. |
| [CM 67:20 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/3) | Mordechai | Open | Speech can stand in for the formal document. The converse claim that any writing can stand in for speech does not follow. |
| [CM 209:2 · 0](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-209-2/0) | Be’er Yitzchak | No | The question itself was retrospective, so “after the fact” might just describe the facts. We give weight to the contrast introduced by “but” and the repeated restriction. This is a drafting inference only. |
| [CM 321:1 · 0](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-321-1/0) | Ra’anach via Chatam Sofer | Open | Maharshakh II §198, cited by Chatam Sofer, considers a district-wide relocation of trading stalls. Its rent question cannot establish which facilities a lease includes. |
| [CM 334:4 · 1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/1) | Chatam Sofer · CM 176 | No | Section 91 distinguishes an agreed fee from valuation. A fixed fee by itself does not settle a cancelled hour. If §176 uses only a general presumption, the earlier open answer stands. |
| [CM 334:4 · 4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/4) | Chatam Sofer · CM 176 | Yes | Section 108 distinguishes the promise to each scholar from a shared sum. A contract for personal supervision, as discussed in §161, would require a separate inquiry. |
| [CM 334:4 · 5](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/5) | Chatam Sofer · CM 176 | Open | Treating the exception as limited to actual rest would answer yes. Applying that reconciliation to Chatam Sofer requires a further inference beyond his citation. |
| [CM 334:4 · 4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/4) | Riva via Maharam | No | The counterexample is Tashbetz’s class of nine instead of ten. Equal effort may make the deduction zero. That still permits Riva’s valuation method. |
| [CM 334:4 · 5](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/5) | Riva via Maharam | No | No break occurred. The answer concerns the need to assess, and never establishes a positive deduction. Neither printing expressly addresses a continuing class. |
| [EH 2:11 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | Beit Meir’s proposal | Open | In EH 13 Beit Meir considers extending a nursing safeguard uniformly to pregnant women. Loss of one risk alone does not secure an exception. |
| [EH 17:26 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/3) | Beit Shmuel | Open | Even the stronger protection of ice in §78 helps only if it began before the face changed. Continuous frost does not date the freezing of this body. |
| [EH 22:8 · 1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | Tosafot via Beit Shmuel | Open | Petach Einayim distinguishes versions of Tosafot on Sotah. Even the parallel that permits ordinary seclusion never says whether the husband knew where to find her. |
| [EH 64:3 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-64-3/3) | Students of Rabbeinu Yonah | Open | The printed Arukh HaShulchan relies on the bride taking charge of the feast. Finishing early does not imply that change. |
| [EH 119:7 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | Terumat HaDeshen | Open | The printed Arukh HaShulchan resists extending the restriction to a marriage between their children, where the concern is future contact. That leaves prior suspicion untested. |

### Sources behind the eight inferences

- **OC 587:2.** [Mishnah Berurah 585:5](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_14166_115.pdf) distinguishes first-day doubt from second-day doubt. The [day comparison](Shofar.lean.inc) assumes genuine doubt about hearing the whole blast. It excludes a blast known to be invalid.
- **YD 201:71.** We apply Taz’s treatment of a fixed choice where the deficient pool was identifiable at immersion. The light case also depends on his appeal to R. Yose. Compare [Arukh HaShulchan’s narrower reading](https://upload.wikimedia.org/wikipedia/commons/0/0c/AHS-YD-B-HB14244.pdf#page=190).
- **CM 209:2.** [Be’er Yitzchak OC §6, Königsberg, 13b](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1024_32.pdf) quotes the listing requirement before introducing relief after the fact. The model retains that drafting instruction and separately accepts the completed sale with its safeguards.
- **CM 334:4.** [Sema 334:13](https://upload.wikimedia.org/wikipedia/commons/7/79/%D7%A9%D7%95%D7%9C%D7%97%D7%9F_%D7%A2%D7%A8%D7%95%D7%9A_%D7%97%D7%95%D7%A9%D7%9F_%D7%9E%D7%A9%D7%A4%D7%98_%D7%97%D7%9C%D7%A7_%D7%A9%D7%9C%D7%99%D7%A9%D7%99.pdf#page=433) points to the details in Rema 335:1. Reading [Chatam Sofer §176](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg) through that cross-reference gives the two single-condition results. He discusses a mohel. For Riva, both [Lemberg §470](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1137_108.pdf) and [Berlin §521](https://books.google.com/books?id=IKr9QJmD__wC&pg=PA70) attach the interruption to the pupil. We therefore apply the assessment method in both group settings. The assessment could yield full pay.

The 78 digital citations include 28 responsa citations. The 33 print excerpts link to 25 distinct pages, including original printings, reprints and later reports. The scan labels identify the actual witnesses. Some responsa test an analogy or premise. The readings remain proposals for scholarly review.

Run `python3 site/check_beyond_sources.py --fourth-only --online --scans` to check the digital passages and scan digests. Each fourth-review answer must link to commentary, a responsum and a scan. The compiler also requires a separate bilingual note and test for every previously open answer. The `fourthReview` theorems check the new table, including its unknowns. The browser test checks the text, citations, filters and results in both languages.

## Fifth review

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/fifth) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/fifth) · [Bilingual findings and witnesses](fifth.json) · [Digital source ledger](fifth.tsv)

All 18 answers across 12 cases received individual readings and a second test. Thirteen conditional results left five answers open at that stage. The [sixth review](#sixth-review) revisits those five. Each row links to the facts used. The result answers the question displayed there. For instance, a “No” on a particular description of a transaction need not invalidate the transaction.

נבדקו בנפרד 18 תשובות ב־12 מקרים. נוספו 13 מסקנות מותנות. נותרו שתי שאלות ביורה דעה ושלוש באבן העזר. חמשתן נבדקו מחדש בעיון השישי. השוו גם את התעתיק של בית אפרים לעד הדפוס של בית שמואל באבן העזר יז כו.

| Case and setting | Position | Result | Evidence and limits |
|---|---|---|---|
| [YD 87:3 · 4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/4) | Maharshal via Taz | Open | The common prohibition favors one rule. The extra concern about poultry could explain a stricter display there alone. Neither passage states where almonds must go with beef. |
| [YD 87:3 · 5](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/5) | Maharshal via Taz | No | Bach’s “there” and Rav Pealim’s analogy leave room for an internal sign. Although §52 points forward to §101, the explicit return reference is in §102 and specifies the rim. |
| [YD 94:1 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | Strict view in Arukh HaShulchan | Open | Maharam reports purging pans with riveted rims by the way they absorbed. This tests a composite utensil, but leaves dry transfer between parts unmeasured. R. Peretz’s classification of this joint remains decisive. |
| [YD 201:71 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-201-71/2) | Mishneh LaMelekh | Yes | Mishneh LaMelekh discusses public space when someone may have contracted impurity. We transfer only the fixed-contact test. The outcome for purification comes from his immersion discussion. He does not expressly address three pools. |
| [YD 331:89 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | Sirilio in Melekhet Shelomoh | Yes | Rav Pealim presumes a thrown object descended inside. The figs stay aloft. If low walls are only a prerequisite for exemption on the tree itself, Sirilio’s report leaves the rung undecided. |
| [YD 331:89 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/2) | Derekh Emunah in Ohalei Zeraim | No | Schmidt expressly leaves a fixed ladder in doubt. Our inference assumes that fastening an access rung does not create a separate place. Derekh Emunah gives no explicit ladder ruling here. |
| [YD 331:89 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-331-89/3) | Derekh Emunah in Ohalei Zeraim | No | Chatam Sofer considers a view treating rungs as the essential part of a ladder for utensil law. That need not give the rung independent space for tithes. Schmidt’s question about permanence still tests this assumption. |
| [CM 67:20 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | R. Yechiel | Yes | Paz §2 describes R. Yechiel as requiring a face-to-face declaration. Paz §4 cites Chatam Sofer, but §113 takes the letter as a request and requires the court to draw up a prozbul. That stricter test gives no for the letter alone. |
| [CM 67:20 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/3) | R. Yechiel | Yes | Rivash says “said”. Chatam Sofer entertains a speech requirement. Beit Shmuel records disagreement over written instructions for divorce, where Paz identifies an additional requirement of specific intent. |
| [CM 67:20 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/2) | Mordechai | Yes | Bach explains a spoken transfer before witnesses. Penei Yehoshua could mean a formal document. Chatam Sofer requires the judges to draw one up. Only the additional equivalence of writing and speech supports the lender’s letter alone. |
| [CM 67:20 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-67-20/3) | Mordechai | Yes | The divorce analogy in Pitchei Teshuva concerns exceptional hardship. Paz’s broader argument rests on the absence of a special writing requirement here. If speech itself is indispensable, presence cannot replace it. |
| [CM 321:1 · 0](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-321-1/0) | Ra’anach via Chatam Sofer | Yes | If “need” means indispensable, the conclusion fails. Rashi’s tree adds easy fruit, and his rent discussion concerns a premium. Taz tests extra work. Rashba allows custom to supply terms, but we assume no separate local rule. |
| [CM 334:4 · 5](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/cm-334-4/5) | Chatam Sofer · CM 176 | Yes | If the parent bought personal supervision (§161), teaching the others does not deliver it. Even equal effort could then produce full pay only after assessment. Chatam Sofer never decides this combination explicitly. |
| [EH 2:11 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | Beit Meir’s proposal | Open | The sibling risk disappears. Yet B’Mareh HaBazak records a uniform-rule objection in another marriage safeguard involving an elderly woman. We need the scope of this particular decree. |
| [EH 17:26 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/3) | Beit Shmuel | No | Beit Ephraim ultimately allows reliance with corroboration, including explicit testimony of no swelling. The hypothetical offers only cold and later ice. The timing extension is ours. |
| [EH 22:8 · 1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | Tosafot via Beit Shmuel | Open | The school example concerns a wife guarding her husband. Tosafot reject Rashi’s result, but the text does not say whether they also reject his explanation. |
| [EH 64:3 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-64-3/3) | Students of Rabbeinu Yonah | No | An individual-risk reading would allow a fully prepared meal. Shoel uMeshiv considers dispensing with a meal by consent. That is a different case and the students never specify this exception. |
| [EH 119:7 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | Terumat HaDeshen | Open | If distance alone controlled, permission would persist. If suspicion indicated more frequent contact, the village rationale might apply. The index records no test for suspicion. |

### What the sources establish

- **YD 87:3.** In [§52](https://books.google.com/books?id=EDZnAAAAcAAJ&pg=PP149) the heading and body use different conjunctions. In [§102](https://books.google.com/books?id=EDZnAAAAcAAJ&pg=PP172) Maharshal refers back to §52 and specifies the rim for chicken. Compare the [Stettin text](https://www.sefaria.org/Yam_shel_Shelomoh_on_Chullin.8.102.2) and [three placement tests](Almonds.lean.inc). Applying this to beef would require an additional premise.
- **YD 201:71 and 331:89.** We apply the fixed-contact analogy to the bather only where the deficiency was already identifiable. For the fig picker, Sirilio’s low walls delimit protected space on our reading. In the reading through Derekh Emunah, a bare rung provides access without a separate landing. Permanent attachment remains an explicit objection in [Ohalei Zeraim 148](https://drive.google.com/file/d/1YHJJh53N25am8lzdkSr3ommUkkLjPuBM/view).
- **CM 67:20.** [R. Baruch Paz, §§2–4](https://www.yeshiva.org.il/Psakim/File/13815) distinguishes delivery of the lender’s own writing from an agent speaking. We apply that reasoning to a scholar whose declaration reaches a consenting court in time. [Chatam Sofer §113](https://iiif.nli.org.il/IIIFv21/FL83595861/full/max/0/default.jpg) had the court issue a document. A stricter physical-presence requirement changes [one setting](Prozbul.lean.inc).
- **CM 321:1 and 334:4.** Under [Ra’anach §38](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_44359_147.pdf) we separate the spring normally used from the availability of rent relief. In [Chatam Sofer §1](https://iiif.nli.org.il/IIIFv21/FL83595773/full/max/0/default.jpg) an unavoidable interruption does not itself constitute performance. We read [§176](https://iiif.nli.org.il/IIIFv21/FL83595902/full/max/0/default.jpg) on the premise that a purchased group hour was fully delivered. A contract for personal supervision could differ.
- **EH 17:26 and 64:3.** Beit Shmuel’s strict treatment of doubtful delay and Beit Ephraim’s distinction between early and late evidence of freezing inform the first inference. For the second, we read the [students of Rabbeinu Yonah](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_14108_46.pdf) as distinguishing nights even if a particular meal is ready but has yet to be served.

### Verification and remaining gaps

The ledger has 60 citations, including 17 responsa. We also read the Paz article manually. The initial 26 printed excerpts covered 22 distinct pages, including original printings, reprints and later reports. In EH 17:26 we initially compared Beit Shmuel in print with three passages from a transcription of Beit Ephraim. [Five further print excerpts](#beit-ephraim-in-print) now document the Lemberg check alongside the transcription.

Run `python3 site/check_beyond_sources.py --fifth-only --online --scans` to verify the ledger and file digests. Paz’s article blocks automated retrieval. The evidence digest pins the manually reviewed reference and wording. Each note must include a commentary, a responsum and print evidence. The new `fifthReview` theorems check the individual results.

At this stage, the two YD rows already contained opposing answers. In each of the three EH rows, Yes would produce opposition and No would leave agreement. The historical filter preserves the five gaps.

## Sixth review

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/sixth) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/sixth) · [Bilingual findings and print excerpts](sixth.json) · [Source ledger](sixth.tsv)

The five settings below each have a fresh commentary, a responsum, a printed witness and a competing reading. The 23 digital references include eight responsa. The 13 printed excerpts include early editions and later printings. Four conditional inferences bring the total to 55 of 56. Each answer applies to the question and position in its row. The Lean checks verify the consequences of these interpretations.

נבדקו חמש התשובות הנותרות בעזרת 23 הפניות דיגיטליות, מהן שמונה לשו״ת, ו־13 קטעי דפוס. נוספו ארבע הסקות מותנות. באבן העזר קיט, ז נותרה שאלה אחת פתוחה. האם החשד נובע מביקורים מותרים בלבד או שהוא מעיד על קשר תכוף בין הגרושים? שתי האפשרויות נבדקות בקובץ Lean.

| Setting | Conditional result | What supports it | What could change it |
|---|---|---|---|
| [YD 87:3 · 4](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-87-3/4) | **No** for beef with almonds in the milk alone | We take Shakh’s comparison to Be’er Sheva §17 to include placement on the rim. Compare Mishneh LaMelekh 6:1 and Yad Ephraim 87:23. | Shakh could mean only the need for a sign. Maharshal names poultry in §102. The [sharedRim theorem](Almonds.lean.inc) checks our extension to beef. |
| [YD 94:1 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/yd-94-1/2) | **Yes** for the strict view reported by Arukh HaShulchan | We treat a permanently riveted metal handle as part of one spoon, hot throughout. Compare OC 451:22, 26 and YD 120:16. | Immersion and cleaning rules alone cannot establish taste transfer. R. Akiva Eiger suggests two vessels. Chatam Sofer YD §82 discounts steam alone. |
| [EH 2:11 · 2](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-2-11/2) | **Yes** under Beit Meir’s proposed restriction on concurrent marriages | The Lemberg 1860 discussions in EH 2, 13 and 55 support a rule defined by marital status. We tentatively keep the second marriage within that class even past childbearing. | The sibling risk disappears entirely. Tashbetz excludes this case. Mishpetei Uziel and B’Mareh HaBazak address a different waiting period. |
| [EH 22:8 · 1](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-22-8/1) | **No** on Binat Adam’s reading of Tosafot | [§27 in print](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_24603_72.pdf) cites permission and immediately questions it when the husband cannot locate his wife. | Tosafot do not specify this fact. Radbaz III §919 discusses work away from home with additional safeguards. |
| [EH 119:7 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) | **Open** for Terumat HaDeshen | [Venice §243](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_272.pdf) permits separated homes across a public road. [§222](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_80.pdf) and [§226](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_83.pdf) assess rumors about marital status. | The facts do not say what prompted the suspicion. Reports of permitted business visits and evidence of frequent contact could have different implications for preventive separation. |

At the sixth review two hypotheses agreed on every other setting. We left the source of suspicion unspecified. The [seventh review](#seventh-review) preserves that result in `sixth` and tests what changes with a narrower premise.

### Beit Ephraim in print

[Read the title page and folio 39](https://matanpaul.github.io/lean-shulchan-aruch/beit-ephraim-1818.pdf) · [EH 17:26 · 3](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-17-26/3) · [בעברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/eh-17-26/3)

This check adds evidence to an earlier answer. The [title page](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_15099_1.pdf), [39a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_15099_85.pdf) and [39b](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_15099_86.pdf) come from HebrewBooks 15099. We compared a second copy of the same Lemberg 1818 printing, HebrewBooks 19558, [39a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_19558_84.pdf) and [39b](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_19558_85.pdf).

Both copies confirm the three passages in EH I §14 on freezing at recovery, uncertain delay and testimony about swelling. Both include אח״כ (“afterwards”) in a further comparison of doubts on 39b. The digital transcript omits that word. Beit Ephraim relies on corroboration missing from the example. The answer at setting 3 stays unchanged.

Run `python3 site/check_beyond_sources.py --sixth-only --online --scans` to check the new citations and page digests. Use `--fifth-only` in place of `--sixth-only` for the Lemberg pages. That check also uses Poppler’s `pdfimages` to compare the three images in the local PDF against the source scans.

## Seventh review

[EH 119:7 in English](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3) · [אבן העזר קיט, ז](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/eh-119-7/3) · [Venice scans](https://matanpaul.github.io/lean-shulchan-aruch/terumat-hadeshen-venice.pdf) · [Bilingual findings](seventh.json) · [Source ledger](seventh.tsv)

**What did the neighbors see?** The woman has remarried. Hers and her former husband’s are the only two Jewish households in town. Their houses are distant, separated by a public road. Suppose the entire basis of the suspicion is that the former husband visits the new husband repeatedly on business.

We infer **Yes** for clear permission to live in these houses on our reading of Terumat HaDeshen. Chelkat Mechokek gives **No** to clear permission, leaving room for further inquiry. Neither answer declares what to do in practice. Terumat HaDeshen never explicitly addresses prior suspicion in §243. The inference depends on the report adding no independent fact.

לפי הקריאה המוצעת בתרומת הדשן, רינון שנובע רק מביקורי המסחר אצל הבעל השני אינו משנה את היתר המגורים בבתים המרוחקים שרשות הרבים מפסיקה ביניהם. החלקת מחוקק מפקפק בהיתר פשוט, בייחוד כשיש רינון. אם אין יודעים מה מקור החשד או שיש לחשד ביסוס נוסף, שאלת המגורים נשארת פתוחה. דין משא ומתן ישיר בין הגרושים נידון בנפרד.

### Reading the printed responsum

1. In [Venice §243, left column](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_272.pdf), the question describes repeated business visits of one or two hours. The reply says two or three. Both passages concern Reuven visiting Shimon, the new husband. No numerical limit follows. The reply first addresses the homes, the public road and the ordinary social contacts available in town. It then addresses entry and distinguishes direct dealings between the former spouses.
2. [R. Azaria Ariel](https://www.yeshiva.org.il/ask/106029) points out that the precedent in Pesachim 110b involves daily visits. [Rashbam](https://www.sefaria.org/Rashbam_on_Pesachim.110b.7.2) locates them in a shop. That limits the analogy to a private visit. The earlier argument about the public road stands separately. Taz EH 119:16 also considers the scarcity of passersby in a small village.
3. The end of §242 concerns a proposed analogy about a ketubah. In [§244](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_273.pdf) a specific warning was defied. Taz EH 22:8 and Chelkat Mechokek 22:13 differ over extending this concern to familiarity where a door opens to the street. The [Pesakim §209](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11932_69.pdf) discussion of sanctions assumes a judge has grounds to believe an accusation. Ritva on Kiddushin 81a discusses supported or persistent reports. Meiri there addresses the status of an existing marriage after seclusion. Those separate questions supply no automatic threshold for residence.

### Testing the objection

- In [Kraków, Chelkat Mechokek 119:21 and 25](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_43206_208.pdf), the same page preserves caution even about slight suspicion and a charitable explanation of a payment to a former wife. [Vayikra Rabbah 34](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_37459_102.pdf) and Etz Yosef record the accusation. The Gra at 119:23 emphasizes the challenge to the contact. The gift story cannot cancel the objection in §21.
- [Shevut Yaakov I §96, Halle, 35a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_19534_71.pdf) distinguishes entry from seclusion in a different case. [Shoel VeNishal I EH §36](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1903_290.pdf) distinguishes attending a brit from living together or dealing directly, yet upholds the mother’s objection. [B’Mareh HaBazak IX §45](https://www.sefaria.org/B%27Mareh_HaBazak_Volume_IX.45.7) expressly considers the appearance of necessary meetings about children. These sources caution against extending the housing inference to personal contact.

### What Lean checks

[Residence.lean.inc](Residence.lean.inc) preserves all four earlier housing results when the basis is unspecified. Only setting 3 changes under the business-visit assumption. The two positions then give opposing answers. An independent concern leaves the housing answer open. Direct business between the former spouses falls outside §243’s permission for visits, and the code keeps its effect on residence separate.

The ledger has 15 digital citations, including the question and reply of §243 separately. We checked R. Ariel’s online responsum manually and compared 13 print excerpts on ten pages. The local PDF preserves five original images from HebrewBooks 11932 in reading order, pages 107, 272, 273, 1 and 69. Run `python3 site/check_beyond_sources.py --seventh-only --online --scans` to verify the ledger and compare the embedded page images with their source digests.

## Independently supported suspicion

[Try the comparison](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/0) · [בדיקת ההרחקה](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/eh-119-7/3/residence/0) · [Six printed pages](https://matanpaul.github.io/lean-shulchan-aruch/eh-119-witnesses.pdf) · [Findings and scans](residence.json) · [Digital sources](residence.tsv)

Suppose someone saw the former spouses enter a house together on a different occasion. That observation adds information beyond the visits to the new husband. Were they alone? Would a court find that they meet in private? The observation by itself leaves both questions open. A witness repeating the complainant’s story adds even less. In [Rivash §265, Constantinople 1546–47](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_25011_244.pdf), the witness under oath knew the story only from her. Rivash declines to impose punishment on her word alone but still counsels separate neighborhoods and no communication. His case involves pursuit of a married woman. Applying it to former spouses requires an analogy.

**Do the proposed homes meet the additional distance requirement?** In every setting the woman has remarried and a public road separates the distant houses. Each cell opens the corresponding comparison. A Yes assumes separate neighborhoods and alleys with no visits or private contact. It addresses only the stated geographic condition. The first row leaves the applicable threshold uncertain.

| Assumed facts | Boundaries unknown | Same neighborhood | Separate areas, no contact |
|---|---|---|---|
| Independent clues alone | [Open](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/0) | [Open](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/1) | [Open](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/2) |
| Court finds seclusion | [Open](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/3) | [No](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/4) | [Yes](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/5) |
| Rambam’s rule for this pair applies | [Open](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/6) | [No](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/7) | [Yes](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/residence/8) |

בתרומת הדשן רמג אין הכרעה מפורשת במקרה של חשד מבוסס ממקור אחר. לפי ערוך השולחן אה״ע כב, ד, כשנראה לבית הדין שהם מתייחדים, יש להפריד ביניהם גם בלי עדים. אם שני הבתים באותה שכונה, הסקנו שהכביש לבדו אינו מספיק. אם השכונות והמבואות נפרדים ואין קשר ביניהם, מתקיימת דרישת המרחק שנבדקה. אין מכאן הכרעה באשמה, בהיתר ביקורים או בחיוב לפנות דירה.

### Which facts change the result?

1. **The court’s assessment.** [Arukh HaShulchan EH 119:28](https://www.sefaria.org/Arukh_HaShulchan%2C_Even_HaEzer.119.28) explains why the crossing would be noticed. [Rema EH 22:2](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_43206_68.pdf), the Gra there and [Arukh HaShulchan EH 22:4](https://www.sefaria.org/Arukh_HaShulchan%2C_Even_HaEzer.22.4) give a reason to revisit that protection if a court sees grounds to conclude the pair meet privately even without formal witnesses. The latter mentions both courtyard and neighborhood. We infer that a visible crossing within the same neighborhood then falls short.
2. **A specific allegation.** [Rambam, Issurei Biah 2:12, Venice 1550](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11792_179.pdf) bars sharing an alley and appearing in her neighborhood. Migdal Oz invokes compromising conduct and a persistent report. Maggid Mishneh explains the scope of the alley. Raavad challenges the extension from the mother-in-law precedent. This row assumes the particular pair qualifies. It cannot classify a report merely because someone calls it credible.
3. **The link to former spouses.** Compare [Rosh, Constantinople 1517, kelal 32](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11615_136.pdf) and [the continuation](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_11615_137.pdf). Printed §§15 and 18 correspond to Vilna §§13 and 15. The latter distinguishes reports of seclusion from direct knowledge of intercourse and invokes a remarried former wife. The Gra at EH 11:24 refers to EH 119:7. The comparison supplies no rule for drawing the neighborhood boundary across the road.
4. **Who moves?** [Nachalat Avot EH §31, Pressburg 1866, 20a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1693_45.pdf) considers a neighbor who denies the allegation. The author distinguishes a prospective rental, an existing lease and renewal with corroborating circumstances. He resists displacement during the lease but can put the burden on the man at renewal. [R. Ariel Bareli, p. 128](https://asif.co.il/wp-content/uploads/2025/12/16.-125-129.pdf#page=4) objects that the parties in Rivash were already neighbors. The model keeps this dispute separate from the ordinary rules between former spouses in EH 119:11.

[Residence.lean.inc](Residence.lean.inc) checks distance separately from the original housing answer and records the lease distinction in Nachalat Avot. The generated Lean file checks the nine results against the playground. Neither comparison resolves Terumat HaDeshen’s position on the added facts.

The ledger contains 26 digital citations. We also compared 19 excerpts on 13 scanned pages and reviewed Bareli’s discussion separately. The reading copy contains Rambam on page 1, Rosh on pages 2–3, Rivash on page 4 and the title and responsum of Nachalat Avot on pages 5–6. Run `python3 site/check_beyond_sources.py --residence-only --online --scans` to check the transcripts and page digests.

## Evidence before a finding of seclusion

[Compare twelve examples](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/pursuit) · [השוואת הראיות](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/eh-119-7/3/threshold/pursuit) · [Five printed pages](https://matanpaul.github.io/lean-shulchan-aruch/eh-119-evidence.pdf) · [Bilingual readings](threshold.json) · [Source ledger](threshold.tsv)

**What can justify separate neighborhoods without a finding of seclusion?** In [EH 178:20](https://www.sefaria.org/Shulchan_Arukh%2C_Even_HaEzer.178.20), a married woman complains that a man is pursuing her and he denies it. The text calls for separation and prohibits conversation. Her account alone does not warrant punishment. In [Rivash §265](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_25011_244.pdf) she refused to go up to his house. The sworn witness could only repeat her report. The precaution appears before the separate discussion of an established reputation.

That gives one concrete sufficient ground in the cited case. We test it by analogy for a remarried woman reporting pursuit by her former husband. **An independent sighting of two people entering a house still leaves their housing question open.** Terumat HaDeshen §243 gives no explicit rule for that additional observation. None of the results below is a practical ruling.

תלונה ישירה של אישה נשואה על רדיפה מספיקה להרחקה במקרה של אה״ע קעח, כ גם כשהאיש מכחיש ואין קביעה שהתייחדו. השאלה על מי מוטל לעבור דירה נידונה בנפרד. החלת הדברים על גרושים היא בדרך ההשוואה. אם השכן ראה כניסה לבית בלבד, עדיין אין הכרעה בדעת תרומת הדשן בנסיבות אלה.

### What changes each answer?

| Example | What the evidence supports |
|---|---|
| [Complaint of pursuit](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/pursuit) | Rivash §265 and EH 178:20 support protection without a finding of guilt. In [Mayim HaChayim EH §5, Salonika 1846, 41a](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_1680_87.pdf) the woman's own objection matters to the reasoning. |
| [Existing neighbors](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/neighbors) | [Arukh HaShulchan EH 178:32](https://upload.wikimedia.org/wikipedia/commons/7/7d/AHS-EE-HB14243-9105.pdf#page=770) bars his moving in. For existing neighbors on a denied complaint alone, he assigns the move to her. This is his reading. Compare the objection to forcing a move below. |
| [Established reputation](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/reputation) | The same paragraph adds removal of the man when he is already regarded as suspect in sexual matters. This status is an assumption here. |
| [Eyewitness to physical intimacy](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/eyewitness) | [Sdei Chemed, Divrei Chachamim, digital passage 49](https://bereshitpress.com/sefer/dicta-sdeichemeddivreichachamimresponsa/49) reports that Be’i Chayei CM I, end of §20, acted on one witness to embracing and kissing. Sdei Chemed compares Rivash and leaves a difficulty. We could not verify the Be’i Chayei page in print. |
| [Stigma of a removal order](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/stigma) | [Sdei Chemed, digital passage 62](https://bereshitpress.com/sefer/dicta-sdeichemeddivreichachamimresponsa/62) reports the objection of Mayim HaChayim EH §5 in a case involving a daughter-in-law. The gloss on the lower left of 41a distinguishes ordering the man away from forcing the woman out of the house and increasing gossip. The factual account comes from Sdei Chemed. |
| [Recycled report](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/retelling) | Beit Shmuel 11:9 and Arukh HaShulchan 11:5 count a rumor arising from the same observation once. Their marriage-law context limits the comparison. |
| [Entry on separate errands](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/entry) | [R. Akiva Eiger §99](https://www.sefaria.org/Teshuvot_Rabbi_Akiva_Eiger.99.2) proposes a distinction between ordinary arrival and coordinated entry revealing an improper purpose. He expresses hesitation. |
| [Locked door](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/lock) | Compare [Beit Meir §100](https://www.sefaria.org/Teshuvot_Rabbi_Akiva_Eiger.100.2), [Eiger §101](https://www.sefaria.org/Teshuvot_Rabbi_Akiva_Eiger.101.21) and [Beit Meir §102](https://www.sefaria.org/Teshuvot_Rabbi_Akiva_Eiger.102.1). They disagree over whether locking alone constitutes compromising conduct. Their exchange gives no direct housing judgment here. |
| [A private path](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/bypass) | Compare [Chelkat Mechokek 119:20–21](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_43206_208.pdf) and [Be’er Sheva 1086905/2, pp. 7, 13, 15](https://www.dintora.org/assets/files/28781480518077.pdf#page=7). A bypass undermines the premise that people must cross in sight of others. It establishes access alone. The court allowed the divorce on the facts before it. |
| [Private warning](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/warning) | Rema CM 28:1, Pitchei Teshuva 28:7 and [Noda BiYehudah I OC §35](https://www.sefaria.org/Noda_BiYehudah_I%2C_Orach_Chaim.35.14) distinguish a useful warning from discrediting someone. Permission to warn by itself gives no power to evict. |
| [Familiarity](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/familiarity) | EH 119:10 treats known familiarity as significant after betrothal. Former spouses after a full marriage already share this history. |
| [Eating together](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket/eh-119-7/3/threshold/meals) | Compare Rashba §209 through Beit Yosef, Maharam of Padua §16, Maharam Lublin §131 through Ba’er Hetev and the son’s gloss in Noda BiYehudah II EH §157. The [Metz 1776 page](https://beta.hebrewbooks.org/pagefeed/hebrewbooks_org_19553_180.pdf) verifies the opening facts of Mas’at Binyamin §112 only. |

The [reading copy](https://matanpaul.github.io/lean-shulchan-aruch/eh-119-evidence.pdf) contains Rivash, Mayim HaChayim, the Kraków 1669 pages for EH 11 and 119, then Mas’at Binyamin. The ledger tracks 44 digital excerpts at 37 distinct references and 28 printed excerpts across 12 pages. We compared the two digital passages of Sdei Chemed and the Be’er Sheva decision separately. Run `python3 site/check_beyond_sources.py --threshold-only --online --scans` to check the ledger and image digests.

[Residence.lean.inc](Residence.lean.inc) models the separate-neighborhood question and one specific question per example. The [download](https://matanpaul.github.io/lean-shulchan-aruch/machloket/eh-119-7.lean) checks both answers for each example. An open entry means the cited facts do not settle that question. These comparisons leave the nine distance settings and the 328 historical engine settings unchanged.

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
