"""A task that does not fit the dataset or the model stops the evaluation with an explanation, not a score of 0."""

from pathlib import Path

import pytest
from spacy.tokens import Doc
from spacy.vocab import Vocab

from seflag import load_config, load_matrix, run, run_matrix
from seflag.applicability import check_predicted_layers, supported_tasks
from seflag.enums import Layer
from seflag.errors import NotApplicableError
from seflag.tasks.lemmatization import LemmatizationTask
from seflag.tasks.ner import NerTask
from seflag.tests import conftest

NER_COLUMNS = "Word\tLabel\nArma\tO\nTroiae\tB-LOC\n\n"


@pytest.fixture
def ner_dir(tmp_path: Path) -> Path:
    d = tmp_path / "ner"
    d.mkdir()
    (d / "ner.tsv").write_text(NER_COLUMNS, encoding="utf-8")
    return d


@pytest.fixture
def predictions(monkeypatch):
    """Records how often the fake model predicted, to show that nothing ran."""
    calls: list[int] = []
    original = conftest.LowercaseBackend.predict

    def predict(self, sentences):
        calls.append(len(sentences))
        return original(self, sentences)

    monkeypatch.setattr(conftest.LowercaseBackend, "predict", predict)
    return calls


def config(task, dataset, backend, **extra) -> dict:
    return {"language": "la", "task": task, "dataset": dataset, "model": {"backend": backend},
            "output": {"dir": None}, **extra}


def test_ner_on_a_treebank_stops_before_the_model_runs(conllu_dir, fake_backend, predictions):
    with pytest.raises(NotApplicableError) as error:
        run(load_config(config("ner", {"source": "conllu", "path": str(conllu_dir)}, fake_backend)))
    message = str(error.value)
    assert "Task 'ner' needs gold named entity annotations, but the dataset has none" in message
    assert "It is annotated with dependency relations, lemmas, morphological features and UPOS tags" in message
    assert "Tasks that fit this dataset (with their default options): dependency_parsing, lemmatization" in message
    assert predictions == []


def test_a_model_without_the_layer_stops_instead_of_scoring_zero(conllu_dir, fake_backend):
    # the fake model predicts lemmas and UPOS tags, but no parse
    data = config({"type": "dependency_parsing", "metrics": ["uas", "las"]},
                  {"source": "conllu", "path": str(conllu_dir)}, fake_backend)
    with pytest.raises(NotApplicableError, match=r"Backend 'lowercase' predicted no dependency relations for any of "
                                                 r"the 4 sentences"):
        run(load_config(data))
    assert run(load_config({**data, "task": "lemmatization"})).metrics["accuracy"] > 0


def test_found_nothing_is_not_the_same_as_cannot_predict():
    vocab = Vocab()
    no_entities_found = Doc(vocab, words=["Arma", "virum"])
    no_entities_found.ents = []  # what an entity recognizer does when it finds none: every token is outside ("O")
    task = NerTask(NerTask.Config(), None)
    check_predicted_layers("ner", task, [no_entities_found], "model")
    with pytest.raises(NotApplicableError, match="predicted no named entity annotations"):
        check_predicted_layers("ner", task, [Doc(vocab, words=["Arma", "virum"])], "model")


def test_lemmatization_checks_predicted_lemmas_only():
    # exclude_upos reads the gold UPOS tags; the model does not have to predict them
    task = LemmatizationTask(LemmatizationTask.Config(exclude_upos=["PUNCT"]), None)
    assert task.required_layers == {Layer.LEMMA, Layer.UPOS} and task.predicted_layers == {Layer.LEMMA}
    check_predicted_layers("lemmatization", task, [Doc(Vocab(), words=["a"], lemmas=["a"])], "model")


def test_supported_tasks():
    assert supported_tasks({Layer.ENTITIES}) == ["ner"]
    assert "pos_tagging" in supported_tasks({Layer.UPOS}) and "ner" not in supported_tasks({Layer.UPOS})


def test_matrix_is_checked_completely_before_any_cell_runs(conllu_dir, ner_dir, fake_backend, predictions):
    data = config("ner", None, fake_backend, matrix={"datasets": [
        {"label": "Herodotos-like", "dataset": {"source": "columns", "path": str(ner_dir),
                                                 "columns": {"form": "Word", "ner": "Label"}}},
        {"label": "UD", "dataset": {"source": "conllu", "path": str(conllu_dir)}},
    ]})
    del data["dataset"]
    with pytest.raises(NotApplicableError) as error:
        run_matrix(load_matrix(data))
    message = str(error.value)
    assert message.startswith("The matrix was not run, because the task does not fit some of its cells:")
    assert "UD × lowercase: Task 'ner' needs gold named entity annotations" in message
    assert "Herodotos-like" not in message
    assert predictions == []


def test_matrix_reports_kind_mismatches(conllu_dir, fake_backend, predictions):
    data = config("word_similarity", {"source": "conllu", "path": str(conllu_dir)}, fake_backend,
                  matrix={"models": [{"label": "fake", "model": {"backend": fake_backend}}]})
    with pytest.raises(NotApplicableError, match="fake: Task 'word_similarity', dataset source 'conllu'"):
        run_matrix(load_matrix(data))
    assert predictions == []
