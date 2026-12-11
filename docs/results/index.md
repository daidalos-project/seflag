# Benchmark results

Scores of all models SEFLAG supports on all benchmarks that fit them, computed with SEFLAG 1.1.0 on 2026-12-10. This page is generated from `docs/results/results.json` by `docs/results/update.py`; the evaluations are defined in `src/seflag/benchmarks`.

Each model is evaluated under the conditions that suit it best, e.g. with the encoding of elision marks it expects. Normalizations of the gold data apply to all models alike. The settings are listed for each benchmark. Percentages, except for correlations and mean reciprocal ranks; – means that a model does not fit the benchmark (other language or annotation).

```{contents}
:local:
:depth: 1
```

## Lemmatization

Benchmark `lemmatization.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

Lemmas are compared without case, and Latin lemmas also without the u/v and j/i distinction, for all models. greCy's proiel and perseus models contain the same lemmatizer (and its sm and trf models the same one), so their scores are equal.

### [UD Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474)

| Model | Accuracy |
|:--|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 94.36 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 95.50 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 96.00 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **96.74** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 86.42 |
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 73.24 |

Accuracy per part:

| Model | la_circse-ud-test | la_ittb-ud-test | la_llct-ud-test | la_perseus-ud-test | la_proiel-ud-test | la_udante-ud-test |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 96.57 | 97.76 | 95.42 | 88.67 | 91.63 | 89.33 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 96.82 | 97.99 | 96.89 | 90.18 | 93.94 | 91.58 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 97.56 | 98.18 | 97.16 | 91.41 | 94.45 | 92.24 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **97.71** | **98.61** | **97.55** | **93.46** | **95.29** | **93.98** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 87.61 | 91.52 | 77.98 | 90.84 | 90.46 | 80.66 |
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 71.29 | 77.24 | 65.35 | 81.79 | 75.88 | 71.50 |

### [UD Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f)

| Model | Accuracy |
|:--|--:|
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 87.76 |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **92.56** |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **92.56** |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 91.48 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 90.52 † |

† odyCy: the lookup table of its frequency_lemmatizer was built with the UD PROIEL test data: it gives the gold lemma for 86% of the test forms that do not occur in the training and development data of PROIEL, but only for 12% of those of Perseus, whose test data was held out; its score on grc_proiel (and so its overall score) is too high.

Accuracy per part:

| Model | grc_perseus | grc_proiel | grc_ptnk |
|:--|--:|--:|--:|
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | 89.96 | 86.44 | 85.02 |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 89.73 | 95.49 | 89.85 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **90.96** | **96.46** | **90.78** |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 89.73 | 95.49 | 89.85 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 89.73 | 95.49 | 89.85 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **90.96** | **96.46** | **90.78** |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 89.73 | 95.49 | 89.85 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 85.46 | 99.04 † | 89.81 |

† odyCy: the lookup table of its frequency_lemmatizer was built with the UD PROIEL test data: it gives the gold lemma for 86% of the test forms that do not occur in the training and development data of PROIEL, but only for 12% of those of Perseus, whose test data was held out; its score on grc_proiel (and so its overall score) is too high.

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | lamon | lamonpy 0.2.0 | [0.2.0](https://pypi.org/project/lamonpy/0.2.0/) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [Morpheus](https://github.com/perseids-tools/morpheus-perseids/tree/40e1fb16161c414082c8d892051690bc5a0b3ce3) | morpheus | 1.0.3 | [v1.0.3.tar.gz](https://github.com/perseids-tools/morpheus-perseids/archive/refs/tags/v1.0.3.tar.gz) | label_normalization: strip_homonym_digits, v_to_u, j_to_i, lowercase |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_trf | 3.7.5 | [grc_proiel_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_trf | 3.7.5 | [grc_perseus_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc; label_normalization: strip_homonym_digits, lowercase |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | grc_odycy_joint_trf | 0.7.0 | [grc_odycy_joint_trf-0.7.0-py3-none-any.whl](https://huggingface.co/chcaa/grc_odycy_joint_trf/resolve/83046e93fa6b5dee122c3ca7cff1377512928143/grc_odycy_joint_trf-0.7.0-py3-none-any.whl) | input_normalization: elision_to_u2019; label_normalization: strip_homonym_digits, lowercase |

## UPOS tagging

Benchmark `pos_tagging.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

