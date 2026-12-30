from __future__ import annotations

import hashlib
import http.server
import io
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
import zipfile
from pathlib import Path
from unittest import mock


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "scripts"))
import installer as INSTALLER  # noqa: E402
import package_release as PACKAGE_RELEASE  # noqa: E402
import verify_release as VERIFY_RELEASE  # noqa: E402


REAL_INSTALLER_BYTES = (REPOSITORY_ROOT / "scripts/installer.py").read_bytes()
VERSION_DIR = "/releases/2.0.0"
DEFAULT_MEMBERS = {
    "AGENTS.md": b"# agent contract\n",
    "README.md": b"# project readme\n",
    "docs/REVIEW.md": b"# review policy\n",
    ".agents/skills/design/SKILL.md": b"---\nname: design\n---\nbody\n",
}
DEFAULT_POLICIES = {
    "AGENTS.md": "merge",
    "README.md": "merge",
    "docs/REVIEW.md": "merge",
    ".agents/skills/design/SKILL.md": "copy",
}


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _tree_state(root: Path) -> tuple[tuple[str, int], ...]:
    state = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            state.append((relative, -2))
        elif path.is_dir():
            state.append((relative, -1))
        else:
            state.append((relative, stat.S_IMODE(path.lstat().st_mode)))
    return tuple(state)


def _tree_snapshot(root: Path) -> tuple[tuple[str, str, int, bytes], ...]:
    """Capture paths, kinds, modes, file bytes and symlink targets under *root*."""

    snapshot = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        mode = stat.S_IMODE(path.lstat().st_mode)
        if path.is_symlink():
            snapshot.append((relative, "symlink", mode, os.readlink(path).encode()))
        elif path.is_dir():
            snapshot.append((relative, "dir", mode, b""))
        else:
            snapshot.append((relative, "file", mode, path.read_bytes()))
    return tuple(snapshot)


def build_release_payloads(
    *,
    locale: str = "ko",
    members: dict[str, bytes] | None = None,
    policies: dict[str, str] | None = None,
    version: str = "2.0.0",
    source_commit: str = "a" * 40,
    archive: bytes | None = None,
    locale_record_overrides: dict | None = None,
    installer_record_overrides: dict | None = None,
    sums: bytes | None = None,
    schema_version: int = 3,
    repository: str = "jaff2836/coding-agent-docs-template",
    installer_bytes: bytes = REAL_INSTALLER_BYTES,
    publish_latest: bool = True,
) -> dict[str, bytes]:
    """Build a synthetic release asset map mirroring package-release output."""

    member_items = tuple(sorted((members or DEFAULT_MEMBERS).items()))
    member_policies = {
        path: (policies or {}).get(path, DEFAULT_POLICIES.get(path, "copy"))
        for path, _ in member_items
    }
    if archive is None:
        archive = PACKAGE_RELEASE._zip_bytes(member_items)
    member_records = PACKAGE_RELEASE._member_records(member_items, member_policies)
    if schema_version == 1:
        member_records = [
            {key: value for key, value in member.items() if key != "policy"}
            for member in member_records
        ]
    locale_record = {
        "status": "complete",
        "asset": "coding-agent-docs-template-%s-v%s.zip" % (locale, version),
        "sha256": _sha256(archive),
        "bytes": len(archive),
        "compression": "stored",
        "members": member_records,
    }
    locale_record.update(locale_record_overrides or {})
    installer_record = {
        "asset": "installer.py",
        "sha256": _sha256(installer_bytes),
        "bytes": len(installer_bytes),
    }
    installer_record.update(installer_record_overrides or {})
    manifest = {
        "schema_version": schema_version,
        "version": version,
        "source_commit": source_commit,
        "repository": repository,
        "locales": {locale: locale_record},
        "installer": installer_record,
    }
    app_data = {}
    if schema_version == 3:
        app_records = {}
        for app in ("chatgpt", "claude"):
            name = "coding-agent-skills-%s-%s-v%s.zip" % (app, locale, version)
            app_data[name] = b"fixture app bundle"
            app_records[app] = {"asset": name, "sha256": _sha256(app_data[name]), "bytes": len(app_data[name])}
        manifest["app_bundles"] = {locale: app_records}
    manifest_data = (
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        + "\n"
    ).encode("utf-8")
    if sums is None:
        names = sorted(["release-manifest.json", "installer.py", locale_record["asset"], *app_data])
        digests = {
            "release-manifest.json": _sha256(manifest_data),
            "installer.py": _sha256(installer_bytes),
            locale_record["asset"]: _sha256(archive),
        }
        digests.update({name: _sha256(data) for name, data in app_data.items()})
        sums = "".join("%s  %s\n" % (digests[name], name) for name in names).encode("ascii")
    version_dir = "/releases/%s" % version
    payloads = {
        "%s/release-manifest.json" % version_dir: manifest_data,
        "%s/SHA256SUMS" % version_dir: sums,
        "%s/%s" % (version_dir, locale_record["asset"]): archive,
        "%s/installer.py" % version_dir: installer_bytes,
    }
    payloads.update({"%s/%s" % (version_dir, name): data for name, data in app_data.items()})
    if publish_latest:
        payloads["/releases/latest/release-manifest.json"] = manifest_data
    return payloads


class FakeReleaseServer:
    """Serve release assets from an in-memory path map on localhost."""

    def __init__(
        self,
        payloads: dict[str, bytes],
        redirects: dict[str, str] | None = None,
    ) -> None:
        served = payloads
        redirected = redirects or {}
        self.requests: list[str] = []
        requests = self.requests

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self) -> None:  # noqa: N802
                requests.append(self.path)
                location = redirected.get(self.path)
                if location is not None:
                    self.send_response(302)
                    self.send_header("Location", location)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                payload = served.get(self.path)
                if payload is None:
                    self.send_response(404)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                self.send_response(200)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, *_args) -> None:
                pass

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    @property
    def base_url(self) -> str:
        return "http://127.0.0.1:%d/releases" % self.server.server_port

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


class InstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="template-install-test-")
        self.addCleanup(self.temporary.cleanup)

    def symlink_or_skip(
        self, link: Path, target: str | Path, *, target_is_directory: bool = False
    ) -> None:
        try:
            link.symlink_to(target, target_is_directory=target_is_directory)
        except NotImplementedError as exc:
            self.skipTest("symlink creation is unavailable: %s" % exc)
        except OSError as exc:
            if getattr(exc, "winerror", None) == 1314:
                self.skipTest("symlink creation requires Windows privileges: %s" % exc)
            raise

    def windows_junction(self, link: Path, target: Path) -> None:
        if os.name != "nt":
            self.skipTest("native Windows junction required")
        subprocess.run(
            ["cmd.exe", "/c", "mklink", "/J", str(link), str(target)],
            check=True,
            capture_output=True,
            timeout=15,
        )
        self.assertTrue(link.is_junction())
        self.addCleanup(lambda: os.rmdir(link) if os.path.lexists(link) else None)

    def assert_materialized_file_mode(self, path: Path) -> None:
        mode = stat.S_IMODE(path.lstat().st_mode)
        if os.name == "nt":
            self.assertTrue(mode & stat.S_IWRITE)
        else:
            self.assertEqual(mode, 0o644)

    def publish(self, **overrides) -> str:
        payloads = build_release_payloads(**overrides)
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        return server.base_url

    def run_cli(self, *arguments: str, io_encoding: str = "utf-8") -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(REPOSITORY_ROOT / "scripts/installer.py"), *arguments],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding=io_encoding,
            env={**os.environ, "PYTHONIOENCODING": io_encoding},
        )

    # -- success paths -----------------------------------------------------

    def test_builds_github_latest_and_exact_release_asset_urls(self) -> None:
        release_url = "https://github.com/jaff2836/coding-agent-docs-template/releases"
        self.assertEqual(
            INSTALLER._validated_release_url(release_url + "/"),
            release_url,
        )
        self.assertEqual(
            INSTALLER._asset_url(release_url, "latest", "installer.py"),
            release_url + "/latest/download/installer.py",
        )
        self.assertEqual(
            INSTALLER._asset_url(release_url, "2.0.0", "release-manifest.json"),
            release_url + "/download/v2.0.0/release-manifest.json",
        )
        self.assertTrue(
            INSTALLER._is_github_release_asset_url(
                release_url + "/latest/download/installer.py"
            )
        )
        self.assertTrue(
            INSTALLER._is_github_release_asset_url(
                release_url + "/download/v2.0.0/release-manifest.json"
            )
        )
        self.assertFalse(
            INSTALLER._is_github_release_asset_url(
                release_url + "/latest/download/installer.py?unexpected=1"
            )
        )

    def test_loopback_release_roots_bypass_http_proxies(self) -> None:
        base = self.publish()
        unreachable_proxy = "http://127.0.0.1:9"
        with mock.patch.dict(
            os.environ, {"http_proxy": unreachable_proxy, "HTTP_PROXY": unreachable_proxy}
        ):
            os.environ.pop("no_proxy", None)
            os.environ.pop("NO_PROXY", None)
            manifest = INSTALLER.list_locales(base, "2.0.0")
        self.assertEqual(manifest["version"], "2.0.0")

    def test_github_redirect_handler_allows_only_its_https_chain(self) -> None:
        initial = (
            "https://github.com/jaff2836/coding-agent-docs-template/"
            "releases/latest/download/installer.py"
        )
        handler = INSTALLER._GitHubReleaseRedirects(initial)
        first = handler.redirect_request(
            urllib.request.Request(initial),
            None,
            302,
            "Found",
            {},
            "https://release-assets.githubusercontent.com/signed?token=value",
        )
        self.assertIsNotNone(first)
        second = handler.redirect_request(
            first,
            None,
            302,
            "Found",
            {},
            "https://objects.githubusercontent.com/final",
        )
        self.assertIsNotNone(second)
        self.assertIsNone(
            handler.redirect_request(
                urllib.request.Request("https://example.invalid/untrusted"),
                None,
                302,
                "Found",
                {},
                "https://objects.githubusercontent.com/final",
            )
        )
        self.assertIsNone(
            handler.redirect_request(
                urllib.request.Request(initial),
                None,
                302,
                "Found",
                {},
                "http://release-assets.githubusercontent.com/insecure",
            )
        )
        self.assertIsNone(
            handler.redirect_request(
                urllib.request.Request(initial),
                None,
                302,
                "Found",
                {},
                "https://user:secret@example.invalid/asset",
            )
        )

    def test_install_writes_the_verified_locale_into_the_target_root(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        target.mkdir()
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("Installed ko locale with 4 files", completed.stdout)
        self.assertEqual((target / "AGENTS.md").read_bytes(), b"# agent contract\n")
        self.assert_materialized_file_mode(target / "docs/REVIEW.md")

    def test_cli_reports_success_after_writes_with_non_utf8_stdout(self) -> None:
        base = self.publish()
        target = self.temp_root() / "새 프로젝트"
        installed = self.run_cli(
            "install", "--release-url", base, "--version", "2.0.0",
            "--locale", "ko", "--repo-root", str(target), io_encoding="cp1252",
        )
        self.assertEqual(installed.returncode, 0, installed.stderr)
        self.assertIn("Installed ko locale with 4 files", installed.stdout)
        self.assertIn("\\uc0c8", installed.stdout)
        self.assertTrue((target / "AGENTS.md").is_file())

        output = self.temp_root() / "내보내기"
        exported = self.run_cli(
            "export", "--release-url", base, "--version", "2.0.0",
            "--locale", "ko", "--output", str(output), io_encoding="cp1252",
        )
        self.assertEqual(exported.returncode, 0, exported.stderr)
        self.assertIn("Exported ko locale with 4 files", exported.stdout)
        self.assertTrue((output / "AGENTS.md").is_file())

        before = _tree_snapshot(target)
        plan_output = self.temp_root() / "검토 결과"
        adopted = self.run_cli(
            "adopt", "--release-url", base, "--version", "2.0.0",
            "--locale", "ko", "--repo-root", str(target),
            "--output", str(plan_output), io_encoding="cp1252",
        )
        self.assertEqual(adopted.returncode, 0, adopted.stderr)
        self.assertIn("The target repository was not modified", adopted.stdout)
        self.assertTrue((plan_output / "adoption-plan.json").is_file())
        self.assertEqual(_tree_snapshot(target), before)

    def test_install_resolves_latest_through_the_immutable_namespace(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "latest",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue((target / "AGENTS.md").exists())

    def test_export_materializes_a_verified_artifact_into_an_empty_directory(self) -> None:
        base = self.publish()
        output = self.temp_root() / "exported"
        completed = self.run_cli(
            "export",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--output",
            str(output),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue((output / ".agents/skills/design/SKILL.md").exists())

    def test_list_locales_reports_release_identity_and_status(self) -> None:
        base = self.publish()
        completed = self.run_cli(
            "list-locales",
            "--release-url",
            base,
            "--version",
            "2.0.0",
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("Release 2.0.0 (source commit %s" % ("a" * 40), completed.stdout)
        self.assertIn("ko: complete", completed.stdout)

    # -- target protection -------------------------------------------------

    def test_install_refuses_a_nonempty_target_and_preserves_the_tree(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        target.mkdir()
        existing = target / "existing.txt"
        existing.write_bytes(b"# unrelated user file\n")
        nested = target / "docs"
        nested.mkdir()
        (nested / "keep.txt").write_bytes(b"keep\n")
        before = _tree_snapshot(target)
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("new path or an empty directory", completed.stderr)
        self.assertIn("run 'adopt'", completed.stderr)
        self.assertEqual(_tree_snapshot(target), before)
        self.assertFalse((target / "AGENTS.md").exists())

    def test_install_explains_options_for_an_initialized_repository(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        (target / ".git").mkdir(parents=True)
        (target / ".git" / "HEAD").write_text(
            "ref: refs/heads/main\n", encoding="utf-8"
        )
        before = _tree_snapshot(target)
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("run 'adopt'", completed.stderr)
        self.assertIn("choose a new or empty directory", completed.stderr)
        self.assertEqual(_tree_snapshot(target), before)
        self.assertFalse((target / "AGENTS.md").exists())

    def test_install_requires_an_existing_direct_parent_for_a_new_root(self) -> None:
        base = self.publish()
        target = self.temp_root() / "missing-parent" / "project"
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("repo root parent must be an existing directory", completed.stderr)
        self.assertFalse(target.parent.exists())

    def test_release_verifier_checks_actual_installer_target_contract(self) -> None:
        payloads = build_release_payloads()
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        installer_path = self.temp_root() / "release-installer.py"
        installer_path.write_bytes(payloads[VERSION_DIR + "/installer.py"])

        VERIFY_RELEASE._verify_install_target_contract(
            self.temp_root(),
            installer_path,
            [
                "--release-url",
                server.base_url,
                "--version",
                "2.0.0",
                "--locale",
                "ko",
            ],
            DEFAULT_MEMBERS,
            "candidate-ko",
        )
        self.assertIn(VERSION_DIR + "/release-manifest.json", server.requests)

    def test_write_members_keeps_member_conflict_checks_as_defense_in_depth(self) -> None:
        target = self.temp_root() / "project"
        target.mkdir()
        existing = target / "AGENTS.md"
        existing.write_bytes(b"# user document\n")
        before = _tree_snapshot(target)
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER._write_members(
                target,
                {"AGENTS.md": b"# agent contract\n", "README.md": b"# readme\n"},
            )
        self.assertIn("1 conflicting path(s)", str(context.exception))
        self.assertIn("AGENTS.md", str(context.exception))
        self.assertEqual(_tree_snapshot(target), before)

    def test_install_fails_closed_when_target_emptiness_cannot_be_read(self) -> None:
        target = self.temp_root() / "project"
        target.mkdir()
        before = _tree_snapshot(target)
        with mock.patch.object(Path, "iterdir", side_effect=OSError("permission denied")):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._require_empty_install_target(target)
        self.assertIn("cannot confirm that the install target is empty", str(context.exception))
        self.assertIn("run 'adopt'", str(context.exception))
        self.assertEqual(_tree_snapshot(target), before)

    def test_install_rejects_a_symlinked_target_root(self) -> None:
        base = self.publish()
        target = self.temp_root() / "elsewhere"
        target.mkdir()
        link = self.temp_root() / "project"
        self.symlink_or_skip(link, target, target_is_directory=True)
        completed = self.run_cli(
            "install",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(link),
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("symlink", completed.stderr)
        self.assertEqual(_tree_state(target), ())

    def test_python_below_312_stops_before_release_access_on_every_os(self) -> None:
        for os_name in ("nt", "posix"):
            with self.subTest(os_name=os_name), mock.patch.object(
                INSTALLER.os, "name", os_name
            ), mock.patch.object(
                INSTALLER.sys, "version_info", (3, 11, 9)
            ), mock.patch.object(INSTALLER, "list_locales") as list_locales:
                with mock.patch.object(INSTALLER.sys, "stderr", new_callable=io.StringIO) as stderr:
                    result = INSTALLER.main(["list-locales"])
                self.assertEqual(result, 1)
                self.assertIn("Python 3.12 or newer is required", stderr.getvalue())
                list_locales.assert_not_called()

    def test_python_312_passes_the_floor_on_posix(self) -> None:
        manifest = {"version": "2.0.0", "source_commit": "0" * 40,
                    "repository": "owner/repo", "locales": {}}
        with mock.patch.object(INSTALLER.os, "name", "posix"), mock.patch.object(
            INSTALLER.sys, "version_info", (3, 12, 0)
        ), mock.patch.object(INSTALLER, "list_locales", return_value=manifest) as list_locales:
            with mock.patch.object(INSTALLER.sys, "stdout", new_callable=io.StringIO):
                self.assertEqual(INSTALLER.main(["list-locales"]), 0)
        list_locales.assert_called_once()

    def test_install_rejects_uninspectable_target_before_writing(self) -> None:
        target = self.temp_root() / "project"
        with mock.patch.object(Path, "lstat", side_effect=PermissionError("denied")):
            with self.assertRaisesRegex(INSTALLER.InstallerError, "cannot inspect target path"):
                INSTALLER._resolve_target_root(target)
        self.assertFalse(target.exists())

    def test_windows_junction_roots_and_outputs_leave_outside_empty(self) -> None:
        base = self.publish()
        outside = self.temp_root() / "outside"
        outside.mkdir()
        root_link = self.temp_root() / "root-link"
        output_link = self.temp_root() / "output-link"
        parent_link = self.temp_root() / "parent-link"
        for link in (root_link, output_link, parent_link):
            self.windows_junction(link, outside)

        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.install(base, "2.0.0", "ko", root_link)
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.install(base, "2.0.0", "ko", parent_link / "new")
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.adopt(base, "2.0.0", "ko", root_link, self.temp_root() / "plan")
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.export_artifact(base, "2.0.0", "ko", output_link)
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.export_artifact(base, "2.0.0", "ko", parent_link / "out")
        real_root = self.temp_root() / "real-root"
        real_root.mkdir()
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER.adopt(base, "2.0.0", "ko", real_root, output_link)
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse((self.temp_root() / "plan").exists())

    def test_windows_adopt_blocks_member_junction_without_reading_outside(self) -> None:
        base = self.publish()
        outside = self.temp_root() / "outside"
        outside.mkdir()
        (outside / "REVIEW.md").write_bytes(b"outside content")
        root = self.temp_root() / "root"
        root.mkdir()
        self.windows_junction(root / "docs", outside)
        member_path = INSTALLER.PurePosixPath("docs/REVIEW.md")
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER._checked_member_target(root, member_path)
        with self.assertRaisesRegex(INSTALLER.InstallerError, "junction"):
            INSTALLER._ensure_parent_dirs(root, member_path, [])
        output = self.temp_root() / "plan"
        plan = INSTALLER.adopt(base, "2.0.0", "ko", root, output)
        entry = next(item for item in plan["paths"] if item["path"] == "docs/REVIEW.md")
        self.assertEqual((entry["status"], entry["target"], entry["target_sha256"]),
                         ("blocked", "parent-junction", None))
        self.assertEqual((outside / "REVIEW.md").read_bytes(), b"outside content")

    def test_export_refuses_a_nonempty_output_directory(self) -> None:
        base = self.publish()
        output = self.temp_root() / "exported"
        output.mkdir()
        marker = output / "user.md"
        marker.write_bytes(b"user content\n")
        before = _tree_state(output)
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.export_artifact(base, "2.0.0", "ko", output)
        self.assertIn("empty", str(context.exception))
        self.assertEqual(_tree_state(output), before)
        self.assertEqual(marker.read_bytes(), b"user content\n")

    # -- adoption ------------------------------------------------------------

    ADOPTION_MEMBERS = {
        ".agents/skills/design/SKILL.md": b"skill\n",
        ".cursor/BUGBOT.md": b"# bugbot\n",
        ".omp/WATCHDOG.md": b"# watchdog\n",
        "AGENTS.md": b"# agent contract\n",
        "LICENSE": b"template license\n",
        "README.md": b"# template readme\n",
        "docs/01-DESIGN.md": b"# design procedure\n",
        "docs/CI.md": b"# ci\n",
        "docs/REVIEW.md": b"# review policy\n",
        "scripts/check-docs.py": b"print('check')\n",
        "tests/test_check_docs.py": b"# tests\n",
    }
    ADOPTION_POLICIES = {
        ".agents/skills/design/SKILL.md": "copy",
        ".cursor/BUGBOT.md": "decide",
        ".omp/WATCHDOG.md": "decide",
        "AGENTS.md": "merge",
        "LICENSE": "decide",
        "README.md": "merge",
        "docs/01-DESIGN.md": "copy",
        "docs/CI.md": "merge",
        "docs/REVIEW.md": "merge",
        "scripts/check-docs.py": "copy",
        "tests/test_check_docs.py": "copy",
    }

    def publish_adoption_release(self) -> str:
        return self.publish(members=self.ADOPTION_MEMBERS, policies=self.ADOPTION_POLICIES)

    def existing_repository(self) -> Path:
        root = self.temp_root() / "existing"
        root.mkdir()
        (root / "AGENTS.md").write_bytes(b"# agent contract\n")
        (root / "README.md").write_bytes(b"# existing project\n")
        (root / ".cursor").mkdir()
        (root / ".cursor/BUGBOT.md").write_bytes(b"# project bugbot\n")
        (root / "docs").mkdir()
        (root / "docs/01-DESIGN.md").write_bytes(b"# customized design\n")
        (root / "docs/ci.md").write_bytes(b"# lowercase ci\n")
        outside = self.temp_root() / "outside-skills"
        outside.mkdir()
        (outside / "keep.md").write_bytes(b"outside\n")
        self.symlink_or_skip(
            root / ".agents", outside, target_is_directory=True
        )
        (root / ".omp").mkdir()
        self.symlink_or_skip(root / ".omp/WATCHDOG.md", outside / "keep.md")
        (root / "scripts").mkdir()
        (root / "scripts/check-docs.py").mkdir()
        (root / "tests").write_bytes(b"not a directory\n")
        (root / "src.py").write_bytes(b"print('app')\n")
        return root

    def test_adopt_classifies_every_path_without_modifying_the_target(self) -> None:
        base = self.publish_adoption_release()
        target = self.existing_repository()
        before = _tree_snapshot(target)
        outside_before = _tree_snapshot(self.temp_root() / "outside-skills")
        output = self.temp_root() / "adoption"
        completed = self.run_cli(
            "adopt",
            "--release-url",
            base,
            "--version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
            "--output",
            str(output),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(_tree_snapshot(target), before)
        self.assertEqual(_tree_snapshot(self.temp_root() / "outside-skills"), outside_before)
        self.assertIn("The target repository was not modified", completed.stdout)
        self.assertTrue(
            completed.stdout.startswith(
                "Adoption plan for ko 2.0.0: 11 paths "
                "(missing 1, identical 1, merge 2, decision 2, blocked 5)\n"
            )
        )
        self.assertNotIn("Upgrade classification", completed.stdout)
        self.assertEqual(sorted(path.name for path in output.iterdir()), ["adoption-plan.json", "artifact"])
        for name, data in self.ADOPTION_MEMBERS.items():
            self.assertEqual((output / "artifact" / name).read_bytes(), data)

        plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["format"], "coding-agent-docs-template/adoption-plan")
        self.assertEqual(plan["format_version"], 1)
        self.assertEqual(plan["stability"], "experimental")
        self.assertEqual(
            plan["release"],
            {
                "repository": "jaff2836/coding-agent-docs-template",
                "version": "2.0.0",
                "source_commit": "a" * 40,
                "locale": "ko",
            },
        )
        entries = {entry["path"]: entry for entry in plan["paths"]}
        self.assertEqual([entry["path"] for entry in plan["paths"]], sorted(entries))
        expected = {
            ".agents/skills/design/SKILL.md": ("blocked", "parent-symlink"),
            ".cursor/BUGBOT.md": ("decision", "file"),
            ".omp/WATCHDOG.md": ("blocked", "symlink"),
            "AGENTS.md": ("identical", "file"),
            "LICENSE": ("decision", "absent"),
            "README.md": ("merge", "file"),
            "docs/01-DESIGN.md": ("merge", "file"),
            "docs/CI.md": ("blocked", "case-variant"),
            "docs/REVIEW.md": ("missing", "absent"),
            "scripts/check-docs.py": ("blocked", "special"),
            "tests/test_check_docs.py": ("blocked", "parent-not-directory"),
        }
        self.assertEqual(
            {path: (entry["status"], entry["target"]) for path, entry in entries.items()},
            expected,
        )
        self.assertEqual(
            plan["summary"],
            {"missing": 1, "identical": 1, "merge": 2, "decision": 2, "blocked": 5},
        )
        self.assertEqual(entries["README.md"]["policy"], "merge")
        self.assertEqual(entries["README.md"]["target_sha256"], _sha256(b"# existing project\n"))
        self.assertEqual(
            entries["README.md"]["artifact_sha256"], _sha256(b"# template readme\n")
        )
        self.assertIsNone(entries["LICENSE"]["target_sha256"])
        self.assertIn("keep the existing content", entries["README.md"]["reason"])
        self.assertIn("start from the artifact version", entries["docs/01-DESIGN.md"]["reason"])
        self.assertIn("explicitly decides", entries["LICENSE"]["reason"])
        self.assertNotIn(str(target), (output / "adoption-plan.json").read_text(encoding="utf-8"))

        repeated = self.temp_root() / "adoption-latest"
        INSTALLER.adopt(base, "latest", "ko", target, repeated, installer_bytes=REAL_INSTALLER_BYTES)
        self.assertEqual(
            (repeated / "adoption-plan.json").read_bytes(),
            (output / "adoption-plan.json").read_bytes(),
        )
        self.assertEqual(_tree_snapshot(target), before)

    # -- project-scope skill selection (--skills) -----------------------------

    SKILL_MEMBERS = {
        **DEFAULT_MEMBERS,
        ".agents/skills/design/agents/openai.yaml": (
            b"policy:\n  allow_implicit_invocation: false\n"
        ),
        ".claude/skills/design/SKILL.md": b"---\nname: design\n---\nbody\n",
    }
    PLAN_KEYS = {"format", "format_version", "stability", "release", "guide", "summary", "paths"}

    def test_reference_files_install_and_upgrade_with_skill_selection(self) -> None:
        refs = {
            ".agents/skills/design/references/analysis.md": b"# analysis\n",
            ".claude/skills/design/references/analysis.md": b"# analysis\n",
        }
        old = self.SKILL_MEMBERS
        new = {**old, **refs}
        payloads = build_release_payloads(
            version="2.0.0", members=old, source_commit="b" * 40,
            publish_latest=False,
        )
        payloads.update(build_release_payloads(version="2.1.0", members=new, source_commit="c" * 40))
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        for selection in ("all", "agents", "none"):
            with self.subTest(selection=selection):
                installed = self.temp_root() / ("reference-install-" + selection)
                result = self.run_cli("install", "--release-url", server.base_url,
                                      "--version", "2.1.0", "--locale", "ko",
                                      "--repo-root", str(installed), "--skills", selection)
                self.assertEqual(result.returncode, 0, result.stderr)
                for path, data in refs.items():
                    expected = selection == "all" or (selection == "agents" and path.startswith(".agents/"))
                    self.assertEqual((installed / path).exists(), expected)
                    if expected:
                        self.assertEqual((installed / path).read_bytes(), data)

                target = self.temp_root() / ("reference-target-" + selection)
                target.mkdir()
                (target / "AGENTS.md").write_bytes(old["AGENTS.md"])
                before = _tree_snapshot(target)
                output = self.temp_root() / ("reference-adopt-" + selection)
                result = self.run_cli("adopt", "--release-url", server.base_url,
                                      "--version", "2.1.0", "--base-version", "2.0.0",
                                      "--locale", "ko", "--repo-root", str(target),
                                      "--output", str(output), "--skills", selection)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(_tree_snapshot(target), before)
                plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
                paths = {entry["path"]: entry for entry in plan["paths"]}
                excluded = {entry["path"]: entry for entry in plan.get("excluded", [])}
                for path, data in refs.items():
                    self.assertEqual((output / "artifact" / path).read_bytes(), data)
                    expected = selection == "all" or (selection == "agents" and path.startswith(".agents/"))
                    entry = paths[path] if expected else excluded[path]
                    self.assertIsNone(entry["base_sha256"])
                    self.assertEqual(entry["artifact_sha256"], _sha256(data))
                    if expected:
                        self.assertEqual(entry["upgrade_status"], "template-only")
                    else:
                        self.assertNotIn(path, paths)

    def test_install_skills_option_leaves_out_project_skill_files(self) -> None:
        base = self.publish(members=self.SKILL_MEMBERS)
        everything = sorted(self.SKILL_MEMBERS)
        cases = (
            ("default", [], everything, None),
            ("all", ["--skills", "all"], everything, None),
            (
                "agents",
                ["--skills", "agents"],
                [name for name in everything if not name.startswith(".claude/")],
                "Skipped skill files: 1 (--skills agents)",
            ),
            (
                "none",
                ["--skills", "none"],
                ["AGENTS.md", "README.md", "docs/REVIEW.md"],
                "Skipped skill files: 3 (--skills none)",
            ),
        )
        for label, option, expected, skipped_line in cases:
            with self.subTest(skills=label):
                target = self.temp_root() / ("install-" + label)
                completed = self.run_cli(
                    "install", "--release-url", base, "--version", "2.0.0",
                    "--locale", "ko", "--repo-root", str(target), *option,
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)
                written = sorted(
                    path.relative_to(target).as_posix()
                    for path in target.rglob("*")
                    if path.is_file()
                )
                self.assertEqual(written, expected)
                self.assertIn(
                    "Installed ko locale with %d files" % len(expected), completed.stdout
                )
                if skipped_line is None:
                    self.assertNotIn("Skipped", completed.stdout)
                else:
                    self.assertIn(skipped_line, completed.stdout)
        self.assertFalse((self.temp_root() / "install-agents/.claude").exists())
        self.assertFalse((self.temp_root() / "install-none/.agents").exists())
        self.assertFalse((self.temp_root() / "install-none/.claude").exists())

    def test_optional_skills_are_not_installed_or_planned(self) -> None:
        version = PACKAGE_RELEASE.TEMPLATE_VERSION_RE.search(
            (REPOSITORY_ROOT / "locales/en/docs/template/TEMPLATE_GUIDE.md").read_text(
                encoding="utf-8"
            )
        ).group(1)
        artifacts = PACKAGE_RELEASE.build_release_artifacts(
            REPOSITORY_ROOT,
            version=version,
            source_commit="a" * 40,
            repository="jaff2836/coding-agent-docs-template",
        )
        server = FakeReleaseServer(
            {"/releases/%s/%s" % (version, name): data for name, data in artifacts.files.items()}
        )
        self.addCleanup(server.close)
        optional = [
            path.name for path in (REPOSITORY_ROOT / "optional-skills/ko").iterdir()
        ]
        self.assertEqual(sorted(optional), ["game-quality", "visual-design"])
        installed = self.temp_root() / "real-install"
        target = self.temp_root() / "real-target"
        target.mkdir()
        output = self.temp_root() / "real-adopt"
        for arguments in (
            ("install", "--repo-root", str(installed)),
            ("adopt", "--repo-root", str(target), "--output", str(output)),
        ):
            result = self.run_cli(
                *arguments, "--release-url", server.base_url, "--version", version,
                "--locale", "ko", "--skills", "all",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((installed / ".agents/skills/bugfix/SKILL.md").is_file())
        plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
        planned = [entry["path"] for entry in plan["paths"] + plan.get("excluded", [])]
        written = [
            path.relative_to(root).as_posix()
            for root in (installed, output)
            for path in root.rglob("*")
        ]
        for skill in optional:
            self.assertFalse([path for path in planned + written if skill in path])

    def test_skills_option_is_validated_before_any_request(self) -> None:
        target = self.temp_root() / "never-created"
        unreachable = "http://127.0.0.1:9/releases"
        rejected = self.run_cli(
            "install", "--release-url", unreachable, "--locale", "ko",
            "--repo-root", str(target), "--skills", "claude",
        )
        self.assertEqual(rejected.returncode, 2)
        self.assertIn("invalid choice: 'claude'", rejected.stderr)
        self.assertFalse(target.exists())

        for command, arguments in (
            ("export", ["--locale", "ko", "--output", str(self.temp_root() / "out")]),
            ("list-locales", []),
        ):
            with self.subTest(command=command):
                completed = self.run_cli(
                    command, "--release-url", unreachable, *arguments, "--skills", "none"
                )
                self.assertEqual(completed.returncode, 2)
                self.assertIn("unrecognized arguments: --skills none", completed.stderr)

        with mock.patch.object(INSTALLER, "_fetch") as fetch:
            for call in (
                lambda: INSTALLER.install(unreachable, "2.0.0", "ko", target, skills="claude"),
                lambda: INSTALLER.adopt(
                    unreachable, "2.0.0", "ko", self.temp_root(), target, skills="claude"
                ),
            ):
                with self.assertRaises(INSTALLER.InstallerError) as context:
                    call()
                self.assertIn("--skills must be one of all, agents, none", str(context.exception))
        fetch.assert_not_called()
        self.assertFalse(target.exists())

    def test_adopt_skills_option_reports_left_out_paths_separately(self) -> None:
        base = self.publish(members=self.SKILL_MEMBERS)
        target = self.temp_root() / "existing-skills"
        (target / ".claude/skills/design").mkdir(parents=True)
        (target / ".claude/skills/design/SKILL.md").write_bytes(b"project copy\n")
        (target / "AGENTS.md").write_bytes(b"# agent contract\n")
        before = _tree_snapshot(target)

        default_output = self.temp_root() / "adopt-default"
        completed = self.run_cli(
            "adopt", "--release-url", base, "--version", "2.0.0", "--locale", "ko",
            "--repo-root", str(target), "--output", str(default_output),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertNotIn("Skipped by --skills", completed.stdout)
        plan = json.loads((default_output / "adoption-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(set(plan), self.PLAN_KEYS)
        self.assertEqual(len(plan["paths"]), len(self.SKILL_MEMBERS))

        for skills, excluded_paths in (
            ("agents", [".claude/skills/design/SKILL.md"]),
            (
                "none",
                [
                    ".agents/skills/design/SKILL.md",
                    ".agents/skills/design/agents/openai.yaml",
                    ".claude/skills/design/SKILL.md",
                ],
            ),
        ):
            with self.subTest(skills=skills):
                output = self.temp_root() / ("adopt-" + skills)
                completed = self.run_cli(
                    "adopt", "--release-url", base, "--version", "2.0.0", "--locale", "ko",
                    "--repo-root", str(target), "--output", str(output), "--skills", skills,
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertEqual(_tree_snapshot(target), before)
                for name, data in self.SKILL_MEMBERS.items():
                    self.assertEqual((output / "artifact" / name).read_bytes(), data)

                plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
                self.assertEqual(set(plan), self.PLAN_KEYS | {"skills", "excluded"})
                self.assertEqual(plan["format_version"], 1)
                self.assertEqual(plan["skills"], skills)
                self.assertEqual([entry["path"] for entry in plan["excluded"]], excluded_paths)
                kept = sorted(set(self.SKILL_MEMBERS) - set(excluded_paths))
                self.assertEqual([entry["path"] for entry in plan["paths"]], kept)
                self.assertEqual(sum(plan["summary"].values()), len(kept))

                excluded = {entry["path"]: entry for entry in plan["excluded"]}
                present = excluded[".claude/skills/design/SKILL.md"]
                self.assertEqual(
                    set(present),
                    {"path", "target", "target_sha256", "artifact_sha256", "reason"},
                )
                self.assertEqual(present["target"], "file")
                self.assertEqual(present["target_sha256"], _sha256(b"project copy\n"))
                self.assertEqual(
                    present["artifact_sha256"],
                    _sha256(self.SKILL_MEMBERS[".claude/skills/design/SKILL.md"]),
                )
                self.assertIn("the target has this file", present["reason"])
                for name, entry in excluded.items():
                    if name != ".claude/skills/design/SKILL.md":
                        self.assertEqual(entry["target"], "absent")
                        self.assertIsNone(entry["target_sha256"])
                        self.assertIn("registered in your tools", entry["reason"])
                self.assertIn(
                    "Skipped by --skills %s: %d paths (1 present in the target)\n"
                    "  .claude/skills/design/SKILL.md\n" % (skills, len(excluded_paths)),
                    completed.stdout,
                )

    def test_adopt_base_version_applies_skills_to_the_inventory_union(self) -> None:
        base_members = {
            "AGENTS.md": b"# agent contract\n",
            ".agents/skills/design/SKILL.md": b"old\n",
            ".claude/skills/design/SKILL.md": b"old\n",
        }
        current_members = {
            "AGENTS.md": b"# agent contract\n",
            ".agents/skills/change-design/SKILL.md": b"new\n",
            ".claude/skills/change-design/SKILL.md": b"new\n",
        }
        payloads = build_release_payloads(
            version="2.0.0", members=base_members, source_commit="b" * 40,
            publish_latest=False,
        )
        payloads.update(
            build_release_payloads(
                version="2.1.0", members=current_members, source_commit="c" * 40
            )
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "upgrade-skills"
        (target / ".claude/skills/design").mkdir(parents=True)
        (target / ".claude/skills/design/SKILL.md").write_bytes(b"old\n")
        (target / "AGENTS.md").write_bytes(b"# agent contract\n")
        before = _tree_snapshot(target)

        output = self.temp_root() / "upgrade-skills-output"
        completed = self.run_cli(
            "adopt", "--release-url", server.base_url, "--version", "2.1.0",
            "--base-version", "2.0.0", "--locale", "ko", "--repo-root", str(target),
            "--output", str(output), "--skills", "agents",
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(_tree_snapshot(target), before)
        plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["format_version"], 2)
        self.assertEqual(plan["skills"], "agents")
        self.assertEqual(
            [entry["path"] for entry in plan["paths"]],
            [
                ".agents/skills/change-design/SKILL.md",
                ".agents/skills/design/SKILL.md",
                "AGENTS.md",
            ],
        )
        self.assertEqual(sum(plan["upgrade_summary"].values()), len(plan["paths"]))
        excluded = {entry["path"]: entry for entry in plan["excluded"]}
        self.assertEqual(
            sorted(excluded),
            [".claude/skills/change-design/SKILL.md", ".claude/skills/design/SKILL.md"],
        )
        removed = excluded[".claude/skills/design/SKILL.md"]
        self.assertEqual(removed["base_sha256"], _sha256(b"old\n"))
        self.assertIsNone(removed["artifact_sha256"])
        self.assertEqual(removed["target"], "file")
        added = excluded[".claude/skills/change-design/SKILL.md"]
        self.assertIsNone(added["base_sha256"])
        self.assertEqual(added["artifact_sha256"], _sha256(b"new\n"))
        self.assertEqual(added["target"], "absent")

        default_output = self.temp_root() / "upgrade-default-output"
        completed = self.run_cli(
            "adopt", "--release-url", server.base_url, "--version", "2.1.0",
            "--base-version", "2.0.0", "--locale", "ko", "--repo-root", str(target),
            "--output", str(default_output),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        plan = json.loads((default_output / "adoption-plan.json").read_text(encoding="utf-8"))
        self.assertNotIn("skills", plan)
        self.assertNotIn("excluded", plan)
        self.assertEqual(len(plan["paths"]), 5)

    def test_adopt_requires_an_existing_repository_and_a_separate_output(self) -> None:
        base = self.publish_adoption_release()
        target = self.existing_repository()
        before = _tree_snapshot(target)
        for output in (target / "adoption", target / "docs" / "adoption"):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER.adopt(base, "2.0.0", "ko", target, output)
            self.assertIn("outside the repository", str(context.exception))
        self.assertEqual(_tree_snapshot(target), before)

        empty = self.temp_root() / "empty-project"
        empty.mkdir()
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.adopt(base, "2.0.0", "ko", empty, empty)
        self.assertIn("outside the repository", str(context.exception))

        missing = self.temp_root() / "missing-project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.adopt(base, "2.0.0", "ko", missing, self.temp_root() / "out-a")
        self.assertIn("use 'install'", str(context.exception))
        self.assertFalse(missing.exists())

        link = self.temp_root() / "linked-project"
        self.symlink_or_skip(link, target, target_is_directory=True)
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.adopt(base, "2.0.0", "ko", link, self.temp_root() / "out-b")
        self.assertIn("symlink", str(context.exception))
        self.assertFalse((self.temp_root() / "out-a").exists())
        self.assertFalse((self.temp_root() / "out-b").exists())

    def test_adopt_verifies_the_release_before_publishing(self) -> None:
        base = self.publish(
            members=self.ADOPTION_MEMBERS,
            policies=self.ADOPTION_POLICIES,
            locale_record_overrides={"sha256": "0" * 64},
        )
        target = self.existing_repository()
        before = _tree_snapshot(target)
        output = self.temp_root() / "adoption"
        with self.assertRaises(INSTALLER.InstallerError):
            INSTALLER.adopt(base, "2.0.0", "ko", target, output)
        self.assertFalse(output.exists())
        self.assertEqual(_tree_snapshot(target), before)

    def test_adopt_publish_failure_leaves_no_output_or_stage(self) -> None:
        base = self.publish_adoption_release()
        target = self.existing_repository()
        before = _tree_snapshot(target)
        output = self.temp_root() / "adoption"
        real_replace = os.replace

        def failing_replace(source, destination):
            raise OSError("simulated publish failure")

        INSTALLER.os.replace = failing_replace
        try:
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER.adopt(base, "2.0.0", "ko", target, output)
        finally:
            INSTALLER.os.replace = real_replace
        self.assertIn("cannot publish", str(context.exception))
        self.assertFalse(output.exists())
        self.assertEqual(
            [path.name for path in self.temp_root().iterdir() if path.name.startswith(".template-install-")],
            [],
        )
        self.assertEqual(_tree_snapshot(target), before)

    def test_adopt_marks_unreadable_directories_as_blocked(self) -> None:
        target = self.temp_root() / "project"
        (target / "docs").mkdir(parents=True)
        real_listdir = os.listdir

        def failing_listdir(path):
            if Path(path) == target / "docs":
                raise PermissionError("simulated unreadable directory")
            return real_listdir(path)

        INSTALLER.os.listdir = failing_listdir
        try:
            state = INSTALLER._adoption_target(
                target, INSTALLER.PurePosixPath("docs/REVIEW.md"), {}
            )
        finally:
            INSTALLER.os.listdir = real_listdir
        self.assertEqual(state, ("unreadable", None, None))
        self.assertEqual(INSTALLER._adoption_status("merge", "unreadable", None, "a" * 64), "blocked")

    def test_adopt_base_version_classifies_the_inventory_union(self) -> None:
        base_members = {
            "unchanged.md": b"same\n",
            "template.md": b"base\n",
            "project.md": b"same\n",
            "converged.md": b"base\n",
            "diverged.md": b"base\n",
            "removed-kept.md": b"old\n",
            "removed-deleted.md": b"old\n",
            "blocked.md": b"same\n",
        }
        current_members = {
            "unchanged.md": b"same\n",
            "template.md": b"current\n",
            "project.md": b"same\n",
            "converged.md": b"current\n",
            "diverged.md": b"current\n",
            "added.md": b"current\n",
            "blocked.md": b"same\n",
        }
        payloads = build_release_payloads(
            version="2.0.0",
            members=base_members,
            schema_version=1,
            installer_bytes=b"this is historical data, not Python\n",
            source_commit="b" * 40,
            publish_latest=False,
        )
        payloads.update(
            build_release_payloads(
                version="2.1.0",
                members=current_members,
                policies={name: "merge" for name in current_members},
                source_commit="c" * 40,
            )
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)

        target = self.temp_root() / "upgrade-target"
        target.mkdir()
        target_values = {
            "unchanged.md": b"same\n",
            "template.md": b"base\n",
            "project.md": b"project\n",
            "converged.md": b"current\n",
            "diverged.md": b"project\n",
            "removed-kept.md": b"old\n",
        }
        for name, data in target_values.items():
            (target / name).write_bytes(data)
        outside = self.temp_root() / "outside-blocked"
        outside.write_bytes(b"outside\n")
        self.symlink_or_skip(target / "blocked.md", outside)
        before = _tree_snapshot(target)
        output = self.temp_root() / "upgrade-output"

        completed = self.run_cli(
            "adopt",
            "--release-url",
            server.base_url,
            "--version",
            "2.1.0",
            "--base-version",
            "2.0.0",
            "--locale",
            "ko",
            "--repo-root",
            str(target),
            "--output",
            str(output),
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(_tree_snapshot(target), before)
        plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["format_version"], 2)
        self.assertEqual(plan["base_release"]["version"], "2.0.0")
        self.assertEqual(plan["release"]["version"], "2.1.0")
        entries = {entry["path"]: entry for entry in plan["paths"]}
        self.assertEqual([entry["path"] for entry in plan["paths"]], sorted(entries))
        self.assertEqual(
            {name: entry["upgrade_status"] for name, entry in entries.items()},
            {
                "added.md": "template-only",
                "blocked.md": "blocked",
                "converged.md": "converged",
                "diverged.md": "diverged",
                "project.md": "project-only",
                "removed-deleted.md": "converged",
                "removed-kept.md": "template-only",
                "template.md": "template-only",
                "unchanged.md": "unchanged",
            },
        )
        self.assertEqual(
            plan["summary"],
            {"missing": 1, "identical": 2, "merge": 3, "decision": 0, "blocked": 1},
        )
        self.assertEqual(
            plan["upgrade_summary"],
            {
                "unchanged": 1,
                "template-only": 3,
                "project-only": 1,
                "converged": 2,
                "diverged": 1,
                "blocked": 1,
            },
        )
        for name in ("removed-kept.md", "removed-deleted.md"):
            self.assertIsNone(entries[name]["policy"])
            self.assertIsNone(entries[name]["status"])
            self.assertIsNone(entries[name]["artifact_sha256"])
            self.assertIn("absent from the current release", entries[name]["reason"])
        self.assertEqual(
            sorted(path.relative_to(output / "artifact").as_posix() for path in (output / "artifact").rglob("*") if path.is_file()),
            sorted(current_members),
        )
        lines = completed.stdout.splitlines()
        self.assertTrue(lines[0].startswith("Upgrade classification assumes"))
        self.assertIn("Adoption plan for ko 2.1.0: 7 paths", completed.stdout)
        self.assertIn("Upgrade classification: 9 paths", completed.stdout)
        headings = [
            line
            for line in lines
            if line.startswith("upgrade ") and line.endswith(":")
        ]
        self.assertEqual(
            headings,
            [
                "upgrade template-only:",
                "upgrade project-only:",
                "upgrade converged:",
                "upgrade diverged:",
                "upgrade blocked:",
            ],
        )

    def adopt_plan(self, base_url: str, target: Path, *extra: str) -> dict:
        output = Path(tempfile.mkdtemp(dir=self.temp_root())) / "output"
        completed = self.run_cli(
            "adopt", "--release-url", base_url, "--locale", "ko",
            "--repo-root", str(target), "--output", str(output), *extra,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))

    def write_target(self, name: str, files: dict[str, bytes]) -> Path:
        target = self.temp_root() / name
        target.mkdir()
        for path, data in files.items():
            (target / path).write_bytes(data)
        return target

    def test_adopt_ignores_line_ending_differences_when_classifying(self) -> None:
        # D-046: a core.autocrlf=true checkout holds CRLF copies of LF files.
        base_members = {
            "unchanged.md": b"one\ntwo\n",
            "template.md": b"base\nline\n",
            "project.md": b"one\ntwo\n",
            "converged.md": b"base\nline\n",
            "diverged.md": b"base\nline\n",
            "removed.md": b"old\nline\n",
        }
        current_members = {
            "unchanged.md": b"one\ntwo\n",
            "template.md": b"current\nline\n",
            "project.md": b"one\ntwo\n",
            "converged.md": b"current\nline\n",
            "diverged.md": b"current\nline\n",
        }
        target_values = {
            "unchanged.md": b"one\ntwo\n",
            "template.md": b"base\nline\n",
            "project.md": b"project\nline\n",
            "converged.md": b"current\nline\n",
            "diverged.md": b"project\nline\n",
            "removed.md": b"old\nline\n",
        }
        payloads = build_release_payloads(
            version="2.0.0", members=base_members, publish_latest=False
        )
        payloads.update(build_release_payloads(version="2.1.0", members=current_members))
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)

        for ending, newline in (("lf", b"\n"), ("crlf", b"\r\n")):
            with self.subTest(ending=ending):
                files = {
                    name: data.replace(b"\n", newline)
                    for name, data in target_values.items()
                }
                target = self.write_target("endings-" + ending, files)
                before = _tree_snapshot(target)
                upgrade = self.adopt_plan(
                    server.base_url, target, "--version", "2.1.0", "--base-version", "2.0.0"
                )
                plain = self.adopt_plan(server.base_url, target, "--version", "2.1.0")
                self.assertEqual(_tree_snapshot(target), before)
                self.assertEqual(
                    {e["path"]: e["upgrade_status"] for e in upgrade["paths"]},
                    {
                        "converged.md": "converged",
                        "diverged.md": "diverged",
                        "project.md": "project-only",
                        "removed.md": "template-only",
                        "template.md": "template-only",
                        "unchanged.md": "unchanged",
                    },
                )
                self.assertEqual(
                    {e["path"]: e["status"] for e in plain["paths"]},
                    {
                        "converged.md": "identical",
                        "diverged.md": "merge",
                        "project.md": "merge",
                        "template.md": "merge",
                        "unchanged.md": "identical",
                    },
                )
                expected_reason = (
                    "The target file already matches the artifact."
                    if ending == "lf"
                    else "The target file matches the artifact; only the line endings differ."
                )
                for plan in (plain, upgrade):
                    entry = {e["path"]: e for e in plan["paths"]}["unchanged.md"]
                    self.assertEqual(entry["target_sha256"], _sha256(files["unchanged.md"]))
                    self.assertEqual(
                        entry["artifact_sha256"], _sha256(current_members["unchanged.md"])
                    )
                    self.assertEqual(entry["reason"], expected_reason)

    def test_adopt_keeps_byte_differences_other_than_crlf(self) -> None:
        members = {
            "bom.md": b"a\nb\n",
            "final-newline.md": b"a\nb\n",
            "lone-cr.md": b"a\nb\n",
            "stray-cr.md": b"ab\n",
            "text.md": b"a\nb\n",
            "trailing-cr.md": b"a",
        }
        target = self.write_target("other-differences", {
            "bom.md": b"\xef\xbb\xbfa\r\nb\r\n",
            "final-newline.md": b"a\r\nb",
            "lone-cr.md": b"a\rb\n",
            "stray-cr.md": b"a\rb\n",
            "text.md": b"a\r\nc\r\n",
            "trailing-cr.md": b"a\r",
        })
        plan = self.adopt_plan(self.publish(members=members), target, "--version", "2.0.0")
        self.assertEqual(
            {e["path"]: e["status"] for e in plan["paths"]},
            {name: "merge" for name in members},
        )

    def test_adopt_compares_line_endings_across_read_chunks(self) -> None:
        # The target is hashed in 64 KiB reads, so put each CR last in a read.
        head = b"a" * 65535
        members = {"crlf.md": head + b"\nrest\n", "lone-cr.md": head + b"\rrest\n"}
        target = self.write_target(
            "chunked",
            {"crlf.md": head + b"\r\nrest\n", "lone-cr.md": head + b"\rrest\n"},
        )
        plan = self.adopt_plan(self.publish(members=members), target, "--version", "2.0.0")
        self.assertEqual(
            {e["path"]: e["status"] for e in plan["paths"]},
            {"crlf.md": "identical", "lone-cr.md": "identical"},
        )

    def test_adopt_base_version_reports_files_that_became_templates(self) -> None:
        # D-037: docs/10-EXTENSION.md, .cursor/BUGBOT.md, and .omp/WATCHDOG.md left
        # the artifact for templates under docs/template/. The upgrade plan reports
        # each of them and leaves the file in place.
        old = {
            "docs/10-EXTENSION.md": b"# extension template\n",
            ".cursor/BUGBOT.md": b"# bugbot template\n",
            ".omp/WATCHDOG.md": b"# watchdog template\n@../docs/REVIEW.md\n",
        }
        current_members = {
            "docs/00-PROJECT.md": b"project\n",
            "docs/template/LONG-TERM-DESIGN.md": b"# long-term design\n",
            "docs/template/tools/BUGBOT.md": b"# bugbot template\n",
            "docs/template/tools/WATCHDOG.md": b"# watchdog template\n@../docs/REVIEW.md\n",
        }
        payloads = build_release_payloads(
            version="2.0.0",
            members={"docs/00-PROJECT.md": b"project\n", **old},
            schema_version=1,
            installer_bytes=b"this is historical data, not Python\n",
            source_commit="b" * 40,
            publish_latest=False,
        )
        payloads.update(
            build_release_payloads(
                version="2.1.0",
                members=current_members,
                policies={
                    "docs/00-PROJECT.md": "merge",
                    "docs/template/LONG-TERM-DESIGN.md": "copy",
                    "docs/template/tools/BUGBOT.md": "copy",
                    "docs/template/tools/WATCHDOG.md": "copy",
                },
                source_commit="c" * 40,
            )
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        for index, (path, content, expected) in enumerate((
            ("docs/10-EXTENSION.md", b"# our extension plan\n", "diverged"),
            ("docs/10-EXTENSION.md", old["docs/10-EXTENSION.md"], "template-only"),
            (".cursor/BUGBOT.md", b"# our bugbot rules\n", "diverged"),
            (".omp/WATCHDOG.md", old[".omp/WATCHDOG.md"], "template-only"),
        )):
            with self.subTest(path=path, expected=expected):
                target = self.temp_root() / ("moved-%d" % index)
                (target / "docs").mkdir(parents=True)
                (target / "docs/00-PROJECT.md").write_bytes(b"project\n")
                (target / path).parent.mkdir(parents=True, exist_ok=True)
                (target / path).write_bytes(content)
                before = _tree_snapshot(target)
                output = self.temp_root() / ("moved-output-%d" % index)
                completed = self.run_cli(
                    "adopt",
                    "--release-url",
                    server.base_url,
                    "--version",
                    "2.1.0",
                    "--base-version",
                    "2.0.0",
                    "--locale",
                    "ko",
                    "--repo-root",
                    str(target),
                    "--output",
                    str(output),
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertEqual(_tree_snapshot(target), before)
                plan = json.loads((output / "adoption-plan.json").read_text(encoding="utf-8"))
                entry = {item["path"]: item for item in plan["paths"]}[path]
                self.assertEqual(entry["upgrade_status"], expected)
                self.assertIsNone(entry["policy"])
                self.assertIsNone(entry["status"])
                self.assertIsNone(entry["artifact_sha256"])
                self.assertIn("absent from the current release", entry["reason"])

    def test_base_version_uses_semver_precedence(self) -> None:
        ordered = (
            "1.0.0-alpha",
            "1.0.0-alpha.1",
            "1.0.0-alpha.beta",
            "1.0.0-beta",
            "1.0.0-beta.2",
            "1.0.0-beta.11",
            "1.0.0-rc.1",
            "1.0.0",
        )
        for lower, higher in zip(ordered, ordered[1:]):
            with self.subTest(lower=lower, higher=higher):
                self.assertLess(INSTALLER._compare_semver_precedence(lower, higher), 0)
                self.assertGreater(INSTALLER._compare_semver_precedence(higher, lower), 0)
        self.assertEqual(
            INSTALLER._compare_semver_precedence("1.0.0+build.1", "1.0.0+build.2"),
            0,
        )
        for value in ("latest", "v1.0.0", "1.0"):
            with self.subTest(value=value):
                with self.assertRaises(INSTALLER.InstallerError):
                    INSTALLER._validated_base_version(value)
        for base, current in (("2.1.0", "2.1.0"), ("2.2.0", "2.1.0"), ("2.1.0+old", "2.1.0+new")):
            with self.subTest(base=base, current=current):
                with self.assertRaises(INSTALLER.InstallerError):
                    INSTALLER._require_older_base_version(base, current)

    def test_invalid_base_versions_leave_target_and_output_unchanged(self) -> None:
        payloads = build_release_payloads(
            version="2.1.0",
            members={"AGENTS.md": b"current\n"},
            policies={"AGENTS.md": "merge"},
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "invalid-base-target"
        target.mkdir()
        (target / "keep.txt").write_bytes(b"keep\n")
        before = _tree_snapshot(target)
        for index, base_version in enumerate(
            ("latest", "v2.0.0", "2.0", "2.1.0", "2.2.0")
        ):
            output = self.temp_root() / ("invalid-base-output-%d" % index)
            with self.subTest(base_version=base_version):
                with self.assertRaises(INSTALLER.InstallerError):
                    INSTALLER.adopt(
                        server.base_url,
                        "2.1.0",
                        "ko",
                        target,
                        output,
                        installer_bytes=REAL_INSTALLER_BYTES,
                        base_version=base_version,
                    )
                self.assertFalse(output.exists())
                self.assertEqual(_tree_snapshot(target), before)

    def test_base_release_requires_exact_assets_and_keeps_failures_read_only(self) -> None:
        base_payloads = build_release_payloads(
            version="2.0.0",
            members={"AGENTS.md": b"base\n"},
            schema_version=1,
            installer_bytes=b"historical installer bytes\n",
            publish_latest=False,
        )
        sums_path = "/releases/2.0.0/SHA256SUMS"
        base_payloads[sums_path] += ("0" * 64 + "  unexpected.sig\n").encode("ascii")
        base_payloads.update(
            build_release_payloads(
                version="2.1.0",
                members={"AGENTS.md": b"current\n"},
                policies={"AGENTS.md": "merge"},
            )
        )
        server = FakeReleaseServer(base_payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "strict-base-target"
        target.mkdir()
        (target / "keep.txt").write_bytes(b"keep\n")
        before = _tree_snapshot(target)
        output = self.temp_root() / "strict-base-output"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.adopt(
                server.base_url,
                "2.1.0",
                "ko",
                target,
                output,
                installer_bytes=REAL_INSTALLER_BYTES,
                base_version="2.0.0",
            )
        self.assertIn("asset inventory", str(context.exception))
        self.assertEqual(_tree_snapshot(target), before)
        self.assertFalse(output.exists())

    def test_base_schema_two_checks_all_locale_digests_without_downloading_them(self) -> None:
        payloads = build_release_payloads(
            version="2.1.0",
            schema_version=2,
            members={"AGENTS.md": b"base\n"},
            policies={"AGENTS.md": "merge"},
            publish_latest=False,
        )
        manifest_path = "/releases/2.1.0/release-manifest.json"
        manifest = json.loads(payloads[manifest_path].decode("utf-8"))
        ko_record = manifest["locales"]["ko"]
        en_record = json.loads(json.dumps(ko_record))
        en_record["asset"] = "coding-agent-docs-template-en-v2.1.0.zip"
        manifest["locales"]["en"] = en_record
        manifest_data = (
            json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
            + "\n"
        ).encode("utf-8")
        payloads[manifest_path] = manifest_data
        ko_archive = payloads["/releases/2.1.0/%s" % ko_record["asset"]]
        en_path = "/releases/2.1.0/%s" % en_record["asset"]
        payloads[en_path] = ko_archive
        digests = {
            "release-manifest.json": _sha256(manifest_data),
            "installer.py": _sha256(payloads["/releases/2.1.0/installer.py"]),
            ko_record["asset"]: _sha256(ko_archive),
            en_record["asset"]: _sha256(ko_archive),
        }
        payloads["/releases/2.1.0/SHA256SUMS"] = "".join(
            "%s  %s\n" % (digests[name], name) for name in sorted(digests)
        ).encode("ascii")
        payloads.update(
            build_release_payloads(
                version="2.2.0",
                members={"AGENTS.md": b"current\n"},
                policies={"AGENTS.md": "merge"},
            )
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "schema-two-target"
        target.mkdir()
        output = self.temp_root() / "schema-two-output"
        INSTALLER.adopt(
            server.base_url,
            "2.2.0",
            "ko",
            target,
            output,
            installer_bytes=REAL_INSTALLER_BYTES,
            base_version="2.1.0",
        )
        self.assertTrue(output.is_dir())
        self.assertNotIn(en_path, server.requests)

    def test_base_manifest_rejects_unknown_keys_at_every_schema_layer(self) -> None:
        payloads = build_release_payloads(
            version="2.0.0",
            members={"AGENTS.md": b"base\n"},
            schema_version=1,
            publish_latest=False,
        )
        manifest = json.loads(
            payloads["/releases/2.0.0/release-manifest.json"].decode("utf-8")
        )
        mutations = (
            lambda value: value.update({"unexpected": True}),
            lambda value: value["installer"].update({"unexpected": True}),
            lambda value: value["locales"]["ko"].update({"unexpected": True}),
            lambda value: value["locales"]["ko"]["members"][0].update(
                {"unexpected": True}
            ),
        )
        for mutate in mutations:
            candidate = json.loads(json.dumps(manifest))
            mutate(candidate)
            with self.assertRaises(INSTALLER.InstallerError):
                INSTALLER._validated_base_manifest(candidate)

    def test_base_installer_tamper_fails_without_publishing(self) -> None:
        payloads = build_release_payloads(
            version="2.0.0",
            members={"AGENTS.md": b"base\n"},
            schema_version=1,
            installer_bytes=b"historical installer\n",
            publish_latest=False,
        )
        payloads["/releases/2.0.0/installer.py"] += b"tampered\n"
        payloads.update(
            build_release_payloads(
                version="2.1.0",
                members={"AGENTS.md": b"current\n"},
                policies={"AGENTS.md": "merge"},
            )
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "tampered-base-target"
        target.mkdir()
        before = _tree_snapshot(target)
        output = self.temp_root() / "tampered-base-output"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.adopt(
                server.base_url,
                "2.1.0",
                "ko",
                target,
                output,
                installer_bytes=REAL_INSTALLER_BYTES,
                base_version="2.0.0",
            )
        self.assertIn("base installer.py", str(context.exception))
        self.assertEqual(_tree_snapshot(target), before)
        self.assertFalse(output.exists())

    def test_non_base_commands_do_not_enter_the_legacy_parser(self) -> None:
        base = self.publish()
        original = INSTALLER._verified_base_release

        def forbidden(*_args, **_kwargs):
            raise AssertionError("legacy parser was called")

        INSTALLER._verified_base_release = forbidden
        try:
            INSTALLER.list_locales(base, "2.0.0", installer_bytes=REAL_INSTALLER_BYTES)
            INSTALLER.install(
                base,
                "2.0.0",
                "ko",
                self.temp_root() / "isolated-install",
                installer_bytes=REAL_INSTALLER_BYTES,
            )
            INSTALLER.export_artifact(
                base,
                "2.0.0",
                "ko",
                self.temp_root() / "isolated-export",
                installer_bytes=REAL_INSTALLER_BYTES,
            )
            target = self.temp_root() / "isolated-adopt-target"
            target.mkdir()
            INSTALLER.adopt(
                base,
                "2.0.0",
                "ko",
                target,
                self.temp_root() / "isolated-adopt-output",
                installer_bytes=REAL_INSTALLER_BYTES,
            )
        finally:
            INSTALLER._verified_base_release = original

    def test_manifest_members_require_a_known_adoption_policy(self) -> None:
        for policy, message in ((None, "invalid member record"), ("overwrite", "adoption policy")):
            member = {
                "path": "README.md",
                "sha256": "a" * 64,
                "bytes": 1,
                "mode": 0o644,
                "timestamp": "1980-01-01T00:00:00Z",
            }
            if policy is not None:
                member["policy"] = policy
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._validated_member_record("ko", member)
            self.assertIn(message, str(context.exception))

    # -- validation and integrity failures ---------------------------------

    def call_install(self, base: str, target: Path, **overrides) -> None:
        kwargs = {
            "release_url": base,
            "version": "2.0.0",
            "locale": "ko",
            "repo_root": target,
        }
        kwargs.update(overrides)
        INSTALLER.install(**kwargs)

    def test_rejects_unsupported_locales_before_writing(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        for locale in ("fr", "en_US"):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                self.call_install(base, target, locale=locale)
            self.assertIn("unsupported locale", str(context.exception))
            self.assertIn("English bundle", str(context.exception))
        self.assertFalse(target.exists())

    def test_schema_mismatch_explains_how_to_pair_the_installer(self) -> None:
        base = self.publish(schema_version=1)
        completed = self.run_cli(
            "list-locales",
            "--release-url",
            base,
            "--version",
            "2.0.0",
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("unsupported release manifest schema_version", completed.stderr)
        self.assertIn(
            "installer.py from the same release version",
            completed.stderr,
        )

    def test_rejects_a_running_installer_that_differs_from_the_manifest(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target, installer_bytes=b"#!/usr/bin/env python3\nother\n")
        self.assertIn("installer", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_an_archive_that_differs_from_its_manifest_checksum(self) -> None:
        payloads = build_release_payloads()
        asset_name = next(
            name
            for name in payloads
            if name.startswith(VERSION_DIR + "/coding-agent-docs-template-")
        )
        payloads[asset_name] = payloads[asset_name] + b"tampered"
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(server.base_url, target)
        self.assertIn("does not match", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_a_manifest_not_covered_by_sha256sums(self) -> None:
        payloads = build_release_payloads(source_commit="b" * 40)
        reference = build_release_payloads(source_commit="a" * 40)
        payloads["%s/SHA256SUMS" % VERSION_DIR] = reference["%s/SHA256SUMS" % VERSION_DIR]
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(server.base_url, target)
        self.assertIn("SHA256SUMS", str(context.exception))
        self.assertFalse(target.exists())


    def test_rejects_sha256sums_that_disagree_with_the_release_assets(self) -> None:
        sums_path = "%s/SHA256SUMS" % VERSION_DIR
        lines = build_release_payloads()[sums_path].decode("ascii").splitlines(keepends=True)
        archive_line = next(line for line in lines if line.rstrip().endswith(".zip"))
        cases = {
            "missing-archive": [line for line in lines if line != archive_line],
            "wrong-archive-digest": [
                "0" * 64 + line[64:] if line == archive_line else line for line in lines
            ],
            "extra-asset": lines + ["%s  extra.bin\n" % ("1" * 64)],
        }
        for label, sums in cases.items():
            with self.subTest(label):
                base = self.publish(sums="".join(sums).encode("ascii"))
                target = self.temp_root() / label
                with self.assertRaises(INSTALLER.InstallerError) as context:
                    self.call_install(base, target)
                self.assertIn("SHA256SUMS", str(context.exception))
                self.assertFalse(target.exists())

    def test_rejects_app_bundle_checksum_disagreement(self) -> None:
        sums_path = "%s/SHA256SUMS" % VERSION_DIR
        lines = build_release_payloads()[sums_path].decode("ascii").splitlines(keepends=True)
        lines = [("0" * 64 + line[64:]) if "coding-agent-skills-claude-" in line else line for line in lines]
        base = self.publish(sums="".join(lines).encode("ascii"))
        target = self.temp_root() / "app-checksum"
        with self.assertRaisesRegex(INSTALLER.InstallerError, "disagree about app bundle"):
            self.call_install(base, target)
        self.assertFalse(target.exists())

    def test_rejects_an_installer_record_with_the_wrong_size(self) -> None:
        base = self.publish(installer_record_overrides={"bytes": 1})
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("installer", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_non_string_manifest_fields_as_installer_errors(self) -> None:
        manifest = json.loads(build_release_payloads()["%s/release-manifest.json" % VERSION_DIR])
        for key, value in (
            ("version", 123),
            ("source_commit", None),
            ("repository", ["jaff2836/coding-agent-docs-template"]),
        ):
            with self.subTest(key=key), self.assertRaises(INSTALLER.InstallerError):
                INSTALLER._validated_manifest(dict(manifest, **{key: value}))
        member = manifest["locales"]["ko"]["members"][0]
        with self.assertRaises(INSTALLER.InstallerError):
            INSTALLER._validated_member_record("ko", dict(member, sha256=7))

    def test_rejects_archive_members_that_differ_from_the_manifest_inventory(self) -> None:
        archive = PACKAGE_RELEASE._zip_bytes(
            (
                ("AGENTS.md", b"# agent contract\n"),
                ("README.md", b"# readme\n"),
                ("docs/extra.md", b"extra\n"),
            )
        )
        payloads = build_release_payloads(
            archive=archive,
            locale_record_overrides={"sha256": _sha256(archive), "bytes": len(archive)},
        )
        server = FakeReleaseServer(payloads)
        self.addCleanup(server.close)
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(server.base_url, target)
        self.assertIn("differ from the manifest", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_member_paths_that_escape_the_target(self) -> None:
        base = self.publish(members={"../evil.txt": b"escape\n", "AGENTS.md": b"# ok\n"})
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("..", str(context.exception))
        self.assertFalse((self.temp_root() / "evil.txt").exists())
        self.assertFalse(target.exists())


    def test_rejects_windows_unsafe_member_paths_before_writing(self) -> None:
        for path in (
            "C:/probe.md",
            "docs/C:/probe.md",
            "AGENTS.md:payload",
            "NUL.txt",
            "docs/com1.md",
            "docs/end.",
            "docs/end ",
            "docs/tab\tname.md",
        ):
            with self.subTest(path=path), self.assertRaises(INSTALLER.InstallerError):
                INSTALLER._validated_member_path(path)
        base = self.publish(members={"C:/probe.md": b"escape\n", "AGENTS.md": b"# ok\n"})
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("C:/probe.md", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_non_regular_archive_members(self) -> None:
        archive = _zip_with_symlink_member("AGENTS.md", b"target")
        base = self.publish(
            members={"AGENTS.md": b"target"},
            archive=archive,
        )
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("regular file", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_case_fold_colliding_member_paths(self) -> None:
        base = self.publish(members={"Docs/a.md": b"a\n", "docs/a.md": b"b\n"})
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("case-fold", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_member_path_prefix_conflicts_before_writing(self) -> None:
        base = self.publish(members={"docs": b"file\n", "docs/a.md": b"nested\n"})
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("prefix conflict", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_duplicate_archive_members(self) -> None:
        archive = _zip_with_duplicate_members("AGENTS.md", (b"first\n", b"second\n"))
        base = self.publish(members={"AGENTS.md": b"first\n"}, archive=archive)
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("duplicate", str(context.exception))
        self.assertFalse(target.exists())

    def test_enforces_declared_size_limits(self) -> None:
        base = self.publish(
            locale_record_overrides={"bytes": INSTALLER.ARCHIVE_MAX_BYTES + 1},
        )
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(base, target)
        self.assertIn("download limit", str(context.exception))
        self.assertFalse(target.exists())

    def test_rejects_insecure_hosts_and_invalid_versions(self) -> None:
        target = self.temp_root() / "project"
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install("http://example.com/releases", target)
        self.assertIn("https", str(context.exception))
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install("https://example.invalid/releases", target)
        self.assertIn("github.com", str(context.exception))
        with self.assertRaises(INSTALLER.InstallerError) as context:
            self.call_install(
                "https://github.com/jaff2836/coding-agent-docs-template/releases",
                target,
                version="2.0",
            )
        self.assertIn("SemVer", str(context.exception))

        invalid_release_urls = (
            "https://github.com:443/jaff2836/coding-agent-docs-template/releases",
            "https://github.com/jaff2836/coding-agent-docs-template",
            "https://github.com/jaff2836/coding-agent-docs-template/releases?x=1",
            "https://github.com/jaff2836/coding-agent-docs-template/releases#fragment",
        )
        for release_url in invalid_release_urls:
            with self.subTest(release_url=release_url):
                with self.assertRaises(INSTALLER.InstallerError):
                    INSTALLER._validated_release_url(release_url)

    def test_rejects_local_fixture_redirects(self) -> None:
        payloads = build_release_payloads()
        manifest_path = "%s/release-manifest.json" % VERSION_DIR
        redirected_path = "%s/redirected-manifest.json" % VERSION_DIR
        payloads[redirected_path] = payloads[manifest_path]
        server = FakeReleaseServer(
            payloads,
            redirects={manifest_path: redirected_path},
        )
        self.addCleanup(server.close)
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER.list_locales(server.base_url, "2.0.0")
        self.assertIn("HTTP 302", str(context.exception))

    def test_rejects_a_manifest_for_another_github_repository(self) -> None:
        release_url = "https://github.com/jaff2836/coding-agent-docs-template/releases"
        manifest = {
            "repository": "someone/another-template",
        }
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER._require_matching_repository(release_url, manifest)
        self.assertIn("does not match", str(context.exception))

    def test_mid_write_failure_rolls_back_created_files(self) -> None:
        base = self.publish()
        target = self.temp_root() / "project"
        target.mkdir()
        before = _tree_state(target)
        real_chmod = os.chmod

        def failing_chmod(path, mode):
            if "README.md" in str(path):
                raise OSError("simulated write failure")
            return real_chmod(path, mode)

        INSTALLER.os.chmod = failing_chmod
        try:
            with self.assertRaises(INSTALLER.InstallerError) as context:
                self.call_install(base, target)
        finally:
            INSTALLER.os.chmod = real_chmod
        self.assertIn("left unchanged", str(context.exception))
        self.assertEqual(_tree_state(target), before)

    def test_parent_directory_chmod_failure_rolls_back_created_directories(self) -> None:
        target = self.temp_root() / "project"
        target.mkdir()
        before = _tree_state(target)
        failing_directory = target / ".agents" / "skills"
        real_chmod = os.chmod

        def failing_chmod(path, mode):
            if Path(path) == failing_directory:
                raise OSError("simulated parent directory chmod failure")
            return real_chmod(path, mode)

        INSTALLER.os.chmod = failing_chmod
        try:
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._write_members(
                    target,
                    {".agents/skills/design/SKILL.md": b"test\n"},
                )
        finally:
            INSTALLER.os.chmod = real_chmod
        self.assertIn("left unchanged", str(context.exception))
        self.assertEqual(_tree_state(target), before)

    def test_installer_error_mid_write_rolls_back_created_files(self) -> None:
        target = self.temp_root() / "project"
        target.mkdir()
        before = _tree_state(target)
        with self.assertRaises(INSTALLER.InstallerError) as context:
            INSTALLER._write_members(
                target,
                {"docs": b"file\n", "docs/a.md": b"nested\n"},
            )
        self.assertIn("left unchanged", str(context.exception))
        self.assertEqual(_tree_state(target), before)


    def test_rollback_failure_reports_the_paths_left_behind(self) -> None:
        target = self.temp_root() / "project"
        target.mkdir()
        real_chmod = os.chmod
        real_unlink = Path.unlink

        def failing_chmod(path, mode):
            if Path(path).name == "b.md":
                raise OSError("simulated write failure")
            return real_chmod(path, mode)

        def failing_unlink(path, *args, **kwargs):
            if path.name == "a.md":
                raise OSError("simulated rollback failure")
            return real_unlink(path, *args, **kwargs)

        with mock.patch.object(INSTALLER.os, "chmod", failing_chmod), mock.patch.object(
            Path, "unlink", failing_unlink
        ):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._write_members(target, {"a.md": b"a\n", "b.md": b"b\n"})
        message = str(context.exception)
        self.assertNotIn("left unchanged", message)
        self.assertIn(str(target / "a.md"), message)
        self.assertTrue((target / "a.md").exists())
        self.assertFalse((target / "b.md").exists())

    def test_interrupted_install_rolls_back_created_paths(self) -> None:
        target = self.temp_root() / "project"
        real_chmod = os.chmod

        def interrupting_chmod(path, mode):
            if Path(path).name == "b.md":
                raise KeyboardInterrupt
            return real_chmod(path, mode)

        with mock.patch.object(INSTALLER.os, "chmod", interrupting_chmod):
            with self.assertRaises(KeyboardInterrupt):
                INSTALLER._write_members(target, {"a.md": b"a\n", "b.md": b"b\n"})
        self.assertFalse(target.exists())

    def test_publish_failure_restores_the_existing_empty_output(self) -> None:
        output = self.temp_root() / "export"
        output.mkdir()
        os.chmod(output, 0o750)
        mode = stat.S_IMODE(output.stat().st_mode)

        def failing_replace(source, destination):
            raise OSError("simulated publish failure")

        with mock.patch.object(INSTALLER.os, "replace", failing_replace):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._publish_directory(output, {"a.md": b"a\n"})
        self.assertIn("cannot publish", str(context.exception))
        self.assertTrue(output.is_dir())
        self.assertEqual(list(output.iterdir()), [])
        self.assertEqual(stat.S_IMODE(output.stat().st_mode), mode)
        self.assertEqual(
            [path.name for path in self.temp_root().iterdir() if path.name.startswith(".template-install-")],
            [],
        )


    def test_publish_failure_before_removing_the_output_does_not_recreate_it(self) -> None:
        output = self.temp_root() / "export"
        output.mkdir()
        real_rmdir = Path.rmdir

        def failing_rmdir(path):
            if path == output:
                raise OSError("simulated rmdir failure")
            return real_rmdir(path)

        with mock.patch.object(Path, "rmdir", failing_rmdir):
            with self.assertRaises(INSTALLER.InstallerError) as context:
                INSTALLER._publish_directory(output, {"a.md": b"a\n"})
        self.assertIn("simulated rmdir failure", str(context.exception))
        self.assertNotIn("could not be restored", str(context.exception))
        self.assertTrue(output.is_dir())
    def test_cli_defaults_to_the_official_release_url(self) -> None:
        self.assertEqual(
            INSTALLER._validated_release_url(INSTALLER.DEFAULT_RELEASE_URL),
            "https://github.com/jaff2836/coding-agent-docs-template/releases",
        )
        target = str(self.temp_root() / "target")
        output = str(self.temp_root() / "output")
        commands = (
            ("_install", ["--locale", "en", "--repo-root", target]),
            ("export_artifact", ["--locale", "en", "--output", output]),
            ("adopt", ["--locale", "en", "--repo-root", target, "--output", output]),
            ("list_locales", []),
        )
        fork = "https://github.com/owner/repo/releases"
        for function, arguments in commands:
            command = {"_install": "install", "export_artifact": "export"}.get(
                function, function.replace("_", "-")
            )
            for extra, expected in (([], INSTALLER.DEFAULT_RELEASE_URL), (["--release-url", fork], fork)):
                with self.subTest(command=command, release_url=expected), mock.patch.object(
                    INSTALLER, function
                ) as called, mock.patch.object(INSTALLER, "_print_adoption_summary"), \
                        mock.patch.object(INSTALLER.sys, "stdout", new_callable=io.StringIO):
                    if function == "_install":
                        called.return_value = ((), 0)
                    try:
                        result = INSTALLER.main([command, *extra, *arguments])
                    except SystemExit as exc:
                        self.fail("%s rejected its arguments: exit %s" % (command, exc.code))
                    self.assertEqual(result, 0)
                    self.assertEqual(called.call_args.args[0], expected)

    # -- helpers -----------------------------------------------------------

    def temp_root(self) -> Path:
        return Path(self.temporary.name)


def _zip_with_symlink_member(name: str, payload: bytes) -> bytes:
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as handle:
        info = zipfile.ZipInfo(name, date_time=PACKAGE_RELEASE.ARCHIVE_TIMESTAMP)
        info.create_system = 3
        info.compress_type = zipfile.ZIP_STORED
        info.external_attr = (stat.S_IFLNK | 0o644) << 16
        handle.writestr(info, payload)
    return output.getvalue()


def _zip_with_duplicate_members(name: str, payloads: tuple[bytes, ...]) -> bytes:
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as handle:
        for payload in payloads:
            info = zipfile.ZipInfo(name, date_time=PACKAGE_RELEASE.ARCHIVE_TIMESTAMP)
            info.create_system = 3
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            handle.writestr(info, payload)
    return output.getvalue()


class AppBundleManifestTests(unittest.TestCase):
    def test_schema_three_requires_exact_app_bundle_records(self) -> None:
        manifest = json.loads(build_release_payloads()["/releases/2.0.0/release-manifest.json"])
        manifest["schema_version"] = 3
        manifest["app_bundles"] = {"ko": {app: {"asset": "coding-agent-skills-%s-ko-v2.0.0.zip" % app,
                            "sha256": "a" * 64, "bytes": 10} for app in ("chatgpt", "claude")}}
        try:
            result = INSTALLER._validated_manifest(manifest)
        except INSTALLER.InstallerError:
            result = None
        self.assertEqual(result, manifest)
        self.assertEqual(INSTALLER._validated_base_manifest(manifest), manifest)
        with self.assertRaises(INSTALLER.InstallerError):
            INSTALLER._validated_manifest(dict(manifest, schema_version=3.0))
        members = manifest["locales"]["ko"]["members"]
        colliding = [dict(members[0], path=path) for path in ("docs/Straße.md", "docs/STRASSE.md")]
        manifest["locales"]["ko"]["members"] = members + colliding
        for validate in (INSTALLER._validated_manifest, INSTALLER._validated_base_manifest):
            with self.assertRaisesRegex(INSTALLER.InstallerError, "case-fold colliding"):
                validate(manifest)
        manifest["locales"]["ko"]["members"] = members
        manifest["app_bundles"]["ko"]["claude"]["asset"] = "../escape.zip"
        with self.assertRaises(INSTALLER.InstallerError):
            INSTALLER._validated_manifest(manifest)


class ReleaseManifestSchemaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.schema = json.loads(
            (REPOSITORY_ROOT / "schemas/release-manifest.schema.json").read_text(
                encoding="utf-8"
            )
        )

    def test_member_path_pattern_matches_the_installer_rule(self) -> None:
        # fullmatch keeps Python's "$" from accepting a trailing newline, which
        # an ECMA-262 pattern without the multiline flag rejects as well.
        pattern = re.compile(self.schema["$defs"]["member"]["properties"]["path"]["pattern"])
        cases = {
            "AGENTS.md": True,
            ".agents/skills/design/SKILL.md": True,
            "docs/template/changes/01-CHANGE.md": True,
            "docs/console.md": True,
            "docs/com10.md": True,
            "docs/a b.md": True,
            "": False,
            "/AGENTS.md": False,
            "../evil.txt": False,
            "docs/../AGENTS.md": False,
            "docs\\AGENTS.md": False,
            "C:/probe.md": False,
            "docs/C:/probe.md": False,
            "AGENTS.md:payload": False,
            "NUL.txt": False,
            "docs/com1.md": False,
            "docs/Lpt9": False,
            "docs/nul .md": False,
            "docs/end.": False,
            "docs/end ": False,
            "docs/./probe.md": False,
            "docs//probe.md": False,
            "docs/": False,
            "docs/tab\tname.md": False,
            "AGENTS.md\n": False,
        }
        for path, accepted in cases.items():
            with self.subTest(path=path):
                try:
                    INSTALLER._validated_member_path(path)
                except INSTALLER.InstallerError:
                    installer_accepts = False
                else:
                    installer_accepts = True
                self.assertEqual(installer_accepts, accepted)
                self.assertEqual(pattern.fullmatch(path) is not None, accepted)

    def test_size_limits_match_the_installer(self) -> None:
        self.assertEqual(
            self.schema["properties"]["installer"]["properties"]["bytes"].get("maximum"),
            INSTALLER.MANIFEST_MAX_BYTES,
        )
        self.assertEqual(
            self.schema["$defs"]["localeAsset"]["properties"]["bytes"].get("maximum"),
            INSTALLER.ARCHIVE_MAX_BYTES,
        )


if __name__ == "__main__":
    unittest.main()
