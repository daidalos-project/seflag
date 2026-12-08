"""Deprecated names and spellings that still work, and the release that removes them.

Every deprecation is registered here under a key and announced with :func:`warn`. Lines in code and configuration
files that mention a deprecation must name its key, e.g. ``# deprecated (extra.embeddings)``.
``tests/test_deprecations.py`` checks this, and fails as soon as the package version reaches a deprecation's
``remove_in``, listing what to remove and every line in the repository that mentions a deprecation. The release
workflow runs that test before publishing, so no deprecation survives into the release that should remove it.
"""

from __future__ import annotations

import warnings
from dataclasses import dataclass


@dataclass(frozen=True)
class Deprecation:
    old: str  # what is deprecated
    new: str  # what to do instead, as an instruction
    remove_in: str  # the first version without it
    # DeprecationWarning for Python code (shown to developers, e.g. by pytest); FutureWarning for what users write in
    # configuration files or on the command line (shown by default)
    category: type[Warning] = DeprecationWarning


DEPRECATIONS: dict[str, Deprecation] = {
    "backends.embeddings": Deprecation(
        old="the module seflag.backends.embeddings",
        new="import from seflag.backends.base (EmbeddingBackend) and seflag.backends.gensim (GensimBackend)",
        remove_in="2.0"),
    "extra.embeddings": Deprecation(
        old="the installation extra seflag[embeddings]", new="install seflag[gensim]", remove_in="2.0"),
    "option.auto": Deprecation(
        old="the value 'auto' for model.layer (flair), model.language (morpheus) and dataset.format (huggingface)",
        new="leave the option out, which has the same effect", remove_in="2.0", category=FutureWarning),
}


def message(key: str) -> str:
    d: Deprecation = DEPRECATIONS[key]
    return f"{d.old} is deprecated and will be removed in SEFLAG {d.remove_in}. Instead, {d.new}."


def warn(key: str, stacklevel: int = 2) -> None:
    """Announces the use of a registered deprecation; ``stacklevel`` as in :func:`warnings.warn`, seen from the
    caller."""
    warnings.warn(message(key), DEPRECATIONS[key].category, stacklevel=stacklevel + 1)
