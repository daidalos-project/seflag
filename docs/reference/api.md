# Python API

## Running evaluations

```{eval-rst}
.. autofunction:: seflag.load_config
.. autofunction:: seflag.run
.. autoclass:: seflag.EvaluationResult
   :members: load, save, summary
.. autofunction:: seflag.load_matrix
.. autofunction:: seflag.run_matrix
.. autofunction:: seflag.table_from_results
.. autofunction:: seflag.load_dataset
.. autofunction:: seflag.load_backend
```

## Registering components

```{eval-rst}
.. autofunction:: seflag.register
.. autoclass:: seflag.ComponentKind
   :members:
   :undoc-members:
.. autoclass:: seflag.Layer
   :members:
   :undoc-members:
```

## Base classes for datasets

```{eval-rst}
.. autoclass:: seflag.data.base.DatasetAdapter
   :members: records, fingerprint, docs
.. autoclass:: seflag.data.records.SentenceRecord
   :members:
   :undoc-members:
.. autoclass:: seflag.data.records.TokenRecord
   :members:
   :undoc-members:
.. autoclass:: seflag.data.records.EntitySpan
   :members:
   :undoc-members:
.. autoclass:: seflag.data.records.MultiwordToken
   :members:
   :undoc-members:
.. autoclass:: seflag.data.records.EmptyNode
   :members:
   :undoc-members:
.. autopydantic_model:: seflag.data.files.FileSource
.. autoclass:: seflag.data.files.FileResolver
   :members: files, root, fingerprint
.. autoclass:: seflag.data.lexical.LexicalDataset
   :members: items, fingerprint
.. autoclass:: seflag.data.lexical.WordPair
.. autoclass:: seflag.data.lexical.ChoiceItem
```

## Base classes for tasks

```{eval-rst}
.. autoclass:: seflag.tasks.base.Task
   :members: required_layers, bind_backend, evaluate
.. autoclass:: seflag.tasks.base.TokenLabelTask
   :members: label, include, extra_metrics
.. autoclass:: seflag.tasks.base.LexicalTask
   :members: evaluate_lexical
.. autoclass:: seflag.tasks.base.TaskResult
.. automodule:: seflag.metrics
   :members:
.. autofunction:: seflag.normalization.get_pipeline
```

## Base classes for models

```{eval-rst}
.. autoclass:: seflag.backends.base.Backend
   :members: predict, label_inventory, metadata
.. autoclass:: seflag.backends.base.EmbeddingBackend
   :members: supports_subwords, key, in_vocabulary, vector, neighbours, similarity, vocabulary, metadata
.. autofunction:: seflag.backends.base.check_predictions
```
