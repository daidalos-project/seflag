import pytest
from spacy.tokens import Doc
from spacy.vocab import Vocab

from seflag import load_config, registry, run
from seflag.backends.base import Backend
from seflag.enums import Layer
from seflag.errors import DataError, NotApplicableError
from seflag.tasks.dependency_parsing import tree_problems

GOLD = """# sent_id = d1
# text = Puer in venit urbem .
1\tPuer\tpuer\tNOUN\t_\tCase=Nom|Number=Sing\t3\tnsubj\t_\t_
2\tin\tin\tADP\t_\t_\t4\tcase\t_\t_
3\tvenit\t_\tVERB\t_\tMood=Ind|Tense=Pres\t0\troot\t_\t_
4\turbem\turbs\tNOUN\t_\tCase=Acc\t3\tobl:lmod\t_\t_
5\t.\t.\tPUNCT\t_\t_\t3\tpunct\t_\t_

"""
# (head, deprel, upos, feats, lemma) per word; differences to gold are marked
BASE = [
    (3, "nsubj", "NOUN", "Case=Nom|Number=Sing", "puerus"),  # lemma wrong -> BLEX error
    (4, "case", "ADP", "", "in"),
    (0, "root", "VERB", "Mood=Ind|Tense=Pres", "veni"),  # gold lemma '_' -> not compared
    (3, "obl", "NOUN", "Case=Gen", "urbs"),  # subtype missing; feats wrong -> MLAS error
    (4, "punct", "PUNCT", "", "."),  # head wrong
]


class ScriptedBackend(Backend):
    words: list[tuple] = BASE

    def predict(self, sentences):
        rows = type(self).words
        return [Doc(Vocab(), words=w, heads=[i if r[0] == 0 else r[0] - 1 for i, r in enumerate(rows)],
                    deps=[r[1] for r in rows], pos=[r[2] for r in rows], morphs=[r[3] for r in rows],
                    lemmas=[r[4] for r in rows]) for w in sentences]


@pytest.fixture
def evaluate(tmp_path, monkeypatch):
    monkeypatch.setitem(registry.BUILTINS["backends"], "scripted",
                        "seflag.tests.test_dependency_parsing:ScriptedBackend")
    (tmp_path / "gold.conllu").write_text(GOLD, encoding="utf-8")

    def _evaluate(words=BASE, **task):
        monkeypatch.setattr(ScriptedBackend, "words", words)
        return run(load_config({"language": "la", "model": {"backend": "scripted"}, "output": {"dir": None},
                                "task": {"type": "dependency_parsing", **task},
                                "dataset": {"source": "conllu", "path": str(tmp_path / "gold.conllu")}}))
    return _evaluate


def test_conll18_metrics(evaluate):
    m = evaluate().metrics
    assert m["uas"] == pytest.approx(4 / 5)
    assert m["las"] == pytest.approx(4 / 5)  # obl vs obl:lmod counts as correct (subtypes ignored)
    assert m["clas"] == 1.0  # content words: Puer, venit, urbem
    assert m["mlas"] == pytest.approx(2 / 3)  # urbem: wrong features
    assert m["blex"] == pytest.approx(2 / 3)  # Puer: wrong lemma; venit: gold lemma '_' not compared
    assert m["per_deprel"]["punct"]["uas"] == 0
    assert m["sentences"] == 1 and m["predicted_multiple_roots"] == 0 and m["predicted_cycles"] == 0


def test_keep_subtypes(evaluate):
    m = evaluate(deprel_subtypes="keep").metrics
    assert m["las"] == pytest.approx(3 / 5)
    assert m["clas"] == pytest.approx(2 / 3)


def test_mlas_checks_functional_children(evaluate):
    words = list(BASE)
    words[3] = (3, "obl", "NOUN", "Case=Acc", "urbs")  # urbem itself now fully correct ...
    words[1] = (4, "case", "ADV", "", "in")  # ... but its 'case' child has the wrong UPOS
    m = evaluate(words).metrics
    assert m["mlas"] == pytest.approx(2 / 3)
    words[1] = (4, "case", "ADP", "", "in")
    assert evaluate(words).metrics["mlas"] == 1.0


def test_clas_precision_uses_system_content_words(evaluate):
    words = list(BASE)
    words[4] = (3, "obl", "PUNCT", "", ".")  # punctuation labelled as a content relation
    detail = evaluate(words).metrics["clas_detail"]
    assert detail["recall"] == 1.0
    assert detail["precision"] == pytest.approx(3 / 4)
    assert detail["f1"] == pytest.approx(6 / 7)


def test_exclude_deprels_and_mapping(evaluate):
    m = evaluate(exclude_deprels=["punct"]).metrics
    assert m["scored"] == 4 and m["excluded"] == 1 and m["uas"] == 1.0
    words = list(BASE)
    words[0] = (3, "SUBJ", "NOUN", "Case=Nom|Number=Sing", "puer")
    assert evaluate(words).metrics["las"] == pytest.approx(3 / 5)
    assert evaluate(words, predicted_deprels={"SUBJ": "nsubj"}).metrics["las"] == pytest.approx(4 / 5)