### [UD Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474)

| Model | Accuracy |
|:--|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 93.15 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 94.81 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 95.53 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **96.41** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 70.74 |

Accuracy per part:

| Model | la_circse-ud-test | la_ittb-ud-test | la_llct-ud-test | la_perseus-ud-test | la_proiel-ud-test | la_udante-ud-test |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 95.14 | 97.55 | 95.78 | 90.30 | 85.64 | 86.04 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 95.66 | 97.90 | 98.08 | 93.07 | 88.71 | 88.71 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | **96.82** | 98.18 | 98.72 | 93.81 | 89.43 | 89.92 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | 96.72 | **98.95** | **98.92** | **95.72** | **90.23** | **92.87** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 76.87 | 68.77 | 63.58 | 80.10 | 76.05 | 66.09 |

### [UD Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f)

| Model | Accuracy |
|:--|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 85.40 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 88.30 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 90.07 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 80.93 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 86.82 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 89.57 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | **93.37** |

Accuracy per part:

| Model | grc_perseus | grc_proiel | grc_ptnk |
|:--|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 77.91 | 93.29 | 90.42 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 82.10 | 95.04 | 92.19 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 84.86 | **96.09** | **92.90** |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 78.98 | 81.91 | 83.62 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 84.60 | 88.16 | 89.60 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 88.61 | 89.85 | 91.17 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | **93.33** | 95.52 | 90.65 |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | – |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | – |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | – |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | – |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | lamon | lamonpy 0.2.0 | [0.2.0](https://pypi.org/project/lamonpy/0.2.0/) | – |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_trf | 3.7.5 | [grc_proiel_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_trf | 3.7.5 | [grc_perseus_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | grc_odycy_joint_trf | 0.7.0 | [grc_odycy_joint_trf-0.7.0-py3-none-any.whl](https://huggingface.co/chcaa/grc_odycy_joint_trf/resolve/83046e93fa6b5dee122c3ca7cff1377512928143/grc_odycy_joint_trf-0.7.0-py3-none-any.whl) | input_normalization: elision_to_u2019 |

## Morphological features

Benchmark `morphology.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

A token counts as correct only if all its universal features (UFeats) are right, including those a model does not predict at all. This makes the scores comparable between models.

### [UD Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474)

| Model | UFeats | UPOS+UFeats | Feature F1 | Macro F1 |
|:--|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 67.31 | 65.31 | 86.49 | 48.10 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 69.60 | 67.81 | 88.96 | 49.76 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 70.90 | 69.22 | 90.24 | 50.38 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **73.08** | **71.47** | **92.08** | **51.24** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 58.72 | 51.30 | 80.23 | 46.12 |

UFeats per part:

| Model | la_circse-ud-test | la_ittb-ud-test | la_llct-ud-test | la_perseus-ud-test | la_proiel-ud-test | la_udante-ud-test |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 58.38 | 76.64 | 73.11 | 73.04 | 54.31 | 57.76 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 59.75 | 77.48 | 75.16 | 76.14 | 58.33 | 62.57 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 62.07 | 77.93 | 76.15 | 77.50 | 60.49 | 63.85 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **63.62** | **79.35** | **77.69** | **82.17** | **62.70** | **67.73** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 51.89 | 65.55 | 53.54 | 74.22 | 54.50 | 54.32 |

### [UD Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f)

| Model | UFeats | UPOS+UFeats | Feature F1 | Macro F1 |
|:--|--:|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 64.07 | 57.11 | 82.58 | 73.17 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 66.73 | 59.15 | 85.64 | 75.29 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 71.80 | 64.56 | 89.44 | 79.47 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 64.60 | 54.08 | 81.18 | 47.61 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 69.52 | 60.50 | 86.45 | 51.88 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 73.22 | 64.97 | 89.45 | 54.66 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | **82.48** | **77.81** | **92.78** | **84.51** |

UFeats per part:

| Model | grc_perseus | grc_proiel | grc_ptnk |
|:--|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 52.20 | 86.65 | 59.09 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 56.01 | 89.93 | 58.59 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 62.50 | **93.33** | **62.94** |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 81.48 | 51.40 | 47.37 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 88.27 | 55.57 | 49.48 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **93.18** | 57.80 | 52.60 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 89.34 | 92.77 | 55.33 |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | – |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | – |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | – |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | – |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | lamon | lamonpy 0.2.0 | [0.2.0](https://pypi.org/project/lamonpy/0.2.0/) | – |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_trf | 3.7.5 | [grc_proiel_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_trf | 3.7.5 | [grc_perseus_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | grc_odycy_joint_trf | 0.7.0 | [grc_odycy_joint_trf-0.7.0-py3-none-any.whl](https://huggingface.co/chcaa/grc_odycy_joint_trf/resolve/83046e93fa6b5dee122c3ca7cff1377512928143/grc_odycy_joint_trf-0.7.0-py3-none-any.whl) | input_normalization: elision_to_u2019 |

## Morphological features the model knows

Benchmark `morphology_own_features.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

The same, but each model is scored only on the universal features in its label inventory (listed below), as model cards usually report it. A model that knows fewer features has an easier task, so compare these scores with care. LatinCy, for instance, predicts no PronType, Degree, Polarity, Poss, Reflex or NumType.

### [UD Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474)

| Model | UFeats (own) | Feature F1 | Macro F1 |
|:--|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 83.59 | 90.74 | 90.85 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 86.35 | 93.35 | 94.00 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 88.47 | 94.69 | 95.17 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **91.64** | **96.62** | **96.78** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 67.85 | 83.39 | 78.41 |

UFeats (own) per part:

| Model | la_circse-ud-test | la_ittb-ud-test | la_llct-ud-test | la_perseus-ud-test | la_proiel-ud-test | la_udante-ud-test |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 79.79 | 93.58 | 90.16 | 81.29 | 65.77 | 75.54 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 81.81 | 94.40 | 92.92 | 84.68 | 70.68 | 80.89 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 86.22 | 95.34 | 94.35 | 86.57 | 73.61 | 82.95 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **88.31** | **98.05** | **96.16** | **91.99** | **76.64** | **89.44** |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | 60.25 | 77.87 | 60.65 | 80.11 | 59.30 | 68.20 |

### [UD Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f)

| Model | UFeats (own) | Feature F1 | Macro F1 |
|:--|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 64.07 | 82.58 | 73.17 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 66.73 | 85.64 | 75.29 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 71.80 | 89.44 | 79.47 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 71.59 | 84.38 | 71.42 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 76.61 | 89.84 | 77.81 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 80.56 | **92.96** | 81.99 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | **82.48** | 92.78 | **84.51** |

UFeats (own) per part:

| Model | grc_perseus | grc_proiel | grc_ptnk |
|:--|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 52.20 | 86.65 | 59.09 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 56.01 | 89.93 | 58.59 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 62.50 | **93.33** | 62.94 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 81.48 | 66.10 | 58.63 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 88.27 | 70.57 | 60.77 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **93.18** | 73.42 | **64.16** |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 89.34 | 92.77 | 55.33 |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | – |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | – |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | – |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | – |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | lamon | lamonpy 0.2.0 | [0.2.0](https://pypi.org/project/lamonpy/0.2.0/) | – |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_trf | 3.7.5 | [grc_proiel_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_trf | 3.7.5 | [grc_perseus_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | grc_odycy_joint_trf | 0.7.0 | [grc_odycy_joint_trf-0.7.0-py3-none-any.whl](https://huggingface.co/chcaa/grc_odycy_joint_trf/resolve/83046e93fa6b5dee122c3ca7cff1377512928143/grc_odycy_joint_trf-0.7.0-py3-none-any.whl) | input_normalization: elision_to_u2019 |

Features evaluated (✅ in the model's label inventory and scored, ⬜ not predicted by the model):

| Model | Aspect | Case | Definite | Degree | Gender | Mood | Number | Person | Polarity | Poss | PronType | Reflex | Tense | VerbForm | Voice |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | ✅ | ✅ | ⬜ | ⬜ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | ✅ | ✅ | ⬜ | ⬜ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | ✅ | ✅ | ⬜ | ⬜ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | ✅ | ✅ | ⬜ | ⬜ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [Lamon](https://pypi.org/project/lamonpy/0.2.0/) | ✅ | ✅ | ⬜ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ⬜ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ⬜ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | ✅ | ✅ | ⬜ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ✅ | ✅ | ✅ |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

## Dependency parsing

Benchmark `dependency_parsing.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

### [UD Latin](https://huggingface.co/datasets/daidalos-project/latin_treebanks_ud_test/tree/14ab3708f8f55eaa700ac5828cb3351fe5346474)

| Model | UAS | LAS | CLAS | MLAS | BLEX |
|:--|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 75.03 | 69.53 | 64.12 | 34.77 | 59.51 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 78.21 | 73.39 | 68.61 | 38.19 | 63.45 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 80.97 | 76.60 | 72.52 | 41.47 | 67.36 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **87.23** | **83.24** | **80.06** | **47.77** | **74.47** |

LAS per part:

| Model | la_circse-ud-test | la_ittb-ud-test | la_llct-ud-test | la_perseus-ud-test | la_proiel-ud-test | la_udante-ud-test |
|:--|--:|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 52.14 | 81.22 | 85.38 | 58.45 | 64.58 | 53.98 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 56.33 | 81.85 | 90.98 | 62.78 | 69.61 | 59.75 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 66.18 | 84.09 | 91.91 | 65.33 | 72.75 | 60.47 |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **72.52** | **89.52** | **94.44** | **76.58** | **79.64** | **73.55** |

### [UD Ancient Greek](https://huggingface.co/datasets/daidalos-project/ancient_greek_treebanks_ud_test/tree/b40a2b73e83317051e42b3cb19f90399a04f783f)

| Model | UAS | LAS | CLAS | MLAS | BLEX |
|:--|--:|--:|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 63.63 | 50.08 | 44.16 | 18.35 | 38.62 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 70.35 | 57.23 | 52.50 | 22.76 | 46.55 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 76.20 | 63.60 | 60.42 | 27.63 | 52.48 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 62.81 | 49.69 | 42.24 | 15.88 | 36.97 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 71.86 | 59.52 | 54.44 | 23.49 | 48.27 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **78.85** | 67.81 | 64.92 | 32.04 | **56.02** |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 78.08 | **69.04** | **65.68** | **41.20** | 53.15 |

LAS per part:

| Model | grc_perseus | grc_proiel | grc_ptnk |
|:--|--:|--:|--:|
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 39.84 | 64.35 | 52.46 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 50.28 | 69.74 | 55.23 |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 58.47 | **75.60** | 58.54 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 55.32 | 45.15 | 44.14 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 67.59 | 53.06 | 51.46 |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | **78.24** | 58.85 | 58.21 |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | 71.07 | 73.07 | **59.75** |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | – |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | – |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | – |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | – |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy proiel trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_trf | 3.7.5 | [grc_proiel_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [greCy perseus trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_trf | 3.7.5 | [grc_perseus_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_trf-3.7.5-py3-none-any.whl) | input_normalization: elision_to_u02bc |
| [odyCy](https://huggingface.co/chcaa/grc_odycy_joint_trf/blob/83046e93fa6b5dee122c3ca7cff1377512928143/README.md) | grc_odycy_joint_trf | 0.7.0 | [grc_odycy_joint_trf-0.7.0-py3-none-any.whl](https://huggingface.co/chcaa/grc_odycy_joint_trf/resolve/83046e93fa6b5dee122c3ca7cff1377512928143/grc_odycy_joint_trf-0.7.0-py3-none-any.whl) | input_normalization: elision_to_u2019 |

## Named entity recognition

Benchmark `ner.yaml`, run on 2026-12-10 with SEFLAG 1.1.0.

### [Herodotos (Latin)](https://huggingface.co/datasets/daidalos-project/Herodotos_dataset/tree/6e5affb55837184fa7b2896926d4ecb1b2c86994)

| Model | Precision | Recall | F1 | Unlabelled F1 | Macro F1 |
|:--|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 82.86 | 86.44 | 84.61 | 86.98 | 83.12 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 81.68 | 85.49 | 83.54 | 86.71 | 82.00 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | **83.74** | **86.73** | **85.20** | **87.82** | **83.76** |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | 77.81 | 85.18 | 81.33 | 84.53 | 80.00 |

F1 per part:

| Model | CW | GWtest | Ovid | PlinyElder | PlinyYounger |
|:--|--:|--:|--:|--:|--:|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | 96.48 | 95.45 | 81.31 | **79.95** | 84.33 |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | 95.45 | 94.53 | 82.76 | 77.75 | 85.80 |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | 94.92 | 94.87 | **86.38** | 78.68 | **94.00** |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | **96.51** | **96.07** | 78.17 | 73.53 | 90.69 |

### [Yousef et al. (Ancient Greek)](https://huggingface.co/UGARIT/flair_grc_multi_ner/tree/7a0442e20b01fd60743b77b7545b76ca847a98e0)

| Model | Precision | Recall | F1 | Unlabelled F1 | Macro F1 |
|:--|--:|--:|--:|--:|--:|
| [UGARIT Flair (flair_grc_bert_ner)](https://huggingface.co/UGARIT/flair_grc_bert_ner/blob/971ad46dbb24e7314861f82465cd2184d98c3e3c/README.md) | **89.27** | **87.38** | **88.32** | 92.75 | **85.09** |
| [UGARIT BERT (grc-ner-bert)](https://huggingface.co/UGARIT/grc-ner-bert/blob/e751fd8991e9f71578aaa6d80a8cebf591f9c5f5/README.md) | 98.32 † | 98.61 † | 98.47 † | 98.90 † | 98.19 † |
| [UGARIT XLM-R (grc-ner-xlmr)](https://huggingface.co/UGARIT/grc-ner-xlmr/blob/8a538339b620c0f5c10942c7a63d7fbdf32a2cd7/README.md) | 98.50 † | 99.10 † | 98.80 † | 99.55 † | 98.51 † |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 64.30 | 58.56 | 61.29 | 88.49 | 51.62 |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 65.63 | 68.74 | 67.15 | 91.32 | 56.67 |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 65.35 | 65.26 | 65.30 | **93.77** | 54.40 |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 64.87 | 68.24 | 66.52 | 91.25 | 56.54 |
| [greCy ner trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | 73.09 | 70.82 | 71.94 | 82.57 | 64.17 |

† UGARIT BERT (grc-ner-bert) and UGARIT XLM-R (grc-ner-xlmr): probably trained on texts of this test set: the scores are far above those on the model's own test set (F1 75–94 per class), while UGARIT Flair, evaluated on this test set by its authors, scores as reported.

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [LatinCy sm](https://huggingface.co/latincy/la_core_web_sm/blob/c433837a66f74643ba49bf853b87927954c7d701/README.md) | la_core_web_sm | 3.9.8 | [la_core_web_sm-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_sm/resolve/c433837a66f74643ba49bf853b87927954c7d701/la_core_web_sm-3.9.8-py3-none-any.whl) | input_normalization: nfc, lunate_sigma |
| [LatinCy md](https://huggingface.co/latincy/la_core_web_md/blob/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/README.md) | la_core_web_md | 3.9.8 | [la_core_web_md-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_md/resolve/45c9ac84afecfeb54bc0f6abacbc0aaf9ce1850e/la_core_web_md-3.9.8-py3-none-any.whl) | input_normalization: nfc, lunate_sigma |
| [LatinCy lg](https://huggingface.co/latincy/la_core_web_lg/blob/eef57207424f80d2e3806315bdc08554f432f740/README.md) | la_core_web_lg | 3.9.8 | [la_core_web_lg-3.9.8-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_lg/resolve/eef57207424f80d2e3806315bdc08554f432f740/la_core_web_lg-3.9.8-py3-none-any.whl) | input_normalization: nfc, lunate_sigma |
| [LatinCy trf](https://huggingface.co/latincy/la_core_web_trf/blob/8e4accad1fd30bc962703d00ac3e7c0374125af0/README.md) | la_core_web_trf | 3.9.9 | [la_core_web_trf-3.9.9-py3-none-any.whl](https://huggingface.co/latincy/la_core_web_trf/resolve/8e4accad1fd30bc962703d00ac3e7c0374125af0/la_core_web_trf-3.9.9-py3-none-any.whl) | input_normalization: nfc, lunate_sigma |
| [UGARIT Flair (flair_grc_bert_ner)](https://huggingface.co/UGARIT/flair_grc_bert_ner/blob/971ad46dbb24e7314861f82465cd2184d98c3e3c/README.md) | UGARIT/flair_grc_bert_ner | revision 971ad46 | [971ad46dbb24e7314861f82465cd2184d98c3e3c](https://huggingface.co/UGARIT/flair_grc_bert_ner/tree/971ad46dbb24e7314861f82465cd2184d98c3e3c) | input_normalization: elision_to_u2019 |
| [UGARIT BERT (grc-ner-bert)](https://huggingface.co/UGARIT/grc-ner-bert/blob/e751fd8991e9f71578aaa6d80a8cebf591f9c5f5/README.md) | UGARIT/grc-ner-bert | revision e751fd8 | [e751fd8991e9f71578aaa6d80a8cebf591f9c5f5](https://huggingface.co/UGARIT/grc-ner-bert/tree/e751fd8991e9f71578aaa6d80a8cebf591f9c5f5) | input_normalization: elision_to_u2019 |
| [UGARIT XLM-R (grc-ner-xlmr)](https://huggingface.co/UGARIT/grc-ner-xlmr/blob/8a538339b620c0f5c10942c7a63d7fbdf32a2cd7/README.md) | UGARIT/grc-ner-xlmr | revision 8a53833 | [8a538339b620c0f5c10942c7a63d7fbdf32a2cd7](https://huggingface.co/UGARIT/grc-ner-xlmr/tree/8a538339b620c0f5c10942c7a63d7fbdf32a2cd7) | – |
| [greCy proiel sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_sm | 3.7.5 | [grc_proiel_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_sm-3.7.5-py3-none-any.whl) | input_normalization: nfc, elision_to_u02bc, final_sigma |
| [greCy proiel lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_proiel_lg | 3.7.5 | [grc_proiel_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_proiel_lg-3.7.5-py3-none-any.whl) | input_normalization: nfc, elision_to_u02bc, final_sigma |
| [greCy perseus sm](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_sm | 3.7.5 | [grc_perseus_sm-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_sm-3.7.5-py3-none-any.whl) | input_normalization: nfc, elision_to_u02bc, final_sigma |
| [greCy perseus lg](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_perseus_lg | 3.7.5 | [grc_perseus_lg-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_perseus_lg-3.7.5-py3-none-any.whl) | input_normalization: nfc, elision_to_u02bc, final_sigma |
| [greCy ner trf](https://github.com/jmyerston/greCy/tree/37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8) | grc_ner_trf | 3.7.5 | [grc_ner_trf-3.7.5-py3-none-any.whl](https://github.com/jmyerston/greCy/releases/download/v3.7.5/grc_ner_trf-3.7.5-py3-none-any.whl) | input_normalization: nfc, elision_to_u02bc, final_sigma |

## Word similarity

Benchmark `word_similarity.yaml`, run on 2026-12-09 with SEFLAG 1.1.0.

### [AGREE (Ancient Greek)](https://zenodo.org/records/8027490)

| Model | Spearman | Pearson | Coverage |
|:--|--:|--:|--:|
| [fastText CBOW 50](https://zenodo.org/records/7630945) | 0.3770 | 0.3783 | 76.63 |
| [fastText CBOW 100](https://zenodo.org/records/7630945) | 0.3803 | 0.3839 | 76.63 |
| [fastText CBOW 150](https://zenodo.org/records/7630945) | 0.3865 | 0.3910 | 76.63 |
| [fastText skip-gram 50](https://zenodo.org/records/7630945) | 0.4058 | 0.4079 | 76.63 |
| [fastText skip-gram 100](https://zenodo.org/records/7630945) | **0.4279** | **0.4298** | 76.63 |
| [fastText skip-gram 150](https://zenodo.org/records/7630945) | 0.4247 | 0.4263 | 76.63 |
| [fastText skip-gram 300](https://zenodo.org/records/7630945) | 0.4114 | 0.4127 | 76.63 |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [fastText CBOW 50](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim50.vec | md5 7b00b76b1464… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim50.vec/content) | – |
| [fastText CBOW 100](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim100.vec | md5 abe5a99b83bd… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim100.vec/content) | – |
| [fastText CBOW 150](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim150.vec | md5 c05bc78cf255… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim150.vec/content) | – |
| [fastText skip-gram 50](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim50.vec | md5 3653ec493e03… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim50.vec/content) | – |
| [fastText skip-gram 100](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim100.vec | md5 1aa80199cec5… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim100.vec/content) | – |
| [fastText skip-gram 150](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim150.vec | md5 f49be78c9e5b… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim150.vec/content) | – |
| [fastText skip-gram 300](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim300.vec | md5 142ac279b44f… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim300.vec/content) | – |

## Neighbour retrieval

Benchmark `word_retrieval.yaml`, run on 2026-12-09 with SEFLAG 1.1.0.

### [AGREE (Ancient Greek)](https://zenodo.org/records/8027490)

| Model | Hits@1 | Hits@10 | MRR@10 | Coverage |
|:--|--:|--:|--:|--:|
| [fastText CBOW 50](https://zenodo.org/records/7630945) | 0.68 | 3.64 | 0.0152 | 81.63 |
| [fastText CBOW 100](https://zenodo.org/records/7630945) | 0.45 | 3.64 | 0.0127 | 81.63 |
| [fastText CBOW 150](https://zenodo.org/records/7630945) | 0.68 | 2.95 | 0.0118 | 81.63 |
| [fastText skip-gram 50](https://zenodo.org/records/7630945) | 0.68 | 4.77 | 0.0180 | 81.63 |
| [fastText skip-gram 100](https://zenodo.org/records/7630945) | **1.14** | 5.45 | **0.0227** | 81.63 |
| [fastText skip-gram 150](https://zenodo.org/records/7630945) | 0.45 | **5.68** | 0.0201 | 81.63 |
| [fastText skip-gram 300](https://zenodo.org/records/7630945) | 0.23 | 4.32 | 0.0126 | 81.63 |

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [fastText CBOW 50](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim50.vec | md5 7b00b76b1464… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim50.vec/content) | – |
| [fastText CBOW 100](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim100.vec | md5 abe5a99b83bd… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim100.vec/content) | – |
| [fastText CBOW 150](https://zenodo.org/records/7630945) | grc_fasttext_cbow_nn2_xn10_dim150.vec | md5 c05bc78cf255… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_cbow_nn2_xn10_dim150.vec/content) | – |
| [fastText skip-gram 50](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim50.vec | md5 3653ec493e03… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim50.vec/content) | – |
| [fastText skip-gram 100](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim100.vec | md5 1aa80199cec5… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim100.vec/content) | – |
| [fastText skip-gram 150](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim150.vec | md5 f49be78c9e5b… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim150.vec/content) | – |
| [fastText skip-gram 300](https://zenodo.org/records/7630945) | grc_fasttext_skipgram_nn2_xn10_dim300.vec | md5 142ac279b44f… | [content](https://zenodo.org/api/records/7630945/files/grc_fasttext_skipgram_nn2_xn10_dim300.vec/content) | – |

## Synonym selection

Benchmark `synonym_selection.yaml`, run on 2026-12-09 with SEFLAG 1.1.0.

### [LASLA synonyms (Latin)](https://zenodo.org/records/4022818)

| Model | Accuracy | Chance | Coverage |
|:--|--:|--:|--:|
| [fastText CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-CBOW-win10-min5.vec) | 80.57 | 25.00 | 63.43 |
| [fastText skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-SKIP-win5-min5.vec) | **86.91** | 25.00 | 63.43 |
| [fastText CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-CBOW-win10-min5.vec) | 79.43 | 25.00 | 63.43 |
| [fastText skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-SKIP-win5-min5.vec) | 86.40 | 25.00 | 63.43 |
| [word2vec CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w5-CBOW.bin) | 81.14 | 25.00 | 63.43 |
| [word2vec skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w10-SKIP.bin) | 79.83 | 25.00 | 63.43 |
| [word2vec CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w5-CBOW.bin) | 80.86 | 25.00 | 63.43 |
| [word2vec skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w10-SKIP.bin) | 79.49 | 25.00 | 63.43 |
| [fastText skip-gram 100 (Opera Maiora lemmas)](https://embeddings.lila-erc.eu/samples/download/OperaMaiora/opera-maiora-lemmas_skip_100.vec) | 87.10 † | 25.00 † | 1.12 † |

† fastText skip-gram 100 (Opera Maiora lemmas): its vocabulary (6,724 lemmas of Thomas Aquinas' works) covers only 31 of the 2,759 items, so the accuracy rests on very few of them.

Models and settings (the model links point to the evaluated version; Source is what was installed or downloaded):

| Model | Name | Version | Source | Normalization |
|:--|:--|:--|:--|:--|
| [fastText CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-CBOW-win10-min5.vec) | allLASLA-lemmi-fast-100-CBOW-win10-min5.vec | sha256 1ebf26e1565d… | [allLASLA-lemmi-fast-100-CBOW-win10-min5.vec](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-CBOW-win10-min5.vec) | – |
| [fastText skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-SKIP-win5-min5.vec) | allLASLA-lemmi-fast-100-SKIP-win5-min5.vec | sha256 4252e2d9ce4e… | [allLASLA-lemmi-fast-100-SKIP-win5-min5.vec](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-100-SKIP-win5-min5.vec) | – |
| [fastText CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-CBOW-win10-min5.vec) | allLASLA-lemmi-fast-300-CBOW-win10-min5.vec | sha256 56354ce18d28… | [allLASLA-lemmi-fast-300-CBOW-win10-min5.vec](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-CBOW-win10-min5.vec) | – |
| [fastText skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-SKIP-win5-min5.vec) | allLASLA-lemmi-fast-300-SKIP-win5-min5.vec | sha256 ebe036f0442b… | [allLASLA-lemmi-fast-300-SKIP-win5-min5.vec](https://embeddings.lila-erc.eu/samples/download/fasttext/allLASLA-lemmi-fast-300-SKIP-win5-min5.vec) | – |
| [word2vec CBOW 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w5-CBOW.bin) | allLASLAlemmi-vector-100-nocase-w5-CBOW.bin | sha256 0d2c62b22fc0… | [allLASLAlemmi-vector-100-nocase-w5-CBOW.bin](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w5-CBOW.bin) | – |
| [word2vec skip-gram 100 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w10-SKIP.bin) | allLASLAlemmi-vector-100-nocase-w10-SKIP.bin | sha256 44f9d63723d1… | [allLASLAlemmi-vector-100-nocase-w10-SKIP.bin](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-100-nocase-w10-SKIP.bin) | – |
| [word2vec CBOW 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w5-CBOW.bin) | allLASLAlemmi-vector-300-nocase-w5-CBOW.bin | sha256 4fa5f6cc2706… | [allLASLAlemmi-vector-300-nocase-w5-CBOW.bin](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w5-CBOW.bin) | – |
| [word2vec skip-gram 300 (LASLA lemmas)](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w10-SKIP.bin) | allLASLAlemmi-vector-300-nocase-w10-SKIP.bin | sha256 1a7b1874610a… | [allLASLAlemmi-vector-300-nocase-w10-SKIP.bin](https://embeddings.lila-erc.eu/samples/download/word2vec/allLASLAlemmi-vector-300-nocase-w10-SKIP.bin) | – |
| [fastText skip-gram 100 (Opera Maiora lemmas)](https://embeddings.lila-erc.eu/samples/download/OperaMaiora/opera-maiora-lemmas_skip_100.vec) | opera-maiora-lemmas_skip_100.vec | sha256 05f4a8ce4561… | [opera-maiora-lemmas_skip_100.vec](https://embeddings.lila-erc.eu/samples/download/OperaMaiora/opera-maiora-lemmas_skip_100.vec) | – |

## Reproducing the results

The benchmarks are installed with SEFLAG. Each runs all its models; models with conflicting dependencies (the transformer pipelines of LatinCy, greCy and odyCy) run in separate environments that [uv](https://docs.astral.sh/uv/) creates on first use:

```bash
BENCHMARKS="$(python -c "import importlib.resources as r; print(r.files('seflag') / 'benchmarks')")"
for f in "$BENCHMARKS"/*.yaml; do seflag run --output benchmark_results "$f"; done
```

The model versions are those of SEFLAG's install hints (`seflag run` prints the command for a missing model). In a checkout of the repository, `python docs/results/update.py benchmark_results` then updates this page and the README.
