# Machloket models · מודלים למחלוקות

[Playground](https://matanpaul.github.io/lean-shulchan-aruch/#en/machloket) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket) · [Compiler](../machloket.py) · [Lean checker](Engine.lean)

These are optional research interpretations, prepared with AI assistance and subject to scholarly review. They have no effect on the edition import, the baseline consistency scan or practical halakhah.

[Current review and answer index](#fourth-review) · [מפתח התשובות](https://matanpaul.github.io/lean-shulchan-aruch/#he/machloket/fourth)

The first three review tables record results at the time of each review. Their links open the current playground, where you can compare the earlier findings with the latest reading.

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

The [additional Lean checks](Teacher.lean.inc) isolate these claims. `ordinaryRate` checks the two reported positions on the ordinary facts. `preferenceUnderdetermined` checks that either answer at setting 1 fits the earlier table, before applying Sema’s cross-reference. The updated `continuingClass` tests R. Yoel, Riva and Chatam Sofer separately. `combinedPreference` and `preservesCurrent` show that the new inferences at settings 1 and 4 still allow either completion at setting 5.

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

We rechecked all 26 open answers across 14 cases. Each link below selects the facts for a single position. The last column tests the proposed reading or identifies evidence still needed. **Eight conditional inferences leave 18 open answers across 12 cases.** Across all four reviews, 38 of the original 56 open answers now have conditional results. The filters for earlier reviews preserve their original counts.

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
