from __future__ import annotations

import ast
import getpass
import importlib.util
import io
import os
import re
import shutil
import stat
import subprocess
import sys
import tokenize
import tomllib
from pathlib import Path

import pytest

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
SCAN_SUFFIXES = frozenset(
    {".md", ".py", ".toml", ".yml", ".yaml", ".sh", ".json", ".txt", ".cfg"}
)
SCAN_FILENAMES = frozenset({".gitignore", "Makefile", "LICENSE"})
REQUIRED_HUB_FILES: tuple[str, ...] = (
    "README.md",
    "DEVPROCESS.md",
    "RELEASES.md",
    "CHANGELOG.md",
    "GEMINI.md",
    "docs/ARCHITECTURE.md",
    "docs/DEFECTS_AND_CAPA.md",
    "docs/PRODUCT_GUIDE.md",
    "pyproject.toml",
    "docs/ci/ci.yml",
    ".github/workflows/ci.yml",
    "scripts/create-audit-bundle.sh",
    "scripts/run_logged.sh",
    "scripts/run_isolated_audit.sh",
    "tests/test_profile_quality.py",
    "tests/test_run_logged.py",
)

CHANGELOG_HEADER_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
RELEASES_HEADER_RE = re.compile(r"^## Release `v(\d+\.\d+\.\d+)`", re.MULTILINE)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]+\]\(([^)\s]+)(?:\s+[^)]*)?\)")
INLINE_CODE_RE = re.compile(r"(`+)[^\n]*?\1")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
FENCE_OPEN_RE = re.compile(r"^\s*(?:(`{3,})([^`]*)|(~{3,})(.*))$")
CAPA_H2_RE = re.compile(r"^## CAPA-\d{3}\b", re.MULTILINE)
CAPA_H3_RE = re.compile(r"^### (CAPA-\d{3}):", re.MULTILINE)
FEAT_ROW_RE = re.compile(r"^\|\s*\*\*(FEAT-\d{3})\*\*\s*\|", re.MULTILINE)
BUG_H3_RE = re.compile(r"^### (BUG-\d{3}):", re.MULTILINE)
BUG_MATRIX_ROW_RE = re.compile(r"^\|\s*\*\*(BUG-\d{3})\*\*\s*\|", re.MULTILINE)
CAPA_REF_RE = re.compile(r"\bCAPA-\d{3}\b")
ALLOWED_BUG_STATUS_RE = re.compile(
    r"^(?:RESOLVED(?:\s*/\s*VERIFIED)?|CLOSED)(?:\s*\([^)]+\))?$"
)
ALLOWED_DETAIL_STATUS_RE = re.compile(
    r"^(?:RESOLVED(?:\s*/\s*VERIFIED)?|CLOSED|SUPERSEDED\s*/\s*RESERVED)\b",
    re.IGNORECASE,
)
DETAIL_STATUS_LINE_RE = re.compile(
    r"^\s*-\s*(?:\*\*)?Status:(?:\*\*)?\s*(.+)$", re.MULTILINE
)
FORBIDDEN_STATUS_RE = re.compile(
    r"\b(?:OPEN|IN\s+PROGRESS|PENDING)\b", re.IGNORECASE
)
OPEN_TARGET_RE = re.compile(r"\bOPEN\s*\(\s*Target:", re.IGNORECASE)

_HOME_PAT = "/" + "home/" + r"[A-Za-z0-9._-]+"
_USERS_PAT = "/" + "Users/" + r"[A-Za-z0-9._-]+"
_GH_PAT = r"\b(?:ghp|gho|github_pat)_" + r"[A-Za-z0-9_]{20,}\b"
_SK_PAT = r"\bsk-" + r"[A-Za-z0-9]{20,}\b"
_AWS_PAT = r"\bAKIA" + r"[0-9A-Z]{16}\b"
_PRIV_KEY_PAT = r"-----BEGIN (?:RSA |EC |OPENSSH )?" + r"PRIVATE KEY-----"
_DSN_PAT = (
    r"(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://"
    + r"[^/\s:@]+:[^/\s@]+@"
)

FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("CYRILLIC_CHAR", re.compile(r"[\u0400-\u04FF]")),
    ("TODO_MARKER", re.compile(r"\bTODO\b")),
    ("TBD_MARKER", re.compile(r"\bTBD\b")),
    ("FIXME_MARKER", re.compile(r"\bFIXME\b")),
    ("HOST_HOME_PATH", re.compile(_HOME_PAT)),
    ("HOST_USERS_PATH", re.compile(_USERS_PAT)),
    ("GITHUB_TOKEN", re.compile(_GH_PAT)),
    ("OPENAI_TOKEN", re.compile(_SK_PAT)),
    ("AWS_ACCESS_KEY", re.compile(_AWS_PAT)),
    ("PRIVATE_KEY_HEADER", re.compile(_PRIV_KEY_PAT)),
    ("DSN_CREDENTIALS", re.compile(_DSN_PAT)),
)


def _iter_repo_files(root: Path) -> list[Path]:
    found: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if (
            path.suffix in SCAN_SUFFIXES
            or path.name in SCAN_FILENAMES
            or path.name.startswith("Dockerfile")
        ):
            found.append(path)
    return found


def _iter_markdown_files(root: Path) -> list[Path]:
    return [path for path in _iter_repo_files(root) if path.suffix == ".md"]


def _scan_python_string_literals(
    py_path: Path, rel_str: str, *, max_len: int = 85
) -> list[str]:
    source = py_path.read_text(encoding="utf-8")
    try:
        ast.parse(source, filename=rel_str)
    except SyntaxError as exc:
        return [f"LONG_STRING_LITERAL ({rel_str}): SyntaxError: {exc}"]

    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except tokenize.TokenError as exc:
        return [f"LONG_STRING_LITERAL ({rel_str}): TokenError: {exc}"]

    violations: list[str] = []
    fstring_stack: list[tuple[int, int]] = []
    for tok in tokens:
        if tok.type == tokenize.FSTRING_START:
            fstring_stack.append(tok.start)
            continue
        if tok.type == tokenize.FSTRING_END and fstring_stack:
            start_line, start_col = fstring_stack.pop()
            if start_line == tok.end[0]:
                span = tok.end[1] - start_col
                if span > max_len:
                    violations.append(
                        f"LONG_STRING_LITERAL ({rel_str}:{start_line}): "
                        f"fstring len={span} > {max_len}"
                    )
            continue
        if tok.type not in (tokenize.STRING, tokenize.FSTRING_MIDDLE):
            continue
        for offset, line_text in enumerate(tok.string.splitlines()):
            if len(line_text) > max_len:
                line_no = tok.start[0] + offset
                violations.append(
                    f"LONG_STRING_LITERAL ({rel_str}:{line_no}): "
                    f"len={len(line_text)} > {max_len}"
                )
    return violations


def _github_slug(heading_text: str) -> str:
    cleaned = re.sub(r"`([^`]*)`", r"\1", heading_text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = cleaned.strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"[ \t]", "-", cleaned)
    return cleaned


def _parse_fence_line(line: str) -> tuple[str, str] | None:
    m_fence = FENCE_OPEN_RE.match(line)
    if not m_fence:
        return None
    if m_fence.group(1) is not None:
        return m_fence.group(1), m_fence.group(2).strip()
    return m_fence.group(3), m_fence.group(4).strip()


def _extract_heading_slugs(md_text: str) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in md_text.splitlines():
        parsed = _parse_fence_line(line)
        if parsed is not None:
            marker, rest = parsed
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and not rest:
                in_fence = False
            continue
        if in_fence:
            continue
        m_hdr = HEADING_RE.match(line)
        if m_hdr:
            base = _github_slug(m_hdr.group(2))
            if not base:
                continue
            seen = counts.get(base, 0)
            slugs.add(base if seen == 0 else f"{base}-{seen}")
            counts[base] = seen + 1
    return slugs


