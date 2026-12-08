"""Deprecations are registered, announced, and removed in time (see seflag/deprecations.py).

test_no_deprecation_survives_its_removal fails as soon as the package version reaches a deprecation's
``remove_in`` (pre-releases included), and lists what to remove. The release workflow runs this file before
publishing, so a release cannot ship a deprecation it should have removed.
"""

import importlib
import re
import sys
from pathlib import Path

import pytest
from packaging.version import Version

import seflag
from seflag.deprecations import DEPRECATIONS, message

PACKAGE = Path(seflag.__file__).parent
REPOSITORY = PACKAGE.parents[1] if (PACKAGE.parents[1] / "pyproject.toml").is_file() else None
MENTION = re.compile(r"deprecat", re.IGNORECASE)
IMPORT = re.compile(r"^(from seflag import deprecations|import seflag\.deprecations|from seflag\.deprecations import)")
# the registry, this file and the release check that runs it talk about deprecations in general
EXEMPT = {PACKAGE / "deprecations.py", Path(__file__).resolve()}
if REPOSITORY is not None:
    EXEMPT.add(REPOSITORY / ".github" / "workflows" / "publish.yml")


def code_files() -> list[Path]:
    """Code and configuration files, whose mentions of a deprecation must name its key."""
    files = [p for p in PACKAGE.rglob("*") if p.suffix in (".py", ".yaml", ".yml", ".toml")]
    if REPOSITORY is not None:
        files += [REPOSITORY / "pyproject.toml", *(REPOSITORY / ".github" / "workflows").glob("*.yml"),
                  REPOSITORY / ".readthedocs.yaml", REPOSITORY / "docs" / "conf.py"]
    return sorted(p for p in files if p.is_file() and "__pycache__" not in p.parts and p.resolve() not in EXEMPT)


def text_files() -> list[Path]:
    """Documentation, which may describe deprecations in prose."""
    files = list(PACKAGE.glob("*.md"))
    if REPOSITORY is not None:
        files += [*(REPOSITORY / "docs").rglob("*.md"), REPOSITORY / "README.md"]
    return sorted(p for p in files if p.is_file() and "_build" not in p.parts)


def mentions(files: list[Path]) -> list[tuple[Path, int, str]]:
    found = []
    for path in files:
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            if MENTION.search(line):
                found.append((path, number, line.strip()))
    return found


def due(version: str) -> list[str]:
    """Keys of the deprecations that must be gone in ``version`` (a release candidate of 2.0 counts as 2.0)."""
    release = Version(Version(version).base_version)
    return [key for key, d in DEPRECATIONS.items() if release >= Version(d.remove_in)]


def test_no_deprecation_survives_its_removal():
    keys = due(seflag.__version__)
    if not keys:
        return
    root = REPOSITORY or PACKAGE
    lines = "\n".join(f"  {p.relative_to(root) if p.is_relative_to(root) else p}:{n}: {text}"
                      for p, n, text in mentions(code_files() + text_files()))
    pytest.fail(f"SEFLAG {seflag.__version__} must no longer contain these deprecations; remove them, their entries "
                "in seflag/deprecations.py and their tests:\n"
                + "\n".join(f"  {key}: {message(key)}" for key in keys)
                + f"\nLines that mention deprecations:\n{lines}")


def test_the_reminder_fires_for_the_removal_version():
    # guards the test above: it must not silently pass when the version is bumped
    for key, deprecation in DEPRECATIONS.items():
        assert key in due(deprecation.remove_in)
        assert key in due(f"{deprecation.remove_in}rc1")
        assert key not in due(seflag.__version__) or Version(seflag.__version__) >= Version(deprecation.remove_in)


def test_code_mentions_name_their_deprecation():
    unnamed = [f"{p}:{n}: {text}" for p, n, text in mentions(code_files())
               if not any(key in text for key in DEPRECATIONS) and not IMPORT.match(text)]
    assert not unnamed, "Name the key from seflag/deprecations.py in each line that mentions a deprecation:\n" + \
        "\n".join(unnamed)


def test_every_registered_deprecation_is_still_in_the_code():
    mentioned = " ".join(text for _, _, text in mentions(code_files()))
    used = " ".join(p.read_text(encoding="utf-8") for p in code_files())
    stale = [key for key in DEPRECATIONS if key not in mentioned and f'warn("{key}")' not in used]
    assert not stale, f"Registered but no longer in the code; remove from seflag/deprecations.py: {stale}"


def test_old_module_warns_and_still_works():
    sys.modules.pop("seflag.backends.embeddings", None)
    with pytest.warns(DeprecationWarning, match=r"seflag\.backends\.embeddings is deprecated"):
        old = importlib.import_module("seflag.backends.embeddings")
    from seflag.backends.base import EmbeddingBackend
    from seflag.backends.gensim import GensimBackend

    assert old.EmbeddingBackend is EmbeddingBackend and old.GensimBackend is GensimBackend


def test_old_extra_installs_the_new_one():
    tomllib = pytest.importorskip("tomllib")
    if REPOSITORY is None:
        pytest.skip("pyproject.toml is not part of the installed package")
    extras = tomllib.loads((REPOSITORY / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "optional-dependencies"]
    assert extras["embeddings"] == ["seflag[gensim]"]
