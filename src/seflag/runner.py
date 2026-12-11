"""Turns an :class:`EvaluationConfig` into an executed evaluation."""

from __future__ import annotations

import json
import logging
import re
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from spacy.tokens import Doc
from spacy.vocab import Vocab

from seflag import provenance
from seflag.applicability import check_kinds, check_predicted_layers, dataset_error
from seflag.components import build_backend, build_dataset, build_task
from seflag.config import EvaluationConfig
from seflag.backends.base import check_predictions
from seflag.errors import DataError, MissingAnnotationError
from seflag.tasks.base import LexicalTask
from seflag.normalization import get_pipeline

logger = logging.getLogger("seflag")


# version of the result file layout; increased when fields change incompatibly
RESULT_FORMAT_VERSION: int = 1


@dataclass
class EvaluationResult:
    name: str
    task: str
    language: str
    metrics: dict[str, Any]
    by_subset: dict[str, dict[str, Any]]
    details: dict[str, Any]
    config: dict[str, Any]
    provenance: dict[str, Any]
    timings: dict[str, float] = field(default_factory=dict)
    path: Path | None = None  # where the result was saved, if at all

    def to_dict(self, local_paths: set[str] | None = None) -> dict[str, Any]:
        """The result as written to its file: without local paths (see :func:`seflag.provenance.public`); the paths
        left out are added to ``local_paths``."""
        data: dict[str, Any] = {"format_version": RESULT_FORMAT_VERSION, **asdict(self)}
        data.pop("path")
        return provenance.public(data, local_paths)

    @classmethod
    def load(cls, path: str | Path) -> EvaluationResult:
        """Reads a result file written by :meth:`save` (or by ``seflag run``)."""
        path = Path(path)
        try:
            data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise DataError(f"Cannot read result file {path}: {e}") from e
        if not isinstance(data, dict) or not {"metrics", "config", "provenance"} <= data.keys():
            raise DataError(f"{path} is not a SEFLAG result file.")
        version: int = data.get("format_version", 1)  # files from before format versions match version 1
        if version > RESULT_FORMAT_VERSION:
            raise DataError(f"{path} uses result format {version}; this seflag version reads up to "
                            f"{RESULT_FORMAT_VERSION}. Please upgrade seflag.")
        fields: dict[str, Any] = {name: data[name] for name in ("name", "task", "language", "metrics", "by_subset",
                                                                  "details", "config", "provenance") if name in data}
        return cls(**{"by_subset": {}, "details": {}, **fields}, timings=data.get("timings", {}), path=path)

    def save(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        local_paths: set[str] = set()
        data: dict[str, Any] = self.to_dict(local_paths)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        provenance.log_local_paths(local_paths, path)
        self.path = path
        return path

    def summary(self) -> str:
        """A short human-readable overview of the headline metrics."""
        lines: list[str] = [f"{self.name}  ({self.task}, {self.language})"]
        for key, value in self.metrics.items():
            if (isinstance(value, (int, float)) and not isinstance(value, bool)) or value is None:
                lines.append(f"  {key:<20} {value:.4f}" if isinstance(value, float) else f"  {key:<20} {value}")
        if self.by_subset:
            lines.append("  by subset:")
            for subset, values in self.by_subset.items():
                scores = "  ".join(f"{k}={v:.4f}" for k, v in values.items() if isinstance(v, float))
                lines.append(f"    {subset:<30} {scores}  n={values.get('scored')}")
        return "\n".join(lines)


def _run_tokens(config: EvaluationConfig, task, dataset, backend, timings: dict[str, float]):
    start: float = time.perf_counter()
    try:
        gold: list[Doc] = dataset.load_docs(Vocab(), task.required_layers, config.options.max_sentences)
    except MissingAnnotationError as e:
        raise dataset_error(config.task.type, e.missing, e.present, config.options) from e
    if not gold:
        raise DataError("The dataset contains no sentences.")
    timings["load_data_s"] = time.perf_counter() - start
    logger.info("Loaded %d sentences (%d tokens)", len(gold), sum(len(d) for d in gold))

    normalize = get_pipeline(config.options.input_normalization)
    inputs: list[list[str]] = [[normalize(t.text) for t in doc] for doc in gold]
    start = time.perf_counter()
    predicted: list[Doc] = backend.predict(inputs)
    check_predictions(inputs, predicted, config.model.backend)
    check_predicted_layers(config.task.type, task, predicted, config.model.backend)
    timings["predict_s"] = time.perf_counter() - start
    logger.info("Annotated with %s backend in %.1fs", config.model.backend, timings["predict_s"])

    task.bind_backend(backend)  # after prediction, so launched backends can report their label inventories
    return task.evaluate(gold, predicted)


def _run_lexical(config: EvaluationConfig, task, dataset, backend, timings: dict[str, float]):
    start: float = time.perf_counter()
    items: list = dataset.items()[:config.options.max_sentences]
    if not items:
        raise DataError("The dataset contains no items.")
    _ = backend.metadata()  # loads the model, so that loading and evaluation time are reported separately
    timings["load_data_s"] = time.perf_counter() - start
    logger.info("Loaded %d items and the embedding model", len(items))
    start = time.perf_counter()
    result = task.evaluate_lexical(items, backend)
    timings["evaluate_s"] = time.perf_counter() - start
    return result


def run(config: EvaluationConfig) -> EvaluationResult:
    """Runs one evaluation: load gold data, annotate it with the model, compare, record provenance."""
    timings: dict[str, float] = {}
    check_kinds(config)
    task = build_task(config)
    dataset = build_dataset(config)
    backend = build_backend(config)

    if isinstance(task, LexicalTask):
        task_result = _run_lexical(config, task, dataset, backend, timings)
    else:
        task_result = _run_tokens(config, task, dataset, backend, timings)
    result = EvaluationResult(
        name=config.display_name,
        task=config.task.type,
        language=config.language,
        metrics=task_result.metrics,
        by_subset=task_result.by_subset,
        details=task_result.details,
        config=config.model_dump(mode="json"),
        provenance=provenance.collect(dataset.fingerprint(), backend.metadata(),
                                      extra_packages=[str(config.model.params["name"])]
                                      if "name" in config.model.params else []),
        timings=timings,
    )
    if config.output.dir is not None:
        stamp: str = result.provenance["timestamp"].replace(":", "").replace("+0000", "Z")
        stem: str = re.sub(r"[^\w.-]+", "_", f"{result.name}_{stamp}")
        # relative to the working directory, not to the configuration file (which may be installed read-only)
        directory: Path = config.output.dir.expanduser().resolve()
        target: Path = directory / f"{stem}.json"
        counter: int = 2
        while target.exists():  # another run of the same evaluation within the same second
            target = directory / f"{stem}_{counter}.json"
            counter += 1
        result.save(target)
        logger.info("Results written to %s", result.path)
    return result
