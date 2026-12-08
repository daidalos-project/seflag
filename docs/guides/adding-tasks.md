# Adding a task

A task decides *what* is measured: it compares the model's predictions with the gold standard and returns metrics.
SEFLAG takes care of everything around it: loading the data, giving the gold words to the model, checking that the
predictions line up with the gold words, and saving the results with their provenance. A new task is a small class.

```{contents} On this page
:local:
:depth: 1
```

## How a task fits into an evaluation

For sentence-based tasks, an evaluation runs these steps:

1. The dataset adapter reads the gold sentences. SEFLAG turns them into spaCy `Doc` objects that carry the
   annotation layers the task asks for in `required_layers`. If the dataset has no annotation at all for one of
   them (e.g. NER on a treebank), the evaluation stops before the model runs, and the error names the tasks that
   do fit the dataset. Evaluation matrices check this for all cells before running any.
2. The model receives the gold words of each sentence (after `options.input_normalization`) and returns one `Doc`
   per sentence. SEFLAG checks that each predicted `Doc` has exactly the gold words, so gold and predicted tokens
   always line up one to one. It also checks that the model predicted the layers in the task's `predicted_layers`
   at all (by default the same as `required_layers`); if not, the evaluation stops instead of reporting a score of
   0. Override `predicted_layers` if the task reads some gold layers that it does not compare, as the lemmatization
   task does for `exclude_upos`.
3. `task.bind_backend(model)` lets the task ask the model about itself, e.g. which labels it can predict.
4. `task.evaluate(gold, predicted)` compares the two lists of Docs and returns a
   {class}`~seflag.tasks.base.TaskResult`.

The task never loads data or models itself, so the same task works with every dataset and every model.

## Choose a base class

| Base class | Use it when | You implement |
|---|---|---|
| {class}`~seflag.tasks.base.TokenLabelTask` | every word gets one string label that is either right or wrong (lemma, tag, feature) | `label()`, optionally `include()` and `extra_metrics()` |
| {class}`~seflag.tasks.base.Task` | anything else on sentences: spans, trees, sentence-level scores | `required_layers` and `evaluate()` |
| {class}`~seflag.tasks.base.LexicalTask` | word embeddings evaluated on word lists instead of sentences | `evaluate_lexical()` |

The built-in tasks in `src/seflag/tasks/` are complete examples of all three: `lemmatization.py` and
`pos_tagging.py` use `TokenLabelTask`; `ner.py` and `dependency_parsing.py` use `Task`; `embeddings.py` uses
`LexicalTask`.

## What a task receives

**Gold Docs** contain the layers named in `required_layers`, as spaCy attributes:

| Layer | Attributes | Not annotated |
|---|---|---|
| `Layer.LEMMA` | `token.lemma_` | `""` |
| `Layer.UPOS` | `token.pos_` | `""` |
| `Layer.XPOS` | `token.tag_` | `""` |
| `Layer.MORPH` | `token.morph` | empty |
| `Layer.DEPENDENCIES` | `token.head`, `token.dep_` (the root points to itself) | the word points to itself and `dep_` is `""` |
| `Layer.ENTITIES` | `doc.ents` | `doc.user_data["entities_annotated"]` is `False` |

Every gold Doc also has `doc.user_data["sent_id"]`, `["text"]` and `["subset"]` (e.g. the treebank), which you can
use in error reports and per-subset scores.

**Predicted Docs** have the same words as the gold Docs, in the same order, with whatever the model predicted.

**`self.options`** are the configuration's {class}`~seflag.config.EvaluationOptions`. A task that compares strings
must apply `options.label_normalization` to both sides (see {func}`~seflag.normalization.get_pipeline`), and should
list at most `options.max_errors_reported` error examples. **`self.config`** holds the task's own validated options.

## What a task returns

A {class}`~seflag.tasks.base.TaskResult` with three dictionaries. Everything in them must be JSON-serializable,
because results are saved as JSON.

`metrics`
: The scores, plus counts that explain them (how many words were scored, skipped, unannotated). Name the headline
  score in the class attribute `primary_metric`: it is the score shown in the tables of evaluation matrices and
  `seflag table`. Use `None` for a score that cannot be computed (e.g. nothing was scored), not `0`.