def _strip_fenced_blocks(md_text: str) -> tuple[str, list[str]]:
    kept: list[str] = []
    errors: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    open_line = 0
    for idx, line in enumerate(md_text.splitlines(), start=1):
        parsed = _parse_fence_line(line)
        if parsed is not None:
            marker, rest = parsed
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                open_line = idx
            elif marker[0] == fence_char and len(marker) >= fence_len and not rest:
                in_fence = False
            continue
        if not in_fence:
            kept.append(line)
    if in_fence:
        errors.append(f"Unclosed code fence opened at line {open_line}")
    return "\n".join(kept), errors


def scan_hygiene(root: Path, *, check_required_files: bool = True) -> list[str]:
    """Validate required hub files, CI parity, secrets, and <=85 Python strings."""
    violations: list[str] = []
    if check_required_files:
        for rel in REQUIRED_HUB_FILES:
            if not (root / rel).is_file():
                violations.append(f"MISSING_REQUIRED_FILE: {rel}")

    staged_ci = root / "docs/ci/ci.yml"
    active_ci = root / ".github/workflows/ci.yml"
    if (
        staged_ci.is_file()
        and active_ci.is_file()
        and active_ci.read_text(encoding="utf-8") != staged_ci.read_text(encoding="utf-8")
    ):
        violations.append(
            "CI_DRIFT: .github/workflows/ci.yml differs from docs/ci/ci.yml"
        )

    for path in _iter_repo_files(root):
        rel_str = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        for label, pat in FORBIDDEN_PATTERNS:
            if pat.search(content):
                violations.append(f"FORBIDDEN_{label}: {rel_str}")
        if path.suffix == ".py":
            violations.extend(_scan_python_string_literals(path, rel_str))
    return violations


def validate_changelog(root: Path) -> list[str]:
    """Verify CHANGELOG.md, RELEASES.md, and pyproject.toml version parity."""
    violations: list[str] = []
    changelog_path = root / "CHANGELOG.md"
    releases_path = root / "RELEASES.md"
    pyproject_path = root / "pyproject.toml"
    if not changelog_path.is_file():
        return ["MISSING_CHANGELOG: CHANGELOG.md"]
    if not pyproject_path.is_file():
        return ["MISSING_PYPROJECT: pyproject.toml"]

    changelog = changelog_path.read_text(encoding="utf-8")
    versions = CHANGELOG_HEADER_RE.findall(changelog)
    if not versions:
        violations.append("CHANGELOG_EMPTY: no version headers found")
    if len(versions) != len(set(versions)):
        violations.append(f"DUPLICATE_CHANGELOG_HEADER: {versions}")

    pyproject = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    pkg_ver = str(pyproject.get("project", {}).get("version", ""))
    if not pkg_ver:
        violations.append("MISSING_PROJECT_VERSION: pyproject.toml")
    elif f"## [{pkg_ver}]" not in changelog:
        violations.append(
            f"CHANGELOG_VERSION_MISSING: ## [{pkg_ver}] not in CHANGELOG.md"
        )
    elif versions and versions[0] != pkg_ver:
        violations.append(
            f"CHANGELOG_TOP_VERSION_MISMATCH: top={versions[0]} != {pkg_ver}"
        )

    if not releases_path.is_file():
        violations.append("MISSING_RELEASES: RELEASES.md")
    else:
        releases = releases_path.read_text(encoding="utf-8")
        rel_versions = RELEASES_HEADER_RE.findall(releases)
        if not rel_versions:
            violations.append("RELEASES_EMPTY: no release headers found")
        if len(rel_versions) != len(set(rel_versions)):
            violations.append(f"DUPLICATE_RELEASES_HEADER: {rel_versions}")
        if versions and rel_versions[: len(versions)] != versions:
            violations.append(
                "RELEASES_VERSION_PARITY: "
                f"releases={rel_versions[: len(versions)]} != changelog={versions}"
            )
        elif pkg_ver and rel_versions and rel_versions[0] != pkg_ver:
            violations.append(
                "RELEASES_VERSION_PARITY: "
                f"top_release={rel_versions[0]} != {pkg_ver}"
            )
    return violations


def _check_unique_and_contiguous(prefix: str, raw_ids: list[str]) -> list[str]:
    violations: list[str] = []
    if len(raw_ids) != len(set(raw_ids)):
        seen: set[str] = set()
        dups_set: set[str] = set()
        for item in raw_ids:
            if item in seen:
                dups_set.add(item)
            else:
                seen.add(item)
        violations.append(f"DUPLICATE_{prefix}_ID: {sorted(dups_set)}")
    found = set(raw_ids)
    if not found:
        return [*violations, f"REGISTRY_EMPTY: no {prefix}-NNN entries found"]
    nums = sorted(int(item.split("-")[1]) for item in found)
    expected = {f"{prefix}-{idx:03d}" for idx in range(1, nums[-1] + 1)}
    missing = sorted(expected - found)
    if missing:
        violations.append(f"NON_CONTIGUOUS_{prefix}: missing {missing}")
    return violations


