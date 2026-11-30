import os
from pathlib import Path

from google_workspace.auth import _write_private


def test_write_private_enforces_owner_only_permissions(tmp_path: Path):
    config = tmp_path / "config"
    target = config / "token.json"
    previous = os.umask(0)
    try:
        _write_private(target, "synthetic-token")
    finally:
        os.umask(previous)

    assert (config.stat().st_mode & 0o777) == 0o700
    assert (target.stat().st_mode & 0o777) == 0o600
