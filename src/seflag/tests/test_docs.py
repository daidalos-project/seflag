"""The code examples of the guides in docs/ (repository checkout only) must keep working."""

import re
import shlex
from pathlib import Path

import pytest
import yaml

from seflag import load_config, registry
from seflag.cli import build_parser
from seflag.config import EvaluationOptions

DOCS = Path(__file__).parents[3] / "docs"
GUIDES = DOCS / "guides"
pytestmark = pytest.mark.skipif(not GUIDES.is_dir(), reason="the documentation is not part of the package")


def blocks(page: str, language: str) -> list[str]:
    return re.findall(rf"```{language}\n(.*?)```", (GUIDES / page).read_text(encoding="utf-8"), re.S)


@pytest.fixture
def clean_registry(monkeypatch):
    monkeypatch.setattr(registry, "_REGISTERED", {kind: {} for kind in registry.BUILTINS})


def run_python_blocks(page: str, replacements: dict[str, str]) -> dict:
    """Runs the page's Python blocks one after the other in one namespace, like a reader would."""
    namespace: dict = {"__name__": f"docs_{page}"}
    for code in blocks(page, "python"):
        for old, new in replacements.items():
            code = code.replace(old, new)
        exec(compile(code, str(GUIDES / page), "exec"), namespace)
    return namespace


def check_configurations(page: str, conllu_dir: Path) -> None:
    for block in blocks(page, "yaml"):
        data = yaml.safe_load(block)
        defaults = {"language": "la", "task": "lemmatization", "dataset": {"source": "conllu", "path": "."},
                    "model": {"backend": "spacy", "name": "x"}}
        data = {**defaults, **data}  # snippets may show only some sections
        if data["dataset"].get("path") and "repo" not in data["dataset"]:
            data["dataset"]["path"] = str(conllu_dir)  # configurations do not need the data, but keep them runnable
        load_config(data)


def check_entry_points(page: str, kind: str) -> None:
    tomllib = pytest.importorskip("tomllib")
    (block,) = blocks(page, "toml")
    groups = tomllib.loads(block)["project"]["entry-points"]
    assert list(groups) == [f"seflag.{kind}"]
    assert all(re.fullmatch(r"[\w.]+:[\w.]+", target) for target in groups[f"seflag.{kind}"].values())


def check_commands(page: str) -> None:
    parser = build_parser()
    for block in blocks(page, "bash"):
        for line in block.splitlines():
            words = shlex.split(line, comments=True)
            if words and words[0] == "seflag":
                parser.parse_args(words[1:])  # exits on unknown commands or options


def test_dependency_metrics_page(conllu_dir):
    page = "../background/dependency-metrics.md"
    check_configurations(page, conllu_dir)
    (block,) = blocks(page, "yaml")
    task = yaml.safe_load(block)["task"]
    # the configuration the page shows is the one tested against spaCy's scorer in test_dependency_parsing.py
    assert task == {"type": "dependency_parsing", "scoring": "spacy"}


@pytest.mark.parametrize("page", ["adding-datasets.md", "adding-models.md", "adding-tasks.md"])
def test_python_blocks_compile(page):
    for code in blocks(page, "python"):
        compile(code, page, "exec")


def test_dataset_guide(clean_registry, conllu_dir, tmp_path, monkeypatch, capsys):
    page = "adding-datasets.md"
    (example,) = blocks(page, "text")
    monkeypatch.chdir(tmp_path)
    Path("caesar.txt").write_text(example, encoding="utf-8")

    namespace = run_python_blocks(page, {'"data/my_treebank"': repr(str(conllu_dir))})
    output = capsys.readouterr().out
    assert "('Gallia', 'Gallia'), ('est', 'sum')" in output
    assert "slash_tagged" in registry.available("datasets")

    records = list(namespace["dataset"].records())
    assert [len(r.tokens) for r in records] == [7, 4]
    assert records[1].tokens[0].form == "Quarum" and records[1].tokens[0].lemma == "qui"
    assert records[0].sent_id == "caesar-1" and records[0].subset == "caesar"
    assert namespace["dataset"].fingerprint()["files"]

    Path("broken.txt").write_text("Gallia est/sum\n", encoding="utf-8")
    from seflag import load_dataset
    from seflag.errors import DataError

    with pytest.raises(DataError, match=r"broken.txt:1"):
        list(load_dataset({"source": "slash_tagged", "path": "broken.txt"}, language="la").records())

    check_configurations(page, conllu_dir)
    check_entry_points(page, "datasets")
    check_commands(page)


