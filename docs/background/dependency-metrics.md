# Dependency parsing scores in SEFLAG and elsewhere

SEFLAG scores dependency parsing with the metrics of the
[CoNLL 2018 shared task](https://universaldependencies.org/conll18/evaluation.html): UAS, LAS, CLAS, MLAS and
BLEX. Other tools report scores with the same names that are computed differently. Most importantly, spaCy pipelines
such as LatinCy and greCy report scores computed by spaCy's own scorer. This page explains why such a score can
differ from SEFLAG's for the same parse, and how to configure SEFLAG to compute spaCy's numbers.

## The CoNLL 2018 definitions

SEFLAG follows the official evaluation script `conll18_ud_eval.py` (version 1.2):

* every word is scored, punctuation included;
* relation subtypes are ignored, so `obl:arg` and `obl` count as the same relation;
* UAS and LAS are accuracies: the share of words with the correct head, and with the correct head and relation.

SEFLAG evaluates on the gold tokens, and by default on the gold sentences. The official script also aligns the
words of a model that tokenizes the raw text itself. Scores reported on raw text therefore also contain tokenization
and sentence splitting errors, and are usually lower.

SEFLAG differs from the official script in one respect: a predicted sentence that is not a valid tree (several
roots, or a cycle) is scored and counted in the results, while the official script rejects the whole file. Set
`require_valid_trees: true` in the task section to stop the evaluation instead.

## spaCy's scorer

The scores in a spaCy pipeline's `meta.json` and model card (`dep_uas`, `dep_las`, `dep_las_per_type`), and the
output of `spacy evaluate`, come from spaCy's parser scorer. To see the scores of an installed pipeline:

```bash
python -c "import spacy; print(spacy.load('la_core_web_lg').meta['performance'])"
```

The scorer differs from the CoNLL 2018 definitions in four ways:

| | CoNLL 2018 (SEFLAG default) | spaCy's scorer |
| --- | --- | --- |
| Punctuation | scored | not scored |
| Relation subtypes | ignored | compared |
| Upper and lower case in labels | compared | ignored |
| UAS and LAS | accuracy over the gold words | F-score of precision and recall |

spaCy leaves punctuation out of both the gold annotation and the prediction: a word is left out if its gold relation
is `punct`, and also if its *predicted* relation is `punct`. That is why its UAS and LAS are F-scores. A word that is
wrongly predicted as `punct` lowers spaCy's recall but not its precision, while SEFLAG counts it as an error.

## Computing spaCy's scores with SEFLAG

Set `scoring: spacy` in the task section:

```yaml
task:
  type: dependency_parsing
  scoring: spacy
```

SEFLAG then scores with spaCy's own scoring function, set up like spaCy's parser scorer. It reports `dep_uas`,
`dep_las` and `dep_las_per_type` (precision `p`, recall `r` and F-score `f` per relation), under spaCy's names, so
that they cannot be mistaken for the CoNLL 2018 scores. They are equal to the scores `spacy evaluate` reports for the
same parses; SEFLAG's tests check this against spaCy's scorer. Unlike `spacy evaluate`, SEFLAG does not score
sentence boundaries, because it gives the model the gold sentences.

Of the other task options, `predicted_deprels` (to map labels before they are compared) and `require_valid_trees`
also apply. `metrics`, `deprel_subtypes`, `exclude_deprels` and `predicted_feature_names` do not, and setting them
together with `scoring: spacy` is an error. spaCy's scoring needs only the parse, not the lemmas, tags and features
that MLAS and BLEX need.

## How much the scores differ

Leaving out gold punctuation alone (`exclude_deprels: [punct]` with `deprel_subtypes: keep`) comes close to spaCy's
scores only if the model predicts `punct` exactly for the words that are `punct` in the gold data. How close depends
on the model. On the test sets of the Latin and Ancient Greek UD 2.15 treebanks (the example configurations
`latincy_deps_ud.yaml` and `grecy_deps_ud.yaml`):

| | LatinCy (`la_core_web_lg`) | greCy (`grc_proiel_lg`) |
| --- | --- | --- |
| Gold punctuation not predicted as `punct` | 9 of 11,394 | 1,848 of 3,604 |
| Other words predicted as `punct` | 73 | 41 |
| UAS / LAS, CoNLL 2018 (SEFLAG default) | 75.55 / 70.23 | 70.18 / 57.04 |
| UAS / LAS, gold punctuation left out | 75.22 / 67.31 | 72.91 / 58.83 |
| UAS / LAS, `scoring: spacy` (= spaCy's scorer) | 75.22 / 67.33 | 71.32 / 57.57 |

LatinCy predicts punctuation almost exactly where the gold data has it, so leaving out gold punctuation matches
spaCy to within 0.02 points. greCy was trained on PROIEL, which has no punctuation, and labels half of the gold
punctuation as something else. spaCy counts these words as wrong predictions, so its scores are about 1.5 points
lower. For such a model, none of the three numbers is wrong; they answer different questions. The CoNLL 2018
default is the only one that also measures how well the model attaches punctuation, and the only one that is
comparable with results published for UD treebanks.

CLAS, MLAS and BLEX have no spaCy counterpart. Their definitions already leave out punctuation and function words.

## Other reasons why a model card shows different scores

Even when both scores are computed the same way, a model card and SEFLAG often evaluate different things:

* **Different data.** A model card usually reports scores on the development or test split of the treebanks the
  model was trained on. A SEFLAG evaluation may use other treebanks, other versions of them, or several treebanks
  at once.
* **Different tokens.** Some pipelines change the tokens they are given, e.g. LatinCy 3.9 and later split enclitics
  such as *-que*. The LatinCy example configurations therefore exclude the `enclitic_splitter` component, so that
  the model parses the gold tokens.
* **Different labels.** spaCy labels the root of a sentence `ROOT` and UD labels it `root`. SEFLAG's spaCy backend
  converts the label, so it is not counted as an error. Other differences in labels can be mapped with
  `predicted_deprels` in the task section.
