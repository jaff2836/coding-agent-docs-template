#!/usr/bin/env python3
"""Dependency-free checks for a materialized documentation template.

Checks relative links, skill copies and the Codex explicit-invocation policy,
known @imports, invariant lists in REVIEW and BUGBOT, section-number references
that identify a document, the Template version in the guide documents, and a
root LICENSE that is still the template's own license notice: that prints a
warning, and fails when the root or ``docs/`` also has another license file.
Any failure produces exit code 1. Pass ``--root`` to check an arbitrary materialized
artifact; otherwise the artifact root is inferred from this script's location.
Markdown discovery leaves out generated and vendored folders, nested checkouts,
directory symlinks outside the contract folders and each ``--exclude`` path.
"""

from __future__ import annotations

import argparse
import bisect
import errno
import hashlib
import itertools
import os
import re
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple
from urllib.parse import unquote, urlsplit


DEFAULT_ROOT = Path(__file__).resolve().parent.parent
ROOT = DEFAULT_ROOT
# Paths below the root, in POSIX form, that Markdown discovery leaves out.
EXCLUDED_PATHS = frozenset()
# Folders the documentation contract lives in: always scanned, never skipped
# as a nested checkout or a directory symlink.
CONTRACT_FOLDERS = ("docs", ".agents", ".claude")

SKIP_DIR_NAMES = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    # Generated and vendored directories. Avoid false positives in adopted repos.
    "dist",
    "build",
    "target",
    "vendor",
    ".next",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
    "site-packages",
}

VERSION_RE = re.compile(
    r"^[ \t]*-[ \t]*\*\*Template version:\*\*[ \t]*(\S(?:[^\r\n]*\S)?)[ \t]*$",
    re.MULTILINE,
)
IMPORT_LINE_RE = re.compile(r"^@([^\s]+)\s*$")
HEADING_RE = re.compile(r"^[ ]{0,3}(#{1,6})\s+(.*)$")
HEADING_NUM_RE = re.compile(r"^[ ]{0,3}#{1,6}\s+(\d+(?:\.\d+)*)[.\s]")
# A backtick fence's info string has no backtick; otherwise it is a code span.
FENCE_LINE_RE = re.compile(r"^[ ]{0,3}(`{3,}(?=[^`]*$)|~{3,})(.*)$")
BLOCKQUOTE_MARKER_RE = re.compile(r"[ ]{0,3}>[ \t]?")
# A one-line block: an ATX heading or a thematic break.
LINE_BLOCK_RE = re.compile(
    r"^[ ]{0,3}(?:#{1,6}(?:[ \t]|\r?$)|([-*_])(?:[ \t]*\1){2,}[ \t]*\r?$)"
)
# A comment that starts a line opens an HTML block (type 2). Elsewhere in a
# paragraph `<!--` is inline HTML only when `-->` closes it before the paragraph ends.
HTML_COMMENT_BLOCK_RE = re.compile(r"^[ ]{0,3}<!--")
# A setext underline ends the paragraph it underlines; code spans do not cross it.
SETEXT_UNDERLINE_RE = re.compile(r"^[ ]{0,3}(?:=+|-+)[ \t]*\r?$")
# A bare `-` that is less indented than its item opens a sibling item instead.
EMPTY_BULLET_RE = re.compile(r"^[ ]{0,3}-[ \t]*\r?$")
# CommonMark HTML blocks: type 1 ends at its closing tag, type 6 at a blank line.
HTML_BLOCK_RAW_RE = re.compile(
    r"^[ ]{0,3}<(pre|script|style|textarea)(?:[ \t>]|$)", re.IGNORECASE
)
# Type 7: a lone complete tag starts an HTML block unless a paragraph is open.
HTML_BLOCK_LONE_TAG_RE = re.compile(
    r"^[ ]{0,3}(?:<[A-Za-z][A-Za-z0-9-]*"
    r"(?:[ \t]+[A-Za-z_:][A-Za-z0-9_.:-]*"
    r"(?:[ \t]*=[ \t]*(?:[^\s\"'=<>`]+|'[^']*'|\"[^\"]*\"))?)*[ \t]*/?>"
    r"|</[A-Za-z][A-Za-z0-9-]*[ \t]*>)[ \t]*$"
)
HTML_BLOCK_TAG_RE = re.compile(
    r"^[ ]{0,3}</?(address|article|aside|base|basefont|blockquote|body|caption|"
    r"center|col|colgroup|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|"
    r"figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|iframe|"
    r"legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|"
    r"param|search|section|summary|table|tbody|td|tfoot|th|thead|title|tr|"
    r"track|ul)(?:[ \t>]|/>|$)",
    re.IGNORECASE,
)
# A thematic break such as `- - -` wins over a list item. Item content starts
# one column after the marker when the line has none or begins with indented
# code (five or more spaces), so the match then ends there.
LIST_ITEM_RE = re.compile(
    r"^( *)(?!([-*_])(?:[ \t]*\2){2,}[ \t]*$)(?:[-+*]|(\d{1,9})[.)])"
    r"([ \t]{1,4}(?=[^ \t])|[ \t])"
)
TABLE_DELIMITER_CELL_RE = re.compile(r"[ \t]*:?-+:?[ \t]*")
# An escape pair and a plain character never share a backslash, so a label
# ends at its first unescaped `]` and the match stays linear.
REFERENCE_DEFINITION_RE = re.compile(
    r"^[ ]{0,3}\[((?:\\.|[^\]\\\r\n])+)\]:[ \t]*"
)
REFERENCE_DEFINITION_TAIL_RE = re.compile(
    r"(?:[ \t]+(?:\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\)))?[ \t]*"
)
# A reference names one section or several joined by `·`, `, `, `and`, a range
# dash or `to`. Every later item repeats the `§`, and a range checks only its
# two ends, so a connector cannot swallow prose that carries no section mark.
# A connector allows at most one space or tab on each side: masked inline code
# or comments are runs of at least three blanks, so a reference never extends
# over the next reference that follows such a span.
# CommonMark implementations stop reading a destination at this nesting depth.
LINK_PARENTHESIS_LIMIT = 32
SECTION_ITEM = r"§\d+(?:\.\d+)*"
SECTION_JOIN = r"(?:[ \t]?[·–-][ \t]?|,[ \t](?:and[ \t])?|[ \t](?:and|to)[ \t])"
SECTION_GROUP = SECTION_ITEM + "(?:" + SECTION_JOIN + SECTION_ITEM + ")*"
SECTION_AFTER_LINK_RE = re.compile(r"[ \t]*(" + SECTION_GROUP + ")")
# A path counts as a reference only when a whole code span is the path, so the
# opening and closing backtick runs must have the same length.
CODE_SPAN_PATH_RE = re.compile(r"(`+)([^`\s]+\.md)\1")
SECTION_FILENAME_RE = re.compile(
    r"(?<![\w./-])([A-Za-z0-9][A-Za-z0-9_.-]*\.md)[ \t]+("
    + SECTION_GROUP
    + ")",
    re.IGNORECASE,
)
SECTION_NAME_RE = re.compile(
    r"(?<![\w./-])([A-Z][A-Z_]*)[ \t]+(" + SECTION_GROUP + ")"
)
SECTION_NUMBER_RE = re.compile(r"§(\d+(?:\.\d+)*)")

PROJECT_INVARIANTS_MARKER = "<!-- template-section:project-invariants -->"
RELEASE_HISTORY_MARKER = "<!-- template-section:release-history -->"
PROJECT_INVARIANT_EXAMPLE_MARKER = (
    "<!-- template-example:project-invariant -->"
)
PROJECT_INVARIANT_EXAMPLE_PREFIXES = tuple(
    "%s **%s:**" % (marker, label)
    for marker in ("-", "+", "*")
    for label in ("Example", "예시")
)

TEMPLATE_DIR = "docs/template"
HISTORY_PATH = TEMPLATE_DIR + "/TEMPLATE_GUIDE.md"
# Translations of the history file. A maintainer wrapper names them; an artifact
# has none.
HISTORY_TRANSLATIONS: Tuple[str, ...] = ()

SKILL_PAIRS: List[Tuple[str, str]] = [
    (
        ".agents/skills/bugfix/SKILL.md",
        ".claude/skills/bugfix/SKILL.md",
    ),
    (
        ".agents/skills/design-docs/SKILL.md",
        ".claude/skills/design-docs/SKILL.md",
    ),
    (
        ".agents/skills/pr-review/SKILL.md",
        ".claude/skills/pr-review/SKILL.md",
    ),
    (
        ".agents/skills/project-analysis/SKILL.md",
        ".claude/skills/project-analysis/SKILL.md",
    ),
    (
        ".agents/skills/refactor/SKILL.md",
        ".claude/skills/refactor/SKILL.md",
    ),
    (
        ".agents/skills/review-round/SKILL.md",
        ".claude/skills/review-round/SKILL.md",
    ),
]

# Codex configuration that blocks implicit invocation and its paired skill source.
SKILL_CONFIGS: List[Tuple[str, str]] = [
    (
        ".agents/skills/bugfix/SKILL.md",
        ".agents/skills/bugfix/agents/openai.yaml",
    ),
    (
        ".agents/skills/pr-review/SKILL.md",
        ".agents/skills/pr-review/agents/openai.yaml",
    ),
    (
        ".agents/skills/refactor/SKILL.md",
        ".agents/skills/refactor/agents/openai.yaml",
    ),
    (
        ".agents/skills/review-round/SKILL.md",
        ".agents/skills/review-round/agents/openai.yaml",
    ),
]

INVARIANT_SOURCE = "docs/REVIEW.md"
INVARIANT_COPY = ".cursor/BUGBOT.md"

# sha256 of the template's own LICENSE after normalize_license_text(). The
# maintainer tests keep it equal to the LICENSE the template ships.
TEMPLATE_LICENSE_SHA256 = "00b5eeda66ce7b20e25c7fde079f5b3743f4a930bd9a351a8a455e12fb8c624c"
LICENSE_PATH = "LICENSE"
# Folders, relative to the root, searched for other license files. Deeper
# folders often hold licenses of packages or vendored code, not the project's.
LICENSE_SCAN_FOLDERS = ("", "docs")
LICENSE_NAME_RE = re.compile(
    r"^(?:licen[cs]e|unlicense|copying|copyright)(?:[-._].*)?$", re.IGNORECASE
)
ALLOW_TEMPLATE_LICENSE = False
# Files that a check had to read but that are not UTF-8, with the first bad offset.
NON_UTF8_FILES: Dict[Path, int] = {}
# Files or folders that could not be read, with the reason.
UNREADABLE_FILES: Dict[Path, str] = {}
# Paths Markdown discovery left out on purpose, with the reason.
SKIPPED_PATHS: Dict[str, str] = {}


