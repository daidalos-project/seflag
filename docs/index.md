# SEFLAG

**S**ystematic **E**valuation **F**ramework for NLP models and datasets in **L**atin and **A**ncient **G**reek.

You describe an evaluation in a YAML file: task, language, dataset, model, and how predictions are compared with the
gold standard. SEFLAG runs it without you having to deal with the formats and APIs of the individual NLP platforms,
and saves every result together with everything needed to reproduce it.

```bash
pip install seflag
seflag list -v                 # tasks, dataset sources, models and all their options
seflag run my_evaluation.yaml  # prints the scores, writes seflag_results/<name>_<timestamp>.json
```

Where to start:

* **New to SEFLAG?** The {doc}`overview` covers installation, the first evaluation, comparing several models and
  the Python API.
* **Evaluating on your own data?** {doc}`guides/adding-datasets` shows how to use data in existing formats without
  writing code, and how to write a dataset adapter when that is not enough.
* **Evaluating your own model or another NLP tool?** {doc}`guides/adding-models` shows which models work without
  code, and how to write a backend for the others.
* **Measuring something SEFLAG does not measure yet?** {doc}`guides/adding-tasks` shows how to write a task.
* **Comparing parsing scores with a model card?** {doc}`background/dependency-metrics` explains how SEFLAG's
  scores differ from spaCy's and how to compute spaCy's with SEFLAG.
* **Looking for the scores of a model?** The {doc}`results/index` list all models SEFLAG supports on all
  benchmarks that fit them.
* **Looking up an option?** The {doc}`reference/configuration` lists every option of every built-in component.

```{toctree}
:hidden:
:caption: Getting started

overview
```

```{toctree}
:hidden:
:caption: Guides

guides/adding-datasets
guides/adding-models
guides/adding-tasks
```

```{toctree}
:hidden:
:caption: Background

background/encoding
background/dependency-metrics
```

```{toctree}
:hidden:
:caption: Results

results/index
```

```{toctree}
:hidden:
:caption: Reference

reference/configuration
reference/api
```