`by_subset`
: The same scores for each subset, only if the data has more than one; include `"scored"` in each, so readers can
  judge how reliable a subset's score is.

`details`
: Everything that helps to understand the scores: most frequent errors, confusion matrices, failed examples.

{mod}`seflag.metrics` has accuracy, precision/recall/F1, confusion matrices, the most frequent errors and
correlations, in pure Python, so that results do not depend on the versions of optional libraries.

## Example: a token label task

Suppose you want to know how well models distinguish nominal from verbal words, regardless of the exact POS tag.
A {class}`~seflag.tasks.base.TokenLabelTask` only needs to say which label each word has:

```python
from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from spacy.tokens import Token

from seflag import Layer, Upos
from seflag.metrics import classification_report
from seflag.tasks.base import TokenLabelTask

NOMINAL = [Upos.NOUN, Upos.PROPN, Upos.ADJ, Upos.PRON, Upos.DET, Upos.NUM]
VERBAL = [Upos.VERB, Upos.AUX]


class WordClassTask(TokenLabelTask):
    """Accuracy of coarse word classes (nominal, verbal, other), derived from UPOS tags."""

    description = "Coarse word classes: accuracy of nominal/verbal/other, derived from UPOS tags."
    normalize_labels = False   # labels are tags, not spellings: label_normalization does not apply

    class Config(BaseModel):
        model_config = ConfigDict(extra="forbid")
        nominal: list[Upos] = Field(default_factory=lambda: list(NOMINAL), description="UPOS tags counted as nominal.")
        verbal: list[Upos] = Field(default_factory=lambda: list(VERBAL), description="UPOS tags counted as verbal.")

    @property
    def required_layers(self) -> set[Layer]:
        return {Layer.UPOS}

    def label(self, token: Token) -> str:
        if not token.pos_:
            return ""              # gold: not annotated, so not scored; predicted: counted as an empty prediction
        if token.pos_ in self.config.nominal:
            return "nominal"
        return "verbal" if token.pos_ in self.config.verbal else "other"

    def extra_metrics(self, gold: list[str], pred: list[str]) -> dict[str, Any]:
        return classification_report(gold, pred)   # precision, recall and F1 per class
```

`TokenLabelTask` does the rest. It skips words without a gold label, scores empty predictions as wrong, and
reports accuracy (its `primary_metric`), the counts, per-subset accuracy and the most frequent errors.
`include()` can exclude further words from scoring, as `exclude_upos` does in the lemmatization task.

## Example: a task with its own evaluation

Suppose you want to know in how many sentences *all* lemmas are right, which matters if each sentence is checked
by hand afterwards. That is not a per-word label, so the task subclasses {class}`~seflag.tasks.base.Task` and
implements `evaluate()` itself:

```python
from collections import defaultdict
from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from spacy.tokens import Doc

from seflag import Layer
from seflag.normalization import get_pipeline
from seflag.tasks.base import Task, TaskResult


class SentenceLemmaTask(Task):
    """Share of sentences in which every annotated word has the correct lemma."""

    description = "Lemmatization per sentence: share of sentences without any wrong lemma."
    primary_metric = "sentence_accuracy"

    class Config(BaseModel):
        model_config = ConfigDict(extra="forbid")
        min_words: int = Field(1, ge=1, description="Only score sentences with at least this many annotated words.")

    @property
    def required_layers(self) -> set[Layer]:
        return {Layer.LEMMA}

    def evaluate(self, gold: list[Doc], predicted: list[Doc]) -> TaskResult:
        normalize = get_pipeline(self.options.label_normalization)   # the same normalization on both sides
        correct_by_subset: dict[str, list[bool]] = defaultdict(list)
        failed: list[dict[str, Any]] = []
        for gold_doc, pred_doc in zip(gold, predicted, strict=True):
            pairs = [(g.text, normalize(g.lemma_), normalize(p.lemma_))
                     for g, p in zip(gold_doc, pred_doc, strict=True) if g.lemma_]   # skip unannotated words
            if len(pairs) < self.config.min_words:
                continue
            errors = [{"word": w, "gold": g, "predicted": p} for w, g, p in pairs if g != p]
            correct_by_subset[gold_doc.user_data.get("subset") or ""].append(not errors)
            if errors and len(failed) < self.options.max_errors_reported:
                failed.append({"sent_id": gold_doc.user_data.get("sent_id"), "errors": errors})

        def score(values: list[bool]) -> dict[str, Any]:
            return {"sentence_accuracy": sum(values) / len(values) if values else None, "scored": len(values)}

        everything = [c for values in correct_by_subset.values() for c in values]
        by_subset = ({s: score(v) for s, v in sorted(correct_by_subset.items())}
                     if len(correct_by_subset) > 1 else {})
        return TaskResult(metrics=score(everything), by_subset=by_subset, details={"failed_sentences": failed})
```