def skip_reason(path: Path) -> Optional[str]:
    """Return why Markdown discovery leaves a directory out, or None to scan it."""

    parts = path.relative_to(ROOT).parts
    if "/".join(parts) in EXCLUDED_PATHS:
        return "excluded"
    if len(parts) == 1 and parts[0] in CONTRACT_FOLDERS:
        return None
    if path.is_symlink():
        # A link out of the root, or inside a contract folder, stays an error.
        if parts[0] in CONTRACT_FOLDERS or not is_inside_root(path):
            return None
        return "directory symlink"
    # A submodule or another worktree is checked by its own repository.
    return "nested checkout" if os.path.lexists(path / ".git") else None


def md_files(errors: Optional[List[str]] = None) -> List[Path]:
    files = []
    for directory, child_directories, child_files in os.walk(
        ROOT, topdown=True, followlinks=False, onerror=record_walk_error
    ):
        parent = Path(directory)
        retained_directories = []
        for name in child_directories:
            if name in SKIP_DIR_NAMES:
                continue
            path = parent / name
            reason = skip_reason(path)
            if reason is not None:
                SKIPPED_PATHS[rel(path)] = reason
                continue
            if path.is_symlink():
                message = (
                    "Markdown directory symlinks are not supported: %s" % rel(path)
                    if is_inside_root(path)
                    else "Markdown directory escapes artifact root: %s" % rel(path)
                )
                if errors is not None and message not in errors:
                    errors.append(message)
                continue
            if name.endswith(".md"):
                message = "Markdown source is not a file: %s" % rel(path)
                if errors is not None and message not in errors:
                    errors.append(message)
            retained_directories.append(name)
        child_directories[:] = retained_directories

        for name in child_files:
            if not name.endswith(".md"):
                continue
            path = parent / name
            if rel(path) in EXCLUDED_PATHS:
                SKIPPED_PATHS[rel(path)] = "excluded"
                continue
            if not is_inside_root(path):
                message = "Markdown source escapes artifact root: %s" % rel(path)
                if errors is not None and message not in errors:
                    errors.append(message)
                continue
            if not path.is_file():
                message = "Markdown source is not a file: %s" % rel(path)
                if errors is not None and message not in errors:
                    errors.append(message)
                continue
            files.append(path)
    return sorted(files)


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def is_inside_root(path: Path) -> bool:
    """Return whether *path* resolves inside the checked artifact root."""

    try:
        path.resolve().relative_to(ROOT.resolve())
    except (OSError, RuntimeError, ValueError):
        return False
    return True


def read_text(path: Path) -> str:
    """Read UTF-8 text; record a failure so one file cannot stop the run."""

    try:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as error:
            NON_UTF8_FILES[path] = error.start
            text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        record_unreadable(path, error)
        return ""
    # A byte-order mark is encoding metadata, not part of the first line.
    return text[1:] if text.startswith("\ufeff") else text


def read_bytes(path: Path) -> Optional[bytes]:
    try:
        return path.read_bytes()
    except OSError as error:
        record_unreadable(path, error)
        return None


def record_unreadable(path: Path, error: OSError) -> None:
    UNREADABLE_FILES[path] = error.strerror or str(error)


def record_walk_error(error: OSError) -> None:
    """Record a directory listing failure that ``os.walk`` reports."""

    if error.filename is None:
        record_unreadable(ROOT, error)
    else:
        record_unreadable(Path(os.fsdecode(error.filename)), error)


def is_file_inside_root(path: Path) -> bool:
    try:
        return is_inside_root(path) and path.is_file()
    except OSError as error:
        if error.errno != errno.ENAMETOOLONG:  # Such a name is simply missing.
            record_unreadable(path, error)
        return False


def path_entry_exists(path: Path) -> bool:
    """Return whether a path entry exists without following its final symlink."""

    return path.exists() or path.is_symlink()


def is_linked_path(path: Path) -> bool:
    """Return whether a symlink or Windows junction below the root leads to *path*.

    ``is_symlink`` does not report junctions, so compare the resolved path.
    """

    try:
        expected = ROOT.resolve() / path.relative_to(ROOT)
        return os.path.normcase(path.resolve()) != os.path.normcase(expected)
    except (OSError, RuntimeError, ValueError):
        return True


def optional_file_present(path: Path, label: str, errors: List[str]) -> bool:
    """Return whether an optional contract file exists as a regular in-root file.

    A missing entry is an allowed omission. An entry that escapes the artifact
    root or is not a regular file is reported instead of being treated as absent.
    """

    if not path_entry_exists(path):
        return False
    if not is_inside_root(path):
        errors.append("%s escapes artifact root" % label)
        return False
    if not path.is_file():
        errors.append("%s is not a file" % label)
        return False
    return True


def skill_reference_pairs() -> List[Tuple[str, str]]:
    return [
        (".agents/skills/%s/references/%s" % (skill, name),
         ".claude/skills/%s/references/%s" % (skill, name))
        for skill, name in (("design-docs", "fallback.md"),
                            ("review-round", "fallback.md"),
                            ("pr-review", "review-method.md"),
                            ("pr-review", "report-and-publish.md"),
                            ("bugfix", "analysis.md"), ("bugfix", "report.md"),
                            ("refactor", "analysis.md"), ("refactor", "proposal.md"),
                            ("project-analysis", "analysis.md"), ("project-analysis", "report.md"),
                            ("bugfix", "workflow.md"), ("refactor", "workflow.md"),
                            ("project-analysis", "workflow.md"), ("pr-review", "workflow.md"))
    ]


def skill_folder(relative: str) -> Path:
    """Return the skill folder that holds a bundled path."""

    return ROOT.joinpath(*Path(relative).parts[:3])


def project_owned_skill(folder: Path) -> bool:
    """Return whether *folder* holds a skill of the project's own.

    Every bundled SKILL.md carries the contract marker of its folder name, so an
    entry without it belongs to the project, whatever the folder is called.
    """
    entry = folder / "SKILL.md"
    if not is_file_inside_root(entry):
        return False
    text = read_text(entry)
    marker = r"^<!-- template-skill-contract:%s:v\d+ -->[ \t]*$" % re.escape(folder.name)
    return entry not in UNREADABLE_FILES and re.search(marker, text, re.MULTILINE) is None


def bundled_skill_project_owned(relative: str) -> bool:
    """Return whether *relative* belongs to a skill of the project's own.

    A skill is the project's own when at least one tool copy exists and every
    existing ``SKILL.md`` lacks the template contract marker. No existing copy
    is still a bundle omission, and a marker in either copy marks the bundle.
    """

    name = Path(relative).parts[2]
    for left, right in SKILL_PAIRS:
        if Path(left).parts[2] != name:
            continue
        existing = [
            entry
            for entry in (ROOT / left, ROOT / right)
            if path_entry_exists(entry)
        ]
        return bool(existing) and all(
            project_owned_skill(entry.parent) for entry in existing
        )
    return False


def bundled_skills_omitted() -> bool:
    """Return whether no bundled skill or reference file exists in either tool folder.

    Installing with ``--skills none`` leaves the whole bundle out, and a project
    may then keep its own skill under a bundled name. Omitting only some skills
    stays an error, so a missing or renamed skill is still caught.
    """
    return not any(
        path_entry_exists(ROOT / path) and not project_owned_skill(skill_folder(path))
        for pair in SKILL_PAIRS + skill_reference_pairs() for path in pair
    )


def omitted_skill_link(source: Path, dest: Path) -> bool:
    """Return whether a missing link target belongs to an omitted bundled skill.

    A project's own skill of a bundled name keeps its broken links, both those
    into its folder and those it writes. Only a template document linking a path
    the bundle installs still means the bundle.
    """
    origins = source.resolve().parents
    for pair in SKILL_PAIRS:
        for path in pair:
            folder = skill_folder(path)
            if folder.resolve() in origins and project_owned_skill(folder):
                return False
    target = dest.resolve()
    bundle = [path for pair in SKILL_PAIRS + skill_reference_pairs() for path in pair]
    bundle += [config for _, config in SKILL_CONFIGS]
    for pair in SKILL_PAIRS:
        for path in pair:
            folder = skill_folder(path)
            try:
                target.relative_to(folder.resolve())
            except ValueError:
                continue
            if not project_owned_skill(folder):
                return True
            return rel(source).startswith(TEMPLATE_DIR + "/") and any(
                target == (ROOT / name).resolve() for name in bundle
            )
    return False


def check_relative_links(errors: List[str], notes: List[str]) -> None:
    broken = []
    scanned = 0
    links = 0
    skipped = 0
    skills_omitted = bundled_skills_omitted()
    for md in md_files(errors):
        scanned += 1
        text = read_text(md)
        if md in NON_UTF8_FILES:  # Garbled text would add misleading errors.
            continue
        searchable = markdown_searchable_text(text, mask_inline_code=True)
        destinations = markdown_link_destinations(searchable)
        destinations.extend(markdown_reference_destinations(text))
        for destination in destinations:
            target = local_link_path(destination)
            if target is None:
                continue
            links += 1
            dest = md.parent / target
            if not is_inside_root(dest):
                broken.append("%s: %s (target escapes artifact root)" % (rel(md), target))
            else:
                try:
                    exists = dest.exists()
                except OSError as error:  # An overlong name, or no access.
                    broken.append(
                        "%s: %s (%s)" % (rel(md), target, error.strerror or error)
                    )
                    continue
                if exists:
                    continue
                if skills_omitted and omitted_skill_link(md, dest):
                    skipped += 1
                else:
                    broken.append("%s: %s" % (rel(md), target))
    if skipped:
        notes.append(
            "Links into omitted bundled skills: %d (allowed)" % skipped
        )
    if broken:
        errors.append("Broken relative links:")
        errors.extend("  %s" % item for item in broken)
    else:
        notes.append(
            "Relative links: checked %d links in %d files; none broken"
            % (links, scanned)
        )


