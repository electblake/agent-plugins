from __future__ import annotations

from pathlib import Path

DEFAULT_RESEARCH_ROOT = Path(".agents/references")
FIXTURES_DIRNAME = "fixtures"
STANDARD_FILES = {
    "README.md",
    "SOURCE_URLS.md",
    "RESEARCH_SUMMARY.md",
    "REFERENCE_INDEX.md",
}


def mirror_base_dir(bundle: Path) -> Path:
    return bundle
