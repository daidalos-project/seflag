# Adding a model

A model in SEFLAG is wrapped by a *backend*: a class that gives the gold words of each sentence to an NLP tool and
returns its annotations as spaCy `Doc` objects. Many models need no new backend at all, because they are published in
a format that an existing backend reads. Write a backend only for a tool that none of them covers.

```{contents} On this page
:local:
:depth: 1
```

## Step 1: Pick a backend that already exists

| Your model | `model.backend` | Predicts |
|---|---|---|
| A spaCy pipeline: an installed package (LatinCy, greCy) or a directory with your own trained pipeline | `spacy` | Whatever the pipeline has: lemmas, POS tags, morphology, dependencies, entities |
| A Hugging Face token classification model (`AutoModelForTokenClassification`) | `transformers` | Entities, UPOS or XPOS tags |
| A flair `SequenceTagger`, on the Hub or as a local `.pt` file | `flair` | Entities, UPOS or XPOS tags |
| Static word embeddings: fastText, word2vec, gensim `KeyedVectors` | `gensim` | Vectors for the word embedding tasks |
| The Morpheus morphological analyser | `morpheus` | Lemmas |
| The Lamon Latin tagger | `lamon` | Lemmas, POS tags, morphology |

The {doc}`../reference/configuration` lists the options of each backend. Your own spaCy pipeline, for example:

```yaml
task: lemmatization
language: la
dataset:
  source: conllu
  path: data/ud_latin_test
model:
  backend: spacy
  name: models/my_pipeline/model-best   # an installed package name or a directory
  exclude: [merge_entities]             # components that change the tokenization must not run
```

A token classification model from the Hub, pinned to one revision:

```yaml
model:
  backend: transformers
  name: my-organisation/latin-ner-bert
  revision: 7d3c0b2     # pin a commit, so that the results stay reproducible
```

Models whose labels differ from those of the gold data do not need a new backend either. Spelling differences are
handled by `options.input_normalization` and `options.label_normalization` (see {doc}`../background/encoding`),
and different entity labels by the label mappings of the `ner` task.

### Models with conflicting dependencies