def _extract_markdown_section(md_text: str, heading: str) -> str:
    pattern = re.compile(
        rf"^## {re.escape(heading)}\s*$(.*?)(?=^## |\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(md_text)
    return match.group(1) if match else ""


def _strip_md_inline(cell: str) -> str:
    return re.sub(r"[*`]", "", cell).strip()


def validate_registry(root: Path) -> list[str]:
    """Validate DEFECTS_AND_CAPA.md headings, IDs, CAPA refs, and statuses."""
    violations: list[str] = []
    capa_path = root / "docs/DEFECTS_AND_CAPA.md"
    if not capa_path.is_file():
        return ["MISSING_REGISTRY: docs/DEFECTS_AND_CAPA.md"]

    capa = capa_path.read_text(encoding="utf-8")
    if CAPA_H2_RE.search(capa):
        violations.append("CAPA_HEADING_LEVEL: CAPA headings must use ###")

    raw_capas = CAPA_H3_RE.findall(capa)
    raw_feats = FEAT_ROW_RE.findall(capa)
    raw_bugs = BUG_H3_RE.findall(capa)

    violations.extend(_check_unique_and_contiguous("CAPA", raw_capas))
    violations.extend(_check_unique_and_contiguous("FEAT", raw_feats))
    violations.extend(_check_unique_and_contiguous("BUG", raw_bugs))

    matrix_sec = _extract_markdown_section(capa, "Summary Matrix")
    details_sec = _extract_markdown_section(capa, "Detailed Records")
    feat_sec = _extract_markdown_section(capa, "Feature Backlog (FEAT-XXX)")
    matrix_bugs = BUG_MATRIX_ROW_RE.findall(matrix_sec)
    detail_bugs = BUG_H3_RE.findall(details_sec)
    if len(matrix_bugs) != len(set(matrix_bugs)):
        violations.append(f"DUPLICATE_MATRIX_BUG_ID: {matrix_bugs}")
    if set(matrix_bugs) != set(detail_bugs):
        violations.append(
            "MATRIX_DETAILS_MISMATCH: "
            f"matrix={sorted(set(matrix_bugs))} != details={sorted(set(detail_bugs))}"
        )

    known_capas = set(raw_capas)
    for line in matrix_sec.splitlines():
        if not BUG_MATRIX_ROW_RE.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 7:
            violations.append(
                f"MALFORMED_MATRIX_ROW: expected 7 cols, got {len(cells)}: {cells[0]}"
            )
            continue
        bug_id = _strip_md_inline(cells[0])
        norm_status = _strip_md_inline(cells[3])
        if re.search(r"\bOPEN\b", norm_status, re.IGNORECASE):
            violations.append(
                f"OPEN_REGISTRY_STATUS: {bug_id} status={norm_status!r}"
            )
        elif not ALLOWED_BUG_STATUS_RE.match(norm_status):
            violations.append(
                f"INVALID_REGISTRY_STATUS: {bug_id} status={norm_status!r}"
            )
        for capa_ref in CAPA_REF_RE.findall(cells[6]):
            if capa_ref not in known_capas:
                violations.append(
                    f"UNKNOWN_MATRIX_CAPA_REF: {bug_id} refs missing {capa_ref}"
                )

    for status_raw in DETAIL_STATUS_LINE_RE.findall(details_sec):
        norm_detail = _strip_md_inline(status_raw)
        if FORBIDDEN_STATUS_RE.search(norm_detail):
            tag = (
                "OPEN_REGISTRY_STATUS"
                if "open" in norm_detail.lower()
                else "INVALID_REGISTRY_STATUS"
            )
            violations.append(f"{tag}: detail status={norm_detail!r}")
        elif not ALLOWED_DETAIL_STATUS_RE.match(norm_detail):
            violations.append(
                f"INVALID_REGISTRY_STATUS: detail status={norm_detail!r}"
            )

    for line in feat_sec.splitlines():
        if not FEAT_ROW_RE.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6:
            feat_status = _strip_md_inline(cells[5])
            if FORBIDDEN_STATUS_RE.search(feat_status):
                violations.append(
                    f"OPEN_REGISTRY_STATUS: {cells[0]} status={feat_status!r}"
                )

    if OPEN_TARGET_RE.search(capa):
        violations.append("OPEN_RELEASE_ITEM: unclosed OPEN (Target: ...) found")
    return violations


def validate_count_parity(
    root: Path, *, collected_tests: int, mutation_count: int
) -> list[str]:
    """Verify CHANGELOG.md and README.md test/mutation counts match pytest."""
    violations: list[str] = []
    changelog_path = root / "CHANGELOG.md"
    readme_path = root / "README.md"
    if not changelog_path.is_file() or not readme_path.is_file():
        return ["COUNT_PARITY_MISMATCH: missing CHANGELOG.md or README.md"]

    changelog = changelog_path.read_text(encoding="utf-8")
    top_match = re.search(
        r"^## \[\d+\.\d+\.\d+\].*?(?=^## \[\d+\.\d+\.\d+\]|\Z)",
        changelog,
        re.MULTILINE | re.DOTALL,
    )
    top_sec = top_match.group(0) if top_match else changelog

    ev_match = re.search(r"pytest -v`:\s*`(\d+) passed`", top_sec)
    if not ev_match:
        violations.append("COUNT_PARITY_MISMATCH: CHANGELOG missing pytest count")
    elif int(ev_match.group(1)) != collected_tests:
        violations.append(
            f"COUNT_PARITY_MISMATCH: CHANGELOG pytest={ev_match.group(1)} "
            f"!= collected={collected_tests}"
        )

    tot_match = re.search(
        r"`(\d+)` offline product verification tests .*?"
        r"\+ `(\d+)` `spanskikh` hub .*?= `(\d+)` total",
        top_sec,
    )
    if not tot_match:
        violations.append("COUNT_PARITY_MISMATCH: CHANGELOG missing cluster total")
    else:
        prod_n, hub_n, total_n = (int(tot_match.group(i)) for i in (1, 2, 3))
        if hub_n != collected_tests or total_n != prod_n + collected_tests:
            violations.append(
                f"COUNT_PARITY_MISMATCH: CHANGELOG hub={hub_n}, total={total_n} "
                f"!= expected hub={collected_tests}, "
                f"total={prod_n + collected_tests}"
            )

    cl_mut_matches = re.findall(
        r"`(\d+)` parametrized seeded mutation counterexamples", top_sec
    )
    if not cl_mut_matches:
        violations.append(
            "COUNT_PARITY_MISMATCH: CHANGELOG missing mutation count"
        )
    elif any(int(val) != mutation_count for val in cl_mut_matches):
        violations.append(
            f"COUNT_PARITY_MISMATCH: CHANGELOG mutations={cl_mut_matches} "
            f"!= {mutation_count}"
        )

    readme = readme_path.read_text(encoding="utf-8")
    rm_mut = re.search(
        r"`(\d+)` parametrized seeded defect counterexamples", readme
    )
    if not rm_mut:
        violations.append("COUNT_PARITY_MISMATCH: README missing mutation count")
    elif int(rm_mut.group(1)) != mutation_count:
        violations.append(
            f"COUNT_PARITY_MISMATCH: README mutations={rm_mut.group(1)} "
            f"!= {mutation_count}"
        )

    rm_tot = re.search(
        r"`(\d+)` offline product tests .*?"
        r"\+ `(\d+)` hub governance/script/mutation checks .*?= `(\d+)` total",
        readme,
    )
    if not rm_tot:
        violations.append("COUNT_PARITY_MISMATCH: README missing cluster total")
    else:
        r_prod, r_hub, r_tot = (int(rm_tot.group(i)) for i in (1, 2, 3))
        if r_hub != collected_tests or r_tot != r_prod + collected_tests:
            violations.append(
                f"COUNT_PARITY_MISMATCH: README hub={r_hub}, total={r_tot} "
                f"!= expected hub={collected_tests}, "
                f"total={r_prod + collected_tests}"
            )
    return violations


def validate_markdown_structure(root: Path) -> list[str]:
    """Verify balanced code fences and valid in-root relative links + #anchors."""
    violations: list[str] = []
    slug_cache: dict[Path, set[str]] = {}
    resolved_root = root.resolve()

    for md_path in _iter_markdown_files(root):
        rel_str = md_path.relative_to(root).as_posix()
        text = md_path.read_text(encoding="utf-8")
        body, fence_errors = _strip_fenced_blocks(text)
        for err in fence_errors:
            violations.append(f"FENCE_ERROR ({rel_str}): {err}")

        prose = INLINE_CODE_RE.sub("", body)
        for raw_target in MARKDOWN_LINK_RE.findall(prose):
            if raw_target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, fragment = raw_target.partition("#")
            target_path = (
                md_path.resolve()
                if not file_part
                else (md_path.parent / file_part).resolve()
            )
            if not target_path.is_relative_to(resolved_root):
                violations.append(f"LINK_ESCAPES_ROOT ({rel_str}): {raw_target}")
                continue
            if not target_path.exists():
                violations.append(f"BROKEN_LINK ({rel_str}): {raw_target}")
                continue
            if fragment and target_path.is_file() and target_path.suffix == ".md":
                if target_path not in slug_cache:
                    slug_cache[target_path] = _extract_heading_slugs(
                        target_path.read_text(encoding="utf-8")
                    )
                if fragment.lower() not in slug_cache[target_path]:
                    violations.append(
                        f"BROKEN_ANCHOR ({rel_str}): {raw_target}"
                    )
    return violations


def _seed_clean_hub(
    base: Path,
    *,
    version: str = "0.10.2",
    collected_tests: int = 60,
    mutation_count: int = 30,
) -> None:
    (base / "docs/ci").mkdir(parents=True, exist_ok=True)
    (base / "docs/releases").mkdir(parents=True, exist_ok=True)
    (base / ".github/workflows").mkdir(parents=True, exist_ok=True)
    (base / "scripts").mkdir(parents=True, exist_ok=True)
    (base / "tests").mkdir(parents=True, exist_ok=True)

    ci_yaml = "name: CI\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n"
    (base / "docs/ci/ci.yml").write_text(ci_yaml, encoding="utf-8")
    (base / ".github/workflows/ci.yml").write_text(ci_yaml, encoding="utf-8")
    (base / "pyproject.toml").write_text(
        "[build-system]\n"
        'requires = ["setuptools>=68"]\n'
        'build-backend = "setuptools.build_meta"\n\n'
        "[project]\n"
        'name = "hub-sample"\n'
        f'version = "{version}"\n'
        "dependencies = []\n",
        encoding="utf-8",
    )
    total_tests = 233 + collected_tests
    (base / "README.md").write_text(
        "# Sample Hub\n\n## Overview\n\n"
        "See [Arch](docs/ARCHITECTURE.md#topology).\n"
        f"- `{mutation_count}` parametrized seeded defect counterexamples.\n"
        f"- `233` offline product tests + `{collected_tests}` "
        f"hub governance/script/mutation checks = `{total_tests}` total.\n",
        encoding="utf-8",
    )
    (base / "DEVPROCESS.md").write_text("# Process\n\nClean.\n", encoding="utf-8")
    (base / "RELEASES.md").write_text(
        f"# Releases\n\n## Release `v{version}` (Released)\n- Clean.\n",
        encoding="utf-8",
    )
    (base / "GEMINI.md").write_text("# Anchor\n\nClean.\n", encoding="utf-8")
    (base / "CHANGELOG.md").write_text(
        f"# Changelog\n\n## [{version}] - 2026-11-29\n"
        f"- `{mutation_count}` parametrized seeded mutation counterexamples.\n"
        f"- `233` offline product verification tests + `{collected_tests}` "
        f"`spanskikh` hub checks = `{total_tests}` total.\n"
        f"- `pytest -v`: `{collected_tests} passed`.\n",
        encoding="utf-8",
    )
    (base / "docs/ARCHITECTURE.md").write_text(
        "# Architecture\n\n## Topology\n\n"
        "```mermaid\nflowchart TB\n    A --> B\n```\n",
        encoding="utf-8",
    )
    (base / "docs/PRODUCT_GUIDE.md").write_text(
        "# Product Guide\n\nClean.\n", encoding="utf-8"
    )
    (base / "docs/DEFECTS_AND_CAPA.md").write_text(
        "# Registry\n\n"
        "## Summary Matrix\n\n"
        "| Defect ID | Repo | Severity | Status | Summary | Root Cause | CAPA |\n"
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
        "| **BUG-001** | hub | Low | **RESOLVED** | Sample | Cause | CAPA-001 |\n\n"
        "## Detailed Records\n\n"
        "### BUG-001: First bug\n- **Status:** **RESOLVED / VERIFIED (`v0.10.2`)**\n\n"
        "### CAPA-001: First rule\n- Active.\n\n"
        "## Feature Backlog (FEAT-XXX)\n\n"
        "| **FEAT-001** | Track A | hub | Summary | v0.10.2 | Done |\n",
        encoding="utf-8",
    )
    for script_name in (
        "scripts/create-audit-bundle.sh",
        "scripts/run_logged.sh",
        "scripts/run_isolated_audit.sh",
    ):
        (base / script_name).write_text(
            "#!/usr/bin/env bash\nexit 0\n", encoding="utf-8"
        )
    for test_name in ("tests/test_profile_quality.py", "tests/test_run_logged.py"):
        (base / test_name).write_text("VALUE = 1\n", encoding="utf-8")


def _make_executable(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
    path.chmod(0o755)


def _make_audit_shims(
    bin_dir: Path,
    auditor_home: Path,
    *,
    agy_output: str = "# Audit Report: sample-repo\n\nAll checks clean.\n",
    agy_exit_code: int = 0,
    fail_sudo_cat: bool = False,
    sudo_log: Path | None = None,
) -> None:
    bin_dir.mkdir(parents=True, exist_ok=True)
    log_line = (
        f'printf "%s %s %s %s\\n" "${{1:-}}" "${{2:-}}" "${{3:-}}" '
        f'"${{4:-}}" >> "{sudo_log}"\n'
        if sudo_log is not None
        else ""
    )
    cat_guard = (
        'if [[ "${1:-}" == "cat" ]]; then\n'
        '  echo "simulated sudo cat failure" >&2\n'
        "  exit 1\n"
        "fi\n"
        if fail_sudo_cat
        else ""
    )
    _make_executable(
        bin_dir / "getent",
        "#!/usr/bin/env bash\n"
        'if [[ "$1" == "passwd" ]]; then\n'
        '  if [[ "$2" == nonexistent_* ]]; then\n'
        "    exit 2\n"
        "  fi\n"
        f'  printf "%s:x:9999:9999::%s:/bin/bash\\n" "$2" "{auditor_home}"\n'
        "  exit 0\n"
        "fi\n"
        "exit 2\n",
    )
    _make_executable(
        bin_dir / "sudo",
        "#!/usr/bin/env bash\n"
        "set -euo pipefail\n"
        f"{log_line}"
        'if [[ "${1:-}" != "-u" || -z "${2:-}" || "${3:-}" != "-H" ]]; then\n'
        '  echo "ERROR: bare root sudo forbidden: $*" >&2\n'
        "  exit 99\n"
        "fi\n"
        "shift 3\n"
        f"{cat_guard}"
        'if [[ "${1:-}" == "bash" && "${2:-}" == "-lc" ]]; then\n'
        "  shift 2\n"
        f'  HOME="{auditor_home}" exec bash -c "$@"\n'
        "fi\n"
        f'HOME="{auditor_home}" exec "$@"\n',
    )
    _make_executable(
        bin_dir / "agy",
        "#!/usr/bin/env bash\n"
        f"printf '%s' {agy_output!r}\n"
        f"exit {agy_exit_code}\n",
    )


def test_tracked_markdown_and_code_hygiene() -> None:
    violations = scan_hygiene(ROOT, check_required_files=True)
    assert not violations, f"Hygiene violations: {violations}"
    assert len(_iter_repo_files(ROOT)) >= len(REQUIRED_HUB_FILES)


def test_canonical_cluster_governance_invariants() -> None:
    assert validate_changelog(ROOT) == []
    assert validate_registry(ROOT) == []

    devp = (ROOT / "DEVPROCESS.md").read_text(encoding="utf-8")
    for tok in (
        "PTY Paste",
        "1.5 KiB",
        "logs/",
        "CAPA-014",
        "Phase B",
        "sudo -u auditor -H",
        "chmod 700",
        "agy --mode plan",
    ):
        assert tok in devp, f"DEVPROCESS.md missing token: {tok}"
    assert "agy chat " not in devp

    run_logged = (ROOT / "scripts/run_logged.sh").read_text(encoding="utf-8")
    for tok in ("PAGER=cat", "GIT_PAGER=cat", "GH_PAGER=cat", "mkfifo", "wait "):
        assert tok in run_logged, f"run_logged.sh missing {tok}"
    assert "sleep 0.05" not in run_logged

    isolated = (ROOT / "scripts/run_isolated_audit.sh").read_text(encoding="utf-8")
    for tok in ("PAGER=cat", "create-audit-bundle.sh", "sudo -u", "stat -c"):
        assert tok in isolated, f"run_isolated_audit.sh missing {tok}"
    assert "sudo -iu" not in isolated
    assert "sudo install" not in isolated
    assert "sudo cat" not in isolated
    assert "/tmp/auditor-sandbox" not in isolated

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert "build-system" in pyproject
    assert pyproject["project"]["dependencies"] == []
    pkg_ver = str(pyproject["project"]["version"])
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

    retro_paths = sorted((ROOT / "docs/releases").glob("*-retrospective.md"))
    assert len(retro_paths) >= 7
    for retro_path in retro_paths:
        retro = retro_path.read_text(encoding="utf-8")
        for sec in (
            "Lessons Learned",
            "Rejected Ideas",
            "Unlucky Probe-Runs",
            "Release Chat Digest",
        ):
            pat = re.compile(rf"^## (?:\d+\.\s+)?{re.escape(sec)}\b", re.MULTILINE)
            assert pat.search(retro), f"{retro_path.name} missing section {sec}"

    for refine_name in (
        "v0.7.0-refine.md",
        "v0.8.0-refine.md",
        "v0.9.0-refine.md",
        "v0.10.0-refine.md",
        "v1.0.0-refine.md",
    ):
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

    md_files = _iter_markdown_files(ROOT)
    assert len(md_files) >= 15
    assert validate_markdown_structure(ROOT) == []


def test_documented_counts_match_collected_pytest_items() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    node_lines = [line for line in proc.stdout.splitlines() if "::" in line]
    summary = re.search(r"(\d+)\s+tests?\s+collected", proc.stdout)
    assert summary is not None, proc.stdout
    collected_count = int(summary.group(1))
    assert collected_count == len(node_lines)

    violations = validate_count_parity(
        ROOT,
        collected_tests=collected_count,
        mutation_count=len(SEEDED_MUTATION_CASES),
    )
    assert violations == [], f"Count parity violations: {violations}"


def test_dev_log_historical_script_is_guarded_and_idempotent(tmp_path: Path) -> None:
    script_path = (
        ROOT / "docs/dev-log/20261128-224000_v0.10.1_register-blackbox-capa014.py"
    )
    capa_copy = tmp_path / "DEFECTS_AND_CAPA.md"
    original = (ROOT / "docs/DEFECTS_AND_CAPA.md").read_text(encoding="utf-8")
    capa_copy.write_text(original, encoding="utf-8")

    spec = importlib.util.spec_from_file_location("hist_dev_log", script_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    rc = mod.main(capa_copy)
    assert rc == 0
    assert capa_copy.read_text(encoding="utf-8") == original

    proc = subprocess.run(
        [sys.executable, str(script_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    assert "already present" in proc.stdout

    # Exercise real patch execution against a synthetic pre-BUG-006 registry
    pre_hub = tmp_path / "pre_hub"
    (pre_hub / "docs").mkdir(parents=True)
    bug_rows = "\n".join(
        f"| **BUG-{i:03d}** | repo | Low | **RESOLVED** | S | C | CAPA-001 |"
        for i in range(4, 0, -1)
    )
    bug_details = "\n\n".join(
        f"### BUG-{i:03d}: Sample\n- **Status:** **RESOLVED**"
        for i in range(1, 6)
    )
    capa_details = "\n\n".join(
        f"### CAPA-{i:03d}: Rule\n- Active." for i in range(1, 14)
    )
    feat_rows = "\n".join(
        f"| **FEAT-{i:03d}** | Track A | hub | Sum | v0.10.0 | Done |"
        for i in range(1, 11)
    )
    pre_capa = pre_hub / "docs/DEFECTS_AND_CAPA.md"
    pre_capa.write_text(
        "# Registry\n\n"
        "## Summary Matrix\n\n"
        "| Defect ID | Repo | Severity | Status | Summary | Root Cause | CAPA |\n"
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
        "| **BUG-005** | `sandbox-init` (`CR-024` / `v0.9.1`) "
        "| Medium (CI Portability & Registry Drift) | **RESOLVED** | S | C "
        "| CAPA-001 |\n"
        f"{bug_rows}\n\n"
        "## Detailed Records\n\n"
        f"{bug_details}\n\n"
        f"{capa_details}\n"
        "\n---\n\n"
        "## Feature Backlog (FEAT-XXX)\n\n"
        f"{feat_rows}\n",
        encoding="utf-8",
    )
    assert mod.main(pre_capa) == 0
    patched_text = pre_capa.read_text(encoding="utf-8")
    assert "**BUG-006**" in patched_text
    assert "**BUG-009**" in patched_text
    assert "### CAPA-014:" in patched_text
    assert "**FEAT-011**" in patched_text
    assert validate_registry(pre_hub) == []
    assert mod.main(pre_capa) == 0
    assert pre_capa.read_text(encoding="utf-8") == patched_text


def test_markdown_edge_cases_nested_fences_inline_code_and_slugs(
    tmp_path: Path,
) -> None:
    assert _github_slug("Foo — Bar") == "foo--bar"
    assert _github_slug("Section `A` & [Link](x.md)") == "section-a--link"

    _seed_clean_hub(tmp_path)
    (tmp_path / "docs/diagram.png").write_bytes(b"PNG")
    (tmp_path / "README.md").write_text(
        "# Sample Hub\n\n"
        "Inline code `[not a link](missing.md)` should be ignored.\n\n"
        "```inline``` at line start is not a fenced block.\n\n"
        'Titled [Arch](docs/ARCHITECTURE.md#topology "Arch Title") and '
        "local ![Diagram](docs/diagram.png).\n\n"
        "`````markdown\n"
        "```python\n"
        "print('nested fence')\n"
        "```\n"
        "`````\n",
        encoding="utf-8",
    )
    assert validate_markdown_structure(tmp_path) == []

    # Line-leading inline triple-backtick span must not hide broken links
    (tmp_path / "README.md").write_text(
        "# Sample Hub\n\n```inline``` followed by [Broken](docs/nope.md).\n",
        encoding="utf-8",
    )
    errs = validate_markdown_structure(tmp_path)
    assert any("BROKEN_LINK" in e for e in errs)
    assert not any("FENCE_ERROR" in e for e in errs)


def test_shell_scripts_syntax_and_executable() -> None:
    for rel in (
        "scripts/create-audit-bundle.sh",
        "scripts/run_logged.sh",
        "scripts/run_isolated_audit.sh",
    ):
        script = ROOT / rel
        assert script.is_file(), f"Missing {rel}"
        assert os.access(script, os.X_OK), f"Script not executable: {rel}"
        proc = subprocess.run(
            ["bash", "-n", str(script)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, f"Syntax error in {rel}: {proc.stderr}"


def test_create_audit_bundle_standalone_filters_git_and_fences(
    tmp_path: Path,
) -> None:
    bundle_script = ROOT / "scripts/create-audit-bundle.sh"

    # 1. Missing directory fails cleanly
    missing = subprocess.run(
        [str(bundle_script), str(tmp_path / "no-such-dir")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert missing.returncode == 1
    assert "target directory not found" in missing.stderr

    # 2. Non-git directory fallback: includes/excludes, 5-backtick fences, prompt
    plain_repo = tmp_path / "plain-repo"
    (plain_repo / ".github/workflows").mkdir(parents=True)
    (plain_repo / "data").mkdir()
    (plain_repo / "logs").mkdir()
    (plain_repo / "pkg/__pycache__").mkdir(parents=True)
    for cache_dir in (".mypy_cache", ".pytest_cache", ".ruff_cache", ".hypothesis"):
        (plain_repo / cache_dir).mkdir()
        (plain_repo / cache_dir / "junk.py").write_text("JUNK=1\n", encoding="utf-8")

    (plain_repo / ".github/workflows/ci.yml").write_text(
        "name: CI\n", encoding="utf-8"
    )
    (plain_repo / ".gitignore").write_text("logs/\n.env\n", encoding="utf-8")
    (plain_repo / "Dockerfile").write_text("FROM python:3.12\n", encoding="utf-8")
    (plain_repo / "Makefile").write_text("all:\n\techo ok\n", encoding="utf-8")
    (plain_repo / "data_schema.py").write_text("SCHEMA = 1\n", encoding="utf-8")
    (plain_repo / "logs_parser.py").write_text("PARSER = 1\n", encoding="utf-8")
    (plain_repo / "README.md").write_text(
        "# Plain\n\n```bash\necho hi\n```\n", encoding="utf-8"
    )
    (plain_repo / "deep_fences.md").write_text(
        "# Deep\n\n``````text\nsix backticks\n``````\n", encoding="utf-8"
    )
    (plain_repo / ".env").write_text("SECRET=skip1\n", encoding="utf-8")
    (plain_repo / ".env.local").write_text("SECRET=skip2\n", encoding="utf-8")
    (plain_repo / "data/state.py").write_text("SKIP_DATA=1\n", encoding="utf-8")
    (plain_repo / "logs/out.md").write_text("SKIP_LOGS=1\n", encoding="utf-8")
    (plain_repo / "pkg/__pycache__/mod.py").write_text("PYC=1\n", encoding="utf-8")

    proc = subprocess.run(
        [str(bundle_script), str(plain_repo)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    bundles = list((plain_repo / "audits").glob("plain-repo-bundle-*.md"))
    prompts = list((plain_repo / "audits").glob("plain-repo-audit-prompt-*.md"))
    assert len(bundles) == 1
    assert len(prompts) == 1

    btext = bundles[0].read_text(encoding="utf-8")
    for expected in (
        "### File: `.github/workflows/ci.yml`",
        "### File: `.gitignore`",
        "### File: `Dockerfile`",
        "### File: `Makefile`",
        "### File: `data_schema.py`",
        "### File: `logs_parser.py`",
        "`````md\n# Plain",
        "```````md\n# Deep",
    ):
        assert expected in btext, f"Missing {expected} in bundle"
    _, bundle_fence_errors = _strip_fenced_blocks(btext)
    assert bundle_fence_errors == []
    for excluded in ("skip1", "skip2", "SKIP_DATA", "SKIP_LOGS", "JUNK=1", "PYC=1"):
        assert excluded not in btext, f"Excluded token leaked: {excluded}"

    ptext = prompts[0].read_text(encoding="utf-8")
    assert "directly to stdout" in ptext
    assert "has no `src/` directory" in ptext

    # 3. Git worktree mode uses ls-files -z (spaced names) and skips untracked
    if shutil.which("git") is not None:
        git_repo = tmp_path / "git-repo"
        (git_repo / "src").mkdir(parents=True)
        (git_repo / "docs").mkdir(parents=True)
        (git_repo / "src/app.py").write_text("APP = 1\n", encoding="utf-8")
        (git_repo / "README.md").write_text("# Git Repo\n", encoding="utf-8")
        (git_repo / "docs/my notes.md").write_text("# Spaced\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=git_repo, check=True)
        subprocess.run(
            ["git", "add", "src/app.py", "README.md", "docs/my notes.md"],
            cwd=git_repo,
            check=True,
        )
        (git_repo / "untracked_secret.py").write_text(
            "UNTRACKED_LEAK = 1\n", encoding="utf-8"
        )

        gproc = subprocess.run(
            [str(bundle_script), str(git_repo)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert gproc.returncode == 0, gproc.stderr
        gbundle = next((git_repo / "audits").glob("git-repo-bundle-*.md"))
        gprompt = next((git_repo / "audits").glob("git-repo-audit-prompt-*.md"))
        gbtext = gbundle.read_text(encoding="utf-8")
        assert "### File: `src/app.py`" in gbtext
        assert "### File: `docs/my notes.md`" in gbtext
        assert "UNTRACKED_LEAK" not in gbtext
        assert "actual code in `src/`" in gprompt.read_text(encoding="utf-8")


def test_isolated_audit_dry_run_is_side_effect_free_and_reports_missing_user(
    tmp_path: Path,
) -> None:
    sample_repo = tmp_path / "sample-repo"
    sample_repo.mkdir()
    (sample_repo / "README.md").write_text("# Sample Repo\n", encoding="utf-8")

    # Missing user: --dry-run succeeds and writes zero files
    env = os.environ.copy()
    env["PROJECTS_ROOT"] = str(tmp_path)
    env["AUDITOR_USER"] = "nonexistent_audit_user_xyz_999"

    proc = subprocess.run(
        [
            str(ROOT / "scripts/run_isolated_audit.sh"),
            "sample-repo",
            "--dry-run",
            "--effort",
            "medium",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"stderr: {proc.stderr}\nstdout: {proc.stdout}"
    assert "DRY-RUN summary" in proc.stdout
    assert "auditor_user_status: missing" in proc.stdout
    assert "effort:              medium" in proc.stdout
    assert not (sample_repo / "audits").exists()

    # Present user: --dry-run still writes zero files
    env["AUDITOR_USER"] = getpass.getuser()
    proc2 = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--dry-run"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc2.returncode == 0, proc2.stderr
    assert "auditor_user_status: present" in proc2.stdout
    assert not (sample_repo / "audits").exists()


@pytest.mark.parametrize(
    ("args", "extra_env", "expected_rc", "stderr_token"),
    [
        (["../escape", "--dry-run"], {}, 2, "invalid repo_name"),
        (["bad/repo", "--dry-run"], {}, 2, "invalid repo_name"),
        (["..", "--dry-run"], {}, 2, "invalid repo_name"),
        (["sample-repo", "--effort", "ultra", "--dry-run"], {}, 2, "invalid --effort"),
        (["sample-repo", "--effort"], {}, 2, "--effort requires a value"),
        (["sample-repo", "--bogus"], {}, 2, "unknown option"),
        (
            ["sample-repo", "--stage-only"],
            {"AUDITOR_USER": "nonexistent_audit_user_xyz_999"},
            1,
            "does not exist",
        ),
        (
            ["sample-repo", "--dry-run"],
            {"BUNDLE_SCRIPT": "__MISSING_SCRIPT__"},
            1,
            "bundle script not executable",
        ),
    ],
)
def test_isolated_audit_script_rejects_invalid_args_and_missing_user(
    tmp_path: Path,
    args: list[str],
    extra_env: dict[str, str],
    expected_rc: int,
    stderr_token: str,
) -> None:
    sample_repo = tmp_path / "sample-repo"
    sample_repo.mkdir()
    (sample_repo / "README.md").write_text("# Sample\n", encoding="utf-8")

    env = os.environ.copy()
    env["PROJECTS_ROOT"] = str(tmp_path)
    env["AUDITOR_USER"] = getpass.getuser()
    for key, val in extra_env.items():
        if val == "__MISSING_SCRIPT__":
            env[key] = str(tmp_path / "no-such-bundle.sh")
        else:
            env[key] = val

    proc = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), *args],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == expected_rc, proc.stderr
    assert stderr_token in proc.stderr


@pytest.mark.parametrize(
    "bad_target",
    [
        "dev_home",
        "auditor_home",
        "projects_root",
        "symlink_auditor_home",
        "symlink_repo_outside_home",
    ],
)
def test_isolated_audit_enforces_0700_before_bundle_generation(
    tmp_path: Path, bad_target: str
) -> None:
    dev_home = tmp_path / "dev_home"
    auditor_home = tmp_path / "auditor_home"
    dev_home.mkdir()
    auditor_home.mkdir()
    dev_home.chmod(0o700)
    auditor_home.chmod(0o700)

    auditor_passwd_home = auditor_home
    if bad_target == "projects_root":
        projects_root = tmp_path / "external_projects"
        projects_root.mkdir()
        projects_root.chmod(0o755)
        sample_repo = projects_root / "sample-repo"
        sample_repo.mkdir()
    elif bad_target == "symlink_repo_outside_home":
        projects_root = dev_home / "projects"
        projects_root.mkdir()
        ext_parent = tmp_path / "ext_parent"
        ext_parent.mkdir()
        ext_parent.chmod(0o755)
        real_repo = ext_parent / "sample-repo"
        real_repo.mkdir()
        sample_repo = projects_root / "sample-repo"
        sample_repo.symlink_to(real_repo)
    else:
        projects_root = dev_home / "projects"
        projects_root.mkdir()
        sample_repo = projects_root / "sample-repo"
        sample_repo.mkdir()
        if bad_target == "dev_home":
            dev_home.chmod(0o755)
        elif bad_target == "symlink_auditor_home":
            auditor_home.chmod(0o755)
            auditor_passwd_home = tmp_path / "auditor_link"
            auditor_passwd_home.symlink_to(auditor_home)
        else:
            auditor_home.chmod(0o755)

    (sample_repo / "README.md").write_text("# Sample\n", encoding="utf-8")

    bin_dir = tmp_path / "shims"
    _make_audit_shims(bin_dir, auditor_passwd_home)

    env = os.environ.copy()
    env["PATH"] = f"{bin_dir}:{env['PATH']}"
    env["HOME"] = str(dev_home)
    env["PROJECTS_ROOT"] = str(projects_root)
    env["AUDITOR_USER"] = getpass.getuser()

    proc = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--stage-only"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 1
    assert "expected 700" in proc.stderr
    assert not (sample_repo / "audits").exists()


def test_isolated_audit_stage_only_and_execute_with_shims(tmp_path: Path) -> None:
    dev_home = tmp_path / "dev's home"
    auditor_home = tmp_path / "auditor home"
    projects_root = dev_home / "my projects"
    sample_repo = projects_root / "sample-repo"
    sample_repo.mkdir(parents=True)
    auditor_home.mkdir()
    dev_home.chmod(0o700)
    auditor_home.chmod(0o700)

    (sample_repo / ".gitignore").write_text("audits/\n", encoding="utf-8")
    (sample_repo / "README.md").write_text("# Spaced Path Repo\n", encoding="utf-8")

    # Pre-populate stale files in inbox/outbox to confirm cleanup
    (auditor_home / "inbox").mkdir()
    (auditor_home / "outbox").mkdir()
    (auditor_home / "inbox/stale.md").write_text("stale\n", encoding="utf-8")
    (auditor_home / "outbox/stale.md").write_text("stale\n", encoding="utf-8")

    bin_dir = tmp_path / "shims"
    sudo_log = tmp_path / "sudo.log"
    _make_audit_shims(
        bin_dir,
        auditor_home,
        agy_output="# Audit Report: sample-repo\n\n- Zero blockers.\n",
        sudo_log=sudo_log,
    )

    env = os.environ.copy()
    env["PATH"] = f"{bin_dir}:{env['PATH']}"
    env["HOME"] = str(dev_home)
    env["PROJECTS_ROOT"] = str(projects_root)
    env["AUDITOR_USER"] = getpass.getuser()

    # 1. --stage-only with spaces & quotes in paths: execute printed cmds via bash
    stage_proc = subprocess.run(
        [
            str(ROOT / "scripts/run_isolated_audit.sh"),
            "sample-repo",
            "--stage-only",
            "--effort",
            "low",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert stage_proc.returncode == 0, stage_proc.stderr
    assert "Staged. Run manually:" in stage_proc.stdout
    assert not (auditor_home / "inbox/stale.md").exists()
    assert not (auditor_home / "outbox/stale.md").exists()

    staged_files = sorted((auditor_home / "inbox").iterdir())
    assert len(staged_files) == 2
    for staged in staged_files:
        assert stat.S_IMODE(staged.stat().st_mode) == 0o400

    # Verify every sudo invocation was scoped with -u <user> -H
    sudo_calls = sudo_log.read_text(encoding="utf-8").splitlines()
    assert sudo_calls and all(line.startswith("-u ") for line in sudo_calls)

    # Extract and execute the printf '%q'-quoted manual commands from --stage-only
    manual_lines = [
        line.strip()
        for line in stage_proc.stdout.splitlines()
        if line.startswith("  ")
    ]
    assert len(manual_lines) == 2
    for cmd in manual_lines:
        mproc = subprocess.run(
            ["bash", "-c", cmd],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert mproc.returncode == 0, f"cmd={cmd}\nstderr={mproc.stderr}"
    manual_reports = list(
        (sample_repo / "audits").glob("sample-repo-audit-report-*.md")
    )
    assert len(manual_reports) == 1
    assert "Zero blockers." in manual_reports[0].read_text(encoding="utf-8")
    manual_reports[0].unlink()

    # 2. --execute end-to-end saves valid report and cleans inbox/outbox on EXIT
    exec_proc = subprocess.run(
        [
            str(ROOT / "scripts/run_isolated_audit.sh"),
            "sample-repo",
            "--execute",
            "--effort",
            "low",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert exec_proc.returncode == 0, exec_proc.stderr
    assert "Saved report to" in exec_proc.stdout
    reports = list((sample_repo / "audits").glob("sample-repo-audit-report-*.md"))
    assert len(reports) == 1
    assert "Zero blockers." in reports[0].read_text(encoding="utf-8")
    assert list((auditor_home / "inbox").iterdir()) == []
    assert list((auditor_home / "outbox").iterdir()) == []

    # 3. --execute fails closed when agy produces empty output
    _make_audit_shims(bin_dir, auditor_home, agy_output="")
    empty_proc = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--execute"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert empty_proc.returncode == 1
    assert "audit report is empty" in empty_proc.stderr
    assert list((auditor_home / "inbox").iterdir()) == []
    assert list((auditor_home / "outbox").iterdir()) == []


def test_isolated_audit_failure_modes_clean_up_and_leave_no_zero_byte_report(
    tmp_path: Path,
) -> None:
    dev_home = tmp_path / "dev_home"
    auditor_home = tmp_path / "auditor_home"
    projects_root = dev_home / "projects"
    sample_repo = projects_root / "sample-repo"
    sample_repo.mkdir(parents=True)
    auditor_home.mkdir()
    dev_home.chmod(0o700)
    auditor_home.chmod(0o700)
    (sample_repo / "README.md").write_text("# Failure Test\n", encoding="utf-8")

    bin_dir = tmp_path / "shims"
    env = os.environ.copy()
    env["PATH"] = f"{bin_dir}:{env['PATH']}"
    env["HOME"] = str(dev_home)
    env["PROJECTS_ROOT"] = str(projects_root)
    env["AUDITOR_USER"] = getpass.getuser()

    # 1. Non-zero agy exit cleans inbox/outbox and writes zero report files
    _make_audit_shims(bin_dir, auditor_home, agy_output="", agy_exit_code=42)
    fail_agy = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--execute"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert fail_agy.returncode == 42
    assert list((sample_repo / "audits").glob("*audit-report*.md")) == []
    assert list((auditor_home / "inbox").iterdir()) == []
    assert list((auditor_home / "outbox").iterdir()) == []

    # 2. sudo -u auditor -H cat failure leaves zero 0-byte report and zero tmp files
    _make_audit_shims(
        bin_dir,
        auditor_home,
        agy_output="# Audit Report: sample-repo\n\nValid.\n",
        fail_sudo_cat=True,
    )
    fail_sudo = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--execute"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert fail_sudo.returncode == 1
    assert "failed to retrieve audit report" in fail_sudo.stderr
    assert list((sample_repo / "audits").glob("*audit-report*.md")) == []
    assert list((sample_repo / "audits").glob(".*.tmp.*")) == []
    assert list((auditor_home / "inbox").iterdir()) == []
    assert list((auditor_home / "outbox").iterdir()) == []

    # 3. Missing '# Audit Report: <repo>' header fails closed without writing report
    _make_audit_shims(
        bin_dir,
        auditor_home,
        agy_output="Warning: quota exceeded\n",
    )
    bad_hdr = subprocess.run(
        [str(ROOT / "scripts/run_isolated_audit.sh"), "sample-repo", "--execute"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert bad_hdr.returncode == 1
    assert "missing required header" in bad_hdr.stderr
    assert list((sample_repo / "audits").glob("*audit-report*.md")) == []
    assert list((auditor_home / "inbox").iterdir()) == []
    assert list((auditor_home / "outbox").iterdir()) == []


SEEDED_MUTATION_CASES: tuple[tuple[str, str, str], ...] = (
    ("cyrillic_in_md", "hygiene", "FORBIDDEN_CYRILLIC_CHAR"),
    ("cyrillic_in_py", "hygiene", "FORBIDDEN_CYRILLIC_CHAR"),
    ("workstation_home_path", "hygiene", "FORBIDDEN_HOST_HOME_PATH"),
    ("extensionless_dockerfile_leak", "hygiene", "FORBIDDEN_HOST_HOME_PATH"),
    ("secret_token_leak", "hygiene", "FORBIDDEN_GITHUB_TOKEN"),
    ("dsn_credential_leak", "hygiene", "FORBIDDEN_DSN_CREDENTIALS"),
    ("long_python_string_literal", "hygiene", "LONG_STRING_LITERAL"),
    ("multiline_concat_long_string", "hygiene", "LONG_STRING_LITERAL"),
    ("long_fstring_literal", "hygiene", "LONG_STRING_LITERAL"),
    ("ci_drift", "hygiene", "CI_DRIFT"),
    ("duplicate_changelog_header", "changelog", "DUPLICATE_CHANGELOG_HEADER"),
    ("missing_version_in_changelog", "changelog", "CHANGELOG_VERSION_MISSING"),
    (
        "stale_top_changelog_version",
        "changelog",
        "CHANGELOG_TOP_VERSION_MISMATCH",
    ),
    ("releases_changelog_version_drift", "changelog", "RELEASES_VERSION_PARITY"),
    ("non_contiguous_capa_id", "registry", "NON_CONTIGUOUS_CAPA"),
    ("duplicate_bug_id", "registry", "DUPLICATE_BUG_ID"),
    ("matrix_details_drift", "registry", "MATRIX_DETAILS_MISMATCH"),
    ("unbolded_open_status", "registry", "OPEN_REGISTRY_STATUS"),
    ("backtick_open_status", "registry", "OPEN_REGISTRY_STATUS"),
    ("in_progress_registry_status", "registry", "INVALID_REGISTRY_STATUS"),
    ("unknown_matrix_capa_ref", "registry", "UNKNOWN_MATRIX_CAPA_REF"),
    ("unclosed_prior_open_target", "registry", "OPEN_RELEASE_ITEM"),
    ("broken_relative_link", "markdown", "BROKEN_LINK"),
    ("broken_titled_markdown_link", "markdown", "BROKEN_LINK"),
    ("broken_local_image_link", "markdown", "BROKEN_LINK"),
    ("broken_anchor_link", "markdown", "BROKEN_ANCHOR"),
    ("link_escapes_root", "markdown", "LINK_ESCAPES_ROOT"),
    ("unbalanced_fence", "markdown", "FENCE_ERROR"),
    ("stale_count_parity_changelog", "counts", "COUNT_PARITY_MISMATCH"),
    ("stale_count_parity_readme", "counts", "COUNT_PARITY_MISMATCH"),
)


@pytest.mark.parametrize(
    ("defect_name", "validator_name", "expected_token"),
    SEEDED_MUTATION_CASES,
)
def test_hub_validators_catch_seeded_counterexamples(
    tmp_path: Path,
    defect_name: str,
    validator_name: str,
    expected_token: str,
) -> None:
    hub_dir = tmp_path / "hub"
    _seed_clean_hub(hub_dir, collected_tests=60, mutation_count=30)
    assert scan_hygiene(hub_dir) == []
    assert validate_changelog(hub_dir) == []
    assert validate_registry(hub_dir) == []
    assert validate_markdown_structure(hub_dir) == []
    assert (
        validate_count_parity(hub_dir, collected_tests=60, mutation_count=30)
        == []
    )

    cyr_sample = "\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430"
    home_leak = "/" + "home/" + "alice"
    gh_leak = "ghp_" + "A" * 24
    dsn_leak = "postgresql://" + "admin" + ":" + "s3cr3t@" + "db.local/app"

    if defect_name == "cyrillic_in_md":
        (hub_dir / "README.md").write_text(f"# {cyr_sample}\n", encoding="utf-8")
    elif defect_name == "cyrillic_in_py":
        (hub_dir / "tests/test_run_logged.py").write_text(
            f'MSG = "{cyr_sample}"\n', encoding="utf-8"
        )
    elif defect_name == "workstation_home_path":
        (hub_dir / "README.md").write_text(
            f"# Hub\nPath: {home_leak}\n", encoding="utf-8"
        )
    elif defect_name == "extensionless_dockerfile_leak":
        (hub_dir / "Dockerfile").write_text(
            f"FROM python:3.12\nENV P={home_leak}\n", encoding="utf-8"
        )
    elif defect_name == "secret_token_leak":
        (hub_dir / "DEVPROCESS.md").write_text(
            f"# Token {gh_leak}\n", encoding="utf-8"
        )
    elif defect_name == "dsn_credential_leak":
        (hub_dir / "DEVPROCESS.md").write_text(
            f"# DSN {dsn_leak}\n", encoding="utf-8"
        )
    elif defect_name == "long_python_string_literal":
        long_val = "x" * 90
        (hub_dir / "tests/test_run_logged.py").write_text(
            f'TOO_LONG = "{long_val}"\n', encoding="utf-8"
        )
    elif defect_name == "multiline_concat_long_string":
        long_val = "y" * 92
        (hub_dir / "tests/test_run_logged.py").write_text(
            f'CONCAT = (\n    "short "\n    "{long_val}"\n)\n',
            encoding="utf-8",
        )
    elif defect_name == "long_fstring_literal":
        long_val = "z" * 80
        (hub_dir / "tests/test_run_logged.py").write_text(
            f'VAL = 1\nFSTR = f"{long_val} {{VAL}}"\n',
            encoding="utf-8",
        )
    elif defect_name == "ci_drift":
        (hub_dir / ".github/workflows/ci.yml").write_text(
            "name: Drifted CI\n", encoding="utf-8"
        )
    elif defect_name == "duplicate_changelog_header":
        (hub_dir / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [0.10.2] - First\n\n## [0.10.2] - Dup\n",
            encoding="utf-8",
        )
    elif defect_name == "missing_version_in_changelog":
        (hub_dir / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [0.9.0] - Old\n", encoding="utf-8"
        )
    elif defect_name == "stale_top_changelog_version":
        (hub_dir / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [0.10.1] - Older\n\n## [0.10.2] - Current\n",
            encoding="utf-8",
        )
    elif defect_name == "releases_changelog_version_drift":
        (hub_dir / "RELEASES.md").write_text(
            "# Releases\n\n## Release `v0.10.1` (Old)\n", encoding="utf-8"
        )
    elif defect_name == "non_contiguous_capa_id":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | RESOLVED | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n\n"
            "### CAPA-001: First\n\n"
            "### CAPA-003: Gap\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "duplicate_bug_id":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | RESOLVED | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: First\n\n"
            "### BUG-001: Duplicate\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "matrix_details_drift":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | RESOLVED | S | C | CAPA-001 |\n"
            "| **BUG-002** | hub | Low | RESOLVED | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Only One\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "unbolded_open_status":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | OPEN | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "backtick_open_status":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | `OPEN` | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "in_progress_registry_status":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | IN PROGRESS | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "unknown_matrix_capa_ref":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | RESOLVED | S | C | CAPA-099 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "unclosed_prior_open_target":
        (hub_dir / "docs/DEFECTS_AND_CAPA.md").write_text(
            "# Registry\n\n"
            "## Summary Matrix\n\n"
            "| **BUG-001** | hub | Low | RESOLVED | S | C | CAPA-001 |\n\n"
            "## Detailed Records\n\n"
            "### BUG-001: Bug\n- Status: OPEN (Target: v0.10.1)\n\n"
            "### CAPA-001: First\n\n"
            "## Feature Backlog (FEAT-XXX)\n\n"
            "| **FEAT-001** | Track A | hub | Sum | v0.10.2 | Done |\n",
            encoding="utf-8",
        )
    elif defect_name == "broken_relative_link":
        (hub_dir / "README.md").write_text(
            "# Hub\nSee [Missing](docs/does_not_exist.md).\n", encoding="utf-8"
        )
    elif defect_name == "broken_titled_markdown_link":
        (hub_dir / "README.md").write_text(
            '# Hub\nSee [Missing](docs/does_not_exist.md "Missing Title").\n',
            encoding="utf-8",
        )
    elif defect_name == "broken_local_image_link":
        (hub_dir / "README.md").write_text(
            "# Hub\nSee ![Missing](docs/missing_diagram.png).\n",
            encoding="utf-8",
        )
    elif defect_name == "broken_anchor_link":
        (hub_dir / "README.md").write_text(
            "# Hub\nSee [Bad Anchor](docs/ARCHITECTURE.md#missing-anchor).\n",
            encoding="utf-8",
        )
    elif defect_name == "link_escapes_root":
        (tmp_path / "outside.md").write_text("# Outside\n", encoding="utf-8")
        (hub_dir / "README.md").write_text(
            "# Hub\nSee [Escape](../outside.md).\n", encoding="utf-8"
        )
    elif defect_name == "unbalanced_fence":
        (hub_dir / "docs/ARCHITECTURE.md").write_text(
            "# Arch\n```mermaid\nflowchart TB\n    A --> B\n", encoding="utf-8"
        )
    elif defect_name == "stale_count_parity_changelog":
        cl_path = hub_dir / "CHANGELOG.md"
        cl_text = cl_path.read_text(encoding="utf-8").replace(
            "`60 passed`", "`30 passed`"
        )
        cl_path.write_text(cl_text, encoding="utf-8")
    elif defect_name == "stale_count_parity_readme":
        rm_path = hub_dir / "README.md"
        rm_text = rm_path.read_text(encoding="utf-8").replace(
            "`30` parametrized seeded defect", "`12` parametrized seeded defect"
        )
        rm_path.write_text(rm_text, encoding="utf-8")

    if validator_name == "hygiene":
        violations = scan_hygiene(hub_dir)
    elif validator_name == "changelog":
        violations = validate_changelog(hub_dir)
    elif validator_name == "registry":
        violations = validate_registry(hub_dir)
    elif validator_name == "counts":
        violations = validate_count_parity(
            hub_dir, collected_tests=60, mutation_count=30
        )
    else:
        violations = validate_markdown_structure(hub_dir)

    assert violations, f"Expected violation for {defect_name}"
    assert any(expected_token in item for item in violations), (
        f"Expected {expected_token} in {violations}"
    )