def test_invalid_predicted_trees(evaluate):
    two_roots = list(BASE)
    two_roots[0] = (0, "root", "NOUN", "", "puer")
    m = evaluate(two_roots).metrics
    assert m["predicted_multiple_roots"] == 1
    with pytest.raises(DataError, match="2 roots"):
        evaluate(two_roots, require_valid_trees=True)
    cycle = list(BASE)
    cycle[1] = (4, "case", "ADP", "", "in")
    cycle[3] = (2, "obl", "NOUN", "Case=Acc", "urbs")
    assert evaluate(cycle).metrics["predicted_cycles"] == 1


def test_tree_problems():
    assert tree_problems([3, 3, 0]) == (1, False)
    assert tree_problems([2, 1, 0]) == (1, True)
    assert tree_problems([0, 0]) == (2, False)
    assert tree_problems([2, 3, 1]) == (0, True)


def test_metric_selection_reduces_required_layers(evaluate, tmp_path):
    # a dataset with only heads and relations can still be evaluated for UAS/LAS
    (tmp_path / "gold.conllu").write_text(
        "1\tA\t_\t_\t_\t_\t0\troot\t_\t_\n2\tB\t_\t_\t_\t_\t1\tobj\t_\t_\n\n", encoding="utf-8")
    words = [(0, "root", "X", "", "a"), (1, "obj", "X", "", "b")]
    m = evaluate(words, metrics=["uas", "las"]).metrics
    assert m["las"] == 1.0 and "mlas" not in m
    with pytest.raises(NotApplicableError, match="needs gold lemmas, morphological features and UPOS tags"):
        evaluate(words)  # MLAS needs UPOS and features, BLEX lemmas


# --- cross-check with spaCy's scorer (spacy.pipeline.dep_parser.parser_score), which produces the dep_uas, dep_las
# and dep_las_per_type of spaCy pipelines' meta.json and model cards; see docs/background/dependency-metrics.md

SPACY_LABELS = ["nsubj", "obj", "obl", "obl:arg", "nmod", "amod", "advmod", "case", "det", "cc", "conj", "punct"]


def random_parses(seed: int, sentences: int = 60, punct_like_gold: bool = True) -> tuple[list[Doc], list[Doc]]:
    """Gold trees and imperfect predictions; with punct_like_gold, a word is labelled punct exactly if its gold label
    is punct, otherwise any word may be predicted as punct or not."""
    import random

    rng = random.Random(seed)
    vocab = Vocab()
    gold, predicted = [], []
    for _ in range(sentences):
        n = rng.randint(2, 12)
        words = [f"w{i}" for i in range(n)]
        root = rng.randrange(n)
        heads = [root if i == root else rng.choice([j for j in range(n) if j != i]) for i in range(n)]
        deps = ["root" if i == root else rng.choice(SPACY_LABELS) for i in range(n)]
        p_heads = [h if rng.random() < 0.7 else rng.randrange(n) for h in heads]
        keep = ("punct", "root") if punct_like_gold else ("root",)
        p_deps = [d if d in keep or rng.random() < 0.7 else
                  rng.choice([x for x in SPACY_LABELS if x != "punct" or not punct_like_gold]) for d in deps]
        gold.append(Doc(vocab, words=words, heads=heads, deps=deps))
        predicted.append(Doc(vocab, words=words, heads=p_heads, deps=p_deps))
    return gold, predicted


def seflag_and_spacy(gold: list[Doc], predicted: list[Doc], **task) -> tuple[dict, dict]:
    from spacy.pipeline.dep_parser import parser_score
    from spacy.training import Example

    from seflag.config import EvaluationOptions
    from seflag.tasks.dependency_parsing import DependencyParsingTask

    config = DependencyParsingTask.Config(**(task or {"metrics": ["uas", "las"], "deprel_subtypes": "keep",
                                                       "exclude_deprels": ["punct"]}))
    ours = DependencyParsingTask(config, EvaluationOptions()).evaluate(gold, predicted).metrics
    return ours, parser_score([Example(p, g) for g, p in zip(gold, predicted, strict=True)])


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_matches_spacy_scorer_when_configured_like_it(seed):
    # without punctuation and with subtypes kept, the two independent implementations give the same numbers
    ours, spacy_scores = seflag_and_spacy(*random_parses(seed))
    assert ours["uas"] == pytest.approx(spacy_scores["dep_uas"])
    assert ours["las"] == pytest.approx(spacy_scores["dep_las"])
    per_type = spacy_scores["dep_las_per_type"]
    assert set(per_type) == set(ours["per_deprel"])
    for label, scores in per_type.items():
        for key in ("p", "r", "f"):
            name = {"p": "precision", "r": "recall", "f": "f1"}[key]
            assert ours["per_deprel"][label][name] == pytest.approx(scores[key]), (label, key)