def test_model_guide(clean_registry, conllu_dir, tmp_path, monkeypatch, capsys):
    page = "adding-models.md"
    (lexicon,) = blocks(page, "text")
    monkeypatch.chdir(tmp_path)
    # plus one word of the test treebank: a model that predicts no lemma at all stops the evaluation
    Path("latin_lexicon.tsv").write_text(lexicon + "cano\tcano\tVERB\n", encoding="utf-8")

    namespace = run_python_blocks(page, {'"my_treebank/"': repr(str(conllu_dir))})
    assert "[('Belgae', '', ''), ('est', 'sum', 'AUX')]" in capsys.readouterr().out
    assert "lexicon" in registry.available("backends")
    result = namespace["result"]
    assert result.metrics["accuracy"] is not None and result.metrics["empty_predictions"] > 0
    assert result.provenance["model"]["entries"] == 8
    assert namespace["model"].label_inventory("upos") >= {"PROPN", "AUX", "VERB"}

    Path("broken.tsv").write_text("Gallia Gallia PROPN\n", encoding="utf-8")
    from seflag import load_backend, load_config
    from seflag.errors import DataError

    broken = load_backend(load_config({**namespace["config"].model_dump(mode="json"),
                                       "model": {"backend": "lexicon", "lexicon": "broken.tsv"}}))
    with pytest.raises(DataError, match=r"broken.tsv:1"):
        broken.predict([["Gallia"]])

    check_configurations(page, conllu_dir)
    check_entry_points(page, "backends")
    check_commands(page)


def test_task_guide(clean_registry, conllu_dir):
    page = "adding-tasks.md"
    namespace = run_python_blocks(page, {'"my_treebank/"': repr(str(conllu_dir))})  # the asserts in it must hold
    assert {"word_classes", "sentence_lemmas"} <= set(registry.available("tasks"))

    gold = namespace["gold"]
    task = namespace["WordClassTask"](namespace["WordClassTask"].Config(), EvaluationOptions())
    result = task.evaluate(gold, gold)
    assert result.metrics["accuracy"] == 1.0
    assert set(result.metrics["per_label"]) <= {"nominal", "verbal", "other"}

    check_configurations(page, conllu_dir)
    check_entry_points(page, "tasks")
    check_commands(page)


def results_generator():
    import importlib.util

    spec = importlib.util.spec_from_file_location("update_results", DOCS / "results" / "update.py")
    update = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(update)
    return update


def test_benchmark_results_are_generated_from_the_summary():
    """docs/results/index.md and the results in README.md are generated by docs/results/update.py from
    docs/results/results.json; run it after changing any of them instead of editing the tables."""
    import json

    update = results_generator()
    summary = json.loads(update.SUMMARY.read_text(encoding="utf-8"))
    assert set(summary["benchmarks"]) == set(update.BENCHMARKS)
    benchmarks = Path(update.REPOSITORY / "src" / "seflag" / "benchmarks")
    assert {p.stem for p in benchmarks.glob("*.yaml")} == set(update.BENCHMARKS)
    assert update.PAGE.read_text(encoding="utf-8") == update.page(summary)
    assert update.readme_section(summary) in update.README.read_text(encoding="utf-8")


def test_benchmark_results_contain_no_local_paths():
    """The published results must not reveal anything about the machine they were computed on."""
    update = results_generator()
    for path in (update.SUMMARY, update.PAGE, update.README):
        update.check_public(path.read_text(encoding="utf-8"), path.name)   # exits if it finds a local path
    for leak in ('"path": "/opt/models/x"', "in ~/models", r"C:\\Users\\x", "file:///x", str(Path.home())):
        with pytest.raises(SystemExit):
            update.check_public(f"text {leak} text", "test")


def test_benchmark_results_link_to_fixed_versions():
    """Models and datasets are linked at the exact commit, release or record that was evaluated."""
    import json
    import re

    update = results_generator()
    summary = json.loads(update.SUMMARY.read_text(encoding="utf-8"))
    pinned = re.compile(r"https://(huggingface\.co/.+/(blob|tree)/[0-9a-f]{40}(/.*)?|github\.com/.+/tree/[0-9a-f]{40}|"
                        r"zenodo\.org/records/\d+|pypi\.org/project/[^/]+/[^/]+/)")
    for benchmark in summary["benchmarks"].values():
        for cell in benchmark["cells"]:
            if cell["status"] != "ok":
                continue
            assert pinned.fullmatch(cell["dataset_page"]), cell["dataset_page"]
            if not pinned.fullmatch(cell["model_page"]):   # a plain download, then pinned by its checksum
                assert cell["model_page"] == cell["model_source"] and cell["model_info"].get("checksum"), cell["model"]
