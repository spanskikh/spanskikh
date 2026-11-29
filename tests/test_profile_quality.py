from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLUSTER_REPOS = ("sandbox-init", "abstract-ops", "interview-ops", "hostel-ops")
SKIP_DIRS = frozenset(
    {
        ".git",
        ".venv",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "__pycache__",
        "audits",
        "logs",
    }
)
SCAN_SUFFIXES = frozenset({".md", ".py", ".toml", ".yml", ".yaml", ".sh"})
CHANGELOG_HEADER_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
LOCAL_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")

FORBIDDEN_PATTERNS = (
    re.compile(r"[\u0400-\u04FF]"),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b"),
    re.compile(r"\bFIXME\b"),
    re.compile(r"/" + "home/" + r"[a-zA-Z0-9._-]+/"),
    re.compile(r"/" + "Users/" + r"[a-zA-Z0-9._-]+/"),
    re.compile(r"ghp_" + r"[A-Za-z0-9]{20,}"),
    re.compile(r"sk-" + r"[A-Za-z0-9]{20,}"),
)


def _iter_repo_files() -> list[Path]:
    found: list[Path] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(ROOT).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if path.suffix in SCAN_SUFFIXES:
            found.append(path)
    return found


def test_tracked_markdown_and_code_hygiene() -> None:
    required_files = [
        ROOT / "README.md",
        ROOT / "DEVPROCESS.md",
        ROOT / "RELEASES.md",
        ROOT / "CHANGELOG.md",
        ROOT / "GEMINI.md",
        ROOT / "docs/ARCHITECTURE.md",
        ROOT / "docs/DEFECTS_AND_CAPA.md",
        ROOT / "docs/PRODUCT_GUIDE.md",
        ROOT / "pyproject.toml",
        ROOT / "docs/ci/ci.yml",
        ROOT / "scripts/run_logged.sh",
        ROOT / "tests/test_profile_quality.py",
        *sorted((ROOT / "docs/releases").glob("*.md")),
    ]
    for path in required_files:
        assert path.is_file(), f"Missing required file: {path}"

    scanned = _iter_repo_files()
    assert len(scanned) >= len(required_files)
    for path in scanned:
        content = path.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            assert not pat.search(content), f"Forbidden {pat.pattern} in {path}"


def test_canonical_cluster_governance_invariants() -> None:
    devp = (ROOT / "DEVPROCESS.md").read_text(encoding="utf-8")
    for tok in ("PTY Paste", "1.5 KiB", "logs/", "CAPA-014", "Phase B"):
        assert tok in devp, f"DEVPROCESS.md missing token: {tok}"

    capa = (ROOT / "docs/DEFECTS_AND_CAPA.md").read_text(encoding="utf-8")
    for tok in (
        "BUG-001",
        "BUG-005",
        "BUG-006",
        "BUG-007",
        "BUG-008",
        "BUG-009",
        "CAPA-001",
        "CAPA-002",
        "CAPA-003",
        "CAPA-004",
        "CAPA-008",
        "CAPA-009",
        "CAPA-010",
        "CAPA-011",
        "CAPA-012",
        "CAPA-014",
        "FEAT-001",
        "FEAT-005",
        "FEAT-006",
        "FEAT-008",
        "FEAT-011",
        "RESOLVED / VERIFIED (`v0.10.1`)",
    ):
        assert tok in capa, f"DEFECTS_AND_CAPA.md missing {tok}"

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    versions = CHANGELOG_HEADER_RE.findall(changelog)
    assert versions, "CHANGELOG.md missing version headers"
    assert len(versions) == len(set(versions)), (
        f"Duplicate CHANGELOG.md headers: {versions}"
    )

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    pkg_ver = str(pyproject["project"]["version"])
    assert pkg_ver == "0.10.1"
    assert f"## [{pkg_ver}]" in changelog
    for doc_name in ("README.md", "RELEASES.md", "docs/ARCHITECTURE.md"):
        doc_text = (ROOT / doc_name).read_text(encoding="utf-8")
        assert f"v{pkg_ver}" in doc_text, f"{doc_name} missing v{pkg_ver}"

    for retro_name in ("v0.7.0-retrospective.md", "v0.10.0-retrospective.md"):
        retro = (ROOT / "docs/releases" / retro_name).read_text(encoding="utf-8")
        for sec in (
            "## Lessons Learned",
            "## Rejected Ideas",
            "## Unlucky Probe-Runs",
            "## Release Chat Digest",
        ):
            assert sec in retro, f"{retro_name} missing {sec}"

    for refine_name in ("v0.8.0-refine.md", "v0.10.0-refine.md", "v1.0.0-refine.md"):
        refine = (ROOT / "docs/releases" / refine_name).read_text(encoding="utf-8")
        assert "## Next-Session Bootstrap Prompt" in refine


def test_readme_cluster_links_and_mermaid() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert readme.count("```mermaid") == 1
    assert readme.count("```") % 2 == 0
    assert "flowchart TB" in readme
    for repo in CLUSTER_REPOS:
        assert f"https://github.com/spanskikh/{repo}" in readme
        assert (
            f"https://github.com/spanskikh/{repo}/blob/main/docs/ENGINEERING_PROFILE.md"
            in readme
        )
        assert (
            f"https://github.com/spanskikh/{repo}/blob/main/docs/ARCHITECTURE.md"
            in readme
        )

    for md_path in (
        ROOT / "README.md",
        ROOT / "RELEASES.md",
        ROOT / "docs/ARCHITECTURE.md",
        ROOT / "docs/PRODUCT_GUIDE.md",
    ):
        text = md_path.read_text(encoding="utf-8")
        for target in LOCAL_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            assert resolved.exists(), f"Broken link {target} in {md_path.name}"
