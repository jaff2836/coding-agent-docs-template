"""Keep the git commands run by tests away from the caller's repository and settings."""

from __future__ import annotations

import os
import tempfile
import unittest
from unittest.mock import patch


def isolate_git_environment(testcase: unittest.TestCase) -> None:
    """Run git without the inherited GIT_* variables and user or system config.

    The change lasts until *testcase* ends. A git hook sets GIT_DIR or
    GIT_INDEX_FILE, and those override cwd: git run in a temporary repository
    would then commit to the caller's repository. A user setting such as
    commit.gpgsign would make the fixture commits fail.
    """

    environment = patch.dict(os.environ)
    environment.start()
    testcase.addCleanup(environment.stop)
    for name in [name for name in os.environ if name.startswith("GIT_")]:
        del os.environ[name]
    os.environ["GIT_CONFIG_GLOBAL"] = os.devnull
    os.environ["GIT_CONFIG_NOSYSTEM"] = "1"
    # The attributes and ignore files under XDG_CONFIG_HOME, and the system
    # attributes, apply without any configuration.
    empty = tempfile.TemporaryDirectory(prefix="git-env-")
    testcase.addCleanup(empty.cleanup)
    os.environ["XDG_CONFIG_HOME"] = empty.name
    os.environ["GIT_ATTR_NOSYSTEM"] = "1"
