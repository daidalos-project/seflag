"""Builds the overview of benchmark results from the evaluation matrices in src/seflag/benchmarks.

Run all benchmarks, then collect their results::

    for f in src/seflag/benchmarks/*.yaml; do seflag run --output benchmark_results "$f"; done
    python docs/results/update.py benchmark_results

This reads the newest result of each benchmark matrix in that directory, writes the compact summary
docs/results/results.json, and generates docs/results/index.md and the results section of the repository README.md
from it. Without a directory, only the two pages are generated again from results.json, e.g. after changing this
script.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[1]
SUMMARY = HERE / "results.json"
PAGE = HERE / "index.md"
README = REPOSITORY / "README.md"
START, END = "<!-- results:start -->", "<!-- results:end -->"
DOCS = "https://seflag.readthedocs.io/en/latest/results/"

# benchmark (file in src/seflag/benchmarks), its task, and the scores kept from each result: (key, column title)
BENCHMARKS: dict[str, tuple[str, list[tuple[str, str]]]] = {
    "lemmatization": ("Lemmatization", [("accuracy", "Accuracy")]),
    "pos_tagging": ("UPOS tagging", [("accuracy", "Accuracy")]),
    "morphology": ("Morphological features", [("accuracy", "UFeats"), ("upos_feats_accuracy", "UPOS+UFeats"),
                                              ("pair_f1", "Feature F1"), ("macro_f1", "Macro F1")]),
    "morphology_own_features": ("Morphological features the model knows", [
        ("accuracy", "UFeats (own)"), ("pair_f1", "Feature F1"), ("macro_f1", "Macro F1")]),
    "dependency_parsing": ("Dependency parsing", [("uas", "UAS"), ("las", "LAS"), ("clas", "CLAS"), ("mlas", "MLAS"),
                                                  ("blex", "BLEX")]),
    "ner": ("Named entity recognition", [("precision", "Precision"), ("recall", "Recall"), ("f1", "F1"),
                                         ("unlabeled.f1", "Unlabelled F1"), ("macro_f1", "Macro F1")]),
    "word_similarity": ("Word similarity", [("spearman", "Spearman"), ("pearson", "Pearson"),
                                            ("coverage", "Coverage")]),
    "word_retrieval": ("Neighbour retrieval", [("hits_at_1", "Hits@1"), ("hits_at_10", "Hits@10"),
                                               ("mrr_at_10", "MRR@10"), ("coverage", "Coverage")]),
    "synonym_selection": ("Synonym selection", [("accuracy", "Accuracy"), ("chance_accuracy", "Chance"),
                                                ("coverage", "Coverage")]),
}
# explanations shown above the tables of a benchmark
NOTES = {
    "lemmatization": "Lemmas are compared without case, and Latin lemmas also without the u/v and j/i distinction, for "
                     "all models. greCy's proiel and perseus models contain the same lemmatizer (and its sm and trf "
                     "models the same one), so their scores are equal.",
    "morphology": "A token counts as correct only if all its universal features (UFeats) are right, including those a "
                  "model does not predict at all. This makes the scores comparable between models.",
    "morphology_own_features": "The same, but each model is scored only on the universal features in its label "
                               "inventory (listed below), as model cards usually report it. A model that knows fewer "
                               "features has an easier task, so compare these scores with care. LatinCy, for "
                               "instance, predicts no PronType, Degree, Polarity, Poss, Reflex or NumType.",
}
# scores to read with care, by benchmark, beginning of the model label and part of the dataset (None: all of it);
# marked with † and explained
CAVEAT = ("probably trained on texts of this test set: the scores are far above those on the model's own test set "
          "(F1 75–94 per class), while UGARIT Flair, evaluated on this test set by its authors, scores as reported")
CAVEATS: dict[tuple[str, str, str | None], str] = {
    ("ner", "UGARIT BERT", None): CAVEAT, ("ner", "UGARIT XLM-R", None): CAVEAT,
    ("lemmatization", "odyCy", "grc_proiel"): (
        "the lookup table of its frequency_lemmatizer was built with the UD PROIEL test data: it gives the gold lemma "
        "for 86% of the test forms that do not occur in the training and development data of PROIEL, but only for 12% "
        "of those of Perseus, whose test data was held out; its score on grc_proiel (and so its overall score) is too "
        "high"),
    ("synonym_selection", "fastText skip-gram 100 (Opera Maiora", None): (
        "its vocabulary (6,724 lemmas of Thomas Aquinas' works) covers only 31 of the 2,759 items, so the accuracy "
        "rests on very few of them"),
}
# the score of the per-part tables (treebanks, files)
HEADLINE = {"lemmatization": "accuracy", "pos_tagging": "accuracy", "morphology": "accuracy",
            "morphology_own_features": "accuracy", "dependency_parsing": "las", "ner": "f1",
            "word_similarity": "spearman", "word_retrieval": "hits_at_10",
            "synonym_selection": "accuracy"}
# scores shown as percentages; the others (correlations, reciprocal ranks) as they are
PERCENT = {"accuracy", "upos_feats_accuracy", "pair_f1", "macro_f1", "uas", "las", "clas", "mlas", "blex",
           "precision", "recall", "f1", "unlabeled.f1", "coverage", "hits_at_1", "hits_at_10", "chance_accuracy"}

# README: one table per group, columns (title, benchmark, dataset label, score)
UD_LA, UD_GRC = "UD Latin", "UD Ancient Greek"
README_TABLES: list[tuple[str, list[tuple[str, str, str, str]]]] = [
    ("Latin", [("Lemmas", "lemmatization", UD_LA, "accuracy"), ("UPOS", "pos_tagging", UD_LA, "accuracy"),
               ("UFeats", "morphology", UD_LA, "accuracy"),
               ("UFeats (own)", "morphology_own_features", UD_LA, "accuracy"),
               ("LAS", "dependency_parsing", UD_LA, "las"),
               ("NER F1", "ner", "Herodotos (Latin)", "f1")]),
    ("Ancient Greek", [("Lemmas", "lemmatization", UD_GRC, "accuracy"), ("UPOS", "pos_tagging", UD_GRC, "accuracy"),
                       ("UFeats", "morphology", UD_GRC, "accuracy"),
                       ("UFeats (own)", "morphology_own_features", UD_GRC, "accuracy"),
                       ("LAS", "dependency_parsing", UD_GRC, "las"),
                       ("NER F1", "ner", "Yousef et al. (Ancient Greek)", "f1")]),
    ("Ancient Greek word embeddings", [
        ("Similarity (Spearman)", "word_similarity", "AGREE (Ancient Greek)", "spearman"),
        ("Retrieval Hits@10", "word_retrieval", "AGREE (Ancient Greek)", "hits_at_10"),
        ("Retrieval MRR@10", "word_retrieval", "AGREE (Ancient Greek)", "mrr_at_10")]),
    ("Latin word embeddings", [
        ("Synonym selection", "synonym_selection", "LASLA synonyms (Latin)", "accuracy"),
        ("Coverage", "synonym_selection", "LASLA synonyms (Latin)", "coverage")]),
]

# Only these fields of a result's provenance go into the summary: never local paths or machine details
MODEL_FIELDS = ("name", "version", "revision", "resolved_revision", "file", "checksum", "format", "dimensions",
                "vocabulary_size", "case_insensitive", "subwords", "spacy_version", "lamonpy", "requirement",
                "environment_python", "source", "source_checksum", "tag_type", "flair_version", "transformers_version",
                "gensim_version", "language")
DATASET_FIELDS = ("repo", "repo_type", "revision", "resolved_revision", "split", "format", "url", "checksum",
                  "fingerprint")

HF = "https://huggingface.co"
# commits of the git tags under which models are released (git ls-remote --tags <repository>), for permanent links
TAG_COMMITS: dict[str, dict[str, str]] = {
    "https://github.com/jmyerston/greCy": {"v3.7.5": "37e9da7ab148ff6e2ff3f8e33d7ee65472010ba8"},
    "https://github.com/perseids-tools/morpheus-perseids": {"v1.0.3": "40e1fb16161c414082c8d892051690bc5a0b3ce3"},
}


# --- privacy -------------------------------------------------------------------------------------------------------

# a local file path in generated text: absolute POSIX or Windows paths, home directories, file URLs
LOCAL_PATH = re.compile(r"(?:^|[\s\"'(=,\[|])(?:~[/\\]|/(?:home|Users|root|tmp|var|mnt|media|opt|srv|etc|usr|private|"
                        r"run|proc|data|scratch|nfs|gpfs)(?:[/\\]|\b)|[A-Za-z]:[\\/])|file:/")


def check_public(text: str, what: str) -> None:
    """Stops before writing anything that contains a local file path or the home directory."""
    home = str(Path.home())
    match = LOCAL_PATH.search(text)
    if match or (len(home) > 1 and home in text):
        position = match.start() if match else text.index(home)
        raise SystemExit(f"Refusing to write {what}: it contains a local path near {text[position:position + 60]!r}")


# --- permanent links -----------------------------------------------------------------------------------------------

def tagged(repository: str, tag: str) -> str:
    commit = TAG_COMMITS.get(repository, {}).get(tag)
    if commit is None:
        raise SystemExit(f"Add the commit of tag {tag} of {repository} to TAG_COMMITS "
                         f"(git ls-remote --tags {repository})")
    return f"{repository}/tree/{commit}"


def source_page(url: str) -> str | None:
    """A permanent page for a download: the model card at a fixed commit, a tagged commit, a versioned record."""
    if m := re.fullmatch(rf"{HF}/([^/]+/[^/]+)/resolve/([0-9a-f]{{40}})/.+", url):
        return f"{HF}/{m[1]}/blob/{m[2]}/README.md"
    if m := re.fullmatch(r"(https://github\.com/[^/]+/[^/]+)/(?:releases/download|archive/refs/tags)/"
                         r"([^/]+?)(?:/.+|\.tar\.gz|\.zip)", url):
        return tagged(m[1], m[2])
    if m := re.fullmatch(r"https://zenodo\.org/api/records/(\d+)/files/.+", url):
        return f"https://zenodo.org/records/{m[1]}"
    return None


def model_source(model: dict[str, Any], info: dict[str, Any]) -> str:
    """Where the model was installed or downloaded from (for spaCy models the wheel of SEFLAG's install hint)."""
    backend = model.get("backend")
    if backend == "spacy":
        wheels = [r for r in (model.get("launcher") or {}).get("requirements", []) if r.endswith(".whl")]
        if not wheels:
            from seflag.backends.spacy import KNOWN_MODELS
            wheels = [KNOWN_MODELS[model["name"]].split()[-1]]
        return wheels[0]
    if backend in ("transformers", "flair"):
        return f"{HF}/{info['name']}/tree/{info.get('resolved_revision') or info['revision']}"
    if backend == "lamon":
        return f"https://pypi.org/project/lamonpy/{info['lamonpy']}/"
    if backend == "morpheus":
        return str(info["source"])
    if backend == "gensim":
        return str(model["url"])
    raise SystemExit(f"No source known for models of backend {backend!r}")


def model_page(source: str, info: dict[str, Any]) -> str:
    if source.startswith(f"{HF}/") and "/tree/" in source:
        return source.replace("/tree/", "/blob/", 1) + "/README.md"
    return source_page(source) or source


def dataset_page(dataset: dict[str, Any], info: dict[str, Any]) -> str:
    repo = info.get("repo") or dataset.get("repo")
    if repo:   # a repository on the Hugging Face Hub, whatever the file format
        revision = info.get("resolved_revision") or info.get("revision") or dataset["revision"]
        kind = "" if (info.get("repo_type") or dataset.get("repo_type")) == "model" else "datasets/"
        return f"{HF}/{kind}{repo}/tree/{revision}"
    url = str(info.get("url") or dataset["url"])
    return source_page(url) or url


# --- collecting results -------------------------------------------------------------------------------------------

def lookup(values: dict[str, Any], key: str) -> Any:
    for part in key.split("."):
        if not isinstance(values, dict):
            return None
        values = values.get(part)
    return values if isinstance(values, (int, float)) and not isinstance(values, bool) else None


def model_version(info: dict[str, Any]) -> str | None:
    """A short description of the model version, from the model section of a result's provenance."""
    if info.get("version"):
        return str(info["version"])
    for key in ("lamonpy", "lamonpy_version"):
        if info.get(key):
            return f"lamonpy {info[key]}"
    revision = info.get("resolved_revision") or info.get("revision")
    if revision:
        return f"revision {str(revision)[:7]}"
    if info.get("checksum"):
        algorithm, _, digest = str(info["checksum"]).partition(":")
        return f"{algorithm} {digest[:12]}…"
    return info.get("file")


def collect(directory: Path) -> dict[str, Any]:
    newest: dict[str, Path] = {}
    for matrix in sorted(directory.glob("benchmark-*/matrix.json")):
        name = json.loads(matrix.read_text(encoding="utf-8"))["name"].removeprefix("benchmark-").replace("-", "_")
        if name in BENCHMARKS and (name not in newest or matrix.parent.name > newest[name].parent.name):
            newest[name] = matrix
    missing = [b for b in BENCHMARKS if b not in newest]
    if missing:
        sys.exit(f"No results in {directory} for the benchmarks {missing}")
    benchmarks: dict[str, Any] = {}
    for name, path in newest.items():
        matrix = json.loads(path.read_text(encoding="utf-8"))
        cells = []
        for cell in matrix["cells"]:
            entry: dict[str, Any] = {"dataset": cell["dataset"], "model": cell["model"], "status": cell["status"]}
            if cell["status"] != "ok":
                entry["reason"] = cell.get("reason")
                cells.append(entry)
                continue
            result = json.loads((path.parent / "cells" / cell["result_file"]).read_text(encoding="utf-8"))
            keys = [key for key, _ in BENCHMARKS[name][1]]
            provenance, config = result["provenance"], result["config"]
            options = config.get("options", {})
            model_info = {k: provenance["model"][k] for k in MODEL_FIELDS if provenance["model"].get(k) is not None}
            if config["model"].get("checksum"):
                model_info["checksum"] = config["model"]["checksum"]
            dataset_info = {k: provenance["dataset"][k] for k in DATASET_FIELDS
                            if provenance["dataset"].get(k) is not None}
            source = model_source(config["model"], model_info)
            entry.update({
                "language": result["language"],
                "metrics": {key: lookup(result["metrics"], key) for key in keys},
                "by_subset": {subset: lookup(values, HEADLINE[name])
                              for subset, values in sorted((result.get("by_subset") or {}).items())},
                "model_version": model_version(model_info),
                "model_source": source,
                "model_page": model_page(source, model_info),
                "dataset_page": dataset_page(config["dataset"], dataset_info),
                "model_info": model_info,
                "dataset_info": dataset_info,
                "settings": {key: options.get(key) for key in ("input_normalization", "label_normalization")
                             if options.get(key)},
                "seflag_version": provenance["seflag_version"],
                **({"evaluated_features": features}
                   if (features := (result.get("details") or {}).get("evaluated_features")) else {}),
                "timestamp": provenance["timestamp"],
            })
            cells.append(entry)
        benchmarks[name] = {"timestamp": matrix["timestamp"], "seflag_version": matrix["seflag_version"],
                            "cells": cells}
    # the day of the newest evaluation, not of this script's run, so that collecting again changes nothing
    newest_run = max(b["timestamp"] for b in benchmarks.values())
    return {"date": newest_run[:10], "benchmarks": benchmarks}


# --- formatting ---------------------------------------------------------------------------------------------------

def fmt(value: float | None, key: str) -> str:
    if value is None:
        return "–"
    return f"{100 * value:.2f}" if key in PERCENT else f"{value:.4f}"


def table(header: list[str], rows: list[list[str]], numeric_from: int = 1) -> str:
    align = [":--"] * numeric_from + ["--:"] * (len(header) - numeric_from)
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    return "\n".join(lines + ["| " + " | ".join(row) + " |" for row in rows])


def bold_best(rows: list[list[str]], columns: range) -> None:
    """Marks the best score of each column (ties included), unless all are equal; scores with a caveat (†) or
    without a number are left out."""
    for c in columns:
        scored = [r for r in rows if r[c] not in ("–", "", "failed") and not r[c].endswith("†")]
        values = [float(r[c]) for r in scored]
        if len(set(values)) > 1:
            best = max(values)
            for r in scored:
                if float(r[c]) == best:
                    r[c] = f"**{r[c]}**"


def link(label: str, url: str | None) -> str:
    return f"[{label}]({url})" if url else label


def first(summary: dict[str, Any], field: str, **match: str) -> str | None:
    """A field of the first successful cell with the given model or dataset (the same in all benchmarks)."""
    for benchmark in summary["benchmarks"].values():
        for c in benchmark["cells"]:
            if c["status"] == "ok" and all(c[k] == v for k, v in match.items()):
                return c.get(field)
    return None


def model_link(summary: dict[str, Any], model: str) -> str:
    return link(model, first(summary, "model_page", model=model))


def dataset_link(summary: dict[str, Any], dataset: str, label: str | None = None) -> str:
    return link(label or dataset, first(summary, "dataset_page", dataset=dataset))


def model_order(summary: dict[str, Any]) -> list[str]:
    order: list[str] = []
    for benchmark in summary["benchmarks"].values():
        for cell in benchmark["cells"]:
            if cell["model"] not in order:
                order.append(cell["model"])
    return order


def cell(summary: dict[str, Any], benchmark: str, dataset: str, model: str) -> dict[str, Any] | None:
    for c in summary["benchmarks"].get(benchmark, {}).get("cells", []):
        if c["dataset"] == dataset and c["model"] == model:
            return c
    return None


def score(c: dict[str, Any] | None, key: str) -> str:
    if c is None or c["status"] != "ok":
        return "–" if c is None or c["status"] == "not_applicable" else "failed"
    return fmt(c["metrics"].get(key), key)


def caveat(benchmark: str, model: str, part: str | None = None) -> str | None:
    """The caveat for a model's score on a benchmark, or (with part) on one part of the dataset."""
    return next((note for (b, prefix, subset), note in CAVEATS.items()
                 if b == benchmark and model.startswith(prefix) and (subset is None or part in (None, subset))), None)


def mark(rows: list[list[str]], models: list[str], benchmarks: list[str],
         parts: list[str | None] | None = None) -> list[str]:
    """Marks the scores of models with a caveat (before bold_best, which leaves them out); returns the notes."""
    marked: dict[str, list[str]] = {}
    for row, model in zip(rows, models, strict=True):
        for column, benchmark in enumerate(benchmarks, start=1):
            note = caveat(benchmark, model, parts[column - 1] if parts else None)
            if note and row[column] not in ("–", "failed"):
                row[column] += " †"
                if model not in marked.setdefault(note, []):
                    marked[note].append(model)
    return [f"† {' and '.join(models)}: {note}." for note, models in marked.items()]


def readme_section(summary: dict[str, Any]) -> str:
    parts = [START, "",
             f"Scores of all models SEFLAG supports on all benchmarks that fit them, computed with SEFLAG "
             f"{newest_version(summary)} on {summary['date']}. Each model is evaluated under the conditions that suit "
             "it best (e.g. the input encoding it expects). The best score per column is bold; percentages except "
             "for correlations and MRR. The [detailed results]"
             f"({DOCS}) list further metrics, the scores per treebank, the model versions and settings, and how "
             "to reproduce them.", ""]
    for title, columns in README_TABLES:
        rows, models = [], []
        for model in model_order(summary):
            values = [score(cell(summary, b, d, model), k) for _, b, d, k in columns]
            if any(v not in ("–",) for v in values):
                rows.append([model_link(summary, model), *values])
                models.append(model)
        notes = mark(rows, models, [b for _, b, _, _ in columns])
        bold_best(rows, range(1, len(columns) + 1))
        parts += [f"### {title}", "", table(["Model", *[c[0] for c in columns]], rows), ""]
        parts += [note for n in notes for note in (n, "")]
    parts += [f"Lemmas, UPOS, UFeats and LAS: test sets of all Universal Dependencies 2.15 treebanks of the language "
              f"({dataset_link(summary, UD_LA, 'Latin')}, {dataset_link(summary, UD_GRC, 'Ancient Greek')}; gold "
              "tokens and sentences; CoNLL 2018 metrics). UFeats counts all universal features; UFeats (own) only "
              "those the model predicts, as on model cards, so it is not comparable between models. NER: "
              f"entity-level F1 (exact match) on {dataset_link(summary, 'Herodotos (Latin)', 'Herodotos')} and on the "
              f"test data of {dataset_link(summary, 'Yousef et al. (Ancient Greek)', 'Yousef et al.')}. Word "
              f"embeddings: {dataset_link(summary, 'AGREE (Ancient Greek)', 'AGREE')} and the "
              f"{dataset_link(summary, 'LASLA synonyms (Latin)', 'LASLA synonym selection benchmark')}. All links "
              "point to the exact versions of the models and data that were evaluated.", "", END]
    return "\n".join(parts)


def newest_version(summary: dict[str, Any]) -> str:
    return max((b["seflag_version"] for b in summary["benchmarks"].values()), default="?")


def page(summary: dict[str, Any]) -> str:
    out = ["# Benchmark results", "",
           f"Scores of all models SEFLAG supports on all benchmarks that fit them, computed with SEFLAG "
           f"{newest_version(summary)} on {summary['date']}. This page is generated from `docs/results/results.json` "
           "by `docs/results/update.py`; the evaluations are defined in `src/seflag/benchmarks`.", "",
           "Each model is evaluated under the conditions that suit it best, e.g. with the encoding of elision marks "
           "it expects. Normalizations of the gold data apply to all models alike. The settings are listed "
           "for each benchmark. Percentages, except for correlations and mean reciprocal ranks; – means that a model "
           "does not fit the benchmark (other language or annotation).", "",
           "```{contents}", ":local:", ":depth: 1", "```", ""]
    for name, (title, metrics) in BENCHMARKS.items():
        benchmark = summary["benchmarks"][name]
        out += [f"## {title}", "",
                f"Benchmark `{name}.yaml`, run on {benchmark['timestamp'][:10]} with SEFLAG "
                f"{benchmark['seflag_version']}.", ""]
        if name in NOTES:
            out += [NOTES[name], ""]
        datasets = list(dict.fromkeys(c["dataset"] for c in benchmark["cells"]))
        for dataset in datasets:
            cells = [c for c in benchmark["cells"] if c["dataset"] == dataset and c["status"] != "not_applicable"]
            out += [f"### {dataset_link(summary, dataset)}", ""]
            rows = [[model_link(summary, c["model"]), *(score(c, key) for key, _ in metrics)] for c in cells]
            notes = mark(rows, [c["model"] for c in cells], [name] * len(metrics))
            bold_best(rows, range(1, len(metrics) + 1))
            out += [table(["Model", *(t for _, t in metrics)], rows), ""]
            out += [note for n in notes for note in (n, "")]
            subsets = list(dict.fromkeys(s for c in cells if c["status"] == "ok" for s in c.get("by_subset", {})))
            if len(subsets) > 1:
                key = HEADLINE[name]
                ok = [c for c in cells if c["status"] == "ok"]
                rows = [[model_link(summary, c["model"]), *(fmt(c.get("by_subset", {}).get(s), key) for s in subsets)]
                        for c in ok]
                notes = mark(rows, [c["model"] for c in ok], [name] * len(subsets), subsets)
                bold_best(rows, range(1, len(subsets) + 1))
                out += [f"{dict(metrics)[key]} per part:", "", table(["Model", *subsets], rows), ""]
                out += [note for n in notes for note in (n, "")]
        out += ["Models and settings (the model links point to the evaluated version; Source is what was installed "
                "or downloaded):", ""]
        rows, seen = [], set()
        for c in benchmark["cells"]:
            if c["status"] != "ok" or c["model"] in seen:
                continue
            seen.add(c["model"])
            settings = "; ".join(f"{k}: {', '.join(v)}" for k, v in c["settings"].items()) or "–"
            source = c["model_source"]
            rows.append([model_link(summary, c["model"]),
                         c["model_info"].get("name") or c["model_info"].get("file") or "–",
                         c.get("model_version") or "–", link(source.rstrip("/").rsplit("/", 1)[-1], source), settings])
        out += [table(["Model", "Name", "Version", "Source", "Normalization"], rows, numeric_from=5), ""]
        out += feature_matrix(summary, benchmark)
        failed = [c for c in benchmark["cells"] if c["status"] == "failed"]
        if failed:
            out += ["Failed: " + "; ".join(f"{c['model']} on {c['dataset']} ({c.get('reason')})" for c in failed), ""]
    out += ["## Reproducing the results", "",
            "The benchmarks are installed with SEFLAG. Each runs all its models; models with conflicting "
            "dependencies (the transformer pipelines of LatinCy, greCy and odyCy) run in separate environments that "
            "[uv](https://docs.astral.sh/uv/) creates on first use:", "",
            "```bash",
            "BENCHMARKS=\"$(python -c \"import importlib.resources as r; print(r.files('seflag') / 'benchmarks')\")\"",
            "for f in \"$BENCHMARKS\"/*.yaml; do seflag run --output benchmark_results \"$f\"; done",
            "```", "",
            "The model versions are those of SEFLAG's install hints (`seflag run` prints the command for a missing "
            "model). In a checkout of the repository, `python docs/results/update.py benchmark_results` then "
            "updates this page and the README.", ""]
    return "\n".join(out)


def feature_matrix(summary: dict[str, Any], benchmark: dict[str, Any]) -> list[str]:
    """Which morphological features each model was evaluated on, one column per feature."""
    features = {c["model"]: set(c["evaluated_features"]) for c in benchmark["cells"] if c.get("evaluated_features")}
    if not features:
        return []
    names = sorted(set().union(*features.values()))
    rows = [[model_link(summary, m), *("✅" if f in known else "⬜" for f in names)] for m, known in features.items()]
    align = [":--"] + [":-:"] * len(names)
    lines = ["| " + " | ".join(["Model", *names]) + " |", "|" + "|".join(align) + "|"]
    return ["Features evaluated (✅ in the model's label inventory and scored, ⬜ not predicted by the model):", "",
            "\n".join(lines + ["| " + " | ".join(r) + " |" for r in rows]), ""]


def main() -> None:
    if len(sys.argv) > 1:
        summary = collect(Path(sys.argv[1]))
        text = json.dumps(summary, indent=1, ensure_ascii=False) + "\n"
        check_public(text, str(SUMMARY.relative_to(REPOSITORY)))
        SUMMARY.write_text(text, encoding="utf-8")
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    check_public(json.dumps(summary, ensure_ascii=False), str(SUMMARY.relative_to(REPOSITORY)))
    content = page(summary)
    check_public(content, str(PAGE.relative_to(REPOSITORY)))
    PAGE.write_text(content, encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    section = readme_section(summary)
    check_public(section, "the results section of README.md")
    if START in readme:
        readme = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: section, readme, flags=re.S)
    else:
        sys.exit(f"README.md has no {START} ... {END} section")
    README.write_text(readme, encoding="utf-8")
    print(f"Wrote {SUMMARY.relative_to(REPOSITORY)}, {PAGE.relative_to(REPOSITORY)} and the results in README.md")


if __name__ == "__main__":
    main()
