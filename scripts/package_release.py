#!/usr/bin/env python3
"""Build deterministic locale archives and their release metadata."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

import check_locales
import export_template


ROOT = Path(__file__).resolve().parent.parent
INSTALLER_PATH = Path("scripts/installer.py")
SCHEMA_VERSION = 3
# Same limit as ARCHIVE_MAX_BYTES in installer.py.
ARCHIVE_MAX_BYTES = 64 * 1024 * 1024
ARCHIVE_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
ARCHIVE_TIMESTAMP_TEXT = "1980-01-01T00:00:00Z"
FILE_MODE = 0o644
COMPRESSION = "stored"
COMMIT_RE = re.compile(r"[0-9a-f]{40}")
REPOSITORY_RE = re.compile(
    r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9])?/"
    r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9])?"
)
TEMPLATE_VERSION_RE = re.compile(
    r"^\s*-\s*\*\*Template version:\*\*\s*(\S+)", re.MULTILINE
)


class ReleaseError(ValueError):
    """Raised when release inputs or generated assets violate the contract."""


@dataclass(frozen=True)
class ReleaseArtifacts:
    """Complete deterministic output of one packaging run."""

    files: Mapping[str, bytes]
    manifest: Mapping[str, Any]


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _validated_version(value: str) -> str:
    if not check_locales._is_semver(value):
        raise ReleaseError("version must be full SemVer without a leading v prefix")
    return value


def _validated_commit(value: str) -> str:
    if COMMIT_RE.fullmatch(value) is None:
        raise ReleaseError("source commit must be 40 lowercase hexadecimal characters")
    return value


def _validated_repository(value: str) -> str:
    if REPOSITORY_RE.fullmatch(value) is None:
        raise ReleaseError("repository must be a normalized OWNER/NAME slug")
    return value


def verify_source_revision(repository_root: Path, source_commit: str) -> None:
    """Require an exact clean Git checkout for the declared source commit."""

    repository_root = Path(repository_root).resolve()
    source_commit = _validated_commit(source_commit)
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=repository_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            check=True,
        ).stdout.strip()
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repository_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            check=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"],
            cwd=repository_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            check=True,
        ).stdout
        index_entries = subprocess.run(
            ["git", "ls-files", "-v", "-z"],
            cwd=repository_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ReleaseError("cannot verify source Git revision: %s" % exc) from exc
    if Path(top).resolve() != repository_root:
        raise ReleaseError("source root must be the Git repository root")
    if head != source_commit:
        raise ReleaseError(
            "source commit %s does not match checkout HEAD %s"
            % (source_commit, head)
        )
    if status:
        raise ReleaseError("source checkout must be clean before packaging")
    # git status does not report assume-unchanged (lowercase tag) or
    # skip-worktree (S) paths, so their working-tree bytes are unverified.
    hidden = sorted(
        entry[2:]
        for entry in index_entries.split("\0")
        if entry and (entry[0].islower() or entry[0] == "S")
    )
    if hidden:
        raise ReleaseError(
            "source checkout hides tracked paths from git status "
            "(assume-unchanged or skip-worktree): %s" % ", ".join(hidden)
        )


def _installer_bytes(repository_root: Path) -> bytes:
    path = repository_root / INSTALLER_PATH
    candidate = repository_root
    has_symlink = False
    for part in INSTALLER_PATH.parts:
        candidate = candidate / part
        if candidate.is_symlink():
            has_symlink = True
            break
    if has_symlink or not path.is_file():
        raise ReleaseError("installer must be a regular non-symlink file")
    try:
        data = path.read_bytes()
        data.decode("utf-8")
    except (OSError, UnicodeError) as exc:
        raise ReleaseError("installer must be readable UTF-8: %s" % exc) from exc
    if not data or b"\r" in data or not data.endswith(b"\n"):
        raise ReleaseError("installer must be non-empty UTF-8 with LF and a final newline")
    return data


def _artifact_members(root: Path) -> tuple[tuple[str, bytes], ...]:
    members = []
    paths = (
        (path.relative_to(root).as_posix(), path)
        for path in root.rglob("*")
        if path.is_file()
    )
    for relative, path in sorted(paths, key=lambda item: item[0]):
        if path.is_symlink():
            raise ReleaseError("artifact must not contain symlinks")
        members.append((relative, path.read_bytes()))
    return tuple(members)


def _verify_artifact_version(root: Path, locale: str, version: str) -> None:
    for relative in ("docs/template/TEMPLATE_GUIDE.md", "docs/template/DOCS_GUIDE.md"):
        path = root / relative
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise ReleaseError(
                "%s artifact cannot read %s: %s" % (locale, relative, exc)
            ) from exc
        match = TEMPLATE_VERSION_RE.search(text)
        if match is None:
            raise ReleaseError(
                "%s artifact has no Template version in %s" % (locale, relative)
            )
        if match.group(1) != version:
            raise ReleaseError(
                "%s artifact Template version %s does not match release version %s"
                % (locale, match.group(1), version)
            )


def _zip_bytes(members: tuple[tuple[str, bytes], ...]) -> bytes:
    output = io.BytesIO()
    with zipfile.ZipFile(output, mode="w", compression=zipfile.ZIP_STORED) as archive:
        for path, data in members:
            info = zipfile.ZipInfo(path, date_time=ARCHIVE_TIMESTAMP)
            info.create_system = 3
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = (stat.S_IFREG | FILE_MODE) << 16
            archive.writestr(info, data)
    return output.getvalue()


SKILLS = ("bugfix", "design-docs", "pr-review", "project-analysis", "refactor", "review-round")
APP_SKILLS = tuple(sorted((*SKILLS, *check_locales.OPTIONAL_SKILLS)))
APP_ICON = (b'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
            b'<rect width="96" height="96" rx="22" fill="#047857"/>'
            b'<path d="M25 28h46v40H25z M34 39h28 M34 48h28 M34 57h20" '
            b'fill="none" stroke="#fff" stroke-width="4"/></svg>\n')


def _app_skill_description(data: bytes, skill: str) -> str:
    """Check the front matter that both apps receive unchanged and return its description."""

    try:
        text = data.decode("utf-8")
    except UnicodeError as exc:
        raise ReleaseError("skill is not UTF-8: %s" % skill) from exc
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        raise ReleaseError("invalid skill front matter: %s" % skill)
    fields = {}
    for line in parts[1].splitlines(keepends=True):
        match = re.fullmatch(r"([a-z-]+): ([^\n]+)\n", line)
        if not match or match.group(1) in fields:
            raise ReleaseError("unsupported skill front matter: %s" % skill)
        key, value = match.groups()
        if key not in {"name", "description", "license", "compatibility", "metadata", "allowed-tools", "argument-hint", "disable-model-invocation"}:
            raise ReleaseError("unexpected skill front matter key: %s" % key)
        fields[key] = value
    if fields.get("name") != skill or not fields.get("description"):
        raise ReleaseError("skill name or description is invalid: %s" % skill)
    return fields["description"]


def _optional_skill_members(
    repository_root: Path, locale: str
) -> tuple[tuple[str, bytes], ...]:
    """Read the app-only skills as members laid out like the artifact's skills."""

    source = repository_root / check_locales.OPTIONAL_SKILLS_ROOT / locale
    return tuple(
        (".agents/skills/" + path, (source / path).read_bytes())
        for path in check_locales.optional_skill_paths()
    )


