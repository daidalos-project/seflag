# Configuration reference

A configuration has the sections `task`, `language`, `dataset`, `model`, `options` and `output`. The `task`,
`dataset` and `model` sections select a component by name (`type`, `source`, `backend`); all other keys in these
sections are that component's options, listed below. The options on this page are generated from the code, so they
always match the installed version. `seflag list -v` prints the same information on the command line, including
components added by plugins.

```yaml
task: lemmatization          # task.type, with its options as a mapping: task: {type: lemmatization, exclude_upos: [PUNCT]}
language: la                 # la (Latin) or grc (Ancient Greek)
dataset:
  source: conllu             # one of the dataset sources below
  path: data/ud_latin_test   # options of that source
model:
  backend: spacy             # one of the backends below
  name: la_core_web_lg       # options of that backend
options:                     # how predictions are compared with the gold standard
  label_normalization: [nfc]
```

## General options

```{eval-rst}
.. autopydantic_model:: seflag.config.EvaluationOptions
.. autopydantic_model:: seflag.config.OutputOptions
.. autopydantic_model:: seflag.launcher.LauncherSpec
```

## Tasks (`task.type`)

```{eval-rst}
.. autopydantic_model:: seflag.tasks.lemmatization.LemmatizationTask.Config
   :model-signature-prefix: lemmatization
.. autopydantic_model:: seflag.tasks.pos_tagging.PosTaggingTask.Config
   :model-signature-prefix: pos_tagging
.. autopydantic_model:: seflag.tasks.morphology.MorphologyTask.Config
   :model-signature-prefix: morphology
.. autopydantic_model:: seflag.tasks.dependency_parsing.DependencyParsingTask.Config
   :model-signature-prefix: dependency_parsing
.. autopydantic_model:: seflag.tasks.ner.NerTask.Config
   :model-signature-prefix: ner
.. autopydantic_model:: seflag.tasks.embeddings.WordSimilarityTask.Config
   :model-signature-prefix: word_similarity
.. autopydantic_model:: seflag.tasks.embeddings.WordRetrievalTask.Config
   :model-signature-prefix: word_retrieval
.. autopydantic_model:: seflag.tasks.embeddings.SynonymSelectionTask.Config
   :model-signature-prefix: synonym_selection
```

## Dataset sources (`dataset.source`)

```{eval-rst}
.. autopydantic_model:: seflag.data.conllu.ConlluDataset.Config
   :model-signature-prefix: conllu
.. autopydantic_model:: seflag.data.columns.ColumnsDataset.Config
   :model-signature-prefix: columns
.. autopydantic_model:: seflag.data.huggingface.HuggingFaceDataset.Config
   :model-signature-prefix: huggingface
.. autopydantic_model:: seflag.data.lexical.WordPairsDataset.Config
   :model-signature-prefix: word_pairs
.. autopydantic_model:: seflag.data.lexical.WordChoicesDataset.Config
   :model-signature-prefix: word_choices
```

## Model backends (`model.backend`)

```{eval-rst}
.. autopydantic_model:: seflag.backends.spacy.SpacyBackend.Config
   :model-signature-prefix: spacy
.. autopydantic_model:: seflag.backends.transformers.TransformersBackend.Config
   :model-signature-prefix: transformers
.. autopydantic_model:: seflag.backends.flair.FlairBackend.Config
   :model-signature-prefix: flair
.. autopydantic_model:: seflag.backends.morpheus.MorpheusBackend.Config
   :model-signature-prefix: morpheus
.. autopydantic_model:: seflag.backends.lamon.LamonBackend.Config
   :model-signature-prefix: lamon
.. autopydantic_model:: seflag.backends.embeddings.GensimBackend.Config
   :model-signature-prefix: gensim
```

## Normalizers

The values allowed in `options.input_normalization` and `options.label_normalization`, applied in the order given.
See {doc}`../background/encoding` for which datasets and models need which normalizers.

```{include} _generated/normalizers.md
```
