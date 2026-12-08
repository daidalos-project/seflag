"""Sphinx configuration of the SEFLAG documentation (built on Read the Docs, see .readthedocs.yaml).

Local build: ``pip install . -r docs/requirements.txt && sphinx-build -W -b html docs docs/_build/html``
"""

from pathlib import Path

import seflag
from seflag.normalization import NORMALIZERS

# tables generated from the code, so that the documentation cannot drift from it
_generated = Path(__file__).parent / "reference" / "_generated"
_generated.mkdir(exist_ok=True)
_rows = [(name, text.replace("|", r"\|")) for name, (_, text) in NORMALIZERS.items()]
(_generated / "normalizers.md").write_text(
    "| Name | Effect |\n|---|---|\n" + "".join(f"| `{name}` | {text} |\n" for name, text in _rows),
    encoding="utf-8")

project = "SEFLAG"
author = "Konstantin Schulz, Florian Deichsler"
copyright = "2024–2026, " + author
release = seflag.__version__
version = release

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "sphinxcontrib.autodoc_pydantic",
]

source_suffix = {".md": "markdown", ".rst": "restructuredtext"}
exclude_patterns = ["_build", "requirements.txt", "reference/_generated"]

# Markdown: ``{eval-rst}`` blocks, ``:::`` fences for admonitions, anchors for ## and ### headings
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

# API reference: members in source order, type hints in the description instead of the signature
autodoc_member_order = "bysource"
autodoc_typehints = "description"
autodoc_class_signature = "separated"

# component configurations: show each option as a field with type, default and description
autodoc_pydantic_model_show_json = False
autodoc_pydantic_model_show_config_summary = False
autodoc_pydantic_model_show_validator_summary = False
autodoc_pydantic_model_show_validator_members = False
autodoc_pydantic_model_show_field_summary = False
autodoc_pydantic_field_list_validators = False
autodoc_pydantic_model_member_order = "bysource"

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "pydantic": ("https://docs.pydantic.dev/latest", None),
}
# spaCy publishes no Sphinx inventory, so references to spaCy classes (Doc, Token) stay plain text

html_theme = "furo"
html_title = f"SEFLAG {release}"
html_theme_options = {
    "source_repository": "https://github.com/daidalos-project/seflag",
    "source_branch": "main",
    "source_directory": "docs/",
}
copybutton_prompt_text = r"\$ |>>> "
copybutton_prompt_is_regexp = True

# PDF (Read the Docs builds one from the same sources): XeLaTeX, because pdfLaTeX cannot typeset polytonic Greek
latex_engine = "xelatex"
latex_use_xindy = False   # makeindex is available everywhere; the index has only ASCII entries
latex_documents = [("index", "seflag.tex", f"SEFLAG {release}", author, "manual")]
