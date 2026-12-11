[![Tests](https://github.com/daidalos-project/seflag/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/daidalos-project/seflag/actions/workflows/tests.yml)
[![Documentation](https://readthedocs.org/projects/seflag/badge/?version=latest)](https://seflag.readthedocs.io)
[![PyPI](https://img.shields.io/pypi/v/seflag)](https://pypi.org/project/seflag/)
[![Python versions](https://img.shields.io/pypi/pyversions/seflag)](https://pypi.org/project/seflag/)
[![License](https://img.shields.io/github/license/daidalos-project/seflag)](LICENSE)
[![DOI](https://zenodo.org/badge/803810381.svg)](https://doi.org/10.5281/zenodo.13951323)

# SEFLAG

**S**ystematic **E**valuation **F**ramework for NLP models and datasets in **L**atin and **A**ncient **G**reek

SEFLAG evaluates NLP models for Latin and Ancient Greek (lemmatization, part-of-speech tagging, morphology,
dependency parsing, named entity recognition, word embeddings) on gold-standard data, from a short YAML
configuration, and records everything needed to reproduce the results.

```bash
pip install seflag
```

The [documentation](https://seflag.readthedocs.io) shows how to run evaluations and how to add your own datasets,
models and tasks; the [package README](src/seflag/README.md) gives an overview.

## Evaluation results

<!-- results:start -->

Scores of all models SEFLAG supports on all benchmarks that fit them, computed with SEFLAG 1.1.0 on 2026-12-10. Each model is evaluated under the conditions that suit it best (e.g. the input encoding it expects). The best score per column is bold; percentages except for correlations and MRR. The [detailed results](https://seflag.readthedocs.io/en/latest/results/) list further metrics, the scores per treebank, the model versions and settings, and how to reproduce them.

### Latin

| Model | Lemmas | UPOS | UFeats | UFeats (own) | LAS | NER F1 |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 94.36 | 93.15 | 67.31 | 83.59 | 69.53 | 84.61 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 95.50 | 94.81 | 69.60 | 86.35 | 73.39 | 83.54 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 96.00 | 95.53 | 70.90 | 88.47 | 76.60 | **85.20** |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **96.74** | **96.41** | **73.08** | **91.64** | **83.24** | 81.33 |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 86.42 | 70.74 | 58.72 | 67.85 | – | – |
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 73.24 | – | – | – | – | – |

### Ancient Greek

| Model | Lemmas | UPOS | UFeats | UFeats (own) | LAS | NER F1 |
|:--|--:|--:|--:|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 | 85.40 | 64.07 | 64.07 | 50.08 | 61.29 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **92.56** | 88.30 | 66.73 | 66.73 | 57.23 | 67.15 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 | 90.07 | 71.80 | 71.80 | 63.60 | – |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 | 80.93 | 64.60 | 71.59 | 49.69 | 65.30 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **92.56** | 86.82 | 69.52 | 76.61 | 59.52 | 66.52 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 | 89.57 | 73.22 | 80.56 | 67.81 | – |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 90.52 † | **93.37** | **82.48** | **82.48** | **69.04** | – |
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 87.76 | – | – | – | – | – |
| [UGARIT Flair (flair_grc_bert_ner)](https://huggingface.co/UGARIT/flair_grc_bert_ner/blob/971ad46dbb24e7314861f82465cd2184d98c3e3c/README.md) | – | – | – | – | – | **88.32** |
| [UGARIT BERT (grc-ner-bert)](https://huggingface.co/UGARIT/grc-ner-bert/blob/e751fd8991e9f71578aaa6d80a8cebf591f9c5f5/README.md) | – | – | – | – | – | 98.47 † |
| [UGARIT XLM-R (grc-ner-xlmr)](https://huggingface.co/UGARIT/grc-ner-xlmr/blob/8a538339b620c0f5c10942c7a63d7fbdf32a2cd7/README.md) | – | – | – | – | – | 98.80 † |
| [greCy ner trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | – | – | – | – | – | 71.94 |

† odyCy: the lookup table of its frequency_lemmatizer was built with the UD PROIEL test data: it gives the gold lemma for 86% of the test forms that do not occur in the training and development data of PROIEL, but only for 12% of those of Perseus, whose test data was held out; its score on grc_proiel (and so its overall score) is too high.

† UGARIT BERT (grc-ner-bert) and UGARIT XLM-R (grc-ner-xlmr): probably trained on texts of this test set: the scores are far above those on the model's own test set (F1 75–94 per class), while UGARIT Flair, evaluated on this test set by its authors, scores as reported.

### Ancient Greek word embeddings

| Model | Similarity (Spearman) | Retrieval Hits@10 | Retrieval MRR@10 |
|:--|--:|--:|--:|
| [fastText CBOW 50](https://zenodo.org/records/7630945) | 0.3770 | 3.64 | 0.0152 |
| [fastText CBOW 100](https://zenodo.org/records/7630945) | 0.3803 | 3.64 | 0.0127 |
| [fastText CBOW 150](https://zenodo.org/records/7630945) | 0.3865 | 2.95 | 0.0118 |
| [fastText skip-gram 50](https://zenodo.org/records/7630945) | 0.4058 | 4.77 | 0.0180 |
| [fastText skip-gram 100](https://zenodo.org/records/7630945) | **0.4279** | 5.45 | **0.0227** |
| [fastText skip-gram 150](https://zenodo.org/records/7630945) | 0.4247 | **5.68** | 0.0201 |
| [fastText skip-gram 300](https://zenodo.org/records/7630945) | 0.4114 | 4.32 | 0.0126 |

### Latin word embeddings

| Model | Synonym selection | Coverage |
|:--|--:|--:|
| [fastText CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-CBOW-win10-min5.vec) | 80.57 | 63.43 |
| [fastText skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-SKIP-win5-min5.vec) | **86.91** | 63.43 |
| [fastText CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-CBOW-win10-min5.vec) | 79.43 | 63.43 |
| [fastText skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-SKIP-win5-min5.vec) | 86.40 | 63.43 |
| [word2vec CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w5-CBOW.bin) | 81.14 | 63.43 |
| [word2vec skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w10-SKIP.bin) | 79.83 | 63.43 |
| [word2vec CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w5-CBOW.bin) | 80.86 | 63.43 |
| [word2vec skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w10-SKIP.bin) | 79.49 | 63.43 |
| [fastText skip-gram 100 (Opera Maiora lemmas)](https://embeddings.lila-erc.eu/samples/download/OperaMaiora/opera-maiora-lemmas_skip_100.vec) | 87.10 † | 1.12 † |

† fastText skip-gram 100 (Opera Maiora lemmas): its vocabulary (6,724 lemmas of Thomas Aquinas' works) covers only 31 of the 2,759 items, so the accuracy rests on very few of them.

Lemmas, UPOS, UFeats and LAS: test sets of all Universal Dependencies 2.15 treebanks of the language ([Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474), [Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f); gold tokens and sentences; CoNLL 2018 metrics). UFeats counts all universal features; UFeats (own) only those the model predicts, as on model cards, so it is not comparable between models. NER: entity-level F1 (exact match) on [Herodotos](https://huggingface.co/datasets/daidalos-project/Herodotos_dataset/tree/6e5affb55837184fa7b2896926d4ecb1b2c86994) and on the test data of [Yousef et al.](https://huggingface.co/UGARIT/flair_grc_multi_ner/tree/7a0442e20b01fd60743b77b7545b76ca847a98e0). Word embeddings: [AGREE](https://zenodo.org/records/8027490) and the [LASLA synonym selection benchmark](https://zenodo.org/records/4022818). All links point to the exact versions of the models and data that were evaluated.

<!-- results:end -->
