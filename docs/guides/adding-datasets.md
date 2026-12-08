# Adding a dataset

Most datasets need no code at all. SEFLAG reads CoNLL-U, token-per-line column files, Hugging Face Hub datasets, and
lists of word pairs or multiple-choice items, from local files, from any Hub repository, or from a URL with a
checksum. Write a dataset adapter only if your data cannot be brought into one of these formats.

```{contents} On this page
:local:
:depth: 1
```

## Step 1: Pick a source that already exists

| Your data | `dataset.source` | Notes |
|---|---|---|
| CoNLL-U files (e.g. Universal Dependencies treebanks) | `conllu` | Lemmas, POS tags, morphology, dependencies |
| One token per line, columns separated by tabs (CoNLL-2003-style NER data) | `columns` | Map the columns with `columns: {form: Word, ner: Label}` |
| A dataset on the Hugging Face Hub | `huggingface` | CoNLL-U files in the repository, or a table (SEFLAG's Parquet layout or parallel list columns) |
| Word pairs with or without similarity scores | `word_pairs` | For word embedding tasks |
| Multiple-choice items (target word + candidates) | `word_choices` | For synonym selection |

The file-based sources share the same location options: `path` for local files (relative to the configuration
file), `repo`, `repo_type` and `revision` for files inside any Hub repository, and `url` with `checksum` for a single
file to download, e.g. from Zenodo. The {doc}`../reference/configuration` lists all options of each source.

A local CoNLL-U treebank, for example:

```yaml
task: lemmatization
language: la
dataset:
  source: conllu
  path: data/my_treebank       # a file, a directory, or a list of them
  pattern: "*-test.conllu"     # which files of a directory to read
model:
  backend: spacy
  name: la_core_web_lg
```

The same data, read from a fixed revision of a Hub repository:

```yaml
dataset:
  source: conllu
  repo: my-organisation/my-treebank
  path: data
  revision: 3f2a9c1            # pin a commit, so that the results stay reproducible
```

If your data is in another format (TEI, PapyGreek XML, a spreadsheet, ...), convert it to CoNLL-U or to column files
first, with a script outside of SEFLAG or with converters such as Pepper or Annatto. This is a deliberate decision:
SEFLAG itself reads only a few well-defined formats, which keeps installation simple, and the converted files are
easy to check, publish and cite.

## Step 2: Check what SEFLAG reads

Look at the data the way the evaluation will see it before you run a model on it:

```python
import seflag
from seflag import Language

dataset = seflag.load_dataset({"source": "conllu", "path": "data/my_treebank"}, language=Language.LATIN)
records = list(dataset.records())      # one SentenceRecord per sentence
docs = dataset.docs()                  # the same sentences as spaCy Docs, with all annotated layers
print(len(docs), "sentences;", [(t.text, t.lemma_, t.pos_) for t in docs[0]])
```

Then check the spelling conventions. Datasets differ in their Unicode normalization form, elision marks, u/v, j/i
and final sigma, and a mismatch with the model can cost several points (see {doc}`../background/encoding`):

```bash
seflag inspect-encoding my_evaluation.yaml --by-subset
```

Do not change the spelling of the gold data to fit a model. Use `options.input_normalization` and
`options.label_normalization` instead, so that every normalization is visible in the configuration and stored with
the results (see "Explicit evaluation decisions" in the {doc}`../overview`).

## Step 3: Document and share the dataset

A dataset that other people should use needs three more things:

1. **A datasheet.** Copy the
   [datasheet template](https://github.com/daidalos-project/seflag/blob/main/documentation/datasheets/new_Datasheet_template_for_ancient_languages.md)
   and describe the origin, annotation scheme, license and known problems of the data.
2. **A stable location.** If the license allows redistribution, convert the data to SEFLAG's Parquet layout and
   upload it to the Hub together with the datasheet as dataset card:

   ```bash
   seflag convert-conllu data/my_treebank --output my_treebank_hf   # CoNLL-U -> my_treebank_hf/data/<split>.parquet
   seflag export my_evaluation.yaml --output my_treebank_hf         # any other source, via its configuration
   hf upload my-organisation/my-treebank my_treebank_hf --repo-type dataset
   ```

   If redistribution is not allowed, read the data from its original location (`url` with `checksum`, or `repo`)
   instead of copying it.
3. **An example configuration** that evaluates a model on the dataset, with the normalizers the data needs.

## Writing a dataset adapter

If no source fits and converting the data is not an option (e.g. because the data must be downloaded from its
original location in a format SEFLAG does not read), write a dataset adapter. An adapter is a class that reads the
data and yields one {class}`~seflag.data.records.SentenceRecord` per sentence. Everything else (conversion to spaCy
Docs, checking that the task's annotation layers are present, sentence limits, provenance) is done by SEFLAG.

### The contract

A dataset adapter subclasses {class}`seflag.data.base.DatasetAdapter` and provides:

`Config`
: A nested pydantic model with the adapter's options: the keys of the configuration's `dataset` section besides
  `source`. Give every field a `description`; it is shown by `seflag list -v` and in the documentation. Subclass
  {class}`~seflag.data.files.FileSource` to get `path`, `pattern`, `repo`, `revision`, `url` and `checksum` for free.

`description`
: One line that `seflag list` shows next to the adapter's name.

`records()`
: Yields the sentences as {class}`~seflag.data.records.SentenceRecord` objects, always in the same order.

`fingerprint()`
: Returns a dictionary that identifies the exact version of the data, e.g. file hashes or a Hub commit. It is stored
  in the provenance of every result, so that differences between runs can be traced back to the data.
  {meth}`FileResolver.fingerprint() <seflag.data.files.FileResolver.fingerprint>` does this for file-based sources.

`self.config` holds the validated `Config`, and `self.evaluation` the whole evaluation configuration (e.g.
`self.evaluation.language`, or `self.evaluation.resolve_path()` for paths relative to the configuration file).

### Rules for records

Records follow the semantics of CoNLL-U, whatever the original format is:

* **One {class}`~seflag.data.records.TokenRecord` per syntactic word.** A contracted form such as *nobiscum* is two
  words (*nobis*, *cum*); keep the surface form as a {class}`~seflag.data.records.MultiwordToken` if you have it.
  Models receive exactly these words, and their predictions are compared word by word.
* **`None` means "not annotated".** Never write `"_"` or `""` for a missing lemma or tag: SEFLAG excludes words
  without gold annotation from scoring and reports how many there were. A task fails with a clear message if the
  dataset has no annotation at all for a layer it needs.
* **Heads are 1-based, 0 is the root**, as in CoNLL-U. Dependency relations go to `deprel`.
* **UPOS tags must be Universal Dependencies tags.** Treebank-specific tags go to `xpos`; morphological features to
  `feats` as a CoNLL-U string (`Case=Nom|Number=Sing`).
* **Entities** are {class}`~seflag.data.records.EntitySpan` objects with 1-based, inclusive word positions. Set
  `entities=[]` for a sentence without entities and leave it `None` for a sentence that was not annotated for
  entities. Overlapping entities are not supported.
* **`subset`** groups sentences for additional per-subset scores, e.g. the source treebank, author or file. Leave it
  `None` if there is only one group.
* **`sent_id` and `text`** identify the sentence in error reports; set them if the data has them.
* **Keep the spelling of the data.** Do not normalize forms or labels in the adapter (see Step 2).
* **Report errors with their location.** Raise {class}`seflag.errors.DataError` with file and line number for
  malformed input, and {class}`seflag.errors.ConfigError` for invalid option combinations.

### A complete example

Suppose a corpus is distributed as plain text with one sentence per line and each word written as *form/lemma*:

```text
Gallia/Gallia est/sum omnis/omnis divisa/divido in/in partes/pars tres/tres
Quarum/qui unam/unus incolunt/incolo Belgae/Belgae
```

An adapter for this format:

```python
from collections.abc import Iterator
from typing import Any

from pydantic import Field

from seflag.data.base import DatasetAdapter
from seflag.data.files import FileResolver, FileSource
from seflag.data.records import SentenceRecord, TokenRecord
from seflag.errors import DataError


class SlashTaggedDataset(DatasetAdapter):
    """Plain text, one sentence per line, every word written as form/lemma."""

    description = "One sentence per line, words as form/lemma (local files, Hub repository or URL)."

    class Config(FileSource):            # path, pattern, repo, revision, url, checksum
        separator: str = Field("/", description="Separates the form from its lemma.")

    def __init__(self, config: Any, evaluation):
        super().__init__(config, evaluation)
        self.resolver = FileResolver(config, evaluation)

    def records(self) -> Iterator[SentenceRecord]:
        for path in self.resolver.files():
            with path.open(encoding="utf-8") as f:
                for line_no, line in enumerate(f, start=1):
                    if not line.strip():
                        continue
                    tokens: list[TokenRecord] = []
                    for word in line.split():
                        form, separator, lemma = word.rpartition(self.config.separator)
                        if not separator or not form:
                            raise DataError(f"{path}:{line_no}: {word!r} is not written as form"
                                            f"{self.config.separator}lemma")
                        tokens.append(TokenRecord(form=form, lemma=lemma if lemma != "_" else None))
                    yield SentenceRecord(tokens=tokens, sent_id=f"{path.stem}-{line_no}",
                                         text=" ".join(t.form for t in tokens), subset=path.stem)

    def fingerprint(self) -> dict[str, Any]:
        return self.resolver.fingerprint()   # file hashes, plus repository and commit for Hub data
```

Register it under a name and check what it reads:

```python
import seflag
from seflag import ComponentKind, Language

seflag.register(ComponentKind.DATASETS, "slash_tagged", SlashTaggedDataset)

dataset = seflag.load_dataset({"source": "slash_tagged", "path": "caesar.txt"}, language=Language.LATIN)
docs = dataset.docs()
print([(t.text, t.lemma_) for t in docs[0]])   # [('Gallia', 'Gallia'), ('est', 'sum'), ...]
```

From now on, configurations in this Python session can use `source: slash_tagged`, with the location options of
`FileSource` and the adapter's own options:

```yaml
task: lemmatization
language: la
dataset:
  source: slash_tagged
  path: caesar.txt
model:
  backend: spacy
  name: la_core_web_lg
```

### Making the adapter available everywhere

{func}`seflag.register` only lasts for the current Python session. To use the adapter from the command line
(`seflag run`), in other projects, or in models that run in a separate environment, put it into a Python package and
declare it as an entry point in the package's `pyproject.toml`. SEFLAG then finds it without any registration:

```toml
[project.entry-points."seflag.datasets"]
slash_tagged = "my_package.datasets:SlashTaggedDataset"
```

After `pip install` of your package, the adapter is listed together with its options:

```bash
seflag list -v
```

### Testing the adapter

Test the adapter on a few lines of data in a temporary directory, without a model:

* `list(dataset.records())` has the expected sentences, words and annotations, including `None` where the data has
  no annotation;
* `dataset.docs()` succeeds; it runs the same checks as an evaluation (valid UPOS tags, heads inside the sentence,
  entities that do not overlap);
* malformed input raises `DataError` with file and line;
* `fingerprint()` changes when the data changes.

A full evaluation with a trivial model shows that everything fits together; the model example in the "Extending
SEFLAG" section of the {doc}`../overview` is one.

### Word lists for embedding tasks

The word embedding tasks evaluate words, not sentences. Their datasets subclass
{class}`seflag.data.lexical.LexicalDataset` instead and return a list of {class}`~seflag.data.lexical.WordPair` or
{class}`~seflag.data.lexical.ChoiceItem` objects from `items()`. `LexicalDataset` already sets up a `FileResolver` and
the `fingerprint()`, so its `Config` must subclass `FileSource`.

### Contributing an adapter to SEFLAG

Adapters for formats that many datasets use can become part of SEFLAG itself. Besides the steps above:

1. put the adapter into `src/seflag/data/`;
2. add it to `BUILTINS["datasets"]` in `src/seflag/registry.py` and to `DatasetSource` in `src/seflag/enums.py`;
3. add tests to `src/seflag/tests/test_data.py` and an example configuration to `src/seflag/examples/`;
4. add its `Config` to the {doc}`../reference/configuration`.
