# Dependency graph · מפת התלויות

[English](https://matanpaul.github.io/lean-shulchan-aruch/#en/dependencies) · [עברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/dependencies) · [Cross-book models](../cross) · [Lean file](https://matanpaul.github.io/lean-shulchan-aruch/Dependencies.lean)

The graph answers three questions. What would change if we adopted a different rule? Which readings use this particular input? Where does this passage direct the reader? Only the first question involves replacing a principle. All changes are opt-in, and the edition, Rule Lab and original cross-book models retain their own readings.

## Change a principle

Choose an alternative and a study. Each connecting line leads to one answer at the selected facts. Gold highlights an answer that differs from the original. Choose a node to inspect the source and see whether it lies within scope. Switch to **Original model** to restore the original answers. Each study button shows the number of affected settings divided by the total for that study.

The models use the Hebrew text in the local edition. The notes and inferences are AI-assisted proposals for study. A quotation in a hypothetical experiment identifies the rule being tested or the source of an analogy. It does not attribute the proposed extension to the author. The four source-based alternatives also involve judgments about scope.

| Alternative | Starting passage | Basis | Study |
| --- | --- | --- | --- |
| Extend acceptance of silent intent | OC 562:6 | Hypothesis | [Four acts and three paired comparisons](intent-wide.json) |
| Omit Tziduk HaDin on days without Tachanun | YD 401:6 | Custom reported by Rema | [Three references and a first-day control](calendar.json) |
| Recognize exceptional sensitivity in the sukkah | YD 381:3 | Hypothesis | [Personal distress](experience.json) |
| Require an unbroken habit | CM 233:1 | Hypothesis | [Washing before grace](experience.json) |
| Exclude the boy from the quorum | OC 199:10 | Custom reported by Rema | [Wedding meal](experience.json) |
| Require cold water for cleaning | YD 381:1 | Hypothesis | [Washing off dirt](experience.json) |
| Allow either worker to prevent loss | YD 380:5 | Hypothesis | [Irrigation](experience.json) |
| Include the rabbinic restriction | YD 63:1 | Second stage of the main text | [Found meat](evidence.json) |
| Always require an explanation | YD 185:3 | Hypothesis | [Immediate correction](evidence.json) |
| Waive the duration of possession | CM 140:1 | Hypothesis | [Prior status](evidence.json) |
| Apply the visible-funds exception in CM | EH 86:2 | Tur as reported by Rema | [Loan recovery](evidence.json) |
| Require an express declaration at sale | CM 207:4 | Hypothesis | [Intent and the four-way study](intent.json) |
| Count only a seller’s condition | CM 207:1 | Hypothesis | [Conditional acquisition](intent.json) |
| Require the man’s spoken agreement | EH 38:24 | Hypothesis | [Reservation and the four-way study](intent.json) |
| Require spoken acceptance of a fast | OC 562:6 | Hypothesis | [Commitment and the four-way study](intent.json) |

**Propagation.** Each change starts from the original model. A rule can affect several experiments. For example, requiring a declaration affects the silent seller in the pair and in the four-book comparison. The latter also tests a seller who speaks. His result remains unchanged because the exception for unspoken intent is irrelevant to him. In the [silent sale with compelling evidence](https://matanpaul.github.io/lean-shulchan-aruch/#en/dependencies/proof-of-intent/words-and-intent/2/1), the sale answer changes while the four answers still differ.

The broad analogy in the opening experiment concerns exactly four acts. The paired views show the same vow, betrothal and sale alongside their respective comparison cases. The earlier cancellation of a vow and the separate betrothal dispute in EH 42:1 serve as controls. A yes has a different local consequence in each column.

**Counts.** Fifteen changes reach 21 combinations of principle and study. Enumerating each combination’s fact settings gives 59 comparisons, including repeated facts under different principles. A total of 29 individual answers change across 24 comparisons. In 22 the answers also go from agreement to disagreement or vice versa. These counts describe the selected models only.

## Rule inputs

[Explore the index](https://matanpaul.github.io/lean-shulchan-aruch/#en/dependencies/inputs). The builder uses the same operational rows and condition parser as Rule Lab. Across all four books and the two Even HaEzer appendices it records 51,855 links between 33,576 distinct typed inputs and 30,138 readings in 10,515 passages. Each input occurs at most once per reading. There are 393 numeric inputs and 449 typed labels appearing in multiple books. Shared words can describe different situations.

Each reading begins with its own compatible example. The browser flips a Boolean or seeks the closest numeric value that changes the match, with lower values winning ties. You can also clear the input or set a number. Unknown inputs stay unknown when another part of the condition already suffices. The links open the corresponding Rule Lab states with all remaining facts fixed. A failed condition removes support for that reading. It does not establish the opposite ruling.

The automatic test changes 48,693 reading matches. In the other 3,162 examples the chosen input starts unknown. Eight automatic changes trigger compatibility warnings. The browser shows these warnings alongside the raw results.

## Reviewed citations

[Follow the links](https://matanpaul.github.io/lean-shulchan-aruch/#en/dependencies/references). The graph preserves the direction from the citing passage to the printed target. Its 38 edges connect 72 distinct addresses. The notes classify 12 applications, 11 parallels, eight contrasts and seven uncertain links. A reader may traverse in either direction. For instance, [YD 245:7, CM 163:3 and OC 53:23](https://matanpaul.github.io/lean-shulchan-aruch/#en/dependencies/references/cm-163-3) connect teaching and communal expenses. The comparison does not automatically transfer the prayer leader’s pay arrangement to the teacher.

The notes retain the cited seif even where another passage appears closer. For example, CM 73:6 points to YD 228:42 in this edition. The repayment discussion in §41 is a separate lead. The [other 151 chapter references](https://matanpaul.github.io/lean-shulchan-aruch/#en/cross/refs) remain searchable without assuming a target seif.

## Verification

[The compiler](../dependency_graph.py) checks exact excerpts, reconciles the reviewed addresses, and constructs explicit mappings between the fact settings in related models. [The Lean checker](Impact.lean) applies the replacements, verifies the new answers, changed columns and changes in agreement, and proves generally that replacing a rule preserves every unrelated column. The premises themselves remain open to scholarly review.

After completing the [site prerequisites](../README.md#build), run from the repository root.

```sh
python3 site/build.py
lake env lean site/dist/Dependencies.lean
node site/check-dependencies.cjs
node site/check-dependencies-browser.cjs
```

The Node check independently rebuilds the dependencies and follows the encoded Rule Lab examples. The last command needs Playwright and Chromium. It exercises both languages on four display sizes. For a hosted check, set `DEPENDENCIES_BASE` to the deployed URL ending in `#`.