def check_skill_copies(errors: List[str], notes: List[str]) -> None:
    if bundled_skills_omitted():
        notes.append(
            "Bundled skills omitted (allowed): %d skills" % len(SKILL_PAIRS)
        )
        return
    reference_pairs = skill_reference_pairs()
    for left, right in SKILL_PAIRS + reference_pairs:
        if bundled_skill_project_owned(left):
            continue
        a = ROOT / left
        b = ROOT / right
        if (left, right) in reference_pairs:
            unsafe = False
            for relative, path in ((left, a), (right, b)):
                skill_dir = skill_folder(relative)
                if path_entry_exists(path) and not is_file_inside_root(skill_dir / "SKILL.md"):
                    errors.append("Skill entry is missing for reference: %s" % relative)
                    unsafe = True
                if is_linked_path(path):
                    errors.append(
                        "Skill reference must not be reached through a symlink or junction: %s"
                        % relative
                    )
                    unsafe = True
            if unsafe:
                continue
        a_is_file = is_file_inside_root(a)
        b_is_file = is_file_inside_root(b)
        if path_entry_exists(a) and not is_inside_root(a):
            errors.append("Skill source escapes artifact root: %s" % left)
            continue
        if path_entry_exists(b) and not is_inside_root(b):
            errors.append("Skill copy escapes artifact root: %s" % right)
            continue
        if not a_is_file and not b_is_file:
            errors.append("Skill files are missing: %s, %s" % (left, right))
            continue
        if not a_is_file:
            errors.append("Skill source is missing: %s" % left)
            continue
        if not b_is_file:
            if (left, right) in reference_pairs and path_entry_exists(b.parent.parent / "SKILL.md"):
                errors.append("Skill copy is missing: %s" % right)
            else:
                notes.append("Skill copy omitted (allowed): %s" % right)
            continue
        first, second = read_bytes(a), read_bytes(b)
        if first is None or second is None:
            continue  # Named under the files that cannot be read.
        if first != second:
            errors.append("Skill copies differ: %s ↔ %s" % (left, right))
        else:
            notes.append("Skill copies match: %s" % left)


def read_implicit_invocation_policy(path: Path) -> Optional[bool]:
    """Read the policy.allow_implicit_invocation boolean from Codex config.

    This narrowly validates the mapping form generated by the template rather
    than parsing all YAML. Quoted strings and duplicate keys are not accepted
    as the policy boolean.
    """
    lines = read_text(path).splitlines()
    policy_indexes = [
        index
        for index, line in enumerate(lines)
        if re.fullmatch(r"policy:(?:[ \t]+#.*)?[ \t]*", line)
    ]
    if len(policy_indexes) != 1:
        return None

    entries = []
    for line in lines[policy_indexes[0] + 1 :]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent == 0 or line.startswith("\t"):
            break
        entries.append((indent, line.strip()))

    if not entries:
        return None
    child_indent = min(indent for indent, _ in entries)
    values: List[Optional[bool]] = []
    for indent, entry in entries:
        if indent != child_indent:
            continue
        key = re.match(r"allow_implicit_invocation:(?:[ \t]+(.*))?$", entry)
        if key is None:
            continue
        value = re.fullmatch(
            r"(true|True|TRUE|false|False|FALSE)(?:[ \t]+#.*)?[ \t]*",
            key.group(1) or "",
        )
        values.append(
            value.group(1).lower() == "true" if value is not None else None
        )
    return values[0] if len(values) == 1 else None


def check_skill_configs(errors: List[str], notes: List[str]) -> None:
    if bundled_skills_omitted():
        notes.append(
            "Codex explicit-invocation policy checks skipped (bundled skills omitted)"
        )
        return
    for skill, config in SKILL_CONFIGS:
        if bundled_skill_project_owned(skill):
            continue
        if not is_file_inside_root(ROOT / skill):
            continue
        config_path = ROOT / config
        if not is_file_inside_root(config_path):
            errors.append(
                "Codex explicit-invocation config is missing: %s "
                "(implicit invocation is enabled for %s)"
                % (config, skill)
            )
            continue
        policy = read_implicit_invocation_policy(config_path)
        if policy is None:
            errors.append(
                "Codex explicit-invocation policy is not a valid boolean: %s "
                "(policy.allow_implicit_invocation: false is required)" % config
            )
        elif policy:
            errors.append(
                "Codex implicit invocation is enabled: %s "
                "(policy.allow_implicit_invocation: false is required)" % config
            )
        else:
            notes.append("Codex explicit-invocation policy verified: %s" % config)


def check_imports(errors: List[str], notes: List[str]) -> None:
    claude = ROOT / "CLAUDE.md"
    if not is_file_inside_root(claude):
        errors.append("CLAUDE.md is missing")
    else:
        body = read_text(claude).strip()
        if body != "@AGENTS.md":
            errors.append("CLAUDE.md import is not @AGENTS.md: %r" % body)
        else:
            notes.append("CLAUDE.md import: @AGENTS.md")

    watchdog = ROOT / ".omp" / "WATCHDOG.md"
    if not optional_file_present(watchdog, ".omp/WATCHDOG.md", errors):
        if not path_entry_exists(watchdog):
            notes.append("WATCHDOG.md omitted (allowed)")
        return

    imports = []
    for line in read_text(watchdog).splitlines():
        match = IMPORT_LINE_RE.match(line)
        if match:
            imports.append(match.group(1))
    expected_import = "../docs/REVIEW.md"
    if imports != [expected_import]:
        for spec in imports:
            if not is_inside_root(watchdog.parent / spec):
                errors.append(
                    ".omp/WATCHDOG.md import escapes artifact root: %s" % spec
                )
        found = ", ".join("@" + spec for spec in imports) or "none"
        errors.append(
            ".omp/WATCHDOG.md must import exactly @%s (found: %s)"
            % (expected_import, found)
        )
        return
    dest = watchdog.parent / expected_import
    if not is_inside_root(dest):
        errors.append(
            ".omp/WATCHDOG.md import escapes artifact root: %s" % expected_import
        )
    elif not dest.is_file():
        errors.append(
            ".omp/WATCHDOG.md import target is missing: %s" % expected_import
        )
    else:
        notes.append("WATCHDOG.md import: @%s" % expected_import)


def strip_blockquote_markers(
    line: str, limit: Optional[int] = None
) -> Tuple[int, str]:
    """Strip leading blockquote containers, optionally to a stored fence depth."""

    depth = 0
    cursor = 0
    while limit is None or depth < limit:
        marker = BLOCKQUOTE_MARKER_RE.match(line, cursor)
        if marker is None:
            break
        cursor = marker.end()
        depth += 1
    return depth, line[cursor:]


def leaves_container(line: str, blockquote_depth: int, list_indent: int) -> bool:
    """Return whether *line* ends the blockquote or list item holding a block."""

    depth, content = strip_blockquote_markers(line, blockquote_depth)
    if depth < blockquote_depth:
        return True
    content = content.expandtabs(4)
    leading = len(content) - len(content.lstrip(" "))
    return bool(content.strip()) and leading < list_indent


def starts_block(line: str) -> bool:
    """Return whether *line* starts a block, so it cannot continue a paragraph."""

    return any(
        pattern.match(line)
        for pattern in (
            LINE_BLOCK_RE, FENCE_LINE_RE, HTML_BLOCK_RAW_RE, HTML_BLOCK_TAG_RE,
            HTML_COMMENT_BLOCK_RE,
        )
    )


def indented_code_line_indexes(text: str, block_ends: Iterable[int] = ()) -> set:
    """Return line indexes belonging to ordinary or list-relative code blocks.

    *block_ends* are the lines that end a fenced or HTML block: what follows
    one is no paragraph, so an indented line right after it is code.
    """

    code_lines = set()
    block_ends = frozenset(block_ends)
    list_items: List[Tuple[int, int]] = []
    list_depth = 0
    in_code = False
    code_indent = 4
    previous_blank = True
    in_paragraph = False
    empty_item = False

    for index, raw_line in enumerate(text.splitlines()):
        depth, line = strip_blockquote_markers(raw_line)
        line = line.expandtabs(4)
        if index - 1 in block_ends:
            previous_blank = True
            in_paragraph = False
        # Lists live inside one blockquote level and end when it changes.
        if depth != list_depth:
            list_items.clear()
            list_depth = depth
        if not line.strip():
            if in_code:
                code_lines.add(index)
            # A list item can begin with at most one blank line.
            if empty_item and list_items:
                list_items.pop()
            empty_item = False
            previous_blank = True
            in_paragraph = False
            continue
        empty_item = False

        # Code comes first: a list marker indented as code is example text.
        leading = len(line) - len(line.lstrip(" "))
        required_indent = list_content_indent(list_items, leading) + 4
        if in_code:
            if leading >= code_indent:
                code_lines.add(index)
                previous_blank = False
                in_paragraph = False
                continue
            in_code = False
        if previous_blank and leading >= required_indent:
            code_indent = required_indent
            in_code = True
            code_lines.add(index)
            previous_blank = False
            in_paragraph = False
            continue

        # Indented that far, a marker continues the open paragraph instead.
        list_item = (
            LIST_ITEM_RE.match(line) if leading < required_indent else None
        )
        if list_item is not None:
            marker_indent = len(list_item.group(1))
            while list_items and marker_indent <= list_items[-1][0]:
                list_items.pop()
            while list_items and marker_indent < list_items[-1][1]:
                list_items.pop()
            list_items.append((marker_indent, list_item.end()))
            content = line[list_item.end() :]
            empty_item = not content.strip()
            # Content indented past the marker is code that later lines extend.
            if content.startswith("    ") and not empty_item:
                code_indent = list_item.end() + 4
                in_code = True
        elif not in_paragraph or starts_block(line):
            # Only paragraph text continues an open item lazily; a line that
            # starts a block of its own closes the item.
            while list_items and leading < list_items[-1][1]:
                list_items.pop()
        # Like a blank line, a heading or thematic break lets code start next.
        previous_blank = list_item is None and LINE_BLOCK_RE.match(line) is not None
        in_paragraph = not previous_blank and not empty_item and not in_code
    return code_lines


def markdown_line_context(text: str) -> Tuple[Tuple[bool, bool], ...]:
    """Return ``(outside_fence, outside_enclosing_comment)`` per line."""

    return markdown_line_scan(text)[0]


