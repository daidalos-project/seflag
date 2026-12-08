"""Checks that a task can be evaluated with the configured dataset and model.

A mismatch ends the evaluation with an explanation instead of a meaningless score of 0:

* the kinds do not fit, e.g. a word embedding task with a treebank (:func:`check_kinds`, before anything is loaded);
* the gold data has no annotation at all for a layer the task needs, e.g. NER on a treebank without named entities
  (:func:`dataset_error`, before the model runs; evaluation matrices check all cells before running any);
* the model predicts none of a layer the task compares, e.g. a spaCy pipeline without parser for dependency parsing
  (:func:`check_predicted_layers`, right after the prediction).
"""

from __future__ import annotations

from typing import Any

from pydantic import ValidationError
from spacy.tokens import Doc

from seflag import registry
from seflag.config import EvaluationConfig, EvaluationOptions
from seflag.enums import ComponentKind, Layer
from seflag.errors import NotApplicableError, SeflagError

LAYER_NAMES: dict[Layer, str] = {
    Layer.LEMMA: "lemmas",
    Layer.UPOS: "UPOS tags",
    Layer.XPOS: "XPOS (treebank-specific) tags",
    Layer.MORPH: "morphological features",
    Layer.DEPENDENCIES: "dependency relations",
    Layer.ENTITIES: "named entity annotations",
}
# how spaCy tells whether a Doc carries an annotation layer at all (Doc.has_annotation). For entities this is the
# IOB layer: a model that recognized no entity still marks every token as outside ("O").
SPACY_ATTRIBUTES: dict[Layer, str] = {
    Layer.LEMMA: "LEMMA", Layer.UPOS: "POS", Layer.XPOS: "TAG", Layer.MORPH: "MORPH", Layer.DEPENDENCIES: "DEP",
    Layer.ENTITIES: "ENT_IOB",
}


def describe(layers: set[Layer]) -> str:
    names: list[str] = [LAYER_NAMES.get(layer, str(layer)) for layer in sorted(layers)]
    return ", ".join(names[:-1]) + f" and {names[-1]}" if len(names) > 1 else (names[0] if names else "nothing")


def check_kinds(config: EvaluationConfig) -> None:
    """Word embedding tasks need lexical datasets and embedding models; all other tasks need sentences and models
    that annotate them."""
    from seflag.backends.base import EmbeddingBackend
    from seflag.data.lexical import LexicalDataset
    from seflag.tasks.base import LexicalTask

    lexical: bool = issubclass(registry.get(ComponentKind.TASKS, config.task.type), LexicalTask)
    if issubclass(registry.get(ComponentKind.DATASETS, config.dataset.source), LexicalDataset) != lexical or \
            issubclass(registry.get(ComponentKind.BACKENDS, config.model.backend), EmbeddingBackend) != lexical:
        raise NotApplicableError(
            f"Task '{config.task.type}', dataset source '{config.dataset.source}' and backend "
            f"'{config.model.backend}' do not fit together: word embedding tasks (word_similarity, word_retrieval, "
            "synonym_selection) need a lexical dataset (word_pairs, word_choices) and an embedding backend "
            "(gensim); all other tasks need sentence datasets and annotation backends.")


def supported_tasks(present: set[Layer], options: EvaluationOptions | None = None) -> list[str]:
    """The registered sentence tasks whose default configuration needs only the given gold layers."""
    from seflag.tasks.base import LexicalTask

    names: list[str] = []
    for name in registry.available(ComponentKind.TASKS):
        try:
            component: Any = registry.get(ComponentKind.TASKS, name)
            if issubclass(component, LexicalTask):
                continue
            if component(component.Config(), options or EvaluationOptions()).required_layers <= present:
                names.append(name)
        except (SeflagError, ValidationError, ImportError, TypeError, AttributeError):
            continue  # e.g. a plugin task whose options have no defaults; it is only left out of the suggestion
    return sorted(names)


def dataset_error(task_name: str, missing: set[Layer], present: set[Layer],
                  options: EvaluationOptions | None = None) -> NotApplicableError:
    """The explanation for a dataset that lacks gold annotations the task needs."""
    message: str = (f"Task '{task_name}' needs gold {describe(missing)}, but the dataset has none. "
                    f"It is annotated with {describe(present)}.")
    fitting: list[str] = supported_tasks(present, options)
    if fitting:
        message += f" Tasks that fit this dataset (with their default options): {', '.join(fitting)}."
    return NotApplicableError(message)


def check_predicted_layers(task_name: str, task: Any, predicted: list[Doc], backend_name: str) -> None:
    """Stops the evaluation if the model predicted none of a layer the task compares, e.g. no lemmas at all."""
    missing: set[Layer] = {layer for layer in task.predicted_layers if layer in SPACY_ATTRIBUTES
                           and not any(doc.has_annotation(SPACY_ATTRIBUTES[layer]) for doc in predicted)}
    if missing:
        raise NotApplicableError(
            f"Backend '{backend_name}' predicted no {describe(missing)} for any of the {len(predicted)} sentences, "
            f"so task '{task_name}' would only measure that they are missing. Use a model that predicts them. If "
            "the model has a component for them, check that it is not excluded or disabled in the model section; if "
            "the task needs them only for some of its options (e.g. the MLAS and BLEX metrics of dependency "
            "parsing), change those options in the task section.")