def test_spacy_excludes_punctuation_by_the_predicted_label_too():
    # the one case the configuration above cannot reproduce: a word predicted as punct that is not punct in the gold
    # data. SEFLAG scores it as an error (it excludes by the gold label only); spaCy drops it from the predictions,
    # so its recall falls but its precision does not, and UAS and LAS become F-scores rather than accuracies.
    vocab = Vocab()
    words = ["Puer", "venit", "."]
    gold = [Doc(vocab, words=words, heads=[1, 1, 1], deps=["nsubj", "root", "punct"])]
    predicted = [Doc(vocab, words=words, heads=[1, 1, 1], deps=["punct", "root", "punct"])]
    ours, spacy_scores = seflag_and_spacy(gold, predicted)
    assert ours["uas"] == 1.0 and ours["las"] == pytest.approx(1 / 2)
    assert spacy_scores["dep_uas"] == pytest.approx(2 / 3)  # precision 1/1, recall 1/2
    assert spacy_scores["dep_las"] == pytest.approx(2 / 3)


@pytest.mark.parametrize("seed", [1, 2, 3])
@pytest.mark.parametrize("punct_like_gold", [True, False])
def test_spacy_scoring_equals_spacy_in_every_case(seed, punct_like_gold):
    ours, spacy_scores = seflag_and_spacy(*random_parses(seed, punct_like_gold=punct_like_gold), scoring="spacy")
    for key in ("dep_uas", "dep_las"):
        assert ours[key] == pytest.approx(spacy_scores[key])
    assert set(ours["dep_las_per_type"]) == set(spacy_scores["dep_las_per_type"])
    for label, scores in spacy_scores["dep_las_per_type"].items():
        assert ours["dep_las_per_type"][label] == pytest.approx(scores), label
    assert "las" not in ours and 0 < ours["dep_las"] < ours["dep_uas"] < 1


def test_spacy_scoring_in_the_case_the_configuration_cannot_reproduce():
    vocab = Vocab()
    words = ["Puer", "venit", "."]
    gold = [Doc(vocab, words=words, heads=[1, 1, 1], deps=["nsubj", "root", "punct"])]
    predicted = [Doc(vocab, words=words, heads=[1, 1, 1], deps=["punct", "ROOT", "punct"])]  # spaCy's ROOT label
    ours, spacy_scores = seflag_and_spacy(gold, predicted, scoring="spacy")
    assert ours["dep_uas"] == ours["dep_las"] == pytest.approx(2 / 3) == spacy_scores["dep_las"]
    assert ours["scored"] == 2 and ours["excluded"] == 1


def test_spacy_scoring_through_a_run(evaluate):
    m = evaluate(scoring="spacy").metrics
    # punct left out; obl vs obl:lmod is an error, because spaCy compares full labels
    assert m["dep_uas"] == 1.0 and m["dep_las"] == pytest.approx(3 / 4)
    assert m["dep_las_per_type"]["obl:lmod"]["r"] == 0
    words = [r if i != 3 else (r[0], "OBL:LMOD", *r[2:]) for i, r in enumerate(BASE)]
    assert evaluate(words, scoring="spacy").metrics["dep_las"] == 1.0  # labels are compared lowercased
    mapped = [r if i != 0 else (r[0], "subj", *r[2:]) for i, r in enumerate(BASE)]
    assert evaluate(mapped, scoring="spacy", predicted_deprels={"subj": "nsubj"}).metrics["dep_las"] == \
        pytest.approx(3 / 4)


def test_spacy_scoring_needs_and_checks_only_the_parse(evaluate):
    from seflag.config import EvaluationOptions
    from seflag.tasks.dependency_parsing import DependencyParsingTask

    task = DependencyParsingTask(DependencyParsingTask.Config(scoring="spacy"), EvaluationOptions())
    assert task.required_layers == task.predicted_layers == {Layer.DEPENDENCIES}
    no_lemmas = [(h, d, u, f, "") for h, d, u, f, _ in BASE]
    assert evaluate(no_lemmas, scoring="spacy").metrics["dep_las"] == pytest.approx(3 / 4)


@pytest.mark.parametrize("option", [{"metrics": ["uas"]}, {"deprel_subtypes": "keep"},
                                    {"exclude_deprels": ["punct"]}, {"predicted_feature_names": {"a": "b"}}])
def test_spacy_scoring_rejects_options_it_ignores(option):
    from seflag.tasks.dependency_parsing import DependencyParsingTask

    with pytest.raises(ValueError, match="cannot be changed with scoring: spacy"):
        DependencyParsingTask.Config(scoring="spacy", **option)
    # a stored configuration (all fields written out, e.g. in a result file) can be loaded again
    stored = DependencyParsingTask.Config(scoring="spacy").model_dump(mode="json")
    assert DependencyParsingTask.Config(**stored).scoring == "spacy"


def test_matrix_headline_follows_the_scoring():
    from types import SimpleNamespace

    from seflag.matrix import _headline

    assert _headline(SimpleNamespace(task="dependency_parsing", metrics={"uas": 0.9, "las": 0.8})) == "las"
    assert _headline(SimpleNamespace(task="dependency_parsing",
                                     metrics={"dep_uas": 0.9, "dep_las": 0.8, "sentences": 3})) == "dep_las"