def markdown_line_scan(
    text: str,
) -> Tuple[Tuple[Tuple[bool, bool], ...], Dict[int, int], Dict[int, int]]:
    """Return the line context, list prefix widths and comment block lines."""

    # Which lines are indented code depends on where blocks end, and where they
    # end depends on the lines, so a first pass finds the block ends.
    block_ends = scan_lines(text, frozenset())[3]
    context, list_widths, comment_lines, _ = scan_lines(
        text, indented_code_line_indexes(text, block_ends)
    )
    return context, list_widths, comment_lines


def scan_lines(
    text: str, indented_code_lines: Iterable[int]
) -> Tuple[
    Tuple[Tuple[bool, bool], ...], Dict[int, int], Dict[int, int], Set[int]
]:
    """Scan once and return the context, widths, comment lines and block ends.

    The width counts tab-expanded columns after the blockquote markers. A
    comment that starts a line is an HTML block that ends with the line holding
    its `-->`, so that line's text after the opener is hidden: the third result
    maps each such line to the column where the hidden text starts. The fourth
    result holds the lines that end a fenced or HTML block.
    """

    context = []
    block_ends: Set[int] = set()
    list_widths: Dict[int, int] = {}
    fence_character: Optional[str] = None
    fence_length = 0
    block_depth = 0
    block_list_indent = 0
    comment_end = 0
    comment_lines: Dict[int, int] = {}
    html_block_end: Optional[str] = None
    openers = CommentOpenerSearch(text)
    list_items: List[Tuple[int, int]] = []
    list_depth = 0
    empty_item = False
    for index, line in enumerate(text.splitlines()):
        line_start = openers.line_starts[index]
        in_html_comment = comment_end > line_start
        after_empty_item = empty_item
        empty_item = False
        blockquote_depth, container_line = strip_blockquote_markers(line)
        container_line = container_line.expandtabs(4)
        if (
            html_block_end is not None or fence_character is not None
        ) and leaves_container(line, block_depth, block_list_indent):
            html_block_end = None
            fence_character = None
            block_ends.add(index - 1)
        if html_block_end is not None:
            if html_block_end == "-->":
                context.append((True, False))
                comment_lines[index] = 0
            else:
                context.append((False, False))
            openers.skip_line(index)
            if html_block_end == "" and not container_line.strip():
                html_block_end = None
            elif html_block_end and html_block_end in line.lower():
                html_block_end = None
                block_ends.add(index)
            continue
        if fence_character is not None:
            _, closing_container = strip_blockquote_markers(line, block_depth)
            closing_candidate = list_relative_line(
                closing_container.expandtabs(4), list_items, update=False
            )
            context.append((False, False))
            openers.skip_line(index)
            stripped = closing_candidate.lstrip(" ")
            if (
                len(closing_candidate) - len(stripped) <= 3
                and re.fullmatch(
                    re.escape(fence_character) + "{%d,}[ \t]*" % fence_length,
                    stripped,
                )
            ):
                fence_character = None
                fence_length = 0
                block_ends.add(index)
            continue

        # A blockquote depth change ends the lists even on a code line.
        if not in_html_comment and blockquote_depth != list_depth:
            list_items.clear()
            list_depth = blockquote_depth
        if not in_html_comment and index in indented_code_lines:
            context.append((False, False))
            openers.skip_line(index)
            continue

        # A list item can begin with at most one blank line.
        if after_empty_item and list_items and not container_line.strip():
            list_items.pop()
        fence_candidate = list_relative_line(
            container_line, list_items, update=not in_html_comment
        )
        empty_item = bool(container_line.strip()) and not fence_candidate.strip()
        # The container of a fenced or HTML block that opens on this line.
        block_depth = blockquote_depth
        block_list_indent = list_items[-1][1] if list_items else 0
        fence = (
            None
            if in_html_comment
            else FENCE_LINE_RE.fullmatch(fence_candidate)
        )
        if fence is not None:
            sequence = fence.group(1)
            fence_character = sequence[0]
            fence_length = len(sequence)
            context.append((False, False))
            openers.skip_line(index)
            continue

        raw_block = (
            None if in_html_comment else HTML_BLOCK_RAW_RE.match(fence_candidate)
        )
        if raw_block is not None:
            closing = "</%s>" % raw_block.group(1).lower()
            context.append((False, False))
            openers.skip_line(index)
            if closing not in fence_candidate.lower()[raw_block.end() :]:
                html_block_end = closing
            else:
                block_ends.add(index)
            continue
        # A code span that crosses lines still hides a `<!--` that starts a line.
        comment_block = (
            None if in_html_comment else HTML_COMMENT_BLOCK_RE.match(fence_candidate)
        )
        if comment_block is not None and (
            openers.find(index, 0, len(line)) != line.find("<!--")
        ):
            comment_block = None
        if (
            comment_block is not None
            and "-->" not in fence_candidate[comment_block.end() - 2 :]
        ):
            # Ends at the line holding `-->` or when its container ends.
            context.append((True, True))
            openers.skip_line(index)
            comment_lines[index] = line.find("<!--")
            html_block_end = "-->"
            continue
        if not in_html_comment and HTML_BLOCK_TAG_RE.match(fence_candidate):
            context.append((False, False))
            openers.skip_line(index)
            html_block_end = ""
            continue

        context.append((True, not in_html_comment))
        list_widths[index] = len(container_line) - len(fence_candidate)
        column = None
        cursor = 0
        while cursor < len(line):
            if in_html_comment:
                end_column = comment_end - line_start
                if end_column > len(line):
                    break
                in_html_comment = False
                cursor = end_column
                openers.comment_closed(index, cursor)
                continue
            position = openers.find(index, cursor, len(line))
            if position < 0:
                break
            if (
                cursor == 0
                and position == line.find("<!--")
                and comment_block is not None
            ):
                comment_lines[index] = position
                openers.skip_line(index)
                block_ends.add(index)
                break
            if column is None:
                column = paragraph_item_column(container_line)
            end = openers.comment_end(line_start + position, blockquote_depth, column)
            if end is not None:
                comment_end = end
                in_html_comment = True
            cursor = position + 4
    return tuple(context), list_widths, comment_lines, block_ends


class CommentOpenerSearch:
    """Find HTML comment openers that no Markdown code span hides.

    Whichever starts first wins: a code span hides the openers inside it, and
    backticks inside a comment never pair with backticks outside it. Code spans
    may cross lines, so backticks pair from the end of the last closed comment.
    Searches only move forward, so each backtick run is paired at most once.
    """

    def __init__(self, text: str) -> None:
        self.text = text
        self.line_starts = list(
            itertools.accumulate(
                (len(line) for line in text.splitlines(keepends=True)), initial=0
            )
        )
        self.pairing_start = 0
        self.next_backtick = text.find("`")
        self.table_rows = table_row_starts(text)
        self.span = (0, 0)
        self.closers = [match.start() for match in re.finditer("-->", text)]
        # Per blockquote depth and item column: openers in [low, high) share the
        # break at *high*.
        self.paragraph_breaks: Dict[Tuple[int, int], Tuple[int, int]] = {}

    def comment_end(self, start: int, depth: int, column: int) -> Optional[int]:
        """Return the offset after the `-->` closing the inline comment at *start*.

        `<!-->` and `<!--->` are complete comments, so `-->` is searched from
        the third character. An opener without a `-->` before its paragraph
        ends is literal text, so it hides nothing.
        """

        found = bisect.bisect_left(self.closers, start + 2)
        if found == len(self.closers):
            return None
        closing = self.closers[found]
        key = (depth, column)
        low, high = self.paragraph_breaks.get(key, (0, -1))
        if not low <= start < high:
            high = paragraph_break_after(self.text, start, depth, column)
            self.paragraph_breaks[key] = (start, high)
        # Each paragraph is walked once, however many openers it holds.
        return None if high <= closing else closing + 3

    def comment_closed(self, index: int, column: int) -> None:
        """Pair later backticks from *column* of line *index*."""

        self.pairing_start = self.line_starts[index] + column

    def skip_line(self, index: int) -> None:
        """Keep backticks on code or raw HTML line *index* out of code spans."""

        self.pairing_start = max(self.pairing_start, self.line_starts[index + 1])

    def find(self, index: int, column: int, end: int) -> int:
        """Return the first opener column in ``line[column:end]``, or ``-1``."""

        line_start = self.line_starts[index]
        line_end = line_start + end
        position = self.text.find("<!--", line_start + column, line_end)
        while position >= 0:
            span_end = self.code_span_end(position)
            if span_end < 0:
                return position - line_start
            position = self.text.find("<!--", span_end, line_end)
        return -1

    def code_span_end(self, position: int) -> int:
        """Return the end of the code span covering *position*, or ``-1``."""

        while True:
            start, end = self.span
            if start <= position < end:
                return end
            if 0 <= self.next_backtick < self.pairing_start:
                self.next_backtick = self.text.find("`", self.pairing_start)
            start = self.next_backtick
            if start < 0 or start > position:
                return -1
            opening_end, closing_end = code_span_at(self.text, start, self.table_rows)
            if closing_end is None:
                self.pairing_start = opening_end
            else:
                self.span = (start, closing_end)
                self.pairing_start = closing_end


def list_relative_line(
    line: str, list_items: List[Tuple[int, int]], *, update: bool
) -> str:
    """Remove the active list container indentation from one Markdown line."""

    if not line.strip():
        return line
    leading = len(line) - len(line.lstrip(" "))
    if update:
        # A marker indented four columns past the content is paragraph text.
        list_item = (
            LIST_ITEM_RE.match(line)
            if leading < list_content_indent(list_items, leading) + 4
            else None
        )
        if list_item is not None:
            marker_indent = len(list_item.group(1))
            while list_items and marker_indent <= list_items[-1][0]:
                list_items.pop()
            while list_items and marker_indent < list_items[-1][1]:
                list_items.pop()
            list_items.append((marker_indent, list_item.end()))
            return line[list_item.end() :]
        while list_items and leading < list_items[-1][1]:
            list_items.pop()
    if list_items and leading >= list_items[-1][1]:
        return line[list_items[-1][1] :]
    return line


def list_content_indent(list_items: List[Tuple[int, int]], leading: int) -> int:
    """Return the content column of the innermost item *leading* reaches."""

    return max((width for _, width in list_items if width <= leading), default=0)


def mask_text_range(characters: List[str], start: int, end: int) -> None:
    """Replace non-newline characters in one range while preserving offsets."""

    for index in range(start, end):
        if characters[index] not in "\r\n":
            characters[index] = " "