If a model needs package versions that conflict with your environment (an old flair, a different torch), let
SEFLAG run the backend in a separate environment. With `requirements`, [uv](https://docs.astral.sh/uv/) creates and
caches that environment on first use; with `command`, any Python interpreter with SEFLAG installed is used, e.g. a
conda environment:

```yaml
model:
  backend: flair
  name: UGARIT/flair_grc_bert_ner
  launcher:
    requirements: [flair==0.15.1]
    # or: command: [conda, run, --no-capture-output, -n, seflag-flair, python]
```

The rest of the evaluation stays in your environment. The results record the command and the package versions of
the separate environment.

## Writing a backend

### The contract

A backend subclasses {class}`seflag.backends.base.Backend` and provides:

`Config`
: A nested pydantic model with the backend's options: the keys of the configuration's `model` section besides
  `backend` and `launcher`. Give every field a `description`.

`description`
: One line that `seflag list` shows next to the backend's name.

`predict(sentences)`
: Receives a list of sentences, each a list of words, and returns one `Doc` per sentence **with exactly these
  words**. SEFLAG checks this after every prediction and stops with an error that names the first difference.

`label_inventory(layer)` (optional)
: The labels the model can predict for an annotation layer, or `None` if unknown. Tasks use it for their reports;
  e.g. the NER task lists the entity labels the model knows next to the gold labels.

`metadata()` (optional, but expected)
: A dictionary that identifies the model: name, version, revision, file hash. It is stored in the provenance of every
  result, so that a score can be traced back to the exact model.

`self.config` holds the validated `Config`, and `self.evaluation` the whole evaluation configuration (e.g.
`self.evaluation.language`, `self.evaluation.options`, or `self.evaluation.resolve_path()` for paths relative to the
configuration file).

### Rules for predictions

* **Keep the words.** The words are the gold tokens, already normalized with `options.input_normalization`. Do not
  split, merge or change them. If a tool insists on tokenizing itself, give it the words and map its tokens back to
  them, e.g. by character offsets (the Lamon backend does this).
* **One input sentence is one sentence.** By default (`options.sentence_segmentation: gold`), a parser must not
  split a sentence, otherwise it creates several roots. In spaCy, set `token.is_sent_start` for the first word only.
* **Put each annotation where tasks look for it:**

  | Annotation | `Doc` / `Token` attribute |
  |---|---|
  | Lemma | `lemmas=` / `token.lemma_` |
  | UPOS tag (a Universal Dependencies tag, otherwise leave it empty) | `pos=` / `token.pos_` |
  | Treebank-specific tag | `tags=` / `token.tag_` |
  | Morphological features as a CoNLL-U string | `morphs=` / `token.morph` |
  | Dependencies: absolute head index (the root points to itself) and relation (`root` for the root, in lower case) | `heads=`, `deps=` / `token.head`, `token.dep_` |
  | Entities | `doc.ents` (spaCy `Span` objects) |

* **Leave out what the model does not know.** An empty lemma or tag is scored as wrong and counted as an empty
  prediction, which is better than a guess that hides the gap. If a model predicts nothing at all for a layer the
  task compares (no lemma for any word, no parse), SEFLAG stops the evaluation and says so, instead of reporting a
  score of 0. For entities, set `doc.ents` even when no entity was found (`doc.ents = []`): that marks every word
  as outside an entity, which tells SEFLAG that the model does recognize entities.
* **Do not normalize the output.** Gold and predicted labels are normalized together, with
  `options.label_normalization`, so that the choice is visible in the configuration.
* **Load the model on first use**, not in `__init__`: SEFLAG builds the backend when it checks a configuration, which
  should be fast.
* **Import optional packages inside the backend** and raise {class}`seflag.errors.MissingDependencyError` with the
  install command if they are missing, so that SEFLAG itself works without them.

### A complete example

A full-form lexicon is a useful baseline: every word that is in the lexicon gets its lemma and POS tag, every other
word gets nothing. The lexicon is a tab-separated file with form, lemma and UPOS tag:

```text
Gallia	Gallia	PROPN
est	sum	AUX
omnis	omnis	DET
divisa	divido	VERB
in	in	ADP
partes	pars	NOUN
tres	tres	NUM
```

A backend for it:

```python
import hashlib
from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from spacy.parts_of_speech import IDS as UPOS_TAGS
from spacy.tokens import Doc
from spacy.vocab import Vocab

from seflag import Layer
from seflag.backends.base import Backend
from seflag.errors import DataError


class LexiconBackend(Backend):
    """Looks up every word in a full-form lexicon: a baseline for lemmatization and POS tagging."""

    description = "Full-form lexicon lookup (form, lemma, UPOS per line): a lemmatization and POS tagging baseline."

    class Config(BaseModel):
        model_config = ConfigDict(extra="forbid")
        lexicon: str = Field(description="Tab-separated file with form, lemma and UPOS tag; relative to the "
                                         "configuration file.")
        lowercase: bool = Field(True, description="Also look up the lower-cased word if the word itself is missing.")

    def __init__(self, config: Any, evaluation):
        super().__init__(config, evaluation)
        self._entries: dict[str, tuple[str, str]] | None = None

    @property
    def entries(self) -> dict[str, tuple[str, str]]:
        if self._entries is None:   # loaded on first use
            path = self.evaluation.resolve_path(self.config.lexicon)
            entries: dict[str, tuple[str, str]] = {}
            with path.open(encoding="utf-8") as f:
                for line_no, line in enumerate(f, start=1):
                    if not line.strip():
                        continue
                    columns = line.rstrip("\r\n").split("\t")
                    if len(columns) != 3:
                        raise DataError(f"{path}:{line_no}: expected form, lemma and UPOS, separated by tabs")
                    form, lemma, upos = columns
                    entries.setdefault(form, (lemma, upos))   # the first entry of a form wins
            self._entries = entries
        return self._entries

    def lookup(self, word: str) -> tuple[str, str]:
        entry = self.entries.get(word)
        if entry is None and self.config.lowercase:
            entry = self.entries.get(word.lower())
        return entry or ("", "")   # unknown word: no prediction

    def predict(self, sentences: list[list[str]]) -> list[Doc]:
        vocab = Vocab()
        docs: list[Doc] = []
        for words in sentences:
            found = [self.lookup(word) for word in words]
            docs.append(Doc(vocab, words=words, lemmas=[lemma for lemma, _ in found],
                            pos=[upos if upos in UPOS_TAGS else "" for _, upos in found]))
        return docs

    def label_inventory(self, layer: Layer) -> set[str] | None:
        return {upos for _, upos in self.entries.values()} if layer == Layer.UPOS else None

    def metadata(self) -> dict[str, Any]:
        path = self.evaluation.resolve_path(self.config.lexicon)
        return {"name": "lexicon", "lexicon": self.config.lexicon, "entries": len(self.entries),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
```

Register it under a name and try it on a few words. {func}`seflag.load_backend` builds a backend from a
configuration without running an evaluation, and {func}`~seflag.backends.base.check_predictions` runs the same check
as an evaluation:

```python
import seflag
from seflag import ComponentKind, Language
from seflag.backends.base import check_predictions
from seflag.data.conllu import ConlluDataset
from seflag.tasks.lemmatization import LemmatizationTask

seflag.register(ComponentKind.BACKENDS, "lexicon", LexiconBackend)

config = seflag.load_config({
    "language": Language.LATIN,
    "task": LemmatizationTask.Config(),
    "dataset": ConlluDataset.Config(path="my_treebank/"),
    "model": LexiconBackend.Config(lexicon="latin_lexicon.tsv"),
})
model = seflag.load_backend(config)
sentences = [["Gallia", "est", "omnis", "divisa", "in", "partes", "tres"], ["Belgae", "est"]]
predicted = model.predict(sentences)
check_predictions(sentences, predicted, "lexicon")
print([(t.text, t.lemma_, t.pos_) for t in predicted[1]])   # [('Belgae', '', ''), ('est', 'sum', 'AUX')]
```

Then run a complete evaluation:

```python
result = seflag.run(config)
print(result.metrics["accuracy"], result.metrics["empty_predictions"])
print(result.provenance["model"])   # the backend's metadata(), stored with the result
```

In YAML configurations of the same Python session, the backend is used like a built-in one:

```yaml
task: lemmatization
language: la
dataset:
  source: conllu
  path: data/ud_latin_test
model:
  backend: lexicon
  lexicon: latin_lexicon.tsv
```

### Making the backend available everywhere

{func}`seflag.register` only lasts for the current Python session. For the command line, other projects, and above
all for **separate environments** (`launcher`), put the backend into a Python package and declare it as an entry
point. The launched environment finds backends only this way, so it must have your package installed, e.g. with
`launcher: {requirements: [my-package]}`.

```toml
[project.entry-points."seflag.backends"]
lexicon = "my_package.backends:LexiconBackend"
```

```bash
seflag list -v
seflag run lexicon_lemma_ud.yaml
```

### Testing the backend

A backend can be tested without gold data:

* `check_predictions()` passes for sentences with punctuation, numbers, very long and one-word sentences, and words
  the model has never seen;
* each annotation ends up in the attribute listed above (e.g. `token.pos_`, not `token.tag_`, for UPOS);
* a missing optional package raises `MissingDependencyError` with an install hint;
* `metadata()` identifies the model version.

For backends that need large models, build a tiny model in the test, as SEFLAG's own tests do for transformers and
flair (`src/seflag/tests/test_backends.py`), so that the tests run in CI.

### Word embedding models

The word embedding tasks need vectors, not annotations. Their backends subclass
{class}`seflag.backends.base.EmbeddingBackend` and implement `supports_subwords`, `key()` (the vocabulary entry
a word maps to, or `None`), `vector()` and `neighbours()`; `similarity()` is computed from the vectors. Implement
`vocabulary()` too, so that `seflag inspect-encoding --model` can show the model's spelling conventions. The
`gensim` backend in `src/seflag/backends/gensim.py` is the reference. Embedding backends cannot run in a
separate environment yet.

### Contributing a backend to SEFLAG

Backends for widely used tools can become part of SEFLAG:

1. put the backend into `src/seflag/backends/`, and its dependencies into an optional extra in `pyproject.toml`;
2. add it to `BUILTINS["backends"]` in `src/seflag/registry.py` and to `BackendName` in `src/seflag/enums.py`;
3. add tests to `src/seflag/tests/test_backends.py` and example configurations to `src/seflag/examples/`;
4. document the spelling conventions of its models in `ENCODING.md`, and write a model card in
   `documentation/model_cards/` for the models used in the examples;
5. add its `Config` to the {doc}`../reference/configuration`.