## Testing a task

A task can be tested without any model: build predicted Docs by hand, or compare the gold data with itself. Here
with a small CoNLL-U file in `my_treebank/`:

```python
import seflag
from seflag import Language
from seflag.config import EvaluationOptions
from spacy.tokens import Doc

gold = seflag.load_dataset({"source": "conllu", "path": "my_treebank/"}, language=Language.LATIN).docs()
task = SentenceLemmaTask(SentenceLemmaTask.Config(), EvaluationOptions())

# perfect predictions
assert task.evaluate(gold, gold).metrics["sentence_accuracy"] == 1.0

# one wrong lemma in the first sentence
first = gold[0]
wrong = Doc(first.vocab, words=[t.text for t in first], lemmas=["x"] + [t.lemma_ for t in first][1:])
result = task.evaluate(gold, [wrong, *gold[1:]])
assert result.metrics["sentence_accuracy"] == (len(gold) - 1) / len(gold)
assert result.details["failed_sentences"][0]["errors"][0]["predicted"] == "x"
```

Test the edge cases too: sentences or words without gold annotation, empty predictions, a single subset and
several, and `options.label_normalization`.

## Using the task in evaluations

Register the task under a name:

```python
from seflag import ComponentKind

seflag.register(ComponentKind.TASKS, "word_classes", WordClassTask)
seflag.register(ComponentKind.TASKS, "sentence_lemmas", SentenceLemmaTask)
```

Configurations in this Python session can now use it like a built-in task, with its options in the `task` section:

```yaml
task:
  type: sentence_lemmas
  min_words: 3
language: la
dataset:
  source: conllu
  path: data/ud_latin_test
model:
  backend: spacy
  name: la_core_web_lg
options:
  label_normalization: [v_to_u, j_to_i]
```

As for datasets, {func}`seflag.register` lasts only for the current Python session. For the command line, other
projects and models in separate environments, declare the task as an entry point of your package:

```toml
[project.entry-points."seflag.tasks"]
word_classes = "my_package.tasks:WordClassTask"
sentence_lemmas = "my_package.tasks:SentenceLemmaTask"
```

```bash
seflag list -v
seflag run sentence_lemmas.yaml
```

## Tasks that need something from the model

`bind_backend(model)` is called after the prediction and before `evaluate()`. The NER task uses it to ask the model
which entity labels it can predict at all (`model.label_inventory(Layer.ENTITIES)`) and lists them in the result
details, next to the gold labels, so that readers can see which labels the model never predicts. A model returns `None` if it cannot tell; tasks must work without
this information.

## Tasks for word embeddings

Word embedding tasks subclass {class}`~seflag.tasks.base.LexicalTask` and implement
`evaluate_lexical(items, model)`. They receive the items of a lexical dataset (word pairs or multiple-choice items)
and the embedding model, whose `in_vocabulary()`, `similarity()` and `neighbours()` methods they call directly.
SEFLAG checks that lexical tasks are only combined with lexical datasets and embedding models. See
`src/seflag/tasks/embeddings.py`.

## Contributing a task to SEFLAG

Tasks that are useful beyond one project can become part of SEFLAG:

1. put the task into `src/seflag/tasks/`, with a docstring that says exactly what is counted and what is excluded;
2. add it to `BUILTINS["tasks"]` in `src/seflag/registry.py` and to `TaskType` in `src/seflag/enums.py`;
3. add tests to `src/seflag/tests/` and an example configuration to `src/seflag/examples/`;
4. add its `Config` to the {doc}`../reference/configuration`;
5. make every choice that changes the scores a named option with a `description`, so that it is stored with the
   results (see "Explicit evaluation decisions" in the {doc}`../overview`).