def inline_code_spans(text: str) -> List[Tuple[int, int]]:
    """Return ``(start, end)`` of each paired backtick span, outermost first."""

    spans = []
    cursor = 0
    rows = table_row_starts(text)
    while cursor < len(text):
        start = text.find("`", cursor)
        if start < 0:
            break
        opening_end, closing_end = code_span_at(text, start, rows)
        if closing_end is None:
            cursor = opening_end
            continue
        spans.append((start, closing_end))
        cursor = closing_end
    return spans


def mask_inline_code_spans(text: str) -> str:
    """Mask paired Markdown backtick spans while preserving string offsets."""

    characters = list(text)
    for start, end in inline_code_spans(text):
        mask_text_range(characters, start, end)
    return "".join(characters)


def table_cells(content: str) -> List[str]:
    """Split a table line on unescaped pipes; the outer pipes add no cell."""

    content = content.strip()
    cells: List[str] = []
    start = 0
    while True:
        position = find_unescaped_pipe(content, start, len(content))
        if position < 0:
            cells.append(content[start:])
            break
        cells.append(content[start:position])
        start = position + 1
    if len(cells) > 1 and not cells[0]:
        del cells[0]
    if len(cells) > 1 and not cells[-1]:
        del cells[-1]
    return cells


def table_row_starts(text: str) -> List[int]:
    """Return the offsets where GFM table rows start, header rows included.

    A table is a header line, a delimiter line with as many cells, and the
    lines after it up to a blank line or another block.
    """
    offsets: List[int] = []
    lines: List[Tuple[int, str]] = []
    position = 0
    for line in text.split("\n"):
        offsets.append(position)
        lines.append(strip_blockquote_markers(line))
        position += len(line) + 1
    starts: Set[int] = set()
    for index in range(1, len(lines)):
        depth, content = lines[index]
        if "|" not in content or offsets[index] in starts:
            continue
        cells = table_cells(content)
        header_depth, header = lines[index - 1]
        # A table may open on a list item's line; its delimiter is then indented
        # to the item's content.
        indent = 0
        marker = LIST_ITEM_RE.match(header)
        while marker:
            indent += marker.end()
            header = header[marker.end() :]
            marker = LIST_ITEM_RE.match(header)
        if (
            not all(TABLE_DELIMITER_CELL_RE.fullmatch(cell) for cell in cells)
            or len(content) - len(content.lstrip(" ")) < indent
            or header_depth != depth
            or not header.strip()
            or starts_block(header)
            or len(table_cells(header)) != len(cells)
        ):
            continue
        starts.update((offsets[index - 1], offsets[index]))
        for row in range(index + 1, len(lines)):
            row_depth, body = lines[row]
            if (
                row_depth != depth
                or not body.strip()
                or starts_block(body)
                or LIST_ITEM_RE.match(body)
            ):
                break
            starts.add(offsets[row])
    return sorted(starts)


def find_unescaped_pipe(text: str, start: int, end: int) -> int:
    """Return the index of the first unescaped ``|`` in ``[start, end)``, or -1."""

    position = text.find("|", start, end)
    while position >= 0:
        if not is_escaped(text, position):
            return position
        position = text.find("|", position + 1, end)
    return -1


def code_span_at(
    text: str, start: int, rows: Sequence[int]
) -> Tuple[int, Optional[int]]:
    """Return the end of the backtick run at *start* and of its code span.

    The code span ends after the next run of the same length; without one the
    run is literal text and its span end is ``None``. An escaped backtick is
    literal and consumes only itself. A span stays in its paragraph or heading
    line: it never closes past a line that ends the paragraph. In a table it
    also stays in its cell, and prose before a table never reaches into it;
    *rows* are the offsets of ``table_row_starts(text)``.
    """

    if is_escaped(text, start):
        return start + 1, None
    opening_end = start + 1
    while opening_end < len(text) and text[opening_end] == "`":
        opening_end += 1
    run_length = opening_end - start

    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", start)
    if line_end < 0:
        line_end = len(text)
    depth, content = strip_blockquote_markers(text[line_start:line_end])
    column = paragraph_item_column(content)
    limit = line_end if HEADING_RE.match(content) else len(text)
    row = bisect.bisect_left(rows, line_start)
    if row < len(rows) and rows[row] == line_start:
        # GFM splits a row into cells before it reads the spans in them.
        pipe = find_unescaped_pipe(text, opening_end, line_end)
        limit = pipe if pipe >= 0 else line_end
    elif row < len(rows):
        limit = min(limit, rows[row])
    candidate = opening_end
    while candidate < limit:
        closing_start = text.find("`", candidate, limit)
        if closing_start < 0 or paragraph_ends_between(
            text, candidate, closing_start, depth, column
        ):
            break
        run_end = closing_start + 1
        while run_end < len(text) and text[run_end] == "`":
            run_end += 1
        if run_end - closing_start == run_length:
            return opening_end, run_end
        candidate = run_end
    return opening_end, None


def paragraph_ends_between(
    text: str, start: int, end: int, depth: int, column: int
) -> bool:
    """Return whether a line starting in ``text[start:end]`` ends a paragraph.

    A paragraph at blockquote *depth* ends at a blank line, a deeper
    blockquote, a heading, thematic break, fence or HTML block start, or a
    list item line. A shallower line continues it lazily. *column* is the
    content column of the list item the paragraph opened in (see
    ``paragraph_item_column``).
    """

    newline = text.find("\n", start, end)
    while newline >= 0:
        line_end = text.find("\n", newline + 1)
        line = text[newline + 1 : len(text) if line_end < 0 else line_end]
        if line_ends_paragraph(line, depth, column):
            return True
        newline = text.find("\n", newline + 1, end)
    return False


def paragraph_item_column(content: str) -> int:
    """Return the content column of the list item a paragraph line opens, else 0.

    Only a marker that starts a list inside a paragraph counts: a `2.` after
    paragraph text is plain text, and whether it follows text is not known here.
    Markers nested on the same line count as their first marker.
    """

    item = LIST_ITEM_RE.match(content)
    return item.end() if item is not None and interrupts_paragraph(item) else 0


def line_ends_paragraph(line: str, depth: int, column: int) -> bool:
    """Return whether *line* ends a paragraph at blockquote *depth*.

    *column* is the content column of the list item the paragraph opened in, 0
    outside a list item.
    """

    line_depth, content = strip_blockquote_markers(line)
    return (
        line_depth > depth
        or not content.strip()
        or starts_block(content)
        or (line_depth == depth and is_setext_underline(content, column))
        or bool(LIST_ITEM_RE.match(content))
    )


def is_setext_underline(content: str, column: int) -> bool:
    """Return whether *content* underlines the paragraph of an item at *column*.

    An underline is never a lazy line, so inside a list item it has to be
    indented to the item's content column; a line indented less is lazy text.
    """

    indent = len(content) - len(content.lstrip(" "))
    if indent < column:
        return bool(EMPTY_BULLET_RE.match(content))
    return bool(SETEXT_UNDERLINE_RE.match(content[column:]))


def paragraph_break_after(text: str, start: int, depth: int, column: int) -> int:
    """Return the start of the first line after *start* that ends the paragraph.

    ``len(text) + 1`` means the paragraph runs to the end of the text.
    """

    newline = text.find("\n", start)
    while newline >= 0:
        line_start = newline + 1
        line_end = text.find("\n", line_start)
        if line_ends_paragraph(
            text[line_start : len(text) if line_end < 0 else line_end], depth, column
        ):
            return line_start
        newline = line_end
    return len(text) + 1


def markdown_searchable_text(text: str, *, mask_inline_code: bool = False) -> str:
    """Mask non-prose Markdown constructs while preserving string offsets."""

    masked_lines = []
    comment_end = 0
    contexts, _, comment_lines = markdown_line_scan(text)
    openers = CommentOpenerSearch(text)
    for index, (line, (outside_fence, _)) in enumerate(
        zip(text.splitlines(keepends=True), contexts)
    ):
        characters = list(line)
        content_end = len(line.rstrip("\r\n"))
        if not outside_fence:
            mask_text_range(characters, 0, content_end)
            masked_lines.append("".join(characters))
            openers.skip_line(index)
            continue

        if index in comment_lines:
            mask_text_range(characters, comment_lines[index], content_end)
            masked_lines.append("".join(characters))
            openers.skip_line(index)
            continue
        line_start = openers.line_starts[index]
        in_html_comment = comment_end > line_start
        depth, line_content = strip_blockquote_markers(line)
        column = None
        cursor = 0
        while cursor < content_end:
            if in_html_comment:
                end_column = comment_end - line_start
                stop = min(end_column, content_end)
                mask_text_range(characters, cursor, stop)
                cursor = stop
                if end_column <= content_end:
                    in_html_comment = False
                    openers.comment_closed(index, stop)
                continue

            start = openers.find(index, cursor, content_end)
            if start < 0:
                break
            if column is None:
                column = paragraph_item_column(line_content)
            end = openers.comment_end(line_start + start, depth, column)
            if end is None:
                cursor = start + 4
                continue
            comment_end = end
            in_html_comment = True
            cursor = start
        masked_lines.append("".join(characters))
    searchable = "".join(masked_lines)
    return mask_inline_code_spans(searchable) if mask_inline_code else searchable


def is_escaped(text: str, index: int) -> bool:
    backslashes = 0
    index -= 1
    while index >= 0 and text[index] == "\\":
        backslashes += 1
        index -= 1
    return backslashes % 2 == 1


def markdown_link_label_start(text: str, closing_bracket: int) -> Optional[int]:
    """Return the matching unescaped ``[`` on the same line, if present."""

    if is_escaped(text, closing_bracket):
        return None
    nested = 0
    cursor = closing_bracket - 1
    while cursor >= 0 and text[cursor] not in "\r\n":
        if is_escaped(text, cursor):
            cursor -= 1
            continue
        if text[cursor] == "]":
            nested += 1
        elif text[cursor] == "[":
            if nested:
                nested -= 1
            else:
                return cursor
        cursor -= 1
    return None


