# Across books · בין החלקים

[Open in English](https://matanpaul.github.io/lean-shulchan-aruch/#en/cross) · [פתיחה בעברית](https://matanpaul.github.io/lean-shulchan-aruch/#he/cross)

Each experiment asks a common question of distinct acts. Read the setting for each source before comparing the answers. For example, a spoken reservation can block a vow and preserve a betrothal. Both are “yes” to the question of whether the reservation changes the outcome.

## Inventory

The table lists the primary seifim. Each file also records supporting passages, the selected voice, the interpretation and its limits in English and Hebrew. “Holds” means agreement in every setting of this particular model. “Split” means at least one setting gives both yes and no.

| Experiment | Primary seifim | Settings | Result |
| --- | --- | ---: | --- |
| [When must intent be spoken?](four.json) | OC 562:6, YD 210:1, EH 38:24, CM 207:3–4 | 4 | Split |
| [Whose discomfort counts?](experience.json) | OC 640:4, YD 381:3 | 4 | Split |
| [Usually or always?](experience.json) | OC 181:10, CM 233:1 | 2 | Split |
| [A tenth at the wedding meal](experience.json) | OC 199:10, EH 62:4 | 4 | Split |
| [Washing away dirt](experience.json) | OC 613:1, YD 381:1 | 2 | Holds |
| [Market majority](evidence.json) | YD 63:1, CM 232:23 | 2 | Split |
| [Retracting a statement of status](evidence.json) | YD 185:3, EH 47:4 | 4 | Holds |
| [Prior status](evidence.json) | EH 152:5, CM 140:1 | 2 | Holds |
| [Visible loan funds](evidence.json) | CM 127:1, EH 86:2 | 2 | Split |
| [Proof of intent](intent.json) | CM 207:4, EH 42:1 | 2 | Split |
| [Who set the condition?](intent.json) | EH 38:1, CM 207:1 | 4 | Holds |
| [A reservation kept private](intent.json) | YD 211:1, EH 38:24 | 2 | Holds |
| [A silent commitment](intent.json) | OC 562:6, YD 210:1 | 2 | Split |
| [Who can save the crop?](loss.json) | OC 537:1, YD 380:4–5 | 4 | Split |

## What Lean checks

The AI-assisted interpretations are research proposals. The main text, Rema’s glosses, reports of other views and inferences retain their own labels. The models are separate from the edition import. No ruling follows from the presence of a phrase in two books.

Each side supplies one answer per fact combination in ascending binary order. The first checkbox is bit zero. The answers are `y`, `n` and `?` for yes, no and undetermined. In the four-way experiment, three positions reuse the speech switch of an existing pair. Only the sale uses the second bit. [Two additional theorems](Intent.lean.inc) show what changes with the evidence switch in silence and with a declaration.

[The compiler](../cross_book.py) checks each quoted excerpt occurs exactly once in its specified seif, checks coverage of all six pairs, and generates one Boolean decision function per source. [The Lean checker](Check.lean) evaluates all combinations, checks the published table and verifies the minimum number of toggles to a counterexample or to agreement. Ties favor the lower numeric setting. A known yes and no suffice for a split. Agreement requires every answer to be known. The check establishes consequences of the supplied interpretations. Whether the assumptions fit the texts remains a question for readers.

## Discovery indexes

* [Shared conditions](https://matanpaul.github.io/lean-shulchan-aruch/#en/cross/matches) joins identical nonempty `when` strings across books in 61,140 readings from 13,552 passages. We found 145 distinct shared conditions in 578 readings, giving 747 pairs. A match preserves the condition, outcomes, reading positions, layers and roles. The search does no stemming or synonym expansion.
* [Six reviews](reviews.json) cover pairs whose outcomes begin with opposing מותר and אסור or חייב and פטור, allowing a leading ו. The review applies to that pair of readings. Other readings in the same seifim may have different outcomes. Compare [the irrigation experiment](https://matanpaul.github.io/lean-shulchan-aruch/#en/cross/preventing-loss/1) to see how changing the worker affects the proposed analogy.
* [Cross-references](https://matanpaul.github.io/lean-shulchan-aruch/#en/cross/refs) filters the Explorer’s detected references by book, counting the two appendices with Even HaEzer. Of 189 occurrences, 38 specify a seif and 151 point to a siman. The surrounding text helps identify the work and speaker. The index makes no claim of exhaustive detection, authorship or agreement.

## Reproduce

Follow the [site prerequisites](../README.md#build) and run from the repository root.

```sh
python3 site/build.py
node site/check-cross.cjs
for proof in site/dist/cross/*.lean; do lake env lean "$proof" || exit 1; done
node site/check-cross-browser.cjs
```

The Node check independently reconstructs the pairs and citation list from Explorer data, verifies all backlinks and compares every result and nearest setting to the input models. The last command additionally requires Playwright with Chromium. Each proof under `site/dist/cross/` is self-contained with the repository’s Lean toolchain.
