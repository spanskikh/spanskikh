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
FENCE_LINE_RE = re.compile(r"^\s*```", re.MULTILINE)
CAPA_H2_RE = re.compile(r"^## CAPA-\d{3}\b", re.MULTILINE)
CAPA_H3_RE = re.compile(r"^### (CAPA-\d{3}):", re.MULTILINE)
FEAT_ROW_RE = re.compile(r"^\|\s*\*\*(FEAT-\d{3})\*\*\s*\|", re.MULTILINE)
BUG_H3_RE = re.compile(r"^### (BUG-\d{3}):", re.MULTILINE)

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


def _iter_markdown_files() -> list[Path]:
    return [path for path in _iter_repo_files() if path.suffix == ".md"]


def _assert_contiguous_ids(prefix: str, found: set[str], expected_max: int) -> None:
    expected = {f"{prefix}-{idx:03d}" for idx in range(1, expected_max + 1)}
    missing = sorted(expected - found)
    assert not missing, f"Missing {prefix} IDs in DEFECTS_AND_CAPA.md: {missing}"


def test_tracked_markdown_and_code_hygiene() -> None:
    staged_ci = ROOT / "docs/ci/ci.yml"
    active_ci = ROOT / ".github/workflows/ci.yml"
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
        staged_ci,
        active_ci,
        ROOT / "scripts/run_logged.sh",
        ROOT / "scripts/run_isolated_audit.sh",
        ROOT / "tests/test_profile_quality.py",
        *sorted((ROOT / "docs/releases").glob("*.md")),
    ]
    for path in required_files:
        assert path.is_file(), f"Missing required file: {path}"

    assert active_ci.read_text(encoding="utf-8") == staged_ci.read_text(
        encoding="utf-8"
    ), "Active .github/workflows/ci.yml drifted from docs/ci/ci.yml"

    scanned = _iter_repo_files()
    assert len(scanned) >= len(required_files)
    for path in scanned:
        content = path.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            assert not pat.search(content), f"Forbidden {pat.pattern} in {path}"


def test_canonical_cluster_governance_invariants() -> None:
    devp = (ROOT / "DEVPROCESS.md").read_text(encoding="utf-8")
    for tok in (
        "PTY Paste",
        "1.5 KiB",
        "logs/",
        "CAPA-014",
        "Phase B",
        "sudo -iu auditor",
        "chmod 700",
    ):
        assert tok in devp, f"DEVPROCESS.md missing token: {tok}"

    run_logged = (ROOT / "scripts/run_logged.sh").read_text(encoding="utf-8")
    for tok in ("PAGER=cat", "GIT_PAGER=cat", "GH_PAGER=cat"):
        assert tok in run_logged, f"run_logged.sh missing {tok}"

    isolated = (ROOT / "scripts/run_isolated_audit.sh").read_text(encoding="utf-8")
    for tok in ("PAGER=cat", "create-audit-bundle.sh", "sudo -iu"):
        assert tok in isolated, f"run_isolated_audit.sh missing {tok}"

    capa = (ROOT / "docs/DEFECTS_AND_CAPA.md").read_text(encoding="utf-8")
    assert not CAPA_H2_RE.search(capa), "CAPA headings must use ### under Detailed Records"
    _assert_contiguous_ids("CAPA", set(CAPA_H3_RE.findall(capa)), 16)
    _assert_contiguous_ids("FEAT", set(FEAT_ROW_RE.findall(capa)), 11)
    _assert_contiguous_ids("BUG", set(BUG_H3_RE.findall(capa)), 14)
    for tok in (
        "RESOLVED / VERIFIED (`v0.10.1`)",
        "RESOLVED / VERIFIED (`v0.10.2`)",
        "Superseded / Reserved",
    ):
        assert tok in capa, f"DEFECTS_AND_CAPA.md missing {tok}"
    assert "OPEN (Target: v0.10.2)" not in capa, "Unclosed v0.10.2 items remain"

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    versions = CHANGELOG_HEADER_RE.findall(changelog)
    assert versions, "CHANGELOG.md missing version headers"
    assert len(versions) == len(set(versions)), (
        f"Duplicate CHANGELOG.md headers: {versions}"
    )

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    pkg_ver = str(pyproject["project"]["version"])
    assert pkg_ver == "0.10.2"
    assert f"## [{pkg_ver}]" in changelog
    for doc_name in (
        "README.md",
        "RELEASES.md",
        "GEMINI.md",
        "docs/ARCHITECTURE.md",
        "docs/PRODUCT_GUIDE.md",
        "docs/releases/v1.0.0-refine.md",
    ):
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
    assert "flowchart TB" in readme
    assert "spanskikh/spanskikh/actions/workflows/ci.yml/badge.svg" in readme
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

    md_files = _iter_markdown_files()
    assert len(md_files) >= 15
    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        fences = FENCE_LINE_RE.findall(text)
        assert len(fences) % 2 == 0, (
            f"Unbalanced code fences ({len(fences)}) in {md_path.relative_to(ROOT)}"
        )
        for target in LOCAL_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            assert resolved.exists(), f"Broken link {target} in {md_path.name}"