def markdown_inline_links(text: str) -> List[Tuple[int, str, int]]:
    """Return ``(start, destination, end)`` for valid inline Markdown links."""

    links = []
    search_from = 0
    while True:
        marker = text.find("](", search_from)
        if marker < 0:
            break
        label_start = markdown_link_label_start(text, marker)
        if label_start is None:
            search_from = marker + 2
            continue
        cursor = skip_link_whitespace(text, marker + 2)
        if cursor is None:
            search_from = marker + 2
            continue
        if cursor >= len(text):
            break

        destination: List[str] = []
        link_end: Optional[int] = None
        if text[cursor] == "<":
            cursor += 1
            valid = False
            while cursor < len(text) and text[cursor] not in "\r\n":
                character = text[cursor]
                if character == "\\" and cursor + 1 < len(text):
                    destination.append(text[cursor + 1])
                    cursor += 2
                    continue
                if character == ">":
                    valid = True
                    cursor += 1
                    break
                if character == "<":
                    # An unescaped `<` cannot occur inside `<...>`, so the scan
                    # of a failed destination ends before the next link starts.
                    break
                destination.append(character)
                cursor += 1
            if valid:
                link_end = markdown_inline_link_end(text, cursor)
        else:
            depth = 0
            valid = False
            while cursor < len(text):
                character = text[cursor]
                if character == "\\" and cursor + 1 < len(text):
                    destination.append(text[cursor + 1])
                    cursor += 2
                    continue
                if character == "(":
                    depth += 1
                    if depth > LINK_PARENTHESIS_LIMIT:
                        break
                    destination.append(character)
                    cursor += 1
                    continue
                if character == ")":
                    if depth == 0:
                        valid = True
                        cursor += 1
                        link_end = cursor
                        break
                    depth -= 1
                    destination.append(character)
                    cursor += 1
                    continue
                if character.isspace():
                    # A destination without `<>` never contains a space, so
                    # one inside unbalanced parentheses ends it unsuccessfully.
                    valid = depth == 0
                    break
                destination.append(character)
                cursor += 1
            if valid and link_end is None:
                link_end = markdown_inline_link_end(text, cursor)
        if link_end is not None and destination:
            links.append((label_start, "".join(destination), link_end))
        # A failed link resumes right after its `](`: a later link may sit in
        # the text that the failed destination scan passed over.
        search_from = link_end if link_end is not None else marker + 2
    return links


def skip_link_whitespace(text: str, cursor: int) -> Optional[int]:
    """Skip spaces, tabs and at most one line ending that does not end a paragraph."""

    while cursor < len(text) and text[cursor] in " \t":
        cursor += 1
    if cursor < len(text) and text[cursor] in "\r\n":
        cursor += 2 if text.startswith("\r\n", cursor) else 1
        while cursor < len(text) and text[cursor] in " \t":
            cursor += 1
        if cursor >= len(text) or text[cursor] in "\r\n":
            return None
    return cursor


def markdown_inline_link_end(text: str, cursor: int) -> Optional[int]:
    """Return the offset after an inline link's closing parenthesis."""

    skipped = skip_link_whitespace(text, cursor)
    if skipped is None or skipped >= len(text):
        return None
    cursor = skipped
    if text[cursor] == ")":
        return cursor + 1
    opener = text[cursor]
    closing = {'"': '"', "'": "'", "(": ")"}.get(opener)
    if closing is None:
        return None
    cursor += 1
    while cursor < len(text):
        if text[cursor] == "\\" and cursor + 1 < len(text):
            cursor += 2
            continue
        if text[cursor] in "\r\n":
            following = skip_link_whitespace(text, cursor)
            if following is None:
                return None
            cursor = following
            continue
        if text[cursor] == closing:
            cursor += 1
            break
        cursor += 1
    else:
        return None
    skipped = skip_link_whitespace(text, cursor)
    if skipped is None:
        return None
    return skipped + 1 if skipped < len(text) and text[skipped] == ")" else None


def markdown_link_destinations(text: str) -> List[str]:
    """Extract inline-link destinations, including bracketed and escaped forms."""

    return [destination for _, destination, _ in markdown_inline_links(text)]


def normalize_reference_label(label: str) -> str:
    unescaped = re.sub(r"\\(.)", r"\1", label)
    return " ".join(unescaped.split()).casefold()


def markdown_reference_definitions(text: str) -> List[Tuple[str, str]]:
    """Extract normalized labels and destinations from link definitions.

    *text* is the source Markdown. List items are tracked on it rather than on
    the masked text, where a fence on a list marker line hides that marker.
    """

    definitions = []
    searchable = markdown_searchable_text(text, mask_inline_code=True)
    _, list_widths, comment_lines = markdown_line_scan(text)
    paragraph = False
    quote_depth = 0
    # The content column of a marker that only continued a paragraph.
    text_item: Optional[int] = None
    start = 0
    for index, source_line in enumerate(text.splitlines(keepends=True)):
        source = source_line.splitlines()[0]
        # Masking keeps offsets but blanks line breaks such as `\x0c` inside
        # code, so cut the masked text at the source line breaks.
        line = searchable[start : start + len(source)]
        start += len(source_line)
        width = list_widths.get(index)
        depth, source = strip_blockquote_markers(source)
        if depth > quote_depth:
            # A new blockquote starts its own block, so no paragraph stays open.
            paragraph = False
        quote_depth = depth
        if width is None:
            # Code, fences and raw HTML end a paragraph, except when they open
            # on a marker that CommonMark reads as paragraph text.
            list_item = LIST_ITEM_RE.match(source.expandtabs(4))
            if (
                paragraph
                and list_item is not None
                and not interrupts_paragraph(list_item)
            ):
                text_item = list_item.end()
            else:
                paragraph = False
            continue
        # A definition inside a blockquote or list item still applies to the
        # whole document.
        _, line = strip_blockquote_markers(line)
        if not source.strip():
            paragraph = False
            continue
        if text_item is not None and width >= text_item:
            # CommonMark sees no list item here, so read the line as before.
            width = 0
        else:
            text_item = None
        if width:
            line = line.expandtabs(4)
            source = source.expandtabs(4)[width:]
            list_item = LIST_ITEM_RE.match(line)
            if list_item is not None and list_item.end() == width:
                if paragraph and not interrupts_paragraph(list_item):
                    text_item = width
                    continue
                paragraph = False
            line = line[width:]
        # A definition cannot interrupt a paragraph; it is paragraph text then.
        # A GFM footnote definition is a block and may end an open paragraph.
        footnote = footnote_definition(line)
        definition = None if paragraph else reference_definition(line)
        if definition is not None:
            definitions.append(definition)
        elif footnote:
            # A footnote definition is a block, so the next line starts fresh.
            paragraph = False
        elif (
            not source.strip()
            or index in comment_lines
            or LINE_BLOCK_RE.match(source)
            or (
                not paragraph
                and (
                    source.startswith("    ") or HTML_BLOCK_LONE_TAG_RE.match(source)
                )
            )
        ):
            # Empty items, comment lines, headings, thematic breaks, code and a
            # lone tag that opens an HTML block leave no paragraph open.
            paragraph = False
        else:
            paragraph = True
    return definitions


def interrupts_paragraph(list_item: "re.Match[str]") -> bool:
    """Return whether a list marker match may start a list inside a paragraph.

    Only a bullet or a `1.` item with content can; any other marker line is
    paragraph text.
    """

    start_number = list_item.group(3)
    return (start_number is None or int(start_number) == 1) and bool(
        list_item.string[list_item.end() :].strip()
    )


def footnote_definition(line: str) -> bool:
    """Return whether *line* starts a GFM footnote definition."""

    definition = REFERENCE_DEFINITION_RE.match(line)
    return (
        definition is not None
        and re.match(r"\^\S+\Z", definition.group(1)) is not None
    )


def reference_definition(line: str) -> Optional[Tuple[str, str]]:
    """Return the normalized label and destination one definition line holds."""

    definition = REFERENCE_DEFINITION_RE.match(line)
    if definition is None:
        return None
    if re.match(r"\^\S+\Z", definition.group(1)):  # A GFM footnote, not a link.
        return None
    label = normalize_reference_label(definition.group(1))
    cursor = definition.end()
    destination = []
    if cursor < len(line) and line[cursor] == "<":
        cursor += 1
        while cursor < len(line):
            character = line[cursor]
            if character == "\\" and cursor + 1 < len(line):
                destination.append(line[cursor + 1])
                cursor += 2
                continue
            if character == ">":
                cursor += 1
                break
            destination.append(character)
            cursor += 1
        else:
            return None
    else:
        depth = 0
        while cursor < len(line):
            character = line[cursor]
            if character == "\\" and cursor + 1 < len(line):
                destination.append(line[cursor + 1])
                cursor += 2
                continue
            if character == "(":
                depth += 1
            elif character == ")":
                if depth == 0:
                    destination = []
                    break
                depth -= 1
            elif character.isspace() and depth == 0:
                break
            destination.append(character)
            cursor += 1
        if depth != 0:
            return None
    if destination and REFERENCE_DEFINITION_TAIL_RE.fullmatch(line[cursor:]):
        return label, "".join(destination)
    return None


def markdown_reference_destinations(text: str) -> List[str]:
    """Extract destinations from visible Markdown link reference definitions."""

    return [destination for _, destination in markdown_reference_definitions(text)]


def markdown_reference_links(
    text: str, definitions: dict
) -> List[Tuple[int, str, int]]:
    """Resolve full, collapsed, and shortcut reference-style links."""

    links = []
    search_from = 0
    while True:
        closing = text.find("]", search_from)
        if closing < 0:
            break
        label_start = markdown_link_label_start(text, closing)
        if label_start is None:
            search_from = closing + 1
            continue

        label = text[label_start + 1 : closing]
        link_end = closing + 1
        if link_end < len(text) and text[link_end] == "[":
            cursor = link_end + 1
            reference = []
            while cursor < len(text) and text[cursor] not in "\r\n":
                if text[cursor] == "\\" and cursor + 1 < len(text):
                    reference.extend(text[cursor : cursor + 2])
                    cursor += 2
                    continue
                if text[cursor] == "]":
                    link_end = cursor + 1
                    break
                reference.append(text[cursor])
                cursor += 1
            else:
                search_from = closing + 1
                continue
            label = "".join(reference) or label

        destination = definitions.get(normalize_reference_label(label))
        if destination is not None:
            links.append((label_start, destination, link_end))
        search_from = max(link_end, closing + 1)
    return links


def local_link_path(destination: str) -> Optional[str]:
    """Return the file path for a local Markdown destination, if it has one."""

    try:
        parsed = urlsplit(destination)
    except ValueError:
        return None
    if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
        return None
    return unquote(parsed.path) or None