def _app_skill_files(
    members: tuple[tuple[str, bytes], ...], app: str
) -> dict[str, dict[str, bytes]]:
    """Return each skill's plugin-relative files, read from the shared source folder."""

    skills: dict[str, dict[str, bytes]] = {}
    for path, data in members:
        parts = path.split("/", 3)
        if parts[:2] != [".agents", "skills"] or len(parts) != 4:
            continue
        # agents/openai.yaml is Codex metadata that Claude does not read.
        if app == "claude" and parts[3].startswith("agents/"):
            continue
        skills.setdefault(parts[2], {})["skills/%s/%s" % (parts[2], parts[3])] = data
    if set(skills) != set(APP_SKILLS):
        raise ReleaseError(
            "app bundle skills differ from the source skills: %s"
            % ", ".join(sorted(set(skills) ^ set(APP_SKILLS)))
        )
    for skill, files in skills.items():
        prefix = "skills/%s/" % skill
        if prefix + "SKILL.md" not in files or not any(
            path.startswith(prefix + "references/") for path in files
        ):
            raise ReleaseError("skill or reference missing: %s" % skill)
    return skills


def _app_bundle(members: tuple[tuple[str, bytes], ...], locale: str, app: str,
                version: str, repository: str, license_data: bytes) -> bytes:
    output = {}
    for skill, files in _app_skill_files(members, app).items():
        description = _app_skill_description(files["skills/%s/SKILL.md" % skill], skill)
        homepage = "https://github.com/" + repository
        base = {"name": "coding-agent-%s-%s" % (skill, locale.lower()), "version": version,
                "description": description, "author": {"name": "Chae Sangwon"},
                "homepage": homepage, "repository": homepage, "license": "MIT"}
        if app == "claude":
            manifests = {".claude-plugin/plugin.json": base}
        else:
            interface = {"displayName": skill, "shortDescription": skill,
                         "longDescription": description, "developerName": "Chae Sangwon",
                         "category": "Developer Tools", "capabilities": ["Skills"],
                         "websiteURL": homepage,
                         "brandColor": "#047857", "composerIcon": "./assets/icon.svg",
                         "logo": "./assets/icon.svg"}
            manifests = {
                ".codex-plugin/plugin.json": dict(base, skills="./skills/", interface=interface),
                "plugin.json": dict(base, **{"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
                                             "extensions": {"com.openai": {"interface": interface}}}),
            }
            files["assets/icon.svg"] = APP_ICON
        for path, value in manifests.items():
            files[path] = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        files["LICENSE"] = license_data
        output[skill + ".zip"] = _zip_bytes(tuple(sorted(files.items())))
    if locale == "ko":
        readme = ("# 앱용 스킬\n\n이 ZIP을 풀고 그 안의 원하는 스킬 ZIP을 앱에 각각 등록하세요. 이 묶음 ZIP을 그대로 올리지 마세요. "
                  "같은 스킬을 이미 등록했다면 이전 것을 앱에서 제거하세요. `design-docs`는 `change-design`의 새 이름이므로 "
                  "`design-docs`를 등록한 뒤 이전 `change-design`을 제거하세요. 새 스킬은 `docs/template/DESIGN_DOCS_GUIDE.md`를 읽으므로, `docs/template/DESIGN.md`를 쓰는 이전 판 저장소가 남아 있으면 먼저 그 저장소를 새 판으로 올리세요. 등록한 뒤 앱에서 스킬이 보이는지, "
                  "스킬이 `references/` 파일을 읽는지 확인하세요.\n\n"
                  "기본 스킬의 파일은 CLI용과 같습니다. 앱이 명시적 호출 제한을 강제하는지는 확인되지 않았고, "
                  "자연어 지침만으로는 자동 실행을 막을 수 없습니다. 리뷰 게시 등 외부 변경에 주의하세요. "
                  "저장소·도구 접근이 없으면 해당 작업을 중단하세요.\n")
    else:
        readme = ("# App skills\n\nExtract this archive and upload the individual skill ZIPs you need; do not upload this bundle itself. "
                  "If the same skill is already registered, remove the old one in the app. `design-docs` is the new name of `change-design`, "
                  "so register `design-docs` and then remove the old `change-design`. The new skill reads `docs/template/DESIGN_DOCS_GUIDE.md`, so if a repository still uses `docs/template/DESIGN.md` from an earlier version, upgrade that repository first. After registration, check that the app "
                  "lists the skill and that the skill reads its `references/` files.\n\n"
                  "The files of the bundled skills match the CLI copies. Whether apps enforce explicit invocation is unconfirmed, and "
                  "natural-language instructions cannot prevent automatic invocation; take care with external actions such as "
                  "posting reviews. Stop when repository or tool access is unavailable.\n")
    bundled = ", ".join("`%s`" % skill for skill in SKILLS)
    optional = ", ".join("`%s`" % skill for skill in sorted(check_locales.OPTIONAL_SKILLS))
    tool, folder = (("Claude Code", "~/.claude/skills/") if app == "claude"
                    else ("Codex", "~/.agents/skills/"))
    if locale == "ko":
        readme += ("\n## 들어 있는 스킬\n\n- 기본 스킬: %s. 프로젝트 템플릿에도 들어 있습니다.\n"
                   "- 선택 스킬: %s. 이 묶음에만 있습니다. 템플릿을 적용하지 않은 저장소에서도 쓸 수 있습니다.\n\n"
                   "## 등록 방법\n\n"
                   "앱 대신 %s에서 쓰려면 스킬 ZIP을 풀고 `skills/` 안의 스킬 폴더를 `%s`에 복사하세요. "
                   "공식 문서(2026-12-29 확인)에 있는 개인 스킬 경로이며, 이 경로로 설치하는 시험은 하지 않았습니다. "
                   "같은 이름의 폴더가 있으면 덮어쓰기 전에 내용을 확인하세요. "
                   "이 도구가 읽는 저장소의 스킬 폴더에 기본 스킬이 이미 있으면 선택 스킬만 복사하고, `--skills`로 기본 스킬을 빼고 설치했으면 기본 스킬도 복사하세요. "
                   "둘 다 두면 개인 경로의 스킬이 프로젝트 사본 대신 쓰이거나 두 번 표시될 수 있습니다.\n" % (bundled, optional, tool, folder))
    else:
        readme += ("\n## Included skills\n\n- Bundled skills: %s. The project template also contains them.\n"
                   "- Optional skills: %s. Only this bundle contains them. They also work in repositories that have not adopted the template.\n\n"
                   "## Registration\n\n"
                   "To use a skill in %s instead of the app, extract its ZIP and copy the skill folder inside `skills/` to `%s`. "
                   "This is the personal skill path in the official documentation (checked on 2026-12-29); installing through it has not been tested. "
                   "If a folder with the same name exists, check its contents before overwriting it. "
                   "If the repository skill folder that this tool reads already contains the bundled skills, copy only the optional ones; if they were left out at installation with `--skills`, copy the bundled ones too. "
                   "When both exist, the skill in the personal path can be used instead of the project copy or be listed twice.\n" % (bundled, optional, tool, folder))
    if app == "chatgpt":
        readme += ("\nChatGPT: 웹 Admin console → Plugins → Add → Upload plugin. 권한이 필요할 수 있습니다. 확인한 범위: 2026-12-11에 개인 계정의 Plugin Creator로 같은 형식의 시험본을 비공개 등록했습니다. 이 메뉴 경로와 대화에서의 동작은 확인하지 않았습니다.\n" if locale == "ko" else
                   "\nChatGPT: web Admin console → Plugins → Add → Upload plugin; upload permission may be required. Verified so far: test builds in this format were registered privately on 2026-12-11 with Plugin Creator on a personal account. This menu path and behavior in chats are unverified.\n")
        readme += "https://help.openai.com/en/articles/20001256-plugins-in-chatgpt\n"
    else:
        readme += ("\nClaude: claude.ai/plugins → Add → Upload plugin. 이미 등록한 스킬이 있어도 그 항목의 새 버전 업로드를 쓰지 말고 새로 추가한 뒤 이전 것을 제거하세요. 새 버전 업로드가 `Plugin failed validation` 오류로 실패한 사례가 있습니다(2026-12-27). 실행 기능과 업로드 권한을 확인하세요. 계정 설정에 따라 Claude Code에 동기화될 수 있습니다. 확인한 범위: `claude plugin validate`의 형식 검사와, 2026-12-24에 Claude 앱에서 같은 형식의 `change-design` ZIP을 등록해 파일 목록을 본 것까지입니다. 대화에서의 동작과 자동 호출 제한은 확인하지 않았습니다.\n" if locale == "ko" else
                   "\nClaude: claude.ai/plugins → Add → Upload plugin. If the skill is already registered, do not upload this ZIP as a new version of that item; add it as a new one, then remove the old one. A new-version upload has failed with `Plugin failed validation` (2026-12-27). Check code execution and upload permissions. The skill may sync to Claude Code depending on account settings. Verified so far: the format check of `claude plugin validate`, and on 2026-12-24 a `change-design` ZIP in this format was registered in the Claude app and its file list was viewed. Behavior in chats and the limit on automatic invocation are unverified.\n")
        readme += "https://support.claude.com/en/articles/12512180-use-skills-in-claude\n"
    output["README.md"] = readme.encode("utf-8")
    return _zip_bytes(tuple(sorted(output.items())))


