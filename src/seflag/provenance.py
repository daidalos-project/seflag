"""Collects everything needed to reproduce a result: software versions, model and data identity."""

from __future__ import annotations

import contextlib
import logging
import platform
import re
import sys
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

TRACKED_PACKAGES: tuple[str, ...] = (
    "spacy", "pydantic", "datasets", "huggingface-hub", "torch", "transformers", "flair")


def package_versions(extra: list[str] | None = None) -> dict[str, str]:
    versions: dict[str, str] = {}
    for name in (*TRACKED_PACKAGES, *(extra or [])):
        if not name or "/" in name or "\\" in name:  # e.g. a model given as a directory path, not a package
            continue
        with contextlib.suppress(PackageNotFoundError, ValueError):  # not installed, or not a package name
            versions[name] = version(name)
    return versions


def collect(dataset_fingerprint: dict[str, Any], model_metadata: dict[str, Any],
            extra_packages: list[str] | None = None) -> dict[str, Any]:
    from seflag import __version__

    return {
        "seflag_version": __version__,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "packages": package_versions(extra_packages),
        "dataset": dataset_fingerprint,
        "model": model_metadata,
    }


# Result files may be shared, so they must not reveal anything about the machine: local paths (absolute, in the home
# directory, file: URLs) are replaced by LOCAL_PREFIX and the file name; seflag prints them in full on the command line.
# Paths relative to the configuration, as written in it, and URLs stay as they are.
LOCAL_PREFIX: str = "<local>"
_SEGMENT: str = r"[^\s\"'`<>|,;()\[\]{}\\/]+"
_LOCAL_PATH = re.compile(rf"file:(?://)?(?P<url>\S+)|(?<![\w.:/\\~<>-])(?:~|[A-Za-z]:)?[\\/](?:{_SEGMENT}[\\/])*(?:{_SEGMENT})?")


def _scrub_text(text: str, found: set[str]) -> str:
    def replace(match: re.Match[str]) -> str:
        path: str = match.group(0)
        trailing: str = re.search(r"[:.,;!?]*$", path).group(0)   # punctuation of the surrounding text
        path = path[:len(path) - len(trailing)] if trailing else path
        if path in ("/", "\\", ""):
            return match.group(0)
        found.add(path)
        name: str = re.split(r"[\\/]", path.rstrip("/\\"))[-1]
        home: str = str(Path.home())
        if not name or name.startswith("~") or name.endswith(":") or path.rstrip("/\\") == home:
            return LOCAL_PREFIX + trailing
        return f"{LOCAL_PREFIX}/{name}{trailing}"

    return _LOCAL_PATH.sub(replace, text)


def public(data: Any, found: set[str] | None = None) -> Any:
    """A copy of JSON-like data (dicts, lists, strings, numbers) without local paths; replaced paths are added to
    ``found``. Used for everything seflag writes to result files."""
    found = set() if found is None else found
    if isinstance(data, str):
        return _scrub_text(data, found)
    if isinstance(data, Path):
        return _scrub_text(str(data), found) if data.is_absolute() else str(data)
    if isinstance(data, dict):
        return {public(k, found) if isinstance(k, str) else k: public(v, found) for k, v in data.items()}
    if isinstance(data, (list, tuple)):
        return [public(v, found) for v in data]
    return data


def log_local_paths(paths: set[str], written: Path) -> None:
    """Shows on the command line (stderr) which local paths were left out of a result file, for transparency."""
    if paths:
        logging.getLogger("seflag").info("Local paths left out of %s (written as %s/<name>): %s", written.name,
                                         LOCAL_PREFIX, ", ".join(sorted(paths)))