def marked_section_bounds(
    text: str, marker: str
) -> Tuple[int, int, int, List[str]]:
    """Return heading, marker, and end line indexes for one marked section.

    A stable marker must occur exactly once and directly follow its Markdown
    heading, with only blank lines between them. This keeps translated heading
    text out of the checker contract while making misplaced markers fail closed.
    """
    lines = text.splitlines()
    context = markdown_line_context(text)
    indexes = [
        index
        for index, line in enumerate(lines)
        if line.strip() == marker and all(context[index])
    ]
    if len(indexes) != 1:
        raise ValueError(
            "marker %s must appear exactly once (found %d)" % (marker, len(indexes))
        )

    marker_index = indexes[0]
    heading_index = marker_index - 1
    while heading_index >= 0 and not lines[heading_index].strip():
        heading_index -= 1
    if heading_index < 0:
        raise ValueError("marker %s must follow a Markdown heading" % marker)
    heading = HEADING_RE.match(lines[heading_index])
    if heading is None or not all(context[heading_index]):
        raise ValueError(
            "marker %s must directly follow a Markdown heading" % marker
        )

    level = len(heading.group(1))
    end_index = len(lines)
    for index in range(marker_index + 1, len(lines)):
        following_heading = HEADING_RE.match(lines[index])
        if (
            following_heading
            and all(context[index])
            and len(following_heading.group(1)) <= level
        ):
            end_index = index
            break
    return heading_index, marker_index, end_index, lines


def section_bullets(
    text: str,
    marker: str,
    example_marker: Optional[str] = None,
) -> List[str]:
    """Return complete top-level bullets from a section selected by a marker.

    When ``example_marker`` occurs once inside the section, only a recognized
    English or Korean template-example bullet immediately following it is
    omitted. If an adopter deletes or rewrites the example, the marker must be
    deleted too so a real invariant can never be silently excluded.
    """
    _, marker_index, end_index, lines = marked_section_bounds(text, marker)

    example_index: Optional[int] = None
    if example_marker is not None:
        context = markdown_line_context(text)
        indexes = [
            index
            for index, line in enumerate(lines)
            if line.strip() == example_marker and all(context[index])
        ]
        if len(indexes) > 1:
            raise ValueError(
                "marker %s must appear at most once (found %d)"
                % (example_marker, len(indexes))
            )
        if indexes:
            example_index = indexes[0]
            if not marker_index < example_index < end_index:
                raise ValueError(
                    "marker %s must follow %s inside the same section"
                    % (example_marker, marker)
                )

    context = markdown_line_context(text)
    entries: List[Tuple[int, str]] = []
    current: Optional[List[str]] = None
    current_index: Optional[int] = None
    bullet_indent: Optional[int] = None
    for index in range(marker_index + 1, end_index):
        if not all(context[index]):
            continue
        line = lines[index]
        stripped = line.strip()
        bullet_match = re.match(r"^( {0,3})(?:[-+*]|\d{1,9}[.)])\s+", line)
        if bullet_match is not None and bullet_indent is None:
            bullet_indent = len(bullet_match.group(1))
        if (
            bullet_match is not None
            and bullet_indent is not None
            and len(bullet_match.group(1)) <= bullet_indent
        ):
            if current is not None and current_index is not None:
                entries.append((current_index, "\n".join(current)))
            current = [stripped]
            current_index = index
            bullet_indent = len(bullet_match.group(1))
            continue
        indent = len(line) - len(line.lstrip(" "))
        if current is not None and stripped and indent > (bullet_indent or 0):
            current.append(stripped)
    if current is not None and current_index is not None:
        entries.append((current_index, "\n".join(current)))

    if example_index is not None:
        next_content = example_index + 1
        while next_content < end_index and not lines[next_content].strip():
            next_content += 1
        entries_by_index = {index: body for index, body in entries}
        example_body = entries_by_index.get(next_content)
        if example_body is None:
            raise ValueError(
                "marker %s must immediately precede a top-level bullet"
                % example_marker
            )
        if not example_body.startswith(PROJECT_INVARIANT_EXAMPLE_PREFIXES):
            raise ValueError(
                "marker %s must immediately precede an English or Korean "
                "template example bullet" % example_marker
            )
        entries = [entry for entry in entries if entry[0] != next_content]

    return [body for _, body in entries]


def numbered_headings(path: Path) -> set:
    numbers = set()
    text = read_text(path)
    for line, context in zip(text.splitlines(), markdown_line_context(text)):
        if not all(context):
            continue
        match = HEADING_NUM_RE.match(line)
        if match:
            numbers.add(match.group(1))
    return numbers


def named_doc_files(errors: Optional[List[str]] = None) -> List[Path]:
    """Return docs/*.md and docs/template/*.md, the files names may point to.

    Copy templates under docs/template/changes/ are left out: `SPEC §3` means
    the SPEC of the change being discussed, never the blank form.
    """
    files: List[Path] = []
    for folder in (ROOT / "docs", ROOT / TEMPLATE_DIR):
        for path in sorted(folder.glob("*.md")):
            if not is_inside_root(path):
                message = "Markdown source escapes artifact root: %s" % rel(path)
                if errors is not None and message not in errors:
                    errors.append(message)
                continue
            if path.is_file():
                files.append(path)
    return files


def resolve_doc_name(candidates: List[Path]):
    """Return one file, a tuple when ambiguous, or None when nothing matches."""
    if not candidates:
        return None
    return candidates[0] if len(candidates) == 1 else tuple(candidates)


def doc_short_names(errors: Optional[List[str]] = None) -> dict:
    """Collect short document names for references such as `PROJECT §8`.

    A short name shared by several files maps to the tuple of those files so a
    symbolic reference cannot silently resolve to an arbitrary one of them.
    """
    candidates: dict = {}
    for path in named_doc_files(errors):
        candidates.setdefault(re.sub(r"^\d+-", "", path.stem), []).append(path)
    return {name: resolve_doc_name(paths) for name, paths in candidates.items()}


def history_cuts(errors: List[str]) -> dict:
    """Return where marked release history starts per file; refs after it are skipped."""
    cuts: dict = {}
    for relative in (HISTORY_PATH, *HISTORY_TRANSLATIONS):
        path = ROOT / relative
        if not is_file_inside_root(path):
            continue
        text = read_text(path)
        try:
            heading_index, _, _, _ = marked_section_bounds(text, RELEASE_HISTORY_MARKER)
        except ValueError as error:
            errors.append("%s: %s" % (relative, error))
            continue
        lines = text.splitlines(keepends=True)
        cuts[path] = sum(len(line) for line in lines[:heading_index])
    return cuts


def normalize_license_text(data: bytes) -> Optional[str]:
    """Return license text with line endings and trailing spaces normalized."""

    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None
    return "\n".join(line.rstrip() for line in text.splitlines()).strip("\n") + "\n"


def is_template_license(path: Path) -> bool:
    try:
        text = normalize_license_text(path.read_bytes())
    except OSError:
        return False
    return (
        text is not None
        and hashlib.sha256(text.encode("utf-8")).hexdigest() == TEMPLATE_LICENSE_SHA256
    )


def is_same_file(first: Path, second: Path) -> bool:
    try:
        return first.samefile(second)
    except OSError:
        return False


def other_license_files(license_path: Path) -> List[str]:
    found = []
    for folder in LICENSE_SCAN_FOLDERS:
        directory = ROOT / folder if folder else ROOT
        if not (is_inside_root(directory) and directory.is_dir()):
            continue
        for entry in sorted(directory.iterdir()):
            if (
                LICENSE_NAME_RE.match(entry.name)
                and is_file_inside_root(entry)
                and not is_same_file(entry, license_path)
            ):
                found.append(rel(entry))
    return found


def check_license(errors: List[str], notes: List[str]) -> None:
    """Report a root LICENSE that is still the template's own license notice."""

    license_path = ROOT / LICENSE_PATH
    if not (is_file_inside_root(license_path) and is_template_license(license_path)):
        return
    others = other_license_files(license_path)
    if others:
        errors.append(
            "LICENSE is still the template's own license notice, and the repository "
            "also has other license files: %s. Replace LICENSE with the project "
            "license, or delete it if the project does not use it." % ", ".join(others)
        )
    elif not ALLOW_TEMPLATE_LICENSE:
        notes.append(
            "Warning: LICENSE is still the template's own license notice. Replace it "
            "with the project license, or delete it if the project does not use it."
        )


def check_section_refs(errors: List[str], notes: List[str]) -> None:
    """Validate section refs that name a document, such as `REVIEW.md §6`.

    Same-file references such as `§4` do not identify their target document and
    are therefore not checked.
    """
    names = doc_short_names(errors)
    named_files = named_doc_files()
    cuts = history_cuts(errors)
    headings: dict = {}
    broken: List[str] = []
    checked = 0

    for md in md_files(errors):
        text = read_text(md)
        if md in NON_UTF8_FILES:  # Garbled text would add misleading errors.
            continue
        searchable = markdown_searchable_text(text)
        searchable_without_inline_code = markdown_searchable_text(
            text, mask_inline_code=True
        )
        limit = cuts.get(md, len(text))
        references: List[Tuple[str, str, str]] = []
        definitions = {}
        for label, destination in markdown_reference_definitions(text):
            definitions.setdefault(label, destination)
        code_spans = inline_code_spans(searchable)
        links = markdown_inline_links(searchable_without_inline_code)
        links.extend(
            markdown_reference_links(searchable_without_inline_code, definitions)
        )
        for start, destination, end in links:
            if start >= limit:
                continue
            local_ref = local_link_path(destination)
            if local_ref is None or not local_ref.endswith(".md"):
                continue
            section = SECTION_AFTER_LINK_RE.match(
                searchable_without_inline_code, end
            )
            if section is not None:
                references.append((destination, section.group(1), "path"))

        # A path in backticks is a reference only as a whole code span: inside a
        # longer span it is example text.
        for start, end in code_spans:
            if start >= limit:
                continue
            span = CODE_SPAN_PATH_RE.fullmatch(searchable, start, end)
            section = SECTION_AFTER_LINK_RE.match(searchable, end) if span else None
            if section is not None:
                references.append((span.group(2), section.group(1), "path"))

        for regex, kind, search_text in (
            (SECTION_FILENAME_RE, "filename", searchable_without_inline_code),
            (SECTION_NAME_RE, "name", searchable_without_inline_code),
        ):
            for match in regex.finditer(search_text):
                if match.start() >= limit:
                    continue
                ref, group = match.group(1), match.group(2)
                references.append((ref, group, kind))

        for ref, group, kind in references:
            if kind == "name":
                short_name = ref[:-3] if ref.endswith(".md") else ref
                target = names.get(short_name)
            else:
                local_ref = local_link_path(ref)
                if local_ref is None:
                    continue
                target = next(
                    (
                        candidate
                        for candidate in (md.parent / local_ref, ROOT / local_ref)
                        if is_file_inside_root(candidate)
                    ),
                    None,
                )
                if target is None and kind == "filename":
                    # A numbered name such as `00-PROJECT.md` only matches a file
                    # of that exact name, so a renamed document (`01-DESIGN.md`
                    # became `docs/template/DESIGN.md`) is reported, not guessed.
                    filename = Path(local_ref).name
                    if re.match(r"^\d+-", filename):
                        target = resolve_doc_name(
                            [path for path in named_files if path.name == filename]
                        )
                    else:
                        target = names.get(Path(local_ref).stem)
            if isinstance(target, tuple):
                broken.append(
                    "%s: %s %s (ambiguous document name: %s; use a file name or path)"
                    % (rel(md), ref, group, ", ".join(rel(path) for path in target))
                )
                continue
            if target is None:
                if kind in {"path", "filename"}:
                    broken.append(
                        "%s: %s %s (document target does not exist)"
                        % (rel(md), ref, group)
                    )
                continue
            target = target.resolve()
            if target not in headings:
                headings[target] = numbered_headings(target)
            for number in SECTION_NUMBER_RE.findall(group):
                checked += 1
                if number not in headings[target]:
                    broken.append(
                        "%s: %s §%s (section does not exist in %s)"
                        % (rel(md), ref, number, rel(target))
                    )

    if broken:
        errors.append("Section-number references do not match actual headings:")
        errors.extend("  %s" % item for item in sorted(set(broken)))
    else:
        notes.append("Section-number references: checked %d; no mismatches" % checked)