def _verified_zip(data: bytes, expected: set[str]) -> dict[str, bytes]:
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            infos = archive.infolist()
            names = [info.filename for info in infos]
            if len(names) != len(set(names)) or set(names) != expected:
                raise ReleaseError("app archive member inventory differs")
            result = {}
            for info in infos:
                if (info.compress_type != zipfile.ZIP_STORED or info.date_time != ARCHIVE_TIMESTAMP
                        or info.external_attr >> 16 != (stat.S_IFREG | FILE_MODE)
                        or info.file_size > ARCHIVE_MAX_BYTES):
                    raise ReleaseError("app archive member metadata is invalid: %s" % info.filename)
                result[info.filename] = archive.read(info)
            return result
    except (zipfile.BadZipFile, OSError, RuntimeError) as exc:
        raise ReleaseError("invalid app archive: %s" % exc) from exc


def _validate_app_bundle(data: bytes, members: tuple[tuple[str, bytes], ...], app: str,
                         license_data: bytes) -> None:
    # installer.py refuses a release whose app bundle is larger than this.
    if len(data) > ARCHIVE_MAX_BYTES:
        raise ReleaseError("app bundle is too large to install: %d bytes" % len(data))
    outer = _verified_zip(data, {"README.md", *(skill + ".zip" for skill in APP_SKILLS)})
    if not outer["README.md"]:
        raise ReleaseError("app bundle README is empty")
    manifests = {
        "claude": {".claude-plugin/plugin.json"},
        "chatgpt": {"plugin.json", ".codex-plugin/plugin.json"},
    }[app]
    extra = manifests | ({"assets/icon.svg"} if app == "chatgpt" else set())
    for skill, source in _app_skill_files(members, app).items():
        expected = dict(source, LICENSE=license_data)
        inner = _verified_zip(outer[skill + ".zip"], set(expected) | extra)
        for name, contents in expected.items():
            if inner[name] != contents:
                raise ReleaseError("app archive content differs: %s" % name)
        if len({json.loads(inner[name])["name"] for name in manifests}) != 1:
            raise ReleaseError("app plugin manifests disagree: %s" % skill)


