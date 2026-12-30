"""Keep the git commands run by tests away from the caller's repository."""

from __future__ import annotations

import os
import unittest
from unittest.mock import patch


def isolate_git_environment(testcase: unittest.TestCase) -> None:
    """Drop the inherited GIT_* variables until *testcase* ends.

    A git hook sets GIT_DIR or GIT_INDEX_FILE, and those override cwd: git run
    in a temporary repository would then commit to the caller's repository.
    """

    environment = patch.dict(os.environ)
    environment.start()
    testcase.addCleanup(environment.stop)
    for name in [name for name in os.environ if name.startswith("GIT_")]:
        del os.environ[name]