def check_invariants(errors: List[str], notes: List[str]) -> None:
    copy_file = ROOT / INVARIANT_COPY
    if not optional_file_present(copy_file, INVARIANT_COPY, errors):
        if not path_entry_exists(copy_file):
            notes.append("BUGBOT.md omitted (allowed)")
        return

    source_file = ROOT / INVARIANT_SOURCE
    if not is_file_inside_root(source_file):
        errors.append(
            "Cannot compare invariants because %s is missing" % INVARIANT_SOURCE
        )
        return

    try:
        source = section_bullets(
            read_text(source_file),
            PROJECT_INVARIANTS_MARKER,
            PROJECT_INVARIANT_EXAMPLE_MARKER,
        )
    except ValueError as error:
        errors.append("%s: %s" % (INVARIANT_SOURCE, error))
        source = None
    try:
        copy = section_bullets(
            read_text(copy_file), PROJECT_INVARIANTS_MARKER
        )
    except ValueError as error:
        errors.append("%s: %s" % (INVARIANT_COPY, error))
        copy = None
    if source is None or copy is None:
        return

    if source == copy:
        notes.append("Invariant lists match: %d items" % len(source))
        return

    errors.append("Invariant lists differ: %s ↔ %s" % (INVARIANT_SOURCE, INVARIANT_COPY))
    for item in source:
        if item not in copy:
            errors.append("  Only in %s: %s" % (INVARIANT_SOURCE, item))
    for item in copy:
        if item not in source:
            errors.append("  Only in %s: %s" % (INVARIANT_COPY, item))


def read_template_versions(path: Path) -> List[str]:
    if not is_file_inside_root(path):
        return []
    text = read_text(path)
    return VERSION_RE.findall(markdown_searchable_text(text, mask_inline_code=True))


def read_template_version(path: Path) -> Optional[str]:
    versions = read_template_versions(path)
    return versions[0] if len(versions) == 1 else None


def require_template_version(path: Path, label: str, errors: List[str]) -> Optional[str]:
    versions = read_template_versions(path)
    if len(versions) != 1:
        errors.append(
            "Template version must appear exactly once in %s (found %d)"
            % (label, len(versions))
        )
        return None
    return versions[0]


def check_versions(errors: List[str], notes: List[str]) -> None:
    guide = ROOT / TEMPLATE_DIR / "TEMPLATE_GUIDE.md"
    docs_guide = ROOT / TEMPLATE_DIR / "DOCS_GUIDE.md"
    v2 = require_template_version(
        docs_guide, TEMPLATE_DIR + "/DOCS_GUIDE.md", errors
    )

    # TEMPLATE_GUIDE.md may be deleted after adoption. An existing invalid
    # entry is an error, not an allowed omission.
    if not path_entry_exists(guide):
        notes.append(
            "TEMPLATE_GUIDE.md omitted (allowed): checking version only in "
            "DOCS_GUIDE.md"
        )
        if v2:
            notes.append("Template version: %s" % v2)
        return
    if not optional_file_present(guide, TEMPLATE_DIR + "/TEMPLATE_GUIDE.md", errors):
        return

    v1 = require_template_version(
        guide, TEMPLATE_DIR + "/TEMPLATE_GUIDE.md", errors
    )
    if v1 and v2 and v1 != v2:
        errors.append(
            "Template versions differ: TEMPLATE_GUIDE=%s, DOCS_GUIDE=%s"
            % (v1, v2)
        )
    elif v1 and v2:
        notes.append("Template versions match: %s" % v1)
        history_path = ROOT / HISTORY_PATH
        if not is_file_inside_root(history_path):
            errors.append(
                "Release history source is missing or unsafe: %s" % HISTORY_PATH
            )
            return
        history = read_text(history_path)
        try:
            _, marker_index, end_index, _ = marked_section_bounds(
                history, RELEASE_HISTORY_MARKER
            )
        except ValueError as error:
            errors.append("%s: %s" % (HISTORY_PATH, error))
            return
        searchable_lines = markdown_searchable_text(history).splitlines()
        release_history = "\n".join(
            searchable_lines[marker_index + 1 : end_index]
        )
        version_heading = re.compile(
            r"^[ ]{0,3}#{2,3}\s+(?:v?%s|\[v?%s\]\([^\r\n)]+\))(?:\s|$)"
            % (re.escape(v1), re.escape(v1)),
            re.MULTILINE | re.IGNORECASE,
        )
        if version_heading.search(release_history) is None:
            errors.append(
                "Current version is absent from %s history: %s" % (HISTORY_PATH, v1)
            )
        else:
            notes.append("Current version is present in revision history: %s" % v1)


def _run_checks() -> int:
    if not is_file_inside_root(ROOT / "AGENTS.md"):
        sys.stderr.write("AGENTS.md was not found at the artifact root: %s\n" % ROOT)
        return 2
    errors: List[str] = []
    notes: List[str] = []
    check_relative_links(errors, notes)
    check_skill_copies(errors, notes)
    check_skill_configs(errors, notes)
    check_imports(errors, notes)
    check_invariants(errors, notes)
    check_section_refs(errors, notes)
    check_versions(errors, notes)
    check_license(errors, notes)
    errors[:0] = [
        "%s is not UTF-8 text (first invalid byte at offset %d)" % (rel(path), offset)
        for path, offset in sorted(NON_UTF8_FILES.items())
    ] + [
        "%s cannot be read: %s" % (rel(path), reason)
        for path, reason in sorted(UNREADABLE_FILES.items())
    ]
    notes += [
        "Not scanned: %s (%s)" % item for item in sorted(SKIPPED_PATHS.items())
    ]
    for line in notes:
        sys.stdout.write(line + "\n")
    if errors:
        sys.stderr.write("FAILED:\n")
        for line in errors:
            sys.stderr.write(line + "\n")
        return 1
    sys.stdout.write("All checks passed\n")
    return 0


def excluded_path(value: str) -> Optional[str]:
    """Return a root-relative exclusion in POSIX form, or None if it is not one."""

    path = Path(value)
    if not path.parts or path.anchor or ".." in path.parts:
        return None
    return path.as_posix()


def run_checks(
    root: Path = DEFAULT_ROOT,
    *,
    excluded_top_level: Sequence[str] = (),
    excluded_paths: Sequence[str] = (),
    allow_template_license: bool = False,
) -> int:
    """Run checks at ``root`` with optional source-repository exclusions.

    ``excluded_top_level`` is an internal integration hook for a maintainer
    wrapper. It excludes only matching first path components from recursive
    Markdown discovery; fixed contract paths such as ``docs/REVIEW.md`` remain
    checked. ``excluded_paths`` (``--exclude``) does the same for any path below
    the root. ``allow_template_license`` drops only the warning for a root
    LICENSE that is the template's own notice, for the template's source
    repository. The public CLI exposes only ``excluded_paths``.
    """
    for name in excluded_top_level:
        if not name or Path(name).parts != (name,) or name in {".", ".."}:
            raise ValueError(
                "excluded_top_level entries must be single relative path names: %r"
                % name
            )
    exclusions = set(excluded_top_level)
    for value in excluded_paths:
        path = excluded_path(value)
        if path is None:
            raise ValueError("excluded_paths entries must stay inside the root: %r" % value)
        exclusions.add(path)

    global ROOT, EXCLUDED_PATHS, ALLOW_TEMPLATE_LICENSE
    previous_root = ROOT
    previous_exclusions = EXCLUDED_PATHS
    previous_allow_license = ALLOW_TEMPLATE_LICENSE
    ROOT = root.expanduser().resolve()
    EXCLUDED_PATHS = frozenset(exclusions)
    ALLOW_TEMPLATE_LICENSE = allow_template_license
    NON_UTF8_FILES.clear()
    UNREADABLE_FILES.clear()
    SKIPPED_PATHS.clear()
    try:
        return _run_checks()
    finally:
        ROOT = previous_root
        EXCLUDED_PATHS = previous_exclusions
        ALLOW_TEMPLATE_LICENSE = previous_allow_license


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check one materialized coding-agent documentation template."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="materialized artifact root (default: inferred from this script)",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="PATH",
        help="root-relative folder or Markdown file to leave out of the Markdown "
        "scan; repeatable",
    )
    args = parser.parse_args(argv)
    for value in args.exclude:
        if excluded_path(value) is None:
            parser.error("--exclude needs a path inside the root: %r" % value)
    return run_checks(args.root, excluded_paths=args.exclude)


if __name__ == "__main__":
    sys.exit(main())