def _member_records(
    members: tuple[tuple[str, bytes], ...], policies: Mapping[str, str]
) -> list[dict[str, Any]]:
    missing = sorted(path for path, _ in members if path not in policies)
    if missing:
        raise ReleaseError("artifact paths have no adoption policy: %s" % ", ".join(missing))
    return [
        {
            "path": path,
            "sha256": _sha256(data),
            "bytes": len(data),
            "mode": FILE_MODE,
            "timestamp": ARCHIVE_TIMESTAMP_TEXT,
            "policy": policies[path],
        }
        for path, data in members
    ]


def build_release_artifacts(
    repository_root: Path,
    *,
    version: str,
    source_commit: str,
    repository: str,
) -> ReleaseArtifacts:
    """Build all release assets in memory from validated source files."""

    repository_root = Path(repository_root).resolve()
    version = _validated_version(version)
    source_commit = _validated_commit(source_commit)
    repository = _validated_repository(repository)
    manifest_source = export_template.load_validated_manifest(
        repository_root, require_stable=True
    )
    complete = check_locales.complete_locales(manifest_source)
    policies = manifest_source["artifact"]["adoption_policy"]
    installer_data = _installer_bytes(repository_root)

    files: dict[str, bytes] = {}
    locale_records: dict[str, Any] = {}
    app_records: dict[str, Any] = {}
    with tempfile.TemporaryDirectory(prefix="template-package-") as temporary:
        temporary_root = Path(temporary)
        for locale in complete:
            exported = temporary_root / locale
            export_template.export_locale(
                repository_root,
                locale,
                exported,
                require_complete=True,
            )
            _verify_artifact_version(exported, locale, version)
            members = _artifact_members(exported)
            expected = tuple(
                path
                for path, _ in export_template.artifact_sources(
                    repository_root,
                    manifest_source,
                    locale,
                    require_complete=True,
                )
            )
            if tuple(path for path, _ in members) != expected:
                raise ReleaseError("exported member inventory differs for %s" % locale)
            license_data = dict(members).get("LICENSE")
            if license_data is None:
                raise ReleaseError("app bundles need LICENSE in the %s artifact" % locale)
            app_members = members + _optional_skill_members(repository_root, locale)
            app_records[locale] = {}
            for app in ("chatgpt", "claude"):
                bundle = _app_bundle(app_members, locale, app, version, repository, license_data)
                _validate_app_bundle(bundle, app_members, app, license_data)
                bundle_name = "coding-agent-skills-%s-%s-v%s.zip" % (app, locale, version)
                files[bundle_name] = bundle
                app_records[locale][app] = {"asset": bundle_name, "sha256": _sha256(bundle), "bytes": len(bundle)}
            archive = _zip_bytes(members)
            asset = "coding-agent-docs-template-%s-v%s.zip" % (locale, version)
            files[asset] = archive
            locale_records[locale] = {
                "status": "complete",
                "asset": asset,
                "sha256": _sha256(archive),
                "bytes": len(archive),
                "compression": COMPRESSION,
                "members": _member_records(members, policies),
            }

    files["installer.py"] = installer_data
    manifest: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "version": version,
        "source_commit": source_commit,
        "repository": repository,
        "locales": locale_records,
        "app_bundles": app_records,
        "installer": {
            "asset": "installer.py",
            "sha256": _sha256(installer_data),
            "bytes": len(installer_data),
        },
    }
    manifest_data = (
        json.dumps(
            manifest,
            ensure_ascii=False,
            sort_keys=True,
            indent=2,
            allow_nan=False,
        )
        + "\n"
    ).encode("utf-8")
    files["release-manifest.json"] = manifest_data
    checksum_names = sorted(files)
    files["SHA256SUMS"] = "".join(
        "%s  %s\n" % (_sha256(files[name]), name) for name in checksum_names
    ).encode("ascii")
    return ReleaseArtifacts(files=dict(sorted(files.items())), manifest=manifest)


def _validate_output(repository_root: Path, output: Path) -> tuple[Path, bool]:
    output = output.absolute()
    if not output.parent.is_dir() or output.parent.is_symlink():
        raise ReleaseError("output parent must be an existing non-symlink directory")
    try:
        output.resolve(strict=False).relative_to(repository_root.resolve())
    except ValueError:
        pass
    else:
        raise ReleaseError("output must be outside the source repository")
    existed = output.exists() or output.is_symlink()
    if output.is_symlink():
        raise ReleaseError("output must not be a symlink")
    if existed:
        if not output.is_dir():
            raise ReleaseError("output must be an empty directory")
        try:
            next(output.iterdir())
        except StopIteration:
            pass
        else:
            raise ReleaseError("output must be an empty directory")
    return output, existed


def write_release_artifacts(
    repository_root: Path, output: Path, artifacts: ReleaseArtifacts
) -> tuple[str, ...]:
    """Atomically publish an in-memory release to an empty directory."""

    output, existed = _validate_output(Path(repository_root), Path(output))
    stage = Path(tempfile.mkdtemp(prefix=".template-release-", dir=output.parent))
    published = False
    try:
        for name, data in artifacts.files.items():
            if (
                not name
                or name in (".", "..")
                or Path(name).name != name
                or "/" in name
                or "\\" in name
            ):
                raise ReleaseError("release asset name must be a safe basename")
            if not isinstance(data, bytes):
                raise ReleaseError("release asset data must be bytes")
            target = stage / name
            target.write_bytes(data)
            target.chmod(FILE_MODE)
        export_template.replace_empty_output(stage, output, existed)
        published = True
    except OSError as exc:
        raise ReleaseError("cannot publish release artifacts: %s" % exc) from exc
    finally:
        if not published:
            shutil.rmtree(stage, ignore_errors=True)
    return tuple(sorted(artifacts.files))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="release SemVer without v")
    parser.add_argument("--source-commit", required=True, help="exact lowercase Git SHA")
    parser.add_argument("--repository", required=True, help="OWNER/NAME repository slug")
    parser.add_argument("--output", required=True, type=Path, help="empty output directory")
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="clean source repository root",
    )
    args = parser.parse_args(argv)
    try:
        verify_source_revision(args.root, args.source_commit)
        artifacts = build_release_artifacts(
            args.root,
            version=args.version,
            source_commit=args.source_commit,
            repository=args.repository,
        )
        names = write_release_artifacts(args.root, args.output, artifacts)
    except (ReleaseError, export_template.ExportError) as exc:
        print("Packaging failed: %s" % exc, file=sys.stderr)
        return 1
    print("Packaged %d release assets in %s" % (len(names), args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
